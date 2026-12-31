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
