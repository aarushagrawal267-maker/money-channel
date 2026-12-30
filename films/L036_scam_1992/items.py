"""L036_scam_1992: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE ROOFTOPS. Six flat concrete roofs of six neighbouring Bombay buildings, seen from straight above in late
afternoon sun; each ROOF is one chapter (a long row; rows go DOWN; odd rows run left -> right, even rows right -> left),
the roofs separated by dark lanes far below. A low warm sun from the upper left: everything casts a soft shadow down and
to the right. Each roof: a weathered grey cement screed (trowel arcs, stains, hairline cracks), a whitewashed PARAPET
round it, and along its top edge an open cement GUTTER channel. THE STREAM (the courier) is blue water running along that
gutter, its front advancing with the story from station to station and pouring over the parapet down a pipe to the next
roof at each turn: MONEY = WATER throughout. Stations are built from rooftop OBJECTS THAT MOVE AND CHANGE (a clear tube
that fills along the Sensex line, capped pipe stubs, an open cistern whose compartments fill, open channels whose WIDTH
is money a day, steel buckets, a strongbox, valves): manila TAGS on string only for labels and sources; type painted on
the concrete in cream (stencil numerals and words) where it is the world's own sign-painting.
ONE accent: WATER BLUE (ACCENT fills / water; ACCENT_LT as type on the concrete; ACCENT_DEEP as type on manila).
The unit: ONE BUCKET = ₹100 CRORE (Buckets): amounts compared side by side share one bucket size; say the unit on every
station that counts with buckets (F.UNIT_S).

Fonts (fonts/<role>.ttf, see fonts/LICENSES.txt): cond = Anek Latin Condensed SemiBold (labels, notes, tags; ₹ ≈ − × ·),
fig = Anek Latin Condensed ExtraBold (hero figures), sten = Allerta Stencil (painted words / numerals: NO ₹ · −),
mono / monob = Courier Prime (typed RECREATION pages: "Rs.", NO ₹). No font has →: use Arrow.

Written for L036 (stage 1):
    concrete_tex / water_tex   tileable textures (numpy, deterministic, built once a process; tiled with drawImageRect)
    RoofBoard     the whole world: lanes, roofs, parapets, gutters, sun, stains, J plates (painted chapter titles), the
                  U plates' frames, downpipes at the turns, props (a chair, a broom, tiles stacked, a cable) between
                  stations, the legend; far away one cached image. base(c, res, rect, t) redraws the plain board.
    Stream        THE STREAM (courier): water running along the gutter path, its front at keys [(t, s)] (s = distance
                  along the path); ripples move; .pos(t)
    Tag           a manila tag on a string with an eyelet: title + sub lines, laid out pale and lit on its word
    Paint         cream type painted on the concrete (stencil or cond); lit_t to bring it up from a faint ghost
    SensexTube    a clear tube laid on painted axes along RBI's monthly averages; water fills it to a time-keyed index
    Stub          a capped pipe stub coming up through the roof with a letter (open loops); cap_off_t unscrews it
    Cistern       an open concrete cistern seen from above, split into compartments by width fractions; each fills
    Channel       an open channel (a run of pipe without its top) of a given WIDTH = money a day; water flows along
    Buckets       THE UNIT: rows of steel buckets, each ₹100 crore; fractional buckets part-filled; filled in order
    StrongBox     a steel securities box (top view: lid, hasp, padlock) that slides along keys
    Wedge         a pale band on the concrete (a bracket of days) with day ticks filling one by one
    RecPage       a typed RECREATION page (Courier Prime) quoting only real sentences; a line highlighted on its word
Copied from L035 / L034 (recoloured): BoardBand, Veil, Flash, PayoffPlate (the payoff painted on a U plate), NumeralLit,
    LitTxt, Rule, Arrow, Bracket, Ring, Ping, wrap_words, Pins.
Added in stage 2 (chapters II-III; at the end of this file):
    PipeRun       a run of open steel pipe along a polyline (draws on, water flows in by length, can turn to a ghost)
    Joint         a numbered pipe joint (collar + painted numeral disc: pale, then lit blue)
    LiftBox       a StrongBox that lifts away (rises toward the camera and fades), leaving its spot empty
    Cheque        a generic cheque slip (ILLUSTRATION) that moves along keys and drops into a bucket
    ReceiptForm   a GENERIC bank-receipt form (ILLUSTRATION: field labels only) laid into place
    SlipRow       a row of receipt slips; the first k go hollow (nothing behind them)
    ArmyLoop      the stage army: an oval pipe loop through bank tanks, numbered slips going round, a tally (no number)
    Grid100       a 10 x 10 grid of cells; n fill with water
    BucketField   THE UNIT as a field of hundreds / thousands of buckets (cached images; fills bottom-up; glints)
    FlowChannel   a Channel running right -> left (or left -> right) that can speed up (streaks)
    SliceTank     a round tank of water with a wedge that slides out (a share of a whole)
    SquareTank    a small square tank seen from above (true scale for tiny amounts)
    Pins          two brass tacks for a print (from L035)
Added in stage 3 (chapters IV-V; at the end of this file):
    SlotBuckets   THE UNIT with a hole: dashed bucket slots that fill / drain with a keyed level; traced buckets ringed
    SlipTrain     n small numbered slips (generic cheques) travelling from a point to a row
    ChairsRing    musical chairs: tanks on a pipe loop, one empty (the hole) hopping faster and faster, stopping on one
    PaperSlot     a dashed place for a paper (with its label and '?') into which a sheet is laid (grey rows, no words)
    EmptyBox      a StrongBox that slides in and opens: EMPTY inside
    HandLedger    an open ledger book; a pen writes rows of ink strokes (texture, never words)
    HatchBay      a hatched bay painted on the roof with a stencilled word (NO PARKING)
    TicketSlip    a small generic slip (FINE) that drops onto a spot
    CourtCard     a plain dated card (CARE: ink and grey only, no sound) that prints over a faint dashed outline
    FileGrid      n case files (manila folders) turning from pale outlines to manila one by one
    FlipCalendar  a desk calendar block whose top page lifts to show the next year
    ValveWheel    a valve handwheel that spins fast from t_spin
Added in stage 4 (chapter VI and the finale; at the end of this file):
    type_fade     the lift-off: the type an item draws itself fades (draw_text's factor), the drawing stays
    TurnValve     a valve fitted on a pipe: drops in, its wheel turns by set amounts, its gate shuts / opens
    Terminal      a small steel terminal / meter whose screen rows light (a display: no words, no figures)
    SlideSlip     a small generic paper slip (SGL FORM) moving along keys
    CoupledValve  DvP as plumbing: one wheel lifts two coupled gates; a box of securities and the water pass together
    DematTank     a depository tank: paper certificates drop in and dissolve into its water (demat)
    EndCap        a pipe branch's open end on which a cap is screwed ON (the reverse of Stub)
    TracePath     a dashed blue trace drawing along a polyline with an arrowhead (follow the money back)
    LiftSlip      a receipt slip that slides aside to show what is behind it: a steel box, or nothing
    NarrowFlow    a channel whose water width follows keys (the flow narrows but does not stop)
    Halo          a soft water-blue glow over a rect (far views)
    TubeGlow      a water-blue glow running along a SensexTube's line (far views)
    PathGlint     a bright pulse running along THE STREAM's whole path (far views)
All in world px, with t_in / t_out and bounds(). Later stages: add new reusable items HERE (a line in this docstring).
"""
import math
import pathlib

import numpy as np
import skia
from engine import SAMPLING, Item, clamp, color, ease_in_out, ease_out_back, ease_out_cubic, paint, partial_path, ramp
from engine import draw_text as _engine_draw_text

import kit

HERE = pathlib.Path(__file__).resolve().parent


_TYPE_A = [1.0]                   # (stage 4) the finale's type fade (type_fade): 1.0 = unchanged


def draw_text(c, res, text, x, y, size, font="cond", rgb=(40, 36, 40), a=1.0, track=0.0, align="left"):
    if _TYPE_A[0] != 1.0:
        a = a * _TYPE_A[0]
    if res is None or a <= 0.001:
        return 0
    return _engine_draw_text(c, res, text, x, y, size, font, rgb, a, track, align)


# ====================================================================== palette (a concrete roof in late-afternoon sun)
BG = (13, 14, 17)                 # the lanes far below
LANE = (22, 23, 27)
CONC = (118, 113, 106)            # the cement screed in sun (warm grey)
PARA = (214, 208, 194)            # whitewashed parapet
PARA_SH = (150, 144, 132)
MANILA = (230, 210, 160)          # tags, cards
MANILA_SH = (196, 174, 124)
PAPER = (240, 236, 224)           # typed pages
INK = (36, 34, 30)                # type on manila / paper
MUTE = (112, 98, 76)              # notes on manila
CREAM = (240, 234, 218)           # painted type on the concrete
CMUTE = (214, 207, 192)           # painted notes on the concrete (a little dimmer)
GHOSTP = (150, 145, 136)          # unlit painted type (a faint ghost on the concrete)
ACCENT = (44, 178, 214)           # THE accent: WATER BLUE
ACCENT_LT = (126, 222, 246)       # blue as type on the concrete
ACCENT_DEEP = (10, 104, 136)      # blue as type on manila / paper
WATER_DK = (18, 92, 120)
STEEL = (164, 170, 172)
STEEL_DK = (92, 98, 102)
BRASS = (204, 164, 84)
HILITE = (186, 236, 248)          # a pale blue marker band on paper (dark type on top)
SUN = (255, 214, 160)
SH = (16, 14, 12)                 # shadow colour
SH_DX, SH_DY = 0.55, 0.75         # shadow direction (unit-ish): the sun is up-left

# ====================================================================== geometry (world px; a 16:9 frame at zoom z = 3840/z x 2160/z)
NROW, NCOL = 6, 6                  # six roofs (chapters), six stations per roof
RY = 4800.0                        # row pitch (rows go DOWN): a roof 3600 tall + a lane 1200
CX = 5400.0                        # station pitch along a roof
ROOF_H = 3600.0                    # a roof: y - 1800 .. y + 1800 (outer parapet edge)
PAR_W = 150.0                      # parapet thickness
GUT_Y = -1040.0                    # the gutter channel's centre line, relative to the row's y
GUT_W = 120.0                      # the gutter's inner width
SW_W, SW_H = 3600.0, 1600.0        # a station's content box
PLATE_W, PLATE_H = 3600.0, 1500.0  # the J / U plates
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the J / U plate columns: -5400 and 32,400
X_END_L, X_END_R = X_LEFT - 2700.0, X_RIGHT + 2700.0     # the roofs' outer ends: -8100 and 35,100
EXTENT = (-12500.0, -3700.0, 39500.0, (NROW - 1) * RY + 3700.0)   # the world rect
_TEX = {}


def row_y(ch):
    return (ch - 1) * RY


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
    return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))


def _rect_hit(a, b):
    return a.left() < b.right() and b.left() < a.right() and a.top() < b.bottom() and b.top() < a.bottom()


def _vgrad(x0, y0, x1, y1, stops, pos=None, a=1.0):
    cols = [color(s[:3], s[3] * a) if len(s) == 4 else color(s, a) for s in stops]
    g = skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], cols, pos)
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    return p


def _img(arr):
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    h, w = arr.shape[:2]
    return _rgba_img(np.dstack([arr, np.full((h, w), 255, np.uint8)]))


def _xf(path, m):
    q = skia.Path(path)
    q.transform(m)
    return q


def drop(c, R, a=0.45, d=46, blur=26, rr=None):
    """a soft sun shadow of a rect (or round rect radius rr) thrown down-right"""
    Q = R.makeOffset(d * SH_DX, d * SH_DY)
    if rr:
        c.drawRRect(skia.RRect.MakeRectXY(Q, rr, rr), paint(SH, a, blur=blur))
    else:
        c.drawRect(Q, paint(SH, a, blur=blur))


# ====================================================================== textures

def concrete_tex():
    """512 px tile of weathered cement screed: a soft mottle, fine grit, faint trowel arcs (tiled at 1400 world px)."""
    if "conc" not in _TEX:
        n = 512
        v = 1 + _periodic_noise(n, 0.7, 341) * 0.040 + _periodic_noise(n, 5.0, 342) * 0.022 + _periodic_noise(n, 30.0, 343) * 0.022
        yy, xx = np.mgrid[0:n, 0:n] / n
        arcs = np.sin((np.hypot(xx - 0.2, yy - 1.3) * 26 + _periodic_noise(n, 30.0, 344) * 0.25) * math.pi * 2)
        v = v + arcs * 0.010
        rng = np.random.default_rng(345)
        r_ = rng.random((n, n))
        grit = (r_ > 0.982) * -0.13 + (r_ < 0.012) * 0.10            # dark and light aggregate specks
        v = v + grit + _periodic_noise(n, 1.6, 346) * 0.025
        base = np.array(CONC, np.float32)
        _TEX["conc"] = _img(base[None, None, :] * v[..., None])
    return _TEX["conc"]


def para_tex():
    """256 px tile of whitewash on brick: soft streaks (tiled at 700 world px)."""
    if "para" not in _TEX:
        n = 256
        v = 1 + _periodic_noise(n, 0.8, 351) * 0.03 + _periodic_noise(n, 12.0, 352) * 0.045
        base = np.array(PARA, np.float32)
        _TEX["para"] = _img(base[None, None, :] * v[..., None])
    return _TEX["para"]


def water_tex():
    """256 px tile of water seen from above: blue with soft light caustic lines (tiled at 600 world px)."""
    if "water" not in _TEX:
        n = 256
        a = _periodic_noise(n, 5.0, 361)
        b = _periodic_noise(n, 9.0, 362)
        caust = np.exp(-(np.abs(a) * 3.2) ** 2) * 0.55 + np.exp(-(np.abs(b) * 3.0) ** 2) * 0.35
        base = np.array(ACCENT, np.float32)
        light = np.array((210, 246, 255), np.float32)
        arr = base[None, None, :] * (0.86 + 0.06 * _periodic_noise(n, 20.0, 363)[..., None]) + \
            (light - base)[None, None, :] * np.clip(caust, 0, 1)[..., None] * 0.6
        _TEX["water"] = _img(arr)
    return _TEX["water"]


def draw_water(c, path_or_rect, t, a=1.0, scale=600.0, flow=(0.0, 0.0)):
    """fill a path (or rect) with moving water (tile offset drifts with t along flow, world px a second)"""
    c.save()
    if isinstance(path_or_rect, skia.Path):
        c.clipPath(path_or_rect, skia.ClipOp.kIntersect, True)
        R = path_or_rect.getBounds()
    else:
        c.clipRect(path_or_rect, skia.ClipOp.kIntersect, True)
        R = path_or_rect
    pp = skia.Paint(); pp.setAlphaf(a)
    tt = t or 0.0
    _tile(c, water_tex(), R.makeOutset(scale, scale), scale, pp, off=((flow[0] * tt) % scale, (flow[1] * tt) % scale))
    c.restore()


def draw_tag(c, R, a=1.0, lit=1.0, string=True, eyelet=True):
    """a manila tag (rect R, its left end clipped at the corners) with an eyelet and a bit of string"""
    drop(c, R, 0.40 * a, 34, 18)
    x0, y0, x1, y1 = R.left(), R.top(), R.right(), R.bottom()
    k = min(R.height() * 0.28, 90)
    p = skia.Path(); p.moveTo(x0 + k, y0); p.lineTo(x1, y0); p.lineTo(x1, y1); p.lineTo(x0 + k, y1); p.lineTo(x0, y1 - k)
    p.lineTo(x0, y0 + k); p.close()
    c.drawPath(p, paint(_mix((196, 190, 176), MANILA, lit), a))
    c.drawPath(p, paint(_mix((150, 146, 136), MANILA_SH, lit), 0.8 * a, stroke=5))
    if eyelet:
        ey = (y0 + y1) / 2
        c.drawCircle(x0 + k * 0.9, ey, 26, paint(BRASS, a))
        c.drawCircle(x0 + k * 0.9, ey, 12, paint((60, 50, 36), a))
        if string:
            s = skia.Path(); s.moveTo(x0 + k * 0.9, ey); s.cubicTo(x0 - 60, ey - 40, x0 - 120, ey + 90, x0 - 230, ey + 40)
            c.drawPath(s, paint((228, 222, 206), 0.85 * a, stroke=9))
    return p


# ====================================================================== the world

class RoofBoard(Item):
    """THE ROOFTOPS, the whole world (see the module docstring).
    RoofBoard(stations=[(x, y, label)], ulabels=[(x, y, label)], jlabels=[(x, y, numeral, title, sub, label)],
              extent=EXTENT, legend=(...)). base(c, res, rect, t) draws the plain board inside rect."""
    z = -90

    def __init__(self, stations, ulabels, jlabels, extent=EXTENT, legend=()):
        super().__init__(-1.0, None, None, False)
        self.stations, self.ulabels, self.jlabels, self.legend = stations, ulabels, jlabels, legend
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.roofs = [skia.Rect.MakeLTRB(X_END_L, row_y(ch) - ROOF_H / 2, X_END_R, row_y(ch) + ROOF_H / 2)
                      for ch in range(1, NROW + 1)]
        self.legend_rect = skia.Rect.MakeXYWH(l + 600, b - 1500, 9000, 1100)
        self.codes = [(x - SW_W / 2 - 20, y - SW_H / 2 - 90, lab) for (x, y, lab) in stations]
        # props on the roofs, in the gaps between stations (never inside a station box): stains, patches, tiles, a broom
        self.props = []
        for ch in range(1, NROW + 1):
            for p in range(-1, NCOL + 1):
                xx = p * CX + CX / 2
                if X_END_L + 800 < xx < X_END_R - 800:
                    self.props.append((xx, row_y(ch) + 300 * (_hash(ch * 13 + p) - 0.5), _hash(ch * 7.7 + p * 3.1), _hash(p * 9.3 + ch)))
        self.stains = [(X_END_L + (X_END_R - X_END_L) * _hash(i * 2.13), row_y(1 + i % NROW) + (ROOF_H - 600) * (_hash(i * 5.7) - 0.5),
                        300 + 900 * _hash(i * 1.9), _hash(i * 4.4)) for i in range(90)]
        self.boards = [(x, y) for (x, y, _l) in ulabels] + [(j[0], j[1]) for j in jlabels]

    def bounds(self, res):
        return self.rect

    def base(self, c, res, rect, t, shadow=True):
        c.drawRect(rect, paint(BG, 1.0))
        self._paint(c, res, rect, None)

    def draw(self, c, res, t):
        self._paint(c, res, res.view.makeOutset(400, 400), t)

    def _paint(self, c, res, rect0, t):
        rect = skia.Rect.MakeLTRB(max(rect0.left(), self.rect.left()), max(rect0.top(), self.rect.top()),
                                  min(rect0.right(), self.rect.right()), min(rect0.bottom(), self.rect.bottom()))
        if rect.width() <= 0 or rect.height() <= 0:
            return
        sc = abs(c.getTotalMatrix().getScaleX()) + abs(c.getTotalMatrix().getSkewX())
        if sc > 0.11:
            self._static(c, res, rect, sc)
        else:
            cs = 0.10
            key = ("roofboard", id(self), cs)
            if key not in res.cache:
                R = self.rect
                w, h = int(R.width() * cs) + 2, int(R.height() * cs) + 2
                surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.ColorType.kRGBA_8888_ColorType,
                                                                   skia.AlphaType.kPremul_AlphaType))
                with surf as cc:
                    cc.clear(skia.Color(0, 0, 0, 0)); cc.scale(cs, cs); cc.translate(-R.left(), -R.top())
                    cc.drawRect(R, paint(BG, 1.0))
                    self._static(cc, res, R, cs)
                res.cache[key] = surf.makeImageSnapshot().withDefaultMipmaps()
            img = res.cache[key]
            R = self.rect
            src = skia.Rect.MakeLTRB((rect.left() - R.left()) * cs, (rect.top() - R.top()) * cs,
                                     (rect.right() - R.left()) * cs, (rect.bottom() - R.top()) * cs)
            c.drawImageRect(img, src, rect, SAMPLING, skia.Paint(AntiAlias=True), skia.Canvas.kStrict_SrcRectConstraint)

    def _static(self, c, res, rect, k):
        # the lanes far below: dark, a faint street-light warmth
        c.drawRect(rect, paint(BG, 1.0))
        for ch in range(1, NROW):
            ly = row_y(ch) + RY / 2
            L_ = skia.Rect.MakeLTRB(self.rect.left(), ly - (RY - ROOF_H) / 2, self.rect.right(), ly + (RY - ROOF_H) / 2)
            if _rect_hit(rect, L_):
                c.drawRect(L_, paint(LANE, 1.0))
                c.drawRect(L_, _vgrad(0, L_.top(), 0, L_.bottom(), [(255, 170, 90, 0.0), (255, 170, 90, 0.05), (255, 170, 90, 0.0)]))
        for ri, S in enumerate(self.roofs):
            if not _rect_hit(rect, S.makeOutset(500, 500)):
                continue
            ch = ri + 1
            # the building's shadow thrown into the lane (down-right)
            c.drawRect(S.makeOffset(260, 340), paint((0, 0, 0), 0.55, blur=90))
            inner = S.makeInset(PAR_W, PAR_W)
            _tile(c, concrete_tex(), inner, 2300.0, skia.Paint(), off=(0.0, S.top()))
            # the sun: warm from the upper left, cooler to the lower right of each roof
            c.drawRect(inner, _vgrad(inner.left(), inner.top(), inner.right(), inner.bottom(),
                                     [(255, 214, 160, 0.10), (255, 214, 160, 0.03), (20, 30, 50, 0.10)], [0.0, 0.5, 1.0]))
            # stains and patches (dark water marks, a lighter patch of new screed)
            for (sx, sy, sr, h) in self.stains:
                if abs(sy - row_y(ch)) < ROOF_H / 2 - 300 and _rect_hit(rect, skia.Rect.MakeXYWH(sx - sr, sy - sr, 2 * sr, 2 * sr)):
                    c.drawOval(skia.Rect.MakeXYWH(sx - sr, sy - sr * 0.6, 2 * sr, 1.2 * sr),
                               paint((40, 36, 30) if h < 0.7 else (200, 194, 180), 0.08 if h < 0.7 else 0.06, blur=sr * 0.45))
            # expansion joints: the screed laid in bays (a sealed joint between stations, one along the lower edge)
            jp = paint((58, 54, 48), 0.32, stroke=9)
            x_ = math.floor((max(rect.left(), inner.left()) - 2700) / 5400) * 5400 + 2700
            while x_ < min(rect.right(), inner.right()):
                if x_ > inner.left() + 100:
                    c.drawLine(x_, inner.top(), x_, inner.bottom(), jp)
                    c.drawLine(x_ + 9, inner.top(), x_ + 9, inner.bottom(), paint((235, 228, 210), 0.10, stroke=5))
                x_ += 5400
            for yy in (row_y(ch) + 1250,):
                c.drawLine(inner.left(), yy, inner.right(), yy, paint((58, 54, 48), 0.22, stroke=8))
            # parapet: whitewash band, lit top / left edges, its shadow falling on the roof inside (down-right)
            self._parapet(c, rect, S)
            # the gutter channel along the top
            gy = row_y(ch) + GUT_Y
            G = skia.Rect.MakeLTRB(S.left() + PAR_W + 60, gy - GUT_W / 2 - 22, S.right() - PAR_W - 60, gy + GUT_W / 2 + 22)
            if _rect_hit(rect, G):
                c.drawRect(G, paint((150, 145, 136), 1.0))
                c.drawRect(G.makeInset(22, 22), paint((70, 66, 60), 1.0))
                c.drawRect(skia.Rect.MakeLTRB(G.left() + 22, G.top() + 22, G.right() - 22, G.top() + 52), paint((20, 18, 16), 0.45))
                c.drawLine(G.left(), G.bottom(), G.right(), G.bottom(), paint((255, 240, 210), 0.25, stroke=6))
            # props between stations
            for (px, py, h1, h2) in self.props:
                if abs(py - row_y(ch)) < 600 and _rect_hit(rect, skia.Rect.MakeXYWH(px - 900, py - 900, 1800, 1800)):
                    self._prop(c, px, py, h1, h2)
        # downpipes over the lanes at the turns (gutter of row ch -> gutter of row ch + 1)
        for ch in range(1, NROW):
            x = (X_END_R - PAR_W - 260) if ch % 2 == 1 else (X_END_L + PAR_W + 260)
            y0, y1 = row_y(ch) + GUT_Y, row_y(ch + 1) + GUT_Y
            Rp = skia.Rect.MakeLTRB(x - 55, y0, x + 55, y1)
            if _rect_hit(rect, Rp.makeOutset(300, 300)):
                c.drawRect(Rp.makeOffset(40, 50), paint(SH, 0.5, blur=20))
                c.drawRect(Rp, _vgrad(x - 55, 0, x + 55, 0, [(110, 114, 116), (196, 200, 200), (90, 94, 96)]))
                for yy in (y0 + 60, y1 - 60, (y0 + y1) / 2):
                    c.drawRect(skia.Rect.MakeLTRB(x - 72, yy - 26, x + 72, yy + 26), paint((80, 84, 86), 1.0))
        # station codes painted small at each station's top-left (like a surveyor's mark)
        if k > 0.05:
            for (xx, yy, lab) in self.codes:
                if _rect_hit(rect, skia.Rect.MakeXYWH(xx - 100, yy - 200, 600, 300)):
                    draw_text(c, res, lab, xx, yy, 84, "sten", GHOSTP, 0.75, 0.06, "left")
        for (x, y) in self.boards:
            Rb = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2, PLATE_W, PLATE_H)
            if _rect_hit(rect, Rb.makeOutset(200, 200)):
                c.drawRect(Rb, paint(CREAM, 0.55, stroke=14))
                c.drawRect(Rb.makeInset(40, 40), paint(CREAM, 0.30, stroke=6))
        for (x, y, num, title, sub, _l) in self.jlabels:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2, PLATE_W, PLATE_H)):
                self._jplate(c, res, x, y, num, title, sub)
        if self.legend and _rect_hit(rect, self.legend_rect.makeOutset(200, 200)):
            L = self.legend_rect
            draw_tag(c, L, string=False)
            for i, s in enumerate(self.legend):
                sz = 190 if i == 0 else 120
                sz = min(sz, kit.fit(res, s, L.width() - 700, "cond", 0.05))
                draw_text(c, res, s, L.left() + 450, L.top() + 280 + i * 230, sz, "cond", INK if i == 0 else MUTE, 0.95, 0.05, "left")

    def _parapet(self, c, rect, S):
        o, i_ = S, S.makeInset(PAR_W, PAR_W)
        if not _rect_hit(rect, o.makeOutset(100, 100)):
            return
        pth = skia.Path(); pth.addRect(o); pth.addRect(i_); pth.setFillType(skia.PathFillType.kEvenOdd)
        # its shadow inside the roof (thrown down-right from the top and left walls)
        c.save(); c.clipRect(i_)
        c.drawRect(skia.Rect.MakeLTRB(i_.left(), i_.top(), i_.right(), i_.top() + 170), paint(SH, 0.30, blur=40))
        c.drawRect(skia.Rect.MakeLTRB(i_.left(), i_.top(), i_.left() + 130, i_.bottom()), paint(SH, 0.26, blur=40))
        c.restore()
        c.save(); c.clipPath(pth, skia.ClipOp.kIntersect, True)
        _tile(c, para_tex(), o, 700.0, skia.Paint(), off=(o.left(), o.top()))
        c.restore()
        c.drawRect(o, paint((255, 250, 236), 0.5, stroke=6))
        c.drawRect(i_, paint((120, 112, 100), 0.55, stroke=6))

    def _prop(self, c, x, y, h1, h2):
        """decoration between stations: a stack of spare floor tiles, a coil of cable, a broom, a drain grating"""
        c.save(); c.translate(x, y); c.rotate(-20 + 40 * h2)
        if h1 < 0.40 or h1 >= 0.80:                         # a stack of spare square tiles
            for j in range(3):
                R = skia.Rect.MakeXYWH(-230 + j * 14, -230 - j * 14, 460, 460)
                drop(c, R, 0.35, 30, 14)
                c.drawRect(R, paint((176, 120, 92), 1.0)); c.drawRect(R, paint((120, 80, 60), 0.8, stroke=6))
        elif h1 < 0.62:                                     # a coil of black cable
            for j in range(5):
                c.drawCircle(0, 0, 170 + j * 22, paint((26, 26, 28), 0.95, stroke=16))
            c.drawCircle(18, 26, 300, paint(SH, 0.25, blur=30))
        elif h1 < 0.80:                                     # a drain grating
            R = skia.Rect.MakeXYWH(-180, -180, 360, 360)
            c.drawRect(R, paint((64, 64, 66), 1.0))
            for j in range(7):
                c.drawLine(-160 + j * 53, -160, -160 + j * 53, 160, paint((30, 30, 32), 1.0, stroke=18))
            c.drawRect(R, paint((140, 140, 140), 0.8, stroke=8))
        else:                                               # a broom (a bamboo stick, a bristle head)
            c.drawRect(skia.Rect.MakeXYWH(-700 + 30, -20 + 40, 1200, 40), paint(SH, 0.35, blur=12))
            c.drawRect(skia.Rect.MakeXYWH(-700, -20, 1200, 40), paint((196, 170, 110), 1.0))
            c.drawRect(skia.Rect.MakeXYWH(500, -120, 260, 240), paint((150, 120, 70), 1.0))
            for j in range(9):
                c.drawLine(760, -110 + j * 27, 900, -120 + j * 30, paint((120, 96, 56), 1.0, stroke=10))
        c.restore()

    def _jplate(self, c, res, x, y, num, title, sub):
        R = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2, PLATE_W, PLATE_H)
        draw_text(c, res, num, R.left() + 280, y + 250, 640, "sten", CREAM, 0.92, 0.0, "left")
        tx = R.left() + 280 + kit.text_width(res, num, 640, "sten", 0.0) + 170
        wmax = R.right() - 220 - tx
        s1 = min(270, kit.fit(res, title, wmax, "sten", 0.02))
        draw_text(c, res, title, tx, y + 30, s1, "sten", CREAM, 0.96, 0.02, "left")
        s2 = min(124, kit.fit(res, sub, wmax, "cond", 0.06))
        draw_text(c, res, sub, tx, y + 250, s2, "cond", CMUTE, 0.95, 0.06, "left")


# ===================================================================== THE STREAM (the courier)

class Stream(Item):
    """Blue water running along the gutter path (a polyline through every roof's gutter and the downpipes). keys =
    [(t, s)] = the water front's distance along the path at t (monotone). Ripples drift along. .pos(t) the front.
    Stream(path_pts, keys, t_in, width=GUT_W)"""
    z = -40

    def __init__(self, pts, keys, t_in=-1.0, width=GUT_W, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.pts, self.keys, self.wd = pts, sorted(keys), width
        self.cum = [0.0]
        for (a, b) in zip(pts, pts[1:]):
            self.cum.append(self.cum[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        self.R = skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def bounds(self, res):
        return self.R

    def s_at(self, t):
        k = self.keys
        if not k or t <= k[0][0]:
            return k[0][1] if k else 0.0
        for (t0, s0), (t1, s1) in zip(k, k[1:]):
            if t <= t1:
                u = ease_in_out((t - t0) / max(1e-6, t1 - t0))
                return s0 + (s1 - s0) * u
        return k[-1][1]

    def point(self, s):
        s = clamp(s, 0, self.cum[-1])
        for i in range(len(self.pts) - 1):
            if s <= self.cum[i + 1] or i == len(self.pts) - 2:
                seg = max(1e-6, self.cum[i + 1] - self.cum[i])
                u = (s - self.cum[i]) / seg
                (x0, y0), (x1, y1) = self.pts[i], self.pts[i + 1]
                return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        return self.pts[-1]

    def pos(self, t):
        return self.point(self.s_at(t))

    def s_of(self, x, y):
        """distance along the path of the path point nearest (x, y)"""
        best, bs = 1e18, 0.0
        for i in range(len(self.pts) - 1):
            (x0, y0), (x1, y1) = self.pts[i], self.pts[i + 1]
            dx, dy = x1 - x0, y1 - y0
            L2 = dx * dx + dy * dy
            u = clamp(((x - x0) * dx + (y - y0) * dy) / L2) if L2 > 0 else 0
            px, py = x0 + dx * u, y0 + dy * u
            d = (px - x) ** 2 + (py - y) ** 2
            if d < best:
                best, bs = d, self.cum[i] + u * math.sqrt(L2)
        return bs

    def draw(self, c, res, t):
        a = self.fade(t)
        s_end = self.s_at(t)
        if a <= 0 or s_end <= 0:
            return
        path = skia.Path()
        path.moveTo(*self.pts[0])
        for i in range(1, len(self.pts)):
            if self.cum[i] <= s_end:
                path.lineTo(*self.pts[i])
            else:
                path.lineTo(*self.point(s_end))
                break
        stroke = skia.Path()
        p = paint((0, 0, 0), 1.0, stroke=self.wd); p.setStrokeCap(skia.Paint.kButt_Cap)
        p.getFillPath(path, stroke)
        draw_water(c, stroke, t, a, 420.0, (160.0, 0.0))
        c.drawPath(path, paint((210, 246, 255), 0.35 * a, stroke=self.wd * 0.18))
        fx, fy = self.point(s_end)
        c.drawCircle(fx, fy, self.wd * 0.62, paint((230, 250, 255), 0.55 * a, blur=18))


# ===================================================================== labels: tags and painted type

class Tag(Item):
    """A manila tag on a string, laid out pale from t_in and lit at lit_t: a title (cond, or fig for a figure) and sub
    lines (subs hidden until lit, so nothing is read early). (x, y) = the tag's LEFT-CENTRE (the eyelet end).
    Tag(x, y, w, h, t_in, lit_t, title, subs=(), size=None, sub_size=None, title_font='cond', title_rgb=INK, rot=0)"""
    z = 40

    def __init__(self, x, y, w, h, t_in, lit_t, title, subs=(), size=None, sub_size=None, title_font="cond",
                 title_rgb=INK, rot=0.0, t_out=None, z=None, sfx=True, subs_early=False, title_early=True, string=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.title = x, y, w, h, lit_t, title
        self.subs, self.rot = list(subs), rot
        self.size = size or h * 0.36
        self.sub_size = sub_size or max(80, self.size * 0.6)
        self.title_font, self.title_rgb, self.subs_early, self.title_early = title_font, title_rgb, subs_early, title_early
        self.string = string

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 600, self.y - self.h * 2, self.w + 1200, self.h * 4)

    def cues(self):
        return [("pop", self.lit_t, 0.3, {})] if (self.sfx and self.lit_t is not None and self.lit_t > 0.1) else []

    def _layout(self, res):
        k = min(self.h * 0.28, 90)
        tx = k * 1.9 + 40
        wmax = self.w - tx - 60
        s0 = min(self.size, kit.fit(res, self.title, wmax, self.title_font, 0.03))
        ss = [min(self.sub_size, kit.fit(res, s, wmax, "cond", 0.04)) for s in self.subs]
        tot = s0 * 0.72 + sum(s * 1.32 for s in ss)
        y0 = -tot / 2 + s0 * 0.72
        ys, yy = [y0], y0
        for s in ss:
            yy += s * 1.32
            ys.append(yy)
        return tx, s0, ss, ys

    def texts_for_check(self, res, t=None):
        tx, s0, ss, ys = self._layout(res)
        out = []
        w = kit.text_width(res, self.title, s0, self.title_font, 0.03)
        out.append((self.title, s0, self.title_font, (self.x + tx + w / 2, self.y + ys[0])))
        for s, sz, yb in zip(self.subs, ss, ys[1:]):
            w = kit.text_width(res, s, sz, "cond", 0.04)
            out.append((s, sz, "cond", (self.x + tx + w / 2, self.y + yb)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(0, -self.h / 2, self.w, self.h)
        draw_tag(c, R, a, 0.55 + 0.45 * v, string=self.string)
        tx, s0, ss, ys = self._layout(res)
        ta = a * (1.0 if self.title_early else v)
        draw_text(c, res, self.title, tx, ys[0], s0, self.title_font, _mix((150, 142, 124), self.title_rgb, v), ta, 0.03, "left")
        for s, sz, yb in zip(self.subs, ss, ys[1:]):
            sv = 1.0 if self.subs_early else v
            if sv > 0:
                draw_text(c, res, s, tx, yb, sz, "cond", MUTE, a * sv, 0.04, "left")
        c.restore()


class Paint(kit.Txt):
    """Type painted on the concrete: cream (or blue) letters with a faint worn edge. Before lit_t it shows as a faint
    ghost (laid out, not readable) when ghost=True, else hidden. Paint(text, x, y, size, t_in, lit_t=None, rgb=CREAM,
    font='cond', ghost=False, **Txt_kwargs). y is the baseline."""

    def __init__(self, text, x, y, size, t_in, lit_t=None, rgb=CREAM, font="cond", ghost=False, **k):
        k.setdefault("track", 0.04)
        super().__init__(text, x, y, size, t_in, rgb=rgb, font=font, **k)
        self.lit_t, self.lit_rgb, self.ghost = lit_t, rgb, ghost

    def draw(self, c, res, t):
        if self.lit_t is not None:
            v = ramp(t, self.lit_t, 0.25)
            if v <= 0 and not self.ghost:
                return
            self.rgb = _mix(GHOSTP, self.lit_rgb, v) if self.ghost else self.lit_rgb
            if not self.ghost:
                a0 = self.alpha
                self.alpha = a0 * v
                super().draw(c, res, t)
                self.alpha = a0
                return
        super().draw(c, res, t)


class LitTxt(kit.Txt):
    """kit Txt drawn in dim_rgb from t_in until lit_t, then lit to rgb over 0.3 s."""

    def __init__(self, text, x, y, size, t_in, lit_t, rgb=CREAM, dim_rgb=GHOSTP, **k):
        super().__init__(text, x, y, size, t_in, rgb=rgb, **k)
        self.lit_t, self.lit_rgb, self.dim_rgb = lit_t, rgb, dim_rgb

    def draw(self, c, res, t):
        v = ramp(t, self.lit_t, 0.3)
        self.rgb = _mix(self.dim_rgb, self.lit_rgb, v)
        super().draw(c, res, t)


# ===================================================================== generic marks (from L035 / L034)

class Rule(Item):
    """A straight line that draws on from a to b. Rule((x0, y0), (x1, y1), t_in, dur=0.5, width=12, rgb=CREAM, dash=None)"""
    z = 60

    def __init__(self, a, b, t_in, dur=0.5, width=12, rgb=None, dash=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.dur, self.wd, self.dash = a, b, dur, width, dash
        self.rgb = rgb if rgb is not None else CREAM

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

    def __init__(self, x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=ACCENT_LT, t_out=None, z=None, sfx=True):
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
    """A painted ring (stroke) drawn on clockwise from 12 o'clock. Ring(x, y, r, t_in, width=10, rgb=ACCENT_LT)"""
    z = 45

    def __init__(self, x, y, r, t_in, width=12, rgb=ACCENT_LT, dur=0.35, dash=None, ry=None, t_out=None, z=None, sfx=False):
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
    """A blue pulse from a point (something lands): two expanding rings. Ping(x, y, t_in, r=260, rings=2)"""
    z = 48

    def __init__(self, x, y, t_in, r=260, rings=2, t_out=None, z=None, sfx=True, rgb=ACCENT_LT):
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
                c.drawCircle(self.x, self.y, rr, paint(self.rgb, 0.8 * (1 - u), stroke=max(6.0, self.r * 0.07)))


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
        if getattr(self, "stream", None) is not None:      # the water in the gutter stays (it is the board's own)
            self.stream.draw(c, res, t)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 255)])
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class Veil(Item):
    """Lets an old station sink back into the roof: the plain board drawn over a world rect at `strength`."""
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


class Flash(Item):
    """A plate is struck: a soft flash over it, a blue frame that grows and fades, a small shake (sound "stamp")."""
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
        p = paint((255, 246, 236), self.flash * fl); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawRect(r, p)
        s = 1 + 0.12 * ease_out_cubic(u)
        rr = skia.Rect.MakeXYWH(self.x - self.w * s / 2, self.y - self.h * s / 2, self.w * s, self.h * s)
        c.drawRect(rr, paint(ACCENT_LT, 0.7 * fl, stroke=22))


class PayoffPlate(Item):
    """The chapter's payoff PAINTED onto its U plate at t_in (left -> right, line by line): a kicker, the line, and the
    accent line in blue. PayoffPlate(x, y, t_in, kicker, line, accent)"""
    z = 64

    def __init__(self, x, y, t_in, kicker="", line="", accent="", t_out=None, sfx=True, dur=0.55):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.kicker, self.line, self.accent, self.dur = x, y, kicker, line, accent, dur
        self.w = PLATE_W - 600

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - PLATE_W, self.y - PLATE_H, PLATE_W * 2, PLATE_H * 2)

    def cues(self):
        return [("stamp", self.t_in, 0.5, {})] if self.sfx else []

    def _sizes(self, res):
        return (130, min(190, kit.fit(res, self.line, self.w, "cond", 0.02)),
                min(250, kit.fit(res, self.accent or " ", self.w, "fig", 0.02)))

    def texts_for_check(self, res, t=None):
        s0, s1, s2 = self._sizes(res)
        return [(self.kicker, s0, "cond", (self.x, self.y - 360)), (self.line, s1, "cond", (self.x, self.y + 20)),
                (self.accent, s2, "fig", (self.x, self.y + 390))]

    def draw(self, c, res, t):
        f = self.fade(t)
        if f <= 0 or t < self.t_in:
            return
        s0, s1, s2 = self._sizes(res)
        rows = [(self.kicker, s0, "cond", CMUTE, self.y - 360, 0.12, 0.0),
                (self.line, s1, "cond", CREAM, self.y + 20, 0.02, 0.12),
                (self.accent, s2, "fig", ACCENT_LT, self.y + 390, 0.02, 0.30)]
        for (txt, sz, font, rgb, yb, tr, dly) in rows:
            u = ease_in_out(ramp(t, self.t_in + dly, self.dur))
            if u <= 0 or not txt:
                continue
            w = kit.text_width(res, txt, sz, font, tr)
            x0 = self.x - w / 2
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - 40, yb - sz * 1.2, x0 - 40 + (w + 80) * u, yb + sz * 0.4))
            draw_text(c, res, txt, self.x, yb, sz, font, rgb, f, tr, "center")
            c.restore()


class NumeralLit(Item):
    """A J plate's numeral is re-painted BLUE as its chapter starts (a small flash, a ring). (x, y) = the plate's centre."""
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
        R = skia.Rect.MakeXYWH(self.x - PLATE_W / 2, self.y - PLATE_H / 2, PLATE_W, PLATE_H)
        draw_text(c, res, self.numeral, R.left() + 280, self.y + 250, 640, "sten", ACCENT_LT, a, 0.0, "left")
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            c.drawRect(R.makeOutset(60 + 160 * (1 - fl), 60 + 160 * (1 - fl)), paint(ACCENT_LT, 0.55 * fl, stroke=22))


# ===================================================================== chapter-1 objects (reusable)

class SensexTube(Item):
    """A clear plastic tube laid on painted axes, bent along RBI's monthly averages of the Sensex (TRUE SCALE, linear).
    pts = [(month_index, value)], the axes from month m0..m1 and value 0..vmax inside rect (x0, y0, x1, y1).
    fills = [(t0, t1, i_from, i_to)]: water flows through the tube from month i_from to i_to between t0 and t1 (the
    water's front moves monthly-index by index; nothing typed rolls). ghost_to: months drawn as empty tube up to there.
    x_labels = [(month_index, text)], y_ticks = [values]. .xy(month_index, value) world point."""
    z = 30

    def __init__(self, x0, y0, x1, y1, pts, t_in, fills, vmax=4500.0, m0=0, m1=30, x_labels=(), y_ticks=(),
                 width=46, ghost_to=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.r = (x0, y0, x1, y1)
        self.pts, self.fills, self.vmax, self.m0, self.m1 = pts, fills, vmax, m0, m1
        self.x_labels, self.y_ticks, self.wd = x_labels, y_ticks, width
        self.ghost_to = ghost_to if ghost_to is not None else m1

    def xy(self, m, v):
        x0, y0, x1, y1 = self.r
        return x0 + (x1 - x0) * (m - self.m0) / (self.m1 - self.m0), y1 - (y1 - y0) * v / self.vmax

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 500, y0 - 300, x1 + 300, y1 + 400)

    def _path(self, i_to):
        p = skia.Path()
        first = True
        for (m, v) in self.pts:
            if m > i_to + 1e-6:
                # partial segment to i_to
                prev = [q for q in self.pts if q[0] <= i_to]
                if prev:
                    (ma, va) = prev[-1]
                    u = (i_to - ma) / (m - ma)
                    p.lineTo(*self.xy(i_to, va + (v - va) * u))
                break
            if first:
                p.moveTo(*self.xy(m, v)); first = False
            else:
                p.lineTo(*self.xy(m, v))
        return p

    def level(self, t):
        """the water front's month index at t"""
        lv = None
        for (t0, t1, a, b) in self.fills:
            if t >= t0:
                lv = a + (b - a) * ease_in_out(ramp(t, t0, max(1e-3, t1 - t0)))
        return lv

    def texts_for_check(self, res, t=None):
        x0, y0, x1, y1 = self.r
        out = [(lab, 84, "cond", (self.xy(m, 0)[0], y1 + 120)) for (m, lab) in self.x_labels]
        out += [(f"{int(v):,}", 80, "cond", (x0 - 120, self.xy(0, v)[1] + 28)) for v in self.y_ticks]
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x0, y0, x1, y1 = self.r
        # painted axes (cream paint on the concrete)
        ax = paint(CREAM, 0.75 * a, stroke=10)
        c.drawLine(x0, y1, x1 + 60, y1, ax)
        c.drawLine(x0, y1, x0, y0 - 40, ax)
        for v in self.y_ticks:
            yy = self.xy(0, v)[1]
            c.drawLine(x0 - 30, yy, x1, yy, paint(CREAM, 0.16 * a, stroke=5))
            draw_text(c, res, f"{int(v):,}", x0 - 60, yy + 28, 80, "cond", CMUTE, 0.9 * a, 0.02, "right")
        for (m, lab) in self.x_labels:
            xx = self.xy(m, 0)[0]
            c.drawLine(xx, y1, xx, y1 + 34, ax)
            draw_text(c, res, lab, xx, y1 + 120, 84, "cond", CMUTE, 0.9 * a, 0.03, "center")
        # the tube: shadow, empty plastic (pale), then the water inside to the front, then a glossy highlight
        full = self._path(self.ghost_to)
        sh = skia.Path(full); sh.offset(30 * SH_DX, 30 * SH_DY)
        c.drawPath(sh, paint(SH, 0.35 * a, stroke=self.wd + 10, blur=10))
        c.drawPath(full, paint((214, 222, 224), 0.42 * a, stroke=self.wd))
        c.drawPath(full, paint((250, 252, 252), 0.55 * a, stroke=6))
        lv = self.level(t)
        if lv is not None and lv > self.m0:
            wp = self._path(lv)
            c.drawPath(wp, paint(WATER_DK, a, stroke=self.wd * 0.80))
            c.drawPath(wp, paint(ACCENT, a, stroke=self.wd * 0.58))
            c.drawPath(wp, paint((210, 246, 255), 0.7 * a, stroke=self.wd * 0.14))
            # the front: a bright bead
            m_last = [q for q in self.pts if q[0] <= lv][-1]
            nxt = [q for q in self.pts if q[0] > lv]
            if nxt:
                u = (lv - m_last[0]) / (nxt[0][0] - m_last[0])
                fv = m_last[1] + (nxt[0][1] - m_last[1]) * u
            else:
                fv = m_last[1]
            fx, fy = self.xy(lv, fv)
            c.drawCircle(fx, fy, self.wd * 0.55, paint((230, 250, 255), 0.6 * a, blur=10))
        # clamps that hold the tube down (every few months)
        for (m, v) in self.pts[::4]:
            if m <= self.ghost_to:
                xx, yy = self.xy(m, v)
                c.drawRect(skia.Rect.MakeXYWH(xx - 16, yy - self.wd * 0.9, 32, self.wd * 1.8), paint(STEEL, 0.9 * a))


class Stub(Item):
    """A capped pipe stub coming up through the roof (seen from above: a flange, a pipe ring, a cap with a hex nut and a
    painted letter). cap_off_t: the cap unscrews (turns) and lifts off to the side, water shows inside (stages 2-6 use
    it when an open question is answered). Stub(x, y, r, t_in, letter, cap_off_t=None, lit_t=None)"""
    z = 34

    def __init__(self, x, y, r, t_in, letter, cap_off_t=None, lit_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.letter, self.cap_off_t, self.lit_t = x, y, r, letter, cap_off_t, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 4, self.y - self.r * 3, self.r * 8, self.r * 6)

    def cues(self):
        out = []
        if self.sfx and self.lit_t is not None:
            out.append(("pop", self.lit_t, 0.35, {}))
        if self.sfx and self.cap_off_t is not None:
            out.append(("slide", self.cap_off_t, 0.4, {}))
        return out

    def texts_for_check(self, res, t=None):
        return [(self.letter, self.r * 0.95, "sten", (self.x, self.y + self.r * 0.34))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + 50 * SH_DX, y + 50 * SH_DY, r * 1.45, paint(SH, 0.4 * a, blur=24))
        c.drawCircle(x, y, r * 1.45, paint((120, 118, 112), a))                 # the flange on the roof
        for k in range(6):
            ang = k * math.pi / 3
            c.drawCircle(x + math.cos(ang) * r * 1.22, y + math.sin(ang) * r * 1.22, r * 0.07, paint((70, 68, 64), a))
        c.drawCircle(x, y, r * 1.06, _vgrad(x - r, y - r, x + r, y + r, [(220, 222, 220), (150, 154, 156)], None, a))
        u = ease_in_out(ramp(t, self.cap_off_t, 0.8)) if self.cap_off_t is not None else 0.0
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        if u > 0:                                                               # inside: water
            pth = skia.Path(); pth.addCircle(x, y, r * 0.86)
            draw_water(c, pth, t, a, 300.0, (40.0, 30.0))
        # the cap (turns and slides off to the right)
        cx_, cy_ = x + u * r * 2.6, y - u * r * 0.4
        if u < 1 or True:
            c.save(); c.translate(cx_, cy_); c.rotate(u * 200)
            c.drawCircle(18, 26, r * 0.98, paint(SH, 0.35 * a * (0.4 + u), blur=12))
            c.drawCircle(0, 0, r * 0.98, _vgrad(-r, -r, r, r, [(206, 210, 210), (126, 132, 134)], None, a))
            hexp = skia.Path()
            for k in range(6):
                ang = k * math.pi / 3 + math.pi / 6
                (hexp.moveTo if k == 0 else hexp.lineTo)(math.cos(ang) * r * 0.80, math.sin(ang) * r * 0.80)
            hexp.close()
            c.drawPath(hexp, paint(_mix((150, 152, 150), (176, 180, 180), v), a))
            c.drawPath(hexp, paint((90, 94, 96), a, stroke=6))
            c.restore()
            draw_text(c, res, self.letter, cx_, cy_ + r * 0.34, r * 0.95, "sten", _mix((120, 122, 120), ACCENT_DEEP, v), a, 0.0, "center")


class Cistern(Item):
    """An open concrete cistern seen from above (thick walls, a dark empty floor), split by inner walls into
    compartments by width fractions. comps = [dict(frac, t, label?, sub?)]: compartment i fills with water from t (a
    rising sheen; empty = dark floor). hatch = [(i, t)]: a pale diagonal hatch over a compartment from t (marked).
    Cistern(x, y, w, h, t_in, comps, wall=70). .comp_rect(i) world rect of compartment i."""
    z = 26

    def __init__(self, x, y, w, h, t_in, comps, wall=70, hatch=(), t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.comps, self.wall, self.hatch = x, y, w, h, comps, wall, list(hatch)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("slide", c_["t"], 0.35, {}) for c_ in self.comps if c_.get("t") is not None] if self.sfx else []

    def comp_rect(self, i):
        x0 = self.x - self.w / 2 + self.wall
        W = self.w - 2 * self.wall
        fr = [c_["frac"] for c_ in self.comps]
        a = x0 + W * sum(fr[:i])
        b = a + W * fr[i]
        return skia.Rect.MakeLTRB(a + (self.wall * 0.3 if i > 0 else 0), self.y - self.h / 2 + self.wall,
                                  b - (self.wall * 0.3 if i < len(fr) - 1 else 0), self.y + self.h / 2 - self.wall)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        O = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, O, 0.5 * a, 60, 30)
        c.drawRect(O, paint((168, 162, 150), a))
        _tile(c, concrete_tex(), O, 1400.0, (lambda p: (p.setAlphaf(0.5 * a), p)[1])(skia.Paint()), off=(O.left(), O.top()))
        c.drawRect(O, paint((255, 246, 226), 0.35 * a, stroke=8))
        for i, cp in enumerate(self.comps):
            R = self.comp_rect(i)
            c.drawRect(R, paint((48, 46, 42), a))                                    # the empty floor, deep
            c.drawRect(skia.Rect.MakeLTRB(R.left(), R.top(), R.right(), R.top() + 60), paint(SH, 0.5 * a, blur=10))
            if cp.get("t") is not None:
                u = ease_out_cubic(ramp(t, cp["t"], 0.7))
                if u > 0:
                    draw_water(c, R, t, a * (0.35 + 0.65 * u), 500.0, (30.0, 20.0))
                    c.drawRect(R, paint((230, 250, 255), 0.35 * (1 - u) * a))
            for (j, th) in self.hatch:
                if j == i:
                    v = ramp(t, th, 0.4)
                    if v > 0:
                        c.save(); c.clipRect(R)
                        p_ = paint((236, 232, 220), 0.40 * v * a, stroke=20)
                        k = -R.height()
                        while k < R.width():
                            c.drawLine(R.left() + k, R.bottom(), R.left() + k + R.height(), R.top(), p_)
                            k += 110
                        c.restore()


class Channel(Item):
    """An open channel (a pipe opened along its top, seen from above) from (x0, y) to (x1, y), inner WIDTH = an amount
    (one scale per station); water flows along it from t (the front runs left -> right over dur), then keeps moving.
    band = (extra_width, t): a lighter band widening it to show a range (e.g. ₹3,000-4,000 crore). rim = wall px.
    Channel(x0, x1, y, width, t_in, t_flow, dur=0.8, band=None, rim=26)"""
    z = 28

    def __init__(self, x0, x1, y, width, t_in, t_flow, dur=0.8, band=None, rim=26, t_out=None, z=None, sfx=True, speed=320.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.wd, self.t_flow, self.dur, self.band, self.rim = x0, x1, y, width, t_flow, dur, band, rim
        self.speed = speed

    def bounds(self, res):
        hw = self.wd / 2 + (self.band[0] if self.band else 0) + self.rim + 200
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - hw, self.x1 + 200, self.y + hw)

    def cues(self):
        return [("slide", self.t_flow, 0.4, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        ex = self.band[0] if self.band else 0.0
        hw = self.wd / 2
        O = skia.Rect.MakeLTRB(self.x0, self.y - hw - ex - self.rim, self.x1, self.y + hw + self.rim)
        drop(c, O, 0.45 * a, 40, 18)
        c.drawRect(O, _vgrad(0, O.top(), 0, O.bottom(), [(196, 200, 200), (150, 156, 158), (110, 114, 116)], None, a))
        I = skia.Rect.MakeLTRB(self.x0 + self.rim, self.y - hw - ex, self.x1 - self.rim, self.y + hw)
        c.drawRect(I, paint((44, 46, 48), a))
        u = ease_in_out(ramp(t, self.t_flow, self.dur))
        if u > 0:
            W_ = skia.Rect.MakeLTRB(I.left(), self.y - hw, I.left() + I.width() * u, I.bottom())
            draw_water(c, W_, t, a, 420.0, (self.speed, 0.0))
            if self.band:
                v = ease_out_cubic(ramp(t, self.band[1], 0.6))
                if v > 0:
                    B_ = skia.Rect.MakeLTRB(I.left(), self.y - hw - ex * v, I.left() + I.width() * u, self.y - hw)
                    draw_water(c, B_, t, a * 0.45, 420.0, (self.speed, 0.0))
                    c.drawLine(B_.left(), B_.top(), B_.right(), B_.top(), paint((230, 250, 255), 0.6 * a, stroke=6, ))
        c.drawLine(O.left(), O.top() + 3, O.right(), O.top() + 3, paint((255, 250, 236), 0.5 * a, stroke=5))


class Buckets(Item):
    """THE UNIT: steel buckets seen from above in a grid (one bucket = a stated sum). values: count (fractional last
    bucket = a part-filled one: its water as a pie slice). Each bucket fills in order between t0 and t1 (water visible
    only when filled; empty buckets show their dark bottom). ghost = extra empty outlined buckets after the filled ones
    (a range's upper end, filled at ghost_t). Buckets(x, y, n, t_in, t0, t1, r=90, cols=10, gap=40, ghost=0, ghost_t=None)
    (x, y) = top-left bucket centre."""
    z = 32

    def __init__(self, x, y, n, t_in, t0, t1, r=90, cols=10, gap=40, ghost=0, ghost_t=None, t_out=None, z=None, sfx=True,
                 keys=(), empty_rgb=(60, 64, 66)):
        super().__init__(t_in, t_out, z, sfx)
        self.empty_rgb = empty_rgb                   # (stage 2) the dry bottom of an empty bucket: pass a paler steel
        self.x, self.y, self.n, self.t0, self.t1, self.r, self.cols, self.gap = x, y, n, t0, t1, r, cols, gap
        self.ghost, self.ghost_t = ghost, ghost_t
        self.keys = sorted(keys)                     # [(t, dx, dy)]: the whole group slides (eased) to these offsets

    def offset(self, t):
        k = [(-1e9, 0.0, 0.0)] + list(self.keys)
        for (t0, x0, y0), (t1, x1, y1) in zip(k, k[1:]):
            if t <= t1:
                u = ease_in_out((t - max(t0, t1 - 0.8)) / 0.8) if t > t1 - 0.8 else 0.0
                return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        return k[-1][1], k[-1][2]

    def cell(self, i):
        p = 2 * self.r + self.gap
        return self.x + (i % self.cols) * p, self.y + (i // self.cols) * p

    def size(self):
        tot = math.ceil(self.n + self.ghost)
        p = 2 * self.r + self.gap
        return min(tot, self.cols) * p - self.gap, math.ceil(tot / self.cols) * p - self.gap

    def bounds(self, res):
        w, h = self.size()
        xs = [0.0] + [k[1] for k in self.keys]; ys = [0.0] + [k[2] for k in self.keys]
        return skia.Rect.MakeLTRB(self.x - self.r - 200 + min(xs), self.y - self.r - 200 + min(ys),
                                  self.x + w + 200 + max(xs), self.y + h + 200 + max(ys))

    def cues(self):
        out = [("tick", self.t0, 0.3, {"dur": max(0.2, self.t1 - self.t0)})] if self.sfx else []
        return out + ([("slide", k[0] - 0.8, 0.3, {}) for k in self.keys] if self.sfx else [])

    def _bucket(self, c, x, y, a, fill, ghost=False, t=0.0, pale_rest=0.0):
        r = self.r
        if ghost:
            p = paint(CREAM, 0.6 * a, stroke=8); p.setPathEffect(skia.DashPathEffect.Make([30, 22], 0))
            c.drawCircle(x, y, r, p)
            return
        c.drawCircle(x + 22 * SH_DX, y + 22 * SH_DY, r * 1.04, paint(SH, 0.45 * a, blur=10))
        c.drawCircle(x, y, r, _vgrad(x - r, y - r, x + r, y + r, [(226, 230, 230), (140, 146, 148)], None, a))
        c.drawCircle(x, y, r * 0.84, paint(self.empty_rgb, a))
        if fill > 0:
            pth = skia.Path()
            if fill >= 0.999:
                pth.addCircle(x, y, r * 0.82)
            else:
                pth.moveTo(x, y); pth.arcTo(skia.Rect.MakeXYWH(x - r * 0.82, y - r * 0.82, r * 1.64, r * 1.64), -90, 360 * fill, False)
                pth.close()
            draw_water(c, pth, t, a, 260.0, (20.0, 12.0))
        if pale_rest > 0 and fill < 0.999:                      # the rest of a part-filled bucket, pale (a range's top)
            pth = skia.Path(); pth.moveTo(x, y)
            pth.arcTo(skia.Rect.MakeXYWH(x - r * 0.82, y - r * 0.82, r * 1.64, r * 1.64), -90 + 360 * fill, 360 * pale_rest, False)
            pth.close()
            draw_water(c, pth, t, a * 0.45, 260.0, (20.0, 12.0))
        c.drawArc(skia.Rect.MakeXYWH(x - r * 1.12, y - r * 1.12, r * 2.24, r * 2.24), 200, 140, False, paint((90, 94, 96), a, stroke=7))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        ox, oy = self.offset(t)
        c.save(); c.translate(ox, oy)
        full = int(math.floor(self.n + 1e-9))
        frac = self.n - full
        nb = full + (1 if frac > 1e-6 else 0)
        g_on = self.ghost_t is not None and t >= self.ghost_t
        ghost_left = self.ghost
        for i in range(nb):
            x, y = self.cell(i)
            ti = self.t0 + (self.t1 - self.t0) * (i / max(1, nb - 1)) if nb > 1 else self.t0
            part = i == nb - 1 and frac > 1e-6
            f = (frac if part else 1.0) if t >= ti else 0.0
            rest = 0.0
            if part and ghost_left > 0:
                rest = min(1.0 - frac, ghost_left)
                ghost_left -= rest
            self._bucket(c, x, y, a, f, t=t, pale_rest=rest if (g_on and f > 0) else 0.0)
        for j in range(int(round(ghost_left))):
            x, y = self.cell(nb + j)
            g = self.ghost_t is not None and t >= self.ghost_t
            self._bucket(c, x, y, a, 0.0, ghost=True, t=t) if not g else self._bucket(c, x, y, a * 0.6, 1.0, t=t)
        c.restore()


class StrongBox(Item):
    """A steel securities box seen from above (a riveted lid, a hasp and padlock, a stencilled label) that moves along
    keys [(t, x, y)] (eased). StrongBox(keys, t_in, w=900, h=600, label='GOVT SECURITIES')"""
    z = 36

    def __init__(self, keys, t_in, w=900, h=600, label="", t_out=None, z=None, sfx=True, empty_t=None):
        super().__init__(t_in, t_out, z, sfx)
        self.keys, self.w, self.h, self.label, self.empty_t = sorted(keys), w, h, label, empty_t

    def at(self, t):
        k = self.keys
        if t <= k[0][0]:
            return k[0][1:]
        for (t0, x0, y0), (t1, x1, y1) in zip(k, k[1:]):
            if t <= t1:
                u = ease_in_out((t - t0) / max(1e-6, t1 - t0))
                return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        return k[-1][1:]

    def bounds(self, res):
        xs = [k[1] for k in self.keys]; ys = [k[2] for k in self.keys]
        return skia.Rect.MakeLTRB(min(xs) - self.w, min(ys) - self.h, max(xs) + self.w, max(ys) + self.h)

    def cues(self):
        return [("slide", k[0], 0.35, {}) for k in self.keys[1:]] if self.sfx else []

    def texts_for_check(self, res, t=0.0):
        x, y = self.at(t)
        return [(self.label, self.h * 0.16, "sten", (x, y + self.h * 0.30))] if self.label else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y = self.at(t)
        R = skia.Rect.MakeXYWH(x - self.w / 2, y - self.h / 2, self.w, self.h)
        drop(c, R, 0.5 * a, 50, 22)
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(150, 158, 156), (98, 106, 106)], None, a))
        c.drawRect(R.makeInset(40, 40), paint((70, 76, 76), 0.7 * a, stroke=8))
        for (fx, fy) in ((0.06, 0.08), (0.94, 0.08), (0.06, 0.92), (0.94, 0.92)):
            c.drawCircle(R.left() + R.width() * fx, R.top() + R.height() * fy, 14, paint((200, 204, 200), a))
        # hasp and padlock at the front edge
        c.drawRect(skia.Rect.MakeXYWH(x - 50, R.bottom() - 70, 100, 110), paint((60, 62, 60), a))
        c.drawRoundRect(skia.Rect.MakeXYWH(x - 70, R.bottom() + 10, 140, 120), 20, 20, paint(BRASS, a))
        if self.label:
            sz = min(self.h * 0.16, kit.fit(res, self.label, self.w * 0.82, "sten", 0.04))
            draw_text(c, res, self.label, x, y + sz * 0.34, sz, "sten", (226, 230, 226), 0.9 * a, 0.04, "center")


class DayStrip(Item):
    """A painted strip of n day ticks (a fortnight) between x0 and x1 at y; the ticks fill in blue one by one from t0 to
    t1. DayStrip(x0, x1, y, n, t_in, t0, t1)"""
    z = 30

    def __init__(self, x0, x1, y, n, t_in, t0, t1, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.n, self.t0, self.t1 = x0, x1, y, n, t0, t1

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - 200, self.x1 + 100, self.y + 200)

    def cues(self):
        return [("tick", self.t0, 0.25, {"dur": self.t1 - self.t0})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        w = (self.x1 - self.x0) / self.n
        k = int(self.n * ramp(t, self.t0, self.t1 - self.t0) + 1e-6) if t >= self.t0 else 0
        for i in range(self.n):
            R = skia.Rect.MakeXYWH(self.x0 + i * w + 10, self.y - 50, w - 20, 100)
            c.drawRect(R, paint(CREAM, 0.55 * a, stroke=6))
            if i < k:
                c.drawRect(R.makeInset(10, 10), paint(ACCENT_LT, 0.9 * a))


class RecPage(Item):
    """A typed RECREATION page (Courier Prime on off-white paper): a header (the report and date), grey rows standing in
    for the rest of the page (never filler words), the real sentences in `lines` (wrapped by the caller) from row `at`,
    each highlighted in pale blue at its time (hi = [(line_index, t)]). footer = RECREATION + source. (x, y) = centre.
    RecPage(x, y, w, h, t_in, lines, size=74, header='', footer='', hi=(), at=2, rows=12, rot=0)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, lines, size=74, header="", footer="", hi=(), at=2, rows=12, rot=0.0,
                 lead=1.55, hsize=62, t_out=None, z=None, sfx=True, hi_dur=0.45):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.size = x, y, w, h, list(lines), size
        self.header, self.footer, self.hi, self.at, self.rows, self.rot = header, footer, list(hi), at, rows, rot
        self.lead, self.hs, self.hi_dur = lead, hsize, hi_dur

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - m, self.y - m, 2 * m, 2 * m)

    def cues(self):
        return [("pencil", t, 0.3, {}) for (_, t) in self.hi] if self.sfx else []

    def _L(self):
        return -self.w / 2 + self.w * 0.08

    def row_y(self, i):
        return -self.h / 2 + self.hs * 3.4 + i * self.lead * self.size

    def texts_for_check(self, res, t=None):
        out, L = [], self._L()
        if self.header:
            w = kit.text_width(res, self.header, self.hs, "monob", 0.0)
            out.append((self.header, self.hs, "monob", (self.x + L + w / 2, self.y - self.h / 2 + self.hs * 1.9)))
        for i, s in enumerate(self.lines):
            w = kit.text_width(res, s, self.size, "mono", 0.0)
            out.append((s, self.size, "mono", (self.x + L + w / 2, self.y + self.row_y(self.at + i))))
        if self.footer:
            w = kit.text_width(res, self.footer, self.hs, "cond", 0.04)
            out.append((self.footer, self.hs, "cond", (self.x + L + w / 2, self.y + self.h / 2 - self.hs * 0.9)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        drop(c, R, 0.45 * a, 50, 26)
        c.drawRect(R, paint(PAPER, a))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 250, 236, 0.10), (60, 50, 30, 0.08)], None, a))
        c.drawRect(R, paint((160, 150, 130), 0.5 * a, stroke=4))
        L = self._L()
        Rr = self.w / 2 - self.w * 0.08
        if self.header:
            draw_text(c, res, self.header, L, -self.h / 2 + self.hs * 1.9, self.hs, "monob", INK, a, 0.0, "left")
            c.drawLine(L, -self.h / 2 + self.hs * 2.5, Rr, -self.h / 2 + self.hs * 2.5, paint(MUTE, 0.5 * a, stroke=4))
        his = {}
        for (i, th) in self.hi:
            his.setdefault(i, th)
        typed = set(range(self.at, self.at + len(self.lines)))
        for r in range(self.rows):
            yb = self.row_y(r)
            if yb > self.h / 2 - self.hs * 2.0:
                break
            if r in typed:
                i = r - self.at
                s = self.lines[i]
                if i in his:
                    u = ease_in_out(ramp(t, his[i], self.hi_dur))
                    if u > 0:
                        wl = kit.text_width(res, s.rstrip(), self.size, "mono", 0.0)
                        c.drawRect(skia.Rect.MakeLTRB(L - 12, yb - self.size * 0.80, L - 12 + (wl + 24) * u, yb + self.size * 0.26),
                                   paint(HILITE, 0.95 * a))
                draw_text(c, res, s, L, yb, self.size, "mono", INK, a, 0.0, "left")
            else:
                ln = (Rr - L) * (0.55 + 0.4 * _hash(r * 7.3 + self.w))
                c.drawRect(skia.Rect.MakeLTRB(L, yb - self.size * 0.44, L + ln, yb - self.size * 0.16), paint((196, 190, 176), 0.85 * a))
        if self.footer:
            draw_text(c, res, self.footer, L, self.h / 2 - self.hs * 0.9, self.hs, "cond", MUTE, a, 0.04, "left")
        c.restore()


# ===================================================================== stage-2 items (chapters II-III, 29 Dec 2026)

class PipeRun(Item):
    """A run of open steel pipe (a channel seen from above) along a polyline pts, rounded elbows, inner width `width`.
    Laid out DRY from t_in (dark inside). draw_t: the run itself draws on from pts[0] over draw_dur (a new route).
    t_flow: water runs in from pts[0] (its front moves along the run by length over dur) and keeps moving. ghost_t: the
    run sinks to a pale dashed outline (a route given up). PipeRun(pts, t_in, width=70, t_flow=None, dur=0.8, ...)"""
    z = 27

    def __init__(self, pts, t_in, width=70, t_flow=None, dur=0.8, ghost_t=None, draw_t=None, draw_dur=0.6, rim=18,
                 speed=260.0, t_out=None, z=None, sfx=True, fast_t=None, fast=1.0):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.wd, self.t_flow, self.dur, self.ghost_t = pts, width, t_flow, dur, ghost_t
        self.draw_t, self.draw_dur, self.rim, self.speed, self.fast_t, self.fast = draw_t, draw_dur, rim, speed, fast_t, fast
        p = skia.Path(); p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        self.path = p
        xs, ys = [q[0] for q in pts], [q[1] for q in pts]
        self.R = skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def bounds(self, res):
        return self.R

    def cues(self):
        out = []
        if self.sfx and self.t_flow is not None:
            out.append(("slide", self.t_flow, 0.3, {}))
        if self.sfx and self.draw_t is not None:
            out.append(("pencil", self.draw_t, 0.3, {}))
        return out

    def _off(self, t):
        if self.fast_t is None or t <= self.fast_t:
            return self.speed * t
        u = ramp(t, self.fast_t, 0.6)
        return self.speed * self.fast_t + self.speed * (1 + (self.fast - 1) * u) * (t - self.fast_t)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        g = ease_in_out(ramp(t, self.ghost_t, 0.6)) if self.ghost_t is not None else 0.0
        v = ease_out_cubic(ramp(t, self.draw_t, self.draw_dur)) if self.draw_t is not None else 1.0
        if v <= 0:
            return
        path = partial_path(self.path, v)
        if g > 0:
            dp = paint(CREAM, 0.45 * a * g, stroke=8); dp.setPathEffect(skia.DashPathEffect.Make([40, 30], 0))
            o = skia.Path(); sp = paint((0, 0, 0), 1.0, stroke=self.wd + 2 * self.rim); sp.getFillPath(path, o)
            c.drawPath(o, dp)
        aa = a * (1 - g)
        if aa <= 0.01:
            return
        sh = skia.Path(path); sh.offset(26 * SH_DX, 26 * SH_DY)
        c.drawPath(sh, paint(SH, 0.40 * aa, stroke=self.wd + 2 * self.rim, blur=12))
        c.drawPath(path, paint((150, 156, 158), aa, stroke=self.wd + 2 * self.rim))
        c.drawPath(path, paint((206, 210, 210), 0.55 * aa, stroke=self.wd + self.rim * 0.9))
        c.drawPath(path, paint((44, 46, 48), aa, stroke=self.wd))
        if self.t_flow is not None:
            u = ease_in_out(ramp(t, self.t_flow, self.dur))
            if u > 0:
                wp = partial_path(path, u)
                stroke = skia.Path()
                p = paint((0, 0, 0), 1.0, stroke=self.wd * 0.92); p.setStrokeCap(skia.Paint.kButt_Cap)
                p.getFillPath(wp, stroke)
                c.save(); c.clipPath(stroke, skia.ClipOp.kIntersect, True)
                pp = skia.Paint(); pp.setAlphaf(aa)
                R = stroke.getBounds().makeOutset(420, 420)
                _tile(c, water_tex(), R, 420.0, pp, off=(self._off(t) % 420.0, (self._off(t) * 0.3) % 420.0))
                c.restore()
                c.drawPath(wp, paint((210, 246, 255), 0.30 * aa, stroke=self.wd * 0.16))


class Joint(Item):
    """A numbered pipe joint: a steel collar round the pipe at (x, y) (vertical=True: across a vertical pipe) and a
    painted numeral disc at (nx, ny). The collar is grey from t_in; the numeral appears pale at num_t and is lit blue
    at lit_t (collar and disc turn blue). Joint(x, y, nx, ny, numeral, t_in, num_t, lit_t, w=70, vertical=False)"""
    z = 38

    def __init__(self, x, y, nx, ny, numeral, t_in, num_t, lit_t, w=70, vertical=False, r=95, collar=True, t_out=None,
                 z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.nx, self.ny, self.num, self.num_t, self.lit_t = x, y, nx, ny, numeral, num_t, lit_t
        self.wd, self.vertical, self.r, self.collar = w, vertical, r, collar

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.x, self.nx) - 400, min(self.y, self.ny) - 400, max(self.x, self.nx) + 400,
                                  max(self.y, self.ny) + 400)

    def cues(self):
        return [("pop", self.lit_t, 0.35, {})] if self.sfx else []

    def texts_for_check(self, res, t=None):
        if t is not None and t < self.num_t:
            return []
        return [(self.num, self.r * 1.05, "sten", (self.nx, self.ny + self.r * 0.38))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3)
        if not self.vertical:
            R = skia.Rect.MakeLTRB(self.x - 44, self.y - self.wd / 2 - 46, self.x + 44, self.y + self.wd / 2 + 46)
        else:
            R = skia.Rect.MakeLTRB(self.x - self.wd / 2 - 46, self.y - 44, self.x + self.wd / 2 + 46, self.y + 44)
        if self.collar:
            drop(c, R, 0.4 * a, 22, 10, rr=14)
            c.drawRoundRect(R, 14, 14, paint(_mix((170, 174, 174), ACCENT, v), a))
            c.drawRoundRect(R, 14, 14, paint(_mix((96, 100, 102), (20, 120, 150), v), a, stroke=7))
            for (bx, by) in ((R.left() + 18, R.top() + 18), (R.right() - 18, R.top() + 18), (R.left() + 18, R.bottom() - 18),
                             (R.right() - 18, R.bottom() - 18)):
                c.drawCircle(bx, by, 9, paint((80, 84, 86), a))
        n = ramp(t, self.num_t, 0.3)
        if n > 0:
            c.drawCircle(self.nx + 14, self.ny + 18, self.r, paint(SH, 0.3 * a * n, blur=10))
            c.drawCircle(self.nx, self.ny, self.r, paint((60, 58, 54), 0.55 * a * n))
            c.drawCircle(self.nx, self.ny, self.r, paint(_mix(GHOSTP, ACCENT_LT, v), a * n, stroke=10))
            draw_text(c, res, self.num, self.nx, self.ny + self.r * 0.38, self.r * 1.05, "sten", _mix(GHOSTP, ACCENT_LT, v),
                      a * n, 0.0, "center")


class LiftBox(StrongBox):
    """A StrongBox that LIFTS AWAY at lift_t (rises toward the camera: it grows, drifts up, its shadow softens, it
    fades), leaving its spot empty. LiftBox(keys, t_in, lift_t, w=900, h=600, label='')"""

    def __init__(self, keys, t_in, lift_t, **k):
        super().__init__(keys, t_in, **k)
        self.lift_t = lift_t

    def cues(self):
        return ([("slide", self.lift_t, 0.35, {})] if self.sfx else []) + super().cues()

    def texts_for_check(self, res, t=0.0):
        return [] if (t or 0.0) >= self.lift_t else super().texts_for_check(res, t)

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.lift_t, 0.75))
        if u >= 0.999:
            return
        x, y = self.at(t)
        s = 1 + 0.30 * u
        c.save()
        c.saveLayerAlpha(None, int(255 * (1 - u) ** 1.3))
        c.translate(x + 140 * u, y - 260 * u); c.scale(s, s); c.translate(-x, -y)
        super().draw(c, res, t)
        c.restore(); c.restore()


class Cheque(Item):
    """A cheque slip (an ILLUSTRATION: printed guide lines and PAY: ..., no bank name, no amount, no signature) that
    moves along keys [(t, x, y)] (eased) and DROPS into a bucket at drop_t (it turns, shrinks and fades as it falls).
    Cheque(keys, t_in, drop_t, pay='PAY: BANK A', w=720, h=320, rot=-4)"""
    z = 44

    def __init__(self, keys, t_in, drop_t, pay="PAY: BANK A", w=720, h=320, rot=-4.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.keys, self.drop_t, self.pay, self.w, self.h, self.rot = sorted(keys), drop_t, pay, w, h, rot

    def at(self, t):
        k = self.keys
        if t <= k[0][0]:
            return k[0][1:]
        for (t0, x0, y0), (t1, x1, y1) in zip(k, k[1:]):
            if t <= t1:
                u = ease_in_out((t - t0) / max(1e-6, t1 - t0))
                return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        return k[-1][1:]

    def bounds(self, res):
        xs = [k[1] for k in self.keys]; ys = [k[2] for k in self.keys]
        return skia.Rect.MakeLTRB(min(xs) - self.w, min(ys) - self.h * 2, max(xs) + self.w, max(ys) + self.h * 2)

    def cues(self):
        return [("slide", self.keys[1][0] if len(self.keys) > 1 else self.t_in, 0.3, {}), ("drop", self.drop_t, 0.35, {})] \
            if self.sfx else []

    def texts_for_check(self, res, t=0.0):
        if (t or 0.0) >= self.drop_t:
            return []
        x, y = self.at(t or 0.0)
        return [(self.pay, 84, "mono", (x - self.w / 2 + 50 + kit.text_width(res, self.pay, 84, "mono", 0.0) / 2, y + 40))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        d = ease_in_out(ramp(t, self.drop_t, 0.55))
        if a <= 0 or d >= 0.999:
            return
        x, y = self.at(t)
        c.save(); c.translate(x, y + 60 * d); c.rotate(self.rot + 70 * d); c.scale(1 - 0.75 * d, 1 - 0.75 * d)
        aa = a * (1 - d)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        drop(c, R, 0.45 * aa, 30 * (1 - d) + 10, 16)
        c.drawRect(R, paint((236, 238, 228), aa))
        c.drawRect(R.makeInset(16, 16), paint((150, 170, 176), 0.8 * aa, stroke=5))
        draw_text(c, res, "CHEQUE", -self.w / 2 + 50, -self.h / 2 + 92, 64, "sten", (110, 120, 124), aa, 0.06, "left")
        draw_text(c, res, self.pay, -self.w / 2 + 50, 40, 84, "mono", INK, aa, 0.0, "left")
        c.drawLine(-self.w / 2 + 50, 70, self.w / 2 - 60, 70, paint(MUTE, 0.6 * aa, stroke=4))
        c.drawLine(-self.w / 2 + 50, 128, self.w / 2 - 260, 128, paint(MUTE, 0.5 * aa, stroke=4))
        c.drawRect(skia.Rect.MakeLTRB(self.w / 2 - 210, 90, self.w / 2 - 50, 150), paint(MUTE, 0.5 * aa, stroke=4))
        c.restore()


class ReceiptForm(Item):
    """A GENERIC bank-receipt (BR) form, an ILLUSTRATION: off-white paper, a header, blank ruled fields (labels only,
    nothing filled in: no bank name, number, amount or signature) and a footer naming it an illustration. Laid into
    place at t_land (drops in from above the roof: 1.18 -> 1 scale, the shadow tightening).
    ReceiptForm(x, y, w, h, t_in, t_land, header, fields, footer, rot=0, size=80)"""
    z = 46

    def __init__(self, x, y, w, h, t_in, t_land, header, fields, footer, rot=0.0, size=80, hsize=92, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_land, self.header, self.fields = x, y, w, h, t_land, header, list(fields)
        self.footer, self.rot, self.size, self.hs = footer, rot, size, hsize

    def bounds(self, res):
        m = max(self.w, self.h) * 0.8
        return skia.Rect.MakeXYWH(self.x - m, self.y - m, 2 * m, 2 * m)

    def cues(self):
        return [("drop", self.t_land + 0.45, 0.3, {})] if self.sfx else []

    def _rows(self):
        L = -self.w / 2 + 70
        out = [(self.header, self.hs, "monob", L, -self.h / 2 + 130)]
        for i, f in enumerate(self.fields):
            out.append((f, self.size, "mono", L, -self.h / 2 + 300 + i * 150))
        out.append((self.footer, 80, "cond", L, self.h / 2 - 50))
        return out

    def texts_for_check(self, res, t=None):
        if t is not None and t < self.t_land + 0.5:
            return []
        out = []
        for (s, sz, font, L, yb) in self._rows():
            w = kit.text_width(res, s, sz, font, 0.0)
            out.append((s, sz, font, (self.x + L + w / 2, self.y + yb)))
        return out

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_land, 0.55))
        a = self.fade(t) * ramp(t, self.t_land, 0.25)
        if a <= 0:
            return
        s = 1.18 - 0.18 * u
        c.save(); c.translate(self.x, self.y - 120 * (1 - u)); c.rotate(self.rot + 3 * (1 - u)); c.scale(s, s)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        drop(c, R, 0.45 * a, 30 + 90 * (1 - u), 18 + 30 * (1 - u))
        c.drawRect(R, paint(PAPER, a))
        c.drawRect(R.makeInset(22, 22), paint((170, 160, 140), 0.7 * a, stroke=5))
        rows = self._rows()
        for k, (s_, sz, font, L, yb) in enumerate(rows):
            rgb = MUTE if font == "cond" else INK
            draw_text(c, res, s_, L, yb, sz, font, rgb, a, 0.0 if font != "cond" else 0.04, "left")
            if 0 < k < len(rows) - 1:                      # the blank ruled line after each field label
                x0 = L + kit.text_width(res, s_, sz, font, 0.0) + 30
                if x0 < self.w / 2 - 120:
                    c.drawLine(x0, yb + 8, self.w / 2 - 70, yb + 8, paint(MUTE, 0.7 * a, stroke=4))
        c.drawLine(-self.w / 2 + 70, -self.h / 2 + 170, self.w / 2 - 70, -self.h / 2 + 170, paint(MUTE, 0.6 * a, stroke=5))
        c.restore()


class SlipRow(Item):
    """A row of n small receipt slips (paper, 'BR' stencilled, two grey rows) laid edge to edge from x0 to x1 at y (two
    rows when rows=2), from t_in. At t_empty the first k slips go HOLLOW (their paper fades to a dashed outline: nothing
    behind them). SlipRow(x0, x1, y, n, t_in, k, t_empty, rows=2, h=200)"""
    z = 33

    def __init__(self, x0, x1, y, n, t_in, k, t_empty, rows=2, h=200, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.n, self.k, self.t_empty, self.rows, self.h = x0, x1, y, n, k, t_empty, rows, h

    def cells(self):
        per = math.ceil(self.n / self.rows)
        w = (self.x1 - self.x0) / per
        out = []
        for i in range(self.n):
            col, row = i % per, i // per
            out.append(skia.Rect.MakeXYWH(self.x0 + col * w + 10, self.y + row * (self.h + 30), w - 20, self.h))
        return out

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 200, self.x1 + 200, self.y + self.rows * (self.h + 30) + 200)

    def cues(self):
        return [("pencil", self.t_empty, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        cs = self.cells()
        per = math.ceil(self.n / self.rows)
        for i, R in enumerate(cs):
            col = i % per
            hollow = self._hollow(i, per)
            e = ease_in_out(ramp(t, self.t_empty + 0.03 * col, 0.45)) if hollow else 0.0
            drop(c, R, 0.35 * a * (1 - e), 22, 10)
            c.drawRect(R, paint(PAPER, a * (1 - 0.85 * e)))
            c.drawRect(R, paint((160, 150, 130), 0.6 * a * (1 - e), stroke=4))
            draw_text(c, res, "BR", R.left() + 22, R.top() + 70, 58, "sten", (110, 104, 92), a * (1 - 0.7 * e), 0.06, "left")
            for j in range(2):
                yy = R.top() + 110 + j * 40
                c.drawRect(skia.Rect.MakeLTRB(R.left() + 22, yy, R.right() - 22 - 30 * j, yy + 14), paint((196, 190, 176), a * (1 - e)))
            if e > 0:
                dp = paint(CREAM, 0.85 * a * e, stroke=7); dp.setPathEffect(skia.DashPathEffect.Make([26, 18], 0))
                c.drawRect(R, dp)

    def _hollow(self, i, per):
        """slips are emptied column by column from the left (both rows), so the hollow part is a left block"""
        col, row = i % per, i // per
        order = col * self.rows + row
        return order < self.k


class ArmyLoop(Item):
    """THE STAGE ARMY (the committee's image): an oval loop of open pipe (centre x, y; radii rx, ry) through n_tanks small
    round bank tanks; from t_go n receipt slips (numbered 1..n) travel round it (one lap every `period` s); a tally board
    in the middle adds one mark each time a slip passes the counting gate (12 o'clock) after t_tally, in groups of five
    (no number). ArmyLoop(x, y, rx, ry, t_in, t_go, t_tally, n=4, period=2.0, n_tanks=3)"""
    z = 34

    def __init__(self, x, y, rx, ry, t_in, t_go, t_tally, n=4, period=2.0, n_tanks=3, tank_label="BANK", tally_label="",
                 t_out=None, z=None, sfx=True, max_marks=30, tank_r=175, slip=(230, 150)):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.rx, self.ry, self.t_go, self.t_tally = x, y, rx, ry, t_go, t_tally
        self.n, self.period, self.n_tanks, self.tank_label, self.tally_label, self.max_marks = n, period, n_tanks, tank_label, tally_label, max_marks
        self.slip_w, self.slip_h = slip
        self.tank_r = tank_r

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.rx - 500, self.y - self.ry - 500, 2 * self.rx + 1000, 2 * self.ry + 1000)

    def cues(self):
        return [("tick", self.t_tally, 0.25, {"dur": 3.0})] if self.sfx else []

    def _theta(self, i, t):
        th0 = -math.pi / 2 - 0.35 - i * 2 * math.pi / self.n
        if t <= self.t_go:
            return th0
        dt = t - self.t_go
        w = 2 * math.pi / self.period
        ease = min(dt, 0.6)                                   # a soft start (0.6 s to full speed)
        return th0 + w * (dt - ease + ease * ease / 1.2) if dt < 0.6 else th0 + w * (dt - 0.3)

    def pt(self, th):
        return self.x + self.rx * math.cos(th), self.y + self.ry * math.sin(th)

    def marks(self, t):
        if t <= self.t_tally:
            return 0
        g = -math.pi / 2
        tot = 0
        for i in range(self.n):
            a0 = self._theta(i, self.t_tally) - g
            a1 = self._theta(i, t) - g
            tot += max(0, math.floor(a1 / (2 * math.pi)) - math.floor(a0 / (2 * math.pi)))
        return min(tot, self.max_marks)

    def texts_for_check(self, res, t=None):
        out = []
        for k in range(self.n_tanks if self.tank_label else 0):
            th = math.pi / 2 + k * 2 * math.pi / self.n_tanks + (math.pi / self.n_tanks if self.n_tanks % 2 == 0 else 0)
            tx, ty = self.pt(th)
            out.append((self.tank_label, 62, "sten", (tx, ty + 22)))
        if self.tally_label:
            out.append((self.tally_label, 80, "cond", (self.x, self.y - 70)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        O = skia.Rect.MakeXYWH(self.x - self.rx, self.y - self.ry, 2 * self.rx, 2 * self.ry)
        loop = skia.Path(); loop.addOval(O)
        sh = skia.Path(loop); sh.offset(26 * SH_DX, 26 * SH_DY)
        c.drawPath(sh, paint(SH, 0.4 * a, stroke=120, blur=12))
        c.drawPath(loop, paint((150, 156, 158), a, stroke=120))
        c.drawPath(loop, paint((206, 210, 210), 0.55 * a, stroke=96))
        c.drawPath(loop, paint((44, 46, 48), a, stroke=80))
        st = skia.Path(); paint((0, 0, 0), 1.0, stroke=72).getFillPath(loop, st)
        c.save(); c.clipPath(st, skia.ClipOp.kIntersect, True)
        pp = skia.Paint(); pp.setAlphaf(a * 0.9)
        _tile(c, water_tex(), O.makeOutset(500, 500), 420.0, pp, off=((150 * t) % 420.0, (60 * t) % 420.0))
        c.restore()
        # the bank tanks on the loop (round, open, full of water)
        for k in range(self.n_tanks):
            th = math.pi / 2 + k * 2 * math.pi / self.n_tanks + (math.pi / self.n_tanks if self.n_tanks % 2 == 0 else 0)
            tx, ty = self.pt(th)
            tr = self.tank_r
            c.drawCircle(tx + 30 * SH_DX, ty + 30 * SH_DY, tr, paint(SH, 0.45 * a, blur=16))
            c.drawCircle(tx, ty, tr, paint((168, 162, 150), a))
            c.drawCircle(tx, ty, tr, paint((255, 246, 226), 0.35 * a, stroke=8))
            pth = skia.Path(); pth.addCircle(tx, ty, tr * 0.77)
            draw_water(c, pth, t, a, 300.0, (25.0, 15.0))
            if self.tank_label:
                c.drawCircle(tx, ty, tr * 0.6, paint((40, 40, 40), 0.40 * a))
                draw_text(c, res, self.tank_label, tx, ty + 22, 62, "sten", CREAM, a, 0.06, "center")
        # the counting gate at 12 o'clock
        gx, gy = self.pt(-math.pi / 2)
        c.drawRect(skia.Rect.MakeLTRB(gx - 16, gy - 110, gx + 16, gy + 110), paint(ACCENT_LT, 0.85 * a))
        # the slips going round
        for i in range(self.n):
            th = self._theta(i, t)
            sx, sy = self.pt(th)
            ang = math.degrees(math.atan2(self.ry * math.cos(th), -self.rx * math.sin(th)))
            c.save(); c.translate(sx, sy); c.rotate(ang)
            R = skia.Rect.MakeXYWH(-self.slip_w / 2, -self.slip_h / 2, self.slip_w, self.slip_h)
            drop(c, R, 0.45 * a, 22, 10)
            c.drawRect(R, paint(PAPER, a))
            c.drawRect(R, paint((160, 150, 130), 0.7 * a, stroke=4))
            draw_text(c, res, "BR", R.left() + 16, R.top() + 56, 48, "sten", (110, 104, 92), a, 0.04, "left")
            draw_text(c, res, str(i + 1), R.right() - 18, R.bottom() - 20, self.slip_h * 0.56, "sten", ACCENT_DEEP, a, 0.0, "right")
            c.restore()
        # the tally board (inside the loop): one stroke a pass, groups of five
        m = self.marks(t)
        if self.tally_label:
            draw_text(c, res, self.tally_label, self.x, self.y - 70, 80, "cond", CMUTE, a, 0.06, "center")
        x0 = self.x - 5 * 70
        for j in range(m):
            grp_, k = divmod(j, 5)
            row, gcol = divmod(grp_, 3)
            bx = x0 + gcol * 260
            by = self.y + 10 + row * 150
            if k < 4:
                c.drawLine(bx + k * 40, by, bx + k * 40 + 6, by + 110, paint(CREAM, 0.95 * a, stroke=12))
            else:
                c.drawLine(bx - 20, by + 90, bx + 150, by + 20, paint(CREAM, 0.95 * a, stroke=12))


class Grid100(Item):
    """A 10 x 10 grid of small open cells (top-left corner x, y; cell c, gap g) laid out dark from t_in; n cells fill
    with water in reading order between t0 and t1 (a picture: the figure lands separately)."""
    z = 30

    def __init__(self, x, y, n, t_in, t0, t1, c=80, g=14, t_out=None, z=None, sfx=True, empty_rgb=(96, 92, 86)):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.t0, self.t1, self.c, self.g = x, y, n, t0, t1, c, g
        self.empty_rgb = empty_rgb

    def size(self):
        return 10 * self.c + 9 * self.g

    def bounds(self, res):
        s = self.size()
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 200, s + 400, s + 400)

    def cues(self):
        return [("tick", self.t0, 0.25, {"dur": max(0.2, self.t1 - self.t0)})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        s = self.size()
        O = skia.Rect.MakeXYWH(self.x - 30, self.y - 30, s + 60, s + 60)
        drop(c, O, 0.45 * a, 40, 20)
        c.drawRect(O, paint((150, 145, 136), a))
        c.drawRect(O, paint((255, 246, 226), 0.35 * a, stroke=6))
        k = 0
        if t >= self.t0:
            k = self.n if self.t1 <= self.t0 else int(round(self.n * ease_out_cubic(ramp(t, self.t0, self.t1 - self.t0))))
        water = skia.Path()
        for i in range(100):
            R = skia.Rect.MakeXYWH(self.x + (i % 10) * (self.c + self.g), self.y + (i // 10) * (self.c + self.g), self.c, self.c)
            c.drawRect(R, paint(self.empty_rgb, a))
            if i < k:
                water.addRect(R.makeInset(4, 4))
        if k > 0:
            draw_water(c, water, t, a, 400.0, (20.0, 10.0))


class BucketField(Item):
    """THE UNIT as a FIELD (hundreds or thousands of buckets): n buckets in `cols` columns at pitch p, from the bottom-left
    corner (x, y_bot) up, filled from the BOTTOM row up. Two cached images (empty rims / full) clipped per row, so a field
    of 3,234 costs one image draw. Laid out as pale empty rims from t_in, fills row by row between t0 and t1 (a picture:
    the figure lands separately), the last bucket part-filled (a pie slice). glints = [t, ...]: a wave of glints sweeps
    across every bucket from each t. BucketField(x, y_bot, n, cols, p, t_in, t0, t1, glints=())"""
    z = 31

    def __init__(self, x, y_bot, n, cols, p, t_in, t0, t1, glints=(), t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.yb, self.n, self.cols, self.p, self.t0, self.t1, self.glints = x, y_bot, n, cols, p, t0, t1, list(glints)
        self.nb = math.ceil(n - 1e-9)
        self.rows = math.ceil(self.nb / cols)

    def rect(self):
        return skia.Rect.MakeLTRB(self.x, self.yb - self.rows * self.p, self.x + self.cols * self.p, self.yb)

    def bounds(self, res):
        return self.rect().makeOutset(200, 200)

    def cues(self):
        return [("tick", self.t0, 0.25, {"dur": max(0.2, self.t1 - self.t0)})] if self.sfx else []

    def _ctr(self, i):
        return self.x + (i % self.cols + 0.5) * self.p, self.yb - (i // self.cols + 0.5) * self.p

    def _img(self, res, kind):
        sc = min(1.2, max(0.3, res.scale * 1.7))
        key = ("bucketfield", id(self), kind, round(sc, 3))
        if key in res.cache:
            return res.cache[key]
        R = self.rect().makeOutset(self.p, self.p)
        w, h = int(R.width() * sc) + 2, int(R.height() * sc) + 2
        surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.ColorType.kRGBA_8888_ColorType, skia.AlphaType.kPremul_AlphaType))
        r = self.p * 0.42
        with surf as cc:
            cc.clear(skia.Color(0, 0, 0, 0)); cc.scale(sc, sc); cc.translate(-R.left(), -R.top())
            if kind == "empty":
                for i in range(self.nb):
                    x, y = self._ctr(i)
                    cc.drawCircle(x, y, r, paint((128, 132, 134), 0.85))
                    cc.drawCircle(x, y, r, paint((214, 218, 218), 0.70, stroke=max(1.5, r * 0.22)))
            elif kind == "full":
                water = skia.Path()
                full = int(math.floor(self.n + 1e-9)); frac = self.n - full
                for i in range(self.nb):
                    x, y = self._ctr(i)
                    cc.drawCircle(x + r * 0.25, y + r * 0.3, r * 1.04, paint(SH, 0.45, blur=max(1.0, r * 0.25)))
                    cc.drawCircle(x, y, r, _vgrad(x - r, y - r, x + r, y + r, [(226, 230, 230), (140, 146, 148)]))
                    cc.drawCircle(x, y, r * 0.80, paint((60, 64, 66), 1.0))
                    if i < full:
                        water.addCircle(x, y, r * 0.78)
                    elif frac > 1e-6:
                        water.moveTo(x, y)
                        water.arcTo(skia.Rect.MakeXYWH(x - r * 0.78, y - r * 0.78, r * 1.56, r * 1.56), -90, 360 * frac, False)
                        water.close()
                draw_water(cc, water, 0.0, 1.0, 260.0)
            else:                                             # glint: each bucket's water flashes bright
                for i in range(self.nb):
                    x, y = self._ctr(i)
                    cc.drawCircle(x, y, r * 0.80, paint((235, 250, 255), 0.85))
                    cc.drawCircle(x - r * 0.3, y - r * 0.3, r * 0.45, paint((255, 255, 255), 1.0, blur=max(1.0, r * 0.2)))
        img = surf.makeImageSnapshot().withDefaultMipmaps()
        res.cache[key] = (img, R)
        return res.cache[key]

    def _blit(self, c, res, kind, clip, a):
        img, R = self._img(res, kind)
        c.save(); c.clipRect(clip, skia.ClipOp.kIntersect, True)
        p = skia.Paint(AntiAlias=True); p.setAlphaf(a)
        c.drawImageRect(img, skia.Rect.MakeWH(img.width(), img.height()), R, SAMPLING, p, skia.Canvas.kStrict_SrcRectConstraint)
        c.restore()

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        Rf = self.rect().makeOutset(self.p, self.p)
        rows_full = 0.0
        if t >= self.t0:
            rows_full = self.rows if self.t1 <= self.t0 else self.rows * ease_in_out(ramp(t, self.t0, self.t1 - self.t0))
        ycut = self.yb - rows_full * self.p
        if rows_full < self.rows:
            self._blit(c, res, "empty", skia.Rect.MakeLTRB(Rf.left(), Rf.top(), Rf.right(), ycut + 0.5), a)
        if rows_full > 0:
            self._blit(c, res, "full", skia.Rect.MakeLTRB(Rf.left(), ycut, Rf.right(), Rf.bottom()), a)
        for tg in self.glints:
            u = ramp(t, tg, 1.3)
            if 0 < u < 1:
                img, R = self._img(res, "glint")
                lp = skia.Paint(); lp.setBlendMode(skia.BlendMode.kScreen); lp.setAlphaf(0.9)
                c.saveLayer(Rf, lp)
                p = skia.Paint(AntiAlias=True)
                c.drawImageRect(img, skia.Rect.MakeWH(img.width(), img.height()), R, SAMPLING, p, skia.Canvas.kStrict_SrcRectConstraint)
                band = max(Rf.width(), Rf.height()) * 0.35
                cx = Rf.left() - band + (Rf.width() + 2 * band) * u
                cy = Rf.bottom() + band - (Rf.height() + 2 * band) * u
                g = skia.GradientShader.MakeLinear([skia.Point(cx - band * 0.7, cy + band * 0.7), skia.Point(cx + band * 0.7, cy - band * 0.7)],
                                                   [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, int(255 * a)), skia.Color(0, 0, 0, 0)])
                mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
                c.drawRect(Rf, mp)
                c.restore()


class FlowChannel(Channel):
    """A Channel whose water runs RIGHT -> LEFT (dir=-1) or left -> right, and can SPEED UP at fast_t (the texture runs
    `fast` times quicker and bright streaks race along it). FlowChannel(x0, x1, y, width, t_in, t_flow, dur=0.8, dir=-1,
    fast_t=None, fast=4.0, rim=26, speed=320)"""

    def __init__(self, x0, x1, y, width, t_in, t_flow, dur=0.8, dir=-1, fast_t=None, fast=4.0, floaters=0,
                 dry_rgb=(44, 46, 48), **k):
        super().__init__(x0, x1, y, width, t_in, t_flow, dur, **k)
        self.dir, self.fast_t, self.fast, self.floaters, self.dry_rgb = dir, fast_t, fast, floaters, dry_rgb

    def _off(self, t):
        if self.fast_t is None or t <= self.fast_t:
            return self.speed * t
        u = ramp(t, self.fast_t, 0.5)
        return self.speed * self.fast_t + self.speed * (1 + (self.fast - 1) * u) * (t - self.fast_t)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        hw = self.wd / 2
        O = skia.Rect.MakeLTRB(self.x0, self.y - hw - self.rim, self.x1, self.y + hw + self.rim)
        drop(c, O, 0.45 * a, 40, 18)
        c.drawRect(O, _vgrad(0, O.top(), 0, O.bottom(), [(196, 200, 200), (150, 156, 158), (110, 114, 116)], None, a))
        I = skia.Rect.MakeLTRB(self.x0 + self.rim, self.y - hw, self.x1 - self.rim, self.y + hw)
        c.drawRect(I, paint(self.dry_rgb, a))
        if self.dry_rgb[0] > 90:                                   # a dry channel: a cement floor, its wall's shadow
            _tile(c, concrete_tex(), I, 1100.0, (lambda p_: (p_.setAlphaf(0.55 * a), p_)[1])(skia.Paint()), off=(I.left(), I.top()))
            c.drawRect(skia.Rect.MakeLTRB(I.left(), I.top(), I.right(), I.top() + min(60, I.height() * 0.2)), paint(SH, 0.35 * a, blur=14))
            c.drawRect(skia.Rect.MakeLTRB(I.left(), I.top(), I.left() + 40, I.bottom()), paint(SH, 0.25 * a, blur=12))
        u = ease_in_out(ramp(t, self.t_flow, self.dur))
        if u > 0:
            if self.dir < 0:
                W_ = skia.Rect.MakeLTRB(I.right() - I.width() * u, I.top(), I.right(), I.bottom())
            else:
                W_ = skia.Rect.MakeLTRB(I.left(), I.top(), I.left() + I.width() * u, I.bottom())
            off = (self.dir * self._off(t)) % 420.0
            c.save(); c.clipRect(W_, skia.ClipOp.kIntersect, True)
            pp = skia.Paint(); pp.setAlphaf(a)
            _tile(c, water_tex(), W_.makeOutset(420, 420), 420.0, pp, off=(off, 0.0))
            if self.fast_t is not None and t > self.fast_t:      # streaks racing along
                v = ramp(t, self.fast_t, 0.4)
                for j in range(9):
                    ph = (_hash(j * 3.7) + (t - self.fast_t) * (1.4 + 0.5 * _hash(j))) % 1.0
                    sx = I.right() - ph * (I.width() + 600) if self.dir < 0 else I.left() + ph * (I.width() + 600)
                    sy = I.top() + I.height() * (0.15 + 0.7 * _hash(j * 1.3))
                    c.drawLine(sx, sy, sx - self.dir * 320, sy, paint((235, 252, 255), 0.55 * a * v, stroke=10))
            for j in range(self.floaters):                         # paper slips riding the water (they move with it)
                span = I.width() + 400
                ph = (_hash(j * 7.1 + 2) * span + self._off(t) * 0.9) % span
                fx = I.right() + 200 - ph if self.dir < 0 else I.left() - 200 + ph
                fy = I.top() + I.height() * (0.25 + 0.5 * _hash(j * 2.9))
                c.save(); c.translate(fx, fy); c.rotate(-12 + 24 * _hash(j * 5.3) + 8 * math.sin(t * 1.7 + j))
                R = skia.Rect.MakeXYWH(-95, -60, 190, 120)
                c.drawRect(R.makeOffset(14, 18), paint(SH, 0.35 * a, blur=8))
                c.drawRect(R, paint(PAPER, 0.95 * a))
                c.drawRect(R, paint((160, 150, 130), 0.7 * a, stroke=4))
                draw_text(c, res, "BR", -78, -10, 46, "sten", (110, 104, 92), 0.9 * a, 0.04, "left")
                c.drawRect(skia.Rect.MakeLTRB(-78, 18, 70, 30), paint((196, 190, 176), a))
                c.restore()
            c.restore()
        c.drawLine(O.left(), O.top() + 3, O.right(), O.top() + 3, paint((255, 250, 236), 0.5 * a, stroke=5))


class SliceTank(Item):
    """A round steel tank of water seen from above (centre x, y, radius r). At t_slice a wedge of frac (from 12 o'clock,
    COUNTER-clockwise when ccw=True) is marked: two painted divider lines draw on, the wedge slides out along its
    bisector by `gap`, the rest dims a little. SliceTank(x, y, r, frac, t_in, t_slice, gap=70, ccw=True)"""
    z = 30

    def __init__(self, x, y, r, frac, t_in, t_slice, gap=70, ccw=True, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.frac, self.t_slice, self.gap, self.ccw = x, y, r, frac, t_slice, gap, ccw

    def bounds(self, res):
        R = self.r + self.gap + 300
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("slide", self.t_slice, 0.35, {})] if self.sfx else []

    def wedge_dir(self):
        sweep = 360 * self.frac * (-1 if self.ccw else 1)
        mid = math.radians(-90 + sweep / 2)
        return math.cos(mid), math.sin(mid)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        u = ease_out_cubic(ramp(t, self.t_slice, 0.6))
        sweep = 360 * self.frac * (-1 if self.ccw else 1)
        dx, dy = self.wedge_dir()
        ox, oy = dx * self.gap * u, dy * self.gap * u
        c.drawCircle(x + 40 * SH_DX, y + 40 * SH_DY, r + 40, paint(SH, 0.45 * a, blur=26))
        c.drawCircle(x, y, r + 40, _vgrad(x - r, y - r, x + r, y + r, [(216, 220, 220), (130, 136, 138)], None, a))
        c.drawCircle(x, y, r, paint((52, 54, 56), a))
        box = skia.Rect.MakeXYWH(x - r * 0.95, y - r * 0.95, r * 1.9, r * 1.9)
        rest = skia.Path(); rest.moveTo(x, y)
        rest.arcTo(box, -90 if self.ccw else -90 + sweep, 360 - abs(sweep), False); rest.close()
        draw_water(c, rest, t, a * (1 - 0.55 * u), 360.0, (20.0, 12.0))
        wedge = skia.Path(); wedge.moveTo(x, y); wedge.arcTo(box, -90, sweep, False); wedge.close()
        wedge.offset(ox, oy)
        if u > 0:
            c.drawPath(wedge, paint(SH, 0.5 * a * u, blur=14))
        draw_water(c, wedge, t, a, 360.0, (20.0, 12.0))
        if u > 0:
            c.drawPath(wedge, paint((230, 250, 255), 0.18 * a * u))
            c.drawPath(wedge, paint(ACCENT_LT, a * u, stroke=16))


class SquareTank(Item):
    """A small square concrete tank seen from above (centre x, y; outer side s, wall w), its floor dark; filled with
    water at t_fill (a sheen settles). SquareTank(x, y, s, t_in, t_fill, wall=None)"""
    z = 30

    def __init__(self, x, y, s, t_in, t_fill, wall=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.t_fill = x, y, s, t_fill
        self.wall = wall if wall is not None else max(8.0, s * 0.14)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s - 200, self.y - self.s - 200, 2 * self.s + 400, 2 * self.s + 400)

    def cues(self):
        return [("tick", self.t_fill, 0.25, {})] if (self.sfx and self.t_fill is not None) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        O = skia.Rect.MakeXYWH(self.x - self.s / 2, self.y - self.s / 2, self.s, self.s)
        drop(c, O, 0.5 * a, max(8, self.s * 0.12), max(4, self.s * 0.08))
        c.drawRect(O, paint((176, 170, 158), a))
        c.drawRect(O, paint((255, 246, 226), 0.4 * a, stroke=max(2, self.s * 0.03)))
        I = O.makeInset(self.wall, self.wall)
        c.drawRect(I, paint((48, 46, 42), a))
        if self.t_fill is not None:
            u = ease_out_cubic(ramp(t, self.t_fill, 0.6))
            if u > 0:
                draw_water(c, I, t, a * (0.35 + 0.65 * u), 200.0, (10.0, 6.0))
                c.drawRect(I, paint((230, 250, 255), 0.35 * (1 - u) * a))


class Pins(Item):
    """Two brass tacks holding a print or a page to the roof, at its top edge x ± w * 0.40 (from L035). Pins(x, y_top, w, t_in)"""
    z = 34

    def __init__(self, x, y_top, w, t_in, t_out=None, z=None, rot=0.0):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.rot = x, y_top, w, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - 300, self.w * 2, 600)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        for dx in (-self.w * 0.40, self.w * 0.40):
            c.drawCircle(dx + 10, 40, 34, paint((0, 0, 0), 0.4 * a, blur=10))
            c.drawCircle(dx, 30, 30, _vgrad(dx - 30, 0, dx + 30, 60, [(250, 226, 150), (198, 156, 70), (120, 86, 30)], None, a))
            c.drawCircle(dx - 9, 21, 9, paint((255, 250, 220), 0.6 * a))
        c.restore()


# ===================================================================== stage-3 items (chapters IV-V, 30 Dec 2026)

def _keyed(keys, t):
    """value of a monotone key list [(t, v)] at t (eased between keys; flat outside)"""
    if not keys:
        return 0.0
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            return v0 + (v1 - v0) * ease_in_out((t - t0) / max(1e-6, t1 - t0))
    return keys[-1][1]


def _sector(x, y, r, frac, start=-90.0):
    p = skia.Path()
    if frac >= 0.999:
        p.addCircle(x, y, r)
    else:
        p.moveTo(x, y); p.arcTo(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), start, 360 * frac, False); p.close()
    return p


class SlotBuckets(Item):
    """THE UNIT with a HOLE: n bucket SLOTS (fractional last slot = a sector) in a grid (x, y = the first slot's centre).
    A slot with no water is a dashed outline on a pale dry floor (money that should be there and is not); water fills
    the slots in order as `level` (keys [(t, buckets)]) rises, and leaves them in reverse as it falls (a drain). marks =
    (t, upto): from t, the first `upto` buckets' worth of water is ringed in blue (traced). SlotBuckets(x, y, n, t_in,
    level=[(t, v)], r=95, cols=4, gap=30, marks=None)"""
    z = 32

    def __init__(self, x, y, n, t_in, level=(), r=95, cols=4, gap=30, marks=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.r, self.cols, self.gap = x, y, n, r, cols, gap
        self.level, self.marks = sorted(level), marks

    def cell(self, i):
        p = 2 * self.r + self.gap
        return self.x + (i % self.cols) * p, self.y + (i // self.cols) * p

    def bounds(self, res):
        nb = math.ceil(self.n - 1e-9)
        p = 2 * self.r + self.gap
        return skia.Rect.MakeLTRB(self.x - self.r - 200, self.y - self.r - 200, self.x + min(nb, self.cols) * p + 200,
                                  self.y + math.ceil(nb / self.cols) * p + 200)

    def cues(self):
        if not self.sfx:
            return []
        out = []
        for (a, b) in zip(self.level, self.level[1:]):
            if abs(b[1] - a[1]) > 0.2:
                out.append(("tick", a[0], 0.3, {"dur": max(0.2, b[0] - a[0])}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        lv = _keyed(self.level, t) if self.level else 0.0
        mk = 0.0
        if self.marks and t >= self.marks[0]:
            mk = self.marks[1] * ease_out_cubic(ramp(t, self.marks[0], 0.5))
        nb = math.ceil(self.n - 1e-9)
        r = self.r
        for i in range(nb):
            x, y = self.cell(i)
            cap = min(1.0, self.n - i)
            w = clamp(lv - i, 0.0, cap)
            # the dry floor / steel rim of the slot
            if w > 0.001:
                c.drawCircle(x + 22 * SH_DX, y + 22 * SH_DY, r * 1.04, paint(SH, 0.45 * a, blur=10))
                c.drawCircle(x, y, r, _vgrad(x - r, y - r, x + r, y + r, [(226, 230, 230), (140, 146, 148)], None, a))
                c.drawCircle(x, y, r * 0.84, paint((126, 130, 132), a))
                draw_water(c, _sector(x, y, r * 0.82, w), t, a, 260.0, (20.0, 12.0))
                c.drawArc(skia.Rect.MakeXYWH(x - r * 1.12, y - r * 1.12, r * 2.24, r * 2.24), 200, 140, False,
                          paint((90, 94, 96), a, stroke=7))
            else:
                c.drawPath(_sector(x, y, r * 0.98, cap), paint((96, 92, 86), 0.55 * a))
            rest = cap - w
            if rest > 0.01:                                    # the missing part: a dashed outline (the hole)
                p = paint(CREAM, 0.85 * a, stroke=9); p.setPathEffect(skia.DashPathEffect.Make([26, 18], 0))
                c.drawPath(_sector(x, y, r * 0.98, rest, -90 + 360 * w), p)
            if mk > i + 0.02 and w > 0.001:
                c.drawCircle(x, y, r * 1.16, paint(ACCENT_LT, a * clamp((mk - i) * 3), stroke=12))


class SlipTrain(Item):
    """n small numbered paper slips (cheques: ILLUSTRATION, a numeral only) that leave a point together at t_go and
    travel (staggered) to a row: slip i ends at (x0 + i * pitch, y). SlipTrain(start, x0, y, pitch, n, t_in, t_go)"""
    z = 46

    def __init__(self, start, x0, y, pitch, n, t_in, t_go, dur=0.9, w=110, h=72, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.start, self.x0, self.y, self.pitch, self.n, self.t_go, self.dur, self.w, self.h = start, x0, y, pitch, n, t_go, dur, w, h

    def bounds(self, res):
        xs = [self.start[0], self.x0, self.x0 + self.n * self.pitch]
        ys = [self.start[1], self.y]
        return skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def cues(self):
        return [("slide", self.t_go, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_go, 0.2)
        if a <= 0:
            return
        sx, sy = self.start
        for i in range(self.n):
            u = ease_in_out(ramp(t, self.t_go + 0.07 * (self.n - 1 - i), self.dur))
            ex, ey = self.x0 + i * self.pitch, self.y
            x = sx + (ex - sx) * u
            y = sy + (ey - sy) * u - math.sin(u * math.pi) * 60
            c.save(); c.translate(x, y); c.rotate(-6 + 12 * _hash(i * 3.1) * (1 - u) + 3 * (_hash(i) - 0.5))
            R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
            drop(c, R, 0.40 * a, 14, 8)
            c.drawRect(R, paint((236, 238, 228), a))
            c.drawRect(R.makeInset(7, 7), paint((150, 170, 176), 0.8 * a, stroke=3))
            c.drawRect(skia.Rect.MakeLTRB(R.left() + 12, R.bottom() - 22, R.right() - 40, R.bottom() - 16), paint(MUTE, 0.6 * a))
            draw_text(c, res, str(i + 1), R.right() - 12, R.top() + self.h * 0.62, self.h * 0.6, "sten", ACCENT_DEEP, a, 0.0, "right")
            c.restore()


class ChairsRing(Item):
    """MUSICAL CHAIRS (the committee's image): an oval loop of open pipe (centre x, y; radii rx, ry) through n round
    tanks, all full of water but ONE: the hole (a dry floor, a dashed rim). From t_go the hole hops from tank to tank,
    faster and faster (the water refills the last tank as the next one empties), and stops at t_stop on tank stop_k
    (0 = 6 o'clock, counting clockwise). ChairsRing(x, y, rx, ry, n, t_in, t_go, t_stop, stop_k=0)"""
    z = 34

    def __init__(self, x, y, rx, ry, n, t_in, t_go, t_stop, stop_k=0, tank_r=150, hops=13, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.rx, self.ry, self.n, self.t_go, self.t_stop = x, y, rx, ry, n, t_go, t_stop
        self.tank_r = tank_r
        # hop times: accelerating from t_go to t_stop; the last hop lands on stop_k
        k = hops
        span = t_stop - t_go
        self.hop_t = [t_go + span * (1 - (1 - (j + 1) / k) ** 1.6) for j in range(k)]
        self.start_k = (stop_k - k) % n

    def tank_xy(self, k):
        th = math.pi / 2 + k * 2 * math.pi / self.n
        return self.x + self.rx * math.cos(th), self.y + self.ry * math.sin(th)

    def hole_at(self, t):
        j = sum(1 for th in self.hop_t if t >= th)
        return (self.start_k + j) % self.n, (self.hop_t[j - 1] if j > 0 else None)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.rx - 500, self.y - self.ry - 500, 2 * self.rx + 1000, 2 * self.ry + 1000)

    def cues(self):
        return [("tick", self.t_go, 0.25, {"dur": self.t_stop - self.t_go})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        O = skia.Rect.MakeXYWH(self.x - self.rx, self.y - self.ry, 2 * self.rx, 2 * self.ry)
        loop = skia.Path(); loop.addOval(O)
        sh = skia.Path(loop); sh.offset(26 * SH_DX, 26 * SH_DY)
        c.drawPath(sh, paint(SH, 0.4 * a, stroke=100, blur=12))
        c.drawPath(loop, paint((150, 156, 158), a, stroke=100))
        c.drawPath(loop, paint((206, 210, 210), 0.55 * a, stroke=80))
        c.drawPath(loop, paint((44, 46, 48), a, stroke=64))
        st = skia.Path(); paint((0, 0, 0), 1.0, stroke=58).getFillPath(loop, st)
        sp = 90.0 + (300.0 * ramp(t, self.t_go, 1.2) if t < self.t_stop else 0.0)
        c.save(); c.clipPath(st, skia.ClipOp.kIntersect, True)
        pp = skia.Paint(); pp.setAlphaf(a * 0.9)
        _tile(c, water_tex(), O.makeOutset(500, 500), 420.0, pp, off=((sp * t) % 420.0, (40 * t) % 420.0))
        c.restore()
        hk, th = self.hole_at(t)
        prev = (hk - 1) % self.n
        u = ease_in_out(ramp(t, th, 0.14)) if th is not None else 1.0
        tr = self.tank_r
        for k in range(self.n):
            tx, ty = self.tank_xy(k)
            c.drawCircle(tx + 30 * SH_DX, ty + 30 * SH_DY, tr, paint(SH, 0.45 * a, blur=16))
            c.drawCircle(tx, ty, tr, paint((168, 162, 150), a))
            c.drawCircle(tx, ty, tr, paint((255, 246, 226), 0.35 * a, stroke=8))
            c.drawCircle(tx, ty, tr * 0.80, paint((120, 116, 108), a))            # a dry floor
            full = 1.0
            if k == hk:
                full = 1 - u
            elif k == prev and th is not None:
                full = u
            if full > 0.01:
                pth = skia.Path(); pth.addCircle(tx, ty, tr * 0.77 * (0.35 + 0.65 * full))
                draw_water(c, pth, t, a * (0.4 + 0.6 * full), 300.0, (25.0, 15.0))
            if k == hk and u > 0.5:
                p = paint(CREAM, 0.9 * a, stroke=8); p.setPathEffect(skia.DashPathEffect.Make([24, 16], 0))
                c.drawCircle(tx, ty, tr * 0.80, p)


class PaperSlot(Item):
    """A place for a paper (a monthly statement): a dashed outline with its label painted pale (and a '?' inside) from
    t_in; at t_fill a paper sheet is laid into it (header = label, grey rows: no words). PaperSlot(x, y, w, h, t_in,
    t_fill, label)"""
    z = 36

    def __init__(self, x, y, w, h, t_in, t_fill, label, q=True, t_out=None, z=None, sfx=True, size=84):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_fill, self.label, self.q, self.size = x, y, w, h, t_fill, label, q, size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def cues(self):
        return [("drop", self.t_fill + 0.3, 0.3, {})] if (self.sfx and self.t_fill is not None) else []

    def texts_for_check(self, res, t=None):
        return [(self.label, self.size, "cond", (self.x, self.y - self.h / 2 + 130))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        u = ease_out_cubic(ramp(t, self.t_fill, 0.45)) if self.t_fill is not None else 0.0
        p = paint(CREAM, 0.8 * a * (1 - u), stroke=8); p.setPathEffect(skia.DashPathEffect.Make([28, 20], 0))
        c.drawRect(R, p)
        if u < 1:
            draw_text(c, res, self.label, self.x, R.top() + 130, self.size, "cond", GHOSTP, a * (1 - u), 0.05, "center")
            if self.q:
                draw_text(c, res, "?", self.x, self.y + 120, 220, "fig", GHOSTP, 0.8 * a * (1 - u), 0.0, "center")
        if u > 0:
            s = 1.12 - 0.12 * u
            c.save(); c.translate(self.x, self.y - 60 * (1 - u)); c.rotate(-2.0 + 1.0 * u); c.scale(s, s)
            P = skia.Rect.MakeXYWH(-self.w / 2 + 14, -self.h / 2 + 14, self.w - 28, self.h - 28)
            drop(c, P, 0.45 * a * u, 20 + 50 * (1 - u), 14)
            c.drawRect(P, paint(PAPER, a * u))
            c.drawRect(P, paint((160, 150, 130), 0.6 * a * u, stroke=4))
            draw_text(c, res, self.label, 0, P.top() + 116, self.size, "cond", INK, a * u, 0.05, "center")
            c.drawLine(P.left() + 40, P.top() + 150, P.right() - 40, P.top() + 150, paint(MUTE, 0.6 * a * u, stroke=4))
            yy = P.top() + 210
            j = 0
            while yy < P.bottom() - 40:
                ln = (P.width() - 80) * (0.5 + 0.45 * _hash(j * 5.7 + self.x))
                c.drawRect(skia.Rect.MakeLTRB(P.left() + 40, yy, P.left() + 40 + ln, yy + 22), paint((196, 190, 176), 0.9 * a * u))
                yy += 62; j += 1
            c.restore()


class EmptyBox(StrongBox):
    """A StrongBox that slides along keys and OPENS at open_t: the lid swings back and the box is EMPTY (a dark
    floor, nothing inside). EmptyBox(keys, t_in, open_t, w=600, h=420)"""

    def __init__(self, keys, t_in, open_t, **k):
        super().__init__(keys, t_in, **k)
        self.open_t = open_t

    def cues(self):
        return super().cues() + ([("slide", self.open_t, 0.3, {})] if self.sfx else [])

    def texts_for_check(self, res, t=0.0):
        return []

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.open_t, 0.5))
        if u < 0.999:
            c.saveLayerAlpha(None, int(255 * (1 - u)))
            super().draw(c, res, t)
            c.restore()
        if u <= 0.001:
            return
        a = self.fade(t) * ramp(t, self.t_in, 0.3) * u
        x, y = self.at(t)
        R = skia.Rect.MakeXYWH(x - self.w / 2, y - self.h / 2, self.w, self.h)
        drop(c, R, 0.5 * a, 50, 22)
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(150, 158, 156), (98, 106, 106)], None, a))
        I = R.makeInset(38, 38)
        c.drawRect(I, paint((34, 36, 38), a))                                   # empty inside
        c.drawRect(skia.Rect.MakeLTRB(I.left(), I.top(), I.right(), I.top() + 50), paint(SH, 0.6 * a, blur=12))
        p = paint(CREAM, 0.5 * a, stroke=6); p.setPathEffect(skia.DashPathEffect.Make([22, 16], 0))
        c.drawRect(I.makeInset(30, 30), p)
        L = skia.Rect.MakeLTRB(R.left() - 6, R.top() - self.h * 0.42 * u, R.right() + 6, R.top())  # the lid, swung back
        c.drawRect(L, _vgrad(L.left(), L.top(), L.right(), L.bottom(), [(190, 196, 194), (130, 138, 138)], None, a))
        c.drawRect(L, paint((70, 76, 76), 0.7 * a, stroke=6))


class HandLedger(Item):
    """An open ledger book seen from above (two ruled pages, a spine), its left page already filled with rows of
    handwriting-like ink strokes (texture, never words) and its right page written row by row from t_write over dur by
    a pen whose nib follows the ink. HandLedger(x, y, w, h, t_in, t_write, dur=2.4)"""
    z = 33

    def __init__(self, x, y, w, h, t_in, t_write, dur=2.4, t_out=None, z=None, sfx=True, rows=9):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_write, self.dur, self.rows = x, y, w, h, t_write, dur, rows
        self._paths = None

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def cues(self):
        return [("pencil", self.t_write, 0.35, {}), ("pencil", self.t_write + self.dur * 0.5, 0.3, {})] if self.sfx else []

    def _rowpath(self, x0, x1, yb, seed):
        p = skia.Path()
        x = x0
        k = 0
        while x < x1:
            wl = 60 + 120 * _hash(seed + k * 1.7)                 # one 'word' of strokes
            n = max(3, int(wl / 18))
            p.moveTo(x, yb)
            for j in range(1, n + 1):
                xx = x + wl * j / n
                yy = yb - (14 + 18 * _hash(seed + k * 3.1 + j * 0.7)) * (1 if j % 2 else -0.4)
                p.lineTo(xx, yy)
            x += wl + 34 + 20 * _hash(seed + k)
            k += 1
        return p

    def _build(self):
        L = -self.w / 2; Rr = self.w / 2
        top = -self.h / 2 + 140
        pitch = (self.h - 220) / self.rows
        left, right = [], []
        for i in range(self.rows):
            yb = top + i * pitch + pitch * 0.62
            left.append(self._rowpath(L + 90, -70 - 160 * _hash(i * 2.3), yb, i * 11.0))
            right.append(self._rowpath(70, Rr - 90 - 220 * _hash(i * 4.1 + 1), yb, i * 13.0 + 50))
        self._paths = (left, right, top, pitch)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        if self._paths is None:
            self._build()
        left, right, top, pitch = self._paths
        c.save(); c.translate(self.x, self.y); c.rotate(-1.5)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        drop(c, R, 0.5 * a, 50, 26)
        c.drawRect(R.makeOutset(16, 16), paint((92, 62, 44), a))                 # the cover's edge
        for side in (-1, 1):
            P = skia.Rect.MakeLTRB(0 if side > 0 else R.left(), R.top(), R.right() if side > 0 else 0, R.bottom())
            c.drawRect(P, paint((238, 232, 214), a))
        c.drawRect(skia.Rect.MakeLTRB(-30, R.top(), 30, R.bottom()), _vgrad(-30, 0, 30, 0, [(60, 50, 40, 0.0), (60, 50, 40, 0.35), (60, 50, 40, 0.0)], None, a))
        for i in range(self.rows + 1):
            yy = top + i * pitch
            c.drawLine(R.left() + 40, yy, R.right() - 40, yy, paint((150, 170, 186), 0.6 * a, stroke=3))
        for xx in (R.left() + 70, -200, 40, R.right() - 260):
            c.drawLine(xx, top, xx, top + self.rows * pitch, paint((170, 150, 150), 0.5 * a, stroke=3))
        ink = (40, 44, 70)
        for p in left:
            c.drawPath(p, paint(ink, 0.85 * a, stroke=6))
        u = ramp(t, self.t_write, self.dur) if t >= self.t_write else 0.0
        done = u * len(right)
        nib = None
        for i, p in enumerate(right):
            f = clamp(done - i)
            if f <= 0:
                break
            pp = partial_path(p, f)
            c.drawPath(pp, paint(ink, 0.9 * a, stroke=6))
            if f < 1:
                m = skia.PathMeasure(pp, False)
                L_ = 0.0; last = None
                while True:
                    L_ = m.getLength()
                    if L_ > 0:
                        last = m.getPosTan(L_)
                    if not m.nextContour():
                        break
                if last:
                    nib = (last[0].x(), last[0].y())
        if nib is None and u > 0 and u < 1:
            nib = (70, top + pitch * 0.62)
        if nib is None:
            nib = (self.w * 0.33, top + pitch * (self.rows + 0.2)) if u >= 1 else (self.w * 0.30, top + pitch * 1.2)
        nx, ny = nib
        c.save(); c.translate(nx, ny); c.rotate(-35)                              # the pen (a fountain pen from above)
        c.drawRoundRect(skia.Rect.MakeXYWH(30, -30 + 26, 460, 60), 30, 30, paint(SH, 0.35 * a, blur=12))
        c.drawRoundRect(skia.Rect.MakeXYWH(70, -26, 420, 52), 26, 26, _vgrad(0, -26, 0, 26, [(70, 74, 80), (20, 22, 26)], None, a))
        c.drawRect(skia.Rect.MakeXYWH(150, -27, 26, 54), paint(BRASS, a))
        nibp = skia.Path(); nibp.moveTo(0, 0); nibp.lineTo(76, -18); nibp.lineTo(76, 18); nibp.close()
        c.drawPath(nibp, paint((196, 170, 110), a))
        c.restore()
        c.restore()


class HatchBay(Item):
    """A bay painted on the roof (cream lines), diagonally hatched, with a stencilled word in a dark box in its middle
    (NO PARKING); it is painted on at t_in (a wipe from the left). HatchBay(x, y, w, h, t_in, label='NO PARKING')"""
    z = 24

    def __init__(self, x, y, w, h, t_in, label="", size=110, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.label, self.size = x, y, w, h, label, size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def cues(self):
        return [("pencil", self.t_in, 0.35, {})] if self.sfx else []

    def texts_for_check(self, res, t=None):
        return [(self.label, self.size, "sten", (self.x, self.y + self.size * 0.36))] if self.label else []

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, 0.6)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(R.left() - 40, R.top() - 40, R.left() - 40 + (R.width() + 80) * u, R.bottom() + 40))
        pc = (236, 230, 210)
        c.drawRect(R, paint(pc, 0.92 * a, stroke=18))
        c.save(); c.clipRect(R.makeInset(9, 9))
        k = -R.height()
        while k < R.width():
            c.drawLine(R.left() + k, R.bottom(), R.left() + k + R.height(), R.top(), paint(pc, 0.30 * a, stroke=16))
            k += 120
        c.restore()
        if self.label:
            tw = kit.text_width(res, self.label, self.size, "sten", 0.06)
            B = skia.Rect.MakeXYWH(self.x - tw / 2 - 50, self.y - self.size * 0.62, tw + 100, self.size * 1.25)
            c.drawRect(B, paint((92, 88, 82), 0.96 * a))
            draw_text(c, res, self.label, self.x, self.y + self.size * 0.36, self.size, "sten", pc, a, 0.06, "center")
        c.restore()


class TicketSlip(Item):
    """A small paper slip (a generic fine ticket, ILLUSTRATION: a word and grey rows, nothing else) that drops onto a
    spot at t_in (falls in from above: scale 1.4 -> 1, turning) and stays. TicketSlip(x, y, t_in, text='FINE')"""
    z = 48

    def __init__(self, x, y, t_in, text="FINE", w=360, h=250, rot=8.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.text, self.w, self.h, self.rot = x, y, text, w, h, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w * 1.5, self.y - self.h * 2, self.w * 3, self.h * 3)

    def cues(self):
        return [("drop", self.t_in + 0.35, 0.3, {})] if self.sfx else []

    def texts_for_check(self, res, t=None):
        return [(self.text, 96, "sten", (self.x, self.y - self.h / 2 + 100))]

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.45)); a = self.fade(t) * ramp(t, self.t_in, 0.15)
        if a <= 0:
            return
        s = 1.4 - 0.4 * u
        c.save(); c.translate(self.x, self.y - 140 * (1 - u)); c.rotate(self.rot + 25 * (1 - u)); c.scale(s, s)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        drop(c, R, 0.45 * a, 16 + 60 * (1 - u), 10)
        c.drawRect(R, paint((244, 238, 214), a))
        c.drawRect(R.makeInset(12, 12), paint((170, 150, 120), 0.7 * a, stroke=4))
        draw_text(c, res, self.text, 0, -self.h / 2 + 100, 96, "sten", INK, a, 0.06, "center")
        for j in range(2):
            yy = -self.h / 2 + 150 + j * 40
            c.drawRect(skia.Rect.MakeLTRB(-self.w / 2 + 40, yy, self.w / 2 - 40 - 60 * j, yy + 14), paint((196, 190, 176), a))
        c.restore()


class CourtCard(Item):
    """A plain card for a dated court outcome (CARE: sober, ink and grey only, no imagery, no sound): its place is a
    faint dashed outline from t_in; at t_print the card is there (a plain fade, no movement) with its date and rows.
    CourtCard(x, y, w, h, t_in, t_print, date, rows)"""
    z = 36

    def __init__(self, x, y, w, h, t_in, t_print, date, rows, size=84, dsize=112, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_print, self.date, self.rows = x, y, w, h, t_print, date, [r_ for r_ in rows if r_]
        self.size, self.dsize = size, dsize

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def _lay(self, res):
        L = self.x - self.w / 2 + 70
        out = [(self.date, self.dsize, "cond", L, self.y - self.h / 2 + 70 + self.dsize * 0.64)]
        yb = out[0][4] + 70
        for r_ in self.rows:
            yb += self.size * 1.30
            sz = min(self.size, kit.fit(res, r_, self.w - 140, "cond", 0.03))
            out.append((r_, sz, "cond", L, yb))
        return out

    def texts_for_check(self, res, t=None):
        if t is not None and t < self.t_print + 0.3:
            return []
        return [(s, sz, f, (L + kit.text_width(res, s, sz, f, 0.03) / 2, yb)) for (s, sz, f, L, yb) in self._lay(res)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        u = ramp(t, self.t_print, 0.5) if t >= self.t_print else 0.0
        if u < 1:
            p = paint(CREAM, 0.45 * a * (1 - u), stroke=6); p.setPathEffect(skia.DashPathEffect.Make([24, 18], 0))
            c.drawRect(R, p)
        if u > 0:
            drop(c, R, 0.40 * a * u, 30, 18)
            c.drawRect(R, paint((238, 234, 222), a * u))
            c.drawRect(R.makeInset(14, 14), paint((168, 160, 144), 0.6 * a * u, stroke=3))
            lay = self._lay(res)
            for k, (s, sz, f, L, yb) in enumerate(lay):
                draw_text(c, res, s, L, yb, sz, f, INK if k else (60, 56, 50), a * u, 0.03, "left")
            yl = lay[0][4] + 34
            c.drawLine(R.left() + 70, yl, R.right() - 70, yl, paint((150, 140, 124), 0.7 * a * u, stroke=3))


class FileGrid(Item):
    """n case files (manila folders from above, a tab each) in a grid (x, y = top-left), laid out as pale outlines
    from t_in and turning to manila one by one between t0 and t1 (a picture: the figure lands separately).
    FileGrid(x, y, n, cols, t_in, t0, t1, w=150, h=110, gap=24)"""
    z = 32

    def __init__(self, x, y, n, cols, t_in, t0, t1, w=150, h=110, gap=24, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cols, self.t0, self.t1, self.w, self.h, self.gap = x, y, n, cols, t0, t1, w, h, gap

    def size(self):
        rows = math.ceil(self.n / self.cols)
        return self.cols * (self.w + self.gap) - self.gap, rows * (self.h + self.gap + 20) - self.gap

    def bounds(self, res):
        w, h = self.size()
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 200, w + 400, h + 400)

    def cues(self):
        return [("tick", self.t0, 0.25, {"dur": max(0.2, self.t1 - self.t0)})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = 0
        if t >= self.t0:
            k = self.n * ease_out_cubic(ramp(t, self.t0, max(0.01, self.t1 - self.t0)))
        for i in range(self.n):
            col, row = i % self.cols, i // self.cols
            x = self.x + col * (self.w + self.gap)
            y = self.y + row * (self.h + self.gap + 20) + 20
            R = skia.Rect.MakeXYWH(x, y, self.w, self.h)
            T = skia.Rect.MakeXYWH(x + 12, y - 20, self.w * 0.42, 24)
            v = clamp(k - i)
            if v < 1:
                p = paint(CREAM, 0.55 * a * (1 - v), stroke=5); p.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
                c.drawRect(R, p)
            if v > 0:
                drop(c, R, 0.35 * a * v, 12, 8)
                c.drawRect(T, paint(MANILA_SH, a * v))
                c.drawRect(R, paint(MANILA, a * v))
                c.drawRect(R, paint((150, 128, 84), 0.6 * a * v, stroke=3))
                c.drawRect(skia.Rect.MakeLTRB(x + 18, y + 30, x + self.w - 40, y + 44), paint(MANILA_SH, a * v))


class FlipCalendar(Item):
    """A desk calendar block seen from above (two rings, a thick stack of pages) showing a big year; at each flip
    time the top page lifts over the rings (it shrinks upward and fades) to show the next. FlipCalendar(x, y, w, h,
    t_in, years=[(t, 'label')])"""
    z = 36

    def __init__(self, x, y, w, h, t_in, years, t_out=None, z=None, sfx=True, size=230, flip_dur=0.55):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.years, self.size, self.flip_dur = x, y, w, h, sorted(years), size, flip_dur

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def cues(self):
        return [("slide", t_, 0.3, {}) for (t_, _l) in self.years[1:]] if self.sfx else []

    def _cur(self, t):
        k = 0
        for j, (t_, _l) in enumerate(self.years):
            if t >= t_:
                k = j
        return k

    def texts_for_check(self, res, t=None):
        k = self._cur(t if t is not None else 0.0)
        return [(self.years[k][1], self.size, "sten", (self.x, self.y + 60))]

    def _page(self, c, res, R, label, a):
        c.drawRect(R, paint((242, 238, 226), a))
        c.drawRect(R, paint((160, 150, 130), 0.6 * a, stroke=4))
        c.drawRect(skia.Rect.MakeLTRB(R.left(), R.top(), R.right(), R.top() + 70), paint((70, 70, 72), 0.85 * a))
        draw_text(c, res, label, R.centerX(), R.top() + 70 + (R.height() - 70) * 0.5 + self.size * 0.36, self.size, "sten", INK, a, 0.02, "center")

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        for j in range(6, 0, -1):                                              # the stack's edges
            c.drawRect(R.makeOffset(j * 7, j * 9), paint((200, 194, 180), a))
            c.drawRect(R.makeOffset(j * 7, j * 9), paint((150, 140, 124), 0.5 * a, stroke=2))
        drop(c, R.makeOffset(42, 54), 0.4 * a, 40, 20)
        k = self._cur(t)
        self._page(c, res, R, self.years[k][1], a)
        if k > 0:
            u = ease_in_out(ramp(t, self.years[k][0], self.flip_dur))
            if u < 1:
                top = skia.Rect.MakeLTRB(R.left(), R.top() - (R.height() * 0.35) * u, R.right(), R.top() + R.height() * (1 - u) * (1 - 0.35 * u))
                c.save(); c.clipRect(top.makeOutset(4, 4))
                c.saveLayerAlpha(None, int(255 * (1 - u)))
                c.translate(0, -R.height() * 0.35 * u)
                c.scale(1, 1 - u * 0.999)
                self._page(c, res, R, self.years[k - 1][1], 1.0)
                c.restore(); c.restore()
        for dx in (-self.w * 0.28, self.w * 0.28):                             # the rings
            c.drawRoundRect(skia.Rect.MakeXYWH(self.x + dx - 22, R.top() - 40, 44, 90), 20, 20, paint((190, 194, 196), a))
            c.drawRoundRect(skia.Rect.MakeXYWH(self.x + dx - 22, R.top() - 40, 44, 90), 20, 20, paint((90, 94, 96), a, stroke=5))


class ValveWheel(Item):
    """A valve handwheel on a pipe, seen from above (a rim, five spokes, a hub); from t_spin it turns fast (and
    keeps turning). ValveWheel(x, y, r, t_in, t_spin, speed=900)"""
    z = 40

    def __init__(self, x, y, r, t_in, t_spin, speed=900.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.t_spin, self.speed = x, y, r, t_spin, speed

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r - 200, self.y - self.r - 200, 2 * self.r + 400, 2 * self.r + 400)

    def cues(self):
        return [("slide", self.t_spin, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        ang = 0.0
        if t > self.t_spin:
            dt = t - self.t_spin
            ang = self.speed * (dt * dt / 0.8 if dt < 0.4 else dt - 0.2)
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + 30 * SH_DX, y + 30 * SH_DY, r, paint(SH, 0.45 * a, stroke=r * 0.16, blur=10))
        c.save(); c.translate(x, y); c.rotate(ang)
        rim = paint((200, 40, 40), a, stroke=r * 0.16)
        rim.setColor(skia.Color(178, 184, 186, int(255 * a)))
        c.drawCircle(0, 0, r, rim)
        c.drawCircle(0, 0, r, paint((90, 96, 98), a, stroke=4))
        for k in range(5):
            th = k * 2 * math.pi / 5
            c.drawLine(0, 0, math.cos(th) * r * 0.95, math.sin(th) * r * 0.95, paint((150, 156, 158), a, stroke=r * 0.09))
        c.drawCircle(0, 0, r * 0.22, _vgrad(-r * 0.2, -r * 0.2, r * 0.2, r * 0.2, [(220, 224, 224), (120, 126, 128)], None, a))
        c.drawCircle(r * 0.7, 0, r * 0.07, paint(ACCENT_LT, a))                  # a mark on the rim (shows the turning)
        c.restore()


# =====================================================================================================================
# ============ Added in stage 4 (chapter VI and the finale): valves, a terminal, slips, DvP, demat, caps, traces =======
# =====================================================================================================================
def type_fade(it, t_fade, dur=0.5):
    """(stage 4) the finale's lift-off: the type an item draws itself (through draw_text) fades from t_fade over dur;
    the drawing stays. Before t_fade the item draws exactly as before (the factor is 1.0)."""
    orig = it.draw

    def draw(c, res, t, _o=orig):
        f = 1.0 - ramp(t, t_fade, dur)
        if f >= 1.0:
            return _o(c, res, t)
        _TYPE_A[0] = f
        try:
            return _o(c, res, t)
        finally:
            _TYPE_A[0] = 1.0
    it.draw = draw
    it.type_out = t_fade


class TurnValve(Item):
    """A valve fitted on a pipe (a steel body across it and a handwheel on top), seen from above. It is fitted at t_in
    (drops in: settles from a little larger, a soft shadow lands). turns = [(t, degrees, dur)]: the wheel turns by that
    much (eased); shut_t: the gate inside closes (a dark bar across the bore, the body's mark goes grey), open_t: it
    opens again (the mark turns blue). TurnValve(x, y, r, t_in, turns=(), shut_t=None, open_t=None, vertical=False)"""
    z = 41

    def __init__(self, x, y, r, t_in, turns=(), shut_t=None, open_t=None, vertical=False, bore=70, t_out=None, z=None,
                 sfx=True, start_shut=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.turns, self.shut_t, self.open_t = x, y, r, list(turns), shut_t, open_t
        self.vertical, self.bore, self.start_shut = vertical, bore, start_shut

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r - 260, self.y - self.r - 260, 2 * self.r + 520, 2 * self.r + 520)

    def cues(self):
        if not self.sfx:
            return []
        out = [("valvefit", self.t_in, 0.3, {})] if self.t_in > 0.5 else []
        out += [("valve", t, 0.35, {"dur": d}) for (t, _deg, d) in self.turns]
        return out

    def is_shut(self, t):
        s = 1.0 if self.start_shut else 0.0
        if self.shut_t is not None:
            s = max(s, ramp(t, self.shut_t, 0.35))
        if self.open_t is not None:
            s = s * (1 - ramp(t, self.open_t, 0.35))
        return s

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        k = 1.0 + 0.25 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.35)))
        ang = sum(deg * ease_in_out(ramp(t, t0, d)) for (t0, deg, d) in self.turns)
        x, y, r = self.x, self.y, self.r * k
        c.save(); c.translate(x, y)
        if self.vertical:
            c.rotate(90)
        # the valve body across the pipe
        B = skia.Rect.MakeXYWH(-r * 0.62, -self.bore / 2 - 46, r * 1.24, self.bore + 92)
        drop(c, B, 0.45 * a, 22, 10, rr=18)
        c.drawRoundRect(B, 18, 18, _vgrad(B.left(), B.top(), B.right(), B.bottom(), [(176, 182, 182), (112, 118, 120)], None, a))
        c.drawRoundRect(B, 18, 18, paint((70, 74, 76), a, stroke=6))
        sv = self.is_shut(t)
        G = skia.Rect.MakeXYWH(-r * 0.62 - 24, -self.bore / 2 - 4, 48, self.bore + 8)
        c.drawRect(G, paint(_mix(ACCENT, (54, 56, 58), sv), a))                 # the gate mark: blue open, dark shut
        c.restore()
        # the handwheel (top view: a rim, five spokes, a hub), turning
        c.drawCircle(x + 30 * SH_DX, y + 30 * SH_DY, r, paint(SH, 0.45 * a, stroke=r * 0.16, blur=10))
        c.save(); c.translate(x, y); c.rotate(ang)
        c.drawCircle(0, 0, r, paint((178, 184, 186), a, stroke=r * 0.16))
        c.drawCircle(0, 0, r, paint((90, 96, 98), a, stroke=4))
        for j in range(5):
            th = j * 2 * math.pi / 5
            c.drawLine(0, 0, math.cos(th) * r * 0.95, math.sin(th) * r * 0.95, paint((150, 156, 158), a, stroke=r * 0.09))
        c.drawCircle(0, 0, r * 0.22, _vgrad(-r * 0.2, -r * 0.2, r * 0.2, r * 0.2, [(220, 224, 224), (120, 126, 128)], None, a))
        c.drawCircle(r * 0.7, 0, r * 0.07, paint(ACCENT_LT, a))
        c.restore()


class Terminal(Item):
    """A small steel terminal / meter seen from above: a grey case with a dark screen whose rows of short light dashes
    come on one by one from t_on (no words, no figures: a display, not data) and a cursor that blinks. label: a small
    stencil on the case. Terminal(x, y, w, h, t_in, t_on, rows=5, label='')"""
    z = 36

    def __init__(self, x, y, w, h, t_in, t_on, rows=5, label="", dur=1.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_on, self.rows, self.label, self.dur = x, y, w, h, t_on, rows, label, dur

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def cues(self):
        return [("relay", self.t_on, 0.3, {})] if self.sfx and self.t_on is not None else []

    def texts_for_check(self, res, t=None):
        if not self.label:
            return []
        return [(self.label, self.h * 0.10, "sten", (self.x, self.y + self.h / 2 - self.h * 0.06))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.5 * a, 40, 20, rr=26)
        c.drawRoundRect(R, 26, 26, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(170, 176, 176), (108, 114, 116)], None, a))
        c.drawRoundRect(R, 26, 26, paint((70, 74, 76), a, stroke=6))
        foot = self.h * 0.22 if self.label else self.h * 0.10
        S_ = skia.Rect.MakeLTRB(R.left() + self.w * 0.08, R.top() + self.h * 0.10, R.right() - self.w * 0.08, R.bottom() - foot)
        c.drawRoundRect(S_, 14, 14, paint((16, 26, 30), a))
        on = ramp(t, self.t_on, 0.25) if self.t_on is not None else 0.0
        if on > 0:
            c.drawRoundRect(S_, 14, 14, paint((24, 70, 86), 0.55 * a * on, blur=0))
            u = ramp(t, self.t_on, self.dur)
            pitch = S_.height() / (self.rows + 0.6)
            nrow = u * self.rows
            for i in range(self.rows):
                f = clamp(nrow - i)
                if f <= 0:
                    break
                yy = S_.top() + pitch * (i + 0.8)
                x0 = S_.left() + self.w * 0.06
                xx = x0
                j = 0
                while xx < S_.right() - self.w * 0.10 and j < 9:
                    wl = S_.width() * (0.06 + 0.10 * _hash(i * 7.3 + j * 1.9))
                    if (xx - x0) / max(1.0, S_.width()) > f:
                        break
                    c.drawLine(xx, yy, min(xx + wl, S_.right() - self.w * 0.06), yy, paint(ACCENT_LT, 0.85 * a * on,
                                                                                          stroke=pitch * 0.30))
                    xx += wl + S_.width() * 0.035
                    j += 1
            if u >= 1 and int(t * 2.2) % 2 == 0:
                yy = S_.top() + pitch * (self.rows - 0.2)
                c.drawRect(skia.Rect.MakeXYWH(S_.left() + self.w * 0.06, yy - pitch * 0.2, pitch * 0.5, pitch * 0.4),
                           paint(ACCENT_LT, 0.9 * a))
        if self.label:
            sz = min(self.h * 0.10, kit.fit(res, self.label, self.w * 0.8, "sten", 0.06))
            draw_text(c, res, self.label, self.x, R.bottom() - foot * 0.32, sz, "sten", (226, 230, 226), 0.9 * a, 0.06, "center")


class SlideSlip(Item):
    """A small generic paper slip (a header word and grey rows: an ILLUSTRATION, no bank, no number) that moves along
    keys [(t, x, y)] (eased), turned rot degrees. SlideSlip(keys, t_in, text, w=420, h=260, rot=-3)"""
    z = 46

    def __init__(self, keys, t_in, text, w=420, h=260, rot=-3.0, size=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.keys, self.text, self.w, self.h, self.rot = sorted(keys), text, w, h, rot
        self.size = size or h * 0.22

    def at(self, t):
        k = self.keys
        if t <= k[0][0]:
            return k[0][1:]
        for (t0, x0, y0), (t1, x1, y1) in zip(k, k[1:]):
            if t <= t1:
                u = ease_in_out((t - t0) / max(1e-6, t1 - t0))
                return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        return k[-1][1:]

    def bounds(self, res):
        xs = [k[1] for k in self.keys]; ys = [k[2] for k in self.keys]
        return skia.Rect.MakeLTRB(min(xs) - self.w, min(ys) - self.h, max(xs) + self.w, max(ys) + self.h)

    def cues(self):
        return [("paper", k[0], 0.3, {}) for k in self.keys[1:]] if self.sfx else []

    def texts_for_check(self, res, t=0.0):
        x, y = self.at(t or 0.0)
        return [(self.text, self.size, "cond", (x, y - self.h / 2 + self.size * 1.15))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        x, y = self.at(t)
        c.save(); c.translate(x, y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        drop(c, R, 0.45 * a, 26, 14)
        c.drawRect(R, paint(PAPER, a))
        c.drawRect(R, paint((150, 140, 120), 0.8 * a, stroke=4))
        draw_text(c, res, self.text, 0, -self.h / 2 + self.size * 1.15, self.size, "cond", INK, a, 0.05, "center")
        for i in range(3):
            yy = -self.h / 2 + self.size * 1.6 + (i + 0.7) * (self.h - self.size * 1.9) / 3.4
            c.drawLine(-self.w * 0.38, yy, self.w * (0.38 - 0.12 * (i == 2)), yy, paint((176, 170, 156), a, stroke=10))
        c.restore()


class CoupledValve(Item):
    """DvP as plumbing: two parallel open pipes, the upper carrying a small steel box of securities (right -> left), the
    lower carrying water = money (left -> right), each shut by a gate; ONE handwheel between them is coupled to both
    gates by a bar. At t_turn the wheel turns, both gates lift together, and the box and the water pass at the same
    moment (neither can go without the other). CoupledValve(x, y, w, t_in, t_turn, gap=300, box_label='')"""
    z = 36

    def __init__(self, x, y, w, t_in, t_turn, gap=300, pipe=96, box_label="", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.t_turn, self.gap, self.pipe, self.box_label = x, y, w, t_turn, gap, pipe, box_label

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - self.gap - 400, self.w + 600, 2 * self.gap + 800)

    def cues(self):
        return [("valve", self.t_turn, 0.4, {"dur": 0.6}), ("slide", self.t_turn + 0.45, 0.3, {})] if self.sfx else []

    def texts_for_check(self, res, t=None):
        return [(self.box_label, 60, "sten", (self.x, self.y))] if False else []

    def _pipe(self, c, x0, x1, y, a):
        hw = self.pipe / 2
        O = skia.Rect.MakeLTRB(x0, y - hw - 22, x1, y + hw + 22)
        drop(c, O, 0.4 * a, 30, 14)
        c.drawRect(O, _vgrad(0, O.top(), 0, O.bottom(), [(196, 200, 200), (150, 156, 158), (110, 114, 116)], None, a))
        I = skia.Rect.MakeLTRB(x0 + 18, y - hw, x1 - 18, y + hw)
        c.drawRect(I, paint((44, 46, 48), a))
        return I

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, g = self.x, self.y, self.w, self.gap
        yt, yb = y - g / 2, y + g / 2
        x0, x1 = x - w / 2, x + w / 2
        It = self._pipe(c, x0, x1, yt, a)
        Ib = self._pipe(c, x0, x1, yb, a)
        u = ease_in_out(ramp(t, self.t_turn, 0.6))                       # the wheel turns, the gates lift
        m = ease_in_out(ramp(t, self.t_turn + 0.45, 1.3))                # then both pass, together
        # the money: water waits up to the gate on the left half, then runs on to the right end
        gx = x
        wx1 = gx - 30 + (Ib.right() - (gx - 30)) * m
        draw_water(c, skia.Rect.MakeLTRB(Ib.left(), Ib.top(), wx1, Ib.bottom()), t, a, 300.0, (220.0 * (0.25 + m), 0.0))
        # the securities: a small steel box waits right of the gate, then slides on to the left end
        bw, bh = self.pipe * 2.0, self.pipe * 1.5
        bx = (gx + 40 + bw / 2) + ((It.left() + bw / 2 + 20) - (gx + 40 + bw / 2)) * m
        Rb = skia.Rect.MakeXYWH(bx - bw / 2, yt - bh / 2, bw, bh)
        drop(c, Rb, 0.5 * a, 22, 10)
        c.drawRect(Rb, _vgrad(Rb.left(), Rb.top(), Rb.right(), Rb.bottom(), [(160, 168, 166), (98, 106, 106)], None, a))
        c.drawRect(Rb.makeInset(16, 16), paint((70, 76, 76), 0.7 * a, stroke=5))
        c.drawRoundRect(skia.Rect.MakeXYWH(bx - 20, Rb.bottom() - 6, 40, 34), 8, 8, paint(BRASS, a))
        # the gates (plates across each bore), lifting together
        for I in (It, Ib):
            gh = I.height() + 30
            G = skia.Rect.MakeXYWH(gx - 22, I.top() - 15 - gh * 0.9 * u, 44, gh)
            c.drawRect(G, paint((92, 98, 100), a))
            c.drawRect(G, paint((60, 64, 66), a, stroke=5))
        # the coupling bar and the one wheel between the pipes
        lift = 26 * u
        c.drawLine(gx, yt + self.pipe / 2 + 20 - lift, gx, yb - self.pipe / 2 - 20 - lift, paint((120, 126, 128), a, stroke=26))
        c.drawLine(gx, yt + self.pipe / 2 + 20 - lift, gx, yb - self.pipe / 2 - 20 - lift, paint(_mix((150, 156, 158), ACCENT, u), a, stroke=10))
        r = g * 0.30
        c.drawCircle(gx + 24 * SH_DX, y + 24 * SH_DY, r, paint(SH, 0.45 * a, stroke=r * 0.16, blur=10))
        c.save(); c.translate(gx, y); c.rotate(220 * u)
        c.drawCircle(0, 0, r, paint((178, 184, 186), a, stroke=r * 0.16))
        c.drawCircle(0, 0, r, paint((90, 96, 98), a, stroke=4))
        for j in range(5):
            th = j * 2 * math.pi / 5
            c.drawLine(0, 0, math.cos(th) * r * 0.95, math.sin(th) * r * 0.95, paint((150, 156, 158), a, stroke=r * 0.09))
        c.drawCircle(0, 0, r * 0.24, _vgrad(-r * 0.2, -r * 0.2, r * 0.2, r * 0.2, [(220, 224, 224), (120, 126, 128)], None, a))
        c.drawCircle(r * 0.7, 0, r * 0.08, paint(ACCENT_LT, a))
        c.restore()


class DematTank(Item):
    """A depository as a closed square tank seen from above with a slot: n paper certificates (manila slips) drop in
    one after another from t_drop and dissolve into its water (paper becomes a book entry: demat). DematTank(x, y, s,
    t_in, t_drop, n=4)"""
    z = 34

    def __init__(self, x, y, s, t_in, t_drop, n=4, pitch=0.28, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.t_drop, self.n, self.pitch = x, y, s, t_drop, n, pitch

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s - 300, self.y - self.s - 600, 2 * self.s + 600, 2 * self.s + 900)

    def cues(self):
        return [("drip", self.t_drop + k * self.pitch + 0.3, 0.2, {}) for k in range(min(2, self.n))] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        s = self.s
        O = skia.Rect.MakeXYWH(self.x - s / 2, self.y - s / 2, s, s)
        drop(c, O, 0.5 * a, 30, 16)
        c.drawRect(O, paint((176, 170, 158), a))
        I = O.makeInset(s * 0.11, s * 0.11)
        draw_water(c, I, t, a, 220.0, (8.0, 5.0))
        for k in range(self.n):
            t0 = self.t_drop + k * self.pitch
            u = ramp(t, t0, 0.35)
            if u <= 0:
                continue
            v = ramp(t, t0 + 0.35, 0.45)                                # dissolving
            if v >= 1:
                rr = 1.0 - ramp(t, t0 + 0.8, 0.6)
                if rr > 0:
                    c.drawCircle(self.x + (k - (self.n - 1) / 2) * s * 0.16, self.y, s * 0.12 * (1.6 - rr),
                                 paint((230, 250, 255), 0.5 * a * rr, stroke=8))
                continue
            sx = self.x + (k - (self.n - 1) / 2) * s * 0.16
            sy = (self.y - s * 1.05) + (s * 1.05) * ease_in_out(u)
            sw, sh = s * 0.42, s * 0.28
            R = skia.Rect.MakeXYWH(sx - sw / 2, sy - sh / 2, sw, sh)
            c.save(); c.rotate(-6 + 4 * k, sx, sy)
            c.drawRect(R, paint(MANILA, a * (1 - v)))
            c.drawRect(R, paint(MANILA_SH, a * (1 - v), stroke=4))
            for j in range(2):
                yy = R.top() + sh * (0.38 + 0.3 * j)
                c.drawLine(R.left() + sw * 0.14, yy, R.right() - sw * 0.14, yy, paint((170, 150, 110), a * (1 - v), stroke=8))
            c.restore()
        c.drawRect(O, paint((255, 246, 226), 0.35 * a, stroke=6))


class EndCap(Item):
    """A pipe branch's open end (a flange and the bore, water inside) on which a cap is screwed ON at t_cap: it slides in
    from the right, turning, and seats (the reverse of Stub's unscrewing). EndCap(x, y, r, t_in, t_cap)"""
    z = 34

    def __init__(self, x, y, r, t_in, t_cap, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.t_cap = x, y, r, t_cap

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 4, self.y - self.r * 3, self.r * 8, self.r * 6)

    def cues(self):
        return [("capon", self.t_cap, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + 40 * SH_DX, y + 40 * SH_DY, r * 1.40, paint(SH, 0.4 * a, blur=20))
        c.drawCircle(x, y, r * 1.40, paint((120, 118, 112), a))
        for k in range(6):
            ang = k * math.pi / 3
            c.drawCircle(x + math.cos(ang) * r * 1.18, y + math.sin(ang) * r * 1.18, r * 0.07, paint((70, 68, 64), a))
        c.drawCircle(x, y, r * 1.04, _vgrad(x - r, y - r, x + r, y + r, [(220, 222, 220), (150, 154, 156)], None, a))
        u = 1.0 - ease_in_out(ramp(t, self.t_cap, 0.8))                 # 1 = cap away, 0 = seated
        if u > 0.02:
            pth = skia.Path(); pth.addCircle(x, y, r * 0.86)
            draw_water(c, pth, t, a, 300.0, (40.0, 30.0))
        if t >= self.t_cap - 0.05:
            cx_, cy_ = x + u * r * 2.6, y - u * r * 0.4
            ca = a * ramp(t, self.t_cap - 0.05, 0.15)
            c.save(); c.translate(cx_, cy_); c.rotate(u * 200)
            c.drawCircle(18, 26, r * 0.98, paint(SH, 0.35 * ca * (0.4 + u), blur=12))
            c.drawCircle(0, 0, r * 0.98, _vgrad(-r, -r, r, r, [(206, 210, 210), (126, 132, 134)], None, ca))
            hexp = skia.Path()
            for k in range(6):
                ang = k * math.pi / 3 + math.pi / 6
                (hexp.moveTo if k == 0 else hexp.lineTo)(math.cos(ang) * r * 0.80, math.sin(ang) * r * 0.80)
            hexp.close()
            c.drawPath(hexp, paint((170, 174, 174), ca))
            c.drawPath(hexp, paint((90, 94, 96), ca, stroke=6))
            c.restore()


class TracePath(Item):
    """A dashed blue trace that draws along a polyline (pts[0] -> pts[-1]) over dur from t_in, with an arrowhead at its
    front: 'follow it back to where it comes from'. TracePath(pts, t_in, dur=1.0, width=14)"""
    z = 62

    def __init__(self, pts, t_in, dur=1.0, width=14, head=70, rgb=ACCENT_LT, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.dur, self.wd, self.head, self.rgb = pts, dur, width, head, rgb
        p = skia.Path(); p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        self.path = p
        xs, ys = [q[0] for q in pts], [q[1] for q in pts]
        self.R = skia.Rect.MakeLTRB(min(xs) - 200, min(ys) - 200, max(xs) + 200, max(ys) + 200)

    def bounds(self, res):
        return self.R

    def cues(self):
        return [("pencil", self.t_in, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        pp = partial_path(self.path, u)
        p = paint(self.rgb, a, stroke=self.wd); p.setPathEffect(skia.DashPathEffect.Make([46, 30], 0))
        c.drawPath(pp, p)
        m = skia.PathMeasure(pp, False)
        last = None
        while True:
            L_ = m.getLength()
            if L_ > 1:
                last = m.getPosTan(L_)
            if not m.nextContour():
                break
        if last:
            (pos, tan) = last
            th = math.atan2(tan.y(), tan.x()); h = self.head
            ex, ey = pos.x(), pos.y()
            q = skia.Path()
            q.moveTo(ex + math.cos(th) * h * 0.5, ey + math.sin(th) * h * 0.5)
            q.lineTo(ex + math.cos(th + 2.5) * h, ey + math.sin(th + 2.5) * h)
            q.lineTo(ex + math.cos(th - 2.5) * h, ey + math.sin(th - 2.5) * h)
            q.close()
            c.drawPath(q, paint(self.rgb, a))


class LiftSlip(Item):
    """A receipt slip (generic, ILLUSTRATION: a header word and grey rows) lying over a spot; at t_lift it slides up and
    aside to show what was behind it: a small steel box (backed=True) or an empty dashed patch of roof (backed=False).
    LiftSlip(x, y, w, h, t_in, t_lift, backed=True, text='RECEIPT')"""
    z = 40

    def __init__(self, x, y, w, h, t_in, t_lift, backed=True, text="RECEIPT", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_lift, self.backed, self.text = x, y, w, h, t_lift, backed, text

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 2, 2 * self.w, 3.5 * self.h)

    def cues(self):
        return [("paper", self.t_lift, 0.3, {})] if self.sfx else []

    def texts_for_check(self, res, t=0.0):
        u = ease_in_out(ramp(t or 0.0, self.t_lift, 0.6))
        return [(self.text, 74, "cond", (self.x + self.w * 0.35 * u, self.y - self.h * 0.95 * u - self.h * 0.26))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        B = skia.Rect.MakeXYWH(x - w * 0.36, y - h * 0.34, w * 0.72, h * 0.68)
        if self.backed:
            drop(c, B, 0.5 * a, 22, 10)
            c.drawRect(B, _vgrad(B.left(), B.top(), B.right(), B.bottom(), [(160, 168, 166), (98, 106, 106)], None, a))
            c.drawRect(B.makeInset(16, 16), paint((70, 76, 76), 0.7 * a, stroke=5))
            c.drawRoundRect(skia.Rect.MakeXYWH(x - 24, B.bottom() - 8, 48, 40), 8, 8, paint(BRASS, a))
        else:
            p = paint(CREAM, 0.55 * a, stroke=7); p.setPathEffect(skia.DashPathEffect.Make([26, 18], 0))
            c.drawRect(B, p)
        u = ease_in_out(ramp(t, self.t_lift, 0.6))
        sx, sy = x + w * 0.35 * u, y - h * 0.95 * u
        c.save(); c.translate(sx, sy); c.rotate(-2.0 + 5.0 * u)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        drop(c, R, (0.45 + 0.2 * u) * a, 26 + 30 * u, 14 + 10 * u)
        c.drawRect(R, paint(PAPER, a))
        c.drawRect(R, paint((150, 140, 120), 0.8 * a, stroke=4))
        draw_text(c, res, self.text, 0, -h * 0.26, 74, "cond", INK, a, 0.05, "center")
        for i in range(3):
            yy = -h * 0.02 + i * h * 0.15
            c.drawLine(-w * 0.36, yy, w * (0.36 - 0.14 * (i == 2)), yy, paint((176, 170, 156), a, stroke=10))
        c.restore()


class NarrowFlow(Item):
    """An open steel channel from x0 to x1 at y whose WATER WIDTH follows keys [(t, width)] (eased): the flow narrows
    but need not stop (risk reduced, not removed). NarrowFlow(x0, x1, y, inner, t_in, keys)"""
    z = 28

    def __init__(self, x0, x1, y, inner, t_in, keys, rim=24, speed=240.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.inner, self.keys, self.rim, self.speed = x0, x1, y, inner, sorted(keys), rim, speed

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - self.inner - 200, self.x1 + 200, self.y + self.inner + 200)

    def cues(self):
        return [("slide", k[0], 0.3, {}) for k in self.keys[1:]] if self.sfx else []

    def width(self, t):
        k = self.keys
        if t <= k[0][0]:
            return k[0][1]
        for (t0, w0), (t1, w1) in zip(k, k[1:]):
            if t <= t1:
                return w0 + (w1 - w0) * ease_in_out((t - t0) / max(1e-6, t1 - t0))
        return k[-1][1]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        hw = self.inner / 2
        O = skia.Rect.MakeLTRB(self.x0, self.y - hw - self.rim, self.x1, self.y + hw + self.rim)
        drop(c, O, 0.45 * a, 36, 16)
        c.drawRect(O, _vgrad(0, O.top(), 0, O.bottom(), [(196, 200, 200), (150, 156, 158), (110, 114, 116)], None, a))
        I = skia.Rect.MakeLTRB(self.x0 + self.rim, self.y - hw, self.x1 - self.rim, self.y + hw)
        c.drawRect(I, paint((44, 46, 48), a))
        wd = self.width(t)
        W_ = skia.Rect.MakeLTRB(I.left(), self.y - wd / 2, I.right(), self.y + wd / 2)
        draw_water(c, W_, t, a, 300.0, (-self.speed, 0.0))
        c.drawLine(O.left(), O.top() + 3, O.right(), O.top() + 3, paint((255, 250, 236), 0.5 * a, stroke=5))


class Halo(Item):
    """A soft water-blue glow over a world rect (centre x, y; w x h), rising at t_in over dur and falling back by t_down
    to `rest` (0 = gone); for far views: width is the glow's blur in world px. Halo(x, y, w, h, t_in, t_down, rest=0)"""
    z = 92

    def __init__(self, x, y, w, h, t_in, t_down, rest=0.0, dur=0.4, width=300.0, strength=0.9, t_out=None, z=None,
                 sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_down, self.rest, self.dur = x, y, w, h, t_down, rest, dur
        self.width, self.strength = width, strength

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 3 * self.width, self.y - self.h / 2 - 3 * self.width,
                                  self.w + 6 * self.width, self.h + 6 * self.width)

    def level(self, t):
        up = ease_in_out(ramp(t, self.t_in, self.dur))
        down = ease_in_out(ramp(t, self.t_down, 0.8))
        return up * (1 - down * (1 - self.rest))

    def draw(self, c, res, t):
        a = self.fade(t) * self.level(t) * self.strength
        if a <= 0.005:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRoundRect(R, self.width, self.width, paint(ACCENT, 0.45 * a, blur=self.width * 0.8))
        c.drawRoundRect(R, self.width * 0.6, self.width * 0.6, paint((200, 244, 255), 0.55 * a, stroke=self.width * 0.35,
                                                                     blur=self.width * 0.3))


class TubeGlow(Item):
    """A water-blue glow along a SensexTube's line (far views): it runs from month m0 to keyed month indices
    keys [(t, m)] (eased) and fades by t_down to `rest`. TubeGlow(tube, keys, t_down, width=420)"""
    z = 93

    def __init__(self, tube, keys, t_down, width=420.0, rest=0.0, t_out=None, z=None, sfx=False):
        super().__init__(keys[0][0], t_out, z, sfx)
        self.tube, self.keys, self.t_down, self.width, self.rest = tube, sorted(keys), t_down, width, rest

    def bounds(self, res):
        x0, y0, x1, y1 = self.tube.r
        return skia.Rect.MakeLTRB(x0 - 3 * self.width, y0 - 3 * self.width, x1 + 3 * self.width, y1 + 3 * self.width)

    def m_at(self, t):
        k = self.keys
        if t <= k[0][0]:
            return k[0][1]
        for (t0, m0), (t1, m1) in zip(k, k[1:]):
            if t <= t1:
                return m0 + (m1 - m0) * ease_in_out((t - t0) / max(1e-6, t1 - t0))
        return k[-1][1]

    def draw(self, c, res, t):
        up = ramp(t, self.keys[0][0], 0.25)
        down = ease_in_out(ramp(t, self.t_down, 1.0))
        a = self.fade(t) * up * (1 - down * (1 - self.rest))
        if a <= 0.005:
            return
        m = self.m_at(t)
        p = self.tube._path(max(self.tube.m0 + 0.05, m))
        c.drawPath(p, paint(ACCENT, 0.55 * a, stroke=self.width, blur=self.width * 0.5))
        c.drawPath(p, paint((210, 246, 255), 0.85 * a, stroke=self.width * 0.32, blur=self.width * 0.08))


class PathGlint(Item):
    """The finale's stream: a bright pulse runs along THE STREAM's whole path (every gutter, every downpipe) from t0 to
    t1 while the water already there brightens; far views (width in world px). `src` is the Stream or an object whose
    .stream is it (the film's ctx: the stream is built after the finale). PathGlint(src, t0, t1, width=360)"""
    z = 93

    def __init__(self, src, t0, t1, width=360.0, t_out=None, z=None, sfx=False):
        super().__init__(t0, t_out, z, sfx)
        self.src, self.t0, self.t1, self.width = src, t0, t1, width

    @property
    def stream(self):
        return getattr(self.src, "stream", None) or self.src

    def bounds(self, res):
        return self.stream.R

    def draw(self, c, res, t):
        st = self.stream
        if t < self.t0:
            return
        u = ease_in_out(ramp(t, self.t0, self.t1 - self.t0))
        s_end = st.s_at(t)
        s_head = s_end * u
        glow = ramp(t, self.t0, 0.5) * (1 - ease_in_out(ramp(t, self.t1, 1.2)))
        if glow <= 0.005:
            return
        path = skia.Path(); path.moveTo(*st.pts[0])
        for i in range(1, len(st.pts)):
            if st.cum[i] <= s_head:
                path.lineTo(*st.pts[i])
            else:
                path.lineTo(*st.point(s_head))
                break
        c.drawPath(path, paint(ACCENT, 0.40 * glow, stroke=self.width, blur=self.width * 0.45))
        c.drawPath(path, paint((210, 246, 255), 0.55 * glow, stroke=self.width * 0.30, blur=self.width * 0.10))
        hx, hy = st.point(s_head)
        c.drawCircle(hx, hy, self.width * 1.3, paint((230, 250, 255), 0.85 * glow, blur=self.width * 0.6))
