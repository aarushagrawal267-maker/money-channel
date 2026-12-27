"""162: WHAT IS SHRINKFLATION? TOBLERONE CUT 10% AND KEPT THE BOX.  Vertical Short (1080x1920) on this film's own
world, THE AISLE AFTER HOURS: a supermarket chocolate shelf at night, seen straight on and close. Blue-grey steel back
panels between slotted uprights; white steel shelf lips with dark ticket channels; electronic paper shelf labels (black
and red ink on pale grey) whose figures appear with an e-ink refresh flash ON the spoken word (blank fields before,
never a rolling number); a red shelf wobbler; hanging header cards; a red barcode-scanner line as the highlighter; a
thermal receipt; coins; one cold fluorescent tube light per bay. The bars are cut-away cartons with the chocolate drawn
to scale by weight (generic, no brand art; names are typed words only).

  TRUE SCALE  the 400 g bar shrinks to 360 g inside the same carton: the chocolate covers exactly 90% of the length and
              the gaps (10%) glow red; the 150 g and 200 g bars are drawn to scale by weight; the prices are coins at
              their true relative diameters (one GBP 1 coin; two GBP 1 coins and a 50p); price per 100 g is two bars to
              scale (67p and GBP 1.25), the extra 87.5% in red.
  FIGURES     every figure comes from facts.py and lands whole on its word.
  Layout (x right, y down, world px):
      A1 HOOK     header card, the 360 g bar, label, wobbler (x 0, y -3480..1000)            1, 14 (loop)
      A2 DEF      the big e-paper label SHRINKFLATION, the tag (x 0, y 2000..4600)              2
      A3 CUT      the big bar and the small bar shrink, labels, SAME ticks (x 0, y 5600..10800) 3-6
      A4 WHY      Mondelez's statement on a taped notice (x 0, y 11700..14300)                 7
      B1 BACK     2018: the 150 g bar and the 200 g bar (x BX, y 9500..13300)                  8
      B2 PRICE    price labels, coins, price per 100 g bars, +87.5% (x BX, y 2100..8500)      9-11
      B3 LESSON   header card, the big label's unit-price line (x BX, y -3480..1100)          12-13
Camera: A1 (frame 0) -> down A2, A3, A4 -> right to B1 -> up B2 -> up B3 -> back left to the frame-0 key; the last
0.6 s hold it frame by frame (handheld wobble cancelled), so the last frame is the first.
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
from engine import (SAMPLING, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, ramp)  # noqa: E402

# ------------------------------------------------------------------ the look
BG = (9, 11, 14)
DIM = (3, 4, 5)
STEEL_HI = (226, 231, 236)       # white steel shelf lips (lit)
CHANNEL = (52, 56, 62)           # the ticket channel (dark grey plastic)
BEZEL = (40, 42, 46)             # the e-paper label's plastic frame
EPAPER = (222, 224, 218)         # e-paper (pale warm grey)
INK = (24, 24, 26)               # e-ink black
RED = (198, 32, 38)              # e-ink red
RED_HI = (255, 96, 86)           # red light (gaps, glows)
LASER = (255, 34, 30)
CHOC = (112, 64, 36)
CHOC_HI = (170, 110, 66)
CHOC_LO = (66, 36, 18)
CARD = (234, 230, 220)           # carton card / notices
CARD_INK = (60, 58, 56)
FOIL = (196, 200, 206)
WHITE = (238, 240, 242)          # type straight on the steel
MUTE = (170, 178, 188)
COOL = (196, 222, 255)           # the fluorescent light
GOLD = (214, 176, 88)
SILVER = (200, 204, 210)
TAPE = (236, 226, 170)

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


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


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


def paper(c, res, r, rgb, texname="card", tw=520.0):
    c.drawRect(r, lin(0, r.top(), 0, r.bottom(), [shade(rgb, 1.03), rgb, shade(rgb, 0.93)]))
    pm = skia.Paint(); pm.setBlendMode(skia.BlendMode.kMultiply)
    c.save(); c.clipRect(r); tile_rect(c, tex(res, texname, 256), r, tw, pm); c.restore()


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


# ------------------------------------------------------------------ the gondola
def panel_base(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "steel", 1024), v, BOARD.PANEL_W)


class Panel(Item):
    """The board: the gondola's steel back panels, edge to edge."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        panel_base(c, res, res.view)


class Uprights(Item):
    """Slotted steel uprights between the bays (x centres), full height."""
    z = -95

    def __init__(self, xs, y0=-8000.0, y1=20000.0, w=150.0):
        super().__init__(-5.0, None, None, False)
        self.xs, self.y0, self.y1, self.w = xs, y0, y1, w

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.xs) - 400, self.y0, max(self.xs) + 400, self.y1)

    def draw(self, c, res, t):
        v = res.view
        w = self.w
        for x in self.xs:
            if x + w < v.left() - 200 or x - w > v.right() + 200:
                continue
            y0, y1 = max(self.y0, v.top() - 200), min(self.y1, v.bottom() + 200)
            r = skia.Rect.MakeLTRB(x - w / 2, y0, x + w / 2, y1)
            c.drawRect(r.makeOffset(22, 0).makeOutset(10, 0), paint((0, 0, 0), 0.55, blur=30))
            c.drawRect(r, lin(x - w / 2, 0, x + w / 2, 0, [shade(STEEL_HI, 0.62), shade(STEEL_HI, 0.9), shade(STEEL_HI, 0.74),
                                                             shade(STEEL_HI, 0.42)], [0.0, 0.3, 0.7, 1.0]))
            step = 100.0
            yy = math.floor(y0 / step) * step
            while yy < y1:
                c.drawRect(skia.Rect.MakeXYWH(x - 0.13 * w, yy + 18, 0.26 * w, 52), paint((14, 15, 17), 0.95))
                c.drawRect(skia.Rect.MakeXYWH(x - 0.13 * w, yy + 70, 0.26 * w, 4), paint((255, 255, 255), 0.18))
                yy += step


class Shelf(It):
    """A shelf seen straight on: y = the shelf's top surface. A thin lit top, the white steel lip (lip px), then the
    dark ticket channel (ch px) where the labels clip on; a soft shadow below on the back panel."""
    z = 40

    def __init__(self, x0, x1, y, lip=110.0, ch=300.0, t_in=-5.0, t_out=None, away=None):
        super().__init__(t_in, t_out, None, False)
        self.x0, self.x1, self.y, self.lip, self.ch, self.away = x0, x1, y, lip, ch, away

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 50, self.y - 200, self.x1 + 50, self.y + self.lip + self.ch + 700)

    def chan_top(self):
        return self.y + self.lip

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        x0, x1, y = self.x0, self.x1, self.y
        yb = y + self.lip + self.ch
        c.saveLayerAlpha(self.bounds(res), int(255 * a))
        c.drawRect(skia.Rect.MakeLTRB(x0, yb, x1, yb + 520), lin(0, yb, 0, yb + 520, [(0, 0, 0, 175), (0, 0, 0, 0)]))
        c.drawRect(skia.Rect.MakeLTRB(x0, y - 26, x1, y), lin(0, y - 26, 0, y, [shade(STEEL_HI, 0.55), STEEL_HI]))
        c.drawRect(skia.Rect.MakeLTRB(x0, y, x1, y + self.lip), lin(0, y, 0, y + self.lip,
                                                                      [STEEL_HI, shade(STEEL_HI, 0.86), shade(STEEL_HI, 0.62)],
                                                                      [0.0, 0.55, 1.0]))
        cy = y + self.lip
        c.drawRect(skia.Rect.MakeLTRB(x0, cy, x1, yb), lin(0, cy, 0, yb, [shade(CHANNEL, 1.5), CHANNEL, shade(CHANNEL, 0.7)],
                                                          [0.0, 0.12, 1.0]))
        c.drawRect(skia.Rect.MakeLTRB(x0, cy, x1, cy + 10), paint((255, 255, 255), 0.18))
        c.drawRect(skia.Rect.MakeLTRB(x0, yb - 16, x1, yb), paint((150, 156, 164), 0.5))
        c.restore()


class Tube(Item):
    """A fluorescent fixture at the top of a bay: a white diffuser with a cold glow under it."""
    z = 30

    def __init__(self, x, y, w):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.w = x, y, w

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 600, self.y - 600, self.w + 1200, 1800)

    def draw(self, c, res, t):
        x, y, w = self.x, self.y, self.w
        r = skia.Rect.MakeXYWH(x - w / 2, y, w, 120)
        c.drawRect(skia.Rect.MakeXYWH(x - w / 2 - 60, y - 70, w + 120, 70), lin(0, y - 70, 0, y, [(70, 74, 80), (40, 42, 46)]))
        add_glow(c, x, y + 160, w * 0.62, COOL, 0.22, sy=0.42)
        c.drawRRect(skia.RRect.MakeRectXY(r, 50, 50), lin(0, y, 0, y + 120, [(252, 254, 255), (226, 238, 250), (180, 196, 214)]))
        c.drawRRect(skia.RRect.MakeRectXY(r, 50, 50), screen(COOL, 0.35, blur=40))


class Lights(Item):
    """Light pools on the panel (additive): the cold tube light per bay. Each pool: (x, y, r, rgb, amp, sy, keys_a)."""
    z = -90

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools

    def draw(self, c, res, t):
        for (x, y, r, rgb, amp, sy, ka) in self.pools:
            k = keyed(ka, t)
            if k > 0.01:
                add_glow(c, x, y, r, rgb, amp * k, sy)


# ------------------------------------------------------------------ type straight on the steel
class Ink(It):
    """Type straight on the steel back panel (light type with a soft shadow); glow= adds a halo."""
    z = 70

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=WHITE, font="lab", align="center", track=0.02, max_w=None,
                 t_out=None, away=None, glow=None, sound=False, pulses=()):
        super().__init__(t_in, t_out, None, sound)
        self.text, self.x, self.y, self.rgb, self.font, self.align, self.track = text, x, y, rgb, font, align, track
        self.size = min(size, fit(text, max_w, font, track)) if max_w else size
        self.away, self.glow, self.sound, self.pulses = away, glow, sound, pulses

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
        s = self.size
        k = 1 + 0.6 * sum(bump(t, p_, 0.05, 0.55) for p_ in self.pulses)
        if self.glow is not None:
            dtext(c, res, self.text, self.x, self.y + dy, s, self.font, screen(self.glow, min(1.0, 0.4 * a * k),
                                                                              blur=s * 0.16), self.track, self.align)
        dtext(c, res, self.text, self.x + s * 0.02, self.y + dy + s * 0.03, s, self.font,
              paint((0, 0, 0), 0.75 * a, blur=s * 0.05), self.track, self.align)
        dtext(c, res, self.text, self.x, self.y + dy, s, self.font, paint(self.rgb, a), self.track, self.align)


# ------------------------------------------------------------------ e-paper shelf labels
class ESL(It):
    """An electronic paper shelf label: a dark plastic bezel round a pale e-paper face. (x, top) = centre and top.
    states = [(t, rows)]: the face shows the newest state whose t has passed; each change after the first plays
    an e-ink refresh (black flash, white, then the new content) and blinks the LED. Rows = dicts(text, dx, dy,
    size, font, rgb, align ('left' | 'center' | 'right'), max_w, blank=True (a blank field before the label shows
    the row), t (a row appearing later inside the state, with its own small refresh)). dx is from the face's left
    edge (or centre for 'center'); dy is the baseline from the face's top."""
    z = 60

    def __init__(self, x, top, w, h, states, t_in=-5.0, t_out=None, away=None, led=True, rot=0.0, sound=True,
                 strike=None, circle=None):
        super().__init__(t_in, t_out, None, sound)
        self.x, self.top, self.w, self.h, self.away, self.led, self.rot = x, top, w, h, away, led, rot
        self.sound = sound
        self.states = sorted(states, key=lambda s: s[0])
        self.strike, self.circle = strike, circle            # strike = (t, row_index of state); circle = (t, row)
        for _, rows in self.states:
            for r_ in rows:
                if r_.get("max_w"):
                    r_["size"] = min(r_["size"], fit(r_["text"], r_["max_w"], r_.get("font", "lab"), r_.get("track", 0.0)))
        self.bz = min(0.07 * h, 70.0)

    def face(self):
        b = self.bz
        return skia.Rect.MakeXYWH(self.x - self.w / 2 + b, self.top + b, self.w - 2 * b, self.h - 2.25 * b)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.top - 300, self.w + 600, self.h + 700)

    def refreshes(self):
        out = [s[0] for s in self.states[1:]]
        for ts, rows in self.states:
            out += [r_["t"] for r_ in rows if r_.get("t") is not None and r_["t"] > ts]
        return sorted(out)

    def cues(self):
        if not self.sound:
            return []
        out = [("slide", self.t_in, 0.15, {})] if self.t_in > 0 else []
        return out + [("tick", tr, 0.2, {}) for tr in self.refreshes() if tr > 0]

    def row_box(self, row):
        fc = self.face()
        s, font, al = row["size"], row.get("font", "lab"), row.get("align", "left")
        w = mw(row["text"], s, font, row.get("track", 0.0))
        if al == "center":
            x0 = fc.centerX() + row.get("dx", 0.0) - w / 2
        elif al == "right":
            x0 = fc.right() - row.get("dx", 0.0) - w
        else:
            x0 = fc.left() + row.get("dx", 0.0)
        yb = fc.top() + row["dy"]
        return skia.Rect.MakeLTRB(x0, yb - mcap(font, s), x0 + w, yb)

    def state_at(self, t):
        cur = self.states[0]
        for s in self.states:
            if t >= s[0]:
                cur = s
        return cur

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= -1 else ramp(t, self.t_in, 0.35)
        dy = -(1 - ease_out_cubic(u)) * 80.0
        c.save()
        c.translate(0, dy)
        if self.rot:
            c.translate(self.x, self.top); c.rotate(self.rot); c.translate(-self.x, -self.top)
        r = skia.Rect.MakeXYWH(self.x - self.w / 2, self.top, self.w, self.h)
        c.saveLayerAlpha(r.makeOutset(400, 400), int(255 * a))
        c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(24, 40).makeOutset(self.h * 0.12, self.h * 0.2), SAMPLING,
                        alpha_paint(0.85))
        rr = skia.RRect.MakeRectXY(r, self.bz * 0.9, self.bz * 0.9)
        c.drawRRect(rr, lin(0, r.top(), 0, r.bottom(), [shade(BEZEL, 1.6), BEZEL, shade(BEZEL, 0.7)], [0.0, 0.1, 1.0]))
        fc = self.face()
        # e-ink refresh: newest change time
        trs = [x for x in self.refreshes() if x <= t]
        tr = trs[-1] if trs else -99.0
        d = t - tr
        c.save(); c.clipRect(fc, True)
        if 0 <= d < 0.07:
            c.drawRect(fc, paint(shade(INK, 1.1), 1.0))
        elif 0.07 <= d < 0.13:
            c.drawRect(fc, paint((246, 247, 244), 1.0))
        else:
            paper(c, res, fc, EPAPER, "epaper", 420.0)
            k = 1.0 if d >= 0.24 or tr < -50 else 0.45 + 0.55 * (d - 0.13) / 0.11
            ts, rows = self.state_at(t)
            for i, row in enumerate(rows):
                rt = row.get("t")
                shown = rt is None or t >= rt
                b = self.row_box(row)
                if not shown or (rt is not None and 0 <= t - rt < 0.13):
                    if row.get("blank", True):
                        bh = 0.34 * row["size"]
                        bb = skia.Rect.MakeLTRB(b.left(), b.bottom() - bh * 1.5, b.right(), b.bottom() - bh * 0.5)
                        c.drawRRect(skia.RRect.MakeRectXY(bb, bh * 0.3, bh * 0.3), paint((196, 198, 192), 0.8))
                    continue
                kk = k if (rt is None or t - rt >= 0.24) else 0.45 + 0.55 * min(1.0, (t - rt - 0.13) / 0.11)
                font = row.get("font", "lab")
                if kk < 0.999:                                         # e-ink ghosting while the ink settles
                    dtext(c, res, row["text"], b.left() + 6, b.bottom() + 4, row["size"], font,
                          paint(row.get("rgb", INK), 0.25 * (1 - kk)), row.get("track", 0.0))
                dtext(c, res, row["text"], b.left(), b.bottom(), row["size"], font, paint(row.get("rgb", INK), kk),
                      row.get("track", 0.0))
                if row.get("check"):
                    sz = row["size"]
                    cx_, cy_ = b.left() - 0.75 * sz, b.bottom() - 0.38 * sz
                    ck = skia.Path(); ck.moveTo(cx_ - 0.32 * sz, cy_); ck.lineTo(cx_ - 0.08 * sz, cy_ + 0.26 * sz)
                    ck.lineTo(cx_ + 0.36 * sz, cy_ - 0.36 * sz)
                    pk = paint(RED, kk, stroke=0.17 * sz); pk.setStrokeCap(skia.Paint.kRound_Cap)
                    pk.setStrokeJoin(skia.Paint.kRound_Join)
                    c.drawPath(ck, pk)
            if self.strike and t >= self.strike[0]:
                row = rows[self.strike[1]] if self.strike[1] < len(rows) else None
                if row is not None:
                    b = self.row_box(row)
                    w = ease_out_cubic(ramp(t, self.strike[0], 0.25))
                    ym = b.centerY()
                    c.drawLine(b.left() - 20, ym, b.left() - 20 + (b.width() + 40) * w, ym,
                               paint(RED, 0.95, stroke=0.1 * row["size"]))
        c.restore()
        c.drawRect(fc, paint((0, 0, 0), 0.35, stroke=5))
        c.drawRect(skia.Rect.MakeLTRB(r.left() + self.bz, r.top() + 4, r.right() - self.bz, r.top() + 16),
                   paint((255, 255, 255), 0.12))
        if self.led:
            lx, ly = r.right() - self.bz * 1.6, r.bottom() - self.bz * 0.62
            blink = sum(bump(t, x, 0.03, 0.35) for x in self.refreshes())
            c.drawCircle(lx, ly, self.bz * 0.22, paint((30, 32, 34), 1.0))
            if blink > 0.01:
                c.drawCircle(lx, ly, self.bz * 0.2, paint((255, 70, 60), min(1.0, blink)))
                add_glow(c, lx, ly, self.bz * 1.6, (255, 60, 50), 0.6 * min(1.0, blink))
        c.restore()
        c.restore()


# ------------------------------------------------------------------ the bars (chocolate to scale by weight)
class Bar(It):
    """A cut-away carton with a triangular chocolate bar inside, seen from the side. (x, base) = centre of the
    bar's foot. n peaks share the carton length; f = the share of the length covered by chocolate (all peaks the
    same height, so the chocolate's weight is proportional to f): f_keys = [(t, f)]. The gaps glow red with
    red_keys = [(t, a)] and flare at flares. note = small printed type on the carton's back (top left)."""
    z = 50

    def __init__(self, x, base, length, height, n, f_keys, t_in=-5.0, red_keys=((-5.0, 0.0),), flares=(), note=None,
                 t_out=None, away=None, sound=False, carton=True):
        super().__init__(t_in, t_out, None, sound)
        self.x, self.base, self.L, self.H, self.n = x, base, length, height, n
        self.f_keys, self.red_keys, self.flares, self.note, self.away, self.carton = list(f_keys), list(red_keys), \
            flares, note, away, carton
        self.ph = 0.72 * height

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.L / 2 - 300, self.base - self.H - 300, self.x + self.L / 2 + 300,
                                  self.base + 300)

    def note_size(self):
        return min(0.17 * self.H, 140.0, fit(self.note, 0.8 * self.L, "note", 0.03))

    def note_box(self):
        ns = self.note_size()
        x0 = self.x - self.L / 2 - 0.05 * self.H + 0.04 * self.L
        yb = self.base - self.H + 0.07 * self.H + mcap("note", ns)
        return (x0, yb - mcap("note", ns), x0 + mw(self.note, ns, "note", 0.03), yb)

    def gaps(self, f):
        """The gaps (x0, x1) along the foot for a given f."""
        cell = self.L / self.n
        bw = f * cell
        x0 = self.x - self.L / 2
        out = []
        edges = [x0]
        for i in range(self.n):
            cx = x0 + (i + 0.5) * cell
            edges += [cx - bw / 2, cx + bw / 2]
        edges.append(x0 + self.L)
        for k in range(0, len(edges), 2):
            if edges[k + 1] - edges[k] > 1.0:
                out.append((edges[k], edges[k + 1]))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        x0, L, H, base = self.x - self.L / 2, self.L, self.H, self.base
        f = keyed(self.f_keys, t)
        c.saveLayerAlpha(self.bounds(res), int(255 * a))
        # the carton: its back panel (card), a thin front edge outline cut away
        if self.carton:
            pad = 0.05 * H
            cr = skia.Rect.MakeLTRB(x0 - pad, base - H, x0 + L + pad, base)
            c.drawImageRect(tex(res, "rshadow", 256), cr.makeOffset(30, 34).makeOutset(H * 0.06, H * 0.1), SAMPLING,
                            alpha_paint(0.8))
            paper(c, res, cr, shade(CARD, 0.93))
            c.drawRect(cr, lin(0, cr.top(), 0, cr.bottom(), [(255, 255, 255, 30), (0, 0, 0, 0), (0, 0, 0, 60)]))
            c.drawRect(cr, paint((120, 116, 108), 0.9, stroke=6))
            if self.note:
                ns = self.note_size()
                dtext(c, res, self.note, cr.left() + 0.04 * L, cr.top() + 0.07 * H + mcap("note", ns), ns, "note",
                      paint(CARD_INK, 0.9), 0.03)
        # foil under the bar
        c.drawRect(skia.Rect.MakeLTRB(x0, base - 0.05 * H, x0 + L, base),
                   lin(0, base - 0.05 * H, 0, base, [(240, 242, 246), FOIL, (130, 134, 140)]))
        # gaps glowing red (the missing chocolate)
        kr = keyed(self.red_keys, t) * (1 + 0.8 * sum(bump(t, fl, 0.05, 0.5) for fl in self.flares))
        ytop = base - self.ph
        if kr > 0.01 and f < 0.999:
            for (g0, g1) in self.gaps(f):
                gr = skia.Rect.MakeLTRB(g0, ytop + 0.05 * H, g1, base - 0.05 * H)
                c.drawRect(gr, lin(0, gr.top(), 0, gr.bottom(), [(RED_HI[0], RED_HI[1], RED_HI[2], 0),
                                                                  (RED_HI[0], RED_HI[1], RED_HI[2], int(150 * min(1.0, kr))),
                                                                  (RED[0], RED[1], RED[2], int(235 * min(1.0, kr)))],
                                                    [0.0, 0.45, 1.0]))
                add_glow(c, (g0 + g1) / 2, base - 0.2 * H, max(60.0, (g1 - g0) * 1.4), RED_HI, 0.35 * min(1.0, kr), sy=1.6)
        # the peaks: each a triangle split into a lit left face and a darker right face
        cell = L / self.n
        bw = f * cell
        yb = base - 0.05 * H
        for i in range(self.n):
            cx = x0 + (i + 0.5) * cell
            lft, rgt = cx - bw / 2, cx + bw / 2
            p1 = skia.Path(); p1.moveTo(lft, yb); p1.lineTo(cx, ytop); p1.lineTo(cx, yb); p1.close()
            p2 = skia.Path(); p2.moveTo(cx, yb); p2.lineTo(cx, ytop); p2.lineTo(rgt, yb); p2.close()
            c.drawPath(p1, lin(lft, 0, cx, 0, [shade(CHOC_HI, 0.92), CHOC_HI]))
            c.drawPath(p2, lin(cx, 0, rgt, 0, [CHOC, CHOC_LO]))
            c.drawLine(cx, ytop + 6, cx, yb, paint((210, 150, 100), 0.35, stroke=5))
            edge = skia.Path(); edge.moveTo(lft, yb); edge.lineTo(cx, ytop); edge.lineTo(rgt, yb)
            c.drawPath(edge, paint(shade(CHOC_LO, 0.7), 0.8, stroke=5))
        c.restore()


class Dim(It):
    """A dimension line |<-- label -->| from x0 to x1 at y (light ink on the steel)."""
    z = 66

    def __init__(self, x0, x1, y, label, size, t_in=-5.0, rgb=WHITE, t_out=None, away=None, pulses=()):
        super().__init__(t_in, t_out, None, False)
        self.x0, self.x1, self.y, self.label, self.size, self.rgb, self.away, self.pulses = x0, x1, y, label, size, rgb, \
            away, pulses

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - self.size - 300, self.x1 + 300, self.y + 300)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        k = 1 + 0.6 * sum(bump(t, p_, 0.05, 0.55) for p_ in self.pulses)
        s = self.size
        y = self.y
        tw = mw(self.label, s, "labb", 0.04)
        xm = (self.x0 + self.x1) / 2
        gap0, gap1 = xm - tw / 2 - 0.4 * s, xm + tw / 2 + 0.4 * s
        u = ease_out_cubic(1.0 if self.t_in <= -1 else ramp(t, self.t_in, 0.45))
        p = paint(self.rgb, a, stroke=0.06 * s)
        sh = paint((0, 0, 0), 0.6 * a, stroke=0.06 * s, blur=0.05 * s)
        for pp in (sh, p):
            off = 6 if pp is sh else 0
            c.drawLine(self.x0 + off, y - 0.45 * s + off, self.x0 + off, y + 0.45 * s + off, pp)
            c.drawLine(self.x1 + off, y - 0.45 * s + off, self.x1 + off, y + 0.45 * s + off, pp)
            c.drawLine(gap0 - (gap0 - self.x0) * u + off, y + off, gap0 + off, y + off, pp)
            c.drawLine(gap1 + off, y + off, gap1 + (self.x1 - gap1) * u + off, y + off, pp)
        for xe, sg in ((gap0 - (gap0 - self.x0) * u, 1), (gap1 + (self.x1 - gap1) * u, -1)):
            hp = skia.Path(); hp.moveTo(xe, y); hp.lineTo(xe + sg * 0.32 * s, y - 0.18 * s); hp.lineTo(xe + sg * 0.32 * s, y + 0.18 * s)
            hp.close()
            c.drawPath(hp, paint(self.rgb, a))
        rgb = self.rgb if k <= 1.001 else tuple(min(255, v + (255 - v) * (k - 1) * 0.6) for v in self.rgb)
        dtext(c, res, self.label, xm + 0.02 * s, y + mcap("labb", s) / 2 + 0.03 * s, s, "labb",
              paint((0, 0, 0), 0.7 * a, blur=0.05 * s), 0.04, "center")
        dtext(c, res, self.label, xm, y + mcap("labb", s) / 2, s, "labb", paint(rgb, a), 0.04, "center")


# ------------------------------------------------------------------ cards, wobbler, notice, scanner, coins
class Header(It):
    """A header card hung from the top of the bay by two wires: white card, black type, a red band at the foot.
    (x, top) = centre and top of the card; lines = [(text, size, font, rgb)]."""
    z = 60

    def __init__(self, x, top, w, lines, t_in=-5.0, t_out=None, away=None, band=110.0, pad=150.0, lead=1.12,
                 wire=900.0, sound=True):
        super().__init__(t_in, t_out, None, sound)
        self.x, self.top, self.w, self.away, self.band, self.pad, self.lead, self.wire = x, top, w, away, band, pad, \
            lead, wire
        self.sound = sound
        self.lines = []
        for text, size, font, rgb in lines:
            self.lines.append((text, min(size, fit(text, w - 2 * pad, font, 0.01)), font, rgb))
        hh = pad * 0.8
        for i, (text, size, font, rgb) in enumerate(self.lines):
            hh += mcap(font, size) + (size * (self.lead - 1) + 0.25 * size if i else 0)
        self.h = hh + pad * 0.9 + band

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.top - self.wire - 200, self.w + 600, self.h + self.wire + 700)

    def cues(self):
        return [("slide", self.t_in, 0.2, {})] if (self.sound and self.t_in > 0) else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        d = max(0.0, t - self.t_in) if self.t_in > -1 else 99.0
        sw = 1.6 * math.exp(-d * 2.4) * math.sin(d * 8.0) if d < 3 else 0.0
        u = ease_out_back(1.0 if self.t_in <= -1 else ramp(t, self.t_in, 0.4), 1.4)
        c.save()
        c.translate(self.x, self.top - (1 - u) * 260.0); c.rotate(sw)
        w, h = self.w, self.h
        r = skia.Rect.MakeXYWH(-w / 2, 0, w, h)
        c.saveLayerAlpha(r.makeOutset(400, self.wire + 200), int(255 * a))
        for wx in (-0.36 * w, 0.36 * w):
            c.drawLine(wx, -self.wire, wx, 30, paint((150, 156, 164), 0.85, stroke=9))
            c.drawCircle(wx, 40, 22, paint((180, 186, 194), 1.0))
        c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(30, 46).makeOutset(w * 0.03, h * 0.08), SAMPLING,
                        alpha_paint(0.85))
        paper(c, res, r, (244, 244, 240))
        c.drawRect(skia.Rect.MakeLTRB(-w / 2, h - self.band, w / 2, h), lin(0, h - self.band, 0, h, [shade(RED, 1.1), shade(RED, 0.85)]))
        c.drawRect(r, paint((90, 90, 90), 0.5, stroke=5))
        y = self.pad * 0.8
        for i, (text, size, font, rgb) in enumerate(self.lines):
            y += mcap(font, size) + (size * (self.lead - 1) + 0.25 * size if i else 0)
            dtext(c, res, text, 0, y, size, font, paint(rgb, 1.0), 0.01, "center")
        c.restore()
        c.restore()


class Wobbler(It):
    """A shelf wobbler: a red card disc on a clear plastic stalk clipped to the shelf edge at (ax, ay); the disc's
    centre hangs at (ax + dx, ay + dy). It springs when it arrives and at pulses. lines = [(text, size, font)]."""
    z = 75

    def __init__(self, ax, ay, dx, dy, r, lines, t_in=-5.0, pulses=(), t_out=None, away=None):
        super().__init__(t_in, t_out, None, True)
        self.ax, self.ay, self.dx, self.dy, self.r, self.lines, self.pulses, self.away = ax, ay, dx, dy, r, lines, \
            pulses, away
        self.period = 2 * math.pi / 1.3                      # idle sway; build_film fits a whole number into the film

    def bounds(self, res):
        cx, cy = self.ax + self.dx, self.ay + self.dy
        return skia.Rect.MakeLTRB(min(self.ax, cx) - self.r - 400, min(self.ay, cy) - self.r - 400,
                                  max(self.ax, cx) + self.r + 400, max(self.ay, cy) + self.r + 400)

    def cues(self):
        return [("slide", p_, 0.12, {}) for p_ in self.pulses if p_ > 0]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        ang = 0.0
        for p_ in list(self.pulses) + ([self.t_in] if self.t_in > -1 else []):
            d = t - p_
            if 0 <= d < 3:
                ang += 3.5 * math.exp(-d * 2.6) * math.sin(d * 13.0)
        ang += 0.6 * math.sin(2 * math.pi * t / self.period)
        c.save()
        c.translate(self.ax, self.ay); c.rotate(ang)
        dx, dy, r = self.dx, self.dy, self.r
        c.saveLayerAlpha(skia.Rect.MakeLTRB(min(0, dx) - r - 300, min(0, dy) - r - 300, max(0, dx) + r + 300,
                                            max(0, dy) + r + 300), int(255 * a))
        # the clear stalk
        c.drawLine(0, 0, dx, dy, paint((230, 240, 250), 0.35, stroke=46))
        c.drawLine(0, 0, dx, dy, paint((255, 255, 255), 0.5, stroke=8))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-70, -40, 140, 80), 20, 20), paint((200, 210, 220), 0.6))
        # the disc
        c.drawCircle(dx + 30, dy + 46, r * 1.01, paint((0, 0, 0), 0.5, blur=r * 0.08))
        c.drawCircle(dx, dy, r, rad(dx - 0.3 * r, dy - 0.35 * r, 1.4 * r, [shade(RED, 1.18), RED, shade(RED, 0.72)],
                                    [0.0, 0.5, 1.0]))
        c.drawCircle(dx, dy, r * 0.9, paint((255, 255, 255), 0.85, stroke=r * 0.025))
        tot = sum(mcap(fn, s) for _, s, fn in self.lines) + 0.32 * sum(s for _, s, fn in self.lines[1:])
        y = dy - tot / 2
        for i, (text, s, fn) in enumerate(self.lines):
            s = min(s, fit(text, 1.6 * r * (0.92 if i else 1.0), fn, 0.01))
            y += mcap(fn, s) + (0.32 * s if i else 0)
            dtext(c, res, text, dx + 0.02 * s, y + 0.03 * s, s, fn, paint((80, 0, 0), 0.5, blur=0.04 * s), 0.01, "center")
            dtext(c, res, text, dx, y, s, fn, paint((255, 250, 246), 1.0), 0.01, "center")
        c.drawCircle(dx - 0.35 * r, dy - 0.45 * r, 0.25 * r, paint((255, 255, 255), 0.08, blur=0.15 * r))
        c.restore()
        c.restore()


class Notice(It):
    """A printed notice taped to the panel. (x, top) = centre and top; rows = dicts(text, dy, size, font, rgb,
    align, t, max_w)."""
    z = 60

    def __init__(self, x, top, w, h, rows, t_in, rot=0.0, t_out=None, away=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.top, self.w, self.h, self.rows, self.rot, self.away = x, top, w, h, rows, rot, away
        for r_ in rows:
            if r_.get("max_w"):
                r_["size"] = min(r_["size"], fit(r_["text"], r_["max_w"], r_.get("font", "lab"), r_.get("track", 0.0)))

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.top - 300, self.w + 600, self.h + 700)

    def cues(self):
        return [("slide", self.t_in, 0.22, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        u = ramp(t, self.t_in, 0.4)
        dy = -(1 - ease_out_back(u, 1.5)) * 140.0
        c.save()
        c.translate(self.x, self.top + dy); c.rotate(self.rot)
        w, h = self.w, self.h
        r = skia.Rect.MakeXYWH(-w / 2, 0, w, h)
        c.saveLayerAlpha(r.makeOutset(400, 400), int(255 * a))
        c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(30, 50).makeOutset(w * 0.03, h * 0.06), SAMPLING,
                        alpha_paint(0.85))
        paper(c, res, r, (246, 245, 240))
        c.drawRect(r, paint((120, 118, 110), 0.45, stroke=4))
        for tx, rt in ((-0.36 * w, -8.0), (0.36 * w, 7.0)):
            c.save(); c.translate(tx, 0); c.rotate(rt)
            tr = skia.Rect.MakeXYWH(-230, -70, 460, 150)
            c.drawRect(tr, paint(TAPE, 0.55))
            c.drawRect(tr, paint((255, 255, 255), 0.18, stroke=4))
            c.restore()
        for row in self.rows:
            ta = ramp(t, row.get("t", self.t_in), 0.2)
            if ta <= 0.01:
                continue
            font, size = row.get("font", "lab"), row["size"]
            al = row.get("align", "center")
            xx = -w / 2 + 200 if al == "left" else 0.0
            dtext(c, res, row["text"], xx, row["dy"], size, font, paint(row.get("rgb", INK), ta * 0.96),
                  row.get("track", 0.0), al)
        c.restore()
        c.restore()


class Scan(It):
    """A barcode scanner's red line across (x0..x1) at y, lit from t_in to t_out with a flicker and a small drift."""
    z = 82

    def __init__(self, x0, x1, y, t_in, t_off, drift=40.0):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y, self.t_off, self.drift = x0, x1, y, t_off, drift

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y - 400, self.x1 + 400, self.y + 400)

    def visible(self, t):
        return self.t_in - 0.01 <= t <= self.t_off + 0.3

    def cues(self):
        return [("pop", self.t_in, 0.1, {})]

    def draw(self, c, res, t):
        if t < self.t_in or t > self.t_off + 0.25:
            return
        a = ramp(t, self.t_in, 0.05) * (1 - ramp(t, self.t_off, 0.2))
        a *= 0.85 + 0.15 * math.sin(t * 97.0) * math.sin(t * 31.0)
        y = self.y + self.drift * math.sin((t - self.t_in) * 5.0)
        grow = ease_out_cubic(ramp(t, self.t_in, 0.12))
        xm = (self.x0 + self.x1) / 2
        x0, x1 = xm - (xm - self.x0) * grow, xm + (self.x1 - xm) * grow
        c.drawLine(x0, y, x1, y, screen(LASER, 0.45 * a, blur=40, stroke=70))
        c.drawLine(x0, y, x1, y, screen(LASER, 0.9 * a, blur=6, stroke=16))
        c.drawLine(x0, y, x1, y, paint((255, 200, 190), a, stroke=5))
        add_glow(c, x0, y, 90, LASER, 0.6 * a)
        add_glow(c, x1, y, 90, LASER, 0.6 * a)


class Ring(It):
    """A hand-drawn red marker ellipse round (x, y), drawn on over 0.4 s."""
    z = 84

    def __init__(self, x, y, w, h, t_in, width=26.0, rgb=RED_HI, t_out=None, away=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.w, self.h, self.width, self.rgb, self.away = x, y, w, h, width, rgb, away

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 200, self.y - self.h / 2 - 200, self.w + 400, self.h + 400)

    def cues(self):
        return [("marker", self.t_in, 0.25, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, 0.4)
        if u <= 0 or a <= 0.01:
            return
        p = skia.Path()
        n = 60
        for i in range(n + 1):
            th = -math.pi * 0.6 + 2.15 * math.pi * (i / n) * ease_out_cubic(u)
            wob = 1 + 0.03 * math.sin(i * 0.7)
            px = self.x + self.w / 2 * math.cos(th) * wob
            py = self.y + self.h / 2 * math.sin(th) * wob - 0.04 * self.h * (i / n)
            p.moveTo(px, py) if i == 0 else p.lineTo(px, py)
        c.drawPath(p, paint((0, 0, 0), 0.4 * a, stroke=self.width * 1.2, blur=self.width * 0.5))
        c.drawPath(p, paint(self.rgb, 0.95 * a, stroke=self.width))


def coin_path(cx, cy, r, sides, bulge=0.0):
    p = skia.Path()
    for i in range(sides):
        a0 = -math.pi / 2 + 2 * math.pi * i / sides
        a1 = -math.pi / 2 + 2 * math.pi * (i + 1) / sides
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        if i == 0:
            p.moveTo(x0, y0)
        if bulge:
            am = (a0 + a1) / 2
            p.quadTo(cx + r * (1 + bulge) * math.cos(am), cy + r * (1 + bulge) * math.sin(am), x1, y1)
        else:
            p.lineTo(x1, y1)
    p.close()
    return p


class Coin(It):
    """A coin seen face on, standing on the shelf (generic faces, true relative diameters). kind 'pound' (12-sided,
    gold ring round a silver centre) or 'fifty' (7-sided, silver). (x, base) = centre bottom. Drops in at t_in."""
    z = 62

    def __init__(self, x, base, d, kind, t_in, t_out=None, away=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.base, self.d, self.kind, self.away = x, base, d, kind, away

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.d, self.base - 2 * self.d - 600, 2 * self.d, 2 * self.d + 900)

    def cues(self):
        return [("click", self.t_in + 0.2, 0.4, {}), ("tick", self.t_in + 0.33, 0.25, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.1)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= -1 else ramp(t, self.t_in, 0.2)
        fall = (1 - u * u) * 520.0
        d = max(0.0, t - self.t_in - 0.2)
        bounce = 40.0 * abs(math.sin(d * 14.0)) * math.exp(-d * 9.0) if u >= 1 else 0.0
        r = self.d / 2
        cx, cy = self.x, self.base - r - fall - bounce
        c.saveLayerAlpha(self.bounds(res), int(255 * a))
        c.drawOval(skia.Rect.MakeXYWH(cx - 0.8 * r, self.base - 0.08 * r, 1.6 * r, 0.16 * r),
                   paint((0, 0, 0), 0.6 * (1 - fall / 520.0), blur=0.08 * r))
        if self.kind == "pound":
            outer = coin_path(cx, cy, r, 12)
            c.drawPath(outer, rad(cx - 0.4 * r, cy - 0.45 * r, 1.6 * r, [shade(GOLD, 1.3), GOLD, shade(GOLD, 0.6)],
                                  [0.0, 0.5, 1.0]))
            c.drawPath(outer, paint(shade(GOLD, 0.45), 1.0, stroke=0.03 * r))
            c.drawCircle(cx, cy, 0.86 * r, paint(shade(GOLD, 0.8), 0.6, stroke=0.025 * r))
            c.drawCircle(cx, cy, 0.62 * r, rad(cx - 0.25 * r, cy - 0.3 * r, 0.9 * r,
                                               [shade(SILVER, 1.2), SILVER, shade(SILVER, 0.62)], [0.0, 0.5, 1.0]))
            c.drawCircle(cx, cy, 0.62 * r, paint(shade(SILVER, 0.45), 1.0, stroke=0.02 * r))
            label, s, ink = f"{F.GBP}1", 0.5 * r, shade(SILVER, 0.36)
        else:
            outer = coin_path(cx, cy, r, 7, bulge=0.045)
            c.drawPath(outer, rad(cx - 0.4 * r, cy - 0.45 * r, 1.6 * r, [shade(SILVER, 1.25), SILVER, shade(SILVER, 0.58)],
                                  [0.0, 0.5, 1.0]))
            c.drawPath(outer, paint(shade(SILVER, 0.42), 1.0, stroke=0.03 * r))
            c.drawCircle(cx, cy, 0.84 * r, paint(shade(SILVER, 0.7), 0.6, stroke=0.02 * r))
            label, s, ink = "50p", 0.48 * r, shade(SILVER, 0.34)
        dtext(c, res, label, cx + 0.02 * s, cy + mcap("fig", s) / 2 + 0.03 * s, s, "fig", paint((255, 255, 255), 0.5),
              0.0, "center")
        dtext(c, res, label, cx, cy + mcap("fig", s) / 2, s, "fig", paint(ink, 1.0), 0.0, "center")
        c.drawOval(skia.Rect.MakeXYWH(cx - 0.55 * r, cy - 0.75 * r, 0.7 * r, 0.35 * r), paint((255, 255, 255), 0.18,
                                                                                               blur=0.12 * r))
        c.restore()


class PriceBar(It):
    """A bar to scale: from x0, length L at value 1.0... drawn as a printed bar on paper: (x0, y) = left and centre
    line; h = thickness; length = full length; grows on over 0.3 s from t_in. red = (t, frac0): from frac0 of the
    length to the end turns red at t (the extra)."""
    z = 64

    def __init__(self, x0, y, length, h, t_in, rgb=INK, red=None, t_out=None, away=None):
        super().__init__(t_in, t_out, None, True)
        self.x0, self.y, self.L, self.h, self.rgb, self.red, self.away = x0, y, length, h, rgb, red, away

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y - self.h - 200, self.L + 400, 2 * self.h + 400)

    def cues(self):
        out = [("slide", self.t_in, 0.12, {})]
        if self.red:
            out.append(("snip", self.red[0], 0.2, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.1)
        if a <= 0.01:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.35))
        L = self.L * u
        r = skia.Rect.MakeXYWH(self.x0, self.y - self.h / 2, L, self.h)
        c.drawRect(r, paint(self.rgb, a))
        if self.red and t >= self.red[0]:
            k = ramp(t, self.red[0], 0.25)
            xr = self.x0 + self.L * self.red[1]
            rr = skia.Rect.MakeLTRB(xr, self.y - self.h / 2, self.x0 + L, self.y + self.h / 2)
            c.drawRect(rr, paint(RED, a * k))
            c.drawRect(rr.makeOutset(10, 10), paint(RED, 0.6 * a * k, stroke=6))
            # bracket under the red part
            yb = self.y + self.h / 2 + 50
            c.drawLine(xr, yb, self.x0 + L, yb, paint(RED, a * k, stroke=10))
            for xe in (xr, self.x0 + L):
                c.drawLine(xe, yb - 30, xe, yb + 30, paint(RED, a * k, stroke=10))


class Receipt(It):
    """A thermal receipt taped to the panel: (x, top) = centre and top, w wide; it unrolls down to h from t_in.
    rows = dicts(text, dy, size, font, rgb, align, t)."""
    z = 58

    def __init__(self, x, top, w, h, rows, t_in, t_out=None, away=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.top, self.w, self.h, self.rows, self.away = x, top, w, h, rows, away

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.top - 300, self.w + 600, self.h + 700)

    def cues(self):
        return [("slide", self.t_in, 0.2, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.15)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= -1 else ease_out_cubic(ramp(t, self.t_in, 0.5))
        h = self.h * (0.15 + 0.85 * u)
        w = self.w
        r = skia.Rect.MakeXYWH(self.x - w / 2, self.top, w, h)
        c.saveLayerAlpha(r.makeOutset(400, 400), int(255 * a))
        c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(26, 40).makeOutset(w * 0.03, 60), SAMPLING, alpha_paint(0.8))
        p = skia.Path()
        p.moveTo(r.left(), r.top()); p.lineTo(r.right(), r.top())
        n = 28
        for i in range(n + 1):                                      # torn zigzag foot
            xx = r.right() - w * i / n
            p.lineTo(xx, r.bottom() - (18 if i % 2 else 0))
        p.close()
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        paper(c, res, r, (248, 248, 246), "epaper", 420.0)
        c.drawRect(skia.Rect.MakeLTRB(r.left(), r.top(), r.right(), r.top() + 40), paint((0, 0, 0), 0.06))
        c.restore()
        tr = skia.Rect.MakeXYWH(self.x - 300, self.top - 70, 600, 160)
        c.drawRect(tr, paint(TAPE, 0.55))
        for row in self.rows:
            rt = row.get("t", self.t_in)
            if self.top + row["dy"] > r.bottom() - 40:
                continue
            ta = ramp(t, rt, 0.12)
            if ta <= 0.01:
                continue
            font, size = row.get("font", "rcpt"), row["size"]
            al = row.get("align", "left")
            xx = r.left() + 160 if al == "left" else (self.x if al == "center" else r.right() - 160)
            dtext(c, res, row["text"], xx, self.top + row["dy"], size, font, paint(row.get("rgb", INK), ta * 0.92),
                  row.get("track", 0.0), al)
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
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 125), (0, 0, 0, 165), (0, 0, 0, 205)], [0.0, 0.3, 1.0]))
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
            dtext(c, res, s, x, y, fs, "note", paint((232, 236, 240), 0.92), 0.0, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global LOOP
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    LOOP = math.floor(dur * 30) / 30
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(0.99, 1.0, 1.03), grain=0.022, glow=0.26, vignette=0.6,
                curve=0.14, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.2, zmax=1.6, radius=None):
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
    t1_ten, t1_less, t1_choc, t1_same, t1_box = W(1, "Ten"), W(1, "less"), W(1, "chocolate"), W(1, "same"), W(1, "box")
    t2_shr, t2_tob, t2_tw = W(2, "shrinkflation"), W(2, "Toblerone"), W(2, "twenty")
    t3_uk, t3_mon, t3_wid, t3_gaps, t3_peaks = W(3, "UK"), W(3, "Mondelez"), W(3, "widened"), W(3, "gaps"), W(3, "peaks")
    t4_four, t4_bar, t4_three, t4_grams = W(4, "four"), W(4, "bar"), W(4, "three"), W(4, "grams")
    t5_one, t5_sev, t5_bar, t5_fifty = W(5, "one"), W(5, "seventy"), W(5, "bar"), W(5, "fifty")
    t6_box, t6_price = W(6, "box"), W(6, "price")
    t6_same1, t6_same2 = W(6, "Same"), W(6, "same")
    t7_mon, t7_blamed, t7_ing, t7_costs = W(7, "Mondelez"), W(7, "blamed"), W(7, "ingredient"), W(7, "costs")
    t8_back, t8_peaks, t8_tw, t8_two = W(8, "backlash"), W(8, "peaks"), W(8, "twenty"), W(8, "two")
    t9_one, t9_sold, t9_pound, t9_new, t9_exp, t9_two = W(9, "one"), W(9, "sold"), W(9, "pound"), W(9, "new"), \
        W(9, "expected"), W(9, "two")
    t10_per, t10_sixty, t10_then, t10_one = W(10, "Per"), W(10, "sixty-seven"), W(10, "then"), W(10, "one")
    t11_eighty, t11_more, t11_gram = W(11, "eighty-seven"), W(11, "more"), W(11, "gram")
    t12_shr, t12_hides, t12_rise, t12_pack = W(12, "Shrinkflation"), W(12, "hides"), W(12, "rise"), W(12, "pack")
    t13_check, t13_per, t13_hund, t13_not, t13_box, t13_stk = W(13, "check"), W(13, "per"), W(13, "hundred"), \
        W(13, "not"), W(13, "box"), W(13, "sticker")
    t14_or, t14_pay, t14_same = W(14, "or"), W(14, "pay"), W(14, "same")

    # ============================================================ the world
    board = Panel()
    film.items[film.items.index(film.board)] = board
    film.board = board

    BX = 5200.0                                                  # column B
    CW = 1700.0                                                  # half a cluster's width
    SW = 3300.0
    AX0, AX1 = -2050.0, 2600.0                                   # bay A between its uprights
    BX0, BX1 = 2600.0, 7250.0                                    # bay B
    add(Uprights([AX0, 2600.0, BX1]))
    add(Tube(0.0, -4250.0, 3000.0))
    add(Tube(BX, -4250.0, 3000.0))

    # ============================================================ A1 HOOK (frame 0; line 1; the loop)
    QT = -3480.0
    hdr = add(Header(0.0, QT, SW, [(F.Q_TXT[0], 420.0, "sign", INK), (F.Q_TXT[1], 470.0, "sign", RED)]))
    HB = QT + hdr.h
    CAR_L, CAR_H = 2900.0, 820.0
    SY1 = HB + 330.0 + 200.0 + 230.0 + CAR_H                     # the hook shelf
    dimy = SY1 - CAR_H - 230.0
    add(Dim(-CAR_L / 2 - 70.0, CAR_L / 2 + 70.0, dimy, F.HOOK_SAME, 200.0, pulses=(t1_same,)))
    hook_bar = add(Bar(0.0, SY1, CAR_L, CAR_H, 6, [(-5.0, F.KEEP_BIG)], red_keys=[(-5.0, 1.0)],
                       flares=(t1_ten - 0.03, t1_less), note=F.SCALE_NOTE))
    s1 = add(Shelf(AX0, AX1, SY1))
    hl = add(ESL(-820.0, s1.chan_top() + 20.0, 1640.0, 640.0, [(-5.0, [
        dict(text=f"{F.BIG_OLD} G", dx=90.0, dy=250.0, size=190.0, font="labb", rgb=shade(INK, 2.6)),
        dict(text=f"{F.BIG_NEW} G", dx=90.0, dy=505.0, size=250.0, font="labb", rgb=INK),
        dict(text="PER BAR", dx=90.0, dy=250.0, size=120.0, font="lab", rgb=shade(INK, 2.6), align="right"),
    ])], strike=(-5.0, 0)))
    wob = add(Wobbler(900.0, s1.chan_top() + 140.0, 60.0, 700.0, 640.0,
                      [(F.HOOK_PCT, 600.0, "sign"), (F.HOOK_PCT_LAB, 160.0, "labb")], pulses=(t1_ten - 0.02,)))
    wob.period = dur / max(1, round(dur / wob.period))
    WOB_B = s1.chan_top() + 140.0 + 700.0 + 640.0
    src_y = hl.top + hl.h + 230.0
    hs1 = add(Ink(f"TOBLERONE, UK {F.MID} {F.CHANGE_YEAR}", -1650.0, src_y + mcap("note", 165.0), 165.0, font="note",
                  rgb=WHITE, align="left", max_w=1500.0))
    hs2 = add(Ink("ITV NEWS, FORTUNE", -1650.0, src_y + 230.0 + mcap("note", 150.0), 150.0, font="note", rgb=MUTE,
                  align="left", max_w=1500.0))
    A1B = max(WOB_B, hs2.y)
    bA = (-CW, QT - 40.0, CW, A1B + 60.0)

    GAP = 2000.0
    # ============================================================ A2 DEF (line 2)
    DT = A1B + GAP + CAR_H                                       # the shelf; a bar stands on it
    add(Bar(0.0, DT, CAR_L, CAR_H, 6, [(-5.0, F.KEEP_BIG)], red_keys=[(-5.0, 0.55)], t_in=L(2) - 0.5))
    s2 = add(Shelf(AX0, AX1, DT))
    defl = add(ESL(0.0, s2.chan_top() + 20.0, SW, 1500.0, [
        (L(2) - 0.35, [dict(text=F.DEF_HEAD, dy=470.0, size=400.0, font="sign", align="center", max_w=2900.0),
                       dict(text=F.DEF_LINES[0], dy=890.0, size=300.0, font="labb", rgb=RED, align="center"),
                       dict(text=F.DEF_LINES[1], dy=1230.0, size=300.0, font="labb", rgb=RED, align="center")]),
    ]))
    for r_ in defl.states[0][1]:
        r_["t"] = t2_shr - 0.03
    tag_y = defl.top + defl.h + 180.0
    dtag = add(ESL(0.0, tag_y, 2500.0, 470.0, [(-5.0, [
        dict(text=F.DEF_TAG, dy=300.0, size=210.0, font="labb", align="center", max_w=2200.0, t=t2_tw - 0.03)])],
        t_in=t2_tob - 0.25))
    A2B = tag_y + 470.0
    bD = (-CW, DT - CAR_H - 80.0, CW, A2B + 80.0)

    # ============================================================ A3 CUT (lines 3-6)
    CT = A2B + GAP
    c_head = add(Ink(F.CUT_MAKER, 0.0, CT + mcap("labb", 300.0), 300.0, t_in=t3_mon - 0.1, font="labb", max_w=SW))
    c_date = add(Ink(F.CUT_HEAD, 0.0, c_head.y + 120.0 + mcap("lab", 220.0), 220.0, t_in=L(3) - 0.2, rgb=RED_HI,
                     glow=RED_HI))
    SB = c_date.y + 260.0 + CAR_H                                # the big bar's shelf
    big = add(Bar(0.0, SB, CAR_L, CAR_H, 6, [(-5.0, 1.0), (t3_wid, 1.0), (t3_wid + 0.9, F.KEEP_BIG)], t_in=L(3) - 0.4,
                  red_keys=[(-5.0, 0.0), (t3_wid + 0.3, 0.0), (t3_wid + 0.9, 1.0)], flares=(t4_three,),
                  note=F.SCALE_NOTE))
    s3 = add(Shelf(AX0, AX1, SB))
    bl = add(ESL(-820.0, s3.chan_top() + 20.0, 1640.0, 560.0, [
        (-5.0, [dict(text=F.LBL_BIG[0], dx=110.0, dy=390.0, size=300.0, font="labb", t=t4_four - 0.03)]),
        (t4_three - 0.03, [dict(text=F.LBL_BIG[1], dx=110.0, dy=390.0, size=300.0, font="labb")]),
    ], t_in=L(3) - 0.3))
    bcut = add(ESL(820.0, s3.chan_top() + 20.0, 1300.0, 560.0, [(-5.0, [
        dict(text=F.CUT_BIG_TXT, dy=390.0, size=300.0, font="labb", rgb=RED, align="center", t=t4_three + 0.12)])],
        t_in=L(4) - 0.2))
    SM_L, SM_H = 2200.0, 640.0
    SS = bl.top + 560.0 + 420.0 + SM_H                           # the small bar's shelf
    small = add(Bar(-250.0, SS, SM_L, SM_H, 5, [(-5.0, 1.0), (t5_one, 1.0), (t5_fifty, F.SMALL_NEW / F.SMALL_OLD)],
                    t_in=L(4) + 0.3, red_keys=[(-5.0, 0.0), (t5_fifty - 0.3, 0.0), (t5_fifty + 0.2, 1.0)]))
    s4 = add(Shelf(AX0, AX1, SS))
    sl = add(ESL(-820.0, s4.chan_top() + 20.0, 1640.0, 560.0, [
        (-5.0, [dict(text=F.LBL_SMALL[0], dx=110.0, dy=390.0, size=300.0, font="labb", t=t5_sev - 0.1)]),
        (t5_fifty - 0.03, [dict(text=F.LBL_SMALL[1], dx=110.0, dy=390.0, size=300.0, font="labb")]),
    ], t_in=L(4) + 0.4))
    scut = add(ESL(820.0, s4.chan_top() + 20.0, 1300.0, 560.0, [(-5.0, [
        dict(text=F.CUT_SMALL_TXT, dy=390.0, size=300.0, font="labb", rgb=RED, align="center", t=t5_fifty + 0.12)])],
        t_in=L(5) - 0.1))
    # line 6: the scanner sweeps the labels; three ticks
    add(Scan(-1640.0, 1470.0, bl.top + 300.0, t6_same1 - 0.25, t6_same1 + 0.25))
    add(Scan(-1640.0, 1470.0, sl.top + 300.0, t6_same1 + 0.1, t6_price + 0.4))
    TY = sl.top + 560.0 + 260.0
    ticks = []
    for k_, (txt, tt) in enumerate(zip(F.SAME, (L(6) - 0.05, t6_box - 0.03, t6_price - 0.03))):
        ticks.append(add(ESL(-1130.0 + 1130.0 * k_, TY, 1060.0, 400.0, [(-5.0, [
            dict(text=txt, dx=60.0, dy=265.0, size=170.0, font="labb", align="center", max_w=760.0, check=True,
                 rgb=RED if k_ == 2 else INK, t=tt)])], t_in=L(6) - 0.35, led=False)))
    ssrc = add(Ink(F.SAME_SRC, 0.0, TY + 400.0 + 120.0 + mcap("note", 150.0), 150.0, t_in=t6_price + 0.1, font="note",
                   rgb=MUTE, max_w=SW))
    A3B = ssrc.y + 60.0
    bC3 = (-CW, CT - 60.0, CW, bl.top + 560.0 + 60.0)            # lines 3-4: the big bar
    bC6 = (-CW, SB - CAR_H - 80.0, CW, A3B + 20.0)                # lines 5-6: both bars, labels, ticks
    bC5 = bC6
    for it_ in (c_head, c_date):
        it_.away = (L(5) - 0.25, None)

    # ============================================================ A4 WHY (line 7)
    NT = A3B + GAP
    NH = 2350.0
    note = add(Notice(0.0, NT, SW, NH, [
        dict(text=F.WHY_HEAD, dy=430.0, size=300.0, font="labb"),
        dict(text=F.WHY_QUOTE[0], dy=1000.0, size=250.0, font="lab", max_w=2900.0, t=t7_blamed - 0.1),
        dict(text=F.WHY_QUOTE[1], dy=1330.0, size=250.0, font="lab", max_w=2900.0, t=t7_blamed - 0.1),
        dict(text=F.WHY_SRC, dy=1800.0, size=150.0, font="note", rgb=(96, 96, 100), max_w=2900.0, t=t7_costs),
        dict(text="RECREATION: WORDS FROM THE COMPANY'S STATEMENT", dy=2050.0, size=130.0, font="note",
             rgb=(120, 120, 124), max_w=2900.0, t=t7_costs + 0.1),
    ], t_in=L(7) - 0.3, rot=-0.8))
    add(Ring(0.0, NT + 1170.0, 3150.0, 760.0, t7_ing - 0.05, width=24.0))
    bN = (-CW, NT - 120.0, CW, NT + NH + 80.0)

    # ============================================================ B3 LESSON (lines 12-13)
    lh = add(Header(BX, QT, SW, [(F.LESSON_HEAD[0], 400.0, "sign", INK), (F.LESSON_HEAD[1], 420.0, "sign", RED)],
                    t_in=L(12) - 0.25))
    LY = QT + lh.h + 330.0
    big_l = add(ESL(BX, LY, SW, 1800.0, [(-5.0, [
        dict(text=f"{F.BACK_G} G {F.MID} {F.BACK_YEAR}", dx=150.0, dy=290.0, size=190.0, font="lab"),
        dict(text=F.PRICE_TXT_200, dx=150.0, dy=1000.0, size=720.0, font="fig"),
        dict(text=F.EXPECTED, dx=150.0, dy=290.0, size=160.0, font="labb", rgb=RED, align="right"),
        dict(text=f"{F.UNIT_TXT_200} PER 100 G", dx=150.0, dy=1450.0, size=290.0, font="labb", rgb=RED),
    ])], t_in=L(12) + 0.2))
    urow = big_l.states[0][1][3]
    ub = big_l.row_box(urow)
    add(Scan(BX - 1600.0, BX + 1450.0, ub.centerY(), t13_per - 0.15, t13_hund + 0.5, drift=30.0))
    add(Ring(ub.centerX(), ub.centerY() - 10.0, ub.width() + 260.0, ub.height() + 230.0, t13_hund + 0.1, width=26.0))
    chk = add(Ink(F.CHECK, BX, big_l.top + 1800.0 + 170.0 + mcap("labb", 260.0), 260.0, t_in=t13_check - 0.05,
                  font="labb", rgb=WHITE, max_w=SW, glow=COOL))
    nb = add(Ink(F.NOT_BOX, BX, chk.y + 100.0 + mcap("lab", 210.0), 210.0, t_in=t13_not - 0.05, font="lab", rgb=RED_HI,
                 max_w=SW))
    B3B = nb.y + 60.0
    bL12 = (BX - CW, QT - 40.0, BX + CW, big_l.top + 1800.0 + 60.0)
    bL13 = (BX - CW, QT - 40.0, BX + CW, B3B + 20.0)

    # ============================================================ B2 PRICE (lines 9-11)
    cL150, cL200 = 1300.0, 1300.0 * F.BACK_G / F.SMALL_OLD
    PCH = 560.0
    SP = B3B + GAP + PCH                                         # shelf with the two small cartons
    gone11 = (E(10) - 0.12, None)
    add(Bar(BX - 830.0, SP, cL150, PCH, 5, [(-5.0, F.SMALL_NEW / F.SMALL_OLD)], t_in=L(9) - 0.45,
            red_keys=[(-5.0, 0.5)], away=gone11))
    add(Bar(BX + 830.0, SP, cL200 * 0.92, PCH, 6, [(-5.0, 1.0)], t_in=L(9) - 0.45, away=gone11))
    sp = add(Shelf(BX0, BX1, SP, away=gone11))
    PW, PH = 1560.0, 1180.0
    pl = add(ESL(BX - 830.0, sp.chan_top() + 20.0, PW, PH, [(-5.0, [
        dict(text=f"{F.SMALL_NEW} G", dx=100.0, dy=250.0, size=190.0, font="lab"),
        dict(text=F.PRICE_TXT_150, dx=100.0, dy=720.0, size=440.0, font="fig", t=t9_pound - 0.12),
        dict(text=f"{F.UNIT_TXT_150} PER 100 G", dx=100.0, dy=1000.0, size=165.0, font="labb", t=t10_sixty - 0.03),
    ])], t_in=L(9) - 0.4, away=gone11))
    pr = add(ESL(BX + 830.0, sp.chan_top() + 20.0, PW, PH, [(-5.0, [
        dict(text=f"{F.BACK_G} G", dx=100.0, dy=250.0, size=190.0, font="lab"),
        dict(text=F.EXPECTED, dx=100.0, dy=250.0, size=150.0, font="labb", rgb=RED, align="right", t=t9_exp - 0.05),
        dict(text=F.PRICE_TXT_200, dx=100.0, dy=720.0, size=440.0, font="fig", rgb=INK, t=t9_two - 0.03),
        dict(text=f"{F.UNIT_TXT_200} PER 100 G", dx=100.0, dy=1000.0, size=165.0, font="labb", rgb=RED,
             t=t10_one - 0.03),
    ])], t_in=L(9) - 0.35, away=gone11))
    # the coins (true relative diameters) on the next shelf
    K_MM = 22.0
    d1, d50 = F.COIN_1_MM * K_MM, F.COIN_50_MM * K_MM
    SC = pl.top + PH + 300.0 + d50 + 60.0
    add(Coin(BX - 830.0, SC, d1, "pound", t9_pound - 0.25))
    xs_ = [BX + 830.0 - d1 - 60.0, BX + 830.0, BX + 830.0 + (d1 + d50) / 2 + 60.0]
    for k_, (xx, dd, kk) in enumerate(zip(xs_, (d1, d1, d50), ("pound", "pound", "fifty"))):
        add(Coin(xx - 220.0, SC, dd, kk, t9_two - 0.28 + 0.12 * k_))
    sc = add(Shelf(BX0, BX1, SC))
    psrc = add(Ink(F.PRICE_SRC, BX, sc.chan_top() + 150.0 + mcap("note", 165.0), 165.0, t_in=t9_two + 0.2, font="note",
                   rgb=WHITE, max_w=SW))
    # price per 100 g: a receipt with two bars to scale
    RT = psrc.y + 420.0
    RH = 2500.0
    UK_ = 2350.0 / F.UNIT_200                                   # world px per GBP per 100 g
    rx0 = BX - 1650.0 + 160.0
    rc = add(Receipt(BX, RT, SW, RH, [
        dict(text=F.UNIT_HEAD, dy=300.0, size=230.0, font="labb", align="center"),
        dict(text=F.UNIT_MATH[0], dy=520.0, size=135.0, font="rcpt", align="center", t=t10_sixty + 0.1),
        dict(text=F.UNIT_MATH[1], dy=700.0, size=135.0, font="rcpt", align="center", t=t10_one + 0.1),
        dict(text=f"{F.SMALL_NEW} G BAR", dy=905.0, size=150.0, font="labb", t=t10_sixty - 0.1),
        dict(text=F.UNIT_TXT_150, dy=905.0, size=150.0, font="labb", align="right", t=t10_sixty - 0.03),
        dict(text=f"{F.BACK_G} G BAR", dy=1265.0, size=150.0, font="labb", t=t10_one - 0.1),
        dict(text=F.UNIT_TXT_200, dy=1265.0, size=150.0, font="labb", rgb=RED, align="right", t=t10_one - 0.03),
    ], t_in=L(10) + 0.02))
    add(PriceBar(rx0, RT + 1030.0, UK_ * F.UNIT_150, 150.0, t10_sixty - 0.03))
    add(PriceBar(rx0, RT + 1390.0, UK_ * F.UNIT_200, 150.0, t10_one - 0.03,
                 red=(t11_eighty - 0.05, F.UNIT_150 / F.UNIT_200)))
    assert rx0 + UK_ * F.UNIT_200 <= BX + 1650.0 - 150.0
    up = add(Ink(F.UP_TXT, BX, RT + 1720.0 + mcap("fig", 470.0), 470.0, t_in=t11_eighty - 0.03, font="fig", rgb=RED,
                 sound=True))
    upl = add(Ink(F.UP_LAB, BX, up.y + 90.0 + mcap("labb", 200.0), 200.0, t_in=t11_more - 0.05, font="labb", rgb=INK))
    upn = add(Ink(F.UP_NOTE, BX, RT + RH + 200.0 + mcap("note", 165.0), 165.0, t_in=t11_eighty + 0.3, font="note",
                  rgb=WHITE, max_w=SW))
    B2B = upn.y + 60.0
    bP9 = (BX - CW, SP - PCH - 80.0, BX + CW, psrc.y + 80.0)     # line 9: cartons, labels, coins
    bP10 = (BX - CW, sp.chan_top() - 60.0, BX + CW, RT + 1500.0)  # line 10: labels' unit rows + bars
    bP11 = (BX - CW, SC - d50 - 120.0, BX + CW, B2B + 20.0)       # line 11: coins, source, the receipt

    # ============================================================ B1 BACK (line 8)
    BT = B2B + GAP
    b_head = add(Ink(F.BACK_HEAD, BX, BT + mcap("labb", 300.0), 300.0, t_in=L(8) - 0.3, font="labb", max_w=SW))
    b_sub = add(Ink(F.BACK_SUB, BX, b_head.y + 110.0 + mcap("note", 165.0), 165.0, t_in=t8_back, font="note", rgb=MUTE,
                    max_w=SW))
    L170 = 2300.0
    BH = 680.0
    SB1 = b_sub.y + 300.0 + BH
    bar150 = add(Bar(BX - 1700.0 + 50.0 + L170 / 2, SB1, L170, BH, 6, [(-5.0, F.SMALL_NEW / F.SMALL_OLD)],
                     t_in=L(8) - 0.3, red_keys=[(-5.0, 0.6)]))
    sb1 = add(Shelf(BX0, BX1, SB1))
    add(ESL(BX - 800.0, sb1.chan_top() + 20.0, 1500.0, 520.0, [(-5.0, [
        dict(text=F.BACK_LBL[0], dx=110.0, dy=370.0, size=280.0, font="labb")])], t_in=L(8) - 0.25))
    add(Ink(f"GAPS, {F.CHANGE_YEAR}", BX + 820.0, sb1.chan_top() + 20.0 + 260.0 + mcap("lab", 200.0) / 2, 200.0,
            t_in=L(8) - 0.2, rgb=RED_HI, font="lab"))
    L200 = L170 * F.BACK_G / F.SMALL_OLD
    SB2 = sb1.chan_top() + 20.0 + 520.0 + 380.0 + BH
    bar200 = add(Bar(BX - 1700.0 + 50.0 + L200 / 2, SB2, L200, BH, 7, [(-5.0, 1.0)], t_in=t8_peaks - 0.1))
    sb2 = add(Shelf(BX0, BX1, SB2))
    b200 = add(ESL(BX - 800.0, sb2.chan_top() + 20.0, 1500.0, 520.0, [(-5.0, [
        dict(text=F.BACK_LBL[1], dx=110.0, dy=370.0, size=280.0, font="labb", t=t8_two - 0.03)])], t_in=t8_peaks))
    add(Ink(f"NO GAPS, {F.BACK_YEAR}", BX + 820.0, sb2.chan_top() + 20.0 + 260.0 + mcap("lab", 200.0) / 2, 200.0,
            t_in=t8_two + 0.15, rgb=WHITE, font="lab"))
    bB1 = (BX - CW, BT - 60.0, BX + CW, b200.top + 520.0 + 60.0)
    assert L200 < 3300.0

    # ============================================================ lights
    def win(a, b, lo=0.25):
        return [(-5.0, lo), (a - 0.4, lo), (a, 1.0), (b, 1.0), (b + 0.5, lo)]
    cy_ = lambda b: (b[1] + b[3]) / 2                                                  # noqa: E731
    add(Lights([
        (0.0, cy_(bA), 3800.0, COOL, 0.16, 1.1, [(-5.0, 1.0)]),
        (0.0, cy_(bD), 3400.0, COOL, 0.13, 0.9, win(L(2), E(2) + 0.3)),
        (0.0, cy_(bC5), 3800.0, COOL, 0.13, 1.2, win(L(3), E(6) + 0.3)),
        (0.0, cy_(bN), 3400.0, COOL, 0.12, 0.9, win(L(7), E(7) + 0.3)),
        (BX, cy_(bB1), 3600.0, COOL, 0.13, 1.0, win(L(8), E(8) + 0.3)),
        (BX, cy_(bP10), 4000.0, COOL, 0.13, 1.3, win(L(9), E(11) + 0.3)),
        (BX, cy_(bL13), 3800.0, COOL, 0.14, 1.1, win(L(12), E(13) + 0.3)),
    ]))

    # ============================================================ camera
    sh = lambda b, dx=0.0, dy=0.0: (b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)     # noqa: E731
    z0 = frame(0.0, *bA, rot=-0.1, light=(0.0, SY1 - 300.0))
    frame(t1_ten + 0.35, *sh(bA, -20.0, 20.0), rot=-0.16, k=1.02, light=(0.0, SY1 - 200.0))
    frame(E(1) - 0.05, *sh(bA, 20.0, 50.0), rot=-0.05, k=1.04, light=(0.0, SY1))
    # A2 DEF
    frame(L(2) + 0.3, *bD, rot=0.08, light=(0.0, DT + 600.0))
    frame(t2_tw + 0.1, *sh(bD, 0.0, 30.0), rot=0.05, k=1.02, light=(0.0, DT + 1000.0))
    frame(E(2) + 0.05, *sh(bD, 0.0, 50.0), rot=0.04, k=1.03, light=(0.0, DT + 1100.0))
    # A3 CUT
    frame(L(3) + 0.35, *bC3, rot=-0.06, light=(0.0, SB - 500.0))
    frame(t3_wid + 0.3, *sh(bC3, 0.0, 40.0), rot=-0.04, k=1.02, light=(0.0, SB - 400.0))
    frame(t4_three + 0.2, *sh(bC3, 0.0, 60.0), rot=-0.02, k=1.03, light=(-500.0, SB + 300.0))
    frame(E(4) + 0.02, *sh(bC3, 0.0, 70.0), rot=-0.01, k=1.035, light=(-500.0, SB + 300.0))
    frame(L(5) + 0.3, *bC5, rot=0.05, light=(-200.0, SS - 300.0))
    frame(E(5) + 0.05, *sh(bC5, 0.0, 30.0), rot=0.03, k=1.02, light=(-300.0, SS))
    frame(L(6) + 0.3, *bC6, rot=-0.04, light=(0.0, TY - 400.0))
    frame(E(6) + 0.05, *sh(bC6, 0.0, 40.0), rot=-0.02, k=1.02, light=(0.0, TY))
    # A4 WHY
    frame(L(7) + 0.3, *bN, rot=0.06, light=(0.0, NT + 1000.0))
    frame(E(7) + 0.05, *sh(bN, 0.0, 40.0), rot=0.03, k=1.03, light=(0.0, NT + 1200.0))
    # B1 BACK
    frame(L(8) + 0.35, *bB1, rot=-0.05, light=(BX, SB1))
    frame(t8_two + 0.2, *sh(bB1, 0.0, 40.0), rot=-0.03, k=1.02, light=(BX, SB2 - 300.0))
    frame(E(8) + 0.05, *sh(bB1, 0.0, 60.0), rot=-0.02, k=1.03, light=(BX, SB2 - 200.0))
    # B2 PRICE
    frame(L(9) + 0.3, *bP9, rot=0.05, light=(BX, sp.chan_top() + 600.0))
    frame(t9_two + 0.25, *sh(bP9, 0.0, 30.0), rot=0.03, k=1.02, light=(BX + 400.0, SC - 400.0))
    frame(E(9) + 0.05, *sh(bP9, 0.0, 40.0), rot=0.02, k=1.025, light=(BX + 400.0, SC - 400.0))
    frame(L(10) + 0.3, *bP10, rot=-0.04, light=(BX, RT + 300.0))
    frame(E(10) + 0.02, *sh(bP10, 0.0, 30.0), rot=-0.02, k=1.02, light=(BX, RT + 900.0))
    frame(t11_eighty + 0.15, *bP11, rot=0.04, light=(BX, RT + 1500.0))
    frame(E(11) + 0.05, *sh(bP11, 0.0, 30.0), rot=0.02, k=1.02, light=(BX, RT + 1700.0))
    # B3 LESSON
    frame(L(12) + 0.4, *bL12, rot=-0.05, light=(BX, QT + 700.0))
    frame(E(12) + 0.05, *sh(bL12, 0.0, 40.0), rot=-0.03, k=1.02, light=(BX, QT + 900.0))
    frame(L(13) + 0.3, *bL13, rot=0.05, light=(BX, LY + 900.0))
    frame(t13_hund + 0.3, *sh(bL13, 0.0, 20.0), rot=0.03, k=1.01, light=(BX, ub.centerY()))
    frame(L(14) + 0.02, *sh(bL13, 0.0, 30.0), rot=0.02, k=1.015, light=(BX, chk.y))
    frame(t14_pay - 0.1, *sh(bL13, 0.0, 35.0), rot=0.02, k=1.017, light=(BX, chk.y))
    t_A = E(14) - 0.15
    frame(t_A, *bA, rot=-0.1, light=(0.0, SY1 - 300.0))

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
    film.cue("impact", t1_ten - 0.02, 0.10)
    film.cue("impact", t4_three - 0.02, 0.07)
    film.cue("impact", t5_fifty - 0.02, 0.05)
    film.cue("impact", t9_two - 0.02, 0.07)
    film.cue("impact", t11_eighty - 0.02, 0.09)
    film.cue("riser", t8_back - 1.0, 0.04, dur=1.0)
    film.cue("boom", t12_hides - 0.02, 0.12)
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
    film._wobble_period = 2 * math.pi / 1.3
    return film
