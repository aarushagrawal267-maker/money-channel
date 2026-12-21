"""118 IS STARBUCKS A BANK? ITS $1.7B INTEREST-FREE LOAN.  Vertical Short (1080x1920) on this film's own board, THE
CLOAKROOM WALL (make_board.py): the back wall of an old theatre's cloakroom, oxblood-lacquered beadboard under one
warm lamp. Money handed over now and claimed later hangs on its brass hooks.

  BRASS HOOKS     cast coat hooks screwed to the wall (part of the wall from frame 0; empty ones wait for coats)
  CLAIM TICKETS   printed cloakroom tickets on twine (buff, salmon, pink, pale blue, white card; letterpress ink, red
                  or navy; a punched hole; a perforated stub). They swing in on their word; a figure is printed as
                  question marks until the voice says it. On "latte" the stub tears off at the perforation.
  TICKET ROLLS    two rolls of tickets on brass brackets; the strips unroll TO SCALE (one length per dollar):
                  in $15,130.7M, out $14,995.1M (0.991 of it)
  CLIP HANGERS    wooden hangers with steel clips hold the photo prints (P01 a Starbucks Card, P02 a Starbucks store,
                  both CC BY 2.0) and the 10-K page (a RECREATION quoting only the 10-K's own words)
  SIGNWRITING     headings and big numbers painted on the wall by a signwriter (Limelight): cream, brass for the key
                  words; small notes in cream (Asap Condensed)
  RUBBER STAMP    red ink: NOT QUITE

Remake of 060_starbucks_bank: every figure comes from facts.py (the old spec's 10-K constants and asserts, plus checks
of every string shown); script.json fact_notes maps them line by line.

    left column (x = XL, going down)                     right column (x = XR, going down)
    A  HOOK (frame 0; line 1 and the loop)               I  THE LESSON (12, 13)
    B  WHAT'S ON THE HOOKS (2): card photo + 3 tags      H  A BANK? NOT QUITE (11): store photo, stamp
    C  IN / OUT (3, 4): the two ticket rolls             G  NEVER CLAIMED (9): hook grid; BREAKAGE $222M (10)
    D  ON THE BOOKS (5): the 10-K page                   F  INTEREST STARBUCKS PAYS (7, 8): $531M vs $0
    E  THE DEAL (6): the double ticket tears

Camera: A -> B -> C -> D -> E (down the left), right to F, up through G, a pull-back over the whole wall on "So, a
bank?", H, I, then left onto the frame-0 key of A; the last 0.6 s hold the frame-0 key frame by frame, so the Short
loops on the same picture.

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
                    ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
CREAM = (238, 226, 200)          # signwriter's cream
BRASS_P = (226, 180, 88)         # brass-coloured paint: the key words
NOTE = (226, 212, 188)           # small painted notes
INK_RED = (156, 28, 34)          # letterpress red
INK_NAVY = (30, 42, 82)          # letterpress navy
INK_BLK = (40, 32, 30)
STAMP_RED = (196, 30, 40)        # rubber-stamp ink
BUFF = (236, 218, 178)
SALMON = (238, 186, 160)
PINK = (240, 200, 204)
BLUE = (200, 216, 224)
WHITE_C = (242, 238, 228)
HILITE = (250, 214, 70)          # the marker on the 10-K page
BG = (24, 8, 9)
DIM = (14, 4, 5)

XL, XR = -2300.0, 2300.0
CW = 3400.0
LX0, LX1 = XL - CW / 2, XL + CW / 2
RX0, RX1 = XR - CW / 2, XR + CW / 2
FH = kit.FORMATS["short"]["fh"]
FW = kit.FW
TOP_F, BOT_F = 0.085, 0.645      # a framed cluster sits between 8.5 % and 64.5 % of the height
LEFT_F, RIGHT_F = 0.06, 0.86     # ... and between 6 % and 86 % of the width
HOOK_S = 270.0                   # a coat hook's back plate, world px
GAP = 650.0                      # between clusters in a column


# ------------------------------------------------------------------ helpers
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
    """Cover rect with copies of img, each tw_ world px wide. drawImageRect tiles, never an image shader (an image
    shader is ~100x slower in this skia build; lesson from film 116)."""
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


def alpha_mask_paint(lo, hi):
    """DstIn paint that turns a texture's alpha a into a mask hi - a * (hi - lo) (keeps a texture in what is drawn)."""
    p = skia.Paint()
    p.setColorFilter(skia.ColorFilters.Matrix([0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1,
                                                0, 0, 0, lo - hi, hi]))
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


def lin(x0, y0, x1, y1, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                               [skia.Color(*c) if len(c) == 4 else skia.Color(*c, 255) for c in cols], pos))
    return p


BRASS_COLS = [(112, 78, 30), (246, 212, 136), (204, 156, 72), (150, 106, 44), (98, 66, 26)]
BRASS_POS = [0.0, 0.32, 0.55, 0.8, 1.0]


def swing_angle(t, t_in, amp, rest=0.0, w=7.0, decay=3.0):
    if t_in <= -1 or t < t_in:
        return rest
    u = t - t_in
    return rest + amp * math.exp(-decay * u) * math.cos(w * u)


# ------------------------------------------------------------------ the board and the frame furniture
class WallBoard(Board):
    """The oxblood beadboard: make_board.py's 2048 px tile drawn TILE (5120) world px wide."""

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
    """The source / not affiliated / not advice line, fixed to the frame just above the caption band, all film long."""
    z = 97

    def __init__(self, text, frac_y=0.687, size_frac=0.0165):
        super().__init__(-5.0, None, None, False)
        self.text, self.fy, self.fs = text, frac_y, size_frac

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min(H * self.fs, fit(res, self.text, 0.76 * W, "tlabm", 0.03))
        x, y = 0.46 * W, H * self.fy
        dtext(c, res, self.text, x, y, fs, "tlabm", paint((10, 2, 3), 0.8, blur=fs * 0.25), 0.03, "center")
        dtext(c, res, self.text, x, y, fs, "tlabm", paint((232, 220, 196), 0.9), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ signwriting on the wall
class Paint(Item):
    """Lettering painted on the wall by a signwriter: laid on left to right over dur with the brush, brush streaks
    stay in the paint. q_from: faint question marks for the digits from q_from until t_in (never a wrong number).
    y is the baseline."""
    z = 60

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=CREAM, font="paint", align="left", track=0.02, max_w=None,
                 dur=0.35, t_out=None, q_from=None, pulses=(), sound="auto", gain=0.10, alpha=1.0, z=None):
        super().__init__(t_in if q_from is None else q_from, t_out, z, True)
        self.text, self.x, self.y, self.size, self.rgb, self.font, self.align = text, x, y, size, rgb, font, align
        self.track, self.max_w, self.dur, self.q_from, self.pulses, self.alpha = track, max_w, dur, q_from, tuple(pulses), alpha
        self.t_land = t_in
        self.sound = "slide" if sound == "auto" else sound
        self.gain = gain

    def cues(self):
        if self.t_land > 0 and self.sound:
            return [(self.sound, self.t_land, self.gain, {})]
        return []

    def _size(self, res):
        if self.max_w:
            return min(self.size, self.max_w / max(1e-6, tw(res, self.text, 1000, self.font, self.track)) * 1000)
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
        x0 = self.left(res)
        return skia.Rect.MakeLTRB(x0 - 300, self.y - s * 1.3 - 300, x0 + self.width(res) + 300, self.y + s * 0.4 + 300)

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
        box = skia.Rect.MakeLTRB(x0 - size * 0.4, self.y - ch * 1.4 - size * 0.3, x0 + w + size * 0.4, self.y + size * 0.4)
        k = pulse_k(self.pulses, t)
        c.save()
        if k != 1.0:
            cx_, cy_ = x0 + w / 2, self.y - ch * 0.5
            c.translate(cx_, cy_); c.scale(k, k); c.translate(-cx_, -cy_)
        c.saveLayer(box, None)
        if placeholder:
            dtext(c, res, text, x0, self.y, size, f, paint(self.rgb, 0.28 * a), tr)
            c.restore(); c.restore()
            return
        dtext(c, res, text, x0 + size * 0.012, self.y + size * 0.02, size, f, paint((12, 3, 4), 0.35 * a, blur=size * 0.03), tr)
        dtext(c, res, text, x0, self.y, size, f, paint(self.rgb, 0.96 * a), tr)
        c.save(); c.clipRect(box)
        tile_rect(c, tex(res, "brush", 512), box, max(900.0, size * 2.2), 37, 91, p=alpha_mask_paint(0.80, 1.0))
        c.restore()
        if u < 1:
            wipe_mask(c, box, x0 - size * 0.25 + (w + size * 0.5) * ease_in_out(u), size * 0.35)
        c.restore()
        c.restore()


# ------------------------------------------------------------------ brass coat hooks
class Hook(Item):
    """A cast-brass coat hook seen face on: an oval back plate with two slotted screws and the hook's arm coming
    out towards the camera, ending in a ball. (x, y) is the top of the plate; things hang from hang()."""
    z = 56

    def __init__(self, x, y, s=HOOK_S, t_in=-5.0, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.s = x, y, s

    def hang(self):
        return self.x, self.y + 1.42 * self.s

    def bounds(self, res):
        s = self.s
        return skia.Rect.MakeLTRB(self.x - s, self.y - s * 0.3, self.x + s * 1.2, self.y + s * 2.2)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        s, x, y = self.s, self.x, self.y
        pw, ph = 0.44 * s, 1.0 * s
        plate = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - pw / 2, y, pw, ph), pw / 2, pw / 2)
        # shadows on the wall: the plate's short one, the arm's long one (it stands off the wall)
        sh = skia.RRect(plate); sh.offset(s * 0.07, s * 0.11)
        c.drawRRect(sh, paint((8, 2, 3), 0.55 * a, blur=s * 0.06))
        c.drawLine(x + s * 0.16, y + s * 0.6, x + s * 0.42, y + s * 1.62, paint((8, 2, 3), 0.42 * a, stroke=s * 0.16, blur=s * 0.07))
        c.drawCircle(x + s * 0.44, y + s * 1.7, s * 0.13, paint((8, 2, 3), 0.4 * a, blur=s * 0.07))
        p = lin(x - pw / 2, 0, x + pw / 2, 0, BRASS_COLS, BRASS_POS); p.setAlphaf(a)
        c.drawRRect(plate, p)
        c.drawRRect(plate, paint((70, 46, 18), 0.6 * a, stroke=s * 0.018))
        for sy in (y + 0.2 * s, y + 0.8 * s):
            c.drawCircle(x, sy, s * 0.065, paint((120, 86, 36), a))
            c.drawCircle(x - s * 0.012, sy - s * 0.012, s * 0.05, paint((232, 196, 120), a))
            c.drawLine(x - s * 0.045, sy + s * 0.02, x + s * 0.045, sy - s * 0.02, paint((80, 54, 20), a, stroke=s * 0.016))
        # the arm: down from the middle of the plate, then the ball
        pa = lin(x - s * 0.09, 0, x + s * 0.09, 0, BRASS_COLS, BRASS_POS); pa.setAlphaf(a)
        pa.setStyle(skia.Paint.kStroke_Style); pa.setStrokeWidth(s * 0.17); pa.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x, y + s * 0.5, x, y + s * 1.38, pa)
        pb = skia.Paint(AntiAlias=True)
        pb.setShader(skia.GradientShader.MakeRadial(skia.Point(x - s * 0.04, y + s * 1.47), s * 0.16,
                                                    [skia.Color(250, 222, 150), skia.Color(196, 148, 64), skia.Color(96, 64, 24)],
                                                    [0.0, 0.5, 1.0]))
        pb.setAlphaf(a)
        c.drawCircle(x, y + s * 1.5, s * 0.125, pb)


# ------------------------------------------------------------------ claim tickets
def twine(c, a, x0, y0, x1, y1, width=14.0):
    c.drawLine(x0, y0, x1, y1, paint((60, 44, 30), 0.9 * a, stroke=width))
    c.drawLine(x0 - width * 0.15, y0, x1 - width * 0.15, y1, paint((200, 176, 140), 0.5 * a, stroke=width * 0.3))


class Ticket(Item):
    """A printed cloakroom ticket hanging on twine from a hook point (hx, hy). Card of w x h world px, its top `string`
    below the hook. rows: dicts with text, font, size, y (baseline from the ticket's top), and optionally rgb (ink),
    x (from the left; default centre), align, track, t (printed from then on: a figure lands on its word), q_from
    (question marks from then until t), pulses. {"perf": y} draws a perforated line across.
    t_in > 0: it is hung at t_in and swings. tear=(y_perf, t, (dx, dy, rot)): the stub below the perforation tears off
    and drops. claim=t: the ticket is lifted off its hook and leaves."""
    z = 50

    def __init__(self, hang, w, h, rows, t_in=-5.0, paper=BUFF, ink=INK_RED, string=110.0, swing=8.0, rest=0.0,
                 t_out=None, tear=None, claim=None, border=True, hole=True, sound="auto", z=None, seed=1):
        super().__init__(t_in, t_out, z, True)
        self.hx, self.hy = hang
        self.w, self.h, self.rows, self.paper, self.ink, self.string = w, h, rows, paper, ink, string
        self.swing, self.rest, self.tear, self.claim, self.border, self.hole = swing, rest, tear, claim, border, hole
        self.sound, self.seed = sound, seed
        self.x0 = self.hx - w / 2
        self.y0 = self.hy + string

    def cues(self):
        out = []
        if self.t_in > 0 and self.sound:
            out.append(("pop", self.t_in, 0.3, {}))
        for r in self.rows:
            if r.get("t", 0) > 0 and r.get("t") > self.t_in + 0.2 and r.get("sound", True):
                out.append(("stamp", r["t"], 0.22, {}))
        if self.tear:
            out.append(("snip", self.tear[1], 0.5, {}))
            out.append(("slide", self.tear[1] + 0.02, 0.25, {}))
        if self.claim is not None:
            out.append(("pop", self.claim, 0.12, {}))
        return out

    def local(self, fx, fy):
        """World point at a fraction of the ticket (at rest)."""
        lx, ly = self.x0 + fx * self.w, self.y0 + fy * self.h
        r = math.radians(self.rest)
        dx, dy = lx - self.hx, ly - self.hy
        return self.hx + dx * math.cos(r) - dy * math.sin(r), self.hy + dx * math.sin(r) + dy * math.cos(r)

    def bounds(self, res):
        r = skia.Rect.MakeLTRB(self.x0 - 500, self.hy - 300, self.x0 + self.w + 500, self.y0 + self.h + 500)
        if self.tear:
            dx, dy, _ = self.tear[2]
            r.join(skia.Rect.MakeLTRB(self.x0 + dx - 500, self.y0 + dy - 300, self.x0 + self.w + dx + 500, self.y0 + self.h + dy + 600))
        return r

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        dy_in = 0.0
        if self.t_in > 0:
            u = ramp(t, self.t_in, 0.14)
            if u <= 0:
                return
            a *= u
            dy_in = -60 * (1 - ease_out_cubic(u))
        lift = 0.0
        if self.claim is not None and t >= self.claim:
            u = ramp(t, self.claim, 0.45)
            if u >= 1:
                return
            a *= 1 - ease_in_out(u)
            lift = ease_out_cubic(u)
        ang = swing_angle(t, self.t_in, self.swing, self.rest) + (-14 * lift if self.seed % 2 else 14 * lift)
        c.save()
        c.translate(0, dy_in - 420 * lift)
        c.translate(self.hx, self.hy); c.rotate(ang); c.translate(-self.hx, -self.hy)
        if self.tear and t >= self.tear[1]:
            yp = self.y0 + self.tear[0]
            self._card(c, res, t, a, clip=(self.y0 - 400, yp), shadow_lift=0.0)
            u = ramp(t, self.tear[1], 0.55)
            e = ease_out_cubic(u)
            dx, dy, rot = self.tear[2]
            bounce = 0.06 * math.sin(math.pi * clamp(ramp(t, self.tear[1] + 0.45, 0.4))) * dy
            c.save()
            c.translate(dx * e, dy * e - bounce)
            px, py = (self.x0 + self.w if rot > 0 else self.x0), yp
            c.translate(px, py); c.rotate(rot * e); c.translate(-px, -py)
            self._card(c, res, t, a, clip=(yp, self.y0 + self.h + 10), shadow_lift=0.6 * (1 - u) + 0.2)
            c.restore()
        else:
            self._card(c, res, t, a)
        c.restore()

    def _card(self, c, res, t, a, clip=None, shadow_lift=0.0):
        x0, y0, w, h = self.x0, self.y0, self.w, self.h
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y0, w, h), w * 0.018, w * 0.018)
        hole_r = min(56.0, 0.035 * w)
        hole_y = y0 + max(70.0, 2.2 * hole_r)
        c.save()
        if clip:
            c.clipRect(skia.Rect.MakeLTRB(x0 - 600, clip[0], x0 + w + 600, clip[1]))
        # twine through the hole up to the hook (only on the top piece)
        if self.hole and (clip is None or clip[0] < y0):
            twine(c, a, self.hx, self.hy, self.hx - hole_r * 0.5, hole_y)
            twine(c, a, self.hx, self.hy, self.hx + hole_r * 0.5, hole_y)
        # shadow on the wall
        sh = skia.RRect(rr); sh.offset(20 + 30 * shadow_lift, 34 + 50 * shadow_lift)
        c.drawRRect(sh, paint((8, 2, 3), (0.5 - 0.15 * shadow_lift) * a, blur=24 + 30 * shadow_lift))
        box = skia.Rect.MakeXYWH(x0 - 4, y0 - 4, w + 8, h + 8)
        c.saveLayer(box, None)
        c.drawRRect(rr, paint(self.paper, 1.0))
        c.save(); c.clipRRect(rr, True)
        fp = skia.Paint(); fp.setAlphaf(0.9)
        tile_rect(c, tex(res, "fibre", 512), box, 620.0, x0 * 0.37, y0 * 0.21, p=fp)
        g = lin(0, y0, 0, y0 + h, [(255, 255, 255, 28), (255, 255, 255, 0), (0, 0, 0, 0), (60, 30, 10, 26)], [0.0, 0.3, 0.7, 1.0])
        c.drawRect(box, g)
        c.restore()
        c.drawRRect(rr, paint((90, 60, 40), 0.35, stroke=3))
        # the printing, in its own layer so the letterpress texture only touches the ink
        c.saveLayer(box, None)
        if self.border:
            m1, m2 = 0.035 * w, 0.05 * w
            for m, sw in ((m1, max(6.0, 0.004 * w)), (m2, max(3.0, 0.0018 * w))):
                c.drawRect(skia.Rect.MakeLTRB(x0 + m, y0 + m, x0 + w - m, y0 + h - m), paint(self.ink, 0.9, stroke=sw))
        for r in self.rows:
            if "perf" in r:
                continue
            rt = r.get("t", -5.0)
            qf = r.get("q_from")
            text = r["text"]
            alpha = 1.0
            if rt > 0 and t < rt:
                if qf is not None and t >= qf:
                    text = qmarks(text)
                    alpha = 0.3
                else:
                    continue
            size, font = r["size"], r["font"]
            rgb = r.get("rgb", self.ink)
            align = r.get("align", "center")
            x = x0 + r.get("x", w / 2)
            y = y0 + r["y"]
            k = pulse_k(r.get("pulses", ()), t)
            if rt > 0 and t >= rt and alpha == 1.0:
                u = ramp(t, rt, 0.12)
                k *= 1.18 - 0.18 * ease_out_cubic(u)
                alpha *= min(1.0, u * 3)
            c.save()
            if k != 1.0:
                cy_ = y - cap_h(res, font, size) * 0.5
                c.translate(x, cy_); c.scale(k, k); c.translate(-x, -cy_)
            dtext(c, res, text, x, y, size, font, paint(rgb, 0.93 * alpha), r.get("track", 0.02), align)
            c.restore()
        c.save(); c.clipRect(box)
        ip = skia.Paint(); ip.setBlendMode(skia.BlendMode.kDstOut)
        tile_rect(c, tex(res, "ink", 512), box, 700.0, x0 * 0.13, y0 * 0.29, p=ip)
        c.restore()
        c.restore()
        # perforations: a row of punched holes and a notch at each edge
        for r in self.rows:
            if "perf" in r:
                yp = y0 + r["perf"]
                c.drawLine(x0 + 30, yp, x0 + w - 30, yp, paint((120, 90, 70), 0.35, stroke=3))
                n = int(w / 34)
                for i in range(1, n):
                    c.drawCircle(x0 + i * w / n, yp, 6.5, paint((50, 20, 18), 0.75))
                for ex in (x0, x0 + w):
                    c.drawCircle(ex, yp, 22, paint((0, 0, 0), 1.0) if False else paint((40, 12, 14), 1.0))
        # the punched hole: the dark wall shows through
        if self.hole and (clip is None or clip[0] < y0):
            c.drawCircle(self.hx, hole_y, hole_r, paint((34, 10, 12), 1.0))
            c.drawCircle(self.hx, hole_y, hole_r, paint((120, 90, 60), 0.5, stroke=4))
        c.restore()        # the card layer
        c.restore()


# ------------------------------------------------------------------ rolls of tickets
class TicketRoll(Item):
    """A roll of tickets on a brass bracket at x_roll; from t_in the strip unrolls to the right over dur to `length`
    world px (to scale with its sister roll). Each ticket on the strip is `seg` long, with a perforation between."""
    z = 48

    def __init__(self, x_roll, y, length, h, t_in, dur=0.9, paper=BUFF, ink=INK_RED, seg=420.0, d0=420.0, word="CHECK"):
        super().__init__(-5.0, None, None, True)
        self.xr, self.y, self.L, self.h, self.t_unroll, self.dur = x_roll, y, length, h, t_in, dur
        self.paper, self.ink, self.seg, self.d0, self.word = paper, ink, seg, d0, word

    def cues(self):
        return [("ticks", self.t_unroll, 0.32, {}), ("slide", self.t_unroll, 0.28, {}), ("click", self.t_unroll + self.dur, 0.35, {})]

    def length(self, t):
        return self.L * ease_out_cubic(ramp(t, self.t_unroll, self.dur))

    def diameter(self, t):
        frac = self.length(t) / self.L
        return self.d0 * math.sqrt(1 - 0.7 * frac)

    def end_x(self, t=1e9):
        return self.xr + self.diameter(t) / 2 + self.length(t)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.xr - self.d0 - 400, self.y - 500, self.xr + self.d0 + self.L + 500, self.y + self.h + 600)

    def draw(self, c, res, t):
        a = self.fade(t)
        d = self.diameter(t)
        Ln = self.length(t)
        xr, y, h = self.xr, self.y, self.h
        x_s = xr + d / 2 - 6
        # the bracket: two brass arms from a back plate into the spindle
        bp = skia.Rect.MakeLTRB(xr - self.d0 / 2 - 190, y - 230, xr - self.d0 / 2 - 90, y + h + 230)
        c.drawRect(bp.makeOffset(16, 26), paint((8, 2, 3), 0.5 * a, blur=16))
        pb = lin(bp.left(), 0, bp.right(), 0, BRASS_COLS, BRASS_POS); pb.setAlphaf(a)
        c.drawRect(bp, pb)
        for sy in (bp.top() + 60, bp.bottom() - 60):
            c.drawCircle(bp.centerX(), sy, 22, paint((110, 78, 32), a))
            c.drawLine(bp.centerX() - 16, sy + 6, bp.centerX() + 16, sy - 6, paint((70, 48, 20), a, stroke=6))
        for ay in (y - 150, y + h + 85):
            arm = skia.Rect.MakeLTRB(bp.right() - 10, ay, xr + 40, ay + 65)
            c.drawRect(arm.makeOffset(12, 22), paint((8, 2, 3), 0.45 * a, blur=12))
            pa = lin(0, arm.top(), 0, arm.bottom(), BRASS_COLS, BRASS_POS); pa.setAlphaf(a)
            c.drawRect(arm, pa)
        # the strip on the wall: shadow, paper, the tickets
        if Ln > 2:
            sr = skia.Rect.MakeLTRB(x_s, y, x_s + Ln, y + h)
            c.drawRect(sr.makeOffset(18, 30), paint((8, 2, 3), 0.5 * a, blur=22))
            c.saveLayer(sr.makeOutset(4, 4), None)
            c.drawRect(sr, paint(self.paper, 1.0))
            c.save(); c.clipRect(sr)
            fp = skia.Paint(); fp.setAlphaf(0.9)
            tile_rect(c, tex(res, "fibre", 512), sr, 620.0, xr * 0.31, y * 0.17, p=fp)
            g = lin(0, y, 0, y + h, [(255, 255, 255, 30), (255, 255, 255, 0), (60, 30, 10, 30)], [0.0, 0.4, 1.0])
            c.drawRect(sr, g)
            c.restore()
            c.saveLayer(sr.makeOutset(4, 4), None)
            end = x_s + Ln
            m = 0.09 * h
            c.drawLine(x_s, y + m, end - m, y + m, paint(self.ink, 0.9, stroke=6))
            c.drawLine(x_s, y + h - m, end - m, y + h - m, paint(self.ink, 0.9, stroke=6))
            c.drawLine(end - m, y + m, end - m, y + h - m, paint(self.ink, 0.9, stroke=6))
            fs = 0.2 * h
            k = 0
            xb = end
            while xb > x_s - self.seg:
                xc = xb - self.seg / 2
                if xc > x_s + 40:
                    dtext(c, res, self.word, xc, y + h / 2 + cap_h(res, "tlabb", fs) / 2, fs, "tlabb", paint(self.ink, 0.88), 0.08, "center")
                xb -= self.seg
                if xb > x_s + 4:
                    n = int(h / 30)
                    for i in range(1, n):
                        c.drawCircle(xb, y + i * h / n, 5.5, paint((60, 26, 22), 0.85))
                k += 1
            c.save(); c.clipRect(sr)
            ip = skia.Paint(); ip.setBlendMode(skia.BlendMode.kDstOut)
            tile_rect(c, tex(res, "ink", 512), sr, 700.0, xr * 0.11, y * 0.23, p=ip)
            c.restore()
            c.restore()
            c.restore()
            c.drawRect(sr, paint((90, 60, 40), 0.35 * a, stroke=3))
            # a brass pin holds the end once it is out
            if t >= self.t_unroll + self.dur:
                pu = ramp(t, self.t_unroll + self.dur, 0.12)
                px_, py_ = end - 0.045 * h, y + h / 2
                c.drawCircle(px_ + 10, py_ + 14, 34, paint((8, 2, 3), 0.5 * pu * a, blur=10))
                pp = skia.Paint(AntiAlias=True)
                pp.setShader(skia.GradientShader.MakeRadial(skia.Point(px_ - 8, py_ - 8), 38,
                                                            [skia.Color(252, 226, 160), skia.Color(200, 150, 64), skia.Color(110, 74, 28)], [0, 0.5, 1]))
                pp.setAlphaf(pu * a)
                c.drawCircle(px_, py_, 34, pp)
        # the roll itself: a paper cylinder seen side on
        rr = skia.Rect.MakeLTRB(xr - d / 2, y - 40, xr + d / 2, y + h + 40)
        c.drawRect(rr.makeOffset(22, 30), paint((8, 2, 3), 0.5 * a, blur=22))
        sh = tuple(int(v * 0.62) for v in self.paper)
        hi = tuple(min(255, int(v * 1.05)) for v in self.paper)
        pr = lin(rr.left(), 0, rr.right(), 0, [sh + (255,), hi + (255,), self.paper + (255,), sh + (255,)], [0.0, 0.35, 0.6, 1.0])
        pr.setAlphaf(a)
        c.drawRect(rr, pr)
        for k in range(1, 6):
            xx = rr.left() + d * k / 6
            c.drawLine(xx, rr.top() + 6, xx, rr.bottom() - 6, paint((120, 90, 60), 0.10 * a, stroke=3))
        c.drawRect(rr, paint((90, 60, 40), 0.5 * a, stroke=4))
        c.drawLine(xr, y - 160, xr, y - 40, paint((70, 70, 74), a, stroke=26))
        c.drawLine(xr, y + h + 40, xr, y + h + 150, paint((70, 70, 74), a, stroke=26))


# ------------------------------------------------------------------ wooden clip hangers (photo prints, the 10-K page)
class ClipHanger(Item):
    """A wooden clip hanger on a hook point (hx, hy): a chrome wire neck, a varnished bar, two steel clips holding the
    top of a print (kind "photo": key, aspect, border, bottom = the wider bottom border) or of a page (kind "doc").
    t_in > 0: hung at t_in, swings. Doc pages: header rows, grey rows and one real sentence (wrapped), with marker
    highlights on phrases [(phrase, t)]."""
    z = 50

    def __init__(self, hang, w, content, t_in=-5.0, swing=6.0, rest=0.0, neck=300.0, t_out=None, sound="auto"):
        super().__init__(t_in, t_out, None, True)
        self.hx, self.hy = hang
        self.w, self.content, self.swing, self.rest, self.neck, self.sound = w, content, swing, rest, neck, sound
        self.bar_y = self.hy + neck
        self.cw = w * 0.94
        self.cx0 = self.hx - self.cw / 2
        self.cy0 = self.bar_y + 170
        k = content
        if k["kind"] == "photo":
            b = k.get("border", 0.03) * self.cw
            self.ch = (self.cw - 2 * b) / k["aspect"] + b + k.get("bottom", 0.03) * self.cw
        else:
            self.ch = k["h"]
        self._lay = None

    def cues(self):
        return [("slide", self.t_in, 0.2, {}), ("click", self.t_in + 0.05, 0.3, {})] if self.t_in > 0 and self.sound else []

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.hx - self.w / 2 - 500, self.hy - 400, self.hx + self.w / 2 + 500, self.cy0 + self.ch + 500)

    def local(self, lx, ly):
        r = math.radians(self.rest)
        dx, dy = lx - self.hx, ly - self.hy
        return self.hx + dx * math.cos(r) - dy * math.sin(r), self.hy + dx * math.sin(r) + dy * math.cos(r)

    # ---- the page layout (doc)
    def layout(self, res):
        if self._lay is None:
            k = self.content
            m = k.get("margin", 0.08) * self.cw
            fs, font = k["size"], k.get("font", "doc")
            words = k["sentence"].split()
            maxw = self.cw - 2 * m
            sp = tw(res, " ", fs, font)
            lines, cur, cw_ = [], [], 0.0
            for wd in words:
                wl = tw(res, wd, fs, font)
                if cur and cw_ + sp + wl > maxw:
                    lines.append(cur); cur, cw_ = [], 0.0
                cur.append((wd, wl)); cw_ += (sp if len(cur) > 1 else 0) + wl
            if cur:
                lines.append(cur)
            lh = fs * 1.42
            pos = []                                   # (word, x, y_baseline, width)
            y = self.cy0 + k["sentence_y"]
            for ln in lines:
                x = self.cx0 + m
                for wd, wl in ln:
                    pos.append((wd, x, y, wl))
                    x += wl + sp
                y += lh
            self._lay = dict(pos=pos, lh=lh, fs=fs, font=font, m=m, y_end=y - lh, n_lines=len(lines))
        return self._lay

    def phrase_rects(self, res, phrase):
        lay = self.layout(res)
        ws = [p[0].strip(".,;:").lower() for p in lay["pos"]]
        ph = [w.strip(".,;:").lower() for w in phrase.split()]
        for i in range(len(ws) - len(ph) + 1):
            if ws[i:i + len(ph)] == ph:
                rects = []
                for j in range(i, i + len(ph)):
                    wd, x, y, wl = lay["pos"][j]
                    top, bot = y - lay["fs"] * 0.82, y + lay["fs"] * 0.26
                    if rects and abs(rects[-1][1] - top) < 1:
                        rects[-1][2] = x + wl
                    else:
                        rects.append([x, top, x + wl, bot])
                return [skia.Rect.MakeLTRB(x0 - 14, y0, x1 + 14, y1) for x0, y0, x1, y1 in rects]
        raise ValueError(f"phrase {phrase!r} not in the sentence")

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        dy_in = 0.0
        if self.t_in > 0:
            u = ramp(t, self.t_in, 0.16)
            if u <= 0:
                return
            a *= u
            dy_in = -70 * (1 - ease_out_cubic(u))
        ang = swing_angle(t, self.t_in, self.swing, self.rest, w=6.0, decay=2.8)
        c.save()
        c.translate(0, dy_in)
        c.translate(self.hx, self.hy); c.rotate(ang); c.translate(-self.hx, -self.hy)
        hx, hy, by = self.hx, self.hy, self.bar_y
        # the wire neck, over the hook
        neck = skia.Path()
        neck.moveTo(hx, by)
        neck.lineTo(hx, hy + 70)
        neck.cubicTo(hx, hy - 90, hx - 170, hy - 110, hx - 190, hy + 30)
        c.drawPath(neck, paint((8, 2, 3), 0.45 * a, stroke=26, blur=10))
        c.drawPath(neck, paint((150, 152, 158), a, stroke=24))
        c.drawPath(neck, paint((236, 238, 242), 0.7 * a, stroke=7))
        # content first (the clips sit over it)
        cx0, cy0, cw, ch = self.cx0, self.cy0, self.cw, self.ch
        r = skia.Rect.MakeXYWH(cx0, cy0, cw, ch)
        c.drawRect(r.makeOffset(22, 36), paint((8, 2, 3), 0.5 * a, blur=26))
        k = self.content
        if k["kind"] == "photo":
            c.drawRect(r, paint((246, 243, 236), a))
            b = k.get("border", 0.03) * cw
            inner = skia.Rect.MakeLTRB(cx0 + b, cy0 + b, cx0 + cw - b, cy0 + b + (cw - 2 * b) / k["aspect"])
            ip = skia.Paint(AntiAlias=True); ip.setAlphaf(a)
            c.drawImageRect(res.image(k["key"]), inner, SAMPLING, ip)
            c.drawRect(inner, paint((60, 50, 40), 0.25 * a, stroke=3))
            if k.get("caption"):
                txt, fs = k["caption"]
                dtext(c, res, txt, cx0 + cw / 2, inner.bottom() + (ch - (inner.bottom() - cy0)) * 0.5 + cap_h(res, "tlab", fs) * 0.5,
                      fs, "tlab", paint((70, 60, 54), 0.9 * a), 0.04, "center")
            c.drawRect(r, paint((150, 140, 128), 0.6 * a, stroke=3))
        else:
            self._page(c, res, t, a, r)
        # the bar
        bar = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(hx - self.w / 2, by - 50, hx + self.w / 2, by + 50), 50, 50)
        sh = skia.RRect(bar); sh.offset(18, 30)
        c.drawRRect(sh, paint((8, 2, 3), 0.55 * a, blur=18))
        c.save(); c.clipRRect(bar, True)
        wp = skia.Paint(); wp.setAlphaf(a)
        tile_rect(c, tex(res, "wood", 1024), bar.rect(), 1400.0, hx * 0.3, 0, p=wp)
        c.drawRect(bar.rect(), lin(0, by - 50, 0, by + 50, [(255, 240, 210, 90), (255, 255, 255, 0), (40, 20, 5, 110)], [0.0, 0.4, 1.0]))
        c.restore()
        c.drawCircle(hx, by - 12, 20, paint((120, 122, 128), a))
        # the clips
        for sx in (hx - 0.36 * cw, hx + 0.36 * cw):
            cl = skia.Rect.MakeLTRB(sx - 48, by + 20, sx + 48, cy0 + 90)
            c.drawRect(cl.makeOffset(10, 18), paint((8, 2, 3), 0.5 * a, blur=10))
            pc = lin(cl.left(), 0, cl.right(), 0, [(96, 98, 104), (226, 228, 232), (160, 162, 168), (90, 92, 98)], [0, 0.35, 0.65, 1]); pc.setAlphaf(a)
            c.drawRect(cl, pc)
            c.drawLine(sx - 48, cy0 + 20, sx + 48, cy0 + 20, paint((60, 62, 66), 0.7 * a, stroke=5))
            c.drawCircle(sx, by + 70, 14, paint((70, 72, 78), a))
        c.restore()

    def _page(self, c, res, t, a, r):
        k = self.content
        c.drawRect(r, paint((246, 242, 232), a))
        fp = skia.Paint(); fp.setAlphaf(0.6 * a)
        c.save(); c.clipRect(r)
        tile_rect(c, tex(res, "fibre", 512), r, 700.0, 113, 57, p=fp)
        c.restore()
        c.drawRect(r, paint((150, 140, 128), 0.6 * a, stroke=3))
        m = k.get("margin", 0.08) * self.cw
        ink = (34, 30, 28)
        for txt, size, font, dy, align in k.get("header", ()):
            x = self.cx0 + (self.cw / 2 if align == "center" else m)
            dtext(c, res, txt, x, self.cy0 + dy, size, font, paint(ink, 0.92 * a), 0.01, align)
        # grey rows standing for the rest of the note (body copy is never filler words)
        for y0_, n in k.get("rows", ()):
            for i in range(n):
                yy = self.cy0 + y0_ + i * k["size"] * 1.42
                w_ = (self.cw - 2 * m) * (0.62 if i == n - 1 else 0.97 - 0.05 * ((i * 7) % 3) / 2)
                rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(self.cx0 + m, yy - k["size"] * 0.62, w_, k["size"] * 0.5), 10, 10)
                c.drawRRect(rr, paint((196, 190, 180), 0.85 * a))
        lay = self.layout(res)
        # highlights under the words
        for phrase, th in k.get("highlights", ()):
            rects = self.phrase_rects(res, phrase)
            if t < th:
                continue
            tot = sum(rc.width() for rc in rects)
            done = ease_in_out(ramp(t, th, 0.22 + 0.0002 * tot)) * tot
            for rc in rects:
                if done <= 0:
                    break
                wpart = min(rc.width(), done)
                hr = skia.Rect.MakeLTRB(rc.left(), rc.top(), rc.left() + wpart, rc.bottom())
                hp = paint(HILITE, 0.62 * a)
                hp.setBlendMode(skia.BlendMode.kMultiply)
                c.drawRect(hr, hp)
                done -= rc.width()
        for wd, x, y, wl in lay["pos"]:
            dtext(c, res, wd, x, y, lay["fs"], lay["font"], paint(ink, 0.95 * a))


# ------------------------------------------------------------------ the rubber stamp
class InkStamp(Item):
    """A rubber stamp slammed on at t_in: text in a ruled box, red ink, mottled. (x, y) = centre."""
    z = 75

    def __init__(self, text, x, y, size, t_in, rot=-7.0, rgb=STAMP_RED, font="tlabb", t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.text, self.x, self.y, self.size, self.rot, self.rgb, self.font = text, x, y, size, rot, rgb, font

    def cues(self):
        return [("stamp", self.t_in, 0.75, {})]

    def shakes(self):
        return [(self.t_in, 12.0, 0.3)]

    def bounds(self, res):
        w = tw(res, self.text, self.size, self.font, 0.06)
        return skia.Rect.MakeLTRB(self.x - w, self.y - self.size * 2, self.x + w, self.y + self.size * 2)

    def draw(self, c, res, t):
        a = self.fade(t)
        if t < self.t_in or a <= 0:
            return
        u = ramp(t, self.t_in, 0.09)
        s = 1.35 - 0.35 * ease_out_cubic(u)
        a *= min(1.0, u * 2)
        w = tw(res, self.text, self.size, self.font, 0.06)
        ch = cap_h(res, self.font, self.size)
        pad = self.size * 0.32
        c.save()
        c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s); c.translate(-self.x, -self.y)
        box = skia.Rect.MakeLTRB(self.x - w / 2 - pad, self.y - ch / 2 - pad, self.x + w / 2 + pad, self.y + ch / 2 + pad)
        c.saveLayer(box.makeOutset(40, 40), None)
        rr = skia.RRect.MakeRectXY(box, pad * 0.3, pad * 0.3)
        c.drawRRect(rr, paint(self.rgb, 0.9, stroke=self.size * 0.09))
        dtext(c, res, self.text, self.x, self.y + ch / 2, self.size, self.font, paint(self.rgb, 0.9), 0.06, "center")
        c.save(); c.clipRect(box.makeOutset(40, 40))
        tile_rect(c, tex(res, "ink", 512), box.makeOutset(40, 40), 420.0, 31, 17, p=alpha_mask_paint(0.25, 1.0))
        c.restore()
        c.restore()
        c.restore()
        _ = a


# ================================================================== the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="wall.png", bg=BG, grade=(1.04, 1.0, 0.95), grain=0.016, glow=0.05, vignette=0.55, curve=0.14,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    wb = WallBoard()
    film.items[film.items.index(film.board)] = wb
    film.board = wb
    kit.use_look("wall")
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    res = doc.res()
    film._frames = []
    geo = {}

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.3, zmax=1.0, radius=None, anchor="auto"):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F of the frame
        (zoom capped at zmax, times k: k > 1 pushes in on the box's centre)."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        if anchor == "top" or (anchor == "auto" and zh > zw * 1.06 and z < zh):
            cy = y0 + (0.5 - TOP_F) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.55 * FH / z, strength)
        return z

    def ch(font, size):
        return cap_h(res, font, size)

    def paint_(text, x, y, size, t=-5.0, **k):
        return add(Paint(text, x, y, size, t, **k))

    def note(text, x, y, size, t=-5.0, **k):
        k.setdefault("rgb", NOTE)
        k.setdefault("track", 0.04)
        k.setdefault("sound", None)
        k.setdefault("dur", 0.3)
        return add(Paint(text, x, y, size, t, font="tlabb", **k))

    def hook(x, y, s=HOOK_S):
        return add(Hook(x, y, s))

    def row(text, size, y, font="tlabb", **k):
        d = dict(text=text, size=size, y=y, font=font)
        d.update(k)
        return d

    # ============================================================ LEFT COLUMN
    # ------------------------------------------------ A  HOOK (frame 0): line 1, and the loop
    t1_one = W(1, "one") - 0.08
    A0 = 0.0
    s_sb = fit(res, "STARBUCKS", CW, "paint", 0.02, cap=900)
    y_sb = A0 + 120 + ch("paint", s_sb)
    paint_("STARBUCKS", XL, y_sb, s_sb, align="center")
    s_ab = fit(res, "A BANK?", CW, "paint", 0.02, cap=1500)
    y_ab = y_sb + 0.26 * s_ab + ch("paint", s_ab)
    paint_("A BANK?", XL, y_ab, s_ab, rgb=BRASS_P, align="center")
    hkA = hook(XL, y_ab + 300)
    # the big ticket: $1.7B held; its stub: 0% interest paid on it
    wA = CW
    s_held = fit(res, "HELD FOR CUSTOMERS", wA * 0.8, "tlabb", 0.04, cap=250)
    s_17 = fit(res, F.BAL_TXT, wA * 0.82, "tick", 0.0, cap=1250)
    s_owed = fit(res, f"OWED IN DRINKS · {F.DATE_TXT}", wA * 0.84, "tlabb", 0.04, cap=210)
    s_ip = fit(res, "INTEREST PAID ON IT", wA * 0.8, "tlabb", 0.04, cap=250)
    s_0 = fit(res, F.CARD_RATE_TXT, wA * 0.5, "tick", 0.0, cap=760)
    yA = 210 + ch("tlabb", s_held)
    yA_17 = yA + 120 + ch("tick", s_17)
    yA_ow = yA_17 + 160 + ch("tlabb", s_owed)
    yA_perf = yA_ow + 150
    yA_ip = yA_perf + 150 + ch("tlabb", s_ip)
    yA_0 = yA_ip + 110 + ch("tick", s_0)
    hA = yA_0 + 170
    tkA = add(Ticket(hkA.hang(), wA, hA, [
        row("HELD FOR CUSTOMERS", s_held, yA, track=0.04),
        row(F.BAL_TXT, s_17, yA_17, font="tick", track=0.0, pulses=(t1_one,)),
        row(f"OWED IN DRINKS · {F.DATE_TXT}", s_owed, yA_ow, track=0.04),
        dict(perf=yA_perf),
        row("INTEREST PAID ON IT", s_ip, yA_ip, rgb=INK_NAVY, track=0.04),
        row(F.CARD_RATE_TXT, s_0, yA_0, font="tick", rgb=INK_NAVY, track=0.0),
    ], paper=BUFF, ink=INK_RED, rest=-0.6))
    A1 = tkA.y0 + hA + 60
    boxA = (LX0 - 120, A0 - 40, LX1 + 120, A1 + 40)
    geo["A"] = (A0, A1)

    def a_key(t, k=1.0, rot=-0.3, strength=0.24):
        return frame(t, *boxA, rot=rot, k=k, strength=strength, light=(XL, (A0 + A1) / 2 + 300))

    zA = a_key(0.0)
    a_key(t1_one + 0.2, k=1.02, rot=-0.2)
    a_key(E(1) + 0.02, k=1.035, rot=-0.12, strength=0.26)

    # B starts below what A's frame shows down to the caption band (65.5 %): the loop's last frame = frame 0
    zA_ = min(1.0, (RIGHT_F - LEFT_F) * FW / (boxA[2] - boxA[0]), (BOT_F - TOP_F) * FH / (boxA[3] - boxA[1]))
    a_bottom = (boxA[1] + boxA[3]) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / zA_ + (0.66 - 0.5) * FH / zA_

    # ------------------------------------------------ B  WHAT'S ON THE HOOKS (line 2)
    t2 = L(2)
    t_gift, t_app, t_unused = W(2, "gift") - 0.05, W(2, "app") - 0.05, W(2, "unused") - 0.05
    B0 = max(A1 + GAP, a_bottom + 150)
    s_bh = fit(res, "WHAT'S ON THE HOOKS", CW, "paint", 0.02, cap=420)
    y_bh = B0 + 100 + ch("paint", s_bh)
    paint_("WHAT'S ON THE HOOKS", XL, y_bh, s_bh, t2 - 0.2, align="center")
    y_hk = y_bh + 260
    ph_w = 1900.0
    hkP = hook(LX0 + 40 + ph_w * 1.04 / 2, y_hk)
    p1_asp = (0.66 * 1023) / (0.63 * 678)
    hgB = add(ClipHanger(hkP.hang(), ph_w * 1.04, dict(kind="photo", key="P01", aspect=p1_asp, border=0.035, bottom=0.13,
                                                         caption=("A STARBUCKS CARD", 150)), t_in=t2 - 0.15, rest=0.5))
    tag_w, tag_h = 1380.0, 470.0
    xt = LX1 - tag_w / 2
    s_tag = min(fit(res, txt, tag_w * 0.84, "tlabb", 0.04, cap=270) for txt in ("GIFT CARDS", "THE APP", "UNUSED STARS"))
    tags = []
    for i, (txt, tt, pap) in enumerate((("GIFT CARDS", t_gift, SALMON), ("THE APP", t_app, BLUE), ("UNUSED STARS", t_unused, PINK))):
        hk = hook(xt, y_hk + i * 910, s=220.0)
        tags.append(add(Ticket(hk.hang(), tag_w, tag_h, [row(txt, s_tag, tag_h * 0.5 + ch("tlabb", s_tag) * 0.5 + 40, track=0.04)],
                               t_in=tt, paper=pap, ink=INK_NAVY, string=40.0, rest=(-0.8, 0.6, -0.4)[i], seed=10 + i, swing=11.0)))
    B_mid = max(hgB.cy0 + hgB.ch, tags[-1].y0 + tag_h)
    s_sum = fit(res, "= " + F.BAL_TXT, CW, "paint", 0.02, cap=820)
    y_sum = B_mid + 330 + ch("paint", s_sum)
    paint_("= " + F.BAL_TXT, XL, y_sum, s_sum, W(2, "Stars") + 0.3, rgb=BRASS_P, align="center")
    B1 = y_sum + 80
    geo["B"] = (B0, B1)
    boxB = (LX0 - 120, B0 - 40, LX1 + 120, B1 + 40)

    # ------------------------------------------------ C  IN / OUT (lines 3, 4): two rolls of tickets, to scale
    t3, t4 = L(3), L(4)
    t_fif3, t_out4 = W(3, "fifteen") - 0.05, W(4, "out") - 0.05
    t_near4 = W(4, "Nearly") - 0.05
    C0 = B1 + GAP
    s_fy = fit(res, F.FY_TXT, CW, "paint", 0.02, cap=330)
    y_fy = C0 + 80 + ch("paint", s_fy)
    paint_(F.FY_TXT, XL, y_fy, s_fy, t3 - 0.25, align="center", rgb=NOTE)
    s_lab = 470
    s_val = fit(res, F.IN_TXT, CW * 0.56, "paint", 0.02, cap=900)
    x_roll = LX0 + 260
    strip_h = 520.0
    L_in = LX1 - (x_roll + 210)                 # the in strip reaches the column's right edge
    # IN
    y_in = y_fy + 300 + ch("paint", s_val)
    paint_("IN", LX0, y_in, s_lab, t3 - 0.1)
    v_in = paint_(F.IN_TXT, LX1, y_in, s_val, t_fif3, rgb=BRASS_P, align="right", q_from=t3 - 0.1)
    y_rin = y_in + 260
    roll_in = add(TicketRoll(x_roll, y_rin, L_in, strip_h, t_fif3 - 0.1, dur=1.0, paper=BUFF, ink=INK_RED))
    s_n = fit(res, "LOADED ON CARDS OR EARNED AS STARS", CW, "tlabb", 0.04, cap=230)
    y_nin = y_rin + strip_h + 230 + ch("tlabb", s_n)
    note("LOADED ON CARDS OR EARNED AS STARS", LX0, y_nin, s_n, t_fif3 + 0.5)
    # OUT
    y_out = y_nin + 330 + ch("paint", s_val)
    paint_("OUT", LX0, y_out, s_lab, t_near4 - 0.1)
    v_out = paint_(F.OUT_TXT, LX1, y_out, s_val, t_out4, rgb=BRASS_P, align="right", q_from=t_near4 - 0.1)
    y_rout = y_out + 260
    roll_out = add(TicketRoll(x_roll, y_rout, L_in * F.FR_OUT, strip_h, t_near4 + 0.05, dur=1.0, paper=SALMON, ink=INK_NAVY))
    y_nout = y_rout + strip_h + 230 + ch("tlabb", s_n)
    note("REDEEMED, OR COUNTED AS BREAKAGE", LX0, y_nout, s_n, t_out4 + 0.35)
    C1 = y_nout + 120
    geo["C"] = (C0, C1)
    boxC = (LX0 - 120, C0 - 40, LX1 + 120, C1 + 40)
    boxCt = (LX0 - 120, C0 - 40, LX1 + 120, y_nin + 120)

    # ------------------------------------------------ D  ON THE BOOKS (line 5): the 10-K page (a recreation)
    t5 = L(5)
    t_def5, t_bec5 = W(5, "deferred") - 0.05, W(5, "becomes") - 0.05
    D0 = C1 + GAP
    s_dh = fit(res, "ON THE BOOKS", CW, "paint", 0.02, cap=520)
    y_dh = D0 + 100 + ch("paint", s_dh)
    paint_("ON THE BOOKS", XL, y_dh, s_dh, t5 - 0.3, align="center")
    hkD = hook(XL, y_dh + 260)
    pg_w = CW * 0.96
    fs_doc = 168.0
    page = dict(kind="doc", h=2550.0, size=fs_doc, margin=0.075,
                header=(("STARBUCKS CORPORATION", 150, "docb", 230, "center"), ("FORM 10-K", 120, "doc", 400, "center")),
                rows=((640, 3),), sentence=F.QUOTE_DEFERRED + ".", sentence_y=640 + 3 * fs_doc * 1.42 + 60,
                highlights=(("recorded as deferred revenue", t_def5 + 0.15), ("recognized as revenue upon redemption", t_bec5)))
    hgD = add(ClipHanger(hkD.hang(), pg_w * 1.04, page, t_in=t5 - 0.2, rest=-0.4))
    lay = hgD.layout(res)
    y_rows2 = lay["y_end"] - hgD.cy0 + fs_doc * 1.42 + 40
    page["rows"] = ((640, 3), (y_rows2, 2))
    page["h"] = y_rows2 + fs_doc * 1.42 + 200
    hgD.ch = page["h"]
    s_rec = fit(res, "RECREATION · 10-K NOTE 1, FISCAL 2026", CW * 0.9, "tlabb", 0.04, cap=190)
    y_rec = hgD.cy0 + page["h"] + 120 + ch("tlabb", s_rec)
    note("RECREATION · 10-K NOTE 1, FISCAL 2026", XL, y_rec, s_rec, t5 + 0.2, align="center")
    D1 = y_rec + 100
    geo["D"] = (D0, D1)
    boxD = (LX0 - 120, D0 - 40, LX1 + 120, D1 + 40)
    s_top = lay["pos"][0][2] - fs_doc * 1.2
    s_bot = lay["y_end"] + fs_doc * 0.5
    boxDs = (hgD.cx0 - 60, s_top - 500, hgD.cx0 + hgD.cw + 60, s_bot + 420)

    # ------------------------------------------------ E  THE DEAL (line 6): the double ticket tears
    t6 = L(6)
    t_pay6, t_latte6 = W(6, "pay") - 0.05, W(6, "latte") - 0.05
    E0 = D1 + GAP
    s_eh = fit(res, "THE DEAL", CW, "paint", 0.02, cap=560)
    y_eh = E0 + 100 + ch("paint", s_eh)
    paint_("THE DEAL", XL, y_eh, s_eh, t6 - 0.3, align="center")
    hkE = hook(XL, y_eh + 260)
    wE = CW
    s_e1 = fit(res, "YOUR MONEY", wE * 0.6, "tlabb", 0.04, cap=300)
    s_e2 = fit(res, "PAID TODAY", wE * 0.86, "tick", 0.0, cap=800)
    s_e3 = fit(res, "A LATTE, LATER", wE * 0.86, "tick", 0.0, cap=800)
    s_e2 = s_e3 = min(s_e2, s_e3)
    yE1 = 220 + ch("tlabb", s_e1)
    yE2 = yE1 + 120 + ch("tick", s_e2)
    yE_perf = yE2 + 220
    yE3 = yE_perf + 220 + ch("tlabb", s_e1)
    yE4 = yE3 + 120 + ch("tick", s_e3)
    hE = yE4 + 220
    tkE = add(Ticket(hkE.hang(), wE, hE, [
        row("YOUR MONEY", s_e1, yE1, track=0.04),
        row("PAID TODAY", s_e2, yE2, font="tick", track=0.0),
        dict(perf=yE_perf),
        row("YOUR STUB", s_e1, yE3, rgb=INK_NAVY, track=0.04),
        row("A LATTE, LATER", s_e3, yE4, font="tick", rgb=INK_NAVY, track=0.0),
    ], t_in=t6 - 0.15, paper=WHITE_C, ink=INK_RED, rest=0.4, tear=(yE_perf, t_latte6, (-140.0, 330.0, -5.0)), seed=21))
    E1 = tkE.y0 + hE + 360
    geo["E"] = (E0, E1)
    boxE = (LX0 - 120, E0 - 40, LX1 + 120, E1 + 40)

    # ============================================================ RIGHT COLUMN (top down: I, H, G, F)
    # ------------------------------------------------ I  THE LESSON (lines 12, 13)
    t12, t13 = L(12), L(13)
    t_les, t_int12, t_load12 = W(12, "lesson") - 0.05, W(12, "interest") - 0.05, W(12, "only") - 0.3
    t_paid13, t_del13 = W(13, "paid") - 0.05, W(13, "deliver") - 0.05
    I0 = 0.0
    s_ih = fit(res, "THE LESSON", CW, "paint", 0.02, cap=760)
    y_ih = I0 + 120 + ch("paint", s_ih)
    paint_("THE LESSON", XR, y_ih, s_ih, t12 - 0.2, align="center")
    hkI1 = hook(XR, y_ih + 280)
    wI = CW
    s_i1 = fit(res, "PRELOADED MONEY EARNS", wI * 0.84, "tlabb", 0.04, cap=250)
    s_i2 = fit(res, "0% INTEREST", wI * 0.84, "tick", 0.0, cap=600)
    s_i3 = fit(res, "LOAD WHAT YOU'LL SPEND", wI * 0.86, "tlabb", 0.04, cap=300)
    yI1 = 220 + ch("tlabb", s_i1)
    yI2 = yI1 + 120 + ch("tick", s_i2)
    yI_perf = yI2 + 200
    yI3 = yI_perf + 180 + ch("tlabb", s_i3)
    hI = yI3 + 200
    tkI1 = add(Ticket(hkI1.hang(), wI, hI, [
        row("PRELOADED MONEY EARNS", s_i1, yI1, track=0.04),
        row("0% INTEREST", s_i2, yI2, font="tick", track=0.0, t=t_int12),
        dict(perf=yI_perf),
        row("LOAD WHAT YOU'LL SPEND", s_i3, yI3, rgb=INK_NAVY, track=0.04, t=t_load12),
    ], t_in=t_les, paper=BUFF, ink=INK_RED, rest=-0.5, seed=31))
    y_i2h = tkI1.y0 + hI + 230
    hkI2 = hook(XR, y_i2h)
    s_j1 = min(fit(res, txt, wI * 0.84, "tick", 0.0, cap=620) for txt in ("PAID NOW,", "DELIVERS LATER"))
    s_j3 = fit(res, "A BUSINESS MODEL TO STUDY", wI * 0.84, "tlabb", 0.04, cap=240)
    yJ1 = 220 + ch("tick", s_j1)
    yJ2 = yJ1 + 150 + ch("tick", s_j1)
    yJ_perf = yJ2 + 200
    yJ3 = yJ_perf + 170 + ch("tlabb", s_j3)
    hJ = yJ3 + 190
    tkI2 = add(Ticket(hkI2.hang(), wI, hJ, [
        row("PAID NOW,", s_j1, yJ1, font="tick", track=0.0),
        row("DELIVERS LATER", s_j1, yJ2, font="tick", track=0.0, rgb=INK_NAVY, t=t_del13),
        dict(perf=yJ_perf),
        row("A BUSINESS MODEL TO STUDY", s_j3, yJ3, rgb=INK_BLK, track=0.04, t=t_del13 + 0.35),
    ], t_in=t_paid13 - 0.1, paper=PINK, ink=INK_RED, rest=0.5, seed=32))
    I1 = tkI2.y0 + hJ + 60
    geo["I"] = (I0, I1)
    boxIt = (RX0 - 120, I0 - 40, RX1 + 120, tkI1.y0 + hI + 60)
    boxIb = (RX0 - 120, tkI1.y0 - 400, RX1 + 120, I1 + 40)

    # ------------------------------------------------ H  A BANK? NOT QUITE (line 11)
    t11 = L(11)
    t_bank11, t_not11, t_pre11, t_int11 = W(11, "bank") - 0.05, W(11, "Not") - 0.05, W(11, "prepaid") - 0.05, W(11, "interest") - 0.05
    H0 = I1 + GAP
    s_hh = fit(res, "A BANK?", CW, "paint", 0.02, cap=860)
    y_hh = H0 + 120 + ch("paint", s_hh)
    paint_("A BANK?", XR, y_hh, s_hh, t_bank11, rgb=BRASS_P, align="center")
    hkH = hook(XR, y_hh + 260)
    p2_asp = (0.70 * 1024) / 683
    hp_w = CW * 0.72
    hgH = add(ClipHanger(hkH.hang(), hp_w * 1.04, dict(kind="photo", key="P02", aspect=p2_asp, border=0.035, bottom=0.2),
                         t_in=t11 - 0.15, rest=-0.5))
    b_ = 0.035 * hgH.cw
    st_y = hgH.cy0 + b_ + (hgH.cw - 2 * b_) / p2_asp + (hgH.ch - b_ - (hgH.cw - 2 * b_) / p2_asp) * 0.5
    sx_, sy_ = hgH.local(hgH.hx, st_y)
    s_stamp = fit(res, "NOT QUITE", hgH.cw * 0.62, "tlabb", 0.06, cap=300)
    add(InkStamp("NOT QUITE", sx_, sy_, s_stamp, t_not11, rot=-5.0))
    s_pre = fit(res, "PREPAID MONEY", CW, "paint", 0.02, cap=480)
    y_pre = hgH.cy0 + hgH.ch + 230 + ch("paint", s_pre)
    paint_("PREPAID MONEY", XR, y_pre, s_pre, t_pre11, align="center")
    s_held = fit(res, "HELD AT 0% INTEREST", CW, "paint", 0.02, cap=420)
    y_h0 = y_pre + 0.3 * s_held + ch("paint", s_held)
    paint_("HELD AT 0% INTEREST", XR, y_h0, s_held, t_int11 - 0.2, rgb=BRASS_P, align="center")
    H1 = y_h0 + 100
    geo["H"] = (H0, H1)
    boxH = (RX0 - 120, H0 - 40, RX1 + 120, H1 + 40)

    # ------------------------------------------------ G  NEVER CLAIMED (line 9), BREAKAGE $222M (line 10)
    t9, t10 = L(9), L(10)
    t_nev9, t_brk9 = W(9, "never") - 0.05, W(9, "breakage") - 0.05
    t_two10, t_rev10 = W(10, "two") - 0.05, W(10, "revenue") - 0.05
    G0 = H1 + GAP
    s_gh = fit(res, "NEVER CLAIMED", CW, "paint", 0.02, cap=560)
    y_gh = G0 + 100 + ch("paint", s_gh)
    paint_("NEVER CLAIMED", XR, y_gh, s_gh, t_nev9, align="center")
    cols, rows_ = 5, 4
    pitch_x = CW / cols
    pitch_y = 690.0
    gw, gh_ = pitch_x * 0.84, 380.0
    rng = np.random.default_rng(118)
    keep = {(1, 2), (3, 0)}
    order = [(i, j) for j in range(rows_) for i in range(cols) if (i, j) not in keep]
    rng.shuffle(order)
    papers = [BUFF, SALMON, PINK, BLUE, WHITE_C]
    span = max(0.6, (t_nev9 + 0.45) - (t9 + 0.3))
    s_ill = 160
    note("ILLUSTRATION", XR, y_gh + 150 + ch("tlabb", s_ill), s_ill, t9 + 0.1, align="center", alpha=0.7, t_out=t10 - 0.3)
    y_g0 = y_gh + 150 + ch("tlabb", s_ill) + 170
    small_rows = None
    for j in range(rows_):
        for i in range(cols):
            x = RX0 + pitch_x * (i + 0.5)
            hk = hook(x, y_g0 + j * pitch_y, s=170.0)
            s_ck = 100.0
            small_rows = [row("CHECK", s_ck, gh_ * 0.5 + 34 + ch("tlabb", s_ck) * 0.5, track=0.12)]
            ct = None if (i, j) in keep else t9 + 0.3 + span * (order.index((i, j)) / max(1, len(order) - 1)) ** 1.3
            add(Ticket(hk.hang(), gw, gh_, small_rows, paper=papers[(i + 2 * j) % 5], ink=(INK_RED, INK_NAVY)[(i + j) % 2],
                       string=50.0, rest=((i * 7 + j * 3) % 5 - 2) * 0.6, claim=ct, seed=40 + i + j * cols,
                       sound="auto" if ct is not None and order.index((i, j)) % 4 == 0 else None))
    y_gb = y_g0 + (rows_ - 1) * pitch_y + 170 * 1.42 + 50 + gh_
    s_brk = fit(res, "BREAKAGE", CW, "paint", 0.02, cap=900)
    y_brk = y_gb + 330 + ch("paint", s_brk)
    paint_("BREAKAGE", XR, y_brk, s_brk, t_brk9, rgb=BRASS_P, align="center")
    s_gn = fit(res, "US CARDS: NO EXPIRATION DATE", CW * 0.8, "tlabb", 0.04, cap=210)
    y_gn = y_brk + 170 + ch("tlabb", s_gn)
    note("US CARDS: NO EXPIRATION DATE", XR, y_gn, s_gn, t_brk9 + 0.45, align="center", t_out=E(10) - 0.15)
    # line 10: the revenue ticket
    hkG = hook(XR, y_gn + 260)
    wG = CW
    s_g1 = fit(res, f"BREAKAGE REVENUE · {F.FY_TXT}", wG * 0.84, "tlabb", 0.04, cap=230)
    s_g2 = fit(res, F.BREAK_TXT, wG * 0.8, "tick", 0.0, cap=1000)
    s_g3 = fit(res, f"{F.BREAK_CO_TXT} COMPANY-OPERATED STORES", wG * 0.84, "tlabb", 0.04, cap=200)
    yG1 = 220 + ch("tlabb", s_g1)
    yG2 = yG1 + 130 + ch("tick", s_g2)
    yG_perf = yG2 + 190
    yG3 = yG_perf + 160 + ch("tlabb", s_g3)
    yG4 = yG3 + 0.45 * s_g3 + ch("tlabb", s_g3)
    hG = yG4 + 190
    tkG = add(Ticket(hkG.hang(), wG, hG, [
        row(f"BREAKAGE REVENUE · {F.FY_TXT}", s_g1, yG1, track=0.04),
        row(F.BREAK_TXT, s_g2, yG2, font="tick", track=0.0, t=t_two10, q_from=t10 - 0.1),
        dict(perf=yG_perf),
        row(f"{F.BREAK_CO_TXT} COMPANY-OPERATED STORES", s_g3, yG3, rgb=INK_NAVY, track=0.04, t=t_rev10),
        row(f"+ {F.BREAK_LIC_TXT} LICENSED STORES", s_g3, yG4, rgb=INK_NAVY, track=0.04, t=t_rev10 + 0.25, sound=False),
    ], t_in=t10 - 0.1, paper=BUFF, ink=INK_RED, rest=0.4, seed=51))
    G1 = tkG.y0 + hG + 60
    geo["G"] = (G0, G1)
    boxGt = (RX0 - 120, G0 - 40, RX1 + 120, y_gn + 120)
    boxGb = (RX0 - 120, y_gb + 100, RX1 + 120, G1 + 40)

    # ------------------------------------------------ F  INTEREST STARBUCKS PAYS (lines 7, 8)
    t7, t8 = L(7), L(8)
    t_five7, t_card8, t_zero8 = W(7, "five") - 0.05, W(8, "card") - 0.05, W(8, "zero") - 0.05
    F0 = G1 + GAP + 300
    s_fh = fit(res, "INTEREST STARBUCKS PAYS", CW, "paint", 0.02, cap=420)
    y_fh = F0 + 100 + ch("paint", s_fh)
    paint_("INTEREST STARBUCKS PAYS", XR, y_fh, s_fh, t7 - 0.25, align="center")
    hkF1 = hook(XR, y_fh + 260)
    wF = CW
    s_f1 = fit(res, "ON ITS DEBT", wF * 0.8, "tlabb", 0.04, cap=280)
    s_f2 = fit(res, F.INT_TXT, wF * 0.8, "tick", 0.0, cap=900)
    s_f3 = fit(res, F.FY_TXT, wF * 0.6, "tlabb", 0.04, cap=210)
    yF1 = 220 + ch("tlabb", s_f1)
    yF2 = yF1 + 130 + ch("tick", s_f2)
    yF3 = yF2 + 150 + ch("tlabb", s_f3)
    hF = yF3 + 190
    tkF1 = add(Ticket(hkF1.hang(), wF, hF, [
        row("ON ITS DEBT", s_f1, yF1, track=0.04),
        row(F.INT_TXT, s_f2, yF2, font="tick", track=0.0, t=t_five7, q_from=t7),
        row(F.FY_TXT, s_f3, yF3, track=0.04, rgb=INK_BLK),
    ], t_in=t7 - 0.1, paper=SALMON, ink=INK_RED, rest=-0.5, seed=61))
    hkF2 = hook(XR, tkF1.y0 + hF + 230)
    s_k1 = fit(res, "ON YOUR CARD MONEY", wF * 0.8, "tlabb", 0.04, cap=280)
    s_k2 = fit(res, F.CARD_INT_TXT, wF * 0.5, "tick", 0.0, cap=900)
    yK1 = 220 + ch("tlabb", s_k1)
    yK2 = yK1 + 130 + ch("tick", s_k2)
    hK = yK2 + 210
    tkF2 = add(Ticket(hkF2.hang(), wF, hK, [
        row("ON YOUR CARD MONEY", s_k1, yK1, track=0.04),
        row(F.CARD_INT_TXT, s_k2, yK2, font="tick", track=0.0, t=t_zero8, q_from=t_card8),
    ], t_in=t_card8 - 0.15, paper=BLUE, ink=INK_NAVY, rest=0.5, seed=62))
    F1 = tkF2.y0 + hK + 60
    geo["F"] = (F0, F1)
    boxF = (RX0 - 120, F0 - 40, RX1 + 120, F1 + 40)
    boxFt = (RX0 - 120, F0 - 40, RX1 + 120, tkF1.y0 + hF + 60)

    # ============================================================ camera
    # line 2: B
    frame(t2 + 0.2, *boxB, rot=0.2, strength=0.3)
    frame(t_unused + 0.3, *boxB, rot=0.12, k=1.012, strength=0.3)
    frame(E(2) + 0.05, *boxB, rot=0.08, k=1.02, strength=0.3)
    # lines 3-4: C
    frame(t3 + 0.25, *boxCt, rot=-0.2, strength=0.3)
    frame(t_fif3 + 0.6, *boxCt, rot=-0.12, k=1.012, strength=0.3)
    frame(t4 + 0.05, *boxC, rot=-0.08, strength=0.3)
    frame(E(4) + 0.1, *boxC, rot=-0.04, k=1.015, strength=0.3)
    # line 5: D, the page, then into the sentence
    frame(t5 + 0.12, *boxD, rot=0.15, strength=0.3)
    frame(t_bec5 - 0.35, *boxD, rot=0.1, k=1.012, strength=0.3)
    frame(t_bec5 + 0.3, *boxDs, rot=0.07, strength=0.34, zmax=1.4)
    frame(E(5) + 0.05, *boxDs, rot=0.05, k=1.02, strength=0.34, zmax=1.4)
    # line 6: E
    frame(t6 + 0.2, *boxE, rot=-0.15, strength=0.3)
    frame(t_latte6 + 0.35, *boxE, rot=-0.08, k=1.01, strength=0.3)
    frame(E(6) + 0.05, *boxE, rot=-0.05, k=1.018, strength=0.3)
    # lines 7-8: F (right column, bottom)
    frame(t7 + 0.25, *boxFt, rot=0.15, strength=0.3)
    frame(t_five7 + 0.4, *boxFt, rot=0.1, k=1.012, strength=0.3)
    frame(t8 + 0.1, *boxF, rot=0.05, strength=0.3)
    frame(E(8) + 0.05, *boxF, rot=0.02, k=1.015, strength=0.3)
    # lines 9-10: G
    frame(t9 + 0.2, *boxGt, rot=-0.15, strength=0.3)
    frame(t_brk9 + 0.3, *boxGt, rot=-0.08, k=1.012, strength=0.3)
    frame(t10 + 0.15, *boxGb, rot=0.1, strength=0.3, anchor="center")
    frame(t_two10 + 0.4, *boxGb, rot=0.06, k=1.012, strength=0.3, anchor="center")
    frame(E(10) + 0.05, *boxGb, rot=0.04, k=1.02, strength=0.3, anchor="center")
    # the whole wall, on "So, a bank?"
    zW = (RIGHT_F - LEFT_F) * FW / (RX1 - LX0 + 400)
    hW = (BOT_F - TOP_F) * FH / zW
    yW0 = (A1 + B0) / 2 + 220 + (TOP_F - 0.066) * FH / zW    # the frame's clean top edge falls between A and B
    boxAll = (LX0 - 200, yW0, RX1 + 200, yW0 + hW)
    yW = yW0 + hW / 2
    frame(E(10) + 0.45, *boxAll, rot=0.0, strength=0.12, light=(XR - 800, yW), anchor="center")
    frame(t_bank11 + 0.1, *boxAll, rot=0.0, k=1.01, strength=0.12, light=(XR - 800, yW), anchor="center")
    # line 11: H
    frame(t_not11 - 0.02, *boxH, rot=0.15, strength=0.3)
    frame(t_pre11 + 0.3, *boxH, rot=0.1, k=1.01, strength=0.3)
    frame(E(11) + 0.05, *boxH, rot=0.06, k=1.018, strength=0.3)
    # lines 12-13: I
    frame(t12 + 0.25, *boxIt, rot=-0.15, strength=0.3)
    frame(t_load12 + 0.35, *boxIt, rot=-0.08, k=1.012, strength=0.3)
    frame(E(12) + 0.02, *boxIt, rot=-0.05, k=1.02, strength=0.3)
    frame(t13 + 0.3, *boxIb, rot=0.1, strength=0.3)

    # ============================================================ the loop: left onto the frame-0 key of A
    hold0 = math.ceil((dur - 0.6) * 30) / 30
    t_A = hold0 - 0.06
    t_back = t_A - 0.62
    frame(t_back, *boxIb, rot=0.06, k=1.015, strength=0.3)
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
    assert t_A < hold[0] - 0.05 and t_back > t_del13 + 0.15, ("no room for the loop hold", t_back, t_A, hold[0], t_del13)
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
    # score-like moments: the three figures that carry the story land with a soft hit
    film.cue("impact", t_five7 + 0.02, 0.32)
    film.cue("impact", t_zero8 + 0.02, 0.3)
    film.cue("impact", t_two10 + 0.02, 0.32)
    film.cue("riser", E(10) - 0.9, 0.22, dur=1.0)
    film._zA = zA
    film._layout = geo
    film._timing_report = T.report()
    _ = (v_in, v_out, roll_in, roll_out, tags, small_rows)
    return film
