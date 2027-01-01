"""L042_india_salary: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE PLATFORMS AT 7:40. A suburban railway station seen from STRAIGHT ABOVE in low morning sun: six long ISLAND
PLATFORMS of weathered grey cement tiles (one per chapter; rows go DOWN; odd rows run left -> right, even rows right -> left),
each edged along both sides by a coping band, a white edge line and a mustard tactile strip; between the platforms the TRACK
(dark ballast, grey concrete sleepers, two bright rails): the bottom of the frame at the station zoom, under the burned
captions. At each row's end a steel FOOTBRIDGE (chequer-plate deck, railings) crosses the track to the next platform (the turn
between chapters walks over it). On the platform floor, PAINTED MARKINGS carry the data: boarding squares with simple standing
figures in the sign-painter's style (the people), queue lanes, arrows, type in white paint, key figures in black on yellow
painted blocks (the station-board yellow). Between the stations: cast-iron benches, a steel drinking-water cooler, a parcel
handcart with jute sacks, bundles of newspapers tied with twine, a stand of red fire buckets, the canopy's cast-iron pillars.
At each row's start a blue ENAMEL PLATFORM BOARD (J: the chapter's numeral, title and sub; the numeral lights yellow as its
chapter starts); at each row's end a black TRAIN-INDICATOR BOARD (U: the payoff slides in as white tin plates).
THE UNIT: ONE FIGURE = 1 IN 100 WORKERS (about 62 lakh people: 61.6 crore / 100, COMPUTED). Each figure is painted in its
world's colour once named: SALARIED blue, SELF-EMPLOYED terracotta, CASUAL green (meaning); unlit figures are pale outlines.
Stations are built from PHYSICAL OBJECTS THAT MOVE AND CHANGE (figures that light and walk into lanes, yellow blocks that slide,
card tickets punched when their question is answered, calendar pages, a cash tin, scales); manila LABELS carry sources only;
RECREATION cards (Karma serif) quote only real words. ONE accent: SIGNAL YELLOW (the key figure, the mark, the lit numeral).

Fonts (fonts/<role>.ttf, see fonts/LICENSES.txt; all SIL OFL 1.1): fig = Kanit Bold (hero figures; caps 0.644; ₹ ≈ × · – → ½ ≠),
head = Kanit SemiBold (headings, boards), cond / labelm = Amiko Regular, condb / label = Amiko Bold (labels, notes; caps 0.696;
₹ ≈ × · – ½ ≠; NO →), serif / serifb = Karma Regular / SemiBold (tickets, RECREATION cards; caps 0.677; NO →).

Written for L042 (stage 1):
    plat_tex / ballast_tex / tactile_tex / chequer_tex   periodic textures (numpy + an offscreen skia surface, built once a
                  process; tiled with drawImageRect, never a shader)
    PlatformBoard the whole world (platforms, edges, tracks, footbridges, pillars, props, station zones, the J enamel boards,
                  the U indicator boards, the legend); far away one cached image; base(c, res, rect, t) redraws the plain board
    MorningLight  low morning sun: warm pools over the stations, the pillars' long cool shadows between them
    draw_figure   one painted standing figure (pictogram): outline (unlit) or filled in a world's colour
    FigureGrid    a grid of boarding squares with one figure each: per-cell colour and lit time, a wave, "?" on the unlit, a
                  slide of cells to new places (keys), dim
    FigureLane    a painted queue lane whose figures step in one by one (two rows), label lit on its word, a tint for a sub-part
    SignBlock     a yellow painted block with black type (the hook's ₹22,699 A MONTH); slides / scales along keys
    PaintBlock    a yellow painted patch rolled on at t_in (a figure Land sits on it; "?" before its word)
    Ticket        a card ticket (Edmondson style) printed with an OPEN QUESTION; its lines lit on their word; punch_t clips it
                  (a notch, a hole, a yellow tick): the question is answered
    TicketRack    a teak ticket rack (the booking window's case) that holds the tickets
    MonthPage     a calendar month page (salaried: pay for the preceding calendar month)
    DayStrip      a strip of 30 day cells (self-employed: gross earnings in the last 30 days)
    DaySheet      one tear-off day sheet (casual labour: earnings per day worked)
    CashTin       a steel cash tin from above (self-employed), lid open, coins as plain discs
    PaySlip       a generic pay slip (ILLUSTRATION: grey rows, no invented words)
    Dial          a scale's dial with its own unit on its face (three dials: three units, never one scale)
    StrikeMark    a yellow strike through a sign (the "+" that cannot be)
    MiniGrid      a small 10 x 10 of figures, n lit in a colour on a word (cities vs villages)
Copied from L041 (recoloured / restyled): Slip (a manila label), Inlay (paint), LitTxt, RecCard, Rule, Arrow, Bracket, Ring,
    Ping, wrap_words, BoardBand, Veil, Flash, NumeralLit (the J enamel numeral lit yellow), type_fade, Disclaimer, SlipPale;
    PayoffBoard is now the U indicator board's sliding tin plates.
Written for L042 (stage 2, chapters II-III; at the END of this file):
    AvgDemo       2A's ILLUSTRATION: painted earners with bars and a dashed average line computed from the bars' current heights
    PBar          a painted bar / column rolled on (horizontal or vertical, up or down; hatched ext part; inner label lit on its
                  word; a lane laid out on arrival, lane_out fades it; pulse, tint)
    TileMarks     a ratio as copies of the shorter bar laid along the longer one (yellow outlines, a dashed remainder)
    BoxMark / VBracket / Dot   a yellow rectangle drawn on / a vertical bracket / a data point that pops
    Hatch         a hatched zone (e.g. 2025: new survey design); pulse_t flares it
    MiniBoard     a small indicator board: plates slide in; an EMPTY slot can be marked (what is not published)
    CellBar       100 cells (1 % each), fractional groups filled in their colours
    FanBand       a translucent band joining a span of one bar to a span of another (who holds what)
    Loupe         a magnifier that re-draws given segments magnified (widths kept: a hair's gap shows)
    LitTxt2       ghost -> white on its word -> yellow when named
Written for L042 (stage 3, chapters IV-V; at the END of this file):
    draw_person / PersonFig   a station-sign person (skirt=True: the usual sign for women; same colour, size, pose)
    ClockFace     a round station clock lying on the platform; its hands sweep from spin_t (hours being counted)
    CellSquare    a 100-cell square (10 x 10, 1 cell = 1 %), fractional fill painted in row by row
    draw_form / ReturnForm    a generic printed form (ILLUSTRATION: grey rows, no words), one row boxed at box_t
    LetterOut     a manila envelope; a generic letter (grey rows, a signature line) slides out at slide_t
    PlatformMirror  the platform's convex safety mirror: a reflection (a form or a stack of slips) fades in, a glint sweeps
    BookingWindow a teak booking-office window (arched grille, counter slot) with a blue enamel sign
    SlipStack     returns lying edge to edge as a horizontal bar (one scale); part=(length, t, rgb) tints a sub-part
    DatePlate     a small steel plate; its date painted white at lit_t (empty before)
Written for L042 (stage 4, chapter VI and the finale; at the END of this file):
    RackTicket    a small card ticket for 5F's teak rack (a numbered box, the question in Karma); slides into its slot; a yellow
                  edge while its question is asked
    HabitBoard    a small blue enamel board of three habits (gerunds, one or two lines each), each lit on its word; a yellow
                  numeral ring while it is the habit being said
    Newspaper     a generic folded newspaper (ILLUSTRATION: a masthead bar, grey headline bars, a picture box, grey rows; no text);
                  a yellow strike painted across it at strike_t
    TickLine      a small yellow tick painted on beside a line lit on its word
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


# ====================================================================== palette (a suburban station in low morning sun)
BG = (18, 20, 22)                 # beyond the station
PLAT = (92, 90, 86)               # the platforms: weathered grey cement tiles (warm)
PLAT_DK = (66, 68, 70)
PLAT_LT = (112, 113, 113)
GROUT = (58, 59, 60)
COPING = (128, 126, 120)          # the coping slabs along the platform edge
EDGE_W = (232, 230, 220)          # the white edge line
TACTILE = (168, 144, 72)          # the mustard tactile strip (a material, not the accent)
BALLAST = (52, 50, 48)
SLEEPER = (124, 121, 114)
RAIL = (150, 152, 156)
RAIL_LT = (226, 228, 232)
STEEL = (176, 180, 184)
IRON = (30, 32, 34)
TEAK = (116, 74, 42)
TEAK_LT = (156, 104, 62)
JUTE = (170, 138, 88)
ENAMEL = (26, 70, 148)            # the J boards (blue enamel)
ENAMEL_W = (240, 240, 236)
INDIC = (20, 21, 23)              # the U indicator board
FIREBKT = (196, 52, 40)
CARD = (232, 218, 180)            # manila labels
CARD_SH = (196, 178, 136)
PAPER = (246, 242, 230)           # printed cards / recreations
INK = (30, 30, 32)                # type on labels / paper
MUTE = (100, 96, 88)              # notes on labels
FINK = (240, 238, 230)            # white paint type on the platform
FMUTE = (200, 200, 192)           # small notes on the platform
GHOST = (122, 124, 124)           # an unlit painted label (laid out, not readable)
ACC = (250, 206, 40)              # THE accent: SIGNAL YELLOW (the key figure, the mark, the lit numeral)
ACC_LT = (250, 206, 40)           # the accent as a fill (yellow painted blocks)
ACC_DK = (134, 94, 0)             # the accent as type on cream paper
ON_ACC = (26, 26, 28)             # black type on the yellow blocks
HILITE = (255, 232, 120)          # a pale yellow marker band on paper (dark type on top)
SAL = (92, 160, 238)              # SALARIED (regular wage / salaried): blue paint
SE = (228, 118, 82)               # SELF-EMPLOYED: terracotta paint
CAS = (104, 196, 124)             # CASUAL LABOUR: green paint
SAL_DK, SE_DK, CAS_DK = (30, 86, 160), (160, 64, 34), (36, 120, 60)   # the same hues as type on paper
WORLD_RGB = dict(sal=SAL, se=SE, cas=CAS)
UNLIT = (150, 152, 150)           # an unlit figure's outline
UNLIT_FILL = (208, 206, 198)      # (stage-1 review) an unlit figure painted in pale paint (filled: reads at small sizes)
SH = (6, 6, 8)                    # shadow colour
SH_DX, SH_DY = 0.62, 0.34         # the low sun from the left (east): shadows fall right and a little down

# ====================================================================== geometry (world px; a 16:9 frame at zoom z = 3840/z x 2160/z)
NROW, NCOL = 6, 6                  # six platforms (chapters), six stations per platform
RY = 3000.0                        # row pitch (rows go DOWN: one platform per chapter)
CX = 5400.0                        # station pitch along a row
SW_W, SW_H = 3660.0, 1580.0        # a station's content box: x +- 1830, y - 800 .. y + 780
RUN_Y0, RUN_Y1 = -1150.0, 960.0    # a platform's floor, relative to its row's y (the track above and below)
EDGE_B = 190.0                     # the edge band (coping, white line, tactile strip) along each long side
TRACK_Y = 1405.0                   # the middle of the track under row ch (the turn crosses it on the footbridge)
PLATE_W, PLATE_H = 3600.0, 1500.0  # the J enamel boards / U indicator boards
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the end bays: -5400 and 32,400
RUN_X0, RUN_X1 = X_LEFT - 2700.0, X_RIGHT + 2700.0     # where each platform starts and ends
BRIDGE_W = 1500.0                  # the footbridge deck (at the row's end bay)
EXTENT = (RUN_X0 - 1500.0, RUN_Y0 - 1300.0, RUN_X1 + 1500.0, (NROW - 1) * RY + TRACK_Y + 1400.0)
_TEX = {}


def row_y(ch):
    return (ch - 1) * RY


def wood_y(ch):
    """the middle of the track under row ch (the turn crosses it; named as in L040 / L041's scaffold)"""
    return row_y(ch) + TRACK_Y


# ====================================================================== helpers (from L040 / L041)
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

# ====================================================================== textures

def plat_tex():
    """the platform: weathered grey cement tiles (300 px squares, grout lines, a tone per tile, fine speckle, faint
    stains); periodic 600 px (2 x 2 tiles) drawn at tile = 600 world px"""
    if "plat" in _TEX:
        return _TEX["plat"]
    n = 600
    lo = _periodic_noise(n, 40, 101)
    hi = _periodic_noise(n, 0.9, 102)
    md = _periodic_noise(n, 6, 103)
    yy, xx = np.mgrid[0:n, 0:n]
    tile = (xx // 300) + 2 * (yy // 300)
    tone = np.array([0.0, 0.045, -0.035, 0.02])[tile]
    arr = np.zeros((n, n, 4), np.uint8)
    for i in range(3):
        v = PLAT[i] * (1 + tone + 0.05 * lo + 0.05 * hi + 0.025 * md)
        arr[..., i] = np.clip(v, 0, 255).astype(np.uint8)
    g = ((xx % 300) < 5) | ((yy % 300) < 5)
    for i in range(3):
        arr[..., i] = np.where(g, np.clip(GROUT[i] * (1 + 0.05 * hi), 0, 255), arr[..., i]).astype(np.uint8)
    arr[..., 3] = 255
    _TEX["plat"] = _rgba_img(arr)
    return _TEX["plat"]


def ballast_tex():
    """the track bed: dark ballast stones (angular polygons, periodic 512 px)"""
    if "ballast" in _TEX:
        return _TEX["ballast"]
    n = 512
    rng = np.random.default_rng(111)
    base = np.zeros((n, n, 4), np.uint8)
    lo = _periodic_noise(n, 30, 112)
    for i in range(3):
        base[..., i] = np.clip(BALLAST[i] * (1 + 0.12 * lo), 0, 255).astype(np.uint8)
    base[..., 3] = 255

    def stones(cc):
        for _ in range(900):
            x, y = rng.uniform(0, n), rng.uniform(0, n)
            r = rng.uniform(6, 15)
            g = rng.uniform(0.55, 1.35)
            col = tuple(int(clamp(BALLAST[i] * g / 255.0) * 255) for i in range(3))
            k = rng.integers(5, 8)
            ang = rng.uniform(0, 2 * math.pi)
            pts = [(math.cos(ang + 2 * math.pi * j / k) * r * rng.uniform(0.6, 1.0),
                    math.sin(ang + 2 * math.pi * j / k) * r * rng.uniform(0.6, 1.0)) for j in range(k)]
            for ox in (-n, 0, n):
                for oy in (-n, 0, n):
                    if -2 * r < x + ox < n + 2 * r and -2 * r < y + oy < n + 2 * r:
                        p = skia.Path(); p.moveTo(x + ox + pts[0][0], y + oy + pts[0][1])
                        for (px, py) in pts[1:]:
                            p.lineTo(x + ox + px, y + oy + py)
                        p.close()
                        cc.drawPath(p, paint(col, 1.0))
                        cc.drawPath(p, paint((10, 10, 10), 0.35, stroke=1.5))
    st = _surface_img(n, stones)
    a = st[..., 3:4].astype(np.float32) / 255.0
    base[..., :3] = (base[..., :3] * (1 - a) + st[..., :3] * a).astype(np.uint8)
    _TEX["ballast"] = _rgba_img(base)
    return _TEX["ballast"]


def tactile_tex():
    """the tactile strip: mustard tiles with rows of raised dots (periodic 240 px)"""
    if "tactile" in _TEX:
        return _TEX["tactile"]
    n = 240

    def dots(cc):
        cc.clear(skia.Color(*TACTILE, 255))
        for i in range(4):
            for j in range(4):
                x, y = 30 + i * 60, 30 + j * 60
                cc.drawCircle(x + 2, y + 3, 17, paint((70, 56, 20), 0.55))
                cc.drawCircle(x, y, 16, paint((200, 176, 100), 1.0))
                cc.drawCircle(x - 4, y - 4, 7, paint((230, 212, 150), 0.6))
        cc.drawRect(skia.Rect.MakeXYWH(0, 0, n, n), paint((90, 74, 30), 0.7, stroke=4))
    arr = _surface_img(n, dots)
    arr[..., 3] = 255
    _TEX["tactile"] = _rgba_img(arr)
    return _TEX["tactile"]


def chequer_tex():
    """the footbridge deck: steel chequer plate (periodic 160 px)"""
    if "chequer" in _TEX:
        return _TEX["chequer"]
    n = 160

    def ch(cc):
        cc.clear(skia.Color(112, 116, 120, 255))
        for i in range(4):
            for j in range(4):
                x, y = 20 + i * 40, 20 + j * 40
                ang = 45 if (i + j) % 2 == 0 else -45
                cc.save(); cc.translate(x, y); cc.rotate(ang)
                cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-14, -4, 28, 8), 4, 4), paint((160, 164, 168), 1.0))
                cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-14, 1, 28, 3), 2, 2), paint((60, 62, 66), 0.6))
                cc.restore()
    arr = _surface_img(n, ch)
    arr[..., 3] = 255
    _TEX["chequer"] = _rgba_img(arr)
    return _TEX["chequer"]


def _fill_tex(c, R, img, tile, a=1.0, off=None):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(clamp(a))
    _tile(c, img, R, tile, p, off=off or (R.left(), R.top()))


# ====================================================================== the painted figure (the unit)

def draw_figure(c, x, y, h, fill=None, a=1.0, outline=UNLIT, lit=0.0, q=0.0, res=None, lw=None):
    """One painted standing figure (a sign-painter's pictogram), centred on (x, y), h tall. fill = a world's colour (None:
    an unlit outline). lit (0..1) cross-fades the outline into the fill. q (0..1) paints a small '?' over an unlit figure."""
    if a <= 0:
        return
    hr = h * 0.12                                    # head radius
    top = y - h / 2
    hx, hy = x, top + hr
    bt = top + 2 * hr + h * 0.04                     # shoulders
    bb = bt + h * 0.42                               # hips
    sw, hw = h * 0.40, h * 0.30                      # shoulder / hip width
    body = skia.Path()                               # a torso that narrows to the hips, rounded shoulders
    body.moveTo(x - sw / 2 + h * 0.06, bt)
    body.lineTo(x + sw / 2 - h * 0.06, bt)
    body.quadTo(x + sw / 2, bt, x + sw / 2, bt + h * 0.06)
    body.lineTo(x + hw / 2, bb)
    body.lineTo(x - hw / 2, bb)
    body.lineTo(x - sw / 2, bt + h * 0.06)
    body.quadTo(x - sw / 2, bt, x - sw / 2 + h * 0.06, bt)
    body.close()
    legs = skia.Path()
    lg = h * 0.125
    for sx in (-1, 1):
        x0 = x + sx * h * 0.018
        legs.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(min(x0, x0 + sx * lg), bb - h * 0.02, max(x0, x0 + sx * lg),
                                                               y + h / 2), lg * 0.45, lg * 0.45))
    arms = skia.Path()
    aw = h * 0.085
    for sx in (-1, 1):
        ax0 = x + sx * (sw / 2 + h * 0.03)
        p_ = skia.Path()
        p_.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(ax0 - aw / 2, bt + h * 0.02, ax0 + aw / 2, bt + h * 0.38),
                                          aw * 0.5, aw * 0.5))
        p_.transform(skia.Matrix.RotateDeg(-sx * 7, skia.Point(ax0, bt)))
        arms.addPath(p_)
    u = clamp(lit) if fill is not None else 0.0
    if u < 1:
        p = paint(outline, a * (1 - u) * 0.95, stroke=lw or max(2.4, h * 0.045))
        c.drawCircle(hx, hy, hr, p)
        c.drawPath(body, p); c.drawPath(legs, p); c.drawPath(arms, p)
    if u > 0:
        p = paint(fill, a * u)
        c.drawCircle(hx, hy, hr, p)
        c.drawPath(body, p); c.drawPath(legs, p); c.drawPath(arms, p)
    if q > 0 and res is not None and u < 1:
        draw_text(c, res, "?", x, bt + h * 0.34, h * 0.40, "head", FINK, a * q * 0.9, 0.0, "center")


# ====================================================================== the world

class PlatformBoard(Item):
    """THE PLATFORMS AT 7:40, the whole world (see the module docstring).
    PlatformBoard(stations=[(x, y, code)], ulabels=[(x, y, code)], jlabels=[(x, y, numeral, title, sub, code)],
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
            key = ("platboard", id(self), cs)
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
    def _track(self, c, rect, y0, y1, k):
        """the track bed between two platforms: ballast, concrete sleepers, two rails (running along x)"""
        T = skia.Rect.MakeLTRB(RUN_X0 - 1500, y0, RUN_X1 + 1500, y1)
        Ti = skia.Rect.MakeLTRB(max(rect.left(), T.left()), max(rect.top(), T.top()),
                                min(rect.right(), T.right()), min(rect.bottom(), T.bottom()))
        if Ti.width() <= 0 or Ti.height() <= 0:
            return
        _tile(c, ballast_tex(), Ti, 700.0, skia.Paint(), off=(0.0, T.top()))
        mid = (y0 + y1) / 2
        g0, g1 = mid - 250, mid + 250                          # the rails (broad gauge, to the eye)
        if k > 0.04:
            x = math.floor(Ti.left() / 240.0) * 240.0
            while x < Ti.right() + 240:                        # concrete sleepers, every 240 px
                S = skia.Rect.MakeLTRB(x - 55, g0 - 150, x + 55, g1 + 150)
                c.drawRect(S.makeOffset(10, 8), paint(SH, 0.45, blur=8))
                c.drawRect(S, paint(SLEEPER, 1.0))
                c.drawRect(skia.Rect.MakeLTRB(S.left(), S.top(), S.right(), S.top() + 16), paint((150, 146, 138), 0.7))
                x += 240.0
        else:
            c.drawRect(skia.Rect.MakeLTRB(Ti.left(), g0 - 150, Ti.right(), g1 + 150), paint(_mix(BALLAST, SLEEPER, 0.45), 1.0))
        for gy in (g0, g1):
            c.drawRect(skia.Rect.MakeLTRB(Ti.left(), gy + 10, Ti.right(), gy + 34), paint(SH, 0.55, blur=6))
            c.drawRect(skia.Rect.MakeLTRB(Ti.left(), gy - 22, Ti.right(), gy + 22), paint(RAIL, 1.0))
            c.drawRect(skia.Rect.MakeLTRB(Ti.left(), gy - 9, Ti.right(), gy + 7), paint(RAIL_LT, 0.95))
        # the platform walls' shadow falls onto the ballast at both sides
        c.drawRect(skia.Rect.MakeLTRB(Ti.left(), y0, Ti.right(), y0 + 150), _vgrad(0, y0, 0, y0 + 150, [(0, 0, 0, 0.55), (0, 0, 0, 0)]))
        c.drawRect(skia.Rect.MakeLTRB(Ti.left(), y1 - 90, Ti.right(), y1), _vgrad(0, y1 - 90, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 0.45)]))

    def _edge(self, c, rect, Rn, top, k):
        """an edge band along a long side: coping slabs at the very edge, the white line, the tactile strip inside"""
        if top:
            cop = skia.Rect.MakeLTRB(Rn.left(), Rn.top(), Rn.right(), Rn.top() + 70)
            wl = skia.Rect.MakeLTRB(Rn.left(), Rn.top() + 70, Rn.right(), Rn.top() + 92)
            tac = skia.Rect.MakeLTRB(Rn.left(), Rn.top() + 110, Rn.right(), Rn.top() + EDGE_B)
        else:
            cop = skia.Rect.MakeLTRB(Rn.left(), Rn.bottom() - 70, Rn.right(), Rn.bottom())
            wl = skia.Rect.MakeLTRB(Rn.left(), Rn.bottom() - 92, Rn.right(), Rn.bottom() - 70)
            tac = skia.Rect.MakeLTRB(Rn.left(), Rn.bottom() - EDGE_B, Rn.right(), Rn.bottom() - 110)
        for R_ in (cop, wl, tac):
            if not _rect_hit(R_, rect):
                continue
            Ri = skia.Rect.MakeLTRB(max(rect.left(), R_.left()), R_.top(), min(rect.right(), R_.right()), R_.bottom())
            if R_ is cop:
                c.drawRect(Ri, paint(COPING, 1.0))
                if k > 0.05:
                    x = math.floor(Ri.left() / 600.0) * 600.0
                    while x < Ri.right():
                        c.drawLine(x, R_.top(), x, R_.bottom(), paint(GROUT, 0.8, stroke=5))
                        x += 600.0
            elif R_ is wl:
                c.drawRect(Ri, paint(EDGE_W, 0.92))
            else:
                if k > 0.05:
                    _tile(c, tactile_tex(), Ri, 80.0, skia.Paint(), off=(0.0, R_.top()))
                else:
                    c.drawRect(Ri, paint(TACTILE, 1.0))

    def _static(self, c, res, rect, k):
        c.drawRect(rect, paint(BG, 1.0))
        for ch in range(1, NROW + 1):
            y = row_y(ch)
            # the track below this platform (and above the first)
            for (ty0, ty1) in ((y + RUN_Y1, y + RY + RUN_Y0),) + (((self.rect.top(), y + RUN_Y0),) if ch == 1 else ()):
                if _rect_hit(rect, skia.Rect.MakeLTRB(rect.left(), ty0, rect.right(), min(ty1, self.rect.bottom()))):
                    self._track(c, rect, ty0, min(ty1, self.rect.bottom()), k)
            Rn = skia.Rect.MakeLTRB(RUN_X0, y + RUN_Y0, RUN_X1, y + RUN_Y1)
            if not _rect_hit(rect, Rn.makeOutset(300, 300)):
                continue
            Ri = skia.Rect.MakeLTRB(max(rect.left(), Rn.left()), max(rect.top(), Rn.top()),
                                    min(rect.right(), Rn.right()), min(rect.bottom(), Rn.bottom()))
            if Ri.width() > 0 and Ri.height() > 0:
                _tile(c, plat_tex(), Ri, 600.0, skia.Paint(), off=(0.0, Rn.top()))
            # the platform's ends: a ramp down (darker, hatched)
            for ex in (Rn.left(), Rn.right()):
                E_ = skia.Rect.MakeLTRB(ex - 20, Rn.top(), ex + 20, Rn.bottom())
                if _rect_hit(E_, rect):
                    c.drawRect(E_.makeOutset(60, 0), paint(SH, 0.5, blur=30))
            self._edge(c, rect, Rn, True, k)
            self._edge(c, rect, Rn, False, k)
            # the footbridge from this platform's end down to the next platform's start
            bx = self._bridge_x(ch)
            if bx is not None:
                self._bridge(c, rect, bx, y + RUN_Y1 - 260, y + RY + RUN_Y0 + 260, k)
        # stations: a faint painted zone (dashed white outline) under each, its code painted small at the bottom left
        for (x, y, code) in self.stations:
            B = skia.Rect.MakeLTRB(x - 1900, y - 860, x + 1900, y + 840)
            if not _rect_hit(rect, B.makeOutset(100, 100)):
                continue
            c.drawRect(B, paint(PLAT_LT, 0.10))
            p = paint(EDGE_W, 0.30, stroke=10); p.setPathEffect(skia.DashPathEffect.Make([70.0, 46.0], 0))
            c.drawRect(B, p)
            if res is not None and k > 0.05:
                draw_text(c, res, code, B.right() - 60, B.bottom() - 96, 64, "head", EDGE_W, 0.34, 0.06, "right")
        for (x, y, h1, h2, ch, p_) in self.props:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - 1100, y - 1100, 2200, 2200)):
                self._prop(c, x, y, h1, h2, k)
        if res is not None:
            for (x, y, code) in self.ulabels:
                if _rect_hit(rect, skia.Rect.MakeXYWH(x - PLATE_W, y - PLATE_H, 2 * PLATE_W, 2 * PLATE_H)):
                    self._indicator(c, x, y)
            for (x, y, num, title, sub, code) in self.jlabels:
                if _rect_hit(rect, skia.Rect.MakeXYWH(x - PLATE_W, y - PLATE_H, 2 * PLATE_W, 2 * PLATE_H)):
                    self._enamel(c, skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H))
                    self._jplate(c, res, x, y, num, title, sub)
            L_ = self.legend_rect
            if self.legend and _rect_hit(rect, L_.makeOutset(200, 200)):
                self._enamel(c, L_, rr=14)
                for i, s in enumerate(self.legend):
                    sz = (120, 96, 84)[min(i, 2)]
                    draw_text(c, res, s, L_.left() + 110, L_.top() + 200 + i * 215,
                              min(sz, kit.fit(res, s, L_.width() - 220, "head" if i == 0 else "condb", 0.04)),
                              "head" if i == 0 else "condb", ACC if i == 0 else ENAMEL_W, 0.95, 0.04, "left")

    @staticmethod
    def _bridge_x(ch):
        """x of the footbridge from platform ch to platform ch + 1 (at its row's end bay), None for the last platform"""
        if ch >= NROW:
            return None
        return X_RIGHT if ch % 2 == 1 else X_LEFT

    def _bridge(self, c, rect, x, y0, y1, k):
        """a steel footbridge seen from above: chequer-plate deck, a railing on each side, its shadow on the track"""
        R = skia.Rect.MakeLTRB(x - BRIDGE_W / 2, y0, x + BRIDGE_W / 2, y1)
        if not _rect_hit(R.makeOutset(300, 300), rect):
            return
        c.drawRect(R.makeOffset(220 * SH_DX, 220 * SH_DY), paint(SH, 0.55, blur=40))
        if k > 0.06:
            _tile(c, chequer_tex(), R, 160.0, skia.Paint(), off=(R.left(), R.top()))
        else:
            c.drawRect(R, paint((112, 116, 120), 1.0))
        c.drawRect(R, _vgrad(R.left(), 0, R.right(), 0, [(255, 240, 210, 0.10), (0, 0, 0, 0.0), (0, 0, 0, 0.18)]))
        for sx in (R.left() - 30, R.right() + 30):
            c.drawRect(skia.Rect.MakeLTRB(sx - 24, y0 - 60, sx + 24, y1 + 60), paint((70, 74, 78), 1.0))
            c.drawRect(skia.Rect.MakeLTRB(sx - 24, y0 - 60, sx - 6, y1 + 60), paint((150, 154, 160), 0.8))
            if k > 0.05:
                yy = y0
                while yy < y1:
                    c.drawCircle(sx, yy, 20, paint(IRON, 1.0))
                    yy += 300.0

    def _frame(self, c, R, rr=12, rgb=None):
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOffset(50 * SH_DX, 50 * SH_DY), rr, rr), paint(SH, 0.5, blur=26))
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(36, 36), rr + 12, rr + 12), paint(rgb or IRON, 1.0))

    def _enamel(self, c, R, rr=18):
        """a blue enamel board with a white border and four screws (laid flat for the camera)"""
        self._frame(c, R, rr, (40, 42, 46))
        c.drawRRect(skia.RRect.MakeRectXY(R, rr, rr), paint(ENAMEL, 1.0))
        c.drawRRect(skia.RRect.MakeRectXY(R, rr, rr), _vgrad(R.left(), R.top(), R.right(), R.bottom(),
                                                            [(255, 255, 255, 0.16), (0, 0, 0, 0.0), (0, 0, 0, 0.22)]))
        c.drawRRect(skia.RRect.MakeRectXY(R.makeInset(40, 40), rr, rr), paint(ENAMEL_W, 0.95, stroke=16))
        for (sx, sy) in ((R.left() + 90, R.top() + 90), (R.right() - 90, R.top() + 90), (R.left() + 90, R.bottom() - 90),
                         (R.right() - 90, R.bottom() - 90)):
            c.drawCircle(sx, sy, 22, paint((200, 204, 210), 1.0))
            c.drawLine(sx - 14, sy, sx + 14, sy, paint((90, 94, 100), 1.0, stroke=5))

    def _indicator(self, c, x, y):
        """the train-indicator board: black, with three empty slots for tin plates (the payoff slides in)"""
        R = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
        self._frame(c, R, 10, (74, 76, 80))
        c.drawRRect(skia.RRect.MakeRectXY(R, 10, 10), paint(INDIC, 1.0))
        c.drawRRect(skia.RRect.MakeRectXY(R, 10, 10), _vgrad(R.left(), R.top(), R.right(), R.bottom(),
                                                            [(255, 255, 255, 0.07), (0, 0, 0, 0.0), (0, 0, 0, 0.2)]))
        for yb in (y - 80 - 380, y - 80 + 20, y - 80 + 400):
            S = skia.Rect.MakeLTRB(R.left() + 130, yb - 150, R.right() - 130, yb + 150)
            c.drawRect(S, paint((8, 8, 9), 1.0))
            c.drawRect(S, paint((60, 62, 66), 0.8, stroke=6))

    def _jplate(self, c, res, x, y, num, title, sub):
        R = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
        draw_text(c, res, num, R.left() + 230, y + 300, 640, "fig", (150, 170, 210), 0.95, 0.0, "left")   # dim, before it lights
        tx = R.left() + 230 + kit.text_width(res, num, 640, "fig", 0.0) + 170
        wmax = R.right() - 180 - tx
        s1 = min(230, kit.fit(res, title, wmax, "head", 0.02))
        draw_text(c, res, title, tx, y + 10, s1, "head", ENAMEL_W, 0.97, 0.02, "left")
        s2 = min(100, kit.fit(res, sub, wmax, "condb", 0.05))
        draw_text(c, res, sub, tx, y + 230, s2, "condb", (200, 214, 240), 0.92, 0.05, "left")

    def _prop(self, c, x, y, h1, h2, k):
        """things on the platform between the stations: a cast-iron bench, a steel water cooler, a parcel handcart with jute
        sacks, bundles of newspapers, a stand of red fire buckets; each with a canopy pillar nearby"""
        # the canopy pillars (a pair, round cast-iron columns seen from above)
        for (px, py) in ((x - 380, y - 760), (x + 380, y + 560)):
            c.drawCircle(px + 60, py + 30, 92, paint(SH, 0.5, blur=18))
            c.drawCircle(px, py, 90, paint((44, 46, 50), 1.0))
            c.drawCircle(px, py, 60, _rgrad(px - 20, py - 20, 80, [(120, 124, 130), (50, 52, 56)]))
        if h1 < 0.22:                                         # a cast-iron bench with wooden slats
            c.save(); c.translate(x, y); c.rotate(-2 + 4 * h2)
            B = skia.Rect.MakeXYWH(-620, -170, 1240, 340)
            drop(c, B, 0.5, 60, 24)
            for j in range(5):
                c.drawRect(skia.Rect.MakeXYWH(-600, -150 + j * 62, 1200, 48), paint(_mix(TEAK, TEAK_LT, _hash(j + h2)), 1.0))
            for sx in (-560, 0, 560):
                c.drawRect(skia.Rect.MakeXYWH(sx - 24, -190, 48, 380), paint(IRON, 1.0))
            c.restore()
        elif h1 < 0.42:                                       # a steel drinking-water cooler with taps
            R = skia.Rect.MakeXYWH(x - 300, y - 220, 600, 440)
            drop(c, R, 0.5, 50, 20, rr=40)
            c.drawRRect(skia.RRect.MakeRectXY(R, 40, 40), _vgrad(R.left(), R.top(), R.right(), R.bottom(),
                                                                [(232, 236, 240), STEEL, (110, 114, 120)]))
            c.drawRRect(skia.RRect.MakeRectXY(R.makeInset(40, 40), 24, 24), paint((96, 100, 106), 0.8, stroke=8))
            for tx in (-150, 0, 150):
                c.drawCircle(x + tx, y + 250, 34, paint((70, 74, 80), 1.0))
                c.drawCircle(x + tx, y + 250, 18, paint((200, 204, 210), 1.0))
            c.drawRect(skia.Rect.MakeXYWH(x - 320, y + 300, 640, 120), paint((60, 64, 70), 0.8))
        elif h1 < 0.62:                                       # a parcel handcart with jute sacks
            c.save(); c.translate(x, y); c.rotate(-8 + 16 * h2)
            D = skia.Rect.MakeXYWH(-520, -300, 1040, 600)
            drop(c, D, 0.5, 60, 26)
            c.drawRect(D, paint((92, 64, 40), 1.0))
            for j in range(6):
                c.drawLine(-520, -300 + j * 100, 520, -300 + j * 100, paint((60, 40, 24), 0.8, stroke=6))
            for (wx, wy) in ((-420, -330), (420, -330), (-420, 330), (420, 330)):
                c.drawRect(skia.Rect.MakeXYWH(wx - 50, wy - 26, 100, 52), paint(IRON, 1.0))
            c.drawLine(520, 0, 860, 0, paint(IRON, 1.0, stroke=30))
            for (sx, sy, r) in ((-260, -100, 210), (120, 60, 230), (-80, 200, 170)):
                c.drawOval(skia.Rect.MakeXYWH(sx - r, sy - r * 0.8, 2 * r, 1.6 * r), paint(SH, 0.35, blur=14))
                c.drawOval(skia.Rect.MakeXYWH(sx - r, sy - r * 0.8 - 10, 2 * r, 1.6 * r), paint(JUTE, 1.0))
                if k > 0.05:
                    for q in range(4):
                        c.drawLine(sx - r * 0.8, sy - r * 0.5 + q * r * 0.3, sx + r * 0.8, sy - r * 0.5 + q * r * 0.3,
                                   paint((130, 100, 60), 0.5, stroke=5))
                c.drawCircle(sx + r * 0.75, sy - 10, 26, paint((130, 100, 60), 1.0))
            c.restore()
        elif h1 < 0.80:                                       # bundles of newspapers tied with twine
            for j, (bx, by, rot) in enumerate(((-260, -80, -6), (240, 60, 9), (-20, 240, -14))):
                c.save(); c.translate(x + bx, y + by); c.rotate(rot + 10 * h2)
                N = skia.Rect.MakeXYWH(-300, -200, 600, 400)
                drop(c, N, 0.45, 30, 14)
                c.drawRect(N, paint((218, 214, 200), 1.0))
                if k > 0.05:
                    for yy in range(-170, 190, 30):
                        c.drawRect(skia.Rect.MakeXYWH(-270, yy, 540, 10), paint((130, 126, 118), 0.45))
                c.drawLine(-300, 0, 300, 0, paint((150, 120, 70), 1.0, stroke=10))
                c.drawLine(0, -200, 0, 200, paint((150, 120, 70), 1.0, stroke=10))
                c.restore()
        else:                                                 # a stand of red fire buckets (sand)
            c.save(); c.translate(x, y)
            S = skia.Rect.MakeXYWH(-560, -90, 1120, 180)
            drop(c, S, 0.5, 40, 18)
            c.drawRect(S, paint((60, 62, 66), 1.0))
            for bx in (-380, 0, 380):
                c.drawCircle(bx + 30, 20, 175, paint(SH, 0.45, blur=16))
                c.drawCircle(bx, 0, 170, _rgrad(bx - 50, -50, 220, [(236, 96, 80), FIREBKT, (120, 28, 20)]))
                c.drawCircle(bx, 0, 132, paint((196, 168, 118), 1.0))               # sand
                c.drawCircle(bx, 0, 150, paint((110, 24, 18), 0.8, stroke=10))
            c.restore()


class MorningLight(Item):
    """Low morning sun from the left: a warm pool over each station (screen blend), the canopy pillars' long cool shadows
    lying across the platform between the stations, and the whole view a touch cooler. Over the board, under the objects."""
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
        c.drawRect(v, paint((10, 16, 26), 0.10 * self.strength))
        for (x, y) in self.points:
            if not _rect_hit(v, skia.Rect.MakeXYWH(x - 3400, y - 2600, 6800, 5200)):
                continue
            p = _rgrad(x - 500, y - 400, 3200, [(255, 222, 170, 0.22 * self.strength), (255, 206, 150, 0.08 * self.strength),
                                               (0, 0, 0, 0.0)], [0.0, 0.55, 1.0])
            p.setBlendMode(skia.BlendMode.kScreen)
            c.drawRect(skia.Rect.MakeXYWH(x - 3400, y - 2600, 6800, 5200), p)
        # the pillars' shadows between stations: long soft bands falling right (the sun is low in the east)
        for ch in range(1, NROW + 1):
            y = row_y(ch)
            if not (v.top() - 1500 < y < v.bottom() + 1500):
                continue
            for p_ in range(-1, NCOL):
                x = (p_ + 0.5) * CX
                if not (v.left() - 2500 < x < v.right() + 2500):
                    continue
                for (px, py) in ((x - 380, y - 760), (x + 380, y + 560)):
                    path = skia.Path()
                    path.moveTo(px, py - 60); path.lineTo(px + 760, py + 20); path.lineTo(px + 760, py + 150); path.lineTo(px, py + 60)
                    path.close()
                    c.drawPath(path, paint((8, 12, 20), 0.20 * self.strength, blur=40))


# ====================================================================== objects that move and change

def _square(c, R, a, rgb=EDGE_W, lit=0.0, fill=None):
    """a painted boarding square (white outline, worn) on the platform; lit fills it faintly in a world's colour"""
    c.drawRect(R, paint(rgb, 0.55 * a, stroke=max(3.0, R.width() * 0.035)))
    if fill is not None and lit > 0:
        c.drawRect(R.makeInset(R.width() * 0.06, R.width() * 0.06), paint(fill, 0.16 * a * lit))


class FigureGrid(Item):
    """A grid of painted boarding squares, one figure in each (THE UNIT: 1 figure = 1 in 100 workers).
    FigureGrid(x0, y0, pitch, cols, rows, t_in, cells=[dict(rgb=SAL, lit_t=..., dur=0.3)] or None, fig=0.80, pulse_t=None,
               q_t=None, q_out=None, dim=None)
    (x0, y0) = the grid's top-left. Each cell: rgb (its world's colour, None = stays unlit) and lit_t (when it fills).
    pulse_t: a wave of brightening passes over every figure (left to right, top to bottom); q_t: a '?' on every unlit
    figure from q_t (to q_out); dim=(t, k): unlit figures fade to k. cell_xy(i) -> the centre of cell i (row-major).
    unlit_fill=rgb paints the unlit figures FILLED in that pale paint (a dark "?" on them), painted in with a ripple from
    paint_t (paint_wave s per row/column step; before paint_t only the empty boarding squares show)."""
    z = 30

    def __init__(self, x0, y0, pitch, cols, rows, t_in, cells=None, fig=0.80, pulse_t=None, q_t=None, q_out=None, dim=None,
                 t_out=None, z=None, sfx=True, squares=True, wave=0.02, unlit_fill=None, paint_t=None, paint_wave=0.035):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.p, self.cols, self.rows = x0, y0, pitch, cols, rows
        self.cells = list(cells) if cells else [dict(rgb=None, lit_t=None) for _ in range(cols * rows)]
        self.fig, self.pulse_t, self.q_t, self.q_out, self.dim, self.squares, self.wave = fig, pulse_t, q_t, q_out, dim, squares, wave
        self.unlit_fill, self.paint_t, self.paint_wave = unlit_fill, paint_t, paint_wave

    def cell_xy(self, i):
        r, k = divmod(i, self.cols)
        return self.x0 + (k + 0.5) * self.p, self.y0 + (r + 0.5) * self.p

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y0 - 200, self.cols * self.p + 400, self.rows * self.p + 400)

    def cues(self):
        if not self.sfx:
            return []
        ts = sorted({round(c_["lit_t"], 1) for c_ in self.cells if c_.get("lit_t") is not None and c_["lit_t"] > 0.1})
        return [("tick", t, 0.25, {}) for t in ts[:1]] + ([("pop", self.pulse_t, 0.3, {})] if self.pulse_t else [])

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.4)
        if a <= 0:
            return
        h = self.p * self.fig
        dk = 1.0
        if self.dim is not None:
            dk = 1 - (1 - self.dim[1]) * ease_in_out(ramp(t, self.dim[0], 0.5))
        for i, cell in enumerate(self.cells):
            x, y = self.cell_xy(i)
            r, k = divmod(i, self.cols)
            R = skia.Rect.MakeXYWH(x - self.p * 0.46, y - self.p * 0.46, self.p * 0.92, self.p * 0.92)
            lt = cell.get("lit_t")
            u = ease_out_cubic(ramp(t, lt, cell.get("dur", 0.3))) if lt is not None else 0.0
            if self.squares:
                _square(c, R, a, lit=u, fill=cell.get("rgb"))
            pu = 0.0
            if self.pulse_t is not None:
                tt = self.pulse_t + (k + r) * self.wave
                pu = math.sin(math.pi * clamp((t - tt) / 0.35)) if t > tt else 0.0
            q = 0.0
            if self.q_t is not None and u < 1:
                q = ramp(t, self.q_t + (k + r) * 0.01, 0.3) * (1 - (ramp(t, self.q_out, 0.3) if self.q_out else 0.0))
            fa = a * (dk if u < 0.5 else 1.0)
            if self.unlit_fill is None:
                draw_figure(c, x, y + h * 0.02, h * (1 + 0.10 * pu), cell.get("rgb"), fa, _mix(UNLIT, FINK, pu), u, q, res)
                continue
            # (stage-1 review) painted figures: the unlit ones FILLED in pale paint (they read at phone / thumbnail size),
            # painted in with a ripple from paint_t (before it: the empty boarding squares); a lit one fills in its colour
            pa = 1.0 if self.paint_t is None else ease_out_cubic(ramp(t, self.paint_t + (k + r) * self.paint_wave, 0.22))
            if pa <= 0:
                continue
            hh = h * (1 + 0.10 * pu) * (0.75 + 0.25 * pa)
            draw_figure(c, x, y + h * 0.02, hh, self.unlit_fill, fa * pa * 0.92, lit=1.0)
            if u > 0:
                draw_figure(c, x, y + h * 0.02, hh, cell.get("rgb"), fa, lit=u)
            if q > 0 and u < 1 and res is not None:
                draw_text(c, res, "?", x, y + h * 0.02 - h * 0.5 + h * 0.31 + h * 0.34, h * 0.40, "head", (52, 52, 56),
                          fa * q * pa, 0.0, "center")


class FigureLane(Item):
    """A painted queue lane on the platform whose figures step in one by one (in `rows` rows), in a world's colour.
    FigureLane(x0, y, n, pitch, t_in, t_fill, dur, rgb, rows=2, fig=0.84, lane_w=None, tint=(k, rgb2), lit_t=None)
    (x0, y) = the lane's left end, vertical centre. The lane's outline is painted from t_in; the figures step in from t_fill
    over dur (left to right), each dropping into place; tint=(k, rgb2[, t]): the last k figures turn rgb2 (at t) (a sub-part).
    end_x() = the right end of the figures (true length: n figures = n units)."""
    z = 30

    def __init__(self, x0, y, n, pitch, t_in, t_fill, dur, rgb, rows=2, fig=0.84, lane_w=None, tint=None, t_out=None,
                 z=None, sfx=True, lit_t=None, outline=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.n, self.p, self.t_fill, self.dur, self.rgb, self.rows = x0, y, n, pitch, t_fill, dur, rgb, rows
        self.fig, self.tint, self.outline = fig, tint, outline
        self.cols = math.ceil(n / rows)
        self.lane_w = lane_w or (self.cols * pitch + 80)

    def end_x(self):
        return self.x0 + 40 + self.cols * self.p

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y - self.rows * self.p, self.lane_w + 400, self.rows * self.p * 2)

    def cues(self):
        return [("tick", self.t_fill, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.4)
        if a <= 0:
            return
        H = self.rows * self.p + 60
        L_ = skia.Rect.MakeXYWH(self.x0, self.y - H / 2, self.lane_w, H)
        if self.outline:
            p = paint(EDGE_W, 0.40 * a, stroke=10)
            c.drawLine(L_.left(), L_.top(), L_.right(), L_.top(), p)
            c.drawLine(L_.left(), L_.bottom(), L_.right(), L_.bottom(), p)
            c.drawLine(L_.left(), L_.top(), L_.left(), L_.bottom(), p)
            for k in range(3):                                    # chevrons painted at the lane's head
                cx = L_.right() - 60 - k * 70
                pp = paint(EDGE_W, 0.25 * a, stroke=10)
                c.drawLine(cx - 30, self.y - 40, cx, self.y, pp); c.drawLine(cx - 30, self.y + 40, cx, self.y, pp)
        h = self.p * self.fig
        for i in range(self.n):
            col, row = divmod(i, self.rows)
            ti = self.t_fill + self.dur * (i / max(1, self.n - 1))
            u = ease_out_cubic(ramp(t, ti, 0.25))
            if u <= 0:
                continue
            x = self.x0 + 40 + (col + 0.5) * self.p
            y = self.y + (row - (self.rows - 1) / 2) * self.p - (1 - u) * self.p * 0.5
            rgb = self.rgb
            if self.tint and i >= self.n - self.tint[0]:
                tt = self.tint[2] if len(self.tint) > 2 else None
                rgb = _mix(self.rgb, self.tint[1], ramp(t, tt, 0.4) if tt is not None else 1.0)
            draw_figure(c, x, y, h, rgb, a * u, lit=1.0)


class SignBlock(Item):
    """A yellow painted block with black type (the station-board yellow): the hook's figure. lines = [(text, size, font)],
    centred, from the block's top. keys = [(t, x, y, s)]: the block (centre x, y; scale s) slides and scales between keys.
    SignBlock(w, h, t_in, lines, keys)"""
    z = 50

    def __init__(self, w, h, t_in, lines, keys, t_out=None, z=None, sfx=True, rgb=None, ink=ON_ACC):
        super().__init__(t_in, t_out, z, sfx)
        self.w, self.h, self.lines, self.keys = w, h, list(lines), list(keys)
        self.rgb, self.ink = rgb or ACC_LT, ink

    def at(self, t):
        ks = self.keys
        if t <= ks[0][0]:
            return ks[0][1:]
        for (t0, *v0), (t1, *v1) in zip(ks, ks[1:]):
            if t0 <= t < t1:
                u = ease_in_out((t - t0) / max(1e-6, t1 - t0))
                return tuple(a_ + (b_ - a_) * u for a_, b_ in zip(v0, v1))
        return ks[-1][1:]

    def cues(self):
        return [("slide", k[0], 0.4, {}) for k in self.keys[1:] if self.sfx and k[0] > 0.1]

    def bounds(self, res):
        xs = [k[1] for k in self.keys]; ys = [k[2] for k in self.keys]
        return skia.Rect.MakeLTRB(min(xs) - self.w, min(ys) - self.h, max(xs) + self.w, max(ys) + self.h)

    def texts_for_check(self, res, t=None):
        x, y, s = self.at(t if t is not None else self.t_in)
        out, yy = [], y - self.h * s / 2
        for (txt, size, font) in self.lines:
            yy += size * s * 1.0
            out.append((txt, size * s, font, (x, yy)))
            yy += size * s * 0.22
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, s = self.at(t)
        R = skia.Rect.MakeXYWH(x - self.w * s / 2, y - self.h * s / 2, self.w * s, self.h * s)
        drop(c, R, 0.35 * a, 40 * s, 20 * s)
        c.drawRect(R, paint(self.rgb, a))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.10), (0, 0, 0, 0.0), (90, 60, 0, 0.12)], None, a))
        c.drawRect(R.makeInset(22 * s, 22 * s), paint(self.ink, 0.85 * a, stroke=10 * s))
        yy = R.top() + 0.0
        for (txt, size, font) in self.lines:
            yy += size * s * 1.0
            draw_text(c, res, txt, x, yy, size * s, font, self.ink, a, 0.01, "center")
            yy += size * s * 0.22


class PaintBlock(Item):
    """A yellow painted patch rolled onto the platform (left to right) at t_in over dur; a figure Land sits on it (dark ink).
    PaintBlock(x, y, w, h, t_in, dur=0.35, rgb=ACC_LT). (x, y) = centre."""
    z = 35

    def __init__(self, x, y, w, h, t_in, dur=0.35, rgb=None, t_out=None, z=None, sfx=True, edge=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.dur, self.rgb, self.edge = x, y, w, h, dur, rgb or ACC_LT, edge

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("slide", self.t_in, 0.35, {})] if self.sfx and self.t_in > 0.1 else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w * u, self.h)
        c.drawRect(R, paint(self.rgb, 0.96 * a))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.left(), R.bottom(), [(255, 255, 255, 0.08), (110, 70, 0, 0.10)], None, a))
        if self.edge and u >= 1:
            c.drawRect(R.makeInset(14, 14), paint(ON_ACC, 0.55 * a, stroke=6))


TICKET_RGB = {"A": (236, 222, 186), "B": (198, 222, 196), "C": (236, 200, 196)}     # card ticket classes (buff, green, pink)


class Ticket(Item):
    """A card ticket (Edmondson style) printed with an OPEN QUESTION: a big letter in a box at the left, the question's
    lines at the right (printed pale from t_in, lit on their word: no line may carry a figure spoken later), a printed border. punch_t clips it: a bite out
    of its top edge, a round hole, and a yellow tick painted over (the question is answered).
    Ticket(x, y, w, h, t_in, key, lines, lit_t=None, punch_t=None, size=70, rot=0). (x, y) = centre."""
    z = 42

    def __init__(self, x, y, w, h, t_in, key, lines=(), lit_t=None, punch_t=None, size=70, rot=0.0, t_out=None, z=None,
                 sfx=True, slide=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.key, self.lines = x, y, w, h, key, list(lines)
        self.lit_t, self.punch_t, self.size, self.rot, self.slide = lit_t, punch_t, size, rot, slide

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 1.5, self.w * 2, self.h * 3)

    def cues(self):
        out = []
        if self.sfx and self.lit_t is not None and self.lit_t > 0.1:
            out.append(("pop", self.lit_t, 0.3, {}))
        if self.sfx and self.punch_t is not None:
            out.append(("stamp", self.punch_t, 0.4, {}))
        return out

    def _rows(self):
        n = len(self.lines)
        y0 = -((n - 1) * self.size * 1.30) / 2 + self.size * 0.35
        return [(s, y0 + k * self.size * 1.30) for k, s in enumerate(self.lines)]

    def _tx(self):
        return -self.w / 2 + self.h * 0.92

    def _dy(self, t):
        if not self.slide or t is None:
            return 0.0
        return -self.slide[1] * ease_out_cubic(ramp(t, self.slide[0], 0.45))

    def texts_for_check(self, res, t=None):
        y0 = self.y + self._dy(t)                                # (stage-1 review) the slide moves the texts too
        out = [(self.key, self.h * 0.52, "fig", (self.x - self.w / 2 + self.h * 0.45, y0 + self.h * 0.18))]
        for k, (s, yy) in enumerate(self._rows()):
            if not s:
                continue
            sz = self.size if k == 1 else self.size * 0.86
            wd = kit.text_width(res, s, sz, "serifb" if k == 1 else "condb", 0.02)
            out.append((s, sz, "serifb" if k == 1 else "condb", (self.x + self._tx() + wd / 2, y0 + yy)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        dy = 0.0
        if self.slide:                                           # slides out of its rack slot: (t, distance)
            dy = -self.slide[1] * ease_out_cubic(ramp(t, self.slide[0], 0.45))
        c.save(); c.translate(self.x, self.y + dy); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        pu = ease_out_cubic(ramp(t, self.punch_t, 0.25)) if self.punch_t is not None else 0.0
        body = skia.Path(); body.addRRect(skia.RRect.MakeRectXY(R, 18, 18))
        if pu > 0:                                               # the clipper's bite out of the top edge
            bite = skia.Path(); bite.addOval(skia.Rect.MakeXYWH(self.w / 2 - 330, -self.h / 2 - 60 + 30 * (1 - pu), 120, 120))
            body = skia.Op(body, bite, skia.PathOp.kDifference_PathOp)
        c.save(); c.translate(14, 18); c.drawPath(body, paint(SH, 0.45 * a, blur=16)); c.restore()
        c.drawPath(body, paint(TICKET_RGB.get(self.key, CARD), a))
        c.save(); c.clipPath(body, True)
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.14), (80, 60, 30, 0.10)], None, a))
        c.restore()
        c.drawRRect(skia.RRect.MakeRectXY(R.makeInset(22, 22), 10, 10), paint(INK, 0.55 * a, stroke=4))
        B = skia.Rect.MakeXYWH(R.left() + 40, R.top() + 40, self.h * 0.78, self.h - 80)
        c.drawRect(B, paint(INK, 0.85 * a, stroke=6))
        draw_text(c, res, self.key, B.centerX(), B.centerY() + self.h * 0.18, self.h * 0.52, "fig", INK, a, 0.0, "center")
        c.drawLine(B.right() + 24, R.top() + 40, B.right() + 24, R.bottom() - 40, paint(INK, 0.35 * a, stroke=3))
        v = ramp(t, self.lit_t, 0.25) if self.lit_t is not None else 1.0
        tx = self._tx()
        for k, (s, yy) in enumerate(self._rows()):                 # printed pale from the start (no blank card), lit on its word
            sz = self.size if k == 1 else self.size * 0.86
            rgb = _mix(_mix(TICKET_RGB.get(self.key, CARD), INK, 0.30), INK if k == 1 else MUTE, v)
            draw_text(c, res, s, tx, yy, sz, "serifb" if k == 1 else "condb", rgb, a, 0.02, "left")
        if pu > 0:                                               # the round punch hole and the yellow tick
            c.drawCircle(self.w / 2 - 110, -self.h * 0.26, 26 * pu, paint(SH, 0.9 * a))
            u2 = ease_out_cubic(ramp(t, self.punch_t + 0.15, 0.35))
            if u2 > 0:
                p = paint(ACC, a * 0.95, stroke=26); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
                path = skia.Path()
                x0_, y0_ = self.w / 2 - 250, self.h * 0.05
                path.moveTo(x0_, y0_); path.lineTo(x0_ + 60, y0_ + 60); path.lineTo(x0_ + 180, y0_ - 110)
                meas = skia.PathMeasure(path, False); L_ = meas.getLength()
                seg = skia.Path(); meas.getSegment(0, L_ * u2, seg, True)
                c.drawPath(seg, paint(SH, 0.5 * a, stroke=30, blur=6))
                c.drawPath(seg, p)
        c.restore()


class TicketRack(Item):
    """A teak ticket rack (the booking window's case) seen from above, with n slots; the tickets sit in it.
    TicketRack(x, y, w, h, t_in, n=3). (x, y) = centre."""
    z = 20

    def __init__(self, x, y, w, h, t_in, n=3, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h, self.n = x, y, w, h, n

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def slot_y(self, k):
        return self.y - self.h / 2 + (k + 0.5) * self.h / self.n

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.4)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.5 * a, 60, 30, rr=20)
        c.drawRRect(skia.RRect.MakeRectXY(R, 20, 20), paint(TEAK, a))
        c.drawRRect(skia.RRect.MakeRectXY(R, 20, 20), _vgrad(R.left(), R.top(), R.right(), R.bottom(),
                                                            [(255, 220, 170, 0.14), (0, 0, 0, 0.0), (0, 0, 0, 0.25)], None, a))
        for k in range(self.n):
            yy = self.slot_y(k)
            S = skia.Rect.MakeLTRB(R.left() + 50, yy - self.h / self.n * 0.40, R.right() - 50, yy + self.h / self.n * 0.40)
            c.drawRRect(skia.RRect.MakeRectXY(S, 10, 10), paint((40, 24, 14), 0.85 * a))
            c.drawLine(S.left(), S.top() + 8, S.right(), S.top() + 8, paint((20, 12, 6), 0.7 * a, stroke=8))


class MonthPage(Item):
    """A calendar month page (the salaried measure: pay for the preceding calendar month): a header band in the world's colour,
    7 x 5 day boxes (no dates: generic), the whole month washed in the colour at lit_t. (x, y) = centre."""
    z = 32

    def __init__(self, x, y, w, h, t_in, lit_t=None, rgb=SAL, t_out=None, z=None, sfx=True, label="1 MONTH", label_size=72):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.rgb, self.label = x, y, w, h, lit_t, rgb, label
        self.ls = label_size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("slide", self.lit_t, 0.3, {})] if self.sfx and self.lit_t else []

    def texts_for_check(self, res, t=None):
        return [(self.label, self.ls, "head", (self.x, self.y - self.h / 2 + self.h * 0.095 + self.ls * 0.32))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.4 * a, 30, 16)
        c.drawRect(R, paint(PAPER, a))
        Hd = skia.Rect.MakeLTRB(R.left(), R.top(), R.right(), R.top() + self.h * 0.19)
        c.drawRect(Hd, paint(_mix(self.rgb, (40, 40, 40), 0.15), a))
        draw_text(c, res, self.label, self.x, Hd.centerY() + self.ls * 0.32, self.ls, "head", (255, 255, 255), a, 0.06, "center")
        v = ease_out_cubic(ramp(t, self.lit_t, 0.6)) if self.lit_t is not None else 0.0
        gw, gh = (self.w - 60) / 7, (self.h * 0.81 - 50) / 5
        for i in range(35):
            r, k = divmod(i, 7)
            B = skia.Rect.MakeXYWH(R.left() + 30 + k * gw + 5, Hd.bottom() + 25 + r * gh + 5, gw - 10, gh - 10)
            on = v * 35 > i
            c.drawRect(B, paint(self.rgb if on else (226, 222, 210), (0.85 if on else 1.0) * a))
            c.drawRect(B, paint((170, 164, 150), 0.6 * a, stroke=2))
        for hx in (R.left() + self.w * 0.3, R.right() - self.w * 0.3):       # the calendar's two rings
            c.drawCircle(hx, R.top() + 6, 16, paint(IRON, a))


class DayStrip(Item):
    """A strip of 30 day cells (the self-employed measure: gross earnings in the last 30 days); cells fill in the world's
    colour left to right from lit_t over dur. (x, y) = centre; 2 rows of 15."""
    z = 32

    def __init__(self, x, y, w, h, t_in, lit_t=None, dur=0.8, rgb=SE, t_out=None, z=None, sfx=True, label="30 DAYS", label_size=72):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.dur, self.rgb, self.label = x, y, w, h, lit_t, dur, rgb, label
        self.ls = label_size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("tick", self.lit_t, 0.3, {})] if self.sfx and self.lit_t else []

    def texts_for_check(self, res, t=None):
        return [(self.label, self.ls, "head", (self.x, self.y - self.h / 2 + self.h * 0.17 + self.ls * 0.32))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.4 * a, 30, 16)
        c.drawRect(R, paint(PAPER, a))
        Hd = skia.Rect.MakeLTRB(R.left(), R.top(), R.right(), R.top() + self.h * 0.34)
        c.drawRect(Hd, paint(_mix(self.rgb, (40, 40, 40), 0.15), a))
        draw_text(c, res, self.label, self.x, Hd.centerY() + self.ls * 0.32, self.ls, "head", (255, 255, 255), a, 0.06, "center")
        gw, gh = (self.w - 40) / 15, (self.h * 0.66 - 30) / 2
        for i in range(30):
            r, k = divmod(i, 15)
            B = skia.Rect.MakeXYWH(R.left() + 20 + k * gw + 4, Hd.bottom() + 15 + r * gh + 4, gw - 8, gh - 8)
            on = self.lit_t is not None and t >= self.lit_t + self.dur * i / 29
            c.drawRect(B, paint(self.rgb if on else (226, 222, 210), (0.85 if on else 1.0) * a))
            c.drawRect(B, paint((170, 164, 150), 0.6 * a, stroke=2))


class DaySheet(Item):
    """One tear-off day sheet (the casual measure: earnings per day worked): a perforated top, the world's colour band, one
    big day cell that fills at lit_t. (x, y) = centre."""
    z = 32

    def __init__(self, x, y, w, h, t_in, lit_t=None, rgb=CAS, t_out=None, z=None, sfx=True, label="1 DAY", label_size=72):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.rgb, self.label = x, y, w, h, lit_t, rgb, label
        self.ls = label_size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pop", self.lit_t, 0.3, {})] if self.sfx and self.lit_t else []

    def texts_for_check(self, res, t=None):
        return [(self.label, self.ls, "head", (self.x, self.y - self.h / 2 + 10 + self.h * 0.11 + self.ls * 0.32))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.4 * a, 30, 16)
        c.drawRect(R, paint(PAPER, a))
        for k in range(int(self.w // 40)):                                   # the perforated top edge
            c.drawCircle(R.left() + 20 + k * 40, R.top(), 9, paint(PLAT_DK, a))
        Hd = skia.Rect.MakeLTRB(R.left(), R.top() + 20, R.right(), R.top() + self.h * 0.22)
        c.drawRect(Hd, paint(_mix(self.rgb, (40, 40, 40), 0.15), a))
        draw_text(c, res, self.label, self.x, Hd.centerY() + self.ls * 0.32, self.ls, "head", (255, 255, 255), a, 0.06, "center")
        v = ease_out_cubic(ramp(t, self.lit_t, 0.4)) if self.lit_t is not None else 0.0
        B = skia.Rect.MakeLTRB(R.left() + 40, Hd.bottom() + 40, R.right() - 40, R.bottom() - 40)
        c.drawRect(B, paint(_mix((226, 222, 210), self.rgb, v), (1.0 - 0.15 * v) * a))
        c.drawRect(B, paint((170, 164, 150), 0.6 * a, stroke=3))


class CashTin(Item):
    """A steel cash tin from above (self-employed), lid open: trays of plain coins (discs, no symbols) and a folded slip.
    (x, y) = centre."""
    z = 31

    def __init__(self, x, y, w, h, t_in, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h = x, y, w, h

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.5 * a, 40, 20, rr=30)
        c.drawRRect(skia.RRect.MakeRectXY(R, 30, 30), _vgrad(R.left(), R.top(), R.right(), R.bottom(),
                                                            [(226, 230, 234), STEEL, (104, 108, 114)], None, a))
        In = R.makeInset(34, 34)
        c.drawRRect(skia.RRect.MakeRectXY(In, 18, 18), paint((64, 68, 74), a))
        n = 4
        tw = In.width() / n
        rng = [(_hash(i * 3.1), _hash(i * 7.7)) for i in range(40)]
        for k in range(n):
            T = skia.Rect.MakeXYWH(In.left() + k * tw + 8, In.top() + 8, tw - 16, In.height() * 0.55)
            c.drawRRect(skia.RRect.MakeRectXY(T, 10, 10), paint((92, 96, 102), a))
            for j in range(7):
                hx, hy = rng[k * 7 + j]
                cx_, cy_ = T.left() + 20 + hx * (T.width() - 40), T.top() + 20 + hy * (T.height() - 40)
                rr = T.width() * (0.16 + 0.05 * k / n)
                c.drawCircle(cx_ + 3, cy_ + 4, rr, paint(SH, 0.5 * a))
                c.drawCircle(cx_, cy_, rr, _rgrad(cx_ - rr * 0.3, cy_ - rr * 0.3, rr * 1.4,
                                                  [(246, 236, 200), (206, 180, 110), (140, 116, 60)], None, a))
                c.drawCircle(cx_, cy_, rr * 0.72, paint((150, 124, 64), 0.5 * a, stroke=3))
        S = skia.Rect.MakeLTRB(In.left() + 20, In.top() + In.height() * 0.62, In.right() - 20, In.bottom() - 16)
        c.drawRect(S, paint((222, 216, 198), a))
        for yy in np.arange(S.top() + 24, S.bottom() - 10, 26):
            c.drawRect(skia.Rect.MakeXYWH(S.left() + 20, yy, S.width() * 0.7, 8), paint((150, 144, 132), 0.6 * a))


class Dial(Item):
    """A scale's dial seen from above, with ITS OWN unit on its face (three dials = three units, never one scale): a steel
    rim, a white face with ticks, a needle that swings to `to` (0..1 of the arc) at swing_t; unit text under the centre.
    Dial(x, y, r, t_in, unit, rgb, swing_t=None, to=0.62). (x, y) = centre."""
    z = 33

    def __init__(self, x, y, r, t_in, unit="", rgb=SAL, swing_t=None, to=0.62, t_out=None, z=None, sfx=True, unit_size=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.unit, self.rgb, self.swing_t, self.to = x, y, r, unit, rgb, swing_t, to
        self.us = unit_size or r * 0.22

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 1.5, self.y - self.r * 1.5, self.r * 3, self.r * 3)

    def cues(self):
        return [("tick", self.swing_t, 0.3, {})] if self.sfx and self.swing_t else []

    def texts_for_check(self, res, t=None):
        return [(self.unit, self.us, "head", (self.x, self.y + self.r * 0.55))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + r * 0.08, y + r * 0.06, r * 1.08, paint(SH, 0.5 * a, blur=r * 0.08))
        c.drawCircle(x, y, r * 1.08, _rgrad(x - r * 0.4, y - r * 0.4, r * 1.6, [(230, 234, 238), STEEL, (96, 100, 106)], None, a))
        c.drawCircle(x, y, r, paint((246, 244, 236), a))
        c.drawCircle(x, y, r * 0.96, paint(self.rgb, a * 0.9, stroke=r * 0.05))
        for k in range(21):                                       # ticks on a 240-degree arc
            ang = math.radians(150 + 240 * k / 20)
            l0 = r * (0.80 if k % 5 == 0 else 0.86)
            c.drawLine(x + math.cos(ang) * l0, y + math.sin(ang) * l0, x + math.cos(ang) * r * 0.92, y + math.sin(ang) * r * 0.92,
                       paint(INK, 0.8 * a, stroke=r * (0.025 if k % 5 == 0 else 0.012)))
        draw_text(c, res, self.unit, x, y + r * 0.55, self.us, "head", INK, a, 0.03, "center")
        u = ease_out_back(ramp(t, self.swing_t, 0.7)) if self.swing_t is not None else 0.0
        ang = math.radians(150 + 240 * self.to * u)
        p = paint(self.rgb, a, stroke=r * 0.05); p.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x, y, x + math.cos(ang) * r * 0.78, y + math.sin(ang) * r * 0.78, p)
        c.drawCircle(x, y, r * 0.08, paint(INK, a))


class StrikeMark(Item):
    """A yellow diagonal strike painted through a sign (the '+' that cannot be): a dark halo under a yellow stroke.
    StrikeMark(x, y, s, t_in, dur=0.3). (x, y) = centre, s = half length."""
    z = 62

    def __init__(self, x, y, s, t_in, dur=0.3, width=30, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.dur, self.wd = x, y, s, dur, width

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s * 2, self.y - self.s * 2, self.s * 4, self.s * 4)

    def cues(self):
        return [("pencil", self.t_in, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        x0, y0 = self.x - self.s, self.y + self.s * 0.8
        x1, y1 = x0 + 2 * self.s * u, y0 - 1.6 * self.s * u
        for (rgb, w, al) in ((SH, self.wd * 1.5, 0.6), (ACC, self.wd, 1.0)):
            p = paint(rgb, a * al, stroke=w); p.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawLine(x0, y0, x1, y1, p)


class MiniGrid(FigureGrid):
    """A small 10 x 10 of figures (cities vs villages): n cells lit in rgb on lit_t (a quick wave), the rest unlit.
    MiniGrid(x0, y0, pitch, t_in, n, lit_t, rgb=SAL)"""

    def __init__(self, x0, y0, pitch, t_in, n, lit_t, rgb=SAL, dur=0.6, **k):
        cells = [dict(rgb=rgb if i < n else None, lit_t=(lit_t + dur * i / max(1, n - 1)) if i < n else None, dur=0.2)
                 for i in range(100)]
        super().__init__(x0, y0, pitch, 10, 10, t_in, cells, **k)


class IndicatorPlates(Item):
    """The chapter's payoff on its U train-indicator board: three white tin plates slide into the board's slots at t_in
    (one after another, a clack each): a kicker, the line, and the accent line (yellow plate, black type).
    IndicatorPlates(x, y, t_in, kicker, line, accent)"""
    z = 64

    def __init__(self, x, y, t_in, kicker="", line="", accent="", t_out=None, sfx=True, dur=0.40):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.kicker, self.line, self.accent, self.dur = x, y - 80, kicker, line, accent, dur
        self.w = PLATE_W - 420

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - PLATE_W, self.y - PLATE_H, PLATE_W * 2, PLATE_H * 2)

    def cues(self):
        return [("slide", self.t_in, 0.5, {})] if self.sfx else []

    def _sizes(self, res):
        return (min(110, kit.fit(res, self.kicker or " ", self.w - 120, "condb", 0.10)),
                min(170, kit.fit(res, self.line, self.w - 120, "head", 0.03)),
                min(150, kit.fit(res, self.accent or " ", self.w - 120, "head", 0.02)))

    def texts_for_check(self, res, t=None):
        s0, s1, s2 = self._sizes(res)
        return [(self.kicker, s0, "condb", (self.x, self.y - 380 + s0 * 0.35)), (self.line, s1, "head", (self.x, self.y + 20 + s1 * 0.35)),
                (self.accent, s2, "head", (self.x, self.y + 400 + s2 * 0.35))]

    def draw(self, c, res, t):
        f = self.fade(t)
        if f <= 0 or t < self.t_in:
            return
        s0, s1, s2 = self._sizes(res)
        rows = [(self.kicker, s0, "condb", (30, 30, 32), (226, 226, 220), self.y - 380, 0.10, 0.0),
                (self.line, s1, "head", (24, 24, 26), (240, 240, 234), self.y + 20, 0.03, 0.14),
                (self.accent, s2, "head", ON_ACC, ACC, self.y + 400, 0.02, 0.30)]
        for (txt, sz, font, ink, plate, yc, tr, dly) in rows:
            u = ease_out_cubic(ramp(t, self.t_in + dly, self.dur))
            if u <= 0 or not txt:
                continue
            x = self.x - (1 - u) * (PLATE_W * 0.9)
            c.save(); c.clipRect(skia.Rect.MakeXYWH(self.x - PLATE_W / 2 + 130, yc - 160, PLATE_W - 260, 320))
            P = skia.Rect.MakeXYWH(x - self.w / 2, yc - 130, self.w, 260)
            c.drawRect(P, paint(plate, 0.97 * f))
            c.drawRect(P, _vgrad(0, P.top(), 0, P.bottom(), [(255, 255, 255, 0.18), (0, 0, 0, 0.12)], None, f))
            for sx in (P.left() + 30, P.right() - 30):
                c.drawCircle(sx, yc, 12, paint((120, 122, 126), f))
            draw_text(c, res, txt, x, yc + sz * 0.35, sz, font, ink, 0.97 * f, tr, "center")
            c.restore()


# ====================================================================== copied from L041 (restyled)

def draw_slip(c, R, a=1.0, lit=1.0, tape=True):
    """a manila label on the platform: a thin dark border, a reinforced string hole at the left (rect R)"""
    drop(c, R, 0.40 * a, 26, 14)
    c.drawRect(R, paint(_mix((200, 186, 150), CARD, lit), a))
    c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 250, 230, 0.12), (60, 46, 20, 0.08)], None, a))
    c.drawRect(R.makeInset(12, 12), paint(_mix(CARD_SH, (120, 96, 50), lit), 0.7 * a, stroke=4))
    if tape:
        cy = R.centerY()
        c.drawCircle(R.left() + 34, cy, 20, paint((214, 196, 150), a))
        c.drawCircle(R.left() + 34, cy, 20, paint((150, 126, 80), 0.8 * a, stroke=4))
        c.drawCircle(R.left() + 34, cy, 9, paint(PLAT_DK, a))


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


class NumeralLit(Item):
    """A J enamel board's numeral lights in the ACCENT (signal yellow) as its chapter starts (a small flash, a ring). (x, y) = the board's centre."""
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




# ====================================================================== stage 2 (chapters II-III, 1 Jan 2027 UTC): more items

class AvgDemo(Item):
    """2A (an ILLUSTRATION): n painted earners in a row with a painted bar above each (made-up heights, world px) and a dashed
    yellow AVERAGE line at the mean of the bars' CURRENT heights, so it follows them as a bar grows (no value is typed).
    sweep_t: a brightening runs along the bars (adding them up); line_t: the line draws on (dividing); grow = {i: (h1, t, dur)}
    makes bar i grow; the label rides the line at its left end. (x0, base_y) = the row's left end on the baseline.
    AvgDemo(x0, base_y, pitch, bar_w, heights, t_in, rgb=SAL, fig_h=150, grow=None, sweep_t=None, line_t=None, line_x=None,
            label='THE AVERAGE', label_size=74)"""
    z = 34

    def __init__(self, x0, base_y, pitch, bar_w, heights, t_in, rgb=SAL, fig_h=150, grow=None, sweep_t=None, line_t=None,
                 line_x=None, label="THE AVERAGE", label_size=74, t_out=None, z=None, sfx=True, bar_rgb=UNLIT_FILL):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.by, self.p, self.bw, self.hs = x0, base_y, pitch, bar_w, list(heights)
        self.rgb, self.fh, self.grow, self.sweep_t, self.line_t = rgb, fig_h, dict(grow or {}), sweep_t, line_t
        self.lx = line_x or (x0, x0 + pitch * len(heights))
        self.label, self.ls, self.bar_rgb = label, label_size, bar_rgb

    def h_at(self, i, t):
        h0 = self.hs[i]
        if i in self.grow:
            h1, tg, dg = self.grow[i]
            return h0 + (h1 - h0) * ease_in_out(ramp(t, tg, dg))
        return h0

    def line_y(self, t):
        return self.by - sum(self.h_at(i, t) for i in range(len(self.hs))) / len(self.hs)

    def bounds(self, res):
        top = self.by - max([self.hs[i] for i in range(len(self.hs))] + [g[0] for g in self.grow.values()]) - 200
        return skia.Rect.MakeLTRB(min(self.x0, self.lx[0]) - 200, top, max(self.x0 + self.p * len(self.hs), self.lx[1]) + 200,
                                  self.by + self.fh + 300)

    def cues(self):
        out = []
        if self.sfx and self.line_t:
            out.append(("pencil", self.line_t, 0.3, {}))
        if self.sfx:
            out += [("slide", g[1], 0.4, {}) for g in list(self.grow.values())[:1]]
        return out

    def texts_for_check(self, res, t=None):
        t = self.line_t + 1.0 if t is None else t
        if self.line_t is None or t < self.line_t:
            return []
        w = kit.text_width(res, self.label, self.ls, "head", 0.03)
        return [(self.label, self.ls, "head", (self.lx[0] + w / 2, self.line_y(t) - 30))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.4)
        if a <= 0:
            return
        n = len(self.hs)
        c.drawLine(self.x0, self.by, self.x0 + self.p * n, self.by, paint(EDGE_W, 0.55 * a, stroke=10))
        for i in range(n):
            x = self.x0 + (i + 0.5) * self.p
            h = self.h_at(i, t)
            sw = 0.0
            if self.sweep_t is not None:
                ts = self.sweep_t + i * 0.07
                sw = math.sin(math.pi * clamp((t - ts) / 0.35)) if t > ts else 0.0
            R = skia.Rect.MakeLTRB(x - self.bw / 2, self.by - h, x + self.bw / 2, self.by - 6)
            c.drawRect(R.makeOffset(12, 8), paint(SH, 0.30 * a, blur=10))
            c.drawRect(R, paint(_mix(self.bar_rgb, FINK, 0.6 * sw), 0.95 * a))
            c.drawRect(R, _vgrad(R.left(), R.top(), R.left(), R.bottom(), [(255, 255, 255, 0.10), (60, 50, 30, 0.10)], None, a))
            draw_figure(c, x, self.by + 30 + self.fh / 2, self.fh * (1 + 0.08 * sw), self.rgb, a, lit=1.0)
        if self.line_t is not None and t >= self.line_t:
            u = ease_out_cubic(ramp(t, self.line_t, 0.5))
            y = self.line_y(t)
            x0, x1 = self.lx
            xe = x0 + (x1 - x0) * u
            for (rgb, w, al) in ((SH, 22, 0.55), (ACC, 14, 1.0)):
                p = paint(rgb, a * al, stroke=w)
                p.setPathEffect(skia.DashPathEffect.Make([54.0, 30.0], 0))
                c.drawLine(x0, y, xe, y, p)
            if u > 0.5:
                draw_text(c, res, self.label, x0, y - 30, self.ls, "head", ACC, a * ramp(u, 0.5, 0.5), 0.03, "left")


class PBar(Item):
    """A painted bar rolled onto the platform. Horizontal: from (x0, y) to the right, h thick, centred on y; vertical=True: from
    (x0, y) UP (length > 0) or DOWN (length < 0), h wide, centred on x0. It rolls on from t_in over dur (a picture: no figure
    moves with it). ext=(L2, t2, dur2): a second part beyond the bar's end, HATCHED in rgb2 (e.g. the price part), rolled on at
    t2. inner=(text, size, font, ink, lit_t): a label INSIDE the bar near its far end (hidden before lit_t). lane=length: a faint
    painted lane (outline) of that length, laid out from t_in - lane_early (the row is laid out on arrival). pulse=(t, dur).
    tint=(rgb, t): the bar re-tints to rgb at t. lane_out: the lane fades once the chart is full. PBar(x0, y, length, h, t_in, rgb=SAL, dur=0.45, vertical=False, ...)"""
    z = 33

    def __init__(self, x0, y, length, h, t_in, rgb=SAL, dur=0.45, vertical=False, ext=None, rgb2=None, inner=None, lane=None,
                 lane_early=0.5, pulse=None, tint=None, t_out=None, z=None, sfx=True, edge=True, lane_out=None):
        super().__init__(t_in - (lane_early if lane else 0.0), t_out, z, sfx)
        self.lane_out = lane_out
        self.x0, self.y, self.L, self.h, self.t_bar, self.rgb, self.dur, self.v = x0, y, length, h, t_in, rgb, dur, vertical
        self.ext, self.rgb2, self.inner, self.lane, self.pulse, self.tint, self.edge = ext, rgb2 or FINK, inner, lane, pulse, tint, edge

    def _rect(self, a, b):
        """the rect from distance a to distance b along the bar"""
        if not self.v:
            return skia.Rect.MakeLTRB(self.x0 + min(a, b), self.y - self.h / 2, self.x0 + max(a, b), self.y + self.h / 2)
        lo, hi = min(a, b), max(a, b)
        if self.L >= 0:
            return skia.Rect.MakeLTRB(self.x0 - self.h / 2, self.y - hi, self.x0 + self.h / 2, self.y - lo)
        return skia.Rect.MakeLTRB(self.x0 - self.h / 2, self.y + lo, self.x0 + self.h / 2, self.y + hi)

    def end(self):
        """the bar's far end (world x for horizontal, world y for vertical)"""
        return self.x0 + self.L if not self.v else self.y - self.L

    def bounds(self, res):
        L = abs(self.L) + (self.ext[0] if self.ext else 0) + (abs(self.lane) if self.lane else 0)
        return skia.Rect.MakeXYWH(self.x0 - L - 300, self.y - L - 300, 2 * L + 600, 2 * L + 600)

    def cues(self):
        return [("tick", self.t_bar, 0.2, {})] if self.sfx and self.t_bar > 0.1 else []

    def texts_for_check(self, res, t=None):
        if not self.inner or (t is not None and t < self.inner[4]):
            return []
        s, size, font, ink, lit = self.inner
        w = kit.text_width(res, s, size, font, 0.03)
        if not self.v:
            return [(s, size, font, (self.x0 + self.L - 24 - w / 2, self.y + size * 0.35))]
        return [(s, size, font, (self.x0, self.end() + (size * 1.1 if self.L > 0 else -size * 0.4)))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        la = a * (1 - ramp(t, self.lane_out, 0.6)) if self.lane_out is not None else a
        if self.lane and la > 0:
            R0 = self._rect(0, abs(self.lane))
            c.drawRect(R0, paint(EDGE_W, 0.11 * la))
            c.drawRect(R0, paint(EDGE_W, 0.38 * la, stroke=6))
        u = ease_out_cubic(ramp(t, self.t_bar, self.dur))
        if u <= 0:
            return
        L = abs(self.L) * u
        R = self._rect(0, L)
        rgb = self.rgb
        if self.tint:
            rgb = _mix(self.rgb, self.tint[0], ramp(t, self.tint[1], 0.4))
        if self.pulse:
            pu = ramp(t, self.pulse[0], self.pulse[1])
            rgb = _mix(rgb, FINK, 0.45 * math.sin(math.pi * pu))
        c.drawRect(R.makeOffset(12, 8), paint(SH, 0.35 * a, blur=10))
        c.drawRect(R, paint(rgb, 0.96 * a))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.left(), R.bottom(), [(255, 255, 255, 0.12), (40, 30, 20, 0.12)], None, a))
        if self.ext:
            L2, t2, d2 = self.ext
            u2 = ease_out_cubic(ramp(t, t2, d2))
            if u2 > 0:
                R2 = self._rect(abs(self.L), abs(self.L) + L2 * u2)
                c.drawRect(R2, paint(self.rgb2, 0.30 * a))
                c.save(); c.clipRect(R2)
                step = 34.0
                k0 = R2.left() - R2.height()
                x = math.floor(k0 / step) * step
                p = paint(self.rgb2, 0.85 * a, stroke=9)
                while x < R2.right() + R2.height():
                    c.drawLine(x, R2.bottom(), x + R2.height(), R2.top(), p)
                    x += step
                c.restore()
                c.drawRect(R2, paint(self.rgb2, 0.9 * a, stroke=5))
        if self.inner and self.inner[4] is not None and t >= self.inner[4]:
            s, size, font, ink, lit = self.inner
            v = ramp(t, lit, 0.2)
            if not self.v:
                draw_text(c, res, s, self.x0 + L - 24, self.y + size * 0.35, size, font, ink, a * v, 0.03, "right")
            else:
                yy = self.end() + (size * 1.1 if self.L > 0 else -size * 0.4)
                draw_text(c, res, s, self.x0, yy, size, font, ink, a * v, 0.03, "center")


class TileMarks(Item):
    """A ratio as a picture: copies of a shorter bar laid along a longer one. n yellow outlined boxes of length seg from (x0, y)
    rightwards (h thick, centred on y), one after another from t_in (step s apart), then a dashed remainder box of length rem.
    TileMarks(x0, y, seg, h, n, rem, t_in, step=0.12)"""
    z = 58

    def __init__(self, x0, y, seg, h, n, rem, t_in, step=0.12, width=10, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.seg, self.h, self.n, self.rem, self.step, self.wd = x0, y, seg, h, n, rem, step, width

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y - self.h - 200, self.seg * (self.n + 1) + 400, self.h * 2 + 400)

    def cues(self):
        return [("pencil", self.t_in, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t_in:
            return
        for k in range(self.n + (1 if self.rem > 1 else 0)):
            u = ease_out_cubic(ramp(t, self.t_in + k * self.step, 0.18))
            if u <= 0:
                continue
            L = self.seg if k < self.n else self.rem
            x = self.x0 + k * self.seg
            R = skia.Rect.MakeXYWH(x + 6, self.y - self.h / 2 - 10 - 14 * (1 - u), L - 12, self.h + 20)
            c.drawRect(R, paint(SH, 0.45 * a * u, stroke=self.wd + 8, blur=4))
            p = paint(ACC, a * u, stroke=self.wd)
            if k >= self.n:
                p.setPathEffect(skia.DashPathEffect.Make([22.0, 14.0], 0))
            c.drawRect(R, p)


class BoxMark(Item):
    """A yellow rectangle painted round something, drawn on (its perimeter) at t_in. BoxMark(x0, y0, x1, y1, t_in, dur=0.35)"""
    z = 57

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.35, width=12, rgb=ACC, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.R = skia.Rect.MakeLTRB(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        self.dur, self.wd, self.rgb = dur, width, rgb

    def bounds(self, res):
        return self.R.makeOutset(200, 200)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        path = skia.Path(); path.addRect(self.R)
        meas = skia.PathMeasure(path, False); L_ = meas.getLength()
        seg = skia.Path(); meas.getSegment(0, L_ * u, seg, True)
        c.drawPath(seg, paint(SH, 0.5 * a, stroke=self.wd + 8, blur=5))
        c.drawPath(seg, paint(self.rgb, a, stroke=self.wd))


class VBracket(Item):
    """A vertical bracket drawn on: a line from y0 to y1 at x with end ticks `tick` long (negative = to the left)."""
    z = 55

    def __init__(self, x, y0, y1, t_in, tick=-40, dur=0.4, width=12, rgb=ACC, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y0, self.y1, self.tick, self.dur, self.wd, self.rgb = x, y0, y1, tick, dur, width, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - abs(self.tick) - 200, min(self.y0, self.y1) - 200, self.x + abs(self.tick) + 200,
                                  max(self.y0, self.y1) + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap)
        ye = self.y0 + (self.y1 - self.y0) * u
        c.drawLine(self.x + self.tick, self.y0, self.x, self.y0, p)
        c.drawLine(self.x, self.y0, self.x, ye, p)
        if u > 0.98:
            c.drawLine(self.x, self.y1, self.x + self.tick, self.y1, p)


class Dot(Item):
    """A painted point that pops in at t_in (a filled disc with a dark rim): a known data point. Dot(x, y, r, t_in, rgb=FINK)"""
    z = 62

    def __init__(self, x, y, r, t_in, rgb=FINK, rim=ON_ACC, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.rgb, self.rim = x, y, r, rgb, rim

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 3, self.y - self.r * 3, self.r * 6, self.r * 6)

    def draw(self, c, res, t):
        u = ease_out_back(ramp(t, self.t_in, 0.3)); a = self.fade(t) * ramp(t, self.t_in, 0.1)
        if a <= 0:
            return
        r = self.r * u
        c.drawCircle(self.x + 5, self.y + 5, r * 1.15, paint(SH, 0.5 * a, blur=5))
        c.drawCircle(self.x, self.y, r, paint(self.rgb, a))
        c.drawCircle(self.x, self.y, r, paint(self.rim, 0.8 * a, stroke=max(4.0, r * 0.22)))


class Hatch(Item):
    """Diagonal hatching painted over a rect (a marked zone: e.g. 'not strictly comparable'), fading in at t_in; pulse_t: it
    brightens once. Hatch(x0, y0, x1, y1, t_in, rgb=FINK, a=0.22)"""
    z = 28

    def __init__(self, x0, y0, x1, y1, t_in, rgb=FINK, alpha=0.22, step=60.0, width=10, pulse_t=None, t_out=None, z=None,
                 outline=True):
        super().__init__(t_in, t_out, z, False)
        self.R = skia.Rect.MakeLTRB(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        self.rgb, self.al, self.step, self.wd, self.pulse_t, self.outline = rgb, alpha, step, width, pulse_t, outline

    def bounds(self, res):
        return self.R.makeOutset(100, 100)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.5)
        if a <= 0:
            return
        k = 1.0
        if self.pulse_t is not None:
            k = 1.0 + 1.6 * math.sin(math.pi * clamp((t - self.pulse_t) / 0.6)) * (t > self.pulse_t) + 0.5 * ramp(t, self.pulse_t, 0.6)
        R = self.R
        c.save(); c.clipRect(R)
        x = math.floor((R.left() - R.height()) / self.step) * self.step
        p = paint(self.rgb, clamp(self.al * k) * a, stroke=self.wd)
        while x < R.right():
            c.drawLine(x, R.bottom(), x + R.height(), R.top(), p)
            x += self.step
        c.restore()
        if self.outline:
            pp = paint(self.rgb, clamp(0.45 * k) * a, stroke=6)
            pp.setPathEffect(skia.DashPathEffect.Make([40.0, 26.0], 0))
            c.drawRect(R, pp)


class MiniBoard(Item):
    """A small black train-indicator board (the U boards' cousin) with slots: rows = [dict(text, sub, t)] slide in as white
    tin plates at t (the sub painted yellow at the plate's right end); dict(text, sub, empty=True, mark_t) is an EMPTY slot:
    its name painted pale in the recess, the sub beside it, and at mark_t its outline flashes yellow (what is missing).
    MiniBoard(x, y, w, h, t_in, rows, size=84, sub_size=66). (x, y) = centre."""
    z = 36

    def __init__(self, x, y, w, h, t_in, rows, size=84, sub_size=66, t_out=None, z=None, sfx=True, caption=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rows, self.size, self.ss, self.caption = x, y, w, h, list(rows), size, sub_size, caption

    def _slot(self, k):
        n = len(self.rows)
        top = self.y - self.h / 2 + 70
        sh = (self.h - 140) / n
        return skia.Rect.MakeLTRB(self.x - self.w / 2 + 70, top + k * sh + 16, self.x + self.w / 2 - 70, top + (k + 1) * sh - 16)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("slide", r_["t"], 0.4, {}) for r_ in self.rows if self.sfx and not r_.get("empty") and r_.get("t", 0) > 0.1]

    def texts_for_check(self, res, t=None):
        out = []
        for k, r_ in enumerate(self.rows):
            S = self._slot(k)
            if not r_.get("empty") and t is not None and t < r_["t"] + 0.4:
                continue
            w = kit.text_width(res, r_["text"], self.size, "head", 0.04)
            out.append((r_["text"], self.size, "head", (S.left() + 60 + w / 2, S.centerY() + self.size * 0.34)))
            if r_.get("sub"):
                w2 = kit.text_width(res, r_["sub"], self.ss, "condb", 0.04)
                out.append((r_["sub"], self.ss, "condb", (S.right() - 50 - w2 / 2, S.centerY() + self.ss * 0.34)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.5 * a, 50, 24, rr=18)
        c.drawRRect(skia.RRect.MakeRectXY(R, 18, 18), paint(INDIC, a))
        c.drawRRect(skia.RRect.MakeRectXY(R.makeInset(16, 16), 12, 12), paint((70, 72, 76), 0.8 * a, stroke=6))
        for sx, sy in ((R.left() + 40, R.top() + 40), (R.right() - 40, R.top() + 40), (R.left() + 40, R.bottom() - 40),
                       (R.right() - 40, R.bottom() - 40)):
            c.drawCircle(sx, sy, 12, paint((120, 122, 126), a))
        for k, r_ in enumerate(self.rows):
            S = self._slot(k)
            c.drawRect(S, paint((8, 8, 9), a))
            if r_.get("empty"):
                draw_text(c, res, r_["text"], S.left() + 60, S.centerY() + self.size * 0.34, self.size, "head", (112, 114, 116), a, 0.04, "left")
                if r_.get("sub"):
                    draw_text(c, res, r_["sub"], S.right() - 50, S.centerY() + self.ss * 0.34, self.ss, "condb", (200, 200, 192), a, 0.04, "right")
                mt = r_.get("mark_t")
                if mt is not None and t >= mt:
                    u = ramp(t, mt, 0.4)
                    p = paint(ACC, a * (0.35 + 0.65 * (1 - u) ** 2 + 0.3), stroke=10)
                    p.setPathEffect(skia.DashPathEffect.Make([40.0, 24.0], 0))
                    c.drawRect(S.makeOutset(8, 8), p)
                continue
            u = ease_out_cubic(ramp(t, r_["t"], 0.4))
            if u <= 0:
                continue
            c.save(); c.clipRect(S.makeOutset(4, 4))
            P = S.makeOffset(-(1 - u) * S.width(), 0).makeInset(8, 8)
            c.drawRect(P, paint((240, 240, 234), 0.97 * a))
            c.drawRect(P, _vgrad(0, P.top(), 0, P.bottom(), [(255, 255, 255, 0.18), (0, 0, 0, 0.12)], None, a))
            draw_text(c, res, r_["text"], P.left() + 52, P.centerY() + self.size * 0.34, self.size, "head", (24, 24, 26), a, 0.04, "left")
            if r_.get("sub"):
                sw = kit.text_width(res, r_["sub"], self.ss, "condb", 0.04)
                B = skia.Rect.MakeLTRB(P.right() - sw - 90, P.top() + 16, P.right() - 16, P.bottom() - 16)
                c.drawRect(B, paint(ACC, a))
                draw_text(c, res, r_["sub"], P.right() - 53, P.centerY() + self.ss * 0.34, self.ss, "condb", ON_ACC, a, 0.04, "right")
            c.restore()


class CellBar(Item):
    """100 cells in a row (each = 1 %), a part of a whole: groups = [dict(n=cells (may be fractional), rgb, lit_t, dur)] fill
    left to right in their colour at lit_t (the last cell of a fractional group is filled in part); unlit cells are pale
    outlines laid out from t_in. CellBar(x0, y, w, h, t_in, groups, n=100). (x0, y) = the left end, vertical centre."""
    z = 34

    def __init__(self, x0, y, w, h, t_in, groups, n=100, gap=5.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.w, self.h, self.groups, self.n, self.gap = x0, y, w, h, list(groups), n, gap

    def cell_x(self, k):
        return self.x0 + k * self.w / self.n

    def group_x(self, g):
        """(x_start, x_end) of group g"""
        s = sum(gg["n"] for gg in self.groups[:g])
        return self.cell_x(s), self.cell_x(s + self.groups[g]["n"])

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y - self.h, self.w + 400, self.h * 2)

    def cues(self):
        return [("tick", g["lit_t"], 0.25, {}) for g in self.groups if self.sfx and g.get("lit_t")]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        cw = self.w / self.n
        top, bot = self.y - self.h / 2, self.y + self.h / 2
        for k in range(self.n):
            R = skia.Rect.MakeLTRB(self.cell_x(k) + self.gap / 2, top, self.cell_x(k + 1) - self.gap / 2, bot)
            c.drawRect(R, paint(EDGE_W, 0.08 * a))
            c.drawRect(R, paint(EDGE_W, 0.30 * a, stroke=3))
        s = 0.0
        for g in self.groups:
            lt = g.get("lit_t")
            if lt is not None and t >= lt:
                u = ease_out_cubic(ramp(t, lt, g.get("dur", 0.5)))
                filled = g["n"] * u
                k = 0.0
                while k < filled - 1e-6:
                    part = min(1.0, filled - k)
                    x0 = self.cell_x(s + k) + self.gap / 2
                    x1 = self.cell_x(s + k) + cw * part - (self.gap / 2 if part >= 0.999 else 0)
                    c.drawRect(skia.Rect.MakeLTRB(x0, top + 3, max(x0 + 2, x1), bot - 3), paint(g["rgb"], 0.95 * a))
                    k += 1.0
            s += g["n"]


class FanBand(Item):
    """A translucent band joining a span of one bar to a span of another (who holds what): the quadrilateral (ax0, ay)-(ax1, ay)
    -(bx1, by)-(bx0, by), fading in at t_in. FanBand(ax0, ax1, ay, bx0, bx1, by, t_in, rgb=ACC, alpha=0.30)"""
    z = 26

    def __init__(self, ax0, ax1, ay, bx0, bx1, by, t_in, rgb=ACC, alpha=0.30, dur=0.5, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.pts, self.rgb, self.al, self.dur = (ax0, ax1, ay, bx0, bx1, by), rgb, alpha, dur

    def bounds(self, res):
        ax0, ax1, ay, bx0, bx1, by = self.pts
        return skia.Rect.MakeLTRB(min(ax0, bx0) - 100, min(ay, by) - 100, max(ax1, bx1) + 100, max(ay, by) + 100)

    def draw(self, c, res, t):
        a = self.fade(t) * ease_out_cubic(ramp(t, self.t_in, self.dur))
        if a <= 0:
            return
        ax0, ax1, ay, bx0, bx1, by = self.pts
        p = skia.Path(); p.moveTo(ax0, ay); p.lineTo(ax1, ay); p.lineTo(bx1, by); p.lineTo(bx0, by); p.close()
        c.drawPath(p, paint(self.rgb, self.al * a))
        c.drawPath(p, paint(self.rgb, 0.6 * a, stroke=5))


class Loupe(Item):
    """A round magnifying glass laid on the platform (a steel rim): it shows the world around (fx, fy) magnified mag times,
    centred at (x, y), radius r. segs = [((x0, y0), (x1, y1), rgb, width)] are re-drawn inside it at mag (their widths are
    kept, so a hair's gap between two lines shows); a thin line joins the glass to the spot (a small ring there).
    Loupe(x, y, r, fx, fy, mag, segs, t_in)"""
    z = 66

    def __init__(self, x, y, r, fx, fy, mag, segs, t_in, t_out=None, z=None, sfx=True, dots=()):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.fx, self.fy, self.mag, self.segs, self.dots = x, y, r, fx, fy, mag, list(segs), list(dots)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.x, self.fx) - self.r - 200, min(self.y, self.fy) - self.r - 200,
                                  max(self.x, self.fx) + self.r + 200, max(self.y, self.fy) + self.r + 200)

    def cues(self):
        return [("pop", self.t_in, 0.3, {})] if self.sfx else []

    def _m(self, px, py):
        return self.x + (px - self.fx) * self.mag, self.y + (py - self.fy) * self.mag

    def draw(self, c, res, t):
        u = ease_out_back(ramp(t, self.t_in, 0.4)); a = self.fade(t) * ramp(t, self.t_in, 0.15)
        if a <= 0:
            return
        r = self.r * max(0.01, u)
        dx, dy = self.x - self.fx, self.y - self.fy
        d = math.hypot(dx, dy) or 1.0
        c.drawLine(self.fx + dx / d * 46, self.fy + dy / d * 46, self.x - dx / d * r, self.y - dy / d * r, paint(STEEL, 0.9 * a, stroke=8))
        c.drawCircle(self.fx, self.fy, 46, paint(STEEL, 0.9 * a, stroke=8))
        c.drawCircle(self.x + 16, self.y + 20, r * 1.06, paint(SH, 0.5 * a, blur=18))
        c.save()
        clip = skia.Path(); clip.addCircle(self.x, self.y, r)
        c.clipPath(clip, skia.ClipOp.kIntersect, True)
        c.drawCircle(self.x, self.y, r, paint(_mix(PLAT, (40, 42, 44), 0.35), a))
        for (p0, p1, rgb, w) in self.segs:
            x0, y0 = self._m(*p0); x1, y1 = self._m(*p1)
            c.drawLine(x0, y0, x1, y1, paint(rgb, a, stroke=w))
        for (px, py, rr, rgb) in self.dots:
            mx, my = self._m(px, py)
            c.drawCircle(mx, my, rr, paint(rgb, a))
            c.drawCircle(mx, my, rr, paint(ON_ACC, 0.8 * a, stroke=5))
        c.drawCircle(self.x, self.y, r, _rgrad(self.x - r * 0.4, self.y - r * 0.5, r * 1.6,
                                               [(255, 255, 255, 0.16), (255, 255, 255, 0.0), (0, 0, 0, 0.10)], None, a))
        c.restore()
        c.drawCircle(self.x, self.y, r, paint(STEEL, a, stroke=26))
        c.drawCircle(self.x, self.y, r + 13, paint((90, 94, 100), a, stroke=4))


class LitTxt2(LitTxt):
    """A LitTxt with a second stage: dim_rgb -> rgb at lit_t, then -> rgb2 at lit2 (e.g. ghost -> white on its word -> yellow
    when it is named). LitTxt2(text, x, y, size, t_in, lit_t, lit2, rgb=FINK, rgb2=ACC, dim_rgb=GHOST, **Txt_kwargs)"""

    def __init__(self, text, x, y, size, t_in, lit_t, lit2, rgb=FINK, rgb2=ACC, dim_rgb=GHOST, **k):
        super().__init__(text, x, y, size, t_in, lit_t, rgb=rgb, dim_rgb=dim_rgb, **k)
        self.lit2, self.rgb2 = lit2, rgb2

    def draw(self, c, res, t):
        v = ramp(t, self.lit_t, 0.3)
        self.rgb = _mix(_mix(self.dim_rgb, self.lit_rgb, v), self.rgb2, ramp(t, self.lit2, 0.25))
        kit.Txt.draw(self, c, res, t)


# ====================================================================== stage 3 (chapters IV-V): new items


def draw_person(c, x, y, h, fill, a=1.0, skirt=False):
    """A painted standing person (the sign-painter's pictogram, as on station signs): the figure of draw_figure, filled; with
    skirt=True the usual sign for women (a flared tunic to the knees). Both neutral, same colour, same height. (x, y) = centre."""
    if a <= 0:
        return
    hr = h * 0.12
    top = y - h / 2
    p = paint(fill, a)
    c.drawCircle(x, top + hr, hr, p)
    bt = top + 2 * hr + h * 0.04
    sw = h * 0.40
    arms = skia.Path()
    aw = h * 0.085
    for sx in (-1, 1):
        ax0 = x + sx * (sw / 2 + h * 0.03)
        p_ = skia.Path()
        p_.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(ax0 - aw / 2, bt + h * 0.02, ax0 + aw / 2, bt + h * 0.38), aw * 0.5, aw * 0.5))
        p_.transform(skia.Matrix.RotateDeg(-sx * 7, skia.Point(ax0, bt)))
        arms.addPath(p_)
    c.drawPath(arms, p)
    body = skia.Path()
    lg = h * 0.125
    if skirt:
        wb = bt + h * 0.20                                  # waist
        hem = bt + h * 0.52                                 # the tunic's hem
        body.moveTo(x - sw / 2 + h * 0.06, bt)
        body.lineTo(x + sw / 2 - h * 0.06, bt)
        body.quadTo(x + sw / 2, bt, x + sw / 2, bt + h * 0.06)
        body.lineTo(x + h * 0.13, wb)
        body.lineTo(x + h * 0.26, hem)
        body.lineTo(x - h * 0.26, hem)
        body.lineTo(x - h * 0.13, wb)
        body.lineTo(x - sw / 2, bt + h * 0.06)
        body.quadTo(x - sw / 2, bt, x - sw / 2 + h * 0.06, bt)
        body.close()
        legs_top = hem - h * 0.02
    else:
        bb = bt + h * 0.42
        hw = h * 0.30
        body.moveTo(x - sw / 2 + h * 0.06, bt)
        body.lineTo(x + sw / 2 - h * 0.06, bt)
        body.quadTo(x + sw / 2, bt, x + sw / 2, bt + h * 0.06)
        body.lineTo(x + hw / 2, bb)
        body.lineTo(x - hw / 2, bb)
        body.lineTo(x - sw / 2, bt + h * 0.06)
        body.quadTo(x - sw / 2, bt, x - sw / 2 + h * 0.06, bt)
        body.close()
        legs_top = bb - h * 0.02
    c.drawPath(body, p)
    for sx in (-1, 1):
        x0 = x + sx * h * 0.018
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(min(x0, x0 + sx * lg), legs_top, max(x0, x0 + sx * lg), y + h / 2),
                                          lg * 0.45, lg * 0.45), p)


class PersonFig(Item):
    """A large painted person on the platform (women / men pictograms, both in the same world's colour): painted in at t_in
    (a quick rise), pulse=(t, dur) brightens once. PersonFig(x, y, h, t_in, rgb=SAL, skirt=False). (x, y) = centre."""
    z = 34

    def __init__(self, x, y, h, t_in, rgb=SAL, skirt=False, pulse=None, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.h, self.rgb, self.skirt, self.pulse = x, y, h, rgb, skirt, pulse

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.h, self.y - self.h, self.h * 2, self.h * 2)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.35)); a = self.fade(t) * u
        if a <= 0:
            return
        rgb = self.rgb
        if self.pulse:
            rgb = _mix(rgb, FINK, 0.45 * math.sin(math.pi * ramp(t, self.pulse[0], self.pulse[1])))
        c.save(); c.translate(10, 12)
        draw_person(c, self.x, self.y, self.h * (0.9 + 0.1 * u), SH, 0.35 * a, self.skirt)
        c.restore()
        draw_person(c, self.x, self.y, self.h * (0.9 + 0.1 * u), rgb, 0.96 * a, self.skirt)


class ClockFace(Item):
    """A round station clock lying on the platform (steel rim, white face, 12 ticks, two hands; no numbers): the hands sweep
    from spin_t over dur (turns = minute-hand turns): hours being counted. ClockFace(x, y, r, t_in, spin_t=None, turns=1.0)."""
    z = 35

    def __init__(self, x, y, r, t_in, spin_t=None, turns=1.0, dur=1.2, rgb=SAL, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.spin_t, self.turns, self.dur, self.rgb = x, y, r, spin_t, turns, dur, rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 1.5, self.y - self.r * 1.5, self.r * 3, self.r * 3)

    def cues(self):
        return [("tick", self.spin_t, 0.3, {})] if self.sfx and self.spin_t else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + r * 0.08, y + r * 0.08, r * 1.10, paint(SH, 0.45 * a, blur=r * 0.10))
        c.drawCircle(x, y, r * 1.10, _rgrad(x - r * 0.4, y - r * 0.4, r * 1.7, [(232, 236, 240), STEEL, (92, 96, 102)], None, a))
        c.drawCircle(x, y, r, paint((248, 246, 238), a))
        c.drawCircle(x, y, r * 0.97, paint(self.rgb, 0.85 * a, stroke=r * 0.04))
        for k in range(12):
            ang = math.radians(k * 30)
            l0 = r * (0.74 if k % 3 == 0 else 0.82)
            c.drawLine(x + math.sin(ang) * l0, y - math.cos(ang) * l0, x + math.sin(ang) * r * 0.90, y - math.cos(ang) * r * 0.90,
                       paint(INK, 0.85 * a, stroke=r * (0.07 if k % 3 == 0 else 0.035)))
        u = ease_in_out(ramp(t, self.spin_t, self.dur)) if self.spin_t is not None else 0.0
        mang = math.radians(300 + 360 * self.turns * u)
        hang = math.radians(250 + 30 * self.turns * u)
        for ang, L_, w in ((hang, 0.50, 0.10), (mang, 0.76, 0.06)):
            p = paint(INK, a, stroke=r * w); p.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawLine(x, y, x + math.sin(ang) * r * L_, y - math.cos(ang) * r * L_, p)
        c.drawCircle(x, y, r * 0.08, paint(self.rgb, a))


class CellSquare(Item):
    """A 100-cell square (10 x 10, 1 cell = 1 %): n cells (may be fractional: the last one filled in part) paint in, row by
    row from the top-left, from lit_t over dur; unlit cells are pale outlines laid out from t_in. pulse_t flares the filled
    cells once. CellSquare(x0, y0, cell, t_in, n, lit_t, dur=0.9, rgb=SAL). (x0, y0) = top-left."""
    z = 34

    def __init__(self, x0, y0, cell, t_in, n, lit_t, dur=0.9, rgb=SAL, gap=8.0, pulse_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.cell, self.n, self.lit_t, self.dur, self.rgb, self.gap = x0, y0, cell, n, lit_t, dur, rgb, gap
        self.pulse_t = pulse_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y0 - 200, self.cell * 10 + 400, self.cell * 10 + 400)

    def cues(self):
        return [("tick", self.lit_t, 0.3, {})] if self.sfx and self.lit_t else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        g, cs = self.gap, self.cell
        pu = 0.0
        if self.pulse_t is not None:
            pu = math.sin(math.pi * clamp((t - self.pulse_t) / 0.6)) if t > self.pulse_t else 0.0
        filled = self.n * ease_out_cubic(ramp(t, self.lit_t, self.dur)) if self.lit_t is not None else 0.0
        for k in range(100):
            r_, q_ = divmod(k, 10)
            R = skia.Rect.MakeXYWH(self.x0 + q_ * cs + g / 2, self.y0 + r_ * cs + g / 2, cs - g, cs - g)
            c.drawRect(R, paint(EDGE_W, 0.07 * a))
            c.drawRect(R, paint(EDGE_W, 0.30 * a, stroke=3))
            part = clamp(filled - k)
            if part > 0:
                F_ = skia.Rect.MakeXYWH(R.left() + 3, R.top() + 3, (R.width() - 6) * part, R.height() - 6)
                c.drawRect(F_, paint(_mix(self.rgb, FINK, 0.45 * pu), 0.95 * a))


def draw_form(c, R, a=1.0, header=(70, 110, 150), rows=14, box_row=None, box_u=0.0, seed=1.0):
    """A generic printed form on cream paper (an ILLUSTRATION: grey rows, no words): a header band, a ₹-box at the top left
    (drawn, not typed), two columns of grey rows; box_row is outlined in yellow as box_u goes 0 -> 1 (the row that matters)."""
    drop(c, R, 0.40 * a, 30, 16)
    c.drawRect(R, paint(PAPER, a))
    c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.10), (80, 70, 50, 0.08)], None, a))
    w, h = R.width(), R.height()
    Hd = skia.Rect.MakeLTRB(R.left() + w * 0.06, R.top() + h * 0.05, R.right() - w * 0.06, R.top() + h * 0.13)
    c.drawRect(Hd, paint(header, 0.85 * a))
    B = skia.Rect.MakeXYWH(R.left() + w * 0.06, R.top() + h * 0.17, h * 0.09, h * 0.09)
    c.drawRect(B, paint(INK, 0.7 * a, stroke=max(3.0, w * 0.006)))
    for k in range(rows):
        yy = R.top() + h * 0.31 + k * (h * 0.62 / rows)
        lw = w * (0.30 + 0.25 * _hash(seed * 7.1 + k))
        c.drawRect(skia.Rect.MakeXYWH(R.left() + w * 0.06, yy, lw, h * 0.018), paint((168, 162, 150), 0.8 * a))
        c.drawRect(skia.Rect.MakeXYWH(R.left() + w * 0.66, yy - h * 0.012, w * 0.28, h * 0.04), paint((150, 144, 132), 0.55 * a, stroke=2))
        if box_row == k and box_u > 0:
            Bx = skia.Rect.MakeXYWH(R.left() + w * 0.03, yy - h * 0.03, w * 0.94, h * 0.08)
            path = skia.Path(); path.addRect(Bx)
            meas = skia.PathMeasure(path, False); L_ = meas.getLength()
            seg = skia.Path(); meas.getSegment(0, L_ * box_u, seg, True)
            c.drawPath(seg, paint(ACC_DK, a, stroke=max(5.0, w * 0.012)))


class ReturnForm(Item):
    """A generic return form lying on the platform (ILLUSTRATION: grey rows, no words; label it outside): one row boxed in
    yellow at box_t. ReturnForm(x, y, w, h, t_in, box_t=None, box_row=10, rot=0). (x, y) = centre."""
    z = 36

    def __init__(self, x, y, w, h, t_in, box_t=None, box_row=10, rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.box_t, self.box_row, self.rot = x, y, w, h, box_t, box_row, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pencil", self.box_t, 0.3, {})] if self.sfx and self.box_t else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        bu = ease_out_cubic(ramp(t, self.box_t, 0.4)) if self.box_t is not None else 0.0
        draw_form(c, R, a, box_row=self.box_row, box_u=bu)
        c.restore()


class LetterOut(Item):
    """A manila envelope lying on the platform; at slide_t a generic letter (ILLUSTRATION: a grey header, grey rows, a
    signature line; no words) slides up out of its open mouth by dist. LetterOut(x, y, w, h, t_in, slide_t, dist=None).
    (x, y) = the envelope's centre."""
    z = 36

    def __init__(self, x, y, w, h, t_in, slide_t, dist=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.slide_t = x, y, w, h, slide_t
        self.lw, self.lh = w * 0.84, h * 1.55
        self.dist = dist if dist is not None else self.lh * 0.78

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h - self.lh * 1.2, self.w * 2, self.h * 2 + self.lh * 1.2)

    def cues(self):
        return [("slide", self.slide_t, 0.5, {})] if self.sfx and self.slide_t else []

    def letter_rect(self, t):
        u = ease_out_cubic(ramp(t, self.slide_t, 0.6)) if self.slide_t is not None else 0.0
        top = self.y - self.h / 2 + 30 - self.dist * u
        return skia.Rect.MakeXYWH(self.x - self.lw / 2, top, self.lw, self.lh)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        E_ = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, E_, 0.45 * a, 34, 18)
        c.drawRect(E_, paint((196, 170, 118), a))                            # the envelope's back (inside)
        Lr = self.letter_rect(t)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(Lr.left() - 60, Lr.top() - 60, Lr.right() + 60, E_.bottom()))
        c.drawRect(Lr.makeOffset(10, 14), paint(SH, 0.30 * a, blur=10))
        c.drawRect(Lr, paint(PAPER, a))
        w, h = Lr.width(), Lr.height()
        c.drawRect(skia.Rect.MakeXYWH(Lr.left() + w * 0.08, Lr.top() + h * 0.05, w * 0.50, h * 0.045), paint((120, 124, 130), 0.85 * a))
        c.drawRect(skia.Rect.MakeXYWH(Lr.right() - w * 0.30, Lr.top() + h * 0.05, w * 0.22, h * 0.025), paint((168, 162, 150), 0.8 * a))
        for k in range(12):
            yy = Lr.top() + h * 0.16 + k * h * 0.045
            lw = w * (0.60 + 0.24 * _hash(k * 3.3 + 1.7)) if k % 4 != 3 else w * 0.42
            c.drawRect(skia.Rect.MakeXYWH(Lr.left() + w * 0.08, yy, lw, h * 0.014), paint((170, 164, 152), 0.8 * a))
        sig = skia.Path()
        sx0, sy0 = Lr.left() + w * 0.55, Lr.top() + h * 0.76
        sig.moveTo(sx0, sy0)
        sig.cubicTo(sx0 + w * 0.08, sy0 - h * 0.05, sx0 + w * 0.12, sy0 + h * 0.04, sx0 + w * 0.22, sy0 - h * 0.02)
        sig.cubicTo(sx0 + w * 0.28, sy0 - h * 0.05, sx0 + w * 0.30, sy0 + h * 0.02, sx0 + w * 0.36, sy0)
        c.drawPath(sig, paint((60, 70, 110), 0.75 * a, stroke=max(3.0, w * 0.008)))
        c.drawRect(skia.Rect.MakeXYWH(sx0, sy0 + h * 0.03, w * 0.36, 3), paint((150, 144, 132), 0.8 * a))
        c.restore()
        # the envelope's front (a pocket below the mouth) and its open flap above
        Fr = skia.Rect.MakeLTRB(E_.left(), E_.top() + self.h * 0.12, E_.right(), E_.bottom())
        front = skia.Path()
        front.moveTo(Fr.left(), Fr.top()); front.lineTo(Fr.centerX(), Fr.top() + self.h * 0.38); front.lineTo(Fr.right(), Fr.top())
        front.lineTo(Fr.right(), Fr.bottom()); front.lineTo(Fr.left(), Fr.bottom()); front.close()
        c.drawPath(front, paint((226, 204, 150), a))
        c.drawPath(front, _vgrad(Fr.left(), Fr.top(), Fr.right(), Fr.bottom(), [(255, 250, 230, 0.14), (60, 46, 20, 0.12)], None, a))
        c.drawLine(Fr.left(), Fr.bottom(), Fr.centerX(), Fr.top() + self.h * 0.38, paint((170, 146, 96), 0.7 * a, stroke=4))
        c.drawLine(Fr.right(), Fr.bottom(), Fr.centerX(), Fr.top() + self.h * 0.38, paint((170, 146, 96), 0.7 * a, stroke=4))
        flap = skia.Path()
        flap.moveTo(E_.left(), E_.top()); flap.lineTo(E_.centerX(), E_.top() - self.h * 0.30); flap.lineTo(E_.right(), E_.top()); flap.close()
        c.drawPath(flap, paint((208, 184, 132), a))
        c.drawPath(flap, paint((160, 136, 88), 0.7 * a, stroke=4))


class PlatformMirror(Item):
    """The convex safety mirror of a platform (seen flat): a steel rim with a bracket, a dark glass; at show_t a reflection
    fades in (kind 'form': a generic return form, grey rows, no words; 'slips': a stack of return slips), and at glint_t a
    bright band sweeps across the glass. PlatformMirror(x, y, r, t_in, show_t=None, glint_t=None, kind='form')."""
    z = 37

    def __init__(self, x, y, r, t_in, show_t=None, glint_t=None, kind="form", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.show_t, self.glint_t, self.kind = x, y, r, show_t, glint_t, kind

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 1.6, self.y - self.r * 1.6, self.r * 3.2, self.r * 3.4)

    def cues(self):
        return [("pop", self.glint_t, 0.3, {})] if self.sfx and self.glint_t else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawRect(skia.Rect.MakeXYWH(x - r * 0.06, y + r * 0.95, r * 0.12, r * 0.50), paint((70, 74, 80), a))   # the bracket
        c.drawCircle(x + r * 0.06, y + r * 0.08, r * 1.08, paint(SH, 0.5 * a, blur=r * 0.08))
        c.drawCircle(x, y, r * 1.08, _rgrad(x - r * 0.4, y - r * 0.5, r * 1.8, [(236, 240, 244), STEEL, (80, 84, 90)], None, a))
        c.save()
        clip = skia.Path(); clip.addCircle(x, y, r)
        c.clipPath(clip, skia.ClipOp.kIntersect, True)
        c.drawCircle(x, y, r, _rgrad(x - r * 0.3, y - r * 0.3, r * 1.4, [(120, 136, 150), (62, 72, 84), (30, 34, 40)], None, a))
        v = ease_out_cubic(ramp(t, self.show_t, 0.5)) if self.show_t is not None else 0.0
        if v > 0:
            if self.kind == "form":
                R = skia.Rect.MakeXYWH(x - r * 0.42, y - r * 0.58, r * 0.84, r * 1.16)
                c.save(); c.translate(x, y); c.rotate(-6); c.translate(-x, -y)
                draw_form(c, R, a * v, rows=9, seed=3.0)
                c.restore()
            else:
                for k in range(9):
                    S = skia.Rect.MakeXYWH(x - r * 0.55 + k * r * 0.02, y - r * 0.50 + k * r * 0.11, r * 1.00, r * 0.16)
                    c.drawRect(S.makeOffset(6, 8), paint(SH, 0.35 * a * v, blur=6))
                    c.drawRect(S, paint(PAPER, a * v))
                    c.drawRect(skia.Rect.MakeXYWH(S.left() + r * 0.06, S.top() + r * 0.05, r * 0.45, r * 0.03), paint((168, 162, 150), 0.8 * a * v))
        c.drawCircle(x, y, r, _rgrad(x, y, r, [(0, 0, 0, 0.0), (0, 0, 0, 0.0), (0, 0, 0, 0.35)], [0.0, 0.7, 1.0], a))
        if self.glint_t is not None and t >= self.glint_t:
            u = ramp(t, self.glint_t, 0.7)
            if u < 1:
                gx = x - r * 1.4 + r * 2.8 * ease_in_out(u)
                gp = skia.Path()
                gp.moveTo(gx - r * 0.18, y - r * 1.2); gp.lineTo(gx + r * 0.10, y - r * 1.2)
                gp.lineTo(gx + r * 0.10 - r * 0.6, y + r * 1.2); gp.lineTo(gx - r * 0.18 - r * 0.6, y + r * 1.2); gp.close()
                c.drawPath(gp, paint((255, 255, 250), 0.35 * a * math.sin(math.pi * u)))
        c.drawCircle(x - r * 0.35, y - r * 0.40, r * 0.30, paint((255, 255, 255), 0.07 * a, blur=r * 0.10))
        c.restore()
        c.drawCircle(x, y, r, paint((60, 64, 70), a, stroke=r * 0.05))


class BookingWindow(Item):
    """A teak booking-office window (drawn flat, as the boards are): an arched frame, a steel grille, a counter slot at the
    bottom and a blue enamel sign above with its word. BookingWindow(x, y, w, h, t_in, sign='RETURNS'). (x, y) = centre."""
    z = 31

    def __init__(self, x, y, w, h, t_in, sign="", sign_size=84, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h, self.sign, self.ss = x, y, w, h, sign, sign_size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def slot_xy(self):
        """the right end of the counter slot (where the returns come out)"""
        return self.x + self.w / 2, self.y + self.h / 2 - self.h * 0.16

    def sign_rect(self):
        return skia.Rect.MakeXYWH(self.x - self.w * 0.46, self.y - self.h / 2 - self.ss * 1.9, self.w * 0.92, self.ss * 1.6)

    def texts_for_check(self, res, t=None):
        S = self.sign_rect()
        return [(self.sign, self.ss, "head", (S.centerX(), S.centerY() + self.ss * 0.33))] if self.sign else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.5 * a, 50, 24, rr=20)
        c.drawRRect(skia.RRect.MakeRectXY(R, 24, 24), paint(TEAK, a))
        c.drawRRect(skia.RRect.MakeRectXY(R, 24, 24), _vgrad(R.left(), R.top(), R.right(), R.bottom(),
                                                            [(255, 220, 170, 0.16), (0, 0, 0, 0.0), (0, 0, 0, 0.28)], None, a))
        In = skia.Rect.MakeLTRB(R.left() + self.w * 0.12, R.top() + self.w * 0.30, R.right() - self.w * 0.12, R.bottom() - self.h * 0.28)
        arch = skia.Path()
        arch.moveTo(In.left(), In.bottom()); arch.lineTo(In.left(), In.top())
        arch.arcTo(skia.Rect.MakeLTRB(In.left(), In.top() - In.width() / 2, In.right(), In.top() + In.width() / 2), 180, 180, False)
        arch.lineTo(In.right(), In.bottom()); arch.close()
        c.drawPath(arch, paint((22, 18, 14), a))
        c.save(); c.clipPath(arch, True)
        for k in range(1, 9):
            gx = In.left() + k * In.width() / 9
            c.drawLine(gx, In.top() - In.width(), gx, In.bottom(), paint(STEEL, 0.85 * a, stroke=10))
        c.drawLine(In.left(), In.top() + In.height() * 0.45, In.right(), In.top() + In.height() * 0.45, paint(STEEL, 0.85 * a, stroke=10))
        c.restore()
        c.drawPath(arch, paint(TEAK_LT, a, stroke=16))
        sl = skia.Rect.MakeLTRB(R.left() + self.w * 0.16, R.bottom() - self.h * 0.20, R.right() - self.w * 0.02, R.bottom() - self.h * 0.12)
        c.drawRRect(skia.RRect.MakeRectXY(sl, 10, 10), paint((16, 12, 8), a))
        c.drawRect(skia.Rect.MakeLTRB(R.left() + 20, R.bottom() - self.h * 0.08, R.right() - 20, R.bottom() - 20), paint(TEAK_LT, 0.6 * a))
        if self.sign:
            S = self.sign_rect()
            c.drawRect(S.makeOffset(10, 14), paint(SH, 0.4 * a, blur=10))
            c.drawRRect(skia.RRect.MakeRectXY(S, 14, 14), paint(ENAMEL, a))
            c.drawRRect(skia.RRect.MakeRectXY(S.makeInset(12, 12), 8, 8), paint(ENAMEL_W, 0.9 * a, stroke=6))
            draw_text(c, res, self.sign, S.centerX(), S.centerY() + self.ss * 0.33, self.ss, "head", ENAMEL_W, a, 0.06, "center")


class SlipStack(Item):
    """Return slips lying edge to edge as a horizontal bar (a count of returns on one scale): cream slips roll on from the left
    at t_in over dur. part=(length, t, rgb): from t the first `length` px are tinted and outlined (a sub-part); rest=(t, k) dims
    the rest. SlipStack(x0, y, length, h, t_in, dur=0.5, part=None). (x0, y) = left end, vertical centre."""
    z = 34

    def __init__(self, x0, y, length, h, t_in, dur=0.5, part=None, rest=None, step=26.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.L, self.h, self.dur, self.part, self.rest, self.step = x0, y, length, h, dur, part, rest, step

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y - self.h - 200, self.L + 400, self.h * 2 + 400)

    def cues(self):
        return [("slide", self.t_in, 0.4, {})] if self.sfx and self.t_in > 0.1 else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        L = self.L * u
        R = skia.Rect.MakeXYWH(self.x0, self.y - self.h / 2, L, self.h)
        c.drawRect(R.makeOffset(12, 10), paint(SH, 0.38 * a, blur=10))
        pv = ease_out_cubic(ramp(t, self.part[1], 0.35)) if self.part else 0.0
        rk = 1.0 - (1 - self.rest[1]) * ramp(t, self.rest[0], 0.4) if self.rest else 1.0
        c.drawRect(R, paint(_mix((150, 146, 136), PAPER, rk), a))
        if self.part and pv > 0:
            P = skia.Rect.MakeXYWH(self.x0, R.top(), min(L, self.part[0]), self.h)
            c.drawRect(P, paint(_mix(PAPER, self.part[2], 0.55 * pv), a))
        x = self.x0 + self.step
        while x < self.x0 + L - 2:
            c.drawLine(x, R.top() + 4, x, R.bottom() - 4, paint((150, 140, 120), 0.55 * a, stroke=3))
            x += self.step
        c.drawRect(R, _vgrad(R.left(), R.top(), R.left(), R.bottom(), [(255, 255, 255, 0.14), (60, 50, 30, 0.14)], None, a))
        if self.part and pv > 0:
            P = skia.Rect.MakeXYWH(self.x0, R.top(), min(L, self.part[0]), self.h)
            c.drawRect(P.makeOutset(8, 8), paint(self.part[2], a * pv, stroke=10))


class DatePlate(Item):
    """A small steel date plate screwed to the platform (laid out from t_in); its date is painted white at lit_t (the plate
    is empty before: no date sits beside the wrong figure). DatePlate(x, y, w, h, t_in, text, lit_t, size=76). (x, y) = centre."""
    z = 36

    def __init__(self, x, y, w, h, t_in, text, lit_t, size=76, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.text, self.lit_t, self.size = x, y, w, h, text, lit_t, size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("tick", self.lit_t, 0.25, {})] if self.sfx and self.lit_t else []

    def texts_for_check(self, res, t=None):
        if t is not None and self.lit_t is not None and t < self.lit_t:
            return []
        return [(self.text, self.size, "head", (self.x, self.y + self.size * 0.33))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.45 * a, 24, 12, rr=14)
        c.drawRRect(skia.RRect.MakeRectXY(R, 14, 14), paint(INDIC, a))
        c.drawRRect(skia.RRect.MakeRectXY(R.makeInset(10, 10), 8, 8), paint((84, 86, 90), 0.8 * a, stroke=5))
        for sx in (R.left() + 26, R.right() - 26):
            c.drawCircle(sx, self.y, 9, paint((130, 132, 136), a))
        v = ramp(t, self.lit_t, 0.25) if self.lit_t is not None else 1.0
        if v > 0:
            draw_text(c, res, self.text, self.x, self.y + self.size * 0.33, self.size, "head", FINK, a * v, 0.04, "center")


# ====================================================================== stage 4 (chapter VI and the finale): new items


class RackTicket(Item):
    """A small card ticket for 5F's teak rack (chapter VI's five questions): its number in a printed box at the left, the
    question in Karma SemiBold. It slides into its slot from the right at slide_t (slide=False: already in the slot from
    t_in, e.g. a question asked at an earlier station); while now=(t0, t1) it is the question being asked (a yellow edge).
    RackTicket(x, y, w, h, t_in, num, text, slide_t=None, now=None, size=66, key='C'). (x, y) = centre."""
    z = 43

    def __init__(self, x, y, w, h, t_in, num, text, slide_t=None, now=None, size=66, key="A", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.num, self.text = x, y, w, h, num, text
        self.slide_t, self.now, self.size, self.key = slide_t, now, size, key

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2.2, self.h * 2)

    def cues(self):
        return [("slide", self.slide_t, 0.3, {})] if self.sfx and self.slide_t is not None else []

    def _u(self, t):
        return 1.0 if self.slide_t is None else ease_out_cubic(ramp(t, self.slide_t, 0.40))

    def texts_for_check(self, res, t=None):
        if t is not None and self._u(t) < 1:
            return []
        tx = self.x - self.w / 2 + self.h * 0.95
        wd = kit.text_width(res, self.text, self.size, "serifb", 0.02)
        return [(self.num, self.h * 0.50, "fig", (self.x - self.w / 2 + self.h * 0.45, self.y + self.h * 0.18)),
                (self.text, self.size, "serifb", (tx + wd / 2, self.y + self.size * 0.34))]

    def draw(self, c, res, t):
        u = self._u(t)
        a = self.fade(t) * ramp(t, self.t_in, 0.3) * (ease_out_cubic(ramp(t, self.slide_t, 0.25)) if self.slide_t is not None else 1.0)
        if a <= 0 or t < self.t_in:
            return
        dx = (1 - u) * self.w * 0.45
        c.save(); c.translate(self.x + dx, self.y)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.save(); c.translate(10, 14); c.drawRRect(skia.RRect.MakeRectXY(R, 14, 14), paint(SH, 0.45 * a, blur=12)); c.restore()
        c.drawRRect(skia.RRect.MakeRectXY(R, 14, 14), paint(TICKET_RGB.get(self.key, CARD), a))
        c.drawRRect(skia.RRect.MakeRectXY(R, 14, 14), _vgrad(R.left(), R.top(), R.right(), R.bottom(),
                                                            [(255, 255, 255, 0.14), (80, 60, 30, 0.10)], None, a))
        c.drawRRect(skia.RRect.MakeRectXY(R.makeInset(14, 14), 8, 8), paint(INK, 0.5 * a, stroke=4))
        B = skia.Rect.MakeXYWH(R.left() + 26, R.top() + 24, self.h * 0.72, self.h - 48)
        c.drawRect(B, paint(INK, 0.85 * a, stroke=5))
        draw_text(c, res, self.num, B.centerX(), B.centerY() + self.h * 0.18, self.h * 0.50, "fig", INK, a, 0.0, "center")
        draw_text(c, res, self.text, R.left() + self.h * 0.95, self.size * 0.34, self.size, "serifb", INK, a, 0.02, "left")
        if self.now is not None:
            v = ramp(t, self.now[0], 0.25) * (1 - ramp(t, self.now[1], 0.35))
            if v > 0:
                c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(10, 10), 18, 18), paint(ACC, 0.95 * a * v, stroke=14))
        c.restore()


class HabitBoard(Item):
    """A small blue enamel board (the platform boards' style) listing chapter VI's three habits: a title row, then three rows,
    each a numeral in a white ring and a habit (a gerund: a habit, never an order; one or two lines, given as a tuple),
    printed pale on the enamel from t_in and lit white on its word (lit[k]); while now=(t0, t1) a row's numeral ring is
    yellow. HabitBoard(x, y, w, h, t_in, title, lines, lit, now=None, size=66). (x, y) = centre."""
    z = 38

    def __init__(self, x, y, w, h, t_in, title, lines, lit, now=None, size=66, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.title = x, y, w, h, title
        self.lines = [tuple(l_) if isinstance(l_, (tuple, list)) else (l_,) for l_ in lines]
        self.lit = list(lit)
        self.now = list(now) if now else [None] * len(self.lines)
        self.size = size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pop", t_, 0.3, {}) for t_ in self.lit if self.sfx and t_ is not None and t_ > self.t_in + 0.2]

    def _layout(self):
        top = self.y - self.h / 2
        ty = top + 80 + self.size * 1.06
        n = len(self.lines)
        y0, y1 = ty + 70, top + self.h - 60
        out = []
        for k, ls in enumerate(self.lines):
            cy = y0 + (y1 - y0) * (k + 0.5) / n
            m = len(ls)
            base = [cy - (m - 1) * self.size * 0.62 + self.size * 0.35 + j * self.size * 1.24 for j in range(m)]
            out.append((cy, base))
        return ty, out

    def texts_for_check(self, res, t=None):
        ty, rows = self._layout()
        x0 = self.x - self.w / 2 + 80
        ts = self.size * 1.10
        out = [(self.title, ts, "head", (x0 + kit.text_width(res, self.title, ts, "head", 0.04) / 2, ty))]
        for k, (ls, (cy, base)) in enumerate(zip(self.lines, rows)):
            if t is not None and self.lit[k] is not None and t < self.lit[k]:
                continue
            for s, yy in zip(ls, base):
                wd = kit.text_width(res, s, self.size, "condb", 0.02)
                out.append((s, self.size, "condb", (x0 + self.size * 1.55 + wd / 2, yy)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOffset(40 * SH_DX, 40 * SH_DY), 18, 18), paint(SH, 0.5 * a, blur=22))
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(26, 26), 26, 26), paint((40, 42, 46), a))
        c.drawRRect(skia.RRect.MakeRectXY(R, 16, 16), paint(ENAMEL, a))
        c.drawRRect(skia.RRect.MakeRectXY(R, 16, 16), _vgrad(R.left(), R.top(), R.right(), R.bottom(),
                                                            [(255, 255, 255, 0.16), (0, 0, 0, 0.0), (0, 0, 0, 0.22)], None, a))
        c.drawRRect(skia.RRect.MakeRectXY(R.makeInset(26, 26), 12, 12), paint(ENAMEL_W, 0.9 * a, stroke=10))
        ty, rows = self._layout()
        x0 = R.left() + 80
        draw_text(c, res, self.title, x0, ty, self.size * 1.10, "head", ENAMEL_W, a, 0.04, "left")
        c.drawLine(x0, ty + 34, R.right() - 80, ty + 34, paint(ENAMEL_W, 0.45 * a, stroke=5))
        for k, (ls, (cy, base)) in enumerate(zip(self.lines, rows)):
            v = ramp(t, self.lit[k], 0.3) if self.lit[k] is not None else 1.0
            nw = self.now[k]
            hot = (ramp(t, nw[0], 0.25) * (1 - ramp(t, nw[1], 0.35))) if nw else 0.0
            cx_, cy_ = x0 + self.size * 0.58, base[0] - self.size * 0.35
            ring = _mix(_mix(ENAMEL, ENAMEL_W, 0.35 + 0.65 * v), ACC, hot)
            c.drawCircle(cx_, cy_, self.size * 0.58, paint(ring, a, stroke=7))
            draw_text(c, res, str(k + 1), cx_, cy_ + self.size * 0.26, self.size * 0.72, "fig", ring, a, 0.0, "center")
            for s, yy in zip(ls, base):
                draw_text(c, res, s, x0 + self.size * 1.55, yy, self.size, "condb",
                          _mix(_mix(ENAMEL, ENAMEL_W, 0.30), ENAMEL_W, v), a, 0.02, "left")


class Newspaper(Item):
    """A folded newspaper from the platform's bundles (an ILLUSTRATION: a generic paper, no masthead words, no real text):
    off-white paper, a dark masthead bar, a thick headline block of grey bars, a picture box and columns of grey rows; at
    strike_t a yellow strike is painted across it (not the thing to compare with). Newspaper(x, y, w, h, t_in, rot=0,
    strike_t=None). (x, y) = centre."""
    z = 36

    def __init__(self, x, y, w, h, t_in, rot=0.0, strike_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rot, self.strike_t = x, y, w, h, rot, strike_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pencil", self.strike_t, 0.3, {})] if self.sfx and self.strike_t is not None else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.drawRect(R.makeOffset(24, 30), paint(SH, 0.5 * a, blur=18))
        c.drawRect(R, paint((236, 232, 220), a))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.10), (120, 100, 60, 0.12)], None, a))
        c.drawLine(R.left(), 0, R.right(), 0, paint((180, 172, 156), 0.6 * a, stroke=4))          # the fold
        m = w * 0.06
        c.drawRect(skia.Rect.MakeLTRB(R.left() + m, R.top() + m, R.right() - m, R.top() + m + h * 0.08), paint((58, 56, 54), 0.9 * a))
        y0 = R.top() + m + h * 0.13
        for k in range(2):                                             # the headline: two thick grey bars
            c.drawRect(skia.Rect.MakeLTRB(R.left() + m, y0 + k * h * 0.075, R.right() - m - (w * 0.18 if k else 0),
                                          y0 + k * h * 0.075 + h * 0.05), paint((104, 100, 96), 0.9 * a))
        P = skia.Rect.MakeLTRB(R.left() + m, y0 + h * 0.17, R.left() + w * 0.52, y0 + h * 0.40)
        c.drawRect(P, paint((150, 146, 138), 0.8 * a))
        c.drawRect(P, paint((110, 106, 100), 0.8 * a, stroke=4))
        rng = [0.92, 0.78, 0.88, 0.70, 0.95, 0.84, 0.66, 0.90, 0.80, 0.74, 0.93, 0.86]
        for col in range(3):
            cx0 = R.left() + m + col * (w - 2 * m) / 3
            cw = (w - 2 * m) / 3 - m * 0.6
            ys = y0 + (h * 0.44 if col < 2 else h * 0.17)
            k = 0
            while ys < R.bottom() - m:
                c.drawRect(skia.Rect.MakeXYWH(cx0, ys, cw * rng[(k + col * 5) % len(rng)], h * 0.016), paint((168, 162, 150), 0.85 * a))
                ys += h * 0.034; k += 1
        c.restore()
        if self.strike_t is not None:
            u = ease_out_cubic(ramp(t, self.strike_t, 0.35))
            if u > 0:
                x0, y0_ = self.x - w * 0.55, self.y + h * 0.45
                x1, y1 = x0 + w * 1.10 * u, y0_ - h * 0.90 * u
                for (rgb, wd, al) in ((SH, 46, 0.6), (ACC, 30, 1.0)):
                    p = paint(rgb, a * al, stroke=wd); p.setStrokeCap(skia.Paint.kRound_Cap)
                    c.drawLine(x0, y0_, x1, y1, p)


class TickLine(Item):
    """A small yellow tick painted on at t_in (beside a line that is lit on its word). (x, y) = the tick's lower joint."""
    z = 60

    def __init__(self, x, y, s, t_in, width=14, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.wd = x, y, s, width

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s * 2, self.y - self.s * 2, self.s * 4, self.s * 4)

    def cues(self):
        return [("pencil", self.t_in, 0.25, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.3)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        s = self.s
        path = skia.Path(); path.moveTo(self.x - s * 0.5, self.y - s * 0.5); path.lineTo(self.x, self.y); path.lineTo(self.x + s, self.y - s * 1.1)
        meas = skia.PathMeasure(path, False); L_ = meas.getLength()
        seg = skia.Path(); meas.getSegment(0, L_ * u, seg, True)
        p = paint(ACC, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(seg, paint(SH, 0.5 * a, stroke=self.wd * 1.4, blur=4))
        c.drawPath(seg, p)
