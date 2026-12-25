"""L027_mcdonalds: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE SITE MODEL. An architect's model of an imaginary town, seen from straight above, on a dark worktable in
a dark studio under one daylight lamp (the spotlight): a basswood base, grey-card roads with white dashed centre lines,
cork and flocked-grass parcels, lichen trees, small white generic restaurant models (a flat roof with rooftop units, a
drive-thru lane, parking stalls with tiny cars, a plain round pole sign: no logo, no trade dress), a highway along the
top. The story is told on LOTS: plain white FOAM-BOARD site plates (3800 x 1760) set into the model, each with a cut
edge, a faint pencil setback line, four steel pins and a small lot tag (1A ... 6F). One ROW of six lots per chapter
(odd chapters left -> right, even ones right -> left). ONE ROAD runs under every row and turns at the ends: the route
through the whole film. Behind the camera its fibre-optic centre studs glow TEAL (the travelled route is lit; nothing to
key by hand: SiteModel.lit_s samples the camera path), and a small white model van leads the camera while it glides.
At the end of a row a black ACRYLIC PLATE carries the chapter's payoff, LASER-ENGRAVED at the chapter's end
(LabelMark); at the start of the next row a plate carries the next chapter's numeral, title and dates (LabelLit: the
numeral turns teal as the chapter starts). Dark graphite type on the foam board; ONE accent: TEAL ACRYLIC (rent, the
land McDonald's holds, the key figure of a line, rings, marks, arrows, the lit route).
The units: ONE BLOCK = $1 BILLION (model massing blocks in cabinet view; the material codes the money: TEAL ACRYLIC =
rent, BASSWOOD = royalties, WHITE FOAM = sales at the restaurants McDonald's runs, GREY CARD = other, PLAIN FOAM =
sales at all restaurants); ONE MODEL = 1% OF THE RESTAURANTS (tiny restaurant models: basswood = franchised, white =
run by McDonald's); ONE FIGURE = 100,000 PEOPLE (architect's scale figures); planned for chapter V: ONE PARKING SPACE =
$10,000 OF SALES.

Written for L027 (stage 1):
    ply_tex / foam_tex / flock_tex / cork_tex / card_tex / table_tex   tileable textures (deterministic, built once a
                  process; tiled with drawImageRect, no shaders)
    draw_tree, draw_car, draw_van, draw_restaurant (top-down town models), draw_block (a massing block in cabinet
                  view: material 'teal' / 'wood' / 'white' / 'grey' / 'foam' / 'ghost' / 'dim'), draw_shop (a tiny
                  restaurant model in cabinet view), draw_figure (a scale figure)
    SiteModel     the board: the table, the model base, the highway, the town (fillers between lots: restaurant
                  parcels, cross streets, parks, offices, gravel lots), the ROAD (the route: grey card, kerbs, dashed
                  centre line, fibre-optic studs lit teal behind the camera, the lead van), the LOTS, the PLATES (J:
                  numeral / title / sub; U: blank until LabelMark), the title block (legend). Far away it is drawn
                  from a cached image (engine.Cached logic), close up live. base(c, res, rect, t) redraws the plain
                  board inside a world rect (caption mask, veils). lit_s(t), point(s), road_y(ch)
    BoardBand     the caption mask: the plain board over the bottom of the frame
    Veil          lets an old cluster sink back into its lot (the plain board drawn over a world rect at `strength`)
    Flash         a laser flash on a plate: a teal ring and a small shake (sound "stamp")
    LabelMark     the chapter's payoff laser-engraved into its U plate (kicker, line, accent line) at t_in
    LabelLit      a J plate's numeral turns teal and its LED lights (the next chapter starts)
    BlockTower    a stack of massing blocks (n may end on a fraction): chalk outlines from t_in, blocks drop in from
                  fill_t; top_xy(), width()
    BlockField    a grid of massing blocks in cabinet view (rows recede up-right): rise_t sets them down, lifts=[(t,
                  lo, hi, style)] lift / restyle ranges (style 'lift' = raised with a teal outline, 'dim')
    BlockWall     a wall of massing blocks stacked in rows from the bottom-left (every block countable): set down row
                  by row from rise_t; lits=[(t, lo, hi, style)] restyle ranges, a block may be split between styles
                  ('lit:<material>' = pulled forward with a teal outline; 'dim'); cell(i), top_y(), right_x() (1F)
    ShopGrid      a grid of tiny restaurant models (ONE MODEL = 1% OF RESTAURANTS): fills=[(t, lo, hi, style, dur)]
    FigureRow     a row of scale figures (ONE FIGURE = 100,000 PEOPLE): n may end on a fraction; stand_t
    SitePlate     a small restaurant model on a site plate (material 'teal' = McDonald's land, 'wood' = own site)
    Parcel        a strip of land for an amount on one scale (a thin slab that grows from the left)
    PaperTable    a sheet of paper with a typeset table (a RECREATION of a filing's figures): rows highlighted in turn
    Ticket        a teal ticket (a tease) that drops in
    Mount, Tape   a white photo mount with a shadow under a Print (z below it); masking tape over its corners
Copied from films/L026_rent_vs_buy/items.py (via L025 / L024), recoloured through the constants below:
    Rule, Arrow, Bracket, Marker, LitTxt, Ring, Loop, Ping, Check.
All in world px, all with t_in / t_out and bounds(). Later stages: add new reusable items HERE (with a line in this
docstring), not in a chapter module.
"""
import math
import pathlib

import numpy as np
import skia
from engine import (SAMPLING, Item, clamp, color, draw_text, ease_in_out, ease_out_back, ease_out_cubic, paint,
                    partial_path, ramp, text_width)

import kit

HERE = pathlib.Path(__file__).resolve().parent

# ---------------------------------------------------------------- colours (the site model under a daylight lamp)
TABLE = (27, 28, 31)               # the dark worktable round the model (the end screen's right side)
PLY = (206, 184, 148)              # the model's basswood base
PLY_DK = (168, 146, 112)
FOAM = (241, 240, 235)             # a lot: white foam board
FOAM_DK = (214, 212, 205)
FOAM_EDGE = (226, 224, 216)
CARD = (100, 102, 106)             # roads: grey card
CARD_LT = (168, 168, 164)          # pavements, gravel
FLOCK = (104, 126, 78)             # flocked grass
CORK = (166, 126, 88)
LICHEN = (82, 116, 62)
LICHEN_HI = (132, 164, 96)
LICHEN_DK = (46, 72, 40)
PLATE = (24, 26, 30)               # a title plate: black acrylic
PLATE_HI = (70, 74, 80)
PLATE_INK = (232, 233, 230)        # engraved type on a plate
PLATE_MUTE = (150, 155, 160)
TEAL = (0, 166, 156)               # THE accent: teal acrylic (fills, rings, marks, the lit route)
TEAL_DEEP = (0, 112, 106)          # teal as TYPE on foam board
TEAL_HI = (128, 238, 226)
TEAL_DK = (0, 96, 90)
WOOD = (212, 172, 114)             # basswood blocks / models (royalties, franchisees)
WOOD_HI = (234, 202, 150)
WOOD_DK = (164, 124, 74)
WOOD_INK = (150, 104, 44)          # basswood as TYPE on foam board
WHITE = (246, 246, 242)            # white foam blocks / models (McDonald's own restaurants)
WHITE_DK = (200, 200, 194)
GREY = (150, 153, 158)             # grey card blocks (other)
INK = (34, 38, 44)                 # graphite type on foam
MUTE = (108, 112, 118)             # notes, sources, small labels
GHOST = (192, 194, 192)            # chalk / pencil skeletons, unlit things (on foam)
DIMTXT = (198, 199, 197)           # LitTxt's unlit colour on foam
PAPER = (249, 247, 241)
PAPER_INK = (30, 32, 36)
TAPE = (226, 214, 176)
STEEL = (196, 200, 206)
CAR_RGB = ((176, 64, 52), (60, 82, 124), (210, 210, 206), (74, 78, 84), (150, 120, 62), (112, 128, 140))

# ---------------------------------------------------------------- geometry (world px; 4K px at zoom 1)
ZONE_W, ZONE_H = 3800, 1760        # a lot (its content box 3600 x 1600 sits inside it)
CX, RY = 5400.0, 2700.0            # lot pitch along a row, row pitch (chapter to chapter)
NCOL, NROW = 6, 6                  # six lots a row, six rows (chapters)
LABEL_W, LABEL_H = 3400, 1500      # a title plate (U payoff / J title)
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the two plate columns (J1 / U2 / J3 / U4 / J5 / U6 left; U1 / J2 / ... right)
ROAD_DY = 1230.0                   # the road's centre below a row's centre
ROAD_W = 400.0
WALK = (ZONE_H / 2 + 10, ROAD_DY - ROAD_W / 2)     # the pavement strip between the lots and the road
CORNER_DX = 2300.0                 # the corner roads' x beyond the plate columns
CORNER_R = 420.0
HWY_Y = -3050.0                    # the highway's centre (above row 1)
HWY_W = 900.0
STUD = 250.0                       # fibre-optic stud pitch along the route
_TEX = {}


def _rgba_img(arr):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()


def _periodic_noise(n, sigma, seed):
    """Smooth tileable noise (n x n), unit variance (from L022 / L024 / L025 / L026)."""
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((n, n)))
    k = np.fft.fftfreq(n)
    kx, ky = np.meshgrid(k, k)
    f *= np.exp(-(kx ** 2 + ky ** 2) * (2 * math.pi * sigma) ** 2 / 2)
    out = np.real(np.fft.ifft2(f))
    return (out - out.mean()) / (out.std() + 1e-9)


def _tile(c, img, rect, tile, p, off=(0.0, 0.0)):
    """Tile an image over a world rect with drawImageRect (no shader: fast at every zoom; mipmapped)."""
    n = img.width()
    src = skia.Rect.MakeLTRB(0, 0, n, n)
    ox, oy = off
    x0 = math.floor((rect.left() - ox) / tile) * tile + ox
    y0 = math.floor((rect.top() - oy) / tile) * tile + oy
    c.save(); c.clipRect(rect, skia.ClipOp.kIntersect, True)
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, src, skia.Rect.MakeXYWH(x, y, tile + 0.6, tile + 0.6), SAMPLING, p,
                            skia.Canvas.kStrict_SrcRectConstraint)
            x += tile
        y += tile
    c.restore()


def _hash(i):
    return (math.sin(i * 12.9898 + 78.233) * 43758.5453) % 1.0


def _mix(a, b, u):
    return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))


def _shade(rgb, k):
    return tuple(int(clamp(v * k, 0, 255)) for v in rgb)


def _arr_img(base, v, n):
    arr = np.clip(np.array(base, np.float32)[None, None, :] * v[..., None], 0, 255).astype(np.uint8)
    return _rgba_img(np.dstack([arr, np.full((n, n), 255, np.uint8)]))


# ---------------------------------------------------------------- textures

def _aniso_noise(n, sx, sy, seed):
    """Tileable noise smooth over sx px along x and sy px along y (unit variance): wood grain when sx >> sy."""
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((n, n)))
    k = np.fft.fftfreq(n)
    kx, ky = np.meshgrid(k, k)
    f *= np.exp(-((kx * 2 * math.pi * sx) ** 2 + (ky * 2 * math.pi * sy) ** 2) / 2)
    out = np.real(np.fft.ifft2(f))
    return (out - out.mean()) / (out.std() + 1e-9)


def ply_tex():
    """1024 px tile of the model's basswood base: pale, a fine straight grain running along x (long streaks, smooth
    along the grain, fine across it), a few darker growth lines that wander a little, a soft mottle."""
    if "ply" not in _TEX:
        n = 1024
        fine = _aniso_noise(n, 60.0, 0.9, 11)
        mid = _aniso_noise(n, 140.0, 4.0, 12)
        warp = _aniso_noise(n, 90.0, 30.0, 13)
        yy = np.mgrid[0:n, 0:n][0].astype(np.float32)
        lines = np.sin((yy + 14.0 * warp) / n * 2 * math.pi * 19)
        v = 1.0 + 0.030 * fine + 0.035 * mid - 0.05 * np.clip(lines - 0.93, 0, 1) * 14 + 0.015 * _periodic_noise(n, 20.0, 14)
        _TEX["ply"] = _arr_img(PLY, v, n)
    return _TEX["ply"]


def foam_tex():
    """512 px tile of white foam board's paper face: almost flat, a faint mottle."""
    if "foam" not in _TEX:
        n = 512
        v = 1.0 + 0.008 * _periodic_noise(n, 3.0, 21) + 0.006 * _periodic_noise(n, 0.7, 22)
        _TEX["foam"] = _arr_img(FOAM, v, n)
    return _TEX["foam"]


def flock_tex():
    """512 px tile of flocked model grass: a fine speckle of light and dark fibres."""
    if "flock" not in _TEX:
        n = 512
        rng = np.random.default_rng(31)
        v = 1.0 + 0.10 * _periodic_noise(n, 0.6, 32) + 0.06 * _periodic_noise(n, 4.0, 33) + 0.10 * (rng.random((n, n)) - 0.5)
        _TEX["flock"] = _arr_img(FLOCK, v, n)
    return _TEX["flock"]


def cork_tex():
    """512 px tile of cork sheet: granules."""
    if "cork" not in _TEX:
        n = 512
        rng = np.random.default_rng(41)
        v = 1.0 + 0.12 * _periodic_noise(n, 0.9, 42) + 0.08 * (rng.random((n, n)) - 0.5)
        _TEX["cork"] = _arr_img(CORK, v, n)
    return _TEX["cork"]


def card_tex():
    """512 px tile of grey mount card (the roads): a fine speckle."""
    if "card" not in _TEX:
        n = 512
        rng = np.random.default_rng(51)
        v = 1.0 + 0.03 * _periodic_noise(n, 1.5, 52) + 0.035 * (rng.random((n, n)) - 0.5)
        _TEX["card"] = _arr_img(CARD, v, n)
    return _TEX["card"]


def table_tex():
    """1024 px tile of the dark worktable: matte black laminate, faint mottle and a few fine scratches."""
    if "table" not in _TEX:
        n = 1024
        rng = np.random.default_rng(61)
        v = 1.0 + 0.05 * _periodic_noise(n, 6.0, 62) + 0.02 * (rng.random((n, n)) - 0.5)
        img = np.clip(np.array(TABLE, np.float32)[None, None, :] * v[..., None], 0, 255)
        for _ in range(24):
            x0, y0 = rng.random() * n, rng.random() * n
            ang, L_ = rng.random() * math.pi, 40 + rng.random() * 160
            for s in np.linspace(0, 1, int(L_)):
                xi, yi = int(x0 + math.cos(ang) * L_ * s) % n, int(y0 + math.sin(ang) * L_ * s) % n
                img[yi, xi] = np.minimum(img[yi, xi] + 6, 255)
        _TEX["table"] = _rgba_img(np.dstack([img.astype(np.uint8), np.full((n, n), 255, np.uint8)]))
    return _TEX["table"]


# ====================================================================== path helpers (from L026)

def _poly_len(pts):
    cum = [0.0]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        cum.append(cum[-1] + math.hypot(x1 - x0, y1 - y0))
    return cum


def _poly_point(pts, cum, s):
    s = clamp(s, 0.0, cum[-1])
    lo, hi = 0, len(pts) - 2
    while lo < hi:                                  # binary search for the segment
        mid = (lo + hi) // 2
        if cum[mid + 1] < s:
            lo = mid + 1
        else:
            hi = mid
    i = lo
    seg = cum[i + 1] - cum[i] or 1.0
    u = (s - cum[i]) / seg
    return pts[i][0] + (pts[i + 1][0] - pts[i][0]) * u, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * u


def _poly_dir(pts, cum, s):
    s = clamp(s, 0.0, cum[-1])
    lo, hi = 0, len(pts) - 2
    while lo < hi:
        mid = (lo + hi) // 2
        if cum[mid + 1] < s:
            lo = mid + 1
        else:
            hi = mid
    i = lo
    dx, dy = pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]
    L_ = math.hypot(dx, dy) or 1.0
    return dx / L_, dy / L_


def _poly_path(pts, s0=0.0, s1=None, cum=None):
    """skia path of the polyline between arc lengths s0 and s1."""
    cum = cum or _poly_len(pts)
    s1 = cum[-1] if s1 is None else s1
    p = skia.Path()
    if s1 <= s0:
        return p
    p.moveTo(*_poly_point(pts, cum, s0))
    for i in range(1, len(pts)):
        if s0 < cum[i] < s1:
            p.lineTo(*pts[i])
    p.lineTo(*_poly_point(pts, cum, s1))
    return p


def rounded_polyline(corners, r=CORNER_R, n=10):
    """A polyline through `corners` with each inner corner replaced by a quarter-ish arc of radius r."""
    out = [corners[0]]
    for i in range(1, len(corners) - 1):
        (x0, y0), (x1, y1), (x2, y2) = corners[i - 1], corners[i], corners[i + 1]
        d1 = math.hypot(x1 - x0, y1 - y0) or 1.0
        d2 = math.hypot(x2 - x1, y2 - y1) or 1.0
        rr = min(r, d1 / 2, d2 / 2)
        ax, ay = x1 - (x1 - x0) / d1 * rr, y1 - (y1 - y0) / d1 * rr
        bx, by = x1 + (x2 - x1) / d2 * rr, y1 + (y2 - y1) / d2 * rr
        for k in range(n + 1):                      # quadratic Bezier corner (close to an arc)
            u = k / n
            qx = (1 - u) ** 2 * ax + 2 * (1 - u) * u * x1 + u * u * bx
            qy = (1 - u) ** 2 * ay + 2 * (1 - u) * u * y1 + u * u * by
            out.append((qx, qy))
    out.append(corners[-1])
    return out


# ====================================================================== small drawings (the town)

def draw_tree(c, x, y, r, a=1.0, seed=0, detail=True):
    """A lichen tree from above: a clump of puffs (dark under, light on top-left), with a soft shadow."""
    if a <= 0:
        return
    c.drawCircle(x + r * 0.35, y + r * 0.45, r * 1.05, paint((0, 0, 0), 0.30 * a))
    if not detail:
        c.drawCircle(x, y, r, paint(LICHEN, a))
        return
    n = 6
    for k in range(n):
        ang = k / n * 6.283 + _hash(seed * 7 + k) * 0.8
        rr = r * (0.42 + 0.18 * _hash(seed * 13 + k))
        px, py = x + math.cos(ang) * r * 0.46, y + math.sin(ang) * r * 0.46
        c.drawCircle(px, py, rr, paint(LICHEN_DK, a))
    c.drawCircle(x, y, r * 0.62, paint(LICHEN, a))
    for k in range(n):
        ang = k / n * 6.283 + _hash(seed * 7 + k) * 0.8
        rr = r * (0.30 + 0.14 * _hash(seed * 17 + k))
        px, py = x + math.cos(ang) * r * 0.40 - r * 0.08, y + math.sin(ang) * r * 0.40 - r * 0.10
        c.drawCircle(px, py, rr, paint(LICHEN, a))
    c.drawCircle(x - r * 0.25, y - r * 0.28, r * 0.30, paint(LICHEN_HI, 0.85 * a))
    c.drawCircle(x + r * 0.15, y - r * 0.05, r * 0.16, paint(LICHEN_HI, 0.6 * a))


def draw_car(c, x, y, w, h, rot, rgb, a=1.0):
    """A tiny model car from above (centre x, y; w along its length)."""
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + w * 0.06, -h / 2 + h * 0.18, w, h), h * 0.3, h * 0.3, paint((0, 0, 0), 0.35 * a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), h * 0.32, h * 0.32, paint(rgb, a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w * 0.18, -h * 0.40, w * 0.40, h * 0.80), h * 0.18, h * 0.18, paint(_shade(rgb, 1.15), a))
    c.drawRect(skia.Rect.MakeXYWH(w * 0.20, -h * 0.36, w * 0.10, h * 0.72), paint((30, 34, 40), 0.9 * a))
    c.drawRect(skia.Rect.MakeXYWH(-w * 0.30, -h * 0.34, w * 0.08, h * 0.68), paint((30, 34, 40), 0.8 * a))
    c.restore()


def draw_van(c, x, y, dx, dy, L, a=1.0, glow=0.0):
    """The lead van: a small white model van pointing along (dx, dy), centre (x, y), length L (headlights glow)."""
    if a <= 0:
        return
    ang = math.degrees(math.atan2(dy, dx))
    w = L * 0.46
    c.save(); c.translate(x, y); c.rotate(ang)
    if glow > 0:
        for s in (1, -1):
            g = skia.GradientShader.MakeRadial(skia.Point(L * 0.62, s * w * 0.28), L * 0.55,
                                               [color((230, 255, 250), 0.45 * a * glow), color((230, 255, 250), 0.0)], [0.0, 1.0])
            gp = skia.Paint(); gp.setShader(g); c.drawCircle(L * 0.62, s * w * 0.28, L * 0.55, gp)
    c.drawRoundRect(skia.Rect.MakeXYWH(-L / 2 + L * 0.05, -w / 2 + w * 0.2, L, w), w * 0.25, w * 0.25, paint((0, 0, 0), 0.4 * a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-L / 2, -w / 2, L, w), w * 0.26, w * 0.26, paint((238, 238, 234), a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-L / 2 + L * 0.06, -w / 2 + w * 0.12, L * 0.62, w * 0.76), w * 0.14, w * 0.14,
                    paint((250, 250, 248), a))
    c.drawRoundRect(skia.Rect.MakeXYWH(L * 0.22, -w * 0.40, L * 0.12, w * 0.80), w * 0.08, w * 0.08, paint((40, 46, 54), a))
    c.drawRect(skia.Rect.MakeXYWH(-L * 0.40, -w * 0.50, L * 0.56, w * 0.10), paint(TEAL, 0.9 * a))   # a teal stripe
    c.drawRect(skia.Rect.MakeXYWH(-L * 0.40, w * 0.40, L * 0.56, w * 0.10), paint(TEAL, 0.9 * a))
    for s in (1, -1):
        c.drawCircle(L * 0.47, s * w * 0.30, w * 0.07, paint((255, 255, 236), a))
    c.restore()


def draw_restaurant(c, x, y, w, h, a=1.0, roof=WHITE, seed=0, detail=True):
    """A small generic restaurant model from above (centre x, y; w x h its footprint): a flat roof with a parapet and
    rooftop units, a glass front, a drive-thru window bump; a crisp shadow. No logo."""
    if a <= 0:
        return
    sh = h * 0.12
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2 + sh * 0.7, y - h / 2 + sh, w, h), paint((0, 0, 0), 0.32 * a))
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    c.drawRect(R, paint(roof, a))
    c.drawRect(skia.Rect.MakeXYWH(x + w / 2, y - h * 0.10, w * 0.08, h * 0.30), paint(_shade(roof, 0.92), a))   # window bump
    if not detail:
        return
    c.drawRect(R.makeInset(w * 0.04, w * 0.04), paint(_shade(roof, 0.86), a, stroke=max(3.0, w * 0.012)))
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2, y + h / 2 - h * 0.07, w, h * 0.07), paint((70, 84, 96), 0.85 * a))  # glass front
    for k in range(2):
        ux = x - w * 0.22 + k * w * 0.30 + _hash(seed + k) * w * 0.06
        uy = y - h * 0.18 + _hash(seed + 5 + k) * h * 0.12
        uw, uh = w * 0.16, h * 0.20
        c.drawRect(skia.Rect.MakeXYWH(ux + uw * 0.15, uy + uh * 0.2, uw, uh), paint((0, 0, 0), 0.25 * a))
        c.drawRect(skia.Rect.MakeXYWH(ux, uy, uw, uh), paint((176, 178, 182), a))
        c.drawCircle(ux + uw / 2, uy + uh / 2, uh * 0.3, paint((120, 124, 130), a))


def draw_parking(c, rect, n, a=1.0, stall_w=None, vertical=False):
    """Asphalt card with n white stall lines across the rect's top and bottom edges."""
    if a <= 0:
        return
    c.drawRect(rect, paint(_shade(CARD, 0.92), a))
    sw = stall_w or (rect.width() if not vertical else rect.height()) / max(1, n)
    lp = paint((228, 228, 222), 0.85 * a, stroke=7)
    if not vertical:
        for k in range(n + 1):
            xx = rect.left() + k * sw
            if xx > rect.right() + 1:
                break
            c.drawLine(xx, rect.top(), xx, rect.top() + rect.height() * 0.30, lp)
            c.drawLine(xx, rect.bottom(), xx, rect.bottom() - rect.height() * 0.30, lp)
    else:
        for k in range(n + 1):
            yy = rect.top() + k * sw
            if yy > rect.bottom() + 1:
                break
            c.drawLine(rect.left(), yy, rect.left() + rect.width() * 0.30, yy, lp)
            c.drawLine(rect.right(), yy, rect.right() - rect.width() * 0.30, yy, lp)


# ====================================================================== massing blocks, shops, figures (cabinet view)

DEPTH = (0.34, -0.30)              # cabinet view: a cube's depth projects up-right by (0.34 s, -0.30 s)
MATS = {   # front, top, side, edge
    "teal": (TEAL, (70, 206, 196), TEAL_DK, TEAL_HI),
    "wood": (WOOD, WOOD_HI, WOOD_DK, (244, 220, 176)),
    "white": (WHITE, (255, 255, 252), WHITE_DK, (255, 255, 255)),
    "foam": ((200, 201, 196), (228, 228, 224), (150, 151, 146), (246, 246, 244)),
    "grey": (GREY, (176, 178, 182), (114, 116, 122), (196, 198, 202)),
    "dim": ((222, 222, 218), (232, 232, 228), (200, 200, 196), (236, 236, 232)),
}


def draw_block(c, x, y, s, mat, a=1.0, hfrac=1.0, wfrac=1.0, seed=0, outline=None, shadow=True):
    """One massing block in cabinet view: (x, y) = its FRONT face's bottom-left; s = its size. hfrac < 1 makes it a
    lower slab (a fraction of a block on top of a stack), wfrac < 1 a narrower one (a fraction in a row).
    mat: 'teal' (acrylic: translucent, bright edges), 'wood' (basswood: grain), 'white', 'foam', 'grey', 'dim',
    'ghost' (a pencil outline waiting). outline=rgb draws a bright outline round it (a lifted block)."""
    if a <= 0:
        return
    w, h = s * wfrac, s * hfrac
    dx, dy = DEPTH[0] * s, DEPTH[1] * s
    F = skia.Path(); F.addRect(skia.Rect.MakeLTRB(x, y - h, x + w, y))
    T = skia.Path(); T.moveTo(x, y - h); T.lineTo(x + dx, y - h + dy); T.lineTo(x + w + dx, y - h + dy); T.lineTo(x + w, y - h); T.close()
    Sd = skia.Path(); Sd.moveTo(x + w, y); Sd.lineTo(x + w + dx, y + dy); Sd.lineTo(x + w + dx, y - h + dy); Sd.lineTo(x + w, y - h); Sd.close()
    if mat == "ghost":
        p = paint(GHOST, 0.95 * a, stroke=max(4.0, s * 0.03)); p.setPathEffect(skia.DashPathEffect.Make([s * 0.10, s * 0.07], 0))
        for P_ in (F, T, Sd):
            c.drawPath(P_, p)
        return
    front, top, side, edge = MATS[mat]
    if shadow:
        Sh = skia.Path(); Sh.moveTo(x + w, y); Sh.lineTo(x + w + h * 0.55, y + h * 0.10); Sh.lineTo(x + w + h * 0.55 + dx, y + h * 0.10 + dy)
        Sh.lineTo(x + w + dx, y + dy); Sh.close()
        c.drawPath(Sh, paint((0, 0, 0), 0.16 * a))
    alpha = 0.90 if mat == "teal" else 1.0
    c.drawPath(Sd, paint(side, a * alpha))
    c.drawPath(T, paint(top, a * alpha))
    if mat == "teal":
        g = skia.GradientShader.MakeLinear([skia.Point(x, y - h), skia.Point(x, y)],
                                           [color(_shade(front, 1.18), a * alpha), color(_shade(front, 0.86), a * alpha)])
        fp = skia.Paint(AntiAlias=True); fp.setShader(g); c.drawPath(F, fp)
        c.drawLine(x + s * 0.06, y - h + s * 0.06, x + w - s * 0.06, y - h + s * 0.06, paint(edge, 0.7 * a, stroke=max(2.0, s * 0.03)))
        c.drawLine(x + s * 0.06, y - h + s * 0.06, x + s * 0.06, y - s * 0.06, paint(edge, 0.45 * a, stroke=max(2.0, s * 0.025)))
    else:
        c.drawPath(F, paint(front, a))
        if mat == "wood":
            for k in range(3):
                yy = y - h * (0.22 + 0.27 * k) - h * 0.08 * _hash(seed * 3 + k)
                c.drawLine(x + w * 0.04, yy, x + w * 0.96, yy + h * 0.03 * (_hash(seed + k) - 0.5),
                           paint(WOOD_DK, 0.35 * a, stroke=max(1.5, s * 0.012)))
    ep = paint(_shade(side, 0.8), 0.6 * a, stroke=max(2.5, s * 0.022))
    c.drawPath(F, ep); c.drawPath(T, ep); c.drawPath(Sd, ep)
    c.drawLine(x, y - h, x + w, y - h, paint(edge, 0.8 * a, stroke=max(2.0, s * 0.02)))
    if outline is not None:
        O = skia.Path(); O.moveTo(x, y); O.lineTo(x, y - h); O.lineTo(x + dx, y - h + dy); O.lineTo(x + w + dx, y - h + dy)
        O.lineTo(x + w + dx, y + dy); O.lineTo(x + w, y); O.close()
        op = paint(outline, a, stroke=max(4.0, s * 0.05)); op.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(O, op)


def draw_shop(c, x, y, s, mat, a=1.0, seed=0, ring=None):
    """A tiny restaurant model in cabinet view (ONE MODEL = 1% OF RESTAURANTS): a low box with a flat roof, a rooftop
    unit, a dark glass band and a door on its front, a small canopy; (x, y) = front bottom-left, s = its width."""
    if a <= 0:
        return
    h = s * 0.46
    dx, dy = DEPTH[0] * s * 0.62, DEPTH[1] * s * 0.62
    if mat == "ghost":
        p = paint(GHOST, 0.95 * a, stroke=max(3.0, s * 0.03)); p.setPathEffect(skia.DashPathEffect.Make([s * 0.08, s * 0.06], 0))
        c.drawRect(skia.Rect.MakeLTRB(x, y - h, x + s, y), p)
        T = skia.Path(); T.moveTo(x, y - h); T.lineTo(x + dx, y - h + dy); T.lineTo(x + s + dx, y - h + dy); T.lineTo(x + s, y - h)
        c.drawPath(T, p)
        return
    front, top, side, edge = MATS[mat]
    Sh = skia.Path(); Sh.moveTo(x + s, y); Sh.lineTo(x + s + h * 0.6, y + h * 0.12); Sh.lineTo(x + s + h * 0.6 + dx, y + h * 0.12 + dy)
    Sh.lineTo(x + s + dx, y + dy); Sh.close()
    c.drawPath(Sh, paint((0, 0, 0), 0.18 * a))
    Sd = skia.Path(); Sd.moveTo(x + s, y); Sd.lineTo(x + s + dx, y + dy); Sd.lineTo(x + s + dx, y - h + dy); Sd.lineTo(x + s, y - h); Sd.close()
    c.drawPath(Sd, paint(side, a))
    T = skia.Path(); T.moveTo(x, y - h); T.lineTo(x + dx, y - h + dy); T.lineTo(x + s + dx, y - h + dy); T.lineTo(x + s, y - h); T.close()
    c.drawPath(T, paint(top, a))
    ux, uy = x + s * 0.30 + dx * 0.4, y - h + dy * 0.5
    c.drawRect(skia.Rect.MakeXYWH(ux, uy - s * 0.10, s * 0.22, s * 0.10), paint((150, 152, 156), a))     # rooftop unit
    c.drawRect(skia.Rect.MakeLTRB(x, y - h, x + s, y), paint(front, a))
    c.drawRect(skia.Rect.MakeLTRB(x + s * 0.08, y - h * 0.62, x + s * 0.92, y - h * 0.28), paint((64, 78, 92), 0.9 * a))  # glass
    c.drawRect(skia.Rect.MakeLTRB(x + s * 0.44, y - h * 0.62, x + s * 0.56, y), paint((44, 52, 60), 0.9 * a))           # door
    c.drawRect(skia.Rect.MakeLTRB(x - s * 0.03, y - h * 0.80, x + s * 1.03, y - h * 0.68), paint(_shade(front, 0.82), a))  # canopy
    ep = paint(_shade(side, 0.8), 0.5 * a, stroke=max(1.2, s * 0.012))
    c.drawPath(T, ep); c.drawPath(Sd, ep)
    if ring is not None:
        c.drawRoundRect(skia.Rect.MakeLTRB(x - s * 0.14, y - h + dy - s * 0.14, x + s + dx + s * 0.14, y + s * 0.12), s * 0.12, s * 0.12,
                        paint(ring, a, stroke=max(4.0, s * 0.05)))


def draw_figure(c, x, y, h, mat, a=1.0, seed=0, f=1.0):
    """An architect's scale figure (a person cut out of card or basswood), standing on (x, y) (its feet), h tall.
    f < 1 draws only the left part of it (a fraction of a figure)."""
    if a <= 0:
        return
    w = h * 0.34
    c.save()
    if f < 1:
        c.clipRect(skia.Rect.MakeLTRB(x - w, y - h * 1.1, x - w * 0.5 + w * f, y + 10))
    lean = (_hash(seed) - 0.5) * h * 0.04
    P = skia.Path()
    P.addCircle(x + lean, y - h * 0.90, h * 0.085)
    body = skia.Path()
    body.moveTo(x - w * 0.42 + lean, y - h * 0.78)
    body.lineTo(x + w * 0.42 + lean, y - h * 0.78)
    body.lineTo(x + w * 0.36, y - h * 0.40)
    body.lineTo(x + w * 0.26, y)
    body.lineTo(x + w * 0.06, y)
    body.lineTo(x, y - h * 0.34)
    body.lineTo(x - w * 0.06, y)
    body.lineTo(x - w * 0.26, y)
    body.lineTo(x - w * 0.36, y - h * 0.40)
    body.close()
    if mat == "ghost":
        p = paint(GHOST, 0.95 * a, stroke=max(3.0, h * 0.02)); p.setPathEffect(skia.DashPathEffect.Make([h * 0.05, h * 0.035], 0))
        c.drawPath(P, p); c.drawPath(body, p)
        c.restore()
        return
    front = MATS[mat][0]
    c.save(); c.translate(h * 0.05, h * 0.02)
    c.drawPath(P, paint((0, 0, 0), 0.18 * a)); c.drawPath(body, paint((0, 0, 0), 0.18 * a))
    c.restore()
    c.drawPath(P, paint(front, a)); c.drawPath(body, paint(front, a))
    ep = paint(_shade(MATS[mat][2], 0.8), 0.6 * a, stroke=max(1.5, h * 0.012))
    c.drawPath(P, ep); c.drawPath(body, ep)
    c.restore()


# ====================================================================== the board

FILLER_KINDS = ("restaurant", "park", "office", "restaurant", "gravel", "street", "park", "restaurant", "office", "street")


class SiteModel(Item):
    """THE SITE MODEL, the whole world: the dark worktable, the model's basswood base, the highway, the town (filler
    parcels between and around the lots), the ROAD (the route through every row: grey card, kerbs, a dashed centre
    line and fibre-optic studs, lit TEAL behind the camera, a small white van leading it while the camera glides),
    the LOTS (white foam board), the PLATES (black acrylic: J numeral / title / sub; U blank until LabelMark) and the
    title block (legend).
    SiteModel(zones=[(x, y, label)], ulabels=[(x, y, label)], jlabels=[(x, y, numeral, title, sub, label)],
              path=[(x, y)] (the road's centre line), extent=(l, t, r, b), legend="...")
    Set .film = film (scene.py does) for the lit route. base(c, res, rect, t) draws the plain board inside rect."""
    z = -90

    def __init__(self, zones, ulabels, jlabels, path, extent, legend=""):
        super().__init__(-1.0, None, None, False)
        self.zones, self.ulabels, self.jlabels, self.path, self.extent, self.legend = zones, ulabels, jlabels, path, extent, legend
        self.cum = _poly_len(path)
        self.film = None
        self._ts = self._s = None
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.route_bb = skia.Rect.MakeLTRB(min(p[0] for p in path) - 700, min(p[1] for p in path) - 700,
                                           max(p[0] for p in path) + 700, max(p[1] for p in path) + 700)
        self._road_path = _poly_path(path, 0.0, None, self.cum)
        self.studs = []                              # (s, x, y)
        s = STUD * 0.7
        while s < self.cum[-1]:
            x_, y_ = _poly_point(path, self.cum, s)
            self.studs.append((s, x_, y_))
            s += STUD
        self.fillers = self._make_fillers()

    # ---------------------------------------------------------------- the town layout (deterministic)
    def _make_fillers(self):
        l, t, r, b = self.extent
        out = []
        rows = sorted({zy for (_, zy, _) in self.zones})
        cols = sorted({zx for (zx, _, _) in self.zones})
        seed = 0
        # between the lots of each row, and between the end lots and the plate columns
        for zy in rows:
            xs = [X_LEFT + LABEL_W / 2 + 160] + [v for zx in cols for v in (zx - ZONE_W / 2 - 80, zx + ZONE_W / 2 + 80)] + \
                 [X_RIGHT - LABEL_W / 2 - 160]
            for i in range(0, len(xs), 2):
                x0, x1 = xs[i], xs[i + 1]
                if x1 - x0 < 600:
                    continue
                seed += 1
                out.append((FILLER_KINDS[(seed * 7) % len(FILLER_KINDS)], skia.Rect.MakeLTRB(x0, zy - ZONE_H / 2, x1, zy + ZONE_H / 2), seed))
        # the strip above row 1 (under the highway), the strip below the last row, and the outer columns
        y_top0, y_top1 = HWY_Y + HWY_W / 2 + 160, rows[0] - ZONE_H / 2 - 520
        y_bot0, y_bot1 = rows[-1] + ROAD_DY + ROAD_W / 2 + 200, b - 260
        for (y0, y1) in ((y_top0, y_top1), (y_bot0, y_bot1)):
            x = l + 260
            while x < r - 900:
                w = 1500 + 700 * _hash(seed * 3.1)
                x1 = min(x + w, r - 260)
                seed += 1
                out.append((FILLER_KINDS[(seed * 3) % len(FILLER_KINDS)], skia.Rect.MakeLTRB(x, y0, x1, y1), seed))
                x = x1 + 300
        for (x0, x1) in ((l + 260, X_LEFT - CORNER_DX - ROAD_W / 2 - 220), (X_RIGHT + CORNER_DX + ROAD_W / 2 + 220, r - 260)):
            y = y_top1 + 600
            while y < y_bot0 - 900:
                h = 1700 + 600 * _hash(seed * 5.3)
                y1 = min(y + h, y_bot0 - 400)
                seed += 1
                k = FILLER_KINDS[(seed * 5) % len(FILLER_KINDS)]
                out.append(("park" if k == "street" else k, skia.Rect.MakeLTRB(x0, y, x1, y1), seed))
                y = y1 + 300
        return out

    def road_y(self, zy):
        return zy + ROAD_DY

    # ---------------------------------------------------------------- the route as a path
    def point(self, s):
        return _poly_point(self.path, self.cum, s)

    def direction(self, s):
        return _poly_dir(self.path, self.cum, s)

    def project(self, x, y):
        """arc length of the road point nearest to (x, y)"""
        best, bs = 1e30, 0.0
        for i in range(len(self.path) - 1):
            (x0, y0), (x1, y1) = self.path[i], self.path[i + 1]
            dx, dy = x1 - x0, y1 - y0
            L2 = dx * dx + dy * dy or 1.0
            u = clamp(((x - x0) * dx + (y - y0) * dy) / L2)
            px, py = x0 + dx * u, y0 + dy * u
            d = (px - x) ** 2 + (py - y) ** 2
            if d < best:
                best, bs = d, self.cum[i] + u * math.sqrt(L2)
        return bs

    def lit_s(self, t):
        """How far the route is lit at t: the camera's progress (its nearest road point, never going back), the lit
        front running at most 16,000 px a second (round a corner it runs on ahead of the camera, like a light).
        Sampled once per process from the camera path, every 0.05 s."""
        if self.film is None:
            return 0.0
        if self._ts is None:
            f = self.film
            ts = np.arange(-0.5, f.duration + 0.55, 0.05)
            s = np.maximum.accumulate(np.array([self.project(*f.camera(max(0.0, float(tt)))[:2]) for tt in ts]))
            out = s.copy()
            for i in range(1, len(s)):
                out[i] = min(s[i], out[i - 1] + 16000 * 0.05)
            self._ts, self._s = ts, out
        return float(np.interp(t, self._ts, self._s))

    # ---------------------------------------------------------------- drawing
    def bounds(self, res):
        return None

    def _cache_scale(self, res):
        R = self.rect
        return min(res.scale, 8192 / max(R.width(), R.height()))

    def draw(self, c, res, t):
        self.base(c, res, res.view, t)

    def base(self, c, res, rect, t=None, shadow=True):
        k = res.screen_scale
        cs = self._cache_scale(res)
        if not self.rect.contains(rect):
            c.drawRect(rect, paint(TABLE, 1.0))
            _tile(c, table_tex(), rect, 3000.0, skia.Paint())
            if shadow:
                c.drawRect(self.rect.makeOffset(80, 130), paint((0, 0, 0), 0.65, blur=200))
        if not skia.Rect.Intersects(rect, self.rect):
            return
        r2 = skia.Rect.MakeLTRB(max(rect.left(), self.rect.left()), max(rect.top(), self.rect.top()),
                                min(rect.right(), self.rect.right()), min(rect.bottom(), self.rect.bottom()))
        if k > cs * 1.02:                            # close: live vectors, culled to the view (the cache would blur)
            c.save(); c.clipRect(r2, skia.ClipOp.kIntersect, True)
            self._static(c, res, r2, k)
            c.restore()
        else:                                        # far: one cached image of the static model (built once a process)
            key = ("site", id(self))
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
            src = skia.Rect.MakeLTRB((r2.left() - R.left()) * cs, (r2.top() - R.top()) * cs,
                                     (r2.right() - R.left()) * cs, (r2.bottom() - R.top()) * cs)
            c.drawImageRect(img, src, r2, SAMPLING, skia.Paint(AntiAlias=True), skia.Canvas.kStrict_SrcRectConstraint)
        if t is not None:
            self._route(c, res, r2, t, k, far=(k <= cs * 1.02))

    # ---------------------------------------------------------------- the static model
    def _static(self, c, res, rect, k):
        detail = k > 0.06
        mw = max(1.0, 0.9 / max(k, 1e-6))            # a hairline at this scale
        _tile(c, ply_tex(), rect, 2200.0, skia.Paint(), off=(self.rect.left(), self.rect.top()))
        # the highway along the top
        l, t, r, b = self.extent
        H = skia.Rect.MakeLTRB(l, HWY_Y - HWY_W / 2, r, HWY_Y + HWY_W / 2)
        if skia.Rect.Intersects(rect, H.makeOutset(200, 200)):
            c.drawRect(H.makeOutset(0, 30), paint(CARD_LT, 1.0))
            _tile(c, card_tex(), H, 1200.0, skia.Paint())
            c.drawRect(skia.Rect.MakeLTRB(l, HWY_Y - 40, r, HWY_Y + 40), paint(FLOCK, 1.0))
            dp = paint((236, 236, 230), 0.8, stroke=max(10.0, mw)); dp.setPathEffect(skia.DashPathEffect.Make([150.0, 130.0], 0))
            for yy in (HWY_Y - HWY_W / 4 - 20, HWY_Y + HWY_W / 4 + 20):
                c.drawLine(l, yy, r, yy, dp)
            ep = paint((236, 236, 230), 0.8, stroke=max(8.0, mw))
            for yy in (HWY_Y - HWY_W / 2 + 40, HWY_Y + HWY_W / 2 - 40):
                c.drawLine(l, yy, r, yy, ep)
            if detail:
                for i in range(int((r - l) / 900)):
                    xx = l + 300 + i * 900 + 400 * _hash(i * 1.7)
                    lane = (HWY_Y - HWY_W * 0.36, HWY_Y - HWY_W * 0.14, HWY_Y + HWY_W * 0.14, HWY_Y + HWY_W * 0.36)[i % 4]
                    if _hash(i * 2.3) < 0.55 and skia.Rect.Intersects(rect, skia.Rect.MakeXYWH(xx - 200, lane - 100, 400, 200)):
                        draw_car(c, xx, lane, 210, 100, 0 if lane > HWY_Y else 180, CAR_RGB[i % len(CAR_RGB)])
        # the town
        for (kind, R_, seed) in self.fillers:
            if skia.Rect.Intersects(rect, R_.makeOutset(150, 150)):
                self._filler(c, kind, R_, seed, detail, mw)
        # the back strips between a row's road and the next row's lots: a low hedge and a few trees
        for zy in sorted({zy for (_, zy, _) in self.zones}):
            y_h = zy + ROAD_DY + ROAD_W / 2 + 170
            H_ = skia.Rect.MakeLTRB(X_LEFT - LABEL_W / 2, y_h - 70, X_RIGHT + LABEL_W / 2, y_h + 70)
            if skia.Rect.Intersects(rect, H_.makeOutset(200, 200)):
                x = math.floor(max(H_.left(), rect.left() - 300) / 700) * 700
                while x < min(H_.right(), rect.right() + 300):
                    j = int(x / 700)
                    if _hash(j * 1.31 + zy) < 0.62:
                        hw = 300 + 200 * _hash(j * 2.7)
                        c.drawRoundRect(skia.Rect.MakeXYWH(x + 30, y_h - 50, hw, 100).makeOffset(24, 30), 50, 50, paint((0, 0, 0), 0.25))
                        c.drawRoundRect(skia.Rect.MakeXYWH(x + 30, y_h - 50, hw, 100), 50, 50, paint(LICHEN_DK, 1.0))
                        if detail:
                            c.drawRoundRect(skia.Rect.MakeXYWH(x + 50, y_h - 42, hw - 40, 60), 30, 30, paint(LICHEN, 0.9))
                    elif _hash(j * 3.9 + zy) < 0.5:
                        draw_tree(c, x + 350, y_h, 110, 1.0, seed=j + int(zy), detail=detail)
                    x += 700
        # lawns round the plates
        for (x, y, *_rest) in list(self.ulabels) + list(self.jlabels):
            L_ = skia.Rect.MakeXYWH(x - LABEL_W / 2 - 300, y - LABEL_H / 2 - 260, LABEL_W + 600, LABEL_H + 520)
            if skia.Rect.Intersects(rect, L_.makeOutset(300, 300)):
                c.drawRect(L_, paint(FLOCK, 1.0))
                _tile(c, flock_tex(), L_, 1100.0, skia.Paint())
                for j, (fx, fy) in enumerate(((L_.left() + 130, L_.top() + 130), (L_.right() - 130, L_.top() + 130),
                                               (L_.left() + 130, L_.bottom() - 130), (L_.right() - 130, L_.bottom() - 130))):
                    draw_tree(c, fx, fy, 95, 1.0, seed=int(x + y) + j, detail=detail)
        # pavements under each row of lots
        for zy in sorted({zy for (_, zy, _) in self.zones}):
            P = skia.Rect.MakeLTRB(X_LEFT - LABEL_W / 2 - 300, zy + WALK[0], X_RIGHT + LABEL_W / 2 + 300, zy + WALK[1])
            if skia.Rect.Intersects(rect, P.makeOutset(100, 100)):
                c.drawRect(P, paint(CARD_LT, 1.0))
                if detail:
                    jp = paint(_shade(CARD_LT, 0.88), 0.7, stroke=max(3.0, mw))
                    x = math.floor(max(P.left(), rect.left() - 200) / 300) * 300
                    while x < min(P.right(), rect.right() + 200):
                        c.drawLine(x, P.top(), x, P.bottom(), jp)
                        x += 300
        # the road (the route)
        if skia.Rect.Intersects(rect, self.route_bb):
            kp = paint(CARD_LT, 1.0, stroke=ROAD_W + 50); kp.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(self._road_path, kp)
            rp = paint(CARD, 1.0, stroke=ROAD_W); rp.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(self._road_path, rp)
            if detail:
                cp = paint((236, 236, 228), 0.85, stroke=max(12.0, mw)); cp.setPathEffect(skia.DashPathEffect.Make([110.0, STUD - 110.0], STUD * 0.7 + 125))
                c.drawPath(self._road_path, cp)
        # the lots
        for (zx, zy, lab) in self.zones:
            if skia.Rect.Intersects(rect, skia.Rect.MakeXYWH(zx - ZONE_W / 2 - 300, zy - ZONE_H / 2 - 300, ZONE_W + 600, ZONE_H + 600)):
                self._lot(c, res, zx, zy, lab, k, detail)
        # the plates
        for (ux, uy, lab) in self.ulabels:
            if skia.Rect.Intersects(rect, skia.Rect.MakeXYWH(ux - LABEL_W / 2 - 300, uy - LABEL_H / 2 - 300, LABEL_W + 600, LABEL_H + 600)):
                self._plate(c, res, ux, uy, k)
        for jl in self.jlabels:
            jx, jy = jl[0], jl[1]
            if skia.Rect.Intersects(rect, skia.Rect.MakeXYWH(jx - LABEL_W / 2 - 300, jy - LABEL_H / 2 - 300, LABEL_W + 600, LABEL_H + 600)):
                self._plate(c, res, jx, jy, k)
                self._jtitle(c, res, *jl)
        self._legend(c, res, rect)
        # the base's cut edge
        c.drawRect(self.rect.makeInset(14, 14), paint((236, 220, 190), 0.55, stroke=max(14.0, mw * 1.5)))
        c.drawRect(self.rect, paint((60, 48, 34), 0.8, stroke=max(10.0, mw)))

    def _filler(self, c, kind, R, seed, detail, mw):
        w, h = R.width(), R.height()
        if kind == "street":
            c.drawRect(R, paint(PLY_DK, 0.25))
            sx = R.centerX()
            S = skia.Rect.MakeLTRB(sx - 190, R.top() - 520, sx + 190, R.bottom() + 160)
            c.drawRect(S.makeOutset(25, 0), paint(CARD_LT, 1.0))
            c.drawRect(S, paint(CARD, 1.0))
            if detail:
                dp = paint((236, 236, 228), 0.8, stroke=max(10.0, mw)); dp.setPathEffect(skia.DashPathEffect.Make([100.0, 120.0], 0))
                c.drawLine(sx, S.top(), sx, S.bottom(), dp)
            for side, kx in ((-1, R.left()), (1, sx + 260)):
                P = skia.Rect.MakeLTRB(kx if side < 0 else kx, R.top() + 60, (sx - 260) if side < 0 else R.right(), R.bottom() - 60)
                if P.width() < 200:
                    continue
                c.drawRect(P, paint(FLOCK, 1.0)); _tile(c, flock_tex(), P, 1100.0, skia.Paint())
                n = 2 + int(_hash(seed * 1.3 + side) * 3)
                for j in range(n):
                    draw_tree(c, P.left() + P.width() * (0.3 + 0.4 * _hash(seed + j * 2.1 + side)),
                              P.top() + P.height() * (0.15 + 0.7 * j / max(1, n - 1)), 80 + 30 * _hash(seed + j), 1.0, seed * 10 + j, detail)
            return
        if kind == "park":
            c.drawRect(R, paint(FLOCK, 1.0)); _tile(c, flock_tex(), R, 1100.0, skia.Paint())
            if detail:
                pp = paint(CARD_LT, 0.9, stroke=70); pp.setStrokeCap(skia.Paint.kRound_Cap)
                p = skia.Path(); p.moveTo(R.left(), R.top() + h * 0.7)
                p.cubicTo(R.left() + w * 0.35, R.top() + h * 0.2, R.left() + w * 0.6, R.bottom() - h * 0.1, R.right(), R.top() + h * 0.35)
                c.drawPath(p, pp)
            n = int(clamp(w * h / 380000, 4, 14))
            for j in range(n):
                tx = R.left() + 120 + (w - 240) * _hash(seed * 3.7 + j * 1.9)
                ty = R.top() + 120 + (h - 240) * _hash(seed * 5.1 + j * 2.7)
                draw_tree(c, tx, ty, 90 + 50 * _hash(seed + j * 0.7), 1.0, seed * 10 + j, detail)
            return
        if kind == "gravel":
            c.drawRect(R, paint(CARD_LT, 1.0))
            if detail:
                rng = np.random.default_rng(seed)
                for _ in range(int(w * h / 30000)):
                    gx, gy = R.left() + rng.random() * w, R.top() + rng.random() * h
                    c.drawCircle(gx, gy, 6 + rng.random() * 6, paint(_shade(CARD_LT, 0.8 + 0.3 * rng.random()), 0.7))
            for j in range(3 + int(_hash(seed) * 3)):
                draw_car(c, R.left() + w * (0.2 + 0.6 * _hash(seed + j * 1.3)), R.top() + h * (0.2 + 0.6 * _hash(seed + j * 2.9)),
                         210, 100, 90 * int(_hash(seed + j * 4.1) * 2) + 8 * (_hash(seed + j) - 0.5), CAR_RGB[(seed + j) % len(CAR_RGB)])
            draw_tree(c, R.right() - 120, R.top() + 140, 100, 1.0, seed, detail)
            draw_tree(c, R.left() + 130, R.bottom() - 140, 90, 1.0, seed + 3, detail)
            return
        if kind == "office":
            c.drawRect(R, paint(CORK, 1.0)); _tile(c, cork_tex(), R, 1000.0, skia.Paint())
            bw, bh = min(w - 260, 1100), min(h * 0.45, 760)
            bx, by = R.left() + 130, R.top() + 130
            c.drawRect(skia.Rect.MakeXYWH(bx + 40, by + 60, bw, bh), paint((0, 0, 0), 0.35))
            c.drawRect(skia.Rect.MakeXYWH(bx, by, bw, bh), paint(WOOD, 1.0))
            if detail:
                gp = paint(WOOD_DK, 0.6, stroke=max(4.0, mw))
                for j in range(1, 4):
                    c.drawLine(bx + bw * j / 4, by + 30, bx + bw * j / 4, by + bh - 30, gp)
                c.drawRect(skia.Rect.MakeXYWH(bx + bw * 0.6, by + bh * 0.2, bw * 0.18, bh * 0.25), paint(WOOD_HI, 1.0))
            P = skia.Rect.MakeLTRB(R.left() + 100, by + bh + 140, R.right() - 100, R.bottom() - 100)
            if P.height() > 200:
                draw_parking(c, P, max(3, int(P.width() / 190)), 1.0)
                for j in range(int(P.width() / 380)):
                    if _hash(seed + j * 3.3) < 0.6:
                        draw_car(c, P.left() + 95 + j * 380, P.top() + P.height() * 0.25, 200, 96, 90, CAR_RGB[(seed + j) % len(CAR_RGB)])
            return
        # a generic restaurant parcel: grass verge, an asphalt lot with stalls, the building, a drive-thru lane, cars,
        # trees and a plain round pole sign (no logo)
        c.drawRect(R, paint(FLOCK, 1.0)); _tile(c, flock_tex(), R, 1100.0, skia.Paint())
        A = R.makeInset(90, 90)
        c.drawRect(A, paint(_shade(CARD, 0.95), 1.0))
        bw, bh = min(A.width() * 0.56, 820), min(A.height() * 0.30, 520)
        bx, by = A.centerX() - bw * 0.1, A.top() + bh * 0.5 + 200
        # drive-thru lane: a lighter band round the building with arrows
        lane = skia.Rect.MakeXYWH(bx - bw / 2 - 170, by - bh / 2 - 170, bw + 340, bh + 340)
        lp = paint(_shade(CARD_LT, 0.86), 1.0, stroke=120)
        c.drawRoundRect(lane, 160, 160, lp)
        if detail:
            for j in range(3):
                ax_ = lane.left() + lane.width() * (0.3 + 0.25 * j)
                ay_ = lane.bottom()
                ar = skia.Path(); ar.moveTo(ax_ - 50, ay_ - 26); ar.lineTo(ax_ + 30, ay_); ar.lineTo(ax_ - 50, ay_ + 26)
                c.drawPath(ar, paint((236, 236, 228), 0.85, stroke=12))
        draw_restaurant(c, bx, by, bw, bh, 1.0, WHITE, seed, detail)
        # parking stalls along the bottom
        P = skia.Rect.MakeLTRB(A.left() + 40, lane.bottom() + 120, A.right() - 40, A.bottom() - 30)
        if P.height() > 150:
            n = max(3, int(P.width() / 170))
            lp2 = paint((228, 228, 222), 0.85, stroke=max(6.0, mw))
            for j in range(n + 1):
                xx = P.left() + j * P.width() / n
                c.drawLine(xx, P.top(), xx, P.top() + min(260, P.height() * 0.9), lp2)
            for j in range(n):
                if _hash(seed * 1.7 + j * 3.1) < 0.55:
                    draw_car(c, P.left() + (j + 0.5) * P.width() / n, P.top() + min(130, P.height() * 0.45), 210, 96, 90 + 4 * (_hash(j + seed) - 0.5),
                             CAR_RGB[(seed + j) % len(CAR_RGB)])
        # the pole sign: a plain grey disc on a post (no logo)
        sx_, sy_ = A.right() - 130, A.top() + 130
        c.drawCircle(sx_ + 40, sy_ + 60, 75, paint((0, 0, 0), 0.3))
        c.drawCircle(sx_, sy_, 75, paint((210, 212, 214), 1.0))
        c.drawCircle(sx_, sy_, 75, paint((120, 124, 130), 1.0, stroke=10))
        for j, (fx, fy) in enumerate(((R.left() + 70, R.top() + 70), (R.left() + 70, R.bottom() - 80), (R.right() - 70, R.bottom() - 80))):
            draw_tree(c, fx, fy, 85, 1.0, seed * 7 + j, detail)

    def _lot(self, c, res, zx, zy, lab, k, detail):
        R = skia.Rect.MakeXYWH(zx - ZONE_W / 2, zy - ZONE_H / 2, ZONE_W, ZONE_H)
        c.drawRect(R.makeOffset(30, 46), paint((0, 0, 0), 0.42, blur=38 if detail else None))
        _tile(c, foam_tex(), R, 1500.0, skia.Paint(), off=(R.left(), R.top()))
        g = skia.GradientShader.MakeRadial(skia.Point(zx - 400, zy - 300), ZONE_W * 0.7,
                                           [color((255, 255, 255), 0.06), color((0, 0, 0), 0.0), color((40, 44, 50), 0.07)], [0.0, 0.65, 1.0])
        gp = skia.Paint(); gp.setShader(g); c.drawRect(R, gp)
        mw = max(1.0, 0.9 / max(k, 1e-6))
        c.drawLine(R.left(), R.top(), R.right(), R.top(), paint((255, 255, 255), 0.9, stroke=max(4.0, mw)))
        c.drawLine(R.left(), R.top(), R.left(), R.bottom(), paint((255, 255, 255), 0.8, stroke=max(4.0, mw)))
        c.drawRect(R, paint((150, 150, 144), 0.8, stroke=max(4.0, mw)))
        if not detail:
            return
        sp = paint(GHOST, 0.55, stroke=max(4.0, mw)); sp.setPathEffect(skia.DashPathEffect.Make([60.0, 26.0, 10.0, 26.0], 0))
        c.drawRect(R.makeInset(70, 70), sp)
        for (px_, py_) in ((R.left() + 46, R.top() + 46), (R.right() - 46, R.top() + 46), (R.left() + 46, R.bottom() - 46),
                           (R.right() - 46, R.bottom() - 46)):
            c.drawCircle(px_ + 5, py_ + 8, 20, paint((0, 0, 0), 0.3))
            c.drawCircle(px_, py_, 20, paint(STEEL, 1.0))
            c.drawCircle(px_ - 6, py_ - 6, 7, paint((255, 255, 255), 0.9))
        draw_text(c, res, "LOT " + lab, R.left() + 110, R.bottom() - 26, 52, "cond", MUTE, 0.55, 0.12, "left")

    def _plate(self, c, res, x, y, k):
        R = skia.Rect.MakeXYWH(x - LABEL_W / 2, y - LABEL_H / 2, LABEL_W, LABEL_H)
        c.drawRoundRect(R.makeOffset(30, 50), 30, 30, paint((0, 0, 0), 0.5, blur=44))
        g = skia.GradientShader.MakeLinear([skia.Point(x, R.top()), skia.Point(x, R.bottom())],
                                           [color((40, 43, 48), 1.0), color(PLATE, 1.0), color((16, 17, 20), 1.0)], [0.0, 0.5, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRoundRect(R, 28, 28, gp)
        sh = skia.GradientShader.MakeLinear([skia.Point(R.left(), R.top()), skia.Point(R.left() + LABEL_W * 0.6, R.bottom())],
                                            [color((255, 255, 255), 0.07), color((255, 255, 255), 0.0)])
        sp_ = skia.Paint(AntiAlias=True); sp_.setShader(sh)
        c.drawRoundRect(R.makeInset(10, 10), 22, 22, sp_)
        c.drawRoundRect(R.makeInset(8, 8), 24, 24, paint(PLATE_HI, 0.8, stroke=8))
        c.drawRoundRect(R.makeInset(90, 90), 14, 14, paint(TEAL_DK, 0.55, stroke=6))
        for (sx_, sy_) in ((R.left() + 70, R.top() + 70), (R.right() - 70, R.top() + 70), (R.left() + 70, R.bottom() - 70),
                           (R.right() - 70, R.bottom() - 70)):
            c.drawCircle(sx_, sy_, 30, paint((140, 146, 152), 1.0))
            c.drawCircle(sx_ - 7, sy_ - 7, 12, paint((236, 240, 244), 0.9))
            c.drawCircle(sx_, sy_, 30, paint((60, 64, 70), 1.0, stroke=5))

    def _jtitle(self, c, res, x, y, numeral, title, sub, lab):
        R = skia.Rect.MakeXYWH(x - LABEL_W / 2, y - LABEL_H / 2, LABEL_W, LABEL_H)
        draw_text(c, res, numeral, R.left() + 260 + 4, y + 214, 600, "cond", (0, 0, 0), 0.7, 0.02, "left")
        draw_text(c, res, numeral, R.left() + 260, y + 210, 600, "cond", PLATE_INK, 0.92, 0.02, "left")
        nx = R.left() + 260 + text_width(res, numeral, 600, "cond", 0.02) + 170
        tsz = min(250, kit.fit(res, title, R.right() - 230 - nx, "cond", 0.04))
        draw_text(c, res, title, nx, y + 20, tsz, "cond", PLATE_INK, 0.95, 0.04, "left")
        ssz = min(110, kit.fit(res, sub, R.right() - 230 - nx, "cond", 0.08))
        draw_text(c, res, sub, nx, y + 200, ssz, "cond", PLATE_MUTE, 0.95, 0.08, "left")

    def _legend(self, c, res, rect):
        if not self.legend:
            return
        l, t, r, b = self.extent
        lw, lh = 6200, 1100
        LR = skia.Rect.MakeXYWH(l + 900, b - 260 - lh, lw, lh)
        if not skia.Rect.Intersects(rect, LR.makeOutset(200, 200)):
            return
        c.drawRect(LR.makeOffset(20, 34), paint((0, 0, 0), 0.4, blur=24))
        c.drawRect(LR, paint(PAPER, 0.97))
        c.drawRect(LR.makeInset(40, 40), paint(INK, 0.8, stroke=10))
        c.drawLine(LR.left() + 40, LR.top() + 470, LR.right() - 40, LR.top() + 470, paint(INK, 0.8, stroke=8))
        lines = self.legend.split("\n")
        for i, s in enumerate(lines):
            sz = 220 if i == 0 else 110
            sz = min(sz, kit.fit(res, s, lw - 300, "cond", 0.06))
            draw_text(c, res, s, LR.left() + 150, LR.top() + (330 if i == 0 else 640 + (i - 1) * 190), sz, "cond", INK, 0.9, 0.06, "left")

    # ---------------------------------------------------------------- the route: studs lit behind the camera, the van
    def _route(self, c, res, r2, t, k, far=False):
        grow = r2.makeOutset(600, 600)
        if not skia.Rect.Intersects(grow, self.route_bb):
            return
        lit = self.lit_s(t) if self.film is not None else 0.0
        if far:
            if lit > 1:
                w = max(70.0, 3.2 / max(k, 1e-6))
                gp = paint(TEAL, 0.35, stroke=w * 2.2); gp.setStrokeJoin(skia.Paint.kRound_Join)
                c.drawPath(_poly_path(self.path, 0.0, lit, self.cum), gp)
                lp = paint(TEAL_HI, 0.95, stroke=w); lp.setStrokeJoin(skia.Paint.kRound_Join)
                c.drawPath(_poly_path(self.path, 0.0, lit, self.cum), lp)
            return
        # the fibre between lit studs, then the studs
        if lit > 1:
            fp = paint(TEAL, 0.55, stroke=10); fp.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(_poly_path(self.path, 0.0, lit, self.cum), fp)
        x0, y0, x1, y1 = grow.left(), grow.top(), grow.right(), grow.bottom()
        for (s, x, y) in self.studs:
            if not (x0 < x < x1 and y0 < y < y1):
                continue
            if s <= lit:
                c.drawCircle(x, y, 58, paint(TEAL, 0.30))
                c.drawCircle(x, y, 22, paint(TEAL_HI, 1.0))
                c.drawCircle(x - 6, y - 6, 8, paint((255, 255, 255), 0.9))
            else:
                c.drawCircle(x + 4, y + 6, 18, paint((0, 0, 0), 0.35))
                c.drawCircle(x, y, 17, paint((66, 70, 76), 1.0))
                c.drawCircle(x - 5, y - 5, 6, paint((170, 176, 182), 0.8))
        # the lead van: ahead of the lit front while the route is being lit
        v = lit - self.lit_s(t - 0.3)
        if v > 60:
            a = clamp((v - 60) / 500.0)
            dx, dy = self.direction(lit)
            hx, hy = self.point(min(self.cum[-1], lit + 260))
            nx, ny = -dy, dx
            draw_van(c, hx + nx * 95, hy + ny * 95, dx, dy, 300, a, glow=1.0)


class BoardBand(Item):
    """The caption mask: the plain board over everything below `top` (a fraction of the frame height), soft edge, so no
    old cluster shows behind the burned captions. BoardBand(film, board, top=0.80, soft=0.03)"""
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
    """Lets an old cluster sink back into its lot: the plain board drawn over a world rect at `strength` (0.6-0.9);
    t_out lifts it again.  Veil(board, x0, y0, x1, y1, t_in, t_out=None, strength=0.8, dur=0.5)"""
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


# ====================================================================== the turn's plates

class Flash(Item):
    """A laser flash on a plate: a teal flash over it, a ring that grows and fades, a small shake (sound "stamp").
    Flash(x, y, w, h, t_in, flash=0.30)"""
    z = 74

    def __init__(self, x, y, w, h, t_in, t_out=None, sfx=True, shake=True, flash=0.30):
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
        p = paint((170, 255, 245), self.flash * fl); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawRoundRect(r, 30, 30, p)
        s = 1 + 0.16 * ease_out_cubic(u)
        rr = skia.Rect.MakeXYWH(self.x - self.w * s / 2, self.y - self.h * s / 2, self.w * s, self.h * s)
        c.drawRoundRect(rr, 60, 60, paint(TEAL, 0.65 * fl, stroke=22))


def _laser(c, x, y, a, r=26):
    """The laser's burning point: a white core in a teal glow, a few sparks."""
    if a <= 0:
        return
    g = skia.GradientShader.MakeRadial(skia.Point(x, y), r * 9, [color((180, 255, 248), 0.55 * a), color(TEAL, 0.18 * a),
                                                                 color(TEAL, 0.0)], [0.0, 0.35, 1.0])
    gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setBlendMode(skia.BlendMode.kScreen)
    c.drawCircle(x, y, r * 9, gp)
    c.drawCircle(x, y, r, paint((255, 255, 255), a))
    for k in range(5):
        ang = k * 1.3 + x * 0.01
        c.drawLine(x, y, x + math.cos(ang) * r * 3.2, y + math.sin(ang) * r * 3.2, paint(TEAL_HI, 0.6 * a, stroke=5))


class LabelMark(Item):
    """The chapter's payoff laser-engraved into its U plate at t_in: a small kicker, the line (white) and the accent
    line (teal); a laser point runs left -> right over 0.3 s and the engraved words appear behind it (their edge glows).
    LabelMark(x, y, t_in, kicker, line, accent)"""
    z = 64

    def __init__(self, x, y, t_in, kicker="", line="", accent="", accent_t=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.kicker, self.line, self.accent, self.accent_t = x, y, kicker, line, accent, accent_t
        self.w, self.h = LABEL_W - 300, LABEL_H - 260

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("stamp", self.t_in, 0.6, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.04, 5, 0.22)]

    def texts_for_check(self, res):
        return [(self.kicker, 100, "cond", (self.x, self.y - self.h / 2 + 220)),
                (self.line, min(220, kit.fit(res, self.line, self.w * 0.86, "cond", 0.04)), "cond", (self.x, self.y + 80)),
                (self.accent, min(180, kit.fit(res, self.accent, self.w * 0.86, "cond", 0.04)), "cond", (self.x, self.y + 350))]

    def _texts(self, c, res, a, aa, rgb_k=None):
        draw_text(c, res, self.kicker, self.x, self.y - self.h / 2 + 220, 100, "cond", rgb_k or PLATE_MUTE, a, 0.16, "center")
        c.drawLine(self.x - self.w * 0.3, self.y - self.h / 2 + 285, self.x + self.w * 0.3, self.y - self.h / 2 + 285,
                   paint(rgb_k or PLATE_MUTE, 0.5 * a, stroke=7))
        sz = min(220, kit.fit(res, self.line, self.w * 0.86, "cond", 0.04))
        draw_text(c, res, self.line, self.x, self.y + 80, sz, "cond", rgb_k or PLATE_INK, a, 0.04, "center")
        if aa > 0:
            sz2 = min(180, kit.fit(res, self.accent, self.w * 0.86, "cond", 0.04))
            draw_text(c, res, self.accent, self.x, self.y + 350, sz2, "cond", rgb_k or TEAL_HI, aa, 0.04, "center")

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.05)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.t_in, 0.3))
        w = self.w
        x_rev = self.x - w / 2 + (w + 200) * u
        aa = a if self.accent_t is None else a * ramp(t, self.accent_t, 0.3)
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(self.x - w, self.y - self.h, x_rev, self.y + self.h))
        self._texts(c, res, a, aa)
        c.restore()
        if 0 < u < 1:                                               # the glowing edge just behind the laser, and the laser
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(x_rev - 160, self.y - self.h, x_rev, self.y + self.h))
            self._texts(c, res, a * 0.9, aa * 0.9, rgb_k=TEAL_HI)
            c.restore()
            _laser(c, x_rev, self.y + 120 + 90 * math.sin(u * 19), a * (1 - ramp(t, self.t_in + 0.26, 0.05)))


class LabelLit(Item):
    """A J plate lights up as the next chapter starts: its numeral turns teal (lit acrylic) and the plate's LED lights.
    LabelLit(x, y, t_in, numeral) (x, y = the plate's centre)."""
    z = 64

    def __init__(self, x, y, t_in, numeral, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.numeral = x, y, numeral

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - LABEL_W, self.y - LABEL_H, LABEL_W * 2, LABEL_H * 2)

    def cues(self):
        return [("pop", self.t_in, 0.45, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.12)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - LABEL_W / 2, self.y - LABEL_H / 2, LABEL_W, LABEL_H)
        g = paint(TEAL, 0.35 * a, blur=40)
        draw_text(c, res, self.numeral, R.left() + 260, self.y + 210, 600, "cond", TEAL, 0.45 * a, 0.02, "left")
        draw_text(c, res, self.numeral, R.left() + 260, self.y + 210, 600, "cond", TEAL_HI, a, 0.02, "left")
        kx, ky = R.right() - 220, R.top() + 220
        c.drawCircle(kx, ky, 110, g)
        c.drawCircle(kx, ky, 34, paint(TEAL_HI, a))
        c.drawCircle(kx - 9, ky - 9, 11, paint((255, 255, 255), 0.9 * a))
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            c.drawRoundRect(R.makeOutset(30 + 180 * (1 - fl), 30 + 180 * (1 - fl)), 60, 60, paint(TEAL, 0.5 * fl, stroke=22))


# ====================================================================== the units: blocks, shops, figures

class BlockTower(Item):
    """A stack of massing blocks, ONE BLOCK = $1 BILLION: pencil outlines from t_in (laid out), the blocks set down
    one by one from fill_t over dur (each drops a little and settles); n may end on a fraction (10.44: the top block
    is a 0.44 slab). BlockTower(x, y, n, s, t_in, mat='teal', fill_t=None, dur=0.6, ghost=True)
      x, y = the bottom block's front-face bottom-left. top_xy() = the top's front-face top-left; width()."""
    z = 30

    def __init__(self, x, y, n, s, t_in, mat="teal", fill_t=None, dur=0.6, ghost=True, gap=None, restyle=(),
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.s, self.mat, self.dur, self.ghost = x, y, n, s, mat, dur, ghost
        self.fill_t = t_in if fill_t is None else fill_t
        self.gap = s * 0.05 if gap is None else gap
        self.restyle = sorted(restyle, key=lambda q: q[0])          # [(t, mat)]: re-style the whole stack at t

    def count(self):
        return int(math.ceil(self.n - 1e-9))

    def width(self):
        return self.s * (1 + DEPTH[0])

    def height(self):
        return self.n * self.s + (self.count() - 1) * self.gap + abs(DEPTH[1]) * self.s

    def block_y(self, i):
        return self.y - i * (self.s + self.gap)

    def top_xy(self):
        i = self.count() - 1
        hf = self.n - i
        return self.x, self.block_y(i) - self.s * hf

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 200, self.y - self.height() - self.s * 1.6 - 200, self.x + self.width() + 400, self.y + 300)

    def cues(self):
        return [("ticks", self.fill_t, 0.45, {})] if (self.sfx and self.fill_t > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        mat = self.mat
        for (tr, m) in self.restyle:
            if t >= tr:
                mat = m
        n = self.count()
        # one ground shadow for the stack (the lamp is up-left): a strip behind it, as tall as what is set down
        k_set = sum(1 for i in range(n) if t >= self.fill_t + self.dur * (i / max(1, n)))
        if k_set:
            hset = min(self.n, k_set) * (self.s + self.gap)
            L_ = hset * 0.30
            dx, dy = DEPTH[0] * self.s, DEPTH[1] * self.s
            Sh = skia.Path(); Sh.moveTo(self.x + self.s, self.y); Sh.lineTo(self.x + self.s + L_, self.y + self.s * 0.06)
            Sh.lineTo(self.x + self.s + L_ + dx, self.y + self.s * 0.06 + dy); Sh.lineTo(self.x + self.s + dx, self.y + dy); Sh.close()
            c.drawPath(Sh, paint((0, 0, 0), 0.16 * a, blur=self.s * 0.08))
        for i in range(n):
            hf = min(1.0, self.n - i)
            yb = self.block_y(i)
            ts = self.fill_t + self.dur * (i / max(1, n))
            if t < ts:
                if self.ghost:
                    draw_block(c, self.x, yb, self.s, "ghost", a, hfrac=hf)
                continue
            u = ramp(t, ts, 0.22)
            drop = (1 - ease_out_back(u, 1.2)) * self.s * 0.9
            draw_block(c, self.x, yb - drop, self.s, mat, a * min(1.0, u * 2.5), hfrac=hf, seed=i, shadow=False)


class BlockField(Item):
    """A grid of massing blocks in cabinet view (ONE BLOCK = $1 BILLION): `n` blocks (the last may be a fraction),
    `cols` a row, rows receding up-right; drawn back to front. Pencil outlines from t_in; set down (risen) from rise_t
    over rise_dur in a wave from the front-left; lifts=[(t, lo, hi, style)] restyle block ranges (0-based, floats):
    style 'lift' = raised by a third of a block with a teal outline (and the block's material), 'lit' = white, raised a
    little, a teal outline; 'fade' = greyed and half transparent; 'dim' = greyed; a material name = repainted. BlockField(x, y, n, cols, s, t_in, rise_t, rise_dur=1.0, mat='foam', gap=None)
      x, y = the FRONT row's first block's front-face bottom-left. cell(i) = (x, y) of block i."""
    z = 30

    def __init__(self, x, y, n, cols, s, t_in, rise_t=None, rise_dur=1.0, mat="foam", gap=None, lifts=(), t_out=None,
                 z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cols, self.s, self.mat = x, y, n, cols, s, mat
        self.rise_t = t_in if rise_t is None else rise_t
        self.rise_dur = rise_dur
        self.gap = s * 0.22 if gap is None else gap
        self.lifts = sorted(lifts, key=lambda q: q[0])
        self.rows = int(math.ceil(n / cols))

    def cell(self, i):
        col, row = i % self.cols, i // self.cols
        step = self.s + self.gap
        return (self.x + col * step + row * DEPTH[0] * step, self.y + row * DEPTH[1] * step)

    def extent(self):
        """(l, t, r, b) of the whole field (risen, unlifted)."""
        step = self.s + self.gap
        x1 = self.x + self.cols * step + (self.rows - 1) * DEPTH[0] * step + DEPTH[0] * self.s
        y0 = self.y + (self.rows - 1) * DEPTH[1] * step - self.s * (1 - DEPTH[1])
        return self.x, y0, x1, self.y

    def bounds(self, res):
        l, t, r, b = self.extent()
        return skia.Rect.MakeLTRB(l - 300, t - self.s * 1.2 - 300, r + 300, b + 300)

    def cues(self):
        out = [("ticks", self.rise_t, 0.4, {})] if self.rise_t > 0.05 else []
        out += [("pop", tl, 0.4, {}) for (tl, lo, hi, st) in self.lifts if tl > 0.05]
        return out if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        N = int(math.ceil(self.n - 1e-9))
        diag = max(1, self.cols + self.rows)
        for row in range(self.rows - 1, -1, -1):
            for col in range(self.cols):
                i = row * self.cols + col
                if i >= N:
                    continue
                wf = min(1.0, self.n - i)
                x, y = self.cell(i)
                ts = self.rise_t + self.rise_dur * ((col + row) / diag)
                if t < ts:
                    draw_block(c, x, y, self.s, "ghost", a, wfrac=wf)
                    continue
                mat, lift, outline, aa = self.mat, 0.0, None, a
                for (tl, lo, hi, st) in self.lifts:
                    if t >= tl and lo - 1e-9 <= i < hi:
                        k = ease_out_back(ramp(t, tl, 0.3), 1.3)
                        if st == "lift":
                            lift, outline = self.s * 0.34 * k, TEAL
                        elif st == "lit":
                            lift, outline, mat = self.s * 0.10 * k, TEAL, "white"
                        elif st == "fade":
                            mat, aa = "dim", a * (1 - 0.55 * ramp(t, tl, 0.4))
                        elif st == "drop":
                            lift, outline = 0.0, None
                        else:
                            mat = st
                u = ramp(t, ts, 0.25)
                hf = 0.08 + 0.92 * ease_out_back(u, 1.3)
                draw_block(c, x, y - lift, self.s, mat, aa, hfrac=hf, wfrac=wf, seed=i, outline=outline)


class ShopGrid(Item):
    """A grid of tiny restaurant models (ONE MODEL = 1% OF THE RESTAURANTS), cabinet view, rows receding up-right.
    ShopGrid(x, y, n, cols, s, t_in, fills=[(t, lo, hi, style, dur)], pitch=None)
      style: 'ghost' (pencil outline waiting), 'wood' (franchised), 'white' (run by McDonald's), 'dim', 'ring' (white
      with a teal ring). x, y = the front row's first model's front bottom-left. cell(i)."""
    z = 30

    def __init__(self, x, y, n, cols, s, t_in, fills=(), pitch=None, row_pitch=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cols, self.s = x, y, n, cols, s
        self.pitch = pitch or s * 1.32
        self.row_pitch = row_pitch or s * 0.62
        self.rows = int(math.ceil(n / cols))
        self.N = int(math.ceil(n - 1e-9))
        ev = [[] for _ in range(self.N)]
        for (tf, lo, hi, style, dur) in sorted(fills, key=lambda f: f[0]):
            for i in range(int(math.floor(lo)), int(math.ceil(hi))):
                if 0 <= i < self.N:
                    f1 = min(hi, i + 1) - i
                    ts = tf + dur * ((i - lo) / max(1e-6, hi - lo))
                    ev[i].append((ts, style, f1))
        self.ev = [sorted(e, key=lambda q: q[0]) for e in ev]

    def cell(self, i):
        col, row = i % self.cols, i // self.cols
        return self.x + col * self.pitch + row * self.row_pitch * 0.55, self.y - row * self.row_pitch

    def extent(self):
        x1 = self.x + self.cols * self.pitch + self.rows * self.row_pitch * 0.55
        return self.x, self.y - self.rows * self.row_pitch - self.s * 0.6, x1, self.y

    def bounds(self, res):
        l, t, r, b = self.extent()
        return skia.Rect.MakeLTRB(l - 300, t - 300, r + 300, b + 300)

    def cues(self):
        return []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        for row in range(self.rows - 1, -1, -1):
            for col in range(self.cols):
                i = row * self.cols + col
                if i >= self.N:
                    continue
                st, last, f1 = None, None, 1.0
                for (ts, style, ff) in self.ev[i]:
                    if ts > t:
                        break
                    st, last, f1 = style, ts, ff
                if st is None or st == "none":
                    continue
                x, y = self.cell(i)
                pop = 1.0 + 0.25 * (1 - ease_out_cubic(ramp(t, last, 0.25))) if st != "ghost" else 1.0
                c.save()
                if pop > 1.001:
                    c.translate(x + self.s / 2, y); c.scale(pop, pop); c.translate(-x - self.s / 2, -y)
                if f1 < 0.999:
                    c.clipRect(skia.Rect.MakeLTRB(x - self.s, y - self.s * 2, x + self.s * f1, y + self.s))
                if st == "ring":
                    draw_shop(c, x, y, self.s, "white", a, seed=i, ring=TEAL)
                else:
                    draw_shop(c, x, y, self.s, st, a, seed=i)
                c.restore()


class FigureRow(Item):
    """A row of architect's scale figures (ONE FIGURE = 100,000 PEOPLE): n figures (may end on a fraction) standing on
    a base line, pencil outlines from t_in, standing up one by one from stand_t over dur.
    FigureRow(x, y, n, h, t_in, mat='wood', stand_t=None, dur=0.8, pitch=None)  (x, y = the first figure's feet)"""
    z = 30

    def __init__(self, x, y, n, h, t_in, mat="wood", stand_t=None, dur=0.8, pitch=None, ghost=True, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.h, self.mat, self.dur, self.ghost = x, y, n, h, mat, dur, ghost
        self.stand_t = t_in if stand_t is None else stand_t
        self.pitch = pitch or h * 0.42

    def count(self):
        return int(math.ceil(self.n - 1e-9))

    def end_x(self):
        return self.x + (self.n - 0.5) * self.pitch

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.h, self.y - self.h * 1.3, self.x + self.count() * self.pitch + self.h, self.y + 200)

    def cues(self):
        return [("ticks", self.stand_t, 0.4, {})] if (self.sfx and self.stand_t > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        n = self.count()
        for i in range(n):
            f = min(1.0, self.n - i)
            x = self.x + i * self.pitch
            ts = self.stand_t + self.dur * (i / max(1, n))
            if t < ts:
                if self.ghost:
                    draw_figure(c, x, self.y, self.h, "ghost", a, seed=i, f=f)
                continue
            u = ease_out_back(ramp(t, ts, 0.22), 1.4)
            c.save(); c.translate(x, self.y); c.scale(1.0, max(0.02, u)); c.translate(-x, -self.y)
            draw_figure(c, x, self.y, self.h, self.mat, a, seed=i, f=f)
            c.restore()


class SitePlate(Item):
    """A small restaurant model on a site plate (cabinet view): the plate's material says who holds the land
    ('teal' = McDonald's, 'wood' = the franchisee / partner, 'ghost'). lit_t: pale ('dim') until then.
    SitePlate(x, y, w, t_in, mat='teal', lit_t=None)  (x, y = the plate's front-left corner)"""
    z = 30

    def __init__(self, x, y, w, t_in, mat="teal", lit_t=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.mat, self.lit_t = x, y, w, mat, lit_t

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 200, self.y - self.w, self.x + self.w * 1.5, self.y + 200)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        lit = self.lit_t is None or t >= self.lit_t
        mat = self.mat if lit else "dim"
        w = self.w
        th = w * 0.08
        dx, dy = DEPTH[0] * w * 0.55, DEPTH[1] * w * 0.55
        T = skia.Path(); T.moveTo(self.x, self.y - th); T.lineTo(self.x + dx, self.y - th + dy); T.lineTo(self.x + w + dx, self.y - th + dy)
        T.lineTo(self.x + w, self.y - th); T.close()
        F = skia.Rect.MakeLTRB(self.x, self.y - th, self.x + w, self.y)
        front, top, side, edge = MATS[mat]
        c.save(); c.translate(w * 0.04, w * 0.05); c.drawPath(T, paint((0, 0, 0), 0.18 * a)); c.restore()
        c.drawPath(T, paint(top, a)); c.drawRect(F, paint(front, a))
        c.drawPath(T, paint(_shade(side, 0.8), 0.5 * a, stroke=max(2.0, w * 0.01)))
        draw_shop(c, self.x + w * 0.24, self.y - th + dy * 0.45, w * 0.46, "white" if lit else "dim", a)
        if lit and self.lit_t is not None:
            fl = 1 - ramp(t, self.lit_t, 0.5)
            if fl > 0:
                c.drawPath(T, paint(TEAL_HI if mat == "teal" else WOOD_HI, 0.6 * fl, stroke=w * 0.03))


class Parcel(Item):
    """A strip of land for an amount on one honest scale: a thin slab (cabinet view) in a material that grows from the
    left at grow_t over dur; a pencil outline of its full length from t_in. Parcel(x, y, length, h, t_in, mat='teal',
    grow_t=None, dur=0.6)  (x, y = its front-left bottom corner; h = its front face height)"""
    z = 25

    def __init__(self, x, y, length, h, t_in, mat="teal", grow_t=None, dur=0.6, ghost=True, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.length, self.h, self.mat, self.dur, self.ghost = x, y, length, h, mat, dur, ghost
        self.grow_t = t_in if grow_t is None else grow_t

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 200, self.y - self.h * 3 - 200, self.x + self.length + self.h * 2 + 200, self.y + 200)

    def cues(self):
        return [("slide", self.grow_t, 0.4, {})] if (self.sfx and self.grow_t > 0.05) else []

    def _slab(self, c, L, mat, a):
        h = self.h
        d = h * 1.4
        dx, dy = DEPTH[0] * d, DEPTH[1] * d
        F = skia.Path(); F.addRect(skia.Rect.MakeLTRB(self.x, self.y - h, self.x + L, self.y))
        T = skia.Path(); T.moveTo(self.x, self.y - h); T.lineTo(self.x + dx, self.y - h + dy); T.lineTo(self.x + L + dx, self.y - h + dy)
        T.lineTo(self.x + L, self.y - h); T.close()
        S = skia.Path(); S.moveTo(self.x + L, self.y); S.lineTo(self.x + L + dx, self.y + dy); S.lineTo(self.x + L + dx, self.y - h + dy)
        S.lineTo(self.x + L, self.y - h); S.close()
        if mat == "ghost":
            p = paint(GHOST, 0.9 * a, stroke=max(4.0, h * 0.05)); p.setPathEffect(skia.DashPathEffect.Make([h * 0.3, h * 0.2], 0))
            c.drawPath(F, p); c.drawPath(T, p); c.drawPath(S, p)
            return
        front, top, side, edge = MATS[mat]
        c.save(); c.translate(h * 0.25, h * 0.3); c.drawPath(F, paint((0, 0, 0), 0.15 * a)); c.restore()
        c.drawPath(S, paint(side, a)); c.drawPath(T, paint(top, a)); c.drawPath(F, paint(front, a))
        c.drawLine(self.x, self.y - h, self.x + L, self.y - h, paint(edge, 0.8 * a, stroke=max(2.0, h * 0.04)))
        ep = paint(_shade(side, 0.8), 0.5 * a, stroke=max(1.5, h * 0.02))
        c.drawPath(F, ep); c.drawPath(T, ep); c.drawPath(S, ep)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        if self.ghost and t < self.grow_t + self.dur:
            self._slab(c, self.length, "ghost", a)
        u = ease_out_cubic(ramp(t, self.grow_t, self.dur))
        if u > 0:
            self._slab(c, max(1.0, self.length * u), self.mat, a)


# ====================================================================== paper, tickets, photo mounts

class PaperTable(Item):
    """A sheet of paper with a typeset table (a RECREATION of a filing's figures: the numbers only, in this film's own
    labels): a header, a sub-header, rows (label left, value right) with thin rules, two strips of tape; rows light in
    turn (a teal highlighter) at hl=[(t, row_index[, t_off])] (t_off: that highlight fades again). rows=[(label, value, bold)].
    PaperTable(x, y, w, t_in, header, sub, rows, row_h=120, size=78, hl=(), note=None, rot=0)  (x, y = centre top)"""
    z = 12

    def __init__(self, x, y, w, t_in, header, sub, rows, row_h=118, size=76, hl=(), note=None, rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.header, self.sub, self.rows = x, y, w, header, sub, rows
        self.row_h, self.size, self.hl, self.note, self.rot = row_h, size, sorted(hl), note, rot
        self.top_pad = 330
        self.h = self.top_pad + len(rows) * row_h + (150 if note else 70)

    def row_y(self, i):
        """baseline y of row i (unrotated)"""
        return self.y + self.top_pad + (i + 1) * self.row_h - self.row_h * 0.30

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - 300, self.w + 600, self.h + 600)

    def cues(self):
        return [("marker", h_[0], 0.4, {}) for h_ in self.hl if h_[0] > 0.05] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y, self.w, self.h)
        c.drawRect(R.makeOffset(22, 36), paint((0, 0, 0), 0.30 * a, blur=26))
        c.drawRect(R, paint(PAPER, a))
        L, Rr = R.left() + 110, R.right() - 110
        draw_text(c, res, self.header, L, self.y + 150, 96, "cond", PAPER_INK, a, 0.06, "left")
        draw_text(c, res, self.sub, L, self.y + 245, 64, "cond", MUTE, a, 0.08, "left")
        c.drawLine(L, self.y + 290, Rr, self.y + 290, paint(PAPER_INK, 0.8 * a, stroke=6))
        for i, (lab, val, bold) in enumerate(self.rows):
            yb = self.row_y(i)
            for h_ in self.hl:
                th, ih = h_[0], h_[1]
                if ih == i and t >= th:
                    u = ease_out_cubic(ramp(t, th, 0.35))
                    off = (1 - ramp(t, h_[2], 0.5)) if len(h_) > 2 else 1.0
                    if off <= 0:
                        continue
                    hp = paint(TEAL, 0.30 * a * off); hp.setBlendMode(skia.BlendMode.kMultiply)
                    c.drawRect(skia.Rect.MakeLTRB(L - 30, yb - self.size * 0.95, L - 30 + (Rr - L + 60) * u, yb + self.size * 0.30), hp)
            col = PAPER_INK if not bold else (10, 12, 16)
            draw_text(c, res, lab, L + (0 if bold else 40), yb, self.size, "serif", col, a, 0.0, "left")
            draw_text(c, res, val, Rr, yb, self.size, "serif", col, a, 0.0, "right")
            c.drawLine(L, yb + self.row_h * 0.30, Rr, yb + self.row_h * 0.30, paint(GHOST, 0.9 * a, stroke=4 if not bold else 7))
        if self.note:
            draw_text(c, res, self.note, L, R.bottom() - 60, 56, "cond", MUTE, a, 0.08, "left")
        for (tx, ty, rr) in ((R.left() + 60, self.y - 10, -14), (R.right() - 60, self.y - 10, 12)):
            c.save(); c.translate(tx, ty); c.rotate(rr)
            c.drawRect(skia.Rect.MakeXYWH(-150, -45, 300, 90), paint(TAPE, 0.78 * a))
            c.restore()
        c.restore()


class Ticket(Item):
    """A teal ticket (a tease for a later chapter) that drops in at t_in: a rounded card with a punched hole and a
    string, white type. Ticket(x, y, w, h, t_in, line, sub='', rot=-2)  (x, y = centre)"""
    z = 40

    def __init__(self, x, y, w, h, t_in, line, sub="", rot=-2.0, size=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.line, self.sub, self.rot = x, y, w, h, line, sub, rot
        self.size = size or h * 0.42

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 2, self.w * 2, self.h * 4)

    def cues(self):
        return [("pop", self.t_in, 0.5, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.35)
        a = self.fade(t) * min(1.0, u * 3)
        if a <= 0:
            return
        k = ease_out_back(u, 1.5)
        c.save(); c.translate(self.x, self.y - (1 - k) * self.h * 0.8); c.rotate(self.rot * k)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRoundRect(R.makeOffset(18, 28), 30, 30, paint((0, 0, 0), 0.35 * a, blur=20))
        c.drawRoundRect(R, 30, 30, paint(TEAL, a))
        c.drawRoundRect(R.makeInset(26, 26), 18, 18, paint(TEAL_HI, 0.6 * a, stroke=6))
        hx = R.left() + self.h * 0.36
        c.drawCircle(hx, 0, self.h * 0.10, paint(FOAM, a))
        c.drawCircle(hx, 0, self.h * 0.10, paint(TEAL_DK, a, stroke=6))
        tx = hx + self.h * 0.26
        maxw = R.right() - 50 - tx
        sz = min(self.size, kit.fit(res, self.line, maxw, "cond", 0.04))
        draw_text(c, res, self.line, tx, (self.size * 0.36 if not self.sub else -self.h * 0.02), sz, "cond", (255, 255, 255), a, 0.04, "left")
        if self.sub:
            ssz = min(self.size * 0.56, kit.fit(res, self.sub, maxw, "cond", 0.08))
            draw_text(c, res, self.sub, tx, self.h * 0.30, ssz, "cond", (214, 250, 246), a, 0.08, "left")
        c.restore()


class Mount(Item):
    """A white photo mount with a soft shadow, drawn under a Print (z 4). Mount(x, y, w, h, t_in, rot=0, pad=46)
    (x, y = centre; w, h = the photo's size; the border adds pad)"""
    z = 4

    def __init__(self, x, y, w, h, t_in, rot=0.0, pad=46, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h, self.rot, self.pad = x, y, w, h, rot, pad

    def bounds(self, res):
        R = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2 - self.pad, -self.h / 2 - self.pad, self.w + 2 * self.pad, self.h + 2 * self.pad)
        c.drawRect(R.makeOffset(20, 34), paint((0, 0, 0), 0.38 * a, blur=28))
        c.drawRect(R, paint((252, 252, 250), a))
        c.restore()


class Tape(Item):
    """Two strips of masking tape over a mounted photo's top corners (z above the Print).
    Tape(x, y, w, h, t_in, rot=0)  (the photo's centre and size)"""
    z = 14

    def __init__(self, x, y, w, h, t_in, rot=0.0, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot

    def bounds(self, res):
        R = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        for (tx, ty, rr) in ((-self.w / 2 + 40, -self.h / 2 + 10, -38), (self.w / 2 - 40, -self.h / 2 + 10, 38)):
            c.save(); c.translate(tx, ty); c.rotate(rr)
            c.drawRect(skia.Rect.MakeXYWH(-130, -38, 260, 76), paint(TAPE, 0.80 * a))
            c.drawRect(skia.Rect.MakeXYWH(-130, -38, 260, 76), paint((255, 255, 255), 0.12 * a, stroke=4))
            c.restore()
        c.restore()


# ====================================================================== copied from L026 (via L025 / L024 / L023), recoloured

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


class Bracket(Item):
    """A bracket drawn on left -> right: a line from x0 to x1 at y with end ticks `tick` long (positive = ticks point
    down, negative = up). Bracket(x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=TEAL)"""
    z = 55

    def __init__(self, x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=TEAL, t_out=None, z=None, sfx=True):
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


class Marker(Item):
    """A highlight over a phrase on paper (teal, multiply blend so the type stays dark): a bar w x h centred at
    (x, y), swept left -> right from t_in over dur. Marker(x, y, w, h, t_in, dur=0.5, rot=0.0)"""
    z = 13

    def __init__(self, x, y, w, h, t_in, dur=0.5, rot=0.0, rgb=TEAL, alpha=0.35, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.dur, self.rot, self.rgb, self.alpha = x, y, w, h, dur, rot, rgb, alpha

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 200, self.y - self.h - 200, self.x + self.w / 2 + 200, self.y + self.h + 200)

    def cues(self):
        return [("marker", self.t_in, 0.7, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        p = paint(self.rgb, self.alpha * a); p.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-self.w / 2 - 12, -self.h / 2, (self.w + 24) * u, self.h), 10, 10), p)
        c.restore()


class LitTxt(kit.Txt):
    """kit Txt drawn in `dim_rgb` from t_in (an unlit label: a lot laid out on arrival, never half-empty) until
    lit_t, then lit to rgb over 0.3 s. LitTxt(text, x, y, size, t_in, lit_t, rgb=INK, dim_rgb=DIMTXT, **Txt_kwargs)"""

    def __init__(self, text, x, y, size, t_in, lit_t, rgb=INK, dim_rgb=DIMTXT, **k):
        super().__init__(text, x, y, size, t_in, rgb=rgb, **k)
        self.lit_t, self.lit_rgb, self.dim_rgb = lit_t, rgb, dim_rgb

    def draw(self, c, res, t):
        v = ramp(t, self.lit_t, 0.3)
        self.rgb = tuple(int(self.dim_rgb[i] + (self.lit_rgb[i] - self.dim_rgb[i]) * v) for i in range(3))
        super().draw(c, res, t)


class Ring(Item):
    """A plain circle (stroke) drawn on clockwise from 12 o'clock over dur: a mark round a figure.
    Ring(x, y, r, t_in, width=10, rgb=TEAL, dur=0.01, dash=None, ry=None)"""
    z = 20

    def __init__(self, x, y, r, t_in, width=10, rgb=TEAL, dur=0.01, dash=None, ry=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.wd, self.rgb, self.dur, self.dash = x, y, r, width, rgb, dur, dash
        self.ry = ry or r

    def bounds(self, res):
        R = max(self.r, self.ry) + self.wd + 100
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t) * min(1.0, ramp(t, self.t_in, 0.15) * 1.5)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        R = skia.Rect.MakeLTRB(self.x - self.r, self.y - self.ry, self.x + self.r, self.y + self.ry)
        if u >= 0.999:
            c.drawOval(R, p)
        else:
            c.drawArc(R, -90, 360 * u, False, p)


class Loop(Item):
    """A loop round a group of things that is a ROUNDED RECTANGLE with its own corner radii (where an ellipse would
    cross nearby text): drawn on clockwise from the top-left over dur. dash=(on, off) makes it a property line.
    Loop(x0, y0, x1, y1, t_in, radii=(tl, tr, br, bl), width=16, rgb=TEAL, dur=0.5, dash=None)"""
    z = 20

    def __init__(self, x0, y0, x1, y1, t_in, radii=(100, 100, 100, 100), width=16, rgb=TEAL, dur=0.5, dash=None,
                 t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.r = (x0, y0, x1, y1)
        self.radii, self.wd, self.rgb, self.dur, self.dash = radii, width, rgb, dur, dash

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 100, y0 - 100, x1 + 100, y1 + 100)

    def path(self):
        x0, y0, x1, y1 = self.r
        tl, tr, br, bl = self.radii
        p = skia.Path()
        p.moveTo(x0 + tl, y0)
        p.lineTo(x1 - tr, y0); p.arcTo(skia.Rect.MakeLTRB(x1 - 2 * tr, y0, x1, y0 + 2 * tr), -90, 90, False)
        p.lineTo(x1, y1 - br); p.arcTo(skia.Rect.MakeLTRB(x1 - 2 * br, y1 - 2 * br, x1, y1), 0, 90, False)
        p.lineTo(x0 + bl, y1); p.arcTo(skia.Rect.MakeLTRB(x0, y1 - 2 * bl, x0 + 2 * bl, y1), 90, 90, False)
        p.lineTo(x0, y0 + tl); p.arcTo(skia.Rect.MakeLTRB(x0, y0, x0 + 2 * tl, y0 + 2 * tl), 180, 90, False)
        return p

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t) * min(1.0, ramp(t, self.t_in, 0.15) * 1.5)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawPath(partial_path(self.path(), u), p)


class Ping(Item):
    """A teal pulse from a point (something lights, a hit lands): two expanding rings. Ping(x, y, t_in, r=260, rings=2)"""
    z = 48

    def __init__(self, x, y, t_in, r=260, rings=2, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.rings = x, y, r, rings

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
                c.drawCircle(self.x, self.y, rr, paint(TEAL, 0.8 * (1 - u), stroke=max(6.0, self.r * 0.07)))


class Check(Item):
    """A drawn tick mark (Bebas Neue has no check glyph). Check(x, y, size, t_in, rgb=TEAL_DEEP, width=None, dur=0.25)"""
    z = 50

    def __init__(self, x, y, size, t_in, rgb=TEAL_DEEP, width=None, dur=0.25, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.size, self.rgb, self.wd, self.dur = x, y, size, rgb, width or size * 0.14, dur

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.size, self.y - self.size, self.size * 2, self.size * 2)

    def cues(self):
        return [("pencil", self.t_in, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        s = self.size
        p = skia.Path(); p.moveTo(self.x - s * 0.42, self.y + s * 0.02); p.lineTo(self.x - s * 0.12, self.y + s * 0.32)
        p.lineTo(self.x + s * 0.45, self.y - s * 0.34)
        q = paint(self.rgb, a, stroke=self.wd); q.setStrokeCap(skia.Paint.kRound_Cap); q.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(partial_path(p, u), q)


class BlockWall(Item):
    """A wall of massing blocks stacked in rows (ONE BLOCK = $1 BILLION): `n` blocks (the last may be a fraction),
    `cols` a row, filled from the bottom-left, row by row upward, so every block is countable. Pencil outlines from
    t_in; set down (dropped in) row by row from rise_t over rise_dur; lits=[(t, lo, hi, style)] restyle block ranges
    (0-based, floats; a block may be split between two styles): 'lit' / 'lit:<material>' = that material (white by
    default), pulled a little toward the viewer, with a teal outline; 'dim' = the wall's material at alpha `dim_a`; a
    material name = repainted. BlockWall(x, y, n, cols, s, t_in, rise_t=None, rise_dur=1.0, mat='foam', gap=None)
      x, y = the bottom row's first block's front-face bottom-left. cell(i) = (x, y) of block i; top_y()."""
    z = 30

    def __init__(self, x, y, n, cols, s, t_in, rise_t=None, rise_dur=1.0, mat="foam", gap=None, lits=(), dim_a=0.85,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cols, self.s, self.mat, self.dim_a = x, y, n, cols, s, mat, dim_a
        self.rise_t = t_in if rise_t is None else rise_t
        self.rise_dur = rise_dur
        self.gap = s * 0.06 if gap is None else gap
        self.lits = sorted(lits, key=lambda q: q[0])
        self.rows = int(math.ceil(n / cols))

    def cell(self, i):
        col, row = i % self.cols, i // self.cols
        return self.x + col * (self.s + self.gap), self.y - row * (self.s + self.gap)

    def top_y(self):
        return self.y - self.rows * (self.s + self.gap) + DEPTH[1] * self.s

    def right_x(self):
        return self.x + self.cols * (self.s + self.gap) + DEPTH[0] * self.s

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 300, self.top_y() - self.s * 1.5 - 300, self.right_x() + 300, self.y + 300)

    def cues(self):
        out = [("ticks", self.rise_t, 0.4, {})] if self.rise_t > 0.05 else []
        out += [("pop", tl, 0.4, {}) for (tl, lo, hi, st) in self.lits if tl > 0.05 and st == "lit"]
        return out if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        N = int(math.ceil(self.n - 1e-9))
        for row in range(self.rows):
            for col in range(self.cols):
                i = row * self.cols + col
                if i >= N:
                    continue
                wf = min(1.0, self.n - i)
                x, y = self.cell(i)
                ts = self.rise_t + self.rise_dur * (row / max(1, self.rows)) + 0.05 * (col / self.cols)
                if t < ts:
                    draw_block(c, x, y, self.s, "ghost", a, wfrac=wf, shadow=False)
                    continue
                # the block's pieces: [(f0, f1, style, t_style)], later restyles paint over earlier ones
                segs = [(0.0, wf, None, None)]
                for (tl, lo, hi, st) in self.lits:
                    if t < tl or hi <= i or lo >= i + 1:
                        continue
                    f0, f1 = max(lo, i) - i, min(hi, i + 1) - i
                    new = []
                    for (a0, a1, s0, t0_) in segs:
                        if a1 <= f0 or a0 >= f1:
                            new.append((a0, a1, s0, t0_)); continue
                        if a0 < f0:
                            new.append((a0, f0, s0, t0_))
                        new.append((max(a0, f0), min(a1, f1), st, tl))
                        if a1 > f1:
                            new.append((f1, a1, s0, t0_))
                    segs = new
                u = ramp(t, ts, 0.22)
                drop = (1 - ease_out_back(u, 1.2)) * self.s * 0.8
                for (a0, a1, st, tl) in segs:
                    if a1 - a0 < 1e-4:
                        continue
                    mat, outline, aa, ox, oy = self.mat, None, a, 0.0, 0.0
                    if st is not None:
                        k = ease_out_back(ramp(t, tl, 0.3), 1.3)
                        if st.startswith("lit"):
                            mat = st.split(":")[1] if ":" in st else "white"
                            outline = TEAL if mat != "teal" else TEAL_HI
                            ox, oy = -DEPTH[0] * self.s * 0.35 * k, -DEPTH[1] * self.s * 0.35 * k
                        elif st == "dim":
                            aa = a * (1 - (1 - self.dim_a) * ramp(t, tl, 0.4))
                        else:
                            mat = st
                    draw_block(c, x + a0 * self.s + ox, y + oy - drop, self.s, mat, aa * min(1.0, u * 2.5),
                               wfrac=a1 - a0, seed=i, outline=outline, shadow=False)
