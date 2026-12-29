"""L036_scam_1992: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE ROOFTOPS. Six flat concrete roofs of six neighbouring Bombay buildings, seen from straight above in late
afternoon sun; each ROOF is one chapter (a long row; rows go DOWN; odd rows run left -> right, even rows right -> left),
the roofs separated by dark lanes far below. A low warm sun from the upper left: everything casts a soft shadow down and
to the right. Each roof: a weathered grey cement screed (trowel arcs, stains, hairline cracks), a whitewashed PARAPET
round it, and along its top edge an open cement GUTTER channel. THE STREAM (the courier) is blue water running along that
gutter, its front advancing with the story from station to station and pouring over the parapet down a pipe to the next
roof at each turn: MONEY = WATER throughout. Stations are built from rooftop OBJECTS THAT MOVE AND CHANGE (a clear tube
that fills along the Sensex line, capped pipe stubs, an open cistern whose compartments fill, open channels whose WIDTH
is money a day, steel buckets, a strongbox, valves): manila TAGS on string only for labels and sources; type painted on
the concrete in cream (stencil numerals and words) where it is the world's own sign-painting.
ONE accent: WATER BLUE (ACCENT fills / water; ACCENT_LT as type on the concrete; ACCENT_DEEP as type on manila).
The unit: ONE BUCKET = ₹100 CRORE (Buckets): amounts compared side by side share one bucket size; say the unit on every
station that counts with buckets (F.UNIT_S).

Fonts (fonts/<role>.ttf, see fonts/LICENSES.txt): cond = Anek Latin Condensed SemiBold (labels, notes, tags; ₹ ≈ − × ·),
fig = Anek Latin Condensed ExtraBold (hero figures), sten = Allerta Stencil (painted words / numerals: NO ₹ · −),
mono / monob = Courier Prime (typed RECREATION pages: "Rs.", NO ₹). No font has →: use Arrow.

Written for L036 (stage 1):
    concrete_tex / water_tex   tileable textures (numpy, deterministic, built once a process; tiled with drawImageRect)
    RoofBoard     the whole world: lanes, roofs, parapets, gutters, sun, stains, J plates (painted chapter titles), the
                  U plates' frames, downpipes at the turns, props (a chair, a broom, tiles stacked, a cable) between
                  stations, the legend; far away one cached image. base(c, res, rect, t) redraws the plain board.
    Stream        THE STREAM (courier): water running along the gutter path, its front at keys [(t, s)] (s = distance
                  along the path); ripples move; .pos(t)
    Tag           a manila tag on a string with an eyelet: title + sub lines, laid out pale and lit on its word
    Paint         cream type painted on the concrete (stencil or cond); lit_t to bring it up from a faint ghost
    SensexTube    a clear tube laid on painted axes along RBI's monthly averages; water fills it to a time-keyed index
    Stub          a capped pipe stub coming up through the roof with a letter (open loops); cap_off_t unscrews it
    Cistern       an open concrete cistern seen from above, split into compartments by width fractions; each fills
    Channel       an open channel (a run of pipe without its top) of a given WIDTH = money a day; water flows along
    Buckets       THE UNIT: rows of steel buckets, each ₹100 crore; fractional buckets part-filled; filled in order
    StrongBox     a steel securities box (top view: lid, hasp, padlock) that slides along keys
    Wedge         a pale band on the concrete (a bracket of days) with day ticks filling one by one
    RecPage       a typed RECREATION page (Courier Prime) quoting only real sentences; a line highlighted on its word
Copied from L035 / L034 (recoloured): BoardBand, Veil, Flash, PayoffPlate (the payoff painted on a U plate), NumeralLit,
    LitTxt, Rule, Arrow, Bracket, Ring, Ping, wrap_words, Pins.
All in world px, with t_in / t_out and bounds(). Later stages: add new reusable items HERE (a line in this docstring).
"""
import math
import pathlib

import numpy as np
import skia
from engine import SAMPLING, Item, clamp, color, ease_in_out, ease_out_back, ease_out_cubic, paint, partial_path, ramp
from engine import draw_text as _engine_draw_text

import kit

HERE = pathlib.Path(__file__).resolve().parent


def draw_text(c, res, text, x, y, size, font="cond", rgb=(40, 36, 40), a=1.0, track=0.0, align="left"):
    if res is None or a <= 0.001:
        return 0
    return _engine_draw_text(c, res, text, x, y, size, font, rgb, a, track, align)


# ====================================================================== palette (a concrete roof in late-afternoon sun)
BG = (13, 14, 17)                 # the lanes far below
LANE = (22, 23, 27)
CONC = (118, 113, 106)            # the cement screed in sun (warm grey)
PARA = (214, 208, 194)            # whitewashed parapet
PARA_SH = (150, 144, 132)
MANILA = (230, 210, 160)          # tags, cards
MANILA_SH = (196, 174, 124)
PAPER = (240, 236, 224)           # typed pages
INK = (36, 34, 30)                # type on manila / paper
MUTE = (112, 98, 76)              # notes on manila
CREAM = (240, 234, 218)           # painted type on the concrete
CMUTE = (214, 207, 192)           # painted notes on the concrete (a little dimmer)
GHOSTP = (150, 145, 136)          # unlit painted type (a faint ghost on the concrete)
ACCENT = (44, 178, 214)           # THE accent: WATER BLUE
ACCENT_LT = (126, 222, 246)       # blue as type on the concrete
ACCENT_DEEP = (10, 104, 136)      # blue as type on manila / paper
WATER_DK = (18, 92, 120)
STEEL = (164, 170, 172)
STEEL_DK = (92, 98, 102)
BRASS = (204, 164, 84)
HILITE = (186, 236, 248)          # a pale blue marker band on paper (dark type on top)
SUN = (255, 214, 160)
SH = (16, 14, 12)                 # shadow colour
SH_DX, SH_DY = 0.55, 0.75         # shadow direction (unit-ish): the sun is up-left

# ====================================================================== geometry (world px; a 16:9 frame at zoom z = 3840/z x 2160/z)
NROW, NCOL = 6, 6                  # six roofs (chapters), six stations per roof
RY = 4800.0                        # row pitch (rows go DOWN): a roof 3600 tall + a lane 1200
CX = 5400.0                        # station pitch along a roof
ROOF_H = 3600.0                    # a roof: y - 1800 .. y + 1800 (outer parapet edge)
PAR_W = 150.0                      # parapet thickness
GUT_Y = -1040.0                    # the gutter channel's centre line, relative to the row's y
GUT_W = 120.0                      # the gutter's inner width
SW_W, SW_H = 3600.0, 1600.0        # a station's content box
PLATE_W, PLATE_H = 3600.0, 1500.0  # the J / U plates
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the J / U plate columns: -5400 and 32,400
X_END_L, X_END_R = X_LEFT - 2700.0, X_RIGHT + 2700.0     # the roofs' outer ends: -8100 and 35,100
EXTENT = (-12500.0, -3700.0, 39500.0, (NROW - 1) * RY + 3700.0)   # the world rect
_TEX = {}


def row_y(ch):
    return (ch - 1) * RY


# ====================================================================== helpers

def _rgba_img(arr):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()


def _periodic_noise(n, sigma, seed, m=None):
    m = m or n
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((m, n)))
    kx, ky = np.meshgrid(np.fft.fftfreq(n), np.fft.fftfreq(m))
    f *= np.exp(-(kx ** 2 + ky ** 2) * (2 * math.pi * sigma) ** 2 / 2)
    out = np.real(np.fft.ifft2(f))
    return (out - out.mean()) / (out.std() + 1e-9)


def _tile(c, img, rect, tile, p, off=(0.0, 0.0), tile_h=None):
    """Tile an image over a world rect with drawImageRect (no shader: fast at every zoom; mipmapped; clipped)."""
    nw, nh = img.width(), img.height()
    th = tile_h or tile * nh / nw
    src = skia.Rect.MakeLTRB(0, 0, nw, nh)
    ox, oy = off
    x0 = math.floor((rect.left() - ox) / tile) * tile + ox
    y0 = math.floor((rect.top() - oy) / th) * th + oy
    c.save(); c.clipRect(rect, skia.ClipOp.kIntersect, True)
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, src, skia.Rect.MakeXYWH(x, y, tile + 0.6, th + 0.6), SAMPLING, p,
                            skia.Canvas.kStrict_SrcRectConstraint)
            x += tile
        y += th
    c.restore()


def _hash(i):
    return (math.sin(i * 12.9898 + 78.233) * 43758.5453) % 1.0


def _mix(a, b, u):
    return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))


def _rect_hit(a, b):
    return a.left() < b.right() and b.left() < a.right() and a.top() < b.bottom() and b.top() < a.bottom()


def _vgrad(x0, y0, x1, y1, stops, pos=None, a=1.0):
    cols = [color(s[:3], s[3] * a) if len(s) == 4 else color(s, a) for s in stops]
    g = skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], cols, pos)
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    return p


def _img(arr):
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    h, w = arr.shape[:2]
    return _rgba_img(np.dstack([arr, np.full((h, w), 255, np.uint8)]))


def _xf(path, m):
    q = skia.Path(path)
    q.transform(m)
    return q


def drop(c, R, a=0.45, d=46, blur=26, rr=None):
    """a soft sun shadow of a rect (or round rect radius rr) thrown down-right"""
    Q = R.makeOffset(d * SH_DX, d * SH_DY)
    if rr:
        c.drawRRect(skia.RRect.MakeRectXY(Q, rr, rr), paint(SH, a, blur=blur))
    else:
        c.drawRect(Q, paint(SH, a, blur=blur))


# ====================================================================== textures

def concrete_tex():
    """512 px tile of weathered cement screed: a soft mottle, fine grit, faint trowel arcs (tiled at 1400 world px)."""
    if "conc" not in _TEX:
        n = 512
        v = 1 + _periodic_noise(n, 0.7, 341) * 0.040 + _periodic_noise(n, 5.0, 342) * 0.022 + _periodic_noise(n, 30.0, 343) * 0.022
        yy, xx = np.mgrid[0:n, 0:n] / n
        arcs = np.sin((np.hypot(xx - 0.2, yy - 1.3) * 26 + _periodic_noise(n, 30.0, 344) * 0.25) * math.pi * 2)
        v = v + arcs * 0.010
        rng = np.random.default_rng(345)
        r_ = rng.random((n, n))
        grit = (r_ > 0.982) * -0.13 + (r_ < 0.012) * 0.10            # dark and light aggregate specks
        v = v + grit + _periodic_noise(n, 1.6, 346) * 0.025
        base = np.array(CONC, np.float32)
        _TEX["conc"] = _img(base[None, None, :] * v[..., None])
    return _TEX["conc"]


def para_tex():
    """256 px tile of whitewash on brick: soft streaks (tiled at 700 world px)."""
    if "para" not in _TEX:
        n = 256
        v = 1 + _periodic_noise(n, 0.8, 351) * 0.03 + _periodic_noise(n, 12.0, 352) * 0.045
        base = np.array(PARA, np.float32)
        _TEX["para"] = _img(base[None, None, :] * v[..., None])
    return _TEX["para"]


def water_tex():
    """256 px tile of water seen from above: blue with soft light caustic lines (tiled at 600 world px)."""
    if "water" not in _TEX:
        n = 256
        a = _periodic_noise(n, 5.0, 361)
        b = _periodic_noise(n, 9.0, 362)
        caust = np.exp(-(np.abs(a) * 3.2) ** 2) * 0.55 + np.exp(-(np.abs(b) * 3.0) ** 2) * 0.35
        base = np.array(ACCENT, np.float32)
        light = np.array((210, 246, 255), np.float32)
        arr = base[None, None, :] * (0.86 + 0.06 * _periodic_noise(n, 20.0, 363)[..., None]) + \
            (light - base)[None, None, :] * np.clip(caust, 0, 1)[..., None] * 0.6
        _TEX["water"] = _img(arr)
    return _TEX["water"]


def draw_water(c, path_or_rect, t, a=1.0, scale=600.0, flow=(0.0, 0.0)):
    """fill a path (or rect) with moving water (tile offset drifts with t along flow, world px a second)"""
    c.save()
    if isinstance(path_or_rect, skia.Path):
        c.clipPath(path_or_rect, skia.ClipOp.kIntersect, True)
        R = path_or_rect.getBounds()
    else:
        c.clipRect(path_or_rect, skia.ClipOp.kIntersect, True)
        R = path_or_rect
    pp = skia.Paint(); pp.setAlphaf(a)
    tt = t or 0.0
    _tile(c, water_tex(), R.makeOutset(scale, scale), scale, pp, off=((flow[0] * tt) % scale, (flow[1] * tt) % scale))
    c.restore()


def draw_tag(c, R, a=1.0, lit=1.0, string=True, eyelet=True):
    """a manila tag (rect R, its left end clipped at the corners) with an eyelet and a bit of string"""
    drop(c, R, 0.40 * a, 34, 18)
    x0, y0, x1, y1 = R.left(), R.top(), R.right(), R.bottom()
    k = min(R.height() * 0.28, 90)
    p = skia.Path(); p.moveTo(x0 + k, y0); p.lineTo(x1, y0); p.lineTo(x1, y1); p.lineTo(x0 + k, y1); p.lineTo(x0, y1 - k)
    p.lineTo(x0, y0 + k); p.close()
    c.drawPath(p, paint(_mix((196, 190, 176), MANILA, lit), a))
    c.drawPath(p, paint(_mix((150, 146, 136), MANILA_SH, lit), 0.8 * a, stroke=5))
    if eyelet:
        ey = (y0 + y1) / 2
        c.drawCircle(x0 + k * 0.9, ey, 26, paint(BRASS, a))
        c.drawCircle(x0 + k * 0.9, ey, 12, paint((60, 50, 36), a))
        if string:
            s = skia.Path(); s.moveTo(x0 + k * 0.9, ey); s.cubicTo(x0 - 60, ey - 40, x0 - 120, ey + 90, x0 - 230, ey + 40)
            c.drawPath(s, paint((228, 222, 206), 0.85 * a, stroke=9))
    return p


# ====================================================================== the world

class RoofBoard(Item):
    """THE ROOFTOPS, the whole world (see the module docstring).
    RoofBoard(stations=[(x, y, label)], ulabels=[(x, y, label)], jlabels=[(x, y, numeral, title, sub, label)],
              extent=EXTENT, legend=(...)). base(c, res, rect, t) draws the plain board inside rect."""
    z = -90

    def __init__(self, stations, ulabels, jlabels, extent=EXTENT, legend=()):
        super().__init__(-1.0, None, None, False)
        self.stations, self.ulabels, self.jlabels, self.legend = stations, ulabels, jlabels, legend
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.roofs = [skia.Rect.MakeLTRB(X_END_L, row_y(ch) - ROOF_H / 2, X_END_R, row_y(ch) + ROOF_H / 2)
                      for ch in range(1, NROW + 1)]
        self.legend_rect = skia.Rect.MakeXYWH(l + 600, b - 1500, 9000, 1100)
        self.codes = [(x - SW_W / 2 - 20, y - SW_H / 2 - 90, lab) for (x, y, lab) in stations]
        # props on the roofs, in the gaps between stations (never inside a station box): stains, patches, tiles, a broom
        self.props = []
        for ch in range(1, NROW + 1):
            for p in range(-1, NCOL + 1):
                xx = p * CX + CX / 2
                if X_END_L + 800 < xx < X_END_R - 800:
                    self.props.append((xx, row_y(ch) + 300 * (_hash(ch * 13 + p) - 0.5), _hash(ch * 7.7 + p * 3.1), _hash(p * 9.3 + ch)))
        self.stains = [(X_END_L + (X_END_R - X_END_L) * _hash(i * 2.13), row_y(1 + i % NROW) + (ROOF_H - 600) * (_hash(i * 5.7) - 0.5),
                        300 + 900 * _hash(i * 1.9), _hash(i * 4.4)) for i in range(90)]
        self.boards = [(x, y) for (x, y, _l) in ulabels] + [(j[0], j[1]) for j in jlabels]

    def bounds(self, res):
        return self.rect

    def base(self, c, res, rect, t, shadow=True):
        c.drawRect(rect, paint(BG, 1.0))
        self._paint(c, res, rect, None)

    def draw(self, c, res, t):
        self._paint(c, res, res.view.makeOutset(400, 400), t)

    def _paint(self, c, res, rect0, t):
        rect = skia.Rect.MakeLTRB(max(rect0.left(), self.rect.left()), max(rect0.top(), self.rect.top()),
                                  min(rect0.right(), self.rect.right()), min(rect0.bottom(), self.rect.bottom()))
        if rect.width() <= 0 or rect.height() <= 0:
            return
        sc = abs(c.getTotalMatrix().getScaleX()) + abs(c.getTotalMatrix().getSkewX())
        if sc > 0.11:
            self._static(c, res, rect, sc)
        else:
            cs = 0.10
            key = ("roofboard", id(self), cs)
            if key not in res.cache:
                R = self.rect
                w, h = int(R.width() * cs) + 2, int(R.height() * cs) + 2
                surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.ColorType.kRGBA_8888_ColorType,
                                                                   skia.AlphaType.kPremul_AlphaType))
                with surf as cc:
                    cc.clear(skia.Color(0, 0, 0, 0)); cc.scale(cs, cs); cc.translate(-R.left(), -R.top())
                    cc.drawRect(R, paint(BG, 1.0))
                    self._static(cc, res, R, cs)
                res.cache[key] = surf.makeImageSnapshot().withDefaultMipmaps()
            img = res.cache[key]
            R = self.rect
            src = skia.Rect.MakeLTRB((rect.left() - R.left()) * cs, (rect.top() - R.top()) * cs,
                                     (rect.right() - R.left()) * cs, (rect.bottom() - R.top()) * cs)
            c.drawImageRect(img, src, rect, SAMPLING, skia.Paint(AntiAlias=True), skia.Canvas.kStrict_SrcRectConstraint)

    def _static(self, c, res, rect, k):
        # the lanes far below: dark, a faint street-light warmth
        c.drawRect(rect, paint(BG, 1.0))
        for ch in range(1, NROW):
            ly = row_y(ch) + RY / 2
            L_ = skia.Rect.MakeLTRB(self.rect.left(), ly - (RY - ROOF_H) / 2, self.rect.right(), ly + (RY - ROOF_H) / 2)
            if _rect_hit(rect, L_):
                c.drawRect(L_, paint(LANE, 1.0))
                c.drawRect(L_, _vgrad(0, L_.top(), 0, L_.bottom(), [(255, 170, 90, 0.0), (255, 170, 90, 0.05), (255, 170, 90, 0.0)]))
        for ri, S in enumerate(self.roofs):
            if not _rect_hit(rect, S.makeOutset(500, 500)):
                continue
            ch = ri + 1
            # the building's shadow thrown into the lane (down-right)
            c.drawRect(S.makeOffset(260, 340), paint((0, 0, 0), 0.55, blur=90))
            inner = S.makeInset(PAR_W, PAR_W)
            _tile(c, concrete_tex(), inner, 2300.0, skia.Paint(), off=(0.0, S.top()))
            # the sun: warm from the upper left, cooler to the lower right of each roof
            c.drawRect(inner, _vgrad(inner.left(), inner.top(), inner.right(), inner.bottom(),
                                     [(255, 214, 160, 0.10), (255, 214, 160, 0.03), (20, 30, 50, 0.10)], [0.0, 0.5, 1.0]))
            # stains and patches (dark water marks, a lighter patch of new screed)
            for (sx, sy, sr, h) in self.stains:
                if abs(sy - row_y(ch)) < ROOF_H / 2 - 300 and _rect_hit(rect, skia.Rect.MakeXYWH(sx - sr, sy - sr, 2 * sr, 2 * sr)):
                    c.drawOval(skia.Rect.MakeXYWH(sx - sr, sy - sr * 0.6, 2 * sr, 1.2 * sr),
                               paint((40, 36, 30) if h < 0.7 else (200, 194, 180), 0.08 if h < 0.7 else 0.06, blur=sr * 0.45))
            # expansion joints: the screed laid in bays (a sealed joint between stations, one along the lower edge)
            jp = paint((58, 54, 48), 0.32, stroke=9)
            x_ = math.floor((max(rect.left(), inner.left()) - 2700) / 5400) * 5400 + 2700
            while x_ < min(rect.right(), inner.right()):
                if x_ > inner.left() + 100:
                    c.drawLine(x_, inner.top(), x_, inner.bottom(), jp)
                    c.drawLine(x_ + 9, inner.top(), x_ + 9, inner.bottom(), paint((235, 228, 210), 0.10, stroke=5))
                x_ += 5400
            for yy in (row_y(ch) + 1250,):
                c.drawLine(inner.left(), yy, inner.right(), yy, paint((58, 54, 48), 0.22, stroke=8))
            # parapet: whitewash band, lit top / left edges, its shadow falling on the roof inside (down-right)
            self._parapet(c, rect, S)
            # the gutter channel along the top
            gy = row_y(ch) + GUT_Y
            G = skia.Rect.MakeLTRB(S.left() + PAR_W + 60, gy - GUT_W / 2 - 22, S.right() - PAR_W - 60, gy + GUT_W / 2 + 22)
            if _rect_hit(rect, G):
                c.drawRect(G, paint((150, 145, 136), 1.0))
                c.drawRect(G.makeInset(22, 22), paint((70, 66, 60), 1.0))
                c.drawRect(skia.Rect.MakeLTRB(G.left() + 22, G.top() + 22, G.right() - 22, G.top() + 52), paint((20, 18, 16), 0.45))
                c.drawLine(G.left(), G.bottom(), G.right(), G.bottom(), paint((255, 240, 210), 0.25, stroke=6))
            # props between stations
            for (px, py, h1, h2) in self.props:
                if abs(py - row_y(ch)) < 600 and _rect_hit(rect, skia.Rect.MakeXYWH(px - 900, py - 900, 1800, 1800)):
                    self._prop(c, px, py, h1, h2)
        # downpipes over the lanes at the turns (gutter of row ch -> gutter of row ch + 1)
        for ch in range(1, NROW):
            x = (X_END_R - PAR_W - 260) if ch % 2 == 1 else (X_END_L + PAR_W + 260)
            y0, y1 = row_y(ch) + GUT_Y, row_y(ch + 1) + GUT_Y
            Rp = skia.Rect.MakeLTRB(x - 55, y0, x + 55, y1)
            if _rect_hit(rect, Rp.makeOutset(300, 300)):
                c.drawRect(Rp.makeOffset(40, 50), paint(SH, 0.5, blur=20))
                c.drawRect(Rp, _vgrad(x - 55, 0, x + 55, 0, [(110, 114, 116), (196, 200, 200), (90, 94, 96)]))
                for yy in (y0 + 60, y1 - 60, (y0 + y1) / 2):
                    c.drawRect(skia.Rect.MakeLTRB(x - 72, yy - 26, x + 72, yy + 26), paint((80, 84, 86), 1.0))
        # station codes painted small at each station's top-left (like a surveyor's mark)
        if k > 0.05:
            for (xx, yy, lab) in self.codes:
                if _rect_hit(rect, skia.Rect.MakeXYWH(xx - 100, yy - 200, 600, 300)):
                    draw_text(c, res, lab, xx, yy, 84, "sten", GHOSTP, 0.75, 0.06, "left")
        for (x, y) in self.boards:
            Rb = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2, PLATE_W, PLATE_H)
            if _rect_hit(rect, Rb.makeOutset(200, 200)):
                c.drawRect(Rb, paint(CREAM, 0.55, stroke=14))
                c.drawRect(Rb.makeInset(40, 40), paint(CREAM, 0.30, stroke=6))
        for (x, y, num, title, sub, _l) in self.jlabels:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2, PLATE_W, PLATE_H)):
                self._jplate(c, res, x, y, num, title, sub)
        if self.legend and _rect_hit(rect, self.legend_rect.makeOutset(200, 200)):
            L = self.legend_rect
            draw_tag(c, L, string=False)
            for i, s in enumerate(self.legend):
                sz = 190 if i == 0 else 120
                sz = min(sz, kit.fit(res, s, L.width() - 700, "cond", 0.05))
                draw_text(c, res, s, L.left() + 450, L.top() + 280 + i * 230, sz, "cond", INK if i == 0 else MUTE, 0.95, 0.05, "left")

    def _parapet(self, c, rect, S):
        o, i_ = S, S.makeInset(PAR_W, PAR_W)
        if not _rect_hit(rect, o.makeOutset(100, 100)):
            return
        pth = skia.Path(); pth.addRect(o); pth.addRect(i_); pth.setFillType(skia.PathFillType.kEvenOdd)
        # its shadow inside the roof (thrown down-right from the top and left walls)
        c.save(); c.clipRect(i_)
        c.drawRect(skia.Rect.MakeLTRB(i_.left(), i_.top(), i_.right(), i_.top() + 170), paint(SH, 0.30, blur=40))
        c.drawRect(skia.Rect.MakeLTRB(i_.left(), i_.top(), i_.left() + 130, i_.bottom()), paint(SH, 0.26, blur=40))
        c.restore()
        c.save(); c.clipPath(pth, skia.ClipOp.kIntersect, True)
        _tile(c, para_tex(), o, 700.0, skia.Paint(), off=(o.left(), o.top()))
        c.restore()
        c.drawRect(o, paint((255, 250, 236), 0.5, stroke=6))
        c.drawRect(i_, paint((120, 112, 100), 0.55, stroke=6))

    def _prop(self, c, x, y, h1, h2):
        """decoration between stations: a stack of spare floor tiles, a coil of cable, a broom, a drain grating"""
        c.save(); c.translate(x, y); c.rotate(-20 + 40 * h2)
        if h1 < 0.40 or h1 >= 0.80:                         # a stack of spare square tiles
            for j in range(3):
                R = skia.Rect.MakeXYWH(-230 + j * 14, -230 - j * 14, 460, 460)
                drop(c, R, 0.35, 30, 14)
                c.drawRect(R, paint((176, 120, 92), 1.0)); c.drawRect(R, paint((120, 80, 60), 0.8, stroke=6))
        elif h1 < 0.62:                                     # a coil of black cable
            for j in range(5):
                c.drawCircle(0, 0, 170 + j * 22, paint((26, 26, 28), 0.95, stroke=16))
            c.drawCircle(18, 26, 300, paint(SH, 0.25, blur=30))
        elif h1 < 0.80:                                     # a drain grating
            R = skia.Rect.MakeXYWH(-180, -180, 360, 360)
            c.drawRect(R, paint((64, 64, 66), 1.0))
            for j in range(7):
                c.drawLine(-160 + j * 53, -160, -160 + j * 53, 160, paint((30, 30, 32), 1.0, stroke=18))
            c.drawRect(R, paint((140, 140, 140), 0.8, stroke=8))
        else:                                               # a broom (a bamboo stick, a bristle head)
            c.drawRect(skia.Rect.MakeXYWH(-700 + 30, -20 + 40, 1200, 40), paint(SH, 0.35, blur=12))
            c.drawRect(skia.Rect.MakeXYWH(-700, -20, 1200, 40), paint((196, 170, 110), 1.0))
            c.drawRect(skia.Rect.MakeXYWH(500, -120, 260, 240), paint((150, 120, 70), 1.0))
            for j in range(9):
                c.drawLine(760, -110 + j * 27, 900, -120 + j * 30, paint((120, 96, 56), 1.0, stroke=10))
        c.restore()

    def _jplate(self, c, res, x, y, num, title, sub):
        R = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2, PLATE_W, PLATE_H)
        draw_text(c, res, num, R.left() + 280, y + 250, 640, "sten", CREAM, 0.92, 0.0, "left")
        tx = R.left() + 280 + kit.text_width(res, num, 640, "sten", 0.0) + 170
        wmax = R.right() - 220 - tx
        s1 = min(270, kit.fit(res, title, wmax, "sten", 0.02))
        draw_text(c, res, title, tx, y + 30, s1, "sten", CREAM, 0.96, 0.02, "left")
        s2 = min(124, kit.fit(res, sub, wmax, "cond", 0.06))
        draw_text(c, res, sub, tx, y + 250, s2, "cond", CMUTE, 0.95, 0.06, "left")


# ===================================================================== THE STREAM (the courier)

class Stream(Item):
    """Blue water running along the gutter path (a polyline through every roof's gutter and the downpipes). keys =
    [(t, s)] = the water front's distance along the path at t (monotone). Ripples drift along. .pos(t) the front.
    Stream(path_pts, keys, t_in, width=GUT_W)"""
    z = -40

    def __init__(self, pts, keys, t_in=-1.0, width=GUT_W, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.pts, self.keys, self.wd = pts, sorted(keys), width
        self.cum = [0.0]
        for (a, b) in zip(pts, pts[1:]):
            self.cum.append(self.cum[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        self.R = skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def bounds(self, res):
        return self.R

    def s_at(self, t):
        k = self.keys
        if not k or t <= k[0][0]:
            return k[0][1] if k else 0.0
        for (t0, s0), (t1, s1) in zip(k, k[1:]):
            if t <= t1:
                u = ease_in_out((t - t0) / max(1e-6, t1 - t0))
                return s0 + (s1 - s0) * u
        return k[-1][1]

    def point(self, s):
        s = clamp(s, 0, self.cum[-1])
        for i in range(len(self.pts) - 1):
            if s <= self.cum[i + 1] or i == len(self.pts) - 2:
                seg = max(1e-6, self.cum[i + 1] - self.cum[i])
                u = (s - self.cum[i]) / seg
                (x0, y0), (x1, y1) = self.pts[i], self.pts[i + 1]
                return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        return self.pts[-1]

    def pos(self, t):
        return self.point(self.s_at(t))

    def s_of(self, x, y):
        """distance along the path of the path point nearest (x, y)"""
        best, bs = 1e18, 0.0
        for i in range(len(self.pts) - 1):
            (x0, y0), (x1, y1) = self.pts[i], self.pts[i + 1]
            dx, dy = x1 - x0, y1 - y0
            L2 = dx * dx + dy * dy
            u = clamp(((x - x0) * dx + (y - y0) * dy) / L2) if L2 > 0 else 0
            px, py = x0 + dx * u, y0 + dy * u
            d = (px - x) ** 2 + (py - y) ** 2
            if d < best:
                best, bs = d, self.cum[i] + u * math.sqrt(L2)
        return bs

    def draw(self, c, res, t):
        a = self.fade(t)
        s_end = self.s_at(t)
        if a <= 0 or s_end <= 0:
            return
        path = skia.Path()
        path.moveTo(*self.pts[0])
        for i in range(1, len(self.pts)):
            if self.cum[i] <= s_end:
                path.lineTo(*self.pts[i])
            else:
                path.lineTo(*self.point(s_end))
                break
        stroke = skia.Path()
        p = paint((0, 0, 0), 1.0, stroke=self.wd); p.setStrokeCap(skia.Paint.kButt_Cap)
        p.getFillPath(path, stroke)
        draw_water(c, stroke, t, a, 420.0, (160.0, 0.0))
        c.drawPath(path, paint((210, 246, 255), 0.35 * a, stroke=self.wd * 0.18))
        fx, fy = self.point(s_end)
        c.drawCircle(fx, fy, self.wd * 0.62, paint((230, 250, 255), 0.55 * a, blur=18))


# ===================================================================== labels: tags and painted type

class Tag(Item):
    """A manila tag on a string, laid out pale from t_in and lit at lit_t: a title (cond, or fig for a figure) and sub
    lines (subs hidden until lit, so nothing is read early). (x, y) = the tag's LEFT-CENTRE (the eyelet end).
    Tag(x, y, w, h, t_in, lit_t, title, subs=(), size=None, sub_size=None, title_font='cond', title_rgb=INK, rot=0)"""
    z = 40

    def __init__(self, x, y, w, h, t_in, lit_t, title, subs=(), size=None, sub_size=None, title_font="cond",
                 title_rgb=INK, rot=0.0, t_out=None, z=None, sfx=True, subs_early=False, title_early=True, string=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.title = x, y, w, h, lit_t, title
        self.subs, self.rot = list(subs), rot
        self.size = size or h * 0.36
        self.sub_size = sub_size or max(80, self.size * 0.6)
        self.title_font, self.title_rgb, self.subs_early, self.title_early = title_font, title_rgb, subs_early, title_early
        self.string = string

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 600, self.y - self.h * 2, self.w + 1200, self.h * 4)

    def cues(self):
        return [("pop", self.lit_t, 0.3, {})] if (self.sfx and self.lit_t is not None and self.lit_t > 0.1) else []

    def _layout(self, res):
        k = min(self.h * 0.28, 90)
        tx = k * 1.9 + 40
        wmax = self.w - tx - 60
        s0 = min(self.size, kit.fit(res, self.title, wmax, self.title_font, 0.03))
        ss = [min(self.sub_size, kit.fit(res, s, wmax, "cond", 0.04)) for s in self.subs]
        tot = s0 * 0.72 + sum(s * 1.32 for s in ss)
        y0 = -tot / 2 + s0 * 0.72
        ys, yy = [y0], y0
        for s in ss:
            yy += s * 1.32
            ys.append(yy)
        return tx, s0, ss, ys

    def texts_for_check(self, res, t=None):
        tx, s0, ss, ys = self._layout(res)
        out = []
        w = kit.text_width(res, self.title, s0, self.title_font, 0.03)
        out.append((self.title, s0, self.title_font, (self.x + tx + w / 2, self.y + ys[0])))
        for s, sz, yb in zip(self.subs, ss, ys[1:]):
            w = kit.text_width(res, s, sz, "cond", 0.04)
            out.append((s, sz, "cond", (self.x + tx + w / 2, self.y + yb)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(0, -self.h / 2, self.w, self.h)
        draw_tag(c, R, a, 0.55 + 0.45 * v, string=self.string)
        tx, s0, ss, ys = self._layout(res)
        ta = a * (1.0 if self.title_early else v)
        draw_text(c, res, self.title, tx, ys[0], s0, self.title_font, _mix((150, 142, 124), self.title_rgb, v), ta, 0.03, "left")
        for s, sz, yb in zip(self.subs, ss, ys[1:]):
            sv = 1.0 if self.subs_early else v
            if sv > 0:
                draw_text(c, res, s, tx, yb, sz, "cond", MUTE, a * sv, 0.04, "left")
        c.restore()


class Paint(kit.Txt):
    """Type painted on the concrete: cream (or blue) letters with a faint worn edge. Before lit_t it shows as a faint
    ghost (laid out, not readable) when ghost=True, else hidden. Paint(text, x, y, size, t_in, lit_t=None, rgb=CREAM,
    font='cond', ghost=False, **Txt_kwargs). y is the baseline."""

    def __init__(self, text, x, y, size, t_in, lit_t=None, rgb=CREAM, font="cond", ghost=False, **k):
        k.setdefault("track", 0.04)
        super().__init__(text, x, y, size, t_in, rgb=rgb, font=font, **k)
        self.lit_t, self.lit_rgb, self.ghost = lit_t, rgb, ghost

    def draw(self, c, res, t):
        if self.lit_t is not None:
            v = ramp(t, self.lit_t, 0.25)
            if v <= 0 and not self.ghost:
                return
            self.rgb = _mix(GHOSTP, self.lit_rgb, v) if self.ghost else self.lit_rgb
            if not self.ghost:
                a0 = self.alpha
                self.alpha = a0 * v
                super().draw(c, res, t)
                self.alpha = a0
                return
        super().draw(c, res, t)


class LitTxt(kit.Txt):
    """kit Txt drawn in dim_rgb from t_in until lit_t, then lit to rgb over 0.3 s."""

    def __init__(self, text, x, y, size, t_in, lit_t, rgb=CREAM, dim_rgb=GHOSTP, **k):
        super().__init__(text, x, y, size, t_in, rgb=rgb, **k)
        self.lit_t, self.lit_rgb, self.dim_rgb = lit_t, rgb, dim_rgb

    def draw(self, c, res, t):
        v = ramp(t, self.lit_t, 0.3)
        self.rgb = _mix(self.dim_rgb, self.lit_rgb, v)
        super().draw(c, res, t)


# ===================================================================== generic marks (from L035 / L034)

class Rule(Item):
    """A straight line that draws on from a to b. Rule((x0, y0), (x1, y1), t_in, dur=0.5, width=12, rgb=CREAM, dash=None)"""
    z = 60

    def __init__(self, a, b, t_in, dur=0.5, width=12, rgb=None, dash=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.dur, self.wd, self.dash = a, b, dur, width, dash
        self.rgb = rgb if rgb is not None else CREAM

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


class Bracket(Item):
    """A bracket drawn on: a line from x0 to x1 at y with end ticks `tick` long (positive = down)."""
    z = 55

    def __init__(self, x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=ACCENT_LT, t_out=None, z=None, sfx=True):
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


class Ring(Item):
    """A painted ring (stroke) drawn on clockwise from 12 o'clock. Ring(x, y, r, t_in, width=10, rgb=ACCENT_LT)"""
    z = 45

    def __init__(self, x, y, r, t_in, width=12, rgb=ACCENT_LT, dur=0.35, dash=None, ry=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.wd, self.rgb, self.dur, self.dash = x, y, r, width, rgb, dur, dash
        self.ry = ry or r

    def bounds(self, res):
        R = max(self.r, self.ry) + self.wd + 100
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        R = skia.Rect.MakeLTRB(self.x - self.r, self.y - self.ry, self.x + self.r, self.y + self.ry)
        path = skia.Path(); path.addArc(R, -90, 359.9 * u)
        c.drawPath(path, p)


class Ping(Item):
    """A blue pulse from a point (something lands): two expanding rings. Ping(x, y, t_in, r=260, rings=2)"""
    z = 48

    def __init__(self, x, y, t_in, r=260, rings=2, t_out=None, z=None, sfx=True, rgb=ACCENT_LT):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.rings, self.rgb = x, y, r, rings, rgb

    def visible(self, t):
        return self.t_in - 0.01 <= t < self.t_in + 1.4

    def bounds(self, res):
        R = self.r * 3
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("pop", self.t_in, 0.45, {})] if (self.sfx and self.t_in > 0.05) else []

    def draw(self, c, res, t):
        for k in range(self.rings):
            u = ramp(t, self.t_in + 0.16 * k, 0.9)
            if 0 < u < 1:
                rr = self.r * (0.4 + 2.0 * ease_out_cubic(u))
                c.drawCircle(self.x, self.y, rr, paint(self.rgb, 0.8 * (1 - u), stroke=max(6.0, self.r * 0.07)))


def wrap_words(res, text, size, width, font="mono", track=0.0):
    """Split text into lines no wider than width (greedy, at spaces). ' '.join(lines) == text."""
    words, lines, cur = text.split(" "), [], ""
    for w_ in words:
        nxt = (cur + " " + w_) if cur else w_
        if cur and kit.text_width(res, nxt, size, font, track) > width:
            lines.append(cur); cur = w_
        else:
            cur = nxt
    if cur:
        lines.append(cur)
    assert " ".join(lines) == text
    return lines


class BoardBand(Item):
    """The caption mask: the plain board over everything below `top` (a fraction of the frame height), soft edge."""
    z = 95

    def __init__(self, film, board, top=0.80, soft=0.03, t_in=-1.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.board, self.top, self.soft = board, top, soft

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
        inv = skia.Matrix()
        if m.invert(inv):
            pts = [inv.mapXY(x_, y_) for x_, y_ in ((0, y0), (W, y0), (0, H), (W, H))]
            xs_, ys_ = [p_.x() for p_ in pts], [p_.y() for p_ in pts]
            r_ = skia.Rect.MakeLTRB(min(xs_) - 40, min(ys_) - 40, max(xs_) + 40, max(ys_) + 40)
        else:
            r_ = res.view
        self.board.base(c, res, r_, t)
        if getattr(self, "stream", None) is not None:      # the water in the gutter stays (it is the board's own)
            self.stream.draw(c, res, t)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 255)])
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class Veil(Item):
    """Lets an old station sink back into the roof: the plain board drawn over a world rect at `strength`."""
    z = 90

    def __init__(self, board, x0, y0, x1, y1, t_in, t_out=None, strength=0.8, dur=0.5, z=None):
        super().__init__(t_in, t_out, z, False)
        self.board, self.strength, self.dur = board, strength, dur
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
        c.clipRect(r)
        self.board.base(c, res, r, None, shadow=False)
        c.restore()


class Flash(Item):
    """A plate is struck: a soft flash over it, a blue frame that grows and fades, a small shake (sound "stamp")."""
    z = 74

    def __init__(self, x, y, w, h, t_in, t_out=None, sfx=True, shake=True, flash=0.20):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.shake, self.flash = x, y, w, h, shake, flash

    def visible(self, t):
        return self.t_in - 0.01 <= t < self.t_in + 0.8

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("stamp", self.t_in, 0.55, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.03, 4, 0.2)] if self.shake else []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.6)
        if u <= 0 or u >= 1:
            return
        fl = (1 - u) ** 2
        r = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        p = paint((255, 246, 236), self.flash * fl); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawRect(r, p)
        s = 1 + 0.12 * ease_out_cubic(u)
        rr = skia.Rect.MakeXYWH(self.x - self.w * s / 2, self.y - self.h * s / 2, self.w * s, self.h * s)
        c.drawRect(rr, paint(ACCENT_LT, 0.7 * fl, stroke=22))


class PayoffPlate(Item):
    """The chapter's payoff PAINTED onto its U plate at t_in (left -> right, line by line): a kicker, the line, and the
    accent line in blue. PayoffPlate(x, y, t_in, kicker, line, accent)"""
    z = 64

    def __init__(self, x, y, t_in, kicker="", line="", accent="", t_out=None, sfx=True, dur=0.55):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.kicker, self.line, self.accent, self.dur = x, y, kicker, line, accent, dur
        self.w = PLATE_W - 600

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - PLATE_W, self.y - PLATE_H, PLATE_W * 2, PLATE_H * 2)

    def cues(self):
        return [("stamp", self.t_in, 0.5, {})] if self.sfx else []

    def _sizes(self, res):
        return (130, min(190, kit.fit(res, self.line, self.w, "cond", 0.02)),
                min(250, kit.fit(res, self.accent or " ", self.w, "fig", 0.02)))

    def texts_for_check(self, res, t=None):
        s0, s1, s2 = self._sizes(res)
        return [(self.kicker, s0, "cond", (self.x, self.y - 360)), (self.line, s1, "cond", (self.x, self.y + 20)),
                (self.accent, s2, "fig", (self.x, self.y + 390))]

    def draw(self, c, res, t):
        f = self.fade(t)
        if f <= 0 or t < self.t_in:
            return
        s0, s1, s2 = self._sizes(res)
        rows = [(self.kicker, s0, "cond", CMUTE, self.y - 360, 0.12, 0.0),
                (self.line, s1, "cond", CREAM, self.y + 20, 0.02, 0.12),
                (self.accent, s2, "fig", ACCENT_LT, self.y + 390, 0.02, 0.30)]
        for (txt, sz, font, rgb, yb, tr, dly) in rows:
            u = ease_in_out(ramp(t, self.t_in + dly, self.dur))
            if u <= 0 or not txt:
                continue
            w = kit.text_width(res, txt, sz, font, tr)
            x0 = self.x - w / 2
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - 40, yb - sz * 1.2, x0 - 40 + (w + 80) * u, yb + sz * 0.4))
            draw_text(c, res, txt, self.x, yb, sz, font, rgb, f, tr, "center")
            c.restore()


class NumeralLit(Item):
    """A J plate's numeral is re-painted BLUE as its chapter starts (a small flash, a ring). (x, y) = the plate's centre."""
    z = 64

    def __init__(self, x, y, t_in, numeral, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.numeral = x, y, numeral

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - PLATE_W, self.y - PLATE_H, PLATE_W * 2, PLATE_H * 2)

    def cues(self):
        return [("pop", self.t_in, 0.45, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.15)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - PLATE_W / 2, self.y - PLATE_H / 2, PLATE_W, PLATE_H)
        draw_text(c, res, self.numeral, R.left() + 280, self.y + 250, 640, "sten", ACCENT_LT, a, 0.0, "left")
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            c.drawRect(R.makeOutset(60 + 160 * (1 - fl), 60 + 160 * (1 - fl)), paint(ACCENT_LT, 0.55 * fl, stroke=22))


# ===================================================================== chapter-1 objects (reusable)

class SensexTube(Item):
    """A clear plastic tube laid on painted axes, bent along RBI's monthly averages of the Sensex (TRUE SCALE, linear).
    pts = [(month_index, value)], the axes from month m0..m1 and value 0..vmax inside rect (x0, y0, x1, y1).
    fills = [(t0, t1, i_from, i_to)]: water flows through the tube from month i_from to i_to between t0 and t1 (the
    water's front moves monthly-index by index; nothing typed rolls). ghost_to: months drawn as empty tube up to there.
    x_labels = [(month_index, text)], y_ticks = [values]. .xy(month_index, value) world point."""
    z = 30

    def __init__(self, x0, y0, x1, y1, pts, t_in, fills, vmax=4500.0, m0=0, m1=30, x_labels=(), y_ticks=(),
                 width=46, ghost_to=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.r = (x0, y0, x1, y1)
        self.pts, self.fills, self.vmax, self.m0, self.m1 = pts, fills, vmax, m0, m1
        self.x_labels, self.y_ticks, self.wd = x_labels, y_ticks, width
        self.ghost_to = ghost_to if ghost_to is not None else m1

    def xy(self, m, v):
        x0, y0, x1, y1 = self.r
        return x0 + (x1 - x0) * (m - self.m0) / (self.m1 - self.m0), y1 - (y1 - y0) * v / self.vmax

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 500, y0 - 300, x1 + 300, y1 + 400)

    def _path(self, i_to):
        p = skia.Path()
        first = True
        for (m, v) in self.pts:
            if m > i_to + 1e-6:
                # partial segment to i_to
                prev = [q for q in self.pts if q[0] <= i_to]
                if prev:
                    (ma, va) = prev[-1]
                    u = (i_to - ma) / (m - ma)
                    p.lineTo(*self.xy(i_to, va + (v - va) * u))
                break
            if first:
                p.moveTo(*self.xy(m, v)); first = False
            else:
                p.lineTo(*self.xy(m, v))
        return p

    def level(self, t):
        """the water front's month index at t"""
        lv = None
        for (t0, t1, a, b) in self.fills:
            if t >= t0:
                lv = a + (b - a) * ease_in_out(ramp(t, t0, max(1e-3, t1 - t0)))
        return lv

    def texts_for_check(self, res, t=None):
        x0, y0, x1, y1 = self.r
        out = [(lab, 84, "cond", (self.xy(m, 0)[0], y1 + 120)) for (m, lab) in self.x_labels]
        out += [(f"{int(v):,}", 80, "cond", (x0 - 120, self.xy(0, v)[1] + 28)) for v in self.y_ticks]
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x0, y0, x1, y1 = self.r
        # painted axes (cream paint on the concrete)
        ax = paint(CREAM, 0.75 * a, stroke=10)
        c.drawLine(x0, y1, x1 + 60, y1, ax)
        c.drawLine(x0, y1, x0, y0 - 40, ax)
        for v in self.y_ticks:
            yy = self.xy(0, v)[1]
            c.drawLine(x0 - 30, yy, x1, yy, paint(CREAM, 0.16 * a, stroke=5))
            draw_text(c, res, f"{int(v):,}", x0 - 60, yy + 28, 80, "cond", CMUTE, 0.9 * a, 0.02, "right")
        for (m, lab) in self.x_labels:
            xx = self.xy(m, 0)[0]
            c.drawLine(xx, y1, xx, y1 + 34, ax)
            draw_text(c, res, lab, xx, y1 + 120, 84, "cond", CMUTE, 0.9 * a, 0.03, "center")
        # the tube: shadow, empty plastic (pale), then the water inside to the front, then a glossy highlight
        full = self._path(self.ghost_to)
        sh = skia.Path(full); sh.offset(30 * SH_DX, 30 * SH_DY)
        c.drawPath(sh, paint(SH, 0.35 * a, stroke=self.wd + 10, blur=10))
        c.drawPath(full, paint((214, 222, 224), 0.42 * a, stroke=self.wd))
        c.drawPath(full, paint((250, 252, 252), 0.55 * a, stroke=6))
        lv = self.level(t)
        if lv is not None and lv > self.m0:
            wp = self._path(lv)
            c.drawPath(wp, paint(WATER_DK, a, stroke=self.wd * 0.80))
            c.drawPath(wp, paint(ACCENT, a, stroke=self.wd * 0.58))
            c.drawPath(wp, paint((210, 246, 255), 0.7 * a, stroke=self.wd * 0.14))
            # the front: a bright bead
            m_last = [q for q in self.pts if q[0] <= lv][-1]
            nxt = [q for q in self.pts if q[0] > lv]
            if nxt:
                u = (lv - m_last[0]) / (nxt[0][0] - m_last[0])
                fv = m_last[1] + (nxt[0][1] - m_last[1]) * u
            else:
                fv = m_last[1]
            fx, fy = self.xy(lv, fv)
            c.drawCircle(fx, fy, self.wd * 0.55, paint((230, 250, 255), 0.6 * a, blur=10))
        # clamps that hold the tube down (every few months)
        for (m, v) in self.pts[::4]:
            if m <= self.ghost_to:
                xx, yy = self.xy(m, v)
                c.drawRect(skia.Rect.MakeXYWH(xx - 16, yy - self.wd * 0.9, 32, self.wd * 1.8), paint(STEEL, 0.9 * a))


class Stub(Item):
    """A capped pipe stub coming up through the roof (seen from above: a flange, a pipe ring, a cap with a hex nut and a
    painted letter). cap_off_t: the cap unscrews (turns) and lifts off to the side, water shows inside (stages 2-6 use
    it when an open question is answered). Stub(x, y, r, t_in, letter, cap_off_t=None, lit_t=None)"""
    z = 34

    def __init__(self, x, y, r, t_in, letter, cap_off_t=None, lit_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.letter, self.cap_off_t, self.lit_t = x, y, r, letter, cap_off_t, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 4, self.y - self.r * 3, self.r * 8, self.r * 6)

    def cues(self):
        out = []
        if self.sfx and self.lit_t is not None:
            out.append(("pop", self.lit_t, 0.35, {}))
        if self.sfx and self.cap_off_t is not None:
            out.append(("slide", self.cap_off_t, 0.4, {}))
        return out

    def texts_for_check(self, res, t=None):
        return [(self.letter, self.r * 0.95, "sten", (self.x, self.y + self.r * 0.34))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + 50 * SH_DX, y + 50 * SH_DY, r * 1.45, paint(SH, 0.4 * a, blur=24))
        c.drawCircle(x, y, r * 1.45, paint((120, 118, 112), a))                 # the flange on the roof
        for k in range(6):
            ang = k * math.pi / 3
            c.drawCircle(x + math.cos(ang) * r * 1.22, y + math.sin(ang) * r * 1.22, r * 0.07, paint((70, 68, 64), a))
        c.drawCircle(x, y, r * 1.06, _vgrad(x - r, y - r, x + r, y + r, [(220, 222, 220), (150, 154, 156)], None, a))
        u = ease_in_out(ramp(t, self.cap_off_t, 0.8)) if self.cap_off_t is not None else 0.0
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        if u > 0:                                                               # inside: water
            pth = skia.Path(); pth.addCircle(x, y, r * 0.86)
            draw_water(c, pth, t, a, 300.0, (40.0, 30.0))
        # the cap (turns and slides off to the right)
        cx_, cy_ = x + u * r * 2.6, y - u * r * 0.4
        if u < 1 or True:
            c.save(); c.translate(cx_, cy_); c.rotate(u * 200)
            c.drawCircle(18, 26, r * 0.98, paint(SH, 0.35 * a * (0.4 + u), blur=12))
            c.drawCircle(0, 0, r * 0.98, _vgrad(-r, -r, r, r, [(206, 210, 210), (126, 132, 134)], None, a))
            hexp = skia.Path()
            for k in range(6):
                ang = k * math.pi / 3 + math.pi / 6
                (hexp.moveTo if k == 0 else hexp.lineTo)(math.cos(ang) * r * 0.80, math.sin(ang) * r * 0.80)
            hexp.close()
            c.drawPath(hexp, paint(_mix((150, 152, 150), (176, 180, 180), v), a))
            c.drawPath(hexp, paint((90, 94, 96), a, stroke=6))
            c.restore()
            draw_text(c, res, self.letter, cx_, cy_ + r * 0.34, r * 0.95, "sten", _mix((120, 122, 120), ACCENT_DEEP, v), a, 0.0, "center")


class Cistern(Item):
    """An open concrete cistern seen from above (thick walls, a dark empty floor), split by inner walls into
    compartments by width fractions. comps = [dict(frac, t, label?, sub?)]: compartment i fills with water from t (a
    rising sheen; empty = dark floor). hatch = [(i, t)]: a pale diagonal hatch over a compartment from t (marked).
    Cistern(x, y, w, h, t_in, comps, wall=70). .comp_rect(i) world rect of compartment i."""
    z = 26

    def __init__(self, x, y, w, h, t_in, comps, wall=70, hatch=(), t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.comps, self.wall, self.hatch = x, y, w, h, comps, wall, list(hatch)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("slide", c_["t"], 0.35, {}) for c_ in self.comps if c_.get("t") is not None] if self.sfx else []

    def comp_rect(self, i):
        x0 = self.x - self.w / 2 + self.wall
        W = self.w - 2 * self.wall
        fr = [c_["frac"] for c_ in self.comps]
        a = x0 + W * sum(fr[:i])
        b = a + W * fr[i]
        return skia.Rect.MakeLTRB(a + (self.wall * 0.3 if i > 0 else 0), self.y - self.h / 2 + self.wall,
                                  b - (self.wall * 0.3 if i < len(fr) - 1 else 0), self.y + self.h / 2 - self.wall)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        O = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, O, 0.5 * a, 60, 30)
        c.drawRect(O, paint((168, 162, 150), a))
        _tile(c, concrete_tex(), O, 1400.0, (lambda p: (p.setAlphaf(0.5 * a), p)[1])(skia.Paint()), off=(O.left(), O.top()))
        c.drawRect(O, paint((255, 246, 226), 0.35 * a, stroke=8))
        for i, cp in enumerate(self.comps):
            R = self.comp_rect(i)
            c.drawRect(R, paint((48, 46, 42), a))                                    # the empty floor, deep
            c.drawRect(skia.Rect.MakeLTRB(R.left(), R.top(), R.right(), R.top() + 60), paint(SH, 0.5 * a, blur=10))
            if cp.get("t") is not None:
                u = ease_out_cubic(ramp(t, cp["t"], 0.7))
                if u > 0:
                    draw_water(c, R, t, a * (0.35 + 0.65 * u), 500.0, (30.0, 20.0))
                    c.drawRect(R, paint((230, 250, 255), 0.35 * (1 - u) * a))
            for (j, th) in self.hatch:
                if j == i:
                    v = ramp(t, th, 0.4)
                    if v > 0:
                        c.save(); c.clipRect(R)
                        p_ = paint((236, 232, 220), 0.40 * v * a, stroke=20)
                        k = -R.height()
                        while k < R.width():
                            c.drawLine(R.left() + k, R.bottom(), R.left() + k + R.height(), R.top(), p_)
                            k += 110
                        c.restore()


class Channel(Item):
    """An open channel (a pipe opened along its top, seen from above) from (x0, y) to (x1, y), inner WIDTH = an amount
    (one scale per station); water flows along it from t (the front runs left -> right over dur), then keeps moving.
    band = (extra_width, t): a lighter band widening it to show a range (e.g. ₹3,000-4,000 crore). rim = wall px.
    Channel(x0, x1, y, width, t_in, t_flow, dur=0.8, band=None, rim=26)"""
    z = 28

    def __init__(self, x0, x1, y, width, t_in, t_flow, dur=0.8, band=None, rim=26, t_out=None, z=None, sfx=True, speed=320.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.wd, self.t_flow, self.dur, self.band, self.rim = x0, x1, y, width, t_flow, dur, band, rim
        self.speed = speed

    def bounds(self, res):
        hw = self.wd / 2 + (self.band[0] if self.band else 0) + self.rim + 200
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - hw, self.x1 + 200, self.y + hw)

    def cues(self):
        return [("slide", self.t_flow, 0.4, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        ex = self.band[0] if self.band else 0.0
        hw = self.wd / 2
        O = skia.Rect.MakeLTRB(self.x0, self.y - hw - ex - self.rim, self.x1, self.y + hw + self.rim)
        drop(c, O, 0.45 * a, 40, 18)
        c.drawRect(O, _vgrad(0, O.top(), 0, O.bottom(), [(196, 200, 200), (150, 156, 158), (110, 114, 116)], None, a))
        I = skia.Rect.MakeLTRB(self.x0 + self.rim, self.y - hw - ex, self.x1 - self.rim, self.y + hw)
        c.drawRect(I, paint((44, 46, 48), a))
        u = ease_in_out(ramp(t, self.t_flow, self.dur))
        if u > 0:
            W_ = skia.Rect.MakeLTRB(I.left(), self.y - hw, I.left() + I.width() * u, I.bottom())
            draw_water(c, W_, t, a, 420.0, (self.speed, 0.0))
            if self.band:
                v = ease_out_cubic(ramp(t, self.band[1], 0.6))
                if v > 0:
                    B_ = skia.Rect.MakeLTRB(I.left(), self.y - hw - ex * v, I.left() + I.width() * u, self.y - hw)
                    draw_water(c, B_, t, a * 0.45, 420.0, (self.speed, 0.0))
                    c.drawLine(B_.left(), B_.top(), B_.right(), B_.top(), paint((230, 250, 255), 0.6 * a, stroke=6, ))
        c.drawLine(O.left(), O.top() + 3, O.right(), O.top() + 3, paint((255, 250, 236), 0.5 * a, stroke=5))


class Buckets(Item):
    """THE UNIT: steel buckets seen from above in a grid (one bucket = a stated sum). values: count (fractional last
    bucket = a part-filled one: its water as a pie slice). Each bucket fills in order between t0 and t1 (water visible
    only when filled; empty buckets show their dark bottom). ghost = extra empty outlined buckets after the filled ones
    (a range's upper end, filled at ghost_t). Buckets(x, y, n, t_in, t0, t1, r=90, cols=10, gap=40, ghost=0, ghost_t=None)
    (x, y) = top-left bucket centre."""
    z = 32

    def __init__(self, x, y, n, t_in, t0, t1, r=90, cols=10, gap=40, ghost=0, ghost_t=None, t_out=None, z=None, sfx=True,
                 keys=()):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.t0, self.t1, self.r, self.cols, self.gap = x, y, n, t0, t1, r, cols, gap
        self.ghost, self.ghost_t = ghost, ghost_t
        self.keys = sorted(keys)                     # [(t, dx, dy)]: the whole group slides (eased) to these offsets

    def offset(self, t):
        k = [(-1e9, 0.0, 0.0)] + list(self.keys)
        for (t0, x0, y0), (t1, x1, y1) in zip(k, k[1:]):
            if t <= t1:
                u = ease_in_out((t - max(t0, t1 - 0.8)) / 0.8) if t > t1 - 0.8 else 0.0
                return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        return k[-1][1], k[-1][2]

    def cell(self, i):
        p = 2 * self.r + self.gap
        return self.x + (i % self.cols) * p, self.y + (i // self.cols) * p

    def size(self):
        tot = math.ceil(self.n + self.ghost)
        p = 2 * self.r + self.gap
        return min(tot, self.cols) * p - self.gap, math.ceil(tot / self.cols) * p - self.gap

    def bounds(self, res):
        w, h = self.size()
        xs = [0.0] + [k[1] for k in self.keys]; ys = [0.0] + [k[2] for k in self.keys]
        return skia.Rect.MakeLTRB(self.x - self.r - 200 + min(xs), self.y - self.r - 200 + min(ys),
                                  self.x + w + 200 + max(xs), self.y + h + 200 + max(ys))

    def cues(self):
        out = [("tick", self.t0, 0.3, {"dur": max(0.2, self.t1 - self.t0)})] if self.sfx else []
        return out + ([("slide", k[0] - 0.8, 0.3, {}) for k in self.keys] if self.sfx else [])

    def _bucket(self, c, x, y, a, fill, ghost=False, t=0.0, pale_rest=0.0):
        r = self.r
        if ghost:
            p = paint(CREAM, 0.6 * a, stroke=8); p.setPathEffect(skia.DashPathEffect.Make([30, 22], 0))
            c.drawCircle(x, y, r, p)
            return
        c.drawCircle(x + 22 * SH_DX, y + 22 * SH_DY, r * 1.04, paint(SH, 0.45 * a, blur=10))
        c.drawCircle(x, y, r, _vgrad(x - r, y - r, x + r, y + r, [(226, 230, 230), (140, 146, 148)], None, a))
        c.drawCircle(x, y, r * 0.84, paint((60, 64, 66), a))
        if fill > 0:
            pth = skia.Path()
            if fill >= 0.999:
                pth.addCircle(x, y, r * 0.82)
            else:
                pth.moveTo(x, y); pth.arcTo(skia.Rect.MakeXYWH(x - r * 0.82, y - r * 0.82, r * 1.64, r * 1.64), -90, 360 * fill, False)
                pth.close()
            draw_water(c, pth, t, a, 260.0, (20.0, 12.0))
        if pale_rest > 0 and fill < 0.999:                      # the rest of a part-filled bucket, pale (a range's top)
            pth = skia.Path(); pth.moveTo(x, y)
            pth.arcTo(skia.Rect.MakeXYWH(x - r * 0.82, y - r * 0.82, r * 1.64, r * 1.64), -90 + 360 * fill, 360 * pale_rest, False)
            pth.close()
            draw_water(c, pth, t, a * 0.45, 260.0, (20.0, 12.0))
        c.drawArc(skia.Rect.MakeXYWH(x - r * 1.12, y - r * 1.12, r * 2.24, r * 2.24), 200, 140, False, paint((90, 94, 96), a, stroke=7))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        ox, oy = self.offset(t)
        c.save(); c.translate(ox, oy)
        full = int(math.floor(self.n + 1e-9))
        frac = self.n - full
        nb = full + (1 if frac > 1e-6 else 0)
        g_on = self.ghost_t is not None and t >= self.ghost_t
        ghost_left = self.ghost
        for i in range(nb):
            x, y = self.cell(i)
            ti = self.t0 + (self.t1 - self.t0) * (i / max(1, nb - 1)) if nb > 1 else self.t0
            part = i == nb - 1 and frac > 1e-6
            f = (frac if part else 1.0) if t >= ti else 0.0
            rest = 0.0
            if part and ghost_left > 0:
                rest = min(1.0 - frac, ghost_left)
                ghost_left -= rest
            self._bucket(c, x, y, a, f, t=t, pale_rest=rest if (g_on and f > 0) else 0.0)
        for j in range(int(round(ghost_left))):
            x, y = self.cell(nb + j)
            g = self.ghost_t is not None and t >= self.ghost_t
            self._bucket(c, x, y, a, 0.0, ghost=True, t=t) if not g else self._bucket(c, x, y, a * 0.6, 1.0, t=t)
        c.restore()


class StrongBox(Item):
    """A steel securities box seen from above (a riveted lid, a hasp and padlock, a stencilled label) that moves along
    keys [(t, x, y)] (eased). StrongBox(keys, t_in, w=900, h=600, label='GOVT SECURITIES')"""
    z = 36

    def __init__(self, keys, t_in, w=900, h=600, label="", t_out=None, z=None, sfx=True, empty_t=None):
        super().__init__(t_in, t_out, z, sfx)
        self.keys, self.w, self.h, self.label, self.empty_t = sorted(keys), w, h, label, empty_t

    def at(self, t):
        k = self.keys
        if t <= k[0][0]:
            return k[0][1:]
        for (t0, x0, y0), (t1, x1, y1) in zip(k, k[1:]):
            if t <= t1:
                u = ease_in_out((t - t0) / max(1e-6, t1 - t0))
                return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        return k[-1][1:]

    def bounds(self, res):
        xs = [k[1] for k in self.keys]; ys = [k[2] for k in self.keys]
        return skia.Rect.MakeLTRB(min(xs) - self.w, min(ys) - self.h, max(xs) + self.w, max(ys) + self.h)

    def cues(self):
        return [("slide", k[0], 0.35, {}) for k in self.keys[1:]] if self.sfx else []

    def texts_for_check(self, res, t=0.0):
        x, y = self.at(t)
        return [(self.label, self.h * 0.16, "sten", (x, y + self.h * 0.30))] if self.label else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y = self.at(t)
        R = skia.Rect.MakeXYWH(x - self.w / 2, y - self.h / 2, self.w, self.h)
        drop(c, R, 0.5 * a, 50, 22)
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(150, 158, 156), (98, 106, 106)], None, a))
        c.drawRect(R.makeInset(40, 40), paint((70, 76, 76), 0.7 * a, stroke=8))
        for (fx, fy) in ((0.06, 0.08), (0.94, 0.08), (0.06, 0.92), (0.94, 0.92)):
            c.drawCircle(R.left() + R.width() * fx, R.top() + R.height() * fy, 14, paint((200, 204, 200), a))
        # hasp and padlock at the front edge
        c.drawRect(skia.Rect.MakeXYWH(x - 50, R.bottom() - 70, 100, 110), paint((60, 62, 60), a))
        c.drawRoundRect(skia.Rect.MakeXYWH(x - 70, R.bottom() + 10, 140, 120), 20, 20, paint(BRASS, a))
        if self.label:
            sz = min(self.h * 0.16, kit.fit(res, self.label, self.w * 0.82, "sten", 0.04))
            draw_text(c, res, self.label, x, y + sz * 0.34, sz, "sten", (226, 230, 226), 0.9 * a, 0.04, "center")


class DayStrip(Item):
    """A painted strip of n day ticks (a fortnight) between x0 and x1 at y; the ticks fill in blue one by one from t0 to
    t1. DayStrip(x0, x1, y, n, t_in, t0, t1)"""
    z = 30

    def __init__(self, x0, x1, y, n, t_in, t0, t1, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.n, self.t0, self.t1 = x0, x1, y, n, t0, t1

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - 200, self.x1 + 100, self.y + 200)

    def cues(self):
        return [("tick", self.t0, 0.25, {"dur": self.t1 - self.t0})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        w = (self.x1 - self.x0) / self.n
        k = int(self.n * ramp(t, self.t0, self.t1 - self.t0) + 1e-6) if t >= self.t0 else 0
        for i in range(self.n):
            R = skia.Rect.MakeXYWH(self.x0 + i * w + 10, self.y - 50, w - 20, 100)
            c.drawRect(R, paint(CREAM, 0.55 * a, stroke=6))
            if i < k:
                c.drawRect(R.makeInset(10, 10), paint(ACCENT_LT, 0.9 * a))


class RecPage(Item):
    """A typed RECREATION page (Courier Prime on off-white paper): a header (the report and date), grey rows standing in
    for the rest of the page (never filler words), the real sentences in `lines` (wrapped by the caller) from row `at`,
    each highlighted in pale blue at its time (hi = [(line_index, t)]). footer = RECREATION + source. (x, y) = centre.
    RecPage(x, y, w, h, t_in, lines, size=74, header='', footer='', hi=(), at=2, rows=12, rot=0)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, lines, size=74, header="", footer="", hi=(), at=2, rows=12, rot=0.0,
                 lead=1.55, hsize=62, t_out=None, z=None, sfx=True, hi_dur=0.45):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.size = x, y, w, h, list(lines), size
        self.header, self.footer, self.hi, self.at, self.rows, self.rot = header, footer, list(hi), at, rows, rot
        self.lead, self.hs, self.hi_dur = lead, hsize, hi_dur

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - m, self.y - m, 2 * m, 2 * m)

    def cues(self):
        return [("pencil", t, 0.3, {}) for (_, t) in self.hi] if self.sfx else []

    def _L(self):
        return -self.w / 2 + self.w * 0.08

    def row_y(self, i):
        return -self.h / 2 + self.hs * 3.4 + i * self.lead * self.size

    def texts_for_check(self, res, t=None):
        out, L = [], self._L()
        if self.header:
            w = kit.text_width(res, self.header, self.hs, "monob", 0.0)
            out.append((self.header, self.hs, "monob", (self.x + L + w / 2, self.y - self.h / 2 + self.hs * 1.9)))
        for i, s in enumerate(self.lines):
            w = kit.text_width(res, s, self.size, "mono", 0.0)
            out.append((s, self.size, "mono", (self.x + L + w / 2, self.y + self.row_y(self.at + i))))
        if self.footer:
            w = kit.text_width(res, self.footer, self.hs, "cond", 0.04)
            out.append((self.footer, self.hs, "cond", (self.x + L + w / 2, self.y + self.h / 2 - self.hs * 0.9)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        drop(c, R, 0.45 * a, 50, 26)
        c.drawRect(R, paint(PAPER, a))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 250, 236, 0.10), (60, 50, 30, 0.08)], None, a))
        c.drawRect(R, paint((160, 150, 130), 0.5 * a, stroke=4))
        L = self._L()
        Rr = self.w / 2 - self.w * 0.08
        if self.header:
            draw_text(c, res, self.header, L, -self.h / 2 + self.hs * 1.9, self.hs, "monob", INK, a, 0.0, "left")
            c.drawLine(L, -self.h / 2 + self.hs * 2.5, Rr, -self.h / 2 + self.hs * 2.5, paint(MUTE, 0.5 * a, stroke=4))
        his = {}
        for (i, th) in self.hi:
            his.setdefault(i, th)
        typed = set(range(self.at, self.at + len(self.lines)))
        for r in range(self.rows):
            yb = self.row_y(r)
            if yb > self.h / 2 - self.hs * 2.0:
                break
            if r in typed:
                i = r - self.at
                s = self.lines[i]
                if i in his:
                    u = ease_in_out(ramp(t, his[i], self.hi_dur))
                    if u > 0:
                        wl = kit.text_width(res, s.rstrip(), self.size, "mono", 0.0)
                        c.drawRect(skia.Rect.MakeLTRB(L - 12, yb - self.size * 0.80, L - 12 + (wl + 24) * u, yb + self.size * 0.26),
                                   paint(HILITE, 0.95 * a))
                draw_text(c, res, s, L, yb, self.size, "mono", INK, a, 0.0, "left")
            else:
                ln = (Rr - L) * (0.55 + 0.4 * _hash(r * 7.3 + self.w))
                c.drawRect(skia.Rect.MakeLTRB(L, yb - self.size * 0.44, L + ln, yb - self.size * 0.16), paint((196, 190, 176), 0.85 * a))
        if self.footer:
            draw_text(c, res, self.footer, L, self.h / 2 - self.hs * 0.9, self.hs, "cond", MUTE, a, 0.04, "left")
        c.restore()
