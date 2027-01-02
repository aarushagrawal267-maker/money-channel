"""L045_car_true_cost: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE GARAGE FLOOR AT FOUR. An American two-car garage's sealed concrete floor seen from STRAIGHT ABOVE at four in the
afternoon, the door open: warm low sun falls in as long soft-edged patches over each station, the rest of the floor in cool
shade, dust drifting in the light. Six long bays of floor, one per chapter (rows go DOWN; odd rows run left -> right, even rows
right -> left), cut into slabs by saw-cut control joints. Between the rows a galvanised TRENCH DRAIN between two worn yellow
painted lines runs under the burned captions; at each row's end a round floor drain and a coiled garden hose (the turn crosses
there). Between the stations the things a garage holds: a stack of tires, an oil drip pan, a red fuel can, a floor jack, jack
stands, a creeper, a coiled extension cord, a push broom, a cardboard box, oil stains and tire scuffs on the concrete. At each
row's start a flattened CARDBOARD panel (J: the chapter's numeral, sprayed through a stencil; the numeral turns safety orange as
the chapter starts), at its end another (U: the payoff, written on in marker as the chapter closes).
THE UNIT: every monthly figure is a strip of vinyl FLOOR-MARKING TAPE unrolled on the concrete, printed with a joint every $100:
1 TAPE SEGMENT = $100 A MONTH (said in 1A). Amounts compared share ONE linear axis from $0: a steel TAPE MEASURE whose yellow
blade is printed in dollars. The price of a car has its own tape measure ($0-$60,000, no segments). AAA's six parts have six tape
colours (insurance blue, fuel yellow, maintenance green, loan interest violet, license + taxes teal, depreciation charcoal: a
DASHED empty block until it is named). Labels are black marker on strips of masking tape; sources and dates are printed on
thermal RECEIPTS (the bills); headings are sprayed through stencils. ONE accent: SAFETY ORANGE (the hook's cost tape, marks,
the key figure, the lit numeral, the questions). A LIGHT look: dark ink on light concrete; Veil (redraws the floor), never Shade.
Drawn cars are GENERIC silhouettes from above (no badge, no grille, no plate).

Fonts (fonts/<role>.ttf, fonts/LICENSES.txt; all SIL OFL 1.1): fig = Staatliches (hero figures; caps 0.696), head / display =
Stick No Bills ExtraBold (stencil headings, numerals; caps 0.700), cond / labelm = Hanken Grotesk Medium, condb / label = Hanken
Grotesk SemiBold, condx = Hanken Grotesk ExtraBold (caps 0.697; notes and labels), mono / monob = Sometype Mono Medium / Bold
(receipts; caps 0.650), hand = Mansalva (marker on masking tape; caps 0.702), serif / serifb = Old Standard TT (RECREATION cards;
caps 0.712). Staatliches and Stick No Bills have NO "→": draw items.Arrow (Hanken and Sometype have it).

Written for L045 (stage 1):
    concrete_tex / kraft_tex / steel_tex   periodic textures (numpy; built once a process; tiled with drawImageRect, never a shader)
    GarageBoard   the whole world (floor, joints, trench drains, floor drains and hoses, props, stains, J / U cardboard panels);
                  far away one cached image; base(c, res, rect, t) redraws the plain floor (Veil, BoardBand)
    SunLight      four o'clock: warm slanted sun patches over the stations, cool shade between, dust drifting (alive from frame 0)
    TapeMeasure   a steel tape measure (the axis): the case, the yellow blade printed in dollars extending (ext=[(t, v)])
    Tape          a strip of vinyl floor-marking tape unrolling from its roll to a value on ONE linear axis (unroll=[(t, v)]);
                  parts in colours, 'solid' / 'ghost' (dashed empty block, filled at t_solid) / 'hatch'; a joint every $100
    MaskLabel     black marker on a strip of masking tape (the label appears at lit_t; the tape from t_in)
    Receipt       a thermal receipt (the source and its date): typed lines, each appearing at its time
    Stencil       paint sprayed through a stencil (a heading, a question): the mist, then the letters
    WorkTag       a manila work-order tag on a string (the open questions): a letter in a ring, lines pale until lit
    CarTop        a GENERIC car from straight above (no badge, no grille, no plate) that can roll along a path
    PayoffBoard, NumeralLit, Inlay, LitTxt, RecCard, Rule, Arrow, Bracket, Ring, Ping, TickMark, BoardBand, Veil, Flash,
    Disclaimer, wrap_words, type_fade   (the scaffold and marks; adapted from L044's items)
Added by stage 2 (chapters II-III; at the END of this file, chapter I unchanged):
    FuelCan       a GENERIC red fuel can (a jerry can lying flat) from above: X emboss, triple handle, spout; no brand
    TireStack     a stack of tires from above (maintenance + tires)
    PlateTag      a BLANK license-plate-sized aluminium tag (no letters, no numbers, no state) with a blank teal sticker
    Spike         a receipt spike: a round base and the nail (base=False: only the point, over receipts spiked on it)
    GlowBox       a safety-orange marker box with a soft glow that pulses once and stays (the part that differs most)
    SmallTag      a small manila tag on a string (an answered question with its letter; a trade-in tag tied to a mirror)
    Marker        a short upright strip of floor tape (a marker on an axis), drawn on
    PeelTape      a strip of floor tape peeled off from the right until nothing is left (the hook's orange tape comes off the bill)
Added by stage 3 (chapters IV-V; at the END of this file, chapters I-III unchanged):
    TileGrid      a 10 x 10 grid of floor-tape tiles (1 tile = 1 %), chalk squares painted in by category; split tiles true to the share
    SteelRule     a steel rule printed in dollars: a SECOND, different axis with no case (IV's total interest, V's 5-year totals)
    StackTape     stacked floor tape whose parts' LENGTHS change over time (a block that grows pushes the later ones along)
    FormulaStrip  a formula in marker on masking tape, with a raised exponent run (IV's loan formula, once)
    DashBlock     a dashed safety-orange block with a label and no figure, which can move (IV's possible shortfall)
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


def draw_text(c, res, text, x, y, size, font="cond", rgb=(30, 30, 34), a=1.0, track=0.0, align="left"):
    if _TYPE_A[0] != 1.0:
        a = a * _TYPE_A[0]
    if res is None or a <= 0.001:
        return 0
    return _engine_draw_text(c, res, text, x, y, size, font, rgb, a, track, align)


# ====================================================================== palette (a garage floor at four in the afternoon)
BG = (128, 124, 118)              # beyond the floor (the garage's edge)
CONC = (188, 184, 176)            # sealed concrete
CONC_DK = (148, 144, 136)
CONC_LT = (204, 200, 192)
STEEL = (158, 164, 168)
STEEL_DK = (96, 102, 108)
KRAFT = (198, 164, 114)           # cardboard
KRAFT_DK = (150, 118, 76)
MASK = (230, 218, 182)            # masking tape
MASK_DK = (196, 182, 142)
PAPER = (250, 249, 244)           # thermal receipts, RECREATION cards
PAPER_SH = (214, 212, 204)
YLINE = (222, 180, 44)            # the worn yellow floor lines
BLADE = (244, 200, 40)            # the tape measure's blade
RUBBER = (40, 40, 42)
INK = (28, 28, 32)                # type (marker black)
MUTE = (66, 64, 62)               # notes
FINK = INK
FMUTE = MUTE
GHOST = (160, 156, 150)           # a laid-out label before it is lit (not readable)
ACC = (236, 90, 14)               # THE accent: SAFETY ORANGE
ACC_LT = (250, 150, 88)
ACC_DK = (178, 58, 0)             # the accent as type on paper / light concrete
ON_ACC = (255, 248, 240)
HILITE = (255, 214, 170)          # a pale orange marker band on paper
PAY_TAPE = (246, 245, 240)        # the payment's white vinyl tape
SH = (40, 36, 34)                 # shadow colour
GRAIN = (46, 140, 80)             # (kit alias 'good')
JUTE = KRAFT                      # (kit alias)
CARD = KRAFT
PART_RGB = {"Insurance": (40, 96, 186), "Fuel": (240, 188, 30), "Maintenance, repair, tires": (46, 142, 78),
            "Finance charges": (124, 78, 176), "Licence, registration, taxes": (20, 146, 156), "Depreciation": (44, 44, 48)}
SH_DX, SH_DY = 0.78, 0.52         # four o'clock sun through the open door (upper left): long shadows down and right

# ====================================================================== geometry (world px; a 16:9 frame at zoom z = 3840/z x 2160/z)
NROW, NCOL = 6, 6                  # six floor bays (chapters), six stations per bay
RY = 3000.0                        # row pitch (rows go DOWN)
CX = 5400.0                        # station pitch along a row
SW_W, SW_H = 3660.0, 1580.0        # a station's content box: x +- 1830, y - 800 .. y + 780
RUN_Y0, RUN_Y1 = -1150.0, 960.0    # a bay's working floor, relative to its row's y
BAY_Y = 1405.0                     # the trench drain under row ch (the turn crosses there)
PLATE_W, PLATE_H = 3600.0, 1500.0  # the J / U cardboard panels
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the end bays: -5400 and 32,400
RUN_X0, RUN_X1 = X_LEFT - 2700.0, X_RIGHT + 2700.0
EXTENT = (RUN_X0 - 1500.0, RUN_Y0 - 1300.0, RUN_X1 + 1500.0, (NROW - 1) * RY + BAY_Y + 1400.0)
_TEX = {}


def row_y(ch):
    return (ch - 1) * RY


def wood_y(ch):
    """the middle of the trench drain under row ch (the turn crosses it; named as in L040-L044's scaffold)"""
    return row_y(ch) + BAY_Y


# ====================================================================== helpers (from L040-L044)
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


def _shade(rgb, k):
    return tuple(int(clamp(v * k / 255.0) * 255) for v in rgb)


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
    """a soft four o'clock shadow of a rect (or round rect radius rr) thrown down and right"""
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


def _off(path, dx, dy):
    """a copy of a path moved by (dx, dy)"""
    q = skia.Path(path)
    q.offset(dx, dy)
    return q


def _surface_img(n, draw_fn, m=None):
    m = m or n
    surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(n, m, skia.ColorType.kRGBA_8888_ColorType,
                                                       skia.AlphaType.kUnpremul_AlphaType))
    with surf as cc:
        cc.clear(skia.Color(0, 0, 0, 0))
        draw_fn(cc)
    return np.asarray(surf.makeImageSnapshot().toarray()).copy()


# ====================================================================== textures
def concrete_tex():
    """sealed concrete: faint mottling, fine grain, small dark and light aggregate specks (blobs a few texels wide), faint trowel
    arcs (periodic 1024)"""
    if "conc" in _TEX:
        return _TEX["conc"]
    n = 1024
    rng = np.random.default_rng(45)
    big = _periodic_noise(n, 80, 1)
    mid = _periodic_noise(n, 14, 2)
    fine = _periodic_noise(n, 0.9, 3)
    blob = _periodic_noise(n, 1.6, 4)
    blob2 = _periodic_noise(n, 1.4, 5)
    v = 4.0 * big + 2.6 * mid + 3.0 * fine
    v -= 26 * np.clip(blob - 2.5, 0, 1.2)             # dark aggregate specks
    v += 14 * np.clip(blob2 - 2.6, 0, 1.2)            # pale sand specks
    yy, xx = np.mgrid[0:n, 0:n]
    for k in range(6):                                # trowel arcs: faint lighter curved bands
        cx_, cy_ = rng.uniform(0, n), rng.uniform(0, n)
        r0 = rng.uniform(200, 460)
        dx = np.minimum(np.abs(xx - cx_), n - np.abs(xx - cx_))
        dy = np.minimum(np.abs(yy - cy_), n - np.abs(yy - cy_))
        d = np.sqrt(dx ** 2 + dy ** 2)
        v += 2.6 * np.exp(-((d - r0) / 18.0) ** 2) * (np.sin(np.arctan2(dy, dx) * 3 + k) > 0.2)
    base = np.array(CONC, float)
    rgb = np.clip(base[None, None, :] + v[..., None] * np.array([1.0, 1.0, 0.97])[None, None, :], 0, 255).astype(np.uint8)
    arr = np.dstack([rgb, np.full((n, n), 255, np.uint8)])
    _TEX["conc"] = _rgba_img(arr)
    return _TEX["conc"]


def kraft_tex():
    """corrugated cardboard: kraft fibres and faint flute lines (periodic 512)"""
    if "kraft" in _TEX:
        return _TEX["kraft"]
    n = 512
    f = _periodic_noise(n, 1.0, 11)
    fib = _periodic_noise(n, 3.0, 12)
    yy = np.arange(n)[:, None]
    flute = 4.0 * np.cos(yy / n * 2 * math.pi * 40)
    v = 6 * f + 5 * fib + flute
    base = np.array(KRAFT, float)
    rgb = np.clip(base[None, None, :] + v[..., None] * np.array([1.0, 0.9, 0.75])[None, None, :], 0, 255).astype(np.uint8)
    _TEX["kraft"] = _rgba_img(np.dstack([rgb, np.full((n, n), 255, np.uint8)]))
    return _TEX["kraft"]


def _fill_tex(c, R, img, tile, a=1.0, off=None):
    p = skia.Paint(AntiAlias=True); p.setAlphaf(a)
    c.save(); c.clipRect(R, skia.ClipOp.kIntersect, True)
    _tile(c, img, R, tile, p, off=off or (R.left(), R.top()))
    c.restore()


# ====================================================================== generic props (drawn once into the board)
def draw_tires(c, x, y, r, n=3):
    """a stack of tires from above: a black ring with a tread edge, the rim hole showing the tire below"""
    c.drawCircle(x + r * 0.28, y + r * 0.2, r * 1.02, paint(SH, 0.35, blur=r * 0.12))
    c.drawCircle(x, y, r, paint(RUBBER, 1.0))
    tp = paint((62, 62, 64), 1.0, stroke=r * 0.05)
    tp.setPathEffect(skia.DashPathEffect.Make([r * 0.09, r * 0.07], 0))
    c.drawCircle(x, y, r * 0.93, tp)
    c.drawCircle(x, y, r * 0.60, paint((70, 70, 72), 1.0, stroke=r * 0.03))
    c.drawCircle(x, y, r * 0.52, paint((24, 24, 26), 1.0))
    c.drawCircle(x, y, r * 0.52, _rgrad(x - r * 0.15, y - r * 0.15, r * 0.6, [(255, 255, 255, 0.10), (0, 0, 0, 0.0)]))


def draw_drip_pan(c, x, y, w, h):
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    drop(c, R, 0.35, 40, 14, rr=30)
    c.drawRRect(skia.RRect.MakeRectXY(R, 30, 30), paint((46, 48, 52), 1.0))
    c.drawRRect(skia.RRect.MakeRectXY(R.makeInset(26, 26), 20, 20), paint((30, 32, 34), 1.0))
    c.drawOval(skia.Rect.MakeXYWH(x - w * 0.25, y - h * 0.18, w * 0.42, h * 0.34), paint((18, 16, 14), 0.9))
    c.drawOval(skia.Rect.MakeXYWH(x - w * 0.18, y - h * 0.12, w * 0.12, h * 0.08), paint((120, 110, 150), 0.25))


def draw_fuel_can(c, x, y, s):
    R = skia.Rect.MakeXYWH(x - s * 0.5, y - s * 0.34, s, s * 0.68)
    drop(c, R, 0.38, s * 0.18, s * 0.06, rr=s * 0.08)
    c.drawRRect(skia.RRect.MakeRectXY(R, s * 0.08, s * 0.08), paint((172, 40, 34), 1.0))
    c.drawRRect(skia.RRect.MakeRectXY(R, s * 0.08, s * 0.08), _vgrad(R.left(), R.top(), R.left(), R.bottom(),
                                                                     [(255, 255, 255, 0.18), (0, 0, 0, 0.0), (0, 0, 0, 0.2)]))
    c.drawRect(skia.Rect.MakeXYWH(x - s * 0.36, y - s * 0.08, s * 0.5, s * 0.16), paint((120, 26, 22), 1.0))
    c.drawRect(skia.Rect.MakeXYWH(x + s * 0.30, y - s * 0.30, s * 0.34, s * 0.09), paint((30, 30, 30), 1.0))


def draw_jack(c, x, y, s):
    R = skia.Rect.MakeXYWH(x - s * 0.5, y - s * 0.16, s * 0.82, s * 0.32)
    drop(c, R, 0.38, s * 0.15, s * 0.05, rr=s * 0.05)
    c.drawRRect(skia.RRect.MakeRectXY(R, s * 0.05, s * 0.05), paint((150, 34, 30), 1.0))
    c.drawCircle(x + s * 0.22, y, s * 0.10, paint((60, 60, 62), 1.0))
    p = paint((60, 60, 62), 1.0, stroke=s * 0.05)
    c.drawLine(x + s * 0.3, y, x + s * 0.95, y - s * 0.05, p)
    for dx in (-0.42, 0.22):
        for dy in (-0.2, 0.2):
            c.drawCircle(x + s * dx, y + s * dy, s * 0.05, paint((28, 28, 30), 1.0))


def draw_broom(c, x, y, s, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRect(skia.Rect.MakeXYWH(-s * 0.08 + s * 0.04, -s * 0.5 + s * 0.03, s * 0.16, s * 1.0), paint(SH, 0.25, blur=s * 0.03))
    c.drawRect(skia.Rect.MakeXYWH(-s * 0.08, -s * 0.5, s * 0.16, s * 1.0), paint((120, 84, 48), 1.0))
    br = paint((60, 54, 44), 1.0, stroke=s * 0.012)
    for i in range(18):
        yy = -s * 0.48 + i * s * 0.055
        c.drawLine(-s * 0.08, yy, -s * 0.16, yy + s * 0.01, br)
        c.drawLine(s * 0.08, yy, s * 0.16, yy + s * 0.01, br)
    c.drawLine(0, 0, s * 1.35, -s * 0.05, paint((176, 140, 92), 1.0, stroke=s * 0.045))
    c.restore()


def draw_box(c, x, y, w, h, rot=0.0, k=1.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
    drop(c, R, 0.40, 60, 22)
    if k > 0.05:
        _fill_tex(c, R, kraft_tex(), 700.0)
    else:
        c.drawRect(R, paint(KRAFT, 1.0))
    c.drawLine(-w / 2, 0, w / 2, 0, paint(KRAFT_DK, 1.0, stroke=6))
    c.drawRect(skia.Rect.MakeXYWH(-w * 0.06, -h / 2, w * 0.12, h), paint((206, 196, 170), 0.85))   # packing tape
    c.restore()


def draw_cord(c, x, y, r):
    c.drawCircle(x + r * 0.2, y + r * 0.14, r, paint(SH, 0.25, blur=r * 0.1))
    for i in range(5):
        c.drawCircle(x + (i % 2) * 8, y + (i % 3) * 6, r * (0.70 + 0.065 * i), paint((214, 178, 40) if i % 2 else (40, 40, 42), 1.0,
                                                                                    stroke=r * 0.05))
    c.drawLine(x + r * 0.9, y, x + r * 1.6, y + r * 0.3, paint((214, 178, 40), 1.0, stroke=r * 0.05))


def draw_creeper(c, x, y, s):
    R = skia.Rect.MakeXYWH(x - s * 0.5, y - s * 0.17, s, s * 0.34)
    drop(c, R, 0.35, s * 0.12, s * 0.04, rr=s * 0.06)
    c.drawRRect(skia.RRect.MakeRectXY(R, s * 0.06, s * 0.06), paint((40, 42, 46), 1.0))
    c.drawRRect(skia.RRect.MakeRectXY(R.makeInset(s * 0.04, s * 0.04), s * 0.05, s * 0.05), paint((70, 74, 80), 1.0))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - s * 0.46, y - s * 0.1, s * 0.16, s * 0.2), s * 0.04, s * 0.04),
                paint((90, 94, 100), 1.0))


def draw_stain(c, x, y, r, a=0.22, seed=0.0):
    for i in range(5):
        dx, dy = (_hash(seed + i) - 0.5) * r * 0.8, (_hash(seed + i + 0.5) - 0.5) * r * 0.5
        c.drawOval(skia.Rect.MakeXYWH(x + dx - r * 0.5, y + dy - r * 0.32, r * (0.7 + 0.5 * _hash(seed + i * 2)), r * 0.6),
                   paint((70, 66, 60), a * (0.5 + 0.5 * _hash(seed + i * 3)), blur=r * 0.18))


# ====================================================================== the world
class GarageBoard(Item):
    """THE GARAGE FLOOR AT FOUR, the whole world (see the module docstring).
    GarageBoard(stations=[(x, y, code)], ulabels=[(x, y, code)], jlabels=[(x, y, numeral, title, sub, code)], extent=EXTENT).
    base(c, res, rect, t) draws the plain floor inside rect."""
    z = -90

    def __init__(self, stations, ulabels, jlabels, extent=EXTENT, legend=()):
        super().__init__(-1.0, None, None, False)
        self.stations, self.ulabels, self.jlabels, self.legend = stations, ulabels, jlabels, legend
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.props = []
        for ch in range(1, NROW + 1):
            y = row_y(ch)
            for p in range(-1, NCOL):
                self.props.append(((p + 0.5) * CX, y, _hash(ch * 13.1 + p * 3.7), _hash(p * 9.3 + ch * 1.7), ch, p))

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
            key = ("garage", id(self), cs)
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

    @staticmethod
    def _cross_x(ch):
        if ch >= NROW:
            return None
        return X_RIGHT if ch % 2 == 1 else X_LEFT

    def _static(self, c, res, rect, k):
        # the concrete
        if k > 0.05:
            _tile(c, concrete_tex(), rect, 1000.0, skia.Paint())
        else:
            c.drawRect(rect, paint(CONC, 1.0))
        # the floor's edge (the garage wall line) around the extent
        R = self.rect
        c.drawRect(R.makeInset(60, 60), paint((110, 106, 100), 0.5, stroke=40))
        for ch in range(1, NROW + 1):
            y = row_y(ch)
            if y + RUN_Y0 - 1400 > rect.bottom() or y + BAY_Y + 500 < rect.top() - 2000:
                continue
            # saw-cut control joints: between the stations and along the bays
            jp = paint((120, 116, 110), 0.85, stroke=9)
            hp = paint((222, 218, 210), 0.35, stroke=3)
            for i in range(-2, NCOL + 1):
                xj = (i + 0.5) * CX
                if rect.left() - 50 < xj < rect.right() + 50:
                    c.drawLine(xj, y + RUN_Y0 - 250, xj, y + 960, jp)
                    c.drawLine(xj + 7, y + RUN_Y0 - 250, xj + 7, y + 960, hp)
            c.drawLine(rect.left(), y + RUN_Y0 - 250, rect.right(), y + RUN_Y0 - 250, jp)
            # the trench drain between this bay and the next, between two worn yellow lines
            yd = y + BAY_Y
            if rect.top() - 600 < yd < rect.bottom() + 600:
                self._drain(c, rect, yd, k, ch)
        # props and stains between the stations (never inside a station's content box)
        for (px, py, h1, h2, ch, p) in self.props:
            if not (rect.left() - 1600 < px < rect.right() + 1600 and rect.top() - 1600 < py < rect.bottom() + 1600):
                continue
            self._prop_zone(c, px, py, h1, h2, ch, p, k)
        # the J and U cardboard panels
        for (x, y, numeral, title, sub, code) in self.jlabels:
            Rj = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
            if _rect_hit(Rj.makeOutset(300, 300), rect):
                self._panel(c, Rj, k)
                draw_text(c, res, numeral, Rj.left() + 230, y + 300, 600, "display", KRAFT_DK, 0.9, 0.0, "left")
                tx = Rj.left() + 230 + kit.text_width(res, numeral, 600, "display", 0.0) + 160
                draw_text(c, res, title, tx, y - 60, min(190, kit.fit(res, title, Rj.right() - 200 - tx, "head", 0.03)), "head", INK,
                          1.0, 0.03, "left")
                draw_text(c, res, sub, tx, y + 130, min(100, kit.fit(res, sub, Rj.right() - 200 - tx, "condb", 0.04)), "condb", MUTE,
                          1.0, 0.04, "left")
        for (x, y, code) in self.ulabels:
            Ru = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
            if _rect_hit(Ru.makeOutset(300, 300), rect):
                self._panel(c, Ru, k)
        # the legend (masking tape strip near J1)
        if self.legend:
            lx, ly = X_LEFT - 1700, row_y(1) + 900
            if rect.left() - 500 < lx < rect.right() + 4000 and rect.top() - 500 < ly < rect.bottom() + 500:
                s_ = "  ·  ".join(self.legend)
                w_ = kit.text_width(res, s_, 80, "hand", 0.02)
                Rl = skia.Rect.MakeXYWH(lx - 40, ly - 80, w_ + 80, 118)
                c.drawRect(Rl, paint(MASK, 0.92))
                draw_text(c, res, s_, lx, ly + 8, 80, "hand", INK, 1.0, 0.02, "left")

    def _panel(self, c, R, k):
        drop(c, R, 0.45, 80, 28)
        if k > 0.05:
            _fill_tex(c, R, kraft_tex(), 900.0)
        else:
            c.drawRect(R, paint(KRAFT, 1.0))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 240, 210, 0.10), (0, 0, 0, 0.0), (60, 40, 20, 0.12)]))
        c.drawLine(R.left() + R.width() * 0.62, R.top(), R.left() + R.width() * 0.62, R.bottom(), paint(KRAFT_DK, 0.6, stroke=8))
        c.drawRect(skia.Rect.MakeXYWH(R.left(), R.top() + R.height() * 0.08, R.width(), 90), paint((210, 200, 174), 0.55))

    def _drain(self, c, rect, yd, k, ch):
        x0, x1 = max(rect.left(), RUN_X0 - 1500), min(rect.right(), RUN_X1 + 1500)
        if x1 <= x0:
            return
        for s in (-1, 1):
            yl = yd + s * 330
            p = paint(YLINE, 0.85)
            c.drawRect(skia.Rect.MakeLTRB(x0, yl - 30, x1, yl + 30), p)
            if k > 0.05:                                   # worn paint: concrete showing through
                for i in range(int((x1 - x0) / 260) + 2):
                    xx = math.floor(x0 / 260) * 260 + i * 260
                    hh = _hash(xx * 0.013 + yl)
                    if hh > 0.55:
                        c.drawRect(skia.Rect.MakeXYWH(xx, yl - 30, 60 + 140 * hh, 60), paint(CONC, 0.55 * hh))
        G = skia.Rect.MakeLTRB(x0, yd - 130, x1, yd + 130)
        c.drawRect(G.makeOffset(0, 18), paint(SH, 0.35, blur=14))
        c.drawRect(G, paint(STEEL, 1.0))
        c.drawRect(G, _vgrad(0, G.top(), 0, G.bottom(), [(255, 255, 255, 0.25), (0, 0, 0, 0.0), (0, 0, 0, 0.25)]))
        if k > 0.05:
            sp = paint((40, 44, 48), 0.9)
            xs = math.floor(x0 / 90) * 90
            while xs < x1:
                c.drawRect(skia.Rect.MakeXYWH(xs + 18, yd - 100, 44, 200), sp)
                xs += 90
        c.drawRect(G, paint(STEEL_DK, 1.0, stroke=10))
        cxs = self._cross_x(ch)
        if cxs is not None and x0 - 2000 < cxs < x1 + 2000:
            self._turn(c, cxs, yd, k)

    def _turn(self, c, x, y, k):
        """at a row's end: a round floor drain on the trench and a coiled green garden hose beside it"""
        c.drawCircle(x + 20, y + 20, 330, paint(SH, 0.4, blur=20))
        c.drawCircle(x, y, 320, paint(STEEL_DK, 1.0))
        c.drawCircle(x, y, 280, paint(STEEL, 1.0))
        for i in range(-3, 4):
            c.drawRect(skia.Rect.MakeXYWH(x - 240, y + i * 66 - 16, 480, 32), paint((44, 48, 52), 0.9))
        hx, hy = x + 900, y - 20
        c.drawCircle(hx + 60, hy + 40, 480, paint(SH, 0.3, blur=30))
        for i in range(7):
            c.drawCircle(hx, hy, 220 + i * 34, paint((52, 120, 64) if i % 2 == 0 else (40, 100, 52), 1.0, stroke=30))
        c.drawLine(hx - 460, hy, hx - 760, hy + 320, paint((52, 120, 64), 1.0, stroke=30))
        c.drawCircle(hx - 770, hy + 330, 44, paint((170, 150, 60), 1.0))

    def _prop_zone(self, c, px, py, h1, h2, ch, p, k):
        """2-3 props in the free zone between two stations (x +- 820, y - 1050 .. y + 900)"""
        draw_stain(c, px - 300 + 600 * h2, py + 150 - 300 * h1, 380 + 200 * h1, 0.20, seed=ch * 7 + p)
        kind = int(h1 * 6) % 6
        top, bot = py - 620, py + 420
        if kind == 0:
            draw_tires(c, px - 120, top + 80, 360)
            draw_drip_pan(c, px + 160, bot + 60, 900, 560)
        elif kind == 1:
            draw_fuel_can(c, px - 200, top + 40, 520)
            draw_cord(c, px + 240, bot, 300)
        elif kind == 2:
            draw_box(c, px, top + 60, 900, 700, rot=-6 + 12 * h2, k=k)
            draw_jack(c, px - 80, bot + 120, 700)
        elif kind == 3:
            draw_creeper(c, px, top + 20, 1200)
            draw_tires(c, px + 80, bot + 80, 330)
        elif kind == 4:
            draw_broom(c, px - 520, top + 80, 700, rot=12 + 10 * h2)
            draw_drip_pan(c, px + 100, bot + 100, 820, 520)
        else:
            draw_cord(c, px - 80, top + 60, 340)
            draw_box(c, px + 60, bot + 60, 820, 620, rot=4 - 10 * h2, k=k)


class SunLight(Item):
    """Four o'clock: a warm slanted sun patch (the open garage door's light) over each station and board, cool shade between,
    motes of dust drifting through the light. Over the floor, under the objects (z -80). Alive from frame 0."""
    z = -80

    def __init__(self, spots, extent=EXTENT, t_in=-1.0, strength=1.0):
        super().__init__(t_in, None, None, False)
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.spots, self.strength = spots, strength

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        v = res.view.makeOutset(600, 600)
        cool = paint((206, 214, 230), 0.22 * self.strength); cool.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRect(v, cool)
        for (x, y) in self.spots:
            if not (v.left() - 4000 < x < v.right() + 4000 and v.top() - 3000 < y < v.bottom() + 3000):
                continue
            path = skia.Path()                             # the door's light: its right edge slants across the top right
            path.moveTo(x - 3400, y - 1250); path.lineTo(x + 1150, y - 1250)
            path.lineTo(x + 2900, y + 1050); path.lineTo(x - 2700, y + 1050); path.close()
            p = paint((255, 204, 136), 0.34 * self.strength, blur=150); p.setBlendMode(skia.BlendMode.kSoftLight)
            c.drawPath(path, p)
            p2 = paint((255, 230, 186), 0.14 * self.strength, blur=170); p2.setBlendMode(skia.BlendMode.kScreen)
            c.drawPath(path, p2)
            edge = skia.Path()                             # the door frame's soft shadow just beyond the light's edge
            edge.moveTo(x + 1250, y - 1250); edge.lineTo(x + 1550, y - 1250); edge.lineTo(x + 3300, y + 1050)
            edge.lineTo(x + 3000, y + 1050); edge.close()
            pe = paint((60, 60, 80), 0.10 * self.strength, blur=120); pe.setBlendMode(skia.BlendMode.kMultiply)
            c.drawPath(edge, pe)
            # dust motes drifting slowly down-right through the beam
            for i in range(14):
                h = _hash(x * 0.001 + y * 0.0007 + i * 1.37)
                h2 = _hash(i * 2.11 + x * 0.0003)
                ph = (t * (18 + 14 * h) + h2 * 2000) % 2000
                mx = x - 2000 + 4000 * h + ph * 0.6
                my = y - 1000 + (ph + 900 * h2) % 1900
                a = 0.30 * (0.5 + 0.5 * math.sin(t * 1.3 + i))
                c.drawCircle(mx, my, 5 + 5 * h2, paint((255, 246, 226), a * self.strength, blur=3))


# ====================================================================== objects that move and change
class TapeMeasure(Item):
    """A steel tape measure lying on the concrete: its case (left of $0) and the yellow blade, printed in dollars, pulled out
    along ONE linear axis (the amounts compared on it share this scale). (x0, y) = the blade's $0 point (y = the blade's centre).
    TapeMeasure(x0, y, ppu, vmax, t_in, ext=[(t, v)], major=200, minor=100, label=lambda v: '$200', h=120, size=64)"""
    z = 30

    def __init__(self, x0, y, ppu, vmax, t_in, ext=None, major=200, minor=100, label=None, h=120, size=64, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.ppu, self.vmax, self.major, self.minor, self.h, self.size = x0, y, ppu, vmax, major, minor, h, size
        self.ext = ext or [(t_in, vmax)]
        self.label = label or (lambda v: f"${v:,.0f}")
        self.tail = 190.0

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 560, self.y - 400, self.x0 + self.vmax * self.ppu + 400, self.y + 400)

    def cues(self):
        return [("slide", self.ext[0][0], 0.35, {})] if (self.sfx and len(self.ext) > 1 and self.ext[0][0] > 0.05) else []

    def x_at(self, v):
        return self.x0 + v * self.ppu

    def texts_for_check(self, res, t=None):
        out = []
        ev = self.vmax if t is None else _keyed(self.ext, t)
        v = 0
        while v <= self.vmax + 1e-6:
            if v <= ev + 1e-6:
                out.append((self.label(v), self.size, "condb", (self.x_at(v) + 14 + kit.text_width(res, self.label(v), self.size, "condb", 0.0) / 2,
                                                                self.y + self.size * 0.36)))
            v += self.major
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        ev = _keyed(self.ext, t)
        x1 = self.x_at(ev) + self.tail * ev / max(1e-6, self.vmax)   # the blade runs on a little past its last tick
        h = self.h
        B = skia.Rect.MakeLTRB(self.x0 - 40, self.y - h / 2, x1, self.y + h / 2)
        c.drawRect(B.makeOffset(10, 12), paint(SH, 0.30 * a, blur=8))
        c.drawRect(B, paint(BLADE, a))
        c.drawRect(B, _vgrad(0, B.top(), 0, B.bottom(), [(255, 255, 255, 0.35), (0, 0, 0, 0.0), (120, 80, 0, 0.18)], None, a))
        tp = paint(INK, a, stroke=5)
        v = 0.0
        while v <= ev + 1e-6:
            xx = self.x_at(v)
            big = abs((v / self.major) - round(v / self.major)) < 1e-6
            c.drawLine(xx, B.top(), xx, B.top() + (h * 0.55 if big else h * 0.30), tp)
            if big:
                draw_text(c, res, self.label(v), xx + 14, self.y + self.size * 0.36 + h * 0.12, self.size, "condb", INK, a, 0.0, "left")
            v += self.minor
        # the hook at the tip
        c.drawRect(skia.Rect.MakeXYWH(x1 - 6, B.top() - 24, 30, h + 48), paint((120, 124, 130), a))
        # the case, left of $0
        C = skia.Rect.MakeXYWH(self.x0 - 450, self.y - 190, 380, 380)
        drop(c, C, 0.45 * a, 60, 20, rr=70)
        c.drawRRect(skia.RRect.MakeRectXY(C, 70, 70), paint((40, 40, 44), a))
        c.drawRRect(skia.RRect.MakeRectXY(C.makeInset(38, 38), 46, 46), paint(BLADE, a))
        c.drawRRect(skia.RRect.MakeRectXY(C.makeInset(38, 38), 46, 46), _vgrad(0, C.top(), 0, C.bottom(),
                                                                                [(255, 255, 255, 0.3), (0, 0, 0, 0.0), (0, 0, 0, 0.25)], None, a))
        c.drawCircle(C.centerX(), C.centerY(), 60, paint((60, 60, 64), a))
        c.drawRect(skia.Rect.MakeXYWH(C.right() - 20, self.y - h / 2 - 10, 60, h + 20), paint((40, 40, 44), a))


class Tape(Item):
    """A strip of vinyl floor-marking tape unrolled on the concrete from $0 (x0) to a value on ONE linear axis (ppu world px
    per dollar). unroll=[(t, v)]: the visible length (the roll rides at the tip while it unrolls, then lifts away).
    parts=[dict(v0, v1, rgb, style='solid'|'ghost'|'hatch', t_solid=None)]: each part drawn where the tape has reached;
    'ghost' = a dashed empty block (faint) that fills solid at t_solid (a sweep left -> right). seg = a printed joint every
    seg dollars (the unit). (x0, y) = the $0 end, y = the strip's centre; h = its width."""
    z = 34

    def __init__(self, x0, y, h, ppu, parts, t_in, unroll, seg=100.0, t_out=None, z=None, sfx=True, roll=True, lift=0.6):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.h, self.ppu, self.parts, self.unroll, self.seg, self.roll, self.lift = \
            x0, y, h, ppu, [dict(p) for p in parts], unroll, seg, roll, lift
        self.vmax = max(p["v1"] for p in self.parts)

    def x_at(self, v):
        return self.x0 + v * self.ppu

    def value(self, t):
        return _keyed(self.unroll, t)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - self.h - 300, self.x_at(self.vmax) + 600, self.y + self.h + 300)

    def bar_rect(self, t=None):
        v = self.vmax if t is None else self.value(t)
        return skia.Rect.MakeLTRB(self.x0, self.y - self.h / 2, self.x_at(v), self.y + self.h / 2)

    def cues(self):
        out = []
        if self.sfx:
            for (t0, v0), (t1, v1) in zip(self.unroll, self.unroll[1:]):
                if v1 > v0 + 1e-6 and t0 > 0.05:
                    out.append(("tape", t0, 0.45, {"dur": max(0.2, t1 - t0)}))
            for p in self.parts:
                if p.get("t_solid") and p["t_solid"] > 0.05:
                    out.append(("paint", p["t_solid"], 0.35, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        v = self.value(t)
        y0, y1 = self.y - self.h / 2, self.y + self.h / 2
        for p in self.parts:
            v0, v1 = p["v0"], min(p["v1"], v)
            if v1 <= v0 + 1e-6:
                continue
            xa, xb = self.x_at(v0), self.x_at(v1)
            R = skia.Rect.MakeLTRB(xa, y0, xb, y1)
            style = p.get("style", "solid")
            rgb = p["rgb"]
            if style == "ghost":
                u = 0.0 if not p.get("t_solid") else ease_in_out(ramp(t, p["t_solid"], 0.6))
                c.drawRect(R, paint(rgb, 0.10 * a))
                dp = paint(INK, 0.85 * a, stroke=8)
                dp.setPathEffect(skia.DashPathEffect.Make([44, 28], 0))
                c.drawRect(R.makeInset(4, 4), dp)
                if u > 0:
                    self._solid(c, skia.Rect.MakeLTRB(xa, y0, xa + (xb - xa) * u, y1), rgb, a, v0)
            elif style == "hatch":
                c.drawRect(R, paint(rgb, 0.30 * a))
                c.save(); c.clipRect(R)
                hp = paint(rgb, 0.85 * a, stroke=14)
                xs = xa - self.h
                while xs < xb:
                    c.drawLine(xs, y1, xs + self.h, y0, hp)
                    xs += 46
                c.restore()
                c.drawRect(R, paint(_shade(rgb, 0.7), 0.8 * a, stroke=5))
            elif p.get("t_lift") is not None and t >= p["t_lift"]:
                u = ease_in_out(ramp(t, p["t_lift"], 0.6))          # peeled away from the right: a dashed empty block stays
                c.drawRect(R, paint(rgb, 0.10 * a))
                dp = paint(INK, 0.85 * a, stroke=8)
                dp.setPathEffect(skia.DashPathEffect.Make([44, 28], 0))
                c.drawRect(R.makeInset(4, 4), dp)
                xe = xb - (xb - xa) * u
                if xe > xa + 1:
                    self._solid(c, skia.Rect.MakeLTRB(xa, y0, xe, y1), rgb, a, v0)
                    if u < 1:                                         # the lifted end, curling up
                        cl = skia.Rect.MakeLTRB(xe - 10, y0 - 18, xe + 60, y1 + 18)
                        c.drawRect(cl.makeOffset(16, 14), paint(SH, 0.3 * a, blur=10))
                        c.drawRect(cl, paint(_shade(rgb, 1.12), a))
            else:
                self._solid(c, R, rgb, a, v0)
        # the roll rides at the tip while the tape unrolls, then lifts away
        if self.roll:
            rl = 0.0
            for (ta, va), (tb, vb) in zip(self.unroll, self.unroll[1:]):
                if vb > va + 1e-6:
                    if ta - 0.3 <= t <= tb:
                        rl = max(rl, ramp(t, ta - 0.3, 0.3))
                    elif tb < t < tb + self.lift:
                        rl = max(rl, 1.0 - ramp(t, tb + 0.05, self.lift))
            if rl > 0 and v > 0:
                cur = self.parts[0]["rgb"]
                for p in self.parts:
                    if p["v0"] <= v:
                        cur = p["rgb"]
                xt = self.x_at(v)
                off = (1 - rl) * 240                          # the roll sits on the tape's end (never past the tip: the
                Rr = skia.Rect.MakeLTRB(xt - 170, y0 - 46 - off, xt + 20, y1 + 46 - off)   # figure lands just beyond it)
                c.drawRRect(skia.RRect.MakeRectXY(Rr.makeOffset(28, 22 + off * 0.6), 30, 30), paint(SH, 0.40 * a * rl, blur=16))
                c.drawRRect(skia.RRect.MakeRectXY(Rr, 30, 30), paint(cur, a * rl))
                c.drawRRect(skia.RRect.MakeRectXY(Rr, 30, 30),
                            _vgrad(Rr.left(), 0, Rr.right(), 0, [(0, 0, 0, 0.30), (255, 255, 255, 0.28), (0, 0, 0, 0.35)], None, a * rl))
                c.drawRect(skia.Rect.MakeLTRB(Rr.left() + 60, Rr.top(), Rr.right() - 60, Rr.top() + 24), paint((190, 160, 110), a * rl))
                c.drawRect(skia.Rect.MakeLTRB(Rr.left() + 60, Rr.bottom() - 24, Rr.right() - 60, Rr.bottom()), paint((190, 160, 110), a * rl))

    def _solid(self, c, R, rgb, a, v0):
        c.drawRect(R.makeOffset(6, 8), paint(SH, 0.22 * a, blur=5))
        c.drawRect(R, paint(rgb, a))
        c.drawRect(R, _vgrad(0, R.top(), 0, R.bottom(), [(255, 255, 255, 0.22), (255, 255, 255, 0.0), (0, 0, 0, 0.10)], None, a))
        edge = paint(_shade(rgb, 0.78) if sum(rgb) > 200 else (90, 90, 96), 0.9 * a, stroke=4)
        c.drawLine(R.left(), R.top() + 2, R.right(), R.top() + 2, edge)
        c.drawLine(R.left(), R.bottom() - 2, R.right(), R.bottom() - 2, edge)
        if self.seg:
            jp = paint(_shade(rgb, 0.62) if sum(rgb) > 200 else (120, 120, 126), 0.85 * a, stroke=6)
            k0 = math.ceil((v0 + 1e-6) / self.seg)
            vv = k0 * self.seg
            while self.x_at(vv) < R.right() - 2:
                xx = self.x_at(vv)
                if xx > R.left() + 2:
                    c.drawLine(xx, R.top() + 6, xx, R.bottom() - 6, jp)
                vv += self.seg


class MaskLabel(Item):
    """Black marker on a strip of masking tape stuck to the concrete. The tape is there from t_in (no text: laid out); the text
    appears at lit_t (default t_in). (x, y) = the text's baseline start (align='left') or centre (align='center').
    MaskLabel(text, x, y, size, t_in, lit_t=None, font='hand', rgb=INK, rot=0, align='left', pad=44)"""
    z = 52

    def __init__(self, text, x, y, size, t_in, lit_t=None, font="hand", rgb=INK, rot=0.0, align="left", pad=44, t_out=None, z=None,
                 sfx=False, tape=True):
        super().__init__(t_in, t_out, z, sfx)
        self.text, self.x, self.y, self.size, self.lit_t, self.font, self.rgb, self.rot, self.align, self.pad, self.tape = \
            text, x, y, size, (t_in if lit_t is None else lit_t), font, rgb, rot, align, pad, tape

    def width(self, res):
        return kit.text_width(res, self.text, self.size, self.font, 0.02)

    def _x0(self, res):
        w = self.width(res)
        return self.x if self.align == "left" else self.x - w / 2 if self.align == "center" else self.x - w

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 4000, self.y - self.size * 2, 8000, self.size * 3)

    def texts_for_check(self, res, t=None):
        if t is not None and t < self.lit_t:
            return []
        w = self.width(res)
        return [(self.text, self.size, self.font, (self._x0(res) + w / 2, self.y))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        w = self.width(res)
        x0 = self._x0(res)
        c.save(); c.translate(x0, self.y); c.rotate(self.rot); c.translate(-x0, -self.y)
        if self.tape:
            R = skia.Rect.MakeLTRB(x0 - self.pad, self.y - self.size * 0.98, x0 + w + self.pad, self.y + self.size * 0.36)
            path = skia.Path()
            n = 6
            path.moveTo(R.left(), R.top())
            path.lineTo(R.right(), R.top())
            for i in range(n + 1):
                path.lineTo(R.right() + (10 if i % 2 else -6), R.top() + R.height() * i / n)
            path.lineTo(R.left(), R.bottom())
            for i in range(n, -1, -1):
                path.lineTo(R.left() + (-10 if i % 2 else 6), R.top() + R.height() * i / n)
            path.close()
            c.drawPath(_off(path, 8, 10), paint(SH, 0.16 * a, blur=6))
            c.drawPath(path, paint(MASK, 0.96 * a))
            c.drawPath(path, _vgrad(0, R.top(), 0, R.bottom(), [(255, 255, 255, 0.25), (0, 0, 0, 0.0), (120, 100, 60, 0.12)], None, a))
        v = ramp(t, self.lit_t, 0.18)
        if v > 0:
            draw_text(c, res, self.text, x0, self.y, self.size, self.font, self.rgb, a * v, 0.02, "left")
        c.restore()


class Receipt(Item):
    """A thermal receipt lying on the concrete (the source and its date): typed mono lines, each appearing at its time
    (lines=[(text, size, rgb, t)]; t=None: with the receipt). (x, y) = its top-left corner. Receipt(x, y, w, t_in, lines, rot=0)"""
    z = 46

    def __init__(self, x, y, w, t_in, lines, rot=0.0, pad=44, font="mono", t_out=None, z=None, sfx=True, gap=1.34):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.lines, self.rot, self.pad, self.font, self.gap = x, y, w, list(lines), rot, pad, font, gap

    def _h(self):
        return self.pad * 2 + sum(s * self.gap for (_t, s, _r, _tt) in self.lines) + 30

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 200, self.w + 400, self._h() + 400)

    def cues(self):
        return [("paper", self.t_in, 0.3, {})] if (self.sfx and self.t_in > 0.05) else []

    def _rows(self, res):
        y = self.y + self.pad
        out = []
        for (s, size, rgb, tt) in self.lines:
            size = min(size, kit.fit(res, s, self.w - 2 * self.pad, self.font, 0.0)) if res is not None else size
            y += size * self.gap
            out.append((s, size, rgb, tt, y - size * 0.30))
        return out

    def texts_for_check(self, res, t=None):
        out = []
        for (s, size, rgb, tt, yy) in self._rows(res):
            if t is None or tt is None or t >= tt:
                w = kit.text_width(res, s, size, self.font, 0.0)
                out.append((s, size, self.font, (self.x + self.pad + w / 2, yy)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        h = self._h()
        path = skia.Path()
        path.moveTo(self.x, self.y); path.lineTo(self.x + self.w, self.y)
        n = max(6, int(self.w / 46))
        for i in range(n + 1):
            path.lineTo(self.x + self.w - self.w * i / n, self.y + h - (0 if i % 2 == 0 else 22))
        path.close()
        c.drawPath(_off(path, 22 * SH_DX, 22 * SH_DY), paint(SH, 0.30 * a, blur=12))
        c.drawPath(path, paint(PAPER, a))
        c.drawPath(path, _vgrad(self.x, 0, self.x + self.w, 0, [(0, 0, 0, 0.06), (255, 255, 255, 0.0), (0, 0, 0, 0.05)], None, a))
        for (s, size, rgb, tt, yy) in self._rows(res):
            v = 1.0 if tt is None else ramp(t, tt, 0.15)
            if v > 0:
                draw_text(c, res, s, self.x + self.pad, yy, size, self.font, rgb, a * v, 0.0, "left")
        c.restore()


class Stencil(Item):
    """Paint sprayed through a stencil onto the concrete: a soft mist, then the letters (Stick No Bills has the stencil's
    bridges). (x, y) = baseline; align left / center / right. Stencil(text, x, y, size, t_in, rgb=INK, font='head')"""
    z = 50

    def __init__(self, text, x, y, size, t_in, rgb=INK, font="head", track=0.03, t_out=None, z=None, sfx=True, align="left"):
        super().__init__(t_in, t_out, z, sfx)
        self.text, self.x, self.y, self.size, self.rgb, self.font, self.track, self.align = text, x, y, size, rgb, font, track, align

    def width(self, res):
        return kit.text_width(res, self.text, self.size, self.font, self.track)

    def _cx(self, res):
        w = self.width(res)
        return self.x if self.align == "center" else self.x + w / 2 if self.align == "left" else self.x - w / 2

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 5000, self.y - self.size * 2, 10000, self.size * 3)

    def cues(self):
        return [("spray", self.t_in, 0.35, {})] if (self.sfx and self.t_in > 0.05) else []

    def texts_for_check(self, res, t=None):
        return [(self.text, self.size, self.font, (self._cx(res), self.y))]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, 0.35)
        if a <= 0 or u <= 0:
            return
        w = self.width(res)
        cx = self._cx(res)
        draw_text(c, res, self.text, cx, self.y, self.size, self.font, self.rgb, 0.10 * a * u, self.track, "center")
        c.saveLayerAlpha(skia.Rect.MakeXYWH(cx - w / 2 - 80, self.y - self.size * 1.3, w + 160, self.size * 1.7), int(255 * a * clamp(u * 1.4)))
        draw_text(c, res, self.text, cx, self.y, self.size, self.font, self.rgb, 1.0, self.track, "center")
        c.restore()
        mist = 1 - ramp(t, self.t_in + 0.2, 0.8)
        if mist > 0:
            c.drawRect(skia.Rect.MakeXYWH(cx - w / 2 - 60, self.y - self.size * 1.0, w + 120, self.size * 1.25),
                       paint(self.rgb, 0.10 * mist * a, blur=self.size * 0.3))


class WorkTag(Item):
    """A manila work-order tag lying on the concrete, its string trailing: a letter in a ring (the accent) and lines of text,
    PALE from t_in (laid out) and lit at lit_t. (x, y) = the tag's top-left corner. WorkTag(x, y, w, h, t_in, letter, lines=[(text,
    size, font, rgb)], lit_t)"""
    z = 44

    def __init__(self, x, y, w, h, t_in, letter, lines, lit_t, rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.letter, self.lines, self.lit_t, self.rot = x, y, w, h, letter, list(lines), lit_t, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - 300, self.w + 600, self.h + 600)

    def cues(self):
        return [("paper", self.lit_t, 0.35, {})] if self.sfx else []

    def _rows(self, res):
        y = self.y + 330
        out = []
        for (s, size, font, rgb) in self.lines:
            size = min(size, kit.fit(res, s, self.w - 170, font, 0.02))
            y += size * 1.28
            out.append((s, size, font, rgb, y))
        return out

    def texts_for_check(self, res, t=None):
        return [(s, size, font, (self.x + 90 + kit.text_width(res, s, size, font, 0.02) / 2, yy))
                for (s, size, font, rgb, yy) in self._rows(res)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        x, y, w, h = self.x, self.y, self.w, self.h
        cut = 110
        path = skia.Path()
        path.moveTo(x + cut, y); path.lineTo(x + w, y); path.lineTo(x + w, y + h); path.lineTo(x + cut, y + h)
        path.lineTo(x, y + h - cut); path.lineTo(x, y + cut); path.close()
        # the string (from the eyelet, trailing down below the tag; it never crosses a neighbour)
        sp = paint((236, 232, 220), a, stroke=10)
        pth = skia.Path(); pth.moveTo(x + 90, y + h / 2)
        pth.cubicTo(x + 40, y + h / 2 + 140, x + 150, y + h - 40, x + 70, y + h + 80)
        c.drawPath(pth, sp)
        c.drawPath(_off(path, 40 * SH_DX, 40 * SH_DY), paint(SH, 0.30 * a, blur=16))
        c.drawPath(path, paint((232, 210, 158), a))
        c.drawPath(path, _vgrad(x, y, x + w, y + h, [(255, 255, 255, 0.15), (0, 0, 0, 0.0), (90, 70, 30, 0.10)], None, a))
        c.drawCircle(x + 90, y + h / 2, 44, paint((206, 184, 130), a))
        c.drawCircle(x + 90, y + h / 2, 22, paint((120, 116, 110), a))
        lit = ramp(t, self.lit_t, 0.3)
        col = _mix(GHOST, ACC, lit)
        c.drawCircle(x + 280, y + 180, 110, paint(col, a, stroke=16))
        draw_text(c, res, self.letter, x + 280, y + 180 + 56, 160, "head", col, a, 0.0, "center")
        for (s, size, font, rgb, yy) in self._rows(res):
            draw_text(c, res, s, x + 170 if False else x + 90 + 80, yy, size, font, _mix((184, 166, 128), rgb, lit), a, 0.02, "left")
        c.restore()


class CarTop(Item):
    """A GENERIC car seen from straight above (no badge, no grille, no plate, no maker's shape): body, bonnet, glass, roof,
    mirrors, the tyres just showing. path=[(t, x, y, angle_deg)] moves it (eased); L = its length (world px)."""
    z = 36

    def __init__(self, L, t_in, path, rgb=(86, 102, 122), t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.L, self.path, self.rgb = L, path, rgb

    def pos(self, t):
        ts = [p[0] for p in self.path]
        xs = [(p[0], p[1]) for p in self.path]
        ys = [(p[0], p[2]) for p in self.path]
        an = [(p[0], p[3]) for p in self.path]
        return _keyed(xs, t), _keyed(ys, t), _keyed(an, t)

    def bounds(self, res):
        xs = [p[1] for p in self.path]; ys = [p[2] for p in self.path]
        return skia.Rect.MakeLTRB(min(xs) - self.L, min(ys) - self.L, max(xs) + self.L, max(ys) + self.L)

    def cues(self):
        out = []
        if self.sfx:
            for a_, b_ in zip(self.path, self.path[1:]):
                if (a_[1], a_[2]) != (b_[1], b_[2]) and a_[0] > 0.05:
                    out.append(("roll", a_[0], 0.4, {"dur": b_[0] - a_[0]}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, ang = self.pos(t)
        L = self.L
        W_ = L * 0.44
        c.save(); c.translate(x, y); c.rotate(ang)
        body = skia.Rect.MakeXYWH(-L / 2, -W_ / 2, L, W_)
        c.drawRRect(skia.RRect.MakeRectXY(body.makeOffset(L * 0.05, L * 0.04), L * 0.12, L * 0.12), paint(SH, 0.45 * a, blur=L * 0.03))
        for sx in (-0.32, 0.30):                      # tyres just showing past the body
            for sy in (-1, 1):
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(L * sx - L * 0.08, sy * W_ * 0.5 - W_ * 0.07 - (0 if sy < 0 else -W_ * 0.0),
                                                                     L * 0.16, W_ * 0.14), 12, 12), paint(RUBBER, a))
        c.drawRRect(skia.RRect.MakeRectXY(body, L * 0.12, L * 0.12), paint(self.rgb, a))
        c.drawRRect(skia.RRect.MakeRectXY(body, L * 0.12, L * 0.12),
                    _vgrad(0, -W_ / 2, 0, W_ / 2, [(0, 0, 0, 0.25), (255, 255, 255, 0.20), (255, 255, 255, 0.05), (0, 0, 0, 0.30)],
                           [0.0, 0.35, 0.6, 1.0], a))
        glass = (44, 52, 64)
        ws = skia.Path()                              # windshield (front = +x)
        ws.moveTo(L * 0.14, -W_ * 0.40); ws.lineTo(L * 0.26, -W_ * 0.34); ws.lineTo(L * 0.26, W_ * 0.34); ws.lineTo(L * 0.14, W_ * 0.40)
        ws.close(); c.drawPath(ws, paint(glass, a))
        rw = skia.Path()
        rw.moveTo(-L * 0.24, -W_ * 0.38); rw.lineTo(-L * 0.32, -W_ * 0.33); rw.lineTo(-L * 0.32, W_ * 0.33); rw.lineTo(-L * 0.24, W_ * 0.38)
        rw.close(); c.drawPath(rw, paint(glass, a))
        roof = skia.Rect.MakeLTRB(-L * 0.24, -W_ * 0.40, L * 0.14, W_ * 0.40)
        c.drawRRect(skia.RRect.MakeRectXY(roof, L * 0.04, L * 0.04), paint(_shade(self.rgb, 1.08), a))
        c.drawRRect(skia.RRect.MakeRectXY(roof, L * 0.04, L * 0.04), paint(_shade(self.rgb, 0.8), a, stroke=6))
        for sy in (-1, 1):                            # side glass and mirrors
            c.drawRect(skia.Rect.MakeLTRB(-L * 0.22, sy * W_ * 0.44 - W_ * 0.03, L * 0.12, sy * W_ * 0.44 + W_ * 0.03), paint(glass, 0.8 * a))
            c.drawOval(skia.Rect.MakeXYWH(L * 0.13, sy * W_ * 0.55 - W_ * 0.05, L * 0.05, W_ * 0.10), paint(_shade(self.rgb, 0.85), a))
            c.drawOval(skia.Rect.MakeXYWH(L * 0.43, sy * W_ * 0.34 - W_ * 0.06, L * 0.05, W_ * 0.12), paint((236, 234, 222), 0.9 * a))
            c.drawOval(skia.Rect.MakeXYWH(-L * 0.49, sy * W_ * 0.34 - W_ * 0.06, L * 0.04, W_ * 0.12), paint((150, 40, 34), 0.9 * a))
        c.drawLine(L * 0.30, -W_ * 0.30, L * 0.45, -W_ * 0.26, paint(_shade(self.rgb, 0.85), a, stroke=5))
        c.drawLine(L * 0.30, W_ * 0.30, L * 0.45, W_ * 0.26, paint(_shade(self.rgb, 0.85), a, stroke=5))
        c.restore()


# ====================================================================== the scaffold's boards and marks (from L044, restyled)
class PayoffBoard(Item):
    """The U cardboard panel's payoff: three lines written on in marker one by one as the chapter closes; the third in safety
    orange, underlined. (x, y) = the panel's centre. PayoffBoard(x, y, t_in, kicker, line, accent)"""
    z = 60

    def __init__(self, x, y, t_in, kicker, line, accent, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.kicker, self.line, self.accent = x, y, kicker, line, accent

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - PLATE_W, self.y - PLATE_H, PLATE_W * 2, PLATE_H * 2)

    def cues(self):
        return [("marker", self.t_in + 0.35 * i, 0.3, {}) for i in range(3)] if self.sfx else []

    def _rows(self, res):
        wmax = PLATE_W - 420
        s0 = min(120, kit.fit(res, self.kicker, wmax, "condb", 0.05))
        s1 = min(190, kit.fit(res, self.line, wmax, "hand", 0.02))
        s2 = min(190, kit.fit(res, self.accent, wmax, "hand", 0.02))
        y0 = self.y - 80
        return [(self.kicker, s0, "condb", MUTE, y0 - 360), (self.line, s1, "hand", INK, y0 + 40),
                (self.accent, s2, "hand", ACC_DK, y0 + 400)]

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
            w = kit.text_width(res, s, size, font, 0.02)
            draw_text(c, res, s[:n], self.x - w / 2, y, size, font, rgb, a, 0.02, "left")
            if i == 2 and u >= 1:
                v = ease_out_cubic(ramp(t, self.t_in + 0.35 * i + 0.45, 0.4))
                pm = paint(ACC, a, stroke=18); pm.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawLine(self.x - w / 2, y + 44, self.x - w / 2 + w * v, y + 50, pm)


class NumeralLit(Item):
    """A J panel's numeral is sprayed SAFETY ORANGE as its chapter starts (a mist, a ring). (x, y) = the panel's centre."""
    z = 64

    def __init__(self, x, y, t_in, numeral, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.numeral = x, y, numeral

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - PLATE_W, self.y - PLATE_H, PLATE_W * 2, PLATE_H * 2)

    def cues(self):
        return [("spray", self.t_in, 0.45, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - PLATE_W / 2, self.y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
        w = kit.text_width(res, self.numeral, 600, "display", 0.0)
        c.drawRect(skia.Rect.MakeXYWH(R.left() + 180, self.y - 240, w + 100, 620), paint(ACC, 0.12 * a, blur=60))
        draw_text(c, res, self.numeral, R.left() + 230, self.y + 300, 600, "display", ACC, a, 0.0, "left")
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            c.drawRect(R.makeOutset(60 + 160 * (1 - fl), 60 + 160 * (1 - fl)), paint(ACC, 0.55 * fl, stroke=22))


class Inlay(kit.Txt):
    """Type on the concrete. Before lit_t it shows as a faint ghost when ghost=True, else hidden. y is the baseline.
    Use ghost=True only for labels WITHOUT figures."""

    def __init__(self, text, x, y, size, t_in, lit_t=None, rgb=INK, font="head", ghost=False, **k):
        k.setdefault("track", 0.03)
        super().__init__(text, x, y, size, t_in, rgb=rgb, font=font, **k)
        self.lit_t, self.lit_rgb, self.ghost = lit_t, rgb, ghost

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


class RecCard(Item):
    """A typed RECREATION card (Old Standard TT) quoting only real words: a header, the lines, a footer; hi = [(line index, t)]
    lays a pale orange marker band under a line at t. (x, y) = centre."""
    z = 39

    def __init__(self, x, y, w, h, t_in, lines, header="", footer="RECREATION · REAL WORDS", size=72, hi=(), rot=0.0, t_out=None,
                 z=None, sfx=True, align="center", header_size=68, footer_size=68):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.header, self.footer = x, y, w, h, list(lines), header, footer
        self.size, self.hi, self.rot, self.align, self.hs, self.fs = size, list(hi), rot, align, header_size, footer_size
        self.quote = True

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pencil", t, 0.3, {}) for (_i, t) in self.hi if self.sfx and t > 0.1]

    @staticmethod
    def need_h(n, size=72, header=True, hs=68, footer=True, fs=68):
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
        drop(c, R, 0.30 * a, 40, 18)
        c.drawRect(R, paint(PAPER, a))
        c.drawRect(R.makeInset(30, 30), paint((200, 196, 186), 0.6 * a, stroke=3))
        top = R.top()
        if self.header:
            draw_text(c, res, self.header, self.x, top + 60 + self.hs, self.hs, "condb", MUTE, a, 0.05, "center")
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
            draw_text(c, res, self.footer, self.x, R.bottom() - 50, self.fs, "condb", ACC_DK, a, 0.05, "center")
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
        return [("marker", self.t_in, 0.35, {})] if self.sfx else []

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
    y1 at x (x0/x1 are then the y values, y the x value)."""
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
        return [("marker", self.t_in, 0.35, {})] if self.sfx else []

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
    """A marker ring drawn on clockwise from 12 o'clock. Ring(x, y, r, t_in, width=12, rgb=ACC, ry=None)"""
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


class TickMark(Item):
    """An orange marker tick at t_in (two strokes): (x, y) = its lowest point, s = its height (answered questions)"""
    z = 62

    def __init__(self, x, y, s, t_in, width=18.0, rgb=ACC, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.wd, self.rgb = x, y, s, width, rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s, self.y - self.s * 1.5, self.s * 2.5, self.s * 2)

    def cues(self):
        return [("marker", self.t_in, 0.35, {})] if self.sfx else []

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
    """The caption mask: the plain floor over everything below `top` (a fraction of the frame height), soft edge."""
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
    """Lets an old station sink back into the floor: the plain floor drawn over a world rect at `strength`."""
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
    """A panel is struck: a soft flash over it, an orange frame that grows and fades, a small shake (sound "stamp")."""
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
    """The honesty line fixed in the FRAME (not the world): one line at the top right, about 23 px caps at 1080p, dark type on a
    soft white strip (inside the top 5 %, where no station content sits). From L(first) to the finale's start."""
    z = 97

    def __init__(self, text, t_in, t_out=None, size_frac=0.0330, base_frac=0.050, right_frac=0.968):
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
        c.drawRRect(skia.RRect.MakeRectXY(R, fs * 0.3, fs * 0.3), paint((252, 250, 244), 0.80 * a, blur=fs * 0.10))
        draw_text(c, res, self.text, W * self.rf, y, fs, "condb", INK, 0.92 * a, 0.05, "right")
        c.restore()


# ====================================================================== stage 2 (chapters II-III): objects that move and change
# (added at the END; chapter I draws exactly as before)
class _Faded(Item):
    """base for a drawn object that fades in at t_in (0.3 s) and can drop in from above-left (drop=world px)"""

    def __init__(self, t_in, t_out=None, z=None, sfx=False, drop=0.0):
        super().__init__(t_in, t_out, z, sfx)
        self.drop = drop

    def _begin(self, c, t, R):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return None
        off = (1 - ease_out_cubic(ramp(t, self.t_in, 0.35))) * self.drop
        c.saveLayerAlpha(R.makeOutset(300, 300).makeOffset(-off, -off), int(255 * clamp(a)))
        c.translate(-off, -off)
        return a


class FuelCan(_Faded):
    """A GENERIC red fuel can (a jerry can lying flat) seen from straight above: the X emboss, the triple handle, the spout and its
    cap; no brand, no label. (x, y) = centre, s = its length."""
    z = 38

    def __init__(self, x, y, s, t_in, rot=0.0, t_out=None, z=None, drop=0.0):
        super().__init__(t_in, t_out, z, False, drop)
        self.x, self.y, self.s, self.rot = x, y, s, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s, self.y - self.s, 2 * self.s, 2 * self.s)

    def draw(self, c, res, t):
        s = self.s
        c.save()
        if self._begin(c, t, self.bounds(res)) is None:
            c.restore(); return
        c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-s * 0.5, -s * 0.36, s, s * 0.72)
        red, red_dk = (186, 42, 34), (128, 26, 22)
        drop(c, R, 0.42, s * 0.10, s * 0.05, rr=s * 0.07)
        c.drawRRect(skia.RRect.MakeRectXY(R, s * 0.07, s * 0.07), paint(red, 1.0))
        c.drawRRect(skia.RRect.MakeRectXY(R, s * 0.07, s * 0.07),
                    _vgrad(R.left(), R.top(), R.left(), R.bottom(), [(255, 255, 255, 0.20), (0, 0, 0, 0.0), (0, 0, 0, 0.22)]))
        E = skia.Rect.MakeLTRB(R.left() + s * 0.10, R.top() + s * 0.16, R.right() - s * 0.06, R.bottom() - s * 0.07)
        c.drawRRect(skia.RRect.MakeRectXY(E, s * 0.04, s * 0.04), paint(red_dk, 0.55, stroke=s * 0.018))
        for (ax, ay, bx, by) in ((E.left(), E.top(), E.right(), E.bottom()), (E.left(), E.bottom(), E.right(), E.top())):
            c.drawLine(ax + s * 0.02, ay, bx - s * 0.02, by, paint(red_dk, 0.75, stroke=s * 0.045))
            c.drawLine(ax + s * 0.02, ay - s * 0.008, bx - s * 0.02, by - s * 0.008, paint((236, 110, 96), 0.45, stroke=s * 0.012))
        H = skia.Rect.MakeLTRB(R.left() + s * 0.10, R.top() - s * 0.02, R.left() + s * 0.62, R.top() + s * 0.13)
        c.drawRRect(skia.RRect.MakeRectXY(H, s * 0.03, s * 0.03), paint(red_dk, 1.0))
        for i in range(3):
            slot = skia.Rect.MakeXYWH(H.left() + s * 0.04 + i * s * 0.165, H.top() + s * 0.035, s * 0.12, s * 0.07)
            c.drawRRect(skia.RRect.MakeRectXY(slot, s * 0.02, s * 0.02), paint(SH, 0.75))
        c.drawRect(skia.Rect.MakeXYWH(R.right() - s * 0.20, R.top() - s * 0.08, s * 0.13, s * 0.14), paint((60, 60, 62), 1.0))
        c.drawCircle(R.right() - s * 0.135, R.top() - s * 0.04, s * 0.075, paint((36, 36, 38), 1.0))
        c.drawCircle(R.right() - s * 0.135, R.top() - s * 0.04, s * 0.04, paint((90, 90, 94), 1.0))
        c.restore(); c.restore()


class TireStack(_Faded):
    """A stack of tires from above (the top tire's tread and rim hole; the ones below peeking out). (x, y) = top tire centre."""
    z = 38

    def __init__(self, x, y, r, t_in, n=3, t_out=None, z=None, drop=0.0):
        super().__init__(t_in, t_out, z, False, drop)
        self.x, self.y, self.r, self.n = x, y, r, n

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 1.6, self.y - self.r * 1.6, self.r * 3.4, self.r * 3.4)

    def draw(self, c, res, t):
        c.save()
        if self._begin(c, t, self.bounds(res)) is None:
            c.restore(); return
        for i in range(self.n - 1, -1, -1):
            draw_tires(c, self.x + i * self.r * 0.10, self.y + i * self.r * 0.07, self.r)
        c.restore(); c.restore()


class PlateTag(_Faded):
    """A BLANK license-plate-sized aluminium tag (no letters, no numbers, no state): embossed border, four bolt slots and a small
    blank registration sticker in the license-and-taxes teal. (x, y) = centre, w = width (the tag is w x w/2)."""
    z = 38

    def __init__(self, x, y, w, t_in, rot=0.0, sticker=(20, 146, 156), t_out=None, z=None, drop=0.0):
        super().__init__(t_in, t_out, z, False, drop)
        self.x, self.y, self.w, self.rot, self.sticker = x, y, w, rot, sticker

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.w, 2 * self.w, 2 * self.w)

    def draw(self, c, res, t):
        w = self.w
        c.save()
        if self._begin(c, t, self.bounds(res)) is None:
            c.restore(); return
        c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-w / 2, -w / 4, w, w / 2)
        drop(c, R, 0.38, w * 0.05, w * 0.03, rr=w * 0.05)
        c.drawRRect(skia.RRect.MakeRectXY(R, w * 0.05, w * 0.05), paint((218, 222, 226), 1.0))
        c.drawRRect(skia.RRect.MakeRectXY(R, w * 0.05, w * 0.05),
                    _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.45), (0, 0, 0, 0.0), (0, 0, 0, 0.12)]))
        Bd = R.makeInset(w * 0.035, w * 0.035)
        c.drawRRect(skia.RRect.MakeRectXY(Bd, w * 0.035, w * 0.035), paint((150, 156, 162), 1.0, stroke=w * 0.012))
        c.drawRRect(skia.RRect.MakeRectXY(Bd.makeOffset(w * 0.004, w * 0.004), w * 0.035, w * 0.035),
                    paint((255, 255, 255), 0.6, stroke=w * 0.005))
        for sx in (-0.30, 0.30):
            for sy in (-0.16, 0.16):
                slot = skia.Rect.MakeXYWH(sx * w - w * 0.035, sy * w - w * 0.013, w * 0.07, w * 0.026)
                c.drawRRect(skia.RRect.MakeRectXY(slot, w * 0.013, w * 0.013), paint((70, 72, 76), 1.0))
        st = skia.Rect.MakeXYWH(R.right() - w * 0.19, R.top() + w * 0.06, w * 0.12, w * 0.09)
        c.drawRRect(skia.RRect.MakeRectXY(st, w * 0.01, w * 0.01), paint(self.sticker, 1.0))
        c.restore(); c.restore()


class Spike(Item):
    """A receipt spike seen from straight above: a heavy round base and the upright nail (its point and its long afternoon shadow).
    base=False draws only the point and its shadow (over receipts spiked on it). (x, y) = the nail."""
    z = 48

    def __init__(self, x, y, t_in, base=True, r=110, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.base, self.r = x, y, base, r

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 400, self.y - 400, 800, 800)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        if self.base:
            c.drawCircle(x + r * 0.25, y + r * 0.18, r * 1.04, paint(SH, 0.40 * a, blur=r * 0.12))
            c.drawCircle(x, y, r, paint((54, 56, 60), a))
            c.drawCircle(x, y, r, _rgrad(x - r * 0.3, y - r * 0.3, r * 1.2, [(255, 255, 255, 0.28), (0, 0, 0, 0.0)], None, a))
            c.drawCircle(x, y, r * 0.86, paint((96, 100, 106), a, stroke=r * 0.05))
        sp = paint(SH, 0.55 * a, stroke=9); sp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x, y, x + 150 * SH_DX, y + 150 * SH_DY, sp)
        c.drawCircle(x, y, 17, paint((150, 154, 160), a))
        c.drawCircle(x - 5, y - 5, 7, paint((240, 242, 246), a))


class GlowBox(Item):
    """A safety-orange marker box drawn round a block, with a soft glow that pulses once and stays (the part that differs most)."""
    z = 58

    def __init__(self, x0, y0, x1, y1, t_in, rgb=ACC, width=14, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.R = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        self.rgb, self.wd = rgb, width

    def bounds(self, res):
        return self.R.makeOutset(200, 200)

    def cues(self):
        return [("marker", self.t_in, 0.35, {})] if (self.sfx and self.t_in > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_out_cubic(ramp(t, self.t_in, 0.35))
        if a <= 0 or u <= 0:
            return
        pulse = 1.0 + 0.9 * (1 - ramp(t, self.t_in, 1.0)) ** 2
        g = paint(self.rgb, 0.30 * a * u * min(pulse, 1.6), stroke=self.wd * 3.2, blur=22)
        c.drawRect(self.R.makeOutset(10, 10), g)
        c.drawRect(self.R.makeOutset(10, 10), paint(self.rgb, a * u, stroke=self.wd))


class SmallTag(Item):
    """A small manila tag tied on with a string: an optional letter in an orange ring (the open question it answers) and lines
    lit at their times (lines=[(text, size, font, rgb, lit_t)]; lit_t None = with the tag). (x, y) = top-left. string_to=(x, y)
    ties the string to a point (a mirror); else it trails down."""
    z = 47

    def __init__(self, x, y, w, h, t_in, lines, letter=None, rot=0.0, string_to=None, t_out=None, z=None, sfx=True, pad=64):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.letter, self.rot, self.string_to, self.pad = \
            x, y, w, h, list(lines), letter, rot, string_to, pad

    def bounds(self, res):
        R = skia.Rect.MakeXYWH(self.x - 300, self.y - 300, self.w + 600, self.h + 600)
        if self.string_to:
            R.join(skia.Rect.MakeXYWH(self.string_to[0] - 50, self.string_to[1] - 50, 100, 100))
        return R

    def cues(self):
        return [("paper", self.t_in, 0.3, {})] if (self.sfx and self.t_in > 0.05) else []

    def _tx(self):
        return self.x + (120 if not self.letter else 360)

    def _rows(self, res):
        out = []
        y = self.y + self.pad * 0.6
        for (s, size, font, rgb, lt) in self.lines:
            size = min(size, kit.fit(res, s, self.x + self.w - 40 - self._tx(), font, 0.02))
            y += size * 1.22
            out.append((s, size, font, rgb, lt, y))
        return out

    def texts_for_check(self, res, t=None):
        return [(s, size, font, (self._tx() + kit.text_width(res, s, size, font, 0.02) / 2, yy))
                for (s, size, font, rgb, lt, yy) in self._rows(res) if t is None or lt is None or t >= lt]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        ex, ey = x + 56, y + h / 2
        sp = paint((236, 232, 220), a, stroke=9)
        pth = skia.Path(); pth.moveTo(ex, ey)
        if self.string_to:
            sx, sy = self.string_to
            pth.cubicTo(ex - 120, ey + 40, sx + 80, sy + 160, sx, sy)
        else:
            pth.cubicTo(ex - 60, ey + 120, ex + 60, y + h - 20, ex - 20, y + h + 90)
        c.drawPath(_off(pth, 10, 12), paint(SH, 0.25 * a, stroke=9, blur=4))
        c.drawPath(pth, sp)
        c.save(); c.translate(x, y); c.rotate(self.rot); c.translate(-x, -y)
        cut = min(90, h * 0.3)
        path = skia.Path()
        path.moveTo(x + cut, y); path.lineTo(x + w, y); path.lineTo(x + w, y + h); path.lineTo(x + cut, y + h)
        path.lineTo(x, y + h - cut); path.lineTo(x, y + cut); path.close()
        c.drawPath(_off(path, 30 * SH_DX, 30 * SH_DY), paint(SH, 0.30 * a, blur=14))
        c.drawPath(path, paint((232, 210, 158), a))
        c.drawPath(path, _vgrad(x, y, x + w, y + h, [(255, 255, 255, 0.15), (0, 0, 0, 0.0), (90, 70, 30, 0.10)], None, a))
        c.drawCircle(ex, ey, 34, paint((206, 184, 130), a))
        c.drawCircle(ex, ey, 17, paint((120, 116, 110), a))
        if self.letter:
            c.drawCircle(x + 225, y + h / 2, 92, paint(ACC, a, stroke=14))
            draw_text(c, res, self.letter, x + 225, y + h / 2 + 48, 136, "head", ACC, a, 0.0, "center")
        for (s, size, font, rgb, lt, yy) in self._rows(res):
            v = 1.0 if lt is None else ramp(t, lt, 0.18)
            if v > 0:
                draw_text(c, res, s, self._tx(), yy, size, font, rgb, a * v, 0.02, "left")
        c.restore()


class Marker(Item):
    """A short strip of floor tape laid upright (a marker on an axis), drawn on from y0 to y1. (x = its centre line)"""
    z = 40

    def __init__(self, x, y0, y1, t_in, rgb=ACC, w=40, dur=0.35, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y0, self.y1, self.rgb, self.w, self.dur = x, y0, y1, rgb, w, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 200, min(self.y0, self.y1) - 200, self.x + 200, max(self.y0, self.y1) + 200)

    def bar_rect(self, t=None):
        return skia.Rect.MakeLTRB(self.x - self.w / 2, min(self.y0, self.y1), self.x + self.w / 2, max(self.y0, self.y1))

    def cues(self):
        return [("tape", self.t_in, 0.35, {"dur": self.dur})] if (self.sfx and self.t_in > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        if a <= 0 or u <= 0:
            return
        yb = self.y0 + (self.y1 - self.y0) * u
        R = skia.Rect.MakeLTRB(self.x - self.w / 2, min(self.y0, yb), self.x + self.w / 2, max(self.y0, yb))
        c.drawRect(R.makeOffset(6, 8), paint(SH, 0.25 * a, blur=5))
        c.drawRect(R, paint(self.rgb, a))
        c.drawRect(R, _vgrad(R.left(), 0, R.right(), 0, [(255, 255, 255, 0.25), (255, 255, 255, 0.0), (0, 0, 0, 0.12)], None, a))


class PeelTape(Tape):
    """A strip of floor tape (laid from t_in, 0 .. v1) that is PEELED OFF from the right at t_peel, its curled end lifting, until
    nothing is left: what lies under it shows (II re-lays the hook's orange tape as the six parts' colours)."""
    z = 35

    def __init__(self, x0, y, h, ppu, v1, rgb, t_in, t_peel, dur=0.7, seg=100.0, t_out=None, z=None, sfx=True):
        super().__init__(x0, y, h, ppu, [dict(v0=0.0, v1=v1, rgb=rgb)], t_in, unroll=[(t_in, v1)], seg=seg, t_out=t_out, z=z, sfx=sfx,
                         roll=False)
        self.t_peel, self.dur, self.rgb = t_peel, dur, rgb

    def visible(self, t):
        return self.t_in - 0.01 <= t < self.t_peel + self.dur + 0.1

    def cues(self):
        return [("tape", self.t_peel, 0.45, {"dur": self.dur})] if (self.sfx and self.t_peel > 0.05) else []

    def bar_rect(self, t=None):
        u = 0.0 if t is None else ease_in_out(ramp(t, self.t_peel, self.dur))
        return skia.Rect.MakeLTRB(self.x0, self.y - self.h / 2, self.x0 + (self.x_at(self.vmax) - self.x0) * (1 - u), self.y + self.h / 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        u = ease_in_out(ramp(t, self.t_peel, self.dur))
        if a <= 0 or u >= 1:
            return
        y0, y1 = self.y - self.h / 2, self.y + self.h / 2
        xa, xb = self.x0, self.x_at(self.vmax)
        xe = xb - (xb - xa) * u
        if xe > xa + 1:
            self._solid(c, skia.Rect.MakeLTRB(xa, y0, xe, y1), self.rgb, a, 0.0)
        if 0 < u < 1:                                                 # the lifted end, curling up
            cl = skia.Rect.MakeLTRB(xe - 10, y0 - 22, xe + 70, y1 + 22)
            c.drawRect(cl.makeOffset(18, 16), paint(SH, 0.3 * a, blur=10))
            c.drawRect(cl, paint(_shade(self.rgb, 1.12), a))


# ====================================================================== stage 3 (chapters IV-V): more objects that move and change
# (added at the END; chapters I-III draw exactly as before)
class TileGrid(Item):
    """A square grid of floor-tape tiles, 1 tile = 1 % (chalk-line squares laid out from t_in), painted in by category in reading
    order (left -> right, top -> bottom). A category that ends part-way through a tile fills only that share of it (the tile is
    split), so the grid is true to the figures. parts=[dict(n=share in tiles, rgb, t=paint start, dur=sweep, hi_t=None)]: hi_t
    draws an orange outline round that category's tiles. (x, y) = top-left; cell = tile side; gap between tiles."""
    z = 34

    def __init__(self, x, y, cell, gap, t_in, parts, cols=10, rows=10, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cell, self.gap, self.cols, self.rows = x, y, cell, gap, cols, rows
        self.parts = [dict(p) for p in parts]

    def box(self):
        return (self.x, self.y, self.x + self.cols * self.cell + (self.cols - 1) * self.gap,
                self.y + self.rows * self.cell + (self.rows - 1) * self.gap)

    def bounds(self, res):
        x0, y0, x1, y1 = self.box()
        return skia.Rect.MakeLTRB(x0 - 200, y0 - 200, x1 + 200, y1 + 200)

    def cell_rect(self, k):
        r, q = divmod(k, self.cols)
        x = self.x + q * (self.cell + self.gap)
        y = self.y + r * (self.cell + self.gap)
        return skia.Rect.MakeXYWH(x, y, self.cell, self.cell)

    def cues(self):
        return [("tape", p["t"], 0.35, {"dur": p.get("dur", 0.6)}) for p in self.parts if self.sfx and p.get("t") and p["t"] > 0.05]

    def spans(self):
        out, a = [], 0.0
        for p in self.parts:
            out.append((a, a + p["n"], p))
            a += p["n"]
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        n = self.cols * self.rows
        chalk = paint((236, 232, 222), 0.75 * a, stroke=5)
        for k in range(n):
            R = self.cell_rect(k)
            c.drawRect(R, paint((150, 146, 138), 0.10 * a))
            c.drawRect(R.makeInset(3, 3), chalk)
        for (s0, s1, p) in self.spans():
            u = ease_in_out(ramp(t, p["t"], p.get("dur", 0.6))) if p.get("t") is not None else 0.0
            if u <= 0:
                continue
            e = s0 + (s1 - s0) * u                                      # painted up to here (in tiles)
            rgb = p["rgb"]
            for k in range(int(math.floor(s0)), int(math.ceil(e))):
                f0, f1 = max(s0, k) - k, min(e, k + 1) - k
                if f1 <= f0 + 1e-6 or k >= n:
                    continue
                R = self.cell_rect(k)
                Q = skia.Rect.MakeLTRB(R.left() + R.width() * f0, R.top(), R.left() + R.width() * f1, R.bottom())
                c.drawRect(Q.makeOffset(4, 5), paint(SH, 0.20 * a, blur=4))
                c.drawRect(Q, paint(rgb, a))
                c.drawRect(Q, _vgrad(0, Q.top(), 0, Q.bottom(), [(255, 255, 255, 0.20), (255, 255, 255, 0.0), (0, 0, 0, 0.10)], None, a))
            hi = p.get("hi_t")
            if hi is not None and t >= hi:
                v = ramp(t, hi, 0.35)
                pulse = 1.0 + 0.8 * (1 - ramp(t, hi, 1.0)) ** 2
                for k in range(int(math.floor(s0)), int(math.ceil(s1))):
                    if k < n:
                        R = self.cell_rect(k).makeOutset(self.gap * 0.5, self.gap * 0.5)
                        c.drawRect(R, paint(ACC, 0.9 * a * v, stroke=7 * min(pulse, 1.5)))


class SteelRule(Item):
    """A steel rule lying on the concrete: a SECOND, different axis (no case, grey steel, black ticks), printed in dollars.
    (x0, y) = its $0 point on the centre line; it is slid into place from the left at t_in. SteelRule(x0, y, ppu, vmax, t_in,
    major, minor, label=lambda v: '$2,000', h=96, size=64)"""
    z = 30

    def __init__(self, x0, y, ppu, vmax, t_in, major=1000, minor=500, label=None, h=96, size=64, t_out=None, z=None, sfx=True,
                 lead=110, tail=150):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.ppu, self.vmax, self.major, self.minor, self.h, self.size = x0, y, ppu, vmax, major, minor, h, size
        self.label = label or (lambda v: f"${v:,.0f}")
        self.lead, self.tail = lead, tail

    def x_at(self, v):
        return self.x0 + v * self.ppu

    def rect(self):
        return skia.Rect.MakeLTRB(self.x0 - self.lead, self.y - self.h / 2, self.x_at(self.vmax) + self.tail, self.y + self.h / 2)

    def bounds(self, res):
        return self.rect().makeOutset(300, 300)

    def cues(self):
        return [("slide", self.t_in, 0.35, {})] if (self.sfx and self.t_in > 0.05) else []

    def texts_for_check(self, res, t=None):
        out = []
        v = 0
        while v <= self.vmax + 1e-6:
            s = self.label(v)
            out.append((s, self.size, "condb", (self.x_at(v) + 14 + kit.text_width(res, s, self.size, "condb", 0.0) / 2,
                                                self.y + self.size * 0.36 + self.h * 0.10)))
            v += self.major
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        off = (1 - ease_out_cubic(ramp(t, self.t_in, 0.45))) * -220
        c.save(); c.translate(off, 0)
        R = self.rect()
        c.drawRect(R.makeOffset(12, 14), paint(SH, 0.32 * a, blur=9))
        c.drawRect(R, paint((176, 182, 188), a))
        c.drawRect(R, _vgrad(0, R.top(), 0, R.bottom(), [(255, 255, 255, 0.45), (255, 255, 255, 0.05), (60, 66, 72, 0.25)], None, a))
        c.drawRect(R, paint((96, 102, 108), 0.9 * a, stroke=4))
        c.drawCircle(R.left() + self.lead * 0.45, self.y, self.h * 0.16, paint((70, 74, 80), a))
        tp = paint(INK, 0.9 * a, stroke=4)
        v = 0.0
        while v <= self.vmax + 1e-6:
            xx = self.x_at(v)
            big = abs((v / self.major) - round(v / self.major)) < 1e-6
            c.drawLine(xx, R.top(), xx, R.top() + (self.h * 0.50 if big else self.h * 0.26), tp)
            if big:
                draw_text(c, res, self.label(v), xx + 14, self.y + self.size * 0.36 + self.h * 0.10, self.size, "condb", INK, a, 0.0, "left")
            v += self.minor
        c.restore()


class StackTape(Tape):
    """Floor tape laid as a STACK of parts whose lengths can change over time: parts=[dict(rgb, keys=[(t, length)], style=)]
    (a part that grows pushes the later ones along: the repair block growing in V). unroll=[(t, v)] = how far the stack is
    unrolled (never past its current total). Joints every seg dollars from $0, as Tape."""
    z = 34

    def __init__(self, x0, y, h, ppu, parts, t_in, unroll, seg=100.0, t_out=None, z=None, sfx=True, roll=True, lift=0.6):
        self.kparts = [dict(p) for p in parts]
        flat, v = [], 0.0
        for p in self.kparts:
            L_ = max(k[1] for k in p["keys"])
            flat.append(dict(v0=v, v1=v + L_, rgb=p["rgb"]))
            v += L_
        super().__init__(x0, y, h, ppu, flat, t_in, unroll, seg, t_out, z, sfx, roll, lift)

    def spans(self, t):
        out, v = [], 0.0
        for p in self.kparts:
            L_ = _keyed(p["keys"], t)
            d = dict(v0=v, v1=v + L_, rgb=p["rgb"])
            if p.get("style"):
                d["style"] = p["style"]
            out.append(d)
            v += L_
        return out

    def total(self, t):
        return sum(_keyed(p["keys"], t) for p in self.kparts)

    def value(self, t):
        return min(_keyed(self.unroll, t), self.total(t))

    def bar_rect(self, t=None):
        v = self.total(1e9) if t is None else self.value(t)
        return skia.Rect.MakeLTRB(self.x0, self.y - self.h / 2, self.x_at(v), self.y + self.h / 2)

    def part_x(self, i, t):
        s = self.spans(t)[i]
        return self.x_at(s["v0"]), self.x_at(s["v1"])

    def cues(self):
        out = super().cues()
        if self.sfx:
            for p in self.kparts:
                for (t0, v0), (t1, v1) in zip(p["keys"], p["keys"][1:]):
                    if v1 > v0 + 1e-6 and t0 > 0.05:
                        out.append(("tape", t0, 0.40, {"dur": max(0.2, t1 - t0)}))
        return out

    def draw(self, c, res, t):
        keep = self.parts
        self.parts = self.spans(t)
        try:
            super().draw(c, res, t)
        finally:
            self.parts = keep


class FormulaStrip(Item):
    """A formula in black marker on a strip of masking tape: runs=[(text, scale, dy)] written left to right on one baseline
    (scale < 1 with dy < 0 raises a run: an exponent). (x, y) = baseline start. The strip and the writing appear at t_in."""
    z = 52

    def __init__(self, runs, x, y, size, t_in, font="hand", rgb=INK, rot=0.0, pad=44, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.runs, self.x, self.y, self.size, self.font, self.rgb, self.rot, self.pad = list(runs), x, y, size, font, rgb, rot, pad

    def _layout(self, res):
        out, xx = [], self.x
        for (s, k, dy) in self.runs:
            sz = self.size * k
            w = kit.text_width(res, s, sz, self.font, 0.02)
            out.append((s, sz, xx, self.y + dy, w))
            xx += w + self.size * 0.30
        return out, xx - self.size * 0.30

    def width(self, res):
        return self._layout(res)[1] - self.x

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - self.size * 2, self.width(res) + 600, self.size * 3)

    def texts_for_check(self, res, t=None):
        lay, _x1 = self._layout(res)
        return [(s, sz, self.font, (xx + w / 2, yy)) for (s, sz, xx, yy, w) in lay]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        lay, x1 = self._layout(res)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        R = skia.Rect.MakeLTRB(self.x - self.pad, self.y - self.size * 1.10, x1 + self.pad, self.y + self.size * 0.38)
        path = skia.Path()
        path.moveTo(R.left(), R.top()); path.lineTo(R.right(), R.top())
        for i in range(7):
            path.lineTo(R.right() + (10 if i % 2 else -6), R.top() + R.height() * i / 6)
        path.lineTo(R.left(), R.bottom())
        for i in range(6, -1, -1):
            path.lineTo(R.left() + (-10 if i % 2 else 6), R.top() + R.height() * i / 6)
        path.close()
        c.drawPath(_off(path, 8, 10), paint(SH, 0.16 * a, blur=6))
        c.drawPath(path, paint(MASK, 0.96 * a))
        c.drawPath(path, _vgrad(0, R.top(), 0, R.bottom(), [(255, 255, 255, 0.25), (0, 0, 0, 0.0), (120, 100, 60, 0.12)], None, a))
        v = ramp(t, self.t_in + 0.1, 0.25)
        for (s, sz, xx, yy, w) in lay:
            draw_text(c, res, s, xx, yy, sz, self.font, self.rgb, a * v, 0.02, "left")
        c.restore()


class DashBlock(Item):
    """A DASHED safety-orange block (a possible amount that has no figure) with a marker label inside; it can move along
    path=[(t, x, y)] (its top-left corner; eased). bar_rect(t) for the clearance check."""
    z = 56

    def __init__(self, w, h, t_in, path, label="", size=66, rgb=ACC, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.w, self.h, self.path, self.label, self.size, self.rgb = w, h, path, label, size, rgb

    def pos(self, t):
        return _keyed([(p[0], p[1]) for p in self.path], t), _keyed([(p[0], p[2]) for p in self.path], t)

    def bar_rect(self, t=None):
        x, y = self.pos(self.t_in if t is None else t)
        return skia.Rect.MakeXYWH(x, y, self.w, self.h)

    def bounds(self, res):
        xs = [p[1] for p in self.path]; ys = [p[2] for p in self.path]
        return skia.Rect.MakeLTRB(min(xs) - 200, min(ys) - 200, max(xs) + self.w + 200, max(ys) + self.h + 200)

    def cues(self):
        out = [("marker", self.t_in, 0.35, {})] if (self.sfx and self.t_in > 0.05) else []
        if self.sfx:
            for a_, b_ in zip(self.path, self.path[1:]):
                if (a_[1], a_[2]) != (b_[1], b_[2]) and a_[0] > 0.05:
                    out.append(("tape", a_[0], 0.35, {"dur": b_[0] - a_[0]}))
        return out

    def texts_for_check(self, res, t=None):
        if not self.label:
            return []
        x, y = self.pos(self.t_in if t is None else t)
        return [(self.label, self.size, "hand", (x + self.w / 2, y + self.h / 2 + self.size * 0.35))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y = self.pos(t)
        R = skia.Rect.MakeXYWH(x, y, self.w, self.h)
        c.drawRect(R, paint(self.rgb, 0.16 * a))
        dp = paint(self.rgb, a, stroke=10)
        dp.setPathEffect(skia.DashPathEffect.Make([40, 24], 0))
        c.drawRect(R.makeInset(5, 5), dp)
        if self.label:
            draw_text(c, res, self.label, x + self.w / 2, y + self.h / 2 + self.size * 0.35, self.size, "hand", ACC_DK, a, 0.02, "center")
