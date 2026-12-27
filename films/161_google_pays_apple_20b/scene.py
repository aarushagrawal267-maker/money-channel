"""161: WHY GOOGLE PAID APPLE $20 BILLION IN ONE YEAR.  Vertical Short (1080x1920) on this film's own world, THE
EXCHANGE: a telephone switchboard at night, seen straight on. A black Bakelite jack panel in cream-enamel steel
frames; nickel jacks with jewel lamps (amber = a search going to Google, white = a rival); ivory designation strips
with engraved type (League Gothic); red and black cloth cords with nickel-ringed plugs; chrome lever keys; manila
toll tickets with a violet time stamp; and neon-orange nixie tubes that show the figures (Antonio Thin). The default
IS a cord: Safari's search bar plugged into Google.

  TRUE SCALE  the hook's tubes light $20 (with BILLION engraved under them); $634 a second lands on its word and a
              small tube meter then counts at that rate in real time; 1,000 jewel lamps = 1,000 iPhone searches in
              2020: 949 amber (Google) and 51 white (a rival), lit one per search.
  FIGURES     every figure comes from facts.py; a figure appears whole on its spoken word (unlit tubes before it),
              never rolling. The only moving count is the labelled real-time meter.
  Layout (x right, y down, world px):
      A1 HOOK     question strips, $20 tubes, BILLION (x 0, y -3350..1480)                1, 14 (loop)
      A2 ROUTE    Safari jack, cord to Google, rival jacks; tag; lesson (x 0, y 2000..7800) 2, 3, 12, 13
      A3 PAY      Google -> Apple cord, REVENUE SHARE, the court's blacked-out sentence      4
                  $634 tubes, the real-time meter (x 0, y 8300..14960)                      5
      B1 LAMPS    1,000 lamps, 5.1% (x BX, y 9850..14950)                                    6-8
      B2 COURT    two toll tickets: the ruling, the appeal (x BX, y 5300..9550)              9-10
      B3 KEYS     FINAL JUDGMENT, PAYMENTS ON / EXCLUSIVE OFF (x BX, y 1150..4850)           11
Camera: HOOK (frame 0) -> down A2 -> down A3 -> right to B1 -> up B2 -> up B3 -> diagonal back to A2 -> up to the
frame-0 key; the last 0.6 s hold it frame by frame (handheld wobble cancelled). Everything in the frame-0 view is
static at the end, so the last frame is the first. Resting frames keep lettering between 8.5 % and 63.5 % of the
height and 6.8 % and 86.5 % of the width; Band redraws the plain panel below 65.5 % and a dark fade above 6.1 %.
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
BG = (7, 5, 5)
DIM = (3, 2, 2)
IVORY = (236, 226, 198)
INK = (34, 28, 24)
INK_RED = (150, 30, 22)
ENAMEL = (172, 162, 138)          # the frame's cream enamel (in the dark)
AMBER = (255, 162, 36)
AMBER_T = (255, 206, 128)
NIXIE = (255, 104, 24)
NIXIE_C = (255, 226, 180)
CORD_R = (172, 28, 22)
CORD_K = (44, 38, 36)
CORD_T = (150, 104, 56)          # the money cord: tan cloth
WHITE_L = (214, 232, 255)
CREAM = (238, 228, 204)           # type straight on the panel
MUTE = (190, 178, 154)
MANILA = (232, 214, 168)
RULE = (140, 164, 196)
VIOLET = (92, 50, 160)
WARM = (255, 140, 50)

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


def shade(rgb, k):
    return tuple(max(0, min(255, int(v * k))) for v in rgb)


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

    def appear(self, t, dur=0.22):
        return 1.0 if self.t_in <= -1.0 else ramp(t, self.t_in, dur)


def screw(c, x, y, r, a=1.0, rot=30.0):
    c.drawCircle(x + r * 0.15, y + r * 0.22, r * 1.05, paint((0, 0, 0), 0.5 * a, blur=r * 0.3))
    c.drawCircle(x, y, r, lin(x - r, y - r, x + r, y + r, [(236, 236, 238, int(255 * a)), (150, 150, 154, int(255 * a)),
                                                           (80, 80, 84, int(255 * a))]))
    dx, dy = math.cos(math.radians(rot)) * r * 0.75, math.sin(math.radians(rot)) * r * 0.75
    c.drawLine(x - dx, y - dy, x + dx, y + dy, paint((40, 38, 38), 0.9 * a, stroke=r * 0.22))


# ------------------------------------------------------------------ the panel
def panel_base(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "panel", 1024), v, BOARD.PANEL_W)


class Panel(Item):
    """The board: the black jack panel edge to edge."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        panel_base(c, res, res.view)


class Rails(Item):
    """The cream-enamel steel frame: vertical stiles and horizontal rails, screwed on."""
    z = -95

    def __init__(self, rects):
        super().__init__(-5.0, None, None, False)
        self.rects = rects
        xs = [r[0] for r in rects] + [r[2] for r in rects]
        ys = [r[1] for r in rects] + [r[3] for r in rects]
        self.box = skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def bounds(self, res):
        return self.box

    def draw(self, c, res, t):
        v = res.view
        for (x0, y0, x1, y1) in self.rects:
            r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
            if not skia.Rect.Intersects(r.makeOutset(300, 300), v):
                continue
            r2 = skia.Rect.MakeLTRB(max(x0, v.left() - 400), max(y0, v.top() - 400), min(x1, v.right() + 400),
                                    min(y1, v.bottom() + 400))
            vert = (y1 - y0) > (x1 - x0)
            c.drawRect(r2.makeOffset(16, 26).makeOutset(8, 8), paint((0, 0, 0), 0.6, blur=36))
            hi, mid, lo = shade(ENAMEL, 1.22), ENAMEL, shade(ENAMEL, 0.55)
            if vert:
                p = lin(x0, 0, x1, 0, [hi, mid, mid, lo], [0.0, 0.25, 0.7, 1.0])
            else:
                p = lin(0, y0, 0, y1, [hi, mid, mid, lo], [0.0, 0.25, 0.7, 1.0])
            c.drawRect(r2, p)
            c.drawRect(r2, paint((0, 0, 0), 0.5, stroke=4))
            th = min(x1 - x0, y1 - y0)
            step = 1150.0
            if vert:
                cx = (x0 + x1) / 2
                yy = math.ceil(r2.top() / step) * step
                while yy < r2.bottom():
                    screw(c, cx, yy, th * 0.17)
                    yy += step
            else:
                cy = (y0 + y1) / 2
                xx = math.ceil(r2.left() / step) * step + step / 2
                while xx < r2.right():
                    screw(c, xx, cy, th * 0.17, rot=-20.0)
                    xx += step


class Lights(Item):
    """Light pools on the panel (additive): warm spill from lit lamps and the operator's lamp. Each pool:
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


# ------------------------------------------------------------------ designation strips and type
class Strip(It):
    """An ivory designation strip with engraved type, screwed to the panel. (x, y) = its centre.
    kind: ivory | amber (backlit, glowing) | red (red enamel, ivory type)."""
    z = 60

    def __init__(self, text, x, y, size, t_in=-5.0, w=None, kind="ivory", font="plate", track=0.03, lines=None,
                 max_w=None, lead=1.08, t_out=None, away=None, sound=True, pulses=(), screws=True, ink=None):
        super().__init__(t_in, t_out, None, sound)
        self.lines = lines or [text]
        self.x, self.y, self.kind, self.font, self.track, self.lead = x, y, kind, font, track, lead
        self.away, self.pulses, self.sound, self.ink = away, pulses, sound, ink
        self.size = size
        inner = (w - 1.9 * size) if w else None
        lim = [l for l in (max_w, inner) if l]
        if lim:
            self.size = min(size, *[fit(l_, min(lim), font, track) for l_ in self.lines])
        s = self.size
        self.tw = max(mw(l_, s, font, track) for l_ in self.lines)
        self.w = w or self.tw + (1.9 if screws else 1.0) * s
        self.cap = mcap(font, s)
        self.h = self.cap + 0.62 * s + (len(self.lines) - 1) * s * lead
        self.screws = screws and (self.w - self.tw) > 1.5 * s and len(self.lines) == 1

    def rect(self, dy=0.0):
        return skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2 + dy, self.w, self.h)

    def bounds(self, res):
        return self.rect().makeOutset(300, 300)

    def cues(self):
        return [("click", self.t_in, 0.18, {})] if (self.sound and self.t_in > 0) else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= -1 else ramp(t, self.t_in, 0.3)
        r = self.rect(-(1 - ease_out_cubic(u)) * 50.0)
        h = self.h
        c.saveLayerAlpha(r.makeOutset(h * 1.5, h * 1.5), int(255 * a))
        if self.kind == "amber":
            k = 1 + 0.5 * sum(bump(t, p_, 0.05, 0.6) for p_ in self.pulses)
            add_glow(c, r.centerX(), r.centerY(), max(r.width(), r.height()) * 0.62, AMBER, 0.32 * k, sy=0.45)
        c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(20, 32).makeOutset(h * 0.22, h * 0.36), SAMPLING,
                        alpha_paint(0.85))
        rr = skia.RRect.MakeRectXY(r, h * 0.07, h * 0.07)
        if self.kind == "amber":
            light, base, dark, ink, emb = (255, 228, 160), (255, 190, 86), (226, 132, 40), (60, 26, 8), (255, 236, 190)
        elif self.kind == "red":
            light, base, dark, ink, emb = (196, 54, 44), (160, 34, 28), (110, 20, 16), IVORY, (90, 14, 10)
        else:
            light, base, dark, ink, emb = (248, 240, 216), IVORY, (204, 192, 162), INK, (255, 250, 236)
        ink = self.ink or ink
        c.save(); c.clipRRect(rr, True)
        c.drawRect(r, lin(0, r.top(), 0, r.bottom(), [light, base, base, dark], [0.0, 0.18, 0.7, 1.0]))
        if self.kind != "red":
            pm = skia.Paint(); pm.setBlendMode(skia.BlendMode.kMultiply)
            tile_rect(c, tex(res, "ivory", 256), r, 520.0, pm)
        c.drawRect(skia.Rect.MakeLTRB(r.left(), r.top(), r.right(), r.top() + h * 0.06), paint((255, 255, 255), 0.22))
        c.drawRect(skia.Rect.MakeLTRB(r.left(), r.bottom() - h * 0.07, r.right(), r.bottom()), paint((0, 0, 0), 0.22))
        c.restore()
        c.drawRRect(rr, paint((0, 0, 0), 0.55, stroke=max(3.0, h * 0.012)))
        if self.screws:
            for sx in (r.left() + 0.42 * h, r.right() - 0.42 * h):
                screw(c, sx, r.centerY(), min(0.12 * h, 0.13 * self.size))
        s = self.size
        y0 = r.top() + 0.31 * s + self.cap
        for i, line in enumerate(self.lines):
            yb = y0 + i * s * self.lead
            dtext(c, res, line, r.centerX(), yb + s * 0.022, s, self.font, paint(emb, 0.8), self.track, "center")
            dtext(c, res, line, r.centerX(), yb, s, self.font, paint(ink, 1.0), self.track, "center")
        c.restore()


class Glow(It):
    """Type straight on the panel, lit: a soft halo and a bright core (amber for figures, cream for notes)."""
    z = 70

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=CREAM, glow=None, font="plate", align="center", track=0.03,
                 max_w=None, t_out=None, away=None, pulses=(), halo=0.45, sound=False):
        super().__init__(t_in, t_out, None, sound)
        self.text, self.x, self.y, self.rgb, self.font, self.align, self.track = text, x, y, rgb, font, align, track
        self.size = min(size, fit(text, max_w, font, track)) if max_w else size
        self.glow, self.away, self.pulses, self.halo, self.sound = glow, away, pulses, halo, sound

    def width(self):
        return mw(self.text, self.size, self.font, self.track)

    def box(self):
        w = self.width()
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        return skia.Rect.MakeLTRB(x0, self.y - mcap(self.font, self.size), x0 + w, self.y)

    def bounds(self, res):
        return self.box().makeOutset(400, 400)

    def cues(self):
        return [("tick", self.t_in, 0.12, {})] if (self.sound and self.t_in > 0) else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= -1 else ramp(t, self.t_in, 0.32)
        dy = (1 - ease_out_cubic(u)) * 0.18 * self.size
        k = 1 + 0.6 * sum(bump(t, p_, 0.05, 0.55) for p_ in self.pulses)
        s = self.size
        if self.glow is not None:
            dtext(c, res, self.text, self.x, self.y + dy, s, self.font, screen(self.glow, min(1.0, self.halo * a * k),
                                                                              blur=s * 0.16), self.track, self.align)
        dtext(c, res, self.text, self.x + s * 0.02, self.y + dy + s * 0.03, s, self.font,
              paint((0, 0, 0), 0.7 * a, blur=s * 0.05), self.track, self.align)
        rgb = self.rgb if k <= 1.001 else tuple(min(255, v + (255 - v) * (k - 1) * 0.6) for v in self.rgb)
        dtext(c, res, self.text, self.x, self.y + dy, s, self.font, paint(rgb, a), self.track, self.align)


# ------------------------------------------------------------------ nixie tubes
class Nixie(It):
    """A row of nixie tubes. (x, y) = centre (or left with align='left') and TOP of the glass. One tube per
    character; ',' and '.' light the previous tube's decimal point. land: the digits strike on (a short ignition
    flicker) at that time; before it the tubes are unlit (no figure). value: t -> text, a live meter."""
    z = 66

    def __init__(self, x, y, h, text, t_in=-5.0, land=None, align="center", value=None, flares=(), t_out=None,
                 away=None, sound=True, lit_from=None):
        super().__init__(t_in, t_out, None, sound)
        self.h, self.land, self.value, self.flares, self.away, self.sound = h, land, value, flares, away, sound
        self.lit_from = lit_from or {}
        self.cells = self.parse(text)
        self.tw, self.gap = 0.52 * h, 0.07 * h
        n = len(self.cells)
        self.W = n * self.tw + (n - 1) * self.gap
        self.x0 = x - self.W / 2 if align == "center" else x
        self.y = y

    @staticmethod
    def parse(text):
        cells = []
        for ch in text:
            if ch in ",." and cells:
                cells[-1][1] = True
            else:
                cells.append([ch, False])
        return cells

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.h * 0.5, self.y - self.h * 0.5, self.x0 + self.W + self.h * 0.5,
                                  self.y + self.h * 1.5)

    def cues(self):
        out = []
        if self.sound and self.land is not None and self.land > 0:
            out.append(("click", self.land, 0.35, {}))
            out.append(("tick", self.land + 0.06, 0.2, {}))
        return out

    def lit(self, t, t0):
        if t0 is None:
            return 1.0
        if t < t0:
            return 0.0
        d = t - t0
        if d > 0.17:
            return 1.0
        pat = [0.75, 0.12, 1.0, 0.4, 0.9, 1.0]
        return pat[min(len(pat) - 1, int(d / 0.03))]

    def tube_rect(self, i):
        return skia.Rect.MakeXYWH(self.x0 + i * (self.tw + self.gap), self.y, self.tw, self.h)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        h, tw = self.h, self.tw
        cells = self.cells if self.value is None else self.parse(self.value(t))
        k_fl = 1 + 0.35 * sum(bump(t, f_, 0.04, 0.6) for f_ in self.flares)
        f = res.font("nixie", 0.70 * h)
        fsm = res.font("nixie", 0.46 * h)
        c.saveLayerAlpha(self.bounds(res), int(255 * a))
        for i, (ch, dp) in enumerate(cells):
            r = self.tube_rect(i)
            t0 = self.lit_from.get(i, self.land)
            k = self.lit(t, t0) * k_fl
            cx, cy = r.centerX(), r.centerY()
            # the socket
            base = skia.Rect.MakeXYWH(r.left() - 0.05 * h, r.bottom() - 0.03 * h, tw + 0.1 * h, 0.14 * h)
            c.drawRect(base.makeOffset(0.02 * h, 0.04 * h), paint((0, 0, 0), 0.6, blur=0.04 * h))
            c.drawRRect(skia.RRect.MakeRectXY(base, 0.03 * h, 0.03 * h),
                        lin(base.left(), 0, base.right(), 0, [(30, 26, 24), (70, 62, 56), (24, 20, 18)], [0, 0.35, 1]))
            c.drawRect(skia.Rect.MakeXYWH(base.left(), base.top(), base.width(), 0.012 * h), paint((150, 140, 128), 0.5))
            # the glass envelope: domed top
            glass = skia.RRect()
            glass.setRectRadii(r, [skia.Point(tw / 2, tw / 2), skia.Point(tw / 2, tw / 2),
                                   skia.Point(0.06 * h, 0.06 * h), skia.Point(0.06 * h, 0.06 * h)])
            c.drawRRect(glass, paint((0, 0, 0), 0.5, blur=0.05 * h))
            c.drawRRect(glass, paint((16, 12, 11), 0.94))
            c.save(); c.clipRRect(glass, True)
            if k > 0.01:
                add_glow(c, cx, cy + 0.05 * h, 0.62 * h, NIXIE, 0.28 * k, sy=1.25)
            inner = skia.Rect.MakeXYWH(r.left() + 0.08 * tw, r.top() + 0.18 * h, tw * 0.84, h * 0.74)
            c.save(); c.clipRect(inner)
            tile_rect(c, tex(res, "mesh", 256), inner, 0.23 * h, tinted((96, 84, 76) if k <= 0.01 else (150, 96, 60),
                                                                     0.5))
            c.restore()
            # the glowing cathode
            if k > 0.01 and ch != " ":
                fnt, sz = (fsm, 0.46 * h) if ch == "%" else (f, 0.70 * h)
                gw = sum(fnt.getWidths(fnt.textToGlyphs(ch)))
                gb = fnt.getPath(fnt.textToGlyphs(ch)[0]).computeTightBounds()
                bx = cx - gw / 2
                by = cy + 0.03 * h - (gb.top() + gb.bottom()) / 2
                for blur, al, rgb in ((0.11 * h, 0.55, NIXIE), (0.035 * h, 0.85, NIXIE), (0.0, 1.0, NIXIE_C)):
                    p = screen(rgb, min(1.0, al * k), blur=blur) if blur else paint(rgb, min(1.0, al * k))
                    c.drawString(ch, bx, by, fnt, p)
            if dp and k > 0.01:
                px, py = r.right() - 0.13 * tw, r.top() + 0.86 * h
                c.drawCircle(px, py, 0.05 * h, screen(NIXIE, 0.6 * k, blur=0.04 * h))
                c.drawCircle(px, py, 0.026 * h, paint(NIXIE_C, min(1.0, k)))
            # reflections on the glass
            c.drawRect(skia.Rect.MakeXYWH(r.left() + 0.1 * tw, r.top() + 0.12 * h, 0.12 * tw, 0.8 * h),
                       lin(r.left(), 0, r.left() + 0.25 * tw, 0, [(255, 255, 255, 0), (255, 255, 255, 40),
                                                                  (255, 255, 255, 0)]))
            c.restore()
            c.drawRRect(glass, paint((230, 220, 210), 0.26, stroke=0.012 * h))
            c.drawCircle(cx - 0.18 * tw, r.top() + 0.22 * tw, 0.06 * tw, paint((255, 255, 255), 0.25, blur=0.03 * tw))
        c.restore()


# ------------------------------------------------------------------ jacks, lamps, cords, keys
LAMP_SPRITES = {"off": "lamp_off", "amber": "lamp_amber", "white": "lamp_white", "red": "lamp_red"}


def draw_lamp(c, res, x, y, r, kind, a=1.0, glow=1.0):
    """r = the bezel's outer radius."""
    side = r / 0.275
    rect = skia.Rect.MakeXYWH(x - side / 2, y - side / 2, side, side)
    c.drawImageRect(tex(res, LAMP_SPRITES["off"], 128), rect, SAMPLING, alpha_paint(a))
    if kind != "off" and glow > 0.01:
        c.drawImageRect(tex(res, LAMP_SPRITES[kind], 128), rect, SAMPLING, alpha_paint(a * min(1.0, glow)))
        if glow > 1.0:
            p = alpha_paint(a * min(1.0, glow - 1.0)); p.setBlendMode(skia.BlendMode.kScreen)
            c.drawImageRect(tex(res, LAMP_SPRITES[kind], 128), rect, SAMPLING, p)


class Jack(It):
    """A big jack: nickel ferrule and bore, its jewel lamp above. lamp = [(t, kind)] steps (kind off / amber /
    white / red); flashes = [t] brief brightenings."""
    z = 55

    def __init__(self, x, y, r, t_in=-5.0, lamp=(), flashes=(), lamp_dy=None, lamp_r=None, t_out=None, away=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.r = x, y, r
        self.lamp = sorted(lamp) or [(-5.0, "off")]
        self.flashes, self.away = flashes, away
        self.lamp_dy = lamp_dy if lamp_dy is not None else -2.15 * r
        self.lamp_r = lamp_r or 0.78 * r

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 4 * self.r, self.y + self.lamp_dy - 3 * self.r, self.x + 4 * self.r,
                                  self.y + 3 * self.r)

    def cues(self):
        return [("tick", t_, 0.12, {}) for t_, k in self.lamp if t_ > 0 and k != "off"]

    def lamp_at(self, t):
        kind, t0 = self.lamp[0][1], self.lamp[0][0]
        prev = "off"
        for t_, k in self.lamp:
            if t >= t_:
                prev, kind, t0 = kind, k, t_
        return kind, prev, ramp(t, t0, 0.08)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + 0.12 * r, y + 0.2 * r, 1.08 * r, paint((0, 0, 0), 0.65 * a, blur=0.3 * r))
        c.drawCircle(x, y, r, lin(x - r, y - r, x + r, y + r, [(240, 240, 242, int(255 * a)), (160, 160, 166, int(255 * a)),
                                                               (66, 66, 70, int(255 * a))]))
        c.drawCircle(x, y, 0.8 * r, lin(x - r, y - r, x + r, y + r, [(60, 58, 58, int(255 * a)), (120, 118, 120, int(255 * a))]))
        c.drawCircle(x, y, 0.52 * r, paint((5, 4, 4), a))
        c.drawCircle(x - 0.3 * r, y - 0.36 * r, 0.16 * r, paint((255, 255, 255), 0.35 * a, blur=0.1 * r))
        kind, prev, u = self.lamp_at(t)
        fl = 1 + sum(bump(t, f_, 0.04, 0.45) for f_ in self.flashes)
        ly = y + self.lamp_dy
        if u < 1.0 and prev != "off":
            draw_lamp(c, res, x, ly, self.lamp_r, prev, a, (1 - u))
        draw_lamp(c, res, x, ly, self.lamp_r, kind, a, u * fl)
        if kind != "off":
            add_glow(c, x, ly, self.lamp_r * 3.2, AMBER if kind == "amber" else WHITE_L if kind == "white" else (255, 60, 40),
                     0.18 * a * u * fl)


def plug_disc(c, x, y, r, rgb, a=1.0):
    c.drawCircle(x + 0.1 * r, y + 0.18 * r, 1.05 * r, paint((0, 0, 0), 0.6 * a, blur=0.28 * r))
    c.drawCircle(x, y, r, lin(x - r, y - r, x + r, y + r, [(230, 230, 234, int(255 * a)), (120, 120, 126, int(255 * a)),
                                                           (60, 60, 64, int(255 * a))]))
    c.drawCircle(x, y, 0.82 * r, rad(x - 0.25 * r, y - 0.3 * r, 1.1 * r, [shade(rgb, 1.5) + (int(255 * a),),
                                                                          rgb + (int(255 * a),),
                                                                          shade(rgb, 0.45) + (int(255 * a),)],
                                     [0.0, 0.45, 1.0]))
    c.drawCircle(x, y, 0.26 * r, paint(shade(rgb, 0.4), a))
    c.drawCircle(x - 0.3 * r, y - 0.34 * r, 0.14 * r, paint((255, 255, 255), 0.4 * a, blur=0.08 * r))


class Cord(It):
    """A cloth cord from plug a (seated from t_in) to b: the free plug travels along the hanging curve and seats
    at b at t_in + dur. pulses = [(t0, dur, rgb, n, gap, dir)]: sparks running along it (dir 1: a -> b)."""
    z = 58

    def __init__(self, a, b, c1, c2, t_in, dur=0.7, rgb=CORD_R, w=46.0, plug_r=105.0, pulses=(), t_out=None,
                 away=None, sound=True, seated=False, plug_a=True):
        super().__init__(t_in, t_out, None, sound)
        self.a, self.b, self.rgb, self.w, self.plug_r, self.dur = a, b, rgb, w, plug_r, dur
        self.pulses, self.away, self.seated, self.plug_a, self.sound = pulses, away, seated, plug_a, sound
        p = skia.Path()
        p.moveTo(*a)
        p.cubicTo(c1[0], c1[1], c2[0], c2[1], b[0], b[1])
        self.path = p
        self.len = skia.PathMeasure(p, False).getLength()

    def at(self, s):
        pos, tan = skia.PathMeasure(self.path, False).getPosTan(max(0.0, min(1.0, s)) * self.len)
        return pos.x(), pos.y()

    def low_point(self):
        best = (0.0, -1e9, 0.0)
        for i in range(201):
            x, y = self.at(i / 200)
            if y > best[1]:
                best = (x, y, i / 200)
        return best

    def bounds(self, res):
        return self.path.computeTightBounds().makeOutset(400, 400)

    def cues(self):
        if not self.sound or self.seated:
            return []
        return [("slide", self.t_in, 0.2, {}), ("click", self.t_in + self.dur, 0.55, {}),
                ("stamp", self.t_in + self.dur, 0.1, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * (1.0 if self.t_in <= -1 or self.seated else self.appear(t, 0.12))
        if a <= 0.01:
            return
        u = 1.0 if self.seated else ease_in_out(ramp(t, self.t_in, self.dur))
        part = partial_path(self.path, u) if u < 1 else self.path
        w = self.w
        if u > 0.005:
            sh = skia.Path(part); sh.offset(w * 0.5, w * 0.9)
            c.drawPath(sh, paint((0, 0, 0), 0.55 * a, stroke=w * 1.2, blur=w * 0.6))
            c.drawPath(part, paint(shade(self.rgb, 0.45), a, stroke=w * 1.12))
            c.drawPath(part, paint(self.rgb, a, stroke=w))
            wv = paint(shade(self.rgb, 0.55), 0.45 * a, stroke=w * 0.78)
            wv.setPathEffect(skia.DashPathEffect.Make([w * 0.22, w * 0.3], 0.0))
            c.drawPath(part, wv)
            hl = skia.Path(part); hl.offset(-w * 0.12, -w * 0.2)
            c.drawPath(hl, paint(shade(self.rgb, 1.7), 0.35 * a, stroke=w * 0.22))
        # sparks
        for (t0, d, rgb_, n, gap, dr) in self.pulses:
            for k in range(n):
                s = (t - t0 - k * gap) / d
                if 0.0 <= s <= 1.0:
                    s2 = s if dr > 0 else 1 - s
                    if s2 > u:
                        continue
                    px, py = self.at(s2)
                    env = min(1.0, s / 0.08, (1 - s) / 0.08)
                    add_glow(c, px, py, w * 3.2, rgb_, 0.75 * a * env)
                    c.drawCircle(px, py, w * 0.42, paint(tuple(min(255, v + 70) for v in rgb_), a * env))
        if self.plug_a:
            plug_disc(c, self.a[0], self.a[1], self.plug_r, self.rgb if self.rgb != CORD_K else (40, 36, 34), a)
        ex, ey = self.at(u)
        if u < 1:                                        # the travelling plug, a little lifted (bigger)
            lift = 1 + 0.15 * math.sin(math.pi * u)
            plug_disc(c, ex, ey, self.plug_r * lift, self.rgb if self.rgb != CORD_K else (40, 36, 34), a)
        else:
            plug_disc(c, ex, ey, self.plug_r, self.rgb if self.rgb != CORD_K else (40, 36, 34), a)


class LampField(It):
    """1 lamp = 1 search. cols x rows jewel lamps from (x0, y0) (top-left lamp centre), pitch apart; they light
    amber in a diagonal sweep from t_sweep; the last n_white (in reading order) turn white from t_white; a ripple
    runs across from t_ripple."""
    z = 55

    def __init__(self, x0, y0, cols, rows, pitch, r, t_sweep, sweep_dur, n_white, t_white, white_dur=0.35,
                 t_ripple=None, t_out=None, away=None):
        super().__init__(t_sweep - 0.4, t_out, None, True)
        self.x0, self.y0, self.cols, self.rows, self.pitch, self.r = x0, y0, cols, rows, pitch, r
        self.t_sweep, self.sweep_dur, self.n_white, self.t_white, self.white_dur = t_sweep, sweep_dur, n_white, \
            t_white, white_dur
        self.t_ripple, self.away = t_ripple, away
        self.N = cols * rows

    def rect(self):
        return skia.Rect.MakeLTRB(self.x0 - self.pitch / 2, self.y0 - self.pitch / 2,
                                  self.x0 + (self.cols - 0.5) * self.pitch, self.y0 + (self.rows - 0.5) * self.pitch)

    def bounds(self, res):
        return self.rect().makeOutset(300, 300)

    def cues(self):
        out = [("ticks", self.t_sweep, 0.12, {}), ("shimmer", self.t_sweep + 0.1, 0.06, {}),
               ("click", self.t_white, 0.3, {})]
        if self.t_ripple:
            out.append(("shimmer", self.t_ripple, 0.07, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0.01:
            return
        side = self.r / 0.275
        off = tex(res, "lamp_off", 128)
        amb = tex(res, "lamp_amber", 128)
        wht = tex(res, "lamp_white", 128)
        pa = alpha_paint(a)
        diag = self.rows + self.cols - 2
        first_w = self.N - self.n_white
        bright = skia.Paint(AntiAlias=True); bright.setBlendMode(skia.BlendMode.kScreen)
        for i in range(self.N):
            rw, cl = divmod(i, self.cols)
            x, y = self.x0 + cl * self.pitch, self.y0 + rw * self.pitch
            rect = skia.Rect.MakeXYWH(x - side / 2, y - side / 2, side, side)
            ti = self.t_sweep + self.sweep_dur * (rw + cl) / diag
            lit = ramp(t, ti, 0.08)
            c.drawImageRect(off, rect, SAMPLING, pa)
            if lit <= 0.0:
                continue
            white = 0.0
            if i >= first_w:
                tw_ = self.t_white + self.white_dur * (i - first_w) / max(1, self.n_white - 1)
                white = ramp(t, tw_, 0.06)
            if white < 1.0:
                c.drawImageRect(amb, rect, SAMPLING, alpha_paint(a * lit * (1 - white)))
            if white > 0.0:
                c.drawImageRect(wht, rect, SAMPLING, alpha_paint(a * white))
            if self.t_ripple and white <= 0.0:
                rp = bump(t, self.t_ripple + 0.7 * cl / self.cols + 0.15 * rw / self.rows, 0.06, 0.32)
                if rp > 0.01:
                    bright.setAlphaf(min(1.0, a * rp))
                    c.drawImageRect(amb, rect, SAMPLING, bright)
        k = ramp(t, self.t_sweep, self.sweep_dur)
        if k > 0:
            rr = self.rect()
            add_glow(c, rr.centerX(), rr.centerY(), rr.width() * 0.62, AMBER, 0.10 * a * k, sy=0.7)


class LeverKey(It):
    """A chrome lever key seen from the front: a round escutcheon and a bat handle that points up (state 1, ON)
    or down (state 0, OFF); flips = [(t, state)] snap over 0.14 s."""
    z = 62

    def __init__(self, x, y, s, t_in=-5.0, flips=(), state0=1, t_out=None, away=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.s, self.flips, self.state0, self.away = x, y, s, sorted(flips), state0, away

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s, self.y - 1.3 * self.s, 2 * self.s, 2.6 * self.s)

    def cues(self):
        return [("click", t_, 0.6, {}) for t_, _ in self.flips if t_ > 0]

    def pos(self, t):
        v = 1.0 if self.state0 else -1.0
        for t_, st in self.flips:
            target = 1.0 if st else -1.0
            if t >= t_:
                u = ease_in_out(ramp(t, t_, 0.14))
                v = v + (target - v) * u
        return v

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        x, y, s = self.x, self.y, self.s
        R = 0.42 * s
        c.drawCircle(x + 0.05 * s, y + 0.08 * s, R * 1.05, paint((0, 0, 0), 0.6 * a, blur=0.08 * s))
        c.drawCircle(x, y, R, lin(x - R, y - R, x + R, y + R, [(236, 236, 240, int(255 * a)), (150, 150, 156, int(255 * a)),
                                                               (70, 70, 76, int(255 * a))]))
        c.drawCircle(x, y, R * 0.86, lin(x - R, y - R, x + R, y + R, [(120, 120, 126, int(255 * a)), (200, 200, 206, int(255 * a))]))
        for ang in (45, 135, 225, 315):
            screw(c, x + 0.66 * R * math.cos(math.radians(ang)), y + 0.66 * R * math.sin(math.radians(ang)), 0.07 * R, a)
        slot = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 0.12 * s, y - 0.3 * s, 0.24 * s, 0.6 * s), 0.1 * s, 0.1 * s)
        c.drawRRect(slot, paint((10, 9, 9), a))
        v = self.pos(t)                                          # +1 up, -1 down
        L = 0.95 * s * v
        ex, ey = x, y - L
        wb, we = 0.18 * s, 0.30 * s
        p = skia.Path()
        p.moveTo(x - wb / 2, y); p.lineTo(ex - we / 2, ey); p.lineTo(ex + we / 2, ey); p.lineTo(x + wb / 2, y); p.close()
        c.drawPath(p, paint((0, 0, 0), 0.5 * a, blur=0.05 * s))
        c.drawPath(p, lin(x - we / 2, 0, x + we / 2, 0, [(110, 110, 116, int(255 * a)), (250, 250, 252, int(255 * a)),
                                                         (140, 140, 146, int(255 * a)), (70, 70, 76, int(255 * a))],
                          [0.0, 0.35, 0.65, 1.0]))
        c.drawOval(skia.Rect.MakeXYWH(ex - we * 0.62, ey - we * 0.42, we * 1.24, we * 0.84),
                   lin(ex - we, 0, ex + we, 0, [(120, 120, 126, int(255 * a)), (255, 255, 255, int(255 * a)),
                                                (110, 110, 116, int(255 * a))]))


class Ticket(It):
    """A manila toll ticket clipped to the panel. (x, top) = the clip; rows = dicts(text, dy, size, font, rgb,
    t, align ('left' | 'center'), max_w); stamp = dict(text, fx, fy, size, rot, t) in violet."""
    z = 60

    def __init__(self, x, top, w, h, t_in, rows, stamp=None, rot=0.0, t_out=None, away=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.top, self.w, self.h, self.rows, self.stamp, self.rot, self.away = x, top, w, h, rows, stamp, \
            rot, away
        for r_ in rows:
            if r_.get("max_w"):
                r_["size"] = min(r_["size"], fit(r_["text"], r_["max_w"], r_.get("font", "plate"), r_.get("track", 0.02)))

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.top - 500, self.w + 600, self.h + 800)

    def cues(self):
        out = [("slide", self.t_in, 0.22, {})]
        if self.stamp:
            out.append(("stamp", self.stamp["t"], 0.45, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.18)
        if a <= 0.01:
            return
        u = ramp(t, self.t_in, 0.4)
        dy = -(1 - ease_out_back(u, 1.6)) * 160.0
        d = max(0.0, t - self.t_in)
        sw = 2.2 * math.exp(-d * 2.2) * math.sin(d * 7.5) if d < 3 else 0.0
        c.save()
        c.translate(self.x, self.top + dy); c.rotate(self.rot + sw)
        w, h = self.w, self.h
        r = skia.Rect.MakeXYWH(-w / 2, 60.0, w, h)
        c.saveLayerAlpha(r.makeOutset(400, 400), int(255 * a))
        c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(30, 50).makeOutset(w * 0.04, h * 0.08), SAMPLING,
                        alpha_paint(0.9))
        c.drawRect(r, lin(0, r.top(), 0, r.bottom(), [shade(MANILA, 1.06), MANILA, shade(MANILA, 0.9)]))
        pm = skia.Paint(); pm.setBlendMode(skia.BlendMode.kMultiply)
        c.save(); c.clipRect(r)
        tile_rect(c, tex(res, "ivory", 256), r, 520.0, pm)
        yy = r.top() + 0.2 * h
        while yy < r.bottom() - 40:
            c.drawLine(r.left() + 60, yy, r.right() - 60, yy, paint(RULE, 0.32, stroke=5))
            yy += 0.13 * h
        c.drawLine(r.left() + 120, r.top() + 30, r.left() + 120, r.bottom() - 30, paint((200, 80, 70), 0.35, stroke=6))
        c.restore()
        c.drawRect(r, paint((90, 70, 40), 0.5, stroke=4))
        # the clip
        cl = skia.Rect.MakeXYWH(-190, -20, 380, 190)
        c.drawRRect(skia.RRect.MakeRectXY(cl.makeOffset(10, 18), 40, 40), paint((0, 0, 0), 0.55, blur=18))
        c.drawRRect(skia.RRect.MakeRectXY(cl, 40, 40), lin(-190, 0, 190, 0, [(110, 110, 116), (240, 240, 244),
                                                                              (150, 150, 156), (80, 80, 86)],
                                                         [0, 0.35, 0.7, 1]))
        screw(c, 0, 40, 34)
        for row in self.rows:
            ta = ramp(t, row.get("t", self.t_in), 0.2)
            if ta <= 0.01:
                continue
            font, size = row.get("font", "plate"), row["size"]
            al = row.get("align", "left")
            xx = r.left() + 210 if al == "left" else 0.0
            dtext(c, res, row["text"], xx, r.top() + row["dy"], size, font, paint(row.get("rgb", INK), ta * 0.95),
                  row.get("track", 0.02), al)
        if self.stamp:
            st = self.stamp
            sa = ramp(t, st["t"], 0.05)
            if sa > 0:
                k = 1 + 0.25 * (1 - ramp(t, st["t"], 0.12))
                c.save()
                c.translate(r.left() + st["fx"] * w, r.top() + st["fy"] * h); c.rotate(st["rot"]); c.scale(k, k)
                s = st["size"]
                tw_ = mw(st["text"], s, "plate", 0.06)
                box = skia.Rect.MakeXYWH(-tw_ / 2 - 0.45 * s, -0.95 * s, tw_ + 0.9 * s, 1.35 * s)
                pv = paint(VIOLET, 0.82 * sa, stroke=0.07 * s)
                c.drawRRect(skia.RRect.MakeRectXY(box, 0.15 * s, 0.15 * s), pv)
                c.drawRRect(skia.RRect.MakeRectXY(box.makeInset(0.12 * s, 0.12 * s), 0.1 * s, 0.1 * s),
                            paint(VIOLET, 0.6 * sa, stroke=0.025 * s))
                dtext(c, res, st["text"], 0, 0.06 * s + mcap("plate", s) / 2 - 0.42 * s, s, "plate",
                      paint(VIOLET, 0.85 * sa), 0.06, "center")
                c.restore()
        c.restore()
        c.restore()


class PaperTag(It):
    """A manila tag on a string hung from the cord: (ax, ay) the anchor; lines = [(text, size, font, rgb)]."""
    z = 63

    def __init__(self, ax, ay, w, h, lines, t_in, string=300.0, rot=-5.0, t_out=None, away=None):
        super().__init__(t_in, t_out, None, True)
        self.ax, self.ay, self.w, self.h, self.lines, self.string, self.rot, self.away = ax, ay, w, h, lines, string, \
            rot, away

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.ax - self.w, self.ay - 300, 2 * self.w, self.string + self.h + 900)

    def cues(self):
        return [("slide", self.t_in, 0.2, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        d = max(0.0, t - self.t_in)
        u = ease_out_back(ramp(t, self.t_in, 0.45), 1.3)
        sw = self.rot + 7.0 * math.exp(-d * 1.8) * math.sin(d * 6.0)
        L = self.string * u
        c.save(); c.translate(self.ax, self.ay); c.rotate(sw)
        c.saveLayerAlpha(skia.Rect.MakeXYWH(-self.w, -100, 2 * self.w, L + self.h + 600), int(255 * a))
        c.drawLine(0, 0, 0, L + 60, paint((220, 210, 186), 0.9, stroke=9))
        w, h = self.w, self.h
        p = skia.Path()
        p.moveTo(-w * 0.32, L); p.lineTo(w * 0.32, L); p.lineTo(w / 2, L + 0.22 * w); p.lineTo(w / 2, L + h)
        p.lineTo(-w / 2, L + h); p.lineTo(-w / 2, L + 0.22 * w); p.close()
        sh = skia.Path(p); sh.offset(26, 40)
        c.drawPath(sh, paint((0, 0, 0), 0.55, blur=30))
        c.drawPath(p, lin(0, L, 0, L + h, [shade(MANILA, 1.05), MANILA, shade(MANILA, 0.88)]))
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        pm = skia.Paint(); pm.setBlendMode(skia.BlendMode.kMultiply)
        tile_rect(c, tex(res, "ivory", 256), p.computeTightBounds(), 520.0, pm)
        c.restore()
        c.drawPath(p, paint((90, 70, 40), 0.55, stroke=5))
        c.drawCircle(0, L + 0.12 * w, 0.06 * w, paint((170, 150, 110), 1.0))
        c.drawCircle(0, L + 0.12 * w, 0.035 * w, paint((20, 16, 14), 1.0))
        y = L + 0.24 * w
        for text, size, font, rgb in self.lines:
            size = min(size, fit(text, 0.84 * w, font, 0.03))
            y += mcap(font, size) + 0.32 * size
            dtext(c, res, text, 0, y, size, font, paint(rgb, 0.95), 0.03, "center")
        c.restore()
        c.restore()


# ------------------------------------------------------------------ frame furniture
class Band(Item):
    """Bottom: from y down, the plain panel, darkened (captions and fixed lines). Top: a dark fade (player icons)."""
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
            panel_base(c, res, res.view)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 120), (0, 0, 0, 160), (0, 0, 0, 200)], [0.0, 0.3, 1.0]))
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
            dtext(c, res, s, x, y, fs, "note", paint((236, 228, 210), 0.92), 0.0, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global LOOP
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    LOOP = math.floor(dur * 30) / 30
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.04, 1.0, 0.95), grain=0.024, glow=0.32, vignette=0.55,
                curve=0.12, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.18, zmax=1.6, radius=None):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.7 * FH / z, strength)
        return z

    # ------------------------------------------------------------ word times
    t1_twenty, t1_google, t1_apple, t1_tt = W(1, "Twenty"), W(1, "Google"), W(1, "Apple"), W(1, "twenty", 1)
    t2_saf, t2_def, t2_eng = W(2, "Safari's"), W(2, "default"), W(2, "engine")
    t3_search, t3_iph, t3_saf, t3_sends, t3_goo = W(3, "Search"), W(3, "iPhone"), W(3, "Safari"), W(3, "sends"), \
        W(3, "Google")
    t4_goo, t4_pays, t4_apple, t4_share, t4_ad = W(4, "Google"), W(4, "pays"), W(4, "Apple"), W(4, "share"), W(4, "ad")
    t5_about, t5_six, t5_every, t5_sec = W(5, "About"), W(5, "six"), W(5, "every"), W(5, "second")
    t6_why, t6_people, t6_rarely, t6_def = W(6, "Why"), W(6, "People"), W(6, "rarely"), W(6, "default")
    t7_five, t7_iph, t7_rivals = W(7, "five"), W(7, "iPhone"), W(7, "rivals")
    t8_every, t8_ads = W(8, "every"), W(8, "ads")
    t9_fed, t9_judge, t9_wash, t9_ruled, t9_anti = W(9, "federal"), W(9, "judge"), W(9, "Washington"), W(9, "ruled"), \
        W(9, "antitrust")
    t10_goo, t10_app, t10_prev, t10_fair = W(10, "Google"), W(10, "appealing"), W(10, "prevailed"), W(10, "fair")
    t11_tt, t11_court, t11_pay, t11_go, t11_excl = W(11, "twenty"), W(11, "court"), W(11, "payments"), W(11, "go"), \
        W(11, "exclusive")
    t12_one, t12_set, t12_earned, t12_bill = W(12, "one"), W(12, "setting"), W(12, "earned"), W(12, "billions")
    t13_def, t13_worth, t13_check = W(13, "Defaults"), W(13, "worth"), W(13, "Check")
    t14_bec, t14_one, t14_worth = W(14, "because"), W(14, "one"), W(14, "worth")

    # ============================================================ the world
    board = Panel()
    film.items[film.items.index(film.board)] = board
    film.board = board

    BX = 5000.0                                                  # column B
    CW = 1700.0                                                  # half a cluster's width
    SW = 3300.0                                                  # a full-width strip

    # ============================================================ A1 HOOK (frame 0; line 1; the loop)
    QT = -3350.0
    q_size = min(500.0, *[fit(q, SW - 1.9 * 500.0, "plate", 0.03) for q in F.Q_TXT])
    q1 = add(Strip(F.Q_TXT[0], 0.0, 0.0, q_size, w=SW))
    q1.y = QT + q1.h / 2
    q2 = add(Strip(F.Q_TXT[1], 0.0, 0.0, q_size, w=SW))
    q2.y = q1.y + q1.h + 70.0
    NX_H = 1450.0
    NX_T = q2.y + q2.h / 2 + 190.0
    hook_nx = add(Nixie(0.0, NX_T, NX_H, "$20", flares=(t1_twenty - 0.03,), sound=False))
    bil = add(Strip(F.PAY_SHORT.split()[1], 0.0, 0.0, 480.0, w=SW, kind="amber", pulses=(t1_twenty + 0.25,)))
    bil.y = NX_T + NX_H + 0.11 * NX_H + 110.0 + bil.h / 2
    HB = bil.y + bil.h / 2
    yr = add(Glow(F.HOOK_SUB, 0.0, HB + 150.0 + mcap("plate", 300.0), 300.0, rgb=AMBER_T, glow=AMBER,
                  pulses=(t1_tt - 0.05,)))
    src_a, src_b = F.HOOK_SRC.split(f" {F.MID} US v.")
    src_b = "US v." + src_b
    S1Y = yr.y + 250.0
    hk_away = [None]
    hs1 = add(Glow(src_a, 0.0, S1Y, 165.0, font="note", rgb=MUTE, track=0.02, max_w=3300))
    hs2 = add(Glow(src_b, 0.0, S1Y + 215.0, 165.0, font="note", rgb=MUTE, track=0.02, max_w=3300))
    bA = (-CW, QT - 40.0, CW, S1Y + 260.0)
    assert q_size >= 450 and HB < yr.y, (q_size,)

    # ============================================================ A2 ROUTE (lines 2, 3, 12, 13)
    RT = 2050.0
    JY = 3700.0
    SJ = (-950.0, JY)
    GJ = (950.0, JY)
    saf = add(Jack(SJ[0], SJ[1], 150.0, t_in=t2_saf - 0.5, lamp=[(-5.0, "off"), (t3_search, "amber")],
                   flashes=(t3_search, t3_saf)))
    add(Strip("", SJ[0], JY - 900.0, 240.0, t_in=t2_saf - 0.4, lines=F.J_SAFARI.split(" ", 1)))
    goo = add(Jack(GJ[0], GJ[1], 150.0, t_in=t2_saf - 0.45, lamp=[(-5.0, "off"), (t2_def + 0.25, "amber")],
                   flashes=(t3_goo + 0.05,)))
    add(Strip(F.J_GOOGLE, GJ[0], JY - 880.0, 300.0, t_in=t2_saf - 0.35))
    dfl = add(Strip(F.DEFAULT_LAB, GJ[0], JY - 1370.0, 240.0, t_in=t2_def - 0.02, kind="amber",
                    pulses=(t3_goo + 0.05, t12_set - 0.1)))
    rivals = []
    for k_, nm in enumerate(F.J_RIVALS):
        rx = -1230.0 + 820.0 * k_
        ry = 5720.0
        rivals.append(add(Jack(rx, ry, 70.0, t_in=t2_saf - 0.25 + 0.05 * k_, lamp_dy=-150.0, lamp_r=52.0,
                               away=(L(12) - 0.5, None))))
        add(Strip(nm, rx, ry - 400.0, 190.0, t_in=t2_saf - 0.2 + 0.05 * k_, max_w=640.0, sound=False,
                  away=(L(12) - 0.5, None), screws=False))
    cord = add(Cord(SJ, GJ, (SJ[0] + 350.0, JY + 1600.0), (GJ[0] - 350.0, JY + 1600.0), t_in=t2_saf - 0.05,
                    dur=max(0.5, t2_def - t2_saf + 0.15), rgb=CORD_R, w=60.0, plug_r=130.0,
                    pulses=[(t3_search + 0.05, 0.75, AMBER, 3, 0.22, 1), (t12_one - 0.1, 0.8, AMBER, 2, 0.25, 1)]))
    lx, ly, ls = cord.low_point()
    bR = (-CW, JY - 1600.0, CW, 5880.0)
    # line 12: ONE SETTING (a tag on the cord); line 13: the lesson
    tag_ax, tag_ay = cord.at(ls)
    add(PaperTag(tag_ax, tag_ay + 20.0, 1500.0, 900.0, [(F.ONE_SETTING, 320.0, "plate", INK),
                                                        ("$20 BILLION IN 2022", 220.0, "noteb", INK_RED)],
                 t_in=t12_one - 0.15, string=200.0, rot=-3.0))
    LS_Y = 6650.0
    les = add(Strip(F.LESSON_HEAD, 0.0, LS_Y, 330.0, t_in=t13_def - 0.05, w=SW))
    chk = add(Glow(F.LESSON_SUB, 0.0, LS_Y + les.h / 2 + 160.0 + mcap("plate", 380.0), 380.0, t_in=t13_check - 0.05,
                   rgb=AMBER_T, glow=AMBER, sound=True))
    yrs = add(Glow(F.YOURS_TXT, 0.0, chk.y + 330.0, 205.0, t_in=t13_check + 0.1, rgb=CREAM, max_w=3300))
    YJ = yrs.y - 150.0
    bL12 = (-CW, JY - 1620.0, CW, ly + 1250.0)
    bL13 = (-CW, JY + 900.0, CW, YJ + 330.0)

    # ============================================================ A3 PAY (line 4) and the second (line 5)
    PT = 8750.0
    G2, A2 = (-1000.0, PT + 720.0), (1000.0, PT + 720.0)
    add(Jack(G2[0], G2[1], 110.0, t_in=L(4) - 0.6, lamp=[(-5.0, "amber")]))
    add(Strip(F.J_GOOGLE, G2[0], PT + 130.0, 260.0, t_in=L(4) - 0.55, sound=False))
    add(Jack(A2[0], A2[1], 110.0, t_in=L(4) - 0.6, lamp=[(-5.0, "off"), (t4_apple + 0.1, "amber")],
             flashes=(t4_share + 0.4, t5_six)))
    add(Strip("APPLE", A2[0], PT + 130.0, 260.0, t_in=L(4) - 0.55, sound=False))
    coins = [(t4_pays + 0.05 + 0.3 * k_, 0.85, AMBER, 1, 0.0, 1) for k_ in range(14)]
    add(Cord(G2, A2, (G2[0] + 250.0, G2[1] + 1150.0), (A2[0] - 250.0, A2[1] + 1150.0), t_in=L(4) - 0.6,
             rgb=CORD_T, w=48.0, plug_r=100.0, pulses=coins, seated=True))
    rs = add(Strip(F.PAY_HEAD, 0.0, PT + 2000.0, 380.0, t_in=L(4) + 0.1, w=SW, kind="amber",
                   pulses=(t4_share - 0.02,)))
    pl = add(Glow(F.PAY_LINE, 0.0, rs.y + rs.h / 2 + 140.0 + mcap("plate", 220.0), 220.0, t_in=L(4) + 0.3,
                  rgb=CREAM, max_w=3300))
    QY = pl.y + 160.0
    q_lines = ["\u201c\u2026Google pays Apple ", "% of its", "ad revenue on Safari and Chrome.\u201d"]
    add(QuoteSlip(0.0, QY, SW, q_lines, 185.0, t_in=L(4) + 0.5, note=F.REDACT_NOTE))
    bP = (-CW, PT - 30.0, CW, QY + 1000.0)
    # the second
    ST = QY + 2450.0
    s_nx = add(Nixie(0.0, ST, 1250.0, F.SEC_FIG, t_in=L(5) - 0.5, land=t5_six - 0.02,
                     lit_from={0: L(5) - 0.4}))
    ps = add(Glow(f"PER SECOND {F.MID} {F.PAY_YEAR} AVERAGE", 0.0, ST + 1250.0 * 1.11 + 150.0 + mcap("plate", 250.0),
                  250.0, t_in=t5_every - 0.05, rgb=AMBER_T, glow=AMBER))
    sh_ = add(Glow(F.SEC_HEAD, 0.0, ps.y + 330.0, 200.0, t_in=L(5) - 0.1, rgb=CREAM, max_w=3300))
    t_run = t5_six - 0.02                                       # counts from the moment $634 lands

    def run_val(t, t0=t_run):
        v = int(max(0.0, t - t0) * F.PER_SEC)
        return "$" + f"{min(v, 999_999):6d}"                    # blank (unlit) leading tubes, no separators
    add(Nixie(0.0, sh_.y + 110.0, 470.0, "$000000", t_in=L(5) - 0.1, value=run_val, sound=False))
    mth = add(Glow(F.SEC_MATH, 0.0, sh_.y + 110.0 + 470.0 * 1.11 + 230.0, 155.0, t_in=t5_sec, font="note", rgb=MUTE,
                   max_w=3300))
    bS = (-CW, ST - 40.0, CW, mth.y + 80.0)

    # ============================================================ B1 LAMPS (lines 6-8)
    LT = 12750.0
    ads = add(Strip(F.ADS_LAB, BX, LT, 250.0, t_in=t8_every - 0.05, w=SW, kind="amber", pulses=(t8_ads,)))
    lh = add(Strip(F.LAMP_HEAD, BX, LT + 520.0, 300.0, t_in=L(6) - 0.5, w=SW))
    lk = add(Glow(F.LAMP_KEY, BX, lh.y + lh.h / 2 + 120.0 + mcap("plate", 200.0), 200.0, t_in=L(6) - 0.35, rgb=CREAM))
    PITCH = 80.0
    FX0 = BX - 20 * PITCH + PITCH / 2
    FY0 = lk.y + 200.0 + PITCH / 2
    field = add(LampField(FX0, FY0, 40, 25, PITCH, 30.0, t_sweep=L(6) + 0.3, sweep_dur=max(0.8, t6_def - L(6) - 0.3),
                          n_white=F.LAMPS_RIVAL, t_white=t7_five - 0.05, white_dur=0.4, t_ripple=t8_every))
    FB = FY0 + 24 * PITCH + PITCH / 2
    NT = FB + 200.0
    gone8 = (t8_every - 0.3, None)
    pct = add(Nixie(BX - CW, NT, 960.0, F.RIVAL_TXT, align="left", t_in=L(7) - 0.4, land=t7_five - 0.02, away=gone8))
    RX = BX - CW + pct.W + (CW - (-CW + pct.W)) / 2
    rwid = BX + CW - (BX - CW + pct.W) - 120.0
    rl = add(Strip(F.RIVAL_LAB, RX, NT + 190.0, 240.0, t_in=t7_five + 0.1, kind="ivory", max_w=rwid - 200.0,
                   away=gone8))
    add(Glow(F.LAMP_R, RX, rl.y + rl.h / 2 + 110.0 + mcap("plate", 210.0), 210.0, t_in=t7_rivals - 0.1, rgb=WHITE_L,
             glow=WHITE_L, max_w=rwid, away=gone8))
    add(Glow(F.LAMP_G, RX, rl.y + rl.h / 2 + 430.0 + mcap("plate", 210.0), 210.0, t_in=t7_rivals + 0.15, rgb=AMBER_T,
             glow=AMBER, max_w=rwid, away=gone8))
    lsrc = add(Glow(F.RIVAL_SRC, BX, NT + 960.0 * 1.11 + 230.0, 155.0, t_in=t7_five + 0.3, font="note", rgb=MUTE,
                    max_w=3300, away=gone8))
    bF = (BX - CW, lh.y - lh.h / 2 - 30.0, BX + CW, lsrc.y + 80.0)
    bF8 = (BX - CW, LT - 200.0, BX + CW, FB + 60.0)

    # ============================================================ B2 COURT (lines 9-10)
    CT = 5350.0
    t1w, t1h = SW, 2080.0
    add(Ticket(BX, CT, t1w, t1h, t_in=L(9) - 0.25, rot=-0.6, rows=[
        dict(text=F.CT_HEAD, dy=330.0, size=250.0, max_w=2000.0),
        dict(text=F.CT_JUDGE, dy=640.0, size=220.0, max_w=2000.0, t=t9_judge - 0.1),
        dict(text=F.CT_RULING[0], dy=1080.0, size=300.0, font="head", rgb=INK_RED, max_w=2880.0, t=t9_ruled - 0.05),
        dict(text=F.CT_RULING[1], dy=1420.0, size=300.0, font="head", rgb=INK_RED, max_w=2880.0, t=t9_anti - 0.08),
        dict(text=F.CT_NOTE, dy=1740.0, size=170.0, font="note", rgb=(90, 76, 60), t=t9_anti + 0.25),
    ], stamp=dict(text=F.CT_DATE, fx=0.79, fy=0.16, size=215.0, rot=-8.0, t=t9_wash - 0.05)))
    C2T = CT + t1h + 1750.0
    t2h = 1800.0
    add(Ticket(BX, C2T, t1w, t2h, t_in=L(10) - 0.2, rot=0.5, rows=[
        dict(text=F.AP_HEAD, dy=380.0, size=320.0, font="head", max_w=2880.0),
        dict(text=F.AP_QUOTE[0], dy=760.0, size=240.0, max_w=2880.0, t=t10_prev - 0.15),
        dict(text=F.AP_QUOTE[1], dy=1030.0, size=240.0, max_w=2880.0, t=t10_prev - 0.15),
        dict(text="GOOGLE'S BRIEF TO THE D.C. CIRCUIT, MAY 2026", dy=1380.0, size=165.0, font="note",
             rgb=(90, 76, 60), max_w=2880.0, t=t10_fair),
        dict(text="APPEAL PENDING AS OF DEC 2026", dy=1600.0, size=165.0, font="note", rgb=(90, 76, 60),
             max_w=2880.0, t=t10_fair + 0.1),
    ]))
    bC1 = (BX - CW, CT - 60.0, BX + CW, CT + 60.0 + t1h + 80.0)
    bC2 = (BX - CW, C2T - 60.0, BX + CW, C2T + 60.0 + t2h + 80.0)

    # ============================================================ B3 KEYS (line 11)
    KT = 1300.0
    fj = add(Strip(F.FJ_HEAD, BX, KT, 330.0, t_in=L(11) - 0.45, w=SW))
    fjd = add(Glow(f"{F.FJ_DATE_TXT} {F.MID} US DISTRICT COURT, D.C.", BX, fj.y + fj.h / 2 + 140.0 +
                   mcap("plate", 210.0), 210.0, t_in=t11_tt - 0.1, rgb=CREAM, max_w=3300))
    KY = fjd.y + 1000.0
    K1, K2 = BX - 900.0, BX + 900.0
    add(LeverKey(K1, KY, 620.0, t_in=L(11) - 0.4))
    add(LeverKey(K2, KY, 620.0, t_in=L(11) - 0.4, flips=[(t11_excl + 0.05, 0)]))
    for kx in (K1, K2):
        add(Glow(F.KEY_ON, kx + 430.0, KY - 330.0, 210.0, t_in=L(11) - 0.3, rgb=CREAM, align="left"))
        add(Glow(F.KEY_OFF, kx + 430.0, KY + 330.0 + mcap("plate", 210.0), 210.0, t_in=L(11) - 0.3, rgb=CREAM,
                 align="left"))
    add(Jack(K1 - 470.0, KY - 330.0, 1.0, t_in=L(11) - 0.3, lamp=[(-5.0, "amber")], lamp_dy=0.0, lamp_r=62.0))
    add(Jack(K2 - 470.0, KY - 330.0, 1.0, t_in=L(11) - 0.3, lamp=[(-5.0, "amber"), (t11_excl + 0.1, "off")],
             lamp_dy=0.0, lamp_r=62.0))
    k1s = add(Strip(F.KEY_PAY, K1, KY + 820.0, 250.0, t_in=t11_pay - 0.1))
    add(Strip(F.KEY_EXCL, K2, KY + 820.0, 250.0, t_in=t11_pay))
    RY = k1s.y + k1s.h / 2 + 170.0 + mcap("plate", 240.0)
    add(Glow(F.FJ_RULES[0], BX, RY, 240.0, t_in=t11_go + 0.05, rgb=AMBER_T, glow=AMBER, max_w=3300))
    add(Glow(F.FJ_RULES[1], BX, RY + 330.0, 240.0, t_in=t11_excl + 0.15, rgb=AMBER_T, glow=AMBER, max_w=3300))
    bK = (BX - CW, KT - 230.0, BX + CW, RY + 420.0)

    # ============================================================ the frame (stiles and rails)
    add(Rails([(-2210.0, -6000.0, -2090.0, 18000.0), (2440.0, -6000.0, 2580.0, 18000.0),
               (7090.0, -6000.0, 7210.0, 18000.0),
               (-2090.0, 1620.0, 2440.0, 1720.0), (-2090.0, PT - 450.0, 2440.0, PT - 350.0),
               (-2090.0, ST - 900.0, 2440.0, ST - 800.0),
               (2580.0, 4840.0, 7090.0, 4940.0), (2580.0, LT - 650.0, 7090.0, LT - 550.0)]))

    # ============================================================ lights
    def win(a, b, lo=0.25):
        return [(-5.0, lo), (a - 0.4, lo), (a, 1.0), (b, 1.0), (b + 0.5, lo)]
    add(Lights([
        ([(-5.0, 0.0, -1500.0)], 3800.0, WARM, 0.13, 1.2, [(-5.0, 1.0)]),
        ([(-5.0, 0.0, NX_T + NX_H / 2)], 1900.0, NIXIE, 0.12, 0.8, [(-5.0, 1.0)]),
        ([(-5.0, 0.0, 4200.0)], 3600.0, WARM, 0.11, 1.1, win(L(2), E(3) + 0.3)),
        ([(-5.0, 0.0, 4800.0)], 3600.0, WARM, 0.11, 1.1, win(L(12), E(13) + 0.3, 0.0)),
        ([(-5.0, 0.0, PT + 1500.0)], 3600.0, WARM, 0.11, 1.1, win(L(4), E(4) + 0.3)),
        ([(-5.0, 0.0, ST + 900.0)], 3000.0, NIXIE, 0.10, 1.1, win(L(5), E(5) + 0.3)),
        ([(-5.0, BX, FY0 + 1000.0)], 3600.0, WARM, 0.12, 1.0, win(L(6), E(8) + 0.3)),
        ([(-5.0, BX, CT + 1800.0)], 3800.0, WARM, 0.11, 1.2, win(L(9), E(10) + 0.3)),
        ([(-5.0, BX, KY)], 3600.0, WARM, 0.11, 1.1, win(L(11), E(11) + 0.3)),
    ]))

    # ============================================================ camera
    z0 = frame(0.0, *bA, rot=-0.1, light=(0.0, NX_T + 300))
    sh = lambda b, dx=0.0, dy=0.0: (b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)     # noqa: E731
    frame(t1_twenty + 0.35, *sh(bA, -30.0, 20.0), rot=-0.18, k=1.025, light=(0.0, NX_T + 500))
    frame(t1_apple + 0.1, *sh(bA, 20.0, 40.0), rot=-0.08, k=1.04, light=(0.0, NX_T + 700))
    frame(E(1) - 0.05, *sh(bA, 30.0, 60.0), rot=0.0, k=1.05, light=(0.0, HB))
    # A2 ROUTE
    frame(t2_saf + 0.25, *bR, rot=0.08, light=(0.0, 3600.0))
    frame(t2_def + 0.3, *sh(bR, -40.0, 60.0), rot=0.05, k=1.02, light=(-400.0, 4300.0))
    frame(t3_iph + 0.1, *sh(bR, -60.0, 80.0), rot=-0.04, k=1.03, light=(-300.0, 4000.0))
    frame(t3_goo + 0.25, *sh(bR, -90.0, 120.0), rot=-0.08, k=1.05, light=(-700.0, 4700.0))
    frame(E(3) + 0.05, *sh(bR, -100.0, 130.0), rot=-0.08, k=1.055, light=(-700.0, 4700.0))
    # A3 PAY
    frame(L(4) + 0.3, *bP, rot=-0.06, light=(0.0, PT + 900.0))
    frame(t4_share + 0.2, *sh(bP, 0.0, 60.0), rot=-0.03, k=1.02, light=(0.0, rs.y))
    frame(E(4) + 0.05, *sh(bP, 0.0, 90.0), rot=0.0, k=1.03, light=(0.0, QY + 300.0))
    # the second
    frame(L(5) + 0.3, *bS, rot=0.06, light=(0.0, ST + 600.0))
    frame(t5_six + 0.25, *sh(bS, 0.0, 30.0), rot=0.04, k=1.02, light=(0.0, ST + 600.0))
    frame(E(5) + 0.05, *sh(bS, 0.0, 70.0), rot=0.02, k=1.035, light=(0.0, sh_.y + 300.0))
    # B1 LAMPS
    frame(L(6) + 0.35, *bF, rot=-0.06, light=(BX, FY0 + 900.0))
    frame(t6_def + 0.2, *sh(bF, 0.0, 30.0), rot=-0.04, k=1.015, light=(BX, FY0 + 1000.0))
    frame(t7_five + 0.25, *sh(bF, 0.0, 60.0), rot=0.02, k=1.025, light=(BX, FB))
    frame(E(7) + 0.05, *sh(bF, 0.0, 40.0), rot=0.03, k=1.02, light=(BX, FB + 300.0))
    frame(t8_every + 0.25, *bF8, rot=0.05, light=(BX, FY0 + 400.0))
    frame(E(8) + 0.05, *sh(bF8, 0.0, -30.0), rot=0.04, k=1.02, light=(BX, FY0 + 300.0))
    # B2 COURT
    frame(L(9) + 0.35, *bC1, rot=-0.05, light=(BX, CT + 900.0))
    frame(t9_ruled + 0.2, *sh(bC1, 0.0, 40.0), rot=-0.03, k=1.02, light=(BX, CT + 1300.0))
    frame(E(9) + 0.05, *sh(bC1, 0.0, 60.0), rot=-0.02, k=1.03, light=(BX, CT + 1400.0))
    frame(L(10) + 0.3, *bC2, rot=0.05, light=(BX, C2T + 800.0))
    frame(t10_prev + 0.2, *sh(bC2, 0.0, 30.0), rot=0.03, k=1.02, light=(BX, C2T + 1000.0))
    frame(E(10) + 0.05, *sh(bC2, 0.0, 50.0), rot=0.02, k=1.03, light=(BX, C2T + 1000.0))
    # B3 KEYS
    frame(L(11) + 0.4, *bK, rot=-0.05, light=(BX, KY))
    frame(t11_pay + 0.2, *sh(bK, 0.0, 30.0), rot=-0.03, k=1.015, light=(BX, KY + 200.0))
    frame(t11_excl + 0.2, *sh(bK, 60.0, 40.0), rot=0.0, k=1.03, light=(K2, KY))
    frame(E(11) + 0.05, *sh(bK, 50.0, 70.0), rot=0.02, k=1.035, light=(BX, RY))
    frame(E(11) + 0.3, *sh(bK, 45.0, 80.0), rot=0.025, k=1.04, light=(BX, RY))
    # A2 again: the one setting, the lesson
    frame(L(12) + 0.6, *bL12, rot=0.06, light=(lx, ly))
    frame(t12_bill + 0.1, *sh(bL12, 0.0, 40.0), rot=0.04, k=1.02, light=(lx, ly + 300.0))
    frame(L(13) + 0.3, *bL13, rot=-0.05, light=(0.0, LS_Y + 300.0))
    frame(t13_check + 0.2, *sh(bL13, 0.0, 40.0), rot=-0.03, k=1.02, light=(0.0, YJ))
    frame(L(14) + 0.02, *sh(bL13, 0.0, 50.0), rot=-0.025, k=1.025, light=(0.0, YJ))
    t_A = E(14) - 0.15
    for it_ in (hs1, hs2):                                   # off the top of the route frames; back for the loop
        it_.away = (L(2) - 0.1, t_A - 0.55)
    frame(t_A, *bA, rot=-0.1, light=(0.0, NX_T + 300))

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert E(13) + 0.4 < t_A < hold[0] - 0.05, ("no room for the loop", E(13), t_A, hold[0])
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
    film.cue("impact", t1_twenty - 0.02, 0.10)
    film.cue("impact", t5_six - 0.02, 0.07)
    film.cue("impact", t7_five - 0.02, 0.06)
    film.cue("impact", t9_anti - 0.02, 0.07)
    film.cue("riser", t11_excl - 1.0, 0.04, dur=1.0)
    film.cue("boom", t12_set - 0.02, 0.14)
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
            g = min(g, 0.12)
        if x["type"] not in ("whoosh", "boom", "riser") and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.06)
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer", "ticks", "marker", "pop", "drop", "snip") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.05)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.05, l2=E(2), l3=E(3) + 0.05, l4=E(4) + 0.05, l5=E(5) + 0.05, l6=E(6) + 0.05,
                      l7=E(7) + 0.05, l8=E(8) + 0.05, l9=E(9) + 0.05, l10=E(10) + 0.05, l11=E(11) + 0.05,
                      l12=E(12) + 0.05, l13=E(13), l14=t_A, end=dur - 0.2)
    film._timing_report = T.report()
    return film


class QuoteSlip(It):
    """The court's own sentence on a strip of paper, typed, with the percentage blacked out as in the public
    opinion (a recreation: words typed from the opinion). (x, top) = centre and top. lines[0] + bar + lines[1] on
    the first row, lines[2] on the second."""
    z = 61

    def __init__(self, x, top, w, lines, size, t_in, note=None, t_out=None, away=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.top, self.w, self.lines, self.size, self.note, self.away = x, top, w, lines, size, note, away
        self.bar_w = 1.35 * size
        r1 = mw(lines[0], size, "note") + self.bar_w + mw(lines[1], size, "note")
        r2 = mw(lines[2], size, "note")
        lim = w - 1.2 * size
        if max(r1, r2) > lim:
            k = lim / max(r1, r2)
            self.size *= k
            self.bar_w *= k
        self.h = 2 * self.size * 1.28 + 0.9 * self.size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 200, self.top - 200, self.w + 400, self.h + 800)

    def cues(self):
        return [("slide", self.t_in, 0.18, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.22)
        if a <= 0.01:
            return
        u = ramp(t, self.t_in, 0.35)
        dy = -(1 - ease_out_cubic(u)) * 60.0
        s = self.size
        r = skia.Rect.MakeXYWH(self.x - self.w / 2, self.top + dy, self.w, self.h)
        c.saveLayerAlpha(r.makeOutset(300, 600), int(255 * a))
        c.save(); c.translate(r.centerX(), r.centerY()); c.rotate(-0.5); c.translate(-r.centerX(), -r.centerY())
        c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(24, 36).makeOutset(40, 60), SAMPLING, alpha_paint(0.85))
        c.drawRect(r, lin(0, r.top(), 0, r.bottom(), [(246, 240, 226), (236, 228, 210), (220, 210, 188)]))
        pm = skia.Paint(); pm.setBlendMode(skia.BlendMode.kMultiply)
        c.save(); c.clipRect(r); tile_rect(c, tex(res, "ivory", 256), r, 520.0, pm); c.restore()
        c.drawRect(r, paint((90, 80, 60), 0.4, stroke=4))
        x0 = r.left() + 0.6 * s
        y1 = r.top() + 0.45 * s + mcap("note", s)
        ink = paint((36, 32, 30), 0.95)
        w0 = dtext(c, res, self.lines[0], x0, y1, s, "note", ink)
        bx = x0 + w0
        c.drawRect(skia.Rect.MakeXYWH(bx, y1 - 0.86 * s, self.bar_w, 1.02 * s), paint((8, 8, 8), 1.0))
        dtext(c, res, self.lines[1], bx + self.bar_w + 0.05 * s, y1, s, "note", ink)
        dtext(c, res, self.lines[2], x0, y1 + 1.28 * s, s, "note", ink)
        c.restore()
        if self.note:
            ns = min(0.82 * s, fit(self.note, self.w - 200.0, "note", 0.02))
            dtext(c, res, self.note, self.x, r.bottom() + 0.45 * s + mcap("note", ns), ns, "note", paint(MUTE, 1.0),
                  0.02, "center")
        c.restore()
