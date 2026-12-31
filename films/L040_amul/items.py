"""L040_amul: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE OTLA AT DAWN. A Gujarati village milk society's collection yard seen from STRAIGHT ABOVE at first light:
six long raised OTLA platforms of hand-smoothed lipan (clay-and-dung plaster: warm brown, the swirl of the hand that smoothed
it, hairline cracks) edged with a lime-washed border, one platform per chapter (rows go DOWN; odd rows run left -> right,
even rows right -> left); between the platforms a dark CART TRACK of packed earth with two wheel ruts (under the burned
captions at the station zoom); between the stations on the clay: generic aluminium milk cans set upside down to dry, a brass
lota and tumbler on a folded cloth, a coil of jute rope, a wooden hand-cart; at each row's end a painted INDIGO TIN SIGNBOARD
(J boards: the chapter's numeral, title and sub in lime white; the numeral is repainted NEEL as its chapter starts) and a
black SLATE (U slates: the payoff chalked as the chapter ends); a low dawn sun from the east (the upper LEFT) throws long
soft shadows to the right, and NEEM-LEAF shadows drift slowly over the clay. Nothing on the board is a logo, a mascot, an
ad or a brand livery; every can is generic.
THE UNIT: ONE CAN = 250 LITRES (the whole day of June 1948); ONE POOL = 10,000 CANS (an Olympic pool, 50 x 25 x 2 m =
25 lakh litres). The hook pulls back at TRUE SCALE (area at a pool's 2 m depth: one can's 250 litres = a 0.354 m square)
from one can through x10 steps to 12.4 pools.
Stations are built from PHYSICAL OBJECTS THAT MOVE AND CHANGE (cans that arrive in waves, a sealed can whose wire is cut
when its question is answered, a milk route whose flow stops in the strike, day chits that flip, a rubber stamp, milk that
spills); cream paper CHITS (a society's receipt slips, held down by a pebble) carry labels and sources only; type
LIME-PAINTED on the clay carries headings and hero figures; typed RECREATION cards (Rasa serif) quote only real words.
ONE accent: NEEL (the light indigo-blue of a lime-and-indigo wall wash): the key figure, the mark, the repainted numeral.
Aluminium, brass, indigo tin and slate are materials, never meaning; milk white is milk.

Fonts (fonts/<role>.ttf, see fonts/LICENSES.txt; all SIL OFL 1.1): fig = Baloo Bhai 2 ExtraBold (hero figures; caps 0.61;
₹ ≈ × · – → ½ ⅓), head = Baloo Bhai 2 Bold (headings, boards, the question), cond / condb / label = Hind Vadodara SemiBold /
Bold / Bold (labels, notes, chits; caps 0.67; ₹ ≈ × · – ½; NO → ⅓), labelm = Hind Vadodara Medium, serif / serifb = Rasa
Medium / Bold (RECREATION cards; caps 0.58).

Written for L040 (stage 1):
    clay_tex / track_tex / slate_tex / tin_tex / brush_tex / leaf_tex   periodic textures (numpy + an offscreen skia
                  surface, built once a process; tiled with drawImageRect, never a shader)
    OtlaBoard     the whole world (otla platforms, lime borders, cart tracks, props between the stations, the J signboards and
                  U slates, station marks, the legend); far away one cached image; base(c, res, rect, t) redraws it
    DawnLight     the low sun: a warm wash from the left and neem-leaf shadows drifting slowly over the clay
    draw_can      a GENERIC aluminium milk can seen from above (lid on / off with milk / upside down); tiny cans simplify
    CanGrid       n cans in a grid on the unit (1 can = 250 L): keys [(t, n)] add cans in a quick wave (never a number in
                  between: the figure is a separate Land)
    CanZoom       the hook: a true-scale pull-back from ONE can through x10 steps (10, 100, 1,000 cans, 10,000 = one pool)
                  to 12.4 Olympic pools of milk (keys [(t, s)] = world px per metre); speck_xy(t) = where the 1948 can is
    SealedCan     a can with a wire seal and a tag letter (an OPEN QUESTION); open_t cuts the wire and slides the lid off
    Chit          a cream receipt chit held down by a pebble: title pale from arrival, subs lit on their word ((x, y) = LEFT-CENTRE)
    Paint         type lime-painted on the clay (kit.Txt + a dry-brush mask): ghost until lit_t (ghost=True) or hidden
    LitTxt        kit Txt drawn dim until lit_t
    RecCard       a typed RECREATION card (Rasa) quoting only real words; hi = [(line, t)] marker bands
    HandPrints    lime-white hand prints pressed onto the clay one by one (many hands, no hero)
    Buffalo       a water buffalo seen from above (generic, dark), lit_t brightens its rim light
    TestBottle / Spanner / AidCrate   small objects that stand for the milk testers, the engineers and the donors
    MilkRoute     a dashed lime route that draws on, milk drops flowing along it; stop_t freezes the flow (the strike)
    Pin           a map pin (a brass-headed nail) with its label painted beside it
    Barrier       a bamboo pole that drops across a route (the strike)
    DayChits      n small day chits in a row that flip to the dark side in a wave on a key (the 15-day strike)
    RubberStamp   a stamp pressed onto the clay / a chit with a small shake (REGISTERED)
    Spill         milk spilling from a can into a spreading puddle (too much milk)
    TinSign       a small painted indigo tin sign on the clay (a village society's board)
    Disclaimer    the honesty line fixed in the FRAME (top right): unused in stage 1
Copied from L039 / L038 (recoloured): Rule, Arrow, Bracket, Ring, Ping, wrap_words, BoardBand, Veil, Flash, PayoffSlate (the
    U slate's chalked payoff; was PayoffPlate), NumeralLit (the J numeral repainted neel), type_fade.
Added in stage 2 (chapters II-III; at the END of this file):
    Shed          a generic building from above (ILLUSTRATION): Mangalore-tile or tin roof, annex, smoking chimney, dock, yard
    Sack / ButterBlock   a generic jute sack (powder) / a block of butter in plain paper; pop in at t_in
    FreshCan      an open can of milk that sours from spoil_t
    DryerSketch   a generic spray-dryer sketched on a cream sheet (labels from a dict); run_t starts the mist and the powder
    OpenCrate     a wooden crate whose lid slides off at open_t ('cans' / 'gear' / 'papers' inside)
    PlantPlan     a plant plan painted on in lime lines (ILLUSTRATION); ghost_t lays it out faintly (dashed) before
    CanPile       a pile of cans that empties can by can into a target (drain_t); back=True sets each down upside down again
    DryerTop      a generic spray-dryer chamber from above (hopper, chute); mist swirls from run_t; dim_t dims it
    Passbook      a member's passbook that opens at open_t (title on the cover; label / entry / round stamp on the page)
    draw_coin / CoinRow / CoinRoute   brass coins; a row popping in; a MilkRoute whose drops are coins (money flowing back)
    BallotBox / SlipFly   a tin ballot box (pulse_t) / a voting slip flying into its slot
    Tank          a union's round steel tank from above
    Pyramid       THE PYRAMID WITH REAL COUNTS: trapezoid tiers pressed in one by one (dashed outlines before); tier_y(k)
    PartCan       a fraction of one can on the unit (e.g. 0.8)
    StampPrints   small lime prints of a stamp (a little pyramid) pressed one by one (copies)
    BuffaloTop    a water buffalo from above that reads as one (barrel, hook bones, ears, crescent horns, tail)
    MonthChits    twelve month chits (J F M ...) that turn over in a wave, a can on each back
    Counter       a society's wooden collection counter (planks, a brass measure)
    RecCardLate   a RecCard whose quoted lines are grey rows until reveal_t
Added in stage 3 (chapters IV-V; at the END of this file):
    StepTxt       text that STEPS at keys [(t, text)] (no cross-fade; '?' before the first key if q=)
    ChartAxis     the national milk chart's frame in lime (one axis from 0, dashed grid, year ticks, the Operation Flood
                  band from t_band); X(year) / Y(value)
    Bar           one bar drawn to scale that rises at t ('milk' white or 'lime' plaster; lit_t edges it neel)
    GlassFill     a drinking glass in lime outline (side view, to scale) that fills with milk to frac at fill_t
    OilDrum / draw_drum   a generic steel drum from above (butter oil)
    TokenFly      a small sack / drum / coin that flies from a to b along an arc (goods sold, money back)
    Ledger        a register bound at its top edge: closed (cover title) until open_t, then one wide ruled page (figures are
                  separate items)
    PoolGrid      1A's Olympic pools of milk in a grid (CanZoom._pool), popping in one by one (cells= the order); the last
                  one part-filled
    PartCoin      a fraction of one brass coin (e.g. 0.4)
    SquareBar     a bar of n small squares; the first k light neel in a wave (a share: 80 of 100)
    DropSplit     one big milk drop that splits into n small drops, the first `lit` neel (about 1 in 20)
    SignGrid      small blank indigo tin plaques (district unions) popping in waves (keys [(t, n)])
Added in stage 4 (chapter VI and the finale; at the END of this file):
    WashedPrints  3F's lime prints of the pattern (copies), laid out; the ones listed in `fail` crack and wash out (6C)
    YardWall      a low lime-washed compound wall around a small yard, its gate closed (an ILLUSTRATION of a protected
                  market, 6B); lit_t edges it neel
    GlowBox / Glint   (the finale) a soft neel glow over 1A's pools; a brief sparkle on the 1948 can (L039's, recoloured)
    CanIcon       (the finale) one can drawn beside a closing label, or 1A's 12.4 pools as tiny tiles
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


# ====================================================================== palette (a village milk yard at first light)
BG = (30, 23, 18)                 # beyond the yard (dark earth before sunrise)
CLAY = (116, 94, 74)              # lipan: clay-and-dung plaster, warm brown
CLAY_DK = (94, 73, 55)
CLAY_LT = (148, 121, 94)
LIME = (230, 224, 208)            # lime-wash (the otla's border band)
LIME_DK = (190, 182, 162)
TRACK = (60, 48, 38)              # the cart track (packed earth, damp at dawn)
TRACK_DK = (38, 30, 24)
TRACK_LT = (84, 68, 54)
ALU = (194, 198, 200)             # aluminium (cans)
ALU_DK = (112, 116, 120)
ALU_LT = (240, 242, 242)
MILK = (250, 249, 241)
MILK_SH = (222, 219, 204)
BRASS = (198, 152, 70)
BRASS_LT = (238, 206, 128)
BRASS_DK = (128, 92, 38)
SLATE = (40, 42, 44)              # the U slates
SLATE_LT = (72, 74, 76)
CHALK = (236, 234, 226)
INDIGO = (30, 42, 98)            # the J signboards' tin paint (a material)
INDIGO_DK = (20, 30, 76)
INDIGO_LT = (64, 86, 160)
WOOD = (112, 78, 50)              # cart and frames
WOOD_DK = (70, 48, 30)
JUTE = (176, 142, 92)
CARD = (244, 236, 214)            # cream receipt chits
CARD_SH = (206, 192, 160)
PAPER = (248, 245, 236)           # typed cards
INK = (38, 32, 28)                # type on chits / paper
MUTE = (104, 94, 86)              # notes on chits
FINK = (243, 239, 227)            # lime-white type painted on the clay
FMUTE = (216, 204, 182)           # small notes on the clay
GHOST = (150, 126, 102)           # an unlit painted label (laid out, not readable)
ACC = (142, 198, 252)             # THE accent: NEEL (type and marks on the clay)
ACC_LT = (104, 166, 236)          # neel as a fill
ACC_DK = (30, 66, 148)            # neel-indigo as type on cream chits / paper
HILITE = (204, 228, 252)          # a pale neel marker band on paper (dark type on top)
SH = (24, 16, 10)                 # shadow colour
SH_DX, SH_DY = 0.82, 0.48         # low dawn sun from the upper LEFT: long shadows to the right, a little down
COIN = BRASS                      # (compat)

# ====================================================================== geometry (world px; a 16:9 frame at zoom z = 3840/z x 2160/z)
NROW, NCOL = 6, 6                  # six platforms (chapters), six stations per platform
RY = 3000.0                        # row pitch (rows go DOWN)
CX = 5400.0                        # station pitch along a row
SW_W, SW_H = 3660.0, 1580.0        # a station's content box: x +- 1830, y - 800 .. y + 780
RUN_Y0, RUN_Y1 = -1150.0, 960.0    # a platform's clay, relative to its row's y (the cart track below it)
LIME_W = 70.0                      # the lime-washed border band along both long edges
WOOD_Y = 1405.0                    # the middle of the cart track, relative to its row's y
PLATE_W, PLATE_H = 3600.0, 1500.0  # the J signboards / U slates
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the board bays: -5400 and 32,400
RUN_X0, RUN_X1 = X_LEFT - 2700.0, X_RIGHT + 2700.0     # where each platform starts and ends
EXTENT = (RUN_X0 - 1500.0, RUN_Y0 - 1300.0, RUN_X1 + 1500.0, (NROW - 1) * RY + WOOD_Y + 1400.0)
_TEX = {}


def row_y(ch):
    return (ch - 1) * RY


def wood_y(ch):
    """the middle of the cart track under row ch (the turn crosses it)"""
    return row_y(ch) + WOOD_Y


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

def clay_tex():
    """lipan: warm clay-and-dung plaster, mottled, with the arcs of the hand that smoothed it and fine grit (periodic)"""
    if "clay" in _TEX:
        return _TEX["clay"]
    n = 1024
    lo = _periodic_noise(n, 70, 11)
    mid = _periodic_noise(n, 14, 12)
    hi = _periodic_noise(n, 1.2, 13)
    rng = np.random.default_rng(14)

    def swirls(cc):
        for k in range(150):
            cx, cy = rng.uniform(0, n), rng.uniform(0, n)
            r0 = rng.uniform(60, 220)
            a0 = rng.uniform(0, 360)
            sweep = rng.uniform(70, 160)
            light = rng.random() < 0.55
            for j in range(int(rng.integers(3, 7))):
                r = r0 + j * rng.uniform(9, 16)
                p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=float(rng.uniform(3, 7)),
                               Color=skia.Color(255, 255, 255, int(rng.uniform(26, 52))) if light else
                               skia.Color(0, 0, 0, int(rng.uniform(20, 40))))
                p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 1.6))
                for ox in (-n, 0, n):
                    for oy in (-n, 0, n):
                        path = skia.Path()
                        path.addArc(skia.Rect.MakeLTRB(cx + ox - r, cy + oy - r, cx + ox + r, cy + oy + r), a0, sweep)
                        cc.drawPath(path, p)
        for k in range(10):                                   # hairline cracks
            x, y = rng.uniform(0, n), rng.uniform(0, n)
            path = skia.Path(); path.moveTo(x, y)
            ang = rng.uniform(0, 2 * math.pi)
            for s in range(int(rng.integers(4, 9))):
                ang += rng.uniform(-0.7, 0.7)
                x += math.cos(ang) * rng.uniform(14, 34); y += math.sin(ang) * rng.uniform(14, 34)
                path.lineTo(x, y)
            p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.6, Color=skia.Color(0, 0, 0, 90))
            for ox in (-n, 0, n):
                for oy in (-n, 0, n):
                    cc.save(); cc.translate(ox, oy); cc.drawPath(path, p); cc.restore()

    sw = _surface_img(n, swirls).astype(np.float32)
    a = sw[..., 3:4] / 255.0
    base = np.array(CLAY, np.float32)
    img = base[None, None, :] * (1 + 0.075 * lo[..., None] + 0.05 * mid[..., None] + 0.05 * hi[..., None])
    img = img + (np.array([18.0, 12.0, 6.0]) * np.clip(lo, -1, 2)[..., None] * 0.3)      # warm / cool patches of drying
    img = img * (1 - a) + sw[..., :3] * a * 0.55 + img * a * 0.45
    grit = rng.random((n, n)) ** 30
    img = img - grit[..., None] * 60 + (rng.random((n, n)) ** 40)[..., None] * 50
    out = np.concatenate([np.clip(img, 0, 255), np.full((n, n, 1), 255.0)], -1).astype(np.uint8)
    _TEX["clay"] = _rgba_img(out)
    return _TEX["clay"]


def track_tex():
    """the cart track: dark packed earth, grit and small pebbles (periodic)"""
    if "track" in _TEX:
        return _TEX["track"]
    n = 512
    lo = _periodic_noise(n, 30, 21)
    hi = _periodic_noise(n, 1.0, 22)
    rng = np.random.default_rng(23)
    img = np.array(TRACK, np.float32)[None, None, :] * (1 + 0.12 * lo[..., None] + 0.08 * hi[..., None])

    def pebbles(cc):
        for k in range(70):
            x, y, r = rng.uniform(0, n), rng.uniform(0, n), rng.uniform(2, 6)
            g = int(rng.uniform(90, 150))
            for ox in (-n, 0, n):
                for oy in (-n, 0, n):
                    cc.drawCircle(x + ox, y + oy, r, skia.Paint(AntiAlias=True, Color=skia.Color(g, g - 10, g - 22, 200)))
                    cc.drawCircle(x + ox - r * 0.3, y + oy - r * 0.3, r * 0.4, skia.Paint(AntiAlias=True, Color=skia.Color(220, 210, 190, 90)))
    pb = _surface_img(n, pebbles).astype(np.float32)
    a = pb[..., 3:4] / 255.0
    img = img * (1 - a) + pb[..., :3] * a
    out = np.concatenate([np.clip(img, 0, 255), np.full((n, n, 1), 255.0)], -1).astype(np.uint8)
    _TEX["track"] = _rgba_img(out)
    return _TEX["track"]


def slate_tex():
    """a school slate: near-black with old chalk smudges (periodic)"""
    if "slate" in _TEX:
        return _TEX["slate"]
    n = 512
    lo = _periodic_noise(n, 40, 31)
    mid = _periodic_noise(n, 6, 32)
    img = np.array(SLATE, np.float32)[None, None, :] + (10 * lo + 4 * mid)[..., None] + np.clip(lo, 0, 3)[..., None] * 9
    out = np.concatenate([np.clip(img, 0, 255), np.full((n, n, 1), 255.0)], -1).astype(np.uint8)
    _TEX["slate"] = _rgba_img(out)
    return _TEX["slate"]


def tin_tex():
    """indigo paint on tin: horizontal brush streaks, a few chips of bare metal (periodic)"""
    if "tin" in _TEX:
        return _TEX["tin"]
    n = 512
    rng = np.random.default_rng(41)
    streak = _periodic_noise(n, 0.8, 42, m=n)
    streak = np.repeat(streak[:, :1], n, axis=1) * 0.6 + _periodic_noise(n, 3, 43) * 0.4
    lo = _periodic_noise(n, 50, 44)
    img = np.array(INDIGO, np.float32)[None, None, :] * (1 + 0.06 * streak[..., None] + 0.08 * lo[..., None])
    chips = (_periodic_noise(n, 4, 45) > 2.6).astype(np.float32)[..., None]
    img = img * (1 - chips) + np.array([150.0, 150.0, 150.0]) * chips
    out = np.concatenate([np.clip(img, 0, 255), np.full((n, n, 1), 255.0)], -1).astype(np.uint8)
    _TEX["tin"] = _rgba_img(out)
    return _TEX["tin"]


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


def leaf_tex():
    """neem-leaf shadows: soft clusters of small leaf shapes (alpha only, periodic, 1024 px)"""
    if "leaf" in _TEX:
        return _TEX["leaf"]
    n = 1024
    rng = np.random.default_rng(61)

    def leaves(cc):
        p = skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, 255))
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 7.0))
        for cl in range(9):
            cx, cy = rng.uniform(0, n), rng.uniform(0, n)
            for br in range(int(rng.integers(3, 6))):
                ang = rng.uniform(0, 2 * math.pi)
                L = rng.uniform(120, 260)
                for k in range(int(rng.integers(6, 12))):
                    u = k / 10
                    bx, by = cx + math.cos(ang) * L * u, cy + math.sin(ang) * L * u
                    for side in (-1, 1):
                        la = ang + side * 0.9
                        lx, ly = bx + math.cos(la) * 26, by + math.sin(la) * 26
                        for ox in (-n, 0, n):
                            for oy in (-n, 0, n):
                                cc.save(); cc.translate(lx + ox, ly + oy); cc.rotate(math.degrees(la))
                                cc.drawOval(skia.Rect.MakeLTRB(-26, -8, 26, 8), p)
                                cc.restore()
    arr = _surface_img(n, leaves)
    out = np.zeros((n, n, 4), np.uint8)
    out[..., 3] = arr[..., 3]
    _TEX["leaf"] = _rgba_img(out)
    return _TEX["leaf"]


# ====================================================================== the can (generic aluminium, seen from above)

def draw_can(c, x, y, r, a=1.0, lid=True, milk=False, upside=False, lit=1.0, shadow=True, rot=0.0, dent=0.0, scale_px=None):
    """A generic aluminium milk can seen from straight above, radius r (the shoulder). lid=False shows the neck open;
    milk=True fills it. upside=True: set down upside down to dry (the flat base, a water ring). scale_px = r on the
    screen in px (below ~7 px the can is one disc and a highlight)."""
    if a <= 0.003:
        return
    tiny = scale_px is not None and scale_px < 7.0
    if shadow and not tiny:
        c.save(); c.translate(x + r * 0.55 * SH_DX, y + r * 0.55 * SH_DY); c.rotate(math.degrees(math.atan2(SH_DY, SH_DX)))
        c.drawOval(skia.Rect.MakeLTRB(-r * 1.25, -r * 0.92, r * 1.25, r * 0.92), paint(SH, 0.38 * a, blur=r * 0.22))
        c.restore()
    body = _mix(ALU_DK, ALU, 0.55 + 0.45 * lit)
    if tiny:
        c.drawCircle(x, y, r, paint(body, a))
        c.drawCircle(x - r * 0.3, y - r * 0.3, r * 0.45, paint(ALU_LT, 0.6 * a))
        return
    c.drawCircle(x, y, r, _rgrad(x - r * 0.35, y - r * 0.4, r * 1.45,
                                 [(*ALU_LT, a), (*body, a), (*_mix(body, (60, 64, 68), 0.45), a)], [0.0, 0.55, 1.0]))
    c.drawCircle(x, y, r * 0.985, paint((70, 74, 78), 0.5 * a, stroke=max(1.0, r * 0.03)))
    if upside:
        c.drawCircle(x, y, r * 0.80, paint(_mix(body, ALU_LT, 0.2), a))
        c.drawCircle(x, y, r * 0.80, paint((90, 94, 98), 0.5 * a, stroke=max(1.0, r * 0.025)))
        c.drawCircle(x + r * 0.08, y + r * 0.06, r * 0.55, paint((120, 140, 150), 0.12 * a, stroke=max(1.0, r * 0.05)))
        return
    c.drawCircle(x, y, r * 0.70, paint((90, 94, 98), 0.55 * a, stroke=max(1.0, r * 0.028)))     # the shoulder's crease
    c.drawCircle(x, y, r * 0.62, _rgrad(x + r * 0.2, y + r * 0.2, r * 0.8,
                                        [(*_mix(body, (70, 74, 78), 0.4), a), (*body, a)], [0.0, 1.0]))   # the neck
    if lid:
        c.drawCircle(x, y, r * 0.56, _rgrad(x - r * 0.2, y - r * 0.25, r * 0.8,
                                            [(*ALU_LT, a), (*_mix(body, ALU_LT, 0.3), a), (*_mix(body, (70, 74, 78), 0.3), a)],
                                            [0.0, 0.6, 1.0]))
        c.drawCircle(x, y, r * 0.56, paint((80, 84, 88), 0.6 * a, stroke=max(1.0, r * 0.025)))
        c.save(); c.translate(x, y); c.rotate(rot)
        hp = paint((96, 100, 104), a, stroke=max(1.5, r * 0.08)); hp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(-r * 0.36, 0, r * 0.36, 0, hp)
        c.drawLine(-r * 0.36, -r * 0.03, r * 0.36, -r * 0.03, paint(ALU_LT, 0.7 * a, stroke=max(1.0, r * 0.025)))
        for sx in (-r * 0.40, r * 0.40):
            c.drawCircle(sx, 0, r * 0.06, paint((80, 84, 88), a))
        c.restore()
    else:
        c.drawCircle(x, y, r * 0.50, paint((50, 52, 56), a))
        if milk:
            c.drawCircle(x, y, r * 0.46, _rgrad(x - r * 0.12, y - r * 0.15, r * 0.6, [(*MILK, a), (*MILK_SH, a)], [0.4, 1.0]))
        c.drawCircle(x, y, r * 0.50, paint(ALU_LT, 0.5 * a, stroke=max(1.0, r * 0.03)))
    rim = skia.Path(); rim.addArc(skia.Rect.MakeLTRB(x - r * 0.93, y - r * 0.93, x + r * 0.93, y + r * 0.93), 160, 120)
    c.drawPath(rim, paint((255, 255, 255), 0.55 * a * lit, stroke=max(1.0, r * 0.05)))
    if dent > 0:
        c.drawCircle(x + r * 0.55, y - r * 0.2, r * 0.16, paint((70, 74, 78), 0.18 * dent * a, blur=r * 0.05))


# ====================================================================== the board

class OtlaBoard(Item):
    """THE OTLA AT DAWN, the whole world (see the module docstring).
    OtlaBoard(stations=[(x, y, code)], ulabels=[(x, y, code)], jlabels=[(x, y, numeral, title, sub, code)],
              extent=EXTENT, legend=(...)). base(c, res, rect, t) draws the plain board inside rect."""
    z = -90

    def __init__(self, stations, ulabels, jlabels, extent=EXTENT, legend=()):
        super().__init__(-1.0, None, None, False)
        self.stations, self.ulabels, self.jlabels, self.legend = stations, ulabels, jlabels, legend
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.legend_rect = skia.Rect.MakeXYWH(RUN_X0 + 300, row_y(NROW) + WOOD_Y - 380, 7000, 760)
        self.props = []
        for ch in range(1, NROW + 1):
            y = row_y(ch)
            for p in range(-1, NCOL):
                self.props.append(((p + 0.5) * CX, y - 160, _hash(ch * 13.1 + p * 3.7), _hash(p * 9.3 + ch * 1.7)))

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
            key = ("otlaboard", id(self), cs)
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
            # the cart track under this platform (and above the first)
            for (wy0, wy1) in ((y + RUN_Y1 - 40, y + RY + RUN_Y0 + 40),) + (((self.rect.top(), y + RUN_Y0 + 40),) if ch == 1 else ()):
                W_ = skia.Rect.MakeLTRB(RUN_X0 - 900, wy0, RUN_X1 + 900, min(wy1, self.rect.bottom()))
                Wi = skia.Rect.MakeLTRB(max(W_.left(), rect.left()), max(W_.top(), rect.top()),
                                        min(W_.right(), rect.right()), min(W_.bottom(), rect.bottom()))
                if Wi.width() > 0 and Wi.height() > 0:
                    _tile(c, track_tex(), Wi, 1300.0, skia.Paint(), off=(0.0, W_.top()))
                    if k > 0.05 and W_.height() > 600:               # two wheel ruts and a grass edge
                        mid = (W_.top() + W_.bottom()) / 2
                        for ry_ in (mid - 230, mid + 230):
                            if Wi.top() - 100 < ry_ < Wi.bottom() + 100:
                                c.drawRect(skia.Rect.MakeLTRB(Wi.left(), ry_ - 46, Wi.right(), ry_ + 46), paint(TRACK_DK, 0.55, blur=18))
                                c.drawRect(skia.Rect.MakeLTRB(Wi.left(), ry_ + 30, Wi.right(), ry_ + 46), paint(TRACK_LT, 0.30, blur=6))
            Rn = skia.Rect.MakeLTRB(RUN_X0, y + RUN_Y0, RUN_X1, y + RUN_Y1)
            if not _rect_hit(rect, Rn.makeOutset(300, 300)):
                continue
            # the platform: its face (a low step) and long shadow on the track, the clay, the lime borders
            c.drawRect(Rn.makeOffset(90 * SH_DX, 90 * SH_DY), paint(SH, 0.55, blur=40))
            Ri = skia.Rect.MakeLTRB(max(rect.left(), Rn.left()), max(rect.top(), Rn.top()),
                                    min(rect.right(), Rn.right()), min(rect.bottom(), Rn.bottom()))
            if Ri.width() > 0 and Ri.height() > 0:
                _tile(c, clay_tex(), Ri, 1600.0, skia.Paint())
            for (y0, y1) in ((Rn.top(), Rn.top() + LIME_W), (Rn.bottom() - LIME_W, Rn.bottom())):
                B = skia.Rect.MakeLTRB(Rn.left(), y0, Rn.right(), y1)
                c.drawRect(B, paint(LIME, 0.92))
                if k > 0.05:
                    xs = math.floor(max(rect.left(), Rn.left()) / 900.0) * 900.0
                    while xs < min(rect.right(), Rn.right()):
                        h = _hash(xs * 0.013 + y0 * 0.007)
                        if h < 0.45:                                      # chipped lime: clay showing through
                            c.drawOval(skia.Rect.MakeXYWH(xs + h * 500, y0 + 10 + h * 30, 120 + 260 * h, 22 + 20 * h), paint(CLAY_DK, 0.55))
                        xs += 900.0
            c.drawRect(skia.Rect.MakeLTRB(Rn.left(), Rn.bottom(), Rn.right(), Rn.bottom() + 40), paint(CLAY_DK, 0.9))   # the step's face
            for (x0, x1) in ((Rn.left(), Rn.left() + LIME_W), (Rn.right() - LIME_W, Rn.right())):
                c.drawRect(skia.Rect.MakeLTRB(x0, Rn.top(), x1, Rn.bottom()), paint(LIME, 0.92))
        # stations: a fresher coat of plaster under each, its code painted small at the bottom left
        for (x, y, code) in self.stations:
            B = skia.Rect.MakeLTRB(x - 1900, y - 860, x + 1900, y + 840)
            if not _rect_hit(rect, B.makeOutset(100, 100)):
                continue
            c.drawRRect(skia.RRect.MakeRectXY(B, 120, 120), paint(CLAY_LT, 0.20, blur=30))
            c.drawRRect(skia.RRect.MakeRectXY(B.makeInset(10, 10), 110, 110), paint((60, 44, 30), 0.18, stroke=10, blur=4))
            if res is not None and k > 0.05:
                draw_text(c, res, code, B.left() + 60, B.bottom() - 46, 84, "head", FMUTE, 0.55, 0.06, "left")
        for (x, y, h1, h2) in self.props:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - 900, y - 900, 1800, 1800)):
                self._prop(c, x, y, h1, h2, k)
        if res is not None:
            for (x, y, code) in self.ulabels:
                if _rect_hit(rect, skia.Rect.MakeXYWH(x - PLATE_W, y - PLATE_H, 2 * PLATE_W, 2 * PLATE_H)):
                    self._slate(c, x, y)
            for (x, y, num, title, sub, code) in self.jlabels:
                if _rect_hit(rect, skia.Rect.MakeXYWH(x - PLATE_W, y - PLATE_H, 2 * PLATE_W, 2 * PLATE_H)):
                    self._tin(c, skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H))
                    self._jboard(c, res, x, y, num, title, sub)
            L_ = self.legend_rect
            if self.legend and _rect_hit(rect, L_.makeOutset(200, 200)):
                self._tin(c, L_, rr=20)
                for i, s in enumerate(self.legend):
                    sz = (150, 96, 84)[min(i, 2)]
                    draw_text(c, res, s, L_.left() + 110, L_.top() + 200 + i * 215,
                              min(sz, kit.fit(res, s, L_.width() - 220, "head" if i == 0 else "condb", 0.04)),
                              "head" if i == 0 else "condb", FINK, 0.95, 0.04, "left")

    def _frame(self, c, R, rr=24):
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOffset(70 * SH_DX, 70 * SH_DY), rr, rr), paint(SH, 0.45, blur=30))
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(50, 50), rr + 20, rr + 20), paint(WOOD, 1.0))
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(50, 50), rr + 20, rr + 20),
                    _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 220, 170, 0.18), (0, 0, 0, 0.0), (0, 0, 0, 0.25)]))

    def _tin(self, c, R, rr=24):
        """an indigo-painted tin signboard: wooden frame, brush-streaked paint, nail heads in the corners"""
        self._frame(c, R, rr)
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, rr, rr), True)
        _tile(c, tin_tex(), R, 1500.0, skia.Paint(), off=(R.left(), R.top()))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 240, 210, 0.16), (0, 0, 0, 0.0), (0, 0, 20, 0.22)]))
        c.restore()
        for (sx, sy) in ((R.left() + 70, R.top() + 70), (R.right() - 70, R.top() + 70), (R.left() + 70, R.bottom() - 70),
                         (R.right() - 70, R.bottom() - 70)):
            c.drawCircle(sx + 6, sy + 5, 22, paint(SH, 0.4, blur=4))
            c.drawCircle(sx, sy, 20, paint((150, 146, 140), 1.0)); c.drawCircle(sx - 5, sy - 5, 8, paint((230, 228, 222), 0.8))

    def _slate(self, c, x, y):
        R = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
        self._frame(c, R, 18)
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, 18, 18), True)
        _tile(c, slate_tex(), R, 1400.0, skia.Paint(), off=(R.left(), R.top()))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.07), (0, 0, 0, 0.0), (0, 0, 0, 0.18)]))
        c.restore()

    def _jboard(self, c, res, x, y, num, title, sub):
        R = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
        draw_text(c, res, num, R.left() + 230, y + 300, 700, "fig", (96, 112, 160), 0.9, 0.0, "left")   # worn, before repaint
        tx = R.left() + 230 + kit.text_width(res, num, 700, "fig", 0.0) + 170
        wmax = R.right() - 180 - tx
        s1 = min(260, kit.fit(res, title, wmax, "head", 0.02))
        draw_text(c, res, title, tx, y + 10, s1, "head", FINK, 0.97, 0.02, "left")
        s2 = min(104, kit.fit(res, sub, wmax, "condb", 0.05))
        draw_text(c, res, sub, tx, y + 230, s2, "condb", (206, 212, 232), 0.9, 0.05, "left")

    def _prop(self, c, x, y, h1, h2, k):
        """things on the clay between the stations: cans upside down to dry, a brass lota and tumbler on a folded cloth,
        a coil of jute rope, a wooden hand-cart"""
        if h1 < 0.30:                                         # three cans upside down to dry, water rings beside them
            for j, (dx, dy) in enumerate(((-260, -120), (150, -40), (-60, 230))):
                c.drawCircle(x + dx + 40, y + dy + 30, 190, paint((70, 56, 44), 0.25, stroke=14, blur=6))
                draw_can(c, x + dx, y + dy, 175, 1.0, upside=True, dent=_hash(j + h2 * 7))
        elif h1 < 0.55:                                       # a folded indigo cloth with a brass lota and a steel tumbler
            c.save(); c.translate(x, y); c.rotate(-8 + 16 * h2)
            Cl = skia.Rect.MakeXYWH(-520, -380, 1040, 760)
            drop(c, Cl, 0.35, 40, 20)
            c.drawRect(Cl, paint(INDIGO_LT, 1.0))
            for yy in range(-380, 380, 95):
                c.drawLine(-520, yy, 520, yy, paint(INDIGO_DK, 0.35, stroke=10))
            c.drawRect(Cl, paint((255, 255, 255), 0.10, stroke=16))
            c.restore()
            for (dx, dy, r, rgb, hi) in ((-130, -40, 230, BRASS, BRASS_LT), (220, 140, 140, ALU, ALU_LT)):
                c.drawCircle(x + dx + 70, y + dy + 40, r, paint(SH, 0.4, blur=24))
                c.drawCircle(x + dx, y + dy, r, _rgrad(x + dx - r * 0.3, y + dy - r * 0.35, r * 1.4, [hi, rgb, _mix(rgb, (40, 30, 20), 0.4)], [0.0, 0.55, 1.0]))
                c.drawCircle(x + dx, y + dy, r * 0.48, paint(_mix(rgb, (30, 22, 14), 0.55), 1.0))
                c.drawCircle(x + dx, y + dy, r * 0.48, paint(hi, 0.6, stroke=8))
        elif h1 < 0.80:                                       # a coil of jute rope
            c.drawCircle(x + 60, y + 40, 430, paint(SH, 0.35, blur=30))
            for j in range(9):
                r = 120 + j * 34
                c.drawCircle(x, y, r, paint(_mix(JUTE, (120, 92, 54), (j % 2) * 0.4), 1.0, stroke=30))
                if k > 0.05:
                    c.drawCircle(x, y, r, paint((90, 66, 36), 0.35, stroke=4))
            c.drawLine(x + 410, y, x + 760, y + 210, paint(JUTE, 1.0, stroke=30))
        else:                                                 # a wooden hand-cart with two cans
            c.save(); c.translate(x, y); c.rotate(-4 + 8 * h2)
            Cr = skia.Rect.MakeXYWH(-640, -380, 1280, 760)
            drop(c, Cr, 0.45, 60, 30)
            c.drawRect(Cr, paint(WOOD, 1.0))
            for xx in range(-640, 640, 160):
                c.drawLine(xx, -380, xx, 380, paint(WOOD_DK, 0.6, stroke=8))
            c.drawRect(Cr, paint(WOOD_DK, 1.0, stroke=24))
            for sy in (-430, 430):                            # the wheels' edges
                c.drawRect(skia.Rect.MakeXYWH(-160, sy - 40, 320, 80), paint((40, 32, 26), 1.0))
            c.drawLine(640, -200, 1060, -230, paint(WOOD_DK, 1.0, stroke=36)); c.drawLine(640, 200, 1060, 230, paint(WOOD_DK, 1.0, stroke=36))
            c.restore()
            draw_can(c, x - 250, y - 20, 200, 1.0)
            draw_can(c, x + 230, y + 30, 200, 1.0, rot=30)


class DawnLight(Item):
    """The low sun at first light: neem-leaf shadows lying across the clay in soft drifting patches (world-fixed, the
    leaves stirring), and a faint warm wash. Over the board but under the objects (z = -80)."""
    z = -80

    def __init__(self, extent=EXTENT, strength=1.0, tile=5200.0, drift=(14.0, 5.0), t_in=-1.0):
        super().__init__(t_in, None, None, False)
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.strength, self.tile, self.drift = strength, tile, drift

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        sc = abs(c.getTotalMatrix().getScaleX()) + abs(c.getTotalMatrix().getSkewX())
        if sc < 0.06:
            return
        v = res.view.makeOutset(200, 200)
        r = skia.Rect.MakeLTRB(max(v.left(), self.rect.left()), max(v.top(), self.rect.top()),
                               min(v.right(), self.rect.right()), min(v.bottom(), self.rect.bottom()))
        if r.width() <= 0 or r.height() <= 0:
            return
        sway = 22.0 * math.sin(t * 0.55) + 9.0 * math.sin(t * 1.3 + 1.0)
        p = skia.Paint(AntiAlias=True); p.setAlphaf(0.16 * self.strength)
        _tile(c, leaf_tex(), r, self.tile, p, off=(self.drift[0] * t + sway, self.drift[1] * t + sway * 0.4))
        p2 = skia.Paint(AntiAlias=True); p2.setAlphaf(0.09 * self.strength)
        _tile(c, leaf_tex(), r, self.tile * 1.37, p2, off=(1800.0 - self.drift[0] * 0.6 * t, 900.0 + sway * 0.7))


# ====================================================================== objects that move and change

class CanGrid(Item):
    """n cans in a grid on THE UNIT (1 can = 250 litres): from (x0, y0) (the first can's centre), `cols` per row, pitch
    p. keys [(t, n)]: the first key is the count shown from that time; later keys add cans in a quick wave (each can pops
    in). The figure beside the grid is NOT part of the item (a separate Land). ghost_n draws faint dashed places."""
    z = 30

    def __init__(self, x0, y0, r, keys, t_in, cols=10, pitch=None, wave=0.6, ghost_n=0, lid=True, t_out=None, z=None,
                 sfx=True, lit_t=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.r, self.keys, self.cols, self.wave = x0, y0, r, list(keys), cols, wave
        self.p = pitch or r * 2.25
        self.ghost_n, self.lid, self.lit_t = ghost_n, lid, lit_t

    def xy(self, i):
        return self.x0 + (i % self.cols) * self.p, self.y0 + (i // self.cols) * self.p

    def nmax(self):
        return int(max(max(k[1] for k in self.keys), self.ghost_n))

    def bounds(self, res):
        n = self.nmax()
        rows = (n + self.cols - 1) // self.cols
        return skia.Rect.MakeLTRB(self.x0 - self.r * 2, self.y0 - self.r * 2, self.x0 + self.cols * self.p + self.r * 2,
                                  self.y0 + rows * self.p + self.r * 2)

    def cues(self):
        return [("ticks", t, 0.3, {"n": min(8, int(n - self.keys[i - 1][1]))}) for i, (t, n) in enumerate(self.keys)
                if i > 0 and self.sfx and t > 0.1]

    def _appear(self, i, t):
        """0..1 how far can i has arrived at t"""
        if i < self.keys[0][1]:
            return 1.0
        for k in range(1, len(self.keys)):
            t1, n1 = self.keys[k]
            n0 = self.keys[k - 1][1]
            if i < n1:
                frac = (i - n0) / max(1.0, n1 - n0)
                return ramp(t, t1 + frac * self.wave, 0.22)
        return 0.0

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        sc = abs(c.getTotalMatrix().getScaleX())
        for i in range(self.nmax()):
            x, y = self.xy(i)
            u = self._appear(i, t)
            if u <= 0:
                if i < self.ghost_n:
                    c.drawCircle(x, y, self.r * 0.9, paint(GHOST, 0.5 * a, stroke=max(2.0, self.r * 0.05)))
                continue
            s = ease_out_back(u)
            draw_can(c, x, y - (1 - u) * self.r * 0.6, self.r * s, a * clamp(u * 2), lid=self.lid, lit=0.7 + 0.3 * lit,
                     scale_px=self.r * sc / 2.0)


class CanZoom(Item):
    """THE HOOK: a TRUE-SCALE pull-back from ONE can (the whole day of June 1948, about 250 litres) through x10 steps
    (10, 100, 1,000 cans, 10,000 cans = one Olympic pool) to 12.4 pools of milk (the 2025-26 day). Everything is laid out
    as area at a pool's 2 m depth (one can's 250 litres = a 0.354 m square), so every step is true scale.
    CanZoom(x0, y0, w, h, keys, t_in): the window (world rect) on the clay; keys [(t, s)]: s = world px per metre
    (log-eased between keys; first key = frame 0). The 1948 can starts at the window's centre and drifts to the grid's top
    left as the camera pulls back. speck_xy(t) = where the 1948 can is drawn (for a ring / arrow)."""
    z = 25
    TILE = 0.35355                    # m: one can's square at 2 m depth
    POOL = (50.0, 25.0)               # m
    GAP = (6.0, 6.0)                  # between pools (m)
    COLS = 4

    def __init__(self, x0, y0, w, h, keys, t_in, pools=12.4, t_out=None, z=None, sfx=False, glow_t=None, margin=0.92, dy_end=0.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.w, self.h, self.keys, self.pools, self.glow_t = x0, y0, w, h, list(keys), pools, glow_t
        nfull = int(pools)
        rows = (nfull + (1 if pools > nfull else 0) + self.COLS - 1) // self.COLS
        self.gw = self.COLS * self.POOL[0] + (self.COLS - 1) * self.GAP[0]
        self.gh = rows * self.POOL[1] + (rows - 1) * self.GAP[1]
        self.s_end = margin * min(w / self.gw, h / self.gh)
        self.P1 = (self.TILE / 2, self.TILE / 2)
        self.Pend = (self.gw / 2, self.gh / 2)
        self.wc = (x0 + w / 2, y0 + h / 2)
        self.dy_end = dy_end                                         # the grid's centre ends this far below the window's
        self.blocks = [(10, 5, 2), (100, 10, 10), (1000, 40, 25)]   # (cans, cols, rows): each from the 1948 can's corner

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y0 - 200, self.w + 400, self.h + 400)

    def s_at(self, t):
        ks = self.keys
        if t <= ks[0][0]:
            return ks[0][1]
        for (t0, s0), (t1, s1) in zip(ks, ks[1:]):
            if t0 <= t < t1:
                u = ease_in_out((t - t0) / max(1e-6, t1 - t0))
                return math.exp(math.log(s0) + (math.log(s1) - math.log(s0)) * u)
        return ks[-1][1]

    def _view(self, t):
        s = self.s_at(t)
        s0 = self.keys[0][1]
        u = clamp((math.log(s0) - math.log(s)) / max(1e-6, math.log(s0) - math.log(self.s_end)))
        h = u * u * (3 - 2 * u)
        g = (self.s_end / s) * h
        C = (self.P1[0] + (self.Pend[0] - self.P1[0]) * g, self.P1[1] + (self.Pend[1] - self.P1[1]) * g)
        return s, C, u

    def to_world(self, t, P):
        s, C, u = self._view(t)
        h = u * u * (3 - 2 * u)
        return self.wc[0] + (P[0] - C[0]) * s, self.wc[1] + self.dy_end * h + (P[1] - C[1]) * s

    def speck_xy(self, t):
        return self.to_world(t, self.P1)

    def pool_rect(self, t, i):
        """world rect of pool i (0-based, row-major) at time t"""
        col, row = i % self.COLS, i // self.COLS
        px, py = col * (self.POOL[0] + self.GAP[0]), row * (self.POOL[1] + self.GAP[1])
        x0, y0 = self.to_world(t, (px, py))
        x1, y1 = self.to_world(t, (px + self.POOL[0], py + self.POOL[1]))
        return skia.Rect.MakeLTRB(x0, y0, x1, y1)

    def grid_rect(self, t):
        x0, y0 = self.to_world(t, (0, 0))
        x1, y1 = self.to_world(t, (self.gw, self.gh))
        return skia.Rect.MakeLTRB(x0, y0, x1, y1)

    def _pool(self, c, R, a, frac=1.0, glow=0.0, k=1.0):
        """an Olympic pool full of milk seen from above: a stone coping, the milk (a soft sheen), floating lane ropes of
        neel and white floats, starting blocks at one end. frac < 1: only that share of its length holds milk; the rest is
        the empty tiled basin (the 0.4 pool). k = world -> device scale (detail only when it shows)."""
        cw = max(R.width() * 0.045, 1.0)
        O = R.makeOutset(cw, cw)
        c.drawRect(O.makeOffset(cw * 1.4 * SH_DX, cw * 1.4 * SH_DY), paint(SH, 0.40 * a, blur=cw * 0.8))
        c.drawRect(O, _vgrad(O.left(), O.top(), O.right(), O.bottom(), [(214, 214, 208), (176, 178, 174)], None, a))
        c.drawRect(R.makeOutset(cw * 0.12, cw * 0.12), paint((120, 124, 124), 0.8 * a))
        E = skia.Rect.MakeLTRB(R.left() + R.width() * frac, R.top(), R.right(), R.bottom())
        if E.width() > 0.5:                                         # the empty basin: pale tiles
            c.drawRect(E, paint((150, 176, 184), a))
            if R.width() * k > 120:
                step = R.height() / 12
                yy = R.top() + step
                while yy < R.bottom():
                    c.drawLine(E.left(), yy, E.right(), yy, paint((122, 146, 154), 0.6 * a, stroke=max(1.0, step * 0.06)))
                    yy += step
                xx = E.left() + step
                while xx < E.right():
                    c.drawLine(xx, R.top(), xx, R.bottom(), paint((122, 146, 154), 0.6 * a, stroke=max(1.0, step * 0.06)))
                    xx += step
        F = skia.Rect.MakeLTRB(R.left(), R.top(), R.left() + R.width() * frac, R.bottom())
        c.drawRect(F, _vgrad(F.left(), F.top(), F.right(), F.bottom(), [(*MILK, a), (*MILK_SH, a)]))
        c.save(); c.clipRect(F)
        sh = skia.Path()
        sh.moveTo(F.left() + F.width() * 0.10, F.top()); sh.lineTo(F.left() + F.width() * 0.38, F.top())
        sh.lineTo(F.left() + F.width() * 0.22, F.bottom()); sh.lineTo(F.left() - F.width() * 0.06, F.bottom()); sh.close()
        c.drawPath(sh, paint((255, 255, 255), 0.35 * a, blur=max(1.0, F.width() * 0.04)))
        if glow > 0:
            c.drawRect(F, paint(ACC_LT, 0.16 * glow * a))
        c.restore()
        if frac < 1:
            c.drawLine(F.right(), R.top(), F.right(), R.bottom(), paint((255, 255, 255), 0.8 * a, stroke=max(1.0, cw * 0.25)))
        lanes = 8
        br = R.height() * 0.022
        for j in range(1, lanes):
            yy = R.top() + R.height() * j / lanes
            if br * k < 1.2:
                c.drawLine(F.left(), yy, F.right(), yy, paint(ACC_LT, 0.8 * a, stroke=max(0.8, br * 1.4)))
                continue
            n = int(F.width() / (br * 2.3))
            for q in range(n):
                xx = F.left() + (q + 0.5) * F.width() / max(n, 1)
                rgb = ACC_LT if (q // 6) % 2 == 0 else (250, 250, 250)
                c.drawCircle(xx, yy, br, paint(rgb, 0.95 * a))
        if R.width() * k > 60:
            for j in range(lanes):                                     # starting blocks on the coping
                yy = R.top() + R.height() * (j + 0.5) / lanes
                bw = R.height() * 0.055
                c.drawRect(skia.Rect.MakeXYWH(R.left() - cw * 0.85, yy - bw / 2, cw * 0.7, bw), paint((246, 244, 238), a))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        s, C, u = self._view(t)
        sc = abs(c.getTotalMatrix().getScaleX())            # world -> device px
        W = skia.Rect.MakeXYWH(self.x0, self.y0, self.w, self.h)
        c.save(); c.clipRect(W, skia.ClipOp.kIntersect, True)
        tile = self.TILE * s                                 # world px per can square
        r_can = tile * 0.44
        glow = ramp(t, self.glow_t, 0.5) if self.glow_t is not None else 0.0
        # how far along: 0 = one can ... pools shown once one pool is at most ~ the window
        pool_w = self.POOL[0] * s
        pool_a = clamp((self.w * 1.1 - pool_w) / (self.w * 0.5))     # the pools fade in as one pool shrinks into the window
        # the pools
        if pool_a > 0:
            nfull = int(self.pools)
            for i in range(nfull + (1 if self.pools > nfull else 0)):
                R = self.pool_rect(t, i)
                if not _rect_hit(R.makeOutset(50, 50), W):
                    continue
                frac = 1.0 if i < nfull else self.pools - nfull
                pa = pool_a if i == 0 else pool_a * clamp((self.w * 1.15 - pool_w) / (self.w * 0.5))
                self._pool(c, R, a * pa, frac, glow, sc)
        # the cans (on top of pool 1 while it forms): blocks of 10, 100, 1,000 and the 10,000 that tile pool 1
        can_a = 1.0 - pool_a
        if can_a > 0.01:
            ox, oy = self.to_world(t, (0.0, 0.0))
            vis = skia.Rect.MakeLTRB(W.left() - tile, W.top() - tile, W.right() + tile, W.bottom() + tile)
            ncols, nrows = 141, 71                               # 10,011 squares tile one pool (50 x 25 m)
            scr = r_can * sc
            show = 1000 if pool_w > self.w * 2.6 else 10011
            i0 = max(0, int((vis.left() - ox) / tile)); i1 = min(ncols, int((vis.right() - ox) / tile) + 1)
            j0 = max(0, int((vis.top() - oy) / tile)); j1 = min(nrows, int((vis.bottom() - oy) / tile) + 1)
            if scr < 2.2 and show > 1000:
                c.drawRect(skia.Rect.MakeLTRB(ox, oy, ox + ncols * tile, oy + nrows * tile), paint(ALU, 0.9 * can_a * a))
            else:
                n_drawn = 0
                for j in range(j0, j1):
                    for i in range(i0, i1):
                        if show == 1000 and not (i < 40 and j < 25):
                            continue
                        if n_drawn > 12000:
                            break
                        idx = (i, j)
                        # reveal order: the 1948 can, then the block of 10, 100, 1,000, then the rest of the pool
                        if i < 5 and j < 2:
                            ap = 1.0 if (i, j) == (0, 0) else clamp((self.keys[0][1] / s - 1.2) * 1.2)
                        elif i < 10 and j < 10:
                            ap = clamp((self.keys[0][1] / s - 3.6) * 0.5)
                        elif i < 40 and j < 25:
                            ap = clamp((self.keys[0][1] / s - 11.0) * 0.2)
                        else:
                            ap = clamp((self.keys[0][1] / s - 26.0) * 0.08)
                        if ap <= 0:
                            continue
                        draw_can(c, ox + (i + 0.5) * tile, oy + (j + 0.5) * tile, r_can, a * can_a * ap,
                                 lit=1.0, shadow=scr > 6, scale_px=scr, rot=(idx[0] * 37 + idx[1] * 11) % 180)
                        n_drawn += 1
        if pool_a > 0.5:                                            # the 1948 can at true size (a speck on pool 1)
            px_, py_ = self.speck_xy(t)
            rs = max(self.TILE * s * 0.5, 2.5 / max(sc, 1e-3))
            c.drawCircle(px_, py_, rs, paint(ACC, a * clamp((pool_a - 0.5) * 2)))
        # the step outlines (dashed) and ONE readout chit at the window's top left (×10, ×100, ×1,000, ×10,000 = 1 POOL)
        steps = [(5, 2, "×10 CANS"), (10, 10, "×100 CANS"), (40, 25, "×1,000 CANS"), (141.42, 70.71, "×10,000 CANS = 1 POOL")]
        ox, oy = self.to_world(t, (0.0, 0.0))
        best = None
        for k_, (cw_, ch_, lab) in enumerate(steps):
            sw_ = cw_ * tile
            vis_a = clamp((sw_ - self.w * 0.18) / (self.w * 0.08)) * clamp((self.w * 0.80 - sw_) / (self.w * 0.10))
            if k_ == 3:
                vis_a *= clamp((0.95 - u) / 0.05)
            if vis_a <= 0.01:
                continue
            if k_ < 3:
                R = skia.Rect.MakeLTRB(ox - 6, oy - 6, ox + sw_ + 6, oy + ch_ * tile + 6)
                pr = paint(FINK, 0.85 * vis_a * a, stroke=10)
                pr.setPathEffect(skia.DashPathEffect.Make([34, 22], 0))
                c.drawRect(R, pr)
            if best is None or vis_a > best[1] or k_ > best[0] and vis_a > 0.5:
                best = (k_, vis_a, lab)
        c.restore()
        if best is not None and res is not None:
            k_, va, lab = best
            size = 80
            w_ = kit.text_width(res, lab, size, "condb", 0.03)
            Rc = skia.Rect.MakeXYWH(self.x0 + 30, self.y0 + 30, w_ + 130, size * 1.7)
            draw_chit(c, Rc, a * va, 1.0, pebble=False)
            draw_text(c, res, lab, Rc.left() + 80, Rc.top() + size * 1.18, size, "condb", ACC_DK, a * va, 0.03, "left")
        return
        c.restore()

    def texts_for_check(self, res, t=None):
        return []


class SealedCan(Item):
    """An OPEN QUESTION: a can with its lid sealed by a twisted wire and a lead seal, a cream tag with a letter on a
    string. lit_t: the letter turns neel. open_t (later stages): the wire is cut, the lid slides off, milk inside.
    SealedCan(x, y, r, t_in, letter, lit_t=None, open_t=None)"""
    z = 32

    def __init__(self, x, y, r, t_in, letter, lit_t=None, open_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.letter, self.lit_t, self.open_t = x, y, r, letter, lit_t, open_t

    def bounds(self, res):
        R = self.r * 3.2
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        out = []
        if self.sfx and self.lit_t is not None and self.lit_t > 0.1:
            out.append(("pop", self.lit_t, 0.3, {}))
        if self.sfx and self.open_t is not None:
            out += [("snip", self.open_t, 0.4, {}), ("slide", self.open_t + 0.15, 0.3, {})]
        return out

    def texts_for_check(self, res, t=None):
        return [] if (self.open_t is not None and t is not None and t >= self.open_t) else \
            [(self.letter, self.r * 0.62, "head", (self.x + self.r * 1.55, self.y + self.r * 0.95))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        op = ease_in_out(ramp(t, self.open_t, 0.6)) if self.open_t is not None else 0.0
        draw_can(c, x, y, r, a, lid=False, milk=True) if op > 0 else draw_can(c, x, y, r, a)
        if op > 0:                                                  # the lid slides off to the upper right
            lx, ly = x + r * 1.2 * op, y - r * 0.9 * op
            c.drawCircle(lx + r * 0.2, ly + r * 0.15, r * 0.56, paint(SH, 0.35 * a, blur=r * 0.08))
            c.drawCircle(lx, ly, r * 0.56, _rgrad(lx - r * 0.2, ly - r * 0.25, r * 0.8, [(*ALU_LT, a), (*ALU, a)], [0.0, 1.0]))
        else:                                                       # the wire across the lid and its lead seal
            wp = paint((70, 70, 72), a, stroke=max(2.0, r * 0.035))
            c.drawLine(x - r * 0.95, y - r * 0.12, x + r * 0.95, y + r * 0.18, wp)
            c.drawLine(x - r * 0.95, y - r * 0.08, x + r * 0.95, y + r * 0.22, paint((200, 200, 204), 0.6 * a, stroke=max(1.0, r * 0.015)))
            c.drawCircle(x + r * 0.95, y + r * 0.2, r * 0.13, paint((120, 122, 128), a))
            c.drawCircle(x + r * 0.92, y + r * 0.17, r * 0.05, paint((200, 202, 206), 0.8 * a))
        # the tag on its string
        tx, ty = x + r * 1.55, y + r * 0.55
        c.drawLine(x + r * 0.95, y + r * 0.2, tx, ty - r * 0.1, paint((210, 200, 180), a, stroke=max(2.0, r * 0.025)))
        T = skia.Rect.MakeXYWH(tx - r * 0.42, ty - r * 0.12, r * 0.84, r * 0.66)
        drop(c, T, 0.3 * a, r * 0.08, r * 0.05)
        c.drawRRect(skia.RRect.MakeRectXY(T, r * 0.06, r * 0.06), paint(CARD, a))
        c.drawCircle(tx, ty - r * 0.02, r * 0.04, paint(CARD_SH, a))
        if op < 0.99:
            lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
            draw_text(c, res, self.letter, tx, ty + r * 0.40, r * 0.62, "head", _mix(MUTE, ACC_DK, lit), a * (1 - op), 0.0, "center")


def draw_chit(c, R, a=1.0, lit=1.0, pebble=True):
    """a cream receipt chit on the clay, a neel double rule down the left, a small pebble on its top edge (rect R)"""
    drop(c, R, 0.30 * a, 30, 16)
    c.drawRect(R, paint(_mix((214, 204, 182), CARD, lit), a))
    c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 252, 240, 0.12), (60, 50, 30, 0.07)], None, a))
    for dx in (24, 38):
        c.drawLine(R.left() + dx, R.top() + 16, R.left() + dx, R.bottom() - 16, paint(_mix(CARD_SH, ACC_LT, lit), 0.8 * a, stroke=4))
    if pebble:
        px, py = R.left() + R.width() * 0.62, R.top() + 4
        c.drawOval(skia.Rect.MakeXYWH(px - 30 + 18 * SH_DX, py - 18 + 18 * SH_DY, 64, 40), paint(SH, 0.35 * a, blur=6))
        c.drawOval(skia.Rect.MakeXYWH(px - 30, py - 20, 62, 40), _rgrad(px - 10, py - 10, 40, [(176, 168, 156), (110, 102, 92)], None, a))


class Chit(Item):
    """A cream receipt chit on the clay, laid out pale from t_in and lit at lit_t: a title and sub lines (subs hidden
    until lit unless subs_early). (x, y) = the chit's LEFT-CENTRE.
    Chit(x, y, w, h, t_in, lit_t, title, subs=(), size=None, sub_size=None, title_font='condb', title_rgb=INK, rot=0)"""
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
        draw_chit(c, R, a, 0.7 + 0.3 * v, self.pebble)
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


class Paint(kit.Txt):
    """Type lime-painted on the clay (a dry-brush mask). Before lit_t it shows as a faint ghost (laid out, not readable)
    when ghost=True, else hidden. Paint(text, x, y, size, t_in, lit_t=None, rgb=FINK, font='head', ghost=False, **Txt_kwargs).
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
        if not self.worn or self.size < 100:
            return super().draw(c, res, t)
        b = self.bounds(res)
        c.saveLayer(b, None)
        super().draw(c, res, t)
        p = skia.Paint(); p.setBlendMode(skia.BlendMode.kDstOut)
        _tile(c, brush_tex(), b, max(300.0, self.size * 2.6), p, off=(self.x * 0.37, self.y * 0.23))
        c.restore()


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
    """A typed RECREATION card (Rasa) quoting only real words: a header, the lines, a footer; hi = [(line index, t)]
    lays a pale neel marker band under a line at t. (x, y) = centre. RecCard(x, y, w, h, t_in, lines, header='',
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


def _hand_path(s):
    """a hand print (palm + five fingers), size s (palm width), pointing up, centred on the palm"""
    p = skia.Path()
    p.addOval(skia.Rect.MakeLTRB(-s * 0.5, -s * 0.45, s * 0.5, s * 0.55))
    fingers = [(-0.38, -0.62, 0.16, 0.48, -14), (-0.14, -0.80, 0.16, 0.56, -4), (0.11, -0.82, 0.16, 0.58, 3),
               (0.34, -0.70, 0.15, 0.50, 11), (0.62, -0.05, 0.17, 0.44, 52)]
    for (fx, fy, fw, fl, ang) in fingers:
        q = skia.Path()
        q.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-fw * s / 2, -fl * s / 2, fw * s / 2, fl * s / 2), fw * s / 2, fw * s / 2))
        m = skia.Matrix(); m.setRotate(ang); m.postTranslate(fx * s, fy * s)
        q.transform(m)
        p.addPath(q)
    return p


class HandPrints(Item):
    """Lime-white hand prints pressed onto the clay one by one (MANY HANDS): pts = [(x, y, size, rot)], times = [t]
    (one per print). A print presses in (scale 1.06 -> 1) and stays, slightly uneven."""
    z = 28

    def __init__(self, pts, times, t_in, rgb=FINK, t_out=None, z=None, sfx=True, alpha=0.85):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.times, self.rgb, self.alpha = list(pts), list(times), rgb, alpha
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; mx = max(p[2] for p in pts)
        self.rect = skia.Rect.MakeLTRB(min(xs) - mx * 1.5, min(ys) - mx * 1.5, max(xs) + mx * 1.5, max(ys) + mx * 1.5)
        self.path = _hand_path(1.0)

    def bounds(self, res):
        return self.rect

    def cues(self):
        return [("tick", t, 0.18, {}) for t in self.times[::3] if self.sfx and t > 0.1]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        for k, ((x, y, s, rot), tk) in enumerate(zip(self.pts, self.times)):
            u = ramp(t, tk, 0.18)
            if u <= 0:
                continue
            sc = s * (1.06 - 0.06 * u)
            c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
            c.drawPath(self.path, paint(self.rgb, self.alpha * a * u * (0.8 + 0.2 * _hash(k))))
            c.restore()


class Buffalo(Item):
    """A water buffalo seen from straight above (generic): a dark barrel body, the head with swept-back horns, ears, a
    tail; a warm rim light on the sun side. Buffalo(x, y, s, t_in, rot=0, lit_t=None) (s = body length)."""
    z = 30

    def __init__(self, x, y, s, t_in, rot=0.0, lit_t=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.rot, self.lit_t = x, y, s, rot, lit_t

    def bounds(self, res):
        R = self.s * 1.2
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        s = self.s
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        body = skia.Path()
        body.addOval(skia.Rect.MakeLTRB(-s * 0.42, -s * 0.21, s * 0.36, s * 0.21))
        c.save(); c.translate(s * 0.10, s * 0.07); c.drawPath(body, paint(SH, 0.4 * a, blur=s * 0.04)); c.restore()
        dark = (46, 44, 46)
        c.drawPath(body, _rgrad(-s * 0.1, -s * 0.08, s * 0.5, [(86, 82, 84), dark, (28, 26, 28)], [0.0, 0.6, 1.0], a))
        c.drawLine(-s * 0.36, 0, s * 0.30, 0, paint((24, 22, 24), 0.5 * a, stroke=s * 0.02))         # the spine
        head = skia.Path(); head.addOval(skia.Rect.MakeLTRB(s * 0.30, -s * 0.10, s * 0.58, s * 0.10))
        c.drawPath(head, paint(dark, a))
        c.drawCircle(s * 0.56, -s * 0.04, s * 0.022, paint((90, 80, 76), a)); c.drawCircle(s * 0.56, s * 0.04, s * 0.022, paint((90, 80, 76), a))
        hp = paint((150, 142, 128), a, stroke=s * 0.035); hp.setStrokeCap(skia.Paint.kRound_Cap)
        for sy in (-1, 1):                                           # horns swept back, ears
            h = skia.Path(); h.moveTo(s * 0.36, sy * s * 0.07)
            h.quadTo(s * 0.30, sy * s * 0.20, s * 0.18, sy * s * 0.17)
            c.drawPath(h, hp)
            c.drawOval(skia.Rect.MakeLTRB(s * 0.33, sy * s * 0.09 - s * 0.03, s * 0.41, sy * s * 0.09 + s * 0.03), paint(dark, a))
        tp = paint(dark, a, stroke=s * 0.02); tp.setStrokeCap(skia.Paint.kRound_Cap)
        tl = skia.Path(); tl.moveTo(-s * 0.42, 0); tl.quadTo(-s * 0.52, s * 0.05, -s * 0.56, s * 0.02)
        c.drawPath(tl, tp)
        rim = skia.Path(); rim.addArc(skia.Rect.MakeLTRB(-s * 0.42, -s * 0.21, s * 0.36, s * 0.21), 190, 90)
        c.drawPath(rim, paint((255, 214, 150), 0.45 * a * lit, stroke=s * 0.018))
        c.restore()


class TestBottle(Item):
    """A glass fat-test bottle (butyrometer) lying on the clay, side view: a long graduated stem and a bulb with a little
    milk; lit_t glints. TestBottle(x, y, L, t_in, rot=0, lit_t=None)"""
    z = 30

    def __init__(self, x, y, L, t_in, rot=0.0, lit_t=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.L, self.rot, self.lit_t = x, y, L, rot, lit_t

    def bounds(self, res):
        R = self.L
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        L = self.L
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-L * 0.5 + 18, -L * 0.05 + 14, L * 0.5 + 18, L * 0.07 + 14), 20, 20), paint(SH, 0.30 * a, blur=12))
        glass = paint((214, 226, 230), 0.55 * a)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-L * 0.5, -L * 0.025, L * 0.15, L * 0.025), L * 0.02, L * 0.02), glass)
        c.drawCircle(L * 0.28, 0, L * 0.14, glass)
        c.drawCircle(L * 0.28, 0, L * 0.10, paint(MILK, 0.85 * a))
        c.drawRect(skia.Rect.MakeLTRB(-L * 0.30, -L * 0.018, L * 0.12, L * 0.018), paint((236, 220, 170), 0.8 * a))
        for k in range(12):
            xx = -L * 0.45 + k * L * 0.05
            c.drawLine(xx, -L * 0.025, xx, -L * 0.008, paint((60, 60, 64), 0.6 * a, stroke=3))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-L * 0.5, -L * 0.025, L * 0.15, L * 0.025), L * 0.02, L * 0.02),
                    paint((255, 255, 255), 0.5 * a * lit, stroke=3))
        c.drawCircle(L * 0.28, 0, L * 0.14, paint((255, 255, 255), 0.5 * a * lit, stroke=3))
        c.drawRect(skia.Rect.MakeLTRB(L * 0.40, -L * 0.04, L * 0.50, L * 0.04), paint((60, 56, 52), a))      # the stopper
        c.restore()


class Spanner(Item):
    """A steel spanner lying on the clay (the engineers). Spanner(x, y, L, t_in, rot=0, lit_t=None)"""
    z = 30

    def __init__(self, x, y, L, t_in, rot=0.0, lit_t=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.L, self.rot, self.lit_t = x, y, L, rot, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.L, self.y - self.L, 2 * self.L, 2 * self.L)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        L = self.L
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        p = skia.Path()
        p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-L * 0.38, -L * 0.045, L * 0.38, L * 0.045), L * 0.04, L * 0.04))
        p.addCircle(-L * 0.42, 0, L * 0.11); p.addCircle(L * 0.42, 0, L * 0.10)
        c.save(); c.translate(16, 10); c.drawPath(p, paint(SH, 0.35 * a, blur=10)); c.restore()
        c.drawPath(p, _vgrad(0, -L * 0.1, 0, L * 0.1, [(200, 204, 208), (130, 134, 138)], None, a))
        c.drawRect(skia.Rect.MakeLTRB(-L * 0.57, -L * 0.04, -L * 0.42, L * 0.04), paint(CLAY, a))          # the open jaw
        c.drawCircle(L * 0.42, 0, L * 0.05, paint(CLAY, a))
        c.drawLine(-L * 0.3, -L * 0.03, L * 0.3, -L * 0.03, paint((255, 255, 255), 0.5 * a * lit, stroke=4))
        c.restore()


class AidCrate(Item):
    """A plain wooden aid crate seen from above, a stencilled word (generic: 'AID'); lit_t brightens it.
    AidCrate(x, y, w, h, t_in, word='AID', lit_t=None)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, word="AID", lit_t=None, rot=0.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.word, self.lit_t, self.rot = x, y, w, h, word, lit_t, rot

    def bounds(self, res):
        R = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def texts_for_check(self, res, t=None):
        return []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        drop(c, R, 0.45 * a, 50, 24)
        c.drawRect(R, paint(_mix((150, 116, 76), (210, 176, 124), 0.5 + 0.5 * lit), a))
        for k in range(1, 4):
            yy = R.top() + R.height() * k / 4
            c.drawLine(R.left(), yy, R.right(), yy, paint(WOOD_DK, 0.5 * a, stroke=6))
        c.drawRect(R, paint(WOOD_DK, a, stroke=18))
        draw_text(c, res, self.word, 0, self.h * 0.14, self.h * 0.36, "condb", (60, 40, 24), 0.75 * a, 0.12, "center")
        c.restore()


class MilkRoute(Item):
    """A route painted on the clay in lime dashes that draws on from pts[0] to pts[-1] over dur; milk drops then flow
    along it (towards the end) while it shows; stop_t freezes the drops and they fade (the strike); go_t restarts them.
    MilkRoute(pts, t_in, dur=1.0, width=16, rgb=FINK, flow=True, stop_t=None)"""
    z = 26

    def __init__(self, pts, t_in, dur=1.0, width=16, rgb=None, flow=True, stop_t=None, go_t=None, t_out=None, z=None,
                 sfx=True, drop_r=26, speed=520.0, gap=300.0, dash=(46, 30)):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.dur, self.wd, self.rgb = list(pts), dur, width, rgb or FINK
        self.flow, self.stop_t, self.go_t, self.drop_r, self.speed, self.gap, self.dash = flow, stop_t, go_t, drop_r, speed, gap, dash
        self.segs = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(self.pts, self.pts[1:])]
        self.total = sum(self.segs)

    def bounds(self, res):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 200, min(ys) - 200, max(xs) + 200, max(ys) + 200)

    def cues(self):
        return [("slide", self.t_in, 0.25, {})] if self.sfx else []

    def at(self, d):
        d = clamp(d, 0, self.total)
        for (a, b), L in zip(zip(self.pts, self.pts[1:]), self.segs):
            if d <= L:
                u = d / max(L, 1e-6)
                return a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
            d -= L
        return self.pts[-1]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        if a <= 0 or u <= 0:
            return
        dmax = self.total * u
        path = skia.Path(); path.moveTo(*self.pts[0])
        acc = 0.0
        for (p0, p1), L in zip(zip(self.pts, self.pts[1:]), self.segs):
            if acc + L <= dmax:
                path.lineTo(*p1)
            else:
                path.lineTo(*self.at(dmax))
                break
            acc += L
        pr = paint(self.rgb, 0.9 * a, stroke=self.wd); pr.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        pr.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPath(path, pr)
        if not self.flow or u < 1:
            return
        t_run = t
        da = 1.0
        if self.stop_t is not None and t >= self.stop_t and (self.go_t is None or t < self.go_t):
            t_run = self.stop_t
            da = 1 - ramp(t, self.stop_t + 0.3, 0.6)
        if da <= 0:
            return
        off = ((t_run - self.t_in - self.dur) * self.speed) % self.gap
        d = off
        while d < self.total:
            x, y = self.at(d)
            edge = clamp(d / 160) * clamp((self.total - d) / 160)
            c.drawCircle(x + 6, y + 5, self.drop_r, paint(SH, 0.25 * a * da * edge, blur=4))
            c.drawCircle(x, y, self.drop_r, paint(MILK, a * da * edge))
            d += self.gap


class Pin(Item):
    """A map pin on the clay: a brass-headed nail with a lime ring, its label painted beside it (side='r' / 'l' / 'b').
    Pin(x, y, label, t_in, size=96, side='r', lit_t=None, sub=None)"""
    z = 34

    def __init__(self, x, y, label, t_in, size=96, side="r", lit_t=None, sub=None, sub_size=None, t_out=None, z=None,
                 sfx=True, rgb=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.label, self.size, self.side, self.lit_t, self.sub = x, y, label, size, side, lit_t, sub
        self.sub_size = sub_size or max(66, size * 0.72)
        self.rgb = rgb or FINK

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 2400, self.y - 600, 4800, 1200)

    def cues(self):
        return [("pop", self.t_in, 0.3, {})] if self.sfx and self.t_in > 0.1 else []

    def _pos(self, res):
        if self.side == "r":
            return self.x + 90, self.y + self.size * 0.36, "left"
        if self.side == "l":
            return self.x - 90, self.y + self.size * 0.36, "right"
        return self.x, self.y + 80 + self.size * 0.75, "center"

    def texts_for_check(self, res, t=None):
        lx, ly, al = self._pos(res)
        out = []
        w = kit.text_width(res, self.label, self.size, "head", 0.03)
        cx = lx + (w / 2 if al == "left" else -w / 2 if al == "right" else 0)
        out.append((self.label, self.size, "head", (cx, ly)))
        if self.sub:
            w2 = kit.text_width(res, self.sub, self.sub_size, "condb", 0.03)
            cx2 = lx + (w2 / 2 if al == "left" else -w2 / 2 if al == "right" else 0)
            out.append((self.sub, self.sub_size, "condb", (cx2, ly + self.sub_size * 1.25)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        s = ease_out_back(ramp(t, self.t_in, 0.35))
        c.drawCircle(self.x, self.y, 70 * s, paint(_mix(FINK, ACC, lit if self.lit_t is not None else 0), 0.9 * a, stroke=12))
        c.drawCircle(self.x + 14, self.y + 9, 30, paint(SH, 0.5 * a, blur=6))
        c.drawCircle(self.x, self.y, 30 * s, _rgrad(self.x - 10, self.y - 10, 40, [BRASS_LT, BRASS, BRASS_DK], [0.0, 0.5, 1.0], a))
        lx, ly, al = self._pos(res)
        draw_text(c, res, self.label, lx, ly, self.size, "head", _mix(FINK, ACC, lit) if self.lit_t is not None else self.rgb, a, 0.03, al)
        if self.sub:
            draw_text(c, res, self.sub, lx, ly + self.sub_size * 1.25, self.sub_size, "condb", FMUTE, a, 0.03, al)


class Barrier(Item):
    """A bamboo pole that drops across a route (the strike): from a to b, falling in at t_in with a small bounce."""
    z = 36

    def __init__(self, a, b, t_in, width=46, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.wd = a, b, width

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.a, self.b
        return skia.Rect.MakeLTRB(min(x0, x1) - 300, min(y0, y1) - 300, max(x0, x1) + 300, max(y0, y1) + 300)

    def cues(self):
        return [("impact", self.t_in + 0.2, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.35); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        h = (1 - ease_out_back(u)) * 160
        (x0, y0), (x1, y1) = self.a, self.b
        c.drawLine(x0 + 30, y0 + 20 + h * 0.2, x1 + 30, y1 + 20 + h * 0.2, paint(SH, 0.45 * a * u, stroke=self.wd, blur=10))
        p = paint((196, 170, 104), a * clamp(u * 3), stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x0, y0 - h, x1, y1 - h, p)
        L = math.hypot(x1 - x0, y1 - y0)
        for k in range(1, int(L / 260)):
            f = k * 260 / L
            nx, ny = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f - h
            ang = math.atan2(y1 - y0, x1 - x0) + math.pi / 2
            c.drawLine(nx + math.cos(ang) * self.wd * 0.5, ny + math.sin(ang) * self.wd * 0.5,
                       nx - math.cos(ang) * self.wd * 0.5, ny - math.sin(ang) * self.wd * 0.5, paint((120, 98, 52), a * clamp(u * 3), stroke=8))
        c.drawLine(x0, y0 - h - self.wd * 0.25, x1, y1 - h - self.wd * 0.25, paint((240, 224, 170), 0.5 * a * clamp(u * 3), stroke=6))


class DayChits(Item):
    """n small day chits in a row (DAY 1 ... DAY n), laid out cream from t_in; at flip_t they flip to their dark side in
    a quick wave (left -> right over `wave` s): each shows a neel stroke. DayChits(x0, y, n, w, h, gap, t_in, flip_t)"""
    z = 33

    def __init__(self, x0, y, n, w, h, gap, t_in, flip_t, wave=1.2, t_out=None, z=None, sfx=True, label="DAY"):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.n, self.w, self.h, self.gap, self.flip_t, self.wave, self.label = x0, y, n, w, h, gap, flip_t, wave, label

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - self.h, self.x0 + self.n * (self.w + self.gap) + 200, self.y + self.h)

    def cues(self):
        return [("tick", self.flip_t + k * self.wave / self.n, 0.15, {}) for k in range(0, self.n, 3) if self.sfx]

    def texts_for_check(self, res, t=None):
        return []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for k in range(self.n):
            x = self.x0 + k * (self.w + self.gap)
            u = ramp(t, self.flip_t + k * self.wave / self.n, 0.18)
            sx = abs(math.cos(u * math.pi))
            R = skia.Rect.MakeXYWH(x + self.w / 2 * (1 - sx), self.y - self.h / 2, self.w * sx, self.h)
            drop(c, R, 0.3 * a, 16, 8)
            back = u >= 0.5
            c.drawRect(R, paint((54, 50, 52) if back else CARD, a))
            if not back and sx > 0.4:
                draw_text(c, res, str(k + 1), x + self.w / 2, self.y + self.h * 0.18, self.h * 0.42, "condb", MUTE, a * sx, 0.0, "center")
            if back and sx > 0.4:
                p = paint(ACC, a * sx, stroke=10); p.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawLine(x + self.w * 0.22, self.y - self.h * 0.28, x + self.w * 0.78, self.y + self.h * 0.28, p)


class RubberStamp(Item):
    """A rubber stamp pressed down at t_in with a small shake: a rotated double-ruled box with a word and a sub, in
    neel-indigo ink (on a chit) or lime (on the clay). RubberStamp(text, x, y, size, t_in, rot=-6, sub='', rgb=ACC_DK)"""
    z = 46

    def __init__(self, text, x, y, size, t_in, rot=-6.0, sub="", rgb=None, t_out=None, z=None, sfx=True, sub_size=None):
        super().__init__(t_in, t_out, z, sfx)
        self.text, self.x, self.y, self.size, self.rot, self.sub = text, x, y, size, rot, sub
        self.rgb = rgb or ACC_DK
        self.sub_size = sub_size or max(66, size * 0.42)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.size * 6, self.y - self.size * 2.5, self.size * 12, self.size * 5)

    def cues(self):
        return [("stamp", self.t_in, 0.5, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.03, 5, 0.18)] if self.sfx else []

    def texts_for_check(self, res, t=None):
        out = [(self.text, self.size, "head", (self.x, self.y))]
        if self.sub:
            out.append((self.sub, self.sub_size, "condb", (self.x, self.y + self.size * 0.95)))
        return out

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.12); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        s = 1.25 - 0.25 * ease_out_cubic(u)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        w = kit.text_width(res, self.text, self.size, "head", 0.06)
        if self.sub:
            w = max(w, kit.text_width(res, self.sub, self.sub_size, "condb", 0.06))
        H = self.size * (1.25 + (0.95 if self.sub else 0))
        R = skia.Rect.MakeLTRB(-w / 2 - 60, -self.size * 0.95, w / 2 + 60, -self.size * 0.95 + H + 40)
        c.drawRRect(skia.RRect.MakeRectXY(R, 18, 18), paint(self.rgb, 0.85 * a * u, stroke=14))
        c.drawRRect(skia.RRect.MakeRectXY(R.makeInset(26, 26), 12, 12), paint(self.rgb, 0.6 * a * u, stroke=6))
        draw_text(c, res, self.text, 0, 0, self.size, "head", self.rgb, 0.9 * a * u, 0.06, "center")
        if self.sub:
            draw_text(c, res, self.sub, 0, self.size * 0.95, self.sub_size, "condb", self.rgb, 0.85 * a * u, 0.06, "center")
        c.restore()


class Spill(Item):
    """Milk spilling over a can's rim into a spreading puddle on the clay (too much milk): the puddle grows from t_in
    over dur to radius r, lobed, with a soft wet edge. Spill(x, y, r, t_in, dur=1.6, dx=1.0)"""
    z = 24

    def __init__(self, x, y, r, t_in, dur=1.6, dx=1.0, dy=0.3, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.dur, self.dx, self.dy = x, y, r, dur, dx, dy

    def bounds(self, res):
        R = self.r * 2.4
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("slide", self.t_in, 0.2, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        r = self.r * u
        p = skia.Path()
        n = 18
        for k in range(n + 1):
            ang = 2 * math.pi * k / n
            rr = r * (0.75 + 0.35 * _hash(k * 3.1 + 1) + 0.25 * math.sin(ang * 3 + 1))
            px = self.x + math.cos(ang) * rr + self.dx * r * 0.45
            py = self.y + math.sin(ang) * rr * 0.8 + self.dy * r * 0.45
            if k == 0:
                p.moveTo(px, py)
            else:
                p.lineTo(px, py)
        p.close()
        c.drawPath(p, paint((70, 54, 40), 0.35 * a, blur=r * 0.08 + 1))           # the wet edge darkening the clay
        c.drawPath(p, paint(MILK, 0.95 * a))
        c.drawPath(p, paint((255, 255, 255), 0.6 * a, stroke=max(2.0, r * 0.03)))


# ===================================================================== generic marks (from L039 / L038, recoloured)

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
    """A neel pulse from a point (something lands): two expanding rings. Ping(x, y, t_in, r=260, rings=2)"""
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
    """Lets an old station sink back into the clay: the plain board drawn over a world rect at `strength`."""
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
    """A board is struck: a soft flash over it, a neel frame that grows and fades, a small shake (sound "stamp")."""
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


class PayoffSlate(Item):
    """The chapter's payoff CHALKED onto its U slate at t_in (left -> right, line by line): a kicker, the line, and the
    accent line in neel chalk. PayoffSlate(x, y, t_in, kicker, line, accent)"""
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
    """A J signboard's numeral is repainted NEEL as its chapter starts (a small flash, a ring). (x, y) = the board's centre."""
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
        draw_text(c, res, self.numeral, R.left() + 230, self.y + 300, 700, "fig", ACC, a, 0.0, "left")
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
    """The honesty line fixed in the FRAME (not the world): one line at the top right, 20 px caps at 1080p, dark ink on
    a pale strip. Stage 1 does not show it (t_in 1e9); stage 4 decides."""
    z = 97

    def __init__(self, text, t_in, t_out=None, size_frac=0.0300, base_frac=0.052, right_frac=0.965):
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
        c.drawRect(skia.Rect.MakeLTRB(W * self.rf - w - fs * 0.5, y - fs * 0.95, W * self.rf + fs * 0.5, y + fs * 0.35), paint(CARD, 0.85 * a))
        draw_text(c, res, self.text, W * self.rf, y, fs, "condb", INK, 0.9 * a, 0.05, "right")
        c.restore()


class TinSign(Item):
    """A small painted indigo tin sign lying on the clay (lime-white letters, nail heads), e.g. a village society's
    board. TinSign(x, y, w, h, t_in, text, size=None, lit_t=None) (x, y) = centre."""
    z = 31

    def __init__(self, x, y, w, h, t_in, text, size=None, lit_t=None, rot=0.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.text, self.lit_t, self.rot = x, y, w, h, text, lit_t, rot
        self.size = size or h * 0.42

    def bounds(self, res):
        R = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def _sz(self, res):
        return min(self.size, kit.fit(res, self.text, self.w - 120, "condb", 0.04))

    def texts_for_check(self, res, t=None):
        return [(self.text, self._sz(res), "condb", (self.x, self.y + self.h * 0.15))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        drop(c, R, 0.45 * a, 40, 18)
        c.drawRect(R.makeOutset(18, 18), paint(WOOD, a))
        c.save(); c.clipRect(R)
        _tile(c, tin_tex(), R, 900.0, skia.Paint(), off=(R.left(), R.top()))
        c.restore()
        for (sx, sy) in ((R.left() + 40, R.top() + 40), (R.right() - 40, R.top() + 40), (R.left() + 40, R.bottom() - 40), (R.right() - 40, R.bottom() - 40)):
            c.drawCircle(sx, sy, 12, paint((170, 166, 160), a))
        draw_text(c, res, self.text, 0, self.h * 0.15, self._sz(res), "condb", _mix((120, 130, 170), FINK, lit), a, 0.04, "center")
        c.restore()


# ====================================================================== stage 2 (31 Dec 2026): chapters II and III
# (generic drawn objects; every building and machine is an ILLUSTRATION, labelled where it could pass for the real thing)

def _tiles(c, R, a, base=(160, 92, 62), row=46.0, seed=0.0):
    """Mangalore-tile roof rows inside rect R (already clipped by the caller): warm terracotta, row shadows, a few
    darker tiles (cheap: one rect per row and a handful of dabs)"""
    c.drawRect(R, paint(base, a))
    y = R.top()
    k = 0
    while y < R.bottom():
        h = _hash(seed + k * 1.37)
        c.drawRect(skia.Rect.MakeLTRB(R.left(), y, R.right(), y + row * 0.55), paint(_mix(base, (200, 128, 92), 0.25 + 0.25 * h), a * 0.55))
        c.drawRect(skia.Rect.MakeLTRB(R.left(), y + row - 7, R.right(), y + row), paint((70, 36, 24), a * 0.45))
        for j in range(4):
            hx = _hash(seed + k * 3.1 + j * 7.7)
            c.drawRect(skia.Rect.MakeXYWH(R.left() + hx * (R.width() - 60), y + 4, 52, row - 12), paint((110, 60, 40), a * 0.35))
        y += row
        k += 1


def _tin(c, R, a, base=(150, 152, 148), pitch=34.0, vertical=True):
    """a corrugated galvanised-iron sheet inside rect R (stripes, a few rust streaks)"""
    c.drawRect(R, paint(base, a))
    if vertical:
        x = R.left()
        while x < R.right():
            c.drawRect(skia.Rect.MakeLTRB(x, R.top(), x + pitch * 0.35, R.bottom()), paint((255, 255, 255), a * 0.10))
            c.drawRect(skia.Rect.MakeLTRB(x + pitch * 0.62, R.top(), x + pitch * 0.80, R.bottom()), paint((40, 40, 40), a * 0.12))
            x += pitch
    for j in range(5):
        h = _hash(R.left() * 0.01 + j * 5.3)
        c.drawOval(skia.Rect.MakeXYWH(R.left() + h * (R.width() - 120), R.top() + _hash(j * 2.9) * R.height() * 0.7, 60 + 80 * h,
                                      R.height() * 0.25), paint((140, 92, 60), a * 0.14, blur=10))


class Shed(Item):
    """A generic building seen from straight above (an ILLUSTRATION, never a real building): a Mangalore-tile ('tile') or
    corrugated-iron ('tin') roof with a ridge, a low annex, an optional brick chimney with drifting smoke (a creamery's
    boiler) and an optional loading dock with crates. Shed(x, y, w, h, t_in, roof='tile', chimney=True, dock=False,
    lit_t=None) (x, y) = centre of the main roof."""
    z = 28

    def __init__(self, x, y, w, h, t_in, roof="tile", chimney=True, dock=False, lit_t=None, t_out=None, z=None, sfx=False,
                 smoke_t=None, yard=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.roof, self.chimney, self.dock, self.lit_t = x, y, w, h, roof, chimney, dock, lit_t
        self.smoke_t, self.yard = smoke_t, yard

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def texts_for_check(self, res, t=None):
        return []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        lit = ramp(t, self.lit_t, 0.4) if self.lit_t is not None else 1.0
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y)
        main = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        ann = skia.Rect.MakeXYWH(-w / 2 + w * 0.08, h / 2 - 10, w * 0.42, h * 0.34)
        if self.yard:                                             # a lime-washed compound wall (a gate on the right), drying cans
            Y = skia.Rect.MakeLTRB(-w / 2 - 70, -h / 2 - 70, w / 2 + 70, h / 2 + h * 0.34 + 60)
            c.drawRect(Y, paint((122, 100, 78), 0.35 * a))
            wp = paint(LIME_DK, 0.95 * a, stroke=26)
            c.drawLine(Y.left(), Y.top(), Y.right(), Y.top(), wp); c.drawLine(Y.left(), Y.top(), Y.left(), Y.bottom(), wp)
            c.drawLine(Y.left(), Y.bottom(), Y.right(), Y.bottom(), wp)
            c.drawLine(Y.right(), Y.top(), Y.right(), Y.centerY() - 90, wp); c.drawLine(Y.right(), Y.centerY() + 90, Y.right(), Y.bottom(), wp)
            for j, (cx_, cy_) in enumerate(((w * 0.18, h / 2 + h * 0.12), (w * 0.30, h / 2 + h * 0.20), (w * 0.42, h / 2 + h * 0.10))):
                draw_can(c, cx_, cy_, h * 0.075, a, upside=True)
        for R in (main, ann):
            c.drawRect(R.makeOffset(70 * SH_DX, 70 * SH_DY), paint(SH, 0.5 * a, blur=26))
        for R, sd in ((ann, 2.0), (main, 0.0)):
            for half, k in ((skia.Rect.MakeLTRB(R.left(), R.top(), R.right(), R.centerY()), 1.0),
                            (skia.Rect.MakeLTRB(R.left(), R.centerY(), R.right(), R.bottom()), 0.78)):
                c.save(); c.clipRect(half)
                if self.roof == "tile":
                    _tiles(c, half, a, base=_mix((88, 58, 44), (150, 96, 70), (0.55 + 0.45 * lit) * k), seed=sd + k)
                else:
                    _tin(c, half, a, base=_mix((96, 98, 96), (158, 160, 156), (0.55 + 0.45 * lit) * k))
                c.restore()
            c.drawRect(skia.Rect.MakeLTRB(R.left(), R.centerY() - 14, R.right(), R.centerY() + 14),
                       paint(_mix((90, 60, 46), (190, 150, 120), lit) if self.roof == "tile" else (186, 188, 184), a))
            c.drawRect(R, paint((50, 34, 26), 0.8 * a, stroke=10))
        if self.dock:                                             # a loading dock: a concrete apron and generic crates
            D = skia.Rect.MakeXYWH(-w / 2 + w * 0.12, h / 2 + 4, w * 0.76, h * 0.22)
            c.drawRect(D, paint((150, 146, 136), a))
            c.drawRect(D, paint((90, 86, 80), 0.6 * a, stroke=6))
            for j in range(4):
                bx = D.left() + 40 + j * (D.width() - 80) / 4
                B = skia.Rect.MakeXYWH(bx, D.top() + 22, D.width() / 4 - 40, D.height() - 44)
                drop(c, B, 0.35 * a, 14, 8)
                c.drawRect(B, paint((176, 140, 92), a)); c.drawRect(B, paint(WOOD_DK, 0.8 * a, stroke=6))
        if self.chimney:                                          # the boiler's brick chimney and its smoke
            cx, cy, s = w / 2 - w * 0.16, -h / 2 + h * 0.22, max(70.0, w * 0.075)
            c.drawRect(skia.Rect.MakeXYWH(cx - s / 2 + 60 * SH_DX, cy - s / 2 + 60 * SH_DY, s, s), paint(SH, 0.5 * a, blur=12))
            c.drawRect(skia.Rect.MakeXYWH(cx - s / 2, cy - s / 2, s, s), paint((128, 72, 52), a))
            c.drawRect(skia.Rect.MakeXYWH(cx - s / 2, cy - s / 2, s, s), paint((70, 40, 30), a, stroke=6))
            c.drawRect(skia.Rect.MakeXYWH(cx - s * 0.28, cy - s * 0.28, s * 0.56, s * 0.56), paint((26, 20, 18), a))
            if self.smoke_t is None or t >= self.smoke_t:
                for j in range(7):
                    u = ((t * 0.22 + j / 7.0) % 1.0)
                    sx = cx + u * w * 0.55 + 30 * math.sin(j * 2.1 + t * 0.7)
                    sy = cy + u * h * 0.30 - 20 * math.cos(j * 1.3)
                    r = s * (0.5 + 1.6 * u)
                    c.drawCircle(sx, sy, r, paint((226, 222, 212), a * 0.50 * (1 - u) * (1 - u), blur=r * 0.30))
        c.restore()


class Sack(Item):
    """A generic jute sack seen from above (powder): a plump body, the tied neck's two ears, a weave; it pops in at t_in.
    Sack(x, y, w, h, t_in, rot=0, lit_t=None)"""
    z = 31

    def __init__(self, x, y, w, h, t_in, rot=0.0, lit_t=None, pop=True, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rot, self.lit_t, self.pop = x, y, w, h, rot, lit_t, pop

    def bounds(self, res):
        R = max(self.w, self.h) * 1.3
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("tick", self.t_in, 0.2, {})] if (self.sfx and self.pop and self.t_in > 0.1) else []

    def texts_for_check(self, res, t=None):
        return []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.35)
        a = self.fade(t) * clamp(u * 2.5)
        if a <= 0:
            return
        s = ease_out_back(u) if self.pop else 1.0
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        body = skia.Path(); body.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2 + h * 0.08, w, h * 0.92), w * 0.28, w * 0.28))
        c.save(); c.translate(w * 0.12 * SH_DX + 10, w * 0.12 * SH_DY + 8); c.drawPath(body, paint(SH, 0.45 * a, blur=w * 0.06)); c.restore()
        c.drawPath(body, _rgrad(-w * 0.18, -h * 0.1, w * 0.9, [_mix(JUTE, (236, 210, 160), 0.5 * lit), JUTE, (120, 92, 56)], [0.0, 0.6, 1.0], a))
        c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True)
        for k in range(int(h / 22) + 2):
            yy = -h / 2 + k * 22
            c.drawLine(-w / 2, yy, w / 2, yy, paint((96, 72, 42), 0.16 * a, stroke=3))
        for k in range(int(w / 22) + 2):
            xx = -w / 2 + k * 22
            c.drawLine(xx, -h / 2, xx, h / 2, paint((250, 230, 190), 0.10 * a, stroke=3))
        c.restore()
        for sx in (-1, 1):                                       # the tied neck's ears
            c.drawOval(skia.Rect.MakeXYWH(sx * w * 0.22 - w * 0.13, -h / 2 - h * 0.02, w * 0.26, h * 0.16), paint(_mix(JUTE, (90, 70, 40), 0.3), a))
        c.drawLine(-w * 0.2, -h / 2 + h * 0.08, w * 0.2, -h / 2 + h * 0.08, paint((90, 66, 36), a, stroke=max(4.0, w * 0.03)))
        c.restore()


class ButterBlock(Item):
    """A block of butter in plain paper (generic: no print), seen from above; pops in at t_in. ButterBlock(x, y, w, h, t_in)"""
    z = 31

    def __init__(self, x, y, w, h, t_in, rot=0.0, lit_t=None, pop=True, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rot, self.lit_t, self.pop = x, y, w, h, rot, lit_t, pop

    def bounds(self, res):
        R = max(self.w, self.h) * 1.3
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("tick", self.t_in, 0.2, {})] if (self.sfx and self.pop and self.t_in > 0.1) else []

    def texts_for_check(self, res, t=None):
        return []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.35)
        a = self.fade(t) * clamp(u * 2.5)
        if a <= 0:
            return
        s = ease_out_back(u) if self.pop else 1.0
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        drop(c, R, 0.40 * a, 26, 14)
        c.drawRect(R, paint((246, 242, 226), a))                  # the paper
        c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, -w / 2 + w * 0.16, h / 2), paint((242, 222, 146), a))   # butter at the ends
        c.drawRect(skia.Rect.MakeLTRB(w / 2 - w * 0.16, -h / 2, w / 2, h / 2), paint((236, 214, 136), a))
        for k in (0.30, 0.70):
            c.drawLine(-w / 2 + w * 0.16, -h / 2 + h * k, w / 2 - w * 0.16, -h / 2 + h * k, paint((200, 194, 176), 0.6 * a, stroke=4))
        c.drawLine(-w / 2 + w * 0.16, -h / 2, -w / 2 + w * 0.16, h / 2, paint((210, 200, 170), 0.8 * a, stroke=5))
        c.drawLine(w / 2 - w * 0.16, -h / 2, w / 2 - w * 0.16, h / 2, paint((210, 200, 170), 0.8 * a, stroke=5))
        c.drawRect(R, paint((150, 140, 116), 0.7 * a, stroke=4))
        c.restore()


class FreshCan(Item):
    """An open can of fresh milk; from spoil_t the milk sours (a sour tint, curds). FreshCan(x, y, r, t_in, spoil_t=None)"""
    z = 30

    def __init__(self, x, y, r, t_in, spoil_t=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.spoil_t = x, y, r, spoil_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 2, self.y - self.r * 2, self.r * 4, self.r * 4)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        draw_can(c, x, y, r, a, lid=False, milk=True)
        u = ramp(t, self.spoil_t, 0.8) if self.spoil_t is not None else 0.0
        if u > 0:
            c.drawCircle(x, y, r * 0.46, paint((196, 186, 132), 0.75 * a * u))
            for k in range(9):
                ang = k * 2.4
                rr = r * 0.32 * _hash(k * 1.9)
                c.drawCircle(x + math.cos(ang) * rr, y + math.sin(ang) * rr, r * (0.04 + 0.05 * _hash(k * 4.1)), paint((238, 232, 200), 0.9 * a * u))


class DryerSketch(Item):
    """A generic SPRAY-DRYER drawn as a side-view sketch on a cream sheet lying on the clay (an ILLUSTRATION): a tall
    chamber with a cone below, a spray nozzle fed by a milk pipe, a hot-air inlet, powder falling out into a sack. From
    run_t the spray mists and the powder falls. Labels from `labels` (title, milk, air, out, note).
    DryerSketch(x, y, w, h, t_in, labels, run_t=None) (x, y) = centre of the sheet."""
    z = 38

    def __init__(self, x, y, w, h, t_in, labels, run_t=None, t_out=None, z=None, sfx=True, size=70):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.L, self.run_t, self.size = x, y, w, h, dict(labels), run_t, size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("slide", self.run_t, 0.25, {})] if (self.sfx and self.run_t is not None) else []

    def _geo(self):
        x0, y0, w, h = self.x - self.w / 2, self.y - self.h / 2, self.w, self.h
        cx = x0 + w * 0.47
        return dict(cx=cx, top=y0 + h * 0.24, bot=y0 + h * 0.60, half=w * 0.24, cone=y0 + h * 0.76, out=y0 + h * 0.80,
                    nz=y0 + h * 0.20, x0=x0, y0=y0, w=w, h=h)

    def texts_for_check(self, res, t=None):
        g, s, L = self._geo(), self.size, self.L
        out = [(L["title"], s * 1.1, "condb", (g["x0"] + g["w"] / 2, g["y0"] + 60 + s * 1.1))]
        wm = kit.text_width(res, L["milk"], s, "condb", 0.03)
        out.append((L["milk"], s, "condb", (g["x0"] + 70 + wm / 2, g["nz"] - 40)))
        wa = kit.text_width(res, L["air"], s, "condb", 0.03)
        out.append((L["air"], s, "condb", (g["x0"] + g["w"] - 70 - wa / 2, g["top"] + g["h"] * 0.10 - 34)))
        wo = kit.text_width(res, L["out"], s, "condb", 0.03)
        out.append((L["out"], s, "condb", (g["cx"] + g["w"] * 0.14 + wo / 2, g["y0"] + g["h"] * 0.90)))
        out.append((L["note"], 66, "condb", (g["x0"] + g["w"] / 2, g["y0"] + g["h"] - 50)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        g, s, L = self._geo(), self.size, self.L
        R = skia.Rect.MakeXYWH(g["x0"], g["y0"], g["w"], g["h"])
        drop(c, R, 0.34 * a, 40, 22)
        c.drawRect(R, paint(PAPER, a))
        for k in range(1, int(g["w"] / 90)):                     # a faint drafting grid
            c.drawLine(R.left() + k * 90, R.top() + 30, R.left() + k * 90, R.bottom() - 30, paint(ACC_LT, 0.10 * a, stroke=2))
        for k in range(1, int(g["h"] / 90)):
            c.drawLine(R.left() + 30, R.top() + k * 90, R.right() - 30, R.top() + k * 90, paint(ACC_LT, 0.10 * a, stroke=2))
        c.drawRect(R.makeInset(30, 30), paint((200, 190, 170), 0.6 * a, stroke=3))
        ink = paint(ACC_DK, a, stroke=10)
        cx, top, bot, half, cone, out = g["cx"], g["top"], g["bot"], g["half"], g["cone"], g["out"]
        ch = skia.Path()                                          # the chamber and its cone
        ch.moveTo(cx - half, top); ch.lineTo(cx + half, top); ch.lineTo(cx + half, bot); ch.lineTo(cx + 34, cone)
        ch.lineTo(cx + 34, out); ch.lineTo(cx - 34, out); ch.lineTo(cx - 34, cone); ch.lineTo(cx - half, bot); ch.close()
        c.drawPath(ch, paint((206, 222, 242), 0.75 * a))
        run = ramp(t, self.run_t, 0.5) if self.run_t is not None else 0.0
        if run > 0:                                               # the mist and the falling powder
            c.save(); c.clipPath(ch, skia.ClipOp.kIntersect, True)
            for k in range(70):
                ph = (_hash(k * 1.7) + t * (0.35 + 0.25 * _hash(k * 3.3))) % 1.0
                spread = (half - 30) * (0.15 + 0.85 * ph) * (2 * _hash(k * 5.9) - 1)
                py = top + 60 + ph * (bot - top - 40) + ph * ph * (cone - bot) * 0.9
                px = cx + spread * (1 - 0.8 * max(0.0, (py - bot) / max(1.0, cone - bot)))
                c.drawCircle(px, py, 8 + 6 * _hash(k * 2.2), paint((255, 255, 255) if ph < 0.55 else (214, 186, 120), 0.95 * a * run))
            c.restore()
        c.drawPath(ch, ink)
        c.drawLine(g["x0"] + 70, g["nz"], cx, g["nz"], ink)       # the milk pipe and the nozzle
        c.drawLine(cx, g["nz"], cx, top + 30, ink)
        c.drawRect(skia.Rect.MakeXYWH(cx - 26, top + 20, 52, 34), paint(ACC_DK, a))
        if run > 0:
            for k in range(7):
                ang = math.radians(60 + k * 10)
                c.drawLine(cx, top + 56, cx + math.cos(ang) * 120 * run, top + 56 + math.sin(ang) * 120 * run, paint(ACC_DK, 0.6 * a, stroke=5))
        ax = g["x0"] + g["w"] - 70                                # the hot-air inlet (wavy arrows)
        ay = top + g["h"] * 0.10
        c.drawLine(cx + half, ay, ax, ay, ink)
        for k in range(3):
            p = skia.Path(); xx = cx + half + 60 + k * 70
            p.moveTo(xx + 50, ay + 40); p.quadTo(xx + 25, ay + 60, xx + 10, ay + 40)
            c.drawPath(p, paint(ACC_DK, 0.6 * a, stroke=6))
        ah = skia.Path(); ah.moveTo(cx + half + 8, ay); ah.lineTo(cx + half + 50, ay - 26); ah.lineTo(cx + half + 50, ay + 26); ah.close()
        c.drawPath(ah, paint(ACC_DK, a))
        sx, sy = cx, g["y0"] + g["h"] * 0.86                      # the sack under the outlet
        sk = skia.Path(); sk.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(sx - 70, sy - 40, 140, 120), 30, 30))
        c.drawPath(sk, paint(JUTE, 0.6 * a)); c.drawPath(sk, paint(ACC_DK, a, stroke=7))
        if run > 0:
            for k in range(6):
                ph = (t * 1.3 + k / 6.0) % 1.0
                c.drawCircle(cx + 8 * math.sin(k * 2.0), out + ph * (sy - 40 - out), 8, paint((196, 160, 96), a * run))
        draw_text(c, res, L["title"], g["x0"] + g["w"] / 2, g["y0"] + 60 + s * 1.1, s * 1.1, "condb", INK, a, 0.04, "center")
        draw_text(c, res, L["milk"], g["x0"] + 70, g["nz"] - 40, s, "condb", ACC_DK, a, 0.03, "left")
        draw_text(c, res, L["air"], g["x0"] + g["w"] - 70, ay - 34, s, "condb", ACC_DK, a, 0.03, "right")
        draw_text(c, res, L["out"], cx + g["w"] * 0.14, g["y0"] + g["h"] * 0.90, s, "condb", ACC_DK, a, 0.03, "left")
        draw_text(c, res, L["note"], g["x0"] + g["w"] / 2, g["y0"] + g["h"] - 50, 66, "condb", ACC_DK, a, 0.08, "center")


class OpenCrate(Item):
    """A wooden crate seen from above whose lid slides off at open_t (lid boards, rope handles): inside, straw and generic
    contents: 'cans' (two small aluminium cans: equipment), 'gear' (a machine gear and bolts) or 'papers' (rolled drawings
    and a manual: technical aid). OpenCrate(x, y, w, h, t_in, open_t, contents='gear', rot=0)"""
    z = 33

    def __init__(self, x, y, w, h, t_in, open_t, contents="gear", rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.open_t, self.contents, self.rot = x, y, w, h, open_t, contents, rot

    def bounds(self, res):
        R = max(self.w, self.h) * 1.8
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("slide", self.open_t, 0.3, {})] if (self.sfx and self.open_t is not None) else []

    def texts_for_check(self, res, t=None):
        return []

    def _contents(self, c, a):
        w, h = self.w, self.h
        if self.contents == "cans":
            draw_can(c, -w * 0.18, 0, h * 0.24, a); draw_can(c, w * 0.20, h * 0.04, h * 0.22, a)
        elif self.contents == "gear":
            gx, gy, R = -w * 0.08, 0, h * 0.30
            p = skia.Path()
            n = 12
            for k in range(n * 2):
                ang = math.pi * k / n
                rr = R if k % 2 == 0 else R * 0.80
                (p.moveTo if k == 0 else p.lineTo)(gx + math.cos(ang) * rr, gy + math.sin(ang) * rr)
            p.close()
            c.drawPath(p, _rgrad(gx - R * 0.3, gy - R * 0.3, R * 1.5, [(220, 224, 226), (130, 134, 138)], None, a))
            c.drawCircle(gx, gy, R * 0.28, paint((60, 52, 44), a))
            for k in range(3):
                bx = w * 0.26; by = -h * 0.22 + k * h * 0.2
                c.drawCircle(bx, by, h * 0.06, paint((170, 174, 178), a)); c.drawCircle(bx, by, h * 0.025, paint((80, 84, 88), a))
        else:
            for k in range(3):
                ry = -h * 0.22 + k * h * 0.17
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w * 0.38, ry - h * 0.06, w * 0.46, h * 0.12), h * 0.06, h * 0.06),
                            paint((214, 226, 240), a))
                c.drawCircle(-w * 0.38 + h * 0.06, ry, h * 0.05, paint((160, 180, 210), a))
            B = skia.Rect.MakeXYWH(w * 0.12, -h * 0.25, w * 0.26, h * 0.44)
            c.drawRect(B, paint((236, 230, 214), a)); c.drawRect(B, paint((120, 110, 96), a, stroke=5))
            for k in range(4):
                c.drawLine(B.left() + 14, B.top() + 30 + k * 24, B.right() - 14, B.top() + 30 + k * 24, paint((150, 140, 124), a, stroke=4))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        op = ease_in_out(ramp(t, self.open_t, 0.6)) if self.open_t is not None else 0.0
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        drop(c, R, 0.45 * a, 50, 24)
        c.drawRect(R, paint((150, 112, 70), a))                   # the box's walls
        I = R.makeInset(26, 26)
        c.drawRect(I, paint((70, 50, 32), a))
        if op > 0:
            c.save(); c.clipRect(I)
            for k in range(60):                                   # straw
                sx = I.left() + _hash(k * 1.3) * I.width(); sy = I.top() + _hash(k * 2.7) * I.height()
                ang = _hash(k * 4.4) * math.pi
                c.drawLine(sx, sy, sx + math.cos(ang) * 46, sy + math.sin(ang) * 46, paint((214, 184, 110), 0.8 * a, stroke=5))
            self._contents(c, a)
            c.restore()
        c.drawRect(R, paint(WOOD_DK, a, stroke=14))
        if op < 1:                                                # the lid slides off to the upper right
            c.save(); c.translate(w * 0.95 * op, -h * 0.55 * op); c.rotate(14 * op)
            la = a * (1 - 0.6 * op)
            L = R.makeInset(6, 6)
            c.drawRect(L.makeOffset(16, 14), paint(SH, 0.35 * la, blur=10))
            c.drawRect(L, paint((178, 140, 94), la))
            for k in range(1, 4):
                yy = L.top() + L.height() * k / 4
                c.drawLine(L.left(), yy, L.right(), yy, paint(WOOD_DK, 0.55 * la, stroke=6))
            for dx in (-1, 1):
                c.drawLine(dx * w * 0.30, L.top(), dx * w * 0.30, L.bottom(), paint((150, 112, 70), la, stroke=18))
            for dx in (-1, 1):                                    # rope handles
                c.drawOval(skia.Rect.MakeXYWH(dx * (w / 2 - 6) - 22, -34, 44, 68), paint(JUTE, la, stroke=10))
            c.restore()
        c.restore()


class PlantPlan(Item):
    """A plan of a generic plant painted on the clay in lime lines (an ILLUSTRATION, not the real plan): outer walls, rooms,
    a round dryer tower and a chimney; the lines draw on from t_in over dur (as if painted), then a faint lime wash.
    PlantPlan(x, y, w, h, t_in, dur=1.2)"""
    z = 27

    def __init__(self, x, y, w, h, t_in, dur=1.2, t_out=None, z=None, sfx=True, width=14, ghost_t=None):
        super().__init__(t_in if ghost_t is None else min(t_in, ghost_t), t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.dur, self.wd = x, y, w, h, dur, width
        self.t_paint, self.ghost_t = t_in, ghost_t
        x0, y0 = x - w / 2, y - h / 2
        self.polys = [
            [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h), (x0, y0)],
            [(x0 + w * 0.42, y0), (x0 + w * 0.42, y0 + h)],
            [(x0, y0 + h * 0.55), (x0 + w * 0.42, y0 + h * 0.55)],
            [(x0 + w * 0.42, y0 + h * 0.70), (x0 + w, y0 + h * 0.70)],
        ]
        self.tower = (x0 + w * 0.70, y0 + h * 0.36, min(w, h) * 0.22)
        self.chim = (x0 + w * 0.16, y0 + h * 0.26, min(w, h) * 0.07)
        self.segs = []
        for pl in self.polys:
            for a_, b_ in zip(pl, pl[1:]):
                self.segs.append((a_, b_, math.hypot(b_[0] - a_[0], b_[1] - a_[1])))
        self.total = sum(s[2] for s in self.segs)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pencil", self.t_paint, 0.35, {})] if (self.sfx and self.t_paint > 0.1) else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if self.ghost_t is not None and a > 0:                    # the plan laid out faintly (dashed) before it is painted
            g = ramp(t, self.ghost_t, 0.3) * (1 - ramp(t, self.t_paint + self.dur, 0.4))
            if g > 0:
                pg = paint(GHOST, 0.55 * a * g, stroke=self.wd * 0.6); pg.setPathEffect(skia.DashPathEffect.Make([30, 24], 0))
                for (a_, b_, L) in self.segs:
                    c.drawLine(a_[0], a_[1], b_[0], b_[1], pg)
                tx, ty, tr = self.tower
                c.drawCircle(tx, ty, tr, pg)
        u = ease_in_out(ramp(t, self.t_paint, self.dur))
        if a <= 0 or u <= 0:
            return
        wash = ramp(t, self.t_paint + self.dur, 0.5)
        if wash > 0:
            c.drawRect(skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h), paint(LIME, 0.07 * a * wash))
        p = paint(FINK, 0.92 * a, stroke=self.wd)
        dmax, acc = self.total * u, 0.0
        for (a_, b_, L) in self.segs:
            if acc >= dmax:
                break
            f = min(1.0, (dmax - acc) / max(L, 1e-6))
            c.drawLine(a_[0], a_[1], a_[0] + (b_[0] - a_[0]) * f, a_[1] + (b_[1] - a_[1]) * f, p)
            acc += L
        v = ramp(t, self.t_paint + self.dur * 0.6, 0.5)
        if v > 0:
            tx, ty, tr = self.tower
            path = skia.Path(); path.addArc(skia.Rect.MakeLTRB(tx - tr, ty - tr, tx + tr, ty + tr), -90, 359.9 * v)
            c.drawPath(path, p)
            c.drawCircle(tx, ty, tr * 0.45, paint(FINK, 0.6 * a * v, stroke=self.wd * 0.7))
            hx, hy, hr = self.chim
            c.drawRect(skia.Rect.MakeLTRB(hx - hr, hy - hr, hx + hr, hy + hr), paint(FINK, 0.9 * a * v, stroke=self.wd * 0.8))


class CanPile(Item):
    """n cans in a grid (cols per row, pitch p) present from t_in; from drain_t they leave one by one in a wave (`wave` s),
    each sliding to `to` (the dryer's intake) as it shrinks and fades. CanPile(x0, y0, r, n, t_in, drain_t, to, cols=4)"""
    z = 30

    def __init__(self, x0, y0, r, n, t_in, drain_t, to, cols=4, pitch=None, wave=2.0, travel=0.55, t_out=None, z=None, sfx=True,
                 back=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.r, self.n, self.drain_t, self.to, self.cols, self.wave, self.travel = x0, y0, r, n, drain_t, to, cols, wave, travel
        self.back = back
        self.p = pitch or r * 2.4

    def xy(self, i):
        return self.x0 + (i % self.cols) * self.p, self.y0 + (i // self.cols) * self.p

    def bounds(self, res):
        rows = (self.n + self.cols - 1) // self.cols
        R = skia.Rect.MakeLTRB(self.x0 - self.r * 2, self.y0 - self.r * 2, self.x0 + self.cols * self.p + self.r * 2,
                               self.y0 + rows * self.p + self.r * 2)
        R.join(skia.Rect.MakeXYWH(self.to[0] - 300, self.to[1] - 300, 600, 600))
        return R

    def cues(self):
        if not self.sfx or self.drain_t is None:
            return []
        return [("tick", self.drain_t + k * self.wave / self.n, 0.15, {}) for k in range(0, self.n, 2)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for i in range(self.n - 1, -1, -1):
            x, y = self.xy(i)
            t0 = self.drain_t + (self.n - 1 - i) * self.wave / self.n if self.drain_t is not None else None
            u = ramp(t, t0, self.travel) if t0 is not None else 0.0
            if u >= 1:
                if not self.back:
                    continue
                v = ease_in_out(ramp(t, t0 + self.travel + 0.1, 0.45))
                if v <= 0:
                    continue
                px, py = self.to[0] + (x - self.to[0]) * v, self.to[1] + (y - self.to[1]) * v - math.sin(math.pi * v) * self.r * 0.8
                draw_can(c, px, py, self.r * (0.35 + 0.65 * v), a * clamp(v * 3), upside=True)
                continue
            e = ease_in_out(u)
            px, py = x + (self.to[0] - x) * e, y + (self.to[1] - y) * e - math.sin(math.pi * e) * self.r * 1.2
            draw_can(c, px, py, self.r * (1 - 0.65 * e), a * (1 - ramp(u, 0.7, 0.3)), lid=u <= 0.05, milk=u > 0.05, rot=20 * e)


class DryerTop(Item):
    """A generic spray-dryer chamber seen from straight above (an ILLUSTRATION): a big steel drum (rings, bolts), an
    intake hopper on the left, a chute to the right; from run_t a ring of milk mist swirls inside.
    DryerTop(x, y, r, t_in, run_t=None, stop_t=None, lit_t=None)"""
    z = 29

    def __init__(self, x, y, r, t_in, run_t=None, stop_t=None, lit_t=None, dim_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.run_t, self.stop_t, self.lit_t, self.dim_t = x, y, r, run_t, stop_t, lit_t, dim_t

    def bounds(self, res):
        R = self.r * 2.2
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("slide", self.run_t, 0.25, {})] if (self.sfx and self.run_t is not None and self.run_t > 0.1) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        if self.dim_t is not None:
            lit *= 1 - 0.55 * ramp(t, self.dim_t, 0.5)
        hop = skia.Rect.MakeXYWH(x - r * 1.55, y - r * 0.30, r * 0.62, r * 0.60)      # the intake hopper
        chute = skia.Rect.MakeXYWH(x + r * 0.92, y - r * 0.16, r * 0.75, r * 0.32)    # the chute out
        for R in (hop, chute):
            c.drawRect(R.makeOffset(30 * SH_DX, 30 * SH_DY), paint(SH, 0.4 * a, blur=14))
            c.drawRect(R, _vgrad(R.left(), R.top(), R.left(), R.bottom(), [(206, 210, 212), (126, 130, 134)], None, a))
            c.drawRect(R, paint((70, 74, 78), a, stroke=6))
        c.drawRect(hop.makeInset(26, 26), paint((50, 52, 56), a))
        c.drawCircle(x + r * 0.10 * SH_DX * 3, y + r * 0.10 * SH_DY * 3, r * 1.02, paint(SH, 0.5 * a, blur=r * 0.12))
        body = _mix(ALU_DK, ALU, 0.55 + 0.45 * lit)
        c.drawCircle(x, y, r, _rgrad(x - r * 0.35, y - r * 0.4, r * 1.5, [(*ALU_LT, a), (*body, a), (*_mix(body, (60, 64, 68), 0.5), a)], [0.0, 0.55, 1.0]))
        for k, f in enumerate((0.96, 0.78, 0.56)):
            c.drawCircle(x, y, r * f, paint((80, 84, 88), 0.55 * a, stroke=max(2.0, r * 0.018)))
        for k in range(16):
            ang = 2 * math.pi * k / 16
            c.drawCircle(x + math.cos(ang) * r * 0.88, y + math.sin(ang) * r * 0.88, r * 0.025, paint((90, 94, 98), a))
        run = ramp(t, self.run_t, 0.5) if self.run_t is not None else 0.0
        if self.stop_t is not None:
            run *= 1 - ramp(t, self.stop_t, 0.6)
        c.drawCircle(x, y, r * 0.50, paint((44, 46, 50), a))
        if run > 0:
            for k in range(36):
                ang = 2 * math.pi * (k / 36 + t * 0.35) + _hash(k) * 0.3
                rr = r * (0.12 + 0.34 * ((_hash(k * 2.3) + t * 0.5) % 1.0))
                c.drawCircle(x + math.cos(ang) * rr, y + math.sin(ang) * rr, r * 0.035, paint(MILK, 0.85 * a * run))
        c.drawCircle(x, y, r * 0.10, paint((170, 174, 178), a))
        rim = skia.Path(); rim.addArc(skia.Rect.MakeLTRB(x - r * 0.93, y - r * 0.93, x + r * 0.93, y + r * 0.93), 160, 120)
        c.drawPath(rim, paint((255, 255, 255), 0.5 * a * lit, stroke=max(1.0, r * 0.03)))


class Passbook(Item):
    """A member's passbook (a share): a closed indigo-cloth booklet with lime lettering (title lines) that opens at open_t
    (the cover swings over the spine) to two cream ruled pages; the right page carries `page` = (label, entry, stamp):
    a label, the entry in neel-indigo and a round stamp. Passbook(x, y, w, h, t_in, open_t, title, page) (x = the spine)."""
    z = 40

    def __init__(self, x, y, w, h, t_in, open_t, title=(), page=("", "", ""), t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.open_t, self.title, self.page = x, y, w, h, open_t, list(title), page

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w * 1.3, self.y - self.h, self.w * 2.6, self.h * 2)

    def cues(self):
        return [("slide", self.open_t, 0.3, {}), ("stamp", self.open_t + 0.55, 0.35, {})] if self.sfx else []

    def _op(self, t):
        return ease_in_out(ramp(t, self.open_t, 0.6))

    def texts_for_check(self, res, t=None):
        op = self._op(t) if t is not None else 1.0
        x, y, w, h = self.x, self.y, self.w, self.h
        if op < 0.5:
            return [(s, 78, "head", (x + w / 2, y - h * 0.12 + k * 96)) for k, s in enumerate(self.title)]
        lab, ent, stp = self.page
        return [(lab, 70, "condb", (x + w / 2, y - h * 0.24)), (ent, 120, "head", (x + w / 2, y - h * 0.24 + 150)),
                (stp, 70, "head", (x + w / 2, y + h * 0.22))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        op = self._op(t)
        right = skia.Rect.MakeXYWH(x, y - h / 2, w, h)
        drop(c, right.makeOutset(8, 8) if op < 0.5 else skia.Rect.MakeXYWH(x - w, y - h / 2, 2 * w, h), 0.4 * a, 34, 18)

        def page(R, a_):
            c.drawRect(R, paint(CARD, a_))
            for k in range(1, 12):
                yy = R.top() + R.height() * k / 12
                c.drawLine(R.left() + 30, yy, R.right() - 30, yy, paint(ACC_LT, 0.25 * a_, stroke=3))
        page(right, a)                                            # the right page (under the cover)
        lab, ent, stp = self.page
        if op > 0.4:
            v = ramp(op, 0.4, 0.6)
            draw_text(c, res, lab, x + w / 2, y - h * 0.24, 70, "condb", MUTE, a * v, 0.06, "center")
            draw_text(c, res, ent, x + w / 2, y - h * 0.24 + 150, 120, "head", ACC_DK, a * v, 0.02, "center")
            sv = ramp(t, self.open_t + 0.55, 0.15)
            if sv > 0:                                            # the round stamp
                s = 1.2 - 0.2 * ease_out_cubic(sv)
                c.save(); c.translate(x + w / 2, y + h * 0.22 - 24); c.rotate(-9); c.scale(s, s)
                c.drawCircle(0, 0, 150, paint(ACC_DK, 0.8 * a * sv, stroke=12)); c.drawCircle(0, 0, 122, paint(ACC_DK, 0.5 * a * sv, stroke=5))
                draw_text(c, res, stp, 0, 24, 70, "head", ACC_DK, 0.85 * a * sv, 0.08, "center")
                c.restore()
        cw = w * math.cos(math.pi * op)                           # the cover swinging over the spine
        if cw > 0:
            C = skia.Rect.MakeLTRB(x, y - h / 2, x + cw, y + h / 2)
            c.drawRect(C, paint(INDIGO, a))
            c.drawRect(C, _vgrad(C.left(), C.top(), C.right(), C.bottom(), [(255, 255, 255, 0.08), (0, 0, 0, 0.18)], None, a))
            c.drawRect(C.makeInset(24, 24), paint(INDIGO_LT, 0.6 * a, stroke=5))
            if op < 0.05:
                for k, s in enumerate(self.title):
                    draw_text(c, res, s, x + w / 2, y - h * 0.12 + k * 96, 78, "head", FINK, a, 0.04, "center")
        else:
            L = skia.Rect.MakeLTRB(x + cw, y - h / 2, x, y + h / 2)
            page(L, a)
            c.drawRect(L, _vgrad(L.right(), 0, L.left(), 0, [(0, 0, 0, 0.12), (0, 0, 0, 0.0)], None, a))
        c.drawLine(x, y - h / 2, x, y + h / 2, paint((60, 50, 40), 0.6 * a, stroke=6))


def draw_coin(c, x, y, r, a=1.0):
    """a generic brass coin seen from above (no design)"""
    c.drawCircle(x + r * 0.25, y + r * 0.18, r, paint(SH, 0.35 * a, blur=r * 0.2))
    c.drawCircle(x, y, r, _rgrad(x - r * 0.3, y - r * 0.35, r * 1.4, [BRASS_LT, BRASS, BRASS_DK], [0.0, 0.55, 1.0], a))
    c.drawCircle(x, y, r * 0.78, paint(BRASS_DK, 0.6 * a, stroke=max(1.5, r * 0.07)))


class CoinRow(Item):
    """n brass coins in a row (cols per row) popping in a quick wave from t_in. CoinRow(x0, y, n, r, t_in, wave=0.5)"""
    z = 32

    def __init__(self, x0, y, n, r, t_in, wave=0.5, cols=10, pitch=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.n, self.r, self.wave, self.cols = x0, y, n, r, wave, cols
        self.p = pitch or r * 2.3

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.r * 2, self.y0 - self.r * 2, self.x0 + self.cols * self.p + self.r * 2,
                                  self.y0 + (self.n // self.cols + 1) * self.p + self.r * 2)

    def cues(self):
        return [("tick", self.t_in + k * self.wave / max(1, self.n), 0.15, {}) for k in range(self.n)] if (self.sfx and self.t_in > 0.1) else []

    def draw(self, c, res, t):
        a = self.fade(t)
        for i in range(self.n):
            u = ramp(t, self.t_in + i * self.wave / max(1, self.n), 0.25)
            if u <= 0 or a <= 0:
                continue
            x, y = self.x0 + (i % self.cols) * self.p, self.y0 + (i // self.cols) * self.p
            draw_coin(c, x, y - (1 - u) * self.r, self.r * ease_out_back(u), a * clamp(u * 2))


class CoinRoute(MilkRoute):
    """A MilkRoute whose drops are brass coins (money flowing back). Same arguments as MilkRoute."""

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        if a <= 0 or u <= 0:
            return
        dmax = self.total * u
        path = skia.Path(); path.moveTo(*self.pts[0])
        acc = 0.0
        for (p0, p1), L in zip(zip(self.pts, self.pts[1:]), self.segs):
            if acc + L <= dmax:
                path.lineTo(*p1)
            else:
                path.lineTo(*self.at(dmax)); break
            acc += L
        pr = paint(self.rgb, 0.8 * a, stroke=self.wd); pr.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawPath(path, pr)
        if not self.flow or u < 1:
            return
        off = ((t - self.t_in - self.dur) * self.speed) % self.gap
        d = off
        while d < self.total:
            x, y = self.at(d)
            edge = clamp(d / 160) * clamp((self.total - d) / 160)
            draw_coin(c, x, y, self.drop_r, a * edge)
            d += self.gap


class BallotBox(Item):
    """A tin ballot box seen from above (a slot, a hasp); lit_t brightens it; pulse_t = [times] a slip goes in.
    BallotBox(x, y, w, h, t_in, lit_t=None, pulse_t=())"""
    z = 34

    def __init__(self, x, y, w, h, t_in, lit_t=None, pulse_t=(), t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.pulse_t = x, y, w, h, lit_t, list(pulse_t)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def slot(self):
        return self.x, self.y - self.h * 0.12

    def texts_for_check(self, res, t=None):
        return []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        pulse = max([1 - ramp(t, p, 0.35) if t >= p else 0.0 for p in self.pulse_t] + [0.0])
        w, h = self.w, self.h
        R = skia.Rect.MakeXYWH(self.x - w / 2, self.y - h / 2, w, h)
        drop(c, R, 0.45 * a, 44, 20)
        base = _mix((70, 82, 110), INDIGO_LT, 0.35 + 0.35 * lit + 0.3 * pulse)
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [_mix(base, (255, 255, 255), 0.2), base, _mix(base, (0, 0, 0), 0.3)], [0.0, 0.5, 1.0], a))
        c.drawRect(R, paint((30, 36, 60), a, stroke=10))
        c.drawRect(R.makeInset(40, 40), paint((255, 255, 255), 0.12 * a, stroke=4))
        sx, sy = self.slot()
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(sx - w * 0.28, sy - 16, w * 0.56, 32), 12, 12), paint((14, 16, 24), a))
        c.drawRect(skia.Rect.MakeXYWH(self.x - 40, self.y + h * 0.22, 80, 60), paint((170, 166, 160), a))   # the hasp
        c.drawCircle(self.x, self.y + h * 0.22 + 30, 14, paint((60, 60, 64), a))
        if pulse > 0:
            c.drawRect(R.makeOutset(20 + 40 * (1 - pulse), 20 + 40 * (1 - pulse)), paint(ACC, 0.6 * pulse * a, stroke=10))


class SlipFly(Item):
    """A small cream voting slip that flies from a to b (an arc: it lifts and grows mid-flight) and drops into a slot.
    SlipFly(a, b, t_in, dur=0.8)"""
    z = 50

    def __init__(self, a, b, t_in, dur=0.8, w=90, h=120, lift=260, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.dur, self.w, self.h, self.lift = a, b, dur, w, h, lift

    def visible(self, t):
        return self.t_in - 0.01 <= t < self.t_in + self.dur + 0.3

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.a, self.b
        return skia.Rect.MakeLTRB(min(x0, x1) - 400, min(y0, y1) - self.lift - 400, max(x0, x1) + 400, max(y0, y1) + 400)

    def cues(self):
        return [("tick", self.t_in + self.dur, 0.2, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or u >= 1:
            return
        e = ease_in_out(u)
        (x0, y0), (x1, y1) = self.a, self.b
        x, y = x0 + (x1 - x0) * e, y0 + (y1 - y0) * e - math.sin(math.pi * e) * self.lift
        s = 1 + 0.35 * math.sin(math.pi * e) - 0.5 * ramp(u, 0.8, 0.2)
        a = clamp(u * 6) * (1 - ramp(u, 0.85, 0.15))
        c.save(); c.translate(x, y); c.rotate(-20 + 40 * e); c.scale(s, s)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(30 * math.sin(math.pi * e) + 8, 24 * math.sin(math.pi * e) + 6), paint(SH, 0.3 * a, blur=10))
        c.drawRect(R, paint(CARD, a))
        c.drawLine(-self.w * 0.3, 0, self.w * 0.3, 0, paint(ACC_DK, a, stroke=6))
        c.restore()


class Tank(Item):
    """A union's round chilling / storage tank seen from straight above (generic steel): rings, a manhole, a ladder, pipe
    stubs; lit_t brightens it. Tank(x, y, r, t_in, lit_t=None)"""
    z = 29

    def __init__(self, x, y, r, t_in, lit_t=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.lit_t = x, y, r, lit_t

    def bounds(self, res):
        R = self.r * 1.8
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        c.drawCircle(x + r * 0.22, y + r * 0.14, r, paint(SH, 0.5 * a, blur=r * 0.12))
        body = _mix(ALU_DK, ALU, 0.5 + 0.5 * lit)
        c.drawCircle(x, y, r, _rgrad(x - r * 0.35, y - r * 0.4, r * 1.5, [(*ALU_LT, a), (*body, a), (*_mix(body, (60, 64, 68), 0.5), a)], [0.0, 0.55, 1.0]))
        for f in (0.97, 0.70):
            c.drawCircle(x, y, r * f, paint((84, 88, 92), 0.5 * a, stroke=max(2.0, r * 0.02)))
        c.drawCircle(x + r * 0.22, y - r * 0.18, r * 0.16, paint((150, 154, 158), a))
        c.drawCircle(x + r * 0.22, y - r * 0.18, r * 0.16, paint((70, 74, 78), a, stroke=max(2.0, r * 0.025)))
        for k in range(7):                                        # the ladder down the side
            yy = y - r * 0.6 + k * r * 0.18
            c.drawLine(x - r * 0.98, yy, x - r * 0.78, yy, paint((90, 94, 98), a, stroke=max(2.0, r * 0.03)))
        for dx in (-r * 0.98, -r * 0.78):
            c.drawLine(x + dx, y - r * 0.62, x + dx, y + r * 0.50, paint((90, 94, 98), a, stroke=max(2.0, r * 0.03)))
        rim = skia.Path(); rim.addArc(skia.Rect.MakeLTRB(x - r * 0.93, y - r * 0.93, x + r * 0.93, y + r * 0.93), 160, 120)
        c.drawPath(rim, paint((255, 255, 255), 0.55 * a * lit, stroke=max(1.0, r * 0.03)))


class Pyramid(Item):
    """THE PYRAMID WITH REAL COUNTS, built tier by tier: n stacked trapezoid tiers of lime-washed plaster (bottom first),
    each pressed into place at its time with a small bounce; AREAS ARE NOT TO SCALE (the counts are typed separately).
    Pyramid(cx, base_y, widths, th, times, t_in, gap=22, slope=220) widths = bottom widths of the tiers, bottom first.
    tier_y(k) = centre y of tier k; tier_right(k) = its right edge at its centre."""
    z = 30

    def __init__(self, cx, base_y, widths, th, times, t_in, gap=22, slope=220, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.cx, self.base_y, self.widths, self.th, self.times, self.gap, self.slope = cx, base_y, list(widths), th, list(times), gap, slope

    def tier_y(self, k):
        return self.base_y - k * (self.th + self.gap) - self.th / 2

    def tier_right(self, k):
        return self.cx + self.widths[k] / 2 - self.slope / 2

    def bounds(self, res):
        n = len(self.widths)
        return skia.Rect.MakeLTRB(self.cx - self.widths[0], self.base_y - n * (self.th + self.gap) - 400, self.cx + self.widths[0],
                                  self.base_y + 300)

    def cues(self):
        return [("stamp", tk, 0.35, {}) for tk in self.times if self.sfx and tk > 0.1]

    def shakes(self):
        return [(tk + 0.05, 3, 0.15) for tk in self.times if self.sfx and tk > 0.1]

    def draw(self, c, res, t):
        a0 = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a0 <= 0:
            return
        for k, (wb, tk) in enumerate(zip(self.widths, self.times)):
            u = ramp(t, tk, 0.4)
            if u <= 0:
                yb = self.base_y - k * (self.th + self.gap)
                p = skia.Path(); p.moveTo(self.cx - wb / 2, yb); p.lineTo(self.cx + wb / 2, yb)
                p.lineTo(self.cx + wb / 2 - self.slope, yb - self.th); p.lineTo(self.cx - wb / 2 + self.slope, yb - self.th); p.close()
                c.drawPath(p, paint(LIME, 0.07 * a0))
                pe = paint(LIME_DK, 0.60 * a0, stroke=10); pe.setPathEffect(skia.DashPathEffect.Make([34, 24], 0))
                c.drawPath(p, pe)
                continue
            a = a0 * clamp(u * 3)
            dy = -(1 - ease_out_back(u)) * 140
            yb = self.base_y - k * (self.th + self.gap) + dy
            p = skia.Path(); p.moveTo(self.cx - wb / 2, yb); p.lineTo(self.cx + wb / 2, yb)
            p.lineTo(self.cx + wb / 2 - self.slope, yb - self.th); p.lineTo(self.cx - wb / 2 + self.slope, yb - self.th); p.close()
            c.save(); c.translate(40 * SH_DX, 40 * SH_DY); c.drawPath(p, paint(SH, 0.45 * a, blur=18)); c.restore()
            c.drawPath(p, _vgrad(0, yb - self.th, 0, yb, [_mix(LIME, (255, 255, 255), 0.3), LIME, LIME_DK], [0.0, 0.5, 1.0], 0.95 * a))
            c.drawPath(p, paint((120, 110, 92), 0.7 * a, stroke=8))


class PartCan(Item):
    """A FRACTION of one can (on the unit): frac of the disc drawn as a can, the rest a dashed outline (e.g. 0.8 of a can).
    PartCan(x, y, r, frac, t_in)"""
    z = 30

    def __init__(self, x, y, r, frac, t_in, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.frac = x, y, r, frac

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 2, self.y - self.r * 2, self.r * 4, self.r * 4)

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.25)
        a = self.fade(t) * clamp(u * 2)
        if a <= 0:
            return
        x, y, r = self.x, self.y - (1 - u) * self.r * 0.6, self.r
        pe = paint(FINK, 0.7 * a, stroke=max(3.0, r * 0.06)); pe.setPathEffect(skia.DashPathEffect.Make([r * 0.25, r * 0.18], 0))
        c.drawCircle(x, y, r, pe)
        wedge = skia.Path(); wedge.moveTo(x, y)
        wedge.arcTo(skia.Rect.MakeLTRB(x - r * 1.3, y - r * 1.3, x + r * 1.3, y + r * 1.3), -90, 360 * self.frac, False); wedge.close()
        c.save(); c.clipPath(wedge, skia.ClipOp.kIntersect, True)
        draw_can(c, x, y, r * ease_out_back(u), a)
        c.restore()


class StampPrints(Item):
    """Small lime prints of one stamp (a little pyramid of 4 tiers) pressed onto the clay one by one (a copy each), each
    landing with a press. StampPrints(pts=[(x, y, s)], times, t_in)"""
    z = 29

    def __init__(self, pts, times, t_in, rgb=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.times, self.rgb = list(pts), list(times), rgb or FINK

    def bounds(self, res):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]; s = max(p[2] for p in self.pts)
        return skia.Rect.MakeLTRB(min(xs) - s * 2, min(ys) - s * 2, max(xs) + s * 2, max(ys) + s * 2)

    def cues(self):
        return [("stamp", tk, 0.12, {}) for k, tk in enumerate(self.times) if self.sfx and k % 2 == 0 and tk > 0.1]

    @staticmethod
    def pyramid(c, x, y, s, a, rgb, fill=0.85):
        th, gap = s * 0.20, s * 0.05
        for k in range(4):
            wb = s * (1.0 - k * 0.24)
            yb = y + s * 0.5 - k * (th + gap)
            p = skia.Path(); p.moveTo(x - wb / 2, yb); p.lineTo(x + wb / 2, yb)
            p.lineTo(x + wb / 2 - s * 0.10, yb - th); p.lineTo(x - wb / 2 + s * 0.10, yb - th); p.close()
            c.drawPath(p, paint(rgb, fill * a))

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0:
            return
        for (x, y, s), tk in zip(self.pts, self.times):
            u = ramp(t, tk, 0.18)
            if u <= 0:
                continue
            k = 1.25 - 0.25 * ease_out_cubic(u)
            c.save(); c.translate(x, y); c.scale(k, k)
            self.pyramid(c, 0, 0, s, a0 * clamp(u * 2) * (0.75 + 0.25 * _hash(x * 0.01)), self.rgb)
            c.restore()


class BuffaloTop(Item):
    """A water buffalo seen from straight above, drawn so it reads as a buffalo (not the small 1B icon): a broad dark barrel
    with hip bones and a shoulder, a neck, a broad head with a pale muzzle, two thick crescent horns sweeping back, leafy
    ears, a tail with a tuft; a warm rim light on the sun side (upper left). BuffaloTop(x, y, s, t_in, rot=0, lit_t=None)
    (s = nose-to-rump length; facing +x before rot)."""
    z = 30

    def __init__(self, x, y, s, t_in, rot=0.0, lit_t=None, t_out=None, z=None, sfx=False, tone=0.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.rot, self.lit_t, self.tone = x, y, s, rot, lit_t, tone

    def bounds(self, res):
        R = self.s * 0.9
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        s = self.s

        def P(pts):
            """a closed path from cubic segments given as [(x, y), (c1, c2, end), ...] in units of s, mirrored for y > 0"""
            p = skia.Path(); p.moveTo(pts[0][0] * s, pts[0][1] * s)
            for seg in pts[1:]:
                (a1, b1), (a2, b2), (a3, b3) = seg
                p.cubicTo(a1 * s, b1 * s, a2 * s, b2 * s, a3 * s, b3 * s)
            return p
        top = [(-0.49, 0.0), ((-0.49, -0.08), (-0.45, -0.16), (-0.37, -0.175)), ((-0.28, -0.20), (-0.18, -0.212), (-0.08, -0.208)),
               ((0.04, -0.204), (0.12, -0.17), (0.18, -0.15)), ((0.24, -0.13), (0.27, -0.105), (0.33, -0.095))]
        bot = [((0.27, 0.105), (0.24, 0.13), (0.18, 0.15)), ((0.12, 0.175), (0.04, 0.226), (-0.08, 0.228)),
               ((-0.18, 0.226), (-0.28, 0.21), (-0.37, 0.175)), ((-0.45, 0.16), (-0.49, 0.08), (-0.49, 0.0))]
        body = P(top)
        body.lineTo(0.33 * s, 0.095 * s)
        for seg in bot:
            (a1, b1), (a2, b2), (a3, b3) = seg
            body.cubicTo(a1 * s, b1 * s, a2 * s, b2 * s, a3 * s, b3 * s)
        body.close()
        head = P([(0.29, -0.095), ((0.37, -0.108), (0.44, -0.088), (0.50, -0.074)), ((0.57, -0.078), (0.625, -0.055), (0.625, 0.0)),
                  ((0.625, 0.055), (0.57, 0.078), (0.50, 0.074)), ((0.44, 0.088), (0.37, 0.108), (0.29, 0.095))])
        head.close()
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        c.save(); c.translate(0.09 * s * SH_DX, 0.09 * s * SH_DY)
        c.drawPath(body, paint(SH, 0.45 * a, blur=s * 0.03)); c.drawPath(head, paint(SH, 0.45 * a, blur=s * 0.03))
        c.restore()
        dark = _mix((40, 38, 40), (66, 58, 52), self.tone)
        hi = _mix(dark, (128, 120, 112), 0.55)
        tp = paint(dark, a, stroke=s * 0.014); tp.setStrokeCap(skia.Paint.kRound_Cap)   # the tail lying behind
        tl = skia.Path(); tl.moveTo(-0.48 * s, 0.0); tl.cubicTo(-0.54 * s, 0.01 * s, -0.58 * s, 0.05 * s, -0.63 * s, 0.05 * s)
        c.drawPath(tl, tp)
        c.drawOval(skia.Rect.MakeXYWH(-0.69 * s, 0.025 * s, 0.075 * s, 0.05 * s), paint(_mix(dark, (0, 0, 0), 0.3), a))
        c.drawPath(body, _rgrad(-0.10 * s, -0.09 * s, 0.50 * s, [hi, dark, _mix(dark, (0, 0, 0), 0.35)], [0.0, 0.62, 1.0], a))
        c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True)    # matte hide: a dusty top line, soft patches, hair
        c.drawRect(skia.Rect.MakeLTRB(-0.46 * s, -0.035 * s, 0.30 * s, 0.025 * s), paint((150, 140, 128), 0.16 * a, blur=s * 0.02))
        for k in range(26):
            hx = -0.42 + 0.70 * _hash(k * 1.91); hy = -0.17 + 0.34 * _hash(k * 3.17)
            c.drawLine(hx * s, hy * s, (hx + 0.03) * s, (hy + 0.008) * s, paint((150, 140, 130), 0.10 * a, stroke=s * 0.006))
        for sy in (-1, 1):                                        # hook bones at the rump's corners, the shoulder blades
            c.drawOval(skia.Rect.MakeXYWH(-0.41 * s, sy * 0.135 * s - 0.03 * s, 0.075 * s, 0.06 * s), paint((170, 160, 150), 0.22 * a, blur=s * 0.012))
            c.drawOval(skia.Rect.MakeXYWH(0.10 * s, sy * 0.09 * s - 0.03 * s, 0.11 * s, 0.06 * s), paint((170, 160, 150), 0.12 * a, blur=s * 0.014))
        c.restore()
        for sy in (-1, 1):                                        # ears sticking out sideways, pale inside
            e = skia.Path(); e.moveTo(0.37 * s, sy * 0.08 * s)
            e.cubicTo(0.36 * s, sy * 0.15 * s, 0.39 * s, sy * 0.19 * s, 0.43 * s, sy * 0.185 * s)
            e.cubicTo(0.44 * s, sy * 0.14 * s, 0.42 * s, sy * 0.10 * s, 0.40 * s, sy * 0.075 * s); e.close()
            c.drawPath(e, paint(_mix(dark, (40, 36, 36), 0.5), a))
            c.drawOval(skia.Rect.MakeXYWH(0.388 * s, sy * 0.14 * s - 0.022 * s, 0.032 * s, 0.044 * s), paint((150, 120, 112), 0.6 * a))
        c.drawPath(head, _rgrad(0.40 * s, -0.04 * s, 0.24 * s, [hi, dark], [0.0, 1.0], a))
        c.drawOval(skia.Rect.MakeXYWH(0.53 * s, -0.068 * s, 0.10 * s, 0.136 * s), paint((96, 86, 82), 0.95 * a))       # the muzzle
        for sy in (-1, 1):
            c.drawOval(skia.Rect.MakeXYWH(0.595 * s, sy * 0.03 * s - 0.012 * s, 0.022 * s, 0.024 * s), paint((26, 22, 22), a))
        for sy in (-1, 1):                                        # thick ribbed horns curling back from the poll, tapering
            pts = []
            P0, P1, P2, P3 = (0.35, sy * 0.07), (0.33, sy * 0.175), (0.22, sy * 0.205), (0.16, sy * 0.135)
            for k in range(19):
                u = k / 18
                bx = (1 - u) ** 3 * P0[0] + 3 * (1 - u) ** 2 * u * P1[0] + 3 * (1 - u) * u * u * P2[0] + u ** 3 * P3[0]
                by = (1 - u) ** 3 * P0[1] + 3 * (1 - u) ** 2 * u * P1[1] + 3 * (1 - u) * u * u * P2[1] + u ** 3 * P3[1]
                pts.append((bx * s, by * s, u))
            for (x0, y0, u0), (x1, y1, u1) in zip(pts, pts[1:]):
                wdt = s * (0.056 - 0.040 * u0)
                pp = paint(_mix((70, 64, 58), (150, 140, 126), 0.2 + 0.5 * u0), a, stroke=wdt); pp.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawLine(x0, y0, x1, y1, pp)
            for k in range(3, 16, 4):                             # a few faint ridges
                x0, y0, u0 = pts[k]
                c.drawCircle(x0, y0, s * (0.056 - 0.040 * u0) * 0.42, paint((40, 36, 32), 0.18 * a, stroke=s * 0.004))
        rim = skia.Path(); rim.addArc(skia.Rect.MakeLTRB(-0.48 * s, -0.21 * s, 0.34 * s, 0.21 * s), 195, 110)
        c.drawPath(rim, paint((255, 214, 150), 0.45 * a * lit, stroke=s * 0.012))
        c.restore()


class MonthChits(Item):
    """Twelve small month chits (J F M A M J J A S O N D) in rows; at flip_t they turn over in a wave and each shows a
    can on its back (milk taken that month). MonthChits(x0, y0, w, h, gap, t_in, flip_t, cols=6, wave=1.2)"""
    z = 33
    LET = "JFMAMJJASOND"

    def __init__(self, x0, y0, w, h, gap, t_in, flip_t, cols=6, wave=1.2, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.w, self.h, self.gap, self.flip_t, self.cols, self.wave = x0, y0, w, h, gap, flip_t, cols, wave

    def xy(self, k):
        return self.x0 + (k % self.cols) * (self.w + self.gap), self.y0 + (k // self.cols) * (self.h + self.gap)

    def bounds(self, res):
        rows = (12 + self.cols - 1) // self.cols
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y0 - self.h, self.x0 + self.cols * (self.w + self.gap) + 200,
                                  self.y0 + rows * (self.h + self.gap) + self.h)

    def cues(self):
        return [("tick", self.flip_t + k * self.wave / 12, 0.15, {}) for k in range(0, 12, 2)] if self.sfx else []

    def texts_for_check(self, res, t=None):
        if t is not None and t >= self.flip_t:
            return []
        return [(self.LET[k], self.h * 0.42, "condb", (self.xy(k)[0] + self.w / 2, self.xy(k)[1] + self.h * 0.16)) for k in range(12)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for k in range(12):
            x, y = self.xy(k)
            u = ramp(t, self.flip_t + k * self.wave / 12, 0.2)
            sx = abs(math.cos(u * math.pi))
            R = skia.Rect.MakeXYWH(x + self.w / 2 * (1 - sx), y - self.h / 2, self.w * sx, self.h)
            drop(c, R, 0.3 * a, 16, 8)
            back = u >= 0.5
            c.drawRect(R, paint((58, 54, 56) if back else CARD, a))
            if not back and sx > 0.4:
                draw_text(c, res, self.LET[k], x + self.w / 2, y + self.h * 0.16, self.h * 0.42, "condb", MUTE, a * sx, 0.0, "center")
            if back and sx > 0.4:
                draw_can(c, x + self.w / 2, y, min(self.w, self.h) * 0.30 * sx, a, shadow=False)


class Counter(Item):
    """A village society's wooden collection counter seen from above (planks, a brass measure on it).
    Counter(x, y, w, h, t_in) (x, y) = centre."""
    z = 27

    def __init__(self, x, y, w, h, t_in, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h = x, y, w, h

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.5 * a, 50, 24)
        c.drawRect(R, paint(WOOD, a))
        n = max(2, int(self.h / 90))
        for k in range(n):
            yy = R.top() + R.height() * k / n
            c.drawRect(skia.Rect.MakeLTRB(R.left(), yy, R.right(), yy + R.height() / n), paint(_mix(WOOD, (150, 110, 74), _hash(k * 3.3) * 0.5), a * 0.6))
            c.drawLine(R.left(), yy, R.right(), yy, paint(WOOD_DK, 0.7 * a, stroke=6))
        c.drawRect(R, paint(WOOD_DK, a, stroke=12))
        mx, my = R.right() - 110, R.top() + R.height() * 0.5      # a brass measure
        c.drawCircle(mx + 14, my + 10, 52, paint(SH, 0.4 * a, blur=8))
        c.drawCircle(mx, my, 52, _rgrad(mx - 16, my - 16, 70, [BRASS_LT, BRASS, BRASS_DK], [0.0, 0.5, 1.0], a))
        c.drawCircle(mx, my, 36, paint((80, 60, 30), 0.6 * a))


class RecCardLate(RecCard):
    """A RecCard laid out on arrival with its quoted lines as grey rows; the real words appear at reveal_t (when the
    voice reaches them). RecCardLate(x, y, w, h, t_in, lines, reveal_t, header, footer, size, hi)"""

    def __init__(self, x, y, w, h, t_in, lines, reveal_t, **k):
        super().__init__(x, y, w, h, t_in, lines, **k)
        self.reveal_t = reveal_t

    def texts_for_check(self, res, t=None):
        out = super().texts_for_check(res, t)
        if t is not None and t < self.reveal_t:
            out = [o for o in out if o[2] != "serif"]
        return out

    def draw(self, c, res, t):
        v = ramp(t, self.reveal_t, 0.35)
        if v >= 1:
            return super().draw(c, res, t)
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        lines = self.lines
        self.lines = [""] * len(lines)
        super().draw(c, res, t)
        self.lines = lines
        for k, (s_, y) in enumerate(self._rows()):                # grey rows until the words come
            w = kit.text_width(res, s_, self.size, "serif", 0.0)
            lx = self._tx() - w / 2 if self.align == "center" else self._tx()
            c.drawRect(skia.Rect.MakeLTRB(lx, y - self.size * 0.45, lx + w, y - self.size * 0.10), paint((200, 192, 176), 0.8 * a * (1 - v)))
            if v > 0:
                draw_text(c, res, s_, self._tx(), y, self.size, "serif", INK, a * v, 0.0, "center" if self.align == "center" else "left")


# ====================================================================== stage 3 (31 Dec 2026): chapters IV and V
# (generic drawn objects; the national milk chart and the glasses are DRAWN TO SCALE from facts.py values)

class StepTxt(Item):
    """Text that STEPS: keys [(t, text)]; from each key's t it shows that text at once (no cross-fade, never a value in
    between; a label and its year change together when they are one string). Before the first key: q (e.g. '?') from
    t_in, or nothing. StepTxt(x, y, size, keys, t_in, font='condb', rgb=FINK, align='left', q=None, track=0.03)"""
    z = 70

    def __init__(self, x, y, size, keys, t_in, font="condb", rgb=None, align="left", q=None, track=0.03, t_out=None, z=None,
                 sfx=True, q_rgb=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.size, self.keys, self.font, self.align, self.q, self.track = x, y, size, list(keys), font, align, q, track
        self.rgb = rgb or FINK
        self.q_rgb = q_rgb or GHOST

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 3000, self.y - self.size * 1.5, 6000, self.size * 3)

    def cues(self):
        return [("pop", t, 0.25, {}) for (t, _s) in self.keys[1:] if self.sfx and t > 0.1]

    def _cur(self, t):
        cur = None
        for (tk, s) in self.keys:
            if t >= tk:
                cur = s
        return cur

    def texts_for_check(self, res, t=None):
        s = self._cur(t if t is not None else 1e9)
        if s is None:
            s = self.q
        if not s:
            return []
        w = kit.text_width(res, s, self.size, self.font, self.track)
        cx = self.x + (w / 2 if self.align == "left" else -w / 2 if self.align == "right" else 0)
        return [(s, self.size, self.font, (cx, self.y))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        s = self._cur(t)
        if s is None:
            if self.q:
                draw_text(c, res, self.q, self.x, self.y, self.size, self.font, self.q_rgb, a, self.track, self.align)
            return
        tk = max(k for (k, _s) in self.keys if t >= k)
        k = 1 + 0.10 * (1 - ease_out_cubic(ramp(t, tk, 0.35)))
        c.save(); c.translate(self.x, self.y); c.scale(k, k)
        draw_text(c, res, s, 0, 0, self.size, self.font, self.rgb, a, self.track, self.align)
        c.restore()


class ChartAxis(Item):
    """THE NATIONAL MILK CHART's frame, painted on the clay in lime: one axis from 0 (v0 .. v1, world px `h` tall above
    base_y) with faint dashed grid lines at `ticks`, a year axis from yr0 to yr1 over x0 .. x1 with tick marks every
    `step` years; band = (yr_a, yr_b, t_band): a faint neel wash over those years (Operation Flood) from t_band.
    X(year) / Y(value) give world positions (bars are separate items). ChartAxis(x0, x1, base_y, h, t_in, ...)"""
    z = 24

    def __init__(self, x0, x1, base_y, h, t_in, v0=0.0, v1=260.0, ticks=(), yr0=1950.0, yr1=2027.0, step=10, band=None,
                 t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.base, self.h, self.v0, self.v1 = x0, x1, base_y, h, v0, v1
        self.ticks, self.yr0, self.yr1, self.step, self.band = list(ticks), yr0, yr1, step, band
        self.edge_to = None                                       # the band's dashed edges stop at this value (clear of bar labels)

    def X(self, yr):
        return self.x0 + (yr - self.yr0) / (self.yr1 - self.yr0) * (self.x1 - self.x0)

    def Y(self, v):
        return self.base - (v - self.v0) / (self.v1 - self.v0) * self.h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.base - self.h - 300, self.x1 + 300, self.base + 300)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        if self.band is not None:
            ya, yb, tb = self.band
            v = ramp(t, tb, 0.5)
            if v > 0:
                R = skia.Rect.MakeLTRB(self.X(ya), self.base - self.h - 40, self.X(yb), self.base)
                c.drawRect(R, paint(ACC_LT, 0.16 * a * v))
                for xx in (R.left(), R.right()):
                    pe = paint(ACC, 0.65 * a * v, stroke=6); pe.setPathEffect(skia.DashPathEffect.Make([22, 16], 0))
                    c.drawLine(xx, R.top(), xx, self.Y(self.edge_to) if self.edge_to is not None else R.bottom(), pe)
        for v in self.ticks:                                      # faint dashed grid lines
            if v <= self.v0:
                continue
            yy = self.Y(v)
            pe = paint(LIME_DK, 0.30 * a, stroke=5); pe.setPathEffect(skia.DashPathEffect.Make([26, 22], 0))
            c.drawLine(self.x0, yy, self.x1, yy, pe)
        lp = paint(LIME, 0.92 * a, stroke=12); lp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(self.x0, self.base, self.x1, self.base, lp)      # the base (0)
        c.drawLine(self.x0, self.base, self.x0, self.base - self.h - 30, paint(LIME, 0.80 * a, stroke=9))
        yr = math.ceil(self.yr0 / self.step) * self.step
        while yr <= self.yr1:
            xx = self.X(yr)
            c.drawLine(xx, self.base, xx, self.base + 34, paint(LIME, 0.85 * a, stroke=8))
            yr += self.step
        for v in self.ticks:
            yy = self.Y(v)
            c.drawLine(self.x0 - 30, yy, self.x0, yy, paint(LIME, 0.85 * a, stroke=8))


class Bar(Item):
    """One bar of a chart drawn to scale: it rises from base_y to height h over dur from t (a picture; its figure is a
    separate Land). style 'milk' (milk white, for milk) or 'lime' (lime-washed plaster, for counts); lit_t edges it in
    neel. Bar(x, base_y, w, h, t, t_in=None, dur=0.5, style='milk', lit_t=None)"""
    z = 28

    def __init__(self, x, base_y, w, h, t, t_in=None, dur=0.5, style="milk", lit_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t if t_in is None else t_in, t_out, z, sfx)
        self.x, self.base, self.w, self.h, self.t, self.dur, self.style, self.lit_t = x, base_y, w, h, t, dur, style, lit_t

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.base - self.h - 200, self.x + self.w, self.base + 100)

    def cues(self):
        return [("slide", self.t, 0.25, {})] if self.sfx and self.t > 0.1 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_out_cubic(ramp(t, self.t, self.dur))
        if a <= 0 or u <= 0:
            return
        hh = max(6.0, self.h * u)
        R = skia.Rect.MakeLTRB(self.x - self.w / 2, self.base - hh, self.x + self.w / 2, self.base)
        c.drawRect(R.makeOffset(22 * SH_DX, 22 * SH_DY), paint(SH, 0.40 * a, blur=10))
        if self.style == "milk":
            c.drawRect(R, _vgrad(R.left(), 0, R.right(), 0, [(*MILK, a), (*MILK_SH, a)], None))
            c.drawRect(skia.Rect.MakeLTRB(R.left(), R.top(), R.right(), R.top() + min(14.0, hh)), paint((255, 255, 255), 0.7 * a))
        else:
            c.drawRect(R, _vgrad(R.left(), 0, R.right(), 0, [(*_mix(LIME, (255, 255, 255), 0.3), a), (*LIME_DK, a)], None))
        c.drawRect(R, paint((120, 110, 92), 0.55 * a, stroke=5))
        if self.lit_t is not None:
            v = ramp(t, self.lit_t, 0.3)
            if v > 0:
                c.drawRect(R.makeOutset(10, 10), paint(ACC, 0.95 * a * v, stroke=12))


class GlassFill(Item):
    """A drinking glass painted in lime outline on the clay (side view, a DRAWING to scale): milk fills it from fill_t
    to frac of its height (one scale for every glass: frac = grams / the glass's full grams). lit=True draws the milk's
    top edge in neel. GlassFill(x, base_y, w, h, t_in, frac, fill_t, dur=0.6, lit=False)"""
    z = 30

    def __init__(self, x, base_y, w, h, t_in, frac, fill_t, dur=0.6, lit=False, dim=False, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.base, self.w, self.h, self.frac, self.fill_t, self.dur, self.lit, self.dim = x, base_y, w, h, frac, fill_t, dur, lit, dim

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.base - self.h - 100, self.x + self.w, self.base + 100)

    def cues(self):
        return [("slide", self.fill_t, 0.3, {})] if self.sfx and self.fill_t is not None and self.fill_t > 0.1 else []

    def _shape(self, inset=0.0):
        wt, wb, h = self.w / 2 - inset, self.w * 0.40 - inset, self.h
        p = skia.Path()
        p.moveTo(self.x - wt, self.base - h); p.lineTo(self.x - wb, self.base - inset)
        p.lineTo(self.x + wb, self.base - inset); p.lineTo(self.x + wt, self.base - h)
        return p

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        if self.dim:
            a *= 0.55
        body = self._shape(); body.close()
        c.save(); c.translate(26 * SH_DX, 26 * SH_DY); c.drawPath(body, paint(SH, 0.25 * a, blur=16)); c.restore()
        c.drawPath(body, paint((210, 218, 222), 0.10 * a))
        u = ease_in_out(ramp(t, self.fill_t, self.dur)) if self.fill_t is not None else 1.0
        if u > 0:
            lev = self.base - self.h * self.frac * u
            c.save(); inner = self._shape(14); inner.close(); c.clipPath(inner, skia.ClipOp.kIntersect, True)
            R = skia.Rect.MakeLTRB(self.x - self.w, lev, self.x + self.w, self.base)
            c.drawRect(R, _vgrad(0, lev, 0, self.base, [(*MILK, a), (*MILK_SH, a)], None))
            c.drawRect(skia.Rect.MakeLTRB(self.x - self.w, lev, self.x + self.w, lev + 12), paint(ACC if self.lit else (255, 255, 255), 0.9 * a))
            c.restore()
        op = paint(LIME, 0.95 * a, stroke=14); op.setStrokeJoin(skia.Paint.kRound_Join); op.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPath(self._shape(), op)
        c.drawLine(self.x - self.w * 0.30, self.base - self.h * 0.88, self.x - self.w * 0.22, self.base - self.h * 0.18,
                   paint((255, 255, 255), 0.25 * a, stroke=10))


class OilDrum(Item):
    """A generic steel drum (butter oil) seen from above: rolled rims, a bung, a dent; no print. Pops in at t_in.
    OilDrum(x, y, r, t_in, pop=True)"""
    z = 31

    def __init__(self, x, y, r, t_in, pop=True, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.pop = x, y, r, pop

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 2, self.y - self.r * 2, self.r * 4, self.r * 4)

    def cues(self):
        return [("tick", self.t_in, 0.2, {})] if (self.sfx and self.pop and self.t_in > 0.1) else []

    def texts_for_check(self, res, t=None):
        return []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.35)
        a = self.fade(t) * clamp(u * 2.5)
        if a <= 0:
            return
        draw_drum(c, self.x, self.y, self.r * (ease_out_back(u) if self.pop else 1.0), a)


def draw_drum(c, x, y, r, a=1.0):
    """a generic steel drum from above (radius r)"""
    c.drawCircle(x + r * 0.22, y + r * 0.14, r, paint(SH, 0.42 * a, blur=r * 0.14))
    c.drawCircle(x, y, r, _rgrad(x - r * 0.35, y - r * 0.4, r * 1.5, [(*_mix(ALU_LT, (150, 170, 180), 0.25), a), (*(120, 134, 140), a),
                                                                         (*(70, 80, 86), a)], [0.0, 0.6, 1.0]))
    for f in (0.96, 0.80):
        c.drawCircle(x, y, r * f, paint((60, 68, 74), 0.6 * a, stroke=max(2.0, r * 0.05)))
    c.drawCircle(x + r * 0.42, y - r * 0.18, r * 0.13, paint((90, 98, 104), a))
    c.drawCircle(x + r * 0.42, y - r * 0.18, r * 0.13, paint((40, 46, 50), a, stroke=max(1.5, r * 0.03)))
    c.drawCircle(x - r * 0.40, y + r * 0.30, r * 0.07, paint((90, 98, 104), a))
    rim = skia.Path(); rim.addArc(skia.Rect.MakeLTRB(x - r * 0.9, y - r * 0.9, x + r * 0.9, y + r * 0.9), 160, 120)
    c.drawPath(rim, paint((255, 255, 255), 0.5 * a, stroke=max(1.0, r * 0.04)))


def _mini_sack(c, x, y, s, a):
    body = skia.Path(); body.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - s * 0.4, y - s * 0.45, s * 0.8, s * 0.95), s * 0.22, s * 0.22))
    c.drawPath(body, paint(SH, 0.35 * a, blur=s * 0.06))
    c.drawPath(body, _rgrad(x - s * 0.15, y - s * 0.2, s * 0.9, [(*_mix(JUTE, (236, 210, 160), 0.4), a), (*JUTE, a), (*(120, 92, 56), a)], [0.0, 0.6, 1.0]))
    c.drawLine(x - s * 0.18, y - s * 0.36, x + s * 0.18, y - s * 0.36, paint((90, 66, 36), a, stroke=max(3.0, s * 0.05)))


class TokenFly(Item):
    """A small thing that FLIES from a to b along an arc at t over dur and fades as it lands: kind 'sack', 'drum' or
    'coin' (goods sold in the cities, money coming back). TokenFly(kind, a, b, t, dur=0.8, size=90, lift=240)"""
    z = 60

    def __init__(self, kind, a, b, t, dur=0.8, size=90, lift=240, stay=0.15, t_out=None, z=None, sfx=True):
        super().__init__(t, t_out, z, sfx)
        self.kind, self.a, self.b, self.dur, self.size, self.lift, self.stay = kind, a, b, dur, size, lift, stay

    def visible(self, t):
        return self.t_in - 0.01 <= t <= self.t_in + self.dur + self.stay + 0.3

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.a, self.b
        return skia.Rect.MakeLTRB(min(x0, x1) - 300, min(y0, y1) - self.lift - 300, max(x0, x1) + 300, max(y0, y1) + 300)

    def cues(self):
        return [("tick", self.t_in + self.dur, 0.12, {})] if self.sfx and self.t_in > 0.1 else []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, self.dur)
        if u <= 0:
            return
        a = clamp(u * 6) * (1 - ramp(t, self.t_in + self.dur + self.stay, 0.25))
        if a <= 0:
            return
        e = ease_in_out(u)
        (x0, y0), (x1, y1) = self.a, self.b
        x = x0 + (x1 - x0) * e
        y = y0 + (y1 - y0) * e - self.lift * math.sin(math.pi * e)
        s = self.size * (1 + 0.25 * math.sin(math.pi * e))
        if self.kind == "coin":
            draw_coin(c, x, y, s * 0.5, a)
        elif self.kind == "drum":
            draw_drum(c, x, y, s * 0.5, a)
        else:
            _mini_sack(c, x, y, s, a)


class Ledger(Item):
    """An account ledger (a register bound along its TOP edge) lying on the clay, seen from above: closed (a cloth cover
    with its title in lime) until open_t, then the cover folds up over the binding and one wide ruled cream page shows (a
    neel margin rule; the figures are separate items on top, so nothing crosses a spine).
    Ledger(x, y, w, h, t_in, open_t, cover='') (x, y) = centre of the page (w x h)."""
    z = 33

    def __init__(self, x, y, w, h, t_in, open_t, cover="", cover_size=84, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.open_t, self.cover, self.cs = x, y, w, h, open_t, cover, cover_size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("slide", self.open_t, 0.3, {})] if self.sfx and self.open_t is not None else []

    def texts_for_check(self, res, t=None):
        if not self.cover or (t is not None and self.open_t is not None and t >= self.open_t + 0.1):
            return []
        return [(self.cover, self.cs, "condb", (self.x, self.y + self.cs * 0.35))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        op = ease_in_out(ramp(t, self.open_t, 0.55)) if self.open_t is not None else 0.0
        w, h = self.w, self.h
        P = skia.Rect.MakeXYWH(self.x - w / 2, self.y - h / 2, w, h)
        cloth = (64, 54, 46)
        B = P.makeOutset(18, 18)
        drop(c, B, 0.45 * a, 40, 22)
        c.drawRect(B, paint(cloth, a))                                     # the back board
        if op > 0:                                                         # the page
            c.drawRect(P, paint(PAPER, a))
            c.drawRect(P, _vgrad(P.left(), P.top(), P.right(), P.bottom(), [(255, 255, 255, 0.10), (80, 70, 50, 0.06)], None, a))
            k = 0
            while P.top() + 150 + k * 72 < P.bottom() - 30:
                yy = P.top() + 150 + k * 72
                c.drawLine(P.left() + 40, yy, P.right() - 40, yy, paint((196, 206, 214), 0.65 * a, stroke=3))
                k += 1
            c.drawLine(P.left() + 120, P.top() + 60, P.left() + 120, P.bottom() - 30, paint(ACC_LT, 0.55 * a, stroke=4))
            c.drawLine(P.left() + 136, P.top() + 60, P.left() + 136, P.bottom() - 30, paint(ACC_LT, 0.55 * a, stroke=4))
        if op < 1:                                                         # the cover folds up to the binding
            ch = (h + 36) * (1 - op)
            Cv = skia.Rect.MakeLTRB(B.left(), B.top(), B.right(), B.top() + max(40.0, ch))
            drop(c, Cv, 0.35 * a * op, 30, 16)
            c.drawRect(Cv, _vgrad(0, Cv.top(), 0, Cv.bottom(), [(*_mix(cloth, (110, 96, 84), 0.45), a), (*cloth, a)], None))
            if self.cover and op < 0.12:
                ca = a * (1 - op / 0.12)
                tw = kit.text_width(res, self.cover, self.cs, "condb", 0.06) if res is not None else 400
                L = skia.Rect.MakeXYWH(self.x - tw / 2 - 60, self.y - self.cs * 0.85, tw + 120, self.cs * 1.6)
                c.drawRect(L, paint(LIME_DK, 0.8 * ca, stroke=6))
                draw_text(c, res, self.cover, self.x, self.y + self.cs * 0.35, self.cs, "condb", LIME, ca, 0.06, "center")
        c.drawRect(skia.Rect.MakeLTRB(B.left(), B.top(), B.right(), B.top() + 44), paint((40, 34, 30), 0.9 * a))   # the binding
        for k in range(6):
            bx = B.left() + 60 + k * (B.width() - 120) / 5
            c.drawCircle(bx, B.top() + 22, 9, paint((150, 140, 126), 0.8 * a))


class PoolGrid(Item):
    """1A's Olympic pools of milk again (CanZoom._pool: coping, milk, lane-rope floats), laid out in a grid: n pools
    (the last one part-filled if n is not whole) popping in one by one from t over `wave` s; first = pools already there
    from t_in. glow_t: the milk glows neel. PoolGrid(x0, y0, pw, n, t_in, t, cols=4, gap=None, wave=0.9, first=1)"""
    z = 26

    def __init__(self, x0, y0, pw, n, t_in, t, cols=4, gap=None, wave=0.9, first=1, glow_t=None, t_out=None, z=None, sfx=True,
                 cells=None):
        super().__init__(t_in, t_out, z, sfx)
        self.cells = list(cells) if cells else None                 # the fill order [(col, row)] (default row by row)
        self.x0, self.y0, self.pw, self.ph, self.n, self.t, self.cols, self.wave, self.first = x0, y0, pw, pw / 2, n, t, cols, wave, first
        self.gap = gap if gap is not None else pw * 0.12
        self.glow_t = glow_t
        self.count = int(math.ceil(n - 1e-9))

    def rect(self, i):
        col, row = self.cells[i] if self.cells else (i % self.cols, i // self.cols)
        return skia.Rect.MakeXYWH(self.x0 + col * (self.pw + self.gap), self.y0 + row * (self.ph + self.gap), self.pw, self.ph)

    def bounds(self, res):
        rows = (self.count + self.cols - 1) // self.cols
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y0 - 200, self.cols * (self.pw + self.gap) + 400, rows * (self.ph + self.gap) + 400)

    def cues(self):
        return [("ticks", self.t, 0.3, {"n": 6})] if self.sfx and self.t > 0.1 else []

    def draw(self, c, res, t):
        a0 = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a0 <= 0:
            return
        sc = abs(c.getTotalMatrix().getScaleX())
        glow = ramp(t, self.glow_t, 0.5) if self.glow_t is not None else 0.0
        for i in range(self.count):
            if i < self.first:
                u = 1.0
            else:
                u = ramp(t, self.t + (i - self.first) / max(1, self.count - self.first) * self.wave, 0.25)
            if u <= 0:
                continue
            R = self.rect(i)
            s = 0.85 + 0.15 * ease_out_back(u)
            Rs = skia.Rect.MakeXYWH(R.centerX() - R.width() * s / 2, R.centerY() - R.height() * s / 2, R.width() * s, R.height() * s)
            frac = 1.0 if i < int(self.n) else self.n - int(self.n)
            CanZoom._pool(None, c, Rs, a0 * clamp(u * 2), frac, glow, sc)


class PartCoin(Item):
    """A FRACTION of one brass coin (frac of the disc), the rest a dashed outline. PartCoin(x, y, r, frac, t_in)"""
    z = 32

    def __init__(self, x, y, r, frac, t_in, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.frac = x, y, r, frac

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 2, self.y - self.r * 2, self.r * 4, self.r * 4)

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.25)
        a = self.fade(t) * clamp(u * 2)
        if a <= 0:
            return
        x, y, r = self.x, self.y - (1 - u) * self.r, self.r
        pe = paint(BRASS_LT, 0.7 * a, stroke=max(3.0, r * 0.07)); pe.setPathEffect(skia.DashPathEffect.Make([r * 0.25, r * 0.18], 0))
        c.drawCircle(x, y, r, pe)
        wedge = skia.Path(); wedge.moveTo(x, y)
        wedge.arcTo(skia.Rect.MakeLTRB(x - r * 1.3, y - r * 1.3, x + r * 1.3, y + r * 1.3), -90, 360 * self.frac, False); wedge.close()
        c.save(); c.clipPath(wedge, skia.ClipOp.kIntersect, True)
        draw_coin(c, x, y, r * ease_out_back(u), a)
        c.restore()


class SquareBar(Item):
    """A bar of n small lime-plaster squares (cols x rows), laid out pale from t_in; from lit_t the first k light NEEL in a
    quick wave (a picture of a share: k in n). SquareBar(x0, y0, cols, rows, s, gap, t_in, k, lit_t, wave=0.6)"""
    z = 30

    def __init__(self, x0, y0, cols, rows, s, gap, t_in, k, lit_t, wave=0.6, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.cols, self.rows, self.s, self.gap, self.k, self.lit_t, self.wave = x0, y0, cols, rows, s, gap, k, lit_t, wave

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 100, self.y0 - 100, self.cols * (self.s + self.gap) + 200, self.rows * (self.s + self.gap) + 200)

    def cues(self):
        return [("ticks", self.lit_t, 0.3, {"n": 8})] if self.sfx and self.lit_t is not None else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        n = self.cols * self.rows
        for i in range(n):                                       # column-major: the lit part fills from the left
            col, row = i // self.rows, i % self.rows
            R = skia.Rect.MakeXYWH(self.x0 + col * (self.s + self.gap), self.y0 + row * (self.s + self.gap), self.s, self.s)
            v = ramp(t, self.lit_t + i / max(1, self.k) * self.wave, 0.18) if (self.lit_t is not None and i < self.k) else 0.0
            c.drawRect(R.makeOffset(8 * SH_DX, 8 * SH_DY), paint(SH, 0.30 * a, blur=4))
            c.drawRect(R, paint(_mix(_mix(CLAY_LT, LIME, 0.55), ACC_LT, v), a))
            c.drawRect(R, paint(_mix((120, 110, 92), ACC_DK, v), 0.6 * a, stroke=4))


def _drop_path(x, y, r):
    """a milk drop (point up), radius r of its round part, centred on the round part"""
    p = skia.Path()
    p.moveTo(x, y - r * 1.9)
    p.cubicTo(x + r * 0.35, y - r * 1.25, x + r, y - r * 0.75, x + r, y)
    p.cubicTo(x + r, y + r * 0.56, x + r * 0.56, y + r, x, y + r)
    p.cubicTo(x - r * 0.56, y + r, x - r, y + r * 0.56, x - r, y)
    p.cubicTo(x - r, y - r * 0.75, x - r * 0.35, y - r * 1.25, x, y - r * 1.9)
    p.close()
    return p


class DropSplit(Item):
    """ONE big milk drop (all of India's milk) that SPLITS at split_t into n small drops in a grid (cols, pitch), the
    first `lit` of them NEEL (a share: about 1 in 20). DropSplit(x, y, R, t_in, split_t, n=20, cols=10, pitch=170, r=58, lit=1,
    gx=None, gy=None) (x, y) = the big drop; (gx, gy) = the grid's first drop."""
    z = 31

    def __init__(self, x, y, R, t_in, split_t, n=20, cols=10, pitch=170.0, r=58.0, lit=1, gx=None, gy=None, wave=0.7,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.R, self.split_t, self.n, self.cols, self.p, self.r, self.lit, self.wave = x, y, R, split_t, n, cols, pitch, r, lit, wave
        self.gx = gx if gx is not None else x - (cols - 1) * pitch / 2
        self.gy = gy if gy is not None else y - pitch * ((n + cols - 1) // cols - 1) / 2

    def xy(self, i):
        return self.gx + (i % self.cols) * self.p, self.gy + (i // self.cols) * self.p

    def bounds(self, res):
        R = max(self.R * 2.5, self.cols * self.p)
        return skia.Rect.MakeXYWH(min(self.x, self.gx) - R, min(self.y, self.gy) - R, 2 * R + abs(self.gx - self.x), 2 * R + abs(self.gy - self.y))

    def cues(self):
        return [("ticks", self.split_t, 0.3, {"n": 8})] if self.sfx else []

    def _drop(self, c, x, y, r, a, rgb):
        p = _drop_path(x, y, r)
        c.save(); c.translate(r * 0.25 * SH_DX, r * 0.25 * SH_DY); c.drawPath(p, paint(SH, 0.35 * a, blur=r * 0.12)); c.restore()
        c.drawPath(p, _rgrad(x - r * 0.35, y - r * 0.4, r * 1.6, [(*_mix(rgb, (255, 255, 255), 0.5), a), (*rgb, a), (*_mix(rgb, (150, 150, 140), 0.35), a)], [0.0, 0.55, 1.0]))
        c.drawCircle(x - r * 0.35, y - r * 0.25, r * 0.16, paint((255, 255, 255), 0.7 * a))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        big = 1 - ramp(t, self.split_t, 0.3)
        if big > 0:
            self._drop(c, self.x, self.y, self.R * (0.9 + 0.1 * big), a * big, MILK)
        for i in range(self.n):
            u = ramp(t, self.split_t + i / max(1, self.n - 1) * self.wave, 0.25)
            if u <= 0:
                continue
            x1, y1 = self.xy(i)
            e = ease_out_cubic(u)
            x = self.x + (x1 - self.x) * e
            y = self.y + (y1 - self.y) * e
            self._drop(c, x, y, self.r * (0.6 + 0.4 * ease_out_back(u)), a * clamp(u * 3), ACC_LT if i < self.lit else MILK)


class SignGrid(Item):
    """Small blank indigo tin plaques (one per district union) popping in a grid in waves: keys [(t, n)] as CanGrid (the
    first key = shown from then; later keys add plaques; never a count in between: the figure is a separate StepTxt).
    SignGrid(x0, y0, w, h, keys, t_in, cols=6, px=None, py=None, wave=0.5)"""
    z = 31

    def __init__(self, x0, y0, w, h, keys, t_in, cols=6, px=None, py=None, wave=0.5, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.w, self.h, self.keys, self.cols, self.wave = x0, y0, w, h, list(keys), cols, wave
        self.px, self.py = px or w * 1.15, py or h * 1.3

    def xy(self, i):
        return self.x0 + (i % self.cols) * self.px, self.y0 + (i // self.cols) * self.py

    def bounds(self, res):
        n = max(k[1] for k in self.keys)
        rows = (n + self.cols - 1) // self.cols
        return skia.Rect.MakeLTRB(self.x0 - self.w, self.y0 - self.h, self.x0 + self.cols * self.px + self.w, self.y0 + rows * self.py + self.h)

    def cues(self):
        return [("ticks", t, 0.3, {"n": 6}) for i, (t, n) in enumerate(self.keys) if self.sfx and t > 0.1]

    def _appear(self, i, t):
        if i < self.keys[0][1]:
            return ramp(t, self.keys[0][0] + i / max(1, self.keys[0][1]) * self.wave, 0.22)
        for k in range(1, len(self.keys)):
            t1, n1 = self.keys[k]
            n0 = self.keys[k - 1][1]
            if i < n1:
                return ramp(t, t1 + (i - n0) / max(1.0, n1 - n0) * self.wave, 0.22)
        return 0.0

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0:
            return
        n = max(k[1] for k in self.keys)
        for i in range(n):
            u = self._appear(i, t)
            if u <= 0:
                continue
            x, y = self.xy(i)
            s = ease_out_back(u)
            a = a0 * clamp(u * 2)
            R = skia.Rect.MakeXYWH(x - self.w * s / 2, y - self.h * s / 2, self.w * s, self.h * s)
            drop(c, R, 0.40 * a, 18, 10)
            c.drawRect(R.makeOutset(10, 10), paint(WOOD, a))
            c.save(); c.clipRect(R)
            _tile(c, tin_tex(), R, 600.0, skia.Paint(), off=(R.left(), R.top()))
            c.restore()
            c.drawLine(R.left() + R.width() * 0.2, R.centerY(), R.right() - R.width() * 0.2, R.centerY(), paint(_mix((120, 130, 170), FINK, 0.6), 0.8 * a, stroke=max(4.0, self.h * 0.10)))
            for (sx, sy) in ((R.left() + 16, R.top() + 16), (R.right() - 16, R.top() + 16)):
                c.drawCircle(sx, sy, 7, paint((170, 166, 160), a))


# ====================================================================== stage 4 (chapter VI and the finale)
class WashedPrints(Item):
    """(6C) 3F's lime prints of the pattern's stamp (copies), laid out from t_in; a copy listed in `fail` {index: t}
    washes out at its time (a hairline crack, then it fades to a faint dashed outline: a copy that did not take root).
    WashedPrints(pts=[(x, y, s)], t_in, fail={1: t, ...})"""
    z = 29

    def __init__(self, pts, t_in, fail=None, rgb=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.fail, self.rgb = list(pts), dict(fail or {}), rgb or FINK

    def bounds(self, res):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]; s = max(p[2] for p in self.pts)
        return skia.Rect.MakeLTRB(min(xs) - s, min(ys) - s, max(xs) + s, max(ys) + s)

    def cues(self):
        ts = sorted(self.fail.values())
        return [("slide", ts[0], 0.06, {})] if (self.sfx and ts) else []

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0:
            return
        for k, (x, y, s) in enumerate(self.pts):
            tf = self.fail.get(k)
            u = 0.0 if tf is None else ramp(t, tf, 0.7)
            StampPrints.pyramid(c, x, y, s, a0 * (0.85 - 0.68 * ease_in_out(u)), self.rgb)
            if tf is not None and t >= tf:
                cu = ramp(t, tf, 0.25)
                p = paint((60, 44, 32), 0.75 * a0 * (1 - 0.5 * u), stroke=max(6.0, s * 0.025))
                pts = [(x - s * 0.42, y - s * 0.30), (x - s * 0.12, y - s * 0.02), (x + s * 0.04, y - s * 0.18),
                       (x + s * 0.30, y + s * 0.22), (x + s * 0.46, y + s * 0.36)]
                n = 1 + int(cu * (len(pts) - 1) + 0.999)
                path = skia.Path(); path.moveTo(*pts[0])
                for q in pts[1:n]:
                    path.lineTo(*q)
                c.drawPath(path, p)
                if u > 0:                                          # the outline that is left of it
                    pe = paint(self.rgb, 0.40 * a0 * u, stroke=max(5.0, s * 0.02))
                    pe.setPathEffect(skia.DashPathEffect.Make([s * 0.06, s * 0.05], 0))
                    th = s * 0.20
                    c.drawRect(skia.Rect.MakeLTRB(x - s * 0.5, y - s * 0.5 + th * 0.2, x + s * 0.5, y + s * 0.5), pe)


class YardWall(Item):
    """(6B) a low lime-washed compound wall seen from above around a small yard (an ILLUSTRATION of a protected market):
    a thick lime band with its shadow to the lower right and a closed gate (a wooden bar across a gap). lit_t edges it
    neel for a moment. YardWall(x0, y0, x1, y1, t_in, lit_t=None, thick=56)"""
    z = 30

    def __init__(self, x0, y0, x1, y1, t_in, lit_t=None, thick=56.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.r, self.lit_t, self.th = (x0, y0, x1, y1), lit_t, thick

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 200, y0 - 200, x1 + 260, y1 + 260)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        x0, y0, x1, y1 = self.r
        th = self.th
        gx0, gx1 = x0 + (x1 - x0) * 0.42, x0 + (x1 - x0) * 0.58          # the gate on the bottom side
        segs = [(x0, y0, x1, y0 + th), (x1 - th, y0, x1, y1), (x0, y0, x0 + th, y1), (x0, y1 - th, gx0, y1), (gx1, y1 - th, x1, y1)]
        for (a0, b0, a1, b1) in segs:                                      # shadow first (low sun from the upper left)
            c.drawRect(skia.Rect.MakeLTRB(a0 + 34, b0 + 30, a1 + 34, b1 + 30), paint((30, 20, 12), 0.45 * a, blur=18))
        for (a0, b0, a1, b1) in segs:
            R = skia.Rect.MakeLTRB(a0, b0, a1, b1)
            c.drawRect(R, paint(LIME, 0.92 * a))
            c.drawRect(skia.Rect.MakeLTRB(a0, b0, a1, b0 + min(14.0, (b1 - b0) * 0.3)), paint((255, 252, 240), 0.35 * a))
            for k in range(int((a1 - a0 + b1 - b0) / 90)):                  # chipped lime
                hx = a0 + (a1 - a0) * _hash(k * 3.1 + a0 * 0.01)
                hy = b0 + (b1 - b0) * _hash(k * 5.7 + b0 * 0.01)
                c.drawCircle(hx, hy, 7 + 6 * _hash(k * 1.3), paint(LIME_DK, 0.6 * a))
        pb = paint((126, 88, 52), 0.95 * a)                                  # the closed gate: a wooden bar
        c.drawRect(skia.Rect.MakeLTRB(gx0 - 10, y1 - th * 0.75, gx1 + 10, y1 - th * 0.25), pb)
        if self.lit_t is not None and t >= self.lit_t:
            u = ramp(t, self.lit_t, 0.45)
            k = (1 - ramp(t, self.lit_t + 1.6, 0.8)) * ease_in_out(u)
            if k > 0:
                pe = paint(ACC, 0.85 * a * k, stroke=12)
                c.drawRect(skia.Rect.MakeLTRB(x0 - 30, y0 - 30, x1 + 30, y1 + 30), pe)


class GlowBox(Item):
    """(the finale) a soft neel glow laid over an area of the yard (1A's pools): it swells in over 0.6 s from t_in, breathes
    gently, and fades from t_out. GlowBox(x0, y0, x1, y1, t_in, t_out=None, blur=300)  (L039's, recoloured neel)"""
    z = 95

    def __init__(self, x0, y0, x1, y1, t_in, t_out=None, blur=300.0, strength=0.55, z=None, rgb=ACC_LT, core=(200, 228, 255)):
        super().__init__(t_in, t_out, z, False)
        self.r, self.blur, self.k, self.rgb, self.core = (x0, y0, x1, y1), blur, strength, rgb, core

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 3 * self.blur, y0 - 3 * self.blur, x1 + 3 * self.blur, y1 + 3 * self.blur)

    def draw(self, c, res, t):
        a = self.fade(t) * ease_in_out(ramp(t, self.t_in, 0.6))
        if a <= 0:
            return
        a *= self.k * (0.88 + 0.12 * math.sin(2 * math.pi * (t - self.t_in) / 2.4))
        x0, y0, x1, y1 = self.r
        R = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.drawRect(R.makeOutset(self.blur * 0.3, self.blur * 0.3), paint(self.rgb, 0.55 * a, blur=self.blur))
        c.drawRect(R, paint(self.core, 0.30 * a, blur=self.blur * 0.25))


class Glint(Item):
    """(the finale) a brief sparkle at a world point: a soft glow and a four-point star that swell and fade over dur.
    r = the star's arm length in world px. Glint(x, y, t_in, r, dur=1.1)  (L039's, recoloured milk-white / neel)"""
    z = 96

    def __init__(self, x, y, t_in, r, dur=1.1, t_out=None, z=None, sfx=False, strength=1.0, rgb=(200, 228, 255)):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.dur, self.k, self.rgb = x, y, r, dur, strength, rgb

    def visible(self, t):
        return self.t_in - 0.01 <= t < self.t_in + self.dur + 0.05

    def bounds(self, res):
        R = self.r * 2.5
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or u >= 1:
            return
        e = math.sin(math.pi * u) ** 1.2 * self.k
        r = self.r * (0.6 + 0.4 * math.sin(math.pi * min(1.0, u * 1.4)))
        c.drawCircle(self.x, self.y, r * 0.9, paint(self.rgb, 0.55 * e, blur=r * 0.45))
        c.drawCircle(self.x, self.y, r * 0.22, paint((250, 252, 255), 0.95 * e, blur=r * 0.10))
        p = paint((246, 250, 255), 0.9 * e, stroke=max(2.0, r * 0.07)); p.setStrokeCap(skia.Paint.kRound_Cap)
        for ang in (0, 90):
            ra = math.radians(ang + 20 * u)
            c.drawLine(self.x - math.cos(ra) * r, self.y - math.sin(ra) * r, self.x + math.cos(ra) * r, self.y + math.sin(ra) * r, p)


class CanIcon(Item):
    """(the finale) ONE generic can drawn at a fixed size beside a closing label (the unit: the 1948 day), or a small grid
    of pools (`pools` > 0: 1A's 12.4 pools as tiles, the last part-filled), popping in at t_in. CanIcon(x, y, r, t_in)"""
    z = 96

    def __init__(self, x, y, r, t_in, pools=0.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.pools = x, y, r, pools

    def bounds(self, res):
        R = self.r * 8
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def draw(self, c, res, t):
        a = self.fade(t) * ease_out_cubic(ramp(t, self.t_in, 0.35))
        if a <= 0:
            return
        if self.pools <= 0:
            draw_can(c, self.x, self.y, self.r, a=a, lid=False, milk=True)
            return
        n, cols = self.pools, 5
        w = self.r * 2.0
        h = w * 0.5
        gap = w * 0.12
        x0 = self.x - (cols * w + (cols - 1) * gap) / 2
        rows = int(math.ceil(n / cols))
        y0 = self.y - (rows * h + (rows - 1) * gap) / 2
        for k in range(int(math.ceil(n))):
            frac = min(1.0, n - k)
            cx, cy = x0 + (k % cols) * (w + gap), y0 + (k // cols) * (h + gap)
            c.drawRect(skia.Rect.MakeLTRB(cx, cy, cx + w, cy + h), paint((150, 146, 136), 0.9 * a))
            c.drawRect(skia.Rect.MakeLTRB(cx + w * 0.06, cy + h * 0.1, cx + w * (0.06 + 0.88 * frac), cy + h * 0.9),
                       paint(MILK, 0.95 * a))
