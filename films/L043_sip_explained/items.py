"""L043_sip_explained: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE GODOWN AT DUSK. A wholesale grain godown's floor seen from STRAIGHT ABOVE at dusk: six long AISLES of dark
Deccan basalt flagstones (one per chapter; rows go DOWN; odd rows run left -> right, even rows right -> left), dusted with
spilled wheat; between the aisles the STACK BAYS: plain jute sacks (no brand, no stencil) piled on timber dunnage, the bottom of
the frame at the station zoom, under the burned captions. At each row's end a CROSS-AISLE with an iron PLATFORM WEIGHING SCALE
(the turn between chapters crosses it). Hurricane LANTERNS hang low over each station: warm pools of lamp light on the cool
blue-grey dusk floor. Between the stations: brooms, a wooden grain scoop, a stack of iron scale weights, an open sack with its
mouth rolled down, a folded tarpaulin, a steel trunk, coils of jute twine. At each row's start a teak-framed SLATE BOARD (J: the
chapter's numeral, title and sub in chalk; the numeral lights vermilion as its chapter starts); at each row's end a TALLY SLATE
on the floor (U: the chapter's payoff, chalked on line by line as the chapter closes).
THE UNIT: ONE SACK = ONE MONTH'S ₹10,000 (one instalment); the GRAIN in it = the units it buys (more on a cheap day, less on a
dear day). Money PUT IN is jute (sacking); the GAIN is wheat gold. ONE accent: VERMILION (red chalk / stencil red): the
key figure, the mark, the snapped chalk line, the lit numeral. Type is chalk white on the basalt.

Fonts (fonts/<role>.ttf, see fonts/LICENSES.txt; all SIL OFL 1.1): fig / head = Kadwa Bold (hero figures, headings; caps 0.705;
₹ × · – → ÷ ≈ ½), cond / condm / condb / label / labelm = Yantramanav Regular / Medium / Bold (labels, notes; caps 0.625; ₹ × · –
÷ ≈ ½; NO →: draw items.Arrow), serif / serifb = Vesper Libre Regular / Medium (RECREATION cards; caps 0.676; NO →), hand =
Dekko (chalk figures on the price slates; caps 0.556; has →).

Written for L043 (stage 1):
    basalt_tex / jute_tex / grain_tex / wood_tex / slate_tex   periodic textures (numpy + an offscreen skia surface, built once a
                  process; tiled with drawImageRect, never a shader)
    GodownBoard   the whole world (aisles, stack bays, cross-aisles with the weighing scale, station zones, props, J slate boards,
                  U tally slates, the legend); far away one cached image; base(c, res, rect, t) redraws the plain board
    DuskLight     dusk: the whole view cooler and a little darker, warm lantern pools over the stations and boards
    draw_sack     one plain jute sack from above (a rounded bag, weave, a stitched mouth); fill 0..1 swells it
    SackRow       sacks that arrive one by one (each lands with a small drop); a label under each
    GrainBin      a long wooden bin lying on the floor with a chalk ₹ scale: a jute fill (money PUT IN) and a wheat fill (the
                  GAIN) on top, both keyed in time (put=[(t, value)], total=[(t, value)]); year bands on the jute
    ChalkLine     a snapped red chalk line (dashed) drawn across at t_in, with a puff of chalk dust; label lit later
    Slate         a clerk's slate in a teak frame: chalk lines lit on their times (pale before: no blank slate); underline marks
    Copies        a ratio drawn as copies of the shorter bar's height stacked along the longer bar (dashed outlines)
    GrainHeap     a heap of grain from above (a cone with light and shadow); its size grows to `units` at grow_t
    PriceChalk    a small slate with a chalked price (hand font)
    ClockDial     a clerk's table clock from above, hands at a set time (the 3 pm cut-off); a vermilion sector marks the cut-off
    TrustPlan     the trust as a sealed godown plan: walls, a door, sacks inside; a padlock (trustee), a register (AMC), a key
                  and a strongbox (custodian), unit-holder tokens; each part lit on its time
    JuteBar       a vertical bar of sacking on one scale (money put in), rolled up from the floor at t_in
    Stencil       vermilion stencil type sprayed onto the floor (a plate slides off, the paint stays)
    PayoffSlate   the U board's chalk lines, written on one by one as the chapter closes
    NumeralLit    the J board's numeral lights vermilion as its chapter starts
Copied from L042 (recoloured / restyled): Slip (a manila sack tag), Inlay (chalk), LitTxt, RecCard, Rule, Arrow, Bracket, Ring,
    Ping, wrap_words, BoardBand, Veil, Flash, type_fade, Disclaimer.
Stage 2 (chapters II-III, 1 Jan 2027 UTC; chapter I draws exactly as before: checked pixel for pixel):
    GrainBin(below=True)   the value may fall BELOW the money put in: the jute stops at the value and the gone part of the money
                  put in shows as an empty, hatched band up to it (II's ₹34,000 for ₹50,000)
    GrainHeap(spot=r) / PriceColumn(spot=r)   a chalked pour spot (dashed circle, the same for every heap) until the heap grows
    Slate(qmark=True)   a pale (unlit) line shows "?" for each digit: no figure is readable before its word
    Turned        draws another item rotated about a point (3C's bins lie along the aisle: GrainBin rotated 90°)
    PriceColumn   one month of the averaging illustration: a price slate ("₹?" until lit), a sack that drops and pours, a heap
                  with its AREA true to the units, the count ("?" until its word); xs=[(t, x)] moves it (reform=True: the heap
                  drains, the slate glides along an arc, the heap re-forms at the new place)
    TallyGrid     a calendar of chalk tally marks (a row per start year, a column per start month) lit by a sweep in date order
    TickMark      a vermilion chalk tick drawn on (an open question answered)
    SizedSacks    sacks of different sizes dropping in one by one (3D: one a year, the area true to that year's monthly sum)
    Plate         a soft dark scrap of slate under a note that lies on a busy surface (the sacks of a stack bay)
Stage 3 (chapters IV-V, 1 Jan 2027 UTC; new items only, appended at the end: chapters I-III draw exactly as before):
    GrainTokens   a unit histogram of wheat grains dropping into 1-point bins, one grain per window (IV's 211 windows); lit
                  grains turn vermilion; one may be ringed
    ChalkPath     a chart line chalked point by point through research values only (a dot at every point); a pale lead-in and
                  a faint lit band for the window
    MonthBins     a row of narrow bins, one per month-end: jute = put in, hatched = the part lost, wheat = above it (the 2008 ride)
    StripBars     one thin bar per window in date order from a zero line, rolled up in a sweep; one lit vermilion (5-year windows)
    CapSteps      V's staircase of cost caps: timber blocks to the 2026 caps, the 2018 caps as dashed outlines, '+' marks on top
    PairBars      V's direct vs regular pairs of chalk bars; the gap turns vermilion
    Leak          a thin vermilion stream leaking from a bin (a cost taken year after year) and its puddle
    Dot           a filled dot that pops in (a marked data point)
    CutSteps      the staircase again, its timber steps sawn down from the 2018 caps to the 2026 caps (a vermilion cut line)
    FlatBar       a flat horizontal bar rolled out (a rate a year on one linear scale from 0: 4.6% vs CPI ≈ 5.9%)
Stage 4 (chapter VI and the finale, 1 Jan 2027 UTC; new items only, appended at the end: chapters I-V draw exactly as before):
    Scaled        draws another item scaled (laid out in local px, placed in the world): the finale's big bins and grains keep
                  their close-up detail in the whole-world view
    CarryOut      VI's sale: sacks from the stack carried out one by one (a dashed outline stays where each stood)
    BoxMark       a vermilion chalk box drawn round a rectangle (a lit pair of bars)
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


# ====================================================================== palette (a grain godown at dusk)
BG = (16, 15, 15)                 # beyond the godown
BASALT = (64, 63, 66)             # the aisle floor: dark basalt flags (a little warm under the lamps)
BASALT_DK = (48, 48, 50)
JOINT = (34, 33, 33)
DUST = (196, 160, 96)             # spilled wheat dust on the floor
WOOD = (110, 80, 50)              # dunnage timber
WOOD_DK = (70, 50, 32)
TEAK = (118, 76, 44)
TEAK_LT = (160, 110, 66)
JUTE = (186, 152, 100)            # sacking (money PUT IN; the sacks)
JUTE_DK = (132, 102, 62)
JUTE_LT = (214, 184, 132)
GRAIN = (232, 186, 92)            # wheat (the GAIN; the units)
GRAIN_DK = (170, 122, 48)
GRAIN_LT = (250, 220, 150)
SLATE = (38, 42, 44)              # slate boards
SLATE_LT = (58, 64, 66)
IRON = (34, 35, 37)
STEEL = (150, 154, 158)
CARD = (226, 208, 166)            # manila sack tags
CARD_SH = (190, 168, 124)
PAPER = (244, 238, 222)           # RECREATION cards
INK = (32, 30, 30)                # type on tags / paper
MUTE = (104, 96, 84)              # notes on tags / paper
FINK = (240, 236, 224)            # chalk white (type on the floor and on slates)
FMUTE = (204, 200, 188)           # small chalk notes
GHOST = (118, 118, 116)           # an unlit chalk label (laid out, not readable)
ACC = (238, 84, 48)               # THE accent: VERMILION (red chalk / stencil red): the key figure, the mark, the lit numeral
ACC_LT = (246, 104, 66)           # the accent as a fill
ACC_DK = (170, 44, 20)            # the accent as type on cream paper
ON_ACC = (255, 246, 236)          # type on a vermilion block
HILITE = (255, 214, 190)          # a pale vermilion marker band on paper (dark type on top)
LAMP = (255, 200, 120)            # lantern light
SH = (6, 6, 8)                    # shadow colour
SH_DX, SH_DY = 0.50, 0.50         # lanterns overhead, a little to the upper left: shadows fall right and down

# ====================================================================== geometry (world px; a 16:9 frame at zoom z = 3840/z x 2160/z)
NROW, NCOL = 6, 6                  # six aisles (chapters), six stations per aisle
RY = 3000.0                        # row pitch (rows go DOWN: one aisle per chapter)
CX = 5400.0                        # station pitch along a row
SW_W, SW_H = 3660.0, 1580.0        # a station's content box: x +- 1830, y - 800 .. y + 780
RUN_Y0, RUN_Y1 = -1150.0, 960.0    # an aisle's floor, relative to its row's y (the stack bays above and below)
BAY_Y = 1405.0                     # the middle of the stack bay under row ch (the turn crosses the cross-aisle there)
PLATE_W, PLATE_H = 3600.0, 1500.0  # the J slate boards / U tally slates
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the end bays: -5400 and 32,400
RUN_X0, RUN_X1 = X_LEFT - 2700.0, X_RIGHT + 2700.0     # where each aisle starts and ends
CROSS_W = 2600.0                   # the cross-aisle at a row's end (a gap in the stacks, the weighing scale in it)
EXTENT = (RUN_X0 - 1500.0, RUN_Y0 - 1300.0, RUN_X1 + 1500.0, (NROW - 1) * RY + BAY_Y + 1400.0)
_TEX = {}


def row_y(ch):
    return (ch - 1) * RY


def wood_y(ch):
    """the middle of the stack bay under row ch (the turn crosses it; named as in L040-L042's scaffold)"""
    return row_y(ch) + BAY_Y


# ====================================================================== helpers (from L040-L042)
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


def drop(c, R, a=0.30, d=34, blur=22, rr=None):
    """a soft shadow of a rect (or round rect radius rr) thrown right and down (lanterns overhead)"""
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

def basalt_tex():
    """the aisle floor: dark basalt flagstones (two courses of 600 x 450 px flags, offset), each its own tone, fine grit,
    pale vesicle specks, dark joints, and a dusting of spilled wheat; periodic 1200 x 900 px"""
    if "basalt" in _TEX:
        return _TEX["basalt"]
    n, m = 1200, 900
    lo = _periodic_noise(n, 60, 201, m)
    md = _periodic_noise(n, 8, 202, m)
    hi = _periodic_noise(n, 1.0, 203, m)
    yy, xx = np.mgrid[0:m, 0:n]
    row = yy // 450
    off = np.where(row % 2 == 1, 300, 0)
    col = ((xx + off) // 600) % 2
    flag = (row * 7 + col * 3 + ((xx + off) // 600) * 5) % 6
    tone = np.array([0.0, 0.06, -0.05, 0.03, -0.02, 0.05])[flag]
    arr = np.zeros((m, n, 4), np.uint8)
    for i in range(3):
        v = BASALT[i] * (1 + tone + 0.07 * lo + 0.06 * md + 0.07 * hi)
        arr[..., i] = np.clip(v, 0, 255).astype(np.uint8)
    # pale vesicles (the stone's pores) and wheat dust
    spk = hi > 2.6
    for i in range(3):
        arr[..., i] = np.where(spk, np.clip(arr[..., i] * 1.35, 0, 255), arr[..., i]).astype(np.uint8)
    dust = (md > 1.55) & (hi > 0.9)
    for i in range(3):
        arr[..., i] = np.where(dust, (0.55 * arr[..., i] + 0.45 * DUST[i]).astype(np.uint8), arr[..., i])
    jx = ((xx + off) % 600) < 7
    jy = (yy % 450) < 7
    j = jx | jy
    for i in range(3):
        arr[..., i] = np.where(j, np.clip(JOINT[i] * (1 + 0.08 * hi), 0, 255), arr[..., i]).astype(np.uint8)
    arr[..., 3] = 255
    _TEX["basalt"] = _rgba_img(arr)
    return _TEX["basalt"]


def jute_tex():
    """sacking: a coarse plain weave (warp and weft of slubby jute yarn); periodic 240 px"""
    if "jute" in _TEX:
        return _TEX["jute"]
    n = 240
    yy, xx = np.mgrid[0:n, 0:n]
    slub = _periodic_noise(n, 3, 301)
    lo = _periodic_noise(n, 30, 302)
    wx = np.cos(2 * np.pi * xx / 12.0)
    wy = np.cos(2 * np.pi * yy / 12.0)
    over = np.where(((xx // 12) + (yy // 12)) % 2 == 0, wx, wy)
    v = 1.0 + 0.10 * over + 0.06 * slub + 0.05 * lo
    gap = (np.abs(((xx + 6) % 12) - 6) < 1.0) & (np.abs(((yy + 6) % 12) - 6) < 1.0)
    v = np.where(gap, v * 0.70, v)
    arr = np.zeros((n, n, 4), np.uint8)
    for i in range(3):
        arr[..., i] = np.clip(JUTE[i] * v, 0, 255).astype(np.uint8)
    arr[..., 3] = 255
    _TEX["jute"] = _rgba_img(arr)
    return _TEX["jute"]


def grain_tex():
    """wheat in bulk from above: packed oval grains with a crease, lit from the upper left; periodic 256 px"""
    if "grain" in _TEX:
        return _TEX["grain"]
    n = 256

    def draw(cc):
        cc.drawRect(skia.Rect.MakeWH(n, n), paint(GRAIN_DK, 1.0))
        rng = np.random.default_rng(401)
        for k in range(900):
            x, y = rng.uniform(0, n), rng.uniform(0, n)
            a = rng.uniform(0, 180)
            tone = rng.uniform(-0.12, 0.10)
            rgb = _mix(GRAIN, (255, 236, 190) if tone > 0 else GRAIN_DK, abs(tone) * 3)
            for dx in (-n, 0, n):
                for dy in (-n, 0, n):
                    cc.save(); cc.translate(x + dx, y + dy); cc.rotate(a)
                    R = skia.Rect.MakeXYWH(-7.5, -4.2, 15, 8.4)
                    cc.drawOval(R.makeOffset(1.4, 1.6), paint((80, 52, 16), 0.45))
                    cc.drawOval(R, paint(rgb, 1.0))
                    cc.drawOval(skia.Rect.MakeXYWH(-5, -3.2, 7, 3.2), paint((255, 244, 210), 0.35))
                    cc.drawLine(-5.5, 0.6, 5.5, 0.6, paint((150, 100, 36), 0.55, stroke=0.9))
                    cc.restore()
    arr = _surface_img(n, draw)
    arr[..., 3] = 255
    _TEX["grain"] = _rgba_img(arr)
    return _TEX["grain"]


def wood_tex():
    """dunnage timber: rough sawn planks along x with grain lines; periodic 600 x 300 px"""
    if "wood" in _TEX:
        return _TEX["wood"]
    n, m = 600, 300
    yy, xx = np.mgrid[0:m, 0:n]
    lo = _periodic_noise(n, 20, 501, m)
    st = _periodic_noise(n, 1.2, 502, m)
    streak = np.sin(2 * np.pi * (yy / 9.0 + 0.4 * _periodic_noise(n, 30, 503, m)))
    plank = (yy // 100) % 3
    tone = np.array([0.0, 0.08, -0.06])[plank]
    v = 1 + tone + 0.08 * lo + 0.05 * st + 0.05 * streak
    gap = (yy % 100) < 6
    v = np.where(gap, 0.45, v)
    arr = np.zeros((m, n, 4), np.uint8)
    for i in range(3):
        arr[..., i] = np.clip(WOOD[i] * v, 0, 255).astype(np.uint8)
    arr[..., 3] = 255
    _TEX["wood"] = _rgba_img(arr)
    return _TEX["wood"]


def slate_tex():
    """a school slate: dark grey-green stone, faint chalk ghosts of old sums; periodic 512 px"""
    if "slate" in _TEX:
        return _TEX["slate"]
    n = 512
    lo = _periodic_noise(n, 40, 601)
    md = _periodic_noise(n, 5, 602)
    hi = _periodic_noise(n, 0.8, 603)
    smear = np.clip(_periodic_noise(n, 18, 604), 0, None)
    arr = np.zeros((n, n, 4), np.uint8)
    for i in range(3):
        v = SLATE[i] * (1 + 0.05 * lo + 0.04 * md + 0.05 * hi) + 16 * smear
        arr[..., i] = np.clip(v, 0, 255).astype(np.uint8)
    arr[..., 3] = 255
    _TEX["slate"] = _rgba_img(arr)
    return _TEX["slate"]


def _fill_tex(c, R, img, tile, a=1.0, off=None):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(clamp(a))
    _tile(c, img, R, tile, p, off=off or (R.left(), R.top()))


# ====================================================================== the sack (the unit)

def draw_sack(c, x, y, w, h, a=1.0, fill=1.0, rot=0.0, seed=0.0, lit=0.0, k=1.0):
    """One plain jute sack seen from above (no brand, no stencil), centred on (x, y), w x h: a rounded bag with bulging sides,
    coarse weave, the stitched mouth at the top (a band of twine). fill (0..1) swells it; lit (0..1) a vermilion rim."""
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.rotate(rot)
    sw = w * (0.86 + 0.14 * fill)
    R = skia.Rect.MakeXYWH(-sw / 2, -h / 2, sw, h)
    path = skia.Path()
    bul = w * 0.06 * fill
    path.moveTo(R.left() + w * 0.10, R.top())
    path.cubicTo(R.left() + w * 0.35, R.top() - bul, R.right() - w * 0.35, R.top() - bul, R.right() - w * 0.10, R.top())
    path.cubicTo(R.right() + bul, R.top() + h * 0.3, R.right() + bul, R.bottom() - h * 0.3, R.right() - w * 0.08, R.bottom())
    path.cubicTo(R.right() - w * 0.35, R.bottom() + bul, R.left() + w * 0.35, R.bottom() + bul, R.left() + w * 0.08, R.bottom())
    path.cubicTo(R.left() - bul, R.bottom() - h * 0.3, R.left() - bul, R.top() + h * 0.3, R.left() + w * 0.10, R.top())
    path.close()
    sp = skia.Path(path); sp.offset(w * 0.06, h * 0.07)
    c.drawPath(sp, paint(SH, 0.45 * a, blur=max(3.0, w * 0.06)))
    if k > 0.06:
        c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
        _fill_tex(c, R.makeOutset(20, 20), jute_tex(), max(60.0, w * 0.55), a, off=(R.left() + seed * 37, R.top()))
        c.drawPath(path, _rgrad(-sw * 0.2, -h * 0.25, max(sw, h) * 0.9, [(255, 240, 210, 0.22 * a), (0, 0, 0, 0.0),
                                                                          (0, 0, 0, 0.32 * a)], [0.0, 0.55, 1.0]))
        c.restore()
    else:
        c.drawPath(path, paint(JUTE, a))
    # the stitched mouth (a twine band across the top fifth) and two corner ears
    my = R.top() + h * 0.17
    c.drawLine(R.left() + w * 0.12, my, R.right() - w * 0.12, my, paint(JUTE_DK, 0.85 * a, stroke=max(2.0, h * 0.035)))
    if k > 0.08:
        n = 7
        for i in range(n):
            sx = R.left() + w * 0.16 + (sw - w * 0.32) * i / (n - 1)
            c.drawLine(sx - w * 0.02, my - h * 0.03, sx + w * 0.02, my + h * 0.03, paint((90, 66, 36), 0.8 * a,
                                                                                         stroke=max(1.5, h * 0.018)))
    for sx in (-1, 1):
        c.drawCircle(sx * (sw / 2 - w * 0.08), R.top() + h * 0.05, w * 0.06, paint(JUTE_DK, 0.9 * a))
    if lit > 0:
        c.drawPath(path, paint(ACC, a * lit, stroke=max(3.0, w * 0.045)))
    c.restore()


class SackRow(Item):
    """Sacks that arrive one by one (each drops in with a small bounce), in a grid (cols x rows, pitch px apart).
    SackRow(x0, y0, pitch, cols, rows, t_in, times=None, w=None, h=None, labels=(), label_size=72, lit=None)
    (x0, y0) = the centre of the first sack; times[i] = when sack i lands (default: all at t_in); labels[i] under sack i;
    lit = (t, indices) rims those sacks vermilion from t."""
    z = 30

    def __init__(self, x0, y0, pitch, cols, rows, t_in, times=None, w=None, h=None, labels=(), label_size=72,
                 lit=None, t_out=None, z=None, sfx=True, pitch_y=None, label_rgb=None, label_dy=None, slots=False):
        super().__init__(t_in, t_out, z, sfx)
        self.slots = slots
        self.x0, self.y0, self.pitch, self.cols, self.rows = x0, y0, pitch, cols, rows
        self.pitch_y = pitch_y or pitch
        self.n = cols * rows
        self.times = list(times) if times else [t_in] * self.n
        self.w = w or pitch * 0.82
        self.h = h or self.w * 1.18
        self.labels, self.ls, self.lit = list(labels), label_size, lit
        self.label_rgb = label_rgb or FMUTE
        self.label_dy = label_dy if label_dy is not None else self.h * 0.5 + label_size * 1.1

    def xy(self, i):
        return self.x0 + (i % self.cols) * self.pitch, self.y0 + (i // self.cols) * self.pitch_y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.pitch, self.y0 - self.pitch_y, self.x0 + self.cols * self.pitch,
                                  self.y0 + self.rows * self.pitch_y + self.ls * 2)

    def cues(self):
        if not self.sfx:
            return []
        ts = sorted(set(round(t, 2) for t in self.times if t > 0.1))
        return [("thud", t, 0.25, {}) for t in ts[:1]] + [("tick", t, 0.15, {}) for t in ts[1:]]

    def texts_for_check(self, res, t=None):
        out = []
        for i, s in enumerate(self.labels):
            if s and (t is None or t >= self.times[i]):
                x, y = self.xy(i)
                out.append((s, self.ls, "condb", (x, y + self.label_dy)))
        return out

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        for i in range(self.n):
            u = ramp(t, self.times[i], 0.30)
            if self.slots and u < 1:                       # an empty slot chalked on the floor until its sack lands
                x, y = self.xy(i)
                sp_ = paint(FINK, 0.32 * a0 * ramp(t, self.t_in, 0.3) * (1 - u), stroke=8)
                sp_.setPathEffect(skia.DashPathEffect.Make([34.0, 24.0], 0))
                c.drawRoundRect(skia.Rect.MakeXYWH(x - self.w * 0.45, y - self.h * 0.45, self.w * 0.9, self.h * 0.9), 40, 40, sp_)
                if i < len(self.labels) and self.labels[i] and u <= 0:
                    draw_text(c, res, self.labels[i], x, y + self.label_dy, self.ls, "condb", GHOST, a0 * ramp(t, self.t_in, 0.3), 0.04, "center")
            if u <= 0:
                continue
            x, y = self.xy(i)
            drop_y = (1 - ease_out_back(u)) * -self.h * 0.35
            sc = 1.0 + 0.10 * (1 - u)
            lit = 0.0
            if self.lit and t >= self.lit[0] and i in self.lit[1]:
                lit = ramp(t, self.lit[0], 0.3)
            draw_sack(c, x, y + drop_y, self.w * sc, self.h * sc, a0 * clamp(u * 2), 1.0, (_hash(i * 3.1) - 0.5) * 8,
                      _hash(i * 1.7), lit, k)
            if i < len(self.labels) and self.labels[i]:
                draw_text(c, res, self.labels[i], x, y + self.label_dy, self.ls, "condb", self.label_rgb, a0 * u, 0.04, "center")


# ====================================================================== the world

class GodownBoard(Item):
    """THE GODOWN AT DUSK, the whole world (see the module docstring).
    GodownBoard(stations=[(x, y, code)], ulabels=[(x, y, code)], jlabels=[(x, y, numeral, title, sub, code)],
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
        self.lanterns = [(x, y) for (x, y, _c) in stations]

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
            key = ("godown", id(self), cs)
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
        """x of the cross-aisle from aisle ch to aisle ch + 1 (at its row's end bay), None for the last aisle"""
        if ch >= NROW:
            return None
        return X_RIGHT if ch % 2 == 1 else X_LEFT

    def _bay(self, c, rect, y0, y1, k, ch):
        """the stack bay between two aisles: timber dunnage under rows of plain jute sacks; a cross-aisle gap at the row's end"""
        T = skia.Rect.MakeLTRB(RUN_X0 - 1500, y0, RUN_X1 + 1500, y1)
        Ti = skia.Rect.MakeLTRB(max(rect.left(), T.left()), max(rect.top(), T.top()),
                                min(rect.right(), T.right()), min(rect.bottom(), T.bottom()))
        if Ti.width() <= 0 or Ti.height() <= 0:
            return
        c.drawRect(Ti, paint((30, 28, 27), 1.0))
        cxs = self._cross_x(ch)
        gaps = [(cxs - CROSS_W / 2, cxs + CROSS_W / 2)] if cxs is not None else []
        # dunnage (timber) under the stacks
        D = skia.Rect.MakeLTRB(Ti.left(), y0 + 70, Ti.right(), y1 - 70)
        if k > 0.05:
            _tile(c, wood_tex(), D, 600.0, skia.Paint(), off=(0.0, y0 + 70))
        else:
            c.drawRect(D, paint(WOOD, 1.0))
        # the sacks: a staggered grid of tops (pitch 300 x 240), skipping the cross-aisle
        pw, ph = 300.0, 236.0
        rows = int((y1 - y0 - 160) // ph)
        if k > 0.03:
            x = math.floor(Ti.left() / pw) * pw - pw
            while x < Ti.right() + pw:
                for r_ in range(rows):
                    sx = x + (pw / 2 if r_ % 2 else 0) + pw / 2
                    sy = y0 + 110 + ph / 2 + r_ * ph
                    if any(g0 - 120 < sx < g1 + 120 for g0, g1 in gaps):
                        continue
                    hh = _hash(sx * 0.013 + sy * 0.071)
                    draw_sack(c, sx, sy, pw * 0.92, ph * 1.02, 1.0, 1.0, (hh - 0.5) * 10, hh, 0.0, k)
                x += pw
        else:
            c.drawRect(skia.Rect.MakeLTRB(Ti.left(), y0 + 110, Ti.right(), y1 - 110), paint(JUTE_DK, 1.0))
        for g0, g1 in gaps:
            G = skia.Rect.MakeLTRB(g0, y0, g1, y1)
            if _rect_hit(G, Ti):
                Gi = skia.Rect.MakeLTRB(max(G.left(), Ti.left()), G.top(), min(G.right(), Ti.right()), G.bottom())
                _tile(c, basalt_tex(), Gi, 1200.0, skia.Paint(), off=(0.0, 0.0)) if k > 0.05 else c.drawRect(Gi, paint(BASALT, 1.0))
                self._scale(c, (g0 + g1) / 2, (y0 + y1) / 2, k)
        # the aisles' kerbs throw a soft shadow onto the bay
        c.drawRect(skia.Rect.MakeLTRB(Ti.left(), y0, Ti.right(), y0 + 120), _vgrad(0, y0, 0, y0 + 120, [(0, 0, 0, 0.45), (0, 0, 0, 0)]))
        c.drawRect(skia.Rect.MakeLTRB(Ti.left(), y1 - 80, Ti.right(), y1), _vgrad(0, y1 - 80, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 0.40)]))

    def _scale(self, c, x, y, k):
        """an iron platform weighing scale in the cross-aisle: a chequered deck, its beam and pillar, a poise weight"""
        R = skia.Rect.MakeXYWH(x - 900, y - 380, 1800, 760)
        drop(c, R, 0.55, 80, 30)
        c.drawRect(R, paint((60, 62, 64), 1.0))
        if k > 0.05:
            yy = R.top() + 40
            while yy < R.bottom() - 30:
                xx = R.left() + 40 + (40 if int((yy - R.top()) // 80) % 2 else 0)
                while xx < R.right() - 40:
                    c.drawRect(skia.Rect.MakeXYWH(xx, yy, 44, 14), paint((92, 94, 98), 0.9))
                    xx += 80
                yy += 80
        c.drawRect(R, paint((24, 24, 26), 1.0, stroke=26))
        px, py = R.right() + 180, y
        c.drawCircle(px + 30, py + 30, 110, paint(SH, 0.5, blur=18))
        c.drawCircle(px, py, 100, _rgrad(px - 30, py - 30, 130, [(120, 124, 130), (40, 42, 46)]))
        c.drawRect(skia.Rect.MakeLTRB(px - 24, py - 640, px + 24, py - 100), paint((46, 48, 52), 1.0))
        c.drawRect(skia.Rect.MakeLTRB(px - 24, py - 640, px - 8, py - 100), paint((140, 144, 150), 0.7))
        c.drawRect(skia.Rect.MakeXYWH(px - 60, py - 470, 120, 90), paint((150, 120, 60), 1.0))

    def _aisle(self, c, rect, Rn, k):
        Ri = skia.Rect.MakeLTRB(max(rect.left(), Rn.left()), max(rect.top(), Rn.top()),
                                min(rect.right(), Rn.right()), min(rect.bottom(), Rn.bottom()))
        if Ri.width() <= 0 or Ri.height() <= 0:
            return
        if k > 0.05:
            _tile(c, basalt_tex(), Ri, 1200.0, skia.Paint(), off=(0.0, Rn.top()))
        else:
            c.drawRect(Ri, paint(BASALT, 1.0))
        # a kerb of dressed stone along both long sides (a lighter band) with a swept line of dust inside it
        for top in (True, False):
            K = skia.Rect.MakeLTRB(Ri.left(), Rn.top(), Ri.right(), Rn.top() + 60) if top else \
                skia.Rect.MakeLTRB(Ri.left(), Rn.bottom() - 60, Ri.right(), Rn.bottom())
            if _rect_hit(K, rect):
                c.drawRect(K, paint((104, 102, 98), 1.0))
                c.drawRect(K, _vgrad(0, K.top(), 0, K.bottom(), [(255, 255, 255, 0.10), (0, 0, 0, 0.25)]))
                D = K.makeOffset(0, 90 if top else -90)
                c.drawRect(skia.Rect.MakeLTRB(D.left(), D.centerY() - 14, D.right(), D.centerY() + 14), paint(DUST, 0.16, blur=10))

    def _static(self, c, res, rect, k):
        c.drawRect(rect, paint(BG, 1.0))
        for ch in range(1, NROW + 1):
            y = row_y(ch)
            for (ty0, ty1) in ((y + RUN_Y1, y + RY + RUN_Y0),) + (((self.rect.top(), y + RUN_Y0),) if ch == 1 else ()):
                if _rect_hit(rect, skia.Rect.MakeLTRB(rect.left(), ty0, rect.right(), min(ty1, self.rect.bottom()))):
                    self._bay(c, rect, ty0, min(ty1, self.rect.bottom()), k, ch if ty0 > y else 0)
            Rn = skia.Rect.MakeLTRB(RUN_X0, y + RUN_Y0, RUN_X1, y + RUN_Y1)
            if not _rect_hit(rect, Rn.makeOutset(300, 300)):
                continue
            self._aisle(c, rect, Rn, k)
        # stations: a faint chalked zone (dashed outline) under each, its code chalked small at the bottom right
        for (x, y, code) in self.stations:
            B = skia.Rect.MakeLTRB(x - 1900, y - 860, x + 1900, y + 840)
            if not _rect_hit(rect, B.makeOutset(100, 100)):
                continue
            p = paint(FINK, 0.16, stroke=9); p.setPathEffect(skia.DashPathEffect.Make([60.0, 50.0], 0))
            c.drawRect(B, p)
            if res is not None and k > 0.05:
                draw_text(c, res, code, B.right() - 60, B.bottom() - 90, 64, "head", FINK, 0.26, 0.06, "right")
        for (x, y, h1, h2, ch, p_) in self.props:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - 1100, y - 1100, 2200, 2200)):
                self._prop(c, x, y, h1, h2, k)
        for (x, y) in self.lanterns:
            for (lx, ly) in ((x - 2000, y - 1050), (x + 2000, y - 1050)):
                if _rect_hit(rect, skia.Rect.MakeXYWH(lx - 200, ly - 200, 400, 400)):
                    self._lantern(c, lx, ly, k)
        if res is not None:
            for (x, y, code) in self.ulabels:
                if _rect_hit(rect, skia.Rect.MakeXYWH(x - PLATE_W, y - PLATE_H, 2 * PLATE_W, 2 * PLATE_H)):
                    self._slate(c, skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H), k, frame=False)
            for (x, y, num, title, sub, code) in self.jlabels:
                if _rect_hit(rect, skia.Rect.MakeXYWH(x - PLATE_W, y - PLATE_H, 2 * PLATE_W, 2 * PLATE_H)):
                    self._slate(c, skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H), k)
                    self._jplate(c, res, x, y, num, title, sub)
            L_ = self.legend_rect
            if self.legend and _rect_hit(rect, L_.makeOutset(200, 200)):
                self._slate(c, L_, k)
                for i, s in enumerate(self.legend):
                    sz = (120, 96, 84)[min(i, 2)]
                    draw_text(c, res, s, L_.left() + 110, L_.top() + 200 + i * 215,
                              min(sz, kit.fit(res, s, L_.width() - 220, "head" if i == 0 else "condb", 0.04)),
                              "head" if i == 0 else "condb", ACC if i == 0 else FINK, 0.95, 0.04, "left")

    def _slate(self, c, R, k, frame=True, rr=14):
        """a slate board in a teak frame, lying on the floor"""
        drop(c, R.makeOutset(40, 40), 0.55, 60, 30)
        if frame:
            c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(60, 60), rr + 18, rr + 18), paint(TEAK, 1.0))
            c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(60, 60), rr + 18, rr + 18),
                        _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 230, 190, 0.16), (0, 0, 0, 0.0), (0, 0, 0, 0.30)]))
        else:
            c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(40, 40), rr + 10, rr + 10), paint(WOOD_DK, 1.0))
        if k > 0.05:
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, rr, rr), skia.ClipOp.kIntersect, True)
            _tile(c, slate_tex(), R, 512.0 * 2, skia.Paint(), off=(R.left(), R.top()))
            c.restore()
        else:
            c.drawRRect(skia.RRect.MakeRectXY(R, rr, rr), paint(SLATE, 1.0))
        c.drawRRect(skia.RRect.MakeRectXY(R, rr, rr), _vgrad(R.left(), R.top(), R.right(), R.bottom(),
                                                            [(255, 255, 255, 0.06), (0, 0, 0, 0.0), (0, 0, 0, 0.22)]))

    def _jplate(self, c, res, x, y, num, title, sub):
        R = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
        draw_text(c, res, num, R.left() + 230, y + 300, 640, "fig", (150, 150, 146), 0.90, 0.0, "left")   # dim chalk, before it lights
        tx = R.left() + 230 + kit.text_width(res, num, 640, "fig", 0.0) + 170
        wmax = R.right() - 180 - tx
        s1 = min(230, kit.fit(res, title, wmax, "head", 0.02))
        draw_text(c, res, title, tx, y + 10, s1, "head", FINK, 0.95, 0.02, "left")
        s2 = min(100, kit.fit(res, sub, wmax, "condb", 0.05))
        draw_text(c, res, sub, tx, y + 230, s2, "condb", FMUTE, 0.92, 0.05, "left")

    def _lantern(self, c, x, y, k):
        """a hurricane lantern hanging low, seen from above: the glowing chimney inside a wire guard, the tin cap"""
        c.drawCircle(x, y, 170, _rgrad(x, y, 170, [(255, 214, 140, 0.55), (255, 190, 110, 0.18), (0, 0, 0, 0)], [0, 0.45, 1.0]))
        c.drawCircle(x, y, 78, paint((255, 236, 190), 0.95))
        c.drawCircle(x, y, 78, paint((70, 60, 48), 1.0, stroke=10))
        if k > 0.06:
            for a_ in range(0, 360, 45):
                r_ = math.radians(a_)
                c.drawLine(x + 40 * math.cos(r_), y + 40 * math.sin(r_), x + 92 * math.cos(r_), y + 92 * math.sin(r_),
                           paint((60, 52, 40), 0.9, stroke=6))
        c.drawCircle(x, y, 38, paint((90, 78, 60), 1.0))
        c.drawCircle(x - 10, y - 10, 12, paint((200, 190, 170), 0.8))

    def _prop(self, c, x, y, h1, h2, k):
        """things on the aisle floor between the stations: a broom, a wooden grain scoop, a stack of iron scale weights, an
        open sack with its mouth rolled down, a folded tarpaulin, a steel trunk, coils of jute twine"""
        if h1 < 0.18:                                           # an open sack, mouth rolled down, wheat inside, a scoop in it
            c.save(); c.translate(x, y); c.rotate(-6 + 12 * h2)
            c.drawCircle(40, 50, 330, paint(SH, 0.45, blur=30))
            c.drawCircle(0, 0, 330, paint(JUTE_DK, 1.0))
            if k > 0.05:
                c.save(); c.clipPath(skia.Path.Circle(0, 0, 330)); _fill_tex(c, skia.Rect.MakeXYWH(-340, -340, 680, 680), jute_tex(), 200.0); c.restore()
            c.drawCircle(0, 0, 250, paint((120, 92, 56), 1.0, stroke=40))
            c.drawCircle(0, 0, 232, paint(GRAIN, 1.0))
            if k > 0.05:
                c.save(); c.clipPath(skia.Path.Circle(0, 0, 232)); _fill_tex(c, skia.Rect.MakeXYWH(-240, -240, 480, 480), grain_tex(), 140.0); c.restore()
            c.drawCircle(0, 0, 232, _rgrad(-60, -60, 300, [(255, 240, 200, 0.2), (0, 0, 0, 0), (0, 0, 0, 0.35)], [0, 0.5, 1]))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-60, -120, 300, 120), 50, 50), paint((150, 104, 60), 1.0))
            c.drawRect(skia.Rect.MakeXYWH(230, -80, 300, 40), paint((120, 80, 44), 1.0))
            c.restore()
        elif h1 < 0.36:                                         # a stack of iron scale weights (discs) and a broom
            for j, (wx, wy, r) in enumerate(((-200, -40, 150), (-200, -40, 118), (-200, -40, 86), (160, 90, 120), (160, 90, 90))):
                c.drawCircle(x + wx + 18, y + wy + 22, r, paint(SH, 0.35, blur=12))
                c.drawCircle(x + wx, y + wy, r, _rgrad(x + wx - r * 0.3, y + wy - r * 0.3, r * 1.2, [(104, 106, 110), (36, 37, 40)]))
                c.drawCircle(x + wx, y + wy, r, paint((20, 20, 22), 0.8, stroke=6))
            c.save(); c.translate(x + 60, y - 380); c.rotate(14 + 20 * h2)
            c.drawRect(skia.Rect.MakeXYWH(-620, -14, 760, 28), paint((140, 100, 56), 1.0))
            for q in range(26):
                c.drawLine(140, -60 + q * 5, 460, -110 + q * 9, paint((196, 170, 110), 0.85, stroke=7))
            c.restore()
        elif h1 < 0.54:                                         # a folded tarpaulin (dark blue-green) with a coil of twine on it
            c.save(); c.translate(x, y); c.rotate(-4 + 8 * h2)
            T = skia.Rect.MakeXYWH(-560, -300, 1120, 600)
            drop(c, T, 0.5, 50, 24)
            c.drawRect(T, paint((44, 64, 66), 1.0))
            for j in range(1, 4):
                c.drawLine(-560, -300 + j * 150, 560, -300 + j * 150, paint((24, 36, 38), 0.8, stroke=10))
            c.drawRect(T, _vgrad(-560, -300, 560, 300, [(255, 255, 255, 0.08), (0, 0, 0, 0.0), (0, 0, 0, 0.2)]))
            for r in (170, 140, 110, 80):
                c.drawCircle(220, -20, r, paint((196, 164, 104), 0.95, stroke=16))
            c.restore()
        elif h1 < 0.72:                                         # a steel trunk, closed, with a hasp (no name on it)
            c.save(); c.translate(x, y); c.rotate(-3 + 6 * h2)
            B = skia.Rect.MakeXYWH(-500, -260, 1000, 520)
            drop(c, B, 0.55, 60, 24)
            c.drawRRect(skia.RRect.MakeRectXY(B, 30, 30), _vgrad(-500, -260, 500, 260, [(150, 156, 160), (96, 100, 106), (70, 74, 78)]))
            for xx in (-400, 0, 400):
                c.drawRect(skia.Rect.MakeXYWH(xx - 20, -260, 40, 520), paint((60, 62, 66), 0.9))
            c.drawRect(skia.Rect.MakeXYWH(-50, 200, 100, 80), paint((40, 40, 44), 1.0))
            c.restore()
        elif h1 < 0.86:                                         # a low wooden grain measure (a square box) and a scoop
            c.save(); c.translate(x, y); c.rotate(8 * h2)
            B = skia.Rect.MakeXYWH(-260, -260, 520, 520)
            drop(c, B, 0.5, 40, 20)
            c.drawRect(B, paint(TEAK, 1.0))
            c.drawRect(B.makeInset(50, 50), paint(GRAIN, 1.0))
            if k > 0.05:
                _fill_tex(c, B.makeInset(50, 50), grain_tex(), 140.0)
            c.drawRect(B.makeInset(50, 50), paint(SH, 0.25, stroke=20))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(330, -70, 380, 140), 60, 60), paint((150, 104, 60), 1.0))
            c.restore()
        else:                                                   # two loose sacks leaning together
            draw_sack(c, x - 180, y, 420, 520, 1.0, 1.0, -12 + 6 * h2, h2, 0.0, k)
            draw_sack(c, x + 200, y + 40, 420, 520, 1.0, 0.9, 10 - 4 * h2, h1, 0.0, k)


class DuskLight(Item):
    """Dusk in the godown: the view a touch cooler and darker, a warm lantern pool over each station and board (screen blend).
    Over the board, under the objects."""
    z = -80

    def __init__(self, points, extent=EXTENT, t_in=-1.0, strength=1.0):
        super().__init__(t_in, None, None, False)
        self.points = list(points)
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.strength = strength

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        v = res.view.makeOutset(600, 600)
        c.drawRect(v, paint((8, 14, 32), 0.22 * self.strength))
        for j, (x, y) in enumerate(self.points):
            if not _rect_hit(v, skia.Rect.MakeXYWH(x - 3400, y - 2600, 6800, 5200)):
                continue
            fl = 1.0 + 0.05 * math.sin(t * 6.1 + j * 1.7) + 0.03 * math.sin(t * 13.7 + j * 2.9)     # the lanterns flicker
            p = _rgrad(x, y - 200, 3100, [(255, 190, 110, 0.30 * self.strength * fl), (255, 176, 100, 0.10 * self.strength * fl),
                                         (0, 0, 0, 0.0)], [0.0, 0.55, 1.0])
            p.setBlendMode(skia.BlendMode.kScreen)
            c.drawRect(skia.Rect.MakeXYWH(x - 3400, y - 2600, 6800, 5200), p)


# ====================================================================== objects that move and change

class GrainBin(Item):
    """A long wooden bin lying on the floor (a bar on ONE linear ₹ scale): a JUTE fill (money PUT IN) from the floor up, and a
    WHEAT fill (the GAIN) on top of it. GrainBin(x, base_y, w, px_per_unit, top_units, t_in, put=[(t, v)], total=[(t, v)],
    bands=None, t_out=None). put / total are keys (v in the scale's units, eased between keys). bands = units per band on the
    jute (faint stitched lines, e.g. one per year). The bin's inner top is at base_y - top_units * px_per_unit."""
    z = 30

    def __init__(self, x, base_y, w, ppu, top_units, t_in, put=(), total=(), bands=None, t_out=None, z=None, sfx=True,
                 pour=True, below=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.base, self.w, self.ppu, self.top_units = x, base_y, w, ppu, top_units
        self.put, self.total, self.bands, self.pour = list(put), list(total), bands, pour
        self.below = below                 # (stage 2) the value may fall BELOW the money put in: the jute then stops at the
                                           # value and the part of the money put in that is gone shows as a hatched, empty band

    def top_y(self, units):
        return self.base - units * self.ppu

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.top_y(self.top_units) - 200, self.x + self.w, self.base + 200)

    def cues(self):
        if not self.sfx:
            return []
        out = []
        for (t0, v0), (t1, v1) in zip(self.total, self.total[1:]):
            if v1 > v0 + 1e-6 and t0 > 0.1:
                out.append(("pour", t0, 0.35, {"dur": t1 - t0}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        x0, x1 = self.x - self.w / 2, self.x + self.w / 2
        ytop = self.top_y(self.top_units)
        O = skia.Rect.MakeLTRB(x0 - 34, ytop - 34, x1 + 34, self.base + 34)
        drop(c, O, 0.5 * a, 50, 24)
        # the timber sides and the dark inside
        c.drawRect(O, paint(WOOD_DK, a))
        if k > 0.05:
            p_ = skia.Paint(AntiAlias=True); p_.setAlphaf(a)
            c.save(); c.translate(O.left(), O.top()); c.rotate(90); c.translate(-O.left(), -O.top())
            _tile(c, wood_tex(), skia.Rect.MakeXYWH(O.left(), O.top() - O.width(), O.height(), O.width()), 600.0, p_,
                  off=(O.left(), O.top() - O.width()))
            c.restore()
        I = skia.Rect.MakeLTRB(x0, ytop, x1, self.base)
        c.drawRect(I, paint((22, 20, 18), a))
        c.drawRect(I, _vgrad(x0, 0, x1, 0, [(0, 0, 0, 0.5), (0, 0, 0, 0.0), (0, 0, 0, 0.35)], None, a))
        put = max(0.0, _keyed(self.put, t))
        if self.below:                                     # (stage 2) the value may sit below the money put in
            tot = max(0.0, _keyed(self.total, t))
            jt = min(put, tot)
        else:
            tot = max(put, _keyed(self.total, t))
            jt = put
        yp = self.top_y(jt)
        yt = self.top_y(tot)
        if jt > 0:
            P = skia.Rect.MakeLTRB(x0 + 8, yp, x1 - 8, self.base - 8)
            if k > 0.05:
                _fill_tex(c, P, jute_tex(), 160.0, a, off=(x0, self.base))
            else:
                c.drawRect(P, paint(JUTE, a))
            c.drawRect(P, _vgrad(x0, 0, x1, 0, [(0, 0, 0, 0.25), (255, 240, 210, 0.10), (0, 0, 0, 0.30)], None, a))
            if self.bands and k > 0.04:
                n = int(jt / self.bands + 1e-6)
                for j in range(1, n + 1):
                    yb = self.top_y(j * self.bands)
                    if yb < yp + 2:
                        break
                    c.drawLine(x0 + 14, yb, x1 - 14, yb, paint(JUTE_DK, 0.9 * a, stroke=5))
            c.drawLine(x0 + 8, yp, x1 - 8, yp, paint(JUTE_LT, 0.9 * a, stroke=6))
            if self.pour and any(t0 <= t < t1 and v1 > v0 for (t0, v0), (t1, v1) in zip(self.put, self.put[1:])):
                # money going in: a falling stream of sacking (dashes moving down) from the bin's top to the jute's level
                sp_ = paint(JUTE_LT, 0.85 * a, stroke=self.w * 0.10)
                sp_.setPathEffect(skia.DashPathEffect.Make([60.0, 40.0], -(t * 900.0) % 100.0))
                c.drawLine(self.x, ytop + 10, self.x, yp - 10, sp_)
        if self.below and tot < put - 1e-6:                # the part of the money put in that is gone: an empty, hatched band
            yP = self.top_y(put)
            Lr = skia.Rect.MakeLTRB(x0 + 8, yP, x1 - 8, yt)
            c.drawRect(Lr, paint((30, 27, 24), 0.85 * a))
            c.save(); c.clipRect(Lr, skia.ClipOp.kIntersect, True)
            hp = paint(JUTE_DK, 0.75 * a, stroke=7)
            step = 46.0
            xx = x0 - (yt - yP)
            while xx < x1:
                c.drawLine(xx, yt, xx + (yt - yP), yP, hp)
                xx += step
            c.restore()
            op = paint(JUTE_LT, 0.9 * a, stroke=7); op.setPathEffect(skia.DashPathEffect.Make([30.0, 20.0], 0))
            c.drawRect(Lr.makeInset(4, 4), op)
        if tot > put + 1e-6:
            G = skia.Rect.MakeLTRB(x0 + 8, yt, x1 - 8, yp)
            if k > 0.05:
                _fill_tex(c, G, grain_tex(), 400.0, a, off=(x0, 0.0))
            else:
                c.drawRect(G, paint(GRAIN, a))
            c.drawRect(G, _vgrad(x0, 0, x1, 0, [(80, 40, 0, 0.30), (255, 240, 200, 0.12), (80, 40, 0, 0.35)], None, a))
            # the heaped top of the grain (a soft crown) and, while it rises, a falling stream
            c.drawOval(skia.Rect.MakeLTRB(x0 + 8, yt - 26, x1 - 8, yt + 26), paint(GRAIN_LT, 0.9 * a))
            rising = any(t0 <= t < t1 and v1 > v0 for (t0, v0), (t1, v1) in zip(self.total, self.total[1:]))
            if rising and self.pour:
                sw = self.w * 0.16
                c.drawRect(skia.Rect.MakeLTRB(self.x - sw / 2, ytop - 20, self.x + sw / 2, yt), _vgrad(0, ytop, 0, yt, [
                    (250, 220, 150, 0.0), (250, 220, 150, 0.85)], None, a))
                gp = paint(GRAIN_LT, 0.9 * a, stroke=sw * 0.5)
                gp.setPathEffect(skia.DashPathEffect.Make([24.0, 30.0], -(t * 1400.0) % 54.0))
                c.drawLine(self.x, ytop + 10, self.x, yt - 10, gp)
        # rim highlight
        c.drawRect(O, paint((150, 116, 76), 0.6 * a, stroke=8))


class ChalkLine(Item):
    """A mason's chalk line snapped across: a dashed line in red chalk that draws from a to b at t_in (dur), with a puff of chalk
    dust along it. ChalkLine((x0, y), (x1, y), t_in, dur=0.35, width=16, rgb=ACC, dash=(70, 44))"""
    z = 56

    def __init__(self, a, b, t_in, dur=0.35, width=16, rgb=ACC, dash=(70.0, 44.0), t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.dur, self.wd, self.rgb, self.dash = a, b, dur, width, rgb, dash

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.a, self.b
        return skia.Rect.MakeLTRB(min(x0, x1) - 200, min(y0, y1) - 200, max(x0, x1) + 200, max(y0, y1) + 200)

    def cues(self):
        return [("snap", self.t_in, 0.45, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        (x0, y0), (x1, y1) = self.a, self.b
        ex, ey = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        puff = 1 - ramp(t, self.t_in + self.dur * 0.6, 0.9)
        if puff > 0:
            c.drawLine(x0, y0, ex, ey, paint(self.rgb, 0.22 * puff * a, stroke=self.wd * 5, blur=self.wd * 1.6))
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kButt_Cap)
        p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawLine(x0, y0, ex, ey, p)


class Slate(Item):
    """A clerk's slate in a teak frame, lying on the floor: chalk lines, each PALE from t_in (laid out: no blank slate) and lit
    at its time. Slate(x, y, w, h, t_in, lines=[(text, size, font, rgb, lit_t)], align='left', pad=90, gap=1.34,
    marks=[(line index, t)] underlines a line in vermilion chalk at t). (x, y) = centre."""
    z = 38

    def __init__(self, x, y, w, h, t_in, lines, align="left", pad=90.0, gap=1.34, marks=(), t_out=None, z=None, sfx=True,
                 frame=True, pale=True, top=None, rot=0.0, qmark=False):
        super().__init__(t_in, t_out, z, sfx)
        self.qmark = qmark                 # (stage 2) a pale (unlit) line shows "?" for each digit: no figure before its word
        self.x, self.y, self.w, self.h, self.lines = x, y, w, h, list(lines)
        self.align, self.pad, self.gap, self.marks, self.frame, self.pale = align, pad, gap, list(marks), frame, pale
        self.top, self.rot = top, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        out = []
        if self.sfx:
            ts = sorted(set(round(l[4], 2) for l in self.lines if l[4] is not None and l[4] > self.t_in + 0.2))
            out += [("chalk", t, 0.3, {}) for t in ts]
            out += [("chalk", t, 0.25, {}) for (_i, t) in self.marks if t > 0.1]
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
        drop(c, R.makeOutset(30, 30), 0.5 * a, 46, 24)
        if self.frame:
            c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(38, 38), 22, 22), paint(TEAK, a))
            c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(38, 38), 22, 22),
                        _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 230, 190, 0.18), (0, 0, 0, 0.0), (0, 0, 0, 0.30)], None, a))
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, 10, 10), skia.ClipOp.kIntersect, True)
        if k > 0.05:
            _fill_tex(c, R, slate_tex(), 1024.0, a, off=(R.left() + self.x * 0.37 % 512, R.top()))
        else:
            c.drawRect(R, paint(SLATE, a))
        c.restore()
        tx = self._tx()
        al = "center" if self.align == "center" else "left"
        rows = self._rows(res)
        for idx, (s, size, font, rgb, lit_t, y) in enumerate(rows):
            v = 1.0 if lit_t is None else ramp(t, lit_t, 0.3)
            if v <= 0 and not self.pale:
                continue
            col = _mix((96, 100, 100), rgb, v) if self.pale else rgb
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


class Copies(Item):
    """A ratio made visible: dashed copies of the shorter bar's height stacked along the longer bar (from its base), the last
    copy partial. Copies(x, base_y, w, unit_h, ratio, t_in, step=0.22, rgb=ACC)"""
    z = 57

    def __init__(self, x, base_y, w, unit_h, ratio, t_in, step=0.22, rgb=ACC, width=10, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.base, self.w, self.uh, self.ratio, self.step, self.rgb, self.wd = x, base_y, w, unit_h, ratio, step, rgb, width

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
            p = paint(self.rgb, a * u, stroke=self.wd)
            p.setPathEffect(skia.DashPathEffect.Make([36.0, 24.0], 0))
            if frac < 1.0:
                c.drawLine(R.left(), R.bottom(), R.left(), R.top(), p)
                c.drawLine(R.right(), R.bottom(), R.right(), R.top(), p)
                c.drawLine(R.left(), R.bottom(), R.right(), R.bottom(), p)
            else:
                c.drawRect(R, p)


class GrainHeap(Item):
    """A heap of wheat from above (a cone: lit side, shadow side, grains): its radius grows to r at grow_t (over dur).
    GrainHeap(x, y, r, t_in, grow_t=None, dur=0.6, start_r=0.0, label=None)"""
    z = 32

    def __init__(self, x, y, r, t_in, grow_t=None, dur=0.6, start_r=0.0, t_out=None, z=None, sfx=True, spot=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.grow_t, self.dur, self.start_r = x, y, r, grow_t if grow_t is not None else t_in, dur, start_r
        self.spot = spot                   # (stage 2) a chalked pour spot of this radius until the heap grows (no figure)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 1.6, self.y - self.r * 1.6, self.r * 3.2, self.r * 3.2)

    def cues(self):
        return [("pour", self.grow_t, 0.3, {"dur": self.dur})] if (self.sfx and self.grow_t > 0.1) else []

    def radius(self, t):
        return self.start_r + (self.r - self.start_r) * ease_out_cubic(ramp(t, self.grow_t, self.dur))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        rr = self.radius(t)
        if self.spot and a > 0 and rr < self.spot * 0.9:
            sp_ = paint(FINK, 0.30 * a * (1 - clamp(rr / self.spot)), stroke=7)
            sp_.setPathEffect(skia.DashPathEffect.Make([26.0, 20.0], 0))
            c.drawCircle(self.x, self.y, self.spot, sp_)
        if a <= 0 or rr <= 2:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        x, y = self.x, self.y
        c.drawOval(skia.Rect.MakeXYWH(x - rr * 1.08 + rr * 0.12, y - rr * 0.98 + rr * 0.14, rr * 2.16, rr * 1.96), paint(SH, 0.45 * a, blur=rr * 0.12))
        path = skia.Path.Circle(x, y, rr)
        c.drawPath(path, paint(GRAIN, a))
        if k > 0.05:
            c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
            _fill_tex(c, skia.Rect.MakeXYWH(x - rr, y - rr, 2 * rr, 2 * rr), grain_tex(), 360.0, a, off=(x, y))
            c.restore()
        # the cone's light (upper left) and shadow (lower right), the peak
        c.drawPath(path, _rgrad(x - rr * 0.35, y - rr * 0.35, rr * 1.3, [(255, 246, 214, 0.34 * a), (255, 240, 200, 0.0),
                                                                          (60, 30, 0, 0.42 * a)], [0.0, 0.45, 1.0]))
        c.drawCircle(x, y, rr * 0.08, paint(GRAIN_LT, 0.8 * a))


class PriceChalk(Item):
    """A small slate with a chalked price (the day's NAV). (x, y) = centre. PriceChalk(x, y, w, h, t_in, head, price, lit_t=None)"""
    z = 39

    def __init__(self, x, y, w, h, t_in, head, price, lit_t=None, head_size=72, price_size=150, t_out=None, z=None, sfx=True,
                 price_rgb=FINK):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.head, self.price, self.lit_t = x, y, w, h, head, price, lit_t
        self.hs, self.ps, self.price_rgb = head_size, price_size, price_rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def texts_for_check(self, res, t=None):
        out = [(self.head, self.hs, "condb", (self.x, self.y - self.h / 2 + 70 + self.hs * 0.7))]
        if self.price and (t is None or self.lit_t is None or t >= self.lit_t):
            out.append((self.price, self.ps, "hand", (self.x, self.y + self.h / 2 - 70)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R.makeOutset(24, 24), 0.5 * a, 36, 18)
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(28, 28), 16, 16), paint(TEAK, a))
        if k > 0.05:
            _fill_tex(c, R, slate_tex(), 1024.0, a, off=(R.left() + 91, R.top()))
        else:
            c.drawRect(R, paint(SLATE, a))
        draw_text(c, res, self.head, self.x, R.top() + 70 + self.hs * 0.7, self.hs, "condb", FMUTE, a, 0.05, "center")
        if self.price:
            v = 1.0 if self.lit_t is None else ramp(t, self.lit_t, 0.25)
            if v > 0:
                draw_text(c, res, self.price, self.x, R.bottom() - 70, self.ps, "hand", self.price_rgb, a * v, 0.02, "center")


class ClockDial(Item):
    """A clerk's table clock from above: a round face, hour ticks, hands set at hh:mm; a vermilion sector from 12 to the cut-off
    (hh:mm) fills at mark_t. (x, y) = centre. ClockDial(x, y, r, t_in, hh=3, mm=0, mark_t=None, spin_t=None)"""
    z = 36

    def __init__(self, x, y, r, t_in, hh=3, mm=0, mark_t=None, spin_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.hh, self.mm, self.mark_t, self.spin_t = x, y, r, hh, mm, mark_t, spin_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 1.5, self.y - self.r * 1.5, self.r * 3, self.r * 3)

    def cues(self):
        return [("tick", self.mark_t, 0.3, {})] if (self.sfx and self.mark_t and self.mark_t > 0.1) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + r * 0.08, y + r * 0.10, r * 1.08, paint(SH, 0.5 * a, blur=r * 0.08))
        c.drawCircle(x, y, r * 1.08, _rgrad(x - r * 0.3, y - r * 0.3, r * 1.4, [(120, 124, 130), (44, 46, 50)], None, a))
        c.drawCircle(x, y, r, paint((236, 228, 206), a))
        hour = (self.hh % 12) + self.mm / 60.0
        if self.mark_t is not None:
            u = ease_out_cubic(ramp(t, self.mark_t, 0.6))
            if u > 0:
                R = skia.Rect.MakeXYWH(x - r * 0.92, y - r * 0.92, r * 1.84, r * 1.84)
                path = skia.Path(); path.moveTo(x, y); path.arcTo(R, -90, hour * 30 * u, False); path.close()
                c.drawPath(path, paint(ACC, 0.55 * a))
        for i in range(12):
            ang = math.radians(i * 30 - 90)
            r0 = r * (0.78 if i % 3 == 0 else 0.84)
            c.drawLine(x + r0 * math.cos(ang), y + r0 * math.sin(ang), x + r * 0.92 * math.cos(ang), y + r * 0.92 * math.sin(ang),
                       paint((40, 36, 32), a, stroke=r * (0.05 if i % 3 == 0 else 0.025)))
        sp = 0.0
        if self.spin_t is not None:
            sp = (1 - ease_out_cubic(ramp(t, self.spin_t, 1.0))) * -360
        ah = math.radians(hour * 30 - 90 + sp / 12)
        am = math.radians(self.mm * 6 - 90 + sp)
        ph = paint((30, 28, 26), a, stroke=r * 0.07); ph.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x, y, x + r * 0.50 * math.cos(ah), y + r * 0.50 * math.sin(ah), ph)
        pm = paint((30, 28, 26), a, stroke=r * 0.045); pm.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x, y, x + r * 0.76 * math.cos(am), y + r * 0.76 * math.sin(am), pm)
        c.drawCircle(x, y, r * 0.06, paint(ACC, a))


class TrustPlan(Item):
    """The mutual fund as a trust, drawn as a sealed godown seen from above: thick walls, sacks inside (the fund's property),
    a door on the left; parts lit on their times:
      parts = dict(trust=t, trustee=t, amc=t, custodian=t, holders=t)
    trustee: a padlock on the door (vermilion hasp); amc: a register (ledger) on a desk at the right wall; custodian: a strongbox
    and a key below; holders: unit-holder tokens outside the door. (x, y) = centre of the godown; w x h its walls."""
    z = 34

    def __init__(self, x, y, w, h, t_in, parts, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.parts = x, y, w, h, dict(parts)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        if not self.sfx:
            return []
        snd = dict(trust="thud", trustee="lock", amc="paper", custodian="lock", holders="tick")
        return [(snd[k_], v, 0.3, {}) for k_, v in self.parts.items() if v is not None and v > 0.1]

    def door(self):
        return self.x - self.w / 2, self.y + self.h * 0.10

    def spots(self):
        """world points of the parts (for labels and the camera)"""
        x0, x1 = self.x - self.w / 2, self.x + self.w / 2
        return dict(trustee=(x0, self.y + self.h * 0.10), amc=(x1 - self.w * 0.16, self.y - self.h * 0.18),
                    custodian=(self.x + self.w * 0.18, self.y + self.h * 0.28), holders=(x0 - 420, self.y + self.h * 0.10),
                    trust=(self.x, self.y))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        P = self.parts
        lit = lambda key: ramp(t, P.get(key), 0.35) if P.get(key) is not None else 0.0
        x0, y0, x1, y1 = self.x - self.w / 2, self.y - self.h / 2, self.x + self.w / 2, self.y + self.h / 2
        O = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        drop(c, O, 0.55 * a, 70, 30)
        wall = 70.0
        c.drawRect(O, paint((96, 88, 80), a))                               # the walls (lime-washed brick from above)
        c.drawRect(O, paint((60, 54, 48), a, stroke=10))
        I = O.makeInset(wall, wall)
        c.drawRect(I, paint((40, 38, 36), a))                               # the floor inside
        lt = lit("trust")
        if lt > 0:
            c.drawRect(I, paint(LAMP, 0.10 * a * lt))
        # the property: sacks stacked inside (3 x 4), lit warm once "trust" is named
        for j in range(3):
            for i in range(4):
                sx = I.left() + I.width() * (0.16 + 0.19 * i)
                sy = I.top() + I.height() * (0.22 + 0.28 * j)
                draw_sack(c, sx, sy, I.width() * 0.15, I.height() * 0.22, a * (0.55 + 0.45 * lt), 1.0, (_hash(i + j * 4) - 0.5) * 10,
                          _hash(i * 2 + j), 0.0, k)
        # the door gap on the left wall, closed by a padlocked hasp (the trustee)
        dx, dy = self.door()
        c.drawRect(skia.Rect.MakeLTRB(dx - wall / 2 - 4, dy - 170, dx + wall / 2 + 4, dy + 170), paint((70, 50, 32), a))
        tl = lit("trustee")
        lk = _mix((120, 118, 112), ACC, tl)
        c.drawRoundRect(skia.Rect.MakeXYWH(dx - 70, dy - 30, 140, 120), 18, 18, paint(lk, a))
        c.drawArc(skia.Rect.MakeXYWH(dx - 48, dy - 100, 96, 120), 180, 180, False, paint(lk, a, stroke=22))
        c.drawCircle(dx, dy + 30, 16, paint((30, 20, 14), a))
        # the register on a desk by the right wall (the AMC runs the money)
        al = lit("amc")
        D = skia.Rect.MakeXYWH(x1 - wall - self.w * 0.30, self.y - self.h * 0.40, self.w * 0.24, self.h * 0.30)
        c.drawRect(D.makeOffset(16, 18), paint(SH, 0.5 * a, blur=12))
        c.drawRect(D, paint(TEAK, a))
        B = D.makeInset(D.width() * 0.12, D.height() * 0.14)
        c.drawRect(B, paint(_mix((170, 160, 140), (248, 240, 222), al), a))
        c.drawLine(B.centerX(), B.top(), B.centerX(), B.bottom(), paint((120, 100, 80), a, stroke=6))
        for q in range(5):
            yy = B.top() + B.height() * (0.18 + 0.16 * q)
            for sx_ in (B.left() + 18, B.centerX() + 18):
                c.drawLine(sx_, yy, sx_ + B.width() * 0.36, yy, paint((120, 116, 110), 0.7 * a, stroke=5))
        if al > 0:
            c.drawRect(D.makeOutset(20, 20), paint(ACC, 0.9 * a * al, stroke=12))
        # a strongbox and its key (the custodian keeps the assets safe)
        cl = lit("custodian")
        S = skia.Rect.MakeXYWH(self.x + self.w * 0.06, y1 - wall - self.h * 0.26, self.w * 0.22, self.h * 0.20)
        c.drawRect(S.makeOffset(14, 16), paint(SH, 0.5 * a, blur=12))
        c.drawRect(S, _vgrad(S.left(), S.top(), S.right(), S.bottom(), [(110, 116, 122), (60, 64, 70)], None, a))
        c.drawCircle(S.centerX(), S.centerY(), S.height() * 0.22, paint(_mix((150, 150, 150), ACC, cl), a, stroke=14))
        kx, ky = S.right() + 90, S.centerY()
        kc = _mix((170, 160, 120), ACC, cl)
        c.drawCircle(kx, ky - 40, 36, paint(kc, a, stroke=14))
        c.drawLine(kx, ky - 4, kx, ky + 120, paint(kc, a, stroke=16))
        c.drawLine(kx, ky + 90, kx + 34, ky + 90, paint(kc, a, stroke=14))
        c.drawLine(kx, ky + 116, kx + 28, ky + 116, paint(kc, a, stroke=14))
        if cl > 0:
            c.drawRect(S.makeOutset(20, 20), paint(ACC, 0.9 * a * cl, stroke=12))
        # unit holders: tokens (small sacks) waiting outside the door
        hl = lit("holders")
        if hl > 0:
            hx, hy = self.spots()["holders"]
            for j, (ox, oy) in enumerate(((-120, -200), (110, -140), (-90, 90), (130, 170), (-150, 300))):
                draw_sack(c, hx + ox, hy + oy, 150, 180, a * hl, 1.0, (_hash(j) - 0.5) * 14, _hash(j * 3), 0.0, k)


class JuteBar(Item):
    """A vertical bar of sacking (money put in) on ONE scale, rolled up from the floor at t_in (dur); lit rims it vermilion.
    JuteBar(x, base_y, w, h, t_in, dur=0.5, lit_t=None)"""
    z = 31

    def __init__(self, x, base_y, w, h, t_in, dur=0.5, lit_t=None, t_out=None, z=None, sfx=True, rgb=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.base, self.w, self.h, self.dur, self.lit_t, self.rgb = x, base_y, w, h, dur, lit_t, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.base - self.h - 200, self.x + self.w, self.base + 200)

    def top(self):
        return self.base - self.h

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        if a <= 0 or u <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        R = skia.Rect.MakeLTRB(self.x - self.w / 2, self.base - self.h * u, self.x + self.w / 2, self.base)
        drop(c, R, 0.45 * a, 30, 16)
        if k > 0.05:
            _fill_tex(c, R, jute_tex(), 120.0, a, off=(R.left(), self.base))
        else:
            c.drawRect(R, paint(self.rgb or JUTE, a))
        c.drawRect(R, _vgrad(R.left(), 0, R.right(), 0, [(0, 0, 0, 0.25), (255, 240, 210, 0.10), (0, 0, 0, 0.30)], None, a))
        c.drawLine(R.left(), R.top(), R.right(), R.top(), paint(JUTE_LT, a, stroke=6))
        if self.lit_t is not None:
            v = ramp(t, self.lit_t, 0.3)
            if v > 0:
                c.drawRect(R.makeOutset(10, 10), paint(ACC, a * v, stroke=12))


class Stencil(Item):
    """Vermilion stencil type sprayed onto the floor: a tin stencil plate (the letters cut out) slides in, the paint mists on,
    the plate lifts away leaving the letters (with the stencil's bridges). (x, y) = baseline centre.
    Stencil(text, x, y, size, t_in, rgb=ACC, font='head')"""
    z = 66

    def __init__(self, text, x, y, size, t_in, rgb=ACC, font="head", track=0.06, t_out=None, z=None, sfx=True, align="center"):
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
        # the paint (with stencil bridges: thin floor-coloured bars across the letters)
        c.saveLayerAlpha(skia.Rect.MakeXYWH(cx - w / 2 - 80, self.y - self.size * 1.2, w + 160, self.size * 1.6), int(255 * a * clamp(u * 1.5)))
        draw_text(c, res, self.text, cx, self.y, self.size, self.font, self.rgb, 1.0, self.track, "center")
        bp = paint((0, 0, 0), 1.0, stroke=self.size * 0.05); bp.setBlendMode(skia.BlendMode.kDstOut)
        yb = self.y - self.size * 0.36
        c.drawLine(cx - w / 2 - 20, yb, cx + w / 2 + 20, yb, bp)
        c.restore()
        # the mist around it, then the tin plate lifting away
        mist = 1 - ramp(t, self.t_in + 0.2, 0.8)
        if mist > 0:
            c.drawRect(skia.Rect.MakeXYWH(cx - w / 2 - 60, self.y - self.size * 1.0, w + 120, self.size * 1.25),
                       paint(self.rgb, 0.10 * mist * a, blur=self.size * 0.3))
        lift = ramp(t, self.t_in + 0.25, 0.45)
        if 0 < lift < 1:
            P = skia.Rect.MakeXYWH(cx - w / 2 - 70, self.y - self.size * 1.05, w + 140, self.size * 1.3)
            P = P.makeOffset(lift * self.size * 1.2, -lift * self.size * 0.6)
            c.drawRect(P, paint((170, 174, 178), 0.55 * (1 - lift) * a))


class PayoffSlate(Item):
    """The U board's payoff: three chalk lines written on one by one (type-on) as the chapter closes; the third in vermilion,
    underlined. (x, y) = the board's centre. PayoffSlate(x, y, t_in, kicker, line, accent)"""
    z = 60

    def __init__(self, x, y, t_in, kicker, line, accent, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.kicker, self.line, self.accent = x, y, kicker, line, accent

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - PLATE_W, self.y - PLATE_H, PLATE_W * 2, PLATE_H * 2)

    def cues(self):
        return [("chalk", self.t_in + 0.35 * i, 0.3, {}) for i in range(3)] if self.sfx else []

    def _rows(self, res):
        wmax = PLATE_W - 420
        s0 = min(130, kit.fit(res, self.kicker, wmax, "condb", 0.06))
        s1 = min(190, kit.fit(res, self.line, wmax, "head", 0.02))
        s2 = min(150, kit.fit(res, self.accent, wmax, "head", 0.02))
        y0 = self.y - 80
        return [(self.kicker, s0, "condb", FMUTE, y0 - 360), (self.line, s1, "head", FINK, y0 + 40),
                (self.accent, s2, "head", ACC, y0 + 400)]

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
    """A J slate board's numeral lights in the ACCENT (vermilion chalk) as its chapter starts (a small flash, a ring).
    (x, y) = the board's centre."""
    z = 64

    def __init__(self, x, y, t_in, numeral, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.numeral = x, y, numeral

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - PLATE_W, self.y - PLATE_H, PLATE_W * 2, PLATE_H * 2)

    def cues(self):
        return [("chalk", self.t_in, 0.45, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.15)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - PLATE_W / 2, self.y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
        draw_text(c, res, self.numeral, R.left() + 230, self.y + 300, 640, "fig", ACC, a, 0.0, "left")
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            c.drawRect(R.makeOutset(60 + 160 * (1 - fl), 60 + 160 * (1 - fl)), paint(ACC, 0.55 * fl, stroke=22))


# ====================================================================== copied from L042 (restyled for the godown)

def draw_slip(c, R, a=1.0, lit=1.0, tape=True):
    """a manila sack tag: a thin dark border, a reinforced eyelet with a twine loop at the left (rect R)"""
    drop(c, R, 0.40 * a, 26, 14)
    c.drawRect(R, paint(_mix((196, 180, 140), CARD, lit), a))
    c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 250, 230, 0.12), (60, 46, 20, 0.08)], None, a))
    c.drawRect(R.makeInset(12, 12), paint(_mix(CARD_SH, (120, 96, 50), lit), 0.7 * a, stroke=4))
    if tape:
        cy = R.centerY()
        c.drawCircle(R.left() + 34, cy, 20, paint((214, 196, 150), a))
        c.drawCircle(R.left() + 34, cy, 20, paint((150, 126, 80), 0.8 * a, stroke=4))
        c.drawCircle(R.left() + 34, cy, 9, paint(BASALT_DK, a))
        c.drawLine(R.left() + 34, cy, R.left() - 60, cy - 40, paint((196, 164, 104), 0.9 * a, stroke=6))


class Slip(Item):
    """A manila sack tag on the floor, laid out pale from t_in and lit at lit_t: a title and sub lines (subs hidden until lit
    unless subs_early). (x, y) = the tag's LEFT-CENTRE.
    Slip(x, y, w, h, t_in, lit_t, title, subs=(), size=None, sub_size=None, title_font='condb', title_rgb=INK, rot=0)"""
    z = 40

    def __init__(self, x, y, w, h, t_in, lit_t, title, subs=(), size=None, sub_size=None, title_font="condb",
                 title_rgb=INK, rot=0.0, t_out=None, z=None, sfx=True, subs_early=False, title_early=True, align="left",
                 sub_rgb=MUTE, pebble=True, title_lit=True, sub_fonts=None, sub_rgbs=None):
        super().__init__(t_in, t_out, z, sfx)
        self.title_lit = title_lit
        self.x, self.y, self.w, self.h, self.lit_t, self.title = x, y, w, h, lit_t, title
        self.subs, self.rot = list(subs), rot
        self.size = size or h * 0.30
        self.sub_size = sub_size or max(76, self.size * 0.62)
        self.title_font, self.title_rgb, self.subs_early, self.title_early = title_font, title_rgb, subs_early, title_early
        self.align, self.sub_rgb, self.pebble = align, sub_rgb, pebble
        self.sub_fonts = list(sub_fonts) if sub_fonts else ["cond"] * len(self.subs)
        self.sub_rgbs = list(sub_rgbs) if sub_rgbs else [sub_rgb] * len(self.subs)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - self.h * 2, self.w + 600, self.h * 4)

    def cues(self):
        return [("pop", self.lit_t, 0.3, {})] if (self.sfx and self.lit_t is not None and self.lit_t > 0.1) else []

    def _layout(self, res):
        pad = 74.0
        wmax = self.w - pad - 50
        s0 = min(self.size, kit.fit(res, self.title, wmax, self.title_font, 0.03)) if self.title else 0
        ss = [min(self.sub_size, kit.fit(res, s, wmax, f, 0.03)) for s, f in zip(self.subs, self.sub_fonts)]
        tot = (s0 * 0.70 if self.title else 0) + sum(s * 1.30 for s in ss) - (ss[0] * 0.60 if (ss and not self.title) else 0)
        y0 = -tot / 2 + (s0 * 0.70 if self.title else ss[0] * 0.70 if ss else 0)
        ys, yy = [y0], y0
        for k, s in enumerate(ss):
            if k == 0 and not self.title:
                ys.append(yy)
                continue
            yy += s * 1.30
            ys.append(yy)
        return pad, s0, ss, ys

    def texts_for_check(self, res, t=None):
        pad, s0, ss, ys = self._layout(res)
        out = []
        if self.title:
            w = kit.text_width(res, self.title, s0, self.title_font, 0.03)
            cx = self.x + (self.w / 2 if self.align == "center" else pad + w / 2)
            out.append((self.title, s0, self.title_font, (cx, self.y + ys[0])))
        for s, sz, yb, f in zip(self.subs, ss, ys[1:], self.sub_fonts):
            w = kit.text_width(res, s, sz, f, 0.03)
            cx = self.x + (self.w / 2 if self.align == "center" else pad + w / 2)
            out.append((s, sz, f, (cx, self.y + yb)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(0, -self.h / 2, self.w, self.h)
        draw_slip(c, R, a, 0.7 + 0.3 * v, self.pebble)
        pad, s0, ss, ys = self._layout(res)
        al = "center" if self.align == "center" else "left"
        tx = self.w / 2 if self.align == "center" else pad
        ta = a * (1.0 if self.title_early else v)
        if self.title:
            vt = 1.0 if self.title_lit else v
            draw_text(c, res, self.title, tx, ys[0], s0, self.title_font, _mix((160, 150, 132), self.title_rgb, vt), ta, 0.03, al)
        for s, sz, yb, f, rgb in zip(self.subs, ss, ys[1:], self.sub_fonts, self.sub_rgbs):
            sv = 1.0 if self.subs_early else v
            if sv > 0:
                draw_text(c, res, s, tx, yb, sz, f, rgb, a * sv, 0.03, al)
        c.restore()


class Inlay(kit.Txt):
    """Chalk type on the floor (a faint dust halo). Before lit_t it shows as a faint ghost (laid out, not readable) when
    ghost=True, else hidden. Inlay(text, x, y, size, t_in, lit_t=None, rgb=FINK, font='head', ghost=False, **Txt_kwargs).
    y is the baseline. Use ghost=True only for labels WITHOUT figures."""

    def __init__(self, text, x, y, size, t_in, lit_t=None, rgb=FINK, font="head", ghost=False, worn=True, **k):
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
                self._draw_worn(c, res, t)
                self.alpha = a0
                return
        self._draw_worn(c, res, t)

    def _draw_worn(self, c, res, t):
        if not self.worn or self.size < 90:
            return super().draw(c, res, t)
        rgb0, a0 = self.rgb, self.alpha
        self.rgb, self.alpha = (230, 226, 214), a0 * 0.10                 # a chalk-dust halo
        x0 = self.x
        for dx in (-self.size * 0.02, self.size * 0.02):
            self.x = x0 + dx
            super().draw(c, res, t)
        self.x, self.rgb, self.alpha = x0, rgb0, a0
        super().draw(c, res, t)


class LitTxt(kit.Txt):
    """kit Txt drawn in dim_rgb from t_in until lit_t, then lit to rgb over 0.3 s."""

    def __init__(self, text, x, y, size, t_in, lit_t, rgb=FINK, dim_rgb=GHOST, **k):
        super().__init__(text, x, y, size, t_in, rgb=rgb, **k)
        self.lit_t, self.lit_rgb, self.dim_rgb = lit_t, rgb, dim_rgb

    def draw(self, c, res, t):
        v = ramp(t, self.lit_t, 0.3)
        self.rgb = _mix(self.dim_rgb, self.lit_rgb, v)
        super().draw(c, res, t)


class RecCard(Item):
    """A typed RECREATION card (Vesper Libre) quoting only real words: a header, the lines, a footer; hi = [(line index, t)]
    lays a pale vermilion marker band under a line at t. (x, y) = centre. RecCard(x, y, w, h, t_in, lines, header='',
    footer=RECREATION, size=72, hi=())"""
    z = 39

    def __init__(self, x, y, w, h, t_in, lines, header="", footer="RECREATION", size=72, hi=(), rot=0.0, t_out=None, z=None,
                 sfx=True, align="center", header_size=72):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.header, self.footer = x, y, w, h, list(lines), header, footer
        self.size, self.hi, self.rot, self.align, self.hs = size, list(hi), rot, align, header_size
        self.quote = True                                             # rule 5: a recreation's real words are the exception

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pencil", t, 0.3, {}) for (_i, t) in self.hi if self.sfx and t > 0.1]

    @staticmethod
    def need_h(n, size=66, header=True, hs=66, footer=True):
        """the card height that holds n lines (header and footer included)"""
        return 70 + (hs * 1.30 if header else 0) + size * 1.0 + (n - 1) * size * 1.36 + size * 0.40 + (66 + 95 if footer else 40)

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
            out.append((self.footer, 72, "condb", (self.x, self.y + self.h / 2 - 50)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.34 * a, 40, 22)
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
            draw_text(c, res, self.footer, self.x, R.bottom() - 50, 72, "condb", ACC_DK, a, 0.08, "center")
        c.restore()


class Rule(Item):
    """A straight line that draws on from a to b. Rule((x0, y0), (x1, y1), t_in, dur=0.5, width=12, rgb=FINK, dash=None)"""
    z = 60

    def __init__(self, a, b, t_in, dur=0.5, width=12, rgb=None, dash=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.dur, self.wd, self.dash = a, b, dur, width, dash
        self.rgb = rgb if rgb is not None else FINK

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.a, self.b
        return skia.Rect.MakeLTRB(min(x0, x1) - 200, min(y0, y1) - 200, max(x0, x1) + 200, max(y0, y1) + 200)

    def cues(self):
        return [("chalk", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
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
        return [("chalk", self.t_in, 0.35, {})] if self.sfx else []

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
    """A chalk ring (stroke) drawn on clockwise from 12 o'clock. Ring(x, y, r, t_in, width=12, rgb=ACC)"""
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
    """Lets an old station sink back into the floor: the plain board drawn over a world rect at `strength`."""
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
    """A board is struck: a soft flash over it, a vermilion frame that grows and fades, a small shake (sound "stamp")."""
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
        p = paint((255, 246, 230), self.flash * fl); p.setBlendMode(skia.BlendMode.kScreen)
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
    """The honesty line fixed in the FRAME (not the world): one line at the top right, 23 px caps at 1080p, chalk type on a
    soft dark strip (inside the top 5 %, where no station content sits). Shown from L(6) to the finale's start (ctx.t_final);
    stage 4 decides on the finale."""
    z = 97

    def __init__(self, text, t_in, t_out=None, size_frac=0.0340, base_frac=0.050, right_frac=0.968):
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
        c.drawRRect(skia.RRect.MakeRectXY(R, fs * 0.3, fs * 0.3), paint((8, 8, 8), 0.45 * a, blur=fs * 0.15))
        draw_text(c, res, self.text, W * self.rf, y, fs, "condb", FMUTE, 0.92 * a, 0.05, "right")
        c.restore()


# ====================================================================== stage 2 (chapters II-III, 1 Jan 2027 UTC)

class Turned(Item):
    """(stage 2) Draws another item rotated by deg around (px, py): 3C's bins lie along the aisle (deg=90: a GrainBin's 'up'
    points right). The child keeps its own timing; add the Turned, not the child."""

    def __init__(self, child, px, py, deg):
        super().__init__(child.t_in, child.t_out, child.z, child.sfx)
        self.child, self.px, self.py, self.deg = child, px, py, deg

    def visible(self, t):
        return self.child.visible(t)

    def cues(self):
        return self.child.cues()

    def bounds(self, res):
        b = self.child.bounds(res)
        if b is None:
            return None
        return skia.Matrix.RotateDeg(self.deg, skia.Point(self.px, self.py)).mapRect(b)

    def draw(self, c, res, t):
        c.save(); c.rotate(self.deg, self.px, self.py)
        self.child.draw(c, res, t)
        c.restore()


class PriceColumn(Item):
    """(stage 2) One month of II's averaging ILLUSTRATION, a column on the floor: a small price slate (the made-up NAV in hand
    chalk, '₹?' until lit_t), a SAME ₹10,000 sack that drops in at drop_t and pours at pour_t (a falling grain stream) into a
    heap whose AREA is true to the units it buys (radius r), and the unit count under the heap (lands at count_t; '?' digits
    from q_from). xs=[(t, x)] moves the whole column (eased), lifted along an arc of `arc` px (2B's prices run backwards).
    (x, y) = the heap's centre. heap_full=True: the heap is there from t_in (no sack)."""
    z = 36

    def __init__(self, x, y, t_in, price, r, count, lit_t=None, drop_t=None, pour_t=None, pour_dur=0.6, count_t=None,
                 q_from=None, slate_dy=-560.0, sack_dy=-290.0, count_dy=300.0, xs=None, arc=0.0, sack=True, heap_full=False,
                 slate_w=330.0, slate_h=230.0, price_size=130.0, count_size=96.0, unit_word="UNITS", t_out=None, z=None,
                 sfx=True, sack_w=170.0, sack_h=200.0, seed=0.0, spot=None, reform=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.price, self.r, self.count = x, y, price, r, count
        self.lit_t, self.drop_t, self.pour_t, self.pour_dur = lit_t, drop_t, pour_t, pour_dur
        self.count_t, self.q_from = count_t, q_from
        self.sdy, self.kdy, self.cdy = slate_dy, sack_dy, count_dy
        self.xs, self.arc, self.sack, self.heap_full = list(xs) if xs else None, arc, sack, heap_full
        self.sw, self.sh, self.ps, self.cs, self.unit_word = slate_w, slate_h, price_size, count_size, unit_word
        self.kw, self.kh, self.seed = sack_w, sack_h, seed
        self.spot = spot                   # a chalked pour spot of this radius (the same for every column) until the heap grows
        self.reform = reform               # with xs: the heap drains, the slate glides along an arc (arc px DOWN), the heap
                                           # re-forms at the new place (2B: the same heaps re-forming in reverse)

    def _moving(self, t):
        """0 at rest, up to 1 mid-move (the column's type dims while it crosses the others)"""
        if not self.xs:
            return 0.0
        for (t0, x0_), (t1, x1_) in zip(self.xs, self.xs[1:]):
            if t0 <= t < t1 and abs(x1_ - x0_) > 1:
                return math.sin(math.pi * clamp((t - t0) / max(1e-6, t1 - t0)))
        return 0.0

    def _move_u(self, t):
        """(u, x0, x1) of the move under way at t, else None"""
        if not self.xs:
            return None
        for (t0, x0_), (t1, x1_) in zip(self.xs, self.xs[1:]):
            if t0 <= t < t1 and abs(x1_ - x0_) > 1:
                return clamp((t - t0) / max(1e-6, t1 - t0)), x0_, x1_
        return None

    def _slate_xy(self, t):
        if not self.reform:
            return self._xy(t)
        m = self._move_u(t)
        if m is None:
            return self._xy(t)
        u, x0_, x1_ = m
        e = ease_in_out(u)
        return x0_ + (x1_ - x0_) * e, self.y + self.arc * math.sin(math.pi * u)

    def _heap_xy_k(self, t):
        """the heap's centre and size factor (reform: it drains at the old place and re-forms at the new one)"""
        if not self.reform or not self.xs:
            x, y = self._xy(t)
            return x, y, 1.0
        m = self._move_u(t)
        if m is None:
            return _keyed(self.xs, t), self.y, 1.0
        u, x0_, x1_ = m
        if u < 0.5:
            return x0_, self.y, 1.0 - ease_in_out(clamp(u / 0.38))
        return x1_, self.y, ease_out_cubic(clamp((u - 0.62) / 0.38))

    def _xy(self, t):
        if not self.xs:
            return self.x, self.y
        x = _keyed(self.xs, t)
        lift = 0.0
        for (t0, x0_), (t1, x1_) in zip(self.xs, self.xs[1:]):
            if t0 <= t < t1 and abs(x1_ - x0_) > 1:
                lift = -self.arc * math.sin(math.pi * clamp((t - t0) / max(1e-6, t1 - t0)))
        return x, self.y + lift

    def bounds(self, res):
        xs = [self.x] + ([x_ for _t, x_ in self.xs] if self.xs else [])
        return skia.Rect.MakeLTRB(min(xs) - 420, self.y + self.sdy - self.sh - abs(self.arc) - 200, max(xs) + 420,
                                  self.y + self.cdy + 260 + abs(self.arc))

    def cues(self):
        out = []
        if self.sfx:
            if self.drop_t is not None and self.drop_t > 0.1:
                out.append(("thud", self.drop_t, 0.2, {}))
            if self.pour_t is not None and self.pour_t > 0.1:
                out.append(("pour", self.pour_t, 0.3, {"dur": self.pour_dur}))
            if self.lit_t is not None and self.lit_t > 0.1:
                out.append(("chalk", self.lit_t, 0.2, {}))
        return out

    def _count_txt(self, t):
        if self.count_t is None or t >= self.count_t:
            return self.count, FINK
        if self.q_from is not None and t >= self.q_from:
            return "".join("?" if ch.isdigit() else ch for ch in self.count), (150, 150, 146)
        return None, None

    def texts_for_check(self, res, t=None):
        tt = t if t is not None else 1e9
        x, y = self._xy(tt)
        out = []
        if self._moving(tt) > 0.3 or (self.reform and self._move_u(tt) is not None):   # type dims / hides while moving
            return out
        if self.reform and self.xs:
            x, y = _keyed(self.xs, tt), self.y
        if self.price:
            lit = self.lit_t is None or tt >= self.lit_t
            out.append((self.price if lit else "₹?", self.ps, "hand", (x, y + self.sdy + self.ps * 0.28)))
        s, _rgb = self._count_txt(tt)
        if s:
            out.append((s, self.cs, "fig", (x, y + self.cdy)))
            if self.unit_word:
                out.append((self.unit_word, 72, "condb", (x, y + self.cdy + 80)))
        return out

    def heap_r(self, t):
        if self.heap_full or self.pour_t is None:
            return self.r
        return self.r * math.sqrt(ease_out_cubic(ramp(t, self.pour_t + 0.08, self.pour_dur)))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        x, y = self._xy(t)
        ta = a * (1.0 - 0.85 * self._moving(t))            # the type dims while the column moves
        if self.reform:
            mv = self._move_u(t)
            ta = a if mv is None else a * (1.0 - clamp(min(mv[0], 1.0 - mv[0]) / 0.12))
            x, y = self._slate_xy(t)
        # the price slate
        R = skia.Rect.MakeXYWH(x - self.sw / 2, y + self.sdy - self.sh / 2, self.sw, self.sh)
        drop(c, R.makeOutset(20, 20), 0.5 * a, 34, 16)
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(24, 24), 14, 14), paint(TEAK, a))
        if k > 0.05:
            _fill_tex(c, R, slate_tex(), 1024.0, a, off=(R.left() + 57 + self.seed * 91, R.top()))
        else:
            c.drawRect(R, paint(SLATE, a))
        if self.price:
            lit = self.lit_t is None or t >= self.lit_t
            if lit:
                v = 1.0 if self.lit_t is None else ramp(t, self.lit_t, 0.2)
                pa = a if self.reform else ta              # (reform: the price rides on its slate)
                draw_text(c, res, self.price, x, y + self.sdy + self.ps * 0.28, self.ps, "hand", FINK, pa * max(0.35, v), 0.02,
                          "center")
            else:
                draw_text(c, res, "₹?", x, y + self.sdy + self.ps * 0.28, self.ps, "hand", (120, 124, 124), a * 0.8, 0.02, "center")
        # the heap (area true to the units); before it, a chalked pour spot (the same size for every column: no figure)
        rr = self.heap_r(t)
        if self.reform:
            x, y, kf = self._heap_xy_k(t)
            rr *= kf
        if self.spot and rr < self.spot * 0.9:
            sp_ = paint(FINK, 0.30 * a * (1 - clamp(rr / max(1.0, self.spot))), stroke=8)
            sp_.setPathEffect(skia.DashPathEffect.Make([34.0, 24.0], 0))
            c.drawCircle(x, y, self.spot, sp_)
        if rr > 2:
            c.drawOval(skia.Rect.MakeXYWH(x - rr * 1.08 + rr * 0.12, y - rr * 0.98 + rr * 0.14, rr * 2.16, rr * 1.96),
                       paint(SH, 0.45 * a, blur=rr * 0.12))
            path = skia.Path.Circle(x, y, rr)
            c.drawPath(path, paint(GRAIN, a))
            if k > 0.05:
                c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
                _fill_tex(c, skia.Rect.MakeXYWH(x - rr, y - rr, 2 * rr, 2 * rr), grain_tex(), 360.0, a, off=(x, y))
                c.restore()
            c.drawPath(path, _rgrad(x - rr * 0.35, y - rr * 0.35, rr * 1.3, [(255, 246, 214, 0.34 * a), (255, 240, 200, 0.0),
                                                                              (60, 30, 0, 0.42 * a)], [0.0, 0.45, 1.0]))
            c.drawCircle(x, y, rr * 0.08, paint(GRAIN_LT, 0.8 * a))
        # the sack: drops in, pours (tilts, a grain stream), then lies empty and flat
        if self.sack and not self.heap_full and self.drop_t is not None and t >= self.drop_t:
            u = ramp(t, self.drop_t, 0.30)
            sy = y + self.kdy + (1 - ease_out_back(u)) * -self.kh * 0.35
            if self.pour_t is None or t < self.pour_t:
                draw_sack(c, x, sy, self.kw, self.kh, a * clamp(u * 2), 1.0, (self.seed - 0.5) * 8, self.seed, 0.0, k)
            else:
                p = ramp(t, self.pour_t, self.pour_dur)
                tilt = 24.0 * math.sin(math.pi * min(1.0, p * 1.2)) * (1 if self.seed < 0.5 else -1)
                fill = 1.0 - 0.8 * ease_out_cubic(p)
                hh = self.kh * (1.0 - 0.38 * ease_out_cubic(p))
                draw_sack(c, x, sy - (self.kh - hh) * 0.5, self.kw, hh, a, fill, (self.seed - 0.5) * 8 + tilt, self.seed, 0.0, k)
                if p < 1.0:
                    y0s, y1s = sy + hh * 0.35, y - rr
                    if y1s > y0s:
                        gp = paint(GRAIN_LT, 0.9 * a, stroke=self.kw * 0.16)
                        gp.setPathEffect(skia.DashPathEffect.Make([22.0, 26.0], -(t * 1400.0) % 48.0))
                        c.drawLine(x, y0s, x, y1s, gp)
        # the unit count
        s, rgb = self._count_txt(t)
        if s:
            va = 1.0 if (self.count_t is None or t < self.count_t) else ramp(t, self.count_t, 0.15)
            draw_text(c, res, s, x, y + self.cdy, self.cs, "fig", rgb, ta * max(0.4, va), 0.02, "center")
            if self.unit_word:
                draw_text(c, res, self.unit_word, x, y + self.cdy + 80, 72, "condb", FMUTE, ta, 0.04, "center")


class TallyGrid(Item):
    """(stage 2) 2E's windows as chalk tally marks in a calendar: a row per start year, a column per start month. Every mark is
    laid out pale from t_in; as a sweep passes (in date order, sweep=(t0, t1)) the marks flagged True turn vermilion and the
    others turn chalk white. cells = [((row, col), flag)] in date order; (x0, y0) = the centre of cell (0, 0)."""
    z = 34

    def __init__(self, x0, y0, px, py, cells, t_in, sweep, mark=(20.0, 15.0), width=9.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.px, self.py, self.cells, self.sweep = x0, y0, px, py, list(cells), sweep
        self.mw, self.mh, self.wd = mark[0], mark[1], width
        self.nrow = max(r for (r, _c), _f in self.cells) + 1

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.px, self.y0 - self.py, self.x0 + 12 * self.px, self.y0 + (self.nrow + 1) * self.py)

    def cues(self):
        return [("tick", self.sweep[0] + (self.sweep[1] - self.sweep[0]) * k / 6, 0.12, {}) for k in range(7)] if self.sfx else []

    def lit_at(self, i):
        n = len(self.cells)
        return self.sweep[0] + (self.sweep[1] - self.sweep[0]) * i / max(1, n - 1)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        pale = paint((128, 128, 124), 0.85 * a, stroke=self.wd); pale.setStrokeCap(skia.Paint.kRound_Cap)
        chalk = paint(FINK, 0.92 * a, stroke=self.wd); chalk.setStrokeCap(skia.Paint.kRound_Cap)
        red = paint(ACC, a, stroke=self.wd * 1.25); red.setStrokeCap(skia.Paint.kRound_Cap)
        for i, ((r, col), flag) in enumerate(self.cells):
            cx, cy = self.x0 + col * self.px, self.y0 + r * self.py
            tl = self.lit_at(i)
            p_ = pale if t < tl else (red if flag else chalk)
            c.drawLine(cx - self.mw * 0.45, cy + self.mh, cx + self.mw * 0.45, cy - self.mh, p_)


class TickMark(Item):
    """(stage 2) a vermilion chalk tick drawn on at t_in (two strokes); (x, y) = its lowest point, s = its height"""
    z = 62

    def __init__(self, x, y, s, t_in, width=16.0, rgb=ACC, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.wd, self.rgb = x, y, s, width, rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s, self.y - self.s * 1.5, self.s * 2.5, self.s * 2)

    def cues(self):
        return [("chalk", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, 0.35)
        if a <= 0 or u <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
        ax, ay = self.x - self.s * 0.42, self.y - self.s * 0.45
        bx, by = self.x + self.s * 0.75, self.y - self.s * 1.15
        u1, u2 = clamp(u / 0.35), clamp((u - 0.35) / 0.65)
        path = skia.Path(); path.moveTo(ax, ay)
        path.lineTo(ax + (self.x - ax) * u1, ay + (self.y - ay) * u1)
        if u2 > 0:
            path.lineTo(self.x + (bx - self.x) * u2, self.y + (by - self.y) * u2)
        c.drawPath(path, p)


class SizedSacks(Item):
    """(stage 2) sacks of different sizes that drop in one by one: sacks = [(x, y, w, h, t)] (3D: one sack a year, its AREA true
    to that year's monthly sum); lit = (t, indices) rims those sacks vermilion from t."""
    z = 31

    def __init__(self, sacks, t_in, lit=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.sacks, self.lit = list(sacks), lit

    def bounds(self, res):
        xs = [s[0] for s in self.sacks]; ys = [s[1] for s in self.sacks]
        return skia.Rect.MakeLTRB(min(xs) - 400, min(ys) - 400, max(xs) + 400, max(ys) + 400)

    def cues(self):
        if not self.sfx:
            return []
        ts = sorted(set(round(s[4], 2) for s in self.sacks if s[4] > 0.1))
        return [("thud", t, 0.2, {}) for t in ts[:1]] + [("tick", t, 0.12, {}) for t in ts[1:]]

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        for i, (x, y, w, h, ts) in enumerate(self.sacks):
            u = ramp(t, ts, 0.30)
            if u <= 0:
                sp_ = paint(FINK, 0.30 * a0 * ramp(t, self.t_in, 0.3), stroke=7)
                sp_.setPathEffect(skia.DashPathEffect.Make([30.0, 22.0], 0))
                c.drawRoundRect(skia.Rect.MakeXYWH(x - w * 0.45, y - h * 0.45, w * 0.9, h * 0.9), 30, 30, sp_)
                continue
            lit = ramp(t, self.lit[0], 0.3) if (self.lit and t >= self.lit[0] and i in self.lit[1]) else 0.0
            dy = (1 - ease_out_back(u)) * -h * 0.35
            sc = 1.0 + 0.10 * (1 - u)
            draw_sack(c, x, y + dy, w * sc, h * sc, a0 * clamp(u * 2), 1.0, (_hash(i * 3.1) - 0.5) * 8, _hash(i * 1.7), lit, k)


class Plate(Item):
    """(stage 2) a scrap of dark slate under a note that lies on a busy surface (the sacks of a stack bay): a soft-edged dark
    rounded rect. (x, y) = centre."""
    z = 50

    def __init__(self, x, y, w, h, t_in, alpha=0.62, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h, self.alpha = x, y, w, h, alpha

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRRect(skia.RRect.MakeRectXY(R, 24, 24), paint((20, 22, 24), self.alpha * a, blur=14))


# ====================================================================== stage 3 (chapters IV-V, 1 Jan 2027 UTC)

def _grain(c, x, y, d, a, rot, lit=0.0):
    """one wheat grain from above (a kernel: an oval with a crease); lit (0..1) turns it vermilion"""
    if a <= 0:
        return
    w, h = d * 0.74, d
    c.save(); c.translate(x, y); c.rotate(rot)
    R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
    c.drawOval(R.makeOffset(d * 0.08, d * 0.10), paint(SH, 0.40 * a, blur=max(2.0, d * 0.08)))
    col = _mix(GRAIN, ACC, lit)
    lt = _mix(GRAIN_LT, ACC_LT, lit)
    dk = _mix(GRAIN_DK, ACC_DK, lit)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(-w * 0.18, -h * 0.22), max(1.0, h * 0.75),
                                               [color(lt, a), color(col, a), color(dk, a)], [0.0, 0.55, 1.0]))
    c.drawOval(R, p)
    c.drawLine(0, -h * 0.34, 0, h * 0.34, paint(dk, 0.75 * a, stroke=max(1.5, d * 0.07)))
    c.restore()


class GrainTokens(Item):
    """(stage 3) a unit histogram of grains: one grain per window, dropped into its bin in the order given (IV's 211 ten-year
    windows). tokens = [(bin, t_drop, lit)]: bin b's column is centred at x0 + (b + 0.5) * pitch; per_row grains side by side,
    rows stack up from base_y; lit grains turn vermilion at lit_t; ring = (index, t) rings that grain in chalk."""
    z = 33

    def __init__(self, x0, base_y, pitch, per_row, d, tokens, t_in, lit_t=None, ring=None, drop=320.0, t_out=None, z=None,
                 sfx=True, ring_rgb=FINK):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.base, self.pitch, self.per_row, self.d = x0, base_y, pitch, per_row, d
        self.tokens, self.lit_t, self.ring, self.dropd, self.ring_rgb = list(tokens), lit_t, ring, drop, ring_rgb
        self.slots = []
        filled = {}
        for (b, _t, _l) in self.tokens:
            k = filled.get(b, 0); filled[b] = k + 1
            row, col = divmod(k, per_row)
            self.slots.append((x0 + (b + 0.5) * pitch + (col - (per_row - 1) / 2) * d * 1.02, base_y - d * 0.56 - row * d * 1.0))
        self.heights = filled

    def xy(self, i):
        return self.slots[i]

    def col_top(self, b):
        n = self.heights.get(b, 0)
        return self.base - d_rows(n, self.per_row) * self.d

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.base - 40 * self.d, self.x0 + 30 * self.pitch, self.base + 200)

    def cues(self):
        if not self.sfx:
            return []
        ts = sorted(t for (_b, t, _l) in self.tokens if t > 0.1)
        return [("pour", ts[0], 0.3, {"dur": ts[-1] - ts[0]})] if ts else []

    def draw(self, c, res, t):
        a0 = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a0 <= 0:
            return
        lv = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 0.0
        for i, ((b, td, lit), (x, y)) in enumerate(zip(self.tokens, self.slots)):
            u = ramp(t, td, 0.26)
            if u <= 0:
                continue
            fall = (1 - u) ** 2 * self.dropd
            _grain(c, x, y - fall, self.d, a0 * clamp(u * 3), (_hash(i * 2.3) - 0.5) * 50, lv if lit else 0.0)
        if self.ring and t >= self.ring[1]:
            x, y = self.slots[self.ring[0]]
            uu = ease_out_cubic(ramp(t, self.ring[1], 0.35))
            path = skia.Path(); path.addArc(skia.Rect.MakeXYWH(x - self.d, y - self.d, 2 * self.d, 2 * self.d), -90, 359.9 * uu)
            c.drawPath(path, paint(self.ring_rgb, a0, stroke=9))


def d_rows(n, per_row):
    return int(math.ceil(n / per_row))


class ChalkPath(Item):
    """(stage 3) a chart line chalked point by point: pts = [(x, y)] in date order, every one a research value (a dot marks
    each point as the chalk reaches it). The first `pre` points (and the segment into the next) are drawn pale from t_in;
    the rest draw on between draw = (t0, t1). band = (x0, x1, t) lays a faint lit band behind the drawn part (the window)."""
    z = 44

    def __init__(self, pts, t_in, draw, pre=0, width=10.0, rgb=FINK, pale=(128, 128, 124), dot=6.0, band=None, t_out=None,
                 z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.drw, self.pre, self.wd, self.rgb, self.pale, self.dot, self.band = list(pts), draw, pre, width, rgb, pale, dot, band

    def bounds(self, res):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 200, min(ys) - 200, max(xs) + 200, max(ys) + 200)

    def cues(self):
        return [("chalk", self.drw[0], 0.35, {})] if self.sfx else []

    def tip(self, t):
        """the index of the last point reached at t (pre - 1 before the draw starts)"""
        n = len(self.pts) - self.pre
        u = clamp((t - self.drw[0]) / max(1e-6, self.drw[1] - self.drw[0]))
        return self.pre - 1 + u * n

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        if self.band and t >= self.band[2]:
            ub = ramp(t, self.band[2], 0.4)
            ys = [p[1] for p in self.pts]
            c.drawRect(skia.Rect.MakeLTRB(self.band[0], min(ys) - 60, self.band[1], max(ys) + 40),
                       paint((255, 236, 200), 0.07 * a * ub))
        pp = paint(self.pale, 0.85 * a, stroke=self.wd * 0.8); pp.setStrokeCap(skia.Paint.kRound_Cap)
        pp.setStrokeJoin(skia.Paint.kRound_Join)
        if self.pre > 0:
            path = skia.Path(); path.moveTo(*self.pts[0])
            for p in self.pts[1:self.pre + 1]:
                path.lineTo(*p)
            c.drawPath(path, pp)
            for p in self.pts[:self.pre]:
                c.drawCircle(p[0], p[1], self.dot * 0.8, paint(self.pale, 0.85 * a))
        f = self.tip(t)
        if f < self.pre:
            return
        k = int(math.floor(f))
        lp = paint(self.rgb, a, stroke=self.wd); lp.setStrokeCap(skia.Paint.kRound_Cap); lp.setStrokeJoin(skia.Paint.kRound_Join)
        path = skia.Path(); path.moveTo(*self.pts[self.pre])
        for p in self.pts[self.pre + 1:k + 1]:
            path.lineTo(*p)
        if k + 1 < len(self.pts):
            (x0, y0), (x1, y1) = self.pts[k], self.pts[k + 1]
            r = f - k
            path.lineTo(x0 + (x1 - x0) * r, y0 + (y1 - y0) * r)
        c.drawPath(path, lp)
        if self.dot:
            dp = paint(self.rgb, a)
            for p in self.pts[self.pre:k + 1]:
                c.drawCircle(p[0], p[1], self.dot, dp)


class MonthBins(Item):
    """(stage 3) a row of narrow wooden bins, one per month-end (IV's 2008 ride): jute = money put in, a hatched empty band =
    the part of it the value has lost, wheat = the value above it. bins = [(put, value, t_fill)] (₹); bin i is centred at
    x0 + i * pitch; each fills from empty at t_fill (0.35 s) and its trough grows with the fill (an empty trough on the floor
    before). All on ONE linear ₹ scale from ₹0 (ppv world px per ₹1)."""
    z = 30

    def __init__(self, x0, base_y, pitch, w, ppv, top, bins, t_in, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.base, self.pitch, self.w, self.ppv, self.top, self.bins = x0, base_y, pitch, w, ppv, top, list(bins)

    def xc(self, i):
        return self.x0 + i * self.pitch

    def top_y(self, v):
        return self.base - v * self.ppv

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.pitch, self.top_y(self.top) - 100, self.xc(len(self.bins)) + self.pitch, self.base + 100)

    def cues(self):
        if not self.sfx:
            return []
        ts = sorted(b[2] for b in self.bins if b[2] > 0.1)
        return [("pour", t, 0.2, {"dur": 0.3}) for t in ts[::3]]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        for i, (put, val, tf) in enumerate(self.bins):
            x = self.xc(i)
            x0, x1 = x - self.w / 2, x + self.w / 2
            u = ease_out_cubic(ramp(t, tf, 0.35))
            ytop = min(self.base - 36, self.top_y(max(put, val) * u) - 22)     # the trough grows with its fill
            O = skia.Rect.MakeLTRB(x0 - 12, ytop - 12, x1 + 12, self.base + 12)
            drop(c, O, 0.4 * a, 26, 14)
            c.drawRect(O, paint(WOOD_DK, a))
            c.drawRect(skia.Rect.MakeLTRB(x0, ytop, x1, self.base), paint((22, 20, 18), a))
            if u > 0:
                p_, v_ = put * u, val * u
                jt = min(p_, v_)
                yj = self.top_y(jt)
                J = skia.Rect.MakeLTRB(x0 + 4, yj, x1 - 4, self.base - 4)
                if k > 0.05:
                    _fill_tex(c, J, jute_tex(), 120.0, a, off=(x0, self.base))
                else:
                    c.drawRect(J, paint(JUTE, a))
                c.drawLine(x0 + 4, yj, x1 - 4, yj, paint(JUTE_LT, 0.9 * a, stroke=4))
                if v_ < p_ - 1e-6:
                    Lr = skia.Rect.MakeLTRB(x0 + 4, self.top_y(p_), x1 - 4, yj)
                    c.drawRect(Lr, paint((30, 27, 24), 0.9 * a))
                    c.save(); c.clipRect(Lr, skia.ClipOp.kIntersect, True)
                    hp = paint(JUTE_DK, 0.8 * a, stroke=5)
                    xx = x0 - Lr.height()
                    while xx < x1:
                        c.drawLine(xx, Lr.bottom(), xx + Lr.height(), Lr.top(), hp)
                        xx += 26.0
                    c.restore()
                    op = paint(JUTE_LT, 0.9 * a, stroke=4); op.setPathEffect(skia.DashPathEffect.Make([16.0, 12.0], 0))
                    c.drawRect(Lr.makeInset(2, 2), op)
                elif v_ > p_ + 1e-6:
                    G = skia.Rect.MakeLTRB(x0 + 4, self.top_y(v_), x1 - 4, self.top_y(p_))
                    if k > 0.05:
                        _fill_tex(c, G, grain_tex(), 260.0, a, off=(x0, 0.0))
                    else:
                        c.drawRect(G, paint(GRAIN, a))
                    c.drawRect(skia.Rect.MakeLTRB(x0 + 4, G.top() - 8, x1 - 4, G.top() + 8), paint(GRAIN_LT, 0.9 * a))
            c.drawRect(O, paint((150, 116, 76), 0.55 * a, stroke=5))


class StripBars(Item):
    """(stage 3) one thin bar per window in date order from a zero line (IV's 271 five-year windows): values are fractions
    (XIRR), ppv world px per 1.0; positive bars wheat gold, up; negative ones down. They roll up in a sweep left to right
    (sweep = (t0, t1)); lit = (index, t) turns one bar vermilion."""
    z = 32

    def __init__(self, x0, zero_y, pitch, w, ppv, values, t_in, sweep, lit=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.zero, self.pitch, self.w, self.ppv, self.values, self.sweep, self.lit = x0, zero_y, pitch, w, ppv, list(values), sweep, lit

    def xc(self, i):
        return self.x0 + i * self.pitch

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.zero - max(self.values) * self.ppv - 100, self.xc(len(self.values)) + 100,
                                  self.zero - min(self.values) * self.ppv + 100)

    def cues(self):
        return [("tick", self.sweep[0] + (self.sweep[1] - self.sweep[0]) * k / 5, 0.1, {}) for k in range(6)] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        n = len(self.values)
        gp = paint(GRAIN, 0.92 * a)
        for i, v in enumerate(self.values):
            ts = self.sweep[0] + (self.sweep[1] - self.sweep[0]) * i / max(1, n - 1)
            u = ease_out_cubic(ramp(t, ts, 0.25))
            if u <= 0:
                continue
            lit = self.lit is not None and i == self.lit[0] and t >= self.lit[1]
            x = self.xc(i)
            y1 = self.zero - v * self.ppv * u
            R = skia.Rect.MakeLTRB(x - self.w / 2, min(self.zero, y1), x + self.w / 2, max(self.zero, y1))
            c.drawRect(R, paint(ACC, a) if lit else gp)


class CapSteps(Item):
    """(stage 3) V's staircase of cost caps: steps = [(x0, x1, new, old, t_build)] on ONE linear % scale from 0 (ppv world px
    per 1%): each step a timber block rising to the NEW cap at t_build; the OLD cap a dashed chalk outline from t_in (laid
    out, no figure). plus_t: small vermilion '+' marks on every block's top (costs that come ON TOP: not a quantity)."""
    z = 31

    def __init__(self, base_y, ppv, steps, t_in, plus_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.base, self.ppv, self.steps, self.plus_t = base_y, ppv, list(steps), plus_t

    def top_y(self, v):
        return self.base - v * self.ppv

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.steps[0][0] - 200, self.top_y(3.0), self.steps[-1][1] + 200, self.base + 200)

    def cues(self):
        if not self.sfx:
            return []
        ts = sorted(set(round(s[4], 2) for s in self.steps if s[4] > 0.1))
        return [("thud", ts[0], 0.25, {})] + [("tick", t, 0.15, {}) for t in ts[1:]] if ts else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        for (x0, x1, new, old, tb) in self.steps:
            ins = min(16.0, (x1 - x0) * 0.08)
            op = paint((150, 150, 146), 0.9 * a, stroke=7); op.setPathEffect(skia.DashPathEffect.Make([22.0, 16.0], 0))
            yo = self.top_y(old)
            path = skia.Path(); path.moveTo(x0 + 6, self.base); path.lineTo(x0 + 6, yo); path.lineTo(x1 - 6, yo); path.lineTo(x1 - 6, self.base)
            c.drawPath(path, op)
            u = ease_out_cubic(ramp(t, tb, 0.35))
            if u <= 0:
                continue
            yn = self.top_y(new * u)
            B = skia.Rect.MakeLTRB(x0 + ins, yn, x1 - ins, self.base)
            drop(c, B, 0.45 * a, 30, 16)
            if k > 0.05:
                p_ = skia.Paint(AntiAlias=True); p_.setAlphaf(a)
                _tile(c, wood_tex(), B, 420.0, p_, off=(x0, self.base))
            else:
                c.drawRect(B, paint(WOOD, a))
            c.drawRect(B, _vgrad(B.left(), 0, B.right(), 0, [(255, 230, 190, 0.16), (0, 0, 0, 0.0), (0, 0, 0, 0.30)], None, a))
            c.drawLine(B.left(), yn, B.right(), yn, paint(FINK, a, stroke=8))
            if self.plus_t is not None and t >= self.plus_t:
                v = ramp(t, self.plus_t, 0.3)
                cx, cy, s = (x0 + x1) / 2, yn - 46, 22
                pp = paint(ACC, a * v, stroke=9); pp.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawLine(cx - s, cy, cx + s, cy, pp); c.drawLine(cx, cy - s, cx, cy + s, pp)


class PairBars(Item):
    """(stage 3) V's direct-vs-regular table as pairs of chalk bars on ONE linear % scale from 0: pairs = [(x, direct,
    regular)]; the direct bar rolls up at t_d[i], the regular at t_r[i]; from gap_t the part of the regular bar above the
    direct level turns vermilion (the gap)."""
    z = 32

    def __init__(self, base_y, ppv, bw, pairs, t_in, t_d, t_r, gap_t, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.base, self.ppv, self.bw, self.pairs, self.t_d, self.t_r, self.gap_t = base_y, ppv, bw, list(pairs), list(t_d), list(t_r), gap_t

    def top_y(self, v):
        return self.base - v * self.ppv

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.pairs[0][0] - 400, self.top_y(3.2), self.pairs[-1][0] + 400, self.base + 100)

    def cues(self):
        return [("tick", self.t_d[0], 0.15, {}), ("tick", self.t_r[0], 0.15, {}), ("chalk", self.gap_t, 0.3, {})] if self.sfx else []

    def _bar(self, c, x0, x1, y0, y1, a, rgb, al):
        R = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.drawRect(R, paint(rgb, al * a))
        c.drawRect(R, paint(rgb, a, stroke=5))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        g = ramp(t, self.gap_t, 0.35)
        for i, (x, d, r) in enumerate(self.pairs):
            ud = ease_out_cubic(ramp(t, self.t_d[i], 0.3))
            ur = ease_out_cubic(ramp(t, self.t_r[i], 0.3))
            xl0, xl1 = x - self.bw - 6, x - 6
            xr0, xr1 = x + 6, x + self.bw + 6
            if ud > 0:
                self._bar(c, xl0, xl1, self.top_y(d * ud), self.base, a, FMUTE, 0.55)
            if ur > 0:
                rv = r * ur
                yd = self.top_y(min(d, rv))
                self._bar(c, xr0, xr1, yd, self.base, a, FMUTE, 0.55)
                if rv > d:
                    col = _mix(FMUTE, ACC, g)
                    self._bar(c, xr0, xr1, self.top_y(rv), yd, a, col, 0.55 + 0.35 * g)


class Leak(Item):
    """(stage 3) a thin vermilion stream leaking from a point (a bin's side) down to the floor between t0 and t1 (the cost
    taken year after year), with a small puddle that grows; the stream stops at t1, the puddle stays."""
    z = 58

    def __init__(self, x, y, y_floor, t0, t1, dx=90.0, width=10.0, t_out=None, z=None, sfx=True):
        super().__init__(t0, t_out, z, sfx)
        self.x, self.y, self.yf, self.t0, self.t1, self.dx, self.wd = x, y, y_floor, t0, t1, dx, width

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 300, self.y - 100, self.x + 400, self.yf + 200)

    def cues(self):
        return [("pour", self.t0, 0.2, {"dur": self.t1 - self.t0})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t0:
            return
        u = clamp((t - self.t0) / max(1e-6, self.t1 - self.t0))
        path = skia.Path(); path.moveTo(self.x, self.y)
        path.cubicTo(self.x + self.dx, self.y, self.x + self.dx * 1.1, self.y + 40, self.x + self.dx * 1.15, self.yf)
        if t < self.t1 + 0.2:
            sp = paint(ACC, a * (1 - ramp(t, self.t1, 0.2)), stroke=self.wd); sp.setStrokeCap(skia.Paint.kRound_Cap)
            sp.setPathEffect(skia.DashPathEffect.Make([26.0, 16.0], -(t * 700.0) % 42.0))
            c.drawPath(path, sp)
        r = 20 + 60 * u
        c.drawOval(skia.Rect.MakeXYWH(self.x + self.dx * 1.15 - r * 1.3, self.yf - r * 0.35, r * 2.6, r * 0.7), paint(ACC_DK, 0.75 * a))


class Dot(Item):
    """(stage 3) a filled chalk dot that pops in at t_in (a marked data point)"""
    z = 46

    def __init__(self, x, y, r, t_in, rgb=ACC, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.r, self.rgb = x, y, r, rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 3, self.y - self.r * 3, self.r * 6, self.r * 6)

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.25); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        s = 1 + 0.5 * (1 - ease_out_cubic(u))
        c.drawCircle(self.x, self.y, self.r * s, paint(self.rgb, a * u))


class FlatBar(Item):
    """(stage 3) a flat horizontal bar rolled out from x0 to x0 + length at t_in (a rate on one linear scale from 0)"""
    z = 40

    def __init__(self, x0, y, length, h, t_in, rgb=GRAIN, dur=0.4, t_out=None, z=None, outline=None):
        super().__init__(t_in, t_out, z, False)
        self.x0, self.y, self.length, self.h, self.rgb, self.dur, self.outline = x0, y, length, h, rgb, dur, outline

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - self.h, self.x0 + self.length + 100, self.y + self.h)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        R = skia.Rect.MakeLTRB(self.x0, self.y - self.h / 2, self.x0 + self.length * u, self.y + self.h / 2)
        drop(c, R, 0.35 * a, 18, 10)
        c.drawRect(R, paint(self.rgb, a))
        if self.outline:
            c.drawRect(R, paint(self.outline, a, stroke=5))


class CutSteps(CapSteps):
    """(stage 3) the staircase again, its steps CUT DOWN (V's 5E): steps = [(x0, x1, new, old, _)]; the timber blocks stand at
    the OLD caps from t_in; at t_cut a vermilion saw line marks each NEW cap and the top piece above it slides off and fades;
    the old top stays as a pale dashed outline."""

    def __init__(self, base_y, ppv, steps, t_in, t_cut, t_out=None, z=None, sfx=True):
        super().__init__(base_y, ppv, steps, t_in, None, t_out, z, sfx)
        self.t_cut = t_cut

    def cues(self):
        return [("snap", self.t_cut, 0.4, {})] if self.sfx else []

    def _block(self, c, B, a, k, x0):
        drop(c, B, 0.45 * a, 30, 16)
        if k > 0.05:
            p_ = skia.Paint(AntiAlias=True); p_.setAlphaf(a)
            _tile(c, wood_tex(), B, 420.0, p_, off=(x0, self.base))
        else:
            c.drawRect(B, paint(WOOD, a))
        c.drawRect(B, _vgrad(B.left(), 0, B.right(), 0, [(255, 230, 190, 0.16), (0, 0, 0, 0.0), (0, 0, 0, 0.30)], None, a))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        u = ramp(t, self.t_cut, 0.6)
        for (x0, x1, new, old, _tb) in self.steps:
            ins = min(16.0, (x1 - x0) * 0.08)
            yo, yn = self.top_y(old), self.top_y(new)
            if u > 0:
                op = paint((150, 150, 146), 0.9 * a * clamp(u * 2), stroke=7); op.setPathEffect(skia.DashPathEffect.Make([22.0, 16.0], 0))
                c.drawLine(x0 + ins, yo, x1 - ins, yo, op)
            self._block(c, skia.Rect.MakeLTRB(x0 + ins, yn, x1 - ins, self.base), a, k, x0)
            if u < 1:                                      # the top piece (old cap -> new cap): in place, then it slides off
                e = ease_in_out(u)
                P = skia.Rect.MakeLTRB(x0 + ins, yo, x1 - ins, yn).makeOffset(60 * e, 90 * e)
                self._block(c, P, a * (1 - u), k, x0)
            c.drawLine(x0 + ins, yn if u > 0 else yo, x1 - ins, yn if u > 0 else yo, paint(FINK if u <= 0 else ACC, a, stroke=9))


# ====================================================================== stage 4 (chapter VI and the finale, 1 Jan 2027 UTC)

class Scaled(Item):
    """(stage 4) Draws another item scaled by s: the child is laid out in its own (local) world px around (px, py), and that
    point lands on (wx, wy). The finale draws 1A's bins and 4A's grains BIG in the whole-world view this way, so their timber,
    sacking, grains and strokes keep their close-up detail (the child sees a zoom of s x the camera's). Add the Scaled, not the
    child."""

    def __init__(self, child, px, py, wx, wy, s, z=None):
        super().__init__(child.t_in, child.t_out, z if z is not None else child.z, child.sfx)
        self.child, self.px, self.py, self.wx, self.wy, self.s = child, px, py, wx, wy, s

    def visible(self, t):
        return self.child.visible(t)

    def cues(self):
        return self.child.cues()

    def _m(self):
        m = skia.Matrix.Translate(self.wx, self.wy)
        m.preScale(self.s, self.s)
        m.preTranslate(-self.px, -self.py)
        return m

    def bounds(self, res):
        b = self.child.bounds(res)
        return None if b is None else self._m().mapRect(b)

    def draw(self, c, res, t):
        c.save(); c.concat(self._m())
        self.child.draw(c, res, t)
        c.restore()


class CarryOut(Item):
    """(stage 4) VI's sale: sacks standing in a stack (spots = [(x, y)]) are carried out one after another from t0 (gap apart),
    each sliding by (dx, dy) over dur and fading as it goes; a dashed chalk outline stays where each stood (the units sold).
    Before t0 they stand like the rest of the stack (w x h, as SackRow's)."""
    z = 31

    def __init__(self, spots, w, h, t_in, t0, dx, dy=0.0, dur=0.9, gap=0.12, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.spots, self.w, self.h, self.t0, self.dx, self.dy, self.dur, self.gap = list(spots), w, h, t0, dx, dy, dur, gap

    def bounds(self, res):
        xs = [p[0] for p in self.spots]; ys = [p[1] for p in self.spots]
        return skia.Rect.MakeLTRB(min(xs) + min(0, self.dx) - self.w, min(ys) + min(0, self.dy) - self.h,
                                  max(xs) + max(0, self.dx) + self.w, max(ys) + max(0, self.dy) + self.h)

    def cues(self):
        return [("thud", self.t0, 0.2, {})] if self.sfx else []

    def draw(self, c, res, t):
        a0 = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a0 <= 0:
            return
        k = abs(c.getTotalMatrix().getScaleX())
        for i, (x, y) in enumerate(self.spots):
            u = ramp(t, self.t0 + self.gap * i, self.dur)
            if u > 0:                                      # the empty spot it leaves (a dashed chalk outline)
                sp_ = paint(FINK, 0.45 * a0 * clamp(u * 3), stroke=8)
                sp_.setPathEffect(skia.DashPathEffect.Make([34.0, 24.0], 0))
                c.drawRoundRect(skia.Rect.MakeXYWH(x - self.w * 0.45, y - self.h * 0.45, self.w * 0.9, self.h * 0.9), 40, 40, sp_)
            if u >= 1:
                continue
            e = ease_in_out(u)
            draw_sack(c, x + self.dx * e, y + self.dy * e - 30 * math.sin(math.pi * u), self.w, self.h, a0 * (1 - u ** 3), 1.0,
                      (_hash(i * 3.1 + 7) - 0.5) * 8 + 6 * e, _hash(i * 1.7 + 3), 0.0, k)


class BoxMark(Item):
    """(stage 4) a vermilion chalk box drawn round a rectangle at t_in (a lit pair of bars, a chosen column)"""
    z = 57

    def __init__(self, x0, y0, x1, y1, t_in, width=10.0, rgb=ACC, dur=0.4, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.r, self.wd, self.rgb, self.dur = (x0, y0, x1, y1), width, rgb, dur

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 100, y0 - 100, x1 + 100, y1 + 100)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        x0, y0, x1, y1 = self.r
        per = 2 * ((x1 - x0) + (y1 - y0))
        path = skia.Path(); path.addRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeJoin(skia.Paint.kRound_Join)
        p.setPathEffect(skia.DashPathEffect.Make([per * u + 0.01, per + 1.0], 0))
        c.drawPath(path, p)
