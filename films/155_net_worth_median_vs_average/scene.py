"""155: AVERAGE US NET WORTH IS $1.24M. THE MEDIAN? $215,900.  Vertical Short (1080x1920) on this film's own world,
THE CHECK-UP ROOM AFTER HOURS: the long wall of a children's clinic at night, eau-de-nil gloss paint (make_board.py
wall.png) striped by moonlight through a venetian blind, a dark rubber skirting and speckled lino; warm exam-lamp pools
where the story is. White enamel height posts (stadiometers) printed with a dollar scale and fitted with black sliding
headpieces; flat ISOTYPE-style family pictograms (a parent and a child) standing on the skirting; white wall
lettering (Atkinson Hyperlegible); white vinyl patient wristbands for the small labels (IBM Plex Mono); a red marker
line for the average; a growth-chart poster (a net-worth-for-age chart, blue ballpoint curve) and two clinic
clipboards (a source card and a NET WORTH CHECK-UP form, Patrick Hand ballpoint).

  TRUE SCALE  height on the wall is net worth, 1 world px = $500 everywhere (facts.WALL_USD_PER_PX): the median
              headpiece sits 432 px above the skirting, the average 2,483 px, the richest tenth's 17,950 px (41.6x).
  COLOURS     red = the average (mean), blue = the median / typical family, amber = the richest tenth.
  FIGURES     every figure comes from facts.py; a figure appears whole on its spoken word (a dim placeholder before
              it), never rolling, never typed on.
  Layout (x right, y down, world px; the skirting's top edge is y = 0 all along the wall):
      A1  the hook: question, AVERAGE post ($1.24M), MEDIAN post ($???,??? -> $215,900),
          the source clipboard (line 3)                                     1-3, 12   (0, -4950..230)
      A2  100 families in a row, posts for no. 50 (median) and no. 75, the red average line, the richest tenth's
          post (to y -17,950)                                               4-8       (3,700..10,900, -20,200..260)
      B1  the net-worth-for-age chart poster                                9-10, 12  (6,400, -11,000..-5,900)
      B2  the NET WORTH CHECK-UP clipboard                                  11        (1,900, -10,900..-6,300)
Camera: A1 (frame 0) -> A2 (row, no. 50, the red line, up the giant post, the whole wall, back down) -> B1 -> B2 ->
B1 -> the frame-0 key; the last 0.6 s hold it frame by frame (handheld wobble cancelled, as in films 128-154). Every
A1 item is back in its frame-0 state before the camera returns, so the last frame is the first.
Resting frames keep lettering between 8.5 % and 64 % of the height and 6 % and 86.5 % of the width; Band redraws the
plain wall below 65.5 % and a dark fade above 6.1 % (captions, fixed lines, the player's icons).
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
from kit import Timing                                                           # noqa: E402
from engine import (SAMPLING, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, partial_path,  # noqa: E402
                    ramp)

# ------------------------------------------------------------------ the look
BG = (16, 22, 22)                 # the room beyond the lamps
DIM = (4, 8, 9)
NIGHT = (104, 112, 118)           # multiplied over the wall texture (moonlit, lamps off)
INK = (244, 242, 232)             # wall lettering
MUTE = (178, 198, 190)
RED = (240, 76, 62)               # the average
BLUE = (118, 190, 255)            # the median
BLUE_L = (176, 214, 246)          # families under the average
AMBER = (255, 194, 86)            # the richest tenth
CREAM = (226, 222, 206)           # family pictograms
PAPER_INK = (30, 36, 44)
PAPER_MUTE = (104, 114, 124)
BALL = (32, 72, 178)              # ballpoint blue
CHART_BLUE = (36, 104, 206)
GRID = (178, 206, 230)
ENAMEL = (238, 240, 236)
HEAD = (24, 26, 30)               # headpiece plastic
WARM = (255, 214, 160)            # exam-lamp light
MOON = (186, 214, 255)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.64       # a framed box sits between 8.5 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

H = F.h                           # net worth -> world px of height
P = 72.0                          # the row: one family every 72 px
X0 = 3700.0                       # left edge of family no. 1's slot
FAM_H = 118.0                     # a family pictogram in the row


def fam_x(i):
    """Centre of family no. i (1..100) in the row."""
    return X0 + (i - 0.5) * P


LOOP = None                      # the delivered video's length (set in build_film)


# ------------------------------------------------------------------ helpers (as in films 120-154)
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


def keyed(keys, t):
    """Piecewise value: keys = [(t, v), ...] sorted; eased between neighbours."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t < t1:
            if t1 - t0 <= 1e-6:
                return v1
            return v0 + (v1 - v0) * ease_in_out((t - t0) / (t1 - t0))
    return keys[-1][1]


def step(keys, t):
    """Piecewise constant: the value of the last key at or before t."""
    v = keys[0][1]
    for tk, vk in keys:
        if t >= tk:
            v = vk
    return v


def wobbly(x0, y0, x1, y1, amp, seed, n=40):
    """A hand-drawn stroke: a line with a slow wobble across it."""
    p = skia.Path()
    dx, dy = x1 - x0, y1 - y0
    L_ = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / L_, dx / L_
    for k in range(n + 1):
        u = k / n
        w = amp * (math.sin(u * 7.1 + seed) * 0.6 + math.sin(u * 17.3 + seed * 2.3) * 0.4)
        x, y = x0 + dx * u + nx * w, y0 + dy * u + ny * w
        if k == 0:
            p.moveTo(x, y)
        else:
            p.lineTo(x, y)
    return p


class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) fades it out from t_leave and brings it back from t_back;
    dim = (t, k) multiplies it by k from t on (and dim2 = (t, 1) brings it back)."""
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


# ------------------------------------------------------------------ the room
class Room(Item):
    """The board: the exam-room wall (eau-de-nil enamel, moonlit), striped by the shadow of a venetian blind; the
    rubber skirting from y = 0 down and the speckled lino floor under it."""
    z = -100
    SKIRT = 150.0

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t, empty=False):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        wall = skia.Rect.MakeLTRB(v.left(), v.top(), v.right(), min(v.bottom(), 0.0))
        if wall.height() > 0:
            tile_rect(c, tex(res, "wall", 1024), wall, BOARD.WALL_W)
            mp = paint(NIGHT, 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(wall, mp)
            self.blinds(c, wall)
        if v.bottom() > 0:
            sk = skia.Rect.MakeLTRB(v.left(), 0.0, v.right(), self.SKIRT)
            c.drawRect(sk, lin(0, 0, 0, self.SKIRT, [(58, 80, 74), (30, 44, 41), (22, 32, 30)], [0.0, 0.35, 1.0]))
            c.drawRect(skia.Rect.MakeLTRB(v.left(), 0.0, v.right(), 12.0), paint((140, 170, 160), 0.45))
            fl = skia.Rect.MakeLTRB(v.left(), self.SKIRT, v.right(), max(v.bottom(), self.SKIRT + 1))
            if v.bottom() > self.SKIRT:
                tile_rect(c, tex(res, "lino", 1024), fl, BOARD.LINO_W)
                mp = paint((86, 92, 96), 1.0)
                mp.setBlendMode(skia.BlendMode.kMultiply)
                c.drawRect(fl, mp)
                c.drawRect(skia.Rect.MakeLTRB(v.left(), self.SKIRT, v.right(), self.SKIRT + 260),
                           lin(0, self.SKIRT, 0, self.SKIRT + 260, [(0, 0, 0, 120), (0, 0, 0, 0)]))

    @staticmethod
    def blinds(c, r):
        """Moonlight through a blind: soft slanted bands of cool light, fixed in the world (a window off to the
        upper left), fading out toward the floor."""
        per, ang = 520.0, -9.0
        c.save()
        c.clipRect(r)
        tan = math.tan(math.radians(ang))
        span = r.width() * abs(tan) + per * 2
        k0 = int(math.floor((r.top() - span) / per)) - 1
        k1 = int(math.ceil((r.bottom() + span) / per)) + 1
        for k in range(k0, k1):
            y = k * per
            band = per * 0.42
            p = skia.Path()
            xa, xb = r.left() - 200, r.right() + 200
            p.moveTo(xa, y + xa * tan); p.lineTo(xb, y + xb * tan)
            p.lineTo(xb, y + xb * tan + band); p.lineTo(xa, y + xa * tan + band); p.close()
            a = 0.07 * (0.6 + 0.4 * hsh(k, 7))
            g = paint(MOON, a, blur=60)
            g.setBlendMode(skia.BlendMode.kScreen)
            c.drawPath(p, g)
        c.drawRect(skia.Rect.MakeLTRB(r.left(), -1400, r.right(), 0),
                   lin(0, -1400, 0, 0, [(0, 0, 0, 0), (0, 0, 0, 70)]))
        c.restore()


class Lamps(Item):
    """Warm exam-lamp pools on the wall: each brightens while the story is on it (keys = [(t, k)] per pool)."""
    z = -85

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools                     # [(x, y, r, keys)]

    def draw(self, c, res, t):
        for (x, y, r, keys) in self.pools:
            k = keyed(keys, t)
            if k > 0.01:
                add_glow(c, x, y, r, WARM, 0.16 * k, sy=1.1)


# ------------------------------------------------------------------ lettering
class Txt(It):
    """Wall lettering (white vinyl) or print. (x, y) = anchor (align) and BASELINE. land = t: from t_in a dim
    placeholder ph (if given) until t, then the text with a flash and a press-in; reset = t: back to the placeholder
    from t (the loop). appear: 'rise' or 'type' (digit-free text only). glow: a soft halo in the text colour."""
    z = 70

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=INK, font="num", align="center", track=0.01, land=None,
                 ph=None, reset=None, appear="rise", type_s=0.45, max_w=None, t_out=None, away=None, dim=None,
                 shadow=True, glow=0.0, sound=True, gain=0.08, z=None, ph_rgb=None):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.rgb, self.font = text, x, y, size, rgb, font
        self.align, self.track, self.land, self.ph, self.reset, self.appear = align, track, land, ph, reset, appear
        self.type_s, self.max_w, self.away, self.dim, self.shadow, self.glow = type_s, max_w, away, dim, shadow, glow
        self.gain, self.ph_rgb = gain, ph_rgb
        if appear == "type":
            assert not any(ch.isdigit() for ch in text), "figures land whole, never typed on"

    def sz(self, res):
        s = self.size
        if self.max_w:
            s = min(s, min(fit(res, x, self.max_w, self.font, self.track) for x in [self.text] + ([self.ph] if self.ph else [])))
        return s

    def wbox(self, res):
        s = self.sz(res)
        texts = [self.text] + ([self.ph] if self.ph else [])
        w = max(tw(res, x, s, self.font, self.track) for x in texts)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        return x0, self.y - cap_h(res, self.font, s) * 1.05, x0 + w, self.y + s * 0.25

    def bounds(self, res):
        x0, y0, x1, y1 = self.wbox(res)
        m = self.size * 0.6 + 150
        return skia.Rect.MakeLTRB(x0 - m, y0 - m, x1 + m, y1 + m)

    def cues(self):
        out = []
        if self.land is not None and self.land > 0:
            out.append(("pop", self.land, self.gain + 0.04, {}))
        elif self.t_in > 0:
            out.append(("click" if self.appear == "type" else "pop", self.t_in, self.gain, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        text, is_ph, t_land = self.text, False, None
        if self.land is not None:
            if t < self.land or (self.reset is not None and t >= self.reset):
                if not self.ph:
                    return
                text, is_ph = self.ph, True
            else:
                t_land = self.land
        s = self.sz(res)
        cap = cap_h(res, self.font, s)
        w_full = tw(res, text, s, self.font, self.track)
        x0 = self.x - (w_full / 2 if self.align == "center" else w_full if self.align == "right" else 0)
        y = self.y
        if self.t_in > 0 and t_land is None and not is_ph:
            if self.appear == "type":
                n = int(len(text) * ramp(t, self.t_in, self.type_s) + 0.999)
                text = text[:n]
                if not text:
                    return
            else:
                a *= ramp(t, self.t_in, 0.2)
                y += (1 - ease_out_cubic(ramp(t, self.t_in, 0.3))) * s * 0.2
        elif is_ph and self.t_in > 0:
            a *= ramp(t, self.t_in, 0.2)
        if is_ph and self.reset is not None and t >= self.reset:
            a *= ramp(t, self.reset, 0.3)
        sc, flash = 1.0, 0.0
        if t_land is not None and t < t_land + 0.5:
            sc = pop_scale(t, t_land, 0.24, 0.10)
            flash = bump(t, t_land, 0.03, 0.35)
            a *= ramp(t, t_land, 0.04)
        c.save()
        if sc != 1.0:
            cx_, cy_ = x0 + w_full / 2, y - cap / 2
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        if is_ph:
            rgb = self.ph_rgb or mix(self.rgb, (120, 140, 136), 0.55)
            dtext(c, res, text, x0, y, s, self.font, paint(rgb, 0.75 * a), self.track)
        else:
            if self.shadow:
                dtext(c, res, text, x0 + s * 0.03, y + s * 0.05, s, self.font, paint((0, 0, 0), 0.55 * a, blur=s * 0.06),
                      self.track)
            if self.glow > 0:
                g = paint(self.rgb, self.glow * a, blur=s * 0.22)
                g.setBlendMode(skia.BlendMode.kScreen)
                dtext(c, res, text, x0, y, s, self.font, g, self.track)
            dtext(c, res, text, x0, y, s, self.font, paint(self.rgb, a), self.track)
        if flash > 0.01 and not is_ph:
            fp = paint((255, 255, 240), 0.7 * flash * a)
            fp.setBlendMode(skia.BlendMode.kScreen)
            dtext(c, res, text, x0, y, s, self.font, fp, self.track)
        c.restore()


class Wristband(It):
    """A white vinyl patient wristband, laid flat on the wall as a label: a rounded band with a coloured stripe and a
    press-stud at the left end, the text printed in mono. (x, y) = centre."""
    z = 72

    def __init__(self, text, x, y, size, t_in=-5.0, stripe=BLUE, rot=0.0, t_out=None, away=None, align="center",
                 sound=True):
        super().__init__(t_in, t_out, None, sound)
        self.text, self.x, self.y, self.size, self.stripe, self.rot, self.away, self.align = \
            text, x, y, size, stripe, rot, away, align

    def geom(self, res):
        s = self.size
        w = tw(res, self.text, s, "band", 0.02) + s * 2.4
        h = s * 1.7
        x0 = self.x - w / 2 if self.align == "center" else self.x if self.align == "left" else self.x - w
        return x0, self.y - h / 2, x0 + w, self.y + h / 2

    def bounds(self, res):
        x0, y0, x1, y1 = self.geom(res)
        m = 300 + self.size
        return skia.Rect.MakeLTRB(x0 - m, y0 - m, x1 + m, y1 + m)

    def cues(self):
        return [("slide", self.t_in, 0.06, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if self.t_in > 0:
            a *= ramp(t, self.t_in, 0.2)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.geom(res)
        s = self.size
        h = y1 - y0
        u = ease_out_cubic(ramp(t, self.t_in, 0.3)) if self.t_in > 0 else 1.0
        c.save()
        cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
        c.translate(cx_, cy_); c.rotate(self.rot + (1 - u) * -4.0); c.translate(-cx_, -cy_)
        c.translate(0, (1 - u) * h * 0.4)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), h * 0.5, h * 0.5)
        c.drawRRect(rr, paint((0, 0, 0), 0.5 * a, blur=s * 0.35))
        c.drawRRect(rr, lin(0, y0, 0, y1, [(252, 252, 248), (236, 238, 236), (214, 218, 218)]))
        c.save(); c.clipRRect(rr, True)
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + s * 1.15, y1), paint(self.stripe, a))
        c.restore()
        c.drawCircle(x0 + s * 0.58, cy_, s * 0.28, paint((250, 250, 250), a))
        c.drawCircle(x0 + s * 0.58, cy_, s * 0.28, paint((120, 124, 128), a, stroke=s * 0.06))
        dtext(c, res, self.text, x0 + s * 1.55, cy_ + cap_h(res, "band", s) * 0.5, s, "band", paint(PAPER_INK, a), 0.02)
        c.restore()


# ------------------------------------------------------------------ posts and families
class Post(It):
    """A clinic height post (stadiometer) standing on the skirting at x: a white enamel rod printed with the dollar
    scale (true scale: a tick every $100K, a figure every label_step dollars, written on the side `lab_side`), and a
    black sliding headpiece whose height follows keys = [(t, usd)] (eased). rod = a fixed rod height in px, or None:
    the rod telescopes up with the headpiece. arm = (left, right) reach of the headpiece from the rod's centre."""
    z = 40

    def __init__(self, x, keys, w=46.0, rod=None, arm=(-260.0, 260.0), t_in=-5.0, label_step=None, lab_side=-1,
                 lab_size=150.0, t_out=None, grow=0.35, sound=True, tick_every=100_000, lab_win=None, lab_rgb=MUTE):
        super().__init__(t_in, t_out, None, sound)
        self.lab_win, self.lab_rgb = lab_win, lab_rgb
        self.x, self.keys, self.w, self.rod, self.arm = x, keys, w, rod, arm
        self.label_step, self.lab_side, self.lab_size, self.grow, self.tick_every = \
            label_step, lab_side, lab_size, grow, tick_every
        self.top = max(H(v) for _, v in keys) if rod is None else rod

    def hp(self, t):
        return H(keyed(self.keys, t))

    def bounds(self, res):
        m = 900
        return skia.Rect.MakeLTRB(self.x + min(self.arm[0], -self.w) - m, -self.top - m,
                                  self.x + max(self.arm[1], self.w) + m, 300)

    def cues(self):
        out = []
        for (t0, v0), (t1, v1) in zip(self.keys, self.keys[1:]):
            if abs(v1 - v0) > 1 and t0 > 0:
                out.append(("slide", t0, 0.08, {}))
                out.append(("click", t1, 0.07, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if self.t_in > 0:
            a *= ramp(t, self.t_in, 0.2)
        if a <= 0.01:
            return
        x, w = self.x, self.w
        hp = self.hp(t)
        top = hp + 40 if self.rod is None else self.rod
        if self.rod is None and self.t_in > 0:
            top = max(0.0, top)
        r = skia.Rect.MakeLTRB(x - w / 2, -top, x + w / 2, 0)
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2 + w * 0.25, -top + 20, x + w / 2 + w * 0.35, 0),
                   paint((0, 0, 0), 0.35 * a, blur=w * 0.4))
        c.drawRect(r, lin(x - w / 2, 0, x + w / 2, 0, [(255, 255, 252), ENAMEL, (196, 202, 202)], [0.0, 0.45, 1.0]))
        # the printed scale: a tick every $100K (longer every $500K), a figure every label_step
        step_px = H(self.tick_every)
        n = int(top / step_px)
        tp = paint((44, 52, 58), a, stroke=max(3.0, w * 0.06))
        la = 1.0
        if self.lab_win:
            la = ramp(t, self.lab_win[0], 0.3) * (1 - ramp(t, self.lab_win[1], 0.3))
        for k in range(1, n + 1):
            yk = -k * step_px
            if yk < -top + 6:
                break
            usd_k = k * self.tick_every
            ln = w * (0.55 if usd_k % 500_000 == 0 else 0.3)
            c.drawLine(x - w / 2, yk, x - w / 2 + ln, yk, tp)
            if self.label_step and usd_k % self.label_step == 0 and la > 0.01:
                lab = f"${usd_k // 1_000_000}M" if usd_k >= 1_000_000 else f"${usd_k // 1000}K"
                s = self.lab_size
                lx = x + self.lab_side * (w / 2 + s * 0.35)
                dtext(c, res, lab, lx, yk + cap_h(res, "body", s) * 0.5, s, "body", paint(self.lab_rgb, 0.9 * a * la), 0.0,
                      "right" if self.lab_side < 0 else "left")
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2 - 6, -top - 10, x + w / 2 + 6, -top + 14), paint((150, 156, 160), a))
        # the headpiece: a slider block around the rod and a flat arm, with its shadow on the wall
        th = max(34.0, w * 0.8)
        ax0, ax1 = x + self.arm[0], x + self.arm[1]
        c.drawRect(skia.Rect.MakeLTRB(ax0 + 18, -hp + th * 0.4, ax1 + 18, -hp + th * 1.25),
                   paint((0, 0, 0), 0.45 * a, blur=th * 0.5))
        c.drawRect(skia.Rect.MakeLTRB(ax0, -hp - th * 0.5, ax1, -hp + th * 0.5),
                   lin(0, -hp - th * 0.5, 0, -hp + th * 0.5, [(70, 74, 80), HEAD, (12, 13, 15)], [0.0, 0.35, 1.0]))
        c.drawRect(skia.Rect.MakeLTRB(ax0, -hp - th * 0.5, ax1, -hp - th * 0.5 + 5), paint((170, 176, 184), 0.6 * a))
        bw = w * 1.7
        c.drawRect(skia.Rect.MakeLTRB(x - bw / 2, -hp - th * 0.95, x + bw / 2, -hp + th * 0.95),
                   lin(x - bw / 2, 0, x + bw / 2, 0, [(80, 84, 90), (30, 32, 36), (14, 15, 17)]))


def person(c, x, base, h, p):
    """One ISOTYPE figure, feet on `base`, h tall."""
    c.drawCircle(x, base - h * 0.89, h * 0.105, p)
    torso = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - h * 0.17, base - h * 0.76, x + h * 0.17, base - h * 0.40),
                                  h * 0.07, h * 0.07)
    c.drawRRect(torso, p)
    lw, g = h * 0.105, h * 0.02
    for sx in (-1, 1):
        leg = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x + sx * g if sx > 0 else x - g - lw, base - h * 0.44,
                                                       x + g + lw if sx > 0 else x - g, base), lw * 0.4, lw * 0.4)
        c.drawRRect(leg, p)


def family(c, cx, base, hgt, rgb, a, outline=False):
    """A parent and a child, side by side (0.52 x hgt wide), centred on cx."""
    p = paint(rgb, a) if not outline else paint(rgb, a, stroke=hgt * 0.035)
    if outline:
        p.setPathEffect(skia.DashPathEffect.Make([hgt * 0.07, hgt * 0.05], 0))
    person(c, cx - hgt * 0.10, base, hgt, p)
    person(c, cx + hgt * 0.17, base, hgt * 0.64, p)


class Fam(It):
    """A single family pictogram on the skirting (the hook)."""
    z = 45

    def __init__(self, cx, hgt, rgb=CREAM, t_in=-5.0, outline=False, alpha=1.0):
        super().__init__(t_in, None, None, False)
        self.cx, self.hgt, self.rgb, self.outline, self.alpha = cx, hgt, rgb, outline, alpha

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.hgt, -self.hgt * 1.2, self.cx + self.hgt, 200)

    def draw(self, c, res, t):
        a = self.fade(t) * self.alpha
        if a <= 0.01:
            return
        if not self.outline:
            c.save(); c.translate(self.hgt * 0.04, 8)
            family(c, self.cx, 0, self.hgt, (0, 0, 0), 0.35 * a)
            c.restore()
        family(c, self.cx, 0, self.hgt, self.rgb, a, self.outline)


class Row(It):
    """The 100 families in a row on the skirting, lowest net worth at the left. They step in left to right from
    t_in over `walk` s; tint = [(t0, dur, i0, i1, rgb)]: families i0..i1 take rgb, swept left to right."""
    z = 45

    def __init__(self, t_in, walk, tints):
        super().__init__(t_in, None, None, True)
        self.walk, self.tints = walk, tints

    def bounds(self, res):
        return skia.Rect.MakeLTRB(X0 - 400, -FAM_H * 1.3 - 300, X0 + 100 * P + 400, 300)

    def cues(self):
        return [("ticks", self.t_in + 0.05, 0.05, {})]

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0.01 or t < self.t_in:
            return
        v = res.view
        for i in range(1, 101):
            x = fam_x(i)
            if not (v.left() - 200 < x < v.right() + 200):
                continue
            ti = self.t_in + self.walk * (i - 1) / 99
            u = ramp(t, ti, 0.18)
            if u <= 0:
                continue
            rgb = CREAM
            for (t0, dur, i0, i1, rgb_k) in self.tints:
                if i0 <= i <= i1:
                    tk = t0 + dur * (i - i0) / max(1, i1 - i0)
                    k = ramp(t, tk, 0.15)
                    if k > 0:
                        rgb = mix(rgb, rgb_k, k)
            hgt = FAM_H * (0.97 + 0.06 * hsh(i, 3))
            c.save()
            c.translate(0, (1 - ease_out_back(u, 1.8)) * 60)
            c.save(); c.translate(5, 4)
            family(c, x, 0, hgt, (0, 0, 0), 0.35 * a0 * u)
            c.restore()
            family(c, x, 0, hgt, rgb, a0 * u)
            c.restore()


class MarkerLine(It):
    """The red marker line across the wall at height y: drawn on left to right from t_in over dur, a soft glow."""
    z = 55

    def __init__(self, x0, x1, y, t_in, dur, rgb=RED, width=26.0, seed=1.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y, self.dur, self.rgb, self.width = x0, x1, y, dur, rgb, width
        self.path = wobbly(x0, y, x1, y, 7.0, seed, n=120)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 400, self.x1 + 300, self.y + 400)

    def cues(self):
        return [("marker", self.t_in, 0.12, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        pth = partial_path(self.path, u) if u < 1 else self.path
        g = paint(self.rgb, 0.45 * a, stroke=self.width * 3.0, blur=self.width * 1.6)
        g.setBlendMode(skia.BlendMode.kScreen)
        c.drawPath(pth, g)
        c.drawPath(pth, paint((0, 0, 0), 0.3 * a, stroke=self.width, blur=8))
        c.drawPath(pth, paint(self.rgb, a, stroke=self.width))


class Bracket(It):
    """A white bracket over families i0..i1 with a short stem at its middle (where their post stands)."""
    z = 50

    def __init__(self, i0, i1, y, t_in, rgb=AMBER):
        super().__init__(t_in, None, None, True)
        self.xa, self.xb = fam_x(i0) - P * 0.45, fam_x(i1) + P * 0.45
        self.y, self.rgb = y, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.xa - 200, self.y - 300, self.xb + 200, self.y + 300)

    def cues(self):
        return [("pencil", self.t_in, 0.06, {"dur": 0.3})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.3))
        p = skia.Path()
        xm = (self.xa + self.xb) / 2
        p.moveTo(self.xa, self.y + 50); p.lineTo(self.xa, self.y); p.lineTo(self.xb, self.y); p.lineTo(self.xb, self.y + 50)
        c.drawPath(partial_path(p, u), paint(self.rgb, a, stroke=16))
        _ = xm


class Leaders(It):
    """Thin dashed white leader lines (x0, y0, x1, y1), drawn on from t_in, each ending in a small dot."""
    z = 52

    def __init__(self, lines, t_in, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.lines = lines

    def bounds(self, res):
        xs = [v for ln in self.lines for v in (ln[0], ln[2])]
        ys = [v for ln in self.lines for v in (ln[1], ln[3])]
        return skia.Rect.MakeLTRB(min(xs) - 200, min(ys) - 200, max(xs) + 200, max(ys) + 200)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        for k, (x0, y0, x1, y1) in enumerate(self.lines):
            u = ease_in_out(ramp(t, self.t_in + 0.1 * k, 0.45))
            if u <= 0:
                continue
            p = skia.Path(); p.moveTo(x0, y0); p.lineTo(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u)
            lp = paint(INK, 0.8 * a, stroke=12)
            lp.setPathEffect(skia.DashPathEffect.Make([40.0, 30.0], 0))
            c.drawPath(p, lp)
            c.drawCircle(x0, y0, 22, paint(INK, 0.9 * a))
            if u >= 1:
                c.drawCircle(x1, y1, 22, paint(INK, 0.9 * a))


# ------------------------------------------------------------------ paper things
class Clip(It):
    """A clinic clipboard: brown hardboard, a steel clip, a white sheet. Swings in from t_in (pivot at the clip),
    leaves by sliding up from t_out. lines = [(text, size, font, rgb, dy)] printed centred, dy from the sheet top."""
    z = 60

    def __init__(self, x0, y0, x1, y1, t_in, lines, t_leave=None, rot=-1.2):
        super().__init__(t_in, None, None, True)
        self.r, self.lines, self.t_leave, self.rot = (x0, y0, x1, y1), lines, t_leave, rot

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 500, y0 - 900, x1 + 500, y1 + 500)

    def cues(self):
        out = [("slide", self.t_in, 0.1, {})]
        if self.t_leave:
            out.append(("slide", self.t_leave, 0.05, {}))
        return out

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = ramp(t, self.t_in, 0.15)
        dy = 0.0
        if self.t_leave and t >= self.t_leave:
            u = ease_in_out(ramp(t, self.t_leave, 0.5))
            dy = -u * 2500
            a *= 1 - ramp(t, self.t_leave + 0.25, 0.25)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.r
        u = ramp(t, self.t_in, 0.55)
        ang = self.rot + (1 - ease_out_back(u, 2.0)) * 14.0
        px, py = (x0 + x1) / 2, y0
        c.save()
        c.translate(0, dy + (1 - ease_out_cubic(min(1, u * 1.6))) * -500)
        c.translate(px, py); c.rotate(ang); c.translate(-px, -py)
        board = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 60, 60)
        c.drawRRect(board, paint((0, 0, 0), 0.55 * a, blur=60))
        c.drawRRect(board, lin(x0, y0, x1, y1, [(150, 104, 62), (122, 82, 46), (98, 64, 36)]))
        c.drawRRect(board, paint((60, 38, 20), 0.6 * a, stroke=8))
        m = (x1 - x0) * 0.06
        sheet = skia.Rect.MakeLTRB(x0 + m, y0 + m * 1.9, x1 - m, y1 - m)
        c.drawRect(sheet, paint((0, 0, 0), 0.25 * a, blur=20))
        c.save(); c.clipRect(sheet)
        tile_rect(c, tex(res, "paper", 1024), sheet, BOARD.PAPER_W, ox=x0, oy=y0)
        c.restore()
        if a < 1:
            c.drawRect(sheet, paint((122, 82, 46), 1 - a))
        cw = (x1 - x0) * 0.42                              # the steel clip
        clip = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(px - cw / 2, y0 + m * 0.5, px + cw / 2, y0 + m * 2.6), 40, 40)
        c.drawRRect(clip, paint((0, 0, 0), 0.4 * a, blur=24))
        c.drawRRect(clip, lin(0, y0 + m * 0.5, 0, y0 + m * 2.6, [(236, 240, 244), (160, 168, 176), (210, 216, 222)]))
        c.drawCircle(px, y0 + m * 1.0, m * 0.28, paint((90, 96, 104), a))
        sx0, sx1 = sheet.left() + m * 0.6, sheet.right() - m * 0.6
        for (text, size, font, rgb, dyl) in self.lines:
            s = min(size, fit(res, text, sx1 - sx0, font, 0.01))
            dtext(c, res, text, px, sheet.top() + dyl, s, font, paint(rgb, a), 0.01, "center")
        self.extra(c, res, t, a, sheet)
        c.restore()

    def extra(self, c, res, t, a, sheet):
        pass


class Form(Clip):
    """The NET WORTH CHECK-UP form: three printed rows with tick boxes; at each row's time a ballpoint tick and the
    handwritten examples appear (typed on, no digits); the last row gets a double underline."""

    def __init__(self, x0, y0, x1, y1, t_in, rows, times, head):
        super().__init__(x0, y0, x1, y1, t_in, [(head, 250.0, "num", PAPER_INK, 520.0)], None, rot=0.8)
        self.rows, self.times = rows, times

    def cues(self):
        return [("slide", self.t_in, 0.1, {})] + [("pencil", tk, 0.08, {"dur": 0.4}) for tk in self.times]

    def extra(self, c, res, t, a, sheet):
        lx = sheet.left() + 260
        c.drawLine(sheet.left() + 160, sheet.top() + 640, sheet.right() - 160, sheet.top() + 640,
                   paint(PAPER_INK, 0.8 * a, stroke=8))
        for k, ((lab, ex), tk) in enumerate(zip(self.rows, self.times)):
            y = sheet.top() + 1150 + k * 900
            bx = skia.Rect.MakeLTRB(lx, y - 230, lx + 230, y)
            c.drawRect(bx, paint(PAPER_INK, 0.85 * a, stroke=10))
            dtext(c, res, lab, lx + 340, y - 10, 270, "num", paint(PAPER_INK, a))
            if t >= tk:
                u = ramp(t, tk, 0.25)
                p = skia.Path()
                p.moveTo(lx + 30, y - 120); p.lineTo(lx + 100, y - 40); p.lineTo(lx + 260, y - 300)
                c.drawPath(partial_path(p, u), paint(BALL, a, stroke=22))
                if ex:
                    n = int(len(ex) * ramp(t, tk + 0.1, 0.5) + 0.999)
                    s = min(210.0, fit(res, ex, sheet.right() - 180 - (lx + 340), "pen"))
                    dtext(c, res, ex[:n], lx + 340, y + 260, s, "pen", paint(BALL, a))
                else:
                    w_ = tw(res, lab, 270, "num")
                    for j, dd in enumerate((40, 80)):
                        uu = ramp(t, tk + 0.1 * j, 0.25)
                        c.drawPath(partial_path(wobbly(lx + 330, y + dd, lx + 360 + w_, y + dd, 4, 3 + j), uu),
                                   paint(BALL, a, stroke=12))
        dtext(c, res, "FOR EDUCATION ONLY \u00b7 NOT FINANCIAL ADVICE", (sheet.left() + sheet.right()) / 2,
              sheet.bottom() - 140, 110, "body", paint(PAPER_MUTE, a), 0.03, "center")


class Poster(It):
    """The NET-WORTH-FOR-AGE growth chart, taped to the wall: title, grid ($0-$600K), age bands, the blue median
    curve drawing on through the six age dots from t0 to t1 (each dot pops as the curve reaches it); labels =
    [(i, text, size, rgb, t, dx, dy, align)] next to dot i; you = (t, x, y, tx, ty): a ballpoint 'you?' and an arrow."""
    z = 60

    def __init__(self, x0, y0, x1, y1, t_in, pts, t0, t1, labels, you=None):
        super().__init__(t_in, None, None, True)
        self.r, self.pts, self.t0, self.t1, self.labels, self.you = (x0, y0, x1, y1), pts, t0, t1, labels, you
        self.px0, self.px1 = x0 + 520, x1 - 130
        self.py0, self.py1 = y0 + 1000, y1 - 820                 # plot top ($600K) .. bottom ($0)
        self.vmax = 600_000

    def xy(self, i, v):
        bw = (self.px1 - self.px0) / 6
        return self.px0 + (i + 0.5) * bw, self.py1 - (self.py1 - self.py0) * v / self.vmax

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 400, y0 - 400, x1 + 400, y1 + 400)

    def cues(self):
        out = [("slide", self.t_in, 0.08, {}), ("pencil", self.t0, 0.07, {"dur": max(0.3, self.t1 - self.t0)})]
        if self.you:
            out.append(("pencil", self.you[0], 0.07, {"dur": 0.5}))
        return out

    def curve(self):
        P_ = [self.xy(i, v) for i, (_, v) in enumerate(self.pts)]
        path = skia.Path()
        path.moveTo(*P_[0])
        for k in range(len(P_) - 1):                         # Catmull-Rom through the dots
            p0 = P_[max(0, k - 1)]; p1 = P_[k]; p2 = P_[k + 1]; p3 = P_[min(len(P_) - 1, k + 2)]
            c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
            c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
            path.cubicTo(c1[0], c1[1], c2[0], c2[1], p2[0], p2[1])
        return path, P_

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = ramp(t, self.t_in, 0.2)
        x0, y0, x1, y1 = self.r
        u_in = ease_out_cubic(ramp(t, self.t_in, 0.4))
        c.save()
        c.translate(0, (1 - u_in) * 300)
        sheet = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.drawRect(skia.Rect.MakeLTRB(x0 + 30, y0 + 50, x1 + 50, y1 + 70), paint((0, 0, 0), 0.5 * a, blur=70))
        c.save(); c.clipRect(sheet)
        tile_rect(c, tex(res, "paper", 1024), sheet, BOARD.PAPER_W, ox=x0, oy=y0)
        c.drawRect(sheet, lin(x0, y0, x1, y1, [(255, 255, 255, 0), (0, 0, 0, 18)]))
        c.restore()
        for (tx, ty, rr) in ((x0 + 60, y0 + 10, -8), (x1 - 60, y0 + 10, 8)):          # tape strips
            c.save(); c.translate(tx, ty); c.rotate(rr)
            c.drawRect(skia.Rect.MakeLTRB(-220, -70, 220, 70), paint((232, 226, 200), 0.75 * a))
            c.restore()
        cx = (x0 + x1) / 2
        ink = paint(PAPER_INK, a)
        s = min(250.0, fit(res, F.CHART_HEAD, x1 - x0 - 380, "num", 0.01))
        dtext(c, res, F.CHART_HEAD, cx, y0 + 430, s, "num", ink, 0.01, "center")
        s2 = min(150.0, fit(res, F.CHART_SUB, x1 - x0 - 380, "body", 0.02))
        dtext(c, res, F.CHART_SUB, cx, y0 + 650, s2, "body", paint(PAPER_MUTE, a), 0.02, "center")
        # grid
        gp = paint(GRID, a, stroke=6)
        for k in range(0, 7):
            v = k * 100_000
            _, yk = self.xy(0, v)
            c.drawLine(self.px0, yk, self.px1, yk, gp if k else paint(PAPER_INK, a, stroke=10))
            lab = "$0" if k == 0 else f"${k * 100}K"
            dtext(c, res, lab, self.px0 - 40, yk + cap_h(res, "body", 130) * 0.5, 130, "body", paint(PAPER_MUTE, a),
                  0.0, "right")
        c.drawLine(self.px0, self.py0, self.px0, self.py1, paint(PAPER_INK, a, stroke=10))
        for i, (age, _) in enumerate(self.pts):
            xk, _ = self.xy(i, 0)
            c.drawLine(xk, self.py0, xk, self.py1, paint(GRID, 0.6 * a, stroke=4))
            lab = "<35" if i == 0 else age
            dtext(c, res, lab, xk, self.py1 + 190, 128, "num", paint(PAPER_INK, a), 0.0, "center")
        dtext(c, res, "AGE OF THE HEAD OF THE FAMILY", cx + 200, self.py1 + 400, 120, "body", paint(PAPER_MUTE, a), 0.03,
              "center")
        dtext(c, res, F.CHART_NOTE, cx, y1 - 140, 120, "body", paint(PAPER_MUTE, a), 0.03, "center")
        # the curve and its dots
        path, P_ = self.curve()
        u = ramp(t, self.t0, self.t1 - self.t0)
        if t >= self.t0:
            pth = partial_path(path, u) if u < 1 else path
            c.drawPath(pth, paint(CHART_BLUE, a, stroke=30))
            for i, (px, py) in enumerate(P_):
                ti = self.t0 + (self.t1 - self.t0) * i / (len(P_) - 1)
                if t >= ti:
                    k = pop_scale(t, ti, 0.25, 0.4)
                    c.drawCircle(px, py, 62 * k, paint((255, 255, 255), a))
                    c.drawCircle(px, py, 62 * k, paint(CHART_BLUE, a, stroke=22))
        for (i, text, size, rgb, tl, dx, dy, align) in self.labels:
            if t < tl:
                continue
            px, py = P_[i]
            k = pop_scale(t, tl, 0.24, 0.10)
            fl = bump(t, tl, 0.03, 0.35)
            c.save()
            c.translate(px + dx, py + dy); c.scale(k, k)
            dtext(c, res, text, 0, 0, size, "num", paint(rgb, a * ramp(t, tl, 0.04)), 0.0, align)
            if fl > 0.01:
                fp = paint((255, 255, 255), 0.6 * fl * a)
                fp.setBlendMode(skia.BlendMode.kScreen)
                dtext(c, res, text, 0, 0, size, "num", fp, 0.0, align)
            c.restore()
        if self.you and t >= self.you[0]:
            ty_, yx, yy, ax, ay = self.you
            n = int(len(F.YOU_TXT) * ramp(t, ty_, 0.35) + 0.999)
            dtext(c, res, F.YOU_TXT[:n], yx, yy, 260, "pen", paint(BALL, a), 0.0, "left")
            uu = ramp(t, ty_ + 0.3, 0.35)
            if uu > 0:
                arr = skia.Path()
                sx, sy = yx - 40, yy - 170
                arr.moveTo(sx, sy); arr.quadTo((sx + ax) / 2 - 120, (sy + ay) / 2 + 60, ax, ay)
                c.drawPath(partial_path(arr, uu), paint(BALL, a, stroke=16))
                if uu >= 1:
                    ang = math.atan2(ay - ((sy + ay) / 2 + 60), ax - ((sx + ax) / 2 - 120))
                    for da in (2.5, -2.5):
                        c.drawLine(ax, ay, ax - 90 * math.cos(ang + da * 0.2), ay - 90 * math.sin(ang + da * 0.2),
                                   paint(BALL, a, stroke=16))
        c.restore()


# ------------------------------------------------------------------ the frame's fixed parts
class Band(Item):
    """Bottom (top=False): from y down, the plain wall, darkened, so the captions and the fixed lines sit on a calm
    surface and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
    z = 95

    def __init__(self, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.soft = y, top, soft

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        if self.top:
            y0, y1 = Hh * (self.y + self.soft / 2), Hh * (self.y - self.soft / 2)
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
        else:
            y0, y1 = Hh * (self.y - self.soft / 2), Hh * (self.y + self.soft / 2)
            r = skia.Rect.MakeLTRB(0, y0, W, Hh)
        c.saveLayer(r, None)
        c.drawRect(r, paint(BG, 1.0))
        if not self.top:
            c.save(); c.clipRect(r); c.setMatrix(m)
            v = res.view
            tile_rect(c, tex(res, "wall", 1024), v, BOARD.WALL_W)
            mp = paint(NIGHT, 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(v, mp)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 150), (0, 0, 0, 185), (0, 0, 0, 205)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, paint((0, 0, 0), 0.6))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0160, gap=0.024):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(res, s, 0.78 * W, "fixed", 0.0) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "fixed", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.0, "center")
            dtext(c, res, s, x, y, fs, "fixed", paint((232, 236, 228), 0.92), 0.0, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global LOOP
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    LOOP = math.floor(dur * 30) / 30
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.0, 1.01, 1.02), grain=0.016, glow=0.24, vignette=0.6, curve=0.14,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []                                         # the room is in make_score.py (an HVAC hush)
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.16, zmax=1.6, radius=None, va="center"):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F
        (va='bottom': the box's bottom edge on BOT_F, for a row standing on the skirting)."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        if va == "bottom":
            cy = y1 + (0.5 - BOT_F) * FH / z
        elif va == "top":
            cy = y0 + (0.5 - TOP_F) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.7 * FH / z, strength)
        return z

    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_avg, t1_one, t1_dollars = W(1, "average"), W(1, "one"), W(1, "dollars")
    t2_typ, t2_two = W(2, "typical"), W(2, "Two")
    t3_both, t3_fed, t3_survey = W(3, "Both"), W(3, "Federal"), W(3, "survey")
    t4_line, t4_poor, t4_rich = W(4, "Line"), W(4, "poorest"), W(4, "richest")
    t5_middle, t5_median = W(5, "middle"), W(5, "median")
    t6_avg, t6_adds, t6_splits, t6_evenly = W(6, "average"), W(6, "adds"), W(6, "splits"), W(6, "evenly")
    t7_richest, t7_tenth, t7_nine, t7_each = W(7, "richest"), W(7, "tenth"), W(7, "nine"), W(7, "each")
    t8_drags, t8_three, t8_families = W(8, "drags"), W(8, "three"), W(8, "families")
    t9_age, t9_under, t9_33 = W(9, "age"), W(9, "under"), W(9, "thirty-three")
    t10_seventy, t10_five = W(10, "seventy"), W(10, "five hundred")
    t11_net, t11_own, t11_minus, t11_owe = W(11, "Net"), W(11, "own"), W(11, "minus"), W(11, "owe")
    t12_compare, t12_median, t12_age, t12_not = W(12, "compare"), W(12, "median"), W(12, "age"), W(12, "not")
    t12_you = W(12, "yourself")
    t_reset = L(10)                                               # A1 back to its frame-0 state (off camera)

    # ============================================================ the world
    rm = Room()
    film.items[film.items.index(film.board)] = rm
    film.board = rm

    # ============================================================ A1: the hook, lines 1-3 (and the loop)
    QS = 420.0
    q_base = [-4560.0, -4080.0, -3600.0]
    for i, s in enumerate(F.Q_TXT):
        add(Txt(s, 0.0, q_base[i], QS, rgb=AMBER if i == 2 else INK, max_w=3300, glow=0.25 if i == 2 else 0.0))
    yA = H(F.MEAN)                                                # 2,483 px: the average's height
    ax_, mx_ = -1380.0, 1460.0                                    # the two posts
    add(Post(ax_, [(-5.0, F.MEAN)], w=56, rod=2780.0, arm=(-40.0, 1120.0)))
    add(Post(mx_, [(-5.0, F.MEAN), (t2_two - 0.04, F.MEAN), (t2_two + 0.34, F.MEDIAN), (t_reset, F.MEDIAN),
                   (t_reset + 0.5, F.MEAN)], w=56, rod=2780.0, arm=(-1120.0, 40.0)))
    add(Fam(-820.0, 340.0, outline=True, alpha=0.85))            # the 'average family': a dashed outline
    add(Fam(880.0, 340.0))                                       # the typical family
    add(Wristband(F.AVG_LBL + " \u00b7 2025", ax_ + 110, -yA - 200, 120.0, stripe=RED, align="left"))
    add(Txt(F.MEAN_TXT, ax_ + 110, -yA + 560, 480.0, rgb=RED, align="left", max_w=1450, glow=0.3))
    qm = add(Txt("?", 900.0, -yA - 120, 380.0, rgb=AMBER, glow=0.3))
    qm.away = (t2_two - 0.02, t_reset + 0.45)
    add(Wristband(F.MED_LBL + " \u00b7 2025", mx_ - 110, -1290.0, 120.0, stripe=BLUE, align="right"))
    add(Txt(F.MEDIAN_TXT, mx_ - 110, -820.0, 420.0, rgb=BLUE, align="right", land=t2_two - 0.03, ph=F.NUM_PH,
            reset=t_reset, max_w=1600, glow=0.3, gain=0.1))
    bA1 = (-1750.0, -4950.0, 1750.0, 230.0)
    # line 3: the source, lettered on the wall under the question, with two leader lines to the two numbers
    src = add(Txt(F.SRC_TXT, 0.0, -3110.0, 300.0, t_in=t3_fed - 0.05, rgb=INK, max_w=3200))
    src.away = (L(4) + 0.4, None)
    src2 = add(Txt(F.SRC_SUB, 0.0, -2920.0, 120.0, t_in=t3_survey - 0.1, rgb=MUTE, font="body", track=0.03,
                   max_w=3300, shadow=False, sound=False))
    src2.away = (L(4) + 0.4, None)
    add(Leaders([(80.0, -2850.0, 470.0, -2130.0), (900.0, -2850.0, mx_ - 600, -1420.0)],
                t3_both + 0.05, t_out=L(4) + 0.4))

    # ============================================================ A2: the row of families, lines 4-8
    t_walk = t4_line - 0.1
    add(Row(t_walk, max(0.9, t4_rich - t_walk + 0.15), [
        (t5_middle - 0.05, 0.0, 50, 50, BLUE),
        (t7_richest, 0.35, 91, 100, AMBER),
        (t8_three - 0.15, 0.55, 1, 49, BLUE_L),
        (t8_three + 0.4, 0.25, 51, 75, BLUE_L),
    ]))
    rx0, rx1 = X0, X0 + 100 * P
    hd_away = (L(5) - 0.15, None)
    add(Txt(F.LINE_HEAD[0], rx0, -1880.0, 280.0, t_in=t4_line, align="left", max_w=1800, away=hd_away))
    add(Txt(F.LINE_HEAD[1], rx0, -1560.0, 280.0, t_in=t4_line + 0.15, align="left", max_w=1800, away=hd_away,
            sound=False))
    add(Txt(F.LINE_SUB, rx0, -1290.0, 120.0, t_in=t4_line + 0.3, rgb=MUTE, font="body", align="left", track=0.02,
            max_w=1800, away=hd_away, sound=False))
    add(Txt(F.SCALE_TXT, rx0, -1120.0, 105.0, t_in=t4_line + 0.45, rgb=MUTE, font="body", align="left", track=0.03,
            max_w=1800, away=hd_away, sound=False))
    # no. 50, the median
    x50 = fam_x(50)
    add(Post(x50, [(-5.0, 0), (t5_middle, 0), (t5_middle + 0.45, F.MEDIAN)], w=30, rod=None, arm=(-95.0, 95.0),
             t_in=t5_middle - 0.05))
    add(Txt(F.MIDDLE_LBL, x50, -1250.0, 230.0, t_in=L(5) + 0.1, rgb=INK, away=(L(6), None), max_w=1750, sound=False))
    add(Txt(F.MEDIAN_TXT, x50, -830.0, 330.0, rgb=BLUE, land=t5_median - 0.03, glow=0.3, gain=0.09))
    add(Wristband(F.MED_LBL + " \u00b7 2025", x50, -600.0, 95.0, t_in=t5_median + 0.1, stripe=BLUE))
    # the average: a red line across the row
    t_line0 = t6_adds - 0.1
    add(MarkerLine(rx0 - 150, rx1 + 150, -yA, t_line0, max(0.9, t6_evenly + 0.15 - t_line0)))
    add(Txt(F.AVG_LINE_LBL, rx0, -yA - 190, 600.0, rgb=RED, align="left", land=t6_avg - 0.03, glow=0.3,
            max_w=4950, gain=0.09))
    add(Txt(F.AVG_LINE_SUB + " \u00b7 2025", rx0, -yA - 850, 280.0, t_in=t6_adds - 0.05, rgb=INK, font="body",
            align="left", track=0.01, max_w=4950, sound=False))
    # the richest tenth
    x_top = (fam_x(91) + fam_x(100)) / 2
    add(Bracket(91, 100, -FAM_H - 70, t7_richest - 0.05))
    t_up0, t_up1 = t7_tenth - 0.05, t7_nine - 0.04
    top_post = add(Post(x_top, [(-5.0, 0), (t_up0, 0), (t_up1, F.TOP10_MEAN)], w=120, rod=None, arm=(-420.0, 420.0),
                        t_in=t7_richest, label_step=1_000_000, lab_side=-1, lab_size=420, lab_win=(t_up0 - 0.2, L(8)),
                        lab_rgb=INK))
    yT = H(F.TOP10_MEAN)
    add(Txt(F.TOP_LBL, x_top, -yT - 1850, 560.0, t_in=t7_richest + 0.3, rgb=INK, max_w=3200, sound=False))
    add(Txt(F.TOP10_TXT, x_top, -yT - 760, 1000.0, rgb=AMBER, land=t7_nine - 0.03, max_w=3400, glow=0.35, gain=0.12))
    add(Wristband(F.TOP_SUB + " \u00b7 2025", x_top, -yT - 330, 200.0, t_in=t7_nine + 0.15, stripe=AMBER))
    # no. 75 and the three-in-four
    x75 = fam_x(75)
    add(Post(x75, [(-5.0, 0), (t8_three - 0.1, 0), (t8_three + 0.4, F.P75)], w=30, rod=None, arm=(-95.0, 95.0),
             t_in=t8_drags))
    add(Txt(F.P75_TXT, x75 - 170, -H(F.P75) + 60, 300.0, rgb=BLUE_L, align="right", land=t8_three + 0.38, glow=0.2,
            gain=0.08))
    add(Wristband(F.P75_LBL + " \u00b7 2025", x75 - 170, -H(F.P75) - 330, 100.0, t_in=t8_three + 0.5, stripe=BLUE,
                  align="right"))
    add(Txt(F.BELOW_TXT[0], rx0, -4750.0, 720.0, t_in=t8_three + 0.2, rgb=BLUE_L, align="left", max_w=5800, glow=0.2))
    add(Txt(F.BELOW_TXT[1], rx0, -4080.0, 470.0, t_in=t8_families - 0.05, rgb=INK, align="left", max_w=5800,
            sound=False))
    add(Txt(F.LINE_NOTE, rx0, -1500.0, 150.0, t_in=t8_families + 0.1, rgb=MUTE, font="body", align="left", track=0.03,
            max_w=3300, shadow=False, sound=False))

    # ============================================================ B1: the net-worth-for-age chart, lines 9-10, 12
    bx0, by0, bx1, by1 = 4650.0, -13600.0, 8150.0, -8500.0
    t_c0, t_c1 = t9_33 - 0.05, t10_five - 0.03
    labels = [(0, F.AGE_TXT[0][0], 200.0, PAPER_INK, t9_under, 430.0, -330.0, "left"),
              (0, F.AGE_TXT[0][1], 320.0, CHART_BLUE, t9_33 - 0.03, 430.0, 30.0, "left"),
              (5, "75+", 200.0, PAPER_INK, t10_seventy, 70.0, -450.0, "right"),
              (5, F.AGE_TXT[5][1], 320.0, CHART_BLUE, t10_five - 0.03, 70.0, -150.0, "right")]
    poster = add(Poster(bx0, by0, bx1, by1, L(9) + 0.05, F.AGE, t_c0, t_c1, labels))
    cx3, cy3 = poster.xy(3, 0)
    poster.you = (t12_you, cx3 + 120, poster.xy(3, 210_000)[1], cx3 - 120, poster.xy(3, 330_000)[1])
    bB1 = (bx0 - 60, by0 - 60, bx1 + 60, by1 + 60)

    # ============================================================ B2: the NET WORTH CHECK-UP form, line 11
    fx0, fy0, fx1, fy1 = 300.0, -13400.0, 3500.0, -8750.0
    add(Form(fx0, fy0, fx1, fy1, L(11) - 0.4, F.FORM_ROWS, [t11_own - 0.05, t11_owe - 0.05, E(11) - 0.1],
             F.FORM_HEAD))
    bB2 = (fx0 - 100, fy0 - 100, fx1 + 100, fy1 + 100)

    # ============================================================ lights
    def win(a, b):
        return [(-5.0, 0.3), (a - 0.4, 0.3), (a, 1.0), (b, 1.0), (b + 0.5, 0.3)]
    add(Lamps([
        (0.0, -2600.0, 3600.0, [(-5.0, 1.0), (E(3) + 0.2, 1.0), (L(4) + 0.3, 0.3), (t12_not - 0.2, 0.3),
                                 (hold0 - 0.1, 1.0)]),
        (6600.0, -2600.0, 5200.0, win(L(4), E(8) + 0.2)),
        (x_top, -yT, 3200.0, win(t7_tenth, E(7) + 0.3)),
        ((bx0 + bx1) / 2, (by0 + by1) / 2, 3600.0, win(L(9), E(10) + 0.2) + [(t12_compare, 0.3), (t12_median, 1.0),
                                                                             (t12_not, 1.0), (t12_not + 0.5, 0.3)]),
        ((fx0 + fx1) / 2, (fy0 + fy1) / 2, 3200.0, win(L(11), E(11) + 0.2)),
    ]))

    # ============================================================ camera
    z0 = frame(0.0, *bA1, rot=-0.1)
    frame(t1_one, *bA1, rot=-0.08, k=1.012)
    frame(E(1) + 0.1, *bA1, rot=-0.06, k=1.02, light=(400, -2000))
    frame(t2_two + 0.3, *bA1, rot=-0.04, k=1.03, light=(900, -1200))
    frame(E(2) + 0.15, *bA1, rot=-0.03, k=1.035, light=(900, -1200))
    frame(t3_fed, *bA1, rot=0.0, k=1.04, light=(0, -2900))
    frame(E(3) + 0.1, *bA1, rot=0.02, k=1.05, light=(0, -2600))
    bRow = (rx0 - 150, -2100.0, rx0 + 1850, 260.0)
    frame(L(4) + 0.4, *bRow, rot=-0.06, va="bottom")
    frame(E(4) - 0.05, *bRow, rot=-0.05, k=1.025, va="bottom")
    b50 = (x50 - 950, -1550.0, x50 + 950, 260.0)
    frame(t5_middle + 0.2, *b50, rot=0.08, va="bottom", light=(x50, -700))
    frame(E(5) + 0.15, *b50, rot=0.07, k=1.025, va="bottom", light=(x50, -700))
    bAvg = (rx0 - 150, -3500.0, rx0 + 5100, 260.0)
    frame(L(6) + 0.35, *bAvg, rot=-0.06, va="bottom")
    frame(E(6), *bAvg, rot=-0.05, k=1.02, va="bottom")
    bTop0 = (x_top - 1500, -3200.0, x_top + 1100, 260.0)
    frame(t7_richest + 0.1, *bTop0, rot=0.05, light=(x_top, -1500), va="bottom")

    def head_box(t, k=1.0):
        yh = top_post.hp(t)
        return (x_top - 1900, -yh - 2600, x_top + 1300, -yh + 1500)
    for f in (0.35, 0.7):
        tk = t_up0 + f * (t_up1 - t_up0)
        frame(tk, *head_box(tk), rot=0.04, light=(x_top, -top_post.hp(tk)))
    bTop1 = (x_top - 1900, -yT - 2200, x_top + 1300, -yT + 900)
    frame(t7_nine + 0.25, *bTop1, rot=0.03, light=(x_top, -yT - 600))
    bWall = (rx0 - 300, -yT - 2300, rx1 + 400, 300.0)
    t_w0, t_w1 = t7_nine + 0.25, min(E(7) + 0.25, L(8) - 0.05)
    for f in (0.3, 0.6):                                          # pull back with the label held at the top
        bx = [a_ + (b_ - a_) * f for a_, b_ in zip(bTop1, bWall)]
        bx[1] = -yT - 2300
        frame(t_w0 + (t_w1 - t_w0) * f, *bx, rot=0.02, va="top", strength=0.12, light=(x_top, -yT * 0.6))
    frame(t_w1, *bWall, rot=0.0, strength=0.08, va="top")
    b3in4 = (rx0 - 150, -5300.0, rx0 + 5900, 260.0)
    frame(L(8) + 0.45, *b3in4, rot=-0.05, light=(6400, -2600), va="bottom")
    frame(t8_three + 0.3, *b3in4, rot=-0.04, k=1.012, light=(6400, -2600), va="bottom")
    frame(E(8) + 0.15, *b3in4, rot=-0.03, k=1.02, light=(6400, -2600), va="bottom")
    frame(L(9) + 0.4, *bB1, rot=0.06)
    frame(t9_33 + 0.2, *bB1, rot=0.05, k=1.012)
    frame(t10_five + 0.2, *bB1, rot=0.04, k=1.024)
    frame(E(10) + 0.1, *bB1, rot=0.035, k=1.03)
    frame(L(11) + 0.35, *bB2, rot=-0.06)
    frame(t11_owe, *bB2, rot=-0.05, k=1.015)
    frame(E(11) + 0.1, *bB2, rot=-0.04, k=1.025)
    frame(t12_median, *bB1, rot=0.05)
    frame(t12_not - 0.05, *bB1, rot=0.04, k=1.012)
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
    assert t12_not + 0.3 < t_A < hold[0] - 0.05, ("no room for the loop", t12_not, t_A, hold[0])
    assert t_reset + 0.6 < t12_not, "A1 must be back in its frame-0 state before the camera returns"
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

    # ============================================================ sound
    film.cue("impact", t2_two - 0.02, 0.08)
    film.cue("impact", t5_median - 0.02, 0.06)
    film.cue("impact", t6_avg - 0.04, 0.06)
    film.cue("riser", t_up0 - 0.1, 0.06, dur=max(0.5, t_up1 - t_up0 + 0.1))
    film.cue("impact", t7_nine - 0.02, 0.1)
    film.cue("impact", t8_three + 0.36, 0.06)
    film.cue("impact", t9_33 - 0.02, 0.06)
    film.cue("impact", t10_five - 0.02, 0.07)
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
        if any(-0.2 <= s - t_w <= 0.9 for s in starts):   # a whoosh that rings into a line's first words stays soft
            g_w = min(g_w, 0.12)
        if any(s - 0.1 <= t_w <= e for s, e in zip(starts, ends)):    # ... and one under speech
            g_w = min(g_w, 0.16)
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
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2), l3=E(3) + 0.05, l4=E(4) + 0.05, l5=E(5) + 0.1,
                      l6=E(6) + 0.1, l7a=t7_tenth + 0.5, l7=t7_nine + 0.4, l7w=L(8) - 0.05, l8=E(8) + 0.1,
                      l9=E(9) + 0.05, l10=E(10) + 0.1, l11=E(11) + 0.05, l12=t12_not - 0.1, end=dur - 0.2)
    film._timing_report = T.report()
    return film
