"""L041_home_loan: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE STAIRWELL AT NIGHT. A housing society's stairwell seen from STRAIGHT ABOVE at night: six long LANDINGS of dark
charcoal TERRAZZO (white, grey, black and red-oxide marble chips set in cement, polished, with BRASS DIVIDER STRIPS laid in a
grid and a black border band), one landing per chapter (rows go DOWN, one floor per chapter; odd rows run left -> right,
even rows right -> left). Along each landing's top edge the whitewashed wall with the flats' doorways (a black granite
threshold, a coir doormat, a pair of chappals, a rangoli at one door); along its bottom edge a black iron RAILING with a teak
handrail, and below it the dark STAIRWELL (under the burned captions at the station zoom). At each row's end a FLIGHT of
twelve terrazzo treads with brass nosings goes down across the well to the next landing (the turn between chapters walks down
it). Between the stations on the floor: a steel bucket and mug, a terracotta tulsi pot, a folded newspaper, a shoe rack. At each
row's end a black GRANITE FLOOR PLATE with brass letters (J plates: the chapter's numeral, title and sub; the numeral lights
in the accent as its chapter starts) and the society's green NOTICE BOARD (U boards: the payoff chalked as the chapter ends).
A warm bulb over each station throws a pool of light; between the pools the stairwell is dark.
THE UNIT: ONE TREAD = ONE EMI (Rs 43,391 in the example); 12 treads = one flight = one year; 240 treads = 20 flights = the
whole 20-year loan. Each tread's inlay is TWO-TONE and TRUE TO SCALE: red-oxide chips from the left for the interest part of
that EMI, white marble chips for the part that repays the loan; flight by flight the red recedes (EMI 143 is the first where
white wins). Rupee amounts that are compared sit on ONE scale (inlaid bars with brass edges).
Stations are built from PHYSICAL OBJECTS THAT MOVE AND CHANGE (treads laid and filled with chips, flights walked down, columns
that drain or fill, files tied with cotton tape that are untied when their question is answered); cream SLIPS (held by a strip
of tape) carry labels and sources only; type INLAID in the floor carries headings and hero figures; typed RECREATION cards
(Tiro Devanagari serif) quote only real words. ONE accent: SOCIETY GREEN (the pale green of a housing society's oil-painted
dado): the key figure, the mark, the lit numeral. Red-oxide = interest, white = the loan repaid (the two inlay tones, also used
on bars); brass, teak, iron, granite and coir are materials, never meaning.

Fonts (fonts/<role>.ttf, see fonts/LICENSES.txt; all SIL OFL 1.1): fig = Poppins Bold (hero figures; caps 0.705; ₹ ≈ × · – ½,
NO → ⅓), head = Poppins SemiBold (headings, plates, the question), cond / labelm = Sarala Regular, condb / label = Sarala Bold
(labels, notes, slips; caps 0.709; ₹ ≈ × · – → ½), serif / serifb = Tiro Devanagari Hindi Regular (RECREATION cards; caps 0.70;
₹ × · – ½, NO ≈ →).

Written for L041 (stage 1):
    terr_tex / tread_tex / well_tex / granite_tex / board_tex / brush_tex   periodic textures (numpy + an offscreen skia
                  surface, built once a process; tiled with drawImageRect, never a shader)
    StairwellBoard the whole world (landings, brass strip grid, walls with doorways, railings, the well, the flights between
                  rows, props, the J granite plates and U notice boards, station marks, the legend); far away one cached image;
                  base(c, res, rect, t) redraws the plain board inside rect
    NightLight    a warm bulb's pool of light over each station, darker between
    draw_tread    one terrazzo tread with a brass nosing (share= paints the two-tone inlay: red-oxide interest from the left)
    Tread         ONE big tread (the unit): blank grey until fill_t, then the interest part fills from the left (true share)
                  and the rest turns white; lit_t edges it in the accent
    Flight        a flight of treads seen from above (top to bottom), laid tread by tread from t_in (wave), two-tone
    Stair         THE WHOLE LOAN: 20 flights x 12 treads side by side, laid flight by flight (lay[k] = time of flight k),
                  floor plates Y1..Y20; tread_rect(m) for marks (m = 1..240); walk_t lights the walked treads
    InlayBar      a bar inlaid in the floor on ONE rupee scale: stacked segments (kind 'prin' white / 'int' red-oxide / 'paid'
                  brass-ribbed / 'neutral' grey) whose heights follow keys and whose kind can change at a time; brass edges;
                  ribs= draws tread nosings across it (one per EMI, every 12th stronger)
    TiedFile      a buff file tied with cotton tape (an OPEN QUESTION): its letter stencilled, its question on a slip that
                  appears / lights on its word; open_t unties the tape and lifts the cover (a green tick inside)
    MonthRing     a ring of 12 month segments; lit_t lights one (8.5% a year -> one-twelfth a month)
    Slip          a cream slip held down by a strip of tape: title pale from arrival, subs lit on their word ((x, y) = LEFT-CENTRE)
    Inlay         type inlaid in the floor (kit.Txt with a thin groove shadow); ghost until lit_t (ghost=True) or hidden
    LitTxt        kit Txt drawn dim until lit_t
    RecCard       a typed RECREATION card (Tiro Devanagari) quoting only real words; hi = [(line, t)] marker bands
    Disclaimer    the honesty line fixed in the FRAME (top right): F.EDUCATION from L(3) to the finale's start
Written for L041 stage 2 (chapters II-III), at the END of this file:
    KeyTread      a tread whose WIDTH is an EMI to scale and follows keys (narrows / widens on its word); ref= shows the
                  reference width dashed (a narrower tread leaves a dashed sliver; a wider one shows its added part in green)
    TreadPiece    a sliver of tread that lifts out and slides along keys (2B: the ₹4,945 a month)
    FlightRow     a stair laid as a ROW of flights (12 treads each, two-tone), with empty slots from arrival, treads that
                  narrow (fw keys), treads added at the end (add=, a partial last one) or lifted out (cut=)
    TileGrid      a home's value as terrazzo floor tiles: grey until named, the loan's tiles turn white, own money edged green,
                  dashed extra tiles beside the frame (stamp duty and registration: outside the home's cost)
    StepLine      a rate as STEPS (levels appear at their times; the jump is a vertical drawn at once; never a slope)
    MonthRingN    MonthRing with n segments lit one after another ("at least once in three months": 3 of 12)
    WobbleTread   the unit tread rocking on its pivot (a floating rate)
    SlipPale      a Slip whose subs are laid out pale from arrival and light on the word (subs without spoken figures)
Written for L041 stage 3 (chapters IV-V), at the END of this file:
    StairRow      FlightRow + dim (deeper down the well), ghost_t (pale dashed: arithmetic only), walk, retint (new interest
                  shares after a prepayment), lift (the last n treads rise out and fade), narrow (treads after m0 narrow)
    OverTread     a tread that is ALL interest; its interest overflows past the end (the balance grows: never ends); stop_t
                  drops a green stop bar (no negative amortisation)
    BalanceChart  balance curves drawn on left to right (a prepayment's drop is a vertical drawn at once)
    Doorway       a flat's doorway from above (granite threshold, coir mat, a nameplate lit on its word)
    FormCard      a generic drawn statement: real labels, grey bars where values go, one row marked
    Dabba         a round steel tin from above (emergency money)
    ChipBlock     a block of white (or red-oxide) chips that slides in along keys, a label in ink (₹5 lakh paid in)
Written for L041 stage 4 (chapter VI and the finale), at the END of this file:
    GrowStair     StairRow + add (more treads after the last, two-tone from more_shares, edged green: the keep-the-EMI stair)
                  and widen (treads after m0 widen to fw2, the added part green: a raised EMI, to scale)
    CellSquare    a square of 100 terrazzo cells (a whole); n cells wash green on their word; ring_t frames them (6D)
    KfsForm       a generic drawn Key Facts Statement: grey rows, the RBI template's own words in Tiro, a value box whose
                  figure lands on its word, a marker band (RECREATION)
    CapNiche      a limit as a recessed brass-framed niche (what fits is allowed); dashed = does not apply; strike_t (6C)
    HInlayBar     a horizontal inlaid bar on one rupee scale (white / red-oxide segments) that grows from its left end
    GranitePlate  a small black granite plate in a brass frame (dated labels sit on it)
    AnswerFile    a TiedFile whose answer is written on its inner page (the cover lifts away and fades out): answer C
    LeverIcon     (the finale) a lever as a small object lit on its word: a rate step, a flight with one more tread, treads
                  lifted out
Copied from L040 / L039 / L038 (recoloured): Rule, Arrow, Bracket, Ring, Ping, wrap_words, BoardBand, Veil, Flash,
    PayoffBoard (the U board's chalked payoff; was PayoffSlate), NumeralLit (the J numeral lit in the accent), type_fade.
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


# ====================================================================== palette (a housing-society stairwell at night)
BG = (12, 11, 11)                 # beyond the building
TERR = (66, 64, 61)               # the landings: charcoal terrazzo (cement + chips), polished
TERR_DK = (44, 43, 41)
TERR_LT = (98, 95, 90)
BORDER = (30, 30, 31)             # the black terrazzo border band
WELL = (15, 14, 15)               # the stairwell (dark void)
WALL = (206, 200, 188)            # whitewash (the wall's top seen from above)
WALL_DK = (150, 144, 132)
GRANITE = (26, 26, 28)            # thresholds and the J plates
BRASS = (196, 156, 82)
BRASS_LT = (244, 212, 140)
BRASS_DK = (118, 86, 40)
TEAK = (118, 72, 38)
TEAK_LT = (156, 102, 58)
IRON = (22, 22, 24)
COIR = (150, 110, 62)
TREAD = (186, 182, 174)           # a tread's terrazzo (light grey, before its inlay is known)
TREAD_DK = (150, 146, 140)
INT = (206, 96, 62)               # red-oxide chips: INTEREST
INT_DK = (150, 62, 40)
INT_LT = (232, 140, 104)
PRIN = (238, 234, 224)            # white marble chips: THE LOAN REPAID (principal)
PRIN_DK = (196, 190, 178)
NEUTRAL = (128, 124, 118)         # an inlay not yet named (grey chips)
BOARDG = (34, 62, 50)             # the society notice board (green baize-paint)
CHALK = (236, 236, 228)
STEEL = (176, 180, 184)
CLAYPOT = (168, 84, 52)
CARD = (242, 234, 214)            # cream slips
CARD_SH = (206, 194, 164)
PAPER = (248, 245, 236)           # typed cards
INK = (34, 30, 28)                # type on slips / paper
MUTE = (104, 96, 88)              # notes on slips
FINK = (242, 238, 228)            # cream type inlaid in the floor
FMUTE = (200, 194, 182)           # small notes on the floor
GHOST = (118, 114, 108)           # an unlit inlaid label (laid out, not readable)
ACC = (122, 228, 180)             # THE accent: SOCIETY GREEN (type and marks on the floor)
ACC_LT = (82, 196, 146)           # the accent as a fill
ACC_DK = (22, 112, 76)            # the accent as type on cream slips / paper
HILITE = (198, 240, 216)          # a pale green marker band on paper (dark type on top)
SH = (4, 4, 4)                    # shadow colour
SH_DX, SH_DY = 0.30, 0.62         # an overhead bulb a little to the upper left: short shadows down and right

# ====================================================================== geometry (world px; a 16:9 frame at zoom z = 3840/z x 2160/z)
NROW, NCOL = 6, 6                  # six landings (chapters), six stations per landing
RY = 3000.0                        # row pitch (rows go DOWN: one floor per chapter)
CX = 5400.0                        # station pitch along a row
SW_W, SW_H = 3660.0, 1580.0        # a station's content box: x +- 1830, y - 800 .. y + 780
RUN_Y0, RUN_Y1 = -1150.0, 960.0    # a landing's floor, relative to its row's y (the wall top above, the railing below)
WALL_W = 120.0                     # the whitewashed wall's top along the landing's top edge
RAIL_Y = 918.0                     # the teak handrail, relative to the row
WELL_Y = 1405.0                    # the middle of the stairwell under row ch (the turn crosses it)
PLATE_W, PLATE_H = 3600.0, 1500.0  # the J granite plates / U notice boards
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the end bays: -5400 and 32,400
RUN_X0, RUN_X1 = X_LEFT - 2700.0, X_RIGHT + 2700.0     # where each landing starts and ends
FLIGHT_W = 1500.0                  # the flight down to the next landing (at the row's end bay)
EXTENT = (RUN_X0 - 1500.0, RUN_Y0 - 1300.0, RUN_X1 + 1500.0, (NROW - 1) * RY + WELL_Y + 1400.0)
_TEX = {}


def row_y(ch):
    return (ch - 1) * RY


def wood_y(ch):
    """the middle of the stairwell under row ch (the turn crosses it; named as in L040's scaffold)"""
    return row_y(ch) + WELL_Y


# ====================================================================== helpers (from L040)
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
    """a soft shadow of a rect (or round rect radius rr) thrown to the right (low sun from the upper left)"""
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



# ====================================================================== textures

def _chips(cc, n, rng, cols, rmin, rmax, size):
    """scatter n angular marble chips (polygons) over a size x size canvas, wrapping at the edges (periodic)"""
    for _ in range(n):
        x, y = rng.uniform(0, size), rng.uniform(0, size)
        r = rng.uniform(rmin, rmax) * (1.0 if rng.uniform() > 0.1 else 1.8)
        col = cols[rng.integers(len(cols))]
        k = rng.integers(4, 7)
        ang = rng.uniform(0, 2 * math.pi)
        pts = [(math.cos(ang + 2 * math.pi * j / k) * r * rng.uniform(0.55, 1.0),
                math.sin(ang + 2 * math.pi * j / k) * r * rng.uniform(0.55, 1.0)) for j in range(k)]
        for ox in (-size, 0, size):
            for oy in (-size, 0, size):
                if -2 * r < x + ox < size + 2 * r and -2 * r < y + oy < size + 2 * r:
                    p = skia.Path(); p.moveTo(x + ox + pts[0][0], y + oy + pts[0][1])
                    for (px, py) in pts[1:]:
                        p.lineTo(x + ox + px, y + oy + py)
                    p.close()
                    cc.drawPath(p, paint(col[:3], col[3] if len(col) > 3 else 1.0))


def _terrazzo(key, base, cols, n, rmin, rmax, seed, size=768, mottle=0.06):
    if key in _TEX:
        return _TEX[key]
    rng = np.random.default_rng(seed)
    lo = _periodic_noise(size, 60, seed + 1)
    hi = _periodic_noise(size, 1.0, seed + 2)
    arr = np.zeros((size, size, 4), np.uint8)
    for i in range(3):
        arr[..., i] = np.clip(base[i] * (1 + mottle * lo + 0.035 * hi), 0, 255).astype(np.uint8)
    arr[..., 3] = 255
    chips = _surface_img(size, lambda cc: _chips(cc, n, rng, cols, rmin, rmax, size))
    a = chips[..., 3:4].astype(np.float32) / 255.0
    arr[..., :3] = (arr[..., :3] * (1 - a) + chips[..., :3] * a).astype(np.uint8)
    _TEX[key] = _rgba_img(arr)
    return _TEX[key]


def terr_tex():
    """the landings: charcoal terrazzo with white, grey, black and a few red-oxide chips (periodic, 768 px)"""
    return _terrazzo("terr", TERR, [(160, 156, 148, 0.55), (196, 192, 182, 0.45), (112, 108, 102, 0.7), (92, 90, 86, 0.8),
                                     (34, 34, 34, 0.8), (44, 42, 42, 0.8), (150, 84, 62, 0.55)], 1500, 2.5, 9.0, 31)


def tread_tex():
    """a tread / a light panel: pale grey terrazzo with fine chips (periodic, 512 px)"""
    return _terrazzo("tread", TREAD, [(236, 232, 224), (120, 116, 110), (70, 68, 66), (210, 206, 198)], 1500, 1.5, 5.0, 37, 512, 0.04)


def int_tex():
    """red-oxide inlay: red-oxide cement with red and dark chips (periodic, 512 px)"""
    return _terrazzo("int", INT, [(232, 138, 100), (150, 60, 38), (120, 48, 30), (236, 200, 180)], 1500, 1.5, 5.0, 41, 512, 0.05)


def prin_tex():
    """white inlay: white cement with white marble and a few grey chips (periodic, 512 px)"""
    return _terrazzo("prin", PRIN, [(255, 255, 252), (210, 206, 198), (180, 176, 168), (246, 244, 238)], 1400, 1.5, 5.0, 43, 512, 0.03)


def granite_tex():
    """black granite (thresholds, the J plates): speckled (periodic, 512 px)"""
    return _terrazzo("granite", GRANITE, [(70, 70, 74), (110, 108, 112), (10, 10, 12), (150, 150, 156, 0.6)], 5000, 0.8, 2.4, 47, 512, 0.08)


def board_tex():
    """the society notice board: green paint over board, brush streaks and old chalk ghosts (periodic, 512 px)"""
    if "board" in _TEX:
        return _TEX["board"]
    n = 512
    st = _periodic_noise(n, 0.8, 61)
    st = np.repeat(st[:1, :], n, axis=0) * 0.5 + _periodic_noise(n, 30, 62) * 0.8 + _periodic_noise(n, 2, 63) * 0.3
    arr = np.zeros((n, n, 4), np.uint8)
    for i in range(3):
        arr[..., i] = np.clip(BOARDG[i] * (1 + 0.07 * st), 0, 255).astype(np.uint8)
    arr[..., 3] = 255
    _TEX["board"] = _rgba_img(arr)
    return _TEX["board"]


def well_tex():
    """the stairwell: a dark void with the faint grain of the floors far below (periodic, 512 px)"""
    if "well" in _TEX:
        return _TEX["well"]
    n = 512
    lo = _periodic_noise(n, 40, 71)
    hi = _periodic_noise(n, 1.5, 72)
    arr = np.zeros((n, n, 4), np.uint8)
    for i in range(3):
        arr[..., i] = np.clip(WELL[i] * (1 + 0.25 * lo + 0.08 * hi), 0, 255).astype(np.uint8)
    arr[..., 3] = 255
    _TEX["well"] = _rgba_img(arr)
    return _TEX["well"]


def _fill_tex(c, R, img, tile, a=1.0, off=None):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(clamp(a))
    _tile(c, img, R, tile, p, off=off or (R.left(), R.top()))


# ====================================================================== the tread (the unit)

def draw_tread(c, R, a=1.0, share=None, fill=1.0, white=1.0, lit=0.0, detail=True, nosing=True, base=None):
    """One terrazzo tread seen from above, rect R; the brass nosing runs along its FRONT (bottom) edge and throws a
    short shadow onto the tread below. share (0..1) = the interest part of this EMI: red-oxide chips from the left, filled
    to fill (0..1) of that share; the rest is white marble (white = 0..1 how far it has turned white). lit edges it in
    the accent. detail=False draws flat colours (small treads far away)."""
    if a <= 0:
        return
    w, h = R.width(), R.height()
    if detail:
        _fill_tex(c, R, tread_tex(), 520.0, a)
    else:
        c.drawRect(R, paint(base or TREAD, a))
    if share is not None:
        xi = R.left() + w * share * clamp(fill)
        if xi > R.left() + 0.5:
            Ri = skia.Rect.MakeLTRB(R.left(), R.top(), xi, R.bottom())
            if detail:
                _fill_tex(c, Ri, int_tex(), 520.0, a, off=(R.left(), R.top()))
            else:
                c.drawRect(Ri, paint(INT, a))
        if white > 0:
            x0 = R.left() + w * share
            Rp = skia.Rect.MakeLTRB(x0 + (R.right() - x0) * (1 - clamp(white)), R.top(), R.right(), R.bottom())
            if Rp.width() > 0.5:
                if detail:
                    _fill_tex(c, Rp, prin_tex(), 520.0, a, off=(R.left(), R.top()))
                else:
                    c.drawRect(Rp, paint(PRIN, a))
            if detail and white >= 1 and share > 0:
                c.drawLine(x0, R.top() + h * 0.06, x0, R.bottom() - h * 0.06, paint(BRASS_DK, 0.55 * a, stroke=max(1.5, w * 0.004)))
    if nosing:
        nh = max(1.5, min(h * 0.12, 26.0))
        N = skia.Rect.MakeLTRB(R.left(), R.bottom() - nh, R.right(), R.bottom())
        c.drawRect(N, paint(BRASS, a))
        if detail:
            c.drawRect(skia.Rect.MakeLTRB(R.left(), N.top(), R.right(), N.top() + nh * 0.35), paint(BRASS_LT, 0.7 * a))
        c.drawRect(skia.Rect.MakeLTRB(R.left(), R.bottom(), R.right(), R.bottom() + nh * 1.2), paint(SH, 0.35 * a, blur=nh * 0.6))
    if lit > 0:
        c.drawRect(R.makeOutset(6, 6), paint(ACC, a * lit, stroke=max(4.0, h * 0.06)))


# ====================================================================== the world

class StairwellBoard(Item):
    """THE STAIRWELL AT NIGHT, the whole world (see the module docstring).
    StairwellBoard(stations=[(x, y, code)], ulabels=[(x, y, code)], jlabels=[(x, y, numeral, title, sub, code)],
                   extent=EXTENT, legend=(...)). base(c, res, rect, t) draws the plain board inside rect."""
    z = -90

    def __init__(self, stations, ulabels, jlabels, extent=EXTENT, legend=()):
        super().__init__(-1.0, None, None, False)
        self.stations, self.ulabels, self.jlabels, self.legend = stations, ulabels, jlabels, legend
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.legend_rect = skia.Rect.MakeXYWH(RUN_X0 + 300, row_y(NROW) - 380, 7000, 760)
        self.props, self.doors = [], []
        for ch in range(1, NROW + 1):
            y = row_y(ch)
            for p in range(-1, NCOL):
                self.props.append(((p + 0.5) * CX, y - 380, _hash(ch * 13.1 + p * 3.7), _hash(p * 9.3 + ch * 1.7), ch, p))
            for p in range(-1, NCOL + 1):                 # doorways in the wall, between the stations
                self.doors.append(((p + 0.5) * CX + 900 * (_hash(ch * 7.7 + p) - 0.5), y + RUN_Y0, _hash(ch * 3.1 + p * 5.3)))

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
            key = ("stairboard", id(self), cs)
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
    def _static(self, c, res, rect, k):
        c.drawRect(rect, paint(BG, 1.0))
        for ch in range(1, NROW + 1):
            y = row_y(ch)
            # the stairwell below this landing (and above the first)
            for (wy0, wy1) in ((y + RUN_Y1, y + RY + RUN_Y0),) + (((self.rect.top(), y + RUN_Y0),) if ch == 1 else ()):
                W_ = skia.Rect.MakeLTRB(RUN_X0, wy0, RUN_X1, min(wy1, self.rect.bottom()))
                Wi = W_.makeOffset(0, 0)
                if Wi.intersect(rect):
                    _tile(c, well_tex(), Wi, 1400.0, skia.Paint(), off=(0.0, W_.top()))
                    c.drawRect(skia.Rect.MakeLTRB(Wi.left(), W_.top(), Wi.right(), W_.top() + 220),
                               _vgrad(0, W_.top(), 0, W_.top() + 220, [(0, 0, 0, 0.55), (0, 0, 0, 0.0)]))
            Rn = skia.Rect.MakeLTRB(RUN_X0, y + RUN_Y0, RUN_X1, y + RUN_Y1)
            if not _rect_hit(rect, Rn.makeOutset(300, 300)):
                continue
            Ri = skia.Rect.MakeLTRB(max(rect.left(), Rn.left()), max(rect.top(), Rn.top()),
                                    min(rect.right(), Rn.right()), min(rect.bottom(), Rn.bottom()))
            if Ri.width() > 0 and Ri.height() > 0:
                _tile(c, terr_tex(), Ri, 760.0, skia.Paint())
                # brass divider strips: a grid of 1,200 px squares inside a black border band
                if k > 0.05:
                    bp = paint(BRASS, 0.85, stroke=max(4.0, 1.6 / k))
                    x = math.floor(Ri.left() / 1200.0) * 1200.0
                    while x <= Ri.right():
                        c.drawLine(x, max(Ri.top(), Rn.top() + WALL_W + 160), x, min(Ri.bottom(), Rn.bottom() - 170), bp)
                        x += 1200.0
                    yy = Rn.top() + WALL_W + 160 + 1200 * 0.5
                    for gy in (Rn.top() + WALL_W + 160, Rn.top() + WALL_W + 160 + 600, Rn.top() + WALL_W + 160 + 1200,
                               Rn.bottom() - 170):
                        if Ri.top() - 10 < gy < Ri.bottom() + 10:
                            c.drawLine(Ri.left(), gy, Ri.right(), gy, bp)
                # the border bands (black terrazzo between brass strips) along both long edges
                for (b0, b1) in ((Rn.top() + WALL_W + 40, Rn.top() + WALL_W + 140), (Rn.bottom() - 150, Rn.bottom() - 60)):
                    B = skia.Rect.MakeLTRB(Ri.left(), b0, Ri.right(), b1)
                    if _rect_hit(B, rect):
                        c.drawRect(B, paint(BORDER, 0.92))
                        if k > 0.05:
                            c.drawLine(B.left(), B.top(), B.right(), B.top(), paint(BRASS, 0.9, stroke=6))
                            c.drawLine(B.left(), B.bottom(), B.right(), B.bottom(), paint(BRASS, 0.9, stroke=6))
            # the wall along the top edge: whitewash top, its inner face's shadow on the floor; doorways
            Wl = skia.Rect.MakeLTRB(RUN_X0, Rn.top(), RUN_X1, Rn.top() + WALL_W)
            if _rect_hit(Wl, rect):
                c.drawRect(skia.Rect.MakeLTRB(Wl.left(), Wl.bottom(), Wl.right(), Wl.bottom() + 60), paint(SH, 0.45, blur=24))
                c.drawRect(Wl, paint(WALL, 1.0))
                c.drawRect(skia.Rect.MakeLTRB(Wl.left(), Wl.bottom() - 18, Wl.right(), Wl.bottom()), paint(WALL_DK, 0.9))
            for (dx, dy, h) in self.doors:
                if abs(dy - Rn.top()) < 1 and _rect_hit(rect, skia.Rect.MakeXYWH(dx - 700, dy - 100, 1400, 900)):
                    self._door(c, dx, dy, h, k)
            # the railing along the bottom edge (an opening where the flight goes down)
            gap = self._flight_x(ch)
            self._railing(c, rect, Rn.bottom() - 42, gap, k)
            if ch > 1:
                pass
            if ch < NROW and gap is not None:
                self._flight(c, res, rect, gap, y + RUN_Y1 - 30, y + RY + RUN_Y0 + 30, k)
        # stations: a lighter inlaid panel (brass frame) under each, its code inlaid small at the bottom left
        for (x, y, code) in self.stations:
            B = skia.Rect.MakeLTRB(x - 1900, y - 860, x + 1900, y + 840)
            if not _rect_hit(rect, B.makeOutset(100, 100)):
                continue
            c.drawRect(B, paint(TERR_LT, 0.10))
            c.drawRect(B, paint(BRASS, 0.55, stroke=8))
            c.drawRect(B.makeInset(26, 26), paint(BRASS_DK, 0.30, stroke=4))
            if res is not None and k > 0.05:
                draw_text(c, res, code, B.left() + 60, B.bottom() - 46, 80, "head", BRASS, 0.55, 0.06, "left")
        for (x, y, h1, h2, ch, p) in self.props:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - 900, y - 900, 1800, 1800)):
                self._prop(c, x, y, h1, h2, k)
        if res is not None:
            for (x, y, code) in self.ulabels:
                if _rect_hit(rect, skia.Rect.MakeXYWH(x - PLATE_W, y - PLATE_H, 2 * PLATE_W, 2 * PLATE_H)):
                    self._noticeboard(c, x, y)
            for (x, y, num, title, sub, code) in self.jlabels:
                if _rect_hit(rect, skia.Rect.MakeXYWH(x - PLATE_W, y - PLATE_H, 2 * PLATE_W, 2 * PLATE_H)):
                    self._granite(c, skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H))
                    self._jplate(c, res, x, y, num, title, sub)
            L_ = self.legend_rect
            if self.legend and _rect_hit(rect, L_.makeOutset(200, 200)):
                self._granite(c, L_, rr=10)
                for i, s in enumerate(self.legend):
                    sz = (120, 96, 84)[min(i, 2)]
                    draw_text(c, res, s, L_.left() + 110, L_.top() + 200 + i * 215,
                              min(sz, kit.fit(res, s, L_.width() - 220, "head" if i == 0 else "condb", 0.04)),
                              "head" if i == 0 else "condb", BRASS_LT if i == 0 else FINK, 0.95, 0.04, "left")

    @staticmethod
    def _flight_x(ch):
        """x of the flight that goes DOWN from landing ch (at its row's end bay), None for the last landing"""
        if ch >= NROW:
            return None
        return X_RIGHT if ch % 2 == 1 else X_LEFT

    def _railing(self, c, rect, yr, gap, k):
        x0, x1 = max(rect.left(), RUN_X0), min(rect.right(), RUN_X1)
        if x1 <= x0 or not (rect.top() - 200 < yr < rect.bottom() + 200):
            return
        segs = [(x0, x1)]
        if gap is not None:
            g0, g1 = gap - FLIGHT_W / 2 - 40, gap + FLIGHT_W / 2 + 40
            segs = [(a, b) for (a, b) in ((x0, min(x1, g0)), (max(x0, g1), x1)) if b > a]
        for (a, b) in segs:
            c.drawRect(skia.Rect.MakeLTRB(a, yr + 26, b, yr + 52), paint(SH, 0.5, blur=14))
            if k > 0.05:                                          # iron balusters (seen from above: dots), every 120 px
                xs = math.floor(a / 120.0) * 120.0
                while xs < b:
                    c.drawCircle(xs, yr + 8, 11, paint(IRON, 1.0))
                    xs += 120.0
            c.drawRect(skia.Rect.MakeLTRB(a, yr - 13, b, yr + 13), paint(TEAK, 1.0))
            c.drawRect(skia.Rect.MakeLTRB(a, yr - 13, b, yr - 5), paint(TEAK_LT, 0.8))

    def _flight(self, c, res, rect, x, y0, y1, k):
        """a flight of 12 treads going down from one landing to the next, handrails on both sides"""
        R = skia.Rect.MakeLTRB(x - FLIGHT_W / 2, y0, x + FLIGHT_W / 2, y1)
        if not _rect_hit(R.makeOutset(200, 200), rect):
            return
        c.drawRect(R.makeOutset(30, 0), paint(SH, 0.6, blur=30))
        n = 12
        th = (y1 - y0) / n
        for i in range(n):
            T = skia.Rect.MakeLTRB(R.left(), y0 + i * th, R.right(), y0 + (i + 1) * th)
            draw_tread(c, T, 1.0, detail=k > 0.2)
            c.drawRect(T, paint((0, 0, 0), 0.04 * i))              # each tread a little lower, a little darker
        for sx in (R.left() - 26, R.right() + 26):
            c.drawRect(skia.Rect.MakeLTRB(sx - 14, y0 - 40, sx + 14, y1 + 40), paint(TEAK, 1.0))
            if k > 0.05:
                for j in range(n):
                    c.drawCircle(sx, y0 + (j + 0.5) * th, 10, paint(IRON, 1.0))

    def _door(self, c, x, y, h, k):
        """a flat's doorway in the wall: a black granite threshold, a coir doormat, chappals; sometimes a rangoli"""
        T = skia.Rect.MakeLTRB(x - 520, y - 10, x + 520, y + WALL_W + 10)
        _fill_tex(c, T, granite_tex(), 520.0)
        c.drawRect(T, paint(BRASS_DK, 0.6, stroke=6))
        M = skia.Rect.MakeLTRB(x - 420, y + WALL_W + 60, x + 420, y + WALL_W + 520)
        drop(c, M, 0.35, 20, 12)
        c.drawRect(M, paint(COIR, 1.0))
        if k > 0.05:
            for yy in np.arange(M.top() + 20, M.bottom(), 26):
                c.drawLine(M.left() + 10, yy, M.right() - 10, yy, paint((118, 84, 44), 0.55, stroke=6))
            c.drawRect(M.makeInset(18, 18), paint((96, 66, 34), 0.8, stroke=14))
        if h < 0.55:                                          # a pair of chappals on the mat
            for (sx, rot) in ((-110, -8), (70, 10)):
                c.save(); c.translate(x + sx, y + WALL_W + 300); c.rotate(rot)
                for dy in (0,):
                    S = skia.Rect.MakeXYWH(-55, -150, 110, 300)
                    c.drawRRect(skia.RRect.MakeRectXY(S.makeOffset(8, 10), 55, 55), paint(SH, 0.4, blur=8))
                    c.drawRRect(skia.RRect.MakeRectXY(S, 55, 55), paint((52, 74, 120), 1.0))
                    c.drawRRect(skia.RRect.MakeRectXY(S.makeInset(14, 14), 42, 42), paint((236, 232, 222), 1.0))
                    c.drawLine(-40, -40, 0, -100, paint((52, 74, 120), 1.0, stroke=16))
                    c.drawLine(40, -40, 0, -100, paint((52, 74, 120), 1.0, stroke=16))
                c.restore()
        if 0.55 <= h < 0.80 and k > 0.05:                     # a white rangoli by the door: dots and loops
            cx, cy = x + 760, y + WALL_W + 330
            for i in range(-2, 3):
                for j in range(-2, 3):
                    if abs(i) + abs(j) <= 2:
                        c.drawCircle(cx + i * 70, cy + j * 70, 9, paint(PRIN, 0.9))
            p = paint(PRIN, 0.85, stroke=8)
            for r in (110, 170):
                c.drawOval(skia.Rect.MakeXYWH(cx - r, cy - r * 0.92, 2 * r, 1.84 * r), p)
            for a_ in range(8):
                ang = a_ * math.pi / 4
                c.drawCircle(cx + math.cos(ang) * 210, cy + math.sin(ang) * 210, 16, paint(INT_LT, 0.85))

    def _frame(self, c, R, rr=12, rgb=None):
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOffset(50 * SH_DX, 50 * SH_DY), rr, rr), paint(SH, 0.5, blur=26))
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(46, 46), rr + 16, rr + 16), paint(rgb or BRASS_DK, 1.0))
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(46, 46), rr + 16, rr + 16),
                    _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 230, 170, 0.22), (0, 0, 0, 0.0), (0, 0, 0, 0.25)]))

    def _granite(self, c, R, rr=12):
        """a black granite floor plate in a brass frame"""
        self._frame(c, R, rr, BRASS)
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, rr, rr), True)
        _tile(c, granite_tex(), R, 900.0, skia.Paint(), off=(R.left(), R.top()))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.08), (0, 0, 0, 0.0), (0, 0, 0, 0.2)]))
        c.restore()
        c.drawRect(R.makeInset(40, 40), paint(BRASS, 0.55, stroke=5))

    def _noticeboard(self, c, x, y):
        R = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
        self._frame(c, R, 10, TEAK)
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, 10, 10), True)
        _tile(c, board_tex(), R, 1200.0, skia.Paint(), off=(R.left(), R.top()))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.06), (0, 0, 0, 0.0), (0, 0, 0, 0.18)]))
        c.restore()
        # a chalk tray along the bottom with a stub of chalk
        Tr = skia.Rect.MakeLTRB(R.left() + 200, R.bottom() + 46, R.right() - 200, R.bottom() + 100)
        c.drawRect(Tr, paint(TEAK_LT, 1.0))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(R.left() + 600, R.bottom() + 54, 160, 36), 14, 14), paint(CHALK, 1.0))

    def _jplate(self, c, res, x, y, num, title, sub):
        R = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
        draw_text(c, res, num, R.left() + 230, y + 300, 640, "fig", BRASS_DK, 0.95, 0.0, "left")   # dull brass, before it is lit
        tx = R.left() + 230 + kit.text_width(res, num, 640, "fig", 0.0) + 170
        wmax = R.right() - 180 - tx
        s1 = min(230, kit.fit(res, title, wmax, "head", 0.02))
        draw_text(c, res, title, tx, y + 10, s1, "head", BRASS_LT, 0.97, 0.02, "left")
        s2 = min(100, kit.fit(res, sub, wmax, "condb", 0.05))
        draw_text(c, res, sub, tx, y + 230, s2, "condb", FINK, 0.9, 0.05, "left")

    def _prop(self, c, x, y, h1, h2, k):
        """things on the landing between the stations: a steel bucket and mug, a terracotta tulsi pot, a folded
        newspaper, a shoe rack"""
        if h1 < 0.28:                                         # a steel bucket with a mug beside it
            c.drawCircle(x + 50, y + 60, 300, paint(SH, 0.45, blur=26))
            c.drawCircle(x, y, 300, _rgrad(x - 90, y - 110, 420, [(236, 238, 240), STEEL, (96, 100, 104)], [0.0, 0.5, 1.0]))
            c.drawCircle(x, y, 250, paint((70, 84, 96), 1.0))
            c.drawCircle(x, y, 250, paint((220, 224, 228), 0.8, stroke=10))
            c.drawCircle(x - 40, y - 50, 120, paint((140, 170, 190), 0.25))          # water
            c.drawCircle(x + 420, y + 120, 120, _rgrad(x + 380, y + 80, 160, [(236, 238, 240), STEEL, (96, 100, 104)], [0.0, 0.5, 1.0]))
            c.drawCircle(x + 420, y + 120, 92, paint((70, 76, 82), 1.0))
            c.drawLine(x + 530, y + 120, x + 600, y + 120, paint(STEEL, 1.0, stroke=28))
        elif h1 < 0.52:                                       # a terracotta tulsi pot
            c.drawCircle(x + 60, y + 70, 380, paint(SH, 0.45, blur=30))
            c.drawCircle(x, y, 360, _rgrad(x - 100, y - 100, 480, [(206, 118, 78), CLAYPOT, (110, 52, 30)], [0.0, 0.55, 1.0]))
            c.drawCircle(x, y, 290, paint((70, 46, 30), 1.0))                         # soil
            for j in range(26):                                                       # tulsi leaves
                ang = j * 2.4 + h2 * 3
                rr = 60 + 200 * _hash(j * 1.3 + h2)
                lx, ly = x + math.cos(ang) * rr, y + math.sin(ang) * rr
                c.save(); c.translate(lx, ly); c.rotate(math.degrees(ang) + 90)
                c.drawOval(skia.Rect.MakeXYWH(-34, -70, 68, 140), paint(_mix((58, 110, 52), (100, 150, 70), _hash(j)), 1.0))
                c.restore()
        elif h1 < 0.76:                                       # a folded newspaper
            c.save(); c.translate(x, y); c.rotate(-12 + 24 * h2)
            Nw = skia.Rect.MakeXYWH(-420, -300, 840, 600)
            drop(c, Nw, 0.4, 24, 14)
            c.drawRect(Nw, paint((226, 222, 210), 1.0))
            if k > 0.05:
                c.drawRect(skia.Rect.MakeXYWH(-380, -260, 760, 90), paint((60, 58, 56), 0.85))
                for yy in range(-140, 270, 34):
                    for xx in (-380, 20):
                        c.drawRect(skia.Rect.MakeXYWH(xx, yy, 360, 12), paint((120, 116, 110), 0.55))
            c.drawLine(0, -300, 0, 300, paint((180, 176, 166), 1.0, stroke=6))
            c.restore()
        else:                                                 # a low shoe rack with shoes
            c.save(); c.translate(x, y); c.rotate(-3 + 6 * h2)
            Rk = skia.Rect.MakeXYWH(-700, -260, 1400, 520)
            drop(c, Rk, 0.5, 40, 26)
            c.drawRect(Rk, paint((64, 52, 44), 1.0))
            c.drawRect(Rk, paint((40, 32, 26), 1.0, stroke=20))
            for j in range(5):
                sx = -560 + j * 280
                col = [(30, 30, 32), (120, 70, 40), (200, 198, 192), (60, 80, 120), (150, 40, 50)][j]
                for dx in (-50, 50):
                    S = skia.Rect.MakeXYWH(sx + dx - 42, -200, 84, 330)
                    c.drawRRect(skia.RRect.MakeRectXY(S, 40, 40), paint(col, 1.0))
                    c.drawRRect(skia.RRect.MakeRectXY(S.makeInset(12, 60), 30, 30), paint(_mix(col, (0, 0, 0), 0.4), 1.0))
            c.restore()


class NightLight(Item):
    """A warm bulb over each station: a soft pool of light on the terrazzo (screen blend) and the floor between the
    pools a little darker. Over the board, under the objects (z = -80)."""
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
        c.drawRect(v, paint((0, 0, 0), 0.20 * self.strength))
        for (x, y) in self.points:
            if not _rect_hit(v, skia.Rect.MakeXYWH(x - 3400, y - 2600, 6800, 5200)):
                continue
            p = _rgrad(x - 200, y - 300, 3300, [(255, 214, 160, 0.20 * self.strength), (255, 200, 140, 0.08 * self.strength),
                                               (0, 0, 0, 0.0)], [0.0, 0.55, 1.0])
            p.setBlendMode(skia.BlendMode.kScreen)
            c.drawRect(skia.Rect.MakeXYWH(x - 3400, y - 2600, 6800, 5200), p)


# ====================================================================== objects that move and change

class Tread(Item):
    """ONE big tread = ONE EMI (the unit). Blank grey terrazzo from t_in; at fill_t the interest part fills with red-oxide
    chips from the left to `share` (true scale) over dur, then the rest turns white. lit_t edges it in the accent.
    Tread(x, y, w, h, t_in, share, fill_t=None, dur=0.9, lit_t=None, unlit_t=None). (x, y) = centre."""
    z = 30

    def __init__(self, x, y, w, h, t_in, share, fill_t=None, dur=0.9, lit_t=None, unlit_t=None, t_out=None, sfx=True,
                 white_t=None):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.share, self.fill_t, self.dur = x, y, w, h, share, fill_t, dur
        self.lit_t, self.unlit_t, self.white_t = lit_t, unlit_t, white_t

    def rect(self):
        return skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)

    def split_x(self):
        return self.x - self.w / 2 + self.w * self.share

    def bounds(self, res):
        return self.rect().makeOutset(200, 200)

    def cues(self):
        return [("slide", self.fill_t, 0.4, {})] if (self.sfx and self.fill_t and self.fill_t > 0.1) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = self.rect()
        dy = 40 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.45)))
        R = R.makeOffset(0, dy)
        drop(c, R, 0.45 * a, 30, 18)
        if self.fill_t is None:
            fill, white = 0.0, 0.0
            share = None
        else:
            fill = ease_in_out(ramp(t, self.fill_t, self.dur))
            wt = self.white_t if self.white_t is not None else self.fill_t + self.dur * 0.7
            white = ease_in_out(ramp(t, wt, 0.5))
            share = self.share
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 0.0
        if self.unlit_t is not None:
            lit *= 1 - ramp(t, self.unlit_t, 0.4)
        draw_tread(c, R, a, share=share if fill > 0 or white > 0 else None, fill=fill, white=white, lit=lit)


class Flight(Item):
    """A flight of treads seen from above, top to bottom (tread k = the k-th EMI of the run), each two-tone at its true
    interest share. Laid tread by tread from t_in (wave s apart). lit= {k: t} edges a tread in the accent.
    Flight(x, y_top, w, tread_h, shares, t_in, wave=0.06, rail=True). (x = centre)"""
    z = 30

    def __init__(self, x, y_top, w, tread_h, shares, t_in, wave=0.06, rail=True, lit=None, t_out=None, sfx=True, dim_t=None):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y0, self.w, self.th, self.shares, self.wave, self.rail = x, y_top, w, tread_h, list(shares), wave, rail
        self.lit, self.dim_t = dict(lit or {}), dim_t

    def tread_rect(self, k):
        return skia.Rect.MakeXYWH(self.x - self.w / 2, self.y0 + k * self.th, self.w, self.th)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 200, self.y0 - 200, self.w + 400, self.th * len(self.shares) + 400)

    def cues(self):
        return [("tick", self.t_in, 0.25, {})] if (self.sfx and self.t_in > 0.1) else []

    def draw(self, c, res, t):
        f = self.fade(t)
        if f <= 0 or t < self.t_in - 0.01:
            return
        sc = abs(c.getTotalMatrix().getScaleX()) + abs(c.getTotalMatrix().getSkewX())
        detail = self.th * sc > 18
        n = len(self.shares)
        if self.rail:
            Rr = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y0, self.w, self.th * n)
            u = ease_out_cubic(ramp(t, self.t_in, 0.4))
            for sx in (Rr.left() - 22, Rr.right() + 22):
                c.drawRect(skia.Rect.MakeLTRB(sx - 10, Rr.top(), sx + 10, Rr.top() + Rr.height() * u), paint(TEAK, f))
        dim = 0.55 * ramp(t, self.dim_t, 0.5) if self.dim_t is not None else 0.0
        for k, s in enumerate(self.shares):
            a = f * ramp(t, self.t_in + k * self.wave, 0.25)
            if a <= 0:
                continue
            R = self.tread_rect(k)
            lit = ramp(t, self.lit[k], 0.3) if k in self.lit else 0.0
            draw_tread(c, R, a, share=s, lit=lit, detail=detail)
            if k > 0:
                c.drawRect(R, paint((0, 0, 0), a * 0.012 * k))
            if dim > 0:
                c.drawRect(R, paint(TERR_DK, a * dim))


class Stair(Item):
    """THE WHOLE LOAN as a stair: `flights` flights of `per` treads side by side (flight k = year k + 1; tread j of flight
    k = EMI 12k + j + 1, top to bottom), each tread two-tone at its EMI's true interest share. Flight k is laid at lay[k]
    (its treads in a quick wave); a small brass floor plate Y1 .. Y20 above each flight. walk=(t0, t1, upto) lights the
    first `upto` treads as walked between t0 and t1 (a pale green wash); dim_t dims everything not walked.
    tread_rect(m) for marks (m = 1 .. flights * per)."""
    z = 30

    def __init__(self, x0, y0, shares, lay, fw=150.0, th=88.0, pitch=180.0, per=12, labels=None, label_size=62, t_out=None,
                 sfx=True, walk=None, plates=True):
        super().__init__(min(lay) - 0.01, t_out, None, sfx)
        self.x0, self.y0, self.shares, self.lay = x0, y0, list(shares), list(lay)
        self.fw, self.th, self.pitch, self.per, self.labels, self.ls = fw, th, pitch, per, labels, label_size
        self.nf = len(self.shares) // per
        self.walk, self.plates = walk, plates

    def tread_rect(self, m):
        k, j = divmod(m - 1, self.per)
        return skia.Rect.MakeXYWH(self.x0 + k * self.pitch, self.y0 + j * self.th, self.fw, self.th)

    def flight_rect(self, k):
        return skia.Rect.MakeXYWH(self.x0 + k * self.pitch, self.y0, self.fw, self.th * self.per)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y0 - 300, self.x0 + self.nf * self.pitch + 200, self.y0 + self.per * self.th + 200)

    def cues(self):
        return [("tick", t_, 0.18, {}) for t_ in self.lay if self.sfx and t_ > 0.1]

    def draw(self, c, res, t):
        f = self.fade(t)
        if f <= 0:
            return
        sc = abs(c.getTotalMatrix().getScaleX()) + abs(c.getTotalMatrix().getSkewX())
        detail = self.th * sc > 30
        walked = 0
        if self.walk is not None:
            t0, t1, upto = self.walk
            walked = int(round(upto * ease_in_out(ramp(t, t0, max(0.01, t1 - t0)))))
        for k in range(self.nf):
            tk = self.lay[k]
            if t < tk - 0.01:
                continue
            F = self.flight_rect(k)
            u = ease_out_cubic(ramp(t, tk, 0.35))
            for sx in (F.left() - 16, F.right() + 16):                  # the handrails
                c.drawRect(skia.Rect.MakeLTRB(sx - 7, F.top(), sx + 7, F.top() + F.height() * u), paint(TEAK, f))
            for j in range(self.per):
                m = k * self.per + j + 1
                a = f * ramp(t, tk + j * 0.022, 0.18)
                if a <= 0:
                    continue
                R = self.tread_rect(m)
                draw_tread(c, R, a, share=self.shares[m - 1], detail=detail)
                c.drawRect(R, paint((0, 0, 0), a * 0.010 * j))
                if walked and m <= walked:
                    c.drawRect(R, paint(ACC, a * 0.22))
            if self.plates and res is not None:
                a = f * ramp(t, tk, 0.3)
                lbl = self.labels[k] if self.labels else f"Y{k + 1}"
                P_ = skia.Rect.MakeXYWH(F.left() - 6, F.top() - self.ls * 1.55, self.fw + 12, self.ls * 1.25)
                c.drawRect(P_, paint(BRASS_DK, a * 0.9))
                c.drawRect(P_, paint(BRASS, a, stroke=4))
                draw_text(c, res, lbl, F.centerX(), P_.bottom() - self.ls * 0.27, self.ls, "condb", BRASS_LT, a, 0.02, "center")


class InlayBar(Item):
    """A bar inlaid in the floor on ONE rupee scale (brass edges). segs = [dict(h=world px or keys=[(t, h)], kind='prin' |
    'int' | 'paid' | 'neutral' | 'ghost', to=(t, kind) optional)], stacked from base_y UPWARD. ribs=(n, t) draws n tread
    nosings evenly across the WHOLE bar from t (every 12th stronger: years). (x, base_y) = the bar's bottom centre."""
    z = 28

    def __init__(self, x, base_y, w, segs, t_in, ribs=None, t_out=None, sfx=False, grow=0.0, frame=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.base, self.w, self.segs, self.ribs, self.grow, self.frame = x, base_y, w, list(segs), ribs, grow, frame

    def heights(self, t):
        out = []
        for s in self.segs:
            if "keys" in s:
                out.append(_keyed(s["keys"], t))
            else:
                out.append(s["h"])
        g = ease_out_cubic(ramp(t, self.t_in, self.grow)) if self.grow > 0 else 1.0
        return [h * g for h in out]

    def top(self, t=1e9, upto=None):
        hs = self.heights(t)
        return self.base - sum(hs[:upto] if upto is not None else hs)

    def bounds(self, res):
        hmax = sum(max([k[1] for k in s["keys"]]) if "keys" in s else s["h"] for s in self.segs)
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 200, self.base - hmax - 300, self.x + self.w / 2 + 200, self.base + 200)

    def _tex(self, kind):
        return {"prin": prin_tex(), "int": int_tex(), "paid": tread_tex(), "neutral": tread_tex()}.get(kind)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        hs = self.heights(t)
        y = self.base
        x0, x1 = self.x - self.w / 2, self.x + self.w / 2
        tot = sum(hs)
        if tot > 1:
            drop(c, skia.Rect.MakeLTRB(x0, self.base - tot, x1, self.base), 0.4 * a, 24, 16)
        for s, h in zip(self.segs, hs):
            if h <= 0.5:
                continue
            R = skia.Rect.MakeLTRB(x0, y - h, x1, y)
            kind = s.get("kind", "prin")
            if kind == "ghost":
                p = paint(BRASS, 0.8 * a, stroke=8); p.setPathEffect(skia.DashPathEffect.Make([34, 22], 0))
                c.drawRect(R, p)
            else:
                k2 = s.get("to")
                v = ease_in_out(ramp(t, k2[0], 0.6)) if k2 else 0.0
                _fill_tex(c, R, self._tex(kind), 520.0, a * (1 - v), off=(x0, self.base))
                if k2 and v > 0:
                    _fill_tex(c, R, self._tex(k2[1]), 520.0, a * v, off=(x0, self.base))
                if kind == "neutral":
                    c.drawRect(R, paint((20, 18, 16), 0.42 * a * (1 - v)))
            y -= h
        if self.ribs is not None and tot > 1:
            n, tr = self.ribs[0], self.ribs[1]
            u = ramp(t, tr, 0.6)
            if u > 0:
                step = tot / n
                for i in range(1, n):
                    yy = self.base - i * step
                    if (self.base - yy) / tot > u:
                        break
                    strong = (i % 12 == 0)
                    c.drawLine(x0, yy, x1, yy, paint(BRASS if strong else BRASS_DK, a * (0.95 if strong else 0.45),
                                                      stroke=6 if strong else 2.2))
        if self.frame and tot > 1:
            c.drawRect(skia.Rect.MakeLTRB(x0, self.base - tot, x1, self.base), paint(BRASS, a, stroke=10))


class TiedFile(Item):
    """An OPEN QUESTION: a buff file tied with cotton tape, its letter stencilled on the cover, its question on a slip
    pinned beside the letter (lines appear and light at lit_t: a question that carries a figure is not readable before its
    word). open_t: the tape slides off, the cover lifts away to show a white page with a green tick. (x, y) = centre.
    TiedFile(x, y, w, h, t_in, letter, lines, lit_t=None, open_t=None)"""
    z = 35

    def __init__(self, x, y, w, h, t_in, letter, lines=(), lit_t=None, open_t=None, t_out=None, sfx=True, size=78, rot=0.0):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.letter, self.lines = x, y, w, h, letter, list(lines)
        self.lit_t, self.open_t, self.size, self.rot = lit_t, open_t, size, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        out = []
        if self.sfx and self.lit_t is not None and self.lit_t > 0.1:
            out.append(("pop", self.lit_t, 0.3, {}))
        if self.sfx and self.open_t is not None:
            out += [("snip", self.open_t, 0.4, {}), ("slide", self.open_t + 0.25, 0.4, {})]
        return out

    def _text_layout(self):
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        sx = R.left() + self.w * 0.30
        ys = [R.top() + self.h * 0.36 + i * self.size * 1.32 for i in range(len(self.lines))]
        return sx, ys

    def texts_for_check(self, res, t=None):
        sx, ys = self._text_layout()
        out = [(self.letter, self.h * 0.42, "fig", (self.x - self.w / 2 + self.w * 0.11, self.y))]
        for s, yy in zip(self.lines, ys):
            w = kit.text_width(res, s, self.size, "condb", 0.02)
            out.append((s, self.size, "condb", (self.x + sx + w / 2, self.y + yy)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        drop(c, R, 0.45 * a, 30, 18)
        op = ease_in_out(ramp(t, self.open_t + 0.25, 0.6)) if self.open_t is not None else 0.0
        tape_off = ease_in_out(ramp(t, self.open_t, 0.35)) if self.open_t is not None else 0.0
        # the page inside (seen when the cover lifts)
        c.drawRect(R.makeInset(20, 20), paint(PAPER, a))
        if op > 0:
            for yy in np.arange(R.top() + 120, R.bottom() - 60, 64):
                c.drawLine(R.left() + 80, yy, R.right() - 80, yy, paint((200, 196, 186), a * 0.8, stroke=3))
            tk = skia.Path(); tk.moveTo(-self.w * 0.12, 0); tk.lineTo(-self.w * 0.02, self.h * 0.16); tk.lineTo(self.w * 0.20, -self.h * 0.20)
            pp = paint(ACC_DK, a * op, stroke=self.h * 0.07); pp.setStrokeCap(skia.Paint.kRound_Cap); pp.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(tk, pp)
        # the cover: buff card, slides up and away as it opens
        if op < 1:
            c.save(); c.translate(0, -self.h * 1.1 * op); c.rotate(-8 * op)
            ca = a * (1 - op * 0.6)
            c.drawRect(R, paint((206, 176, 122), ca))
            c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 240, 210, 0.18), (60, 40, 10, 0.12)], None, ca))
            c.drawRect(R.makeInset(16, 16), paint((150, 120, 70), 0.5 * ca, stroke=4))
            draw_text(c, res, self.letter, R.left() + self.w * 0.11, self.h * 0.16, self.h * 0.42, "fig", (110, 80, 40), 0.85 * ca, 0.0, "center")
            # the question slip
            sx, ys = self._text_layout()
            lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
            if self.lines and lit > 0:                    # the question slip is clipped on at lit_t (no blank slip before)
                S = skia.Rect.MakeLTRB(sx - 40, R.top() + 40, R.right() - 40, R.bottom() - 40)
                S = S.makeOffset(0, -30 * (1 - ease_out_cubic(lit)))
                drop(c, S, 0.3 * ca * lit, 16, 10)
                c.drawRect(S, paint(CARD, ca * lit))
                c.drawRect(skia.Rect.MakeXYWH(S.centerX() - 120, S.top() - 22, 240, 50), paint((226, 214, 170), 0.85 * ca * lit))
                for s, yy in zip(self.lines, ys):
                    if lit > 0:
                        draw_text(c, res, s, sx, yy, self.size, "condb", INK if s is not self.lines[-1] else ACC_DK, ca * lit, 0.02, "left")
            c.restore()
        # the cotton tape tie: a vertical band between the letter and the slip, a bow at its middle (slides off on open_t)
        if tape_off < 1:
            ta = a * (1 - tape_off)
            tx = R.left() + self.w * 0.235 - self.w * 0.6 * tape_off
            c.drawRect(skia.Rect.MakeLTRB(tx - 20, R.top() - 30, tx + 20, R.bottom() + 30), paint((236, 228, 206), ta))
            c.drawRect(skia.Rect.MakeLTRB(tx - 20, R.top() - 30, tx + 20, R.bottom() + 30), paint((180, 170, 146), ta * 0.6, stroke=3))
            for ang in (-55, 55, 125, 235):
                c.save(); c.translate(tx, 0); c.rotate(ang)
                c.drawOval(skia.Rect.MakeXYWH(0, -22, 100, 44), paint((236, 228, 206), ta))
                c.drawOval(skia.Rect.MakeXYWH(0, -22, 100, 44), paint((180, 170, 146), ta * 0.6, stroke=3))
                c.restore()
            c.drawCircle(tx, 0, 24, paint((226, 216, 190), ta))
        c.restore()


class MonthRing(Item):
    """A ring of 12 month segments (the year's rate split into twelfths); lit_t lights the first segment in the accent.
    MonthRing(x, y, r, t_in, lit_t=None, width=70)"""
    z = 32

    def __init__(self, x, y, r, t_in, lit_t=None, width=70.0, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.r, self.lit_t, self.wd = x, y, r, lit_t, width

    def bounds(self, res):
        R = self.r + self.wd + 200
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("pop", self.lit_t, 0.3, {})] if (self.sfx and self.lit_t is not None and self.lit_t > 0.1) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.r, self.y - self.r, 2 * self.r, 2 * self.r)
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 0.0
        for k in range(12):
            u = ease_out_cubic(ramp(t, self.t_in + 0.03 * k, 0.3))
            if u <= 0:
                continue
            p = skia.Path(); p.addArc(R, -90 + 30 * k + 2.0, (30 - 4.0) * u)
            rgb = _mix(BRASS_DK, ACC, lit) if k == 0 else BRASS_DK
            c.drawPath(p, paint(rgb, a * (0.95 if k == 0 else 0.75), stroke=self.wd))


def draw_slip(c, R, a=1.0, lit=1.0, tape=True):
    """a cream slip on the terrazzo, a green double rule down the left, a strip of tape across its top edge (rect R)"""
    drop(c, R, 0.40 * a, 26, 14)
    c.drawRect(R, paint(_mix((206, 196, 174), CARD, lit), a))
    c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 252, 240, 0.12), (60, 50, 30, 0.07)], None, a))
    for dx in (24, 38):
        c.drawLine(R.left() + dx, R.top() + 16, R.left() + dx, R.bottom() - 16, paint(_mix(CARD_SH, ACC_LT, lit), 0.8 * a, stroke=4))
    if tape:
        tx = R.left() + R.width() * 0.58
        T = skia.Rect.MakeXYWH(tx - 90, R.top() - 26, 180, 52)
        c.drawRect(T, paint((232, 222, 186), 0.78 * a))
        c.drawRect(T, paint((190, 180, 140), 0.4 * a, stroke=2))


def brush_tex():
    """the dry-brush mask for lime-painted type: alpha = where the paint skipped (periodic)"""
    if "brush" in _TEX:
        return _TEX["brush"]
    n = 512
    st = _periodic_noise(n, 0.7, 51)
    st = np.repeat(st[:1, :], n, axis=0) * 0.7 + _periodic_noise(n, 2.0, 52) * 0.5
    sk = np.clip((st - 1.25) * 160, 0, 200)
    arr = np.zeros((n, n, 4), np.uint8)
    arr[..., 3] = sk.astype(np.uint8)
    _TEX["brush"] = _rgba_img(arr)
    return _TEX["brush"]


class Slip(Item):
    """A cream slip on the terrazzo (held by a strip of tape), laid out pale from t_in and lit at lit_t: a title and sub lines (subs hidden
    until lit unless subs_early). (x, y) = the chit's LEFT-CENTRE.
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
    """Type inlaid in the terrazzo (a thin groove shadow). Before lit_t it shows as a faint ghost (laid out, not readable)
    when ghost=True, else hidden. Inlay(text, x, y, size, t_in, lit_t=None, rgb=FINK, font='head', ghost=False, **Txt_kwargs).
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
        rgb0, x0, y0 = self.rgb, self.x, self.y
        a0 = self.alpha
        self.rgb, self.alpha = (8, 8, 8), a0 * 0.55
        self.x, self.y = x0 + self.size * 0.025, y0 + self.size * 0.035
        super().draw(c, res, t)                                    # the groove's shadow
        self.rgb, self.alpha, self.x, self.y = rgb0, a0, x0, y0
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
    """A typed RECREATION card (Tiro Devanagari) quoting only real words: a header, the lines, a footer; hi = [(line index, t)]
    lays a pale green marker band under a line at t. (x, y) = centre. RecCard(x, y, w, h, t_in, lines, header='',
    footer=RECREATION, size=72, hi=())"""
    z = 39

    def __init__(self, x, y, w, h, t_in, lines, header="", footer="RECREATION", size=72, hi=(), rot=0.0, t_out=None, z=None,
                 sfx=True, align="center", header_size=72):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.header, self.footer = x, y, w, h, list(lines), header, footer
        self.size, self.hi, self.rot, self.align, self.hs = size, list(hi), rot, align, header_size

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
            out.append((self.footer, 66, "condb", (self.x, self.y + self.h / 2 - 50)))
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
            draw_text(c, res, self.footer, self.x, R.bottom() - 50, 66, "condb", ACC_DK, a, 0.08, "center")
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
        return [("pencil", self.t_in, 0.35, {})] if self.sfx else []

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
    """A bracket drawn on: a line from x0 to x1 at y with end ticks `tick` long (positive = down)."""
    z = 55

    def __init__(self, x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=ACC, t_out=None, z=None, sfx=True):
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
    """A green pulse from a point (something lands): two expanding rings. Ping(x, y, t_in, r=260, rings=2)"""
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
    """A board is struck: a soft flash over it, a green frame that grows and fades, a small shake (sound "stamp")."""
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


class PayoffBoard(Item):
    """The chapter's payoff CHALKED onto its U notice board at t_in (left -> right, line by line): a kicker, the line, and the
    accent line in green chalk. PayoffBoard(x, y, t_in, kicker, line, accent)"""
    z = 64

    def __init__(self, x, y, t_in, kicker="", line="", accent="", t_out=None, sfx=True, dur=0.55):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.kicker, self.line, self.accent, self.dur = x, y - 80, kicker, line, accent, dur
        self.w = PLATE_W - 500

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - PLATE_W, self.y - PLATE_H, PLATE_W * 2, PLATE_H * 2)

    def cues(self):
        return [("pencil", self.t_in, 0.5, {})] if self.sfx else []

    def _sizes(self, res):
        return (min(110, kit.fit(res, self.kicker or " ", self.w, "condb", 0.10)), min(180, kit.fit(res, self.line, self.w, "head", 0.03)),
                min(200, kit.fit(res, self.accent or " ", self.w, "head", 0.02)))

    def texts_for_check(self, res, t=None):
        s0, s1, s2 = self._sizes(res)
        return [(self.kicker, s0, "condb", (self.x, self.y - 360)), (self.line, s1, "head", (self.x, self.y + 30)),
                (self.accent, s2, "head", (self.x, self.y + 400))]

    def draw(self, c, res, t):
        f = self.fade(t)
        if f <= 0 or t < self.t_in:
            return
        s0, s1, s2 = self._sizes(res)
        rows = [(self.kicker, s0, "condb", (200, 198, 190), self.y - 360, 0.10, 0.0),
                (self.line, s1, "head", CHALK, self.y + 30, 0.03, 0.12),
                (self.accent, s2, "head", ACC, self.y + 400, 0.02, 0.30)]
        for (txt, sz, font, rgb, yb, tr, dly) in rows:
            u = ease_in_out(ramp(t, self.t_in + dly, self.dur))
            if u <= 0 or not txt:
                continue
            w = kit.text_width(res, txt, sz, font, tr)
            x0 = self.x - w / 2
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - 40, yb - sz * 1.2, x0 - 40 + (w + 80) * u, yb + sz * 0.4))
            draw_text(c, res, txt, self.x + 3, yb + 4, sz, font, (255, 255, 255), 0.15 * f, tr, "center")    # chalk dust
            draw_text(c, res, txt, self.x, yb, sz, font, rgb, 0.95 * f, tr, "center")
            c.restore()


class NumeralLit(Item):
    """A J granite plate's numeral lights in the ACCENT as its chapter starts (a small flash, a ring). (x, y) = the board's centre."""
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
        R = skia.Rect.MakeXYWH(self.x - PLATE_W / 2, self.y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
        draw_text(c, res, self.numeral, R.left() + 230, self.y + 300, 640, "fig", ACC, a, 0.0, "left")
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            c.drawRect(R.makeOutset(60 + 160 * (1 - fl), 60 + 160 * (1 - fl)), paint(ACC, 0.55 * fl, stroke=22))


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
    """The honesty line fixed in the FRAME (not the world): one line at the top right, 23 px caps at 1080p, cream type on a
    soft dark strip (inside the top 5 %, where no station content sits). Stage 1 shows F.EDUCATION from L(3) (the loan is named
    an illustration) to the finale's start (ctx.t_final): the money sections. Stage 4 decides on the finale."""
    z = 97

    def __init__(self, text, t_in, t_out=None, size_frac=0.0300, base_frac=0.048, right_frac=0.968):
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
        R = skia.Rect.MakeLTRB(W * self.rf - w - fs * 0.6, y - fs * 0.98, W * self.rf + fs * 0.6, y + fs * 0.40)
        c.drawRRect(skia.RRect.MakeRectXY(R, fs * 0.3, fs * 0.3), paint((8, 8, 8), 0.45 * a, blur=fs * 0.15))
        draw_text(c, res, self.text, W * self.rf, y, fs, "condb", FMUTE, 0.92 * a, 0.05, "right")
        c.restore()



# ====================================================================== stage 2 (chapters II-III): new items
# KeyTread, TreadPiece, FlightRow, TileGrid, StepLine, MonthRingN, WobbleTread (listed in the module docstring).

class KeyTread(Item):
    """A tread whose WIDTH is an EMI to scale and follows keys [(t, w)] (it narrows or widens on its word; the figure is a
    separate Land). Anchored at its LEFT edge x0, centred on y. ref=(w_ref, t_ref): from t_ref the reference width shows as a
    dashed outline, so a narrower tread leaves a dashed sliver and a wider one shows its added part washed green with a green
    edge. share=None: blank grey terrazzo (the unit); share=s: two-tone. lit_t edges it in the accent.
    KeyTread(x0, y, h, keys, t_in, ref=None, share=None, lit_t=None, unlit_t=None)"""
    z = 30

    def __init__(self, x0, y, h, keys, t_in, ref=None, share=None, lit_t=None, unlit_t=None, t_out=None, sfx=True,
                 ease_dur=0.45, cut_rgb=None):
        super().__init__(t_in, t_out, None, sfx)
        self.x0, self.y, self.h, self.share, self.ref = x0, y, h, share, ref
        self.keys = sorted(keys)
        self.lit_t, self.unlit_t, self.ed = lit_t, unlit_t, ease_dur
        self.cut_rgb = cut_rgb or BRASS_LT

    def w(self, t):
        """the width at t: holds each key's width, then eases to the next over ease_dur starting AT the next key"""
        w = self.keys[0][1]
        for (tk, wk) in self.keys[1:]:
            if t >= tk:
                u = ease_out_cubic(ramp(t, tk, self.ed))
                w = w + (wk - w) * u
        return w

    def right(self, t=1e9):
        return self.x0 + self.w(t)

    def bounds(self, res):
        wm = max(max(k[1] for k in self.keys), self.ref[0] if self.ref else 0)
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y - self.h / 2 - 200, wm + 400, self.h + 400)

    def cues(self):
        return [("slide", tk, 0.3, {}) for (tk, _w) in self.keys[1:] if self.sfx and tk > 0.1]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        w = self.w(t)
        R = skia.Rect.MakeXYWH(self.x0, self.y - self.h / 2, w, self.h)
        drop(c, R, 0.45 * a, 30, 18)
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 0.0
        if self.unlit_t is not None:
            lit *= 1 - ramp(t, self.unlit_t, 0.4)
        if self.ref is not None and t >= self.ref[1]:
            wr = self.ref[0]
            ra = a * ramp(t, self.ref[1], 0.3)
            if wr > w + 1:                                   # the part it no longer pays: a dashed sliver
                S = skia.Rect.MakeLTRB(self.x0 + w, R.top(), self.x0 + wr, R.bottom())
                c.drawRect(S, paint(TERR_DK, 0.55 * ra))
                p = paint(self.cut_rgb, 0.95 * ra, stroke=7); p.setPathEffect(skia.DashPathEffect.Make([22, 14], 0))
                c.drawRect(S.makeInset(4, 4), p)
        draw_tread(c, R, a, share=self.share, lit=lit)
        if self.ref is not None and t >= self.ref[1] and w > self.ref[0] + 1:   # the added part: washed green, edged
            ra = a * ramp(t, self.ref[1], 0.3)
            G = skia.Rect.MakeLTRB(self.x0 + self.ref[0], R.top(), self.x0 + w, R.bottom())
            c.drawRect(G, paint(ACC_LT, 0.55 * ra))
            c.drawRect(G.makeInset(3, 3), paint(ACC, 0.95 * ra, stroke=7))


class TreadPiece(Item):
    """A sliver of tread (w x h, centre at keys [(t, x, y)]) that lifts out and slides along its keys (eased); edged in the
    accent from lit_t. TreadPiece(keys, w, h, t_in, lit_t=None)"""
    z = 33

    def __init__(self, keys, w, h, t_in, lit_t=None, t_out=None, sfx=True, dur=0.6, label=None, size=60):
        super().__init__(t_in, t_out, None, sfx)
        self.keys, self.w, self.h, self.lit_t, self.dur = sorted(keys), w, h, lit_t, dur
        self.label, self.size = label, size

    def texts_for_check(self, res, t=None):
        if not self.label:
            return []
        x, y = self.pos(t if t is not None else 1e9)
        return [(self.label, self.size, "condb", (x, y + self.size * 0.35))]

    def pos(self, t):
        x, y = self.keys[0][1], self.keys[0][2]
        for (tk, xk, yk) in self.keys[1:]:
            u = ease_in_out(ramp(t, tk, self.dur))
            x, y = x + (xk - x) * u, y + (yk - y) * u
        return x, y

    def bounds(self, res):
        xs = [k[1] for k in self.keys]; ys = [k[2] for k in self.keys]
        return skia.Rect.MakeLTRB(min(xs) - self.w - 200, min(ys) - self.h - 200, max(xs) + self.w + 200, max(ys) + self.h + 200)

    def cues(self):
        return [("slide", tk, 0.3, {}) for (tk, _x, _y) in self.keys[1:] if self.sfx and tk > 0.1]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y = self.pos(t)
        lift = 0.0
        for (tk, _x, _y) in self.keys[1:]:
            u = ramp(t, tk, self.dur)
            lift = max(lift, math.sin(math.pi * u))
        R = skia.Rect.MakeXYWH(x - self.w / 2, y - self.h / 2, self.w, self.h)
        drop(c, R, (0.45 + 0.25 * lift) * a, 30 + 40 * lift, 18 + 10 * lift)
        draw_tread(c, R, a, nosing=True)
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 0.0
        if lit > 0:
            c.drawRect(R.makeOutset(5, 5), paint(ACC, a * lit, stroke=8))
        if self.label and res is not None:
            draw_text(c, res, self.label, x, y + self.size * 0.35, self.size, "condb", INK, a, 0.03, "center")


class FlightRow(Item):
    """A stair laid as a ROW of flights (flight k = year k + 1; its `per` treads top to bottom = 12 EMIs), each tread two-tone
    at its EMI's true interest share. slots=n: n empty flight slots (dashed brass) from t_in, so the row arrives laid out
    before its flights are set; lay=(t0, dur): the flights are set left to right over dur. fw = the tread width (float or
    keys [(t, fw)]: the treads narrow when the EMI falls). add=(t, n): n more treads after the last (n may be fractional: the
    last one partial, drawn at that fraction of the width), washed green, edged green; cut=(t, n): the last n treads lift out
    (dashed outlines stay). FlightRow(x0, y0, shares, t_in, pitch, fw, th, per=12, slots=0, lay=None, add=None, cut=None)"""
    z = 30

    def __init__(self, x0, y0, shares, t_in, pitch=80.0, fw=64.0, th=18.0, per=12, slots=0, lay=None, add=None, cut=None,
                 t_out=None, sfx=True, rail=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x0, self.y0, self.shares, self.pitch, self.th, self.per = x0, y0, list(shares), pitch, th, per
        self.fwk = fw if isinstance(fw, (list, tuple)) else [(t_in, fw)]
        self.slots, self.lay, self.add_, self.cut, self.rail = slots, lay or (t_in, 0.01), add, cut, rail

    def fw(self, t):
        w = self.fwk[0][1]
        for (tk, wk) in self.fwk[1:]:
            if t >= tk:
                w = w + (wk - w) * ease_out_cubic(ramp(t, tk, 0.45))
        return w

    def nflights(self):
        n = len(self.shares) + (self.add_[1] if self.add_ else 0)
        return max(self.slots, int(math.ceil(n / self.per)))

    def tread_rect(self, m, t=1e9):
        k, j = divmod(m - 1, self.per)
        return skia.Rect.MakeXYWH(self.x0 + k * self.pitch, self.y0 + j * self.th, self.fw(t), self.th)

    def end_x(self, n=None, t=1e9):
        """the right edge of the flight holding tread n (default: the last laid tread)"""
        n = n or len(self.shares)
        k = (int(math.ceil(n)) - 1) // self.per
        return self.x0 + k * self.pitch + self.fw(t)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y0 - 200, self.nflights() * self.pitch + 400, self.per * self.th + 400)

    def cues(self):
        out = [("tick", self.lay[0], 0.22, {})] if self.sfx and self.lay[0] > 0.1 else []
        if self.sfx and self.add_:
            out.append(("tick", self.add_[0], 0.25, {}))
        if self.sfx and self.cut:
            out.append(("slide", self.cut[0], 0.3, {}))
        return out

    def draw(self, c, res, t):
        f = self.fade(t) * ramp(t, self.t_in, 0.3)
        if f <= 0:
            return
        sc = abs(c.getTotalMatrix().getScaleX()) + abs(c.getTotalMatrix().getSkewX())
        detail = self.th * sc > 26
        fw = self.fw(t)
        n = len(self.shares)
        nfl = int(math.ceil(n / self.per))
        for k in range(self.slots):                                   # the empty slots: a recess with its tread joints
            R = skia.Rect.MakeXYWH(self.x0 + k * self.pitch, self.y0, fw, self.th * self.per)
            c.drawRect(R, paint(TERR_DK, 0.55 * f))
            for j in range(1, self.per):
                yy = self.y0 + j * self.th
                c.drawLine(R.left() + 3, yy, R.right() - 3, yy, paint(BRASS_DK, 0.55 * f, stroke=2.5))
            p = paint(BRASS, 0.75 * f, stroke=5); p.setPathEffect(skia.DashPathEffect.Make([16, 10], 0))
            c.drawRect(R, p)
        t0, dur = self.lay
        cut_n, cut_u = 0, 0.0
        if self.cut is not None and t >= self.cut[0]:
            cut_n, cut_u = int(round(self.cut[1])), ease_in_out(ramp(t, self.cut[0], 0.5))
        for k in range(nfl):
            tk = t0 + dur * (k / max(1, nfl - 1))
            u = ramp(t, tk, 0.18)
            if u <= 0:
                continue
            Fr = skia.Rect.MakeXYWH(self.x0 + k * self.pitch, self.y0, fw, self.th * min(self.per, n - k * self.per))
            if self.rail:
                for sx in (Fr.left() - 7, Fr.right() + 7):
                    c.drawRect(skia.Rect.MakeLTRB(sx - 3, Fr.top(), sx + 3, Fr.top() + Fr.height() * u), paint(TEAK, f))
            for j in range(self.per):
                m = k * self.per + j + 1
                if m > n:
                    break
                R = self.tread_rect(m, t)
                if m > n - cut_n:                                     # lifted out: a dashed outline stays
                    a2 = f * u * (1 - cut_u)
                    if a2 > 0.01:
                        draw_tread(c, R, a2, share=self.shares[m - 1], detail=detail)
                    p = paint(BRASS_LT, 0.9 * f * cut_u, stroke=3.5); p.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
                    c.drawRect(R.makeInset(2, 2), p)
                    continue
                draw_tread(c, R, f * u, share=self.shares[m - 1], detail=detail)
        if self.add_ is not None and t >= self.add_[0]:
            ta, na = self.add_
            whole = int(math.floor(na))
            frac = na - whole
            cnt = whole + (1 if frac > 0.01 else 0)
            for i in range(cnt):
                m = n + i + 1
                u = ramp(t, ta + 0.025 * i, 0.15)
                if u <= 0:
                    continue
                R = self.tread_rect(m, t)
                if i == whole:
                    R = skia.Rect.MakeXYWH(R.left(), R.top(), R.width() * frac, R.height())
                draw_tread(c, R, f * u, detail=detail)
                c.drawRect(R, paint(ACC_LT, 0.50 * f * u))
                c.drawRect(R.makeInset(1.5, 1.5), paint(ACC, 0.95 * f * u, stroke=3.5))


class TileGrid(Item):
    """A home's value as a floor of terrazzo tiles (cols x rows, brass joints), laid out grey (not yet named) from t_in;
    fills=[(t, n)]: from t the first n tiles (row by row from the top) are white marble chips (the loan) in a quick wave;
    frame_t lights the frame in the accent; own_t edges the tiles that stay grey in the accent (own money); extra=(t, n):
    n dashed tiles laid beside the frame's bottom right (outside the home's cost). (x0, y0) = top left.
    TileGrid(x0, y0, cols, rows, tile, t_in, gap=12, fills=(), frame_t=None, own_t=None, extra=None)"""
    z = 29

    def __init__(self, x0, y0, cols, rows, tile, t_in, gap=12.0, fills=(), frame_t=None, own_t=None, extra=None, t_out=None,
                 sfx=True, frame_rgb=None, extra_below=False):
        super().__init__(t_in, t_out, None, sfx)
        self.extra_below = extra_below
        self.x0, self.y0, self.cols, self.rows, self.tile, self.gap = x0, y0, cols, rows, tile, gap
        self.fills, self.frame_t, self.own_t, self.extra = sorted(fills), frame_t, own_t, extra
        self.frame_rgb = frame_rgb or ACC

    def W(self):
        return self.cols * (self.tile + self.gap) - self.gap

    def H(self):
        return self.rows * (self.tile + self.gap) - self.gap

    def tile_rect(self, i):
        r, k = divmod(i, self.cols)
        return skia.Rect.MakeXYWH(self.x0 + k * (self.tile + self.gap), self.y0 + r * (self.tile + self.gap), self.tile, self.tile)

    def extra_rect(self, i):
        if self.extra_below:
            return skia.Rect.MakeXYWH(self.x0 + i * (self.tile + self.gap), self.y0 + self.H() + self.gap + 70, self.tile, self.tile)
        x = self.x0 + self.W() + 60 + i * (self.tile + self.gap)
        return skia.Rect.MakeXYWH(x, self.y0 + self.H() - self.tile, self.tile, self.tile)

    def bounds(self, res):
        ex = (self.extra[1] * (self.tile + self.gap) + 100) if self.extra else 0
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y0 - 200, self.W() + ex + 400, self.H() + self.tile + 500)

    def cues(self):
        out = [("tick", t, 0.25, {}) for (t, _n) in self.fills if self.sfx and t > 0.1]
        if self.sfx and self.extra:
            out.append(("tick", self.extra[0], 0.2, {}))
        return out

    def n_white(self, t):
        n, tw = 0, None
        for (tk, nk) in self.fills:
            if t >= tk:
                n, tw = nk, tk
        return n, tw

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        Fr = skia.Rect.MakeXYWH(self.x0, self.y0, self.W(), self.H()).makeOutset(self.gap + 6, self.gap + 6)
        drop(c, Fr, 0.40 * a, 26, 16)
        c.drawRect(Fr, paint(BRASS_DK, 0.85 * a))
        nw, tw = self.n_white(t)
        for i in range(self.cols * self.rows):
            R = self.tile_rect(i)
            _fill_tex(c, R, tread_tex(), 520.0, a)
            white = i < nw
            if white:
                u = ramp(t, tw + 0.03 * i, 0.25)
                if u > 0:
                    _fill_tex(c, R, prin_tex(), 520.0, a * u, off=(R.left(), R.top()))
                if u < 1:
                    c.drawRect(R, paint((20, 18, 16), 0.38 * a * (1 - u)))
            else:
                c.drawRect(R, paint((20, 18, 16), 0.38 * a))
                if self.own_t is not None:
                    v = ramp(t, self.own_t, 0.35)
                    if v > 0:
                        c.drawRect(R.makeInset(4, 4), paint(ACC, 0.95 * a * v, stroke=8))
            c.drawRect(R, paint(BRASS, 0.9 * a, stroke=4))
        if self.frame_t is not None:
            v = ramp(t, self.frame_t, 0.35)
            if v > 0:
                c.drawRect(Fr.makeOutset(10, 10), paint(self.frame_rgb, 0.95 * a * v, stroke=10))
        if self.extra is not None and t >= self.extra[0]:
            for i in range(int(self.extra[1])):
                u = ramp(t, self.extra[0] + 0.12 * i, 0.3)
                if u <= 0:
                    continue
                R = self.extra_rect(i).makeOffset(0, -30 * (1 - ease_out_cubic(u)))
                _fill_tex(c, R, tread_tex(), 520.0, a * u * 0.85)
                c.drawRect(R, paint((20, 18, 16), 0.30 * a * u))
                p = paint(BRASS_LT, 0.95 * a * u, stroke=6); p.setPathEffect(skia.DashPathEffect.Make([20, 12], 0))
                c.drawRect(R.makeInset(3, 3), p)


class StepLine(Item):
    """A rate drawn as STEPS, never a slope: levels = [(x0, x1, y, t)]; each level appears at its t and draws left to right
    over dur (time passing at that one rate); the jump up from the previous level is a vertical line drawn at once at t, so no
    in-between value is ever drawn. join=False leaves no vertical between levels (a gap in the data). StepLine(levels, t_in,
    rgb=ACC, width=14, dur=0.25, join=True)"""
    z = 34

    def __init__(self, levels, t_in, rgb=None, width=14.0, dur=0.25, join=True, t_out=None, sfx=True, glow=True):
        super().__init__(t_in, t_out, None, sfx)
        self.levels, self.rgb, self.wd, self.dur, self.join, self.glow = list(levels), rgb or ACC, width, dur, join, glow

    def bounds(self, res):
        xs = [l[0] for l in self.levels] + [l[1] for l in self.levels]
        ys = [l[2] for l in self.levels]
        return skia.Rect.MakeLTRB(min(xs) - 200, min(ys) - 200, max(xs) + 200, max(ys) + 200)

    def cues(self):
        return [("tick", l[3], 0.2, {}) for l in self.levels[1:] if self.sfx and l[3] > 0.1]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kButt_Cap)
        prev = None
        for (x0, x1, y, tl) in self.levels:
            if t < tl:
                break
            u = ease_out_cubic(ramp(t, tl, self.dur))
            if prev is not None and self.join:
                c.drawLine(x0, prev, x0, y, p)
            if self.glow:
                c.drawLine(x0, y, x0 + (x1 - x0) * u, y, paint(self.rgb, 0.18 * a, stroke=self.wd * 2.6, blur=self.wd * 0.8))
            c.drawLine(x0, y, x0 + (x1 - x0) * u, y, p)
            prev = y


class MonthRingN(MonthRing):
    """MonthRing with the first n segments lit, one after another from lit_t (stage 2: "at least once in three months")."""

    def __init__(self, x, y, r, t_in, lit_t=None, n=1, width=70.0, t_out=None, sfx=True, stagger=0.12):
        super().__init__(x, y, r, t_in, lit_t=lit_t, width=width, t_out=t_out, sfx=sfx)
        self.n, self.stagger = n, stagger

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.r, self.y - self.r, 2 * self.r, 2 * self.r)
        for k in range(12):
            u = ease_out_cubic(ramp(t, self.t_in + 0.03 * k, 0.3))
            if u <= 0:
                continue
            lit = ramp(t, self.lit_t + self.stagger * k, 0.25) if (self.lit_t is not None and k < self.n) else 0.0
            p = skia.Path(); p.addArc(R, -90 + 30 * k + 2.0, (30 - 4.0) * u)
            c.drawPath(p, paint(_mix(BRASS_DK, ACC, lit), a * (0.95 if lit > 0 else 0.75), stroke=self.wd))


class WobbleTread(Tread):
    """A Tread (the unit) that rocks on its pivot from wob_t (a floating rate: it does not stay put): a damped rock and bob
    that keeps going while it is on screen. WobbleTread(x, y, w, h, t_in, share, wob_t, amp=1.6, ...)"""

    def __init__(self, x, y, w, h, t_in, share, wob_t, amp=1.6, freq=0.9, **k):
        super().__init__(x, y, w, h, t_in, share, **k)
        self.wob_t, self.amp, self.freq = wob_t, amp, freq

    def draw(self, c, res, t):
        if t < self.wob_t:
            return super().draw(c, res, t)
        u = t - self.wob_t
        env = ramp(t, self.wob_t, 0.4)
        ang = self.amp * env * math.sin(2 * math.pi * self.freq * u)
        dy = 14 * env * math.sin(2 * math.pi * self.freq * 0.5 * u + 0.6)
        c.save(); c.translate(self.x, self.y + dy); c.rotate(ang); c.translate(-self.x, -self.y)
        super().draw(c, res, t)
        c.restore()


class SlipPale(Slip):
    """A Slip whose subs are laid out PALE from t_in (no blank card before the word) and light at lit_t. Use only when no
    sub carries a figure that is spoken later. Same arguments as Slip."""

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
        if self.title:
            vt = 1.0 if self.title_lit else v
            draw_text(c, res, self.title, tx, ys[0], s0, self.title_font, _mix((160, 150, 132), self.title_rgb, vt), a, 0.03, al)
        for s, sz, yb, f, rgb in zip(self.subs, ss, ys[1:], self.sub_fonts, self.sub_rgbs):
            draw_text(c, res, s, tx, yb, sz, f, _mix((176, 166, 146), rgb, v), a, 0.03, al)
        c.restore()


# ====================================================================== stage 3 (chapters IV-V): new items
# StairRow, OverTread, BalanceChart, Doorway, FormCard, Dabba, ChipBlock (listed in the module docstring).

class StairRow(FlightRow):
    """FlightRow with the stage-3 changes (all optional): dim = a darkness laid over the treads (a flight further down the
    well); ghost_t: from then the treads fade to pale dashed outlines (arithmetic only); walk=(t, n): the first n treads washed
    green (walked); retint=(t, shares2, m0): from t the treads after m0 take their new interest shares (a part-prepayment cuts
    the interest at once); lift=(t, n, dy): the last n treads lift out and rise dy while fading (dashed outlines stay);
    narrow=(t, fw2, m0): the treads after m0 narrow to fw2 (a smaller EMI), the old width left as a dashed outline.
    StairRow(x0, y0, shares, t_in, pitch, fw, th, ..., dim=0, ghost_t=None, walk=None, retint=None, lift=None, narrow=None)"""

    def __init__(self, x0, y0, shares, t_in, dim=0.0, ghost_t=None, walk=None, retint=None, lift=None, narrow=None, **k):
        super().__init__(x0, y0, shares, t_in, **k)
        self.dim, self.ghost_t, self.walk, self.retint, self.lift, self.narrow = dim, ghost_t, walk, retint, lift, narrow

    def cues(self):
        out = super().cues()
        for ev in (self.lift, self.narrow, self.retint):
            if self.sfx and ev is not None and ev[0] > 0.1:
                out.append(("slide", ev[0], 0.3, {}))
        return out

    def tw(self, m, t):
        """tread m's width at t (narrow= applies after m0)"""
        w = self.fw(t)
        if self.narrow is not None and m > self.narrow[2] and t >= self.narrow[0]:
            w = w + (self.narrow[1] - w) * ease_out_cubic(ramp(t, self.narrow[0], 0.5))
        return w

    def draw(self, c, res, t):
        f = self.fade(t) * ramp(t, self.t_in, 0.3)
        if f <= 0:
            return
        sc = abs(c.getTotalMatrix().getScaleX()) + abs(c.getTotalMatrix().getSkewX())
        detail = self.th * sc > 26
        fw = self.fw(t)
        n = len(self.shares)
        nfl = int(math.ceil(n / self.per))
        for k in range(self.slots):
            R = skia.Rect.MakeXYWH(self.x0 + k * self.pitch, self.y0, fw, self.th * self.per)
            c.drawRect(R, paint(TERR_DK, 0.55 * f))
            for j in range(1, self.per):
                yy = self.y0 + j * self.th
                c.drawLine(R.left() + 3, yy, R.right() - 3, yy, paint(BRASS_DK, 0.55 * f, stroke=2.5))
            p = paint(BRASS, 0.75 * f, stroke=5); p.setPathEffect(skia.DashPathEffect.Make([16, 10], 0))
            c.drawRect(R, p)
        t0, dur = self.lay
        gh = ease_in_out(ramp(t, self.ghost_t, 0.5)) if self.ghost_t is not None else 0.0
        lift_n = int(round(self.lift[1])) if (self.lift is not None and t >= self.lift[0]) else 0
        lu = ease_in_out(ramp(t, self.lift[0], 0.7)) if lift_n else 0.0
        rt = ease_in_out(ramp(t, self.retint[0], 0.5)) if (self.retint is not None) else 0.0
        walked = 0
        if self.walk is not None and t >= self.walk[0]:
            walked = int(round(self.walk[1] * ease_in_out(ramp(t, self.walk[0], 0.6))))
        for k in range(nfl):
            tk = t0 + dur * (k / max(1, nfl - 1))
            u = ramp(t, tk, 0.18)
            if u <= 0:
                continue
            Fr = skia.Rect.MakeXYWH(self.x0 + k * self.pitch, self.y0, fw, self.th * min(self.per, n - k * self.per))
            if self.rail:
                kept = max(0, min(self.per, n - lift_n - k * self.per))
                for sx in (Fr.left() - 7, Fr.right() + 7):
                    hh = Fr.height() * u if kept > 0 or lu < 1 else 0
                    if kept < min(self.per, n - k * self.per):
                        hh = Fr.height() * u * (1 - lu) + self.th * kept * lu
                    if hh > 0.5:
                        c.drawRect(skia.Rect.MakeLTRB(sx - 3, Fr.top(), sx + 3, Fr.top() + hh), paint(TEAK, f * (1 - 0.6 * gh)))
            for j in range(self.per):
                m = k * self.per + j + 1
                if m > n:
                    break
                R0 = self.tread_rect(m, t)
                R = skia.Rect.MakeXYWH(R0.left(), R0.top(), self.tw(m, t), R0.height())
                s = self.shares[m - 1]
                if self.retint is not None and m > self.retint[2] and rt > 0 and m - 1 < len(self.retint[1]):
                    s = s + (self.retint[1][m - 1] - s) * rt
                if m > n - lift_n:                                    # lifted out: it rises and fades; a dashed outline stays
                    a2 = f * u * (1 - lu)
                    if a2 > 0.01:
                        draw_tread(c, R.makeOffset(0, -self.lift[2] * lu), a2, share=s, detail=detail)
                    p = paint(BRASS_LT, 0.9 * f * lu, stroke=3.5); p.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
                    c.drawRect(R0.makeInset(2, 2), p)
                    continue
                if self.narrow is not None and m > self.narrow[2] and t >= self.narrow[0]:
                    va = f * u * ramp(t, self.narrow[0], 0.3)
                    if R0.width() > R.width() + 1:
                        S = skia.Rect.MakeLTRB(R.right(), R0.top(), R0.right(), R0.bottom())
                        p = paint(BRASS_LT, 0.85 * va, stroke=2.5); p.setPathEffect(skia.DashPathEffect.Make([8, 6], 0))
                        c.drawRect(S.makeInset(1, 1), p)
                a = f * u * (1 - 0.70 * gh)
                draw_tread(c, R, a, share=s, detail=detail)
                if self.dim > 0:
                    c.drawRect(R, paint((10, 9, 9), a * self.dim))
                if walked and m <= walked:
                    c.drawRect(R, paint(ACC, a * 0.30))
                if gh > 0:
                    p = paint(BRASS_LT, 0.8 * f * gh, stroke=2.5); p.setPathEffect(skia.DashPathEffect.Make([8, 6], 0))
                    c.drawRect(R.makeInset(1.5, 1.5), p)


class OverTread(Item):
    """A tread that is ALL interest (red-oxide across its whole width: the EMI does not even cover the interest). From over_t
    the interest keeps going past the tread's right end: a dashed red-oxide overflow of over_w grows out with an arrow (the
    balance grows: it never ends). stop_t: a green stop bar drops at the tread's end and the overflow is cut off (the RBI's
    rule: no negative amortisation). (x0, y) = left edge, centre. OverTread(x0, y, w, h, t_in, over_t=None, over_w=300,
    stop_t=None, lit_t=None)"""
    z = 31

    def __init__(self, x0, y, w, h, t_in, over_t=None, over_w=300.0, stop_t=None, lit_t=None, t_out=None, sfx=True,
                 fill_t=None):
        super().__init__(t_in, t_out, None, sfx)
        self.x0, self.y, self.w, self.h, self.over_t, self.ow, self.stop_t, self.lit_t = x0, y, w, h, over_t, over_w, stop_t, lit_t
        self.fill_t = fill_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y - self.h - 200, self.w + self.ow + 500, self.h * 2 + 400)

    def cues(self):
        out = []
        if self.sfx and self.over_t is not None and self.over_t > 0.1:
            out.append(("slide", self.over_t, 0.4, {}))
        if self.sfx and self.stop_t is not None:
            out.append(("tick", self.stop_t, 0.3, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x0, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.45 * a, 30, 18)
        fill = ease_in_out(ramp(t, self.fill_t, 0.7)) if self.fill_t is not None else 1.0
        draw_tread(c, R, a, share=1.0 if fill > 0 else None, fill=fill, white=0.0,
                   lit=ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 0.0)
        st = ease_out_cubic(ramp(t, self.stop_t, 0.35)) if self.stop_t is not None else 0.0
        if self.over_t is not None and t >= self.over_t:
            u = ease_out_cubic(ramp(t, self.over_t, 0.8)) * (1 - st)
            if u > 0.01:
                O = skia.Rect.MakeXYWH(R.right() + 6, R.top() + self.h * 0.12, self.ow * u, self.h * 0.76)
                _fill_tex(c, O, int_tex(), 520.0, a * 0.55, off=(R.left(), R.top()))
                p = paint(INT_LT, 0.95 * a, stroke=6); p.setPathEffect(skia.DashPathEffect.Make([18, 12], 0))
                c.drawRect(O, p)
                hx, hy, hh = O.right() + 8, O.centerY(), self.h * 0.42
                tri = skia.Path(); tri.moveTo(hx + hh * 0.9, hy); tri.lineTo(hx, hy - hh * 0.6); tri.lineTo(hx, hy + hh * 0.6); tri.close()
                c.drawPath(tri, paint(INT_LT, 0.95 * a * u))
        if st > 0:
            bx = R.right() + 14
            c.drawRect(skia.Rect.MakeLTRB(bx, R.top() - 40 - 60 * (1 - st), bx + 22, R.bottom() + 40 - 60 * (1 - st)), paint(ACC, a * st))


class BalanceChart(Item):
    """Balance curves drawn on, left to right: series = [dict(pts=[(month, rupees)], t, dur, rgb, width, dash)] on axes with
    x from 0..xmax (world x0..x0+w) and y from 0..ymax (world base_y up to base_y - h). A drop in a series (two points with
    the same month: a part-prepayment) is drawn at once as the line reaches it. Axes and labels are separate items.
    BalanceChart(x0, base_y, w, h, xmax, ymax, series, t_in)"""
    z = 34

    def __init__(self, x0, base_y, w, h, xmax, ymax, series, t_in, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x0, self.base, self.w, self.h, self.xmax, self.ymax, self.series = x0, base_y, w, h, xmax, ymax, list(series)

    def X(self, m):
        return self.x0 + m / self.xmax * self.w

    def Y(self, v):
        return self.base - v / self.ymax * self.h

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 200, self.base - self.h - 200, self.w + 400, self.h + 400)

    def cues(self):
        return [("pencil", s["t"], 0.4, {}) for s in self.series if self.sfx and s["t"] > 0.1]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        for s in self.series:
            if t < s["t"]:
                continue
            u = ease_in_out(ramp(t, s["t"], s.get("dur", 0.8)))
            mmax = s["pts"][-1][0] * u
            path = skia.Path()
            first = True
            for (m, v) in s["pts"]:
                if m > mmax + 1e-9:
                    break
                if first:
                    path.moveTo(self.X(m), self.Y(v)); first = False
                else:
                    path.lineTo(self.X(m), self.Y(v))
            wd = s.get("width", 10)
            p = paint(s.get("rgb", FINK), a, stroke=wd); p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap)
            if s.get("dash"):
                p.setPathEffect(skia.DashPathEffect.Make(list(s["dash"]), 0))
            if s.get("glow"):
                c.drawPath(path, paint(s.get("rgb", FINK), 0.18 * a, stroke=wd * 2.6, blur=wd * 0.8))
            c.drawPath(path, p)


class Doorway(Item):
    """A flat's doorway on the landing, seen from above: a black granite threshold, a coir mat in front, a cream nameplate
    above (its name dim until lit_t, then lit, the threshold edged in the accent). (x, y) = the threshold's centre.
    Doorway(x, y, w, t_in, name, lit_t=None, size=70)"""
    z = 31

    def __init__(self, x, y, w, t_in, name, lit_t=None, size=70, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.name, self.lit_t, self.size = x, y, w, name, lit_t, size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - 500, self.w * 2, 900)

    def cues(self):
        return [("pop", self.lit_t, 0.3, {})] if (self.sfx and self.lit_t is not None and self.lit_t > 0.1) else []

    def texts_for_check(self, res, t=None):
        return [(self.name, self.size, "condb", (self.x, self.y - 150))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        w = self.w
        N = skia.Rect.MakeXYWH(self.x - w / 2, self.y - 250, w, 140)              # the nameplate (cream, on the wall line)
        drop(c, N, 0.35 * a, 18, 10)
        c.drawRect(N, paint(_mix((150, 142, 124), CARD, lit), a))
        c.drawRect(N, paint(BRASS, a, stroke=5))
        draw_text(c, res, self.name, self.x, self.y - 150, self.size, "condb", _mix((118, 110, 96), INK, lit), a, 0.03, "center")
        T = skia.Rect.MakeXYWH(self.x - w / 2, self.y - 90, w, 110)                # the granite threshold
        drop(c, T, 0.4 * a, 20, 12)
        _fill_tex(c, T, granite_tex(), 520.0, a)
        c.drawRect(T, paint((60, 60, 64), a, stroke=3))
        M = skia.Rect.MakeXYWH(self.x - w * 0.34, self.y + 40, w * 0.68, 150)      # the coir mat
        c.drawRect(M, paint(COIR, a * 0.95))
        for k in range(1, 12):
            xx = M.left() + M.width() * k / 12
            c.drawLine(xx, M.top() + 8, xx, M.bottom() - 8, paint((118, 84, 44), a * 0.5, stroke=3))
        c.drawRect(M, paint((110, 78, 40), a, stroke=4))
        if lit > 0 and self.lit_t is not None:
            c.drawRect(T.makeOutset(10, 10), paint(ACC, 0.95 * a * lit, stroke=9))


class FormCard(Item):
    """A generic drawn statement (paper): a title, then rows of a real label (left) and a grey bar where the value goes (no
    filler figures; a row given as (text, False) has no bar: a label's second line); hi=(row, t) lays a pale green band on a row. (x, y) = centre. FormCard(x, y, w, h, t_in, title, rows,
    hi=None, size=66)"""
    z = 39

    def __init__(self, x, y, w, h, t_in, title, rows, hi=None, size=66, title_size=72, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.title, self.hi = x, y, w, h, title, hi
        self.rows = [r_ if isinstance(r_, str) else r_[0] for r_ in rows]          # a row: text, or (text, bar?)
        self.bars = [True if isinstance(r_, str) else bool(r_[1]) for r_ in rows]
        self.size, self.ts = size, title_size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pencil", self.hi[1], 0.3, {})] if (self.sfx and self.hi and self.hi[1] > 0.1) else []

    def _rows(self):
        top = self.y - self.h / 2
        y0 = top + 70 + self.ts * 1.6
        step = (self.h - (y0 - top) - 40) / max(1, len(self.rows))
        return [(s, y0 + k * step + self.size * 0.35) for k, s in enumerate(self.rows)], step

    def texts_for_check(self, res, t=None):
        top = self.y - self.h / 2
        out = [(self.title, self.ts, "condb", (self.x, top + 60 + self.ts))]
        rows, _s = self._rows()
        lx = self.x - self.w / 2 + 70
        for s, yy in rows:
            w = kit.text_width(res, s, self.size, "condb", 0.02)
            out.append((s, self.size, "condb", (lx + w / 2, yy)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.34 * a, 36, 20)
        c.drawRect(R, paint(PAPER, a))
        c.drawRect(R.makeInset(24, 24), paint((200, 190, 170), 0.6 * a, stroke=3))
        top = R.top()
        draw_text(c, res, self.title, self.x, top + 60 + self.ts, self.ts, "condb", MUTE, a, 0.06, "center")
        c.drawLine(R.left() + 60, top + 70 + self.ts * 1.25, R.right() - 60, top + 70 + self.ts * 1.25, paint((190, 180, 160), a, stroke=3))
        rows, step = self._rows()
        lx = R.left() + 70
        for k, (s, yy) in enumerate(rows):
            if self.hi and self.hi[0] == k:
                u = ease_out_cubic(ramp(t, self.hi[1], 0.5))
                if u > 0:
                    c.drawRect(skia.Rect.MakeLTRB(R.left() + 40, yy - self.size * 0.95, R.left() + 40 + (self.w - 80) * u,
                                                  yy + self.size * 0.35), paint(HILITE, 0.95 * a))
            draw_text(c, res, s, lx, yy, self.size, "condb", INK, a, 0.02, "left")
            if not self.bars[k]:
                continue
            wl = kit.text_width(res, s, self.size, "condb", 0.02) if res is not None else 0
            bx0 = max(lx + wl + 40, R.right() - 420)
            if bx0 < R.right() - 150:
                c.drawRect(skia.Rect.MakeLTRB(bx0, yy - self.size * 0.55, R.right() - 70, yy - self.size * 0.15), paint((196, 190, 178), a))


class Dabba(Item):
    """A round steel tin seen from above (a household's emergency money): rim, lid, knob; lit_t edges it in the accent.
    Dabba(x, y, r, t_in, lit_t=None)"""
    z = 31

    def __init__(self, x, y, r, t_in, lit_t=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.r, self.lit_t = x, y, r, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r - 200, self.y - self.r - 200, 2 * self.r + 400, 2 * self.r + 400)

    def cues(self):
        return [("pop", self.lit_t, 0.3, {})] if (self.sfx and self.lit_t is not None and self.lit_t > 0.1) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        r = self.r
        c.drawCircle(self.x + r * 0.08, self.y + r * 0.12, r * 1.02, paint((0, 0, 0), 0.40 * a, blur=r * 0.10))
        c.drawCircle(self.x, self.y, r, paint(STEEL, a))
        c.drawCircle(self.x, self.y, r, _rgrad(self.x - r * 0.35, self.y - r * 0.35, r * 1.5,
                                              [(255, 255, 255, 0.55), (120, 124, 130, 0.0)], None, a))
        c.drawCircle(self.x, self.y, r * 0.86, paint((130, 134, 140), a, stroke=5))
        c.drawCircle(self.x, self.y, r * 0.70, paint((205, 208, 212), 0.7 * a, stroke=3))
        c.drawCircle(self.x, self.y, r * 0.16, paint((150, 154, 160), a))
        c.drawCircle(self.x, self.y, r * 0.16, paint((96, 100, 106), a, stroke=4))
        if self.lit_t is not None:
            v = ramp(t, self.lit_t, 0.3)
            if v > 0:
                c.drawCircle(self.x, self.y, r + 18, paint(ACC, 0.95 * a * v, stroke=10))


class ChipBlock(TreadPiece):
    """A block of marble chips (kind 'prin' white: money that repays the loan; 'int' red-oxide; 'neutral' grey) with a brass
    edge that slides along keys [(t, x, y)] like a TreadPiece; label drawn on it in ink (ink on white). ChipBlock(keys, w, h,
    t_in, kind='prin', label=None, size=70, lit_t=None)"""
    z = 36

    def __init__(self, keys, w, h, t_in, kind="prin", label=None, size=70, lit_t=None, font="fig", **k):
        super().__init__(keys, w, h, t_in, lit_t=lit_t, label=label, size=size, **k)
        self.kind, self.font = kind, font

    def texts_for_check(self, res, t=None):
        if not self.label:
            return []
        x, y = self.pos(t if t is not None else 1e9)
        return [(self.label, self.size, self.font, (x, y + self.size * 0.35))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y = self.pos(t)
        lift = 0.0
        for (tk, _x, _y) in self.keys[1:]:
            lift = max(lift, math.sin(math.pi * ramp(t, tk, self.dur)))
        R = skia.Rect.MakeXYWH(x - self.w / 2, y - self.h / 2, self.w, self.h)
        drop(c, R, (0.45 + 0.25 * lift) * a, 30 + 40 * lift, 18 + 10 * lift)
        tex = {"prin": prin_tex(), "int": int_tex()}.get(self.kind, tread_tex())
        _fill_tex(c, R, tex, 520.0, a, off=(R.left(), R.top()))
        if self.kind == "neutral":
            c.drawRect(R, paint((20, 18, 16), 0.38 * a))
        c.drawRect(R, paint(BRASS, a, stroke=8))
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 0.0
        if lit > 0:
            c.drawRect(R.makeOutset(8, 8), paint(ACC, a * lit, stroke=9))
        if self.label and res is not None:
            draw_text(c, res, self.label, x, y + self.size * 0.35, self.size, self.font, INK, a, 0.03, "center")


# ====================================================================== stage 4 (chapter VI and the finale): new items
# GrowStair, CellSquare, KfsForm, CapNiche, HInlayBar, GranitePlate, LeverIcon (listed in the module docstring).

class GrowStair(StairRow):
    """StairRow with the stage-4 changes (all optional): add=(t, n): n more treads after the last (n may be fractional: the
    last one part-sized), each two-tone at its share from more_shares (the keep-the-EMI stair: 39 more EMIs), edged green;
    widen=(t, fw2, m0): the treads after m0 widen to fw2 (a raised EMI, to scale), their added part washed green.
    GrowStair(x0, y0, shares, t_in, more_shares=None, add=None, widen=None, **StairRow_kwargs)"""

    def __init__(self, x0, y0, shares, t_in, more_shares=None, add=None, widen=None, **k):
        super().__init__(x0, y0, shares, t_in, **k)
        self.more, self.grow, self.widen = list(more_shares or []), add, widen
        self.add_ = add                                              # nflights() / bounds() count the added treads

    def cues(self):
        out = super().cues()
        if self.sfx and self.widen is not None and self.widen[0] > 0.1:
            out.append(("slide", self.widen[0], 0.3, {}))
        return out

    def draw(self, c, res, t):
        super().draw(c, res, t)
        f = self.fade(t) * ramp(t, self.t_in, 0.3)
        if f <= 0:
            return
        sc = abs(c.getTotalMatrix().getScaleX()) + abs(c.getTotalMatrix().getSkewX())
        detail = self.th * sc > 26
        n = len(self.shares)
        if self.widen is not None and t >= self.widen[0]:
            tw, fw2, m0 = self.widen
            u = ease_out_cubic(ramp(t, tw, 0.45))
            for m in range(m0 + 1, n + 1):
                R0 = self.tread_rect(m, t)
                w = R0.width() + (fw2 - R0.width()) * u
                if w <= R0.width() + 0.2:
                    continue
                G = skia.Rect.MakeLTRB(R0.right(), R0.top(), R0.left() + w, R0.bottom())
                draw_tread(c, skia.Rect.MakeXYWH(R0.left(), R0.top(), w, R0.height()), f,
                           share=(self.retint[1][m - 1] if self.retint is not None and m > self.retint[2] else self.shares[m - 1]),
                           detail=detail)
                c.drawRect(G, paint(ACC, 0.95 * f * u))
        if self.grow is not None and t >= self.grow[0]:
            ta, na = self.grow
            whole = int(math.floor(na))
            frac = na - whole
            cnt = whole + (1 if frac > 0.01 else 0)
            for i in range(cnt):
                m = n + i + 1
                u = ramp(t, ta + 0.02 * i, 0.15)
                if u <= 0:
                    continue
                R = self.tread_rect(m, t)
                if i == whole:
                    R = skia.Rect.MakeXYWH(R.left(), R.top(), R.width() * frac, R.height())
                s = self.more[m - 1] if m - 1 < len(self.more) else None
                draw_tread(c, R, f * u, share=s, detail=detail)
                c.drawRect(R.makeInset(1.5, 1.5), paint(ACC, 0.95 * f * u, stroke=3.5))


class CellSquare(Item):
    """A square of cols x rows terrazzo cells (100 = a whole; brass joints), laid out grey from t_in; lit=(t, n): from t the
    first n cells (row by row from the top) wash in the accent in a quick wave, edged green; ring_t draws a green frame
    round the lit cells. (x0, y0) = top left. CellSquare(x0, y0, cols, rows, cell, t_in, gap=10, lit=None, ring_t=None)"""
    z = 29

    def __init__(self, x0, y0, cols, rows, cell, t_in, gap=10.0, lit=None, ring_t=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x0, self.y0, self.cols, self.rows, self.cell, self.gap, self.lit, self.ring_t = x0, y0, cols, rows, cell, gap, lit, ring_t

    def W(self):
        return self.cols * (self.cell + self.gap) - self.gap

    def cell_rect(self, i):
        r, k = divmod(i, self.cols)
        return skia.Rect.MakeXYWH(self.x0 + k * (self.cell + self.gap), self.y0 + r * (self.cell + self.gap), self.cell, self.cell)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y0 - 200, self.W() + 400, self.rows * (self.cell + self.gap) + 400)

    def cues(self):
        return [("tick", self.lit[0], 0.25, {})] if (self.sfx and self.lit and self.lit[0] > 0.1) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        Fr = skia.Rect.MakeXYWH(self.x0, self.y0, self.W(), self.rows * (self.cell + self.gap) - self.gap).makeOutset(self.gap + 6, self.gap + 6)
        drop(c, Fr, 0.40 * a, 26, 16)
        c.drawRect(Fr, paint(BRASS_DK, 0.85 * a))
        n_lit, tl = (self.lit[1], self.lit[0]) if self.lit is not None else (0, None)
        for i in range(self.cols * self.rows):
            R = self.cell_rect(i)
            _fill_tex(c, R, tread_tex(), 520.0, a)
            c.drawRect(R, paint((20, 18, 16), 0.42 * a))
            if i < n_lit and t >= tl:
                u = ramp(t, tl + 0.025 * i, 0.25)
                if u > 0:
                    c.drawRect(R, paint(ACC_LT, 0.62 * a * u))
                    c.drawRect(R.makeInset(4, 4), paint(ACC, 0.95 * a * u, stroke=7))
            c.drawRect(R, paint(BRASS, 0.85 * a, stroke=3))
        if self.ring_t is not None and n_lit:
            v = ease_out_cubic(ramp(t, self.ring_t, 0.4))
            if v > 0:
                full, part = divmod(n_lit, self.cols)
                p = skia.Path()
                x0, y0, s = self.x0 - self.gap, self.y0 - self.gap, self.cell + self.gap
                p.moveTo(x0, y0); p.lineTo(x0 + self.cols * s, y0); p.lineTo(x0 + self.cols * s, y0 + full * s)
                p.lineTo(x0 + part * s, y0 + full * s); p.lineTo(x0 + part * s, y0 + (full + 1) * s)
                p.lineTo(x0, y0 + (full + 1) * s); p.close()
                pp = paint(ACC, 0.95 * a * v, stroke=12); pp.setStrokeJoin(skia.Paint.kRound_Join)
                c.drawPath(p, pp)


class KfsForm(Item):
    """A generic drawn Key Facts Statement (paper, RECREATION): a title and a sub, grey rows where a form's other lines go (no
    filler words), real rows (the RBI template's own words, Tiro serif) each with a value box; values=[(row, text, t)] lands a
    value in its box at t (a figure never shows before its word); hi=(row, t) lays a pale green band under a real row (and
    the next, if it continues). (x, y) = centre. rows = [(text or None, has_box)]: None = a grey row.
    KfsForm(x, y, w, h, t_in, title, sub, rows, values=(), hi=None, size=64, footer=RECREATION)"""
    z = 39

    def __init__(self, x, y, w, h, t_in, title, sub, rows, values=(), hi=None, size=64, footer="RECREATION", t_out=None,
                 sfx=True, title_size=110, box_w=420):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.title, self.sub, self.rows = x, y, w, h, title, sub, list(rows)
        self.values, self.hi, self.size, self.footer, self.ts, self.bw = list(values), hi, size, footer, title_size, box_w

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pencil", self.hi[1], 0.3, {})] if (self.sfx and self.hi and self.hi[1] > 0.1) else []

    def _layout(self):
        top = self.y - self.h / 2
        y0 = top + 80 + self.ts * 0.75 + 120
        foot = 95 if self.footer else 40
        step = (self.h - (y0 - top) - foot) / max(1, len(self.rows))
        return [(y0 + k * step + self.size * 0.7, step) for k in range(len(self.rows))]

    def box_rect(self, k):
        yb, step = self._layout()[k]
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        return skia.Rect.MakeLTRB(R.right() - 60 - self.bw, yb - self.size * 1.05, R.right() - 60, yb + self.size * 0.35)

    def texts_for_check(self, res, t=None):
        top = self.y - self.h / 2
        lx = self.x - self.w / 2 + 70
        out = [(self.title, self.ts, "head", (lx + kit.text_width(res, self.title, self.ts, "head", 0.02) / 2, top + 80 + self.ts * 0.75)),
               (self.sub, 64, "condb", (self.x + self.w / 2 - 70 - kit.text_width(res, self.sub, 64, "condb", 0.04) / 2,
                                        top + 80 + self.ts * 0.75))]
        for (s, _b), (yb, _st) in zip(self.rows, self._layout()):
            if s:
                out.append((s, self.size, "serif", (lx + kit.text_width(res, s, self.size, "serif", 0.0) / 2, yb)))
        if self.footer:
            out.append((self.footer, 64, "condb", (self.x, self.y + self.h / 2 - 45)))
        tt = t if t is not None else 1e9
        for (k, s, tv) in self.values:
            if tt >= tv:
                B = self.box_rect(k)
                out.append((s, self.size * 1.15, "fig", (B.centerX(), B.bottom() - self.size * 0.35)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.34 * a, 36, 20)
        c.drawRect(R, paint(PAPER, a))
        c.drawRect(R.makeInset(24, 24), paint((200, 190, 170), 0.6 * a, stroke=3))
        top = R.top()
        lx = R.left() + 70
        yt = top + 80 + self.ts * 0.75
        draw_text(c, res, self.title, lx, yt, self.ts, "head", INK, a, 0.02, "left")
        draw_text(c, res, self.sub, R.right() - 70, yt, 64, "condb", MUTE, a, 0.04, "right")
        c.drawLine(R.left() + 60, yt + 50, R.right() - 60, yt + 50, paint((190, 180, 160), a, stroke=4))
        lay = self._layout()
        if self.hi is not None:
            k0, th = self.hi
            u = ease_out_cubic(ramp(t, th, 0.5))
            if u > 0:
                k1 = k0 + 1 if (k0 + 1 < len(self.rows) and self.rows[k0 + 1][0] and not self.rows[k0][1]) else k0
                y_a, y_b = lay[k0][0] - self.size * 0.95, lay[k1][0] + self.size * 0.40
                c.drawRect(skia.Rect.MakeLTRB(R.left() + 40, y_a, R.left() + 40 + (self.w - 80) * u, y_b), paint(HILITE, 0.95 * a))
        for k, ((s, box), (yb, step)) in enumerate(zip(self.rows, lay)):
            if s:
                draw_text(c, res, s, lx, yb, self.size, "serif", INK, a, 0.0, "left")
            else:
                c.drawRect(skia.Rect.MakeLTRB(lx, yb - self.size * 0.55, lx + self.w * 0.42, yb - self.size * 0.15), paint((196, 190, 178), a))
            if box or not s:
                B = self.box_rect(k)
                c.drawRect(B, paint((236, 230, 216), a))
                c.drawRect(B, paint((170, 160, 140), a, stroke=3))
                if not s:
                    c.drawRect(B.makeInset(30, B.height() * 0.32), paint((196, 190, 178), a))
        for (k, s, tv) in self.values:
            v = ramp(t, tv, 0.12)
            if v > 0:
                B = self.box_rect(k)
                draw_text(c, res, s, B.centerX(), B.bottom() - self.size * 0.35, self.size * 1.15, "fig", INK, a * v, 0.0, "center")
        if self.footer:
            draw_text(c, res, self.footer, self.x, R.bottom() - 45, 64, "condb", ACC_DK, a, 0.08, "center")


class CapNiche(Item):
    """A limit drawn as a recessed niche in the terrazzo with a brass frame (w x h above its base line): what fits inside is
    allowed, nothing above its top. dashed=True: an empty dashed outline (a limit that does not apply); strike_t draws a green
    strike across it; lit_t edges it in the accent. (x0, base_y) = bottom left. CapNiche(x0, base_y, w, h, t_in, lit_t=None,
    dashed=False, strike_t=None)"""
    z = 28

    def __init__(self, x0, base_y, w, h, t_in, lit_t=None, dashed=False, strike_t=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x0, self.base, self.w, self.h, self.lit_t, self.dashed, self.strike_t = x0, base_y, w, h, lit_t, dashed, strike_t

    def rect(self):
        return skia.Rect.MakeLTRB(self.x0, self.base - self.h, self.x0 + self.w, self.base)

    def bounds(self, res):
        return self.rect().makeOutset(200, 200)

    def cues(self):
        out = []
        if self.sfx and self.lit_t is not None and self.lit_t > 0.1:
            out.append(("tick", self.lit_t, 0.25, {}))
        if self.sfx and self.strike_t is not None:
            out.append(("pencil", self.strike_t, 0.3, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = self.rect()
        if self.dashed:
            c.drawRect(R, paint(TERR_DK, 0.45 * a))
            p = paint(BRASS_LT, 0.85 * a, stroke=7); p.setPathEffect(skia.DashPathEffect.Make([24, 16], 0))
            c.drawRect(R.makeInset(3, 3), p)
        else:
            c.drawRect(R, paint((16, 15, 14), 0.78 * a))                                   # the recess: dark
            c.drawRect(skia.Rect.MakeLTRB(R.left(), R.top(), R.right(), R.top() + 26),
                       _vgrad(R.left(), R.top(), R.left(), R.top() + 26, [(0, 0, 0, 0.6), (0, 0, 0, 0.0)], None, a))
            c.drawRect(R.makeOutset(8, 8), paint(BRASS, a, stroke=16))
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 0.0
        if lit > 0:
            c.drawRect(R.makeOutset(24, 24), paint(ACC, 0.95 * a * lit, stroke=9))
        if self.strike_t is not None:
            u = ease_out_cubic(ramp(t, self.strike_t, 0.35))
            if u > 0:
                pp = paint(ACC, 0.95 * a, stroke=14); pp.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawLine(R.left() - 20, R.bottom() + 20, R.left() - 20 + (R.width() + 40) * u, R.bottom() + 20 - (R.height() + 40) * u, pp)


class HInlayBar(Item):
    """A HORIZONTAL bar inlaid in the floor on one rupee scale: segments [(w, kind)] laid left to right from x0 ('prin' white
    chips, 'int' red-oxide, 'neutral' grey), brass-edged; grow=(t0, dur): the bar grows from x0 to its full length (a picture
    of the amount; its figure is a separate Land); ghost=True: a dashed brass outline only. (x0, y) = left end, centre line.
    HInlayBar(x0, y, h, segs, t_in, grow=None, ghost=False, lit_t=None)"""
    z = 30

    def __init__(self, x0, y, h, segs, t_in, grow=None, ghost=False, lit_t=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x0, self.y, self.h, self.segs, self.grow, self.ghost, self.lit_t = x0, y, h, list(segs), grow, ghost, lit_t

    def length(self):
        return sum(w for w, _k in self.segs)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y - self.h - 200, self.length() + 400, self.h * 2 + 400)

    def cues(self):
        return [("slide", self.grow[0], 0.3, {})] if (self.sfx and self.grow and self.grow[0] > 0.1) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        L = self.length()
        u = ease_out_cubic(ramp(t, self.grow[0], self.grow[1])) if self.grow else 1.0
        if u <= 0:
            return
        shown = L * u
        top = self.y - self.h / 2
        if self.ghost:
            p = paint(BRASS_LT, 0.9 * a, stroke=max(4.0, self.h * 0.08)); p.setPathEffect(skia.DashPathEffect.Make([self.h * 0.3, self.h * 0.2], 0))
            c.drawRect(skia.Rect.MakeXYWH(self.x0, top, shown, self.h), p)
            return
        drop(c, skia.Rect.MakeXYWH(self.x0, top, shown, self.h), 0.40 * a, max(12.0, self.h * 0.25), max(8.0, self.h * 0.15))
        x = self.x0
        for w, kind in self.segs:
            wv = min(w, max(0.0, self.x0 + shown - x))
            if wv <= 0:
                break
            R = skia.Rect.MakeXYWH(x, top, wv, self.h)
            tex = {"prin": prin_tex(), "int": int_tex()}.get(kind, tread_tex())
            _fill_tex(c, R, tex, max(520.0, self.h * 5), a, off=(self.x0, top))
            if kind == "neutral":
                c.drawRect(R, paint((20, 18, 16), 0.38 * a))
            x += w
        c.drawRect(skia.Rect.MakeXYWH(self.x0, top, shown, self.h), paint(BRASS, a, stroke=max(4.0, self.h * 0.07)))
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 0.0
        if lit > 0:
            c.drawRect(skia.Rect.MakeXYWH(self.x0, top, shown, self.h).makeOutset(self.h * 0.12, self.h * 0.12),
                       paint(ACC, 0.95 * a * lit, stroke=max(5.0, self.h * 0.08)))


class GranitePlate(Item):
    """A small black granite plate in a brass frame laid in the floor (dated labels sit on it as separate type items).
    (x, y) = centre. GranitePlate(x, y, w, h, t_in, lit_t=None)"""
    z = 27

    def __init__(self, x, y, w, h, t_in, lit_t=None, t_out=None, sfx=False):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.lit_t = x, y, w, h, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.45 * a, 24, 14)
        c.save(); c.clipRect(R)
        _fill_tex(c, R, granite_tex(), 900.0, a, off=(R.left(), R.top()))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.07), (0, 0, 0, 0.0), (0, 0, 0, 0.2)], None, a))
        c.restore()
        c.drawRect(R, paint(BRASS, a, stroke=10))
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 0.0
        if lit > 0:
            c.drawRect(R.makeOutset(16, 16), paint(ACC, 0.9 * a * lit, stroke=7))


class LeverIcon(Item):
    """(the finale) one of the three levers as a small drawn object, dim until lit_t, then lit in the accent: 'rate' a rate
    that steps up (two levels, the jump drawn at once), 'tenure' a flight of treads with one more added (green), 'early' a run
    of treads with the last ones lifted out (dashed outlines stay). (x, y) = centre, s = its size (world px).
    LeverIcon(kind, x, y, s, t_in, lit_t)"""
    z = 96

    def __init__(self, kind, x, y, s, t_in, lit_t, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.kind, self.x, self.y, self.s, self.lit_t = kind, x, y, s, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s * 1.5, self.y - self.s * 1.5, self.s * 3, self.s * 3)

    def cues(self):
        return [("tick", self.lit_t, 0.3, {})] if (self.sfx and self.lit_t > 0.1) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3)
        s, x, y = self.s, self.x, self.y
        dim = _mix((92, 88, 82), FINK, v)
        acc = _mix((92, 88, 82), ACC, v)
        if self.kind == "rate":
            wd = s * 0.11
            p = paint(acc, a, stroke=wd); p.setStrokeCap(skia.Paint.kButt_Cap)
            c.drawLine(x - s * 0.55, y + s * 0.25, x, y + s * 0.25, paint(dim, a, stroke=wd))
            c.drawLine(x, y + s * 0.25, x, y - s * 0.20, p)
            c.drawLine(x, y - s * 0.20, x + s * 0.55, y - s * 0.20, p)
        else:
            n, tw, th = 5, s * 0.95, s * 0.17
            x0, y0 = x - tw / 2, y - n * th / 2
            for j in range(n):
                R = skia.Rect.MakeXYWH(x0, y0 + j * th, tw, th * 0.86)
                if self.kind == "early" and j >= n - 2:
                    lift = s * 0.35 * ease_out_cubic(v)
                    pd = paint(BRASS_LT, 0.9 * a, stroke=max(3.0, s * 0.025)); pd.setPathEffect(skia.DashPathEffect.Make([s * 0.06, s * 0.04], 0))
                    c.drawRect(R, pd)
                    draw_tread(c, R.makeOffset(-s * 0.15 * ease_out_cubic(v), -lift), a * (1 - 0.35 * v), share=0.55, detail=False)
                    continue
                draw_tread(c, R, a, share=0.75 - 0.1 * j, detail=False)
            if self.kind == "tenure":
                R = skia.Rect.MakeXYWH(x0, y0 + n * th, tw, th * 0.86 * ease_out_cubic(v))
                if v > 0:
                    draw_tread(c, R, a, share=0.3, detail=False)
                    c.drawRect(R, paint(ACC, 0.95 * a * v, stroke=max(3.0, s * 0.03)))


class AnswerFile(TiedFile):
    """(6B) A TiedFile whose answer is written on its inner page: on open_t the tape slides off, the cover lifts away and
    fades out completely (it never lingers over its neighbours), and the page shows a green tick and the answer lines in ink.
    AnswerFile(x, y, w, h, t_in, letter, lines, answer=(), lit_t=None, open_t=None, size=64, answer_size=60)"""

    def __init__(self, x, y, w, h, t_in, letter, lines=(), answer=(), answer_size=60, **k):
        super().__init__(x, y, w, h, t_in, letter, lines, **k)
        self.answer, self.asize = list(answer), answer_size

    def texts_for_check(self, res, t=None):
        tt = 1e9 if t is None else t
        if self.open_t is not None and tt >= self.open_t + 0.6:
            out = []
            for k, s in enumerate(self.answer):
                w = kit.text_width(res, s, self.asize, "condb", 0.02)
                out.append((s, self.asize, "condb", (self.x - self.w * 0.22 + w / 2, self.y - self.h * 0.12 + k * self.asize * 1.35)))
            return out
        return super().texts_for_check(res, t)

    def draw(self, c, res, t):
        op = ease_in_out(ramp(t, self.open_t + 0.25, 0.5)) if self.open_t is not None else 0.0
        if op <= 0:
            return super().draw(c, res, t)
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        drop(c, R, 0.45 * a, 30, 18)
        c.drawRect(R.makeInset(20, 20), paint(PAPER, a))
        tk = skia.Path(); tk.moveTo(-self.w * 0.42, -self.h * 0.02); tk.lineTo(-self.w * 0.36, self.h * 0.14); tk.lineTo(-self.w * 0.27, -self.h * 0.18)
        pp = paint(ACC_DK, a * op, stroke=self.h * 0.06); pp.setStrokeCap(skia.Paint.kRound_Cap); pp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(tk, pp)
        for k, s in enumerate(self.answer):
            draw_text(c, res, s, -self.w * 0.22, -self.h * 0.12 + k * self.asize * 1.35, self.asize, "condb", INK, a * op, 0.02, "left")
        if op < 1:                                          # the cover lifts away and fades out
            c.save(); c.translate(0, -self.h * 0.6 * op); c.rotate(-6 * op)
            ca = a * (1 - op)
            c.drawRect(R, paint((206, 176, 122), ca))
            c.drawRect(R.makeInset(16, 16), paint((150, 120, 70), 0.5 * ca, stroke=4))
            draw_text(c, res, self.letter, R.left() + self.w * 0.11, self.h * 0.16, self.h * 0.42, "fig", (110, 80, 40), 0.85 * ca, 0.0, "center")
            c.restore()
        c.restore()
