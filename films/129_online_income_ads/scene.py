"""129 MAKE $10K A MONTH ONLINE? WHAT FTC DATA SHOWS.  Vertical Short (1080x1920) on this film's own world, THE
BILLBOARD (make_board.py textures): a roadside billboard at night on a tall timber tower, above a dark valley.

  THE IDEA    the promise is IN FRONT and LIT: a glossy, invented ad (MAKE $10K A MONTH online!, the beach photo,
              a gold cut-out "winner"), tagged AN AD'S PROMISE · AN ILLUSTRATION, NOT A STATISTIC. The truth is
              PLAIN PAPER pasted on plywood under it and down its tower (the FTC staff's figures). On "survivorship
              bias" the ad's paper strips peel off and, through the bare frame, the moon lights a valley full of tiny
              figures: everyone who tried (an illustration, not a count); only the gold cut-out stays in the light.
              At the end the ad is pasted back over everything: the frame-0 picture, so the Short loops.
  THE TYPE    Anton (the ad), Libre Franklin (figures and headings on the notices), Archivo Narrow (labels, notes),
              Yellowtail (the ad's script). Gold = the promise, paper white / ink = the data, red = $0, the losses
              and what most made, moon blue-white = the crowd. Every figure from facts.py; a placeholder until the
              word is spoken, then the figure lands whole.
  Layout (x = 0 is the tower's centre line, y down):
  A   the face (FX0..FX1, FY0..FY1) with the cut-out, the catwalk and three floodlights; P (the notice board) hangs
      under the catwalk: P0 <$84 A MONTH (frame 0), then sheets pasted on top: P1 why (6), P2 SURVIVORSHIP BIAS (7),
      P3 what the statements emphasise (8), P4 $750.6M (9), P5 the median row (11); they peel off on "rule" (12).
      Behind the face: the night sky and, below the horizon Y_H, the valley crowd (seen once the strips are gone).
  S   (tower, row 1) 70 statements on plywood (2); 17 stamped $0 (5).
  M   (row 2) A MONTH: $1,000 / 12 = $83.33, UNDER $84, MAY NOT COUNT EXPENSES (4).
  Y   (row 3) IN A YEAR, one scale: the ad's $120,000 gold bar, MOST MADE <=$1,000 red sliver, 120x (3).
Camera: A (1) -> S (2) -> Y (3) -> M (4) -> S (5) -> A (6) -> peel, pull back over the valley (7) -> A (8) -> P (9)
-> the crowd through the frame (10) -> A (11, the test pasted on the face) -> A (12) = the frame-0 key; the last
0.6 s hold it frame by frame. Everything that moves all film long (stars) runs a whole number of cycles.
World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Resting frames keep lettering
between 8 % and 64 % of the height and 6 % and 86.5 % of the width; Band redraws the dark field below 65.5 % and a
dark fade above 6.1 % (captions, the fixed line and the player's icons sit on it).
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
from engine import (SAMPLING, Board, Film, Item, ease_in_out, ease_out_cubic, paint, ramp,  # noqa: E402
                    text_width)

# ------------------------------------------------------------------ the look
BG = (5, 7, 12)
DIM = (2, 3, 6)
PAPER = (238, 235, 226)
PAPER_BACK = (214, 206, 188)
INK_D = (26, 27, 31)
INK_M = (88, 90, 96)
RED_INK = (196, 34, 32)
RED = (236, 70, 60)
GOLD = (250, 196, 72)
GOLD_L = (255, 236, 170)
GOLD_D = (160, 104, 18)
GOLD_INK = (150, 98, 10)
MOON = (214, 228, 248)
MOON_D = (120, 140, 170)
WARM = (255, 214, 150)
STEEL = (54, 60, 68)
STEEL_L = (120, 130, 142)
PLY_TINT = (255, 246, 232)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
FX0, FX1, FY0, FY1 = -1850.0, 1850.0, -6400.0, -3700.0     # the billboard face
FACE_W, FACE_H = FX1 - FX0, FY1 - FY0
RAIL = 70.0                                                 # the face's steel frame
NSTRIP = 8
Y_H = -5300.0                                               # the horizon
CROWD = (-BOARD.CROWD_W / 2, Y_H, BOARD.CROWD_W / 2, Y_H + BOARD.CROWD_H)
CROWD_K = BOARD.CROWD_FRONT_H / BOARD.CROWD_H              # figure height per world px below the horizon
APRON = 170.0                                               # the apron under the face (small print)
CAT_Y0, CAT_Y1 = FY1 + APRON, FY1 + APRON + 70             # the catwalk grating
LAMP_Y = CAT_Y1 + 150
LAMPS = (-1300.0, 0.0, 1300.0)
CUT_X, CUT_H = 1300.0, 1700.0                               # the gold cut-out (feet on the bottom rail)
PB = (-1700.0, -3260.0, 1700.0, -1480.0)                    # the notice board (plywood)
PP = (-1620.0, -3180.0, 1620.0, -1560.0)                    # the paper on it
LEG_X, LEG_W = 1450.0, 230.0                                # the tower's legs
TOWER_END = 23000.0
S0, M0, Y0 = 1100.0, 7900.0, 14200.0                        # tops of the tower panels
SP = (-1750.0, S0, 1750.0, S0 + 4500)
MP = (-1750.0, M0, 1750.0, M0 + 4000)
YP = (-1750.0, Y0, 1750.0, Y0 + 4800)


# ------------------------------------------------------------------ helpers (as in films 120-128)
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
    side = int(min(full, max(256, full * res.scale / 0.28)))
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


def tinted(rgb_mul, add=(0, 0, 0), a=1.0):
    p = skia.Paint()
    r, g, b = (v / 255.0 for v in rgb_mul)
    p.setColorFilter(skia.ColorFilters.Matrix([r, 0, 0, 0, add[0] / 255, 0, g, 0, 0, add[1] / 255,
                                               0, 0, b, 0, add[2] / 255, 0, 0, 0, a, 0]))
    return p


def saturated(s=1.3, gain=1.08, add=6):
    """A colour matrix paint: saturation s, gain, lift (the ad's glossy grade)."""
    lr, lg, lb = 0.2126, 0.7152, 0.0722
    m = []
    for i in range(3):
        row = [(1 - s) * lr, (1 - s) * lg, (1 - s) * lb]
        row[i] += s
        m += [v * gain for v in row] + [0, add / 255]
    m += [0, 0, 0, 1, 0]
    p = skia.Paint(AntiAlias=True)
    p.setColorFilter(skia.ColorFilters.Matrix(m))
    return p


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def loop_sin(t, dur, cycles, ph=0.0):
    """A sine that runs a whole number of cycles over the film (so the last frame matches the first)."""
    return math.sin(2 * math.pi * cycles * t / dur + ph)


def person_path(x, yb, h, arms="down", w=1.0):
    """A standing figure (head, shoulders, body, legs) as one path: feet at (x, yb), height h. arms: 'down' | 'up'."""
    p = skia.Path()
    hr = 0.075 * h
    p.addCircle(x, yb - h + hr, hr)
    sw = 0.135 * h * w
    top = yb - h + 2.15 * hr
    body = skia.Path()
    body.moveTo(x - sw, top + 0.04 * h)
    body.quadTo(x - sw, top, x - sw + 0.05 * h, top)
    body.lineTo(x + sw - 0.05 * h, top)
    body.quadTo(x + sw, top, x + sw, top + 0.04 * h)
    body.lineTo(x + sw * 0.78, yb - 0.46 * h)
    body.lineTo(x + sw * 0.82, yb - 0.42 * h)
    body.lineTo(x + sw * 0.62, yb)
    body.lineTo(x + 0.03 * h, yb)
    body.lineTo(x, yb - 0.36 * h)
    body.lineTo(x - 0.03 * h, yb)
    body.lineTo(x - sw * 0.62, yb)
    body.lineTo(x - sw * 0.82, yb - 0.42 * h)
    body.lineTo(x - sw * 0.78, yb - 0.46 * h)
    body.close()
    p.addPath(body)
    if arms == "up":
        for s in (-1, 1):
            a = skia.Path()
            a.moveTo(x + s * (sw - 0.03 * h), top + 0.05 * h)
            a.lineTo(x + s * 0.30 * h, top - 0.10 * h)
            a.lineTo(x + s * 0.36 * h, top - 0.30 * h)
            st = skia.Paint(AntiAlias=True)
            st.setStyle(skia.Paint.kStroke_Style)
            st.setStrokeWidth(0.075 * h)
            st.setStrokeCap(skia.Paint.kRound_Cap)
            st.setStrokeJoin(skia.Paint.kRound_Join)
            out = skia.Path()
            st.getFillPath(a, out)
            p.addPath(out)
            p.addCircle(x + s * 0.365 * h, top - 0.32 * h, 0.05 * h)
    return p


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

    def appear(self, t, dur=0.3):
        return 1.0 if self.t_in <= 0 else min(1.0, max(0.0, (t - self.t_in) / dur))


# ------------------------------------------------------------------ type
class Label(It):
    """Type. style: 'ink' / 'red' / 'gold_ink' (ink on paper or plywood), 'moon' / 'gold' / 'warm' (light on the
    night, with a dark halo and a glow), 'rail' (small, light, on steel). Rises in at t_in (or is part of a Sheet).
    A figure may wait in a placeholder (a dashed box with three dots) from t_in until t_land, when it lands whole
    with a small pop and a flash; it never shows any other number."""
    z = 70
    RGB = {"ink": INK_D, "red": RED_INK, "gold_ink": GOLD_INK, "mute": INK_M, "moon": MOON, "gold": GOLD, "warm": WARM,
           "rail": (176, 184, 194), "white": (250, 250, 250)}
    LIGHT = {"gold": GOLD_L, "warm": (255, 246, 226), "moon": (246, 250, 255)}

    def __init__(self, text, x, y, size, font="noteb", style="ink", rgb=None, t_in=-5.0, align="left", track=0.02,
                 t_land=None, max_w=None, sound=None, t_out=None, rise=True):
        super().__init__(t_in, t_out, None, True)
        self.text, self.x, self.y, self.size, self.font, self.style = text, x, y, size, font, style
        self.rgb = rgb or self.RGB[style]
        self.align, self.track, self.t_land, self.max_w, self.sound, self.rise = align, track, t_land, max_w, sound, rise

    def sz(self, res):
        if self.max_w:
            return min(self.size, self.max_w / max(1e-6, tw(res, self.text, 1000, self.font, self.track)) * 1000)
        return self.size

    def width(self, res):
        return tw(res, self.text, self.sz(res), self.font, self.track)

    def box(self, res):
        s = self.sz(res)
        w = tw(res, self.text, s, self.font, self.track)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        desc = 0.22 if any(ch in self.text for ch in "gjpqy,") else 0.04
        return x0, self.y - cap_h(res, self.font, s) * (1.1 if any(ch in self.text for ch in "$?\u201c\"'") else 1.0), x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 1200)

    def cues(self):
        out = []
        if self.t_land is not None and self.t_land > 0:
            out.append((self.sound or "pop", self.t_land, 0.2, {}))
        elif self.sound and self.t_in > 0:
            out.append((self.sound, self.t_in, 0.1, {}))
        return out

    def ink(self, c, res, x, y, s, a):
        st, f, tr, al = self.style, self.font, self.track, self.align
        if st in ("gold", "warm", "moon"):
            dtext(c, res, self.text, x, y, s, f, paint((0, 0, 0), 0.85 * a, blur=s * 0.18), tr, al)
            if st != "moon":
                dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.45 * a, blur=s * 0.1), tr, al)
            ch = cap_h(res, f, s)
            p = lin(0, y - ch, 0, y, [self.LIGHT[st], self.rgb, self.rgb], [0.0, 0.55, 1.0])
            p.setAlphaf(a)
            dtext(c, res, self.text, x, y, s, f, p, tr, al)
        elif st == "rail":
            dtext(c, res, self.text, x, y, s, f, paint((0, 0, 0), 0.7 * a, blur=s * 0.15), tr, al)
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, a), tr, al)
        elif st == "white":
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, a), tr, al)
        else:                                            # ink on paper / plywood: a hint of soak, no halo
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.18 * a, blur=s * 0.012), tr, al)
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.96 * a), tr, al)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        s = self.sz(res)
        dy = 0.0
        if self.t_in > 0 and self.t_land is None:
            u = (t - self.t_in) / 0.3
            if u < 0:
                return
            if u < 1:
                a *= max(0.0, u)
                if self.rise:
                    dy = 0.08 * s * (1 - ease_out_cubic(max(0.0, u)))
        c.save()
        if self.t_land is not None and t < self.t_land:
            x0, y0, x1, y1 = self.box(res)
            if self.t_in > 0:
                a *= min(1.0, max(0.0, (t - self.t_in) / 0.3))
            if a > 0.01:
                ch = y1 - y0
                light = self.style in ("gold", "warm", "moon", "rail", "white")
                mrgb = (150, 160, 175) if light else (128, 124, 118)
                p = paint(mrgb, 0.7 * a, stroke=max(8.0, s * 0.025))
                p.setPathEffect(skia.DashPathEffect.Make([s * 0.12, s * 0.08], 0))
                c.drawRRect(rrect(x0, y0 - ch * 0.08, x1, y1 + ch * 0.04, s * 0.1), p)
                cy = (y0 + y1) / 2
                for k in (-1, 0, 1):
                    c.drawCircle((x0 + x1) / 2 + k * s * 0.22, cy, s * 0.045, paint(mrgb, 0.85 * a))
            c.restore()
            return
        sc, flash = 1.0, 0.0
        if self.t_land is not None and t < self.t_land + 0.25:
            u = (t - self.t_land) / 0.25
            sc = 1.12 - 0.12 * ease_out_cubic(u)
            flash = 1 - u
        if sc != 1.0:
            x0, y0, x1, y1 = self.box(res)
            cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        y = self.y + dy
        self.ink(c, res, self.x, y, s, a)
        if flash > 0:
            fr = (255, 255, 255) if self.style in ("gold", "warm", "moon") else self.rgb
            dtext(c, res, self.text, self.x, y, s, self.font, paint(fr, 0.4 * flash * a, blur=s * 0.08), self.track, self.align)
        c.restore()


# ------------------------------------------------------------------ paper: pasted on, peeled off
def peel_state(t, t_peel, dur=0.4, fall=0.28):
    """None before the peel; (u, k): u = how far the peel line has run down (0..1), k = how far the loose paper has
    fallen (0..1, after u reaches 1)."""
    if t_peel is None or t < t_peel:
        return None
    u = (t - t_peel) / dur
    if u < 1:
        return ease_in_out(u), 0.0
    return 1.0, min(1.0, (t - t_peel - dur) / fall)


def draw_flap(c, x0, x1, py, length, k, top_y):
    """The loose part of a peeling sheet: its back (old paste) hangs down from the peel line, curling; when loose
    (k > 0) it drops and fades."""
    if length <= 1:
        return
    a = 1 - k
    if a <= 0.01:
        return
    L = min(length, 0.42 * (x1 - x0) + 260)
    c.save()
    c.translate(0, k * k * 2200)
    w = x1 - x0
    path = skia.Path()
    path.moveTo(x0, py)
    path.lineTo(x1, py)
    path.lineTo(x1 - 0.06 * w, py + L)
    path.quadTo((x0 + x1) / 2, py + L * 1.08, x0 + 0.03 * w, py + L * 0.96)
    path.close()
    c.drawPath(path, paint((0, 0, 0), 0.45 * a, blur=40))
    p = lin(0, py, 0, py + L, [mix(PAPER_BACK, (120, 112, 98), 0.5), PAPER_BACK, mix(PAPER_BACK, (255, 255, 255), 0.25)], [0.0, 0.35, 1.0])
    p.setAlphaf(a)
    c.drawPath(path, p)
    c.drawPath(path, paint((150, 140, 120), 0.5 * a, stroke=6))
    c.restore()


def draw_roll(c, x0, x1, y, r, a=1.0):
    """The paper roll at the edge of a sheet being pasted (a lit cylinder)."""
    c.drawRect(skia.Rect.MakeLTRB(x0, y, x1, y + r * 2.4), paint((0, 0, 0), 0.4 * a, blur=r * 0.8))
    p = lin(0, y - r, 0, y + r, [(170, 164, 150), (252, 250, 244), (200, 194, 180), (120, 114, 102)], [0.0, 0.35, 0.7, 1.0])
    p.setAlphaf(a)
    c.drawRect(skia.Rect.MakeLTRB(x0 - 10, y - r, x1 + 10, y + r), p)


class Sheet(It):
    """A sheet of billposter paper pasted on (unrolled from the top on t_in) with its lettering (kids: Labels and
    small items drawn inside it); t_peel peels it off with everything on it. A sheet with t_in <= 0 is there from
    frame 0. paper: fill colour; border: (rgb, width)."""
    z = 30

    def __init__(self, rect, t_in, kids=(), t_peel=None, paper=PAPER, border=None, sound=True, paste=0.38, z=None, texture=True):
        super().__init__(t_in, None, z, sound)
        self.rect, self.kids, self.t_peel, self.paper, self.border = rect, list(kids), t_peel, paper, border
        self.paste, self.texture = paste, texture

    def add(self, kid):
        self.kids.append(kid)
        return kid

    def visible(self, t):
        if t < self.t_in - 0.01:
            return False
        ps = peel_state(t, self.t_peel)
        return ps is None or ps[1] < 1.0

    def bounds(self, res):
        x0, y0, x1, y1 = self.rect
        return skia.Rect.MakeLTRB(x0 - 200, y0 - 200, x1 + 200, y1 + 2600)

    def cues(self):
        out = []
        if self.t_in > 0:
            out.append(("slide", self.t_in, 0.22, {}))
        if self.t_peel is not None:
            out.append(("slide", self.t_peel, 0.26, {}))
        for k in self.kids:
            out += k.cues()
        return out

    def body(self, c, res, t, clip_y0, clip_y1):
        x0, y0, x1, y1 = self.rect
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x0 - 40, clip_y0, x1 + 40, clip_y1), True)
        c.drawRect(skia.Rect.MakeLTRB(x0 + 22, y0 + 30, x1 + 22, y1 + 30), paint((0, 0, 0), 0.35, blur=30))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(self.paper, 1.0))
        if self.texture:
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), True)
            pp = skia.Paint(AntiAlias=True)
            pp.setAlphaf(0.55)
            tile_rect(c, tex(res, "paper", 512), skia.Rect.MakeLTRB(x0, y0, x1, y1), BOARD.PAPER_W, x0, y0, pp)
            c.restore()
        if self.border:
            rgb, bw = self.border
            c.drawRect(skia.Rect.MakeLTRB(x0 + bw / 2 + 40, y0 + bw / 2 + 40, x1 - bw / 2 - 40, y1 - bw / 2 - 40), paint(rgb, 1.0, stroke=bw))
        for k in self.kids:
            if k.visible(t):
                k.draw(c, res, t)
        c.restore()

    def draw(self, c, res, t):
        x0, y0, x1, y1 = self.rect
        h = y1 - y0
        ps = peel_state(t, self.t_peel)
        if ps is not None:
            u, k = ps
            py = y0 + u * h
            if py < y1:
                self.body(c, res, t, py, y1 + 60)
            draw_flap(c, x0, x1, py, py - y0, k, y0)
            return
        if self.t_in > 0 and t < self.t_in + self.paste:
            u = ease_in_out(max(0.0, (t - self.t_in) / self.paste))
            ye = y0 + u * h
            self.body(c, res, t, y0 - 60, ye)
            draw_roll(c, x0, x1, ye, 38)
            return
        self.body(c, res, t, y0 - 60, y1 + 60)


# ------------------------------------------------------------------ the night
class NightWorld(Board):
    """The endless world under everything: the night sky (gradient, stars that twinkle a whole number of times,
    a glow and a line of far town lights on the horizon), and below the horizon the dark field (grass), going
    black down the hill."""
    z = -100

    def __init__(self, dur):
        super().__init__("field.png", BOARD.FIELD_W)
        self.dur = dur
        rng = np.random.default_rng(129)
        self.stars = [(float(rng.uniform(-9000, 9000)), float(rng.uniform(-17000, Y_H - 250)), float(rng.uniform(5, 15)),
                       float(rng.uniform(0.25, 0.9)), int(rng.integers(1, 4)), float(rng.uniform(0, 6.28))) for _ in range(900)]
        self.town = []
        for _ in range(26):
            cx = float(rng.uniform(-7200, 7200))
            for _ in range(int(rng.integers(4, 18))):
                self.town.append((cx + float(rng.normal(0, 160)), Y_H - float(abs(rng.normal(0, 10))), float(rng.uniform(4, 9)),
                                  float(rng.uniform(0.3, 1.0))))

    def draw(self, c, res, t):
        v = res.view
        if v.top() < Y_H:
            sky = skia.Rect.MakeLTRB(v.left(), v.top(), v.right(), min(v.bottom(), Y_H))
            c.drawRect(sky, lin(0, Y_H - 7000, 0, Y_H, [(3, 4, 10), (8, 11, 24), (22, 28, 46), (44, 46, 60)], [0.0, 0.55, 0.9, 1.0]))
            for (x, y, r, b, cyc, ph) in self.stars:
                if v.left() - 30 < x < v.right() + 30 and v.top() - 30 < y < v.bottom() + 30:
                    tw_ = 0.75 + 0.25 * loop_sin(t, self.dur, cyc, ph)
                    c.drawCircle(x, y, r, paint((220, 228, 255), b * tw_))
            if v.bottom() > Y_H - 900:
                c.drawRect(skia.Rect.MakeLTRB(v.left(), Y_H - 900, v.right(), Y_H), lin(0, Y_H - 900, 0, Y_H, [(70, 60, 70, 0), (90, 76, 80, 90)]))
        if v.bottom() > Y_H:
            g = skia.Rect.MakeLTRB(v.left(), max(v.top(), Y_H), v.right(), v.bottom())
            pf = tinted((255, 255, 255), a=1.0)
            tile_rect(c, tex(res, "field", 1024), g, BOARD.FIELD_W, 0, 0, pf)
            c.drawRect(g, lin(0, Y_H, 0, Y_H + 9000, [(40, 44, 58, 150), (8, 10, 14, 60), (0, 0, 0, 120), (0, 0, 0, 235)], [0.0, 0.12, 0.45, 1.0]))
        if v.top() < Y_H + 60 < v.bottom() + 200:
            for (x, y, r, b) in self.town:
                if v.left() - 30 < x < v.right() + 30:
                    c.drawCircle(x, y, r * 3.5, paint((255, 190, 110), 0.10 * b, blur=r * 2))
                    c.drawCircle(x, y, r, paint((255, 214, 150), 0.85 * b))


class Crowd(It):
    """The valley behind the billboard: crowd.png faded in with the moon (0 at frame 0), and the moonlit ground."""
    z = -90

    def __init__(self, moon):
        super().__init__(-5.0, None, None, False)
        self.moon = moon

    def bounds(self, res):
        return skia.Rect.MakeLTRB(CROWD[0], CROWD[1] - 200, CROWD[2], CROWD[3] + 200)

    def draw(self, c, res, t):
        m = self.moon(t)
        if m <= 0.005:
            return
        r = skia.Rect.MakeLTRB(*CROWD)
        c.drawRect(r, lin(0, CROWD[1], 0, CROWD[3], [(60, 74, 100, int(120 * m)), (30, 38, 54, int(70 * m)), (0, 0, 0, 0)], [0.0, 0.4, 1.0]))
        img = tex(res, "crowd", 7000)
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(m)
        p.setColorFilter(skia.ColorFilters.Matrix([1.25, 0, 0, 0, 0.01, 0, 1.25, 0, 0, 0.012, 0, 0, 1.25, 0, 0.016, 0, 0, 0, 1, 0]))
        c.drawImageRect(img, r, SAMPLING, p)


class Moon(It):
    """The moon coming out (line 7) and going in again (line 12): a pale disc with a halo, high over the valley."""
    z = -95

    def __init__(self, moon, x, y, r):
        super().__init__(-5.0, None, None, False)
        self.moon, self.x, self.y, self.r = moon, x, y, r

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 12 * self.r, self.y - 12 * self.r, self.x + 12 * self.r, self.y + 12 * self.r)

    def draw(self, c, res, t):
        m = self.moon(t)
        if m <= 0.005:
            return
        c.drawCircle(self.x, self.y, 10 * self.r, rad(self.x, self.y, 10 * self.r, [(150, 170, 210, int(70 * m)), (90, 110, 150, int(22 * m)), (0, 0, 0, 0)], [0.0, 0.3, 1.0]))
        c.drawCircle(self.x, self.y, self.r, rad(self.x - 0.3 * self.r, self.y - 0.3 * self.r, 1.3 * self.r,
                                                 [(250, 250, 240, int(255 * m)), (214, 220, 228, int(255 * m))]))
        c.drawCircle(self.x + 0.25 * self.r, self.y + 0.1 * self.r, 0.18 * self.r, paint((180, 186, 196), 0.5 * m))
        c.drawCircle(self.x - 0.3 * self.r, self.y + 0.35 * self.r, 0.12 * self.r, paint((180, 186, 196), 0.45 * m))


class Workers(It):
    """L10: here and there in the crowd a laptop screen lights up (real online work): small figures at the crowd's
    scale for their row, each with a warm screen and its glow."""
    z = -88

    def __init__(self, pts, t_in, t_out, step=0.18):
        super().__init__(t_in, t_out, None, True)
        self.pts, self.step = pts, step

    def bounds(self, res):
        return skia.Rect.MakeLTRB(-2400, Y_H, 2400, FY1 + 400)

    def cues(self):
        return [("tick", self.t_in + i * self.step, 0.12, {}) for i in range(len(self.pts))]

    def draw(self, c, res, t):
        a0 = self.fade(t)
        for i, (x, yb) in enumerate(self.pts):
            u = ramp(t, self.t_in + i * self.step, 0.25)
            a = u * a0
            if a <= 0.01:
                continue
            h = CROWD_K * (yb - Y_H) * 1.02
            c.drawCircle(x, yb - 0.55 * h, 1.8 * h, rad(x, yb - 0.55 * h, 1.8 * h, [WARM + (int(150 * a),), WARM + (int(40 * a),), WARM + (0,)], [0.0, 0.4, 1.0]))
            pth = person_path(x, yb, h)
            c.drawPath(pth, paint((20, 22, 30), 1.0))
            sx0, sy = x - 0.26 * h, yb - 0.64 * h
            c.drawRect(skia.Rect.MakeLTRB(sx0 - 0.06 * h, sy - 0.06 * h, sx0 + 0.58 * h, sy + 0.36 * h), paint(WARM, 0.5 * a, blur=0.08 * h))
            c.drawRect(skia.Rect.MakeLTRB(sx0, sy, sx0 + 0.52 * h, sy + 0.3 * h), paint((255, 240, 210), a))
            c.drawCircle(x, yb - h + 0.075 * h, 0.075 * h, paint(WARM, 0.55 * a))


# ------------------------------------------------------------------ the billboard
class FaceFrame(It):
    """Behind the strips: the face's bare steel frame (studs at the strip joints, three stringers), seen once the
    paper is gone; and the rail around the face (z above the strips)."""
    z = -50

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(FX0 - 300, FY0 - 300, FX1 + 300, FY1 + 300)

    def draw(self, c, res, t):
        sw = FACE_W / NSTRIP
        for i in range(1, NSTRIP):
            x = FX0 + i * sw
            c.drawRect(skia.Rect.MakeLTRB(x - 20, FY0, x + 20, FY1), paint(STEEL, 1.0))
            c.drawRect(skia.Rect.MakeLTRB(x - 20, FY0, x - 12, FY1), paint(STEEL_L, 0.5))
        for fy in (0.25, 0.55, 0.85):
            y = FY0 + fy * FACE_H
            c.drawRect(skia.Rect.MakeLTRB(FX0, y - 26, FX1, y + 26), paint(STEEL, 1.0))
            c.drawRect(skia.Rect.MakeLTRB(FX0, y - 26, FX1, y - 18), paint(STEEL_L, 0.5))
        for i in range(NSTRIP):                                            # diagonal braces in each bay
            x0 = FX0 + i * sw
            y0, y1 = FY0 + 0.25 * FACE_H, FY0 + 0.55 * FACE_H
            pth = skia.Path()
            if i % 2:
                pth.moveTo(x0 + 20, y0); pth.lineTo(x0 + sw - 20, y1)
            else:
                pth.moveTo(x0 + sw - 20, y0); pth.lineTo(x0 + 20, y1)
            c.drawPath(pth, paint(STEEL, 0.9, stroke=16))


class Rail(It):
    """The steel rail round the face and its small print: who drew the ad and the photo credit."""
    z = -34

    def __init__(self, credit):
        super().__init__(-5.0, None, None, False)
        self.credit = credit

    def bounds(self, res):
        return skia.Rect.MakeLTRB(FX0 - 300, FY0 - 300, FX1 + 300, FY1 + 300)

    def draw(self, c, res, t):
        for r in ((FX0 - RAIL, FY0 - RAIL, FX1 + RAIL, FY0), (FX0 - RAIL, FY1, FX1 + RAIL, FY1 + APRON),
                  (FX0 - RAIL, FY0, FX0, FY1), (FX1, FY0, FX1 + RAIL, FY1)):
            rr = skia.Rect.MakeLTRB(*r)
            c.drawRect(rr, paint((40, 44, 50), 1.0))
            c.drawRect(skia.Rect.MakeLTRB(r[0], r[1], r[2], r[1] + 12), paint(STEEL_L, 0.55))
        a = self.fade(t)
        if a > 0.01:
            s = min(92.0, (FACE_W - 520) / max(1e-6, tw(res, self.credit, 1000, "note", 0.05)) * 1000)
            dtext(c, res, self.credit, 0, FY1 + APRON / 2 + cap_h(res, "note", s) / 2, s, "note", paint((196, 202, 210), 0.95 * a), 0.05, "center")


class Strips(It):
    """The face's paper: NSTRIP vertical strips of one picture (built once per renderer by `make`, a function
    (res, k) -> skia.Image of the face at k px per world px). events: [(t, 'paste' | 'peel' | 'hide')]; strip i
    starts each event `stagger` s after strip i-1. present0: whether the paper is up at frame 0."""
    z = -40

    def __init__(self, key, make, events, present0, stagger=0.07, z=None):
        super().__init__(-5.0, None, z, True)
        self.key, self.make, self.events, self.present0, self.stagger = key, make, sorted(events), present0, stagger

    def bounds(self, res):
        return skia.Rect.MakeLTRB(FX0 - 300, FY0 - 300, FX1 + 300, FY1 + 2600)

    def cues(self):
        out = []
        for t, kind in self.events:
            if kind in ("paste", "peel"):
                for i in range(0, NSTRIP, 3):
                    out.append(("slide", t + i * self.stagger, 0.2 if kind == "paste" else 0.24, {}))
        return out

    def image(self, res):
        k = min(0.6, max(0.12, res.scale * 1.6))
        key = f"{self.key}_{k:.3f}"
        if key not in res.imgs:
            res.imgs[key] = self.make(res, k)
        return res.imgs[key]

    def state(self, i, t):
        st = ("on", None) if self.present0 else ("off", None)
        for te, kind in self.events:
            ts = te + i * self.stagger
            if t >= ts:
                st = (kind, ts)
        return st

    def coverage(self, t, x):
        """1 where the strip under world x is fully up, else 0 (for the cut-out's shadow)."""
        i = int(min(NSTRIP - 1, max(0, (x - FX0) / (FACE_W / NSTRIP))))
        kind, ts = self.state(i, t)
        if kind == "on":
            return 1.0
        if kind == "paste":
            return ramp(t, ts, 0.38)
        if kind == "peel":
            return 1 - ramp(t, ts, 0.4)
        return 0.0

    def draw(self, c, res, t):
        img = self.image(res)
        sw = FACE_W / NSTRIP
        kx = img.width() / FACE_W
        ky = img.height() / FACE_H
        for i in range(NSTRIP):
            kind, ts = self.state(i, t)
            x0, x1 = FX0 + i * sw, FX0 + (i + 1) * sw
            src_x0, src_x1 = i * sw * kx, (i + 1) * sw * kx
            if kind in ("off", "hide"):
                continue
            if kind == "on" or (kind == "paste" and t >= ts + 0.38):
                c.drawImageRect(img, skia.Rect.MakeLTRB(src_x0, 0, src_x1, img.height()), skia.Rect.MakeLTRB(x0, FY0, x1 + 0.5, FY1), SAMPLING)
                continue
            if kind == "paste":
                u = ease_in_out((t - ts) / 0.38)
                ye = FY0 + u * FACE_H
                c.drawImageRect(img, skia.Rect.MakeLTRB(src_x0, 0, src_x1, u * img.height()), skia.Rect.MakeLTRB(x0, FY0, x1 + 0.5, ye), SAMPLING)
                draw_roll(c, x0, x1, ye, 34)
                continue
            ps = peel_state(t, ts)
            u, k = ps
            py = FY0 + u * FACE_H
            if py < FY1:
                c.drawImageRect(img, skia.Rect.MakeLTRB(src_x0, u * img.height(), src_x1, img.height()), skia.Rect.MakeLTRB(x0, py, x1 + 0.5, FY1), SAMPLING)
            draw_flap(c, x0 + 4, x1 - 4, py, py - FY0, k, FY0)


def make_ad(res, k):
    """The invented ad, drawn once at k px per world px: the beach photo graded glossy, MAKE / $10K / A MONTH /
    online!, a ribbon FROM YOUR LAPTOP · START TODAY, and the tag AN AD'S PROMISE · AN ILLUSTRATION, NOT A STATISTIC
    taped over its top right corner."""
    W, H = int(FACE_W * k), int(FACE_H * k)
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    c.scale(k, k)
    photo = load_img(res, "P01_full", res.prep / "photos" / "P01.jpg", 1600)
    iw, ih = photo.width(), photo.height()
    ar = FACE_W / FACE_H
    sw_ = ih * ar
    sx0 = (iw - sw_) * 0.58
    c.drawImageRect(photo, skia.Rect.MakeLTRB(sx0, 0, sx0 + sw_, ih), skia.Rect.MakeLTRB(0, 0, FACE_W, FACE_H), SAMPLING, saturated(1.35, 1.1, 8))
    c.drawRect(skia.Rect.MakeLTRB(0, 0, FACE_W, FACE_H), lin(0, 0, FACE_W * 0.66, 0, [(10, 6, 20, 150), (10, 6, 20, 80), (10, 6, 20, 0)], [0.0, 0.5, 1.0]))
    c.drawRect(skia.Rect.MakeLTRB(0, 0, FACE_W, FACE_H), lin(0, 0, 0, FACE_H, [(255, 160, 60, 40), (0, 0, 0, 0), (20, 0, 30, 90)], [0.0, 0.5, 1.0]))
    x = 170
    s1 = 430
    dtext(c, res, F.AD_L1_TXT, x + 14, 580 + 18, s1, "ad", paint((0, 0, 0), 0.6, blur=18), 0.03)
    dtext(c, res, F.AD_L1_TXT, x, 580, s1, "ad", paint((255, 255, 255), 1.0), 0.03)
    s2 = min(1250.0, 2300 / max(1e-6, tw(res, F.AD_TXT, 1000, "ad", 0.0)) * 1000)
    yb = 1720
    chh = cap_h(res, "ad", s2)
    dtext(c, res, F.AD_TXT, x + 26, yb + 34, s2, "ad", paint((0, 0, 0), 0.7, blur=30), 0.0)
    dtext(c, res, F.AD_TXT, x, yb, s2, "ad", paint((90, 50, 0), 1.0, stroke=26), 0.0)
    p = lin(0, yb - chh, 0, yb, [(255, 248, 210), (255, 214, 90), (232, 150, 20), (255, 200, 70), (180, 100, 10)], [0.0, 0.3, 0.55, 0.62, 1.0])
    dtext(c, res, F.AD_TXT, x, yb, s2, "ad", p, 0.0)
    s3 = 470
    y3 = 2230
    dtext(c, res, F.AD_L3_TXT, x + 14, y3 + 18, s3, "ad", paint((0, 0, 0), 0.6, blur=18), 0.03)
    w3 = dtext(c, res, F.AD_L3_TXT, x, y3, s3, "ad", paint((255, 255, 255), 1.0), 0.03)
    s4 = min(560.0, 1050 / max(1e-6, tw(res, F.AD_L4_TXT.lower(), 1000, "script", 0.0)) * 1000)
    c.save()
    c.translate(x + w3 + 90, y3 + 10)
    c.rotate(-7)
    dtext(c, res, F.AD_L4_TXT.lower(), 10, 14, s4, "script", paint((0, 0, 0), 0.7, blur=16))
    dtext(c, res, F.AD_L4_TXT.lower(), 0, 0, s4, "script", lin(0, -s4 * 0.7, 0, 0, [(255, 250, 230), (255, 210, 110)]))
    c.restore()
    # the ribbon
    rb = skia.Path()
    rb.moveTo(0, 2420); rb.lineTo(2620, 2385); rb.lineTo(2560, 2610); rb.lineTo(0, 2640); rb.close()
    c.drawPath(rb, paint((0, 0, 0), 0.5, blur=20))
    c.drawPath(rb, lin(0, 2390, 0, 2640, [(232, 52, 60), (178, 20, 34)]))
    dtext(c, res, F.AD_SUB_TXT, 170, 2575, 170, "ad", paint((255, 255, 255), 1.0), 0.06)
    # gloss
    gp = skia.Path()
    gp.moveTo(0, 0); gp.lineTo(FACE_W * 0.7, 0); gp.lineTo(FACE_W * 0.25, FACE_H * 0.55); gp.lineTo(0, FACE_H * 0.55); gp.close()
    c.drawPath(gp, lin(0, 0, FACE_W * 0.4, FACE_H * 0.5, [(255, 255, 255, 34), (255, 255, 255, 0)]))
    # the tag (our label, taped on)
    c.save()
    c.translate(FACE_W - 870, 345)
    c.rotate(-2.0)
    tx0, ty0, tx1, ty1 = -800, -235, 800, 235
    c.drawRect(skia.Rect.MakeLTRB(tx0 + 20, ty0 + 26, tx1 + 20, ty1 + 26), paint((0, 0, 0), 0.5, blur=22))
    c.drawRect(skia.Rect.MakeLTRB(tx0, ty0, tx1, ty1), paint((250, 248, 242), 1.0))
    c.drawRect(skia.Rect.MakeLTRB(tx0 + 26, ty0 + 26, tx1 - 26, ty1 - 26), paint(RED_INK, 1.0, stroke=14))
    s5 = min(270.0, 1400 / max(1e-6, tw(res, F.PROMISE_TXT, 1000, "noteb", 0.03)) * 1000)
    dtext(c, res, F.PROMISE_TXT, 0, -10, s5, "noteb", paint(RED_INK, 1.0), 0.03, "center")
    s6 = min(150.0, 1400 / max(1e-6, tw(res, F.PROMISE_SUB_TXT, 1000, "noteb", 0.04)) * 1000)
    dtext(c, res, F.PROMISE_SUB_TXT, 0, 160, s6, "noteb", paint(INK_D, 1.0), 0.04, "center")
    for tx in (tx0 + 60, tx1 - 260):
        c.drawRect(skia.Rect.MakeLTRB(tx, ty0 - 50, tx + 200, ty0 + 60), paint((236, 226, 190), 0.6))
    c.restore()
    return surf.makeImageSnapshot().withDefaultMipmaps()


def make_test(res, k):
    """The billposter's plain notice (line 11): THE TEST / BEFORE PAYING, ASK: / WHAT'S THE MEDIAN, / AFTER EXPENSES?"""
    W, H = int(FACE_W * k), int(FACE_H * k)
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    c.scale(k, k)
    c.drawRect(skia.Rect.MakeLTRB(0, 0, FACE_W, FACE_H), paint(PAPER, 1.0))
    pp = skia.Paint(AntiAlias=True)
    pp.setAlphaf(0.6)
    tile_rect(c, tex(res, "paper", 512), skia.Rect.MakeLTRB(0, 0, FACE_W, FACE_H), BOARD.PAPER_W, 0, 0, pp)
    c.drawRect(skia.Rect.MakeLTRB(70, 70, FACE_W - 70, FACE_H - 70), paint(INK_D, 1.0, stroke=18))
    x = 230
    dtext(c, res, F.TEST_HEAD_TXT, x, 500, 300, "noteb", paint(RED_INK, 1.0), 0.08)
    c.drawRect(skia.Rect.MakeLTRB(x, 560, x + tw(res, F.TEST_HEAD_TXT, 300, "noteb", 0.08), 590), paint(RED_INK, 1.0))
    s = min(400.0, 3200 / max(1e-6, tw(res, F.TEST_L1_TXT, 1000, "head", 0.0)) * 1000)
    dtext(c, res, F.TEST_L1_TXT, x, 1060, s, "head", paint(INK_D, 1.0))
    s2 = min(560.0, 3230 / max(1e-6, max(tw(res, F.TEST_L2_TXT, 1000, "fig", 0.0), tw(res, F.TEST_L3_TXT, 1000, "fig", 0.0))) * 1000)
    dtext(c, res, F.TEST_L2_TXT, x, 1720, s2, "fig", paint(INK_D, 1.0))
    dtext(c, res, F.TEST_L3_TXT, x, 2330, s2, "fig", paint(INK_D, 1.0))
    i = F.TEST_L2_TXT.find(F.MEDIAN_TXT)
    x_m0 = x + tw(res, F.TEST_L2_TXT[:i], s2, "fig", 0.0)
    x_m1 = x_m0 + tw(res, F.MEDIAN_TXT, s2, "fig", 0.0)
    c.drawRect(skia.Rect.MakeLTRB(x_m0, 1780, x_m1, 1820), paint(RED_INK, 1.0))
    return surf.makeImageSnapshot().withDefaultMipmaps()


class Glint(It):
    """A glossy light sweeping across the ad (line 6)."""
    z = -37

    def __init__(self, t_in, dur=0.7):
        super().__init__(t_in, None, None, True)
        self.dur = dur

    def visible(self, t):
        return self.t_in - 0.01 <= t <= self.t_in + self.dur + 0.05

    def bounds(self, res):
        return skia.Rect.MakeLTRB(FX0, FY0, FX1, FY1)

    def cues(self):
        return [("shimmer", self.t_in, 0.22, {})]

    def draw(self, c, res, t):
        u = ease_in_out((t - self.t_in) / self.dur)
        xc = FX0 - 900 + u * (FACE_W + 1800)
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(FX0, FY0, FX1, FY1), True)
        pth = skia.Path()
        pth.moveTo(xc - 260, FY1); pth.lineTo(xc + 520, FY0); pth.lineTo(xc + 860, FY0); pth.lineTo(xc + 80, FY1); pth.close()
        p = paint((255, 250, 235), 0.38 * math.sin(math.pi * u), blur=60)
        p.setBlendMode(skia.BlendMode.kScreen)
        c.drawPath(pth, p)
        c.restore()


class Catwalk(It):
    """The catwalk under the face: grating, a railing in front of the face's foot, three floodlights on arms, and
    the two chains the notice board hangs from."""
    z = -30

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(FX0 - 400, FY1 - 600, FX1 + 400, PB[1] + 100)

    def draw(self, c, res, t):
        x0, x1 = FX0 - 220, FX1 + 220
        c.drawRect(skia.Rect.MakeLTRB(x0, CAT_Y0, x1, CAT_Y1), paint((34, 38, 44), 1.0))
        x = x0
        while x < x1:
            c.drawRect(skia.Rect.MakeLTRB(x, CAT_Y0 + 8, x + 10, CAT_Y1 - 8), paint((70, 78, 88), 0.8))
            x += 46
        c.drawRect(skia.Rect.MakeLTRB(x0, CAT_Y0, x1, CAT_Y0 + 10), paint(STEEL_L, 0.6))
        for lx in LAMPS:                                                # floodlights on arms, facing up
            c.drawRect(skia.Rect.MakeLTRB(lx - 12, CAT_Y1, lx + 12, LAMP_Y), paint((40, 44, 50), 1.0))
            hood = skia.Path()
            hood.moveTo(lx - 130, LAMP_Y + 40); hood.lineTo(lx + 130, LAMP_Y + 40)
            hood.lineTo(lx + 100, LAMP_Y - 70); hood.lineTo(lx - 100, LAMP_Y - 70); hood.close()
            c.drawPath(hood, paint((30, 32, 36), 1.0))
            c.drawRect(skia.Rect.MakeLTRB(lx - 96, LAMP_Y - 84, lx + 96, LAMP_Y - 62), paint((255, 236, 190), 1.0))
            c.drawCircle(lx, LAMP_Y - 74, 180, paint((255, 214, 150), 0.25, blur=70))
        for cx in (PB[0] + 200, PB[2] - 200):                           # the chains
            y = CAT_Y1
            while y < PB[1]:
                c.drawOval(skia.Rect.MakeLTRB(cx - 14, y, cx + 14, y + 44), paint((120, 126, 134), 0.9, stroke=8))
                y += 36


class Beams(It):
    """The floodlights' light: cones up the face and pools on the ad (only where paper is up). aim(t): 0 = the
    whole face, 1 = all three on the cut-out."""
    z = -36

    def __init__(self, aim, strips, flare):
        super().__init__(-5.0, None, None, False)
        self.aim, self.strips, self.flare = aim, strips, flare

    def bounds(self, res):
        return skia.Rect.MakeLTRB(FX0 - 800, FY0 - 1500, FX1 + 800, LAMP_Y + 200)

    def draw(self, c, res, t):
        a = self.aim(t)
        fl = self.flare(t)
        tx, ty = CUT_X, FY1 - 0.55 * CUT_H
        for lx in LAMPS:
            fx, fy = lx * 1.25, FY0 + 300
            ex, ey = fx + (tx - fx) * a, fy + (ty - fy) * a
            half = 900 * (1 - a) + 260 * a
            dx, dy = ex - lx, ey - LAMP_Y
            ln = math.hypot(dx, dy)
            nx, ny = -dy / ln, dx / ln
            pth = skia.Path()
            pth.moveTo(lx - 90, LAMP_Y - 74); pth.lineTo(lx + 90, LAMP_Y - 74)
            pth.lineTo(ex + nx * half, ey + ny * half); pth.lineTo(ex - nx * half, ey - ny * half); pth.close()
            p = lin(lx, LAMP_Y, ex, ey, [(255, 220, 160, int(58 * (1 + 0.6 * fl))), (255, 220, 160, 0)])
            p.setBlendMode(skia.BlendMode.kScreen)
            p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40))
            c.drawPath(pth, p)
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(FX0, FY0, FX1, FY1), True)
        for lx in LAMPS:
            cov = self.strips.coverage(t, lx * 0.9)
            if cov <= 0.01:
                continue
            k = (1 - a) * cov
            p = rad(lx * 1.05, FY1 - 700, 1500, [(255, 224, 170, int(60 * k * (1 + 0.8 * fl))), (255, 224, 170, 0)])
            p.setBlendMode(skia.BlendMode.kScreen)
            c.drawRect(skia.Rect.MakeLTRB(FX0, FY0, FX1, FY1), p)
        c.restore()


class Cutout(It):
    """The gold cut-out 'winner' on the bottom rail, arms up, in its own light; it throws a shadow on the ad while
    the paper is up, and a spotlight halo when the floodlights swing onto it (spot(t))."""
    z = -20

    def __init__(self, strips, spot):
        super().__init__(-5.0, None, None, False)
        self.strips, self.spot = strips, spot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(CUT_X - 1500, FY1 - CUT_H - 1500, CUT_X + 1500, FY1 + 600)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        if a < 0.999:
            c.saveLayerAlpha(self.bounds(res), int(255 * a))
        self.body(c, res, t)
        if a < 0.999:
            c.restore()

    def body(self, c, res, t):
        pth = person_path(CUT_X, FY1, CUT_H, "up", 1.05)
        sp = self.spot(t)
        yc = FY1 - 0.55 * CUT_H
        c.drawCircle(CUT_X, yc, 1300, rad(CUT_X, yc, 1300, [(255, 210, 120, int(30 + 110 * sp)), (255, 200, 110, int(10 + 40 * sp)), (255, 200, 100, 0)], [0.0, 0.5, 1.0]))
        cov = self.strips.coverage(t, CUT_X + 120)
        if cov > 0.01:
            c.save(); c.translate(70, 40)
            c.clipRect(skia.Rect.MakeLTRB(FX0, FY0, FX1, FY1), True)
            c.drawPath(pth, paint((10, 4, 0), 0.55 * cov, blur=30))
            c.restore()
        c.drawPath(pth, paint((96, 56, 6), 1.0, stroke=20))
        p = lin(CUT_X - 400, FY1 - CUT_H, CUT_X + 300, FY1, [(255, 244, 190), (255, 206, 90), (226, 150, 30), (150, 92, 12)], [0.0, 0.3, 0.65, 1.0])
        c.drawPath(pth, p)
        c.save()
        c.clipPath(pth, skia.ClipOp.kIntersect, True)
        c.drawPath(pth, paint((255, 255, 230), 0.35 + 0.3 * sp, stroke=36, blur=14))
        c.restore()


class Tag(It):
    """A red tag slapped on (line 12: THE EXCEPTION on the $10K), dropping off at t_out."""
    z = -28

    def __init__(self, text, x, y, size, t_in, t_out, rot=-7.0):
        super().__init__(t_in, t_out, None, True)
        self.text, self.x, self.y, self.size, self.rot = text, x, y, size, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 1400, self.y - 800, self.x + 1400, self.y + 3000)

    def cues(self):
        return [("stamp", self.t_in, 0.35, {})]

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.18)
        if u <= 0:
            return
        k = ramp(t, self.t_out, 0.3) if self.t_out is not None else 0.0
        a = 1 - ramp(k, 0.75, 0.25)                                   # falls away whole, behind the notice board
        if a <= 0.01:
            return
        s = self.size
        w = tw(res, self.text, s, "noteb", 0.05) + s * 0.9
        h = s * 1.45
        sc = 1.35 - 0.35 * ease_out_cubic(u)
        c.save()
        c.translate(self.x + 300 * k, self.y + k * k * 3600)
        c.rotate(self.rot + 30 * k)
        c.scale(sc, sc)
        c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 20, -h / 2 + 30, w / 2 + 20, h / 2 + 30), paint((0, 0, 0), 0.55 * a, blur=24))
        c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), paint((206, 30, 34), a))
        c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 18, -h / 2 + 18, w / 2 - 18, h / 2 - 18), paint((255, 230, 220), 0.7 * a, stroke=8))
        dtext(c, res, self.text, 0, cap_h(res, "noteb", s) / 2, s, "noteb", paint((255, 255, 255), a), 0.05, "center")
        c.restore()


# ------------------------------------------------------------------ the tower
class Tower(It):
    """The timber tower under the catwalk: two legs, walers and X braces in the gaps between the panels."""
    z = -60

    def __init__(self, gaps):
        super().__init__(-5.0, None, None, False)
        self.gaps = gaps

    def bounds(self, res):
        return skia.Rect.MakeLTRB(-LEG_X - 600, CAT_Y1 - 100, LEG_X + 600, TOWER_END)

    def timber(self, c, res, r, vertical=True):
        rect = skia.Rect.MakeLTRB(*r)
        c.drawRect(skia.Rect.MakeLTRB(r[0] + 30, r[1] + 30, r[2] + 30, r[3] + 30), paint((0, 0, 0), 0.55, blur=26))
        c.save(); c.clipRect(rect, True)
        if vertical:
            tile_rect(c, tex(res, "wood", 512), rect, BOARD.WOOD_W, r[0], 0, tinted((150, 145, 140)))
        else:
            c.translate(r[0], r[1]); c.rotate(90); c.translate(-r[0], -r[1])
            rr = skia.Rect.MakeLTRB(r[0], r[1] - (r[2] - r[0]), r[0] + (r[3] - r[1]), r[1])
            tile_rect(c, tex(res, "wood", 512), rr, BOARD.WOOD_W, 0, 0, tinted((150, 145, 140)))
        c.restore()
        c.drawRect(rect, paint((14, 12, 10), 0.6, stroke=8))

    def draw(self, c, res, t):
        v = res.view
        for y0, y1 in self.gaps:
            if y1 < v.top() - 400 or y0 > v.bottom() + 400:
                continue
            for a, b in (((-LEG_X, y0 + 120), (LEG_X, y1 - 120)), ((LEG_X, y0 + 120), (-LEG_X, y1 - 120))):
                pth = skia.Path(); pth.moveTo(*a); pth.lineTo(*b)
                c.drawPath(pth, paint((0, 0, 0), 0.5, stroke=150, blur=20))
                c.drawPath(pth, paint((84, 78, 70), 1.0, stroke=120))
                c.drawPath(pth, paint((120, 112, 100), 0.5, stroke=24))
            for yy in (y0 + 60, y1 - 60):
                self.timber(c, res, (-LEG_X - 120, yy - 80, LEG_X + 120, yy + 80), vertical=False)
        for s in (-1, 1):
            x = s * LEG_X
            self.timber(c, res, (x - LEG_W / 2, max(CAT_Y1, v.top() - 200), x + LEG_W / 2, min(TOWER_END, v.bottom() + 200)))


class Panel(It):
    """A plywood panel bolted to the tower, with a small caged lamp on top that throws a warm pool down it."""
    z = -10

    def __init__(self, rect, lamp=True, chains=False):
        super().__init__(-5.0, None, None, False)
        self.rect, self.lamp = rect, lamp

    def bounds(self, res):
        x0, y0, x1, y1 = self.rect
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 500, x1 + 300, y1 + 300)

    def draw(self, c, res, t):
        x0, y0, x1, y1 = self.rect
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.drawRect(skia.Rect.MakeLTRB(x0 + 40, y0 + 50, x1 + 40, y1 + 50), paint((0, 0, 0), 0.6, blur=40))
        c.save(); c.clipRect(r, True)
        tile_rect(c, tex(res, "ply", 1024), r, BOARD.PLY_W, x0, y0, tinted((236, 228, 216)))
        c.drawRect(r, lin(0, y0, 0, y1, [(255, 230, 190, 40), (0, 0, 0, 0), (0, 0, 0, 70)], [0.0, 0.4, 1.0]))
        c.restore()
        c.drawRect(r, paint((40, 30, 20), 0.8, stroke=14))
        for bx in (x0 + 70, x1 - 70):
            for by in (y0 + 70, y1 - 70):
                c.drawCircle(bx, by, 26, paint((60, 60, 64), 1.0))
                c.drawCircle(bx - 6, by - 6, 10, paint((170, 170, 176), 0.8))
        if self.lamp:
            lx = (x0 + x1) / 2
            c.drawRect(skia.Rect.MakeLTRB(lx - 10, y0 - 260, lx + 10, y0), paint((40, 42, 46), 1.0))
            c.drawRect(skia.Rect.MakeLTRB(lx - 110, y0 - 300, lx + 110, y0 - 230), paint((40, 42, 46), 1.0))
            c.drawRect(skia.Rect.MakeLTRB(lx - 90, y0 - 236, lx + 90, y0 - 222), paint((255, 240, 200), 1.0))


class StatementGrid(It):
    """70 small paper sheets (one per statement; grey rows only, no names) stapled on in a ripple ending on t_full;
    17 of them stamped $0 in red from t_stamp."""
    z = 20

    def __init__(self, x0, y0, cols, rows, sw, sh, px, py, t0, t_full, stamped, t_stamp, rng):
        super().__init__(t0, None, None, True)
        self.cells = []
        order = list(range(cols * rows))
        rng.shuffle(order)
        n = len(order)
        for k, idx in enumerate(order):
            ci, ri = idx % cols, idx // cols
            self.cells.append((x0 + ci * px, y0 + ri * py, t0 + (t_full - t0) * k / max(1, n - 1), float(rng.uniform(-2.5, 2.5)), idx))
        self.sw, self.sh = sw, sh
        self.stamped = {idx: t_stamp + 0.45 * j / max(1, len(stamped) - 1) for j, idx in enumerate(stamped)}
        self.t_stamp = t_stamp
        self.box_ = (x0 - 100, y0 - 100, x0 + (cols - 1) * px + sw + 100, y0 + (rows - 1) * py + sh + 100)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(*self.box_)

    def cues(self):
        out = [("ticks", self.t_in, 0.12, {})]
        out += [("stamp", t, 0.16, {}) for t in sorted(self.stamped.values())[::4]]
        return out

    def draw(self, c, res, t):
        sw, sh = self.sw, self.sh
        for (x, y, ti, rot, idx) in self.cells:
            u = ramp(t, ti, 0.16)
            if u <= 0:
                continue
            sc = 1.18 - 0.18 * ease_out_cubic(u)
            c.save()
            c.translate(x + sw / 2, y + sh / 2); c.rotate(rot); c.scale(sc, sc); c.translate(-sw / 2, -sh / 2)
            c.drawRect(skia.Rect.MakeLTRB(10, 14, sw + 10, sh + 14), paint((0, 0, 0), 0.35 * u, blur=10))
            c.drawRect(skia.Rect.MakeLTRB(0, 0, sw, sh), paint(PAPER, u))
            c.drawRect(skia.Rect.MakeLTRB(24, 26, sw * 0.62, 46), paint(INK_D, 0.8 * u))
            for r in range(6):
                yy = 80 + r * 38
                c.drawRect(skia.Rect.MakeLTRB(24, yy, sw - 24 - (r % 3) * 30, yy + 12), paint((150, 150, 154), 0.8 * u))
            c.drawRect(skia.Rect.MakeLTRB(24, sh - 70, sw - 24, sh - 66), paint((150, 150, 154), 0.7 * u))
            c.drawRect(skia.Rect.MakeLTRB(sw / 2 - 30, -6, sw / 2 + 30, 6), paint((170, 172, 178), u))
            ts = self.stamped.get(idx)
            if ts is not None and t >= ts:
                v = ramp(t, ts, 0.12)
                ss = 1.5 - 0.5 * ease_out_cubic(v)
                c.save()
                c.translate(sw / 2, sh / 2 + 10); c.rotate(-12); c.scale(ss, ss)
                c.drawRect(skia.Rect.MakeLTRB(-sw / 2, -sh / 2 - 10, sw / 2, sh / 2 - 10), paint((196, 30, 30), 0.16 * v))
                c.drawRRect(rrect(-112, -70, 112, 70, 16), paint(RED_INK, 0.95 * v, stroke=12))
                dtext(c, res, F.ZERO_TXT, 0, cap_h(res, "fig", 104) / 2, 104, "fig", paint(RED_INK, 0.95 * v), 0.0, "center")
                c.restore()
            c.restore()


class YearBars(It):
    """Line 3, one scale: the ad's year (gold bar, grows up at t_ad) and what most made (a red sliver 1/120 of it,
    t_most), with a red ring round the sliver so it can be seen."""
    z = 20

    def __init__(self, xa, xb, w, base, h_ad, ratio, t_ad, t_most):
        super().__init__(t_ad, None, None, True)
        self.xa, self.xb, self.w, self.base, self.h_ad, self.ratio, self.t_most = xa, xb, w, base, h_ad, ratio, t_most

    def bounds(self, res):
        return skia.Rect.MakeLTRB(-2000, self.base - self.h_ad - 400, 2000, self.base + 400)

    def cues(self):
        return [("riser", self.t_in, 0.12, {"dur": 0.5}), ("pop", self.t_most, 0.22, {})]

    def draw(self, c, res, t):
        b = self.base
        c.drawRect(skia.Rect.MakeLTRB(-1620, b, 1620, b + 16), paint(INK_D, 0.9))
        u = ease_out_cubic(ramp(t, self.t_in, 0.6))
        h = self.h_ad * u
        x0, x1 = self.xa - self.w / 2, self.xa + self.w / 2
        if h > 1:
            c.drawRect(skia.Rect.MakeLTRB(x0 + 24, b - h + 30, x1 + 24, b + 10), paint((0, 0, 0), 0.4, blur=24))
            c.drawRect(skia.Rect.MakeLTRB(x0, b - h, x1, b), lin(x0, 0, x1, 0, [(196, 132, 22), (255, 214, 96), (236, 170, 40), (176, 112, 14)], [0.0, 0.3, 0.7, 1.0]))
            yy = b - 260
            while yy > b - h + 100:
                c.drawRect(skia.Rect.MakeLTRB(x0, yy, x1, yy + 8), paint((150, 96, 10), 0.5))
                yy -= 260
        v = ramp(t, self.t_most, 0.2)
        if v > 0:
            hb = self.h_ad / self.ratio
            xb0, xb1 = self.xb - self.w / 2, self.xb + self.w / 2
            c.drawRect(skia.Rect.MakeLTRB(xb0, b - hb, xb1, b), paint(RED_INK, v))
            r = ramp(t, self.t_most + 0.15, 0.35)
            if r > 0:
                pth = skia.Path()
                pth.addOval(skia.Rect.MakeLTRB(xb0 - 120, b - 150, xb1 + 120, b + 120))
                from engine import partial_path
                c.drawPath(partial_path(pth, r), paint(RED_INK, 0.9, stroke=22))


class MedianRow(It):
    """Line 11 (on sheet P5): nine figures on pedestals, sorted by what they made (an illustration); the middle one
    ringed in red (MEDIAN), the tall one at the end in gold (the one in the ad)."""
    z = 31

    def __init__(self, x0, x1, base, t_in, t_ring):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.base, self.t_ring = x0, x1, base, t_ring

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.base - 1600, self.x1 + 200, self.base + 200)

    def cues(self):
        return [("marker", self.t_ring, 0.2, {})]

    def draw(self, c, res, t):
        ped = [0, 0, 8, 16, 26, 40, 64, 120, 600]
        n = len(ped)
        pitch = (self.x1 - self.x0) / (n - 1)
        fh = 330
        for i, pd in enumerate(ped):
            u = ramp(t, self.t_in + 0.05 * i, 0.2)
            if u <= 0:
                continue
            x = self.x0 + i * pitch
            top = self.base - pd * u
            if pd > 0:
                c.drawRect(skia.Rect.MakeLTRB(x - 95, top, x + 95, self.base), paint(GOLD_D if i == n - 1 else (120, 116, 110), u))
            rgb = (214, 150, 30) if i == n - 1 else INK_D
            c.drawPath(person_path(x, top, fh, "up" if i == n - 1 else "down"), paint(rgb, u))
        c.drawRect(skia.Rect.MakeLTRB(self.x0 - 160, self.base, self.x1 + 160, self.base + 12), paint(INK_D, 0.9))
        r = ramp(t, self.t_ring, 0.35)
        if r > 0:
            from engine import partial_path
            xm = self.x0 + (n // 2) * pitch
            pth = skia.Path()
            pth.addOval(skia.Rect.MakeLTRB(xm - 190, self.base - ped[n // 2] - fh - 70, xm + 190, self.base + 60))
            c.drawPath(partial_path(pth, r), paint(RED_INK, 0.95, stroke=20))

    def mid_x(self):
        return self.x0 + 4 * (self.x1 - self.x0) / 8

    def top_x(self):
        return self.x1


# ------------------------------------------------------------------ frame furniture
class Band(Item):
    """Bottom (top=False): from y down, the dark field (world-anchored), so the captions and the fixed line sit on
    the same night and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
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
        tile_rect(c, tex(res, "field", 1024), res.view, BOARD.FIELD_W, 0, 0, tinted((120, 120, 130), a=0.55))
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 30), (0, 0, 0, 0), (0, 0, 0, 150)], [0.0, 0.3, 1.0]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed line just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0135, gap=0.022):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([H * self.fs] + [fit(res, s, 0.78 * W, "note", 0.03) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, H * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "note", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.03, "center")
            dtext(c, res, s, x, y, fs, "note", paint((206, 214, 224), 0.92), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ build
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    res0 = doc.res()
    look = dict(board="field.png", bg=BG, grade=(0.99, 1.0, 1.03), grain=0.022, glow=0.34, vignette=0.6, curve=0.22, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.26, zmax=1.6, radius=None):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.66 * FH / z, strength)
        return z

    def lab(*a, **kw):
        it = add(Label(*a, **kw))
        film._labels.append(it)
        return it

    world = NightWorld(dur)
    film.items[film.items.index(film.board)] = world
    film.board = world
    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_ten, t1_most, t1_eighty = W(1, "ten"), W(1, "Most"), W(1, "eighty")
    t2_staff, t2_studied, t2_seventy, t2_multi = W(2, "staff"), W(2, "studied"), W(2, "seventy"), W(2, "multi")
    t3_thousand, t3_less = W(3, "thousand"), W(3, "less")
    t4_eighty, t4_maybe, t4_exp = W(4, "eighty"), W(4, "maybe"), W(4, "expenses")
    t5_seventeen, t5_nothing = W(5, "seventeen"), W(5, "nothing")
    t6_why, t6_real = W(6, "why"), W(6, "real")
    t7_surv, t7_winners, t7_everyone, t7_quit = W(7, "Survivorship"), W(7, "winners"), W(7, "everyone"), W(7, "quit")
    t8_statements, t8_spot, t8_small = W(8, "statements"), W(8, "spotlight"), W(8, "small")
    t9_seven, t9_scams = W(9, "seven"), W(9, "scams")
    t10_new, t10_real, t10_exists = W(10, "New"), W(10, "Real"), W(10, "exists")
    t11_pay, t11_median, t11_exp = W(11, "pay"), W(11, "median"), W(11, "expenses")
    t12_ten, t12_exc, t12_rule = W(12, "ten"), W(12, "exception"), W(12, "rule")

    t_peel = t7_surv - 0.12                                      # the ad's strips peel off
    t_test = L(11) - 0.2                                         # the test is pasted on the bare frame
    t_back = t12_ten - 0.3                                       # the ad is pasted back
    t_back_done = t_back + 0.38 + (NSTRIP - 1) * 0.06
    t_rule = t12_rule - 0.15                                     # the notice stack peels off
    t_exc_off = max(t_rule + 0.2, E(12) + 0.1)

    def moon(t):
        up = ease_in_out(ramp(t, t7_surv - 0.05, 1.0))
        down = ease_in_out(ramp(t, t12_ten - 0.2, max(0.5, E(12) - t12_ten)))
        return up * (1 - down)

    def aim(t):
        return ease_in_out(ramp(t, t8_spot - 0.45, 0.5)) * (1 - ease_in_out(ramp(t, L(9) + 0.4, 0.6)))

    def flare(t):
        return math.sin(math.pi * min(1.0, max(0.0, (t - t6_real + 0.15) / 0.6)))

    # ============================================================ A: the billboard, the crowd
    add(Crowd(moon))
    add(Moon(moon, 1700, -7650, 210))
    rng = np.random.default_rng(1290)
    wk = []
    for i, x in enumerate((-1380, -880, -420, 80, 520, 980, -1150, 300)):
        yb = -3990 - 150 * (i % 3) - float(rng.uniform(0, 60))
        wk.append((float(x + rng.uniform(-60, 60)), yb))
    add(Workers(wk, t10_real - 0.1, L(11) + 0.6, step=0.16))
    add(FaceFrame())
    test = add(Strips("test", make_test, [(t_test, "paste"), (t_back_done + 0.05, "hide")], False, stagger=0.06, z=-41))
    ad = add(Strips("ad", make_ad, [(t_peel, "peel"), (t_back, "paste")], True, stagger=0.07, z=-40))
    credit = "AD MOCK-UP DRAWN FOR THIS FILM \u00b7 BEACH PHOTO: LOST IN THE RP, CC BY 2.0"
    rail = add(Rail(credit))
    rail.away = (L(10) - 0.3, L(11) - 0.1)                       # the small print would be cut by the close-up's edge
    add(Glint(t6_real - 0.2))
    add(Beams(aim, ad, flare))
    add(Catwalk())
    cut = add(Cutout(ad, aim))
    cut.away = (t_test - 0.05, t_back + 0.25)
    tag = add(Tag(F.EXC_TXT, CUT_X - 90, FY1 - 0.6 * CUT_H, 220, t12_exc - 0.05, t_exc_off, rot=-8.0))
    tag.z = -15

    # labels over the valley (line 7) and the crowd close-up (line 10)
    lab(F.SB_FRONT_TXT.replace("THE AD SHOWS ", ""), 470, -5640, 300, "noteb", "gold", align="right",
        t_in=t7_winners - 0.2, t_out=L(9) - 0.1, track=0.04, max_w=2200)
    lab("EVERYONE WHO TRIED", -560, -4600, 380, "noteb", "moon", align="center", t_in=t7_everyone - 0.15, t_out=L(9) - 0.1, track=0.03, max_w=2400)
    lab("AND QUIT", -560, -4180, 380, "noteb", "moon", align="center", t_in=t7_everyone + 0.05, t_out=L(9) - 0.1, track=0.03, max_w=2400)
    lab(F.CROWD_NOTE_TXT, -560, -3930, 150, "note", "moon", rgb=MOON_D, align="center", t_in=t7_everyone + 0.1, t_out=L(9) - 0.1, track=0.06)
    ny = F.NEWYEAR_TXT.split(", ")                               # NEW YEAR, / NEW INCOME PLAN?
    s_ny = min(290.0, 1750 / max(1e-6, tw(res0, ny[1], 1000, "noteb", 0.04)) * 1000)
    lab(ny[0] + ",", -420, -6060, s_ny, "noteb", "moon", align="center", t_in=t10_new - 0.1, t_out=L(11) - 0.35, track=0.04)
    lab(ny[1], -420, -5740, s_ny, "noteb", "moon", align="center", t_in=t10_new + 0.15, t_out=L(11) - 0.35, track=0.04)
    rw = F.REAL_TXT.split(": ")                                  # REAL ONLINE WORK: / YES
    lab(rw[0] + ":", -420, -5250, 300, "head", "warm", align="center", t_in=t10_real - 0.05, t_out=L(11) - 0.35, track=0.02, max_w=1750)
    lab(rw[1], -420, -4700, 560, "head", "warm", align="center", t_in=t10_real + 0.25, t_out=L(11) - 0.35, track=0.04)

    # ============================================================ P: the notice board and its sheets
    add(Panel(PB, lamp=False))
    px0, py0, px1, py1 = PP

    def ptxt(text, x, y, size, font="noteb", style="ink", **kw):
        return Label(text, x, y, size, font, style, **kw)

    # P0: frame 0 (what most made)
    p0 = add(Sheet(PP, -5.0, z=30))
    p0.add(ptxt(F.P_HEAD_TXT, 0, py0 + 390, 235, "noteb", "ink", align="center", track=0.04, max_w=3000))
    s_lt, s_mo = 860.0, 330.0
    w_lt = tw(res0, F.LT_TXT, s_lt, "fig", 0.0)
    w_mo = tw(res0, F.P_UNIT_TXT, s_mo, "head", 0.02)
    kf = min(1.0, 2950 / (w_lt + 110 + w_mo))                   # <$84 A MONTH fits the paper
    s_lt, s_mo, w_lt, w_mo = s_lt * kf, s_mo * kf, w_lt * kf, w_mo * kf
    x_lt = -(w_lt + 110 + w_mo) / 2
    p0.add(ptxt(F.LT_TXT, x_lt, py0 + 1240, s_lt, "fig", "red", track=0.0))
    p0.add(ptxt(F.P_UNIT_TXT, x_lt + w_lt + 110, py0 + 1240, s_mo, "head", "ink", track=0.02))
    p0.add(ptxt(F.P_SRC_TXT, 0, py1 - 150, 170, "note", "mute", align="center", track=0.05, max_w=3000))
    # P1 (line 6): why do they look real?
    p1 = add(Sheet(PP, t6_why - 0.25, t_peel=t_rule, z=31))
    p1.add(ptxt(F.WHY_TXT[0], 0, py0 + 690, 470, "head", "ink", align="center", max_w=3000))
    p1.add(ptxt(F.WHY_TXT[1], 0, py0 + 1300, 520, "head", "red", align="center", max_w=3000))
    # P2 (line 7): survivorship bias
    p2 = add(Sheet(PP, t7_surv - 0.3, t_peel=t_rule, z=32))
    sb = F.SB_TXT.split(" ")
    p2.add(ptxt(sb[0], 0, py0 + 720, 560, "fig", "ink", align="center", max_w=3000))
    p2.add(ptxt(sb[1], 0, py0 + 1380, 560, "fig", "red", align="center", max_w=3000))
    # P3 (line 8): what the statements emphasise
    p3 = add(Sheet(PP, t8_statements - 0.2, t_peel=t_rule, z=33))
    p3.add(ptxt("WHAT THE STATEMENTS EMPHASISE:", 0, py0 + 330, 215, "noteb", "mute", align="center", track=0.04, max_w=3000))
    p3.add(ptxt("HIGH AMOUNTS MADE BY", 0, py0 + 780, 360, "head", "ink", align="center", max_w=3000))
    p3.add(ptxt("A RELATIVELY SMALL NUMBER", 0, py0 + 1200, 360, "head", "red", align="center", max_w=3000))
    p3.add(ptxt(F.EMPH_BY_TXT, 0, py1 - 140, 165, "note", "mute", align="center", track=0.05))
    # P4 (line 9): reported losses
    p4 = add(Sheet(PP, L(9) - 0.15, t_peel=t_rule, z=34))
    p4.add(ptxt(F.LOSS_TXT, 0, py0 + 860, 760, "fig", "red", align="center", t_in=L(9) + 0.1, t_land=t9_seven, max_w=3000, sound="impact"))
    p4.add(ptxt(F.L_HEAD_TXT, 0, py0 + 1180, 280, "head", "ink", align="center", max_w=3000))
    p4.add(ptxt(F.L_SUB_TXT, 0, py0 + 1390, 210, "noteb", "ink", align="center", track=0.04, max_w=3000))
    p4.add(ptxt(F.L_SRC_TXT, 0, py1 - 70, 135, "note", "mute", align="center", track=0.04, max_w=3000))
    # P5 (line 11): the median, as the middle person of a sorted row
    p5 = add(Sheet(PP, t11_median - 0.45, t_peel=t_rule, z=35))
    mr = MedianRow(px0 + 420, px1 - 520, py1 - 300, t11_median - 0.3, t11_median + 0.05)
    p5.add(mr)
    p5.add(ptxt(F.MEDIAN_TXT, mr.mid_x(), py1 - 300 - 26 - 330 - 140, 250, "noteb", "red", align="center", t_in=t11_median + 0.1, track=0.06))
    p5.add(ptxt("IN THE AD", mr.top_x() + 60, py0 + 260, 200, "noteb", "gold_ink", align="right", t_in=t11_median - 0.1, track=0.05))
    p5.add(ptxt(F.MEDIAN_NOTE_TXT, 0, py1 - 110, 150, "note", "mute", align="center", track=0.04, max_w=3000))
    boxF0 = (-1900, FY0 - RAIL - 40, 1900, PB[3] + 40)
    boxP = (-1760, FY1 - 300, 1760, PB[3] + 40)
    boxCrowd = (-1350, -6300, 1950, FY1 - 150)
    boxWide = (-2300, -7700, 2300, -900)

    # ============================================================ the tower and its panels
    gaps = [(PB[3] + 300, SP[1] - 300), (SP[3] + 300, MP[1] - 300), (MP[3] + 300, YP[1] - 300), (YP[3] + 300, TOWER_END)]
    add(Tower(gaps))
    for r in (SP, MP, YP):
        add(Panel(r))

    # S: 70 statements (line 2), 17 stamped $0 (line 5)
    sx0, sy0, sx1, sy1 = SP
    hs = add(Sheet((sx0 + 90, sy0 + 110, sx1 - 90, sy0 + 1250), L(2) - 0.25, z=30))
    s70 = 980
    hs.add(ptxt(F.STATEMENTS_TXT, sx0 + 230, sy0 + 1000, s70, "fig", "ink", t_in=L(2) - 0.05, t_land=t2_seventy, track=0.0, sound="impact"))
    w70 = tw(res0, F.STATEMENTS_TXT, s70, "fig", 0.0)
    hx = sx0 + 230 + w70 + 140
    head = F.S_HEAD_TXT.split(" ")                                # MLM INCOME / DISCLOSURE STATEMENTS
    hs.add(ptxt(" ".join(head[:2]), hx, sy0 + 520, 270, "head", "ink", t_in=L(2) + 0.05, track=0.02, max_w=sx1 - 150 - hx))
    hs.add(ptxt(" ".join(head[2:]), hx, sy0 + 830, 270, "head", "ink", t_in=L(2) + 0.1, track=0.02, max_w=sx1 - 150 - hx))
    hs.add(ptxt(F.S_SUB_TXT, hx, sy0 + 1070, 150, "note", "mute", t_in=t2_staff, track=0.04, max_w=sx1 - 150 - hx))
    cols, rows, cw, chh, cpx, cpy = 10, 7, 262, 330, 325, 395
    gx0 = -((cols - 1) * cpx + cw) / 2
    gy0 = sy0 + 1420
    stamped = [3, 8, 12, 15, 21, 24, 29, 33, 36, 40, 45, 47, 52, 56, 61, 64, 68]
    assert len(stamped) == F.MLMS_MOST_ZERO and len(set(stamped)) == F.MLMS_MOST_ZERO and max(stamped) < F.STATEMENTS
    assert cols * rows == F.STATEMENTS
    add(StatementGrid(gx0, gy0, cols, rows, cw, chh, cpx, cpy, t2_studied - 0.1, t2_seventy - 0.05, stamped, t5_nothing - 0.05,
                      np.random.default_rng(70)))
    lab(F.S_NOTE_TXT, 0, gy0 + (rows - 1) * cpy + chh + 170, 150, "note", "ink", rgb=(52, 40, 26), align="center", t_in=t2_seventy, track=0.06)
    zs = add(Sheet((sx0 + 90, sy0 + 110, sx1 - 90, sy0 + 1250), L(5) - 0.2, border=(RED_INK, 18), z=31))
    s17 = 980
    zs.add(ptxt(F.ZERO_MLMS_TXT, sx0 + 230, sy0 + 1000, s17, "fig", "red", t_in=L(5), t_land=t5_seventeen, track=0.0, sound="impact"))
    w17 = tw(res0, F.ZERO_MLMS_TXT, s17, "fig", 0.0)
    zx = sx0 + 230 + w17 + 150
    zw_ = sx1 - 170 - zx
    zs.add(ptxt(F.Z_SUB_TXT, zx, sy0 + 520, 270, "head", "ink", t_in=L(5) + 0.1, track=0.02, max_w=zw_))
    s_mm = min(340.0, zw_ / max(1e-6, tw(res0, F.Z_HEAD_TXT + " " + F.ZERO_TXT, 1000, "head", 0.02)) * 1000)
    w_mm = tw(res0, F.Z_HEAD_TXT + " ", s_mm, "head", 0.02)
    zs.add(ptxt(F.Z_HEAD_TXT, zx, sy0 + 960, s_mm, "head", "ink", t_in=t5_seventeen + 0.2, track=0.02))
    zs.add(ptxt(F.ZERO_TXT, zx + w_mm, sy0 + 960, s_mm, "head", "red", t_in=t5_seventeen + 0.2, t_land=t5_nothing, track=0.02))
    boxS = (sx0 - 40, sy0 - 330, sx1 + 40, sy1 + 40)

    # M: a month (line 4)
    mx0, my0, mx1, my1 = MP
    ms = add(Sheet((mx0 + 90, my0 + 100, mx1 - 90, my1 - 100), L(4) - 0.3, z=30))
    xl = mx0 + 260
    ms.add(ptxt(F.M_HEAD_TXT, xl, my0 + 560, 300, "noteb", "mute", track=0.08))
    ms.add(ptxt(F.M_EQ_TXT, xl, my0 + 1250, 470, "fig", "ink", t_in=L(4) - 0.05, track=0.0, max_w=3000))
    ms.add(ptxt(F.M_EQ2_TXT, xl, my0 + 1880, 470, "fig", "ink", t_in=L(4) + 0.25, track=0.0, max_w=3000))
    s_un = 340
    w_un = tw(res0, F.M_UNDER_TXT, s_un, "head", 0.02)
    ms.add(ptxt(F.M_UNDER_TXT, xl, my0 + 2900, s_un, "head", "ink", t_in=L(4) + 0.05, track=0.02))
    ms.add(ptxt(F.UNDER_TXT, xl + w_un + 90, my0 + 2900, 840, "fig", "red", t_in=L(4) + 0.05, t_land=t4_eighty, track=0.0, sound="impact"))
    ms.add(ptxt(F.M_EXP_TXT, xl, my0 + 3380, 300, "noteb", "red", t_in=t4_maybe - 0.05, track=0.03, max_w=3000))
    ms.add(ptxt(F.M_SRC_TXT, xl, my1 - 210, 165, "note", "mute", t_in=L(4) + 0.3, track=0.05, max_w=3000))
    boxM = (mx0 - 40, my0 - 330, mx1 + 40, my1 + 40)

    # Y: a year, one scale (line 3)
    yx0, yy0, yx1, yy1 = YP
    base = yy1 - 480
    h_ad = 2950.0
    XA, XB, BW = -900.0, 900.0, 900.0
    lab(F.Y_HEAD_TXT, yx0 + 150, yy0 + 420, 320, "head", "ink", t_in=L(3) - 0.3, track=0.02)
    lab(F.Y_SCALE_TXT, yx1 - 150, yy0 + 420, 180, "noteb", "ink", rgb=(70, 54, 34), align="right", t_in=L(3) - 0.2, track=0.08)
    add(YearBars(XA, XB, BW, base, h_ad, F.RATIO, L(3) - 0.1, t3_thousand))
    lab(F.Y_AD_TXT + " \u00b7 " + F.Y_AD_SUB_TXT, XA, base - h_ad - 470, 230, "noteb", "ink", align="center", t_in=L(3) + 0.2, track=0.04, max_w=1400)
    lab(F.AD_YEAR_TXT, XA, base - h_ad - 110, 380, "fig", "ink", align="center", t_in=L(3) + 0.45, track=0.0, max_w=1400)
    lab(F.Y_MOST_TXT, XB, base - 760, 270, "noteb", "ink", align="center", t_in=L(3) + 0.1, track=0.04)
    lab(F.Y_MOST_PRE_TXT + F.YEAR_MOST_TXT, XB, base - 250, 470, "fig", "red", align="center", t_in=L(3) + 0.1, t_land=t3_thousand, track=0.0, sound="impact", max_w=1350)
    lab(F.Y_RATIO_SUB_TXT, XB, base - h_ad + 520, 220, "noteb", "ink", align="center", t_in=t3_less - 0.1, track=0.04, max_w=1300)
    lab(F.RATIO_TXT, XB, base - h_ad + 1150, 560, "fig", "gold_ink", align="center", t_in=t3_less - 0.05, track=0.0, max_w=1300)
    boxY = (yx0 - 40, yy0 - 330, yx1 + 40, yy1 + 40)

    # ============================================================ camera
    z0 = frame(0.0, *boxF0, rot=-0.1, strength=0.2, light=(0, -4300))
    frame(t1_ten + 0.1, *boxF0, rot=-0.07, k=1.012, strength=0.22, light=(FX0 + 1100, FY0 + 1300))
    frame(t1_eighty, *boxF0, rot=-0.05, k=1.022, strength=0.22, light=(0, -2400))
    frame(E(1) + 0.02, *boxF0, rot=-0.04, k=1.026, strength=0.22, light=(0, -2400))
    frame(L(2) + 0.35, *boxS, rot=0.1, strength=0.24)
    frame(t2_seventy + 0.25, *boxS, rot=0.06, k=1.02, strength=0.24, light=(0, S0 + 900))
    frame(E(2) + 0.05, *boxS, rot=0.04, k=1.028, strength=0.24)
    frame(L(3) + 0.35, *boxY, rot=-0.08, strength=0.24)
    frame(t3_thousand + 0.2, *boxY, rot=-0.05, k=1.02, strength=0.24, light=(XB, base - 700))
    frame(E(3) + 0.05, *boxY, rot=-0.03, k=1.028, strength=0.24, light=(XB, base - 1500))
    frame(L(4) + 0.35, *boxM, rot=0.08, strength=0.24)
    frame(E(4) + 0.05, *boxM, rot=0.05, k=1.025, strength=0.24, light=(0, M0 + 2600))
    frame(L(5) + 0.35, *boxS, rot=-0.08, strength=0.24, light=(0, S0 + 900))
    frame(t5_nothing + 0.2, *boxS, rot=-0.05, k=1.015, strength=0.24)
    frame(E(5) + 0.05, *boxS, rot=-0.03, k=1.022, strength=0.24)
    frame(L(6) + 0.4, *boxF0, rot=0.08, strength=0.22, light=(0, -4300))
    frame(E(6) + 0.02, *boxF0, rot=0.05, k=1.015, strength=0.22, light=(0, -4600))
    frame(t7_surv + 0.1, *boxF0, rot=0.03, k=1.0, strength=0.18, light=(0, -4600))
    frame(t7_winners + 0.05, *boxF0, rot=0.0, k=0.985, strength=0.16, light=(0, -4600))
    frame(t7_everyone + 0.45, *boxWide, rot=-0.05, strength=0.1, radius=1.3 * FH / 0.6, light=(0, -4600))
    frame(E(7) + 0.1, *boxWide, rot=-0.07, k=1.02, strength=0.1, radius=1.3 * FH / 0.6, light=(0, -4600))
    frame(L(8) + 0.45, *boxF0, rot=0.05, strength=0.2, light=(CUT_X - 300, -4500))
    frame(t8_small, *boxF0, rot=0.03, k=1.015, strength=0.2, light=(300, -3400))
    frame(E(8) + 0.02, *boxF0, rot=0.02, k=1.02, strength=0.2, light=(0, -2600))
    frame(L(9) + 0.35, *boxP, rot=-0.08, strength=0.22, light=(0, -2500))
    frame(E(9) + 0.05, *boxP, rot=-0.05, k=1.025, strength=0.22, light=(0, -2500))
    frame(L(10) + 0.4, *boxCrowd, rot=0.08, strength=0.16)
    frame(E(10) + 0.05, *boxCrowd, rot=0.05, k=1.03, strength=0.16)
    frame(L(11) + 0.4, *boxF0, rot=-0.05, strength=0.2, light=(0, -4900))
    frame(t11_median + 0.1, *boxF0, rot=-0.06, k=1.02, strength=0.2, light=(-200, -4900))
    frame(E(11) + 0.05, *boxF0, rot=-0.08, k=1.03, strength=0.2, light=(0, -2600))
    frame(t12_exc + 0.1, *boxF0, rot=-0.1, k=1.018, strength=0.2, light=(FX0 + 1300, -5000))
    t_A = hold0 - 0.06
    frame(t_A, *boxF0, rot=-0.1, strength=0.2, light=(0, -4300))

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t12_exc + 0.5 < t_A < hold[0] - 0.05, ("no room for the loop", t12_exc, t_A, hold[0])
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
    assert t_back_done + 0.1 < hold0 and t_rule + 0.4 + 0.28 < hold0 and t_exc_off + 0.3 < hold0, \
        ("the frame-0 picture is not back before the loop", t_back_done, t_rule, t_exc_off, hold0)
    assert moon(hold0) == 0.0 and aim(hold0) == 0.0

    add(Band(0.655, False))
    add(Band(0.061, True, soft=0.014))
    add(Disclaimer([F.DISCLAIMER_TXT]))

    film.cue("boom", t1_eighty + 0.02, 0.10)
    film.cue("riser", t7_surv - 1.0, 0.12, dur=1.0)
    film.cue("boom", t7_surv + 0.05, 0.16)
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
    film._hits = dict(t0=0.0, l1=E(1) - 0.2, l2=t2_seventy + 0.5, l3=t3_less + 0.4, l4=t4_exp + 0.3, l5=t5_nothing + 0.6,
                      l6=t6_real + 0.3, l7a=t7_winners + 0.2, l7=E(7), l8=t8_small + 0.2, l9=t9_seven + 0.5,
                      l10=E(10) - 0.1, l11=t11_exp + 0.2, l12=t12_exc + 0.4, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(F0=boxF0, P=boxP, S=boxS, M=boxM, Y=boxY, CROWD=boxCrowd, WIDE=boxWide)
    return film
