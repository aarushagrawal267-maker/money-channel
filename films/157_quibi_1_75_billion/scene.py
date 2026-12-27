"""157: WHY DID QUIBI FAIL? $1.75 BILLION, SHUT DOWN IN 6 MONTHS.  Vertical Short (1080x1920) on this film's own
world, THE DARK STAGE: a Hollywood soundstage floor at night seen from above, charcoal-painted concrete with joints and
dolly scuffs (make_board.py floor.png), warm work-light pools on each set-up and a GHOST LIGHT (a bare bulb in a wire
cage on a stand, the light a stage keeps on when everyone has gone). The big words are white FLOOR PAINT (Big Shoulders
Display), the key figures in safety yellow; labels are strips of coloured SPIKE TAPE (Space Mono) and black
label-maker tape (Space Grotesk); the clapperboard is chalked (Caveat).

  TRUE SCALE  the $1.75 billion: 1,750 film cans on the floor, one per $1 million (50 to a row): 1,000 roll in for
              the 2018 round, 750 for March 2020; later the reported $350 million left to return lights up as 350 of
              them (the last 7 rows: a fifth of the field). The subscribers: a dashed tape bar for the reported 7.4
              million first-year goal and a solid stub for the reported ~450,000, on one scale (facts.SUBS_BAR_PX).
  THE TWIST   on 'dark' every work light cuts out and only the ghost light stays on; then the phone wakes with a
              free vertical feed, whose last card is this film's own first frame ('YOU ARE HERE').
  FIGURES     every figure comes from facts.py; a figure appears whole on its spoken word (a dim placeholder before
              it), never rolling, never typed on.
  Layout (x right, y down, world px):
      HOOK    question, $1.75 BILLION RAISED (x 0, y -2950..1150)                             1, 14 (loop)
      SLATE   the clapperboard and the founders' line (x 0, y 2000..5300)                     2
      CANS    the 1,750 film cans (x 0, y 6250..11000)                                        3, 8
      PHONE   the phone on the floor, the ghost light at its upper left (x 5600, y 5900..10400) 4-5, 9-12
      BARS    the tape bars (x 2800, y 12500..15900)                                          6-7
      LESSON  the lesson (x 5600, y -1400..3000)                                              13-14
Camera: HOOK (frame 0) -> SLATE -> CANS -> PHONE -> BARS -> CANS -> PHONE + ghost light (the blackout) -> into the
phone -> LESSON -> the frame-0 key; the last 0.6 s hold it frame by frame (handheld wobble cancelled, as in films
128-156). Everything in the frame-0 view is in its frame-0 state when the camera returns, so the last frame is the
first. Resting frames keep lettering between 8.5 % and 64 % of the height and 6 % and 86.5 % of the width; Band
redraws the plain floor below 65.5 % and a dark fade above 6.1 % (captions, fixed lines, the player's icons).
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
BG = (7, 7, 8)                    # beyond the stage
DIM = (3, 3, 4)
PAINT = (240, 236, 224)           # floor paint
PAINT_Y = (255, 205, 40)          # safety yellow: the key figures
MUTE = (184, 178, 166)            # small notes (paint-grey)
GHOSTC = (140, 134, 124)          # placeholders
CHALK = (244, 243, 236)
INK = (22, 22, 26)                # ink on tape
TAPE_PINK = (255, 72, 148)
TAPE_GREEN = (72, 226, 122)
TAPE_BLUE = (64, 172, 255)
TAPE_ORANGE = (255, 132, 44)
TAPE_YELLOW = (250, 224, 56)
TAPE_WHITE = (236, 233, 222)
WARM = (255, 186, 112)            # work lights, the ghost light
FEED = [(255, 64, 160), (40, 210, 255), (150, 255, 90), (255, 150, 40), (170, 110, 255)]

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.64
LEFT_F, RIGHT_F = 0.06, 0.865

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


def torn(x0, y0, x1, y1, seed, teeth=7.0):
    """A tape strip's outline: straight long edges, torn (zig-zag) short ends."""
    p = skia.Path()
    h = y1 - y0
    n = max(4, int(h / 26))
    p.moveTo(x0, y0)
    p.lineTo(x1, y0)
    for k in range(1, n + 1):
        p.lineTo(x1 + (teeth if k % 2 else -teeth) * (0.6 + 0.8 * hsh(k, seed)), y0 + h * k / n)
    p.lineTo(x0, y1)
    for k in range(n - 1, 0, -1):
        p.lineTo(x0 + (teeth if k % 2 else -teeth) * (0.6 + 0.8 * hsh(k, seed + 3)), y0 + h * k / n)
    p.close()
    return p


def shifted(path, dx, dy):
    q = skia.Path(path)
    q.offset(dx, dy)
    return q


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


def tape_layer(c, res, path, rgb, a, seed=0):
    """Fill path with tape: the colour, the crepe (overlay), a soft sheen; and a faint lifted shadow."""
    c.drawPath(shifted(path, 10, 16), paint((0, 0, 0), 0.45 * a, blur=14))
    c.drawPath(path, paint(rgb, a))
    b = path.computeTightBounds()
    c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
    cp = skia.Paint(); cp.setBlendMode(skia.BlendMode.kOverlay); cp.setAlphaf(min(1.0, a))
    tile_rect(c, tex(res, "crepe", 512), b, BOARD.CREPE_W, ox=seed * 137.0, p=cp)
    c.drawRect(b, lin(b.left(), b.top(), b.left(), b.bottom(), [(255, 255, 255, int(40 * a)), (255, 255, 255, 0),
                                                                (0, 0, 0, int(30 * a))], [0.0, 0.45, 1.0]))
    c.restore()


# ------------------------------------------------------------------ the stage floor
JOINT = 6000.0


class Floor(Item):
    """The board: the stage floor, edge to edge, with its saw-cut joints."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        tile_rect(c, tex(res, "floor", 1024), v, BOARD.FLOOR_W)
        c.drawRect(v, _mul((150, 150, 150)))                          # the stage at night (lights add back)
        jp = paint((14, 13, 12), 0.75, stroke=16)
        hp = paint((120, 116, 108), 0.25, stroke=6)
        x = math.floor(v.left() / JOINT) * JOINT
        while x < v.right():
            c.drawLine(x, v.top(), x, v.bottom(), jp)
            c.drawLine(x + 12, v.top(), x + 12, v.bottom(), hp)
            x += JOINT
        y = math.floor((v.top() - 3000) / JOINT) * JOINT + 3000
        while y < v.bottom():
            c.drawLine(v.left(), y, v.right(), y, jp)
            c.drawLine(v.left(), y + 12, v.right(), y + 12, hp)
            y += JOINT


def _mul(rgb):
    p = paint(rgb, 1.0)
    p.setBlendMode(skia.BlendMode.kMultiply)
    return p


class Lights(Item):
    """Warm work-light pools on the floor (additive); keys per pool."""
    z = -90

    def __init__(self, pools):
        super().__init__(-5.0, None, None, False)
        self.pools = pools                    # [(x, y, r, rgb, amp, sy, keys)]

    def draw(self, c, res, t):
        for (x, y, r, rgb, amp, sy, keys) in self.pools:
            k = keyed(keys, t)
            if k > 0.01:
                add_glow(c, x, y, r, rgb, amp * k, sy)


class FeedGlow(Item):
    """The colour the phone's feed throws on the floor round it (from t_on), above the blackout."""
    z = 88.5

    def __init__(self, x, y, r, t_on, swipes):
        super().__init__(t_on, None, None, False)
        self.x, self.y, self.r, self.swipes = x, y, r, swipes

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r)

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        k = ramp(t, self.t_in, 0.4)
        i = sum(1 for s in self.swipes if t >= s)
        rgb = FEED[i % len(FEED)] if i < len(self.swipes) else (255, 205, 40)
        add_glow(c, self.x, self.y, self.r, rgb, 0.16 * k, 1.15)
        add_glow(c, self.x, self.y, self.r * 0.55, (200, 220, 255), 0.10 * k, 1.2)


class Blackout(Item):
    """The work lights cut: the whole stage drops to dark from t0 (fast), back up from t1; holes of light round the
    ghost light (always) and the phone (from t_phone)."""
    z = 88

    def __init__(self, t0, t1, ghost, phone, t_phone, amount=0.84):
        super().__init__(-5.0, None, None, False)
        self.t0, self.t1, self.ghost, self.phone, self.t_phone, self.amount = t0, t1, ghost, phone, t_phone, amount

    def k(self, t):
        if t < self.t0:
            return 0.0
        if t < self.t1:
            return ramp(t, self.t0, 0.12)
        return 1 - ease_in_out(ramp(t, self.t1, 0.9))

    def draw(self, c, res, t):
        a = self.k(t) * self.amount
        if a <= 0.004:
            return
        v = res.view
        c.saveLayer(v, None)
        c.drawRect(v, paint((2, 2, 3), a))
        holes = [self.ghost]
        if t >= self.t_phone:
            x, y, r = self.phone
            holes.append((x, y, r * (0.35 + 0.65 * ease_out_cubic(ramp(t, self.t_phone, 0.5)))))
        for (x, y, r) in holes:
            p = rad(x, y, r, [(0, 0, 0, 255), (0, 0, 0, 200), (0, 0, 0, 0)], [0.0, 0.45, 1.0])
            p.setBlendMode(skia.BlendMode.kDstOut)
            c.drawCircle(x, y, r, p)
        c.restore()


# ------------------------------------------------------------------ props (still life on the floor)
class Cable(Item):
    """A stage cable lying on the floor: a thick soft-black rubber line with a dull highlight."""
    z = -80

    def __init__(self, pts, width=70.0, rgb=(20, 20, 22), seed=1):
        super().__init__(-5.0, None, None, False)
        self.width, self.rgb = width, rgb
        p = skia.Path()
        p.moveTo(*pts[0])
        for k in range(1, len(pts)):
            x0, y0 = pts[k - 1]
            x1, y1 = pts[k]
            mx, my = (x0 + x1) / 2, (y0 + y1) / 2
            dx, dy = x1 - x0, y1 - y0
            off = (hsh(k, seed) - 0.5) * 0.5
            p.quadTo(mx - dy * off, my + dx * off, x1, y1)
        self.path = p
        self.b = p.computeTightBounds()

    def bounds(self, res):
        return self.b.makeOutset(400, 400)

    def draw(self, c, res, t):
        c.drawPath(shifted(self.path, 18, 26), paint((0, 0, 0), 0.5, stroke=self.width, blur=20))
        c.drawPath(self.path, paint(self.rgb, 1.0, stroke=self.width))
        hl = shifted(self.path, -self.width * 0.18, -self.width * 0.22)
        c.drawPath(hl, paint((92, 92, 98), 0.45, stroke=self.width * 0.18))


class Sandbag(Item):
    """A two-pocket stage sandbag from above (orange canvas), with its handle."""
    z = -79

    def __init__(self, x, y, rot, w=900.0):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.rot, self.w = x, y, rot, w

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.w, self.x + self.w, self.y + self.w)

    def draw(self, c, res, t):
        w, h = self.w, self.w * 0.42
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w / 2 + 30, -h / 2 + 50, w / 2 + 30, h / 2 + 50), h * 0.45, h * 0.45),
                    paint((0, 0, 0), 0.55, blur=40))
        for sx in (-1, 1):
            r = skia.Rect.MakeLTRB(-w / 2 if sx < 0 else 20, -h / 2, -20 if sx < 0 else w / 2, h / 2)
            c.drawRRect(skia.RRect.MakeRectXY(r, h * 0.45, h * 0.45),
                        lin(0, -h / 2, 0, h / 2, [(196, 92, 30), (150, 62, 18), (104, 40, 12)]))
        c.drawRect(skia.Rect.MakeLTRB(-60, -h * 0.42, 60, h * 0.42), paint((40, 32, 26), 1.0))
        c.drawRect(skia.Rect.MakeLTRB(-150, -26, 150, 26), paint((30, 26, 22), 0.9))
        c.restore()


class AppleBox(Item):
    """A full apple box from above: pale ply top with two hand-holds, grain, dark edge."""
    z = -79

    def __init__(self, x, y, rot, w=1000.0, h=600.0):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.rot, self.w, self.h = x, y, rot, w, h

    def bounds(self, res):
        r = max(self.w, self.h)
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def draw(self, c, res, t):
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        c.drawRect(r.makeOffset(40, 60), paint((0, 0, 0), 0.6, blur=40))
        c.drawRect(r, lin(-w / 2, 0, w / 2, 0, [(150, 120, 84), (132, 104, 70), (146, 116, 80)]))
        for k in range(9):
            yy = -h / 2 + h * (k + 0.5) / 9
            c.drawLine(-w / 2 + 20, yy + 6 * math.sin(k), w / 2 - 20, yy - 6 * math.cos(k), paint((110, 84, 54), 0.35, stroke=6))
        c.drawRect(r, paint((70, 52, 34), 0.9, stroke=26))
        for sx in (-0.28, 0.28):
            hole = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(sx * w - 110, -45, sx * w + 110, 45), 45, 45)
            c.drawRRect(hole, paint((24, 18, 12), 1.0))
        c.restore()


class Spike(Item):
    """Small spike-tape marks on the floor (T, cross or L), the kind left from old set-ups."""
    z = -78

    def __init__(self, marks):
        super().__init__(-5.0, None, None, False)
        self.marks = marks                        # [(x, y, kind, rgb, rot)]

    def draw(self, c, res, t):
        v = res.view.makeOutset(400, 400)
        for k, (x, y, kind, rgb, rot) in enumerate(self.marks):
            if not v.contains(x, y):
                continue
            c.save(); c.translate(x, y); c.rotate(rot)
            L_, W_ = 260.0, 56.0
            parts = {"T": [(-L_ / 2, -W_ / 2, L_ / 2, W_ / 2), (-W_ / 2, -W_ / 2, W_ / 2, L_ * 0.8)],
                     "X": [(-L_ / 2, -W_ / 2, L_ / 2, W_ / 2), (-W_ / 2, -L_ / 2, W_ / 2, L_ / 2)],
                     "L": [(-L_ / 2, -W_ / 2, L_ / 2, W_ / 2), (-L_ / 2, -W_ / 2, -L_ / 2 + W_, L_ / 2)]}[kind]
            for j, (a, b, cc, d) in enumerate(parts):
                pth = torn(a, b, cc, d, k * 7 + j, 5.0)
                c.drawPath(pth, paint(mix(rgb, (60, 58, 54), 0.45), 0.85))
            c.restore()


# ------------------------------------------------------------------ type
class Paint(It):
    """Words in white floor paint. (x, y) = anchor (align) and BASELINE. land = t: from t_in a dim placeholder ph
    (if given) until t, then the text with a flash and a press-in; appear: 'wipe' (a roller wipe, left to right,
    digit-free text only), 'rise', or 'type' (digit-free text only)."""
    z = 70

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=PAINT, font="paint", align="center", track=0.01, land=None,
                 ph=None, appear="wipe", dur=0.35, max_w=None, t_out=None, away=None, sound=True, gain=0.08, z=None,
                 alpha=1.0):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.rgb, self.font = text, x, y, size, rgb, font
        self.align, self.track, self.land, self.ph, self.appear, self.dur = align, track, land, ph, appear, dur
        self.max_w, self.away, self.gain, self.alpha = max_w, away, gain, alpha
        if appear in ("wipe", "type") and t_in > 0 and land is None:
            assert not any(ch.isdigit() for ch in text), "figures land whole, never wiped or typed on"

    def sz(self):
        s = self.size
        if self.max_w:
            s = min(s, min(fit(x, self.max_w, self.font, self.track) for x in [self.text] + ([self.ph] if self.ph else [])))
        return s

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
                    clip = skia.Rect.MakeLTRB(x0 - 60, y - cap * 1.4, x0 - 60 + (w_full + 120) * u, y + s * 0.4)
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
        c.save()
        if clip is not None:
            c.clipRect(clip)
        if sc != 1.0:
            cx_, cy_ = x0 + w_full / 2, y - cap / 2
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        if is_ph:
            dtext(c, res, text, x0, y, s, self.font, paint(GHOSTC, 0.55 * a), self.track)
        else:
            dtext(c, res, text, x0, y, s, self.font, paint((0, 0, 0), 0.35 * a, blur=s * 0.06), self.track)
            dtext(c, res, text, x0, y, s, self.font, paint(self.rgb, 0.96 * a), self.track)
            if flash > 0.01:
                fp = paint((255, 255, 240), 0.6 * flash * a)
                fp.setBlendMode(skia.BlendMode.kScreen)
                dtext(c, res, text, x0, y, s, self.font, fp, self.track)
        c.restore()


class Note(It):
    """Small clean type (sources, notes): Space Grotesk, paint-grey, fades in."""
    z = 70

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=MUTE, font="ui", align="center", track=0.03, max_w=None,
                 t_out=None, away=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.text, self.x, self.y, self.size, self.rgb, self.font = text, x, y, size, rgb, font
        self.align, self.track, self.max_w, self.away = align, track, max_w, away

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
        dtext(c, res, self.text, self.x, self.y, s, self.font, paint((0, 0, 0), 0.5 * a, blur=s * 0.12), self.track,
              self.align)
        dtext(c, res, self.text, self.x, self.y, s, self.font, paint(self.rgb, a), self.track, self.align)


class Tape(It):
    """A strip of spike / camera tape with type on it. (x, y) = anchor (align) and TOP of the strip; the strip is
    1.55 x size tall. It unrolls from the left at t_in; text with figures appears only once the strip is down."""
    z = 68

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=TAPE_WHITE, ink=INK, align="center", rot=0.0, font="tape",
                 track=0.02, pad=0.55, t_out=None, away=None, seed=1, dur=0.24, sound=True, z=None, max_w=None):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.rgb, self.ink = text, x, y, size, rgb, ink
        self.align, self.rot, self.font, self.track, self.pad = align, rot, font, track, pad
        self.away, self.seed, self.dur, self.max_w = away, seed, dur, max_w

    def sz(self):
        if self.max_w:
            return min(self.size, fit(self.text, self.max_w - 2 * self.pad * self.size, self.font, self.track))
        return self.size

    def rect(self):
        s = self.sz()
        w = mw(self.text, s, self.font, self.track) + 2 * self.pad * s
        h = s * 1.55
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        return x0, self.y, x0 + w, self.y + h

    def bounds(self, res):
        x0, y0, x1, y1 = self.rect()
        m = max(x1 - x0, y1 - y0) * 0.2 + 200
        return skia.Rect.MakeLTRB(x0 - m, y0 - m, x1 + m, y1 + m)

    def cues(self):
        return [("slide", self.t_in, 0.06, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        x0, y0, x1, y1 = self.rect()
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)) if self.t_in > 0 else 1.0
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        c.save()
        c.translate(cx, cy); c.rotate(self.rot); c.translate(-cx, -cy)
        xe = x0 + (x1 - x0) * u
        tape_layer(c, res, torn(x0, y0, xe, y1, self.seed), self.rgb, a, self.seed)
        has_digit = any(ch.isdigit() for ch in self.text)
        ta = a * (ramp(t, self.t_in + self.dur * 0.85, 0.08) if (has_digit and self.t_in > 0) else 1.0)
        if ta > 0.01:
            s = self.sz()
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0 - 50, xe, y1 + 50))
            dtext(c, res, self.text, x0 + self.pad * s, y0 + (y1 - y0) / 2 + mcap(self.font, s) / 2, s, self.font,
                  paint(self.ink, 0.92 * ta), self.track)
            c.restore()
        c.restore()


class Dymo(It):
    """Black label-maker tape with white embossed capitals (the gear-case label look). (x, y) = anchor and TOP."""
    z = 69

    def __init__(self, text, x, y, size, t_in=-5.0, align="left", rot=0.0, t_out=None, away=None, rgb=(18, 18, 20),
                 sound=True, z=None):
        super().__init__(t_in, t_out, z, sound)
        self.text, self.x, self.y, self.size, self.align, self.rot, self.away, self.rgb = \
            text, x, y, size, align, rot, away, rgb

    def rect(self):
        s = self.size
        w = mw(self.text, s, "uib", 0.12) + 1.1 * s
        h = s * 1.6
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        return x0, self.y, x0 + w, self.y + h

    def bounds(self, res):
        x0, y0, x1, y1 = self.rect()
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 300)

    def cues(self):
        return [("click", self.t_in, 0.07, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or (self.t_in > 0 and t < self.t_in):
            return
        u = ease_out_back(ramp(t, self.t_in, 0.22), 1.6) if self.t_in > 0 else 1.0
        a *= ramp(t, self.t_in, 0.08) if self.t_in > 0 else 1.0
        x0, y0, x1, y1 = self.rect()
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        c.save()
        c.translate(cx, cy); c.rotate(self.rot); c.scale(0.9 + 0.1 * u, 0.9 + 0.1 * u); c.translate(-cx, -cy)
        r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), (y1 - y0) * 0.16, (y1 - y0) * 0.16)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 + 12, y0 + 20, x1 + 12, y1 + 20), (y1 - y0) * 0.16, (y1 - y0) * 0.16), paint((0, 0, 0), 0.5 * a, blur=16))
        c.drawRRect(r, lin(0, y0, 0, y1, [(52, 52, 58), self.rgb, (8, 8, 10)]))
        c.drawRRect(r, paint((90, 90, 100), 0.5 * a, stroke=5))
        s = self.size
        bx, by = x0 + 0.55 * s, cy + mcap("uib", s) / 2
        dtext(c, res, self.text, bx + 3, by + 5, s, "uib", paint((0, 0, 0), 0.8 * a), 0.12)
        dtext(c, res, self.text, bx, by, s, "uib", paint((238, 238, 240), a), 0.12)
        c.restore()


# ------------------------------------------------------------------ the clapperboard
class Slate(It):
    """A clapperboard lying on the floor (black, white lines, chalked values). rows = [(label, value, t)], a value
    chalked on at its t; the top stick claps shut at t_clap; the last field (take) lands on t_take."""
    z = 60

    def __init__(self, cx, top, w, h, rows, t_clap, take, take_ph, t_take, take_label="TIME"):
        super().__init__(-5.0, None, None, True)
        self.cx, self.top, self.w, self.h, self.rows = cx, top, w, h, rows
        self.t_clap, self.take, self.take_ph, self.t_take, self.take_label = t_clap, take, take_ph, t_take, take_label
        self.x0 = cx - w / 2
        self.row_h = h / (len(rows) + 1.3)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 800, self.top - 1500, self.x0 + self.w + 800, self.top + self.h + 800)

    def cues(self):
        out = [("stamp", self.t_clap, 0.22, {}), ("click", self.t_clap + 0.01, 0.12, {})]
        out += [("pencil", tr, 0.07, {"dur": 0.3}) for (_, _, tr) in self.rows if tr > 0]
        return out

    def draw(self, c, res, t):
        x0, y0, w, h = self.x0, self.top, self.w, self.h
        # the board
        body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x0 + w, y0 + h), 50, 50)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 + 50, y0 + 80, x0 + w + 50, y0 + h + 80), 50, 50), paint((0, 0, 0), 0.6, blur=60))
        c.drawRRect(body, lin(x0, y0, x0 + w, y0 + h, [(34, 34, 36), (20, 20, 22), (28, 28, 30)]))
        c.drawRRect(body, paint((90, 90, 96), 0.6, stroke=10))
        lp = paint((230, 230, 226), 0.8, stroke=12)
        for k in range(1, len(self.rows) + 1):
            yy = y0 + k * self.row_h
            c.drawLine(x0 + 40, yy, x0 + w - 40, yy, lp)
        lab_w = w * 0.36
        # rows
        for k, (lab, val, tr) in enumerate(self.rows):
            yb = y0 + (k + 1) * self.row_h
            dtext(c, res, lab, x0 + 90, yb - self.row_h * 0.38, min(118.0, fit(lab, lab_w - 140, "ui", 0.06)), "ui",
                  paint((214, 214, 210), 0.9), 0.06)
            if t >= tr:
                u = ramp(t, tr, 0.3)
                s = min(310.0, fit(val, w - lab_w - 120, "chalk"))
                vx, vy = x0 + lab_w, yb - self.row_h * 0.24
                vw = mw(val, s, "chalk")
                if any(ch.isdigit() for ch in val):
                    u = 1.0
                c.save(); c.clipRect(skia.Rect.MakeLTRB(vx - 40, vy - s, vx - 40 + (vw + 80) * u, vy + s * 0.4))
                va = ramp(t, tr, 0.1) if (tr > 0 and any(ch.isdigit() for ch in val)) else 1.0
                dtext(c, res, val, vx, vy, s, "chalk", paint(CHALK, 0.25 * va, blur=10))
                dtext(c, res, val, vx, vy, s, "chalk", paint(CHALK, 0.95 * va))
                c.restore()
                if tr > 0 and t < tr + 0.6:
                    g = bump(t, tr, 0.05, 0.5)
                    if g > 0.01:
                        hp = paint((255, 250, 220), 0.2 * g, blur=60)
                        hp.setBlendMode(skia.BlendMode.kScreen)
                        c.drawRect(skia.Rect.MakeLTRB(x0 + 30, yb - self.row_h + 10, x0 + w - 30, yb - 10), hp)
        # the take field (bottom, big)
        yb = y0 + h
        dtext(c, res, self.take_label, x0 + 90, yb - self.row_h * 0.62, 118.0, "ui", paint((214, 214, 210), 0.9), 0.06)
        land = t >= self.t_take
        text = self.take if land else self.take_ph
        s = min(470.0, fit(self.take, w - lab_w - 120, "chalk"))
        sc = pop_scale(t, self.t_take, 0.24, 0.1) if land and t < self.t_take + 0.5 else 1.0
        tx, ty = x0 + lab_w, yb - self.row_h * 0.32
        c.save()
        if sc != 1.0:
            c.translate(tx, ty - s * 0.3); c.scale(sc, sc); c.translate(-tx, -(ty - s * 0.3))
        if land:
            dtext(c, res, text, tx, ty, s, "chalk", paint(PAINT_Y, 0.3, blur=14))
            dtext(c, res, text, tx, ty, s, "chalk", paint(PAINT_Y, 1.0))
        else:
            dtext(c, res, text, tx, ty, s, "chalk", paint((120, 120, 116), 0.6))
        c.restore()
        # the sticks: the lower one fixed, the upper hinged at the left, open until t_clap
        sh = 170.0
        lo = skia.Rect.MakeLTRB(x0, y0 - sh, x0 + w, y0)
        self.sticks(c, lo, 0.0)
        ang = -16.0 * (1 - ease_in_out(ramp(t, self.t_clap - 0.22, 0.22))) if t < self.t_clap else 0.0
        if t >= self.t_clap and t < self.t_clap + 0.15:
            ang = 1.2 * math.sin((t - self.t_clap) / 0.15 * math.pi)
        c.save()
        c.translate(x0, y0 - sh); c.rotate(ang); c.translate(-x0, -(y0 - sh))
        up = skia.Rect.MakeLTRB(x0, y0 - 2 * sh - 8, x0 + w, y0 - sh - 8)
        c.drawRect(up.makeOffset(30, 40), paint((0, 0, 0), 0.5, blur=30))
        self.sticks(c, up, 0.5)
        c.restore()
        c.drawCircle(x0 + 70, y0 - sh - 4, 34, paint((170, 170, 176), 1.0))

    def sticks(self, c, r, phase):
        c.save(); c.clipRect(r, True)
        c.drawRect(r, paint((22, 22, 24), 1.0))
        stripe = r.height() * 1.25
        x = r.left() - r.height() + phase * stripe * 2
        k = 0
        while x < r.right() + r.height():
            if k % 2 == 0:
                p = skia.Path()
                p.moveTo(x, r.bottom()); p.lineTo(x + stripe, r.bottom())
                p.lineTo(x + stripe + r.height(), r.top()); p.lineTo(x + r.height(), r.top()); p.close()
                c.drawPath(p, paint((238, 238, 232), 1.0))
            x += stripe
            k += 1
        c.restore()
        c.drawRect(r, paint((80, 80, 86), 0.7, stroke=8))


# ------------------------------------------------------------------ the film cans (TRUE SCALE)
class Cans(It):
    """1,750 film cans, one per $1 million, CAN_COLS to a row. Block A (ROWS1 rows) rolls in from t1, block B (ROWS2
    rows, below a gap) from t2; from t_back the last ROWS_BACK rows light up (and slide right a little) and the rest
    dims. pitch = world px per can; x0, y0 = top-left of block A; gap = between the blocks."""
    z = 55

    def __init__(self, x0, y0, pitch, gap, t1, t2, t_back, roll=0.65):
        super().__init__(t1 - 0.05, None, None, True)
        self.x0, self.y0, self.p, self.gap = x0, y0, pitch, gap
        self.t1, self.t2, self.t_back, self.roll = t1, t2, t_back, roll
        self.rows, self.cols = F.CAN_ROWS, F.CAN_COLS
        self.w = self.cols * pitch

    def row_y(self, r):
        return self.y0 + r * self.p + (self.gap if r >= F.ROWS1 else 0.0)

    def bottom(self):
        return self.row_y(self.rows - 1) + self.p

    def back_box(self):
        r0 = self.rows - F.ROWS_BACK
        return self.x0, self.row_y(r0), self.x0 + self.w, self.bottom()

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 600, self.y0 - 600, self.x0 + self.w + 900, self.bottom() + 600)

    def cues(self):
        return [("ticks", self.t1, 0.07, {}), ("ticks", self.t2, 0.07, {}), ("shimmer", self.t_back, 0.08, {})]

    def draw(self, c, res, t):
        if t < self.t1 - 0.05:
            return
        img = tex(res, "can", 256)
        v = res.view
        p = self.p
        d = p * 0.86
        sp = skia.Paint(); sp.setAntiAlias(True)
        back0 = self.rows - F.ROWS_BACK
        kb = ease_out_cubic(ramp(t, self.t_back, 0.45))
        dim = 1 - 0.55 * ramp(t, self.t_back + 0.1, 0.5)
        for r in range(self.rows):
            y = self.row_y(r)
            if y > v.bottom() + p or y + p < v.top() - p:
                continue
            first = r < F.ROWS1
            t0 = self.t1 if first else self.t2
            rr = r if first else r - F.ROWS1
            nr = F.ROWS1 if first else F.ROWS2
            tr = t0 + self.roll * rr / max(1, nr - 1)
            if t < tr:
                continue
            u = ease_out_cubic(ramp(t, tr, 0.16))
            al = min(1.0, ramp(t, tr, 0.08))
            is_back = r >= back0
            dx = kb * p * 0.6 if is_back else 0.0
            a_row = al * (1.0 if is_back else dim)
            yy = y + (1 - u) * -p * 1.5
            if a_row <= 0.01:
                continue
            sp.setAlphaf(a_row)
            if is_back and kb > 0.01:
                gl = paint(PAINT_Y, 0.22 * kb, blur=p * 0.6)
                gl.setBlendMode(skia.BlendMode.kScreen)
                c.drawRect(skia.Rect.MakeLTRB(self.x0 + dx - p * 0.2, yy, self.x0 + dx + self.w + p * 0.2, yy + p), gl)
            c.drawRect(skia.Rect.MakeLTRB(self.x0 + dx + p * 0.15, yy + p * 0.25, self.x0 + dx + self.w + p * 0.1,
                                          yy + p * 1.02), paint((0, 0, 0), 0.30 * a_row))
            for k in range(self.cols):
                x = self.x0 + k * p + dx
                c.drawImageRect(img, skia.Rect.MakeXYWH(x + (p - d) / 2, yy + (p - d) / 2, d, d), SAMPLING, sp)
            if is_back and kb > 0.01:
                tp = paint(TAPE_GREEN, 0.85 * kb * a_row)
                for k in range(self.cols):
                    x = self.x0 + k * p + dx
                    c.drawRect(skia.Rect.MakeLTRB(x + p * 0.16, yy + p * 0.36, x + p * 0.84, yy + p * 0.5), tp)


# ------------------------------------------------------------------ the phone
PH_X, PH_Y = 5600.0, 8900.0       # centre
PH_W, PH_H = 1500.0, 2720.0
SC_IN = 60.0                      # bezel
SC_W = PH_W - 2 * SC_IN           # 1380
SC_H = SC_W * 16 / 9              # 2453 (9:16)


def screen_rect():
    x0 = PH_X - SC_W / 2
    y0 = PH_Y - SC_H / 2 + 20
    return skia.Rect.MakeLTRB(x0, y0, x0 + SC_W, y0 + SC_H)


class Phone(It):
    """The phone, face-up on the floor. Screen: off (black glass) until t_show; a show playing (a generic cinematic
    frame, a play bar running to 10:00) until t_dark, when it dies; from t_wake a vertical feed whose cards swipe up
    at swipes[]; the card that arrives at the last swipe is this film's own first frame in miniature."""
    z = 50

    def __init__(self, t_show, t_dark, t_wake, swipes):
        super().__init__(-5.0, None, None, True)
        self.t_show, self.t_dark, self.t_wake, self.swipes = t_show, t_dark, t_wake, swipes

    def bounds(self, res):
        return skia.Rect.MakeLTRB(PH_X - PH_W, PH_Y - PH_H, PH_X + PH_W, PH_Y + PH_H)

    def cues(self):
        return [("shimmer", self.t_wake + 0.65, 0.06, {})] + [("whoosh", s - 0.05, 0.05, {}) for s in self.swipes]

    def draw(self, c, res, t):
        x0, y0 = PH_X - PH_W / 2, PH_Y - PH_H / 2
        body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x0 + PH_W, y0 + PH_H), 190, 190)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 + 60, y0 + 100, x0 + PH_W + 60, y0 + PH_H + 100), 190, 190), paint((0, 0, 0), 0.7, blur=90))
        c.drawRRect(body, lin(x0, y0, x0 + PH_W, y0 + PH_H, [(64, 66, 72), (22, 23, 26), (50, 52, 58)]))
        c.drawRRect(body, paint((160, 164, 174), 0.5, stroke=10))
        scr = screen_rect()
        srr = skia.RRect.MakeRectXY(scr, 140, 140)
        c.save(); c.clipRRect(srr, True)
        c.drawRect(scr, paint((4, 4, 6), 1.0))
        if self.t_show <= t < self.t_dark + 0.25:
            k = ramp(t, self.t_show, 0.3) * (1 - ramp(t, self.t_dark, 0.2))
            if k > 0.01:
                c.saveLayerAlpha(scr, int(255 * k))
                self.show(c, res, t, scr)
                c.restore()
        if t >= self.t_wake:
            k = ramp(t, self.t_wake, 0.25)
            c.saveLayerAlpha(scr, int(255 * k))
            self.feed(c, res, t, scr)
            c.restore()
        c.restore()
        # glass sheen, camera pill
        c.drawRRect(srr, lin(scr.left(), scr.top(), scr.right(), scr.top() + 1300, [(255, 255, 255, 22), (255, 255, 255, 0)]))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(PH_X - 170, scr.top() + 50, PH_X + 170, scr.top() + 140), 45, 45),
                    paint((0, 0, 0), 1.0))

    def show(self, c, res, t, scr):
        """A generic cinematic frame: dusk sky, a low sun, two ridges, a road; the play bar."""
        x0, y0, x1, y1 = scr.left(), scr.top(), scr.right(), scr.bottom()
        hz = y0 + (y1 - y0) * 0.56
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, hz), lin(0, y0, 0, hz, [(22, 30, 70), (120, 60, 110), (250, 140, 70)],
                                                            [0.0, 0.6, 1.0]))
        add_glow(c, (x0 + x1) / 2 + 160, hz - 120, 700, (255, 200, 120), 0.6)
        c.drawCircle((x0 + x1) / 2 + 160, hz - 120, 190, paint((255, 214, 150), 1.0))
        for j, (amp, base, rgb) in enumerate(((210, hz - 40, (70, 40, 70)), (150, hz + 40, (36, 22, 40)))):
            p = skia.Path(); p.moveTo(x0, y1)
            for k in range(0, 41):
                xx = x0 + (x1 - x0) * k / 40
                p.lineTo(xx, base - amp * (0.5 + 0.5 * math.sin(k * 0.55 + j * 2.1) * math.cos(k * 0.21 + j)))
            p.lineTo(x1, y1); p.close()
            c.drawPath(p, paint(rgb, 1.0))
        c.drawRect(skia.Rect.MakeLTRB(x0, hz + 60, x1, y1), paint((20, 14, 22), 1.0))
        road = skia.Path()
        road.moveTo((x0 + x1) / 2 - 40, hz + 60); road.lineTo((x0 + x1) / 2 + 40, hz + 60)
        road.lineTo(x1 - 150, y1); road.lineTo(x0 + 150, y1); road.close()
        c.drawPath(road, paint((44, 36, 46), 1.0))
        c.drawRect(skia.Rect.MakeLTRB(x0, y1 - 520, x1, y1), lin(0, y1 - 520, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 210)]))
        # the play bar (to 10:00)
        bx0, bx1, by = x0 + 110, x1 - 110, y1 - 230
        u = 0.12 + 0.8 * ramp(t, self.t_show, 12.0)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(bx0, by - 9, bx1, by + 9), 9, 9), paint((255, 255, 255), 0.35))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(bx0, by - 9, bx0 + (bx1 - bx0) * u, by + 9), 9, 9),
                    paint(PAINT_Y, 1.0))
        c.drawCircle(bx0 + (bx1 - bx0) * u, by, 30, paint((255, 255, 255), 1.0))
        dtext(c, res, F.PLAY_END, bx1, by + 140, 96, "uib", paint((255, 255, 255), 0.95), 0.02, "right")
        # play glyph
        tri = skia.Path()
        cx, cy = (x0 + x1) / 2, (y0 + hz) / 2 - 80
        tri.moveTo(cx - 70, cy - 95); tri.lineTo(cx + 105, cy); tri.lineTo(cx - 70, cy + 95); tri.close()
        c.drawCircle(cx + 10, cy, 190, paint((0, 0, 0), 0.25))
        c.drawPath(tri, paint((255, 255, 255), 0.85))

    def feed(self, c, res, t, scr):
        """A vertical feed: full-screen cards that swipe up; generic UI (a rail of round buttons, caption bars)."""
        x0, y0, x1, y1 = scr.left(), scr.top(), scr.right(), scr.bottom()
        h = y1 - y0
        i = sum(1 for s in self.swipes if t >= s)
        off = 0.0
        if i < len(self.swipes) and t >= self.swipes[i] - 0.24:
            off = ease_in_out(ramp(t, self.swipes[i] - 0.24, 0.24))
            i += 0
        nxt = i + 1
        for j, k in ((i, -off), (nxt, 1 - off)):
            if j > len(self.swipes) or (k >= 1.0 - 1e-6):
                continue
            yy = y0 + k * h
            c.save(); c.translate(0, k * h)
            if j == len(self.swipes):
                self.mini_hook(c, res, scr)
            else:
                self.card(c, res, scr, j)
            c.restore()
        # the UI over the cards
        for k in range(3):
            c.drawCircle(x1 - 110, y0 + h * 0.66 + k * 170, 56, paint((255, 255, 255), 0.85))
            c.drawCircle(x1 - 110, y0 + h * 0.66 + k * 170, 56, paint((0, 0, 0), 0.25, stroke=6))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 + 90, y1 - 330, x0 + 760, y1 - 290), 20, 20), paint((255, 255, 255), 0.85))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 + 90, y1 - 250, x0 + 1000, y1 - 215), 18, 18), paint((255, 255, 255), 0.6))
        c.drawRect(skia.Rect.MakeLTRB(x0, y1 - 26, x1, y1 - 14), paint((255, 255, 255), 0.3))
        c.drawRect(skia.Rect.MakeLTRB(x0, y1 - 26, x0 + (x1 - x0) * (0.2 + 0.7 * ((t * 0.9) % 1.0)), y1 - 14),
                   paint((255, 255, 255), 0.9))

    def card(self, c, res, scr, j):
        x0, y0, x1, y1 = scr.left(), scr.top(), scr.right(), scr.bottom()
        a, b = FEED[j % len(FEED)], FEED[(j + 2) % len(FEED)]
        c.drawRect(scr, lin(x0, y0, x1, y1, [mix(a, (10, 10, 20), 0.35), mix(b, (10, 10, 20), 0.55)]))
        cx, cy = (x0 + x1) / 2 + (hsh(j, 4) - 0.5) * 400, y0 + (y1 - y0) * (0.35 + 0.2 * hsh(j, 5))
        c.drawCircle(cx, cy, 420 + 160 * hsh(j, 6), paint(mix(b, (255, 255, 255), 0.25), 0.85))
        c.drawRect(skia.Rect.MakeLTRB(x0, cy + 300, x1, y1), paint(mix(a, (0, 0, 0), 0.5), 0.8))
        c.drawCircle(cx - 260, cy + 520, 240, paint(mix(a, (255, 255, 255), 0.4), 0.7))

    def mini_hook(self, c, res, scr):
        """This film's own frame 0, small: the floor, the question, $1.75 BILLION RAISED, the tape strip."""
        x0, y0, x1, y1 = scr.left(), scr.top(), scr.right(), scr.bottom()
        c.drawRect(scr, paint((44, 42, 40), 1.0))
        add_glow(c, (x0 + x1) / 2, y0 + (y1 - y0) * 0.35, 1100, WARM, 0.22)
        k = SC_W / 3500.0 * 0.80                      # the hook block, scaled to the screen
        cx = (x0 + x1) / 2
        oy = y0 + (y1 - y0) * 0.16
        def yv(y):                                     # noqa: E306
            return oy + (y - HOOK_TOP) * k
        dtext(c, res, F.Q_TXT[0], cx, yv(Q1_Y), Q_SIZE * k, "paint", paint(PAINT, 1.0), 0.01, "center")
        dtext(c, res, F.Q_TXT[1], cx, yv(Q2_Y), Q_SIZE * k, "paint", paint(PAINT, 1.0), 0.01, "center")
        dtext(c, res, F.RAISED_TXT, cx, yv(N_Y), N_SIZE * k, "paint", paint(PAINT_Y, 1.0), 0.01, "center")
        dtext(c, res, F.RAISED_UNIT, cx, yv(U_Y), U_SIZE * k, "paint", paint(PAINT, 1.0), 0.01, "center")
        ss = min(SUB_SIZE, fit(F.HOOK_SUB, 3400 - 1.1 * SUB_SIZE, "tape", 0.02)) * k
        tw_ = mw(F.HOOK_SUB, ss, "tape", 0.02) + 1.1 * ss
        r = skia.Rect.MakeLTRB(cx - tw_ / 2, yv(SUB_TOP), cx + tw_ / 2, yv(SUB_TOP) + ss * 1.55)
        c.drawRect(r, paint(TAPE_PINK, 1.0))
        dtext(c, res, F.HOOK_SUB, cx, r.centerY() + mcap("tape", ss) / 2, ss, "tape", paint(INK, 0.92), 0.02, "center")


# ------------------------------------------------------------------ the ghost light
class GhostLight(It):
    """The ghost light from above: a round base with three feet, the pole's top, a wire cage round a bare bulb."""
    z = 58

    def __init__(self, x, y):
        super().__init__(-5.0, None, None, False)
        self.x, self.y = x, y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 1400, self.y - 1400, self.x + 1400, self.y + 1400)

    def draw(self, c, res, t):
        x, y = self.x, self.y
        for k in range(3):
            a = math.radians(90 + 120 * k + 12)
            ex, ey = x + 620 * math.cos(a), y + 620 * math.sin(a)
            c.drawLine(x + 40, y + 60, ex + 40, ey + 60, paint((0, 0, 0), 0.5, stroke=70, blur=20))
            c.drawLine(x, y, ex, ey, paint((40, 40, 44), 1.0, stroke=56))
            c.drawLine(x, y, ex, ey, paint((120, 120, 128), 0.4, stroke=12))
            c.drawCircle(ex, ey, 60, paint((26, 26, 28), 1.0))
        c.drawCircle(x, y, 300, paint((0, 0, 0), 0.4, blur=40))
        c.drawCircle(x, y, 270, paint((30, 30, 34), 0.35))
        for k in range(10):                                         # the cage's wires (seen from above)
            a = math.radians(k * 36 + 8)
            c.drawLine(x + 70 * math.cos(a), y + 70 * math.sin(a), x + 270 * math.cos(a), y + 270 * math.sin(a),
                       paint((150, 146, 140), 0.85, stroke=12))
        c.drawCircle(x, y, 270, paint((170, 166, 158), 0.9, stroke=16))
        c.drawCircle(x, y, 170, paint((150, 146, 140), 0.7, stroke=10))


class GhostBulb(Item):
    """The ghost light's bulb and its glow, drawn above the blackout (it is the light that stays on)."""
    z = 89

    def __init__(self, x, y):
        super().__init__(-5.0, None, None, False)
        self.x, self.y = x, y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 2600, self.y - 2600, self.x + 2600, self.y + 2600)

    def draw(self, c, res, t):
        fl = 1.0 + 0.03 * math.sin(t * 23.0) * math.sin(t * 7.3)
        add_glow(c, self.x, self.y, 2300, WARM, 0.30 * fl)
        add_glow(c, self.x, self.y, 700, (255, 228, 180), 0.55 * fl)
        c.drawCircle(self.x, self.y, 120, rad(self.x - 25, self.y - 25, 130, [(255, 252, 236), (255, 224, 160), (230, 170, 90)]))
        for k in range(4):
            a = math.radians(k * 90 + 30)
            c.drawLine(self.x + 70 * math.cos(a), self.y + 70 * math.sin(a), self.x + 280 * math.cos(a),
                       self.y + 280 * math.sin(a), paint((110, 104, 96), 0.9, stroke=12))


# ------------------------------------------------------------------ tape bars (TRUE SCALE)
class TapeBar(It):
    """A bar of tape on the floor, left-aligned at x0: solid (one strip) or dashed (an outline of short strips).
    It runs out from the left over dur from t_in. A solid bar shorter than its height is a stub."""
    z = 56

    def __init__(self, x0, y, length, h, t_in, rgb, dashed=False, dur=0.6, away=None):
        super().__init__(t_in, None, None, True)
        self.x0, self.y, self.length, self.h, self.rgb, self.dashed, self.dur, self.away = \
            x0, y, length, h, rgb, dashed, dur, away

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y - 400, self.x0 + self.length + 400, self.y + self.h + 400)

    def cues(self):
        return [("slide", self.t_in, 0.07, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if t < self.t_in or a <= 0.01:
            return
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        L_ = self.length * u
        x0, y0, h = self.x0, self.y, self.h
        if not self.dashed:
            tape_layer(c, res, torn(x0, y0, x0 + L_, y0 + h, 9), self.rgb, a, 9)
            return
        th = 46.0
        seg, gap = 220.0, 90.0
        x = x0
        k = 0
        while x < x0 + L_:
            xe = min(x + seg, x0 + L_)
            for yy in (y0, y0 + h - th):
                tape_layer(c, res, torn(x, yy, xe, yy + th, k * 3 + (yy > y0)), self.rgb, 0.9 * a, k)
            x += seg + gap
            k += 1
        for xx, ok in ((x0, True), (x0 + self.length - th, u >= 0.999)):
            if ok:
                tape_layer(c, res, torn(xx, y0, xx + th, y0 + h, 31), self.rgb, 0.9 * a, 31)


class Star(It):
    """A star marked on the floor in spike tape (five strips), dropping in at t_in."""
    z = 66

    def __init__(self, x, y, r, t_in, rgb, rot=0.0, away=None):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.r, self.rgb, self.rot, self.away = x, y, r, rgb, rot, away

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r * 2, self.y - self.r * 2, self.x + self.r * 2, self.y + self.r * 2)

    def cues(self):
        return [("pop", self.t_in, 0.05, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if t < self.t_in or a <= 0.01:
            return
        u = ease_out_back(ramp(t, self.t_in, 0.25), 2.0)
        a *= ramp(t, self.t_in, 0.08)
        pts = []
        for k in range(5):
            ang = math.radians(self.rot - 90 + k * 144)
            pts.append((self.x + self.r * u * math.cos(ang), self.y + self.r * u * math.sin(ang)))
        for k in range(5):
            (xa, ya), (xb, yb) = pts[k], pts[(k + 1) % 5]
            L_ = math.hypot(xb - xa, yb - ya)
            ang = math.degrees(math.atan2(yb - ya, xb - xa))
            c.save(); c.translate(xa, ya); c.rotate(ang)
            tape_layer(c, res, torn(-20, -24, L_ + 20, 24, k + int(self.x) % 7, 4.0), self.rgb, a, k)
            c.restore()


class TapeArrow(It):
    """An arrow laid in tape on the floor from (x0, y0) to (x1, y1), running out at t_in."""
    z = 66

    def __init__(self, x0, y0, x1, y1, t_in, rgb=TAPE_WHITE, w=60.0, away=None):
        super().__init__(t_in, None, None, True)
        self.a, self.b, self.rgb, self.w, self.away = (x0, y0), (x1, y1), rgb, w, away

    def bounds(self, res):
        xs, ys = [self.a[0], self.b[0]], [self.a[1], self.b[1]]
        return skia.Rect.MakeLTRB(min(xs) - 500, min(ys) - 500, max(xs) + 500, max(ys) + 500)

    def cues(self):
        return [("slide", self.t_in, 0.06, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if t < self.t_in or a <= 0.01:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.35))
        (x0, y0), (x1, y1) = self.a, self.b
        L_ = math.hypot(x1 - x0, y1 - y0) * u
        ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
        c.save(); c.translate(x0, y0); c.rotate(ang)
        tape_layer(c, res, torn(0, -self.w / 2, L_, self.w / 2, 3), self.rgb, a, 3)
        if u > 0.6:
            k = min(1.0, (u - 0.6) / 0.4)
            hl = 260.0 * k
            for s in (-1, 1):
                c.save(); c.translate(L_, 0); c.rotate(180 - s * 38)
                tape_layer(c, res, torn(0, -self.w / 2, hl, self.w / 2, 5 + s), self.rgb, a, 5)
                c.restore()
        c.restore()


class Tick(It):
    """A chalk tick drawn on at t_in."""
    z = 71

    def __init__(self, x, y, s, t_in, rgb=CHALK):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.s, self.rgb = x, y, s, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.s * 2, self.y - self.s * 2, self.x + self.s * 2, self.y + self.s * 2)

    def cues(self):
        return [("pencil", self.t_in, 0.08, {"dur": 0.3})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ramp(t, self.t_in, 0.25)
        s = self.s
        q = skia.Path()
        q.moveTo(self.x - s * 0.5, self.y); q.lineTo(self.x - s * 0.1, self.y + s * 0.45); q.lineTo(self.x + s * 0.7, self.y - s * 0.6)
        c.drawPath(partial_path(q, u), paint((0, 0, 0), 0.4, stroke=s * 0.16, blur=10))
        c.drawPath(partial_path(q, u), paint(self.rgb, 0.95, stroke=s * 0.13))


class OneCan(It):
    """A single film can, larger (the test), dropping in at t_in."""
    z = 57

    def __init__(self, x, y, d, t_in):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.d = x, y, d

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.d, self.y - self.d, self.x + self.d, self.y + self.d)

    def cues(self):
        return [("drop", self.t_in, 0.06, {})]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.2))
        d = self.d * (1.25 - 0.25 * u)
        sp = skia.Paint(); sp.setAntiAlias(True); sp.setAlphaf(min(1.0, ramp(t, self.t_in, 0.08)))
        c.drawCircle(self.x + d * 0.06, self.y + d * 0.1, d / 2, paint((0, 0, 0), 0.5, blur=d * 0.08))
        c.drawImageRect(tex(res, "can", 256), skia.Rect.MakeXYWH(self.x - d / 2, self.y - d / 2, d, d), SAMPLING, sp)


# ------------------------------------------------------------------ frame furniture
class Band(Item):
    """Bottom: from y down, the plain floor, darkened (captions and fixed lines). Top: a dark fade (player icons)."""
    z = 95

    def __init__(self, y, top, soft=0.022, dark=None):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.soft, self.dark = y, top, soft, dark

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
            tile_rect(c, tex(res, "floor", 1024), v, BOARD.FLOOR_W)
            c.drawRect(v, _mul((150, 150, 150)))
            c.restore()
            k = self.dark(t) if self.dark else 0.0
            c.drawRect(r, lin(0, y0, 0, Hh, [(0, 0, 0, 120 + int(100 * k)), (0, 0, 0, 160 + int(80 * k)),
                                             (0, 0, 0, 195 + int(55 * k))], [0.0, 0.3, 1.0]))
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
            dtext(c, res, s, x, y, fs, "ui", paint((232, 230, 224), 0.92), 0.0, "center")
        c.restore()


# ------------------------------------------------------------------ the hook's layout (also drawn small on the phone)
HOOK_TOP = -2950.0
Q_SIZE = 640.0
Q1_Y, Q2_Y = -2330.0, -1640.0
N_SIZE = 1500.0
N_Y = -200.0
U_SIZE = 400.0
U_Y = 330.0
SUB_SIZE = 140.0
SUB_TOP = 520.0
SRC_Y = 1010.0


# ------------------------------------------------------------------ the film
def build_film(doc):
    global LOOP
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    LOOP = math.floor(dur * 30) / 30
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(1.01, 1.0, 0.98), grain=0.02, glow=0.24, vignette=0.6, curve=0.14,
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
    t1_raised, t1_billion = W(1, "raised"), W(1, "billion")
    t2_six, t2_launch, t2_said, t2_shut = W(2, "six"), W(2, "launch"), W(2, "said"), W(2, "shutting")
    t3_money, t3_two, t3_rounds, t3_backers, t3_disney, t3_nbc = (W(3, "money"), W(3, "two"), W(3, "rounds"),
                                                                  W(3, "backers"), W(3, "Disney"), W(3, "NBC"))
    t4_pitch, t4_shows, t4_ten, t4_less, t4_phones = (W(4, "pitch"), W(4, "shows"), W(4, "ten"), W(4, "bites"),
                                                      W(4, "phones"))
    t5_launched, t5_april, t5_big, t5_stars = W(5, "launched"), W(5, "April"), W(5, "big-name"), W(5, "stars")
    t6_few, t6_paid = W(6, "few"), W(6, "paid")
    t7_october, t7_rep, t7_half, t7_subs = W(7, "October"), W(7, "reportedly"), W(7, "half"), W(7, "subscribers")
    t8_three, t8_rep, t8_return = W(8, "million") - 0.05, W(8, "reportedly"), W(8, "return")   # $350M lands on "million"
    t9_dec, t9_app, t9_dark = W(9, "December"), W(9, "app"), W(9, "dark")
    t10_twist, t10_vert, t10_take = W(10, "twist"), W(10, "vertical"), W(10, "take")
    t11_free, t11_tt, t11_yt = W(11, "free"), W(11, "TikTok"), W(11, "YouTube")
    t12_format, t12_right = W(12, "format"), W(12, "right")
    t13_lesson, t13_buy, t13_demand = W(13, "lesson"), W(13, "buy"), W(13, "demand")
    t14_test, t14_small, t14_spend, t14_big = W(14, "Test"), W(14, "small"), W(14, "spend"), W(14, "big")
    t14_before = W(14, "before")

    # ============================================================ the world
    floor = Floor()
    film.items[film.items.index(film.board)] = floor
    film.board = floor

    # ============================================================ HOOK (frame 0; line 1; the loop)
    add(Paint(F.Q_TXT[0], 0.0, Q1_Y, Q_SIZE, max_w=3300))
    add(Paint(F.Q_TXT[1], 0.0, Q2_Y, Q_SIZE, max_w=3300))
    add(Paint(F.RAISED_TXT, 0.0, N_Y, N_SIZE, rgb=PAINT_Y, max_w=3300))
    add(Paint(F.RAISED_UNIT, 0.0, U_Y, U_SIZE, max_w=3300))
    add(Tape(F.HOOK_SUB, 0.0, SUB_TOP, SUB_SIZE, rgb=TAPE_PINK, max_w=3400, seed=2))
    add(Note(F.HOOK_SRC, 0.0, SRC_Y, 122.0, max_w=3300))
    bA = (-1750.0, HOOK_TOP, 1750.0, 1120.0)

    # ============================================================ SLATE (line 2)
    sl = add(Slate(0.0, 2450.0, 3100.0, 2050.0,
                   [(F.SLATE_ROWS[0][0], F.SLATE_ROWS[0][1], -5.0),
                    (F.SLATE_ROWS[1][0], F.SLATE_ROWS[1][1], t2_launch - 0.05),
                    (F.SLATE_ROWS[2][0], F.SLATE_ROWS[2][1], t2_shut - 0.02)],
                   t2_shut - 0.02, F.SLATE_TAKE, F.SLATE_TAKE_PH, t2_six - 0.03))
    add(Tape(F.QUOTE_TXT[0], -1550.0, 4800.0, 150.0, t_in=t2_said - 0.1, align="left", rgb=TAPE_WHITE, seed=4, rot=-0.6))
    add(Tape(F.QUOTE_TXT[1], -1550.0, 5060.0, 150.0, t_in=t2_said + 0.05, align="left", rgb=TAPE_WHITE, seed=5, rot=-0.6))
    add(Note(F.QUOTE_SRC, -1530.0, 5480.0, 108.0, t_in=t2_said + 0.2, align="left"))
    bS = (-1750.0, 2050.0, 1750.0, 5560.0)

    # ============================================================ CANS: the $1.75 billion, to scale (lines 3, 8)
    P = 64.0
    cx0 = -F.CAN_COLS * P / 2
    cans_y0 = 7480.0
    gapAB = 300.0
    cans = add(Cans(cx0, cans_y0, P, gapAB, t3_money - 0.1, t3_backers - 0.05, t8_three - 0.03))
    bl_away = (L(8) - 0.3, None)
    add(Paint(F.CANS_HEAD, 0.0, 6720.0, 330.0, t_in=t3_rounds + 0.1, appear="rise", max_w=3300))
    add(Tape(F.CANS_KEY, 0.0, 6860.0, 135.0, t_in=t3_rounds + 0.25, rgb=TAPE_YELLOW, seed=6))
    add(Tape(F.R1_TXT, cx0, 7230.0, 120.0, t_in=t3_two - 0.05, align="left", rgb=TAPE_WHITE, seed=7))
    yB = cans.row_y(F.ROWS1)
    add(Tape(F.R2_TXT, cx0, yB - 255.0, 120.0, t_in=t3_backers - 0.05, align="left", rgb=TAPE_WHITE, seed=8))
    yb_end = cans.bottom()
    dy0 = yb_end + 170.0
    d1 = Dymo(F.BACKERS[0], cx0, dy0, 128.0, t_in=t3_disney - 0.05, away=bl_away)
    add(d1)
    d2 = Dymo(F.BACKERS[1], d1.rect()[2] + 70, dy0, 128.0, t_in=t3_nbc - 0.05, away=bl_away)
    add(d2)
    add(Dymo(F.BACKERS[2], d2.rect()[2] + 70, dy0, 128.0, t_in=t3_nbc + 0.35, away=bl_away))
    add(Note(F.BACKERS_SRC, cx0, dy0 + 420.0, 110.0, t_in=t3_nbc + 0.4, align="left", away=bl_away))
    bx0, by0, bx1, by1 = cans.back_box()
    add(Paint(F.BACK_TXT, 0.0, yb_end + 470.0, 330.0, rgb=PAINT_Y, land=t8_three - 0.03, ph=F.BACK_PH,
              t_in=L(8) - 0.15, max_w=3300, gain=0.1))
    add(Note(F.BACK_SUB, 0.0, yb_end + 680.0, 112.0, t_in=t8_rep, max_w=3300))
    bC_top = (-1750.0, 6330.0, 1750.0, yB - 200.0)
    bC = (-1750.0, 6330.0, 1750.0, dy0 + 470.0)
    bC8 = (-1750.0, 6330.0, 1750.0, yb_end + 760.0)

    # ============================================================ PHONE: the pitch and the launch (lines 4-5)
    scr = screen_rect()
    swipes = [t10_vert - 0.05, t10_take, t11_free + 0.1, t11_yt + 0.05, t12_format - 0.05]
    phone = add(Phone(L(4) - 0.35, t9_dark - 0.02, t10_twist - 0.1, swipes))
    pitch_away = (L(6) - 0.2, None)
    add(Paint(F.EP_TXT, PH_X, 6640.0, 760.0, rgb=PAINT_Y, land=t4_ten - 0.03, ph=F.EP_PH, t_in=t4_pitch, max_w=3200,
              away=pitch_away, gain=0.1))
    add(Note(F.EP_SUB, PH_X, 6860.0, 112.0, t_in=t4_less, max_w=3200, away=pitch_away))
    add(Paint(F.PITCH_HEAD, PH_X, 7390.0, 380.0, t_in=t4_phones - 0.05, max_w=3200, away=pitch_away))
    lt = Tape(F.LAUNCH_TXT, PH_X - 60, PH_Y + PH_H / 2 - 520.0, 125.0, t_in=t5_april - 0.05, rgb=TAPE_ORANGE,
              rot=-4.0, seed=11, away=pitch_away, z=72)
    add(lt)
    stars = [(PH_X - 1080, 8200, 230, -6), (PH_X + 1080, 7900, 200, 10), (PH_X - 1150, 9300, 190, 14),
             (PH_X + 1120, 9200, 240, -12), (PH_X - 960, 10150, 170, 4)]
    sc_ = [TAPE_YELLOW, TAPE_PINK, TAPE_BLUE, TAPE_GREEN, TAPE_YELLOW]
    for k, (sx, sy, sr, srot) in enumerate(stars):
        add(Star(sx, sy, sr, t5_stars - 0.08 + 0.07 * k, sc_[k], srot, away=pitch_away))
    add(Tape(F.STARS_TXT, PH_X + 40, scr.top() + 160.0, 125.0, t_in=t5_big - 0.05, rgb=TAPE_YELLOW, rot=3.0, seed=12,
             away=pitch_away, z=72))
    bP = (PH_X - 1650.0, 5950.0, PH_X + 1650.0, PH_Y + PH_H / 2 + 80.0)

    # ============================================================ GHOST LIGHT and the blackout (line 9)
    GX, GY = 3350.0, 6650.0
    add(GhostLight(GX, GY))
    add(GhostBulb(GX, GY))
    add(Tape(F.LAST_TXT, GX - 500.0, GY + 700.0, 175.0, t_in=t9_dec - 0.05, align="left", rgb=TAPE_WHITE, seed=13,
             rot=-2.0, z=89.3, away=(t10_twist - 0.35, None)))
    t_relight = L(13) - 0.35
    blackout = add(Blackout(t9_dark - 0.02, t_relight, (GX, GY, 2300.0), (PH_X, PH_Y, 2600.0), t10_twist - 0.1))

    # ============================================================ the twist: the feed, free (lines 10-12)
    add(FeedGlow(PH_X, PH_Y, 3000.0, t10_twist - 0.1, swipes))
    tw_away = (L(13) - 0.1, None)
    lab_away = (L(12) - 0.15, None)
    add(Paint(F.FREE_TXT, PH_X, 6620.0, 760.0, rgb=PAINT_Y, t_in=t11_free - 0.04, appear="rise", away=lab_away,
              z=89.5, gain=0.1))
    tx0 = PH_X - 1500.0
    dt = Dymo(F.TT_TXT, tx0, 6800.0, 128.0, t_in=t11_tt - 0.05, away=lab_away, z=89.5)
    add(dt)
    add(Note(F.TT_SUB, dt.rect()[2] + 60.0, 6800.0 + 128 * 1.6 / 2 + 40, 104.0, t_in=t11_tt + 0.1, align="left",
             away=lab_away, z=89.5, rgb=(210, 204, 192)))
    dy = Dymo(F.YT_TXT, tx0, 7090.0, 128.0, t_in=t11_yt - 0.05, away=lab_away, z=89.5)
    add(dy)
    add(Note(F.YT_SUB, dy.rect()[2] + 60.0, 7090.0 + 128 * 1.6 / 2 + 40, 104.0, t_in=t11_yt + 0.15, align="left",
             away=lab_away, z=89.5, rgb=(210, 204, 192)))
    here = Tape(F.HERE_TXT, PH_X - 380.0, PH_Y - PH_H / 2 - 560.0, 130.0, t_in=t12_format - 0.05, align="center",
                rgb=TAPE_PINK, rot=-3.0, seed=14, z=89.6, away=tw_away)
    add(here)
    add(TapeArrow(PH_X + 330.0, PH_Y - PH_H / 2 - 420.0, PH_X + 330.0, PH_Y - PH_H / 2 + 120.0, t12_format + 0.1,
                  rgb=TAPE_PINK, w=50.0, away=tw_away))

    # ============================================================ BARS: too few paid (lines 6-7)
    BX = 2800.0
    bar_x0 = BX - F.GOAL_BAR_PX / 2
    add(Paint(F.PAID_HEAD, BX, 13100.0, 470.0, t_in=L(6) - 0.15, max_w=3300))
    add(Tape(F.PRICE_TXT, BX, 13280.0, 118.0, t_in=L(6) + 0.05, rgb=TAPE_GREEN, seed=15))
    add(Paint(F.GOAL_TXT, bar_x0, 14140.0, 430.0, t_in=t6_few - 0.1, appear="rise", align="left"))
    gl_w = mw(F.GOAL_TXT, 430.0, "paint", 0.01)
    add(Note(F.GOAL_LAB + " (REPORTED)", bar_x0 + gl_w + 80.0, 14140.0, 118.0, t_in=t6_few, align="left"))
    add(TapeBar(bar_x0, 14260.0, F.GOAL_BAR_PX, 270.0, t6_few - 0.05, TAPE_WHITE, dashed=True, dur=0.7))
    add(Paint(F.SUBS_TXT, bar_x0, 15230.0, 430.0, rgb=PAINT_Y, land=t7_half - 0.03, ph=F.SUBS_PH, t_in=L(7) - 0.1,
              align="left", gain=0.1))
    sw = mw(F.SUBS_TXT, 430.0, "paint", 0.01)
    add(Note(F.SUBS_LAB, bar_x0 + sw + 80.0, 15230.0, 118.0, t_in=t7_half + 0.1, align="left"))
    add(TapeBar(bar_x0, 15350.0, F.SUBS_BAR_PX, 270.0, t7_half - 0.02, TAPE_PINK, dur=0.15))
    add(Note(F.SUBS_SRC, bar_x0, 15880.0, 112.0, t_in=t7_subs, align="left", max_w=3300))
    bB = (BX - 1750.0, 12550.0, BX + 1750.0, 15960.0)

    # ============================================================ LESSON (lines 13-14)
    LX = 5600.0
    add(Paint(F.LESSON[0], LX, -560.0, 620.0, t_in=t13_lesson + 0.05, appear="type", dur=0.45, max_w=3300))
    add(Paint(F.LESSON[1], LX, 160.0, 620.0, rgb=PAINT_Y, t_in=t13_buy - 0.08, appear="type", dur=0.4, max_w=3300))
    sq_x, sq_y, sq = LX - 900.0, 1500.0, 640.0
    add(TapeBar(sq_x - sq / 2, sq_y - sq / 2, sq, sq, t14_test - 0.3, TAPE_WHITE, dashed=True, dur=0.3))
    add(OneCan(sq_x, sq_y, 330.0, t14_test - 0.1))
    add(Tape(F.TEST_TXT, sq_x, sq_y + sq / 2 + 80.0, 125.0, t_in=t14_small - 0.1, rgb=TAPE_YELLOW, seed=16))
    add(Tick(sq_x + 420.0, sq_y - 250.0, 300.0, t14_small + 0.1))
    add(TapeArrow(sq_x + 430.0, sq_y + 20.0, LX + 250.0, sq_y + 20.0, t14_before - 0.05, rgb=TAPE_WHITE, w=56.0))
    big = Cans(LX + 330.0, sq_y - 170.0, 64.0, 0.0, t14_spend - 0.12, 1e9, 1e9, roll=0.25)
    big.rows, big.cols, big.w = 6, 10, 10 * 64.0                     # a block of cans: spend big (illustration)
    add(big)
    add(Tape(F.THEN_TXT, LX + 600.0, sq_y + sq / 2 + 80.0, 125.0, t_in=t14_spend - 0.05, rgb=TAPE_GREEN, seed=17))
    bL = (LX - 1650.0, -1250.0, LX + 1650.0, 2650.0)

    # ============================================================ props
    add(Cable([(-2600.0, -4200.0), (-2300.0, -1000.0), (-2500.0, 2600.0), (-2150.0, 6000.0), (-2450.0, 9800.0),
               (-2200.0, 13500.0)], 70.0, seed=2))
    add(Cable([(GX - 200.0, GY + 300.0), (2500.0, 8200.0), (2350.0, 10800.0), (1500.0, 12100.0), (-900.0, 12300.0),
               (-2300.0, 13600.0)], 60.0, (34, 24, 18), seed=5))
    add(Cable([(8000.0, -3000.0), (7700.0, 1500.0), (7900.0, 5200.0), (7500.0, 9000.0), (7800.0, 13500.0)], 64.0, seed=9))
    add(Sandbag(-2350.0, 3900.0, 78.0))
    add(Sandbag(2200.0, 2600.0, -12.0, 820.0))
    add(Sandbag(2350.0, 11500.0, 30.0, 800.0))
    add(AppleBox(5200.0, 12300.0, 8.0))
    add(AppleBox(-2300.0, 11400.0, -80.0, 900.0, 520.0))
    add(AppleBox(8100.0, 4300.0, 84.0, 880.0, 520.0))
    marks = []
    for k in range(60):
        x = -2600 + hsh(k, 1) * 11000
        y = -4000 + hsh(k, 2) * 21000
        kind = "TXL"[int(hsh(k, 3) * 3)]
        rgb = [TAPE_PINK, TAPE_YELLOW, TAPE_BLUE, TAPE_GREEN, TAPE_WHITE, TAPE_ORANGE][int(hsh(k, 4) * 6)]
        marks.append((x, y, kind, rgb, hsh(k, 5) * 90))
    keep = []
    zones = [bA, bS, (bC8[0], bC8[1], bC8[2], bC8[3]), bP, bB, bL, (GX - 1200, GY - 1200, GX + 1200, GY + 1400)]
    for m_ in marks:
        if not any(z0 - 250 < m_[0] < z2 + 250 and z1 - 250 < m_[1] < z3 + 250 for (z0, z1, z2, z3) in zones):
            keep.append(m_)
    add(Spike(keep))

    # ============================================================ lights
    def win(a, b, lo=0.55):
        return [(-5.0, lo), (a - 0.4, lo), (a, 1.0), (b, 1.0), (b + 0.5, lo)]
    add(Lights([
        (0.0, -900.0, 4300.0, WARM, 0.26, 1.1, [(-5.0, 1.0)]),
        (0.0, 3600.0, 3600.0, WARM, 0.22, 1.0, win(L(2), E(2) + 0.3)),
        (0.0, 8800.0, 4600.0, WARM, 0.24, 1.15, win(L(3), E(8) + 0.3)),
        (PH_X, 8300.0, 4200.0, WARM, 0.22, 1.2, win(L(4), E(12))),
        (BX, 14200.0, 4000.0, WARM, 0.24, 1.0, win(L(6), E(7) + 0.3)),
        (LX, 700.0, 4200.0, WARM, 0.24, 1.1, win(L(13), dur + 1)),
        (GX, GY, 2400.0, WARM, 0.16, 1.0, [(-5.0, 1.0)]),
    ]))

    # ============================================================ camera
    z0 = frame(0.0, *bA, rot=-0.1)
    frame(t1_billion + 0.1, *bA, rot=-0.08, k=1.012, light=(0, -700))
    frame(E(1) + 0.05, *bA, rot=-0.06, k=1.02, light=(0, -400))
    # SLATE
    frame(L(2) + 0.35, *bS, rot=0.06, light=(0, 3500))
    frame(t2_shut + 0.1, *bS, rot=0.05, k=1.01, light=(0, 3400))
    frame(E(2) + 0.1, *bS, rot=0.04, k=1.018, light=(0, 4200))
    # CANS: the top block, then the whole field
    bClose = (cx0 - 80.0, 7180.0, cx0 + 1520.0, 8420.0)
    frame(L(3) + 0.25, *bClose, rot=-0.06, light=(cx0 + 700, 7600), zmax=2.2)
    frame(t3_rounds + 0.05, *bClose, rot=-0.05, k=1.04, light=(cx0 + 700, 7900), zmax=2.2)
    frame(t3_rounds + 0.6, *bC_top, rot=-0.04, k=1.0, light=(0, 7900))
    frame(t3_backers + 0.35, *bC, rot=-0.03, light=(0, 8800))
    frame(E(3) + 0.1, *bC, rot=-0.02, k=1.01, light=(0, 9300))
    # PHONE: the pitch, the launch
    frame(L(4) + 0.25, *bP, rot=0.05, light=(PH_X, 7600))
    frame(t4_ten + 0.2, *bP, rot=0.045, k=1.01, light=(PH_X, 7400))
    frame(E(4) + 0.05, *bP, rot=0.04, k=1.018, light=(PH_X, 8200))
    frame(t5_april + 0.1, *bP, rot=0.03, k=1.022, light=(PH_X, 9600))
    frame(E(5) + 0.1, *bP, rot=0.02, k=1.03, light=(PH_X, 8600))
    # BARS
    frame(L(6) + 0.25, *bB, rot=-0.05, light=(BX, 13800))
    frame(t6_paid + 0.1, *bB, rot=-0.045, k=1.008, light=(BX, 14300))
    frame(t7_half + 0.2, *bB, rot=-0.04, k=1.016, light=(bar_x0 + 600, 15300))
    frame(E(7) - 0.1, *bB, rot=-0.035, k=1.02, light=(bar_x0 + 600, 15300))
    # CANS again: the reported $350 million left
    frame(L(8) + 0.25, *bC8, rot=0.05, light=(0, 9800))
    frame(t8_three + 0.3, *bC8, rot=0.045, k=1.008, light=((bx0 + bx1) / 2, (by0 + by1) / 2))
    frame(E(8) + 0.1, *bC8, rot=0.04, k=1.016, light=((bx0 + bx1) / 2, (by0 + by1) / 2 + 300))
    # PHONE + GHOST LIGHT: the last day, the blackout
    bG = (GX - 900.0, 5950.0, PH_X + 1300.0, PH_Y + PH_H / 2 + 80.0)
    frame(L(9) + 0.3, *bG, rot=-0.05, light=(GX + 900, GY + 1200))
    frame(t9_dark + 0.1, *bG, rot=-0.045, k=1.01, light=(GX + 600, GY + 900))
    frame(E(9) + 0.25, *bG, rot=-0.04, k=1.02, light=(GX + 600, GY + 900))
    # the twist: back to the phone, then into it
    bT = (PH_X - 1650.0, 5900.0, PH_X + 1650.0, PH_Y + PH_H / 2 + 80.0)
    bPh = (PH_X - PH_W / 2 - 420.0, PH_Y - PH_H / 2 - 260.0, PH_X + PH_W / 2 + 420.0, PH_Y + PH_H / 2 + 160.0)
    frame(t10_twist + 0.3, *bPh, rot=0.04, light=(PH_X, PH_Y))
    frame(t10_take + 0.05, *bPh, rot=0.035, k=1.03, light=(PH_X, PH_Y))
    frame(t11_free + 0.2, *bT, rot=0.03, k=1.0, light=(PH_X, 7300))
    frame(E(11) - 0.05, *bT, rot=0.025, k=1.02, light=(PH_X, 7300))
    bIn = (scr.left() - 120.0, PH_Y - PH_H / 2 - 700.0, scr.right() + 120.0, scr.bottom() + 80.0)
    frame(t12_right - 0.05, *bIn, rot=0.0, light=(PH_X, scr.centerY()), strength=0.12)
    frame(E(12) + 0.25, *bIn, rot=-0.01, k=1.01, light=(PH_X, scr.centerY()), strength=0.12)
    # LESSON
    frame(L(13) + 0.3, *bL, rot=-0.05, light=(LX, -200))
    frame(t13_demand + 0.1, *bL, rot=-0.045, k=1.008, light=(LX, 200))
    frame(t14_small + 0.1, *bL, rot=-0.04, k=1.014, light=(LX, 1200))
    frame(t14_big + 0.05, *bL, rot=-0.035, k=1.018, light=(LX, 1400))
    frame(E(14) - 0.3, *bL, rot=-0.033, k=1.02, light=(LX, 1400))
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
    assert t14_big + 0.4 < t_A < hold[0] - 0.05, ("no room for the loop", t14_big, t_A, hold[0])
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

    add(Band(0.655, False, dark=blackout.k))
    add(Band(0.061, True, soft=0.014))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound
    film.cue("impact", t2_six - 0.02, 0.05)
    film.cue("impact", t4_ten - 0.02, 0.07)
    film.cue("impact", t7_half - 0.02, 0.07)
    film.cue("impact", t8_three - 0.02, 0.08)
    film.cue("boom", t9_dark - 0.02, 0.22)
    film.cue("riser", t9_dark + 0.25, 0.04, dur=max(0.3, L(10) - 0.12 - (t9_dark + 0.25)))   # ends before "The twist"
    film.cue("impact", t11_free - 0.02, 0.07)
    for j in range(3):
        film.cue("stamp", t_relight + 0.12 + 0.18 * j, 0.06)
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
        if x["type"] not in ("whoosh", "boom") and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.05)
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer", "ticks", "marker", "pop", "drop") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.04)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.1, l2=E(2), l3a=t3_rounds + 0.4, l3=E(3) + 0.05, l4=E(4) + 0.05,
                      l5=E(5) + 0.1, l6=E(6) + 0.1, l7=E(7) + 0.1, l8=E(8) + 0.1, l9a=t9_dec + 0.4, l9=E(9) + 0.2,
                      l10=E(10), l11=E(11) - 0.05, l12=E(12) + 0.2, l13=E(13), l14=t14_big + 0.3, end=dur - 0.2)
    film._timing_report = T.report()
    return film
