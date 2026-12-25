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
Written for L027 (stage 2: chapters II-III; nothing above changed):
    MATS 'wood_lt' (paler basswood: the initial fees) and 'white2' (white foam blocks that read on a white lot: its own
                  restaurants' money in ch2-3)
    SortBlocks    the same blocks re-sorted from one block-wall layout to another (2A: 1F's 26.9 into three piles; 3D: a
                  cost lifted off a wall, src_ghost leaves its pencil outlines); pieces of one block are drawn as one
    CutBar        a row of blocks cut by a teal laser, the right part sliding off (2C); already cut (2D); x_of(u)
    Magnifier     an architect's DETAIL callout: a teal ring, a dashed leader, a lens showing a source item x mag (2D)
    ScaleRule     an architect's scale rule (1 tick = 1 unit) with a teal acrylic inlay growing to a value; tenths (2E)
    Balance       a hanging balance with a block tower on each pan, tipping toward the heavier (2F)
    CostStack     a tower / wall of blocks whose costs are lifted off and set down aside (pencil outlines stay), with an
                  optional model tower crane doing the lifting (3A, 3B)
    Squeeze       a thin white slab with grey-card weights dropping onto it on their words, a teal pulse (3C)
    StruckIcon    a cost that is not there: a food / crew icon in a pencil box, struck through teal (3D)
    Column        a clear acrylic column = $1, filled with a material to a fraction; a restaurant model drops on top (3E)
    StackBar      a 100 % bar as a slab cut into materials, each piece set in on its word (3F)
Written for L027 (stage 3: chapters IV-V; one argument added to an old item, nothing else old changed):
    PaperTable    + vals=[t per row]: a row's value is a dotted blank until its t, then written in (5B: a form filled in)
    LotPlan       ONE restaurant's lot as a site model from above (building, drive-thru lane, parking, two streets at the
                  corner, a plain pole sign); the property line drawn over in teal and the land tinted at land_t (4A)
    QuoteCard     a quote card that turns over at flip_t: the quote + its attribution lines ON the card, a highlighter on
                  one attribution line (4B); card.back() = CardBack, the face-down card before the turn (no words)
    ParcelGrid    a grid of land parcels from above, each with a roof: land turns teal acrylic, roofs set on ('own'),
                  dashed teal lease outlines, legend swatches (4C)
    GroundPlate   a flat ground plate under a pile of blocks: teal acrylic (land it owns) or a dashed teal lease plate (4D)
    YearRoad      a road of years (grey-card segments on a teal site band, studs lit as a basswood car drives), the band
                  running on past the end, a three-way fork: same owner (the car drives on), a new one (a white car),
                  closed (a barrier) (4F)
    CarPark       the example's car park (ONE SPACE = $10,000 OF SALES): stall lines painted on, stalls painted by material
                  in column order (5A, 5D; a one-stall CarPark is a legend swatch)
    Chip          a small slab of a material with a label on its face, pale until lit (5B)
    Receipt       an adding-machine tape printing a calculation line by line ('plain', 'sum', 'key', 'rule', 'head') (5C)
    YearPlanner   a wall planner: 12 month tiles get rent/royalty strips, one month lifts out, one day lights (5E)
    PunchTicket   1B's teal ticket again, punched (a hole, the disc pops away) at punch_t (5E)
    draw_cost_icon, CostTray   small model icons of the franchisee's own costs (food, crew, power, fryer, tax, shield,
                  wrench, loan) on a basswood-rimmed tray, pale until their words (5F)
Written for L027 (stage 4: chapter VI and the finale; one material and new items, nothing above changed):
    MATS 'teal_lt' (pale teal acrylic: rent already signed, the minimum rents of 6B)
    DropBar       one figure in two years as a row of blocks on one scale: the 2020 loss lifts off at drop_t and leaves its
                  pencil outline, a dashed teal tick where 2019 ended (6A)
    FilingPage    a page of a filing, a RECREATION: grey rows of body copy, the one quoted passage typeset in serif and
                  highlighted line by line (6C)
    SaleColumn    one sale as a column of slabs (costs / McDonald's cut / the owner's margin), labels beside, heights gliding
                  between states (6D: ILLUSTRATIVE, no figures)
    Disc          a round grey-card disc (= 100 %) seen from above with a white wedge set in at lit_t (6E)
    LessonTab     a small black acrylic plate for a lesson: numeral + title, laid out as a ghost, set, its numeral lit (6E-6F)
    MonthBars     an example year: 12 thin basswood columns, laid out in pencil, set up in a sweep (6F)
    CostSlabs     fixed costs as grey-card slabs sliding in, stacked from a base, labels on the face or beside (6F)
    RouteRun      (finale) a glow of teal light running the whole route, leaving it lit brighter
    LotGlow       (finale) teal outlines glowing round some lots seen from far away, with an optional pulse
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
    PaperTable(x, y, w, t_in, header, sub, rows, row_h=120, size=78, hl=(), note=None, rot=0)  (x, y = centre top)
    vals=[t or None per row] (stage 3): a row's value is a dotted blank until its t, then written in (a form filled in)."""
    z = 12

    def __init__(self, x, y, w, t_in, header, sub, rows, row_h=118, size=76, hl=(), note=None, rot=0.0, t_out=None, z=None, sfx=True,
                 vals=None):
        super().__init__(t_in, t_out, z, sfx)
        self.vals = vals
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
            tv = self.vals[i] if (self.vals and i < len(self.vals)) else None
            if tv is not None and t < tv:
                dp = paint(GHOST, 0.9 * a, stroke=5); dp.setPathEffect(skia.DashPathEffect.Make([6.0, 14.0], 0))
                c.drawLine(Rr - (Rr - L) * 0.42, yb, Rr, yb, dp)
            else:
                rv = None if tv is None else len(val) * ramp(t, tv, 0.35) + 0.999
                draw_text(c, res, val, Rr, yb, self.size, "serif", col, a, 0.0, "right", reveal=rv)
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


# ====================================================================== stage 2 (chapters II-III)

MATS["wood_lt"] = ((236, 210, 168), (246, 228, 196), (192, 158, 108), (252, 240, 216))   # paler basswood: initial fees
MATS["white2"] = ((221, 222, 218), (250, 250, 247), (165, 167, 163), (255, 255, 255))  # white foam blocks that read on a white lot


class _Lay:
    """A block-wall layout: x, y = the first block's front-face bottom-left; filled left -> right, bottom -> top, `cols`
    a row; s = block size, gap. vertical=True (a one-column tower): a fraction of a block is a lower slab (hfrac),
    otherwise a narrower block (wfrac)."""

    def __init__(self, x, y, cols, s, gap):
        self.x, self.y, self.cols, self.s, self.gap = x, y, cols, s, gap
        self.vertical = cols == 1

    def cell(self, i):
        col, row = i % self.cols, i // self.cols
        return self.x + col * (self.s + self.gap), self.y - row * (self.s + self.gap)

    def piece(self, u0, u1):
        """(x, y, wfrac, hfrac) of the stretch [u0, u1) inside one block (u0, u1 in blocks, same block)."""
        i = int(math.floor(u0 + 1e-9))
        x, y = self.cell(i)
        f0, f1 = u0 - i, u1 - i
        if self.vertical:
            return x, y - f0 * self.s, 1.0, f1 - f0
        return x + f0 * self.s, y, f1 - f0, 1.0


def _cuts(a, b, extra=()):
    """[a, b) cut at every whole number and at `extra` points inside it."""
    pts = {a, b} | {float(k) for k in range(int(math.floor(a)) + 1, int(math.ceil(b)))} | {p for p in extra if a < p < b}
    pts = sorted(pts)
    return [(pts[k], pts[k + 1]) for k in range(len(pts) - 1) if pts[k + 1] - pts[k] > 1e-6]


class SortBlocks(Item):
    """The same blocks re-sorted (ONE BLOCK = $1 BILLION): each segment of money moves from one block-wall layout to
    another. segs=[(mat, amount, src_lay, src_at, dst_lay, dst_at)] (lay = (x, y, cols, s, gap); at = where the segment
    starts in that layout, in blocks); pieces are cut at both layouts' block edges. Until its move a piece sits at src
    (with a teal outline when src_outline, as lot 1F lit them); it flies in an arc (lift px) over dur, the pieces
    staggered over `stagger` s from t_move; dst_ghost draws the destination's pencil outlines from t_in until each piece
    lands; src_ghost leaves pencil outlines where a piece was (a cost taken off). SortBlocks(segs, t_in, t_move, dur=0.65,
    stagger=0.9, lift=260)"""
    z = 30

    def __init__(self, segs, t_in, t_move, dur=0.65, stagger=0.9, lift=260, src_outline=True, dst_ghost=True, src_ghost=False,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.t_move, self.dur, self.lift, self.src_outline, self.dst_ghost = t_move, dur, lift, src_outline, dst_ghost
        self.src_ghost = src_ghost
        self.pieces = []                       # (mat, src (x, y, wf, hf), dst (x, y, wf, hf), s, seed)
        sk, dk = [], []                        # the source / destination block each piece belongs to
        for k, (mat, amt, sl, sa, dl, da) in enumerate(segs):
            S, D = _Lay(*sl), _Lay(*dl)
            # cut [0, amt) where either layout crosses a block edge
            ext = [math.ceil(sa) - sa + j for j in range(int(amt) + 2)] + [math.ceil(da) - da + j for j in range(int(amt) + 2)]
            pts = sorted({0.0, amt} | {q for q in ext if 1e-6 < q < amt - 1e-6})
            for (u0, u1) in zip(pts[:-1], pts[1:]):
                self.pieces.append((mat, S.piece(sa + u0, sa + u1), D.piece(da + u0, da + u1), S.s, k * 31 + int(u0)))
                sk.append((id(sl), math.floor(sa + u0 + 1e-9), mat))
                dk.append((id(dl), math.floor(da + u0 + 1e-9), mat))
        n = len(self.pieces)
        # pieces of one source block leave together; pieces of one block (at rest) are drawn as one block, no seam
        groups = sorted({g for g in sk}, key=lambda g: min((self.pieces[j][1][0], -self.pieces[j][1][1]) for j in range(n) if sk[j] == g))
        rank = {g: r for r, g in enumerate(groups)}
        self.ts = [t_move + stagger * rank[sk[j]] / max(1, len(groups) - 1) for j in range(n)]
        self.sgrp, self.dgrp = {}, {}
        for j in range(n):
            self.sgrp.setdefault(sk[j], []).append(j)
            self.dgrp.setdefault(dk[j], []).append(j)
        xs = [p[q][0] for p in self.pieces for q in (1, 2)]
        ys = [p[q][1] for p in self.pieces for q in (1, 2)]
        self.bb = (min(xs) - 300, min(ys) - 700, max(xs) + 400, max(ys) + 200)

    @staticmethod
    def _merge(geoms):
        """one (x, y, wf, hf) for pieces that tile one block side by side (or stacked, in a tower)"""
        x0 = min(g[0] for g in geoms)
        if all(abs(g[1] - geoms[0][1]) < 1e-6 for g in geoms):
            return x0, geoms[0][1], sum(g[2] for g in geoms), geoms[0][3]
        return x0, max(g[1] for g in geoms), geoms[0][2], sum(g[3] for g in geoms)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(*self.bb)

    def cues(self):
        return [("ticks", self.t_move, 0.45, {})] if (self.sfx and self.t_move > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        if self.dst_ghost:
            for g, js in self.dgrp.items():
                if any(t < self.ts[j] + self.dur for j in js):
                    x, y, wf, hf = self._merge([self.pieces[j][2] for j in js])
                    draw_block(c, x, y, self.pieces[js[0]][3], "ghost", a * 0.9, hfrac=hf, wfrac=wf, shadow=False)
        if self.src_ghost:
            for g, js in self.sgrp.items():
                if all(t >= self.ts[j] for j in js):
                    x, y, wf, hf = self._merge([self.pieces[j][1] for j in js])
                    draw_block(c, x, y, self.pieces[js[0]][3], "ghost", a * 0.95, hfrac=hf, wfrac=wf, shadow=False)
        live = []
        done = set()
        for grp, key in ((self.sgrp, 0.0), (self.dgrp, 1.0)):       # whole blocks at rest (before / after the move)
            for g, js in grp.items():
                us = [ease_in_out(ramp(t, self.ts[j], self.dur)) for j in js]
                if len(js) > 1 and all(abs(u - key) < 1e-9 for u in us):
                    x, y, wf, hf = self._merge([self.pieces[j][1 if key == 0.0 else 2] for j in js])
                    mat, s, seed = self.pieces[js[0]][0], self.pieces[js[0]][3], self.pieces[js[0]][4]
                    ol = (TEAL_HI if mat == "teal" else TEAL) if (self.src_outline and key == 0.0) else None
                    live.append((y, x, mat, wf, hf, s, seed, ol, key))
                    done.update(js)
        for j, (mat, src, dst, s, seed) in enumerate(self.pieces):
            if j in done:
                continue
            u = ease_in_out(ramp(t, self.ts[j], self.dur))
            x = src[0] + (dst[0] - src[0]) * u
            y = src[1] + (dst[1] - src[1]) * u - self.lift * math.sin(math.pi * u)
            wf = src[2] + (dst[2] - src[2]) * u
            hf = src[3] + (dst[3] - src[3]) * u
            ol = None
            if self.src_outline and u < 1.0:
                ol = TEAL_HI if mat == "teal" else TEAL
            live.append((y, x, mat, wf, hf, s, seed, ol, u))
        live.sort(key=lambda q: (-round(q[0], 1), q[1]))
        for (y, x, mat, wf, hf, s, seed, ol, u) in live:
            oa = a * (1.0 - ease_out_cubic(clamp((u - 0.85) / 0.15))) if ol is not None else a
            draw_block(c, x, y, s, mat, a, hfrac=hf, wfrac=wf, seed=seed, shadow=False)
            if ol is not None and oa > 0:
                draw_block(c, x, y, s, mat, oa, hfrac=hf, wfrac=wf, seed=seed, shadow=False, outline=ol)


class CutBar(Item):
    """A bar of massing blocks in ONE row (ONE BLOCK = $1 BILLION), materials by range: ranges=[(mat, a, b)] (in blocks,
    0-based). At t_cut a teal laser runs down through position `cut` (a block may be cut in two); from t_slide the part
    right of the cut slides `slide` px to the right. outlines=[(t, a, b, rgb)] outline a stretch (a sliver to notice).
    t_cut < t_in: already cut and apart. CutBar(x, y, ranges, s, t_in, gap=8, cut=None, t_cut=None, t_slide=None,
    slide=300)  (x, y = the first block's front-face bottom-left). x_of(u, t) = world x of position u."""
    z = 30

    def __init__(self, x, y, ranges, s, t_in, gap=8, cut=None, t_cut=None, t_slide=None, slide=300, outlines=(), t_out=None,
                 z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.ranges, self.s, self.gap = x, y, ranges, s, gap
        self.cut, self.t_cut, self.slide = cut, t_cut, slide
        self.t_slide = t_slide if t_slide is not None else (t_cut + 0.35 if t_cut is not None else None)
        self.outlines = list(outlines)
        self.n = max(b for (_, _, b) in ranges)
        pts = [cut] if cut is not None else []
        pts += [a for (_, a, _) in ranges] + [b for (_, _, b) in ranges]
        self.pieces = []
        for (mat, a, b) in ranges:
            for (u0, u1) in _cuts(a, b, pts):
                self.pieces.append((mat, u0, u1))

    def pitch(self):
        return self.s + self.gap

    def _off(self, t):
        if self.cut is None or self.t_slide is None:
            return 0.0
        return self.slide * ease_in_out(ramp(t, self.t_slide, 0.5))

    def x_of(self, u, t=1e9):
        i = int(math.floor(u + 1e-9))
        x = self.x + i * self.pitch() + (u - i) * self.s
        if self.cut is not None and u >= self.cut - 1e-9:
            x += self._off(t)
        return x

    def top_y(self):
        return self.y - self.s

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 300, self.y - self.s * 1.6 - 400, self.x + (self.n + 1) * self.pitch() + self.slide + 300,
                                  self.y + 300)

    def cues(self):
        out = [("pencil", self.t_cut, 0.5, {}), ("slide", self.t_slide, 0.4, {})] if (self.t_cut or 0) > 0.05 else []
        return out if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        s = self.s
        # one soft ground shadow for each part
        for (mat, u0, u1) in self.pieces:
            x0 = self.x_of(u0, t)
            i = int(math.floor(u0 + 1e-9))
            draw_block(c, x0, self.y, s, mat, a, wfrac=u1 - u0, seed=i, shadow=False)
            for (to, oa_, ob_, rgb) in self.outlines:
                if t >= to and u0 >= oa_ - 1e-9 and u1 <= ob_ + 1e-9:
                    k = ease_out_cubic(ramp(t, to, 0.3))
                    draw_block(c, x0, self.y, s, mat, a * k, wfrac=u1 - u0, seed=i, shadow=False, outline=rgb)
        if self.cut is not None and self.t_cut is not None and self.t_cut <= t < self.t_cut + 0.9:
            u = ease_out_cubic(ramp(t, self.t_cut, 0.32))
            xc = self.x_of(self.cut, self.t_cut)
            y0, y1 = self.y - s * 1.55, self.y + s * 0.25
            ye = y0 + (y1 - y0) * u
            fa = a * (1 - ramp(t, self.t_cut + 0.4, 0.45))
            c.drawLine(xc, y0, xc, ye, paint(TEAL_HI, 0.9 * fa, stroke=10, blur=4))
            c.drawLine(xc, y0, xc, ye, paint((255, 255, 255), 0.9 * fa, stroke=4))
            if u < 1:
                _laser(c, xc, ye, fa, r=18)


class Magnifier(Item):
    """An architect's DETAIL callout as a magnifier: a small teal ring round a point (sx, sy) of a source item, a
    dashed teal leader to a lens at (x, y) of radius r, and inside the lens the source drawn `mag` times bigger round
    that point (teal acrylic rim, a basswood handle down-right). Pops in from t_in. Magnifier(x, y, r, t_in, src, sx,
    sy, mag=8, bubble=80)"""
    z = 45

    def __init__(self, x, y, r, t_in, src, sx, sy, mag=8.0, bubble=80, handle=True, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.src, self.sx, self.sy, self.mag, self.bubble, self.handle = x, y, r, src, sx, sy, mag, bubble, handle

    def bounds(self, res):
        R = self.r * 1.7
        return skia.Rect.MakeLTRB(min(self.x - R, self.sx - 300), min(self.y - R, self.sy - 300), max(self.x + R, self.sx + 300),
                                  max(self.y + R, self.sy + 300))

    def cues(self):
        return [("pop", self.t_in, 0.45, {})] if (self.sfx and self.t_in > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        # the detail bubble and its dashed leader
        u0 = ease_out_cubic(ramp(t, self.t_in, 0.35))
        c.drawCircle(self.sx, self.sy, self.bubble, paint(TEAL, a, stroke=12))
        dx, dy = self.x - self.sx, self.y - self.sy
        d = math.hypot(dx, dy)
        if d > self.bubble + self.r:
            ux, uy = dx / d, dy / d
            ax_, ay_ = self.sx + ux * self.bubble, self.sy + uy * self.bubble
            bx_, by_ = self.x - ux * self.r, self.y - uy * self.r
            p = paint(TEAL, a, stroke=10); p.setPathEffect(skia.DashPathEffect.Make([34, 22], 0))
            c.drawLine(ax_, ay_, ax_ + (bx_ - ax_) * u0, ay_ + (by_ - ay_) * u0, p)
        k = ease_out_back(ramp(t, self.t_in + 0.15, 0.4), 1.4)
        if k <= 0.01:
            return
        r = self.r * k
        if self.handle:
            hx, hy = self.x + r * 0.72, self.y + r * 0.72
            c.save(); c.translate(hx, hy); c.rotate(45)
            c.drawRoundRect(skia.Rect.MakeXYWH(10, -r * 0.13 + 18, r * 0.62, r * 0.26), 30, 30, paint((0, 0, 0), 0.25 * a, blur=16))
            c.drawRoundRect(skia.Rect.MakeXYWH(0, -r * 0.13, r * 0.62, r * 0.26), 30, 30, paint(WOOD, a))
            c.drawRoundRect(skia.Rect.MakeXYWH(0, -r * 0.13, r * 0.62, r * 0.26), 30, 30, paint(WOOD_DK, 0.6 * a, stroke=6))
            c.restore()
        c.drawCircle(self.x + 18, self.y + 30, r, paint((0, 0, 0), 0.28 * a, blur=24))
        c.save()
        clip = skia.Path(); clip.addCircle(self.x, self.y, r)
        c.clipPath(clip, skia.ClipOp.kIntersect, True)
        c.drawCircle(self.x, self.y, r, paint(FOAM, a))
        c.translate(self.x, self.y); c.scale(self.mag, self.mag); c.translate(-self.sx, -self.sy)
        self.src.draw(c, res, t)
        c.restore()
        g = skia.GradientShader.MakeLinear([skia.Point(self.x - r, self.y - r), skia.Point(self.x + r, self.y + r)],
                                           [color((255, 255, 255), 0.22 * a), color((255, 255, 255), 0.0)])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawCircle(self.x, self.y, r, gp)
        c.drawCircle(self.x, self.y, r, paint(TEAL, a, stroke=max(8.0, r * 0.075)))
        c.drawArc(skia.Rect.MakeXYWH(self.x - r * 0.93, self.y - r * 0.93, r * 1.86, r * 1.86), 200, 60, False,
                  paint(TEAL_HI, 0.8 * a, stroke=max(4.0, r * 0.02)))


class ScaleRule(Item):
    """An architect's scale rule lying on the lot (cabinet view, pale plastic), `length` px long = `units` (one tick a
    unit, a longer one every 5); a teal acrylic inlay grows along its front from the left to `fill` units at fill_t.
    tenths=True adds ten equal divisions under it, numbered 1-10 (`num_size`). ScaleRule(x, y, length, units, t_in,
    fill, fill_t, thick=110)  (x, y = the front face's top-left)."""
    z = 30

    def __init__(self, x, y, length, units, t_in, fill=0.0, fill_t=None, thick=110, tenths=False, num_size=84, dur=0.7,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.length, self.units, self.fill, self.thick, self.tenths, self.num_size, self.dur = \
            x, y, length, units, fill, thick, tenths, num_size, dur
        self.fill_t = t_in if fill_t is None else fill_t

    def ux(self, u):
        return self.x + self.length * u / self.units

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 200, self.y - self.thick - 200, self.x + self.length + self.thick + 200,
                                  self.y + self.thick + 400)

    def cues(self):
        return [("slide", self.fill_t, 0.4, {})] if (self.sfx and self.fill_t > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, L, h = self.x, self.y, self.length, self.thick
        dx, dy = DEPTH[0] * h * 0.9, DEPTH[1] * h * 0.9
        body, top, side = (236, 238, 236), (250, 251, 250), (200, 203, 202)
        c.drawRect(skia.Rect.MakeLTRB(x + 14, y + 20, x + L + 20, y + h + 26), paint((0, 0, 0), 0.18 * a, blur=14))
        T = skia.Path(); T.moveTo(x, y); T.lineTo(x + dx, y + dy); T.lineTo(x + L + dx, y + dy); T.lineTo(x + L, y); T.close()
        S = skia.Path(); S.moveTo(x + L, y); S.lineTo(x + L + dx, y + dy); S.lineTo(x + L + dx, y + h + dy); S.lineTo(x + L, y + h); S.close()
        c.drawPath(T, paint(top, a)); c.drawPath(S, paint(side, a))
        c.drawRect(skia.Rect.MakeLTRB(x, y, x + L, y + h), paint(body, a))
        u = ease_out_cubic(ramp(t, self.fill_t, self.dur))
        if u > 0 and self.fill > 0:
            xf = self.ux(self.fill * u)
            g = skia.GradientShader.MakeLinear([skia.Point(x, y), skia.Point(x, y + h)],
                                               [color(_shade(TEAL, 1.15), a * 0.95), color(_shade(TEAL, 0.85), a * 0.95)])
            fp = skia.Paint(AntiAlias=True); fp.setShader(g)
            c.drawRect(skia.Rect.MakeLTRB(x + 6, y + h * 0.18, xf, y + h - 6), fp)
            c.drawLine(x + 6, y + h * 0.18 + 6, xf, y + h * 0.18 + 6, paint(TEAL_HI, 0.8 * a, stroke=5))
            T2 = skia.Path(); T2.moveTo(x, y); T2.lineTo(x + dx, y + dy); T2.lineTo(xf + dx, y + dy); T2.lineTo(xf, y); T2.close()
            c.drawPath(T2, paint((90, 210, 200), 0.55 * a))
        # ticks on the top face: one per unit, a longer one every 5
        for k in range(int(self.units) + 1):
            xk = self.ux(k)
            ln = 0.75 if k % 5 == 0 else 0.4
            c.drawLine(xk, y, xk + dx * ln, y + dy * ln, paint(INK, 0.55 * a, stroke=4 if k % 5 == 0 else 2.5))
        ep = paint(_shade(side, 0.8), 0.6 * a, stroke=3)
        c.drawPath(T, ep); c.drawPath(S, ep); c.drawRect(skia.Rect.MakeLTRB(x, y, x + L, y + h), ep)
        if self.tenths:
            for k in range(11):
                xk = x + L * k / 10
                c.drawLine(xk, y + h + 18, xk, y + h + (70 if k % 5 == 0 else 50), paint(MUTE, a, stroke=5))
                if k:
                    draw_text(c, res, str(k), xk - L / 20, y + h + 60 + self.num_size * 0.72, self.num_size, "cond", MUTE, a, 0.04,
                              "center")
            c.drawLine(x, y + h + 18, x + L, y + h + 18, paint(MUTE, a, stroke=5))


class Balance(Item):
    """A hanging balance on the lot (a model in basswood and grey card): a post, a beam on a pivot, two pans on strings;
    a tower of massing blocks stands on each pan (ONE BLOCK = $1 BILLION, one scale). At t_tip the beam tips `angle`
    degrees toward the heavier left pan (a small overshoot). Balance(x, base, pivot_y, half, t_in, left=(n, mat),
    right=(n, mat), s=78, gap=5, drop=900, t_tip=None, angle=2.6)  (x = the post; drop = string length to the pans).
    pan_xy(side, t) = the pan's top centre; tower_top(side, t)."""
    z = 30

    def __init__(self, x, base, pivot_y, half, t_in, left, right, s=78, gap=5, drop=900, t_tip=None, angle=2.6, t_out=None,
                 z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.base, self.py, self.half, self.left, self.right = x, base, pivot_y, half, left, right
        self.s, self.gap, self.drop, self.t_tip, self.angle = s, gap, drop, t_tip, angle
        self.pan_w = s * 2.6

    def theta(self, t):
        if self.t_tip is None:
            return 0.0
        return self.angle * ease_out_back(ramp(t, self.t_tip, 0.9), 2.2)

    def end_xy(self, side, t):
        th = math.radians(self.theta(t))
        sg = -1 if side == "left" else 1
        return self.x + sg * self.half * math.cos(th), self.py - sg * self.half * math.sin(th)

    def pan_xy(self, side, t=1e9):
        ex, ey = self.end_xy(side, t)
        return ex, ey + self.drop

    def tower_top(self, side, t=1e9):
        n = self.left[0] if side == "left" else self.right[0]
        px, py = self.pan_xy(side, t)
        k = int(math.ceil(n - 1e-9))
        return px, py - self.pan_w * 0.06 - (k - 1) * (self.s + self.gap) - (n - (k - 1)) * self.s

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.half - self.pan_w, self.py - 300, self.x + self.half + self.pan_w,
                                  self.base + 200)

    def cues(self):
        return [("pop", self.t_tip, 0.4, {})] if (self.sfx and self.t_tip and self.t_tip > 0.05) else []

    def _tower(self, c, px, py, n, mat, a):
        s = self.s
        x0 = px - s * (1 + DEPTH[0]) / 2
        k = int(math.ceil(n - 1e-9))
        hset = n * (s + self.gap)
        Sh = skia.Path(); Sh.moveTo(x0 + s, py); Sh.lineTo(x0 + s + hset * 0.18, py + s * 0.05)
        Sh.lineTo(x0 + s + hset * 0.18 + DEPTH[0] * s, py + s * 0.05 + DEPTH[1] * s); Sh.lineTo(x0 + s + DEPTH[0] * s, py + DEPTH[1] * s); Sh.close()
        c.drawPath(Sh, paint((0, 0, 0), 0.14 * a, blur=s * 0.1))
        for i in range(k):
            draw_block(c, x0, py - i * (s + self.gap), s, mat, a, hfrac=min(1.0, n - i), seed=i, shadow=False)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, py = self.x, self.py
        # the foot and the post
        c.drawRect(skia.Rect.MakeLTRB(x - 260 + 16, self.base - 40 + 22, x + 260 + 16, self.base + 22), paint((0, 0, 0), 0.2 * a, blur=12))
        c.drawRect(skia.Rect.MakeLTRB(x - 260, self.base - 40, x + 260, self.base), paint(GREY, a))
        c.drawRect(skia.Rect.MakeLTRB(x - 260, self.base - 40, x + 260, self.base - 30), paint((176, 178, 182), a))
        c.drawRect(skia.Rect.MakeLTRB(x - 22, py, x + 22, self.base - 40), paint(WOOD, a))
        c.drawRect(skia.Rect.MakeLTRB(x - 22, py, x + 22, self.base - 40), paint(WOOD_DK, 0.6 * a, stroke=4))
        # the needle and its little arc scale
        th = self.theta(t)
        c.drawArc(skia.Rect.MakeXYWH(x - 170, py - 170 + 220, 340, 340), 250, 40, False, paint(MUTE, 0.8 * a, stroke=5))
        for k in (-2, -1, 0, 1, 2):
            ang = math.radians(-90 + k * 5)
            cx_, cy_ = x, py + 220
            c.drawLine(cx_ + 170 * math.cos(ang), cy_ + 170 * math.sin(ang), cx_ + 195 * math.cos(ang), cy_ + 195 * math.sin(ang),
                       paint(MUTE, 0.8 * a, stroke=4))
        nang = math.radians(-90 - th * 1.8)
        c.drawLine(x, py, x + 200 * math.cos(nang), py + 200 * math.sin(nang) + 0, paint(TEAL, a, stroke=8))
        # the beam (rotated about the pivot), strings, pans, towers
        (lx, ly), (rx, ry) = self.end_xy("left", t), self.end_xy("right", t)
        for (ex, ey, side) in ((lx, ly, "left"), (rx, ry, "right")):
            px, pyy = ex, ey + self.drop
            for f in (-0.42, 0.42):
                c.drawLine(ex, ey, px + f * self.pan_w, pyy - self.pan_w * 0.04, paint((120, 124, 130), 0.9 * a, stroke=4))
            pw = self.pan_w
            P = skia.Path(); P.moveTo(px - pw / 2, pyy); P.lineTo(px - pw / 2 + pw * 0.18, pyy - pw * 0.10)
            P.lineTo(px + pw / 2 + pw * 0.18, pyy - pw * 0.10); P.lineTo(px + pw / 2, pyy); P.close()
            c.drawPath(P, paint((176, 178, 182), a))
            c.drawRect(skia.Rect.MakeLTRB(px - pw / 2, pyy, px + pw / 2, pyy + pw * 0.06), paint(GREY, a))
            n, mat = self.left if side == "left" else self.right
            self._tower(c, px - pw * 0.02, pyy - pw * 0.035, n, mat, a)
        c.save(); c.translate(x, py); c.rotate(-th)
        c.drawRoundRect(skia.Rect.MakeLTRB(-self.half - 30 + 14, -26 + 20, self.half + 30 + 14, 26 + 20), 20, 20, paint((0, 0, 0), 0.2 * a, blur=12))
        c.drawRoundRect(skia.Rect.MakeLTRB(-self.half - 30, -26, self.half + 30, 26), 20, 20, paint(WOOD, a))
        c.drawRoundRect(skia.Rect.MakeLTRB(-self.half - 30, -26, self.half + 30, 26), 20, 20, paint(WOOD_DK, 0.6 * a, stroke=5))
        c.restore()
        c.drawCircle(x, py, 34, paint(STEEL, a)); c.drawCircle(x, py, 34, paint((120, 124, 130), a, stroke=5))


class Column(Item):
    """A clear acrylic column standing on the lot = $1 (ONE SCALE: each column is one dollar of its own revenue), filled
    from the bottom with a material to `frac` (what is kept) at fill_t; ten faint marks (10 % each); at model_t a plain
    restaurant model drops onto its top. Column(x, base, w, h, t_in, frac, mat, fill_t=None, model_t=None)  (x = the
    front face's centre). level_y(t) = the fill's top (front face)."""
    z = 30

    def __init__(self, x, base, w, h, t_in, frac, mat, fill_t=None, model_t=None, dur=0.8, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.base, self.w, self.h, self.frac, self.mat, self.dur, self.model_t = x, base, w, h, frac, mat, dur, model_t
        self.fill_t = t_in if fill_t is None else fill_t

    def level_y(self, t=1e9):
        return self.base - self.h * self.frac * ease_out_cubic(ramp(t, self.fill_t, self.dur))

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.base - self.h - self.w * 1.4, self.x + self.w * 1.2, self.base + 200)

    def cues(self):
        out = [("slide", self.fill_t, 0.4, {})] if self.fill_t > 0.05 else []
        out += [("pop", self.model_t, 0.4, {})] if (self.model_t or 0) > 0.05 else []
        return out if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        w, h = self.w, self.h
        x0, x1, y0, y1 = self.x - w / 2, self.x + w / 2, self.base - h, self.base
        dx, dy = DEPTH[0] * w, DEPTH[1] * w
        c.drawRect(skia.Rect.MakeLTRB(x0 + 20, y1 - 10, x1 + dx + 60, y1 + 30), paint((0, 0, 0), 0.16 * a, blur=16))
        # back edges (seen through the acrylic)
        bp = paint((176, 184, 188), 0.7 * a, stroke=4)
        c.drawLine(x0 + dx, y0 + dy, x0 + dx, y1 + dy, bp); c.drawLine(x0 + dx, y1 + dy, x1 + dx, y1 + dy, bp)
        c.drawLine(x0, y1, x0 + dx, y1 + dy, bp)
        # the fill: a box of material from the base up
        yl = self.level_y(t)
        hf = y1 - yl
        if hf > 0.5:
            front, top, side, edge = MATS[self.mat]
            S = skia.Path(); S.moveTo(x1, y1); S.lineTo(x1 + dx, y1 + dy); S.lineTo(x1 + dx, yl + dy); S.lineTo(x1, yl); S.close()
            T = skia.Path(); T.moveTo(x0, yl); T.lineTo(x0 + dx, yl + dy); T.lineTo(x1 + dx, yl + dy); T.lineTo(x1, yl); T.close()
            c.drawPath(S, paint(side, a)); c.drawPath(T, paint(top, a))
            c.drawRect(skia.Rect.MakeLTRB(x0, yl, x1, y1), paint(front, a))
            if self.mat == "wood":
                for k in range(int(hf / 90)):
                    yy = y1 - 45 - k * 90 - 20 * _hash(k)
                    c.drawLine(x0 + 8, yy, x1 - 8, yy + 6 * (_hash(k + 3) - 0.5), paint(WOOD_DK, 0.3 * a, stroke=3))
            c.drawLine(x0, yl, x1, yl, paint(edge, 0.9 * a, stroke=5))
            ep = paint(_shade(side, 0.8), 0.6 * a, stroke=3)
            c.drawPath(S, ep); c.drawPath(T, ep); c.drawRect(skia.Rect.MakeLTRB(x0, yl, x1, y1), ep)
        # the acrylic: a faint sheen, bright edges, ten marks
        g = skia.GradientShader.MakeLinear([skia.Point(x0, 0), skia.Point(x1, 0)],
                                           [color((255, 255, 255), 0.30 * a), color((255, 255, 255), 0.05 * a), color((255, 255, 255), 0.16 * a)],
                                           [0.0, 0.55, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), gp)
        T = skia.Path(); T.moveTo(x0, y0); T.lineTo(x0 + dx, y0 + dy); T.lineTo(x1 + dx, y0 + dy); T.lineTo(x1, y0); T.close()
        c.drawPath(T, paint((236, 244, 246), 0.35 * a))
        fp = paint((150, 160, 166), 0.95 * a, stroke=5)
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), fp); c.drawPath(T, fp)
        c.drawLine(x1, y1, x1 + dx, y1 + dy, fp); c.drawLine(x1 + dx, y0 + dy, x1 + dx, y1 + dy, fp)
        for k in range(1, 10):
            yk = y1 - h * k / 10
            c.drawLine(x0, yk, x0 + (w * 0.22 if k == 5 else w * 0.12), yk, paint((130, 138, 144), 0.8 * a, stroke=4))
        c.drawLine(x0 + 10, y0 + 12, x0 + 10, y1 - 12, paint((255, 255, 255), 0.55 * a, stroke=6))
        # the restaurant model on top
        if self.model_t is not None and t >= self.model_t:
            u = ramp(t, self.model_t, 0.45)
            drop = (1 - ease_out_back(u, 1.3)) * 260
            sm = w * 0.78
            draw_shop(c, self.x - sm / 2 + dx * 0.15, y0 + dy * 0.45 - drop, sm, "foam", a * min(1.0, u * 3), seed=3)


class StackBar(Item):
    """A 100 % bar as a long slab cut into materials (cabinet view): segs=[(frac, mat, t)], each piece set in from the
    left at its t; a pencil outline of the whole bar from t_in. StackBar(x, y, w, h, segs, t_in, gap=10)  (x, y = the
    front face's top-left). seg_x(i) = (x0, x1) of piece i."""
    z = 30

    def __init__(self, x, y, w, h, segs, t_in, gap=10, dur=0.45, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.segs, self.gap, self.dur = x, y, w, h, segs, gap, dur

    def seg_x(self, i):
        tot = sum(f for (f, _, _) in self.segs)
        avail = self.w - self.gap * (len(self.segs) - 1)
        x = self.x + sum(f for (f, _, _) in self.segs[:i]) / tot * avail + i * self.gap
        return x, x + self.segs[i][0] / tot * avail

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 200, self.y - self.h - 200, self.x + self.w + self.h + 200, self.y + self.h + 200)

    def cues(self):
        return [("slide", st, 0.35, {}) for (_, _, st) in self.segs if st > 0.05] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        h = self.h
        dx, dy = DEPTH[0] * h * 0.8, DEPTH[1] * h * 0.8
        gp = paint(GHOST, 0.95 * a, stroke=5); gp.setPathEffect(skia.DashPathEffect.Make([22, 14], 0))
        x1 = self.x + self.w
        c.drawRect(skia.Rect.MakeLTRB(self.x, self.y, x1, self.y + h), gp)
        G = skia.Path(); G.moveTo(self.x, self.y); G.lineTo(self.x + dx, self.y + dy); G.lineTo(x1 + dx, self.y + dy); G.lineTo(x1, self.y)
        c.drawPath(G, gp)
        for i, (f, mat, st) in enumerate(self.segs):
            u = ease_out_cubic(ramp(t, st, self.dur))
            if u <= 0:
                continue
            xa, xb = self.seg_x(i)
            xb = xa + (xb - xa) * u
            front, top, side, edge = MATS[mat]
            F = skia.Rect.MakeLTRB(xa, self.y, xb, self.y + h)
            T = skia.Path(); T.moveTo(xa, self.y); T.lineTo(xa + dx, self.y + dy); T.lineTo(xb + dx, self.y + dy); T.lineTo(xb, self.y); T.close()
            S = skia.Path(); S.moveTo(xb, self.y); S.lineTo(xb + dx, self.y + dy); S.lineTo(xb + dx, self.y + h + dy); S.lineTo(xb, self.y + h); S.close()
            c.drawRect(F.makeOffset(16, 22), paint((0, 0, 0), 0.14 * a, blur=10))
            c.drawPath(S, paint(side, a)); c.drawPath(T, paint(top, a)); c.drawRect(F, paint(front, a))
            if mat == "wood":
                for k in range(3):
                    yy = self.y + h * (0.25 + 0.25 * k)
                    c.drawLine(xa + 10, yy, xb - 10, yy + 5 * (_hash(k + i) - 0.5), paint(WOOD_DK, 0.3 * a, stroke=3))
            c.drawLine(xa, self.y, xb, self.y, paint(edge, 0.9 * a, stroke=4))
            ep = paint(_shade(side, 0.8), 0.6 * a, stroke=3)
            c.drawRect(F, ep); c.drawPath(T, ep); c.drawPath(S, ep)


class Squeeze(Item):
    """The thin slab and what lands on it: a long white foam slab (what is left) on the lot; weights=[(label, cx, w, h,
    t)] (grey card blocks with a label on their front) drop onto it on their words and press it a little thinner; at
    ping_t a teal pulse runs along it. Squeeze(x, y, length, thick, t_in, weights, ping_t=None, label_size=88)  (x, y = the
    slab's front-face bottom-left)."""
    z = 32

    def __init__(self, x, y, length, thick, t_in, weights, ping_t=None, label_size=88, lit_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.L, self.thick, self.weights, self.ping_t, self.size = x, y, length, thick, weights, ping_t, label_size
        self.lit_t = lit_t

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 300, self.y - 1200, self.x + self.L + 500, self.y + 300)

    def cues(self):
        return [("ticks", wt, 0.5, {}) for (_, _, _, _, wt) in self.weights if wt > 0.05] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        landed = sum(1 for w_ in self.weights if t >= w_[4] + 0.28)
        hit = 0.0
        for w_ in self.weights:
            u = ramp(t, w_[4] + 0.22, 0.35)
            if 0 < u < 1:
                hit = max(hit, math.sin(math.pi * u))
        th = self.thick * (1 - 0.07 * landed - 0.12 * hit)
        x, y, L = self.x, self.y, self.L
        d = 160.0
        dx, dy = DEPTH[0] * d, DEPTH[1] * d
        c.drawRect(skia.Rect.MakeLTRB(x + 20, y - 4, x + L + dx + 30, y + 26), paint((0, 0, 0), 0.18 * a, blur=12))
        front, top, side, edge = MATS["white"]
        T = skia.Path(); T.moveTo(x, y - th); T.lineTo(x + dx, y - th + dy); T.lineTo(x + L + dx, y - th + dy); T.lineTo(x + L, y - th); T.close()
        S = skia.Path(); S.moveTo(x + L, y); S.lineTo(x + L + dx, y + dy); S.lineTo(x + L + dx, y - th + dy); S.lineTo(x + L, y - th); S.close()
        c.drawPath(S, paint(side, a)); c.drawPath(T, paint(top, a))
        c.drawRect(skia.Rect.MakeLTRB(x, y - th, x + L, y), paint(front, a))
        ep = paint(_shade(side, 0.8), 0.7 * a, stroke=4)
        c.drawPath(T, ep); c.drawPath(S, ep); c.drawRect(skia.Rect.MakeLTRB(x, y - th, x + L, y), ep)
        if self.lit_t is not None and t >= self.lit_t:
            k = 1 - ramp(t, self.lit_t + 0.4, 0.6)
            if k > 0:
                c.drawRect(skia.Rect.MakeLTRB(x - 12, y - th - 12, x + L + 12, y + 12), paint(TEAL, a * k, stroke=10))
        if self.ping_t is not None and self.ping_t <= t < self.ping_t + 1.0:
            u = ramp(t, self.ping_t, 0.9)
            xx = x + L * ease_out_cubic(u)
            g = skia.GradientShader.MakeLinear([skia.Point(xx - 400, 0), skia.Point(xx + 80, 0)],
                                               [color(TEAL, 0.0), color(TEAL_HI, 0.75 * a * (1 - u)), color(TEAL, 0.0)], [0.0, 0.83, 1.0])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g)
            c.drawRect(skia.Rect.MakeLTRB(x, y - th - 30, x + L, y + 30), gp)
        # the weights: grey card blocks, labels on their fronts
        for (label, cx, w, h, wt) in self.weights:
            if t < wt:
                continue
            u = ramp(t, wt, 0.32)
            fall = (1 - u * u) * 900 if u < 1 else 0.0
            yb = y - th - fall
            x0 = cx - w / 2
            wd = h * 0.9
            wdx, wdy = DEPTH[0] * wd * 0.6, DEPTH[1] * wd * 0.6
            fr, tp, sd, ed = MATS["grey"]
            aa = a * min(1.0, u * 4)
            if u >= 1:
                c.drawRect(skia.Rect.MakeLTRB(x0 + 10, yb - 6, x0 + w + wdx + 24, yb + 10), paint((0, 0, 0), 0.22 * aa, blur=8))
            S2 = skia.Path(); S2.moveTo(x0 + w, yb); S2.lineTo(x0 + w + wdx, yb + wdy); S2.lineTo(x0 + w + wdx, yb - h + wdy); S2.lineTo(x0 + w, yb - h); S2.close()
            T2 = skia.Path(); T2.moveTo(x0, yb - h); T2.lineTo(x0 + wdx, yb - h + wdy); T2.lineTo(x0 + w + wdx, yb - h + wdy); T2.lineTo(x0 + w, yb - h); T2.close()
            c.drawPath(S2, paint(sd, aa)); c.drawPath(T2, paint(tp, aa))
            c.drawRect(skia.Rect.MakeLTRB(x0, yb - h, x0 + w, yb), paint(fr, aa))
            ep2 = paint(_shade(sd, 0.8), 0.7 * aa, stroke=4)
            c.drawPath(S2, ep2); c.drawPath(T2, ep2); c.drawRect(skia.Rect.MakeLTRB(x0, yb - h, x0 + w, yb), ep2)
            sz = min(self.size, kit.fit(res, label, w * 0.86, "cond", 0.05))
            draw_text(c, res, label, cx, yb - h / 2 + sz * 0.36, sz, "cond", INK, aa, 0.05, "center")


class CostStack(Item):
    """A stack (cols=1: a tower) or wall of massing blocks (ONE BLOCK = $1 BILLION), materials by range (mats=[(mat, a,
    b)], from the bottom); costs taken off: lifts=[(t, a, b, dx, dy, gone)] lift the stretch [a, b) up, carry it by (dx,
    dy) and set it down there (gone=True: it fades away on the way), leaving its pencil outlines in place. crane=dict(
    mast_x, jib_y, x0, x1, base) draws a model tower crane whose hook does the lifting. CostStack(x, y, n, cols, s,
    t_in, mats, lifts=(), gap=6, crane=None, dur=1.1, lift=150)  (x, y = the first block's front-face bottom-left).
    chunk_xy(k) = (x, y) of lift k's set-down bottom-left; top_y(a, b) = the top of a stretch where it stands."""
    z = 30

    def __init__(self, x, y, n, cols, s, t_in, mats, lifts=(), gap=6, crane=None, dur=1.1, lift=150, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.lay = _Lay(x, y, cols, s, gap)
        self.n, self.mats, self.lifts, self.crane, self.dur, self.lift = n, mats, list(lifts), crane, dur, lift
        cutpts = [p for (_, a_, b_) in mats for p in (a_, b_)] + [p for L_ in lifts for p in (L_[1], L_[2])]
        self.pieces = []                       # (mat, u0, u1, lift index or None)
        for (mat, a_, b_) in mats:
            for (u0, u1) in _cuts(a_, b_, cutpts):
                k = next((j for j, L_ in enumerate(lifts) if L_[1] - 1e-9 <= u0 and u1 <= L_[2] + 1e-9), None)
                self.pieces.append((mat, u0, u1, k))

    def top_y(self, a, b):
        ys = []
        for (mat, u0, u1, k) in self.pieces:
            if u0 >= a - 1e-9 and u1 <= b + 1e-9:
                x, y, wf, hf = self.lay.piece(u0, u1)
                ys.append(y - hf * self.lay.s)
        return min(ys) + DEPTH[1] * self.lay.s

    def span_x(self, a, b):
        xs = []
        for (mat, u0, u1, k) in self.pieces:
            if u0 >= a - 1e-9 and u1 <= b + 1e-9:
                x, y, wf, hf = self.lay.piece(u0, u1)
                xs += [x, x + wf * self.lay.s]
        return min(xs), max(xs) + DEPTH[0] * self.lay.s

    def _off(self, k, t):
        tl, a_, b_, dx, dy = self.lifts[k][:5]
        d = self.dur
        e1 = ease_in_out(ramp(t, tl + 0.25 * d, 0.2 * d))
        e2 = ease_in_out(ramp(t, tl + 0.45 * d, 0.35 * d))
        e3 = ease_in_out(ramp(t, tl + 0.80 * d, 0.2 * d))
        return dx * e2, -self.lift * e1 * (1 - e3) + dy * e3

    def bounds(self, res):
        xs, ys = [self.lay.x - 400], [self.lay.y + 300]
        for L_ in self.lifts:
            xs.append(self.lay.x + L_[3] + 1200); ys.append(self.lay.y + L_[4] - 2000)
        xs.append(self.lay.x + self.lay.cols * (self.lay.s + self.lay.gap) + 400)
        ys.append(self.lay.y - (self.n / self.lay.cols + 2) * (self.lay.s + self.lay.gap) - 400)
        if self.crane:
            xs += [self.crane["x0"] - 300, self.crane["x1"] + 300]; ys += [self.crane["jib_y"] - 300, self.crane["base"] + 200]
        return skia.Rect.MakeLTRB(min(xs), min(ys), max(xs), max(ys))

    def cues(self):
        return [("slide", L_[0] + 0.25 * self.dur, 0.4, {}) for L_ in self.lifts if L_[0] > 0.05] if self.sfx else []

    def _hook_state(self, t):
        """(trolley x, hook y) of the crane at t."""
        cr = self.crane
        idle_y = cr["jib_y"] + 140
        cent = []
        for k, L_ in enumerate(self.lifts):
            x0, x1 = self.span_x(L_[1], L_[2])
            cent.append(((x0 + x1) / 2 - DEPTH[0] * self.lay.s * 0.5, self.top_y(L_[1], L_[2])))
        if not cent:
            return (cr["x0"] + cr["x1"]) / 2, idle_y
        d = self.dur
        for k, L_ in enumerate(self.lifts):
            tl = L_[0]
            cx, ty = cent[k]
            if t < tl:
                if k == 0:
                    return cx, idle_y
                pcx, pty = cent[k - 1]
                ox, oy = self._off(k - 1, 1e9)
                ta = self.lifts[k - 1][0] + d
                u = ease_in_out(clamp((t - ta) / max(0.01, tl - ta)))
                hy0 = pty + oy - 20
                return (pcx + ox) + (cx - pcx - ox) * u, hy0 + (idle_y - hy0) * min(1.0, u * 2.2)
            if t < tl + 0.25 * d:
                u = ease_in_out(ramp(t, tl, 0.25 * d))
                return cx, idle_y + (ty - 20 - idle_y) * u
            if t < tl + d:
                ox, oy = self._off(k, t)
                return cx + ox, ty + oy - 20
        k = len(self.lifts) - 1
        cx, ty = cent[k]
        ox, oy = self._off(k, 1e9)
        u = ease_in_out(ramp(t, self.lifts[k][0] + d, 0.5))
        hy0 = ty + oy - 20
        return cx + ox, hy0 + (idle_y - hy0) * u

    def _draw_crane(self, c, t, a):
        cr = self.crane
        mx, jy, base = cr["mast_x"], cr["jib_y"], cr["base"]
        x0, x1 = cr["x0"], cr["x1"]
        steel, dark = (226, 228, 230), (120, 124, 130)
        mw = 70
        c.drawRect(skia.Rect.MakeLTRB(mx - mw / 2 + 18, jy + 24, mx + mw / 2 + 18, base + 24), paint((0, 0, 0), 0.18 * a, blur=12))
        c.drawRect(skia.Rect.MakeLTRB(mx - 150, base - 40, mx + 150, base), paint(GREY, a))
        lp = paint(dark, a, stroke=6)
        c.drawLine(mx - mw / 2, jy, mx - mw / 2, base - 40, lp); c.drawLine(mx + mw / 2, jy, mx + mw / 2, base - 40, lp)
        y = base - 40
        k = 0
        while y > jy + mw:
            c.drawLine(mx - mw / 2, y, mx + mw / 2, y - mw, paint(dark, 0.8 * a, stroke=4))
            c.drawLine(mx - mw / 2, y - mw, mx + mw / 2, y - mw, paint(dark, 0.6 * a, stroke=3))
            y -= mw; k += 1
        jh = 54
        c.drawRect(skia.Rect.MakeLTRB(x0 + 14, jy - jh / 2 + 20, x1 + 14, jy + jh / 2 + 20), paint((0, 0, 0), 0.16 * a, blur=10))
        c.drawLine(x0, jy - jh / 2, x1, jy - jh / 2, lp); c.drawLine(x0, jy + jh / 2, x1, jy + jh / 2, lp)
        xx = x0
        while xx < x1 - 1:
            c.drawLine(xx, jy + jh / 2, min(x1, xx + jh), jy - jh / 2, paint(dark, 0.8 * a, stroke=4))
            xx += jh
        c.drawRect(skia.Rect.MakeLTRB(mx - 70, jy + jh / 2, mx + 70, jy + jh / 2 + 110), paint(steel, a))    # the cab
        c.drawRect(skia.Rect.MakeLTRB(mx - 70, jy + jh / 2, mx + 70, jy + jh / 2 + 110), paint(dark, a, stroke=4))
        c.drawRect(skia.Rect.MakeLTRB(mx - 50, jy + jh / 2 + 20, mx + 50, jy + jh / 2 + 60), paint((64, 78, 92), 0.9 * a))
        cw_x = cr.get("cw_x", x1 - 140)
        c.drawRect(skia.Rect.MakeLTRB(cw_x - 90, jy - jh / 2 - 10, cw_x + 90, jy + jh / 2 + 70), paint(GREY, a))   # counterweight
        c.drawRect(skia.Rect.MakeLTRB(cw_x - 90, jy - jh / 2 - 10, cw_x + 90, jy + jh / 2 + 70), paint(dark, a, stroke=4))
        tx, hy = self._hook_state(t)
        c.drawRect(skia.Rect.MakeLTRB(tx - 40, jy + jh / 2 - 6, tx + 40, jy + jh / 2 + 22), paint(TEAL, a))      # trolley
        c.drawLine(tx - 10, jy + jh / 2 + 22, tx - 10, hy - 30, paint(dark, a, stroke=3))
        c.drawLine(tx + 10, jy + jh / 2 + 22, tx + 10, hy - 30, paint(dark, a, stroke=3))
        c.drawRect(skia.Rect.MakeLTRB(tx - 26, hy - 44, tx + 26, hy - 18), paint(TEAL_DK, a))                     # hook block
        hp = skia.Path(); hp.moveTo(tx, hy - 18); hp.lineTo(tx, hy + 2); hp.arcTo(skia.Rect.MakeXYWH(tx - 22, hy - 14, 32, 32), 0, 160, False)
        c.drawPath(hp, paint(dark, a, stroke=7))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        s = self.lay.s
        still, ghosts, moving = [], [], []
        for (mat, u0, u1, k) in self.pieces:
            x, y, wf, hf = self.lay.piece(u0, u1)
            if k is None or t < self.lifts[k][0] + 0.25 * self.dur:
                still.append((y, x, mat, wf, hf, int(u0)))
                continue
            ghosts.append((x, y, wf, hf))
            ox, oy = self._off(k, t)
            aa = a
            if len(self.lifts[k]) > 5 and self.lifts[k][5]:
                aa = a * (1 - ease_in_out(ramp(t, self.lifts[k][0] + 0.45 * self.dur, 0.5 * self.dur)))
            if aa > 0.01:
                moving.append((y + oy, x + ox, mat, wf, hf, int(u0), aa))
        # one ground shadow per column of what still stands (a tower: a strip as tall as it, the lamp up-left)
        if self.lay.vertical and still:
            hset = self.lay.y - min(y - hf * s for (y, x, mat, wf, hf, i) in still)
            x0_ = self.lay.x
            L_ = hset * 0.30
            dx_, dy_ = DEPTH[0] * s, DEPTH[1] * s
            Sh = skia.Path(); Sh.moveTo(x0_ + s, self.lay.y); Sh.lineTo(x0_ + s + L_, self.lay.y + s * 0.06)
            Sh.lineTo(x0_ + s + L_ + dx_, self.lay.y + s * 0.06 + dy_); Sh.lineTo(x0_ + s + dx_, self.lay.y + dy_); Sh.close()
            c.drawPath(Sh, paint((0, 0, 0), 0.16 * a, blur=s * 0.08))
        for (y, x, mat, wf, hf, i) in still:
            if abs(y - self.lay.y) < 1:
                c.drawRect(skia.Rect.MakeLTRB(x + s * 0.2, y - 4, x + wf * s + s * 0.55, y + 16), paint((0, 0, 0), 0.12 * a, blur=10))
        for (x, y, wf, hf) in ghosts:
            draw_block(c, x, y, s, "ghost", a, hfrac=hf, wfrac=wf, shadow=False)
        for (y, x, mat, wf, hf, i) in sorted(still, key=lambda q: (-round(q[0], 1), q[1])):
            draw_block(c, x, y, s, mat, a, hfrac=hf, wfrac=wf, seed=i, shadow=False)
        for (y, x, mat, wf, hf, i, aa) in sorted(moving, key=lambda q: (-round(q[0], 1), q[1])):
            draw_block(c, x, y, s, mat, aa, hfrac=hf, wfrac=wf, seed=i, shadow=False)
        if self.crane:
            self._draw_crane(c, t, a)


class StruckIcon(Item):
    """A cost that is not there: a small model icon in a pencil box ('food': a takeaway box and a cup; 'crew': a scale
    figure), struck through with a teal line at strike_t (then it pales). StruckIcon(x, y, size, kind, t_in, strike_t)
    (x, y = the box's centre)."""
    z = 32

    def __init__(self, x, y, size, kind, t_in, strike_t, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.size, self.kind, self.strike_t = x, y, size, kind, strike_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.size, self.y - self.size, self.size * 2, self.size * 2)

    def cues(self):
        return [("pencil", self.strike_t, 0.45, {})] if (self.sfx and self.strike_t > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        S = self.size
        R = skia.Rect.MakeXYWH(self.x - S / 2, self.y - S / 2, S, S)
        gp = paint(GHOST, 0.95 * a, stroke=6); gp.setPathEffect(skia.DashPathEffect.Make([26, 16], 0))
        c.drawRoundRect(R, 30, 30, gp)
        pale = 1 - 0.55 * ramp(t, self.strike_t + 0.15, 0.4)
        ia = a * pale
        if self.kind == "crew":
            draw_figure(c, self.x, self.y + S * 0.36, S * 0.70, "white", ia, seed=2)
        else:
            bs = S * 0.36
            draw_block(c, self.x - S * 0.34, self.y + S * 0.30, bs, "white", ia, hfrac=0.62, shadow=False)
            c.drawLine(self.x - S * 0.34, self.y + S * 0.30 - bs * 0.62 + bs * 0.12, self.x - S * 0.34 + bs, self.y + S * 0.30 - bs * 0.62 + bs * 0.12,
                       paint(WHITE_DK, ia, stroke=4))
            cx_, cb = self.x + S * 0.20, self.y + S * 0.30
            cw, ch = S * 0.22, S * 0.42
            P = skia.Path(); P.moveTo(cx_ - cw / 2, cb - ch); P.lineTo(cx_ + cw / 2, cb - ch); P.lineTo(cx_ + cw * 0.38, cb); P.lineTo(cx_ - cw * 0.38, cb); P.close()
            c.drawPath(P, paint(WHITE, ia)); c.drawPath(P, paint(WHITE_DK, ia, stroke=4))
            c.drawOval(skia.Rect.MakeXYWH(cx_ - cw / 2 - 4, cb - ch - 14, cw + 8, 28), paint((226, 226, 222), ia))
            c.drawLine(cx_ + 6, cb - ch - 8, cx_ + 22, cb - ch - 60, paint(GREY, ia, stroke=6))
        u = ease_out_cubic(ramp(t, self.strike_t, 0.28))
        if u > 0:
            p = paint(TEAL, a, stroke=max(14.0, S * 0.05)); p.setStrokeCap(skia.Paint.kRound_Cap)
            xa, ya, xb, yb = R.left() + S * 0.08, R.bottom() - S * 0.08, R.right() - S * 0.08, R.top() + S * 0.08
            c.drawLine(xa, ya, xa + (xb - xa) * u, ya + (yb - ya) * u, p)


# ====================================================================== stage 3 (chapters IV-V)

def _slab_path(x0, y0, x1, y1, dx, dy):
    """the top face (parallelogram) above a front rect's top edge y0 in cabinet view"""
    T = skia.Path(); T.moveTo(x0, y0); T.lineTo(x0 + dx, y0 + dy); T.lineTo(x1 + dx, y0 + dy); T.lineTo(x1, y0); T.close()
    return T


def _arrowhead(c, x, y, ang, h, rgb, a):
    p = skia.Path()
    p.moveTo(x + math.cos(ang) * h * 0.5, y + math.sin(ang) * h * 0.5)
    p.lineTo(x + math.cos(ang + 2.5) * h, y + math.sin(ang + 2.5) * h)
    p.lineTo(x + math.cos(ang - 2.5) * h, y + math.sin(ang - 2.5) * h)
    p.close()
    c.drawPath(p, paint(rgb, a))


class LotPlan(Item):
    """ONE restaurant's lot as a site model seen from straight above (4A): the lot (a grass verge, an asphalt yard), the
    building (a white flat roof, rooftop units), a drive-thru lane round it with arrows, parking stalls with model cars,
    a plain grey pole sign at the corner, trees, and TWO grey-card streets meeting at the corner (bottom and right of the
    footprint). The property line is a pencil dash-dot from t_in; at land_t it is drawn over in teal and the land takes a
    teal acrylic tint (McDonald's holds the site). LotPlan(x0, y0, x1, y1, t_in, land_t=None, street=190)
    (the footprint's corners). Anchors: building(), parking(), drive(), corner(), lot() -> world points / the lot rect."""
    z = 18

    def __init__(self, x0, y0, x1, y1, t_in, land_t=None, street=190.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.R = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        self.sw, self.land_t = street, land_t
        self.L = skia.Rect.MakeLTRB(x0, y0, x1 - street, y1 - street)       # the lot (the land)
        A = self.L.makeInset(90, 90)
        self.A = A
        self.bw, self.bh = A.width() * 0.30, A.height() * 0.36
        self.bx, self.by = A.left() + 190 + self.bw / 2, A.top() + 190 + self.bh / 2
        self.lane = skia.Rect.MakeXYWH(self.bx - self.bw / 2 - 150, self.by - self.bh / 2 - 150, self.bw + 300, self.bh + 300)
        self.P = skia.Rect.MakeLTRB(self.lane.right() + 120, A.top() + 40, A.right() - 40, A.bottom() - 40)

    def lot(self):
        return self.L

    def building(self):
        return self.bx, self.by

    def parking(self):
        return self.P.centerX(), self.P.centerY()

    def drive(self):
        return self.lane.right(), self.lane.centerY()

    def corner(self):
        return self.R.right() - self.sw / 2, self.R.bottom() - self.sw / 2

    def bounds(self, res):
        return self.R.makeOutset(300, 300)

    def cues(self):
        return [("pencil", self.land_t, 0.4, {})] if (self.sfx and self.land_t) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R, L, A, sw = self.R, self.L, self.A, self.sw
        # the model's base board (basswood edge) with a shadow: a piece cut out of the town
        c.drawRect(R.makeOffset(26, 40), paint((0, 0, 0), 0.32 * a, blur=26))
        c.drawRect(R.makeOutset(26, 26), paint(PLY_DK, a))
        c.drawRect(R, paint(PLY, a))
        # streets: bottom and right, meeting at the corner
        Sb = skia.Rect.MakeLTRB(R.left(), R.bottom() - sw, R.right(), R.bottom())
        Sr = skia.Rect.MakeLTRB(R.right() - sw, R.top(), R.right(), R.bottom())
        for S in (Sb, Sr):
            c.drawRect(S, paint(CARD, a))
        kp = paint(CARD_LT, a, stroke=22)
        c.drawLine(R.left(), Sb.top() + 11, Sr.left() - 70, Sb.top() + 11, kp)
        c.drawLine(Sr.left() + 11, R.top(), Sr.left() + 11, Sb.top() - 70, kp)
        cp = skia.Path(); cp.moveTo(Sr.left() - 70, Sb.top() + 11); cp.quadTo(Sr.left() + 11, Sb.top() + 11, Sr.left() + 11, Sb.top() - 70)
        c.drawPath(cp, kp)
        dp = paint((236, 236, 228), 0.85 * a, stroke=10); dp.setPathEffect(skia.DashPathEffect.Make([70.0, 60.0], 0))
        c.drawLine(R.left(), Sb.centerY(), Sr.left() - 20, Sb.centerY(), dp)
        c.drawLine(Sr.centerX(), R.top(), Sr.centerX(), Sb.top() - 20, dp)
        zp = paint((236, 236, 228), 0.8 * a, stroke=16)                  # a zebra crossing at the corner
        for k in range(5):
            xx = Sr.left() - 120 - k * 46
            c.drawLine(xx, Sb.top() + 30, xx, Sb.bottom() - 30, zp)
        # the lot: grass verge, asphalt yard
        c.drawRect(L, paint(FLOCK, a)); _tile(c, flock_tex(), L, 1100.0, paint((255, 255, 255), a))
        c.drawRect(A, paint(_shade(CARD, 1.05), a))
        # the land: teal acrylic tint from land_t
        lt = ramp(t, self.land_t, 0.6) if self.land_t is not None else 0.0
        if lt > 0:
            tp = paint(TEAL, 0.30 * lt * a); tp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(L, tp)
            c.drawRect(L, paint(TEAL, 0.10 * lt * a))
        # drive-thru lane with arrows
        c.drawRoundRect(self.lane, 150, 150, paint(_shade(CARD_LT, 0.86), a, stroke=110))
        for j in range(3):
            ax_ = self.lane.left() + self.lane.width() * (0.28 + 0.22 * j)
            ay_ = self.lane.bottom()
            ar = skia.Path(); ar.moveTo(ax_ + 40, ay_ - 24); ar.lineTo(ax_ - 30, ay_); ar.lineTo(ax_ + 40, ay_ + 24)
            c.drawPath(ar, paint((240, 240, 232), 0.9 * a, stroke=11))
        for j in range(2):
            ax_ = self.lane.right()
            ay_ = self.lane.top() + self.lane.height() * (0.35 + 0.3 * j)
            ar = skia.Path(); ar.moveTo(ax_ - 24, ay_ + 40); ar.lineTo(ax_, ay_ - 30); ar.lineTo(ax_ + 24, ay_ + 40)
            c.drawPath(ar, paint((240, 240, 232), 0.9 * a, stroke=11))
        draw_restaurant(c, self.bx, self.by, self.bw, self.bh, a, WHITE, 5, True)
        # parking: two rows of stalls facing each other across an aisle, cars in some
        P = self.P
        n = max(3, int(P.width() / 150))
        sw_ = P.width() / n
        sd = P.height() * 0.34
        lp = paint((232, 232, 226), 0.9 * a, stroke=8)
        for r_, (ya, yb) in enumerate(((P.top(), P.top() + sd), (P.bottom() - sd, P.bottom()))):
            for j in range(n + 1):
                xx = P.left() + j * sw_
                c.drawLine(xx, ya, xx, yb, lp)
            yl = ya if r_ == 0 else yb
            c.drawLine(P.left(), yl, P.right(), yl, lp)
            for j in range(n):
                if _hash(j * 2.3 + 0.7 + r_ * 5.1) < 0.6:
                    draw_car(c, P.left() + (j + 0.5) * sw_, (ya + yb) / 2, sd * 0.78, sw_ * 0.56, 90 + 5 * (_hash(j + r_) - 0.5),
                             CAR_RGB[(j + 3 * r_) % len(CAR_RGB)], a)
        for j in range(2):
            ax_ = P.left() + P.width() * (0.35 + 0.3 * j)
            ay_ = P.centerY()
            ar = skia.Path(); ar.moveTo(ax_ - 40, ay_ - 24); ar.lineTo(ax_ + 30, ay_); ar.lineTo(ax_ - 40, ay_ + 24)
            c.drawPath(ar, paint((240, 240, 232), 0.9 * a, stroke=11))
        # the pole sign: a plain grey disc on a post at the corner (no logo); trees
        sx_, sy_ = L.right() - 120, L.bottom() - 120
        c.drawCircle(sx_ + 34, sy_ + 50, 62, paint((0, 0, 0), 0.3 * a))
        c.drawCircle(sx_, sy_, 62, paint((210, 212, 214), a))
        c.drawCircle(sx_, sy_, 62, paint((120, 124, 130), a, stroke=9))
        for j, (fx, fy) in enumerate(((L.left() + 60, L.top() + 60), (L.right() - 60, L.top() + 60), (L.left() + 60, L.bottom() - 60),
                                       (self.lane.centerX(), A.bottom() - 30))):
            draw_tree(c, fx, fy, 70, a, 40 + j, True)
        # the property line: pencil dash-dot, then teal drawn over it
        I = L.makeInset(22, 22)
        gp = paint(GHOST, 0.95 * a, stroke=12); gp.setPathEffect(skia.DashPathEffect.Make([60.0, 24.0, 10.0, 24.0], 0))
        c.drawRect(I, gp)
        if self.land_t is not None and t >= self.land_t:
            u = ease_out_cubic(ramp(t, self.land_t, 0.7))
            pth = skia.Path(); pth.addRect(I)
            tp2 = paint(TEAL, a, stroke=16); tp2.setPathEffect(skia.DashPathEffect.Make([52.0, 26.0], 0))
            c.drawPath(partial_path(pth, u), tp2)


class QuoteCard(Item):
    """A quote on a paper card that lies FACE DOWN from t_in (its back: a teal quote mark and a '?', no words) and turns
    over at flip_t: the quote in serif caps (one card line per entry of `lines`), a rule, and the attribution lines in
    condensed caps, which are part of the card (so the quote is never on screen without them); at hl_t a teal
    highlighter sweeps over attribution line hl_line. Add card.back() too (the face-down card before the turn: a separate
    item, so the face's words do not exist before flip_t). QuoteCard(x, y, w, h, t_in, flip_t, lines, attrib, hl_t=None,
    hl_line=1, rot=0.6)  (x, y = centre; attrib = a list of lines)."""
    z = 34

    def __init__(self, x, y, w, h, t_in, flip_t, lines, attrib, hl_t=None, hl_line=1, rot=0.6, size=None, asize=92, t_out=None,
                 z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.flip_t, self.lines, self.attrib = x, y, w, h, flip_t, lines, list(attrib)
        self.lay_t = t_in                                  # CardBack lies face down from here; this item exists from flip_t
        self.t_in = flip_t
        self.hl_t, self.hl_line, self.rot, self.size, self.asize = hl_t, hl_line, rot, size, asize

    def _layout(self, res):
        size = self.size or min(kit.fit(res, ln, self.w * 0.80, "serif", 0.02) for ln in self.lines)
        lh = size * 1.24
        y0 = self.y - self.h / 2 + 190 + size
        asz = min([self.asize] + [kit.fit(res, ln, self.w * 0.86, "cond", 0.06) for ln in self.attrib])
        ya = [self.y + self.h / 2 - 90 - (len(self.attrib) - 1 - i) * asz * 1.25 for i in range(len(self.attrib))]
        return size, lh, y0, asz, ya

    def texts_for_check(self, res):
        size, lh, y0, asz, ya = self._layout(res)
        out = [(ln, size, "serif", (self.x, y0 + i * lh)) for i, ln in enumerate(self.lines)]
        out += [(ln, asz, "cond", (self.x, ya[i])) for i, ln in enumerate(self.attrib)]
        return out

    def visible(self, t):
        return t >= self.flip_t - 0.01 and (self.t_out is None or t < self.t_out + 0.6)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - self.h / 2 - 300, self.w + 600, self.h + 600)

    def cues(self):
        return ([("pop", self.flip_t, 0.45, {})] + ([("marker", self.hl_t, 0.4, {})] if self.hl_t else [])) if self.sfx else []

    def back(self):
        """the face-down card before flip_t (a separate item, so the face's words do not exist before the turn)"""
        return CardBack(self)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        u = ramp(t, self.flip_t, 0.36)
        face = u >= 0.5
        sx = abs(math.cos(math.pi * u)) if 0 < u < 1 else 1.0
        lift = math.sin(math.pi * u) * 40 if 0 < u < 1 else 0.0
        c.save(); c.translate(self.x, self.y - lift); c.rotate(self.rot); c.scale(max(0.02, sx), 1.0); c.translate(-self.x, -self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(22, 36 + lift), paint((0, 0, 0), 0.30 * a, blur=26))
        c.drawRect(R, paint(PAPER, a))
        if not face:
            c.drawRect(R.makeInset(40, 40), paint(TEAL, 0.5 * a, stroke=8))
            draw_text(c, res, "\u201c", self.x - 60, self.y + 260, 620, "serif", TEAL, 0.85 * a, 0.0, "center")
            draw_text(c, res, "?", self.x + 300, self.y + 110, 300, "cond", TEAL_DEEP, 0.8 * a, 0.0, "center")
        else:
            size, lh, y0, asz, ya = self._layout(res)
            draw_text(c, res, "\u201c", R.left() + 130, R.top() + 255, 300, "serif", TEAL, 0.9 * a, 0.0, "center")
            for i, ln in enumerate(self.lines):
                draw_text(c, res, ln, self.x, y0 + i * lh, size, "serif", PAPER_INK, a, 0.02, "center")
            yr = ya[0] - asz * 1.15
            c.drawLine(self.x - self.w * 0.36, yr, self.x + self.w * 0.36, yr, paint(GHOST, a, stroke=6))
            for i, ln in enumerate(self.attrib):
                if self.hl_t is not None and t >= self.hl_t and i == self.hl_line:
                    full = text_width(res, ln, asz, "cond", 0.06)
                    v = ease_out_cubic(ramp(t, self.hl_t, 0.45))
                    hp = paint(TEAL, 0.34 * a); hp.setBlendMode(skia.BlendMode.kMultiply)
                    c.drawRect(skia.Rect.MakeLTRB(self.x - full / 2 - 18, ya[i] - asz * 0.92, self.x - full / 2 - 18 + (full + 36) * v,
                                                  ya[i] + asz * 0.22), hp)
                draw_text(c, res, ln, self.x, ya[i], asz, "cond", PAPER_INK, a, 0.06, "center")
        for (tx, ty, rr) in ((R.left() + 70, R.top() - 6, -16), (R.right() - 70, R.top() - 6, 14)):
            c.save(); c.translate(tx, ty); c.rotate(rr)
            c.drawRect(skia.Rect.MakeXYWH(-140, -40, 280, 80), paint(TAPE, 0.78 * a))
            c.restore()
        c.restore()


class CardBack(Item):
    """A QuoteCard lying face down, from the card's t_in until its flip_t (then the QuoteCard draws the turn-over)."""
    z = 34

    def __init__(self, card):
        super().__init__(card.lay_t, None, None, False)
        self.card = card

    def visible(self, t):
        return self.card.lay_t - 0.01 <= t < self.card.flip_t

    def bounds(self, res):
        return self.card.bounds(res)

    def draw(self, c, res, t):
        k = self.card
        a = ramp(t, k.lay_t, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(k.x, k.y); c.rotate(k.rot); c.translate(-k.x, -k.y)
        R = skia.Rect.MakeXYWH(k.x - k.w / 2, k.y - k.h / 2, k.w, k.h)
        c.drawRect(R.makeOffset(22, 36), paint((0, 0, 0), 0.30 * a, blur=26))
        c.drawRect(R, paint(PAPER, a))
        c.drawRect(R.makeInset(40, 40), paint(TEAL, 0.5 * a, stroke=8))
        draw_text(c, res, "\u201c", k.x - 60, k.y + 260, 620, "serif", TEAL, 0.85 * a, 0.0, "center")
        draw_text(c, res, "?", k.x + 300, k.y + 110, 300, "cond", TEAL_DEEP, 0.8 * a, 0.0, "center")
        for (tx, ty, rr) in ((R.left() + 70, R.top() - 6, -16), (R.right() - 70, R.top() - 6, 14)):
            c.save(); c.translate(tx, ty); c.rotate(rr)
            c.drawRect(skia.Rect.MakeXYWH(-140, -40, 280, 80), paint(TAPE, 0.78 * a))
            c.restore()
        c.restore()


class ParcelGrid(Item):
    """A grid of land parcels seen from straight above (4C; ONE PARCEL = 1% OF THE SITES): each a square of bare ground
    with a building roof on it. land=[(t, lo, hi, mat)] sets parcels' ground in a material in order (a sweep, 'teal' =
    teal acrylic: land McDonald's owns); roofs=[(t, lo, hi, style)] restyles roofs ('own' = a crisp white roof with a
    rooftop unit: a building it owns; 'dim' = pale); lease=[(t, lo, hi)] draws a dashed teal outline round parcels (held
    on a lease). Index order: row by row from the top-left. keys=[(x, y, kind, t)] draw legend swatches ('teal', 'own',
    'lease') at points. ParcelGrid(x, y, n, cols, s, t_in, gap=12, land=(), roofs=(), lease=(), keys=())  (x, y = top-left)"""
    z = 26

    def __init__(self, x, y, n, cols, s, t_in, gap=12, land=(), roofs=(), lease=(), keys=(), sweep=0.6, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cols, self.s, self.gap = x, y, n, cols, s, gap
        self.land, self.roofs, self.lease, self.keys, self.sweep = land, roofs, lease, keys, sweep
        self.rows = int(math.ceil(n / cols))

    def cell(self, i):
        col, row = i % self.cols, i // self.cols
        return self.x + col * (self.s + self.gap), self.y + row * (self.s + self.gap)

    def width(self):
        return self.cols * (self.s + self.gap) - self.gap

    def height(self):
        return self.rows * (self.s + self.gap) - self.gap

    def bounds(self, res):
        R = skia.Rect.MakeXYWH(self.x - 300, self.y - 300, self.width() + 600, self.height() + 600)
        for (kx, ky, _, _) in self.keys:
            R.join(skia.Rect.MakeXYWH(kx - 200, ky - 200, 400, 400))
        return R

    def cues(self):
        out = [("ticks", t_, 0.4, {}) for (t_, lo, hi, m) in self.land if t_ > 0.05]
        out += [("ticks", t_, 0.35, {}) for (t_, lo, hi, m) in self.roofs if t_ > 0.05]
        out += [("pencil", t_, 0.35, {}) for (t_, lo, hi) in self.lease if t_ > 0.05]
        return out if self.sfx else []

    def _state(self, i, t, ranges):
        """the latest (style, u) applied to index i at time t (u = 0..1, the sweep reaching it)"""
        st, uu = None, 0.0
        for r in ranges:
            t_, lo, hi = r[0], r[1], r[2]
            if lo <= i < hi:
                ti = t_ + self.sweep * (i - lo) / max(1, hi - lo)
                if t >= ti:
                    st, uu = (r[3] if len(r) > 3 else True), ramp(t, ti, 0.18)
        return st, uu

    def _ground(self, c, x, y, s, mat, a, u=1.0):
        if mat == "teal":
            c.drawRect(skia.Rect.MakeXYWH(x, y, s, s), paint((214, 196, 160), a))
            g = skia.GradientShader.MakeLinear([skia.Point(x, y), skia.Point(x + s, y + s)],
                                               [color((70, 206, 196), a * u), color(TEAL, a * u)])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g)
            c.drawRect(skia.Rect.MakeXYWH(x, y, s, s), gp)
            c.drawLine(x + 5, y + 5, x + s - 5, y + 5, paint(TEAL_HI, 0.7 * a * u, stroke=4))
            c.drawRect(skia.Rect.MakeXYWH(x, y, s, s), paint(TEAL_DK, 0.7 * a * u, stroke=3))
        else:
            c.drawRect(skia.Rect.MakeXYWH(x, y, s, s), paint((214, 196, 160), a))
            c.drawRect(skia.Rect.MakeXYWH(x, y, s, s), paint((178, 160, 126), 0.8 * a, stroke=3))

    def _roof(self, c, x, y, s, style, a, u=1.0):
        rs = s * 0.50
        rx, ry = x + (s - rs) / 2, y + (s - rs) / 2 - s * 0.02
        if style == "own":
            k = ease_out_back(u, 1.3)
            c.drawRect(skia.Rect.MakeXYWH(rx + s * 0.07, ry + s * 0.09, rs, rs), paint((0, 0, 0), 0.32 * a * u))
            c.drawRect(skia.Rect.MakeXYWH(rx, ry - (1 - k) * 10, rs, rs), paint(WHITE, a * u))
            c.drawRect(skia.Rect.MakeXYWH(rx, ry - (1 - k) * 10, rs, rs), paint((120, 124, 130), a * u, stroke=4))
            c.drawRect(skia.Rect.MakeXYWH(rx + rs * 0.20, ry + rs * 0.22 - (1 - k) * 10, rs * 0.30, rs * 0.26), paint((168, 170, 176), a * u))
        else:
            p = paint((150, 152, 150), 0.85 * a, stroke=4); p.setPathEffect(skia.DashPathEffect.Make([10.0, 7.0], 0))
            c.drawRect(skia.Rect.MakeXYWH(rx, ry, rs, rs), paint((236, 236, 232), 0.55 * a))
            c.drawRect(skia.Rect.MakeXYWH(rx, ry, rs, rs), p)

    def _lease(self, c, x, y, s, a, u=1.0):
        p = paint(TEAL, a * u, stroke=6); p.setPathEffect(skia.DashPathEffect.Make([14.0, 9.0], 0))
        c.drawRect(skia.Rect.MakeXYWH(x - 5, y - 5, s + 10, s + 10), p)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        s = self.s
        c.drawRect(skia.Rect.MakeXYWH(self.x - 30, self.y - 30, self.width() + 60, self.height() + 60).makeOffset(16, 24),
                   paint((0, 0, 0), 0.16 * a, blur=16))
        for i in range(self.n):
            x, y = self.cell(i)
            m, u = self._state(i, t, self.land)
            self._ground(c, x, y, s, "teal" if m == "teal" else "ground", a, u if m == "teal" else 1.0)
        for i in range(self.n):
            x, y = self.cell(i)
            st, u = self._state(i, t, self.roofs)
            self._roof(c, x, y, s, "own" if st == "own" else "dim", a, u if st == "own" else 1.0)
            lv, lu = self._state(i, t, self.lease)
            if lv:
                self._lease(c, x, y, s, a, lu)
        for (kx, ky, kind, kt) in self.keys:
            if t < kt:
                continue
            ka = a * ramp(t, kt, 0.3)
            if kind == "teal":
                self._ground(c, kx - s / 2, ky - s / 2, s, "teal", ka)
            elif kind == "own":
                self._ground(c, kx - s / 2, ky - s / 2, s, "ground", ka)
                self._roof(c, kx - s / 2, ky - s / 2, s, "own", ka)
            elif kind == "lease":
                self._ground(c, kx - s / 2, ky - s / 2, s, "ground", ka)
                self._lease(c, kx - s / 2, ky - s / 2, s, ka)


class GroundPlate(Item):
    """A flat ground plate under a pile of blocks (cabinet view, 4D): pale foam from t_in; at lit_t it becomes TEAL acrylic
    ('teal': land McDonald's owns) or a LEASE plate ('lease': faint teal with a dashed teal edge). GroundPlate(x, y, w, d,
    t_in, style='teal', lit_t=None)  (x, y = the front edge's left end; w = its width; d = its depth)"""
    z = 24

    def __init__(self, x, y, w, d, t_in, style="teal", lit_t=None, th=26.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.d, self.style, self.lit_t, self.th = x, y, w, d, style, lit_t, th

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 200, self.y - self.d - 200, self.x + self.w + self.d + 200, self.y + 200)

    def cues(self):
        return [("slide", self.lit_t, 0.35, {})] if (self.sfx and self.lit_t and self.lit_t > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, th = self.x, self.y, self.w, self.th
        dx, dy = DEPTH[0] * self.d, DEPTH[1] * self.d
        T = _slab_path(x, y - th, x + w, y - th, dx, dy)
        F = skia.Rect.MakeLTRB(x, y - th, x + w, y)
        S = skia.Path(); S.moveTo(x + w, y); S.lineTo(x + w + dx, y + dy); S.lineTo(x + w + dx, y - th + dy); S.lineTo(x + w, y - th); S.close()
        c.drawRect(F.makeOffset(14, 20), paint((0, 0, 0), 0.14 * a, blur=10))
        u = ramp(t, self.lit_t, 0.45) if self.lit_t is not None else 1.0
        base = MATS["dim"]
        for P_, k in ((S, 2), (T, 1)):
            c.drawPath(P_, paint(base[k], a))
        c.drawRect(F, paint(base[0], a))
        if u > 0:
            if self.style == "teal":
                front, top, side, edge = MATS["teal"]
                c.drawPath(S, paint(side, a * u)); c.drawPath(T, paint(top, a * u)); c.drawRect(F, paint(front, a * u))
                c.drawLine(x, y - th, x + w, y - th, paint(TEAL_HI, 0.8 * a * u, stroke=5))
            else:
                c.drawPath(T, paint(TEAL, 0.16 * a * u)); c.drawRect(F, paint(TEAL, 0.16 * a * u))
                p = paint(TEAL, a * u, stroke=7); p.setPathEffect(skia.DashPathEffect.Make([22.0, 13.0], 0))
                c.drawPath(T, p); c.drawRect(F, p)
        ep = paint((150, 152, 150), 0.5 * a, stroke=3)
        c.drawPath(T, ep); c.drawRect(F, ep); c.drawPath(S, ep)


class YearRoad(Item):
    """A road of years (4F): `years` grey-card segments from x0 (YEAR 0) to x0 + length (YEAR N) at y, a dashed centre
    line, a seam and a fibre-optic stud per year that lights teal once a model car (basswood: the franchisee) has passed
    it (the car drives from drive[0] to drive[1]); the road lies on a TEAL acrylic band (the site, McDonald's) from t_in;
    at site_t the band runs on past YEAR N under the fork; branches=[(x1, y1, t, kind)] fork from the road's end, each
    drawn on (road + its teal band) at its t, ending on a model: 'same' (the same basswood car drives on), 'new' (a white
    car arrives), 'closed' (a grey barrier). YearRoad(x0, y, length, years, t_in, drive, site_t, branches, rw=120)"""
    z = 22

    def __init__(self, x0, y, length, years, t_in, drive, site_t, branches, rw=120.0, band=300.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.length, self.years, self.drive, self.site_t = x0, y, length, years, drive, site_t
        self.branches, self.rw, self.band = branches, rw, band
        self.xe = x0 + length

    def year_x(self, k):
        return self.x0 + self.length * k / self.years

    def _bpath(self, x1, y1):
        p = skia.Path(); p.moveTo(self.xe, self.y)
        mx = self.xe + (x1 - self.xe) * 0.55
        p.cubicTo(mx, self.y, mx, y1, x1, y1)
        return p

    def bounds(self, res):
        ys = [b[1] for b in self.branches] + [self.y]
        xs = [b[0] for b in self.branches] + [self.xe]
        return skia.Rect.MakeLTRB(self.x0 - 400, min(ys) - 500, max(xs) + 600, max(ys) + 500)

    def cues(self):
        out = [("slide", self.drive[0], 0.35, {})] + [("pop", b[2], 0.4, {}) for b in self.branches if b[2] > 0.05]
        return out if self.sfx else []

    def _road(self, c, path, a, u=1.0, band=True, band_a=1.0):
        if band:
            bp = paint(TEAL, 0.95 * a * band_a, stroke=self.band); bp.setStrokeCap(skia.Paint.kButt_Cap)
            c.drawPath(partial_path(path, u), bp)
            hp = paint(TEAL_HI, 0.45 * a * band_a, stroke=self.band * 0.92); hp.setStrokeCap(skia.Paint.kButt_Cap)
            hp.setStyle(skia.Paint.kStroke_Style)
            c.drawPath(partial_path(path, u), paint(TEAL_DK, 0.25 * a * band_a, stroke=self.band * 0.06))
        kp = paint(CARD_LT, a, stroke=self.rw + 26); kp.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawPath(partial_path(path, u), kp)
        rp = paint(CARD, a, stroke=self.rw); rp.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawPath(partial_path(path, u), rp)
        dp = paint((236, 236, 228), 0.85 * a, stroke=8); dp.setPathEffect(skia.DashPathEffect.Make([34.0, 30.0], 0))
        c.drawPath(partial_path(path, u), dp)

    def _car_pos(self, t):
        t0, t1 = self.drive
        u = ease_in_out(ramp(t, t0, t1 - t0))
        return self.x0 + 40 + (self.length - 80) * u, u

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        main = skia.Path(); main.moveTo(self.x0 - 60, self.y); main.lineTo(self.xe, self.y)
        # the site's band past YEAR N (drawn on at site_t) under the fork
        su = ease_out_cubic(ramp(t, self.site_t, 0.6))
        if su > 0:
            pad = skia.Path(); pad.moveTo(self.xe - 10, self.y); pad.lineTo(self.xe + 260, self.y)
            bp = paint(TEAL, 0.95 * a, stroke=self.band); bp.setStrokeCap(skia.Paint.kButt_Cap)
            c.drawPath(partial_path(pad, su), bp)
        for (x1, y1, bt, kind) in self.branches:
            if t >= bt:
                bu = ease_out_cubic(ramp(t, bt, 0.45))
                p = self._bpath(x1, y1)
                bp = paint(TEAL, 0.95 * a, stroke=self.band * 0.8); bp.setStrokeCap(skia.Paint.kButt_Cap)
                c.drawPath(partial_path(p, bu), bp)
        self._road(c, main, a)
        for (x1, y1, bt, kind) in self.branches:
            if t >= bt:
                bu = ease_out_cubic(ramp(t, bt, 0.45))
                self._road(c, self._bpath(x1, y1), a, bu, band=False)
        # seams and studs, one per year
        cx_, cu = self._car_pos(t)
        for k in range(self.years + 1):
            xk = self.year_x(k)
            c.drawLine(xk, self.y - self.rw / 2, xk, self.y + self.rw / 2, paint((70, 72, 76), 0.8 * a, stroke=5))
            if k < self.years:
                xs = xk + self.length / self.years / 2
                lit = t >= self.drive[0] and cx_ >= xs
                ys = self.y + self.rw * 0.30
                if lit:
                    c.drawCircle(xs, ys, 26, paint(TEAL_HI, 0.35 * a))
                    c.drawCircle(xs, ys, 12, paint(TEAL_HI, a))
                else:
                    c.drawCircle(xs, ys, 10, paint((40, 42, 46), 0.9 * a))
        # the cars and the closed barrier at the branch ends
        same = [b for b in self.branches if b[3] == "same"]
        drawn_main = True
        if same and t >= same[0][2]:
            x1, y1, bt, _ = same[0]
            p = self._bpath(x1, y1)
            pm = skia.PathMeasure(p, False)
            u = ease_in_out(ramp(t, bt, 0.9))
            pos, tan = pm.getPosTan(pm.getLength() * u * 0.92)
            draw_car(c, pos.x(), pos.y(), 150, 74, math.degrees(math.atan2(tan.y(), tan.x())), WOOD, a)
            drawn_main = False
        if drawn_main:
            draw_car(c, cx_, self.y - self.rw * 0.18, 150, 74, 0.0, WOOD, a)
        for (x1, y1, bt, kind) in self.branches:
            if t < bt + 0.3:
                continue
            ka = a * ramp(t, bt + 0.3, 0.3)
            if kind == "new":
                u = ease_out_cubic(ramp(t, bt + 0.3, 0.6))
                draw_car(c, x1 - 120 + 60 * u, y1, 150, 74, 0.0, (236, 236, 232), ka)
            elif kind == "closed":
                bx_ = x1 - 40
                c.drawRect(skia.Rect.MakeXYWH(bx_ + 8, y1 - self.rw * 0.75 + 10, 30, self.rw * 1.5), paint((0, 0, 0), 0.25 * ka))
                c.drawRect(skia.Rect.MakeXYWH(bx_, y1 - self.rw * 0.75, 30, self.rw * 1.5), paint(GREY, ka))
                for j in range(4):
                    yy = y1 - self.rw * 0.75 + j * self.rw * 0.4 + 6
                    c.drawRect(skia.Rect.MakeXYWH(bx_, yy, 30, self.rw * 0.18), paint((60, 62, 66), ka))


class CarPark(Item):
    """The example restaurant's car park (ONE SPACE = $10,000 OF SALES): n stalls in `rows` rows (pairs of rows face
    each other across an aisle), numbered COLUMN by column from the top-left (so a range reads as a band from the left).
    The asphalt card from t_in; the white stall lines are painted on at lines_t (a sweep, left to right); paints=[(t, lo,
    hi, mat)] paint stalls in a material ('wood' royalty, 'teal' rent, 'grey' advertising, 'plain' = fresh white: what is
    left), a sweep over `sweep` s. building=True puts the restaurant's roof at the head of the car park.
    CarPark(x, y, n, rows, sw, sd, t_in, lines_t=None, aisle=46, paints=(), building=False)  (x, y = top-left)"""
    z = 26

    def __init__(self, x, y, n, rows, sw, sd, t_in, lines_t=None, aisle=46.0, paints=(), building=False, sweep=0.7, t_out=None,
                 z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.rows, self.sw, self.sd, self.aisle = x, y, n, rows, sw, sd, aisle
        self.lines_t = t_in if lines_t is None else lines_t
        self.paints, self.building, self.sweep = paints, building, sweep
        self.cols = int(math.ceil(n / rows))
        self.bh = sd * 3.0 if building else 0.0

    def row_y(self, r):
        return self.y + self.bh + r * self.sd + (r // 2) * self.aisle + (self.aisle * 0.6 if self.building else 0.0)

    def stall(self, i):
        col, row = i // self.rows, i % self.rows
        return skia.Rect.MakeXYWH(self.x + col * self.sw, self.row_y(row), self.sw, self.sd)

    def width(self):
        return self.cols * self.sw

    def height(self):
        return self.row_y(self.rows - 1) + self.sd - self.y

    def bbox(self, lo, hi):
        R = self.stall(lo)
        for i in range(lo, hi):
            R.join(self.stall(i))
        return R

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - 300, self.width() + 600, self.height() + 600)

    def cues(self):
        out = [("slide", self.lines_t, 0.4, {})] if self.lines_t > 0.05 else []
        out += [("ticks", t_, 0.45, {}) for (t_, lo, hi, m) in self.paints if t_ > 0.05]
        return out if self.sfx else []

    def _fill(self, c, R, mat, a):
        I = R.makeInset(self.sw * 0.10, self.sd * 0.07)
        if mat == "plain":
            c.drawRect(I, paint((236, 236, 230), 0.92 * a))
            return
        front, top, side, edge = MATS[mat]
        if mat == "teal":
            g = skia.GradientShader.MakeLinear([skia.Point(I.left(), I.top()), skia.Point(I.left(), I.bottom())],
                                               [color((70, 206, 196), a), color(TEAL, a)])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g); c.drawRect(I, gp)
            c.drawLine(I.left() + 3, I.top() + 4, I.right() - 3, I.top() + 4, paint(TEAL_HI, 0.8 * a, stroke=3))
        else:
            c.drawRect(I, paint(front, a))
            if mat == "wood":
                for k in range(2):
                    yy = I.top() + I.height() * (0.3 + 0.4 * k)
                    c.drawLine(I.left() + 3, yy, I.right() - 3, yy, paint(WOOD_DK, 0.35 * a, stroke=2))
        c.drawRect(I, paint(_shade(side, 0.85), 0.8 * a, stroke=2.5))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        W_, H_ = self.width(), self.height()
        Rr = skia.Rect.MakeXYWH(self.x - 40, self.y - 40, W_ + 80, H_ + 80)
        c.drawRect(Rr.makeOffset(16, 26), paint((0, 0, 0), 0.22 * a, blur=18))
        c.drawRect(Rr, paint(CARD_LT, a))
        A = skia.Rect.MakeXYWH(self.x - 20, self.y + (self.bh if self.building else 0) - 20, W_ + 40,
                               H_ - (self.bh if self.building else 0) + 40)
        c.drawRect(A, paint(_shade(CARD, 0.95), a))
        if self.building:
            draw_restaurant(c, self.x + W_ * 0.30, self.y + self.bh * 0.42, W_ * 0.34, self.bh * 0.62, a, WHITE, 7, True)
            for j in range(3):
                draw_tree(c, self.x + W_ * (0.62 + 0.13 * j), self.y + self.bh * 0.40, self.sd * 0.55, a, 60 + j, True)
        # paints (under the lines)
        for (t_, lo, hi, mat) in self.paints:
            for i in range(lo, min(hi, self.n)):
                ti = t_ + self.sweep * (i - lo) / max(1, hi - lo)
                if t >= ti:
                    self._fill(c, self.stall(i), mat, a * ramp(t, ti, 0.12))
        # the lines, painted on left -> right
        u = ramp(t, self.lines_t, 0.8)
        if u <= 0:
            return
        xl = self.x + (W_ + 2) * u
        lp = paint((240, 240, 234), 0.95 * a, stroke=max(3.0, self.sw * 0.07))
        for r in range(self.rows):
            yt = self.row_y(r)
            facing_down = (r % 2 == 0)
            for k in range(self.cols + 1):
                xx = self.x + k * self.sw
                if xx > xl:
                    break
                if facing_down:
                    c.drawLine(xx, yt, xx, yt + self.sd * 0.86, lp)
                else:
                    c.drawLine(xx, yt + self.sd * 0.14, xx, yt + self.sd, lp)
            yb = yt if facing_down else yt + self.sd
            c.drawLine(self.x, yb, min(xl, self.x + W_), yb, lp)


class Chip(Item):
    """A small slab of a material with a label on its front face (5B: a term's cut of sales): pale until lit_t, then its
    material with a pop. Chip(x, y, w, h, t_in, mat, text, lit_t, size=110)  (x, y = the front face's top-left)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, mat, text, lit_t, size=110, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.mat, self.text, self.lit_t, self.size = x, y, w, h, mat, text, lit_t, size

    def texts_for_check(self, res):
        sz = min(self.size, kit.fit(res, self.text, self.w * 0.84, "cond", 0.04))
        return [(self.text, sz, "cond", (self.x + self.w / 2, self.y + self.h / 2 + sz * 0.36))]

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - self.h - 200, self.w + self.h + 400, self.h * 2 + 400)

    def cues(self):
        return [("pop", self.lit_t, 0.4, {})] if (self.sfx and self.lit_t > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        lit = t >= self.lit_t
        mat = self.mat if lit else "dim"
        k = 1 + 0.08 * (1 - ease_out_cubic(ramp(t, self.lit_t, 0.35))) if lit else 1.0
        x, y, w, h = self.x, self.y, self.w, self.h
        cx, cy = x + w / 2, y + h / 2
        c.save(); c.translate(cx, cy); c.scale(k, k); c.translate(-cx, -cy)
        d = h * 0.55
        dx, dy = DEPTH[0] * d, DEPTH[1] * d
        F = skia.Rect.MakeXYWH(x, y, w, h)
        T = _slab_path(x, y, x + w, y, dx, dy)
        S = skia.Path(); S.moveTo(x + w, y + h); S.lineTo(x + w + dx, y + h + dy); S.lineTo(x + w + dx, y + dy); S.lineTo(x + w, y); S.close()
        front, top, side, edge = MATS[mat]
        c.drawRect(F.makeOffset(16, 22), paint((0, 0, 0), 0.16 * a, blur=12))
        c.drawPath(S, paint(side, a)); c.drawPath(T, paint(top, a)); c.drawRect(F, paint(front, a))
        if mat == "wood":
            for j in range(3):
                yy = y + h * (0.25 + 0.25 * j)
                c.drawLine(x + 10, yy, x + w - 10, yy + 5 * (_hash(j) - 0.5), paint(WOOD_DK, 0.3 * a, stroke=3))
        c.drawLine(x, y, x + w, y, paint(edge, 0.9 * a, stroke=4))
        ep = paint(_shade(side, 0.8), 0.6 * a, stroke=3)
        c.drawRect(F, ep); c.drawPath(T, ep); c.drawPath(S, ep)
        ink = (255, 255, 255) if (mat == "teal" and lit) else (INK if lit else DIMTXT)
        sz = min(self.size, kit.fit(res, self.text, w * 0.84, "cond", 0.04))
        draw_text(c, res, self.text, cx, cy + sz * 0.36, sz, "cond", ink, a, 0.04, "center")
        c.restore()


class Receipt(Item):
    """An adding-machine tape (5C): a narrow paper strip that prints line by line as the voice works the sum out (the
    paper feeds down; a torn zigzag edge at its foot). lines=[(label, value, t, style)]: style 'plain', 'sum' (bold, after
    a rule), 'key' (the result, a teal highlight), 'stamp' (a teal ESTIMATE-style stamp; label only), 'rule' (a dashed
    separator), 'head' (small caps heading). Receipt(x, y, w, t_in, lines, row_h=100, size=84)  (x = centre, y = top)"""
    z = 34

    def __init__(self, x, y, w, t_in, lines, row_h=100.0, size=84, rot=-0.6, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.lines, self.row_h, self.size, self.rot = x, y, w, lines, row_h, size, rot
        self.top = 70.0

    def _row_y(self, i):
        return self.y + self.top + (i + 1) * self.row_h - self.row_h * 0.28

    def texts_for_check(self, res):
        out = []
        L, R = self.x - self.w / 2 + 70, self.x + self.w / 2 - 70
        for i, (lab, val, t_, st) in enumerate(self.lines):
            if st == "rule":
                continue
            yb = self._row_y(i)
            sz = self.size if st != "head" else self.size
            if lab:
                wl = text_width(res, lab, sz, "cond", 0.05)
                xc = (self.x if st == "stamp" else L + wl / 2)
                out.append((lab, sz, "cond", (xc, yb)))
            if val:
                wv = text_width(res, val, sz, "cond", 0.04)
                out.append((val, sz, "cond", (R - wv / 2, yb)))
        return out

    def height(self):
        return self.top + len(self.lines) * self.row_h + 80

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - 300, self.w + 600, self.height() + 600)

    def cues(self):
        return [("ticks", t_, 0.3, {}) for (_, _, t_, st) in self.lines if t_ > 0.05 and st != "rule"] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        # how far the paper has fed: up to the last printed line
        shown = [i for i, ln in enumerate(self.lines) if t >= ln[2]]
        last = max(shown) if shown else -1
        feed = self.top + (last + 1) * self.row_h + 80
        if shown:
            tl = self.lines[last][2]
            feed -= self.row_h * (1 - ease_out_cubic(ramp(t, tl, 0.25)))
        feed = max(feed, self.top + 140)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        x0, x1 = self.x - self.w / 2, self.x + self.w / 2
        y1 = self.y + feed
        P = skia.Path(); P.moveTo(x0, self.y); P.lineTo(x1, self.y); P.lineTo(x1, y1)
        nz = int(self.w / 50)
        for k in range(nz + 1):
            xx = x1 - k * self.w / nz
            P.lineTo(xx, y1 + (18 if k % 2 else 0))
        P.lineTo(x0, self.y); P.close()
        c.save(); c.translate(18, 30); c.drawPath(P, paint((0, 0, 0), 0.28 * a, blur=20)); c.restore()
        c.drawPath(P, paint(PAPER, a))
        c.drawLine(x0 + 30, self.y + 24, x1 - 30, self.y + 24, paint(GHOST, 0.7 * a, stroke=5))
        L, R = x0 + 70, x1 - 70
        for i, (lab, val, t_, st) in enumerate(self.lines):
            if t < t_:
                continue
            k = ramp(t, t_, 0.18)
            yb = self._row_y(i)
            if st == "rule":
                p = paint(INK, 0.6 * a * k, stroke=5); p.setPathEffect(skia.DashPathEffect.Make([18.0, 12.0], 0))
                c.drawLine(L, yb - self.size * 0.3, R, yb - self.size * 0.3, p)
                continue
            if st == "key":
                hp = paint(TEAL, 0.30 * a * k); hp.setBlendMode(skia.BlendMode.kMultiply)
                c.drawRect(skia.Rect.MakeLTRB(L - 24, yb - self.size * 0.95, R + 24, yb + self.size * 0.28), hp)
            if st == "sum":
                c.drawLine(L, yb - self.row_h * 0.86, R, yb - self.row_h * 0.86, paint(INK, 0.85 * a * k, stroke=6))
            if st == "stamp":
                sw_ = text_width(res, lab, self.size, "cond", 0.12) + 80
                c.save(); c.translate(self.x, yb - self.size * 0.35); c.rotate(-4)
                c.drawRoundRect(skia.Rect.MakeXYWH(-sw_ / 2, -self.size * 0.72, sw_, self.size * 1.44), 14, 14,
                                paint(TEAL, a * k, stroke=8))
                draw_text(c, res, lab, 0, self.size * 0.36, self.size, "cond", TEAL_DEEP, a * k, 0.12, "center")
                c.restore()
                continue
            col = TEAL_DEEP if st == "key" else (MUTE if st == "head" else PAPER_INK)
            if lab:
                draw_text(c, res, lab, L, yb, self.size, "cond", col, a * k, 0.05, "left")
            if val:
                draw_text(c, res, val, R, yb, self.size, "cond", col, a * k, 0.04, "right")
        c.restore()


class YearPlanner(Item):
    """A year as a wall planner (5E): 12 month tiles (paper, a faint grid of days); at fill_t each month gets its
    payment strip (basswood royalty + teal rent, in the example's proportion `split` = rent share); at month_t one tile
    lifts out (a teal outline); at day_t one day cell in it lights teal. YearPlanner(x, y, cols, rows, tw, th, t_in,
    fill_t, month_t, day_t, split=0.714, gap=26)  (x, y = top-left). month_xy() / day_xy() = anchors."""
    z = 28

    def __init__(self, x, y, cols, rows, tw, th, t_in, fill_t, month_t, day_t, split=0.714, gap=26.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.rows, self.tw, self.th, self.gap = x, y, cols, rows, tw, th, gap
        self.fill_t, self.month_t, self.day_t, self.split = fill_t, month_t, day_t, split
        self.mi, self.di = 0, 17

    def tile(self, k):
        col, row = k % self.cols, k // self.cols
        return self.x + col * (self.tw + self.gap), self.y + row * (self.th + self.gap)

    def _day_rect(self, tx, ty, d):
        gx, gy = tx + self.tw * 0.08, ty + self.th * 0.20
        cw, ch = self.tw * 0.84 / 7, self.th * 0.48 / 5
        col, row = d % 7, d // 7
        return skia.Rect.MakeXYWH(gx + col * cw, gy + row * ch, cw, ch)

    def _lift(self, t):
        k = ease_out_back(ramp(t, self.month_t, 0.35), 1.3)
        return -DEPTH[0] * 90 * k, -DEPTH[1] * 90 * k - 40 * k

    def month_xy(self):
        tx, ty = self.tile(self.mi)
        return tx + self.tw / 2, ty + self.th / 2

    def day_xy(self, t=1e9):
        tx, ty = self.tile(self.mi)
        ox, oy = self._lift(t)
        r = self._day_rect(tx + ox, ty + oy, self.di)
        return r.centerX(), r.centerY()

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - 300, self.cols * (self.tw + self.gap) + 600, self.rows * (self.th + self.gap) + 600)

    def cues(self):
        out = [("ticks", self.fill_t, 0.4, {}), ("slide", self.month_t, 0.35, {}), ("pop", self.day_t, 0.45, {})]
        return [q for q in out if q[1] > 0.05] if self.sfx else []

    def _tile(self, c, tx, ty, a, fu, lifted=False, du=0.0):
        R = skia.Rect.MakeXYWH(tx, ty, self.tw, self.th)
        c.drawRect(R.makeOffset(10 if not lifted else 30, 14 if not lifted else 44), paint((0, 0, 0), (0.16 if not lifted else 0.3) * a, blur=10))
        c.drawRect(R, paint(PAPER, a))
        c.drawRect(skia.Rect.MakeXYWH(tx, ty, self.tw, self.th * 0.12), paint((214, 216, 214), a))
        gp = paint(GHOST, 0.9 * a, stroke=2.5)
        for d in range(31):
            c.drawRect(self._day_rect(tx, ty, d).makeInset(3, 3), gp)
        if fu > 0:
            yb = ty + self.th * 0.74
            hh = self.th * 0.16
            ww = (self.tw * 0.84) * fu
            x0 = tx + self.tw * 0.08
            wr = ww * self.split
            c.drawRect(skia.Rect.MakeXYWH(x0, yb, wr, hh), paint(TEAL, a))
            c.drawRect(skia.Rect.MakeXYWH(x0 + wr, yb, ww - wr, hh), paint(WOOD, a))
        if du > 0:
            r = self._day_rect(tx, ty, self.di).makeInset(2, 2)
            c.drawRect(r, paint(TEAL, a * du))
        c.drawRect(R, paint((150, 152, 150), 0.7 * a, stroke=3 if not lifted else 0.01))
        if lifted:
            c.drawRect(R.makeOutset(8, 8), paint(TEAL, a, stroke=10))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for k in range(self.cols * self.rows):
            tx, ty = self.tile(k)
            fu = ease_out_cubic(ramp(t, self.fill_t + 0.05 * k, 0.3))
            if k == self.mi and t >= self.month_t:
                c.drawRect(skia.Rect.MakeXYWH(tx, ty, self.tw, self.th), paint(GHOST, 0.6 * a, stroke=4))
                continue
            self._tile(c, tx, ty, a, fu)
        if t >= self.month_t:
            tx, ty = self.tile(self.mi)
            ox, oy = self._lift(t)
            self._tile(c, tx + ox, ty + oy, a, 1.0, lifted=True, du=ramp(t, self.day_t, 0.2))


class PunchTicket(Ticket):
    """1B's teal ticket again, punched at punch_t (5E): a round hole is punched through its top-right corner (the foam
    shows; the paper disc pops away). PunchTicket(x, y, w, h, t_in, line, sub, punch_t, rot=-2.5)"""

    def __init__(self, x, y, w, h, t_in, line, sub, punch_t, rot=-2.5, size=None, t_out=None, z=None, sfx=True):
        super().__init__(x, y, w, h, t_in, line, sub, rot, size, t_out, z, sfx)
        self.punch_t = punch_t

    def cues(self):
        return ([("pop", self.punch_t, 0.55, {})] if self.punch_t > 0.05 else []) if self.sfx else []

    def draw(self, c, res, t):
        super().draw(c, res, t)
        if t < self.punch_t:
            return
        a = self.fade(t)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        hx, hy, r = self.w / 2 - self.h * 0.26, -self.h * 0.27, self.h * 0.11
        c.drawCircle(hx, hy, r, paint(FOAM_DK, a))
        c.drawCircle(hx, hy, r, paint(TEAL_DK, a, stroke=6))
        c.drawCircle(hx + r * 0.25, hy + r * 0.25, r * 0.75, paint((0, 0, 0), 0.12 * a))
        u = ramp(t, self.punch_t, 0.7)
        if u < 1:                                  # the paper disc pops away and falls
            dx_, dy_ = 90 * u, -120 * u + 420 * u * u
            c.drawCircle(hx + dx_, hy + dy_, r, paint(TEAL, a * (1 - u)))
        c.restore()


def draw_cost_icon(c, x, y, s, kind, a=1.0, lit=True):
    """A small model icon on the franchisee's cost tray (5F), centred on (x, y), about s across; lit=False draws it pale.
    kinds: food (a box and a cup), crew (a figure), power (a bulb), fryer (a steel fryer with a basket), tax (a tax bill on
    a site), shield (insurance), wrench (upkeep), loan (a stack of coins)."""
    if a <= 0:
        return
    W_ = WHITE if lit else (230, 230, 226)
    WD = WHITE_DK if lit else (214, 214, 210)
    STL = (178, 184, 190) if lit else (222, 222, 218)
    WO = WOOD if lit else (232, 226, 214)
    WK = WOOD_DK if lit else (214, 206, 192)
    IK = INK if lit else (196, 196, 192)
    sh = 0.22 * a if lit else 0.06 * a
    if kind == "food":
        bs = s * 0.42
        draw_block(c, x - s * 0.40, y + s * 0.30, bs, "white" if lit else "dim", a, hfrac=0.62, shadow=False)
        cx_, cb, cw, ch = x + s * 0.20, y + s * 0.30, s * 0.24, s * 0.46
        P = skia.Path(); P.moveTo(cx_ - cw / 2, cb - ch); P.lineTo(cx_ + cw / 2, cb - ch); P.lineTo(cx_ + cw * 0.38, cb); P.lineTo(cx_ - cw * 0.38, cb); P.close()
        c.drawPath(P, paint(W_, a)); c.drawPath(P, paint(WD, a, stroke=4))
        c.drawLine(cx_ + 6, cb - ch - 6, cx_ + 22, cb - ch - 60, paint(GREY if lit else (220, 220, 216), a, stroke=6))
    elif kind == "crew":
        draw_figure(c, x, y + s * 0.40, s * 0.80, "wood" if lit else "dim", a, seed=4)
    elif kind == "power":
        c.drawCircle(x + s * 0.06, y - s * 0.06, s * 0.27, paint((0, 0, 0), sh))
        c.drawCircle(x, y - s * 0.10, s * 0.26, paint((252, 248, 228) if lit else (236, 236, 232), a))
        c.drawCircle(x, y - s * 0.10, s * 0.26, paint(WD, a, stroke=5))
        c.drawRect(skia.Rect.MakeXYWH(x - s * 0.12, y + s * 0.14, s * 0.24, s * 0.22), paint(STL, a))
        for k in range(3):
            c.drawLine(x - s * 0.12, y + s * (0.18 + 0.06 * k), x + s * 0.12, y + s * (0.18 + 0.06 * k), paint(IK, 0.5 * a, stroke=3))
        fp = skia.Path(); fp.moveTo(x - s * 0.08, y - s * 0.02); fp.lineTo(x - s * 0.02, y - s * 0.18); fp.lineTo(x + s * 0.03, y - s * 0.04)
        fp.lineTo(x + s * 0.08, y - s * 0.18)
        c.drawPath(fp, paint(WK if lit else (210, 210, 206), a, stroke=5))
    elif kind == "fryer":
        R = skia.Rect.MakeXYWH(x - s * 0.34, y - s * 0.18, s * 0.68, s * 0.52)
        c.drawRect(R.makeOffset(s * 0.05, s * 0.06), paint((0, 0, 0), sh))
        c.drawRect(R, paint(STL, a)); c.drawRect(R, paint(IK, 0.4 * a, stroke=4))
        c.drawRect(skia.Rect.MakeXYWH(x - s * 0.28, y - s * 0.30, s * 0.56, s * 0.12), paint((150, 156, 162) if lit else (226, 226, 222), a))
        c.drawLine(x + s * 0.10, y - s * 0.30, x + s * 0.30, y - s * 0.44, paint(IK, 0.8 * a, stroke=7))
        for k in range(3):
            c.drawLine(x - s * 0.24 + k * s * 0.2, y + s * 0.02, x - s * 0.16 + k * s * 0.2, y + s * 0.02, paint(IK, 0.5 * a, stroke=4))
    elif kind == "tax":
        R = skia.Rect.MakeXYWH(x - s * 0.26, y - s * 0.38, s * 0.52, s * 0.70)
        c.drawRect(R.makeOffset(s * 0.05, s * 0.06), paint((0, 0, 0), sh))
        c.drawRect(R, paint(PAPER if lit else (240, 240, 236), a)); c.drawRect(R, paint(IK, 0.35 * a, stroke=3))
        hp = skia.Path(); hp.moveTo(x - s * 0.14, y - s * 0.10); hp.lineTo(x, y - s * 0.24); hp.lineTo(x + s * 0.14, y - s * 0.10)
        hp.lineTo(x + s * 0.14, y + s * 0.04); hp.lineTo(x - s * 0.14, y + s * 0.04); hp.close()
        c.drawPath(hp, paint(WO, a)); c.drawPath(hp, paint(WK, a, stroke=3))
        for k in range(3):
            c.drawLine(x - s * 0.18, y + s * (0.12 + 0.06 * k), x + s * 0.18, y + s * (0.12 + 0.06 * k), paint(IK, 0.45 * a, stroke=3))
    elif kind == "shield":
        P = skia.Path(); P.moveTo(x, y - s * 0.38); P.lineTo(x + s * 0.30, y - s * 0.26); P.lineTo(x + s * 0.26, y + s * 0.08)
        P.quadTo(x + s * 0.18, y + s * 0.30, x, y + s * 0.40); P.quadTo(x - s * 0.18, y + s * 0.30, x - s * 0.26, y + s * 0.08)
        P.lineTo(x - s * 0.30, y - s * 0.26); P.close()
        c.save(); c.translate(s * 0.05, s * 0.06); c.drawPath(P, paint((0, 0, 0), sh)); c.restore()
        c.drawPath(P, paint(W_, a)); c.drawPath(P, paint(IK, 0.45 * a, stroke=5))
        c.drawLine(x, y - s * 0.28, x, y + s * 0.30, paint(WD, a, stroke=5))
    elif kind == "wrench":
        c.save(); c.translate(x, y); c.rotate(-40)
        c.drawRoundRect(skia.Rect.MakeXYWH(-s * 0.07 + s * 0.04, -s * 0.30 + s * 0.05, s * 0.14, s * 0.62), s * 0.05, s * 0.05, paint((0, 0, 0), sh))
        c.drawRoundRect(skia.Rect.MakeXYWH(-s * 0.07, -s * 0.30, s * 0.14, s * 0.62), s * 0.05, s * 0.05, paint(STL, a))
        c.drawCircle(0, -s * 0.34, s * 0.15, paint(STL, a))
        c.drawRect(skia.Rect.MakeXYWH(-s * 0.05, -s * 0.52, s * 0.10, s * 0.18), paint(FOAM if lit else (240, 240, 236), a))
        c.drawCircle(0, -s * 0.34, s * 0.15, paint(IK, 0.4 * a, stroke=3))
        c.restore()
    elif kind == "loan":
        for k in range(4):
            yy = y + s * 0.26 - k * s * 0.12
            R = skia.Rect.MakeXYWH(x - s * 0.26, yy - s * 0.08, s * 0.52, s * 0.14)
            if k == 0:
                c.drawOval(R.makeOffset(s * 0.05, s * 0.05), paint((0, 0, 0), sh))
            c.drawOval(R, paint(WO, a)); c.drawOval(R, paint(WK, a, stroke=3))
        R = skia.Rect.MakeXYWH(x + s * 0.06, y - s * 0.36, s * 0.30, s * 0.30)
        c.drawRect(R, paint(PAPER if lit else (240, 240, 236), a)); c.drawRect(R, paint(IK, 0.4 * a, stroke=3))
        c.drawLine(R.left() + 8, R.centerY(), R.right() - 8, R.centerY(), paint(IK, 0.5 * a, stroke=3))


class CostTray(Item):
    """A model-maker's tray of the franchisee's own costs (5F): a basswood-rimmed foam tray with cells (cols a row); each
    cell holds a small model icon, pale from t_in, set down in colour on its word. icons=[(kind, t)] (see
    draw_cost_icon). CostTray(x, y, w, h, t_in, icons, cols=4)  (x, y = top-left). cell_xy(k) = a cell's icon centre."""
    z = 26

    def __init__(self, x, y, w, h, t_in, icons, cols=4, icon=260.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.icons, self.cols, self.icon = x, y, w, h, icons, cols, icon
        self.rows = int(math.ceil(len(icons) / cols))
        self.cw, self.ch = (w - 80) / cols, (h - 80) / self.rows

    def cell_xy(self, k):
        col, row = k % self.cols, k // self.cols
        return self.x + 40 + (col + 0.5) * self.cw, self.y + 40 + row * self.ch + self.ch * 0.40

    def label_y(self, k):
        row = k // self.cols
        return self.y + 40 + row * self.ch + self.ch * 0.86

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - 300, self.w + 600, self.h + 600)

    def cues(self):
        return [("pop", t_, 0.35, {}) for (_, t_) in self.icons if t_ > 0.05] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x, self.y, self.w, self.h)
        c.drawRoundRect(R.makeOffset(20, 30), 40, 40, paint((0, 0, 0), 0.28 * a, blur=22))
        c.drawRoundRect(R, 40, 40, paint(WOOD, a))
        for k in range(4):
            yy = R.top() + 12 + k * 7
            c.drawLine(R.left() + 50, yy, R.right() - 50, yy + 3, paint(WOOD_DK, 0.25 * a, stroke=3))
        I = R.makeInset(30, 30)
        c.drawRoundRect(I, 22, 22, paint(FOAM, a))
        c.drawRoundRect(I, 22, 22, paint(WOOD_DK, 0.7 * a, stroke=6))
        gp = paint(GHOST, 0.8 * a, stroke=4)
        for col in range(1, self.cols):
            xx = self.x + 40 + col * self.cw
            c.drawLine(xx, I.top() + 30, xx, I.bottom() - 30, gp)
        for row in range(1, self.rows):
            yy = self.y + 40 + row * self.ch
            c.drawLine(I.left() + 30, yy, I.right() - 30, yy, gp)
        for k, (kind, t_) in enumerate(self.icons):
            cx, cy = self.cell_xy(k)
            if t < t_:
                draw_cost_icon(c, cx, cy, self.icon, kind, a, lit=False)
                continue
            u = ramp(t, t_, 0.3)
            drop = (1 - ease_out_back(u, 1.4)) * 120
            draw_cost_icon(c, cx, cy - drop, self.icon, kind, a, lit=True)


# ==================================================================== stage 4 (chapter VI and the finale; nothing above changed)
MATS["teal_lt"] = ((150, 214, 208), (192, 234, 228), (96, 168, 160), (226, 250, 246))   # pale teal acrylic: rent already signed


class DropBar(Item):
    """(stage 4, 6A) One figure in two years as a ROW of massing blocks on ONE scale (ONE BLOCK = $1 BILLION): n0 blocks
    (2019) from t_in; at drop_t the part beyond n1 (2020) lifts off and fades, leaving its pencil outline (what the year
    took) and a dashed teal tick where 2019 ended. With n1 >= n0 nothing lifts ('barely moved').
    DropBar(x, y, n0, n1, s, t_in, mat, drop_t)  (x, y = the first block's front-face bottom-left); end_x(n)"""
    z = 30

    def __init__(self, x, y, n0, n1, s, t_in, mat, drop_t=None, gap=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n0, self.n1, self.s, self.mat, self.drop_t = x, y, n0, n1, s, mat, drop_t
        self.gap = s * 0.05 if gap is None else gap
        self.pitch = s + self.gap

    def end_x(self, n):
        i = int(math.floor(n - 1e-9))
        return self.x + i * self.pitch + (n - i) * self.s

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 200, self.y - self.s * 2.4 - 200, self.end_x(max(self.n0, self.n1)) + self.s + 300,
                                  self.y + 250)

    def cues(self):
        return [("slide", self.drop_t, 0.35, {})] if (self.sfx and self.drop_t and self.n1 < self.n0) else []

    def _pieces(self, lo, hi):
        out, i = [], int(math.floor(lo + 1e-9))
        while i < hi - 1e-9:
            a_, b_ = max(lo, i), min(hi, i + 1)
            if b_ - a_ > 1e-6:
                out.append((self.x + i * self.pitch + (a_ - i) * self.s, b_ - a_, i))
            i += 1
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        s = self.s
        dropped = self.drop_t is not None and t >= self.drop_t
        keep = min(self.n0, self.n1) if dropped else self.n0
        if self.n1 > self.n0 and dropped:
            keep = self.n1
        if dropped and self.n1 < self.n0:
            for (xx, wf, i) in self._pieces(self.n1, self.n0):
                draw_block(c, xx, self.y, s, "ghost", a, wfrac=wf)
        # one ground shadow along the row (the lamp is up-left)
        xe = self.end_x(keep)
        Sh = skia.Path(); Sh.moveTo(self.x + s * 0.2, self.y); Sh.lineTo(xe + s * 0.45, self.y)
        Sh.lineTo(xe + s * 0.45 + DEPTH[0] * s, self.y + s * 0.10); Sh.lineTo(self.x + s * 0.2, self.y + s * 0.10); Sh.close()
        c.drawPath(Sh, paint((0, 0, 0), 0.12 * a, blur=s * 0.08))
        pcs = self._pieces(0.0, keep)
        for k, (xx, wf, i) in enumerate(pcs):
            draw_block(c, xx, self.y, s, self.mat, a, wfrac=wf, seed=i, shadow=(k == len(pcs) - 1))
        if dropped and self.n1 < self.n0:
            u = ramp(t, self.drop_t, 0.7)
            if u < 1:
                lift = ease_out_cubic(u) * s * 1.1
                for (xx, wf, i) in self._pieces(self.n1, self.n0):
                    draw_block(c, xx, self.y - lift, s, self.mat, a * (1 - u), wfrac=wf, seed=i, shadow=False,
                               outline=TEAL if u < 0.5 else None)
            xe0 = self.end_x(self.n0) + DEPTH[0] * s * 0.5
            dp = paint(TEAL, a * ramp(t, self.drop_t + 0.2, 0.3), stroke=max(5.0, s * 0.05))
            dp.setPathEffect(skia.DashPathEffect.Make([s * 0.12, s * 0.08], 0))
            c.drawLine(xe0, self.y + s * 0.18, xe0, self.y - s * 1.45, dp)


class FilingPage(Item):
    """(stage 4, 6C) A page of a filing, a RECREATION: a header and a sub in condensed caps, grey rows of body copy (no
    filler words) above and below the ONE passage that is quoted, its words typeset in serif; a teal highlighter sweeps
    over the passage, line by line, from hl_t. FilingPage(x, y, w, h, t_in, header, sub, quote_lines, hl_t, rot=0.0,
    size=74)  (x, y = centre top)"""
    z = 12

    def __init__(self, x, y, w, h, t_in, header, sub, quote_lines, hl_t, rot=0.0, size=74, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.header, self.sub, self.q = x, y, w, h, header, sub, quote_lines
        self.hl_t, self.rot, self.size = hl_t, rot, size
        self.L = x - w / 2 + 100
        self.q0 = y + 300 + 3 * 74 + 40                # the quote's first baseline (after three grey rows)

    def q_y(self, i):
        return self.q0 + i * self.size * 1.32

    def texts_for_check(self, res):
        out = [(self.header, 84, "cond", (self.L + kit.text_width(res, self.header, 84, "cond", 0.06) / 2, self.y + 140)),
               (self.sub, 70, "cond", (self.L + kit.text_width(res, self.sub, 70, "cond", 0.08) / 2, self.y + 230))]
        for i, s_ in enumerate(self.q):
            out.append((s_, self.size * 0.95, "cond", (self.L + kit.text_width(res, s_, self.size, "serif", 0.0) / 2, self.q_y(i))))
        return out

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - 300, self.w + 600, self.h + 600)

    def cues(self):
        return [("marker", self.hl_t, 0.4, {})] if (self.sfx and self.hl_t > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y, self.w, self.h)
        c.drawRect(R.makeOffset(22, 36), paint((0, 0, 0), 0.30 * a, blur=26))
        c.drawRect(R, paint(PAPER, a))
        L, Rr = self.L, R.right() - 100
        draw_text(c, res, self.header, L, self.y + 140, 84, "cond", PAPER_INK, a, 0.06, "left")
        draw_text(c, res, self.sub, L, self.y + 230, 70, "cond", MUTE, a, 0.08, "left")
        c.drawLine(L, self.y + 270, Rr, self.y + 270, paint(PAPER_INK, 0.8 * a, stroke=6))
        gp = paint((206, 206, 200), a, stroke=20)

        def rows(y0, n, seed):
            for k in range(n):
                yy = y0 + k * 74
                wfrac = 1.0 if (k % 4) != 3 else 0.55 + 0.25 * _hash(seed + k)
                c.drawLine(L, yy, L + (Rr - L) * wfrac * (0.94 + 0.06 * _hash(seed * 7 + k)), yy, gp)
        rows(self.y + 330, 3, 3)
        nq = len(self.q)
        for i, s_ in enumerate(self.q):
            yb = self.q_y(i)
            u = ease_out_cubic(ramp(t, self.hl_t + 0.30 * i, 0.4))
            if u > 0:
                wq = kit.text_width(res, s_, self.size, "serif", 0.0)
                hp = paint(TEAL, 0.32 * a); hp.setBlendMode(skia.BlendMode.kMultiply)
                c.drawRect(skia.Rect.MakeLTRB(L - 18, yb - self.size * 0.80, L - 18 + (wq + 36) * u, yb + self.size * 0.22), hp)
            draw_text(c, res, s_, L, yb, self.size, "serif", PAPER_INK, a, 0.0, "left")
        y_after = self.q_y(nq - 1) + 110
        n_after = int(max(0, (R.bottom() - 90 - y_after) // 74)) + 1
        rows(y_after, n_after, 11)
        for (tx, ty, rr) in ((R.left() + 60, self.y - 10, -14), (R.right() - 60, self.y - 10, 12)):
            c.save(); c.translate(tx, ty); c.rotate(rr)
            c.drawRect(skia.Rect.MakeXYWH(-150, -45, 300, 90), paint(TAPE, 0.78 * a))
            c.restore()
        c.restore()


class SaleColumn(Item):
    """(stage 4, 6D) ONE SALE split three ways, a column of slabs in cabinet view (ILLUSTRATIVE, no figures): from the
    bottom, segs=[(mat, label, lit_t)] (here COSTS grey card, MCDONALD'S CUT teal, OWNER'S MARGIN basswood), pale until
    lit; states=[(t, [h per seg])]: the heights glide to each state over 0.7 s; when the column grows a dashed pencil
    line keeps the first state's top. Labels sit right of their slabs, pale until lit.
    SaleColumn(x, base, w, t_in, segs, states, size=92)  (x = the front face's left, base = its bottom)"""
    z = 30

    def __init__(self, x, base, w, t_in, segs, states, size=92, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.base, self.w, self.segs, self.states, self.size = x, base, w, segs, sorted(states, key=lambda q: q[0]), size

    def heights(self, t):
        hs = list(self.states[0][1])
        for k in range(1, len(self.states)):
            tk, h1 = self.states[k]
            u = ease_in_out(ramp(t, tk, 0.7))
            if u <= 0:
                break
            hs = [a_ + (b_ - a_) * u for a_, b_ in zip(hs, h1)]
        return hs

    def label_pos(self, i, hs):
        y0 = self.base - sum(hs[:i])
        return self.x + self.w * (1 + DEPTH[0] * 0.6) + 70, y0 - hs[i] / 2 + self.size * 0.36

    def texts_for_check(self, res):
        hs = self.states[-1][1]
        out = []
        for i, (mat, lab, lt) in enumerate(self.segs):
            x_, y_ = self.label_pos(i, hs)
            out.append((lab, self.size, "cond", (x_ + kit.text_width(res, lab, self.size, "cond", 0.05) / 2, y_)))
        return out

    def bounds(self, res):
        H = max(sum(h) for _, h in self.states)
        return skia.Rect.MakeLTRB(self.x - 200, self.base - H - 400, self.x + self.w + 2200, self.base + 250)

    def cues(self):
        out = [("pop", lt, 0.35, {}) for (_, _, lt) in self.segs if lt > 0.05]
        out += [("slide", tk, 0.35, {}) for (tk, _) in self.states[1:]]
        return out if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        hs = self.heights(t)
        H, H0 = sum(hs), sum(self.states[0][1])
        w = self.w
        dx, dy = DEPTH[0] * w * 0.6, DEPTH[1] * w * 0.6
        c.drawRect(skia.Rect.MakeLTRB(self.x + w * 0.3, self.base - 10, self.x + w + H * 0.25, self.base + 30),
                   paint((0, 0, 0), 0.14 * a, blur=20))
        y = self.base
        for i, (mat, lab, lt) in enumerate(self.segs):
            h = hs[i]
            lit = t >= lt
            m = mat if lit else "dim"
            front, top, side, edge = MATS[m]
            F_ = skia.Rect.MakeLTRB(self.x, y - h, self.x + w, y)
            S_ = skia.Path(); S_.moveTo(self.x + w, y); S_.lineTo(self.x + w + dx, y + dy); S_.lineTo(self.x + w + dx, y - h + dy)
            S_.lineTo(self.x + w, y - h); S_.close()
            c.drawPath(S_, paint(side, a)); c.drawRect(F_, paint(front, a))
            if m == "wood":
                for k in range(3):
                    yy = y - h * (0.25 + 0.25 * k)
                    c.drawLine(self.x + 8, yy, self.x + w - 8, yy + 4 * (_hash(k + i) - 0.5), paint(WOOD_DK, 0.3 * a, stroke=3))
            ep = paint(_shade(side, 0.8), 0.6 * a, stroke=3)
            c.drawRect(F_, ep); c.drawPath(S_, ep)
            c.drawLine(self.x, y - h, self.x + w, y - h, paint(edge, 0.9 * a, stroke=4))
            v = ramp(t, lt, 0.3)
            col = tuple(int(DIMTXT[j] + ((TEAL_DEEP if mat == "teal" else WOOD_INK if mat == "wood" else INK)[j] - DIMTXT[j]) * v)
                        for j in range(3))
            lx, ly = self.label_pos(i, hs)
            c.drawLine(self.x + w + dx + 12, y - h / 2, lx - 22, y - h / 2, paint(GHOST if not lit else MUTE, 0.9 * a, stroke=4))
            draw_text(c, res, lab, lx, ly, self.size, "cond", col, a, 0.05, "left")
            y -= h
        T_ = _slab_path(self.x, y, self.x + w, y, dx, dy)
        front, top, side, edge = MATS[self.segs[-1][0] if t >= self.segs[-1][2] else "dim"]
        c.drawPath(T_, paint(top, a)); c.drawPath(T_, paint(_shade(side, 0.8), 0.6 * a, stroke=3))
        if H > H0 + 4:
            dp = paint(MUTE, a * ramp(t, self.states[1][0], 0.3), stroke=5)
            dp.setPathEffect(skia.DashPathEffect.Make([18.0, 12.0], 0))
            c.drawLine(self.x - 40, self.base - H0, self.x + w + dx + 20, self.base - H0, dp)


class Disc(Item):
    """(stage 4, 6E) A round disc of grey card seen from above (= 100 %), its edge lit by the lamp; a wedge of `frac`
    from 12 o'clock, clockwise, set in white foam at lit_t (it sweeps in over 0.6 s, raised, teal laser cuts along its
    edges); faint pencil spokes every 10 %. Disc(x, y, r, t_in, frac, lit_t, mat='white')"""
    z = 30

    def __init__(self, x, y, r, t_in, frac, lit_t, mat="white", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.frac, self.lit_t, self.mat = x, y, r, frac, lit_t, mat

    def bounds(self, res):
        R = self.r * 1.4 + 200
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def cues(self):
        return [("slide", self.lit_t, 0.4, {})] if (self.sfx and self.lit_t > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + r * 0.07, y + r * 0.10, r, paint((0, 0, 0), 0.26 * a, blur=r * 0.06))
        c.drawCircle(x + r * 0.015, y + r * 0.035, r, paint((120, 122, 126), a))           # the card's cut edge
        c.drawCircle(x, y, r, paint((196, 198, 199), a))
        sp = paint((172, 174, 176), 0.9 * a, stroke=4)
        for k in range(10):
            ang = -math.pi / 2 + 2 * math.pi * k / 10
            c.drawLine(x + math.cos(ang) * r * 0.10, y + math.sin(ang) * r * 0.10, x + math.cos(ang) * r * 0.97,
                       y + math.sin(ang) * r * 0.97, sp)
        c.drawCircle(x, y, r, paint((150, 152, 156), a, stroke=6))
        u = ease_out_cubic(ramp(t, self.lit_t, 0.6))
        if u <= 0:
            return
        sweep = 360.0 * self.frac * u
        lift = r * 0.035 * u
        W_ = skia.Path(); W_.moveTo(x, y); W_.arcTo(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), -90, sweep, False); W_.close()
        c.save(); c.translate(lift * 1.2, lift * 1.6)
        c.drawPath(W_, paint((0, 0, 0), 0.22 * a, blur=r * 0.03))
        c.restore()
        c.save(); c.translate(-lift * 0.4, -lift * 0.6)
        front = MATS[self.mat][0]
        c.drawPath(W_, paint(front, a))
        c.drawPath(W_, paint(TEAL, a, stroke=max(6.0, r * 0.022)))
        c.restore()


class LessonTab(Item):
    """(stage 4, 6E-6F) A small black acrylic plate for one lesson: an engraved numeral and a short title. A pale ghost
    plate from t_in (laid out), the plate set at on_t, its numeral turning teal at lit_t (a soft pop).
    LessonTab(x, y, w, h, t_in, num, title, on_t, lit_t)  (x, y = top-left)"""
    z = 32

    def __init__(self, x, y, w, h, t_in, num, title, on_t, lit_t, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.num, self.title, self.on_t, self.lit_t = x, y, w, h, num, title, on_t, lit_t
        self.nsize, self.tsize = h * 0.78, min(h * 0.50, 110)

    def _tx(self, res):
        return self.x + self.h * 0.30 + kit.text_width(res, self.num, self.nsize, "cond", 0.02) + self.h * 0.28

    def texts_for_check(self, res):
        tx = self._tx(res)
        ts = min(self.tsize, kit.fit(res, self.title, self.x + self.w - self.h * 0.25 - tx, "cond", 0.06))
        return [(self.num, self.nsize, "cond", (self.x + self.h * 0.30 + kit.text_width(res, self.num, self.nsize, "cond", 0.02) / 2,
                                                self.y + self.h / 2 + self.nsize * 0.36)),
                (self.title, ts, "cond", (tx + kit.text_width(res, self.title, ts, "cond", 0.06) / 2, self.y + self.h / 2 + ts * 0.36))]

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 200, self.w + 400, self.h + 400)

    def cues(self):
        return [("pop", self.lit_t, 0.35, {})] if (self.sfx and self.lit_t > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        on = ramp(t, self.on_t, 0.35)
        R = skia.Rect.MakeXYWH(self.x, self.y, self.w, self.h)
        if on < 1:
            gp = paint(GHOST, a * (1 - on), stroke=6); gp.setPathEffect(skia.DashPathEffect.Make([22.0, 14.0], 0))
            c.drawRoundRect(R, 26, 26, gp)
            draw_text(c, res, self.num, self.x + self.h * 0.30, self.y + self.h / 2 + self.nsize * 0.36, self.nsize, "cond",
                      DIMTXT, a * (1 - on), 0.02, "left")
            tx = self._tx(res)
            ts = min(self.tsize, kit.fit(res, self.title, self.x + self.w - self.h * 0.25 - tx, "cond", 0.06))
            draw_text(c, res, self.title, tx, self.y + self.h / 2 + ts * 0.36, ts, "cond", DIMTXT, a * (1 - on), 0.06, "left")
        if on <= 0:
            return
        b = a * on
        c.drawRoundRect(R.makeOffset(16, 24), 26, 26, paint((0, 0, 0), 0.35 * b, blur=16))
        c.drawRoundRect(R, 26, 26, paint(PLATE, b))
        c.drawRoundRect(R.makeInset(16, 16), 16, 16, paint(PLATE_HI, 0.8 * b, stroke=3))
        lit = ramp(t, self.lit_t, 0.3)
        ncol = tuple(int(PLATE_MUTE[j] + (TEAL[j] - PLATE_MUTE[j]) * lit) for j in range(3))
        draw_text(c, res, self.num, self.x + self.h * 0.30, self.y + self.h / 2 + self.nsize * 0.36, self.nsize, "cond", ncol, b,
                  0.02, "left")
        tx = self._tx(res)
        ts = min(self.tsize, kit.fit(res, self.title, self.x + self.w - self.h * 0.25 - tx, "cond", 0.06))
        draw_text(c, res, self.title, tx, self.y + self.h / 2 + ts * 0.36, ts, "cond", PLATE_INK if lit > 0.5 else PLATE_MUTE, b,
                  0.06, "left")
        if lit > 0:
            c.drawCircle(self.x + self.w - self.h * 0.22, self.y + self.h * 0.24, self.h * 0.06, paint(TEAL_HI, b * lit))
            c.drawCircle(self.x + self.w - self.h * 0.22, self.y + self.h * 0.24, self.h * 0.16, paint(TEAL, 0.35 * b * lit, blur=12))


class MonthBars(Item):
    """(stage 4, 6F) An example year (no figures): 12 thin basswood columns of income, one a month, laid out in pencil
    from t_in and set up at rise_t (a sweep left to right). MonthBars(x, base, w, pitch, heights, t_in, rise_t)
    top(i) -> (x of the column's centre, y of its top)"""
    z = 30

    def __init__(self, x, base, w, pitch, heights, t_in, rise_t, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.base, self.w, self.pitch, self.hs, self.rise_t = x, base, w, pitch, list(heights), rise_t

    def top(self, i):
        return self.x + i * self.pitch + self.w / 2, self.base - self.hs[i]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 200, self.base - max(self.hs) - 300, self.x + 12 * self.pitch + 300, self.base + 250)

    def cues(self):
        return [("ticks", self.rise_t, 0.35, {})] if (self.sfx and self.rise_t > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        w = self.w
        dx, dy = DEPTH[0] * w, DEPTH[1] * w
        c.drawLine(self.x - 30, self.base + 4, self.x + 11 * self.pitch + w + 50, self.base + 4, paint(GHOST, a, stroke=5))
        for i, h0 in enumerate(self.hs):
            x0 = self.x + i * self.pitch
            u = ease_out_cubic(ramp(t, self.rise_t + 0.05 * i, 0.4))
            h = h0 * u
            if u < 1:
                gp = paint(GHOST, a, stroke=4); gp.setPathEffect(skia.DashPathEffect.Make([12.0, 9.0], 0))
                c.drawRect(skia.Rect.MakeLTRB(x0, self.base - h0, x0 + w, self.base), gp)
            if h <= 1:
                continue
            F_ = skia.Rect.MakeLTRB(x0, self.base - h, x0 + w, self.base)
            S_ = skia.Path(); S_.moveTo(x0 + w, self.base); S_.lineTo(x0 + w + dx, self.base + dy); S_.lineTo(x0 + w + dx, self.base - h + dy)
            S_.lineTo(x0 + w, self.base - h); S_.close()
            T_ = _slab_path(x0, self.base - h, x0 + w, self.base - h, dx, dy)
            c.drawRect(skia.Rect.MakeLTRB(x0 + w, self.base - 6, x0 + w + h * 0.22, self.base + 12), paint((0, 0, 0), 0.12 * a, blur=8))
            c.drawPath(S_, paint(WOOD_DK, a)); c.drawRect(F_, paint(WOOD, a)); c.drawPath(T_, paint(WOOD_HI, a))
            ep = paint(_shade(WOOD_DK, 0.8), 0.6 * a, stroke=3)
            c.drawRect(F_, ep); c.drawPath(S_, ep); c.drawPath(T_, ep)


class CostSlabs(Item):
    """(stage 4, 6F) Fixed costs as grey-card slabs stacked from a base, each sliding in from the right at its t with its
    label on its face (pale outlines wait from t_in). CostSlabs(x, base, w, t_in, slabs=[(label, h, t)], size=84)"""
    z = 31

    def __init__(self, x, base, w, t_in, slabs, size=84, side=False, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.base, self.w, self.slabs, self.size, self.side = x, base, w, slabs, size, side

    def _lab(self, res, lab, h, y):
        """(label size, centre x, baseline y): on the slab's face, or (side=True) beside the stack, in graphite"""
        if self.side:
            sz = self.size
            return sz, self.x + self.w * (1 + DEPTH[0] * 0.4) + 40 + kit.text_width(res, lab, sz, "cond", 0.06) / 2, y - h / 2 + sz * 0.36
        sz = min(self.size, h * 0.62)
        return sz, self.x + self.w / 2, y - h / 2 + sz * 0.36

    def texts_for_check(self, res):
        out, y = [], self.base
        for (lab, h, tt) in self.slabs:
            sz, cx_, yb = self._lab(res, lab, h, y)
            out.append((lab, sz, "cond", (cx_, yb)))
            y -= h
        return out

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 200, self.base - sum(h for _, h, _ in self.slabs) - 300, self.x + self.w + 700,
                                  self.base + 250)

    def cues(self):
        return [("slide", tt, 0.3, {}) for (_, _, tt) in self.slabs if tt > 0.05] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        y = self.base
        w = self.w
        dx, dy = DEPTH[0] * w * 0.4, DEPTH[1] * w * 0.4
        for (lab, h, tt) in self.slabs:
            gp = paint(GHOST, a, stroke=4); gp.setPathEffect(skia.DashPathEffect.Make([12.0, 9.0], 0))
            c.drawRect(skia.Rect.MakeLTRB(self.x, y - h, self.x + w, y), gp)
            u = ease_out_cubic(ramp(t, tt, 0.45))
            if u > 0:
                off = (1 - u) * 500
                x0 = self.x + off
                F_ = skia.Rect.MakeLTRB(x0, y - h + 3, x0 + w, y)
                T_ = _slab_path(x0, y - h + 3, x0 + w, y - h + 3, dx, dy)
                S_ = skia.Path(); S_.moveTo(x0 + w, y); S_.lineTo(x0 + w + dx, y + dy); S_.lineTo(x0 + w + dx, y - h + 3 + dy)
                S_.lineTo(x0 + w, y - h + 3); S_.close()
                front, top, side, edge = MATS["grey"]
                b = a * min(1.0, u * 2)
                c.drawPath(S_, paint(side, b)); c.drawRect(F_, paint(front, b)); c.drawPath(T_, paint(top, b))
                c.drawRect(F_, paint(_shade(side, 0.8), 0.6 * b, stroke=3))
                sz, cx_, yb = self._lab(res, lab, h, y)
                if self.side:
                    draw_text(c, res, lab, cx_ + off, yb, sz, "cond", INK, b, 0.06, "center")
                else:
                    draw_text(c, res, lab, x0 + w / 2, yb, sz, "cond", (255, 255, 255), b, 0.06, "center")
            y -= h


class RouteRun(Item):
    """(stage 4, the finale) A glow of teal light running the whole route (the road) from arc length s0 to s1 over dur,
    seen from far away: every lot passed once more; behind it the route stays lit brighter (a teal line size * 0.22
    wide). RouteRun(board, s0, s1, t_in, dur, size=900)"""
    z = 97

    def __init__(self, board, s0, s1, t_in, dur, size=900, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.board, self.s0, self.s1, self.dur, self.size = board, s0, s1, dur, size

    def bounds(self, res):
        return None

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, self.dur)
        if u <= 0:
            return
        b = self.board
        head = self.s0 + (self.s1 - self.s0) * ease_in_out(u)
        lp = paint(TEAL_HI, 0.85 * self.fade(t), stroke=self.size * 0.22); lp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(_poly_path(b.path, self.s0, head, b.cum), lp)
        fade = 1.0 - ramp(t, self.t_in + self.dur, 0.8)
        if fade <= 0:
            return
        tail = max(self.s0, head - (self.s1 - self.s0) * 0.12)
        path = _poly_path(b.path, tail, head, b.cum)
        gp = paint(TEAL, 0.45 * fade, stroke=self.size * 0.9, blur=self.size * 0.5); gp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(path, gp)
        hp = paint(TEAL_HI, 0.95 * fade, stroke=self.size * 0.24); hp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(path, hp)
        hx, hy = b.point(head)
        c.drawCircle(hx, hy, self.size * 0.9, paint(TEAL_HI, 0.55 * fade, blur=self.size * 0.45))
        c.drawCircle(hx, hy, self.size * 0.28, paint((255, 255, 255), 0.9 * fade))


class LotGlow(Item):
    """(stage 4, the finale) Teal outlines glowing round some lots, seen from far away (the lots a line is about), with
    an optional pulse at pulse_t. rects=[(x, y, w, h)] (centres). LotGlow(rects, t_in, t_out=None, width=150)"""
    z = 96

    def __init__(self, rects, t_in, t_out=None, width=150, dur=0.5, pulse_t=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.rects, self.wd, self.dur, self.pulse_t = list(rects), width, dur, pulse_t

    def bounds(self, res):
        xs = [r[0] for r in self.rects]; ys = [r[1] for r in self.rects]
        return skia.Rect.MakeLTRB(min(xs) - 4000, min(ys) - 3000, max(xs) + 4000, max(ys) + 3000)

    def draw(self, c, res, t):
        a = self.fade(t) * ease_out_cubic(ramp(t, self.t_in, self.dur))
        if a <= 0:
            return
        p = 0.0
        if self.pulse_t is not None and t >= self.pulse_t:
            v = ramp(t, self.pulse_t, 1.0)
            p = math.sin(math.pi * v) if v < 1 else 0.0
        for (x, y, w, h) in self.rects:
            R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
            c.drawRoundRect(R, 120, 120, paint(TEAL_HI, (0.14 + 0.16 * p) * a))
            c.drawRoundRect(R, 120, 120, paint(TEAL, (0.55 + 0.3 * p) * a, stroke=self.wd * (2.2 + 1.5 * p), blur=self.wd * 1.2))
            c.drawRoundRect(R, 120, 120, paint(TEAL_HI, a, stroke=self.wd))
