"""180: LIJJAT PAPAD STARTED WITH Rs 80. SEVEN WOMEN BUILT IT.  Vertical Short (1080x1920) on this film's own world,
THE DRYING COTS: an old Mumbai red-oxide cement floor seen from straight above in late warm sun (slanted pools of
light, the rest in warm shade); charpais (string cots: sheesham rails, jute-rope weave) with white muslin sheets on
which sun-dried papads lie in rows; a wooden rolling board and pin dusted with flour; papad packets of thin paper
tied with cotton string. Every word is POURED in white rice flour on the red floor (grain, powder halo, a puff when
a figure lands), the accent in turmeric; labels on the muslin are laundry-mark indigo ink. No photo, no logo. Type:
Baloo 2 (ExtraBold figures, Bold / SemiBold labels; Ek Type), Kalam Bold (ink on cloth). Every figure comes from
facts.py and lands whole on its spoken word (before it: a dashed flour blank; never a rolling number).

  TRUE SCALE  1 papad = 1 woman member: line 9 starts close on SEVEN papads (the founders of 1959) and rises over
              fifteen charpais of 75 x 40 papads = 45,000 (AFP, 2021), the field spreading out from the seven.
  Layout (x right, y down, world px; columns X0 < X1 < X2):
      A   HOOK      Rs 80 ringed by seven papads; BORROWED BY 7 WOMEN; HOW DID IT GROW TO Rs 1,600 CRORE A YEAR?
                    (X1, top)                                                                               1, 12
      B   TERRACE   15 MARCH 1959; a rolling board and pin; THE TERRACE OF THEIR BUILDING / GIRGAUM   (X1)    2
      C   BATCH     four papad packets; 4 PACKETS; JUST OVER Rs 6,000, first year 1959               (X1, low)  3, 4
      D   RULES     NO DONATIONS; EVERY MEMBER A CO-OWNER; a papad rolled out; the president's words  (X2, low)  5, 6
      E   QUALITY   a lot of papads on muslin: SALT OFF? -> a cross -> it crumbles: DESTROYED        (X2)       7
      G   PAYOFF    YEARLY SALES Rs 1,600 CRORE+, REPORTED FOR 2019; FROM Rs 80 IN 1959              (X2, top)  8
      F   FIELD     45,000 papads on 15 charpais (true scale), centred below G, over the hidden D/E   (X2)       9
      H   HONOUR    2021, JASWANTIBEN JAMNADAS POPAT, PADMA SHRI                                      (X0, low)  10
      I   LESSON    TINY CAPITAL / CAN SCALE / + STRICT QUALITY / + SHARED OWNERSHIP                  (X0, top)  11
Camera: A (frame 0) -> B -> C -> right to D -> up E -> up G -> a push down into the seven papads -> the long rise over
the field -> a dive left into H -> up I -> a glide right into A; the last 0.5 s holds it frame by frame (handheld
wobble cancelled), so the last frame is the first.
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
from engine import SAMPLING, Film, Item, ease_in_out, ease_out_cubic, paint, partial_path, ramp  # noqa: E402

# ------------------------------------------------------------------ the look
BG = (52, 17, 13)                  # under everything
FLW = (250, 246, 236)              # white rice flour
FLM = (232, 200, 186)              # thin flour (quiet lines)
TURM = (252, 186, 38)              # the accent: turmeric
INDIGO = (36, 48, 116)             # laundry-mark ink on the muslin
CREAM = (210, 160, 86)             # a papad, far away (a touch deeper, so the rows read)
SHADOW = (24, 7, 5)
DIM = (20, 6, 4)                   # the spotlight's falloff

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
X0, X1, X2 = -5600.0, 0.0, 5600.0
DUR = 40.0


# ------------------------------------------------------------------ font metrics and drawing helpers
_TF = {}


def tf(font):
    if font not in _TF:
        _TF[font] = skia.Typeface.MakeFromFile(str(HERE / "fonts" / f"{font}.ttf"))
    return _TF[font]


def mw(text, size, font, track=0.0):
    f = skia.Font(tf(font), size)
    return sum(f.getWidths(f.textToGlyphs(text))) + track * size * max(0, len(text) - 1)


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


def tex(res, name, full, path=None):
    side = int(min(full, max(64, full * res.scale / 0.28)))
    return load_img(res, f"{name}_{side}", path or (res.prep / f"{name}.png"), side)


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


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def jit(seed, k):
    """A steady pseudo-random number in -1..1 for (seed, k)."""
    v = math.sin(seed * 12.9898 + k * 78.233) * 43758.5453
    return 2 * (v - math.floor(v)) - 1


def pad_px(res):
    return 2.5 / max(1e-6, res.screen_scale)


def soft_shadow(c, res, r, a, rgb=SHADOW, grow=0.10, dx=0.0, dy=0.0):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(dx, dy).makeOutset(g * 0.6, g), SAMPLING, p)


def round_shadow(c, res, x, y, rx, ry, a):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(SHADOW), skia.BlendMode.kSrcIn))
    c.drawImageRect(tex(res, "shadow", 128), skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), SAMPLING, p)


def flour_mask(c, res, r, size, name="flour", ox=137.0, oy=59.0):
    """Inside a saveLayer: rice-flour grain (alpha) over what was drawn in rect r (kDstIn)."""
    mp = skia.Paint()
    mp.setBlendMode(skia.BlendMode.kDstIn)
    tw_ = max(260.0, size * 1.25) if name == "flour" else max(200.0, size * 0.9)
    tile_rect(c, tex(res, name, 512), r, tw_, mp, ox=ox, oy=oy, pad=pad_px(res))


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


# ------------------------------------------------------------------ the floor and the light
def ground(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "floor", 1024), v, BOARD.FLOOR_TILE, None, ox=-410.0, oy=-260.0, pad=pad_px(res))


class Floor(Item):
    """The polished red-oxide floor everywhere."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        ground(c, res, res.view)


class Sun(Item):
    """Late sun: everything multiplied down to a warm shade, lifted back in slanted pools of light (no window bars),
    with a faint polish sheen in each pool."""
    z = 88

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools

    def draw(self, c, res, t):
        v = res.view
        lp_ = skia.Paint()
        lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp_)
        base = (128, 102, 92)
        c.drawRect(v, paint(base))
        for (x, y, rx, ry, warm) in self.pools:
            r_ = max(rx, ry) * 1.5
            if x + r_ < v.left() or x - r_ > v.right() or y + r_ < v.top() or y - r_ > v.bottom():
                continue
            c.save()
            c.translate(x, y)
            c.rotate(-24.0)
            c.scale(rx / ry, 1.0)
            p = rad(0, 0, ry * 1.3, [warm, mix(warm, (246, 222, 200), 0.4), base + (0,)], [0.0, 0.62, 1.0])
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawRect(skia.Rect.MakeLTRB(-ry * 1.35, -ry * 1.35, ry * 1.35, ry * 1.35), p)
            c.restore()
        c.restore()


# ------------------------------------------------------------------ type: poured flour, ink on cloth
KIND = {"fl": FLW, "flm": FLM, "flt": TURM, "ink": INDIGO}
FONT = {"fl": "lab", "flm": "labs", "flt": "lab", "ink": "hand2"}
ON_FLOOR = ("fl", "flm", "flt")


def puff(c, cx, cy, w, h, g, a, seed, rgb=FLW):
    """A little cloud of flour specks thrown out round a landed figure: g = 0..1 (time since it landed)."""
    n = 34
    for k in range(n):
        ang = 2 * math.pi * (k + 0.4 * jit(seed, k)) / n
        rr = 0.5 + 0.08 * jit(seed + 5, k) + 0.22 * ease_out_cubic(g)
        x = cx + math.cos(ang) * w * rr
        y = cy + math.sin(ang) * h * rr
        s = max(4.0, h * (0.010 + 0.006 * (1 + jit(seed + 9, k))))
        c.drawCircle(x, y, s, paint(rgb, 0.55 * a * (1 - g)))


def draw_row(c, res, row, x, y, a, t):
    """One line of type. t (lands): before it nothing (or ph: a dashed flour blank); never a rolling number. wipe:
    words are poured on from the left; figures (no wipe) land whole, a hair large, settling, with a puff of flour.
    t_off fades a row out; t_back brings the placeholder back (the loop)."""
    text, size = row["text"], row["size"]
    kind = row.get("kind", "fl")
    font = row.get("font", FONT[kind])
    track = row.get("track", 0.0)
    align = row.get("align", "center")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    tl = row.get("t")
    back = row.get("t_back")
    if back is not None and tl is not None and t >= back:
        tl = 1e9                                           # the loop: the row is unset again
    if row.get("t_off") is not None and t >= row["t_off"] + 0.3:
        return
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    if tl is not None and t < tl:
        if row.get("ph") and (row.get("ph_t") is None or t >= row["ph_t"]):
            gp = paint(FLM if kind in ON_FLOOR else INDIGO, 0.5 * a, stroke=max(10.0, size * 0.045))
            gp.setPathEffect(skia.DashPathEffect.Make([size * 0.17, size * 0.12], 0.0))
            c.drawLine(x0, y + size * 0.04, x0 + w, y + size * 0.04, gp)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.12))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.25)
    aa = a * u
    if aa <= 0.01:
        return
    rgb = row.get("rgb") or KIND[kind]
    r = skia.Rect.MakeLTRB(x0 - size * 0.3, y - size * 1.2, x0 + w + size * 0.3, y + size * 0.45)
    c.save()
    wipe = row.get("wipe") and tl is not None and t < tl + row.get("wdur", 0.32)
    if wipe:                                               # poured on, left to right, a soft leading edge
        k = ease_in_out(ramp(t, tl, row.get("wdur", 0.32)))
        xe = x0 - size * 0.2 + (w + size * 0.6) * k
        c.clipRect(skia.Rect.MakeLTRB(r.left(), r.top(), xe, r.bottom()))
        aa = a
    elif tl is not None and t < tl + 0.2:                  # landed: a hair large, settling
        k = 1.0 + 0.07 * (1 - ramp(t, tl, 0.2))
        cy_ = y - size * 0.36
        cx_ = x0 + w / 2
        c.translate(cx_, cy_)
        c.scale(k, k)
        c.translate(-cx_, -cy_)
    if kind in ON_FLOOR:
        dtext(c, res, text, x + size * 0.012, y + size * 0.022, size, font, paint(SHADOW, 0.32 * aa, blur=size * 0.03),
              track, align)                                # the flour's own little relief
        c.saveLayer(r, None)                               # the powder halo
        dtext(c, res, text, x, y, size, font, paint(rgb, 0.42 * aa, blur=size * 0.045), track, align)
        flour_mask(c, res, r, size, "dust", ox=53.0, oy=211.0)
        c.restore()
        c.saveLayer(r, None)                               # the poured letters
        dtext(c, res, text, x, y, size, font, paint(rgb, 0.98 * aa), track, align)
        flour_mask(c, res, r, size)
        c.restore()
    else:                                                  # ink on cloth
        dtext(c, res, text, x, y, size, font, paint(rgb, 0.88 * aa), track, align)
    c.restore()
    if kind in ON_FLOOR and tl is not None and not row.get("wipe") and tl <= t < tl + 0.6 and size >= 300:
        puff(c, x0 + w / 2, y - size * 0.36, w * 0.62 + size * 0.2, size * 0.75, ramp(t, tl, 0.6), a,
             int(size + len(text)), mix(rgb, FLW, 0.5))


class Type(It):
    """Rows of type. (x, y) = the anchor; rows: dict(text, dy, size, kind, t, ph, wipe, max_w, dx, align, t_off,
    t_back)."""
    z = 70

    def __init__(self, x, y, rows, t_in=-5.0, t_out=None, w=3400.0, z=None, rot=0.0):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.rows, self.w, self.rot = x, y, list(rows), w, rot

    def bounds(self, res):
        dys = [r["dy"] for r in self.rows] or [0.0]
        dxs = [r.get("dx", 0.0) for r in self.rows] or [0.0]
        big = max([r["size"] for r in self.rows] + [300])
        return skia.Rect.MakeLTRB(self.x + min(dxs) - self.w - 900, self.y + min(dys) - big * 1.6 - 300,
                                  self.x + max(dxs) + self.w + 900, self.y + max(dys) + 600)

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


class Mark(It):
    """A poured flour mark drawn over dur: 'underline', 'ring', 'box', 'cross' (an X over w x h), 'arrow' (to x+w,
    y+h), 'leader' (a thin line to (x+w, y+h)), 'capsule' (a rounded ring round w x h). t_back: gone again (the
    loop). min_px: the stroke never gets thinner than this many screen px."""
    z = 75

    def __init__(self, kind, x, y, w, h, t_in, dur=0.35, width=26.0, rgb=FLW, seed=1, t_out=None, t_back=None,
                 alpha=0.95, min_px=None):
        super().__init__(t_in, t_out, None, True)
        self.kind, self.x, self.y, self.w, self.h, self.dur, self.width, self.rgb = kind, x, y, w, h, dur, width, rgb
        self.seed, self.t_back, self.alpha, self.min_px = seed, t_back, alpha, min_px

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - abs(self.w) - 400, self.y - abs(self.h) - 400, self.x + abs(self.w) + 400,
                                  self.y + abs(self.h) + 400)

    def cues(self):
        return []                                          # make_score.py: flour pours

    def paths(self):
        x, y, w, h = self.x, self.y, self.w, self.h
        out = []
        p = skia.Path()
        if self.kind == "underline":
            p.moveTo(x - w / 2, y + 8)
            p.cubicTo(x - w / 6, y - 12, x + w / 6, y + 18, x + w / 2, y - 6)
            out.append(p)
        elif self.kind == "ring":
            N = 56
            for k in range(N + 8):
                ang = 2 * math.pi * k / N - 2.2
                rx, ry = w / 2 * (1 + 0.025 * math.sin(k * 0.7)), h / 2 * (1 + 0.035 * math.cos(k * 0.5))
                rr = 1 + 0.035 * k / N
                px_, py_ = x + rx * rr * math.cos(ang), y + ry * rr * math.sin(ang)
                p.moveTo(px_, py_) if k == 0 else p.lineTo(px_, py_)
            out.append(p)
        elif self.kind == "capsule":
            p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2), h / 2, h / 2))
            out.append(p)
        elif self.kind == "box":
            pts = [(x - w / 2 - 20, y - h / 2 + 10), (x + w / 2 + 10, y - h / 2 - 12), (x + w / 2 - 6, y + h / 2 + 14),
                   (x - w / 2 + 8, y + h / 2 - 6), (x - w / 2 - 12, y - h / 2 - 30)]
            p.moveTo(*pts[0])
            for q in pts[1:]:
                p.lineTo(*q)
            out.append(p)
        elif self.kind == "cross":
            p.moveTo(x - w / 2, y - h / 2)
            p.quadTo(x + w * 0.02, y - h * 0.04, x + w / 2, y + h / 2)
            out.append(p)
            q = skia.Path()
            q.moveTo(x + w / 2, y - h / 2 + 30)
            q.quadTo(x - w * 0.03, y + h * 0.02, x - w / 2, y + h / 2 - 20)
            out.append(q)
        elif self.kind == "arrow":
            x1, y1 = x + w, y + h
            p.moveTo(x, y)
            p.quadTo((x + x1) / 2 + (y1 - y) * 0.08, (y + y1) / 2 - (x1 - x) * 0.08, x1, y1)
            out.append(p)
            ang = math.atan2(y1 - y, x1 - x)
            hl = max(110.0, self.width * 5.0)
            for s in (-1, 1):
                q = skia.Path()
                q.moveTo(x1, y1)
                q.lineTo(x1 - hl * math.cos(ang + s * 0.5), y1 - hl * math.sin(ang + s * 0.5))
                out.append(q)
        else:                                              # leader
            p.moveTo(x, y)
            p.lineTo(x + w, y + h)
            out.append(p)
        return out

    def draw(self, c, res, t):
        if self.t_back is not None and t >= self.t_back:
            return
        a = self.fade(t) * self.alpha
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or a <= 0.01:
            return
        paths = self.paths()
        b = self.bounds(res)
        width = self.width
        if self.min_px:
            width = max(width, self.min_px / max(1e-6, res.screen_scale))
        c.saveLayer(b, None)
        n = len(paths)
        for j, p in enumerate(paths):
            if self.kind == "cross":
                k = ramp(u, 0.5 * j, 0.5)
            else:
                k = u if j == 0 else ramp(u, 0.75, 0.25)
            if k <= 0:
                continue
            pp = paint(self.rgb, a, stroke=width)
            c.drawPath(partial_path(p, k) if k < 1 else p, pp)
        del n
        flour_mask(c, res, b, width * 12)
        c.restore()


# ------------------------------------------------------------------ papads, packets, props
def papad_img(res, v):
    return tex(res, f"papad{v % 4}", 512)


def draw_papad(c, res, x, y, r, v, rot, a, s=1.0, shadow=0.7, tint=None):
    R = r / BOARD.PAPAD_R / 2 * s
    if shadow:
        round_shadow(c, res, x + r * 0.10, y + r * 0.16, r * 1.12 * s, r * 1.08 * s, shadow * a)
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    if tint and int(255 * tint[1]) > 0:                  # a fully clear blend colour gives no filter (None)
        cf = skia.ColorFilters.Blend(col(tint[0], int(255 * tint[1])), skia.BlendMode.kSrcATop)
        if cf is not None:
            p.setColorFilter(cf)
    c.drawImageRect(papad_img(res, v), skia.Rect.MakeLTRB(-R, -R, R, R), SAMPLING, p)
    c.restore()


class Papad(It):
    """One sun-dried papad lying on the floor or a sheet. pulse: times it lifts a little (a beat); ring=(t, t_back):
    a turmeric flour ring is poured round it."""
    z = 30

    def __init__(self, x, y, r, t_in=-5.0, v=0, rot=0.0, pulse=(), ring=None, z=None, shadow=0.75):
        super().__init__(t_in, None, z, False)
        self.x, self.y, self.r, self.v, self.rot, self.pulse, self.ring, self.sh = x, y, r, v, rot, pulse, ring, shadow

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r * 2, self.y - self.r * 2, self.x + self.r * 2, self.y + self.r * 2)

    def draw(self, c, res, t):
        a = self.fade(t)
        s = 1.0
        if self.t_in > -1:
            u = ease_out_cubic(ramp(t, self.t_in, 0.22))
            a *= min(1.0, u * 2.5)
            s = 1.16 - 0.16 * u
        for tp in self.pulse:
            if tp <= t < tp + 0.32:
                s *= 1 + 0.09 * math.sin(math.pi * (t - tp) / 0.32)
        if a <= 0.01:
            return
        draw_papad(c, res, self.x, self.y, self.r, self.v, self.rot, a, s, self.sh)


class Packet(It):
    """A papad packet set down from above (thin paper, cotton string). ghost: from then until t_in, a dashed flour
    outline marks where it will go."""
    z = 31

    def __init__(self, cx, cy, w, t_in, rot=0.0, ghost=None):
        super().__init__(min(t_in, ghost) if ghost is not None else t_in, None, None, True)
        self.cx, self.cy, self.w, self.rot, self.t_drop, self.ghost = cx, cy, w, rot, t_in, ghost

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w, self.cy - self.w, self.cx + self.w, self.cy + self.w)

    def cues(self):
        return []                                          # make_score.py: paper taps

    def draw(self, c, res, t):
        a = self.fade(t)
        w = self.w
        if t < self.t_drop:
            if self.ghost is None:
                return
            g = a * ramp(t, self.ghost, 0.25) * 0.5
            gp = paint(FLM, g, stroke=16)
            gp.setPathEffect(skia.DashPathEffect.Make([60.0, 44.0], 0.0))
            c.save()
            c.translate(self.cx, self.cy)
            c.rotate(self.rot)
            c.drawRoundRect(skia.Rect.MakeLTRB(-w * 0.4, -w * 0.4, w * 0.4, w * 0.4), 40, 40, gp)
            c.restore()
            return
        u = ease_out_cubic(ramp(t, self.t_drop, 0.22))
        a *= min(1.0, u * 2.5)
        s = 1.2 - 0.2 * u
        c.save()
        c.translate(self.cx, self.cy)
        c.rotate(self.rot * (0.6 + 0.4 * u))
        c.scale(s, s)
        r = skia.Rect.MakeLTRB(-w / 2, -w / 2, w / 2, w / 2)
        soft_shadow(c, res, r.makeInset(w * 0.08, w * 0.08), 0.8 * a, grow=0.06, dx=w * 0.05 + 60 * (1 - u),
                    dy=w * 0.07 + 90 * (1 - u))
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(a)
        c.drawImageRect(tex(res, "packet", 640), r, SAMPLING, p)
        c.restore()


class Prop(It):
    """A prepared image (rolling board, rolling pin) lying on the floor with a soft shadow. move(t) -> (dx, dy, drot)."""
    z = 26

    def __init__(self, name, cx, cy, w, aspect, t_in=-5.0, rot=0.0, z=None, shadow=0.8, move=None, full=1024):
        super().__init__(t_in, None, z, False)
        self.name, self.cx, self.cy, self.w, self.aspect, self.rot, self.sh = name, cx, cy, w, aspect, rot, shadow
        self.move, self.full = move, full

    def bounds(self, res):
        r = max(self.w, self.w / self.aspect) * 0.8 + 1200
        return skia.Rect.MakeLTRB(self.cx - r, self.cy - r, self.cx + r, self.cy + r)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        dx, dy, dr = self.move(t) if self.move else (0.0, 0.0, 0.0)
        w, h = self.w, self.w / self.aspect
        c.save()
        c.translate(self.cx + dx, self.cy + dy)
        c.rotate(self.rot + dr)
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        if self.name == "chakla":
            round_shadow(c, res, w * 0.05, h * 0.07, w * 0.56, h * 0.56, self.sh * a)
        else:
            soft_shadow(c, res, r.makeInset(0, h * 0.2), self.sh * a, grow=0.05, dx=w * 0.02, dy=h * 0.35)
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(a)
        c.drawImageRect(tex(res, self.name, self.full), r, SAMPLING, p)
        c.restore()


class RollOut(It):
    """On a rolling board: a ball of dough rolled out into a papad between t0 and t1 while the pin goes to and fro
    over it, then the pin is laid aside."""
    z = 27

    def __init__(self, cx, cy, d, t0, t1, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.cx, self.cy, self.d, self.t0, self.t1 = cx, cy, d, t0, t1

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.d * 1.3, self.cy - self.d * 1.3, self.cx + self.d * 1.3, self.cy + self.d * 1.3)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        d = self.d
        round_shadow(c, res, self.cx + d * 0.05, self.cy + d * 0.07, d * 0.56, d * 0.56, 0.8 * a)
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(a)
        c.drawImageRect(tex(res, "chakla", 1024), skia.Rect.MakeLTRB(self.cx - d / 2, self.cy - d / 2, self.cx + d / 2,
                                                                     self.cy + d / 2), SAMPLING, p)
        u = ease_in_out(ramp(t, self.t0, self.t1 - self.t0))
        r = d * (0.11 + 0.24 * u)
        if u <= 0:                                         # the dough ball, a little darker and rounder
            draw_papad(c, res, self.cx, self.cy, r, 2, 0.0, a, 1.0, 0.6, tint=((196, 160, 110), 0.35))
            c.drawCircle(self.cx - r * 0.3, self.cy - r * 0.35, r * 0.4, paint((255, 245, 220), 0.25 * a, blur=r * 0.25))
        else:
            sq = 1.0 + 0.05 * math.sin(u * math.pi * 6)
            c.save()
            c.translate(self.cx, self.cy)
            c.scale(sq, 1 / sq)
            draw_papad(c, res, 0, 0, r, 2, 15.0 * u, a, 1.0, 0.35)
            c.restore()
        # the pin: to and fro over the dough, then laid aside on the board's edge
        L = d * 1.1
        if t < self.t1:
            ph = max(0.0, t - self.t0)
            off = math.sin(ph * 2 * math.pi * 1.6) * d * 0.16 if t >= self.t0 else -d * 0.05
            bx, by, rot = self.cx + off * 0.34, self.cy + off, -12.0
        else:                                              # laid aside: upright, to the right of the board
            k = ease_out_cubic(ramp(t, self.t1, 0.35))
            bx, by, rot = self.cx + d * 0.66 * k, self.cy, -12.0 + 96.0 * k
        c.save()
        c.translate(bx, by)
        c.rotate(rot)
        rr = skia.Rect.MakeLTRB(-L / 2, -L * 200 / 1400 / 2, L / 2, L * 200 / 1400 / 2)
        soft_shadow(c, res, rr.makeInset(L * 0.05, 0), 0.7 * a, grow=0.04, dx=30, dy=70)
        c.drawImageRect(tex(res, "belan", 1400), rr, SAMPLING, p)
        c.restore()


class Lot(It):
    """A lot of papads on a muslin swatch for the daily test. t_break: each papad cracks into pieces that slide
    apart and go dull (the lot is destroyed)."""
    z = 29

    def __init__(self, cx, cy, w, h, nx, ny, r, t_in, t_break, rot=0.0):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.w, self.h, self.nx, self.ny, self.r, self.t_break, self.rot = \
            cx, cy, w, h, nx, ny, r, t_break, rot
        px, py = (w - 2.6 * r) / max(1, nx - 1), (h - 2.6 * r) / max(1, ny - 1)
        self.pts = [(cx - w / 2 + 1.3 * r + i * px + jit(7, i + 9 * j) * r * 0.08,
                     cy - h / 2 + 1.3 * r + j * py + jit(8, i + 9 * j) * r * 0.08, (i + j) % 4, jit(9, i * 7 + j) * 90)
                    for j in range(ny) for i in range(nx)]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w, self.cy - self.h, self.cx + self.w, self.cy + self.h)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        c.save()
        c.translate(self.cx, self.cy)
        c.rotate(self.rot)
        c.translate(-self.cx, -self.cy)
        sw = skia.Rect.MakeLTRB(self.cx - self.w / 2, self.cy - self.h / 2, self.cx + self.w / 2, self.cy + self.h / 2)
        soft_shadow(c, res, sw, 0.55 * a, grow=0.03, dx=30, dy=45)
        c.save()
        c.clipRect(sw)
        mp = skia.Paint()
        mp.setAlphaf(a)
        tile_rect(c, tex(res, "muslin", 512), sw, BOARD.MUSLIN_TILE, mp, ox=91.0, oy=37.0, pad=pad_px(res))
        c.restore()
        c.drawRect(sw, paint((150, 140, 120), 0.35 * a, stroke=6))
        g = ramp(t, self.t_break, 0.45)
        for k, (x, y, v, rot) in enumerate(self.pts):
            if g <= 0:
                draw_papad(c, res, x, y, self.r, v, rot, a, 1.0, 0.45)
                continue
            # cracked: five jagged wedges sliding apart, going dull and grey
            n = 5
            for q in range(n):
                a0 = 2 * math.pi * q / n + 0.4 * jit(k, q)
                a1 = 2 * math.pi * (q + 1) / n + 0.4 * jit(k, q + 1)
                path = skia.Path()
                path.moveTo(x, y)
                steps = 6
                for s in range(steps + 1):
                    ang = a0 + (a1 - a0) * s / steps
                    rr = self.r * 1.16 * (1 + 0.05 * jit(k * 13 + q, s))
                    path.lineTo(x + rr * math.cos(ang), y + rr * math.sin(ang))
                path.close()
                mid = (a0 + a1) / 2
                dd = self.r * (0.05 + 0.16 * ease_out_cubic(g)) * (1 + 0.3 * jit(k, q + 40))
                c.save()
                c.translate(dd * math.cos(mid), dd * math.sin(mid))
                c.clipPath(path, skia.ClipOp.kIntersect, True)
                draw_papad(c, res, x, y, self.r, v, rot, a * (1 - 0.35 * g), 1.0, 0.0, tint=((150, 128, 100), 0.3 * g))
                c.restore()
            for s in range(10):                            # crumbs
                ang = 2 * math.pi * s / 10 + jit(k, s)
                rr = self.r * (0.9 + 0.6 * g + 0.3 * jit(k + 3, s))
                c.drawCircle(x + rr * math.cos(ang), y + rr * math.sin(ang), self.r * 0.05 * (1 + 0.5 * jit(k + 5, s)),
                             paint((214, 192, 150), 0.7 * a * g))
        c.restore()


# ------------------------------------------------------------------ the charpais and the field of 45,000
RAIL = 110.0
PR = 16.5                          # a papad's radius in the field
PITCH = 50.0
MARG = 70.0
SHEET_W = F.COT_COLS * PITCH + 2 * MARG
SHEET_H = F.COT_ROWS * PITCH + 2 * MARG
COT_W = SHEET_W + 2 * RAIL
COT_H = SHEET_H + 2 * RAIL
GAP = 150.0


def draw_cot(c, res, r, a, sheet=True, seed=1):
    """A charpai from above in rect r: its shadow on the floor, the dark under it, the jute weave, the four rails, the
    turned corner posts, and (sheet) a muslin sheet lying on the weave."""
    soft_shadow(c, res, r, 0.85 * a, grow=0.035, dx=110, dy=160)
    inner = r.makeInset(RAIL, RAIL)
    c.drawRect(inner, paint((34, 11, 8), a))
    wp = skia.Paint()
    wp.setAlphaf(a)
    c.save()
    c.clipRect(inner)
    tile_rect(c, tex(res, "weave", 512), inner, BOARD.WEAVE_TILE, wp, ox=31.0 * seed, oy=17.0 * seed, pad=pad_px(res))
    c.restore()
    wood = tex(res, "wood", 1024)
    rp = skia.Paint(AntiAlias=True)
    rp.setAlphaf(a)
    for (x0, y0, x1, y1, vert) in ((r.left(), r.top(), r.right(), r.top() + RAIL, False),
                                   (r.left(), r.bottom() - RAIL, r.right(), r.bottom(), False),
                                   (r.left(), r.top(), r.left() + RAIL, r.bottom(), True),
                                   (r.right() - RAIL, r.top(), r.right(), r.bottom(), True)):
        rr = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        if not vert:
            c.drawImageRect(wood, rr, SAMPLING, rp)
        else:
            c.save()
            c.translate(x0, y0)
            c.rotate(90)
            c.drawImageRect(wood, skia.Rect.MakeLTRB(0, -RAIL, y1 - y0, 0), SAMPLING, rp)
            c.restore()
    for (x, y) in ((r.left(), r.top()), (r.right(), r.top()), (r.left(), r.bottom()), (r.right(), r.bottom())):
        cx_, cy_ = x + (RAIL * 0.5 if x == r.left() else -RAIL * 0.5), y + (RAIL * 0.5 if y == r.top() else -RAIL * 0.5)
        c.drawCircle(cx_, cy_, RAIL * 0.82, rad(cx_ - RAIL * 0.25, cy_ - RAIL * 0.3, RAIL * 0.9,
                                                [(196, 136, 86, int(255 * a)), (120, 70, 38, int(255 * a)),
                                                 (70, 38, 18, int(255 * a))], [0.0, 0.6, 1.0]))
    if sheet:
        s = inner.makeInset(-30, -30)
        soft_shadow(c, res, s, 0.4 * a, grow=0.01, dx=14, dy=20)
        c.save()
        c.clipRect(s)
        mp = skia.Paint()
        mp.setAlphaf(a)
        tile_rect(c, tex(res, "muslin", 512), s, BOARD.MUSLIN_TILE, mp, ox=73.0 * seed, oy=29.0 * seed, pad=pad_px(res))
        c.restore()


class Field(It):
    """TRUE SCALE, 1 papad = 1 woman: 15 charpais of 75 x 40 papads (45,000), centred on the seven founders' papads
    (the middle charpai, its middle row). The field spreads out from the seven between t0 and t1 (a soft edge);
    far away each charpai's papads are one path of cream discs, close up each papad is drawn whole."""
    z = 20

    def __init__(self, fx, fy, t_in, t0, t1):
        super().__init__(t_in, None, None, False)
        self.t0, self.t1 = t0, t1
        W = F.COTS_X * COT_W + (F.COTS_X - 1) * GAP
        H = F.COTS_Y * COT_H + (F.COTS_Y - 1) * GAP
        self.mid_cot = (F.COTS_X // 2, F.COTS_Y // 2)
        self.frow, self.fcol0 = F.COT_ROWS // 2, (F.COT_COLS - F.N_WOMEN) // 2
        # place the field so that the seven sit at (fx, fy)
        mx = (F.COTS_X // 2) * (COT_W + GAP) + RAIL + MARG + (self.fcol0 + (F.N_WOMEN - 1) / 2 + 0.5) * PITCH
        my = (F.COTS_Y // 2) * (COT_H + GAP) + RAIL + MARG + (self.frow + 0.5) * PITCH
        self.x0, self.y0 = fx - mx, fy - my
        self.W, self.H = W, H
        self.fx, self.fy = fx, fy
        self.cots = []
        for j in range(F.COTS_Y):
            for i in range(F.COTS_X):
                x = self.x0 + i * (COT_W + GAP)
                y = self.y0 + j * (COT_H + GAP)
                self.cots.append((i, j, skia.Rect.MakeLTRB(x, y, x + COT_W, y + COT_H)))
        n = sum(1 for _ in self.cots) * F.COT_COLS * F.COT_ROWS
        assert n == F.MEMBERS, n
        self._paths = None

    def rect(self):
        return skia.Rect.MakeLTRB(self.x0, self.y0, self.x0 + self.W, self.y0 + self.H)

    def founders(self):
        i, j = self.mid_cot
        cr = self.cots[j * F.COTS_X + i][2]
        return [self.pos(cr, self.fcol0 + q, self.frow, i, j) for q in range(F.N_WOMEN)]

    def pos(self, cr, ci, ri, i, j):
        k = (j * F.COTS_X + i) * 4000 + ri * 100 + ci
        x = cr.left() + RAIL + MARG + (ci + 0.5) * PITCH + jit(3, k) * 4.0
        y = cr.top() + RAIL + MARG + (ri + 0.5) * PITCH + jit(4, k) * 4.0
        return x, y, k

    def bounds(self, res):
        return self.rect().makeOutset(600, 600)

    def build_paths(self):
        self._paths = []
        for (i, j, cr) in self.cots:
            disc, shade = skia.Path(), skia.Path()
            for ri in range(F.COT_ROWS):
                for ci in range(F.COT_COLS):
                    x, y, k = self.pos(cr, ci, ri, i, j)
                    disc.addCircle(x, y, PR)
                    shade.addCircle(x + 3.0, y + 4.5, PR * 1.04)
            self._paths.append((disc, shade))

    def spread(self, t):
        """Radius round the seven inside which the other papads lie (0 at t0: only the seven)."""
        u = ease_in_out(ramp(t, self.t0, self.t1 - self.t0))
        far = math.hypot(self.W, self.H)
        return far * u ** 1.3

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.15)
        if a <= 0.01:
            return
        if self._paths is None:
            self.build_paths()
        v = res.view
        k = res.screen_scale
        R = self.spread(t)
        full = R > math.hypot(self.W, self.H) * 0.999
        near = PR * 2 * k >= 18.0
        vis = [(idx, i, j, cr) for idx, (i, j, cr) in enumerate(self.cots) if skia.Rect.Intersects(cr.makeOutset(300, 300), v)]
        for idx, i, j, cr in vis:                         # the charpais and their sheets are all there already
            draw_cot(c, res, cr, a, True, seed=idx + 1)
        fset = set()
        for x, y, kk in self.founders():
            fset.add(kk)
        if R > 1.0:
            c.save()
            if not full:
                clip = skia.Path()
                clip.addCircle(self.fx, self.fy, R)
                c.clipPath(clip, skia.ClipOp.kIntersect, True)
            for idx, i, j, cr in vis:
                dx_ = max(cr.left() - self.fx, 0, self.fx - cr.right())
                dy_ = max(cr.top() - self.fy, 0, self.fy - cr.bottom())
                if math.hypot(dx_, dy_) > R:
                    continue
                if not near:
                    disc, shade = self._paths[idx]
                    c.drawPath(shade, paint((96, 70, 44), 0.7 * a))
                    c.drawPath(disc, paint(CREAM, a))
                    if PR * 2 * k >= 6.0:                  # a lighter rim as they get bigger
                        c.drawPath(disc, paint((246, 226, 178), 0.4 * a, stroke=4.0))
                else:
                    ci0 = max(0, int((v.left() - cr.left() - RAIL - MARG) / PITCH) - 1)
                    ci1 = min(F.COT_COLS, int((v.right() - cr.left() - RAIL - MARG) / PITCH) + 2)
                    ri0 = max(0, int((v.top() - cr.top() - RAIL - MARG) / PITCH) - 1)
                    ri1 = min(F.COT_ROWS, int((v.bottom() - cr.top() - RAIL - MARG) / PITCH) + 2)
                    for ri in range(ri0, ri1):
                        for ci in range(ci0, ci1):
                            x, y, kk = self.pos(cr, ci, ri, i, j)
                            if kk in fset:
                                continue
                            dd = math.hypot(x - self.fx, y - self.fy)
                            if dd > R:
                                continue
                            sc = 1.0 if full else min(1.0, 0.4 + 0.6 * (R - dd) / 160.0)
                            draw_papad(c, res, x, y, PR * sc, kk % 4, jit(5, kk) * 180, a, 1.0, 0.0)
            c.restore()
        for x, y, kk in self.founders():                  # the seven, always
            draw_papad(c, res, x, y, PR, kk % 4, jit(5, kk) * 180, a, 1.0, 0.35 if near else 0.0)


# ------------------------------------------------------------------ the bands and the fixed lines
class Band(Item):
    """Bottom: from y down, the plain floor in deep shade (opaque: nothing behind the captions).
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
            mp = paint((92, 70, 64), 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(r, mp)
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 60), (0, 0, 0, 110), (0, 0, 0, 150)], [0.0, 0.4, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(0, 0, 0, 80), (0, 0, 0, 20)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, in light type on the shaded floor."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0150, gap=0.022):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save()
        c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.76 * W, "labs", 0.02) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "labs", paint((0, 0, 0), 0.6, blur=fs * 0.2), 0.02, "center")
            dtext(c, res, s, x, y, fs, "labs", paint((240, 228, 216), 0.95), 0.02, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.03, 1.0, 0.96), grain=0.016, glow=0.12, vignette=0.30,
                curve=0.10, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("charcoal")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.26, zmax=1.6, radius=None):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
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
    t1_eighty, t1_seven, t1_nine, t1_lij = W(1, "Eighty"), W(1, "seven"), W(1, "nineteen"), W(1, "Lijjat")
    t2_march, t2_fif, t2_terr, t2_mum = W(2, "March"), W(2, "fifteenth"), W(2, "terrace"), W(2, "Mumbai")
    t3_batch, t3_four, t3_pack = W(3, "batch"), W(3, "four"), W(3, "packets")
    t4_sales, t4_just, t4_six = W(4, "sales"), W(4, "just"), W(4, "six")
    t5_don, t5_every, t5_co = W(5, "donations"), W(5, "Every"), W(5, "co-owner")
    t6_only, t6_roll, t6_pres = W(6, "Only"), W(6, "roll"), W(6, "president")
    t7_salt, t7_whole, t7_dest = W(7, "salt"), W(7, "whole"), W(7, "destroyed")
    t8_year, t8_rep, t8_six, t8_crore = W(8, "Yearly"), W(8, "reported"), W(8, "sixteen"), W(8, "crore")
    t9_twenty, t9_seven, t9_forty, t9_women = W(9, "twenty"), W(9, "seven"), W(9, "forty-five"), W(9, "women")
    t10_year, t10_co, t10_jas, t10_pop, t10_padma = (W(10, "year"), W(10, "co-founder"), W(10, "Jaswantiben"),
                                                     W(10, "Popat"), W(10, "Padma"))
    t11_tiny, t11_scale, t11_strict, t11_shared = W(11, "tiny"), W(11, "scale"), W(11, "strict"), W(11, "shared")

    pools = []
    owners = {}

    def own_since(key, mark):
        done = {id(i) for v in owners.values() for i in v}
        for it in film.items[mark:]:
            if isinstance(it, It) and id(it) not in done:
                owners.setdefault(key, []).append(it)

    # ============================================================ A HOOK (frame 0; lines 1, 12)
    mark = len(film.items)
    A = 0.0
    RC = A + 2080                                            # the ring's centre
    RR, PRA = 1400.0, 300.0
    for q in range(F.N_WOMEN):
        ang = -math.pi / 2 + 2 * math.pi * q / F.N_WOMEN
        add(Papad(X1 + RR * math.cos(ang), RC + RR * math.sin(ang), PRA, v=q, rot=40 * q + 10,
                  pulse=(t1_seven - 0.05 + 0.07 * q,)))
    add(Type(X1, A, [
        dict(text=F.A_KICK, dy=250, size=230, kind="flm", track=0.08, max_w=3600),
        dict(text=F.A_BIG, dy=RC - A + 430, size=1150, kind="flt", font="fig", max_w=1980),
        dict(text=F.A_SUB, dy=3920, size=300, kind="fl", track=0.04, max_w=3700),
        dict(text=F.A_Q1, dy=4420, size=380, kind="fl", track=0.02, max_w=3700),
        dict(text=F.A_Q2, dy=4960, size=470, kind="flt", font="fig", max_w=3750),
        dict(text=F.A_Q_NOTE, dy=5230, size=170, kind="flm", track=0.06, max_w=3600),
    ]))
    bA = (X1 - 1980, A - 40, X1 + 1980, A + 5320)
    pools.append((X1, A + 1900, 3000, 2300, (255, 238, 214)))
    pools.append((X1, A + 4300, 3000, 1900, (255, 234, 206)))
    own_since("A", mark)

    # ============================================================ B THE TERRACE (line 2)
    mark = len(film.items)
    B = 6700.0
    add(Type(X1, B, [
        dict(text=F.B_DATE, dy=650, size=600, kind="flt", font="fig", t=t2_fif - 0.05, ph=True, max_w=3700),
    ]))
    add(RollOut(X1 + 60, B + 2300, 2000, 1e9, 1e9 + 1))   # the board with a ball of dough (rolled out in D)
    add(Type(X1, B, [
        dict(text=F.B_T1, dy=3980, size=300, kind="fl", t=t2_terr - 0.1, wipe=True, track=0.04, max_w=3700),
        dict(text=F.B_T2, dy=4520, size=420, kind="flt", t=t2_mum - 0.25, wipe=True, track=0.03, max_w=3700),
    ]))
    bB = (X1 - 1980, B - 40, X1 + 1980, B + 4680)
    pools.append((X1, B + 2300, 3000, 2600, (255, 236, 210)))
    own_since("B", mark)

    # ============================================================ C THE FIRST BATCH, THE FIRST YEAR (lines 3, 4)
    mark = len(film.items)
    C = 12900.0
    add(Type(X1, C, [
        dict(text=F.C_HEAD, dy=470, size=430, kind="fl", t=L(3) - 0.05, wipe=True, track=0.03, max_w=3700),
    ]))
    PKW, PKP = 860.0, 930.0
    tdrop = [L(3) + 0.3 + (t3_four - 0.05 - L(3) - 0.3) * i / 3 for i in range(4)]
    for i in range(4):
        add(Packet(X1 + (i - 1.5) * PKP, C + 1400, PKW, tdrop[i], rot=jit(11, i) * 4, ghost=L(3) - 0.1))
    wn4, wp4 = mw(F.C_N, 900, "fig"), mw(F.C_N_SUB, 430, "lab", 0.05)
    x4 = X1 - (wn4 + 130 + wp4) / 2
    add(Type(x4, C, [
        dict(text=F.C_N, dx=0, dy=2950, size=900, kind="flt", font="fig", t=t3_four, ph=True, align="left"),
        dict(text=F.C_N_SUB, dx=wn4 + 130, dy=2800, size=430, kind="fl", t=t3_four + 0.1, align="left", wipe=True,
             track=0.05),
    ]))
    add(Type(X1, C, [
        dict(text=F.C_SALES_PRE, dy=3640, size=320, kind="fl", t=t4_just - 0.05, wipe=True, track=0.05),
        dict(text=F.C_SALES, dy=4470, size=860, kind="flt", font="fig", t=t4_six, ph=True, ph_t=L(4) - 0.2),
        dict(text=F.C_SALES_SUB, dy=4840, size=230, kind="flm", t=L(4) + 0.1, wipe=True, track=0.05, max_w=3700),
        dict(text=F.C_SRC, dy=5120, size=175, kind="flm", t=t4_six + 0.3, track=0.08),
    ]))
    bC3 = (X1 - 1980, C - 40, X1 + 1980, C + 3250)
    bC = (X1 - 1980, C - 40, X1 + 1980, C + 5240)
    pools.append((X1, C + 1600, 3000, 2300, (255, 236, 210)))
    pools.append((X1, C + 4200, 3000, 1900, (255, 232, 204)))
    own_since("C", mark)

    # ============================================================ D THE RULES (lines 5, 6)
    mark = len(film.items)
    D = 12900.0
    t_d6 = L(6) - 0.05                                   # line 6 frames the lower half: the upper rows go
    add(Type(X2, D, [
        dict(text=F.D_T1, dy=640, size=520, kind="fl", t=t5_don - 0.25, wipe=True, track=0.02, max_w=3700, t_off=t_d6),
        dict(text=F.D_T2, dy=1320, size=470, kind="fl", t=t5_every - 0.05, wipe=True, track=0.03, max_w=3700,
             t_off=t_d6),
        dict(text=F.D_T3, dy=1960, size=620, kind="flt", t=t5_co - 0.15, wipe=True, wdur=0.35, track=0.02, max_w=3700,
             t_off=t_d6),
        dict(text=F.D_SRC1, dy=2290, size=175, kind="flm", t=t5_co + 0.3, track=0.06, t_off=t_d6),
    ]))
    wd1 = min(mw(F.D_T1, 520, "lab", 0.02), 3700)
    add(Mark("box", X2, D + 460, wd1 + 220, 600, t5_don + 0.2, dur=0.4, width=26, rgb=TURM, t_out=t_d6))
    add(RollOut(X2, D + 3400, 1550, t6_only - 0.05, t6_pres - 0.1, t_in=L(6) - 0.35))
    add(Type(X2, D, [
        dict(text=F.D_Q1, dy=4560, size=320, kind="fl", t=t6_roll - 0.25, wipe=True, track=0.02, max_w=3700),
        dict(text=F.D_Q2, dy=4960, size=320, kind="fl", t=t6_roll + 0.05, wipe=True, track=0.02, max_w=3700),
        dict(text=F.D_Q3, dy=5360, size=320, kind="flt", t=t6_pres - 0.2, wipe=True, track=0.02, max_w=3700),
        dict(text=F.D_QSRC, dy=5640, size=165, kind="flm", t=t6_pres + 0.15, track=0.05, max_w=3700),
    ]))
    bD5 = (X2 - 1980, D - 40, X2 + 1980, D + 2450)
    bD6 = (X2 - 1980, D + 2420, X2 + 1980, D + 5740)
    pools.append((X2, D + 1300, 3000, 2000, (255, 236, 210)))
    pools.append((X2, D + 4100, 3000, 2200, (255, 234, 206)))
    own_since("D", mark)

    # ============================================================ E QUALITY (line 7)
    mark = len(film.items)
    E7 = 6700.0
    add(Type(X2, E7, [dict(text=F.E_HEAD, dy=360, size=300, kind="flm", t=L(7) - 0.2, wipe=True, track=0.08)]))
    lot = add(Lot(X2, E7 + 1750, 3400, 2300, 4, 3, 250, L(7) - 0.35, t7_dest - 0.05, rot=-1.2))
    rx_, ry_ = lot.pts[5][0], lot.pts[5][1]
    add(Mark("ring", rx_, ry_, 700, 700, t7_salt, dur=0.3, width=24, rgb=TURM))
    add(Mark("cross", X2, E7 + 1750, 3300, 2100, t7_whole - 0.05, dur=0.4, width=60, rgb=TURM))
    add(Type(X2, E7, [
        dict(text=F.E_T1, dy=3520, size=520, kind="fl", t=t7_salt - 0.1, wipe=True, track=0.02),
        dict(text=F.E_T2, dy=4130, size=380, kind="fl", t=t7_whole - 0.15, wipe=True, track=0.03),
        dict(text=F.E_T3, dy=4830, size=620, kind="flt", font="fig", t=t7_dest, ph=False, track=0.02, max_w=3700),
        dict(text=F.E_SRC, dy=5120, size=165, kind="flm", t=t7_dest + 0.3, track=0.05, max_w=3700),
    ]))
    bE = (X2 - 1980, E7 - 40, X2 + 1980, E7 + 5240)
    pools.append((X2, E7 + 1800, 3000, 2400, (255, 236, 210)))
    pools.append((X2, E7 + 4300, 3000, 1900, (255, 232, 204)))
    own_since("E", mark)
    del lot

    # ============================================================ G THE PAYOFF (line 8)
    mark = len(film.items)
    G = 0.0
    add(Type(X2, G, [
        dict(text=F.G_SUB, dy=660, size=440, kind="fl", t=L(8) - 0.05, wipe=True, track=0.04),
        dict(text=F.G_BIG, dy=1720, size=720, kind="flt", font="fig", t=t8_six, ph=True, max_w=3750),
        dict(text=F.G_REP, dy=2380, size=400, kind="fl", t=t8_rep - 0.1, wipe=True, track=0.04),
        dict(text=F.G_SRC, dy=2700, size=170, kind="flm", t=t8_rep + 0.25, track=0.05, max_w=3700),
        dict(text=F.G_FROM, dy=3420, size=300, kind="flm", t=t8_crore, wipe=True, track=0.05),
    ]))
    wrep = mw(F.G_REP, 400, "lab", 0.04)
    add(Mark("underline", X2, G + 2470, wrep + 120, 0, t8_rep + 0.25, dur=0.35, width=26, rgb=TURM))
    bG = (X2 - 1980, G - 40, X2 + 1980, G + 3560)
    pools.append((X2, G + 1800, 3000, 2300, (255, 238, 214)))
    own_since("G", mark)

    # ============================================================ F THE FIELD (line 9; true scale)
    mark = len(film.items)
    FX, FY = X2, 6200.0
    fld = add(Field(FX, FY, L(9) - 0.15, L(9) + 0.25, t9_forty - 0.1))
    fr = fld.rect()
    fo = fld.founders()
    xs = [p[0] for p in fo]
    fcx, fcy = (min(xs) + max(xs)) / 2, fo[0][1]
    flen = max(xs) - min(xs) + 2 * PR
    add(Mark("capsule", fcx, fcy, flen + 70, 2 * PR + 70, L(9) - 0.15, dur=0.3, width=9, rgb=TURM, min_px=2.2))
    add(Type(fcx, fcy, [
        dict(text=F.F_KEY, dy=-80, size=74, kind="ink", t=L(9) - 0.05, wipe=True, t_off=t9_seven + 0.2),
        dict(text=F.F_SEVEN, dy=150, size=74, kind="ink", t=L(9) + 0.1, wipe=True, t_off=t9_seven + 0.2),
    ], w=600))
    HX = fr.left() + 40
    wn = mw(F.F_N, 2400, "fig")
    add(Type(HX, fr.top(), [
        dict(text=F.F_N, dy=-1050, size=2400, kind="flt", font="fig", t=t9_forty, ph=True, align="left"),
        dict(text=F.F_N_SUB, dx=wn + 300, dy=-1900, size=1050, kind="fl", t=t9_forty + 0.2, align="left", wipe=True,
             track=0.03),
        dict(text=F.F_N_SUB2, dx=wn + 300, dy=-1050, size=780, kind="fl", t=t9_forty + 0.35, align="left",
             wipe=True, track=0.03),
        dict(text=F.F_KEY + F.DOT + F.F_SRC, dy=-320, size=640, kind="flm", t=t9_forty + 0.5, align="left", wipe=True,
             track=0.04, max_w=fr.width() - 80),
    ], w=fr.width()))
    assert HX + wn + 300 + mw(F.F_N_SUB, 1050, "lab", 0.03) < fr.right()
    bF = (fr.left() - 150, fr.top() - 3500, fr.right() + 150, fr.bottom() + 150)
    pools.append((FX, (bF[1] + bF[3]) / 2, 9000, 9000, (236, 220, 204)))
    own_since("F", mark)

    # ============================================================ H THE HONOUR (line 10)
    mark = len(film.items)
    H = 6700.0
    add(Type(X0, H, [
        dict(text=F.H_YEAR, dy=640, size=600, kind="flt", font="fig", t=max(t10_year - 0.05, L(10) + 0.3), ph=True),
        dict(text=F.H_NAME1, dy=1380, size=540, kind="fl", t=t10_jas - 0.1, wipe=True, track=0.03, max_w=3700),
        dict(text=F.H_NAME2, dy=1960, size=540, kind="fl", t=t10_pop - 0.3, wipe=True, track=0.03, max_w=3700),
        dict(text=F.H_SUB, dy=2390, size=250, kind="flm", t=t10_co, wipe=True, track=0.05, max_w=3700),
        dict(text=F.H_BIG, dy=3560, size=820, kind="flt", font="fig", t=t10_padma - 0.05, ph=True, max_w=3700),
        dict(text=F.H_SRC, dy=3900, size=175, kind="flm", t=t10_padma + 0.3, track=0.06),
    ]))
    wpad = min(mw(F.H_BIG, 820, "fig"), 3700)
    add(Mark("underline", X0, H + 3680, wpad + 160, 0, t10_padma + 0.3, dur=0.35, width=30, rgb=FLW))
    bH = (X0 - 1980, H - 40, X0 + 1980, H + 4560)
    pools.append((X0, H + 2200, 3000, 2500, (255, 236, 210)))
    own_since("H", mark)

    # ============================================================ I THE LESSON (line 11)
    mark = len(film.items)
    I = 0.0
    add(Type(X0, I, [
        dict(text=F.I_HEAD, dy=420, size=280, kind="flm", t=L(11) - 0.1, wipe=True, track=0.1),
        dict(text=F.I_T1, dy=1180, size=560, kind="fl", t=t11_tiny - 0.1, wipe=True, track=0.02, max_w=3700),
        dict(text=F.I_T2, dy=1900, size=680, kind="flt", t=t11_scale - 0.15, wipe=True, track=0.02, max_w=3700),
        dict(text=F.I_T3, dy=2620, size=500, kind="fl", t=t11_strict - 0.1, wipe=True, track=0.02, max_w=3700),
        dict(text=F.I_T4, dy=3260, size=500, kind="fl", t=t11_shared - 0.1, wipe=True, track=0.02, max_w=3700),
        dict(text=F.I_NOTE, dy=3800, size=200, kind="flm", t=E(11) - 0.3, track=0.08),
    ]))
    wsc = min(mw(F.I_T2, 680, "lab", 0.02), 3700)
    add(Mark("underline", X0, I + 2010, wsc + 140, 0, t11_scale + 0.25, dur=0.35, width=28, rgb=TURM))
    bI = (X0 - 1980, I - 40, X0 + 1980, I + 3960)
    pools.append((X0, I + 2000, 3000, 2500, (255, 238, 214)))
    own_since("I", mark)

    board = Floor()
    film.items[film.items.index(film.board)] = board
    film.board = board
    add(Sun(pools))

    # ============================================================ camera
    lightA = mid(bA)
    frame(0.0, *bA, rot=-0.10, light=lightA)
    frame(t1_seven, *sh(bA, 0.0, 20.0), rot=-0.06, k=1.01, light=lightA)
    frame(E(1) + 0.05, *sh(bA, 0.0, 45.0), rot=-0.03, k=1.02, light=lightA)
    frame(L(2) + 0.4, *bB, rot=0.06, light=mid(bB))
    frame(E(2) + 0.05, *sh(bB, 0.0, 25.0), rot=0.03, k=1.012, light=mid(bB))
    frame(L(3) + 0.35, *bC3, rot=-0.05, light=mid(bC3))
    frame(E(3) + 0.05, *sh(bC3, 0.0, 15.0), rot=-0.03, k=1.008, light=mid(bC3))
    frame(L(4) + 0.4, *bC, rot=0.04, light=mid(bC))
    frame(E(4) + 0.05, *sh(bC, 0.0, 20.0), rot=0.02, k=1.008, light=mid(bC))
    frame(L(5) + 0.4, *bD5, rot=-0.05, light=mid(bD5))
    frame(E(5) + 0.05, *sh(bD5, 0.0, 15.0), rot=-0.03, k=1.01, light=mid(bD5))
    frame(L(6) + 0.35, *bD6, rot=0.05, light=mid(bD6))
    frame(E(6) + 0.05, *sh(bD6, 0.0, 15.0), rot=0.03, k=1.01, light=mid(bD6))
    frame(L(7) + 0.35, *bE, rot=-0.04, light=mid(bE))
    frame(E(7) + 0.05, *sh(bE, 0.0, 20.0), rot=-0.02, k=1.01, light=mid(bE))
    frame(L(8) + 0.4, *bG, rot=0.04, light=mid(bG))
    frame(E(8) + 0.02, *sh(bG, 0.0, 15.0), rot=0.03, k=1.01, light=mid(bG))
    # the push into the seven, the rise over the field
    s7 = (fcx - 520, fcy - 300, fcx + 520, fcy + 460)
    frame(L(9) + 0.1, *s7, rot=-0.08, zmax=3.4, light=(fcx, fcy), strength=0.2)
    frame(L(9) + 0.42, *s7, rot=-0.06, zmax=3.4, k=0.94, light=(fcx, fcy), strength=0.2)
    frame(t9_forty - 0.06, *bF, rot=0.02, k=1.0, light=mid(bF), strength=0.12)
    frame(E(9) - 0.12, *sh(bF, 0.0, 60.0), rot=0.03, k=1.012, light=mid(bF), strength=0.12)
    frame(L(10) + 0.3, *bH, rot=-0.05, light=mid(bH))
    frame(E(10) + 0.05, *sh(bH, 0.0, 25.0), rot=-0.03, k=1.012, light=mid(bH))
    frame(L(11) + 0.4, *bI, rot=0.04, light=mid(bI))
    t_go = E(11) + 0.08
    frame(t_go, *sh(bI, 0.0, 25.0), rot=0.02, k=1.012, light=mid(bI))
    t_A = E(12) + 0.15
    frame(t_A, *bA, rot=-0.10, light=lightA)
    # away windows: a cluster is hidden until the camera comes, and fades once it has gone
    leave = dict(A=[(L(2) + 0.1, L(12) + 0.2)],
                 B=[(-10.0, L(2) - 0.35), (L(3) + 0.15, None)],
                 C=[(-10.0, L(3) - 0.35), (L(5) + 0.15, None)],
                 D=[(-10.0, L(5) - 0.35), (L(7) + 0.15, None)],
                 E=[(-10.0, L(7) - 0.35), (L(8) + 0.15, None)],
                 G=[(-10.0, L(8) - 0.35), (L(9) - 0.38, None)],
                 F=[(-10.0, L(9) - 0.15), (L(10) + 0.05, None)],
                 H=[(-10.0, L(10) - 0.45), (L(11) + 0.15, None)],
                 I=[(-10.0, L(11) - 0.35), (t_A - 0.5, None)])
    for key, items in owners.items():
        for it in items:
            it.away = leave[key]

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [m / 30 for m in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert E(12) - 0.4 < t_A < hold[0] - 0.1, ("no room for the loop", E(12), t_A, hold[0])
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
    film.cue("impact", t1_eighty + 0.02, 0.08)
    film.cue("stamp", t3_four + 0.02, 0.18)
    film.cue("stamp", t4_six + 0.02, 0.2)
    film.cue("stamp", t8_six + 0.02, 0.24)
    film.cue("impact", t9_forty + 0.02, 0.1)
    film.cue("stamp", t10_padma + 0.02, 0.2)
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
    marks = [it for it in film.items if isinstance(it, Mark)]
    pours = []
    for it in film.items:
        if isinstance(it, Type):
            for r in it.rows:
                if r.get("t") is not None and r.get("wipe") and r.get("kind", "fl") in ON_FLOOR and r["t"] > 0.2:
                    pours.append((r["t"], r.get("wdur", 0.32), r["size"]))
    film._sound = dict(sections=(L(2), L(5), L(8), L(11)), t_A=t_A,
                       marks=[(m.t_in, m.dur, getattr(m, "t_back", None), m.kind) for m in marks],
                       pours=pours, packets=tdrop, roll=(t6_only - 0.05, t6_pres - 0.1),
                       crumble=t7_dest - 0.05, field=(L(9) + 0.25, t9_forty), bells=[t9_forty + 0.05],
                       subs=(t1_eighty + 0.02, t4_six + 0.02, t8_six + 0.02, t9_forty + 0.02, t10_padma + 0.02),
                       seven=[t1_seven - 0.05 + 0.07 * q for q in range(F.N_WOMEN)])
    film._hits = dict(t0=0.0, l1=E(1) - 0.05, l2=E(2) - 0.05, l3=E(3) - 0.05, l4=E(4) - 0.05, l5=E(5) - 0.05,
                      l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.05, l9a=L(9) + 0.3, l9b=(L(9) + t9_forty) / 2, l9c=t9_forty + 0.1, l9=E(9) - 0.05,
                      l10=E(10) - 0.05, l11=E(11) - 0.05, glide=(t_go + t_A) / 2, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
