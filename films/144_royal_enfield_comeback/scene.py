"""144: ROYAL ENFIELD ALMOST SHUT DOWN. NOW IT SELLS 10 LAKH BIKES.  Vertical Short (1080x1920) on this film's own
world, THE HIGH PASS (make_board.py textures): a Himalayan switchback road at night. A dark scree slope under a cold
moon; six legs of tarmac joined by hairpin bends climb it, with white edge dashes, black-and-white parapet blocks on the
valley side and yellow chevron boards on every bend; white kilometre stones with yellow caps; yellow road-sign boards
on striped posts; prayer flags strung across the pass at the top. Words are painted on the rock in road-line yellow
and white (Barlow Condensed Black, a highway-sign face); signs use Overpass Bold.

  TRUE SCALE  one headlight on the road = 1,000 motorcycles a year (facts.LIGHT_UNIT). Around 2000 the road carries 24
              lights (2,000 a month); the 72 places of the factory's capacity then are road studs; FY2025's sales are
              1,010 lights that switch on up every bend of the mountain.
  FRAME 0     the foot of the road: 24 headlights on the first leg; ROYAL ENFIELD, a giant 2,000, BIKES PER MONTH,
              AROUND 2000; a red road sign NEARLY SHUT DOWN; HOW DID IT GET TO / 10 LAKH A YEAR?
  THE STORY   push in on the first leg (the capacity studs, A THIRD OF CAPACITY); up one bend per line: the Bullet
              photo with PRONE TO BREAKDOWNS and HUGE LOSSES (one light blinks amber); a signpost EICHER'S BOARD, 2000:
              SHUT DOWN / SELL IT; SIDDHARTHA LAL, THEN 26 ... TOOK CHARGE; four kilometre stones (the fixes); WITHIN
              10 YEARS, DEMAND > CAPACITY. Pull back over the whole mountain while the lights switch on up the road:
              10,09,900 lands on 'ten'; the first 24 lights bracketed (2000 PACE), OVER 40x, FY2026 12 LAKH+. Up to the
              pass: THE LESSON. On 'started' the camera dives back down as the lights switch off behind it: the
              frame-0 key (the last 0.6 s held frame by frame, as 128-143).
World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Resting frames keep lettering between
7 % and 64 % of the height and 5 % and 88 % of the width; Band redraws the slope below 65.5 % and a dark fade above 6.1 %.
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
from engine import (SAMPLING, Board, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint,  # noqa: E402
                    partial_path, ramp, text_width)

# ------------------------------------------------------------------ the look
BG = (8, 10, 16)
DIM = (3, 4, 8)
WHITE = (244, 242, 236)
YEL = (255, 204, 38)             # road-line yellow paint
SIGN_Y = (250, 196, 18)          # road-sign yellow
BLACK = (18, 18, 20)
RED = (226, 54, 44)
AMBER = (255, 160, 30)
GREY = (176, 184, 198)           # notes
LAMP = (255, 214, 140)           # headlight glow
LAMP_C = (255, 246, 222)         # headlight core
TAIL = (255, 40, 30)
STUD = (220, 232, 255)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
LX = 1400.0                      # legs run from x = -LX to +LX
RISE = 260.0                     # each leg climbs this much across
HR = [1380.0, 1050.0, 1150.0, 1330.0, 1000.0]  # hairpin radii (gap g sits inside hairpin g-1)
NL = 6
RW = 240.0                       # tarmac width


def leg_ends(k):
    """(x0, y0, x1, y1) of leg k's centre line."""
    y0 = -sum(RISE + 2 * HR[j] for j in range(k))
    if k % 2 == 0:
        return -LX, y0, LX, y0 - RISE
    return LX, y0, -LX, y0 - RISE


def leg_y(k, x):
    x0, y0, x1, y1 = leg_ends(k)
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)


def gap_box(g, x0=-LX, x1=LX, m=180.0):
    """Free rectangle (at the narrow end) between leg g-1 and leg g."""
    top = max(leg_y(g, x0), leg_y(g, x1)) + RW / 2 + m * 0.5
    bot = min(leg_y(g - 1, x0), leg_y(g - 1, x1)) - RW / 2 - m * 0.5
    return top, bot


def build_road():
    """Dense centre-line polyline [(x, y)] and arc length; s = 0 at the start of leg 0."""
    pts = []
    # entry: from off the board on the left, on leg 0's line
    for u in np.linspace(0, 1, 40, endpoint=False):
        x = -4600 + (-LX + 4600) * u
        pts.append((x, leg_y(0, x)))
    i0 = len(pts)
    for k in range(NL):
        x0, y0, x1, y1 = leg_ends(k)
        n = 120
        for u in np.linspace(0, 1, n, endpoint=False):
            pts.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u))
        if k < NL - 1:
            r = HR[k]
            cx, cy = x1, y1 - r
            side = 1 if k % 2 == 0 else -1          # bend to the right (even legs) or the left
            for u in np.linspace(0, 1, 90, endpoint=False):
                a = math.pi / 2 - side * math.pi * u if side == 1 else math.pi / 2 + math.pi * u
                pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    x0, y0, x1, y1 = leg_ends(NL - 1)
    i_end = len(pts)
    pts.append((x1, y1))
    # exit: on left and up, round to the pass beyond the top-left
    p0 = np.array([x1, y1]); p1 = np.array([x1 - 2400, y1 - 150]); p2 = np.array([x1 - 3600, y1 - 1200])
    for u in np.linspace(0, 1, 60)[1:]:
        q = (1 - u) ** 2 * p0 + 2 * (1 - u) * u * p1 + u * u * p2
        pts.append((float(q[0]), float(q[1])))
    for u in np.linspace(0, 1, 30)[1:]:
        pts.append((float(p2[0] - 700 * u), float(p2[1] - 3000 * u)))
    P = np.array(pts, np.float64)
    seg = np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1]))
    s = np.concatenate([[0.0], np.cumsum(seg)])
    s -= s[i0]
    return P, s, float(s[i_end])


ROAD, ROAD_S, S_TOP = build_road()          # S_TOP: arc length at the top of the last leg
D_LIGHT = S_TOP / F.LIGHTS_FY2025           # world px between two lights
LOOP = None


def road_at(s):
    x = float(np.interp(s, ROAD_S, ROAD[:, 0]))
    y = float(np.interp(s, ROAD_S, ROAD[:, 1]))
    x2 = float(np.interp(s + 8, ROAD_S, ROAD[:, 0]))
    y2 = float(np.interp(s + 8, ROAD_S, ROAD[:, 1]))
    d = math.hypot(x2 - x, y2 - y) or 1.0
    return x, y, (x2 - x) / d, (y2 - y) / d


def light_s(i):
    return (i + 0.5) * D_LIGHT


# ------------------------------------------------------------------ helpers (as in films 120-143)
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


def load_img(res, key, path, side, mode="RGBA"):
    if key not in res.imgs:
        im = Image.open(path).convert(mode if mode != "L" else "L")
        if max(im.size) > side:
            im.thumbnail((side, side), Image.LANCZOS)
        if mode == "L":
            a = np.asarray(im)
            arr = np.zeros(a.shape + (4,), np.uint8)
            arr[..., 3] = a
        else:
            arr = np.asarray(im.convert("RGBA"))
        arr = np.ascontiguousarray(arr)
        res.imgs[key] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType,
                                             alphaType=skia.AlphaType.kUnpremul_AlphaType).withDefaultMipmaps()
    return res.imgs[key]


def tex(res, name, full, mode="RGBA"):
    """A prep image at the size this render can show (full size at 1080 x 1920)."""
    side = int(min(full, max(64, full * res.scale / 0.28)))
    return load_img(res, f"{name}_{side}", res.prep / f"{name}.png", side, mode)


def tile_rect(c, img, rect, tw_, ox=0.0, oy=0.0, p=None, th_=None):
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles, never an image shader)."""
    th_ = th_ or tw_ * img.height() / img.width()
    c.save()
    c.clipRect(rect, skia.ClipOp.kIntersect, True)
    x0 = math.floor((rect.left() - ox) / tw_) * tw_ + ox
    y0 = math.floor((rect.top() - oy) / th_) * th_ + oy
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw_ + 0.5, th_ + 0.5), SAMPLING, p)
            x += tw_
        y += th_
    c.restore()


def col(c, a=255):
    return skia.Color(int(c[0]), int(c[1]), int(c[2]), int(max(0, min(255, a))))


def lin(x0, y0, x1, y1, cols, pos=None, mode=skia.TileMode.kClamp):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                               [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos, mode))
    return p


def rad(x, y, r, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), max(1.0, r),
                                               [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos))
    return p


def hsh(i, salt=0):
    """A steady pseudo-random 0..1 per index."""
    v = math.sin(i * 12.9898 + salt * 78.233) * 43758.5453
    return v - math.floor(v)


def pop_scale(t, t_in, dur=0.3, s0=0.55):
    if t_in <= 0:
        return 1.0
    u = ramp(t, t_in, dur)
    return s0 + (1 - s0) * ease_out_back(u, 2.2)


def glow_sprite(res):
    """A soft round headlight glow (white, premultiplied), drawn tinted with drawImageRect."""
    if "glow" not in res.imgs:
        n = 96
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        d = np.hypot(xx - n / 2 + 0.5, yy - n / 2 + 0.5) / (n / 2)
        a = np.clip(1 - d, 0, 1) ** 2.2
        arr = np.zeros((n, n, 4), np.uint8)
        arr[..., 0] = arr[..., 1] = arr[..., 2] = 255
        arr[..., 3] = (a * 255).astype(np.uint8)
        res.imgs["glow"] = skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.ColorType.kRGBA_8888_ColorType,
                                                alphaType=skia.AlphaType.kUnpremul_AlphaType)
    return res.imgs["glow"]


# ------------------------------------------------------------------ items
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


class Label(It):
    """A line of lettering painted on the rock. style: 'white', 'yellow', 'red', 'amber', 'grey', 'black'. Painted
    styles (font 'paint') get a dark halo and a little paint wear. anim: 'pop', 'fade', 'wipe'. A figure may wait as a
    placeholder `ph` from t_in until t_land, when it lands whole with a jolt; it never shows any other number."""
    z = 70
    RGB = {"white": WHITE, "yellow": YEL, "red": RED, "amber": AMBER, "grey": GREY, "black": BLACK}

    def __init__(self, text, x, y, size, font="paint", style="white", rgb=None, t_in=-5.0, align="center", track=0.0,
                 t_land=None, ph=None, max_w=None, sound=None, t_out=None, z=None, anim="pop", pulse=(),
                 ph_rgb=None, dur=None, halo=True, wear=None):
        super().__init__(t_in, t_out, z, True)
        self.text, self.x, self.y, self.size, self.font, self.style = text, x, y, size, font, style
        self.rgb = rgb or self.RGB.get(style, WHITE)
        self.align, self.track, self.t_land, self.max_w, self.sound = align, track, t_land, max_w, sound
        self.ph, self.anim, self.pulse = ph, anim, pulse
        self.ph_rgb = ph_rgb or (120, 126, 140)
        self.halo = halo
        self.wear = (font == "paint") if wear is None else wear
        self.dur = dur or (0.3 if anim == "pop" else 0.3 if anim == "wipe" else 0.22)

    def sz(self, res):
        if self.max_w:
            w = max(tw(res, s, 1000, self.font, self.track) for s in ([self.text] + ([self.ph] if self.ph else [])))
            return min(self.size, self.max_w / max(1e-6, w) * 1000)
        return self.size

    def box(self, res, text=None):
        text = text or self.text
        s = self.sz(res)
        w = tw(res, text, s, self.font, self.track)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        desc = 0.22 if any(ch in text for ch in "gjpqy,()$\u2019") else 0.04
        top = cap_h(res, self.font, s) * (1.08 if any(ch in text for ch in "?%\"'$#*+\u2212\u2248") else 1.0)
        return x0, self.y - top, x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 1200)

    def cues(self):
        out = []
        if self.t_land is not None and self.t_land > 0:
            out.append((self.sound or "impact", self.t_land, 0.2, {}))
            if self.ph and self.t_in > 0:
                out.append(("click", self.t_in, 0.08, {}))
        elif self.t_in > 0 and self.sound != "none":
            out.append((self.sound or ("marker" if self.anim == "wipe" else "pop" if self.anim == "pop" else "click"),
                        self.t_in, 0.1, {}))
        return out

    def ink(self, c, res, text, x, y, s, a, rgb):
        if a <= 0.01:
            return
        if self.halo:
            dtext(c, res, text, x, y + s * 0.02, s, self.font, paint((0, 0, 0), 0.75 * a, blur=s * 0.07),
                  self.track, self.align)
        if self.wear and s * res.screen_scale > 6:
            x0, y0, x1, y1 = self.box(res, text)
            r = skia.Rect.MakeLTRB(x0 - 20, y0 - 20, x1 + 20, y1 + 20)
            c.saveLayer(r, None)
            dtext(c, res, text, x, y, s, self.font, paint(rgb, 0.97 * a), self.track, self.align)
            wp = skia.Paint(AntiAlias=True)
            wp.setBlendMode(skia.BlendMode.kDstOut)
            wp.setAlphaf(0.42)
            tile_rect(c, tex(res, "wear", 512, "L"), r, BOARD.WEAR_W * (0.35 + 0.65 * min(1.0, s / 900)), 0, 0, wp)
            c.restore()
        else:
            dtext(c, res, text, x, y, s, self.font, paint(rgb, 0.97 * a), self.track, self.align)

    def state(self, t):
        if self.t_land is None:
            return self.text, self.rgb, None
        if t < self.t_land:
            return (self.ph, self.ph_rgb, None) if self.ph else None
        return self.text, self.rgb, self.t_land

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        st = self.state(t)
        if st is None:
            return
        text, rgb, jolt = st
        if self.t_in > 0 and t < self.t_in:
            return
        s = self.sz(res)
        c.save()
        x0, y0, x1, y1 = self.box(res, text)
        cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
        sc = 1.0
        if self.t_in > 0 and t < self.t_in + self.dur and (jolt is None or self.ph is None):
            if self.anim == "pop":
                sc = pop_scale(t, self.t_in, self.dur)
                a *= min(1.0, (t - self.t_in) / 0.07)
            elif self.anim == "wipe":
                u = (t - self.t_in) / self.dur
                c.clipRect(skia.Rect.MakeLTRB(x0 - s, y0 - s, x0 + (x1 - x0 + s * 0.3) * ease_in_out(u), y1 + s))
            else:
                a *= ease_in_out((t - self.t_in) / self.dur)
        if jolt is not None and t < jolt + 0.24:
            u = (t - jolt) / 0.24
            sc *= 1.14 - 0.14 * ease_out_cubic(u)
        for tp in self.pulse:
            if tp <= t < tp + 0.34:
                u = (t - tp) / 0.34
                sc *= 1 + 0.06 * math.sin(math.pi * u)
        if sc != 1.0:
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        self.ink(c, res, text, self.x, self.y, s, a, rgb)
        c.restore()


class Mountain(Board):
    """The slope: tiled scree, a little paler and bluer up high (frost), darker towards the valley; above the ridge
    the night sky with stars and a cold moon."""
    z = -100

    def __init__(self, ridge_y):
        super().__init__("scree.png", BOARD.SCREE_W)
        self.ridge_y = ridge_y
        rng = np.random.default_rng(4)
        self.stars = [(rng.uniform(-14000, 14000), rng.uniform(ridge_y - 9000, ridge_y - 500), rng.uniform(5, 16),
                       rng.uniform(0.3, 1.0)) for _ in range(260)]
        # the ridge line: a jagged silhouette, with a notch (the pass) on the left
        xs = np.arange(-16000, 16001, 400.0)
        ys = []
        for x in xs:
            y = ridge_y - 900 * math.sin(x / 2300 + 0.7) - 500 * math.sin(x / 900 + 2.0) - 260 * hsh(int(x), 3)
            y += 1400 * math.exp(-((x + 4200) / 1500) ** 2)            # the pass: a dip
            ys.append(y)
        self.ridge = list(zip(xs, ys))

    def draw(self, c, res, t):
        v = res.view
        tile_rect(c, tex(res, "scree", 1024), v, BOARD.SCREE_W, 0, 0)
        # large-scale relief (stretched once, overlay-like: darker and lighter patches)
        rl = load_img(res, "relief_rgb", res.prep / "relief.png", 256, "RGBA")
        rp = skia.Paint(AntiAlias=True)
        rp.setBlendMode(skia.BlendMode.kOverlay)
        rp.setAlphaf(0.6)
        c.drawImageRect(rl, skia.Rect.MakeLTRB(*BOARD.RELIEF_RECT), SAMPLING, rp)
        # frost up high, darkness down in the valley
        fr = lin(0, -14000, 0, 5000, [(150, 170, 210, 46), (60, 70, 100, 10), (0, 0, 0, 0), (0, 0, 0, 120)],
                 [0.0, 0.45, 0.72, 1.0])
        c.drawRect(v, fr)
        # moonlight from the upper left, a broad soft pool
        g = rad(-6000, -16000, 22000, [(150, 170, 220, 40), (90, 110, 160, 14), (0, 0, 0, 0)], [0.0, 0.5, 1.0])
        g.setBlendMode(skia.BlendMode.kScreen)
        c.drawRect(v, g)
        if v.top() < self.ridge_y + 1500:
            sky = skia.Path()
            sky.moveTo(self.ridge[0][0], self.ridge_y - 20000)
            for x, y in self.ridge:
                sky.lineTo(x, y)
            sky.lineTo(self.ridge[-1][0], self.ridge_y - 20000)
            sky.close()
            c.drawPath(sky, lin(0, self.ridge_y - 9000, 0, self.ridge_y,
                                [(6, 8, 22), (16, 22, 48), (34, 44, 78)], [0.0, 0.6, 1.0]))
            for x, y, r, k in self.stars:
                c.drawCircle(x, y, r, paint((230, 236, 255), 0.25 + 0.6 * k))
            c.drawCircle(5200, self.ridge_y - 5600, 520, paint((240, 244, 255), 0.95))
            c.drawCircle(5200, self.ridge_y - 5600, 1300, paint((200, 214, 255), 0.10, blur=500))
            rim = skia.Path()
            rim.moveTo(*self.ridge[0])
            for x, y in self.ridge[1:]:
                rim.lineTo(x, y)
            c.drawPath(rim, paint((200, 214, 240), 0.35, stroke=26))


class Road(It):
    """The switchback road: a gravel verge, tarmac (tiled) with white edge dashes, black-and-white parapet blocks
    along the valley side, a yellow chevron board on the outside of every bend."""
    z = -40

    def __init__(self):
        super().__init__(-5.0, None, None, False)
        P = ROAD
        self.path = skia.Path.Polygon([skia.Point(x, y) for x, y in P], False)
        sp = paint((0, 0, 0), 1.0, stroke=RW)
        sp.setStrokeJoin(skia.Paint.kRound_Join)
        self.outline = skia.Path()
        sp.getFillPath(self.path, self.outline)
        # edge lines: the centre line offset by +-(RW/2 - 18)
        d = np.gradient(P, axis=0)
        n = np.stack([-d[:, 1], d[:, 0]], 1)
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
        self.edges = []
        for sgn in (-1, 1):
            Q = P + n * sgn * (RW / 2 - 18)
            self.edges.append(skia.Path.Polygon([skia.Point(x, y) for x, y in Q], False))
        # parapet blocks on the downhill side of each leg and round the outside of each bend
        self.blocks = []
        for k in range(NL):
            x0, y0, x1, y1 = leg_ends(k)
            for j, u in enumerate(np.arange(0.04, 1.0, 0.075)):
                x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
                self.blocks.append((x, y + RW / 2 + 46, math.degrees(math.atan2(y1 - y0, x1 - x0)), j % 2))
        self.chev = []
        for k in range(NL - 1):
            x0, y0, x1, y1 = leg_ends(k)
            r = HR[k]
            cx, cy = x1, y1 - r
            side = 1 if k % 2 == 0 else -1
            for j, a in enumerate(np.linspace(-80, 80, 9)):
                aa = math.radians(a) if side == 1 else math.radians(180 - a)
                rr = r + RW / 2 + 46
                self.blocks.append((cx + rr * math.cos(aa), cy + rr * math.sin(aa), math.degrees(aa) + 90, j % 2))
            self.chev.append((cx + side * (r + RW / 2 + 330), cy, side))
        self.b = self.outline.computeTightBounds()

    def bounds(self, res):
        b = self.b
        return skia.Rect.MakeLTRB(b.left() - 800, b.top() - 800, b.right() + 800, b.bottom() + 800)

    def draw(self, c, res, t):
        z = res.screen_scale / res.scale
        fine = min(1.0, max(0.0, (z - 0.28) / 0.25))          # edge dashes and blocks fade out when far away
        vp = paint((14, 15, 20), 0.55, stroke=RW + 120, blur=30)
        vp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(self.path, vp)
        c.save()
        c.clipPath(self.outline, skia.ClipOp.kIntersect, True)
        tile_rect(c, tex(res, "tarmac", 512), res.view, BOARD.TARMAC_W, 0, 0)
        c.drawRect(res.view, paint((0, 0, 0), 0.18))
        c.restore()
        ep = paint((226, 228, 222), 0.75 * fine, stroke=10)
        ep.setPathEffect(skia.DashPathEffect.Make([70.0, 60.0], 0.0))
        if fine > 0.01:
            for e in self.edges:
                c.drawPath(e, ep)
        for x, y, ang, odd in (self.blocks if fine > 0.01 else ()):
            c.save(); c.translate(x, y); c.rotate(ang)
            c.drawRect(skia.Rect.MakeXYWH(-34, -18, 68, 36), paint((0, 0, 0), 0.5 * fine, blur=8))
            c.drawRect(skia.Rect.MakeXYWH(-30, -16, 60, 32), paint(WHITE if odd else (30, 30, 32), 0.9 * fine))
            c.restore()
        for x, y, side in self.chev:
            w, h = 520, 300
            r = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
            for px in (x - w * 0.3, x + w * 0.3):
                c.drawRect(skia.Rect.MakeXYWH(px - 14, y, 28, 420), paint((60, 60, 64), 0.9))
            c.drawRect(r.makeOffset(16, 22), paint((0, 0, 0), 0.5, blur=18))
            c.drawRect(r, paint(SIGN_Y, 0.95))
            for j in range(3):
                cxp = x + (j - 1) * 150 * side
                pth = skia.Path()
                pth.moveTo(cxp - 40 * side, y - 100); pth.lineTo(cxp + 40 * side, y); pth.lineTo(cxp - 40 * side, y + 100)
                c.drawPath(pth, paint(BLACK, 0.95, stroke=42))


class Lights(It):
    """TRUE SCALE headlights, 1 light = 1,000 motorcycles a year. Light i sits at arc length (i + 0.5) * D_LIGHT.
    on(i) / off(i) give the times it switches on and off; the first 24 are always on. Each light crawls a few px
    and twinkles with periods that divide the loop, so the last frame equals the first. `studs` (i, t_on) are dim
    road studs (the idle capacity) until their light comes on. `broken` = (i, t0, t1): that light stops and blinks
    amber."""
    z = 10

    def __init__(self, n, on, off, studs=(), broken=None):
        super().__init__(-5.0, None, None, False)
        self.n, self.on, self.off, self.studs, self.broken = n, on, off, dict(studs), broken
        self.pos = [road_at(light_s(i)) for i in range(n)]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(-6000, -14000, 6000, 1500)

    def cues(self):
        return []

    def lit_s(self, t):
        """Arc length up to which the road is lit at t (the lights below it are on)."""
        s_hi = light_s(F.LIGHTS_2000 - 1)
        lo, hi = F.LIGHTS_2000, self.n - 1
        if self.on(lo) <= t < self.off(lo):
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if self.on(mid) <= t < self.off(mid):
                    lo = mid
                else:
                    hi = mid - 1
            s_hi = light_s(lo)
        return s_hi + D_LIGHT * 0.5

    def draw(self, c, res, t):
        v = res.view
        z = res.screen_scale / res.scale
        if z < 0.6:                                           # far away: a warm haze along the lit road
            k = min(1.0, (0.6 - z) / 0.25)
            s_hi = self.lit_s(t)
            if s_hi > 50:
                idx = int(np.searchsorted(ROAD_S, s_hi))
                i0 = int(np.searchsorted(ROAD_S, 0.0))
                pts = [skia.Point(float(x), float(y)) for x, y in ROAD[i0:idx]]
                if len(pts) > 1:
                    pth = skia.Path.Polygon(pts, False)
                    gp0 = paint(LAMP, 0.42 * k, stroke=0.022 * FW / z, blur=0.014 * FW / z)
                    gp0.setBlendMode(skia.BlendMode.kScreen)
                    gp0.setStrokeJoin(skia.Paint.kRound_Join)
                    c.drawPath(pth, gp0)
        spr = glow_sprite(res)
        gp = skia.Paint(AntiAlias=True)
        gp.setBlendMode(skia.BlendMode.kScreen)
        gp.setColorFilter(skia.ColorFilters.Blend(col(LAMP), skia.BlendMode.kModulate))
        r_glow = max(46.0, 0.0062 * FW / z)                   # never under ~0.5 % of the frame width
        r_core = max(8.0, 0.0011 * FW / z)
        for i in range(self.n):
            x, y, dx, dy = self.pos[i]
            if not (v.left() - 200 < x < v.right() + 200 and v.top() - 200 < y < v.bottom() + 200):
                continue
            ton, toff = self.on(i), self.off(i)
            stud_t = self.studs.get(i)
            lit = ton <= t < toff
            if not lit:
                if stud_t is not None and stud_t <= t < toff:
                    k = ramp(t, stud_t, 0.15)
                    c.drawCircle(x, y, 9, paint(STUD, 0.55 * k))
                    c.drawCircle(x, y, 22, paint(STUD, 0.12 * k, blur=10))
                continue
            k = min(ramp(t, ton, 0.12) if ton > -1 else 1.0, 1 - ramp(t, toff - 0.12, 0.12) if toff < 1e8 else 1.0)
            ph = hsh(i, 1) * 6.283
            nn = 3 + int(hsh(i, 2) * 6)
            w = 2 * math.pi * nn / LOOP
            ds = 6.0 * math.sin(w * t + ph)
            tw_ = 0.85 + 0.15 * math.sin(2 * math.pi * (2 + int(hsh(i, 3) * 5)) / LOOP * t + ph * 1.7)
            rgb, blink = LAMP, 1.0
            if self.broken and i == self.broken[0] and self.broken[1] <= t < self.broken[2]:
                ds, rgb = 0.0, AMBER
                blink = 0.25 + 0.75 * (math.sin((t - self.broken[1]) * 2 * math.pi * 2.2) > 0)
            x_, y_ = x + dx * ds, y + dy * ds
            a = k * tw_ * blink
            r = r_glow
            gp.setAlphaf(min(1.0, 0.9 * a))
            if rgb != LAMP:
                gp2 = skia.Paint(AntiAlias=True)
                gp2.setBlendMode(skia.BlendMode.kScreen)
                gp2.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kModulate))
                gp2.setAlphaf(min(1.0, a))
                c.drawImageRect(spr, skia.Rect.MakeXYWH(x_ - r * 1.5, y_ - r * 1.5, r * 3, r * 3), SAMPLING, gp2)
            else:
                c.drawImageRect(spr, skia.Rect.MakeXYWH(x_ - r, y_ - r, 2 * r, 2 * r), SAMPLING, gp)
            c.drawCircle(x_ + dx * 6, y_ + dy * 6, r_core, paint(rgb if rgb != LAMP else LAMP_C, a))
            if r_core < 12:
                c.drawCircle(x_ - dx * 16, y_ - dy * 16, 4.5, paint(TAIL, 0.8 * a))


class Bracket(It):
    """A painted bracket under a stretch of the road (arc lengths s0..s1), offset `off` px below it, with end ticks;
    drawn on from the left at t_in."""
    z = 30

    def __init__(self, s0, s1, off, t_in, rgb=YEL, w=26, t_out=None, dur=0.35, sound="marker"):
        super().__init__(t_in, t_out, None, True)
        self.s0, self.s1, self.off, self.rgb, self.w, self.dur, self.sound = s0, s1, off, rgb, w, dur, sound
        x0, y0, _, _ = road_at(s0)
        x1, y1, _, _ = road_at(s1)
        p = skia.Path()
        p.moveTo(x0, y0 + off - 70); p.lineTo(x0, y0 + off); p.lineTo(x1, y1 + off); p.lineTo(x1, y1 + off - 70)
        self.path = p
        self.mid = ((x0 + x1) / 2, (y0 + y1) / 2 + off)
        self.b = p.computeTightBounds()

    def bounds(self, res):
        b = self.b
        return skia.Rect.MakeLTRB(b.left() - 400, b.top() - 400, b.right() + 400, b.bottom() + 400)

    def cues(self):
        return [(self.sound, self.t_in, 0.1, {})] if (self.t_in > 0 and self.sound) else []

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        if a <= 0.01:
            return
        u = ease_in_out(ramp(t, self.t_in, self.dur)) if self.t_in > 0 else 1.0
        pth = partial_path(self.path, u)
        c.drawPath(pth, paint((0, 0, 0), 0.6 * a, stroke=self.w + 20, blur=10))
        p = paint(self.rgb, 0.95 * a, stroke=self.w)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(pth, p)


class Arrow(It):
    """A painted arrow along a polyline (quadratic through the middle point), drawn on at t_in."""
    z = 30

    def __init__(self, pts, t_in, w=40, rgb=YEL, dur=0.35, t_out=None):
        super().__init__(t_in, t_out, None, True)
        p = skia.Path()
        p.moveTo(*pts[0])
        p.quadTo(*pts[1], *pts[2])
        self.path, self.w, self.rgb, self.dur = p, w, rgb, dur
        self.end = pts[2]
        dx, dy = pts[2][0] - pts[1][0], pts[2][1] - pts[1][1]
        d = math.hypot(dx, dy) or 1.0
        self.dir = (dx / d, dy / d)
        self.b = p.computeTightBounds()

    def bounds(self, res):
        b = self.b
        return skia.Rect.MakeLTRB(b.left() - 600, b.top() - 600, b.right() + 600, b.bottom() + 600)

    def cues(self):
        return [("marker", self.t_in, 0.1, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t)
        if a <= 0.01:
            return
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        pp = paint(self.rgb, 0.95 * a, stroke=self.w)
        pp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPath(partial_path(self.path, u), paint((0, 0, 0), 0.5 * a, stroke=self.w + 24, blur=12))
        c.drawPath(partial_path(self.path, u), pp)
        if u > 0.98:
            ex, ey = self.end
            dx, dy = self.dir
            h = self.w * 4.2
            head = skia.Path()
            head.moveTo(ex + dx * h * 0.3, ey + dy * h * 0.3)
            head.lineTo(ex - dx * h + dy * h * 0.6, ey - dy * h - dx * h * 0.6)
            head.lineTo(ex - dx * h - dy * h * 0.6, ey - dy * h + dx * h * 0.6)
            head.close()
            c.drawPath(head, paint(self.rgb, 0.95 * a))


class Sign(It):
    """A road-sign board on two striped posts: plate w x h centred at (x, y), optional arrow point ('left' / 'right'),
    a border and centred lines of text (Overpass Bold by default). Pops up at t_in."""
    z = 50

    def __init__(self, lines, x, y, w, h, size, t_in=-5.0, rgb=SIGN_Y, ink=BLACK, arrow=None, posts=True, t_out=None,
                 font="roadb", sound="pop", post_h=520.0):
        super().__init__(t_in, t_out, None, True)
        self.lines, self.x, self.y, self.w, self.h, self.size, self.rgb, self.ink = lines, x, y, w, h, size, rgb, ink
        self.arrow, self.posts, self.font, self.sound, self.post_h = arrow, posts, font, sound, post_h

    def plate(self):
        x0, y0, x1, y1 = self.x - self.w / 2, self.y - self.h / 2, self.x + self.w / 2, self.y + self.h / 2
        p = skia.Path()
        tip = self.h * 0.5
        if self.arrow == "left":
            p.moveTo(x0, self.y); p.lineTo(x0 + tip, y0); p.lineTo(x1, y0); p.lineTo(x1, y1); p.lineTo(x0 + tip, y1)
        elif self.arrow == "right":
            p.moveTo(x1, self.y); p.lineTo(x1 - tip, y1); p.lineTo(x0, y1); p.lineTo(x0, y0); p.lineTo(x1 - tip, y0)
        else:
            p.addRoundRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), 30, 30)
        p.close()
        return p

    def box(self, res):
        return self.x - self.w / 2, self.y - self.h / 2, self.x + self.w / 2, self.y + self.h / 2

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h * 2, self.x + self.w, self.y + self.h + self.post_h + 600)

    def cues(self):
        return [(self.sound, self.t_in, 0.12, {})] if (self.t_in > 0 and self.sound) else []

    def draw(self, c, res, t):
        if self.t_in > 0 and t < self.t_in:
            return
        a = self.fade(t)
        if a <= 0.01:
            return
        sc = pop_scale(t, self.t_in, 0.32, 0.6)
        a *= min(1.0, ramp(t, self.t_in, 0.08)) if self.t_in > 0 else 1.0
        c.save()
        c.translate(self.x, self.y + self.h / 2); c.scale(sc, sc); c.translate(-self.x, -self.y - self.h / 2)
        if self.posts:
            for px in ((self.x - self.w * 0.3, self.x + self.w * 0.3) if self.w > 900 else (self.x,)):
                y0 = self.y + self.h / 2 - 20
                c.drawRect(skia.Rect.MakeXYWH(px - 22 + 14, y0, 44, self.post_h).makeOffset(10, 0), paint((0, 0, 0), 0.4 * a, blur=10))
                for j in range(int(self.post_h // 90) + 1):
                    hh = min(90, self.post_h - j * 90)
                    if hh <= 0:
                        break
                    c.drawRect(skia.Rect.MakeXYWH(px - 22, y0 + j * 90, 44, hh), paint(WHITE if j % 2 else BLACK, 0.95 * a))
        pl = self.plate()
        c.drawPath(pl.makeOffset(18, 26) if hasattr(pl, "makeOffset") else pl, paint((0, 0, 0), 0.55 * a, blur=22))
        c.drawPath(pl, paint(self.rgb, a))
        inner = skia.Path()
        m = skia.Matrix()
        k = 1 - 44 / max(self.h, 1)
        m.setScale(1 - 44 / self.w, k, self.x, self.y)
        pl.transform(m, inner)
        c.drawPath(inner, paint(self.ink, 0.9 * a, stroke=14))
        n = len(self.lines)
        s = self.size
        ch = cap_h(res, self.font, s)
        gap = s * 0.4
        tot = n * ch + (n - 1) * gap
        y = self.y - tot / 2 + ch
        dx = (self.h * 0.18 if self.arrow == "left" else -self.h * 0.18 if self.arrow == "right" else 0)
        for ln in self.lines:
            ss = min(s, (self.w - self.h * 0.9 - 80) / max(1e-6, tw(res, ln, 1000, self.font)) * 1000)
            dtext(c, res, ln, self.x + dx, y - (ch - cap_h(res, self.font, ss)) / 2, ss, self.font, paint(self.ink, 0.97 * a),
                  0.0, "center")
            y += ch + gap
        c.restore()


class Stone(It):
    """An Indian kilometre stone: a white block with a rounded yellow cap, a number on the cap. Lights up (from a dim
    grey ghost to full colour) at t_in."""
    z = 50

    def __init__(self, x, y, w, h, num, t_in, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.w, self.h, self.num = x, y, w, h, num

    def box(self, res):
        return self.x - self.w / 2, self.y - self.h, self.x + self.w / 2, self.y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w * 2, self.y - self.h * 2, self.x + self.w * 2, self.y + self.h)

    def cues(self):
        return [("stamp", self.t_in, 0.12, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        k = ramp(t, self.t_in, 0.18) if self.t_in > 0 else 1.0
        sc = 1.0 + 0.12 * math.sin(math.pi * min(1.0, ramp(t, self.t_in, 0.3))) if self.t_in > 0 and t > self.t_in else 1.0
        x0, y0, x1, y1 = self.box(res)
        r = self.w / 2
        c.save()
        c.translate(self.x, self.y); c.scale(sc, sc); c.translate(-self.x, -self.y)
        body = skia.Path()
        body.moveTo(x0, y1); body.lineTo(x0, y0 + r); body.arcTo(skia.Rect.MakeLTRB(x0, y0, x1, y0 + 2 * r), 180, 180, False)
        body.lineTo(x1, y1); body.close()
        c.drawPath(body.makeOffset(14, 16) if hasattr(body, "makeOffset") else body, paint((0, 0, 0), 0.5 * a, blur=14))
        wcol = tuple(int(70 + (WHITE[i] - 70) * k) for i in range(3))
        ycol = tuple(int(70 + (SIGN_Y[i] - 70) * k) for i in range(3))
        c.drawPath(body, paint(wcol, 0.95 * a))
        cap = skia.Path()
        cy_ = y0 + self.h * 0.52
        cap.moveTo(x0, cy_); cap.lineTo(x0, y0 + r); cap.arcTo(skia.Rect.MakeLTRB(x0, y0, x1, y0 + 2 * r), 180, 180, False)
        cap.lineTo(x1, cy_); cap.close()
        c.drawPath(cap, paint(ycol, 0.97 * a))
        c.drawRect(skia.Rect.MakeLTRB(x0, y1 - 40, x1, y1), paint((40, 40, 44), 0.6 * a))
        s = self.w * 0.62
        dtext(c, res, str(self.num), self.x, y0 + r + cap_h(res, "roadb", s) * 0.5 + 10, s, "roadb",
              paint(BLACK, 0.95 * a * (0.35 + 0.65 * k)), 0.0, "center")
        c.restore()


class Photo(It):
    """A credited photo pasted on the rock like a poster: a white border, slightly turned, a soft shadow and a little
    wear; drops on at t_in."""
    z = 45

    def __init__(self, path, x, y, w, rot, t_in, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.path, self.x, self.y, self.w, self.rot = path, x, y, w, rot
        im = Image.open(path)
        self.h = w * im.height / im.width

    def box(self, res):
        return self.x - self.w / 2, self.y - self.h / 2, self.x + self.w / 2, self.y + self.h / 2

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h, self.x + self.w, self.y + self.h)

    def cues(self):
        return [("slide", self.t_in, 0.14, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        if self.t_in > 0 and t < self.t_in:
            return
        a = self.fade(t)
        if a <= 0.01:
            return
        u = ramp(t, self.t_in, 0.35) if self.t_in > 0 else 1.0
        sc = 1 + 0.12 * (1 - ease_out_cubic(u))
        a *= min(1.0, u * 3)
        img = load_img(res, "photo_bullet", self.path, int(min(1600, max(300, self.w * res.scale * 1.6))))
        c.save()
        c.translate(self.x, self.y); c.rotate(self.rot); c.scale(sc, sc)
        b = 46
        r = skia.Rect.MakeLTRB(-self.w / 2 - b, -self.h / 2 - b, self.w / 2 + b, self.h / 2 + b)
        c.drawRect(r.makeOffset(26, 36), paint((0, 0, 0), 0.6 * a, blur=40))
        c.drawRect(r, paint((232, 230, 222), a))
        pp = skia.Paint(AntiAlias=True)
        pp.setAlphaf(a)
        c.drawImageRect(img, skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2), SAMPLING, pp)
        c.drawRect(skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2),
                   lin(0, -self.h / 2, 0, self.h / 2, [(40, 60, 110, 40), (0, 0, 0, 0), (0, 0, 0, 70)]))
        c.restore()


class Flags(It):
    """Prayer flags strung between two poles across the pass: blue, white, red, green, yellow, fluttering (periods
    that divide the loop)."""
    z = 40

    def __init__(self, x0, y0, x1, y1, sag, n, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.x0, self.y0, self.x1, self.y1, self.sag, self.n = x0, y0, x1, y1, sag, n

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 600, min(self.y0, self.y1) - 1200, self.x1 + 600, max(self.y0, self.y1) + self.sag + 900)

    def draw(self, c, res, t):
        fa = self.fade(t)
        if fa <= 0.01:
            return
        cols = [(40, 90, 200), (236, 236, 230), (200, 40, 36), (40, 150, 70), (240, 190, 30)]
        for px, py in ((self.x0, self.y0), (self.x1, self.y1)):
            c.drawRect(skia.Rect.MakeXYWH(px - 18, py - 60, 36, 1500), paint((70, 60, 50), 0.95 * fa))
        string = skia.Path()
        pts = []
        for i in range(41):
            u = i / 40
            x = self.x0 + (self.x1 - self.x0) * u
            y = self.y0 + (self.y1 - self.y0) * u + self.sag * 4 * u * (1 - u)
            pts.append((x, y))
        string.moveTo(*pts[0])
        for q in pts[1:]:
            string.lineTo(*q)
        c.drawPath(string, paint((180, 170, 150), 0.8 * fa, stroke=8))
        for j in range(self.n):
            u = (j + 0.5) / self.n
            x = self.x0 + (self.x1 - self.x0) * u
            y = self.y0 + (self.y1 - self.y0) * u + self.sag * 4 * u * (1 - u)
            sw = 2 * math.pi * (2 + j % 3) / LOOP
            fl = 14 * math.sin(sw * t + j * 0.9)
            w, h = 150, 190
            p = skia.Path()
            p.moveTo(x - w / 2, y); p.lineTo(x + w / 2, y)
            p.lineTo(x + w / 2 + fl, y + h); p.lineTo(x - w / 2 + fl * 0.6, y + h * 0.96); p.close()
            c.drawPath(p, paint(cols[j % 5], 0.85 * fa))
            c.drawPath(p, paint((0, 0, 0), 0.25 * fa, stroke=4))


class Band(Item):
    """Bottom (top=False): from y down, the slope again (world-anchored), darkened, so the captions and the fixed lines
    sit on dark scree and nothing of the story shows through. Top (top=True): a dark fade (player icons)."""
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
        pp = skia.Paint(AntiAlias=True)
        pp.setAlphaf(0.55)
        tile_rect(c, tex(res, "scree", 1024), res.view, BOARD.SCREE_W, 0, 0, pp)
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 90), (0, 0, 0, 70), (0, 0, 0, 170)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, paint((0, 0, 0), 0.5))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0135, gap=0.022):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([H * self.fs] + [fit(res, s, 0.78 * W, "noteb", 0.02) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, H * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "noteb", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.02, "center")
            dtext(c, res, s, x, y, fs, "noteb", paint((226, 230, 238), 0.94), 0.02, "center")
        c.restore()


# ------------------------------------------------------------------ build
def build_film(doc):
    global LOOP
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    # the delivered video has round(dur * fps) - 3 frames (the AAC mux's -shortest drops the last three)
    LOOP = (round(dur * 30) - 3) / 30
    BOARD.make()
    look = dict(board="scree.png", bg=BG, grade=(0.98, 1.0, 1.05), grain=0.018, glow=0.10, vignette=0.42, curve=0.1,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []
    res = doc.res()

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.2, zmax=1.6, radius=None, anchor="center"):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        if anchor == "top":
            cy = y0 + (0.5 - TOP_F) * FH / z
        elif anchor == "bottom":
            cy = y1 - (BOT_F - 0.5) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.66 * FH / z, strength)
        return z

    def lab(*a, **kw):
        it = add(Label(*a, **kw))
        film._labels.append(it)
        return it

    def note(text, x, y, t_in=-5.0, size=180, align="center", style="grey", font="noteb", max_w=None, **kw):
        return lab(text, x, y, size, font, style, t_in=t_in, align=align, track=0.03, max_w=max_w, anim="fade",
                   halo=True, **kw)

    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_two, t1_month, t1_royal, t1_year = W(1, "two"), W(1, "month"), W(1, "Royal"), W(1, "year")
    t2_third, t2_factory, t2_make = W(2, "third"), W(2, "factory"), W(2, "make")
    t3_breaking, t3_business, t3_lost = W(3, "breaking"), W(3, "business"), W(3, "lost")
    t4_eicher, t4_board, t4_shut, t4_sell = W(4, "Aisher"), W(4, "board"), W(4, "shut"), W(4, "sell")
    t5_lal, t5_26, t5_believed, t5_charge = W(5, "Siddharth"), W(5, "twenty"), W(5, "believed"), W(5, "charge")
    t6_dealers, t6_buyers = W(6, "dealers"), W(6, "buyers")
    t7_engine, t7_showrooms, t7_rides = W(7, "engine"), W(7, "showrooms"), W(7, "rides")
    t8_decade, t8_demand, t8_outgrew, t8_factory = W(8, "decade"), W(8, "demand"), W(8, "outgrew"), W(8, "factory")
    t9_year, t9_march, t9_sold, t9_ten, t9_moto = W(9, "year"), W(9, "March"), W(9, "sold"), W(9, "ten"), W(9, "motorcycles")
    t10_forty, t10_pace, t10_later, t10_twelve = W(10, "forty"), W(10, "pace"), W(10, "later"), W(10, "twelve")
    t11_lesson, t11_losing, t11_loyal, t11_fixing, t11_killing = (W(11, "Lesson"), W(11, "losing"), W(11, "loyal"),
                                                                  W(11, "fixing"), W(11, "killing"))
    t12_rem, t12_started = W(12, "Remember"), W(12, "started")

    # ============================================================ the world
    top_y = leg_ends(NL - 1)[3]                               # the top of the road
    mtn = Mountain(top_y - 5200)
    film.items[film.items.index(film.board)] = mtn
    film.board = mtn
    add(Road())

    # lights: the first 24 always on; the rest switch on up the road on line 9 and off again (top first) on line 12
    S_ALL = light_s(F.LIGHTS_FY2025 - 1)
    t_on0, t_on1 = L(9) + 0.15, t9_ten - 0.12                 # the sweep up the mountain lands on 'ten'
    t_off0 = E(11) + 0.25                                     # the dive starts at E(11) + 0.1 (camera, below)
    t_off1 = hold0 - 0.45

    def on(i):
        if i < F.LIGHTS_2000:
            return -10.0
        return t_on0 + (t_on1 - t_on0) * (light_s(i) / S_ALL) ** 0.9

    def off(i):
        if i < F.LIGHTS_2000:
            return 1e9
        return t_off0 + (t_off1 - t_off0) * (1 - light_s(i) / S_ALL)

    t_studs = t2_third - 0.25
    studs = [(i, t_studs + 0.5 * (i - F.LIGHTS_2000) / (F.LIGHTS_CAPACITY - F.LIGHTS_2000))
             for i in range(F.LIGHTS_2000, F.LIGHTS_CAPACITY)]
    lights = add(Lights(F.LIGHTS_FY2025, on, off, studs=studs, broken=(9, t3_breaking - 0.05, L(4) + 0.3)))
    film._lights = lights

    # ============================================================ the hook (frame 0; lines 1, 12) below the first leg
    HX = 0.0
    away_hook = (L(2) + 0.05, t_off0 + 0.55)
    hook = [
        lab("ROYAL ENFIELD", HX, 640, 330, "paint", "white", track=0.03),
        lab(F.PER_MONTH_TXT, HX, 1640, 1250, "paint", "yellow", pulse=(t1_two - 0.02,)),
        lab("BIKES PER MONTH", HX, 2120, 400, "paint", "white", track=0.02),
        note(F.WHEN_2000_TXT + " \u00b7 " + F.SRC_BT, HX, 2400, size=190),
    ]
    sgn = add(Sign(["NEARLY SHUT DOWN"], HX, 2760, 2300, 360, 230, rgb=RED, ink=WHITE, posts=False, font="paint"))
    hook += [sgn,
             lab(F.HOOK_Q_TXT[0], HX, 3300, 330, "paint", "white", track=0.02),
             lab(F.HOOK_Q_TXT[1], HX, 3800, 480, "paint", "yellow", track=0.01, max_w=2900)]
    for it in hook:
        it.away = away_hook

    # ============================================================ line 2: the capacity (on and under the first leg)
    s_cap = light_s(F.LIGHTS_CAPACITY - 1) + D_LIGHT / 2
    s_use = light_s(F.LIGHTS_2000 - 1) + D_LIGHT / 2
    t_l2_out = L(3) + 0.05
    br_use = add(Bracket(0.0, s_use, 190, t2_third - 0.1, rgb=YEL, t_out=t_l2_out))
    br_idle = add(Bracket(s_use + 20, s_cap, 190, t2_third + 0.2, rgb=(150, 160, 180), t_out=t_l2_out, sound=None))
    ux, uy = br_use.mid
    ix, iy = br_idle.mid
    lab("IN USE", ux, uy + 330, 230, "paint", "yellow", t_in=t2_third - 0.05, anim="fade", t_out=t_l2_out, sound="none")
    lab("IDLE", ix, iy + 330, 230, "paint", "grey", t_in=t2_third + 0.25, anim="fade", t_out=t_l2_out, sound="none")
    lab(F.CAPACITY_TXT, -250, 1250, 420, "paint", "yellow", t_in=t2_third - 0.05, t_out=t_l2_out, max_w=2500)
    note(F.LIGHT_TXT, -150, 1560, t_in=t2_factory, size=200, t_out=t_l2_out)

    # ============================================================ line 3: breakdowns and losses (gap 1)
    g1t, g1b = gap_box(1)
    t_l3_out = L(4) + 0.05
    PX = -620.0
    ph = add(Photo(str(HERE.parents[1] / "assets" / "photos" / "royal_enfield_bullet350_bw.jpg"),
                   PX, g1t + 520, 1450, -1.5, L(3) + 0.05, t_out=t_l3_out))
    note(F.PHOTO_TXT, PX, g1t + 520 + ph.h / 2 + 230, t_in=L(3) + 0.2, size=165, t_out=t_l3_out, max_w=1700)
    lab("PRONE TO", 930, g1t + 330, 300, "paint", "white", t_in=t3_breaking - 0.15, anim="fade", t_out=t_l3_out)
    lab("BREAKDOWNS", 930, g1t + 720, 380, "paint", "amber", t_in=t3_breaking - 0.05, t_out=t_l3_out, max_w=1250)
    lab("HUGE LOSSES", 0, g1t + 1820, 560, "paint", "red", t_in=t3_lost - 0.05, sound="stamp", t_out=t_l3_out)
    note(F.SRC_BT, 0, g1b - 40, t_in=t3_lost + 0.15, size=180, t_out=t_l3_out)

    # ============================================================ line 4: the fork (gap 2)
    g2t, g2b = gap_box(2)
    t_l4_out = L(5) + 0.05
    lab(F.BOARD_TXT, 0, g2t + 330, 330, "paint", "white", t_in=t4_eicher - 0.1, anim="fade", t_out=L(5) - 0.15,
        sound="none")                                         # no click on a line's first word (it masked 'Eicher's')
    py_ = g2t + 860
    add(Sign([], 0, g2t + 560, 30, 30, 10, t_in=t4_board, posts=True, rgb=(70, 70, 74), ink=(70, 70, 74),
             sound=None, post_h=g2b - g2t - 760, t_out=t_l4_out))
    add(Sign(["SHUT DOWN"], -790, py_, 1500, 400, 240, t_in=t4_shut - 0.05, rgb=RED, ink=WHITE, arrow="left",
             posts=False, t_out=t_l4_out, font="paint", sound="stamp"))
    add(Sign(["SELL IT"], 790, py_, 1500, 400, 240, t_in=t4_sell - 0.05, rgb=RED, ink=WHITE, arrow="right",
             posts=False, t_out=t_l4_out, font="paint", sound="stamp"))
    note(F.SRC_BS, 0, g2b - 40, t_in=t4_sell + 0.2, size=180, t_out=t_l4_out)

    # ============================================================ line 5: took charge (gap 3)
    g3t, g3b = gap_box(3)
    t_l5_out = L(6) + 0.05
    lab(F.AGE_TXT, 0, g3t + 320, 320, "paint", "white", t_in=t5_lal - 0.1, anim="fade", t_out=t_l5_out, max_w=2800,
        sound="none")
    lab("BELIEVED IN THE PRODUCT", 0, g3t + 740, 300, "paint", "white", t_in=t5_believed - 0.1, anim="wipe",
        t_out=t_l5_out, max_w=2800)
    lab("TOOK CHARGE", 0, g3t + 1480, 700, "paint", "yellow", t_in=t5_charge - 0.08, sound="impact", t_out=t_l5_out,
        max_w=2800)
    note(F.SRC_BT + " \u00b7 " + F.SRC_BS, 0, g3b - 40, t_in=t5_charge + 0.15, size=170, t_out=t_l5_out, max_w=2800)

    # ============================================================ lines 6-7: the fixes (gap 4)
    g4t, g4b = gap_box(4)
    t_l7_out = L(8) - 0.1
    lab("THE FIXES", 0, g4t + 280, 280, "paint", "grey", t_in=L(6), anim="fade", t_out=t_l7_out, track=0.06,
        sound="none")
    rows = [("BUYERS' FEEDBACK", t6_buyers - 0.1), ("NEW ENGINE", t7_engine - 0.1),
            ("REVAMPED DEALERS", t7_showrooms - 0.1), ("OWNERS' RIDES", t7_rides - 0.1)]
    rp = 400.0
    ry0 = g4t + 700
    sx = -1250
    for j, (txt, tt) in enumerate(rows):
        yb = ry0 + j * rp
        add(Stone(sx, yb + 20, 250, 340, j + 1, tt, t_out=t_l7_out))
        lab(txt, sx + 260, yb, 300, "paint", "white", t_in=tt + 0.05, align="left", anim="wipe", t_out=t_l7_out,
            sound="none")
    note(F.SRC_BS, 0, g4b - 30, t_in=t7_rides + 0.2, size=170, t_out=t_l7_out)

    # ============================================================ line 8: demand > capacity (gap 5)
    g5t, g5b = gap_box(5)
    t_l8_out = L(9) + 0.1
    lab(F.DECADE_TXT, 0, g5t + 340, 330, "paint", "white", t_in=t8_decade - 0.15, anim="fade", t_out=t_l8_out)
    lab("DEMAND > CAPACITY", 0, g5t + 1060, 560, "paint", "yellow", t_in=t8_outgrew - 0.05, sound="impact",
        t_out=t_l8_out, max_w=2900)
    note(F.SRC_BS, 0, g5b - 30, t_in=t8_outgrew + 0.2, size=170, t_out=t_l8_out)

    # ============================================================ lines 9-10: the whole road (top area, sides)
    t_top_out = L(11) - 0.05
    ty = top_y - RW / 2 - 300                                  # the lowest baseline above the last leg
    lab(F.SRC_R25, 0, ty, 640, "noteb", "grey", t_in=t9_ten + 0.15, anim="fade", t_out=t_top_out, track=0.03)
    y_num = ty - 800
    lab(F.FY2025_TXT, 0, y_num, 2100, "paint", "yellow", t_in=t9_year, t_land=t9_ten - 0.03,
        ph=F.FY2025_PH, t_out=t_top_out)
    y_ms = y_num - 1470 - 420
    lab("MOTORCYCLES SOLD", 0, y_ms, 900, "paint", "white", t_in=t9_moto - 0.1, anim="fade", t_out=t_top_out)
    y_fy = y_ms - 630 - 380
    lab(F.FY2025_LBL, 0, y_fy, 760, "noteb", "grey", t_in=t9_march, anim="fade", t_out=t_top_out, track=0.03)
    # the first 24 lights again (line 10), the times-over and the next year
    br10 = add(Bracket(0.0, s_use, 190, t10_pace - 0.25, rgb=YEL, w=70, t_out=t_top_out))
    bx_, by_ = br10.mid
    lx_, ly_ = -4300.0, -2300.0
    lab(F.PACE_TXT, lx_, ly_, 1000, "paint", "yellow", t_in=t10_pace - 0.2, anim="fade", t_out=t_top_out)
    lab(F.PER_YEAR_TXT, lx_, ly_ + 900, 860, "noteb", "white", t_in=t10_pace - 0.1, anim="fade", t_out=t_top_out)
    add(Arrow([(lx_ + 200, ly_ + 1200), (lx_ + 900, ly_ + 2150), (bx_ - 250, by_ + 120)], t10_pace - 0.1, w=60,
              t_out=t_top_out))
    RX = 5600.0
    lab("OVER", RX, -9200, 1000, "paint", "white", t_in=t10_forty - 0.12, anim="fade", t_out=t_top_out, sound="none")
    lab(F.TIMES_TXT.split()[1], RX, -7300, 1900, "paint", "yellow", t_in=t10_forty - 0.05, sound="impact",
        t_out=t_top_out)
    lab(F.FY2026_LBL, RX, -5300, 800, "noteb", "grey", t_in=t10_later - 0.05, anim="fade", t_out=t_top_out)
    lab(F.FY2026_TXT, RX, -4250, 1000, "paint", "white", t_in=t10_twelve - 0.05, t_out=t_top_out, max_w=3600)

    # ============================================================ line 11: the lesson (the top of the pass)
    LY = top_y - RW / 2 - 300
    flg = add(Flags(-2700, LY - 3950, 2700, LY - 3800, 320, 24))
    flg.away = (-5.0, t_top_out)                              # up at the pass only for the lesson
    lab("THE LESSON", 0, LY - 2900, 300, "paint", "grey", t_in=t11_lesson - 0.1, anim="fade", track=0.06,
        sound="none")
    lab("LOSING PRODUCT,", 0, LY - 2380, 420, "paint", "white", t_in=t11_losing - 0.1, anim="fade")
    lab("LOYAL FANS?", 0, LY - 1820, 480, "paint", "white", t_in=t11_loyal - 0.1, anim="fade")
    lab("FIX IT", 0, LY - 720, 1000, "paint", "yellow", t_in=t11_fixing - 0.08, sound="impact")
    lab("BEFORE YOU KILL IT", 0, LY - 110, 400, "paint", "white", t_in=t11_killing - 0.1, anim="wipe")
    for it in film._labels[-5:]:
        it.t_out = t_off0 + 0.3

    # ============================================================ camera
    def text_rows(x0, x1):
        out = []
        for it in film.items:
            if isinstance(it, (Label, Sign, Stone)) and x0 - 200 < it.box(res)[0] < x1 + 200:
                b = it.box(res)
                out.append((b[1], b[3]))
        return out

    def band_safe(cy, z0, z1, rows):
        for dy in sorted(np.arange(-260, 261, 10), key=abs):
            ok = True
            for z in (z0, z1):
                for y0, y1 in rows:
                    f0, f1 = (y0 - cy - dy) * z / FH + 0.5, (y1 - cy - dy) * z / FH + 0.5
                    if (f0 < 0.0715 and f1 > 0.059) or (f0 < 0.657 and f1 > 0.643):
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                return dy
        return 0.0

    def beat(t0, t1, bx, anchor="center", light=None, rot0=0.0, rot1=None, k1=1.012, strength=0.16, radius=None,
             safe=True, zmax=1.6):
        z = frame(t0, *bx, rot=rot0, light=light, strength=strength, radius=radius, anchor=anchor, zmax=zmax)
        k = [kk for kk in film.cam_keys if kk[0] == t0][-1]
        if safe:
            dy = band_safe(k[2], z, z * k1, text_rows(bx[0], bx[2]))
            film.cam_keys.remove(k)
            k = (k[0], k[1], k[2] + dy, k[3], k[4])
            film.cam_keys.append(k)
        film.cam(t1, k[1], k[2], z * k1, rot0 if rot1 is None else rot1)
        lx, ly = light or ((bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2)
        film.focus(t1, lx, ly, radius or 0.66 * FH / z, strength)
        return z

    def key_at(t):
        return [kk for kk in film.cam_keys if abs(kk[0] - t) < 1e-6][-1]

    hook_box = (-1500, -420, 1500, 3950)
    z0 = beat(0.0, E(1) - 0.05, hook_box, rot0=-0.15, rot1=-0.08, k1=1.02, strength=0.12)
    cap_box = (-1600, -560, 1150, 1650)
    beat(L(2) + 0.3, E(2) + 0.05, cap_box, rot0=0.12, rot1=0.06, k1=1.025, strength=0.15)
    beat(L(3) + 0.3, E(3) + 0.05, (-1520, g1t - 60, 1620, g1b + 80), rot0=-0.1, rot1=-0.05, k1=1.02)
    beat(L(4) + 0.3, E(4) + 0.05, (-1650, g2t - 60, 1650, g2b + 80), rot0=0.1, rot1=0.05, k1=1.02)
    beat(L(5) + 0.3, E(5) + 0.05, (-1500, g3t - 60, 1500, g3b + 80), rot0=-0.1, rot1=-0.04, k1=1.02)
    beat(L(6) + 0.3, E(7) + 0.05, (-1500, g4t - 60, 1500, g4b + 80), rot0=0.1, rot1=0.04, k1=1.03)
    beat(L(8) + 0.3, E(8) + 0.1, (-1500, g5t - 60, 1500, g5b + 80), rot0=-0.1, rot1=-0.05, k1=1.02)
    # the pull-back: follows the lights up, lands on the whole mountain as the number lands
    whole = (lx_ - 2300, y_fy - 1100, RX + 2000, by_ + 520)
    zw_ = beat(t9_ten - 0.05, E(10) + 0.1, whole, rot0=0.0, rot1=0.15, k1=1.05, strength=0.05,
               radius=0.9 * FH / 0.22, safe=False)
    film._zwhole = zw_
    lesson_box = (-1600, LY - 3250, 1600, LY + 140)
    beat(L(11) + 0.35, E(11) + 0.1, lesson_box, rot0=0.1, rot1=0.05, k1=1.02)
    t_A = hold0 - 0.06
    frame(t_A, *hook_box, rot=-0.15, strength=0.12)
    # the dive back down: one smooth glide from the pass to the frame-0 key, zooming out on the way so the whole road
    # shows its lights going out from the top down
    ZD = 0.30

    def glide(ts, te, n=30):
        a_, b_ = key_at(ts), key_at(te)
        la, lb, ld = math.log(a_[3]), math.log(b_[3]), math.log(ZD)
        for i in range(1, n):
            u = i / n
            sm = u * u * (3 - 2 * u)
            lz = la + (lb - la) * sm + (ld - (la + lb) / 2) * math.sin(math.pi * u)
            z = math.exp(lz)
            cy = a_[2] + (b_[2] - a_[2]) * sm
            film.cam(ts + (te - ts) * u, a_[1] + (b_[1] - a_[1]) * sm, cy, z, a_[4] + (b_[4] - a_[4]) * sm)
            film.focus(ts + (te - ts) * u, a_[1] + (b_[1] - a_[1]) * sm, cy, 0.66 * FH / z, 0.08)
    glide(E(11) + 0.1, t_A)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t12_started < hold[0] + 0.2, ("no room for the loop", t12_started, hold[0])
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

    film.cue("impact", t1_two + 0.02, 0.12)
    film.cue("riser", t_on0 - 0.3, 0.08, dur=1.0)
    film.cue("shimmer", t_on0 + 0.1, 0.12)
    # camera whooshes: quieter, and kept off the first and last word of a line (as 143)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.4, 0.55 * x["gain"]), 2)
        for e in ends:
            if t_w < e < t_w + 0.45:
                t_w = e - 0.02
        for s_ in starts:
            if t_w + 0.15 <= s_ <= t_w + 0.55:
                cand = max(0.0, s_ - 0.5)
                if any(cand < e < cand + 0.45 for e in ends):
                    g_w = min(g_w, 0.15)
                else:
                    t_w, g_w = cand, min(g_w, 0.3)
            elif t_w - 0.4 <= s_ < t_w + 0.15:
                g_w = min(g_w, 0.18)
        film.cue("whoosh", t_w, g_w)
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.15, l2=E(2) - 0.05, l3=E(3), l4=E(4), l5=E(5), l6=E(6), l7=E(7), l8=E(8),
                      l9a=(t9_sold + t9_ten) / 2, l9=E(9), l10=E(10), l11=E(11), l12=t12_started, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(HOOK=hook_box, WHOLE=whole)
    return film
