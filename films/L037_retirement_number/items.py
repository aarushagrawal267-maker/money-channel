"""L037_retirement_number: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE HOURGLASS SHELVES. One tall wall of honey-oak shelving seen STRAIGHT ON, in a quiet room in late-afternoon
window light: six long shelves, one per chapter (rows go DOWN; odd rows run left -> right, even rows right -> left), the
back of every bay a deep BOTTLE-GREEN painted plank wall, oak uprights between the bays, a brass label rail along every
shelf's front edge, a library ladder at each row's end (the turn slides down it to the next shelf). Soft window light
lies on the wall in warm patches that drift slowly left as the film goes on (the afternoon passing).
THE UNIT: ONE GLASS = ONE YEAR OF SPENDING (an hourglass with oak caps and turned pillars; gold sand in the TOP bulb is
money still in the pot; sand that has run down to the BOTTOM bulb is spent, a paler beige). Measuring tubes (graduated
glass cylinders on oak feet) carry continuous levels; cream cards in brass holders carry labels and sources only;
cream sign-writing on the green panels carries headings; typeset RECREATION pages (Libre Caslon) quote only real sentences.
ONE accent: SAND GOLD (SAND fills; SAND_LT as type on the green; SAND_DEEP as type on cream cards / paper).

Fonts (fonts/<role>.ttf, see fonts/LICENSES.txt): cond = Mukta SemiBold (labels, notes, cards; ₹ ≈ − × · –),
condb = Mukta ExtraBold, label = Mukta Medium, fig = Fraunces (SOFT 100, opsz 72, wght 640: hero figures, J numerals),
head = Fraunces (opsz 48, wght 500: headings), serif / serifb = Libre Caslon Text 400 / 700 (RECREATION pages: NO ₹),
hand = Caveat 550 (pencil notes; ₹ and ⅓). No font but serif has ⅓ or →: use the Arrow item; write thirds as words or
with frac_text().

Written for L037 (stage 1):
    plank_tex / oak_tex   tileable textures (numpy, deterministic, built once a process; tiled with drawImageRect)
    ShelfBoard    the whole world: the room's dark, the green plank wall, the shelves (oak front, brass label rail),
                  uprights, the crown, the J plates (chapter titles in brass-cornered frames) and U frames, the ladders
                  at the turns, small props beside the uprights (books, a brass scoop, a linen sand bag), the station
                  codes on brass plaques, the legend card; far away one cached image. base(c, res, rect, t) redraws it.
    WindowLight   warm window-light patches on the wall (world-fixed, drifting slowly left with time), screen-blended
    draw_glass    one hourglass (oak caps, pillars, two bulbs, top / bottom sand, a running stream, ghost state)
    GlassRow      THE UNIT: a row (or rack) of hourglasses; n may be fractional; ghosts until lit; glasses can RUN
                  (their sand falls top -> bottom: a year spent) at keyed times
    Card          a cream card in a brass holder: title + sub lines, laid out pale and lit on its word
    Paint         cream sign-writing on the green panel; lit_t brings it up from a faint ghost (or hidden)
    LitTxt        kit Txt drawn dim until lit_t
    LyingGlass    an hourglass lying on its side in an oak cradle (an open question); stand_t stands it up, sand runs
    SandTube      a graduated measuring tube on an oak foot; its sand level follows keys (t, level 0..1)
    TubeRow       n thin tubes in a rack: levels in years on one scale, a cap, a goal line; styles full / range / short
    NotchRuler    an oak ruler with n notches that light one by one (start years)
    Pour          a stream of sand falling from a to b (a year's withdrawal measured out)
    PctGrid       a grid of small tubes, each filled to a share (the Trinity table); one column highlighted
    RecPage       a typeset RECREATION page (Libre Caslon) quoting only real sentences; lines highlighted on their words
    frac_text     draws "33⅓"-style text: the whole part in one font, the ⅓ in the serif face
    OakLedge      a narrow oak ledge on brass brackets (a second level inside a bay)
    Disclaimer    the honesty line fixed in the FRAME, top right (NOT_ADVICE / PAST_RESULTS), for the money sections
Copied from L036 (recoloured / refonted): BoardBand, Veil, Flash, PayoffPlate, NumeralLit, Rule, Arrow, Bracket, Ring,
    Ping, wrap_words, type_fade.
Added in stage 2 (chapters II-III, at the END of this file):
    BrassWeight   a brass block engraved with a fraction; turn_t turns it upside down (the figures stay upright and swap)
    FlipCard      a Card lying face down (linen back, brass '?') that turns over at flip_t
    DashSlots     dashed outlines of EMPTY hourglasses (years with nothing in them)
    YearRuler     NotchRuler whose notches light at their own times (kept in step with glasses being emptied)
    HTube         a graduated tube LYING on its side (chocks, or brass wall clips: chocks="clips"), filled from the left
    ReturnStrip   a strip of yearly RETURN cards: gold bars up / pale bars down, figures lit per card, backs until face_t,
                  order_keys (cards slide to a new order, e.g. end for end), cursor (the current year), dim, a run label,
                  values2 (bars change), steady (a dashed reference line); texts_for_check(res, t)
    PotRack       THE POT as a rack of hourglasses whose level (in glasses) follows a stepped path: full / part / SPENT /
                  ghost slots
    KeyGlasses    hourglasses whose top sand follows keys per glass (a fall in price, a sale); sold = dashed outline
    Thermometer   a glass thermometer on an oak board (pale column, not the gold of money), labels and a gold mark
    TrialGrid     1,000 thin tubes in an oak tray (one per simulated trial); the failed ones drain and turn pale
    SandRail      a brass rail with nozzles over a row of glasses (growth sand falls from it via Pour)
    (FracTxt.texts_for_check also reports a lone fraction, whole="", in the serif face.)
Added in stage 3 (chapters IV-V, at the END of this file):
    BrassTag      a brass luggage tag on a cord from a hook: an engraved '?' until lit_t, then its words and a gentle
                  swing; cross_t strikes it through (an assumption NOT included)
    Seesaw        an oak plank on a brass fulcrum, the estimate's tube at its right end, brass weights that drop onto it
                  (weights = [(dx, drop_t, label)]); tilt keys [(t, deg)]
    TokenGrid     cols x rows brass tokens in an oak tray (people as tokens, never drawn); `lit` ones glow gold at dim_t
    CoinFlip      a brass coin on an oak stand, tossed at flip_t (rises, spins, lands)
    Siphon        a brass pipe with a tap: at open_t the handle turns and sand runs along it until close_t
Added in stage 4 (chapter VI and the finale, at the END of this file):
    Lever         a brass signal-box lever on an oak quadrant block, numbered; throw_t pulls it over (it polishes, glows)
    TrimRow       a row of hourglasses that gets SHORTER at cut_t: glasses past `keep` lift and fade to dashed outlines
    ShareTubes    one tube per year, taller with prices; a gold lower share (a guaranteed income) that stays flat or,
                  from raise_t, rises in step with the tubes (a yearly raise that keeps pace with prices)
    DashTubes     dashed empty tubes with a gold '?' over each (years not yet seen)
    Glint, GlowBox   (the finale) a brief sparkle at a point; a soft gold glow over an area of the wall
All in world px, with t_in / t_out and bounds(). Later stages: add new reusable items at the END (a line in this docstring).
"""
import math
import pathlib

import numpy as np
import skia
from engine import SAMPLING, Item, clamp, color, ease_in_out, ease_out_back, ease_out_cubic, paint, partial_path, ramp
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


# ====================================================================== palette (a green-panelled oak shelving wall, window light)
BG = (16, 15, 13)                 # the room beyond the shelving
PANEL = (38, 60, 50)              # bottle-green painted planks (the back of every bay)
PANEL_DK = (24, 40, 33)
OAK = (190, 144, 90)              # honey oak: shelves, uprights, caps
OAK_DK = (118, 82, 48)
OAK_LT = (230, 192, 136)
BRASS = (208, 168, 88)
BRASS_DK = (128, 96, 42)
CARD = (240, 231, 208)            # cream cards in brass holders
CARD_SH = (198, 184, 152)
PAPER = (243, 238, 224)           # typeset pages
LINEN = (224, 214, 192)
INK = (40, 34, 28)                # type on cards / paper
MUTE = (110, 94, 72)              # notes on cards
CREAM = (243, 236, 216)           # sign-writing on the green panel
CMUTE = (206, 204, 186)           # notes on the panel (a little dimmer)
GHOSTP = (96, 122, 108)           # unlit sign-writing (a faint ghost on the green)
SAND = (238, 178, 62)             # THE accent: SAND GOLD (money still in the pot)
SAND_LT = (255, 210, 110)         # gold as type on the green
SAND_DEEP = (146, 92, 16)         # gold as type on cream cards / paper
SAND_SPENT = (170, 152, 122)      # sand that has run down (spent): pale, not the accent
GLASS = (226, 238, 234)
HILITE = (255, 224, 146)          # a pale gold marker band on paper (dark type on top)
SH = (8, 10, 8)                   # shadow colour
SH_DX, SH_DY = -0.45, 0.80        # shadows fall down and to the LEFT (the window is on the right)

# ====================================================================== geometry (world px; a 16:9 frame at zoom z = 3840/z x 2160/z)
NROW, NCOL = 6, 6                  # six shelves (chapters), six bays (stations) per shelf
RY = 3000.0                        # row pitch (rows go DOWN)
CX = 5400.0                        # station pitch along a shelf
SHELF_Y = 800.0                    # a shelf's top surface, relative to its row's y (objects stand on it)
SHELF_T = 210.0                    # the shelf board's front face (oak) below the surface
RAIL_Y = 870.0                     # the brass label rail on the shelf front (top edge)
RAIL_H = 64.0
UP_W = 200.0                       # an upright's width (between bays)
SW_W, SW_H = 3600.0, 1600.0        # a station's content box (centre = the station; y - 800 .. y + 800)
PLATE_W, PLATE_H = 3600.0, 1500.0  # the J / U frames
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the J / U plate bays: -5400 and 32,400
X_END_L, X_END_R = X_LEFT - 2700.0, X_RIGHT + 2700.0     # the shelving's outer sides: -8100 and 35,100
TOP_Y = -RY + SHELF_Y + SHELF_T    # the underside of the crown above row 1 (= -1990)
EXTENT = (X_END_L - 1700.0, TOP_Y - 900.0, X_END_R + 1700.0, (NROW - 1) * RY + SHELF_Y + SHELF_T + 1100.0)   # the world rect
LADDER_DX = 650.0                  # a ladder stands this far inside the shelving's end, at each turn
_TEX = {}


def row_y(ch):
    return (ch - 1) * RY


def ladder_x(ch):
    """x of the ladder from row ch down to row ch + 1 (at the row's far end)"""
    return (X_END_R - LADDER_DX) if ch % 2 == 1 else (X_END_L + LADDER_DX)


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


def _aniso_noise(n, m, sx, sy, seed):
    """periodic noise stretched: sx, sy are the blur widths (px) along x and y (grain)"""
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((m, n)))
    kx, ky = np.meshgrid(np.fft.fftfreq(n), np.fft.fftfreq(m))
    f *= np.exp(-((kx * sx) ** 2 + (ky * sy) ** 2) * (2 * math.pi) ** 2 / 2)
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


def _img(arr):
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    h, w = arr.shape[:2]
    return _rgba_img(np.dstack([arr, np.full((h, w), 255, np.uint8)]))


def drop(c, R, a=0.45, d=46, blur=26, rr=None):
    """a soft shadow of a rect (or round rect radius rr) thrown down-left (the window is on the right)"""
    Q = R.makeOffset(d * SH_DX, d * SH_DY)
    if rr:
        c.drawRRect(skia.RRect.MakeRectXY(Q, rr, rr), paint(SH, a, blur=blur))
    else:
        c.drawRect(Q, paint(SH, a, blur=blur))


def frac_text(c, res, whole, frac, x, y, size, font="fig", rgb=CREAM, a=1.0, track=0.01, align="left"):
    """'33' in `font` followed by '⅓' (frac) in the serif face (the only face with the vulgar fractions). Returns width."""
    w1 = kit.text_width(res, whole, size, font, track)
    w2 = kit.text_width(res, frac, size * 0.92, "serif", 0.0) if frac else 0.0
    tot = w1 + (w2 + size * 0.02 if frac else 0.0)
    x0 = x - tot / 2 if align == "center" else x - tot if align == "right" else x
    draw_text(c, res, whole, x0, y, size, font, rgb, a, track, "left")
    if frac:
        draw_text(c, res, frac, x0 + w1 + size * 0.02, y, size * 0.92, "serif", rgb, a, 0.0, "left")
    return tot


# ====================================================================== textures

def plank_tex():
    """512 px tile = two vertical painted planks (tongue-and-groove): matte bottle green, brush streaks, soft wear;
    tiled at 1200 world px (a plank 600 wide)."""
    if "plank" not in _TEX:
        n = 512
        v = 1 + _aniso_noise(n, n, 1.2, 60.0, 401) * 0.035 + _periodic_noise(n, 18.0, 402) * 0.030
        v = v + _aniso_noise(n, n, 0.6, 14.0, 403) * 0.012
        xx = np.arange(n)[None, :].repeat(n, 0)
        for g in (0, n // 2):                       # the grooves between planks: a dark line with a lit edge
            d = np.minimum(np.abs(xx - g), n - np.abs(xx - g))
            v = v - 0.30 * np.exp(-(d / 2.2) ** 2) + 0.06 * np.exp(-((xx - g - 5) / 2.5) ** 2)
        rng = np.random.default_rng(404)
        r_ = rng.random((n, n))
        v = v + (r_ > 0.9975) * 0.18 - (r_ < 0.002) * 0.10          # a few chips / specks in the paint
        base = np.array(PANEL, np.float32)
        _TEX["plank"] = _img(base[None, None, :] * v[..., None])
    return _TEX["plank"]


def oak_tex():
    """1024 x 256 px tile of honey oak, grain running along x (tiled at 2400 world px)."""
    if "oak" not in _TEX:
        n, m = 1024, 256
        g = _aniso_noise(n, m, 90.0, 1.4, 411)
        rings = np.sin(g * 5.0 + _aniso_noise(n, m, 200.0, 6.0, 412) * 2.0)
        v = 1 + 0.06 * rings + 0.04 * _aniso_noise(n, m, 30.0, 0.8, 413) + 0.03 * _periodic_noise(n, 20.0, 414, m)
        rng = np.random.default_rng(415)
        flecks = (rng.random((m, n)) > 0.9985) * -0.12
        v = v + flecks
        base = np.array(OAK, np.float32)
        _TEX["oak"] = _img(base[None, None, :] * v[..., None])
    return _TEX["oak"]


def oak_tex_v():
    """the oak tile turned on end (grain running along y) for the uprights"""
    if "oak_v" not in _TEX:
        img = oak_tex()
        arr = img.toarray()[..., :3]
        _TEX["oak_v"] = _img(np.ascontiguousarray(np.transpose(arr, (1, 0, 2))))
    return _TEX["oak_v"]


def linen_tex():
    """256 px tile of linen (a fine weave) for the drape cloths (tiled at 300 world px)."""
    if "linen" not in _TEX:
        n = 256
        yy, xx = np.mgrid[0:n, 0:n]
        weave = 0.04 * np.sin(xx * math.pi * 2 / 4.0) * np.sin(yy * math.pi * 2 / 4.0)
        v = 1 + weave + _aniso_noise(n, n, 0.5, 8.0, 421) * 0.03 + _aniso_noise(n, n, 8.0, 0.5, 422) * 0.03
        base = np.array(LINEN, np.float32)
        _TEX["linen"] = _img(base[None, None, :] * v[..., None])
    return _TEX["linen"]


def draw_oak(c, R, vertical=False, a=1.0, tile=2400.0):
    """an oak board filling rect R (grain along its length), with a soft top light and a darker lower edge"""
    if a <= 0:
        return
    pp = skia.Paint(); pp.setAlphaf(a)
    if vertical:
        _tile(c, oak_tex_v(), R, tile * 0.25, pp, off=(R.left(), R.top()), tile_h=tile)
        c.drawRect(R, _vgrad(R.left(), 0, R.right(), 0, [(255, 236, 200, 0.10), (0, 0, 0, 0.0), (20, 10, 0, 0.22)], [0, 0.45, 1], a))
    else:
        _tile(c, oak_tex(), R, tile, pp, off=(R.left(), R.top()))
        c.drawRect(R, _vgrad(0, R.top(), 0, R.bottom(), [(255, 236, 200, 0.16), (0, 0, 0, 0.0), (20, 10, 0, 0.26)], [0, 0.35, 1], a))


# ====================================================================== the hourglass

def _bulb_paths(x, yt, yb, w):
    """the two glass bulbs of an hourglass between yt (top of glass) and yb (bottom of glass), width w (cap width)"""
    H = yb - yt
    yn = (yt + yb) / 2
    bw = 0.36 * w
    nw = max(0.035 * w, 1.5)
    top = skia.Path()
    top.moveTo(x - 0.60 * bw, yt)
    top.cubicTo(x - 1.12 * bw, yt + 0.16 * H, x - 0.58 * bw, yn - 0.08 * H, x - nw, yn)
    top.lineTo(x + nw, yn)
    top.cubicTo(x + 0.58 * bw, yn - 0.08 * H, x + 1.12 * bw, yt + 0.16 * H, x + 0.60 * bw, yt)
    top.close()
    bot = skia.Path()
    bot.moveTo(x - 0.60 * bw, yb)
    bot.cubicTo(x - 1.12 * bw, yb - 0.16 * H, x - 0.58 * bw, yn + 0.08 * H, x - nw, yn)
    bot.lineTo(x + nw, yn)
    bot.cubicTo(x + 0.58 * bw, yn + 0.08 * H, x + 1.12 * bw, yb - 0.16 * H, x + 0.60 * bw, yb)
    bot.close()
    return top, bot, yn


def draw_glass(c, x, yb, w, h, top=1.0, bot=0.0, a=1.0, sand=SAND, spent=SAND_SPENT, run=False, ghost=0.0,
               shadow=True, glow=0.0):
    """One hourglass standing on yb, centre x, cap width w, height h. top = share of a year's sand still in the TOP bulb
    (money in the pot), bot = share fallen into the BOTTOM bulb (spent). run draws the falling stream. ghost (0..1)
    fades the sand and dims the glass (a place laid out, not yet lit). glow adds a soft gold halo (a lit moment)."""
    if a <= 0.003:
        return
    cap = 0.08 * h
    yt_g, yb_g = yb - h + cap, yb - cap
    if shadow:
        c.drawRect(skia.Rect.MakeLTRB(x - w * 0.55, yb - 0.10 * h, x + w * 0.45, yb + 0.03 * h).makeOffset(-0.10 * w, 0),
                   paint(SH, 0.40 * a, blur=max(4.0, 0.08 * w)))
        p_ = skia.Path(); p_.addRect(skia.Rect.MakeLTRB(x - w * 0.5, yb - h, x + w * 0.5, yb))
        c.drawRect(skia.Rect.MakeLTRB(x - w * 0.55, yb - h * 0.95, x + w * 0.35, yb).makeOffset(-0.22 * w, 0.06 * h),
                   paint(SH, 0.16 * a, blur=max(6.0, 0.20 * w)))
    if glow > 0:
        c.drawCircle(x, yb - h * 0.62, w * 0.9, paint(SAND, 0.20 * glow * a, blur=w * 0.6))
    ga = a * (1 - 0.55 * ghost)
    # turned oak pillars behind the glass
    for sx in (-0.42, 0.42):
        px = x + sx * w
        R = skia.Rect.MakeLTRB(px - 0.035 * w, yb - h + cap * 0.6, px + 0.035 * w, yb - cap * 0.6)
        c.drawRect(R, _vgrad(R.left(), 0, R.right(), 0, [OAK_DK, OAK_LT, OAK_DK], None, ga))
        for fy in (0.30, 0.70):
            yy = yb - h + cap + (h - 2 * cap) * fy
            c.drawOval(skia.Rect.MakeLTRB(px - 0.06 * w, yy - 0.035 * w, px + 0.06 * w, yy + 0.035 * w), paint(OAK, ga))
    tp, bp, yn = _bulb_paths(x, yt_g, yb_g, w)
    # glass body (a faint fill and the room reflected)
    for P in (tp, bp):
        c.drawPath(P, paint(GLASS, 0.10 * ga))
    sa = a * (1 - ghost)
    if sa > 0.003:
        # sand still to fall: the bottom of the top bulb, from the neck up
        if top > 0.002:
            lvl = yn - (yn - yt_g) * 0.86 * clamp(top) ** 0.85
            c.save(); c.clipPath(tp, skia.ClipOp.kIntersect, True)
            R = skia.Rect.MakeLTRB(x - w, lvl, x + w, yn + 2)
            c.drawRect(R, _vgrad(0, lvl, 0, yn, [_mix(sand, (255, 236, 180), 0.25), sand, _mix(sand, (120, 70, 10), 0.25)], None, sa))
            if run:
                dip = skia.Path(); dip.moveTo(x - 0.20 * w, lvl - 1); dip.quadTo(x, lvl + 0.05 * h, x + 0.20 * w, lvl - 1); dip.close()
                c.drawPath(dip, paint(_mix(sand, (90, 60, 20), 0.35), 0.6 * sa))
            c.restore()
        if bot > 0.002:
            hgt = (yb_g - yn) * 0.84 * clamp(bot) ** 0.85
            lvl = yb_g - hgt
            c.save(); c.clipPath(bp, skia.ClipOp.kIntersect, True)
            m = skia.Path()
            m.moveTo(x - w, yb_g + 2); m.lineTo(x - w, lvl + 0.10 * hgt)
            m.quadTo(x, lvl - 0.28 * hgt, x + w, lvl + 0.10 * hgt); m.lineTo(x + w, yb_g + 2); m.close()
            c.drawPath(m, paint(spent, sa))
            c.drawPath(m, _vgrad(0, lvl, 0, yb_g, [(255, 250, 230, 0.10), (0, 0, 0, 0.0), (0, 0, 0, 0.18)], None, sa))
            c.restore()
        if run and top > 0.002:
            yend = yb_g - (yb_g - yn) * 0.84 * clamp(bot) ** 0.85 + 0.02 * h
            c.drawLine(x, yn, x, max(yn, yend), paint(sand, sa, stroke=max(1.5, 0.022 * w)))
    # glass outline and highlights
    for P in (tp, bp):
        c.drawPath(P, paint(GLASS, 0.46 * ga, stroke=max(1.6, 0.016 * w)))
    hl = paint((255, 255, 255), 0.30 * ga, stroke=max(1.4, 0.022 * w)); hl.setStrokeCap(skia.Paint.kRound_Cap)
    H = yb_g - yt_g
    c.drawLine(x - 0.22 * w, yt_g + 0.10 * H, x - 0.27 * w, yt_g + 0.30 * H, hl)
    c.drawLine(x - 0.27 * w, yb_g - 0.30 * H, x - 0.22 * w, yb_g - 0.12 * H, hl)
    # the oak caps (in front)
    for (y0, y1) in ((yb - h, yb - h + cap), (yb - cap, yb)):
        R = skia.Rect.MakeLTRB(x - w / 2, y0, x + w / 2, y1)
        c.drawRRect(skia.RRect.MakeRectXY(R, cap * 0.35, cap * 0.35), paint(OAK, ga))
        c.drawRect(skia.Rect.MakeLTRB(R.left(), y0, R.right(), y0 + cap * 0.30), paint(OAK_LT, 0.6 * ga))
        c.drawRect(skia.Rect.MakeLTRB(R.left(), y1 - cap * 0.25, R.right(), y1), paint(OAK_DK, 0.7 * ga))


class GlassRow(Item):
    """THE UNIT: a row (or a rack of rows) of hourglasses, ONE GLASS = ONE YEAR OF SPENDING.
    GlassRow(x0, yb, n, t_in, lit_t=None, w=90, h=190, pitch=104, cols=None, row_pitch=None, stagger=0.025,
             runs=(), ghost_after=None, ghost_lit_t=None, keys=None, glow_t=None, spent_from=None)
    x0 = the first glass's centre, yb = the base line of the first row (rows stack UPWARD by row_pitch when cols is set).
    n may be fractional (the last glass part-filled). Before lit_t every glass is a ghost (laid out, no sand); at lit_t
    they fill left to right (stagger s each). ghost_after = k: glasses from index k stay ghosts until ghost_lit_t.
    runs = [(i, t, dur)]: glass i's sand runs down (a year spent) from t over dur. keys = [(t, dx, dy)] moves the row.
    spent_from = (t, k): from t, glasses with index >= k show as spent (sand at the bottom) at once."""
    z = 30

    def __init__(self, x0, yb, n, t_in, lit_t=None, w=90, h=190, pitch=104, cols=None, row_pitch=None, stagger=0.025,
                 runs=(), ghost_after=None, ghost_lit_t=None, keys=None, glow_t=None, t_out=None, z=None, sfx=True,
                 spent_from=None, fill_dur=0.35, dim_after=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.yb, self.n, self.w, self.h, self.pitch = x0, yb, float(n), w, h, pitch
        self.cols = cols or int(math.ceil(self.n))
        self.row_pitch = row_pitch or h * 1.25
        self.lit_t = t_in if lit_t is None else lit_t
        self.stagger, self.runs = stagger, {i: (t, d) for (i, t, d) in runs}
        self.ghost_after, self.ghost_lit_t = ghost_after, ghost_lit_t
        self.keys, self.glow_t, self.spent_from, self.fill_dur = keys, glow_t, spent_from, fill_dur
        self.dim_after = dim_after                     # (t, k): from t, glasses >= k dim (they leave the comparison)

    def count(self):
        return int(math.ceil(self.n - 1e-9))

    def pos(self, i):
        r, k = divmod(i, self.cols)
        return self.x0 + k * self.pitch, self.yb - r * self.row_pitch

    def span(self):
        """(left, top, right, bottom) of the whole row / rack"""
        nr = (self.count() + self.cols - 1) // self.cols
        ncol = min(self.cols, self.count())
        return (self.x0 - self.w / 2, self.yb - (nr - 1) * self.row_pitch - self.h,
                self.x0 + (ncol - 1) * self.pitch + self.w / 2, self.yb)

    def _off(self, t):
        if not self.keys:
            return 0.0, 0.0
        ks = self.keys
        if t <= ks[0][0]:
            return 0.0, 0.0
        px, py, pt = 0.0, 0.0, ks[0][0]
        for (tk, dx, dy) in ks:
            if t < tk:
                u = ease_in_out((t - pt) / max(1e-6, tk - pt))
                return px + (dx - px) * u, py + (dy - py) * u
            px, py, pt = dx, dy, tk
        return px, py

    def bounds(self, res):
        l, t_, r, b = self.span()
        dx = max([abs(k[1]) for k in self.keys] + [0]) if self.keys else 0
        dy = max([abs(k[2]) for k in self.keys] + [0]) if self.keys else 0
        return skia.Rect.MakeLTRB(l - 300 - dx, t_ - 300 - dy, r + 300 + dx, b + 300 + dy)

    def cues(self):
        out = []
        if self.sfx and self.lit_t > 0.1:
            out.append(("tick", self.lit_t, 0.25, {"dur": min(1.5, self.stagger * self.count() + 0.2)}))
        if self.sfx:
            for i, (t, d) in self.runs.items():
                out.append(("sand", t, 0.25, {"dur": d}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        ox, oy = self._off(t)
        n = self.count()
        for i in range(n):
            x, y = self.pos(i)
            x += ox; y += oy
            frac = 1.0 if i < n - 1 or abs(self.n - round(self.n)) < 1e-9 else self.n - math.floor(self.n)
            tl = self.lit_t + self.stagger * i
            if self.ghost_after is not None and i >= self.ghost_after:
                tl = (self.ghost_lit_t if self.ghost_lit_t is not None else 1e9) + self.stagger * (i - self.ghost_after)
            u = ease_out_cubic(ramp(t, tl, self.fill_dur))
            ghost = 1 - u
            top, bot, run = frac, 0.0, False
            if i in self.runs:
                tr, dr = self.runs[i]
                v = ramp(t, tr, dr)
                top, bot = frac * (1 - v), frac * v
                run = 0 < v < 1
            if self.spent_from and t >= self.spent_from[0] and i >= self.spent_from[1]:
                top, bot, run = 0.0, frac, False
            aa = a
            if self.dim_after and t >= self.dim_after[0] and i >= self.dim_after[1]:
                aa = a * (1 - 0.6 * ramp(t, self.dim_after[0], 0.4))
            gl = 0.0
            if self.glow_t is not None:
                gl = max(0.0, 1 - abs(t - self.glow_t - 0.3) / 0.6)
            draw_glass(c, x, y, self.w, self.h, top, bot, aa, run=run, ghost=ghost, glow=gl)


# ====================================================================== labels and type

def draw_card(c, R, a=1.0, lit=1.0, holder=True):
    """a cream card in a brass holder (rect R is the card face)"""
    drop(c, R.makeOutset(14, 14), 0.42 * a, 30, 16)
    if holder:
        H = R.makeOutset(16, 16)
        c.drawRRect(skia.RRect.MakeRectXY(H, 10, 10), _vgrad(0, H.top(), 0, H.bottom(), [BRASS, _mix(BRASS, BRASS_DK, 0.6)], None, a))
        c.drawRRect(skia.RRect.MakeRectXY(H, 10, 10), paint(BRASS_DK, 0.8 * a, stroke=4))
    c.drawRect(R, paint(_mix((196, 190, 172), CARD, lit), a))
    c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 252, 240, 0.10), (60, 50, 30, 0.08)], None, a))
    if holder:
        for sx in (R.left() - 2, R.right() + 2):
            for sy in (R.top() + 26, R.bottom() - 26):
                if R.height() > 140:
                    c.drawCircle(sx, sy, 9, paint(BRASS_DK, a))
                    c.drawCircle(sx - 2, sy - 2, 4, paint((250, 226, 160), 0.8 * a))


class Card(Item):
    """A cream card in a brass holder, laid out pale from t_in and lit at lit_t: a title (cond, or fig for a figure)
    and sub lines (subs hidden until lit unless subs_early). (x, y) = the card's LEFT-CENTRE.
    Card(x, y, w, h, t_in, lit_t, title, subs=(), size=None, sub_size=None, title_font='cond', title_rgb=INK, rot=0)"""
    z = 40

    def __init__(self, x, y, w, h, t_in, lit_t, title, subs=(), size=None, sub_size=None, title_font="cond",
                 title_rgb=INK, rot=0.0, t_out=None, z=None, sfx=True, subs_early=False, title_early=True, align="left",
                 sub_rgb=MUTE, holder=True, title_lit=False):
        super().__init__(t_in, t_out, z, sfx)
        self.title_lit = title_lit
        self.x, self.y, self.w, self.h, self.lit_t, self.title = x, y, w, h, lit_t, title
        self.subs, self.rot = list(subs), rot
        self.size = size or h * 0.36
        self.sub_size = sub_size or max(80, self.size * 0.6)
        self.title_font, self.title_rgb, self.subs_early, self.title_early = title_font, title_rgb, subs_early, title_early
        self.align, self.sub_rgb, self.holder = align, sub_rgb, holder

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - self.h * 2, self.w + 600, self.h * 4)

    def cues(self):
        return [("pop", self.lit_t, 0.3, {})] if (self.sfx and self.lit_t is not None and self.lit_t > 0.1) else []

    def _layout(self, res):
        pad = 50.0
        wmax = self.w - 2 * pad
        s0 = min(self.size, kit.fit(res, self.title, wmax, self.title_font, 0.03)) if self.title else 0
        ss = [min(self.sub_size, kit.fit(res, s, wmax, "cond", 0.04)) for s in self.subs]
        tot = (s0 * 0.72 if self.title else 0) + sum(s * 1.30 for s in ss) - (ss[0] * 0.58 if (ss and not self.title) else 0)
        y0 = -tot / 2 + (s0 * 0.72 if self.title else ss[0] * 0.72 if ss else 0)
        ys, yy = [y0], y0
        for k, s in enumerate(ss):
            if k == 0 and not self.title:
                ys.append(yy)
                continue
            yy += s * 1.30
            ys.append(yy)
        return pad, s0, ss, ys

    def _tx(self, res, s, size, font, track, pad):
        if self.align == "center":
            return self.w / 2
        return pad

    def texts_for_check(self, res, t=None):
        pad, s0, ss, ys = self._layout(res)
        out = []
        if self.title:
            w = kit.text_width(res, self.title, s0, self.title_font, 0.03)
            cx = self.x + (self.w / 2 if self.align == "center" else pad + w / 2)
            out.append((self.title, s0, self.title_font, (cx, self.y + ys[0])))
        for s, sz, yb in zip(self.subs, ss, ys[1:]):
            w = kit.text_width(res, s, sz, "cond", 0.04)
            cx = self.x + (self.w / 2 if self.align == "center" else pad + w / 2)
            out.append((s, sz, "cond", (cx, self.y + yb)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(0, -self.h / 2, self.w, self.h)
        draw_card(c, R, a, 0.6 + 0.4 * v, self.holder)
        pad, s0, ss, ys = self._layout(res)
        al = "center" if self.align == "center" else "left"
        tx = self.w / 2 if self.align == "center" else pad
        ta = a * (1.0 if self.title_early else v)
        if self.title:
            vt = 1.0 if self.title_lit else v
            draw_text(c, res, self.title, tx, ys[0], s0, self.title_font, _mix((150, 142, 124), self.title_rgb, vt), ta, 0.03, al)
        for s, sz, yb in zip(self.subs, ss, ys[1:]):
            sv = 1.0 if self.subs_early else v
            if sv > 0:
                draw_text(c, res, s, tx, yb, sz, "cond", self.sub_rgb, a * sv, 0.04, al)
        c.restore()


class Paint(kit.Txt):
    """Cream sign-writing on the green panel. Before lit_t it shows as a faint ghost (laid out, not readable) when
    ghost=True, else hidden. Paint(text, x, y, size, t_in, lit_t=None, rgb=CREAM, font='cond', ghost=False, **Txt_kwargs).
    y is the baseline."""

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


class FracTxt(Item):
    """'33⅓'-style figure on the panel: whole in `font`, the fraction in the serif face. (x, y) = baseline anchor."""
    z = 70

    def __init__(self, whole, frac, x, y, size, t_in, rgb=SAND_LT, font="fig", align="left", t_out=None, z=None,
                 lit_t=None, dim_rgb=GHOSTP):
        super().__init__(t_in, t_out, z, False)
        self.whole, self.frac, self.x, self.y, self.size, self.rgb, self.font, self.align = whole, frac, x, y, size, rgb, font, align
        self.lit_t, self.dim_rgb = lit_t, dim_rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.size * 4, self.y - self.size * 1.5, self.size * 8, self.size * 2.5)

    def texts_for_check(self, res, t=None):
        if not self.whole:                                  # (stage 2) a lone fraction after a separate figure: serif
            w2 = kit.text_width(res, self.frac, self.size * 0.92, "serif", 0.0)
            cx = self.x + w2 / 2 if self.align == "left" else self.x - w2 / 2 if self.align == "right" else self.x
            return [(self.frac, self.size * 0.92, "serif", (cx, self.y))]
        w = kit.text_width(res, self.whole + "0", self.size, self.font, 0.01)
        cx = self.x + w / 2 if self.align == "left" else self.x - w / 2 if self.align == "right" else self.x
        return [(self.whole + self.frac, self.size, self.font, (cx, self.y))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        rgb = self.rgb if self.lit_t is None else _mix(self.dim_rgb, self.rgb, ramp(t, self.lit_t, 0.3))
        c.drawCircle(self.x, self.y, 0.1, paint(rgb, 0))
        frac_text(c, res, self.whole, self.frac, self.x + 4, self.y + 5, self.size, self.font, (0, 0, 0), 0.35 * a, 0.01, self.align)
        frac_text(c, res, self.whole, self.frac, self.x, self.y, self.size, self.font, rgb, a, 0.01, self.align)


# ===================================================================== the world

class ShelfBoard(Item):
    """THE HOURGLASS SHELVES, the whole world (see the module docstring).
    ShelfBoard(stations=[(x, y, label)], ulabels=[(x, y, label)], jlabels=[(x, y, numeral, title, sub, label)],
               extent=EXTENT, legend=(...)). base(c, res, rect, t) draws the plain board inside rect."""
    z = -90

    def __init__(self, stations, ulabels, jlabels, extent=EXTENT, legend=()):
        super().__init__(-1.0, None, None, False)
        self.stations, self.ulabels, self.jlabels, self.legend = stations, ulabels, jlabels, legend
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.wall = skia.Rect.MakeLTRB(X_END_L, TOP_Y - 260, X_END_R, row_y(NROW) + SHELF_Y + SHELF_T + 180)
        self.legend_rect = skia.Rect.MakeXYWH(X_END_L + 300, self.wall.bottom() + 150, 8800, 760)
        self.codes = [(x - SW_W / 2 + 60, y + RAIL_Y, lab) for (x, y, lab) in stations]
        self.props = []                                    # small things on the shelves beside the uprights
        for ch in range(1, NROW + 1):
            for p in range(-1, NCOL + 1):
                for side in (-1, 1):
                    xx = p * CX + side * 2260
                    h = _hash(ch * 13.1 + p * 3.7 + side)
                    if X_END_L + 600 < xx < X_END_R - 600 and h < 0.62:
                        self.props.append((xx, row_y(ch) + SHELF_Y, h, _hash(p * 9.3 + ch * 1.7 + side)))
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
            key = ("shelfboard", id(self), cs)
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
        c.drawRect(rect, paint(BG, 1.0))
        W = self.wall
        # the room's floor glow below the shelving and a soft shadow of the whole unit
        if _rect_hit(rect, W.makeOutset(800, 800)):
            c.drawRect(W.makeOffset(-160, 220), paint((0, 0, 0), 0.6, blur=160))
        inner = skia.Rect.MakeLTRB(W.left() + 300, TOP_Y, W.right() - 300, W.bottom() - 180)
        Ri = skia.Rect.MakeLTRB(max(rect.left(), inner.left()), max(rect.top(), inner.top()),
                                min(rect.right(), inner.right()), min(rect.bottom(), inner.bottom()))
        if Ri.width() > 0 and Ri.height() > 0:
            _tile(c, plank_tex(), Ri, 1200.0, skia.Paint(), off=(0.0, 0.0), tile_h=1200.0)
        # each bay: darker at the top (under the shelf above), warmer lower down; the shelf's shadow on the panel
        for ch in range(1, NROW + 1):
            y = row_y(ch)
            bay = skia.Rect.MakeLTRB(inner.left(), y - RY + SHELF_Y + SHELF_T, inner.right(), y + SHELF_Y)
            if not _rect_hit(rect, bay.makeOutset(0, 300)):
                continue
            c.drawRect(bay, _vgrad(0, bay.top(), 0, bay.bottom(), [(0, 0, 0, 0.55), (0, 0, 0, 0.18), (0, 0, 0, 0.0), (255, 220, 160, 0.05)],
                                   [0.0, 0.12, 0.45, 1.0]))
        # the shelves (oak boards with a brass label rail) and the crown
        for ch in range(0, NROW + 1):
            y = row_y(ch) if ch > 0 else row_y(1) - RY
            top = y + SHELF_Y
            B = skia.Rect.MakeLTRB(W.left(), top, W.right(), top + SHELF_T)
            if not _rect_hit(rect, B.makeOutset(200, 400)):
                continue
            c.drawRect(skia.Rect.MakeLTRB(W.left(), top + SHELF_T, W.right(), top + SHELF_T + 260),
                       _vgrad(0, top + SHELF_T, 0, top + SHELF_T + 260, [(0, 0, 0, 0.62), (0, 0, 0, 0.0)]))
            draw_oak(c, B)
            c.drawRect(skia.Rect.MakeLTRB(W.left(), top - 16, W.right(), top + 6), paint(OAK_LT, 0.85))
            c.drawLine(W.left(), top + SHELF_T, W.right(), top + SHELF_T, paint(OAK_DK, 0.9, stroke=6))
            if ch > 0:
                rail = skia.Rect.MakeLTRB(W.left() + 320, y + RAIL_Y, W.right() - 320, y + RAIL_Y + RAIL_H)
                if _rect_hit(rect, rail):
                    c.drawRect(rail, _vgrad(0, rail.top(), 0, rail.bottom(), [(240, 206, 130), BRASS, BRASS_DK]))
                    c.drawLine(rail.left(), rail.top() + 8, rail.right(), rail.top() + 8, paint((255, 238, 190), 0.5, stroke=4))
                    x_ = math.floor((max(rect.left(), rail.left())) / 900.0) * 900.0
                    while x_ < min(rect.right(), rail.right()):
                        c.drawCircle(x_ + 450, rail.centerY(), 9, paint(BRASS_DK, 0.9))
                        x_ += 900.0
        # uprights between bays and the two sides
        xs = [(p + 0.5) * CX for p in range(-1, NCOL)]
        for x in xs + [W.left() + 150, W.right() - 150]:
            wd = UP_W if x in xs else 300.0
            U = skia.Rect.MakeLTRB(x - wd / 2, TOP_Y - 260, x + wd / 2, W.bottom())
            if not _rect_hit(rect, U.makeOutset(400, 0)):
                continue
            c.drawRect(skia.Rect.MakeLTRB(U.left() - 220, U.top(), U.left(), U.bottom()),
                       _vgrad(U.left() - 220, 0, U.left(), 0, [(0, 0, 0, 0.0), (0, 0, 0, 0.42)]))
            draw_oak(c, U, vertical=True)
            c.drawLine(U.right() - 4, U.top(), U.right() - 4, U.bottom(), paint((255, 236, 196), 0.30, stroke=6))
        # the shelves run in front of the uprights: redraw their fronts over them
        for ch in range(0, NROW + 1):
            y = row_y(ch) if ch > 0 else row_y(1) - RY
            top = y + SHELF_Y
            for x in xs:
                F = skia.Rect.MakeLTRB(x - UP_W / 2 - 4, top - 16, x + UP_W / 2 + 4, top + SHELF_T)
                if _rect_hit(rect, F):
                    draw_oak(c, F)
                    c.drawRect(skia.Rect.MakeLTRB(F.left(), top - 16, F.right(), top + 6), paint(OAK_LT, 0.85))
                    if ch > 0:
                        c.drawRect(skia.Rect.MakeLTRB(F.left(), y + RAIL_Y, F.right(), y + RAIL_Y + RAIL_H),
                                   _vgrad(0, y + RAIL_Y, 0, y + RAIL_Y + RAIL_H, [(240, 206, 130), BRASS, BRASS_DK]))
        # ladders at the turns (row ch -> row ch + 1), leaning on the brass rod at the top of row ch's bay
        for ch in range(1, NROW):
            lx = ladder_x(ch)
            y0, y1 = row_y(ch) - 1500, row_y(ch + 1) + SHELF_Y
            if not _rect_hit(rect, skia.Rect.MakeLTRB(lx - 700, y0 - 200, lx + 700, y1 + 200)):
                continue
            self._ladder(c, lx, y0, y1)
        # props beside the uprights
        for (px, py, h1, h2) in self.props:
            if _rect_hit(rect, skia.Rect.MakeXYWH(px - 600, py - 700, 1200, 900)):
                self._prop(c, px, py, h1, h2)
        # station codes on small brass plaques on the rail
        if k > 0.05:
            for (xx, yy, lab) in self.codes:
                R = skia.Rect.MakeXYWH(xx, yy - 6, 170, RAIL_H + 12)
                if _rect_hit(rect, R.makeOutset(100, 100)):
                    c.drawRect(R, paint((232, 200, 130), 1.0)); c.drawRect(R, paint(BRASS_DK, 0.9, stroke=4))
                    draw_text(c, res, lab, R.centerX(), R.bottom() - 18, 54, "condb", (70, 52, 20), 0.95, 0.04, "center")
        # the J / U frames
        for (x, y) in self.boards:
            Rb = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
            if _rect_hit(rect, Rb.makeOutset(300, 300)):
                self._frame(c, Rb)
        for (x, y, num, title, sub, _l) in self.jlabels:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2, PLATE_W, PLATE_H)):
                self._jplate(c, res, x, y, num, title, sub)
        if self.legend and _rect_hit(rect, self.legend_rect.makeOutset(200, 200)):
            L = self.legend_rect
            draw_card(c, L)
            for i, s in enumerate(self.legend):
                sz = 170 if i == 0 else 104
                sz = min(sz, kit.fit(res, s, L.width() - 300, "cond", 0.05))
                draw_text(c, res, s, L.left() + 150, L.top() + 210 + i * 190 - (20 if i == 0 else 0), sz, "cond",
                          INK if i == 0 else MUTE, 0.95, 0.05, "left")

    def _frame(self, c, R):
        drop(c, R.makeOutset(30, 30), 0.5, 60, 30)
        O = R.makeOutset(60, 60)
        pth = skia.Path(); pth.addRect(O); pth.addRect(R); pth.setFillType(skia.PathFillType.kEvenOdd)
        c.save(); c.clipPath(pth, skia.ClipOp.kIntersect, True)
        draw_oak(c, O, tile=1800.0)
        c.restore()
        c.drawRect(R, paint(PANEL_DK, 0.35))
        c.drawRect(R, paint(OAK_DK, 0.9, stroke=8))
        c.drawRect(O, paint(OAK_DK, 0.7, stroke=6))
        for (cx_, cy_) in ((O.left(), O.top()), (O.right(), O.top()), (O.left(), O.bottom()), (O.right(), O.bottom())):
            q = skia.Rect.MakeXYWH(cx_ - 70, cy_ - 70, 140, 140)
            c.drawRect(q, paint(BRASS, 1.0)); c.drawRect(q, paint(BRASS_DK, 0.9, stroke=5))

    def _ladder(self, c, lx, y0, y1):
        """a library ladder: two oak rails, rungs, brass hooks at the top"""
        lean = 160.0
        for sx in (-230, 230):
            p = skia.Path(); p.moveTo(lx + sx + lean, y0); p.lineTo(lx + sx, y1)
            c.drawPath(p, paint(SH, 0.45, stroke=70, blur=26) if False else paint(SH, 0.0))
        for sx in (-230, 230):
            a_ = skia.Point(lx + sx + lean, y0); b_ = skia.Point(lx + sx, y1)
            sh = skia.Path(); sh.moveTo(a_.x() - 90, a_.y() + 60); sh.lineTo(b_.x() - 90, b_.y() + 40)
            c.drawPath(sh, paint(SH, 0.35, stroke=60, blur=22))
        n = int((y1 - y0) / 330)
        for i in range(1, n + 1):
            yy = y0 + (y1 - y0) * i / (n + 1)
            u = (yy - y0) / (y1 - y0)
            xa, xb = lx - 230 + lean * (1 - u), lx + 230 + lean * (1 - u)
            c.drawLine(xa - 80, yy + 50, xb - 80, yy + 50, paint(SH, 0.30, stroke=40, blur=14))
            c.drawRect(skia.Rect.MakeLTRB(xa, yy - 22, xb, yy + 22), paint(OAK, 1.0))
            c.drawRect(skia.Rect.MakeLTRB(xa, yy - 22, xb, yy - 10), paint(OAK_LT, 0.8))
        for sx in (-230, 230):
            p = skia.Path(); p.moveTo(lx + sx + lean, y0); p.lineTo(lx + sx, y1)
            c.drawPath(p, paint(OAK_DK, 1.0, stroke=74))
            c.drawPath(p, paint(OAK, 1.0, stroke=56))
            hk = skia.Rect.MakeXYWH(lx + sx + lean - 40, y0 - 90, 80, 120)
            c.drawRect(hk, paint(BRASS, 1.0))

    def _prop(self, c, x, y, h1, h2):
        """small things standing on the shelf beside the uprights: books, a brass scoop, a linen sand bag"""
        if h1 < 0.26:                                         # three old books standing, one leaning
            cols = [(118, 54, 40), (52, 70, 86), (150, 120, 70), (70, 84, 56)]
            xx = x - 260
            for j in range(3):
                bw, bh = 90 + 30 * _hash(h2 * 10 + j), 520 + 140 * _hash(h2 * 7 + j)
                R = skia.Rect.MakeLTRB(xx, y - bh, xx + bw, y)
                drop(c, R, 0.35, 30, 14)
                c.drawRect(R, paint(cols[(j + int(h2 * 4)) % 4], 1.0))
                c.drawRect(skia.Rect.MakeLTRB(R.left(), R.top() + 70, R.right(), R.top() + 92), paint(BRASS, 0.7))
                c.drawRect(skia.Rect.MakeLTRB(R.left(), R.bottom() - 92, R.right(), R.bottom() - 70), paint(BRASS, 0.7))
                c.drawRect(R, paint((0, 0, 0), 0.35, stroke=4))
                xx += bw + 6
        elif h1 < 0.44:                                       # a brass scoop lying on the shelf
            p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - 230, y - 120, x + 110, y), 50, 50)
            drop(c, p.getBounds(), 0.35, 26, 14)
            c.drawPath(p, _vgrad(0, y - 120, 0, y, [(244, 214, 140), BRASS, BRASS_DK]))
            c.drawRect(skia.Rect.MakeLTRB(x + 100, y - 70, x + 330, y - 34), paint(OAK_DK, 1.0))
            c.drawOval(skia.Rect.MakeLTRB(x - 230, y - 120, x - 150, y), paint(BRASS_DK, 0.8))
        else:                                                 # a small linen bag of sand, tied with string
            p = skia.Path(); p.moveTo(x - 200, y); p.cubicTo(x - 260, y - 160, x - 170, y - 300, x - 60, y - 330)
            p.lineTo(x + 60, y - 330); p.cubicTo(x + 170, y - 300, x + 260, y - 160, x + 200, y); p.close()
            drop(c, p.getBounds(), 0.35, 30, 16)
            c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
            _tile(c, linen_tex(), p.getBounds(), 300.0, skia.Paint())
            c.drawRect(p.getBounds(), _vgrad(x - 260, 0, x + 260, 0, [(255, 250, 230, 0.12), (0, 0, 0, 0.0), (40, 30, 10, 0.25)]))
            c.restore()
            c.drawLine(x - 70, y - 300, x + 70, y - 300, paint((120, 96, 60), 1.0, stroke=14))
            q = skia.Path(); q.moveTo(x - 50, y - 330); q.lineTo(x - 90, y - 400); q.lineTo(x + 90, y - 400); q.lineTo(x + 50, y - 330)
            c.drawPath(q, paint(LINEN, 1.0))

    def _jplate(self, c, res, x, y, num, title, sub):
        R = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
        draw_text(c, res, num, R.left() + 260, y + 260, 620, "fig", CREAM, 0.92, 0.0, "left")
        tx = R.left() + 260 + kit.text_width(res, num, 620, "fig", 0.0) + 170
        wmax = R.right() - 200 - tx
        s1 = min(250, kit.fit(res, title, wmax, "fig", 0.01))
        draw_text(c, res, title, tx, y + 10, s1, "fig", CREAM, 0.96, 0.01, "left")
        s2 = min(118, kit.fit(res, sub, wmax, "cond", 0.06))
        draw_text(c, res, sub, tx, y + 230, s2, "cond", CMUTE, 0.95, 0.06, "left")


class WindowLight(Item):
    """Warm window light lying on the wall: one soft patch (with two mullion shadows) per bay, world-fixed, drifting
    slowly LEFT as the film goes on (the afternoon passing). Screen-blended, faint; drawn over everything."""
    z = 96

    def __init__(self, stations, strength=0.10, drift=0.55, t_in=-1.0):
        super().__init__(t_in, None, None, False)
        self.pts = [(x, y) for (x, y, _l) in stations]
        self.strength, self.drift = strength, drift

    def draw(self, c, res, t):
        v = res.view
        dx = -self.drift * (t or 0.0)
        for (x, y) in self.pts:
            cx = x + 900 + dx
            if cx - 2600 > v.right() or cx + 2600 < v.left() or y - 1800 > v.bottom() or y + 1500 < v.top():
                continue
            p = skia.Path()
            p.moveTo(cx - 600, y - 1650); p.lineTo(cx + 900, y - 1650); p.lineTo(cx + 300, y + 780); p.lineTo(cx - 1200, y + 780)
            p.close()
            lp = paint((255, 214, 150), self.strength, blur=160)
            lp.setBlendMode(skia.BlendMode.kScreen)
            c.drawPath(p, lp)
            for mx in (0.36, 0.66):
                q = skia.Path()
                a0 = cx - 600 + 1500 * mx
                q.moveTo(a0 - 30, y - 1650); q.lineTo(a0 + 30, y - 1650); q.lineTo(a0 - 570, y + 780); q.lineTo(a0 - 630, y + 780)
                q.close()
                c.drawPath(q, paint((0, 0, 0), self.strength * 0.5, blur=40))


# ===================================================================== generic marks (from L036, recoloured)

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

    def __init__(self, x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=SAND_LT, t_out=None, z=None, sfx=True):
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
    """A painted ring (stroke) drawn on clockwise from 12 o'clock. Ring(x, y, r, t_in, width=10, rgb=SAND_LT)"""
    z = 45

    def __init__(self, x, y, r, t_in, width=12, rgb=SAND_LT, dur=0.35, dash=None, ry=None, t_out=None, z=None, sfx=False):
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
    """A gold pulse from a point (something lands): two expanding rings. Ping(x, y, t_in, r=260, rings=2)"""
    z = 48

    def __init__(self, x, y, t_in, r=260, rings=2, t_out=None, z=None, sfx=True, rgb=SAND_LT):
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
    """Lets an old station sink back into the wall: the plain board drawn over a world rect at `strength`."""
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
    """A plate is struck: a soft flash over it, a gold frame that grows and fades, a small shake (sound "stamp")."""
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
        c.drawRect(rr, paint(SAND_LT, 0.7 * fl, stroke=22))


class PayoffPlate(Item):
    """The chapter's payoff SIGN-WRITTEN into its U frame at t_in (left -> right, line by line): a kicker, the line,
    and the accent line in gold. PayoffPlate(x, y, t_in, kicker, line, accent)"""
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
        return (124, min(170, kit.fit(res, self.line, self.w, "cond", 0.02)),
                min(230, kit.fit(res, self.accent or " ", self.w, "fig", 0.01)))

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
                (self.accent, s2, "fig", SAND_LT, self.y + 390, 0.01, 0.30)]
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
    """A J plate's numeral is re-painted GOLD as its chapter starts (a small flash, a ring). (x, y) = the plate's centre."""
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
        draw_text(c, res, self.numeral, R.left() + 260, self.y + 260, 620, "fig", SAND_LT, a, 0.0, "left")
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            c.drawRect(R.makeOutset(60 + 160 * (1 - fl), 60 + 160 * (1 - fl)), paint(SAND_LT, 0.55 * fl, stroke=22))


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


# ===================================================================== chapter-1 objects (reusable)

class LyingGlass(Item):
    """An hourglass LYING ON ITS SIDE in an oak cradle (an open question: time not yet started), a brass disc with a
    letter on the cradle. stand_t stands it up (it turns upright and its gold sand starts to run): later stages draw a
    NEW LyingGlass(..., stand_t=) where each question is answered. (x, yb) = the cradle's centre and base (the shelf);
    w, h = the glass's cap width and height when upright. LyingGlass(x, yb, w, h, t_in, letter, lit_t=None, stand_t=None)"""
    z = 34

    def __init__(self, x, yb, w, h, t_in, letter, lit_t=None, stand_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.yb, self.w, self.h, self.letter, self.lit_t, self.stand_t = x, yb, w, h, letter, lit_t, stand_t

    def bounds(self, res):
        R = max(self.w, self.h)
        return skia.Rect.MakeLTRB(self.x - R, self.yb - R * 1.3, self.x + R, self.yb + 200)

    def cues(self):
        out = []
        if self.sfx and self.lit_t is not None and self.lit_t > 0.1:
            out.append(("pop", self.lit_t, 0.3, {}))
        if self.sfx and self.stand_t is not None:
            out.append(("slide", self.stand_t, 0.4, {}))
            out.append(("sand", self.stand_t + 0.8, 0.2, {"dur": 2.0}))
        return out

    def disc_xy(self):
        return self.x, self.yb - 0.25 * self.w

    def texts_for_check(self, res, t=None):
        dx, dy = self.disc_xy()
        return [(self.letter, 0.30 * self.w, "fig", (dx, dy + 0.11 * self.w))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, yb, w, h = self.x, self.yb, self.w, self.h
        u = ease_in_out(ramp(t, self.stand_t, 0.8)) if self.stand_t is not None else 0.0
        cy = yb - 0.68 * w - (0.5 * h - 0.68 * w) * u          # the glass's centre rises as it stands
        ang = 90.0 * (1 - u)
        # the cradle: two oak chocks
        for sx in (-0.32, 0.32):
            R = skia.Rect.MakeLTRB(x + sx * h - 0.16 * w, yb - 0.20 * w, x + sx * h + 0.16 * w, yb)
            drop(c, R, 0.4 * a, 20, 10)
            c.drawRRect(skia.RRect.MakeRectXY(R, 10, 10), paint(OAK, a))
            c.drawRect(skia.Rect.MakeLTRB(R.left(), R.top(), R.right(), R.top() + 12), paint(OAK_LT, 0.7 * a))
        c.save()
        c.translate(x, cy); c.rotate(ang); c.translate(-x, -cy)
        if u < 1:
            draw_glass(c, x, cy + h / 2, w, h, 0.0, 0.0, a, shadow=False)
        else:
            run = ramp(t, self.stand_t + 0.8, 6.0)
            draw_glass(c, x, cy + h / 2, w, h, 1.0 - 0.25 * run, 0.25 * run, a, run=0 < run < 1, glow=max(0.0, 1 - abs(t - self.stand_t - 1.0) / 0.6))
        c.restore()
        if u < 1:                                               # sand resting along the lower side of both bulbs
            cap = 0.08 * h
            tp, bp, yn = _bulb_paths(0.0, -h / 2 + cap, h / 2 - cap, w)
            m = skia.Matrix(); m.setTranslate(x, cy); m.preRotate(ang)
            for P in (tp, bp):
                q = skia.Path(P); q.transform(m)
                c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True)
                c.drawRect(skia.Rect.MakeLTRB(x - h, cy + 0.12 * w, x + h, cy + w), paint(SAND, a * (1 - u)))
                c.restore()
        # the brass disc with the letter (on the cradle front)
        dx, dy = self.disc_xy()
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        da = a * (1 - u)
        if da > 0:
            c.drawCircle(dx, dy + 0.02 * w, 0.24 * w, paint(SH, 0.35 * da, blur=10))
            c.drawCircle(dx, dy, 0.22 * w, paint(_mix((150, 132, 96), BRASS, v), da))
            c.drawCircle(dx, dy, 0.22 * w, paint(BRASS_DK, 0.9 * da, stroke=5))
            draw_text(c, res, self.letter, dx, dy + 0.11 * w, 0.30 * w, "fig", _mix((90, 80, 60), (60, 40, 10), v), da, 0.0, "center")


class SandTube(Item):
    """A graduated measuring tube on an oak foot; its gold sand level follows keys [(t, level)] (level = share of the
    tube's scale, 0..1). ticks = number of graduation steps (a tick every 1/ticks), major every `major`.
    ghost = a dashed target line at a level. SandTube(x, yb, w, h, t_in, keys, ticks=10, major=5, ghost=None)"""
    z = 30

    def __init__(self, x, yb, w, h, t_in, keys=((0.0, 0.0),), ticks=10, major=5, ghost=None, t_out=None, z=None,
                 sfx=True, sand=SAND, ghost_t=None, glow_t=None, dim=0.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.yb, self.w, self.h, self.keys = x, yb, w, h, sorted(keys)
        self.ticks, self.major, self.ghost, self.sand, self.ghost_t, self.glow_t, self.dim = ticks, major, ghost, sand, ghost_t, glow_t, dim

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w - 200, self.yb - self.h - 300, self.x + self.w + 200, self.yb + 200)

    def cues(self):
        out = []
        if self.sfx:
            for (t0, l0), (t1, l1) in zip(self.keys, self.keys[1:]):
                if abs(l1 - l0) > 0.01 and t0 > 0.1:
                    out.append(("sand", t0, 0.2, {"dur": t1 - t0}))
        return out

    def level(self, t):
        ks = self.keys
        if t <= ks[0][0]:
            return ks[0][1]
        for (t0, l0), (t1, l1) in zip(ks, ks[1:]):
            if t < t1:
                return l0 + (l1 - l0) * ease_in_out((t - t0) / max(1e-6, t1 - t0))
        return ks[-1][1]

    def top_y(self, level):
        foot = 0.06 * self.h
        return self.yb - foot - (self.h - foot - 0.04 * self.h) * level

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, yb, w, h = self.x, self.yb, self.w, self.h
        foot = 0.06 * h
        c.drawRect(skia.Rect.MakeLTRB(x - w * 0.9, yb - h * 0.9, x + w * 0.3, yb).makeOffset(-0.15 * w, 0.02 * h),
                   paint(SH, 0.18 * a, blur=0.4 * w))
        F = skia.Rect.MakeLTRB(x - w * 0.75, yb - foot, x + w * 0.75, yb)
        c.drawRRect(skia.RRect.MakeRectXY(F, foot * 0.3, foot * 0.3), paint(OAK, a))
        c.drawRect(skia.Rect.MakeLTRB(F.left(), F.top(), F.right(), F.top() + foot * 0.3), paint(OAK_LT, 0.6 * a))
        T = skia.Rect.MakeLTRB(x - w / 2, yb - h, x + w / 2, yb - foot)
        c.drawRect(T, paint(GLASS, 0.10 * a))
        lv = self.level(t)
        if lv > 0.001:
            ty = self.top_y(lv)
            S = skia.Rect.MakeLTRB(T.left() + 3, ty, T.right() - 3, T.bottom())
            col = _mix(self.sand, (120, 128, 120), self.dim)
            c.drawRect(S, _vgrad(S.left(), 0, S.right(), 0, [_mix(col, (90, 60, 20), 0.25), _mix(col, (255, 240, 200), 0.15), col], None, a))
            c.drawLine(S.left(), ty, S.right(), ty, paint(_mix(col, (255, 240, 200), 0.45), a, stroke=max(2, 0.04 * w)))
            if self.glow_t is not None:
                g = max(0.0, 1 - abs(t - self.glow_t - 0.3) / 0.6)
                if g > 0:
                    c.drawRect(S.makeOutset(w * 0.4, w * 0.2), paint(SAND, 0.25 * g * a, blur=w * 0.5))
        # graduation ticks (left side)
        if self.ticks:
            for i in range(1, self.ticks + 1):
                ty = self.top_y(i / self.ticks)
                L = 0.38 * w if i % self.major == 0 else 0.20 * w
                c.drawLine(T.left(), ty, T.left() + L, ty, paint((255, 255, 255), 0.55 * a, stroke=max(2, 0.03 * w)))
        if self.ghost is not None:
            ga = a * (ramp(t, self.ghost_t, 0.3) if self.ghost_t is not None else 1.0)
            if ga > 0:
                ty = self.top_y(self.ghost)
                p = paint(SAND_LT, 0.85 * ga, stroke=max(3, 0.05 * w)); p.setPathEffect(skia.DashPathEffect.Make([18, 12], 0))
                c.drawLine(T.left() - 0.2 * w, ty, T.right() + 0.2 * w, ty, p)
        c.drawRect(T, paint(GLASS, 0.5 * a, stroke=max(2, 0.03 * w)))
        c.drawLine(T.left() + 0.18 * w, T.top() + 0.05 * h, T.left() + 0.18 * w, T.bottom() - 0.05 * h,
                   paint((255, 255, 255), 0.25 * a, stroke=max(2, 0.06 * w)))
        c.drawOval(skia.Rect.MakeLTRB(T.left() - 0.08 * w, T.top() - 0.05 * w, T.right() + 0.08 * w, T.top() + 0.08 * w),
                   paint(GLASS, 0.55 * a, stroke=max(2, 0.03 * w)))


class TubeRow(Item):
    """n thin measuring tubes standing in an oak rack: levels in YEARS on one scale (px_per_year), a cap (the chart's
    top), filled left to right from fill_t (stagger each). styles per tube: 'full' (gold), 'range' (a pale band between
    lo and hi with no exact top: heights not known), 'short' (gold, ringed by the scene). goal = a dashed line at a level.
    TubeRow(x0, yb, items=[(style, value or (lo, hi))], t_in, fill_t, w=46, pitch=64, px_per_year=18, cap=50)"""
    z = 30

    def __init__(self, x0, yb, items, t_in, fill_t, w=46, pitch=64, px_per_year=18.0, cap=50, stagger=0.03,
                 fill_dur=0.6, t_out=None, z=None, sfx=True, range_t=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.yb, self.items, self.w, self.pitch, self.k, self.cap = x0, yb, list(items), w, pitch, px_per_year, cap
        self.fill_t, self.stagger, self.fill_dur, self.range_t = fill_t, stagger, fill_dur, range_t

    def x(self, i):
        return self.x0 + i * self.pitch

    def y_of(self, years):
        return self.yb - 30 - years * self.k

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y_of(self.cap) - 300, self.x(len(self.items)) + 300, self.yb + 300)

    def cues(self):
        return [("tick", self.fill_t, 0.22, {"dur": self.stagger * len(self.items) + self.fill_dur})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        top = self.y_of(self.cap) - 40
        rack = skia.Rect.MakeLTRB(self.x0 - self.pitch, self.yb - 60, self.x(len(self.items) - 1) + self.pitch, self.yb)
        drop(c, rack, 0.35 * a, 30, 16)
        draw_oak(c, rack, a=a, tile=1600.0)
        for i, (style, val) in enumerate(self.items):
            x = self.x(i)
            T = skia.Rect.MakeLTRB(x - self.w / 2, top, x + self.w / 2, self.yb - 40)
            c.drawRect(T, paint(GLASS, 0.08 * a))
            u = ease_out_cubic(ramp(t, self.fill_t + self.stagger * i, self.fill_dur))
            if style == "range":
                lo, hi = val
                ur = ease_out_cubic(ramp(t, self.range_t if self.range_t is not None else self.fill_t, 0.6))
                if u > 0:
                    S = skia.Rect.MakeLTRB(T.left() + 3, self.y_of(lo * u), T.right() - 3, T.bottom())
                    c.drawRect(S, paint(SAND, 0.92 * a))
                if ur > 0:
                    B = skia.Rect.MakeLTRB(T.left() + 3, self.y_of(hi), T.right() - 3, self.y_of(lo))
                    c.drawRect(B, paint(SAND, 0.28 * a * ur))
                    p = paint(SAND_LT, 0.6 * a * ur, stroke=3); p.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
                    c.drawRect(B, p)
            else:
                v = min(val, self.cap) * u
                if v > 0:
                    S = skia.Rect.MakeLTRB(T.left() + 3, self.y_of(v), T.right() - 3, T.bottom())
                    if style == "alt":
                        c.drawRect(S, paint(SAND_SPENT, 0.95 * a))
                    else:
                        c.drawRect(S, _vgrad(S.left(), 0, S.right(), 0, [_mix(SAND, (90, 60, 20), 0.2), _mix(SAND, (255, 240, 200), 0.15), SAND], None, a))
                    if val >= self.cap and u >= 1:
                        c.drawLine(S.left(), S.top(), S.right(), S.top(), paint((255, 240, 200), 0.8 * a, stroke=4))
            if style == "alt":
                p = paint(GLASS, 0.6 * a, stroke=4); p.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
                c.drawRect(T, p)
            else:
                c.drawRect(T, paint(GLASS, 0.42 * a, stroke=3))


class NotchRuler(Item):
    """An oak ruler with n notches; the notches light gold one by one between t0 and t1 (counting). labels = {index:
    text} written under their notches. (x0, x1) the first and last notch, y = the ruler's top edge."""
    z = 32

    def __init__(self, x0, x1, y, n, t_in, t0, t1, labels=None, label_size=84, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.n, self.t0, self.t1 = x0, x1, y, n, t0, t1
        self.labels, self.ls = labels or {}, label_size

    def xi(self, i):
        return self.x0 + (self.x1 - self.x0) * i / max(1, self.n - 1)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y - 300, self.x1 + 400, self.y + 400)

    def cues(self):
        return [("tick", self.t0, 0.22, {"dur": self.t1 - self.t0})] if self.sfx else []

    def texts_for_check(self, res, t=None):
        return [(s, self.ls, "cond", (self.xi(i), self.y + 140 + self.ls)) for i, s in self.labels.items()]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeLTRB(self.x0 - 160, self.y, self.x1 + 160, self.y + 130)
        drop(c, R, 0.4 * a, 34, 16)
        draw_oak(c, R, a=a, tile=1800.0)
        c.drawRect(R, paint(OAK_DK, 0.8 * a, stroke=5))
        k = (t - self.t0) / max(1e-6, self.t1 - self.t0) * self.n
        for i in range(self.n):
            x = self.xi(i)
            lit = clamp(k - i)
            L = 80 if (i % 5 == 0 or i == self.n - 1) else 48
            c.drawLine(x, self.y, x, self.y + L, paint(_mix((80, 56, 30), SAND, lit), a, stroke=10 if lit > 0 else 7))
            if lit > 0:
                c.drawCircle(x, self.y - 40, 14, paint(SAND, a * lit))
        for i, s in self.labels.items():
            draw_text(c, res, s, self.xi(i), self.y + 140 + self.ls, self.ls, "cond", CREAM, a, 0.04, "center")


class Pour(Item):
    """A stream of sand falling from a to b over dur (a year's withdrawal measured out): a falling line with grains."""
    z = 33

    def __init__(self, a, b, t_in, dur=0.9, width=10, t_out=None, z=None, sfx=True, rgb=SAND):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.dur, self.wd, self.rgb = a, b, dur, width, rgb

    def visible(self, t):
        return self.t_in - 0.01 <= t < self.t_in + self.dur + 0.5

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.a, self.b
        return skia.Rect.MakeLTRB(min(x0, x1) - 300, min(y0, y1) - 300, max(x0, x1) + 300, max(y0, y1) + 300)

    def cues(self):
        return [("sand", self.t_in, 0.3, {"dur": self.dur})] if self.sfx else []

    def _pt(self, u):
        (x0, y0), (x1, y1) = self.a, self.b
        return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u * u

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or u >= 1:
            return
        head = min(1.0, u * 3)
        tail = max(0.0, (u - 0.66) * 3)
        p = skia.Path()
        N = 24
        for j in range(N + 1):
            s = tail + (head - tail) * j / N
            x, y = self._pt(s)
            p.moveTo(x, y) if j == 0 else p.lineTo(x, y)
        c.drawPath(p, paint(self.rgb, 0.95, stroke=self.wd))
        for j in range(12):
            s = tail + (head - tail) * _hash(j * 3.1 + int(t * 30) * 0.17)
            x, y = self._pt(s)
            c.drawCircle(x + (self.wd * 1.6) * (_hash(j * 7.7 + t) - 0.5), y, self.wd * 0.32, paint(self.rgb, 0.8))


class PctGrid(Item):
    """A grid of small measuring tubes, each filled to a share 0..100 (the Trinity table): rows = mixes, cols = rates.
    PctGrid(x0, y0, values=[[...]], t_in, fill_t, cell_w=300, cell_h=230, tube_w=64, hi_col=None, hi_t=None,
            show_vals=(col,...) values written beside those columns' tubes, val_t)
    (x0, y0) = the top-left cell's centre."""
    z = 30

    def __init__(self, x0, y0, values, t_in, fill_t, cell_w=300, cell_h=230, tube_w=64, tube_h=None, hi_col=None,
                 hi_t=None, show_vals=(), val_t=None, val_size=84, stagger=0.02, t_out=None, z=None, sfx=True, dim_t=None,
                 tray=None):
        super().__init__(t_in, t_out, z, sfx)
        self.tray = tray
        self.x0, self.y0, self.values, self.cw, self.ch = x0, y0, values, cell_w, cell_h
        self.tw, self.th = tube_w, tube_h or cell_h * 0.80
        self.fill_t, self.hi_col, self.hi_t, self.show_vals, self.val_t, self.vs = fill_t, hi_col, hi_t, set(show_vals), val_t, val_size
        self.stagger, self.dim_t = stagger, dim_t

    def cell(self, r, k):
        return self.x0 + k * self.cw, self.y0 + r * self.ch

    def bounds(self, res):
        nr, nc = len(self.values), len(self.values[0])
        R = skia.Rect.MakeLTRB(self.x0 - self.cw, self.y0 - self.ch, self.x0 + nc * self.cw, self.y0 + nr * self.ch)
        if self.tray:
            R = skia.Rect.MakeLTRB(min(R.left(), self.tray[0]) - 100, min(R.top(), self.tray[1]) - 100,
                                   max(R.right(), self.tray[2]) + 100, max(R.bottom(), self.tray[3]) + 100)
        return R

    def cues(self):
        return [("tick", self.fill_t, 0.22, {"dur": 0.8})] if self.sfx else []

    def _vx(self, x):
        return x + self.tw / 2 + 24

    def texts_for_check(self, res, t=None):
        out = []
        if self.val_t is None or (t is not None and t < self.val_t):
            return out
        for r, row in enumerate(self.values):
            for k, v in enumerate(row):
                if k in self.show_vals:
                    x, y = self.cell(r, k)
                    s = f"{v}%"
                    w = kit.text_width(res, s, self.vs, "condb", 0.02)
                    out.append((s, self.vs, "condb", (self._vx(x) + w / 2, y + self.vs * 0.35)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        if self.tray:
            l_, t_, r_, b_ = self.tray
            Rt = skia.Rect.MakeLTRB(l_, t_, r_, b_)
            drop(c, Rt, 0.45 * a, 50, 26)
            draw_oak(c, Rt, a=a, tile=2000.0)
            c.drawRect(Rt.makeInset(50, 50), paint(PANEL_DK, 0.92 * a))
            c.drawRect(Rt.makeInset(50, 50), paint(OAK_DK, 0.8 * a, stroke=6))
        hv = ease_out_cubic(ramp(t, self.hi_t, 0.4)) if self.hi_t is not None else 0.0
        if self.hi_col is not None and hv > 0:
            x, _ = self.cell(0, self.hi_col)
            R = skia.Rect.MakeLTRB(x - self.cw * 0.48, self.y0 - self.ch * 0.56, x + self.cw * 0.48,
                                   self.y0 + (len(self.values) - 0.44) * self.ch)
            c.drawRRect(skia.RRect.MakeRectXY(R, 30, 30), paint(SAND, 0.10 * hv * a))
            c.drawRRect(skia.RRect.MakeRectXY(R, 30, 30), paint(SAND_LT, 0.85 * hv * a, stroke=8))
        dim = ramp(t, self.dim_t, 0.4) if self.dim_t is not None else 0.0
        for r, row in enumerate(self.values):
            for k, v in enumerate(row):
                x, y = self.cell(r, k)
                aa = a * (1 - 0.55 * dim * (0 if k == self.hi_col else 1))
                T = skia.Rect.MakeLTRB(x - self.tw / 2, y - self.th / 2, x + self.tw / 2, y + self.th / 2)
                c.drawRect(T, paint(GLASS, 0.08 * aa))
                u = ease_out_cubic(ramp(t, self.fill_t + self.stagger * (r * len(row) + k), 0.5))
                lv = v / 100.0 * u
                if lv > 0:
                    S = skia.Rect.MakeLTRB(T.left() + 3, T.bottom() - (T.height() - 6) * lv - 3, T.right() - 3, T.bottom() - 3)
                    c.drawRect(S, paint(_mix(SAND, (130, 120, 100), 0.0 if v >= 90 else 0.15), aa))
                c.drawRect(T, paint(GLASS, 0.45 * aa, stroke=3))
                if k in self.show_vals and self.val_t is not None:
                    va = aa * ramp(t, self.val_t + 0.04 * r, 0.3)
                    if va > 0:
                        draw_text(c, res, f"{v}%", self._vx(x), y + self.vs * 0.35, self.vs, "condb", SAND_LT, va, 0.02, "left")


class RecPage(Item):
    """A typeset RECREATION page (Libre Caslon on off-white paper): a header (the journal and date), a title, grey rows
    standing in for the rest of the page (never filler words), the real sentences in `lines` (wrapped by the caller)
    from row `at`, each highlighted in pale gold at its time (hi = [(line_index, t)]). footer = RECREATION + source.
    (x, y) = centre. RecPage(x, y, w, h, t_in, lines, size=74, header='', title='', footer='', hi=(), at=2, rows=12)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, lines, size=74, header="", title="", footer="", hi=(), at=2, rows=12, rot=0.0,
                 lead=1.5, hsize=62, tsize=None, t_out=None, z=None, sfx=True, hi_dur=0.45, italic_lines=()):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.size = x, y, w, h, list(lines), size
        self.header, self.title, self.footer, self.hi, self.at, self.rows, self.rot = header, title, footer, list(hi), at, rows, rot
        self.lead, self.hs, self.hi_dur = lead, hsize, hi_dur
        self.ts = tsize or size * 1.25

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - m, self.y - m, 2 * m, 2 * m)

    def cues(self):
        return [("pencil", t, 0.3, {}) for (_, t) in self.hi] if self.sfx else []

    def _L(self):
        return -self.w / 2 + self.w * 0.08

    def _top(self):
        return -self.h / 2 + self.hs * 2.6 + (self.ts * 1.5 if self.title else 0)

    def row_y(self, i):
        return self._top() + self.size * 1.2 + i * self.lead * self.size

    def texts_for_check(self, res, t=None):
        out, L = [], self._L()
        if self.header:
            w = kit.text_width(res, self.header, self.hs, "cond", 0.06)
            out.append((self.header, self.hs, "cond", (self.x + L + w / 2, self.y - self.h / 2 + self.hs * 1.7)))
        if self.title:
            w = kit.text_width(res, self.title, self.ts, "serifb", 0.0)
            out.append((self.title, self.ts, "serifb", (self.x + L + w / 2, self.y - self.h / 2 + self.hs * 2.6 + self.ts)))
        for i, s in enumerate(self.lines):
            w = kit.text_width(res, s, self.size, "serif", 0.0)
            out.append((s, self.size, "serif", (self.x + L + w / 2, self.y + self.row_y(self.at + i))))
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
            draw_text(c, res, self.header, L, -self.h / 2 + self.hs * 1.7, self.hs, "cond", MUTE, a, 0.06, "left")
            c.drawLine(L, -self.h / 2 + self.hs * 2.2, Rr, -self.h / 2 + self.hs * 2.2, paint(MUTE, 0.5 * a, stroke=4))
        if self.title:
            draw_text(c, res, self.title, L, -self.h / 2 + self.hs * 2.6 + self.ts, self.ts, "serifb", INK, a, 0.0, "left")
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
                        wl = kit.text_width(res, s.rstrip(), self.size, "serif", 0.0)
                        c.drawRect(skia.Rect.MakeLTRB(L - 12, yb - self.size * 0.80, L - 12 + (wl + 24) * u, yb + self.size * 0.26),
                                   paint(HILITE, 0.95 * a))
                draw_text(c, res, s, L, yb, self.size, "serif", INK, a, 0.0, "left")
            else:
                ln = (Rr - L) * (0.55 + 0.4 * _hash(r * 7.3 + self.w))
                c.drawRect(skia.Rect.MakeLTRB(L, yb - self.size * 0.44, L + ln, yb - self.size * 0.16), paint((196, 190, 176), 0.85 * a))
        if self.footer:
            draw_text(c, res, self.footer, L, self.h / 2 - self.hs * 0.9, self.hs, "cond", MUTE, a, 0.04, "left")
        c.restore()


class OakLedge(Item):
    """A narrow oak ledge fixed to the green panel on two brass brackets (a second level inside a bay).
    OakLedge(x0, x1, y, t_in, depth=46): y = its top surface (things stand on it)."""
    z = 20

    def __init__(self, x0, x1, y, t_in, depth=46.0, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x0, self.x1, self.y, self.d = x0, x1, y, depth

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 200, self.x1 + 200, self.y + 400)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeLTRB(self.x0, self.y, self.x1, self.y + self.d)
        c.drawRect(skia.Rect.MakeLTRB(self.x0, self.y + self.d, self.x1, self.y + self.d + 120),
                   _vgrad(0, self.y + self.d, 0, self.y + self.d + 120, [(0, 0, 0, 0.45 * a), (0, 0, 0, 0.0)]))
        for bx in (self.x0 + 160, self.x1 - 160):
            # a small brass shelf bracket: a plate screwed to the wall and a strut up to the ledge
            Rp = skia.Rect.MakeLTRB(bx - 14, self.y + self.d, bx + 14, self.y + self.d + 100)
            c.drawRect(Rp.makeOffset(-10, 12), paint(SH, 0.35 * a, blur=8))
            c.drawRect(Rp, paint(BRASS, a)); c.drawRect(Rp, paint(BRASS_DK, 0.8 * a, stroke=3))
            sp = paint(BRASS, a, stroke=12); sp.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawLine(bx, self.y + self.d + 90, bx + (60 if bx < (self.x0 + self.x1) / 2 else -60), self.y + self.d + 4, sp)
            c.drawCircle(bx, self.y + self.d + 30, 5, paint(BRASS_DK, a)); c.drawCircle(bx, self.y + self.d + 75, 5, paint(BRASS_DK, a))
        draw_oak(c, R, a=a, tile=1800.0)
        c.drawRect(skia.Rect.MakeLTRB(self.x0, self.y - 10, self.x1, self.y + 4), paint(OAK_LT, 0.8 * a))


class Disclaimer(Item):
    """The money sections' honesty line, fixed in the FRAME (not the world): one line at the top right, 3.3-5.3 % from the
    top (FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · PAST RESULTS DON'T GUARANTEE FUTURE RETURNS), 20 px caps at 1080p,
    cream at 80 %. World content stays below 7 % from the top, so they never meet. Not in the layout checks."""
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
        draw_text(c, res, self.text, W * self.rf + 2, y + 2, fs, "cond", (0, 0, 0), 0.45 * a, 0.05, "right")
        draw_text(c, res, self.text, W * self.rf, y, fs, "cond", CREAM, 0.82 * a, 0.05, "right")
        c.restore()


# ===================================================================== stage-2 items (chapters II-III, 30 Dec 2026)

def _keyed(keys, t, ease=True):
    """value of piecewise keys [(t, v)] at t (eased between keys, held outside)"""
    if not keys:
        return 0.0
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t < t1:
            u = (t - t0) / max(1e-6, t1 - t0)
            return v0 + (v1 - v0) * (ease_in_out(u) if ease else clamp(u))
    return keys[-1][1]


def _engraved(c, res, text, x, y, size, a, font="fig", align="center"):
    """type cut into brass: a dark fill with a light lower lip"""
    draw_text(c, res, text, x + 2, y + 3, size, font, (255, 232, 170), 0.45 * a, 0.0, align)
    draw_text(c, res, text, x, y, size, font, (84, 58, 18), 0.95 * a, 0.0, align)


class BrassWeight(Item):
    """A heavy brass block standing on a surface with a fraction engraved on its face (top over bottom). turn_t turns it
    UPSIDE DOWN (it lifts, rolls over 180° and sets down again over dur): the engraved figures stay upright and ride with
    the block, so top and bottom swap places (4 over 100 becomes 100 over 4). glow_t: a gold halo as the result lands.
    BrassWeight(x, yb, w, h, t_in, top, bot, turn_t=None, dur=0.75, size=None, glow_t=None)"""
    z = 36

    def __init__(self, x, yb, w, h, t_in, top, bot, turn_t=None, dur=0.75, size=None, glow_t=None, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.yb, self.w, self.h, self.top, self.bot = x, yb, w, h, top, bot
        self.turn_t, self.dur, self.size, self.glow_t = turn_t, dur, size or h * 0.30, glow_t

    def bounds(self, res):
        R = math.hypot(self.w, self.h)
        return skia.Rect.MakeLTRB(self.x - R, self.yb - R * 1.4, self.x + R, self.yb + 200)

    def cues(self):
        return [("slide", self.turn_t, 0.35, {"dur": self.dur})] if (self.sfx and self.turn_t) else []

    def texts_for_check(self, res, t=None):
        u = ease_in_out(ramp(t if t is not None else 0.0, self.turn_t, self.dur)) if self.turn_t is not None else 0.0
        if 0.02 < u < 0.98:
            return []
        a, b = (self.top, self.bot) if u < 0.5 else (self.bot, self.top)
        cy = self.yb - self.h / 2
        d = 0.22 * self.h
        return [(a, self.size, "fig", (self.x, cy - d + self.size * 0.35)), (b, self.size, "fig", (self.x, cy + d + self.size * 0.35))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, yb, w, h = self.x, self.yb, self.w, self.h
        u = ease_in_out(ramp(t, self.turn_t, self.dur)) if self.turn_t is not None else 0.0
        ang = 180.0 * u
        lift = math.sin(math.pi * u) * (math.hypot(w, h) / 2 - h / 2 + 30)
        cx, cy = x, yb - h / 2 - lift
        # its shadow on the ledge (smaller while it is lifted)
        k = 1 - 0.35 * math.sin(math.pi * u)
        c.drawOval(skia.Rect.MakeLTRB(x - w * 0.62 * k - 30, yb - 22, x + w * 0.45 * k - 30, yb + 16), paint(SH, 0.45 * a, blur=18))
        if self.glow_t is not None:
            g = max(0.0, 1 - abs(t - self.glow_t - 0.35) / 0.7)
            if g > 0:
                c.drawCircle(cx, cy, w * 0.75, paint(SAND, 0.28 * g * a, blur=w * 0.35))
        c.save(); c.translate(cx, cy); c.rotate(ang)
        R = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        rr = skia.RRect.MakeRectXY(R, 34, 34)
        path = skia.Path(); path.addRRect(rr)
        c.restore()
        m = skia.Matrix(); m.setTranslate(cx, cy); m.preRotate(ang)
        P = skia.Path(path); P.transform(m)
        # the body: brass, lit from above in SCREEN space whichever way up it is
        bb = P.computeTightBounds()
        c.drawPath(P, _vgrad(0, bb.top(), 0, bb.bottom(), [(242, 206, 120), BRASS, (150, 108, 44)], [0, 0.45, 1], a))
        c.save(); c.clipPath(P, skia.ClipOp.kIntersect, True)
        c.drawRect(bb, _vgrad(bb.left(), 0, bb.right(), 0, [(255, 240, 200, 0.18), (0, 0, 0, 0.0), (40, 20, 0, 0.22)], [0, 0.5, 1], a))
        c.restore()
        c.drawPath(P, paint(BRASS_DK, 0.9 * a, stroke=6))
        # a bevelled face inset and the engraved fraction bar (both ride with the block)
        c.save(); c.translate(cx, cy); c.rotate(ang)
        F_ = skia.Rect.MakeLTRB(-w / 2 + 34, -h / 2 + 34, w / 2 - 34, h / 2 - 34)
        c.drawRRect(skia.RRect.MakeRectXY(F_, 20, 20), paint((120, 84, 30), 0.55 * a, stroke=4))
        c.drawRRect(skia.RRect.MakeRectXY(F_.makeOffset(2, 3), 20, 20), paint((255, 232, 170), 0.30 * a, stroke=3))
        bp = paint((84, 58, 18), 0.95 * a, stroke=12)
        c.drawLine(-w * 0.30, 0, w * 0.30, 0, bp)
        c.drawLine(-w * 0.30 + 2, 4, w * 0.30 + 2, 4, paint((255, 232, 170), 0.35 * a, stroke=4))
        c.restore()
        # the figures stay upright and ride with the block: top <-> bottom swap places as it rolls over
        d = 0.22 * h
        ra = math.radians(ang)
        for txt, sy in ((self.top, -1), (self.bot, 1)):
            px, py = cx - math.sin(ra) * sy * d, cy + math.cos(ra) * sy * d
            _engraved(c, res, txt, px, py + self.size * 0.35, self.size, a)


class FlipCard(Item):
    """A cream card in a brass holder lying FACE DOWN (its back: a fine linen weave and a brass '?') until flip_t, when
    it turns over (over 0.5 s) to show its face: a Card (title; subs lit at lit_t). (x, y) = the card's LEFT-CENTRE.
    FlipCard(x, y, w, h, t_in, flip_t, title, subs=(), lit_t=None, **Card kwargs)"""
    z = 40

    def __init__(self, x, y, w, h, t_in, flip_t, title, subs=(), lit_t=None, t_out=None, z=None, sfx=True, **k):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.flip_t = x, y, w, h, flip_t
        self.card = Card(x, y, w, h, t_in, lit_t if lit_t is not None else flip_t, title, subs, sfx=False, **k)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - self.h, self.w + 600, self.h * 2)

    def cues(self):
        out = [("slide", self.flip_t, 0.35, {})] if self.sfx else []
        if self.sfx and self.card.lit_t is not None and self.card.lit_t > self.flip_t + 0.3:
            out.append(("pop", self.card.lit_t, 0.3, {}))
        return out

    def texts_for_check(self, res, t=None):
        if t is not None and t < self.flip_t + 0.25:
            return [("?", self.h * 0.6, "fig", (self.x + self.w / 2, self.y + self.h * 0.2))]
        return self.card.texts_for_check(res, t)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        u = ramp(t, self.flip_t, 0.5)
        sx = abs(math.cos(math.pi * u))
        cx = self.x + self.w / 2
        c.save(); c.translate(cx, self.y); c.scale(max(sx, 0.02), 1.0 + 0.04 * math.sin(math.pi * u)); c.translate(-cx, -self.y)
        if u < 0.5:
            R = skia.Rect.MakeXYWH(self.x, self.y - self.h / 2, self.w, self.h)
            draw_card(c, R, a, 0.85)
            pp = skia.Paint(); pp.setAlphaf(0.55 * a)
            _tile(c, linen_tex(), R.makeInset(30, 30), 300.0, pp)
            c.drawRect(R.makeInset(30, 30), paint(BRASS_DK, 0.5 * a, stroke=4))
            c.drawCircle(cx, self.y, self.h * 0.30, paint(BRASS, 0.9 * a))
            c.drawCircle(cx, self.y, self.h * 0.30, paint(BRASS_DK, 0.9 * a, stroke=5))
            _engraved(c, res, "?", cx, self.y + self.h * 0.13, self.h * 0.36, a)
        else:
            self.card.draw(c, res, t)
        c.restore()


class DashSlots(Item):
    """Dashed outlines of EMPTY hourglasses (places where a year of spending would be, with nothing in them), drawn on
    one after another from t_in (stagger s). DashSlots(xs, yb, w, h, t_in, stagger=0.08, rgb=SAND_LT)"""
    z = 31

    def __init__(self, xs, yb, w, h, t_in, stagger=0.08, rgb=SAND_LT, t_out=None, z=None, sfx=True, alpha=0.9):
        super().__init__(t_in, t_out, z, sfx)
        self.xs, self.yb, self.w, self.h, self.stagger, self.rgb, self.alpha = list(xs), yb, w, h, stagger, rgb, alpha

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.xs) - self.w - 100, self.yb - self.h - 100, max(self.xs) + self.w + 100, self.yb + 100)

    def cues(self):
        return [("pencil", self.t_in, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a0 = self.fade(t) * self.alpha
        if a0 <= 0:
            return
        cap = 0.08 * self.h
        for k, x in enumerate(self.xs):
            u = ease_out_cubic(ramp(t, self.t_in + self.stagger * k, 0.35))
            if u <= 0:
                continue
            a = a0 * u
            p = paint(self.rgb, a, stroke=max(3.0, 0.035 * self.w)); p.setPathEffect(skia.DashPathEffect.Make([16, 11], 0))
            tp, bp, yn = _bulb_paths(x, self.yb - self.h + cap, self.yb - cap, self.w)
            c.drawPath(tp, p); c.drawPath(bp, p)
            for (y0, y1) in ((self.yb - self.h, self.yb - self.h + cap), (self.yb - cap, self.yb)):
                c.drawRect(skia.Rect.MakeLTRB(x - self.w / 2, y0, x + self.w / 2, y1), p)


class YearRuler(NotchRuler):
    """NotchRuler whose notches light at their own times (lit_times[i], None = never): a year strip kept in step with the
    glasses being emptied above or below it."""

    def __init__(self, x0, x1, y, n, t_in, lit_times, labels=None, label_size=84, t_out=None, z=None, sfx=False):
        super().__init__(x0, x1, y, n, t_in, 0.0, 1.0, labels, label_size, t_out, z, sfx)
        self.lit_times = list(lit_times) + [None] * (n - len(lit_times))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeLTRB(self.x0 - 120, self.y, self.x1 + 120, self.y + 100)
        drop(c, R, 0.4 * a, 30, 14)
        draw_oak(c, R, a=a, tile=1800.0)
        c.drawRect(R, paint(OAK_DK, 0.8 * a, stroke=5))
        for i in range(self.n):
            x = self.xi(i)
            tl = self.lit_times[i]
            lit = ramp(t, tl, 0.15) if tl is not None else 0.0
            L = 64 if (i % 5 == 4 or i == 0) else 40
            c.drawLine(x, self.y, x, self.y + L, paint(_mix((80, 56, 30), SAND, lit), a, stroke=10 if lit > 0 else 7))
            if lit > 0:
                c.drawCircle(x, self.y - 34, 13, paint(SAND, a * lit))
        for i, s in self.labels.items():
            draw_text(c, res, s, self.xi(i), self.y + 110 + self.ls, self.ls, "cond", CREAM, a, 0.04, "center")

    def texts_for_check(self, res, t=None):
        return [(s, self.ls, "cond", (self.xi(i), self.y + 110 + self.ls)) for i, s in self.labels.items()]


class HTube(Item):
    """A graduated measuring tube LYING on its side in two oak chocks, closed at the LEFT: its sand runs in from the
    left to a value (keys [(t, value)], in units, ppu px per unit). Ticks every `minor` units along the top (major every
    `major`). (x0, yc) = the inside of the closed end and the tube's centre line; cap = its length in units.
    HTube(x0, yc, h, cap, ppu, t_in, keys, minor=1, major=5, goal=None, sand=SAND)"""
    z = 30

    def __init__(self, x0, yc, h, cap, ppu, t_in, keys=((0.0, 0.0),), minor=1, major=5, goal=None, sand=SAND, t_out=None,
                 z=None, sfx=True, chocks=True, glow_t=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.yc, self.h, self.cap, self.ppu, self.keys = x0, yc, h, cap, ppu, sorted(keys)
        self.minor, self.major, self.goal, self.sand, self.chocks, self.glow_t = minor, major, goal, sand, chocks, glow_t

    def xv(self, v):
        return self.x0 + v * self.ppu

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.yc - self.h - 200, self.xv(self.cap) + 200, self.yc + self.h + 200)

    def cues(self):
        out = []
        if self.sfx:
            for (t0, v0), (t1, v1) in zip(self.keys, self.keys[1:]):
                if abs(v1 - v0) > 0.01 and t0 > 0.1:
                    out.append(("sand", t0, 0.2, {"dur": t1 - t0}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x0, yc, h = self.x0, self.yc, self.h
        x1 = self.xv(self.cap) + 30
        T = skia.Rect.MakeLTRB(x0 - 24, yc - h / 2, x1, yc + h / 2)
        c.drawRRect(skia.RRect.MakeRectXY(T.makeOffset(-18, 26), h / 2, h / 2), paint(SH, 0.30 * a, blur=16))
        if self.chocks == "clips":                       # two brass clips holding it to the wall
            for cxk in (x0 + 0.10 * (x1 - x0), x0 + 0.90 * (x1 - x0)):
                Rk = skia.Rect.MakeLTRB(cxk - 26, yc - h / 2 - 22, cxk + 26, yc + h / 2 + 22)
                c.drawRect(Rk.makeOffset(-10, 14), paint(SH, 0.35 * a, blur=8))
        elif self.chocks:
            for cxk in (x0 + 0.12 * (x1 - x0), x0 + 0.88 * (x1 - x0)):
                Rk = skia.Rect.MakeLTRB(cxk - 70, yc + h * 0.18, cxk + 70, yc + h / 2 + 34)
                c.drawRRect(skia.RRect.MakeRectXY(Rk, 10, 10), paint(OAK, a))
                c.drawRect(skia.Rect.MakeLTRB(Rk.left(), Rk.bottom() - 10, Rk.right(), Rk.bottom()), paint(OAK_DK, 0.7 * a))
        c.drawRRect(skia.RRect.MakeRectXY(T, h / 2, h / 2), paint(GLASS, 0.10 * a))
        v = _keyed(self.keys, t)
        if v > 0.001:
            xe = self.xv(min(v, self.cap))
            S = skia.Rect.MakeLTRB(x0 - 18, yc - h / 2 + 5, xe, yc + h / 2 - 5)
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(T.makeInset(4, 4), h / 2 - 4, h / 2 - 4), skia.ClipOp.kIntersect, True)
            c.drawRect(S, _vgrad(0, S.top(), 0, S.bottom(), [_mix(self.sand, (255, 240, 200), 0.18), self.sand, _mix(self.sand, (90, 60, 20), 0.25)], None, a))
            c.drawLine(xe, S.top(), xe, S.bottom(), paint(_mix(self.sand, (255, 240, 200), 0.45), a, stroke=5))
            c.restore()
            if self.glow_t is not None:
                g = max(0.0, 1 - abs(t - self.glow_t - 0.3) / 0.6)
                if g > 0:
                    c.drawRect(S.makeOutset(20, 20), paint(SAND, 0.22 * g * a, blur=30))
        # graduations along the top
        k = 0
        while k * self.minor <= self.cap + 1e-9:
            val = k * self.minor
            xx = self.xv(val)
            big = abs(val / self.major - round(val / self.major)) < 1e-6
            L = 0.34 * h if big else 0.18 * h
            c.drawLine(xx, yc - h / 2, xx, yc - h / 2 + L, paint((255, 255, 255), 0.55 * a, stroke=4 if big else 3))
            k += 1
        if self.goal is not None:
            xg = self.xv(self.goal)
            p = paint(SAND_LT, 0.85 * a, stroke=6); p.setPathEffect(skia.DashPathEffect.Make([16, 10], 0))
            c.drawLine(xg, yc - h / 2 - 30, xg, yc + h / 2 + 30, p)
        c.drawRRect(skia.RRect.MakeRectXY(T, h / 2, h / 2), paint(GLASS, 0.5 * a, stroke=4))
        c.drawLine(x0, yc - h * 0.30, x1 - h * 0.4, yc - h * 0.30, paint((255, 255, 255), 0.22 * a, stroke=max(3, 0.07 * h)))
        Rc = skia.Rect.MakeLTRB(x0 - 50, yc - h / 2 - 8, x0 - 6, yc + h / 2 + 8)       # the oak stopper at the closed end
        c.drawRRect(skia.RRect.MakeRectXY(Rc, 10, 10), paint(OAK, a))
        if self.chocks == "clips":
            for cxk in (x0 + 0.10 * (x1 - x0), x0 + 0.90 * (x1 - x0)):
                Rk = skia.Rect.MakeLTRB(cxk - 26, yc - h / 2 - 22, cxk + 26, yc + h / 2 + 22)
                c.drawRoundRect(Rk, 8, 8, paint(BRASS, a, stroke=10))
                c.drawCircle(cxk, yc - h / 2 - 22, 9, paint(BRASS_DK, a))


class ReturnStrip(Item):
    """A strip of yearly RETURN cards standing in a row on a ledge (one card per year, in a given order): a gold bar UP
    for a gain, a pale bar DOWN for a loss (length ∝ the return); wide cards carry their figure (labels[i]), readable from
    lab_t[i]. Before face_t the cards show their backs, then turn face-up in a wave. order_keys [(t, order)]: from t the
    cards slide (arcing) to the slots of `order` (a list of card ids, left to right). cursor [(t, card)] lights a card (the
    current year) from t; dim [(t, card)] dims a card from t (a year never reached). run = (text, lit_t, ids): a label
    over a run of cards (it rides with them). values2 = (t, values): the bars change to new values at t.
    ReturnStrip(x0, ybase, values, widths, h, t_in, ...): x0 = the left end, ybase = the cards' bottom edge."""
    z = 38

    def __init__(self, x0, ybase, values, widths, h, t_in, gap=10.0, labels=None, lab_t=None, face_t=None, order=None,
                 order_keys=(), cursor=(), dim=(), run=None, bar_k=None, label_size=84, run_size=84, values2=None,
                 lift=110.0, swap_dur=0.9, t_out=None, z=None, sfx=True, mid=0.55, steady=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.yb, self.vals, self.wd, self.h, self.gap = x0, ybase, list(values), list(widths), h, gap
        n = len(values)
        self.labels = labels or [""] * n
        self.lab_t = lab_t if lab_t is not None else [t_in] * n
        self.face_t = face_t
        self.order0 = list(order) if order is not None else list(range(n))
        self.order_keys = list(order_keys)
        self.cursor, self.dim, self.run = list(cursor), list(dim), run
        self.bar_k = bar_k or (0.40 * h / max(abs(v) for v in values))
        self.ls, self.rs, self.values2, self.lift, self.swap_dur, self.mid = label_size, run_size, values2, lift, swap_dur, mid
        self.steady = steady

    def _slots(self, order):
        xs, x = {}, self.x0
        for cid in order:
            xs[cid] = x + self.wd[cid] / 2
            x += self.wd[cid] + self.gap
        return xs

    def width(self):
        return sum(self.wd) + self.gap * (len(self.wd) - 1)

    def pos(self, cid, t):
        """card centre x and lift (y offset) at t"""
        xs = self._slots(self.order0)
        x, dy = xs[cid], 0.0
        for (tk, order) in self.order_keys:
            nx = self._slots(order)[cid]
            u = ramp(t, tk, self.swap_dur)
            if u <= 0:
                break
            e = ease_in_out(u)
            dist = abs(nx - x)
            dy = -math.sin(math.pi * u) * min(self.lift * 1.6, self.lift * (0.4 + dist / 1500.0)) * (1 if (cid % 2 == 0) else 0.7)
            x = x + (nx - x) * e
            if u >= 1:
                dy = 0.0
        return x, dy

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.yb - self.h - self.lift * 2 - 300, self.x0 + self.width() + 300, self.yb + 200)

    def cues(self):
        out = []
        if self.sfx and self.face_t is not None and self.face_t > 0.1:
            out.append(("slide", self.face_t, 0.25, {"dur": 0.6}))
        if self.sfx:
            for (tk, _) in self.order_keys:
                out.append(("slide", tk, 0.3, {"dur": self.swap_dur}))
            for (tk, _) in self.cursor:
                out.append(("tick", tk, 0.12, {}))
        return out

    def _val(self, cid, t):
        v = self.vals[cid]
        if self.values2 is not None:
            t2, v2 = self.values2
            v = v + (v2[cid] - v) * ease_out_cubic(ramp(t, t2 + 0.03 * cid, 0.45))
        return v

    def _run_xy(self, t):
        text, lt, ids = self.run
        xs = [self.pos(i, t)[0] for i in ids]
        l = min(x - self.wd[i] / 2 for x, i in zip(xs, ids)); r = max(x + self.wd[i] / 2 for x, i in zip(xs, ids))
        return text, (l + r) / 2, l, r

    def texts_for_check(self, res, t=None):
        t = 1e9 if t is None else t
        out = []
        moving = any(0 < ramp(t, tk, self.swap_dur) < 1 for (tk, _) in self.order_keys)
        if moving:
            return out
        for cid, s in enumerate(self.labels):
            if s and t >= self.lab_t[cid] and (self.face_t is None or t >= self.face_t + 0.3):
                x, _ = self.pos(cid, t)
                out.append((s, self.ls, "condb", (x, self.yb - self.h * 0.78 + self.ls * 0.35)))
        if self.run and t >= self.run[1]:
            text, cx, l, r = self._run_xy(t)
            out.append((text, self.rs, "condb", (cx, self.yb - self.h - 40)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        n = len(self.vals)
        cur = {}
        for (tk, cid) in self.cursor:
            if t >= tk:
                cur[cid] = tk
        last_cur = max(cur.items(), key=lambda kv: kv[1])[0] if cur else None
        dims = {cid for (tk, cid) in self.dim if t >= tk}
        dim_u = {cid: ramp(t, tk, 0.4) for (tk, cid) in self.dim}
        for cid in range(n):
            x, dy = self.pos(cid, t)
            w, h = self.wd[cid], self.h
            fu = 1.0 if self.face_t is None else ramp(t, self.face_t + 0.035 * cid, 0.4)
            sx = abs(math.cos(math.pi * fu)) if 0 < fu < 1 else 1.0
            face = fu >= 0.5
            aa = a * (1 - 0.55 * dim_u.get(cid, 0.0))
            R = skia.Rect.MakeLTRB(x - w / 2, self.yb - h + dy, x + w / 2, self.yb + dy)
            c.save(); c.translate(x, 0); c.scale(max(sx, 0.03), 1.0); c.translate(-x, 0)
            drop(c, R, 0.38 * aa, 22, 12)
            lit = cid in cur
            c.drawRect(R, paint(CARD if face else (206, 196, 172), aa))
            c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 252, 240, 0.10), (60, 50, 30, 0.10)], None, aa))
            if not face:
                pp = skia.Paint(); pp.setAlphaf(0.5 * aa)
                _tile(c, linen_tex(), R.makeInset(10, 10), 300.0, pp)
                c.drawRect(R.makeInset(10, 10), paint(BRASS_DK, 0.45 * aa, stroke=3))
            else:
                v = self._val(cid, t)
                ym = R.top() + h * self.mid
                bl = abs(v) * self.bar_k
                bw = min(w * 0.42, 60)
                c.drawLine(R.left() + 10, ym, R.right() - 10, ym, paint(MUTE, 0.6 * aa, stroke=3))
                if v >= 0:
                    B = skia.Rect.MakeLTRB(x - bw / 2, ym - bl, x + bw / 2, ym)
                    c.drawRect(B, _vgrad(B.left(), 0, B.right(), 0, [_mix(SAND, (90, 60, 20), 0.2), _mix(SAND, (255, 240, 200), 0.15), SAND], None, aa))
                else:
                    B = skia.Rect.MakeLTRB(x - bw / 2, ym, x + bw / 2, ym + bl)
                    c.drawRect(B, paint(SAND_SPENT, aa))
                    c.drawRect(B, paint(_mix(SAND_SPENT, INK, 0.4), 0.7 * aa, stroke=3))
                s = self.labels[cid]
                if s:
                    la = aa * ramp(t, self.lab_t[cid], 0.25)
                    if la > 0:
                        draw_text(c, res, s, x, R.top() + h * 0.22 + self.ls * 0.35, self.ls, "condb", INK, la, 0.02, "center")
            if lit:
                g = 1.0 if cid == last_cur else 0.55
                c.drawRect(R.makeOutset(8, 8), paint(SAND_LT, 0.95 * aa * g, stroke=9))
            else:
                c.drawRect(R, paint(CARD_SH, 0.8 * aa, stroke=3))
            c.restore()
        if self.steady is not None:
            sv, st_ = self.steady
            sa = a * ramp(t, st_, 0.3)
            if sa > 0:
                ym = self.yb - self.h + self.h * self.mid - sv * self.bar_k
                p = paint(CREAM, 0.85 * sa, stroke=6); p.setPathEffect(skia.DashPathEffect.Make([18, 12], 0))
                c.drawLine(self.x0 - 40, ym, self.x0 + self.width() + 40, ym, p)
        if self.run:
            text, lt, ids = self.run
            ra = a * ramp(t, lt, 0.3)
            if ra > 0:
                _, cx, l, r = self._run_xy(t)
                yy = self.yb - self.h - 40
                pb = paint(SAND_LT, ra, stroke=7)
                c.drawLine(l + 6, yy + 22, l + 6, yy + 8, pb); c.drawLine(r - 6, yy + 22, r - 6, yy + 8, pb)
                tw_ = kit.text_width(res, text, self.rs, "condb", 0.02)
                c.drawLine(l + 6, yy + 8, cx - tw_ / 2 - 30, yy + 8, pb); c.drawLine(cx + tw_ / 2 + 30, yy + 8, r - 6, yy + 8, pb)
                draw_text(c, res, text, cx, yy + self.rs * 0.35 - 0, self.rs, "condb", SAND_LT, ra, 0.02, "center")


class PotRack(Item):
    """THE POT as a rack of hourglasses (one glass = a fixed sum, e.g. $40,000): its level in glasses follows
    path [(t, level)] step by step (each change eased over `step` s). Slot i is full while i < level, part-full at the
    edge, SPENT (its sand run down to the bottom bulb, pale) once the level has fallen below it after it was full, else a
    GHOST (a place never filled). Slots fill left to right, bottom row first (rows stack upward by row_pitch).
    PotRack(x0, yb, n, cols, t_in, path, w, h, pitch, row_pitch, step=0.3, lit_t=None)"""
    z = 30

    def __init__(self, x0, yb, n, cols, t_in, path, w=90, h=180, pitch=104, row_pitch=None, step=0.3, lit_t=None,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.yb, self.n, self.cols, self.path = x0, yb, n, cols, sorted(path)
        self.w, self.h, self.pitch, self.row_pitch, self.step = w, h, pitch, row_pitch or h * 1.2, step
        self.lit_t = lit_t

    def pos(self, i):
        r, k = divmod(i, self.cols)
        return self.x0 + k * self.pitch, self.yb - r * self.row_pitch

    def bounds(self, res):
        nr = (self.n + self.cols - 1) // self.cols
        return skia.Rect.MakeLTRB(self.x0 - 300, self.yb - (nr - 1) * self.row_pitch - self.h - 300,
                                  self.x0 + self.cols * self.pitch + 300, self.yb + 300)

    def cues(self):
        out = []
        if self.sfx:
            for (t0, v0), (t1, v1) in zip(self.path, self.path[1:]):
                if v1 < v0 - 0.05:
                    out.append(("sand", t1, 0.18, {"dur": self.step}))
        return out

    def level(self, t):
        ps = self.path
        if t <= ps[0][0]:
            return ps[0][1], ps[0][1]
        lv, mx = ps[0][1], ps[0][1]
        prev = ps[0][1]
        for (tk, vk) in ps[1:]:
            if t < tk:
                break
            u = ease_in_out(ramp(t, tk, self.step))
            lv = prev + (vk - prev) * u
            mx = max(mx, lv)
            prev = vk
        return lv, mx

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        lv, mx = self.level(t)
        lu = 1.0 if self.lit_t is None else ease_out_cubic(ramp(t, self.lit_t, 0.5))
        for i in range(self.n):
            x, y = self.pos(i)
            full = clamp(lv - i)                       # share of glass i still full of money
            was = clamp(mx - i)                        # share it ever held
            if was <= 0.001:
                draw_glass(c, x, y, self.w, self.h, 0, 0, a * 0.9, ghost=1.0)
                continue
            draw_glass(c, x, y, self.w, self.h, full, max(0.0, was - full), a, ghost=1 - lu)


class KeyGlasses(Item):
    """Hourglasses whose top-bulb sand (what the money is worth) follows keys per glass [(t, level)]: a fall in price
    lowers every level at once; a sale empties a glass (or part of one). sold = [(t, i)]: glass i shows a dashed outline
    from t (sold at the low). KeyGlasses(xs, yb, w, h, t_in, keys=[[(t, level)], ...], sold=())"""
    z = 31

    def __init__(self, xs, yb, w, h, t_in, keys, sold=(), t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.xs, self.yb, self.w, self.h, self.keys, self.sold = list(xs), yb, w, h, [sorted(k) for k in keys], list(sold)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.xs) - self.w - 100, self.yb - self.h - 200, max(self.xs) + self.w + 100, self.yb + 100)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for i, x in enumerate(self.xs):
            lv = _keyed(self.keys[i], t)
            draw_glass(c, x, self.yb, self.w, self.h, lv, 0.0, a)
            for (ts, j) in self.sold:
                if j == i and t >= ts:
                    u = ease_out_cubic(ramp(t, ts, 0.4))
                    p = paint(SAND_LT, 0.9 * a * u, stroke=5); p.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
                    c.drawRect(skia.Rect.MakeLTRB(x - self.w * 0.62, self.yb - self.h - 18, x + self.w * 0.62, self.yb + 14), p)


class Thermometer(Item):
    """A glass thermometer on an oak back-board: a bulb at the foot and a column that rises with keys [(t, v)] (v in
    scale units 0..cap); ticks every `minor`, labels {v: text} beside the major ticks. The column is a pale cream (not
    the gold of money); mark = (v, t): a gold tick at v from t. Thermometer(x, yb, h, cap, t_in, keys, labels={})"""
    z = 32

    def __init__(self, x, yb, h, cap, t_in, keys, labels=None, minor=5, label_size=80, mark=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.yb, self.h, self.cap, self.keys = x, yb, h, cap, sorted(keys)
        self.labels, self.minor, self.ls, self.mark = labels or {}, minor, label_size, mark

    def y_of(self, v):
        return self.yb - 210 - (self.h - 300) * v / self.cap

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 500, self.yb - self.h - 200, self.x + 600, self.yb + 200)

    def cues(self):
        out = []
        if self.sfx:
            for (t0, v0), (t1, v1) in zip(self.keys, self.keys[1:]):
                if abs(v1 - v0) > 0.01 and t0 > 0.1:
                    out.append(("tick", t0, 0.15, {"dur": t1 - t0}))
        return out

    def texts_for_check(self, res, t=None):
        return [(s, self.ls, "cond", (self.x + 90 + kit.text_width(res, s, self.ls, "cond", 0.03) / 2, self.y_of(v) + self.ls * 0.32))
                for v, s in self.labels.items()]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, yb, h = self.x, self.yb, self.h
        B = skia.Rect.MakeLTRB(x - 120, yb - h, x + 330, yb)
        drop(c, B, 0.45 * a, 40, 20)
        draw_oak(c, B, vertical=True, a=a)
        c.drawRect(B, paint(OAK_DK, 0.8 * a, stroke=5))
        tw = 46
        T = skia.Rect.MakeLTRB(x - tw / 2, yb - h + 60, x + tw / 2, yb - 150)
        c.drawRRect(skia.RRect.MakeRectXY(T, tw / 2, tw / 2), paint(GLASS, 0.25 * a))
        col = (236, 226, 204)
        c.drawCircle(x, yb - 110, 62, paint(col, a))
        c.drawCircle(x, yb - 110, 62, paint(GLASS, 0.6 * a, stroke=4))
        v = _keyed(self.keys, t)
        ytop = self.y_of(clamp(v, 0, self.cap))
        c.drawRect(skia.Rect.MakeLTRB(x - tw / 2 + 9, ytop, x + tw / 2 - 9, yb - 140), paint(col, a))
        c.drawRRect(skia.RRect.MakeRectXY(T, tw / 2, tw / 2), paint(GLASS, 0.55 * a, stroke=4))
        k = 0
        while k * self.minor <= self.cap + 1e-9:
            vv = k * self.minor
            yy = self.y_of(vv)
            big = vv in self.labels or vv == 0
            c.drawLine(x + tw / 2 + 6, yy, x + tw / 2 + (44 if big else 26), yy, paint(CREAM, 0.8 * a, stroke=5 if big else 3))
            k += 1
        for vv, s in self.labels.items():
            draw_text(c, res, s, x + 90, self.y_of(vv) + self.ls * 0.32, self.ls, "cond", CREAM, a, 0.03, "left")
        if self.mark is not None:
            mv, mt = self.mark
            ma = a * ramp(t, mt, 0.3)
            if ma > 0:
                yy = self.y_of(mv)
                c.drawLine(x - tw / 2 - 40, yy, x + tw / 2 + 60, yy, paint(SAND_LT, ma, stroke=10))


class TrialGrid(Item):
    """A Monte Carlo run as 1,000 thin tubes in an oak tray (one tube per simulated trial): they fill in a wave from
    fill_t, each to its own level (a shape only); from fail_t the tubes in `failed` drain to empty and turn pale.
    TrialGrid(x0, y0, cols, rows, cell_w, cell_h, t_in, fill_t, failed=(), fail_t=None, tray=(l, t, r, b))"""
    z = 30

    def __init__(self, x0, y0, cols, rows, cell_w, cell_h, t_in, fill_t, failed=(), fail_t=None, tray=None, dim_t=None,
                 t_out=None, z=None, sfx=True, wave=1.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.cols, self.rows, self.cw, self.ch = x0, y0, cols, rows, cell_w, cell_h
        self.fill_t, self.failed, self.fail_t, self.tray, self.dim_t, self.wave = fill_t, set(failed), fail_t, tray, dim_t, wave

    def bounds(self, res):
        if self.tray:
            l, t_, r, b = self.tray
            return skia.Rect.MakeLTRB(l - 100, t_ - 100, r + 100, b + 100)
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y0 - 200, self.x0 + self.cols * self.cw + 200, self.y0 + self.rows * self.ch + 200)

    def cues(self):
        out = [("tick", self.fill_t, 0.2, {"dur": self.wave})] if self.sfx else []
        if self.sfx and self.fail_t is not None:
            out.append(("sand", self.fail_t, 0.15, {"dur": 0.6}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        if self.tray:
            l_, t_, r_, b_ = self.tray
            Rt = skia.Rect.MakeLTRB(l_, t_, r_, b_)
            drop(c, Rt, 0.45 * a, 50, 26)
            draw_oak(c, Rt, a=a, tile=2000.0)
            c.drawRect(Rt.makeInset(44, 44), paint(PANEL_DK, 0.94 * a))
            c.drawRect(Rt.makeInset(44, 44), paint(OAK_DK, 0.8 * a, stroke=5))
        tw, th = self.cw * 0.42, self.ch * 0.80
        fu_fail = ramp(t, self.fail_t, 0.6) if self.fail_t is not None else 0.0
        dim = ramp(t, self.dim_t, 0.4) if self.dim_t is not None else 0.0
        gl = paint(GLASS, 0.30 * a, stroke=2)
        for r in range(self.rows):
            for k in range(self.cols):
                i = r * self.cols + k
                x = self.x0 + k * self.cw
                y = self.y0 + r * self.ch
                T = skia.Rect.MakeLTRB(x - tw / 2, y - th / 2, x + tw / 2, y + th / 2)
                u = ease_out_cubic(ramp(t, self.fill_t + self.wave * (k + r * 0.6) / (self.cols + self.rows * 0.6), 0.35))
                lvl = 0.45 + 0.5 * _hash(i * 1.37 + 3.1)
                fail = i in self.failed
                if fail:
                    lvl = lvl * (1 - fu_fail)
                if u * lvl > 0.01:
                    S = skia.Rect.MakeLTRB(T.left() + 2, T.bottom() - (th - 4) * lvl * u, T.right() - 2, T.bottom() - 2)
                    c.drawRect(S, paint(SAND, a * (1 - 0.5 * dim) * (1 - 0.0)))
                if fail and fu_fail > 0:
                    c.drawRect(T, paint(CREAM, 0.85 * a * fu_fail, stroke=3))
                else:
                    c.drawRect(T, gl)


class SandRail(Item):
    """A brass rail with small nozzles, fixed above a row of glasses: growth sand falls from it (Pour items)."""
    z = 34

    def __init__(self, x0, x1, y, t_in, nozzles=(), t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x0, self.x1, self.y, self.nozzles = x0, x1, y, list(nozzles)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - 100, self.x1 + 100, self.y + 100)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeLTRB(self.x0, self.y - 16, self.x1, self.y + 16)
        c.drawRect(R.makeOffset(-12, 18), paint(SH, 0.35 * a, blur=10))
        c.drawRRect(skia.RRect.MakeRectXY(R, 16, 16), _vgrad(0, R.top(), 0, R.bottom(), [(250, 222, 150), BRASS, BRASS_DK], None, a))
        for nx in self.nozzles:
            Rn = skia.Rect.MakeLTRB(nx - 9, self.y + 12, nx + 9, self.y + 30)
            c.drawRect(Rn, paint(BRASS_DK, a))
        for ex in (self.x0, self.x1):
            c.drawCircle(ex, self.y, 24, paint(BRASS, a)); c.drawCircle(ex, self.y, 24, paint(BRASS_DK, a, stroke=4))


# ===================================================================== stage-3 items (chapters IV-V, 30 Dec 2026)

def _brass_path(c, P, a, lit=1.0, stroke=5):
    """fill a path with brass (dull when lit = 0, polished when lit = 1), lit from above in screen space"""
    bb = P.computeTightBounds()
    hi = _mix((150, 136, 104), (246, 214, 132), lit)
    mid = _mix((128, 112, 82), BRASS, lit)
    lo = _mix((86, 74, 52), (150, 108, 44), lit)
    c.drawPath(P, _vgrad(0, bb.top(), 0, bb.bottom(), [hi, mid, lo], [0, 0.42, 1], a))
    c.drawPath(P, paint(BRASS_DK, 0.9 * a, stroke=stroke))


class BrassTag(Item):
    """A brass luggage tag hanging on a short cord from a brass hook at (x, y_hook): `big` engraved (fig) over `sub`
    (cond). Dull, showing only an engraved '?', from t_in; at lit_t it is polished, its words appear and it swings gently
    on its cord. cross_t: a dark ink bar strikes it through and it dims (an assumption NOT included).
    BrassTag(x, y_hook, w, h, t_in, lit_t, big, sub='', big_size=None, sub_size=84, cross_t=None, cord=110)"""
    z = 38

    def __init__(self, x, y_hook, w, h, t_in, lit_t, big, sub="", big_size=None, sub_size=84, cross_t=None, cord=110,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.yh, self.w, self.h, self.lit_t, self.big, self.sub = x, y_hook, w, h, lit_t, big, sub
        self.bs, self.ss, self.cross_t, self.cord = big_size or h * 0.30, sub_size, cross_t, cord

    def _top(self):
        return self.yh + self.cord

    def _ys(self):
        top = self._top()
        return top + 0.56 * self.h, top + 0.82 * self.h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.yh - 100, self.x + self.w, self._top() + self.h + 200)

    def cues(self):
        out = [("pop", self.lit_t, 0.3, {})] if (self.sfx and self.lit_t is not None and self.lit_t > 0.1) else []
        if self.sfx and self.cross_t is not None:
            out.append(("pencil", self.cross_t, 0.35, {}))
        return out

    def texts_for_check(self, res, t=None):
        yb, ys = self._ys()
        if t is not None and (self.lit_t is None or t < self.lit_t + 0.1):
            return [("?", self.bs, "fig", (self.x, yb))]
        out = [(self.big, self.bs, "fig", (self.x, yb))]
        if self.sub:
            out.append((self.sub, self.ss, "cond", (self.x, ys)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, w, h, top = self.x, self.w, self.h, self._top()
        lit = ramp(t, self.lit_t, 0.35) if self.lit_t is not None else 0.0
        ang = 0.0
        if self.lit_t is not None and t > self.lit_t:
            dt = t - self.lit_t
            ang = 7.0 * math.exp(-2.4 * dt) * math.sin(2 * math.pi * 1.15 * dt)
        cr = ramp(t, self.cross_t, 0.35) if self.cross_t is not None else 0.0
        aa = a * (1 - 0.30 * cr)
        # the hook on the green panel
        c.drawCircle(x - 6, self.yh + 8, 22, paint(SH, 0.4 * a, blur=8))
        c.drawCircle(x, self.yh, 20, paint(BRASS, a)); c.drawCircle(x, self.yh, 20, paint(BRASS_DK, a, stroke=4))
        c.save(); c.translate(x, self.yh); c.rotate(ang); c.translate(-x, -self.yh)
        # the cord (two strands to the eyelet)
        hy = top + 0.13 * h
        cp = paint(LINEN, 0.95 * a, stroke=6)
        c.drawLine(x, self.yh + 10, x - 22, hy, cp); c.drawLine(x, self.yh + 10, x + 22, hy, cp)
        # the tag: a rectangle with chamfered top corners
        ch = 0.18 * w
        P = skia.Path()
        P.moveTo(x - w / 2 + ch, top); P.lineTo(x + w / 2 - ch, top); P.lineTo(x + w / 2, top + ch)
        P.lineTo(x + w / 2, top + h); P.lineTo(x - w / 2, top + h); P.lineTo(x - w / 2, top + ch); P.close()
        Q = skia.Path(P); Q.offset(-16, 22)
        c.drawPath(Q, paint(SH, 0.40 * aa, blur=16))
        _brass_path(c, P, aa, 0.35 + 0.65 * lit)
        c.drawCircle(x, hy, 0.055 * w + 10, paint(_mix((120, 104, 70), (250, 226, 160), lit), aa))
        c.drawCircle(x, hy, 0.055 * w, paint(PANEL_DK, aa))
        yb, ys = self._ys()
        if lit < 1:
            _engraved(c, res, "?", x, yb, self.bs, aa * 0.55 * (1 - lit))
        if lit > 0:
            _engraved(c, res, self.big, x, yb, self.bs, aa * lit)
            if self.sub:
                _engraved(c, res, self.sub, x, ys, self.ss, aa * lit, font="cond")
        c.restore()
        if cr > 0:
            p = paint(INK, 0.92 * a, stroke=22); p.setStrokeCap(skia.Paint.kRound_Cap)
            x0, y0, x1, y1 = x - w * 0.55, top + h * 0.78, x + w * 0.55, top + h * 0.22
            c.drawLine(x0, y0, x0 + (x1 - x0) * ease_out_cubic(cr), y0 + (y1 - y0) * ease_out_cubic(cr), p)


class Seesaw(Item):
    """An oak plank on a brass fulcrum standing on the shelf at (x, yb); the pivot sits pivot_h above it. The plank tilts
    with keys [(t, deg)] (deg > 0: the RIGHT end rises). At its right end stands a measuring tube of gold sand (the
    estimate: `tube_level` is a picture). weights = [(dx, drop_t, label)]: brass weights that fall from above onto the plank
    at dx (from the pivot) at drop_t (0.32 s) and then ride with it; each label engraved on its weight.
    Seesaw(x, yb, length, t_in, keys, weights, pivot_h=300, tube_level=0.62)"""
    z = 34

    def __init__(self, x, yb, length, t_in, keys=((0.0, 0.0),), weights=(), pivot_h=300.0, tube_level=0.62, fall=600.0,
                 t_out=None, z=None, sfx=True, label_size=84, ww=380.0, wh=230.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.yb, self.L, self.keys, self.weights = x, yb, length, sorted(keys), list(weights)
        self.ph, self.tube_level, self.fall, self.ls, self.ww, self.wh = pivot_h, tube_level, fall, label_size, ww, wh
        self.T = 60.0

    def pivot(self):
        return self.x, self.yb - self.ph

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.L / 2 - 300, self.yb - self.ph - self.fall - 800, self.x + self.L / 2 + 300,
                                  self.yb + 200)

    def cues(self):
        out = []
        if self.sfx:
            for (t0, v0), (t1, v1) in zip(self.keys, self.keys[1:]):
                if abs(v1 - v0) > 0.5 and t0 > 0.1:
                    out.append(("slide", t0, 0.25, {"dur": t1 - t0}))
            for (_dx, td, _lab) in self.weights:
                out.append(("drop", td + 0.32, 0.4, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        px, py = self.pivot()
        L, T = self.L, self.T
        deg = _keyed(self.keys, t)
        # the fulcrum: a brass triangle on an oak foot
        F_ = skia.Rect.MakeLTRB(px - 220, self.yb - 50, px + 220, self.yb)
        drop(c, F_, 0.4 * a, 24, 12)
        draw_oak(c, F_, a=a, tile=1400.0)
        P = skia.Path(); P.moveTo(px, py + 8); P.lineTo(px + 150, self.yb - 50); P.lineTo(px - 150, self.yb - 50); P.close()
        _brass_path(c, P, a)
        c.save(); c.translate(px, py); c.rotate(-deg)
        R = skia.Rect.MakeLTRB(-L / 2, -T / 2, L / 2, T / 2)
        c.drawRect(R.makeOffset(-18, 26), paint(SH, 0.35 * a, blur=18))
        draw_oak(c, R, a=a, tile=1800.0)
        c.drawRect(R, paint(OAK_DK, 0.8 * a, stroke=4))
        c.drawRect(skia.Rect.MakeLTRB(-L / 2, -T / 2, L / 2, -T / 2 + 10), paint(OAK_LT, 0.7 * a))
        c.drawCircle(0, 0, 16, paint(BRASS_DK, a))
        yt = -T / 2
        # the estimate's tube at the right end
        tw_, th_ = 150.0, 460.0
        tx = L / 2 - 150
        foot = 40.0
        Fo = skia.Rect.MakeLTRB(tx - 110, yt - foot, tx + 110, yt)
        draw_oak(c, Fo, a=a, tile=1200.0)
        Tb = skia.Rect.MakeLTRB(tx - tw_ / 2, yt - th_, tx + tw_ / 2, yt - foot)
        c.drawRect(Tb, paint(GLASS, 0.10 * a))
        ys = yt - foot - (th_ - foot - 20) * self.tube_level
        S = skia.Rect.MakeLTRB(Tb.left() + 4, ys, Tb.right() - 4, Tb.bottom())
        c.drawRect(S, _vgrad(S.left(), 0, S.right(), 0, [_mix(SAND, (90, 60, 20), 0.25), _mix(SAND, (255, 240, 200), 0.15), SAND], None, a))
        c.drawLine(S.left(), ys, S.right(), ys, paint((255, 240, 200), 0.7 * a, stroke=5))
        for i in range(1, 10):
            yy = yt - foot - (th_ - foot - 20) * i / 10
            c.drawLine(Tb.left(), yy, Tb.left() + (40 if i % 5 == 0 else 22), yy, paint((255, 255, 255), 0.5 * a, stroke=3))
        c.drawRect(Tb, paint(GLASS, 0.5 * a, stroke=4))
        # weights that have landed ride with the plank (a small bounce as they land)
        for (dx, td, lab) in self.weights:
            if t >= td + 0.32:
                tt = t - td - 0.32
                bounce = 16 * math.exp(-8 * tt) * abs(math.sin(14 * tt))
                self._weight(c, res, dx, yt - bounce, a, lab)
        c.restore()
        th = math.radians(deg)
        for (dx, td, lab) in self.weights:
            u = ramp(t, td, 0.32)
            if 0 < u < 1:
                wx = px + dx * math.cos(th)
                y_land = py - T / 2 - dx * math.sin(th)
                yy = y_land - self.fall * (1 - u * u)
                self._weight(c, res, wx, yy, a * clamp(u * 4), lab)

    def _weight(self, c, res, wx, yb, a, lab):
        ww, wh = self.ww, self.wh
        R = skia.Rect.MakeLTRB(wx - ww / 2, yb - wh, wx + ww / 2, yb)
        Q = skia.Path(); Q.addRRect(skia.RRect.MakeRectXY(R.makeOffset(-14, 18), 26, 26))
        c.drawPath(Q, paint(SH, 0.35 * a, blur=14))
        P = skia.Path(); P.addRRect(skia.RRect.MakeRectXY(R, 26, 26))
        _brass_path(c, P, a)
        c.drawCircle(wx, yb - wh - 4, 22, paint(BRASS_DK, a, stroke=7))
        if lab:
            _engraved(c, res, lab, wx, yb - wh / 2 + self.ls * 0.35, self.ls, a, font="cond")


class TokenGrid(Item):
    """cols x rows small brass tokens in an oak tray (e.g. 100 people as tokens: never drawn as individuals). Ghost
    rings until fill_t, then they appear in a wave; from dim_t every token not in `lit` fades to a pale disc while the
    `lit` ones turn gold and glow. (x0, y0) = the first token's centre; pitch apart; tray=(l, t, r, b) or None."""
    z = 32

    def __init__(self, x0, y0, cols, rows, pitch, t_in, fill_t, lit=(), dim_t=None, r=None, tray=None, t_out=None, z=None,
                 sfx=True, wave=0.6):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.cols, self.rows, self.p, self.fill_t = x0, y0, cols, rows, pitch, fill_t
        self.lit, self.dim_t, self.r, self.tray, self.wave = set(lit), dim_t, r or pitch * 0.36, tray, wave

    def pos(self, i):
        rr, k = divmod(i, self.cols)
        return self.x0 + k * self.p, self.y0 + rr * self.p

    def bounds(self, res):
        if self.tray:
            l, t_, r_, b = self.tray
            return skia.Rect.MakeLTRB(l - 100, t_ - 100, r_ + 100, b + 100)
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y0 - 200, self.x0 + self.cols * self.p + 200, self.y0 + self.rows * self.p + 200)

    def cues(self):
        out = [("tick", self.fill_t, 0.2, {"dur": self.wave})] if self.sfx else []
        if self.sfx and self.dim_t is not None:
            out.append(("pop", self.dim_t, 0.25, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        if self.tray:
            l_, t_, r_, b_ = self.tray
            Rt = skia.Rect.MakeLTRB(l_, t_, r_, b_)
            drop(c, Rt, 0.45 * a, 44, 22)
            draw_oak(c, Rt, a=a, tile=2000.0)
            c.drawRect(Rt.makeInset(36, 36), paint(PANEL_DK, 0.94 * a))
            c.drawRect(Rt.makeInset(36, 36), paint(OAK_DK, 0.8 * a, stroke=5))
        dv = ramp(t, self.dim_t, 0.5) if self.dim_t is not None else 0.0
        n = self.cols * self.rows
        for i in range(n):
            x, y = self.pos(i)
            rr, k = divmod(i, self.cols)
            u = ease_out_cubic(ramp(t, self.fill_t + self.wave * (k + rr) / (self.cols + self.rows), 0.3))
            if u < 1:
                c.drawCircle(x, y, self.r, paint(GHOSTP, 0.6 * a * (1 - u), stroke=3))
            if u <= 0:
                continue
            on = i in self.lit
            if on:
                if dv > 0:
                    c.drawCircle(x, y, self.r * 1.5, paint(SAND, 0.22 * dv * a, blur=self.r * 0.7))
                col = _mix(BRASS, SAND_LT, dv)
                aa = a * u
            else:
                col = _mix(BRASS, (120, 132, 118), dv)
                aa = a * u * (1 - 0.55 * dv)
            c.drawCircle(x - 4, y + 6, self.r, paint(SH, 0.35 * aa, blur=6))
            c.drawCircle(x, y, self.r, paint(col, aa))
            c.drawCircle(x, y, self.r, paint(_mix(BRASS_DK, (80, 90, 80), dv * (0 if on else 1)), aa, stroke=3))
            c.drawCircle(x - self.r * 0.25, y - self.r * 0.25, self.r * 0.35, paint((255, 240, 200), 0.25 * aa))


class CoinFlip(Item):
    """A brass coin standing on a small oak stand; at flip_t it is tossed: it rises, spins (its face narrows and widens)
    and lands back on the stand over dur. (x, yb) = the stand's base; r = the coin's radius."""
    z = 36

    def __init__(self, x, yb, r, t_in, flip_t, dur=1.0, height=520.0, turns=3.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.yb, self.r, self.flip_t, self.dur, self.hgt, self.turns = x, yb, r, flip_t, dur, height, turns

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r - 300, self.yb - self.hgt - 3 * self.r - 300, self.x + self.r + 300, self.yb + 200)

    def cues(self):
        return [("slide", self.flip_t, 0.3, {}), ("drop", self.flip_t + self.dur, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, yb, r = self.x, self.yb, self.r
        S = skia.Rect.MakeLTRB(x - r * 0.9, yb - 50, x + r * 0.9, yb)
        drop(c, S, 0.4 * a, 20, 10)
        draw_oak(c, S, a=a, tile=1200.0)
        c.drawRect(skia.Rect.MakeLTRB(x - r * 0.35, yb - 90, x + r * 0.35, yb - 50), paint(OAK_DK, a))
        u = ramp(t, self.flip_t, self.dur)
        lift = 4 * self.hgt * u * (1 - u)
        ph = 2 * math.pi * self.turns * ease_in_out(u)
        sx = max(0.07, abs(math.cos(ph)))
        cy = yb - 90 - r - lift
        c.drawOval(skia.Rect.MakeLTRB(x - r * 0.8, yb - 66, x + r * 0.8, yb - 44), paint(SH, 0.35 * a * (1 - 0.6 * min(1.0, lift / 200)), blur=10))
        c.save(); c.translate(x, cy); c.scale(sx, 1.0)
        R = skia.Rect.MakeLTRB(-r, -r, r, r)
        P = skia.Path(); P.addOval(R)
        _brass_path(c, P, a, stroke=6)
        c.drawCircle(0, 0, r * 0.78, paint(BRASS_DK, 0.8 * a, stroke=6))
        c.drawCircle(2, 3, r * 0.78, paint((255, 232, 170), 0.3 * a, stroke=3))
        for k in range(12):
            th = 2 * math.pi * k / 12
            c.drawCircle(r * 0.62 * math.cos(th), r * 0.62 * math.sin(th), r * 0.035, paint(BRASS_DK, 0.8 * a))
        _engraved(c, res, "₹", 0, r * 0.22, r * 0.62, a)
        c.restore()


class Siphon(Item):
    """A brass pipe along the polyline pts (rounded joins) with a small tap at pts[tap]; at open_t the tap's handle turns
    and gold sand runs along the pipe (moving grains) until close_t. Siphon(pts, t_in, open_t, close_t, width=34)"""
    z = 33

    def __init__(self, pts, t_in, open_t, close_t, width=34.0, tap=1, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.open_t, self.close_t, self.wd, self.tap = list(pts), open_t, close_t, width, tap

    def bounds(self, res):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 200, min(ys) - 200, max(xs) + 200, max(ys) + 200)

    def cues(self):
        return [("slide", self.open_t, 0.25, {}), ("sand", self.open_t + 0.1, 0.2, {"dur": self.close_t - self.open_t})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        P = skia.Path(); P.moveTo(*self.pts[0])
        for q in self.pts[1:]:
            P.lineTo(*q)
        sh = paint(SH, 0.35 * a, stroke=self.wd, blur=10)
        c.save(); c.translate(-12, 18); c.drawPath(P, sh); c.restore()
        c.drawPath(P, paint(BRASS_DK, a, stroke=self.wd + 8))
        c.drawPath(P, paint(BRASS, a, stroke=self.wd))
        c.drawPath(P, paint((250, 226, 160), 0.45 * a, stroke=self.wd * 0.25))
        flow = ramp(t, self.open_t, 0.2) * (1 - ramp(t, self.close_t, 0.25))
        if flow > 0:
            p = paint(SAND, 0.95 * a * flow, stroke=self.wd * 0.42)
            p.setPathEffect(skia.DashPathEffect.Make([26, 18], -(t * 260.0) % 44))
            c.drawPath(P, p)
        # the tap: a disc on the pipe with a handle that turns a quarter at open_t
        tx, ty = self.pts[self.tap]
        c.drawCircle(tx, ty, self.wd * 0.95, paint(BRASS_DK, a)); c.drawCircle(tx, ty, self.wd * 0.8, paint(BRASS, a))
        ang = 90.0 * ease_in_out(ramp(t, self.open_t - 0.25, 0.3))
        c.save(); c.translate(tx, ty); c.rotate(ang)
        hp = paint(BRASS_DK, a, stroke=16); hp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(-self.wd * 2.2, 0, self.wd * 2.2, 0, hp)
        c.drawLine(-self.wd * 2.2, 0, self.wd * 2.2, 0, paint(BRASS, a, stroke=9))
        c.restore()


# ===================================================================== stage-4 items (chapter VI and the finale, 30 Dec 2026)

class Lever(Item):
    """A brass LEVER on an oak quadrant block standing on a shelf (a signal-box lever: one per lever of chapter VI).
    Until throw_t it leans right, dull; at throw_t it is pulled over to the left (shelf 6 travels left) with a small
    overshoot, its brass polishes and the knob glows once; a brass disc on the block carries its number.
    (x, yb) = the block's centre and base (the shelf); h = the whole height to the top of the handle.
    Lever(x, yb, t_in, throw_t, number, h=900)"""
    z = 36

    def __init__(self, x, yb, t_in, throw_t, number, h=900.0, t_out=None, z=None, sfx=True, lean=26.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.yb, self.throw_t, self.number, self.h, self.lean = x, yb, throw_t, str(number), h, lean
        self.bw, self.bh = 0.40 * h, 0.17 * h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.h * 0.75, self.yb - self.h * 1.1, self.x + self.h * 0.75, self.yb + 120)

    def cues(self):
        return [("lever", self.throw_t, 0.45, {})] if (self.sfx and self.throw_t is not None) else []

    def pivot(self):
        return self.x, self.yb - self.bh * 0.80

    def knob(self, t):
        px, py = self.pivot()
        ang = math.radians(self._ang(t))
        ln = self.h - self.bh * 0.80
        return px + math.sin(ang) * ln, py - math.cos(ang) * ln

    def _ang(self, t):
        if self.throw_t is None:
            return self.lean
        u = ramp(t, self.throw_t, 0.50)
        return self.lean - 2 * self.lean * ease_out_back(u) if u > 0 else self.lean

    def texts_for_check(self, res, t=None):
        return [(self.number, self.bh * 0.62, "fig", (self.x, self.yb - self.bh * 0.28))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, yb, bw, bh = self.x, self.yb, self.bw, self.bh
        lit = ramp(t, self.throw_t, 0.4) if self.throw_t is not None else 0.0
        px, py = self.pivot()
        ln = self.h - bh * 0.80
        # the brass quadrant (an arc with notches) behind the rod
        R_ = ln * 0.42
        qp = skia.Path(); qp.addArc(skia.Rect.MakeLTRB(px - R_, py - R_, px + R_, py + R_), -90 - self.lean - 8, 2 * self.lean + 16)
        c.drawPath(qp, paint(_mix((120, 104, 76), BRASS, lit), 0.95 * a, stroke=26))
        c.drawPath(qp, paint((255, 236, 180), 0.25 * a * (0.4 + 0.6 * lit), stroke=6))
        for k in range(-3, 4):
            ang = math.radians(k * self.lean / 3)
            c.drawLine(px + math.sin(ang) * (R_ - 22), py - math.cos(ang) * (R_ - 22),
                       px + math.sin(ang) * (R_ + 22), py - math.cos(ang) * (R_ + 22), paint(BRASS_DK, 0.9 * a, stroke=6))
        # the rod and the handle
        ang = math.radians(self._ang(t))
        kx, ky = px + math.sin(ang) * ln, py - math.cos(ang) * ln
        c.drawLine(px - 30, py + 10, kx - 30, ky + 10, paint(SH, 0.30 * a, stroke=bw * 0.10, blur=14))
        rod = paint(_mix((132, 116, 86), BRASS, lit), a, stroke=bw * 0.11); rod.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(px, py, kx, ky, rod)
        hl = paint(_mix((170, 156, 122), (255, 236, 176), lit), 0.75 * a, stroke=bw * 0.03); hl.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(px - math.cos(ang) * bw * 0.025, py - math.sin(ang) * bw * 0.025,
                   kx - math.cos(ang) * bw * 0.025, ky - math.sin(ang) * bw * 0.025, hl)
        g = ramp(t, self.throw_t, 0.25) * (1 - ramp(t, self.throw_t + 0.5, 0.8)) if self.throw_t is not None else 0.0
        if g > 0:
            c.drawCircle(kx, ky, bw * 0.55, paint(SAND, 0.35 * g * a, blur=bw * 0.30))
        c.save(); c.translate(kx, ky); c.rotate(math.degrees(ang))
        G = skia.Rect.MakeLTRB(-bw * 0.13, -bw * 0.42, bw * 0.13, bw * 0.10)
        c.drawRRect(skia.RRect.MakeRectXY(G, bw * 0.13, bw * 0.13), _vgrad(G.left(), 0, G.right(), 0, [OAK_LT, OAK, OAK_DK], [0, 0.4, 1], a))
        c.drawRRect(skia.RRect.MakeRectXY(G, bw * 0.13, bw * 0.13), paint(OAK_DK, 0.8 * a, stroke=4))
        c.restore()
        # the oak block, the pivot boss and the number disc
        B = skia.Rect.MakeLTRB(x - bw / 2, yb - bh, x + bw / 2, yb)
        drop(c, B, a=0.40 * a, d=30, blur=20)
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(B, 18, 18), skia.ClipOp.kIntersect, True)
        draw_oak(c, B, a=a, tile=1200.0)
        c.restore()
        c.drawRRect(skia.RRect.MakeRectXY(B, 18, 18), paint(OAK_DK, 0.8 * a, stroke=5))
        bp = skia.Path(); bp.addCircle(px, py, bw * 0.10)
        _brass_path(c, bp, a, lit=0.3 + 0.7 * lit, stroke=4)
        dr = bh * 0.40
        dp = skia.Path(); dp.addCircle(x, yb - bh * 0.48 + dr * 0.15, dr)
        _brass_path(c, dp, a, lit=0.35 + 0.65 * lit, stroke=4)
        _engraved(c, res, self.number, x, yb - bh * 0.28, bh * 0.62, a)


class TrimRow(Item):
    """A row of hourglasses (ONE GLASS = ONE YEAR OF SPENDING) that gets SHORTER: from cut_t the part beyond `keep`
    (fractional) is no longer needed: the glass that is only partly needed loses that share of its top sand, the glasses
    past it lift a little and fade to dashed outlines (a pot you no longer need). Laid out as ghosts until lit_t, then
    filled left to right (stagger). TrimRow(x0, yb, n, t_in, cut_t, keep, w=90, h=190, pitch=104, lit_t=None)"""
    z = 31

    def __init__(self, x0, yb, n, t_in, cut_t, keep, w=90.0, h=190.0, pitch=104.0, lit_t=None, stagger=0.02, t_out=None,
                 z=None, sfx=True, dur=0.6):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.yb, self.n, self.cut_t, self.keep = x0, yb, int(n), cut_t, float(keep)
        self.w, self.h, self.pitch, self.lit_t, self.stagger, self.dur = w, h, pitch, (t_in if lit_t is None else lit_t), stagger, dur

    def pos(self, i):
        return self.x0 + i * self.pitch

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.w - 100, self.yb - self.h - 200, self.pos(self.n - 1) + self.w + 100, self.yb + 100)

    def cues(self):
        return [("sand", self.cut_t, 0.25, {"dur": self.dur})] if (self.sfx and self.cut_t is not None) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.cut_t, self.dur)) if self.cut_t is not None else 0.0
        k_part = int(math.floor(self.keep))
        frac = self.keep - k_part
        for i in range(self.n):
            x = self.pos(i)
            fill = ease_out_cubic(ramp(t, self.lit_t + self.stagger * i, 0.35))
            ghost = 1 - fill
            if i < k_part:
                draw_glass(c, x, self.yb, self.w, self.h, 1.0, 0.0, a, ghost=ghost)
            elif i == k_part and frac > 0.01:
                draw_glass(c, x, self.yb, self.w, self.h, 1.0 - (1.0 - frac) * u, 0.0, a, ghost=ghost)
            else:
                lift = 50 * u
                draw_glass(c, x, self.yb - lift, self.w, self.h, 1.0, 0.0, a * (1 - u), ghost=ghost)
                if u > 0:
                    p = paint(SAND_LT, 0.85 * a * u, stroke=5); p.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
                    c.drawRect(skia.Rect.MakeLTRB(x - self.w * 0.55, self.yb - self.h - 10, x + self.w * 0.55, self.yb + 6), p)


class ShareTubes(Item):
    """A row of tubes, one per year: each tube is THAT year's spending, so the tubes grow taller with prices (h0 x g^k).
    The lower, gold part is the share paid by a guaranteed income (poured in at fill_t from a brass rail above: the pours
    are separate Pour items); the rest, a pale wash, is what the pot pays. Before raise_t the gold parts all stay at the
    first year's height (a payment that does not rise); from raise_t they rise in step with the tubes (a yearly raise
    that keeps pace with prices: the share stays the same). ShareTubes(x0, yb, n, t_in, fill_t, w, pitch, h0, g, share,
    raise_t=None)"""
    z = 30

    def __init__(self, x0, yb, n, t_in, fill_t, w=70.0, pitch=110.0, h0=360.0, g=1.03, share=0.45, raise_t=None,
                 stagger=0.05, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.yb, self.n, self.fill_t, self.w, self.pitch = x0, yb, int(n), fill_t, w, pitch
        self.h0, self.g, self.share, self.raise_t, self.stagger = h0, g, share, raise_t, stagger

    def x(self, i):
        return self.x0 + i * self.pitch

    def top(self, i):
        return self.yb - 24 - self.h0 * self.g ** i

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.top(self.n - 1) - 300, self.x(self.n - 1) + 200, self.yb + 100)

    def cues(self):
        out = []
        if self.sfx:
            out.append(("sand", self.fill_t, 0.2, {"dur": 0.4 + self.stagger * self.n}))
            if self.raise_t is not None:
                out.append(("sand", self.raise_t, 0.15, {"dur": 0.8}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        foot = 24.0
        R = skia.Rect.MakeLTRB(self.x0 - self.w, self.yb - foot, self.x(self.n - 1) + self.w, self.yb)
        drop(c, R, a=0.35 * a, d=20, blur=14)
        draw_oak(c, R, a=a, tile=1200.0)
        ur = ease_in_out(ramp(t, self.raise_t, 0.8)) if self.raise_t is not None else 0.0
        for i in range(self.n):
            x = self.x(i)
            T = skia.Rect.MakeLTRB(x - self.w / 2, self.top(i), x + self.w / 2, self.yb - foot)
            c.drawRect(T, paint(SAND_SPENT, 0.30 * a))                       # the year's need (what the pot would pay)
            uf = ease_out_cubic(ramp(t, self.fill_t + self.stagger * i, 0.45))
            if uf > 0:
                hk = self.h0 * self.share * (1 + (self.g ** i - 1) * ur) * uf
                S = skia.Rect.MakeLTRB(T.left() + 3, T.bottom() - hk, T.right() - 3, T.bottom())
                c.drawRect(S, _vgrad(S.left(), 0, S.right(), 0, [_mix(SAND, (90, 60, 20), 0.25), _mix(SAND, (255, 240, 200), 0.15), SAND], None, a))
                c.drawLine(S.left(), S.top(), S.right(), S.top(), paint(_mix(SAND, (255, 240, 200), 0.45), a, stroke=3))
            c.drawRect(T, paint(GLASS, 0.5 * a, stroke=3))
            c.drawLine(T.left() + 0.2 * self.w, T.top() + 10, T.left() + 0.2 * self.w, T.bottom() - 10,
                       paint((255, 255, 255), 0.22 * a, stroke=max(2, 0.06 * self.w)))


class DashTubes(Item):
    """Dashed outlines of EMPTY tubes (years not yet seen: the future), each with a gold '?' above it from lit_t.
    DashTubes(x0, yb, n, t_in, lit_t, w=60, pitch=90, h=420)"""
    z = 31

    def __init__(self, x0, yb, n, t_in, lit_t, w=60.0, pitch=90.0, h=420.0, size=110.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.yb, self.n, self.lit_t, self.w, self.pitch, self.h, self.size = x0, yb, int(n), lit_t, w, pitch, h, size

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.yb - self.h - self.size - 200, self.x0 + self.n * self.pitch + 200, self.yb + 100)

    def cues(self):
        return [("pencil", self.lit_t, 0.25, {})] if self.sfx else []

    def texts_for_check(self, res, t=None):
        if t is not None and t < self.lit_t + 0.1:
            return []
        return [("?", self.size, "fig", (self.x0 + i * self.pitch, self.yb - self.h - 40)) for i in range(self.n)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for i in range(self.n):
            x = self.x0 + i * self.pitch
            p = paint(CMUTE, 0.55 * a, stroke=4); p.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
            c.drawRect(skia.Rect.MakeLTRB(x - self.w / 2, self.yb - self.h, x + self.w / 2, self.yb - 20), p)
            u = ramp(t, self.lit_t + 0.06 * i, 0.3)
            if u > 0:
                draw_text(c, res, "?", x, self.yb - self.h - 40, self.size, "fig", SAND_LT, a * u, 0.0, "center")


class Glint(Item):
    """A brief sparkle at a world point (the finale: something small glints once on its word): a soft gold glow and a
    four-point star that swell and fade over dur. r = the star's arm length in world px. Glint(x, y, t_in, r, dur=1.1)"""
    z = 96

    def __init__(self, x, y, t_in, r, dur=1.1, t_out=None, z=None, sfx=False, strength=1.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.dur, self.k = x, y, r, dur, strength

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
        c.drawCircle(self.x, self.y, r * 0.9, paint(SAND, 0.55 * e, blur=r * 0.45))
        c.drawCircle(self.x, self.y, r * 0.22, paint((255, 244, 214), 0.95 * e, blur=r * 0.10))
        p = paint((255, 236, 186), 0.9 * e, stroke=max(2.0, r * 0.07)); p.setStrokeCap(skia.Paint.kRound_Cap)
        for ang in (0, 90):
            ra = math.radians(ang + 20 * u)
            c.drawLine(self.x - math.cos(ra) * r, self.y - math.sin(ra) * r, self.x + math.cos(ra) * r, self.y + math.sin(ra) * r, p)


class GlowBox(Item):
    """(the finale) a soft gold glow laid over an area of the wall (1A's two rows of glasses lit again): it swells in over
    0.6 s from t_in, breathes gently, and fades from t_out. GlowBox(x0, y0, x1, y1, t_in, t_out=None, blur=300)"""
    z = 95

    def __init__(self, x0, y0, x1, y1, t_in, t_out=None, blur=300.0, strength=0.55, z=None):
        super().__init__(t_in, t_out, z, False)
        self.r, self.blur, self.k = (x0, y0, x1, y1), blur, strength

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
        c.drawRect(R.makeOutset(self.blur * 0.3, self.blur * 0.3), paint(SAND, 0.55 * a, blur=self.blur))
        c.drawRect(R, paint((255, 232, 160), 0.30 * a, blur=self.blur * 0.25))
