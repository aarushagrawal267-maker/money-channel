"""L029_debt_payoff: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE PUMP ROOM. A 1930s waterworks control wall seen face-on under one lamp: big riveted sheets of
EAU-DE-NIL enamelled steel (the pale grey-green of old power-station and pump-room panels) in a dark steel frame,
on a dark plaster wall; brass plumbing between the work (vertical pipe runs with gate-valve hand wheels, pressure
gauges with cream dials, a water meter, sight glasses, stop-cocks, junction boxes with conduit, small enamel number
plates). The story is told on INSTRUMENT PANELS: cream enamel faces in a brass bezel with four slotted bolts (3800 x
1760; PANEL 1A ... 6F), one ROW of six per chapter (odd chapters left -> right, even ones right -> left). ONE MAIN PIPE
of glass between brass couplings runs under every row and turns at the ends: the route through the whole film; behind
the camera it FILLS with flowing VERMILION (the plan's money: nothing to key by hand: PumpBoard.lit_s samples the camera
path) and a brass float leads the flow while the camera glides. At the end of a row a NAVY VITREOUS-ENAMEL SIGN carries
the chapter's payoff (LabelMark: a brass cover plate drops away at the chapter's end and the words are left in cream,
the key line in vermilion); at the start of the next row a sign carries the next chapter's numeral, title and sub
(LabelLit: the numeral is repainted vermilion as the chapter starts). Navy-black ink on the cream panels.
ONE accent: VERMILION (the plan's payment, the aimed extra, the key figure of a line, rings, arrows, the main pipe's
flow). The money's materials: DEBT INK (deep indigo) in glass TANKS = what is owed; interest DRIPS in from a brass tap
above each tank; the payment leaves through the drain valve under it (the valve the extra is aimed at has a VERMILION
handle); an EMPTY tank = a debt paid off. The unit: ONE MARK etched on the glass = $1,000 (all tanks share ONE
diameter, so the ink stands as high as the balance: one scale); for the nation's debt (1C) one mark = $1 TRILLION,
said on that panel.

Written for L029 (stage 1):
    enamel_tex / plaster_tex / cream_tex   tileable textures (deterministic, built once a process; tiled with
                  drawImageRect, no shaders)
    draw_bolt, draw_gauge, draw_wheel, draw_meter, draw_sight, draw_junction, draw_numplate, draw_stopcock,
    draw_pipe_v, draw_pipe_h, draw_float (the wall's fittings, face-on, generic)
    PumpBoard     the board: the plaster wall, the enamel control wall (riveted sheets, its steel frame), the
                  fittings between the panels, the MAIN PIPE (glass between brass couplings; it fills with vermilion
                  behind the camera, a brass float leading), the PANELS, the SIGNS (J: numeral / title / sub; U: a brass
                  cover plate until LabelMark), the legend sign. Far away it is drawn from a cached image, close up
                  live. base(c, res, rect, t) redraws the plain board inside a world rect (caption mask, veils).
                  lit_s(t), point(s)
    BoardBand     the caption mask: the plain board over the bottom of the frame
    Veil          lets an old cluster sink back into its panel (the plain board drawn over a world rect at `strength`)
    Flash         a sign is struck: a warm flash, a ring and a small shake (sound "stamp")
    LabelMark     the chapter's payoff revealed on its U sign (the cover plate drops away): kicker, line, accent line
    LabelLit      a J sign's numeral is repainted vermilion (the next chapter starts)
    Tank          a glass tank of debt ink: one mark = $1,000 (ppm px a mark); level = $ or a function of t; a brass tap
                  drips interest in (drip = drops a second, or a function); a drain valve below (open = 0..1 or a
                  function; aim_t paints its handle vermilion); dry_t: the glass rings clean when it runs dry
    TimePipe      a horizontal glass tube that fills left -> right with vermilion or debt ink (time on one scale);
                  ticks every `tick` px (years)
    MonthDial     a brass odometer: MONTH and two drums; the value is clock(t) (a clock, never a fact that rolls)
    Bezel         a brass frame with four bolts round a photo (z below the Print)
    ChartRecorder a pen chart recorder: graph paper behind glass in a steel case; a pen draws the trace on in time
    Plate         a small engraved plate laid out dim from t_in and lit at lit_t ('brass' or 'enamel' style)
    ListForm      a clipboard with a blank DEBT LIST form (a RECREATION: columns, empty rows) that slides in
    Faucet        a big brass tap with a drip (1E)
Added in stage 2 (chapters II-III; old items got optional arguments only, defaults unchanged, so chapter 1 renders
as before: Plate(pre=) the text shown before lit_t ('MONTH ??'); ListForm(col_size=, title_size=, fill=[(t, row)]) bigger
type and grey pencil rows; ChartRecorder(dots=False, u_fn=) no dot per point, a drawn share keyed by a function;
TimePipe(frac=) fill only part of the glass; FlowPipe(round_ends=False)):
    RateGauge     a big rate gauge (% A YEAR): needles=[(value, t_set, tag)] swing in, a vermilion mark at `avg` (2B)
    RateRail      rates on one horizontal glass rail: pointers above (the household), ticks below (averages) (2C)
    EngravedPlate a riveted brass plate with engraved lines ('!' = vermilion line, e.g. OUR ASSUMPTION) (2D)
    BigValve      a drain valve close up: the tank's foot, a cast body, a long lever (open(t), aim_t), a stream (2D)
    Pump          the household's pump: a brass body, a flywheel, a big $ A MONTH dial with two needles (mins(t) dark,
                  pays(t) vermilion) and a vermilion lock pin at lock_t (2E)
    FlowPipe      a glass pipe along a polyline whose liquid WIDTH is money (width(t), px per $ on one scale), grey or
                  vermilion (rgb_fn), streaks moving along, a fill front (2F, 3B)
    Fitting       a brass pipe fitting / header block (2F, 3B)
    Badge         a round enamel tag stuck on a tank's glass: the order 1..4 a method pays in (3A)
    MonthCells    small multiples: cells of four little glass columns (a run's four balances after a month, one scale),
                  appearing one by one; an empty column gets a vermilion tick (3D)
Added in stage 3 (chapters IV-V; old items got optional arguments only, defaults unchanged: Faucet(on=, wheel=) on(t0)
decides whether a drop due at t0 forms (the 0% offer stops the drip, 5B / 5D), wheel(t) turns its handle):
    Excerpt       a typed research excerpt (mono lines) on a card behind glass in a brass frame with an engraved label
                  plate; a vermilion highlighter sweeps character spans hl=[(t, [(line, c0, c1)])] (4A)
    People        a grid of small person figures inked in a sweep (ONE FIGURE = 100 PEOPLE) (4A)
    Chain         a brass chain drawn on between two points: a LINK (4C)
    TwoWayValve   a brass three-way valve face-on (ports left / right / down) with a vermilion lever lever(t) degrees (4D)
    FinishFlag    a chequered vermilion / cream flag that runs up a brass pole and flutters (4E)
    TurnArrow     a curved vermilion arrow round a handle (turn it), drawn on (4F, 5B, 5D)
    Warn          a vermilion warning triangle with a white '!' (4F)
    HandWheel     a gate valve on a pipe: bonnet, stem, a hand wheel turned by rot(t), its rim vermilion from lit_t (4F)
    PipeRun       plain brass pipe along h / v segments with corner collars (4F)
    CardBlank     a GENERIC payment card (no name, number or logo): enamel, a brass chip, grey dot groups, a label (5A)
    OfferLetter   an EXAMPLE offer letter in a brass bulldog clip (a RECREATION: grey bars, no lender), its terms typed big
                  and highlighted on their words terms=[(text, lit_t)] (5B)
    PromoTimer    a brass interval timer 0..months (number every 5), a vermilion sector and a hand on clock(t); a ring
                  flashes at end_t (5D)
    HomeGauge     a pressure gauge read as risk: no numbers, a vermilion zone with a small house, needle(t) 0..1 (5F)
Added in stage 4 (chapter VI and the finale; old items got optional arguments only, defaults unchanged:
ChartRecorder(traces=[dict(values, xs, rgb, width, u_fn)], pen=) more traces on the same scales, TimePipe(fill_fn=) the fill
driven by a clock):
    StatementSheet an EXAMPLE card statement (a RECREATION: grey rows, no bank) with the minimum payment warning box the US
                  rules require (its words not shown); box_t draws a vermilion outline round the box, pen_t rings its table (6D)
    StepIcon      a small pictogram, no type: 'list' (a clipboard, column heads lit in turn) or 'lock' (a little dial, the
                  dark needle sinking, the vermilion needle locked by a pin) (6F)
    RouteRun      (the finale) a run of bright vermilion along the whole main pipe, leaving it lit to the end
    Glow          (the finale) vermilion outlines glowing round rects (a panel, a pipe, a sign), with an optional pulse
Copied from films/L028_nike/items.py (via L027 / L026 / L025), recoloured through the constants below:
    Rule, Arrow, Bracket, Marker, LitTxt, Ring, Loop, Ping, Check; BoardBand, Veil; the texture, tiling and polyline
    helpers.
All in world px, all with t_in / t_out and bounds(). Later stages: add new reusable items HERE (with a line in this
docstring), not in a chapter module.
"""
import math
import pathlib

import numpy as np
import skia
from engine import (SAMPLING, Item, clamp, color, ease_in_out, ease_out_back, ease_out_cubic, paint,
                    partial_path, ramp, text_width)
from engine import draw_text as _engine_draw_text

_TEXT_K = [1.0]                    # (stage 4) a factor on every item's own type while it draws (see type_out below)


def draw_text(c, res, text, x, y, size, font="serif", rgb=(240, 235, 220), a=1.0, *args, **kw):
    """engine.draw_text, times the current type factor (1.0 unless an item's type is fading: type_out)"""
    k = _TEXT_K[0]
    if k <= 0.001:
        return
    return _engine_draw_text(c, res, text, x, y, size, font, rgb, a * k, *args, **kw)


def type_out(item, t0, dur=0.4):
    """(stage 4, the finale) Fade an item's OWN TYPE from t0 over dur while its drawing stays (dials keep their faces,
    letters their grey rows, the U signs their repainted enamel): every draw_text inside its draw is scaled by the
    factor. Sets item.type_out = t0 + dur (from then it draws no type at all; the layout checks skip it)."""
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

import kit

HERE = pathlib.Path(__file__).resolve().parent

# ---------------------------------------------------------------- colours (the pump room under one lamp)
PLASTER = (36, 41, 42)             # the dark plaster wall round the control wall (the end screen's right side)
EAU = (172, 196, 182)              # eau-de-nil enamelled steel: the control wall
EAU_DK = (124, 148, 136)
EAU_HI = (206, 224, 212)
STEELF = (58, 64, 66)              # the wall's steel frame (angle iron)
CREAM = (240, 235, 220)            # an instrument panel's enamel face
CREAM_DK = (214, 206, 186)
NAVY = (24, 38, 72)                # a vitreous-enamel sign
NAVY_HI = (44, 64, 110)
SIGN_INK = (240, 232, 212)         # cream lettering on a sign
SIGN_MUTE = (168, 176, 196)
VERM = (222, 72, 36)               # THE accent: vermilion (the plan's payment, the aimed extra, the key figure, marks)
VERM_DEEP = (176, 44, 16)          # vermilion as TYPE on cream
VERM_HI = (255, 150, 112)
VERM_DK = (140, 36, 14)
DEBT = (46, 40, 112)               # debt ink (what is owed) in the glass tanks
DEBT_HI = (92, 86, 172)
DEBT_DK = (28, 24, 70)
DEBT_INK = (52, 46, 120)           # debt ink as TYPE on cream
INK = (28, 34, 48)                 # navy-black ink on cream
MUTE = (100, 104, 110)             # notes, sources, small labels
GHOST = (204, 198, 182)            # pencil skeletons, unlit things (on cream)
DIMTXT = (196, 190, 176)           # LitTxt's unlit colour on cream
GLASS = (226, 238, 240)
GLASS_EDGE = (120, 140, 146)
PAPER = (250, 248, 240)
PAPER_INK = (34, 32, 30)
GRID = (178, 196, 206)             # chart paper grid
BRASS = (196, 158, 78)
BRASS_HI = (248, 224, 150)
BRASS_DK = (120, 88, 34)
IRON = (52, 54, 58)                # hand wheels, cast fittings
IRON_HI = (98, 102, 108)
CHROME = (196, 200, 204)
OAK = (150, 104, 60)               # a clipboard

# ---------------------------------------------------------------- geometry (shared with scene.py)
ZONE_W, ZONE_H = 3800.0, 1760.0    # an instrument panel (content box 3600 x 1600)
CX, RY = 5400.0, 2700.0            # panel pitch along a row, row pitch (chapter to chapter)
NCOL, NROW = 6, 6                  # six panels a row, six rows (chapters)
LABEL_W, LABEL_H = 3400, 1500      # a chapter sign (U payoff / J title)
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the two sign columns (J1 / U2 / J3 / U4 / J5 / U6 left; U1 / J2 / ... right)
SEAM_DY = 1230.0                   # the main pipe's centre below a row's centre (under the captions at the panel zoom)
CORNER_DX = 2300.0                 # the turning pipe's x beyond the sign columns
CORNER_R = 520.0
PIPE_D = 150.0                     # the main pipe's outer diameter
COUPLE = 900.0                     # brass couplings along the main pipe
SHEET_W, SHEET_H = 2700.0, 1350.0  # the enamel sheets of the control wall (seams and rivets)
_TEX = {}


def _rgba_img(arr):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()


def _periodic_noise(n, sigma, seed):
    """Smooth tileable noise (n x n), unit variance (from L022 / L024 / L025 / L026 / L027)."""
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((n, n)))
    k = np.fft.fftfreq(n)
    kx, ky = np.meshgrid(k, k)
    f *= np.exp(-(kx ** 2 + ky ** 2) * (2 * math.pi * sigma) ** 2 / 2)
    out = np.real(np.fft.ifft2(f))
    return (out - out.mean()) / (out.std() + 1e-9)


def _aniso_noise(n, sx, sy, seed):
    """Tileable noise smooth over sx px along x and sy px along y (unit variance): wood grain when sx >> sy."""
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((n, n)))
    k = np.fft.fftfreq(n)
    kx, ky = np.meshgrid(k, k)
    f *= np.exp(-((kx * 2 * math.pi * sx) ** 2 + (ky * 2 * math.pi * sy) ** 2) / 2)
    out = np.real(np.fft.ifft2(f))
    return (out - out.mean()) / (out.std() + 1e-9)


def _tile(c, img, rect, tile, p, off=(0.0, 0.0)):
    """Tile an image over a world rect with drawImageRect (no shader: fast at every zoom; mipmapped; clipped)."""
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


def _type_a(item, t):
    """(stage 4) the alpha of an item's own TYPE: an item may carry .type_out (the finale fades every card's small type
    during the lift-off while the item itself stays); None (the default) = always 1"""
    to = getattr(item, "type_out", None)
    return 1.0 if to is None else 1.0 - ramp(t, to, 0.5)


def _arr_img(base, v, n):
    arr = np.clip(np.array(base, np.float32)[None, None, :] * v[..., None], 0, 255).astype(np.uint8)
    return _rgba_img(np.dstack([arr, np.full((n, n), 255, np.uint8)]))


# ====================================================================== path helpers (from L026 / L027 / L028)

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


def _poly_dir(pts, cum, s):
    s = clamp(s, 0.0, cum[-1])
    i = _seg_index(cum, s)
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


def rounded_polyline(corners, r=CORNER_R, n=12):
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


def _smooth_closed(pts, n=6):
    """Catmull-Rom through a closed list of points -> a skia path."""
    p = skia.Path()
    m = len(pts)
    first = True
    for i in range(m):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % m], pts[(i + 2) % m]
        for k in range(n):
            u = k / n
            u2, u3 = u * u, u * u * u
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * u + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * u2 +
                       (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * u3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * u + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * u2 +
                       (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * u3)
            if first:
                p.moveTo(x, y); first = False
            else:
                p.lineTo(x, y)
    p.close()
    return p


# ====================================================================== small drawings (the bench's tools, top view)

def _shadow(c, path, dx=30, dy=46, a=0.42, blur=30):
    c.save(); c.translate(dx, dy)
    c.drawPath(path, paint((0, 0, 0), a, blur=blur))
    c.restore()



# ---------------------------------------------------------------- textures

def enamel_tex():
    """1024 px tile of eau-de-nil enamelled steel: an even, slightly glossy paint with an 'orange peel' ripple, a soft
    mottle where the coat is thicker, faint brush runs and a few dark specks (dust under the paint)."""
    if "enamel" not in _TEX:
        n = 1024
        rng = np.random.default_rng(201)
        mott = _periodic_noise(n, 60.0, 202)
        peel = _periodic_noise(n, 2.2, 203)
        runs = _aniso_noise(n, 1.5, 90.0, 204)            # faint vertical brush / drip runs
        specks = (rng.random((n, n)) < 0.0012).astype(np.float32)
        v = 1.0 + 0.020 * mott + 0.012 * peel + 0.008 * runs - 0.22 * specks
        arr = np.array(EAU, np.float32)[None, None, :] * v[..., None]
        arr[..., 2] *= 1.0 + 0.010 * mott                  # a little bluer where thicker
        _TEX["enamel"] = _rgba_img(np.dstack([np.clip(arr, 0, 255).astype(np.uint8), np.full((n, n), 255, np.uint8)]))
    return _TEX["enamel"]


def plaster_tex():
    """1024 px tile of the dark plaster wall round the control wall: a rough, matt, slightly blotchy paint."""
    if "plaster" not in _TEX:
        n = 1024
        rng = np.random.default_rng(211)
        v = 1.0 + 0.07 * _periodic_noise(n, 40.0, 212) + 0.05 * _periodic_noise(n, 6.0, 213) + \
            0.05 * _periodic_noise(n, 1.0, 214) + 0.03 * (rng.random((n, n)) - 0.5)
        _TEX["plaster"] = _arr_img(PLASTER, v, n)
    return _TEX["plaster"]


def cream_tex():
    """512 px tile of a panel's cream enamel face: smooth, a faint mottle and peel."""
    if "cream" not in _TEX:
        n = 512
        v = 1.0 + 0.010 * _periodic_noise(n, 30.0, 222) + 0.006 * _periodic_noise(n, 1.6, 223)
        _TEX["cream"] = _arr_img(CREAM, v, n)
    return _TEX["cream"]


# ---------------------------------------------------------------- the wall's fittings (face-on, generic)

def _brass_grad(x0, y0, x1, y1, base=BRASS, a=1.0):
    """a cylindrical brass sheen across the line (x0, y0) -> (x1, y1) (dark edge, bright band, warm body, dark edge)"""
    g = skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                       [color(_shade(base, 0.55), a), color(BRASS_HI, a), color(base, a),
                                        color(_shade(base, 0.78), a), color(_shade(base, 0.5), a)],
                                       [0.0, 0.22, 0.45, 0.8, 1.0])
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    return p


def draw_bolt(c, x, y, r, a=1.0, slot=True, rgb=CHROME):
    """a domed slotted bolt head (or a rivet when slot=False)"""
    c.drawCircle(x + r * 0.25, y + r * 0.35, r * 1.05, paint((0, 0, 0), 0.35 * a, blur=r * 0.4))
    g = skia.GradientShader.MakeRadial(skia.Point(x - r * 0.35, y - r * 0.35), r * 1.6,
                                       [color(_shade(rgb, 1.25), a), color(rgb, a), color(_shade(rgb, 0.55), a)],
                                       [0.0, 0.45, 1.0])
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    c.drawCircle(x, y, r, p)
    if slot:
        c.drawLine(x - r * 0.62, y + r * 0.2, x + r * 0.62, y - r * 0.2, paint(_shade(rgb, 0.35), a, stroke=max(2.0, r * 0.2)))


def draw_pipe_v(c, x, y0, y1, d, a=1.0, base=BRASS):
    p = _brass_grad(x - d / 2, 0, x + d / 2, 0, base, a)
    c.drawRect(skia.Rect.MakeLTRB(x + d * 0.35, y0 + d * 0.3, x + d * 0.75, y1 + d * 0.3), paint((0, 0, 0), 0.25 * a, blur=d * 0.4))
    c.drawRect(skia.Rect.MakeLTRB(x - d / 2, y0, x + d / 2, y1), p)


def draw_pipe_h(c, x0, x1, y, d, a=1.0, base=BRASS):
    p = _brass_grad(0, y - d / 2, 0, y + d / 2, base, a)
    c.drawRect(skia.Rect.MakeLTRB(x0 + d * 0.3, y + d * 0.35, x1 + d * 0.3, y + d * 0.75), paint((0, 0, 0), 0.25 * a, blur=d * 0.4))
    c.drawRect(skia.Rect.MakeLTRB(x0, y - d / 2, x1, y + d / 2), p)


def draw_collar(c, x, y, d, vertical=True, a=1.0):
    """a brass coupling ring round a pipe"""
    if vertical:
        R = skia.Rect.MakeXYWH(x - d * 0.68, y - d * 0.28, d * 1.36, d * 0.56)
        c.drawRect(R, _brass_grad(R.left(), 0, R.right(), 0, BRASS, a))
    else:
        R = skia.Rect.MakeXYWH(x - d * 0.28, y - d * 0.68, d * 0.56, d * 1.36)
        c.drawRect(R, _brass_grad(0, R.top(), 0, R.bottom(), BRASS, a))
    c.drawRect(R, paint(BRASS_DK, 0.7 * a, stroke=max(2.0, d * 0.04)))


def draw_gauge(c, res, x, y, r, a=1.0, needle=0.3, label=None):
    """a pressure gauge: a brass bezel, a cream dial with a scale of ticks, a black needle (needle = 0..1 of the arc)"""
    c.drawCircle(x + r * 0.12, y + r * 0.18, r * 1.08, paint((0, 0, 0), 0.4 * a, blur=r * 0.2))
    c.drawCircle(x, y, r * 1.08, _brass_grad(x - r, y - r, x + r, y + r, BRASS, a))
    c.drawCircle(x, y, r * 0.92, paint((248, 244, 232), a))
    c.drawCircle(x, y, r * 0.92, paint(BRASS_DK, 0.6 * a, stroke=max(2.0, r * 0.03)))
    for k in range(21):
        ang = math.radians(225 - 270 * k / 20)
        r0 = r * (0.70 if k % 5 == 0 else 0.78)
        c.drawLine(x + math.cos(ang) * r0, y - math.sin(ang) * r0, x + math.cos(ang) * r * 0.86, y - math.sin(ang) * r * 0.86,
                   paint(INK, 0.85 * a, stroke=max(1.5, r * (0.035 if k % 5 == 0 else 0.018))))
    c.drawArc(skia.Rect.MakeXYWH(x - r * 0.8, y - r * 0.8, r * 1.6, r * 1.6), -45 - 0.0, -50, False,
              paint(VERM, 0.75 * a, stroke=max(2.0, r * 0.06)))           # a red zone at the top of the scale
    ang = math.radians(225 - 270 * needle)
    c.drawLine(x - math.cos(ang) * r * 0.15, y + math.sin(ang) * r * 0.15, x + math.cos(ang) * r * 0.74,
               y - math.sin(ang) * r * 0.74, paint((20, 20, 22), a, stroke=max(2.0, r * 0.05)))
    c.drawCircle(x, y, r * 0.09, paint((20, 20, 22), a))
    if label and res is not None:
        draw_text(c, res, label, x, y + r * 0.45, r * 0.16, "cond", MUTE, 0.8 * a, 0.1, "center")
    g = skia.GradientShader.MakeLinear([skia.Point(x - r, y - r), skia.Point(x + r * 0.2, y + r * 0.2)],
                                       [color((255, 255, 255), 0.30 * a), color((255, 255, 255), 0.0)])
    gp = skia.Paint(AntiAlias=True); gp.setShader(g)
    c.drawCircle(x, y, r * 0.9, gp)                                         # the glass's glint


def draw_wheel(c, x, y, r, a=1.0, rgb=IRON, rot=0.0):
    """a gate valve's hand wheel, face-on: a rim, five spokes, a hub with a nut"""
    c.drawCircle(x + r * 0.1, y + r * 0.16, r, paint((0, 0, 0), 0.35 * a, stroke=r * 0.2, blur=r * 0.08))
    hi = _shade(rgb, 1.8)
    for k in range(5):
        ang = math.radians(rot + 90 + 72 * k)
        c.drawLine(x, y, x + math.cos(ang) * r * 0.9, y + math.sin(ang) * r * 0.9, paint(rgb, a, stroke=r * 0.12))
    c.drawCircle(x, y, r * 0.9, paint(rgb, a, stroke=r * 0.2))
    c.drawArc(skia.Rect.MakeXYWH(x - r * 0.9, y - r * 0.9, r * 1.8, r * 1.8), 200, 80, False, paint(hi, 0.6 * a, stroke=r * 0.06))
    c.drawCircle(x, y, r * 0.24, paint(rgb, a))
    c.drawCircle(x, y, r * 0.12, paint(hi, 0.8 * a))


def draw_meter(c, res, x, y, r, a=1.0):
    """a water meter: a round brass body, a dial with a small odometer window"""
    c.drawCircle(x + r * 0.12, y + r * 0.18, r * 1.05, paint((0, 0, 0), 0.4 * a, blur=r * 0.2))
    c.drawCircle(x, y, r * 1.05, _brass_grad(x - r, y - r, x + r, y + r, BRASS, a))
    c.drawCircle(x, y, r * 0.78, paint((236, 232, 220), a))
    W = skia.Rect.MakeXYWH(x - r * 0.42, y - r * 0.38, r * 0.84, r * 0.26)
    c.drawRect(W, paint((26, 26, 28), a))
    for k in range(5):
        c.drawLine(W.left() + W.width() * k / 5, W.top(), W.left() + W.width() * k / 5, W.bottom(), paint((90, 90, 90), a, stroke=2))
    c.drawCircle(x, y + r * 0.28, r * 0.2, paint(INK, 0.7 * a, stroke=max(1.5, r * 0.03)))
    c.drawLine(x, y + r * 0.28, x + r * 0.14, y + r * 0.18, paint(VERM, a, stroke=max(1.5, r * 0.04)))


def draw_sight(c, x, y0, y1, w, level=0.5, a=1.0):
    """a vertical sight glass: a glass tube between brass caps, a little debt ink standing in it"""
    h = y1 - y0
    R = skia.Rect.MakeLTRB(x - w / 2, y0, x + w / 2, y1)
    c.drawRect(R, paint(GLASS, 0.5 * a))
    c.drawRect(skia.Rect.MakeLTRB(x - w / 2, y1 - h * level, x + w / 2, y1), paint(DEBT, 0.85 * a))
    c.drawLine(x - w * 0.25, y0 + 8, x - w * 0.25, y1 - 8, paint((255, 255, 255), 0.5 * a, stroke=max(2.0, w * 0.12)))
    c.drawRect(R, paint(GLASS_EDGE, 0.8 * a, stroke=max(2.0, w * 0.06)))
    for yy in (y0, y1):
        Rc = skia.Rect.MakeXYWH(x - w * 0.9, yy - w * 0.45, w * 1.8, w * 0.9)
        c.drawRect(Rc, _brass_grad(Rc.left(), 0, Rc.right(), 0, BRASS, a))


def draw_junction(c, res, x, y, w, h, a=1.0, text=None):
    """a grey steel junction box with four screws and a conduit going up out of it"""
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    c.drawRoundRect(R.makeOffset(w * 0.04, h * 0.06), 18, 18, paint((0, 0, 0), 0.35 * a, blur=w * 0.05))
    g = skia.GradientShader.MakeLinear([skia.Point(0, R.top()), skia.Point(0, R.bottom())],
                                       [color((150, 156, 158), a), color((112, 118, 122), a)])
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    c.drawRoundRect(R, 18, 18, p)
    c.drawRoundRect(R.makeInset(w * 0.08, h * 0.08), 10, 10, paint((90, 96, 100), 0.7 * a, stroke=max(2.0, w * 0.015)))
    for (sx, sy) in ((R.left() + w * 0.12, R.top() + h * 0.12), (R.right() - w * 0.12, R.top() + h * 0.12),
                     (R.left() + w * 0.12, R.bottom() - h * 0.12), (R.right() - w * 0.12, R.bottom() - h * 0.12)):
        draw_bolt(c, sx, sy, w * 0.045, a)
    if text and res is not None:
        draw_text(c, res, text, x, y + h * 0.08, h * 0.2, "cond", (220, 214, 196), 0.85 * a, 0.12, "center")


def draw_numplate(c, res, x, y, w, text, a=1.0):
    """a small navy enamel number plate (VALVE 7, MAIN 2 ...)"""
    h = w * 0.42
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    c.drawRoundRect(R.makeOffset(w * 0.03, h * 0.08), h * 0.2, h * 0.2, paint((0, 0, 0), 0.35 * a, blur=w * 0.03))
    c.drawRoundRect(R, h * 0.2, h * 0.2, paint(NAVY, a))
    c.drawRoundRect(R.makeInset(w * 0.05, w * 0.05), h * 0.14, h * 0.14, paint(SIGN_INK, 0.7 * a, stroke=max(2.0, w * 0.012)))
    if res is not None:
        sz = min(h * 0.5, kit.fit(res, text, w * 0.72, "cond", 0.1))
        draw_text(c, res, text, x, y + sz * 0.35, sz, "cond", SIGN_INK, 0.95 * a, 0.1, "center")


def draw_stopcock(c, x, y, d, a=1.0):
    """a stop-cock on a vertical pipe: a brass body and a lever handle"""
    R = skia.Rect.MakeXYWH(x - d * 0.9, y - d * 0.7, d * 1.8, d * 1.4)
    c.drawRoundRect(R, d * 0.3, d * 0.3, _brass_grad(R.left(), 0, R.right(), 0, BRASS, a))
    c.drawLine(x, y, x + d * 2.2, y - d * 0.9, paint(IRON, a, stroke=d * 0.32))
    c.drawCircle(x, y, d * 0.28, paint(BRASS_DK, a))


def draw_float(c, x, y, r, a=1.0):
    """the brass float that leads the flow along the main pipe"""
    g = skia.GradientShader.MakeRadial(skia.Point(x - r * 0.35, y - r * 0.4), r * 1.5,
                                       [color(BRASS_HI, a), color(BRASS, a), color(BRASS_DK, a)], [0.0, 0.45, 1.0])
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    c.drawCircle(x, y, r, p)


FILLER_KINDS = ("gauge", "wheel", "sight", "junction", "meter", "stopcock", "gauge2", "wheel", "plate", "sight", "meter", "junction")


class PumpBoard(Item):
    """THE PUMP ROOM, the whole world: the dark plaster wall, the eau-de-nil control wall (riveted enamel sheets in a
    steel frame), the fittings between the panels, the MAIN PIPE (the route through every row: glass between brass
    couplings, FILLED with flowing vermilion behind the camera, a brass float leading it while the camera glides), the
    PANELS (cream enamel in brass bezels), the SIGNS (navy enamel: J numeral / title / sub in cream; U a brass cover
    plate until LabelMark) and the legend sign.
    PumpBoard(zones=[(x, y, label)], ulabels=[(x, y, label)], jlabels=[(x, y, numeral, title, sub, label)],
              path=[(x, y)] (the main pipe's centre line), extent=(l, t, r, b), legend="...")
    Set .film = film (scene.py does) for the flow. base(c, res, rect, t) draws the plain board inside rect."""
    z = -90

    def __init__(self, zones, ulabels, jlabels, path, extent, legend=""):
        super().__init__(-1.0, None, None, False)
        self.zones, self.ulabels, self.jlabels, self.path, self.extent, self.legend = zones, ulabels, jlabels, path, extent, legend
        self.cum = _poly_len(path)
        self.film = None
        self._ts = self._s = None
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.wall = self.rect.makeInset(900, 900)                  # the control wall inside the plaster margin
        self.route_bb = skia.Rect.MakeLTRB(min(p[0] for p in path) - 700, min(p[1] for p in path) - 700,
                                           max(p[0] for p in path) + 700, max(p[1] for p in path) + 700)
        self._pipe_path = _poly_path(path, 0.0, None, self.cum)
        self.couplings = []                                        # (s, x, y, dx, dy)
        s = COUPLE * 0.5
        while s < self.cum[-1]:
            x_, y_ = _poly_point(path, self.cum, s)
            dx, dy = _poly_dir(path, self.cum, s)
            self.couplings.append((s, x_, y_, dx, dy))
            s += COUPLE
        rows = sorted({zy for (_, zy, _) in zones})
        self.legend_rect = skia.Rect.MakeXYWH(X_LEFT - LABEL_W / 2 + 200, rows[-1] + SEAM_DY + 520, 7200, 1100)
        self.fillers = [f for f in self._make_fillers()
                        if not (self.legend and skia.Rect.Intersects(f[1], self.legend_rect.makeOutset(300, 300)))]

    # ---------------------------------------------------------------- the fittings between and round the panels
    def _make_fillers(self):
        out = []
        rows = sorted({zy for (_, zy, _) in self.zones})
        cols = sorted({zx for (zx, _, _) in self.zones})
        seed = 0
        for zy in rows:                              # the gaps between panels along each row (and to the signs)
            xs = [X_LEFT + LABEL_W / 2 + 80] + [v for zx in cols for v in (zx - ZONE_W / 2 - 40, zx + ZONE_W / 2 + 40)] + \
                 [X_RIGHT - LABEL_W / 2 - 80]
            for i in range(0, len(xs), 2):
                x0, x1 = xs[i], xs[i + 1]
                if x1 - x0 < 500:
                    continue
                seed += 1
                out.append((FILLER_KINDS[(seed * 7) % len(FILLER_KINDS)], skia.Rect.MakeLTRB(x0, zy - ZONE_H / 2, x1, zy + ZONE_H / 2), seed))
        # above row 1 and below the last row: a strip of fittings along the wall
        for (y0, y1) in ((rows[0] - ZONE_H / 2 - 1500, rows[0] - ZONE_H / 2 - 200),
                         (rows[-1] + SEAM_DY + 420, rows[-1] + SEAM_DY + 1750)):
            x = X_LEFT - LABEL_W / 2 - 900
            while x < X_RIGHT + LABEL_W / 2 + 600:
                w = 1400 + 800 * _hash(seed * 3.1)
                seed += 1
                out.append((FILLER_KINDS[(seed * 5) % len(FILLER_KINDS)], skia.Rect.MakeLTRB(x, y0, x + w, y1), seed))
                x += w + 600
        return out

    # ---------------------------------------------------------------- the route as a path
    def point(self, s):
        return _poly_point(self.path, self.cum, s)

    def direction(self, s):
        return _poly_dir(self.path, self.cum, s)

    def project(self, x, y):
        """arc length of the pipe point nearest to (x, y)"""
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
        """How far the main pipe is filled at t: the camera's progress (its nearest pipe point, never going back), the
        front running at most 16,000 px a second (round a corner it runs on ahead of the camera).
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
        c.drawRect(rect, paint(PLASTER, 1.0))
        _tile(c, plaster_tex(), rect, 3000.0, skia.Paint())
        if not skia.Rect.Intersects(rect, self.rect):
            return
        r2 = skia.Rect.MakeLTRB(max(rect.left(), self.rect.left()), max(rect.top(), self.rect.top()),
                                min(rect.right(), self.rect.right()), min(rect.bottom(), self.rect.bottom()))
        if k > cs * 1.02:                            # close: live vectors, culled to the view (the cache would blur)
            c.save(); c.clipRect(r2, skia.ClipOp.kIntersect, True)
            self._static(c, res, r2, k, shadow)
            c.restore()
        else:                                        # far: one cached image of the static board (built once a process)
            key = ("pumproom", id(self))
            if key not in res.cache:
                R = self.rect
                w, h = int(R.width() * cs) + 2, int(R.height() * cs) + 2
                surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.ColorType.kRGBA_8888_ColorType,
                                                                   skia.AlphaType.kPremul_AlphaType))
                with surf as cc:
                    cc.clear(skia.Color(0, 0, 0, 0)); cc.scale(cs, cs); cc.translate(-R.left(), -R.top())
                    self._static(cc, res, R, cs, True)
                res.cache[key] = surf.makeImageSnapshot().withDefaultMipmaps()
            img = res.cache[key]
            R = self.rect
            src = skia.Rect.MakeLTRB((r2.left() - R.left()) * cs, (r2.top() - R.top()) * cs,
                                     (r2.right() - R.left()) * cs, (r2.bottom() - R.top()) * cs)
            c.drawImageRect(img, src, r2, SAMPLING, skia.Paint(AntiAlias=True), skia.Canvas.kStrict_SrcRectConstraint)
        if t is not None:
            self._flow(c, res, r2, t, k, far=(k <= cs * 1.02))

    # ---------------------------------------------------------------- the static board
    def _static(self, c, res, rect, k, shadow=True):
        detail = k > 0.06
        mw = max(1.0, 0.9 / max(k, 1e-6))            # a hairline at this scale
        W = self.wall
        inner = W.makeInset(600, 600).contains(rect)   # deep inside the wall: no frame (faster)
        if not inner:
            if shadow:
                c.drawRect(W.makeOffset(120, 180), paint((0, 0, 0), 0.65, blur=220))
            # the steel frame (angle iron) round the control wall
            Fr = W.makeOutset(170, 170)
            c.drawRect(Fr, paint(STEELF, 1.0))
            c.drawRect(Fr, paint(_shade(STEELF, 1.5), 0.6, stroke=max(14.0, mw)))
            c.drawRect(W.makeOutset(20, 20), paint((20, 22, 24), 0.9, stroke=max(30.0, mw)))
            if detail:
                for side in range(4):
                    if side < 2:
                        y_ = Fr.top() + 85 if side == 0 else Fr.bottom() - 85
                        x_ = Fr.left() + 300
                        while x_ < Fr.right() - 200:
                            if rect.left() - 200 < x_ < rect.right() + 200 and rect.top() - 200 < y_ < rect.bottom() + 200:
                                draw_bolt(c, x_, y_, 30, 1.0, True, (150, 154, 158))
                            x_ += 900
                    else:
                        x_ = Fr.left() + 85 if side == 2 else Fr.right() - 85
                        y_ = Fr.top() + 300
                        while y_ < Fr.bottom() - 200:
                            if rect.left() - 200 < x_ < rect.right() + 200 and rect.top() - 200 < y_ < rect.bottom() + 200:
                                draw_bolt(c, x_, y_, 30, 1.0, True, (150, 154, 158))
                            y_ += 900
        c.save()
        if not inner:
            c.clipRect(W, skia.ClipOp.kIntersect, True)
        r3 = skia.Rect.MakeLTRB(max(rect.left(), W.left()), max(rect.top(), W.top()), min(rect.right(), W.right()),
                                min(rect.bottom(), W.bottom()))
        if r3.width() > 0 and r3.height() > 0:
            _tile(c, enamel_tex(), r3, 2400.0, skia.Paint(), off=(W.left(), W.top()))
            # the lamp's soft fall across the whole wall (a sheen high up, darker toward the floor)
            g = skia.GradientShader.MakeLinear([skia.Point(0, W.top()), skia.Point(0, W.bottom())],
                                               [color((255, 255, 250), 0.06), color((0, 0, 0), 0.0), color((0, 0, 0), 0.10)],
                                               [0.0, 0.45, 1.0])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g)
            c.drawRect(r3, gp)
            # the sheets: seams (a dark groove with a light lip) and rivets along them
            x0s = W.left() + ((r3.left() - W.left()) // SHEET_W) * SHEET_W
            sp = paint(EAU_DK, 0.9, stroke=max(12.0, mw)); lp = paint(EAU_HI, 0.7, stroke=max(5.0, mw))
            x_ = x0s
            while x_ <= r3.right() + 1:
                if x_ > W.left() + 1:
                    c.drawLine(x_, r3.top(), x_, r3.bottom(), sp); c.drawLine(x_ + 10, r3.top(), x_ + 10, r3.bottom(), lp)
                x_ += SHEET_W
            y0s = W.top() + ((r3.top() - W.top()) // SHEET_H) * SHEET_H
            y_ = y0s
            while y_ <= r3.bottom() + 1:
                if y_ > W.top() + 1:
                    c.drawLine(r3.left(), y_, r3.right(), y_, sp); c.drawLine(r3.left(), y_ + 10, r3.right(), y_ + 10, lp)
                y_ += SHEET_H
            if k > 0.12:
                step = 190.0
                x_ = x0s
                while x_ <= r3.right() + 1:
                    if x_ > W.left() + 1:
                        yy = r3.top() - (r3.top() - W.top()) % step
                        while yy < r3.bottom():
                            for xx in (x_ - 42, x_ + 52):
                                draw_bolt(c, xx, yy, 13, 0.9, False, EAU_HI)
                            yy += step
                    x_ += SHEET_W
                y_ = y0s
                while y_ <= r3.bottom() + 1:
                    if y_ > W.top() + 1:
                        xx = r3.left() - (r3.left() - W.left()) % step
                        while xx < r3.right():
                            for yy in (y_ - 42, y_ + 52):
                                draw_bolt(c, xx, yy, 13, 0.9, False, EAU_HI)
                            xx += step
                    y_ += SHEET_H
        c.restore()
        # the fittings
        for (kind, R_, seed) in self.fillers:
            if skia.Rect.Intersects(rect, R_.makeOutset(400, 400)):
                self._filler(c, res, kind, R_, seed, detail)
        # the main pipe's glass (empty; the flow is drawn live) and its brass couplings
        if skia.Rect.Intersects(rect, self.route_bb):
            self._pipe_glass(c, rect, mw, detail)
        # the panels
        for (zx, zy, lab) in self.zones:
            if skia.Rect.Intersects(rect, skia.Rect.MakeXYWH(zx - ZONE_W / 2 - 300, zy - ZONE_H / 2 - 300, ZONE_W + 600, ZONE_H + 600)):
                self._panel(c, res, zx, zy, lab, k, detail)
        # the signs
        for (ux, uy, lab) in self.ulabels:
            if skia.Rect.Intersects(rect, skia.Rect.MakeXYWH(ux - LABEL_W / 2 - 400, uy - LABEL_H / 2 - 400, LABEL_W + 800, LABEL_H + 800)):
                self._sign(c, res, ux, uy, k, detail)
                self._cover(c, res, ux, uy, 1.0, 0.0)
        for jl in self.jlabels:
            jx, jy = jl[0], jl[1]
            if skia.Rect.Intersects(rect, skia.Rect.MakeXYWH(jx - LABEL_W / 2 - 400, jy - LABEL_H / 2 - 400, LABEL_W + 800, LABEL_H + 800)):
                self._sign(c, res, jx, jy, k, detail)
                self._jtitle(c, res, *jl)
        self._legend(c, res, rect)

    def _pipe_glass(self, c, rect, mw, detail):
        d = PIPE_D
        c.save(); c.translate(26, 40)
        c.drawPath(self._pipe_path, paint((0, 0, 0), 0.28, stroke=d, blur=30 if detail else None))
        c.restore()
        c.drawPath(self._pipe_path, paint(_shade(GLASS_EDGE, 0.85), 0.95, stroke=d))   # the glass wall (dark rim) ...
        c.drawPath(self._pipe_path, paint(_shade(EAU, 0.80), 1.0, stroke=d - 18))       # ... the wall seen through it
        c.drawPath(self._pipe_path, paint(GLASS, 0.22, stroke=d - 18))
        c.save(); c.translate(0, -d * 0.27)
        c.drawPath(self._pipe_path, paint((255, 255, 255), 0.55, stroke=max(12.0, mw)))  # the glass's highlight
        c.restore()
        c.save(); c.translate(0, d * 0.30)
        c.drawPath(self._pipe_path, paint(_shade(EAU, 0.55), 0.5, stroke=max(8.0, mw)))   # its lower edge in shadow
        c.restore()
        if detail:
            for (s, x, y, dx, dy) in self.couplings:
                if not (rect.left() - 300 < x < rect.right() + 300 and rect.top() - 300 < y < rect.bottom() + 300):
                    continue
                c.save(); c.translate(x, y); c.rotate(math.degrees(math.atan2(dy, dx)))
                R = skia.Rect.MakeXYWH(-38, -d * 0.66, 76, d * 1.32)
                c.drawRect(R.makeOffset(14, 20), paint((0, 0, 0), 0.3, blur=12))
                c.drawRect(R, _brass_grad(0, R.top(), 0, R.bottom(), BRASS, 1.0))
                c.drawRect(R, paint(BRASS_DK, 0.7, stroke=5))
                c.restore()

    def _filler(self, c, res, kind, R, seed, detail):
        w, h = R.width(), R.height()
        cx_, cy_ = R.centerX(), R.centerY()
        jx = (_hash(seed * 1.9) - 0.5) * w * 0.25
        d = 72.0
        px = cx_ + jx
        if kind in ("gauge", "gauge2", "wheel", "sight", "stopcock", "meter"):
            draw_pipe_v(c, px, R.top() - 60, R.bottom() + 60, d)        # a vertical run through the gap
            if detail:
                draw_collar(c, px, R.top() + h * 0.12, d)
                draw_collar(c, px, R.bottom() - h * 0.12, d)
        if kind == "gauge":
            draw_pipe_h(c, px, px + 260, cy_ - h * 0.15, d * 0.6)
            draw_gauge(c, res if detail else None, px + 260 + 150, cy_ - h * 0.15, 170, 1.0, 0.25 + 0.5 * _hash(seed))
        elif kind == "gauge2":
            draw_gauge(c, res if detail else None, px, cy_ - h * 0.2, 210, 1.0, 0.2 + 0.6 * _hash(seed * 1.3))
            draw_wheel(c, px, cy_ + h * 0.22, 150, 1.0, IRON, _hash(seed) * 70)
        elif kind == "wheel":
            draw_wheel(c, px, cy_ + (_hash(seed * 2.2) - 0.5) * h * 0.3, 230, 1.0, IRON, _hash(seed) * 70)
        elif kind == "sight":
            draw_pipe_h(c, px, px + 330, cy_ - h * 0.28, d * 0.6)
            draw_pipe_h(c, px, px + 330, cy_ + h * 0.28, d * 0.6)
            draw_sight(c, px + 330, cy_ - h * 0.28, cy_ + h * 0.28, 70, 0.3 + 0.4 * _hash(seed), 1.0)
        elif kind == "stopcock":
            draw_stopcock(c, px, cy_ + (_hash(seed * 1.7) - 0.5) * h * 0.4, 90, 1.0)
        elif kind == "meter":
            draw_meter(c, res if detail else None, px, cy_, 220, 1.0)
        elif kind == "junction":
            draw_pipe_v(c, cx_, R.top() - 60, cy_ - 200, 46, 1.0, (130, 136, 140))      # a conduit
            draw_junction(c, res if detail else None, cx_, cy_, min(w * 0.55, 620), min(h * 0.3, 440), 1.0,
                          f"CIRCUIT {1 + int(_hash(seed) * 9)}")
        elif kind == "plate":
            draw_pipe_v(c, px, R.top() - 60, R.bottom() + 60, d)
            draw_numplate(c, res if detail else None, px + 360, cy_, 460, f"VALVE {1 + int(_hash(seed * 4.1) * 30)}")
            draw_wheel(c, px, cy_ - h * 0.25, 120, 1.0, IRON, 20)

    def _panel(self, c, res, zx, zy, lab, k, detail):
        R = skia.Rect.MakeXYWH(zx - ZONE_W / 2, zy - ZONE_H / 2, ZONE_W, ZONE_H)
        rr = skia.RRect.MakeRectXY(R, 46, 46)
        c.drawRoundRect(R.makeOffset(36, 54), 46, 46, paint((0, 0, 0), 0.42, blur=46 if detail else None))
        # the brass bezel
        B = R.makeOutset(40, 40)
        c.drawRoundRect(B, 70, 70, _brass_grad(B.left(), B.top(), B.left() + 260, B.top() + 260, BRASS, 1.0))
        c.drawRoundRect(B, 70, 70, paint(BRASS_DK, 0.8, stroke=max(6.0, 0.9 / max(k, 1e-6))))
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        _tile(c, cream_tex(), R, 1400.0, skia.Paint(), off=(R.left(), R.top()))
        g = skia.GradientShader.MakeRadial(skia.Point(zx - 600, zy - 420), ZONE_W * 0.8,
                                           [color((255, 255, 255), 0.08), color((0, 0, 0), 0.0), color((40, 40, 30), 0.07)],
                                           [0.0, 0.6, 1.0])
        gp = skia.Paint(); gp.setShader(g); c.drawRect(R, gp)
        c.restore()
        mw = max(1.0, 0.9 / max(k, 1e-6))
        c.drawRRect(rr, paint(_shade(CREAM, 0.62), 0.9, stroke=max(5.0, mw)))
        if not detail:
            return
        for (bx, by) in ((R.left() + 70, R.top() + 70), (R.right() - 70, R.top() + 70), (R.left() + 70, R.bottom() - 70),
                         (R.right() - 70, R.bottom() - 70)):
            draw_bolt(c, bx, by, 30, 1.0, True, (186, 160, 100))
        # a small engraved brass plate with the panel's name
        P_ = skia.Rect.MakeXYWH(R.left() + 140, R.bottom() - 82, 330, 56)
        c.drawRoundRect(P_, 10, 10, _brass_grad(P_.left(), P_.top(), P_.left(), P_.bottom(), BRASS, 0.9))
        draw_text(c, res, "PANEL " + lab, P_.centerX(), P_.bottom() - 15, 40, "cond", BRASS_DK, 0.9, 0.14, "center")

    def _sign(self, c, res, x, y, k, detail):
        R = skia.Rect.MakeXYWH(x - LABEL_W / 2, y - LABEL_H / 2, LABEL_W, LABEL_H)
        c.drawRoundRect(R.makeOffset(40, 60), 90, 90, paint((0, 0, 0), 0.5, blur=50))
        g = skia.GradientShader.MakeLinear([skia.Point(x, R.top()), skia.Point(x, R.bottom())],
                                           [color(NAVY_HI, 1.0), color(NAVY, 1.0), color(_shade(NAVY, 0.8), 1.0)], [0.0, 0.5, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRoundRect(R, 90, 90, gp)
        if detail:
            c.drawRoundRect(R.makeInset(70, 70), 50, 50, paint(SIGN_INK, 0.75, stroke=14))
            # the enamel's gloss: a soft diagonal sheen
            g2 = skia.GradientShader.MakeLinear([skia.Point(R.left(), R.top()), skia.Point(R.left() + 1400, R.top() + 1400)],
                                                [color((255, 255, 255), 0.10), color((255, 255, 255), 0.0)])
            gp2 = skia.Paint(AntiAlias=True); gp2.setShader(g2)
            c.drawRoundRect(R, 90, 90, gp2)
            for (bx, by) in ((R.left() + 150, R.top() + 150), (R.right() - 150, R.top() + 150),
                             (R.left() + 150, R.bottom() - 150), (R.right() - 150, R.bottom() - 150)):
                c.drawCircle(bx, by, 52, paint((10, 14, 26), 0.8))           # a chip of the enamel round the bolt
                draw_bolt(c, bx, by, 34, 1.0, True, CHROME)

    def _cover(self, c, res, x, y, a, drop):
        """a U sign's brass cover plate (engraved PAYOFF); drop = 0..1 slides it down and away"""
        if a <= 0:
            return
        w, h = LABEL_W - 520, LABEL_H - 520
        R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2 + drop * 900, w, h)
        aa = a * (1 - drop)
        c.drawRoundRect(R.makeOffset(24, 36), 30, 30, paint((0, 0, 0), 0.45 * aa, blur=24))
        c.drawRoundRect(R, 30, 30, _brass_grad(R.left(), R.top(), R.left() + 500, R.bottom(), BRASS, aa))
        c.drawRoundRect(R.makeInset(30, 30), 20, 20, paint(BRASS_DK, 0.6 * aa, stroke=8))
        if res is not None:
            draw_text(c, res, "PAYOFF", x, y + 40 + drop * 900, 130, "cond", BRASS_DK, 0.7 * aa, 0.3, "center")
        for (bx, by) in ((R.left() + 70, R.top() + 70), (R.right() - 70, R.top() + 70), (R.left() + 70, R.bottom() - 70),
                         (R.right() - 70, R.bottom() - 70)):
            draw_bolt(c, bx, by, 22, aa, True, (186, 160, 100))

    def _jtitle(self, c, res, x, y, numeral, title, sub, lab):
        R = skia.Rect.MakeXYWH(x - LABEL_W / 2, y - LABEL_H / 2, LABEL_W, LABEL_H)
        draw_text(c, res, numeral, R.left() + 300 + 5, y + 216, 600, "cond", (8, 10, 20), 0.6, 0.02, "left")
        draw_text(c, res, numeral, R.left() + 300, y + 210, 600, "cond", SIGN_INK, 0.95, 0.02, "left")
        nx = R.left() + 300 + text_width(res, numeral, 600, "cond", 0.02) + 160
        tsz = min(230, kit.fit(res, title, R.right() - 280 - nx, "cond", 0.04))
        draw_text(c, res, title, nx, y + 30, tsz, "cond", SIGN_INK, 0.97, 0.04, "left")
        ssz = min(100, kit.fit(res, sub, R.right() - 280 - nx, "cond", 0.08))
        draw_text(c, res, sub, nx, y + 200, ssz, "cond", SIGN_MUTE, 0.95, 0.08, "left")

    def _legend(self, c, res, rect):
        if not self.legend:
            return
        LR = self.legend_rect
        lw, lh = LR.width(), LR.height()
        if not skia.Rect.Intersects(rect, LR.makeOutset(200, 200)):
            return
        c.drawRoundRect(LR.makeOffset(30, 44), 60, 60, paint((0, 0, 0), 0.45, blur=30))
        c.drawRoundRect(LR, 60, 60, paint(CREAM, 1.0))
        c.drawRoundRect(LR.makeInset(40, 40), 36, 36, paint(NAVY, 0.9, stroke=12))
        c.drawLine(LR.left() + 40, LR.top() + 450, LR.right() - 40, LR.top() + 450, paint(NAVY, 0.9, stroke=8))
        lines = self.legend.split("\n")
        for i, s in enumerate(lines):
            sz = 220 if i == 0 else 100
            sz = min(sz, kit.fit(res, s, lw - 300, "cond", 0.06))
            draw_text(c, res, s, LR.left() + 150, LR.top() + (330 if i == 0 else 640 + (i - 1) * 170), sz, "cond", NAVY, 0.95, 0.06, "left")

    # ---------------------------------------------------------------- the flow: vermilion behind the camera
    def _flow(self, c, res, r2, t, k, far=False):
        grow = r2.makeOutset(600, 600)
        if not skia.Rect.Intersects(grow, self.route_bb):
            return
        lit = self.lit_s(t) if self.film is not None else 0.0
        if lit <= 1:
            return
        if far:
            w = max(70.0, 2.4 / max(k, 1e-6))
            lp = paint(VERM, 0.95, stroke=w); lp.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(_poly_path(self.path, 0.0, lit, self.cum), lp)
            return
        # find the visible stretch of the lit part (cheap: clip by the view)
        c.save(); c.clipRect(grow, skia.ClipOp.kIntersect, True)
        fp = _poly_path(self.path, 0.0, lit, self.cum)
        d = PIPE_D - 34
        c.drawPath(fp, paint(VERM_DK, 1.0, stroke=d))
        c.drawPath(fp, paint(VERM, 1.0, stroke=d * 0.78))
        # moving streaks: the liquid flows along the pipe (toward the front)
        sp = paint(VERM_HI, 0.55, stroke=d * 0.18); sp.setStrokeCap(skia.Paint.kRound_Cap)
        sp.setPathEffect(skia.DashPathEffect.Make([180.0, 420.0], -(t * 520.0) % 600.0))
        c.save(); c.translate(0, -d * 0.2)
        c.drawPath(fp, sp)
        c.restore()
        hp = paint((255, 255, 255), 0.35, stroke=10); hp.setStrokeCap(skia.Paint.kRound_Cap)
        c.save(); c.translate(0, -PIPE_D * 0.30)
        c.drawPath(fp, hp)                                                      # the glass's highlight over the liquid
        c.restore()
        c.restore()
        # the lead float: ahead of the front while it moves
        v = lit - self.lit_s(t - 0.3)
        if v > 60:
            a = clamp((v - 60) / 500.0)
            hx, hy = self.point(min(self.cum[-1], lit + 40))
            draw_float(c, hx, hy, PIPE_D * 0.36, a)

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
    """Lets an old cluster sink back into its card: the plain board drawn over a world rect at `strength` (0.6-0.9);
    t_out lifts it again.  Veil(board, x0, y0, x1, y1, t_in, t_out=None, strength=0.8, dur=0.5, feather=0)
    (stage 4: feather > 0 softens its edge over about that many world px, so no seam shows; 0 = as before)"""
    z = 90

    def __init__(self, board, x0, y0, x1, y1, t_in, t_out=None, strength=0.8, dur=0.5, z=None, feather=0.0):
        super().__init__(t_in, t_out, z, False)
        self.board, self.strength, self.dur, self.feather = board, strength, dur, feather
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
        if self.feather <= 0:
            c.saveLayerAlpha(r, int(255 * clamp(a)))
            c.clipRect(r)
            self.board.base(c, res, r, None, shadow=False)
            c.restore()
            return
        # (stage 4) a feathered edge: a blurred rect is the mask, the plain board is drawn into it (SrcIn): no hard seam
        R = self.rect
        lr = r.makeOutset(2, 2)
        c.save(); c.clipRect(r)
        c.saveLayer(lr, None)
        mp = skia.Paint(AntiAlias=True)
        mp.setColor(skia.Color4f(0, 0, 0, clamp(a)))
        mp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, self.feather / 2.5))
        c.drawRect(R.makeInset(self.feather, self.feather), mp)
        sp = skia.Paint(); sp.setBlendMode(skia.BlendMode.kSrcIn)
        c.saveLayer(lr, sp)
        self.board.base(c, res, r, None, shadow=False)
        c.restore()
        c.restore()
        c.restore()




# ====================================================================== the turn's signs

class Flash(Item):
    """A sign is struck: a warm flash over it, a ring that grows and fades, a small shake (sound "stamp").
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
        p = paint((255, 236, 210), self.flash * fl); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawRoundRect(r, 60, 60, p)
        s = 1 + 0.16 * ease_out_cubic(u)
        rr = skia.Rect.MakeXYWH(self.x - self.w * s / 2, self.y - self.h * s / 2, self.w * s, self.h * s)
        c.drawRoundRect(rr, 80, 80, paint(VERM, 0.65 * fl, stroke=22))


class LabelMark(Item):
    """The chapter's payoff revealed on its U sign at t_in: the brass cover plate (drawn by PumpBoard until then) drops
    away, and the words are left in cream: a small kicker, the line, and the accent line in vermilion.
    LabelMark(x, y, t_in, kicker, line, accent, board=None) (board: the PumpBoard, whose cover plate it animates)"""
    z = 64

    def __init__(self, x, y, t_in, kicker="", line="", accent="", accent_t=None, t_out=None, sfx=True, board=None):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.kicker, self.line, self.accent, self.accent_t = x, y, kicker, line, accent, accent_t
        self.w, self.h = LABEL_W - 460, LABEL_H - 300
        self.board = board

    def visible(self, t):
        return t >= self.t_in - 0.3 and (self.t_out is None or t < self.t_out + 0.6)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("stamp", self.t_in, 0.6, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.02, 5, 0.22)]

    def texts_for_check(self, res):
        return [(self.kicker, 100, "cond", (self.x, self.y - self.h / 2 + 200)),
                (self.line, min(200, kit.fit(res, self.line, self.w * 0.86, "cond", 0.04)), "cond", (self.x, self.y + 90)),
                (self.accent, min(170, kit.fit(res, self.accent, self.w * 0.86, "cond", 0.04)), "cond", (self.x, self.y + 350))]

    def _texts(self, c, res, a, aa):
        x = self.x
        draw_text(c, res, self.kicker, x, self.y - self.h / 2 + 200, 100, "cond", SIGN_MUTE, a, 0.16, "center")
        c.drawLine(x - self.w * 0.3, self.y - self.h / 2 + 262, x + self.w * 0.3, self.y - self.h / 2 + 262,
                   paint(SIGN_MUTE, 0.5 * a, stroke=7))
        sz = min(200, kit.fit(res, self.line, self.w * 0.86, "cond", 0.04))
        draw_text(c, res, self.line, x + 4, self.y + 94, sz, "cond", (4, 6, 14), 0.5 * a, 0.04, "center")
        draw_text(c, res, self.line, x, self.y + 90, sz, "cond", SIGN_INK, a, 0.04, "center")
        if aa > 0:
            sz2 = min(170, kit.fit(res, self.accent, self.w * 0.86, "cond", 0.04))
            draw_text(c, res, self.accent, x + 4, self.y + 354, sz2, "cond", (4, 6, 14), 0.5 * aa, 0.04, "center")
            draw_text(c, res, self.accent, x, self.y + 350, sz2, "cond", VERM_HI, aa, 0.04, "center")

    def draw(self, c, res, t):
        f = self.fade(t)
        if f <= 0:
            return
        d = t - self.t_in
        # the sign under the cover is repainted plain (the board's static cover stays in its cache) ...
        R = skia.Rect.MakeXYWH(self.x - LABEL_W / 2 + 225, self.y - LABEL_H / 2 + 225, LABEL_W - 450, LABEL_H - 450)
        if d > -0.3:
            g = skia.GradientShader.MakeLinear([skia.Point(self.x, R.top() - 160), skia.Point(self.x, R.bottom() + 160)],
                                               [color(NAVY_HI, f), color(NAVY, f), color(_shade(NAVY, 0.8), f)], [0.0, 0.5, 1.0])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g)
            c.save(); c.clipRect(R)
            c.drawRoundRect(skia.Rect.MakeXYWH(self.x - LABEL_W / 2, self.y - LABEL_H / 2, LABEL_W, LABEL_H), 90, 90, gp)
            c.drawRoundRect(skia.Rect.MakeXYWH(self.x - LABEL_W / 2, self.y - LABEL_H / 2, LABEL_W, LABEL_H).makeInset(70, 70),
                            50, 50, paint(SIGN_INK, 0.75 * f, stroke=14))
            c.restore()
        # ... and the cover plate drawn live: it shakes loose and drops away from t_in
        if self.board is not None and d < 0.45:
            drop = ease_in_out(clamp(d / 0.45)) if d > 0 else 0.0
            jig = 6 * math.sin(d * 90) if -0.12 < d < 0 else 0.0
            c.save(); c.translate(jig, 0)
            self.board._cover(c, res, self.x, self.y, f, drop)
            c.restore()
        if d < 0.1:
            return
        a = f * ramp(t, self.t_in + 0.1, 0.25)
        aa = a if self.accent_t is None else a * ramp(t, self.accent_t, 0.3)
        self._texts(c, res, a, aa)


class LabelLit(Item):
    """A J sign's numeral is repainted VERMILION as the next chapter starts (a small flash, a ring).
    LabelLit(x, y, t_in, numeral) (x, y = the sign's centre)."""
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
        draw_text(c, res, self.numeral, R.left() + 300, self.y + 210, 600, "cond", VERM, a, 0.02, "left")
        draw_text(c, res, self.numeral, R.left() + 300, self.y + 210, 600, "cond", VERM_HI, 0.35 * a, 0.02, "left")
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            c.drawRoundRect(R.makeOutset(30 + 180 * (1 - fl), 30 + 180 * (1 - fl)), 110, 110, paint(VERM, 0.5 * fl, stroke=22))


# ====================================================================== the debt tanks and the plumbing on a panel

def _val(v, t):
    return v(t) if callable(v) else v


class Tank(Item):
    """A glass tank of debt ink. ONE MARK etched on the glass = $1,000 (ppm = px a mark), so every tank of one ppm is on
    one scale. (x, base) = the centre of the tank's floor (inside the glass); cap = the $ the glass holds (its height).
    level = $ (a number) or a function t -> $; drip = drops a second from the brass tap above (or a function of t; 0 =
    no tap drawn unless tap=True); open = the drain valve's handle 0..1 (or a function); aim_t paints the handle
    vermilion from then (the extra is aimed here); dry_t: from then the glass is clean and a vermilion ring pulses once.
    Tank(x, base, w, ppm, cap, level, t_in, drip=0.0, tap=None, open=0.15, aim_t=None, dry_t=None, ink=DEBT)"""
    z = 22

    def __init__(self, x, base, w, ppm, cap, level, t_in, drip=0.0, tap=None, open=0.15, aim_t=None, dry_t=None,
                 ink=None, t_out=None, z=None, sfx=False, valve=True, seed=0, marks=True, unit=1000.0, aim_off=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.base, self.w, self.ppm, self.cap = x, base, w, ppm, cap
        self.level, self.drip, self.open_, self.aim_t, self.dry_t = level, drip, open, aim_t, dry_t
        self.tap = (drip != 0) if tap is None else tap
        self.ink = ink or DEBT
        self.valve, self.seed, self.marks, self.unit, self.aim_off = valve, seed, marks, unit, aim_off
        self.h = cap / unit * ppm + w * 0.18                     # the glass: the capacity plus a little headroom

    def top(self):
        return self.base - self.h

    def ink_y(self, t):
        """y of the ink's surface at t"""
        return self.base - max(0.0, _val(self.level, t)) / self.unit * self.ppm

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w * 1.6, self.top() - self.w * 1.4, self.x + self.w * 1.6, self.base + self.w * 1.3)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, w, base, top = self.x, self.w, self.base, self.top()
        G = skia.Rect.MakeLTRB(x - w / 2, top, x + w / 2, base)
        rad = w * 0.10
        # shadow on the panel
        c.drawRoundRect(G.makeOffset(w * 0.10, w * 0.14), rad, rad, paint((0, 0, 0), 0.22 * a, blur=w * 0.10))
        # the glass body (what is behind shows through faintly)
        c.drawRoundRect(G, rad, rad, paint(GLASS, 0.55 * a))
        # the ink
        lev = max(0.0, _val(self.level, t))
        iy = base - lev / self.unit * self.ppm
        if lev > 0:
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(G, rad, rad), skia.ClipOp.kIntersect, True)
            Ri = skia.Rect.MakeLTRB(x - w / 2, iy, x + w / 2, base)
            g = skia.GradientShader.MakeLinear([skia.Point(x - w / 2, 0), skia.Point(x + w / 2, 0)],
                                               [color(_mix(self.ink, DEBT_HI, 0.55), a), color(self.ink, a),
                                                color(_shade(self.ink, 0.62), a)], [0.0, 0.45, 1.0])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g)
            c.drawRect(Ri, gp)
            # the surface: a lighter band (the meniscus) with a slow ripple when drops land
            wob = 2.5 * math.sin(t * 5.0 + self.seed)
            c.drawLine(x - w / 2, iy + wob * 0.3, x + w / 2, iy - wob * 0.3, paint(_mix(self.ink, (255, 255, 255), 0.45), 0.85 * a,
                                                                              stroke=max(3.0, w * 0.035)))
            c.restore()
        # etched marks every unit (every 5th longer), on the left of the glass
        if self.marks:
            n = int(self.cap / self.unit + 1e-6)
            mp = paint((255, 255, 255), 0.75 * a, stroke=max(2.0, w * 0.02))
            dp = paint(GLASS_EDGE, 0.8 * a, stroke=max(2.0, w * 0.02))
            for k in range(1, n + 1):
                y = base - k * self.ppm
                L_ = w * (0.36 if k % 5 == 0 else 0.20)
                c.drawLine(x - w / 2 + w * 0.06, y, x - w / 2 + w * 0.06 + L_, y, mp if y > iy else dp)
        # glass highlights and outline
        c.drawLine(x - w * 0.30, top + w * 0.15, x - w * 0.30, base - w * 0.10, paint((255, 255, 255), 0.45 * a, stroke=max(3.0, w * 0.06)))
        c.drawLine(x + w * 0.36, top + w * 0.15, x + w * 0.36, base - w * 0.10, paint((255, 255, 255), 0.18 * a, stroke=max(2.0, w * 0.025)))
        c.drawRoundRect(G, rad, rad, paint(GLASS_EDGE, 0.9 * a, stroke=max(3.0, w * 0.025)))
        # dry: the glass rings clean once
        if self.dry_t is not None:
            u = ramp(t, self.dry_t, 0.9)
            if 0 < u < 1:
                c.drawRoundRect(G.makeOutset(w * 0.1 + 60 * u, w * 0.1 + 60 * u), rad * 2, rad * 2, paint(VERM, 0.8 * (1 - u) * a,
                                                                                                   stroke=max(6.0, w * 0.05)))
        # brass caps
        for (yy, hh) in ((top - w * 0.10, w * 0.16), (base - w * 0.02, w * 0.20)):
            Rc = skia.Rect.MakeXYWH(x - w * 0.62, yy, w * 1.24, hh)
            c.drawRoundRect(Rc, hh * 0.25, hh * 0.25, _brass_grad(Rc.left(), 0, Rc.right(), 0, BRASS, a))
            c.drawRoundRect(Rc, hh * 0.25, hh * 0.25, paint(BRASS_DK, 0.7 * a, stroke=max(2.0, w * 0.015)))
        # the tap above (a brass gooseneck coming in from the right) and its drops
        if self.tap:
            d = w * 0.16
            sx, sy = x, top - w * 0.10                            # the spout's mouth, just above the top cap
            pth = skia.Path(); pth.moveTo(x + w * 0.75, top - w * 0.95); pth.lineTo(x + w * 0.20, top - w * 0.95)
            pth.quadTo(x, top - w * 0.95, x, top - w * 0.55); pth.lineTo(x, sy - d * 0.2)
            c.save(); c.translate(w * 0.05, w * 0.08)
            c.drawPath(pth, paint((0, 0, 0), 0.25 * a, stroke=d, blur=w * 0.05)); c.restore()
            c.drawPath(pth, paint(BRASS_DK, a, stroke=d))
            c.drawPath(pth, paint(BRASS, a, stroke=d * 0.7))
            c.drawPath(pth, paint(BRASS_HI, 0.6 * a, stroke=d * 0.18))
            c.drawRect(skia.Rect.MakeXYWH(x - d * 0.75, sy - d * 0.55, d * 1.5, d * 0.5), _brass_grad(x - d, 0, x + d, 0, BRASS, a))
            # the tap's little wheel handle
            draw_wheel(c, x + w * 0.42, top - w * 0.95 - d * 0.1, w * 0.16, a, BRASS_DK, 15 + self.seed * 20)
            rate = _val(self.drip, t)
            if rate > 0 and lev >= 0:
                per = 1.0 / rate
                fall = max(0.12, (iy - sy) / 2600.0 + 0.10)          # seconds to fall from the spout to the surface
                ph = (self.seed * 0.37) % 1.0
                k0 = math.floor((t - fall) / per - ph)
                for kk in range(k0, k0 + int(fall / per) + 3):
                    t0 = (kk + ph) * per
                    u = (t - t0) / fall
                    if 0 <= u <= 1:
                        yy = sy + (iy - sy) * u * u
                        r_ = w * 0.07
                        dp_ = skia.Path(); dp_.moveTo(x, yy - r_ * 2.2)
                        dp_.quadTo(x + r_ * 1.05, yy - r_ * 0.2, x, yy + r_); dp_.quadTo(x - r_ * 1.05, yy - r_ * 0.2, x, yy - r_ * 2.2)
                        c.drawPath(dp_, paint(self.ink, 0.95 * a))
                        c.drawCircle(x - r_ * 0.3, yy - r_ * 0.2, r_ * 0.25, paint((255, 255, 255), 0.6 * a))
                    elif 1 < u < 1 + 0.25 / fall and lev > 0:              # the ring where it lands
                        v = (u - 1) * fall / 0.25
                        c.drawOval(skia.Rect.MakeXYWH(x - w * 0.3 * v - w * 0.05, iy - w * 0.04 * v - 4, w * 0.6 * v + w * 0.1,
                                                      w * 0.08 * v + 8), paint(DEBT_HI, 0.7 * (1 - v) * a, stroke=max(2.0, w * 0.02)))
        # the drain valve below
        if self.valve:
            d = w * 0.18
            py0, py1 = base + w * 0.18, base + w * 0.62
            c.drawRect(skia.Rect.MakeLTRB(x - d / 2, py0, x + d / 2, py1), _brass_grad(x - d / 2, 0, x + d / 2, 0, BRASS, a))
            Rv = skia.Rect.MakeXYWH(x - w * 0.24, base + w * 0.30, w * 0.48, w * 0.26)
            c.drawRoundRect(Rv, w * 0.06, w * 0.06, _brass_grad(Rv.left(), 0, Rv.right(), 0, BRASS, a))
            op = clamp(_val(self.open_, t))
            ang = math.radians(-90 * op)                          # closed: the lever lies across the pipe; open: along it
            aim = self.aim_t is not None and t >= self.aim_t and (self.aim_off is None or t < self.aim_off)
            hv = ramp(t, self.aim_t, 0.25) if aim else 0.0
            hcol = _mix(IRON, VERM, hv)
            hx, hy = x, base + w * 0.43
            Lh = w * 0.62
            c.drawLine(hx, hy, hx + math.cos(ang) * Lh, hy + math.sin(ang) * Lh, paint(hcol, a, stroke=max(4.0, w * 0.11)))
            c.drawCircle(hx, hy, w * 0.07, paint(_shade(hcol, 0.7), a))
            if hv > 0:
                c.drawCircle(hx + math.cos(ang) * Lh, hy + math.sin(ang) * Lh, w * 0.075, paint(VERM, a * hv))


class TimePipe(Item):
    """Time on one scale: a horizontal glass tube from x0 to x1 at y (diameter d) with brass end caps, that fills
    left -> right with `rgb` (vermilion, or debt ink) from t_fill over dur; ticks under it every `tick` px (years).
    TimePipe(x0, x1, y, d, t_in, t_fill, dur, rgb=VERM, tick=None)"""
    z = 24

    def __init__(self, x0, x1, y, d, t_in, t_fill, dur, rgb=VERM, tick=None, t_out=None, z=None, sfx=True, frac=1.0,
                 fill_fn=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.d, self.t_fill, self.dur, self.rgb, self.tick = x0, x1, y, d, t_fill, dur, rgb, tick
        self.frac = frac                                # (stage 2) fill only this share of the glass (a month on a scale)
        self.fill_fn = fill_fn                          # (stage 4) fill_fn(t) -> 0..1 of the glass (driven by a clock)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.d * 1.5, self.y - self.d * 1.5, self.x1 + self.d * 1.5, self.y + self.d * 2.5)

    def cues(self):
        return [("slide", self.t_fill, 0.4, {})] if self.sfx else []

    def fill_x(self, t):
        if self.fill_fn is not None:
            return self.x0 + (self.x1 - self.x0) * clamp(self.fill_fn(t))
        return self.x0 + (self.x1 - self.x0) * self.frac * ease_in_out(ramp(t, self.t_fill, self.dur))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x0, x1, y, d = self.x0, self.x1, self.y, self.d
        R = skia.Rect.MakeLTRB(x0, y - d / 2, x1, y + d / 2)
        c.drawRoundRect(R.makeOffset(d * 0.12, d * 0.2), d / 2, d / 2, paint((0, 0, 0), 0.2 * a, blur=d * 0.15))
        c.drawRoundRect(R, d / 2, d / 2, paint(GLASS, 0.6 * a))
        fx = self.fill_x(t)
        if fx > x0 + 1:
            Rf = skia.Rect.MakeLTRB(x0, y - d * 0.36, fx, y + d * 0.36)
            g = skia.GradientShader.MakeLinear([skia.Point(0, y - d / 2), skia.Point(0, y + d / 2)],
                                               [color(_mix(self.rgb, (255, 255, 255), 0.35), a), color(self.rgb, a),
                                                color(_shade(self.rgb, 0.6), a)], [0.0, 0.4, 1.0])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g)
            c.drawRoundRect(Rf, d * 0.3, d * 0.3, gp)
        c.drawLine(x0 + d * 0.4, y - d * 0.26, x1 - d * 0.4, y - d * 0.26, paint((255, 255, 255), 0.5 * a, stroke=max(2.0, d * 0.08)))
        c.drawRoundRect(R, d / 2, d / 2, paint(GLASS_EDGE, 0.9 * a, stroke=max(2.0, d * 0.05)))
        for xx in (x0, x1):
            Rc = skia.Rect.MakeXYWH(xx - d * 0.28, y - d * 0.7, d * 0.56, d * 1.4)
            c.drawRoundRect(Rc, d * 0.12, d * 0.12, _brass_grad(0, Rc.top(), 0, Rc.bottom(), BRASS, a))
        if self.tick:
            n = int((x1 - x0) / self.tick + 1e-6)
            for k in range(0, n + 1):
                xx = x0 + k * self.tick
                c.drawLine(xx, y + d * 0.72, xx, y + d * (1.05 if k % 5 == 0 else 0.92), paint(MUTE, 0.9 * a, stroke=max(2.0, d * 0.06)))


class MonthDial(Item):
    """A brass odometer: a MONTH plate over three drums whose value is clock(t) (a float month; the drums roll from one
    whole month to the next). A clock, never a fact that rolls: each value it shows is the month at that moment.
    MonthDial(x, y, h, t_in, clock) ((x, y) = centre; h = the drum window's height)"""
    z = 30

    def __init__(self, x, y, h, t_in, clock, t_out=None, z=None, sfx=False, label="MONTH"):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.h, self.clock, self.label = x, y, h, clock, label

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.h * 2.6, self.y - self.h * 1.6, self.h * 5.2, self.h * 3.0)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        h = self.h
        dw = h * 0.72
        n = 3
        W_ = dw * n + h * 0.5
        R = skia.Rect.MakeXYWH(self.x - W_ / 2 - h * 0.2, self.y - h * 0.95, W_ + h * 0.4, h * 1.75)
        c.drawRoundRect(R.makeOffset(h * 0.06, h * 0.1), h * 0.2, h * 0.2, paint((0, 0, 0), 0.35 * a, blur=h * 0.1))
        c.drawRoundRect(R, h * 0.2, h * 0.2, _brass_grad(R.left(), R.top(), R.left() + h, R.bottom(), BRASS, a))
        draw_text(c, res, self.label, self.x, R.top() + h * 0.42, h * 0.32, "cond", BRASS_DK, 0.95 * a, 0.2, "center")
        m = max(0.0, float(self.clock(t)))
        whole, frac = int(m), m - int(m)
        roll = ease_in_out(clamp((frac - 0.55) / 0.4))         # the drums turn in the last part of each month
        x0 = self.x - dw * n / 2
        yc = self.y + h * 0.28
        for i in range(n):
            place = 10 ** (n - 1 - i)
            dcur = (whole // place) % 10
            nxt = ((whole + 1) // place) % 10
            Rd = skia.Rect.MakeXYWH(x0 + i * dw + dw * 0.06, yc - h * 0.45, dw * 0.88, h * 0.9)
            c.drawRect(Rd, paint((24, 24, 26), a))
            c.save(); c.clipRect(Rd)
            off = roll * h * 0.9 if nxt != dcur else 0.0
            for j, (dig, dy) in enumerate(((dcur, -off), (nxt, h * 0.9 - off))):
                if dy > h or (j == 1 and off == 0):
                    continue
                draw_text(c, res, str(dig), Rd.centerX(), yc + h * 0.26 + dy, h * 0.72, "cond", (238, 234, 222), a, 0.0, "center")
            g = skia.GradientShader.MakeLinear([skia.Point(0, Rd.top()), skia.Point(0, Rd.bottom())],
                                               [color((0, 0, 0), 0.6 * a), color((0, 0, 0), 0.0), color((0, 0, 0), 0.0),
                                                color((0, 0, 0), 0.6 * a)], [0.0, 0.3, 0.7, 1.0])
            gp = skia.Paint(); gp.setShader(g); c.drawRect(Rd, gp)
            c.restore()


class Bezel(Item):
    """A brass frame with four bolts round a photo (an inspection window on the wall); z below the Print.
    Bezel(x, y, w, h, t_in, rot=0, pad=50)"""
    z = 9

    def __init__(self, x, y, w, h, t_in, rot=0.0, pad=50, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h, self.rot, self.pad = x, y, w, h, rot, pad

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - m, self.y - m, 2 * m, 2 * m)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        p = self.pad
        R = skia.Rect.MakeXYWH(-self.w / 2 - p, -self.h / 2 - p, self.w + 2 * p, self.h + 2 * p)
        c.drawRoundRect(R.makeOffset(28, 42), 26, 26, paint((0, 0, 0), 0.45 * a, blur=30))
        c.drawRoundRect(R, 26, 26, _brass_grad(R.left(), R.top(), R.left() + 400, R.top() + 400, BRASS, a))
        c.drawRoundRect(R.makeInset(p * 0.55, p * 0.55), 12, 12, paint(BRASS_DK, 0.8 * a, stroke=6))
        c.drawRect(skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h), paint((20, 20, 20), a))
        for (bx, by) in ((R.left() + p * 0.5, R.top() + p * 0.5), (R.right() - p * 0.5, R.top() + p * 0.5),
                         (R.left() + p * 0.5, R.bottom() - p * 0.5), (R.right() - p * 0.5, R.bottom() - p * 0.5)):
            draw_bolt(c, bx, by, p * 0.28, a, True, (180, 156, 96))
        c.restore()


class Glint(Item):
    """the glass over a photo in a Bezel: a faint diagonal glint (z above the Print)"""
    z = 11

    def __init__(self, x, y, w, h, t_in, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.w, self.h = x, y, w, h

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        g = skia.GradientShader.MakeLinear([skia.Point(R.left(), R.top()), skia.Point(R.right(), R.bottom())],
                                           [color((255, 255, 255), 0.0), color((255, 255, 255), 0.16 * a),
                                            color((255, 255, 255), 0.0), color((255, 255, 255), 0.0)], [0.0, 0.3, 0.42, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRect(R, gp)


class ChartRecorder(Item):
    """A pen chart recorder: graph paper behind glass in a steel case; a pen arm draws the trace on from t_draw over dur
    (through the points in order), in vermilion. (x, y) = the centre of the PAPER (w x h). values on one y scale
    (y_min .. y_max -> bottom .. top), xs = 0..1 positions (default even). .pt(i) = the world point of value i.
    ChartRecorder(x, y, w, h, values, t_in, t_draw, dur, y_min, y_max, xs=None, rgb=VERM)"""
    z = 20

    def __init__(self, x, y, w, h, values, t_in, t_draw, dur, y_min, y_max, xs=None, rgb=None, width=16, t_out=None,
                 z=None, sfx=True, grid=(10, 8), dots=True, u_fn=None, traces=None, pen=True):
        super().__init__(t_in, t_out, z, sfx)
        self.dots, self.u_fn = dots, u_fn               # (stage 2) dots=False: no dot per point; u_fn(t) -> 0..1 drawn
        self.traces = list(traces or [])                # (stage 4) more traces under the main one: dict(values, xs, rgb,
        self.pen_on = pen                               #   width, u_fn) on the same scales; pen=False: no pen carriage
        self.x, self.y, self.w, self.h, self.values = x, y, w, h, list(values)
        self.t_draw, self.dur, self.y_min, self.y_max = t_draw, dur, y_min, y_max
        n = len(self.values)
        self.xs = xs or [k / (n - 1) for k in range(n)]
        self.rgb, self.wd, self.grid = rgb or VERM, width, grid

    def pt(self, i):
        v = self.values[i]
        return (self.x - self.w / 2 + self.xs[i] * self.w,
                self.y + self.h / 2 - (v - self.y_min) / (self.y_max - self.y_min) * self.h)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - self.h / 2 - 300, self.w + 600, self.h + 600)

    def cues(self):
        return [("pencil", self.t_draw, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        P = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        C = P.makeOutset(110, 110)
        c.drawRoundRect(C.makeOffset(30, 46), 40, 40, paint((0, 0, 0), 0.4 * a, blur=34))
        g = skia.GradientShader.MakeLinear([skia.Point(0, C.top()), skia.Point(0, C.bottom())],
                                           [color((92, 98, 102), a), color((62, 66, 70), a)])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRoundRect(C, 40, 40, gp)
        for (bx, by) in ((C.left() + 55, C.top() + 55), (C.right() - 55, C.top() + 55), (C.left() + 55, C.bottom() - 55),
                         (C.right() - 55, C.bottom() - 55)):
            draw_bolt(c, bx, by, 20, a, True, CHROME)
        c.drawRect(P, paint(PAPER, a))
        gx, gy = self.grid
        for k in range(gx * 5 + 1):
            xx = P.left() + w * k / (gx * 5)
            c.drawLine(xx, P.top(), xx, P.bottom(), paint(GRID, (0.75 if k % 5 == 0 else 0.35) * a, stroke=3 if k % 5 == 0 else 1.5))
        for k in range(gy * 5 + 1):
            yy = P.top() + h * k / (gy * 5)
            c.drawLine(P.left(), yy, P.right(), yy, paint(GRID, (0.75 if k % 5 == 0 else 0.35) * a, stroke=3 if k % 5 == 0 else 1.5))
        # (stage 4) extra traces under the main one, each drawn on by its own u_fn
        for tr in self.traces:
            uu = clamp(tr["u_fn"](t))
            vs, xs_ = tr["values"], tr.get("xs") or [k / (len(tr["values"]) - 1) for k in range(len(tr["values"]))]
            if uu <= 0:
                continue
            pp = [(x - w / 2 + xs_[k] * w, y + h / 2 - (vs[k] - self.y_min) / (self.y_max - self.y_min) * h) for k in range(len(vs))]
            nn = len(pp) - 1
            ff = uu * nn
            ii = min(int(ff), nn - 1)
            pth = skia.Path(); pth.moveTo(*pp[0])
            for k in range(1, ii + 1):
                pth.lineTo(*pp[k])
            pth.lineTo(pp[ii][0] + (pp[ii + 1][0] - pp[ii][0]) * (ff - ii), pp[ii][1] + (pp[ii + 1][1] - pp[ii][1]) * (ff - ii))
            q = paint(tr.get("rgb", DEBT), a, stroke=tr.get("width", self.wd)); q.setStrokeJoin(skia.Paint.kRound_Join)
            q.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawPath(pth, q)
        # the trace, drawn on through the points
        u = clamp((t - self.t_draw) / self.dur) if self.dur > 0 else (1.0 if t >= self.t_draw else 0.0)
        if self.u_fn is not None:
            u = clamp(self.u_fn(t))
        pts = [self.pt(i) for i in range(len(self.values))]
        if u > 0:
            n = len(pts) - 1
            f = u * n
            i_ = min(int(f), n - 1)
            pth = skia.Path(); pth.moveTo(*pts[0])
            for k in range(1, i_ + 1):
                pth.lineTo(*pts[k])
            ex = pts[i_][0] + (pts[i_ + 1][0] - pts[i_][0]) * (f - i_)
            ey = pts[i_][1] + (pts[i_ + 1][1] - pts[i_][1]) * (f - i_)
            pth.lineTo(ex, ey)
            q = paint(self.rgb, a, stroke=self.wd); q.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(pth, q)
            for k in range(0, i_ + 1):
                if self.dots:
                    c.drawCircle(*pts[k], self.wd * 1.25, paint(self.rgb, a))
            pen = (ex, ey)
        else:
            pen = pts[0]
        # the pen carriage: a rail along the case's top, a carriage on it, a thin rod down to the pen
        c.drawLine(P.left(), C.top() + 55, P.right(), C.top() + 55, paint((150, 154, 158), 0.9 * a, stroke=10))
        if self.pen_on:
            c.drawLine(pen[0], C.top() + 55, pen[0], pen[1], paint((40, 42, 46), 0.7 * a, stroke=5))
            c.drawRoundRect(skia.Rect.MakeXYWH(pen[0] - 40, C.top() + 30, 80, 50), 10, 10, paint((180, 184, 188), a))
            c.drawCircle(pen[0], pen[1], 16, paint(self.rgb, a))
        # the glass
        g2 = skia.GradientShader.MakeLinear([skia.Point(P.left(), P.top()), skia.Point(P.left() + w * 0.6, P.bottom())],
                                            [color((255, 255, 255), 0.12 * a), color((255, 255, 255), 0.0)])
        gp2 = skia.Paint(AntiAlias=True); gp2.setShader(g2)
        c.drawRect(P, gp2)


class Plate(Item):
    """A small plate with a label: laid out dim from t_in and lit at lit_t. style 'brass' (engraved: pale and faint ->
    polished with dark type), 'enamel' (navy: dim -> cream type, a vermilion left edge) or 'verm' (a vermilion enamel tag,
    white type). (x, y) = centre. Plate(x, y, w, h, t_in, lit_t, text, size=None, style='brass')"""
    z = 28

    def __init__(self, x, y, w, h, t_in, lit_t, text, size=None, style="brass", rot=0.0, t_out=None, z=None, sfx=True,
                 align="left", pre=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.text, self.style, self.rot = x, y, w, h, lit_t, text, style, rot
        self.size = size or h * 0.5
        self.align = align
        self.pre = pre                                  # (stage 2) the text shown before lit_t (e.g. 'MONTH ??'), None = text

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 2, self.w * 2, self.h * 4)

    def cues(self):
        return [("pop", self.lit_t, 0.4, {})] if self.sfx else []

    def texts_for_check(self, res):
        sz = min(self.size, kit.fit(res, self.text, self.w - 110, "cond", 0.06))
        w = kit.text_width(res, self.text, sz, "cond", 0.06)
        cx = self.x if self.align == "center" else self.x - self.w / 2 + 60 + w / 2
        return [(self.text, sz, "cond", (cx, self.y + sz * 0.36))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        rad = self.h * 0.18
        c.drawRoundRect(R.makeOffset(12, 18), rad, rad, paint((0, 0, 0), 0.28 * a * (0.5 + 0.5 * v), blur=12))
        if self.style == "brass":
            c.drawRoundRect(R, rad, rad, _brass_grad(R.left(), R.top(), R.left(), R.bottom(), _mix((214, 196, 150), BRASS, v), a))
            c.drawRoundRect(R, rad, rad, paint(BRASS_DK, 0.6 * a, stroke=4))
            trgb = _mix((176, 152, 100), (40, 28, 10), v)
        elif self.style == "enamel":
            c.drawRoundRect(R, rad, rad, paint(_mix((120, 128, 150), NAVY, v), a))
            if v > 0:
                c.drawRoundRect(skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, 26, self.h), 10, 10, paint(VERM, a * v))
            trgb = _mix((168, 172, 186), SIGN_INK, v)
        else:
            c.drawRoundRect(R, rad, rad, paint(_mix((236, 196, 180), VERM, v), a))
            trgb = _mix((250, 236, 228), (255, 255, 255), v)
        sz = min(self.size, kit.fit(res, self.text, self.w - 110, "cond", 0.06))
        txt = self.pre if (self.pre is not None and t < self.lit_t) else self.text
        if self.align == "center":
            draw_text(c, res, txt, 0, sz * 0.36, sz, "cond", trgb, a, 0.06, "center")
        else:
            draw_text(c, res, txt, -self.w / 2 + 60, sz * 0.36, sz, "cond", trgb, a, 0.06, "left")
        c.restore()


class ListForm(Item):
    """A clipboard with a blank DEBT LIST form (a RECREATION / an example form): a header, column heads, empty rows.
    It slides up into place at t_in with a blank sheet; the form prints on at form_t (default t_in); lit=[(t, col)]
    lights column heads in vermilion. (x, y) = the board's centre. ListForm(x, y, w, h, t_in, cols=(...), rows=4, form_t=None)"""
    z = 26

    def __init__(self, x, y, w, h, t_in, title="DEBT LIST", cols=("DEBT", "BALANCE", "RATE", "MINIMUM"), rows=4,
                 rot=-2.0, t_out=None, z=None, sfx=True, lit=None, form_t=None, col_size=70, title_size=120, fill=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.title, self.cols, self.rows, self.rot = x, y, w, h, title, cols, rows, rot
        self.form_t = t_in if form_t is None else form_t
        self.lit = lit or []                                          # [(t, col index)] column heads lit in vermilion
        self.col_size, self.title_size = col_size, title_size         # (stage 2) bigger type for a close-up
        self.fill = fill or []                                        # (stage 2) [(t, row)]: grey pencil strokes fill a row

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - m, self.y - m, 2 * m, 2 * m + 600)

    def cues(self):
        return [("slide", self.t_in, 0.4, {}), ("pencil", self.form_t, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.5))
        a = self.fade(t) * min(1.0, u * 1.5)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y + (1 - u) * 400); c.rotate(self.rot)
        w, h = self.w, self.h
        B = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.drawRoundRect(B.makeOffset(30, 44), 40, 40, paint((0, 0, 0), 0.45 * a, blur=30))
        c.drawRoundRect(B, 40, 40, paint(OAK, a))
        c.drawRoundRect(B, 40, 40, paint(_shade(OAK, 0.7), 0.8 * a, stroke=8))
        P = B.makeInset(70, 70); P = skia.Rect.MakeLTRB(P.left(), P.top() + 90, P.right(), P.bottom())
        c.drawRect(P.makeOffset(8, 12), paint((0, 0, 0), 0.25 * a, blur=10))
        c.drawRect(P, paint(PAPER, a))
        # the clip
        Cl = skia.Rect.MakeXYWH(-w * 0.18, -h / 2 + 10, w * 0.36, 170)
        c.drawRoundRect(Cl, 30, 30, paint((176, 180, 184), a))
        c.drawRoundRect(Cl, 30, 30, paint((110, 114, 118), a, stroke=6))
        c.drawCircle(0, -h / 2 + 70, 24, paint((90, 94, 98), a))
        # the form (prints on at form_t)
        a = a * ramp(t, self.form_t, 0.35)
        if a <= 0:
            c.restore()
            return
        tx = P.left() + 70
        draw_text(c, res, self.title, tx, P.top() + 40 + self.title_size, self.title_size, "cond", PAPER_INK, a, 0.08, "left")
        y0 = P.top() + 160 + self.title_size
        cw = (P.width() - 140) / len(self.cols)
        fr = (0.0, 0.30, 0.58, 0.76) if len(self.cols) == 4 else tuple(k / len(self.cols) for k in range(len(self.cols)))
        for i, s in enumerate(self.cols):
            v = 0.0
            for (tt, ci) in self.lit:
                if ci == i:
                    v = max(v, ramp(t, tt, 0.3))
            draw_text(c, res, s, tx + fr[i] * (P.width() - 140), y0, self.col_size, "cond", _mix((110, 110, 110), VERM_DEEP, v), a,
                      0.06, "left")
        c.drawLine(tx, y0 + 30, P.right() - 70, y0 + 30, paint(PAPER_INK, 0.8 * a, stroke=5))
        rh = (P.bottom() - 80 - (y0 + 30)) / self.rows
        for r in range(1, self.rows + 1):
            yy = y0 + 30 + r * rh
            c.drawLine(tx, yy, P.right() - 70, yy, paint((150, 160, 170), 0.8 * a, stroke=3))
        for (tt, r) in self.fill:                                     # grey pencil 'writing' in a row (no words: rows)
            u = ramp(t, tt, 0.35)
            if u <= 0:
                continue
            yy = y0 + 30 + (r + 0.62) * rh
            for i in range(len(self.cols)):
                xa = tx + fr[i] * (P.width() - 140) + 6
                xb = (tx + fr[i + 1] * (P.width() - 140) - 60) if i + 1 < len(self.cols) else P.right() - 90
                L_ = (xb - xa) * (0.55 + 0.35 * _hash(r * 7 + i)) * ease_out_cubic(clamp(u * 1.6 - i * 0.15))
                if L_ > 4:
                    q = paint((96, 100, 108), 0.75 * a, stroke=rh * 0.16); q.setStrokeCap(skia.Paint.kRound_Cap)
                    c.drawLine(xa, yy, xa + L_, yy - rh * 0.03, q)
        for i in range(1, len(self.cols)):
            xx = tx + fr[i] * (P.width() - 140) - 24
            c.drawLine(xx, y0 - 60, xx, P.bottom() - 80, paint((190, 196, 202), 0.7 * a, stroke=3))
        c.restore()


class Faucet(Item):
    """A big brass tap seen face-on, with a wheel handle and a drop that forms and falls every `per` seconds from
    t_drip on. (x, y) = the spout's mouth. Faucet(x, y, s, t_in, t_drip=None, per=1.2, ink=DEBT)"""
    z = 24

    def __init__(self, x, y, s, t_in, t_drip=None, per=1.2, ink=None, fall=700.0, t_out=None, z=None, sfx=False, drop_t=None,
                 on=None, wheel=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.t_drip, self.per, self.ink, self.fall = x, y, s, t_drip, per, ink or DEBT, fall
        self.drop_t = drop_t or []                                    # extra single drops at given times
        self.on = on                                                  # (stage 3) on(t0) -> bool: a drop due at t0 forms only if True
        self.wheel = wheel                                            # (stage 3) wheel(t) -> degrees: the handle turns

    def bounds(self, res):
        s = self.s
        return skia.Rect.MakeLTRB(self.x - s * 2, self.y - s * 2.5, self.x + s * 4.5, self.y + self.fall + s)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, s = self.x, self.y, self.s
        d = s * 0.5
        pth = skia.Path(); pth.moveTo(x + s * 4.0, y - s * 1.9); pth.lineTo(x + s * 0.9, y - s * 1.9)
        pth.quadTo(x, y - s * 1.9, x, y - s * 1.0); pth.lineTo(x, y - d * 0.3)
        c.save(); c.translate(s * 0.12, s * 0.2); c.drawPath(pth, paint((0, 0, 0), 0.3 * a, stroke=d, blur=s * 0.15)); c.restore()
        c.drawPath(pth, paint(BRASS_DK, a, stroke=d))
        c.drawPath(pth, paint(BRASS, a, stroke=d * 0.72))
        c.drawPath(pth, paint(BRASS_HI, 0.6 * a, stroke=d * 0.16))
        Rm = skia.Rect.MakeXYWH(x - d * 0.8, y - d * 0.6, d * 1.6, d * 0.6)
        c.drawRect(Rm, _brass_grad(Rm.left(), 0, Rm.right(), 0, BRASS, a))
        Rb = skia.Rect.MakeXYWH(x + s * 3.6, y - s * 2.5, s * 0.9, s * 1.2)
        c.drawRoundRect(Rb, s * 0.15, s * 0.15, _brass_grad(Rb.left(), 0, Rb.right(), 0, BRASS, a))
        draw_wheel(c, x + s * 1.9, y - s * 2.35, s * 0.62, a, BRASS_DK, 12 + (self.wheel(t) if self.wheel else 0.0))
        # drops: each forms at the mouth (grows), then falls `fall` px
        times = []
        lead = 0.45 if self.on is not None else 0.0                   # (stage 3, with on=) the next drop is seen forming
        if self.t_drip is not None and t >= self.t_drip - lead:
            k0 = int((t - self.t_drip + lead) / self.per)
            times += [self.t_drip + k * self.per for k in range(max(0, k0 - 2), k0 + 1)]
            if self.on is not None:
                times = [tt for tt in times if self.on(tt)]
        times += [tt for tt in self.drop_t if tt - 0.6 <= t]
        r_ = s * 0.16
        for t0 in times:
            grow = clamp((t - t0 + 0.45) / 0.45)                      # forms in the 0.45 s before t0
            if t < t0:
                if grow > 0:
                    yy = y + r_ * grow
                    c.drawCircle(x, yy, r_ * grow, paint(self.ink, 0.95 * a))
                continue
            u = (t - t0) / 0.38
            if u <= 1:
                yy = y + r_ + self.fall * u * u
                dp_ = skia.Path(); dp_.moveTo(x, yy - r_ * 2.3)
                dp_.quadTo(x + r_ * 1.05, yy - r_ * 0.2, x, yy + r_); dp_.quadTo(x - r_ * 1.05, yy - r_ * 0.2, x, yy - r_ * 2.3)
                c.drawPath(dp_, paint(self.ink, 0.95 * a))
                c.drawCircle(x - r_ * 0.3, yy - r_ * 0.2, r_ * 0.25, paint((255, 255, 255), 0.6 * a))


# ====================================================================== copied from L028 (via L027 / L026 / L025), recoloured

# ====================================================================== copied from L027 (via L026 / L025 / L024 / L023), recoloured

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
    down, negative = up). Bracket(x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=VERM)"""
    z = 55

    def __init__(self, x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=VERM, t_out=None, z=None, sfx=True):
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
    """A highlight over a phrase on paper (vermilion, multiply blend so the type stays dark): a bar w x h centred at
    (x, y), swept left -> right from t_in over dur. Marker(x, y, w, h, t_in, dur=0.5, rot=0.0)"""
    z = 13

    def __init__(self, x, y, w, h, t_in, dur=0.5, rot=0.0, rgb=VERM, alpha=0.30, t_out=None, z=None, sfx=True):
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
    """kit Txt drawn in `dim_rgb` from t_in (an unlit label: a card laid out on arrival, never half-empty) until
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
    Ring(x, y, r, t_in, width=10, rgb=VERM, dur=0.01, dash=None, ry=None)"""
    z = 20

    def __init__(self, x, y, r, t_in, width=10, rgb=VERM, dur=0.01, dash=None, ry=None, t_out=None, z=None, sfx=False):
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
    cross nearby text): drawn on clockwise from the top-left over dur. dash=(on, off) makes it a stitched line.
    Loop(x0, y0, x1, y1, t_in, radii=(tl, tr, br, bl), width=16, rgb=VERM, dur=0.5, dash=None)"""
    z = 20

    def __init__(self, x0, y0, x1, y1, t_in, radii=(100, 100, 100, 100), width=16, rgb=VERM, dur=0.5, dash=None,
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
    """A vermilion pulse from a point (something lights, a hit lands): two expanding rings. Ping(x, y, t_in, r=260, rings=2)"""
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
                c.drawCircle(self.x, self.y, rr, paint(VERM, 0.8 * (1 - u), stroke=max(6.0, self.r * 0.07)))


class Check(Item):
    """A drawn tick mark (Bebas Neue has no check glyph). Check(x, y, size, t_in, rgb=VERM_DEEP, width=None, dur=0.25)"""
    z = 50

    def __init__(self, x, y, size, t_in, rgb=VERM_DEEP, width=None, dur=0.25, t_out=None, z=None, sfx=False):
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




# ====================================================================== more for chapter 1 (stage 1)

class TankBand(Item):
    """A band of colour inside a Tank's glass between $lo and $hi (e.g. the cards' share of the nation's debt), drawn on
    from the bottom over dur at t_in. TankBand(tank, lo, hi, t_in, rgb=VERM, dur=0.5)"""
    z = 23

    def __init__(self, tank, lo, hi, t_in, rgb=None, dur=0.5, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.tank, self.lo, self.hi, self.rgb, self.dur = tank, lo, hi, rgb or VERM, dur

    def bounds(self, res):
        return self.tank.bounds(res)

    def cues(self):
        return [("pop", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        tk = self.tank
        y0 = tk.base - self.lo / tk.unit * tk.ppm
        y1 = tk.base - (self.lo + (self.hi - self.lo) * u) / tk.unit * tk.ppm
        R = skia.Rect.MakeLTRB(tk.x - tk.w / 2 + 3, y1, tk.x + tk.w / 2 - 3, y0)
        g = skia.GradientShader.MakeLinear([skia.Point(R.left(), 0), skia.Point(R.right(), 0)],
                                           [color(VERM_HI, a), color(self.rgb, a), color(_shade(self.rgb, 0.7), a)], [0.0, 0.45, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRect(R, gp)
        c.drawLine(R.left(), y1, R.right(), y1, paint(VERM_HI, 0.9 * a, stroke=max(3.0, tk.w * 0.03)))


class Manifold(Item):
    """The plumbing under a row of tanks: a horizontal brass pipe from x0 to x1 at y, with a short stub up to each
    valve (xs, up to y_top), and an optional outlet going on to the right (x1 + out). Manifold(x0, x1, y, xs, y_top, t_in)"""
    z = 18

    def __init__(self, x0, x1, y, xs, y_top, t_in, d=46, out=0.0, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x0, self.x1, self.y, self.xs, self.y_top, self.d, self.out = x0, x1, y, xs, y_top, d, out

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y_top - 200, self.x1 + self.out + 200, self.y + 200)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        d = self.d
        for x in self.xs:
            draw_pipe_v(c, x, self.y_top, self.y, d * 0.8, a)
        draw_pipe_h(c, self.x0, self.x1 + self.out, self.y, d, a)
        for x in self.xs:
            Rc = skia.Rect.MakeXYWH(x - d * 0.75, self.y - d * 0.75, d * 1.5, d * 1.5)
            c.drawRoundRect(Rc, d * 0.3, d * 0.3, _brass_grad(Rc.left(), Rc.top(), Rc.right(), Rc.bottom(), BRASS, a))


# ====================================================================== stage 2 (chapters II-III, 25 Dec 2026)

def _dial_face(c, x, y, r, a, rgb=(248, 244, 232)):
    """a big instrument dial: shadow, a brass bezel, a cream face"""
    c.drawCircle(x + r * 0.08, y + r * 0.12, r * 1.1, paint((0, 0, 0), 0.38 * a, blur=r * 0.12))
    c.drawCircle(x, y, r * 1.1, _brass_grad(x - r, y - r, x + r, y + r, BRASS, a))
    c.drawCircle(x, y, r * 1.1, paint(BRASS_DK, 0.7 * a, stroke=max(2.0, r * 0.02)))
    c.drawCircle(x, y, r * 0.97, paint(BRASS_DK, 0.8 * a))
    c.drawCircle(x, y, r * 0.94, paint(rgb, a))
    for k in range(4):                                             # four bezel screws
        ang = math.radians(45 + 90 * k)
        draw_bolt(c, x + math.cos(ang) * r * 1.03, y + math.sin(ang) * r * 1.03, r * 0.035, a, True, (180, 156, 96))


def _dial_glass(c, x, y, r, a):
    g = skia.GradientShader.MakeLinear([skia.Point(x - r, y - r), skia.Point(x + r * 0.2, y + r * 0.2)],
                                       [color((255, 255, 255), 0.26 * a), color((255, 255, 255), 0.0)])
    gp = skia.Paint(AntiAlias=True); gp.setShader(g)
    c.drawCircle(x, y, r * 0.92, gp)


def _needle(c, x, y, ang, r, a, rgb=(20, 20, 22), w=None):
    w = w or max(3.0, r * 0.045)
    tip = (x + math.cos(ang) * r * 0.80, y + math.sin(ang) * r * 0.80)
    tail = (x - math.cos(ang) * r * 0.16, y - math.sin(ang) * r * 0.16)
    nx, ny = -math.sin(ang), math.cos(ang)
    p = skia.Path()
    p.moveTo(*tip); p.lineTo(x + nx * w, y + ny * w); p.lineTo(*tail); p.lineTo(x - nx * w, y - ny * w); p.close()
    c.save(); c.translate(r * 0.02, r * 0.035); c.drawPath(p, paint((0, 0, 0), 0.3 * a, blur=r * 0.012)); c.restore()
    c.drawPath(p, paint(rgb, a))


class RateGauge(Item):
    """A big rate gauge (a pressure gauge read in % A YEAR): a brass bezel, a cream dial, a scale 0..vmax (a tick every
    1, a number every `step`), black needles that swing from 0 to their value at t_set (pictures: the figures land as
    type beside the gauge), each with a small cream tag on it (needles=[(value, t_set, tag)]), and an optional
    VERMILION mark at `avg` lit at avg_t (a reference rate). 0 sits at bottom-left, vmax at bottom-right (270 degrees).
    .pt(v, rr) = the world point at value v, radius rr.
    RateGauge(x, y, r, t_in, needles=[(24, t, 'A')], vmax=30, step=5, avg=None, avg_t=None, label='% A YEAR')"""
    z = 26

    def __init__(self, x, y, r, t_in, needles=(), vmax=30.0, step=5, avg=None, avg_t=None, label="% A YEAR", t_out=None,
                 z=None, sfx=True, num_size=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.needles, self.vmax, self.step = x, y, r, list(needles), vmax, step
        self.avg, self.avg_t, self.label = avg, avg_t, label
        self.num_size = num_size or r * 0.2

    def ang(self, v):
        return math.radians(135 + 270 * clamp(v / self.vmax))

    def pt(self, v, rr):
        a_ = self.ang(v)
        return self.x + math.cos(a_) * rr, self.y + math.sin(a_) * rr

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 1.5, self.y - self.r * 1.5, self.r * 3, self.r * 3)

    def cues(self):
        return [("tick", n[1], 0.4, {}) for n in self.needles] if self.sfx else []

    def texts_for_check(self, res):
        out = []
        for v in range(0, int(self.vmax) + 1, self.step):
            px, py = self.pt(v, self.r * 0.6)
            out.append((str(v), self.num_size, "cond", (px, py + self.num_size * 0.35)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        _dial_face(c, x, y, r, a)
        n = int(self.vmax)
        for k in range(n + 1):
            ang = self.ang(k)
            major = k % self.step == 0
            r0 = r * (0.74 if major else 0.81)
            c.drawLine(x + math.cos(ang) * r0, y + math.sin(ang) * r0, x + math.cos(ang) * r * 0.89, y + math.sin(ang) * r * 0.89,
                       paint(INK, 0.85 * a, stroke=max(1.5, r * (0.022 if major else 0.010))))
        for v in range(0, n + 1, self.step):
            px, py = self.pt(v, r * 0.6)
            draw_text(c, res, str(v), px, py + self.num_size * 0.35, self.num_size, "cond", INK, 0.9 * a, 0.02, "center")
        if self.label:
            draw_text(c, res, self.label, x, y + r * 0.56, r * 0.145, "cond", MUTE, 0.9 * a, 0.08, "center")
        if self.avg is not None and self.avg_t is not None:
            v = ramp(t, self.avg_t, 0.3)
            if v > 0:
                ang = self.ang(self.avg)
                c.drawLine(x + math.cos(ang) * r * 0.70, y + math.sin(ang) * r * 0.70, x + math.cos(ang) * r * 0.93,
                           y + math.sin(ang) * r * 0.93, paint(VERM, a * v, stroke=max(4.0, r * 0.045)))
                tx, ty = x + math.cos(ang) * r * 0.955, y + math.sin(ang) * r * 0.955
                nx, ny = -math.sin(ang), math.cos(ang)
                tri = skia.Path()
                tri.moveTo(tx, ty)
                tri.lineTo(tx + math.cos(ang) * r * 0.11 + nx * r * 0.065, ty + math.sin(ang) * r * 0.11 + ny * r * 0.065)
                tri.lineTo(tx + math.cos(ang) * r * 0.11 - nx * r * 0.065, ty + math.sin(ang) * r * 0.11 - ny * r * 0.065)
                tri.close()
                c.drawPath(tri, paint(VERM, a * v))
        for (val, t_set, tag) in self.needles:
            u = ease_out_back(ramp(t, t_set, 0.7), 1.2) if t >= t_set else 0.0
            ang = self.ang(val * u)
            _needle(c, x, y, ang, r, a)
            if tag:
                tx, ty = x + math.cos(ang) * r * 0.38, y + math.sin(ang) * r * 0.38
                c.drawCircle(tx, ty, r * 0.11, paint((246, 242, 230), a))
                c.drawCircle(tx, ty, r * 0.11, paint((20, 20, 22), a, stroke=max(2.0, r * 0.014)))
                draw_text(c, res, tag, tx, ty + r * 0.055, r * 0.155, "cond", INK, a, 0.0, "center")
        c.drawCircle(x, y, r * 0.075, _brass_grad(x - r * 0.07, y - r * 0.07, x + r * 0.07, y + r * 0.07, BRASS, a))
        _dial_glass(c, x, y, r, a)


class EngravedPlate(Item):
    """A riveted brass plate on the panel with engraved lines (dark type cut into brass; laid out faint from t_in, the
    engraving darkens in at lit_t). lines = [(text, size)]; a line starting with '!' is filled VERMILION (the
    assumption, the key word). (x, y) = the plate's top centre; w = its width.
    EngravedPlate(x, y, w, lines, t_in, lit_t, align='center')"""
    z = 25

    def __init__(self, x, y, w, lines, t_in, lit_t, align="center", t_out=None, z=None, sfx=True, pad=70, lead=1.38):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.lines, self.lit_t, self.align, self.pad, self.lead = x, y, w, list(lines), lit_t, align, pad, lead

    def height(self):
        return sum(sz * self.lead for _, sz in self.lines) + self.pad * 1.3

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - 100, self.w * 2, self.height() + 300)

    def cues(self):
        return [("pop", self.lit_t, 0.3, {})] if self.sfx else []

    def _rows(self):
        out, yy = [], self.y + self.pad * 0.55
        for (txt, sz) in self.lines:
            yy += sz * self.lead
            out.append((txt, sz, yy - sz * 0.32))
        return out

    def texts_for_check(self, res):
        out = []
        for (txt, sz, yb) in self._rows():
            tt = txt[1:] if txt.startswith("!") else txt
            w = kit.text_width(res, tt, sz, "cond", 0.06)
            cx = self.x if self.align == "center" else self.x - self.w / 2 + self.pad + w / 2
            out.append((tt, sz, "cond", (cx, yb)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y, self.w, self.height())
        c.drawRoundRect(R.makeOffset(16, 24), 20, 20, paint((0, 0, 0), 0.3 * a, blur=16))
        c.drawRoundRect(R, 20, 20, _brass_grad(R.left(), R.top(), R.left(), R.bottom(), (214, 180, 104), a))
        c.drawRoundRect(R.makeInset(18, 18), 12, 12, paint(BRASS_DK, 0.55 * a, stroke=4))
        for (bx, by) in ((R.left() + 36, R.top() + 36), (R.right() - 36, R.top() + 36), (R.left() + 36, R.bottom() - 36),
                         (R.right() - 36, R.bottom() - 36)):
            draw_bolt(c, bx, by, 13, a, False, (170, 140, 80))
        lit = ramp(t, self.lit_t, 0.4)
        trgb = _mix((158, 128, 70), (34, 22, 6), lit)
        for (txt, sz, yb) in self._rows():
            hot = txt.startswith("!")
            tt = txt[1:] if hot else txt
            rgb = _mix((158, 128, 70), VERM_DEEP, lit) if hot else trgb
            if self.align == "center":
                xx, al = self.x, "center"
            else:
                xx, al = self.x - self.w / 2 + self.pad, "left"
            draw_text(c, res, tt, xx + 2, yb + 3, sz, "cond", (255, 240, 200), 0.35 * a, 0.06, al)
            draw_text(c, res, tt, xx, yb, sz, "cond", rgb, a, 0.06, al)


class RateRail(Item):
    """Rates on one horizontal scale: a glass rail from x0 (0 %) to x1 (vmax %) with a tick every 1 % and a number every
    `step` under it; markers = [(value, t, 'up'|'down', rgb)]: a pointer above ('up', the household's rate) or a tick
    below ('down', a reference average) lit at t. .xof(v) = the world x of a rate.
    RateRail(x0, x1, y, t_in, vmax=25, step=5, markers=[...])"""
    z = 24

    def __init__(self, x0, x1, y, t_in, vmax=25.0, step=5, markers=(), d=56, t_out=None, z=None, sfx=True, num_size=84):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.vmax, self.step, self.markers, self.d = x0, x1, y, vmax, step, list(markers), d
        self.num_size = num_size

    def xof(self, v):
        return self.x0 + (self.x1 - self.x0) * v / self.vmax

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 400, self.x1 + 200, self.y + 400)

    def cues(self):
        return [("tick", m[1], 0.3, {}) for m in self.markers] if self.sfx else []

    def texts_for_check(self, res):
        return [(f"{v}%", self.num_size, "cond", (self.xof(v), self.y + self.d * 1.2 + self.num_size))
                for v in range(0, int(self.vmax) + 1, self.step)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x0, x1, y, d = self.x0, self.x1, self.y, self.d
        R = skia.Rect.MakeLTRB(x0, y - d / 2, x1, y + d / 2)
        c.drawRoundRect(R.makeOffset(d * 0.12, d * 0.2), d / 2, d / 2, paint((0, 0, 0), 0.2 * a, blur=d * 0.15))
        c.drawRoundRect(R, d / 2, d / 2, paint(GLASS, 0.7 * a))
        c.drawLine(x0 + d * 0.4, y - d * 0.22, x1 - d * 0.4, y - d * 0.22, paint((255, 255, 255), 0.5 * a, stroke=max(2.0, d * 0.08)))
        c.drawRoundRect(R, d / 2, d / 2, paint(GLASS_EDGE, 0.9 * a, stroke=max(2.0, d * 0.05)))
        for xx in (x0, x1):
            Rc = skia.Rect.MakeXYWH(xx - d * 0.3, y - d * 0.75, d * 0.6, d * 1.5)
            c.drawRoundRect(Rc, d * 0.12, d * 0.12, _brass_grad(0, Rc.top(), 0, Rc.bottom(), BRASS, a))
        for k in range(int(self.vmax) + 1):
            xx = self.xof(k)
            major = k % self.step == 0
            c.drawLine(xx, y + d * 0.62, xx, y + d * (1.15 if major else 0.9), paint(MUTE, 0.9 * a, stroke=4 if major else 2.5))
        for v in range(0, int(self.vmax) + 1, self.step):
            draw_text(c, res, f"{v}%", self.xof(v), y + d * 1.2 + self.num_size, self.num_size, "cond", MUTE, 0.9 * a, 0.04, "center")
        for (v, tt, kind, rgb) in self.markers:
            u = ramp(t, tt, 0.3)
            if u <= 0:
                continue
            xx = self.xof(v)
            if kind == "up":                                       # a pointer above the rail, pointing down at it
                s = d * 0.9
                p = skia.Path(); p.moveTo(xx, y - d * 0.55); p.lineTo(xx - s * 0.6, y - d * 0.55 - s); p.lineTo(xx + s * 0.6, y - d * 0.55 - s)
                p.close()
                c.save(); c.translate(0, -(1 - ease_out_cubic(u)) * 80)
                c.drawPath(p, paint(rgb, a * u))
                c.drawLine(xx, y - d * 0.55 - s, xx, y - d * 0.55 - s - 60, paint(rgb, a * u, stroke=8))
                c.restore()
                c.drawLine(xx, y - d * 0.5, xx, y + d * 0.5, paint(rgb, 0.9 * a * u, stroke=7))
            else:                                                  # a reference tick through and under the rail
                c.drawLine(xx, y - d * 0.5, xx, y + d * 2.0, paint(rgb, a * u, stroke=9))
                c.drawCircle(xx, y + d * 2.0, 11, paint(rgb, a * u))


class BigValve(Item):
    """A drain valve seen CLOSE UP (a detail of a tank's valve): at the top the foot of the tank (its brass floor cap and
    a band of debt ink behind glass, `glass=True`), a brass pipe down into a cast valve body with a bonnet, a long lever
    on a pivot (iron; VERMILION from aim_t), a spout under it and, from flow_t, a stream running out (the payment). A
    riveted brass plate hangs from the body with engraved lines plate=[(text, size), ...] (dark type on brass; lit at
    plate_t: the type darkens in). (x, y) = the pivot; s = the body's width.
    BigValve(x, y, s, t_in, plate=(), plate_t=None, aim_t=None, flow_t=None, open=0.4, glass=True)"""
    z = 25

    def __init__(self, x, y, s, t_in, plate=(), plate_t=None, aim_t=None, flow_t=None, open=0.4, glass=True, plate_w=None,
                 t_out=None, z=None, sfx=True, stream_rgb=None, plate_dy=None, glass_h=None, stream_len=1.3):
        super().__init__(t_in, t_out, z, sfx)
        self.stream_len = stream_len
        self.glass_h = glass_h if glass_h is not None else s * 0.9
        self.x, self.y, self.s, self.plate, self.plate_t = x, y, s, list(plate), plate_t
        self.aim_t, self.flow_t, self.open_, self.glass = aim_t, flow_t, open, glass
        self.plate_w = plate_w or s * 2.4
        self.stream_rgb = stream_rgb or (150, 156, 162)
        self.plate_dy = plate_dy if plate_dy is not None else s * 1.05

    def bounds(self, res):
        s = self.s
        return skia.Rect.MakeXYWH(self.x - max(s * 2.2, self.plate_w), self.y - s * 2.6, max(s * 4.4, self.plate_w * 2), s * 6)

    def cues(self):
        out = []
        if self.sfx and self.aim_t is not None:
            out.append(("click", self.aim_t, 0.4, {}))
        if self.sfx and self.plate_t is not None:
            out.append(("pop", self.plate_t, 0.3, {}))
        return out

    def plate_rect(self):
        h = sum(sz * 1.35 for _, sz in self.plate) + 70
        return skia.Rect.MakeXYWH(self.x - self.plate_w / 2, self.y + self.plate_dy, self.plate_w, h)

    def texts_for_check(self, res):
        if not self.plate:
            return []
        R = self.plate_rect()
        out, yy = [], R.top() + 35
        for (txt, sz) in self.plate:
            yy += sz * 1.35
            out.append((txt, sz, "cond", (self.x, yy - sz * 0.35)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, s = self.x, self.y, self.s
        # the tank's foot: glass with ink, the brass floor cap
        if self.glass:
            G = skia.Rect.MakeLTRB(x - s * 0.95, y - s * 1.55 - self.glass_h, x + s * 0.95, y - s * 1.55)
            c.drawRect(G, paint(GLASS, 0.55 * a))
            g = skia.GradientShader.MakeLinear([skia.Point(G.left(), 0), skia.Point(G.right(), 0)],
                                               [color(_mix(DEBT, DEBT_HI, 0.55), a), color(DEBT, a), color(_shade(DEBT, 0.62), a)],
                                               [0.0, 0.45, 1.0])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g)
            c.drawRect(G, gp)
            c.drawLine(G.left() + s * 0.25, G.top(), G.left() + s * 0.25, G.bottom(), paint((255, 255, 255), 0.35 * a, stroke=s * 0.08))
            c.drawLine(G.left(), G.top(), G.left(), G.bottom(), paint(GLASS_EDGE, 0.9 * a, stroke=max(3.0, s * 0.025)))
            c.drawLine(G.right(), G.top(), G.right(), G.bottom(), paint(GLASS_EDGE, 0.9 * a, stroke=max(3.0, s * 0.025)))
            Rc = skia.Rect.MakeXYWH(x - s * 1.18, y - s * 1.62, s * 2.36, s * 0.34)
            c.drawRoundRect(Rc.makeOffset(s * 0.05, s * 0.08), s * 0.08, s * 0.08, paint((0, 0, 0), 0.3 * a, blur=s * 0.05))
            c.drawRoundRect(Rc, s * 0.08, s * 0.08, _brass_grad(Rc.left(), 0, Rc.right(), 0, BRASS, a))
            c.drawRoundRect(Rc, s * 0.08, s * 0.08, paint(BRASS_DK, 0.7 * a, stroke=max(2.0, s * 0.015)))
        # the pipe down into the body
        d = s * 0.34
        draw_pipe_v(c, x, y - s * 1.3, y - s * 0.3, d, a)
        draw_collar(c, x, y - s * 0.95, d, True, a)
        # the stream out of the spout (the payment leaving)
        if self.flow_t is not None:
            u = ramp(t, self.flow_t, 0.4)
            if u > 0:
                sw = s * 0.16
                y0 = y + s * 0.82
                L_ = s * self.stream_len * ease_out_cubic(u)
                c.drawRect(skia.Rect.MakeLTRB(x - sw / 2, y0, x + sw / 2, y0 + L_), paint(self.stream_rgb, 0.9 * a))
                ph = (t * 600) % 120
                for k in range(-1, 12):
                    yy = y0 + ph + k * 120
                    if y0 < yy < y0 + L_:
                        c.drawLine(x - sw * 0.2, yy, x - sw * 0.2, min(y0 + L_, yy + 40), paint((255, 255, 255), 0.35 * a, stroke=sw * 0.18))
        # the spout
        Rs = skia.Rect.MakeXYWH(x - s * 0.17, y + s * 0.35, s * 0.34, s * 0.5)
        c.drawRect(Rs, _brass_grad(Rs.left(), 0, Rs.right(), 0, BRASS, a))
        c.drawRect(skia.Rect.MakeXYWH(x - s * 0.24, y + s * 0.74, s * 0.48, s * 0.12), _brass_grad(x - s * 0.24, 0, x + s * 0.24, 0, BRASS, a))
        # the cast body and its bonnet
        B = skia.Rect.MakeXYWH(x - s / 2, y - s * 0.4, s, s * 0.8)
        c.drawRoundRect(B.makeOffset(s * 0.06, s * 0.1), s * 0.16, s * 0.16, paint((0, 0, 0), 0.35 * a, blur=s * 0.06))
        c.drawRoundRect(B, s * 0.16, s * 0.16, _brass_grad(B.left(), B.top(), B.right(), B.top() + s * 0.2, BRASS, a))
        c.drawRoundRect(B, s * 0.16, s * 0.16, paint(BRASS_DK, 0.75 * a, stroke=max(2.0, s * 0.02)))
        for (bx, by) in ((B.left() + s * 0.12, B.top() + s * 0.12), (B.right() - s * 0.12, B.top() + s * 0.12),
                         (B.left() + s * 0.12, B.bottom() - s * 0.12), (B.right() - s * 0.12, B.bottom() - s * 0.12)):
            draw_bolt(c, bx, by, s * 0.045, a, False, (170, 140, 80))
        # the lever on its pivot (closed: across the pipe; open: turned along it)
        op = clamp(_val(self.open_, t))
        aim = self.aim_t is not None and t >= self.aim_t
        hv = ramp(t, self.aim_t, 0.25) if aim else 0.0
        hcol = _mix(IRON, VERM, hv)
        ang = math.radians(-8 - 70 * op)
        Lh = s * 1.45
        ex, ey = x + math.cos(ang) * Lh, y + math.sin(ang) * Lh
        c.drawLine(x + s * 0.03, y + s * 0.06, ex + s * 0.03, ey + s * 0.06, paint((0, 0, 0), 0.3 * a, stroke=s * 0.13, blur=s * 0.03))
        q = paint(hcol, a, stroke=s * 0.13); q.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x, y, ex, ey, q)
        c.drawLine(x, y - s * 0.03, ex, ey - s * 0.03, paint(_mix(hcol, (255, 255, 255), 0.3), 0.5 * a, stroke=s * 0.03))
        c.drawCircle(ex, ey, s * 0.11, paint(_shade(hcol, 0.85), a))
        c.drawCircle(x, y, s * 0.13, paint(_shade(hcol, 0.7), a))
        c.drawCircle(x, y, s * 0.06, paint(BRASS_HI, 0.8 * a))
        # the engraved plate, hung from the body on two short chains
        if self.plate:
            R = self.plate_rect()
            for xx in (R.left() + R.width() * 0.2, R.right() - R.width() * 0.2):
                c.drawLine(xx, B.bottom() - s * 0.05, xx, R.top() + 20, paint(BRASS_DK, 0.8 * a, stroke=6, ))
            c.drawRoundRect(R.makeOffset(16, 24), 18, 18, paint((0, 0, 0), 0.3 * a, blur=16))
            c.drawRoundRect(R, 18, 18, _brass_grad(R.left(), R.top(), R.left(), R.bottom(), (210, 176, 98), a))
            c.drawRoundRect(R.makeInset(16, 16), 10, 10, paint(BRASS_DK, 0.6 * a, stroke=4))
            for (bx, by) in ((R.left() + 34, R.top() + 34), (R.right() - 34, R.top() + 34), (R.left() + 34, R.bottom() - 34),
                             (R.right() - 34, R.bottom() - 34)):
                draw_bolt(c, bx, by, 12, a, False, (170, 140, 80))
            lit = ramp(t, self.plate_t, 0.4) if self.plate_t is not None else 1.0
            trgb = _mix((150, 122, 66), (36, 24, 8), lit)
            yy = R.top() + 35
            for (txt, sz) in self.plate:
                yy += sz * 1.35
                rgb = VERM_DEEP if txt.startswith("!") else trgb
                tt = txt[1:] if txt.startswith("!") else txt
                draw_text(c, res, tt, x + 2, yy - sz * 0.35 + 3, sz, "cond", (255, 240, 200), 0.35 * a, 0.06, "center")
                draw_text(c, res, tt, x, yy - sz * 0.35, sz, "cond", rgb, a, 0.06, "center")


class Pump(Item):
    """The household's PUMP: it draws the month's payment out of the debt tanks through the manifold. A brass pump body
    (a tall cylinder with bands, an inlet on the left at `inlet_y`) under a big DIAL read in $ A MONTH (0 .. vmax, a
    number every `step`). Two needles: dark = the minimums due (mins(t): $), VERMILION = what the pump pays (pays(t),
    None = hidden); from lock_t a vermilion LOCK PIN goes through the bezel at the paid value and a small padlock plate
    hangs from it. (x, y) = the dial's centre; r = its radius.
    Pump(x, y, r, t_in, mins, pays=None, lock_t=None, vmax=1200, step=200, inlet_y=None)"""
    z = 26

    def __init__(self, x, y, r, t_in, mins, pays=None, lock_t=None, vmax=1200.0, step=200, inlet_y=None, t_out=None, z=None,
                 sfx=True, label="$ A MONTH", num_size=None, body=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.mins, self.pays, self.lock_t = x, y, r, mins, pays, lock_t
        self.vmax, self.step, self.label, self.body = vmax, step, label, body
        self.inlet_y = inlet_y if inlet_y is not None else y + r * 2.0
        self.num_size = num_size or r * 0.19

    def ang(self, v):
        return math.radians(135 + 270 * clamp(v / self.vmax))

    def pt(self, v, rr):
        a_ = self.ang(v)
        return self.x + math.cos(a_) * rr, self.y + math.sin(a_) * rr

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r * 1.6, self.y - self.r * 1.5, self.x + self.r * 1.6, self.inlet_y + self.r * 1.2)

    def cues(self):
        return [("click", self.lock_t, 0.6, {}), ("stamp", self.lock_t + 0.05, 0.25, {})] if (self.sfx and self.lock_t) else []

    def texts_for_check(self, res):
        out = []
        for v in range(0, int(self.vmax) + 1, self.step):
            px, py = self.pt(v, self.r * 0.6)
            out.append((f"{v:,}", self.num_size, "cond", (px, py + self.num_size * 0.35)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        if self.body:
            # the pump body: a tall brass cylinder under the dial, banded, on a cast foot; the inlet on its left
            bw = r * 0.9
            top, bot = y + r * 0.6, self.inlet_y + r * 0.55
            Rb = skia.Rect.MakeLTRB(x - bw / 2, top, x + bw / 2, bot)
            c.drawRect(Rb.makeOffset(r * 0.06, r * 0.1), paint((0, 0, 0), 0.3 * a, blur=r * 0.08))
            c.drawRect(Rb, _brass_grad(Rb.left(), 0, Rb.right(), 0, BRASS, a))
            for yy in (top + r * 0.25, (top + bot) / 2, bot - r * 0.25):
                Rr = skia.Rect.MakeXYWH(x - bw * 0.58, yy - r * 0.06, bw * 1.16, r * 0.12)
                c.drawRect(Rr, _brass_grad(Rr.left(), 0, Rr.right(), 0, BRASS_DK, a))
            Rf = skia.Rect.MakeXYWH(x - bw * 0.85, bot - r * 0.05, bw * 1.7, r * 0.2)
            c.drawRoundRect(Rf, r * 0.05, r * 0.05, paint(IRON, a))
            # the inlet flange (the manifold arrives here)
            Ri = skia.Rect.MakeXYWH(x - bw / 2 - r * 0.18, self.inlet_y - r * 0.2, r * 0.18, r * 0.4)
            c.drawRect(Ri, _brass_grad(0, Ri.top(), 0, Ri.bottom(), BRASS, a))
            # a turning flywheel on its right
            draw_wheel(c, x + bw / 2 + r * 0.05, (top + bot) / 2 + r * 0.1, r * 0.42, a, IRON, t * 140.0)
        _dial_face(c, x, y, r, a)
        n_minor = int(self.vmax / (self.step / 4))
        for k in range(n_minor + 1):
            v = k * self.step / 4
            ang = self.ang(v)
            major = k % 4 == 0
            r0 = r * (0.74 if major else 0.82)
            c.drawLine(x + math.cos(ang) * r0, y + math.sin(ang) * r0, x + math.cos(ang) * r * 0.9, y + math.sin(ang) * r * 0.9,
                       paint(INK, 0.85 * a, stroke=max(1.5, r * (0.02 if major else 0.01))))
        for v in range(0, int(self.vmax) + 1, self.step):
            px, py = self.pt(v, r * 0.6)
            draw_text(c, res, f"{v:,}", px, py + self.num_size * 0.35, self.num_size, "cond", INK, 0.9 * a, 0.02, "center")
        if self.label:
            draw_text(c, res, self.label, x, y + r * 0.52, r * 0.17, "cond", MUTE, 0.9 * a, 0.08, "center")
        pv = _val(self.pays, t) if self.pays is not None else None
        # the lock pin at the paid value (through the bezel)
        if self.lock_t is not None and pv is not None:
            u = ramp(t, self.lock_t, 0.25)
            if u > 0:
                ang = self.ang(pv)
                rr = r * (1.25 - 0.2 * ease_out_cubic(u))
                px, py = x + math.cos(ang) * rr, y + math.sin(ang) * rr
                q = paint(VERM, a * min(1, u * 2), stroke=r * 0.07); q.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawLine(px, py, px + math.cos(ang) * r * 0.25, py + math.sin(ang) * r * 0.25, q)
                c.drawCircle(px + math.cos(ang) * r * 0.27, py + math.sin(ang) * r * 0.27, r * 0.075, paint(VERM, a * min(1, u * 2)))
                c.drawCircle(px + math.cos(ang) * r * 0.27, py + math.sin(ang) * r * 0.27, r * 0.03, paint(VERM_HI, a * min(1, u * 2)))
                fl = (1 - ramp(t, self.lock_t, 0.6)) ** 2
                if fl > 0:
                    c.drawCircle(x, y, r * (1.12 + 0.2 * (1 - fl)), paint(VERM, 0.6 * fl * a, stroke=r * 0.04))
        mv = _val(self.mins, t)
        if mv is not None:
            _needle(c, x, y, self.ang(mv), r, a, (24, 26, 30))
        if pv is not None:
            _needle(c, x, y, self.ang(pv), r * 1.04, a, VERM, max(4.0, r * 0.05))
        c.drawCircle(x, y, r * 0.075, _brass_grad(x - r * 0.07, y - r * 0.07, x + r * 0.07, y + r * 0.07, BRASS, a))
        _dial_glass(c, x, y, r, a)


class FlowPipe(Item):
    """A glass pipe along a polyline (pts) with liquid in it whose WIDTH is money: width(t) world px (a number or a
    function; flows compared share one px-per-$ scale), coloured rgb (grey = minimums, VERMILION = the aimed extra),
    with light streaks moving along it (the direction of the points) and a fill front that runs from the first point to
    the last from fill_t over dur. glass = the glass's outer width (keep it >= the widest liquid + 24).
    FlowPipe(pts, width, t_in, rgb, fill_t, dur=0.5, glass=None, speed=420)"""
    z = 19

    def __init__(self, pts, width, t_in, rgb=None, fill_t=None, dur=0.5, glass=None, speed=420.0, t_out=None, z=None, sfx=True,
                 rgb_fn=None, radius=60.0, round_ends=True):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.width, self.rgb, self.rgb_fn = list(pts), width, rgb or (150, 156, 162), rgb_fn
        self.round_ends = round_ends                    # False: square-cut glass ends (short stubs into a header)
        self.fill_t = t_in if fill_t is None else fill_t
        self.dur, self.speed = dur, speed
        w0 = width if not callable(width) else 60.0
        self.glass = glass or (w0 + 30)
        self.path = skia.Path()
        self.path.moveTo(*self.pts[0])
        for p in self.pts[1:]:
            self.path.lineTo(*p)
        self.radius = radius

    def bounds(self, res):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]
        g = self.glass
        return skia.Rect.MakeLTRB(min(xs) - g - 100, min(ys) - g - 100, max(xs) + g + 100, max(ys) + g + 100)

    def cues(self):
        return [("slide", self.fill_t, 0.25, {})] if self.sfx else []

    def _stroke(self, rgb, a, w, u=1.0, dash=None, cap=True):
        p = paint(rgb, a, stroke=w)
        p.setStrokeJoin(skia.Paint.kRound_Join)
        if cap:
            p.setStrokeCap(skia.Paint.kRound_Cap)
        eff = skia.CornerPathEffect.Make(self.radius)
        if dash:
            eff = skia.PathEffect.MakeCompose(skia.DashPathEffect.Make(list(dash[0]), dash[1]), eff)
        p.setPathEffect(eff)
        return p

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        g = self.glass
        c.save(); c.translate(g * 0.1, g * 0.16)
        re = self.round_ends
        c.drawPath(self.path, self._stroke((0, 0, 0), 0.18 * a, g, cap=re))
        c.restore()
        c.drawPath(self.path, self._stroke(GLASS_EDGE, 0.9 * a, g, cap=re))
        c.drawPath(self.path, self._stroke(GLASS, 0.85 * a, g - 8, cap=re))
        u = ease_in_out(ramp(t, self.fill_t, self.dur))
        w = max(0.0, _val(self.width, t))
        if u > 0 and w > 0.5:
            rgb = self.rgb_fn(t) if self.rgb_fn else self.rgb
            part = partial_path(self.path, u) if u < 1 else self.path
            c.drawPath(part, self._stroke(rgb, a, w, cap=re))
            if w > 10:
                c.drawPath(part, self._stroke(_mix(rgb, (255, 255, 255), 0.35), 0.5 * a, max(2.0, w * 0.18), cap=False,
                                              dash=((70, 150), -(t * self.speed) % 220)))
        c.drawPath(self.path, self._stroke((255, 255, 255), 0.35 * a, max(2.0, g * 0.08), cap=False))


class Fitting(Item):
    """A brass pipe fitting (a T or a cross, a coupling) drawn as a squat brass block at (x, y), w x h.
    Fitting(x, y, w, h, t_in)"""
    z = 21

    def __init__(self, x, y, w, h, t_in, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h = x, y, w, h

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRoundRect(R.makeOffset(10, 16), 14, 14, paint((0, 0, 0), 0.3 * a, blur=12))
        c.drawRoundRect(R, 14, 14, _brass_grad(R.left(), R.top(), R.right(), R.top() + min(self.w, self.h), BRASS, a))
        c.drawRoundRect(R, 14, 14, paint(BRASS_DK, 0.7 * a, stroke=4))
        for (bx, by) in ((R.left() + 22, R.top() + 22), (R.right() - 22, R.top() + 22), (R.left() + 22, R.bottom() - 22),
                         (R.right() - 22, R.bottom() - 22)):
            if self.w > 80 and self.h > 80:
                draw_bolt(c, bx, by, 9, a, False, (170, 140, 80))


class Badge(Item):
    """A round enamel tag stuck on a tank's glass: the order a method pays the debts in (1 .. 4). Laid out pale from
    t_in, lit at lit_t (cream with navy type; VERMILION with white type when hot=True).
    Badge(x, y, r, t_in, lit_t, text, hot=False)"""
    z = 27

    def __init__(self, x, y, r, t_in, lit_t, text, hot=False, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.lit_t, self.text, self.hot = x, y, r, lit_t, text, hot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 2, self.y - self.r * 2, self.r * 4, self.r * 4)

    def cues(self):
        return [("pop", self.lit_t, 0.25, {})] if self.sfx else []

    def texts_for_check(self, res):
        return [(self.text, self.r * 1.15, "cond", (self.x, self.y + self.r * 0.4))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.25)
        s = 1.0 + 0.25 * math.sin(math.pi * clamp((t - self.lit_t) / 0.3)) if 0 < t - self.lit_t < 0.3 else 1.0
        r = self.r * s
        c.drawCircle(self.x + r * 0.08, self.y + r * 0.12, r, paint((0, 0, 0), 0.3 * a, blur=r * 0.15))
        if self.hot:
            bg, fg = _mix((236, 214, 204), VERM, v), _mix((250, 236, 228), (255, 255, 255), v)
        else:
            bg, fg = _mix((232, 228, 214), (246, 242, 230), v), _mix((176, 172, 160), NAVY, v)
        c.drawCircle(self.x, self.y, r, paint(bg, a))
        c.drawCircle(self.x, self.y, r * 0.86, paint(NAVY if not self.hot else (255, 255, 255), (0.25 + 0.5 * v) * a, stroke=max(2.0, r * 0.06)))
        draw_text(c, res, self.text, self.x, self.y + r * 0.4, r * 1.15, "cond", fg, a, 0.0, "center")


class MonthCells(Item):
    """Small multiples of a run, month by month: cell i (months[i]) holds four little glass columns (the four debts'
    balances after that month, on ONE scale: `full` px for $10,000), its month number under it. Cells appear one by one
    from t_sweep (dt apart). A column that is empty gets a vermilion tick over it (a debt crossed off).
    MonthCells(cells=[(x, y, month, t_show)], sim, t_in, w=240, h=260, full=220, hot=())"""
    z = 24

    def __init__(self, cells, sim, t_in, bal_fn, w=240.0, h=280.0, full=230.0, num_size=84, t_out=None, z=None, sfx=True,
                 hot=(), names=None, sliver=6.0):
        super().__init__(t_in, t_out, z, sfx)
        self.names = names or {}                                   # {month: label} instead of the month number
        self.sliver = sliver                                       # a debt not yet paid off never shows less ink than this
        self.cells, self.sim, self.bal_fn, self.w, self.h, self.full, self.num_size = list(cells), sim, bal_fn, w, h, full, num_size
        self.hot = set(hot)                                        # months whose number is vermilion

    def bounds(self, res):
        xs = [c_[0] for c_ in self.cells]; ys = [c_[1] for c_ in self.cells]
        return skia.Rect.MakeLTRB(min(xs) - self.w, min(ys) - self.h, max(xs) + self.w, max(ys) + self.h + 200)

    def cues(self):
        return [("tick", c_[3], 0.12, {}) for c_ in self.cells] if self.sfx else []

    def texts_for_check(self, res):
        return [(self.names.get(m, str(m)), self.num_size, "cond", (x, y + self.h / 2 + self.num_size * 1.05))
                for (x, y, m, ts) in self.cells]

    def draw(self, c, res, t):
        a0 = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a0 <= 0:
            return
        w, h = self.w, self.h
        for (x, y, m, ts) in self.cells:
            v = ramp(t, ts, 0.2)
            R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
            # the cell: a small cream window in a thin brass frame (laid out pale; it fills at ts)
            c.drawRoundRect(R.makeOffset(8, 12), 14, 14, paint((0, 0, 0), 0.18 * a0, blur=10))
            c.drawRoundRect(R, 14, 14, paint((246, 242, 230), a0))
            c.drawRoundRect(R, 14, 14, paint(_mix((214, 200, 160), BRASS_DK, v), a0, stroke=6))
            cw = (w - 52) / 4
            base = y + h / 2 - 22
            for k in range(4):
                cx = x - w / 2 + 16 + cw / 2 + k * (cw + 6.7)
                G = skia.Rect.MakeLTRB(cx - cw / 2, base - self.full, cx + cw / 2, base)
                c.drawRect(G, paint(GLASS, 0.6 * a0))
                b = self.bal_fn(self.sim, k, m)
                if v > 0 and b > 0:
                    hh = max(self.sliver, self.full * b / 10_000)
                    g = skia.GradientShader.MakeLinear([skia.Point(G.left(), 0), skia.Point(G.right(), 0)],
                                                       [color(_mix(DEBT, DEBT_HI, 0.5), a0 * v), color(DEBT, a0 * v),
                                                        color(_shade(DEBT, 0.65), a0 * v)], [0.0, 0.45, 1.0])
                    gp = skia.Paint(AntiAlias=True); gp.setShader(g)
                    c.drawRect(skia.Rect.MakeLTRB(G.left(), base - hh, G.right(), base), gp)
                c.drawRect(G, paint(GLASS_EDGE, 0.8 * a0, stroke=3))
                if v > 0 and b <= 0:
                    s = cw * 1.3
                    p = skia.Path(); p.moveTo(cx - s * 0.42, base - self.full * 0.5); p.lineTo(cx - s * 0.1, base - self.full * 0.5 + s * 0.32)
                    p.lineTo(cx + s * 0.5, base - self.full * 0.5 - s * 0.4)
                    q = paint(VERM, a0 * v, stroke=s * 0.16); q.setStrokeCap(skia.Paint.kRound_Cap); q.setStrokeJoin(skia.Paint.kRound_Join)
                    c.drawPath(p, q)
            rgb = _mix((190, 186, 172), VERM_DEEP if m in self.hot else INK, v)
            draw_text(c, res, self.names.get(m, str(m)), x, y + h / 2 + self.num_size * 1.05, self.num_size, "cond", rgb, a0, 0.02,
                      "center")


# ====================================================================== stage 3 (chapters IV-V, 25 Dec 2026)

def _house(c, x, y, s, rgb, a):
    """a small house silhouette (a roof and a body with a door) centred on (x, y), s = its width"""
    p = skia.Path()
    p.moveTo(x - s * 0.5, y - s * 0.02); p.lineTo(x, y - s * 0.5); p.lineTo(x + s * 0.5, y - s * 0.02); p.close()
    c.drawPath(p, paint(rgb, a))
    c.drawRect(skia.Rect.MakeLTRB(x - s * 0.36, y - s * 0.06, x + s * 0.36, y + s * 0.42), paint(rgb, a))
    c.drawRect(skia.Rect.MakeLTRB(x + s * 0.16, y - s * 0.40, x + s * 0.27, y - s * 0.18), paint(rgb, a))     # chimney
    c.drawRect(skia.Rect.MakeLTRB(x - s * 0.08, y + s * 0.14, x + s * 0.08, y + s * 0.42), paint((255, 255, 255), 0.85 * a))


class Excerpt(Item):
    """A typed research excerpt behind glass: a cream index card with typewriter (mono) lines in a thin brass frame with
    four bolts, a faint glint over the glass, an engraved brass label plate on the frame's top edge (`label`), and a
    VERMILION highlighter that sweeps the given spans at their times: hl = [(t, [(line, c0, c1), ...]), ...] (character
    spans; one stroke after another over 0.45 s each). (x, y) = the card's TOP centre; w = its width.
    Excerpt(x, y, w, lines, t_in, hl=(), size=88, label=None, lead=1.62)"""
    z = 24

    def __init__(self, x, y, w, lines, t_in, hl=(), size=88, label=None, lead=1.62, pad=110, t_out=None, z=None, sfx=True,
                 label_size=76):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.lines, self.hl, self.size = x, y, w, list(lines), list(hl), size
        self.label, self.lead, self.pad, self.label_size = label, lead, pad, label_size

    def height(self):
        return self.pad * 2 + self.size * self.lead * len(self.lines) + self.size * 0.2

    def line_y(self, i):
        return self.y + self.pad + self.size * (0.95 + self.lead * i)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - 300, self.w + 600, self.height() + 600)

    def cues(self):
        return [("marker", t_, 0.6, {}) for (t_, _) in self.hl] if self.sfx else []

    def texts_for_check(self, res):
        x0 = self.x - self.w / 2 + self.pad
        out = []
        for i, s_ in enumerate(self.lines):
            w = text_width(res, s_, self.size, "mono", 0.0)
            out.append((s_, self.size, "mono", (x0 + w / 2, self.line_y(i))))
        if self.label:
            out.append((self.label, self.label_size, "cond", (self.x, self.y + self.label_size * 0.36)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        h = self.height()
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y, self.w, h)
        F_ = R.makeOutset(46, 46)
        c.drawRoundRect(F_.makeOffset(26, 40), 24, 24, paint((0, 0, 0), 0.4 * a, blur=28))
        c.drawRoundRect(F_, 24, 24, _brass_grad(F_.left(), F_.top(), F_.left() + 500, F_.top() + 500, BRASS, a))
        c.drawRoundRect(F_.makeInset(14, 14), 14, 14, paint(BRASS_DK, 0.75 * a, stroke=5))
        for (bx, by) in ((F_.left() + 24, F_.top() + 24), (F_.right() - 24, F_.top() + 24), (F_.left() + 24, F_.bottom() - 24),
                         (F_.right() - 24, F_.bottom() - 24)):
            draw_bolt(c, bx, by, 12, a, True, (180, 156, 96))
        c.drawRect(R, paint(PAPER, a))
        # a faint ruled card: a vermilion margin line, pale rules under the lines
        x0 = R.left() + self.pad
        c.drawLine(x0 - 40, R.top() + 20, x0 - 40, R.bottom() - 20, paint(VERM_HI, 0.45 * a, stroke=4))
        for i in range(len(self.lines)):
            yy = self.line_y(i) + self.size * 0.32
            c.drawLine(R.left() + 30, yy, R.right() - 30, yy, paint(GRID, 0.45 * a, stroke=2.5))
        # the highlighter (under the type: multiply, so the type stays dark)
        cw = text_width(res, "M", self.size, "mono", 0.0)
        for (t_, spans) in self.hl:
            for j, (li, c0, c1) in enumerate(spans):
                u = ease_out_cubic(ramp(t, t_ + 0.32 * j, 0.45))
                if u <= 0:
                    continue
                yb = self.line_y(li)
                xa, xb = x0 + c0 * cw - 12, x0 + c1 * cw + 12
                hp = paint(VERM, 0.34 * a); hp.setBlendMode(skia.BlendMode.kMultiply)
                c.drawRoundRect(skia.Rect.MakeLTRB(xa, yb - self.size * 0.86, xa + (xb - xa) * u, yb + self.size * 0.28), 10, 10, hp)
        for i, s_ in enumerate(self.lines):
            draw_text(c, res, s_, x0, self.line_y(i), self.size, "mono", PAPER_INK, a, 0.0, "left")
        # the glass
        g = skia.GradientShader.MakeLinear([skia.Point(R.left(), R.top()), skia.Point(R.right(), R.bottom())],
                                           [color((255, 255, 255), 0.0), color((255, 255, 255), 0.14 * a),
                                            color((255, 255, 255), 0.0), color((255, 255, 255), 0.0)], [0.0, 0.28, 0.4, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRect(R, gp)
        # the engraved label plate on the frame's top edge
        if self.label:
            lw = text_width(res, self.label, self.label_size, "cond", 0.06) + 120
            L_ = skia.Rect.MakeXYWH(self.x - lw / 2, self.y - self.label_size * 0.75, lw, self.label_size * 1.5)
            c.drawRoundRect(L_.makeOffset(10, 16), 14, 14, paint((0, 0, 0), 0.3 * a, blur=10))
            c.drawRoundRect(L_, 14, 14, _brass_grad(L_.left(), L_.top(), L_.left(), L_.bottom(), (214, 180, 104), a))
            c.drawRoundRect(L_, 14, 14, paint(BRASS_DK, 0.7 * a, stroke=4))
            draw_text(c, res, self.label, self.x, self.y + self.label_size * 0.36, self.label_size, "cond", (40, 28, 10), a, 0.06,
                      "center")


class TwoWayValve(Item):
    """A brass THREE-WAY valve seen face-on: a round cast body with three flanged ports (left, right, down) and a big
    lever on top that points at the outlet the flow is sent to: lever(t) -> degrees (180 = left, 0 = right, 90 = down;
    None or a number). The lever is VERMILION (the plan's choice). clicks = times it snaps over (sound).
    (x, y) = the body's centre; s = its diameter.  TwoWayValve(x, y, s, t_in, lever, clicks=())"""
    z = 26

    def __init__(self, x, y, s, t_in, lever, clicks=(), t_out=None, z=None, sfx=True, ports=("left", "right", "down")):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.lever, self.clicks, self.ports = x, y, s, lever, list(clicks), ports

    def bounds(self, res):
        s = self.s
        return skia.Rect.MakeXYWH(self.x - s * 1.6, self.y - s * 1.6, s * 3.2, s * 3.2)

    def cues(self):
        return [("click", t_, 0.5, {}) for t_ in self.clicks] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, s = self.x, self.y, self.s
        r = s / 2
        dirs = {"left": (-1, 0), "right": (1, 0), "down": (0, 1), "up": (0, -1)}
        # the ports (stubs with flanges), under the body
        for pname in self.ports:
            dx, dy = dirs[pname]
            d = s * 0.42
            ex, ey = x + dx * s * 0.95, y + dy * s * 0.95
            if dx:
                c.drawRect(skia.Rect.MakeLTRB(min(x, ex), y - d / 2, max(x, ex), y + d / 2), _brass_grad(0, y - d / 2, 0, y + d / 2, BRASS, a))
                Rf = skia.Rect.MakeXYWH(ex - s * 0.07, y - d * 0.78, s * 0.14, d * 1.56)
            else:
                c.drawRect(skia.Rect.MakeLTRB(x - d / 2, min(y, ey), x + d / 2, max(y, ey)), _brass_grad(x - d / 2, 0, x + d / 2, 0, BRASS, a))
                Rf = skia.Rect.MakeXYWH(x - d * 0.78, ey - s * 0.07, d * 1.56, s * 0.14)
            c.drawRoundRect(Rf, s * 0.03, s * 0.03, _brass_grad(Rf.left(), Rf.top(), Rf.right(), Rf.bottom(), BRASS_DK, a))
        # the body
        c.drawCircle(x + r * 0.08, y + r * 0.12, r * 1.02, paint((0, 0, 0), 0.38 * a, blur=r * 0.1))
        c.drawCircle(x, y, r, _brass_grad(x - r, y - r, x + r, y + r, BRASS, a))
        c.drawCircle(x, y, r, paint(BRASS_DK, 0.8 * a, stroke=max(2.0, s * 0.02)))
        c.drawCircle(x, y, r * 0.78, paint(_shade(BRASS, 0.82), a))
        c.drawCircle(x, y, r * 0.78, paint(BRASS_DK, 0.5 * a, stroke=max(2.0, s * 0.012)))
        for k in range(6):
            ang = math.radians(30 + 60 * k)
            draw_bolt(c, x + math.cos(ang) * r * 0.89, y + math.sin(ang) * r * 0.89, s * 0.03, a, False, (170, 140, 80))
        # the lever (vermilion), pointing at the open outlet
        lv = _val(self.lever, t)
        if lv is not None:
            ang = math.radians(lv)
            Lh = s * 0.95
            ex, ey = x + math.cos(ang) * Lh, y + math.sin(ang) * Lh
            c.drawLine(x + s * 0.03, y + s * 0.05, ex + s * 0.03, ey + s * 0.05, paint((0, 0, 0), 0.3 * a, stroke=s * 0.13, blur=s * 0.03))
            q = paint(VERM, a, stroke=s * 0.13); q.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawLine(x - math.cos(ang) * s * 0.25, y - math.sin(ang) * s * 0.25, ex, ey, q)
            c.drawLine(x, y - s * 0.03, ex, ey - s * 0.03, paint(VERM_HI, 0.55 * a, stroke=s * 0.03))
            c.drawCircle(ex, ey, s * 0.11, paint(VERM_DK, a))
            c.drawCircle(ex, ey, s * 0.06, paint(VERM_HI, 0.7 * a))
        c.drawCircle(x, y, s * 0.13, paint(_shade(VERM, 0.7), a))
        c.drawCircle(x, y, s * 0.06, paint(BRASS_HI, 0.85 * a))


class FinishFlag(Item):
    """A FINISH flag on a brass pole standing on a pipe: the chequered flag (vermilion and cream) runs up the pole and
    unfurls at t_up, then flutters gently. (x, y) = the pole's foot; h = the pole's height.
    FinishFlag(x, y, h, t_in, t_up)"""
    z = 30

    def __init__(self, x, y, h, t_in, t_up, t_out=None, z=None, sfx=True, fw=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.h, self.t_up = x, y, h, t_up
        self.fw = fw or h * 0.62

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - self.h - 200, self.fw + 500, self.h + 400)

    def cues(self):
        return [("pop", self.t_up, 0.5, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, h = self.x, self.y, self.h
        pw = max(10.0, h * 0.035)
        c.drawRect(skia.Rect.MakeLTRB(x - pw / 2 + 10, y - h + 14, x + pw / 2 + 10, y + 14), paint((0, 0, 0), 0.25 * a, blur=10))
        c.drawRect(skia.Rect.MakeLTRB(x - pw / 2, y - h, x + pw / 2, y), _brass_grad(x - pw / 2, 0, x + pw / 2, 0, BRASS, a))
        c.drawCircle(x, y - h - pw * 0.6, pw * 1.1, _brass_grad(x - pw, y - h - pw * 2, x + pw, y - h, BRASS, a))
        Rb = skia.Rect.MakeXYWH(x - pw * 2.2, y - pw * 0.8, pw * 4.4, pw * 1.2)
        c.drawRoundRect(Rb, pw * 0.3, pw * 0.3, _brass_grad(Rb.left(), Rb.top(), Rb.left(), Rb.bottom(), BRASS_DK, a))
        u = ease_out_cubic(ramp(t, self.t_up, 0.45))
        if u <= 0:
            return
        fw, fh = self.fw * (0.25 + 0.75 * u), self.fw * 0.66
        top = y - h + pw * 0.6 + (1 - u) * h * 0.45
        nx, ny = 6, 4
        for i in range(nx):
            for j in range(ny):
                def P(ii, jj):
                    xx = x + pw / 2 + fw * ii / nx
                    yy = top + fh * jj / ny + math.sin(t * 5.0 - ii * 0.9) * fh * 0.05 * (ii / nx)
                    return xx, yy
                p = skia.Path()
                p.moveTo(*P(i, j)); p.lineTo(*P(i + 1, j)); p.lineTo(*P(i + 1, j + 1)); p.lineTo(*P(i, j + 1)); p.close()
                c.drawPath(p, paint(VERM if (i + j) % 2 == 0 else (250, 244, 232), a))
        # a thin outline round the flag
        p = skia.Path()
        pts = [(x + pw / 2 + fw * ii / nx, top + math.sin(t * 5.0 - ii * 0.9) * fh * 0.05 * (ii / nx)) for ii in range(nx + 1)]
        pts += [(x + pw / 2 + fw * ii / nx, top + fh + math.sin(t * 5.0 - ii * 0.9) * fh * 0.05 * (ii / nx)) for ii in range(nx, -1, -1)]
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        p.close()
        c.drawPath(p, paint(VERM_DK, 0.7 * a, stroke=4))


class CardBlank(Item):
    """A GENERIC payment card (no name, no logo, no number): navy (or cream) enamel, a brass chip, four groups of grey
    dots where a number would be, a small label (e.g. OLD CARD) in the corner. (x, y) = centre; w = width (h = 0.63 w).
    CardBlank(x, y, w, t_in, label='', rgb=NAVY, rot=0.0)"""
    z = 26

    def __init__(self, x, y, w, t_in, label="", rgb=None, rot=0.0, t_out=None, z=None, sfx=False, label_size=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.label, self.rgb, self.rot = x, y, w, label, rgb or NAVY, rot
        self.label_size = label_size or w * 0.11

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.w, self.w * 2, self.w * 2)

    def texts_for_check(self, res):
        if not self.label:
            return []
        h = self.w * 0.63
        w = text_width(res, self.label, self.label_size, "cond", 0.06)
        return [(self.label, self.label_size, "cond", (self.x - self.w / 2 + self.w * 0.08 + w / 2, self.y + h / 2 - h * 0.12))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        w, h = self.w, self.w * 0.63
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        rad = w * 0.06
        c.drawRoundRect(R.makeOffset(w * 0.025, w * 0.04), rad, rad, paint((0, 0, 0), 0.35 * a, blur=w * 0.03))
        g = skia.GradientShader.MakeLinear([skia.Point(R.left(), R.top()), skia.Point(R.right(), R.bottom())],
                                           [color(_mix(self.rgb, (255, 255, 255), 0.18), a), color(self.rgb, a),
                                            color(_shade(self.rgb, 0.72), a)], [0.0, 0.5, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRoundRect(R, rad, rad, gp)
        dark = sum(self.rgb) < 360
        ink = (236, 232, 220) if dark else INK
        Ch = skia.Rect.MakeXYWH(-w / 2 + w * 0.09, -h / 2 + h * 0.30, w * 0.15, h * 0.22)
        c.drawRoundRect(Ch, w * 0.02, w * 0.02, _brass_grad(Ch.left(), Ch.top(), Ch.right(), Ch.bottom(), (220, 186, 104), a))
        for k in (1, 2):
            c.drawLine(Ch.left(), Ch.top() + Ch.height() * k / 3, Ch.right(), Ch.top() + Ch.height() * k / 3,
                       paint(BRASS_DK, 0.6 * a, stroke=max(1.5, w * 0.004)))
        c.drawLine(Ch.centerX(), Ch.top(), Ch.centerX(), Ch.bottom(), paint(BRASS_DK, 0.6 * a, stroke=max(1.5, w * 0.004)))
        for gi in range(4):
            for di in range(4):
                c.drawCircle(-w / 2 + w * 0.10 + gi * w * 0.205 + di * w * 0.038, h * 0.10, w * 0.012, paint(ink, 0.55 * a))
        if self.label:
            draw_text(c, res, self.label, -w / 2 + w * 0.08, h / 2 - h * 0.12, self.label_size, "cond", ink, 0.95 * a, 0.06, "left")
        c.drawLine(-w / 2 + w * 0.06, -h / 2 + h * 0.08, w / 2 - w * 0.2, -h / 2 + h * 0.08,
                   paint((255, 255, 255), 0.18 * a, stroke=max(2.0, w * 0.01)))
        c.restore()


class OfferLetter(Item):
    """An EXAMPLE offer letter in a brass clip (a RECREATION: no lender, no name, no logo): white paper held at its top by
    a brass bulldog clip, grey bars where a letterhead and greeting would be, grey rows of body copy, then the offer's
    TERMS typed big (terms = [(text, lit_t)]: pale until lit, then ink with a vermilion highlighter), then more grey rows.
    (x, y) = the paper's top centre. OfferLetter(x, y, w, h, t_in, terms, size=104, rot=-1.0)"""
    z = 24

    def __init__(self, x, y, w, h, t_in, terms, size=104, rot=-1.0, t_out=None, z=None, sfx=True, title=None, title_size=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.terms, self.size, self.rot = x, y, w, h, list(terms), size, rot
        self.title = title
        self.title_size = title_size or size * 0.9

    def term_y(self, i):
        return self.y + 470 + (self.title_size * 1.4 if self.title else 0) + i * self.size * 1.5

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - 400, self.w + 600, self.h + 700)

    def cues(self):
        return [("marker", lt, 0.5, {}) for (_, lt) in self.terms] if self.sfx else []

    def texts_for_check(self, res):
        x0 = self.x - self.w / 2 + 130
        out = []
        for i, (s_, _) in enumerate(self.terms):
            w = text_width(res, s_, self.size, "cond", 0.05)
            out.append((s_, self.size, "cond", (x0 + 60 + w / 2, self.term_y(i))))
        if self.title:
            w = text_width(res, self.title, self.title_size, "cond", 0.05)
            out.append((self.title, self.title_size, "cond", (x0 + w / 2, self.y + 470)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y, self.w, self.h)
        c.drawRect(R.makeOffset(24, 38), paint((0, 0, 0), 0.34 * a, blur=26))
        c.drawRect(R, paint(PAPER, a))
        L_, Rr = R.left() + 130, R.right() - 130
        gp = paint((212, 210, 204), a)
        # letterhead and greeting: grey bars only (an example: no lender named)
        c.drawRoundRect(skia.Rect.MakeXYWH(L_, self.y + 150, (Rr - L_) * 0.34, 46), 10, 10, paint((178, 176, 170), a))
        c.drawRoundRect(skia.Rect.MakeXYWH(Rr - (Rr - L_) * 0.24, self.y + 160, (Rr - L_) * 0.24, 26), 8, 8, gp)
        c.drawLine(L_, self.y + 240, Rr, self.y + 240, paint((150, 148, 142), 0.8 * a, stroke=4))
        for j in range(2):
            c.drawRoundRect(skia.Rect.MakeXYWH(L_, self.y + 300 + j * 56, (Rr - L_) * (0.95 if j == 0 else 0.6), 22), 6, 6, gp)
        if self.title:
            draw_text(c, res, self.title, L_, self.y + 470, self.title_size, "cond", PAPER_INK, a, 0.05, "left")
        for i, (s_, lt) in enumerate(self.terms):
            yb = self.term_y(i)
            v = ramp(t, lt, 0.3)
            c.drawCircle(L_ + 18, yb - self.size * 0.33, self.size * 0.11, paint(_mix((200, 198, 190), VERM, v), a))
            if v > 0:
                wl = text_width(res, s_, self.size, "cond", 0.05)
                u = ease_out_cubic(ramp(t, lt, 0.4))
                hp = paint(VERM, 0.30 * a); hp.setBlendMode(skia.BlendMode.kMultiply)
                c.drawRoundRect(skia.Rect.MakeLTRB(L_ + 44, yb - self.size * 0.82, L_ + 44 + (wl + 32) * u, yb + self.size * 0.2), 10, 10, hp)
            draw_text(c, res, s_, L_ + 60, yb, self.size, "cond", _mix((178, 174, 166), PAPER_INK, v), a, 0.05, "left")
        yb = self.term_y(len(self.terms) - 1) + 110
        k = 0
        while yb + 30 < R.bottom() - 70:
            c.drawRoundRect(skia.Rect.MakeXYWH(L_, yb, (Rr - L_) * (0.95 if k % 3 != 2 else 0.5), 22), 6, 6, gp)
            yb += 56; k += 1
        # the brass bulldog clip at the top
        Cw = self.w * 0.30
        Cl = skia.Rect.MakeXYWH(self.x - Cw / 2, self.y - 70, Cw, 150)
        c.drawRoundRect(Cl.makeOffset(12, 18), 22, 22, paint((0, 0, 0), 0.35 * a, blur=12))
        c.drawRoundRect(Cl, 22, 22, _brass_grad(Cl.left(), Cl.top(), Cl.left(), Cl.bottom(), BRASS, a))
        c.drawRoundRect(Cl, 22, 22, paint(BRASS_DK, 0.75 * a, stroke=5))
        c.drawLine(Cl.left() + 30, Cl.top() + 52, Cl.right() - 30, Cl.top() + 52, paint(BRASS_HI, 0.6 * a, stroke=6))
        for xx in (self.x - Cw * 0.22, self.x + Cw * 0.22):
            p = skia.Path(); p.moveTo(xx, Cl.top() + 10); p.quadTo(xx, Cl.top() - 90, xx + (60 if xx > self.x else -60), Cl.top() - 110)
            c.drawPath(p, paint((120, 120, 124), a, stroke=12))
        c.restore()


class PromoTimer(Item):
    """A brass interval TIMER on the tap (how long the 0% lasts): a cream dial 0 .. months (a tick a month, a number every
    5), a VERMILION sector that fills as the months pass and a black hand, both driven by clock(t) (a clock: it shows the
    month at every moment); `label` under the hub. When the hand reaches the end, a vermilion ring flashes once.
    (x, y) = centre; r = radius.  PromoTimer(x, y, r, t_in, clock, months=15, label='0% · MONTHS')"""
    z = 28

    def __init__(self, x, y, r, t_in, clock, months=15, label="0% · MONTHS", t_out=None, z=None, sfx=True, num_size=None,
                 end_t=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.clock, self.months, self.label = x, y, r, clock, months, label
        self.num_size = num_size or r * 0.24
        self.end_t = end_t                               # the moment the hand reaches the end (the ring flashes)

    def ang(self, m):
        return math.radians(-90 + 360 * clamp(m / self.months) * 0.999)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 1.6, self.y - self.r * 1.6, self.r * 3.2, self.r * 3.2)

    def cues(self):
        return [("click", self.end_t, 0.6, {})] if (self.sfx and self.end_t is not None) else []

    def texts_for_check(self, res):
        out = []
        for m in range(0, self.months + 1, 5):
            if m == 0:
                continue
            a_ = self.ang(m)
            out.append((str(m), self.num_size, "cond", (self.x + math.cos(a_) * self.r * 0.54,
                                                         self.y + math.sin(a_) * self.r * 0.54 + self.num_size * 0.35)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        _dial_face(c, x, y, r, a)
        m = max(0.0, float(self.clock(t)))
        u = clamp(m / self.months)
        if u > 0:
            p = skia.Path(); p.moveTo(x, y)
            p.arcTo(skia.Rect.MakeXYWH(x - r * 0.88, y - r * 0.88, r * 1.76, r * 1.76), -90, 360 * u * 0.999, False); p.close()
            c.drawPath(p, paint(VERM, 0.30 * a))
        for k in range(self.months + 1):
            ang = self.ang(k) if k < self.months else math.radians(-90)
            major = k % 5 == 0
            r0 = r * (0.74 if major else 0.82)
            c.drawLine(x + math.cos(ang) * r0, y + math.sin(ang) * r0, x + math.cos(ang) * r * 0.9, y + math.sin(ang) * r * 0.9,
                       paint(INK, 0.85 * a, stroke=max(1.5, r * (0.03 if major else 0.014))))
        for mm in range(5, self.months + 1, 5):
            a_ = self.ang(mm)
            draw_text(c, res, str(mm), x + math.cos(a_) * r * 0.54, y + math.sin(a_) * r * 0.54 + self.num_size * 0.35,
                      self.num_size, "cond", INK, 0.9 * a, 0.02, "center")
        if self.label:
            draw_text(c, res, self.label, x, y + r * 0.42, r * 0.17, "cond", MUTE, 0.9 * a, 0.06, "center")
        _needle(c, x, y, self.ang(m), r * 0.95, a, (24, 26, 30))
        c.drawCircle(x, y, r * 0.09, _brass_grad(x - r * 0.08, y - r * 0.08, x + r * 0.08, y + r * 0.08, BRASS, a))
        _dial_glass(c, x, y, r, a)
        if self.end_t is not None:
            v = ramp(t, self.end_t, 0.8)
            if 0 < v < 1:
                c.drawCircle(x, y, r * (1.15 + 0.35 * v), paint(VERM, 0.8 * (1 - v) * a, stroke=r * 0.06))


class HomeGauge(Item):
    """A pressure gauge read as RISK: a cream dial with no numbers, a VERMILION zone at the top of the scale with a small
    house drawn in it, and a black needle that swings to needle(t) (0..1; a picture, not a figure). `label` under the hub.
    (x, y) = centre; r = radius.  HomeGauge(x, y, r, t_in, needle, label='')"""
    z = 26

    def __init__(self, x, y, r, t_in, needle, label="", zone=(0.72, 1.0), t_out=None, z=None, sfx=True, swing_t=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.needle, self.label, self.zone, self.swing_t = x, y, r, needle, label, zone, swing_t

    def ang(self, v):
        return math.radians(135 + 270 * clamp(v))

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 1.5, self.y - self.r * 1.5, self.r * 3, self.r * 3)

    def cues(self):
        return [("tick", self.swing_t, 0.5, {})] if (self.sfx and self.swing_t is not None) else []

    def texts_for_check(self, res):
        return [(self.label, self.r * 0.16, "cond", (self.x, self.y + self.r * 0.5))] if self.label else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        _dial_face(c, x, y, r, a)
        z0, z1 = self.zone
        c.drawArc(skia.Rect.MakeXYWH(x - r * 0.82, y - r * 0.82, r * 1.64, r * 1.64), 135 + 270 * z0, 270 * (z1 - z0), False,
                  paint(VERM, 0.9 * a, stroke=r * 0.14))
        for k in range(31):
            ang = self.ang(k / 30)
            major = k % 5 == 0
            r0 = r * (0.70 if major else 0.76)
            c.drawLine(x + math.cos(ang) * r0, y + math.sin(ang) * r0, x + math.cos(ang) * r * 0.9, y + math.sin(ang) * r * 0.9,
                       paint(INK, 0.8 * a, stroke=max(1.5, r * (0.022 if major else 0.01))))
        hz = self.ang((z0 + z1) / 2)
        _house(c, x + math.cos(hz) * r * 0.52, y + math.sin(hz) * r * 0.52, r * 0.30, VERM_DEEP, a)
        if self.label:
            draw_text(c, res, self.label, x, y + r * 0.5, r * 0.16, "cond", MUTE, 0.9 * a, 0.06, "center")
        _needle(c, x, y, self.ang(_val(self.needle, t)), r, a)
        c.drawCircle(x, y, r * 0.075, _brass_grad(x - r * 0.07, y - r * 0.07, x + r * 0.07, y + r * 0.07, BRASS, a))
        _dial_glass(c, x, y, r, a)


class TurnArrow(Item):
    """A curved VERMILION arrow round a point (a handle to be turned): an arc of radius r from a0 to a1 degrees (clockwise
    when a1 > a0) drawn on from t_in over dur, an arrowhead at its end. TurnArrow(x, y, r, a0, a1, t_in, dur=0.4, width=16)"""
    z = 45

    def __init__(self, x, y, r, a0, a1, t_in, dur=0.4, width=16, rgb=VERM, head=60, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.a0, self.a1, self.dur, self.wd, self.rgb, self.head = x, y, r, a0, a1, dur, width, rgb, head

    def bounds(self, res):
        R = self.r + 200
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        sweep = (self.a1 - self.a0) * u
        R = skia.Rect.MakeXYWH(self.x - self.r, self.y - self.r, 2 * self.r, 2 * self.r)
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawArc(R, self.a0, sweep, False, p)
        ae = math.radians(self.a0 + sweep)
        ex, ey = self.x + math.cos(ae) * self.r, self.y + math.sin(ae) * self.r
        sgn = 1 if self.a1 > self.a0 else -1
        th = ae + sgn * math.pi / 2                                   # the tangent along the sweep
        h = self.head * clamp(u * 3)
        q = skia.Path()
        q.moveTo(ex + math.cos(th) * h * 0.6, ey + math.sin(th) * h * 0.6)
        q.lineTo(ex + math.cos(th + 2.4) * h, ey + math.sin(th + 2.4) * h)
        q.lineTo(ex + math.cos(th - 2.4) * h, ey + math.sin(th - 2.4) * h)
        q.close()
        c.drawPath(q, paint(self.rgb, a))


class Warn(Item):
    """A small VERMILION warning triangle with a white '!' (a trap), popping in at t_in. (x, y) = centre; s = side.
    Warn(x, y, s, t_in)"""
    z = 50

    def __init__(self, x, y, s, t_in, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s = x, y, s

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s, self.y - self.s, self.s * 2, self.s * 2)

    def cues(self):
        return [("pop", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        k = 1.0 + 0.25 * math.sin(math.pi * clamp((t - self.t_in) / 0.3)) if 0 < t - self.t_in < 0.3 else 1.0
        s = self.s * k
        x, y = self.x, self.y
        p = skia.Path()
        p.moveTo(x, y - s * 0.55); p.lineTo(x + s * 0.55, y + s * 0.42); p.lineTo(x - s * 0.55, y + s * 0.42); p.close()
        c.save(); c.translate(s * 0.04, s * 0.06); c.drawPath(p, paint((0, 0, 0), 0.3 * a, blur=s * 0.05)); c.restore()
        q = paint(VERM, a); q.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(p, q)
        q2 = paint(VERM, a, stroke=s * 0.1); q2.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(p, q2)
        c.drawRoundRect(skia.Rect.MakeXYWH(x - s * 0.05, y - s * 0.26, s * 0.10, s * 0.42), s * 0.04, s * 0.04, paint((255, 255, 255), a))
        c.drawCircle(x, y + s * 0.28, s * 0.06, paint((255, 255, 255), a))


class Chain(Item):
    """A brass chain hung between two points (a LINK between two things): oval links, alternately face-on and edge-on,
    drawn on from a to b over dur at t_in. Chain(a, b, t_in, dur=0.5, link=70)"""
    z = 24

    def __init__(self, a, b, t_in, dur=0.5, link=70.0, t_out=None, z=None, sfx=True, sag=0.0):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.dur, self.link, self.sag = a, b, dur, link, sag

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.a, self.b
        return skia.Rect.MakeLTRB(min(x0, x1) - 200, min(y0, y1) - 200 - abs(self.sag), max(x0, x1) + 200, max(y0, y1) + 200 + abs(self.sag))

    def cues(self):
        return [("slide", self.t_in, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        (x0, y0), (x1, y1) = self.a, self.b
        L_ = math.hypot(x1 - x0, y1 - y0)
        n = max(2, int(L_ / (self.link * 0.78)))
        th = math.degrees(math.atan2(y1 - y0, x1 - x0))
        for k in range(n):
            f = (k + 0.5) / n
            if f > u:
                break
            xx = x0 + (x1 - x0) * f
            yy = y0 + (y1 - y0) * f + self.sag * 4 * f * (1 - f)
            c.save(); c.translate(xx, yy); c.rotate(th)
            if k % 2 == 0:
                R = skia.Rect.MakeXYWH(-self.link * 0.55, -self.link * 0.30, self.link * 1.1, self.link * 0.60)
                c.drawOval(R.makeOffset(6, 10), paint((0, 0, 0), 0.25 * a, stroke=self.link * 0.16, blur=6))
                c.drawOval(R, paint(BRASS_DK, a, stroke=self.link * 0.17))
                c.drawOval(R, paint(BRASS, a, stroke=self.link * 0.10))
                c.drawArc(R, 200, 70, False, paint(BRASS_HI, 0.7 * a, stroke=self.link * 0.04))
            else:
                R = skia.Rect.MakeXYWH(-self.link * 0.55, -self.link * 0.09, self.link * 1.1, self.link * 0.18)
                c.drawRoundRect(R, self.link * 0.09, self.link * 0.09, paint(BRASS_DK, a))
                c.drawRoundRect(R.makeInset(4, 4), self.link * 0.06, self.link * 0.06, paint(BRASS, a))
            c.restore()


class People(Item):
    """A grid of small person figures (a head and shoulders), laid out pale from t_in and inked one by one in a sweep
    from t_sweep (dt apart, row by row). (x0, y0) = the first figure's centre; pitch = the grid step; s = a figure's
    height. People(x0, y0, cols, rows, pitch, t_in, t_sweep, dt=0.012, s=None)"""
    z = 24

    def __init__(self, x0, y0, cols, rows, pitch, t_in, t_sweep, dt=0.012, s=None, t_out=None, z=None, sfx=True, rgb=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.cols, self.rows, self.pitch, self.t_sweep, self.dt = x0, y0, cols, rows, pitch, t_sweep, dt
        self.s = s or pitch * 0.8
        self.rgb = rgb or INK

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.pitch, self.y0 - self.pitch, self.x0 + self.pitch * (self.cols + 1),
                                  self.y0 + self.pitch * (self.rows + 1))

    def cues(self):
        return [("ticks", self.t_sweep, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        s = self.s
        for j in range(self.rows):
            for i in range(self.cols):
                k = j * self.cols + i
                v = ramp(t, self.t_sweep + k * self.dt, 0.15)
                x, y = self.x0 + i * self.pitch, self.y0 + j * self.pitch
                rgb = _mix((214, 208, 192), self.rgb, v)
                c.drawCircle(x, y - s * 0.26, s * 0.17, paint(rgb, a))
                p = skia.Path()
                p.moveTo(x - s * 0.30, y + s * 0.42)
                p.cubicTo(x - s * 0.30, y - s * 0.02, x + s * 0.30, y - s * 0.02, x + s * 0.30, y + s * 0.42)
                p.close()
                c.drawPath(p, paint(rgb, a))


class HandWheel(Item):
    """A gate valve on a brass pipe: a bonnet and a stem from the pipe at (x, y) out to a hand wheel (r) `stem` px away
    in direction `up` (True: above the pipe), the wheel turned by rot(t) degrees; lit_t paints its rim VERMILION (this is
    the valve the story turns to). HandWheel(x, y, r, t_in, stem=200, up=True, rot=None, lit_t=None)"""
    z = 25

    def __init__(self, x, y, r, t_in, stem=200.0, up=True, rot=None, lit_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.stem, self.up, self.rot, self.lit_t = x, y, r, stem, up, rot, lit_t

    def bounds(self, res):
        R = self.r + self.stem + 200
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("click", self.lit_t, 0.4, {})] if (self.sfx and self.lit_t is not None) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        sg = -1 if self.up else 1
        wy = y + sg * self.stem
        # the bonnet on the pipe and the stem
        Rb = skia.Rect.MakeLTRB(x - r * 0.42, min(y, y + sg * self.stem * 0.45), x + r * 0.42, max(y, y + sg * self.stem * 0.45))
        c.drawRoundRect(Rb.makeOffset(r * 0.06, r * 0.1), r * 0.08, r * 0.08, paint((0, 0, 0), 0.3 * a, blur=r * 0.06))
        c.drawRoundRect(Rb, r * 0.08, r * 0.08, _brass_grad(Rb.left(), 0, Rb.right(), 0, BRASS, a))
        c.drawLine(x, y + sg * self.stem * 0.45, x, wy, paint(IRON_HI, a, stroke=r * 0.14))
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 0.0
        draw_wheel(c, x, wy, r, a, _mix(IRON, VERM, v), (self.rot(t) if self.rot else 0.0) + 10)


class PipeRun(Item):
    """Plain brass pipe along a polyline of horizontal / vertical segments (d = its diameter), with collars at the
    corners: plumbing that carries nothing in particular. PipeRun(pts, t_in, d=70)"""
    z = 17

    def __init__(self, pts, t_in, d=70.0, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.pts, self.d = list(pts), d

    def bounds(self, res):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 200, min(ys) - 200, max(xs) + 200, max(ys) + 200)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        d = self.d
        for (x0, y0), (x1, y1) in zip(self.pts, self.pts[1:]):
            if abs(y1 - y0) < 1:
                draw_pipe_h(c, min(x0, x1) - d / 2, max(x0, x1) + d / 2, y0, d, a)
            else:
                draw_pipe_v(c, x0, min(y0, y1) - d / 2, max(y0, y1) + d / 2, d, a)
        for (x, y) in self.pts[1:-1]:
            Rc = skia.Rect.MakeXYWH(x - d * 0.75, y - d * 0.75, d * 1.5, d * 1.5)
            c.drawRoundRect(Rc, d * 0.3, d * 0.3, _brass_grad(Rc.left(), Rc.top(), Rc.right(), Rc.bottom(), BRASS, a))


# ==================================================================== stage 4 (chapter VI and the finale)
class StatementSheet(Item):
    """An EXAMPLE card statement (a RECREATION: no bank, no card name, no number, grey rows only) held to the panel by two
    brass pins: a grey issuer bar, a summary block, then the MINIMUM PAYMENT WARNING box the US rules require (Regulation
    Z, 12 CFR 1026.7(b)(12)): a ruled box with a grey title bar, two grey lines and a small grey table; its own words are
    NOT shown. From box_t a vermilion outline is drawn round the box and the box is tinted; from pen_t a vermilion pen
    ring circles the table. A tear-off coupon line at the foot. (x, y) = the paper's top centre.
    StatementSheet(x, y, w, h, t_in, box_t=None, pen_t=None, rot=-1.0)"""
    z = 24

    def __init__(self, x, y, w, h, t_in, box_t=None, pen_t=None, rot=-1.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.box_t, self.pen_t, self.rot = x, y, w, h, box_t, pen_t, rot

    def box(self):
        """the warning box's rect (unrotated, world)"""
        L_ = self.x - self.w / 2 + 110
        return skia.Rect.MakeXYWH(L_, self.y + self.h * 0.44, self.w - 220, self.h * 0.34)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - 300, self.w + 600, self.h + 600)

    def cues(self):
        out = []
        if self.sfx and self.box_t is not None:
            out.append(("pencil", self.box_t, 0.4, {}))
        if self.sfx and self.pen_t is not None:
            out.append(("pencil", self.pen_t, 0.35, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y, self.w, self.h)
        c.drawRect(R.makeOffset(22, 36), paint((0, 0, 0), 0.32 * a, blur=26))
        c.drawRect(R, paint(PAPER, a))
        L_, Rr = R.left() + 110, R.right() - 110
        W_ = Rr - L_
        g1, g2, g3 = paint((204, 202, 196), a), paint((180, 178, 172), a), paint((150, 148, 142), a)
        # the issuer bar (no name) and the account line (no number): grey only
        c.drawRoundRect(skia.Rect.MakeXYWH(L_, self.y + 110, W_ * 0.30, 52), 10, 10, g3)
        c.drawRoundRect(skia.Rect.MakeXYWH(Rr - W_ * 0.30, self.y + 118, W_ * 0.30, 22), 6, 6, g1)
        c.drawRoundRect(skia.Rect.MakeXYWH(Rr - W_ * 0.22, self.y + 150, W_ * 0.22, 22), 6, 6, g1)
        c.drawLine(L_, self.y + 210, Rr, self.y + 210, paint((120, 118, 112), 0.8 * a, stroke=5))
        # the summary block: two columns of grey rows
        yy = self.y + 260
        for j in range(4):
            c.drawRoundRect(skia.Rect.MakeXYWH(L_, yy + j * 52, W_ * (0.30 if j % 2 else 0.36), 22), 6, 6, g1)
            c.drawRoundRect(skia.Rect.MakeXYWH(L_ + W_ * 0.42, yy + j * 52, W_ * 0.10, 22), 6, 6, g2)
            c.drawRoundRect(skia.Rect.MakeXYWH(L_ + W_ * 0.60, yy + j * 52, W_ * (0.26 if j % 2 else 0.22), 22), 6, 6, g1)
            c.drawRoundRect(skia.Rect.MakeXYWH(Rr - W_ * 0.09, yy + j * 52, W_ * 0.09, 22), 6, 6, g2)
        # the warning box (ruled; its words not shown)
        B = self.box()
        v = ease_out_cubic(ramp(t, self.box_t, 0.5)) if self.box_t is not None else 0.0
        if v > 0:
            hp = paint(VERM, 0.12 * v * a); hp.setBlendMode(skia.BlendMode.kMultiply)
            c.drawRect(B, hp)
        c.drawRect(B, paint((40, 38, 34), a, stroke=6))
        c.drawRect(skia.Rect.MakeXYWH(B.left(), B.top(), B.width(), 70), paint((70, 68, 64), a))
        c.drawRoundRect(skia.Rect.MakeXYWH(B.left() + 30, B.top() + 24, B.width() * 0.46, 22), 6, 6, paint((220, 218, 212), a))
        for j in range(2):
            c.drawRoundRect(skia.Rect.MakeXYWH(B.left() + 30, B.top() + 100 + j * 46, (B.width() - 60) * (0.94 if j == 0 else 0.7),
                                               18), 5, 5, g1)
        tx0, ty0 = B.left() + 30, B.top() + 200
        tw_, th_ = B.width() - 60, B.height() - 230
        cols = (0.0, 0.42, 0.70, 1.0)
        rows = 3
        for j in range(rows + 1):
            c.drawLine(tx0, ty0 + th_ * j / rows, tx0 + tw_, ty0 + th_ * j / rows, paint((90, 88, 84), 0.9 * a, stroke=3))
        for cx_ in cols:
            c.drawLine(tx0 + tw_ * cx_, ty0, tx0 + tw_ * cx_, ty0 + th_, paint((90, 88, 84), 0.9 * a, stroke=3))
        for j in range(rows):
            for k in range(3):
                x0_ = tx0 + tw_ * cols[k] + 20
                ww = tw_ * (cols[k + 1] - cols[k]) - 40
                c.drawRoundRect(skia.Rect.MakeXYWH(x0_, ty0 + th_ * (j + 0.5) / rows - 9, ww * (0.8 if k == 0 else 0.5), 18), 5, 5,
                                g2 if j == 0 else g1)
        if v > 0:
            q = paint(VERM, a, stroke=14); q.setStrokeJoin(skia.Paint.kRound_Join)
            pth = skia.Path(); pth.addRect(B.makeOutset(26, 26))
            c.drawPath(partial_path(pth, v) if v < 1 else pth, q)
        if self.pen_t is not None:
            u = ease_out_cubic(ramp(t, self.pen_t, 0.45))
            if u > 0:
                E_ = skia.Rect.MakeXYWH(tx0 - 30, ty0 - 40, tw_ * 0.5, th_ + 80)
                q = paint(VERM, a, stroke=12); q.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawArc(E_, -100, 350 * u, False, q)
        # more grey rows, then the coupon's dashed tear-off line
        yy = B.bottom() + 60
        k = 0
        while yy + 22 < R.bottom() - 200:
            c.drawRoundRect(skia.Rect.MakeXYWH(L_, yy, W_ * (0.92 if k % 3 != 2 else 0.55), 20), 6, 6, g1)
            yy += 50; k += 1
        dp = paint((140, 138, 132), 0.9 * a, stroke=4); dp.setPathEffect(skia.DashPathEffect.Make([26.0, 18.0], 0.0))
        c.drawLine(R.left() + 30, R.bottom() - 150, R.right() - 30, R.bottom() - 150, dp)
        c.drawRoundRect(skia.Rect.MakeXYWH(L_, R.bottom() - 100, W_ * 0.35, 22), 6, 6, g1)
        c.drawRoundRect(skia.Rect.MakeXYWH(Rr - W_ * 0.25, R.bottom() - 100, W_ * 0.25, 40), 6, 6, paint((214, 212, 206), a, stroke=4))
        # two brass pins hold it to the panel
        for px_ in (R.left() + 90, R.right() - 90):
            c.drawCircle(px_ + 8, self.y + 46, 34, paint((0, 0, 0), 0.3 * a, blur=8))
            c.drawCircle(px_, self.y + 40, 34, _brass_grad(px_ - 34, self.y + 6, px_ + 34, self.y + 74, BRASS, a))
            c.drawCircle(px_ - 9, self.y + 31, 10, paint(BRASS_HI, 0.8 * a))
        c.restore()


class StepIcon(Item):
    """(6F) A small pictogram for a step of the plan, no type: kind 'list' = a clipboard with four grey rows and three
    column ticks lit vermilion one by one at lit=(t0, t1, t2); kind 'lock' = a little dial whose dark needle sinks from
    t_sink while a VERMILION needle stays up and a lock pin goes in at lock_t. (x, y) = centre; s = size.
    StepIcon(kind, x, y, s, t_in, lit=(), t_sink=None, lock_t=None)"""
    z = 26

    def __init__(self, kind, x, y, s, t_in, lit=(), t_sink=None, lock_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.kind, self.x, self.y, self.s, self.lit, self.t_sink, self.lock_t = kind, x, y, s, list(lit), t_sink, lock_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s, self.y - self.s, self.s * 2, self.s * 2)

    def cues(self):
        if not self.sfx:
            return []
        if self.kind == "list":
            return [("pencil", t_, 0.25, {}) for t_ in self.lit[:1]]
        return [("click", self.lock_t, 0.5, {})] if self.lock_t is not None else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, s = self.x, self.y, self.s
        if self.kind == "list":
            B = skia.Rect.MakeXYWH(x - s * 0.62, y - s * 0.80, s * 1.24, s * 1.6)
            c.save(); c.translate(x, y); c.rotate(-2.0); c.translate(-x, -y)
            c.drawRoundRect(B.makeOffset(s * 0.05, s * 0.08), s * 0.06, s * 0.06, paint((0, 0, 0), 0.3 * a, blur=s * 0.05))
            c.drawRoundRect(B, s * 0.06, s * 0.06, paint(OAK, a))
            P = B.makeInset(s * 0.09, s * 0.12); P.offset(0, s * 0.06)
            c.drawRect(P, paint(PAPER, a))
            Cl = skia.Rect.MakeXYWH(x - s * 0.26, B.top() - s * 0.05, s * 0.52, s * 0.2)
            c.drawRoundRect(Cl, s * 0.05, s * 0.05, _brass_grad(Cl.left(), Cl.top(), Cl.left(), Cl.bottom(), BRASS, a))
            c.drawRoundRect(skia.Rect.MakeXYWH(P.left() + s * 0.08, P.top() + s * 0.1, P.width() * 0.5, s * 0.09), 4, 4,
                            paint((150, 148, 142), a))
            for k in range(3):                                        # the column heads: grey, lit vermilion in turn
                v = ramp(t, self.lit[k], 0.2) if k < len(self.lit) else 0.0
                xx = P.left() + s * 0.08 + (P.width() - s * 0.16) * (k + 1) / 4
                c.drawRoundRect(skia.Rect.MakeXYWH(xx - s * 0.06, P.top() + s * 0.30, s * 0.16, s * 0.07), 3, 3,
                                paint(_mix((176, 174, 168), VERM, v), a))
            for j in range(4):
                yy = P.top() + s * 0.52 + j * s * 0.2
                c.drawLine(P.left() + s * 0.08, yy, P.right() - s * 0.08, yy, paint((200, 198, 192), a, stroke=max(2.0, s * 0.025)))
                c.drawRoundRect(skia.Rect.MakeXYWH(P.left() + s * 0.1, yy - s * 0.1, P.width() * 0.3, s * 0.06), 3, 3,
                                paint((214, 212, 206), a))
            c.restore()
        else:                                                         # 'lock': a little dial, the payment locked
            r = s * 0.78
            _dial_face(c, x, y, r, a)
            for k in range(13):
                ang = math.radians(135 + 270 * k / 12)
                c.drawLine(x + math.cos(ang) * r * 0.72, y + math.sin(ang) * r * 0.72, x + math.cos(ang) * r * 0.88,
                           y + math.sin(ang) * r * 0.88, paint(INK, 0.8 * a, stroke=max(1.5, r * 0.025)))
            v_hi = 0.62
            sink = ease_in_out(ramp(t, self.t_sink, 1.2)) if self.t_sink is not None else 0.0
            _needle(c, x, y, math.radians(135 + 270 * (v_hi - 0.42 * sink)), r, a, (24, 26, 30))
            _needle(c, x, y, math.radians(135 + 270 * v_hi), r * 1.04, a, VERM, max(4.0, r * 0.06))
            if self.lock_t is not None:
                u = ramp(t, self.lock_t, 0.25)
                if u > 0:
                    ang = math.radians(135 + 270 * v_hi)
                    rr = r * (1.25 - 0.2 * ease_out_cubic(u))
                    px, py = x + math.cos(ang) * rr, y + math.sin(ang) * rr
                    q = paint(VERM, a * min(1, u * 2), stroke=r * 0.09); q.setStrokeCap(skia.Paint.kRound_Cap)
                    c.drawLine(px, py, px + math.cos(ang) * r * 0.25, py + math.sin(ang) * r * 0.25, q)
                    c.drawCircle(px + math.cos(ang) * r * 0.28, py + math.sin(ang) * r * 0.28, r * 0.09, paint(VERM, a * min(1, u * 2)))
            c.drawCircle(x, y, r * 0.08, _brass_grad(x - r * 0.08, y - r * 0.08, x + r * 0.08, y + r * 0.08, BRASS, a))
            _dial_glass(c, x, y, r, a)


class RouteRun(Item):
    """(the finale) A run of bright vermilion along the whole MAIN PIPE, seen from far away: a glowing head travels from
    arc length s0 to s1 over dur and leaves the pipe brighter behind it, to the very end (the plan, paid through).
    RouteRun(board, s0, s1, t_in, dur, size=900)"""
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
        lp = paint(VERM_HI, 0.85 * self.fade(t), stroke=self.size * 0.2); lp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(_poly_path(b.path, self.s0, head, b.cum), lp)
        fade = 1.0 - ramp(t, self.t_in + self.dur, 0.8)
        if fade <= 0:
            return
        tail = max(self.s0, head - (self.s1 - self.s0) * 0.12)
        path = _poly_path(b.path, tail, head, b.cum)
        gp = paint(VERM, 0.5 * fade, stroke=self.size * 0.9, blur=self.size * 0.5); gp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(path, gp)
        hp = paint(VERM_HI, 0.95 * fade, stroke=self.size * 0.24); hp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(path, hp)
        hx, hy = b.point(head)
        c.drawCircle(hx, hy, self.size * 0.9, paint(VERM_HI, 0.55 * fade, blur=self.size * 0.45))
        c.drawCircle(hx, hy, self.size * 0.28, paint((255, 255, 255), 0.9 * fade))


class Glow(Item):
    """(the finale) Vermilion outlines glowing round some rects (a panel, a pipe, a sign), seen from far away: what a line
    is about; an optional pulse at pulse_t. rects=[(x, y, w, h)] (centres). Glow(rects, t_in, width=150, pulse_t=None)"""
    z = 96

    def __init__(self, rects, t_in, t_out=None, width=150, dur=0.5, pulse_t=None, radius=120, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.rects, self.wd, self.dur, self.pulse_t, self.radius = list(rects), width, dur, pulse_t, radius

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
        rr = self.radius
        for (x, y, w, h) in self.rects:
            R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
            c.drawRoundRect(R, rr, rr, paint(VERM_HI, (0.10 + 0.14 * p) * a))
            c.drawRoundRect(R, rr, rr, paint(VERM, (0.55 + 0.3 * p) * a, stroke=self.wd * (2.2 + 1.5 * p), blur=self.wd * 1.2))
            c.drawRoundRect(R, rr, rr, paint(VERM_HI, a, stroke=self.wd))
