"""L044_nirma: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE SALT WORKS AT NOON. A Gujarat salt works and soda-ash yard seen from STRAIGHT ABOVE at hot noon: six long
drained crystalliser PANS of white salt crust (the crust cracked into a polygon net; fine crystal glints), one pan row per
chapter (rows go DOWN; odd rows run left -> right, even rows right -> left), edged by raked clay BUNDS. Between the rows a
BRINE CANAL (grey-green water between two bunds) runs under the burned captions. At each row's end a plank FOOTBRIDGE crosses
the canal beside a diesel BRINE PUMP on a brick plinth (the turn between chapters crosses it). Between the stations: conical
heaps of white salt with short noon shadows, wooden salt rakes, woven bamboo baskets, two plain steel drums, a wheelbarrow, a
heap under a tarpaulin. At each row's start a white enamel TIN BOARD (J: the chapter's numeral, title and sub, painted; the
numeral turns rose as its chapter starts); at each row's end another tin board (U: the chapter's payoff, painted on line by
line as the chapter closes).
THE UNITS: 1 POUCH = 1 KILO (every price in the film is for one kilo; stencilled in 1A) and, for stages 2-4, 1 PAN = ₹100 CRORE
OF SALES A YEAR (a grid of small pans). Prices are teak TROUGHS filled with white powder on ONE linear axis per chart. Drawn
packs are GENERIC: a plain clear plastic pouch, a plain white carton, a plain white pouch, each with a typed manila tag only (no
livery, no logo, no girl, no swirl, no wheel). ONE accent: BRINE ROSE (196, 38, 96): the key figure, the mark, the lit numeral,
the painted question. Type is dark bitumen ink painted on the salt.

Fonts (fonts/<role>.ttf, see fonts/LICENSES.txt; all SIL OFL 1.1): fig / head = Cambay Bold (hero figures, headings; caps
0.688; ₹ × · – ÷ ≈ ½; NO →), cond / condb / label / labelm / hand = Jaldi Regular / Bold (labels, notes, typed tags; caps 0.607;
₹ × · – → ÷ ≈ ½), serif / serifb = Sahitya Regular / Bold (RECREATION cards; caps 0.637; NO →), display = Biryani Black (board
numerals, the painted question; caps 0.758; ₹ · – ÷ ≈ ½; NO × and NO →).

Written for L044 (stage 1):
    salt_tex / clay_tex / brine_tex / teak_tex / tin_tex / powder_tex   periodic textures (numpy + an offscreen skia surface,
                  built once a process; tiled with drawImageRect, never a shader)
    SaltWorksBoard the whole world (pans, bunds, canals, footbridges and pumps, station zones, props, J / U tin boards, the legend);
                  far away one cached image; base(c, res, rect, t) redraws the plain board (Veil, BoardBand)
    NoonLight     hot noon: a faint warm wash and a slow drift of heat shimmer over the salt (alive from frame 0)
    Trough        a teak trough lying on the salt (a bar on ONE linear ₹ axis): white powder fills it, keyed in time
                  (fill=[(t, value)]); a falling stream of powder while it rises; top_y(v)
    Pack          a plain pack from above: kind 'pouch' (clear plastic, white powder inside, a heat seal), 'carton' (plain white),
                  'white' (a plain white pouch); a typed manila tag; tilt=[(t, deg)] tips it to pour; lit rims it rose
    Copies        a ratio made visible: dashed copies of one bar's height stacked along another
    PowderHeap    a cone of white powder / salt from above (light, shadow, a short noon shadow); grows at grow_t
    TinPlate      a white enamel tin plate (rolled dark edge, four bolts) with painted lines, pale before lit; rose underlines
    SprayTower    a generic spray-drying tower drawn as a painted diagram on a tin sheet: slurry sprays in, powder falls out
    MixingPan     a generic wide steel mixing pan from above: a wooden paddle turns, the powder heap rises; plain pouches stacked
    Stencil       rose stencil paint on the salt (a tin plate lifts away)
    PayoffBoard   the U board's painted lines, one by one, as the chapter closes
    NumeralLit    the J board's numeral turns rose as its chapter starts
    Inlay         painted type on the salt (ghost before lit for labels without figures)
    Tag           a typed manila tag tied with twine (a source / a price) lying on the salt
Restyled from L043 / L042: LitTxt, RecCard (paper, Sahitya), Rule, Arrow, Bracket, Ring, Ping, wrap_words, BoardBand, Veil,
    Flash, type_fade, Disclaimer.
All in world px, with t_in / t_out and bounds(). Later stages: add new reusable items at the END (a line in this docstring).
"""
import math
import pathlib

import numpy as np
import skia
from engine import SAMPLING, Item, clamp, color, ease_in_out, ease_out_back, ease_out_cubic, paint, ramp
from engine import draw_text as _engine_draw_text

import kit

HERE = pathlib.Path(__file__).resolve().parent
_TYPE_A = [1.0]                   # the finale's type fade (type_fade): 1.0 = unchanged


def draw_text(c, res, text, x, y, size, font="cond", rgb=(40, 36, 40), a=1.0, track=0.0, align="left"):
    if _TYPE_A[0] != 1.0:
        a = a * _TYPE_A[0]
    if res is None or a <= 0.001:
        return 0
    return _engine_draw_text(c, res, text, x, y, size, font, rgb, a, track, align)


# ====================================================================== palette (a salt works at hot noon)
BG = (186, 170, 146)              # the dry earth beyond the works
SALT = (238, 236, 229)            # the pan floor: white salt crust
SALT_DK = (206, 201, 190)         # crust ridges / shade
SALT_HI = (252, 251, 247)
CLAY = (170, 134, 96)             # raked clay bunds
CLAY_DK = (128, 98, 68)
CLAY_LT = (196, 164, 124)
BRINE = (96, 124, 118)            # canal brine (grey-green)
BRINE_DK = (62, 86, 82)
BRINE_LT = (150, 176, 166)
TEAK = (128, 86, 52)              # troughs, planks, frames
TEAK_DK = (84, 56, 34)
TEAK_LT = (170, 122, 78)
BRICK = (168, 86, 60)
STEEL = (150, 156, 160)
STEEL_DK = (92, 98, 104)
TIN = (236, 236, 232)             # white enamel tin boards
TIN_EDGE = (52, 56, 62)
KRAFT = (204, 170, 118)
CARD = (232, 214, 170)            # manila tags
CARD_SH = (190, 168, 124)
PAPER = (251, 248, 240)           # RECREATION cards
POWDER = (250, 250, 247)          # white powder
POWDER_SH = (210, 210, 204)
INK = (38, 36, 40)                # painted type (bitumen black)
MUTE = (100, 92, 86)              # notes
FINK = INK                        # (kit alias: the film's main type colour)
FMUTE = MUTE
GHOST = (190, 184, 174)           # an unlit painted label (laid out, not readable)
ACC = (196, 38, 96)               # THE accent: BRINE ROSE (the key figure, the mark, the lit numeral, the painted question)
ACC_LT = (226, 96, 142)           # the accent as a fill
ACC_DK = (150, 22, 70)            # the accent as type on cream paper
ON_ACC = (255, 244, 248)          # type on a rose block
HILITE = (248, 206, 222)          # a pale rose marker band on paper (dark type on top)
GRAIN = (112, 124, 60)            # (kit alias 'good': an olive note colour, rarely used)
JUTE = KRAFT                      # (kit alias)
SH = (60, 44, 28)                 # shadow colour (warm)
SH_DX, SH_DY = 0.35, 0.50         # the sun almost overhead, a touch south-east: short shadows down and right

# ====================================================================== geometry (world px; a 16:9 frame at zoom z = 3840/z x 2160/z)
NROW, NCOL = 6, 6                  # six pan rows (chapters), six stations per row
RY = 3000.0                        # row pitch (rows go DOWN: one pan row per chapter)
CX = 5400.0                        # station pitch along a row
SW_W, SW_H = 3660.0, 1580.0        # a station's content box: x +- 1830, y - 800 .. y + 780
RUN_Y0, RUN_Y1 = -1150.0, 960.0    # a pan row's salt floor, relative to its row's y (canals above and below)
BAY_Y = 1405.0                     # the middle of the canal under row ch (the turn crosses the footbridge there)
PLATE_W, PLATE_H = 3600.0, 1500.0  # the J / U tin boards
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the end bays: -5400 and 32,400
RUN_X0, RUN_X1 = X_LEFT - 2700.0, X_RIGHT + 2700.0     # where each pan row starts and ends
CROSS_W = 2600.0                   # the footbridge zone at a row's end
EXTENT = (RUN_X0 - 1500.0, RUN_Y0 - 1300.0, RUN_X1 + 1500.0, (NROW - 1) * RY + BAY_Y + 1400.0)
_TEX = {}


def row_y(ch):
    return (ch - 1) * RY


def wood_y(ch):
    """the middle of the canal under row ch (the turn crosses it; named as in L040-L043's scaffold)"""
    return row_y(ch) + BAY_Y


# ====================================================================== helpers (from L040-L043)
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
    u = clamp(u)
    return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))


def _rect_hit(a, b):
    return a.left() < b.right() and b.left() < a.right() and a.top() < b.bottom() and b.top() < a.bottom()


def _vgrad(x0, y0, x1, y1, stops, pos=None, a=1.0):
    cols = [color(s[:3], s[3] * a) if len(s) == 4 else color(s, a) for s in stops]
    g = skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], cols, pos)
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    return p


def _rgrad(x, y, r, stops, pos=None, a=1.0):
    cols = [color(s[:3], s[3] * a) if len(s) == 4 else color(s, a) for s in stops]
    g = skia.GradientShader.MakeRadial(skia.Point(x, y), max(1e-3, r), cols, pos)
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    return p


def drop(c, R, a=0.30, d=30, blur=18, rr=None):
    """a soft, short noon shadow of a rect (or round rect radius rr) thrown down and right"""
    Q = R.makeOffset(d * SH_DX, d * SH_DY)
    if rr:
        c.drawRRect(skia.RRect.MakeRectXY(Q, rr, rr), paint(SH, a, blur=blur))
    else:
        c.drawRect(Q, paint(SH, a, blur=blur))


def _keyed(keys, t, ease=True):
    """value at t from keys [(t, v)], eased between keys; before the first / after the last: clamped"""
    if not keys:
        return 0.0
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t0 <= t < t1:
            u = (t - t0) / max(1e-6, t1 - t0)
            u = ease_in_out(u) if ease else u
            return v0 + (v1 - v0) * u
    return keys[-1][1]


def _rising(keys, t):
    return any(t0 <= t < t1 and v1 > v0 + 1e-9 for (t0, v0), (t1, v1) in zip(keys, keys[1:]))


def _surface_img(n, draw_fn, m=None):
    """render draw_fn(canvas) into an n x m raster and return the RGBA array (for periodic textures)"""
    m = m or n
    surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(n, m, skia.ColorType.kRGBA_8888_ColorType,
                                                       skia.AlphaType.kUnpremul_AlphaType))
    with surf as cc:
        cc.clear(skia.Color(0, 0, 0, 0))
        draw_fn(cc)
    return np.asarray(surf.makeImageSnapshot().toarray()).copy()


# ====================================================================== textures

def salt_tex():
    """the pan floor: white salt crust cracked into a net of polygons (raised ridges with a soft shade on their lower right),
    faint beige mottling where the brine dried last, fine crystal glints; periodic 1200 x 900 px"""
    if "salt" in _TEX:
        return _TEX["salt"]
    from scipy.spatial import cKDTree
    n, m = 1200, 900
    rng = np.random.default_rng(701)
    npts = 46
    pts = np.c_[rng.uniform(0, n, npts), rng.uniform(0, m, npts)]
    allp = np.concatenate([pts + [dx * n, dy * m] for dx in (-1, 0, 1) for dy in (-1, 0, 1)])
    tree = cKDTree(allp)
    yy, xx = np.mgrid[0:m, 0:n]
    wob = _periodic_noise(n, 14, 702, m) * 7.0
    q = np.c_[(xx + wob).ravel(), (yy - wob).ravel()]
    d, _ = tree.query(q, k=2)
    edge = (d[:, 1] - d[:, 0]).reshape(m, n)
    ridge = np.clip(1 - edge / 9.0, 0, 1) ** 1.6
    # the ridge's shaded side (lower right) and lit side: offset the ridge map
    shade = np.roll(np.roll(ridge, 4, axis=0), 3, axis=1)
    lo = _periodic_noise(n, 90, 703, m)
    md = _periodic_noise(n, 10, 704, m)
    hi = _periodic_noise(n, 0.9, 705, m)
    base = np.array(SALT, np.float32)
    arr = np.zeros((m, n, 4), np.uint8)
    beige = np.array((226, 214, 192), np.float32)
    mott = np.clip(lo * 0.5 + 0.2, 0, 1) * 0.35
    # each crust plate its own faint tone (the plates read as plates); the ridges raised white with a shade on their far side
    _, idx = tree.query(q, k=1)
    plate = ((idx.reshape(m, n) % npts) * 7919 % 97) / 97.0 - 0.5
    for i in range(3):
        v = base[i] * (1 - mott) + beige[i] * mott
        v = v * (1 + 0.020 * plate + 0.012 * md + 0.020 * hi) - 46 * shade * (1 - ridge) + 14 * ridge
        arr[..., i] = np.clip(v, 0, 255).astype(np.uint8)
    glint = hi > 2.9
    for i in range(3):
        arr[..., i] = np.where(glint, 255, arr[..., i]).astype(np.uint8)
    arr[..., 3] = 255
    _TEX["salt"] = _rgba_img(arr)
    return _TEX["salt"]


def clay_tex():
    """a raked clay bund: warm brown earth with parallel rake furrows along x, grit and salt crumbs; periodic 600 x 240 px"""
    if "clay" in _TEX:
        return _TEX["clay"]
    n, m = 600, 240
    yy, xx = np.mgrid[0:m, 0:n]
    lo = _periodic_noise(n, 30, 711, m)
    hi = _periodic_noise(n, 1.0, 712, m)
    fur = np.sin(2 * np.pi * (yy / 34.0 + 0.6 * _periodic_noise(n, 22, 713, m)))
    md = _periodic_noise(n, 6, 714, m)
    clod = np.clip(_periodic_noise(n, 3, 715, m) - 1.2, 0, None)             # clods with a lit top and a dark underside
    v = 1 + 0.12 * lo + 0.10 * md + 0.09 * hi + 0.025 * fur + 0.10 * clod - 0.10 * np.roll(np.roll(clod, 5, 0), 4, 1)
    crumbs = hi > 2.5
    arr = np.zeros((m, n, 4), np.uint8)
    for i in range(3):
        c_ = np.clip(CLAY[i] * v, 0, 255)
        arr[..., i] = np.where(crumbs, 232, c_).astype(np.uint8)
    arr[..., 3] = 255
    _TEX["clay"] = _rgba_img(arr)
    return _TEX["clay"]


def brine_tex():
    """canal brine from above: grey-green water with soft wind ripples and a few salt-foam specks; periodic 800 x 400 px"""
    if "brine" in _TEX:
        return _TEX["brine"]
    n, m = 800, 400
    yy, xx = np.mgrid[0:m, 0:n]
    lo = _periodic_noise(n, 40, 721, m)
    rip = np.sin(2 * np.pi * (xx / 80.0 + yy / 26.0 + 0.6 * _periodic_noise(n, 25, 722, m)))
    hi = _periodic_noise(n, 1.2, 723, m)
    v = 1 + 0.08 * lo + 0.05 * rip
    arr = np.zeros((m, n, 4), np.uint8)
    for i in range(3):
        c_ = np.clip(BRINE[i] * v + 30 * np.clip(rip - 0.85, 0, 1), 0, 255)
        arr[..., i] = np.where(hi > 2.8, 214, c_).astype(np.uint8)
    arr[..., 3] = 255
    _TEX["brine"] = _rgba_img(arr)
    return _TEX["brine"]


def teak_tex():
    """weathered teak planks along x with grain lines; periodic 600 x 300 px"""
    if "teak" in _TEX:
        return _TEX["teak"]
    n, m = 600, 300
    yy, xx = np.mgrid[0:m, 0:n]
    lo = _periodic_noise(n, 20, 731, m)
    st = _periodic_noise(n, 1.2, 732, m)
    streak = np.sin(2 * np.pi * (yy / 9.0 + 0.4 * _periodic_noise(n, 30, 733, m)))
    plank = (yy // 100) % 3
    tone = np.array([0.0, 0.08, -0.06])[plank]
    v = 1 + tone + 0.08 * lo + 0.05 * st + 0.05 * streak
    gap = (yy % 100) < 5
    v = np.where(gap, 0.55, v)
    arr = np.zeros((m, n, 4), np.uint8)
    for i in range(3):
        arr[..., i] = np.clip(TEAK[i] * v, 0, 255).astype(np.uint8)
    arr[..., 3] = 255
    _TEX["teak"] = _rgba_img(arr)
    return _TEX["teak"]


def powder_tex():
    """white washing powder in bulk: fine granules, faint shade; periodic 256 px"""
    if "powder" in _TEX:
        return _TEX["powder"]
    n = 256
    hi = _periodic_noise(n, 0.7, 741)
    md = _periodic_noise(n, 3.0, 742)
    arr = np.zeros((n, n, 4), np.uint8)
    for i in range(3):
        arr[..., i] = np.clip(POWDER[i] * (1 + 0.03 * hi + 0.02 * md) - 8 * np.clip(-hi - 1.2, 0, 2), 0, 255).astype(np.uint8)
    arr[..., 3] = 255
    _TEX["powder"] = _rgba_img(arr)
    return _TEX["powder"]


def tin_tex():
    """white enamel on tin: a faint orange-peel speckle and a few chips; periodic 512 px"""
    if "tin" in _TEX:
        return _TEX["tin"]
    n = 512
    md = _periodic_noise(n, 4, 751)
    hi = _periodic_noise(n, 0.8, 752)
    lo = _periodic_noise(n, 60, 753)
    arr = np.zeros((n, n, 4), np.uint8)
    chip = (hi > 3.1)
    for i in range(3):
        v = TIN[i] * (1 + 0.010 * md + 0.008 * hi + 0.015 * lo)
        arr[..., i] = np.where(chip, (110, 96, 84)[i], np.clip(v, 0, 255)).astype(np.uint8)
    arr[..., 3] = 255
    _TEX["tin"] = _rgba_img(arr)
    return _TEX["tin"]


def _fill_tex(c, R, img, tile, a=1.0, off=None):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(clamp(a))
    _tile(c, img, R, tile, p, off=off or (R.left(), R.top()))


# ====================================================================== small drawn things

def draw_heap(c, x, y, r, a=1.0, k=1.0, rgb=SALT_HI, tex=None):
    """a cone of white salt / powder from above: lit upper-left, shaded lower-right, a short noon shadow, the peak"""
    if a <= 0 or r <= 1:
        return
    c.drawOval(skia.Rect.MakeXYWH(x - r + r * 0.10, y - r + r * 0.16, 2 * r * 1.02, 2 * r * 1.0), paint(SH, 0.36 * a, blur=r * 0.10))
    path = skia.Path.Circle(x, y, r)
    c.drawPath(path, paint(rgb, a))
    if k > 0.05:
        c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
        _fill_tex(c, skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), tex or powder_tex(), 300.0, a, off=(x, y))
        c.restore()
    c.drawPath(path, _rgrad(x - r * 0.35, y - r * 0.35, r * 1.35, [(255, 255, 255, 0.40 * a), (255, 255, 255, 0.0),
                                                                    (120, 104, 84, 0.42 * a)], [0.0, 0.45, 1.0]))
    # ridges running down from the peak
    if k > 0.05:
        for j in range(9):
            th = j * 0.70 + 0.3
            c.drawLine(x, y, x + math.cos(th) * r * 0.92, y + math.sin(th) * r * 0.92,
                       paint((150, 140, 124), 0.18 * a, stroke=max(2.0, r * 0.02)))
    c.drawCircle(x - r * 0.04, y - r * 0.04, r * 0.06, paint((255, 255, 255), 0.9 * a))


def draw_pack(c, res, x, y, w, h, kind="pouch", a=1.0, rot=0.0, lit=0.0, k=1.0, tag=(), tag_size=64, fill=1.0, tag_a=1.0):
    """A plain pack from above, centred on (x, y), w x h. kind: 'pouch' (clear plastic with white powder inside and a crimped heat
    seal at the top), 'white' (a plain white pouch), 'carton' (a plain white box, its flaps closed), 'kraft' (a plain kraft bag).
    tag = typed lines on a small manila tag stapled to it. No livery, no logo, no picture: generic only (CARE)."""
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.rotate(rot)
    R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
    drop(c, R, 0.34 * a, max(w, h) * 0.10, max(4.0, w * 0.05), rr=w * 0.06)
    if kind == "carton":
        c.drawRect(R, paint((244, 243, 238), a))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.35), (0, 0, 0, 0.0), (90, 80, 70, 0.20)], None, a))
        c.drawLine(R.left(), R.top() + h * 0.18, R.right(), R.top() + h * 0.18, paint((176, 172, 164), a, stroke=max(2.0, w * 0.012)))
        c.drawLine(0, R.top(), 0, R.top() + h * 0.18, paint((176, 172, 164), a, stroke=max(2.0, w * 0.010)))
        c.drawRect(R, paint((150, 146, 138), a, stroke=max(2.0, w * 0.012)))
    else:
        pth = skia.Path()
        b = w * 0.05
        pth.moveTo(R.left() + b, R.top() + h * 0.10)
        pth.lineTo(R.right() - b, R.top() + h * 0.10)
        pth.cubicTo(R.right() + b * 0.6, R.top() + h * 0.40, R.right() + b * 0.6, R.bottom() - h * 0.25, R.right() - b * 0.4, R.bottom())
        pth.lineTo(R.left() + b * 0.4, R.bottom())
        pth.cubicTo(R.left() - b * 0.6, R.bottom() - h * 0.25, R.left() - b * 0.6, R.top() + h * 0.40, R.left() + b, R.top() + h * 0.10)
        pth.close()
        if kind == "pouch":           # clear plastic: white powder visible inside, a glossy sheen, the empty top
            c.drawPath(pth, paint((226, 230, 232), 0.55 * a))
            P = skia.Rect.MakeLTRB(R.left() + b * 1.2, R.top() + h * (0.40 - 0.26 * fill), R.right() - b * 1.2, R.bottom() - b * 0.6)
            c.save(); c.clipPath(pth, skia.ClipOp.kIntersect, True)
            c.drawRoundRect(P, w * 0.10, w * 0.10, paint(POWDER, 0.98 * a))
            if k > 0.05:
                _fill_tex(c, P, powder_tex(), 160.0, 0.9 * a)
            c.drawRect(R, _vgrad(R.left(), 0, R.right(), 0, [(255, 255, 255, 0.0), (255, 255, 255, 0.55), (255, 255, 255, 0.0),
                                                             (255, 255, 255, 0.25)], [0.0, 0.25, 0.5, 0.85], a))
            c.restore()
            c.drawPath(pth, paint((160, 170, 176), 0.9 * a, stroke=max(2.0, w * 0.012)))
        else:
            base = (246, 245, 241) if kind == "white" else KRAFT
            c.drawPath(pth, paint(base, a))
            c.drawPath(pth, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.30), (0, 0, 0, 0.0), (80, 60, 40, 0.22)], None, a))
            c.drawPath(pth, paint((150, 140, 128) if kind == "white" else (140, 106, 64), a, stroke=max(2.0, w * 0.012)))
        # the crimped heat seal across the top
        sy = R.top() + h * 0.05
        c.drawRect(skia.Rect.MakeLTRB(R.left() + b * 0.5, R.top(), R.right() - b * 0.5, R.top() + h * 0.10),
                   paint((236, 236, 232) if kind != "kraft" else KRAFT, a))
        if k > 0.05:
            nn = max(6, int(w / 18))
            for i in range(nn):
                xx = R.left() + b + (w - 2 * b) * (i + 0.5) / nn
                c.drawLine(xx, R.top() + h * 0.01, xx, R.top() + h * 0.09, paint((150, 150, 146), 0.7 * a, stroke=max(1.0, w * 0.006)))
    if lit > 0:
        c.drawRect(R.makeOutset(w * 0.05, w * 0.05), paint(ACC, a * lit, stroke=max(3.0, w * 0.025)))
    if tag and res is not None:
        tw_ = max([w * 0.80] + [kit.text_width(res, s_, tag_size, "condb", 0.03) + tag_size * 0.9 for s_ in tag])
        T = skia.Rect.MakeXYWH(-tw_ / 2, -h * 0.02, tw_, tag_size * (0.55 + 1.15 * len(tag)))
        drop(c, T, 0.25 * a * tag_a, 10, 6)
        c.drawRect(T, paint(CARD, a * tag_a))
        c.drawRect(T.makeInset(6, 6), paint(CARD_SH, 0.8 * a * tag_a, stroke=2))
        c.drawRect(skia.Rect.MakeXYWH(-w * 0.06, T.top() - 8, w * 0.12, 16), paint((130, 130, 134), 0.9 * a * tag_a))   # a staple
        for i, s in enumerate(tag):
            draw_text(c, res, s, 0, T.top() + tag_size * (1.05 + 1.15 * i), tag_size, "condb", INK, a * tag_a, 0.03, "center")
    c.restore()


# ====================================================================== the world

class SaltWorksBoard(Item):
    """THE SALT WORKS AT NOON, the whole world (see the module docstring).
    SaltWorksBoard(stations=[(x, y, code)], ulabels=[(x, y, code)], jlabels=[(x, y, numeral, title, sub, code)],
                   extent=EXTENT, legend=(...)). base(c, res, rect, t) draws the plain board inside rect."""
    z = -90

    def __init__(self, stations, ulabels, jlabels, extent=EXTENT, legend=()):
        super().__init__(-1.0, None, None, False)
        self.stations, self.ulabels, self.jlabels, self.legend = stations, ulabels, jlabels, legend
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.legend_rect = skia.Rect.MakeXYWH(RUN_X0 + 300, row_y(NROW) - 380, 7000, 760)
        self.props = []
        for ch in range(1, NROW + 1):
            y = row_y(ch)
            for p in range(-1, NCOL):
                self.props.append(((p + 0.5) * CX, y - 60, _hash(ch * 13.1 + p * 3.7), _hash(p * 9.3 + ch * 1.7), ch, p))

    def bounds(self, res):
        return self.rect

    def base(self, c, res, rect, t, shadow=True):
        c.drawRect(rect, paint(BG, 1.0))
        self._paint(c, res, rect, t)

    def draw(self, c, res, t):
        self._paint(c, res, res.view.makeOutset(400, 400), t)

    def _paint(self, c, res, rect0, t):
        rect = skia.Rect.MakeLTRB(max(rect0.left(), self.rect.left()), max(rect0.top(), self.rect.top()),
                                  min(rect0.right(), self.rect.right()), min(rect0.bottom(), self.rect.bottom()))
        if rect.width() <= 0 or rect.height() <= 0:
            return
        sc = abs(c.getTotalMatrix().getScaleX()) + abs(c.getTotalMatrix().getSkewX())
        if sc > 0.09:
            self._static(c, res, rect, sc)
        else:
            cs = 0.085
            key = ("saltworks", id(self), cs)
            if key not in res.cache:
                R = self.rect
                w, h = int(R.width() * cs) + 2, int(R.height() * cs) + 2
                surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.ColorType.kRGBA_8888_ColorType,
                                                                   skia.AlphaType.kPremul_AlphaType))
                with surf as cc:
                    cc.clear(skia.Color(0, 0, 0, 0)); cc.scale(cs, cs); cc.translate(-R.left(), -R.top())
                    self._static(cc, res, R, cs)
                res.cache[key] = surf.makeImageSnapshot().withDefaultMipmaps()
            img = res.cache[key]
            R = self.rect
            src = skia.Rect.MakeLTRB((rect.left() - R.left()) * cs, (rect.top() - R.top()) * cs,
                                     (rect.right() - R.left()) * cs, (rect.bottom() - R.top()) * cs)
            c.drawImageRect(img, src, rect, SAMPLING, skia.Paint(AntiAlias=True), skia.Canvas.kStrict_SrcRectConstraint)

    # ------------------------------------------------------------------ static floor
    @staticmethod
    def _cross_x(ch):
        """x of the footbridge from row ch to row ch + 1 (at its row's end bay), None for the last row"""
        if ch >= NROW:
            return None
        return X_RIGHT if ch % 2 == 1 else X_LEFT

    def _canal(self, c, rect, y0, y1, k, ch):
        """the canal between two pan rows: a clay bund, the brine, a clay bund; a footbridge and a brine pump at the row's end"""
        T = skia.Rect.MakeLTRB(RUN_X0 - 1500, y0, RUN_X1 + 1500, y1)
        Ti = skia.Rect.MakeLTRB(max(rect.left(), T.left()), max(rect.top(), T.top()),
                                min(rect.right(), T.right()), min(rect.bottom(), T.bottom()))
        if Ti.width() <= 0 or Ti.height() <= 0:
            return
        bw = 150.0
        W_ = skia.Rect.MakeLTRB(Ti.left(), y0 + bw, Ti.right(), y1 - bw)
        if k > 0.05:
            _tile(c, brine_tex(), W_, 800.0, skia.Paint(), off=(0.0, y0 + bw))
        else:
            c.drawRect(W_, paint(BRINE, 1.0))
        c.drawRect(skia.Rect.MakeLTRB(Ti.left(), y0 + bw, Ti.right(), y0 + bw + 70),
                   _vgrad(0, y0 + bw, 0, y0 + bw + 70, [(20, 30, 28, 0.35), (20, 30, 28, 0.0)]))
        for (b0, b1) in ((y0, y0 + bw), (y1 - bw, y1)):
            B = skia.Rect.MakeLTRB(Ti.left(), b0, Ti.right(), b1)
            if k > 0.05:
                _tile(c, clay_tex(), B, 600.0, skia.Paint(), off=(0.0, b0))
            else:
                c.drawRect(B, paint(CLAY, 1.0))
            c.drawRect(B, _vgrad(0, b0, 0, b1, [(255, 240, 210, 0.10), (0, 0, 0, 0.0), (60, 40, 20, 0.18)]))
        cxs = self._cross_x(ch)
        if cxs is not None and _rect_hit(skia.Rect.MakeLTRB(cxs - 1400, y0, cxs + 1400, y1), Ti):
            self._bridge(c, cxs, (y0 + y1) / 2, y0, y1, k)

    def _bridge(self, c, x, y, y0, y1, k):
        """a plank footbridge across the canal and a diesel brine pump on a brick plinth beside it, its pipe into the brine"""
        B = skia.Rect.MakeLTRB(x - 520, y0 - 40, x + 520, y1 + 40)
        drop(c, B, 0.45, 60, 20)
        if k > 0.05:
            c.save(); c.translate(B.left(), B.top()); c.rotate(90); c.translate(-B.left(), -B.top())
            _tile(c, teak_tex(), skia.Rect.MakeXYWH(B.left(), B.top() - B.width(), B.height(), B.width()), 600.0, skia.Paint(),
                  off=(B.left(), B.top() - B.width()))
            c.restore()
        else:
            c.drawRect(B, paint(TEAK, 1.0))
        for xx in (B.left() + 20, B.right() - 20):
            c.drawLine(xx, B.top(), xx, B.bottom(), paint(TEAK_DK, 1.0, stroke=40))
        # the pump: brick plinth, a green-grey engine block, a flywheel, the pipe
        px, py = x + 1050, y - 60
        P = skia.Rect.MakeXYWH(px - 330, py - 260, 660, 520)
        drop(c, P, 0.5, 60, 22)
        c.drawRect(P, paint(BRICK, 1.0))
        if k > 0.05:
            for r_ in range(6):
                yy = P.top() + r_ * 87
                c.drawLine(P.left(), yy, P.right(), yy, paint((120, 60, 40), 0.7, stroke=6))
        E = skia.Rect.MakeXYWH(px - 220, py - 160, 360, 300)
        drop(c, E, 0.5, 40, 14)
        c.drawRoundRect(E, 30, 30, _vgrad(E.left(), E.top(), E.right(), E.bottom(), [(120, 140, 130), (70, 88, 80)]))
        c.drawCircle(px + 200, py - 10, 120, paint((40, 44, 46), 1.0, stroke=26))
        c.drawCircle(px + 200, py - 10, 30, paint((40, 44, 46), 1.0))
        c.drawRect(skia.Rect.MakeLTRB(px - 70, py + 140, px - 10, py + 560), paint(STEEL_DK, 1.0))
        c.drawRect(skia.Rect.MakeLTRB(px - 70, py + 140, px - 50, py + 560), paint(STEEL, 0.8))

    def _pan(self, c, rect, Rn, k):
        Ri = skia.Rect.MakeLTRB(max(rect.left(), Rn.left()), max(rect.top(), Rn.top()),
                                min(rect.right(), Rn.right()), min(rect.bottom(), Rn.bottom()))
        if Ri.width() <= 0 or Ri.height() <= 0:
            return
        if k > 0.05:
            _tile(c, salt_tex(), Ri, 1200.0, skia.Paint(), off=(0.0, Rn.top()))
        else:
            c.drawRect(Ri, paint(SALT, 1.0))
        # the pan's low clay edge along both long sides (a thin raked lip) with a line of brown seep on the salt inside
        for top in (True, False):
            K = skia.Rect.MakeLTRB(Ri.left(), Rn.top(), Ri.right(), Rn.top() + 50) if top else \
                skia.Rect.MakeLTRB(Ri.left(), Rn.bottom() - 50, Ri.right(), Rn.bottom())
            if _rect_hit(K, rect):
                c.drawRect(K, paint(CLAY_LT, 1.0))
                c.drawRect(K, _vgrad(0, K.top(), 0, K.bottom(), [(255, 255, 255, 0.10), (0, 0, 0, 0.15)]))
                D = K.makeOffset(0, 70 if top else -70)
                c.drawRect(skia.Rect.MakeLTRB(D.left(), D.centerY() - 18, D.right(), D.centerY() + 18), paint((196, 170, 136), 0.18, blur=14))

    def _static(self, c, res, rect, k):
        c.drawRect(rect, paint(BG, 1.0))
        for ch in range(1, NROW + 1):
            y = row_y(ch)
            for (ty0, ty1) in ((y + RUN_Y1, y + RY + RUN_Y0),) + (((self.rect.top(), y + RUN_Y0),) if ch == 1 else ()):
                if _rect_hit(rect, skia.Rect.MakeLTRB(rect.left(), ty0, rect.right(), min(ty1, self.rect.bottom()))):
                    self._canal(c, rect, ty0, min(ty1, self.rect.bottom()), k, ch if ty0 > y else 0)
            Rn = skia.Rect.MakeLTRB(RUN_X0, y + RUN_Y0, RUN_X1, y + RUN_Y1)
            if not _rect_hit(rect, Rn.makeOutset(300, 300)):
                continue
            self._pan(c, rect, Rn, k)
        # stations: a faint raked outline on the crust (dashed), its code painted small at the bottom right
        for (x, y, code) in self.stations:
            B = skia.Rect.MakeLTRB(x - 1900, y - 860, x + 1900, y + 840)
            if not _rect_hit(rect, B.makeOutset(100, 100)):
                continue
            p = paint((150, 140, 126), 0.22, stroke=9); p.setPathEffect(skia.DashPathEffect.Make([60.0, 50.0], 0))
            c.drawRect(B, p)
            if res is not None and k > 0.05:
                draw_text(c, res, code, B.right() - 60, B.bottom() - 90, 64, "head", (150, 140, 126), 0.40, 0.06, "right")
        for (x, y, h1, h2, ch, p_) in self.props:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - 1100, y - 1100, 2200, 2200)):
                self._prop(c, x, y, h1, h2, k)
        # small things at each station's outer corners (they peek in at the frame's edges in a hold: the world is there)
        for (x, y, code) in self.stations:
            for j, (dx, dy) in enumerate(((-2060, -640), (2060, 560))):
                px, py = x + dx, y + dy
                if not _rect_hit(rect, skia.Rect.MakeXYWH(px - 300, py - 300, 600, 600)):
                    continue
                hh = _hash(x * 0.0007 + y * 0.0011 + j * 3.3)
                if hh < 0.45:
                    draw_heap(c, px, py, 150 + 50 * hh, 1.0, k)
                elif hh < 0.75:
                    self._basket(c, px, py, 130, k)
                else:
                    c.save(); c.translate(px, py); c.rotate(-30 + 60 * hh)
                    c.drawRect(skia.Rect.MakeXYWH(-260, 14, 520, 24), paint(SH, 0.3, blur=6))
                    c.drawRect(skia.Rect.MakeXYWH(-260, -10, 520, 22), paint(TEAK_LT, 1.0))
                    c.drawRect(skia.Rect.MakeXYWH(230, -110, 50, 220), paint(TEAK, 1.0))
                    c.restore()
        if res is not None:
            for (x, y, code) in self.ulabels:
                if _rect_hit(rect, skia.Rect.MakeXYWH(x - PLATE_W, y - PLATE_H, 2 * PLATE_W, 2 * PLATE_H)):
                    self._tin(c, skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H), k)
            for (x, y, num, title, sub, code) in self.jlabels:
                if _rect_hit(rect, skia.Rect.MakeXYWH(x - PLATE_W, y - PLATE_H, 2 * PLATE_W, 2 * PLATE_H)):
                    self._tin(c, skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H), k)
                    self._jplate(c, res, x, y, num, title, sub)
            L_ = self.legend_rect
            if self.legend and _rect_hit(rect, L_.makeOutset(200, 200)):
                self._tin(c, L_, k)
                for i, s in enumerate(self.legend):
                    sz = (120, 96, 96)[min(i, 2)]
                    draw_text(c, res, s, L_.left() + 110, L_.top() + 200 + i * 215,
                              min(sz, kit.fit(res, s, L_.width() - 220, "head" if i == 0 else "condb", 0.04)),
                              "head" if i == 0 else "condb", ACC if i == 0 else INK, 0.95, 0.04, "left")

    def _tin(self, c, R, k, rr=18):
        """a white enamel tin board lying on the salt: a rolled dark edge, four bolts"""
        drop(c, R.makeOutset(30, 30), 0.45, 60, 26)
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(34, 34), rr + 14, rr + 14), paint(TIN_EDGE, 1.0))
        if k > 0.05:
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, rr, rr), skia.ClipOp.kIntersect, True)
            _tile(c, tin_tex(), R, 1024.0, skia.Paint(), off=(R.left(), R.top()))
            c.restore()
        else:
            c.drawRRect(skia.RRect.MakeRectXY(R, rr, rr), paint(TIN, 1.0))
        c.drawRRect(skia.RRect.MakeRectXY(R, rr, rr), _vgrad(R.left(), R.top(), R.right(), R.bottom(),
                                                            [(255, 255, 255, 0.20), (0, 0, 0, 0.0), (80, 70, 60, 0.12)]))
        for (bx, by) in ((R.left() + 60, R.top() + 60), (R.right() - 60, R.top() + 60), (R.left() + 60, R.bottom() - 60),
                         (R.right() - 60, R.bottom() - 60)):
            c.drawCircle(bx, by, 22, paint((120, 122, 126), 1.0))
            c.drawCircle(bx - 5, by - 5, 8, paint((220, 222, 224), 0.9))

    def _jplate(self, c, res, x, y, num, title, sub):
        R = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
        draw_text(c, res, num, R.left() + 230, y + 300, 600, "display", (170, 164, 156), 0.95, 0.0, "left")   # unlit grey paint
        tx = R.left() + 230 + kit.text_width(res, num, 600, "display", 0.0) + 170
        wmax = R.right() - 180 - tx
        s1 = min(230, kit.fit(res, title, wmax, "head", 0.02))
        draw_text(c, res, title, tx, y + 10, s1, "head", INK, 0.95, 0.02, "left")
        s2 = min(100, kit.fit(res, sub, wmax, "condb", 0.05))
        draw_text(c, res, sub, tx, y + 230, s2, "condb", MUTE, 0.95, 0.05, "left")

    def _prop(self, c, x, y, h1, h2, k):
        """things on the salt between the stations: white salt heaps, a wooden salt rake, woven bamboo baskets, two plain steel
        drums, a wheelbarrow, a heap under a tarpaulin"""
        if h1 < 0.22:                                           # two salt heaps
            draw_heap(c, x - 180, y - 60, 420, 1.0, k)
            draw_heap(c, x + 330, y + 160, 280, 1.0, k)
        elif h1 < 0.40:                                         # a wooden salt rake (a long handle, a broad blade) and a basket
            c.save(); c.translate(x, y); c.rotate(-18 + 36 * h2)
            c.drawRect(skia.Rect.MakeXYWH(-700, 20, 1200, 30), paint(SH, 0.3, blur=8))
            c.drawRect(skia.Rect.MakeXYWH(-700, -14, 1200, 28), paint(TEAK_LT, 1.0))
            c.drawRect(skia.Rect.MakeXYWH(480, -200, 70, 400), paint(TEAK, 1.0))
            c.restore()
            self._basket(c, x - 120, y + 300, 240, k)
        elif h1 < 0.58:                                         # a heap under a tarpaulin (dull green) with rope
            c.save(); c.translate(x, y); c.rotate(-5 + 10 * h2)
            T = skia.Rect.MakeXYWH(-560, -340, 1120, 680)
            drop(c, T, 0.45, 50, 24, rr=200)
            c.drawRoundRect(T, 260, 260, paint((92, 110, 86), 1.0))
            c.drawRoundRect(T, 260, 260, _rgrad(-150, -120, 800, [(255, 255, 255, 0.18), (0, 0, 0, 0.0), (0, 0, 0, 0.25)], [0, 0.5, 1]))
            for j in range(-2, 3):
                c.drawLine(j * 200, -330, j * 200 + 40, 330, paint((206, 184, 132), 0.9, stroke=10))
            c.restore()
        elif h1 < 0.74:                                         # two plain steel drums (no label) and a scoop
            for (dx, dy) in ((-200, -40), (180, 120)):
                cx_, cy_ = x + dx, y + dy
                c.drawCircle(cx_ + 30, cy_ + 40, 230, paint(SH, 0.35, blur=14))
                c.drawCircle(cx_, cy_, 230, _rgrad(cx_ - 70, cy_ - 70, 300, [(200, 204, 208), (120, 126, 132)]))
                for rr_ in (225, 160):
                    c.drawCircle(cx_, cy_, rr_, paint((90, 96, 102), 0.8, stroke=10))
                c.drawCircle(cx_ + 110, cy_ - 60, 26, paint((80, 86, 90), 1.0))
        elif h1 < 0.88:                                         # a wheelbarrow with salt
            c.save(); c.translate(x, y); c.rotate(-10 + 20 * h2)
            B = skia.Rect.MakeXYWH(-300, -220, 600, 440)
            drop(c, B, 0.45, 40, 18, rr=120)
            c.drawRoundRect(B, 140, 140, paint(STEEL, 1.0))
            c.drawRoundRect(B.makeInset(50, 50), 100, 100, paint(SALT_HI, 1.0))
            c.drawRect(skia.Rect.MakeXYWH(300, -160, 420, 24), paint(TEAK, 1.0))
            c.drawRect(skia.Rect.MakeXYWH(300, 136, 420, 24), paint(TEAK, 1.0))
            c.drawRect(skia.Rect.MakeXYWH(-420, -50, 120, 100), paint((40, 40, 42), 1.0))
            c.restore()
        else:                                                   # three woven bamboo baskets
            for (dx, dy, r) in ((-260, -60, 220), (120, 80, 200), (380, -140, 170)):
                self._basket(c, x + dx, y + dy, r, k)

    def _basket(self, c, x, y, r, k):
        c.drawCircle(x + 20, y + 30, r, paint(SH, 0.35, blur=12))
        c.drawCircle(x, y, r, paint((196, 160, 100), 1.0))
        if k > 0.05:
            for j in range(12):
                th = j * math.pi / 6
                c.drawLine(x, y, x + math.cos(th) * r, y + math.sin(th) * r, paint((150, 116, 64), 0.8, stroke=6))
            for rr_ in range(int(r * 0.25), int(r), 26):
                c.drawCircle(x, y, rr_, paint((160, 124, 70), 0.6, stroke=5))
        c.drawCircle(x, y, r, paint((130, 96, 52), 1.0, stroke=18))


class NoonLight(Item):
    """Hot noon over the salt: a faint warm wash and a slow drift of heat shimmer (soft bright bands moving across the view):
    the world is alive from frame 0. Over the board, under the objects."""
    z = -80

    def __init__(self, extent=EXTENT, t_in=-1.0, strength=1.0):
        super().__init__(t_in, None, None, False)
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.strength = strength

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        v = res.view.makeOutset(600, 600)
        c.drawRect(v, paint((255, 236, 200), 0.05 * self.strength))
        # heat shimmer: three broad soft bands drifting slowly to the right (screen blend, very faint)
        for j in range(3):
            ph = (t * 110.0 + j * 2600.0) % 7800.0
            x = v.left() - 1500 + ph + (v.width() - 7800) * 0.0
            p = _vgrad(x, 0, x + 1500, 0, [(255, 255, 255, 0.0), (255, 252, 240, 0.07 * self.strength), (255, 255, 255, 0.0)])
            p.setBlendMode(skia.BlendMode.kScreen)
            c.drawRect(skia.Rect.MakeLTRB(x, v.top(), x + 1500, v.bottom()), p)


# ====================================================================== objects that move and change

class Trough(Item):
    """A teak trough lying on the salt (a bar on ONE linear ₹ axis): white powder fills it from the base up, keyed in time.
    Trough(x, base_y, w, ppu, top_units, t_in, fill=[(t, v)], src=None, rgb=POWDER, lit=None, t_out=None)
    fill keys are in the axis's units (eased between keys); src = (x, y) where a falling stream of powder comes from while the
    fill rises (default: the trough's top); lit = (t, rgb) tints the powder (a key bar). top_y(v) = the y of value v."""
    z = 30

    def __init__(self, x, base_y, w, ppu, top_units, t_in, fill=(), src=None, rgb=POWDER, lit=None, t_out=None, z=None,
                 sfx=True, inner=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.base, self.w, self.ppu, self.top_units = x, base_y, w, ppu, top_units
        self.fill, self.src, self.rgb, self.lit = list(fill), src, rgb, lit
        self.inner = inner if inner is not None else top_units      # the trough's length in units (may be shorter than the axis)

    def top_y(self, units):
        return self.base - units * self.ppu

    def value(self, t):
        return max(0.0, _keyed(self.fill, t))

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w * 2, self.top_y(self.inner) - 600, self.x + self.w * 2, self.base + 600)

    def cues(self):
        if not self.sfx:
            return []
        return [("pour", t0, 0.35, {"dur": t1 - t0}) for (t0, v0), (t1, v1) in zip(self.fill, self.fill[1:]) if v1 > v0 + 1e-6 and t0 > 0.1]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        x0, x1 = self.x - self.w / 2, self.x + self.w / 2
        ytop = self.top_y(self.inner)
        O = skia.Rect.MakeLTRB(x0 - 30, ytop - 30, x1 + 30, self.base + 30)
        drop(c, O, 0.40 * a, 40, 16)
        c.drawRect(O, paint(TEAK_DK, a))
        if k > 0.05:
            p_ = skia.Paint(AntiAlias=True); p_.setAlphaf(a)
            c.save(); c.translate(O.left(), O.top()); c.rotate(90); c.translate(-O.left(), -O.top())
            _tile(c, teak_tex(), skia.Rect.MakeXYWH(O.left(), O.top() - O.width(), O.height(), O.width()), 600.0, p_,
                  off=(O.left(), O.top() - O.width()))
            c.restore()
        I = skia.Rect.MakeLTRB(x0, ytop, x1, self.base)
        c.drawRect(I, paint((58, 42, 28), a))
        c.drawRect(I, _vgrad(x0, 0, x1, 0, [(0, 0, 0, 0.45), (0, 0, 0, 0.0), (0, 0, 0, 0.30)], None, a))
        v = self.value(t)
        if v > 0:
            yv = self.top_y(min(v, self.inner))
            P = skia.Rect.MakeLTRB(x0 + 8, yv, x1 - 8, self.base - 8)
            rgb = self.rgb
            if self.lit:
                rgb = _mix(self.rgb, self.lit[1], ramp(t, self.lit[0], 0.3))
            c.drawRect(P, paint(rgb, a))
            if k > 0.05 and rgb == POWDER:
                _fill_tex(c, P, powder_tex(), 200.0, a, off=(x0, self.base))
            c.drawRect(P, _vgrad(x0, 0, x1, 0, [(120, 110, 100, 0.22), (255, 255, 255, 0.10), (120, 110, 100, 0.26)], None, a))
            c.drawOval(skia.Rect.MakeLTRB(x0 + 8, yv - 16, x1 - 8, yv + 16), paint(_mix(rgb, (255, 255, 255), 0.4), 0.95 * a))
            if _rising(self.fill, t):
                sx, sy = self.src if self.src else (self.x, ytop - 60)
                sw = self.w * 0.16
                gp = paint(POWDER, 0.95 * a, stroke=sw)
                gp.setPathEffect(skia.DashPathEffect.Make([26.0, 18.0], -(t * 1300.0) % 44.0))
                c.drawLine(sx, sy, self.x, yv - 10, gp)
                c.drawLine(sx, sy, self.x, yv - 10, paint(POWDER, 0.35 * a, stroke=sw * 2.2, blur=sw * 0.6))
        c.drawRect(O, paint(TEAK_LT, 0.5 * a, stroke=6))


class Pack(Item):
    """A plain pack on the salt (see draw_pack): Pack(x, y, w, h, t_in, kind='pouch', tag=(), tilt=[(t, deg)], lit=None,
    fill=[(t, 0..1)], tag_t=None). tilt keys tip it (to pour); fill keys empty a pouch as it pours; lit = t rims it rose;
    tag_t = when the typed tag appears (default t_in)."""
    z = 34

    def __init__(self, x, y, w, h, t_in, kind="pouch", tag=(), tag_size=64, tilt=(), lit=None, fill=(), tag_t=None, rot=0.0,
                 t_out=None, z=None, sfx=False, drop_in=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.kind, self.tag, self.ts = x, y, w, h, kind, tuple(tag), tag_size
        self.tilt, self.lit, self.fillk, self.tag_t, self.rot, self.drop_in = list(tilt), lit, list(fill), tag_t, rot, drop_in

    def bounds(self, res):
        r = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - r, self.y - r, 2 * r, 2 * r)

    def texts_for_check(self, res, t=None):
        if not self.tag or (t is not None and self.tag_t is not None and t < self.tag_t):
            return []
        out = []
        h = self.h
        top = self.y - h * 0.02
        for i, s in enumerate(self.tag):
            out.append((s, self.ts, "condb", (self.x, top + self.ts * (1.05 + 1.15 * i))))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        rot = self.rot + _keyed(self.tilt, t)
        fill = _keyed(self.fillk, t) if self.fillk else 1.0
        lit = ramp(t, self.lit, 0.3) if self.lit is not None else 0.0
        dy = 0.0
        if self.drop_in:
            u = ramp(t, self.t_in, 0.35)
            dy = (1 - ease_out_back(u)) * -self.h * 0.3
        ta = 1.0 if self.tag_t is None else ramp(t, self.tag_t, 0.3)
        draw_pack(c, res, self.x, self.y + dy, self.w, self.h, self.kind, a, rot, lit, k, self.tag, self.ts, fill, ta)


class Copies(Item):
    """A ratio made visible: dashed copies of one bar's height stacked along another bar (from its base), the last copy
    partial. Copies(x, base_y, w, unit_h, ratio, t_in, step=0.22, rgb=ACC, fill_first=False)"""
    z = 57

    def __init__(self, x, base_y, w, unit_h, ratio, t_in, step=0.22, rgb=ACC, width=10, t_out=None, z=None, sfx=True,
                 fill_first=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.base, self.w, self.uh, self.ratio, self.step, self.rgb, self.wd = x, base_y, w, unit_h, ratio, step, rgb, width
        self.fill_first = fill_first

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.base - self.uh * self.ratio - 200, self.x + self.w, self.base + 200)

    def cues(self):
        return [("tick", self.t_in + self.step * i, 0.18, {}) for i in range(int(math.ceil(self.ratio)))] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        n = int(math.ceil(self.ratio - 1e-9))
        for i in range(n):
            u = ramp(t, self.t_in + self.step * i, 0.18)
            if u <= 0:
                continue
            frac = min(1.0, self.ratio - i)
            y1 = self.base - self.uh * i
            y0 = y1 - self.uh * frac
            R = skia.Rect.MakeLTRB(self.x - self.w / 2, y0 + 6, self.x + self.w / 2, y1 - 6)
            if i == 0 and self.fill_first:
                c.drawRect(R, paint(ACC_LT, 0.30 * a * u))
            p = paint(self.rgb, a * u, stroke=self.wd)
            p.setPathEffect(skia.DashPathEffect.Make([36.0, 24.0], 0))
            if frac < 1.0:
                c.drawLine(R.left(), R.bottom(), R.left(), R.top(), p)
                c.drawLine(R.right(), R.bottom(), R.right(), R.top(), p)
                c.drawLine(R.left(), R.bottom(), R.right(), R.bottom(), p)
            else:
                c.drawRect(R, p)


class PowderHeap(Item):
    """A cone of white powder / salt from above; its radius grows to r at grow_t (over dur). PowderHeap(x, y, r, t_in,
    grow_t=None, dur=0.6, start_r=0.0)"""
    z = 32

    def __init__(self, x, y, r, t_in, grow_t=None, dur=0.6, start_r=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.grow_t, self.dur, self.start_r = x, y, r, grow_t if grow_t is not None else t_in, dur, start_r

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 1.6, self.y - self.r * 1.6, self.r * 3.2, self.r * 3.2)

    def cues(self):
        return [("pour", self.grow_t, 0.3, {"dur": self.dur})] if (self.sfx and self.grow_t > 0.1) else []

    def radius(self, t):
        return self.start_r + (self.r - self.start_r) * ease_out_cubic(ramp(t, self.grow_t, self.dur))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        rr = self.radius(t)
        if a <= 0 or rr <= 2:
            return
        draw_heap(c, self.x, self.y, rr, a, abs(c.getTotalMatrix().getScaleX()))


class TinPlate(Item):
    """A white enamel tin plate lying on the salt (a rolled dark edge, four bolts): painted lines, each PALE from t_in (laid out:
    no blank plate) and lit at its time. TinPlate(x, y, w, h, t_in, lines=[(text, size, font, rgb, lit_t)], align='left',
    pad=90, gap=1.34, marks=[(line index, t)] underlines a line in rose at t, qmark=True shows '?' for digits until lit).
    (x, y) = centre."""
    z = 38

    def __init__(self, x, y, w, h, t_in, lines, align="left", pad=90.0, gap=1.34, marks=(), t_out=None, z=None, sfx=True,
                 pale=True, top=None, rot=0.0, qmark=False, edge=TIN_EDGE):
        super().__init__(t_in, t_out, z, sfx)
        self.qmark = qmark
        self.x, self.y, self.w, self.h, self.lines = x, y, w, h, list(lines)
        self.align, self.pad, self.gap, self.marks, self.pale = align, pad, gap, list(marks), pale
        self.top, self.rot, self.edge = top, rot, edge

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        out = []
        if self.sfx:
            ts = sorted(set(round(l[4], 2) for l in self.lines if l[4] is not None and l[4] > self.t_in + 0.2))
            out += [("paint", t, 0.3, {}) for t in ts]
            out += [("paint", t, 0.25, {}) for (_i, t) in self.marks if t > 0.1]
        return out

    def _rows(self, res):
        total = sum(l[1] * self.gap for l in self.lines)
        y = self.y - total / 2 if self.top is None else self.y - self.h / 2 + self.top
        rows = []
        wmax = self.w - 2 * self.pad
        for (s, size, font, rgb, lit_t) in self.lines:
            y += size * self.gap * (0.78 if not rows else 1.0)
            if res is not None:
                size = min(size, kit.fit(res, s, wmax, font, 0.03))
            rows.append((s, size, font, rgb, lit_t, y))
        return rows

    def _tx(self):
        return self.x if self.align == "center" else self.x - self.w / 2 + self.pad

    def texts_for_check(self, res, t=None):
        out = []
        tx = self._tx()
        for (s, size, font, rgb, lit_t, y) in self._rows(res):
            if t is not None and lit_t is not None and t < lit_t and not self.pale:
                continue
            w = kit.text_width(res, s, size, font, 0.03)
            cx = tx if self.align == "center" else tx + w / 2
            out.append((s, size, font, (cx, y)))
        return out

    def row_y(self, res, i):
        return self._rows(res)[i][5]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R.makeOutset(24, 24), 0.42 * a, 44, 20)
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(26, 26), 30, 30), paint(self.edge, a))
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, 16, 16), skia.ClipOp.kIntersect, True)
        if k > 0.05:
            _fill_tex(c, R, tin_tex(), 1024.0, a, off=(R.left() + self.x * 0.37 % 512, R.top()))
        else:
            c.drawRect(R, paint(TIN, a))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.22), (0, 0, 0, 0.0), (80, 70, 60, 0.10)], None, a))
        c.restore()
        for (bx, by) in ((R.left() + 40, R.top() + 40), (R.right() - 40, R.top() + 40), (R.left() + 40, R.bottom() - 40),
                         (R.right() - 40, R.bottom() - 40)):
            c.drawCircle(bx, by, 15, paint((130, 132, 136), a))
        tx = self._tx()
        al = "center" if self.align == "center" else "left"
        rows = self._rows(res)
        for idx, (s, size, font, rgb, lit_t, y) in enumerate(rows):
            v = 1.0 if lit_t is None else ramp(t, lit_t, 0.3)
            if v <= 0 and not self.pale:
                continue
            col = _mix((196, 192, 186), rgb, v) if self.pale else rgb
            aa = a if self.pale else a * v
            if self.qmark and self.pale and v <= 0:
                s = "".join("?" if ch.isdigit() else ch for ch in s)
            draw_text(c, res, s, tx, y, size, font, col, aa, 0.03, al)
            for (mi, mt) in self.marks:
                if mi == idx:
                    u = ease_out_cubic(ramp(t, mt, 0.45))
                    if u > 0:
                        w = kit.text_width(res, s, size, font, 0.03)
                        lx = tx - w / 2 if al == "center" else tx
                        pm = paint(ACC, a * 0.95, stroke=max(8.0, size * 0.09)); pm.setStrokeCap(skia.Paint.kRound_Cap)
                        c.drawLine(lx - 10, y + size * 0.20, lx - 10 + (w + 20) * u, y + size * 0.20 + 4, pm)
        c.restore()


class SprayTower(Item):
    """A GENERIC spray-drying tower, painted as a diagram on a tin sheet lying on the salt (side view): a tall cylinder with a
    cone at the bottom; hot slurry sprayed in at the top (a nozzle, droplets falling), hot air blown in low, powder out of the
    cone onto a heap. The outline draws itself from draw_t; droplets fall from draw_t + 0.6. Labels are separate (Inlay/Txt).
    SprayTower(x, y, w, h, t_in, draw_t)   (x, y) = the sheet's centre."""
    z = 36

    def __init__(self, x, y, w, h, t_in, draw_t, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.draw_t = x, y, w, h, draw_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def cues(self):
        return [("paint", self.draw_t, 0.35, {}), ("hiss", self.draw_t + 0.6, 0.25, {"dur": 1.5})] if self.sfx else []

    def geom(self):
        """key points: (top of the cylinder, nozzle, air inlet, powder outlet, heap) in world px"""
        cx, cy = self.x, self.y
        tw = self.w * 0.30
        top = cy - self.h * 0.28
        cyl_b = cy + self.h * 0.16
        cone_b = cy + self.h * 0.31
        return dict(cx=cx, tw=tw, top=top, cyl_b=cyl_b, cone_b=cone_b, nozzle=(cx, top + 40), pipe_y=cy - self.h * 0.37,
                    air=(cx + tw / 2, cyl_b - self.h * 0.06), out=(cx, cone_b), heap=(cx, cone_b + self.h * 0.09))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R.makeOutset(24, 24), 0.42 * a, 44, 20)
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(26, 26), 30, 30), paint(TIN_EDGE, a))
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, 16, 16), skia.ClipOp.kIntersect, True)
        if k > 0.05:
            _fill_tex(c, R, tin_tex(), 1024.0, a, off=(R.left(), R.top()))
        else:
            c.drawRect(R, paint(TIN, a))
        c.restore()
        g = self.geom()
        cx, tw, top, cyl_b, cone_b = g["cx"], g["tw"], g["top"], g["cyl_b"], g["cone_b"]
        u = ease_out_cubic(ramp(t, self.draw_t, 0.9))
        path = skia.Path()
        path.moveTo(cx - tw / 2, cyl_b); path.lineTo(cx - tw / 2, top); path.lineTo(cx + tw / 2, top); path.lineTo(cx + tw / 2, cyl_b)
        path.lineTo(cx + tw * 0.08, cone_b); path.lineTo(cx - tw * 0.08, cone_b); path.close()
        # laid out from arrival as a faint pencil outline (no blank sheet), inked on from draw_t
        c.drawPath(path, paint((188, 184, 178), a * (1 - 0.6 * u), stroke=8))
        c.drawLine(cx, g["pipe_y"], cx, top + 40, paint((188, 184, 178), a * (1 - u), stroke=6))
        c.drawLine(cx, g["pipe_y"], cx - self.w * 0.46, g["pipe_y"], paint((188, 184, 178), a * (1 - u), stroke=6))
        if u <= 0:
            return
        meas = skia.PathMeasure(path, False)
        L = meas.getLength()
        seg = skia.Path()
        meas.getSegment(0, L * u, seg, True)
        if u >= 1:
            c.drawPath(path, paint((226, 228, 226), a))
        c.drawPath(seg, paint(INK, a, stroke=16))
        # the nozzle and the slurry pipe in at the top
        py_ = g["pipe_y"]
        c.drawLine(cx, py_, cx, top + 40, paint(INK, a * clamp(u * 2 - 0.5), stroke=14))
        c.drawLine(cx, py_, cx - self.w * 0.46, py_, paint(INK, a * clamp(u * 2 - 0.5), stroke=14))
        # the hot-air duct in low on the right
        ax, ay = g["air"]
        c.drawLine(ax, ay, ax + tw * 0.70, ay, paint(INK, a * clamp(u * 2 - 1.0), stroke=14))
        # droplets: a spray cone from the nozzle, falling (animated)
        v = ramp(t, self.draw_t + 0.6, 0.4)
        if v > 0:
            rng = [(_hash(i * 1.37), _hash(i * 7.91)) for i in range(60)]
            span = cyl_b - (top + 60)
            for i, (h1, h2) in enumerate(rng):
                ph = ((t - self.draw_t) * 0.45 + h1) % 1.0
                yy = top + 60 + span * ph
                xx = cx + (h2 - 0.5) * tw * 0.85 * min(1.0, ph * 2.2 + 0.1)
                rr = 9 + 5 * (1 - ph)
                col = _mix((150, 140, 120), (200, 196, 186), ph)
                c.drawCircle(xx, yy, rr, paint(col, 0.85 * a * v))
            # powder running out of the cone onto a heap
            ox, oy = g["out"]
            sp_ = paint((206, 204, 196), 0.95 * a * v, stroke=20)
            sp_.setPathEffect(skia.DashPathEffect.Make([22.0, 14.0], -(t * 800.0) % 36.0))
            hx, hy = g["heap"]
            c.drawLine(ox, oy, hx, hy - 50, sp_)
            hp = skia.Path(); hp.moveTo(hx - 150, hy + 40); hp.lineTo(hx, hy - 50); hp.lineTo(hx + 150, hy + 40); hp.close()
            c.drawPath(hp, paint((214, 212, 204), a * v))
            c.drawPath(hp, paint(INK, a * v, stroke=8))
            # hot-air arrows
            for j in range(3):
                ph = ((t - self.draw_t) * 1.4 + j / 3) % 1.0
                xx = ax + tw * 0.70 * (1 - ph)
                c.drawLine(xx, ay, xx - 50, ay - 26, paint(ACC, 0.9 * a * v, stroke=10))
                c.drawLine(xx, ay, xx - 50, ay + 26, paint(ACC, 0.9 * a * v, stroke=10))


class MixingPan(Item):
    """A GENERIC wide steel mixing pan from above (a shallow basin with a rolled rim): white powder inside, a wooden paddle that
    turns from stir_t (for stir_dur), the powder heaping higher as it turns; a stack of empty plain pouches beside it.
    MixingPan(x, y, r, t_in, stir_t, stir_dur=2.5)"""
    z = 34

    def __init__(self, x, y, r, t_in, stir_t, stir_dur=2.5, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.stir_t, self.stir_dur = x, y, r, stir_t, stir_dur

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 2.2, self.y - self.r * 1.6, self.r * 4.4, self.r * 3.2)

    def cues(self):
        return [("scrape", self.stir_t, 0.3, {"dur": self.stir_dur})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + r * 0.08, y + r * 0.12, r * 1.02, paint(SH, 0.40 * a, blur=r * 0.06))
        c.drawCircle(x, y, r, _rgrad(x - r * 0.3, y - r * 0.3, r * 1.3, [(206, 210, 214), (128, 134, 140)], None, a))
        c.drawCircle(x, y, r * 0.88, _rgrad(x + r * 0.2, y + r * 0.2, r, [(170, 176, 182), (96, 102, 108)], None, a))
        c.drawCircle(x, y, r, paint((70, 74, 80), a, stroke=max(4.0, r * 0.05)))
        u = ramp(t, self.stir_t, self.stir_dur)
        hr = r * (0.56 + 0.18 * ease_out_cubic(u))
        draw_heap(c, x, y, hr, a, k)
        # the paddle: a wooden blade turning about the pan's centre
        ang = -40 + 360 * 1.6 * ease_in_out(u) + (t - self.stir_t) * 0 if u < 1 else -40 + 360 * 1.6
        th = math.radians(ang)
        ex, ey = x + math.cos(th) * r * 1.35, y + math.sin(th) * r * 1.35
        bx, by = x + math.cos(th) * r * 0.25, y + math.sin(th) * r * 0.25
        c.drawLine(bx + 16, by + 22, ex + 16, ey + 22, paint(SH, 0.35 * a, stroke=r * 0.07, blur=6))
        c.drawLine(bx, by, ex, ey, paint(TEAK_LT, a, stroke=r * 0.07))
        c.save(); c.translate(bx, by); c.rotate(ang)
        c.drawRoundRect(skia.Rect.MakeXYWH(-r * 0.18, -r * 0.11, r * 0.36, r * 0.22), r * 0.05, r * 0.05, paint(TEAK, a))
        c.restore()
        # a stack of empty plain pouches beside it (flat, fanned)
        for j in range(5):
            draw_pack(c, None, x + r * 1.55 + j * 10, y - r * 0.35 + j * 14, r * 0.62, r * 0.82, "pouch", a, -8 + j * 4, 0.0, k,
                      (), 60, 0.05)


class Stencil(Item):
    """Rose stencil paint on the salt: a tin stencil plate (the letters cut out) lies on it, the paint mists on, the plate
    lifts away leaving the letters (with the stencil's bridges). (x, y) = baseline centre.
    Stencil(text, x, y, size, t_in, rgb=ACC, font='display')"""
    z = 66

    def __init__(self, text, x, y, size, t_in, rgb=ACC, font="display", track=0.04, t_out=None, z=None, sfx=True, align="center"):
        super().__init__(t_in, t_out, z, sfx)
        self.text, self.x, self.y, self.size, self.rgb, self.font, self.track, self.align = text, x, y, size, rgb, font, track, align

    def width(self, res):
        return kit.text_width(res, self.text, self.size, self.font, self.track)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 4000, self.y - self.size * 2, 8000, self.size * 3)

    def cues(self):
        return [("spray", self.t_in, 0.35, {})] if self.sfx else []

    def texts_for_check(self, res, t=None):
        w = self.width(res)
        cx = self.x if self.align == "center" else self.x + w / 2 if self.align == "left" else self.x - w / 2
        return [(self.text, self.size, self.font, (cx, self.y))]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, 0.35)
        if a <= 0 or u <= 0:
            return
        w = self.width(res)
        cx = self.x if self.align == "center" else self.x + w / 2 if self.align == "left" else self.x - w / 2
        c.saveLayerAlpha(skia.Rect.MakeXYWH(cx - w / 2 - 80, self.y - self.size * 1.2, w + 160, self.size * 1.6), int(255 * a * clamp(u * 1.5)))
        draw_text(c, res, self.text, cx, self.y, self.size, self.font, self.rgb, 1.0, self.track, "center")
        bp = paint((0, 0, 0), 1.0, stroke=self.size * 0.045); bp.setBlendMode(skia.BlendMode.kDstOut)
        yb = self.y - self.size * 0.38
        c.drawLine(cx - w / 2 - 20, yb, cx + w / 2 + 20, yb, bp)
        c.restore()
        mist = 1 - ramp(t, self.t_in + 0.2, 0.8)
        if mist > 0:
            c.drawRect(skia.Rect.MakeXYWH(cx - w / 2 - 60, self.y - self.size * 1.0, w + 120, self.size * 1.25),
                       paint(self.rgb, 0.10 * mist * a, blur=self.size * 0.3))
        lift = ramp(t, self.t_in + 0.25, 0.45)
        if 0 < lift < 1:
            P = skia.Rect.MakeXYWH(cx - w / 2 - 70, self.y - self.size * 1.05, w + 140, self.size * 1.3)
            P = P.makeOffset(lift * self.size * 1.2, -lift * self.size * 0.6)
            c.drawRect(P, paint((170, 174, 178), 0.55 * (1 - lift) * a))


class PayoffBoard(Item):
    """The U tin board's payoff: three painted lines written on one by one (type-on) as the chapter closes; the third in rose,
    underlined. (x, y) = the board's centre. PayoffBoard(x, y, t_in, kicker, line, accent)"""
    z = 60

    def __init__(self, x, y, t_in, kicker, line, accent, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.kicker, self.line, self.accent = x, y, kicker, line, accent

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - PLATE_W, self.y - PLATE_H, PLATE_W * 2, PLATE_H * 2)

    def cues(self):
        return [("paint", self.t_in + 0.35 * i, 0.3, {}) for i in range(3)] if self.sfx else []

    def _rows(self, res):
        wmax = PLATE_W - 420
        s0 = min(130, kit.fit(res, self.kicker, wmax, "condb", 0.06))
        s1 = min(180, kit.fit(res, self.line, wmax, "condb", 0.02))
        s2 = min(170, kit.fit(res, self.accent, wmax, "condb", 0.02))
        y0 = self.y - 80
        return [(self.kicker, s0, "condb", MUTE, y0 - 360), (self.line, s1, "condb", INK, y0 + 40),
                (self.accent, s2, "condb", ACC, y0 + 400)]

    def texts_for_check(self, res, t=None):
        return [(s, z, f, (self.x, y)) for (s, z, f, rgb, y) in self._rows(res)]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t_in:
            return
        for i, (s, size, font, rgb, y) in enumerate(self._rows(res)):
            u = ramp(t, self.t_in + 0.35 * i, 0.45)
            if u <= 0:
                continue
            n = int(len(s) * u + 0.999)
            w = kit.text_width(res, s, size, font, 0.03)
            draw_text(c, res, s[:n], self.x - w / 2, y, size, font, rgb, a, 0.03, "left")
            if i == 2 and u >= 1:
                v = ease_out_cubic(ramp(t, self.t_in + 0.35 * i + 0.45, 0.4))
                pm = paint(ACC, a, stroke=16); pm.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawLine(self.x - w / 2, y + 40, self.x - w / 2 + w * v, y + 44, pm)


class NumeralLit(Item):
    """A J tin board's numeral turns ROSE as its chapter starts (a small flash, a ring). (x, y) = the board's centre."""
    z = 64

    def __init__(self, x, y, t_in, numeral, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.numeral = x, y, numeral

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - PLATE_W, self.y - PLATE_H, PLATE_W * 2, PLATE_H * 2)

    def cues(self):
        return [("paint", self.t_in, 0.45, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.15)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - PLATE_W / 2, self.y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
        draw_text(c, res, self.numeral, R.left() + 230, self.y + 300, 600, "display", ACC, a, 0.0, "left")
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            c.drawRect(R.makeOutset(60 + 160 * (1 - fl), 60 + 160 * (1 - fl)), paint(ACC, 0.55 * fl, stroke=22))


class Inlay(kit.Txt):
    """Type painted on the salt. Before lit_t it shows as a faint ghost (laid out, not readable) when ghost=True, else hidden.
    Inlay(text, x, y, size, t_in, lit_t=None, rgb=INK, font='head', ghost=False, **Txt_kwargs). y is the baseline.
    Use ghost=True only for labels WITHOUT figures."""

    def __init__(self, text, x, y, size, t_in, lit_t=None, rgb=INK, font="head", ghost=False, worn=False, **k):
        k.setdefault("track", 0.03)
        super().__init__(text, x, y, size, t_in, rgb=rgb, font=font, **k)
        self.lit_t, self.lit_rgb, self.ghost, self.worn = lit_t, rgb, ghost, worn

    def draw(self, c, res, t):
        if self.lit_t is not None:
            v = ramp(t, self.lit_t, 0.25)
            if v <= 0 and not self.ghost:
                return
            self.rgb = _mix(GHOST, self.lit_rgb, v) if self.ghost else self.lit_rgb
            if not self.ghost:
                a0 = self.alpha
                self.alpha = a0 * v
                super().draw(c, res, t)
                self.alpha = a0
                return
        super().draw(c, res, t)


class LitTxt(kit.Txt):
    """kit Txt drawn in dim_rgb from t_in until lit_t, then lit to rgb over 0.3 s."""

    def __init__(self, text, x, y, size, t_in, lit_t, rgb=INK, dim_rgb=GHOST, **k):
        super().__init__(text, x, y, size, t_in, rgb=rgb, **k)
        self.lit_t, self.lit_rgb, self.dim_rgb = lit_t, rgb, dim_rgb

    def draw(self, c, res, t):
        v = ramp(t, self.lit_t, 0.3)
        self.rgb = _mix(self.dim_rgb, self.lit_rgb, v)
        super().draw(c, res, t)


class Tag(Item):
    """A typed manila tag tied with twine, lying on the salt: lines of typed text (Jaldi Bold), each hidden until its time
    (lines=[(text, size, rgb, t)]). Tag(x, y, w, t_in, lines, rot=0)   (x, y) = the tag's top-left corner."""
    z = 40

    def __init__(self, x, y, w, t_in, lines, rot=0.0, pad=40, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.lines, self.rot, self.pad = x, y, w, list(lines), rot, pad

    def _h(self):
        return self.pad * 2 + sum(s * 1.25 for (_t, s, _r, _tt) in self.lines)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 200, self.w + 400, self._h() + 400)

    def texts_for_check(self, res, t=None):
        out = []
        y = self.y + self.pad
        for (s, size, rgb, tt) in self.lines:
            y += size * 1.25
            if t is None or t >= tt:
                w = kit.text_width(res, s, size, "condb", 0.03)
                out.append((s, size, "condb", (self.x + self.pad + w / 2, y - size * 0.25)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        R = skia.Rect.MakeXYWH(self.x, self.y, self.w, self._h())
        drop(c, R, 0.30 * a, 24, 12)
        c.drawRect(R, paint(CARD, a))
        c.drawRect(R.makeInset(10, 10), paint(CARD_SH, 0.8 * a, stroke=3))
        c.drawCircle(R.left() + 34, R.top() + 34, 14, paint((150, 130, 90), a, stroke=5))
        c.drawLine(R.left() + 34, R.top() + 34, R.left() - 60, R.top() - 40, paint((196, 176, 128), a, stroke=5))
        y = self.y + self.pad
        for (s, size, rgb, tt) in self.lines:
            y += size * 1.25
            v = ramp(t, tt, 0.2)
            if v > 0:
                draw_text(c, res, s, self.x + self.pad, y - size * 0.25, size, "condb", rgb, a * v, 0.03, "left")
        c.restore()


class RecCard(Item):
    """A typed RECREATION card (Sahitya) quoting only real words: a header, the lines, a footer; hi = [(line index, t)]
    lays a pale rose marker band under a line at t. (x, y) = centre. RecCard(x, y, w, h, t_in, lines, header='',
    footer=RECREATION, size=72, hi=())"""
    z = 39

    def __init__(self, x, y, w, h, t_in, lines, header="", footer="RECREATION", size=72, hi=(), rot=0.0, t_out=None, z=None,
                 sfx=True, align="center", header_size=72, footer_size=72):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.header, self.footer = x, y, w, h, list(lines), header, footer
        self.size, self.hi, self.rot, self.align, self.hs, self.fs = size, list(hi), rot, align, header_size, footer_size
        self.quote = True                                             # rule 5: a recreation's real words are the exception

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pencil", t, 0.3, {}) for (_i, t) in self.hi if self.sfx and t > 0.1]

    @staticmethod
    def need_h(n, size=72, header=True, hs=72, footer=True, fs=72):
        """the card height that holds n lines (header and footer included)"""
        return 70 + (hs * 1.30 if header else 0) + size * 1.0 + (n - 1) * size * 1.36 + size * 0.40 + (fs + 95 if footer else 40)

    def _rows(self):
        top = self.y - self.h / 2
        y0 = top + 70 + (self.hs * 1.30 if self.header else 0) + self.size * 1.0
        return [(s, y0 + k * self.size * 1.36) for k, s in enumerate(self.lines)]

    def _tx(self):
        return self.x if self.align == "center" else self.x - self.w / 2 + 90

    def texts_for_check(self, res, t=None):
        out = []
        top = self.y - self.h / 2
        if self.header:
            out.append((self.header, self.hs, "condb", (self.x, top + 60 + self.hs)))
        for s, y in self._rows():
            w = kit.text_width(res, s, self.size, "serif", 0.0)
            out.append((s, self.size, "serif", (self._tx() + (0 if self.align == "center" else w / 2), y)))
        if self.footer:
            out.append((self.footer, self.fs, "condb", (self.x, self.y + self.h / 2 - 50)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.30 * a, 36, 18)
        c.drawRect(R, paint(PAPER, a))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.1), (80, 70, 50, 0.07)], None, a))
        c.drawRect(R.makeInset(30, 30), paint((200, 190, 170), 0.6 * a, stroke=3))
        top = R.top()
        if self.header:
            draw_text(c, res, self.header, self.x, top + 60 + self.hs, self.hs, "condb", MUTE, a, 0.06, "center")
        tx = self._tx()
        al = "center" if self.align == "center" else "left"
        for k, (s, y) in enumerate(self._rows()):
            for (hi_i, hi_t) in self.hi:
                if hi_i == k:
                    u = ease_out_cubic(ramp(t, hi_t, 0.5))
                    if u > 0:
                        w = kit.text_width(res, s, self.size, "serif", 0.0)
                        lx = tx - w / 2 if self.align == "center" else tx
                        c.drawRect(skia.Rect.MakeLTRB(lx - 20, y - self.size * 0.80, lx - 20 + (w + 40) * u, y + self.size * 0.25),
                                   paint(HILITE, 0.95 * a))
            draw_text(c, res, s, tx, y, self.size, "serif", INK, a, 0.0, al)
        if self.footer:
            draw_text(c, res, self.footer, self.x, R.bottom() - 50, self.fs, "condb", ACC_DK, a, 0.06, "center")
        c.restore()


class Rule(Item):
    """A straight line that draws on from a to b. Rule((x0, y0), (x1, y1), t_in, dur=0.5, width=12, rgb=INK, dash=None)"""
    z = 60

    def __init__(self, a, b, t_in, dur=0.5, width=12, rgb=None, dash=None, t_out=None, z=None, sfx=False, alpha=1.0):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.dur, self.wd, self.dash, self.alpha = a, b, dur, width, dash, alpha
        self.rgb = rgb if rgb is not None else INK

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.a, self.b
        return skia.Rect.MakeLTRB(min(x0, x1) - 200, min(y0, y1) - 200, max(x0, x1) + 200, max(y0, y1) + 200)

    def cues(self):
        return [("paint", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t) * self.alpha
        if u <= 0 or a <= 0:
            return
        (x0, y0), (x1, y1) = self.a, self.b
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap)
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
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t) * self.alpha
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
    """A bracket drawn on: a line from x0 to x1 at y with end ticks `tick` long (positive = down). vertical=True: from y0 to
    y1 at x (ticks to the left when tick < 0)."""
    z = 55

    def __init__(self, x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=ACC, t_out=None, z=None, sfx=True, vertical=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.tick, self.dur, self.wd, self.rgb, self.vertical = x0, x1, y, tick, dur, width, rgb, vertical

    def bounds(self, res):
        if self.vertical:
            return skia.Rect.MakeLTRB(self.y - abs(self.tick) - 200, min(self.x0, self.x1) - 200, self.y + abs(self.tick) + 200,
                                      max(self.x0, self.x1) + 200)
        return skia.Rect.MakeLTRB(min(self.x0, self.x1) - 200, self.y - abs(self.tick) - 200, max(self.x0, self.x1) + 200,
                                  self.y + abs(self.tick) + 200)

    def cues(self):
        return [("paint", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap)
        e = self.x0 + (self.x1 - self.x0) * u
        if self.vertical:
            X = self.y
            c.drawLine(X + self.tick, self.x0, X, self.x0, p)
            c.drawLine(X, self.x0, X, e, p)
            if u > 0.98:
                c.drawLine(X, self.x1, X + self.tick, self.x1, p)
            return
        c.drawLine(self.x0, self.y + self.tick, self.x0, self.y, p)
        c.drawLine(self.x0, self.y, e, self.y, p)
        if u > 0.98:
            c.drawLine(self.x1, self.y, self.x1, self.y + self.tick, p)


class Ring(Item):
    """A painted ring (stroke) drawn on clockwise from 12 o'clock. Ring(x, y, r, t_in, width=12, rgb=ACC)"""
    z = 45

    def __init__(self, x, y, r, t_in, width=12, rgb=ACC, dur=0.35, dash=None, ry=None, t_out=None, z=None, sfx=False):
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
    """A pulse from a point (something lands): two expanding rings. Ping(x, y, t_in, r=260, rings=2)"""
    z = 48

    def __init__(self, x, y, t_in, r=260, rings=2, t_out=None, z=None, sfx=True, rgb=ACC):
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
                c.drawCircle(self.x, self.y, rr, paint(self.rgb, 0.7 * (1 - u), stroke=max(6.0, self.r * 0.06)))


def wrap_words(res, text, size, width, font="serif", track=0.0):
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
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 255)])
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class Veil(Item):
    """Lets an old station sink back into the salt: the plain board drawn over a world rect at `strength`."""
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
        self.board.base(c, res, r, t, shadow=False)
        c.restore()


class Flash(Item):
    """A board is struck: a soft flash over it, a rose frame that grows and fades, a small shake (sound "stamp")."""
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
        p = paint((255, 250, 240), self.flash * fl); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawRect(r, p)
        s = 1 + 0.12 * ease_out_cubic(u)
        rr = skia.Rect.MakeXYWH(self.x - self.w * s / 2, self.y - self.h * s / 2, self.w * s, self.h * s)
        c.drawRect(rr, paint(ACC, 0.7 * fl, stroke=22))


def type_fade(it, t_fade, dur=0.5):
    """(for the finale) make the type an item draws itself fade from t_fade (the drawing stays)"""
    it.type_out = t_fade
    d0 = it.draw

    def draw(c, res, t, _d0=d0):
        k = 1 - ramp(t, t_fade, dur)
        old = _TYPE_A[0]
        _TYPE_A[0] = old * k
        try:
            _d0(c, res, t)
        finally:
            _TYPE_A[0] = old
    it.draw = draw
    return it


class Disclaimer(Item):
    """The honesty line fixed in the FRAME (not the world): one line at the top right, 23 px caps at 1080p, dark type on a soft
    white strip (inside the top 5 %, where no station content sits). Shown from L(first) to the finale's start (ctx.t_final);
    stage 4 decides on the finale."""
    z = 97

    def __init__(self, text, t_in, t_out=None, size_frac=0.0360, base_frac=0.050, right_frac=0.968):
        super().__init__(t_in, t_out, None, False)
        self.text, self.sf, self.bf, self.rf = text, size_frac, base_frac, right_frac

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.6)
        if a <= 0:
            return
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = H * self.sf
        y = H * self.bf
        w = kit.text_width(res, self.text, fs, "condb", 0.05)
        R = skia.Rect.MakeLTRB(W * self.rf - w - fs * 0.6, y - fs * 0.92, W * self.rf + fs * 0.6, y + fs * 0.40)
        c.drawRRect(skia.RRect.MakeRectXY(R, fs * 0.3, fs * 0.3), paint((252, 250, 244), 0.78 * a, blur=fs * 0.10))
        draw_text(c, res, self.text, W * self.rf, y, fs, "condb", INK, 0.92 * a, 0.05, "right")
        c.restore()
