"""176: HOW SPOTIFY MAKES MONEY: FIRST YEARLY PROFIT AFTER 18 YEARS.  Vertical Short (1080x1920) on this film's own
world, THE CONTROL ROOM AFTER THE SESSION: a large recording console at night, seen from straight above. Slate-blue
anodised aluminium channel strips with EQ knobs under coloured caps, long-throw faders, green / amber / red LED
ladders and LED panels, backlit red 7-segment readouts behind black glass, cream masking-tape scribble strips written
in black (and red) marker. A cool room light with warm lamp pools over each module. Type: Barlow Condensed (the
console's silk-screen legends), Permanent Marker (the tape), 7-segment digits drawn in code. Every figure comes from
facts.py and lands whole on its spoken word (before it: dashes or ????; never a rolling number).

  TRUE SCALE  The hook: 18 meter strips, one per year 2006-2023 (each with only its red floor LED lit: no full-year
              profit), then a 19th, 2024, that climbs green. The LED panels: 1 cell = EUR 100 million, 10 cells a
              row = EUR 1 billion. FY2024 revenue = 156.73 cells, the top 11.38 green (net profit); FY2025 revenue =
              171.86 cells, the top 22.12 green. The fader scales for price and staff are proportional (0 at the
              bottom): $9.99 -> $11.99 is +20%, 9,248 -> 7,261 staff is -21%.
  Layout (x right, y down, world px):
      A   HOOK     readout 18 YEARS; tape WHY SO LONG?; the 19-strip meter bridge        (x X1, top)     1, 13
      B   SHARE    SEND knob to 2/3; readout $11B+ PAID TO THE MUSIC INDUSTRY            (x X1)          2, 3
      C   BILLS    LISTENERS + ROYALTIES faders (LINK lit) and the PROFIT meter -EUR532M (x X1, low)     4
      D   LEVERS   PRICE fader up ($9.99 -> $11.99), STAFF fader down (9,248 -> 7,261)   (x X2, low)     5
      EF  PANELS   LED panels FY2024 and FY2025                                          (x X2)          6-10
      G   LESSON   tape COST TIED TO / EVERY SALE?; GROWTH, COST, PRICE faders, PROFIT    (x X2, top)     11-12
Camera: A (frame 0) -> down column 1 through B, C -> whip right to D -> up to the panels (E, push in, F, both) ->
up to G -> a glide left into A; the last 0.5 s hold it frame by frame (handheld wobble cancelled), so the last frame
is the first.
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
from engine import SAMPLING, Film, Item, ease_in_out, ease_out_cubic, paint, ramp  # noqa: E402

# ------------------------------------------------------------------ the look
BG = (30, 33, 40)                  # under everything
FACE = (28, 31, 38)                # a module's face
GLASS = (6, 7, 9)                  # the readouts' black glass
SILK = (218, 223, 230)             # silk-screen legends
SMUTE = (150, 158, 170)            # quieter legends, sources
TINK = (22, 20, 22)                # black marker on tape
PEN = (200, 30, 30)                # red marker
LRED, LRED_OFF = (255, 54, 40), (40, 12, 11)
LGRN, LGRN_OFF = (70, 238, 118), (10, 32, 18)
LAMB, LAMB_OFF = (255, 170, 44), (40, 26, 9)
CAPC = (196, 197, 192)             # fader caps
SHADOW = (2, 3, 5)
DIM = (4, 5, 8)                    # the spotlight's falloff

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
X1, X2 = 0.0, 4900.0
HW = 1700.0                        # half width of a cluster
DUR = 45.0


# ------------------------------------------------------------------ font metrics and drawing helpers
_TF = {}


def tf(font):
    if font not in _TF:
        _TF[font] = skia.Typeface.MakeFromFile(str(HERE / "fonts" / f"{font}.ttf"))
    return _TF[font]


def mw(text, size, font, track=0.0):
    f = skia.Font(tf(font), size)
    return sum(f.getWidths(f.textToGlyphs(text))) + track * size * max(0, len(text) - 1)


def cap(font):
    return skia.Font(tf(font), 1000).getMetrics().fCapHeight / 1000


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


def fit(text, width, font, track=0.0, cap_=None):
    s = width / max(1e-6, mw(text, 1000, font, track)) * 1000
    return min(s, cap_) if cap_ else s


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


def tile_rect(c, img, rect, tw_, p=None, ox=0.0, oy=0.0, pad=0.5):
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles, never an image shader)."""
    th_ = tw_ * img.height() / img.width()
    if p is None:
        p = skia.Paint()
    p.setAntiAlias(False)
    x0 = math.floor((rect.left() - ox) / tw_) * tw_ + ox
    y0 = math.floor((rect.top() - oy) / th_) * th_ + oy
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw_ + pad, th_ + pad), SAMPLING, p)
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


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def shade(rgb, k):
    return tuple(max(0, min(255, int(v * k))) for v in rgb)


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def jit(seed, k):
    """A steady pseudo-random number in -1..1 for (seed, k)."""
    v = math.sin(seed * 12.9898 + k * 78.233) * 43758.5453
    return 2 * (v - math.floor(v)) - 1


def soft_shadow(c, res, r, a, rgb=SHADOW, grow=0.10, dx=0.0, dy=0.0):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(dx, dy).makeOutset(g * 0.6, g), SAMPLING, p)


def glow_rect(c, res, r, rgb, a, out):
    """A soft light around a lit LED (the rshadow sprite, tinted): cheap, no blur filter."""
    if a <= 0.01:
        return
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kSrcIn))
    p.setBlendMode(skia.BlendMode.kPlus)
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOutset(out, out), SAMPLING, p)


def round_shadow(c, res, x, y, r, a, dx=0.0, dy=0.0):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    c.drawImageRect(tex(res, "shadow", 128), skia.Rect.MakeLTRB(x - r + dx, y - r + dy, x + r + dx, y + r + dy),
                    SAMPLING, p)


class It(Item):
    """Item with AWAY windows: away = [(t_leave, t_back), ...]: hidden from t_leave (a 0.3 s fade) until t_back (a
    0.35 s fade back in; None = for good). (-10, t) = hidden until the camera arrives at t."""
    away = None

    def _wins(self):
        if not self.away:
            return []
        return [self.away] if isinstance(self.away, tuple) else list(self.away)

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.3)
        for t0, t1 in self._wins():
            if t >= t0 and (t1 is None or t < t1):
                k *= 1 - ramp(t, t0, 0.3)
            elif t1 is not None and t >= t1 and t < t1 + 0.35:
                k *= ramp(t, t1, 0.35)
        return k

    def visible(self, t):
        for t0, t1 in self._wins():
            if t0 + 0.32 <= t < (t1 if t1 is not None else 1e9):
                return False
        return t >= self.t_in - 0.01 and (self.t_out is None or t < self.t_out + 0.35)

    def appear(self, t, dur=0.25):
        return 1.0 if self.t_in <= -1.0 else ramp(t, self.t_in, dur)


# ------------------------------------------------------------------ the desk, the lamps
def ground(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "desk", 2048), v, BOARD.DESK_W, None, pad=2.5 / max(1e-6, res.screen_scale))


class Desk(Item):
    """The console's surface: generic channel strips everywhere (make_board.py)."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        ground(c, res, res.view)


LAMP_BASE = (72, 78, 94)           # the room: cool and dim


class Lamps(Item):
    """Everything multiplied down to the cool room light, lifted back to warm lamp light in a soft pool over each
    module (the spotlight then follows the camera)."""
    z = 88

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools

    def draw(self, c, res, t):
        v = res.view
        lp_ = skia.Paint()
        lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp_)
        c.drawRect(v, paint(LAMP_BASE, 1.0))
        for (x, y, rx, ry) in self.pools:
            if x + rx * 1.3 < v.left() or x - rx * 1.3 > v.right() or y + ry * 1.3 < v.top() or y - ry * 1.3 > v.bottom():
                continue
            c.save()
            c.translate(x, y)
            c.scale(rx / ry, 1.0)
            p = rad(-ry * 0.06, -ry * 0.10, ry * 1.3, [(255, 250, 238), (248, 240, 226), LAMP_BASE], [0.0, 0.58, 1.0])
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawRect(skia.Rect.MakeLTRB(-ry * 1.4, -ry * 1.4, ry * 1.4, ry * 1.4), p)
            c.restore()
        c.restore()


# ------------------------------------------------------------------ type
KIND = {"silk": SILK, "smute": SMUTE, "ink": TINK, "pen": PEN, "green": LGRN, "red": LRED, "amber": LAMB,
        "white": (246, 246, 242)}
LIT = ("green", "red", "amber")


def draw_row(c, res, row, x, y, a, t):
    """One line of type. t (lands): before it nothing (or ph: a placeholder text / a dashed blank); never a rolling
    number. write=True: written left to right (marker). t_off fades a row out; t_back brings the placeholder back."""
    text, size, font = row["text"], row["size"], row.get("font", "silkb")
    track = row.get("track", 0.0)
    align = row.get("align", "left")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    kind = row.get("kind", "silk")
    tl = row.get("t")
    back = row.get("t_back")
    if back is not None and tl is not None and t >= back:
        tl = None if False else 1e9                    # the loop: the row is unset again
    if row.get("t_off") is not None and t >= row["t_off"] + 0.3:
        return
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    if tl is not None and t < tl:
        ph = row.get("ph")
        if isinstance(ph, str) and t >= row.get("ph_from", -99.0):
            prgb = KIND[row.get("ph_kind", "smute")]
            dtext(c, res, ph, x, y, size, font, paint(prgb, 0.85 * a), track, align)
        elif ph:
            gp = paint(row.get("ph_rgb", SMUTE), 0.7 * a, stroke=max(5.0, size * 0.03))
            gp.setPathEffect(skia.DashPathEffect.Make([size * 0.14, size * 0.10], 0.0))
            c.drawLine(x0, y + size * 0.05, x0 + w, y + size * 0.05, gp)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.10))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.25)
    aa = a * u
    if aa <= 0.01:
        return
    c.save()
    write = row.get("write", False)
    if tl is not None and t < tl + 0.18 and not write:                  # pressed in: a hair large, settling
        k = 1.0 + 0.05 * (1 - ramp(t, tl, 0.18))
        cy_ = y - size * 0.36
        cx_ = x0 + w / 2
        c.translate(cx_, cy_)
        c.scale(k, k)
        c.translate(-cx_, -cy_)
    rgb = row.get("rgb") or KIND[kind]
    if write and tl is not None and t < tl + row.get("wdur", 0.45):     # written left to right
        c.clipRect(skia.Rect.MakeLTRB(x0 - size, y - size * 1.4, x0 + (w + size) * ramp(t, tl, row.get("wdur", 0.45)),
                                      y + size))
    if kind in LIT:                                                     # lit legends glow a little
        dtext(c, res, text, x, y, size, font, paint(rgb, 0.45 * aa, blur=max(2.0, size * 0.10)), track, align)
    elif kind in ("silk", "smute", "white"):                            # printed on the dark face: a soft halo
        dtext(c, res, text, x, y + size * 0.03, size, font, paint((0, 0, 0), 0.5 * aa, blur=max(2.0, size * 0.06)),
              track, align)
    dtext(c, res, text, x, y, size, font, paint(rgb, 0.97 * aa), track, align)
    c.restore()


class Type(It):
    """Rows of type. (x, y) = the anchor; rows: dict(text, dy, size, font, kind, t, ph, max_w, dx, align, t_off)."""
    z = 70

    def __init__(self, x, y, rows, t_in=-5.0, t_out=None, w=3400.0, z=None, rot=0.0):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.rows, self.w, self.rot = x, y, list(rows), w, rot

    def bounds(self, res):
        dys = [r["dy"] for r in self.rows] or [0.0]
        dxs = [r.get("dx", 0.0) for r in self.rows] or [0.0]
        return skia.Rect.MakeLTRB(self.x + min(dxs) - self.w - 600, self.y + min(dys) - 1400,
                                  self.x + max(dxs) + self.w + 600, self.y + max(dys) + 500)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        if self.rot:
            c.save()
            c.translate(self.x, self.y)
            c.rotate(self.rot)
            c.translate(-self.x, -self.y)
        for row in self.rows:
            draw_row(c, res, row, self.x + row.get("dx", 0.0), self.y + row["dy"], a, t)
        if self.rot:
            c.restore()


# ------------------------------------------------------------------ modules, glass, tape
class Module(It):
    """A console module: a plate set into the desk (kind 'face': slate anodised, with a bevel and four screws) or a
    black-glass readout window ('glass')."""
    z = 10

    def __init__(self, x0, y0, x1, y1, kind="face", t_in=-5.0, r=36.0, screws=True):
        super().__init__(t_in, None, None, False)
        self.b, self.kind, self.r, self.screws = (x0, y0, x1, y1), kind, r, screws

    def bounds(self, res):
        x0, y0, x1, y1 = self.b
        return skia.Rect.MakeLTRB(x0 - 400, y0 - 400, x1 + 400, y1 + 500)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.b
        rr = rrect(x0, y0, x1, y1, self.r)
        soft_shadow(c, res, skia.Rect.MakeLTRB(x0, y0, x1, y1), 0.8 * a, grow=0.05, dy=36)
        if self.kind == "glass":
            c.drawRRect(rrect(x0 - 26, y0 - 26, x1 + 26, y1 + 26, self.r + 20), paint((52, 56, 64), a))
            c.drawRRect(rrect(x0 - 26, y0 - 26, x1 + 26, y1 + 26, self.r + 20), paint((96, 102, 114), 0.6 * a, stroke=6))
            c.drawRRect(rr, paint(GLASS, a))
            gp = lin(x0, y0, x1, y1, [(255, 255, 255, int(16 * a)), (255, 255, 255, 0), (255, 255, 255, 0),
                                      (255, 255, 255, int(7 * a))], [0.0, 0.32, 0.8, 1.0])
            c.drawRRect(rr, gp)
            c.drawRRect(rr, paint((0, 0, 0), 0.9 * a, stroke=10))
            return
        c.drawRRect(rr, paint(FACE, a))
        c.save()
        c.clipRRect(rr, True)
        tp = skia.Paint()
        tp.setAlphaf(0.55 * a)
        tile_rect(c, tex(res, "alu", 1024), skia.Rect.MakeLTRB(x0, y0, x1, y1), BOARD.ALU_TILE, tp,
                  pad=2.5 / max(1e-6, res.screen_scale))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), lin(x0, y0, x0, y1, [(255, 255, 255, int(10 * a)),
                                                                            (0, 0, 0, int(30 * a))]))
        c.restore()
        c.drawRRect(rr, paint((112, 120, 134), 0.55 * a, stroke=7))
        c.drawRRect(rrect(x0 + 14, y0 + 14, x1 - 14, y1 - 14, self.r - 8), paint((0, 0, 0), 0.35 * a, stroke=5))
        if self.screws:
            for sx, sy in ((x0 + 70, y0 + 70), (x1 - 70, y0 + 70), (x0 + 70, y1 - 70), (x1 - 70, y1 - 70)):
                round_shadow(c, res, sx + 6, sy + 10, 44, 0.6 * a)
                c.drawCircle(sx, sy, 26, paint((122, 128, 138), a))
                c.drawCircle(sx, sy, 26, paint((40, 42, 48), 0.8 * a, stroke=4))
                c.save()
                c.translate(sx, sy)
                c.rotate(30 + 47 * jit(int(sx), int(sy)))
                c.drawLine(-17, 0, 17, 0, paint((36, 38, 44), a, stroke=7))
                c.restore()


def tape_path(w, h, seed):
    """A strip of masking tape centred on (0, 0): straight long edges, torn (zig-zag) short ends."""
    p = skia.Path()
    n = max(5, int(h / 26))
    p.moveTo(-w / 2, -h / 2)
    p.lineTo(w / 2, -h / 2)
    for k in range(1, n + 1):
        p.lineTo(w / 2 + 14 * jit(seed, k) + (10 if k % 2 else -6), -h / 2 + h * k / n)
    p.lineTo(-w / 2, h / 2)
    for k in range(1, n + 1):
        p.lineTo(-w / 2 + 14 * jit(seed + 7, k) + (-10 if k % 2 else 6), h / 2 - h * k / n)
    p.close()
    return p


class Tape(It):
    """A strip of masking tape stuck on the desk, with a word in marker. t_write: written on in wdur (before it the
    tape is blank, or shows ph); t_back: from then the placeholder again (the loop)."""
    z = 50

    def __init__(self, x, y, text, size, t_in=-5.0, rot=0.0, t_write=None, wdur=0.5, ink=TINK, w=None, h=None,
                 seed=1, ph=None, t_back=None, font="mark", pad=None, sfx=True):
        super().__init__(t_in, None, None, sfx)
        self.x, self.y, self.text, self.size, self.rot = x, y, text, size, rot
        self.t_write, self.wdur, self.ink, self.seed, self.ph, self.t_back, self.font = \
            t_write, wdur, ink, seed, ph, t_back, font
        pad = size * 0.55 if pad is None else pad
        self.w = w or (max(mw(text, size, font), mw(ph, size, font) if ph else 0) + 2 * pad)
        self.h = h or size * 1.5

    def bounds(self, res):
        r = max(self.w, self.h) / 2 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        out = []
        if self.t_in > -1:
            out.append(("tick", self.t_in, 0.12, {}))
        if self.t_write is not None and self.t_write > 0:
            out.append(("marker", self.t_write, 0.22, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.18)
        if a <= 0.01:
            return
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        if self.t_in > -1 and t < self.t_in + 0.2:
            k = 1.0 + 0.06 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.2)))
            c.scale(k, k)
        path = tape_path(self.w, self.h, self.seed)
        sp = paint((0, 0, 0), 0.55 * a, blur=self.h * 0.10)
        c.save()
        c.translate(8, 16)
        c.drawPath(path, sp)
        c.restore()
        c.save()
        c.clipPath(path, True)
        c.drawRect(skia.Rect.MakeLTRB(-self.w, -self.h, self.w, self.h), paint((232, 220, 186), a))
        tp = skia.Paint()
        tp.setAlphaf(a)
        tile_rect(c, tex(res, "tape", 512), skia.Rect.MakeLTRB(-self.w / 2 - 40, -self.h / 2, self.w / 2 + 40,
                                                               self.h / 2), BOARD.TAPE_TILE, tp, ox=self.seed * 97.0,
                  pad=1.5 / max(1e-6, res.screen_scale))
        c.drawRect(skia.Rect.MakeLTRB(-self.w, -self.h / 2, self.w, -self.h / 2 + self.h * 0.10),
                   paint((255, 255, 255), 0.10 * a))
        c.drawRect(skia.Rect.MakeLTRB(-self.w, self.h / 2 - self.h * 0.10, self.w, self.h / 2),
                   paint((120, 100, 60), 0.12 * a))
        c.restore()
        # the word
        txt, tl = self.text, self.t_write
        if self.t_back is not None and t >= self.t_back:
            tl = 1e9
        base = self.size * cap(self.font) / 2
        if tl is not None and t < tl:
            if self.ph:
                dtext(c, res, self.ph, 0, base, self.size, self.font, paint(self.ink, 0.88 * a), 0.0, "center")
            c.restore()
            return
        w = mw(txt, self.size, self.font)
        if tl is not None and t < tl + self.wdur:
            c.clipRect(skia.Rect.MakeLTRB(-w / 2 - self.size, -self.h, -w / 2 + (w + self.size) * ramp(t, tl, self.wdur),
                                          self.h))
        dtext(c, res, txt, 0, base, self.size, self.font, paint(self.ink, 0.9 * a), 0.0, "center")
        c.restore()


# ------------------------------------------------------------------ 7-segment digits
SEGS = {"0": "abcdef", "1": "bc", "2": "abdeg", "3": "abcdg", "4": "bcfg", "5": "acdfg", "6": "acdefg", "7": "abc",
        "8": "abcdefg", "9": "abcdfg", "-": "g", "?": "abeg", " ": ""}
_SEGP = {}


def seg_paths(h):
    """The seven segments of one digit cell (top-left at 0, 0; h tall), slanted, as skia paths."""
    key = round(h, 2)
    if key in _SEGP:
        return _SEGP[key]
    w, th, g, sl = 0.56 * h, 0.125 * h, 0.014 * h, 0.075

    def P(pts):
        p = skia.Path()
        for k, (px, py) in enumerate(pts):
            X = px + (h - py) * sl
            (p.moveTo if k == 0 else p.lineTo)(X, py)
        p.close()
        return p

    def hz(x0, x1, yc):
        return P([(x0 + g, yc), (x0 + g + th / 2, yc - th / 2), (x1 - g - th / 2, yc - th / 2), (x1 - g, yc),
                  (x1 - g - th / 2, yc + th / 2), (x0 + g + th / 2, yc + th / 2)])

    def vt(xc, y0, y1):
        return P([(xc, y0 + g), (xc + th / 2, y0 + g + th / 2), (xc + th / 2, y1 - g - th / 2), (xc, y1 - g),
                  (xc - th / 2, y1 - g - th / 2), (xc - th / 2, y0 + g + th / 2)])
    L_, R_ = th / 2, w - th / 2
    T_, M_, B_ = th / 2, h / 2, h - th / 2
    _SEGP[key] = dict(a=hz(L_, R_, T_), g=hz(L_, R_, M_), d=hz(L_, R_, B_), f=vt(L_, T_, M_), e=vt(L_, M_, B_),
                      b=vt(R_, T_, M_), c=vt(R_, M_, B_))
    return _SEGP[key]


NARROW = "1!"                      # '1' and its placeholder '!' (a short dash) take a narrow cell


def seg_adv(ch, h):
    return (0.42 if ch in NARROW else 0.76) * h


def seg_width(text, h):
    cells = [ch for ch in text if ch != "."]
    return sum(seg_adv(ch, h) for ch in cells) - 0.2 * h


def seg_ph(text):
    """The placeholder of a figure: a dash per digit, a short one where the figure has a 1 (same width)."""
    return "".join("." if ch == "." else ("!" if ch == "1" else "-") for ch in text)


def draw_seg(c, res, text, x, y, h, rgb, off_rgb, a, glow=1.0):
    """7-segment text with its top-left at (x, y); '.' lights the previous cell's decimal point."""
    segs = seg_paths(h)
    cells = []
    for ch in text:
        if ch == "." and cells:
            cells[-1][1] = True
        else:
            cells.append([ch, False])
    on_p = paint(rgb, a)
    off_p = paint(mix((8, 8, 10), off_rgb, 0.45), 0.7 * a)          # ghost segments: barely there
    gl_p = paint(rgb, 0.5 * a * glow, blur=h * 0.06)
    cx_ = x
    for i, (ch, dp) in enumerate(cells):
        c.save()
        c.translate(cx_, y)
        cx_ += seg_adv(ch, h)
        if ch == "!":                                  # the narrow placeholder dash
            r = skia.Rect.MakeLTRB(0.05 * h + 0.5 * h * 0.075, 0.5 * h - 0.0625 * h, 0.28 * h + 0.5 * h * 0.075,
                                   0.5 * h + 0.0625 * h)
            c.drawRect(r, gl_p)
            c.drawRect(r, on_p)
            c.restore()
            continue
        if ch == "1":
            c.translate(-0.34 * h, 0)
        lit = SEGS.get(ch, "")
        for s, path in segs.items():
            if s not in lit and ch != "1":
                c.drawPath(path, off_p)
        for s in lit:
            c.drawPath(segs[s], gl_p)
        for s in lit:
            c.drawPath(segs[s], on_p)
        if dp:
            dpr = skia.Rect.MakeXYWH(0.60 * h, 0.87 * h, 0.12 * h, 0.12 * h)
            c.drawPath(skia.Path().addRect(dpr), gl_p)
            c.drawRect(dpr, on_p)
        c.restore()


class Readout(It):
    """A red (green, amber) 7-segment readout behind glass: pre + digits + suf. Before t: ph digits (dashes); from
    t_back: ph again (the loop). The digits land whole with a short flash."""
    z = 40

    def __init__(self, x, y, h, text, t=None, ph=None, pre="", suf="", rgb=LRED, off_rgb=LRED_OFF, align="center",
                 t_back=None, t_in=-5.0, aux=0.56, sfx=True, gap=0.12):
        super().__init__(t_in, None, None, sfx)
        self.x, self.y, self.h, self.text, self.t, self.ph = x, y, h, text, t, ph
        self.pre, self.suf, self.rgb, self.off, self.align, self.t_back = pre, suf, rgb, off_rgb, align, t_back
        self.aux, self.gap = aux, gap

    def width(self):
        s = self.aux * self.h
        g = self.gap * self.h
        w = seg_width(self.text, self.h)
        if self.pre:
            w += mw(self.pre, s, "silkb") + g
        if self.suf:
            w += mw(self.suf, s, "silkb") + g
        return w

    def bounds(self, res):
        w = self.width()
        return skia.Rect.MakeLTRB(self.x - w - 400, self.y - 400, self.x + w + 400, self.y + self.h + 400)

    def cues(self):
        if self.t is not None and self.t > 0:
            return [("click", self.t, 0.2, {})]
        return []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        tl = self.t
        if self.t_back is not None and t >= self.t_back:
            tl = 1e9
        landed = tl is None or t >= tl
        text = self.text if landed else (self.ph or "")
        w = self.width()
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        flash = 1.0
        if landed and tl is not None:
            flash = 1.0 + 0.6 * (1 - ramp(t, tl, 0.25))
        s = self.aux * self.h
        g = self.gap * self.h
        base = self.y + self.h
        aa = a if landed else 0.55 * a
        xx = x0
        if self.pre:
            dtext(c, res, self.pre, xx, base, s, "silkb", paint(self.rgb, 0.5 * aa * flash, blur=s * 0.08))
            dtext(c, res, self.pre, xx, base, s, "silkb", paint(self.rgb, aa))
            xx += mw(self.pre, s, "silkb") + g
        if text:
            if not landed:
                text = seg_ph(self.text)
            draw_seg(c, res, text, xx, self.y, self.h, mix(self.rgb, (255, 255, 255), 0.25 * (flash - 1)), self.off,
                     a if landed else 0.75 * a, glow=flash)
        xx += seg_width(self.text, self.h) + g
        if self.suf:
            dtext(c, res, self.suf, xx, base, s, "silkb", paint(self.rgb, 0.5 * aa * flash, blur=s * 0.08))
            dtext(c, res, self.suf, xx, base, s, "silkb", paint(self.rgb, aa))


# ------------------------------------------------------------------ LEDs, meters, faders, knobs, buttons
def draw_led(c, res, x0, y0, x1, y1, on, off, k, a, r=None):
    """One rectangular LED: off colour, lit to k (0..1) with a soft glow."""
    r = (y1 - y0) * 0.18 if r is None else r
    rr = rrect(x0, y0, x1, y1, r)
    c.drawRRect(rr, paint(off, a))
    if k > 0.01:
        glow_rect(c, res, skia.Rect.MakeLTRB(x0, y0, x1, y1), on, 0.55 * k * a, (y1 - y0) * 0.9)
        c.drawRRect(rr, paint(mix(off, on, min(1.0, k)), a))
        c.drawRRect(rrect(x0 + (x1 - x0) * 0.12, y0 + (y1 - y0) * 0.12, x1 - (x1 - x0) * 0.12, y0 + (y1 - y0) * 0.42,
                          r * 0.6), paint((255, 255, 255), 0.30 * k * a))
    c.drawRRect(rr, paint((0, 0, 0), 0.6 * a, stroke=max(2.0, (y1 - y0) * 0.05)))


class MeterBridge(It):
    """The hook's true-scale row: one LED ladder per year, 2006 ... 2023 with only the red floor LED lit (no full-year
    profit), then 2024 dark with ???? until t_green, when it climbs green and its label is written. A slow scan runs
    along the years (t_scan0 -> t_scan1). From t_back it is dark again (the loop)."""
    z = 30

    def __init__(self, x_first, y_top, pitch, led_w, n_led, led_h, gap, years, last, last_ph, t_scan0, t_scan1,
                 t_green, t_back, label_size=150):
        super().__init__(-5.0, None, None, True)
        self.x0, self.y0, self.pitch, self.lw, self.n, self.lh, self.gap = x_first, y_top, pitch, led_w, n_led, led_h, gap
        self.years, self.last, self.last_ph = years, last, last_ph
        self.ts0, self.ts1, self.tg, self.tb, self.ls = t_scan0, t_scan1, t_green, t_back, label_size

    def col_x(self, i):
        return self.x0 + i * self.pitch

    def bottom(self):
        return self.y0 + self.n * (self.lh + self.gap) - self.gap

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 600, self.y0 - 600, self.col_x(len(self.years)) + 600, self.bottom() + 900)

    def cues(self):
        return [("ticks", self.ts0, 0.10, {}), ("shimmer", self.tg, 0.22, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        n_years = len(self.years)
        green_on = self.tg <= t < (self.tb if self.tb is not None else 1e9)
        g_lvl = ease_out_cubic(ramp(t, self.tg, 0.45)) * self.n if green_on else 0.0
        scan = (n_years + 0.6) * ramp(t, self.ts0, max(0.1, self.ts1 - self.ts0)) if t < (self.tb or 1e9) else 0.0
        for i in range(n_years + 1):
            x = self.col_x(i)
            for k in range(self.n):                    # k = 0 is the bottom LED
                y1 = self.bottom() - k * (self.lh + self.gap)
                y0 = y1 - self.lh
                if i < n_years:
                    off = LRED_OFF if k == 0 else (LAMB_OFF if k >= self.n - 3 else LGRN_OFF)
                    on = LRED
                    kk = 0.0
                    if k == 0:
                        kk = 1.0
                        d = scan - (i + 0.5)
                        if -0.6 < d < 1.2:             # the scan passes: a brief flare
                            kk = 1.0 + 0.6 * math.exp(-(d - 0.1) ** 2 / 0.12)
                    draw_led(c, res, x - self.lw / 2, y0, x + self.lw / 2, y1, on, off, min(1.0, kk), a)
                    if kk > 1.0:
                        glow_rect(c, res, skia.Rect.MakeLTRB(x - self.lw / 2, y0, x + self.lw / 2, y1), LRED,
                                  0.6 * (kk - 1.0) * a, self.lh * 1.6)
                else:
                    off = LGRN_OFF if k < self.n - 3 else (LAMB_OFF if k < self.n - 1 else LRED_OFF)
                    kk = max(0.0, min(1.0, g_lvl - k))
                    draw_led(c, res, x - self.lw / 2, y0, x + self.lw / 2, y1, LGRN, off, kk, a)
            if i == n_years and not green_on:          # the question over the strip still to come
                dtext(c, res, "?", x, self.y0 - 160, 200, "silkb", paint(SMUTE, 0.9 * a), 0.0, "center")
            # the year, printed up the strip
            s = self.ls
            yb = self.bottom() + 70
            lbl = self.years[i] if i < n_years else (self.last if green_on else self.last_ph)
            rgb = SILK if i < n_years else (LGRN if green_on else SMUTE)
            hi = 0.0
            if i < n_years:
                d = scan - (i + 0.5)
                hi = math.exp(-(d - 0.1) ** 2 / 0.25) if -1.5 < d < 2.0 else 0.0
            c.save()
            c.translate(x + s * cap("silkb") / 2, yb + mw("2000", s, "silkb"))
            c.rotate(-90)
            if i == n_years and green_on:
                dtext(c, res, lbl, 0, 0, s, "silkb", paint(rgb, 0.5 * a, blur=s * 0.1))
            dtext(c, res, lbl, 0, 0, s, "silkb", paint(mix(rgb, (255, 255, 255), hi), (0.78 + 0.22 * hi) * a))
            c.restore()


class Ladder(It):
    """A vertical LED ladder (bottom LED = index 0). level(t) -> list of (on_rgb, k) per LED, or a float level with
    colours by position (green, amber, red)."""
    z = 30

    def __init__(self, x, y_bot, w, n, led_h, gap, level, t_in=-5.0, sfx=True, cue_ts=()):
        super().__init__(t_in, None, None, sfx)
        self.x, self.yb, self.w, self.n, self.lh, self.gap, self.level, self.cue_ts = x, y_bot, w, n, led_h, gap, level, cue_ts

    def top(self):
        return self.yb - self.n * (self.lh + self.gap) + self.gap

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w - 300, self.top() - 300, self.x + self.w + 300, self.yb + 300)

    def cues(self):
        return [("tick", tt, 0.16, {}) for tt in self.cue_ts]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        st = self.level(t)
        for k in range(self.n):
            y1 = self.yb - k * (self.lh + self.gap)
            y0 = y1 - self.lh
            if k >= self.n - 1:
                off = LRED_OFF
            elif k >= self.n - 3:
                off = LAMB_OFF
            else:
                off = LGRN_OFF
            if isinstance(st, (int, float)):
                on = LRED if k >= self.n - 1 else (LAMB if k >= self.n - 3 else LGRN)
                kk = max(0.0, min(1.0, st - k))
            else:
                on, kk = st[k]
                if kk > 0 and on == LRED:
                    off = LRED_OFF
            draw_led(c, res, self.x - self.w / 2, y0, self.x + self.w / 2, y1, on, off, kk, a)


class Fader(It):
    """A long-throw fader: the slot, its scale, the cap. moves: [(t, dur, pos)] (pos 0 = bottom, 1 = top); lit:
    [(t, rgb)] lights the cap's stripe from t (rgb None = off)."""
    z = 35

    def __init__(self, x, y0, y1, pos0, moves=(), cap_rgb=CAPC, lit=(), t_in=-5.0, sfx=True, cap_w=300.0,
                 cap_h=430.0, ticks=True):
        super().__init__(t_in, None, None, sfx)
        self.x, self.y0, self.y1, self.pos0, self.moves = x, y0, y1, pos0, list(moves)
        self.cap_rgb, self.lit, self.cw, self.ch, self.ticks = cap_rgb, list(lit), cap_w, cap_h, ticks

    def y_at(self, p):
        return self.y1 - (self.y1 - self.y0) * p

    def pos(self, t):
        cur = self.pos0
        for (t0, d, p1) in self.moves:
            if t <= t0:
                break
            u = ease_in_out(ramp(t, t0, d))
            if u < 1:
                return cur + (p1 - cur) * u
            cur = p1
        return cur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 600, self.y0 - 500, self.x + 600, self.y1 + 500)

    def cues(self):
        return [("slide", t0, 0.18, {}) for (t0, d, p1) in self.moves if t0 > 0]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        x, y0, y1 = self.x, self.y0, self.y1
        if self.ticks:
            for k in range(11):
                ty = self.y_at(k / 10)
                ln = 120 if k in (0, 5, 10) else 70
                tp = paint((168, 176, 188), 0.75 * a, stroke=8 if k in (0, 5, 10) else 5)
                c.drawLine(x - 70 - ln, ty, x - 70, ty, tp)
                c.drawLine(x + 70, ty, x + 70 + ln, ty, tp)
        c.drawRRect(rrect(x - 22, y0 - 40, x + 22, y1 + 40, 22), paint((3, 3, 4), a))
        c.drawRRect(rrect(x - 22, y0 - 40, x + 22, y1 + 40, 22), paint((90, 96, 108), 0.5 * a, stroke=4))
        p = self.pos(t)
        cy = self.y_at(p)
        cw, ch = self.cw, self.ch
        soft_shadow(c, res, skia.Rect.MakeLTRB(x - cw / 2, cy - ch / 2, x + cw / 2, cy + ch / 2), 0.85 * a, grow=0.12,
                    dx=18, dy=40)
        body = rrect(x - cw / 2, cy - ch / 2, x + cw / 2, cy + ch / 2, 34)
        c.drawRRect(body, lin(x, cy - ch / 2, x, cy + ch / 2, [shade(self.cap_rgb, 1.12), self.cap_rgb,
                                                                 shade(self.cap_rgb, 0.70)], [0.0, 0.45, 1.0]))
        for k in range(-3, 4):                          # the grip ridges
            if k == 0:
                continue
            yy = cy + k * ch * 0.105
            c.drawLine(x - cw * 0.40, yy, x + cw * 0.40, yy, paint(shade(self.cap_rgb, 0.62), 0.8 * a, stroke=7))
            c.drawLine(x - cw * 0.40, yy + 7, x + cw * 0.40, yy + 7, paint((255, 255, 255), 0.25 * a, stroke=4))
        lit = None
        for (tl_, rgb) in self.lit:
            if t >= tl_:
                lit = rgb
        stripe = skia.Rect.MakeLTRB(x - cw / 2 + 16, cy - 14, x + cw / 2 - 16, cy + 14)
        if lit:
            glow_rect(c, res, stripe, lit, 0.7 * a, 60)
            c.drawRect(stripe, paint(lit, a))
        else:
            c.drawRect(stripe, paint((250, 250, 246), a))
        c.drawRRect(body, paint((0, 0, 0), 0.45 * a, stroke=6))


class Knob(It):
    """A big rotary SEND knob with an amber LED ring: frac 0..1 over 270 degrees (from lower left, clockwise).
    moves: [(t, dur, frac)]; labels: [(frac, text)] around the ring."""
    z = 35

    def __init__(self, x, y, r, f0=0.0, moves=(), labels=(), t_in=-5.0, n_led=31, label_size=200, sfx=True):
        super().__init__(t_in, None, None, sfx)
        self.x, self.y, self.r, self.f0, self.moves, self.labels, self.n, self.ls = x, y, r, f0, list(moves), labels, \
            n_led, label_size

    def frac(self, t):
        cur = self.f0
        for (t0, d, f1) in self.moves:
            if t <= t0:
                break
            u = ease_in_out(ramp(t, t0, d))
            if u < 1:
                return cur + (f1 - cur) * u
            cur = f1
        return cur

    @staticmethod
    def ang(f):
        return math.radians(-135 + 270 * f)               # from straight up, clockwise

    def bounds(self, res):
        R = self.r * 1.9
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def cues(self):
        return [("ticks", t0, 0.07, {}) for (t0, d, f1) in self.moves if t0 > 0]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        x, y, r = self.x, self.y, self.r
        f = self.frac(t)
        # the LED ring
        rr_ = r * 1.30
        for k in range(self.n):
            fk = k / (self.n - 1)
            th = self.ang(fk)
            lx, ly = x + rr_ * math.sin(th), y - rr_ * math.cos(th)
            kk = max(0.0, min(1.0, (f - fk) * (self.n - 1) + 1.0))
            c.save()
            c.translate(lx, ly)
            c.rotate(math.degrees(th))
            draw_led(c, res, -r * 0.045, -r * 0.085, r * 0.045, r * 0.085, LAMB, LAMB_OFF, kk, a, r=r * 0.03)
            c.restore()
        for (fl, txt) in self.labels:
            th = self.ang(fl)
            R = r * 1.62
            lx, ly = x + R * math.sin(th), y - R * math.cos(th) + self.ls * cap("silkb") / 2
            dtext(c, res, txt, lx, ly, self.ls, "silkb", paint(SILK, 0.92 * a), 0.0, "center")
        # the knob
        round_shadow(c, res, x + r * 0.10, y + r * 0.18, r * 1.35, 0.9 * a)
        c.drawCircle(x, y, r, paint((20, 21, 24), a))
        for k in range(72):                             # knurled skirt
            th = 2 * math.pi * k / 72
            c.drawLine(x + r * 0.86 * math.sin(th), y - r * 0.86 * math.cos(th), x + r * 0.99 * math.sin(th),
                       y - r * 0.99 * math.cos(th), paint((70, 72, 80), 0.8 * a, stroke=r * 0.018))
        c.drawCircle(x, y, r * 0.80, rad(x - r * 0.25, y - r * 0.30, r * 1.1, [(118, 120, 126), (62, 64, 70),
                                                                              (30, 31, 35)], [0.0, 0.6, 1.0]))
        c.drawCircle(x, y, r * 0.80, paint((0, 0, 0), 0.5 * a, stroke=r * 0.02))
        c.drawCircle(x, y, r * 0.30, rad(x - r * 0.08, y - r * 0.10, r * 0.4, [(255, 206, 110), LAMB,
                                                                              shade(LAMB, 0.55)]))
        th = self.ang(f)
        c.drawLine(x + r * 0.36 * math.sin(th), y - r * 0.36 * math.cos(th), x + r * 0.76 * math.sin(th),
                   y - r * 0.76 * math.cos(th), paint((250, 250, 246), a, stroke=r * 0.07))


class Button(It):
    """A square console button with a legend; lit: [(t, rgb or None)]."""
    z = 36

    def __init__(self, x, y, w, h, text, lit=(), size=None, t_in=-5.0, sfx=True):
        super().__init__(t_in, None, None, sfx)
        self.x, self.y, self.w, self.h, self.text, self.lit = x, y, w, h, text, list(lit)
        self.size = size or h * 0.42

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w - 200, self.y - self.h - 200, self.x + self.w + 200,
                                  self.y + self.h + 200)

    def cues(self):
        return [("click", tl_, 0.18, {}) for (tl_, rgb) in self.lit if tl_ > 0]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        lit = None
        for (tl_, rgb) in self.lit:
            if t >= tl_:
                lit = rgb
        x0, y0, x1, y1 = self.x - self.w / 2, self.y - self.h / 2, self.x + self.w / 2, self.y + self.h / 2
        soft_shadow(c, res, skia.Rect.MakeLTRB(x0, y0, x1, y1), 0.7 * a, grow=0.10, dx=8, dy=18)
        if lit:
            glow_rect(c, res, skia.Rect.MakeLTRB(x0, y0, x1, y1), lit, 0.6 * a, self.h * 0.7)
        body = rrect(x0, y0, x1, y1, self.h * 0.14)
        c.drawRRect(body, paint(lit if lit else (68, 72, 80), a))
        c.drawRRect(rrect(x0 + 10, y0 + 10, x1 - 10, y0 + self.h * 0.45, self.h * 0.1),
                    paint((255, 255, 255), (0.30 if lit else 0.10) * a))
        c.drawRRect(body, paint((0, 0, 0), 0.6 * a, stroke=5))
        dtext(c, res, self.text, self.x, self.y + self.size * cap("silkb") / 2, self.size, "silkb",
              paint((30, 22, 10) if lit else (180, 186, 196), a), 0.04, "center")


class LedPanel(It):
    """The true-scale LED panel: 1 cell = EUR 100 million, cols cells a row, filled from the bottom row up and left to
    right within a row. n cells of revenue (the last one partly), the cells from green_from on are profit (green), the
    rest costs (amber). The cells light row by row from t_fill (in fill_dur); the profit cells turn green from t_green.
    Cells past n stay dark (the grid ends on the row where revenue ends)."""
    z = 30

    def __init__(self, x0, y_bot, cols, pitch, n, green_from, t_fill, fill_dur, t_green, green_dur=0.4, t_in=-5.0,
                 sfx=True):
        super().__init__(t_in, None, None, sfx)
        self.x0, self.yb, self.cols, self.p, self.n, self.gf = x0, y_bot, cols, pitch, n, green_from
        self.tf, self.fd, self.tg, self.gd = t_fill, fill_dur, t_green, green_dur
        self.rows = int(math.ceil(n / cols))

    def top(self):
        return self.yb - self.rows * self.p

    def cell_xy(self, i):
        r, k = divmod(i, self.cols)
        return self.x0 + k * self.p, self.yb - (r + 1) * self.p

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.top() - 300, self.x0 + self.cols * self.p + 300, self.yb + 300)

    def cues(self):
        return [("ticks", self.tf, 0.06, {}), ("shimmer", self.tg, 0.2, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        lit_to = self.n * ease_in_out(ramp(t, self.tf, self.fd))
        g_to = self.gf + (self.n - self.gf) * ease_out_cubic(ramp(t, self.tg, self.gd)) if t >= self.tg else self.gf
        s = self.p * 0.80
        o = (self.p - s) / 2
        for i in range(self.rows * self.cols):
            x, y = self.cell_xy(i)
            x0, y0, x1, y1 = x + o, y + o, x + o + s, y + o + s
            c.drawRRect(rrect(x0, y0, x1, y1, s * 0.12), paint((22, 20, 16), a))
            share = max(0.0, min(1.0, self.n - i))                     # revenue in this cell
            lit = max(0.0, min(share, lit_to - i))
            if lit <= 0.005:
                c.drawRRect(rrect(x0, y0, x1, y1, s * 0.12), paint((0, 0, 0), 0.6 * a, stroke=4))
                continue
            # amber part [i, min(i+lit, gf_now)), green part [max(i, g_lo), i+lit) where green covers [gf, g_to)
            lo, hi = i, i + lit
            g_lo, g_hi = max(lo, self.gf), min(hi, g_to)
            parts = []
            if g_hi > g_lo:
                if g_lo > lo:
                    parts.append((lo, g_lo, LAMB, LAMB_OFF))
                parts.append((g_lo, g_hi, LGRN, LGRN_OFF))
                if hi > g_hi:
                    parts.append((g_hi, hi, LAMB, LAMB_OFF))
            else:
                parts.append((lo, hi, LAMB, LAMB_OFF))
            for (p0, p1, on, off) in parts:
                fx0 = x0 + s * (p0 - i)
                fx1 = x0 + s * (p1 - i)
                c.save()
                c.clipRect(skia.Rect.MakeLTRB(fx0, y0 - s, fx1, y1 + s))
                k = 0.78 if on == LAMB else 1.0
                if on == LGRN:
                    glow_rect(c, res, skia.Rect.MakeLTRB(x0, y0, x1, y1), on, 0.45 * a, s * 0.55)
                c.drawRRect(rrect(x0, y0, x1, y1, s * 0.12), paint(mix(off, on, k), a))
                c.drawRRect(rrect(x0 + s * 0.12, y0 + s * 0.12, x1 - s * 0.12, y0 + s * 0.40, s * 0.06),
                            paint((255, 255, 255), 0.22 * a))
                c.restore()
            c.drawRRect(rrect(x0, y0, x1, y1, s * 0.12), paint((0, 0, 0), 0.6 * a, stroke=4))


class Mark(It):
    """A marker mark drawn on in dur: 'underline', 'bracket' (ticks h), 'arrow', 'ellipse'."""
    z = 75

    def __init__(self, kind, x, y, w, h, t_in, dur=0.4, width=22.0, rgb=PEN, seed=1, sfx=True, t_out=None):
        super().__init__(t_in, t_out, None, sfx)
        self.kind, self.x, self.y, self.w, self.h, self.dur, self.width, self.rgb = kind, x, y, w, h, dur, width, rgb
        rng = np.random.default_rng(seed)
        n = 48
        if kind == "ellipse":
            a0 = rng.uniform(-2.4, -2.0)
            ts = np.linspace(0, 1, n)
            ang = a0 + ts * (2 * math.pi + 0.55)
            rr_ = 1 + 0.04 * np.sin(ts * 9 + rng.uniform(0, 6)) + 0.05 * ts
            self.pts = [(x + w / 2 * rr_[k] * math.cos(ang[k]), y + h / 2 * rr_[k] * math.sin(ang[k])) for k in range(n)]
        elif kind == "bracket":
            corners = [(x - w / 2, y - h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y - h)]
            self.pts = []
            for j in range(3):
                (ax, ay), (bx, by) = corners[j], corners[j + 1]
                m = 16 if j == 1 else 6
                for q in range(m):
                    f_ = q / m
                    self.pts.append((ax + (bx - ax) * f_ + 3 * math.sin(q * 1.7 + j), ay + (by - ay) * f_
                                     + 3 * math.sin(q * 2.3 + j)))
            self.pts.append(corners[-1])
        else:
            ts = np.linspace(0, 1, n)
            self.pts = [(x - w / 2 + w * f_, y + 8 * math.sin(f_ * 6.3 + 0.4)) for f_ in ts]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - abs(self.w) - 300, self.y - abs(self.h) - 300, self.x + abs(self.w) + 300,
                                  self.y + abs(self.h) + 300)

    def cues(self):
        return [("marker", self.t_in, 0.2, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or a <= 0.01:
            return
        pts = self.pts
        n = len(pts) - 1
        m = u * n
        path = skia.Path()
        path.moveTo(*pts[0])
        for k in range(1, int(m) + 1):
            path.lineTo(*pts[k])
        if int(m) < n:
            f_ = m - int(m)
            p0, p1 = pts[int(m)], pts[int(m) + 1]
            path.lineTo(p0[0] + (p1[0] - p0[0]) * f_, p0[1] + (p1[1] - p0[1]) * f_)
        p = paint(self.rgb, 0.92 * a, stroke=self.width)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(path, p)


class Bracket(It):
    """A thin printed silk bracket over a span (the hook's legend)."""
    z = 32

    def __init__(self, x0, x1, y, h, t_in=-5.0, rgb=SILK, width=10.0):
        super().__init__(t_in, None, None, False)
        self.x0, self.x1, self.y, self.h, self.rgb, self.wd = x0, x1, y, h, rgb, width

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 300, self.x1 + 200, self.y + 300)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        p = paint(self.rgb, 0.8 * a, stroke=self.wd)
        path = skia.Path()
        path.moveTo(self.x0, self.y + self.h)
        path.lineTo(self.x0, self.y)
        path.lineTo(self.x1, self.y)
        path.lineTo(self.x1, self.y + self.h)
        c.drawPath(path, p)


# ------------------------------------------------------------------ the frame's own bands
class Band(Item):
    """Bottom: from y down, the plain desk under the room light (opaque: nothing behind the captions), shaded darker.
    Top: a faint shade (the player's icons)."""
    z = 95

    def __init__(self, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.soft = y, top, soft

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        m = c.getTotalMatrix()
        c.save()
        c.resetMatrix()
        if self.top:
            y0, y1 = Hh * (self.y + self.soft / 2), Hh * (self.y - self.soft / 2)
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
        else:
            y0, y1 = Hh * (self.y - self.soft / 2), Hh * (self.y + self.soft / 2)
            r = skia.Rect.MakeLTRB(0, y0, W, Hh)
        c.saveLayer(r, None)
        if not self.top:
            c.drawRect(r, paint(BG, 1.0))
            c.save()
            c.clipRect(r)
            c.setMatrix(m)
            ground(c, res, res.view)
            c.restore()
            mp = paint(LAMP_BASE, 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(r, mp)
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 60), (0, 0, 0, 110), (0, 0, 0, 150)], [0.0, 0.4, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(0, 0, 0, 90), (0, 0, 0, 25)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, in light type on the desk."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0150, gap=0.022):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save()
        c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.76 * W, "silk", 0.03) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "silk", paint((0, 0, 0), 0.6, blur=fs * 0.2), 0.03, "center")
            dtext(c, res, s, x, y, fs, "silk", paint((222, 226, 232), 0.95), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(0.99, 1.0, 1.03), grain=0.015, glow=0.16, vignette=0.30,
                curve=0.12, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("charcoal")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.30, zmax=1.6, radius=None, anchor="center"):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        if anchor == "top":                                  # the box's top on the top margin
            y1 = y0 + (BOT_F - TOP_F) * FH / z
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.85 * FH / z, strength)
        return z

    def sh(b, dx=0.0, dy=0.0):
        return (b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)

    def mid(b):
        return ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)

    # ------------------------------------------------------------ word times
    t1_found, t1_profit = W(1, "founded"), W(1, "profit")
    t2_most, t2_music = W(2, "most"), W(2, "music")
    t3_eleven = W(3, "eleven")
    t4_listen, t4_bills, t4_profit = W(4, "listeners"), W(4, "bills"), W(4, "profit")
    t5_raised, t5_prices, t5_fifth = W(5, "raised"), W(5, "prices"), W(5, "fifth")
    t6_finally, t6_one = W(6, "finally"), W(6, "one")
    t7_fifteen = W(7, "fifteen")
    t8_seven = W(8, "seven")
    t9_doubled = W(9, "doubled")
    t10_revenue, t10_ten = W(10, "revenue"), W(10, "ten")
    t11_cost, t11_sale = W(11, "cost"), W(11, "sale")
    t12_price, t12_cost, t12_growth = W(12, "price"), W(12, "cost"), W(12, "growth")

    board = Desk()
    film.items[film.items.index(film.board)] = board
    film.board = board
    owners = {}

    def own_since(key, mark):
        done = {id(i) for v in owners.values() for i in v}
        for it in film.items[mark:]:
            if isinstance(it, It) and id(it) not in done:
                owners.setdefault(key, []).append(it)

    t_reset = L(11) + 0.6                       # the camera is on G: column 1 quietly returns to frame 0
    pools = []

    # ============================================================ A HOOK (frame 0; line 1; the loop)
    mark = len(film.items)
    A_TOP = -6300.0
    RD_H = 1350.0
    add(Module(X1 - HW, A_TOP, X1 + HW, A_TOP + 2050, kind="glass", r=30))
    add(Type(X1 - HW + 170, A_TOP + 300, [dict(text=F.A_HEAD, dy=0, size=230, kind="smute", font="silkb",
                                               track=0.04)]))
    add(Readout(X1, A_TOP + 520, RD_H, F.A_NUM, suf=F.A_UNIT, aux=0.40, gap=0.16))
    q_size = 470.0
    add(Tape(X1, A_TOP + 2500, F.A_Q1 + "?", q_size, rot=-1.3, seed=3))
    MB_TOP = A_TOP + 2900
    add(Module(X1 - HW, MB_TOP, X1 + HW, MB_TOP + 1800, r=30))
    pitch = 172.0
    n_years = len(F.A_YEARS)
    x_first = X1 - pitch * (n_years + 1) / 2 + pitch / 2
    led_top = MB_TOP + 430
    mb = add(MeterBridge(x_first, led_top, pitch, 112.0, 10, 62.0, 22.0, F.A_YEARS, F.A_LAST, F.A_LAST_PH,
                         t1_found - 0.1, t1_profit - 0.15, t1_profit, t_reset, label_size=150))
    lx0, lx1 = mb.col_x(0) - 56, mb.col_x(n_years - 1) + 56
    add(Bracket(lx0, lx1, MB_TOP + 330, 60))
    add(Type((lx0 + lx1) / 2, MB_TOP + 270, [dict(text=F.A_LEGEND, dy=0, size=200, align="center", track=0.06)]))
    y_first = MB_TOP + 1800 + 330
    add(Type(X1, y_first, [
        dict(text=f"{F.A_LAST}: {F.A_FIRST}", dy=0, size=240, kind="green", align="center", t=t1_profit + 0.15,
             write=True, wdur=0.4, t_back=t_reset),
        dict(text=F.A_SRC, dy=250, size=160, kind="smute", align="center", track=0.04),
    ]))
    bA = (X1 - HW, A_TOP, X1 + HW, y_first + 300)
    pools.append((X1, A_TOP + 2600, 2400, 3300))
    own_since("A", mark)

    # ============================================================ B SHARE: the SEND knob, the $11B readout
    mark = len(film.items)
    B_TOP = bA[3] + 650
    add(Module(X1 - HW, B_TOP, X1 + HW, B_TOP + 3450, r=30))
    add(Type(X1, B_TOP + 330, [dict(text=F.B_HEAD, dy=0, size=250, align="center", track=0.05, max_w=3000)]))
    KY = B_TOP + 1700
    KR = 600.0
    fr = float(F.SHARE_RIGHTS)
    add(Knob(X1, KY, KR, 0.0, [(t2_most - 0.2, 0.7, fr)],
             labels=[(0.0, F.B_SCALE[0]), (1 / 3, F.B_SCALE[1]), (2 / 3, F.B_SCALE[2]), (1.0, F.B_SCALE[3])],
             label_size=200))
    add(Type(X1, B_TOP + 3020, [
        dict(text=F.B_SHARE, dy=0, size=330, kind="amber", align="center", t=t2_most + 0.25, ph=True),
        dict(text=F.B_SHARE_SRC, dy=230, size=160, kind="smute", align="center", track=0.04, max_w=2800),
    ]))
    own_since("B1", mark)
    mark_b2 = len(film.items)
    RB_TOP = B_TOP + 3700
    add(Module(X1 - 1450, RB_TOP, X1 + 1450, RB_TOP + 1250, kind="glass", r=26))
    rB = Readout(X1, RB_TOP + 210, 830.0, "11", t=t3_eleven, ph="--", pre="$", suf="B+", aux=0.62)
    add(rB)
    add(Type(X1, RB_TOP + 1250 + 330, [
        dict(text=F.B_PAID_TXT, dy=0, size=250, align="center", track=0.05),
        dict(text=F.B_PAID_SRC, dy=230, size=160, kind="smute", align="center", track=0.04, max_w=3200),
    ]))
    bB1 = (X1 - HW, B_TOP, X1 + HW, B_TOP + 3450)
    bB2 = (X1 - HW, B_TOP, X1 + HW, RB_TOP + 1250 + 640)
    pools.append((X1, B_TOP + 2600, 2400, 3200))
    own_since("B2", mark_b2)

    # ============================================================ C BILLS: linked faders, the PROFIT meter
    mark = len(film.items)
    C_TOP = bB2[3] + 650
    add(Module(X1 - HW, C_TOP, X1 + HW, C_TOP + 4300, r=30))
    cx1, cx2, cx3 = X1 - 1100, X1 - 50, X1 + 1080
    for xx, nm, rt, sd in ((cx1, F.C_USERS, -1.0, 11), (cx2, F.C_BILLS, 0.8, 12), (cx3, F.C_PROFIT, -0.6, 13)):
        tp_ = add(Tape(xx, C_TOP + 330, nm, 150, rot=rt, seed=sd))
        assert tp_.w < 1000, (nm, tp_.w)
    fy0, fy1 = C_TOP + 1000, C_TOP + 3400
    pU0 = 0.86 * F.MAU_2020_M / F.MAU_2023_M
    pU1 = 0.86
    fU = add(Fader(cx1, fy0, fy1, pU0, [(t4_listen - 0.15, 0.85, pU1)]))
    add(Fader(cx2, fy0, fy1, pU0 - 0.04, [(t4_listen + 0.02, 0.9, pU1 - 0.04)], sfx=False))
    add(Button((cx1 + cx2) / 2, C_TOP + 720, 420, 190, F.C_LINK, lit=[(-5.0, LAMB)], size=115))
    add(Type(cx1 - 230, fU.y_at(pU1) + 70, [dict(text=F.C_USERS_B, dy=0, size=210, align="right", t=t4_listen + 0.75)]))
    add(Type(cx1 - 230, fU.y_at(pU0) + 70, [dict(text=F.C_USERS_A, dy=0, size=210, align="right")]))
    add(Type(cx1, fy1 + 330, [dict(text="MONTHLY USERS", dy=0, size=150, kind="smute", align="center"),
                              dict(text="2020 TO 2023", dy=180, size=150, kind="smute", align="center")]))
    lad_bot = C_TOP + 3000
    add(Ladder(cx3, lad_bot, 300, 12, 120.0, 34.0,
               lambda t: [(LRED, 1.0 if (k == 0 and (t < t4_profit or int((t - t4_profit) * 6) % 2 == 0
                                                       or t > t4_profit + 0.9)) else 0.0) for k in range(12)],
               ))
    RC_TOP = C_TOP + 3150
    add(Module(cx3 - 520, RC_TOP, cx3 + 520, RC_TOP + 520, kind="glass", r=20, screws=False))
    add(Readout(cx3, RC_TOP + 110, 300.0, str(-F.NET_2023_M), t=t4_profit, ph="---", pre="\u2212\u20ac", suf="M",
                aux=0.62))
    add(Type(cx3, RC_TOP + 520 + 250, [dict(text=F.C_LOSS_SUB, dy=0, size=170, align="center", kind="red",
                                            t=t4_profit + 0.1)]))
    add(Type(X1, C_TOP + 4300 - 150, [dict(text=F.C_NOTE, dy=0, size=140, kind="smute", align="center", track=0.04)]))
    bC = (X1 - HW, C_TOP, X1 + HW, C_TOP + 4300)
    pools.append((X1, C_TOP + 2200, 2400, 3000))
    own_since("C", mark)

    # ============================================================ D LEVERS: PRICE up, STAFF down
    mark = len(film.items)
    D_TOP = C_TOP
    add(Module(X2 - HW, D_TOP, X2 + HW, D_TOP + 4300, r=30))
    dx1, dx2 = X2 - 820, X2 + 820
    add(Tape(dx1, D_TOP + 330, F.D_PRICE, 250, rot=-1.2, seed=21))
    add(Tape(dx2, D_TOP + 330, F.D_STAFF, 250, rot=0.9, seed=22))
    gy0, gy1 = D_TOP + 850, D_TOP + 3250
    top_p = 0.86
    pP = [top_p * float(p / F.PRICE_US[2]) for p in F.PRICE_US]
    pS0, pS1 = top_p, top_p * F.STAFF_END24 / F.STAFF_END23
    fP = add(Fader(dx1, gy0, gy1, pP[0], [(t5_raised - 0.1, 0.35, pP[1]), (t5_prices - 0.05, 0.4, pP[2])],
                   lit=[(t5_prices + 0.3, LGRN)]))
    fS = add(Fader(dx2, gy0, gy1, pS0, [(t5_fifth - 0.2, 0.6, pS1)], lit=[(t5_fifth + 0.35, LRED)]))
    add(Type(dx1 - 230, fP.y_at(pP[2]) + 70, [dict(text=F.D_PRICE_B, dy=0, size=210, align="right", kind="green",
                                                   t=t5_prices + 0.3, ph=True)]))
    add(Type(dx1 - 230, fP.y_at(pP[0]) + 70, [dict(text=F.D_PRICE_A, dy=0, size=210, align="right")]))
    add(Type(dx1 + 230, fP.y_at(pP[2]) + 50, [dict(text=F.PRICE_MONTHS[1], dy=0, size=130, kind="smute")]))
    add(Type(dx1 + 230, fP.y_at(pP[1]) + 50, [dict(text=F.PRICE_MONTHS[0], dy=0, size=130, kind="smute")]))
    add(Type(dx2 + 230, fS.y_at(pS0) + 70, [dict(text=F.D_STAFF_A, dy=0, size=210)]))
    add(Type(dx2 + 230, fS.y_at(pS1) + 70, [dict(text=F.D_STAFF_B, dy=0, size=210, kind="red", t=t5_fifth + 0.35,
                                                 ph=True)]))
    add(Type(dx1, gy1 + 380, [dict(text=F.D_PRICE_UP, dy=0, size=300, kind="green", align="center",
                                   t=t5_prices + 0.35, ph=True)]))
    add(Type(dx2, gy1 + 380, [dict(text=F.D_STAFF_CUT, dy=0, size=300, kind="red", align="center",
                                   t=t5_fifth + 0.4, ph=True)]))
    add(Type(dx1, gy1 + 600, [dict(text="US PREMIUM / MONTH", dy=0, size=140, kind="smute", align="center")]))
    add(Type(dx2, gy1 + 600, [dict(text="FULL-TIME, END 2023 TO 2024", dy=0, size=140, kind="smute",
                                   align="center")]))
    add(Type(X2, D_TOP + 4300 - 140, [dict(text=F.D_SRC, dy=0, size=140, kind="smute", align="center", track=0.04)]))
    bD = (X2 - HW, D_TOP, X2 + HW, D_TOP + 4300)
    pools.append((X2, D_TOP + 2200, 2400, 3000))
    own_since("D", mark)

    # ============================================================ EF PANELS: FY2024 and FY2025 at true scale
    mark = len(film.items)
    P_ = 150.0
    PAD = 110.0
    PW = F.COLS * P_ + 2 * PAD
    ex, fx = X2 - 940, X2 + 940
    EF_BASE = C_TOP - 2700                     # the cells' bottom row, both panels
    rows_e = int(math.ceil(F.CELLS_REV24 / F.COLS))
    rows_f = int(math.ceil(F.CELLS_REV25 / F.COLS))
    te_fill = L(6) - 0.1
    pE = LedPanel(ex - F.COLS * P_ / 2, EF_BASE, F.COLS, P_, float(F.CELLS_REV24),
                  float(F.CELLS_REV24 - F.CELLS_NET24), te_fill, 1.0, t6_one - 0.05, 0.45)
    pF = LedPanel(fx - F.COLS * P_ / 2, EF_BASE, F.COLS, P_, float(F.CELLS_REV25),
                  float(F.CELLS_REV25 - F.CELLS_NET25), L(9) - 0.15, 0.9, t9_doubled - 0.1, 0.5)
    mE = (ex - PW / 2, pE.top() - PAD, ex + PW / 2, EF_BASE + PAD)
    mF = (fx - PW / 2, pF.top() - PAD, fx + PW / 2, EF_BASE + PAD)
    add(Module(*mE, kind="glass", r=24))
    add(Module(*mF, kind="glass", r=24))
    add(pE)
    add(pF)
    assert rows_e == pE.rows == 16 and rows_f == pF.rows == 18

    def window(x, y, rd, padx=130, pady=95):
        w = rd.width()
        add(Module(x - w / 2 - padx, y - pady, x + w / 2 + padx, y + rd.h + pady, kind="glass", r=18, screws=False))

    def stack(x, top, year, net, net_t, sub, sub_t, cents, cents_t, seed):
        add(Tape(x, top - 1330, year, 250, rot=(-1.0 if seed % 2 else 0.9), seed=seed))
        rd = Readout(x, top - 1010, 440.0, net[1:-1], t=net_t, ph="-." + "-" * (len(net) - 4), pre=net[0],
                     suf=net[-1], rgb=LGRN, off_rgb=LGRN_OFF, aux=0.62)
        window(x, top - 1010, rd)
        add(rd)
        add(Type(x, top - 290, [dict(text=sub, dy=0, size=190, align="center", kind="green", t=sub_t, ph=True,
                                     max_w=PW + 200)]))
        add(Type(x, top - 70, [dict(text=cents, dy=0, size=170, align="center", kind="silk", t=cents_t, ph=True,
                                    max_w=PW + 200)]))
    rv_y = EF_BASE + PAD + 200
    stack(ex, mE[1], F.E_YEAR, F.E_NET, t6_one, F.E_NET_TXT, t6_one + 0.25, f"{F.E_CENTS} {F.E_CENTS_TXT}",
          t8_seven, 31)
    rE = Readout(ex, rv_y, 330.0, F.E_REV[1:-1], t=t7_fifteen, ph="--.-", pre=F.E_REV[0], suf=F.E_REV[-1], rgb=LAMB,
                 off_rgb=LAMB_OFF, aux=0.62)
    window(ex, rv_y, rE, pady=80)
    add(rE)
    add(Type(ex, rv_y + 330 + 300, [dict(text=F.E_REV_TXT, dy=0, size=180, align="center", kind="amber",
                                         t=t7_fifteen + 0.1, ph=True)]))
    add(Type(ex, rv_y + 330 + 540, [dict(text=F.E_KEY, dy=0, size=170, align="center", track=0.04)]))
    add(Type(ex, rv_y + 330 + 750, [dict(text=F.E_SRC, dy=0, size=130, kind="smute", align="center", track=0.04,
                                         max_w=PW - 60)]))
    own_since("E", mark)
    mark = len(film.items)
    stack(fx, mF[1], F.F_YEAR, F.F_NET, t9_doubled, f"{F.F_NET_TXT} \u00b7 {F.F_X}", t9_doubled + 0.2, F.F_CENTS,
          t10_ten + 0.5, 32)
    rF = Readout(fx, rv_y, 330.0, F.F_REV[1:-1], t=t10_revenue + 0.1, ph="--.-", pre=F.F_REV[0], suf=F.F_REV[-1],
                 rgb=LAMB, off_rgb=LAMB_OFF, aux=0.62)
    window(fx, rv_y, rF, pady=80)
    add(rF)
    add(Type(fx, rv_y + 330 + 300, [dict(text=f"{F.F_REV_TXT} {F.F_REV_UP}", dy=0, size=180, align="center",
                                         kind="amber", t=t10_ten, ph=True)]))
    add(Type(fx, rv_y + 330 + 540, [dict(text=F.F_KEY, dy=0, size=170, align="center", track=0.04, kind="green",
                                         max_w=PW)]))
    add(Type(fx, rv_y + 330 + 750, [dict(text=F.F_SRC, dy=0, size=130, kind="smute", align="center", track=0.04,
                                         max_w=PW - 60)]))
    own_since("F", mark)
    bE6 = (mE[0] - 30, mE[1] - 1560, mE[2] + 30, mE[3] + 20)
    bE7 = (mE[0] - 30, mE[1] - 1560, mE[2] + 30, rv_y + 330 + 820)
    bE8 = (mE[0] - 30, mE[1] - 1560, mE[2] + 30, mE[1] + 1000)
    bEF = (mE[0] - 60, mF[1] - 1560, mF[2] + 60, rv_y + 330 + 820)
    pools.append((X2, (mF[1] + EF_BASE) / 2, 2500, 3400))

    # ============================================================ G LESSON: the master section
    mark = len(film.items)
    G_BOT = bEF[1] - 700
    G_MOD_TOP = G_BOT - 4400
    G_TOP = G_MOD_TOP - 1250
    add(Tape(X2, G_TOP + 200, F.G_T1, 400, rot=-1.1, seed=41))
    add(Tape(X2, G_TOP + 830, F.G_T2, 400, rot=0.8, seed=42))
    add(Module(X2 - HW, G_MOD_TOP, X2 + HW, G_BOT, r=30))
    gxs = [X2 - 1275, X2 - 425, X2 + 425, X2 + 1275]
    names = [F.G_LEVERS[0], F.G_LEVERS[2], F.G_LEVERS[1], F.C_PROFIT]          # GROWTH, COST, PRICE, PROFIT
    for i, (gx, nm) in enumerate(zip(gxs, names)):                      # printed channel legends
        assert mw(nm, 240, "silkb", 0.02) < 800, nm
        add(Type(gx, G_MOD_TOP + 620, [dict(text=nm, dy=0, size=240, align="center", track=0.02,
                                            kind=("green" if nm == F.C_PROFIT else "silk"))]))
    hy0, hy1 = G_MOD_TOP + 1250, G_BOT - 520
    add(Fader(gxs[0], hy0, hy1, 0.30, [(t11_cost - 0.1, 0.9, 0.82)]))
    add(Fader(gxs[1], hy0, hy1, 0.28, [(t11_cost + 0.02, 0.95, 0.80), (t12_cost - 0.1, 0.5, 0.42)],
              lit=[(t12_cost + 0.25, LGRN)], sfx=True))
    add(Fader(gxs[2], hy0, hy1, 0.40, [(t12_price - 0.1, 0.45, 0.80)], lit=[(t12_price + 0.3, LGRN)]))
    add(Button((gxs[0] + gxs[1]) / 2, G_MOD_TOP + 900, 420, 190, F.C_LINK,
               lit=[(-5.0, LAMB), (t12_cost - 0.15, None)], size=115))

    def master(t):
        if t < t12_price:
            lv = 2.0
        else:
            lv = 2.0 + 8.0 * ease_out_cubic(ramp(t, t12_price, max(0.3, t12_cost + 0.5 - t12_price)))
        out = []
        for k in range(12):
            kk = max(0.0, min(1.0, lv - k))
            out.append((LGRN if lv > 3 else LAMB, kk))
        return out
    add(Ladder(gxs[3], hy1, 300, 12, (hy1 - hy0 - 11 * 34) / 12, 34.0, master, cue_ts=(t12_price,)))
    add(Type(gxs[0], G_MOD_TOP + 320, [dict(text=F.G_NOT, dy=0, size=270, font="mark", kind="pen", align="center",
                                            t=t12_growth - 0.05, write=True, wdur=0.4)], rot=-4.0))
    add(Type(X2, G_BOT - 170, [dict(text=F.G_NOTE, dy=0, size=150, kind="smute", align="center", track=0.04)]))
    bG = (X2 - HW, G_TOP - 60, X2 + HW, G_BOT)
    pools.append((X2, G_TOP + 2400, 2400, 3400))
    own_since("G", mark)

    add(Lamps(pools))

    # ============================================================ camera
    bA0 = bA
    lightA = mid(bA)
    frame(0.0, *bA0, rot=-0.10, light=lightA)
    frame(t1_profit - 0.3, *sh(bA0, 0.0, 25.0), rot=-0.06, k=1.012, light=lightA)
    frame(E(1) + 0.25, *sh(bA0, 0.0, 60.0), rot=-0.02, k=1.03, light=(X1, MB_TOP + 900))
    frame(L(2) + 0.4, *bB1, rot=0.06, light=mid(bB1))
    frame(E(2) + 0.1, *sh(bB1, 0.0, 25.0), rot=0.04, k=1.012, light=mid(bB1))
    frame(L(3) + 0.3, *bB2, rot=-0.05, light=mid(bB2))
    frame(E(3) + 0.1, *sh(bB2, 0.0, 20.0), rot=-0.03, k=1.012, light=mid(bB2))
    frame(L(4) + 0.35, *bC, rot=0.05, light=mid(bC))
    frame(E(4) + 0.15, *sh(bC, 0.0, 20.0), rot=0.03, k=1.012, light=mid(bC))
    frame(L(5) + 0.45, *bD, rot=-0.05, light=mid(bD))
    frame(E(5) + 0.1, *sh(bD, 0.0, 20.0), rot=-0.03, k=1.012, light=mid(bD))
    frame(L(6) + 0.45, *bE6, rot=0.05, light=mid(bE6))
    frame(E(6) + 0.05, *sh(bE6, 0.0, 20.0), rot=0.03, k=1.01, light=mid(bE6))
    frame(L(7) + 0.3, *bE7, rot=0.02, light=mid(bE7))
    frame(E(7) + 0.1, *sh(bE7, 0.0, 15.0), rot=0.01, k=1.01, light=mid(bE7))
    frame(L(8) + 0.3, *bE8, rot=-0.04, zmax=1.15, light=mid(bE8))
    frame(E(8) + 0.2, *sh(bE8, 0.0, 15.0), rot=-0.02, zmax=1.15, k=1.01, light=mid(bE8))
    frame(L(9) + 0.45, *bEF, rot=0.03, light=mid(bEF), strength=0.24)
    frame(E(9) + 0.05, *sh(bEF, 0.0, 10.0), rot=0.02, k=1.008, light=mid(bEF), strength=0.24)
    frame(E(10) + 0.35, *sh(bEF, 0.0, 30.0), rot=0.0, k=1.03, light=mid(bEF), strength=0.24)
    frame(L(11) + 0.5, *bG, rot=-0.04, light=mid(bG))
    frame(E(11) + 0.05, *sh(bG, 0.0, 15.0), rot=-0.03, k=1.008, light=mid(bG))
    t_go = max(t12_growth + 0.45, E(12) + 0.05)
    frame(t_go, *sh(bG, 0.0, 30.0), rot=0.02, k=1.0, light=(X2, (G_MOD_TOP + G_BOT) / 2))
    t_A = E(13) + 0.25
    frame(t_A, *bA0, rot=-0.10, light=lightA)
    # away windows: a cluster is hidden until the camera comes, and fades once it has gone
    leave = dict(A=[(L(2) - 0.05, L(12) + 0.4)],
                 B1=[(-10.0, L(2) - 0.25), (L(4) + 0.15, None)],
                 B2=[(-10.0, E(2) + 0.12), (L(4) + 0.15, None)],
                 C=[(-10.0, L(4) - 0.3), (L(5) + 0.2, None)],
                 D=[(-10.0, L(5) - 0.25), (L(6) + 0.25, None)],
                 E=[(-10.0, L(6) - 0.3), (L(11) + 0.3, None)],
                 F=[(-10.0, L(9) - 0.2), (L(11) + 0.3, None)],
                 G=[(-10.0, L(11) - 0.2), (t_A - 0.6, None)])
    for key, items in owners.items():
        for it in items:
            it.away = leave[key]
    # the panels' glass and cells (no words) belong to E: F's empty glass beside E is fine; its words wait for line 9

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [m / 30 for m in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert E(13) - 0.4 < t_A < hold[0] - 0.1, ("no room for the loop", E(13), t_A, hold[0])
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3],
                              k0[4] + w0[2] - w1[2]))
    f0 = [x for x in film.focus_keys if x[0] == 0.0][0]
    film.focus(dur - 0.5, *f0[1:])
    film.focus(dur, *f0[1:])
    film._cam = None
    for th_ in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th_)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th_, c0_, c1_)

    add(Band(0.652, False))
    add(Band(0.058, True, soft=0.016))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound
    film.cue("impact", t1_profit + 0.05, 0.06)
    film.cue("impact", t9_doubled - 0.02, 0.05)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.34, 0.5 * x["gain"]), 2)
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
    cues = film.all_cues()
    film.auto_cues = False
    film.sfx = []
    for x in cues:
        g = x["gain"]
        if x["type"] not in ("whoosh", "boom", "riser", "stamp") and \
                any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.05)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._sound = dict(sections=(L(2), L(5), L(6), L(11)), t_A=t_A, reset=t_reset,
                       subs=(t1_profit + 0.05, t9_doubled - 0.02),
                       slides=[t4_listen, t5_raised, t5_prices, t5_fifth, t11_cost, t12_price, t12_cost],
                       hits=[t1_profit, t3_eleven, t4_profit, t6_one, t7_fifteen, t9_doubled, t10_ten],
                       knob=t2_most, panels=(te_fill, L(9) - 0.15))
    film._hits = dict(t0=0.0, l1=E(1) - 0.05, l2=E(2) - 0.05, l3=E(3) - 0.05, l4=E(4) - 0.05, l5=E(5) - 0.05,
                      l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.05, l9=E(9) - 0.05, l10=E(10) - 0.05,
                      l11=E(11) - 0.05, l12=t_go, glide=(t_go + t_A) / 2, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
