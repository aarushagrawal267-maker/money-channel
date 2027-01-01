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
Written for L044 (stage 2, chapters II-III; appended at the END, nothing above changed):
    TickMark      a rose tick painted on (answer plates A in 2F, B in 3F)
    FileFolder    a plain manila office file (tab, cotton tie, a white typed label; rows grey until typed on; no emblem)
    PaintedBicycle a bicycle painted on the salt as a side-view pictogram (woven basket of pouch tops) riding keys xs=[(t, x)]
    PouchOutline  a dashed pouch outline painted on the salt (the top of a range; a spot where a pack will land)
    Slips         small money-back paper slips fluttering down onto targets
    CaseCard      a RecCard lying face down (two typed lines on its back, no figure) that flips over at flip_t
    StampMark     a rose rubber stamp slammed onto a card (double-ruled frame, worn)
    draw_figure / Figures   simple generic people painted as pictograms (no face, no likeness): stand / stir / scoop / give
    ShopCounter   a teak shop counter from above with plain pouches set on it one by one
    SoundArcs     painted sound-wave arcs that pulse (the jingle plate)
    RiverWash     a generic river-wash diagram on a tin sheet (river, stone, suds, a figure; jar_t: an oil/water jar whose oil
                  layer thins, NOT TO SCALE)
    RatioJar      (spare) the oil/water jar on its own
    draw_plant / PlantSplit   a factory pictogram that splits into small ones with dashed delivery lines (SCHEMATIC)
    CostStack     plain unlabelled teak blocks re-stacked wider and lower; a dashed rose line at the new top (NOT TO SCALE)
    DropPlate     a TinPlate set down (falls from a little above)
Written for L044 (stage 3, chapters IV-V; appended at the END, nothing above changed):
    load_maps / CoastMap   a coastline map on a tin sheet (maps44.json: Natural Earth land only, no borders): places with dots,
                  labels lit per line, plant pictograms; a dashed rose route drawing on (IV's Gujarat insets, V's route map)
    PanBeds       THIS world's own salt pans: beds marked out on the salt flood with brine and crystallise white; a rose line round
    TintHeap      a PowderHeap of any material (white, grey limestone with rock lumps, kraft-tinted), a typed tag, a rose ring,
                  pale=(alpha, t) laid out faint until t
    Drum          a plain steel drum from above (no label) with a typed tag
    PanGrid       THE PAN UNIT: n pans (float; the last part-filled), rows or columns (by="cols"), dug in a wave, segments
                  filling in order TRUE TO SCALE (a shared pan split in proportion), a rose rim round a segment
    CementBags    1 BAG = one unit: plain kraft bags set down one by one (the last cut to its fraction, a dashed outline)
    StakeRing     a pale ring and a rose arc drawn to a fraction (an ownership stake, screen only)
    MonthTicks    (spare) n small squares filled rose one after another (a span of months)
    FileFolderLand a FileFolder whose rows with a figure land at once (no type-on through a part of a date)
Written for L044 (stage 4, chapter VI and the finale; appended at the END, nothing above changed):
    Scaled        draws another item scaled (and optionally rotated) into the world: the finale's kilos, heaps, pouch and tin
                  sheet keep their close-up detail in the whole-world view (L043's Scaled, with rot=)
    BloomPool     a GENERIC diagram on a tin sheet (side-on): a plain pouch tips powder into a drain pipe, grey water runs into a
                  pond; from bloom_t foam gathers at the inflow and olive algal patches spread over the water (NO particular lake)
    PanStrike     rose strokes struck across a PanGrid's pans one after another (a charge written down: the pans it fills)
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


# ====================================================================== stage 2 (chapters II-III, 1 Jan 2027 UTC): new items only
# (nothing above this line changed: chapter I draws exactly as before)

class TickMark(Item):
    """(stage 2) a rose tick painted on at t_in (two strokes): (x, y) = its lowest point, s = its height (answer plates A, B)"""
    z = 62

    def __init__(self, x, y, s, t_in, width=18.0, rgb=ACC, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.wd, self.rgb = x, y, s, width, rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s, self.y - self.s * 1.5, self.s * 2.5, self.s * 2)

    def cues(self):
        return [("paint", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, 0.35)
        if a <= 0 or u <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd)
        ax, ay = self.x - self.s * 0.42, self.y - self.s * 0.45
        bx, by = self.x + self.s * 0.75, self.y - self.s * 1.15
        u1, u2 = clamp(u / 0.35), clamp((u - 0.35) / 0.65)
        path = skia.Path(); path.moveTo(ax, ay)
        path.lineTo(ax + (self.x - ax) * u1, ay + (self.y - ay) * u1)
        if u2 > 0:
            path.lineTo(self.x + (bx - self.x) * u2, self.y + (by - self.y) * u2)
        c.drawPath(path, p)


class FileFolder(Item):
    """(stage 2) a plain manila office file lying on the salt: a tab, a cotton tie through a grommet, a white label with a typed
    header and rows (no emblem, no photo, no likeness). rows = [(text, size, font, rgb, lit_t)]: a grey typed-row placeholder until
    lit, then the text types on. (x, y) = centre."""
    z = 38

    def __init__(self, x, y, w, h, t_in, header, rows, rot=0.0, pad=90.0, gap=1.42, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.header, self.rows, self.rot, self.pad, self.gap = x, y, w, h, header, list(rows), rot, pad, gap

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("paint", r[4], 0.25, {}) for r in self.rows if self.sfx and r[4] is not None and r[4] > self.t_in + 0.2][:2]

    def _lay(self):
        L_ = skia.Rect.MakeXYWH(self.x - self.w / 2 + 60, self.y - self.h / 2 + 90, self.w - 120, self.h - 140)
        y = L_.top() + 100
        out = [("H", self.header, 74, "condb", MUTE, None, y)]
        y += 30
        for (s, size, font, rgb, lit_t) in self.rows:
            y += size * self.gap
            out.append(("R", s, size, font, rgb, lit_t, y))
        return L_, out

    def texts_for_check(self, res, t=None):
        L_, rows = self._lay()
        tx = L_.left() + self.pad - 40
        out = []
        for (k, s, size, font, rgb, lit_t, y) in rows:
            if k == "R" and t is not None and lit_t is not None and t < lit_t + 0.3:
                continue
            w = kit.text_width(res, s, size, font, 0.03)
            out.append((s, size, font, (tx + w / 2, y)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        back = R.makeOffset(22, -26)
        drop(c, R.makeOutset(10, 10), 0.36 * a, 40, 18)
        c.drawRect(back, paint(CARD_SH, a))
        tab = skia.Rect.MakeXYWH(R.left() + 60, R.top() - 90, 520, 110)
        c.drawRoundRect(tab, 26, 26, paint(CARD, a))
        c.drawRect(R, paint(CARD, a))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.18), (0, 0, 0, 0.0), (110, 80, 40, 0.14)], None, a))
        c.drawRect(R.makeInset(14, 14), paint(CARD_SH, 0.7 * a, stroke=4))
        # a cotton tie through a grommet on the right edge
        gx, gy = R.right() - 70, self.y
        c.drawCircle(gx, gy, 22, paint((120, 100, 70), a, stroke=7))
        tie = skia.Path(); tie.moveTo(gx, gy); tie.cubicTo(gx + 60, gy + 80, gx + 20, gy + 180, gx + 90, gy + 260)
        c.drawPath(tie, paint((236, 232, 222), a, stroke=12))
        c.drawPath(tie, paint((170, 160, 146), 0.6 * a, stroke=3))
        L_, rows = self._lay()
        c.drawRect(L_.makeOffset(6, 8), paint(SH, 0.12 * a, blur=6))
        c.drawRect(L_, paint((250, 248, 242), a))
        c.drawRect(L_.makeInset(12, 12), paint((206, 198, 184), 0.7 * a, stroke=3))
        tx = L_.left() + self.pad - 40
        for (k, s, size, font, rgb, lit_t, y) in rows:
            if k == "H":
                draw_text(c, res, s, tx, y, size, font, rgb, a, 0.06, "left")
                c.drawLine(tx, y + 26, L_.right() - 50, y + 26, paint((196, 188, 176), a, stroke=4))
                continue
            v = 1.0 if lit_t is None else ramp(t, lit_t, 0.35)
            w = kit.text_width(res, s, size, font, 0.03) if res is not None else len(s) * size * 0.5
            if v < 1:
                c.drawRoundRect(skia.Rect.MakeXYWH(tx, y - size * 0.62, w * (1 - v), size * 0.50), 8, 8,
                                paint((214, 208, 198), a))
            if v > 0:
                n = int(len(s) * v + 0.999)
                draw_text(c, res, s[:n], tx, y, size, font, rgb, a, 0.03, "left")
        c.restore()


class PaintedBicycle(Item):
    """(stage 2) a bicycle painted on the salt as a side-view pictogram (like a cycle-lane marking): two spoked wheels, the frame,
    saddle and handlebar, a woven basket on the rear carrier with plain pouch tops in it. It rides along xs = [(t, x)] on the
    ground line y (the wheels turn with the distance). facing = -1 rides LEFT. size = overall length."""
    z = 36

    def __init__(self, xs, y, size, t_in, facing=-1, rgb=INK, t_out=None, z=None, sfx=False, load=3):
        super().__init__(t_in, t_out, z, sfx)
        self.xs, self.y, self.S, self.facing, self.rgb, self.load = list(xs), y, size, facing, rgb, load

    def x_at(self, t):
        return _keyed(self.xs, t, ease=False)

    def bounds(self, res):
        xs = [v for _, v in self.xs]
        return skia.Rect.MakeLTRB(min(xs) - self.S, self.y - self.S, max(xs) + self.S, self.y + 200)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        S = self.S
        x = self.x_at(t)
        R = S * 0.21
        c.save(); c.translate(x, self.y); c.scale(-1.0 if self.facing < 0 else 1.0, 1.0)
        ink = paint(self.rgb, a, stroke=S * 0.030)
        thin = paint(self.rgb, 0.55 * a, stroke=S * 0.010)
        dist = abs(x - self.xs[0][1])
        ang = dist / R
        hubs = [(-S * 0.33, -R), (S * 0.33, -R)]
        for (hx, hy) in hubs:
            c.drawCircle(hx, hy, R, ink)
            c.drawCircle(hx, hy, R * 0.86, paint(self.rgb, 0.35 * a, stroke=S * 0.008))
            for k in range(8):
                th = ang + k * math.pi / 4
                c.drawLine(hx, hy, hx + math.cos(th) * R * 0.86, hy + math.sin(th) * R * 0.86, thin)
            c.drawCircle(hx, hy, S * 0.018, paint(self.rgb, a))
        bb = (0.0, -R)
        seat = (-S * 0.07, -R - S * 0.36)
        head = (S * 0.24, -R - S * 0.34)
        for (p0, p1) in ((hubs[0], bb), (bb, seat), (seat, hubs[0]), (seat, head), (head, bb), (head, hubs[1])):
            c.drawLine(p0[0], p0[1], p1[0], p1[1], ink)
        c.drawLine(seat[0] - S * 0.06, seat[1] - S * 0.03, seat[0] + S * 0.06, seat[1] - S * 0.03, paint(self.rgb, a, stroke=S * 0.040))
        c.drawLine(head[0], head[1], head[0] + S * 0.02, head[1] - S * 0.09, ink)
        c.drawLine(head[0] + S * 0.02, head[1] - S * 0.09, head[0] + S * 0.10, head[1] - S * 0.10, ink)
        c.drawCircle(bb[0], bb[1], S * 0.04, paint(self.rgb, a, stroke=S * 0.016))
        # the rear carrier and its woven basket, plain pouch tops showing
        ry = -R - S * 0.20
        c.drawLine(-S * 0.52, ry, -S * 0.10, ry, ink)
        c.drawLine(-S * 0.33, -R, -S * 0.40, ry, thin)
        B = skia.Rect.MakeLTRB(-S * 0.54, ry - S * 0.22, -S * 0.12, ry)
        for j in range(self.load):
            P = skia.Rect.MakeXYWH(B.left() + S * (0.04 + 0.12 * j), B.top() - S * 0.07, S * 0.10, S * 0.12)
            c.drawRoundRect(P, S * 0.015, S * 0.015, paint((250, 250, 247), a))
            c.drawRoundRect(P, S * 0.015, S * 0.015, paint(self.rgb, 0.8 * a, stroke=S * 0.008))
        c.drawRect(B, paint(KRAFT, a))
        for k in range(1, 6):
            xx = B.left() + B.width() * k / 6
            c.drawLine(xx, B.top(), xx, B.bottom(), paint((150, 116, 70), a, stroke=S * 0.008))
        for k in range(1, 3):
            yy = B.top() + B.height() * k / 3
            c.drawLine(B.left(), yy, B.right(), yy, paint((150, 116, 70), a, stroke=S * 0.008))
        c.drawRect(B, paint(self.rgb, a, stroke=S * 0.016))
        c.restore()


class PouchOutline(Item):
    """(stage 2) the dashed outline of a plain pouch painted on the salt at t_in (the top of a range: 'up to 20')"""
    z = 33

    def __init__(self, x, y, w, h, t_in, rgb=ACC, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rgb = x, y, w, h, rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        p = paint(self.rgb, 0.9 * a, stroke=max(4.0, self.w * 0.045))
        p.setPathEffect(skia.DashPathEffect.Make([self.w * 0.14, self.w * 0.10], 0))
        c.drawRoundRect(R, self.w * 0.10, self.w * 0.10, p)
        c.drawLine(R.left() + self.w * 0.08, R.top() + self.h * 0.12, R.right() - self.w * 0.08, R.top() + self.h * 0.12, p)


class Slips(Item):
    """(stage 2) small paper slips (a rose stripe, grey typed rows) fluttering down onto the salt: slips = [(x, y, t_land, rot)];
    each drops about 520 px with a sway over 0.7 s before t_land, then lies still. w x h = a slip's size."""
    z = 41

    def __init__(self, slips, w, h, t_in, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.slips, self.w, self.h = list(slips), w, h

    def bounds(self, res):
        xs = [s[0] for s in self.slips]; ys = [s[1] for s in self.slips]
        return skia.Rect.MakeLTRB(min(xs) - 600, min(ys) - 900, max(xs) + 600, max(ys) + 400)

    def cues(self):
        return [("paper", self.slips[0][2] - 0.5, 0.3, {"dur": 1.2})] if self.sfx else []

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0:
            return
        for k, (x, y, tl, rot) in enumerate(self.slips):
            u = ramp(t, tl - 0.7, 0.7)
            if u <= 0:
                continue
            e = ease_out_cubic(u)
            sway = math.sin(u * math.pi * 2.2 + k) * 90 * (1 - e)
            yy = y - 520 * (1 - e)
            rr = rot + math.sin(u * math.pi * 3 + k * 0.7) * 35 * (1 - e)
            sc = 1 + 0.25 * (1 - e)
            a = a0 * clamp(u * 3)
            c.save(); c.translate(x + sway, yy); c.rotate(rr); c.scale(sc, sc)
            R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
            drop(c, R, 0.28 * a * e, 16 + 50 * (1 - e), 8)
            c.drawRect(R, paint(PAPER, a))
            c.drawRect(skia.Rect.MakeXYWH(R.left(), R.top(), self.w, self.h * 0.22), paint(ACC, 0.9 * a))
            for j in range(3):
                yy2 = R.top() + self.h * (0.42 + 0.17 * j)
                c.drawLine(R.left() + self.w * 0.12, yy2, R.right() - self.w * (0.12 + 0.18 * (j == 2)), yy2,
                           paint((176, 170, 160), a, stroke=max(3.0, self.h * 0.05)))
            c.drawRect(R, paint((200, 192, 178), a, stroke=2))
            c.restore()


class CaseCard(RecCard):
    """(stage 2) a RECREATION card that lies FACE DOWN (its back: plain card stock with two typed lines and no figure) and flips
    over at flip_t (0.4 s), showing its front (RecCard). back = (line 1, line 2)."""

    def __init__(self, x, y, w, h, t_in, lines, flip_t, back=("", ""), **k):
        super().__init__(x, y, w, h, t_in, lines, **k)
        self.flip_t, self.back = flip_t, back

    def cues(self):
        return ([("paper", self.flip_t, 0.35, {})] if self.sfx else []) + super().cues()

    def texts_for_check(self, res, t=None):
        if t is not None and t < self.flip_t + 0.4:
            return [(self.back[0], 96, "head", (self.x, self.y - 20)), (self.back[1], 80, "condb", (self.x, self.y + 100))]
        return super().texts_for_check(res, t)

    def draw(self, c, res, t):
        u = ramp(t, self.flip_t, 0.4)
        sx = max(0.02, abs(math.cos(math.pi * u)))
        c.save(); c.translate(self.x, self.y); c.scale(sx, 1.0 + 0.04 * math.sin(math.pi * u)); c.translate(-self.x, -self.y)
        if u >= 0.5:
            super().draw(c, res, t)
        else:
            a = self.fade(t) * ramp(t, self.t_in, 0.35)
            if a > 0:
                c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
                R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
                drop(c, R, 0.30 * a, 36, 18)
                c.drawRect(R, paint((236, 226, 204), a))
                c.drawRect(R.makeInset(30, 30), paint((196, 180, 150), 0.7 * a, stroke=4))
                for j in range(9):
                    yy = R.top() + 60 + j * (self.h - 120) / 8
                    c.drawLine(R.left() + 50, yy, R.right() - 50, yy, paint((216, 204, 180), 0.5 * a, stroke=3))
                draw_text(c, res, self.back[0], self.x, self.y - 20, 96, "head", INK, a, 0.04, "center")
                draw_text(c, res, self.back[1], self.x, self.y + 100, 80, "condb", MUTE, a, 0.06, "center")
                c.restore()
        c.restore()


class StampMark(Item):
    """(stage 2) a rose rubber stamp slammed onto a card at t_in: a double-ruled frame round the text (Cambay), slightly rotated
    and worn; it lands from 1.35x scale in 0.18 s. (x, y) = centre (baseline of the text + size * 0.35)."""
    z = 70

    def __init__(self, text, x, y, size, t_in, rot=-4.0, rgb=ACC, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.text, self.x, self.y, self.size, self.rot, self.rgb = text, x, y, size, rot, rgb

    def _w(self, res):
        return kit.text_width(res, self.text, self.size, "head", 0.04)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 2600, self.y - self.size * 2, 5200, self.size * 4)

    def cues(self):
        return [("stamp", self.t_in, 0.6, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.18, 5, 0.2)]

    def texts_for_check(self, res, t=None):
        return [(self.text, self.size, "head", (self.x, self.y + self.size * 0.35))]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, 0.18)
        if a <= 0 or u <= 0:
            return
        s = 1.35 - 0.35 * ease_out_cubic(u)
        w = self._w(res) if res is not None else len(self.text) * self.size * 0.6
        R = skia.Rect.MakeXYWH(self.x - w / 2 - self.size * 0.45, self.y - self.size * 0.72, w + self.size * 0.9, self.size * 1.44)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s); c.translate(-self.x, -self.y)
        c.saveLayerAlpha(R.makeOutset(40, 40), int(255 * a * clamp(u * 2) * 0.92))
        c.drawRoundRect(R, 18, 18, paint(self.rgb, 1.0, stroke=self.size * 0.09))
        c.drawRoundRect(R.makeInset(self.size * 0.16, self.size * 0.16), 12, 12, paint(self.rgb, 1.0, stroke=self.size * 0.035))
        draw_text(c, res, self.text, self.x, self.y + self.size * 0.35, self.size, "head", self.rgb, 1.0, 0.04, "center")
        wp = paint((0, 0, 0), 1.0); wp.setBlendMode(skia.BlendMode.kDstOut)
        for k in range(140):
            hx = R.left() + R.width() * _hash(k * 3.1 + 0.7)
            hy = R.top() + R.height() * _hash(k * 5.3 + 1.9)
            c.drawCircle(hx, hy, 3 + 7 * _hash(k * 1.7), wp)
        c.restore()
        c.restore()


def draw_figure(c, x, y, h, pose="stand", facing=1, rgb=INK, a=1.0, ph=0.0):
    """a simple generic person painted as a pictogram (no face, no likeness): round head, rounded body, line limbs.
    (x, y) = between the feet on the ground; h = height. pose: 'stand', 'stir' (both arms forward-down), 'scoop' (one arm out and
    down, one up), 'give' (one arm forward, level). ph (0..1) moves the arms a little."""
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.scale(facing, 1.0)
    lw = h * 0.085
    p = paint(rgb, a, stroke=lw)
    hr = h * 0.095
    c.drawCircle(0, -h + hr, hr, paint(rgb, a))
    sy, hy = -h + hr * 2 + h * 0.04, -h * 0.42                      # shoulders, hips
    body = skia.Rect.MakeLTRB(-h * 0.10, sy, h * 0.10, hy)
    c.drawRoundRect(body, h * 0.08, h * 0.08, paint(rgb, a))
    c.drawLine(-h * 0.05, hy, -h * 0.10, 0, p)
    c.drawLine(h * 0.05, hy, h * 0.10, 0, p)
    sh = (0, sy + h * 0.04)
    sw = math.sin(ph * math.pi * 2) * 0.06
    if pose == "stir":
        for dy in (0.0, 0.05):
            c.drawLine(sh[0], sh[1] + h * dy, h * (0.30 + sw), -h * (0.50 - dy - sw), p)
    elif pose == "scoop":
        c.drawLine(sh[0], sh[1], h * (0.32 + sw), -h * (0.40 + sw), p)
        c.drawLine(sh[0], sh[1], -h * 0.14, -h * 0.52, p)
    elif pose == "give":
        c.drawLine(sh[0], sh[1], h * 0.36, sh[1] + h * 0.02, p)
        c.drawLine(sh[0], sh[1], -h * 0.12, -h * 0.50, p)
    else:
        c.drawLine(sh[0], sh[1], h * 0.14, -h * 0.48, p)
        c.drawLine(sh[0], sh[1], -h * 0.14, -h * 0.48, p)
    c.restore()


class Figures(Item):
    """(stage 2) simple generic people painted on the salt (pictograms; see draw_figure): figs = [(x, y, h, pose, lit_t, facing)];
    GHOST-pale before lit_t, inked after; 'stir' / 'scoop' arms move for 2 s after lit_t. Many hands: never a portrait."""
    z = 35

    def __init__(self, figs, t_in, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.figs = list(figs)

    def bounds(self, res):
        xs = [f[0] for f in self.figs]; ys = [f[1] for f in self.figs]; hh = max(f[2] for f in self.figs)
        return skia.Rect.MakeLTRB(min(xs) - hh, min(ys) - hh * 1.3, max(xs) + hh, max(ys) + hh * 0.3)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for (x, y, h, pose, lit_t, facing) in self.figs:
            v = ramp(t, lit_t, 0.3)
            ph = clamp((t - lit_t) / 2.0) * 3.0 if pose in ("stir", "scoop") and t > lit_t else 0.0
            draw_figure(c, x, y, h, pose, facing, _mix((200, 194, 184), INK, v), a, ph)


class ShopCounter(Item):
    """(stage 2) a teak shop counter seen from above (planks, a front lip, a shadow) with plain pouches set on it one by one:
    stock = [(x_offset, t)] (pouches w x h). (x, y) = centre."""
    z = 33

    def __init__(self, x, y, w, h, t_in, stock, pw=150, ph=190, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.stock, self.pw, self.ph = x, y, w, h, list(stock), pw, ph

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 2, self.w * 2, self.h * 4)

    def cues(self):
        return [("tick", t, 0.2, {}) for (_dx, t) in self.stock if self.sfx and t > 0.1]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.40 * a, 46, 18)
        c.drawRect(R, paint(TEAK, a))
        if k > 0.05:
            _fill_tex(c, R, teak_tex(), 600.0, a, off=(R.left(), R.top()))
        c.drawRect(skia.Rect.MakeLTRB(R.left(), R.bottom() - 40, R.right(), R.bottom()), paint(TEAK_DK, a))
        c.drawRect(R, paint(TEAK_LT, 0.5 * a, stroke=6))
        for (dx, tt) in self.stock:
            u = ramp(t, tt, 0.3)
            if u <= 0:
                continue
            dy = (1 - ease_out_back(u)) * -self.ph * 0.5
            draw_pack(c, None, self.x + dx, self.y - self.ph * 0.08 + dy, self.pw, self.ph, "pouch", a * clamp(u * 2), 0.0, 0.0, k, (), 60, 1.0)


class SoundArcs(Item):
    """(stage 2) painted sound-wave arcs (a dot and three arcs) that pulse outward from t_pulse for dur: 'aired'"""
    z = 40

    def __init__(self, x, y, r, t_in, t_pulse, dur=1.6, rgb=ACC, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.tp, self.dur, self.rgb = x, y, r, t_pulse, dur, rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 2, self.y - self.r * 2, self.r * 4, self.r * 4)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.drawCircle(self.x, self.y, self.r * 0.16, paint(self.rgb, a))
        on = 0 <= t - self.tp < self.dur
        for k in range(3):
            rr = self.r * (0.42 + 0.29 * k)
            al = 0.45
            if on:
                ph = ((t - self.tp) * 2.2 - k * 0.25) % 1.0
                al = 0.45 + 0.55 * (1 - ph)
            elif t >= self.tp + self.dur:
                al = 1.0
            R = skia.Rect.MakeXYWH(self.x - rr, self.y - rr, rr * 2, rr * 2)
            pth = skia.Path(); pth.addArc(R, -42, 84)
            c.drawPath(pth, paint(self.rgb, a * al, stroke=self.r * 0.08))


class RiverWash(Item):
    """(stage 2) a GENERIC river-wash diagram painted on a tin sheet (side-on): a river band with drifting ripples along the
    bottom, the bank above it, a flat washing stone with a folded cloth and suds, a simple figure kneeling at the water's edge.
    (x, y) = centre, w x h. lit_t: the sheet inks from pale to full."""
    z = 36

    def __init__(self, x, y, w, h, t_in, lit_t, jar_t=None, labels=("OIL", "WATER"), t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.jar_t, self.labels = x, y, w, h, lit_t, jar_t, labels

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def _jar(self):
        """the small jar painted in the sheet's top right (oil above water); its label positions"""
        jw, jh = self.w * 0.16, self.h * 0.40
        J = skia.Rect.MakeXYWH(self.x + self.w / 2 - jw - 70, self.y - self.h / 2 + 50, jw, jh)
        return J, (J.left() - 30, J.top() + jh * 0.21), (J.left() - 30, J.top() + jh * 0.70)

    def texts_for_check(self, res, t=None):
        if self.jar_t is None:
            return []
        J, (ox, oy), (wx, wy) = self._jar()
        out = []
        for s_, (px, py) in zip(self.labels, ((ox, oy), (wx, wy))):
            w = kit.text_width(res, s_, 76, "head", 0.03)
            out.append((s_, 76, "head", (px - w / 2, py + 26)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        v = ramp(t, self.lit_t, 0.5)
        if self.jar_t is not None:
            self._draw_jar(c, res, t, a, v)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R.makeOutset(24, 24), 0.42 * a, 44, 20)
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(26, 26), 30, 30), paint(TIN_EDGE, a))
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, 16, 16), skia.ClipOp.kIntersect, True)
        if k > 0.05:
            _fill_tex(c, R, tin_tex(), 1024.0, a, off=(R.left(), R.top()))
        else:
            c.drawRect(R, paint(TIN, a))
        # the river: a band along the bottom (brine colour), ripples drifting
        wy = R.top() + self.h * 0.60
        W_ = skia.Rect.MakeLTRB(R.left(), wy, R.right(), R.bottom())
        c.drawRect(W_, paint(_mix((214, 218, 214), BRINE_LT, v), a))
        wave = skia.Path(); wave.moveTo(R.left(), wy)
        n = 14
        for i in range(n + 1):
            xx = R.left() + self.w * i / n
            wave.lineTo(xx, wy + math.sin(i * 1.3 + t * 1.5) * 10)
        c.drawPath(wave, paint(_mix((196, 192, 186), BRINE_DK, v), a, stroke=10))
        for j in range(6):
            ph = ((t * 0.08 + j / 6) % 1.0)
            xx = R.left() + self.w * ph
            yy = wy + self.h * (0.12 + 0.09 * (j % 3))
            c.drawLine(xx, yy, xx + self.w * 0.10, yy, paint(_mix((200, 200, 196), BRINE_DK, v), 0.7 * a, stroke=7))
        # the bank, a flat washing stone half in the water, a folded cloth and suds
        sx, sy = R.left() + self.w * 0.56, wy + 14
        stone = skia.Rect.MakeXYWH(sx - self.w * 0.17, sy - self.h * 0.07, self.w * 0.34, self.h * 0.10)
        c.drawRoundRect(stone, 26, 26, paint(_mix((206, 202, 196), STEEL, v), a))
        c.drawRoundRect(stone, 26, 26, paint(_mix((190, 186, 180), INK, v), a, stroke=9))
        cloth = skia.Rect.MakeXYWH(sx - self.w * 0.06, stone.top() - self.h * 0.06, self.w * 0.15, self.h * 0.06)
        c.drawRoundRect(cloth, 10, 10, paint(_mix((214, 210, 204), (246, 244, 238), v), a))
        c.drawRoundRect(cloth, 10, 10, paint(_mix((190, 186, 180), INK, v), a, stroke=7))
        for j in range(7):
            bx = sx + self.w * (-0.14 + 0.05 * j) + math.sin(t * 2 + j) * 6
            by = stone.top() - self.h * (0.02 + 0.03 * (j % 3)) - ((t * 30 + j * 17) % 40)
            c.drawCircle(bx, by, 10 + 5 * (j % 2), paint(_mix((200, 196, 190), INK, v), 0.8 * a, stroke=5))
        c.restore()
        # a simple figure kneeling on the bank, washing (pictogram, generic)
        fx, fy = R.left() + self.w * 0.24, wy + 4
        draw_figure(c, fx, fy, self.h * 0.40, "stir", 1, _mix((196, 190, 180), INK, v), a, clamp(t - self.lit_t) % 1.0)
        if self.jar_t is not None:
            self._draw_jar(c, res, t, a, v, top=True)

    def _draw_jar(self, c, res, t, a, v, top=False):
        """the ratio jar: water below, oil above; from jar_t the oil layer thins (the ratio reduced; NOT TO SCALE)"""
        if not top:
            return
        J, (ox, oy), (wx, wy) = self._jar()
        f = 0.36 + (0.13 - 0.36) * ease_in_out(ramp(t, self.jar_t, 0.8))
        I = J.makeInset(14, 14)
        full = I.top() + I.height() * 0.12
        mid = full + I.height() * 0.88 * f
        c.drawRoundRect(J, 30, 30, paint((246, 248, 248), a))
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(I, 20, 20), skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeLTRB(I.left(), mid, I.right(), I.bottom() + 20), paint(_mix((214, 218, 214), BRINE_LT, v), a))
        c.drawRect(skia.Rect.MakeLTRB(I.left(), full, I.right(), mid), paint(_mix((222, 214, 196), (226, 196, 120), v), a))
        c.drawLine(I.left(), mid, I.right(), mid, paint(_mix((190, 186, 180), BRINE_DK, v), a, stroke=6))
        c.restore()
        c.drawRoundRect(J, 30, 30, paint(_mix((190, 186, 180), INK, v), a, stroke=12))
        c.drawLine(J.left() + 24, J.top(), J.right() - 24, J.top(), paint(_mix((190, 186, 180), INK, v), a, stroke=18))
        for s_, (px, py) in zip(self.labels, ((ox, oy), (wx, wy))):
            draw_text(c, res, s_, px, py + 26, 76, "head", _mix((190, 186, 180), INK, v), a, 0.03, "right")


class RatioJar(Item):
    """(stage 2) a glass jar from the side, painted as a diagram: water below, a layer of oil on top; from thin_t the oil layer
    thins (the ratio reduced; NOT TO SCALE). (x, y) = centre, w x h. Labels are separate."""
    z = 37

    def __init__(self, x, y, w, h, t_in, thin_t, oil0=0.34, oil1=0.14, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.thin_t, self.oil0, self.oil1 = x, y, w, h, thin_t, oil0, oil1

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def oil_top(self, t):
        f = self.oil0 + (self.oil1 - self.oil0) * ease_in_out(ramp(t, self.thin_t, 0.8))
        full = 0.80
        base = self.y + self.h / 2 - 20
        inner = self.h - 60
        return base - inner * full, base - inner * (full - f), base

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRoundRect(R.makeOffset(14, 18), 40, 40, paint(SH, 0.25 * a, blur=14))
        c.drawRoundRect(R, 40, 40, paint((238, 242, 242), 0.85 * a))
        top, mid, base = self.oil_top(t)
        I = R.makeInset(22, 22)
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(I, 26, 26), skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeLTRB(I.left(), mid, I.right(), base + 40), paint(BRINE_LT, a))
        c.drawRect(skia.Rect.MakeLTRB(I.left(), top + (mid - top) * 0, I.right(), mid), paint((226, 196, 120), a))
        c.drawLine(I.left(), mid, I.right(), mid, paint(BRINE_DK, a, stroke=6))
        c.drawLine(I.left(), top, I.right(), top, paint((150, 116, 50), a, stroke=6))
        c.restore()
        c.drawRoundRect(R, 40, 40, paint(INK, a, stroke=14))
        c.drawLine(R.left() + 40, R.top(), R.right() - 40, R.top(), paint(INK, a, stroke=20))


def draw_plant(c, x, y, s, a=1.0, rgb=INK, fill=(244, 242, 236)):
    """a generic factory pictogram from the side, painted: a block with a saw-tooth roof and a chimney; (x, y) = base centre, s = width"""
    if a <= 0:
        return
    h = s * 0.55
    p = skia.Path()
    p.moveTo(x - s / 2, y); p.lineTo(x - s / 2, y - h)
    n = 3
    for i in range(n):
        x0 = x - s / 2 + s * 0.78 * i / n
        p.lineTo(x0 + s * 0.78 / n, y - h - s * 0.18); p.lineTo(x0 + s * 0.78 / n, y - h)
    p.lineTo(x + s * 0.28, y - h); p.lineTo(x + s * 0.28, y - h - s * 0.42); p.lineTo(x + s * 0.40, y - h - s * 0.42)
    p.lineTo(x + s * 0.40, y - h); p.lineTo(x + s / 2, y - h); p.lineTo(x + s / 2, y); p.close()
    c.drawPath(p, paint(fill, a))
    c.drawPath(p, paint(rgb, a, stroke=max(4.0, s * 0.045)))
    for i in range(3):
        wx = x - s * 0.36 + s * 0.24 * i
        c.drawRect(skia.Rect.MakeXYWH(wx, y - h * 0.62, s * 0.12, h * 0.26), paint(rgb, 0.8 * a))


class PlantSplit(Item):
    """(stage 2) one big plant (a factory pictogram painted on the salt) that splits at split_t into len(dests) small ones gliding
    out to their places (0.9 s), dashed delivery lines drawing on to small pouch dots beyond each (decentralised: SCHEMATIC,
    NOT A MAP). (x, y) = the big plant's base centre, s = its width; dests = [(x, y)] the small plants' base centres."""
    z = 36

    def __init__(self, x, y, s, t_in, split_t, dests, s_small=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.split_t, self.dests = x, y, s, split_t, list(dests)
        self.ss = s_small or s * 0.42

    def bounds(self, res):
        xs = [d[0] for d in self.dests] + [self.x]; ys = [d[1] for d in self.dests] + [self.y]
        return skia.Rect.MakeLTRB(min(xs) - self.s, min(ys) - self.s, max(xs) + self.s, max(ys) + self.s * 0.6)

    def cues(self):
        return [("slide", self.split_t, 0.35, {"dur": 0.9})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.split_t, 0.9))
        if u <= 0:
            draw_plant(c, self.x, self.y, self.s, a)
            return
        if u < 0.35:
            draw_plant(c, self.x, self.y, self.s * (1 - u * 1.2), a * (1 - u / 0.35))
        for k, (dx, dy) in enumerate(self.dests):
            xx = self.x + (dx - self.x) * u
            yy = self.y + (dy - self.y) * u
            draw_plant(c, xx, yy, self.ss, a * clamp(u * 3))
            w = ramp(t, self.split_t + 0.9 + 0.08 * k, 0.5)
            if w > 0:                                         # a dashed delivery line out of the plant's side to a plain pouch
                sgn = 1.0 if dx >= self.x else -1.0
                ex, ey = dx + sgn * self.ss * 0.52, dy - self.ss * 0.22
                tx_ = dx + sgn * self.ss * 1.05
                p = paint(ACC, 0.9 * a, stroke=8); p.setPathEffect(skia.DashPathEffect.Make([22.0, 16.0], 0))
                c.drawLine(ex, ey, ex + (tx_ - ex) * w, ey, p)
                if w >= 1:
                    draw_pack(c, None, tx_ + sgn * self.ss * 0.12, ey, self.ss * 0.26, self.ss * 0.32, "white", a, 0.0, 0.0, 1.0, (), 60, 1.0)


class CostStack(Item):
    """(stage 2) a stack of plain teak blocks (UNLABELLED: a DIAGRAM, NOT TO SCALE) re-stacked at t_re: the same blocks slide into
    a wider, lower arrangement (cols x rows), and a dashed rose line marks the new top (drawn from t_re + 0.9). (x, base_y) = the
    stack's base centre; n blocks of bw x bh."""
    z = 35

    def __init__(self, x, base_y, n, bw, bh, t_in, t_re, cols=3, line_w=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.base, self.n, self.bw, self.bh, self.t_re, self.cols = x, base_y, n, bw, bh, t_re, cols
        self.line_w = line_w or bw * cols + 200

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.line_w, self.base - self.n * self.bh - 300, self.x + self.line_w, self.base + 200)

    def cues(self):
        return [("slide", self.t_re, 0.35, {"dur": 1.0})] if self.sfx else []

    def _pos(self, i, u):
        g = 14
        x0, y0 = self.x, self.base - (i + 0.5) * (self.bh + g)
        col, row = i % self.cols, i // self.cols
        x1 = self.x + (col - (self.cols - 1) / 2) * (self.bw + g)
        y1 = self.base - (row + 0.5) * (self.bh + g)
        ui = ease_in_out(clamp(u * 1.6 - 0.1 * (self.n - 1 - i) / max(1, self.n - 1) * 0.6))
        arc = math.sin(ui * math.pi) * 120
        return x0 + (x1 - x0) * ui, y0 + (y1 - y0) * ui - arc

    def top_after(self):
        rows = int(math.ceil(self.n / self.cols))
        return self.base - rows * (self.bh + 14)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        u = ramp(t, self.t_re, 1.0)
        for i in range(self.n):
            xx, yy = self._pos(i, u)
            R = skia.Rect.MakeXYWH(xx - self.bw / 2, yy - self.bh / 2, self.bw, self.bh)
            drop(c, R, 0.35 * a, 26, 10)
            c.drawRect(R, paint(TEAK_LT, a))
            if k > 0.05:
                _fill_tex(c, R, teak_tex(), 500.0, 0.85 * a, off=(R.left() + i * 97, R.top()))
            c.drawRect(R, paint(TEAK_DK, a, stroke=8))
        v = ramp(t, self.t_re + 0.9, 0.4)
        if v > 0:
            ty = self.top_after() - 10
            p = paint(ACC, a, stroke=12); p.setPathEffect(skia.DashPathEffect.Make([36.0, 22.0], 0))
            c.drawLine(self.x - self.line_w / 2, ty, self.x - self.line_w / 2 + self.line_w * ease_out_cubic(v), ty, p)


class DropPlate(TinPlate):
    """(stage 2) a TinPlate SET DOWN at t_in: it falls from a little above (scale 1.10 -> 1, the shadow tightening) in 0.35 s,
    sound "plate" (a card set down). Same arguments as TinPlate."""

    def cues(self):
        return ([("plate", self.t_in, 0.4, {})] if self.sfx else []) + super().cues()

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.35))
        if u <= 0:
            return
        s = 1.10 - 0.10 * u
        c.save(); c.translate(self.x, self.y); c.scale(s, s); c.translate(-self.x, -self.y - 60 * (1 - u))
        super().draw(c, res, t)
        c.restore()


# ====================================================================== stage 3 (chapters IV-V, 1 Jan 2027 UTC): new items only
# (nothing above this line changed: chapters I-III draw exactly as before)

_MAPS = {}


def load_maps():
    """(stage 3) maps44.json: coastline outlines (Natural Earth 1:50m LAND polygons, public domain; no borders), equirectangular
    degrees; 'gujarat' (IV's insets) and 'route' (V's route map); places approximate"""
    if not _MAPS:
        import json
        _MAPS.update(json.loads((HERE / "maps44.json").read_text()))
    return _MAPS


class CoastMap(Item):
    """(stage 3) a coastline map painted on a white enamel tin sheet: LAND ONLY (no country or state borders), the sea pale brine,
    the land salt-white, the coast inked. mapkey 'gujarat' | 'route' (maps44.json). (x, y) = the sheet's centre, w its width (the
    height follows the map). places = [dict(key, lines=[(text, size, font, rgb)], dx, dy, align, lit_t, ghost=False,
    plant=None (a factory pictogram's width: lit with the place), dot=True)]: a dot (grey, then rose at lit_t) and its label lines
    (hidden until lit_t unless ghost). route = dict(a=key or (x, y), b=key or (x, y), t0, dur, bend, width): a dashed rose arc
    drawing on, an arrowhead at its end."""
    z = 37

    def __init__(self, x, y, w, t_in, mapkey, places=(), route=None, pad=60.0, t_out=None, z=None, sfx=True,
                 sea=(188, 208, 200), land=(247, 245, 239), coast_w=6.0, halo=14.0):
        super().__init__(t_in, t_out, z, sfx)
        self.halo = halo                                          # a paper-coloured knock-out behind every label row (world px)
        self.m = load_maps()[mapkey]
        l, t, r, b = self.m["box"]
        self.k = (w - 2 * pad) / (r - l)
        self.x, self.y, self.w, self.pad = x, y, w, pad
        self.h = (b - t) * self.k + 2 * pad
        self.places, self.route, self.sea, self.land, self.coast_w = list(places), route, sea, land, coast_w
        self._path = None

    def map_xy(self, px, py):
        l, t, r, b = self.m["box"]
        return self.x - self.w / 2 + self.pad + (px - l) * self.k, self.y - self.h / 2 + self.pad + (py - t) * self.k

    def xy(self, key):
        if isinstance(key, (tuple, list)) and len(key) == 2 and not isinstance(key[0], str):
            return tuple(key)
        return self.map_xy(*self.m["places"][key])

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        out = []
        if self.sfx:
            out += [("paint", p["lit_t"], 0.3, {}) for p in self.places if p.get("lit_t") and p["lit_t"] > self.t_in + 0.2]
            if self.route:
                out.append(("paint", self.route["t0"], 0.3, {}))
        return out

    def _land(self):
        if self._path is None:
            p = skia.Path()
            for ring in self.m["rings"]:
                pts = [self.map_xy(*q) for q in ring]
                p.moveTo(*pts[0])
                for q in pts[1:]:
                    p.lineTo(*q)
                p.close()
            self._path = p
        return self._path

    def _label_rows(self, pl):
        px, py = self.xy(pl["key"])
        x0, y = px + pl.get("dx", 40), py + pl.get("dy", 0)
        rows = []
        for ln in pl.get("lines", ()):
            s, size, font, rgb = ln[:4]
            rows.append((s, size, font, rgb, x0, y, ln[4] if len(ln) > 4 else pl.get("lit_t")))
            y += size * 1.18
        return rows

    def label_boxes(self, res):
        """(stage 3) every label row's knock-out box (x0, y0, x1, y1) in world px, halo included: (text, box)"""
        out = []
        for pl in self.places:
            al = pl.get("align", "left")
            for (s, size, font, rgb, x0, y, lit) in self._label_rows(pl):
                w = kit.text_width(res, s, size, font, 0.03)
                lx = x0 if al == "left" else x0 - w if al == "right" else x0 - w / 2
                cap = size * (0.688 if font in ("head", "fig") else 0.607)
                h = self.halo
                out.append((s, (lx - h, y - cap - h, lx + w + h, y + size * 0.12 + h)))
        return out

    def inner(self):
        """the map's inner frame (x0, y0, x1, y1)"""
        return (self.x - self.w / 2 + self.pad, self.y - self.h / 2 + self.pad, self.x + self.w / 2 - self.pad,
                self.y + self.h / 2 - self.pad)

    def texts_for_check(self, res, t=None):
        out = []
        for pl in self.places:
            al = pl.get("align", "left")
            for (s, size, font, rgb, x0, y, lit) in self._label_rows(pl):
                if t is not None and lit is not None and t < lit + 0.3 and not pl.get("ghost"):
                    continue
                w = kit.text_width(res, s, size, font, 0.03)
                cx = x0 + w / 2 if al == "left" else x0 - w / 2 if al == "right" else x0
                out.append((s, size, font, (cx, y)))
        return out

    def _arc(self):
        r_ = self.route
        (ax, ay), (bx, by) = self.xy(r_["a"]), self.xy(r_["b"])
        d = math.hypot(bx - ax, by - ay)
        mx, my = (ax + bx) / 2, (ay + by) / 2 - r_.get("bend", 0.25) * d
        return [((1 - u) ** 2 * ax + 2 * (1 - u) * u * mx + u * u * bx, (1 - u) ** 2 * ay + 2 * (1 - u) * u * my + u * u * by)
                for u in [i / 60 for i in range(61)]]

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
            _fill_tex(c, R, tin_tex(), 1024.0, a, off=(R.left() + self.x * 0.37 % 512, R.top()))
        else:
            c.drawRect(R, paint(TIN, a))
        c.restore()
        M = R.makeInset(self.pad, self.pad)
        c.drawRect(M, paint(self.sea, a))
        c.save(); c.clipRect(M, skia.ClipOp.kIntersect, True)
        path = self._land()
        c.drawPath(path, paint(self.land, a))
        pc = paint(INK, 0.85 * a, stroke=self.coast_w); pc.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(path, pc)
        c.restore()
        c.drawRect(M, paint(INK, 0.7 * a, stroke=5))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.14), (0, 0, 0, 0.0), (80, 70, 60, 0.08)], None, a))
        for (bx_, by_) in ((R.left() + 30, R.top() + 30), (R.right() - 30, R.top() + 30), (R.left() + 30, R.bottom() - 30),
                           (R.right() - 30, R.bottom() - 30)):
            c.drawCircle(bx_, by_, 12, paint((130, 132, 136), a))
        # the route (under the dots)
        if self.route:
            r_ = self.route
            u = ease_in_out(ramp(t, r_["t0"], r_.get("dur", 1.2)))
            if u > 0:
                pts = self._arc()
                n = max(2, int(len(pts) * u))
                p = skia.Path(); p.moveTo(*pts[0])
                for q in pts[1:n]:
                    p.lineTo(*q)
                wd = r_.get("width", 14)
                pp = paint(ACC, a, stroke=wd); pp.setStrokeCap(skia.Paint.kRound_Cap)
                pp.setPathEffect(skia.DashPathEffect.Make([wd * 3.2, wd * 2.0], 0))
                c.drawPath(p, pp)
                (ex, ey), (qx, qy) = pts[n - 1], pts[max(0, n - 3)]
                th = math.atan2(ey - qy, ex - qx); h = wd * 4.5
                ah = skia.Path(); ah.moveTo(ex + math.cos(th) * h * 0.5, ey + math.sin(th) * h * 0.5)
                ah.lineTo(ex + math.cos(th + 2.5) * h, ey + math.sin(th + 2.5) * h)
                ah.lineTo(ex + math.cos(th - 2.5) * h, ey + math.sin(th - 2.5) * h); ah.close()
                c.drawPath(ah, paint(ACC, a))
        for pl in self.places:
            px, py = self.xy(pl["key"])
            lit = pl.get("lit_t")
            v = 1.0 if lit is None else ramp(t, lit, 0.3)
            if pl.get("plant"):
                s = pl["plant"]
                draw_plant(c, px + pl.get("plant_dx", 0), py - 34, s, a * (0.35 + 0.65 * v), _mix((196, 190, 180), INK, v))
            if pl.get("dot", True):
                r0 = pl.get("r", 24)
                c.drawCircle(px + 4, py + 6, r0, paint(SH, 0.3 * a, blur=6))
                c.drawCircle(px, py, r0, paint(_mix((170, 164, 156), ACC, v), a))
                c.drawCircle(px, py, r0, paint(INK, 0.8 * a, stroke=5))
                fl = (1 - ramp(t, lit, 0.7)) if lit is not None and t >= lit else 0.0
                if fl > 0:
                    c.drawCircle(px, py, r0 + 90 * (1 - fl), paint(ACC, 0.6 * fl, stroke=8))
            al = pl.get("align", "left")
            for (s, size, font, rgb, x0, y, lt) in self._label_rows(pl):
                vl = 1.0 if lt is None else ramp(t, lt, 0.3)
                ha = a * (1.0 if pl.get("ghost") else vl)
                if self.halo and ha > 0 and res is not None:            # the knock-out: paper behind the letters
                    w = kit.text_width(res, s, size, font, 0.03)
                    lx = x0 if al == "left" else x0 - w if al == "right" else x0 - w / 2
                    cap = size * (0.688 if font in ("head", "fig") else 0.607)
                    hh_ = self.halo
                    c.drawRoundRect(skia.Rect.MakeLTRB(lx - hh_, y - cap - hh_, lx + w + hh_, y + size * 0.12 + hh_), hh_, hh_,
                                    paint(self.land, 0.94 * ha))
                if pl.get("ghost"):
                    draw_text(c, res, s, x0, y, size, font, _mix(GHOST, rgb, vl), a, 0.03, al)
                elif vl > 0:
                    draw_text(c, res, s, x0, y, size, font, rgb, a * vl, 0.03, al)


class PanBeds(Item):
    """(stage 3) THIS world's own salt pans, lit: a block of rectangular crystalliser beds marked out on the salt by low raked clay
    ridges (laid out, faint, from t_in); from lit_t bed after bed floods with grey-green brine that sinks into a bright white crust
    with glints; a rose line runs round the block. (x, y) = centre; cols x rows beds of bw x bh with gap."""
    z = 31

    def __init__(self, x, y, cols, rows, bw, bh, t_in, lit_t, gap=44.0, step=0.06, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.rows, self.bw, self.bh, self.lit_t, self.gap, self.step = x, y, cols, rows, bw, bh, lit_t, gap, step
        self.W, self.H = cols * bw + (cols - 1) * gap, rows * bh + (rows - 1) * gap

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.W, self.y - self.H, self.W * 2, self.H * 2)

    def cues(self):
        return [("pour", self.lit_t, 0.3, {"dur": 1.2})] if self.sfx else []

    def bed(self, i, j):
        return skia.Rect.MakeXYWH(self.x - self.W / 2 + i * (self.bw + self.gap), self.y - self.H / 2 + j * (self.bh + self.gap),
                                  self.bw, self.bh)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.4)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        O = skia.Rect.MakeXYWH(self.x - self.W / 2 - self.gap, self.y - self.H / 2 - self.gap, self.W + 2 * self.gap,
                               self.H + 2 * self.gap)
        c.drawRoundRect(O, 30, 30, paint(CLAY_LT, 0.55 * a, stroke=self.gap * 0.9))
        n = 0
        for j in range(self.rows):
            for i in (range(self.cols) if j % 2 == 0 else range(self.cols - 1, -1, -1)):
                R = self.bed(i, j)
                ti = self.lit_t + self.step * n
                n += 1
                u, v = ramp(t, ti, 0.35), ramp(t, ti + 0.45, 0.7)
                c.drawRoundRect(R.makeOutset(self.gap * 0.45, self.gap * 0.45), 18, 18, paint(CLAY_LT, 0.55 * a, stroke=self.gap * 0.55))
                c.drawRoundRect(R, 12, 12, paint((226, 222, 212), 0.55 * a))
                if u > 0:
                    c.drawRoundRect(R, 12, 12, paint(BRINE_LT, 0.75 * a * u * (1 - 0.85 * v)))
                if v > 0:
                    c.drawRoundRect(R, 12, 12, paint(SALT_HI, a * v))
                    if k > 0.05:
                        c.save(); c.clipRect(R, skia.ClipOp.kIntersect, True)
                        _fill_tex(c, R, salt_tex(), 600.0, 0.55 * a * v, off=(R.left(), R.top()))
                        c.restore()
                        for g in range(5):
                            gx = R.left() + R.width() * _hash(i * 7.1 + j * 3.3 + g * 1.9)
                            gy = R.top() + R.height() * _hash(i * 2.7 + j * 5.9 + g * 4.3)
                            c.drawCircle(gx, gy, 7, paint((255, 255, 255), 0.9 * a * v))
                c.drawRoundRect(R, 12, 12, paint(CLAY, 0.45 * a, stroke=6))
        w = ease_out_cubic(ramp(t, self.lit_t + self.step * n * 0.6, 0.6))
        if w > 0:
            c.drawRoundRect(O.makeOutset(26, 26), 40, 40, paint(ACC, 0.9 * a * w, stroke=14))


class TintHeap(PowderHeap):
    """(stage 3) a PowderHeap of any material: rgb (white soda ash, pale salt, grey limestone with rock lumps when rocks=True,
    kraft-tinted powder), a typed manila tag under it (tag lines, shown from tag_t, else with the heap), a rose ring at lit."""

    def __init__(self, x, y, r, t_in, grow_t=None, dur=0.6, start_r=0.0, rgb=SALT_HI, rocks=False, tag=(), tag_size=78,
                 tag_t=None, tag_dy=None, lit=None, pale=None, t_out=None, z=None, sfx=True):
        super().__init__(x, y, r, t_in, grow_t, dur, start_r, t_out, z, sfx)
        self.rgb, self.rocks, self.tag, self.tag_size, self.lit = rgb, rocks, tuple(tag), tag_size, lit
        self.pale = pale                                          # (alpha, t): drawn faint (laid out) until t
        self.tag_t = tag_t if tag_t is not None else t_in
        self.tag_dy = tag_dy if tag_dy is not None else r * 1.05 + 20

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 1.8, self.y - self.r * 1.6, self.r * 3.6, self.r * 3.6 + self.tag_size * 3)

    def _tag_rect(self, res):
        tw_ = max([self.tag_size * 3] + [kit.text_width(res, s, self.tag_size, "condb", 0.03) + self.tag_size * 0.9 for s in self.tag])
        return skia.Rect.MakeXYWH(self.x - tw_ / 2, self.y + self.tag_dy, tw_, self.tag_size * (0.55 + 1.15 * len(self.tag)))

    def texts_for_check(self, res, t=None):
        if not self.tag or (t is not None and t < self.tag_t + 0.2):
            return []
        T = self._tag_rect(res)
        return [(s, self.tag_size, "condb", (self.x, T.top() + self.tag_size * (1.05 + 1.15 * i))) for i, s in enumerate(self.tag)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        rr = self.radius(t)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        a0 = a
        if self.pale is not None:
            a = a * (self.pale[0] + (1 - self.pale[0]) * ramp(t, self.pale[1], 0.3))
        if rr > 2:
            draw_heap(c, self.x, self.y, rr, a, k, self.rgb)
            if sum(self.rgb) < 700:                               # a tinted heap (kraft, grey): the tint over the texture
                c.drawCircle(self.x, self.y, rr, paint(self.rgb, 0.55 * a))
                c.drawCircle(self.x, self.y, rr, _rgrad(self.x - rr * 0.35, self.y - rr * 0.35, rr * 1.35,
                                                        [(255, 255, 255, 0.30 * a), (255, 255, 255, 0.0), (90, 70, 50, 0.30 * a)],
                                                        [0.0, 0.45, 1.0]))
            if self.rocks:
                for j in range(16):
                    ang, dd = _hash(j * 3.7 + 0.3) * 6.283, math.sqrt(_hash(j * 1.9 + 2.1)) * rr * 0.82
                    lx, ly, ls = self.x + math.cos(ang) * dd, self.y + math.sin(ang) * dd, rr * (0.10 + 0.08 * _hash(j * 5.1))
                    p = skia.Path()
                    for q in range(6):
                        th = q * 1.047 + _hash(j + q * 0.7)
                        rq = ls * (0.75 + 0.5 * _hash(j * 2.3 + q))
                        (p.moveTo if q == 0 else p.lineTo)(lx + math.cos(th) * rq, ly + math.sin(th) * rq)
                    p.close()
                    c.save(); c.translate(ls * 0.18, ls * 0.25); c.drawPath(p, paint(SH, 0.25 * a, blur=4)); c.restore()
                    c.drawPath(p, paint(_mix(self.rgb, (120, 116, 108), 0.35 + 0.3 * _hash(j * 0.9)), a))
                    c.drawPath(p, paint((96, 92, 86), 0.6 * a, stroke=3))
        if self.lit is not None and t >= self.lit:
            u = ease_out_cubic(ramp(t, self.lit, 0.4))
            c.drawCircle(self.x, self.y, self.r * 1.12, paint(ACC, 0.9 * a * u, stroke=14))
        if self.tag and res is not None and t >= self.tag_t:
            ta = a0 * ramp(t, self.tag_t, 0.25)
            T = self._tag_rect(res)
            drop(c, T, 0.25 * ta, 10, 6)
            c.drawRect(T, paint(CARD, ta))
            c.drawRect(T.makeInset(6, 6), paint(CARD_SH, 0.8 * ta, stroke=2))
            for i, s in enumerate(self.tag):
                draw_text(c, res, s, self.x, T.top() + self.tag_size * (1.05 + 1.15 * i), self.tag_size, "condb", INK, ta, 0.03, "center")


class Drum(Item):
    """(stage 3) a plain steel drum seen from above (rolled rings, a bung; NO label or print) with a typed manila tag under it"""
    z = 33

    def __init__(self, x, y, r, t_in, tag=(), tag_size=78, tag_t=None, lit=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.tag, self.tag_size, self.lit = x, y, r, tuple(tag), tag_size, lit
        self.tag_t = tag_t if tag_t is not None else t_in

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 2, self.y - self.r * 1.5, self.r * 4, self.r * 3 + self.tag_size * 3)

    def _tag_rect(self, res):
        tw_ = max([self.tag_size * 3] + [kit.text_width(res, s, self.tag_size, "condb", 0.03) + self.tag_size * 0.9 for s in self.tag])
        return skia.Rect.MakeXYWH(self.x - tw_ / 2, self.y + self.r * 1.05 + 20, tw_, self.tag_size * (0.55 + 1.15 * len(self.tag)))

    def texts_for_check(self, res, t=None):
        if not self.tag or (t is not None and t < self.tag_t + 0.2):
            return []
        T = self._tag_rect(res)
        return [(s, self.tag_size, "condb", (self.x, T.top() + self.tag_size * (1.05 + 1.15 * i))) for i, s in enumerate(self.tag)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + r * 0.14, y + r * 0.18, r, paint(SH, 0.35 * a, blur=r * 0.08))
        c.drawCircle(x, y, r, _rgrad(x - r * 0.3, y - r * 0.3, r * 1.3, [(206, 210, 214), (118, 124, 130)], None, a))
        for rr_ in (r * 0.98, r * 0.70, r * 0.42):
            c.drawCircle(x, y, rr_, paint((84, 90, 96), 0.8 * a, stroke=max(4.0, r * 0.04)))
        c.drawCircle(x + r * 0.5, y - r * 0.28, r * 0.11, paint((70, 76, 80), a))
        if self.lit is not None and t >= self.lit:
            c.drawCircle(x, y, r * 1.15, paint(ACC, 0.9 * a * ease_out_cubic(ramp(t, self.lit, 0.4)), stroke=14))
        if self.tag and res is not None and t >= self.tag_t:
            ta = a * ramp(t, self.tag_t, 0.25)
            T = self._tag_rect(res)
            drop(c, T, 0.25 * ta, 10, 6)
            c.drawRect(T, paint(CARD, ta))
            c.drawRect(T.makeInset(6, 6), paint(CARD_SH, 0.8 * ta, stroke=2))
            for i, s in enumerate(self.tag):
                draw_text(c, res, s, x, T.top() + self.tag_size * (1.05 + 1.15 * i), self.tag_size, "condb", INK, ta, 0.03, "center")


class PanGrid(Item):
    """(stage 3) THE PAN UNIT: n pans (a float: the last pan is filled only to its fraction) in rows of `cols` (by="cols": columns
    of `cols` pans, filled column by column, so each segment reads as a band), square pans of
    side s at pitch p, each a small salt pan with a raked clay rim. Laid out as faint dashed squares from t_in; the rims are dug
    in a wave from dig_t; segs = [(amount in pans, rgb, t_fill, dur)] fill the pans IN ORDER and TRUE TO SCALE (a pan shared by
    two segments is split in proportion), each over dur, pan by pan; ring = [(seg index, t)] rims a segment's pans in rose.
    (x, y) = the grid's top-left corner."""
    z = 34

    def __init__(self, x, y, n, cols, s, p, t_in, dig_t, segs=(), ring=(), by="rows", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cols, self.s, self.p, self.dig_t = x, y, n, cols, s, p, dig_t
        self.segs, self.ring, self.by = list(segs), list(ring), by
        self.npans = int(math.ceil(n - 1e-9))
        self.rows = int(math.ceil(self.npans / cols))               # (by="cols": `cols` pans per column, `rows` columns)

    def bounds(self, res):
        nx, ny = (self.cols, self.rows) if self.by == "rows" else (self.rows, self.cols)
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 200, nx * self.p + 400, ny * self.p + 400)

    def box(self):
        """the grid's world box (x0, y0, x1, y1)"""
        nx, ny = (self.cols, self.rows) if self.by == "rows" else (self.rows, self.cols)
        return self.x, self.y, self.x + (nx - 1) * self.p + self.s, self.y + (ny - 1) * self.p + self.s

    def cues(self):
        out = [("paint", self.dig_t, 0.3, {})] if self.sfx else []
        return out + [("pour", tf, 0.3, {"dur": d}) for (_a, _r, tf, d) in self.segs if self.sfx]

    def pan(self, i):
        col, row = (i % self.cols, i // self.cols) if self.by == "rows" else (i // self.cols, i % self.cols)
        return skia.Rect.MakeXYWH(self.x + col * self.p, self.y + row * self.p, self.s, self.s)

    def span(self, k):
        a0 = sum(sg[0] for sg in self.segs[:k])
        return a0, a0 + self.segs[k][0]

    def seg_box(self, k):
        """the world box of the pans segment k touches"""
        a0, a1 = self.span(k)
        rs = [self.pan(i) for i in range(int(a0), int(math.ceil(a1 - 1e-9)))]
        return (min(r.left() for r in rs), min(r.top() for r in rs), max(r.right() for r in rs), max(r.bottom() for r in rs))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        s = self.s
        for i in range(self.npans):
            R = self.pan(i)
            d = ramp(t, self.dig_t + 0.010 * i, 0.3)
            if d <= 0:
                pd = paint((170, 162, 150), 0.45 * a, stroke=5); pd.setPathEffect(skia.DashPathEffect.Make([18.0, 14.0], 0))
                c.drawRect(R, pd)
                continue
            drop(c, R.makeOutset(8, 8), 0.22 * a * d, 12, 6)
            c.drawRect(R.makeOutset(10, 10), paint(CLAY_LT, a * d))
            c.drawRect(R, paint((204, 206, 198), a * d))
            c.drawRect(R, _vgrad(R.left(), R.top(), R.left(), R.bottom(), [(80, 90, 86, 0.18), (255, 255, 255, 0.0)], None, a * d))
            cap = min(1.0, self.n - i)
            for kk, (amt, rgb, tf, dur) in enumerate(self.segs):
                a0, a1 = self.span(kk)
                u = ramp(t, tf, dur)
                if u <= 0:
                    continue
                hi = a0 + (a1 - a0) * u
                o0, o1 = max(a0, i), min(hi, a1, i + cap)
                if o1 <= o0 + 1e-6:
                    continue
                F_ = skia.Rect.MakeLTRB(R.left() + s * (o0 - i), R.top(), R.left() + s * (o1 - i), R.bottom())
                c.drawRect(F_, paint(rgb, a))
                if k > 0.05 and sum(rgb) > 690:
                    c.save(); c.clipRect(F_, skia.ClipOp.kIntersect, True)
                    _fill_tex(c, F_, powder_tex(), 160.0, 0.8 * a, off=(R.left(), R.top()))
                    c.restore()
                c.drawRect(F_, _vgrad(F_.left(), F_.top(), F_.right(), F_.bottom(), [(255, 255, 255, 0.25), (0, 0, 0, 0.0),
                                                                                     (70, 60, 50, 0.16)], None, a))
                if o0 > i + 1e-6:
                    c.drawLine(F_.left(), F_.top(), F_.left(), F_.bottom(), paint(INK, 0.55 * a, stroke=3))
            if cap < 1.0:
                c.drawLine(R.left() + s * cap, R.top(), R.left() + s * cap, R.bottom(), paint(INK, 0.55 * a, stroke=4))
            c.drawRect(R, paint(CLAY_DK, 0.75 * a * d, stroke=5))
        for (kk, tr) in self.ring:
            u = ease_out_cubic(ramp(t, tr, 0.45))
            if u <= 0:
                continue
            a0, a1 = self.span(kk)
            for i in range(int(a0), int(math.ceil(a1 - 1e-9))):
                R = self.pan(i)
                f0, f1 = max(a0, i) - i, min(a1, i + 1) - i
                Q = skia.Rect.MakeLTRB(R.left() + s * f0, R.top(), R.left() + s * f1, R.bottom())
                c.drawRect(Q.makeInset(-4, -4), paint(ACC, 0.95 * a * u, stroke=9))


class CementBags(Item):
    """(stage 3) 1 BAG = one unit (e.g. 1 MMTPA of cement capacity): n bags (a float: the last bag is cut to its fraction and the
    rest of it shown as a dashed outline), plain kraft bags (no print, no logo) set down one by one from t_drop (step), in rows of
    cols. (x, y) = the centre of the first bag; bags bw x bh at pitch px, py."""
    z = 36

    def __init__(self, x, y, n, t_in, t_drop, cols=9, bw=110, bh=140, px=130, py=160, step=0.05, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.t_drop, self.cols, self.bw, self.bh, self.px, self.py, self.step = \
            x, y, n, t_drop, cols, bw, bh, px, py, step
        self.nb = int(math.ceil(n - 1e-9))

    def bounds(self, res):
        rows = int(math.ceil(self.nb / self.cols))
        return skia.Rect.MakeXYWH(self.x - self.bw * 2, self.y - self.bh * 2, self.cols * self.px + self.bw * 4, rows * self.py + self.bh * 4)

    def cues(self):
        return [("plate", self.t_drop, 0.3, {})] if self.sfx else []

    def pos(self, i):
        return self.x + (i % self.cols) * self.px, self.y + (i // self.cols) * self.py

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        for i in range(self.nb):
            bx, by = self.pos(i)
            u = ease_out_cubic(ramp(t, self.t_drop + self.step * i, 0.22))
            frac = min(1.0, self.n - i)
            R = skia.Rect.MakeXYWH(bx - self.bw / 2, by - self.bh / 2, self.bw, self.bh)
            if u <= 0:
                pd = paint((176, 168, 156), 0.55 * a, stroke=4); pd.setPathEffect(skia.DashPathEffect.Make([14.0, 10.0], 0))
                c.drawRoundRect(R, 10, 10, pd)
                continue
            s = 1.25 - 0.25 * u
            c.save(); c.translate(bx, by); c.scale(s, s); c.translate(-bx, -by - 30 * (1 - u))
            if frac < 1.0:
                c.save(); c.clipRect(skia.Rect.MakeLTRB(R.left() - 20, R.top() - 20, R.left() + self.bw * frac, R.bottom() + 20),
                                     skia.ClipOp.kIntersect, True)
            draw_pack(c, None, bx, by, self.bw, self.bh, "kraft", a * u, 0.0, 0.0, k)
            if frac < 1.0:
                c.restore()
                pd = paint(INK, 0.7 * a * u, stroke=4); pd.setPathEffect(skia.DashPathEffect.Make([12.0, 9.0], 0))
                c.drawRoundRect(R, 10, 10, pd)
                c.drawLine(R.left() + self.bw * frac, R.top(), R.left() + self.bw * frac, R.bottom(), paint(INK, 0.8 * a * u, stroke=5))
            c.restore()


class StakeRing(Item):
    """(stage 3) a painted ring: a pale full circle, then a rose arc drawn on to frac of the circle at t_fill (a stake held: an
    ownership share, screen only). (x, y) = centre."""
    z = 40

    def __init__(self, x, y, r, frac, t_in, t_fill, width=70.0, dur=0.6, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.frac, self.t_fill, self.wd, self.dur = x, y, r, frac, t_fill, width, dur

    def bounds(self, res):
        R = self.r + self.wd + 100
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("paint", self.t_fill, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.r, self.y - self.r, 2 * self.r, 2 * self.r)
        c.drawCircle(self.x + 10, self.y + 14, self.r, paint(SH, 0.18 * a, stroke=self.wd, blur=8))
        c.drawCircle(self.x, self.y, self.r, paint((214, 208, 198), a, stroke=self.wd))
        u = ease_in_out(ramp(t, self.t_fill, self.dur))
        if u > 0:
            p = skia.Path(); p.addArc(R, -90, 360.0 * self.frac * u)
            c.drawPath(p, paint(ACC, a, stroke=self.wd))
        c.drawCircle(self.x, self.y, self.r + self.wd / 2, paint(INK, 0.55 * a, stroke=4))
        c.drawCircle(self.x, self.y, self.r - self.wd / 2, paint(INK, 0.55 * a, stroke=4))


class MonthTicks(Item):
    """(stage 3) n small painted squares in a row (e.g. 18 months: a picture of a span, not a count-up), filled rose one after
    another from t_fill over dur. (x, y) = the row's left end, centre height; each square sq wide at pitch p."""
    z = 40

    def __init__(self, x, y, n, t_in, t_fill, sq=44.0, p=60.0, dur=0.6, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.t_fill, self.sq, self.p, self.dur = x, y, n, t_fill, sq, p, dur

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 100, self.y - 200, self.n * self.p + 200, 400)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for i in range(self.n):
            R = skia.Rect.MakeXYWH(self.x + i * self.p, self.y - self.sq / 2, self.sq, self.sq)
            v = ramp(t, self.t_fill + self.dur * i / max(1, self.n - 1), 0.12)
            c.drawRect(R, paint(_mix((214, 208, 198), ACC, v), a))
            c.drawRect(R, paint(INK, 0.6 * a, stroke=4))


class FileFolderLand(FileFolder):
    """(stage 3) a FileFolder whose rows that carry a figure (any digit) LAND at once at their lit time (no type-on: a date never
    shows a part of itself, e.g. '28 MAR 201'); rows without a figure still type on. Same arguments as FileFolder."""

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        back = R.makeOffset(22, -26)
        drop(c, R.makeOutset(10, 10), 0.36 * a, 40, 18)
        c.drawRect(back, paint(CARD_SH, a))
        tab = skia.Rect.MakeXYWH(R.left() + 60, R.top() - 90, 520, 110)
        c.drawRoundRect(tab, 26, 26, paint(CARD, a))
        c.drawRect(R, paint(CARD, a))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.18), (0, 0, 0, 0.0), (110, 80, 40, 0.14)], None, a))
        c.drawRect(R.makeInset(14, 14), paint(CARD_SH, 0.7 * a, stroke=4))
        gx, gy = R.right() - 70, self.y
        c.drawCircle(gx, gy, 22, paint((120, 100, 70), a, stroke=7))
        tie = skia.Path(); tie.moveTo(gx, gy); tie.cubicTo(gx + 60, gy + 80, gx + 20, gy + 180, gx + 90, gy + 260)
        c.drawPath(tie, paint((236, 232, 222), a, stroke=12))
        c.drawPath(tie, paint((170, 160, 146), 0.6 * a, stroke=3))
        L_, rows = self._lay()
        c.drawRect(L_.makeOffset(6, 8), paint(SH, 0.12 * a, blur=6))
        c.drawRect(L_, paint((250, 248, 242), a))
        c.drawRect(L_.makeInset(12, 12), paint((206, 198, 184), 0.7 * a, stroke=3))
        tx = L_.left() + self.pad - 40
        for (k, s, size, font, rgb, lit_t, y) in rows:
            if k == "H":
                draw_text(c, res, s, tx, y, size, font, rgb, a, 0.06, "left")
                c.drawLine(tx, y + 26, L_.right() - 50, y + 26, paint((196, 188, 176), a, stroke=4))
                continue
            figure = any(ch.isdigit() for ch in s)
            if lit_t is None:
                v = 1.0
            elif figure:
                v = 1.0 if t >= lit_t else 0.0
            else:
                v = ramp(t, lit_t, 0.35)
            w = kit.text_width(res, s, size, font, 0.03) if res is not None else len(s) * size * 0.5
            if v < 1:
                c.drawRoundRect(skia.Rect.MakeXYWH(tx, y - size * 0.62, w * (1 - v), size * 0.50), 8, 8, paint((214, 208, 198), a))
            if v > 0:
                n = len(s) if figure else int(len(s) * v + 0.999)
                draw_text(c, res, s[:n], tx, y, size, font, rgb, a, 0.03, "left")
        c.restore()


# ====================================================================== stage 4 (chapter VI and the finale): appended at the END
class Scaled(Item):
    """(stage 4) Draws another item scaled by s (and rotated by rot degrees about its local point): the child is laid out in its
    own (local) world px around (px, py), and that point lands on (wx, wy). The finale draws 1A's troughs, the heaps, a pouch and
    a tin sheet BIG in the whole-world view this way, so their teak, powder and strokes keep their close-up detail (the child sees
    a zoom of s x the camera's). Add the Scaled, not the child. (L043's Scaled, with rot.)"""

    def __init__(self, child, px, py, wx, wy, s, rot=0.0, z=None):
        super().__init__(child.t_in, child.t_out, z if z is not None else child.z, child.sfx)
        self.child, self.px, self.py, self.wx, self.wy, self.s, self.rot = child, px, py, wx, wy, s, rot

    def visible(self, t):
        return self.child.visible(t)

    def cues(self):
        return self.child.cues()

    def _m(self):
        m = skia.Matrix.Translate(self.wx, self.wy)
        m.preScale(self.s, self.s)
        if self.rot:
            m.preRotate(self.rot)
        m.preTranslate(-self.px, -self.py)
        return m

    def bounds(self, res):
        b = self.child.bounds(res)
        return None if b is None else self._m().mapRect(b)

    def draw(self, c, res, t):
        c.save(); c.concat(self._m())
        self.child.draw(c, res, t)
        c.restore()


class BloomPool(Item):
    """(stage 4) a GENERIC diagram painted on a tin sheet, side-on (NO particular lake, no photo, no blame): a plain white pouch at
    the top left tips powder into a drain pipe; grey water runs along the pipe (from flow_t) and falls into a pond across the
    bottom right; from bloom_t white foam gathers where it falls and olive algal patches spread over the water. The sheet inks from
    pale to full at lit_t. Labels are the chapter's. (x, y) = centre, w x h; anchors() gives label points."""
    z = 36
    ALGAE = (112, 132, 66)

    def __init__(self, x, y, w, h, t_in, lit_t, flow_t, bloom_t, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.flow_t, self.bloom_t = x, y, w, h, lit_t, flow_t, bloom_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def _geo(self):
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        pouch = (R.left() + self.w * 0.11, R.top() + self.h * 0.27)
        pipe_y = R.top() + self.h * 0.43
        pipe = (R.left() + self.w * 0.15, R.left() + self.w * 0.42)
        pond = skia.Rect.MakeLTRB(R.left() + self.w * 0.36, R.top() + self.h * 0.55, R.right() - self.w * 0.03, R.bottom() - self.h * 0.07)
        return R, pouch, pipe_y, pipe, pond

    def anchors(self):
        """label points (world): the pouch, the pipe, the pond's surface, the bloom"""
        R, pouch, pipe_y, pipe, pond = self._geo()
        return dict(pouch=pouch, pipe=((pipe[0] + pipe[1]) / 2, pipe_y), pond=(pond.centerX(), pond.top()),
                    bloom=(pond.left() + pond.width() * 0.62, pond.top()), R=R, pond_rect=pond)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        v = ramp(t, self.lit_t, 0.5)
        R, pouch, pipe_y, pipe, pond = self._geo()
        drop(c, R.makeOutset(24, 24), 0.42 * a, 44, 20)
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(26, 26), 30, 30), paint(TIN_EDGE, a))
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, 16, 16), skia.ClipOp.kIntersect, True)
        if k > 0.05:
            _fill_tex(c, R, tin_tex(), 1024.0, a, off=(R.left(), R.top()))
        else:
            c.drawRect(R, paint(TIN, a))
        ink = _mix((196, 192, 186), INK, v)
        # the pond: a shallow basin across the bottom right, water with slow ripples
        basin = skia.Path()
        basin.moveTo(pond.left() - 40, pond.top())
        basin.cubicTo(pond.left() + pond.width() * 0.10, pond.bottom() + 30, pond.right() - pond.width() * 0.10, pond.bottom() + 30,
                      pond.right() + 40, pond.top())
        basin.close()
        c.drawPath(basin, paint(_mix((214, 218, 214), BRINE_LT, v), a))
        c.save(); c.clipPath(basin, skia.ClipOp.kIntersect, True)
        for j in range(5):
            ph = (t * 0.06 + j / 5) % 1.0
            xx = pond.left() + pond.width() * ph
            yy = pond.top() + pond.height() * (0.25 + 0.14 * (j % 3))
            c.drawLine(xx, yy, xx + pond.width() * 0.08, yy, paint(_mix((200, 200, 196), BRINE_DK, v), 0.6 * a, stroke=7))
        # the bloom: olive algal patches spreading over the surface (from the inflow outward)
        u = ease_out_cubic(ramp(t, self.bloom_t, 1.4))
        if u > 0:
            for j in range(11):
                fx = 0.08 + 0.84 * _hash(j * 2.7 + 0.4)
                start = fx * 0.55
                g = clamp((u - start) / 0.45)
                if g <= 0:
                    continue
                cx_ = pond.left() + pond.width() * fx
                cy_ = pond.top() + pond.height() * (0.10 + 0.22 * _hash(j * 1.3 + 2.0))
                rr = pond.height() * (0.18 + 0.16 * _hash(j * 0.7 + 5.0)) * g
                blob = skia.Path(); blob.addOval(skia.Rect.MakeXYWH(cx_ - rr * 1.7, cy_ - rr * 0.55, rr * 3.4, rr * 1.1))
                c.drawPath(blob, paint(_mix((200, 204, 196), self.ALGAE, v), 0.85 * a))
                c.drawPath(blob, paint(_mix((190, 190, 184), (80, 96, 48), v), 0.6 * a, stroke=5))
        c.restore()
        c.drawLine(pond.left() - 40, pond.top(), pond.right() + 40, pond.top(), paint(_mix((196, 192, 186), BRINE_DK, v), a, stroke=9))
        c.drawPath(basin, paint(ink, a, stroke=10))
        # the drain pipe from the left, falling into the pond at its left end
        pe = pipe[1]
        pp = paint(_mix((206, 204, 200), STEEL_DK, v), a, stroke=80); pp.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawLine(pipe[0], pipe_y, pe, pipe_y, pp)
        c.drawLine(pipe[0], pipe_y - 40, pe, pipe_y - 40, paint(ink, a, stroke=8))
        c.drawLine(pipe[0], pipe_y + 40, pe, pipe_y + 40, paint(ink, a, stroke=8))
        c.drawLine(pe, pipe_y - 40, pe, pipe_y + 40, paint(ink, a, stroke=8))
        w_ = ramp(t, self.flow_t, 0.4)
        if w_ > 0:
            wp = paint(_mix((214, 218, 214), (150, 164, 160), v), 0.95 * a * w_, stroke=22)
            wp.setPathEffect(skia.DashPathEffect.Make([40.0, 26.0], -(t * 420.0) % 66.0))
            c.drawLine(pipe[0] + 30, pipe_y, pe - 10, pipe_y, wp)
            fall = skia.Path(); fall.moveTo(pe + 4, pipe_y); fall.cubicTo(pe + 70, pipe_y, pe + 90, pipe_y + 60, pe + 100, pond.top() + 10)
            fp = paint(_mix((214, 218, 214), (150, 164, 160), v), 0.9 * a * w_, stroke=20)
            fp.setPathEffect(skia.DashPathEffect.Make([30.0, 20.0], -(t * 360.0) % 50.0))
            c.drawPath(fall, fp)
        # foam where it falls (from bloom_t)
        fu = ease_out_cubic(ramp(t, self.bloom_t - 0.2, 0.8))
        if fu > 0:
            for j in range(9):
                bx = pe + 60 + 160 * _hash(j * 3.1) * fu
                by = pond.top() - 10 - 40 * _hash(j * 1.7 + 1.0) * fu - ((t * 18 + j * 13) % 20)
                c.drawCircle(bx, by, (14 + 10 * _hash(j * 0.9)) * fu, paint((250, 250, 248), 0.95 * a))
                c.drawCircle(bx, by, (14 + 10 * _hash(j * 0.9)) * fu, paint(ink, 0.7 * a, stroke=5))
        c.restore()
        # a plain white pouch (no brand) tipping powder into the pipe's mouth
        tip = 18.0 * ramp(t, self.flow_t - 0.3, 0.4)
        pw, ph = self.w * 0.12, self.h * 0.36
        draw_pack(c, None, pouch[0], pouch[1] - ph * 0.10, pw, ph, "pouch", a * (0.55 + 0.45 * v), tip, 0.0, k)
        if w_ > 0:
            gp = paint(POWDER, 0.95 * a * w_, stroke=16)
            gp.setPathEffect(skia.DashPathEffect.Make([22.0, 14.0], -(t * 900.0) % 36.0))
            c.drawLine(pouch[0] + pw * 0.35, pouch[1] + ph * 0.2, pipe[0] + 60, pipe_y - 30, gp)


class PanStrike(Item):
    """(stage 4) a charge shown in pans: rose diagonal strokes struck across pans of a PanGrid one after another from t0 (gap
    apart), the last one only across its fraction, so the struck area is TRUE TO SCALE. pans = [(rect, frac)] from PanGrid.pan(i)."""
    z = 35

    def __init__(self, pans, t_in, t0, gap=0.06, rgb=ACC, width=16.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.pans, self.t0, self.gap, self.rgb, self.wd = list(pans), t0, gap, rgb, width

    def bounds(self, res):
        xs = [r.left() for r, _ in self.pans] + [r.right() for r, _ in self.pans]
        ys = [r.top() for r, _ in self.pans] + [r.bottom() for r, _ in self.pans]
        return skia.Rect.MakeLTRB(min(xs) - 60, min(ys) - 60, max(xs) + 60, max(ys) + 60)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        for i, (R, frac) in enumerate(self.pans):
            u = ease_out_cubic(ramp(t, self.t0 + self.gap * i, 0.18))
            if u <= 0:
                continue
            Q = skia.Rect.MakeLTRB(R.left(), R.top(), R.left() + R.width() * frac, R.bottom()).makeInset(10, 10)
            c.save(); c.clipRect(Q, skia.ClipOp.kIntersect, True)
            pm = paint(self.rgb, 0.9 * a, stroke=self.wd); pm.setStrokeCap(skia.Paint.kRound_Cap)
            n = 4
            for j in range(-n, n + 1):
                x0 = Q.left() + Q.width() * (j / n)
                c.drawLine(x0, Q.bottom(), x0 + (Q.height()) * u, Q.bottom() - Q.height() * u, pm)
            c.restore()
