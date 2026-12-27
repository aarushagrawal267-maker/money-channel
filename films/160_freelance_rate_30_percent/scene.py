"""160: HOW MUCH SHOULD YOU CHARGE FREELANCING? ADD THE HIDDEN 30%.  Vertical Short (1080x1920) on this film's own
world, BLACKLIGHT: a freelancer's matte-black desk at night lit only by a UV lamp, seen from above. White paper glows
ice blue, highlighter ink (green, pink) blazes, and figures printed in invisible ink appear only where the UV beam
passes. Big words in glowing white paint marker (Sofia Sans Extra Condensed), notes in Sofia Sans Semi Condensed,
scrawls in Caveat Brush; fluorescent green = the hidden benefits, pink = what a freelancer must cover.

  TRUE SCALE  one paper note = $1. One hour worked = 47.39 notes in rows of five (a gap every $10): 33.17 printed
              (wages), 14.22 blank slips whose invisible ink glows green under the UV beam (benefits, 30%). The
              freelancer's rate: the same 47.39 all lit, plus 15.80 pink notes for the unbilled hours = 63.19
              (an EXAMPLE: 1 hour in 4 unbilled). Partial notes are cut to their share (0.17, 0.39, 0.19 of a note).
  FIGURES     every figure comes from facts.py; a figure appears whole on its spoken word (a dim placeholder before
              it), never rolling, never typed on.
  Layout (x right, y down, world px):
      HOOK      question, 30%, a row of ten notes (x 0, y -3300..450)                     1, 2, 13 (loop)
      HOUR      one hour worked: 47.39 notes, wages / benefits, tags (x 0, y 1450..6500)  3-7
      SE TAX    the torn slip, 15.3% (x BX, y 7600..10300)                                 8
      DAY       the timesheet (x BX, y 4700..7100)                                         9
      TAGS      $33/HR != $33/HR (x BX, y 2300..4300)                                      10
      RATE      the freelancer's notes: 47.39 + 15.80 = 63.19 (x BX, y -3400..2000)        11-12
Camera: HOOK (frame 0) -> down to HOUR -> diagonal to SE TAX -> up DAY -> up TAGS -> up RATE -> left to the frame-0
key; the last 0.6 s hold it frame by frame (handheld wobble cancelled). Everything in the frame-0 view is static at
the end, so the last frame is the first. Resting frames keep lettering between 8.5 % and 63.5 % of the height and
6 % and 86.5 % of the width; Band redraws the plain desk below 65.5 % and a dark fade above 6.1 %.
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
BG = (4, 3, 8)
DIM = (2, 1, 5)
INKW = (238, 241, 255)            # white paint marker (fluoresces blue-white)
GLOWW = (128, 140, 255)           # its halo
UVG = (176, 255, 58)              # fluorescent green: the hidden benefits
UVG_T = (196, 255, 110)
UVP = (255, 66, 172)              # fluorescent pink: what a freelancer must cover
UVP_T = (255, 140, 206)
UVV = (118, 62, 255)              # the UV lamp's light
MUTE = (176, 180, 214)            # small notes
GHOSTC = (92, 94, 124)            # placeholders
PAPER = (214, 222, 252)           # paper under UV
PAPER_D = (40, 40, 58)            # blank slip (no brightener: dark under UV)
INKD = (30, 26, 76)               # printed ink on paper (deep indigo)
COOL = (92, 104, 170)             # the desk lamp's cool spill

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.635
LEFT_F, RIGHT_F = 0.068, 0.865

LOOP = None

# ------------------------------------------------------------------ font metrics without a renderer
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


def tile_rect(c, img, rect, tw_, p=None):
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles, never an image shader)."""
    th_ = tw_ * img.height() / img.width()
    if p is None:
        p = skia.Paint()
    p.setAntiAlias(False)
    x0 = math.floor(rect.left() / tw_) * tw_
    y0 = math.floor(rect.top() / th_) * th_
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


def add_glow(c, x, y, r, rgb, a, sy=1.0, sx=1.0):
    if a <= 0.005:
        return
    p = rad(0, 0, r, [(rgb[0], rgb[1], rgb[2], int(255 * min(1.0, a))), (rgb[0], rgb[1], rgb[2], int(90 * min(1.0, a))),
                      (rgb[0], rgb[1], rgb[2], 0)], [0.0, 0.4, 1.0])
    p.setBlendMode(skia.BlendMode.kScreen)
    c.save(); c.translate(x, y); c.scale(sx, sy)
    c.drawCircle(0, 0, r, p)
    c.restore()


def tinted(rgb, a):
    p = skia.Paint(AntiAlias=True)
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kSrcIn))
    p.setAlphaf(max(0.0, min(1.0, a)))
    return p


def alpha_paint(a):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    return p


def screen(rgb, a, blur=None, stroke=None):
    p = paint(rgb, a, blur=blur, stroke=stroke) if (blur or stroke) else paint(rgb, a)
    p.setBlendMode(skia.BlendMode.kScreen)
    return p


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


def keyed(keys, t, ease=True):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t < t1:
            if t1 - t0 <= 1e-6:
                return v1
            u = (t - t0) / (t1 - t0)
            return v0 + (v1 - v0) * (ease_in_out(u) if ease else u)
    return keys[-1][1]


def mix(a, b, u):
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))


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


# ------------------------------------------------------------------ the desk
def desk_base(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "desk", 1024), v, BOARD.DESK_W)


class Desk(Item):
    """The board: the matte-black desk mat edge to edge."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        desk_base(c, res, res.view)


class Lights(Item):
    """Light pools on the desk (additive): the cool desk-lamp spill and the UV lamp's violet. Each pool:
    (keys_xy, r, rgb, amp, sy, keys_a) with keys_xy [(t, x, y)] (moves) and keys_a [(t, a)]."""
    z = -90

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools

    def draw(self, c, res, t):
        for (kxy, r, rgb, amp, sy, ka) in self.pools:
            k = keyed(ka, t)
            if k <= 0.01:
                continue
            x = keyed([(a, b) for a, b, _ in kxy], t)
            y = keyed([(a, cc) for a, _, cc in kxy], t)
            add_glow(c, x, y, r, rgb, amp * k, sy)


class Props(Item):
    """Set dressing: the UV torch (with its violet lens glow and a faint beam), a highlighter, pencils."""
    z = -70

    def __init__(self, things):
        super().__init__(-5.0, None, None, False)
        self.things = things                     # [(sprite, cx, cy, w, h, rot, beam)]
        xs = [x for _, x, _, _, _, _, _ in things]
        ys = [y for _, _, y, _, _, _, _ in things]
        self.box = skia.Rect.MakeLTRB(min(xs) - 3000, min(ys) - 3000, max(xs) + 3000, max(ys) + 3000)

    def bounds(self, res):
        return self.box

    def draw(self, c, res, t):
        v = res.view
        for (name, x, y, w, h, rot, beam) in self.things:
            r = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
            if not skia.Rect.Intersects(r.makeOutset(max(w, 2500), max(w, 2500)), v):
                continue
            c.save(); c.translate(x, y); c.rotate(rot); c.translate(-x, -y)
            if beam:                                             # the UV beam: a soft violet cone off the lens
                L_, spread = beam
                p = skia.Path()
                x1 = x + w / 2
                p.moveTo(x1, y - h * 0.38); p.lineTo(x1 + L_, y - spread); p.lineTo(x1 + L_, y + spread)
                p.lineTo(x1, y + h * 0.38); p.close()
                bp = lin(x1, y, x1 + L_, y, [(UVV[0], UVV[1], UVV[2], 70), (UVV[0], UVV[1], UVV[2], 22),
                                             (UVV[0], UVV[1], UVV[2], 0)], [0.0, 0.55, 1.0])
                bp.setBlendMode(skia.BlendMode.kScreen)
                bp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60))
                c.drawPath(p, bp)
            c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(30, 46).makeOutset(w * 0.06, h * 0.25), SAMPLING,
                            alpha_paint(0.85))
            c.drawImageRect(tex(res, name, 1024), r, SAMPLING, skia.Paint(AntiAlias=True))
            if beam:
                add_glow(c, x + w / 2, y, h * 1.1, UVV, 0.55, 1.4)
            c.restore()


# ------------------------------------------------------------------ the notes (the true-scale field)
class Notes(It):
    """Paper notes, $1 each, in rows of `cols`, a wider gap every two rows. segs: [(lo, hi, kind)] with kind
    print (white paper, indigo ink: wages), inv (a blank dark slip whose invisible ink glows green where the UV beam
    is: benefits) or pink (dark slip, pink fluorescent ink). A note cut by a segment edge is drawn as two pieces
    with a small cut between them; the last note is cut to its share.
    appear: rows of print/inv notes pop in from t_sweep over sweep_dur; pink notes from t_pink over pink_dur.
    uv: [(t_on, t_off, sweep)] windows when the beam lights the invisible ink, row by row over `sweep` s."""
    z = -30

    def __init__(self, x0, y0, segs, t_sweep, sweep_dur, t_pink=None, pink_dur=0.5, uv=(), cols=5, nw=380.0,
                 nh=164.0, px=420.0, py=200.0, gap2=60.0, t_out=None, away=None, sound=True, pulses=()):
        super().__init__(t_sweep, t_out, None, sound)
        self.pulses = pulses
        self.x0, self.y0, self.segs, self.cols = x0, y0, segs, cols
        self.nw, self.nh, self.px, self.py, self.gap2 = nw, nh, px, py, gap2
        self.t_sweep, self.sweep_dur, self.t_pink, self.pink_dur, self.uv, self.away = \
            t_sweep, sweep_dur, t_pink, pink_dur, list(uv), away
        self.n = max(hi for _, hi, _ in segs)
        self.pieces = []
        for (lo, hi, kind) in segs:
            i = int(math.floor(lo))
            while i < hi - 1e-9:
                f0, f1 = max(0.0, lo - i), min(1.0, hi - i)
                if f1 - f0 > 1e-6:
                    self.pieces.append((i, f0, f1, kind))
                i += 1
        base = [hi for lo, hi, k in segs if k != "pink"]
        self.rows_base = int(math.ceil(max(base) / cols)) if base else 0
        pinks = [(lo, hi) for lo, hi, k in segs if k == "pink"]
        self.pink_rows = (int(math.floor(pinks[0][0] / cols)), int(math.ceil(pinks[-1][1] / cols))) if pinks else (0, 0)

    def row_top(self, r):
        return self.y0 + r * self.py + (r // 2) * self.gap2

    def xy(self, i):
        r, k = i // self.cols, i % self.cols
        return self.x0 + k * self.px, self.row_top(r)

    def right(self):
        return self.x0 + (self.cols - 1) * self.px + self.nw

    def bottom(self, upto=None):
        n = self.n if upto is None else upto
        return self.row_top(int(math.ceil(n / self.cols)) - 1) + self.nh

    def rect(self):
        return self.x0, self.y0, self.right(), self.bottom()

    def bounds(self, res):
        x0, y0, x1, y1 = self.rect()
        return skia.Rect.MakeLTRB(x0 - 400, y0 - 400, x1 + 400, y1 + 400)

    def t_app(self, i, kind):
        r, k = i // self.cols, i % self.cols
        if kind == "pink":
            r0, r1 = self.pink_rows
            return self.t_pink + self.pink_dur * (r - r0) / max(1, r1 - r0) + 0.03 * k
        return self.t_sweep + self.sweep_dur * r / max(1, self.rows_base) + 0.025 * k

    def ink(self, t, i):
        r = i // self.cols
        k = 0.0
        for (t_on, t_off, sweep) in self.uv:
            r0 = min((p[0] // self.cols for p in self.pieces if p[3] == "inv"), default=0)
            r1 = max((p[0] // self.cols for p in self.pieces if p[3] == "inv"), default=0)
            u = (r - r0) / max(1, r1 - r0)
            on = ramp(t, t_on + sweep * u, 0.14)
            off = 1 - ramp(t, t_off + sweep * u, 0.22) if t_off is not None else 1.0
            k = max(k, on * off)
        return k

    def cues(self):
        out = []
        if self.t_sweep > 0:
            out.append(("ticks", self.t_sweep, 0.05, {}))
        if self.t_pink is not None and self.t_pink > 0:
            for k in range(6):
                out.append(("drop", self.t_pink + 0.09 * k, 0.03, {}))
        return out

    def draw(self, c, res, t):
        a_all = self.fade(t)
        if a_all <= 0.01:
            return
        v = res.view
        sh = tex(res, "rshadow", 256)
        gl = tex(res, "rglow", 256)
        pap = tex(res, "paper", 256)
        nw, nh = self.nw, self.nh
        fnt = res.font("big", nh * 0.56)
        fsm = res.font("noteb", nh * 0.2)
        for (i, f0, f1, kind) in self.pieces:
            x, y = self.xy(i)
            if x + nw < v.left() or x > v.right() or y + nh < v.top() or y > v.bottom():
                continue
            ta = self.t_app(i, kind)
            if t < ta:
                continue
            u = ramp(t, ta, 0.18)
            s = 0.6 + 0.4 * ease_out_back(u, 2.0) if u < 1 else 1.0
            a = a_all * min(1.0, u * 1.8)
            cut = 9.0
            cx0 = x + nw * f0 + (cut if f0 > 0 else 0.0)
            cx1 = x + nw * f1 - (cut if f1 < 1 else 0.0)
            cxm, cym = x + nw / 2, y + nh / 2
            c.save()
            c.translate(cxm, cym); c.scale(s, s); c.translate(-cxm, -cym)
            clip = skia.Rect.MakeLTRB(cx0, y - 60, cx1, y + nh + 60)
            body = skia.Rect.MakeLTRB(cx0, y, cx1, y + nh)
            rr = skia.RRect.MakeRectXY(body, 12, 12)
            c.drawImageRect(sh, body.makeOffset(10, 16).makeOutset(26, 22), SAMPLING, alpha_paint(0.8 * a))
            if kind == "print":
                ink_rgb, k_ink = INKD, 1.0
                c.drawRRect(rr, paint(PAPER, a))
                mp = alpha_paint(0.5 * a); mp.setBlendMode(skia.BlendMode.kMultiply)
                c.save(); c.clipRRect(rr, True)
                c.drawImageRect(pap, skia.Rect.MakeXYWH(x - (i % 3) * 40, y - (i % 2) * 30, nw * 1.4, nw * 1.4),
                                SAMPLING, mp)
                c.restore()
            else:
                lit = self.ink(t, i) if kind == "inv" else 1.0
                tint = UVG if kind == "inv" else UVP
                ink_rgb, k_ink = tint, lit
                fl = max([bump(t, tp, 0.06, 0.7) for tp in self.pulses] + [0.0])
                if lit > 0.01:
                    c.drawImageRect(gl, body.makeOutset(70, 56), SAMPLING, tinted(tint, (0.30 + 0.5 * fl) * lit * a))
                c.drawRRect(rr, paint(mix(PAPER_D, mix(PAPER_D, tint, 0.20), lit), a))
                c.drawRRect(rr, paint((150, 150, 190), 0.30 * a, stroke=4))
            if k_ink > 0.01:
                c.save(); c.clipRect(clip)
                ia = a * k_ink
                inner = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 13, y + 13, nw - 26, nh - 26), 7, 7)
                c.drawRRect(inner, paint(ink_rgb, 0.85 * ia, stroke=5))
                c.drawOval(skia.Rect.MakeXYWH(cxm - nw * 0.17, cym - nh * 0.33, nw * 0.34, nh * 0.66),
                           paint(ink_rgb, 0.55 * ia, stroke=4))
                if kind != "print":
                    gp = paint(ink_rgb, 0.55 * ia, blur=10)
                    gp.setBlendMode(skia.BlendMode.kScreen)
                    c.drawString("$1", cxm - mw("$1", nh * 0.56, "big") / 2, cym + mcap("big", nh * 0.56) / 2, fnt, gp)
                c.drawString("$1", cxm - mw("$1", nh * 0.56, "big") / 2, cym + mcap("big", nh * 0.56) / 2, fnt,
                             paint(ink_rgb, ia))
                c.drawString("1", x + 26, y + 26 + mcap("noteb", nh * 0.2), fsm, paint(ink_rgb, 0.9 * ia))
                c.drawString("1", x + nw - 26 - mw("1", nh * 0.2, "noteb"), y + nh - 26, fsm, paint(ink_rgb, 0.9 * ia))
                c.restore()
            c.restore()


def region_path(field, lo, hi, pad=24.0):
    """Outline (closed path) round notes lo..hi of a field in reading order, at true scale: it follows the cut
    through a partial note (inside the cut's gap) and steps round partial first and last rows."""
    cols, px, nw, nh = field.cols, field.px, field.nw, field.nh
    r0 = int(math.floor(lo / cols + 1e-9)); c0 = lo - r0 * cols
    r1 = int(math.ceil(hi / cols - 1e-9)) - 1; c1 = hi - r1 * cols
    top = lambda r: field.row_top(r) - pad                       # noqa: E731
    bot = lambda r: field.row_top(r) + nh + pad                  # noqa: E731
    ym = lambda r: (field.row_top(r) + nh + field.row_top(r + 1)) / 2     # noqa: E731

    def xs(cp):                                                  # a region starting at column position cp
        j = int(math.floor(cp + 1e-9)); f = cp - j
        return field.x0 + j * px - pad if f < 1e-6 else field.x0 + j * px + f * nw + 3.0

    def xe(cp):                                                  # a region ending at column position cp
        j = int(math.floor(cp + 1e-9)); f = cp - j
        return field.x0 + (j - 1) * px + nw + pad if f < 1e-6 else field.x0 + j * px + f * nw - 3.0
    L_, R_ = field.x0 - pad, field.right() + pad
    p = skia.Path()
    if r0 == r1:
        p.addRect(skia.Rect.MakeLTRB(xs(c0), top(r0), xe(c1), bot(r0)))
        return p
    p.moveTo(xs(c0), top(r0)); p.lineTo(R_, top(r0))
    if c1 >= cols - 1e-6:
        p.lineTo(R_, bot(r1))
    else:
        p.lineTo(R_, ym(r1 - 1)); p.lineTo(xe(c1), ym(r1 - 1)); p.lineTo(xe(c1), bot(r1))
    p.lineTo(L_, bot(r1))
    if c0 < 1e-6:
        p.lineTo(L_, top(r0))
    else:
        p.lineTo(L_, ym(r0)); p.lineTo(xs(c0), ym(r0))
    p.close()
    return p


# ------------------------------------------------------------------ type
class Ink(It):
    """Glowing type on the black desk (Sofia Sans): white paint marker by default, fluorescent green / pink for
    figures. (x, y) = anchor (align) and BASELINE. land = t: from t_in a dim placeholder ph (if given) until t, then
    the text with a flash and a small press; appear: 'rise', 'wipe' or 'type' (digit-free text only). pulses: flash
    times."""
    z = 70

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=INKW, glow=GLOWW, font="big", align="center", track=0.01,
                 land=None, ph=None, appear="rise", dur=0.35, max_w=None, t_out=None, away=None, sound=True,
                 gain=0.08, z=None, alpha=1.0, pulses=(), dim=None):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.rgb, self.glow, self.font = text, x, y, size, rgb, glow, font
        self.align, self.track, self.land, self.ph, self.appear, self.dur = align, track, land, ph, appear, dur
        self.max_w, self.away, self.gain, self.alpha, self.pulses, self.dim = max_w, away, gain, alpha, pulses, dim
        if appear in ("wipe", "type") and t_in > 0 and land is None:
            assert not any(ch.isdigit() for ch in text), "figures land whole, never wiped or typed on"

    def sz(self):
        s = self.size
        if self.max_w:
            s = min(s, min(fit(x, self.max_w, self.font, self.track) for x in [self.text] + ([self.ph] if self.ph else [])))
        return s

    def width(self):
        return mw(self.text, self.sz(), self.font, self.track)

    def wbox(self):
        s = self.sz()
        w = max(mw(x, s, self.font, self.track) for x in [self.text] + ([self.ph] if self.ph else []))
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        return x0, self.y - mcap(self.font, s) * 1.05, x0 + w, self.y + s * 0.22

    def bounds(self, res):
        x0, y0, x1, y1 = self.wbox()
        m = self.size * 0.5 + 150
        return skia.Rect.MakeLTRB(x0 - m, y0 - m, x1 + m, y1 + m)

    def cues(self):
        if self.land is not None and self.land > 0:
            return [("pop", self.land, self.gain + 0.04, {})]
        if self.t_in > 0:
            return [("slide" if self.appear == "wipe" else "click" if self.appear == "type" else "pop", self.t_in,
                     self.gain, {})]
        return []

    def draw(self, c, res, t):
        a = self.fade(t) * self.alpha
        if self.dim:
            a *= 1 - (1 - self.dim[2]) * ramp(t, self.dim[0], 0.35) * (1 - ramp(t, self.dim[1], 0.35))
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        text, is_ph, t_land = self.text, False, None
        if self.land is not None:
            if t < self.land:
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
        clip = None
        if self.t_in > 0 and t_land is None and not is_ph:
            if self.appear == "type":
                n = int(len(text) * ramp(t, self.t_in, self.dur) + 0.999)
                text = text[:n]
                if not text:
                    return
            elif self.appear == "wipe":
                u = ease_out_cubic(ramp(t, self.t_in, self.dur))
                if u < 1.0:
                    clip = skia.Rect.MakeLTRB(x0 - 60, y - cap * 1.5, x0 - 60 + (w_full + 120) * u, y + s * 0.4)
            else:
                a *= ramp(t, self.t_in, 0.2)
                y += (1 - ease_out_cubic(ramp(t, self.t_in, 0.3))) * s * 0.2
        elif is_ph and self.t_in > 0:
            a *= ramp(t, self.t_in, 0.2)
        sc, flash = 1.0, 0.0
        if t_land is not None and t < t_land + 0.5:
            sc = pop_scale(t, t_land, 0.24, 0.09)
            flash = bump(t, t_land, 0.03, 0.35)
            a *= ramp(t, t_land, 0.04)
        for tp in self.pulses:
            flash = max(flash, 0.8 * bump(t, tp, 0.05, 0.6))
        c.save()
        if clip is not None:
            c.clipRect(clip)
        if sc != 1.0:
            cx_, cy_ = x0 + w_full / 2, y - cap / 2
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        if is_ph:
            dtext(c, res, text, x0, y, s, self.font, paint(GHOSTC, 0.5 * a), self.track)
        else:
            dtext(c, res, text, x0, y, s, self.font, paint((0, 0, 0), 0.75 * a, blur=s * 0.05), self.track)
            if self.glow:
                dtext(c, res, text, x0, y, s, self.font, screen(self.glow, (0.42 + 0.3 * flash) * a, blur=s * 0.11),
                      self.track)
                dtext(c, res, text, x0, y, s, self.font, screen(self.glow, 0.35 * a, blur=s * 0.035), self.track)
            dtext(c, res, text, x0, y, s, self.font, paint(self.rgb, 0.98 * a), self.track)
            if flash > 0.01:
                dtext(c, res, text, x0, y, s, self.font, screen((255, 255, 255), 0.55 * flash * a), self.track)
        c.restore()


class Note(It):
    """Small clean type (sources, notes): Sofia Sans Semi Condensed, fades in."""
    z = 70

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=MUTE, font="note", align="center", track=0.02, max_w=None,
                 t_out=None, away=None, z=None, glow=None):
        super().__init__(t_in, t_out, z, False)
        self.text, self.x, self.y, self.size, self.rgb, self.font = text, x, y, size, rgb, font
        self.align, self.track, self.max_w, self.away, self.glow = align, track, max_w, away, glow

    def sz(self):
        return min(self.size, fit(self.text, self.max_w, self.font, self.track)) if self.max_w else self.size

    def width(self):
        return mw(self.text, self.sz(), self.font, self.track)

    def bounds(self, res):
        w = self.width()
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        return skia.Rect.MakeLTRB(x0 - 300, self.y - self.size * 1.5, x0 + w + 300, self.y + self.size)

    def draw(self, c, res, t):
        a = self.fade(t) * (ramp(t, self.t_in, 0.25) if self.t_in > 0 else 1.0)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        s = self.sz()
        dtext(c, res, self.text, self.x, self.y, s, self.font, paint((0, 0, 0), 0.8 * a, blur=s * 0.12), self.track,
              self.align)
        if self.glow:
            dtext(c, res, self.text, self.x, self.y, s, self.font, screen(self.glow, 0.35 * a, blur=s * 0.12),
                  self.track, self.align)
        dtext(c, res, self.text, self.x, self.y, s, self.font, paint(self.rgb, a), self.track, self.align)


class Tag(It):
    """A label: glowing paper tape with indigo ink (kind 'paper'), or fluorescent tape (green / pink) with dark ink.
    (x, y) = anchor (align) and TOP. Sticks on at t_in (a small rotate-in); figures show once it has landed.
    strike = t: a pink marker line through it."""
    z = 72

    def __init__(self, text, x, y, size, t_in=-5.0, align="center", rot=0.0, kind="paper", font="noteb", t_out=None,
                 away=None, sound=True, z=None, max_w=None, strike=None, w=None):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.align, self.rot = text, x, y, size, align, rot
        self.kind, self.font, self.away, self.max_w, self.strike, self.w = kind, font, away, max_w, strike, w

    def sz(self):
        if self.max_w:
            return min(self.size, fit(self.text, self.max_w - 1.1 * self.size, self.font, 0.03))
        return self.size

    def rect(self):
        s = self.sz()
        w = self.w or (mw(self.text, s, self.font, 0.03) + 1.1 * s)
        h = s * 1.7
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        return x0, self.y, x0 + w, self.y + h

    def bounds(self, res):
        x0, y0, x1, y1 = self.rect()
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 300)

    def cues(self):
        out = [("click", self.t_in, 0.07, {})] if self.t_in > 0 else []
        if self.strike:
            out.append(("snip", self.strike, 0.06, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        x0, y0, x1, y1 = self.rect()
        u = ease_out_back(ramp(t, self.t_in, 0.2), 1.6) if self.t_in > 0 else 1.0
        a *= min(1.0, ramp(t, self.t_in, 0.08) if self.t_in > 0 else 1.0)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        s = self.sz()
        fill, ink = {"paper": (PAPER, INKD), "green": (UVG, (18, 46, 6)), "pink": (UVP, (60, 0, 34))}[self.kind]
        c.save()
        c.translate(cx, cy); c.rotate(self.rot + (1 - u) * 6); sc = 0.85 + 0.15 * u; c.scale(sc, sc); c.translate(-cx, -cy)
        body = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.drawImageRect(tex(res, "rshadow", 256), body.makeOffset(12, 20).makeOutset(30, 26), SAMPLING,
                        alpha_paint(0.85 * a))
        if self.kind != "paper":
            c.drawImageRect(tex(res, "rglow", 256), body.makeOutset(80, 60), SAMPLING, tinted(fill, 0.28 * a))
        rr = skia.RRect.MakeRectXY(body, s * 0.1, s * 0.1)
        c.drawRRect(rr, paint(fill, a))
        mp = alpha_paint(0.35 * a); mp.setBlendMode(skia.BlendMode.kMultiply)
        c.save(); c.clipRRect(rr, True)
        c.drawImageRect(tex(res, "paper", 256), skia.Rect.MakeXYWH(x0, y0, max(x1 - x0, y1 - y0), max(x1 - x0, y1 - y0)),
                        SAMPLING, mp)
        c.restore()
        has_digit = any(ch.isdigit() for ch in self.text)
        ta = a * (ramp(t, self.t_in + 0.16, 0.06) if (has_digit and self.t_in > 0) else 1.0)
        if ta > 0.01:
            dtext(c, res, self.text, cx, cy + mcap(self.font, s) / 2, s, self.font, paint(ink, 0.95 * ta), 0.03, "center")
        if self.strike and t >= self.strike:
            k = ease_in_out(ramp(t, self.strike, 0.18))
            sy_ = cy + s * 0.05
            pth = skia.Path(); pth.moveTo(x0 - 40, sy_ + 18); pth.lineTo(x0 - 40 + (x1 - x0 + 80) * k, sy_ - 18)
            c.drawPath(pth, screen(UVP, 0.6 * a, blur=16, stroke=s * 0.26))
            c.drawPath(pth, paint(UVP, a, stroke=s * 0.16))
        c.restore()


class Stroke(It):
    """A pen stroke that draws on along a path: highlighter swipes (wide, translucent), marker outlines, the
    not-equal sign, scrawls. kind 'marker' (bright line with a glow) or 'hilite' (a wide translucent swipe)."""
    z = 74

    def __init__(self, path, t_in, dur=0.35, w=26.0, rgb=UVP, kind="marker", dash=None, t_out=None, away=None,
                 sound="marker", gain=0.07, z=None):
        super().__init__(t_in, t_out, z if z is not None else (66 if kind == "hilite" else None), bool(sound))
        self.path, self.dur, self.w, self.rgb, self.kind, self.dash, self.away = path, dur, w, rgb, kind, dash, away
        self.snd, self.gain = sound, gain
        self.box = path.computeTightBounds().makeOutset(400, 400)

    def bounds(self, res):
        return self.box

    def cues(self):
        return [(self.snd, self.t_in, self.gain, {})] if (self.snd and self.t_in > 0) else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        u = ease_in_out(ramp(t, self.t_in, self.dur)) if self.t_in > 0 else 1.0
        if u <= 0.002:
            return
        q = partial_path(self.path, u)
        if self.kind == "hilite":
            p = paint(self.rgb, 0.42 * a, stroke=self.w)
            p.setStrokeCap(skia.Paint.kSquare_Cap)
            p.setBlendMode(skia.BlendMode.kScreen)
            c.drawPath(q, p)
            c.drawPath(q, screen(self.rgb, 0.22 * a, blur=self.w * 0.4, stroke=self.w * 1.2))
            return
        ps = [screen(self.rgb, 0.5 * a, blur=self.w * 0.8, stroke=self.w * 1.8), paint(self.rgb, 0.96 * a, stroke=self.w),
              screen((255, 255, 255), 0.25 * a, stroke=self.w * 0.3)]
        for pp in ps:
            pp.setStrokeCap(skia.Paint.kRound_Cap); pp.setStrokeJoin(skia.Paint.kRound_Join)
            if self.dash:
                pp.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
            c.drawPath(q, pp)


def line_path(pts, bend=0.0):
    p = skia.Path()
    p.moveTo(*pts[0])
    if len(pts) == 2 and bend:
        (x0, y0), (x1, y1) = pts
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        nx, ny = -(y1 - y0), (x1 - x0)
        p.quadTo(mx + nx * bend, my + ny * bend, x1, y1)
    else:
        for q in pts[1:]:
            p.lineTo(*q)
    return p


class Scrawl(It):
    """Words written in fluorescent marker (Caveat Brush) that write on left to right, slightly rotated."""
    z = 76

    def __init__(self, text, x, y, size, t_in, rgb=UVP, rot=-5.0, dur=0.45, t_out=None, away=None, sound=True,
                 font="mark"):
        super().__init__(t_in, t_out, None, sound)
        self.text, self.x, self.y, self.size, self.rgb, self.rot, self.dur, self.away, self.font = \
            text, x, y, size, rgb, rot, dur, away, font

    def bounds(self, res):
        w = mw(self.text, self.size, self.font)
        return skia.Rect.MakeLTRB(self.x - w / 2 - 500, self.y - self.size * 1.5, self.x + w / 2 + 500, self.y + self.size)

    def cues(self):
        return [("marker", self.t_in, 0.08, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        s = self.size
        w = mw(self.text, s, self.font)
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        c.clipRect(skia.Rect.MakeLTRB(-w / 2 - 80, -s * 1.4, -w / 2 - 80 + (w + 160) * u, s * 0.6))
        dtext(c, res, self.text, -w / 2, 0, s, self.font, paint((0, 0, 0), 0.95 * a, blur=s * 0.12))
        dtext(c, res, self.text, -w / 2, 0, s, self.font, paint((6, 2, 10), 0.9 * a, stroke=s * 0.07))
        dtext(c, res, self.text, -w / 2, 0, s, self.font, screen(self.rgb, 0.55 * a, blur=s * 0.1))
        dtext(c, res, self.text, -w / 2, 0, s, self.font, paint(self.rgb, a))
        c.restore()


class Slip(It):
    """The torn slip of the self-employment tax: two halves of one paper slip with a zigzag tear. The right half
    (EMPLOYER'S HALF) starts `gap` world px away and slides in to join the left (YOUR HALF) between t_join and
    t_join + dur. (x, y) = centre of the joined slip."""
    z = 60

    def __init__(self, x, y, w, h, left, right, t_in, t_join, gap=900.0, dur=0.45, size=170.0, t_out=None, away=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.w, self.h, self.left, self.right = x, y, w, h, left, right
        self.t_join, self.gap, self.dur, self.size, self.away = t_join, gap, dur, size, away

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 600, self.y - self.h, self.x + self.w / 2 + self.gap + 600,
                                  self.y + self.h)

    def cues(self):
        return [("pop", self.t_in, 0.06, {}), ("slide", self.t_join, 0.08, {}), ("click", self.t_join + self.dur, 0.07, {})]

    def _half(self, side):
        w, h = self.w / 2, self.h
        x0 = self.x - self.w / 2 if side == 0 else self.x
        y0 = self.y - h / 2
        n = 9
        p = skia.Path()
        if side == 0:
            p.moveTo(x0, y0); p.lineTo(x0 + w, y0)
            for k in range(1, n + 1):
                p.lineTo(x0 + w + (-28 if k % 2 else 0), y0 + h * k / n)
            p.lineTo(x0, y0 + h); p.close()
        else:
            p.moveTo(x0 + w, y0); p.lineTo(x0, y0)
            for k in range(1, n + 1):
                p.lineTo(x0 + (-28 if k % 2 else 0) + 6, y0 + h * k / n)
            p.lineTo(x0 + w, y0 + h); p.close()
        return p

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        a *= ramp(t, self.t_in, 0.2) if self.t_in > 0 else 1.0
        off = self.gap * (1 - ease_in_out(ramp(t, self.t_join, self.dur)))
        for side, label in ((0, self.left), (1, self.right)):
            p = self._half(side)
            dx = off if side == 1 else 0.0
            c.save(); c.translate(dx, 0)
            if side == 1:
                c.rotate(-2.0 * off / self.gap)
            b = p.computeTightBounds()
            c.drawImageRect(tex(res, "rshadow", 256), b.makeOffset(14, 22).makeOutset(36, 30), SAMPLING,
                            alpha_paint(0.85 * a))
            c.drawPath(p, paint(PAPER, a))
            mp = alpha_paint(0.4 * a); mp.setBlendMode(skia.BlendMode.kMultiply)
            c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
            c.drawImageRect(tex(res, "paper", 256), skia.Rect.MakeXYWH(b.left(), b.top(), b.width(), b.width()), SAMPLING, mp)
            c.restore()
            cx = b.centerX() + (-14 if side == 0 else 14)
            s = min(self.size, fit(label, b.width() - 220, "noteb", 0.03))
            dtext(c, res, label, cx, self.y + mcap("noteb", s) / 2, s, "noteb", paint(INKD, 0.95 * a), 0.03, "center")
            c.restore()


class Timesheet(It):
    """A workday as a strip of hour rows (paper strips), the unpaid ones dark slips with pink ink that light up at
    t_lit. rows: [(label, unpaid)]. (x, y) = centre-top."""
    z = 60

    def __init__(self, x, y, w, rows, t_in, t_lit, rh=230.0, gap=34.0, size=140.0, t_out=None, away=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.w, self.rows, self.t_lit, self.rh, self.gap, self.size, self.away = \
            x, y, w, rows, t_lit, rh, gap, size, away

    def row_y(self, k):
        return self.y + k * (self.rh + self.gap)

    def bottom(self):
        return self.row_y(len(self.rows) - 1) + self.rh

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 400, self.y - 400, self.x + self.w / 2 + 400, self.bottom() + 400)

    def cues(self):
        return [("ticks", self.t_in, 0.05, {}), ("click", self.t_lit, 0.07, {})]

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        x0 = self.x - self.w / 2
        for k, (label, unpaid) in enumerate(self.rows):
            tk = self.t_in + 0.06 * k
            if t < tk:
                continue
            u = ease_out_cubic(ramp(t, tk, 0.2))
            a = a0 * min(1.0, u * 1.6)
            y = self.row_y(k)
            dx = (1 - u) * -160
            body = skia.Rect.MakeXYWH(x0 + dx, y, self.w, self.rh)
            rr = skia.RRect.MakeRectXY(body, 10, 10)
            c.drawImageRect(tex(res, "rshadow", 256), body.makeOffset(10, 16).makeOutset(30, 24), SAMPLING,
                            alpha_paint(0.8 * a))
            lit = ramp(t, self.t_lit + 0.08 * (k % 3), 0.2) if unpaid else 0.0
            if unpaid:
                if lit > 0.01:
                    c.drawImageRect(tex(res, "rglow", 256), body.makeOutset(80, 60), SAMPLING, tinted(UVP, 0.3 * lit * a))
                c.drawRRect(rr, paint(mix(PAPER_D, mix(PAPER_D, UVP, 0.18), lit), a))
                c.drawRRect(rr, paint((150, 150, 190), 0.3 * a, stroke=4))
                ink = mix((120, 120, 150), UVP, lit)
            else:
                c.drawRRect(rr, paint(PAPER, a))
                ink = INKD
            # the hour tick on the left, the label
            c.drawLine(x0 + dx + 60, y + 34, x0 + dx + 60, y + self.rh - 34, paint(ink, 0.7 * a, stroke=8))
            if unpaid and lit > 0.01:
                dtext(c, res, label, x0 + dx + 130, y + self.rh / 2 + mcap("noteb", self.size) / 2, self.size, "noteb",
                      screen(UVP, 0.5 * lit * a, blur=14), 0.03)
            dtext(c, res, label, x0 + dx + 130, y + self.rh / 2 + mcap("noteb", self.size) / 2, self.size, "noteb",
                  paint(ink, 0.95 * a), 0.03)


class PriceTag(It):
    """A swing tag (paper, a punched hole, a string) that swings in at t_in. (x, y) = top centre (the hole).
    label: the small printed line; fig: the figure (lands at land, placeholder ph before); edge: rim colour."""
    z = 60

    def __init__(self, x, y, w, h, label, fig, ph, t_in, land, edge=None, rot=0.0, t_out=None, away=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.w, self.h, self.label, self.fig, self.ph = x, y, w, h, label, fig, ph
        self.land, self.edge, self.rot, self.away = land, edge, rot, away

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - 900, self.x + self.w, self.y + self.h + 400)

    def fig_box(self):
        return self.x - self.w / 2, self.y, self.x + self.w / 2, self.y + self.h

    def cues(self):
        return [("pop", self.t_in, 0.07, {}), ("pop", self.land, 0.1, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        u = ramp(t, self.t_in, 0.7)
        swing = 9.0 * math.exp(-4.0 * u * 0.7) * math.cos(u * 9.0) * (1 - u) + self.rot
        a *= min(1.0, ramp(t, self.t_in, 0.12))
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(swing)
        # string up from the hole
        sp = skia.Path(); sp.moveTo(0, 60); sp.cubicTo(-40, -200, 80, -420, 30, -640)
        c.drawPath(sp, paint((200, 204, 236), 0.7 * a, stroke=10))
        p = skia.Path()
        p.moveTo(-w / 2 + 160, -40); p.lineTo(w / 2 - 160, -40); p.lineTo(w / 2, 130); p.lineTo(w / 2, h)
        p.lineTo(-w / 2, h); p.lineTo(-w / 2, 130); p.close()
        b = p.computeTightBounds()
        c.drawImageRect(tex(res, "rshadow", 256), b.makeOffset(20, 30).makeOutset(50, 40), SAMPLING, alpha_paint(0.85 * a))
        c.drawPath(p, paint(PAPER, a))
        mp = alpha_paint(0.4 * a); mp.setBlendMode(skia.BlendMode.kMultiply)
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        c.drawImageRect(tex(res, "paper", 256), skia.Rect.MakeXYWH(b.left(), b.top(), b.height(), b.height()), SAMPLING, mp)
        c.restore()
        if self.edge:
            ip = skia.Path(p)
            m = skia.Matrix.Scale(0.9, 0.93); ip.transform(m); ip.offset(0, h * 0.035)
            c.drawPath(ip, screen(self.edge, 0.45 * a, blur=14, stroke=26))
            c.drawPath(ip, paint(self.edge, 0.95 * a, stroke=16))
        c.drawCircle(0, 60, 50, paint((8, 6, 14), a))
        c.drawCircle(0, 60, 50, paint((150, 150, 190), 0.6 * a, stroke=8))
        ls = min(200.0, fit(self.label, w - 260, "noteb", 0.04))
        dtext(c, res, self.label, 0, 330 + mcap("noteb", ls), ls, "noteb", paint(INKD, 0.9 * a), 0.04, "center")
        fs = min(430.0, fit(self.ph, w - 220, "big", 0.01), fit(self.fig, w - 220, "big", 0.01))
        fy = h * 0.62 + mcap("big", fs) / 2
        if t < self.land:
            dtext(c, res, self.ph, 0, fy, fs, "big", paint((150, 154, 190), 0.8 * a), 0.01, "center")
        else:
            sc = pop_scale(t, self.land, 0.24, 0.09)
            c.save(); c.translate(0, fy - mcap("big", fs) / 2); c.scale(sc, sc); c.translate(0, -(fy - mcap("big", fs) / 2))
            dtext(c, res, self.fig, 0, fy, fs, "big", paint(INKD, a), 0.01, "center")
            fl = bump(t, self.land, 0.03, 0.35)
            if fl > 0.01:
                dtext(c, res, self.fig, 0, fy, fs, "big", screen((255, 255, 255), 0.5 * fl * a), 0.01, "center")
            c.restore()
        c.restore()


# ------------------------------------------------------------------ frame furniture
class Band(Item):
    """Bottom: from y down, the plain desk, darkened (captions and fixed lines). Top: a dark fade (player icons)."""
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
            desk_base(c, res, res.view)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 110), (0, 0, 0, 150), (0, 0, 0, 190)], [0.0, 0.3, 1.0]))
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
        fs = min([Hh * self.fs] + [fit(s, 0.78 * W, "note", 0.0) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "note", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.0, "center")
            dtext(c, res, s, x, y, fs, "note", paint((232, 234, 248), 0.92), 0.0, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global LOOP
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    LOOP = math.floor(dur * 30) / 30
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.0, 0.99, 1.04), grain=0.022, glow=0.30, vignette=0.5,
                curve=0.12, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.16, zmax=1.6, radius=None):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.7 * FH / z, strength)
        return z

    hold0 = math.ceil((dur - 0.6) * 30) / 30

    # ------------------------------------------------------------ word times
    t1_thirty, t1_wages = W(1, "Thirty"), W(1, "wages")
    t2_free, t2_charge = W(2, "freelancer"), W(2, "charge")
    t3_avg, t3_emp, t3_forty, t3_hour, t3_worked = W(3, "average"), W(3, "employers"), W(3, "forty"), W(3, "hour"), \
        W(3, "worked")
    t4_only, t4_thirty, t4_wages = W(4, "Only"), W(4, "thirty"), W(4, "wages")
    t5_other, t5_four, t5_thirty, t5_ben = W(5, "other"), W(5, "fourteen"), W(5, "thirty"), W(5, "benefits")
    t6 = [W(6, "paid"), W(6, "insurance"), W(6, "retirement"), W(6, "employer")]
    t7_free, t7_none = W(7, "freelancer"), W(7, "none")
    t8_pays, t8_both, t8_halves, t8_ss, t8_fif = W(8, "pays"), W(8, "both"), W(8, "halves"), W(8, "Social"), \
        W(8, "fifteen")
    t9_unpaid, t9_hours, t9_find = W(9, "unpaid"), W(9, "hours"), W(9, "finding")
    t10_th1, t10_isnt, t10_th2, t10_free = W(10, "thirty"), W(10, "isn't"), W(10, "thirty", 1), W(10, "freelancing")
    t11_start, t11_whole, t11_forty = W(11, "Start"), W(11, "whole"), W(11, "forty")
    t12_one, t12_four, t12_unb, t12_sixty = W(12, "one"), W(12, "four"), W(12, "unbilled"), W(12, "sixty")
    t13_bec, t13_pay, t13_hides = W(13, "Because"), W(13, "paycheck"), W(13, "hides")

    # ============================================================ the world
    board = Desk()
    film.items[film.items.index(film.board)] = board
    film.board = board

    BX = 5100.0                                                  # column B
    CW = 1700.0                                                  # half a cluster's width

    # ============================================================ HOOK (frame 0; lines 1-2; the loop)
    QW = 3300.0
    q_size = min(640.0, *[fit(q, QW, "big", 0.01) for q in F.Q_TXT])
    QT = -3350.0
    QL = [QT + mcap("big", q_size) + k * q_size * 0.97 for k in range(len(F.Q_TXT))]
    qi = [add(Ink(q, 0.0, y_, q_size, max_w=QW)) for q, y_ in zip(F.Q_TXT, QL)]
    Q2 = QL[-1]
    # line 2: pink highlighter swipes under FREELANCER and CHARGE? (gone before the loop comes round)
    for k, tt in ((1, t2_free - 0.05), (2, t2_charge - 0.05)):
        hw = qi[k].width() / 2 + 40.0
        add(Stroke(line_path([(-hw, QL[k] + 70.0), (hw, QL[k] + 50.0)]), tt, dur=0.35, w=120.0, rgb=UVP,
                   kind="hilite", sound="marker" if k == 1 else None, t_out=E(3) - 0.6))
    P_SIZE = 1500.0
    P_Y = Q2 + 330.0 + mcap("big", P_SIZE)
    pct = add(Ink(F.HOOK_PCT, 0.0, P_Y, P_SIZE, rgb=UVG, glow=UVG, track=0.0, pulses=(t1_thirty - 0.02,)))
    lab_s = min(270.0, fit(F.HOOK_LAB[0], 3300.0, "bigm", 0.02), fit(F.HOOK_LAB[1], 3300.0, "bigm", 0.02))
    LB1 = P_Y + 170.0 + mcap("bigm", lab_s)
    add(Ink(F.HOOK_LAB[0], 0.0, LB1, lab_s, font="bigm", track=0.02))
    add(Ink(F.HOOK_LAB[1], 0.0, LB1 + lab_s * 1.1, lab_s, font="bigm", track=0.02, rgb=UVG_T, glow=UVG,
            pulses=(t1_wages - 0.25,)))
    assert lab_s >= 200, lab_s
    KY = LB1 + lab_s * 1.1 + 290.0
    # the row of ten notes: of every $10, $7 wages (printed) and $3 benefits (glowing)
    add(Note(F.HOOK_ROW, -1700.0, KY, 150.0, align="left", font="noteb", rgb=MUTE))
    RN_W, RN_P = 300.0, 340.0
    row_y0 = KY + 110.0
    hook_notes = add(Notes(-1700.0, row_y0, [(0, F.PER10_WAGES, "print"), (F.PER10_WAGES, 10, "inv")], t_sweep=-5.0,
                           sweep_dur=0.0, uv=[(-5.0, None, 0.0)], cols=10, nw=RN_W, nh=RN_W * 0.43, px=RN_P,
                           py=RN_W * 0.5, gap2=0.0, sound=False, pulses=(t1_wages - 0.2,)))
    rb = row_y0 + RN_W * 0.43
    xr = -1700.0 + 9 * RN_P + RN_W
    assert xr <= 1700.0 + 1, xr
    add(Note(F.HOOK_ROW_A, -1700.0 + (6 * RN_P + RN_W) / 2, rb + 190.0, 150.0, font="noteb", rgb=PAPER))
    add(Note(F.HOOK_ROW_B, -1700.0 + 7 * RN_P + (2 * RN_P + RN_W) / 2, rb + 190.0, 150.0, font="noteb", rgb=UVG_T,
             glow=UVG))
    SRC_Y = rb + 400.0
    add(Note(F.HOOK_SRC, 0.0, SRC_Y, 132.0, max_w=3300))
    bA = (-CW, QT - 90.0, CW, SRC_Y + 70.0)

    # ============================================================ HOUR: one hour worked (lines 3-7)
    HY = 2400.0
    head_away = (E(5) + 0.12, None)
    add(Ink(F.FIELD_HEAD, 0.0, HY + mcap("big", 380.0), 380.0, t_in=L(3) - 0.15, appear="rise", gain=0.07,
            away=head_away))
    TOT_S = 760.0
    TOT_Y = HY + mcap("big", 380.0) + 160.0 + mcap("big", TOT_S)
    add(Ink(F.TOTAL_TXT, 0.0, TOT_Y, TOT_S, land=t3_forty - 0.03, ph=F.TOTAL_PH, t_in=L(3), gain=0.1,
            away=head_away))
    add(Note(F.FIELD_SUB, 0.0, TOT_Y + 210.0, 140.0, t_in=t3_avg, font="noteb", rgb=(210, 214, 240), max_w=3300,
             away=head_away))
    FY0 = TOT_Y + 520.0
    segsA = [(0, F.N_WAGES, "print"), (F.N_WAGES, F.N_TOTAL, "inv")]
    t_on5 = t5_other - 0.05
    hour = add(Notes(-CW, FY0, segsA, t_sweep=L(3) - 0.05, sweep_dur=max(0.8, t3_forty - L(3) - 0.3),
                     uv=[(t_on5, t7_free + 0.05, 0.5)]))
    FR = hour.right()
    RC0 = FR + 170.0                                             # the right column
    RCW = CW - RC0
    assert RCW >= 1100, RCW
    add(Tag(F.FIELD_KEY, RC0, FY0 - 20.0, 140.0, t_in=t3_emp, align="left", rot=-1.5))
    # wages: outline + labels
    wg_y = hour.row_top(1) + 150.0
    add(Ink(F.WAGES_LAB, RC0, wg_y + mcap("bigm", 230.0), 230.0, font="bigm", t_in=t4_only, align="left", track=0.03))
    add(Ink(F.WAGES_TXT, RC0, wg_y + mcap("bigm", 230.0) + 130.0 + mcap("big", 420.0), 420.0, land=t4_thirty - 0.03,
            ph=F.WAGES_PH, t_in=t4_only, align="left", max_w=RCW, gain=0.1))
    add(Note(F.WAGES_SUB, RC0, wg_y + mcap("bigm", 230.0) + 130.0 + mcap("big", 420.0) + 190.0, 135.0,
             t_in=t4_wages, align="left", font="noteb", rgb=PAPER, max_w=RCW))
    # benefits: outline (green) + labels
    pB = region_path(hour, F.N_WAGES, F.N_TOTAL)
    add(Stroke(pB, t5_four - 0.1, dur=0.6, w=16.0, rgb=UVG, sound="marker", gain=0.06, away=(t7_free, t11_start)))
    bn_y = hour.row_top(6) - 70.0
    BL_Y = bn_y + mcap("bigm", 230.0)
    add(Ink(F.BEN_LAB, RC0, BL_Y, 230.0, font="bigm", t_in=t5_other - 0.1, align="left", track=0.03, rgb=UVG_T, glow=UVG))
    BT_Y = BL_Y + 120.0 + mcap("big", 420.0)
    add(Ink(F.BEN_TXT, RC0, BT_Y, 420.0, land=t5_four - 0.03, ph=F.BEN_PH, t_in=t5_other - 0.1, align="left",
            max_w=RCW, rgb=UVG, glow=UVG, gain=0.1))
    BP_Y = BT_Y + 110.0 + mcap("big", 520.0)
    add(Ink(F.BEN_PCT_TXT, RC0, BP_Y, 520.0, land=t5_thirty - 0.03, ph=F.BEN_PCT_PH, t_in=t5_four, align="left",
            max_w=RCW, rgb=UVG, glow=UVG, gain=0.14))
    hb = hour.bottom()
    # the four benefit tags under the field (2 x 2), struck through in pink on line 7
    TG_Y = max(hb, BP_Y) + 300.0
    tag_w = (2 * CW - 120.0) / 2
    tags = []
    for k, (txt, tt) in enumerate(zip(F.TAGS, t6)):
        tx = -CW + (k % 2) * (tag_w + 120.0)
        ty = TG_Y + (k // 2) * 330.0
        tags.append(add(Tag(txt, tx, ty, 160.0, t_in=tt - 0.04, align="left", kind="green", rot=(-1.2, 0.9, 0.6, -0.8)[k],
                            w=tag_w, strike=t7_none + 0.12 + 0.07 * k)))
    TN_Y = TG_Y + 330.0 + 160.0 * 1.7 + 190.0
    add(Note(F.TAGS_NOTE, 0.0, TN_Y, 125.0, t_in=t6[3] + 0.35, max_w=3300))
    add(Note(F.FIELD_SRC, 0.0, TN_Y + 180.0, 118.0, t_in=t6[3] + 0.6, max_w=3300))
    # line 7: no benefits for a freelancer
    sc_y = (hour.row_top(7) + hour.row_top(9)) / 2 + 150.0
    add(Scrawl(F.NONE_LAB + ":", -760.0, sc_y - 470.0, 330.0, t7_free - 0.1, rot=-6.0, dur=0.3))
    add(Scrawl(F.NONE_TXT, -640.0, sc_y, 420.0, t7_none - 0.12, rot=-6.0))

    bH3 = (-CW, HY - 60.0, CW, max(hb, BP_Y) + 80.0)
    bH6 = (-CW, FY0 - 140.0, CW, TN_Y + 60.0)

    # ============================================================ SE TAX (line 8), column B bottom
    SY = 9900.0
    se_away = (E(8) + 0.7, None)
    slip = add(Slip(BX, SY + 260.0, 3200.0, 520.0, F.SE_HALF_B, F.SE_HALF_A, t_in=L(8) - 0.25, t_join=t8_both - 0.1,
                    gap=1100.0, dur=0.5, size=175.0, away=se_away))
    SE_S = 1000.0
    SE_Y = SY + 520.0 + 260.0 + mcap("big", SE_S)
    add(Ink(F.SE_TXT, BX, SE_Y, SE_S, land=t8_fif - 0.03, ph=F.SE_PH, t_in=t8_both, rgb=UVP, glow=UVP, gain=0.14,
            max_w=3300, away=se_away))
    add(Ink(F.SE_LAB, BX, SE_Y + 120.0 + mcap("bigm", 250.0), 250.0, font="bigm", t_in=t8_halves + 0.1, track=0.03,
            max_w=3300, away=se_away))
    add(Note(F.SE_SPLIT, BX, SE_Y + 120.0 + mcap("bigm", 250.0) + 230.0, 150.0, t_in=t8_ss + 0.05, font="noteb",
             rgb=UVP_T, max_w=3300, away=se_away))
    add(Note(F.SE_SRC, BX, SE_Y + 120.0 + mcap("bigm", 250.0) + 420.0, 125.0, t_in=t8_fif + 0.3, max_w=3300,
             away=se_away))
    SE_B = SE_Y + 120.0 + mcap("bigm", 250.0) + 480.0
    bS = (BX - CW, SY - 120.0, BX + CW, SE_B)

    # ============================================================ DAY: the timesheet (line 9)
    DY = 6400.0
    day_away = (E(9) + 0.7, None)
    add(Ink(F.DAY_HEAD, BX, DY + mcap("bigm", 250.0), 250.0, font="bigm", t_in=L(9) - 0.2, track=0.03, max_w=3300,
            away=day_away))
    rows = [(F.DAY_BILLED, False)] * 2 + [(F.DAY_UNPAID[0], True)] + [(F.DAY_BILLED, False)] * 4 + \
           [(F.DAY_UNPAID[1], True)]
    assert len(rows) == F.DAY_SLOTS and sum(u for _, u in rows) == len(F.DAY_UNPAID)
    TS_Y = DY + mcap("bigm", 250.0) + 140.0
    ts = add(Timesheet(BX - 330.0, TS_Y, 2740.0, rows, t_in=L(9) - 0.1, t_lit=t9_unpaid - 0.05, rh=205.0, gap=30.0,
                       size=135.0, away=day_away))
    # the pink UNPAID label to the right of the unpaid rows
    for k, (lab, unpaid) in enumerate(rows):
        if unpaid:
            yk = ts.row_y(k) + ts.rh / 2
            add(Stroke(line_path([(BX - 330.0 + 1370.0 + 30.0, yk), (BX + 1150.0, yk)]), t9_hours - 0.05 + 0.05 * k,
                       dur=0.15, w=14.0, rgb=UVP, sound=None, away=day_away))
    add(Ink(F.DAY_LAB.split()[0], BX + CW, ts.row_y(2) + ts.rh / 2 + mcap("bigm", 170.0) / 2, 170.0, font="bigm",
            t_in=t9_hours - 0.05, align="right", rgb=UVP_T, glow=UVP, track=0.02, away=day_away))
    add(Ink(F.DAY_LAB.split()[0], BX + CW, ts.row_y(7) + ts.rh / 2 + mcap("bigm", 170.0) / 2, 170.0, font="bigm",
            t_in=t9_hours + 0.05, align="right", rgb=UVP_T, glow=UVP, track=0.02, away=day_away))
    assert F.DAY_LAB.split()[0] == "UNPAID"
    bD = (BX - CW, DY - 80.0, BX + CW, ts.bottom() + 120.0)

    # ============================================================ TAGS: $33 != $33 (line 10)
    PY = 3400.0
    tag_away = (E(10) + 0.7, None)
    TW, TH = 1420.0, 1500.0
    tA = add(PriceTag(BX - 940.0, PY + 200.0, TW, TH, F.JOB_LAB_A, F.JOB_TXT, F.JOB_PH, t_in=L(10) - 0.15,
                      land=t10_th1 - 0.03, rot=-2.0, away=tag_away))
    tB = add(PriceTag(BX + 940.0, PY + 200.0, TW, TH, F.JOB_LAB_B, F.JOB_TXT, F.JOB_PH, t_in=t10_isnt - 0.05,
                      land=t10_th2 - 0.03, edge=UVP, rot=2.0, away=tag_away))
    ny = PY + 200.0 + TH * 0.62
    add(Stroke(line_path([(BX - 150.0, ny - 70.0), (BX + 150.0, ny - 70.0)]), t10_isnt - 0.05, dur=0.12, w=46.0,
               rgb=UVP, gain=0.06, away=tag_away))
    add(Stroke(line_path([(BX - 150.0, ny + 70.0), (BX + 150.0, ny + 70.0)]), t10_isnt + 0.05, dur=0.12, w=46.0,
               rgb=UVP, sound=None, away=tag_away))
    add(Stroke(line_path([(BX - 70.0, ny + 200.0), (BX + 70.0, ny - 200.0)]), t10_isnt + 0.16, dur=0.14, w=46.0,
               rgb=UVP, sound="snip", away=tag_away))
    bP = (BX - CW, PY - 520.0, BX + CW, PY + 200.0 + TH + 80.0)

    # ============================================================ RATE: the freelancer's notes (lines 11-12)
    RY = -3400.0
    rhead_away = (t12_one - 0.25, None)
    add(Ink(F.START_LAB, BX, RY + mcap("bigm", 300.0), 300.0, font="bigm", t_in=L(11) - 0.15, track=0.02, max_w=3300,
            away=rhead_away))
    RT_S = 700.0
    RT_Y = RY + mcap("bigm", 300.0) + 150.0 + mcap("big", RT_S)
    add(Ink(F.TOTAL_TXT, BX - CW, RT_Y, RT_S, land=t11_forty - 0.03, ph=F.TOTAL_PH, t_in=L(11), align="left",
            gain=0.1, away=rhead_away))
    add(Ink(F.START_SUB, BX + CW, RT_Y - 40.0, 220.0, font="bigm", t_in=t11_forty + 0.2, align="right", track=0.03,
            rgb=(214, 218, 246), away=rhead_away))
    RF0 = RT_Y + 330.0
    segsB = [(0, F.N_WAGES, "print"), (F.N_WAGES, F.N_TOTAL, "inv"), (F.N_TOTAL, F.N_RATE, "pink")]
    rate = add(Notes(BX - CW, RF0, segsB, t_sweep=L(11) - 0.05, sweep_dur=max(0.8, t11_forty - L(11) - 0.25),
                     t_pink=t12_unb - 0.1, pink_dur=0.55, uv=[(L(11) - 0.05, None, 0.0)]))
    assert abs(rate.n - F.N_RATE) < 1e-9
    RR = rate.right()
    RC1 = RR + 170.0
    RCW1 = BX + CW - RC1
    add(Tag(F.FIELD_KEY, RC1, RF0 - 20.0, 140.0, t_in=t11_forty + 0.35, align="left", rot=1.2))
    pk_top = rate.row_top(int(F.N_TOTAL // 5))
    pP = region_path(rate, F.N_TOTAL, F.N_RATE)
    add(Stroke(pP, t12_unb + 0.15, dur=0.5, w=16.0, rgb=UVP, sound="marker", gain=0.06))
    add(Ink(F.UNB_TXT, RC1, pk_top + 60.0 + mcap("big", 400.0), 400.0, t_in=t12_unb + 0.35, land=t12_unb + 0.35,
            align="left", rgb=UVP, glow=UVP, max_w=RCW1, gain=0.08))
    add(Ink(F.UNB_LAB.split()[0], RC1, pk_top + 60.0 + mcap("big", 400.0) + 100.0 + mcap("bigm", 200.0), 200.0,
            font="bigm", t_in=t12_unb + 0.1, align="left", rgb=UVP_T, glow=UVP, track=0.03))
    add(Ink(F.UNB_LAB.split()[1], RC1, pk_top + 60.0 + mcap("big", 400.0) + 100.0 + mcap("bigm", 200.0) * 2 + 70.0,
            200.0, font="bigm", t_in=t12_unb + 0.15, align="left", rgb=UVP_T, glow=UVP, track=0.03))
    assert " ".join(F.UNB_LAB.split()[:2]) == F.UNB_LAB
    rbot = rate.bottom()
    PAY_S = 860.0
    PAY_Y = rbot + 200.0 + mcap("big", PAY_S)
    pay = add(Ink(F.RATE_TXT, BX - CW, PAY_Y, PAY_S, land=t12_sixty - 0.03, ph=F.RATE_PH, t_in=t12_four, align="left",
                  gain=0.16, glow=UVP))
    add(Ink(F.RATE_LAB, BX + CW, PAY_Y - 60.0, 230.0, font="bigm", t_in=t12_sixty + 0.15, align="right", track=0.03,
            max_w=BX + CW - (BX - CW + pay.width() + 120.0)))
    add(Note(F.RATE_F, BX, PAY_Y + 230.0, 165.0, t_in=t12_sixty + 0.35, font="noteb", rgb=(226, 228, 248), max_w=3300))
    add(Note(F.RATE_NOTE_A, BX, PAY_Y + 440.0, 175.0, t_in=t12_four - 0.05, max_w=3300, font="noteb", rgb=UVP_T,
             glow=UVP))
    add(Note(F.RATE_NOTE_B, BX, PAY_Y + 640.0, 150.0, t_in=t12_sixty + 0.5, max_w=3300, rgb=(226, 228, 248)))
    bR1 = (BX - CW, RY - 80.0, BX + CW, rate.row_top(6) + 100.0)
    bR2 = (BX - CW, RF0 - 140.0, BX + CW, PAY_Y + 690.0)

    # ============================================================ set dressing
    things = [("torch", -2020.0, P_Y + 160.0, 1500.0, 375.0, -24.0, (1500.0, 700.0)),
              ("marker", BX - 700.0, 9250.0, 1300.0, 245.0, -12.0, None)]
    add(Props(things))

    # ============================================================ lights
    def win(a, b, lo=0.35):
        return [(-5.0, lo), (a - 0.4, lo), (a, 1.0), (b, 1.0), (b + 0.5, lo)]
    hook_uv_x = -1700.0 + 7 * RN_P + (2 * RN_P + RN_W) / 2
    gy = (hour.row_top(6) + hour.bottom()) / 2
    add(Lights([
        ([(-5.0, 0.0, -1500.0)], 4300.0, COOL, 0.13, 1.15, [(-5.0, 1.0)]),
        ([(-5.0, 0.0, P_Y - 500.0)], 2000.0, UVV, 0.16, 1.0, [(-5.0, 1.0)]),
        ([(-5.0, hook_uv_x, row_y0 + 60.0)], 1300.0, UVV, 0.30, 0.8, [(-5.0, 1.0)]),
        ([(-5.0, 0.0, 5000.0)], 4300.0, COOL, 0.12, 1.2, win(L(3), E(7) + 0.3)),
        ([(t_on5 - 0.3, -600.0, hour.row_top(6) - 600.0), (t_on5, -600.0, hour.row_top(6)),
          (t_on5 + 0.5, -600.0, hour.bottom()), (t_on5 + 1.0, -600.0, gy)], 1500.0, UVV, 0.42, 0.75,
         [(-5.0, 0.0), (t_on5 - 0.2, 0.0), (t_on5, 1.0), (t7_free, 1.0), (t7_free + 0.45, 0.0)]),
        ([(-5.0, BX, 11000.0)], 3800.0, COOL, 0.12, 1.1, win(L(8), E(8) + 0.3)),
        ([(-5.0, BX, 7500.0)], 3600.0, COOL, 0.12, 1.1, win(L(9), E(9) + 0.3)),
        ([(-5.0, BX, 4300.0)], 3600.0, COOL, 0.12, 1.1, win(L(10), E(10) + 0.3)),
        ([(-5.0, BX, -600.0)], 4300.0, COOL, 0.12, 1.25, win(L(11), E(12) + 0.3)),
        ([(-5.0, BX - 600.0, (RF0 + rbot) / 2)], 2400.0, UVV, 0.30, 1.2,
         [(-5.0, 0.0), (L(11) - 0.35, 0.0), (L(11) - 0.05, 1.0)]),
    ]))

    # ============================================================ camera
    z0 = frame(0.0, *bA, rot=-0.1)
    sh = lambda b, dx=0.0, dy=0.0: (b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)     # noqa: E731
    frame(t1_thirty + 0.3, *sh(bA, -60.0), rot=-0.2, k=1.03, light=(0.0, P_Y - 400))
    frame(t1_wages + 0.2, *sh(bA, -20.0, 40.0), rot=-0.12, k=1.045, light=(0.0, LB1))
    frame(t2_free + 0.2, *sh(bA, 40.0), rot=0.08, k=1.05, light=(0.0, Q2 - 200))
    frame(E(2) + 0.05, *sh(bA, 50.0), rot=0.1, k=1.055, light=(0.0, Q2 - 100))
    # HOUR
    frame(L(3) + 0.35, *bH3, rot=0.05, light=(0.0, TOT_Y))
    frame(t3_forty + 0.2, *bH3, rot=0.04, k=1.015, light=(0.0, TOT_Y))
    frame(E(3) + 0.05, *bH3, rot=0.035, k=1.02, light=(0.0, FY0 + 400))
    frame(t4_only + 0.25, *sh(bH3, 0.0, 60.0), rot=-0.03, k=1.02, light=(-300.0, hour.row_top(3)))
    frame(E(4) + 0.05, *sh(bH3, 0.0, 80.0), rot=-0.025, k=1.03, light=(0.0, hour.row_top(4)))
    frame(t5_four + 0.15, *sh(bH3, 0.0, 140.0), rot=0.03, k=1.03, light=(0.0, gy))
    frame(E(5) + 0.05, *sh(bH3, 0.0, 160.0), rot=0.03, k=1.04, light=(0.0, gy))
    frame(t6[0] + 0.25, *bH6, rot=-0.03, light=(0.0, TG_Y + 200))
    frame(E(6) + 0.05, *bH6, rot=-0.03, k=1.012, light=(0.0, TG_Y + 300))
    frame(t7_free + 0.2, *bH6, rot=0.03, k=1.02, light=(0.0, sc_y))
    frame(E(7) + 0.0, *bH6, rot=0.03, k=1.03, light=(0.0, sc_y))
    # SE TAX
    frame(L(8) + 0.4, *bS, rot=-0.05, light=(BX, SY + 260))
    frame(t8_fif + 0.2, *bS, rot=-0.04, k=1.015, light=(BX, SE_Y - 300))
    frame(E(8) + 0.05, *bS, rot=-0.035, k=1.025, light=(BX, SE_Y - 200))
    # DAY
    frame(L(9) + 0.3, *bD, rot=0.04, light=(BX, ts.row_y(4)))
    frame(E(9) + 0.05, *bD, rot=0.035, k=1.015, light=(BX, ts.row_y(4)))
    # TAGS
    frame(L(10) + 0.3, *bP, rot=-0.05, light=(BX, PY + 900))
    frame(t10_isnt + 0.2, *bP, rot=-0.045, k=1.01, light=(BX, PY + 1000))
    frame(t10_free + 0.15, *sh(bP, 40.0), rot=-0.02, k=1.03, light=(BX + 900, PY + 1000))
    frame(E(10) + 0.05, *sh(bP, 45.0), rot=-0.015, k=1.035, light=(BX + 900, PY + 1000))
    # RATE
    frame(L(11) + 0.3, *bR1, rot=0.05, light=(BX, RT_Y + 600))
    frame(t11_forty + 0.2, *bR1, rot=0.045, k=1.01, light=(BX, RF0 + 400))
    frame(E(11) + 0.05, *bR1, rot=0.04, k=1.02, light=(BX, RF0 + 600))
    frame(t12_unb + 0.1, *bR2, rot=-0.04, light=(BX, pk_top))
    frame(t12_sixty + 0.2, *bR2, rot=-0.035, k=1.01, light=(BX, PAY_Y - 300))
    frame(E(12) + 0.05, *bR2, rot=-0.03, k=1.02, light=(BX, PAY_Y - 300))
    t_A = t13_hides + 0.1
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
    assert E(12) + 0.4 < t_A < hold[0] - 0.05, ("no room for the loop", E(12), t_A, hold[0])
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3],
                              k0[4] + w0[2] - w1[2]))
    f0 = [x for x in film.focus_keys if x[0] == 0.0][0]
    film.focus(t_A, *f0[1:])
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
    film.cue("impact", t3_forty - 0.02, 0.06)
    film.cue("impact", t4_thirty - 0.02, 0.05)
    film.cue("shimmer", t_on5, 0.08)
    film.cue("impact", t5_four - 0.02, 0.06)
    film.cue("boom", t5_thirty - 0.02, 0.16)
    film.cue("impact", t8_fif - 0.02, 0.07)
    film.cue("impact", t10_th2 - 0.02, 0.05)
    film.cue("shimmer", L(11) - 0.05, 0.07)
    film.cue("impact", t11_forty - 0.02, 0.06)
    film.cue("riser", t12_unb - 1.0, 0.04, dur=1.0)
    film.cue("boom", t12_sixty - 0.02, 0.2)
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
        if x["type"] not in ("whoosh", "boom", "riser") and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.05)
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer", "ticks", "marker", "pop", "drop", "snip") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.04)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.05, l2=E(2), l3=E(3) + 0.05, l4=E(4) + 0.05, l5=E(5) + 0.05, l6=E(6) + 0.05,
                      l7=E(7) + 0.05, l8=E(8) + 0.05, l9=E(9) + 0.05, l10=E(10) + 0.05, l11=E(11) + 0.05,
                      l12=E(12) + 0.05, l13=t13_hides, end=dur - 0.2)
    film._timing_report = T.report()
    return film
