"""145: CAN A RAISE PUSH YOU INTO A HIGHER TAX BRACKET? THE MATH.  Vertical Short (1080x1920) on this film's own world,
THE LECTURE THEATRE AFTER CLASS (make_board.py textures): the front wall of a university lecture theatre at night. A
triple-tier sliding chalkboard of dark green-black slate hangs in a honey-oak frame on a board-formed concrete wall,
each slate over an aluminium chalk tray (white, yellow and pink sticks, felt erasers) and an oak rail; above it a
projector-screen case and a round wall clock; a wooden blackboard ruler, protractor, compass and set square hang on the
concrete beside the frame; a few downlights leave warm pools on the slate. Everything on the board is written or drawn
in chalk, as a lecturer would: white for the working, pink for the 22% (the dollars above the line), yellow for the
answer (12.4%). Eraser smudges stay where something was wiped.

  THE IDEA    frame 0: the top-left slate: CAN A RAISE PUSH YOU INTO A HIGHER TAX BRACKET?, YOUR BRACKET 22% (pink),
              YOUR TAX ? (yellow), and 12.4% is chalked over the ? on 'twelve'. The middle slate: THE RULE, an income
              column grows past a dashed LINE (a raise); only the part above the line is hatched pink (HIGHER RATE).
              The bottom slate, THE MATH: TRUE SCALE, taxable income runs UP (1 world px = $20) and the rate ACROSS
              (1 point = 75 px), so each hatched band's AREA is its tax: 10% up to $12,400, 12% up to $50,400, and a
              thin pink 22% band for just the last $4,600 of $55,000. The band taxes ($1,240, $4,560, $1,012) are
              chalked in and $6,812 lands; then the bands level out into one flat block of the same area: 12.4%
              (yellow) against the dashed 22% bracket. Whip across: +$100 as 100 chalk squares, 22 shaded pink: $22.
              Up: TAKE-HOME STILL GOES UP (brackets only; cliffs are separate). Up: the lesson, MARGINAL 22% FOR
              DECISIONS, AVERAGE 12.4% FOR BUDGETING. Pull back over the whole wall; back to the first slate, where
              12.4% is wiped back to ? as the question is asked again (the loop).
  THE TYPE    Cabin Sketch Bold (the question, the figures: a chalk-drawn face), Kalam Bold (handwritten labels),
              Patrick Hand (notes, axis labels), Barlow Condensed SemiBold (the fixed lines). Every figure comes from
              facts.py; a figure appears whole on its spoken word (a chalk ? until then where its slot shows earlier),
              never rolling or written digit by digit.
  Layout (x: XL / XR columns, y: tops of the three slates, y down):
      XL  A hook (tier 0)      1, 13 | F the lesson (tier 0)     12
      XL  B the rule (tier 1)  2     | E take-home (tier 1)      11
      XL  C the math (tier 2)  3-9   | D the raise (tier 2)      10
Camera: A -> B -> C (down the left) -> whip across -> D -> E -> F (up the right) -> wide over the whole wall -> A = the
frame-0 key; the last 0.6 s hold it frame by frame (the handheld wobble cancelled, as 128-144). World units are 4K px at
zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Resting frames keep lettering between 7 % and 64 % of the
height and 5 % and 88 % of the width; Band redraws the empty wall below 65.5 % and a dark fade above 6.1 % (captions,
the fixed lines, player icons).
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
from engine import (SAMPLING, Film, Item, ease_in_out, ease_out_cubic, paint, partial_path, ramp,  # noqa: E402
                    text_width)

# ------------------------------------------------------------------ the look
BG = (22, 23, 22)
DIM = (4, 6, 6)
SLATE = (27, 35, 32)
WHITE = (236, 236, 226)
YELLOW = (248, 216, 96)
PINK = (246, 128, 158)
GREYCH = (178, 186, 180)          # half-pressed chalk (notes)
OAK = (168, 120, 68)
ALU = (176, 182, 186)
WARM = (255, 214, 160)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XL, XR = -2300.0, 2300.0          # column centres
HW = 1700.0                       # half width of a cluster's writing area
SX0, SX1 = -4500.0, 4500.0        # slate left / right
BH = 5700.0                       # slate height
PITCH = 6300.0                    # tier pitch: slate, tray, rail
TY = (0.0, PITCH, 2 * PITCH)      # slate tops
FRAME = 270.0                     # outer oak frame
TRAY_H, RAIL_H = 170.0, 430.0
Y_TOP = -480.0                    # top of the oak header
Y_BOT = TY[2] + BH + TRAY_H + RAIL_H

LOOP = None

# ------------------------------------------------------------------ helpers (as in films 120-144)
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


def grain_out(c, res, rect, a, salt=0.0):
    """Knock the chalk's porosity out of what was just drawn in the current layer."""
    p = skia.Paint(AntiAlias=True)
    p.setBlendMode(skia.BlendMode.kDstOut)
    p.setAlphaf(min(1.0, a))
    tile_rect(c, tex(res, "chalk", 512), rect, BOARD.CHALK_W, 113.0 * salt, 61.0 * salt, p)


def chalk_paint(rgb, a, w):
    p = paint(rgb, a, stroke=w)
    p.setStrokeCap(skia.Paint.kRound_Cap)
    p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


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


class Chalk(It):
    """Chalk lettering. Written at t_in: it wipes on left to right in `write` seconds (the stick moving; 0 = at once,
    with a small tap). A figure may wait as a chalk placeholder `ph` (e.g. '?') from t_in until t_land, when the
    placeholder is wiped and the figure is chalked whole with a small jolt; it never shows any other number. t_mask: the
    figure is wiped and the placeholder written back (the loop). t_erase: wiped off for good (a soft smudge stays, which
    never reads as text). smudge0: a smudge already sits under it at t_in (as at the loop). pulse: emphasis jolts."""
    z = 70

    def __init__(self, text, x, y, size, font="hand2", rgb=WHITE, t_in=-5.0, align="center", track=0.0, write=None,
                 t_land=None, ph=None, t_mask=None, max_w=None, t_out=None, t_erase=None, rot=0.0, pulse=(),
                 ph_rgb=None, grain=0.5, sound=True, z=None, halo=False, smudge0=False):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.font, self.rgb = text, x, y, size, font, rgb
        self.align, self.track, self.t_land, self.ph, self.t_mask, self.max_w = align, track, t_land, ph, t_mask, max_w
        self.t_erase, self.rot, self.pulse, self.ph_rgb, self.grain, self.halo = t_erase, rot, pulse, ph_rgb or rgb, grain, halo
        self.smudge0 = smudge0
        n = len(text)
        self.write = (0.0 if t_land is not None else min(0.75, 0.12 + 0.035 * n)) if write is None else write
        self.salt = hsh(int(abs(x) + abs(y)), 5)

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
        top = cap_h(res, self.font, s) * 1.12
        desc = 0.26 if any(ch in text for ch in "gjpqy,()$") else 0.06
        return x0, self.y - top, x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 1200)

    def cues(self):
        out = []
        if self.t_land is not None and self.t_land > 0:
            out.append(("tick", self.t_land, 0.22, {}))
            if self.ph and self.t_in > 0:
                out.append(("pencil", self.t_in, 0.12, {"dur": 0.25}))
        elif self.t_in > 0:
            if self.write > 0.05:
                out.append(("pencil", self.t_in, 0.14, {"dur": round(max(0.2, self.write), 2)}))
            else:
                out.append(("tick", self.t_in, 0.16, {}))
        if self.t_mask is not None:
            out.append(("slide", self.t_mask - 0.1, 0.12, {}))
        if self.t_erase is not None:
            out.append(("slide", self.t_erase, 0.1, {}))
        return out

    def ink(self, c, res, text, x, y, s, a, rgb):
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.box(res, text)
        r = skia.Rect.MakeLTRB(x0 - s * 0.15, y0 - s * 0.15, x1 + s * 0.15, y1 + s * 0.15)
        if self.halo:                                              # wiped slate behind (text over hatching)
            dtext(c, res, text, x, y, s, self.font, paint(SLATE, 0.9 * a, blur=s * 0.16), self.track, self.align)
            dtext(c, res, text, x, y, s, self.font, paint(SLATE, 0.9 * a, blur=s * 0.07), self.track, self.align)
        c.saveLayer(r, None)
        dtext(c, res, text, x, y, s, self.font, paint(rgb, 0.16 * a, blur=max(2.0, s * 0.03)), self.track, self.align)
        dtext(c, res, text, x, y, s, self.font, paint(rgb, 0.94 * a), self.track, self.align)
        grain_out(c, res, r, self.grain, self.salt)
        c.restore()

    def smudge(self, c, res, text, a):
        x0, y0, x1, y1 = self.box(res, text)
        s = self.sz(res)
        rr = rrect(x0 - s * 0.1, y0 - s * 0.05, x1 + s * 0.12, y1 + s * 0.05, s * 0.3)
        c.drawRRect(rr, paint(mix(SLATE, WHITE, 0.10), 0.55 * a, blur=s * 0.22))

    def state(self, t):
        """(text, rgb, jolt, wiped) shown at t, or None. wiped = when the text before it was rubbed out."""
        if self.t_land is None:
            return self.text, self.rgb, None
        if self.t_mask is not None and t >= self.t_mask:
            return (self.ph, self.ph_rgb, self.t_mask) if self.ph else None
        if t < self.t_land:
            return (self.ph, self.ph_rgb, None) if self.ph else None
        return self.text, self.rgb, self.t_land

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        s = self.sz(res)
        c.save()
        if self.rot:
            c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        # smudges of what was wiped here (they never read as text)
        if self.smudge0 and self.ph:
            self.smudge(c, res, self.text, a)
        elif self.t_land is not None and self.ph and t >= self.t_land:
            self.smudge(c, res, self.ph, a * ramp(t, self.t_land, 0.2))
        if self.t_mask is not None and t >= self.t_mask and not self.smudge0:
            self.smudge(c, res, self.text, a)
        if self.t_erase is not None and t >= self.t_erase:
            self.smudge(c, res, self.text, a * ramp(t, self.t_erase, 0.25))
            u = ramp(t, self.t_erase, 0.28)
            if u < 1:                                             # being rubbed out: smears sideways and fades
                st = self.state(t)
                if st:
                    c.save(); c.translate(s * 0.25 * ease_in_out(u), 0)
                    self.ink(c, res, st[0], self.x, self.y, s, a * (1 - u) ** 1.5, st[1])
                    c.restore()
            c.restore()
            return
        st = self.state(t)
        if st is None:
            c.restore()
            return
        text, rgb, jolt = st
        # a wipe of the old text just before a new one is chalked (land / mask): the old fades out fast
        if jolt is not None and t < jolt + 0.12:
            old = self.ph if text == self.text else self.text
            if old:
                self.ink(c, res, old, self.x, self.y, s, a * (1 - ramp(t, jolt, 0.08)), self.ph_rgb if old == self.ph else self.rgb)
        x0, y0, x1, y1 = self.box(res, text)
        if self.t_in > 0 and self.write > 0 and t < self.t_in + self.write and jolt is None:
            u = (t - self.t_in) / self.write
            c.clipRect(skia.Rect.MakeLTRB(x0 - s, y0 - s, x0 + (x1 - x0 + s * 0.1) * ease_in_out(u), y1 + s))
        sc, k = 1.0, 1.0
        if jolt is not None and t < jolt + 0.2:
            u = (t - jolt) / 0.2
            sc = 1.08 - 0.08 * ease_out_cubic(u)
            k = ramp(t, jolt, 0.05)
        elif self.t_in > 0 and self.write <= 0.05:
            u = ramp(t, self.t_in, 0.18)
            sc = 1.06 - 0.06 * ease_out_cubic(u)
            k = ramp(t, self.t_in, 0.05)
        for tp in self.pulse:
            if tp <= t < tp + 0.32:
                sc *= 1 + 0.06 * math.sin(math.pi * (t - tp) / 0.32)
        if sc != 1.0:
            cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        self.ink(c, res, text, self.x, self.y, s, a * k, rgb)
        c.restore()


class CLine(It):
    """A chalk stroke along a path (list of points, or a skia.Path), drawn on over dur. dash=(on, off) for a dashed
    line; arrow=size puts an arrowhead at the end (drawn when the stroke arrives)."""
    z = 66

    def __init__(self, pts, t_in, dur=0.35, rgb=WHITE, w=22, dash=None, arrow=0.0, t_out=None, t_erase=None,
                 sound=True, z=None, alpha=0.9, closed=False):
        super().__init__(t_in, t_out, z, sound)
        if isinstance(pts, skia.Path):
            self.path = pts
        else:
            p = skia.Path()
            p.moveTo(*pts[0])
            for q in pts[1:]:
                p.lineTo(*q)
            if closed:
                p.close()
            self.path = p
        self.pts = pts if not isinstance(pts, skia.Path) else None
        self.dur, self.rgb, self.w, self.dash, self.arrow, self.t_erase, self.alpha = dur, rgb, w, dash, arrow, t_erase, alpha
        b = self.path.computeTightBounds()
        self.bb = skia.Rect.MakeLTRB(b.left() - w - arrow - 40, b.top() - w - arrow - 40, b.right() + w + arrow + 40,
                                     b.bottom() + w + arrow + 40)
        self.salt = hsh(int(abs(b.left()) + abs(b.top())), 9)

    def bounds(self, res):
        return self.bb

    def cues(self):
        if self.t_in <= 0:
            return []
        out = [("pencil", self.t_in, 0.1, {"dur": round(max(0.15, self.dur), 2)})]
        if self.t_erase is not None:
            out.append(("slide", self.t_erase, 0.08, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * self.alpha
        if self.t_erase is not None:
            a *= 1 - ramp(t, self.t_erase, 0.28)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        u = 1.0 if self.t_in <= 0 or self.dur <= 0 else ease_in_out(ramp(t, self.t_in, self.dur))
        pth = partial_path(self.path, u)
        c.saveLayer(self.bb, None)
        p = chalk_paint(self.rgb, a, self.w)
        q = chalk_paint(self.rgb, 0.14 * a, self.w * 2.2)
        q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, self.w * 0.6))
        if self.dash:
            for pp in (p, q):
                pp.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawPath(pth, q)
        c.drawPath(pth, p)
        if self.arrow and u >= 0.98 and self.pts:
            (xa, ya), (xb, yb) = self.pts[-2], self.pts[-1]
            ang = math.atan2(yb - ya, xb - xa)
            for s in (-1, 1):
                x2 = xb - self.arrow * math.cos(ang + s * 0.5)
                y2 = yb - self.arrow * math.sin(ang + s * 0.5)
                c.drawLine(xb, yb, x2, y2, chalk_paint(self.rgb, a, self.w))
        grain_out(c, res, self.bb, 0.45, self.salt)
        c.restore()


def hatch_lines(rect, spacing, ang_deg=45.0):
    """Parallel segments covering rect (enough to clip)."""
    x0, y0, x1, y1 = rect
    w, h = x1 - x0, y1 - y0
    a = math.radians(ang_deg)
    dx, dy = math.cos(a), math.sin(a)
    nx, ny = -dy, dx
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    R = math.hypot(w, h) / 2 + spacing
    out = []
    k = -int(R / spacing) - 1
    while k * spacing <= R:
        ox, oy = cx + nx * k * spacing, cy + ny * k * spacing
        out.append((ox - dx * R, oy - dy * R, ox + dx * R, oy + dy * R))
        k += 1
    return out


class Hatch(It):
    """Chalk hatching inside a rectangle, swept on bottom-to-top (or left-to-right) over dur from t_in."""
    z = 60

    def __init__(self, rect, t_in, dur=0.5, rgb=WHITE, spacing=70.0, w=12.0, ang=45.0, sweep="up", alpha=0.6,
                 t_out=None, sound=True, z=None):
        super().__init__(t_in, t_out, z, sound)
        self.rect, self.dur, self.rgb, self.spacing, self.w, self.ang, self.sweep, self.alpha = rect, dur, rgb, spacing, w, ang, sweep, alpha
        self.lines = hatch_lines(rect, spacing, ang)
        self.top = rect[1]
        self.salt = hsh(int(abs(rect[0]) + abs(rect[1])), 3)

    def bounds(self, res):
        x0, y0, x1, y1 = self.rect
        return skia.Rect.MakeLTRB(x0 - 200, min(y0, self.top) - 200, x1 + 200, y1 + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.1, {"dur": round(max(0.3, self.dur), 2)})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.alpha
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        u = 1.0 if self.t_in <= 0 else ease_in_out(ramp(t, self.t_in, self.dur))
        x0, y0, x1, y1 = self.rect
        y0 = self.top
        if self.sweep == "up":
            clip = skia.Rect.MakeLTRB(x0, y1 - (y1 - y0) * u, x1, y1)
        else:
            clip = skia.Rect.MakeLTRB(x0, y0, x0 + (x1 - x0) * u, y1)
        r = skia.Rect.MakeLTRB(x0 - 40, y0 - 40, x1 + 40, y1 + 40)
        c.saveLayer(r, None)
        c.clipRect(clip)
        p = chalk_paint(self.rgb, a, self.w)
        for (ax, ay, bx, by) in self.lines:
            c.drawLine(ax, ay, bx, by, p)
        grain_out(c, res, r, 0.5, self.salt)
        c.restore()


class Bands(It):
    """THE MATH at true scale: taxable income runs UP from the baseline yb (1 px = USD_PER_PX dollars) and the rate
    runs ACROSS from the axis x0 (1 point = PX_PER_PT px). Band i spans its dollars and is rate_i wide: its hatched
    AREA is its tax. Each band: its outline draws on at t_edge[i], its hatching sweeps up from t_fill[i]. From t_morph
    the bands' right edges level out to the average width (same total area), the hatching turns yellow, and the old
    stepped outline stays faint."""
    z = 62

    def __init__(self, x0, yb, bands, t_morph, avg_w, morph_dur=1.0, spacing=64.0):
        super().__init__(-5.0, None, None, True)
        self.x0, self.yb, self.bands, self.t_morph, self.avg_w, self.md, self.spacing = x0, yb, bands, t_morph, avg_w, morph_dur, spacing
        self.top = yb - bands[-1]["y1"]
        self.wmax = max(b["w"] for b in bands)
        self.salt = 0.37

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.top - 300, self.x0 + self.wmax + 300, self.yb + 300)

    def cues(self):
        out = []
        for b in self.bands:
            out.append(("pencil", b["t_edge"], 0.1, {"dur": 0.35}))
            out.append(("pencil", b["t_fill"], 0.08, {"dur": round(b.get("dur", 0.5), 2)}))
        out.append(("slide", self.t_morph, 0.14, {}))
        return out

    def m(self, t):
        return ease_in_out(ramp(t, self.t_morph, self.md))

    def draw(self, c, res, t):
        m = self.m(t)
        x0, yb = self.x0, self.yb
        r = skia.Rect.MakeLTRB(x0 - 60, self.top - 60, x0 + self.wmax + 60, yb + 60)
        c.saveLayer(r, None)
        lines = hatch_lines((x0, self.top, x0 + self.wmax, yb), self.spacing, 45.0)
        for b in self.bands:
            if t < b["t_fill"]:
                continue
            u = ease_in_out(ramp(t, b["t_fill"], b.get("dur", 0.5)))
            ya, yb_ = yb - b["y1"], yb - b["y0"]
            w = b["w"] + (self.avg_w - b["w"]) * m
            rgb = mix(b["rgb"], YELLOW, m)
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(x0, yb_ - (yb_ - ya) * u, x0 + w, yb_))
            p = chalk_paint(rgb, (0.72 if b["rgb"] == PINK else 0.55) * (1 - m) + 0.65 * m, 12.0)
            for (ax, ay, bx, by_) in lines:
                c.drawLine(ax, ay, bx, by_, p)
            c.restore()
        # outlines: each band's top and right edge (the steps), faint once levelled; then the flat block's edge
        for b in self.bands:
            if t < b["t_edge"]:
                continue
            u = ease_in_out(ramp(t, b["t_edge"], 0.35))
            ya, yb_ = yb - b["y1"], yb - b["y0"]
            pth = skia.Path()
            pth.moveTo(x0, ya); pth.lineTo(x0 + b["w"], ya); pth.lineTo(x0 + b["w"], yb_)
            k = 1.0 - 0.6 * m
            c.drawPath(partial_path(pth, u), chalk_paint(b["rgb"], 0.9 * k, 24.0))
        if m > 0:
            pth = skia.Path()
            pth.moveTo(x0, self.top); pth.lineTo(x0 + self.avg_w, self.top); pth.lineTo(x0 + self.avg_w, yb)
            c.drawPath(partial_path(pth, m), chalk_paint(YELLOW, 0.95, 28.0))
        grain_out(c, res, r, 0.45, self.salt)
        c.restore()


class Column(It):
    """THE RULE: an income column (a chalk outline) that grows from top y_a to top y_b between t_grow and t_grow+dur
    (the raise). Its part below the line fills white at t_low, its part above the line pink at t_high."""
    z = 62

    def __init__(self, x0, x1, ybase, y_a, y_b, y_line, t_in, t_grow, t_low, t_high, dur=0.7):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.ybase, self.y_a, self.y_b, self.y_line = x0, x1, ybase, y_a, y_b, y_line
        self.t_grow, self.t_low, self.t_high, self.dur = t_grow, t_low, t_high, dur
        self.salt = 0.71

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y_b - 300, self.x1 + 300, self.ybase + 300)

    def cues(self):
        return [("pencil", self.t_in, 0.1, {"dur": 0.4}), ("slide", self.t_grow, 0.12, {}),
                ("pencil", self.t_low, 0.08, {"dur": 0.4}), ("pencil", self.t_high, 0.1, {"dur": 0.4})]

    def top(self, t):
        return self.y_a + (self.y_b - self.y_a) * ease_in_out(ramp(t, self.t_grow, self.dur))

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        yt = self.top(t)
        r = skia.Rect.MakeLTRB(self.x0 - 80, self.y_b - 80, self.x1 + 80, self.ybase + 80)
        c.saveLayer(r, None)
        lines = hatch_lines((self.x0, self.y_b, self.x1, self.ybase), 64.0, 45.0)
        for (t0, ya, yb_, rgb) in ((self.t_low, max(yt, self.y_line), self.ybase, WHITE), (self.t_high, yt, self.y_line, PINK)):
            if t < t0 or yb_ <= ya:
                continue
            u = ease_in_out(ramp(t, t0, 0.4))
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(self.x0, yb_ - (yb_ - ya) * u, self.x1, yb_))
            p = chalk_paint(rgb, (0.75 if rgb == PINK else 0.6) * a, 12.0)
            for (ax, ay, bx, by_) in lines:
                c.drawLine(ax, ay, bx, by_, p)
            c.restore()
        u = ease_in_out(ramp(t, self.t_in, 0.4))
        pth = skia.Path()
        pth.moveTo(self.x0, self.ybase); pth.lineTo(self.x0, yt); pth.lineTo(self.x1, yt); pth.lineTo(self.x1, self.ybase)
        pth.lineTo(self.x0, self.ybase)
        c.drawPath(partial_path(pth, u), chalk_paint(WHITE, 0.92 * a, 24.0))
        grain_out(c, res, r, 0.45, self.salt)
        c.restore()


class Squares(It):
    """TRUE SCALE for the raise: cols x rows chalk squares (1 square = $1); the first n are scribbled in pink row by row
    from t_fill so the last lands at t_last."""
    z = 64

    def __init__(self, x0, y0, cols, rows, cell, pitch, n, t_in, t_fill, t_last, rgb=PINK):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.cols, self.rows, self.cell, self.pitch = x0, y0, cols, rows, cell, pitch
        self.n, self.t_fill, self.t_last, self.rgb = n, t_fill, t_last, rgb
        self.salt = 0.53

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300, self.x0 + self.cols * self.pitch + 300,
                                  self.y0 + self.rows * self.pitch + 300)

    def t_of(self, i):
        return self.t_fill + (self.t_last - self.t_fill) * i / max(1, self.n - 1)

    def cues(self):
        return [("pencil", self.t_in, 0.1, {"dur": 0.5}), ("pencil", self.t_fill, 0.12, {"dur": round(self.t_last - self.t_fill + 0.1, 2)})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        N = self.cols * self.rows
        r = skia.Rect.MakeLTRB(self.x0 - 60, self.y0 - 60, self.x0 + self.cols * self.pitch + 60, self.y0 + self.rows * self.pitch + 60)
        c.saveLayer(r, None)
        shown = int(N * ramp(t, self.t_in, 0.5) + 0.999)                 # the grid is ruled row by row
        op = chalk_paint(WHITE, 0.62 * a, 10.0)
        for i in range(min(N, shown)):
            rr, k = divmod(i, self.cols)
            x, y = self.x0 + k * self.pitch, self.y0 + rr * self.pitch
            c.drawRect(skia.Rect.MakeLTRB(x, y, x + self.cell, y + self.cell), op)
        for i in range(self.n):
            if t < self.t_of(i):
                break
            rr, k = divmod(i, self.cols)
            x, y = self.x0 + k * self.pitch, self.y0 + rr * self.pitch
            u = ramp(t, self.t_of(i), 0.08)
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x + 8, y + 8, x + 8 + (self.cell - 16) * u, y + self.cell - 8))
            p = chalk_paint(self.rgb, 0.85 * a, 16.0)
            for j in range(7):                                             # a quick scribble
                yy = y + 18 + j * (self.cell - 36) / 6
                c.drawLine(x + 10, yy + 10, x + self.cell - 10, yy - 10, p)
            c.restore()
        grain_out(c, res, r, 0.4, self.salt)
        c.restore()


class Wall(Item):
    """The static world: board-formed concrete, the honey-oak frame, three slates with their aluminium trays (chalk
    sticks, erasers) and oak rails, the projector-screen case, the clock, the drawing tools on the wall, the downlight
    pools. Drawn every frame (tiled with drawImageRect); Band draws it again (empty) under the captions."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)
        rng = np.random.default_rng(5)
        self.sticks = []
        for k in range(3):
            for j in range(9):
                x = SX0 + 300 + rng.uniform(0, SX1 - SX0 - 600)
                self.sticks.append((k, x, rng.uniform(260, 520), int(rng.integers(0, 6)), rng.uniform(-6, 6)))
        self.erasers = [(k, SX0 + 900 + rng.uniform(0, 7000)) for k in range(3) for _ in range(2)]

    def draw_conc(self, c, res, v):
        tile_rect(c, tex(res, "concrete", 1024), v, BOARD.CONC_W, 0, 0)
        c.drawRect(v, lin(0, -6000, 0, Y_BOT + 3000, [(0, 0, 0, 40), (0, 0, 0, 0), (0, 0, 0, 90)], [0.0, 0.4, 1.0]))

    def draw(self, c, res, t, empty=False):
        v = res.view
        self.draw_conc(c, res, v)
        fx0, fx1 = SX0 - FRAME, SX1 + FRAME
        fy0, fy1 = Y_TOP, Y_BOT
        # the frame's shadow on the concrete, the frame
        c.drawRect(skia.Rect.MakeLTRB(fx0 + 40, fy0 + 70, fx1 + 120, fy1 + 160), paint((0, 0, 0), 0.6, blur=160))
        oak = tex(res, "oak", 1024)
        for (x0, y0, x1, y1, vert) in ((fx0, fy0, fx1, 0.0, False), (fx0, fy0, SX0, fy1, True), (SX1, fy0, fx1, fy1, True)):
            r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
            if not skia.Rect.Intersects(r, v):
                continue
            c.save(); c.clipRect(r)
            if vert:
                c.translate((x0 + x1) / 2, (y0 + y1) / 2); c.rotate(90); c.translate(-(x0 + x1) / 2, -(y0 + y1) / 2)
                rr = skia.Rect.MakeLTRB((x0 + x1) / 2 - (y1 - y0) / 2, (y0 + y1) / 2 - (x1 - x0) / 2,
                                        (x0 + x1) / 2 + (y1 - y0) / 2, (y0 + y1) / 2 + (x1 - x0) / 2)
                tile_rect(c, oak, rr, BOARD.OAK_W, 0, 0)
                c.restore(); c.save(); c.clipRect(r)
            else:
                tile_rect(c, oak, r, BOARD.OAK_W, 0, 0)
            c.drawRect(r, lin(x0, y0, x1, y1, [(255, 240, 210, 40), (0, 0, 0, 0), (0, 0, 0, 70)], [0.0, 0.4, 1.0]))
            c.restore()
        for k, ty in enumerate(TY):
            s = skia.Rect.MakeLTRB(SX0, ty, SX1, ty + BH)
            if skia.Rect.Intersects(skia.Rect.MakeLTRB(SX0 - 400, ty - 400, SX1 + 400, ty + PITCH + 200), v):
                c.save(); c.clipRect(s)
                tile_rect(c, tex(res, "slate", 1024), s, BOARD.SLATE_W, 1700.0 * k, 2300.0 * k)
                # inner shadow of the frame, a soft sheen from the downlights
                c.drawRect(s, lin(0, ty, 0, ty + 260, [(0, 0, 0, 120), (0, 0, 0, 0)]))
                for x in (XL, XR):
                    add_glow(c, x, ty + 1700, 3600, WARM, 0.055, 0.8)
                c.restore()
                c.drawRect(skia.Rect.MakeLTRB(SX0, ty, SX1, ty + BH), paint((10, 8, 6), 0.9, stroke=10))
                self.rail(c, res, k, ty + BH, v, oak)
        # the projector-screen case and its pull ring, the clock
        if v.top() < 0:
            c.drawRRect(rrect(-4300 + 30, -1040 + 50, 4300 + 60, -760 + 70, 40), paint((0, 0, 0), 0.55, blur=60))
            c.drawRRect(rrect(-4300, -1040, 4300, -760, 40), lin(0, -1040, 0, -760, [(150, 154, 158), (108, 112, 118), (70, 74, 80)]))
            c.drawLine(-4300, -770, 4300, -770, paint((40, 42, 46), 0.9, stroke=12))
            c.drawLine(0, -760, 0, -620, paint((60, 60, 60), 1.0, stroke=10))
            c.drawCircle(0, -580, 45, paint((150, 150, 150), 1.0, stroke=14))
            self.clock(c, 0.0, -2250.0, 560.0, t)
        # wooden drawing tools hung on the concrete beside the frame
        self.tools(c, v)

    def rail(self, c, res, k, y, v, oak):
        r_tray = skia.Rect.MakeLTRB(SX0, y, SX1, y + TRAY_H)
        r_rail = skia.Rect.MakeLTRB(SX0 - FRAME, y + TRAY_H, SX1 + FRAME, y + TRAY_H + RAIL_H)
        if not skia.Rect.Intersects(skia.Rect.MakeLTRB(SX0 - FRAME, y - 300, SX1 + FRAME, y + TRAY_H + RAIL_H), v):
            return
        c.save(); c.clipRect(r_rail)
        tile_rect(c, oak, r_rail, BOARD.OAK_W, 600.0 * k, 0)
        c.drawRect(r_rail, lin(0, r_rail.top(), 0, r_rail.bottom(), [(255, 235, 200, 50), (0, 0, 0, 0), (0, 0, 0, 110)], [0.0, 0.3, 1.0]))
        c.restore()
        # the tray: a bent aluminium lip, chalk dust along its floor
        c.drawRect(skia.Rect.MakeLTRB(SX0, y - 6, SX1, y + 40), paint((0, 0, 0), 0.5, blur=18))
        c.drawRect(r_tray, lin(0, y, 0, y + TRAY_H, [(70, 74, 78), (120, 126, 130), (196, 202, 206), (130, 136, 140)], [0.0, 0.35, 0.7, 1.0]))
        c.drawRect(skia.Rect.MakeLTRB(SX0, y + 6, SX1, y + 70), paint((222, 222, 214), 0.16, blur=12))
        for (kk, x, ln, ci, rot) in self.sticks:
            if kk != k or not (v.left() - 600 < x < v.right() + 600):
                continue
            rgb = (WHITE, WHITE, WHITE, YELLOW, PINK, (150, 200, 240))[ci]
            c.save(); c.translate(x, y + 70); c.rotate(rot)
            c.drawRRect(rrect(-ln / 2 + 10, -26, ln / 2 + 10, 34, 28), paint((0, 0, 0), 0.4, blur=10))
            c.drawRRect(rrect(-ln / 2, -30, ln / 2, 30, 28), lin(0, -30, 0, 30, [shade(rgb, 1.05), rgb, shade(rgb, 0.75)]))
            c.restore()
        for (kk, x) in self.erasers:
            if kk != k or not (v.left() - 800 < x < v.right() + 800):
                continue
            c.drawRRect(rrect(x - 330 + 20, y + 10, x + 330 + 30, y + 150, 20), paint((0, 0, 0), 0.45, blur=16))
            c.drawRRect(rrect(x - 330, y - 30, x + 330, y + 70, 22), lin(0, y - 30, 0, y + 70, [(196, 150, 96), (150, 108, 62)]))
            c.drawRect(skia.Rect.MakeLTRB(x - 320, y + 70, x + 320, y + 140), paint((88, 92, 96)))
            c.drawRect(skia.Rect.MakeLTRB(x - 320, y + 120, x + 320, y + 140), paint((230, 230, 222), 0.35))

    def clock(self, c, x, y, r, t):
        c.drawCircle(x + 30, y + 50, r * 1.04, paint((0, 0, 0), 0.55, blur=60))
        c.drawCircle(x, y, r * 1.06, lin(x - r, y - r, x + r, y + r, [(70, 72, 76), (30, 32, 36)]))
        c.drawCircle(x, y, r * 0.94, paint((236, 232, 220)))
        for k in range(60):
            a = k / 60 * 2 * math.pi
            r0 = r * (0.78 if k % 5 == 0 else 0.86)
            c.drawLine(x + math.sin(a) * r0, y - math.cos(a) * r0, x + math.sin(a) * r * 0.9, y - math.cos(a) * r * 0.9,
                       paint((30, 30, 30), 1.0, stroke=22 if k % 5 == 0 else 8))
        hr_a = (9 + 47 / 60) / 12 * 2 * math.pi                      # 9:47 in the evening
        mn_a = 47 / 60 * 2 * math.pi
        c.drawLine(x, y, x + math.sin(hr_a) * r * 0.5, y - math.cos(hr_a) * r * 0.5, paint((20, 20, 20), 1.0, stroke=40))
        c.drawLine(x, y, x + math.sin(mn_a) * r * 0.74, y - math.cos(mn_a) * r * 0.74, paint((20, 20, 20), 1.0, stroke=26))
        # the second hand steps once a "second": a whole number of turns over the film (loop-safe)
        n_turns = max(1, round(LOOP / 60)) if LOOP else 1
        step = (LOOP or 60.0) / (60 * n_turns)
        sa = math.floor(t / step + 1e-6) * 2 * math.pi / 60
        c.drawLine(x - math.sin(sa) * r * 0.15, y + math.cos(sa) * r * 0.15, x + math.sin(sa) * r * 0.82,
                   y - math.cos(sa) * r * 0.82, paint((190, 40, 36), 1.0, stroke=10))
        c.drawCircle(x, y, 30, paint((190, 40, 36)))
        c.drawCircle(x, y, r * 0.94, lin(x - r, y - r, x + r, y + r, [(255, 255, 255, 40), (255, 255, 255, 0), (255, 255, 255, 0)], [0.0, 0.4, 1.0]))

    def tools(self, c, v):
        L0 = SX0 - FRAME - 650
        R0 = SX1 + FRAME + 650
        if v.left() < L0 + 800:
            # a metre rule, hanging on a hook
            x, y0, y1 = L0, 1200.0, 7200.0
            c.drawRect(skia.Rect.MakeLTRB(x - 90 + 30, y0 + 40, x + 90 + 50, y1 + 60), paint((0, 0, 0), 0.5, blur=40))
            c.drawRect(skia.Rect.MakeLTRB(x - 90, y0, x + 90, y1), lin(x - 90, 0, x + 90, 0, [(206, 164, 104), (176, 128, 72)]))
            for k in range(101):
                yy = y0 + 100 + k * (y1 - y0 - 200) / 100
                c.drawLine(x - 90, yy, x - 90 + (70 if k % 10 == 0 else 40 if k % 5 == 0 else 24), yy, paint((40, 24, 10), 0.8, stroke=6))
            c.drawCircle(x, y0 + 50, 22, paint((40, 30, 20)))
            # a protractor
            px, py, pr = L0 - 20, 10400.0, 820.0
            pth = skia.Path(); pth.addArc(skia.Rect.MakeLTRB(px - pr, py - pr, px + pr, py + pr), 180, 180); pth.close()
            c.save(); c.translate(40, 60); c.drawPath(pth, paint((0, 0, 0), 0.5, blur=40)); c.restore()
            c.drawPath(pth, paint((196, 152, 92)))
            c.drawCircle(px, py, pr * 0.42, paint((112, 112, 106)))
            c.drawRect(skia.Rect.MakeLTRB(px - pr, py, px + pr, py + 30), paint((112, 112, 106)))
            for k in range(0, 181, 10):
                a = math.radians(180 + k)
                c.drawLine(px + math.cos(a) * pr * 0.82, py + math.sin(a) * pr * 0.82, px + math.cos(a) * pr * 0.97,
                           py + math.sin(a) * pr * 0.97, paint((50, 30, 12), 0.85, stroke=8))
        if v.right() > R0 - 800:
            # a compass with a chalk holder
            x, y = R0, 1600.0
            for s, ln in ((-1, 2600), (1, 2600)):
                ax, ay = x + s * 520, y + ln
                c.drawLine(x + 30, y + 40, ax + 30, ay + 40, paint((0, 0, 0), 0.5, stroke=90, blur=20))
                c.drawLine(x, y, ax, ay, paint((186, 140, 84), 1.0, stroke=80))
            c.drawCircle(x, y, 90, paint((150, 110, 60)))
            c.drawRect(skia.Rect.MakeLTRB(x + 480, y + 2500, x + 560, y + 2760), paint(WHITE))
            # a set square
            sx, sy = R0 - 300, 8800.0
            pth = skia.Path(); pth.moveTo(sx, sy); pth.lineTo(sx, sy + 2200); pth.lineTo(sx + 1100, sy + 2200); pth.close()
            inner = skia.Path(); inner.moveTo(sx + 170, sy + 700); inner.lineTo(sx + 170, sy + 2030); inner.lineTo(sx + 760, sy + 2030); inner.close()
            pth = skia.Op(pth, inner, skia.PathOp.kDifference_PathOp) or pth
            c.save(); c.translate(40, 60); c.drawPath(pth, paint((0, 0, 0), 0.5, blur=40)); c.restore()
            c.drawPath(pth, paint((192, 146, 88)))


class Band(Item):
    """Bottom (top=False): from y down, the wall again, empty and darkened, so the captions and the fixed lines sit on
    a plain board and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
    z = 95

    def __init__(self, wall, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.wall, self.y, self.top, self.soft = wall, y, top, soft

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
            self.wall.draw(c, res, t)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 110), (0, 0, 0, 130), (0, 0, 0, 185)], [0.0, 0.3, 1.0]))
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

    def __init__(self, lines, frac_y=0.684, size_frac=0.0145, gap=0.023):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([H * self.fs] + [fit(res, s, 0.78 * W, "fixed", 0.02) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, H * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "fixed", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.02, "center")
            dtext(c, res, s, x, y, fs, "fixed", paint((226, 230, 226), 0.92), 0.02, "center")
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
    look = dict(board="slate.png", bg=BG, grade=(1.0, 1.0, 1.0), grain=0.016, glow=0.12, vignette=0.45, curve=0.12, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []
    res = doc.res()

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.22, zmax=1.6, radius=None, anchor="center"):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F."""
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

    def ch(*a, **kw):
        it = add(Chalk(*a, **kw))
        film._labels.append(it)
        return it

    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_22, t1_bracket, t1_12, t1_tax = W(1, "Twenty"), W(1, "bracket"), W(1, "Twelve"), W(1, "tax")
    t2_higher, t2_only, t2_taxes, t2_dollars, t2_above, t2_line = (W(2, "higher"), W(2, "only"), W(2, "taxes"),
                                                                   W(2, "dollars"), W(2, "above"), W(2, "line"))
    t3_math, t3_twenty, t3_federal, t3_single, t3_filer = W(3, "math"), W(3, "twenty"), W(3, "federal"), W(3, "single"), W(3, "filer")
    t4_first, t4_twelve, t4_taxable, t4_ten = W(4, "first"), W(4, "twelve"), W(4, "taxable"), W(4, "ten")
    t5_up, t5_fifty, t5_twelve = W(5, "Up"), W(5, "fifty"), W(5, "twelve")
    t6_only, t6_above, t6_line, t6_22 = W(6, "Only"), W(6, "above"), W(6, "line"), W(6, "twenty")
    t7_fifty, t7_last, t7_four = W(7, "fifty"), W(7, "last"), W(7, "four")
    t8_total, t8_six, t8_twelve = W(8, "Total"), W(8, "six"), W(8, "twelve")
    t9_average, t9_twelve = W(9, "average"), W(9, "twelve")
    t10_extra, t10_hundred, t10_costs, t10_22 = W(10, "extra"), W(10, "hundred"), W(10, "costs"), W(10, "twenty")
    t11_moving, t11_shrink, t11_take = W(11, "moving"), W(11, "shrink"), W(11, "take")
    t12_marginal, t12_decisions, t12_average, t12_budget = W(12, "marginal"), W(12, "decisions"), W(12, "average"), W(12, "budgeting")
    t13_raise, t13_remember = W(13, "raise"), W(13, "remember")
    t_wide = L(13) + 0.05

    # ============================================================ the world
    wall = Wall()
    film.items[film.items.index(film.board)] = wall
    film.board = wall

    def box(cx, ty, y0=210.0, y1=5390.0, pad=90.0):
        return (cx - HW - pad, ty + y0, cx + HW + pad, ty + y1)

    # ============================================================ A: the hook (frame 0, lines 1 and 13)
    xa, ya = XL, TY[0]
    ch(F.HOOK_KICKER_TXT, xa, ya + 560, 200, "note", GREYCH, max_w=2 * HW)
    Q = ("CAN A RAISE", "PUSH YOU INTO", "A HIGHER TAX", "BRACKET?")
    s_q = min(520.0, min(fit(res, q, 2 * HW, "chalkb", 0.0) for q in Q))
    for i, q in enumerate(Q):
        ch(q, xa, ya + 1150 + i * 560, s_q, "chalkb", WHITE, max_w=2 * HW)
    add(CLine([(xa - 1000, ya + 2990), (xa + 1050, ya + 2965)], -5.0, rgb=PINK, w=20, alpha=0.75))
    r1, r2 = ya + 3980, ya + 5060                               # the two rows' number baselines
    ch("YOUR BRACKET", xa - HW, r1 - 300, 230, "hand2", WHITE, align="left")
    ch("TOP RATE", xa - HW, r1 - 30, 200, "note", GREYCH, align="left")
    n22 = ch(F.R3_TXT, xa + HW, r1, 820, "chalkb", PINK, align="right", pulse=(t1_22 - 0.02,))
    ch("YOUR TAX", xa - HW, r2 - 300, 230, "hand2", WHITE, align="left")
    ch("AVERAGE RATE", xa - HW, r2 - 30, 200, "note", GREYCH, align="left")
    t_mask = t13_remember - 0.15
    n124 = ch(F.AVG_TXT, xa + HW, r2, 820, "chalkb", YELLOW, align="right", t_land=t1_12 - 0.04, ph=F.AVG_PH,
              t_mask=t_mask, smudge0=True)
    for lab_, num_ in (("YOUR BRACKET", n22), ("YOUR TAX", n124)):
        assert xa - HW + tw(res, lab_, 230, "hand2") + 120 < num_.box(res)[0], ("hook row collides", lab_)

    # ============================================================ B: the rule (line 2)
    xb, yb = XL, TY[1]
    ch("THE RULE", xb, yb + 620, 300, "hand2", GREYCH, t_in=L(2) - 0.35)
    y_line = yb + 2300.0
    col_x0, col_x1 = xb - 1500, xb - 650
    add(Column(col_x0, col_x1, yb + 4900, yb + 2900, yb + 1350, y_line, L(2) - 0.3, t2_higher - 0.1, t2_only, t2_above - 0.05,
               dur=0.65))
    add(CLine([(xb - HW, y_line), (xb + HW - 80, y_line)], W(2, "bracket") + 0.05, dur=0.35,
              rgb=WHITE, w=20, dash=(90.0, 60.0)))
    ch("THE LINE", xb + HW, y_line - 90, 300, "hand2", WHITE, t_in=W(2, "bracket") + 0.25, align="right")
    ch("A RAISE", col_x0 + 20, yb + 1150, 260, "hand2", WHITE, t_in=t2_higher, align="left")
    add(CLine([(col_x1 + 120, yb + 2850), (col_x1 + 120, yb + 1450)], t2_higher + 0.05, dur=0.5, rgb=WHITE, w=18, arrow=110))
    ch("HIGHER RATE", xb + HW, yb + 1700, 340, "hand2", PINK, t_in=t2_above, align="right")
    ch("UNCHANGED", xb + HW, yb + 3600, 340, "hand2", WHITE, t_in=t2_only + 0.1, align="right")
    ch("SAME RATES AS BEFORE", xb + HW, yb + 3920, 210, "note", GREYCH, t_in=t2_only + 0.3, align="right")

    # ============================================================ C: the math (lines 3-9)
    xc, yc = XL, TY[2]
    x0 = xc - 1050.0                                           # the income axis
    ybase = yc + 5000.0                                        # $0
    PPX, UPX = F.PX_PER_PT, F.USD_PER_PX
    y12, y50, y55 = ybase - F.Y_1, ybase - F.Y_2, ybase - F.CHART_H
    w10, w12, w22 = F.RATE_1 * PPX, F.RATE_2 * PPX, F.RATE_3 * PPX
    hd = [ch(F.CHART_HEAD_TXT, xc, yc + 560, 300, "hand2", WHITE, t_in=L(3) - 0.3, max_w=2 * HW),
          ch(F.CHART_SRC_TXT, xc, yc + 820, 190, "note", GREYCH, t_in=t3_twenty - 0.1, max_w=2 * HW),
          ch(F.STD_NOTE_TXT, xc, yc + 1040, 180, "note", GREYCH, t_in=t3_single - 0.1, max_w=2 * HW)]
    for it in hd:                                              # out of the way (and the frame's top) while the camera
        it.away = (E(3) + 0.05, t8_total - 0.25)               # works on the chart; back for the whole board
    t_ax = t3_math - 0.05
    add(CLine([(x0, ybase + 60), (x0, y55 - 220)], t_ax, dur=0.45, rgb=WHITE, w=22, arrow=110))
    add(CLine([(x0 - 60, ybase), (x0 + w22 + 380, ybase)], t_ax + 0.15, dur=0.45, rgb=WHITE, w=22, arrow=110))
    ch("RATE", x0 + w22 + 380, ybase + 230, 200, "note", GREYCH, t_in=t_ax + 0.45, align="right")
    # income ticks on the axis (left), each on its word
    def tick(y, txt, t_in, rgb=WHITE):
        add(CLine([(x0 - 50, y), (x0 + 50, y)], t_in - 0.05, dur=0.1, rgb=rgb, w=18, sound=False))
        return ch(txt, x0 - 90, y + 68, 195, "note", rgb, t_in=t_in, align="right", write=0.0)
    tick(ybase, F.ZERO_TXT, t4_first)
    tick(y12, F.TOP_1_TXT, t4_twelve - 0.04)
    tick(y50, F.TOP_2_TXT, t5_fifty - 0.04)
    tick(y55, F.TAXABLE_TXT, t7_fifty - 0.04, PINK)
    t_morph = L(9) - 0.05
    # the income fills up the bands while it is said: $0 -> $12,400 (10%), -> $50,400 (12%), -> $55,000 (22%)
    bands = [dict(y0=0, y1=F.Y_1, w=w10, rgb=WHITE, t_edge=t4_twelve - 0.02, t_fill=t4_twelve + 0.1,
                  dur=max(0.4, t4_ten - t4_twelve - 0.2)),
             dict(y0=F.Y_1, y1=F.Y_2, w=w12, rgb=WHITE, t_edge=t5_fifty - 0.02, t_fill=t5_fifty + 0.1,
                  dur=max(0.4, t5_twelve - t5_fifty - 0.2)),
             dict(y0=F.Y_2, y1=F.CHART_H, w=w22, rgb=PINK, t_edge=t7_fifty - 0.02, t_fill=t7_fifty + 0.15,
                  dur=max(0.4, t7_four - t7_fifty - 0.15))]
    add(Bands(x0, ybase, bands, t_morph, F.AVG_W, morph_dur=0.9))
    # light ticks every $5,000 up the axis (no labels): the scale
    for k in range(1, 12):
        yy = ybase - k * 5000 / UPX
        add(CLine([(x0 - 26, yy), (x0 + 26, yy)], t_ax + 0.1 + 0.03 * k, dur=0.05, rgb=WHITE, w=10, sound=False, alpha=0.5))
    # line 6: the 22% bracket opens above the line: its edge rises from $50,400 (an arrow: and up)
    add(CLine([(x0 + w22, y50), (x0 + w22, y55 - 330)], max(t6_above, t6_only + 0.4), dur=0.35, rgb=PINK, w=22, arrow=95,
              t_erase=t7_fifty + 0.25))
    # the line at $50,400 (line 6: "only the part above that line")
    add(CLine([(x0 - 40, y50), (x0 + w22 + 260, y50)], t6_only + 0.05, dur=0.35, rgb=PINK, w=18, dash=(70.0, 50.0),
              t_erase=t_morph - 0.05))
    e9 = t_morph - 0.1                                         # the band labels are wiped for the levelling
    ch(F.R1_TXT, x0 + w10 + 80, ybase - 200, 300, "chalkb", WHITE, t_in=t4_ten - 0.04, align="left", write=0.0, t_erase=e9)
    ch(F.R2_TXT, x0 + w12 + 80, ybase - 1450, 300, "chalkb", WHITE, t_in=t5_twelve - 0.04, align="left", write=0.0, t_erase=e9)
    ch(F.R3_TXT, x0 + w22 + 90, y55 + 210, 300, "chalkb", PINK, t_in=t6_22 - 0.04, align="left", write=0.0, t_erase=e9)
    ch(F.R3_TXT + " BRACKET:", xc + HW, y50 + 560, 190, "note", PINK, t_in=t6_22 + 0.15, align="right", t_erase=e9)
    ch(F.TOP_2_TXT + " " + F.DASH + " " + F.TOP_3_TXT, xc + HW, y50 + 800, 190, "note", PINK, t_in=t6_22 + 0.3,
       align="right", t_erase=e9)
    last = ch("LAST " + F.PART_3_TXT, xc + HW, y55 - 160, 260, "hand2", PINK, t_in=t7_four - 0.04, align="right",
              write=0.0, t_erase=e9)
    lx0 = last.box(res)[0]
    ax7 = min(lx0 + 160, x0 + w22 - 160)
    add(CLine([(ax7, y55 - 115), (ax7, y55 - 25)], t7_four + 0.05, dur=0.15, rgb=PINK, w=16, arrow=60, t_erase=e9))
    # line 8: each band's tax inside it (its area), then the total
    ch(F.TAX_1_TXT, x0 + w10 / 2, ybase - 230, 210, "hand2", WHITE, t_in=t8_total - 0.1, write=0.0, halo=True, t_erase=e9)
    ch(F.TAX_2_TXT, x0 + w12 / 2, ybase - 1450, 250, "hand2", WHITE, t_in=t8_total + 0.12, write=0.0, halo=True, t_erase=e9)
    ch(F.TAX_3_TXT, x0 + w22 * 0.55, y55 + 175, 170, "hand2", WHITE, t_in=t8_total + 0.34, write=0.0, halo=True, t_erase=e9)
    ch("FEDERAL INCOME TAX", xc - HW, yc + 1330, 240, "hand2", WHITE, t_in=t8_total, align="left")
    tot = ch(F.TAX_TXT, xc - HW, yc + 1880, 600, "chalkb", WHITE, t_in=t8_six - 0.04, align="left", write=0.0,
             pulse=(t8_twelve,))
    # line 9: levelled out: $6,812 / $55,000 = 12.4%
    xq = tot.box(res)[2] + 140
    ch("\u00f7 " + F.TAXABLE_TXT + " =", xq, yc + 1545, 210, "hand2", GREYCH, t_in=t9_average - 0.25, align="left")
    avg = ch(F.AVG_TXT, xq, yc + 1965, 440, "chalkb", YELLOW, t_in=t9_twelve - 0.04, align="left", write=0.0)
    assert avg.box(res)[2] < xc + HW + 40, ("12.4% runs off the board", avg.box(res))
    avg_x = x0 + F.AVG_W
    ch("AVERAGE", avg_x - 40, y55 + 260, 210, "hand2", YELLOW, t_in=t9_twelve + 0.1, align="center", halo=True)
    add(CLine([(x0 + w22, ybase), (x0 + w22, y55 - 120)], t_morph + 0.2, dur=0.4, rgb=PINK, w=18, dash=(70.0, 50.0)))
    ch(F.R3_TXT + " BRACKET", xc + HW, y55 + 900, 230, "hand2", PINK, t_in=t_morph + 0.45, align="right")
    ch("SAME", x0 + F.AVG_W / 2, ybase - 1700, 210, "hand2", YELLOW, t_in=t9_twelve + 0.35, halo=True)
    ch("AREA", x0 + F.AVG_W / 2, ybase - 1460, 210, "hand2", YELLOW, t_in=t9_twelve + 0.45, halo=True)

    # ============================================================ D: the raise (line 10)
    xd, yd = XR, TY[2]
    ch(F.RAISE_TXT, xd - HW, yd + 1100, 620, "chalkb", WHITE, t_in=t10_hundred - 0.04, align="left", write=0.0)
    ch("ABOVE " + F.TOP_2_TXT, xd + HW, yd + 700, 230, "hand2", GREYCH, t_in=L(10) - 0.25, align="right")
    ch(F.GRID_KEY_TXT, xd + HW, yd + 1060, 210, "note", GREYCH, t_in=L(10), align="right")
    cell, pitch = 240.0, 276.0
    gx0 = xd - 10 * pitch / 2 + (pitch - cell) / 2
    add(Squares(gx0, yd + 1400, 10, 10, cell, pitch, F.GRID_TAX, L(10) - 0.25, t10_costs - 0.25, t10_22 - 0.02))
    ch(F.RAISE_TAX_TXT, xd - HW, yd + 4950, 560, "chalkb", PINK, t_in=t10_22 - 0.04, align="left", write=0.0)
    ch("FEDERAL INCOME TAX", xd + HW, yd + 4850, 250, "hand2", PINK, t_in=t10_22 + 0.1, align="right")

    # ============================================================ E: take-home (line 11)
    xe, ye = XR, TY[1]
    ch("MOVE UP A BRACKET", xe, ye + 900, 330, "hand2", WHITE, t_in=L(11) - 0.2)
    add(CLine([(xe, ye + 1150), (xe, ye + 1800)], t11_moving + 0.2, dur=0.3, rgb=WHITE, w=20, arrow=100))
    ch("TAKE-HOME PAY", xe, ye + 2500, 470, "chalkb", WHITE, t_in=W(11, "bracket") + 0.05, max_w=2 * HW)
    sg = ch("STILL GOES UP", xe - 380, ye + 3300, 420, "hand2", YELLOW, t_in=t11_shrink)
    ax_ = sg.box(res)[2] + 200
    assert ax_ < xe + HW, ax_
    add(CLine([(ax_, ye + 3420), (ax_, ye + 2850)], t11_take + 0.2, dur=0.3, rgb=YELLOW, w=24, arrow=120))
    ch("BRACKETS ONLY:", xe, ye + 4250, 200, "note", GREYCH, t_in=t11_take - 0.1)
    ch("CREDIT AND BENEFIT CLIFFS ARE A SEPARATE ISSUE", xe, ye + 4500, 200, "note", GREYCH, t_in=t11_take,
       max_w=2 * HW, write=0.45)

    # ============================================================ F: the lesson (line 12)
    xf, yf = XR, TY[0]
    les = ch("LESSON", xf, yf + 900, 380, "chalkb", WHITE, t_in=L(12) - 0.5)
    lb = les.box(res)
    add(CLine([(lb[0] - 120, lb[1] - 110), (lb[2] + 120, lb[1] - 110), (lb[2] + 120, lb[3] + 90), (lb[0] - 120, lb[3] + 90)],
              L(12) - 0.2, dur=0.4, rgb=WHITE, w=18, closed=True))
    ch("MARGINAL", xf - HW, yf + 2000, 320, "hand2", WHITE, t_in=t12_marginal - 0.05, align="left")
    ch(F.R3_TXT, xf + HW, yf + 2150, 700, "chalkb", PINK, t_in=t12_marginal + 0.1, align="right", write=0.0)
    add(CLine([(xf - HW + 20, yf + 2440), (xf - HW + 380, yf + 2440)], t12_decisions - 0.3, dur=0.2, rgb=WHITE, w=20,
              arrow=90))
    ch("FOR DECISIONS", xf - HW + 500, yf + 2550, 320, "hand2", WHITE, t_in=t12_decisions - 0.15, align="left")
    ch("A RAISE, OVERTIME, A SIDE JOB", xf - HW, yf + 2850, 200, "note", GREYCH, t_in=t12_decisions + 0.1, align="left")
    ch("AVERAGE", xf - HW, yf + 3650, 320, "hand2", WHITE, t_in=t12_average - 0.05, align="left")
    ch(F.AVG_TXT, xf + HW, yf + 3800, 700, "chalkb", YELLOW, t_in=t12_average + 0.1, align="right", write=0.0)
    add(CLine([(xf - HW + 20, yf + 4090), (xf - HW + 380, yf + 4090)], t12_budget - 0.3, dur=0.2, rgb=WHITE, w=20,
              arrow=90))
    ch("FOR BUDGETING", xf - HW + 500, yf + 4200, 320, "hand2", WHITE, t_in=t12_budget - 0.15, align="left")
    ch("EDUCATION, NOT FINANCIAL ADVICE", xf, yf + 4900, 190, "note", GREYCH, t_in=L(12) - 0.1)

    # ============================================================ camera
    a_box, b_box, c_box = box(XL, TY[0]), box(XL, TY[1]), box(XL, TY[2])
    d_box, e_box, f_box = box(XR, TY[2]), box(XR, TY[1]), box(XR, TY[0])
    chart = (xc - HW - 60, yc + 1900, xc + HW + 60, yc + 5250)
    top_c = c_box
    wide = (SX0 - FRAME - 1200, -3000, SX1 + FRAME + 1200, Y_BOT + 300)
    z0 = frame(0.0, *a_box, rot=-0.1, strength=0.16)
    frame(t1_22 + 0.1, *a_box, rot=-0.07, k=1.012, strength=0.18, light=(XL, TY[0] + 3500))
    frame(t1_12 + 0.25, *a_box, rot=-0.04, k=1.025, strength=0.2, light=(XL, TY[0] + 4200))
    frame(E(1) + 0.05, *a_box, rot=-0.03, k=1.03, strength=0.2, light=(XL, TY[0] + 4200))
    frame(L(2) + 0.3, *b_box, rot=0.08, strength=0.2, light=(XL, TY[1] + 2500))
    frame(t2_above + 0.2, *b_box, rot=0.05, k=1.02, strength=0.2, light=(XL, TY[1] + 2400))
    frame(E(2) + 0.05, *b_box, rot=0.04, k=1.03, strength=0.2, light=(XL, TY[1] + 2600))
    frame(L(3) + 0.3, *c_box, rot=-0.08, strength=0.2, light=(XL, TY[2] + 2600))
    frame(E(3) + 0.05, *c_box, rot=-0.06, k=1.01, strength=0.2, light=(XL, TY[2] + 3200))
    frame(t4_twelve + 0.2, *chart, rot=-0.05, strength=0.2, light=(x0 + 400, ybase - 600))
    frame(E(4) + 0.05, *chart, rot=-0.04, k=1.01, strength=0.2, light=(x0 + 500, ybase - 1000))
    frame(t5_twelve + 0.2, *chart, rot=-0.03, k=1.02, strength=0.2, light=(x0 + 600, ybase - 1500))
    frame(t6_22 + 0.1, *chart, rot=-0.02, k=1.025, strength=0.2, light=(x0 + 900, y50))
    zoom7 = (xc - HW - 60, yc + 1500, xc + HW + 60, yc + 3700)
    frame(t7_last + 0.15, *zoom7, rot=0.04, strength=0.22, light=(x0 + 1100, y55 + 150), anchor="top")
    frame(E(7) + 0.1, *zoom7, rot=0.05, k=1.02, strength=0.22, light=(x0 + 1100, y55 + 150), anchor="top")
    frame(t8_total + 0.3, *top_c, rot=-0.02, strength=0.2, light=(xc, yc + 2600))
    frame(E(8) + 0.05, *top_c, rot=-0.01, k=1.01, strength=0.2, light=(xc, yc + 2800))
    frame(t9_twelve + 0.2, *top_c, rot=0.01, k=1.02, strength=0.2, light=(xc, yc + 3000))
    frame(E(9) + 0.25, *top_c, rot=0.02, k=1.03, strength=0.2, light=(xc, yc + 3000))
    frame(L(10) + 0.32, *d_box, rot=0.08, strength=0.2, light=(XR, TY[2] + 2600))
    frame(t10_22 + 0.2, *d_box, rot=0.06, k=1.02, strength=0.2, light=(XR, TY[2] + 3000))
    frame(E(10) + 0.05, *d_box, rot=0.05, k=1.03, strength=0.2, light=(XR, TY[2] + 3200))
    frame(L(11) + 0.3, *e_box, rot=-0.07, strength=0.2, light=(XR, TY[1] + 2400))
    frame(E(11) + 0.05, *e_box, rot=-0.05, k=1.025, strength=0.2, light=(XR, TY[1] + 2800))
    frame(L(12) + 0.3, *f_box, rot=0.07, strength=0.2, light=(XR, TY[0] + 2300))
    frame(t12_average + 0.2, *f_box, rot=0.05, k=1.02, strength=0.2, light=(XR, TY[0] + 3200))
    frame(E(12) + 0.08, *f_box, rot=0.04, k=1.03, strength=0.2, light=(XR, TY[0] + 3200))
    frame(t_wide + 0.55, *wide, rot=-0.06, strength=0.1, radius=0.75 * FH / 0.25, light=(0, 8000))
    frame(t_wide + 1.05, *wide, rot=-0.08, k=1.02, strength=0.1, radius=0.75 * FH / 0.25, light=(0, 8000))
    t_A = hold0 - 0.06
    frame(t_A, *a_box, rot=-0.1, strength=0.16)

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
    assert t_mask < hold[0] - 0.3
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

    add(Band(wall, 0.655, False))
    add(Band(wall, 0.061, True, soft=0.014))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    film.cue("impact", t1_12 + 0.02, 0.12)
    film.cue("boom", t8_six + 0.02, 0.1)
    film.cue("riser", L(4) - 0.9, 0.08, dur=0.85)
    film.cue("shimmer", t9_twelve + 0.05, 0.08)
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
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2), l3=E(3), l4=E(4), l5=E(5), l6=E(6) + 0.1, l7=E(7) + 0.1,
                      l8=E(8) + 0.1, l9=E(9) + 0.3, l10=E(10) + 0.1, l11=E(11) + 0.1, l12=E(12) + 0.1, wide=t_wide + 0.9,
                      l13=t13_remember, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(A=a_box, B=b_box, C=c_box, D=d_box, E=e_box, F=f_box, WIDE=wide)
    return film
