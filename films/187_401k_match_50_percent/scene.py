"""187: IS A 401(K) MATCH WORTH IT? A 50% RETURN BEFORE ANY GROWTH.  Vertical Short (1080x1920) on this film's own
world, THE LOCKER ROOM AFTER THE SHIFT: a towering wall of steel box lockers seen straight on, petrol-blue enamel,
louvres, brass card frames, latches and hasps, warm pools from caged bulkhead lamps over each cluster and cool dark
between. Big words are sign-painted across the doors in cream enamel (the door seams and louvres show through the
paint); the employer's match is safety yellow; small print is on white paper notices held by round magnets; brass
padlocks are vesting; red paper tags mark what is missed. No logo, no employer, no company. Every figure comes from
facts.py and lands whole on its spoken word (before it: the sign painter's dashed layout box; never a rolling number).

  TRUE SCALE  one locker door = $100: the example's 6% of $60,000 is 36 doors painted cream (a 6 x 6 block); the 50%
              match is 18 doors painted yellow directly below (6 x 3): exactly half. The $1 / +50c doors (6 and 3) and
              the last line's strip (18 doors, six go dark: $600) use the same rule.
  Layout (x right, y down, world px; door seams every 560): left column x -4480..-1120, right x 1120..4480.
      A  HOOK      left, top:    IS A 401(K) MATCH WORTH IT? / 50% / the notice / $1 +50c / CAP: 6% OF PAY    1, 2, 3
      B  EXAMPLE   left, middle: $60,000 pay: 36 cream doors ($3,600) over 18 yellow doors (+$1,800)         4, 5
      C  PLANS     left, bottom: maximum promised match bars 3.0% / 4.0% / 4.7% of pay                        6
      D  1 IN 5    right, bottom: EARNING $150,000+: five doors, one red-tagged; ROUGHLY 20%                   7
      E  VESTING   right, middle: VESTED = YOURS, padlocks; a bank of 100 small lockers (49 open, 51 locked)    8, 9, 10
      F  LESSON    right, top:   CHECK YOUR PLAN; 18 yellow doors, six go dark ($600 of match left)            11, 12
Camera: A (frame 0) -> down to B -> down to C -> across to D -> up to E -> up to F -> across to A; the last 0.5 s
holds A's frame-0 key frame by frame (handheld wobble cancelled), so the last frame is the first.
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
BG = (8, 16, 20)
CREAM = (240, 230, 206)
YEL = (247, 196, 42)
INKP = (18, 48, 60)                # petrol ink painted on cream / yellow doors
CORAL = (244, 104, 80)             # red-tag type on the dark doors (lighter than the tags, to read)
RED = (206, 46, 36)                # paper tags
BRASS, BRASS_L, BRASS_D = (196, 154, 74), (238, 206, 132), (120, 86, 34)
STEEL, STEEL_L, STEEL_D = (150, 156, 162), (226, 230, 234), (72, 78, 84)
PAPER = (244, 240, 230)
INK = (28, 30, 36)
INK_M = (88, 92, 100)
DIM = (4, 10, 14)
P, PS = BOARD.P, BOARD.PS
XL, XR = BOARD.XL, BOARD.XR
CW = 6 * P
X0L, X1L = XL - CW / 2, XL + CW / 2
X0R, X1R = XR - CW / 2, XR + CW / 2

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
SMALL_RECT = None                  # E's bank of small lockers (set in build_film)


# ------------------------------------------------------------------ font metrics and drawing helpers
_TF = {}


def tf(font):
    if font not in _TF:
        _TF[font] = skia.Typeface.MakeFromFile(str(HERE / "fonts" / f"{font}.ttf"))
    return _TF[font]


def mw(text, size, font, track=0.0):
    f = skia.Font(tf(font), size)
    return sum(f.getWidths(f.textToGlyphs(text))) + track * size * max(0, len(text) - 1)


CAP = {}


def cap(font):
    if font not in CAP:
        f = skia.Font(tf(font), 1000)
        CAP[font] = abs(f.getMetrics().fCapHeight) / 1000 or 0.7
    return CAP[font]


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
    v = math.sin(seed * 12.9898 + k * 78.233) * 43758.5453
    return 2 * (v - math.floor(v)) - 1


def pad_px(res):
    return 2.5 / max(1e-6, res.screen_scale)


def round_shadow(c, res, x, y, rx, ry, a):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col((0, 0, 0)), skia.BlendMode.kSrcIn))
    c.drawImageRect(tex(res, "shadow", 128), skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), SAMPLING, p)


def soft_shadow(c, res, r, a, dx=18.0, dy=34.0, grow=0.05):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col((0, 0, 0)), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow + 30
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOffset(dx, dy).makeOutset(g * 0.6, g), SAMPLING, p)


def modulate(c, res, name, full, rect, tw_, ox=0.0, oy=0.0):
    """Multiply what is already in the current layer by a texture (alpha kept): the door relief under the paint.
    The tiles go into a layer of their own first (overlaps would multiply twice and show the seams)."""
    m = skia.Paint()
    m.setBlendMode(skia.BlendMode.kModulate)
    c.save()
    c.clipRect(rect)
    c.saveLayer(rect, m)
    tile_rect(c, tex(res, name, full), rect, tw_, None, ox=ox, oy=oy, pad=pad_px(res))
    c.restore()
    c.restore()


def wall_relief(c, res, rect, soft=True):
    """Multiply the current layer by the relief of whatever lockers are under rect (the big doors, or E's bank)."""
    if SMALL_RECT is not None and skia.Rect.Intersects(rect, SMALL_RECT):
        c.save()
        c.clipRect(SMALL_RECT, skia.ClipOp.kDifference)
        modulate(c, res, "plum" if soft else "lum", BOARD.WALL_TEX, rect, BOARD.WALL_TILE)
        c.restore()
        r = skia.Rect(rect.left(), rect.top(), rect.right(), rect.bottom())
        if r.intersect(SMALL_RECT):
            modulate(c, res, "slum", BOARD.SMALL_TEX, r, BOARD.SMALL_TILE, ox=SMALL_RECT.left(),
                     oy=SMALL_RECT.top())
    else:
        modulate(c, res, "plum" if soft else "lum", BOARD.WALL_TEX, rect, BOARD.WALL_TILE)


class It(Item):
    """Item with AWAY windows: away = [(t_leave, t_back), ...]: hidden from t_leave (a 0.3 s fade) until t_back (a
    0.35 s fade back in; None = for good)."""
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
            elif t1 is not None and t1 <= t < t1 + 0.35:
                k *= ramp(t, t1, 0.35)
        return k

    def visible(self, t):
        for t0, t1 in self._wins():
            if t0 + 0.32 <= t < (t1 if t1 is not None else 1e9):
                return False
        return t >= self.t_in - 0.01 and (self.t_out is None or t < self.t_out + 0.35)

    def appear(self, t, dur=0.25):
        return 1.0 if self.t_in <= -1.0 else ramp(t, self.t_in, dur)


# ------------------------------------------------------------------ the wall, the light
class Wall(Item):
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        draw_wall(c, res, res.view)


def draw_wall(c, res, v):
    c.drawRect(v, paint(BG, 1.0))
    c.save()
    c.clipRect(v)
    if SMALL_RECT is not None and skia.Rect.Intersects(v, SMALL_RECT):
        c.save()
        c.clipRect(SMALL_RECT, skia.ClipOp.kDifference)
        tile_rect(c, tex(res, "wall", BOARD.WALL_TEX), v, BOARD.WALL_TILE, None, pad=pad_px(res))
        c.restore()
        c.save()
        c.clipRect(SMALL_RECT)
        tile_rect(c, tex(res, "small", BOARD.SMALL_TEX), SMALL_RECT, BOARD.SMALL_TILE, None, ox=SMALL_RECT.left(),
                  oy=SMALL_RECT.top(), pad=pad_px(res))
        c.restore()
        fr = SMALL_RECT.makeOutset(6, 6)                  # the bank's own steel frame
        c.drawRect(fr, paint((10, 14, 16), 1.0, stroke=22))
    else:
        tile_rect(c, tex(res, "wall", BOARD.WALL_TEX), v, BOARD.WALL_TILE, None, pad=pad_px(res))
    c.restore()


class Light(Item):
    """The caged bulkhead lamps: warm pools over the clusters, cool dark between (multiplied over everything on the
    wall), and a faint warm bloom at each lamp."""
    z = 80

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools                                   # (x, y, rx, ry, strength)

    def draw(self, c, res, t):
        v = res.view
        mp = skia.Paint()
        mp.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, mp)
        c.drawRect(v, paint((70, 86, 104), 1.0))
        for (x, y, rx, ry, k) in self.pools:
            m = skia.Matrix()
            m.setScaleTranslate(rx, ry, x, y)
            g = skia.GradientShader.MakeRadial(skia.Point(0, 0), 1.0,
                                               [col((255, 238, 212), int(255 * k)), col((252, 232, 204), int(230 * k)),
                                                col((226, 220, 214), int(120 * k)), col((200, 206, 214), 0)],
                                               [0.0, 0.42, 0.75, 1.0], skia.TileMode.kClamp, 0, m)
            p = skia.Paint(AntiAlias=True)
            p.setShader(g)
            c.drawRect(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), p)
        c.restore()
        sp = skia.Paint(AntiAlias=True)
        for (x, y, rx, ry, k) in self.pools:                 # bloom near the lamp, above the cluster's centre
            ly = y - ry * 0.55
            p = rad(x, ly, rx * 0.9, [(255, 196, 130, int(26 * k)), (255, 190, 120, 0)])
            p.setBlendMode(skia.BlendMode.kPlus)
            c.drawRect(skia.Rect.MakeLTRB(x - rx, ly - rx, x + rx, ly + rx), p)


# ------------------------------------------------------------------ sign-painted type
def _text_rect(text, size, font, x, y, track, align):
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    return skia.Rect.MakeLTRB(x0 - size * 0.1, y - cap(font) * size - size * 0.16, x0 + w + size * 0.1,
                              y + size * 0.2), x0, w


def _perim(r, s):
    w, h = r.width(), r.height()
    s = s % (2 * (w + h))
    if s < w:
        return r.left() + s, r.top()
    s -= w
    if s < h:
        return r.right(), r.top() + s
    s -= h
    if s < w:
        return r.right() - s, r.bottom()
    s -= w
    return r.left(), r.bottom() - s


def dashed_box(c, rr, width, rgb, a, dash, gap):
    pth = skia.Path()
    per = 2 * (rr.width() + rr.height())
    n = max(4, int(per / (dash + gap)))
    step = per / n
    for k in range(n):
        s0, s1 = k * step, k * step + step * dash / (dash + gap)
        pts = [_perim(rr, s0), _perim(rr, (s0 + s1) / 2), _perim(rr, s1)]
        pth.moveTo(*pts[0])
        pth.lineTo(*pts[1])
        pth.lineTo(*pts[2])
    c.drawPath(pth, paint(rgb, a, stroke=width))


def draw_row(c, res, row, a, t):
    """One painted row. t (lands): before it nothing (or ph: the sign painter's dashed layout box, from ph_t); never a
    rolling number. wipe: brushed on from the left (figures whole words at a time); no wipe: lands whole, a hair
    large, settling. t_off fades a row out (back: fades it back in)."""
    text, size = row["text"], row["size"]
    font = row.get("font", "sign")
    track = row.get("track", 0.02)
    align = row.get("align", "center")
    x, y = row["x"], row["y"]
    rgb = row.get("rgb", CREAM)
    tl = row.get("t")
    back = row.get("back")
    if row.get("t_off") is not None and t >= row["t_off"] + 0.3 and (back is None or t < back):
        return
    r, x0, w = _text_rect(text, size, font, x, y, track, align)
    ch = cap(font) * size
    if tl is not None and t < tl:
        if row.get("ph") and (row.get("ph_t") is None or t >= row["ph_t"]):
            pa = ramp(t, row["ph_t"], 0.2) if row.get("ph_t") is not None else 1.0
            rr = skia.Rect.MakeLTRB(x0 - size * 0.06, y - ch - size * 0.08, x0 + w + size * 0.06, y + size * 0.08)
            dashed_box(c, rr, max(10.0, size * 0.028), row.get("ph_rgb", rgb), a * pa * 0.55, size * 0.14,
                       size * 0.10)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.12))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.25) if (back is None or t < back) else ramp(t, back, 0.35)
    aa = a * u * row.get("alpha", 1.0)
    if aa <= 0.01:
        return
    c.save()
    wipe = row.get("wipe") and tl is not None and t < tl + row.get("wdur", 0.3)
    if wipe:
        k = ease_in_out(ramp(t, tl, row.get("wdur", 0.3)))
        if any(chh.isdigit() for chh in text):            # figures: whole words at a time, never part of a number
            words = text.split(" ")
            ends, acc = [], ""
            for i_, wd in enumerate(words):
                acc = wd if i_ == 0 else acc + " " + wd
                ends.append(mw(acc, size, font, track))
            nshow = min(len(words), int(k * len(words)) + 1)
            xe = x0 + ends[nshow - 1] + size * 0.2
        else:
            xe = x0 - size * 0.2 + (w + size * 0.6) * k
        c.clipRect(skia.Rect.MakeLTRB(r.left() - 10, r.top() - 10, xe, r.bottom() + 10))
        aa = a * row.get("alpha", 1.0)
    elif tl is not None and t < tl + 0.2:                  # landed: a hair large, settling
        k = 1.0 + 0.05 * (1 - ramp(t, tl, 0.2))
        cy_ = y - ch / 2
        cx_ = x0 + w / 2
        c.translate(cx_, cy_)
        c.scale(k, k)
        c.translate(-cx_, -cy_)
    dtext(c, res, text, x, y, size, font, paint(rgb, aa), track, align)
    c.restore()


class Sign(It):
    """Rows of sign paint on the doors (x, y absolute per row; y = baseline): the door relief shows through."""
    z = 30

    def __init__(self, rows, t_in=-5.0, t_out=None, z=None, relief=True):
        super().__init__(t_in, t_out, z, False)
        self.rows, self.relief = list(rows), relief
        rs = [_text_rect(r["text"], r["size"], r.get("font", "sign"), r["x"], r["y"], r.get("track", 0.02),
                         r.get("align", "center"))[0] for r in self.rows]
        self.rect = skia.Rect.MakeLTRB(min(q.left() for q in rs) - 60, min(q.top() for q in rs) - 60,
                                       max(q.right() for q in rs) + 60, max(q.bottom() for q in rs) + 60)

    def bounds(self, res):
        return self.rect.makeOutset(100, 100)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        c.saveLayer(self.rect, None)
        for row in self.rows:
            draw_row(c, res, row, a, t)
        if self.relief:
            wall_relief(c, res, self.rect, soft=True)
        c.restore()


# ------------------------------------------------------------------ doors repainted, padlocks, tags, notices
def door_face(x0, y0, pitch=P, inset=9.0):
    return skia.Rect.MakeLTRB(x0 + inset, y0 + inset, x0 + pitch - inset, y0 + pitch - inset)


class Doors(It):
    """Doors repainted one after another: cells = [(x0, y0, t), ...] (door top-left corners on the grid), each
    painted from the bottom up in 0.16 s (a roller). gone = {i: t}: that door's paint lifts off (back to bare
    enamel) and a red dashed outline marks it."""
    z = 12

    def __init__(self, cells, rgb, pitch=P, gone=None, t_out=None, away=None):
        super().__init__(min(t for _, _, t in cells) - 0.02, t_out, None, False)
        self.cells, self.rgb, self.pitch, self.gone = cells, rgb, pitch, gone or {}
        self.away = away
        xs = [x for x, _, _ in cells]
        ys = [y for _, y, _ in cells]
        self.rect = skia.Rect.MakeLTRB(min(xs), min(ys), max(xs) + pitch, max(ys) + pitch)

    def bounds(self, res):
        return self.rect.makeOutset(80, 80)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        c.saveLayer(self.rect, None)
        for i, (x0, y0, t0) in enumerate(self.cells):
            if t < t0:
                continue
            k = ease_out_cubic(ramp(t, t0, 0.16))
            f = door_face(x0, y0, self.pitch)
            g = self.gone.get(i)
            ka = 1.0 if g is None else 1 - ramp(t, g, 0.22)
            if ka <= 0.01:
                continue
            r = skia.Rect.MakeLTRB(f.left(), f.bottom() - f.height() * k, f.right(), f.bottom())
            c.drawRect(r, paint(self.rgb, a * ka))
        wall_relief(c, res, self.rect, soft=False)
        c.restore()
        for i, g in self.gone.items():                       # red dashed outline where the paint lifted
            if t >= g:
                x0, y0, _ = self.cells[i]
                f = door_face(x0, y0, self.pitch).makeInset(26, 26)
                dashed_box(c, f, 16.0, CORAL, 0.9 * a * ramp(t, g + 0.1, 0.2), 60.0, 40.0)


def draw_padlock(c, x, y, s, k, a, swing=0.0):
    """A brass padlock hanging from a hasp eye at (x, y), body width s. k = 0 open (shackle up, one leg out) .. 1
    shut. swing in degrees."""
    c.save()
    c.translate(x, y)
    c.rotate(swing)
    bw, bh = s, s * 0.84
    by = s * 0.16
    lift = (1 - k) * s * 0.34
    leg = s * 0.27
    sw = s * 0.13
    pth = skia.Path()
    pth.moveTo(-leg, by + 2)
    pth.lineTo(-leg, -s * 0.12 - lift)
    pth.arcTo(skia.Rect.MakeLTRB(-leg, -s * 0.12 - lift - leg, leg, -s * 0.12 - lift + leg), 180, 180, False)
    pth.lineTo(leg, by + 2 - (1 - k) * s * 0.0 - (lift if k < 1 else 0))
    c.drawPath(pth, paint((0, 0, 0), 0.35 * a, stroke=sw, blur=s * 0.05))
    c.drawPath(pth, paint(STEEL, a, stroke=sw))
    c.drawPath(pth, paint(STEEL_L, 0.6 * a, stroke=sw * 0.35))
    body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-bw / 2, by, bw / 2, by + bh), s * 0.16, s * 0.16)
    c.drawRRect(body.makeOffset(s * 0.05, s * 0.07), paint((0, 0, 0), 0.4 * a, blur=s * 0.08))
    bp = lin(-bw / 2, by, bw / 2, by + bh, [BRASS_L, BRASS, BRASS_D], [0.0, 0.45, 1.0])
    bp.setAlphaf(a)
    c.drawRRect(body, bp)
    c.drawRRect(body, paint(BRASS_D, 0.8 * a, stroke=s * 0.03))
    c.drawCircle(0, by + bh * 0.52, s * 0.09, paint((40, 28, 10), a))
    c.drawRect(skia.Rect.MakeLTRB(-s * 0.03, by + bh * 0.52, s * 0.03, by + bh * 0.78), paint((40, 28, 10), a))
    c.restore()


def hasp_big(x0, y0):
    """The hasp eye of a big door whose top-left grid corner is (x0, y0) (make_board's geometry)."""
    return x0 + P - 9 - 74, y0 + P / 2 + 20 + 75 + 30


def hasp_small(x0, y0):
    return x0 + PS - 9 - 52, y0 + PS / 2 + 30 + 40 + 30


class Padlocks(It):
    """Padlocks snapping shut on hasps: locks = [(x, y, t), ...]; each drops in (open shackle) and clicks shut."""
    z = 40

    def __init__(self, locks, s=100.0, t_out=None, away=None):
        super().__init__(min(t for _, _, t in locks) - 0.3, t_out, None, True)
        self.locks, self.s, self.away = locks, s, away
        xs = [x for x, _, _ in locks]
        ys = [y for _, y, _ in locks]
        self.rect = skia.Rect.MakeLTRB(min(xs) - s, min(ys) - s, max(xs) + s, max(ys) + 1.2 * s)

    def bounds(self, res):
        return self.rect.makeOutset(60, 60)

    def cues(self):
        return []

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0.01:
            return
        for i, (x, y, t0) in enumerate(self.locks):
            if t < t0 - 0.22:
                continue
            a = a0 * ramp(t, t0 - 0.22, 0.1)
            k = ease_out_cubic(ramp(t, t0 - 0.02, 0.08))
            u = t - t0
            sw = 9.0 * math.exp(-max(0.0, u) * 5) * math.sin(max(0.0, u) * 18) if u > 0 else 0.0
            dy = -self.s * 0.25 * (1 - ease_out_cubic(ramp(t, t0 - 0.22, 0.2)))
            draw_padlock(c, x, y + dy, self.s, k, a, sw + 2.0 * jit(7, i))


def draw_tag(c, res, x, y, w, h, rows, a, rot=0.0, rgb=RED, string=True):
    """A paper tag hanging on a string from (x, y): the tag's top centre sits 0.35 h below."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    ty = h * 0.35
    if string:
        c.drawLine(0, 0, 0, ty + h * 0.08, paint((236, 228, 210), a, stroke=max(4.0, w * 0.018)))
    pth = skia.Path()
    ch = min(w, h) * 0.18
    pth.moveTo(-w / 2 + ch, ty)
    pth.lineTo(w / 2 - ch, ty)
    pth.lineTo(w / 2, ty + ch)
    pth.lineTo(w / 2, ty + h)
    pth.lineTo(-w / 2, ty + h)
    pth.lineTo(-w / 2, ty + ch)
    pth.close()
    c.save()
    c.translate(w * 0.04, h * 0.05)
    c.drawPath(pth, paint((0, 0, 0), 0.35 * a, blur=w * 0.04))
    c.restore()
    c.drawPath(pth, paint(rgb, a))
    c.drawPath(pth, paint(mix(rgb, (0, 0, 0), 0.3), 0.6 * a, stroke=max(3.0, w * 0.012)))
    c.drawCircle(0, ty + h * 0.11, h * 0.045, paint((236, 228, 210), a))
    c.drawCircle(0, ty + h * 0.11, h * 0.028, paint((60, 20, 16), a))
    for (text, dy, size, font) in rows:
        dtext(c, res, text, 0, ty + dy, size, font, paint((250, 244, 232), a), 0.02, "center")
    c.restore()


class Notice(It):
    """A white paper notice held on the steel by two round magnets; rows = [(text, dy, size, font, rgb, t)]; it
    slaps on at t_in (a hair large, its shadow settling)."""
    z = 60

    def __init__(self, x, y, w, h, rows, t_in=-5.0, rot=0.0, magnet=(196, 44, 38), t_out=None, away=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.w, self.h, self.rows, self.rot, self.mag = x, y, w, h, rows, rot, magnet
        self.away = away

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 200, self.y - self.h / 2 - 200, self.w + 400, self.h + 400)

    def cues(self):
        return [("pop", self.t_in + 0.02, 0.18, {})] if self.t_in > 0.2 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.12)
        if a <= 0.01:
            return
        k = 1.0 + 0.04 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.22))) if self.t_in > -1 else 1.0
        c.save()
        c.translate(self.x, self.y)
        c.rotate(self.rot)
        c.scale(k, k)
        r = skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2)
        soft_shadow(c, res, r, 0.55 * a, dx=16 * k, dy=30 * k)
        c.saveLayer(r, None)
        c.drawRect(r, paint(PAPER, a))
        modulate(c, res, "paper", 512, r, 900.0, ox=self.x, oy=self.y)
        c.restore()
        c.drawRect(r.makeInset(2, 2), paint((200, 194, 180), 0.5 * a, stroke=4))
        for (text, dy, size, font, rgb, tr) in self.rows:
            if tr is not None and t < tr:
                continue
            aa = a * (1.0 if tr is None else ramp(t, tr, 0.12))
            dtext(c, res, text, 0, -self.h / 2 + dy, size, font, paint(rgb, aa), 0.01, "center")
        for mx in (-self.w / 2 + 110, self.w / 2 - 110):    # the magnets
            my = -self.h / 2 + 40
            round_shadow(c, res, mx + 14, my + 22, 96, 90, 0.5 * a)
            c.drawCircle(mx, my, 62, rad(mx - 18, my - 22, 80, [mix(self.mag, (255, 255, 255), 0.35), self.mag,
                                                                 mix(self.mag, (0, 0, 0), 0.45)], [0, 0.55, 1]))
            c.drawCircle(mx - 18, my - 22, 16, paint((255, 255, 255), 0.35 * a))
        c.restore()


class Tick(It):
    """A painted tick (yellow), brushed on."""
    z = 35

    def __init__(self, x, y, s, t, rgb=YEL, width=54.0):
        super().__init__(t, None, None, True)
        self.x, self.y, self.s, self.rgb, self.w = x, y, s, rgb, width

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s, self.y - self.s, 2 * self.s, 2 * self.s)

    def cues(self):
        return [("pencil", self.t_in, 0.14, {"dur": 0.25})] if self.t_in > 0.2 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        k = ease_out_cubic(ramp(t, self.t_in, 0.22))
        if k <= 0 or a <= 0.01:
            return
        s = self.s
        pts = [(self.x - 0.42 * s, self.y + 0.02 * s), (self.x - 0.1 * s, self.y + 0.34 * s),
               (self.x + 0.48 * s, self.y - 0.38 * s)]
        l1 = math.dist(pts[0], pts[1])
        l2 = math.dist(pts[1], pts[2])
        d = k * (l1 + l2)
        pth = skia.Path()
        pth.moveTo(*pts[0])
        if d <= l1:
            u = d / l1
            pth.lineTo(pts[0][0] + (pts[1][0] - pts[0][0]) * u, pts[0][1] + (pts[1][1] - pts[0][1]) * u)
        else:
            u = (d - l1) / l2
            pth.lineTo(*pts[1])
            pth.lineTo(pts[1][0] + (pts[2][0] - pts[1][0]) * u, pts[1][1] + (pts[2][1] - pts[1][1]) * u)
        c.drawPath(pth, paint(self.rgb, a, stroke=self.w))


class Bars(It):
    """C's painted bars from 0%: bars = [dict(y, value, t, label_fmt)]; one door width = 1 point of pay. Each bar is
    rolled on in 0.35 s; its value is painted only once the bar has landed."""
    z = 25

    def __init__(self, x0, bars, h=300.0, unit=P, t_in=-5.0, size=330.0):
        super().__init__(t_in, None, None, False)
        self.x0, self.bars, self.h, self.unit, self.size = x0, bars, h, unit, size
        ys = [b["y"] for b in bars]
        self.rect = skia.Rect.MakeLTRB(x0 - 40, min(ys) - 80, x0 + 6 * unit + 40, max(ys) + h + 80)

    def bounds(self, res):
        return self.rect.makeOutset(100, 100)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        c.saveLayer(self.rect, None)
        for b in self.bars:
            if t < b["t"]:
                continue
            k = ease_in_out(ramp(t, b["t"], 0.35))
            wv = b["value"] * self.unit * k
            r = skia.Rect.MakeLTRB(self.x0, b["y"], self.x0 + wv, b["y"] + self.h)
            c.drawRect(r, paint(b.get("rgb", YEL), a))
        wall_relief(c, res, self.rect, soft=True)
        c.restore()
        for b in self.bars:                                   # the values, whole, once the bar has landed
            tl = b["t"] + 0.35
            if t < tl:
                continue
            aa = a * ease_out_cubic(ramp(t, tl, 0.12))
            x = self.x0 + b["value"] * self.unit + 70
            y = b["y"] + self.h / 2 + cap("sign") * self.size / 2
            dtext(c, res, b["fmt"], x, y, self.size, "sign", paint(b.get("vrgb", CREAM), aa), 0.02, "left")


class SmallBank(It):
    """E's bank of 100 small lockers = 100 plans with a match: opens[i] = t (the door swings open), locks[i] = t (a
    padlock snaps shut), tags[i] = t (a red tag drops onto the lock)."""
    z = 14

    def __init__(self, rect, opens, locks, tags):
        super().__init__(min(opens.values()) - 0.05, None, None, True)
        self.r, self.opens, self.locks, self.tags = rect, opens, locks, tags

    def bounds(self, res):
        return self.r.makeOutset(120, 120)

    def cell(self, i):
        return self.r.left() + (i % 10) * PS, self.r.top() + (i // 10) * PS

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        for i, t0 in self.opens.items():
            if t < t0:
                continue
            x0, y0 = self.cell(i)
            f = door_face(x0, y0, PS)
            k = ease_out_cubic(ramp(t, t0, 0.2))
            ip = lin(0, f.top(), 0, f.bottom(), [(30, 30, 28), (70, 64, 54), (52, 48, 42)], [0.0, 0.55, 1.0])
            ip.setAlphaf(a * k)
            c.drawRect(f, ip)                                                  # the inside, dimly lit
            c.drawRect(skia.Rect.MakeLTRB(f.left(), f.top(), f.right(), f.top() + 34), paint((0, 0, 0), 0.5 * a * k))
            sy = f.top() + f.height() * 0.42
            c.drawRect(skia.Rect.MakeLTRB(f.left() + 8, sy, f.right() - 8, sy + 16), paint((150, 140, 120), a * k))
            c.drawRect(skia.Rect.MakeLTRB(f.left() + 8, sy + 16, f.right() - 8, sy + 40), paint((0, 0, 0), 0.35 * a * k))
            dw = f.width() * (1 - 0.8 * k)                                    # the door, swung open on its hinge
            pth = skia.Path()
            pth.moveTo(f.left(), f.top())
            pth.lineTo(f.left() + dw, f.top() - 26 * k)
            pth.lineTo(f.left() + dw, f.bottom() + 26 * k)
            pth.lineTo(f.left(), f.bottom())
            pth.close()
            c.drawPath(pth, paint(mix((36, 86, 100), (58, 120, 136), k), a))
            c.drawLine(f.left() + dw, f.top() - 26 * k, f.left() + dw, f.bottom() + 26 * k,
                       paint((170, 210, 220), 0.9 * a * k, stroke=10))
            c.drawPath(pth, paint((12, 22, 26), 0.8 * a, stroke=5))
        for i, t0 in self.locks.items():
            if t < t0 - 0.2:
                continue
            x, y = hasp_small(*self.cell(i))
            x, y = x - 12, y - 22
            aa = a * ramp(t, t0 - 0.2, 0.08)
            kk = ease_out_cubic(ramp(t, t0 - 0.02, 0.08))
            u = max(0.0, t - t0)
            sw = 8.0 * math.exp(-u * 5) * math.sin(u * 18) if t > t0 else 0.0
            dy = -14 * (1 - ease_out_cubic(ramp(t, t0 - 0.2, 0.18)))
            draw_padlock(c, x, y + dy, 84.0, kk, aa, sw + 2.5 * jit(3, i))
            tt = self.tags.get(i)
            if tt is not None and t >= tt:
                ka = ease_out_cubic(ramp(t, tt, 0.18))
                draw_tag(c, res, x + 8, y + 86, 84, 108, [], a * ka, rot=8 + 6 * jit(5, i) - 20 * (1 - ka),
                         string=True)


# ------------------------------------------------------------------ the bands and the fixed lines
class Band(Item):
    """Bottom: from y down, the lockers in deep shade (opaque: nothing behind the captions). Top: a faint shade."""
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
            y0, y1 = math.ceil(Hh * (self.y + self.soft / 2)), math.floor(Hh * (self.y - self.soft / 2))
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
        else:
            y0, y1 = math.floor(Hh * (self.y - self.soft / 2)), math.ceil(Hh * (self.y + self.soft / 2))
            r = skia.Rect.MakeLTRB(0, y0, W, Hh)
        c.saveLayer(r, None)
        if not self.top:
            c.drawRect(r, paint(BG, 1.0))
            c.save()
            c.clipRect(r)
            c.setMatrix(m)
            draw_wall(c, res, res.view)
            c.restore()
            mp = paint((44, 52, 60), 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(r, mp)
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 30), (0, 0, 0, 80), (0, 0, 0, 130)], [0.0, 0.4, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(0, 6, 10, 90), (0, 6, 10, 0)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        mk.setAntiAlias(False)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1) - 2, W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, in light type on the shaded lockers."""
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
            dtext(c, res, s, x, y, fs, "labs", paint((236, 232, 222), 0.96), 0.02, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global SMALL_RECT
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.0, 1.0, 1.02), grain=0.014, glow=0.12, vignette=0.32,
                curve=0.10, dim=DIM)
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
        film.focus(t, lx, ly, radius or 0.9 * FH / z, strength)
        return z

    def S(text, x, y, size, t=None, rgb=CREAM, align="center", **kw):
        return dict(text=text, x=x, y=y, size=size, t=t, rgb=rgb, align=align, **kw)

    def crow(y_top, size, font="sign"):
        return y_top + cap(font) * size

    add(Wall())

    # ------------------------------------------------------------ word times
    w2 = dict(common=W(2, "common"), match=W(2, "match"), adds=W(2, "adds"), sav=W(2, "savings."))
    w3 = dict(fifty=W(3, "Fifty"), cents=W(3, "cents"), dollar=W(3, "dollar"), save=W(3, "save,"),
              capped=W(3, "capped"), six=W(3, "six"), pay=W(3, "pay."))
    w4 = dict(say=W(4, "Say"), earn=W(4, "earn"), sixty=W(4, "sixty"), put=W(4, "put"), six=W(4, "six"),
              pct=W(4, "percent:"), ts=W(4, "thirty-six"))
    w5 = dict(emp=W(5, "employer"), adds=W(5, "adds"), eight=W(5, "eighteen"), before=W(5, "before"),
              market=W(5, "market"), anything=W(5, "anything."))
    w6 = dict(plans=W(6, "plans,"), avg=W(6, "average"), prom=W(6, "promised"), four=W(6, "four"),
              seven=W(6, "seven"), pay=W(6, "pay."))
    w7 = dict(one=W(7, "one"), five=W(7, "five"), workers=W(7, "workers"), earning=W(7, "earning"),
              hundred=W(7, "hundred"), dont=W(7, "don't"), full=W(7, "full"), match=W(7, "match."))
    w8 = dict(match=W(8, "match"), only=W(8, "only"), yours=W(8, "yours"), vests=W(8, "vests."))
    w9 = dict(half=W(9, "half"), plans=W(9, "plans"), make=W(9, "make"), wait=W(9, "wait."))
    w10 = dict(some=W(10, "Some"), up=W(10, "up"), six=W(10, "six"), years=W(10, "years."))
    w11 = dict(find=W(11, "find"), match=W(11, "match"), vest=W(11, "vesting"), rules=W(11, "rules."))
    w12 = dict(know=W(12, "know"), saving=W(12, "saving"), below=W(12, "below"), cap=W(12, "cap"),
               leaves=W(12, "leaves"), table=W(12, "table."))

    # ============================================================ A  THE HOOK (frame 0; lines 1, 2, 3)
    yA0 = -7 * P                                                 # -3920
    q1_s = min(640.0, fit(F.A_Q1, CW - 40, "sign", 0.02))
    q2_s = min(900.0, fit(F.A_Q2, CW - 40, "sign", 0.02))
    y_q1 = crow(yA0, q1_s)
    y_q2 = y_q1 + 130 + cap("sign") * q2_s
    big_s = 2250.0
    y_big = y_q2 + 210 + cap("sign") * big_s
    t_qoff = L(3) + 0.05                                         # the question steps aside while the camera is lower
    t_back = w12["table"] + 0.05                                 # ... and is back for the glide home
    hookA = add(Sign([S(F.A_Q1, XL, y_q1, q1_s, t_off=t_qoff, back=t_back),
                      S(F.A_Q2, XL, y_q2, q2_s, t_off=t_qoff, back=t_back),
                      S(F.A_BIG, XL, y_big, big_s, rgb=YEL, track=0.01)]))
    on_s = min(250.0, fit(F.A_ON, CW - 60, "sign", 0.03))
    y_on = y_big + 190 + cap("sign") * on_s
    t_Aoff = L(12) - 0.2                                         # A's line-2/3 additions leave before the loop
    add(Sign([S(F.A_ON, XL, y_on, on_s, track=0.03)]))
    nA_rows, ny = [], 130.0
    for text, size, font, rgb in [(F.A_NOTE1, 170.0, "labb", INK), (F.A_NOTE1B, 170.0, "labb", INK),
                                  (F.A_NOTE2, 150.0, "lab", INK_M)]:
        ny += cap(font) * size
        nA_rows.append((text, ny, size, font, rgb, None))
        ny += 95
    nA_h = ny - 95 + 130
    nA_w = max(mw(r[0], r[2], r[3], 0.01) for r in nA_rows) + 300
    nA_y = y_on + 170 + nA_h / 2
    noticeA = add(Notice(XL, nA_y, nA_w, nA_h, nA_rows, t_in=w2["common"] - 0.1, rot=-0.8, t_out=t_Aoff))
    y_nA_b = nA_y + nA_h / 2
    # line 3: the rule, to scale: $1 = six cream doors, +50c = three yellow doors (half), then the cap
    ru_s = min(330.0, fit(F.A_RULE, CW, "sign", 0.02))
    y_ru = y_nA_b + 180 + cap("sign") * ru_s
    add(Sign([S(F.A_RULE, XL, y_ru, ru_s, t=L(3) - 0.05, wipe=True, wdur=0.4)], t_out=t_Aoff))
    rb0 = math.ceil((y_ru + 140) / P) * P                        # the blocks' top seam
    cr_cells = [(X0L + i * P, rb0 + j * P, L(3) + 0.05 + 0.04 * (i + 3 * j)) for j in range(2) for i in range(3)]
    ye_cells = [(X0L + (3 + i) * P, rb0 + P, w3["fifty"] - 0.1 + 0.05 * i) for i in range(3)]
    assert len(cr_cells) == 2 * len(ye_cells)                   # $1 : 50c = 6 doors : 3 doors
    add(Doors(cr_cells, CREAM, t_out=t_Aoff))
    add(Doors(ye_cells, YEL, t_out=t_Aoff))
    d1_s = 760.0
    add(Sign([S(F.A_RULE_L, X0L + 1.5 * P, rb0 + P + cap("sign") * d1_s / 2, d1_s, t=w3["dollar"] - 0.03,
                rgb=INKP, ph=True, ph_t=L(3) + 0.3),
              S(F.A_RULE_R, X0L + 4.5 * P, rb0 + 1.5 * P + cap("sign") * 380 / 2, 380.0, t=w3["fifty"] + 0.05,
                rgb=INKP)], t_out=t_Aoff, z=32))
    rb1 = rb0 + 2 * P
    cap_s = min(600.0, fit(F.A_CAP, CW - 200, "sign", 0.02))
    y_cap = rb1 + 170 + cap("sign") * cap_s
    add(Sign([S(F.A_CAP, XL, y_cap, cap_s, t=w3["six"] - 0.03, rgb=YEL, ph=True, ph_t=L(3) + 0.4, ph_rgb=CREAM)],
             t_out=t_Aoff))
    yA_end = y_cap + 120
    bA0 = (X0L - 60, yA0 - 110, X1L + 60, y_on + 110)           # frame 0: the question, 50% and its line
    bA2 = (X0L - 60, yA0 - 110, X1L + 60, y_nA_b + 100)
    bA3 = (X0L - 60, y_big - cap("sign") * big_s - 130, X1L + 60, yA_end + 60)

    # ============================================================ B  THE EXAMPLE, TO SCALE (lines 4, 5)
    yB0 = yA_end + 1800
    bh_s = min(500.0, fit(F.B_HEAD, CW - 40, "sign", 0.02))
    y_bh = crow(yB0, bh_s)
    bk_s = 230.0
    y_bk = y_bh + 120 + cap("sign") * bk_s
    add(Sign([S(F.B_HEAD, XL, y_bh, bh_s, t=L(4) - 0.35, wipe=True, wdur=0.35),
              S(F.B_KEY, XL, y_bk, bk_s, t=L(4) - 0.1, wipe=True, wdur=0.35, track=0.03)]))
    bb0 = math.ceil((y_bk + 150) / P) * P                        # the cream block's top seam
    t_r0 = W(4, "and")                                           # the 36 doors fill through "and put in six percent"
    t_rip = [t_r0 + (w4["ts"] - 0.15 - t_r0) * k / 35 for k in range(36)]
    you_cells = [(X0L + (k % 6) * P, bb0 + (k // 6) * P, t_rip[k]) for k in range(36)]
    assert len(you_cells) == F.N_YOU                             # 36 doors = $3,600 at $100 a door
    add(Doors(you_cells, CREAM))

    class Outline(It):
        """The painter's dashed layout line round a block of doors, until the doors are painted."""
        z = 11

        def __init__(self_, rect, t_in, t_out, rgb):
            super().__init__(t_in, t_out, None, False)
            self_.r, self_.rgb = rect, rgb

        def bounds(self_, res):
            return self_.r.makeOutset(100, 100)

        def draw(self_, c, res, t):
            a = self_.fade(t) * ramp(t, self_.t_in, 0.25)
            if a > 0.01:
                dashed_box(c, self_.r.makeInset(-14, -14), 22.0, self_.rgb, 0.7 * a, 90.0, 60.0)

    add(Outline(skia.Rect.MakeXYWH(X0L, bb0, CW, 6 * P), L(4) - 0.1, t_rip[-1] + 0.2, CREAM))
    yb_y0 = bb0 + 6 * P
    e_rip = [w5["adds"] - 0.05 + 0.025 * k for k in range(18)]
    emp_cells = [(X0L + (k % 6) * P, yb_y0 + (k // 6) * P, e_rip[k]) for k in range(18)]
    assert len(emp_cells) == F.N_EMP and 2 * len(emp_cells) == len(you_cells)   # exactly half
    add(Doors(emp_cells, YEL))
    add(Outline(skia.Rect.MakeXYWH(X0L, yb_y0, CW, 3 * P), L(4) + 0.3, e_rip[-1] + 0.2, YEL))
    yo_s = min(620.0, fit(F.B_YOU, CW - 400, "sign", 0.02))
    y_yo = bb0 + 330 + cap("sign") * yo_s
    yv_s = min(1500.0, fit(F.B_YOU_V, CW - 500, "sign", 0.01))
    y_yv = y_yo + 300 + cap("sign") * yv_s
    s1_s = 300.0
    y_s1 = y_yv + 290 + cap("sign") * s1_s
    add(Sign([S(F.B_YOU, XL, y_yo, yo_s, t=w4["put"] + 0.05, rgb=INKP, wipe=True, wdur=0.35),
              S(F.B_YOU_V, XL, y_yv, yv_s, t=w4["ts"] - 0.02, rgb=INKP, ph=True, ph_t=L(4) + 0.4, ph_rgb=CREAM),
              S(F.B_SUM1, XL, y_s1, s1_s, t=w4["ts"] + 0.35, rgb=INKP, wipe=True, wdur=0.35)], z=32))
    assert y_s1 + 100 < yb_y0
    em_s = min(520.0, fit(F.B_EMP, CW - 360, "sign", 0.02))
    y_em = yb_y0 + 190 + cap("sign") * em_s
    ev_s = min(860.0, fit(F.B_EMP_V, CW - 600, "sign", 0.01))
    y_ev = y_em + 170 + cap("sign") * ev_s
    assert y_ev + 120 < yb_y0 + 3 * P
    add(Sign([S(F.B_EMP, XL, y_em, em_s, t=w5["adds"] + 0.05, rgb=INKP, wipe=True, wdur=0.35),
              S(F.B_EMP_V, XL, y_ev, ev_s, t=w5["eight"] - 0.02, rgb=INKP, ph=True, ph_t=w5["adds"] + 0.3)], z=32))
    yb_y1 = yb_y0 + 3 * P
    s2_s = 360.0
    y_s2 = yb_y1 + 170 + cap("sign") * s2_s
    gr_s = min(420.0, fit(F.B_GROW, CW - 60, "sign", 0.02))
    y_gr = y_s2 + 170 + cap("sign") * gr_s
    add(Sign([S(F.B_SUM2, XL, y_s2, s2_s, t=w5["eight"] + 0.35, wipe=True, wdur=0.35),
              S(F.B_GROW, XL, y_gr, gr_s, t=w5["before"] - 0.05, rgb=YEL, wipe=True, wdur=0.45)]))
    yB_end = y_gr + 120
    bB4 = (X0L - 60, yB0 - 110, X1L + 60, yb_y0 + 80)
    bB5 = (X0L - 60, bb0 + 3 * P - 80, X1L + 60, yB_end + 60)
    bB5w = (X0L - 60, yB0 - 110, X1L + 60, yB_end + 60)

    # ============================================================ F  THE LESSON (lines 11, 12) - right, top
    yF0 = -7 * P
    fh_s = min(680.0, fit(F.F_HEAD, CW - 40, "sign", 0.02))
    y_fh = crow(yF0, fh_s)
    t_foff = L(12) + 0.1
    add(Sign([S(F.F_HEAD, XR, y_fh, fh_s, t=L(11) - 0.3, wipe=True, wdur=0.4)], t_out=t_foff))
    it_s = min(330.0, min(fit(s_, CW - 700, "sign", 0.02) for s_ in F.F_ITEMS))
    it_rows, y_it = [], y_fh + 160
    t_ticks = [w11["match"] - 0.02, w11["match"] + 0.18, w11["vest"] - 0.02]
    box_x = X0R + 240
    for i, s_ in enumerate(F.F_ITEMS):
        y_it += 170 + cap("sign") * it_s
        it_rows.append(S(s_, box_x + 330, y_it, it_s, t=L(11) - 0.15 + 0.12 * i, align="left", wipe=True,
                         wdur=0.3))
    add(Sign(it_rows, t_out=t_foff))

    class Boxes(It):
        z = 31

        def bounds(self_, res):
            return skia.Rect.MakeLTRB(X0R, y_fh, X1R, y_it + 300)

        def draw(self_, c, res, t):
            for i, row in enumerate(it_rows):
                a = self_.fade(t) * ramp(t, row["t"], 0.15)
                if a <= 0.01:
                    continue
                bx = skia.Rect.MakeXYWH(box_x, row["y"] - cap("sign") * it_s - 10, 250, 250)
                c.drawRect(bx, paint(CREAM, a * 0.95, stroke=26))

    add(Boxes(L(11) - 0.2, t_foff, None, False))
    for i, row in enumerate(it_rows):
        tk = add(Tick(box_x + 140, row["y"] - cap("sign") * it_s / 2 - 20, 330.0, t_ticks[i], rgb=YEL, width=58.0))
        tk.t_out = t_foff
    y_list_b = y_it + 120
    lo_s = min(520.0, fit(F.F_LOW, CW - 100, "sign", 0.02))
    y_lo = y_list_b + 330 + cap("sign") * lo_s
    lv_s = min(580.0, fit(F.F_LOW_V, CW - 80, "sign", 0.02))
    y_lv = y_lo + 150 + cap("sign") * lv_s
    add(Sign([S(F.F_LOW, XR, y_lo, lo_s, t=w12["saving"] - 0.05, wipe=True, wdur=0.35),
              S(F.F_LOW_V, XR, y_lv, lv_s, t=w12["below"] + 0.12, rgb=YEL, ph=True, ph_t=w12["saving"] + 0.2,
                ph_rgb=CREAM)]))
    fb0 = math.ceil((y_lv + 160) / P) * P
    f_cells = [(X0R + (k % 6) * P, fb0 + (k // 6) * P, L(12) - 0.5 + 0.02 * k) for k in range(18)]
    t_gone = [w12["below"] - 0.05 + 0.05 * k for k in range(6)]
    gone = {k: t_gone[k] for k in range(6)}                      # the top row: 6 doors = $600 at $100 a door
    assert len(gone) * F.DOOR == F.LOW_LEFT and len(f_cells) == F.N_EMP
    add(Doors(f_cells, YEL, gone=gone))
    fn_s = 230.0
    y_fn = fb0 + 3 * P + 150 + cap("sign") * fn_s
    add(Sign([S(F.F_LOW_NOTE, XR, y_fn, fn_s, t=L(12) - 0.3, track=0.03)]))
    yF_end = y_fn + 100
    bF11 = (X0R - 60, yF0 - 110, X1R + 60, y_list_b + 60)
    bF12 = (X0R - 60, y_list_b + 150, X1R + 60, yF_end + 60)

    # ============================================================ E  VESTING (lines 8, 9, 10) - right, middle
    yE0 = yF_end + 1700
    eh_s = min(720.0, fit(F.E_HEAD, CW - 40, "sign", 0.02))
    y_eh = crow(yE0, eh_s)
    add(Sign([S(F.E_HEAD, XR, y_eh, eh_s, t=L(8) - 0.3, wipe=True, wdur=0.4)]))
    er0 = math.ceil((y_eh + 180) / P) * P
    mine_cells = [(X0R + i * P, er0, L(8) - 0.5 + 0.04 * i) for i in range(4)]
    mat_cells = [(X0R + (4 + i) * P, er0, L(8) - 0.34 + 0.04 * i) for i in range(2)]
    assert len(mine_cells) == 2 * len(mat_cells)                # the same 2 : 1 as the example
    add(Doors(mine_cells, CREAM))
    add(Doors(mat_cells, YEL))
    mi_s = 280.0
    add(Sign([S(F.E_MINE, X0R + 2 * P, er0 + 80 + cap("sign") * mi_s, mi_s, t=L(8) - 0.2, rgb=INKP),
              S(F.E_MINE2, X0R + 2 * P, er0 + 80 + cap("sign") * mi_s + 80 + cap("sign") * 160, 160.0 * 1.0,
                t=L(8) + 0.1, rgb=INKP, track=0.05),
              S(F.E_MATCH, X0R + 5 * P, er0 + 80 + cap("sign") * mi_s, mi_s, t=L(8) - 0.1, rgb=INKP)], z=32))
    add(Padlocks([(X0R + (4 + i) * P + 390, er0 + 390, w8["yours"] - 0.05 + 0.12 * i) for i in range(2)], s=230.0))
    ei_rows, ny = [], 110.0
    for text, size, font, rgb in [(F.E_IRS[0], 170.0, "labb", INK), (F.E_IRS[1], 170.0, "labb", INK),
                                  (F.E_IRS[2], 150.0, "lab", INK_M)]:
        ny += cap(font) * size
        ei_rows.append((text, ny, size, font, rgb, None))
        ny += 90
    ei_h = ny - 90 + 110
    ei_w = max(mw(r[0], r[2], r[3], 0.01) for r in ei_rows) + 300
    eN = add(Notice(XR - 150, er0 + P + 240 + ei_h / 2, ei_w, ei_h, ei_rows, t_in=w8["only"] - 0.05, rot=0.6,
                    t_out=L(9) + 0.1))
    y_eN_b = eN.y + ei_h / 2
    ek_s = min(330.0, fit(F.E_KEY, CW - 40, "sign", 0.03))
    y_ek = y_eN_b + 240 + cap("sign") * ek_s
    add(Sign([S(F.E_KEY, XR, y_ek, ek_s, t=L(9) - 0.3, wipe=True, wdur=0.35, track=0.03)]))
    sb0 = math.ceil((y_ek + 160) / P) * P
    SMALL_RECT = skia.Rect.MakeXYWH(X0R, sb0, 10 * PS, 10 * PS)
    assert abs(10 * PS - CW) < 1e-9 and SMALL_RECT.left() % P == 0 and SMALL_RECT.top() % P == 0
    t_open = {i: L(9) - 0.1 + (w9["half"] + 0.25 - (L(9) - 0.1)) * i / 48 for i in range(F.VEST_NOW)}
    t_lock = {F.VEST_NOW + j: w9["make"] - 0.1 + (w9["wait"] + 0.2 - w9["make"]) * j / (F.VEST_WAIT - 1)
              for j in range(F.VEST_WAIT)}
    t_tag = {100 - F.VEST_5_6 + j: w10["some"] - 0.05 + 0.5 * j / (F.VEST_5_6 - 1) for j in range(F.VEST_5_6)}
    assert len(t_open) + len(t_lock) == 100 and set(t_tag) <= set(t_lock)
    add(SmallBank(SMALL_RECT, t_open, t_lock, t_tag))
    sb1 = sb0 + 10 * PS
    el_s = min(400.0, min(fit(s_, CW - 60, "sign", 0.02) for s_ in (F.E_NOW, F.E_WAIT, F.E_LONG)))
    y_e1 = sb1 + 170 + cap("sign") * el_s
    y_e2 = y_e1 + 120 + cap("sign") * el_s
    y_e3 = y_e2 + 120 + cap("sign") * el_s
    add(Sign([S(F.E_NOW, XR, y_e1, el_s, t=w9["half"] - 0.03, ph=True, ph_t=L(9) - 0.1),
              S(F.E_WAIT, XR, y_e2, el_s, t=w9["wait"] - 0.03, rgb=YEL, ph=True, ph_t=L(9) + 0.2, ph_rgb=CREAM),
              S(F.E_LONG, XR, y_e3, el_s, t=w10["six"] - 0.03, rgb=CORAL, ph=True, ph_t=L(10) - 0.1,
                ph_rgb=CREAM)]))
    en_rows, ny = [], 110.0
    for text, size, font, rgb in [(F.E_NOTE[0], 160.0, "labb", INK), (F.E_NOTE[1], 150.0, "lab", INK_M)]:
        ny += cap(font) * size
        en_rows.append((text, ny, size, font, rgb, None))
        ny += 90
    en_h = ny - 90 + 110
    en_w = max(mw(r[0], r[2], r[3], 0.01) for r in en_rows) + 300
    eN2 = add(Notice(XR + 150, y_e3 + 230 + en_h / 2, en_w, en_h, en_rows, t_in=w10["years"] - 0.1, rot=-0.7,
                     magnet=(30, 30, 34)))
    yE_end = eN2.y + en_h / 2
    bE8 = (X0R - 60, yE0 - 110, X1R + 60, y_eN_b + 80)
    bE9 = (X0R - 60, y_ek - cap("sign") * ek_s - 110, X1R + 60, yE_end + 60)

    # ============================================================ C  WHAT PLANS PROMISE (line 6)
    yC0 = max(yB_end + 1700, yE_end + 1500)
    ch_s = min(380.0, fit(F.C_HEAD, CW - 40, "sign", 0.02))
    y_ch = crow(yC0, ch_s)
    cs_s = min(230.0, fit(F.C_SUB, CW - 40, "sign", 0.03))
    y_cs = y_ch + 120 + cap("sign") * cs_s
    add(Sign([S(F.C_HEAD, XL, y_ch, ch_s, t=L(6) - 0.4, wipe=True, wdur=0.35),
              S(F.C_SUB, XL, y_cs, cs_s, t=L(6) - 0.15, wipe=True, wdur=0.35, track=0.03)]))
    tk_s = 200.0
    y_tk = y_cs + 240 + cap("sign") * tk_s
    add(Sign([S(s_, X0L + i * P + (12 if i == 0 else 0), y_tk, tk_s, t=L(6) - 0.1 + 0.03 * i, rgb=(196, 208, 214),
                align="left" if i == 0 else "center") for i, s_ in enumerate(F.C_TICKS)]))
    lab_s = 250.0
    bar_h = 300.0
    rows_y, yy = [], y_tk + 110
    for i in range(3):
        yl = yy + 120 + cap("sign") * lab_s
        yb = yl + 80
        rows_y.append((yl, yb))
        yy = yb + bar_h
    t_bar = [L(6) + 0.05, w6["plans"] - 0.1, w6["four"] - 0.35]             # 3.0% / median 4.0% / average 4.7%
    add(Sign([S(F.C_ROWS[i][0], X0L, rows_y[i][0], lab_s, t=t_bar[i] - 0.15, align="left", wipe=True, wdur=0.3)
              for i in range(3)]))
    bars = add(Bars(X0L, [dict(y=rows_y[i][1], value=F.C_ROWS[i][1], t=t_bar[i], fmt=F.C_FMT[i],
                               vrgb=YEL if i == 2 else CREAM) for i in range(3)], h=bar_h))
    assert abs(t_bar[2] + 0.35 - w6["four"]) < 1e-9                         # 4.7% lands on "four"
    yC_bars = rows_y[2][1] + bar_h
    cn_rows, ny = [], 110.0
    for text, size, font, rgb in [(F.C_NOTE[0], 160.0, "labb", INK), (F.C_NOTE[1], 150.0, "lab", INK_M)]:
        ny += cap(font) * size
        cn_rows.append((text, ny, size, font, rgb, None))
        ny += 90
    cn_h = ny - 90 + 110
    cn_w = max(mw(r[0], r[2], r[3], 0.01) for r in cn_rows) + 300
    cN = add(Notice(XL + 300, yC_bars + 230 + cn_h / 2, cn_w, cn_h, cn_rows, t_in=w6["seven"] + 0.2, rot=0.7,
                    magnet=(30, 30, 34)))
    yC_end = cN.y + cn_h / 2
    bC6 = (X0L - 60, yC0 - 110, X1L + 60, yC_end + 60)

    # ============================================================ D  ONE IN FIVE (line 7)
    yD0 = yC0
    dh_s = min(620.0, fit(F.D_HEAD, CW - 40, "sign", 0.02))
    y_dh = crow(yD0, dh_s)
    add(Sign([S(F.D_HEAD, XR, y_dh, dh_s, t=w7["earning"] - 0.05, wipe=True, wdur=0.4)]))
    ds0 = math.ceil((y_dh + 200) / P) * P                        # the five doors' top seam
    t5 = [w7["one"] + 0.06 * k for k in range(4)]
    d_cells = [(X0R, ds0 + k * P, t5[k]) for k in range(4)]     # four yellow doors, the fifth (bottom) left bare
    assert len(d_cells) + 1 == F.ONE_IN
    add(Doors(d_cells, YEL))
    for k in range(4):
        add(Tick(X0R + P / 2 - 40, ds0 + k * P + P * 0.42, 260.0, t5[k] + 0.12, rgb=INKP, width=46.0))
    bare = skia.Rect.MakeXYWH(X0R, ds0 + 4 * P, P, P)

    class Bare(It):
        z = 33

        def bounds(self_, res):
            return bare.makeOutset(100, 100)

        def draw(self_, c, res, t):
            a = self_.fade(t) * ramp(t, self_.t_in, 0.2)
            if a > 0.01:
                dashed_box(c, door_face(X0R, ds0 + 4 * P).makeInset(22, 22), 18.0, CORAL, 0.95 * a, 64.0, 40.0)

    add(Bare(w7["five"] - 0.05, None, None, False))
    tag_w, tag_h = 1340.0, 560.0                                  # the rows at 165 fit with ~80 each side
    tag_x, tag_y = hasp_big(X0R, ds0 + 4 * P)
    tag_x += 23                                                  # tied at the latch's edge
    tag_rows = [("SOME MATCH", tag_h * 0.44, 165.0, "labb"), ("UNCLAIMED", tag_h * 0.44 + 205, 165.0, "labb")]
    assert " ".join(r[0] for r in tag_rows) == F.D_TAG
    assert max(mw(r[0], r[2], r[3], 0.02) for r in tag_rows) + 140 < tag_w

    class TagD(It):
        z = 45

        def bounds(self_, res):
            return skia.Rect.MakeXYWH(tag_x - tag_w, tag_y - 100, 2 * tag_w, tag_h * 1.6 + 200)

        def cues(self_):
            return [("slide", self_.t_in, 0.12, {})]

        def draw(self_, c, res, t):
            a = self_.fade(t)
            k = ease_out_cubic(ramp(t, self_.t_in, 0.25))
            if k <= 0:
                return
            sw = 4 * math.exp(-max(0.0, t - self_.t_in - 0.25) * 2) * math.sin((t - self_.t_in) * 5)
            draw_tag(c, res, tag_x, tag_y, tag_w, tag_h, tag_rows, a * k, rot=-3 + sw - 30 * (1 - k))

    add(TagD(w7["dont"] - 0.05, None, None, True))
    tx = X0R + P + (CW - P) / 2 + 60                             # the text column beside the doors
    tw_ = CW - P - 200
    ro_s = 300.0
    y_ro = ds0 + 30 + cap("sign") * ro_s
    bg_s = min(1650.0, fit(F.D_BIG, tw_, "sign", 0.01))
    y_bg = y_ro + 150 + cap("sign") * bg_s
    sb_s = min(340.0, fit(F.D_SUB2[0], tw_, "sign", 0.02), fit(F.D_SUB2[1], tw_, "sign", 0.02))
    y_sb1 = y_bg + 200 + cap("sign") * sb_s
    y_sb2 = y_sb1 + 110 + cap("sign") * sb_s
    add(Sign([S(F.D_ROUGH, tx, y_ro, ro_s, t=w7["five"] - 0.15, wipe=True, wdur=0.25, track=0.06),
              S(F.D_BIG, tx, y_bg, bg_s, t=w7["five"] - 0.02, rgb=YEL, ph=True, ph_t=L(7) - 0.2, ph_rgb=CREAM),
              S(F.D_SUB2[0], tx, y_sb1, sb_s, t=w7["dont"] - 0.05, wipe=True, wdur=0.35),
              S(F.D_SUB2[1], tx, y_sb2, sb_s, t=w7["full"] - 0.1, wipe=True, wdur=0.35)]))
    ok_s = 230.0
    y_ok = y_sb2 + 200 + cap("sign") * ok_s
    ok_x = tx - (mw(F.D_OK, ok_s, "sign", 0.02) + 250) / 2
    add(Sign([S(F.D_OK, ok_x + 250, y_ok, ok_s, t=w7["full"] + 0.1, align="left")]))
    add(Tick(ok_x + 100, y_ok - cap("sign") * ok_s / 2, 220.0, w7["full"] + 0.05, rgb=YEL, width=38.0))
    y_tag_b = tag_y + tag_h * 1.35 + 40
    dn_rows, ny = [], 110.0
    for text, size, font, rgb in [(F.D_NOTE[0], 160.0, "labb", INK), (F.D_NOTE[1], 150.0, "lab", INK_M)]:
        ny += cap(font) * size
        dn_rows.append((text, ny, size, font, rgb, None))
        ny += 90
    dn_h = ny - 90 + 110
    dn_w = max(mw(r[0], r[2], r[3], 0.01) for r in dn_rows) + 300
    dN = add(Notice(XR + 300, max(y_tag_b, y_ok + 100) + 180 + dn_h / 2, dn_w, dn_h, dn_rows, t_in=w7["match"] - 0.1,
                    rot=-0.6))
    yD_end = dN.y + dn_h / 2
    bD7 = (X0R - 60, yD0 - 110, X1R + 60, yD_end + 60)

    # ============================================================ the light
    pools = []
    for (x0, y0, x1, y1) in [(X0L, yA0, X1L, y_nA_b), (X0L, y_nA_b, X1L, yA_end), (X0L, yB0, X1L, yB_end),
                             (X0L, yC0, X1L, yC_end), (X0R, yD0, X1R, yD_end), (X0R, yE0, X1R, y_eN_b),
                             (X0R, y_eN_b, X1R, yE_end), (X0R, yF0, X1R, y_list_b), (X0R, y_list_b, X1R, yF_end)]:
        pools.append(((x0 + x1) / 2, (y0 + y1) / 2 - 0.1 * (y1 - y0), (x1 - x0) * 0.82 + 700, (y1 - y0) * 0.68 + 950,
                      1.0))
    add(Light(pools))

    # ============================================================ camera
    fr = frame
    fr(0.0, *bA0)
    fr(L(1) + 0.6, *bA0, k=1.01)
    fr(w2["common"] + 0.25, *bA2)
    fr(E(2) + 0.1, *bA2, k=1.01)
    fr(L(3) + 0.45, *bA3, rot=-0.2)
    fr(E(3) + 0.1, *bA3, k=1.015, rot=-0.1)
    fr(L(4) + 0.35, *bB4, rot=0.2)
    fr(w4["ts"] + 0.3, *bB4, k=1.03, rot=0.1)
    fr(L(5) + 0.4, *bB5w, rot=-0.1)
    fr(w5["before"] + 0.1, *bB5w, k=1.012)
    fr(E(5) + 0.35, *bB5w, k=1.025, rot=0.1)
    fr(L(6) + 0.4, *bC6, rot=-0.15)
    fr(L(7) + 0.02, *bC6, k=1.02)
    fr(L(7) + 0.45, *bD7, rot=0.2)
    fr(E(7) + 0.2, *bD7, k=1.02, rot=0.1)
    fr(L(8) + 0.4, *bE8, rot=-0.15)
    fr(E(8) + 0.05, *bE8, k=1.01)
    fr(L(9) + 0.4, *bE9, rot=0.1)
    fr(L(10) + 0.2, *bE9, k=1.01)
    fr(L(11) + 0.05, *bE9, k=1.02)
    fr(L(11) + 0.45, *bF11, rot=-0.2)
    fr(E(11) + 0.05, *bF11, k=1.01)
    fr(L(12) + 0.35, *bF12, rot=0.15)
    t_g = w12["table"] - 0.05                                    # the glide home starts
    fr(t_g, *bF12, k=1.015, rot=0.1)
    t_A = dur - 0.62
    fr(t_A, *bA0)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [m / 30 for m in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert E(12) - 0.7 < t_g < t_A < hold[0] - 0.05, ("no room for the loop", E(12), t_g, t_A, hold[0])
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

    # ============================================================ sound (make_score.py reads film._sound)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.3, 0.5 * x["gain"]), 2)
        if any(s - 0.1 <= t_w <= e for s, e in zip(starts, ends)):
            g_w = min(g_w, 0.14)
        film.cue("whoosh", t_w, g_w)
    cues = film.all_cues()
    film.auto_cues = False
    film.sfx = []
    for x in cues:
        g = x["gain"]
        if x["type"] not in ("whoosh", "boom", "riser", "impact"):
            g = min(g, 0.1)
        film.sfx.append(dict(x, gain=round(g, 3)))
    paints, doors, locks, notices, ticks = [], [], [], [], []
    for it in film.items:
        if isinstance(it, Sign):
            for r in it.rows:
                if r.get("t") is not None and r["t"] > 0.2:
                    paints.append((r["t"], r.get("wdur", 0.3) if r.get("wipe") else 0.12, r["size"], bool(r.get("wipe"))))
        if isinstance(it, Doors):
            doors += [t0 for _, _, t0 in it.cells if t0 > 0.2]
            doors += [g for g in it.gone.values()]
        if isinstance(it, Padlocks):
            locks += [t0 for _, _, t0 in it.locks]
        if isinstance(it, Notice) and it.t_in > 0.2:
            notices.append(it.t_in)
        if isinstance(it, Tick):
            ticks.append(it.t_in)
    bank = [v for v in t_open.values()], [v for v in t_lock.values()], [v for v in t_tag.values()]
    film._sound = dict(sections=(L(4), L(6), L(8), L(11)), t_A=t_A, t_g=t_g, paints=paints, doors=doors,
                       locks=locks, notices=notices, ticks=ticks, bank=bank, tag=w7["dont"] - 0.05,
                       subs=(L(1), w4["ts"], w5["eight"], w6["four"], w7["five"]), lesson=L(11), tense=(L(8), E(10)))
    film._hits = dict(t0=0.0, **{f"l{i}": E(i) - 0.05 for i in range(1, 13)}, glide=t_g, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
