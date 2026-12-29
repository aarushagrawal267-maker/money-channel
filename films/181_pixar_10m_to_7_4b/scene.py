"""181: STEVE JOBS BOUGHT PIXAR FOR ABOUT $10M. DISNEY PAID $7.4 BILLION.  Vertical Short (1080x1920) on this film's own
world, THE BLOCK CORNER AT BEDTIME: a child's playroom floor seen from straight above at night: wide old pine
floorboards running top to bottom, cool moonlight over everything, warm pools from a night-light; a braided rag rug;
natural maple building blocks with carved, painted shapes; loose wax crayons and a marble or two. Every word is
WRITTEN IN WAX CRAYON on the boards (white, the accent sky blue, red for what failed, a yellow star); a crayon drawing of a graphics
computer, a crayon pie, crayon share tickets. No photo, no logo. Type: Fredoka (Bold / SemiBold / Medium). Every
figure comes from facts.py and lands whole on its spoken word (before it: a dashed crayon blank; never a rolling
number).

  TRUE SCALE  1 block = $10 million (what Jobs paid in 1986): line 10 starts close on ONE block and rises over 740
              blocks (37 x 20) = $7.4 billion, the field spreading out from that one block.
  Layout (x right, y down, world px; columns X0 < X1 < X2):
      A   HOOK      $7.4 BILLION; ALL-STOCK DEAL; FOR A STUDIO STEVE JOBS BOUGHT FOR ABOUT $10M?; 1 block  (X1, 0)   1, 12
      B   1986      a block set down; ABOUT $10M; STEVE JOBS 1986; LUCASFILM'S COMPUTER DIVISION    (X1, below A)  2, 3
      C   SPLIT     the block splits: $5M TO LUCASFILM / $5M INVESTED IN THE COMPANY               (X1, low)      4
      D   PLAN      a crayon graphics computer; BUILD AND SELL GRAPHICS HARDWARE; STRUGGLED        (X2, low)      5, 6a
      E   PIVOT     TIN TOY (1988), a crayon star, OSCAR WINNER                                    (X2, mid)      6b
      F   1995      1995, TOY STORY, THE FIRST FULLY COMPUTER-ANIMATED FEATURE FILM                (X2, 0)        7
      G   DEAL      ALL-STOCK DEAL, share tickets 1 -> 2.3, a pie 50.6%; 138 MILLION; LARGEST       (X2, above F)  8, 9
      H   FIELD     740 blocks (true scale) with 740x                                              (X1, above A)  10
      I   LESSON    THE ASSET: TEAM + TECHNOLOGY -> RIGHT MARKET                                   (X0, 0)        11
Camera: A (frame 0) -> B -> C -> right to D -> up E -> F -> G -> a dive left into the one block, the rise over the
field -> down-left to I -> a glide right into A; the last 0.5 s holds it frame by frame (handheld wobble cancelled),
so the last frame is the first.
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
BG = (22, 16, 14)                  # under everything
CW = (248, 242, 228)               # white wax crayon
CM = (226, 214, 196)               # quiet crayon (notes)
CR = (104, 196, 255)               # the accent: sky-blue crayon (against the warm pine)
CN = (255, 92, 68)                 # red crayon: only for what failed (STRUGGLED)
CY = (252, 204, 64)                # yellow crayon (the star)
SHADOW = (14, 8, 6)
DIM = (8, 8, 14)                   # the spotlight's falloff: night blue-black
MOON = (62, 72, 108)               # the moonlit room (multiplied over the boards and props, not the crayon)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.632
LEFT_F, RIGHT_F = 0.068, 0.865
X0, X1, X2 = -5600.0, 0.0, 5600.0
DUR = 42.0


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


def wax_mask(c, res, r, size, name="crayon", ox=137.0, oy=59.0):
    """Inside a saveLayer: wax-crayon grain (alpha) over what was drawn in rect r (kDstIn)."""
    mp = skia.Paint()
    mp.setBlendMode(skia.BlendMode.kDstIn)
    tw_ = max(240.0, size * 1.05) if name == "crayon" else max(200.0, size * 0.9)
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
    tile_rect(c, tex(res, "floor", 1024), v, BOARD.FLOOR_TILE, None, ox=-160.0, oy=-410.0, pad=pad_px(res))


class Floor(Item):
    """The old pine floorboards everywhere."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        ground(c, res, res.view)


class Night(Item):
    """Night: the boards and props multiplied down to cool moonlight, lifted back in soft warm pools from the
    night-light. It sits under the crayon (type, marks: z 70+), so the crayon keeps its own colour."""
    z = 65

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools

    def draw(self, c, res, t):
        v = res.view
        lp_ = skia.Paint()
        lp_.setBlendMode(skia.BlendMode.kMultiply)
        c.saveLayer(v, lp_)
        c.drawRect(v, paint(MOON))
        for (x, y, rx, ry, warm) in self.pools:
            r_ = max(rx, ry) * 1.4
            if x + r_ < v.left() or x - r_ > v.right() or y + r_ < v.top() or y - r_ > v.bottom():
                continue
            c.save()
            c.translate(x, y)
            c.scale(rx / ry, 1.0)
            p = rad(0, 0, ry * 1.3, [warm, mix(warm, (236, 216, 196), 0.45), MOON + (0,)], [0.0, 0.6, 1.0])
            p.setBlendMode(skia.BlendMode.kLighten)
            c.drawRect(skia.Rect.MakeLTRB(-ry * 1.35, -ry * 1.35, ry * 1.35, ry * 1.35), p)
            c.restore()
        c.restore()


# ------------------------------------------------------------------ type: wax crayon on the boards
KIND = {"cw": CW, "cm": CM, "cr": CR, "cy": CY, "cn": CN}
FONT = {"cw": "lab", "cm": "labs", "cr": "lab", "cy": "lab", "cn": "lab"}


def crumbs(c, cx, cy, w, h, g, a, seed, rgb):
    """A few wax flecks round a figure that has just landed: g = 0..1 (time since it landed)."""
    n = 26
    for k in range(n):
        ang = 2 * math.pi * (k + 0.4 * jit(seed, k)) / n
        rr = 0.52 + 0.08 * jit(seed + 5, k) + 0.14 * ease_out_cubic(g)
        x = cx + math.cos(ang) * w * rr
        y = cy + math.sin(ang) * h * rr
        s = max(4.0, h * (0.008 + 0.005 * (1 + jit(seed + 9, k))))
        c.drawOval(skia.Rect.MakeLTRB(x - s * 1.6, y - s, x + s * 1.6, y + s), paint(rgb, 0.5 * a * (1 - g)))


def draw_row(c, res, row, x, y, a, t):
    """One line of crayon type. t (lands): before it nothing (or ph: a dashed crayon blank); never a rolling number.
    wipe: words are written on from the left; figures (no wipe) land whole, a hair large, settling, with a few wax
    flecks. t_off fades a row out; t_back brings the placeholder back (the loop)."""
    text, size = row["text"], row["size"]
    kind = row.get("kind", "cw")
    font = row.get("font", FONT[kind])
    track = row.get("track", 0.0)
    align = row.get("align", "center")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    tl = row.get("t")
    back = row.get("t_back")
    if back is not None and tl is not None and t >= back:
        tl = 1e9
    if row.get("t_off") is not None and t >= row["t_off"] + 0.3:
        return
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    if tl is not None and t < tl:
        if row.get("ph") and (row.get("ph_t") is None or t >= row["ph_t"]):
            gp = paint(CM, 0.5 * a, stroke=max(12.0, size * 0.05))
            gp.setPathEffect(skia.DashPathEffect.Make([size * 0.17, size * 0.12], 0.0))
            c.drawLine(x0, y + size * 0.04, x0 + w, y + size * 0.04, gp)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.12))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.25)
    aa = a * u * row.get("alpha", 1.0)
    if aa <= 0.01:
        return
    rgb = row.get("rgb") or KIND[kind]
    r = skia.Rect.MakeLTRB(x0 - size * 0.3, y - size * 1.2, x0 + w + size * 0.3, y + size * 0.45)
    c.save()
    wipe = row.get("wipe") and tl is not None and t < tl + row.get("wdur", 0.32)
    if wipe:                                               # written on, left to right, a soft leading edge
        k = ease_in_out(ramp(t, tl, row.get("wdur", 0.32)))
        if any(ch.isdigit() for ch in text):               # figures: whole words at a time, never a part of a number
            words = text.split(" ")
            ends, acc = [], ""
            for i_, wd in enumerate(words):
                acc = wd if i_ == 0 else acc + " " + wd
                ends.append(mw(acc, size, font, track))
            nshow = min(len(words), int(k * len(words)) + 1)
            xe = x0 + ends[nshow - 1] + size * 0.25
        else:
            xe = x0 - size * 0.2 + (w + size * 0.6) * k
        c.clipRect(skia.Rect.MakeLTRB(r.left(), r.top(), xe, r.bottom()))
        aa = a * row.get("alpha", 1.0)
    elif tl is not None and t < tl + 0.2:                  # landed: a hair large, settling
        k = 1.0 + 0.07 * (1 - ramp(t, tl, 0.2))
        cy_ = y - size * 0.36
        cx_ = x0 + w / 2
        c.translate(cx_, cy_)
        c.scale(k, k)
        c.translate(-cx_, -cy_)
    dtext(c, res, text, x, y + size * 0.01, size, font, paint(SHADOW, 0.5 * aa, blur=size * 0.06), track, align)
    c.saveLayer(r, None)                                   # the waxy rough edge
    dtext(c, res, text, x, y, size, font, paint(rgb, 0.45 * aa, blur=size * 0.018), track, align)
    wax_mask(c, res, r, size, "wax", ox=53.0, oy=211.0)
    c.restore()
    c.saveLayer(r, None)                                   # the crayon itself
    dtext(c, res, text, x, y, size, font, paint(rgb, aa), track, align)
    wax_mask(c, res, r, size)
    c.restore()
    c.restore()
    if tl is not None and not row.get("wipe") and tl <= t < tl + 0.5 and size >= 300:
        crumbs(c, x0 + w / 2, y - size * 0.36, w * 0.6 + size * 0.2, size * 0.72, ramp(t, tl, 0.5), a,
               int(size + len(text)), rgb)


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


def wobble_path(pts, seed, amp=10.0, closed=False):
    """A hand-drawn polyline through pts: each segment split and nudged a little."""
    p = skia.Path()
    out = []
    n = len(pts)
    segs = n if closed else n - 1
    for i in range(segs):
        (xa, ya), (xb, yb) = pts[i], pts[(i + 1) % n]
        L = math.hypot(xb - xa, yb - ya)
        m = max(2, int(L / 260))
        for j in range(m):
            u = j / m
            nx, ny = -(yb - ya) / max(1e-6, L), (xb - xa) / max(1e-6, L)
            off = amp * jit(seed + i, j) if 0 < j else 0.0
            out.append((xa + (xb - xa) * u + nx * off, ya + (yb - ya) * u + ny * off))
    out.append(pts[0] if closed else pts[-1])
    p.moveTo(*out[0])
    for q in out[1:]:
        p.lineTo(*q)
    return p


def rrect_pts(x0, y0, x1, y1, r, n=5):
    """Points round a rounded rectangle, clockwise from the top-left corner's end."""
    pts = []
    for (cx, cy, a0) in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


class Mark(It):
    """A crayon mark drawn over dur: 'underline', 'ring', 'capsule', 'cross', 'strike', 'arrow' (to x+w, y+h),
    'star' (radius w), 'scribble' (a zig-zag over w x h), or 'paths' (a list of skia paths drawn one after another).
    t_back: gone again (the loop). min_px: the stroke never gets thinner than this many screen px."""
    z = 75

    def __init__(self, kind, x, y, w, h, t_in, dur=0.35, width=40.0, rgb=CW, seed=1, t_out=None, t_back=None,
                 alpha=0.95, min_px=None, paths=None, rot=0.0):
        super().__init__(t_in, t_out, None, True)
        self.kind, self.x, self.y, self.w, self.h, self.dur, self.width, self.rgb = kind, x, y, w, h, dur, width, rgb
        self.seed, self.t_back, self.alpha, self.min_px, self._paths, self.rot = seed, t_back, alpha, min_px, paths, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - abs(self.w) - 500, self.y - abs(self.h) - 500, self.x + abs(self.w) + 500,
                                  self.y + abs(self.h) + 500)

    def cues(self):
        return []                                          # make_score.py: crayon scribbles

    def paths(self):
        if self._paths is not None:
            return self._paths
        x, y, w, h = self.x, self.y, self.w, self.h
        s = self.seed
        out = []
        p = skia.Path()
        if self.kind == "underline":
            p.moveTo(x - w / 2, y + 10)
            p.cubicTo(x - w / 6, y - 14, x + w / 6, y + 20, x + w / 2, y - 8)
            out.append(p)
        elif self.kind == "strike":
            p.moveTo(x - w / 2, y + 16)
            p.cubicTo(x - w / 6, y - 8, x + w / 6, y + 10, x + w / 2, y - 18)
            out.append(p)
        elif self.kind in ("ring", "capsule"):
            N = 60
            for k in range(N + 9):
                ang = 2 * math.pi * k / N - 2.3
                rx, ry = w / 2 * (1 + 0.03 * math.sin(k * 0.7 + s)), h / 2 * (1 + 0.05 * math.cos(k * 0.5 + s))
                rr = 1 + 0.04 * k / N
                if self.kind == "capsule":                 # a squarer loop for wide words
                    ca, sa = math.cos(ang), math.sin(ang)
                    q = 0.42
                    px_ = x + rx * rr * math.copysign(abs(ca) ** q, ca)
                    py_ = y + ry * rr * math.copysign(abs(sa) ** q, sa)
                else:
                    px_, py_ = x + rx * rr * math.cos(ang), y + ry * rr * math.sin(ang)
                p.moveTo(px_, py_) if k == 0 else p.lineTo(px_, py_)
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
            hl = max(120.0, self.width * 4.5)
            for sg in (-1, 1):
                q = skia.Path()
                q.moveTo(x1, y1)
                q.lineTo(x1 - hl * math.cos(ang + sg * 0.5), y1 - hl * math.sin(ang + sg * 0.5))
                out.append(q)
        elif self.kind == "star":
            pts = []
            for i in range(10):
                a = -math.pi / 2 + i * math.pi / 5
                rr = w if i % 2 == 0 else w * 0.45
                pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
            out.append(wobble_path(pts + [pts[0]], s, amp=w * 0.02))
        elif self.kind == "scribble":
            n = max(4, int(w / max(60.0, self.width * 2.2)))
            pts = []
            for i in range(n + 1):
                xx = x - w / 2 + w * i / n
                pts.append((xx + 20 * jit(s, i), y - h / 2 + 30 * jit(s + 1, i)))
                pts.append((xx + w / n * 0.5 + 20 * jit(s + 2, i), y + h / 2 + 30 * jit(s + 3, i)))
            p.moveTo(*pts[0])
            for q in pts[1:]:
                p.lineTo(*q)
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
        if self.rot:
            c.save()
            c.translate(self.x, self.y)
            c.rotate(self.rot)
            c.translate(-self.x, -self.y)
        c.saveLayer(b, None)
        n = len(paths)
        for j, p in enumerate(paths):
            if self.kind in ("paths", "cross"):
                k = ramp(u, j / n, 1.0 / n)
            else:
                k = u if j == 0 else ramp(u, 0.75, 0.25)
            if k <= 0:
                continue
            pp = paint(self.rgb, a, stroke=width)
            pp.setStrokeCap(skia.Paint.kRound_Cap)
            pp.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(partial_path(p, k) if k < 1 else p, pp)
        wax_mask(c, res, b, width * 9)
        c.restore()
        for j, p in enumerate(paths):                      # a thinner unmasked core: a wax skip never breaks a line
            if self.kind in ("paths", "cross"):
                k = ramp(u, j / n, 1.0 / n)
            else:
                k = u if j == 0 else ramp(u, 0.75, 0.25)
            if k <= 0:
                continue
            pp = paint(self.rgb, 0.5 * a, stroke=width * 0.55)
            pp.setStrokeCap(skia.Paint.kRound_Cap)
            pp.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(partial_path(p, k) if k < 1 else p, pp)
        if self.rot:
            c.restore()


# ------------------------------------------------------------------ blocks, props
def block_img(res, v):
    return tex(res, f"block{v % 6}", 512)


def draw_block(c, res, x, y, s, v, rot, a, sc=1.0, shadow=0.75, clip=None, cut=None):
    """A maple block of side s (its face) centred at (x, y). clip = (x0, x1) as fractions of the face (a half block);
    cut = 'l' / 'r': which side shows a fresh cut (pale end grain)."""
    S = s / BOARD.BLOCK_FACE * sc
    if shadow:
        if clip is None:
            soft_shadow(c, res, skia.Rect.MakeLTRB(x - s * 0.5 * sc, y - s * 0.5 * sc, x + s * 0.5 * sc, y + s * 0.5 * sc),
                        shadow * a, grow=0.08, dx=s * 0.07, dy=s * 0.10)
        else:
            f0, f1 = clip
            soft_shadow(c, res, skia.Rect.MakeLTRB(x - s * 0.5 * sc + s * f0 * sc, y - s * 0.5 * sc,
                                                   x - s * 0.5 * sc + s * f1 * sc, y + s * 0.5 * sc),
                        shadow * a, grow=0.08, dx=s * 0.07, dy=s * 0.10)
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    if clip is not None:
        f0, f1 = clip
        c.clipRect(skia.Rect.MakeLTRB(-s * 0.5 * sc + s * f0 * sc, -S, -s * 0.5 * sc + s * f1 * sc, S))
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    c.drawImageRect(block_img(res, v), skia.Rect.MakeLTRB(-S / 2, -S / 2, S / 2, S / 2), SAMPLING, p)
    if cut:
        xc = -s * 0.5 * sc + s * (clip[1] if cut == "r" else clip[0]) * sc
        w_ = s * 0.035 * sc
        r_ = skia.Rect.MakeLTRB(xc - w_ if cut == "r" else xc, -s * 0.5 * sc, xc if cut == "r" else xc + w_, s * 0.5 * sc)
        c.drawRect(r_, paint((246, 226, 186), 0.9 * a))
    c.restore()


class Block(It):
    """One maple block on the boards. t_drop: set down from above (a hair large, its shadow wide, then settled);
    before it, from ghost, a dashed crayon outline marks where it will go. pulse: times it lifts a little."""
    z = 30

    def __init__(self, x, y, s, t_in=-5.0, v=0, rot=0.0, ghost=None, pulse=(), z=None, shadow=0.8):
        super().__init__(min(t_in, ghost) if ghost is not None else t_in, None, z, True)
        self.x, self.y, self.s, self.v, self.rot, self.t_drop, self.ghost = x, y, s, v, rot, t_in, ghost
        self.pulse, self.sh = pulse, shadow

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.s, self.y - self.s, self.x + self.s, self.y + self.s)

    def cues(self):
        return []                                          # make_score.py: wooden clacks

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        if t < self.t_drop:
            if self.ghost is None:
                return
            g = a * ramp(t, self.ghost, 0.25) * 0.55
            gp = paint(CM, g, stroke=max(14.0, self.s * 0.025))
            gp.setPathEffect(skia.DashPathEffect.Make([self.s * 0.08, self.s * 0.06], 0.0))
            c.save()
            c.translate(self.x, self.y)
            c.rotate(self.rot)
            c.drawRoundRect(skia.Rect.MakeLTRB(-self.s / 2, -self.s / 2, self.s / 2, self.s / 2), self.s * 0.07,
                            self.s * 0.07, gp)
            c.restore()
            return
        sc = 1.0
        if self.t_drop > -1:
            u = ease_out_cubic(ramp(t, self.t_drop, 0.24))
            a *= min(1.0, u * 2.5)
            sc = 1.22 - 0.22 * u
        for tp in self.pulse:
            if tp <= t < tp + 0.34:
                sc *= 1 + 0.07 * math.sin(math.pi * (t - tp) / 0.34)
        draw_block(c, res, self.x, self.y, self.s, self.v, self.rot, a, sc, self.sh * (0.6 + 0.4 * sc))


class Split(It):
    """A block cut in two at t_split: the halves slide apart by dx each (left, right), turning a little."""
    z = 30

    def __init__(self, x, y, s, t_split, dx, t_in=-5.0, v=0, dur=0.42):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.s, self.t_split, self.dx, self.v, self.dur = x, y, s, t_split, dx, v, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.dx - self.s, self.y - self.s, self.x + self.dx + self.s, self.y + self.s)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        u = ease_in_out(ramp(t, self.t_split, self.dur))
        if u <= 0:
            draw_block(c, res, self.x, self.y, self.s, self.v, 0.0, a)
            if t > self.t_split - 0.5:                     # a crayon cut line down the middle, just before
                k = ramp(t, self.t_split - 0.5, 0.35)
                gp = paint(CR, 0.9 * a * k, stroke=26)
                gp.setPathEffect(skia.DashPathEffect.Make([70.0, 50.0], 0.0))
                c.drawLine(self.x, self.y - self.s * 0.62, self.x, self.y - self.s * 0.62 + self.s * 1.24 * k, gp)
            return
        off = self.dx * u
        # each half is drawn about its own centre so that it turns in place
        for sg, clip, cut in ((-1, (0.0, 0.5), "r"), (1, (0.5, 1.0), "l")):
            c.save()
            hx = self.x + sg * (self.s * 0.25 + off)
            c.translate(hx, self.y + 30 * u * sg)
            c.rotate(sg * 6.0 * u)
            c.translate(-(self.x + sg * self.s * 0.25), -self.y)
            draw_block(c, res, self.x, self.y, self.s, self.v, 0.0, a, 1.0, 0.8, clip=clip, cut=cut)
            c.restore()


class Prop(It):
    """A prepared image (crayon, marble, rug) lying on the boards with a soft shadow."""
    z = 22

    def __init__(self, name, cx, cy, w, aspect, t_in=-5.0, rot=0.0, z=None, shadow=0.7, full=1024, kind="rect"):
        super().__init__(t_in, None, z, False)
        self.name, self.cx, self.cy, self.w, self.aspect, self.rot, self.sh = name, cx, cy, w, aspect, rot, shadow
        self.full, self.kind = full, kind

    def bounds(self, res):
        r = max(self.w, self.w / self.aspect) * 0.8 + 600
        return skia.Rect.MakeLTRB(self.cx - r, self.cy - r, self.cx + r, self.cy + r)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        w, h = self.w, self.w / self.aspect
        c.save()
        c.translate(self.cx, self.cy)
        c.rotate(self.rot)
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        if self.sh:
            if self.kind == "round":
                round_shadow(c, res, w * 0.08, h * 0.12, w * 0.55, h * 0.55, self.sh * a)
            elif self.kind == "flat":
                round_shadow(c, res, w * 0.01, h * 0.015, w * 0.52, h * 0.53, self.sh * a)
            else:
                soft_shadow(c, res, r.makeInset(w * 0.02, h * 0.22), self.sh * a, grow=0.05, dx=w * 0.015, dy=h * 0.32)
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(a)
        c.drawImageRect(tex(res, self.name, self.full), r, SAMPLING, p)
        c.restore()


class Ticket(It):
    """A share ticket drawn in crayon: a rounded box with a label. frac < 1: only that share of it is drawn solid
    (the rest dashed), with the fraction written on it."""
    z = 72

    def __init__(self, x, y, w, h, label, t_in, frac=1.0, rgb=CW, size=200, flabel=None):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.label, self.frac, self.rgb, self.size = x, y, w, h, label, frac, rgb, size
        self.flabel = flabel

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h, self.x + self.w, self.y + self.h)

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, 0.3)
        if u <= 0 or a <= 0.01:
            return
        x0, y0, x1, y1 = self.x - self.w / 2, self.y - self.h / 2, self.x + self.w / 2, self.y + self.h / 2
        b = skia.Rect.MakeLTRB(x0 - 80, y0 - 80, x1 + 80, y1 + 80)
        pts = rrect_pts(x0, y0, x1, y1, self.h * 0.16)
        path = wobble_path(pts, int(self.x) % 97, amp=6.0, closed=True)
        c.saveLayer(b, None)
        pp = paint(self.rgb, a, stroke=24)
        pp.setStrokeCap(skia.Paint.kRound_Cap)
        if self.frac < 1.0:
            xs = x0 + self.w * self.frac
            dp = paint(self.rgb, 0.55 * a, stroke=16)
            dp.setPathEffect(skia.DashPathEffect.Make([50.0, 44.0], 0.0))
            c.drawPath(partial_path(path, u) if u < 1 else path, dp)
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(x0 - 60, y0 - 60, xs, y1 + 60))
            c.drawPath(partial_path(path, u) if u < 1 else path, pp)
            for k in range(int(self.w * self.frac / 46)):                # hatch the part that is there
                xx = x0 + 30 + k * 46
                c.drawLine(xx, y1 - 30, xx + 60, y0 + 30, paint(self.rgb, 0.5 * a * u, stroke=10))
            c.restore()
            c.drawLine(xs, y0 - 30, xs, y1 + 30, paint(self.rgb, a * u, stroke=20))
        else:
            c.drawPath(partial_path(path, u) if u < 1 else path, pp)
        wax_mask(c, res, b, 300)
        c.restore()
        core = paint(self.rgb, 0.5 * a, stroke=13)
        if self.frac < 1.0:
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(x0 - 60, y0 - 60, x0 + self.w * self.frac, y1 + 60))
        c.drawPath(partial_path(path, u) if u < 1 else path, core)
        if self.frac < 1.0:
            c.restore()
        if self.label and u > 0.4:
            row = dict(text=self.label, size=self.size, kind="cw", t=self.t_in + 0.15)
            lx = self.x + self.w * 0.08 if self.frac < 1 else self.x
            draw_row(c, res, row, lx, self.y + self.size * 0.36, a, t)


class Pie(It):
    """A crayon pie: the ring drawn at t_in, the share (frac) hatched in red from the top, clockwise, at t_fill."""
    z = 72

    def __init__(self, x, y, r, frac, t_in, t_fill):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.r, self.frac, self.t_fill = x, y, r, frac, t_fill

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r - 300, self.y - self.r - 300, self.x + self.r + 300, self.y + self.r + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, 0.35)
        if u <= 0 or a <= 0.01:
            return
        x, y, r = self.x, self.y, self.r
        b = skia.Rect.MakeLTRB(x - r - 200, y - r - 200, x + r + 200, y + r + 200)
        c.saveLayer(b, None)
        g = ease_in_out(ramp(t, self.t_fill, 0.5))
        if g > 0:
            sweep = 360.0 * self.frac * g
            sec = skia.Path()
            sec.moveTo(x, y)
            sec.arcTo(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), -90.0, sweep, False)
            sec.close()
            c.save()
            c.clipPath(sec, skia.ClipOp.kIntersect, True)
            c.drawCircle(x, y, r, paint(CR, 0.30 * a))
            for k in range(-int(2 * r / 60) - 2, int(2 * r / 60) + 3):
                xx = x + k * 60
                c.drawLine(xx - r, y + r, xx + r, y - r, paint(CR, 0.95 * a, stroke=22))
            c.restore()
            c.drawLine(x, y, x, y - r, paint(CW, a, stroke=22))
            ang = math.radians(-90 + sweep)
            c.drawLine(x, y, x + r * math.cos(ang), y + r * math.sin(ang), paint(CW, a, stroke=22))
        ring = skia.Path()
        N = 72
        for k in range(N + 6):
            ang = 2 * math.pi * k / N - math.pi / 2
            rr = r * (1 + 0.015 * math.sin(k * 0.9) + 0.02 * k / N)
            ring.moveTo(x + rr * math.cos(ang), y + rr * math.sin(ang)) if k == 0 else \
                ring.lineTo(x + rr * math.cos(ang), y + rr * math.sin(ang))
        pp = paint(CW, a, stroke=30)
        pp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPath(partial_path(ring, u) if u < 1 else ring, pp)
        wax_mask(c, res, b, 320)
        c.restore()
        c.drawPath(partial_path(ring, u) if u < 1 else ring, paint(CW, 0.5 * a, stroke=16))


# ------------------------------------------------------------------ the field of 740 blocks (true scale)
FB = 88.0                          # a block's face in the field
FP = 100.0                         # pitch (37 x 100 = 3700 wide, 20 x 100 = 2000 tall)


class Field(It):
    """TRUE SCALE, 1 block = $10 million: 740 blocks (37 x 20) laid out on the boards; the ONE block of 1986 sits in
    its bottom-right corner (ringed in red). The rest spread out from it between t0 and t1 (each block set down as
    the edge passes it)."""
    z = 28

    def __init__(self, x0, y0, t_in, t0, t1):
        super().__init__(t_in, None, None, False)
        self.x0, self.y0, self.t0, self.t1 = x0, y0, t0, t1
        self.W, self.H = F.COLS * FP, F.ROWS * FP
        self.pts = []
        for j in range(F.ROWS):
            for i in range(F.COLS):
                k = j * F.COLS + i
                x = x0 + (i + 0.5) * FP + jit(3, k) * 5.0
                y = y0 + (j + 0.5) * FP + jit(4, k) * 5.0
                self.pts.append((x, y, k, jit(5, k) * 4.0))
        assert len(self.pts) == round(F.DEAL_USD / F.PER_BLOCK) == 740
        self.one = self.pts[-1]                            # bottom-right: the block of 1986
        self.far = max(math.hypot(x - self.one[0], y - self.one[1]) for x, y, _, _ in self.pts)

    def rect(self):
        return skia.Rect.MakeLTRB(self.x0, self.y0, self.x0 + self.W, self.y0 + self.H)

    def bounds(self, res):
        return self.rect().makeOutset(500, 500)

    def spread(self, t):
        u = ease_in_out(ramp(t, self.t0, self.t1 - self.t0))
        return (self.far + 200) * u ** 1.25

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.15)
        if a <= 0.01:
            return
        v = res.view.makeOutset(FP, FP)
        R = self.spread(t)
        ox, oy = self.one[0], self.one[1]
        near = FB * res.screen_scale >= 9.0
        for (x, y, k, rot) in self.pts:
            if not v.contains(x, y):
                continue
            if (x, y) == (ox, oy):
                draw_block(c, res, x, y, FB, k, rot, a, 1.0, 0.7)
                continue
            d = math.hypot(x - ox, y - oy)
            if d > R:
                continue
            g = min(1.0, (R - d) / 260.0)
            sc = 1.0 + 0.25 * (1 - ease_out_cubic(g))
            draw_block(c, res, x, y, FB, k, rot, a * min(1.0, g * 2.2), sc, 0.55 if near else 0.0)


# ------------------------------------------------------------------ the bands and the fixed lines
class Band(Item):
    """Bottom: from y down, the plain boards in deep night (opaque: nothing behind the captions).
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
            mp = paint((70, 76, 104), 1.0)
            mp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(r, mp)
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 70), (0, 0, 0, 120), (0, 0, 0, 160)], [0.0, 0.4, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(0, 0, 0, 90), (0, 0, 0, 20)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long, in light type on the shaded boards."""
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
            dtext(c, res, s, x, y, fs, "labs", paint((236, 230, 220), 0.95), 0.02, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def computer_paths(cx, top, w, h):
    """A child's crayon drawing of a boxy 1980s graphics computer: the monitor, its screen, a neck, a base, and a
    keyboard; returns (paths, the screen's rect)."""
    x0, x1 = cx - w / 2, cx + w / 2
    y0, y1 = top, top + h
    mon = wobble_path(rrect_pts(x0, y0, x1, y1, h * 0.08), 11, amp=9.0, closed=True)
    m = w * 0.075
    sx0, sy0, sx1, sy1 = x0 + m, y0 + m, x1 - m, y1 - m * 1.6
    scr = wobble_path(rrect_pts(sx0, sy0, sx1, sy1, h * 0.05), 12, amp=7.0, closed=True)
    nk = wobble_path([(cx - w * 0.07, y1), (cx - w * 0.1, y1 + h * 0.16), (cx + w * 0.1, y1 + h * 0.16),
                      (cx + w * 0.07, y1)], 13, amp=5.0)
    base = wobble_path(rrect_pts(cx - w * 0.3, y1 + h * 0.16, cx + w * 0.3, y1 + h * 0.25, h * 0.03), 14, amp=5.0,
                       closed=True)
    knob = skia.Path()
    knob.addCircle(x1 - m * 0.55, y1 - m * 0.8, w * 0.012)
    return [mon, scr, nk, base, knob], (sx0, sy0, sx1, sy1)


def build_film(doc):
    global DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.0, 1.0, 1.02), grain=0.016, glow=0.10, vignette=0.32,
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
    t1_seven, t1_billion, t1_disney, t1_two = W(1, "Seven"), W(1, "billion"), W(1, "Disney"), W(1, "two")
    t2_twenty, t2_steve, t2_ten, t2_million = W(2, "Twenty"), W(2, "Steve"), W(2, "ten"), W(2, "million")
    t3_nine, t3_lucas, t3_comp = W(3, "nineteen"), W(3, "Lucasfilm's"), W(3, "computer")
    t4_half, t4_lucas, t4_half2, t4_comp = W(4, "Half"), W(4, "Lucasfilm,"), W(4, "half", nth=1), W(4, "company.")
    t5_plan, t5_sell, t5_graph, t5_comp = W(5, "plan:"), W(5, "sell"), W(5, "graphics"), W(5, "computers.")
    t6_hard, t6_strug, t6_short, t6_tin, t6_oscar = (W(6, "hardware"), W(6, "struggled,"), W(6, "short"), W(6, "Tin"),
                                                     W(6, "Oscar."))
    t7_nine, t7_toy, t7_first, t7_comp, t7_feat = (W(7, "nineteen"), W(7, "Toy"), W(7, "first"),
                                                   W(7, "computer-animated"), W(7, "feature."))
    t8_stock, t8_jobs, t8_half, t8_pixar = W(8, "stock,"), W(8, "Jobs"), W(8, "half"), W(8, "Pixar.")
    t9_hund, t9_disney, t9_more, t9_any = W(9, "hundred"), W(9, "Disney"), W(9, "more"), W(9, "anyone.")
    t10_price, t10_seven, t10_times, t10_paid = W(10, "price:"), W(10, "seven"), W(10, "times"), W(10, "paid.")
    t11_lesson, t11_asset, t11_team, t11_tech, t11_right = (W(11, "lesson:"), W(11, "asset"), W(11, "team"),
                                                            W(11, "technology,"), W(11, "right"))
    t12_from, t12_ten, t12_to = W(12, "From"), W(12, "ten"), W(12, "to...")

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
    add(Type(X1, A, [
        dict(text=F.A_KICK, dy=330, size=250, kind="cm", track=0.06, max_w=3600),
        dict(text=F.A_BIG, dy=1900, size=1500, kind="cr", font="fig", max_w=3700),
        dict(text=F.A_BIG2, dy=2560, size=560, kind="cw", font="fig", track=0.04, max_w=3700),
        dict(text=F.A_DATE, dy=2920, size=215, kind="cm", track=0.06, max_w=3600),
        dict(text=F.A_Q1, dy=3560, size=330, kind="cw", track=0.02, max_w=3700),
        dict(text=F.A_Q2, dy=4040, size=380, kind="cw", font="fig", track=0.01, max_w=3700),
        dict(text=F.A_Q_NOTE, dy=4330, size=200, kind="cm", track=0.08),
    ]))
    wq2 = min(mw(F.A_Q2, 380, "fig", 0.01), 3700)
    BA = (X1 - 820, A + 4880)
    add(Block(BA[0], BA[1], 640, v=0, rot=-4.0, pulse=(t1_seven - 0.05,)))
    add(Type(BA[0] + 440, A, [dict(text=F.A_KEY, dy=4950, size=250, kind="cw", align="left", track=0.03)]))
    sq2 = 380 * min(1.0, 3700 / mw(F.A_Q2, 380, "fig", 0.01))
    pre = F.A_Q2[:F.A_Q2.index("$10M")]
    xu = X1 - wq2 / 2 + mw(pre, sq2, "fig", 0.01) + mw("$10M", sq2, "fig", 0.01) / 2
    add(Mark("underline", xu, A + 4110, mw("$10M", sq2, "fig", 0.01) + 60, 0, -1.0, dur=0.01, width=26, rgb=CR))
    bA = (X1 - 1980, A - 40, X1 + 1980, A + 5300)
    pools.append((X1, A + 1900, 2900, 2400, (206, 190, 172)))
    pools.append((X1, A + 4300, 2900, 1800, (198, 182, 164)))
    own_since("A", mark)

    # ============================================================ B 1986 (lines 2, 3)
    mark = len(film.items)
    B = 6700.0
    t_drop = max(L(2) + 0.25, t2_twenty + 0.25)
    add(Block(X1, B + 800, 1300, t_in=t_drop, v=0, rot=3.0, ghost=L(2) - 0.2))
    add(Type(X1, B, [
        dict(text=F.B_BIG, dy=3080, size=980, kind="cr", font="fig", t=t2_ten - 0.03, ph=True, max_w=3700),
        dict(text=F.B_WHO, dy=3560, size=300, kind="cw", t=t2_steve - 0.1, wipe=True, track=0.04, max_w=3700),
        dict(text=F.B_KEY, dy=3880, size=190, kind="cm", t=t2_million + 0.15, wipe=True, track=0.06),
        dict(text=F.B_T1, dy=4720, size=520, kind="cw", font="fig", t=t3_lucas - 0.15, wipe=True, wdur=0.3,
             track=0.02, max_w=3700),
        dict(text=F.B_T2, dy=5350, size=470, kind="cw", font="fig", t=t3_comp - 0.15, wipe=True, wdur=0.35,
             track=0.02, max_w=3700),
        dict(text=F.B_NOTE, dy=5700, size=200, kind="cm", t=E(3) - 0.35, wipe=True, track=0.06),
    ]))
    w_who = mw(F.B_WHO, 300, "lab", 0.04)
    w_86 = mw(F.B_YEAR, 300, "lab", 0.04)
    add(Mark("underline", X1 + w_who / 2 - w_86 / 2, B + 3620, w_86 + 60, 0, t3_nine, dur=0.3, width=28, rgb=CR))
    bB2 = (X1 - 1980, B - 40, X1 + 1980, B + 4000)
    bB3 = (X1 - 1980, B - 40, X1 + 1980, B + 5850)
    pools.append((X1, B + 1500, 2900, 2400, (206, 190, 172)))
    pools.append((X1, B + 4600, 2900, 2000, (198, 182, 164)))
    own_since("B", mark)

    # ============================================================ C THE SPLIT (line 4)
    mark = len(film.items)
    C = 13900.0
    add(Type(X1, C, [dict(text=F.C_HEAD, dy=330, size=270, kind="cm", t=L(4) - 0.3, wipe=True, track=0.06)]))
    SX = 1000.0
    add(Split(X1, C + 1500, 1300, t4_half - 0.04, SX - 325, v=0))
    add(Type(X1 - SX, C, [
        dict(text=F.C_L, dy=3200, size=820, kind="cr", font="fig", t=t4_half + 0.05, ph=True, ph_t=L(4) - 0.2),
        dict(text=F.C_L_SUB1, dy=3560, size=230, kind="cm", t=t4_lucas - 0.2, wipe=True, track=0.06),
        dict(text=F.C_L_SUB2, dy=3920, size=320, kind="cw", t=t4_lucas - 0.15, wipe=True, track=0.03, max_w=1850),
    ], w=1900))
    add(Type(X1 + SX, C, [
        dict(text=F.C_R, dy=3200, size=820, kind="cr", font="fig", t=t4_half2 - 0.02, ph=True, ph_t=L(4) - 0.2),
        dict(text=F.C_R_SUB1, dy=3560, size=230, kind="cm", t=t4_half2 + 0.1, wipe=True, track=0.06),
        dict(text=F.C_R_SUB2, dy=3920, size=320, kind="cw", t=t4_comp - 0.2, wipe=True, track=0.03, max_w=1850),
    ], w=1900))
    add(Type(X1, C, [dict(text=F.C_SRC, dy=4280, size=175, kind="cm", t=t4_comp + 0.2, track=0.05, max_w=3700)]))
    bC = (X1 - 1980, C - 40, X1 + 1980, C + 4420)
    pools.append((X1, C + 2100, 2900, 2800, (204, 188, 170)))
    own_since("C", mark)

    # ============================================================ D THE PLAN (line 5, line 6's first half)
    mark = len(film.items)
    D = 13900.0
    cpaths, (sx0, sy0, sx1, sy1) = computer_paths(X2, D + 250, 2900, 2050)
    add(Mark("paths", X2, D + 1500, 1700, 1500, L(5) - 0.15, dur=max(0.9, t5_comp - L(5) + 0.1), width=40, rgb=CW,
             paths=cpaths))
    scx, scy = (sx0 + sx1) / 2, (sy0 + sy1) / 2
    add(Type(scx, scy, [
        dict(text=F.E_HW, dy=-40, size=330, kind="cn", t=t6_hard - 0.1, wipe=True, track=0.04),
        dict(text=F.E_HW2, dy=480, size=520, kind="cn", font="fig", t=t6_strug - 0.05, wipe=True, wdur=0.3, track=0.02,
             max_w=sx1 - sx0 - 200),
    ], w=sx1 - sx0))
    add(Type(X2, D, [
        dict(text=F.D_HEAD, dy=3330, size=260, kind="cm", t=t5_plan - 0.2, wipe=True, track=0.06),
        dict(text=F.D_T1, dy=3820, size=400, kind="cw", t=t5_sell - 0.12, wipe=True, track=0.03),
        dict(text=F.D_T2, dy=4420, size=480, kind="cw", font="fig", t=t5_graph - 0.1, wipe=True, wdur=0.35, track=0.02,
             max_w=3700),
        dict(text=F.D_NOTE + F.DOT + F.D_SRC, dy=4760, size=175, kind="cm", t=t5_comp + 0.1, track=0.05, max_w=3700),
    ]))
    wd2 = min(mw(F.D_T2, 480, "fig", 0.02), 3700)
    add(Mark("strike", X2, D + 4250, wd2 + 120, 0, t6_strug + 0.05, dur=0.3, width=34, rgb=CN))
    bD = (X2 - 1980, D - 40, X2 + 1980, D + 4900)
    pools.append((X2, D + 1500, 2900, 2400, (204, 188, 170)))
    pools.append((X2, D + 4000, 2900, 1700, (198, 182, 164)))
    own_since("D", mark)

    # ============================================================ E THE PIVOT (line 6's second half)
    mark = len(film.items)
    E6 = 7300.0
    add(Type(X2, E6, [
        dict(text=F.E_T1, dy=1180, size=820, kind="cw", font="fig", t=t6_tin - 0.08, wipe=True, wdur=0.28, track=0.03),
        dict(text=F.E_T1_SUB, dy=1580, size=230, kind="cm", t=t6_tin + 0.25, wipe=True, track=0.06),
    ]))
    wtin = mw(F.E_T1, 820, "fig", 0.03)
    add(Mark("capsule", X2, E6 + 880, wtin + 420, 1000, t6_short - 0.3, dur=0.45, width=36, rgb=CW, seed=3))
    add(Mark("star", X2, E6 + 2750, 760, 0, t6_oscar - 0.45, dur=0.4, width=44, rgb=CY, seed=5))
    add(Type(X2, E6, [
        dict(text=F.E_T2, dy=4080, size=600, kind="cr", font="fig", t=t6_oscar - 0.05, ph=False, track=0.02,
             max_w=3700),
        dict(text=F.E_T2_SUB, dy=4440, size=230, kind="cm", t=t6_oscar + 0.25, track=0.06),
    ]))
    bE = (X2 - 1980, E6 - 40, X2 + 1980, E6 + 4600)
    pools.append((X2, E6 + 1300, 2900, 2200, (206, 190, 172)))
    pools.append((X2, E6 + 3600, 2900, 1900, (198, 182, 164)))
    own_since("E", mark)

    # ============================================================ F 1995 (line 7)
    mark = len(film.items)
    F7 = 0.0
    add(Type(X2, F7, [
        dict(text=F.F_YEAR, dy=1250, size=1100, kind="cr", font="fig", t=t7_nine - 0.05, ph=True, ph_t=L(7) - 0.3),
        dict(text=F.F_T1, dy=2200, size=720, kind="cw", font="fig", t=t7_toy - 0.08, wipe=True, wdur=0.3, track=0.03,
             max_w=3700),
        dict(text=F.F_T2, dy=2840, size=340, kind="cw", t=t7_first - 0.15, wipe=True, track=0.04),
        dict(text=F.F_T3, dy=3400, size=430, kind="cw", font="fig", t=t7_comp - 0.1, wipe=True, wdur=0.35, track=0.02,
             max_w=3700),
        dict(text=F.F_T4, dy=3940, size=430, kind="cr", font="fig", t=t7_feat - 0.12, wipe=True, track=0.03),
        dict(text=F.F_SRC, dy=4280, size=175, kind="cm", t=t7_feat + 0.3, track=0.05, max_w=3700),
    ]))
    wft2 = mw(F.F_T2, 340, "lab", 0.04)
    w_first = mw("THE FIRST", 340, "lab", 0.04) - mw("THE ", 340, "lab", 0.04)
    add(Mark("underline", X2 - wft2 / 2 + mw("THE ", 340, "lab", 0.04) + w_first / 2, F7 + 2910, w_first + 60, 0,
             t7_first + 0.15, dur=0.3, width=26, rgb=CR))
    bF = (X2 - 1980, F7 - 40, X2 + 1980, F7 + 4420)
    pools.append((X2, F7 + 1500, 2900, 2200, (206, 190, 172)))
    pools.append((X2, F7 + 3500, 2900, 1700, (198, 182, 164)))
    own_since("F", mark)

    # ============================================================ G THE DEAL (lines 8, 9)
    mark = len(film.items)
    G = -8000.0
    t_g9 = L(9) - 0.1                                    # line 9 frames the lower half: the upper part goes
    g8_mark = len(film.items)
    add(Type(X2, G, [dict(text=F.G_HEAD, dy=420, size=400, kind="cw", font="fig", t=L(8) - 0.05, wipe=True, track=0.03)]))
    TW, TH = 760.0, 430.0
    ty = G + 1150
    add(Ticket(X2 - 1460, ty, TW, TH, F.G_TK_P, L(8) + 0.25, size=190))
    add(Mark("arrow", X2 - 1000, ty, 300, 0, L(8) + 0.5, dur=0.25, width=26, rgb=CW))
    add(Ticket(X2 - 230, ty, TW - 80, TH, F.G_TK_D, t8_stock - 0.15, size=170))
    add(Ticket(X2 + 580, ty, TW - 80, TH, F.G_TK_D, t8_stock - 0.05, size=170))
    add(Ticket(X2 + 1390, ty, TW - 80, TH, F.G_TK_FRAC, t8_stock + 0.05, frac=0.3, size=170))
    add(Type(X2, G, [
        dict(text=F.G_RATIO, dy=2020, size=380, kind="cr", font="fig", t=t8_stock + 0.1, track=0.02),
        dict(text=F.G_RATIO2, dy=2350, size=240, kind="cw", t=t8_stock + 0.25, wipe=True, track=0.05),
    ]))
    PX, PY, PR_ = X2 - 1050, G + 3250, 620.0
    add(Pie(PX, PY, PR_, F.JOBS_PIXAR_PCT / 100, t8_jobs - 0.2, t8_half - 0.2))
    add(Type(X2 + 700, G, [
        dict(text=F.G_PCT, dy=3350, size=600, kind="cr", font="fig", t=t8_half, ph=True, ph_t=t8_jobs - 0.2,
             max_w=1950),
        dict(text=F.G_PCT_SUB, dy=3700, size=250, kind="cw", t=t8_pixar - 0.15, wipe=True, track=0.04, max_w=1950),
        dict(text=F.G_SRC8, dy=3980, size=160, kind="cm", t=t8_pixar + 0.1, track=0.05, max_w=1950),
    ], w=2000))
    for it in film.items[g8_mark:]:
        it.t_out = t_g9
    add(Type(X2, G, [
        dict(text=F.G_SH, dy=5250, size=860, kind="cr", font="fig", t=t9_hund - 0.03, ph=True, ph_t=L(9) - 0.2,
             max_w=3700),
        dict(text=F.G_SH_SUB, dy=5650, size=260, kind="cw", t=t9_disney - 0.1, wipe=True, track=0.04, max_w=3700),
        dict(text=F.G_TOP, dy=6300, size=330, kind="cw", font="fig", t=t9_more - 0.1, wipe=True, wdur=0.4,
             track=0.02, max_w=3700),
        dict(text=F.G_TOP_SUB, dy=6720, size=290, kind="cr", t=t9_any - 0.05, wipe=True, track=0.04, max_w=3700),
        dict(text=F.G_SRC9, dy=7020, size=165, kind="cm", t=t9_any + 0.25, track=0.05, max_w=3700),
    ]))
    wtop = min(mw(F.G_TOP, 330, "fig", 0.02), 3700)
    add(Mark("underline", X2, G + 6400, wtop + 140, 0, t9_any + 0.05, dur=0.3, width=28, rgb=CR))
    bG8 = (X2 - 1980, G - 40, X2 + 1980, G + 4100)
    bG9 = (X2 - 1980, G + 3600, X2 + 1980, G + 7150)
    pools.append((X2, G + 1600, 2900, 2200, (206, 190, 172)))
    pools.append((X2, G + 5600, 2900, 2200, (198, 182, 164)))
    own_since("G", mark)

    # ============================================================ H THE FIELD (line 10; true scale)
    mark = len(film.items)
    HY0 = -3700.0                                        # the field's top; 37 x 20 blocks below it
    fld = add(Field(X1 - F.COLS * FP / 2, HY0, L(10) - 0.3, t10_price - 0.15, t10_seven - 0.12))
    fr = fld.rect()
    ox, oy = fld.one[0], fld.one[1]
    add(Mark("ring", ox, oy, FB * 2.0, FB * 2.0, L(10) - 0.25, dur=0.3, width=12, rgb=CR, min_px=2.6, seed=7))
    add(Type(fr.right() - 120, fr.bottom(), [
        dict(text=F.H_ONE2, dy=250, size=150, kind="cw", align="right", t=L(10) - 0.2, wipe=True, track=0.05),
        dict(text=F.H_ONE3, dy=460, size=170, kind="cr", align="right", t=L(10) - 0.05, wipe=True, track=0.04),
    ], w=1600))
    add(Type(X1, fr.top(), [
        dict(text=F.H_BIG, dy=-1050, size=1050, kind="cr", font="fig", t=t10_seven - 0.03, ph=True, max_w=3700),
        dict(text=F.H_ALL2, dy=-560, size=300, kind="cw", font="fig", t=t10_seven + 0.15, wipe=True, wdur=0.4,
             track=0.02, max_w=3700),
        dict(text=F.H_KEY, dy=-230, size=200, kind="cm", t=t10_times + 0.05, wipe=True, track=0.04, max_w=3700),
    ]))
    add(Type(X1, fr.bottom(), [
        dict(text=F.H_NOTE, dy=820, size=180, kind="cm", t=t10_paid, track=0.04, max_w=3700),
    ]))
    bH1 = (fr.right() - 120 - mw(F.H_ONE3, 170, "lab", 0.04) - 260, oy - 190, fr.right() + 110, fr.bottom() + 540)
    bH = (X1 - 1980, fr.top() - 1900, X1 + 1980, fr.bottom() + 920)
    pools.append((X1, (bH[1] + bH[3]) / 2, 3000, 2900, (196, 182, 166)))
    own_since("H", mark)
    assert H_ok(F.H_ALL2, F.H_ALL)

    # ============================================================ I THE LESSON (line 11)
    mark = len(film.items)
    I = 300.0
    add(Type(X0, I, [
        dict(text=F.I_HEAD, dy=400, size=270, kind="cm", t=t11_lesson - 0.3, wipe=True, track=0.1),
        dict(text=F.I_T1, dy=1180, size=480, kind="cw", t=min(t11_asset - 0.15, L(11) + 0.45), wipe=True, track=0.03),
        dict(text=F.I_T2, dy=1900, size=560, kind="cw", font="fig", t=t11_team - 0.15, wipe=True, wdur=0.45, track=0.02,
             max_w=3700),
        dict(text=F.I_T3, dy=2900, size=640, kind="cr", font="fig", t=t11_right - 0.2, wipe=True, wdur=0.35, track=0.02,
             max_w=3700),
        dict(text=F.I_NOTE, dy=3420, size=200, kind="cm", t=E(11) - 0.35, track=0.08),
    ]))
    w_rm = min(mw(F.I_T3, 640, "fig", 0.02), 3700)
    add(Mark("underline", X0, I + 3010, w_rm + 140, 0, t11_right + 0.35, dur=0.35, width=30, rgb=CR))
    add(Mark("arrow", X0, I + 2000, 0, 330, t11_tech + 0.1, dur=0.25, width=30, rgb=CW))
    bI = (X0 - 1980, I - 40, X0 + 1980, I + 3580)
    pools.append((X0, I + 1700, 2900, 2400, (206, 190, 172)))
    own_since("I", mark)

    # ============================================================ decor (always there; no type on it)
    add(Prop("rug", X1 + 3050, 12400, 3300, 2048 / 1400, rot=8.0, shadow=0.35, full=2048, kind="flat"))
    add(Prop("crayon_white", X1 - 1650, B + 2400, 860, 1024 / 160, rot=62.0, shadow=0.6))
    add(Prop("crayon_blue", X2 + 1750, D + 2600, 860, 1024 / 160, rot=-71.0, shadow=0.6))
    add(Prop("crayon_yellow", X2 - 1650, E6 + 2600, 860, 1024 / 160, rot=118.0, shadow=0.6))
    add(Prop("marble", X2 + 1600, F7 + 1500, 190, 1.0, shadow=0.6, full=256, kind="round"))
    add(Prop("marble", X2 + 1780, F7 + 1730, 150, 1.0, rot=70.0, shadow=0.6, full=256, kind="round"))
    add(Prop("crayon_red", X0 + 1600, I + 3900, 860, 1024 / 160, rot=12.0, shadow=0.6))
    for k, (bx, by, bs, rot) in enumerate([(X1 + 2500, C + 900, 520, 14.0), (X1 + 2650, C + 1500, 520, -7.0),
                                           (X0 + 2300, I - 800, 480, 21.0), (X2 - 2350, G + 4600, 480, -12.0),
                                           (X1 - 2450, 6100, 460, 33.0)]):
        add(Block(bx, by, bs, v=k + 1, rot=rot, shadow=0.7))

    board = Floor()
    film.items[film.items.index(film.board)] = board
    film.board = board
    add(Night(pools))

    # ============================================================ camera
    lightA = mid(bA)
    frame(0.0, *bA, rot=-0.10, light=lightA)
    frame(t1_billion, *sh(bA, 0.0, 20.0), rot=-0.06, k=1.01, light=lightA)
    frame(E(1) + 0.05, *sh(bA, 0.0, 45.0), rot=-0.03, k=1.02, light=lightA)
    frame(L(2) + 0.4, *bB2, rot=0.06, light=mid(bB2))
    frame(E(2) + 0.05, *sh(bB2, 0.0, 25.0), rot=0.03, k=1.012, light=mid(bB2))
    frame(L(3) + 0.35, *bB3, rot=-0.05, light=mid(bB3))
    frame(E(3) + 0.05, *sh(bB3, 0.0, 15.0), rot=-0.03, k=1.008, light=mid(bB3))
    frame(L(4) + 0.4, *bC, rot=0.04, light=mid(bC))
    frame(E(4) + 0.05, *sh(bC, 0.0, 20.0), rot=0.02, k=1.008, light=mid(bC))
    frame(L(5) + 0.35, *bD, rot=-0.05, light=mid(bD))
    frame(t6_strug + 0.25, *sh(bD, 0.0, 15.0), rot=-0.03, k=1.01, light=mid(bD))
    frame(t6_short + 0.3, *bE, rot=0.05, light=mid(bE))
    frame(E(6) + 0.05, *sh(bE, 0.0, 15.0), rot=0.03, k=1.01, light=mid(bE))
    frame(L(7) + 0.35, *bF, rot=-0.04, light=mid(bF))
    frame(E(7) + 0.05, *sh(bF, 0.0, 20.0), rot=-0.02, k=1.01, light=mid(bF))
    frame(L(8) + 0.4, *bG8, rot=0.04, light=mid(bG8))
    frame(E(8) + 0.02, *sh(bG8, 0.0, 15.0), rot=0.03, k=1.01, light=mid(bG8))
    frame(L(9) + 0.35, *bG9, rot=-0.04, light=mid(bG9))
    frame(E(9) + 0.02, *sh(bG9, 0.0, 15.0), rot=-0.02, k=1.01, light=mid(bG9))
    # the dive into the one block, the rise over the field
    frame(L(10) + 0.1, *bH1, rot=-0.08, zmax=2.6, light=(ox + 400, oy), strength=0.2)
    frame(t10_price + 0.1, *bH1, rot=-0.06, zmax=2.6, k=0.95, light=(ox + 400, oy), strength=0.2)
    frame(t10_seven - 0.06, *bH, rot=0.02, k=1.0, light=mid(bH), strength=0.12)
    frame(E(10) - 0.1, *sh(bH, 0.0, 40.0), rot=0.03, k=1.004, light=mid(bH), strength=0.12)
    frame(L(11) + 0.35, *bI, rot=-0.05, light=mid(bI))
    t_go = E(11) + 0.08
    frame(t_go, *sh(bI, 0.0, 25.0), rot=-0.03, k=1.012, light=mid(bI))
    t_A = E(12) + 0.15
    frame(t_A, *bA, rot=-0.10, light=lightA)
    # away windows: a cluster is hidden until the camera comes, and fades once it has gone
    leave = dict(A=[(L(2) + 0.1, L(12) + 0.2)],
                 B=[(-10.0, L(2) - 0.35), (L(4) + 0.15, None)],
                 C=[(-10.0, L(4) - 0.35), (L(5) + 0.15, None)],
                 D=[(-10.0, L(5) - 0.4), (t6_strug + 0.45, None)],
                 E=[(-10.0, t6_strug - 0.2), (L(7) + 0.15, None)],
                 F=[(-10.0, L(7) - 0.35), (L(8) + 0.15, None)],
                 G=[(-10.0, L(8) - 0.35), (L(10) - 0.38, None)],
                 H=[(-10.0, L(10) - 0.45), (L(11) + 0.1, None)],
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
    film.cue("impact", t1_seven + 0.02, 0.08)
    film.cue("stamp", t2_ten + 0.02, 0.18)
    film.cue("stamp", t7_nine + 0.02, 0.18)
    film.cue("stamp", t9_hund + 0.02, 0.2)
    film.cue("impact", t10_seven + 0.02, 0.1)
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
    marks = [it for it in film.items if isinstance(it, (Mark, Ticket, Pie))]
    writes = []
    for it in film.items:
        if isinstance(it, Type):
            for r in it.rows:
                if r.get("t") is not None and r.get("wipe") and r["t"] > 0.2:
                    writes.append((r["t"], r.get("wdur", 0.32), r["size"]))
    drops = [(it.t_drop, it.s) for it in film.items if isinstance(it, Block) and it.t_drop > 0]
    film._sound = dict(sections=(L(2), L(5), L(8), L(11)), t_A=t_A,
                       marks=[(m.t_in, getattr(m, "dur", 0.3), getattr(m, "t_back", None), type(m).__name__)
                              for m in marks],
                       writes=writes, drops=drops, split=t4_half - 0.04, field=(t10_price - 0.15, t10_seven - 0.12),
                       chime=[t6_oscar + 0.02, t10_seven + 0.05],
                       subs=(t1_seven + 0.02, t2_ten + 0.02, t7_nine + 0.02, t9_hund + 0.02, t10_seven + 0.02),
                       pulse=[t1_seven - 0.05])
    film._hits = dict(t0=0.0, l1=E(1) - 0.05, l2=E(2) - 0.05, l3=E(3) - 0.05, l4=E(4) - 0.05, l5=E(5) - 0.05,
                      l6a=t6_strug + 0.3, l6=E(6) - 0.05, l7=E(7) - 0.05, l8=E(8) - 0.05, l9=E(9) - 0.05,
                      l10a=L(10) + 0.3, l10b=(t10_price + t10_seven) / 2, l10c=t10_seven + 0.1, l10=E(10) - 0.05,
                      l11=E(11) - 0.05, glide=(t_go + t_A) / 2, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film


def H_ok(a, b):
    return a.split()[0] == "740" and "$7.4 BILLION" in b
