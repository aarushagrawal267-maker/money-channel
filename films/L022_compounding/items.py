"""L022_compounding: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE LONG HILL, a snowfield seen from straight above. ONE snowball rolls down a switchback track, one
stretch (band) per chapter, read in the direction the ball rolls (chapter 1 right -> left, chapter 2 left -> right,
...), and it grows all the way down (the track widens with it). At every bend a trail sign: the chapter's payoff where
it ends, the next chapter's number and title where it starts. Navy ink for everything plain, ONE orange accent
(orange = growth: money made by money, interest on interest; also the key figure, pen marks and warnings). The film's
unit: ONE SNOW BLOCK = $1,000 (white = your deposits, orange = growth, dashed = melted away by fees or inflation).

Written for L022 (stage 1):
    Snow        the board: snow (tileable grain + sparkle) over the whole view, and big soft drifts (a low-res map
                over the world rect). base(c, res, rect, a) redraws plain snow (used by SnowBand and Veil).
    SnowBand    the caption mask for this board: plain snow over the bottom of the frame (kit CaptionBand would draw
                the studio texture, a grey patch on snow)
    Veil        lets an old cluster sink back into the snow (plain snow drawn over a world rect at `strength`)
    Run         the snowball's switchback run: the track (a rolled groove that widens with the ball) is laid as the
                ball passes; the ball rolls along `keys` = [(t, s)] (s = distance along the path); r(s) grows
                exponentially from r0 to r1. pos(s), s_at(t), r_at(s), length
    Ball        a static snowball (a station's picture): draw_ball(c, x, y, r, ang, a) is shared with Run
    Sign        a trail sign lying on the snow: navy panel, optional orange disc with a number, kicker, title,
                figure (orange); plants with a thump
    Blocks      a pile of snow blocks (ONE BLOCK = $1,000): `kinds` from the bottom ((96, "white"), (398, "orange")),
                `cols` per row, pops in block by block; steps change ranges (white / orange / melt / gone / dim);
                ghost=True: dashed outlines wait first. top_y(), size(), cell_xy(i)
    Columns     a row of thin columns (one per year): white base + orange top part, cascading in; highlight one
    Curve       a data line that draws on (points already in world px), optional end dot
    Ruler       an axis line with ticks and labels that draws on (ages, years)
    Strip       a white bar with a navy outline (deposits) and optional dividers, grows from one side
    Words       one line of type in several colours (runs of (text, rgb)), e.g. "WHY 2.4× THE MONEY?" with 2.4× orange
Copied from films/L021_apple_1997/items.py (recoloured): Rule, Arrow, Block, Hatch (orange hatching = growth; ICE
= melted), Shift, Bracket.
Written for L022 (stage 2, chapters 2-3):
    LitWords    one line of type whose parts light up on their words (ICE while waiting, then their colour with a pop);
                superscripts (scale / rise); run_x(res, i) for discs under a part (ch2 A's one-line formula)
    Disc        an orange number disc that pops in (the levers' numbers 1-4, as on the signs)
    Panel       a white card lying on the snow (navy outline, soft shadow, optional orange edge stripe), drops in
    StepStrip   a deposit strip that steps up once a period (a raise every year), grows left -> right
    Lock        a small padlock (a setting kept fixed)
    Slider      the rate control: a rolled groove with ticks + labels and a snowball knob that rolls along it (keys)
    Warn        an orange warning triangle with a white "!" (thin ice), drops in
    (Blocks also takes the kind "hot": deeper orange, growth singled out.)
Written for L022 (stage 3, chapters 4-5):
    Groove      a short straight rolled groove (rolls out from the left; dash= an empty dashed lane waiting)
    Lane        a Run whose ball size follows a table r_tab = [(s, r)] (ball AREA = the balance); the groove widens with it
    MeltBall    a snowball seen from above that loses a wedge (frac of its area) to the melt: ICE hatching, dashed rim
    Fort        a packed-snow wall that builds round a pile (a tax shelter), lit from the top left
    Puddle      a melt spot (translucent ICE ellipse, dashed rim) that spreads in
    (Blocks steps also take order="rev": the top block first, a pile melting down; Blocks(waves=[(a, b, t0, dur)]) pops
    ranges of blocks at their own times.)

Written for L022 (stage 4, chapter 6 + the finale):
    Grow        scales another item about an anchor, with pulses (copied from L021)
    ReSign      re-sets a trail sign bigger (grows its panel to a new rect, cross-fades its text to a short form): the finale
    FadeTrack   a short lane where a ball rolls and the groove behind it melts to dashed ice (time used is gone)
    (Sign also takes ks=(kicker, title, figure) size shares, drop=False (fades in: a re-set copy) and dim=(t, level, dur).)

All in world px, all with t_in / t_out and bounds(). Later stages: add new reusable items HERE (with a line in this
docstring), not in a chapter module.
"""
import math

import numpy as np
import skia
from engine import (SAMPLING, Item, clamp, draw_text, drop_anim, ease_in_out, ease_out_back, ease_out_cubic, paint,
                    partial_path, ramp, text_width, tile_image)

import kit

# ---------------------------------------------------------------- colours (snow look)
SNOW = (240, 244, 249)             # the snowfield
SNOW_HI = (251, 253, 255)          # sunlit snow, sparkle
SNOW_SH = (196, 211, 229)          # snow in shade (drifts, the ball's dark side)
SNOW_DEEP = (150, 172, 200)        # cast shadows (with alpha)
TRACK = (221, 230, 241)            # the rolled groove
TRACK_LIP = (172, 191, 214)        # its packed edges
INK = (20, 36, 60)                 # navy ink: type, figures, deposit outlines, plain bars
MUTE = (86, 106, 132)              # slate blue-grey: small labels, notes, sources
ORANGE = (226, 96, 20)             # THE accent: growth (interest on interest), the key figure, pen marks, warnings
ORANGE_FILL = (240, 134, 58)       # growth blocks / bars (lighter fill)
ORANGE_SIDE = (196, 88, 26)        # their shaded side
ICE = (138, 160, 188)              # dashed skeletons, empty slots, melted outlines
WHITE = (253, 254, 255)            # deposit blocks, cards
SIGN = (22, 40, 68)                # trail-sign panels
SIGN_KICK = (150, 178, 214)        # small type on a sign

_TEX = {}


def _periodic_noise(n, sigma, seed):
    """Smooth tileable noise (n x n), unit variance: white noise filtered in the frequency domain."""
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((n, n)))
    k = np.fft.fftfreq(n)
    kx, ky = np.meshgrid(k, k)
    f *= np.exp(-(kx ** 2 + ky ** 2) * (2 * math.pi * sigma) ** 2 / 2)
    out = np.real(np.fft.ifft2(f))
    return (out - out.mean()) / (out.std() + 1e-9)


def snow_tex():
    """1024 x 1024 tileable snow grain: soft mottling, fine grain, wind ripples, sparkle (one per process)."""
    if "snow" not in _TEX:
        n = 1024
        rng = np.random.default_rng(22)
        mott = _periodic_noise(n, 22, 3) * 1.5 + _periodic_noise(n, 6, 4) * 1.0
        yy, xx = np.mgrid[0:n, 0:n] / n
        rip = np.sin(2 * math.pi * (9 * yy + 2 * xx) + 1.7 * _periodic_noise(n, 40, 5)) * 2.0   # sastrugi, faint
        rip *= 0.6 + 0.4 * np.clip(_periodic_noise(n, 60, 6), -1, 1)                            # in patches
        grain = rng.standard_normal((n, n)) * 1.4
        v = mott + rip + grain
        base = np.array(SNOW, np.float32)
        img = base[None, None, :] + v[..., None] * np.array([0.9, 0.8, 0.6], np.float32)[None, None, :]
        sp = rng.random((n, n))
        img[sp > 0.9955] = (255, 255, 255)                                   # sparkle
        img[(sp > 0.9935) & (sp <= 0.9955)] = (200, 216, 236)               # blue glints
        arr = np.dstack([np.clip(img, 0, 255).astype(np.uint8), np.full((n, n), 255, np.uint8)])
        _TEX["snow"] = skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()
    return _TEX["snow"]


def drift_img(n=512, seed=11):
    """Tileable drift map (RGBA, n x n): a soft blue shade that comes and goes (the low hollows between drifts)."""
    key = ("drift", n, seed)
    if key not in _TEX:
        a = _periodic_noise(n, n / 14, seed) * 0.8 + _periodic_noise(n, n / 40, seed + 1) * 0.3
        al = np.clip(0.07 + a * 0.06, 0, 0.2)
        arr = np.zeros((n, n, 4), np.float32)
        arr[..., :3] = np.array(SNOW_SH, np.float32) * al[..., None]          # premultiplied
        arr[..., 3] = al * 255
        arr[..., :3] *= 255 / 255.0
        _TEX[key] = skia.Image.fromarray(np.ascontiguousarray(arr.astype(np.uint8)), colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()
    return _TEX[key]


# ====================================================================== the board

def _tile(c, img, rect, tile, p, overlap=0.5):
    """Cover rect with copies of img, each `tile` world px: sampled strictly inside a 1-px inset of the image, so
    linear / mipmap filtering never reads past an edge; overlap=0 for translucent tiles (an overlap draws a darker line)."""
    n = img.width()
    src = skia.Rect.MakeLTRB(1, 1, n - 1, n - 1)
    x0 = math.floor(rect.left() / tile) * tile; y0 = math.floor(rect.top() / tile) * tile
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, src, skia.Rect.MakeXYWH(x, y, tile + overlap, tile + overlap), SAMPLING, p,
                            skia.Canvas.kStrict_SrcRectConstraint)
            x += tile
        y += tile


class Snow(Item):
    """The snowfield. rect = (l, t, r, b) the world area that carries drifts (snow goes on forever beyond it)."""
    z = -95

    def __init__(self, rect, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.rect = skia.Rect.MakeLTRB(*rect)
        self.dw = int(self.rect.width() / 64); self.dh = int(self.rect.height() / 64)

    def base(self, c, res, rect, a=1.0):
        """Plain snow inside rect (world px)."""
        if a <= 0 or rect.width() <= 0 or rect.height() <= 0:
            return
        c.save(); c.clipRect(rect, skia.ClipOp.kIntersect, True)
        c.drawRect(rect, paint(SNOW, a))
        k = max(res.screen_scale, 1e-4)
        tile = 2048.0
        while tile * k < 240:                                # far away: bigger tiles (the grain is invisible anyway)
            tile *= 2
        p = skia.Paint(AntiAlias=False); p.setAlphaf(clamp(a))             # no AA: anti-aliased tile edges leave seams
        _tile(c, snow_tex(), rect, tile, p)
        dp = skia.Paint(AntiAlias=False); dp.setAlphaf(clamp(a))
        _tile(c, drift_img(), rect, 36000.0, dp, overlap=0.0)                # drifts (translucent: no overlap)
        c.restore()

    def draw(self, c, res, t):
        self.base(c, res, res.view)


class SnowBand(Item):
    """The caption mask: plain snow over everything below `top` (a fraction of the frame height), soft edge, so no
    old cluster shows behind the burned captions. SnowBand(film, snow, top=0.80, soft=0.03)"""
    z = 95

    def __init__(self, film, snow, top=0.80, soft=0.03, t_in=-1.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.snow, self.top, self.soft = snow, top, soft

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        y0, y1 = H * (self.top - self.soft), H * self.top
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        band = skia.Rect.MakeLTRB(0, y0, W, H)
        lp = skia.Paint(); lp.setAlphaf(a)
        c.saveLayer(band, lp)
        c.setMatrix(m)
        self.snow.base(c, res, res.view)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 255)])
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class Veil(Item):
    """Lets an old cluster sink back into the snow: plain snow drawn over a world rect at `strength` (0.75-0.92).
    t_out lifts it again.  Veil(snow, x0, y0, x1, y1, t_in, t_out=None, strength=0.85, dur=0.5)"""
    z = 90

    def __init__(self, snow, x0, y0, x1, y1, t_in, t_out=None, strength=0.85, dur=0.5, z=None):
        super().__init__(t_in, t_out, z, False)
        self.snow, self.strength, self.dur = snow, strength, dur
        self.rect = skia.Rect.MakeLTRB(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        a = ease_in_out(ramp(t, self.t_in, self.dur)) * self.fade(t) * self.strength
        v = res.view
        r = skia.Rect.MakeLTRB(max(self.rect.left(), v.left()), max(self.rect.top(), v.top()),
                               min(self.rect.right(), v.right()), min(self.rect.bottom(), v.bottom()))
        if a <= 0 or r.width() <= 0 or r.height() <= 0:
            return
        c.saveLayerAlpha(r, int(255 * clamp(a)))
        self.snow.base(c, res, r)
        c.restore()


# ====================================================================== the snowball and its run

_BALL_SPOTS = [(lam, u) for lam, u in zip(np.random.default_rng(31).uniform(0, 2 * math.pi, 16),
                                         np.random.default_rng(32).uniform(-0.85, 0.85, 16))]


def draw_ball(c, x, y, r, ang=0.0, a=1.0, dx=1.0, dy=0.0, shadow=True):
    """A snowball seen from above at (x, y), radius r. ang = roll angle (radians); (dx, dy) = the rolling direction
    (unit). Light from the top left: a white highlight, a blue shaded side, a soft cast shadow on the snow."""
    if a <= 0 or r <= 0:
        return
    if shadow:
        c.drawOval(skia.Rect.MakeXYWH(x - r * 0.78, y - r * 0.55, r * 2.05, r * 1.75), paint(SNOW_DEEP, 0.42 * a, blur=r * 0.22))
    g = skia.GradientShader.MakeRadial(skia.Point(x - r * 0.38, y - r * 0.42), r * 1.55,
                                       [skia.Color(255, 255, 255, int(255 * a)), skia.Color(*SNOW, int(255 * a)),
                                        skia.Color(*SNOW_SH, int(255 * a)), skia.Color(150, 172, 200, int(255 * a))],
                                       [0.0, 0.42, 0.78, 1.0])
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    c.drawCircle(x, y, r, p)
    nx, ny = -dy, dx                                      # lateral axis (the roll axis lies along it)
    for lam, u in _BALL_SPOTS:                            # clumps on the surface turn with the roll
        ph = lam + ang
        vis = math.cos(ph)
        if vis <= 0.05:
            continue
        along = math.sin(ph) * math.sqrt(1 - u * u)
        px, py = x + r * (dx * along + nx * u), y + r * (dy * along + ny * u)
        rr = r * 0.075 * (0.6 + 0.4 * vis)
        c.drawOval(skia.Rect.MakeXYWH(px - rr * 1.3, py - rr, rr * 2.6, rr * 2.0), paint((168, 186, 210), 0.55 * vis * a))
    c.drawCircle(x, y, r, paint((140, 162, 192), 0.35 * a, stroke=max(2.0, r * 0.03)))


class Ball(Item):
    """A snowball as a picture (a station's illustration). Ball(x, y, r, t_in, ang=0.0, grow=0.0 (s to pop in))"""
    z = 40

    def __init__(self, x, y, r, t_in, ang=0.4, dur=0.45, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.ang, self.dur = x, y, r, ang, dur

    def bounds(self, res):
        R = self.r * 1.6 + 200
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def cues(self):
        return [("pop", self.t_in, 0.5, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_back(ramp(t, self.t_in, self.dur), 1.2); a = ramp(t, self.t_in, 0.15) * self.fade(t)
        if a <= 0:
            return
        draw_ball(c, self.x, self.y, self.r * max(0.01, u), self.ang, a)


class Run(Item):
    """The snowball's run down THE LONG HILL. pts = the path (polyline, any spacing; resampled every `step` px);
    keys = [(t, s), ...] where the ball is at distance s along the path at time t (ease in-out between keys; before the
    first key it waits at keys[0], after the last at keys[-1]). The track (a rolled groove) is laid behind the ball;
    the ball's radius r(s) = r0 * (r1 / r0) ** (s / length): it grows by the same factor every metre (compounding).
    pos(s) -> (x, y, dx, dy); s_at(t); r_at(s); s_of_point(x, y) = nearest s."""
    z = -60

    def __init__(self, pts, keys, r0=70.0, r1=430.0, step=50.0, t_in=-5.0, sfx=False):
        super().__init__(t_in, None, None, sfx)
        p = np.asarray(pts, np.float64)
        seg = np.hypot(*np.diff(p, axis=0).T)
        cum = np.concatenate([[0], np.cumsum(seg)])
        self.length = float(cum[-1])
        ss = np.arange(0, self.length + step, step); ss[-1] = min(ss[-1], self.length)
        self.s = ss
        self.x = np.interp(ss, cum, p[:, 0]); self.y = np.interp(ss, cum, p[:, 1])
        d = np.gradient(np.stack([self.x, self.y]), axis=1)
        n = np.hypot(*d) + 1e-9
        self.dx, self.dy = d[0] / n, d[1] / n
        self.r0, self.r1 = r0, r1
        self.w = 2 * self.r_at(ss) * 0.92
        self.keys = sorted(keys)

    def r_at(self, s):
        return self.r0 * (self.r1 / self.r0) ** (np.clip(s, 0, self.length) / self.length)

    def s_at(self, t):
        k = self.keys
        if t <= k[0][0]:
            return k[0][1]
        for (t0, s0), (t1, s1) in zip(k, k[1:]):
            if t <= t1:
                return s0 + (s1 - s0) * ease_in_out((t - t0) / max(1e-6, t1 - t0))
        return k[-1][1]

    def pos(self, s):
        x = float(np.interp(s, self.s, self.x)); y = float(np.interp(s, self.s, self.y))
        dx = float(np.interp(s, self.s, self.dx)); dy = float(np.interp(s, self.s, self.dy))
        n = math.hypot(dx, dy) or 1.0
        return x, y, dx / n, dy / n

    def s_of_point(self, x, y):
        i = int(np.argmin((self.x - x) ** 2 + (self.y - y) ** 2))
        return float(self.s[i])

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x.min() - 800, self.y.min() - 800, self.x.max() + 800, self.y.max() + 800)

    def _runs(self, mask):
        idx = np.flatnonzero(mask)
        if not len(idx):
            return []
        cuts = np.flatnonzero(np.diff(idx) > 1)
        starts = np.concatenate([[idx[0]], idx[cuts + 1]]); ends = np.concatenate([idx[cuts], [idx[-1]]])
        return list(zip(starts, ends))

    def draw(self, c, res, t):
        sb = self.s_at(t)
        v = res.view
        m = 900
        vis = ((self.x > v.left() - m) & (self.x < v.right() + m) & (self.y > v.top() - m) & (self.y < v.bottom() + m)
               & (self.s <= sb))
        k = max(res.screen_scale, 1e-4)
        for i0, i1 in self._runs(vis):
            i1 = min(i1 + 1, len(self.s) - 1)
            if i1 <= i0:
                continue
            ii = np.arange(i0, i1 + 1)
            # cut the last sample back to the ball's s
            xs, ys, ws = self.x[ii].copy(), self.y[ii].copy(), self.w[ii].copy()
            if self.s[i1] > sb:
                x_, y_, _, _ = self.pos(sb); xs[-1], ys[-1] = x_, y_; ws[-1] = 2 * float(self.r_at(sb)) * 0.92
            nx, ny = -self.dy[ii], self.dx[ii]
            lx, ly = xs + nx * ws / 2, ys + ny * ws / 2
            rx, ry = xs - nx * ws / 2, ys - ny * ws / 2
            poly = skia.Path()
            poly.moveTo(lx[0], ly[0])
            for a_, b_ in zip(lx[1:], ly[1:]):
                poly.lineTo(a_, b_)
            for a_, b_ in zip(rx[::-1], ry[::-1]):
                poly.lineTo(a_, b_)
            poly.close()
            c.drawPath(poly, paint(TRACK, 0.95))
            c.save(); c.clipPath(poly, skia.ClipOp.kIntersect, True)        # the groove's inner shade (light from the top left)
            sh = skia.Path(); sh.moveTo(lx[0], ly[0])
            for a_, b_ in zip(lx[1:], ly[1:]):
                sh.lineTo(a_, b_)
            sw = float(np.mean(ws))
            c.drawPath(sh, paint(SNOW_SH, 0.55, stroke=sw * 0.35, blur=sw * 0.12))
            c.restore()
            lw = max(6.0, 1.6 / k)
            for ex, ey, al in ((lx, ly, 0.9), (rx, ry, 0.7)):
                e = skia.Path(); e.moveTo(ex[0], ey[0])
                for a_, b_ in zip(ex[1:], ey[1:]):
                    e.lineTo(a_, b_)
                c.drawPath(e, paint(TRACK_LIP, al, stroke=lw))
        # the ball
        x, y, dx, dy = self.pos(sb)
        r = float(self.r_at(sb))
        if v.left() - 2 * r < x < v.right() + 2 * r and v.top() - 2 * r < y < v.bottom() + 2 * r:
            draw_ball(c, x, y, r, sb / max(r, 1.0), 1.0, dx, dy)


# ====================================================================== signs

class Sign(Item):
    """A trail sign lying on the snow: a navy panel w x h centred at (x, y), a soft shadow; optional orange disc with
    `num` on the left; `kicker` (small, pale), `title` (white), `figure` (orange, under the title). Plants with a drop
    and a thump at t_in. Sign(x, y, w, h, t_in, num=None, kicker="", title="", figure=None, rot=0.0)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, num=None, kicker="", title="", figure=None, rot=0.0, t_out=None, z=None, sfx=True,
                 ks=None, drop=True, dim=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.num, self.kicker, self.title, self.figure, self.rot = x, y, w, h, num, kicker, title, figure, rot
        self.ks = ks                    # stage 4: (kicker, title, figure) sizes as shares of h (default 0.15, 0.30, 0.27)
        self.drop = drop                # stage 4: False = fades in (no drop, no thump): a re-set copy over an old sign
        self.dim = dim                  # stage 4: (t, level, dur): sink to `level` opacity from t

    def bounds(self, res):
        R = max(self.w, self.h) * 0.6 + 300
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def cues(self):
        return [("impact", self.t_in + 0.05, 0.35, {})] if (self.sfx and self.t_in > 0 and self.drop) else []

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in, 0.45) if self.drop else (1.0, ease_in_out(ramp(t, self.t_in, 0.45)), 0.0)
        a *= self.fade(t)
        if self.dim:
            a *= 1 - (1 - self.dim[1]) * ease_in_out(ramp(t, self.dim[0], self.dim[2]))
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        self.panel(c, W, H, a, lift)
        x0 = self.mark(c, res, W, H, a)
        self.rows(c, res, W, H, x0, a)
        c.restore()

    # (stage 4: the drawing split in three so ReSign can re-set a sign bigger and cross-fade its text)
    def panel(self, c, W, H, a, lift=0.0):
        off = 30 + 90 * lift
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), H * 0.08, H * 0.08)
        sh = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2 + off * 0.6, -H / 2 + off, W, H), H * 0.08, H * 0.08)
        c.drawRRect(sh, paint(SNOW_DEEP, 0.55 * a, blur=40 + 80 * lift))
        c.drawRRect(rr, paint(SIGN, a))
        c.drawRRect(rr, paint((60, 84, 120), 0.8 * a, stroke=H * 0.018))

    def mark(self, c, res, W, H, a):
        """the orange disc with the lever number (or the orange edge stripe); returns where the text starts"""
        pad = H * 0.14
        x0 = -W / 2 + pad
        if self.num is not None:
            dr = H * 0.30
            c.drawCircle(x0 + dr, 0, dr, paint(ORANGE, a))
            draw_text(c, res, str(self.num), x0 + dr, dr * 0.52, dr * 1.45, "cond", (255, 255, 255), a, 0.0, "center")
            x0 += 2 * dr + pad
        else:
            c.drawRect(skia.Rect.MakeLTRB(-W / 2, -H / 2 + H * 0.12, -W / 2 + H * 0.06, H / 2 - H * 0.12), paint(ORANGE, a))
        return x0

    def rows(self, c, res, W, H, x0, a):
        if a <= 0:
            return
        pad = H * 0.14
        avail = W / 2 - pad - x0
        kk, kt, kf = self.ks or (0.15, 0.30, 0.27 if self.title else 0.36)
        rows = [r for r in ((self.kicker, kk, SIGN_KICK, 0.12), (self.title, kt, (255, 255, 255), 0.05),
                            (self.figure, kf, ORANGE_FILL, 0.04)) if r[0]]
        sizes = [min(H * k, kit.fit(res, txt, avail, "cond", tr)) for txt, k, _, tr in rows]
        lead = [sz * 1.18 for sz in sizes]
        tot = sum(lead) - lead[-1] * 0.18 if rows else 0
        y = -tot / 2
        for (txt, _, rgb, tr), sz, ld in zip(rows, sizes, lead):
            y += ld
            draw_text(c, res, txt, x0, y - ld * 0.18, sz, "cond", rgb, a, tr, "left")


class ReSign(Item):
    """Re-sets a trail sign bigger (the finale): until t0 it draws `src` (a Sign) as it is; from t0 over dur the panel
    moves and grows to the rect centred (x, y), w x h, the text growing with it, and over the second half its rows
    cross-fade to this item's (kicker, title, figure, ks): a short form that reads from far away. pulses = [(t, amp,
    dur)] swell it about its centre. Replace src in film.items with the ReSign.
    ReSign(src, x, y, w, h, t0, dur=1.3, kicker=, title=, figure=, ks=, pulses=())"""

    def __init__(self, src, x, y, w, h, t0, dur=1.3, kicker="", title="", figure=None, ks=None, pulses=(), z=None):
        super().__init__(src.t_in, src.t_out, z if z is not None else src.z, src.sfx)
        self.src, self.x, self.y, self.w, self.h, self.t0, self.dur = src, x, y, w, h, t0, dur
        self.big = Sign(x, y, w, h, t0, num=src.num, kicker=kicker, title=title, figure=figure, ks=ks, drop=False, sfx=False)
        self.pulses = list(pulses)

    def visible(self, t):
        return self.src.visible(t)

    def bounds(self, res):
        R = max(self.w, self.h, self.src.w) * 0.6 + 600
        cx, cy = (self.x + self.src.x) / 2, (self.y + self.src.y) / 2
        R += max(abs(self.x - self.src.x), abs(self.y - self.src.y))
        return skia.Rect.MakeLTRB(cx - R, cy - R, cx + R, cy + R)

    def cues(self):
        return self.src.cues() if self.sfx else []

    def draw(self, c, res, t):
        if t < self.t0:
            self.src.draw(c, res, t)
            return
        a = self.src.fade(t)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.t0, self.dur))
        sx, sy, sw, sh_ = self.src.x, self.src.y, self.src.w, self.src.h
        x, y = sx + (self.x - sx) * u, sy + (self.y - sy) * u
        W, H = sw + (self.w - sw) * u, sh_ + (self.h - sh_) * u
        k = 1.0
        for tp, amp, d in self.pulses:
            if tp <= t < tp + d:
                k *= 1 + amp * math.sin(math.pi * (t - tp) / d)
        m = ease_in_out(ramp(t, self.t0 + self.dur * 0.45, self.dur * 0.55))
        c.save(); c.translate(x, y); c.scale(k, k)
        self.src.panel(c, W, H, a)
        x0 = self.src.mark(c, res, W, H, a)
        self.src.rows(c, res, W, H, x0, a * (1 - m))
        self.big.rows(c, res, W, H, x0, a * m)
        c.restore()


# ====================================================================== charts made of snow

def _block(c, x, y, cs, kind, a, k):
    """One snow block, top-left (x, y), size cs. kind: white | orange | melt | dim | lit."""
    d = cs * 0.13
    r = cs * 0.12
    if kind == "melt":
        p = paint(ICE, 0.85 * a, stroke=max(cs * 0.06, 1.2 / k))
        p.setPathEffect(skia.DashPathEffect.Make([cs * 0.22, cs * 0.14], 0))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, cs, cs), r, r), p)
        return
    face, side = ((WHITE, SNOW_SH) if kind in ("white", "dim") else (ORANGE, (168, 62, 12)) if kind == "hot"
                  else (ORANGE_FILL, ORANGE_SIDE))                     # "hot" = growth singled out (deeper orange)
    if kind == "dim":
        a *= 0.35
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + d * 0.6, y + d, cs, cs), r, r), paint(side, a))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, cs, cs), r, r), paint(face, a))
    if kind in ("white", "dim"):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, cs, cs), r, r), paint(INK, 0.62 * a, stroke=max(cs * 0.055, 1.2 / k)))   # stage 3: crisper (white piles read as blocks)


class Blocks(Item):
    """A pile of snow blocks (ONE BLOCK = $1,000 in this film). (x, y) = BOTTOM-left corner of the pile; `cols`
    blocks per row, rows stack upward; block i sits at row i // cols, column i % cols. kinds = [(count, kind), ...]
    from the first block (bottom-left) on: kind "white" (deposits) / "orange" (growth) / "melt" (a dashed outline: gone
    to fees or inflation). appear = seconds over which the blocks pop in, in order (0 = all at once);
    steps = [dict(t=, a=, b=, state=, dur=0.5, order="seq" | "rev" | "random")]: blocks a..b-1 change to state ("white",
    "orange", "hot" (deeper orange: growth singled out), "melt", "dim", "gone") over dur. ghost=True: dashed outlines of all blocks wait from t_in - 0.3 (a
    skeleton; ghost_from=t: from t instead). waves=[(a, b, t0, dur)]: blocks a..b-1 pop in from t0 over dur instead of
    the even `appear` (stage 3). top_y() = the pile's top; size() = (w, h); cell_xy(i) = the centre of block i."""
    z = 25

    def __init__(self, x, y, kinds, cols, cell, t_in, gap=None, appear=0.8, steps=(), ghost=False, seed=5, t_out=None,
                 z=None, sfx=True, ghost_from=None, waves=()):
        super().__init__((ghost_from if ghost_from is not None else t_in - 0.3) if ghost else t_in, t_out, z, sfx)
        self.waves = [(int(a_), int(b_), float(t_), float(d_)) for a_, b_, t_, d_ in waves]   # (a, b, t0, dur): blocks a..b-1 pop then
        self.x, self.y, self.cols, self.cell = x, y, cols, cell
        self.gap = cell * 0.16 if gap is None else gap
        self.kind = [k for n, k in kinds for _ in range(int(n))]
        self.n = len(self.kind)
        self.t0, self.appear, self.ghost = t_in, appear, ghost
        rng = np.random.default_rng(seed)
        self.steps = []
        for st in steps:
            a_, b_ = int(st["a"]), int(st["b"])
            m = b_ - a_
            order = (rng.permutation(m) if st.get("order") == "random" else np.arange(m)[::-1] if st.get("order") == "rev"
                     else np.arange(m))                                # "rev": the top block first (a pile melting down)
            self.steps.append((st["t"], a_, b_, st["state"], st.get("dur", 0.5), order))

    def pitch(self):
        return self.cell + self.gap

    def size(self):
        rows = (self.n + self.cols - 1) // self.cols
        return self.cols * self.pitch() - self.gap, rows * self.pitch() - self.gap

    def top_y(self, n=None):
        n = self.n if n is None else n
        rows = (n + self.cols - 1) // self.cols
        return self.y - rows * self.pitch() + self.gap

    def cell_xy(self, i):
        p = self.pitch()
        return self.x + (i % self.cols) * p + self.cell / 2, self.y - (i // self.cols) * p - self.cell / 2 - self.gap * 0

    def bounds(self, res):
        w, h = self.size()
        return skia.Rect.MakeLTRB(self.x - 200, self.y - h - 400, self.x + w + 200, self.y + 300)

    def cues(self):
        out = [("ticks", self.t0, 0.45, {})] if (self.sfx and self.appear >= 0.3) else ([("pop", self.t0, 0.5, {})] if self.sfx else [])
        out += [("ticks", t_, 0.4, {}) for _, _, t_, _ in self.waves if self.sfx]
        for t, a_, b_, state, dur, _ in self.steps:
            if self.sfx:
                out.append(("pencil" if state == "melt" else "pop", t, 0.4, {}))
        return out

    def _state(self, i, t):
        kind, u = self.kind[i], 1.0
        for ts, a_, b_, state, dur, order in self.steps:
            if a_ <= i < b_:
                j = int(np.where(order == i - a_)[0][0]) if len(order) else 0
                ti = ts + dur * j / max(1, b_ - a_)
                if t >= ti:
                    kind = state
        return kind

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        k = max(res.screen_scale, 1e-4)
        p = self.pitch()
        cs = self.cell
        for i in range(self.n):
            ti = self.t0 + self.appear * i / max(1, self.n)
            for a_, b_, t_, d_ in self.waves:
                if a_ <= i < b_:
                    ti = t_ + d_ * (i - a_) / max(1, b_ - a_)
            x0 = self.x + (i % self.cols) * p
            y0 = self.y - (i // self.cols + 1) * p + self.gap
            if t < ti:
                if self.ghost and t >= self.t_in:
                    gp = paint(ICE, 0.7 * a * ramp(t, self.t_in, 0.3), stroke=max(cs * 0.05, 1.0 / k))
                    gp.setPathEffect(skia.DashPathEffect.Make([cs * 0.2, cs * 0.14], 0))
                    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y0, cs, cs), cs * 0.12, cs * 0.12), gp)
                continue
            kind = self._state(i, t)
            if kind == "gone":
                continue
            u = ease_out_back(ramp(t, ti, 0.25), 1.6)
            s = cs * u
            _block(c, x0 + (cs - s) / 2, y0 + (cs - s), s, kind, a * ramp(t, ti, 0.08), k)


class Columns(Item):
    """A row of thin columns (one per year): each = white base part + orange top part, on one scale.
    Columns(x0, base_y, cols=[(base_h, top_h), ...], w=60, pitch=90, t_in, cascade=1.2, highlight=None (index),
    t_hi=None). Column i rises at t_in + cascade * i / n. top(i) = (x, y) of column i's top."""
    z = 24

    def __init__(self, x0, base_y, cols, t_in, w=60, pitch=90, cascade=1.2, highlight=None, t_hi=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.base, self.cols, self.w, self.p, self.cascade = x0, base_y, list(cols), w, pitch, cascade
        self.hi, self.t_hi = highlight, t_hi

    def top(self, i):
        b, tp = self.cols[i]
        return self.x0 + i * self.p + self.w / 2, self.base - b - tp

    def bounds(self, res):
        hmax = max(b + tp for b, tp in self.cols)
        return skia.Rect.MakeLTRB(self.x0 - 200, self.base - hmax - 300, self.x0 + len(self.cols) * self.p + 200, self.base + 200)

    def cues(self):
        return [("ticks", self.t_in, 0.4, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        n = len(self.cols)
        k = max(res.screen_scale, 1e-4)
        for i, (b, tp) in enumerate(self.cols):
            ti = self.t_in + self.cascade * i / max(1, n)
            u = ease_out_cubic(ramp(t, ti, 0.35))
            if u <= 0:
                continue
            x = self.x0 + i * self.p
            hb, ht = b * u, tp * u
            rect_b = skia.Rect.MakeLTRB(x, self.base - hb, x + self.w, self.base)
            c.drawRect(rect_b, paint(WHITE, a))
            c.drawRect(rect_b, paint(INK, 0.5 * a, stroke=max(4.0, 0.8 / k)))
            hl = self.hi == i and self.t_hi is not None and t >= self.t_hi
            c.drawRect(skia.Rect.MakeLTRB(x, self.base - hb - ht, x + self.w, self.base - hb), paint(ORANGE if hl else ORANGE_FILL, a))
            if hl:
                c.drawRect(skia.Rect.MakeLTRB(x - 14, self.base - hb - ht - 14, x + self.w + 14, self.base - hb + 14),
                           paint(ORANGE, a * ramp(t, self.t_hi, 0.3), stroke=10))


class Curve(Item):
    """A data line that draws on: pts in world px. Curve(pts, t_in, dur=1.2, width=18, rgb=ORANGE, dot=True)"""
    z = 45

    def __init__(self, pts, t_in, dur=1.2, width=18, rgb=ORANGE, dot=True, dash=None, alpha=1.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.dur, self.wd, self.rgb, self.dot, self.dash, self.alpha = list(pts), dur, width, rgb, dot, dash, alpha
        self.path = skia.Path(); self.path.moveTo(*self.pts[0])
        for q in self.pts[1:]:
            self.path.lineTo(*q)

    def bounds(self, res):
        xs = [q[0] for q in self.pts]; ys = [q[1] for q in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 200, min(ys) - 200, max(xs) + 200, max(ys) + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.4, {"dur": round(max(0.3, self.dur), 2)})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = self.fade(t) * self.alpha
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        seg = partial_path(self.path, u)
        c.drawPath(seg, p)
        if self.dot and u >= 0.999:
            x, y = self.pts[-1]
            c.drawCircle(x, y, self.wd * 1.6, paint(self.rgb, a))


class Ruler(Item):
    """An axis: a line from (x0, y) to (x1, y) that draws on, ticks at `ticks` = [(x, label), ...] (labels under it,
    size `size`), minor ticks at `minor` = [x, ...]. vertical=True: a y axis at x0 from y (bottom) to x1 (top), labels
    left of it."""
    z = 40

    def __init__(self, x0, x1, y, t_in, ticks=(), minor=(), size=100, dur=0.6, width=10, rgb=None, label_rgb=None,
                 t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.ticks, self.minor, self.size, self.dur, self.wd = x0, x1, y, list(ticks), list(minor), size, dur, width
        self.rgb = rgb or INK
        self.lrgb = label_rgb or MUTE

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.x0, self.x1) - 300, self.y - 300, max(self.x0, self.x1) + 300, self.y + self.size * 2 + 200)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        xe = self.x0 + (self.x1 - self.x0) * u
        c.drawLine(self.x0, self.y, xe, self.y, paint(self.rgb, a, stroke=self.wd))
        for x in self.minor:
            if (x - self.x0) * (self.x1 - self.x0) <= (xe - self.x0) * (self.x1 - self.x0):
                c.drawLine(x, self.y, x, self.y + self.size * 0.22, paint(self.rgb, 0.6 * a, stroke=self.wd * 0.6))
        for x, lab in self.ticks:
            if (x - self.x0) * (self.x1 - self.x0) <= (xe - self.x0) * (self.x1 - self.x0) + 1:
                c.drawLine(x, self.y, x, self.y + self.size * 0.4, paint(self.rgb, a, stroke=self.wd))
                if lab:
                    draw_text(c, res, lab, x, self.y + self.size * 1.35, self.size, "cond", self.lrgb, a, 0.05, "center")


class Strip(Item):
    """A white bar with a navy outline (deposits), grows from one side; dividers=n draws n - 1 thin inner lines
    (one per year). Strip(x0, y0, x1, y1, t_in, dur=0.6, grow="right", dividers=0, fill=WHITE, outline=INK, dash=None)"""
    z = 22

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.6, grow="right", dividers=0, fill=WHITE, outline=INK, dash=None, width=8,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.r = (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        self.dur, self.grow, self.div, self.fill, self.outline, self.dash, self.wd = dur, grow, dividers, fill, outline, dash, width

    def bounds(self, res):
        l, t, r, b = self.r
        return skia.Rect.MakeLTRB(l - 250, t - 250, r + 250, b + 250)

    def cues(self):
        return [("slide", self.t_in, 0.35, {})] if (self.sfx and self.dash is None) else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        l, tp, r, b = self.r
        if self.dash:
            p = paint(ICE, a * u, stroke=self.wd); p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
            c.drawRect(skia.Rect.MakeLTRB(l, tp, r, b), p)
            return
        if self.grow == "right":
            rect = skia.Rect.MakeLTRB(l, tp, l + (r - l) * u, b)
        elif self.grow == "left":
            rect = skia.Rect.MakeLTRB(r - (r - l) * u, tp, r, b)
        else:
            rect = skia.Rect.MakeLTRB(l, b - (b - tp) * u, r, b)
        c.drawRect(rect.makeOffset(10, 16), paint(SNOW_DEEP, 0.35 * a, blur=14))
        c.drawRect(rect, paint(self.fill, a))
        if self.div > 1:
            c.save(); c.clipRect(rect)
            for j in range(1, self.div):
                x = l + (r - l) * j / self.div
                c.drawLine(x, tp, x, b, paint(INK, 0.22 * a, stroke=max(3.0, self.wd * 0.4)))
            c.restore()
        c.drawRect(rect, paint(self.outline, a, stroke=self.wd))


# ====================================================================== copied from L021 (recoloured)

class Rule(Item):
    """A straight line that draws on from a to b. dash=(on, off) makes it dashed.
    Rule((x0, y0), (x1, y1), t_in, dur=0.5, width=12, rgb=INK, dash=None)"""
    z = 60

    def __init__(self, a, b, t_in, dur=0.5, width=12, rgb=None, dash=None, t_out=None, z=None, sfx=False, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.a, self.b, self.dur, self.wd, self.dash = a, b, dur, width, dash
        self.rgb = rgb if rgb is not None else self.st.ink

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.a, self.b
        return skia.Rect.MakeLTRB(min(x0, x1) - 200, min(y0, y1) - 200, max(x0, x1) + 200, max(y0, y1) + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        (x0, y0), (x1, y1) = self.a, self.b
        p = paint(self.rgb, a, stroke=self.wd)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawLine(x0, y0, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, p)


class Arrow(Rule):
    """A Rule with an arrowhead at b.  Arrow((x0, y0), (x1, y1), t_in, dur=0.5, width=14, head=70)"""

    def __init__(self, a, b, t_in, dur=0.5, width=14, head=70, **k):
        super().__init__(a, b, t_in, dur, width, **k)
        self.head = head

    def draw(self, c, res, t):
        super().draw(c, res, t)
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0.05 or a <= 0:
            return
        (x0, y0), (x1, y1) = self.a, self.b
        ex, ey = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        th = math.atan2(y1 - y0, x1 - x0); h = self.head * clamp(u * 3)
        p = skia.Path()
        p.moveTo(ex + math.cos(th) * h * 0.5, ey + math.sin(th) * h * 0.5)
        p.lineTo(ex + math.cos(th + 2.5) * h, ey + math.sin(th + 2.5) * h)
        p.lineTo(ex + math.cos(th - 2.5) * h, ey + math.sin(th - 2.5) * h)
        p.close()
        c.drawPath(p, paint(self.rgb, a))


class Block(Item):
    """A plain rectangle that grows on from one side: a bar on one honest scale, an underline, an area.
    Block(x0, y0, x1, y1, t_in, dur=0.6, rgb=INK, grow="right" | "left" | "up" | "down", radius=10)
    dash=(on, off): only a dashed outline that fades in (a 'ghost' / an empty slot); width = its stroke."""
    z = 20

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.6, rgb=None, grow="right", radius=10, dash=None, width=12,
                 alpha=1.0, t_out=None, z=None, sfx=False, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.r = (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        self.dur, self.grow, self.radius, self.dash, self.wd, self.alpha = dur, grow, radius, dash, width, alpha
        self.rgb = rgb if rgb is not None else self.st.ink

    def bounds(self, res):
        l, t, r, b = self.r
        return skia.Rect.MakeLTRB(l - 250, t - 250, r + 250, b + 250)

    def cues(self):
        return [("pop", self.t_in, 0.5, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t) * self.alpha
        if u <= 0 or a <= 0:
            return
        l, tp, r, b = self.r
        if self.dash:
            p = paint(self.rgb, a * u, stroke=self.wd)
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(l, tp, r, b), self.radius, self.radius), p)
            return
        if self.grow == "right":
            rect = skia.Rect.MakeLTRB(l, tp, l + (r - l) * u, b)
        elif self.grow == "left":
            rect = skia.Rect.MakeLTRB(r - (r - l) * u, tp, r, b)
        elif self.grow == "down":
            rect = skia.Rect.MakeLTRB(l, tp, r, tp + (b - tp) * u)
        else:
            rect = skia.Rect.MakeLTRB(l, b - (b - tp) * u, r, b)
        rad = min(self.radius, rect.width() / 2, rect.height() / 2)
        c.drawRRect(skia.RRect.MakeRectXY(rect, rad, rad), paint(self.rgb, a))


def _hatch(c, rect, rgb, a, spacing=40, width=7, frame=True, ang=45):
    if a <= 0 or rect.width() <= 0 or rect.height() <= 0:
        return
    c.save(); c.clipRect(rect)
    p = paint(rgb, 0.8 * a, stroke=width)
    h = rect.height()
    x = rect.left() - h
    while x < rect.right():
        c.drawLine(x, rect.bottom(), x + h, rect.top(), p)
        x += spacing
    c.restore()
    if frame:
        c.drawRect(rect, paint(rgb, 0.9 * a, stroke=width * 1.2))


class Hatch(Item):
    """A rectangle filled with diagonal hatching that grows on (orange by default: a gap that is growth; ICE: melted).
    Hatch(x0, y0, x1, y1, t_in, dur=0.5, rgb=ORANGE, grow="right" | "left" | "up" | "down", spacing=40, width=7)"""
    z = 22

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.5, rgb=ORANGE, grow="right", spacing=40, width=7, frame=True, alpha=1.0, t_out=None,
                 z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.r = (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        self.dur, self.grow, self.spacing, self.wd, self.frame, self.alpha, self.rgb = dur, grow, spacing, width, frame, alpha, rgb

    def bounds(self, res):
        l, t, r, b = self.r
        return skia.Rect.MakeLTRB(l - 200, t - 200, r + 200, b + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t) * self.alpha
        if u <= 0 or a <= 0:
            return
        l, tp, r, b = self.r
        if self.grow == "right":
            rect = skia.Rect.MakeLTRB(l, tp, l + (r - l) * u, b)
        elif self.grow == "left":
            rect = skia.Rect.MakeLTRB(r - (r - l) * u, tp, r, b)
        elif self.grow == "down":
            rect = skia.Rect.MakeLTRB(l, tp, r, tp + (b - tp) * u)
        else:
            rect = skia.Rect.MakeLTRB(l, b - (b - tp) * u, r, b)
        _hatch(c, rect, self.rgb, a, self.spacing, self.wd, self.frame)


class Shift(Item):
    """Slides another item: drawn moved by `a` = (dx, dy) until t0, then travels to `b` over `dur` and stays there.
    add(Shift(card, a=(-1400, 0), b=(0, 0), t0=.., dur=0.8))   (add the Shift, not the child)."""

    def __init__(self, child, a=(0, 0), b=(0, 0), t0=0.0, dur=0.8, ease=ease_out_cubic):
        super().__init__(child.t_in, child.t_out, child.z, child.sfx)
        self.child, self.a, self.b, self.t0, self.dur, self.ease = child, a, b, t0, dur, ease

    def offset(self, t):
        u = self.ease(ramp(t, self.t0, self.dur))
        return self.a[0] + (self.b[0] - self.a[0]) * u, self.a[1] + (self.b[1] - self.a[1]) * u

    def visible(self, t):
        return self.child.visible(t)

    def bounds(self, res):
        bb = self.child.bounds(res)
        if bb is None:
            return None
        xs = (self.a[0], self.b[0]); ys = (self.a[1], self.b[1])
        return skia.Rect.MakeLTRB(bb.left() + min(xs), bb.top() + min(ys), bb.right() + max(xs), bb.bottom() + max(ys))

    def cues(self):
        return self.child.cues() if self.sfx else []

    def shakes(self):
        return self.child.shakes()

    def draw(self, c, res, t):
        dx, dy = self.offset(t)
        c.save(); c.translate(dx, dy); self.child.draw(c, res, t); c.restore()


class Bracket(Item):
    """A bracket drawn on left -> right: a line from x0 to x1 at y with end ticks `tick` long (positive = ticks point
    down, negative = up). Bracket(x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=ORANGE)"""
    z = 55

    def __init__(self, x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=ORANGE, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.tick, self.dur, self.wd, self.rgb = x0, x1, y, tick, dur, width, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.x0, self.x1) - 200, self.y - abs(self.tick) - 200, max(self.x0, self.x1) + 200,
                                  self.y + abs(self.tick) + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap)
        xe = self.x0 + (self.x1 - self.x0) * u
        c.drawLine(self.x0, self.y + self.tick, self.x0, self.y, p)
        c.drawLine(self.x0, self.y, xe, self.y, p)
        if u > 0.98:
            c.drawLine(self.x1, self.y, self.x1, self.y + self.tick, p)


class Words(Item):
    """One line of type in several colours: runs = [(text, rgb), ...] drawn side by side (cond caps), rises in like
    kit Txt. (x, y) = baseline anchor (align left / center / right of the whole line). width(res)."""
    z = 70

    def __init__(self, runs, x, y, size, t_in=0.0, align="left", track=0.04, font="cond", t_out=None, z=None, max_w=None):
        super().__init__(t_in, t_out, z, False)
        self.runs, self.x, self.y, self.size, self.align, self.track, self.font, self.max_w = list(runs), x, y, size, align, track, font, max_w

    def _size(self, res):
        if not self.max_w:
            return self.size
        return min(self.size, kit.fit(res, "".join(t for t, _ in self.runs), self.max_w, self.font, self.track))

    def width(self, res):
        sz = self._size(res)
        return sum(text_width(res, t, sz, self.font, self.track) for t, _ in self.runs)

    def bounds(self, res):
        w = self.width(res)
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        return skia.Rect.MakeLTRB(x0 - 150, self.y - self.size * 1.3, x0 + w + 150, self.y + self.size * 0.6)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.22) * self.fade(t)
        if a <= 0:
            return
        sz = self._size(res)
        w = self.width(res)
        x = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        y = self.y + (1 - ease_out_cubic(ramp(t, self.t_in, 0.35))) * sz * 0.22
        for txt, rgb in self.runs:
            draw_text(c, res, txt, x, y, sz, self.font, rgb, a, self.track, "left")
            x += text_width(res, txt, sz, self.font, self.track)


# ====================================================================== stage 2 (chapters 2-3)

class LitWords(Item):
    """One line of type whose parts light up on their words. runs = [dict(text=, rgb=INK, t=None, scale=1.0,
    rise=0.0)]: before t a run waits in ICE; at t it takes rgb with a small pop (t=None: lit from t_in). scale /
    rise make a superscript (scale 0.55, rise 0.62 = share of the line size). (x, y) = baseline anchor of the whole
    line (align left / center / right); max_w shrinks it. run_x(res, i) = centre x of run i (marks under a part)."""
    z = 70

    def __init__(self, runs, x, y, size, t_in=0.0, align="center", track=0.04, max_w=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.runs = [dict(dict(rgb=INK, t=None, scale=1.0, rise=0.0), **r) for r in runs]
        self.x, self.y, self.size, self.align, self.track, self.max_w = x, y, size, align, track, max_w

    def _sz(self, res):
        if not self.max_w:
            return self.size
        w = sum(text_width(res, r["text"], self.size * r["scale"], "cond", self.track) for r in self.runs)
        return self.size * min(1.0, self.max_w / max(w, 1.0))

    def _layout(self, res):
        S = self._sz(res)
        ws = [text_width(res, r["text"], S * r["scale"], "cond", self.track) for r in self.runs]
        tot = sum(ws)
        x = self.x - tot / 2 if self.align == "center" else self.x - tot if self.align == "right" else self.x
        out = []
        for r, w in zip(self.runs, ws):
            out.append((x, w, S * r["scale"], self.y - r["rise"] * S))
            x += w
        return out

    def run_x(self, res, i):
        x0, w, _, _ = self._layout(res)[i]
        return x0 + w / 2

    def width(self, res):
        return sum(w for _, w, _, _ in self._layout(res))

    def bounds(self, res):
        lay = self._layout(res)
        return skia.Rect.MakeLTRB(lay[0][0] - 200, self.y - self.size * 1.6, lay[-1][0] + lay[-1][1] + 200, self.y + self.size * 0.6)

    def cues(self):
        return [("pop", r["t"], 0.3, {}) for r in self.runs if self.sfx and r["t"] is not None and r["t"] > 0]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.25) * self.fade(t)
        if a <= 0:
            return
        for r, (x0, w, sz, y) in zip(self.runs, self._layout(res)):
            tl = r["t"] if r["t"] is not None else self.t_in
            if t < tl:
                draw_text(c, res, r["text"], x0, y, sz, "cond", ICE, 0.85 * a, self.track, "left")
                continue
            s = 1 + 0.16 * (1 - ease_out_cubic(ramp(t, tl, 0.4))) if tl > self.t_in + 0.05 else 1.0
            cx, cy = x0 + w / 2, y - sz * 0.35
            c.save(); c.translate(cx, cy); c.scale(s, s); c.translate(-cx, -cy)
            draw_text(c, res, r["text"], x0, y, sz, "cond", r["rgb"], a, self.track, "left")
            c.restore()


class Disc(Item):
    """An orange disc with a number (the levers' numbers, as on the signs) that pops in. Disc(x, y, r, text, t_in)."""
    z = 72

    def __init__(self, x, y, r, text, t_in, rgb=ORANGE, text_rgb=(255, 255, 255), t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.text, self.rgb, self.trgb = x, y, r, str(text), rgb, text_rgb

    def bounds(self, res):
        R = self.r * 1.5 + 100
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def cues(self):
        return [("pop", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_back(ramp(t, self.t_in, 0.35), 1.6); a = ramp(t, self.t_in, 0.1) * self.fade(t)
        if a <= 0:
            return
        r = self.r * max(u, 0.01)
        c.drawCircle(self.x, self.y, r, paint(self.rgb, a))
        c.save(); c.translate(self.x, self.y); c.scale(max(u, 0.01), max(u, 0.01))
        draw_text(c, res, self.text, 0, self.r * 0.52, self.r * 1.45, "cond", self.trgb, a, 0.0, "center")
        c.restore()


class Panel(Item):
    """A white card lying on the snow: rounded, navy outline, a soft blue shadow; drops in like a sign.
    Panel(x, y, w, h, t_in, edge=None (an orange stripe on the left: rgb), outline=INK, fill=WHITE) (x, y) = centre."""
    z = 15

    def __init__(self, x, y, w, h, t_in, edge=None, outline=INK, fill=WHITE, width=8, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.edge, self.outline, self.fill, self.wd = x, y, w, h, edge, outline, fill, width

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.y - self.h / 2 - 300, self.x + self.w / 2 + 300, self.y + self.h / 2 + 300)

    def cues(self):
        return [("pop", self.t_in, 0.4, {})] if (self.sfx and self.t_in > 0) else []

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in, 0.4)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.scale(s, s)
        rad = min(W, H) * 0.06
        off = 18 + 60 * lift
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2 + off * 0.6, -H / 2 + off, W, H), rad, rad),
                    paint(SNOW_DEEP, 0.4 * a, blur=26 + 50 * lift))
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), rad, rad)
        c.drawRRect(rr, paint(self.fill, a))
        if self.edge:
            c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
            c.drawRect(skia.Rect.MakeLTRB(-W / 2, -H / 2, -W / 2 + max(24, W * 0.018), H / 2), paint(self.edge, a))
            c.restore()
        c.drawRRect(rr, paint(self.outline, a, stroke=self.wd))
        c.restore()


class StepStrip(Item):
    """A deposit strip that steps up once a period (a raise every year): x0..x1 split into len(heights) equal steps,
    bottom at `base`, step i is heights[i] tall; white with a navy outline and thin dividers; grows left -> right.
    StepStrip(x0, x1, base, heights, t_in, dur=1.2)"""
    z = 22

    def __init__(self, x0, x1, base, heights, t_in, dur=1.2, width=8, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.base, self.hs, self.dur, self.wd = x0, x1, base, list(heights), dur, width

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 250, self.base - max(self.hs) - 250, self.x1 + 250, self.base + 250)

    def cues(self):
        return [("slide", self.t_in, 0.35, {})] if self.sfx else []

    def _path(self):
        n = len(self.hs); w = (self.x1 - self.x0) / n
        p = skia.Path(); p.moveTo(self.x0, self.base)
        for i, h in enumerate(self.hs):
            p.lineTo(self.x0 + i * w, self.base - h); p.lineTo(self.x0 + (i + 1) * w, self.base - h)
        p.lineTo(self.x1, self.base); p.close()
        return p

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        xe = self.x0 + (self.x1 - self.x0) * u
        c.save(); c.clipRect(skia.Rect.MakeLTRB(self.x0 - 40, self.base - max(self.hs) - 40, xe, self.base + 60))
        path = self._path()
        sh = skia.Path(path); sh.offset(10, 16)
        c.drawPath(sh, paint(SNOW_DEEP, 0.35 * a, blur=14))
        c.drawPath(path, paint(WHITE, a))
        n = len(self.hs); w = (self.x1 - self.x0) / n
        for i in range(1, n):
            x = self.x0 + i * w
            c.drawLine(x, self.base, x, self.base - min(self.hs[i - 1], self.hs[i]), paint(INK, 0.22 * a, stroke=max(3.0, self.wd * 0.4)))
        c.drawPath(path, paint(INK, a, stroke=self.wd))
        c.restore()


class Lock(Item):
    """A small padlock (a setting kept fixed). Lock(x, y, s, t_in, rgb=INK): (x, y) = centre of its body, s = body width."""
    z = 72

    def __init__(self, x, y, s, t_in, rgb=INK, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.rgb = x, y, s, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.s - 100, self.y - self.s * 1.6, self.x + self.s + 100, self.y + self.s + 100)

    def draw(self, c, res, t):
        u = ease_out_back(ramp(t, self.t_in, 0.35), 1.6); a = ramp(t, self.t_in, 0.1) * self.fade(t)
        if a <= 0:
            return
        s = self.s
        c.save(); c.translate(self.x, self.y); c.scale(max(u, 0.01), max(u, 0.01))
        bw, bh = s, s * 0.78
        sk = skia.Path(); sk.addArc(skia.Rect.MakeLTRB(-s * 0.3, -bh / 2 - s * 0.52, s * 0.3, -bh / 2 + s * 0.08), 180, 180)
        sk.moveTo(-s * 0.3, -bh / 2 - s * 0.22); sk.lineTo(-s * 0.3, -bh / 2 + 4)
        sk.moveTo(s * 0.3, -bh / 2 - s * 0.22); sk.lineTo(s * 0.3, -bh / 2 + 4)
        c.drawPath(sk, paint(self.rgb, a, stroke=s * 0.13))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-bw / 2, -bh / 2, bw, bh), s * 0.1, s * 0.1), paint(self.rgb, a))
        c.drawCircle(0, -bh * 0.08, s * 0.1, paint(WHITE, a))
        c.drawRect(skia.Rect.MakeLTRB(-s * 0.04, -bh * 0.08, s * 0.04, bh * 0.22), paint(WHITE, a))
        c.restore()


class Slider(Item):
    """The rate control: a rolled groove from x0 to x1 at y (as the hill's track, small), ticks [(x, label)] under it
    and a snowball knob that rolls along it: keys = [(t, x)] (eased between keys); the knob grows from r0 at x0 to r1
    at x1 (a better rate gathers more). The tick label under the knob turns orange.
    Slider(x0, x1, y, ticks, keys, t_in, r0=60, r1=110, size=120)"""
    z = 40

    def __init__(self, x0, x1, y, ticks, keys, t_in, r0=60.0, r1=110.0, size=120, groove=150, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.ticks, self.keys = x0, x1, y, list(ticks), sorted(keys)
        self.r0, self.r1, self.size, self.gw = r0, r1, size, groove

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y - self.r1 * 2 - 200, self.x1 + 400, self.y + self.size * 2 + 200)

    def cues(self):
        return [("slide", t0, 0.3, {}) for (t0, a_), (t1, b_) in zip(self.keys, self.keys[1:]) if abs(b_ - a_) > 1] if self.sfx else []

    def knob_x(self, t):
        k = self.keys
        if t <= k[0][0]:
            return k[0][1]
        for (t0, a_), (t1, b_) in zip(k, k[1:]):
            if t <= t1:
                return a_ + (b_ - a_) * ease_in_out((t - t0) / max(1e-6, t1 - t0))
        return k[-1][1]

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.5)); a = ramp(t, self.t_in, 0.2) * self.fade(t)
        if a <= 0:
            return
        k = max(res.screen_scale, 1e-4)
        xe = self.x0 + (self.x1 - self.x0) * u
        g = self.gw
        rect = skia.Rect.MakeLTRB(self.x0 - g / 2, self.y - g / 2, xe + g / 2, self.y + g / 2)
        rr = skia.RRect.MakeRectXY(rect, g / 2, g / 2)
        c.drawRRect(rr, paint(TRACK, 0.95 * a))
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        c.drawLine(self.x0 - g, self.y - g / 2, xe + g, self.y - g / 2, paint(SNOW_SH, 0.55 * a, stroke=g * 0.35, blur=g * 0.12))
        c.restore()
        c.drawRRect(rr, paint(TRACK_LIP, 0.9 * a, stroke=max(6.0, 1.6 / k)))
        kx = self.knob_x(t)
        for x, lab in self.ticks:
            if x > xe + 1:
                continue
            c.drawLine(x, self.y + g / 2 + 20, x, self.y + g / 2 + 20 + self.size * 0.35, paint(INK, a, stroke=10))
            on = abs(kx - x) < 40 and t >= self.keys[0][0]
            draw_text(c, res, lab, x, self.y + g / 2 + 20 + self.size * 1.35, self.size, "cond", ORANGE if on else INK, a, 0.04, "center")
        f = clamp((kx - self.x0) / max(1.0, self.x1 - self.x0))
        r = self.r0 + (self.r1 - self.r0) * f
        draw_ball(c, kx, self.y - r * 0.15, r, kx / max(r, 1.0), a, 1.0, 0.0)


class Warn(Item):
    """A warning triangle: orange, rounded corners, a white "!"; drops in. Warn(x, y, s, t_in): (x, y) = centre, s = side."""
    z = 60

    def __init__(self, x, y, s, t_in, rgb=ORANGE, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.rgb = x, y, s, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.s, self.y - self.s, self.x + self.s, self.y + self.s)

    def cues(self):
        return [("impact", self.t_in + 0.05, 0.3, {})] if (self.sfx and self.t_in > 0) else []

    def draw(self, c, res, t):
        sc, a, lift = drop_anim(t, self.t_in, 0.45)
        a *= self.fade(t)
        if a <= 0:
            return
        s = self.s; h = s * math.sqrt(3) / 2
        c.save(); c.translate(self.x, self.y); c.scale(sc, sc)
        p = skia.Path(); p.moveTo(0, -h * 0.62); p.lineTo(s / 2, h * 0.38); p.lineTo(-s / 2, h * 0.38); p.close()
        sh = skia.Path(p); sh.offset(20 + 50 * lift, 28 + 70 * lift)
        rp = paint(SNOW_DEEP, 0.45 * a, blur=30 + 60 * lift); rp.setPathEffect(skia.CornerPathEffect.Make(s * 0.08))
        c.drawPath(sh, rp)
        fp = paint(self.rgb, a); fp.setPathEffect(skia.CornerPathEffect.Make(s * 0.08))
        c.drawPath(p, fp)
        draw_text(c, res, "!", 0, h * 0.30, s * 0.55, "cond", (255, 255, 255), a, 0.0, "center")
        c.restore()


# ====================================================================== stage 3 (chapters 4-5)

class Groove(Item):
    """A short rolled groove in the snow (the hill's track, small and straight): x0..x1 at y, `w` wide, rolls out from
    the left over dur (dash=(on, off): only a dashed ICE outline: an empty lane waiting). Groove(x0, x1, y, t_in, w=60)"""
    z = 18

    def __init__(self, x0, x1, y, t_in, w=60.0, dur=0.6, dash=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.w, self.dur, self.dash = x0, x1, y, w, dur, dash

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.w - 100, self.y - self.w - 100, self.x1 + self.w + 100, self.y + self.w + 100)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = ramp(t, self.t_in, 0.2) * self.fade(t)
        if u <= 0 or a <= 0:
            return
        g = self.w
        xe = self.x0 + (self.x1 - self.x0) * u
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(self.x0 - g / 2, self.y - g / 2, xe + g / 2, self.y + g / 2), g / 2, g / 2)
        k = max(res.screen_scale, 1e-4)
        if self.dash:
            p = paint(ICE, 0.8 * a, stroke=max(5.0, 1.2 / k)); p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
            c.drawRRect(rr, p)
            return
        c.drawRRect(rr, paint(TRACK, 0.95 * a))
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        c.drawLine(self.x0 - g, self.y - g / 2, xe + g, self.y - g / 2, paint(SNOW_SH, 0.55 * a, stroke=g * 0.35, blur=g * 0.12))
        c.restore()
        c.drawRRect(rr, paint(TRACK_LIP, 0.9 * a, stroke=max(5.0, 1.4 / k)))


class Lane(Run):
    """A short run whose ball's size follows a TABLE (not Run's steady growth): r_tab = [(s, r), ...] (e.g. r = k *
    sqrt(the balance at that point): the ball's AREA is the balance); the groove it lays behind it widens with it.
    keys = [(t, s), ...] as in Run (the ball waits at the first key's s before it). Lane(pts, keys, r_tab, t_in, z=30)"""

    def __init__(self, pts, keys, r_tab, t_in=-5.0, step=20.0, z=30):
        self._rt = np.asarray(r_tab, np.float64)
        super().__init__(pts, keys, r0=1.0, r1=1.0, step=step, t_in=t_in)
        self.z = z

    def r_at(self, s):
        return np.interp(s, self._rt[:, 0], self._rt[:, 1])

    def bounds(self, res):
        R = float(self._rt[:, 1].max()) * 1.6 + 200
        return skia.Rect.MakeLTRB(self.x.min() - R, self.y.min() - R, self.x.max() + R, self.y.max() + R)


class MeltBall(Item):
    """A snowball seen from above that loses a wedge to the melt: the ball (x, y, r) from t_in; from t_cut a wedge of
    `frac` of its area (starting at 12 o'clock + a0 degrees, clockwise) opens over dur and shows what melted: faint ICE
    hatching inside a dashed ICE outline. wedge_xy(f) = a point inside the wedge at f x r from the centre.
    MeltBall(x, y, r, frac, t_in, t_cut, dur=0.9, a0=0)"""
    z = 30

    def __init__(self, x, y, r, frac, t_in, t_cut, dur=0.9, a0=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.frac, self.t_cut, self.dur, self.a0 = x, y, r, frac, t_cut, dur, a0

    def bounds(self, res):
        R = self.r * 1.6 + 200
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def cues(self):
        return [("pencil", self.t_cut, 0.4, {"dur": round(self.dur, 2)})] if self.sfx else []

    def wedge_xy(self, f=0.62):
        th = math.radians(-90 + self.a0 + 180 * self.frac)
        return self.x + f * self.r * math.cos(th), self.y + f * self.r * math.sin(th)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.3) * self.fade(t)
        if a <= 0:
            return
        sweep = 360.0 * self.frac * ease_in_out(ramp(t, self.t_cut, self.dur))
        k = max(res.screen_scale, 1e-4)
        if sweep <= 0.01:
            draw_ball(c, self.x, self.y, self.r, 0.6, a)
            return
        oval = skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r)
        wedge = skia.Path(); wedge.moveTo(self.x, self.y); wedge.arcTo(oval, -90 + self.a0, sweep, False); wedge.close()
        big = skia.Rect.MakeLTRB(self.x - self.r * 1.4, self.y - self.r * 1.4, self.x + self.r * 1.6, self.y + self.r * 1.6)
        cut = skia.Path(); cut.moveTo(self.x, self.y); cut.arcTo(big, -90 + self.a0, sweep, False); cut.close()
        c.save(); c.clipPath(cut, skia.ClipOp.kDifference, True)
        draw_ball(c, self.x, self.y, self.r, 0.6, a)
        c.restore()
        c.save(); c.clipPath(wedge, skia.ClipOp.kIntersect, True)
        c.drawPath(wedge, paint(ICE, 0.10 * a))
        _hatch(c, oval, ICE, 0.55 * a, spacing=max(40.0, self.r * 0.09), width=max(5.0, self.r * 0.012), frame=False)
        c.restore()
        p = paint(ICE, 0.95 * a, stroke=max(8.0, self.r * 0.018, 1.4 / k))
        p.setPathEffect(skia.DashPathEffect.Make([self.r * 0.07, self.r * 0.045], 0))
        c.drawPath(wedge, p)


class Fort(Item):
    """A packed-snow wall seen from above (a shelter round a pile): a rounded rectangle wall `thick` wide that builds
    round its perimeter from t_in over dur (from the top left, clockwise), lit from the top left (bright crown, blue
    side, a soft shadow outside). Fort(x, y, w, h, t_in, dur=0.8, thick=70)  (x, y) = centre"""
    z = 35

    def __init__(self, x, y, w, h, t_in, dur=0.8, thick=70.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.dur, self.th = x, y, w, h, dur, thick
        r = min(w, h) * 0.16
        self.path = skia.Path()
        self.path.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), r, r))

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 300, self.y - self.h / 2 - 300, self.x + self.w / 2 + 300, self.y + self.h / 2 + 300)

    def cues(self):
        return [("slide", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = ramp(t, self.t_in, 0.15) * self.fade(t)
        if u <= 0 or a <= 0:
            return
        seg = partial_path(self.path, u)
        th = self.th
        sh = skia.Path(seg); sh.offset(th * 0.28, th * 0.4)
        c.drawPath(sh, paint(SNOW_DEEP, 0.45 * a, stroke=th, blur=th * 0.35))
        c.drawPath(seg, paint(SNOW_SH, a, stroke=th))
        top = skia.Path(seg); top.offset(-th * 0.1, -th * 0.14)
        c.drawPath(top, paint(WHITE, a, stroke=th * 0.72))
        c.drawPath(seg, paint((140, 162, 192), 0.35 * a, stroke=max(3.0, th * 0.04)))


class Puddle(Item):
    """A melt spot on the snow: a translucent ICE ellipse with a dashed ICE rim that spreads in over dur.
    Puddle(x, y, rx, ry, t_in, dur=0.4)"""
    z = 28

    def __init__(self, x, y, rx, ry, t_in, dur=0.4, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.rx, self.ry, self.dur = x, y, rx, ry, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.rx - 100, self.y - self.ry - 100, self.x + self.rx + 100, self.y + self.ry + 100)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = ramp(t, self.t_in, 0.15) * self.fade(t)
        if u <= 0 or a <= 0:
            return
        k = max(res.screen_scale, 1e-4)
        rect = skia.Rect.MakeLTRB(self.x - self.rx * u, self.y - self.ry * u, self.x + self.rx * u, self.y + self.ry * u)
        c.drawOval(rect, paint(ICE, 0.28 * a))
        p = paint(ICE, 0.95 * a, stroke=max(5.0, self.rx * 0.05, 1.2 / k))
        p.setPathEffect(skia.DashPathEffect.Make([max(14.0, self.rx * 0.16), max(10.0, self.rx * 0.11)], 0))
        c.drawOval(rect, p)


# ====================================================================== stage 4 (chapter 6 + the finale)

class Grow(Item):
    """Scales another item about an anchor (ax, ay): drawn at s0 until t0, grows to s1 over dur, then stays; optional
    pulses (t, amp, dur) add a brief swell. Replace the child in film.items with the Grow (copied from L021).
    Grow(child, ax, ay, s0=1.0, s1=1.25, t0=.., dur=0.8, pulses=())"""

    def __init__(self, child, ax, ay, s0=1.0, s1=1.25, t0=0.0, dur=0.8, pulses=()):
        super().__init__(child.t_in, child.t_out, child.z, child.sfx)
        self.child, self.ax, self.ay, self.s0, self.s1, self.t0, self.dur, self.pulses = child, ax, ay, s0, s1, t0, dur, list(pulses)

    def scale(self, t):
        s = self.s0 + (self.s1 - self.s0) * ease_in_out(ramp(t, self.t0, self.dur))
        for tp, amp, d in self.pulses:
            if tp <= t < tp + d:
                s *= 1 + amp * math.sin(math.pi * (t - tp) / d)
        return s

    def visible(self, t):
        return self.child.visible(t)

    def bounds(self, res):
        bb = self.child.bounds(res)
        if bb is None:
            return None
        k = max(self.s0, self.s1) * 1.15
        return skia.Rect.MakeLTRB(self.ax + (bb.left() - self.ax) * k, self.ay + (bb.top() - self.ay) * k,
                                  self.ax + (bb.right() - self.ax) * k, self.ay + (bb.bottom() - self.ay) * k)

    def cues(self):
        return self.child.cues() if self.sfx else []

    def shakes(self):
        return self.child.shakes()

    def draw(self, c, res, t):
        s = self.scale(t)
        c.save(); c.translate(self.ax, self.ay); c.scale(s, s); c.translate(-self.ax, -self.ay)
        self.child.draw(c, res, t); c.restore()


class FadeTrack(Item):
    """Time used is gone: a short straight lane x0..x1 at y; a snowball rolls x0 -> x1 from t0 to t1 (growing r0 -> r1)
    laying a rolled groove behind it, and the groove more than `lag` px behind the ball melts into a dashed ICE outline
    (faint ice fill). Before t0 a dashed lane waits with the ball at x0. FadeTrack(x0, x1, y, t_in, t0, t1, r0, r1, lag)"""
    z = 30

    def __init__(self, x0, x1, y, t_in, t0, t1, r0=60.0, r1=95.0, lag=260.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.t0, self.t1, self.r0, self.r1, self.lag = x0, x1, y, t0, t1, r0, r1, lag
        self.g = 2 * r1 * 0.85

    def bounds(self, res):
        m = self.r1 * 1.8 + 200
        return skia.Rect.MakeLTRB(self.x0 - m, self.y - m, self.x1 + m, self.y + m)

    def _lane(self, xa, xb):
        g = self.g
        return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(xa - g / 2, self.y - g / 2, xb + g / 2, self.y + g / 2), g / 2, g / 2)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.3) * self.fade(t)
        if a <= 0:
            return
        k = max(res.screen_scale, 1e-4)
        u = ease_in_out(ramp(t, self.t0, self.t1 - self.t0))
        xb = self.x0 + (self.x1 - self.x0) * u
        r = self.r0 + (self.r1 - self.r0) * u
        dash = lambda al: (lambda p_: (p_.setPathEffect(skia.DashPathEffect.Make([34.0, 22.0], 0)), p_)[1])(   # noqa: E731
            paint(ICE, al * a, stroke=max(6.0, 1.3 / k)))
        if xb < self.x1 - 1:                                           # the lane ahead, waiting
            c.drawRRect(self._lane(xb, self.x1), dash(0.75))
        xm = max(self.x0, xb - self.lag)
        if xm > self.x0 + 1:                                           # the years behind: melted
            rr = self._lane(self.x0, xm)
            c.drawRRect(rr, paint(ICE, 0.16 * a))
            c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
            _hatch(c, rr.rect(), ICE, 0.6 * a, spacing=max(28.0, self.g * 0.22), width=max(5.0, self.g * 0.04), frame=False)
            c.restore()
            c.drawRRect(rr, dash(0.95))
        if xb > self.x0 + 1:                                           # the fresh groove right behind the ball
            rr = self._lane(xm, xb)
            c.drawRRect(rr, paint(TRACK, 0.95 * a))
            c.drawRRect(rr, paint(TRACK_LIP, 0.9 * a, stroke=max(5.0, 1.4 / k)))
        draw_ball(c, xb, self.y - r * 0.12, r, (xb - self.x0) / max(r, 1.0), a)
