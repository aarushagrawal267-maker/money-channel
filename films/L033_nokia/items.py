"""L033_nokia: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE RIVER. One Finnish river seen from straight above in the low light of a northern evening, flowing in six
long REACHES (rows), one reach per chapter, joined by five wide BENDS (rows go DOWN the world; odd reaches flow left ->
right, even reaches right -> left: downstream = forward in time). The river rises in a white-water RAPIDS at the top left
(the 1865 mill was built on rapids) and leaves the world at the bottom left. Its banks are glacier-smoothed granite and
gravel with reeds, then pine and birch forest. The STATIONS are pale pine RAFTS moored mid-river (deck 3900 x 1800 of
planed boards, log floats showing at the ends, rope lashings, a soft shadow on the water; content box 3600 x 1600). At
the reach ends, on tar-edged rafts, the BOARDS: J = the chapter's numeral, title and sub stencilled in black paint (the
numeral re-painted in the accent as the chapter starts: NumeralLit); U = a blank board on which the chapter's payoff is
stencil-sprayed as the chapter ends (PaintMark). The water flows (streaks drift downstream), single logs drift in the
outer lanes, the rapids foam. Things on the banks (drawn from above, decoration only): the pulp mill by the rapids (1D),
the rubber and cable works with their tributary streams (1E); later stages may add theirs (scene.BUILDINGS).
ONE accent: TIMBER-MARKING VIOLET (the paint foresters and log floaters mark wood with): ACCENT fills / rings / sprayed
marks, ACCENT_DEEP as type on the pale pine, ACCENT_LT on the dark water. Dark ink on the pine; cream on water and land.
The unit: ONE LOG (a cut pine log, bundles of ten bound with two rope lashings) = one stated unit, said on every station
that counts with logs (1A: ONE LOG = €100 MILLION); logs compared side by side share one size and pitch.

Written for L033 (stage 1):
    water_tex / pine_tex / forest_tex / granite_tex / paper_tex    tileable textures (numpy, deterministic, built once a
                  process; tiled with drawImageRect, no shaders)
    RiverBoard    the whole world: land (forest, granite banks, reeds), the river (six reaches, five bends, the rapids),
                  flowing streaks and drifting logs (live, from t), the station rafts, the J / U boards, the bank
                  buildings, the legend plate. Far away one cached image; close up live (culled to the view).
                  base(c, res, rect, t) redraws the plain board (t=None: no flow phase).
    BoardBand     the caption mask: the plain board over the bottom of the frame
    Veil          lets an old cluster sink back (the plain board drawn over a world rect)
    Flash         a board is struck: a soft flash, an accent ring, a small shake (sound "stamp")
    PaintMark     the chapter's payoff stencil-sprayed onto its U board: kicker, line, the accent line in violet
    NumeralLit    a J board's numeral re-painted violet (the next chapter starts)
    SpeechPage    a printed page (a RECREATION quoting only published words): grey rows for the rest, the real sentences
                  set in lines and highlighted (violet-tint marker) at given times (hi=); DocPage = SpeechPage with a
                  paper weight of its own (a memo, a study, an article)
    Pins          two brass tacks holding a print or a page to the deck
    Ticket        a small painted plank tag laid out pale and lit at lit_t (violet edge, dark type): 1C's IN THIS FILM
    LitTxt        kit Txt drawn faint until lit_t (a position laid out on arrival, never half-empty)
    LogBoom       ONE LOG = a stated unit: n logs (fractional: the last cut to its fraction) side by side in bundles of
                  ten, laid out pale ("ghost" logs; stage 2: faint=0.2 draws them as faint logs) and filled log by
                  log or all at once; .x_at(k) for marks
    PhoneRow      ten GENERIC candybar phones (no real model), k of them lit violet: 1A's 4 IN 10
    Plank         a loose painted plank on the deck with one or two words (1E's five businesses, 1F's chits)
    NetSketch     a generic network drawn on the deck: two phones, masts, links drawing on (1F: the first GSM call)
    Rule, Arrow, Bracket, Ring, Loop, Ping, Check, Strike   marks (from L032; chalk=True: a rough paint stroke)
Added in stage 2 (chapters II-III):
    Spray         a word STENCIL-SPRAYED in violet (left -> right, overspray mist); plate_from= lays a grey stencil plate
                  with the letters cut out, lifted as it sprays (2C NO. 1, 3A 'THE PENNY': reusable in the finale)
    SoldPlank     a Plank with SOLD sprayed in its lower half; push_t pushes it off the raft's downstream end: it drifts with
                  the current, turns and sinks out of sight within about 2 s (2B)
    ShareRow      1A's generic phones lit as a SHARE in fractional steps (the last phone painted from the bottom);
                  smart=True draws generic smartphones (draw_smartphone)
    TorchPhone    a generic candybar with a torch beam that switches on (3A)
    LogEnds       a tally board of n log ends (end grain), painted violet in steps (2E: 100 = Finland's GDP)
    Tiles         n tiles filled one by one: style 'week' (planner blocks, 3B) or 'crate' (wooden crates, 3C)
    ShareLine     a small line chart inked on the deck: dashed gaps, a violet peak point, tick labels (3D)
    draw_slab, TwoShapes   a generic touch-screen slab (no buttons, no screen content) beside a generic keypad phone (3F)
    Tally         a tally stick: notches cut violet or only pencilled (2F; VI's "Twice." cuts the second)
    MastPhone     a generic lattice mast and a generic phone, a violet link drawing on (2A, 2F)
    NamePlank     a plain name plank with a tarred edge: a living person by role and date only, no portrait (2A)
    LogBoom(faint=0.2)     unfilled logs drawn as faint logs (2D, 3E)
Added in stage 3 (chapters IV-V):
    SpeechPage / DocPage   a None in `lines` is a grey row inside the set block (4D: two memo sentences, the page between)
    Conveyor      a conveyor belt seen from above carrying GENERIC phones at a true rate (phones a second) into a crate (4A)
    MonthStrip    a strip of month cells (one row per year), marks filled at given times; cell_xy(year, month) (4A)
    TimeAxis      a small year axis inked on the deck: ticks, year labels, dots at given times; px(year) (4B, 5D)
    draw_penslab, Device   a GENERIC wide-screen device with a pen ('penslab') or a GENERIC touch slab ('slab'), lit (4B)
    Gauge         a river GAUGE STAFF (0-100 %) standing on the deck, filled violet to a level at given times (4C)
    FallRow       ShareRow whose steps may go DOWN as well as up (4F: 3.9 -> 2.1 phones of ten)
    People        n small GENERIC figures (a count of people: one figure = a stated number), lit in steps, fractional last
                  figure, move= walks them (4F job cuts, 5B the staff who transfer, 5E Microsoft's cuts)
    VBars         plain vertical bars on one scale drawn up from a base line (4F share price)
Added in stage 4 (chapter VI and the finale):
    Transistor    a transistor drawn as its GENERIC circuit symbol, pale until lit violet (6B, Bell Labs)
    TagPhone      a GENERIC phone with a paper NAME TAG on a string (the name lent under licence: 6B, HMD)
    ShareCerts    an ILLUSTRATION of a deal paid in shares: three generic certificates fanned, a violet seal pressed (6B)
    MarkedLogs    n log ends stamped one by one with a violet TIMBER MARK (the owner's mark: 6C, patent families)
    TagField      n small paper licence tags inked one by one, one slot left for the tag pulled out (6C, licensees)
    LessonPlank   a lesson on a plank nailed down: violet numeral roundel, dark type, a small sub, two nails (6E)
    RaftField     SURVIVORSHIP BIAS as a picture: small rafts on drawn water, all but one sinking dark (6F)
    MastRow       n GENERIC lattice masts whose radio arcs light violet with a soft pulse (6D)
    Halo          a soft violet glow round a world rect, for the far end view (finale: 1A's booms, 3A's 'THE PENNY')
    river_path_pts, Glint   the river's centre line downstream; a violet glint running down the whole river (finale)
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

# ---------------------------------------------------------------- colours (a northern river in evening light)
WATER = (20, 34, 38)               # the river, deep (tannin-dark, a little teal)
WATER_SH = (40, 62, 64)            # the shallows near the banks
WATER_HI = (120, 150, 150)         # flow streaks
FOAM = (226, 234, 230)             # rapids
FOREST = (30, 46, 32)              # the canopy (pine)
BIRCH = (112, 128, 70)             # birch crowns
GRANITE = (146, 136, 128)          # the banks (glacier-smoothed rock)
GRAVEL = (118, 108, 94)
LAND_DK = (10, 14, 12)             # beyond the world: forest in shadow
PINE = (228, 208, 166)             # the rafts' planed pine deck
PINE_DK = (176, 140, 96)
BARK = (92, 66, 44)
LOGEND = (216, 186, 134)
ROPE = (176, 150, 102)
TAR = (34, 30, 28)                 # the boards' tarred edges
PAPER = (246, 242, 232)            # printed pages, tags
INK = (34, 30, 28)                 # type on the pine (dark ink)
MUTE = (104, 88, 70)               # notes, sources on the pine
DIMTXT = (188, 170, 138)           # LitTxt's unlit colour on the pine (faint, laid out)
GHOST = (196, 178, 144)            # unlit things on the pine (ghost logs, skeleton lines)
ACCENT = (124, 54, 196)            # THE accent: TIMBER-MARKING VIOLET (fills, rings, sprayed marks, the key figure's tag)
ACCENT_DEEP = (96, 32, 166)        # violet as TYPE on the pine
ACCENT_LT = (196, 166, 255)        # violet on the dark water / land
HILITE = (222, 206, 250)           # a pale violet marker band on paper (dark type on top)
CREAM = (238, 232, 214)            # type on the water / land
WARM = (255, 214, 150)             # evening light

# ---------------------------------------------------------------- geometry (shared with scene.py)
RY = 4200.0                        # reach pitch (rows go DOWN)
RIVER_H = 2600.0                   # the river's width (a reach is y ± 1300)
BAND_H = RIVER_H
RAFT_W, RAFT_H = 3900.0, 1800.0    # a station raft's deck
SW_W, SW_H = 3600.0, 1600.0        # a station's content box (on the deck)
CX = 5400.0                        # station pitch along a reach
NCOL, NROW = 6, 6
TICKET_W, TICKET_H = 3300.0, 1600.0  # a J / U board raft at a reach end
LABEL_W, LABEL_H = TICKET_W, TICKET_H
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the two board columns (-5400, 32,400)
BEND_DX = 2600.0                   # the bends' centres lie this far beyond the board columns
FOLD_DX = BEND_DX
XB_R, XB_L = X_RIGHT + BEND_DX, X_LEFT - BEND_DX      # 35,000 / -8,000
BEND_R0, BEND_R1 = RY / 2 - RIVER_H / 2, RY / 2 + RIVER_H / 2   # 800 / 3,400 (inner / outer bank)
EXTENT = (-15500.0, -3300.0, 39200.0, (NROW - 1) * RY + 3300.0)  # the world (land) rect
ROLL_X = EXTENT[0]
RAPIDS = (13300.0, 19100.0)        # row 1's rapids (station 1D sits at their foot)
FLOW = 140.0                       # world px a second, downstream
_TEX = {}


def row_y(ch):
    return (ch - 1) * RY


def reach_x(ch):
    """(x_left, x_right) of reach ch's straight water"""
    xl = EXTENT[0] - 200 if ch in (1, NROW) else XB_L
    return xl, XB_R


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


def color_t(rgb, a):
    return (rgb[0], rgb[1], rgb[2], a)


def _vgrad(x0, y0, x1, y1, stops, pos=None, a=1.0):
    cols = []
    for s in stops:
        cols.append(color(s[:3], s[3] * a) if len(s) == 4 else color(s, a))
    g = skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], cols, pos)
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    return p


def _img(arr):
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    h, w = arr.shape[:2]
    return _rgba_img(np.dstack([arr, np.full((h, w), 255, np.uint8)]))

def paper_tex():
    if "paper" not in _TEX:
        n = 512
        v = 1 + _periodic_noise(n, 2.0, 141) * 0.012 + _periodic_noise(n, 60.0, 142) * 0.02
        base = np.array(PAPER, np.float32)
        _TEX["paper"] = _img(base[None, None, :] * v[..., None])
    return _TEX["paper"]


# ====================================================================== textures (tiles; numpy, deterministic)

def water_tex():
    """512 px tile (tiled at 1400 world px) of dark river water: long ripples along x, a soft mottle."""
    if "water" not in _TEX:
        n = 512
        rip = _aniso_noise(n, 22.0, 2.2, 301)
        mot = _periodic_noise(n, 40.0, 302)
        fine = _aniso_noise(n, 5.0, 0.9, 303)
        v = 1.0 + 0.10 * rip + 0.06 * mot + 0.05 * fine
        hi = np.clip(rip - 1.6, 0, 3) * 0.22                      # a few glints
        base = np.array(WATER, np.float32)
        arr = base[None, None, :] * v[..., None] + hi[..., None] * np.array([90, 110, 110], np.float32)
        _TEX["water"] = _img(arr)
    return _TEX["water"]


def pine_tex():
    """512 px tile (tiled at 1300 world px) of planed pine boards running along x: soft grain lines, a few knots-free
    streaks, the board seams every 128 px (≈ 325 world px)."""
    if "pine" not in _TEX:
        n = 512
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        grain = _aniso_noise(n, 70.0, 1.1, 311)
        wav = 3.0 * _aniso_noise(n, 120.0, 30.0, 312)
        rings = 0.5 + 0.5 * np.sin((yy + wav) * 2 * math.pi / 9.0 + 2.0 * grain)
        board = (yy // 128).astype(int)
        tone = np.array([1.0, 0.95, 1.03, 0.975])[board % 4]
        seam = np.exp(-((yy % 128) - 0.5) ** 2 / 2.0) + 0.6 * np.exp(-((yy % 128) - 2.2) ** 2 / 1.5)
        lit = 0.04 * np.exp(-((yy % 128) - 6.0) ** 2 / 8.0)          # the rounded edge of each board catches light
        v = tone * (0.95 + 0.045 * rings + 0.025 * grain) - 0.26 * seam + lit
        base = np.array(PINE, np.float32)
        _TEX["pine"] = _img(base[None, None, :] * v[..., None])
    return _TEX["pine"]


def forest_tex():
    """1024 px tile (tiled at 3600 world px) of forest canopy seen from above: dark pine crowns, lighter birches,
    gaps of moss and rock."""
    if "forest" not in _TEX:
        n = 1024
        a = _periodic_noise(n, 9.0, 321)
        b = _periodic_noise(n, 3.0, 322)
        c = _periodic_noise(n, 30.0, 323)
        crowns = np.clip(0.55 * a + 0.35 * b, -2, 2)
        birch = np.clip(_periodic_noise(n, 6.0, 324) - 1.1, 0, 2)
        v = 0.85 + 0.30 * np.tanh(crowns) + 0.08 * c
        base = np.array(FOREST, np.float32)
        arr = base[None, None, :] * v[..., None] + birch[..., None] * (np.array(BIRCH, np.float32) - base) * 0.7
        shade = np.clip(-crowns - 0.8, 0, 2)[..., None] * 10.0       # the gaps between crowns read darker
        _TEX["forest"] = _img(arr - shade)
    return _TEX["forest"]


def granite_tex():
    """512 px tile (tiled at 1200 world px) of pinkish-grey granite with grain and lichen spots."""
    if "granite" not in _TEX:
        n = 512
        g = _periodic_noise(n, 1.2, 331)
        m = _periodic_noise(n, 25.0, 332)
        lich = np.clip(_periodic_noise(n, 3.0, 333) - 1.3, 0, 2)
        v = 1.0 + 0.10 * g + 0.08 * m
        base = np.array(GRANITE, np.float32)
        arr = base[None, None, :] * v[..., None] + lich[..., None] * np.array([30, 34, 10], np.float32)
        _TEX["granite"] = _img(arr)
    return _TEX["granite"]


def _shadow(c, path_or_rect, a=0.45, dx=26, dy=34, blur=22):
    p = paint((0, 0, 0), a, blur=blur)
    if isinstance(path_or_rect, skia.Path):
        q = skia.Path(path_or_rect); q.offset(dx, dy); c.drawPath(q, p)
    else:
        c.drawRoundRect(path_or_rect.makeOffset(dx, dy), 30, 30, p)


# ====================================================================== the world

def draw_log(c, x, y, length, d, a=1.0, rot=0.0, cut=1.0, end_rgb=LOGEND, bark=BARK, ghost=False):
    """A cut pine log seen from above, lying ACROSS the river (its length along y): bark body, a pale end-grain cap at
    each end (rings). (x, y) = centre; cut < 1 shortens it (a fraction of a log: the top part is cut off fresh)."""
    L = length * cut
    top = y + length / 2 - L
    R = skia.Rect.MakeXYWH(x - d / 2, top, d, L)
    if ghost:
        c.drawRoundRect(R, d / 2, d / 2, paint(GHOST, 0.55 * a, stroke=max(3.0, d * 0.10)))
        return
    c.drawRoundRect(R.makeOffset(d * 0.18, d * 0.30), d / 2, d / 2, paint((0, 0, 0), 0.30 * a, blur=d * 0.25))
    c.drawRoundRect(R, d / 2, d / 2, _vgrad(R.left(), 0, R.right(), 0, [_shade(bark, 1.25), bark, _shade(bark, 0.62)], None, a))
    for k in range(3):                                            # bark furrows
        fx = R.left() + d * (0.28 + 0.22 * k)
        c.drawLine(fx, R.top() + d * 0.6, fx + d * 0.04, R.bottom() - d * 0.6, paint(_shade(bark, 0.55), 0.6 * a, stroke=max(1.5, d * 0.05)))
    for (cy, fresh) in ((R.top() + d * 0.42, cut < 1.0), (R.bottom() - d * 0.42, False)):
        er = skia.Rect.MakeXYWH(x - d * 0.42, cy - d * 0.30, d * 0.84, d * 0.60)
        c.drawOval(er, paint(_shade(end_rgb, 1.08 if fresh else 1.0), a))
        c.drawOval(er.makeInset(d * 0.14, d * 0.10), paint(_shade(end_rgb, 0.86), 0.7 * a, stroke=max(1.2, d * 0.04)))
        c.drawCircle(x, cy, d * 0.05, paint(_shade(end_rgb, 0.7), 0.8 * a))


def draw_raft(c, x, y, w, h, kind="station", a=1.0, rot=0.0):
    """A pale pine raft moored mid-river: shadow on the water, deck of planed boards (along x), log floats showing at the
    two ends, rope lashings at the corners; kind 'board' adds a tarred edge (the J / U boards)."""
    c.save(); c.translate(x, y); c.rotate(rot)
    R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
    c.drawRoundRect(R.makeOffset(46, 70).makeOutset(30, 20), 40, 40, paint((0, 0, 0), 0.50 * a, blur=60))
    # the log floats under the deck: their ends show past the deck at left and right
    nlog = int(h // 230)
    for i in range(nlog):
        ly = -h / 2 + (i + 0.5) * h / nlog
        for side in (-1, 1):
            ex = side * (w / 2 + 34)
            body = skia.Rect.MakeXYWH(ex - 90 if side > 0 else ex - 60, ly - h / nlog * 0.42, 150, h / nlog * 0.84)
            c.drawRoundRect(body, 60, 60, paint(_shade(BARK, 0.9), a))
            er = skia.Rect.MakeXYWH(ex + side * 40 - 34, ly - h / nlog * 0.36, 68, h / nlog * 0.72)
            c.drawOval(er, paint(LOGEND, a))
            c.drawOval(er.makeInset(14, 18), paint(_shade(LOGEND, 0.82), 0.8 * a, stroke=4))
    # the deck
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, 18, 18), True)
    pp = skia.Paint(); pp.setAlphaf(a)
    _tile(c, pine_tex(), R, 1300.0, pp, off=(R.left() + 37 * (x % 7), R.top()))
    g = skia.GradientShader.MakeLinear([skia.Point(-w / 2, -h / 2), skia.Point(w / 2, h / 2)],
                                       [skia.Color(255, 236, 190, 28), skia.Color(0, 0, 0, 0), skia.Color(40, 20, 0, 34)])
    gp = skia.Paint(); gp.setShader(g); c.drawRect(R, gp)
    hv = _hash(x * 0.013 + y * 0.007)                               # each raft weathered a little differently
    if hv < 0.45:
        c.drawRect(R, paint((120, 118, 110), 0.05 + 0.10 * (0.45 - hv)))     # greyer, sun-bleached
    elif hv > 0.7:
        c.drawRect(R, paint((255, 226, 170), 0.05 * (hv - 0.7) / 0.3))
    c.restore()
    c.drawRoundRect(R, 18, 18, paint(_shade(PINE_DK, 0.7), 0.85 * a, stroke=8))
    if kind == "board":
        c.drawRoundRect(R.makeInset(46, 46), 10, 10, paint(TAR, 0.92 * a, stroke=34))
    # rope lashings at the corners
    for (sx, sy) in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        cx_, cy_ = sx * (w / 2 - 70), sy * (h / 2 - 60)
        for k in range(4):
            c.drawLine(cx_ - 46 + k * 26, cy_ - sy * 40, cx_ - 20 + k * 26, cy_ + sy * 40, paint(ROPE, 0.9 * a, stroke=12))
        c.drawLine(cx_ - 60, cy_, cx_ + 60, cy_, paint(_shade(ROPE, 0.7), 0.7 * a, stroke=6))
    c.restore()


def _bend_path(xc, yc, side, r0, r1):
    """the water of a 180-degree bend: a half annulus (side +1 = opens to the right of xc)."""
    p = skia.Path()
    st = -90 if side > 0 else 90
    p.arcTo(skia.Rect.MakeLTRB(xc - r1, yc - r1, xc + r1, yc + r1), st, 180, True)
    p.arcTo(skia.Rect.MakeLTRB(xc - r0, yc - r0, xc + r0, yc + r0), st + 180, -180, False)
    p.close()
    return p


class RiverBoard(Item):
    """THE RIVER, the whole world (see the module docstring).
    RiverBoard(stations=[(x, y, label)], ulabels=[(x, y, label)], jlabels=[(x, y, numeral, title, sub, label)],
               extent=EXTENT, legend="...", buildings=[(kind, x, y, w, h, rot)])
    base(c, res, rect, t) draws the plain board inside rect (t=None: static water, no drifting logs)."""
    z = -90

    def __init__(self, stations, ulabels, jlabels, extent=EXTENT, legend="", buildings=()):
        super().__init__(-1.0, None, None, False)
        self.stations, self.ulabels, self.jlabels, self.legend = stations, ulabels, jlabels, legend
        self.buildings = list(buildings)
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.legend_rect = skia.Rect.MakeXYWH(l + 900, b - 1150, 8600, 520)
        river = skia.Path()
        self.reaches = []
        for ch in range(1, NROW + 1):
            xl, xr = reach_x(ch)
            y = row_y(ch)
            rr = skia.Rect.MakeLTRB(xl, y - RIVER_H / 2, xr, y + RIVER_H / 2)
            self.reaches.append((ch, rr))
            river.addPath(self._reach_path(ch, xl, xr, y))
        self.bends = []
        for ch in range(1, NROW):
            side = 1 if ch % 2 == 1 else -1
            xc = XB_R if side > 0 else XB_L
            yc = (row_y(ch) + row_y(ch + 1)) / 2
            self.bends.append((ch, xc, yc, side))
            river = skia.Op(river, _bend_path(xc, yc, side, BEND_R0, BEND_R1), skia.PathOp.kUnion_PathOp)
        # two tributaries (the rubber and cable works' streams) join row 1 from the top bank near 1E
        self.tribs = []
        for (x0, x1) in ((19900.0, 20700.0), (23100.0, 22500.0)):
            p = skia.Path(); p.moveTo(x0 - 200, t); p.cubicTo(x0 - 260, t + 900, x1 - 400, -2200, x1 - 260, -RIVER_H / 2 + 40)
            p.lineTo(x1 + 260, -RIVER_H / 2 + 40); p.cubicTo(x1 + 400, -2200, x0 + 260, t + 900, x0 + 200, t); p.close()
            self.tribs.append(p)
            river = skia.Op(river, p, skia.PathOp.kUnion_PathOp)
        self.river = river
        # rafts: (x, y, w, h, kind)
        self.rafts = [(x, y, RAFT_W, RAFT_H, "station") for (x, y, _l) in stations]
        self.rafts += [(x, y, TICKET_W, TICKET_H, "board") for (x, y, _l) in ulabels]
        self.rafts += [(j[0], j[1], TICKET_W, TICKET_H, "board") for j in jlabels]
        # boulders: along the banks, and in the rapids
        self.rocks = []
        for i in range(150):                                         # clusters of boulders along the banks
            ch = 1 + i % NROW
            xl, xr = reach_x(ch)
            xc = xl + (xr - xl) * _hash(i * 3.1 + 1.7)
            side = 1 if _hash(i * 7.7) > 0.5 else -1
            for j in range(1 + int(5 * _hash(i * 1.9))):
                xx = xc + 420 * (_hash(i * 11 + j * 3.3) - 0.5)
                yy = row_y(ch) + side * (RIVER_H / 2 + 40 - 200 * _hash(i * 5.3 + j)) + self.wobble(ch, xx, side)
                self.rocks.append((xx, yy, 40 + 110 * _hash(i * 9.1 + j * 2.2), _hash(i * 2.9 + j)))
        self.outcrops = []                                           # granite outcrops and clearings in the forest
        for i in range(120):
            xx = l + (r - l) * _hash(i * 6.17 + 0.4)
            yy = t + (b - t) * _hash(i * 8.31 + 0.9)
            self.outcrops.append((xx, yy, 300 + 900 * _hash(i * 3.9), _hash(i * 4.7)))
        for i in range(70):
            xx = RAPIDS[0] + (RAPIDS[1] - RAPIDS[0]) * _hash(i * 4.4 + 0.3)
            yy = (-1 if i % 2 else 1) * (980 + 260 * _hash(i * 6.6))
            if abs(xx - 3 * CX) < RAFT_W / 2 + 120 and abs(yy) < RAFT_H / 2 + 200:
                continue
            self.rocks.append((xx, yy, 60 + 150 * _hash(i * 8.8), _hash(i * 1.3)))
        # reeds along the banks
        self.reeds = []
        for i in range(900):
            ch = 1 + i % NROW
            xl, xr = reach_x(ch)
            xx = xl + (xr - xl) * _hash(i * 1.37 + 0.11)
            side = 1 if _hash(i * 3.3) > 0.5 else -1
            yy = row_y(ch) + side * (RIVER_H / 2 - 30 + 120 * _hash(i * 2.2)) + self.wobble(ch, xx, side)
            self.reeds.append((xx, yy, _hash(i * 5.5)))
        # flow streaks: per reach, lanes (dy, width, alpha, dash on, dash off, speed factor)
        self.lanes = []
        for i in range(34):
            dy = -RIVER_H / 2 + 90 + (RIVER_H - 180) * _hash(i * 2.71 + 0.5)
            self.lanes.append((dy, 5 + 10 * _hash(i * 3.3), 0.07 + 0.12 * _hash(i * 4.4), 300 + 900 * _hash(i * 5.5),
                               500 + 1600 * _hash(i * 6.6), 0.7 + 0.6 * _hash(i * 7.7)))
        # drifting logs: per reach, in the outer lanes (outside the rafts)
        self.drift = []
        for ch in range(1, NROW + 1):
            for k in range(7):
                side = 1 if k % 2 else -1
                self.drift.append((ch, side * (1110 + 90 * _hash(ch * 11 + k)), _hash(ch * 13.1 + k * 3.7),
                                   0.35 + 0.25 * _hash(ch * 17 + k), 360 + 160 * _hash(ch * 19 + k)))

    @staticmethod
    def wobble(ch, x, side):
        """the bank's offset (world px) at x on reach ch (side -1 = top bank, +1 = bottom bank): low hills of 0-170 px,
        tapering to 0 at the bends (so the reach meets its bend's circle)"""
        h = ch * 7.13 + (0 if side < 0 else 3.71)
        v = (math.sin(x / 2300.0 + h * 5.1) * 0.55 + math.sin(x / 970.0 + h * 2.3) * 0.30 + math.sin(x / 410.0 + h) * 0.15)
        taper = 1.0
        for xb in (XB_R, XB_L):
            d_ = abs(x - xb)
            taper = min(taper, clamp((d_ - 500.0) / 2200.0))
        return 150.0 * v * taper

    def _reach_path(self, ch, xl, xr, y):
        p = skia.Path()
        n = int((xr - xl) // 150) + 1
        xs = [xl + (xr - xl) * i / n for i in range(n + 1)]
        p.moveTo(xs[0], y - RIVER_H / 2 + self.wobble(ch, xs[0], -1))
        for x in xs[1:]:
            p.lineTo(x, y - RIVER_H / 2 + self.wobble(ch, x, -1))
        for x in reversed(xs):
            p.lineTo(x, y + RIVER_H / 2 + self.wobble(ch, x, 1))
        p.close()
        return p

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
        c.drawRect(rect, paint(LAND_DK, 1.0))
        if not _rect_hit(rect, self.rect):
            return
        r2 = skia.Rect.MakeLTRB(max(rect.left(), self.rect.left()), max(rect.top(), self.rect.top()),
                                min(rect.right(), self.rect.right()), min(rect.bottom(), self.rect.bottom()))
        far = k <= cs * 1.02
        if not far:
            c.save(); c.clipRect(r2, skia.ClipOp.kIntersect, True)
            self._static(c, res, r2, k)
            if t is not None:
                self._live(c, res, r2, t)
            c.restore()
        else:
            key = ("river", id(self))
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
        self._edge_fade(c, rect)

    def _edge_fade(self, c, rect):
        """the world fades into the dark forest at its edges"""
        R = self.rect
        m = 2200.0
        for (x0, y0, x1, y1, ex) in ((R.left(), R.top(), R.left() + m, R.bottom(), (R.left(), 0, R.left() + m, 0)),
                                     (R.right() - m, R.top(), R.right(), R.bottom(), (R.right(), 0, R.right() - m, 0)),
                                     (R.left(), R.top(), R.right(), R.top() + m, (0, R.top(), 0, R.top() + m)),
                                     (R.left(), R.bottom() - m, R.right(), R.bottom(), (0, R.bottom(), 0, R.bottom() - m))):
            E_ = skia.Rect.MakeLTRB(x0, y0, x1, y1)
            if _rect_hit(rect, E_):
                c.drawRect(E_, _vgrad(ex[0], ex[1], ex[2], ex[3], [(10, 14, 12, 0.92), (10, 14, 12, 0.0)]))

    def _static(self, c, res, rect, k):
        R = self.rect
        _tile(c, forest_tex(), rect, 3600.0, skia.Paint(), off=(R.left(), R.top()))
        # evening light: a warm pool from the top left, cooler and darker to the bottom right
        g = skia.GradientShader.MakeRadial(skia.Point(R.left() + R.width() * 0.25, R.top() + R.height() * 0.15),
                                           max(R.width(), R.height()) * 0.75,
                                           [skia.Color(255, 214, 150, 30), skia.Color(0, 0, 0, 0), skia.Color(0, 0, 20, 90)],
                                           [0.0, 0.5, 1.0])
        gp = skia.Paint(); gp.setShader(g); c.drawRect(rect, gp)
        for b in self.buildings:
            self._building(c, res, rect, *b)
        # clearings (moss) and granite outcrops in the forest
        for (xx, yy, rr, h) in self.outcrops:
            if xx + rr < rect.left() or xx - rr > rect.right() or yy + rr < rect.top() or yy - rr > rect.bottom():
                continue
            col = (88, 98, 62) if h < 0.6 else (122, 116, 106)
            c.drawOval(skia.Rect.MakeXYWH(xx - rr, yy - rr * 0.6, 2 * rr, 1.2 * rr), paint(col, 0.55, blur=rr * 0.35))
        # the banks: a soft shore of granite, sand and gravel along the water's edge
        c.drawPath(self.river, paint((0, 0, 0), 0.30, stroke=900, blur=120))
        c.save(); c.clipPath(self.river, skia.ClipOp.kDifference, True)
        c.saveLayer(rect, None)
        bp = paint(_shade(GRANITE, 0.78), 1.0, stroke=560, blur=70); bp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(self.river, bp)
        gpm = skia.Paint(); gpm.setBlendMode(skia.BlendMode.kSrcIn)
        c.save(); c.clipRect(rect)
        _tile(c, granite_tex(), rect, 1200.0, gpm, off=(R.left(), R.top()))
        c.restore()
        c.restore()
        c.drawPath(self.river, paint((170, 156, 128), 0.40, stroke=120, blur=30))
        c.restore()
        # the water
        c.save(); c.clipPath(self.river, skia.ClipOp.kIntersect, True)
        _tile(c, water_tex(), rect, 1400.0, skia.Paint(), off=(R.left(), R.top()))
        sh = paint(WATER_SH, 0.75, stroke=380, blur=90)
        c.drawPath(self.river, sh)
        self._rapids_static(c, rect)
        c.restore()
        for (xx, yy, rr, h) in self.rocks:
            if xx + rr < rect.left() or xx - rr > rect.right() or yy + rr < rect.top() or yy - rr > rect.bottom():
                continue
            pth = skia.Path()
            for j in range(9):
                ang = j / 9 * 2 * math.pi
                rj = rr * (0.75 + 0.35 * _hash(h * 31 + j))
                px_, py_ = xx + math.cos(ang) * rj * 1.15, yy + math.sin(ang) * rj * 0.8
                (pth.moveTo if j == 0 else pth.lineTo)(px_, py_)
            pth.close()
            q = skia.Path(pth); q.offset(rr * 0.22, rr * 0.30)
            c.drawPath(q, paint((0, 0, 0), 0.40, blur=rr * 0.25))
            col = _shade(GRANITE, 0.78 + 0.25 * h)
            c.drawPath(pth, _vgrad(xx - rr, yy - rr, xx + rr, yy + rr, [_shade(col, 1.2), col, _shade(col, 0.55)]))
        if k > 0.04:
            for (xx, yy, h) in self.reeds:
                if not (rect.left() - 100 < xx < rect.right() + 100 and rect.top() - 100 < yy < rect.bottom() + 100):
                    continue
                for j in range(4):
                    ang = -0.6 + 1.2 * _hash(h * 50 + j)
                    ln = 70 + 80 * _hash(h * 70 + j)
                    c.drawLine(xx + j * 14, yy, xx + j * 14 + math.sin(ang) * ln, yy - math.cos(ang) * ln * 0.4,
                               paint((150, 150, 80) if j % 2 else (110, 120, 60), 0.75, stroke=6))
        for (x, y, w, h, kind) in self.rafts:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - w / 2 - 300, y - h / 2 - 200, w + 600, h + 500)):
                draw_raft(c, x, y, w, h, kind)
        for (x, y, num, title, sub, _l) in self.jlabels:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - TICKET_W / 2, y - TICKET_H / 2, TICKET_W, TICKET_H)):
                self._jboard(c, res, x, y, num, title, sub)
        if self.legend and _rect_hit(rect, self.legend_rect.makeOutset(200, 200)):
            L = self.legend_rect
            c.drawRoundRect(L.makeOffset(24, 36), 40, 40, paint((0, 0, 0), 0.5, blur=30))
            c.drawRoundRect(L, 40, 40, paint((232, 226, 208), 0.97))
            c.drawRoundRect(L.makeInset(24, 24), 26, 26, paint((60, 56, 50), 0.6, stroke=8))
            sz = min(190, kit.fit(res, self.legend, L.width() - 300, "cond", 0.05))
            draw_text(c, res, self.legend, L.centerX(), L.centerY() + sz * 0.34, sz, "cond", (40, 36, 32), 0.95, 0.05, "center")

    def _rapids_static(self, c, rect):
        x0, x1 = RAPIDS
        if rect.right() < x0 or rect.left() > x1 or rect.top() > RIVER_H / 2 or rect.bottom() < -RIVER_H / 2:
            return
        for i in range(120):
            xx = x0 + (x1 - x0) * _hash(i * 1.91 + 0.2)
            yy = -RIVER_H / 2 + 60 + (RIVER_H - 120) * _hash(i * 2.83 + 0.7)
            if abs(xx - 3 * CX) < RAFT_W / 2 + 60 and abs(yy) < RAFT_H / 2 + 60:
                continue
            ln = 200 + 700 * _hash(i * 3.7)
            c.drawLine(xx, yy, xx + ln, yy + 30 * (_hash(i * 9.1) - 0.5), paint(FOAM, 0.16 + 0.2 * _hash(i * 4.9), stroke=10 + 26 * _hash(i * 6.1), blur=6))

    def _live(self, c, res, rect, t):
        """flowing streaks and drifting logs (time-dependent)"""
        c.save(); c.clipPath(self.river, skia.ClipOp.kIntersect, True)
        for (ch, rr) in self.reaches:
            if not _rect_hit(rect, rr):
                continue
            y = row_y(ch)
            d = 1 if ch % 2 == 1 else -1
            xa, xb = max(rr.left(), rect.left() - 2000), min(rr.right(), rect.right() + 2000)
            for (dy, wd, al, on, off, sp) in self.lanes:
                yy = y + dy
                if yy < rect.top() - 50 or yy > rect.bottom() + 50:
                    continue
                rap = ch == 1 and RAPIDS[0] - 800 < (xa + xb) / 2 < RAPIDS[1] + 800
                p = paint(FOAM if rap else WATER_HI, (al * 2.2 if rap else al), stroke=wd * (1.6 if rap else 1.0))
                p.setStrokeCap(skia.Paint.kRound_Cap)
                ph = (-d * FLOW * sp * (2.2 if rap else 1.0) * t) % (on + off)
                p.setPathEffect(skia.DashPathEffect.Make([on, off], ph))
                if d > 0:
                    c.drawLine(rr.left(), yy, xb, yy, p)
                else:
                    c.drawLine(rr.right(), yy, xa, yy, p)
        for (ch, xc, yc, side) in self.bends:
            Rb = skia.Rect.MakeLTRB(xc - BEND_R1, yc - BEND_R1, xc + BEND_R1, yc + BEND_R1)
            if not _rect_hit(rect, Rb):
                continue
            for (dy, wd, al, on, off, sp) in self.lanes[:18]:
                rad = RY / 2 + dy * (1 if side > 0 else -1)
                if rad <= BEND_R0 + 40 or rad >= BEND_R1 - 40:
                    continue
                pth = skia.Path()
                pth.addArc(skia.Rect.MakeLTRB(xc - rad, yc - rad, xc + rad, yc + rad), -90 if side > 0 else -90, 180 if side > 0 else -180)
                p = paint(WATER_HI, al, stroke=wd)
                ph = (-FLOW * sp * t) % (on + off)
                p.setPathEffect(skia.DashPathEffect.Make([on, off], ph))
                c.drawPath(pth, p)
        for (ch, dy, u, sp, ln) in self.drift:
            xl, xr = reach_x(ch)
            span = xr - xl
            d = 1 if ch % 2 == 1 else -1
            pos = (u * span + FLOW * sp * t) % span
            xx = xl + pos if d > 0 else xr - pos
            yy = row_y(ch) + dy
            if not (rect.left() - 600 < xx < rect.right() + 600 and rect.top() - 600 < yy < rect.bottom() + 600):
                continue
            c.save(); c.translate(xx, yy); c.rotate(90 + 8 * math.sin(t * 0.7 + u * 20))
            draw_log(c, 0, 0, ln, 54)
            c.restore()
        c.restore()

    def _jboard(self, c, res, x, y, num, title, sub):
        R = skia.Rect.MakeXYWH(x - TICKET_W / 2, y - TICKET_H / 2, TICKET_W, TICKET_H)
        draw_text(c, res, num, R.left() + 300, y + 260, 640, "sten", (40, 34, 30), 0.92, 0.0, "left")
        tx = R.left() + 300 + kit.text_width(res, num, 640, "sten", 0.0) + 130
        wmax = R.right() - 220 - tx
        s1 = min(190, kit.fit(res, title, wmax, "cond", 0.03))
        draw_text(c, res, title, tx, y + 20, s1, "cond", INK, 0.95, 0.03, "left")
        s2 = min(110, kit.fit(res, sub, wmax, "cond", 0.06))
        draw_text(c, res, sub, tx, y + 210, s2, "cond", MUTE, 0.95, 0.06, "left")

    def _building(self, c, res, rect, kind, x, y, w, h, rot=0.0):
        """a building on the bank seen from above (decoration): a pitched roof with a ridge, a chimney or a yard"""
        if not _rect_hit(rect, skia.Rect.MakeXYWH(x - w, y - h, 2 * w, 2 * h)):
            return
        c.save(); c.translate(x, y); c.rotate(rot)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.drawRect(R.makeOffset(60, 90), paint((0, 0, 0), 0.45, blur=50))
        roof = {"mill": (96, 92, 90), "works": (118, 110, 100), "shed": (130, 124, 112), "factory": (150, 152, 150)}[kind]
        c.drawRect(R, _vgrad(0, -h / 2, 0, h / 2, [_shade(roof, 1.18), _shade(roof, 1.0), _shade(roof, 0.72)], [0.0, 0.5, 1.0]))
        c.drawLine(-w / 2, 0, w / 2, 0, paint(_shade(roof, 0.55), 0.9, stroke=10))
        for i in range(1, int(w // 220)):
            xx = -w / 2 + i * 220
            c.drawLine(xx, -h / 2, xx, h / 2, paint(_shade(roof, 0.82), 0.5, stroke=5))
        if kind in ("mill", "works"):
            c.drawRect(skia.Rect.MakeXYWH(w * 0.28, -h * 0.40, 120, 120), paint((70, 50, 40), 1.0))
            c.drawCircle(w * 0.28 + 60, -h * 0.40 + 60, 36, paint((20, 16, 14), 1.0))
        c.restore()


# ===================================================================== generic items (from L032, recoloured)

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
    """Lets an old cluster sink back into the bolt: the plain board drawn over a world rect at `strength`; t_out lifts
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


# ====================================================================== the turn's tickets

class Flash(Item):
    """A ticket is struck: a soft flash over it, a pink ring that grows and fades, a small shake (sound "stamp").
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
        p = paint((255, 246, 236), self.flash * fl); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawRect(r, p)
        s = 1 + 0.12 * ease_out_cubic(u)
        rr = skia.Rect.MakeXYWH(self.x - self.w * s / 2, self.y - self.h * s / 2, self.w * s, self.h * s)
        c.drawRect(rr, paint(ACCENT, 0.7 * fl, stroke=22))


class PaintMark(Item):
    """The chapter's payoff STAMPED onto its U ticket at t_in (the ink goes on left -> right, line by line): a small
    kicker, the line, and the accent line in rani pink. PaintMark(x, y, t_in, kicker, line, accent)"""
    z = 64

    def __init__(self, x, y, t_in, kicker="", line="", accent="", t_out=None, sfx=True, dur=0.55):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.kicker, self.line, self.accent, self.dur = x, y, kicker, line, accent, dur
        self.w = TICKET_W - 640

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - TICKET_W, self.y - TICKET_H, TICKET_W * 2, TICKET_H * 2)

    def cues(self):
        return [("stamp", self.t_in, 0.5, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.02, 3, 0.18)]

    def _sizes(self, res):
        return (130, min(180, kit.fit(res, self.line, self.w, "cond", 0.02)),
                min(200, kit.fit(res, self.accent, self.w, "sten", 0.03)))

    def _cx(self):
        return self.x + 120

    def texts_for_check(self, res):
        s0, s1, s2 = self._sizes(res)
        return [(self.kicker, s0, "cond", (self._cx(), self.y - 330)), (self.line, s1, "cond", (self._cx(), self.y + 40)),
                (self.accent, s2, "sten", (self._cx(), self.y + 380))]

    def draw(self, c, res, t):
        f = self.fade(t)
        if f <= 0 or t < self.t_in:
            return
        s0, s1, s2 = self._sizes(res)
        cx = self._cx()
        rows = [(self.kicker, s0, "cond", MUTE, self.y - 330, 0.12, 0.0),
                (self.line, s1, "cond", INK, self.y + 40, 0.02, 0.12),
                (self.accent, s2, "sten", ACCENT_DEEP, self.y + 380, 0.03, 0.30)]
        for (txt, sz, font, rgb, yb, tr, dly) in rows:
            u = ease_in_out(ramp(t, self.t_in + dly, self.dur))
            if u <= 0 or not txt:
                continue
            w = kit.text_width(res, txt, sz, font, tr)
            x0 = cx - w / 2
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - 40, yb - sz * 1.2, x0 - 40 + (w + 80) * u, yb + sz * 0.4))
            draw_text(c, res, txt, cx, yb, sz, font, rgb, f, tr, "center")
            c.restore()


class NumeralLit(Item):
    """A J ticket's numeral is re-inked RANI PINK as the next chapter starts (a small flash, a ring).
    NumeralLit(x, y, t_in, numeral) (x, y = the ticket's centre)."""
    z = 64

    def __init__(self, x, y, t_in, numeral, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.numeral = x, y, numeral

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - TICKET_W, self.y - TICKET_H, TICKET_W * 2, TICKET_H * 2)

    def cues(self):
        return [("pop", self.t_in, 0.45, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.15)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - TICKET_W / 2, self.y - TICKET_H / 2, TICKET_W, TICKET_H)
        draw_text(c, res, self.numeral, R.left() + 300, self.y + 260, 640, "sten", ACCENT_DEEP, a, 0.0, "left")
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            c.drawRect(R.makeOutset(60 + 160 * (1 - fl), 60 + 160 * (1 - fl)), paint(ACCENT_LT, 0.55 * fl, stroke=22))


# ====================================================================== documents

class SpeechPage(Item):
    """A printed speech page (a RECREATION quoting only published words): off-white paper, a small header (the
    occasion and date), grey rows standing in for the rest of the page (never filler words), the real sentences set in
    `lines` (wrapped by the caller) starting at row `at`, each line highlighted in pale pink at its own time
    (hi = [(line_index, t), ...], swept left -> right). (x, y) = centre; w x h; rot (degrees). footer = RECREATION + source.
    SpeechPage(x, y, w, h, t_in, lines, size=80, header='', footer='', hi=(), at=2, rows=9, rot=0)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, lines, size=80, header="", footer="", hi=(), at=2, rows=9, rot=0.0,
                 lead=1.62, hsize=66, t_out=None, z=None, sfx=True, hi_dur=0.4, font="serif"):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.size = x, y, w, h, list(lines), size
        self.header, self.footer, self.hi, self.at, self.rows, self.rot = header, footer, list(hi), at, rows, rot
        self.lead, self.hs, self.hi_dur, self.font = lead, hsize, hi_dur, font

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - m, self.y - m, 2 * m, 2 * m)

    def cues(self):
        return [("pencil", t, 0.3, {}) for (_, t) in self.hi] if self.sfx else []

    def _L(self):
        return -self.w / 2 + self.w * 0.09

    def row_y(self, i):
        top = -self.h / 2 + (self.hs * 3.6 if self.header else self.size * 1.6)
        return top + i * self.lead * self.size

    def line_xy(self, i):
        """world point of the start (baseline) of set line i (for marks)"""
        lx, ly = self._L(), self.row_y(self.at + i)
        r = math.radians(self.rot)
        return (self.x + lx * math.cos(r) - ly * math.sin(r), self.y + lx * math.sin(r) + ly * math.cos(r))

    def texts_for_check(self, res):
        out = []
        L = self._L()
        if self.header:
            w = kit.text_width(res, self.header, self.hs, "cond", 0.06)
            out.append((self.header, self.hs, "cond", (self.x + L + w / 2, self.y - self.h / 2 + self.hs * 1.9)))
        for i, s in enumerate(self.lines):
            if s is None:                                   # (stage 3) a grey row inside the set block
                continue
            w = kit.text_width(res, s, self.size, self.font, 0.0)
            out.append((s, self.size, self.font, (self.x + L + w / 2, self.y + self.row_y(self.at + i))))
        if self.footer:
            w = kit.text_width(res, self.footer, self.hs, "cond", 0.05)
            out.append((self.footer, self.hs, "cond", (self.x + L + w / 2, self.y + self.h / 2 - self.hs * 0.9)))
        return out

    def _paper(self, c, R, a):
        """the sheet itself (a subclass may draw another paper: Clipping)"""
        c.drawRect(R.makeOffset(22, 34), paint((0, 0, 0), 0.35 * a, blur=26))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((150, 140, 120), 0.5 * a, stroke=4))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        self._paper(c, R, a)
        L = self._L()
        Rr = self.w / 2 - self.w * 0.09
        if self.header:
            draw_text(c, res, self.header, L, -self.h / 2 + self.hs * 1.9, self.hs, "cond", MUTE, a, 0.06, "left")
            c.drawLine(L, -self.h / 2 + self.hs * 2.5, Rr, -self.h / 2 + self.hs * 2.5, paint(MUTE, 0.4 * a, stroke=4))
        his = {}
        for (i, th) in self.hi:
            his.setdefault(i, th)
        typed = set(range(self.at, self.at + len(self.lines)))
        for r in range(self.rows):
            yb = self.row_y(r)
            if yb > self.h / 2 - self.hs * 2.2:
                break
            if r in typed and self.lines[r - self.at] is not None:
                i = r - self.at
                s = self.lines[i]
                if i in his:
                    u = ease_in_out(ramp(t, his[i], self.hi_dur))
                    if u > 0:
                        wl = kit.text_width(res, s.rstrip(), self.size, self.font, 0.0)
                        c.drawRect(skia.Rect.MakeLTRB(L - 12, yb - self.size * 0.86, L - 12 + (wl + 24) * u, yb + self.size * 0.26),
                                   paint(HILITE, 0.95 * a))
                draw_text(c, res, s, L, yb, self.size, self.font, INK, a, 0.0, "left")
            else:
                ln = (Rr - L) * (0.55 + 0.4 * _hash(r * 7.3 + self.w))
                c.drawRoundRect(skia.Rect.MakeLTRB(L, yb - self.size * 0.46, L + ln, yb - self.size * 0.14), 8, 8,
                                paint((192, 184, 170), 0.85 * a))
        if self.footer:
            draw_text(c, res, self.footer, L, self.h / 2 - self.hs * 0.9, self.hs, "cond", MUTE, a, 0.05, "left")
        c.restore()


class Pins(Item):
    """Two brass tacks holding a print or a page to the deck, at its top edge x ± w * 0.40. Pins(x, y_top, w, t_in)"""
    z = 34

    def __init__(self, x, y_top, w, t_in, t_out=None, z=None, rot=0.0, rgb=None):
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


class Ticket(Item):
    """A small thaan ticket (paper, a printed double rule) laid out pale from t_in and lit at lit_t (a rani-pink edge,
    dark type). (x, y) = centre. Ticket(x, y, w, h, t_in, lit_t, text, size=None, align='left', num=None)"""
    z = 28

    def __init__(self, x, y, w, h, t_in, lit_t, text, size=None, rot=0.0, t_out=None, z=None, sfx=True, align="left",
                 num=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.text, self.rot = x, y, w, h, lit_t, text, rot
        self.size = size or h * 0.5
        self.align, self.num = align, num

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 2, self.w * 2, self.h * 4)

    def cues(self):
        return [("pop", self.lit_t, 0.4, {})] if (self.sfx and self.lit_t is not None) else []

    def _tx(self):
        return -self.w / 2 + (self.h * 1.25 if self.num else 80)

    def _sz(self, res):
        return min(self.size, kit.fit(res, self.text, self.w / 2 - self._tx() - 60, "cond", 0.05))

    def texts_for_check(self, res):
        sz = self._sz(res)
        w = kit.text_width(res, self.text, sz, "cond", 0.05)
        out = [(self.text, sz, "cond", (self.x + self._tx() + w / 2, self.y + sz * 0.30))]
        if self.num:
            out.append((self.num, self.h * 0.62, "sten", (self.x - self.w / 2 + self.h * 0.62, self.y + self.h * 0.20)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(10, 14), paint((0, 0, 0), 0.28 * a, blur=10))
        c.drawRect(R, paint(_mix((226, 218, 200), PAPER, v), a))
        c.drawRect(R.makeInset(16, 16), paint(_mix((176, 164, 146), (92, 64, 50), v), 0.7 * a, stroke=4))
        if v > 0:
            c.drawRect(skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, 34, self.h), paint(ACCENT, a * v))
        trgb = _mix((160, 150, 134), INK, v)
        sz = self._sz(res)
        if self.num:
            draw_text(c, res, self.num, -self.w / 2 + self.h * 0.62, self.h * 0.20, self.h * 0.62, "sten",
                      _mix((160, 150, 134), ACCENT_DEEP, v), a, 0.0, "center")
        draw_text(c, res, self.text, self._tx(), sz * 0.30, sz, "cond", trgb, a, 0.05, "left")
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


def _chalky(p, chalk):
    if chalk:
        p.setPathEffect(skia.DiscretePathEffect.Make(16, 2.6, 11))
    return p


class Rule(Item):
    """A straight line that draws on from a to b. Rule((x0, y0), (x1, y1), t_in, dur=0.5, width=12, rgb=INK, dash=None)"""
    z = 60

    def __init__(self, a, b, t_in, dur=0.5, width=12, rgb=None, dash=None, t_out=None, z=None, sfx=False, chalk=False):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.dur, self.wd, self.dash, self.chalk = a, b, dur, width, dash, chalk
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
        else:
            _chalky(p, self.chalk)
        c.drawLine(x0, y0, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, p)


class Arrow(Rule):
    """A Rule with an arrowhead at b (Teko has no arrow glyph).  Arrow((x0, y0), (x1, y1), t_in, dur=0.5, width=14, head=70)"""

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

    def __init__(self, x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=ACCENT, t_out=None, z=None, sfx=True):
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
    """A chalk ring (stroke) drawn on clockwise from 12 o'clock over dur. Ring(x, y, r, t_in, width=10, rgb=ACCENT)"""
    z = 20

    def __init__(self, x, y, r, t_in, width=10, rgb=ACCENT, dur=0.01, dash=None, ry=None, t_out=None, z=None, sfx=False,
                 chalk=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.wd, self.rgb, self.dur, self.dash, self.chalk = x, y, r, width, rgb, dur, dash, chalk
        self.ry = ry or r

    def bounds(self, res):
        R = max(self.r, self.ry) + self.wd + 100
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t) * min(1.0, ramp(t, self.t_in, 0.15) * 1.5)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        else:
            _chalky(p, self.chalk)
        R = skia.Rect.MakeLTRB(self.x - self.r, self.y - self.ry, self.x + self.r, self.y + self.ry)
        path = skia.Path(); path.addArc(R, -90, 359.9 * u)
        c.drawPath(path, p)


class Loop(Item):
    """A rounded rectangle drawn on clockwise from the top-left over dur. Loop(x0, y0, x1, y1, t_in, radii, width, rgb, dur)"""
    z = 20

    def __init__(self, x0, y0, x1, y1, t_in, radii=(60, 60, 60, 60), width=14, rgb=ACCENT, dur=0.5, dash=None,
                 t_out=None, z=None, sfx=False, chalk=True):
        super().__init__(t_in, t_out, z, sfx)
        self.r = (x0, y0, x1, y1)
        self.radii, self.wd, self.rgb, self.dur, self.dash, self.chalk = radii, width, rgb, dur, dash, chalk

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
        else:
            _chalky(p, self.chalk)
        c.drawPath(partial_path(self.path(), u), p)


class Ping(Item):
    """A pink pulse from a point (something lands): two expanding rings. Ping(x, y, t_in, r=260, rings=2)"""
    z = 48

    def __init__(self, x, y, t_in, r=260, rings=2, t_out=None, z=None, sfx=True, rgb=ACCENT):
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
    """A drawn tick mark. Check(x, y, size, t_in, rgb=ACCENT, width=None, dur=0.25)"""
    z = 50

    def __init__(self, x, y, size, t_in, rgb=ACCENT, width=None, dur=0.25, t_out=None, z=None, sfx=False):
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
    """A pen strike through a word, drawn on left -> right. Strike(x0, x1, y, t_in, width=14, rgb=INK)"""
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


# ====================================================================== stage-1 items of THE RIVER

class DocPage(SpeechPage):
    """A printed page (a RECREATION quoting only published words): a memo, a study, an article. Same arguments as
    SpeechPage (serif type, violet-tint highlights)."""


class LogBoom(Item):
    """ONE LOG = a stated unit. n logs (fractional: the last is cut to its fraction) lying side by side ACROSS the deck in
    bundles of ten (two rope lashings round each bundle), one size and one pitch. Laid out pale (ghost outlines) from
    t_in; the logs fill in from fill_t over fill_dur (left to right; fill_dur=0: all at once); mark=(k0, k1, t) paints
    the ends of logs k0..k1 violet at t (timber-marking paint). (x, y) = LEFT edge, centre line.
    LogBoom(x, y, n, t_in, fill_t=None, fill_dur=0.6, pitch=29, d=25, length=300, bgap=22, ghost=True)"""
    z = 26

    def __init__(self, x, y, n, t_in, fill_t=None, fill_dur=0.6, pitch=29.0, d=25.0, length=300.0, bgap=22.0,
                 ghost=True, marks=(), t_out=None, z=None, sfx=True, faint=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.pitch, self.d, self.length, self.bgap = x, y, n, pitch, d, length, bgap
        self.fill_t = t_in if fill_t is None else fill_t
        self.fill_dur, self.ghost, self.marks = fill_dur, ghost, list(marks)
        self.faint = faint                                         # (stage 2) unfilled logs drawn as faint logs at this alpha

    def x_at(self, k):
        """centre x of log k (0-based; k may be fractional for an edge)"""
        return self.x + self.d / 2 + k * self.pitch + int(k // 10) * self.bgap

    def width(self):
        return self.x_at(max(0.0, math.ceil(self.n) - 1)) + self.d / 2 - self.x

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - self.length, self.width() + 400, self.length * 2)

    def cues(self):
        return [("logs", self.fill_t, 0.5, {"dur": self.fill_dur})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        N = math.ceil(self.n - 1e-9)
        shown = N if self.fill_dur <= 0 else (self.n * clamp((t - self.fill_t) / self.fill_dur) if t >= self.fill_t else 0)
        if t < self.fill_t:
            shown = 0
        for kb in range(0, N, 10):                                   # the bundles' ghost ropes and frames
            k1 = min(N, kb + 10) - 1
            xa, xb = self.x_at(kb) - self.d / 2 - 10, self.x_at(k1) + self.d / 2 + 10
            full = shown >= min(self.n, kb + 10) - 1e-6
            for ry in (-self.length * 0.28, self.length * 0.28):
                if full:
                    c.drawLine(xa - 6, self.y + ry, xb + 6, self.y + ry, paint((0, 0, 0), 0.25 * a, stroke=14, blur=4))
            if self.ghost and not full:
                c.drawRoundRect(skia.Rect.MakeLTRB(xa, self.y - self.length / 2 - 8, xb, self.y + self.length / 2 + 8),
                                12, 12, paint(GHOST, 0.35 * a, stroke=4))
        for k in range(N):
            cut = min(1.0, self.n - k)
            vis = shown - k
            xx = self.x_at(k)
            if vis <= 0:
                if self.faint:
                    draw_log(c, xx, self.y, self.length, self.d, a * self.faint, cut=cut)
                elif self.ghost:
                    draw_log(c, xx, self.y, self.length, self.d, a, cut=cut, ghost=True)
                continue
            ap = a * clamp(vis * 1.0) if self.fill_dur > 0 else a
            if self.faint:
                ap = a * (self.faint + (1 - self.faint) * clamp(vis * 1.0))
            draw_log(c, xx, self.y, self.length, self.d, ap, cut=cut)
            for (k0, k1, tm) in self.marks:
                if k0 <= k <= k1 and t >= tm:
                    u = ramp(t, tm + 0.02 * (k - k0), 0.2)
                    L = self.length * cut
                    for cy in (self.y + self.length / 2 - L + self.d * 0.42, self.y + self.length / 2 - self.d * 0.42):
                        c.drawOval(skia.Rect.MakeXYWH(xx - self.d * 0.46, cy - self.d * 0.34, self.d * 0.92, self.d * 0.68),
                                   paint(ACCENT, 0.92 * ap * u))
        for kb in range(0, N, 10):                                   # rope lashings over full bundles
            k1 = min(N, kb + 10) - 1
            if shown < min(self.n, kb + 10) - 1e-6:
                continue
            xa, xb = self.x_at(kb) - self.d / 2 - 8, self.x_at(k1) + self.d / 2 + 8
            for ry in (-self.length * 0.28, self.length * 0.28):
                c.drawLine(xa, self.y + ry, xb, self.y + ry, paint(ROPE, 0.95 * a, stroke=11))
                c.drawLine(xa, self.y + ry - 3, xb, self.y + ry - 3, paint(_shade(ROPE, 1.25), 0.6 * a, stroke=3))


def draw_candybar(c, x, y, w, h, body=(52, 52, 54), screen=(170, 182, 160), a=1.0, lit=0.0):
    """a GENERIC candybar phone (no real model): a rounded body, a small screen, a 3 x 4 keypad of dots"""
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    c.drawRoundRect(R.makeOffset(w * 0.08, h * 0.06), w * 0.3, w * 0.3, paint((0, 0, 0), 0.30 * a, blur=w * 0.12))
    bc = _mix(body, ACCENT, lit)
    c.drawRoundRect(R, w * 0.3, w * 0.3, paint(bc, a))
    S = skia.Rect.MakeXYWH(x - w * 0.34, y - h * 0.36, w * 0.68, h * 0.30)
    c.drawRoundRect(S, w * 0.06, w * 0.06, paint(_mix(screen, (232, 222, 252), lit), a))
    for i in range(3):
        for j in range(4):
            c.drawCircle(x + (i - 1) * w * 0.24, y + h * 0.08 + j * h * 0.095, w * 0.07, paint(_mix((150, 150, 152), (236, 226, 255), lit), a))


class PhoneRow(Item):
    """n GENERIC candybar phones in a grid (no real model), the first k lit violet one by one from lit_t (each 0.08 s).
    (x, y) = centre. PhoneRow(x, y, n, k, t_in, lit_t, w=80, h=170, gap=40, cols=None)"""
    z = 26

    def __init__(self, x, y, n, k, t_in, lit_t, w=80.0, h=170.0, gap=40.0, cols=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.k, self.lit_t, self.w, self.h, self.gap = x, y, n, k, lit_t, w, h, gap
        self.cols = cols or n

    def _pos(self, i):
        rows = math.ceil(self.n / self.cols)
        r, cc = divmod(i, self.cols)
        W = self.cols * self.w + (self.cols - 1) * self.gap
        H = rows * self.h + (rows - 1) * self.gap
        return (self.x - W / 2 + self.w / 2 + cc * (self.w + self.gap), self.y - H / 2 + self.h / 2 + r * (self.h + self.gap))

    def bounds(self, res):
        W = self.cols * (self.w + self.gap) + 200
        return skia.Rect.MakeXYWH(self.x - W / 2, self.y - 1200, W, 2400)

    def cues(self):
        return [("tick", self.lit_t + 0.08 * i, 0.25, {}) for i in range(self.k)] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for i in range(self.n):
            x, y = self._pos(i)
            lit = ramp(t, self.lit_t + 0.08 * i, 0.2) if i < self.k else 0.0
            draw_candybar(c, x, y, self.w, self.h, a=a * (0.55 + 0.45 * max(lit, 0.0 if i < self.k else 0.6)), lit=lit)


class Plank(Item):
    """a loose painted plank lying on the deck, one word or two stencilled on it in black (and an optional small sub);
    pale until lit_t (then dark type and a violet end stripe). move=(t, dur, dx, dy) slides it. (x, y) = centre.
    Plank(x, y, w, h, t_in, text, sub='', lit_t=None, size=None, rot=0.0, font='cond')"""
    z = 26

    def __init__(self, x, y, w, h, t_in, text, sub="", lit_t=None, size=None, rot=0.0, font="cond", move=None,
                 t_out=None, z=None, sfx=True, sub_size=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.text, self.sub, self.lit_t, self.rot, self.font = x, y, w, h, text, sub, lit_t, rot, font
        self.size = size or h * 0.42
        self.sub_size = sub_size or self.size * 0.48
        self.move = move

    def _xy(self, t):
        if not self.move:
            return self.x, self.y
        tm, dur, dx, dy = self.move
        u = ease_in_out(ramp(t, tm, dur))
        return self.x + dx * u, self.y + dy * u

    def bounds(self, res):
        dx, dy = (self.move[2], self.move[3]) if self.move else (0, 0)
        return skia.Rect.MakeLTRB(min(self.x, self.x + dx) - self.w, min(self.y, self.y + dy) - self.h * 2,
                                  max(self.x, self.x + dx) + self.w, max(self.y, self.y + dy) + self.h * 2)

    def cues(self):
        out = []
        if self.sfx and self.lit_t is not None:
            out.append(("plank", self.lit_t, 0.35, {}))
        if self.sfx and self.move:
            out.append(("slide", self.move[0], 0.4, {}))
        return out

    def _sz(self, res):
        return min(self.size, kit.fit(res, self.text, self.w - 160, self.font, 0.04))

    def texts_for_check(self, res):
        x, y = self._xy(1e9)
        sz = self._sz(res)
        out = [(self.text, sz, self.font, (x, y + (sz * 0.30 if not self.sub else -self.h * 0.06)))]
        if self.sub:
            out.append((self.sub, min(self.sub_size, kit.fit(res, self.sub, self.w - 140, "cond", 0.05)), "cond", (x, y + self.h * 0.30)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        x, y = self._xy(t)
        c.save(); c.translate(x, y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(18, 26), paint((0, 0, 0), 0.32 * a, blur=16))
        pp = skia.Paint(); pp.setAlphaf(a)
        c.save(); c.clipRect(R)
        _tile(c, pine_tex(), R, 900.0, pp, off=(R.left() + 61, R.top() + 13))
        c.drawRect(R, paint((255, 248, 230), 0.22 * a))
        c.restore()
        c.drawRect(R, paint(_shade(PINE_DK, 0.75), 0.8 * a, stroke=6))
        if v > 0:
            c.drawRect(skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, 30, self.h), paint(ACCENT, a * v))
        trgb = _mix(DIMTXT, INK, v)
        sz = self._sz(res)
        if self.sub:
            draw_text(c, res, self.text, 0, -self.h * 0.06, sz, self.font, trgb, a, 0.04, "center")
            s2 = min(self.sub_size, kit.fit(res, self.sub, self.w - 140, "cond", 0.05))
            draw_text(c, res, self.sub, 0, self.h * 0.30, s2, "cond", MUTE, a * v, 0.05, "center")   # (hidden until lit)
        else:
            draw_text(c, res, self.text, 0, sz * 0.30, sz, self.font, trgb, a, 0.04, "center")
        c.restore()


def draw_mast(c, x, y, s, rgb=INK, a=1.0):
    """a generic lattice radio mast seen side-on as a line drawing (bottom centre at x, y; height 300 s)"""
    p = paint(rgb, a, stroke=7 * s); p.setStrokeCap(skia.Paint.kRound_Cap)
    h, b = 300 * s, 70 * s
    c.drawLine(x - b, y, x, y - h, p); c.drawLine(x + b, y, x, y - h, p)
    for k in range(1, 4):
        yy = y - h * k / 4.2
        ww = b * (1 - k / 4.2)
        c.drawLine(x - ww, yy, x + ww, yy, p)
        c.drawLine(x - ww, yy, x + ww * 0.6, yy - h / 4.2, paint(rgb, 0.6 * a, stroke=4 * s))
    for k in (1, 2):
        R = skia.Rect.MakeXYWH(x - 40 * s * k, y - h - 40 * s * k, 80 * s * k, 80 * s * k)
        pth = skia.Path(); pth.addArc(R, -60, 120); c.drawPath(pth, paint(rgb, 0.8 * a, stroke=5 * s))
        pth = skia.Path(); pth.addArc(R, 120, 120); c.drawPath(pth, paint(rgb, 0.8 * a, stroke=5 * s))


class NetSketch(Item):
    """a GENERIC network drawn on the deck (an illustration): a phone at each end, masts between, the links drawing on
    one by one from t_link (dash: a call travelling). (x, y) = centre of the base line, w = its width.
    NetSketch(x, y, w, t_in, t_link, masts=3, s=1.0)"""
    z = 26

    def __init__(self, x, y, w, t_in, t_link, masts=3, s=1.0, t_out=None, z=None, sfx=True, rgb=INK):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.t_link, self.masts, self.s, self.rgb = x, y, w, t_link, masts, s, rgb

    def nodes(self):
        n = self.masts + 2
        return [(self.x - self.w / 2 + self.w * i / (n - 1), self.y) for i in range(n)]

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - 600 * self.s, self.w + 600, 900 * self.s)

    def cues(self):
        return [("blip", self.t_link + 0.25 * i, 0.3, {}) for i in range(self.masts + 1)] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        pts = self.nodes()
        s = self.s
        for i, (px, py) in enumerate(pts):
            if i in (0, len(pts) - 1):
                draw_candybar(c, px, py - 90 * s, 70 * s, 150 * s, a=a, lit=ramp(t, self.t_link + (0 if i == 0 else 0.25 * (len(pts) - 1)), 0.2))
            else:
                draw_mast(c, px, py, s, self.rgb, a)
        for i in range(len(pts) - 1):
            u = ease_out_cubic(ramp(t, self.t_link + 0.25 * i, 0.3))
            if u <= 0:
                continue
            (x0, y0), (x1, y1) = pts[i], pts[i + 1]
            ya = y0 - (300 * s if 0 < i else 160 * s)
            yb = y1 - (300 * s if i + 1 < len(pts) - 1 else 160 * s)
            xa, xb = x0 + 50 * s, x1 - 50 * s
            p = paint(ACCENT, a, stroke=12 * s); p.setStrokeCap(skia.Paint.kRound_Cap)
            p.setPathEffect(skia.DashPathEffect.Make([40 * s, 26 * s], -t * 160))
            c.drawLine(xa, ya, xa + (xb - xa) * u, ya + (yb - ya) * u, p)


class RiverMini(Item):
    """A small sketch of THE RIVER itself, inked on the deck: six reaches joined by bends (the film's six chapters,
    downstream = forward in time), a numeral at the start of each reach; reach n lights violet at lit[n]. (x, y) =
    centre; w x h. RiverMini(x, y, w, h, t_in, lit={1: t, ...}, numerals=("I", ..., "VI"))"""
    z = 26

    def __init__(self, x, y, w, h, t_in, lit=None, numerals=("I", "II", "III", "IV", "V", "VI"), t_out=None, z=None,
                 sfx=True, size=110):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit, self.nums, self.size = x, y, w, h, dict(lit or {}), numerals, size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("tick", t, 0.25, {}) for t in self.lit.values()] if self.sfx else []

    def _reach(self, n):
        pitch = self.h / 6
        y = self.y - self.h / 2 + pitch * (n - 0.5)
        x0, x1 = self.x - self.w / 2 + self.size * 1.2, self.x + self.w / 2 - pitch * 0.5
        return (x0, x1, y) if n % 2 == 1 else (x1, x0, y)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        pitch = self.h / 6
        for n in range(1, 7):
            xa, xb, y = self._reach(n)
            v = ramp(t, self.lit[n], 0.3) if n in self.lit else 0.0
            col = _mix(GHOST, ACCENT, v)
            p = paint(col, a, stroke=34 + 10 * v); p.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawLine(xa, y, xb, y, p)
            if n < 6:                                                   # the bend down to the next reach
                xe = xb
                side = 1 if n % 2 == 1 else -1
                R = skia.Rect.MakeXYWH(xe - pitch / 2, y, pitch, pitch)
                pth = skia.Path(); pth.addArc(R, -90 if side > 0 else 90, 180 if side > 0 else 180)
                c.drawPath(pth, paint(_mix(GHOST, ACCENT, min(v, ramp(t, self.lit.get(n + 1, 1e9), 0.3))), a, stroke=34))
            nx = self.x - self.w / 2
            draw_text(c, res, self.nums[n - 1], nx, y + self.size * 0.36, self.size, "sten", _mix(DIMTXT, ACCENT_DEEP, v),
                      a, 0.0, "left")
            # a little raft on the reach
            for k in range(3):
                rx = xa + (xb - xa) * (0.2 + 0.3 * k)
                c.drawRect(skia.Rect.MakeXYWH(rx - 34, y - 16, 68, 32), paint(_mix((214, 196, 156), (250, 238, 255), v), a))


# ====================================================================== stage-2 items of THE RIVER (chapters II-III)

def _rgb_mix_a(c, rgb, a):
    return paint(rgb, max(0.0, min(1.0, a)))


class Spray(Item):
    """A word STENCIL-SPRAYED onto the wood in timber-marking violet: revealed left -> right over dur with a fine overspray
    mist round the letters (deterministic speckles). Reusable (SOLD / KEPT on 2B's planks, NO. 1 in 2C, 'THE PENNY' in
    3A: the finale may draw it again). (x, y) = baseline anchor (align), rot in degrees. Sound "spray".
    Spray(text, x, y, size, t_in, rot=0, rgb=ACCENT_DEEP, font='sten', dur=0.35, align='center', track=0.04, mist=1.0)"""
    z = 64

    def __init__(self, text, x, y, size, t_in, rot=0.0, rgb=ACCENT_DEEP, font="sten", dur=0.35, align="center",
                 track=0.04, mist=1.0, alpha=0.94, plate_from=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.text, self.x, self.y, self.size, self.rot, self.rgb, self.font = text, x, y, size, rot, rgb, font
        self.dur, self.align, self.track, self.mist, self.alpha = dur, align, track, mist, alpha
        self.plate_from = plate_from                               # a stencil plate lies there from this time (lifts at t_in)

    def visible(self, t):
        t0 = self.t_in if self.plate_from is None else min(self.t_in, self.plate_from)
        return t >= t0 - 0.01 and (self.t_out is None or t < self.t_out + 0.6)

    def _plate(self, c, res, t, a):
        """the stencil plate: a thin grey card with the letters cut out (the wood shows through), lifted off at t_in"""
        if self.plate_from is None or t < self.plate_from:
            return
        lift = ramp(t, self.t_in + 0.05, 0.35)
        pa = a * ramp(t, self.plate_from, 0.3) * (1 - lift)
        if pa <= 0:
            return
        w = self._w(res)
        x0 = self._x0(res)
        s = self.size
        R = skia.Rect.MakeLTRB(x0 - s * 0.32, -s * 1.12, x0 + w + s * 0.32, s * 0.34)
        c.save()
        k = 1 + 0.05 * lift
        c.translate(R.centerX(), R.centerY()); c.scale(k, k); c.translate(-R.centerX(), -R.centerY() - 40 * lift)
        c.drawRect(R.makeOffset(s * 0.04, s * 0.06), paint((0, 0, 0), 0.25 * pa, blur=s * 0.05))
        c.drawRect(R, paint((176, 180, 172), 0.95 * pa))
        c.drawRect(R, paint((120, 122, 116), 0.8 * pa, stroke=max(3.0, s * 0.012)))
        c.drawLine(R.left() + s * 0.1, R.top() + s * 0.12, R.right() - s * 0.1, R.top() + s * 0.12,
                   paint((150, 154, 146), 0.7 * pa, stroke=max(2.0, s * 0.01)))
        draw_text(c, res, self.text, x0, 0, s, self.font, (152, 155, 145), pa, self.track, "left")
        c.restore()

    def _w(self, res):
        return kit.text_width(res, self.text, self.size, self.font, self.track)

    def _x0(self, res):
        w = self._w(res)
        return -w / 2 if self.align == "center" else (-w if self.align == "right" else 0.0)

    def bounds(self, res):
        R = self.size * len(self.text) * 0.8 + 400
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("spray", self.t_in, 0.4, {})] if self.sfx else []

    def texts_for_check(self, res):
        w = self._w(res)
        return [(self.text, self.size, self.font, (self.x + self._x0(res) + w / 2, self.y))]

    def draw_local(self, c, res, t, a=1.0):
        """draw in the caller's coordinates with (0, 0) = the anchor (SoldPlank sprays on its own plank)"""
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        if u <= 0 or a <= 0:
            return
        w = self._w(res)
        x0 = self._x0(res)
        s = self.size
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x0 - s * 0.5, -s * 1.6, x0 - s * 0.5 + (w + s) * u, s * 0.8))
        if self.mist > 0:                                          # the overspray: a soft haze and fine dots
            c.drawRoundRect(skia.Rect.MakeLTRB(x0 - s * 0.10, -s * 0.95, x0 + w + s * 0.10, s * 0.15), s * 0.3, s * 0.3,
                            paint(self.rgb, 0.10 * a * self.mist, blur=s * 0.22))
            n = int(18 + len(self.text) * 9)
            for i in range(n):
                hx = _hash(i * 3.17 + len(self.text) * 0.71 + s * 0.013)
                hy = _hash(i * 5.31 + 0.37)
                px_ = x0 - s * 0.18 + (w + s * 0.36) * hx
                py_ = -s * 1.05 + s * 1.30 * hy
                c.drawCircle(px_, py_, s * (0.008 + 0.016 * _hash(i * 7.7)), paint(self.rgb, 0.35 * a * self.mist))
        draw_text(c, res, self.text, x0, 0, s, self.font, self.rgb, a * self.alpha, self.track, "left")
        c.restore()

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        if t >= self.t_in:
            self.draw_local(c, res, t, a)
        self._plate(c, res, t, a)
        c.restore()


class SoldPlank(Plank):
    """2B: a plank of one sold business. Laid out pale, lit on its word (dark type, violet end stripe) and SOLD sprayed
    across it in violet at sold_t; at push_t it is PUSHED OFF the raft's downstream end (edge_x, dir -1 = left) and
    drifts away with the current, turning slowly and sinking out of sight (gone after about 6 s).
    SoldPlank(x, y, w, h, t_in, text, lit_t, sold_t, push_t=None, edge_x=0, dir=-1, size=None)"""
    z = 27

    def __init__(self, x, y, w, h, t_in, text, lit_t, sold_t, push_t=None, edge_x=0.0, dir=-1, size=None, spray="SOLD",
                 lane=0.0, spin=1.0, **k):
        super().__init__(x, y, w, h, t_in, text, lit_t=lit_t, size=size, **k)
        self.sold_t, self.push_t, self.edge_x, self.dir, self.lane, self.spin = sold_t, push_t, edge_x, dir, lane, spin
        self.spray = Spray(spray, 0, h * 0.43, h * 0.40, sold_t, rot=-4, sfx=False, mist=0.8) if spray else None
        if push_t is not None:
            self.t_out = push_t + 4.0
        self._xe = edge_x + dir * (w / 2 + 90)                    # fully off the deck
        self._pd = 0.55 + 0.25 * abs(self._xe - x) / 3000.0

    def visible(self, t):
        return self.t_in - 0.01 <= t and (self.push_t is None or t < self.push_t + 4.0)

    def bounds(self, res):
        if self.push_t is None:
            return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 2, self.w * 2, self.h * 4)
        x1 = self._xe + self.dir * 2600
        return skia.Rect.MakeLTRB(min(self.x, x1) - self.w, self.y - 900, max(self.x, x1) + self.w, self.y + 900)

    def cues(self):
        out = []
        if self.sfx and self.lit_t is not None:
            out.append(("plank", self.lit_t, 0.35, {}))
        if self.sfx and self.spray:
            out.append(("spray", self.sold_t, 0.4, {}))
        if self.sfx and self.push_t is not None:
            out.append(("slide", self.push_t, 0.4, {}))
            out.append(("splash", self.push_t + self._pd, 0.5, {}))
        return out

    def _state(self, t):
        """(x, y, rot, alpha, wet) at t"""
        if self.push_t is None or t < self.push_t:
            return self.x, self.y, self.rot, 1.0, 0.0
        s = t - self.push_t
        if s < self._pd:
            u = ease_in_out(s / self._pd)
            return self.x + (self._xe - self.x) * u, self.y, self.rot, 1.0, 0.0
        s2 = s - self._pd
        v0 = abs(self._xe - self.x) / self._pd * 0.25              # the shove's momentum, dying away
        dx = self.dir * (v0 * (1 - math.exp(-s2 * 1.6)) / 1.6 + FLOW * 0.9 * s2)
        dy = self.lane * ease_in_out(ramp(s2, 0.0, 2.0)) + 20 * math.sin(s2 * 1.4 + self.x * 0.001)
        rot = self.rot + self.spin * (12 * (1 - math.exp(-s2 * 0.9)) + 2 * math.sin(s2 * 0.9))
        al = 1.0 - ramp(s2, 0.35, 1.45)
        return self._xe + dx, self.y + dy, rot, al, min(1.0, s2 * 2.5)

    def _sz(self, res):
        if not self.text:
            return self.size
        return min(self.size, kit.fit(res, self.text, self.w - 160, self.font, 0.04), self.h * 0.40)

    def texts_for_check(self, res):
        sz = self._sz(res)
        out = [(self.text, sz, self.font, (self.x, self.y - self.h * 0.10))]
        if self.spray:
            out.append((self.spray.text, self.spray.size, "sten", (self.x, self.y + self.h * 0.43)))
        return out

    def draw(self, c, res, t):
        x, y, rot, al, wet = self._state(t)
        if al <= 0:
            return
        if wet > 0:                                                # rings on the water where it went in
            s2 = t - self.push_t - self._pd
            for k_ in range(2):
                u = ramp(s2, 0.15 * k_, 1.4)
                if 0 < u < 1:
                    rr = self.h * (0.6 + 1.6 * u)
                    c.drawOval(skia.Rect.MakeXYWH(self._xe - rr * 1.4, self.y - rr * 0.7, rr * 2.8, rr * 1.4),
                               paint(WATER_HI, 0.35 * (1 - u), stroke=8))
        sx, sy, srot = self.x, self.y, self.rot
        self.x, self.y, self.rot, self.move = x, y, rot, None
        f0 = self.fade
        self.fade = lambda tt, _a=al, _f=f0: _f(tt) * _a
        txt0, self.text = self.text, ""
        try:
            super().draw(c, res, t)
            a_ = self.fade(t) * ramp(t, self.t_in, 0.3)
            v_ = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
            c.save(); c.translate(x, y); c.rotate(rot)
            sz = min(self.size, kit.fit(res, txt0, self.w - 160, self.font, 0.04), self.h * 0.40)
            draw_text(c, res, txt0, 0, -self.h * 0.10, sz, self.font, _mix(DIMTXT, INK, v_), a_, 0.04, "center")
            c.restore()
            if self.spray and t >= self.sold_t:
                c.save(); c.translate(x, y); c.rotate(rot)
                c.translate(self.spray.x, self.spray.y); c.rotate(self.spray.rot)
                self.spray.draw_local(c, res, t, self.fade(t) * ramp(t, self.t_in, 0.3))
                c.restore()
            if wet > 0:                                            # wet wood: a darker film as it settles in the water
                c.save(); c.translate(x, y); c.rotate(rot)
                c.drawRect(skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h), paint(WATER, 0.30 * wet * al))
                c.restore()
        finally:
            self.x, self.y, self.rot = sx, sy, srot
            self.fade = f0
            self.text = txt0


def draw_smartphone(c, x, y, w, h, body=(46, 46, 50), a=1.0, lit=0.0):
    """a GENERIC 2000s smartphone (no real model): a rounded body, a big screen, a small navigation ring, two key rows"""
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    c.drawRoundRect(R.makeOffset(w * 0.08, h * 0.06), w * 0.22, w * 0.22, paint((0, 0, 0), 0.30 * a, blur=w * 0.12))
    c.drawRoundRect(R, w * 0.22, w * 0.22, paint(_mix(body, ACCENT, lit), a))
    S = skia.Rect.MakeXYWH(x - w * 0.38, y - h * 0.40, w * 0.76, h * 0.46)
    c.drawRoundRect(S, w * 0.05, w * 0.05, paint(_mix((150, 166, 170), (232, 222, 252), lit), a))
    kc = _mix((150, 150, 152), (236, 226, 255), lit)
    c.drawCircle(x, y + h * 0.16, w * 0.13, paint(kc, a, stroke=max(1.5, w * 0.04)))
    for j in range(2):
        for i in range(3):
            c.drawCircle(x + (i - 1) * w * 0.26, y + h * 0.30 + j * h * 0.09, w * 0.06, paint(kc, a))


class ShareRow(Item):
    """A row (or grid) of n GENERIC phones (1A's PhoneRow look) lit violet as a SHARE: steps=[(t, k), ...] with k
    fractional (the last lit phone is painted from the bottom to its fraction: 1.9 = one phone and nine tenths);
    phones light one after another (0.08 s each) from each step's time. smart=True draws generic smartphones.
    (x, y) = centre. ShareRow(x, y, n, t_in, steps, w=80, h=170, gap=40, cols=None, smart=False)"""
    z = 26

    def __init__(self, x, y, n, t_in, steps, w=80.0, h=170.0, gap=40.0, cols=None, smart=False, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.steps, self.w, self.h, self.gap = x, y, n, list(steps), w, h, gap
        self.cols, self.smart = cols or n, smart

    def _pos(self, i):
        rows = math.ceil(self.n / self.cols)
        r, cc = divmod(i, self.cols)
        W = self.cols * self.w + (self.cols - 1) * self.gap
        H = rows * self.h + (rows - 1) * self.gap
        return (self.x - W / 2 + self.w / 2 + cc * (self.w + self.gap), self.y - H / 2 + self.h / 2 + r * (self.h + self.gap))

    def width(self):
        return self.cols * self.w + (self.cols - 1) * self.gap

    def bounds(self, res):
        W = self.width() + 400
        return skia.Rect.MakeXYWH(self.x - W / 2, self.y - 1200, W, 2400)

    def cues(self):
        out, prev = [], 0.0
        for (ts, ks) in self.steps:
            for j, i in enumerate(range(int(prev), math.ceil(ks))):
                out.append(("tick", ts + 0.08 * j, 0.25, {}))
            prev = ks
        return out if self.sfx else []

    def fill(self, i, t):
        f, prev = 0.0, 0.0
        for (ts, ks) in self.steps:
            target = clamp(ks - i)
            if target > f:
                j = max(0, i - int(prev))
                f = f + (target - f) * ramp(t, ts + 0.08 * j, 0.2)
            prev = ks
        return f

    def _draw_one(self, c, x, y, a, lit):
        if self.smart:
            draw_smartphone(c, x, y, self.w, self.h, a=a, lit=lit)
        else:
            draw_candybar(c, x, y, self.w, self.h, a=a, lit=lit)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for i in range(self.n):
            x, y = self._pos(i)
            f = self.fill(i, t)
            self._draw_one(c, x, y, a * 0.82, 0.0)
            if f > 0.001:
                c.save()
                c.clipRect(skia.Rect.MakeLTRB(x - self.w, y + self.h / 2 - self.h * f, x + self.w, y + self.h))
                self._draw_one(c, x, y, a, 1.0)
                c.restore()


class TorchPhone(Item):
    """3A: one GENERIC candybar phone (no real model) lying on the deck, with a small torch at its top end that switches
    on at beam_t: a warm cone of light across the boards (a lighting effect, not an accent) and a pool where it lands.
    (x, y) = the phone's centre; rot = the phone's angle (degrees, 0 = top up); beam along the phone's axis, length L.
    TorchPhone(x, y, w, h, t_in, beam_t, rot=0, length=1200, spread=26)"""
    z = 25

    def __init__(self, x, y, w, h, t_in, beam_t, rot=0.0, length=1200.0, spread=26.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.beam_t, self.rot, self.length, self.spread = x, y, w, h, beam_t, rot, length, spread

    def bounds(self, res):
        R = self.length + self.h
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("click", self.beam_t, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        on = ramp(t, self.beam_t, 0.12)
        if t > self.beam_t:
            on *= 0.75 + 0.25 * (1 if (t - self.beam_t) > 0.25 else (0.5 + 0.5 * math.sin((t - self.beam_t) * 60)))
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        if on > 0:
            top = -self.h / 2
            L, sp = self.length, math.radians(self.spread)
            p = skia.Path()
            p.moveTo(-self.w * 0.10, top); p.lineTo(self.w * 0.10, top)
            p.lineTo(math.tan(sp) * L, top - L); p.lineTo(-math.tan(sp) * L, top - L); p.close()
            sh = skia.Path(p)                                       # the beam's shadow side: the boards round it dim a little
            c.drawPath(sh, paint((60, 40, 20), 0.10 * on * a, blur=120))
            g = skia.GradientShader.MakeLinear([skia.Point(0, top), skia.Point(0, top - L)],
                                               [skia.Color(255, 252, 236, int(235 * on * a)),
                                                skia.Color(255, 246, 214, int(120 * on * a)), skia.Color(255, 240, 200, 0)],
                                               [0.0, 0.6, 1.0])
            bp = skia.Paint(AntiAlias=True); bp.setShader(g); bp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
            bp.setBlendMode(skia.BlendMode.kScreen)
            c.drawPath(p, bp)
            c.drawPath(p, bp)
            pool = skia.Rect.MakeXYWH(-math.tan(sp) * L * 0.80, top - L * 0.98, 2 * math.tan(sp) * L * 0.80, L * 0.40)
            pp = paint((255, 246, 220), 0.45 * on * a, blur=50); pp.setBlendMode(skia.BlendMode.kScreen)
            c.drawOval(pool, pp)
        draw_candybar(c, 0, 0, self.w, self.h, a=a)
        led = skia.Rect.MakeXYWH(-self.w * 0.12, -self.h / 2 - self.w * 0.03, self.w * 0.24, self.w * 0.09)
        c.drawRoundRect(led, self.w * 0.04, self.w * 0.04, paint(_mix((120, 120, 118), (255, 250, 230), on), a))
        if on > 0:
            c.drawCircle(0, -self.h / 2, self.w * 0.22, paint((255, 248, 220), 0.5 * on * a, blur=self.w * 0.12))
        c.restore()


class LogEnds(Item):
    """2E: a tally board of n LOG ENDS (end grain: bark rim, rings) in a grid = one whole (FINLAND'S GDP = 100), the first
    k painted violet (timber-marking paint) at given times: paint=[(t, k), ...] (each newly painted end 0.09 s after the
    last). (x, y) = centre. LogEnds(x, y, n, cols, d, pitch, t_in, paint=[(t, k)])"""
    z = 26

    def __init__(self, x, y, n, cols, d, pitch, t_in, paint_steps=(), t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cols, self.d, self.pitch, self.steps = x, y, n, cols, d, pitch, list(paint_steps)

    def _pos(self, i):
        rows = math.ceil(self.n / self.cols)
        r, cc = divmod(i, self.cols)
        W, H = (self.cols - 1) * self.pitch, (rows - 1) * self.pitch
        return self.x - W / 2 + cc * self.pitch, self.y - H / 2 + r * self.pitch

    def bounds(self, res):
        R = self.cols * self.pitch + 400
        return skia.Rect.MakeXYWH(self.x - R / 2, self.y - R / 2, R, R)

    def cues(self):
        out, prev = [], 0
        for (ts, ks) in self.steps:
            for j in range(ks - prev):
                out.append(("spray", ts + 0.09 * j, 0.2, {}))
            prev = ks
        return out if self.sfx else []

    def painted(self, i, t):
        prev = 0
        for (ts, ks) in self.steps:
            if prev <= i < ks:
                return ramp(t, ts + 0.09 * (i - prev), 0.18)
            prev = ks
        return 0.0

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        d = self.d
        for i in range(self.n):
            x, y = self._pos(i)
            c.drawCircle(x + d * 0.06, y + d * 0.09, d * 0.5, paint((0, 0, 0), 0.26 * a, blur=d * 0.08))
            c.drawCircle(x, y, d * 0.5, paint(_shade(BARK, 1.0 + 0.15 * (_hash(i * 1.3) - 0.5)), a))
            c.drawCircle(x, y, d * 0.42, paint(_shade(LOGEND, 0.96 + 0.08 * _hash(i * 2.1)), a))
            for k_ in (0.30, 0.20, 0.11):
                c.drawCircle(x + d * 0.02, y - d * 0.01, d * k_, paint(_shade(LOGEND, 0.80), 0.55 * a, stroke=max(1.0, d * 0.022)))
            v = self.painted(i, t)
            if v > 0:
                pth = skia.Path()
                for j in range(14):
                    ang = j / 14 * 2 * math.pi
                    rj = d * 0.43 * (0.92 + 0.10 * _hash(i * 17 + j)) * (0.6 + 0.4 * v)
                    (pth.moveTo if j == 0 else pth.lineTo)(x + math.cos(ang) * rj, y + math.sin(ang) * rj)
                pth.close()
                c.drawPath(pth, paint(ACCENT, 0.93 * a * v))


class Tiles(Item):
    """n square tiles in a grid, laid out pale, FILLED one after another from fill_t over fill_dur: style 'week' = a
    planner's week blocks (paper, a fold line; filled violet), 'crate' = wooden crates seen from above (slats, a cross
    brace; each gets a violet stencil square as it is counted). (x, y) = centre.
    Tiles(x, y, n, cols, w, h, gap, t_in, fill_t, fill_dur=0.8, style='week')"""
    z = 26

    def __init__(self, x, y, n, cols, w, h, gap, t_in, fill_t, fill_dur=0.8, style="week", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cols, self.w, self.h, self.gap = x, y, n, cols, w, h, gap
        self.fill_t, self.fill_dur, self.style = fill_t, fill_dur, style

    def _pos(self, i):
        rows = math.ceil(self.n / self.cols)
        r, cc = divmod(i, self.cols)
        W = self.cols * self.w + (self.cols - 1) * self.gap
        H = rows * self.h + (rows - 1) * self.gap
        return self.x - W / 2 + self.w / 2 + cc * (self.w + self.gap), self.y - H / 2 + self.h / 2 + r * (self.h + self.gap)

    def size(self):
        rows = math.ceil(self.n / self.cols)
        return self.cols * self.w + (self.cols - 1) * self.gap, rows * self.h + (rows - 1) * self.gap

    def bounds(self, res):
        W, H = self.size()
        return skia.Rect.MakeXYWH(self.x - W / 2 - 300, self.y - H / 2 - 300, W + 600, H + 600)

    def t_of(self, i):
        return self.fill_t + self.fill_dur * (i / max(1, self.n - 1))

    def cues(self):
        if not self.sfx:
            return []
        return [("tick", self.t_of(i), 0.15, {}) for i in range(0, self.n, 2)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for i in range(self.n):
            x, y = self._pos(i)
            v = ramp(t, self.t_of(i), 0.12)
            R = skia.Rect.MakeXYWH(x - self.w / 2, y - self.h / 2, self.w, self.h)
            c.drawRect(R.makeOffset(self.w * 0.05, self.h * 0.07), paint((0, 0, 0), 0.25 * a, blur=self.w * 0.06))
            if self.style == "week":
                c.drawRect(R, paint(_mix((232, 226, 210), PAPER, v), a))
                c.drawRect(R, paint((150, 140, 120), 0.6 * a, stroke=max(2.0, self.w * 0.025)))
                c.drawLine(R.left() + self.w * 0.12, R.top() + self.h * 0.24, R.right() - self.w * 0.12, R.top() + self.h * 0.24,
                           paint((176, 166, 146), 0.7 * a, stroke=max(2.0, self.w * 0.02)))
                if v > 0:
                    c.drawRect(R.makeInset(self.w * 0.10, self.h * 0.10).makeOffset(0, self.h * 0.06),
                               paint(ACCENT, 0.92 * a * v))
            else:
                pp = skia.Paint(); pp.setAlphaf(a * (0.55 + 0.45 * v))
                c.save(); c.clipRect(R)
                _tile(c, pine_tex(), R, 700.0, pp, off=(R.left() + 31 * (i % 5), R.top() + 17 * (i % 3)))
                c.restore()
                c.drawRect(R, paint(_shade(PINE_DK, 0.6), 0.9 * a * (0.5 + 0.5 * v), stroke=max(3.0, self.w * 0.05)))
                for k_ in (1, 2):
                    yy = R.top() + self.h * k_ / 3
                    c.drawLine(R.left(), yy, R.right(), yy, paint(_shade(PINE_DK, 0.55), 0.6 * a, stroke=max(2.0, self.w * 0.02)))
                c.drawLine(R.left() + self.w * 0.1, R.top() + self.h * 0.1, R.right() - self.w * 0.1, R.bottom() - self.h * 0.1,
                           paint(_shade(PINE_DK, 0.7), 0.5 * a * v, stroke=max(2.0, self.w * 0.03)))
                if v > 0:
                    S = R.makeInset(self.w * 0.30, self.h * 0.30)
                    c.drawRect(S, paint(ACCENT, 0.9 * a * v))


class ShareLine(Item):
    """3D: a small line chart inked on the deck: pts=[(year, %)], drawn on from draw_t over dur; segments over a gap
    (years with no estimate) dashed; a violet dot + ring for the peak quarter at peak_t (peak=(x_year, value)).
    (x, y) = centre of the plot; w x h; y from 0 to y_max %. Tick labels: years under the axis, % left of it.
    ShareLine(x, y, w, h, pts, t_in, draw_t, dur=0.9, y_max=50, gaps=((1997, 2000),), peak=None, peak_t=None,
              years=(1997, 2000, 2007), yticks=(0, 20, 40), size=80)"""
    z = 26

    def __init__(self, x, y, w, h, pts, t_in, draw_t, dur=0.9, y_max=50.0, gaps=(), peak=None, peak_t=None,
                 years=(), yticks=(), size=80, x0_year=None, x1_year=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.pts, self.draw_t, self.dur = x, y, w, h, list(pts), draw_t, dur
        self.y_max, self.gaps, self.peak, self.peak_t, self.years, self.yticks, self.size = y_max, list(gaps), peak, peak_t, years, yticks, size
        self.x0y = x0_year if x0_year is not None else pts[0][0]
        self.x1y = x1_year if x1_year is not None else pts[-1][0] + 1

    def px(self, yr):
        return self.x - self.w / 2 + self.w * (yr - self.x0y) / (self.x1y - self.x0y)

    def py(self, v):
        return self.y + self.h / 2 - self.h * v / self.y_max

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 600, self.y - self.h / 2 - 400, self.w + 1200, self.h + 800)

    def cues(self):
        out = [("pencil", self.draw_t, 0.4, {})]
        if self.peak_t is not None:
            out.append(("pop", self.peak_t, 0.4, {}))
        return out if self.sfx else []

    def texts_for_check(self, res):
        out = []
        for yr in self.years:
            out.append((str(yr), self.size, "cond", (self.px(yr + 0.5), self.y + self.h / 2 + self.size * 1.25)))
        for v in self.yticks:
            s = f"{v}%"
            w = kit.text_width(res, s, self.size, "cond", 0.02)
            out.append((s, self.size, "cond", (self.x - self.w / 2 - 40 - w / 2, self.py(v) + self.size * 0.35)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x0, x1 = self.x - self.w / 2, self.x + self.w / 2
        yb = self.y + self.h / 2
        c.drawLine(x0, yb, x1, yb, paint(INK, 0.75 * a, stroke=6))
        for v in self.yticks:
            yy = self.py(v)
            if v:
                c.drawLine(x0, yy, x1, yy, paint(GHOST, 0.6 * a, stroke=3))
            draw_text(c, res, f"{v}%", x0 - 40, yy + self.size * 0.35, self.size, "cond", MUTE, a, 0.02, "right")
        for yr in self.years:
            xx = self.px(yr + 0.5)
            c.drawLine(xx, yb, xx, yb + 24, paint(INK, 0.7 * a, stroke=5))
            draw_text(c, res, str(yr), xx, yb + self.size * 1.25, self.size, "cond", MUTE, a, 0.02, "center")
        u = ease_in_out(ramp(t, self.draw_t, self.dur))
        if u > 0:
            P = [(self.px(yr + 0.5), self.py(v)) for (yr, v) in self.pts]
            n = len(P) - 1
            reach = u * n
            for i in range(n):
                if reach <= i:
                    break
                f = min(1.0, reach - i)
                (ax, ay), (bx, by) = P[i], P[i + 1]
                gap = any(g0 == self.pts[i][0] and g1 == self.pts[i + 1][0] for (g0, g1) in self.gaps)
                p = paint(INK, a, stroke=12); p.setStrokeCap(skia.Paint.kRound_Cap)
                if gap:
                    p.setPathEffect(skia.DashPathEffect.Make([26, 22], 0))
                c.drawLine(ax, ay, ax + (bx - ax) * f, ay + (by - ay) * f, p)
            for i, (px_, py_) in enumerate(P):
                if reach >= i - 0.01:
                    c.drawCircle(px_, py_, 16, paint(INK, a))
        if self.peak and self.peak_t is not None:
            v = ramp(t, self.peak_t, 0.25)
            if v > 0:
                px_, py_ = self.px(self.peak[0]), self.py(self.peak[1])
                if u >= 1:
                    lx, ly = self.px(self.pts[-1][0] + 0.5), self.py(self.pts[-1][1])
                    p = paint(ACCENT, a * v, stroke=10); p.setPathEffect(skia.DashPathEffect.Make([18, 14], 0))
                    c.drawLine(lx, ly, px_, py_, p)
                c.drawCircle(px_, py_, 30 * (0.6 + 0.4 * v), paint(ACCENT, a * v))
                c.drawCircle(px_, py_, 58, paint(ACCENT, 0.8 * a * v, stroke=8))


def draw_slab(c, x, y, w, h, a=1.0, lit=0.0):
    """a GENERIC touch-screen slab (no real model, no screen content, no buttons): a dark rounded body and a large blank
    glass screen with a soft reflection"""
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    c.drawRoundRect(R.makeOffset(w * 0.08, h * 0.05), w * 0.14, w * 0.14, paint((0, 0, 0), 0.32 * a, blur=w * 0.10))
    c.drawRoundRect(R, w * 0.14, w * 0.14, paint((30, 30, 34), a))
    S = R.makeInset(w * 0.07, h * 0.09)
    c.drawRoundRect(S, w * 0.04, w * 0.04, paint((44, 52, 60), a))
    g = skia.GradientShader.MakeLinear([skia.Point(S.left(), S.top()), skia.Point(S.right(), S.bottom())],
                                       [skia.Color(255, 255, 255, int(46 * a)), skia.Color(255, 255, 255, 0)], [0.0, 0.45])
    gp = skia.Paint(AntiAlias=True); gp.setShader(g)
    c.drawRoundRect(S, w * 0.04, w * 0.04, gp)
    if lit > 0:
        c.drawRoundRect(R.makeOutset(14, 14), w * 0.16, w * 0.16, paint(ACCENT, 0.9 * a * lit, stroke=10))


class TwoShapes(Item):
    """3F: a GENERIC keypad phone beside a GENERIC touch-screen slab (no real models), the slab ringed violet at lit_t.
    (x, y) = centre of the pair. TwoShapes(x, y, h, t_in, lit_t, gap=220)"""
    z = 26

    def __init__(self, x, y, h, t_in, lit_t, gap=220.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.h, self.lit_t, self.gap = x, y, h, lit_t, gap

    def xs(self):
        wk, ws = self.h * 0.42, self.h * 0.52
        return (self.x - self.gap / 2 - wk / 2, wk), (self.x + self.gap / 2 + ws / 2, ws)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.h * 1.5, self.y - self.h, self.h * 3, self.h * 2)

    def cues(self):
        return [("pop", self.lit_t, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        (xk, wk), (xs, ws) = self.xs()
        draw_candybar(c, xk, self.y + self.h * 0.06, wk, self.h * 0.88, a=a)
        draw_slab(c, xs, self.y, ws, self.h, a=a, lit=ramp(t, self.lit_t, 0.3))


class Tally(Item):
    """2F: a TALLY STICK lying on the deck (a flat stick of pale wood): `n` notch places along it; notch k is CUT (a V
    from the top edge, painted violet) at cuts[k] (None: not yet) and shown as a pencilled V outline (a place kept) from
    ghosts[k] (None: never). Chapter VI's "Twice." can draw it again with both notches cut.
    (x, y) = centre; w = the stick's length (height w * 0.15). Tally(x, y, w, t_in, cuts=(t1, None), ghosts=(None, t2), n=2)"""
    z = 26

    def __init__(self, x, y, w, t_in, cuts=(), ghosts=(), n=2, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.cuts, self.ghosts, self.n = x, y, w, list(cuts), list(ghosts), n

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.w * 0.5, self.w * 2, self.w)

    def cues(self):
        return [("knock", tc, 0.3, {}) for tc in self.cuts if tc is not None] if self.sfx else []

    def notch_x(self, k):
        return self.x - self.w * 0.20 + k * self.w * 0.40 / max(1, self.n - 1)

    def _v(self, nx, h):
        top = self.y - h / 2
        p = skia.Path()
        p.moveTo(nx - h * 0.42, top - 2); p.lineTo(nx + h * 0.42, top - 2); p.lineTo(nx, top + h * 0.72); p.close()
        return p

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        h = self.w * 0.15
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - h / 2, self.w, h)
        c.drawRect(R.makeOffset(h * 0.10, h * 0.16), paint((0, 0, 0), 0.32 * a, blur=h * 0.12))
        pp = skia.Paint(); pp.setAlphaf(a)
        c.save(); c.clipRect(R)
        _tile(c, pine_tex(), R, 700.0, pp, off=(R.left() + 23, R.top() + 9))
        c.drawRect(R, paint((255, 244, 214), 0.25 * a))
        c.restore()
        c.drawRect(R, paint(_shade(PINE_DK, 0.7), 0.85 * a, stroke=6))
        for k in range(self.n):
            nx = self.notch_x(k)
            tc = self.cuts[k] if k < len(self.cuts) else None
            tg = self.ghosts[k] if k < len(self.ghosts) else None
            v = self._v(nx, h)
            if tc is not None and t >= tc:
                u = ease_out_cubic(ramp(t, tc, 0.2))
                c.save(); c.translate(nx, self.y - h / 2); c.scale(1, u); c.translate(-nx, -(self.y - h / 2))
                c.drawPath(v, paint(_shade(PINE_DK, 0.45), a))
                q = skia.Path(v); q.offset(0, h * 0.06)
                c.drawPath(q, paint(ACCENT, 0.95 * a))
                c.restore()
            elif tg is not None and t >= tg:
                u = ramp(t, tg, 0.4)
                p = paint(MUTE, 0.9 * a * u, stroke=7); p.setPathEffect(skia.DashPathEffect.Make([18, 12], 0))
                p.setStrokeJoin(skia.Paint.kRound_Join)
                c.drawPath(v, p)


class MastPhone(Item):
    """2A: TELECOMS as a picture: a GENERIC lattice mast and a GENERIC candybar phone, a violet radio link between them
    drawing on at lit_t. (x, y) = centre of the base line; s = scale (mast 300 s high).
    MastPhone(x, y, t_in, lit_t, s=1.0, gap=520)"""
    z = 26

    def __init__(self, x, y, t_in, lit_t, s=1.0, gap=520.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.lit_t, self.s, self.gap = x, y, lit_t, s, gap

    def bounds(self, res):
        R = (self.gap + 500) * self.s
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("blip", self.lit_t, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        s = self.s
        v = ramp(t, self.lit_t, 0.3)
        xm, xp = self.x - self.gap * s / 2, self.x + self.gap * s / 2
        draw_mast(c, xm, self.y, s, _mix(DIMTXT, INK, v), a)
        draw_candybar(c, xp, self.y - 90 * s, 70 * s, 150 * s, a=a * (0.6 + 0.4 * v), lit=v)
        u = ease_out_cubic(ramp(t, self.lit_t, 0.4))
        if u > 0:
            ax, ay = xm + 40 * s, self.y - 300 * s
            bx, by = xp - 40 * s, self.y - 160 * s
            p = paint(ACCENT, a, stroke=12 * s); p.setStrokeCap(skia.Paint.kRound_Cap)
            p.setPathEffect(skia.DashPathEffect.Make([40 * s, 26 * s], -t * 160))
            c.drawLine(ax, ay, ax + (bx - ax) * u, ay + (by - ay) * u, p)


class NamePlank(Plank):
    """2A: a plain NAME PLANK for a living person (role and date only, no portrait): a planed plank with a tarred edge,
    the name in dark stencil-free type, pale until lit. Same arguments as Plank."""

    def draw(self, c, res, t):
        super().draw(c, res, t)
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        x, y = self._xy(t)
        c.save(); c.translate(x, y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRect(R.makeInset(22, 22), paint(TAR, (0.35 + 0.5 * v) * a, stroke=16))
        c.restore()


# ====================================================================== stage-3 items of THE RIVER (chapters IV-V)

class Conveyor(Item):
    """4A: a conveyor belt seen from above (dark rubber, steel rollers at both ends) carrying GENERIC candybar phones (no real
    model) lying along it in `lanes` rows, `rate` phones a second in all (a TRUE rate: 2008's ≈ 15 a second), dropping into a
    wooden crate at the downstream end (dir -1: the belt runs to the left, with the river). Two lanes at half the rate each
    keep the motion readable at 30 frames a second (one lane of 15 a second only flickers between two phases).
    (x0, x1) = the belt's ends, y = its centre line. Conveyor(x0, x1, y, t_in, rate, pitch=190, belt_w=190, dir=-1, lanes=2)"""
    z = 26

    def __init__(self, x0, x1, y, t_in, rate, pitch=190.0, belt_w=190.0, dir=-1, run_from=None, lanes=2, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.lanes = lanes
        self.x0, self.x1, self.y, self.rate, self.pitch, self.bw, self.dir = min(x0, x1), max(x0, x1), y, rate, pitch, belt_w, dir
        self.run_from = t_in if run_from is None else run_from

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 600, self.y - 500, self.x1 + 600, self.y + 500)

    def cues(self):
        return [("tick", self.run_from, 0.2, {})] if self.sfx else []

    def _crate(self, c, a):
        cx = self.x0 - 230 if self.dir < 0 else self.x1 + 230
        R = skia.Rect.MakeXYWH(cx - 220, self.y - 230, 440, 460)
        c.drawRect(R.makeOffset(20, 28), paint((0, 0, 0), 0.30 * a, blur=16))
        pp = skia.Paint(); pp.setAlphaf(a)
        c.save(); c.clipRect(R)
        _tile(c, pine_tex(), R, 700.0, pp, off=(R.left() + 37, R.top() + 11))
        c.restore()
        c.drawRect(R.makeInset(34, 34), paint((60, 44, 30), 0.85 * a))                  # the inside, in shadow
        for k in range(9):                                                              # the heap of phones inside
            hx = cx - 140 + 280 * _hash(k * 3.1 + 0.7)
            hy = self.y - 150 + 300 * _hash(k * 5.3 + 0.2)
            c.save(); c.translate(hx, hy); c.rotate(-60 + 120 * _hash(k * 1.7))
            draw_candybar(c, 0, 0, 62, 132, a=a * 0.9)
            c.restore()
        c.drawRect(R, paint(_shade(PINE_DK, 0.6), 0.95 * a, stroke=14))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        L = self.x1 - self.x0
        B = skia.Rect.MakeLTRB(self.x0, self.y - self.bw / 2, self.x1, self.y + self.bw / 2)
        c.drawRect(B.makeOffset(16, 26), paint((0, 0, 0), 0.32 * a, blur=16))
        for xx in (self.x0, self.x1):                                                   # rollers
            c.drawRoundRect(skia.Rect.MakeXYWH(xx - 46, self.y - self.bw / 2 - 26, 92, self.bw + 52), 40, 40,
                            _vgrad(xx - 46, 0, xx + 46, 0, [(120, 124, 126), (200, 204, 206), (96, 100, 102)], None, a))
        c.drawRect(B, paint((44, 44, 46), a))
        speed = self.rate / self.lanes * self.pitch                                       # each lane carries rate / lanes
        s = max(0.0, t - self.run_from) * speed
        cl = 215.0                                                                      # the cleats (ridges) move with the belt
        off = s % cl                                                                    # (not a multiple of a frame's travel)
        p = paint((70, 70, 72), a, stroke=6)
        k = 0
        while k * cl < L + cl:
            u = k * cl + off
            xx = (self.x1 - u) if self.dir < 0 else (self.x0 + u)
            if self.x0 + 4 < xx < self.x1 - 4:
                c.drawLine(xx, B.top() + 10, xx, B.bottom() - 10, p)
            k += 1
        c.drawRect(B, paint((24, 24, 26), a, stroke=8))
        self._crate(c, a)
        # the phones: phone k sits at belt mark k * pitch + a fixed jitter (irregular spacing, so the eye sees them travel:
        # at 15 a second and 30 frames a second an evenly spaced row would only flicker between two phases). Exactly `rate`
        # phones cross the end each second on average.
        k_hi = int(math.floor(s / self.pitch)) + 2
        k_lo = int(math.floor((s - L - 80) / self.pitch)) - 2
        step = speed / 30.0                                                             # one frame's travel
        for ln in range(self.lanes):
            ly = self.y + (ln - (self.lanes - 1) / 2) * (self.bw * 0.50 / max(1, self.lanes - 1)) * (1 if self.lanes > 1 else 0)
            for k in range(k_hi, k_lo - 1, -1):
                u = s - (k * self.pitch + self.pitch * ln / self.lanes
                         + (_hash(k * 1.731 + ln * 7.1 + 0.37) - 0.5) * 0.25 * self.pitch)   # distance from the upstream end
                if u < -60 or u > L + 60:
                    continue
                fall = ramp(u, L - 20, 80)                                              # dropping off into the crate
                xx = (self.x1 - u) if self.dir < 0 else (self.x0 + u)
                aa = a * (1 - 0.85 * fall) * ramp(u, 0, 50)
                if aa <= 0.01:
                    continue
                for g, ga in ((0.66, 0.15), (0.33, 0.28), (0.0, 1.0)):                  # motion blur over one frame's travel
                    gx = xx - self.dir * g * step
                    c.save(); c.translate(gx, ly + 30 * fall); c.rotate(90 * self.dir); c.scale(1 - 0.2 * fall, 1 - 0.2 * fall)
                    draw_candybar(c, 0, 0, 52, 112, a=aa * ga)
                    c.restore()


class MonthStrip(Item):
    """4A: a strip of month cells, one row per year (12 cells), the year at the row's left; marks=[(year, month, t, accent)]
    fill a cell at t (accent True: violet, else a muted ink). (x, y) = the TOP-LEFT of the first cell.
    MonthStrip(x, y, t_in, years=(2007, 2008), cell=96, gap=14, marks=())"""
    z = 26

    def __init__(self, x, y, t_in, years=(2007, 2008), cell=96.0, gap=14.0, marks=(), size=84, label_w=230.0,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.years, self.cell, self.gap, self.marks, self.size, self.lw = x, y, tuple(years), cell, gap, list(marks), size, label_w

    def cell_xy(self, year, month):
        """centre of the cell (month 1..12)"""
        r = self.years.index(year)
        return (self.x + self.lw + (month - 1) * (self.cell + self.gap) + self.cell / 2,
                self.y + r * (self.cell + self.gap * 2.2) + self.cell / 2)

    def width(self):
        return self.lw + 12 * self.cell + 11 * self.gap

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 300, self.width() + 400, 1000)

    def cues(self):
        return [("tick", m[2], 0.3, {}) for m in self.marks] if self.sfx else []

    def texts_for_check(self, res):
        out = []
        for yr in self.years:
            _, cy = self.cell_xy(yr, 1)
            w = kit.text_width(res, str(yr), self.size, "cond", 0.04)
            out.append((str(yr), self.size, "cond", (self.x + w / 2, cy + self.size * 0.34)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for yr in self.years:
            _, cy = self.cell_xy(yr, 1)
            draw_text(c, res, str(yr), self.x, cy + self.size * 0.34, self.size, "cond", INK, a, 0.04, "left")
            for m in range(1, 13):
                mx, my = self.cell_xy(yr, m)
                R = skia.Rect.MakeXYWH(mx - self.cell / 2, my - self.cell / 2, self.cell, self.cell)
                c.drawRect(R.makeOffset(5, 7), paint((0, 0, 0), 0.18 * a, blur=5))
                c.drawRect(R, paint(PAPER, 0.92 * a))
                c.drawRect(R, paint((150, 140, 120), 0.6 * a, stroke=3))
        for (yr, m, tm, acc) in self.marks:
            v = ramp(t, tm, 0.2)
            if v <= 0:
                continue
            mx, my = self.cell_xy(yr, m)
            R = skia.Rect.MakeXYWH(mx - self.cell / 2, my - self.cell / 2, self.cell, self.cell)
            c.drawRect(R.makeInset(12, 12), paint(ACCENT if acc else MUTE, 0.92 * a * v))
            if acc:
                fl = (1 - ramp(t, tm, 0.6)) ** 2
                if fl > 0:
                    c.drawRect(R.makeOutset(20 + 40 * (1 - fl), 20 + 40 * (1 - fl)), paint(ACCENT, 0.6 * fl * a, stroke=8))


class TimeAxis(Item):
    """4B / 5D: a small year axis inked on the deck: a line from year0 to year1 (x0 .. x1 at y), a tick and a label under it
    for each of `years`, dots=[(year_float, t, accent)] dropped on it at t. px(year_float) gives the x of a date.
    TimeAxis(x0, x1, y, year0, year1, t_in, years=(), dots=(), size=80)"""
    z = 26

    def __init__(self, x0, x1, y, year0, year1, t_in, years=(), dots=(), size=80, draw_t=None, dur=0.6, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.y0, self.y1, self.years, self.dots, self.size = x0, x1, y, year0, year1, tuple(years), list(dots), size
        self.draw_t = t_in if draw_t is None else draw_t
        self.dur = dur

    def px(self, yf):
        return self.x0 + (self.x1 - self.x0) * (yf - self.y0) / (self.y1 - self.y0)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 400, self.x1 + 300, self.y + 400)

    def cues(self):
        return [("pop", d[1], 0.35, {}) for d in self.dots] if self.sfx else []

    def texts_for_check(self, res):
        out = []
        for yr in self.years:
            out.append((str(yr), self.size, "cond", (self.px(yr), self.y + 40 + self.size)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.draw_t, self.dur))
        c.drawLine(self.x0, self.y, self.x0 + (self.x1 - self.x0) * u, self.y, paint(INK, 0.85 * a, stroke=8))
        for yr in self.years:
            xx = self.px(yr)
            c.drawLine(xx, self.y - 18, xx, self.y + 18, paint(INK, 0.85 * a, stroke=6))
            draw_text(c, res, str(yr), xx, self.y + 40 + self.size, self.size, "cond", MUTE, a, 0.04, "center")
        for (yf, tm, acc) in self.dots:
            v = ramp(t, tm, 0.2)
            if v <= 0:
                continue
            xx = self.px(yf)
            c.drawCircle(xx, self.y, 26 * ease_out_back(v), paint(ACCENT if acc else MUTE, a))
            c.drawCircle(xx, self.y, 26 * ease_out_back(v), paint(PAPER, 0.8 * a, stroke=5))


def draw_penslab(c, x, y, w, h, a=1.0, lit=0.0, pen=True):
    """a GENERIC early touch-screen device (no real model): a wide body, a large blank screen, a small round key, and a
    pen (stylus) lying below it"""
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    c.drawRoundRect(R.makeOffset(w * 0.04, h * 0.07), h * 0.14, h * 0.14, paint((0, 0, 0), 0.30 * a, blur=w * 0.05))
    c.drawRoundRect(R, h * 0.14, h * 0.14, paint(_mix((52, 52, 56), ACCENT, 0.25 * lit), a))
    S = skia.Rect.MakeXYWH(x - w * 0.36, y - h * 0.38, w * 0.64, h * 0.76)
    c.drawRoundRect(S, h * 0.03, h * 0.03, paint((150, 166, 160), a))
    c.drawLine(S.left() + S.width() * 0.08, S.top() + S.height() * 0.15, S.left() + S.width() * 0.35, S.top() + S.height() * 0.15,
               paint((255, 255, 255), 0.25 * a, stroke=max(2.0, h * 0.02)))
    c.drawCircle(x + w * 0.38, y, h * 0.10, paint((140, 140, 144), a, stroke=max(2.0, h * 0.025)))
    if pen:                                                                             # the stylus
        py = y + h / 2 + h * 0.20
        c.drawRoundRect(skia.Rect.MakeLTRB(x - w * 0.42, py - h * 0.035, x + w * 0.30, py + h * 0.035), h * 0.03, h * 0.03,
                        paint((70, 70, 74), a))
        p = skia.Path(); p.moveTo(x + w * 0.30, py - h * 0.035); p.lineTo(x + w * 0.38, py); p.lineTo(x + w * 0.30, py + h * 0.035)
        p.close(); c.drawPath(p, paint((150, 150, 154), a))


class Device(Item):
    """4B: one GENERIC device drawing on the deck (no real model): kind 'penslab' (a wide touch screen and a pen) or 'slab'
    (a touch-screen slab, draw_slab), pale until lit_t (then full ink and a violet chalk loop round it if ring=True).
    (x, y) = centre. Device(x, y, w, h, t_in, kind='penslab', lit_t=None, ring=False)"""
    z = 26

    def __init__(self, x, y, w, h, t_in, kind="penslab", lit_t=None, ring=False, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.kind, self.lit_t, self.ring = x, y, w, h, kind, lit_t, ring

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2.6)

    def cues(self):
        return [("pop", self.lit_t, 0.3, {})] if (self.sfx and self.lit_t is not None) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        aa = a * (0.45 + 0.55 * v)
        if self.kind == "penslab":
            draw_penslab(c, self.x, self.y, self.w, self.h, aa)
        else:
            draw_slab(c, self.x, self.y, self.w, self.h, aa)
        if self.ring and v > 0:
            pad = 46
            ext = self.h * 0.30 if self.kind == "penslab" else 0
            R = skia.Rect.MakeLTRB(self.x - self.w / 2 - pad, self.y - self.h / 2 - pad, self.x + self.w / 2 + pad,
                                   self.y + self.h / 2 + pad + ext)
            pth = skia.Path(); pth.addRoundRect(R, 60, 60)
            q = _chalky(paint(ACCENT, a, stroke=12), True)
            c.drawPath(partial_path(pth, ease_out_cubic(v)), q)


class Gauge(Item):
    """4C: a river GAUGE STAFF standing on the deck (the white board with black E-marks that shows a river's level), read
    as 0-100 % from its base up, filled violet to a level: steps=[(t, pct), ...] (it rises to each level over rise s).
    Numbers 0 / 50 / 100 printed on its left. (x, y_base) = the base's centre; h = 100 %.
    Gauge(x, y_base, h, t_in, steps, w=120, rise=0.4, size=80)"""
    z = 26

    def __init__(self, x, y_base, h, t_in, steps=(), w=120.0, rise=0.4, size=80, numbers=True, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.h, self.steps, self.w, self.rise, self.size, self.numbers = x, y_base, h, list(steps), w, rise, size, numbers

    def py(self, pct):
        return self.y - self.h * pct / 100.0

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 400, self.y - self.h - 200, self.x + 300, self.y + 200)

    def cues(self):
        return [("tick", ts, 0.3, {}) for (ts, _) in self.steps] if self.sfx else []

    def level(self, t):
        lv = 0.0
        for (ts, pct) in self.steps:
            lv = lv + (pct - lv) * ease_in_out(ramp(t, ts, self.rise))
        return lv

    def texts_for_check(self, res):
        if not self.numbers:
            return []
        out = []
        for v in (0, 50, 100):
            w = kit.text_width(res, str(v), self.size, "cond", 0.02)
            out.append((str(v), self.size, "cond", (self.x - self.w / 2 - 30 - w / 2, self.py(v) + self.size * 0.34)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x0, x1 = self.x - self.w / 2, self.x + self.w / 2
        R = skia.Rect.MakeLTRB(x0, self.y - self.h - 30, x1, self.y + 30)
        c.drawRect(R.makeOffset(16, 24), paint((0, 0, 0), 0.30 * a, blur=14))
        c.drawRect(R, paint((244, 240, 230), a))
        for k in range(50):                                                             # the E-marks, every 2 %
            yy = self.py(k * 2)
            big = k % 5 == 0
            wl = self.w * (0.80 if big else 0.45)
            xa = x0 if (k // 5) % 2 == 0 else x1 - wl
            c.drawRect(skia.Rect.MakeLTRB(xa, yy - self.h * 0.010, xa + wl, yy), paint((30, 30, 32), 0.85 * a))
        lv = self.level(t)
        if lv > 0.05:
            F = skia.Rect.MakeLTRB(x0 - 10, self.py(lv), x1 + 10, self.y + 30)
            c.drawRect(F, paint(ACCENT, 0.42 * a))
            c.drawLine(x0 - 40, self.py(lv), x1 + 40, self.py(lv), paint(ACCENT_DEEP, a, stroke=12))
        c.drawRect(R, paint((120, 112, 100), 0.9 * a, stroke=5))
        if self.numbers:
            for v in (0, 50, 100):
                draw_text(c, res, str(v), x0 - 30, self.py(v) + self.size * 0.34, self.size, "cond", MUTE, a, 0.02, "right")


class FallRow(ShareRow):
    """4F: ShareRow whose steps may go DOWN as well as up: steps=[(t, k), ...] with k fractional; each step moves every phone's
    fill from the last step's value to the new one (phones change one after another, 0.08 s apart, from the moving end)."""

    def fill(self, i, t):
        f, prev = 0.0, 0.0
        for (ts, ks) in self.steps:
            target = clamp(ks - i)
            if abs(target - f) > 1e-9:
                if ks >= prev:
                    j = max(0, i - int(prev))
                else:
                    j = max(0, math.ceil(prev) - 1 - i)
                f = f + (target - f) * ramp(t, ts + 0.08 * j, 0.2)
            prev = ks
        return f


def _draw_person(c, x, y, s, rgb, a):
    """a small GENERIC standing figure (a pictogram): head and shoulders-to-feet body, (x, y) = the feet's centre, s = height"""
    c.drawCircle(x, y - s * 0.86, s * 0.12, paint(rgb, a))
    p = skia.Path()
    p.moveTo(x - s * 0.20, y - s * 0.70); p.lineTo(x + s * 0.20, y - s * 0.70)
    p.lineTo(x + s * 0.17, y - s * 0.30); p.lineTo(x + s * 0.09, y); p.lineTo(x - s * 0.09, y); p.lineTo(x - s * 0.17, y - s * 0.30)
    p.close()
    c.drawPath(p, paint(rgb, a))


class People(Item):
    """4F / 5B / 5E: a COUNT of people as n small GENERIC figures (one figure = a stated number) in a grid, laid out pale and
    LIT (dark ink) in steps: steps=[(t, k), ...] (k may be fractional: the last figure drawn to its part from the feet up;
    figures light one after another, `each` s apart). move=(t, dur, dx, dy) walks the whole group. (x, y) = the grid's TOP-LEFT.
    People(x, y, n, cols, s, gap, t_in, steps, move=None, each=0.03, rgb=INK)"""
    z = 27

    def __init__(self, x, y, n, cols, s, gap, t_in, steps=(), move=None, each=0.03, rgb=None, pale=0.75, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cols, self.s, self.gap, self.steps, self.move, self.each = x, y, n, cols, s, gap, list(steps), move, each
        self.rgb = rgb if rgb is not None else INK
        self.pale = pale

    def pitch(self):
        return self.s * 0.52 + self.gap

    def size(self):
        rows = math.ceil(self.n / self.cols)
        return (self.cols - 1) * self.pitch() + self.s * 0.44, rows * self.s + (rows - 1) * self.gap * 1.6

    def _off(self, t):
        if not self.move:
            return 0.0, 0.0
        tm, dur, dx, dy = self.move
        u = ease_in_out(ramp(t, tm, dur))
        return dx * u, dy * u

    def bounds(self, res):
        W, H = self.size()
        dx = abs(self.move[2]) if self.move else 0
        return skia.Rect.MakeXYWH(self.x - 300 - dx, self.y - 300, W + 600 + 2 * dx, H + 600)

    def cues(self):
        return [("tick", ts, 0.3, {}) for (ts, _) in self.steps] if self.sfx else []

    def lit(self, i, t):
        f, prev = 0.0, 0.0
        for (ts, ks) in self.steps:
            target = clamp(ks - i)
            if target > f:
                j = max(0, i - int(prev))
                f = f + (target - f) * ramp(t, ts + self.each * j, 0.15)
            prev = ks
        return f

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        ox, oy = self._off(t)
        N = math.ceil(self.n - 1e-9)
        for i in range(N):
            r, cc = divmod(i, self.cols)
            x = self.x + ox + self.s * 0.22 + cc * self.pitch()
            y = self.y + oy + self.s + r * (self.s + self.gap * 1.6)
            part = min(1.0, self.n - i)
            f = self.lit(i, t)
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(x - self.s, y - self.s * 1.1 * part - 2, x + self.s, y + 4))
            _draw_person(c, x, y, self.s, (172, 152, 118), a * self.pale)              # laid out pale (unlit)
            if f > 0.001:
                c.clipRect(skia.Rect.MakeLTRB(x - self.s, y - self.s * 1.1 * min(part, f) - 2, x + self.s, y + 4))
                _draw_person(c, x, y, self.s, self.rgb, a)
            c.restore()


class VBars(Item):
    """4F: plain vertical bars on ONE scale drawn up from a base line: bars=[(x, h, t, rgb), ...] (each rises to h over
    0.45 s from t); a base line from x0 to x1. VBars(x0, x1, y_base, bars, t_in, w=150)"""
    z = 26

    def __init__(self, x0, x1, y_base, bars, t_in, w=150.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.bars, self.w = x0, x1, y_base, list(bars), w

    def bounds(self, res):
        hmax = max(b[1] for b in self.bars) if self.bars else 0
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - hmax - 300, self.x1 + 200, self.y + 200)

    def cues(self):
        return [("tick", b[2], 0.3, {}) for b in self.bars] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for (bx, h, tb, rgb) in self.bars:
            u = ease_out_cubic(ramp(t, tb, 0.45))
            if u <= 0:
                continue
            R = skia.Rect.MakeLTRB(bx - self.w / 2, self.y - max(6.0, h * u), bx + self.w / 2, self.y)
            c.drawRect(R.makeOffset(10, 14), paint((0, 0, 0), 0.25 * a, blur=10))
            c.drawRect(R, paint(rgb, a))
        c.drawLine(self.x0, self.y, self.x1, self.y, paint(INK, 0.85 * a, stroke=8))


# ====================================================================== Added in stage 4 (chapter VI and the finale)

class Transistor(Item):
    """6B: a GENERIC transistor drawn as its circuit symbol in ink on the deck (a circle; the base bar with its lead; the
    collector and the emitter leads, the emitter's arrow), lit violet at lit_t (the symbol's lines draw on from t_in over
    0.4 s, pale). (x, y) = centre, s = the circle's radius. Transistor(x, y, s, t_in, lit_t)"""
    z = 26

    def __init__(self, x, y, s, t_in, lit_t, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.lit_t = x, y, s, lit_t

    def bounds(self, res):
        R = self.s * 2.6
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("pencil", self.lit_t, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.35)
        s, x, y = self.s, self.x, self.y
        rgb = _mix(GHOST, INK, v)
        p = paint(rgb, a, stroke=s * 0.07); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawCircle(x, y, s, p)
        bx = x - s * 0.32
        c.drawLine(bx, y - s * 0.55, bx, y + s * 0.55, paint(rgb, a, stroke=s * 0.13))      # the base bar
        c.drawLine(x - s * 1.9, y, bx, y, p)                                                 # the base lead
        c.drawLine(bx, y - s * 0.25, x + s * 0.42, y - s * 0.72, p)                          # collector
        c.drawLine(x + s * 0.42, y - s * 0.72, x + s * 0.42, y - s * 1.9, p)
        c.drawLine(bx, y + s * 0.25, x + s * 0.42, y + s * 0.72, p)                          # emitter
        c.drawLine(x + s * 0.42, y + s * 0.72, x + s * 0.42, y + s * 1.9, p)
        ang = math.atan2(0.47, 0.74)                                                         # the emitter's arrow
        hx, hy = x + s * 0.30, y + s * 0.645
        ar = skia.Path()
        L_ = s * 0.32
        ar.moveTo(hx, hy)
        ar.lineTo(hx - L_ * math.cos(ang - 0.45), hy - L_ * math.sin(ang - 0.45))
        ar.lineTo(hx - L_ * math.cos(ang + 0.45), hy - L_ * math.sin(ang + 0.45))
        ar.close()
        c.drawPath(ar, paint(_mix(GHOST, ACCENT, v), a))
        if v > 0:
            c.drawCircle(x, y, s * (1.0 + 0.10 * v), paint(ACCENT, 0.9 * a * v, stroke=s * 0.06))


class TagPhone(Item):
    """6B: a GENERIC touch-screen phone lying on the deck (draw_smartphone: no real model) with a small paper NAME TAG tied
    to it by a string; the tag's word (plain type, e.g. NOKIA: the name lent under licence) is printed at lit_t; the
    phone lights at phone_t. (x, y) = the phone's centre. TagPhone(x, y, h, t_in, phone_t, lit_t, text, size)"""
    z = 26

    def __init__(self, x, y, h, t_in, phone_t, lit_t, text, size=86, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.h, self.phone_t, self.lit_t, self.text, self.size = x, y, h, phone_t, lit_t, text, size

    def _tag(self, res):
        tw_ = kit.text_width(res, self.text, self.size, "cond", 0.06)
        w, h = tw_ + self.size * 1.3, self.size * 1.7
        cx, cy = self.x + self.h * 0.95 + w / 2, self.y - self.h * 0.18
        return cx, cy, w, h

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.h, self.y - self.h, self.h * 4.5, self.h * 2)

    def texts_for_check(self, res):
        cx, cy, w, h = self._tag(res)
        return [(self.text, self.size, "cond", (cx + self.size * 0.15, cy + self.size * 0.34))]

    def cues(self):
        return [("slide", self.lit_t, 0.25, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        w = self.h * 0.5
        draw_smartphone(c, self.x, self.y, w, self.h, a=a, lit=ramp(t, self.phone_t, 0.3))
        cx, cy, tw_, th = self._tag(res)
        v = ramp(t, self.lit_t, 0.3)
        sp = paint(_shade(ROPE, 0.8), a, stroke=7); sp.setStrokeCap(skia.Paint.kRound_Cap)
        pth = skia.Path(); pth.moveTo(self.x + w * 0.38, self.y - self.h * 0.40)
        pth.cubicTo(self.x + w * 0.9, self.y - self.h * 0.55, cx - tw_ / 2 - 80, cy - 60, cx - tw_ / 2 + 20, cy)
        c.drawPath(pth, sp)
        R = skia.Rect.MakeXYWH(cx - tw_ / 2, cy - th / 2, tw_, th)
        tag = skia.Path(); tag.moveTo(R.left() + th * 0.35, R.top()); tag.lineTo(R.right(), R.top())
        tag.lineTo(R.right(), R.bottom()); tag.lineTo(R.left() + th * 0.35, R.bottom()); tag.lineTo(R.left(), cy); tag.close()
        sh_ = skia.Path(tag); sh_.offset(10, 14)
        c.drawPath(sh_, paint((0, 0, 0), 0.25 * a, blur=10))
        c.drawPath(tag, paint(_mix((226, 218, 200), PAPER, v), a))
        c.drawPath(tag, paint((150, 138, 118), 0.7 * a, stroke=4))
        c.drawCircle(R.left() + th * 0.30, cy, th * 0.09, paint((150, 138, 118), a, stroke=4))
        draw_text(c, res, self.text, cx + self.size * 0.15, cy + self.size * 0.34, self.size, "cond",
                  _mix((176, 164, 146), INK, v), a, 0.06, "center")


class ShareCerts(Item):
    """6B: an ILLUSTRATION of a deal paid IN SHARES: three generic share certificates fanned on the deck (paper, a double
    border, grey rows, no company name, no figures), a violet seal pressed on the top one at seal_t.
    (x, y) = centre, w = one certificate's width. ShareCerts(x, y, w, t_in, seal_t)"""
    z = 27

    def __init__(self, x, y, w, t_in, seal_t, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.seal_t = x, y, w, seal_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.w, self.w * 2, self.w * 2)

    def cues(self):
        return [("stamp", self.seal_t, 0.25, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        w, h = self.w, self.w * 0.64
        for k, (dx, dy, rot) in enumerate(((-w * 0.16, h * 0.10, -7.0), (w * 0.08, -h * 0.04, 4.0), (0.0, h * 0.02, -1.0))):
            c.save(); c.translate(self.x + dx, self.y + dy); c.rotate(rot)
            R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
            c.drawRect(R.makeOffset(12, 18), paint((0, 0, 0), 0.28 * a, blur=12))
            pp = skia.Paint(); pp.setAlphaf(a)
            _tile(c, paper_tex(), R, 900.0, pp, off=(R.left() + 31 * k, R.top()))
            c.drawRect(R.makeInset(w * 0.035, w * 0.035), paint((150, 128, 104), 0.9 * a, stroke=6))
            c.drawRect(R.makeInset(w * 0.06, w * 0.06), paint((150, 128, 104), 0.7 * a, stroke=3))
            if k == 2:
                for r_ in range(4):
                    yy = -h * 0.22 + r_ * h * 0.15
                    ln = w * (0.62 if r_ else 0.40)
                    c.drawRoundRect(skia.Rect.MakeXYWH(-w * 0.36, yy, ln, h * 0.05), 6, 6, paint((192, 184, 170), 0.9 * a))
                v = ease_out_back(ramp(t, self.seal_t, 0.25)) if t >= self.seal_t else 0.0
                if v > 0:
                    sx, sy, sr = w * 0.30, h * 0.20, h * 0.17 * v
                    c.drawCircle(sx, sy, sr, paint(ACCENT, 0.92 * a))
                    c.drawCircle(sx, sy, sr * 0.74, paint((236, 224, 255), 0.6 * a, stroke=4))
            c.restore()


class MarkedLogs(Item):
    """6C: a stack of n LOG ENDS (end grain) in rows, each STAMPED in turn with a violet timber mark (the owner's mark a
    log floater hammers into a log's end: here a picture of a patent, ONE MARKED LOG = a stated number of patent
    families). Laid out unmarked from t_in; the marks go on one after another from mark_t0 to mark_t1.
    (x, y) = the TOP-LEFT log's centre. MarkedLogs(x, y, n, cols, d, pitch, t_in, mark_t0, mark_t1)"""
    z = 26

    def __init__(self, x, y, n, cols, d, pitch, t_in, mark_t0, mark_t1, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cols, self.d, self.pitch = x, y, n, cols, d, pitch
        self.t0, self.t1 = mark_t0, mark_t1

    def _pos(self, i):
        r, cc = divmod(i, self.cols)
        return self.x + cc * self.pitch + (self.pitch * 0.5 if r % 2 else 0.0), self.y + r * self.pitch * 0.88

    def t_of(self, i):
        return self.t0 + (self.t1 - self.t0) * i / max(1, self.n - 1)

    def bounds(self, res):
        rows = math.ceil(self.n / self.cols)
        return skia.Rect.MakeXYWH(self.x - self.d * 2, self.y - self.d * 2, self.cols * self.pitch + self.d * 4,
                                  rows * self.pitch + self.d * 4)

    def cues(self):
        return [("knock", self.t0, 0.3, {}), ("knock", self.t1, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        d = self.d
        for i in range(self.n):
            x, y = self._pos(i)
            c.drawCircle(x + d * 0.06, y + d * 0.09, d * 0.5, paint((0, 0, 0), 0.26 * a, blur=d * 0.08))
            c.drawCircle(x, y, d * 0.5, paint(_shade(BARK, 1.0 + 0.15 * (_hash(i * 1.7) - 0.5)), a))
            c.drawCircle(x, y, d * 0.42, paint(_shade(LOGEND, 0.96 + 0.08 * _hash(i * 2.3)), a))
            for k_ in (0.30, 0.19):
                c.drawCircle(x + d * 0.02, y - d * 0.01, d * k_, paint(_shade(LOGEND, 0.80), 0.5 * a, stroke=max(1.0, d * 0.022)))
            v = ramp(t, self.t_of(i), 0.12)
            if v > 0:                                                  # the timber mark: a chevron over a bar, hammered in
                m = d * 0.24 * (1.25 - 0.25 * v)
                p = paint(ACCENT, 0.95 * a * v, stroke=d * 0.075); p.setStrokeCap(skia.Paint.kRound_Cap)
                p.setStrokeJoin(skia.Paint.kRound_Join)
                pth = skia.Path(); pth.moveTo(x - m, y + m * 0.25); pth.lineTo(x, y - m * 0.75); pth.lineTo(x + m, y + m * 0.25)
                c.drawPath(pth, p)
                c.drawLine(x - m, y + m * 0.85, x + m, y + m * 0.85, p)


class TagField(Item):
    """6C: n small paper LICENCE TAGS in a grid (one tag = one licensee), laid out pale and inked one after another from
    fill_t0 to fill_t1; tag `pick` (an index) is left blank in the grid (it is shown pulled out, by the caller).
    (x, y) = TOP-LEFT. TagField(x, y, n, cols, w, h, gap, t_in, fill_t0, fill_t1, pick=None)"""
    z = 26

    def __init__(self, x, y, n, cols, w, h, gap, t_in, fill_t0, fill_t1, pick=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cols, self.w, self.h, self.gap = x, y, n, cols, w, h, gap
        self.t0, self.t1, self.pick = fill_t0, fill_t1, pick

    def pos(self, i):
        r, cc = divmod(i, self.cols)
        return self.x + cc * (self.w + self.gap) + self.w / 2, self.y + r * (self.h + self.gap) + self.h / 2

    def size(self):
        rows = math.ceil(self.n / self.cols)
        return self.cols * (self.w + self.gap) - self.gap, rows * (self.h + self.gap) - self.gap

    def bounds(self, res):
        W, H = self.size()
        return skia.Rect.MakeXYWH(self.x - 100, self.y - 100, W + 200, H + 200)

    def cues(self):
        return [("patter", self.t0, 0.25, {"dur": max(0.3, self.t1 - self.t0)})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for i in range(self.n):
            x, y = self.pos(i)
            R = skia.Rect.MakeXYWH(x - self.w / 2, y - self.h / 2, self.w, self.h)
            if i == self.pick:
                c.drawRect(R, paint(MUTE, 0.6 * a, stroke=3))
                continue
            v = ramp(t, self.t0 + (self.t1 - self.t0) * i / max(1, self.n - 1), 0.1)
            c.drawRect(R, paint(_mix((214, 198, 166), PAPER, v), a))
            c.drawRect(skia.Rect.MakeXYWH(R.left(), R.top(), self.w * 0.18, self.h), paint(_mix((196, 178, 144), ACCENT, v), a))
            if v > 0:
                c.drawRect(skia.Rect.MakeXYWH(R.left() + self.w * 0.30, y - self.h * 0.10, self.w * 0.55, self.h * 0.2),
                           paint((150, 140, 124), 0.8 * a * v))


class LessonPlank(Item):
    """6E: a lesson on a long plank NAILED to the deck: a numeral in a violet roundel, the lesson in dark stencil type, a
    small sub (hidden until lit); laid out pale (the plank and a faint numeral), lit at lit_t: the type darkens, the roundel
    fills violet and two nail heads go in. (x, y) = centre. LessonPlank(x, y, w, h, t_in, lit_t, num, text, sub='')"""
    z = 26

    def __init__(self, x, y, w, h, t_in, lit_t, num, text, sub="", size=100, sub_size=72, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.num, self.text, self.sub = x, y, w, h, lit_t, num, text, sub
        self.size, self.sub_size = size, sub_size

    def _tx(self):
        return -self.w / 2 + self.h * 1.15

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 2, self.w * 2, self.h * 4)

    def cues(self):
        return [("knock", self.lit_t, 0.35, {})] if self.sfx else []

    def _ys(self):
        return (-self.h * 0.02, self.h * 0.32) if self.sub else (self.size * 0.34, None)

    def texts_for_check(self, res):
        y1, y2 = self._ys()
        tx = self.x + self._tx()
        w1 = kit.text_width(res, self.text, self.size, "cond", 0.03)
        out = [(self.text, self.size, "cond", (tx + w1 / 2, self.y + y1)),
               (self.num, self.h * 0.50, "sten", (self.x - self.w / 2 + self.h * 0.58, self.y + self.h * 0.18))]
        if self.sub:
            w2 = kit.text_width(res, self.sub, self.sub_size, "cond", 0.05)
            out.append((self.sub, self.sub_size, "cond", (tx + w2 / 2, self.y + y2)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3)
        c.save(); c.translate(self.x, self.y)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(18, 26), paint((0, 0, 0), 0.30 * a, blur=16))
        pp = skia.Paint(); pp.setAlphaf(a)
        c.save(); c.clipRect(R)
        _tile(c, pine_tex(), R, 900.0, pp, off=(R.left() + 37 + self.y * 0.1, R.top() + 11))
        c.drawRect(R, paint((255, 248, 230), 0.20 * a))
        c.restore()
        c.drawRect(R, paint(_shade(PINE_DK, 0.75), 0.8 * a, stroke=6))
        rx, rr = -self.w / 2 + self.h * 0.58, self.h * 0.36
        c.drawCircle(rx, 0, rr, paint(_mix((206, 188, 152), ACCENT, v), a))
        draw_text(c, res, self.num, rx, self.h * 0.18, self.h * 0.50, "sten", _mix((178, 160, 126), (250, 246, 255), v), a,
                  0.0, "center")
        y1, y2 = self._ys()
        draw_text(c, res, self.text, self._tx(), y1, self.size, "cond", _mix(DIMTXT, INK, v), a, 0.03, "left")
        if self.sub and v > 0:
            draw_text(c, res, self.sub, self._tx(), y2, self.sub_size, "cond", MUTE, a * v, 0.05, "left")
        if v > 0:                                                      # two nail heads go in
            for nx in (self.w / 2 - 60, self.w / 2 - 150):
                u = ease_out_back(ramp(t, self.lit_t + (0.0 if nx > self.w / 2 - 100 else 0.08), 0.18))
                c.drawCircle(nx, 0, 17 * u, paint((70, 64, 60), a))
                c.drawCircle(nx - 4, -4, 7 * u, paint((150, 144, 138), a))
        c.restore()


class RaftField(Item):
    """6F: SURVIVORSHIP BIAS as a picture (an ILLUSTRATION): a field of small rafts on a patch of drawn water, all pale at
    first; at dark_t all but one sink to dark shapes (the untold stories), at lit_t the one left gets a violet ring (the
    story everyone tells). (x, y) = TOP-LEFT of the water patch, w x h; cols x rows rafts; `keep` = the index kept.
    RaftField(x, y, w, h, cols, rows, t_in, dark_t, lit_t, keep=0)"""
    z = 26

    def __init__(self, x, y, w, h, cols, rows, t_in, dark_t, lit_t, keep=0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.cols, self.rows = x, y, w, h, cols, rows
        self.dark_t, self.lit_t, self.keep = dark_t, lit_t, keep

    def pos(self, i):
        r, cc = divmod(i, self.cols)
        px, py = self.w / self.cols, self.h / self.rows
        return (self.x + px * (cc + 0.5) + px * 0.12 * (_hash(i * 3.1) - 0.5),
                self.y + py * (r + 0.5) + py * 0.14 * (_hash(i * 5.7) - 0.5))

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 200, self.w + 400, self.h + 400)

    def cues(self):
        return [("splash", self.dark_t, 0.25, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x, self.y, self.w, self.h)
        c.drawRoundRect(R, 30, 30, paint(WATER, 0.92 * a))
        c.drawRoundRect(R, 30, 30, paint(WATER_SH, 0.8 * a, stroke=8))
        for k in range(9):                                            # a few flow streaks
            yy = self.y + self.h * (0.08 + 0.84 * _hash(k * 2.3))
            x0 = self.x + self.w * 0.9 * _hash(k * 4.1)
            ln = self.w * (0.08 + 0.12 * _hash(k * 6.7))
            x0 = (x0 + t * 60) % (self.w * 0.95) + self.x
            c.drawLine(x0, yy, min(self.x + self.w - 20, x0 + ln), yy, paint(WATER_HI, 0.16 * a, stroke=5))
        n = self.cols * self.rows
        rw, rh = self.w / self.cols * 0.62, self.h / self.rows * 0.50
        for i in range(n):
            x, y = self.pos(i)
            rot = 8 * (_hash(i * 7.3) - 0.5)
            dark = 0.0 if i == self.keep else ramp(t, self.dark_t + 0.03 * (i % 7), 0.4)
            c.save(); c.translate(x, y); c.rotate(rot)
            Rr = skia.Rect.MakeXYWH(-rw / 2, -rh / 2, rw, rh)
            c.drawRect(Rr.makeOffset(6, 9), paint((0, 0, 0), 0.30 * a * (1 - dark), blur=6))
            col = _mix(PINE, (82, 76, 66), dark)                       # sunk: a dark, wet raft (still a shape)
            c.drawRect(Rr, paint(col, a * (1 - 0.25 * dark)))
            for s_ in range(1, 4):
                yy = -rh / 2 + rh * s_ / 4
                c.drawLine(-rw / 2, yy, rw / 2, yy, paint(_shade(col, 0.82), 0.6 * a * (1 - 0.6 * dark), stroke=2))
            c.restore()
            if i == self.keep:
                v = ramp(t, self.lit_t, 0.35)
                if v > 0:
                    c.drawCircle(x, y, max(rw, rh) * (0.72 + 0.05 * v), paint(ACCENT_LT, 0.95 * a * v, stroke=10))


class MastRow(Item):
    """6D: n GENERIC lattice masts (draw_mast) in a row on the deck, laid out in ink; at lit_t their radio arcs light violet
    and a soft violet pulse spreads from each (networks in use). (x, y) = the row's centre at the masts' feet.
    MastRow(x, y, n, pitch, s, t_in, lit_t)"""
    z = 26

    def __init__(self, x, y, n, pitch, s, t_in, lit_t, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.pitch, self.s, self.lit_t = x, y, n, pitch, s, lit_t

    def bounds(self, res):
        W = self.n * self.pitch + 800 * self.s
        return skia.Rect.MakeXYWH(self.x - W / 2, self.y - 700 * self.s, W, 900 * self.s)

    def cues(self):
        return [("blip", self.lit_t, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3)
        s = self.s
        for k in range(self.n):
            mx = self.x + (k - (self.n - 1) / 2) * self.pitch
            draw_mast(c, mx, self.y, s, INK, a)
            if v > 0:
                for j in (1, 2, 3):
                    R = skia.Rect.MakeXYWH(mx - 40 * s * j, self.y - 300 * s - 40 * s * j, 80 * s * j, 80 * s * j)
                    for st in (-60, 120):
                        pth = skia.Path(); pth.addArc(R, st, 120)
                        c.drawPath(pth, paint(ACCENT, 0.9 * a * v * (1.0 - 0.18 * j), stroke=6 * s))
                u = ramp(t, self.lit_t + 0.12 * k, 1.1)
                if 0 < u < 1:
                    c.drawCircle(mx, self.y - 300 * s, 80 * s + 420 * s * ease_out_cubic(u),
                                 paint(ACCENT, 0.5 * a * (1 - u), stroke=6 * s))


class Halo(Item):
    """Finale: a soft violet glow round a world rect (seen from far away: a few screen px of light), rising over dur from
    t_in, held, settling to `rest` from t_down. (x, y) = centre, w x h, width = the glow's reach (world px).
    Halo(x, y, w, h, t_in, width=500, dur=0.6, t_down=None, rest=0.45, strength=0.6)"""
    z = 70

    def __init__(self, x, y, w, h, t_in, width=500.0, dur=0.6, t_down=None, rest=0.45, strength=0.6, t_out=None, z=None,
                 sfx=False, rgb=ACCENT_LT):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.width, self.dur = x, y, w, h, width, dur
        self.t_down, self.rest, self.strength, self.rgb = t_down, rest, strength, rgb

    def bounds(self, res):
        m = self.width * 3
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - m, self.y - self.h / 2 - m, self.w + 2 * m, self.h + 2 * m)

    def level(self, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        if self.t_down is not None:
            u = u * (1 - (1 - self.rest) * ease_in_out(ramp(t, self.t_down, 1.2)))
        return u * self.fade(t)

    def draw(self, c, res, t):
        u = self.level(t)
        if u <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRoundRect(R, self.width * 0.5, self.width * 0.5,
                        paint(self.rgb, 0.55 * self.strength * u, stroke=self.width * 0.9, blur=self.width * 0.6))
        c.drawRoundRect(R, self.width * 0.3, self.width * 0.3, paint(self.rgb, 0.9 * self.strength * u, stroke=self.width * 0.22))


def river_path_pts(x_start=None, step=400.0):
    """the river's centre line, downstream, as a list of world points (row 1 from x_start, the five bends, row 6 to the
    world's left edge): for the finale's glint."""
    pts = []
    for ch in range(1, NROW + 1):
        y = row_y(ch)
        xl, xr = reach_x(ch)
        if ch == 1 and x_start is not None:
            xl = x_start
        xs = (xl, xr) if ch % 2 == 1 else (xr, xl)
        n = max(2, int(abs(xs[1] - xs[0]) // step))
        pts += [(xs[0] + (xs[1] - xs[0]) * i / n, y) for i in range(n + 1)]
        if ch < NROW:
            side = 1 if ch % 2 == 1 else -1
            xc = XB_R if side > 0 else XB_L
            yc = (row_y(ch) + row_y(ch + 1)) / 2
            r = (BEND_R0 + BEND_R1) / 2
            m = int(math.pi * r // step)
            for i in range(1, m):
                ang = -math.pi / 2 + math.pi * i / m
                pts.append((xc + side * r * math.cos(ang), yc + r * math.sin(ang)))
    return pts


class Glint(Item):
    """Finale: a soft violet GLINT running down the whole river (from x_start on row 1, through the five bends, out at the
    bottom left) from t_in to t_end: a bright head and a fading tail of `tail` world px, light only (screen-blended),
    leaving a faint sheen that fades. Glint(t_in, t_end, x_start=None, width=900, tail=40000)"""
    z = 72

    def __init__(self, t_in, t_end, x_start=None, width=900.0, tail=40000.0, t_out=None, z=None, sfx=False, rgb=ACCENT_LT):
        super().__init__(t_in, t_out, z, sfx)
        self.t_end, self.width, self.tail, self.rgb = t_end, width, tail, rgb
        self.pts = river_path_pts(x_start)
        self.cum = [0.0]
        for (x0, y0), (x1, y1) in zip(self.pts, self.pts[1:]):
            self.cum.append(self.cum[-1] + math.hypot(x1 - x0, y1 - y0))
        self.total = self.cum[-1]

    def visible(self, t):
        return self.t_in - 0.01 <= t < self.t_end + 2.5

    def bounds(self, res):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 2000, min(ys) - 2000, max(xs) + 2000, max(ys) + 2000)

    def _sub(self, s0, s1):
        p = skia.Path()
        first = True
        for (x, y), cs in zip(self.pts, self.cum):
            if cs < s0 or cs > s1:
                continue
            (p.moveTo if first else p.lineTo)(x, y)
            first = False
        return p

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ease_in_out(ramp(t, self.t_in, self.t_end - self.t_in))
        head = u * (self.total + self.tail)
        fade_all = 1.0 - ramp(t, self.t_end, 2.0)
        c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kScreen))
        nseg = 10
        for k in range(nseg):                                        # the tail, brighter toward the head
            s1 = head - self.tail * k / nseg
            s0 = head - self.tail * (k + 1) / nseg
            if s1 <= 0 or s0 >= self.total:
                continue
            al = (1.0 - k / nseg) ** 1.6
            pth = self._sub(max(0.0, s0), min(self.total, s1))
            c.drawPath(pth, paint(self.rgb, 0.55 * al * fade_all, stroke=self.width * (0.6 + 0.4 * al), blur=self.width * 0.5))
        if 0 < head < self.total:
            hx, hy = self.pts[min(len(self.pts) - 1, max(0, next((i for i, cs in enumerate(self.cum) if cs >= head), len(self.pts) - 1)))]
            c.drawCircle(hx, hy, self.width * 1.6, paint(self.rgb, 0.85 * fade_all, blur=self.width * 0.9))
            c.drawCircle(hx, hy, self.width * 0.6, paint((248, 242, 255), 0.9 * fade_all, blur=self.width * 0.3))
        sheen = ramp(t, self.t_in, 0.6) * (1 - ramp(t, self.t_end + 0.3, 2.2))   # a faint sheen on the water it passed
        if sheen > 0:
            pth = self._sub(0.0, min(self.total, head))
            c.drawPath(pth, paint(self.rgb, 0.10 * sheen, stroke=self.width * 1.4, blur=self.width * 0.8))
        c.restore()
