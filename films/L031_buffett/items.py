"""L031_buffett: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE MILL AT FIRST LIGHT. A face-on cut-away of an imaginary six-storey New England brick TEXTILE MILL (no real
mill, no name on it): soot-dark RED BRICK inside walls, heavy OAK floor beams with MAPLE floorboards, cast-iron COLUMNS
painted mill green-grey, tall round-arched WINDOWS between the stations whose glass shows the sky outside, and one LINE
SHAFT under every ceiling (a steel shaft on cast-iron drop hangers, pulleys seen edge-on, tan leather BELTS running down
past the windows to the machines on the floor: spinning frames full of bobbins, a loom's side frame, cotton bales, a
crate of bobbins). The stations are LOOMS seen from the front: a panel of unbleached COTTON CLOTH (greige, a fine weave)
stretched in a cast-iron loom frame between a warp beam (top) and a cloth roller (bottom); one STOREY of six looms per
chapter, chapter 1 on the ground floor, rising one storey per chapter (odd storeys travelled left -> right, even ones
right -> left); the turns climb the stair towers at the ends. THE LINE SHAFT is the path: ahead of the camera it stands
still; behind the camera it RUNS (pulley faces and belt lacing stream, a cobalt glint along the turning shaft:
MillBoard.lit_s samples the camera path). At the row ends, SIGNS PAINTED ON THE BRICK (cream sign-writer's paint under
an enamel shade lamp): J = the chapter's numeral, title and sub (the numeral repainted cobalt as the chapter starts:
NumeralLit); U = a blank painted panel on which the payoff is brushed on when the chapter ends (PaintMark).
THE SKY in every window follows story time (MillBoard.sky(t), set by scene.py): night over the dying mill of 1954-65,
dawn as the insurance engine starts, sunrise through the big buys, full morning at the end (the mill wakes up).
ONE accent: COBALT (thread on the bobbins, the key figure of a line, the running shaft): money at work. Dark ink on the
greige cloth; cream on the brick. The unit: ONE BOBBIN (a wooden bobbin; wound with cobalt thread = counted, bare = not)
= one stated unit, said on every position that counts with bobbins (bobbins compared side by side share one pitch).

Written for L031 (stage 1):
    brick_tex / cloth_tex / oak_tex / maple_tex / paper_tex   tileable textures (numpy, deterministic, built once a
                  process; tiled with drawImageRect, no shaders)
    MillBoard     the whole world: the sky outside, the brick mill (storeys, beams, floors, columns, windows, the line
                  shaft with hangers, pulleys and belts, the floor machines between the looms), the LOOMS (stations), the
                  SIGNS (J painted; U blank until PaintMark), the roof with its bell cupola, the granite foundation and the
                  mill race, the legend plate. Far away one cached image; close up live vectors. Live every frame: the
                  window skies (sky(t)) and the running shaft (lit_s(t)). base(c, res, rect, t) redraws the plain board.
    BoardBand     the caption mask: the plain board over the bottom of the frame
    Veil          lets an old cluster sink back into its loom (the plain board drawn over a world rect)
    Flash         a sign is struck: a soft flash, a cobalt ring, a small shake (sound "stamp")
    PaintMark     the chapter's payoff brushed onto its U sign: kicker, line, the accent line in cobalt
    NumeralLit    a J sign's numeral repainted cobalt (the next chapter starts)
    Bobbins       a grid of bobbins (the unit); lit(t) = how many are wound (a float: the last one partly wound)
    MillIcons     a row of small mill-building icons (ONE MILL = ONE PLANT); dark(i) = when icon i goes dark (closes)
    LetterPage    a typed letter / minutes page (RECREATION quoting only published words): grey rows for the rest of the
                  page, the real sentence typed in lines, highlighted in pale cobalt at given times (hi=)
    Clips         two brass clips holding a photo onto the cloth (z above the Print)
    ClothTag      a woven name-tape label laid out pale and lit at lit_t (cobalt edge, dark type)
    LitTxt        kit Txt drawn faint until lit_t (a position laid out on arrival, never half-empty)
    Rule, Arrow, Bracket, Ring, Loop, Ping, Check   marks (copied from L030 and recoloured)
Added by stage 2 (chapters II-III):
    wrap_words    split a quote into typed lines no wider than a width (' '.join(lines) == the quote)
    Tally         tally strokes scratched on the cloth, one per time (gates of five): a count of years
    Dial          a stopwatch whose cobalt sector and hand sweep to N minutes
    InkStamp      a rubber stamp slammed on in ink (double-ruled box, slightly turned)
    FloatSpool    THE FLOAT as one big spool (ILLUSTRATION): thread IN at the top (premiums, now), OUT at the bottom
                  (claims, later), the winding in between turns cobalt (invested)
    Loupe         a brass magnifying glass over a bobbin's foot showing wraps(t) turns of cobalt thread
    BrassPlate    an engraved brass name plate, dull until lit_t (a polish sweep, a cobalt rule)
    CandyBox      a plain box of chocolates from above (ILLUSTRATION: plain shapes, no brand, no lettering)
    Bar           a horizontal bar (a laid-out track, the fill grows); dashed=True: a hatched WHAT-IF part
    DateBeam      an oak timeline beam with brass date plates lit at their times
    MillBoard.machines / set_gap_kind / belt_phase   a storey that is a WORKING textile floor (belts stream and its
                  floor machines move along the whole storey) until t_stop, then everything coasts to rest (ch03: the
                  looms go quiet in 1985); empty by default, so storeys 1-2 draw exactly as stage 1 built them
Added by stage 3 (chapters IV-V):
    Swatches      two cloth swatches (pinked edges) joined by a cobalt zig-zag stitch (4A: GEICO's two halves)
    Creel         a bobbin creel: a wooden rack of pegs, EMPTY by default; lit(t) / placed(t) fill it (4C: the bet, open
                  loop B; chapter VI fills the same racks)
    DropGauge     a glass drop gauge from 0% down, the level falls on cue (4D: 2008)
    Train         a rail track and a train of plain flatcars carrying bobbins that rolls in and stops (4E: BNSF)
    Unwind        a row of bobbins whose thread unwinds (loose cobalt thread spins off) as level(t) falls (5A)
    Gauge         a brass pressure gauge with an arc scale, a cobalt mark and a swinging needle (5B: $1 trillion)
    TallyCounter  a mechanical tally counter whose number wheels run to n and stop (5C: 26,352 checks)
    RosterBoard / NameSlat   the mill office's roster board and enamel name slats that slide in (5D: the handover)
    ScoreCloth    THE SCOREBOARD woven as cloth: 61 pairs of warp threads (real data), a selvedge row of years ahead (5E)
    LogLadder     a wooden ladder as a log scale of share prices, a cobalt thread climbing it (5F)
    DatePlate     a plain painted plate (5F, line 75: plain type only, no colour, no movement, no sound)
Added by stage 4 (chapter VI and the finale):
    ShuttleRace   one row of a shuttle race on one scale (% a year): two lanes, a thread runs out to each value with a
                  wooden loom shuttle at its head (6B: Berkshire vs the S&P 500 over three spans of the table)
    SplitBand     a woven band split in parts woven in on their times (6C: his will, 90% / 10%)
    EndPlate      a small cobalt enamel plate with one short text (the finale: 1A's 12.5¢ returns on the ground floor)
    Halo          a soft cobalt glow round a world rect (the finale: 1A's plate, 6D's index-fund rack)
    MillBoard.spinup / spin_phase   a storey that SPINS UP at t0 to k times speed and keeps running: the whole shaft,
                  belts and floor machines (4F: "The old mill had become a machine.")
All in world px, all with t_in / t_out and bounds(). Later stages: add new reusable items HERE (with a line in this
docstring), not in a chapter module.
"""
import math
import pathlib

import numpy as np
import skia
from engine import (SAMPLING, Item, clamp, color, ease_in_out, ease_out_back, ease_out_cubic, paint,
                    partial_path, ramp)
from engine import draw_text as _engine_draw_text

import kit

_TEXT_K = [1.0]


def draw_text(c, res, text, x, y, size, font="cond", rgb=(40, 36, 40), a=1.0, *args, **kw):
    """engine.draw_text, times the current type factor (1.0 unless an item's type is fading: type_out)"""
    k = _TEXT_K[0]
    if k <= 0.001 or res is None:
        return
    return _engine_draw_text(c, res, text, x, y, size, font, rgb, a * k, *args, **kw)


def type_out(item, t0, dur=0.4):
    """Fade an item's OWN TYPE from t0 over dur while its drawing stays. Sets item.type_out = t0 + dur."""
    orig = item.draw

    def draw(c, res, t, _o=orig):
        _TEXT_K[0] = 1.0 - ramp(t, t0, dur)
        try:
            _o(c, res, t)
        finally:
            _TEXT_K[0] = 1.0
    item.draw = draw
    item.type_out = t0 + dur
    return item


HERE = pathlib.Path(__file__).resolve().parent

# ---------------------------------------------------------------- colours (a brick mill at first light)
BRICK = (104, 50, 38)              # the inside brick walls
BRICK_DK = (58, 28, 22)
MORTAR = (70, 58, 50)
OAK = (92, 64, 40)                 # floor beams
OAK_DK = (52, 34, 20)
MAPLE = (176, 132, 82)             # floorboards
IRON = (62, 74, 70)                # cast iron painted mill green-grey (columns, loom frames, hangers)
IRON_HI = (112, 128, 120)
IRON_DK = (30, 38, 36)
STEEL = (170, 176, 180)            # the line shaft
STEEL_DK = (84, 90, 96)
LEATHER = (150, 96, 52)            # belts
LEATHER_DK = (92, 56, 28)
GRANITE = (118, 116, 110)
CLOTH = (224, 216, 196)            # greige cotton: the stations
CLOTH_DK = (196, 186, 162)
CREAM = (236, 226, 200)            # sign paint, type on brick
PAPER = (240, 234, 220)            # typed letter pages
INK = (40, 36, 40)                 # type on the cloth (dark ink)
PRINT = INK
MUTE = (112, 104, 94)              # notes, sources on the cloth
DIMTXT = (184, 176, 158)           # LitTxt's unlit colour on the cloth (faint, laid out)
GHOST = (170, 162, 144)            # unlit things on the cloth (bare bobbins, skeleton lines)
COBALT = (36, 98, 200)             # THE accent: thread, fills, rings, arrows on the cloth
COBALT_DEEP = (22, 70, 160)        # cobalt as TYPE on the cloth / paper
COBALT_LT = (110, 168, 246)        # cobalt light on dark brick (the running shaft's glint, rings far away)
HILITE = (178, 204, 244)           # a pale cobalt highlighter band on paper (dark type on top)
WOOD = (196, 152, 98)              # bobbin flanges, rollers
WOOD_DK = (132, 92, 50)
WARM = (255, 214, 150)             # lamp light
CHROME = (186, 190, 194)
BRASS = (196, 158, 78)
BRASS_HI = (248, 224, 150)
BRASS_DK = (120, 88, 34)
SKY_EXT = (14, 18, 34)

# ---------------------------------------------------------------- geometry (shared with scene.py)
ZONE_W, ZONE_H = 3800.0, 1760.0    # a loom's cloth panel (content box 3600 x 1600)
CX, RY = 5400.0, 2700.0            # station pitch along a storey, storey pitch (chapter to chapter; storeys go UP)
NCOL, NROW = 6, 6
LABEL_W, LABEL_H = 3400, 1500      # a chapter sign painted on the brick
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the two sign columns
SHAFT_DY = -1130.0                 # the line shaft's centre above a storey's centre
FLOOR_DY = 1190.0                  # the floor surface below a storey's centre (the beam under it to +1350)
CEIL_DY = -1240.0                  # the ceiling beam's bottom above a storey's centre
CORNER_DX = 2300.0                 # the route turns (climbs the stair tower) this far beyond the sign columns
CORNER_R = 420.0
FRAME_W = 70.0                     # the loom's cast-iron frame
_TEX = {}

SKY_KEYS = [(0.00, (8, 12, 28), (24, 28, 56)),          # night: the dying mill
            (0.35, (28, 38, 84), (168, 102, 110)),      # dawn
            (0.70, (68, 102, 168), (246, 176, 110)),    # sunrise
            (1.00, (118, 164, 214), (238, 224, 190))]   # morning


def sky_colors(s):
    s = clamp(s, 0.0, 1.0)
    for (sa, ta, ba), (sb, tb, bb) in zip(SKY_KEYS, SKY_KEYS[1:]):
        if sa <= s <= sb:
            u = (s - sa) / (sb - sa)
            return _mix(ta, tb, u), _mix(ba, bb, u)
    return SKY_KEYS[-1][1], SKY_KEYS[-1][2]


def _rgba_img(arr):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()


def _periodic_noise(n, sigma, seed, m=None):
    """Smooth tileable noise (m x n), unit variance."""
    m = m or n
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((m, n)))
    kx, ky = np.meshgrid(np.fft.fftfreq(n), np.fft.fftfreq(m))
    f *= np.exp(-(kx ** 2 + ky ** 2) * (2 * math.pi * sigma) ** 2 / 2)
    out = np.real(np.fft.ifft2(f))
    return (out - out.mean()) / (out.std() + 1e-9)


def _aniso_noise(n, sx, sy, seed, m=None):
    m = m or n
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((m, n)))
    kx, ky = np.meshgrid(np.fft.fftfreq(n), np.fft.fftfreq(m))
    f *= np.exp(-((kx * 2 * math.pi * sx) ** 2 + (ky * 2 * math.pi * sy) ** 2) / 2)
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


def _shade(rgb, k):
    return tuple(int(clamp(v * k, 0, 255)) for v in rgb)


def _rect_hit(a, b):
    return a.left() < b.right() and b.left() < a.right() and a.top() < b.bottom() and b.top() < a.bottom()


# ====================================================================== path helpers (from L026 ... L030)

def _poly_len(pts):
    cum = [0.0]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        cum.append(cum[-1] + math.hypot(x1 - x0, y1 - y0))
    return cum


def _seg_index(cum, s):
    lo, hi = 0, len(cum) - 2
    while lo < hi:
        mid = (lo + hi) // 2
        if cum[mid + 1] < s:
            lo = mid + 1
        else:
            hi = mid
    return lo


def _poly_point(pts, cum, s):
    s = clamp(s, 0.0, cum[-1])
    i = _seg_index(cum, s)
    seg = cum[i + 1] - cum[i] or 1.0
    u = (s - cum[i]) / seg
    return pts[i][0] + (pts[i + 1][0] - pts[i][0]) * u, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * u


def rounded_polyline(corners, r=CORNER_R, n=10):
    out = [corners[0]]
    for i in range(1, len(corners) - 1):
        (x0, y0), (x1, y1), (x2, y2) = corners[i - 1], corners[i], corners[i + 1]
        d1 = math.hypot(x1 - x0, y1 - y0) or 1.0
        d2 = math.hypot(x2 - x1, y2 - y1) or 1.0
        rr = min(r, d1 / 2, d2 / 2)
        ax, ay = x1 - (x1 - x0) / d1 * rr, y1 - (y1 - y0) / d1 * rr
        bx, by = x1 + (x2 - x1) / d2 * rr, y1 + (y2 - y1) / d2 * rr
        for k in range(n + 1):
            u = k / n
            out.append(((1 - u) ** 2 * ax + 2 * (1 - u) * u * x1 + u * u * bx,
                        (1 - u) ** 2 * ay + 2 * (1 - u) * u * y1 + u * u * by))
    out.append(corners[-1])
    return out


# ====================================================================== textures

def brick_tex():
    """1024 px tile: 4 bricks x 12 courses of soot-dark red brick in running bond, recessed mortar, colour per brick."""
    if "brick" not in _TEX:
        n = 1024
        rows, cols = 12, 4
        ch, cw = n / rows, n / cols
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        r = (yy // ch).astype(int)
        off = (r % 2) * (cw / 2)
        cidx = ((xx + off) // cw).astype(int) % cols
        fy = (yy % ch) / ch
        fx = ((xx + off) % cw) / cw
        mort = ((fy < 0.085) | (fx < 0.03)).astype(np.float32)
        rng = np.random.default_rng(31)
        tone = rng.uniform(0.72, 1.18, (rows, cols))
        hue = rng.uniform(-0.10, 0.10, (rows, cols))
        t = tone[r % rows, cidx]
        h = hue[r % rows, cidx]
        nz = _periodic_noise(n, 3.0, 7) * 0.07 + _periodic_noise(n, 40.0, 8) * 0.10
        base = np.array(BRICK, np.float32)
        img = np.empty((n, n, 3), np.float32)
        img[..., 0] = base[0] * t * (1 + h) * (1 + nz)
        img[..., 1] = base[1] * t * (1 - h * 0.5) * (1 + nz)
        img[..., 2] = base[2] * t * (1 + nz)
        edge = np.clip(np.minimum(fy - 0.085, 1 - fy) * 9, 0, 1) * np.clip(np.minimum(fx - 0.03, 1 - fx) * 20, 0, 1)
        img *= (0.82 + 0.18 * edge)[..., None]
        m = np.array(MORTAR, np.float32) * (1 + _periodic_noise(n, 2.0, 9)[..., None] * 0.10)
        img = img * (1 - mort[..., None]) + m * mort[..., None]
        soot = 1 + _periodic_noise(n, 90.0, 11) * 0.08
        img *= soot[..., None]
        arr = np.clip(img, 0, 255).astype(np.uint8)
        _TEX["brick"] = _rgba_img(np.dstack([arr, np.full((n, n), 255, np.uint8)]))
    return _TEX["brick"]


def cloth_tex():
    """512 px tile of unbleached cotton: fine warp and weft threads, slubs, a soft mottle."""
    if "cloth" not in _TEX:
        n = 512
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        warp = 0.5 + 0.5 * np.sin(xx * 2 * math.pi / 4.0)
        weft = 0.5 + 0.5 * np.sin(yy * 2 * math.pi / 4.0)
        weave = 0.035 * (warp - 0.5) + 0.035 * (weft - 0.5) + 0.03 * ((warp * weft) - 0.25)
        slub = _aniso_noise(n, 0.6, 30.0, 21) * 0.018 + _aniso_noise(n, 30.0, 0.6, 22) * 0.018
        mott = _periodic_noise(n, 50.0, 23) * 0.025
        v = 1 + weave + slub + mott
        base = np.array(CLOTH, np.float32)
        arr = np.clip(base[None, None, :] * v[..., None], 0, 255).astype(np.uint8)
        _TEX["cloth"] = _rgba_img(np.dstack([arr, np.full((n, n), 255, np.uint8)]))
    return _TEX["cloth"]


def paper_tex():
    if "paper" not in _TEX:
        n = 512
        v = 1 + _periodic_noise(n, 2.0, 41) * 0.012 + _periodic_noise(n, 60.0, 42) * 0.02
        base = np.array(PAPER, np.float32)
        arr = np.clip(base[None, None, :] * v[..., None], 0, 255).astype(np.uint8)
        _TEX["paper"] = _rgba_img(np.dstack([arr, np.full((n, n), 255, np.uint8)]))
    return _TEX["paper"]


def oak_tex():
    """1024 x 256 tile of a dark oak beam: long horizontal grain, a few checks."""
    if "oak" not in _TEX:
        n, m = 1024, 256
        g = _aniso_noise(n, 60.0, 1.2, 51, m) * 0.10 + _aniso_noise(n, 8.0, 0.6, 52, m) * 0.05
        base = np.array(OAK, np.float32)
        arr = np.clip(base[None, None, :] * (1 + g)[..., None], 0, 255).astype(np.uint8)
        _TEX["oak"] = _rgba_img(np.dstack([arr, np.full((m, n), 255, np.uint8)]))
    return _TEX["oak"]


def maple_tex():
    """1024 x 256 tile of worn maple floorboards seen edge-on from the front: the boards' ends and a little grain."""
    if "maple" not in _TEX:
        n, m = 1024, 256
        g = _aniso_noise(n, 40.0, 1.0, 61, m) * 0.08
        xx = np.arange(n)[None, :].repeat(m, 0)
        seams = ((xx % 340) < 4).astype(np.float32)
        base = np.array(MAPLE, np.float32)
        v = (1 + g) * (1 - 0.35 * seams)
        arr = np.clip(base[None, None, :] * v[..., None], 0, 255).astype(np.uint8)
        _TEX["maple"] = _rgba_img(np.dstack([arr, np.full((m, n), 255, np.uint8)]))
    return _TEX["maple"]


# ====================================================================== small drawings

def _vgrad(x0, y0, x1, y1, stops, pos=None, a=1.0):
    g = skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                       [color(s, a) for s in stops], pos)
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    return p


def draw_bolt(c, x, y, r, a=1.0):
    c.drawCircle(x + r * 0.25, y + r * 0.35, r, paint((0, 0, 0), 0.4 * a, blur=r * 0.4))
    c.drawCircle(x, y, r, paint(IRON_HI, a))
    c.drawCircle(x - r * 0.25, y - r * 0.25, r * 0.4, paint((190, 200, 192), 0.5 * a))


def arch_path(x, y_top, w, h):
    """A round-arched opening: (x = centre, y_top = the arch's crown), w wide, h tall."""
    r = w / 2
    p = skia.Path()
    p.moveTo(x - r, y_top + h)
    p.lineTo(x - r, y_top + r)
    p.arcTo(skia.Rect.MakeLTRB(x - r, y_top, x + r, y_top + 2 * r), 180, 180, False)
    p.lineTo(x + r, y_top + h)
    p.close()
    return p


def draw_bobbin(c, x, y, w, h, wound=1.0, a=1.0, rgb=COBALT, shadow=True):
    """A wooden bobbin standing up, centre (x, y), flange width w, height h; wound = 0..1 of its barrel wound with thread
    (from the bottom up). Bare barrel = pale wood."""
    fl = h * 0.13
    core_w = w * 0.40
    if shadow:
        c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2 + w * 0.08, y - h / 2 + h * 0.08, w, h), w * 0.2, w * 0.2,
                        paint((0, 0, 0), 0.22 * a, blur=w * 0.12))
    core = skia.Rect.MakeLTRB(x - core_w / 2, y - h / 2 + fl * 0.8, x + core_w / 2, y + h / 2 - fl * 0.8)
    c.drawRect(core, _vgrad(core.left(), 0, core.right(), 0, [_shade(WOOD, 0.8), _shade(WOOD, 1.15), _shade(WOOD, 0.75)], None, a))
    if wound > 0.001:
        top = y + h / 2 - fl - (h - 2 * fl) * clamp(wound)
        tw = w * 0.86
        R = skia.Rect.MakeLTRB(x - tw / 2, top, x + tw / 2, y + h / 2 - fl)
        c.drawRect(R, _vgrad(R.left(), 0, R.right(), 0, [_shade(rgb, 0.62), _shade(rgb, 1.12), _shade(rgb, 0.9),
                                                         _shade(rgb, 0.55)], [0, 0.35, 0.7, 1], a))
        if h > 60:
            step = max(5.0, h * 0.045)
            yy = R.bottom() - step
            lp = paint(_shade(rgb, 0.55), 0.35 * a, stroke=max(1.0, step * 0.18))
            while yy > R.top() + 1:
                c.drawLine(R.left(), yy, R.right(), yy, lp)
                yy -= step
    for fy in (y - h / 2, y + h / 2 - fl):
        Fr = skia.Rect.MakeXYWH(x - w / 2, fy, w, fl)
        c.drawRoundRect(Fr, fl * 0.45, fl * 0.45, _vgrad(Fr.left(), 0, Fr.right(), 0,
                                                         [_shade(WOOD, 0.7), _shade(WOOD, 1.12), _shade(WOOD, 0.72)], None, a))


def draw_mill_icon(c, x, y, w, a=1.0, lit=1.0, ink=INK):
    """A small mill building (front view): brick block, pitched roof, chimney, 2 x 3 windows (warm when lit, dark when
    closed). (x, y) = bottom centre; w wide (height about 0.82 w)."""
    h = w * 0.55
    body = skia.Rect.MakeLTRB(x - w / 2, y - h, x + w / 2, y)
    brick = _mix((150, 130, 116), (150, 70, 52), lit)
    c.drawRect(body, paint(brick, a))
    roof = skia.Path(); roof.moveTo(x - w / 2 - w * 0.04, y - h); roof.lineTo(x, y - h - w * 0.2)
    roof.lineTo(x + w / 2 + w * 0.04, y - h); roof.close()
    c.drawPath(roof, paint(_mix((120, 116, 110), (70, 64, 66), lit), a))
    c.drawRect(skia.Rect.MakeLTRB(x + w * 0.24, y - h - w * 0.30, x + w * 0.34, y - h - w * 0.05),
               paint(_mix((140, 126, 114), (120, 56, 44), lit), a))
    win = _mix((96, 92, 90), WARM, lit)
    for i in range(3):
        for j in range(2):
            wx = x - w * 0.30 + i * w * 0.30
            wy = y - h + h * 0.18 + j * h * 0.42
            c.drawRect(skia.Rect.MakeXYWH(wx - w * 0.07, wy, w * 0.14, h * 0.26), paint(win, a))
    c.drawRect(body, paint(_shade(brick, 0.6), 0.8 * a, stroke=max(2.0, w * 0.02)))


# ====================================================================== the board

FILLERS = ("spinning", "loom", "bales", "crate")


class MillBoard(Item):
    """THE MILL AT FIRST LIGHT, the whole world (see the module docstring).
    MillBoard(zones=[(x, y, label)], ulabels=[(x, y, label)], jlabels=[(x, y, numeral, title, sub, label)],
              path=[(x, y)] (the route: every storey's shaft line joined by the stair climbs), extent=(l, t, r, b),
              bld=(l, t, r, b) (the mill's walls), legend="...")
    Set .film = film (scene.py does) for the running shaft, and .sky = a function t -> 0..1 (night .. morning).
    base(c, res, rect, t) draws the plain board inside rect (t=None: no live layer)."""
    z = -90

    def __init__(self, zones, ulabels, jlabels, path, extent, bld, legend=""):
        super().__init__(-1.0, None, None, False)
        self.zones, self.ulabels, self.jlabels, self.path, self.extent, self.legend = zones, ulabels, jlabels, path, extent, legend
        self.cum = _poly_len(path)
        self.film = None
        self.sky = lambda t: 0.0
        self._ts = self._s = None
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.bld = skia.Rect.MakeLTRB(*bld)
        self.rows = sorted({zy for (_, zy, _) in zones})
        self.cols = sorted({zx for (zx, _, _) in zones})
        # gaps between looms (and between the end looms and the signs): a window, a belt, a machine on the floor
        self.gaps = []
        seed = 0
        for zy in self.rows:
            xs = [X_LEFT + LABEL_W / 2 + 300] + [v for zx in self.cols for v in (zx - ZONE_W / 2 - 80, zx + ZONE_W / 2 + 80)] + \
                 [X_RIGHT - LABEL_W / 2 - 300]
            for i in range(0, len(xs), 2):
                x0, x1 = xs[i], xs[i + 1]
                if x1 - x0 < 600:
                    continue
                seed += 1
                self.gaps.append(((x0 + x1) / 2, zy, x1 - x0, FILLERS[(seed * 3) % len(FILLERS)], seed))
        # the route's arc length at each storey's shaft (for the running shaft): per storey, s along its shaft line
        self.legend_rect = skia.Rect.MakeXYWH(self.bld.left() + 150, self.bld.bottom() + 150, 5000, 420)
        # stage 2: storeys whose textile machines run (where the shaft runs) and then STOP: {storey y: (t_stop, dur)}
        # (empty = as stage 1 built it: belts stream behind the camera, floor machines static)
        self.machines = {}
        # stage 3: storeys that SPIN UP to full speed at t0 and keep running: {storey y: (t0, dur, k)} (ch04: "machine")
        self.spinup = {}

    # ---------------------------------------------------------------- the route
    def point(self, s):
        return _poly_point(self.path, self.cum, s)

    def project(self, x, y):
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
        """How far the shaft runs at t: the camera's progress along the route (never going back), the front moving at
        most 16,000 px a second. Sampled once per process from the camera path, every 0.05 s."""
        if self.film is None:
            return 0.0
        if self._ts is None:
            f = self.film
            ts = np.arange(-0.5, f.duration + 0.55, 0.05)
            s = np.maximum.accumulate(np.array([self.project(f.camera(max(0.0, float(tt)))[0],
                                                             f.camera(max(0.0, float(tt)))[1] + SHAFT_DY) for tt in ts]))
            out = s.copy()
            for i in range(1, len(s)):
                out[i] = min(s[i], out[i - 1] + 16000 * 0.05)
            self._ts, self._s = ts, out
        return float(np.interp(t, self._ts, self._s))

    def row_s(self, zy):
        """(s at the storey's left end, s at its right end, direction +1 left->right / -1) of the route on storey zy"""
        sy = zy + SHAFT_DY
        xl, xr = self.bld.left() + 400, self.bld.right() - 400
        sa, sb = self.project(xl, sy), self.project(xr, sy)
        return sa, sb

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
        s_ = self.sky(t) if t is not None else 0.6
        self._exterior(c, rect, s_)
        if not _rect_hit(rect, self.rect):
            return
        r2 = skia.Rect.MakeLTRB(max(rect.left(), self.rect.left()), max(rect.top(), self.rect.top()),
                                min(rect.right(), self.rect.right()), min(rect.bottom(), self.rect.bottom()))
        far = k <= cs * 1.02
        if not far:
            c.save(); c.clipRect(r2, skia.ClipOp.kIntersect, True)
            self._static(c, res, r2, k)
            c.restore()
        else:
            key = ("mill", id(self))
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
            self._windows(c, res, r2, s_, k)
            self._shaft_live(c, res, r2, t, k)
            if self.machines:
                self._machines_live(c, res, r2, t, k)

    # ---------------------------------------------------------------- outside: sky, ground, mill race
    def _exterior(self, c, rect, s):
        top, bot = sky_colors(s)
        B = self.bld
        c.drawRect(rect, _vgrad(0, self.rect.top(), 0, B.bottom(), [_shade(top, 0.8), bot], None, 1.0))
        g = skia.Rect.MakeLTRB(rect.left(), B.bottom() + 700, rect.right(), rect.bottom())
        if _rect_hit(g, rect):
            c.drawRect(g, paint((22, 24, 26), 1.0))
            # the mill pond / river in front of the mill, holding the sky (dark toward the bottom)
            wr = skia.Rect.MakeLTRB(rect.left(), B.bottom() + 1050, rect.right(), max(rect.bottom(), B.bottom() + 1100))
            c.drawRect(wr, _vgrad(0, wr.top(), 0, B.bottom() + 16000, [_shade(bot, 0.62), _shade(top, 0.45), (10, 14, 24)],
                                  [0.0, 0.45, 1.0], 1.0))
            c.drawRect(skia.Rect.MakeLTRB(rect.left(), wr.top(), rect.right(), wr.top() + 16), paint(_shade(bot, 0.9), 0.6))

    # ---------------------------------------------------------------- the static mill
    def _static(self, c, res, rect, k):
        B = self.bld
        # the walls
        if _rect_hit(rect, B):
            c.save(); c.clipRect(B, skia.ClipOp.kIntersect, True)
            _tile(c, brick_tex(), rect, 1024.0, skia.Paint(), off=(B.left(), B.top()))
            c.restore()
        # foundation (granite) under the ground floor
        fd = skia.Rect.MakeLTRB(B.left() - 120, B.bottom(), B.right() + 120, B.bottom() + 700)
        if _rect_hit(rect, fd):
            c.drawRect(fd, paint(GRANITE, 1.0))
            for i in range(int(fd.width() // 900) + 1):
                x = fd.left() + i * 900 + (_hash(i) * 200)
                c.drawLine(x, fd.top(), x, fd.bottom(), paint((80, 78, 74), 0.8, stroke=14))
            c.drawLine(fd.left(), fd.top() + 350, fd.right(), fd.top() + 350, paint((84, 82, 78), 0.8, stroke=12))
            c.drawRect(fd, paint((0, 0, 0), 0.25, stroke=20))
        # roof and cupola
        self._roof(c, rect)
        for zy in self.rows:
            band = skia.Rect.MakeLTRB(B.left(), zy - RY / 2 - 200, B.right(), zy + RY / 2 + 200)
            if not _rect_hit(rect, band):
                continue
            self._storey(c, res, rect, zy, k)
        for (x, y, lab) in self.zones:
            R = skia.Rect.MakeXYWH(x - ZONE_W / 2 - 200, y - ZONE_H / 2 - 260, ZONE_W + 400, ZONE_H + 520)
            if _rect_hit(rect, R):
                self._loom(c, res, x, y, lab, k)
        for (x, y, lab) in self.ulabels:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - LABEL_W, y - LABEL_H, 2 * LABEL_W, 2 * LABEL_H)):
                self._sign(c, res, x, y, None, None, None, lab, k)
        for (x, y, num, title, sub, lab) in self.jlabels:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - LABEL_W, y - LABEL_H, 2 * LABEL_W, 2 * LABEL_H)):
                self._sign(c, res, x, y, num, title, sub, lab, k)
        if self.legend and _rect_hit(rect, self.legend_rect.makeOutset(200, 200)):
            L = self.legend_rect
            c.drawRoundRect(L.makeOffset(16, 22), 30, 30, paint((0, 0, 0), 0.4, blur=16))
            c.drawRoundRect(L, 30, 30, paint((32, 40, 38), 1.0))
            c.drawRoundRect(L.makeInset(24, 24), 18, 18, paint(BRASS, 0.7, stroke=8))
            sz = min(150, kit.fit(res, self.legend, L.width() - 220, "cond", 0.06))
            draw_text(c, res, self.legend, L.centerX(), L.centerY() + sz * 0.36, sz, "cond", CREAM, 0.9, 0.06, "center")

    def _roof(self, c, rect):
        B = self.bld
        top = B.top()
        R = skia.Rect.MakeLTRB(B.left() - 400, top - 1300, B.right() + 400, top + 40)
        if not _rect_hit(rect, R):
            return
        cor = skia.Rect.MakeLTRB(B.left() - 260, top - 220, B.right() + 260, top + 40)
        c.drawRect(cor, paint(_shade(BRICK, 0.8), 1.0))
        for i in range(int(cor.width() // 240)):
            x = cor.left() + 60 + i * 240
            c.drawRect(skia.Rect.MakeXYWH(x, cor.bottom() - 90, 130, 70), paint(_shade(BRICK, 0.55), 1.0))
        roof = skia.Path(); roof.moveTo(B.left() - 400, top - 220); roof.lineTo(B.left() + 900, top - 1150)
        roof.lineTo(B.right() - 900, top - 1150); roof.lineTo(B.right() + 400, top - 220); roof.close()
        c.drawPath(roof, paint((44, 48, 56), 1.0))
        for j in range(1, 8):
            yy = top - 220 - j * 120
            c.drawLine(B.left() - 400 + j * 160, yy, B.right() + 400 - j * 160, yy, paint((60, 64, 72), 0.8, stroke=10))
        # the bell cupola
        cx = B.centerX()
        tw = skia.Rect.MakeLTRB(cx - 700, top - 2300, cx + 700, top - 1100)
        c.drawRect(tw, paint(_shade(BRICK, 0.85), 1.0))
        c.drawPath(arch_path(cx, top - 2150, 600, 900), paint((20, 22, 30), 1.0))
        cap = skia.Path(); cap.moveTo(cx - 850, top - 2300); cap.lineTo(cx, top - 3100); cap.lineTo(cx + 850, top - 2300); cap.close()
        c.drawPath(cap, paint((40, 44, 52), 1.0))
        c.drawCircle(cx, top - 1820, 150, paint(BRASS_DK, 1.0))
        c.drawRect(skia.Rect.MakeXYWH(cx - 14, top - 3500, 28, 420), paint((60, 60, 60), 1.0))

    def _storey(self, c, res, rect, zy, k):
        B = self.bld
        # soot under the ceiling
        sr = skia.Rect.MakeLTRB(B.left(), zy + CEIL_DY, B.right(), zy + CEIL_DY + 700)
        c.drawRect(sr, _vgrad(0, sr.top(), 0, sr.bottom(), [color_t((0, 0, 0), 0.45), color_t((0, 0, 0), 0.0)]))
        # the gaps: windows, belts, floor machines
        for (gx, gy, gw, kind, seed) in self.gaps:
            if gy != zy:
                continue
            G = skia.Rect.MakeLTRB(gx - gw / 2, zy - RY / 2, gx + gw / 2, zy + RY / 2)
            if not _rect_hit(rect, G):
                continue
            self._gap(c, res, gx, zy, gw, kind, seed, k)
        # columns at the loom edges
        for zx in self.cols:
            for cxx in (zx - ZONE_W / 2 - 230, zx + ZONE_W / 2 + 230):
                self._column(c, cxx, zy)
        for cxx in (X_LEFT + LABEL_W / 2 + 200, X_RIGHT - LABEL_W / 2 - 200):
            self._column(c, cxx, zy)
        # the line shaft (static part): hangers, shaft, pulleys
        y = zy + SHAFT_DY
        x0, x1 = B.left() + 400, B.right() - 400
        hx = x0 + 300
        while hx < x1:
            hp = skia.Path(); hp.moveTo(hx - 120, zy + CEIL_DY); hp.lineTo(hx - 26, y - 10); hp.lineTo(hx + 26, y - 10)
            hp.lineTo(hx + 120, zy + CEIL_DY); hp.close()
            c.drawPath(hp, paint(IRON_DK, 1.0))
            c.drawRect(skia.Rect.MakeXYWH(hx - 60, y - 40, 120, 80), paint(IRON, 1.0))
            hx += 1350
        c.drawRect(skia.Rect.MakeLTRB(x0, y - 24, x1, y + 24), _vgrad(0, y - 24, 0, y + 24, [STEEL_DK, STEEL, (230, 234, 236), STEEL_DK],
                                                                       [0, 0.4, 0.55, 1.0]))
        # the ceiling beam and the floor (beam + maple boards) of this storey
        for (yb, flo) in ((zy - RY / 2, False), (zy + RY / 2, True)):
            beam = skia.Rect.MakeLTRB(B.left(), yb - 110, B.right(), yb + 110)
            if flo:
                fl = skia.Rect.MakeLTRB(B.left(), zy + FLOOR_DY, B.right(), yb - 110)
                _tile(c, maple_tex(), fl, 1024.0, skia.Paint(), off=(B.left(), fl.top()), tile_h=fl.height())
                c.drawLine(B.left(), fl.top(), B.right(), fl.top(), paint((220, 180, 120), 0.5, stroke=6))
            _tile(c, oak_tex(), beam, 1024.0, skia.Paint(), off=(B.left(), beam.top()), tile_h=220.0)
            c.drawRect(beam, paint((0, 0, 0), 0.35, stroke=10))
            bx = B.left() + 500
            while bx < B.right():
                draw_bolt(c, bx, yb, 22)
                bx += 1350

    def _column(self, c, x, zy):
        top, bot = zy + CEIL_DY + 110, zy + FLOOR_DY
        w = 120
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2 + 30, top, x + w / 2 + 40, bot), paint((0, 0, 0), 0.35, blur=24))
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2, top, x + w / 2, bot),
                   _vgrad(x - w / 2, 0, x + w / 2, 0, [IRON_DK, IRON_HI, IRON, IRON_DK], [0, 0.35, 0.6, 1.0]))
        for dx in (-25, 0, 25):
            c.drawLine(x + dx, top + 120, x + dx, bot - 120, paint(IRON_DK, 0.4, stroke=5))
        cap = skia.Path(); cap.moveTo(x - 180, top - 110); cap.lineTo(x + 180, top - 110); cap.lineTo(x + w / 2, top + 60)
        cap.lineTo(x - w / 2, top + 60); cap.close()
        c.drawPath(cap, paint(IRON, 1.0))
        c.drawRect(skia.Rect.MakeLTRB(x - 110, bot - 90, x + 110, bot), paint(IRON, 1.0))

    def _gap(self, c, res, gx, zy, gw, kind, seed, k):
        # window opening (the glass and muntins are drawn live: _windows), granite sill, brick arch
        ww = min(1000.0, gw - 420)
        top = zy - 1060
        h = 1580
        ap = arch_path(gx, top, ww, h)
        c.drawPath(arch_path(gx, top - 90, ww + 180, h + 90), paint(_shade(BRICK, 0.78), 1.0))
        c.drawPath(ap, paint((12, 14, 22), 1.0))
        c.drawRect(skia.Rect.MakeLTRB(gx - ww / 2 - 90, top + h, gx + ww / 2 + 90, top + h + 70), paint(GRANITE, 1.0))
        # the machine on the floor
        fy = zy + FLOOR_DY
        if kind == "spinning":
            fr = skia.Rect.MakeLTRB(gx - 560, fy - 520, gx + 560, fy)
            c.drawRect(fr.makeOffset(20, 20), paint((0, 0, 0), 0.4, blur=20))
            c.drawRect(skia.Rect.MakeLTRB(fr.left(), fr.top() + 330, fr.right(), fr.top() + 380), paint(IRON, 1.0))
            for lx in (fr.left() + 40, fr.right() - 40):
                c.drawRect(skia.Rect.MakeLTRB(lx - 30, fr.top(), lx + 30, fy), paint(IRON, 1.0))
            for i in range(9):
                bx = fr.left() + 130 + i * 107
                draw_bobbin(c, bx, fr.top() + 190, 78, 260, 0.9 if (seed + i) % 4 else 0.25, rgb=(214, 206, 186), shadow=False)
            c.drawRect(skia.Rect.MakeLTRB(fr.left(), fr.top() + 40, fr.right(), fr.top() + 70), paint(IRON_DK, 1.0))
        elif kind == "loom":
            fr = skia.Rect.MakeLTRB(gx - 520, fy - 600, gx + 520, fy)
            c.drawRect(fr.makeOffset(20, 20), paint((0, 0, 0), 0.35, blur=20))
            p = skia.Path(); p.moveTo(fr.left(), fy); p.lineTo(fr.left() + 120, fr.top()); p.lineTo(fr.right() - 120, fr.top())
            p.lineTo(fr.right(), fy)
            c.drawPath(p, paint(IRON, 1.0, stroke=50))
            c.drawLine(fr.left() + 60, fr.top() + 260, fr.right() - 60, fr.top() + 260, paint(IRON, 1.0, stroke=40))
            c.drawCircle(gx, fr.top() + 260, 150, paint(IRON_DK, 1.0, stroke=26))
            c.drawRect(skia.Rect.MakeLTRB(fr.left() + 160, fr.top() + 60, fr.right() - 160, fr.top() + 130), paint(WOOD_DK, 1.0))
        elif kind == "bales":
            for j, (bx, by, bw, bh) in enumerate(((gx - 300, fy - 420, 520, 420), (gx + 260, fy - 360, 460, 360),
                                                   (gx - 40, fy - 760, 480, 340))):
                R = skia.Rect.MakeXYWH(bx - bw / 2, by, bw, bh)
                c.drawRect(R.makeOffset(16, 16), paint((0, 0, 0), 0.4, blur=16))
                c.drawRect(R, paint((206, 196, 172), 1.0))
                for q in range(1, 4):
                    yy = R.top() + q * bh / 4
                    c.drawLine(R.left(), yy, R.right(), yy, paint((120, 100, 70), 0.8, stroke=12))
                c.drawRect(R, paint((150, 138, 112), 0.8, stroke=8))
        else:  # crate of bobbins
            R = skia.Rect.MakeLTRB(gx - 480, fy - 380, gx + 480, fy)
            c.drawRect(R.makeOffset(16, 16), paint((0, 0, 0), 0.4, blur=16))
            for i in range(8):
                draw_bobbin(c, R.left() + 90 + i * 112, R.top() - 40, 84, 230, 0.85, rgb=(208, 198, 176), shadow=False)
            c.drawRect(R, paint(WOOD_DK, 1.0))
            for q in range(1, 3):
                c.drawLine(R.left(), R.top() + q * 126, R.right(), R.top() + q * 126, paint(_shade(WOOD_DK, 0.7), 1.0, stroke=10))
        # the belt from the shaft down to the machine (in front of the window); its pulley on the shaft
        bx = gx + 300
        yb0, yb1 = zy + SHAFT_DY, fy - 420
        c.drawRect(skia.Rect.MakeLTRB(bx - 40, yb0, bx + 40, yb1), _vgrad(bx - 40, 0, bx + 40, 0,
                                                                           [LEATHER_DK, LEATHER, LEATHER_DK]))
        c.drawRoundRect(skia.Rect.MakeLTRB(bx - 70, yb0 - 170, bx + 70, yb0 + 170), 30, 30,
                        _vgrad(bx - 70, 0, bx + 70, 0, [IRON_DK, IRON_HI, IRON_DK]))
        c.drawRoundRect(skia.Rect.MakeLTRB(bx - 60, yb1 - 90, bx + 60, yb1 + 90), 26, 26,
                        _vgrad(bx - 60, 0, bx + 60, 0, [IRON_DK, IRON_HI, IRON_DK]))

    def _loom(self, c, res, x, y, lab, k):
        R = skia.Rect.MakeXYWH(x - ZONE_W / 2, y - ZONE_H / 2, ZONE_W, ZONE_H)
        Fm = R.makeOutset(FRAME_W, FRAME_W)
        c.drawRect(Fm.makeOffset(40, 60), paint((0, 0, 0), 0.5, blur=40))
        # the frame's side posts run to the floor; rollers top and bottom
        for sx in (Fm.left() + 45, Fm.right() - 45):
            c.drawRect(skia.Rect.MakeLTRB(sx - 45, Fm.top() - 160, sx + 45, y + FLOOR_DY), paint(IRON, 1.0))
            c.drawRect(skia.Rect.MakeLTRB(sx - 45, Fm.top() - 160, sx - 20, y + FLOOR_DY), paint(IRON_HI, 0.35))
        c.drawRect(Fm, paint(IRON, 1.0))
        c.drawRect(Fm, paint(IRON_DK, 1.0, stroke=10))
        _tile(c, cloth_tex(), R, 620.0, skia.Paint(), off=(R.left(), R.top()))
        # a soft cloth shading (the stretched panel catches the light at the top)
        c.drawRect(R, _vgrad(0, R.top(), 0, R.bottom(), [color_t((255, 250, 235), 0.10), color_t((0, 0, 0), 0.0),
                                                         color_t((0, 0, 0), 0.08)], [0, 0.5, 1.0]))
        for (ry_, h_) in ((Fm.top() - 120, 120), (Fm.bottom(), 130)):
            rr = skia.Rect.MakeLTRB(Fm.left() - 30, ry_, Fm.right() + 30, ry_ + h_)
            c.drawRoundRect(rr, h_ / 2, h_ / 2, _vgrad(0, rr.top(), 0, rr.bottom(), [WOOD_DK, WOOD, _shade(WOOD, 0.7)]))
        # warp threads running up from the cloth to the warp beam (a fine field just under the beam)
        if k > 0.08:
            tp = paint((206, 198, 178), 0.55, stroke=3)
            xx = R.left() + 10
            while xx < R.right():
                c.drawLine(xx, Fm.top() - 4, xx, Fm.top() - 2, tp)
                xx += 22
        for (bx, by) in ((Fm.left() + 35, Fm.top() + 35), (Fm.right() - 35, Fm.top() + 35),
                         (Fm.left() + 35, Fm.bottom() - 35), (Fm.right() - 35, Fm.bottom() - 35)):
            draw_bolt(c, bx, by, 18)
        # the loom's small number plate (bottom right of the frame)
        if lab and k > 0.05:
            pr = skia.Rect.MakeXYWH(R.right() - 430, R.bottom() + 6, 360, 60)
            c.drawRoundRect(pr, 10, 10, paint(BRASS_DK, 1.0))
            draw_text(c, res, f"LOOM {lab}", pr.centerX(), pr.bottom() - 15, 44, "cond", BRASS_HI, 0.95, 0.12, "center")

    def _sign(self, c, res, x, y, num, title, sub, lab, k):
        S = skia.Rect.MakeXYWH(x - LABEL_W / 2, y - LABEL_H / 2, LABEL_W, LABEL_H)
        # the lamp above it: a green enamel shade on a drop, a warm pool on the brick
        c.drawCircle(x, y - 180, 2100, paint(WARM, 0.10, blur=700))
        c.drawLine(x, y + CEIL_DY, x, y - LABEL_H / 2 - 260, paint((20, 20, 20), 1.0, stroke=10))
        sh = skia.Path(); sh.moveTo(x - 60, y - LABEL_H / 2 - 290); sh.lineTo(x + 60, y - LABEL_H / 2 - 290)
        sh.lineTo(x + 220, y - LABEL_H / 2 - 170); sh.lineTo(x - 220, y - LABEL_H / 2 - 170); sh.close()
        c.drawPath(sh, paint((40, 70, 56), 1.0))
        c.drawCircle(x, y - LABEL_H / 2 - 160, 48, paint((255, 236, 196), 1.0))
        # the painted panel (paint worn thin: the brick shows through a little)
        c.drawRect(S, paint(CREAM, 0.90))
        c.drawRect(S.makeInset(70, 70), paint(_shade(BRICK, 0.7), 0.85, stroke=16))
        c.drawRect(S, paint((0, 0, 0), 0.10, stroke=8))
        if num is not None:
            draw_text(c, res, num, S.left() + 260, y + 300, 700, "slab", _shade(BRICK, 0.62), 1.0, 0.0, "left")
            tx = S.left() + 260 + kit.text_width(res, num, 700, "slab", 0.0) + 170
            tw = S.right() - 200 - tx
            sz = min(250, kit.fit(res, title, tw, "slab", 0.02))
            draw_text(c, res, title, tx, y + 40, sz, "slab", INK, 1.0, 0.02, "left")
            sz2 = min(105, kit.fit(res, sub, tw, "cond", 0.06))
            draw_text(c, res, sub, tx, y + 210, sz2, "cond", MUTE, 1.0, 0.06, "left")
        else:
            # a blank panel: faint pencil guide lines where the payoff will be painted
            for gy in (y - 360, y + 40, y + 300):
                c.drawLine(S.left() + 260, gy, S.right() - 260, gy, paint((150, 140, 124), 0.35, stroke=5))

    # ---------------------------------------------------------------- live layers
    def _windows(self, c, res, rect, s, k):
        top_c, bot_c = sky_colors(s)
        for (gx, gy, gw, kind, seed) in self.gaps:
            ww = min(1000.0, gw - 420)
            topy = gy - 1060
            h = 1580
            W = skia.Rect.MakeLTRB(gx - ww / 2, topy, gx + ww / 2, topy + h)
            if not _rect_hit(rect, W):
                continue
            ap = arch_path(gx, topy, ww, h)
            c.save(); c.clipPath(ap, skia.ClipOp.kIntersect, True)
            c.drawRect(W, _vgrad(0, W.top(), 0, W.bottom(), [top_c, bot_c]))
            if s > 0.45:          # the sun's glow low in the panes
                c.drawCircle(gx - ww * 0.2, W.bottom() - 150, ww * 0.9, paint(_mix(bot_c, (255, 236, 200), 0.6),
                                                                              0.35 * clamp((s - 0.45) / 0.4), blur=ww * 0.3))
            # muntins: 2 lights wide, 4 high, a round head
            mp = paint((30, 30, 32), 1.0, stroke=26)
            c.drawLine(gx, W.top(), gx, W.bottom(), mp)
            for q in range(1, 4):
                yy = W.top() + ww / 2 + q * (h - ww / 2) / 4
                c.drawLine(W.left(), yy, W.right(), yy, mp)
            c.drawLine(W.left(), W.top() + ww / 2, W.right(), W.top() + ww / 2, mp)
            c.restore()
            c.drawPath(ap, paint((26, 24, 24), 1.0, stroke=34))
            # the belt in front of the window (redrawn over the glass), its pulley
            bx = gx + 300
            if bx - 40 < W.right():
                yb0, yb1 = gy + SHAFT_DY, gy + FLOOR_DY - 420
                c.drawRect(skia.Rect.MakeLTRB(bx - 40, max(yb0 + 170, W.top()), bx + 40, min(yb1 - 90, W.bottom() + 70)),
                           _vgrad(bx - 40, 0, bx + 40, 0, [LEATHER_DK, LEATHER, LEATHER_DK]))
            # a little light falls in through the glass onto the bricks round the window
            c.drawCircle(gx, gy + 400, 900, paint(_mix(bot_c, top_c, 0.3), 0.05 + 0.10 * s, blur=500))

    def _shaft_live(self, c, res, rect, t, k):
        ls = self.lit_s(t)
        if ls <= 0:
            return
        B = self.bld
        for zy in self.rows:
            y = zy + SHAFT_DY
            if y + 300 < rect.top() or y - 300 > rect.bottom():
                continue
            x0, x1 = B.left() + 400, B.right() - 400
            sa, sb = self.project(x0, y), self.project(x1, y)
            spun = zy in self.spinup and t > self.spinup[zy][0]          # stage 3: the whole storey runs, fast
            if ls <= min(sa, sb) and not spun:
                continue
            # the running part of this storey's shaft: from where the route entered the storey to the front
            if spun:
                xa, xb = x0, x1
            elif sa < sb:
                xr = x0 + (x1 - x0) * clamp((ls - sa) / (sb - sa))
                xa, xb = x0, xr
            else:
                xl = x1 - (x1 - x0) * clamp((ls - sb) / (sa - sb))
                xa, xb = xl, x1
            xa, xb = max(xa, rect.left() - 200), min(xb, rect.right() + 200)
            if xb <= xa:
                continue
            ph = ((self.spin_phase(zy, t) if spun else t) * 5.0) % 1.0
            phb = ph
            # the turning shaft: streaks run round it (seen as short highlights sliding along), a cobalt glint
            gp = paint(COBALT_LT, 0.55, stroke=10)
            c.drawLine(xa, y, xb, y, paint(COBALT_LT, 0.20 + (0.16 * self.spin_u(zy, t) if spun else 0.0), stroke=40, blur=18))
            c.drawLine(xa, y - 2, xb, y - 2, gp)
            step = 240.0
            xx = math.floor(xa / step) * step + ph * step
            sp = paint((250, 252, 255), 0.75, stroke=8)
            while xx < xb:
                c.drawLine(xx, y - 18, xx + 60, y - 18, sp)
                xx += step
            # pulley faces and belts in the running part stream (lacing marks move down the belts)
            for (gx, gy, gw, kind, seed) in self.gaps:
                if gy != zy or zy in self.machines or spun:     # (a machine / spun-up storey's belts: _machines_live)
                    continue
                bx = gx + 300
                if not (xa <= bx <= xb):
                    continue
                yb0, yb1 = gy + SHAFT_DY, gy + FLOOR_DY - 420
                for q in range(4):
                    yy = yb0 - 150 + ((phb + q / 4) % 1.0) * 300
                    c.drawLine(bx - 66, yy, bx + 66, yy, paint((220, 226, 224), 0.45, stroke=10))
                lace = 260.0
                yy = yb0 + 170 + (phb * lace)
                while yy < yb1 - 90:
                    c.drawLine(bx - 36, yy, bx + 36, yy, paint((60, 34, 16), 0.8, stroke=12))
                    yy += lace


    # ---------------------------------------------------------------- stage 2: textile machines that run, then stop
    def belt_phase(self, zy, t):
        """Seconds of belt travel on storey zy at t: t itself while running; after the stop it eases to rest (the
        velocity falls linearly to zero over dur), so belts and machines coast to a halt."""
        t_stop, dur = self.machines[zy]
        if t <= t_stop:
            return t
        u = clamp((t - t_stop) / dur)
        return t_stop + dur * (u - u * u / 2)

    def spin_u(self, zy, t):
        """stage 3: 0..1, how far storey zy has spun up (its speed goes from 1 to k over dur)"""
        t0, dur, k = self.spinup[zy]
        return clamp((t - t0) / dur)

    def spin_phase(self, zy, t):
        """stage 3: seconds of belt travel on a storey that spins up at t0: speed 1 (the normal run) rising linearly to
        k over dur, then k for good; continuous with the normal phase (t) at t0."""
        t0, dur, k = self.spinup[zy]
        if t <= t0:
            return t
        d = t - t0
        extra = (k - 1) * (d * d / (2 * dur) if d < dur else dur / 2 + (d - dur))
        return t + extra

    def set_gap_kind(self, x, y, kind):
        """stage 2: choose the floor machine of the gap nearest (x, y) (before the first frame is drawn)"""
        i = min(range(len(self.gaps)), key=lambda j: (self.gaps[j][0] - x) ** 2 + (self.gaps[j][1] - y) ** 2)
        gx, gy, gw, _, seed = self.gaps[i]
        self.gaps[i] = (gx, gy, gw, kind, seed)

    def _machines_live(self, c, res, rect, t, k):
        """A storey in self.machines is a WORKING textile floor: along the whole storey its belts stream and its floor
        machines move (the spindles of a spinning frame whirl: light streaks across the wound bobbins; a loom's flywheel
        turns and its shuttle flies), whatever the camera does; at t_stop everything coasts to rest (belt_phase) and
        stays still. (The line shaft itself is untouched: it keeps running behind the camera.)"""
        for zy in list(self.machines) + [z_ for z_ in self.spinup if t > self.spinup[z_][0] and z_ not in self.machines]:
            if zy + RY / 2 < rect.top() or zy - RY / 2 > rect.bottom():
                continue
            if zy in self.machines:
                ph = phm = self.belt_phase(zy, t)
            else:                                   # stage 3: spun up (belts continue their phase; machines start at rest)
                ph = self.spin_phase(zy, t)
                phm = ph - self.spinup[zy][0]
            phb = (ph * 5.0) % 1.0
            fy = zy + FLOOR_DY
            for (gx, gy, gw, kind, seed) in self.gaps:
                if gy != zy or gx + 800 < rect.left() or gx - 800 > rect.right():
                    continue
                # the belt and its pulleys
                bx = gx + 300
                yb0, yb1 = gy + SHAFT_DY, fy - 420
                for q in range(4):
                    yy = yb0 - 150 + ((phb + q / 4) % 1.0) * 300
                    c.drawLine(bx - 66, yy, bx + 66, yy, paint((220, 226, 224), 0.45, stroke=10))
                lace = 260.0
                yy = yb0 + 170 + (phb * lace)
                while yy < yb1 - 90:
                    c.drawLine(bx - 36, yy, bx + 36, yy, paint((60, 34, 16), 0.8, stroke=12))
                    yy += lace
                if kind == "spinning":
                    top = fy - 520
                    for i in range(9):
                        bxx = gx - 560 + 130 + i * 107
                        cyb = top + 190
                        tw = 78 * 0.86
                        for q in range(2):
                            u = (phm * 3.1 + q * 0.5 + i * 0.13) % 1.0
                            xx = bxx - tw / 2 + u * tw
                            c.drawLine(xx, cyb - 70, xx, cyb + 95, paint((255, 252, 240), 0.55 * math.sin(math.pi * u), stroke=7))
                elif kind == "loom":
                    top = fy - 600
                    cxw, cyw = gx, top + 260
                    ang = phm * 2 * math.pi * 1.4
                    for q in range(4):
                        a_ = ang + q * math.pi / 2
                        c.drawLine(cxw, cyw, cxw + 140 * math.cos(a_), cyw + 140 * math.sin(a_), paint(IRON_DK, 1.0, stroke=20))
                    c.drawCircle(cxw, cyw, 34, paint(IRON_HI, 1.0))
                    sx = gx + 300 * math.sin(phm * 2 * math.pi * 1.1)
                    R = skia.Rect.MakeLTRB(sx - 90, top + 66, sx + 90, top + 124)
                    c.drawRoundRect(R, 26, 26, _vgrad(0, R.top(), 0, R.bottom(), [WOOD, _shade(WOOD, 0.7)]))

def color_t(rgb, a):
    """a colour tuple with alpha for _vgrad (rgba)"""
    return (rgb[0], rgb[1], rgb[2], a)


def _vgrad(x0, y0, x1, y1, stops, pos=None, a=1.0):     # noqa: F811  (re-defined to accept rgba stops)
    cols = []
    for s in stops:
        if len(s) == 4:
            cols.append(color(s[:3], s[3] * a))
        else:
            cols.append(color(s, a))
    g = skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], cols, pos)
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    return p


# ====================================================================== masks

class BoardBand(Item):
    """The caption mask: the plain board over everything below `top` (a fraction of the frame height), soft edge.
    BoardBand(film, board, top=0.80, soft=0.03)"""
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
    """Lets an old cluster sink back into its loom: the plain board drawn over a world rect at `strength`; t_out lifts
    it again.  Veil(board, x0, y0, x1, y1, t_in, t_out=None, strength=0.8, dur=0.5)"""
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


# ====================================================================== the turn's signs

class Flash(Item):
    """A sign is struck: a soft flash over it, a cobalt ring that grows and fades, a small shake (sound "stamp").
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
        p = paint((255, 246, 226), self.flash * fl); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawRect(r, p)
        s = 1 + 0.12 * ease_out_cubic(u)
        rr = skia.Rect.MakeXYWH(self.x - self.w * s / 2, self.y - self.h * s / 2, self.w * s, self.h * s)
        c.drawRect(rr, paint(COBALT_LT, 0.7 * fl, stroke=22))


class PaintMark(Item):
    """The chapter's payoff BRUSHED ONTO its U sign at t_in (the sign-writer's paint goes on left -> right, line by line):
    a small kicker, the line, and the accent line in cobalt. PaintMark(x, y, t_in, kicker, line, accent)"""
    z = 64

    def __init__(self, x, y, t_in, kicker="", line="", accent="", t_out=None, sfx=True, dur=0.55):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.kicker, self.line, self.accent, self.dur = x, y, kicker, line, accent, dur
        self.w = LABEL_W - 520

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - LABEL_W, self.y - LABEL_H, LABEL_W * 2, LABEL_H * 2)

    def cues(self):
        return [("stamp", self.t_in, 0.5, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.02, 3, 0.18)]

    def _sizes(self, res):
        return (100, min(200, kit.fit(res, self.line, self.w, "slab", 0.02)),
                min(130, kit.fit(res, self.accent, self.w, "cond", 0.04)))

    def texts_for_check(self, res):
        s0, s1, s2 = self._sizes(res)
        return [(self.kicker, s0, "cond", (self.x, self.y - 360)), (self.line, s1, "slab", (self.x, self.y + 60)),
                (self.accent, s2, "cond", (self.x, self.y + 330))]

    def draw(self, c, res, t):
        f = self.fade(t)
        if f <= 0 or t < self.t_in:
            return
        s0, s1, s2 = self._sizes(res)
        rows = [(self.kicker, s0, "cond", MUTE, self.y - 360, 0.12, 0.0),
                (self.line, s1, "slab", INK, self.y + 60, 0.02, 0.12),
                (self.accent, s2, "cond", COBALT_DEEP, self.y + 330, 0.04, 0.30)]
        for (txt, sz, font, rgb, yb, tr, dly) in rows:
            u = ease_in_out(ramp(t, self.t_in + dly, self.dur))
            if u <= 0 or not txt:
                continue
            w = kit.text_width(res, txt, sz, font, tr)
            x0 = self.x - w / 2
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - 40, yb - sz * 1.2, x0 - 40 + (w + 80) * u, yb + sz * 0.4))
            draw_text(c, res, txt, self.x, yb, sz, font, rgb, f, tr, "center")
            c.restore()
            if u < 1:     # the brush's wet edge
                bx = x0 - 40 + (w + 80) * u
                c.drawRect(skia.Rect.MakeLTRB(bx - 30, yb - sz * 0.9, bx, yb + sz * 0.2), paint(rgb, 0.25 * f, blur=12))


class NumeralLit(Item):
    """A J sign's numeral is repainted COBALT as the next chapter starts (a small flash, a ring).
    NumeralLit(x, y, t_in, numeral) (x, y = the sign's centre)."""
    z = 64

    def __init__(self, x, y, t_in, numeral, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.numeral = x, y, numeral

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - LABEL_W, self.y - LABEL_H, LABEL_W * 2, LABEL_H * 2)

    def cues(self):
        return [("pop", self.t_in, 0.45, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.15)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - LABEL_W / 2, self.y - LABEL_H / 2, LABEL_W, LABEL_H)
        draw_text(c, res, self.numeral, R.left() + 260, self.y + 300, 700, "slab", COBALT_DEEP, a, 0.0, "left")
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            c.drawRect(R.makeOutset(60 + 160 * (1 - fl), 60 + 160 * (1 - fl)), paint(COBALT_LT, 0.55 * fl, stroke=22))


# ====================================================================== the unit: bobbins

class Bobbins(Item):
    """A grid of bobbins (the unit: ONE BOBBIN = ..., one pitch per comparison). (x, y) = the TOP-LEFT bobbin's centre;
    cols x rows at (px, py); w x h each; lit(t) = how many are wound (a float: the last one partly wound), or a number;
    order 'rows' (left -> right, top -> bottom), 'up' (bottom row first, left -> right) or 'cols'. n = cols * rows
    unless given. rgb = the thread (COBALT by default; INK for a neutral count).
    Bobbins(x, y, cols, rows, px, py, w, h, t_in, lit=0, order='rows', n=None, rgb=COBALT)"""
    z = 22

    def __init__(self, x, y, cols, rows, px, py, w, h, t_in, lit=0.0, order="rows", n=None, rgb=COBALT, t_out=None,
                 z=None, sfx=False, bare_a=0.9):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.rows, self.px, self.py, self.w, self.h = x, y, cols, rows, px, py, w, h
        self.lit, self.order, self.rgb, self.bare_a = lit, order, rgb, bare_a
        self.n = n if n is not None else cols * rows

    def pos(self, i):
        if self.order == "cols":
            cc, rr = i // self.rows, i % self.rows
        elif self.order == "up":
            cc, rr = i % self.cols, self.rows - 1 - i // self.cols
        else:
            cc, rr = i % self.cols, i // self.cols
        return self.x + cc * self.px, self.y + rr * self.py

    def right(self):
        return self.x + (self.cols - 1) * self.px + self.w / 2

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h, self.x + self.cols * self.px + self.w,
                                  self.y + self.rows * self.py + self.h)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        n_lit = self.lit(t) if callable(self.lit) else self.lit
        for i in range(self.n):
            x, y = self.pos(i)
            u = clamp(n_lit - i)
            draw_bobbin(c, x, y, self.w, self.h, u, a * (1.0 if u > 0 else self.bare_a), self.rgb,
                        shadow=self.w > 30)


class MillIcons(Item):
    """A row of n small mill-building icons (ONE MILL = ONE PLANT). (x, y) = the FIRST icon's bottom centre; pitch; w.
    dark = a list of times (icon i goes dark at dark[i]; None = never), or a function i -> t.
    MillIcons(x, y, n, pitch, w, t_in, dark=None)"""
    z = 22

    def __init__(self, x, y, n, pitch, w, t_in, dark=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.pitch, self.w, self.dark = x, y, n, pitch, w, dark

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.w * 1.4, self.x + self.n * self.pitch + self.w, self.y + 100)

    def _dt(self, i):
        if self.dark is None:
            return None
        return self.dark(i) if callable(self.dark) else self.dark[i]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for i in range(self.n):
            dt = self._dt(i)
            lit = 1.0 if dt is None else 1.0 - ramp(t, dt, 0.35)
            draw_mill_icon(c, self.x + i * self.pitch, self.y, self.w, a * (0.55 + 0.45 * lit), lit)


# ====================================================================== documents

class LetterPage(Item):
    """A typed page (a RECREATION quoting only published words): off-white paper, a mono header, grey rows standing in
    for the rest of the page (never filler words), the real sentence typed in `lines` (wrapped by the caller) starting at
    row `at`, each line highlighted in pale cobalt at its own time (hi = [(line_index, t), ...], swept left -> right).
    (x, y) = centre; w x h; rot (degrees). footer = a small line at the foot (the source).
    LetterPage(x, y, w, h, t_in, lines, size=80, header='', footer='', hi=(), at=2, rows=9, rot=0)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, lines, size=80, header="", footer="", hi=(), at=2, rows=9, rot=0.0,
                 lead=1.55, hsize=62, t_out=None, z=None, sfx=True, hi_dur=0.4, groups=None):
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
        return -self.w / 2 + self.w * 0.09

    def row_y(self, i):
        top = -self.h / 2 + (self.hs * 3.4 if self.header else self.size * 1.6)
        return top + i * self.lead * self.size

    def line_xy(self, i):
        """world point of the start of typed line i (for marks)"""
        lx, ly = self._L(), self.row_y(self.at + i)
        r = math.radians(self.rot)
        return (self.x + lx * math.cos(r) - ly * math.sin(r), self.y + lx * math.sin(r) + ly * math.cos(r))

    def texts_for_check(self, res):
        out = []
        L = self._L()
        if self.header:
            w = kit.text_width(res, self.header, self.hs, "mono", 0.0)
            out.append((self.header, self.hs, "mono", (self.x + L + w / 2, self.y - self.h / 2 + self.hs * 1.8)))
        for i, s in enumerate(self.lines):
            w = kit.text_width(res, s, self.size, "mono", 0.0)
            out.append((s, self.size, "mono", (self.x + L + w / 2, self.y + self.row_y(self.at + i))))
        if self.footer:
            w = kit.text_width(res, self.footer, self.hs, "cond", 0.05)
            out.append((self.footer, self.hs, "cond", (self.x + L + w / 2, self.y + self.h / 2 - self.hs * 0.9)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(22, 34), paint((0, 0, 0), 0.35 * a, blur=26))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((150, 140, 120), 0.5 * a, stroke=4))
        L = self._L()
        Rr = self.w / 2 - self.w * 0.09
        if self.header:
            draw_text(c, res, self.header, L, -self.h / 2 + self.hs * 1.8, self.hs, "mono", MUTE, a, 0.0, "left")
            c.drawLine(L, -self.h / 2 + self.hs * 2.4, Rr, -self.h / 2 + self.hs * 2.4, paint(MUTE, 0.4 * a, stroke=4))
        his = {i: th for (i, th) in self.hi}
        typed = set(range(self.at, self.at + len(self.lines)))
        for r in range(self.rows):
            yb = self.row_y(r)
            if yb > self.h / 2 - self.hs * 2.2:
                break
            if r in typed:
                i = r - self.at
                s = self.lines[i]
                if i in his:
                    u = ease_in_out(ramp(t, his[i], self.hi_dur))
                    if u > 0:
                        wl = kit.text_width(res, s.rstrip(), self.size, "mono", 0.0)
                        c.drawRect(skia.Rect.MakeLTRB(L - 12, yb - self.size * 0.82, L - 12 + (wl + 24) * u, yb + self.size * 0.24),
                                   paint(HILITE, 0.95 * a))
                draw_text(c, res, s, L, yb, self.size, "mono", INK, a, 0.0, "left")
            else:
                ln = (Rr - L) * (0.55 + 0.4 * _hash(r * 7.3 + self.w))
                c.drawRoundRect(skia.Rect.MakeLTRB(L, yb - self.size * 0.42, L + ln, yb - self.size * 0.12), 8, 8,
                                paint((190, 184, 172), 0.85 * a))
        if self.footer:
            draw_text(c, res, self.footer, L, self.h / 2 - self.hs * 0.9, self.hs, "cond", MUTE, a, 0.05, "left")
        c.restore()


class Clips(Item):
    """Two brass clips holding a photo (or a page) onto the cloth: at the top edge, x ± w * 0.3. Clips(x, y_top, w, t_in)"""
    z = 12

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
        for dx in (-self.w * 0.3, self.w * 0.3):
            R = skia.Rect.MakeXYWH(dx - 46, -60, 92, 150)
            c.drawRoundRect(R.makeOffset(10, 14), 18, 18, paint((0, 0, 0), 0.4 * a, blur=10))
            c.drawRoundRect(R, 18, 18, _vgrad(R.left(), 0, R.right(), 0, [BRASS_DK, BRASS_HI, BRASS, BRASS_DK], None, a))
            c.drawCircle(dx, -20, 14, paint(BRASS_DK, a))
        c.restore()


class ClothTag(Item):
    """A woven name-tape label (cream tape, a cobalt edge when lit): laid out pale from t_in and lit at lit_t. (x, y) =
    centre. ClothTag(x, y, w, h, t_in, lit_t, text, size=None, align='left', pre=None)"""
    z = 28

    def __init__(self, x, y, w, h, t_in, lit_t, text, size=None, rot=0.0, t_out=None, z=None, sfx=True, align="left",
                 pre=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.text, self.rot = x, y, w, h, lit_t, text, rot
        self.size = size or h * 0.56
        self.align, self.pre = align, pre

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 2, self.w * 2, self.h * 4)

    def cues(self):
        return [("pop", self.lit_t, 0.4, {})] if (self.sfx and self.lit_t is not None) else []

    def _sz(self, res):
        return min(self.size, kit.fit(res, self.text, self.w - 140, "cond", 0.05))

    def texts_for_check(self, res):
        sz = self._sz(res)
        w = kit.text_width(res, self.text, sz, "cond", 0.05)
        cx = self.x if self.align == "center" else self.x - self.w / 2 + 80 + w / 2
        return [(self.text, sz, "cond", (cx, self.y + sz * 0.36))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(8, 12), paint((0, 0, 0), 0.25 * a, blur=10))
        c.drawRect(R, paint(_mix((236, 230, 214), (248, 243, 230), v), a))
        st = paint((150, 140, 120), 0.6 * a, stroke=3); st.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
        c.drawRect(R.makeInset(16, 16), st)
        if v > 0:
            c.drawRect(skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, 30, self.h), paint(COBALT, a * v))
        trgb = _mix((150, 142, 126), INK, v)
        sz = self._sz(res)
        txt = self.pre if (self.pre is not None and self.lit_t is not None and t < self.lit_t) else self.text
        if self.align == "center":
            draw_text(c, res, txt, 0, sz * 0.36, sz, "cond", trgb, a, 0.05, "center")
        else:
            draw_text(c, res, txt, -self.w / 2 + 80, sz * 0.36, sz, "cond", trgb, a, 0.05, "left")
        c.restore()


class LitTxt(kit.Txt):
    """kit Txt drawn in `dim_rgb` from t_in (an unlit label: a position laid out on arrival, never half-empty) until
    lit_t, then lit to rgb over 0.3 s. LitTxt(text, x, y, size, t_in, lit_t, rgb=INK, dim_rgb=DIMTXT, **Txt_kwargs)"""

    def __init__(self, text, x, y, size, t_in, lit_t, rgb=INK, dim_rgb=DIMTXT, **k):
        super().__init__(text, x, y, size, t_in, rgb=rgb, **k)
        self.lit_t, self.lit_rgb, self.dim_rgb = lit_t, rgb, dim_rgb

    def draw(self, c, res, t):
        v = ramp(t, self.lit_t, 0.3)
        self.rgb = tuple(int(self.dim_rgb[i] + (self.lit_rgb[i] - self.dim_rgb[i]) * v) for i in range(3))
        super().draw(c, res, t)


# ====================================================================== marks (copied from L030, recoloured)

class Rule(Item):
    """A straight line that draws on from a to b. Rule((x0, y0), (x1, y1), t_in, dur=0.5, width=12, rgb=INK, dash=None)"""
    z = 60

    def __init__(self, a, b, t_in, dur=0.5, width=12, rgb=None, dash=None, t_out=None, z=None, sfx=False, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.dur, self.wd, self.dash = a, b, dur, width, dash
        self.rgb = rgb if rgb is not None else INK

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
    """A Rule with an arrowhead at b (Oswald has no arrow glyph).  Arrow((x0, y0), (x1, y1), t_in, dur=0.5, width=14, head=70)"""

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

    def __init__(self, x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=COBALT, t_out=None, z=None, sfx=True):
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
    """A plain circle (stroke) drawn on clockwise from 12 o'clock over dur. Ring(x, y, r, t_in, width=10, rgb=COBALT)"""
    z = 20

    def __init__(self, x, y, r, t_in, width=10, rgb=COBALT, dur=0.01, dash=None, ry=None, t_out=None, z=None, sfx=False):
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
    """A rounded rectangle drawn on clockwise from the top-left over dur. Loop(x0, y0, x1, y1, t_in, radii, width, rgb, dur)"""
    z = 20

    def __init__(self, x0, y0, x1, y1, t_in, radii=(60, 60, 60, 60), width=14, rgb=COBALT, dur=0.5, dash=None,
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
    """A cobalt pulse from a point (something lands): two expanding rings. Ping(x, y, t_in, r=260, rings=2)"""
    z = 48

    def __init__(self, x, y, t_in, r=260, rings=2, t_out=None, z=None, sfx=True, rgb=COBALT):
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


class Check(Item):
    """A drawn tick mark. Check(x, y, size, t_in, rgb=COBALT, width=None, dur=0.25)"""
    z = 50

    def __init__(self, x, y, size, t_in, rgb=COBALT, width=None, dur=0.25, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.size, self.rgb, self.wd, self.dur = x, y, size, rgb, width or size * 0.14, dur

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.size, self.y - self.size, self.size * 2, self.size * 2)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        s = self.size
        p = skia.Path(); p.moveTo(self.x - s * 0.42, self.y + s * 0.02); p.lineTo(self.x - s * 0.12, self.y + s * 0.32)
        p.lineTo(self.x + s * 0.45, self.y - s * 0.34)
        q = paint(self.rgb, a, stroke=self.wd); q.setStrokeCap(skia.Paint.kRound_Cap); q.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(partial_path(p, u), q)


class Strike(Item):
    """A pen strike through a word (cobalt or ink), drawn on left -> right. Strike(x0, x1, y, t_in, width=14, rgb=INK)"""
    z = 62

    def __init__(self, x0, x1, y, t_in, width=14, rgb=INK, dur=0.3, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.wd, self.rgb, self.dur = x0, x1, y, width, rgb, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - 100, self.x1 + 100, self.y + 100)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd)
        c.drawLine(self.x0, self.y + 6, self.x0 + (self.x1 - self.x0) * u, self.y - 6 * u, p)


# ====================================================================== stage 2 (chapters II-III, 28 Dec 2026)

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


class Tally(Item):
    """Tally strokes scratched on the cloth, one per time in `times` (gates of five: four uprights and a slash).
    (x, y) = the top-left of the first stroke; h tall; pitch between uprights; gap between gates.
    Tally(x, y, times, h=300, pitch=78, gap=130, width=16, rgb=INK)"""
    z = 24

    def __init__(self, x, y, times, h=300, pitch=78, gap=130, width=16, rgb=INK, t_in=None, t_out=None, z=None, sfx=False,
                 dur=0.14):
        super().__init__(min(times) if t_in is None else t_in, t_out, z, sfx)
        self.x, self.y, self.times, self.h, self.pitch, self.gap, self.wd, self.rgb, self.dur = \
            x, y, list(times), h, pitch, gap, width, rgb, dur

    def stroke(self, i):
        g, j = divmod(i, 5)
        gx = self.x + g * (4 * self.pitch + self.gap)
        if j < 4:
            x = gx + j * self.pitch
            return (x + 4, self.y), (x - 4, self.y + self.h)
        return (gx - self.pitch * 0.45, self.y + self.h * 0.78), (gx + 3.45 * self.pitch, self.y + self.h * 0.22)

    def right(self):
        n = len(self.times)
        g, j = divmod(n - 1, 5)
        return self.x + g * (4 * self.pitch + self.gap) + (3.45 if j == 4 else j) * self.pitch

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 200, self.y - 100, self.right() + 200, self.y + self.h + 100)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        for i, ti in enumerate(self.times):
            u = ease_out_cubic(ramp(t, ti, self.dur))
            if u <= 0:
                continue
            (x0, y0), (x1, y1) = self.stroke(i)
            p = paint(self.rgb, a * 0.92, stroke=self.wd)
            c.drawLine(x0, y0, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, p)


class Dial(Item):
    """A stopwatch: chrome bezel, crown and button on top, a paper face with 60 minute ticks; at t_sweep a cobalt
    sector and the hand sweep from 12 o'clock to `minutes` (of 60) over dur. (x, y) = centre, r = the face's radius.
    Dial(x, y, r, t_in, t_sweep, minutes=15, dur=0.6)"""
    z = 26

    def __init__(self, x, y, r, t_in, t_sweep, minutes=15, dur=0.6, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.t_sweep, self.minutes, self.dur = x, y, r, t_sweep, minutes, dur

    def bounds(self, res):
        R = self.r * 1.6
        return skia.Rect.MakeXYWH(self.x - R, self.y - R * 1.2, 2 * R, 2.4 * R)

    def cues(self):
        return [("ticks", self.t_sweep, 0.45, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        # crown and buttons
        c.drawRoundRect(skia.Rect.MakeXYWH(x - 46, y - r * 1.34, 92, r * 0.28), 14, 14, paint(CHROME, a))
        c.drawRoundRect(skia.Rect.MakeXYWH(x - 80, y - r * 1.42, 160, 56), 18, 18, paint(_shade(CHROME, 0.8), a))
        for sgn in (-1, 1):
            c.save(); c.translate(x, y); c.rotate(sgn * 42)
            c.drawRoundRect(skia.Rect.MakeXYWH(-34, -r * 1.24, 68, r * 0.2), 12, 12, paint(_shade(CHROME, 0.85), a))
            c.restore()
        c.drawCircle(x + r * 0.05, y + r * 0.08, r * 1.14, paint((0, 0, 0), 0.35 * a, blur=r * 0.08))
        c.drawCircle(x, y, r * 1.14, _vgrad(x - r, y - r, x + r, y + r, [(232, 234, 236), CHROME, (120, 124, 128)], None, a))
        c.drawCircle(x, y, r * 1.02, paint((96, 100, 104), a))
        c.drawCircle(x, y, r, paint(PAPER, a))
        u = ease_in_out(ramp(t, self.t_sweep, self.dur))
        sweep = 360.0 * self.minutes / 60.0 * u
        if u > 0:
            pth = skia.Path(); pth.moveTo(x, y)
            pth.arcTo(skia.Rect.MakeXYWH(x - r * 0.92, y - r * 0.92, r * 1.84, r * 1.84), -90, sweep, False); pth.close()
            c.drawPath(pth, paint(COBALT, 0.85 * a))
        for i in range(60):
            ang = math.radians(i * 6 - 90)
            l0 = r * (0.80 if i % 5 == 0 else 0.88)
            c.drawLine(x + math.cos(ang) * l0, y + math.sin(ang) * l0, x + math.cos(ang) * r * 0.95,
                       y + math.sin(ang) * r * 0.95, paint(INK, a, stroke=10 if i % 5 == 0 else 4))
        ang = math.radians(sweep - 90)
        c.drawLine(x, y, x + math.cos(ang) * r * 0.86, y + math.sin(ang) * r * 0.86, paint(INK, a, stroke=14))
        c.drawCircle(x, y, r * 0.07, paint(INK, a))


class InkStamp(Item):
    """A rubber stamp slammed on in ink: a double-ruled box with the text, slightly turned; it lands from 1.25x at
    t_in (sound "stamp", a small shake). InkStamp(text, x, y, size, t_in, rot=-7, rgb=INK)"""
    z = 66

    def __init__(self, text, x, y, size, t_in, rot=-7.0, rgb=INK, t_out=None, z=None, sfx=True, shake=True):
        super().__init__(t_in, t_out, z, sfx)
        self.text, self.x, self.y, self.size, self.rot, self.rgb, self.shake = text, x, y, size, rot, rgb, shake

    def bounds(self, res):
        w = kit.text_width(res, self.text, self.size, "cond", 0.08) + self.size * 2
        return skia.Rect.MakeXYWH(self.x - w, self.y - self.size * 2, 2 * w, self.size * 4)

    def cues(self):
        return [("stamp", self.t_in, 0.5, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.02, 4, 0.18)] if self.shake else []

    def texts_for_check(self, res):
        return [(self.text, self.size, "cond", (self.x, self.y + self.size * 0.4))]

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.16)
        a = self.fade(t) * u
        if a <= 0:
            return
        s = 1.25 - 0.25 * ease_out_cubic(u)
        w = kit.text_width(res, self.text, self.size, "cond", 0.08)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        R = skia.Rect.MakeLTRB(-w / 2 - self.size * 0.45, -self.size * 0.62, w / 2 + self.size * 0.45, self.size * 0.62)
        c.drawRect(R, paint(self.rgb, 0.85 * a, stroke=self.size * 0.07))
        c.drawRect(R.makeInset(self.size * 0.13, self.size * 0.13), paint(self.rgb, 0.85 * a, stroke=self.size * 0.03))
        draw_text(c, res, self.text, 0, self.size * 0.40, self.size, "cond", self.rgb, 0.88 * a, 0.08, "center")
        c.restore()


class FloatSpool(Item):
    """THE FLOAT as one big spool standing on the cloth (an ILLUSTRATION): thread comes IN at the top (premiums, paid
    now) and goes OUT at the bottom (claims, paid later), both to the LEFT; what is wound on the spool in between is
    the float. level(t) = 0..1 of the barrel wound; the thread runs (moving marks) from t_flow_in / t_flow_out; the
    winding turns from plain thread to COBALT at t_invest (the money held is invested).
    (x, y) = centre; w x h. in_y / out_y: the two threads' heights; x_end: where they leave the picture (left).
    FloatSpool(x, y, w, h, t_in, level, t_flow_in, t_flow_out, t_invest, in_y, out_y, x_end)"""
    z = 24

    def __init__(self, x, y, w, h, t_in, level, t_flow_in, t_flow_out, t_invest, in_y, out_y, x_end, t_out=None, z=None,
                 sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.level = x, y, w, h, level
        self.t_fi, self.t_fo, self.t_inv, self.in_y, self.out_y, self.x_end = t_flow_in, t_flow_out, t_invest, in_y, out_y, x_end
        self.fl = h * 0.10

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x_end - 200, self.y - self.h, self.x + self.w, self.y + self.h)

    def barrel(self):
        """(top, bottom) of the barrel between the flanges"""
        return self.y - self.h / 2 + self.fl, self.y + self.h / 2 - self.fl

    def wound_top(self, t):
        b0, b1 = self.barrel()
        return b1 - (b1 - b0) * clamp(self.level(t))

    def _thread(self, c, y0, x_from, x_to, t0, t, a, rgb, toward):
        """a thread from x_from to x_to at height y0, drawn on from t0 (0.35 s), then running (marks moving `toward`)"""
        u = ease_out_cubic(ramp(t, t0, 0.35))
        if u <= 0:
            return
        xe = x_from + (x_to - x_from) * u
        c.drawLine(x_from, y0, xe, y0, paint(rgb, a, stroke=14))
        if u >= 1:
            step = 150.0
            ph = ((t - t0) * 1.6) % 1.0
            lo, hi = min(x_from, x_to), max(x_from, x_to)
            xx = lo + (ph if toward > 0 else 1 - ph) * step
            while xx < hi - 20:
                c.drawLine(xx, y0 - 16, xx + 36, y0 - 16, paint(_shade(rgb, 1.35), 0.55 * a, stroke=6))
                xx += step
            # arrowhead at the end the thread runs to
            ex = x_to
            d = 1 if x_to > x_from else -1
            p = skia.Path(); p.moveTo(ex + d * 30, y0); p.lineTo(ex - d * 50, y0 - 40); p.lineTo(ex - d * 50, y0 + 40); p.close()
            c.drawPath(p, paint(rgb, a))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h, fl = self.x, self.y, self.w, self.h, self.fl
        b0, b1 = self.barrel()
        c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2 + 30, y - h / 2 + 40, w, h), 30, 30, paint((0, 0, 0), 0.25 * a, blur=30))
        core_w = w * 0.40
        core = skia.Rect.MakeLTRB(x - core_w / 2, b0, x + core_w / 2, b1)
        c.drawRect(core, _vgrad(core.left(), 0, core.right(), 0, [_shade(WOOD, 0.8), _shade(WOOD, 1.15), _shade(WOOD, 0.75)], None, a))
        v = ease_in_out(ramp(t, self.t_inv, 0.6))
        thread = _mix((150, 140, 124), COBALT, v)
        top = self.wound_top(t)
        tw = w * 0.86
        if top < b1 - 1:
            R = skia.Rect.MakeLTRB(x - tw / 2, top, x + tw / 2, b1)
            c.drawRect(R, _vgrad(R.left(), 0, R.right(), 0, [_shade(thread, 0.62), _shade(thread, 1.12), _shade(thread, 0.9),
                                                             _shade(thread, 0.55)], [0, 0.35, 0.7, 1], a))
            yy = R.bottom() - 26
            while yy > R.top() + 2:
                c.drawLine(R.left(), yy, R.right(), yy, paint(_shade(thread, 0.55), 0.35 * a, stroke=5))
                yy -= 26
        for fy in (y - h / 2, y + h / 2 - fl):
            Fr = skia.Rect.MakeXYWH(x - w / 2, fy, w, fl)
            c.drawRoundRect(Fr, fl * 0.45, fl * 0.45, _vgrad(Fr.left(), 0, Fr.right(), 0,
                                                             [_shade(WOOD, 0.7), _shade(WOOD, 1.12), _shade(WOOD, 0.72)], None, a))
        # the threads: IN at the top (toward the spool), OUT at the bottom (away from it)
        xl = x - tw / 2
        self._thread(c, self.in_y, self.x_end, xl, self.t_fi, t, a, _mix(INK, COBALT, v * 0.0), +1)
        self._thread(c, self.out_y, xl, self.x_end, self.t_fo, t, a, INK, -1)


class Loupe(Item):
    """A brass-rimmed magnifying glass over the foot of a bobbin: inside, the barrel seen large (pale wood, the lower
    flange), wraps(t) turns of cobalt thread (a float: one wrap = one band). A leader line runs from the glass to the
    point it magnifies. (x, y) = the glass's centre, r its radius; target = (tx, ty).
    Loupe(x, y, r, t_in, wraps, target, band=46)"""
    z = 40

    def __init__(self, x, y, r, t_in, wraps, target, band=46, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.wraps, self.target, self.band = x, y, r, wraps, target, band

    def bounds(self, res):
        R = self.r * 2.2
        tx, ty = self.target
        return skia.Rect.MakeLTRB(min(self.x - R, tx - 100), min(self.y - R, ty - 100), max(self.x + R, tx + 100),
                                  max(self.y + R, ty + 100))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        tx, ty = self.target
        # leader: a fine line from the target to the rim, and a small circle at the target
        ang = math.atan2(y - ty, x - tx)
        c.drawLine(tx, ty, x - math.cos(ang) * r * 1.08, y - math.sin(ang) * r * 1.08, paint(INK, 0.55 * a, stroke=6))
        c.drawCircle(tx, ty, 46, paint(INK, 0.6 * a, stroke=6))
        # the handle (down-right)
        c.save(); c.translate(x, y); c.rotate(40)
        c.drawRoundRect(skia.Rect.MakeXYWH(-34, r * 1.05, 68, r * 0.95), 30, 30,
                        _vgrad(-34, 0, 34, 0, [WOOD_DK, WOOD, WOOD_DK], None, a))
        c.restore()
        # the view inside the glass
        c.save()
        clip = skia.Path(); clip.addCircle(x, y, r); c.clipPath(clip, skia.ClipOp.kIntersect, True)
        c.drawCircle(x, y, r, paint(CLOTH, a))
        core_w = r * 0.9
        flange_top = y + r * 0.40
        core = skia.Rect.MakeLTRB(x - core_w / 2, y - r * 1.2, x + core_w / 2, flange_top)
        c.drawRect(core, _vgrad(core.left(), 0, core.right(), 0, [_shade(WOOD, 0.8), _shade(WOOD, 1.18), _shade(WOOD, 0.75)], None, a))
        n = self.wraps(t) if callable(self.wraps) else self.wraps
        tw = core_w * 1.9
        yb = flange_top
        k = 0
        while n - k > 0.001:
            frac = clamp(n - k)
            R = skia.Rect.MakeLTRB(x - tw / 2, yb - self.band * frac, x + tw / 2, yb)
            c.drawRoundRect(R, 10, 10, _vgrad(R.left(), 0, R.right(), 0, [_shade(COBALT, 0.6), _shade(COBALT, 1.15),
                                                                          _shade(COBALT, 0.85), _shade(COBALT, 0.55)],
                                                [0, 0.35, 0.7, 1], a))
            yb -= self.band + 4
            k += 1
        Fr = skia.Rect.MakeLTRB(x - r * 1.3, flange_top, x + r * 1.3, flange_top + r * 0.4)
        c.drawRect(Fr, _vgrad(0, Fr.top(), 0, Fr.bottom(), [_shade(WOOD, 1.12), _shade(WOOD, 0.7)], None, a))
        # glass sheen
        c.drawCircle(x - r * 0.35, y - r * 0.4, r * 0.55, paint((255, 255, 255), 0.10 * a, blur=r * 0.25))
        c.restore()
        rim = _vgrad(x - r, y - r, x + r, y + r, [BRASS_HI, BRASS, BRASS_DK], None, a)
        rim.setStyle(skia.Paint.kStroke_Style); rim.setStrokeWidth(r * 0.12)
        c.drawCircle(x, y, r * 1.05, rim)
        c.drawCircle(x, y, r * 1.11, paint(BRASS_DK, a, stroke=6))
        c.drawCircle(x, y, r * 0.99, paint(BRASS_HI, 0.6 * a, stroke=6))


class BrassPlate(Item):
    """An engraved brass name plate screwed to the cloth: dull until lit_t, then a polish sweep crosses it and it
    brightens (a cobalt rule under the first row). rows = [(text, size, font, dy), ...] (dy = baseline below centre).
    BrassPlate(x, y, w, h, t_in, lit_t, rows)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, lit_t, rows, t_out=None, z=None, sfx=True, rule=True, rgb=INK):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.rows, self.rule, self.rgb = x, y, w, h, lit_t, rows, rule, rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def cues(self):
        return [("pop", self.lit_t, 0.45, {})] if self.sfx else []

    def _sz(self, res, text, size, font):
        return min(size, kit.fit(res, text, self.w * 0.84, font, 0.03))

    def texts_for_check(self, res):
        return [(tx, self._sz(res, tx, sz, f), f, (self.x, self.y + dy)) for (tx, sz, f, dy) in self.rows]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ease_in_out(ramp(t, self.lit_t, 0.5))
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRoundRect(R.makeOffset(18, 26), 30, 30, paint((0, 0, 0), 0.4 * a, blur=22))
        dull = [_shade(BRASS_DK, 0.95), _shade(BRASS, 0.78), _shade(BRASS_DK, 0.9)]
        bright = [BRASS_DK, BRASS_HI, BRASS, BRASS_DK]
        c.drawRoundRect(R, 30, 30, _vgrad(R.left(), R.top(), R.right(), R.bottom(), dull, None, a))
        if v > 0:
            c.drawRoundRect(R, 30, 30, _vgrad(R.left(), R.top(), R.right(), R.bottom(), bright, [0, 0.35, 0.6, 1], a * v))
        c.drawRoundRect(R.makeInset(36, 36), 18, 18, paint(_shade(BRASS_DK, 0.7), 0.9 * a, stroke=8))
        for (sx, sy) in ((R.left() + 70, R.top() + 70), (R.right() - 70, R.top() + 70), (R.left() + 70, R.bottom() - 70),
                         (R.right() - 70, R.bottom() - 70)):
            c.drawCircle(sx, sy, 22, paint(_shade(BRASS_DK, 0.8), a))
            c.drawLine(sx - 14, sy - 14, sx + 14, sy + 14, paint(_shade(BRASS_DK, 0.5), a, stroke=6))
        # the polish sweep
        u = ramp(t, self.lit_t, 0.7)
        if 0 < u < 1:
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, 30, 30), skia.ClipOp.kIntersect, True)
            sx = R.left() - 300 + (R.width() + 600) * u
            p = skia.Path(); p.moveTo(sx, R.top()); p.lineTo(sx + 160, R.top()); p.lineTo(sx - 40, R.bottom()); p.lineTo(sx - 200, R.bottom())
            p.close()
            c.drawPath(p, paint((255, 250, 225), 0.45 * a, blur=30))
            c.restore()
        trgb = _mix((96, 74, 36), self.rgb, v)
        for i, (tx, sz, f, dy) in enumerate(self.rows):
            s_ = self._sz(res, tx, sz, f)
            draw_text(c, res, tx, self.x + 3, self.y + dy + 4, s_, f, (255, 240, 200), 0.35 * a, 0.03, "center")   # engraving lip
            draw_text(c, res, tx, self.x, self.y + dy, s_, f, trgb, a, 0.03, "center")
            if i == 0 and self.rule and v > 0:
                w_ = kit.text_width(res, tx, s_, f, 0.03)
                c.drawLine(self.x - w_ / 2 * v, self.y + dy + s_ * 0.22, self.x + w_ / 2 * v, self.y + dy + s_ * 0.22,
                           paint(COBALT, a, stroke=16))


class CandyBox(Item):
    """A plain box of chocolates seen from above (an ILLUSTRATION in plain shapes: no brand, no lettering): a dark card
    tray, pleated paper cups, round chocolates. (x, y) = centre; cols x rows at pitch. Pieces settle into their cups
    from t_in, one after another (stagger). CandyBox(x, y, cols, rows, pitch, t_in)"""
    z = 22

    def __init__(self, x, y, cols, rows, pitch, t_in, stagger=0.02, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.rows, self.pitch, self.stagger = x, y, cols, rows, pitch, stagger

    def rect(self):
        w, h = self.cols * self.pitch + self.pitch * 0.5, self.rows * self.pitch + self.pitch * 0.5
        return skia.Rect.MakeXYWH(self.x - w / 2, self.y - h / 2, w, h)

    def bounds(self, res):
        return self.rect().makeOutset(200, 200)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = self.rect()
        c.drawRoundRect(R.makeOffset(24, 34), 26, 26, paint((0, 0, 0), 0.4 * a, blur=26))
        c.drawRoundRect(R.makeOutset(26, 26), 30, 30, paint((236, 228, 210), a))          # the box's white rim
        c.drawRoundRect(R, 18, 18, paint((74, 44, 34), a))                                  # the dark tray
        p = self.pitch
        for j in range(self.rows):
            for i in range(self.cols):
                cx = R.left() + p * 0.75 + i * p
                cy = R.top() + p * 0.75 + j * p
                k = j * self.cols + i
                # pleated cup
                cup = paint((196, 168, 128), a)
                c.drawCircle(cx, cy, p * 0.44, cup)
                for q in range(16):
                    ang = q * math.pi / 8
                    c.drawLine(cx + math.cos(ang) * p * 0.30, cy + math.sin(ang) * p * 0.30, cx + math.cos(ang) * p * 0.44,
                               cy + math.sin(ang) * p * 0.44, paint((150, 120, 84), 0.7 * a, stroke=4))
                u = ease_out_cubic(ramp(t, self.t_in + 0.15 + k * self.stagger, 0.3))
                if u <= 0:
                    continue
                s = 1.15 - 0.15 * u
                rr = p * 0.33 * s
                shade = (64 + (k * 37) % 30, 36 + (k * 17) % 14, 26)
                c.drawCircle(cx + 6, cy + 10, rr, paint((0, 0, 0), 0.35 * a * u, blur=8))
                c.drawCircle(cx, cy, rr, _vgrad(cx - rr, cy - rr, cx + rr, cy + rr, [_shade(shade, 1.5), shade, _shade(shade, 0.7)],
                                                None, a * u))
                if k % 3 == 0:     # a piped swirl on some
                    sw = skia.Path(); sw.moveTo(cx - rr * 0.5, cy); sw.quadTo(cx, cy - rr * 0.6, cx + rr * 0.5, cy)
                    c.drawPath(sw, paint(_shade(shade, 1.7), 0.8 * a * u, stroke=6))
                c.drawCircle(cx - rr * 0.35, cy - rr * 0.35, rr * 0.22, paint((255, 240, 220), 0.25 * a * u))


class Bar(Item):
    """A horizontal bar on the cloth: a faint track laid out from t_in (full length), the fill growing left -> right
    from t_grow (dur). dashed=True: a WHAT-IF part (hatched, dashed edge) drawn from frac0 to 1 of the length, the solid
    part 0..frac0. Bar(x0, y, length, h, t_in, t_grow, rgb=INK, dashed=False, frac0=0.0)"""
    z = 22

    def __init__(self, x0, y, length, h, t_in, t_grow, rgb=INK, dashed=False, frac0=0.0, dur=0.6, t_solid=None, t_out=None,
                 z=None, sfx=False, track=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.len, self.h, self.t_grow, self.rgb, self.dashed, self.frac0, self.dur = \
            x0, y, length, h, t_grow, rgb, dashed, frac0, dur
        self.t_solid = t_solid if t_solid is not None else t_grow
        self.track = track

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - self.h, self.x0 + self.len + 100, self.y + self.h)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        top, bot = self.y - self.h / 2, self.y + self.h / 2
        if self.track:
            st = paint(GHOST, 0.8 * a, stroke=5); st.setPathEffect(skia.DashPathEffect.Make([18, 14], 0))
            c.drawRect(skia.Rect.MakeLTRB(self.x0, top, self.x0 + self.len, bot), st)
        if self.dashed:
            us = ease_out_cubic(ramp(t, self.t_solid, self.dur))
            xs = self.x0 + self.len * self.frac0 * us
            if us > 0:
                c.drawRect(skia.Rect.MakeLTRB(self.x0, top, xs, bot), paint(self.rgb, a))
            u = ease_out_cubic(ramp(t, self.t_grow, self.dur))
            if u > 0:
                xa = self.x0 + self.len * self.frac0
                xb = xa + self.len * (1 - self.frac0) * u
                R = skia.Rect.MakeLTRB(xa, top, xb, bot)
                c.save(); c.clipRect(R)
                c.drawRect(R, paint(HILITE, 0.55 * a))
                xx = xa - self.h
                while xx < xb:
                    c.drawLine(xx, bot, xx + self.h, top, paint(COBALT, 0.55 * a, stroke=8))
                    xx += 46
                c.restore()
                dp = paint(COBALT, a, stroke=8); dp.setPathEffect(skia.DashPathEffect.Make([30, 18], 0))
                c.drawRect(R, dp)
        else:
            u = ease_out_cubic(ramp(t, self.t_grow, self.dur))
            if u > 0:
                c.drawRect(skia.Rect.MakeLTRB(self.x0, top, self.x0 + self.len * u, bot),
                           _vgrad(0, top, 0, bot, [_shade(self.rgb, 1.2), self.rgb, _shade(self.rgb, 0.8)], None, a))


class DateBeam(Item):
    """A short oak timeline beam with small brass date plates screwed onto it, each lit at its time (bright brass, a
    cobalt rule). plates = [(x, year_text, lit_t), ...]. DateBeam(x0, x1, y, t_in, plates, h=90)"""
    z = 26

    def __init__(self, x0, x1, y, t_in, plates, h=90, size=96, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.plates, self.h, self.size = x0, x1, y, list(plates), h, size

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 300, self.x1 + 200, self.y + 300)

    def cues(self):
        return [("pop", lt, 0.35, {}) for (_, _, lt) in self.plates] if self.sfx else []

    def texts_for_check(self, res):
        return [(txt, self.size, "slab", (x, self.y + self.size * 0.33)) for (x, txt, _) in self.plates]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeLTRB(self.x0, self.y - self.h / 2, self.x1, self.y + self.h / 2)
        c.drawRect(R.makeOffset(12, 20), paint((0, 0, 0), 0.35 * a, blur=16))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, oak_tex(), R, 1024.0, pp, off=(R.left(), R.top()), tile_h=R.height())
        c.drawRect(R, paint(OAK_DK, a, stroke=6))
        for (x, txt, lt) in self.plates:
            v = ease_in_out(ramp(t, lt, 0.4))
            w = kit.text_width(res, txt, self.size, "slab", 0.02) + 120
            P = skia.Rect.MakeXYWH(x - w / 2, self.y - self.size * 0.72, w, self.size * 1.44)
            c.drawRoundRect(P.makeOffset(8, 12), 16, 16, paint((0, 0, 0), 0.35 * a, blur=10))
            c.drawRoundRect(P, 16, 16, _vgrad(P.left(), P.top(), P.right(), P.bottom(),
                                              [_mix(_shade(BRASS_DK, 0.9), BRASS_DK, v), _mix(_shade(BRASS, 0.75), BRASS_HI, v),
                                               _mix(_shade(BRASS_DK, 0.9), BRASS, v)], None, a))
            for sx in (P.left() + 28, P.right() - 28):
                c.drawCircle(sx, self.y, 11, paint(_shade(BRASS_DK, 0.7), a))
            draw_text(c, res, txt, x, self.y + self.size * 0.33, self.size, "slab", _mix((110, 86, 44), INK, v), a, 0.02, "center")
            if v > 0:
                c.drawLine(x - (w / 2 - 40) * v, P.bottom() + 26, x + (w / 2 - 40) * v, P.bottom() + 26, paint(COBALT, a, stroke=14))


# ====================================================================== stage 3 (chapters IV-V, 28 Dec 2026)

def _pinked_rect(R, tooth=22):
    """a rectangle with pinked (zig-zag) edges, as cut with pinking shears"""
    p = skia.Path()
    l, t_, r, b = R.left(), R.top(), R.right(), R.bottom()

    def edge(x0, y0, x1, y1, first=False):
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / tooth))
        nx, ny = (y1 - y0), -(x1 - x0)
        ln = math.hypot(nx, ny) or 1.0
        nx, ny = nx / ln * tooth * 0.35, ny / ln * tooth * 0.35
        for i in range(n + 1):
            u = i / n
            x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
            if i % 2:
                x, y = x + nx, y + ny
            if first and i == 0:
                p.moveTo(x, y)
            else:
                p.lineTo(x, y)
    edge(l, t_, r, t_, True); edge(r, t_, r, b); edge(r, b, l, b); edge(l, b, l, t_)
    p.close()
    return p


class Swatches(Item):
    """Two cloth swatches side by side with pinked edges and a narrow gap (4A: the half of GEICO Berkshire already owned
    and the other half). The left swatch is solid with a cobalt edge from t_in; the right one is pale with a dashed edge
    (not owned yet) until t_right, then solid; at t_stitch a cobalt zig-zag stitch runs down the seam and joins them.
    (x, y) = the centre of the pair; each swatch w x h. Swatches(x, y, w, h, t_in, t_right, t_stitch, gap=70)"""
    z = 16

    def __init__(self, x, y, w, h, t_in, t_right, t_stitch, gap=70, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_right, self.t_stitch, self.gap = x, y, w, h, t_right, t_stitch, gap

    def rects(self):
        g = self.gap / 2
        return (skia.Rect.MakeLTRB(self.x - g - self.w, self.y - self.h / 2, self.x - g, self.y + self.h / 2),
                skia.Rect.MakeLTRB(self.x + g, self.y - self.h / 2, self.x + g + self.w, self.y + self.h / 2))

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w - 200, self.y - self.h, 2 * self.w + 400, 2 * self.h)

    def cues(self):
        return [("pencil", self.t_stitch, 0.4, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        L_, R_ = self.rects()
        v = ease_in_out(ramp(t, self.t_right, 0.4))
        for k_, R in enumerate((L_, R_)):
            solid = 1.0 if k_ == 0 else v
            pth = _pinked_rect(R)
            shp = skia.Path(pth); shp.offset(14, 20)
            c.drawPath(shp, paint((0, 0, 0), 0.22 * a * (0.3 + 0.7 * solid), blur=14))
            c.drawPath(pth, paint(_mix((232, 226, 210), (246, 241, 228), solid), a * (0.55 + 0.45 * solid)))
            st = paint((150, 140, 120), 0.7 * a, stroke=4)
            st.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
            c.drawRect(R.makeInset(30, 30), st)
            if k_ == 0:
                c.drawRect(skia.Rect.MakeLTRB(R.left() + 30, R.top() + 30, R.left() + 58, R.bottom() - 30), paint(COBALT, a))
            elif v < 1:
                dp = paint(GHOST, a * (1 - v), stroke=8)
                dp.setPathEffect(skia.DashPathEffect.Make([34, 22], 0))
                c.drawRect(R, dp)
        u = ease_in_out(ramp(t, self.t_stitch, 0.55))
        if u > 0:
            x0, x1 = L_.right() - 40, R_.left() + 40
            top, bot = self.y - self.h / 2 + 40, self.y + self.h / 2 - 40
            n = int((bot - top) / 60)
            pth = skia.Path(); pth.moveTo(x0, top)
            for i in range(1, n + 1):
                pth.lineTo(x1 if i % 2 else x0, top + (bot - top) * i / n)
            c.drawPath(partial_path(pth, u), paint(COBALT, a, stroke=12))


class Creel(Item):
    """A bobbin CREEL (the wooden rack of pegs that holds bobbins in a mill): two oak uprights, a top board, `rows`
    rails with `cols` pegs each. lit(t) = how many bobbins stand on the pegs, wound (a float: the last one partly wound;
    0 = an EMPTY rack, as in 4C: open loop B). Pegs fill left -> right, bottom row first. placed(t) (optional) = how
    many BARE bobbins already stand on pegs (default: as many as are wound). (x, y) = centre; w x h. peg_xy(i) = peg i.
    Creel(x, y, w, h, cols, rows, t_in, lit=0.0, placed=None, rgb=COBALT)"""
    z = 18

    def __init__(self, x, y, w, h, cols, rows, t_in, lit=0.0, placed=None, rgb=COBALT, ghost=True, t_out=None, z=None,
                 sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.cols, self.rows = x, y, w, h, cols, rows
        self.lit, self.placed, self.rgb, self.ghost = lit, placed, rgb, ghost

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def _geo(self):
        top = self.y - self.h / 2 + 110
        bot = self.y + self.h / 2 - 70
        rg = (bot - top) / self.rows
        inner_l, inner_r = self.x - self.w / 2 + 90, self.x + self.w / 2 - 90
        pg = (inner_r - inner_l) / self.cols
        return top, bot, rg, inner_l, pg

    def peg_xy(self, i):
        """world point of peg i (the bobbin's centre when it stands there)"""
        top, bot, rg, il, pg = self._geo()
        col, row = i % self.cols, self.rows - 1 - i // self.cols
        rail_y = top + (row + 1) * rg
        return il + (col + 0.5) * pg, rail_y - rg * 0.45

    def bob_size(self):
        top, bot, rg, il, pg = self._geo()
        return min(pg * 0.62, 90), rg * 0.78

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        top, bot, rg, il, pg = self._geo()
        X0, X1 = self.x - self.w / 2, self.x + self.w / 2
        Y0, Y1 = self.y - self.h / 2, self.y + self.h / 2
        sh = paint((0, 0, 0), 0.30 * a, blur=18)
        for ux in (X0 + 30, X1 - 30):
            c.drawRect(skia.Rect.MakeLTRB(ux - 30 + 16, Y0 + 20, ux + 30 + 16, Y1 + 20), sh)
        # rails with pegs
        for r in range(self.rows):
            ry = top + (r + 1) * rg
            R = skia.Rect.MakeLTRB(X0 + 30, ry - 16, X1 - 30, ry + 16)
            c.drawRect(R.makeOffset(8, 12), paint((0, 0, 0), 0.25 * a, blur=8))
            c.drawRoundRect(R, 14, 14, _vgrad(0, R.top(), 0, R.bottom(), [WOOD, _shade(WOOD, 0.72)], None, a))
            for k in range(self.cols):
                px = il + (k + 0.5) * pg
                P = skia.Rect.MakeLTRB(px - 9, ry - rg * 0.62, px + 9, ry - 12)
                c.drawRoundRect(P, 9, 9, _vgrad(P.left(), 0, P.right(), 0, [_shade(WOOD, 0.75), _shade(WOOD, 1.15), _shade(WOOD, 0.7)], None, a))
        # uprights, top board, feet
        for ux in (X0 + 30, X1 - 30):
            U = skia.Rect.MakeLTRB(ux - 30, Y0 + 40, ux + 30, Y1)
            c.drawRect(U, _vgrad(U.left(), 0, U.right(), 0, [OAK_DK, OAK, _shade(OAK, 1.25), OAK_DK], [0, 0.3, 0.55, 1], a))
            c.drawRect(skia.Rect.MakeLTRB(ux - 60, Y1 - 24, ux + 60, Y1 + 10), paint(OAK_DK, a))
        Tb = skia.Rect.MakeLTRB(X0 - 20, Y0, X1 + 20, Y0 + 70)
        c.drawRect(Tb.makeOffset(10, 14), paint((0, 0, 0), 0.3 * a, blur=10))
        c.drawRect(Tb, _vgrad(0, Tb.top(), 0, Tb.bottom(), [_shade(OAK, 1.2), OAK, OAK_DK], None, a))
        for bx in (Tb.left() + 40, Tb.right() - 40):
            draw_bolt(c, bx, Tb.centerY(), 12, a)
        # bobbins on the pegs
        n_lit = self.lit(t) if callable(self.lit) else self.lit
        n_pl = (self.placed(t) if callable(self.placed) else self.placed) if self.placed is not None else math.ceil(n_lit - 1e-9)
        bw, bh = self.bob_size()
        n_on = min(self.cols * self.rows, int(max(n_pl, math.ceil(n_lit - 1e-9))))
        if self.ghost:              # every empty peg: a faint dashed bobbin outline (a place waiting to be filled)
            gp = paint(GHOST, 0.75 * a, stroke=4); gp.setPathEffect(skia.DashPathEffect.Make([12, 9], 0))
            for i in range(n_on, self.cols * self.rows):
                x, y = self.peg_xy(i)
                c.drawRoundRect(skia.Rect.MakeXYWH(x - bw / 2, y - bh / 2, bw, bh), bw * 0.15, bw * 0.15, gp)
        for i in range(n_on):
            x, y = self.peg_xy(i)
            draw_bobbin(c, x, y, bw, bh, clamp(n_lit - i), a, self.rgb, shadow=True)


class DropGauge(Item):
    """A drop gauge (4D): a glass tube on a cast-iron scale from 0% at the top down to -vmax% at the foot, ticks every
    10% (labels on the left when labels=True); at t_drop the level falls from the top to `value` (a positive % down)
    over dur. third=True adds a dashed tick at one third (33.3%). (x, y) = the TOP (0%) of the tube; h = its length.
    DropGauge(x, y, h, value, t_in, t_drop, vmax=50, rgb=INK, labels=True, third=False)"""
    z = 24

    def __init__(self, x, y, h, value, t_in, t_drop, vmax=50, rgb=INK, labels=True, third=False, dur=0.7, w=130,
                 t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.h, self.value, self.t_drop, self.vmax, self.rgb = x, y, h, value, t_drop, vmax, rgb
        self.labels, self.third, self.dur, self.w = labels, third, dur, w

    def y_of(self, pct):
        return self.y + self.h * pct / self.vmax

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w - 400, self.y - 200, self.x + self.w + 200, self.y + self.h + 200)

    def texts_for_check(self, res):
        if not self.labels:
            return []
        out = []
        for k in range(0, int(self.vmax) + 1, 10):
            s_ = "0%" if k == 0 else f"−{k}%"
            w = kit.text_width(res, s_, 70, "cond", 0.04)
            out.append((s_, 70, "cond", (self.x - self.w / 2 - 50 - w / 2, self.y_of(k) + 25)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        hw = self.w / 2
        T = skia.Rect.MakeLTRB(self.x - hw, self.y - 40, self.x + hw, self.y + self.h + 40)
        c.drawRoundRect(T.makeOffset(12, 18), hw, hw, paint((0, 0, 0), 0.28 * a, blur=14))
        c.drawRoundRect(T, hw, hw, paint((246, 243, 234), 0.92 * a))
        for k in range(0, int(self.vmax) + 1, 5):
            yy = self.y_of(k)
            big = k % 10 == 0
            c.drawLine(self.x - hw - (40 if big else 22), yy, self.x - hw - 4, yy, paint(INK, a, stroke=8 if big else 4))
            if big and self.labels:
                s_ = "0%" if k == 0 else f"−{k}%"
                draw_text(c, res, s_, self.x - hw - 50, yy + 25, 70, "cond", MUTE, a, 0.04, "right")
        if self.third:
            yy = self.y_of(100 / 3)
            dp = paint(INK, 0.8 * a, stroke=6); dp.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
            c.drawLine(self.x - hw - 10, yy, self.x + hw + 70, yy, dp)
        u = ease_out_cubic(ramp(t, self.t_drop, self.dur))
        if u > 0:
            yb = self.y + self.h * self.value / self.vmax * u
            F = skia.Rect.MakeLTRB(self.x - hw + 18, self.y, self.x + hw - 18, yb)
            c.drawRect(F, _vgrad(F.left(), 0, F.right(), 0, [_shade(self.rgb, 0.8), _shade(self.rgb, 1.25), _shade(self.rgb, 0.85)], None, a))
            c.drawLine(self.x - hw - 10, yb, self.x + hw + 10, yb, paint(self.rgb, a, stroke=10))
        c.drawRoundRect(T, hw, hw, paint(IRON, a, stroke=12))
        c.drawRect(skia.Rect.MakeLTRB(self.x - hw - 20, self.y - 70, self.x + hw + 20, self.y - 30), paint(IRON, a))


class Train(Item):
    """A rail track across the cloth with a train of plain flatcars (an ILLUSTRATION: no livery, no lettering, no
    locomotive), each carrying `per_car` bobbins standing up (the unit). The train rolls in from dx_from (world px to
    the right of its resting place; the storey travels left) to rest over t_roll .. t_roll + roll_dur, clipped to clip
    = (l, t, r, b). lit(t) = how many bobbins are wound (front car first); bobbins from index grey_from on wind in GREY
    (the debt). (x0, x1) = the train's resting span; y = the rail top.
    Train(x0, x1, y, cars, per_car, t_in, t_roll, roll_dur, lit, grey_from=None, bh=120, dx_from=2600, clip=None)"""
    z = 20

    def __init__(self, x0, x1, y, cars, per_car, t_in, t_roll, roll_dur, lit, grey_from=None, bh=120, dx_from=2600,
                 clip=None, track_x=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.cars, self.per = x0, x1, y, cars, per_car
        self.t_roll, self.roll_dur, self.lit, self.grey_from, self.bh, self.dx_from = t_roll, roll_dur, lit, grey_from, bh, dx_from
        self.clip = clip
        self.track_x = track_x or (x0 - 100, x1 + 100)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.track_x[0] - 200, self.y - self.bh - 400, self.track_x[1] + self.dx_from + 200, self.y + 300)

    def cues(self):
        return [("slide", self.t_roll, 0.5, {})] if self.sfx else []

    def car_span(self, k):
        pitch = (self.x1 - self.x0) / self.cars
        return self.x0 + k * pitch + 16, self.x0 + (k + 1) * pitch - 16

    def bobbin_xy(self, i):
        k, j = divmod(i, self.per)
        a_, b_ = self.car_span(k)
        pw = (b_ - a_) / self.per
        return a_ + (j + 0.5) * pw, self.y - 130 - self.bh / 2

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        if self.clip:
            c.save(); c.clipRect(skia.Rect.MakeLTRB(*self.clip))
        tx0, tx1 = self.track_x
        # sleepers and rails
        xx = tx0
        while xx < tx1:
            c.drawRect(skia.Rect.MakeLTRB(xx, self.y + 22, xx + 46, self.y + 70), paint(OAK, 0.9 * a))
            xx += 110
        for dy in (14, 0):
            c.drawRect(skia.Rect.MakeLTRB(tx0, self.y + dy - 10, tx1, self.y + dy + 10),
                       _vgrad(0, self.y + dy - 10, 0, self.y + dy + 10, [STEEL, (220, 224, 226), STEEL_DK], None, a))
        u = ease_out_cubic(ramp(t, self.t_roll, self.roll_dur))
        off = self.dx_from * (1 - u)
        n_lit = self.lit(t) if callable(self.lit) else self.lit
        ang = -off / 46.0
        c.save(); c.translate(off, 0)
        for k in range(self.cars):
            a_, b_ = self.car_span(k)
            D = skia.Rect.MakeLTRB(a_, self.y - 130, b_, self.y - 64)
            c.drawRect(D.makeOffset(8, 12), paint((0, 0, 0), 0.3 * a, blur=8))
            c.drawRect(D, _vgrad(0, D.top(), 0, D.bottom(), [IRON_HI, IRON, IRON_DK], None, a))
            for wx in (a_ + 60, b_ - 60):
                c.drawCircle(wx, self.y - 30, 30, paint(IRON_DK, a))
                c.drawCircle(wx, self.y - 30, 30, paint(IRON_HI, a, stroke=6))
                c.drawLine(wx, self.y - 30, wx + 24 * math.cos(ang), self.y - 30 + 24 * math.sin(ang), paint(IRON_HI, a, stroke=6))
            if k < self.cars - 1:
                c.drawLine(b_, self.y - 92, b_ + 32, self.y - 92, paint(IRON_DK, a, stroke=10))
        bw = min(70.0, (self.car_span(0)[1] - self.car_span(0)[0]) / self.per * 0.72)
        for i in range(self.cars * self.per):
            x, y = self.bobbin_xy(i)
            rgb = (120, 114, 108) if (self.grey_from is not None and i >= self.grey_from) else COBALT
            draw_bobbin(c, x, y, bw, self.bh, clamp(n_lit - i), a, rgb, shadow=True)
        c.restore()
        if self.clip:
            c.restore()


class Unwind(Item):
    """A row of bobbins whose thread is UNWOUND (5A: shares sold): level(t) = how many bobbins are wound (a float,
    falling); while a bobbin unwinds, loose cobalt thread spins up off it and drifts away. (x, y) = the first bobbin's
    centre; n bobbins at pitch px; w x h each. Unwind(x, y, n, px, w, h, t_in, level)"""
    z = 22

    def __init__(self, x, y, n, px, w, h, t_in, level, rgb=COBALT, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.px, self.w, self.h, self.level, self.rgb = x, y, n, px, w, h, level, rgb
        self._win = None

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h * 2.6, self.x + self.n * self.px + self.w, self.y + self.h)

    def _windows(self):
        """per bobbin i: (t_start, t_end) when the level passes from i + 1 down to i (sampled once)"""
        if self._win is None:
            ts = np.arange(self.t_in, self.t_in + 30.0, 0.02)
            lv = np.array([self.level(float(tt)) for tt in ts])
            win = {}
            for i in range(self.n):
                inside = np.where((lv < i + 1 - 1e-4) & (lv > i - 1e-4) & (np.diff(np.r_[lv[0], lv]) < -1e-6))[0]
                if len(inside):
                    win[i] = (float(ts[inside[0]]), float(ts[inside[-1]]))
            self._win = win
        return self._win

    def cues(self):
        w = self._windows()
        return [("slide", min(v[0] for v in w.values()), 0.45, {})] if (self.sfx and w) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        lv = self.level(t)
        for i in range(self.n):
            draw_bobbin(c, self.x + i * self.px, self.y, self.w, self.h, clamp(lv - i), a, self.rgb, shadow=True)
        for i, (ta, tb) in self._windows().items():
            if not (ta - 0.05 <= t <= tb + 0.9):
                continue
            bx = self.x + i * self.px
            fade_ = 1.0 - ramp(t, tb, 0.9)
            for q in range(3):
                age = (t - ta) * 1.6 - q * 0.22
                if age <= 0:
                    continue
                pth = skia.Path()
                y0 = self.y + self.h * 0.1
                pth.moveTo(bx, y0)
                for k in range(1, 26):
                    v = k / 25.0
                    yy = y0 - v * self.h * 2.2 * min(1.0, age)
                    xx = bx + math.sin(v * 9 + t * 7 + q * 2.1) * self.w * (0.25 + 0.6 * v) + v * self.px * 0.6 * (q - 1)
                    pth.lineTo(xx, yy)
                c.drawPath(pth, paint(self.rgb, 0.75 * a * fade_ * (1 - 0.25 * q), stroke=6))


class Gauge(Item):
    """A brass pressure gauge, as on the mill engine's boiler, re-dialled (5B): a round paper face with an arc scale 0
    ... vmax (ticks; labels = [(value, text)]), a cobalt mark at `mark` (with mark_label), a needle that swings from 0 to
    `value` at t_swing over dur, and an optional dashed ghost mark at ghost (a later value; ghost_label).
    (x, y) = centre; r = the face's radius. The arc runs 270 degrees, 0 at the lower left.
    Gauge(x, y, r, t_in, t_swing, value, vmax, mark, labels, dur=1.0, ghost=None, ghost_label='', t_ghost=None)"""
    z = 26

    def __init__(self, x, y, r, t_in, t_swing, value, vmax, mark, labels=(), dur=1.0, ghost=None, ghost_t=None,
                 t_out=None, z=None, sfx=True, label_size=74):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.t_swing, self.value, self.vmax, self.mark = x, y, r, t_swing, value, vmax, mark
        self.labels, self.dur, self.ghost, self.ghost_t, self.ls = list(labels), dur, ghost, ghost_t, label_size

    def ang(self, v):
        return math.radians(135 + 270 * v / self.vmax)          # skia angles: 0 = east, clockwise

    def point(self, v, rr):
        a_ = self.ang(v)
        return self.x + math.cos(a_) * rr, self.y + math.sin(a_) * rr

    def bounds(self, res):
        R = self.r * 1.5
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("ticks", self.t_swing, 0.4, {})] if self.sfx else []

    def texts_for_check(self, res):
        out = []
        for (v, s_) in self.labels:
            x, y = self.point(v, self.r * 0.66)
            out.append((s_, self.ls, "cond", (x, y + self.ls * 0.36)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + r * 0.05, y + r * 0.08, r * 1.16, paint((0, 0, 0), 0.35 * a, blur=r * 0.08))
        c.drawCircle(x, y, r * 1.16, _vgrad(x - r, y - r, x + r, y + r, [BRASS_HI, BRASS, BRASS_DK], None, a))
        c.drawCircle(x, y, r * 1.04, paint(BRASS_DK, a))
        c.drawCircle(x, y, r, paint(PAPER, a))
        # the scale arc and ticks
        Rr = skia.Rect.MakeXYWH(x - r * 0.88, y - r * 0.88, r * 1.76, r * 1.76)
        c.drawArc(Rr, 135, 270, False, paint(INK, 0.8 * a, stroke=8))
        steps = 20
        for i in range(steps + 1):
            v = self.vmax * i / steps
            big = i % 4 == 0
            x0, y0 = self.point(v, r * (0.78 if big else 0.83))
            x1, y1 = self.point(v, r * 0.88)
            c.drawLine(x0, y0, x1, y1, paint(INK, a, stroke=10 if big else 5))
        for (v, s_) in self.labels:
            px, py = self.point(v, r * 0.66)
            draw_text(c, res, s_, px, py + self.ls * 0.36, self.ls, "cond", MUTE, a, 0.04, "center")
        # the cobalt mark (the record line)
        a0, a1 = math.degrees(self.ang(self.mark)) - 1.2, 2.4
        c.drawArc(skia.Rect.MakeXYWH(x - r * 0.95, y - r * 0.95, r * 1.9, r * 1.9), a0, a1, False, paint(COBALT, a, stroke=40))
        if self.ghost is not None:
            g = ramp(t, self.ghost_t if self.ghost_t is not None else self.t_in, 0.4)
            if g > 0:
                gx0, gy0 = self.point(self.ghost, r * 0.2)
                gx1, gy1 = self.point(self.ghost, r * 0.9)
                dp = paint(COBALT, 0.7 * a * g, stroke=9); dp.setPathEffect(skia.DashPathEffect.Make([22, 16], 0))
                c.drawLine(gx0, gy0, gx1, gy1, dp)
        # the needle
        u = ease_in_out(ramp(t, self.t_swing, self.dur))
        v = self.value * u
        nx, ny = self.point(v, r * 0.82)
        bx, by = self.point(v + self.vmax / 2, r * 0.16)
        c.drawLine(bx + 8, by + 12, nx + 8, ny + 12, paint((0, 0, 0), 0.3 * a, stroke=16, blur=6))
        c.drawLine(bx, by, nx, ny, paint(INK, a, stroke=16))
        c.drawCircle(x, y, r * 0.09, paint(BRASS_DK, a))
        c.drawCircle(x, y, r * 0.05, paint(BRASS_HI, a))


class TallyCounter(Item):
    """A mechanical tally counter (the mill's hand counter, 5C): a cast-iron housing with a window of number wheels; from
    t_run to t_stop the count runs from 0 to n (the wheels roll; the fast ones blur), then it rests on n. A comma after
    the thousands. (x, y) = centre; w x h. TallyCounter(x, y, w, h, t_in, t_run, t_stop, n, digits=5)"""
    z = 26

    def __init__(self, x, y, w, h, t_in, t_run, t_stop, n, digits=5, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_run, self.t_stop, self.n, self.digits = x, y, w, h, t_run, t_stop, n, digits

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 1.5, 2 * self.w, 3 * self.h)

    def cues(self):
        return [("ticks", self.t_run, 0.4, {})] if self.sfx else []

    def count(self, t):
        u = ramp(t, self.t_run, self.t_stop - self.t_run)
        return self.n * (u * u * (3 - 2 * u)) if u < 1 else float(self.n)

    def texts_for_check(self, res):
        s_ = f"{self.n:,}"
        return [(s_, self.h * 0.56, "slab", (self.x, self.y + self.h * 0.2))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        H = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        c.drawRoundRect(H.makeOffset(16, 22), h * 0.3, h * 0.3, paint((0, 0, 0), 0.35 * a, blur=16))
        c.drawRoundRect(H, h * 0.3, h * 0.3, _vgrad(0, H.top(), 0, H.bottom(), [IRON_HI, IRON, IRON_DK], None, a))
        # the plunger on top and the ring
        u = ramp(t, self.t_run, self.t_stop - self.t_run)
        press = 0.0 if (u <= 0 or u >= 1) else 0.5 + 0.5 * math.sin(t * 40)
        P = skia.Rect.MakeXYWH(x + w * 0.28, y - h / 2 - 90 + 30 * press, 90, 110)
        c.drawRoundRect(P, 20, 20, paint(CHROME, a))
        c.drawCircle(x - w / 2 - 40, y, 80, paint(CHROME, a, stroke=22))
        # the wheels
        nd = self.digits
        win_w = w * 0.84
        cw = win_w / (nd + 0.45)
        Wd = skia.Rect.MakeXYWH(x - win_w / 2, y - h * 0.34, win_w, h * 0.68)
        c.drawRect(Wd, paint((24, 24, 26), a))
        cnt = self.count(t)
        size = h * 0.56
        c.save(); c.clipRect(Wd)
        xx = Wd.left() + cw * 0.1
        for k in range(nd):
            place = 10 ** (nd - 1 - k)
            val = cnt / place
            d = math.floor(val) % 10
            frac = val - math.floor(val)
            roll = 0.0 if place == 1 else max(0.0, (frac - 0.85) / 0.15) if u < 1 else 0.0
            if place == 1 and u < 1:
                roll = frac
            cx_ = xx + cw / 2
            R = skia.Rect.MakeLTRB(xx + 6, Wd.top() + 8, xx + cw - 6, Wd.bottom() - 8)
            c.drawRect(R, _vgrad(0, R.top(), 0, R.bottom(), [(200, 196, 186), (246, 244, 236), (190, 186, 176)], None, a))
            for j, dd in ((0, d), (1, (d + 1) % 10)):
                yy = y + size * 0.36 - roll * h * 0.6 + j * h * 0.6
                draw_text(c, res, str(dd), cx_, yy, size, "slab", INK, a, 0.0, "center")
            xx += cw
            if nd - 1 - k == 3:
                draw_text(c, res, ",", xx + cw * 0.12, y + size * 0.36, size * 0.8, "slab", (236, 232, 220), a, 0.0, "center")
                xx += cw * 0.25
        c.restore()
        c.drawRect(Wd, paint(IRON_DK, a, stroke=10))


class RosterBoard(Item):
    """The mill office's ROSTER BOARD (5D): a dark slate board in an oak frame with a painted header and `slots` empty
    slots (slats hang there: NameSlat). (x, y) = centre; w x h. RosterBoard(x, y, w, h, t_in, header, slots=2)"""
    z = 14

    def __init__(self, x, y, w, h, t_in, header, slots=2, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.header, self.slots = x, y, w, h, header, slots

    def slot_y(self, i):
        top = self.y - self.h / 2 + 240
        return top + (i + 0.5) * (self.h - 300) / self.slots

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def texts_for_check(self, res):
        return [(self.header, 92, "cond", (self.x, self.y - self.h / 2 + 150))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(20, 28), paint((0, 0, 0), 0.4 * a, blur=22))
        _tile(c, oak_tex(), R, 1024.0, skia.Paint(), off=(R.left(), R.top()))
        In = R.makeInset(50, 50)
        c.drawRect(In, paint((40, 46, 44), a))
        c.drawRect(In, paint((0, 0, 0), 0.4 * a, stroke=10))
        draw_text(c, res, self.header, self.x, self.y - self.h / 2 + 150, 92, "cond", CREAM, 0.92 * a, 0.10, "center")
        c.drawLine(In.left() + 60, self.y - self.h / 2 + 190, In.right() - 60, self.y - self.h / 2 + 190, paint(CREAM, 0.4 * a, stroke=4))
        for i in range(self.slots):
            sy = self.slot_y(i)
            for sx in (In.left() + 40, In.right() - 40):
                c.drawRect(skia.Rect.MakeXYWH(sx - 12, sy - 90, 24, 180), paint((22, 26, 26), a))


class NameSlat(Item):
    """An enamel name slat in a roster board slot: cream enamel, a dark rim, a name (Zilla Slab) and a sub line; it slides
    in from the right (slide px) at t_in, clipped to clip_l..clip_r. dim_t: from then it greys back a little.
    (x, y) = centre; w x h. NameSlat(x, y, w, h, t_in, name, sub, slide=0, clip=None, dim_t=None)"""
    z = 16

    def __init__(self, x, y, w, h, t_in, name, sub, slide=0.0, clip=None, dim_t=None, name_size=130, sub_size=84,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.name, self.sub, self.slide, self.clip, self.dim_t = x, y, w, h, name, sub, slide, clip, dim_t
        self.ns, self.ss = name_size, sub_size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w - abs(self.slide), self.y - self.h, 2 * self.w + 2 * abs(self.slide), 2 * self.h)

    def cues(self):
        return [("slide", self.t_in, 0.4, {})] if (self.sfx and self.slide) else []

    def texts_for_check(self, res):
        return [(self.name, self.ns, "slab", (self.x, self.y - self.h * 0.04)),
                (self.sub, self.ss, "cond", (self.x, self.y + self.h * 0.32))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.6))
        dx = self.slide * (1 - u)
        dim = 0.35 * ramp(t, self.dim_t, 0.5) if self.dim_t is not None else 0.0
        if self.clip:
            c.save(); c.clipRect(skia.Rect.MakeLTRB(self.clip[0], self.y - self.h, self.clip[1], self.y + self.h))
        R = skia.Rect.MakeXYWH(self.x - self.w / 2 + dx, self.y - self.h / 2, self.w, self.h)
        c.drawRoundRect(R.makeOffset(10, 14), 24, 24, paint((0, 0, 0), 0.4 * a, blur=10))
        c.drawRoundRect(R, 24, 24, paint(_mix((242, 236, 220), (196, 190, 176), dim), a))
        c.drawRoundRect(R.makeInset(16, 16), 16, 16, paint((60, 60, 58), 0.8 * a, stroke=6))
        for sx in (R.left() + 44, R.right() - 44):
            draw_bolt(c, sx, self.y, 12, a)
        ink = _mix(INK, MUTE, dim * 2)
        draw_text(c, res, self.name, self.x + dx, self.y - self.h * 0.04, self.ns, "slab", ink, a, 0.02, "center")
        draw_text(c, res, self.sub, self.x + dx, self.y + self.h * 0.32, self.ss, "cond", _mix(MUTE, (150, 144, 134), dim * 2), a, 0.06, "center")
        if self.clip:
            c.restore()


class ScoreCloth(Item):
    """THE SCOREBOARD woven as cloth (5E; REAL DATA: Berkshire's own table, 61 rows): every year is a pair of warp threads,
    BERKSHIRE (cobalt) and the S&P 500 (ink), rising above the weft line (zero) for a gain and hanging below it for a
    loss, one scale (k px per %). Laid out pale from t_in; they are dyed (woven in) left -> right from t_weave over dur.
    A selvedge row of 61 cells
    under the chart (at y_sel) lights a cobalt cell for every year Berkshire beat the index, left -> right from t_ahead.
    (x0, y0) = the zero line's left end; pitch per year. tip(year) = the end of that year's Berkshire thread.
    ScoreCloth(x0, y0, pitch, k, table, t_in, t_weave, dur=1.8, t_ahead=None, y_sel=None)"""
    z = 22

    def __init__(self, x0, y0, pitch, k, table, t_in, t_weave, dur=1.8, t_ahead=None, y_sel=None, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.pitch, self.k, self.t_weave, self.dur, self.t_ahead = x0, y0, pitch, k, t_weave, dur, t_ahead
        self.years = sorted(table)
        self.table = table
        self.y_sel = y_sel

    def x_of(self, year):
        return self.x0 + (self.years.index(year) + 0.5) * self.pitch

    def tip(self, year):
        v = self.table[year][0]
        return self.x_of(year) - self.pitch * 0.19, self.y0 - v * self.k

    def bounds(self, res):
        n = len(self.years)
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y0 - 150 * self.k - 200, self.x0 + n * self.pitch + 200,
                                  (self.y_sel or self.y0) + 70 * self.k + 300)

    def cues(self):
        return [("slide", self.t_weave, 0.45, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        n = len(self.years)
        X1 = self.x0 + n * self.pitch
        # faint grid: the ±50 / 100% weft lines
        for v in (50, 100, -50):
            yy = self.y0 - v * self.k
            dp = paint(GHOST, 0.55 * a, stroke=3); dp.setPathEffect(skia.DashPathEffect.Make([14, 14], 0))
            c.drawLine(self.x0, yy, X1, yy, dp)
        tw = self.pitch * 0.34
        for i, yr in enumerate(self.years):
            u = ease_out_cubic(ramp(t, self.t_weave + self.dur * i / n, 0.35))
            xc = self.x0 + (i + 0.5) * self.pitch
            if u < 1:                   # laid out on arrival: the warp threads stretched pale, waiting to be dyed
                for j, v in enumerate((self.table[yr][0], self.table[yr][1])):
                    xx = xc + (-0.19 if j == 0 else 0.19) * self.pitch
                    h = v * self.k
                    c.drawRect(skia.Rect.MakeLTRB(xx - tw / 2, min(self.y0, self.y0 - h), xx + tw / 2, max(self.y0, self.y0 - h)),
                               paint((176, 166, 144), 0.9 * a))
            if u <= 0:
                continue
            for j, (v, rgb) in enumerate(((self.table[yr][0], COBALT), (self.table[yr][1], (70, 66, 70)))):
                xx = xc + (-0.19 if j == 0 else 0.19) * self.pitch
                h = v * self.k * u
                R = skia.Rect.MakeLTRB(xx - tw / 2, min(self.y0, self.y0 - h), xx + tw / 2, max(self.y0, self.y0 - h))
                if R.height() < 1:
                    continue
                c.drawRect(R, _vgrad(R.left(), 0, R.right(), 0, [_shade(rgb, 0.78), _shade(rgb, 1.22), _shade(rgb, 0.86)], None, a))
                # the twist of the thread
                yy = R.top() + 6
                lp = paint(_shade(rgb, 0.6), 0.45 * a, stroke=3)
                while yy < R.bottom() - 4:
                    c.drawLine(R.left(), yy + 6, R.right(), yy, lp)
                    yy += 16
        # the weft (zero) line
        c.drawLine(self.x0 - 30, self.y0, X1 + 30, self.y0, paint(INK, 0.85 * a, stroke=8))
        # the selvedge row: years Berkshire beat the index
        if self.y_sel is not None:
            cw = self.pitch * 0.74
            for i, yr in enumerate(self.years):
                xc = self.x0 + (i + 0.5) * self.pitch
                R = skia.Rect.MakeXYWH(xc - cw / 2, self.y_sel - 26, cw, 52)
                c.drawRect(R, paint((214, 206, 186), 0.9 * a))
                if self.t_ahead is not None and self.table[yr][0] > self.table[yr][1]:
                    v = ramp(t, self.t_ahead + 0.9 * i / n, 0.15)
                    if v > 0:
                        c.drawRect(R, paint(COBALT, a * v))


class LogLadder(Item):
    """A wooden LADDER standing on the cloth as a LOG SCALE of share prices (5F): one rung per x10 ($1 at the foot ...
    $10^(rungs-1) at the top); a cobalt thread climbs from v0 to v1 (from t_climb over dur) between two brass markers
    (v0's from t_in, v1's lit when the thread arrives). Rung labels are the chapter's Txt (y_of(v) gives a value's
    height). (x, y0) = the foot ($1) centre; pitch per rung; w = the ladder's width.
    LogLadder(x, y0, w, pitch, t_in, v0, v1, t_climb, dur=1.2, rungs=7)"""
    z = 20

    def __init__(self, x, y0, w, pitch, t_in, v0, v1, t_climb, dur=1.2, rungs=7, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y0, self.w, self.pitch, self.v0, self.v1, self.t_climb, self.dur, self.rungs = \
            x, y0, w, pitch, v0, v1, t_climb, dur, rungs

    def y_of(self, v):
        return self.y0 - math.log10(v) * self.pitch

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y0 - self.rungs * self.pitch - 200, self.x + self.w, self.y0 + 200)

    def cues(self):
        return [("slide", self.t_climb, 0.4, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        top = self.y0 - (self.rungs - 1) * self.pitch - 120
        bot = self.y0 + 110
        xl, xr = self.x - self.w / 2, self.x + self.w / 2
        for sx in (xl, xr):
            R = skia.Rect.MakeLTRB(sx - 26, top, sx + 26, bot)
            c.drawRect(R.makeOffset(12, 16), paint((0, 0, 0), 0.3 * a, blur=10))
            c.drawRect(R, _vgrad(R.left(), 0, R.right(), 0, [OAK_DK, _shade(WOOD, 0.95), WOOD_DK], None, a))
        for k in range(self.rungs):
            yy = self.y0 - k * self.pitch
            R = skia.Rect.MakeLTRB(xl, yy - 16, xr, yy + 16)
            c.drawRect(R.makeOffset(8, 12), paint((0, 0, 0), 0.25 * a, blur=8))
            c.drawRoundRect(R, 14, 14, _vgrad(0, R.top(), 0, R.bottom(), [_shade(WOOD, 1.15), WOOD, WOOD_DK], None, a))
        y_a, y_b = self.y_of(self.v0), self.y_of(self.v1)
        u = ease_in_out(ramp(t, self.t_climb, self.dur))
        xm = self.x
        if u > 0:
            yy = y_a + (y_b - y_a) * u
            c.drawLine(xm, y_a, xm, yy, paint(COBALT, a, stroke=22))
            c.drawLine(xm - 5, y_a, xm - 5, yy, paint(_shade(COBALT, 1.4), 0.6 * a, stroke=6))
        for (yy, lit) in ((y_a, 1.0), (y_b, ramp(t, self.t_climb + self.dur - 0.1, 0.3))):
            if lit <= 0:
                continue
            c.drawCircle(xm + 6, yy + 10, 44, paint((0, 0, 0), 0.3 * a * lit, blur=8))
            c.drawCircle(xm, yy, 44, _vgrad(xm - 44, yy - 44, xm + 44, yy + 44, [BRASS_HI, BRASS, BRASS_DK], None, a * lit))
            c.drawCircle(xm, yy, 16, paint(COBALT, a * lit))


class DatePlate(Item):
    """A plain painted plate on the cloth (5F, line 75): an off-white painted panel with a thin ink line inside its edge;
    it fades in over `dur` (no flash, no sound, no colour, no movement). Its type is the chapter's plain Txt.
    (x, y) = centre. DatePlate(x, y, w, h, t_in, dur=0.6)"""
    z = 14

    def __init__(self, x, y, w, h, t_in, dur=0.6, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h, self.dur = x, y, w, h, dur

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def draw(self, c, res, t):
        a = self.fade(t) * ease_in_out(ramp(t, self.t_in, self.dur))
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(8, 12), paint((0, 0, 0), 0.16 * a, blur=10))
        c.drawRect(R, paint((244, 240, 228), a))
        c.drawRect(R.makeInset(26, 26), paint(INK, 0.55 * a, stroke=4))


# ====================================================================== stage 4 (chapter VI + the finale, 28 Dec 2026)

def _shuttle(c, x, y, w, h, a=1.0):
    """a loom shuttle seen from above (pointed both ends, oak, a dark slot with a pirn of thread, steel tips); (x, y) =
    its centre"""
    p = skia.Path()
    p.moveTo(x - w / 2, y)
    p.cubicTo(x - w * 0.30, y - h * 0.62, x + w * 0.30, y - h * 0.62, x + w / 2, y)
    p.cubicTo(x + w * 0.30, y + h * 0.62, x - w * 0.30, y + h * 0.62, x - w / 2, y)
    p.close()
    c.save(); c.translate(6, 9); c.drawPath(p, paint((0, 0, 0), 0.28 * a, blur=6)); c.restore()
    c.drawPath(p, _vgrad(0, y - h / 2, 0, y + h / 2, [_shade(WOOD, 1.18), WOOD, WOOD_DK], None, a))
    c.drawPath(p, paint(WOOD_DK, 0.8 * a, stroke=3))
    c.drawRoundRect(skia.Rect.MakeLTRB(x - w * 0.22, y - h * 0.20, x + w * 0.22, y + h * 0.20), h * 0.15, h * 0.15,
                    paint((48, 34, 22), 0.9 * a))
    for sx_ in (-1, 1):
        c.drawCircle(x + sx_ * w * 0.47, y, h * 0.08, paint(CHROME, a))


class ShuttleRace(Item):
    """6B: one row of a SHUTTLE RACE on one scale (% a year): two lanes from x0, `length` px = vmax %; for each thread
    (value, t, rgb, lane) a thread runs out from x0 to the value over dur and a small wooden loom shuttle flies at its
    head and settles there (a picture: the figure itself lands as text on its word). Faint ticks every 10 %; labels=True
    writes 0% 10% 20% 30% under the lanes. head_x(i) = the end of thread i. Sound: 'shuttle' as each one lands.
    ShuttleRace(x0, y, length, vmax, t_in, threads=[(value, t, rgb, lane)], lane_dy=46, labels=False)"""
    z = 22

    def __init__(self, x0, y, length, vmax, t_in, threads, lane_dy=46, labels=False, dur=0.55, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.len, self.vmax, self.threads = x0, y, length, vmax, list(threads)
        self.ld, self.labels, self.dur = lane_dy, labels, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 300, self.x0 + self.len + 300, self.y + 300)

    def cues(self):
        return [("shuttle", t + self.dur * 0.85, 0.35, {}) for (_, t, _, _) in self.threads] if self.sfx else []

    def lane_y(self, lane):
        return self.y + (lane - 0.5) * 2 * self.ld

    def head_x(self, i):
        v = self.threads[i][0]
        return self.x0 + self.len * v / self.vmax

    def texts_for_check(self, res):
        if not self.labels:
            return []
        out = []
        for k in range(0, int(self.vmax) + 1, 10):
            s = f"{k}%"
            out.append((s, 72, "cond", (self.x0 + self.len * k / self.vmax, self.y + 2 * self.ld + 105)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x0, x1 = self.x0, self.x0 + self.len
        # the race board under the lanes (a thin oak rail) and the lane tracks (dashed)
        R = skia.Rect.MakeLTRB(x0 - 30, self.y + 2 * self.ld - 10, x1 + 30, self.y + 2 * self.ld + 16)
        c.drawRoundRect(R, 10, 10, _vgrad(0, R.top(), 0, R.bottom(), [_shade(OAK, 1.25), OAK_DK], None, a))
        for lane in (0, 1):
            ly = self.lane_y(lane)
            st = paint(GHOST, 0.8 * a, stroke=4); st.setPathEffect(skia.DashPathEffect.Make([16, 14], 0))
            c.drawLine(x0, ly, x1, ly, st)
        for k in range(0, int(self.vmax) + 1, 10):
            xx = x0 + self.len * k / self.vmax
            c.drawLine(xx, self.y - 2 * self.ld - 10, xx, self.y + 2 * self.ld - 10, paint(GHOST, 0.7 * a, stroke=4))
            if self.labels:
                draw_text(c, res, f"{k}%", xx, self.y + 2 * self.ld + 105, 72, "cond", MUTE, a, 0.04, "center")
        c.drawLine(x0, self.y - 2 * self.ld - 20, x0, self.y + 2 * self.ld, paint(INK, 0.8 * a, stroke=8))
        for (v, t1, rgb, lane) in self.threads:
            u = ease_out_cubic(ramp(t, t1, self.dur))
            if u <= 0:
                continue
            ly = self.lane_y(lane)
            xe = x0 + self.len * v / self.vmax * u
            c.drawRoundRect(skia.Rect.MakeLTRB(x0, ly - 15, xe, ly + 15), 12, 12,
                            _vgrad(0, ly - 15, 0, ly + 15, [_shade(rgb, 1.25), rgb, _shade(rgb, 0.8)], None, a))
            _shuttle(c, xe + 56, ly, 150, 50, a)


class SplitBand(Item):
    """6C: a WOVEN BAND (a strip of cloth with dark selvedges) split in parts that are woven in on their times: laid out
    pale (a dashed outline, a faint weave) from t_in; part i (fracs[i] of the length, from the left) is woven in its
    colour from times[i] over dur (left -> right); a gap of `gap` px between the parts. part_x(i) = the centre of part i,
    part_r(i) its right end. SplitBand(x0, y, length, h, t_in, fracs, times, rgbs, gap=40)"""
    z = 22

    def __init__(self, x0, y, length, h, t_in, fracs, times, rgbs, gap=40, dur=0.7, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.len, self.h = x0, y, length, h
        self.fracs, self.times, self.rgbs, self.gap, self.dur = list(fracs), list(times), list(rgbs), gap, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - self.h, self.x0 + self.len + 100, self.y + self.h)

    def cues(self):
        return [("weave", t, 0.3, {"dur": self.dur}) for t in self.times] if self.sfx else []

    def _span(self, i):
        avail = self.len - self.gap * (len(self.fracs) - 1)
        a = self.x0 + sum(self.fracs[:i]) * avail + self.gap * i
        return a, a + self.fracs[i] * avail

    def part_x(self, i):
        a, b = self._span(i)
        return (a + b) / 2

    def part_r(self, i):
        return self._span(i)[1]

    def part_l(self, i):
        return self._span(i)[0]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        top, bot = self.y - self.h / 2, self.y + self.h / 2
        for i in range(len(self.fracs)):
            xa, xb = self._span(i)
            R = skia.Rect.MakeLTRB(xa, top, xb, bot)
            st = paint(GHOST, 0.85 * a, stroke=5); st.setPathEffect(skia.DashPathEffect.Make([18, 14], 0))
            c.drawRect(R, st)
            u = ease_in_out(ramp(t, self.times[i], self.dur))
            if u <= 0:
                continue
            xe = xa + (xb - xa) * u
            F_ = skia.Rect.MakeLTRB(xa, top, xe, bot)
            rgb = self.rgbs[i]
            c.drawRect(F_.makeOffset(8, 12), paint((0, 0, 0), 0.22 * a, blur=10))
            c.drawRect(F_, _vgrad(0, top, 0, bot, [_shade(rgb, 1.15), rgb, _shade(rgb, 0.85)], None, a))
            c.save(); c.clipRect(F_)
            xx = xa
            k = 0
            while xx < xe:                                  # the weave: fine alternating picks
                c.drawLine(xx, top + 18, xx, bot - 18, paint(_shade(rgb, 1.3 if k % 2 else 0.78), 0.35 * a, stroke=6))
                xx += 22; k += 1
            c.restore()
            for yy in (top + 9, bot - 9):                   # the selvedges
                c.drawLine(xa, yy, xe, yy, paint(_shade(rgb, 0.6), a, stroke=14))
            if 0 < u < 1:                                   # the weaving edge
                c.drawLine(xe, top - 14, xe, bot + 14, paint(INK, 0.6 * a, stroke=8))


class EndPlate(Item):
    """Finale: a small enamel plate (cobalt, a cream rim) with one short text in cream, fading in over dur from t_in
    (line 92: 1A's 12.5¢ returns on the ground floor). (x, y) = centre; w x h; size = the text's size (Zilla Slab).
    EndPlate(x, y, w, h, t_in, text, size)"""
    z = 70

    def __init__(self, x, y, w, h, t_in, text, size, dur=0.5, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.text, self.size, self.dur = x, y, w, h, text, size, dur

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def cues(self):
        return [("plate", self.t_in, 0.3, {})] if self.sfx else []

    def texts_for_check(self, res):
        return [(self.text, self.size, "slab", (self.x, self.y + self.size * 0.33))]

    def draw(self, c, res, t):
        a = self.fade(t) * ease_in_out(ramp(t, self.t_in, self.dur))
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        rr = self.h * 0.12
        c.drawRoundRect(R.makeOffset(self.h * 0.05, self.h * 0.07), rr, rr, paint((0, 0, 0), 0.45 * a, blur=self.h * 0.06))
        c.drawRoundRect(R, rr, rr, _vgrad(0, R.top(), 0, R.bottom(), [_shade(COBALT, 1.15), COBALT, COBALT_DEEP], None, a))
        c.drawRoundRect(R.makeInset(self.h * 0.06, self.h * 0.06), rr * 0.7, rr * 0.7, paint(CREAM, 0.9 * a, stroke=self.h * 0.03))
        draw_text(c, res, self.text, self.x, self.y + self.size * 0.33, self.size, "slab", CREAM, a, 0.01, "center")


class Halo(Item):
    """Finale: a soft cobalt glow round a world rect (x, y = centre; w x h), fading in from t_in over dur and easing to
    `rest` of its strength after t_down (far away it reads as a lit window of the mill). Halo(x, y, w, h, t_in, width)"""
    z = 8

    def __init__(self, x, y, w, h, t_in, width=300, dur=0.6, t_down=None, rest=0.5, strength=0.55, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h, self.wd, self.dur = x, y, w, h, width, dur
        self.t_down, self.rest, self.k = t_down, rest, strength

    def bounds(self, res):
        m = self.wd * 3
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - m, self.y - self.h / 2 - m, self.w + 2 * m, self.h + 2 * m)

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        if self.t_down is not None:
            u *= 1.0 - (1.0 - self.rest) * ease_in_out(ramp(t, self.t_down, 1.0))
        a = self.fade(t) * u * self.k
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRoundRect(R.makeOutset(self.wd * 0.4, self.wd * 0.4), self.wd, self.wd,
                        paint(COBALT_LT, a, stroke=self.wd, blur=self.wd * 0.9))
        c.drawRoundRect(R.makeOutset(self.wd * 0.15, self.wd * 0.15), self.wd * 0.4, self.wd * 0.4,
                        paint(COBALT_LT, min(1.0, a * 1.4), stroke=self.wd * 0.25))
