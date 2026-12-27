"""156: OVERDRAFT FEES EXPLAINED: A $34 FEE IS 17,000% APR.  Vertical Short (1080x1920) on this film's own world,
THE 2 A.M. ALERT: a bed at night seen from above, a slate-navy cotton duvet in soft folds (make_board.py cotton.png,
folds.png) lit by a phone lying face-up (cold blue glow) and a bedside lamp (a warm pool where the papers are).
The big words are LIGHT thrown onto the cloth (Sora). The phone's lock screen shows 17,000% APR where the clock would
be, with an OVERDRAFT FEE alert (Inter): an illustration of the CFPB's own 2014 example. Three printouts lie on the
duvet: recreations of the CFPB press release (31 Jul 2014), the CFPB fact sheet (Jan 2024) and Regulation E,
12 CFR 1005.17 (Source Serif): real words only, the rest grey rows, yellow highlighter on the spoken words. A yellow
sticky note (Shadows Into Light) carries the three-step lesson.

  TRUE SCALE  the fee tower: one $34 fee slip for every 3 days of a year (121 full slips and two thirds of one),
              4 world px of height per dollar (facts.SLIP_PX_PER_USD), standing on the $24 purchase slip drawn at the
              same scale: 16,547 px of fees on 96 px of loan = 172.4 times = the 17,000% APR.
  COLOURS     red = fees, amber = the $24, white light = words, yellow = highlighter.
  FIGURES     every figure comes from facts.py; a figure appears whole on its spoken word (a dim placeholder before
              it), never rolling, never typed on.
  Layout (x right, y down, world px):
      PHONE   the phone (x -1050..1050, y 0..4400), the hook question above it, the arithmetic to its right
                                                                          1-2, 7, 12 (loop)
      TOWER   the fee slips above the phone (x -750..750, y -60..-16,700) with its labels      7
      DOC14   the CFPB press release, left of the phone (centre x -5600)                       3-6
      DOC24   the CFPB fact sheet, upper right (centre x 5600)                                 8
      REG     Regulation E, lower right (centre x 5500), the sticky note under it             9-12
Camera: PHONE (frame 0) -> the arithmetic -> DOC14 -> PHONE, up the TOWER, the whole tower -> DOC24 -> REG -> the
note -> the frame-0 key; the last 0.6 s hold it frame by frame (handheld wobble cancelled, as in films 128-155).
Everything in the frame-0 view is back in its frame-0 state before the camera returns, so the last frame is the first.
Resting frames keep lettering between 8.5 % and 64 % of the height and 6 % and 86.5 % of the width; Band redraws the
plain duvet below 65.5 % and a dark fade above 6.1 % (captions, fixed lines, the player's icons).
"""
import math
import pathlib
import re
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
BG = (6, 8, 14)                   # the dark beyond the bed
DIM = (2, 3, 7)
LIGHT = (255, 246, 230)           # projected words
LMUTE = (190, 200, 222)
LRED = (255, 98, 86)              # fees
LAMBER = (255, 198, 96)           # the $24
COOL = (120, 170, 255)            # phone light
WARM = (255, 196, 130)            # bedside lamp
PAPER_INK = (26, 28, 36)
PAPER_MUTE = (112, 114, 122)
ROW = (204, 202, 194)             # grey body rows
HILITE = (255, 226, 40)
NOTE = (252, 222, 96)
PEN = (22, 38, 118)
FEE_A, FEE_B = (206, 56, 50), (172, 40, 40)
LOAN_SLIP = (246, 194, 80)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.64
LEFT_F, RIGHT_F = 0.06, 0.865

LOOP = None

# ------------------------------------------------------------------ font metrics without a renderer (layouts and
# camera boxes are worked out at build time; drawing uses res.font with the same files)
_TF = {}


def tf(font):
    if font not in _TF:
        _TF[font] = skia.Typeface.MakeFromFile(str(HERE / "fonts" / f"{font}.ttf"))
    return _TF[font]


def mw(text, size, font, track=0.0):
    f = skia.Font(tf(font), size)
    return sum(f.getWidths(f.textToGlyphs(text))) + track * size * max(0, len(text) - 1)


_CAP = {}


def mcap(font, size):
    if font not in _CAP:
        f = skia.Font(tf(font), 1000)
        _CAP[font] = -f.getPath(f.textToGlyphs("H")[0]).computeTightBounds().top() / 1000
    return _CAP[font] * size


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="left"):
    total = mw(text, size, font, track)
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


def fit(text, width, font, track=0.0, cap=None):
    s = width / max(1e-6, mw(text, 1000, font, track)) * 1000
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


def lin(x0, y0, x1, y1, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                               [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos))
    return p


def rad(x, y, r, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), max(1.0, r),
                                               [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos))
    return p


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def add_glow(c, x, y, r, rgb, a, sy=1.0):
    if a <= 0.005:
        return
    p = rad(0, 0, r, [(rgb[0], rgb[1], rgb[2], int(255 * min(1.0, a))), (rgb[0], rgb[1], rgb[2], int(90 * min(1.0, a))),
                      (rgb[0], rgb[1], rgb[2], 0)], [0.0, 0.4, 1.0])
    p.setBlendMode(skia.BlendMode.kScreen)
    c.save(); c.translate(x, y); c.scale(1.0, sy)
    c.drawCircle(0, 0, r, p)
    c.restore()


def hsh(i, salt=0):
    v = math.sin(i * 12.9898 + salt * 78.233) * 43758.5453
    return v - math.floor(v)


def pop_scale(t, t0, dur=0.24, k=0.12):
    if t < t0:
        return 1.0 + k
    u = min(1.0, (t - t0) / dur)
    return 1.0 + k * (1 - ease_out_back(u, 2.2))


def bump(t, t0, rise=0.06, decay=0.5):
    if t < t0:
        return 0.0
    if t < t0 + rise:
        return (t - t0) / rise
    return max(0.0, 1 - (t - t0 - rise) / decay)


def keyed(keys, t):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t < t1:
            if t1 - t0 <= 1e-6:
                return v1
            return v0 + (v1 - v0) * ease_in_out((t - t0) / (t1 - t0))
    return keys[-1][1]


def wobbly(x0, y0, x1, y1, amp, seed, n=40):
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
    """Item with an AWAY window: away = (t_leave, t_back) fades it out from t_leave and back in from t_back."""
    away = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.3)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.3) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.3)
        return k


# ------------------------------------------------------------------ the bed
FOLD_BOX = skia.Rect.MakeLTRB(*BOARD.FOLD_BOX)


def draw_cloth(c, res, r, k_dark=1.0):
    """The duvet over rect r: cotton tiled, folds multiplied (128 = x0.5), optional extra darkening."""
    tile_rect(c, tex(res, "cotton", 1024), r, BOARD.COTTON_W)
    mp = skia.Paint()
    mp.setBlendMode(skia.BlendMode.kMultiply)
    c.save(); c.clipRect(r)
    c.drawImageRect(load_img(res, "folds", res.prep / "folds.png", 800), FOLD_BOX, SAMPLING, mp)
    c.save(); c.clipRect(FOLD_BOX, skia.ClipOp.kDifference)
    c.drawRect(r, _mul((128, 128, 128)))
    c.restore()
    if k_dark < 1.0:
        c.drawRect(r, _mul(tuple(int(255 * k_dark) for _ in range(3))))
    c.restore()


def _mul(rgb):
    p = paint(rgb, 1.0)
    p.setBlendMode(skia.BlendMode.kMultiply)
    return p


class Bed(Item):
    """The board: the duvet, edge to edge."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        draw_cloth(c, res, v)


class Lights(Item):
    """Light on the cloth: the phone's cold glow (keys) and warm lamp pools (keys), additive."""
    z = -90

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools                    # [(x, y, r, rgb, amp, sy, keys)]

    def draw(self, c, res, t):
        for (x, y, r, rgb, amp, sy, keys) in self.pools:
            k = keyed(keys, t)
            if k > 0.01:
                add_glow(c, x, y, r, rgb, amp * k, sy)


# ------------------------------------------------------------------ light thrown on the cloth
class Lux(It):
    """Words of light on the duvet. (x, y) = anchor (align) and BASELINE. land = t: from t_in a dim placeholder ph
    (if given) until t, then the text with a flash and a press-in; reset = t: back to the placeholder from t.
    appear: 'rise' or 'type' (digit-free text only)."""
    z = 70

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=LIGHT, font="hero", align="center", track=0.01, land=None,
                 ph=None, reset=None, appear="rise", type_s=0.45, max_w=None, t_out=None, away=None, glow=0.35,
                 sound=True, gain=0.08, z=None, alpha=1.0):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.rgb, self.font = text, x, y, size, rgb, font
        self.align, self.track, self.land, self.ph, self.reset, self.appear = align, track, land, ph, reset, appear
        self.type_s, self.max_w, self.away, self.glow, self.gain, self.alpha = \
            type_s, max_w, away, glow, gain, alpha
        if appear == "type":
            assert not any(ch.isdigit() for ch in text), "figures land whole, never typed on"

    def sz(self):
        s = self.size
        if self.max_w:
            s = min(s, min(fit(x, self.max_w, self.font, self.track) for x in [self.text] + ([self.ph] if self.ph else [])))
        return s

    def wbox(self):
        s = self.sz()
        w = max(mw(x, s, self.font, self.track) for x in [self.text] + ([self.ph] if self.ph else []))
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        return x0, self.y - mcap(self.font, s) * 1.05, x0 + w, self.y + s * 0.25

    def bounds(self, res):
        x0, y0, x1, y1 = self.wbox()
        m = self.size * 0.8 + 150
        return skia.Rect.MakeLTRB(x0 - m, y0 - m, x1 + m, y1 + m)

    def cues(self):
        if self.land is not None and self.land > 0:
            return [("pop", self.land, self.gain + 0.04, {})]
        if self.t_in > 0:
            return [("click" if self.appear == "type" else "pop", self.t_in, self.gain, {})]
        return []

    def draw(self, c, res, t):
        a = self.fade(t) * self.alpha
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
        s = self.sz()
        cap = mcap(self.font, s)
        w_full = mw(text, s, self.font, self.track)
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
        rgb = mix(self.rgb, (90, 104, 130), 0.55) if is_ph else self.rgb
        aa = a * (0.7 if is_ph else 1.0)
        if self.glow > 0:
            g = paint(rgb, self.glow * aa, blur=s * 0.25)
            g.setBlendMode(skia.BlendMode.kScreen)
            dtext(c, res, text, x0, y, s, self.font, g, self.track)
        p = paint(rgb, aa)
        if is_ph:
            p.setBlendMode(skia.BlendMode.kScreen)
        dtext(c, res, text, x0, y, s, self.font, p, self.track)
        if flash > 0.01 and not is_ph:
            fp = paint((255, 255, 245), 0.7 * flash * a)
            fp.setBlendMode(skia.BlendMode.kScreen)
            dtext(c, res, text, x0, y, s, self.font, fp, self.track)
        c.restore()


class ScreenLux(Lux):
    """Lux sized to the FRAME: size = sfrac x frame height / zoom(t), baseline = y - off x frame height / zoom(t),
    so it reads the same while the camera pulls far back (zf = film.camera zoom)."""

    def __init__(self, text, x, y, sfrac, off, zf, **kw):
        super().__init__(text, x, y, 1000.0, **kw)
        self.sfrac, self.off, self.zf, self.y0 = sfrac, off, zf, y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(-60000, self.y0 - 60000, 60000, self.y0 + 2000)

    def draw(self, c, res, t):
        k = FH / max(1e-3, self.zf(t))
        self.size = self.sfrac * k
        self.y = self.y0 - self.off * k
        Lux.draw(self, c, res, t)


class Ring(It):
    """A ring of light drawn round a point (draws on), with an optional leader line to (lx, ly)."""
    z = 71

    def __init__(self, x, y, rx, ry, t_in, rgb=LAMBER, width=60.0, leader=None, t_out=None, away=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.rx, self.ry, self.rgb, self.width, self.leader, self.away = \
            x, y, rx, ry, rgb, width, leader, away

    def bounds(self, res):
        xs = [self.x - self.rx, self.x + self.rx] + ([self.leader[0]] if self.leader else [])
        ys = [self.y - self.ry, self.y + self.ry] + ([self.leader[1]] if self.leader else [])
        m = self.width * 4 + 200
        return skia.Rect.MakeLTRB(min(xs) - m, min(ys) - m, max(xs) + m, max(ys) + m)

    def cues(self):
        return [("marker", self.t_in, 0.06, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if t < self.t_in or a <= 0.01:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.4))
        p = skia.Path()
        p.addOval(skia.Rect.MakeLTRB(self.x - self.rx, self.y - self.ry, self.x + self.rx, self.y + self.ry))
        g = paint(self.rgb, 0.5 * a, stroke=self.width * 2.2, blur=self.width * 1.2)
        g.setBlendMode(skia.BlendMode.kScreen)
        c.drawPath(partial_path(p, u), g)
        s = paint(self.rgb, a, stroke=self.width)
        s.setBlendMode(skia.BlendMode.kScreen)
        c.drawPath(partial_path(p, u), s)
        if self.leader:
            uu = ease_out_cubic(ramp(t, self.t_in + 0.15, 0.35))
            lx, ly = self.leader
            ang = math.atan2(ly - self.y, lx - self.x)
            sx, sy = self.x + self.rx * math.cos(ang), self.y + self.ry * math.sin(ang)
            q = skia.Path(); q.moveTo(sx, sy); q.lineTo(lx, ly)
            c.drawPath(partial_path(q, uu), s)


# ------------------------------------------------------------------ the phone
PH_W, PH_H = 2100.0, 4400.0
PH_X0, PH_Y0 = -PH_W / 2, 0.0
SCR_IN = 70.0


class Phone(It):
    """The phone, face-up: graphite frame, the lock screen (a dark blue wallpaper glow), a lock glyph, the big
    figure where the clock would be, 'APR' under it, the OVERDRAFT FEE alert card, the torch and camera buttons.
    rows_hi = [t_fee, t_loan, t_days]: the alert's rows light up on their words; pulse = t: the big figure pulses;
    reset = t: all lighting back to the frame-0 state."""
    z = 50

    def __init__(self, rows_hi, pulse, reset):
        super().__init__(-5.0, None, None, True)
        self.rows_hi, self.pulse, self.reset = rows_hi, pulse, reset

    def bounds(self, res):
        return skia.Rect.MakeLTRB(PH_X0 - 700, PH_Y0 - 700, PH_X0 + PH_W + 700, PH_Y0 + PH_H + 700)

    @staticmethod
    def card_rect():
        return skia.Rect.MakeLTRB(-910.0, 1620.0, 910.0, 2790.0)

    def row_y(self, k):
        return 2270.0 + k * 205.0

    def draw(self, c, res, t):
        x0, y0, x1, y1 = PH_X0, PH_Y0, PH_X0 + PH_W, PH_Y0 + PH_H
        body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 330, 330)
        sh = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 + 60, y0 + 110, x1 + 60, y1 + 140), 330, 330)
        c.drawRRect(sh, paint((0, 0, 0), 0.7, blur=120))
        c.drawRRect(body, lin(x0, y0, x1, y1, [(70, 74, 84), (28, 30, 36), (54, 58, 66)]))
        c.drawRRect(body, paint((150, 158, 176), 0.55, stroke=14))
        scr = skia.Rect.MakeLTRB(x0 + SCR_IN, y0 + SCR_IN, x1 - SCR_IN, y1 - SCR_IN)
        srr = skia.RRect.MakeRectXY(scr, 270, 270)
        c.save(); c.clipRRect(srr, True)
        c.drawRect(scr, lin(0, y0, 0, y1, [(22, 36, 78), (12, 20, 46), (6, 10, 24)], [0.0, 0.45, 1.0]))
        add_glow(c, 300, 900, 1500, (70, 110, 220), 0.35, 0.9)
        add_glow(c, -500, 3600, 1200, (110, 60, 160), 0.18, 1.0)
        # the camera pill and the lock glyph
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-260, 120, 260, 250), 65, 65), paint((2, 2, 4), 1.0))
        lk = skia.Rect.MakeLTRB(-55, 400, 55, 490)
        c.drawRRect(skia.RRect.MakeRectXY(lk, 18, 18), paint((230, 236, 250), 0.9))
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(-38, 330, 38, 440), 180, 180)
        c.drawPath(arc, paint((230, 236, 250), 0.9, stroke=16))
        dtext(c, res, F.ILLU_TXT, 0, 620, min(92.0, fit(F.ILLU_TXT, PH_W - 2 * SCR_IN - 200, "ui", 0.05)), "ui",
              paint((170, 184, 214), 0.85), 0.05, "center")
        # the big figure
        s = min(470.0, fit(F.APR_TXT, PH_W - 2 * SCR_IN - 240, "uil", 0.0))
        k = bump(t, self.pulse, 0.05, 0.6) if (self.pulse and (self.reset is None or t < self.reset)) else 0.0
        sc = 1.0 + 0.06 * k
        c.save(); c.translate(0, 1180 - mcap("uil", s) / 2); c.scale(sc, sc); c.translate(0, -(1180 - mcap("uil", s) / 2))
        g = paint((200, 220, 255), 0.35 + 0.4 * k, blur=s * 0.12)
        g.setBlendMode(skia.BlendMode.kScreen)
        dtext(c, res, F.APR_TXT, 0, 1180, s, "uil", g, 0.0, "center")
        dtext(c, res, F.APR_TXT, 0, 1180, s, "uil", paint((246, 248, 255), 1.0), 0.0, "center")
        c.restore()
        dtext(c, res, F.LOCK_SUB, 0, 1440, 190, "ui", paint((220, 228, 246), 0.95), 0.12, "center")
        # the alert card
        cr = self.card_rect()
        crr = skia.RRect.MakeRectXY(cr, 110, 110)
        c.drawRRect(crr, paint((0, 0, 0), 0.35, blur=40))
        c.drawRRect(crr, paint((58, 66, 92), 0.92))
        c.drawRRect(crr, paint((120, 132, 170), 0.35, stroke=6))
        ic = skia.Rect.MakeLTRB(cr.left() + 80, cr.top() + 80, cr.left() + 230, cr.top() + 230)
        c.drawRRect(skia.RRect.MakeRectXY(ic, 38, 38), lin(0, ic.top(), 0, ic.bottom(), [(240, 84, 70), (190, 44, 40)]))
        dtext(c, res, "$", ic.centerX(), ic.bottom() - 34, 120, "uib", paint((255, 255, 255), 1.0), 0.0, "center")
        dtext(c, res, "YOUR BANK", ic.right() + 50, ic.top() + 100, 110, "ui", paint((178, 188, 214), 1.0), 0.05)
        dtext(c, res, "now", cr.right() - 80, ic.top() + 100, 105, "uir", paint((178, 188, 214), 1.0), 0.0, "right")
        dtext(c, res, F.ALERT_HEAD, cr.left() + 80, cr.top() + 390, 170, "uib", paint((255, 255, 255), 1.0), 0.03)
        rgbs = [(255, 210, 120), (255, 120, 104), (170, 210, 255)]
        order = [1, 0, 2]                      # rows: PURCHASE, FEE, REPAID; times given as fee, loan, days
        for k_, (lab, val) in enumerate(F.ALERT_ROWS):
            y = self.row_y(k_)
            th = self.rows_hi[order[k_]] if self.rows_hi else None
            hi = 0.0
            if th is not None and t >= th and (self.reset is None or t < self.reset):
                hi = ramp(t, th, 0.15)
            if hi > 0.01:
                band = skia.Rect.MakeLTRB(cr.left() + 40, y - 160, cr.right() - 40, y + 50)
                c.drawRRect(skia.RRect.MakeRectXY(band, 40, 40), paint(rgbs[k_], 0.22 * hi))
            vr = mix((236, 240, 250), rgbs[k_], hi)
            dtext(c, res, lab, cr.left() + 80, y, 135, "uir", paint((186, 196, 220), 1.0), 0.04)
            dtext(c, res, val, cr.right() - 80, y, 170, "ui", paint(vr, 1.0), 0.0, "right")
        # the torch and camera buttons, the home bar
        for bx in (-660.0, 660.0):
            c.drawCircle(bx, 3900, 150, paint((40, 48, 70), 0.75))
            c.drawCircle(bx, 3900, 150, paint((120, 130, 160), 0.3, stroke=5))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-360, 4200, 360, 4232), 16, 16),
                    paint((230, 236, 250), 0.8))
        c.restore()
        # glass sheen
        sp = lin(x0, y0, x1, y0 + 1600, [(255, 255, 255, 26), (255, 255, 255, 0)])
        c.drawRRect(srr, sp)


# ------------------------------------------------------------------ the fee tower
class Tower(It):
    """The TRUE-SCALE fee tower above the phone: the $24 purchase slip (amber) and then a $34 fee slip (red) for
    every three days of a year, heights at facts.SLIP_PX_PER_USD; slips stack on from t0 to t1 (each drops in
    place), the purchase slip at t_loan. away hides the whole tower (off camera) before the loop."""
    z = 45
    W = 1500.0
    BASE = -60.0

    def __init__(self, t_loan, t0, t1, away=None):
        super().__init__(t_loan - 0.05, None, None, True)
        self.t_loan, self.t0, self.t1, self.away = t_loan, t0, t1, away
        k = F.SLIP_PX_PER_USD
        self.slips = [(self.BASE - F.LOAN * k, self.BASE, "loan", t_loan)]          # (top, bottom, kind, t)
        y = self.BASE - F.LOAN * k
        n = F.N_FULL + 1
        for i in range(n):
            h = F.FEE * k * (1.0 if i < F.N_FULL else F.LAST_FRAC)
            ti = t0 + (t1 - t0) * (i / (n - 1)) ** 1.15
            self.slips.append((y - h, y, "fee", ti))
            y -= h
        self.top = y
        assert abs((self.BASE - F.LOAN * k - self.top) - F.TOWER_PX) < 1e-6

    def top_at(self, t):
        """y of the tower's top edge at time t (the camera rides it)."""
        y = self.BASE
        for (a, b, kind, ti) in self.slips:
            if t >= ti:
                y = a
        return y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(-self.W / 2 - 800, self.top - 800, self.W / 2 + 800, 300)

    def cues(self):
        return [("pop", self.t_loan, 0.06, {}), ("ticks", self.t0, 0.08, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_loan - 0.05:
            return
        v = res.view
        x0, x1 = -self.W / 2, self.W / 2
        # the soft light the column throws on the cloth
        top = self.top_at(t)
        if top < self.BASE - 10:
            gl = paint((255, 90, 70), 0.10 * a, blur=500)
            gl.setBlendMode(skia.BlendMode.kScreen)
            c.drawRect(skia.Rect.MakeLTRB(x0 - 200, top, x1 + 200, self.BASE), gl)
            c.drawRect(skia.Rect.MakeLTRB(x0 + 60, top + 60, x1 + 60, self.BASE + 60), paint((0, 0, 0), 0.45 * a, blur=60))
        fsz = 74.0
        for i, (ya, yb, kind, ti) in enumerate(self.slips):
            if t < ti or yb < v.top() - 400 or ya > v.bottom() + 400:
                continue
            u = ease_out_cubic(ramp(t, ti, 0.10))
            dy = (1 - u) * -180.0
            al = a * min(1.0, ramp(t, ti, 0.06))
            r = skia.Rect.MakeLTRB(x0, ya + dy + 3, x1, yb + dy - 3)
            if kind == "loan":
                c.drawRect(r, paint(LOAN_SLIP, al))
                if r.height() > 40:
                    dtext(c, res, "PURCHASE " + F.LOAN_C_TXT, 0, (r.top() + r.bottom()) / 2 + 26, 70, "mono",
                          paint((70, 44, 8), al), 0.04, "center")
            else:
                rgb = FEE_A if i % 2 else FEE_B
                c.drawRect(r, paint(rgb, al))
                c.drawRect(skia.Rect.MakeLTRB(x0, r.top(), x0 + 70, r.bottom()), paint((255, 200, 190), 0.55 * al))
                if r.height() > 110:
                    dtext(c, res, "OVERDRAFT FEE  " + F.FEE_C_TXT, 0, (r.top() + r.bottom()) / 2 + fsz * 0.36, fsz,
                          "mono", paint((255, 226, 220), 0.9 * al), 0.03, "center")


class Rider(It):
    """A red tag of light riding beside the newest slip while the tower grows ('+$34')."""
    z = 72

    def __init__(self, tower, text, size, t0, t1, away=None):
        super().__init__(t0, None, None, False)
        self.tower, self.text, self.size, self.t1, self.away = tower, text, size, t1, away

    def bounds(self, res):
        return skia.Rect.MakeLTRB(0, self.tower.top - 2000, 6000, 400)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.15) * (1 - ramp(t, self.t1, 0.25))
        if a <= 0.01:
            return
        y = self.tower.top_at(t) + F.FEE * F.SLIP_PX_PER_USD * 0.5 + mcap("hero", self.size) / 2
        x = Tower.W / 2 + 180
        g = paint(LRED, 0.45 * a, blur=self.size * 0.25)
        g.setBlendMode(skia.BlendMode.kScreen)
        dtext(c, res, self.text, x, y, self.size, "hero", g)
        p = paint(LRED, a)
        p.setBlendMode(skia.BlendMode.kScreen)
        dtext(c, res, self.text, x, y, self.size, "hero", p)


# ------------------------------------------------------------------ printouts
def parse_quote(q):
    """'... [[a b]] c' -> [(word, span or None)], spans numbered in order."""
    out, span = [], -1
    for i, part in enumerate(re.split(r"\[\[|\]\]", q)):
        hl = i % 2 == 1
        if hl:
            span += 1
        for w in part.split():
            out.append((w, span if hl else None))
    return out


class Doc(It):
    """A printout lying on the duvet (a RECREATION: real words only). Layout in page coordinates (x right from the
    left edge, y down from the top), then the page is placed with its top-left corner at (px, py) and turned by rot
    degrees about its centre. blocks: ('kick', text) | ('date', text) | ('head', [lines]) | ('rule',) |
    ('rows', n) | ('quote', text) | ('note', text). Highlights: hl = [t0, t1, ...] one per [[span]], in order."""
    z = 55

    def __init__(self, px, py, w, rot, blocks, hl, qfont="uir", qsize=210.0, hfont="uib", hsize=230.0, t_in=-5.0,
                 lamp=None):
        super().__init__(t_in, None, None, True)
        self.px, self.py, self.w, self.rot, self.hl = px, py, w, rot, hl
        self.qfont, self.qsize, self.hfont, self.hsize = qfont, qsize, hfont, hsize
        self.m = 0.075 * w
        self.ops = []                 # drawing ops in page coords
        self.spans = {}               # span -> [(x0, y0, x1, y1)] word boxes merged per line
        self.layout(blocks)
        self.cx, self.cy = px + w / 2, py + self.h / 2
        assert len(self.hl) == len(self.spans), (len(self.hl), len(self.spans))

    def layout(self, blocks):
        m, w = self.m, self.w
        y = m * 0.9
        span_base = 0
        self.marks = []
        for b in blocks:
            kind = b[0]
            y_start = y
            if kind == "kick":
                y += 110
                self.ops.append(("text", b[1], m, y, min(104.0, fit(b[1], w - 2 * m, "ui", 0.06)), "ui", PAPER_MUTE,
                                 0.06))
                y += 70
            elif kind == "date":
                s = 140.0
                tw_ = mw(b[1], s, "ui", 0.06)
                y += 40
                self.ops.append(("pill", m, y, m + tw_ + 130, y + 230))
                self.ops.append(("text", b[1], m + 65, y + 115 + mcap("ui", s) / 2, s, "ui", (255, 255, 255), 0.06))
                y += 230 + 60
            elif kind == "head":
                for ln in b[1]:
                    y += self.hsize * 1.12
                    s = min(self.hsize, fit(ln, w - 2 * m, self.hfont))
                    self.ops.append(("text", ln, m, y, s, self.hfont, PAPER_INK, 0.0))
                y += 90
            elif kind == "rule":
                self.ops.append(("rule", m, y, w - m))
                y += 120
            elif kind == "rows":
                for k in range(b[1]):
                    frac = 0.62 + 0.36 * hsh(int(y) + k, 3) if k == b[1] - 1 else 0.94 + 0.06 * hsh(int(y) + k, 5)
                    self.ops.append(("row", m, y + 30, m + (w - 2 * m) * frac, y + 90))
                    y += 150
                y += 40
            elif kind == "quote":
                words = parse_quote(b[1])
                s, f = self.qsize, self.qfont
                sp = mw(" ", s, f)
                lh = s * 1.30
                lines, cur, cw = [], [], 0.0
                for (wd, k) in words:
                    ww = mw(wd, s, f)
                    need = ww if not cur else cw + sp + ww
                    if cur and need > w - 2 * m:
                        lines.append(cur); cur, need = [], ww
                    cur.append((wd, k, 0.0, ww))
                    cw = need
                lines.append(cur)
                y += 20
                for ln in lines:
                    y += lh
                    x = m
                    pos = []
                    for j, (wd, k, _, ww) in enumerate(ln):
                        pos.append((wd, k, x, ww))
                        x += ww + sp
                    for (wd, k, xx, ww) in pos:
                        self.ops.append(("qword", wd, xx, y, s, f, k))
                    # merge highlight boxes per span on this line
                    cur_k, bx = None, None
                    for (wd, k, xx, ww) in pos + [("", None, 0, 0)]:
                        if k is not None and k == cur_k:
                            bx[2] = xx + ww
                        else:
                            if cur_k is not None:
                                self.spans.setdefault(span_base + cur_k, []).append(tuple(bx))
                            cur_k = k
                            bx = [xx - s * 0.12, y - mcap(f, s) - s * 0.2, xx + ww + s * 0.12, y + s * 0.22] \
                                if k is not None else None
                n_sp = 1 + max([k for _, k in words if k is not None], default=-1)
                span_base += n_sp
                y += 70
            elif kind == "note":
                y += 60
                self.ops.append(("text", b[1], m, y + 90, min(84.0, fit(b[1], w - 2 * m, "ui", 0.05)), "ui", PAPER_MUTE,
                                 0.05))
                y += 160
            self.marks.append((y_start, y))
        self.h = y + m * 0.6

    # page -> world
    def pt(self, x, y):
        a = math.radians(self.rot)
        dx, dy = self.px + x - self.cx, self.py + y - self.cy
        return self.cx + dx * math.cos(a) - dy * math.sin(a), self.cy + dx * math.sin(a) + dy * math.cos(a)

    def box(self, x0, y0, x1, y1, pad=0.0):
        """World axis-aligned box around a page rect."""
        ps = [self.pt(x, y) for x in (x0 - pad, x1 + pad) for y in (y0 - pad, y1 + pad)]
        xs, ys = [p[0] for p in ps], [p[1] for p in ps]
        return min(xs), min(ys), max(xs), max(ys)

    def span_box(self, k, pad=0.0):
        bs = self.spans[k]
        return self.box(min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs), pad)

    def page_box(self, y0=0.0, y1=None, pad=0.0):
        return self.box(0.0, y0, self.w, self.h if y1 is None else y1, pad)

    def bounds(self, res):
        x0, y0, x1, y1 = self.page_box(pad=600)
        return skia.Rect.MakeLTRB(x0, y0, x1, y1)

    def cues(self):
        return [("marker", th, 0.07, {}) for th in self.hl]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        c.save()
        c.translate(self.cx, self.cy); c.rotate(self.rot); c.translate(-self.cx, -self.cy)
        c.translate(self.px, self.py)
        page = skia.Rect.MakeLTRB(0, 0, self.w, self.h)
        c.drawRect(page.makeOffset(50, 80), paint((0, 0, 0), 0.6 * a, blur=90))
        c.save(); c.clipRect(page)
        tile_rect(c, tex(res, "paper", 1024), page, BOARD.PAPER_W, ox=0, oy=0)
        c.drawRect(page, lin(0, 0, self.w, self.h, [(255, 255, 255, 0), (0, 0, 0, 22)]))
        c.restore()
        # highlights (under the words, multiplied)
        for k, bs in self.spans.items():
            th = self.hl[k]
            if t < th:
                continue
            tot = sum(b[2] - b[0] for b in bs)
            done = ramp(t, th, 0.28) * tot
            for b in bs:
                wb = b[2] - b[0]
                if done <= 0:
                    break
                u = min(1.0, done / wb)
                done -= wb
                hp = paint(HILITE, 0.92 * a)
                hp.setBlendMode(skia.BlendMode.kMultiply)
                r = skia.Rect.MakeLTRB(b[0], b[1], b[0] + wb * u, b[3])
                c.drawRRect(skia.RRect.MakeRectXY(r, 24, 24), hp)
        for op in self.ops:
            kind = op[0]
            if kind == "text":
                _, text, x, y, s, f, rgb, track = op
                dtext(c, res, text, x, y, s, f, paint(rgb, a), track)
            elif kind == "qword":
                _, wd, x, y, s, f, k = op
                dtext(c, res, wd, x, y, s, f, paint(PAPER_INK, a))
            elif kind == "row":
                _, x0, y0, x1, y1 = op
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 24, 24), paint(ROW, a))
            elif kind == "rule":
                _, x0, y, x1 = op
                c.drawRect(skia.Rect.MakeLTRB(x0, y, x1, y + 10), paint(PAPER_INK, 0.8 * a))
            elif kind == "pill":
                _, x0, y0, x1, y1 = op
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 40, 40), paint((30, 34, 48), a))
        c.restore()


class Sticky(It):
    """A yellow sticky note (the lesson): rows with hand-drawn boxes, ticked on cue; a footnote."""
    z = 62

    def __init__(self, cx, cy, w, h, rot, rows, ticks, foot, t_in):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.w, self.h, self.rot, self.rows, self.ticks, self.foot = cx, cy, w, h, rot, rows, ticks, foot

    def bounds(self, res):
        r = max(self.w, self.h)
        return skia.Rect.MakeLTRB(self.cx - r, self.cy - r, self.cx + r, self.cy + r)

    def row_y(self, k):
        return self.cy - self.h / 2 + 400 + k * 340

    def cues(self):
        return [("slide", self.t_in, 0.08, {})] + [("pencil", tk, 0.07, {"dur": 0.35}) for tk in self.ticks]

    def draw(self, c, res, t):
        a = self.fade(t)
        if t < self.t_in or a <= 0.01:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.35))
        a *= ramp(t, self.t_in, 0.12)
        c.save()
        c.translate(self.cx, self.cy); c.rotate(self.rot + (1 - u) * 8); c.translate(-self.cx, -self.cy)
        c.translate((1 - u) * 600, (1 - u) * 300)
        x0, y0 = self.cx - self.w / 2, self.cy - self.h / 2
        r = skia.Rect.MakeLTRB(x0, y0, x0 + self.w, y0 + self.h)
        c.drawRect(r.makeOffset(30, 60), paint((0, 0, 0), 0.55 * a, blur=60))
        c.drawRect(r, lin(0, y0, 0, y0 + self.h, [(255, 232, 120), NOTE, (238, 204, 76)]))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + self.w, y0 + 120), paint((230, 196, 60), 0.5 * a))
        for k, txt in enumerate(self.rows):
            y = self.row_y(k)
            bx = x0 + 120
            p = skia.Path()
            p.addRect(skia.Rect.MakeLTRB(bx, y - 160, bx + 160, y))
            c.drawPath(p, paint(PEN, 0.85 * a, stroke=11))
            s = min(240.0, fit(txt, self.w - 440, "pen"))
            dtext(c, res, txt, bx + 240, y - 10, s, "pen", paint(PEN, a))
            tk = self.ticks[k]
            if t >= tk:
                uu = ramp(t, tk, 0.22)
                q = skia.Path()
                q.moveTo(bx + 25, y - 85); q.lineTo(bx + 75, y - 20); q.lineTo(bx + 200, y - 230)
                c.drawPath(partial_path(q, uu), paint((196, 30, 40), a, stroke=26))
        s = min(118.0, min(fit(ln, self.w - 220, "ui", 0.02) for ln in self.foot))
        for j, ln in enumerate(self.foot):
            dtext(c, res, ln, x0 + 110, y0 + self.h - 250 + j * 150, s, "ui", paint((104, 80, 16), a), 0.02)
        c.restore()


# ------------------------------------------------------------------ frame furniture
class Band(Item):
    """Bottom: from y down, the plain duvet, darkened (captions and fixed lines). Top: a dark fade (player icons)."""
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
            draw_cloth(c, res, res.view)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 130), (0, 0, 0, 170), (0, 0, 0, 200)], [0.0, 0.3, 1.0]))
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

    def __init__(self, lines, frac_y=0.684, size_frac=0.0158, gap=0.024):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.78 * W, "ui", 0.0) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "ui", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.0, "center")
            dtext(c, res, s, x, y, fs, "ui", paint((232, 236, 244), 0.92), 0.0, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global LOOP
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    LOOP = math.floor(dur * 30) / 30
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(0.99, 1.0, 1.03), grain=0.018, glow=0.26, vignette=0.62, curve=0.14,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.16, zmax=1.6, radius=None, va="center"):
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

    hold0 = math.ceil((dur - 0.6) * 30) / 30

    # ------------------------------------------------------------ word times
    t1_34, t1_24, t1_three = W(1, "thirty-four"), W(1, "twenty-four"), W(1, "three")
    t2_priced, t2_loan, t2_17, t2_apr = W(2, "Priced"), W(2, "loan"), W(2, "seventeen"), W(2, "APR")
    t3_cfpb, t3_math, t3_year = W(3, "CFPB"), W(3, "math"), W(3, "twenty")
    t4_debit, t4_24, t4_less = W(4, "debit"), W(4, "twenty-four"), W(4, "less")
    t5_repaid, t5_three = W(5, "repaid"), W(5, "three")
    t6_median, t6_34 = W(6, "median"), W(6, "thirty-four")
    t7_fee, t7_every, t7_year, t7_four, t7_borrow, t7_24 = (W(7, "fee"), W(7, "every"), W(7, "year"), W(7, "four"),
                                                             W(7, "borrow"), W(7, "twenty-four"))
    t8_year, t8_big, t8_math, t8_16 = W(8, "twenty"), W(8, "big-bank"), W(8, "math"), W(8, "sixteen")
    t9_fix, t9_miss = W(9, "fix"), W(9, "miss")
    t10_charge, t10_atm, t10_opt = W(10, "charge"), W(10, "ATM"), W(10, "opt in")
    t11_check, t11_need, t11_out = W(11, "check"), W(11, "need"), W(11, "Opt out")
    t12_buffer, t12_24, t12_never = W(12, "buffer"), W(12, "twenty-four"), W(12, "never")
    t_reset = L(10)                                              # the phone view back to its frame-0 state

    # ============================================================ the world
    bed = Bed()
    film.items[film.items.index(film.board)] = bed
    film.board = bed

    # ============================================================ PHONE: the hook (lines 1-2, the loop)
    add(Phone([t1_34 - 0.03, t1_24 - 0.03, t1_three - 0.03], t2_17 - 0.03, t_reset))
    q_away = (t2_priced - 0.12, t_reset)
    QS = 400.0
    add(Lux(F.Q_TXT[0], 0.0, -790.0, QS, max_w=3300, away=q_away))
    add(Lux(F.Q_TXT[1], 0.0, -300.0, QS, rgb=LRED, max_w=3300, away=q_away, glow=0.45))
    bA = (-1750.0, -1330.0, 1750.0, 2800.0)
    # line 2: the arithmetic, thrown on the cloth right of the phone
    math_away = (L(3) + 0.3, None)
    add(Lux(F.MATH_TXT[0], 0.0, -930.0, 300.0, t_in=t2_priced - 0.02, max_w=3300, away=math_away, font="uib"))
    add(Lux(F.MATH_TXT[1], 0.0, -330.0, 470.0, rgb=LRED, land=t2_17 - 0.03, ph="\u2248 " + F.APR_PH + " APR",
            t_in=t2_loan - 0.05, max_w=3400, away=math_away, glow=0.5, gain=0.1, font="uib"))
    add(Lux(F.MATH_NOTE, 0.0, -110.0, 125.0, t_in=t2_apr, rgb=LMUTE, font="ui", track=0.03, max_w=3300,
            away=math_away, glow=0.0, sound=False))

    # ============================================================ TOWER: a year of fees (line 7)
    t_s0, t_s1 = t7_every - 0.05, t7_year + 0.3
    tw_away = (L(8) + 0.45, None)                                # gone (off camera) long before the loop
    tower = add(Tower(t7_fee + 0.05, t_s0, t_s1, away=tw_away))
    ytop = tower.top
    zf = lambda t: film.camera(t)[2]                             # noqa: E731
    add(ScreenLux(F.YEAR_TXT, 0.0, ytop, 0.075, 0.074, zf, rgb=LRED, land=t7_four - 0.03, ph=F.YEAR_PH,
                  t_in=t7_year, away=tw_away, glow=0.5, gain=0.12))
    add(ScreenLux(F.TOWER_SUM, 0.0, ytop, 0.03, 0.040, zf, t_in=t7_four + 0.15, away=tw_away, sound=False))
    add(ScreenLux(F.TOWER_X, 0.0, ytop, 0.022, 0.012, zf, t_in=t7_borrow + 0.15, away=tw_away, sound=False, font="heros",
                  rgb=LAMBER, glow=0.3))
    add(Rider(tower, F.RIDE_TXT, 700.0, t_s0, t_s1 + 0.25, away=tw_away))
    th0 = t7_borrow - 0.1
    add(Lux(F.TOWER_HEAD[0], -1000.0, -10600.0, 1400.0, t_in=th0, align="right", max_w=7300, away=tw_away))
    add(Lux(F.TOWER_HEAD[1], -1000.0, -8950.0, 1400.0, t_in=th0 + 0.1, align="right", rgb=LRED, max_w=7300,
            away=tw_away, sound=False, glow=0.45))
    add(Lux(F.TOWER_SUB, -1000.0, -7700.0, 900.0, t_in=th0 + 0.2, align="right", rgb=LMUTE, font="heros",
            max_w=7300, away=tw_away, sound=False, glow=0.1))
    add(Lux(F.TOWER_SCALE, -1000.0, -6600.0, 900.0, t_in=th0 + 0.3, align="right", rgb=LMUTE, font="heros",
            max_w=7300, away=tw_away, sound=False, glow=0.1))
    yl = Tower.BASE - F.LOAN_PX / 2
    add(Ring(0.0, yl, 1050.0, 420.0, t7_borrow + 0.1, rgb=LAMBER, width=80.0, leader=(2300.0, yl - 2150.0),
             away=tw_away))
    add(Lux(F.TOWER_LOAN, 2400.0, yl - 2300.0, 1400.0, t_in=t7_24 - 0.05, align="left", rgb=LAMBER, max_w=6500,
            away=tw_away, glow=0.5))

    # ============================================================ DOC14: the CFPB press release (lines 3-6)
    d14 = add(Doc(-7350.0, 2800.0, 3200.0, -1.4, [
        ("kick", F.DOC14_KICK), ("date", F.DOC14_DATE), ("rule",),
        ("quote", F.DOC14_QUOTES[0]), ("rows", 1), ("quote", F.DOC14_QUOTES[1]), ("note", F.DOC14_NOTE)],
        [t4_24 - 0.05, t5_repaid - 0.05, t6_median - 0.05, t6_34 - 0.05], qsize=215.0))

    # ============================================================ DOC24: the CFPB fact sheet (line 8)
    d24 = add(Doc(4150.0, 2700.0, 3200.0, 1.2, [
        ("kick", F.DOC24_KICK), ("date", F.DOC24_DATE), ("rule",),
        ("quote", F.DOC24_QUOTES[0]), ("note", F.DOC24_NOTE)],
        [t8_big - 0.05, t8_math - 0.05, t8_16 - 0.05], qsize=205.0))

    # ============================================================ REG: Regulation E (lines 9-11) and the note (11-12)
    reg = add(Doc(-1600.0, 8200.0, 3200.0, -0.9, [
        ("kick", F.REG_KICK), ("date", F.REG_DATE), ("rule",),
        ("quote", F.REG_QUOTES[0]), ("rows", 9), ("quote", F.REG_QUOTES[1]), ("note", F.REG_NOTE)],
        [t10_charge - 0.05, t10_atm - 0.05, t10_opt - 0.05, t11_out - 0.05], qfont="serif", qsize=200.0))
    rx0, ry0, rx1, ry1 = reg.page_box()
    note = add(Sticky(0.0 + 250.0, ry1 + 800.0, 2900.0, 1650.0, 1.8, F.NOTE_ROWS,
                      [t11_check - 0.05, t11_out + 0.1, t12_buffer - 0.05], F.NOT_COVERED, L(11) - 0.25))

    # ============================================================ lights
    def win(a, b, lo=0.35):
        return [(-5.0, lo), (a - 0.4, lo), (a, 1.0), (b, 1.0), (b + 0.5, lo)]
    add(Lights([
        (0.0, 1900.0, 4300.0, COOL, 0.55, 1.0, [(-5.0, 1.0)]),
        (d14.cx, d14.cy, 4300.0, WARM, 0.30, 1.1, win(L(3), E(6) + 0.2)),
        (d24.cx, d24.cy, 4300.0, WARM, 0.30, 1.1, win(L(8), E(8) + 0.2)),
        (reg.cx, reg.cy + 900, 5000.0, WARM, 0.30, 1.25, win(L(9), E(12))),
    ]))

    # ============================================================ camera
    z0 = frame(0.0, *bA, rot=-0.1)
    frame(t1_34 + 0.2, *bA, rot=-0.08, k=1.012, light=(0, 1900))
    frame(E(1) + 0.05, *bA, rot=-0.06, k=1.025, light=(0, 2100))
    frame(L(2) + 0.3, *bA, rot=-0.04, k=1.03, light=(0, -300))
    frame(t2_17 + 0.25, *bA, rot=-0.02, k=1.045, light=(0, 300))
    frame(E(2) + 0.1, *bA, rot=0.0, k=1.05, light=(0, 500))

    def ctr(b):
        return ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)

    def whole(dc, padx=110.0, pady=140.0):
        x0_, y0_, x1_, y1_ = dc.page_box()
        return (x0_ - padx, y0_ - pady, x1_ + padx, y1_ + pady)
    # DOC14: the whole page, a slow push as the highlights land
    b14 = whole(d14)
    frame(L(3) + 0.4, *b14, rot=-0.06)
    frame(E(3), *b14, rot=-0.05, k=1.006)
    frame(t4_24 + 0.2, *b14, rot=-0.03, k=1.012, light=ctr(d14.span_box(0)))
    frame(t5_three + 0.1, *b14, rot=-0.01, k=1.018, light=ctr(d14.span_box(1)))
    frame(t6_34 + 0.25, *b14, rot=0.01, k=1.024, light=ctr(d14.span_box(3)))
    frame(E(6) + 0.05, *b14, rot=0.02, k=1.026, light=ctr(d14.span_box(3)))
    # TOWER
    bBase = (-1900.0, -1300.0, 1900.0, 2300.0)
    frame(L(7) + 0.3, *bBase, rot=0.05, light=(0, -400))
    frame(t_s0 + 0.12, *bBase, rot=0.045, k=1.01, light=(0, -800))
    for f_ in (0.4, 0.65, 0.85, 1.0):
        tk = t_s0 + 0.1 + f_ * (t_s1 - t_s0)
        ty = tower.top_at(tk)
        frame(tk, -3000.0, ty - 3400.0, 3000.0, ty + 3300.0, rot=0.03, light=(0, ty), strength=0.1)
    bTop = (-3300.0, ytop - 2700.0, 3300.0, ytop + 2600.0)
    frame(t7_four + 0.2, *bTop, rot=0.02, light=(0, ytop - 900), strength=0.1)
    bAll = (-7600.0, ytop - 5200.0, 7600.0, 1000.0)
    frame(t7_borrow + 0.1, *bAll, rot=0.0, strength=0.05, light=(0, -6000))
    frame(E(7) + 0.2, *bAll, rot=-0.01, k=1.008, strength=0.05, light=(0, -6000))
    # DOC24
    b24 = whole(d24)
    frame(L(8) + 0.45, *b24, rot=0.06)
    frame(t8_big + 0.1, *b24, rot=0.05, k=1.006, light=ctr(d24.span_box(0)))
    frame(t8_16 + 0.25, *b24, rot=0.04, k=1.014, light=ctr(d24.span_box(2)))
    frame(E(8) + 0.15, *b24, rot=0.035, k=1.018, light=ctr(d24.span_box(2)))
    # REG
    r_rows = reg.marks[4]                                        # the grey rows between (b)(1) and (f)
    breg = reg.box(0.0, -140.0, reg.w, (r_rows[0] + r_rows[1]) / 2, pad=0.0)
    breg = (breg[0] - 110, breg[1], breg[2] + 110, breg[3])
    frame(L(9) + 0.35, *breg, rot=-0.06, va="top")
    frame(t10_charge, *breg, rot=-0.05, k=1.006, light=ctr(reg.span_box(0)), va="top")
    frame(t10_opt + 0.2, *breg, rot=-0.04, k=1.012, light=ctr(reg.span_box(2)), va="top")
    frame(E(10) + 0.05, *breg, rot=-0.035, k=1.014, light=ctr(reg.span_box(2)), va="top")
    # the (f) line and the note
    rf = reg.span_box(3)
    nb = note.cx - note.w / 2, note.cy - note.h / 2, note.cx + note.w / 2, note.cy + note.h / 2
    m0, m1 = reg.marks[-2]                                        # the (f) paragraph
    yq = reg.box(0.0, m0, reg.w, m1)[1] - 40
    bq11 = (rx0 - 100, yq, rx1 + 100, nb[3] + 150)
    frame(L(11) + 0.25, *bq11, rot=0.05, light=(note.cx, note.cy - 500), va="top")
    frame(t11_out + 0.2, *bq11, rot=0.04, k=1.01, light=(note.cx, note.cy - 500), va="top")
    frame(t12_buffer + 0.15, *bq11, rot=0.03, k=1.016, light=(note.cx, note.cy), va="top")
    frame(t12_never - 0.1, *bq11, rot=0.02, k=1.02, light=(note.cx, note.cy), va="top")
    t_A = hold0 - 0.06
    frame(t_A, *bA, rot=-0.1)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t12_buffer + 0.6 < t_A < hold[0] - 0.05, ("no room for the loop", t12_buffer, t_A, hold[0])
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
    film.cue("impact", t2_17 - 0.02, 0.08)
    film.cue("impact", t4_24 - 0.02, 0.05)
    film.cue("impact", t6_34 - 0.02, 0.06)
    film.cue("riser", t_s0 - 0.1, 0.06, dur=max(0.5, t_s1 - t_s0 + 0.1))
    film.cue("impact", t7_four - 0.02, 0.1)
    film.cue("impact", t8_16 - 0.02, 0.07)
    film.cue("impact", t10_opt - 0.02, 0.05)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.4, 0.55 * x["gain"]), 2)
        for s in starts:
            if t_w + 0.15 <= s <= t_w + 0.65:
                t_w, g_w = max(0.0, s - 0.68), min(g_w, 0.2)
            elif t_w - 0.4 <= s < t_w + 0.15:
                g_w = min(g_w, 0.14)
        for e in ends:
            if e - 0.4 <= t_w < e:
                t_w, g_w = e + 0.02, min(g_w, 0.25)
        if any(-0.2 <= s - t_w <= 0.9 for s in starts):
            g_w = min(g_w, 0.12)
        if any(s - 0.1 <= t_w <= e for s, e in zip(starts, ends)):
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
                      l6=t6_34 + 0.35, l7a=t7_year, l7b=t7_four + 0.4, l7=E(7) + 0.1, l8=E(8) + 0.1, l9=E(9),
                      l10=t10_opt + 0.35, l11=E(11) + 0.05, l12=t12_never, end=dur - 0.2)
    film._timing_report = T.report()
    return film
