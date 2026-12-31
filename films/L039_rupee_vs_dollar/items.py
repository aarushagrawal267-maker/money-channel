"""L039_rupee_vs_dollar: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE GADDI. The floor of an old Indian exchange house (a sarraf's / trading firm's gaddi room) seen from
STRAIGHT ABOVE in late-afternoon light: white cotton gaddis (floor mattresses, tufted on a grid) laid in six long runs,
one per chapter (rows go DOWN; odd rows run left -> right, even rows right -> left); a row of white bolsters (takiyas)
along the top of every run; between the runs a strip of dark polished sheesham floor (under the burned captions at the
station zoom); low writing desks, brass inkwells, tied ledgers, brass trays and cash boxes stand on the cotton between the
stations; at each row's end an engraved BRASS PLAQUE lies on the cotton (J plates: the chapter's numeral, title and sub;
U plates: the payoff engraved as the chapter ends); warm light falls through a carved JAALI window in soft patterned
patches that drift slowly (the afternoon passing). Nothing on the board is a logo, a banknote or a real coin design.
THE UNIT: ONE COIN = ₹1. A RATE is a ROW of coins lying in a wooden groove beside a brass rule: the rupees one US dollar
cost (a higher number = a weaker rupee); every rate compared side by side shares ONE coin size (the hook: 3.32 coins vs
92.91 coins = 28 x as long). Coins are GENERIC brass discs (DRAWN_COINS). For dollar amounts (stages 2-4): ONE BRASS
TOKEN = $1 BILLION (`TokenGrid`). For import cover: ONE SQUARE = ONE WEEK OF IMPORTS (`WeekSlips`).
Stations are built from PHYSICAL OBJECTS THAT MOVE AND CHANGE (coin rows that grow coin by coin, a cotton thread that ties
the rate to sterling / a basket and SNAPS in 1991, a brass bar that shortens, tied ledgers (the open questions) whose
string is untied when answered, a crate of gold bars, week slips); cream paper SLIPS carry labels and sources only; ink
printed on the cotton carries headings and hero figures; typed RECREATION sheets (Martel serif) quote only real words.
ONE accent: PEACOCK (a deep peacock blue-green): the key figure, the mark, the enamel in the plaques. Brass, maroon cloth
and sheesham are materials, never meaning.

Fonts (fonts/<role>.ttf, see fonts/LICENSES.txt; all SIL OFL 1.1): fig = Eczar ExtraBold (hero figures; caps 0.65; ₹ ≈ × ·
– ½ $ £, NO ⅓ →), head = Eczar SemiBold (headings, plaques), cond / condb / label = Martel Sans SemiBold / Bold / Bold
(labels, notes, slips; caps 0.68; ₹ ≈ × · – ½), serif / serifb = Martel Regular / Bold (RECREATION sheets; ₹ present),
hand = Kalam (a munim's pencil; ₹). Arrows: items.Arrow (no font here has →).

Written for L039 (stage 1):
    cotton_tex / wood_tex / brass_tex / jaali_tex / print_tex   periodic textures (numpy, built once a process; tiled
                  with drawImageRect, never a shader)
    GaddiBoard    the whole world (cotton runs, tufts, bolsters, sheesham strips, props between the stations, the brass
                  J / U plaques, station marks, the legend); far away one cached image; base(c, res, rect, t) redraws it
    JaaliLight    warm patterned light through a carved window, in soft diagonal patches drifting slowly (screen blend)
    draw_coin     a GENERIC brass coin seen from above; draw_token: a brass token ($1 billion, for later stages)
    CoinRow       a RATE: a wooden groove with n coins (fractional: the last coin is cut) from x0; keys [(t, n)] step the
                  count (new coins drop in, a quick wave left -> right: never a number in between, the label is separate)
    RateRule      a brass rule with ticks every `step` coins and ₹ labels (the scale every row in a station shares)
    Slip          a cream paper slip pinned to the cotton (title + subs): laid out pale, lit on its word ((x, y) = LEFT-CENTRE)
    Ink           type printed on the cotton (kit.Txt): ghost until lit_t (or hidden), a faint print texture
    LitTxt        kit Txt drawn dim until lit_t
    Tag           a cream tag on a cotton string (rows; lit_t; a small swing)
    WeekSlips     n small week squares (fractional) on one scale, in a grid; ghost slots before they light
    GoldCrate     an open pine crate of generic gold bars in straw; lit_t brightens it; leave_t slides it away
    Ledger        a maroon cloth ledger tied with white cotton string and a tag letter (an OPEN QUESTION); open_t unties
                  the string and opens it (later stages answer the questions)
    Weight        a generic brass weight seen from above with an engraved symbol (£ / $) or blank
    Basket        a woven cane basket holding a few blank brass weights (a basket of currencies)
    Thread        a cotton thread from a to b (sag); tight_t pulls it taut (it trembles); snap_t breaks it (the ends recoil)
    BrassBar      a brass bar whose length steps at keys (a short slide; the label is separate)
    TokenGrid     brass tokens in a grid ($1 billion each; fractional last); lit keys (for stages 2-4)
    RecSheet      a typed RECREATION sheet quoting only real words; lines highlighted on their words
    Disclaimer    the honesty line fixed in the FRAME (top right): stage 4 decides its use
Copied from L038 / L037 (recoloured): Rule, Arrow, Bracket, Ring, Ping, wrap_words, BoardBand, Veil, Flash, PayoffPlate
    (engraved), NumeralLit (enamel), type_fade.
Written for L039 (stage 2, chapters II-III; at the END of this file):
    draw_token_rgb  a token in any metal colour (gold tokens for gold imports), cut when fractional
    TokenPile     brass tokens ($1 billion each) in a grid (rows or columns, up or down): keys [(t, n)] pop new tokens in
                  or slide the extra ones away (ghost_lost leaves dashed outlines); segs colour runs of tokens
    TokenFlight   n tokens appear at one grid and fly in a low arc to another (money leaving)
    QuoteSheet    a typed RECREATION sheet: header / sub / footer from t_in, the quote's lines grey rows until typed
                  (type_t, type_dur), pale peacock marker bands on lines (hi)
    OilDrum       a steel oil drum seen from above (lit_t: a glint)
    DashBox       a dashed outline (an empty place)
    CrateBack     a GoldCrate that comes back: hidden until back_t, then slides in from an offset
    Dockets       n cream dockets that split at t_split: the first k get a peacock band, the rest slide right (brass band)
    ThreadLine    a thread pinned through points with brass pins, drawn on over dur (a chart line as a pinned thread)
    LooseThread   1F's snapped thread lying loose (no sound, no shake)
    draw_basket / BasketRow   small cane baskets of vegetables (ONE BASKET = 1993 PRICES) in a row like CoinRow
    AnswerLedger  a Ledger answered with open_t (its tag leaves the layout checks once untied): 3A's NEW ledger A
Written for L039 (stage 3, chapters IV-V; at the END of this file):
    Strongbox / StrongLid  a brass-bound sheesham strongbox with dividers (its contents are TokenPiles) and its lid, drawn
                  above the contents: closed until open_t, then it swings up and stands as a bar on its hinge (4B)
    BrassTray     a shallow brass tray (under a TokenPile: a year's dollar flows, 5A / 5B; the pays / gains trays, 4F)
    ReserveChart  reserves on ONE axis from 0 in stacked bands (foreign currency assets, gold, SDR + IMF) over dated points;
                  keys [(t, i)] draw it on to point i (a picture; figures are separate Lands) (4D, 4E)
    Dial          a brass-rimmed gauge: ticks + labels (texts_for_check), needles that move between keyed values with a small
                  settle, ghost ticks where a needle stood (4A dollar index, 5C pump dials)
    MoveWeight    a Weight ('$', '₹') that slides between keyed positions (4B sells / buys, 4E the swap leg, 4F pays / gains)
    ArcArrow      a curved arrow drawn on along a quadratic arc; dash for a future leg (4E swap)
    DropCoin      one generic coin dropping in with a peacock rim (the added ₹1, 5A)
    Sheen         a peacock-tinted light band sweeping once over a rect (a pile 'revalued' on its word)
    InkStamp      a rotated rubber stamp pressed on with a small shake (ON PAPER · COMPUTED, 5B)
    Suitcase      a generic hard suitcase from above (5D); Tag hangs price tags from it
    Recorder      a chart recorder (ILLUSTRATION): a slider whose pen traces a zigzag on a scrolling tape; a damper engages at
                  damp_t and the trace calms; level_t draws the slow drift (the level) dashed (4F)
    CutTxt        a kit Txt shown until t_cut exactly: a dated label replaced by another (4A dial label)
Written for L039 (stage 4, chapter VI and the finale; at the END of this file; nothing above changed):
    Cushion       a small white tufted gaddi cushion with peacock piping that slides in (6B: the BUFFER)
    Rod           (the finale) a straight rod drawn on from a pale base to its length (the market years' rows, big
                  enough to read in the whole-room view)
    Glint / GlowBox  (the finale) a brief sparkle; a soft glow over an area of the room (1A's rows) (L038's, recoloured)
    HabitRail     (6B-6E) the four habits: four numbered cream slips side by side, each lit on its number word
    CutNum        a kit Num shown until t_cut exactly (a dated figure replaced at once; 6C)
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


# ====================================================================== palette (a gaddi room in late-afternoon light)
BG = (34, 24, 18)                 # the room beyond the floor (dark)
COTTON = (234, 229, 216)          # white cotton gaddi, warm
COTTON_DK = (206, 199, 184)
COTTON_LT = (245, 241, 231)
WOOD = (96, 60, 38)               # polished sheesham floor strips
WOOD_DK = (58, 36, 22)
WOOD_LT = (132, 88, 56)
BRASS = (196, 154, 72)
BRASS_LT = (236, 204, 126)
BRASS_DK = (126, 92, 38)
ENGRAVE = (70, 48, 20)            # engraving in brass
MAROON = (112, 40, 38)            # ledger cloth (a material, not meaning)
MAROON_DK = (72, 24, 24)
CANE = (196, 160, 102)            # woven cane
PINE = (214, 184, 136)            # crate wood
PINE_DK = (160, 126, 82)
GOLD_BAR = (222, 178, 70)
STEEL = (120, 122, 124)
STEEL_DK = (64, 66, 68)
STEEL_LT = (182, 186, 188)
CARD = (247, 239, 216)            # cream paper slips
CARD_SH = (206, 192, 160)
BOARD_HB = (150, 120, 70)         # the slip's brass pin
PAPER = (248, 245, 236)           # typed sheets
INK = (36, 30, 28)                # type on slips / paper
MUTE = (104, 94, 86)              # notes on slips
FINK = (40, 34, 32)               # ink printed on the cotton
FMUTE = (96, 88, 80)              # small notes printed on the cotton
GHOST = (212, 206, 193)           # an unlit print (laid out, not readable)
ACC = (0, 108, 118)               # THE accent: PEACOCK (type on the cotton)
ACC_LT = (22, 146, 156)           # peacock as a fill
ACC_DK = (0, 82, 90)              # peacock as type on slips
HILITE = (186, 226, 222)          # a pale peacock marker band on paper (dark type on top)
COIN = (206, 166, 82)             # a generic brass coin
COIN_LT = (246, 216, 140)
COIN_DK = (132, 96, 40)
SH = (40, 28, 20)                 # shadow colour
SH_DX, SH_DY = 0.55, 0.85         # shadows fall down and to the RIGHT (light from the upper left)

# ====================================================================== geometry (world px; a 16:9 frame at zoom z = 3840/z x 2160/z)
NROW, NCOL = 6, 6                  # six gaddi runs (chapters), six stations per run
RY = 3000.0                        # row pitch (rows go DOWN)
CX = 5400.0                        # station pitch along a row
SW_W, SW_H = 3660.0, 1580.0        # a station's content box: x +- 1830, y - 800 .. y + 780
RUN_Y0, RUN_Y1 = -1150.0, 960.0    # a run's cotton, relative to its row's y (the sheesham strip below it)
BOLSTER_Y0, BOLSTER_Y1 = -1090.0, -935.0   # the bolsters along the top of each run
WOOD_Y = 1405.0                    # the middle of the sheesham strip, relative to its row's y
PLATE_W, PLATE_H = 3600.0, 1500.0  # the J / U brass plaques
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the plaque bays: -5400 and 32,400
RUN_X0, RUN_X1 = X_LEFT - 2700.0, X_RIGHT + 2700.0     # where each run of cotton starts and ends
EXTENT = (RUN_X0 - 1500.0, RUN_Y0 - 1300.0, RUN_X1 + 1500.0, (NROW - 1) * RY + WOOD_Y + 1400.0)
_TEX = {}


def row_y(ch):
    return (ch - 1) * RY


def wood_y(ch):
    """the middle of the sheesham strip under row ch (the turn crosses it)"""
    return row_y(ch) + WOOD_Y


# ====================================================================== helpers (from L038)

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


def drop(c, R, a=0.30, d=34, blur=22, rr=None):
    """a soft shadow of a rect (or round rect radius rr) thrown down-right (low sun from the upper left)"""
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


# ====================================================================== textures

# ====================================================================== textures


def cotton_tex():
    """white cotton: a fine plain weave (warp and weft ridges), soft blotches, slubs (periodic, 1024 px)"""
    if "cot" not in _TEX:
        n = 1024
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        weave = 0.5 * np.sin(xx * 2 * math.pi / 8.0) * np.sin(yy * 2 * math.pi / 8.0 + 1.3)
        big = _periodic_noise(n, 70, 31)
        mid = _periodic_noise(n, 7, 32)
        fine = _periodic_noise(n, 1.0, 33)
        rng = np.random.default_rng(34)
        slub = np.zeros((n, n), np.float32)
        for _ in range(500):
            x, y = rng.integers(0, n, 2)
            L = int(rng.integers(10, 40))
            slub[y, max(0, x - L):x + L] += rng.uniform(0.4, 1.0)
        L_ = 1.0 + 0.016 * big + 0.012 * mid + 0.020 * fine + 0.030 * weave + 0.03 * slub
        base = np.array(COTTON, np.float32)
        rgb = base[None, None, :] * L_[..., None]
        rgb[..., 2] -= 2.5 * big
        _TEX["cot"] = _rgba_img(np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), np.full((n, n), 255, np.uint8)]))
    return _TEX["cot"]


def wood_tex():
    """polished sheesham planks running along x: grain streaks, darker figure, plank seams (periodic, 2048 x 512)"""
    if "wood" not in _TEX:
        w, h = 2048, 512
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        warp = _periodic_noise(w, 40, 41, m=h) * 18
        grain = np.sin((yy + warp) * 2 * math.pi / 9.0) * 0.5 + 0.5
        figure = _periodic_noise(w, 22, 42, m=h)
        fine = _periodic_noise(w, 1.2, 43, m=h)
        L_ = 0.86 + 0.10 * grain + 0.07 * figure + 0.03 * fine
        for s in (0, 128, 256, 384):
            L_[s:s + 3, :] *= 0.55
        base = np.array(WOOD, np.float32)
        rgb = base[None, None, :] * L_[..., None]
        _TEX["wood"] = _rgba_img(np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), np.full((h, w), 255, np.uint8)]))
    return _TEX["wood"]


def brass_tex():
    """brushed brass (horizontal brushing, soft cloud), periodic 1024 x 256"""
    if "brass" not in _TEX:
        w, h = 1024, 256
        brush = _periodic_noise(w, 0.8, 51, m=h)
        brush = np.repeat(brush.mean(axis=1, keepdims=True), w, axis=1) * 0.6 + _periodic_noise(w, 0.6, 52, m=h) * 0.25
        cloud = _periodic_noise(w, 30, 53, m=h)
        L_ = 1.0 + 0.06 * brush + 0.025 * cloud
        base = np.array(BRASS, np.float32)
        rgb = base[None, None, :] * L_[..., None]
        _TEX["brass"] = _rgba_img(np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), np.full((h, w), 255, np.uint8)]))
    return _TEX["brass"]


def jaali_tex(kind=0):
    """light through a carved jaali (a lattice of eight-pointed star openings), periodic 512 px, soft-edged.
    kind 0: the BARS (brown, alpha = shade); kind 1: the OPENINGS (warm white, alpha = light)."""
    key = ("jaali", kind)
    if key not in _TEX:
        n = 512
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        u = (xx % 128) - 64.0
        v = (yy % 128) - 64.0
        sq = np.maximum(np.abs(u), np.abs(v))
        di = (np.abs(u) + np.abs(v)) / math.sqrt(2)
        star = np.minimum(sq, di)
        lit = np.clip((46.0 - star) / 5.0, 0, 1)
        lit = np.real(np.fft.ifft2(np.fft.fft2(lit) * np.exp(-(np.fft.fftfreq(n)[None, :] ** 2 + np.fft.fftfreq(n)[:, None] ** 2) * (2 * math.pi * 2.5) ** 2 / 2)))
        lit = np.clip(lit, 0, 1)
        arr = np.zeros((n, n, 4), np.uint8)
        if kind == 0:
            arr[..., 0], arr[..., 1], arr[..., 2] = 96, 66, 40
            arr[..., 3] = np.clip((1 - lit) * 255, 0, 255).astype(np.uint8)
        else:
            arr[..., 0], arr[..., 1], arr[..., 2] = 255, 214, 150
            arr[..., 3] = np.clip(lit * 255, 0, 255).astype(np.uint8)
        _TEX[key] = _rgba_img(arr)
    return _TEX[key]


def print_tex():
    """a speckle mask (alpha = where block-printed ink did not take on the cotton), periodic 512 px"""
    if "print" not in _TEX:
        n = 512
        a = _periodic_noise(n, 1.2, 61) + 0.5 * _periodic_noise(n, 5, 62)
        m = np.clip((a - 1.45) * 140, 0, 255).astype(np.uint8)
        arr = np.zeros((n, n, 4), np.uint8); arr[..., 3] = m
        _TEX["print"] = _rgba_img(arr)
    return _TEX["print"]


# ====================================================================== coins and tokens (generic shapes, never a real design)

def draw_coin(c, x, y, r, a=1.0, rgb=COIN, ghost=False, mark=True):
    """THE UNIT: one generic brass coin (₹1) seen from above, radius r."""
    if a <= 0:
        return
    if ghost:
        c.drawCircle(x, y, r * 0.92, paint(COTTON_DK, 0.9 * a, stroke=max(1.0, r * 0.10)))
        return
    c.drawCircle(x + r * 0.10, y + r * 0.16, r, paint(SH, 0.28 * a, blur=max(1.0, r * 0.12)))
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x - r * 0.35, y - r * 0.40), r * 1.6,
                                               [color(_mix(rgb, COIN_LT, 0.65), a), color(rgb, a), color(_mix(rgb, COIN_DK, 0.55), a)],
                                               [0.0, 0.55, 1.0]))
    c.drawCircle(x, y, r, p)
    c.drawCircle(x, y, r * 0.93, paint(COIN_DK, 0.55 * a, stroke=max(0.8, r * 0.07)))
    if mark and r >= 14:
        c.drawCircle(x, y, r * 0.66, paint(COIN_DK, 0.30 * a, stroke=max(0.6, r * 0.035)))
        if r >= 40:
            c.drawCircle(x, y, r * 0.22, paint(COIN_DK, 0.25 * a, stroke=max(0.6, r * 0.04)))


def draw_token(c, x, y, s, a=1.0, lit=1.0):
    """a brass token ($1 billion, stages 2-4): a small square tablet with a bevel, side s"""
    R = skia.Rect.MakeXYWH(x - s / 2, y - s / 2, s, s)
    c.drawRect(R.makeOffset(s * 0.08, s * 0.12), paint(SH, 0.25 * a * lit))
    rgb = _mix(GHOST, BRASS, lit)
    c.drawRRect(skia.RRect.MakeRectXY(R, s * 0.12, s * 0.12), paint(rgb, a))
    c.drawRRect(skia.RRect.MakeRectXY(R.makeInset(s * 0.14, s * 0.14), s * 0.08, s * 0.08),
                paint(_mix(GHOST, BRASS_LT, lit), 0.7 * a))


# ====================================================================== the world

class GaddiBoard(Item):
    """THE GADDI, the whole world (see the module docstring).
    GaddiBoard(stations=[(x, y, code)], ulabels=[(x, y, code)], jlabels=[(x, y, numeral, title, sub, code)],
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
            key = ("gaddiboard", id(self), cs)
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
            # the sheesham strip under this run (and above the first run)
            for (wy0, wy1) in ((y + RUN_Y1 - 40, y + RY + RUN_Y0 + 40),) + (((self.rect.top(), y + RUN_Y0 + 40),) if ch == 1 else ()):
                W_ = skia.Rect.MakeLTRB(RUN_X0 - 900, wy0, RUN_X1 + 900, min(wy1, self.rect.bottom()))
                Wi = skia.Rect.MakeLTRB(max(W_.left(), rect.left()), max(W_.top(), rect.top()),
                                        min(W_.right(), rect.right()), min(W_.bottom(), rect.bottom()))
                if Wi.width() > 0 and Wi.height() > 0:
                    _tile(c, wood_tex(), Wi, 2600.0, skia.Paint(), off=(0.0, W_.top()), tile_h=650.0)
                    c.drawRect(Wi, paint((255, 220, 170), 0.05))
            Rn = skia.Rect.MakeLTRB(RUN_X0, y + RUN_Y0, RUN_X1, y + RUN_Y1)
            if not _rect_hit(rect, Rn.makeOutset(300, 300)):
                continue
            # the cotton run: shadow on the wood, the cotton, its rolled edges
            c.drawRect(Rn.makeOffset(40 * SH_DX, 70 * SH_DY), paint(SH, 0.45, blur=50))
            Ri = skia.Rect.MakeLTRB(max(rect.left(), Rn.left()), max(rect.top(), Rn.top()),
                                    min(rect.right(), Rn.right()), min(rect.bottom(), Rn.bottom()))
            if Ri.width() > 0 and Ri.height() > 0:
                _tile(c, cotton_tex(), Ri, 1400.0, skia.Paint())
            c.save(); c.clipRect(Rn)
            for (y0, y1, a0) in ((Rn.bottom() - 120, Rn.bottom(), 0.22), (Rn.top(), Rn.top() + 90, 0.10)):
                up = y0 > Rn.top() + 200
                c.drawRect(skia.Rect.MakeLTRB(Rn.left(), y0, Rn.right(), y1),
                           _vgrad(0, y0, 0, y1, [(80, 60, 40, 0.0 if up else a0), (80, 60, 40, a0 if up else 0.0)]))
            for (x0, x1, a0) in ((Rn.left(), Rn.left() + 120, 0.2), (Rn.right() - 120, Rn.right(), 0.2)):
                lf = x0 == Rn.left()
                c.drawRect(skia.Rect.MakeLTRB(x0, Rn.top(), x1, Rn.bottom()),
                           _vgrad(x0, 0, x1, 0, [(80, 60, 40, a0 if lf else 0.0), (80, 60, 40, 0.0 if lf else a0)]))
            c.restore()
            # the seams between mattresses every 2,700 px (a soft fold), tufts on a grid with puffs between them
            if k > 0.05:
                xs = math.floor(max(rect.left(), Rn.left()) / 2700.0) * 2700.0 + 1350.0
                while xs < min(rect.right(), Rn.right()):
                    c.drawLine(xs - 14, Rn.top() + 40, xs - 14, Rn.bottom() - 30, paint((110, 92, 70), 0.16, stroke=40, blur=16))
                    c.drawLine(xs, Rn.top() + 40, xs, Rn.bottom() - 30, paint((120, 102, 80), 0.30, stroke=8))
                    c.drawLine(xs + 10, Rn.top() + 40, xs + 10, Rn.bottom() - 30, paint((255, 255, 255), 0.45, stroke=6))
                    xs += 2700.0
                PX_, PY_ = 675.0, 520.0
                tx0 = math.floor(max(rect.left(), Rn.left()) / PX_) * PX_
                rows_ = [y - 900.0 + j * PY_ for j in range(5)]
                for j, ty in enumerate(rows_):
                    if not (rect.top() - 400 < ty < rect.bottom() + 400) or ty > Rn.bottom() - 60 or ty < Rn.top() + 120:
                        continue
                    tx = tx0 + (PX_ / 2 if j % 2 else 0.0)
                    while tx < min(rect.right(), Rn.right()) - 60:
                        if tx > Rn.left() + 150:
                            # the puff of cotton up-left of each tuft (light) and its dip into the tuft (shade)
                            c.drawCircle(tx - 170, ty - 150, 170, paint((255, 255, 250), 0.16, blur=90))
                            c.drawCircle(tx + 20, ty + 26, 110, paint((96, 78, 56), 0.10, blur=55))
                            for (dx, dy) in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
                                c.drawLine(tx + dx * 14, ty + dy * 12, tx + dx * 80, ty + dy * 64, paint((110, 92, 70), 0.22, stroke=7, blur=3))
                            c.drawCircle(tx, ty, 17, paint((96, 80, 60), 0.55))
                            c.drawCircle(tx - 5, ty - 6, 7, paint((255, 255, 255), 0.7))
                        tx += PX_
            # bolsters (takiyas) along the top of the run
            x = RUN_X0 + 160
            while x < RUN_X1 - 160:
                B = skia.Rect.MakeLTRB(x, y + BOLSTER_Y0, min(x + 2300, RUN_X1 - 160), y + BOLSTER_Y1)
                if _rect_hit(rect, B.makeOutset(80, 120)):
                    self._bolster(c, B)
                x += 2460
        # stations: a faint cotton chaddar spread under each, its code printed small at the bottom left
        for (x, y, code) in self.stations:
            B = skia.Rect.MakeLTRB(x - 1900, y - 860, x + 1900, y + 840)
            if not _rect_hit(rect, B.makeOutset(100, 100)):
                continue
            c.drawRect(B, paint((255, 252, 244), 0.30))
            c.drawRect(B, paint((150, 132, 108), 0.22, stroke=8))
            c.drawRect(B.makeInset(36, 36), paint((150, 132, 108), 0.12, stroke=4))
            if res is not None and k > 0.05:
                draw_text(c, res, code, B.left() + 50, B.bottom() - 40, 84, "head", FMUTE, 0.55, 0.06, "left")
        for (x, y, h1, h2) in self.props:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - 900, y - 900, 1800, 1800)):
                self._prop(c, x, y, h1, h2)
        if res is not None:
            for (x, y, code) in self.ulabels:
                if _rect_hit(rect, skia.Rect.MakeXYWH(x - PLATE_W, y - PLATE_H, 2 * PLATE_W, 2 * PLATE_H)):
                    self._plaque(c, x, y)
            for (x, y, num, title, sub, code) in self.jlabels:
                if _rect_hit(rect, skia.Rect.MakeXYWH(x - PLATE_W, y - PLATE_H, 2 * PLATE_W, 2 * PLATE_H)):
                    self._plaque(c, x, y)
                    self._jplate(c, res, x, y, num, title, sub)
            L_ = self.legend_rect
            if self.legend and _rect_hit(rect, L_.makeOutset(200, 200)):
                self._brass(c, L_)
                for i, s in enumerate(self.legend):
                    sz = (150, 96, 84)[min(i, 2)]
                    engrave(c, res, s, L_.left() + 110, L_.top() + 200 + i * 215,
                            min(sz, kit.fit(res, s, L_.width() - 220, "head" if i == 0 else "condb", 0.04)),
                            "head" if i == 0 else "condb", 0.95, 0.04, "left")

    def _bolster(self, c, B):
        h = B.height()
        c.drawRRect(skia.RRect.MakeRectXY(B.makeOffset(30 * SH_DX, 50 * SH_DY), h / 2, h / 2), paint(SH, 0.30, blur=26))
        c.drawRRect(skia.RRect.MakeRectXY(B, h / 2, h / 2), paint(COTTON_LT, 1.0))
        c.drawRRect(skia.RRect.MakeRectXY(B, h / 2, h / 2), _vgrad(0, B.top(), 0, B.bottom(),
                    [(255, 255, 255, 0.35), (0, 0, 0, 0.0), (60, 44, 30, 0.22)], [0.0, 0.45, 1.0]))
        for xe in (B.left() + h * 0.35, B.right() - h * 0.35):       # gathered ends
            c.drawCircle(xe, (B.top() + B.bottom()) / 2, h * 0.16, paint((150, 132, 108), 0.35))
        c.drawLine(B.left() + h * 0.6, B.top() + h * 0.18, B.right() - h * 0.6, B.top() + h * 0.18, paint((255, 255, 255), 0.5, stroke=8))

    def _brass(self, c, R, rr=26):
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOffset(40 * SH_DX, 60 * SH_DY), rr, rr), paint(SH, 0.40, blur=30))
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, rr, rr), True)
        _tile(c, brass_tex(), R, 1600.0, skia.Paint(), off=(R.left(), R.top()), tile_h=400.0)
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 245, 210, 0.22), (0, 0, 0, 0.0), (60, 40, 10, 0.18)]))
        c.restore()
        c.drawRRect(skia.RRect.MakeRectXY(R, rr, rr), paint(BRASS_DK, 0.9, stroke=14))
        c.drawRRect(skia.RRect.MakeRectXY(R.makeInset(40, 40), rr * 0.6, rr * 0.6), paint(BRASS_LT, 0.55, stroke=6))
        for (sx, sy) in ((R.left() + 90, R.top() + 90), (R.right() - 90, R.top() + 90), (R.left() + 90, R.bottom() - 90),
                         (R.right() - 90, R.bottom() - 90)):
            c.drawCircle(sx, sy, 28, paint(BRASS_DK, 1.0)); c.drawCircle(sx - 5, sy - 6, 14, paint(BRASS_LT, 0.8))
            c.drawLine(sx - 18, sy, sx + 18, sy, paint(ENGRAVE, 0.7, stroke=6))

    def _plaque(self, c, x, y):
        self._brass(c, skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H), rr=40)

    def _jplate(self, c, res, x, y, num, title, sub):
        R = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
        engrave(c, res, num, R.left() + 230, y + 300, 700, "fig", 0.85, 0.0, "left")
        tx = R.left() + 230 + kit.text_width(res, num, 700, "fig", 0.0) + 170
        wmax = R.right() - 180 - tx
        s1 = min(260, kit.fit(res, title, wmax, "head", 0.02))
        engrave(c, res, title, tx, y + 10, s1, "head", 0.95, 0.02, "left")
        s2 = min(104, kit.fit(res, sub, wmax, "condb", 0.05))
        engrave(c, res, sub, tx, y + 230, s2, "condb", 0.85, 0.05, "left")

    def _prop(self, c, x, y, h1, h2):
        """things on the cotton between the stations: a low writing desk with an inkwell, a tied pair of ledgers, a brass
        tray with a lota, a brass cash box"""
        if h1 < 0.30:                                         # a low writing desk (dhalwan) with a brass inkwell and pen
            D = skia.Rect.MakeXYWH(x - 560, y - 380, 1120, 760)
            drop(c, D, 0.40, 60, 30)
            c.drawRRect(skia.RRect.MakeRectXY(D, 30, 30), paint(WOOD_DK, 1.0))
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(D.makeInset(40, 40), 20, 20), True)
            _tile(c, wood_tex(), D.makeInset(40, 40), 1400.0, skia.Paint(), tile_h=350.0)
            c.restore()
            c.drawLine(D.left() + 40, D.top() + 250, D.right() - 40, D.top() + 250, paint(WOOD_DK, 0.9, stroke=12))
            for (cx_, cy_) in ((D.left(), D.top()), (D.right(), D.top()), (D.left(), D.bottom()), (D.right(), D.bottom())):
                Q = skia.Rect.MakeXYWH(cx_ - 70, cy_ - 70, 140, 140)
                c.drawRect(Q, paint(BRASS, 0.95)); c.drawRect(Q, paint(BRASS_DK, 0.8, stroke=8))
            c.drawCircle(D.right() - 220, D.top() + 130, 80, paint(BRASS, 1.0)); c.drawCircle(D.right() - 220, D.top() + 130, 34, paint((20, 18, 30), 1.0))
            c.drawLine(D.left() + 160, D.top() + 120, D.left() + 620, D.top() + 160, paint((30, 26, 24), 1.0, stroke=22))
        elif h1 < 0.55:                                       # two tied ledgers
            for j, (dx, dy, rot) in enumerate(((-120, -60, -6.0), (90, 70, 4.0))):
                c.save(); c.translate(x + dx, y + dy); c.rotate(rot + 4 * h2)
                Lr = skia.Rect.MakeXYWH(-420, -300, 840, 600)
                drop(c, Lr, 0.35, 40, 20)
                c.drawRect(Lr, paint(_mix(MAROON, (150, 70, 60), 0.2 * j), 1.0))
                c.drawRect(skia.Rect.MakeLTRB(Lr.right() - 40, Lr.top() + 20, Lr.right(), Lr.bottom() - 20), paint(CARD, 0.9))
                c.drawLine(Lr.left(), 0, Lr.right(), 0, paint(COTTON_LT, 0.9, stroke=12))
                c.drawLine(0, Lr.top(), 0, Lr.bottom(), paint(COTTON_LT, 0.9, stroke=12))
                c.restore()
        elif h1 < 0.80:                                       # a brass tray with a lota and a tumbler
            c.drawCircle(x + 20, y + 30, 520, paint(SH, 0.35, blur=30))
            c.drawCircle(x, y, 520, paint(BRASS, 1.0)); c.drawCircle(x, y, 470, paint(BRASS_DK, 0.6, stroke=10))
            c.drawCircle(x, y, 520, _vgrad(x - 520, y - 520, x + 520, y + 520, [(255, 240, 200, 0.3), (0, 0, 0, 0.0), (60, 40, 10, 0.25)]))
            for (dx, dy, r) in ((-120, -40, 190), (190, 120, 120)):
                c.drawCircle(x + dx + 20, y + dy + 30, r, paint(SH, 0.35, blur=16))
                c.drawCircle(x + dx, y + dy, r, paint(BRASS_LT, 1.0)); c.drawCircle(x + dx, y + dy, r * 0.55, paint(BRASS_DK, 0.8))
                c.drawCircle(x + dx - r * 0.3, y + dy - r * 0.3, r * 0.18, paint((255, 250, 230), 0.6))
        else:                                                 # a brass-bound cash box (galla)
            Bx = skia.Rect.MakeXYWH(x - 520, y - 360, 1040, 720)
            drop(c, Bx, 0.40, 60, 30)
            c.drawRRect(skia.RRect.MakeRectXY(Bx, 24, 24), paint(WOOD, 1.0))
            c.drawRRect(skia.RRect.MakeRectXY(Bx, 24, 24), _vgrad(0, Bx.top(), 0, Bx.bottom(), [(255, 230, 190, 0.18), (0, 0, 0, 0.18)]))
            for xx in (Bx.left() + 90, Bx.right() - 90):
                c.drawRect(skia.Rect.MakeLTRB(xx - 40, Bx.top(), xx + 40, Bx.bottom()), paint(BRASS, 0.95))
            c.drawLine(Bx.left(), y - 60, Bx.right(), y - 60, paint(WOOD_DK, 0.9, stroke=10))
            c.drawCircle(x, y + 60, 70, paint(BRASS_LT, 1.0)); c.drawRect(skia.Rect.MakeXYWH(x - 12, y + 40, 24, 60), paint((30, 22, 16), 1.0))


def engrave(c, res, text, x, y, size, font="head", a=1.0, track=0.03, align="left", rgb=ENGRAVE):
    """type engraved into brass: a dark cut with a light lower lip"""
    draw_text(c, res, text, x + size * 0.025, y + size * 0.035, size, font, BRASS_LT, 0.65 * a, track, align)
    draw_text(c, res, text, x, y, size, font, rgb, a, track, align)


class JaaliLight(Item):
    """Warm light through a carved jaali window, lying across the cotton in long soft diagonal patches (world-fixed,
    drifting slowly as the afternoon passes): inside a patch the lattice bars throw soft shade and the star openings glow
    warm. Faint; over the board but under the objects (z = -80)."""
    z = -80

    def __init__(self, extent=EXTENT, strength=1.0, pitch=8800.0, width=2300.0, angle=-24.0, drift=0.8, t_in=-1.0):
        super().__init__(t_in, None, None, False)
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.strength, self.pitch, self.width, self.angle, self.drift = strength, pitch, width, angle, drift

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        v = res.view
        sc = abs(c.getTotalMatrix().getScaleX()) + abs(c.getTotalMatrix().getSkewX())
        if sc < 0.06:
            return
        off = t * self.drift
        c.save()
        c.clipRect(self.rect)
        cx, cy = (v.left() + v.right()) / 2, (v.top() + v.bottom()) / 2
        c.rotate(self.angle, cx, cy)
        diag = math.hypot(v.width(), v.height())
        x0 = math.floor((cx - diag) / self.pitch) * self.pitch + (off % self.pitch)
        shade = skia.Paint(AntiAlias=True); shade.setAlphaf(0.06 * self.strength)
        glow = skia.Paint(AntiAlias=True); glow.setBlendMode(skia.BlendMode.kPlus); glow.setAlphaf(0.045 * self.strength)
        x = x0 - self.pitch
        while x < cx + diag:
            band = skia.Rect.MakeLTRB(x, cy - diag, x + self.width, cy + diag)
            c.save(); c.clipRect(band, skia.ClipOp.kIntersect, True)
            _tile(c, jaali_tex(), band, 620.0, shade, off=(x, 0.0))
            _tile(c, jaali_tex(1), band, 620.0, glow, off=(x, 0.0))
            c.restore()
            x += self.pitch
        c.restore()


# ====================================================================== objects that move and change

class CoinRow(Item):
    """A RATE: coins (₹1 each, diameter D) lying in a wooden groove from x0 along +x. keys [(t, n)]: the count steps to
    n at t (n fractional: the last coin is cut); new coins drop in over `wave` s, left -> right. Before the first key
    (or with keys [(t_in, n)]) the row shows its first count at t_in. groove_n: the groove's length in coins.
    x_of(n) gives the x of the end of n coins. CoinRow(x0, y, D, keys, t_in, groove_n=None, wave=0.6)"""
    z = 30

    def __init__(self, x0, y, D, keys, t_in, groove_n=None, wave=0.6, t_out=None, z=None, sfx=True, ghost_n=0.0,
                 rgb=COIN, groove=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.D, self.keys, self.wave = x0, y, D, sorted(keys), wave
        self.groove_n = groove_n if groove_n is not None else max(n for _t, n in self.keys)
        self.ghost_n, self.rgb, self.groove = ghost_n, rgb, groove

    def x_of(self, n):
        return self.x0 + n * self.D

    def bounds(self, res):
        n = max(self.groove_n, self.ghost_n, max(n for _t, n in self.keys))
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - self.D * 2, self.x0 + n * self.D + 200, self.y + self.D * 2)

    def cues(self):
        out = []
        if self.sfx:
            for k, (t, n) in enumerate(self.keys):
                if t > 0.1 and (k == 0 or n > self.keys[k - 1][1]):
                    out.append(("ticks", t, 0.35, {}))
        return out

    def _count(self, t):
        """(old count, new count, wave progress) at t"""
        old, new, t0 = 0.0, 0.0, None
        for (tk, n) in self.keys:
            if t >= tk:
                old, new, t0 = new, n, tk
        if t0 is None:
            return 0.0, 0.0, 1.0
        return old, new, ramp(t, t0, self.wave)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        D, y = self.D, self.y
        if self.groove:
            G = skia.Rect.MakeLTRB(self.x0 - D * 0.22, y - D * 0.62, self.x0 + self.groove_n * D + D * 0.22, y + D * 0.62)
            c.drawRRect(skia.RRect.MakeRectXY(G.makeOffset(D * 0.1, D * 0.16), D * 0.3, D * 0.3), paint(SH, 0.25 * a, blur=D * 0.2))
            c.drawRRect(skia.RRect.MakeRectXY(G, D * 0.3, D * 0.3), paint(WOOD_DK, a))
            c.drawRRect(skia.RRect.MakeRectXY(G.makeInset(D * 0.08, D * 0.08), D * 0.25, D * 0.25), paint((40, 26, 16), a))
        for k in range(int(math.ceil(self.ghost_n))):
            draw_coin(c, self.x0 + (k + 0.5) * D, y, D * 0.46, a, ghost=True)
        old, new, u = self._count(t)
        if t < self.keys[0][0]:
            return
        n_show = new if u >= 1 else old + (new - old) * u if new > old else new
        full = int(math.floor(n_show + 1e-9))
        for k in range(full):
            pop = 1.0
            if new > old and old <= k < new:                 # a coin dropping in
                kk = (k - old) / max(1e-6, new - old)
                pop = ease_out_back(clamp((u - kk * 0.85) / 0.15))
                if pop <= 0:
                    continue
            r = D * 0.46 * (0.6 + 0.4 * pop)
            draw_coin(c, self.x0 + (k + 0.5) * D, y, r, a * clamp(pop * 1.5), self.rgb)
        frac = n_show - full
        if frac > 0.02:                                       # the cut last coin (paise)
            cx = self.x0 + (full + 0.5) * D
            c.save(); c.clipRect(skia.Rect.MakeLTRB(cx - D * 0.5, y - D, cx - D * 0.5 + frac * D, y + D))
            draw_coin(c, cx, y, D * 0.46, a, self.rgb)
            c.restore()
            xe = cx - D * 0.5 + frac * D
            c.drawLine(xe, y - D * 0.42, xe, y + D * 0.42, paint(COIN_DK, 0.8 * a, stroke=max(1.0, D * 0.05)))


class RateRule(Item):
    """A brass rule along a row of coins: ticks every `step` coins from x0 (major every `major` steps, labelled ₹N).
    RateRule(x0, y, D, n_max, t_in, step=10, label_size=70, prefix='₹', major=1)"""
    z = 29

    def __init__(self, x0, y, D, n_max, t_in, step=10, label_size=70, prefix="₹", major=1, t_out=None, z=None, h=None):
        super().__init__(t_in, t_out, z, False)
        self.x0, self.y, self.D, self.n_max, self.step, self.ls, self.prefix, self.major = x0, y, D, n_max, step, label_size, prefix, major
        self.h = h or max(46.0, label_size * 0.62)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - self.ls * 2, self.x0 + self.n_max * self.D + 300, self.y + self.h + 60)

    def texts_for_check(self, res, t=None):
        out = []
        k = 0
        while k * self.step <= self.n_max + 1e-6:
            if k % self.major == 0:
                out.append((f"{self.prefix}{k * self.step}", self.ls, "condb", (self.x0 + k * self.step * self.D, self.y - 24)))
            k += 1
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeLTRB(self.x0 - 30, self.y, self.x0 + self.n_max * self.D + 30, self.y + self.h)
        c.drawRect(R.makeOffset(10, 18), paint(SH, 0.25 * a, blur=10))
        c.drawRect(R, paint(BRASS, a))
        c.drawRect(R, _vgrad(0, R.top(), 0, R.bottom(), [(255, 240, 200, 0.35), (0, 0, 0, 0.0), (60, 40, 10, 0.25)], None, a))
        k = 0
        while k * self.step <= self.n_max + 1e-6:
            x = self.x0 + k * self.step * self.D
            major = k % self.major == 0
            c.drawLine(x, R.top(), x, R.top() + self.h * (0.8 if major else 0.45), paint(ENGRAVE, 0.85 * a, stroke=6 if major else 4))
            if major:
                draw_text(c, res, f"{self.prefix}{k * self.step}", x, self.y - 24, self.ls, "condb", FMUTE, a, 0.02, "center")
            k += 1


def draw_slip(c, R, a=1.0, lit=1.0, pin=True):
    """a cream paper slip on the cotton, a thin peacock double rule down the left, a brass pin at the top (rect R)"""
    drop(c, R, 0.26 * a, 26, 16)
    c.drawRect(R, paint(_mix((222, 214, 194), CARD, lit), a))
    c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 252, 240, 0.12), (60, 50, 30, 0.06)], None, a))
    for dx in (26, 40):
        c.drawLine(R.left() + dx, R.top() + 18, R.left() + dx, R.bottom() - 18, paint(_mix(GHOST, ACC_LT, lit), 0.75 * a, stroke=4))
    if pin:
        px, py = (R.left() + R.right()) / 2, R.top() + 6
        c.drawCircle(px + 8, py + 12, 26, paint(SH, 0.3 * a, blur=6))
        c.drawCircle(px, py, 26, paint(BRASS, a)); c.drawCircle(px - 7, py - 8, 10, paint(BRASS_LT, 0.9 * a))


class Slip(Item):
    """A cream paper slip pinned to the cotton, laid out pale from t_in and lit at lit_t: a title and sub lines (subs
    hidden until lit unless subs_early). (x, y) = the slip's LEFT-CENTRE.
    Slip(x, y, w, h, t_in, lit_t, title, subs=(), size=None, sub_size=None, title_font='condb', title_rgb=INK, rot=0)"""
    z = 40

    def __init__(self, x, y, w, h, t_in, lit_t, title, subs=(), size=None, sub_size=None, title_font="condb",
                 title_rgb=INK, rot=0.0, t_out=None, z=None, sfx=True, subs_early=False, title_early=True, align="left",
                 sub_rgb=MUTE, clip=True, title_lit=True, sub_fonts=None, sub_rgbs=None):
        super().__init__(t_in, t_out, z, sfx)
        self.title_lit = title_lit
        self.x, self.y, self.w, self.h, self.lit_t, self.title = x, y, w, h, lit_t, title
        self.subs, self.rot = list(subs), rot
        self.size = size or h * 0.30
        self.sub_size = sub_size or max(76, self.size * 0.62)
        self.title_font, self.title_rgb, self.subs_early, self.title_early = title_font, title_rgb, subs_early, title_early
        self.align, self.sub_rgb, self.clip = align, sub_rgb, clip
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
        draw_slip(c, R, a, 0.7 + 0.3 * v, self.clip)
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


class Ink(kit.Txt):
    """Type printed on the cotton (a faint block-print speckle). Before lit_t it shows as a faint ghost (laid out, not
    readable) when ghost=True, else hidden. Ink(text, x, y, size, t_in, lit_t=None, rgb=FINK, font='head', ghost=False,
    **Txt_kwargs). y is the baseline. Use ghost=True only for labels WITHOUT figures."""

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
        b = self.bounds(res)
        c.saveLayer(b, None)
        super().draw(c, res, t)
        p = skia.Paint(); p.setBlendMode(skia.BlendMode.kDstOut)
        _tile(c, print_tex(), b, max(260.0, self.size * 2.4), p, off=(self.x * 0.37, self.y * 0.23))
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


class WeekSlips(Item):
    """n week squares (fractional: the last is cut) on one scale: side s, gap g, cols per row, from the top-left (x0, y0).
    Ghost slots (dashed) from t_in; lit [(t, k0, k1)] lights squares k0..k1-1 in a quick wave. Each square is a small
    cream slip with a peacock top stripe (ONE SQUARE = ONE WEEK OF IMPORTS)."""
    z = 31

    def __init__(self, x0, y0, n, t_in, lit=(), s=96.0, g=16.0, cols=11, t_out=None, z=None, sfx=True, ghost=True, wave=0.6):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.n, self.lit, self.s, self.g, self.cols, self.ghost, self.wave = x0, y0, n, list(lit), s, g, cols, ghost, wave

    def xy(self, k):
        return self.x0 + (k % self.cols) * (self.s + self.g) + self.s / 2, self.y0 + (k // self.cols) * (self.s + self.g) + self.s / 2

    def span(self):
        rows = int(math.ceil(self.n / self.cols))
        return (self.x0, self.y0, self.x0 + min(self.n, self.cols) * (self.s + self.g) - self.g, self.y0 + rows * (self.s + self.g) - self.g)

    def bounds(self, res):
        l, t_, r, b = self.span()
        return skia.Rect.MakeLTRB(l - 100, t_ - 100, r + 100, b + 100)

    def cues(self):
        return [("tick", t, 0.25, {}) for (t, _a, _b) in self.lit if self.sfx and t > 0.1]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        s = self.s
        for k in range(int(math.ceil(self.n))):
            x, y = self.xy(k)
            frac = min(1.0, self.n - k)
            v = 0.0
            for (tl, k0, k1) in self.lit:
                if k0 <= k < k1:
                    v = max(v, ramp(t, tl + self.wave * (k - k0) / max(1, k1 - k0), 0.18))
            R = skia.Rect.MakeXYWH(x - s / 2, y - s / 2, s * frac, s)
            if v < 1 and self.ghost:
                gp = paint(COTTON_DK, 0.9 * a * (1 - v), stroke=5)
                gp.setPathEffect(skia.DashPathEffect.Make([16, 10], 0))
                c.drawRect(skia.Rect.MakeXYWH(x - s / 2, y - s / 2, s * frac, s), gp)
            if v > 0:
                c.drawRect(R.makeOffset(6, 10), paint(SH, 0.22 * a * v, blur=6))
                c.drawRect(R, paint(CARD, a * v))
                c.drawRect(skia.Rect.MakeXYWH(R.left(), R.top(), R.width(), s * 0.2), paint(ACC_LT, a * v))
                c.drawRect(R, paint(CARD_SH, 0.8 * a * v, stroke=3))


class GoldCrate(Item):
    """An open pine crate of generic gold bars lying in straw, seen from above. lit_t brightens the gold (a glint);
    leave_t slides it out along (dx, dy). GoldCrate(x, y, w, h, t_in, lit_t=None, bars=(3, 4))"""
    z = 33

    def __init__(self, x, y, w, h, t_in, lit_t=None, bars=(3, 4), leave_t=None, leave=(0.0, 0.0), t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.bars, self.leave_t, self.leave = x, y, w, h, lit_t, bars, leave_t, leave

    def bounds(self, res):
        dx, dy = self.leave
        return skia.Rect.MakeLTRB(self.x - self.w + min(0, dx), self.y - self.h + min(0, dy), self.x + self.w + max(0, dx), self.y + self.h + max(0, dy))

    def cues(self):
        return ([("shimmer", self.lit_t, 0.25, {})] if (self.sfx and self.lit_t) else []) + \
               ([("slide", self.leave_t, 0.4, {})] if (self.sfx and self.leave_t) else [])

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.leave_t, 1.0)) if self.leave_t else 0.0
        x, y = self.x + self.leave[0] * u, self.y + self.leave[1] * u
        v = ramp(t, self.lit_t, 0.4) if self.lit_t is not None else 1.0
        R = skia.Rect.MakeXYWH(x - self.w / 2, y - self.h / 2, self.w, self.h)
        drop(c, R, 0.40 * a, 50, 26)
        c.drawRect(R, paint(PINE, a))
        for i in range(5):
            c.drawLine(R.left(), R.top() + R.height() * (i + 0.5) / 5, R.right(), R.top() + R.height() * (i + 0.5) / 5, paint(PINE_DK, 0.35 * a, stroke=5))
        In = R.makeInset(60, 60)
        c.drawRect(In, paint((176, 146, 92), a))
        rng = np.random.default_rng(7)
        for _ in range(90):
            px, py = rng.uniform(In.left(), In.right()), rng.uniform(In.top(), In.bottom())
            ang = rng.uniform(0, math.pi)
            L_ = rng.uniform(40, 120)
            c.drawLine(px, py, px + math.cos(ang) * L_, py + math.sin(ang) * L_, paint((222, 196, 130), 0.7 * a, stroke=6))
        nx, ny = self.bars
        bw, bh = In.width() / nx * 0.78, In.height() / ny * 0.70
        gold = _mix((150, 128, 90), GOLD_BAR, v)
        for i in range(nx):
            for j in range(ny):
                cx = In.left() + (i + 0.5) * In.width() / nx
                cy = In.top() + (j + 0.5) * In.height() / ny
                B = skia.Rect.MakeXYWH(cx - bw / 2, cy - bh / 2, bw, bh)
                c.drawRect(B.makeOffset(8, 14), paint(SH, 0.35 * a, blur=8))
                c.drawRect(B, paint(_mix(gold, (120, 90, 30), 0.25), a))
                c.drawRect(B.makeInset(bw * 0.12, bh * 0.16), paint(_mix(gold, (255, 240, 180), 0.25), a))
        if self.lit_t is not None:
            g = ramp(t, self.lit_t, 0.9)
            if 0 < g < 1:
                xs = In.left() + In.width() * g
                p = paint((255, 250, 220), 0.5 * a * math.sin(math.pi * g)); p.setBlendMode(skia.BlendMode.kScreen)
                c.drawRect(skia.Rect.MakeLTRB(xs - 120, In.top(), xs + 120, In.bottom()), p)
        c.drawRect(R, paint(PINE_DK, 0.8 * a, stroke=10))


class Ledger(Item):
    """A maroon cloth-bound ledger (bahi) tied with white cotton string, seen from above, a cream tag on the string with a
    LETTER (an OPEN QUESTION): the letter is peacock once lit (lit_t). open_t (later stages: the question is answered):
    the string falls away and the cover swings open to the right, showing ruled pages. (x, y) = centre.
    Ledger(x, y, w, h, t_in, letter, lit_t=None, open_t=None, rot=0)"""
    z = 34

    def __init__(self, x, y, w, h, t_in, letter, lit_t=None, open_t=None, rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.letter, self.lit_t, self.open_t, self.rot = x, y, w, h, letter, lit_t, open_t, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w * 1.4, self.y - self.h, self.w * 2.8, self.h * 2)

    def cues(self):
        out = []
        if self.sfx and self.lit_t and self.lit_t > 0.1:
            out.append(("pop", self.lit_t, 0.3, {}))
        if self.sfx and self.open_t:
            out.append(("snip", self.open_t, 0.4, {})); out.append(("slide", self.open_t + 0.3, 0.35, {}))
        return out

    def texts_for_check(self, res, t=None):
        return [(self.letter, self.h * 0.20, "head", (self.x + self.w * 0.28, self.y + self.h * 0.31))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        w, h = self.w, self.h
        o = ease_in_out(ramp(t, self.open_t, 0.8)) if self.open_t else 0.0
        st = 1 - ramp(t, self.open_t, 0.3) if self.open_t else 1.0
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        drop(c, R, 0.38 * a, 40, 22)
        # pages (seen when open, and at the fore-edge)
        P = skia.Rect.MakeXYWH(-w / 2 + 14, -h / 2 + 14, w - 28, h - 28)
        c.drawRect(P, paint(PAPER, a))
        for i in range(1, 9):
            yy = P.top() + P.height() * i / 9
            c.drawLine(P.left() + 60, yy, P.right() - 40, yy, paint((170, 176, 190), 0.5 * a, stroke=4))
        c.drawLine(P.left() + 120, P.top() + 20, P.left() + 120, P.bottom() - 20, paint((200, 120, 110), 0.5 * a, stroke=4))
        # the cover (swings open to the right: its width shrinks to 0 then reappears beyond the spine as a back)
        cw = w * (1 - 2 * o) if o < 0.5 else w * (2 * o - 1)
        cx0 = -w / 2 if o < 0.5 else w / 2
        C = skia.Rect.MakeLTRB(min(cx0, cx0 + cw), -h / 2, max(cx0, cx0 + cw), h / 2) if o < 0.5 else skia.Rect.MakeLTRB(cx0, -h / 2, cx0 + cw, h / 2)
        if C.width() > 2:
            c.drawRect(C, paint(MAROON if o < 0.5 else MAROON_DK, a))
            c.drawRect(C, _vgrad(C.left(), C.top(), C.right(), C.bottom(), [(255, 210, 190, 0.16), (0, 0, 0, 0.0), (0, 0, 0, 0.2)], None, a))
            c.drawRect(C.makeInset(30, 30), paint((150, 70, 60), 0.6 * a, stroke=6))
        if o < 0.05:
            c.drawRect(skia.Rect.MakeLTRB(w / 2 - 34, -h / 2 + 16, w / 2 - 6, h / 2 - 16), paint(CARD, 0.95 * a))
        # the string: a cross tied in a bow, and the tag
        if st > 0:
            sp = paint(COTTON_LT, a * st, stroke=12)
            c.drawLine(-w / 2, 0, w / 2, 0, sp); c.drawLine(0, -h / 2, 0, h / 2, sp)
            for s_ in (-1, 1):
                c.drawOval(skia.Rect.MakeXYWH(s_ * 70 - 60, -38, 120, 76), paint(COTTON_LT, a * st, stroke=10))
            c.drawLine(10, 10, w * 0.22, h * 0.20, paint(COTTON_LT, a * st, stroke=8))
            T = skia.Rect.MakeXYWH(w * 0.14, h * 0.17, w * 0.28, h * 0.28)
            c.drawRect(T.makeOffset(8, 12), paint(SH, 0.3 * a * st, blur=8))
            c.drawRect(T, paint(CARD, a * st)); c.drawRect(T, paint(CARD_SH, a * st, stroke=5))
            c.drawCircle(T.left() + 30, T.top() + 30, 12, paint(SH, 0.5 * a * st))
            v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
            draw_text(c, res, self.letter, T.centerX(), T.top() + T.height() * 0.74, h * 0.20, "head",
                      _mix((170, 160, 140), ACC, v), a * st, 0.0, "center")
        c.restore()


class Weight(Item):
    """A generic brass weight seen from above: a round body with a knob, an engraved symbol (or blank).
    Weight(x, y, r, t_in, sym='£', lit_t=None)"""
    z = 35

    def __init__(self, x, y, r, t_in, sym="", lit_t=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.sym, self.lit_t = x, y, r, sym, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 2, self.y - self.r * 2, self.r * 4, self.r * 4)

    def texts_for_check(self, res, t=None):
        return [(self.sym, self.r * 0.9, "fig", (self.x, self.y + self.r * 0.32))] if self.sym else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + r * 0.12, y + r * 0.2, r, paint(SH, 0.35 * a, blur=r * 0.15))
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeRadial(skia.Point(x - r * 0.4, y - r * 0.45), r * 1.7,
                                                   [color(BRASS_LT, a), color(BRASS, a), color(BRASS_DK, a)], [0.0, 0.5, 1.0]))
        c.drawCircle(x, y, r, p)
        c.drawCircle(x, y, r * 0.86, paint(BRASS_DK, 0.6 * a, stroke=max(2.0, r * 0.05)))
        if self.sym:
            v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
            draw_text(c, res, self.sym, x + r * 0.02, y + r * 0.35, r * 0.9, "fig", BRASS_LT, 0.6 * a, 0.0, "center")
            draw_text(c, res, self.sym, x, y + r * 0.32, r * 0.9, "fig", _mix(ENGRAVE, ACC_DK, 0.0), a * (0.6 + 0.4 * v), 0.0, "center")
        else:
            c.drawCircle(x, y, r * 0.30, paint(BRASS_DK, 0.7 * a)); c.drawCircle(x - r * 0.08, y - r * 0.1, r * 0.12, paint(BRASS_LT, 0.8 * a))


class Basket(Item):
    """A woven cane basket (oval, seen from above) holding n blank brass weights (a basket of currencies)."""
    z = 34

    def __init__(self, x, y, w, h, t_in, n=5, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.n = x, y, w, h, n

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        O = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        c.drawOval(O.makeOffset(30, 50), paint(SH, 0.35 * a, blur=30))
        c.drawOval(O, paint(CANE, a))
        c.save(); c.clipPath(skia.Path().addOval(O), skia.ClipOp.kIntersect, True)
        step = 46.0
        k = 0
        xx = O.left()
        while xx < O.right():
            for j in range(int(h / step) + 2):
                yy = O.top() + j * step + (step / 2 if k % 2 else 0)
                c.drawRoundRect(skia.Rect.MakeXYWH(xx + 4, yy + 4, step - 8, step * 0.55), 10, 10, paint((150, 116, 64), 0.45 * a))
            xx += step; k += 1
        c.restore()
        c.drawOval(O, paint((140, 104, 56), a, stroke=26))
        In = O.makeInset(w * 0.12, h * 0.14)
        c.drawOval(In, paint((120, 88, 46), 0.55 * a))
        rng = np.random.default_rng(3)
        pts = [(x - w * 0.22, y - h * 0.08), (x + w * 0.02, y - h * 0.16), (x + w * 0.24, y - h * 0.04), (x - w * 0.08, y + h * 0.16),
               (x + w * 0.16, y + h * 0.18), (x - w * 0.28, y + h * 0.14)][:self.n]
        for i, (px, py) in enumerate(pts):
            r = min(w, h) * (0.11 + 0.03 * rng.uniform())
            c.drawCircle(px + r * 0.12, py + r * 0.2, r, paint(SH, 0.35 * a, blur=r * 0.15))
            c.drawCircle(px, py, r, paint(BRASS, a)); c.drawCircle(px, py, r * 0.84, paint(BRASS_DK, 0.6 * a, stroke=6))
            c.drawCircle(px, py, r * 0.3, paint(BRASS_DK, 0.7 * a)); c.drawCircle(px - r * 0.3, py - r * 0.35, r * 0.18, paint(BRASS_LT, 0.8 * a))


class Thread(Item):
    """A white cotton thread from a to b with a gentle sag (positive = down). tight_t: it pulls taut and trembles;
    snap_t: it breaks in the middle and the two ends recoil towards a and b (a "snip", a small shake).
    Thread(a, b, t_in, sag=120, tight_t=None, snap_t=None, width=10)"""
    z = 36

    def __init__(self, a, b, t_in, sag=120.0, tight_t=None, snap_t=None, width=10.0, t_out=None, z=None, sfx=True, draw_on=0.5):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.sag, self.tight_t, self.snap_t, self.wd, self.draw_on = a, b, sag, tight_t, snap_t, width, draw_on

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.a, self.b
        return skia.Rect.MakeLTRB(min(x0, x1) - 300, min(y0, y1) - 300, max(x0, x1) + 300, max(y0, y1) + abs(self.sag) + 400)

    def cues(self):
        return [("snip", self.snap_t, 0.6, {})] if (self.sfx and self.snap_t) else []

    def shakes(self):
        return [(self.snap_t + 0.02, 4, 0.22)] if self.snap_t else []

    def _pt(self, u, sag, wob):
        (x0, y0), (x1, y1) = self.a, self.b
        return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + sag * 4 * u * (1 - u) + wob * math.sin(u * math.pi)

    def draw(self, c, res, t):
        al = self.fade(t) * ramp(t, self.t_in, 0.2)
        if al <= 0:
            return
        d = ease_out_cubic(ramp(t, self.t_in, self.draw_on))
        k = ramp(t, self.tight_t, 0.8) if self.tight_t is not None else 0.0
        sag = self.sag * (1 - 0.92 * k)
        wob = 0.0
        if self.tight_t is not None and t > self.tight_t:
            wob = 10 * k * math.sin((t - self.tight_t) * 38.0)
        p = paint(COTTON_LT, al, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap)
        sp = paint(SH, 0.35 * al, stroke=self.wd, blur=4); sp.setStrokeCap(skia.Paint.kRound_Cap)
        n = 40
        if self.snap_t is None or t < self.snap_t:
            pts = [self._pt(i / n, sag, wob) for i in range(int(n * d) + 1)]
            if len(pts) > 1:
                for (pp, off) in ((sp, (8, 14)), (p, (0, 0))):
                    path = skia.Path(); path.moveTo(pts[0][0] + off[0], pts[0][1] + off[1])
                    for (x, y) in pts[1:]:
                        path.lineTo(x + off[0], y + off[1])
                    c.drawPath(path, pp)
            return
        r = ease_out_cubic(ramp(t, self.snap_t, 0.5))
        for (u0, u1, end) in ((0.0, 0.5, 0), (0.5, 1.0, 1)):
            pts = []
            for i in range(n // 2 + 1):
                u = u0 + (u1 - u0) * i / (n // 2)
                # each half shrinks towards its anchor and droops
                anchor = 0.0 if end == 0 else 1.0
                uu = anchor + (u - anchor) * (1 - 0.65 * r)
                x, y = self._pt(uu, self.sag * (0.3 + 0.9 * r), 0.0)
                pts.append((x, y + 80 * r * abs(u - anchor) * 2))
            for (pp, off) in ((sp, (8, 14)), (p, (0, 0))):
                path = skia.Path(); path.moveTo(pts[0][0] + off[0], pts[0][1] + off[1])
                for (x, y) in pts[1:]:
                    path.lineTo(x + off[0], y + off[1])
                c.drawPath(path, pp)


class BrassBar(Item):
    """A brass bar from x0 (height h) whose length steps at keys [(t, length)] (a short slide between lengths; the
    label is a separate item, so no number is ever shown in between). Optional dashed outline of `ghost_len`."""
    z = 30

    def __init__(self, x0, y, h, keys, t_in, slide=0.5, ghost_len=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.h, self.keys, self.slide, self.ghost_len = x0, y, h, sorted(keys), slide, ghost_len

    def bounds(self, res):
        L_ = max([l for _t, l in self.keys] + [self.ghost_len or 0])
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - self.h, self.x0 + L_ + 100, self.y + self.h)

    def cues(self):
        return [("slide", t, 0.35, {}) for k, (t, _l) in enumerate(self.keys) if self.sfx and k > 0]

    def length(self, t):
        L_ = self.keys[0][1]
        for k in range(1, len(self.keys)):
            tk, lk = self.keys[k]
            if t >= tk:
                L_ = self.keys[k - 1][1] + (lk - self.keys[k - 1][1]) * ease_in_out(ramp(t, tk, self.slide))
        return L_

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0 or t < self.keys[0][0]:
            return
        h = self.h
        if self.ghost_len:
            gp = paint(COTTON_DK, a, stroke=6); gp.setPathEffect(skia.DashPathEffect.Make([24, 14], 0))
            c.drawRect(skia.Rect.MakeXYWH(self.x0, self.y - h / 2, self.ghost_len, h), gp)
        L_ = self.length(t)
        R = skia.Rect.MakeXYWH(self.x0, self.y - h / 2, L_, h)
        c.drawRect(R.makeOffset(14, 24), paint(SH, 0.3 * a, blur=12))
        c.drawRect(R, paint(BRASS, a))
        c.drawRect(R, _vgrad(0, R.top(), 0, R.bottom(), [(255, 240, 200, 0.4), (0, 0, 0, 0.0), (60, 40, 10, 0.3)], None, a))
        c.drawRect(R, paint(BRASS_DK, 0.8 * a, stroke=6))


class TokenGrid(Item):
    """Brass tokens ($1 billion each, side s, gap g) in a grid of `cols` from the top-left (x0, y0); n fractional (the last
    token is cut). lit [(t, k0, k1)] lights tokens k0..k1-1 in a wave; unlit tokens are ghosts (or hidden: ghost=False)."""
    z = 31

    def __init__(self, x0, y0, n, t_in, lit=(), s=40.0, g=8.0, cols=25, t_out=None, z=None, sfx=True, ghost=True, wave=0.8):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.n, self.lit, self.s, self.g, self.cols, self.ghost, self.wave = x0, y0, n, list(lit), s, g, cols, ghost, wave

    def xy(self, k):
        return self.x0 + (k % self.cols) * (self.s + self.g) + self.s / 2, self.y0 + (k // self.cols) * (self.s + self.g) + self.s / 2

    def span(self):
        rows = int(math.ceil(self.n / self.cols))
        return (self.x0, self.y0, self.x0 + min(self.n, self.cols) * (self.s + self.g) - self.g, self.y0 + rows * (self.s + self.g) - self.g)

    def bounds(self, res):
        l, t_, r, b = self.span()
        return skia.Rect.MakeLTRB(l - 100, t_ - 100, r + 100, b + 100)

    def cues(self):
        return [("ticks", t, 0.3, {}) for (t, _a, _b) in self.lit if self.sfx and t > 0.1]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for k in range(int(math.ceil(self.n))):
            x, y = self.xy(k)
            frac = min(1.0, self.n - k)
            v = 0.0
            for (tl, k0, k1) in self.lit:
                if k0 <= k < k1:
                    v = max(v, ramp(t, tl + self.wave * (k - k0) / max(1, k1 - k0), 0.15))
            if v <= 0 and not self.ghost:
                continue
            if frac < 1:
                c.save(); c.clipRect(skia.Rect.MakeXYWH(x - self.s / 2, y - self.s, self.s * frac, self.s * 2))
            draw_token(c, x, y, self.s, a, v)
            if frac < 1:
                c.restore()


# ===================================================================== tags and typed sheets (from L038, recoloured)

class Tag(Item):
    """A manila tag on a string (a key tag, a price tag): rows [(text, size, font, rgb)], hung from (hx, hy) by a string
    to the tag's eyelet; it swings a little after t_in. Rows after the first are hidden until lit_t (if given).
    Tag(hx, hy, w, h, t_in, rows, lit_t=None, rot=-6, drop_len=160)"""
    z = 42

    def __init__(self, hx, hy, w, h, t_in, rows, lit_t=None, rot=-6.0, drop_len=160.0, t_out=None, z=None, sfx=True,
                 rows_lit=None):
        super().__init__(t_in, t_out, z, sfx)
        self.hx, self.hy, self.w, self.h, self.rows, self.lit_t, self.rot, self.dl = hx, hy, w, h, list(rows), lit_t, rot, drop_len
        self.rows_lit = rows_lit or [None] + [lit_t] * (len(self.rows) - 1)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.hx - self.w * 1.2, self.hy - 200, self.w * 2.4, self.h + self.dl + 600)

    def cues(self):
        return [("pop", self.lit_t, 0.3, {})] if (self.sfx and self.lit_t is not None and self.lit_t > 0.1) else []

    def _ang(self, t):
        u = t - self.t_in
        sw = 3.0 * math.exp(-max(0.0, u) * 0.9) * math.sin(max(0.0, u) * 4.2)
        if self.lit_t is not None and t > self.lit_t:
            u2 = t - self.lit_t
            sw += 2.5 * math.exp(-u2 * 1.2) * math.sin(u2 * 5.0)
        return self.rot + sw

    def _layout(self, res):
        pad = 50.0
        ss = [min(sz, kit.fit(res, s, self.w - 2 * pad - 60, f, 0.03)) for (s, sz, f, _r) in self.rows]
        tot = sum(s * 1.25 for s in ss)
        y = self.dl + 140 + (self.h - 140 - tot) / 2
        ys = []
        for s in ss:
            y += s * 1.0
            ys.append(y)
            y += s * 0.25
        return ss, ys

    def texts_for_check(self, res, t=None):
        ss, ys = self._layout(res)
        out = []
        th = math.radians(self.rot)
        for (row, sz, yb) in zip(self.rows, ss, ys):
            dx, dy = 0.0, yb
            out.append((row[0], sz, row[2], (self.hx + dx * math.cos(th) - dy * math.sin(th), self.hy + dx * math.sin(th) + dy * math.cos(th))))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.hx, self.hy); c.rotate(self._ang(t))
        c.drawLine(0, 0, 0, self.dl + 60, paint((90, 74, 50), a, stroke=8))
        c.drawCircle(0, 0, 22, paint(STEEL_DK, a))
        P = skia.Path()
        w, h, top = self.w, self.h, self.dl
        P.moveTo(-w / 2 + 90, top); P.lineTo(w / 2 - 90, top); P.lineTo(w / 2, top + 110); P.lineTo(w / 2, top + h)
        P.lineTo(-w / 2, top + h); P.lineTo(-w / 2, top + 110); P.close()
        sh = skia.Path(P); sh.offset(30 * SH_DX, 40 * SH_DY)
        c.drawPath(sh, paint(SH, 0.30 * a, blur=16))
        c.drawPath(P, paint(CARD, a))
        c.drawPath(P, paint(CARD_SH, a, stroke=6))
        c.drawCircle(0, top + 80, 30, paint((246, 240, 224), a)); c.drawCircle(0, top + 80, 30, paint(CARD_SH, a, stroke=8))
        c.drawCircle(0, top + 80, 14, paint(SH, 0.5 * a))
        ss, ys = self._layout(res)
        for k, ((s, _sz, f, rgb), sz, yb) in enumerate(zip(self.rows, ss, ys)):
            lt = self.rows_lit[k] if k < len(self.rows_lit) else None
            v = 1.0 if lt is None else ramp(t, lt, 0.3)
            if v > 0:
                draw_text(c, res, s, 0, yb, sz, f, rgb, a * v, 0.03, "center")
        c.restore()




class RecSheet(Item):
    """A typed RECREATION sheet (Martel) quoting only real words: a header, the lines, a footer; hi = [(line index,
    t)] lays a pale firebrick marker band under a line at t. (x, y) = centre. RecSheet(x, y, w, h, t_in, lines, header='',
    footer=RECREATION, size=72, hi=())"""
    z = 39

    def __init__(self, x, y, w, h, t_in, lines, header="", footer="RECREATION", size=72, hi=(), rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.header, self.footer = x, y, w, h, list(lines), header, footer
        self.size, self.hi, self.rot = size, list(hi), rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pencil", t, 0.3, {}) for (_i, t) in self.hi if self.sfx and t > 0.1]

    def _rows(self):
        top = self.y - self.h / 2
        y = top + 150 + (self.size * 1.4 if self.header else 0)
        out = []
        for s in self.lines:
            y += self.size * 1.45
            out.append((s, y))
        return out

    def texts_for_check(self, res, t=None):
        out = []
        top = self.y - self.h / 2
        if self.header:
            out.append((self.header, 76, "serifb", (self.x, top + 170)))
        for s, y in self._rows():
            out.append((s, self.size, "serif", (self.x, y)))
        if self.footer:
            out.append((self.footer, 76, "condb", (self.x, self.y + self.h / 2 - 70)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.30 * a, 36, 20)
        c.drawRect(R, paint(PAPER, a))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.1), (80, 70, 50, 0.06)], None, a))
        top = R.top()
        if self.header:
            draw_text(c, res, self.header, self.x, top + 170, 76, "serifb", INK, a, 0.02, "center")
        for k, (s, y) in enumerate(self._rows()):
            for (hi_i, hi_t) in self.hi:
                if hi_i == k:
                    u = ease_out_cubic(ramp(t, hi_t, 0.5))
                    if u > 0:
                        w = kit.text_width(res, s, self.size, "serif", 0.0)
                        c.drawRect(skia.Rect.MakeLTRB(self.x - w / 2 - 20, y - self.size * 0.85, self.x - w / 2 - 20 + (w + 40) * u, y + self.size * 0.25),
                                   paint(HILITE, 0.9 * a))
            draw_text(c, res, s, self.x, y, self.size, "serif", INK, a, 0.0, "center")
        if self.footer:
            draw_text(c, res, self.footer, self.x, R.bottom() - 70, 76, "condb", ACC_DK, a, 0.08, "center")
        c.restore()




# ===================================================================== generic marks (from L038 / L037, recoloured)

# ===================================================================== generic marks (from L037, recoloured)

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
    """A firebrick pulse from a point (something lands): two expanding rings. Ping(x, y, t_in, r=260, rings=2)"""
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
    """A plate is struck: a soft flash over it, a firebrick frame that grows and fades, a small shake (sound "stamp")."""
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


class PayoffPlate(Item):
    """The chapter's payoff ENGRAVED into its U plaque at t_in (left -> right, line by line): a kicker, the line, and
    the accent line in peacock enamel. PayoffPlate(x, y, t_in, kicker, line, accent)"""
    z = 64

    def __init__(self, x, y, t_in, kicker="", line="", accent="", t_out=None, sfx=True, dur=0.55):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.kicker, self.line, self.accent, self.dur = x, y - 80, kicker, line, accent, dur
        self.w = PLATE_W - 500

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - PLATE_W, self.y - PLATE_H, PLATE_W * 2, PLATE_H * 2)

    def cues(self):
        return [("stamp", self.t_in, 0.5, {})] if self.sfx else []

    def _sizes(self, res):
        return (min(110, kit.fit(res, self.kicker or " ", self.w, "condb", 0.10)), min(180, kit.fit(res, self.line, self.w, "head", 0.03)),
                min(230, kit.fit(res, self.accent or " ", self.w, "fig", 0.02)))

    def texts_for_check(self, res, t=None):
        s0, s1, s2 = self._sizes(res)
        return [(self.kicker, s0, "condb", (self.x, self.y - 360)), (self.line, s1, "head", (self.x, self.y + 30)),
                (self.accent, s2, "fig", (self.x, self.y + 400))]

    def draw(self, c, res, t):
        f = self.fade(t)
        if f <= 0 or t < self.t_in:
            return
        s0, s1, s2 = self._sizes(res)
        rows = [(self.kicker, s0, "condb", ENGRAVE, self.y - 360, 0.10, 0.0),
                (self.line, s1, "head", ENGRAVE, self.y + 30, 0.03, 0.12),
                (self.accent, s2, "fig", ACC_DK, self.y + 400, 0.02, 0.30)]
        for (txt, sz, font, rgb, yb, tr, dly) in rows:
            u = ease_in_out(ramp(t, self.t_in + dly, self.dur))
            if u <= 0 or not txt:
                continue
            w = kit.text_width(res, txt, sz, font, tr)
            x0 = self.x - w / 2
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - 40, yb - sz * 1.2, x0 - 40 + (w + 80) * u, yb + sz * 0.4))
            engrave(c, res, txt, self.x, yb, sz, font, f, tr, "center", rgb=rgb)
            c.restore()


class NumeralLit(Item):
    """A J panel's numeral is re-painted ACCBRICK as its chapter starts (a small flash, a ring). (x, y) = the plate's centre."""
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
    """The honesty line fixed in the FRAME (not the world): one line at the top right, 3.3-5.3 % from the top, 20 px caps
    at 1080p, dark ink on a pale strip. World content stays below 7 % from the top, so they never meet. Not in the checks.
    Stage 1 does not use it (chapter I has no market figures); stage 4 decides for VI and the finale."""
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


# ===================================================================== stage 2 (chapters II-III): new items
# TokenPile, TokenFlight, QuoteSheet, OilDrum, DashBox, CrateBack, Dockets, ThreadLine, LooseThread, BasketRow
# (+ draw_basket, draw_token_rgb). All world px, t_in / t_out, bounds(); texts_for_check where they carry type.

def draw_token_rgb(c, x, y, s, a=1.0, rgb=BRASS, frac=1.0, scale=1.0):
    """a brass token ($1 billion) of side s, in any metal colour; frac < 1 cuts it (the part on the LEFT stays)"""
    if a <= 0 or frac <= 0:
        return
    s2 = s * scale
    R = skia.Rect.MakeXYWH(x - s2 / 2, y - s2 / 2, s2, s2)
    if frac < 1:
        c.save(); c.clipRect(skia.Rect.MakeLTRB(R.left() - 2, R.top() - s2, R.left() + s2 * frac, R.bottom() + s2))
    c.drawRect(R.makeOffset(s2 * 0.08, s2 * 0.12), paint(SH, 0.25 * a))
    c.drawRRect(skia.RRect.MakeRectXY(R, s2 * 0.12, s2 * 0.12), paint(rgb, a))
    c.drawRRect(skia.RRect.MakeRectXY(R.makeInset(s2 * 0.14, s2 * 0.14), s2 * 0.08, s2 * 0.08), paint(_mix(rgb, (255, 236, 170), 0.45), 0.7 * a))
    c.drawRRect(skia.RRect.MakeRectXY(R, s2 * 0.12, s2 * 0.12), paint(_mix(rgb, (90, 60, 20), 0.5), 0.6 * a, stroke=max(1.0, s2 * 0.05)))
    if frac < 1:
        c.restore()
        xe = R.left() + s2 * frac
        c.drawLine(xe, R.top() + 2, xe, R.bottom() - 2, paint(BRASS_DK, 0.9 * a, stroke=max(1.0, s2 * 0.06)))


class TokenPile(Item):
    """Brass tokens ($1 billion each) in a grid from (x0, y0): keys [(t, n)] set the count (n fractional: the last token is
    cut). A rise: new tokens pop in over `wave` s; a fall: the tokens beyond the new count slide away along `out` and fade
    (ghost_lost leaves a dashed outline where each stood). order 'row' fills rows of n_per (left -> right, then down; up=True
    stacks rows upward from y0); 'col' fills columns of n_per (top -> bottom, then right). segs [(n_end, rgb)] colour the
    tokens below n_end (e.g. gold after petroleum). The figure is a separate item (it lands at once)."""
    z = 31

    def __init__(self, x0, y0, keys, t_in, s=40.0, g=8.0, n_per=25, order="row", wave=0.6, out=(-700.0, 0.0), out_dur=0.8,
                 ghost_lost=False, segs=None, up=False, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.keys, self.s, self.g, self.n_per, self.order = x0, y0, sorted(keys), s, g, n_per, order
        self.wave, self.out, self.out_dur, self.ghost_lost, self.segs, self.up = wave, out, out_dur, ghost_lost, segs or [], up
        self.nmax = max(n for _t, n in self.keys)

    def xy(self, k):
        p = self.s + self.g
        if self.order == "row":
            col, row = k % self.n_per, k // self.n_per
        else:
            row, col = k % self.n_per, k // self.n_per
        y = self.y0 - row * p - self.s / 2 if self.up else self.y0 + row * p + self.s / 2
        return self.x0 + col * p + self.s / 2, y

    def span(self, n=None):
        """(left, top, right, bottom) of n tokens (default: the largest count)"""
        n = self.nmax if n is None else n
        k = max(0, int(math.ceil(n)) - 1)
        p = self.s + self.g
        if self.order == "row":
            cols, rows = min(int(math.ceil(n)), self.n_per), k // self.n_per + 1
        else:
            rows, cols = min(int(math.ceil(n)), self.n_per), k // self.n_per + 1
        if self.up:
            return self.x0, self.y0 - rows * p + self.g, self.x0 + cols * p - self.g, self.y0
        return self.x0, self.y0, self.x0 + cols * p - self.g, self.y0 + rows * p - self.g

    def bounds(self, res):
        l, t_, r, b = self.span()
        dx, dy = self.out
        return skia.Rect.MakeLTRB(l + min(0, dx) - 100, t_ + min(0, dy) - 100, r + max(0, dx) + 100, b + max(0, dy) + 100)

    def cues(self):
        out, prev = [], 0.0
        for (t, n) in self.keys:
            if self.sfx and t > 0.1 and n != prev:
                out.append(("ticks" if n > prev else "slide", t, 0.3, {}))
            prev = n
        return out

    def _rgb(self, k):
        for n_end, rgb in self.segs:
            if k < n_end - 1e-9:
                return rgb
        return BRASS

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        idx = -1
        for i, (tk, _n) in enumerate(self.keys):
            if t >= tk:
                idx = i
        if idx < 0:
            return
        tk, ncur = self.keys[idx]
        nprev = self.keys[idx - 1][1] if idx > 0 else 0.0
        fill = lambda n, k: clamp(n - k)
        s = self.s
        for k in range(int(math.ceil(self.nmax))):
            x, y = self.xy(k)
            fc, fp = fill(ncur, k), fill(nprev, k)
            was = any(fill(n, k) > 0 for (_t, n) in self.keys[:idx + 1])
            if fc > 0 and fp <= 0:                                   # pops in with this key
                lo, hi = math.floor(nprev), max(math.ceil(ncur), math.floor(nprev) + 1)
                kk = (k - lo) / max(1, hi - lo - 1)
                u = ramp(t, tk + self.wave * kk, 0.18)
                if u > 0:
                    draw_token_rgb(c, x, y, s, a * clamp(u * 2), self._rgb(k), fc, 0.6 + 0.4 * ease_out_back(u))
            elif fc <= 0 and fp > 0:                                 # slides away with this key (the last ones first)
                hi, lo = math.ceil(nprev), math.ceil(ncur)
                kk = (hi - 1 - k) / max(1, hi - lo - 1)
                u = ease_in_out(ramp(t, tk + self.wave * kk, self.out_dur))
                if self.ghost_lost:
                    self._ghost(c, x, y, s, a * min(1.0, u * 3), fp)
                if u < 1:
                    draw_token_rgb(c, x + self.out[0] * u, y + self.out[1] * u, s, a * (1 - u), self._rgb(k), fp)
            elif fc > 0:
                draw_token_rgb(c, x, y, s, a, self._rgb(k), fc)
                if self.ghost_lost and fc < 1:
                    self._ghost(c, x, y, s, a, 1.0, x0=x - s / 2 + s * fc)
            elif self.ghost_lost and was:
                self._ghost(c, x, y, s, a, max(fill(n, k) for (_t, n) in self.keys[:idx + 1]))

    def _ghost(self, c, x, y, s, a, frac, x0=None):
        if a <= 0:
            return
        l = x - s / 2 if x0 is None else x0
        r = x - s / 2 + s * frac if x0 is None else x + s / 2
        gp = paint(COTTON_DK, 0.95 * a, stroke=max(2.0, s * 0.07))
        gp.setPathEffect(skia.DashPathEffect.Make([max(4.0, s * 0.18), max(3.0, s * 0.12)], 0))
        c.drawRect(skia.Rect.MakeLTRB(l, y - s / 2, r, y + s / 2), gp)


class TokenFlight(Item):
    """n brass tokens ($1 billion each; fractional: the last is cut) appear in a grid at src (top-left) at t_in and fly to
    a grid at dst (top-left) from t_go, one after another over `stagger` s, each along a low arc (arc < 0 lifts it); they
    stay at dst. TokenFlight(src, dst, n, t_in, t_go, s=50, g=8, n_per=7, dur=0.9, stagger=0.6, arc=-220)"""
    z = 46

    def __init__(self, src, dst, n, t_in, t_go, s=50.0, g=8.0, n_per=7, dur=0.9, stagger=0.6, arc=-220.0, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.src, self.dst, self.n, self.t_go, self.s, self.g, self.n_per = src, dst, n, t_go, s, g, n_per
        self.dur, self.stagger, self.arc = dur, stagger, arc

    def _xy(self, base, k):
        p = self.s + self.g
        return base[0] + (k % self.n_per) * p + self.s / 2, base[1] + (k // self.n_per) * p + self.s / 2

    def dst_span(self):
        rows = int(math.ceil(self.n / self.n_per))
        p = self.s + self.g
        return self.dst[0], self.dst[1], self.dst[0] + min(self.n, self.n_per) * p - self.g, self.dst[1] + rows * p - self.g

    def bounds(self, res):
        rows = int(math.ceil(self.n / self.n_per)) + 1
        p = self.s + self.g
        xs = [self.src[0], self.dst[0], self.src[0] + self.n_per * p, self.dst[0] + self.n_per * p]
        ys = [self.src[1], self.dst[1], self.src[1] + rows * p, self.dst[1] + rows * p]
        return skia.Rect.MakeLTRB(min(xs) - 200, min(ys) + min(0, self.arc) - 200, max(xs) + 200, max(ys) + max(0, self.arc) + 200)

    def cues(self):
        return [("whoosh", self.t_go, 0.35, {}), ("ticks", self.t_go + self.dur, 0.25, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        N = int(math.ceil(self.n))
        for k in range(N):
            frac = min(1.0, self.n - k)
            u = ease_in_out(ramp(t, self.t_go + self.stagger * k / max(1, N - 1), self.dur))
            (x0, y0), (x1, y1) = self._xy(self.src, k), self._xy(self.dst, k)
            x = x0 + (x1 - x0) * u
            y = y0 + (y1 - y0) * u + self.arc * math.sin(math.pi * u)
            sc = 1.0 + 0.25 * math.sin(math.pi * u)
            draw_token_rgb(c, x, y, self.s, a, BRASS, frac, sc)


class QuoteSheet(Item):
    """A typed RECREATION sheet (Martel) quoting only real words: header and sub from t_in, the quote's lines shown as grey
    rows until they are TYPED from type_t (one after another over type_dur), pale peacock marker bands under lines at hi
    [(line, t)], the footer (RECREATION) from t_in. (x, y) = centre. QuoteSheet(x, y, w, h, t_in, lines, type_t,
    type_dur=1.6, header='', sub='', footer='RECREATION', size=72, hi=())"""
    z = 39

    def __init__(self, x, y, w, h, t_in, lines, type_t, type_dur=1.6, header="", sub="", footer="RECREATION", size=72,
                 hi=(), rot=0.0, gap=1.45, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.type_t, self.type_dur = x, y, w, h, list(lines), type_t, type_dur
        self.header, self.sub, self.footer, self.size, self.hi, self.rot, self.gap = header, sub, footer, size, list(hi), rot, gap

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        out = [("pencil", t, 0.3, {}) for (_i, t) in self.hi if self.sfx and t > 0.1]
        if self.sfx and self.type_t > 0.1:
            out.append(("pencil", self.type_t, 0.18, {"dur": self.type_dur}))
        return out

    def _rows(self):
        top = self.y - self.h / 2
        y = top + 120 + (96 if self.header else 0) + (84 if self.sub else 0) + self.size * 0.2
        out = []
        for s in self.lines:
            y += self.size * self.gap
            out.append((s, y))
        return out

    def _sizes(self, res):
        ws = self.w - 140
        return (min(78, kit.fit(res, self.header or " ", ws, "serifb", 0.02)), min(70, kit.fit(res, self.sub or " ", ws, "condb", 0.06)),
                [min(self.size, kit.fit(res, s, ws, "serif", 0.0)) for s in self.lines])

    def _typed(self, t):
        """characters shown per line at t"""
        tot = sum(len(s) for s in self.lines)
        n = tot * ramp(t, self.type_t, self.type_dur)
        out = []
        for s in self.lines:
            out.append(int(clamp(n, 0, len(s))))
            n -= len(s)
        return out

    def texts_for_check(self, res, t=None):
        hs, ss, ls = self._sizes(res)
        top = self.y - self.h / 2
        out = []
        if self.header:
            out.append((self.header, hs, "serifb", (self.x, top + 140)))
        if self.sub:
            out.append((self.sub, ss, "condb", (self.x, top + 140 + 84)))
        typed = self._typed(t if t is not None else 1e9)
        for (s, y), sz, n in zip(self._rows(), ls, typed):
            if n > 0:
                out.append((s, sz, "serif", (self.x, y)))
        if self.footer:
            out.append((self.footer, 74, "condb", (self.x, self.y + self.h / 2 - 64)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        hs, ss, ls = self._sizes(res)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.30 * a, 36, 20)
        c.drawRect(R, paint(PAPER, a))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.1), (80, 70, 50, 0.06)], None, a))
        c.drawRect(R.makeInset(26, 26), paint(CARD_SH, 0.7 * a, stroke=3))
        top = R.top()
        if self.header:
            draw_text(c, res, self.header, self.x, top + 140, hs, "serifb", INK, a, 0.02, "center")
        if self.sub:
            draw_text(c, res, self.sub, self.x, top + 140 + 84, ss, "condb", MUTE, a, 0.06, "center")
        typed = self._typed(t)
        for k, ((s, y), sz, n) in enumerate(zip(self._rows(), ls, typed)):
            w = kit.text_width(res, s, sz, "serif", 0.0)
            for (hi_i, hi_t) in self.hi:
                if hi_i == k:
                    u = ease_out_cubic(ramp(t, hi_t, 0.5))
                    if u > 0:
                        c.drawRect(skia.Rect.MakeLTRB(self.x - w / 2 - 20, y - sz * 0.85, self.x - w / 2 - 20 + (w + 40) * u, y + sz * 0.25),
                                   paint(HILITE, 0.95 * a))
            if n < len(s):                                            # the grey row of what is not typed yet
                wt = kit.text_width(res, s[:n], sz, "serif", 0.0) if n > 0 else 0.0
                c.drawRoundRect(skia.Rect.MakeLTRB(self.x - w / 2 + wt + (12 if n else 0), y - sz * 0.55, self.x + w / 2, y - sz * 0.12),
                                10, 10, paint((214, 208, 196), 0.9 * a))
            if n > 0:
                draw_text(c, res, s[:n], self.x - w / 2, y, sz, "serif", INK, a, 0.0, "left")
        if self.footer:
            draw_text(c, res, self.footer, self.x, R.bottom() - 64, 74, "condb", ACC_DK, a, 0.08, "center")
        c.restore()


class OilDrum(Item):
    """A steel oil drum seen from above: the lid with two rolled rims, two bung caps, a worn ring; lit_t: a glint.
    OilDrum(x, y, r, t_in, lit_t=None)"""
    z = 34

    def __init__(self, x, y, r, t_in, lit_t=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.lit_t = x, y, r, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 1.6, self.y - self.r * 1.6, self.r * 3.2, self.r * 3.2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + r * 0.10, y + r * 0.16, r, paint(SH, 0.38 * a, blur=r * 0.12))
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeRadial(skia.Point(x - r * 0.4, y - r * 0.45), r * 1.7,
                                                   [color((196, 200, 202), a), color((128, 134, 140), a), color((72, 76, 82), a)], [0.0, 0.55, 1.0]))
        c.drawCircle(x, y, r, p)
        for k, f in enumerate((0.97, 0.86)):
            c.drawCircle(x, y, r * f, paint(STEEL_LT if k else STEEL_DK, 0.75 * a, stroke=max(2.0, r * 0.035)))
        c.drawCircle(x, y, r * 0.62, paint(STEEL_DK, 0.35 * a, stroke=max(2.0, r * 0.02)))
        for (bx, by, br) in ((x - r * 0.48, y - r * 0.22, r * 0.13), (x + r * 0.50, y + r * 0.30, r * 0.09)):
            c.drawCircle(bx + br * 0.15, by + br * 0.2, br, paint(SH, 0.4 * a, blur=br * 0.2))
            c.drawCircle(bx, by, br, paint((70, 74, 78), a)); c.drawCircle(bx, by, br * 0.62, paint(STEEL_LT, 0.6 * a, stroke=max(1.5, br * 0.12)))
        if self.lit_t is not None:
            g = ramp(t, self.lit_t, 0.8)
            if 0 < g < 1:
                gp = paint((255, 250, 230), 0.45 * a * math.sin(math.pi * g), stroke=r * 0.10)
                gp.setBlendMode(skia.BlendMode.kScreen)
                path = skia.Path(); path.addArc(skia.Rect.MakeXYWH(x - r * 0.8, y - r * 0.8, r * 1.6, r * 1.6), 200 + 140 * g, 50)
                c.drawPath(path, gp)


class DashBox(Item):
    """A dashed outline on the cotton (an empty place where something stood). DashBox(x, y, w, h, t_in) ((x, y) = centre)"""
    z = 29

    def __init__(self, x, y, w, h, t_in, t_out=None, width=8.0, rgb=None, dash=(28, 18), z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h, self.wd, self.rgb, self.dash = x, y, w, h, width, rgb or (176, 168, 150), dash

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.4)
        if a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd)
        p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawRect(skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h), p)


class CrateBack(GoldCrate):
    """A GoldCrate that COMES BACK: away (not drawn) until back_t, then it slides in from (x, y) + back to (x, y)."""

    def __init__(self, x, y, w, h, t_in, back_t, back=(1600.0, 0.0), slide=1.0, lit_t=None, **k):
        super().__init__(x, y, w, h, t_in, lit_t=lit_t, **k)
        self.back_t, self.back, self.slide = back_t, back, slide

    def bounds(self, res):
        dx, dy = self.back
        return skia.Rect.MakeLTRB(self.x - self.w + min(0, dx), self.y - self.h + min(0, dy), self.x + self.w + max(0, dx),
                                  self.y + self.h + max(0, dy))

    def cues(self):
        return [("slide", self.back_t, 0.4, {})] if self.sfx else []

    def draw(self, c, res, t):
        if t < self.back_t:
            return
        u = ease_in_out(ramp(t, self.back_t, self.slide))
        c.save(); c.translate(self.back[0] * (1 - u), self.back[1] * (1 - u))
        super().draw(c, res, t)
        c.restore()


class Dockets(Item):
    """n cream dockets (exchange earnings) in a row from (x0, y) (left-centre), each s wide; at t_split the last n - k slide
    right by `shift` (the official part: a brass band) and the first k get a peacock band (the market part).
    Dockets(x0, y, n, k, t_in, t_split, s=140, g=22, shift=150)"""
    z = 33

    def __init__(self, x0, y, n, k, t_in, t_split, s=140.0, g=22.0, shift=150.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.n, self.k, self.t_split, self.s, self.g, self.shift = x0, y, n, k, t_split, s, g, shift

    def x_of(self, i, split=True):
        return self.x0 + i * (self.s + self.g) + (self.shift if (split and i >= self.k) else 0.0)

    def span(self):
        return self.x0, self.x_of(self.n - 1) + self.s

    def bounds(self, res):
        h = self.s * 1.35
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - h, self.x_of(self.n - 1) + self.s + 100, self.y + h)

    def cues(self):
        return [("slide", self.t_split, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.t_split, 0.5))
        h = self.s * 1.3
        for i in range(self.n):
            x = self.x0 + i * (self.s + self.g) + (self.shift * u if i >= self.k else 0.0)
            R = skia.Rect.MakeXYWH(x, self.y - h / 2, self.s, h)
            c.drawRect(R.makeOffset(8, 14), paint(SH, 0.25 * a, blur=8))
            c.drawRect(R, paint(CARD, a))
            c.drawRect(R, paint(CARD_SH, 0.8 * a, stroke=3))
            for j in range(3):
                yy = R.top() + h * (0.42 + 0.17 * j)
                c.drawLine(R.left() + 22, yy, R.right() - 22 - 18 * (j == 2), yy, paint((200, 192, 176), 0.9 * a, stroke=5))
            band = ACC_LT if i < self.k else BRASS
            c.drawRect(skia.Rect.MakeXYWH(R.left(), R.top(), self.s, h * 0.22), paint(_mix(GHOST, band, u), a))


class ThreadLine(Item):
    """A thread pinned to the cotton through points [(x, y), ...]: it draws on from the first point over `dur` (a brass pin
    goes in at each point as the thread reaches it). ThreadLine(points, t_in, dur=1.0, rgb=COTTON_LT, width=12, pin_r=22)"""
    z = 52

    def __init__(self, points, t_in, dur=1.0, rgb=None, width=12.0, pin_r=22.0, dash=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.dur, self.rgb, self.wd, self.pin_r, self.dash = list(points), dur, rgb or COTTON_LT, width, pin_r, dash
        d = [0.0]
        for (x0, y0), (x1, y1) in zip(self.pts, self.pts[1:]):
            d.append(d[-1] + math.hypot(x1 - x0, y1 - y0))
        self.cum = d

    def end(self):
        return self.pts[-1]

    def bounds(self, res):
        xs, ys = [p[0] for p in self.pts], [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 200, min(ys) - 200, max(xs) + 200, max(ys) + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.25, {"dur": self.dur})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        if a <= 0 or u <= 0:
            return
        L_ = self.cum[-1] * u
        path, sp = skia.Path(), skia.Path()
        path.moveTo(*self.pts[0]); sp.moveTo(self.pts[0][0] + 8, self.pts[0][1] + 12)
        reached = 1
        for i in range(1, len(self.pts)):
            (x0, y0), (x1, y1) = self.pts[i - 1], self.pts[i]
            if self.cum[i] <= L_:
                path.lineTo(x1, y1); sp.lineTo(x1 + 8, y1 + 12); reached = i + 1
            else:
                f = (L_ - self.cum[i - 1]) / max(1e-6, self.cum[i] - self.cum[i - 1])
                path.lineTo(x0 + (x1 - x0) * f, y0 + (y1 - y0) * f); sp.lineTo(x0 + (x1 - x0) * f + 8, y0 + (y1 - y0) * f + 12)
                break
        shp = paint(SH, 0.30 * a, stroke=self.wd, blur=4)
        p = paint(self.rgb, a, stroke=self.wd)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0)); shp.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawPath(sp, shp); c.drawPath(path, p)
        for (x, y) in self.pts[:reached]:
            r = self.pin_r
            c.drawCircle(x + 5, y + 8, r, paint(SH, 0.35 * a, blur=4))
            c.drawCircle(x, y, r, paint(BRASS, a)); c.drawCircle(x - r * 0.3, y - r * 0.35, r * 0.38, paint(BRASS_LT, 0.9 * a))


class LooseThread(Thread):
    """1F's thread after the snap: two loose ends lying on the cotton from t_in, each 45 % of a -> b, curling a little
    (a dark edge so white thread reads on white cotton). No sound, no shake."""

    def __init__(self, a, b, t_in, sag=120.0, width=12.0, t_out=None, z=None):
        super().__init__(a, b, t_in, sag=sag, snap_t=t_in - 1.0, width=width, t_out=t_out, z=z, sfx=False)

    def cues(self):
        return []

    def shakes(self):
        return []

    def draw(self, c, res, t):
        al = self.fade(t) * ramp(t, self.t_in, 0.3)
        if al <= 0:
            return
        (x0, y0), (x1, y1) = self.a, self.b
        dx, dy = x1 - x0, y1 - y0
        L_ = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / L_, dx / L_
        for (ax, ay, sgn) in ((x0, y0, 1.0), (x1, y1, -1.0)):
            pts = []
            for i in range(25):
                u = i / 24 * 0.45
                px = ax + sgn * dx * u + nx * self.sag * math.sin(u * math.pi * 2.2) * 0.5
                py = ay + sgn * dy * u + ny * self.sag * math.sin(u * math.pi * 2.2) * 0.5 + self.sag * 0.6 * u
                pts.append((px, py))
            for (pp, off) in ((paint(SH, 0.45 * al, stroke=self.wd + 6, blur=3), (6, 10)), (paint((150, 140, 124), al, stroke=self.wd + 4), (0, 0)),
                              (paint(COTTON_LT, al, stroke=self.wd), (0, 0))):
                pp.setStrokeCap(skia.Paint.kRound_Cap)
                path = skia.Path(); path.moveTo(pts[0][0] + off[0], pts[0][1] + off[1])
                for (x_, y_) in pts[1:]:
                    path.lineTo(x_ + off[0], y_ + off[1])
                c.drawPath(path, pp)
            ex, ey = pts[-1]
            c.drawCircle(ex, ey, self.wd * 0.9, paint(COTTON_LT, al))        # a frayed tuft at the cut end


def draw_basket(c, x, y, r, a=1.0, frac=1.0, scale=1.0):
    """a small round cane basket of vegetables seen from above (ONE BASKET = 1993 prices); frac < 1 cuts it on the right"""
    if a <= 0 or frac <= 0:
        return
    r2 = r * scale
    if frac < 1:
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x - r2 - 2, y - r2 * 2, x - r2 + 2 * r2 * frac, y + r2 * 2))
    c.drawCircle(x + r2 * 0.12, y + r2 * 0.18, r2, paint(SH, 0.32 * a, blur=r2 * 0.12))
    c.drawCircle(x, y, r2, paint(CANE, a))
    for k in range(10):
        ang = k * math.pi / 5
        c.drawLine(x + math.cos(ang) * r2 * 0.70, y + math.sin(ang) * r2 * 0.70, x + math.cos(ang) * r2 * 0.98, y + math.sin(ang) * r2 * 0.98,
                   paint((150, 116, 64), 0.6 * a, stroke=max(1.0, r2 * 0.05)))
    c.drawCircle(x, y, r2 * 0.96, paint((140, 104, 56), a, stroke=max(1.5, r2 * 0.09)))
    c.drawCircle(x, y, r2 * 0.70, paint((120, 92, 52), 0.9 * a))
    veg = [(-0.28, -0.22, 0.24, (120, 142, 70)), (0.20, -0.26, 0.22, (176, 74, 52)), (0.30, 0.14, 0.20, (204, 140, 60)),
           (-0.10, 0.22, 0.23, (150, 160, 86)), (-0.36, 0.12, 0.16, (170, 64, 50)), (0.04, -0.02, 0.18, (196, 170, 92))]
    for (dx, dy, rr, rgb) in veg:
        cx, cy, rad = x + dx * r2, y + dy * r2, rr * r2
        c.drawCircle(cx + rad * 0.12, cy + rad * 0.16, rad, paint(SH, 0.25 * a))
        c.drawCircle(cx, cy, rad, paint(rgb, a))
        c.drawCircle(cx - rad * 0.3, cy - rad * 0.35, rad * 0.32, paint(_mix(rgb, (255, 250, 230), 0.45), 0.7 * a))
    if frac < 1:
        c.restore()
        xe = x - r2 + 2 * r2 * frac
        c.drawLine(xe, y - r2 * 0.9, xe, y + r2 * 0.9, paint((110, 80, 40), 0.8 * a, stroke=max(1.0, r2 * 0.05)))


class BasketRow(Item):
    """A row of baskets (ONE BASKET = 1993 prices) from x0 at pitch D: keys [(t, n)] like CoinRow (n fractional: the last
    basket is cut; new baskets pop in over `wave` s, left -> right). x_of(n): the x of the end of n baskets."""
    z = 30

    def __init__(self, x0, y, D, keys, t_in, wave=0.6, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.D, self.keys, self.wave = x0, y, D, sorted(keys), wave

    def x_of(self, n):
        return self.x0 + n * self.D

    def bounds(self, res):
        n = max(n for _t, n in self.keys)
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - self.D * 1.5, self.x0 + n * self.D + 200, self.y + self.D * 1.5)

    def cues(self):
        return [("ticks", t, 0.3, {}) for (t, _n) in self.keys if self.sfx and t > 0.1]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0 or t < self.keys[0][0]:
            return
        old, new, t0 = 0.0, 0.0, self.keys[0][0]
        for (tk, n) in self.keys:
            if t >= tk:
                old, new, t0 = new, n, tk
        u = ramp(t, t0, self.wave)
        r = self.D * 0.44
        for k in range(int(math.ceil(new))):
            frac = min(1.0, new - k)
            pop = 1.0
            if old <= k < new and new > old:
                kk = (k - old) / max(1e-6, new - old)
                pop = ease_out_back(clamp((u - kk * 0.85) / 0.15))
                if pop <= 0:
                    continue
            draw_basket(c, self.x0 + (k + 0.5) * self.D, self.y, r, a * clamp(pop * 1.5), frac, 0.6 + 0.4 * pop)


class AnswerLedger(Ledger):
    """A Ledger that is answered (open_t): the same drawing; its tag letter leaves the layout checks once the string is
    untied (the tag falls away with it). Used for the NEW ledgers that answer 1C's questions (3A; later 4B, 5E)."""

    def texts_for_check(self, res, t=None):
        if self.open_t is not None and t is not None and t >= self.open_t + 0.3:
            return []
        return super().texts_for_check(res, t)


# ===================================================================== stage 3 (chapters IV-V): new items
# Strongbox / StrongLid, BrassTray, ReserveChart, Dial, MoveWeight, ArcArrow, DropCoin, Sheen, InkStamp, Suitcase,
# Recorder. All world px, t_in / t_out, bounds(); texts_for_check where they carry type.
SHEESHAM = (88, 54, 34)
SHEESHAM_DK = (52, 32, 20)


class Strongbox(Item):
    """A brass-bound sheesham strongbox seen from above, its lid OFF (StrongLid draws the lid above the contents): walls,
    a felt floor and brass dividers at x positions `divs` (world x). (x, y) = centre; w, h = outer size."""
    z = 28

    def __init__(self, x, y, w, h, t_in, divs=(), wall=56.0, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h, self.divs, self.wall = x, y, w, h, list(divs), wall

    def inner(self):
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        return R.makeInset(self.wall, self.wall)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 120, self.y - self.h / 2 - 120, self.w + 240, self.h + 240)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.42 * a, 48, 26)
        c.drawRRect(skia.RRect.MakeRectXY(R, 18, 18), paint(SHEESHAM, a))
        for i in range(9):                                            # the grain of the wood walls
            yy = R.top() + R.height() * (i + 0.5) / 9
            c.drawLine(R.left() + 8, yy, R.right() - 8, yy + 6, paint(SHEESHAM_DK, 0.25 * a, stroke=4))
        In = self.inner()
        c.drawRect(In, paint((70, 26, 30), a))                       # maroon felt floor
        c.drawRect(In, _vgrad(In.left(), In.top(), In.left(), In.bottom(), [(0, 0, 0, 0.35), (0, 0, 0, 0.0), (0, 0, 0, 0.15)], None, a))
        for dx in self.divs:                                         # brass dividers
            D = skia.Rect.MakeLTRB(dx - 9, In.top(), dx + 9, In.bottom())
            c.drawRect(D.makeOffset(6, 0), paint(SH, 0.4 * a, blur=5))
            c.drawRect(D, paint(BRASS, a)); c.drawRect(D.makeInset(4, 4), paint(BRASS_LT, 0.5 * a))
        bp = paint(BRASS, a, stroke=16)                               # brass corner straps
        for (cx, cy, sx, sy) in ((R.left(), R.top(), 1, 1), (R.right(), R.top(), -1, 1), (R.left(), R.bottom(), 1, -1),
                                 (R.right(), R.bottom(), -1, -1)):
            c.drawLine(cx + sx * 8, cy + sy * 8, cx + sx * 150, cy + sy * 8, bp)
            c.drawLine(cx + sx * 8, cy + sy * 8, cx + sx * 8, cy + sy * 150, bp)
            c.drawCircle(cx + sx * 30, cy + sy * 30, 9, paint(BRASS_DK, a))


class StrongLid(Item):
    """The strongbox's lid (sheesham with brass bands and a lock plate), drawn ABOVE the contents: closed until open_t,
    then it swings up on its hinge (the top edge): seen from straight above it foreshortens to a thick bar along the
    hinge (an open lid standing up)."""
    z = 37

    def __init__(self, box, t_in, open_t, dur=0.7, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.box, self.open_t, self.dur = box, open_t, dur

    def bounds(self, res):
        return self.box.bounds(res)

    def cues(self):
        return [("snip", self.open_t, 0.35, {}), ("slide", self.open_t + 0.1, 0.4, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        b = self.box
        R = skia.Rect.MakeXYWH(b.x - b.w / 2, b.y - b.h / 2, b.w, b.h)
        u = ease_in_out(ramp(t, self.open_t, self.dur))
        bar = 70.0                                                    # the lid's thickness, standing up
        hgt = max(bar, R.height() * math.cos(u * math.pi / 2))
        L_ = skia.Rect.MakeLTRB(R.left() - 6, R.top() - 6 - (bar * 0.6 * u), R.right() + 6, R.top() - 6 + hgt)
        c.drawRect(L_.makeOffset(20, 26 + 30 * u), paint(SH, (0.35 + 0.15 * u) * a, blur=18))
        c.drawRRect(skia.RRect.MakeRectXY(L_, 18, 18), paint(_mix(SHEESHAM, SHEESHAM_DK, 0.4 * u), a))
        for i in range(7):
            yy = L_.top() + L_.height() * (i + 0.5) / 7
            c.drawLine(L_.left() + 10, yy, L_.right() - 10, yy + 5, paint(SHEESHAM_DK, 0.25 * a, stroke=4))
        if u < 0.9:
            k = 1 - u / 0.9
            for fx in (0.22, 0.78):                                   # two brass bands
                xx = L_.left() + L_.width() * fx
                c.drawRect(skia.Rect.MakeLTRB(xx - 26, L_.top(), xx + 26, L_.bottom()), paint(BRASS, a * k))
            P = skia.Rect.MakeXYWH(R.centerX() - 90, L_.bottom() - 150 * (hgt / R.height()), 180, 140 * (hgt / R.height()))
            c.drawRRect(skia.RRect.MakeRectXY(P, 14, 14), paint(BRASS, a * k))
            c.drawCircle(P.centerX(), P.centerY(), 22 * (hgt / R.height()) + 2, paint(BRASS_DK, a * k))
        c.drawRRect(skia.RRect.MakeRectXY(L_, 18, 18), paint(BRASS_DK, 0.8 * a, stroke=8))


class BrassTray(Item):
    """A shallow brass tray seen from above (rim + a darker floor): something lies in it. (x, y) = top-left."""
    z = 28

    def __init__(self, x, y, w, h, t_in, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h = x, y, w, h

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 100, self.y - 100, self.w + 200, self.h + 200)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x, self.y, self.w, self.h)
        drop(c, R, 0.30 * a, 30, 18)
        c.drawRRect(skia.RRect.MakeRectXY(R, 30, 30), paint(BRASS, a))
        c.drawRRect(skia.RRect.MakeRectXY(R, 30, 30), _vgrad(0, R.top(), 0, R.bottom(), [(255, 240, 200, 0.35), (0, 0, 0, 0.0), (60, 40, 10, 0.25)], None, a))
        In = R.makeInset(26, 26)
        c.drawRRect(skia.RRect.MakeRectXY(In, 20, 20), paint(_mix(BRASS_DK, (90, 64, 30), 0.5), a))
        c.drawRRect(skia.RRect.MakeRectXY(In, 20, 20), paint(BRASS_LT, 0.5 * a, stroke=4))


class ReserveChart(Item):
    """Reserves on ONE axis from 0, in stacked bands over dated points: pts [(x, fca, gold, other)] (values in $ bn), the
    base line at y0, k world px per $1 bn. keys [(t, i)]: from t the bands and the top line draw on to point i (over
    `dur`, a picture: no figure is drawn by this item). Brass pins mark the points reached. Bands: foreign currency assets
    (brass, bottom), gold (gold), SDR + IMF (pale, top)."""
    z = 32

    def __init__(self, pts, y0, k, keys, t_in, dur=0.7, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.y0, self.k, self.keys, self.dur = list(pts), y0, k, sorted(keys), dur

    def bounds(self, res):
        xs = [p[0] for p in self.pts]
        top = self.y0 - max(sum(p[1:]) for p in self.pts) * self.k
        return skia.Rect.MakeLTRB(min(xs) - 200, top - 200, max(xs) + 200, self.y0 + 200)

    def cues(self):
        return [("pencil", t, 0.3, {"dur": self.dur}) for (t, i) in self.keys if self.sfx and t > 0.1 and i > 0]

    def top_y(self, i):
        p = self.pts[i]
        return self.y0 - (p[1] + p[2] + p[3]) * self.k

    def _reach(self, t):
        """fractional point index the drawing has reached at t"""
        r = None
        for (tk, i) in self.keys:
            if t >= tk:
                prev = r if r is not None else float(i)
                r = prev + (i - prev) * ease_in_out(ramp(t, tk, self.dur))
        return r

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        r = self._reach(t)
        if a <= 0 or r is None:
            return
        n = len(self.pts)
        # sample the bands along the drawn length
        def at(f):
            i = min(int(math.floor(f)), n - 2) if n > 1 else 0
            u = f - i
            p0, p1 = self.pts[i], self.pts[min(i + 1, n - 1)]
            return [p0[j] + (p1[j] - p0[j]) * u for j in range(4)]
        steps = max(2, int(r * 24) + 2)
        fs = [r * s / (steps - 1) for s in range(steps)]
        rows = [at(f) for f in fs]
        layers = [(1, BRASS), (2, GOLD_BAR), (3, (236, 228, 206))]
        lo = [0.0] * len(rows)
        for (j, rgb) in layers:
            hi = [lo[q] + rows[q][j] for q in range(len(rows))]
            path = skia.Path()
            path.moveTo(rows[0][0], self.y0 - lo[0] * self.k)
            for q in range(len(rows)):
                path.lineTo(rows[q][0], self.y0 - hi[q] * self.k)
            for q in range(len(rows) - 1, -1, -1):
                path.lineTo(rows[q][0], self.y0 - lo[q] * self.k)
            path.close()
            c.drawPath(path, paint(rgb, 0.92 * a))
            edge = skia.Path(); edge.moveTo(rows[0][0], self.y0 - hi[0] * self.k)
            for q in range(1, len(rows)):
                edge.lineTo(rows[q][0], self.y0 - hi[q] * self.k)
            c.drawPath(edge, paint(_mix(rgb, (60, 40, 10), 0.45), 0.8 * a, stroke=5))
            lo = hi
        top = skia.Path(); top.moveTo(rows[0][0], self.y0 - lo[0] * self.k)
        for q in range(1, len(rows)):
            top.lineTo(rows[q][0], self.y0 - lo[q] * self.k)
        c.drawPath(top, paint(FINK, a, stroke=12))
        for i in range(n):
            if i <= r + 1e-6:
                x, y = self.pts[i][0], self.top_y(i)
                c.drawCircle(x + 5, y + 8, 22, paint(SH, 0.35 * a, blur=4))
                c.drawCircle(x, y, 22, paint(BRASS, a)); c.drawCircle(x - 7, y - 8, 8, paint(BRASS_LT, 0.9 * a))


class Dial(Item):
    """A round brass-rimmed gauge seen from above: a cream face from v0 to v1 over `sweep` degrees (centred at the top),
    ticks every `step` (labels every `lab` steps, texts_for_check), and needles [(t, value)]: from each key the needle
    moves to its value (a picture, `move` s, a small settle); ghost [(value, t)] leaves a thin pale tick where a needle
    stood. (x, y) = centre. Its figures are separate items (they land at once)."""
    z = 34

    def __init__(self, x, y, r, t_in, v0, v1, keys, step=5, lab=2, sweep=240.0, fmt=lambda v: f"{v:g}", move=0.5,
                 ghost=(), label_size=66, needle_rgb=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.v0, self.v1, self.keys = x, y, r, v0, v1, sorted(keys)
        self.step, self.lab, self.sweep, self.fmt, self.move, self.ghost, self.ls = step, lab, sweep, fmt, move, list(ghost), label_size
        self.nrgb = needle_rgb or ACC

    def ang(self, v):
        u = (v - self.v0) / (self.v1 - self.v0)
        return math.radians(-90 - self.sweep / 2 + self.sweep * u)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 1.5, self.y - self.r * 1.5, self.r * 3, self.r * 3)

    def cues(self):
        return [("tick", t, 0.3, {}) for (t, _v) in self.keys if self.sfx and t > 0.1]

    def _ticks(self):
        out, k = [], 0
        v = self.v0
        while v <= self.v1 + 1e-6:
            out.append((v, k % self.lab == 0))
            k += 1
            v = self.v0 + k * self.step
        return out

    def texts_for_check(self, res, t=None):
        out = []
        for v, major in self._ticks():
            if major:
                th = self.ang(v)
                out.append((self.fmt(v), self.ls, "condb", (self.x + math.cos(th) * self.r * 0.70, self.y + math.sin(th) * self.r * 0.70 + self.ls * 0.34)))
        return out

    def value(self, t):
        cur, prev, tk = None, None, None
        for (k_t, v) in self.keys:
            if t >= k_t:
                prev, cur, tk = cur, v, k_t
        if cur is None:
            return None
        if prev is None:
            return cur
        u = ramp(t, tk, self.move)
        v = prev + (cur - prev) * ease_in_out(u)
        if u >= 1:                                                     # a small settle after the move
            w = t - tk - self.move
            v = cur + (cur - prev) * 0.08 * math.exp(-w * 6) * math.sin(w * 18)
        return v

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + r * 0.06, y + r * 0.10, r * 1.06, paint(SH, 0.35 * a, blur=r * 0.08))
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeRadial(skia.Point(x - r * 0.4, y - r * 0.45), r * 2.0,
                                                   [color(BRASS_LT, a), color(BRASS, a), color(BRASS_DK, a)], [0.0, 0.5, 1.0]))
        c.drawCircle(x, y, r * 1.06, p)
        c.drawCircle(x, y, r * 0.96, paint(PAPER, a))
        c.drawCircle(x, y, r * 0.96, paint(BRASS_DK, 0.6 * a, stroke=5))
        arc = skia.Path(); arc.addArc(skia.Rect.MakeXYWH(x - r * 0.86, y - r * 0.86, r * 1.72, r * 1.72), -90 - self.sweep / 2, self.sweep)
        c.drawPath(arc, paint(FMUTE, 0.8 * a, stroke=5))
        for v, major in self._ticks():
            th = self.ang(v)
            r0 = r * (0.78 if major else 0.82)
            c.drawLine(x + math.cos(th) * r0, y + math.sin(th) * r0, x + math.cos(th) * r * 0.86, y + math.sin(th) * r * 0.86,
                       paint(FINK, 0.85 * a, stroke=6 if major else 3))
            if major:
                draw_text(c, res, self.fmt(v), x + math.cos(th) * r * 0.70, y + math.sin(th) * r * 0.70 + self.ls * 0.34, self.ls,
                          "condb", FMUTE, a, 0.02, "center")
        for (gv, gt) in self.ghost:
            if t >= gt:
                th = self.ang(gv)
                c.drawLine(x + math.cos(th) * r * 0.30, y + math.sin(th) * r * 0.30, x + math.cos(th) * r * 0.92, y + math.sin(th) * r * 0.92,
                           paint(FMUTE, 0.55 * a * ramp(t, gt, 0.3), stroke=8))
        v = self.value(t)
        if v is not None:
            th = self.ang(v)
            L_ = r * 0.84
            nx, ny = math.cos(th), math.sin(th)
            pth = skia.Path()
            pth.moveTo(x + nx * L_, y + ny * L_)
            pth.lineTo(x - ny * r * 0.05, y + nx * r * 0.05)
            pth.lineTo(x - nx * r * 0.16, y - ny * r * 0.16)
            pth.lineTo(x + ny * r * 0.05, y - nx * r * 0.05)
            pth.close()
            sh = skia.Path(pth); sh.offset(r * 0.03, r * 0.05)
            c.drawPath(sh, paint(SH, 0.35 * a, blur=4))
            c.drawPath(pth, paint(self.nrgb, a))
        c.drawCircle(x, y, r * 0.08, paint(BRASS_DK, a)); c.drawCircle(x - r * 0.02, y - r * 0.025, r * 0.03, paint(BRASS_LT, a))


class MoveWeight(Weight):
    """A generic brass weight (Weight: '$', '₹' or blank) that slides between positions: keys [(t, x, y)] (eased over
    `slide` s from each key's t); hidden before the first key (or shown there from t_in with show_early)."""

    def __init__(self, r, t_in, keys, sym="$", slide=0.7, show_early=True, t_out=None, z=None, sfx=True):
        k0 = sorted(keys)
        super().__init__(k0[0][1], k0[0][2], r, t_in, sym=sym, t_out=t_out, z=z, sfx=sfx)
        self.keys, self.slide, self.show_early = k0, slide, show_early

    def cues(self):
        return [("slide", t, 0.3, {}) for (t, _x, _y) in self.keys[1:] if self.sfx and t > 0.1]

    def bounds(self, res):
        xs, ys = [k[1] for k in self.keys], [k[2] for k in self.keys]
        return skia.Rect.MakeLTRB(min(xs) - self.r * 2, min(ys) - self.r * 2, max(xs) + self.r * 2, max(ys) + self.r * 2)

    def texts_for_check(self, res, t=None):
        return []

    def draw(self, c, res, t):
        if not self.show_early and t < self.keys[0][0]:
            return
        x, y = self.keys[0][1], self.keys[0][2]
        for i in range(1, len(self.keys)):
            tk, xk, yk = self.keys[i]
            if t >= tk:
                u = ease_in_out(ramp(t, tk, self.slide))
                px, py = self.keys[i - 1][1], self.keys[i - 1][2]
                x, y = px + (xk - px) * u, py + (yk - py) * u
        self.x, self.y = x, y
        super().draw(c, res, t)


class ArcArrow(Item):
    """A curved arrow drawn on from a to b along a quadratic arc (bend: the control point's offset from the middle,
    perpendicular to a->b), an arrowhead at b; dash for a future leg. ArcArrow(a, b, t_in, bend=-300, dur=0.6, width=12)"""
    z = 58

    def __init__(self, a, b, t_in, bend=-300.0, dur=0.6, width=12.0, head=60.0, rgb=None, dash=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.bend, self.dur, self.wd, self.head, self.dash = a, b, bend, dur, width, head, dash
        self.rgb = rgb if rgb is not None else ACC

    def point(self, u):
        (x0, y0), (x1, y1) = self.a, self.b
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        L_ = math.hypot(x1 - x0, y1 - y0) or 1.0
        cx, cy = mx - (y1 - y0) / L_ * self.bend, my + (x1 - x0) / L_ * self.bend
        return ((1 - u) ** 2 * x0 + 2 * (1 - u) * u * cx + u * u * x1, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * cy + u * u * y1)

    def bounds(self, res):
        pts = [self.point(i / 10) for i in range(11)]
        return skia.Rect.MakeLTRB(min(p[0] for p in pts) - 150, min(p[1] for p in pts) - 150, max(p[0] for p in pts) + 150,
                                  max(p[1] for p in pts) + 150)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        n = 40
        path = skia.Path(); path.moveTo(*self.point(0))
        for i in range(1, n + 1):
            path.lineTo(*self.point(u * i / n))
        p = paint(self.rgb, a, stroke=self.wd)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawPath(path, p)
        if u > 0.05:
            ex, ey = self.point(u)
            px, py = self.point(max(0.0, u - 0.03))
            th = math.atan2(ey - py, ex - px); h = self.head * clamp(u * 3)
            hp = skia.Path()
            hp.moveTo(ex + math.cos(th) * h * 0.5, ey + math.sin(th) * h * 0.5)
            hp.lineTo(ex + math.cos(th + 2.5) * h, ey + math.sin(th + 2.5) * h)
            hp.lineTo(ex + math.cos(th - 2.5) * h, ey + math.sin(th - 2.5) * h)
            hp.close()
            c.drawPath(hp, paint(self.rgb, a))


class DropCoin(Item):
    """ONE generic coin (₹1) that drops in at t_in with a bounce, with a peacock rim (the added rupee). (x, y) = centre."""
    z = 33

    def __init__(self, x, y, r, t_in, rim=ACC_LT, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.rim = x, y, r, rim

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 3, self.y - self.r * 6, self.r * 6, self.r * 9)

    def cues(self):
        return [("ticks", self.t_in + 0.25, 0.3, {})] if self.sfx and self.t_in > 0.1 else []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.45)
        a = self.fade(t) * clamp(u * 4)
        if a <= 0:
            return
        sc = 1.0 + 0.9 * (1 - ease_out_back(u, 2.2))                 # falls in from above (bigger), settles
        r = self.r * max(0.6, sc)
        draw_coin(c, self.x, self.y, r, a)
        c.drawCircle(self.x, self.y, r * 1.04, paint(self.rim, a, stroke=max(3.0, self.r * 0.16)))


class Sheen(Item):
    """A peacock-tinted light band that sweeps once across a world rect (x0, y0, x1, y1) from t_in over dur: the pile it
    passes over is 'revalued'. No sound."""
    z = 47

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.8, rgb=(150, 230, 226), strength=0.55, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.rect = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        self.dur, self.rgb, self.strength = dur, rgb, strength

    def visible(self, t):
        return self.t_in - 0.01 <= t < self.t_in + self.dur + 0.05

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or u >= 1:
            return
        R = self.rect
        bw = max(160.0, R.width() * 0.22)
        xs = R.left() - bw + (R.width() + 2 * bw) * ease_in_out(u)
        c.save(); c.clipRect(R)
        g = skia.GradientShader.MakeLinear([skia.Point(xs - bw, 0), skia.Point(xs + bw, 0)],
                                           [color(self.rgb, 0.0), color(self.rgb, self.strength * math.sin(math.pi * u)), color(self.rgb, 0.0)],
                                           [0.0, 0.5, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawRect(R, p)
        c.restore()


class InkStamp(Item):
    """A rubber stamp pressed on at t_in: a rotated double-bordered box with one or two lines (peacock ink, a worn print),
    scaling down onto the paper with a small shake (sound 'stamp'). (x, y) = centre."""
    z = 75

    def __init__(self, x, y, lines, size, t_in, rot=-6.0, rgb=ACC_DK, pad=40.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.lines, self.size, self.rot, self.rgb, self.pad = x, y, list(lines), size, rot, rgb, pad

    def _wh(self, res):
        w = max(kit.text_width(res, s, self.size, "condb", 0.08) for s in self.lines)
        return w + 2 * self.pad + 40, self.size * (1.25 * len(self.lines)) + 2 * self.pad

    def bounds(self, res):
        w, h = self._wh(res)
        return skia.Rect.MakeXYWH(self.x - w, self.y - h, 2 * w, 2 * h)

    def cues(self):
        return [("stamp", self.t_in, 0.5, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.05, 3, 0.18)]

    def texts_for_check(self, res, t=None):
        w, h = self._wh(res)
        n = len(self.lines)
        return [(s, self.size, "condb", (self.x, self.y - h / 2 + self.pad + self.size * (0.95 + 1.25 * k))) for k, s in enumerate(self.lines)]

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.16)
        a = self.fade(t) * u
        if a <= 0:
            return
        s = 1.0 + 0.35 * (1 - ease_out_cubic(u))
        w, h = self._wh(res)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        b = c.saveLayer(skia.Rect.MakeXYWH(-w, -h, 2 * w, 2 * h), None)
        c.drawRRect(skia.RRect.MakeRectXY(R, 16, 16), paint(self.rgb, 0.9 * a, stroke=12))
        c.drawRRect(skia.RRect.MakeRectXY(R.makeInset(22, 22), 10, 10), paint(self.rgb, 0.9 * a, stroke=5))
        for k, s_ in enumerate(self.lines):
            draw_text(c, res, s_, 0, -h / 2 + self.pad + self.size * (0.95 + 1.25 * k), self.size, "condb", self.rgb, 0.92 * a, 0.08, "center")
        p = skia.Paint(); p.setBlendMode(skia.BlendMode.kDstOut)
        _tile(c, print_tex(), skia.Rect.MakeXYWH(-w, -h, 2 * w, 2 * h), 300.0, p, off=(self.x * 0.21, self.y * 0.17))
        c.restore()
        c.restore()


class Suitcase(Item):
    """A generic hard suitcase seen from above (tan leather, brass corners, a handle at the top edge, two latches): a
    travel / study-abroad prop. (x, y) = centre. handle_xy() is where a Tag hangs."""
    z = 33

    def __init__(self, x, y, w, h, t_in, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h = x, y, w, h

    def handle_xy(self):
        return self.x, self.y - self.h / 2 - 40

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.40 * a, 46, 24)
        hide = (150, 96, 56)
        c.drawRRect(skia.RRect.MakeRectXY(R, 46, 46), paint(hide, a))
        c.drawRRect(skia.RRect.MakeRectXY(R, 46, 46), _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 230, 200, 0.18), (0, 0, 0, 0.0), (0, 0, 0, 0.22)], None, a))
        for fy in (0.32, 0.68):                                       # two leather straps
            yy = R.top() + R.height() * fy
            c.drawRect(skia.Rect.MakeLTRB(R.left(), yy - 34, R.right(), yy + 34), paint((110, 66, 36), a))
            c.drawRect(skia.Rect.MakeLTRB(R.left(), yy - 34, R.right(), yy + 34), paint((80, 46, 24), 0.6 * a, stroke=4))
        st = paint((230, 200, 150), 0.6 * a, stroke=4); st.setPathEffect(skia.DashPathEffect.Make([18, 12], 0))
        c.drawRRect(skia.RRect.MakeRectXY(R.makeInset(26, 26), 32, 32), st)
        for (cx, cy) in ((R.left(), R.top()), (R.right(), R.top()), (R.left(), R.bottom()), (R.right(), R.bottom())):
            c.drawCircle(cx + (40 if cx < self.x else -40), cy + (40 if cy < self.y else -40), 44, paint(BRASS, a))
            c.drawCircle(cx + (40 if cx < self.x else -40), cy + (40 if cy < self.y else -40), 44, paint(BRASS_DK, 0.7 * a, stroke=5))
        for fx in (0.28, 0.72):                                       # latches
            L_ = skia.Rect.MakeXYWH(R.left() + R.width() * fx - 50, R.top() - 4, 100, 70)
            c.drawRRect(skia.RRect.MakeRectXY(L_, 12, 12), paint(BRASS, a)); c.drawRRect(skia.RRect.MakeRectXY(L_, 12, 12), paint(BRASS_DK, 0.7 * a, stroke=4))
        H = skia.Rect.MakeXYWH(self.x - 150, R.top() - 70, 300, 90)    # the handle
        c.drawRRect(skia.RRect.MakeRectXY(H.makeOffset(10, 16), 40, 40), paint(SH, 0.3 * a, blur=8))
        c.drawRRect(skia.RRect.MakeRectXY(H, 40, 40), paint((60, 36, 20), a, stroke=26))


class Recorder(Item):
    """A schematic (ILLUSTRATION): a brass slider on a rule with a pen that draws on a paper tape running DOWN under it
    (a chart recorder seen from above). The slider's position = a slow drift (the level) + a fast jitter (the speed);
    from damp_t a brass damper (dashpot) on the left engages and the jitter dies down to a slow glide. The tape shows
    the path: zigzag before, smooth after. (x0, x1) the rule, y the rule's line, tape_h the tape's visible length.
    No figures (texts are separate)."""
    z = 34

    def __init__(self, x0, x1, y, t_in, damp_t, tape_h=600.0, t_out=None, z=None, sfx=True, speed=260.0, level_t=None,
                 amp=230.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.damp_t, self.tape_h, self.v = x0, x1, y, damp_t, tape_h, speed
        self.level_t, self.amp = level_t, amp

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 500, self.y - 200, self.x1 + 200, self.y + self.tape_h + 200)

    def cues(self):
        return [("slide", self.damp_t, 0.35, {})] if self.sfx else []

    def damp(self, t):
        return ease_in_out(ramp(t, self.damp_t, 0.9))

    def drift(self, t):
        mid = (self.x0 + self.x1) / 2
        return mid - 200 + 400 * clamp((t - self.t_in) / 9.0)        # the level moves slowly (set by the market)

    def pos(self, t):
        drift = self.drift(t)
        amp = self.amp * (1 - 0.88 * self.damp(t))
        j = math.sin(t * 7.3) * 0.55 + math.sin(t * 12.9 + 1.3) * 0.30 + math.sin(t * 19.7 + 0.4) * 0.15
        return drift + amp * j

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        y, x0, x1 = self.y, self.x0, self.x1
        T = skia.Rect.MakeLTRB(x0 + 40, y + 30, x1 - 40, y + self.tape_h)          # the paper tape
        c.drawRect(T.makeOffset(12, 18), paint(SH, 0.22 * a, blur=10))
        c.drawRect(T, paint(PAPER, a))
        for i in range(1, 12):
            xx = T.left() + T.width() * i / 12
            c.drawLine(xx, T.top(), xx, T.bottom(), paint((214, 206, 190), 0.6 * a, stroke=2))
        off = (t * self.v) % 90.0
        yy = T.top() + off
        while yy < T.bottom():
            c.drawLine(T.left(), yy, T.right(), yy, paint((214, 206, 190), 0.5 * a, stroke=2))
            yy += 90.0
        # the trace: the pen's position s seconds ago lies s * v below the pen
        path = skia.Path()
        first = True
        n = 120
        for i in range(n + 1):
            d = self.tape_h * i / n
            ts = t - d / self.v
            if ts < self.t_in:
                break
            px = max(T.left() + 10, min(T.right() - 10, self.pos(ts)))
            if first:
                path.moveTo(px, y + 30 + d); first = False
            else:
                path.lineTo(px, y + 30 + d)
        c.save(); c.clipRect(T)
        if self.level_t is not None and t >= self.level_t:            # the level: the slow drift, dashed
            lv = skia.Path(); fst = True
            for i in range(n + 1):
                d = self.tape_h * i / n
                ts = t - d / self.v
                if ts < self.t_in:
                    break
                (lv.moveTo if fst else lv.lineTo)(self.drift(ts), y + 30 + d); fst = False
            lp = paint(FINK, 0.7 * a * ramp(t, self.level_t, 0.4), stroke=6); lp.setPathEffect(skia.DashPathEffect.Make([22, 16], 0))
            c.drawPath(lv, lp)
        c.drawPath(path, paint(ACC, 0.9 * a, stroke=8))
        c.restore()
        fade = _vgrad(0, T.bottom() - 160, 0, T.bottom(), [(*COTTON, 0.0), (*COTTON, 1.0)], None, a)
        c.drawRect(skia.Rect.MakeLTRB(T.left() - 4, T.bottom() - 160, T.right() + 4, T.bottom() + 2), fade)
        # the rule and the slider
        R = skia.Rect.MakeLTRB(x0, y - 18, x1, y + 18)
        c.drawRect(R.makeOffset(8, 14), paint(SH, 0.25 * a, blur=8))
        c.drawRect(R, paint(BRASS, a)); c.drawRect(R, paint(BRASS_DK, 0.7 * a, stroke=4))
        px = max(x0 + 60, min(x1 - 60, self.pos(t)))
        # the damper (dashpot): a cylinder fixed left of the rule, its rod to the slider
        dm = self.damp(t)
        cyl = skia.Rect.MakeLTRB(x0 - 420, y - 70, x0 - 60, y + 70)
        c.drawRect(cyl.makeOffset(10, 16), paint(SH, 0.3 * a, blur=8))
        c.drawRRect(skia.RRect.MakeRectXY(cyl, 24, 24), paint(_mix(STEEL, BRASS, 0.5), a))
        c.drawRRect(skia.RRect.MakeRectXY(cyl, 24, 24), paint(_mix(BRASS_DK, ACC, dm), a, stroke=8 + 6 * dm))
        c.drawRect(skia.Rect.MakeLTRB(cyl.right() - 70, y - 50, cyl.right() - 40, y + 50), paint(_mix(GHOST, ACC_LT, dm), a))
        rod = paint(STEEL_DK, a * (0.35 + 0.65 * dm), stroke=14)
        c.drawLine(cyl.right(), y, px - 70, y, rod)
        S = skia.Rect.MakeXYWH(px - 70, y - 64, 140, 128)
        c.drawRRect(skia.RRect.MakeRectXY(S.makeOffset(10, 16), 18, 18), paint(SH, 0.35 * a, blur=8))
        c.drawRRect(skia.RRect.MakeRectXY(S, 18, 18), paint(BRASS, a))
        c.drawRRect(skia.RRect.MakeRectXY(S, 18, 18), paint(BRASS_DK, a, stroke=6))
        c.drawLine(px, y + 30, px, y + 66, paint(FINK, a, stroke=8))           # the pen
        c.drawCircle(px, y + 68, 10, paint(ACC, a))


class CutTxt(kit.Txt):
    """kit Txt shown from t_in until t_cut exactly (no fade): a dated label that is REPLACED at t_cut by another (the new
    figure and its date land together; never a wrong date beside a figure)."""

    def __init__(self, text, x, y, size, t_in, t_cut, **k):
        super().__init__(text, x, y, size, t_in, **k)
        self.t_cut = t_cut

    def visible(self, t):
        return super().visible(t) and t < self.t_cut


# ====================================================================== stage 4 (chapter VI and the finale)
class Cushion(Item):
    """(6B) a small white tufted gaddi cushion seen from above (a BUFFER): cotton, four tufts, a peacock piping; it slides in
    from `off` over `slide` s at in_t (hidden before). (x, y) = centre. Cushion(x, y, w, h, t_in, in_t, off=(500, 0))"""
    z = 33

    def __init__(self, x, y, w, h, t_in, in_t, off=(500.0, 0.0), slide=0.6, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.in_t, self.off, self.slide = x, y, w, h, in_t, off, slide

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w - abs(self.off[0]), self.y - self.h - abs(self.off[1]),
                                  2 * self.w + 2 * abs(self.off[0]), 2 * self.h + 2 * abs(self.off[1]))

    def cues(self):
        return [("slide", self.in_t, 0.3, {})] if self.sfx and self.in_t > 0.1 else []

    def draw(self, c, res, t):
        if t < self.in_t:
            return
        u = ease_out_cubic(ramp(t, self.in_t, self.slide))
        a = self.fade(t) * clamp(u * 2.0)
        if a <= 0:
            return
        x = self.x + self.off[0] * (1 - u)
        y = self.y + self.off[1] * (1 - u)
        w, h = self.w, self.h
        R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        drop(c, R, 0.32 * a, 36, 26, rr=h * 0.22)
        c.drawRRect(skia.RRect.MakeRectXY(R, h * 0.22, h * 0.22), paint(COTTON_LT, a))
        c.drawRRect(skia.RRect.MakeRectXY(R, h * 0.22, h * 0.22),
                    _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 250, 0.35), (0, 0, 0, 0.0), (90, 70, 40, 0.16)], None, a))
        c.drawRRect(skia.RRect.MakeRectXY(R.makeInset(16, 16), h * 0.18, h * 0.18), paint(ACC_LT, 0.85 * a, stroke=10))
        for fx in (0.33, 0.67):                                            # tufts with soft puffs between them
            for fy in (0.35, 0.65):
                px, py = R.left() + w * fx, R.top() + h * fy
                c.drawCircle(px + 4, py + 6, 26, paint(COTTON_DK, 0.55 * a, blur=10))
                c.drawCircle(px, py, 12, paint((214, 206, 190), a))
                for ang in (0, 90, 180, 270):
                    r_ = math.radians(ang + 45)
                    c.drawLine(px, py, px + math.cos(r_) * 60, py + math.sin(r_) * 60, paint(COTTON_DK, 0.45 * a, stroke=4))


class Rod(Item):
    """(the finale) a straight rod (a thin bar from x0 along +x, thickness h, colour rgb): the part up to `base` is pale from
    t_in, the rest draws on from base to `length` over dur from draw_t (a line drawn over the market years). Sizes in world
    px (the finale draws it big enough to read in the whole-room view). Rod(x0, y, h, base, length, t_in, draw_t)"""
    z = 96

    def __init__(self, x0, y, h, base, length, t_in, draw_t, dur=1.2, rgb=BRASS, pale=None, dash=None, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x0, self.y, self.h, self.base, self.len, self.draw_t, self.dur = x0, y, h, base, length, draw_t, dur
        self.rgb, self.pale, self.dash = rgb, pale or _mix(rgb, BG, 0.55), dash

    def end_x(self):
        return self.x0 + self.len

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.h * 2, self.y - self.h * 2, self.x0 + self.len + self.h * 2, self.y + self.h * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.4)
        if a <= 0:
            return
        y, h = self.y, self.h
        c.drawRect(skia.Rect.MakeLTRB(self.x0, y - h / 2, self.x0 + self.base, y + h / 2), paint(self.pale, a))
        u = ease_in_out(ramp(t, self.draw_t, self.dur))
        if u > 0:
            xe = self.x0 + self.base + (self.len - self.base) * u
            p = paint(self.rgb, a)
            if self.dash:
                p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
                p.setStrokeWidth(h); p.setStyle(skia.Paint.kStroke_Style)
                c.drawLine(self.x0 + self.base, y, xe, y, p)
            else:
                c.drawRect(skia.Rect.MakeLTRB(self.x0 + self.base, y - h / 2, xe, y + h / 2), p)
        c.drawLine(self.x0 + self.base, y - h * 1.3, self.x0 + self.base, y + h * 1.3, paint(_mix(self.rgb, (255, 255, 255), 0.3), a, stroke=h * 0.35))


class Glint(Item):
    """(the finale) a brief sparkle at a world point: a soft warm glow and a four-point star that swell and fade over dur.
    r = the star's arm length in world px. Glint(x, y, t_in, r, dur=1.1)  (L038's, recoloured brass-warm)"""
    z = 96

    def __init__(self, x, y, t_in, r, dur=1.1, t_out=None, z=None, sfx=False, strength=1.0, rgb=(255, 230, 180)):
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
        c.drawCircle(self.x, self.y, r * 0.22, paint((255, 250, 236), 0.95 * e, blur=r * 0.10))
        p = paint((255, 246, 226), 0.9 * e, stroke=max(2.0, r * 0.07)); p.setStrokeCap(skia.Paint.kRound_Cap)
        for ang in (0, 90):
            ra = math.radians(ang + 20 * u)
            c.drawLine(self.x - math.cos(ra) * r, self.y - math.sin(ra) * r, self.x + math.cos(ra) * r, self.y + math.sin(ra) * r, p)


class GlowBox(Item):
    """(the finale) a soft glow laid over an area of the room (1A's rows): it swells in over 0.6 s from t_in, breathes
    gently, and fades from t_out. GlowBox(x0, y0, x1, y1, t_in, t_out=None, blur=300)  (L038's, recoloured)"""
    z = 95

    def __init__(self, x0, y0, x1, y1, t_in, t_out=None, blur=300.0, strength=0.55, z=None, rgb=(255, 214, 140),
                 core=(255, 236, 190)):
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


class HabitRail(Item):
    """(6B-6E) THE FOUR HABITS as a rail of four numbered cream slips side by side (a brass disc with the numeral, two
    rows of text): laid out from t_in with the numerals pale; a slip's text appears at its lit time (lit[k]; None = not
    yet) and its numeral fills with peacock enamel; the current habit `cur` reads in ink, earlier ones in muted ink.
    (x0, y) = the rail's left end, vertical centre. HabitRail(x0, y, w, h, t_in, rows, lit, cur)"""
    z = 41

    def __init__(self, x0, y, w, h, t_in, rows, lit, cur, gap=50.0, size=72, sub_size=66, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.w, self.h, self.rows, self.lit, self.cur, self.gap = x0, y, w, h, list(rows), list(lit), cur, gap
        self.size, self.sub_size = size, sub_size

    def slot(self, k):
        sw = (self.w - 3 * self.gap) / 4
        return self.x0 + k * (sw + self.gap), sw

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 100, self.y - self.h, self.w + 200, self.h * 2)

    def cues(self):
        lt = self.lit[self.cur]
        return [("pop", lt, 0.3, {})] if self.sfx and lt is not None and lt > self.t_in + 0.05 else []

    def _layout(self, res, k):
        sx, sw = self.slot(k)
        r = self.h * 0.237
        tx = sx + 36 + 2 * r + 22
        wmax = sx + sw - 24 - tx
        s1 = min(self.size, kit.fit(res, self.rows[k][0], wmax, "condb", 0.03))
        s2 = min(self.sub_size, kit.fit(res, self.rows[k][1], wmax, "condb", 0.03))
        return sx, sw, r, tx, s1, s2

    def texts_for_check(self, res, t=None):
        out = []
        for k in range(4):
            sx, sw, r, tx, s1, s2 = self._layout(res, k)
            out.append((str(k + 1), r * 1.55, "fig", (sx + 36 + r, self.y + r * 0.52)))
            lt = self.lit[k]
            if lt is not None and (t is None or t >= lt):
                for s, sz, yb in ((self.rows[k][0], s1, self.y - 8), (self.rows[k][1], s2, self.y + s2 * 1.12)):
                    w = kit.text_width(res, s, sz, "condb", 0.03)
                    out.append((s, sz, "condb", (tx + w / 2, yb)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for k in range(4):
            sx, sw, r, tx, s1, s2 = self._layout(res, k)
            lt = self.lit[k]
            v = ramp(t, lt, 0.3) if lt is not None else 0.0
            R = skia.Rect.MakeXYWH(sx, self.y - self.h / 2, sw, self.h)
            draw_slip(c, R, a, 0.65 + 0.35 * v, pin=False)
            if k == self.cur and v > 0:
                c.drawRect(R.makeInset(10, 10), paint(ACC_LT, 0.9 * a * v, stroke=8))
            cx, cy = sx + 36 + r, self.y
            c.drawCircle(cx + 6, cy + 10, r * 1.04, paint(SH, 0.28 * a, blur=8))
            c.drawCircle(cx, cy, r, paint(_mix(GHOST, BRASS, 0.35 + 0.65 * v), a))
            c.drawCircle(cx, cy, r * 0.86, paint(_mix((226, 220, 206), ACC, v), a))
            c.drawCircle(cx, cy, r, paint(_mix(GHOST, BRASS_DK, v), a, stroke=6))
            draw_text(c, res, str(k + 1), cx, cy + r * 0.52, r * 1.55, "fig", _mix((180, 172, 156), (246, 240, 224), v), a, 0.0, "center")
            if v > 0:
                ink = INK if k == self.cur else MUTE
                draw_text(c, res, self.rows[k][0], tx, self.y - 8, s1, "condb", ink, a * v, 0.03, "left")
                draw_text(c, res, self.rows[k][1], tx, self.y + s2 * 1.12, s2, "condb", ACC_DK if k == self.cur else MUTE, a * v,
                          0.03, "left")


class CutNum(kit.Num):
    """(6C) a fact (kit Num) that lands at once and is shown until t_cut exactly (no fade): a dated figure REPLACED at t_cut
    by another (the row steps back from the 2026 low to 23 Dec; never a wrong date beside a figure). Same arguments as
    kit.Num plus t_cut."""

    def __init__(self, *a, t_cut=None, **k):
        super().__init__(*a, **k)
        self.t_cut = t_cut

    def visible(self, t):
        return super().visible(t) and (self.t_cut is None or t < self.t_cut)
