"""L038_maruti_800: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE LINE. An Indian car plant's assembly hall seen from STRAIGHT ABOVE on a winter morning: a pale, swept
concrete floor (saw-cut joints every 2,700 px) crossed by long soft bands of sun from the north-light roof glazing; ONE
steel slat conveyor winds the length of the hall in six rows (one per chapter; rows go DOWN; odd rows run left -> right,
even rows right -> left), turning down to the next row in a 180-degree bend at each end; jade-green painted walkways
above every row; each STATION is a work bay beside the line, outlined in ochre floor paint with its code stencilled at the
top left; square concrete columns and small props (pallets of crates, parts trolleys, steel bins, a hose reel) stand in
the gaps between bays; the J / U plates are big painted floor panels in the end bays (a jade border, the numeral in
firebrick stencil). The conveyor's dark belt runs along the bottom of the frame at the station zoom, under the burned
captions. A single generic small car (the COURIER) rides the line from station to station.
THE UNIT: ONE CAR SHAPE = 1,000 CARS (a tiny die-cut generic car, seen from above); ONE TRAY = 40 SHAPES = 40,000 CARS
(= India's whole car output in a year around 1983). Trays of shapes carry every count of cars on one scale; dashed
chalk outlines are trays not (yet) real (a goal, a plan).
Stations are built from PHYSICAL OBJECTS THAT MOVE AND CHANGE (trays that fill, cars under dust covers that are pulled
off, a share rack whose slider climbs, tags that swing, the belt that runs); manila JOB CARDS on clipboards carry labels
and sources only; floor stencils carry headings; typed RECREATION sheets quote only real words.
ONE accent: FIREBRICK (the colour of the last 800, 18 Jan 2014). Jade (walkways) and ochre (bay lines) are floor paint,
never meaning. Drawn cars are GENERIC shapes (draw_car), never the real 800's design.

Fonts (fonts/<role>.ttf, see fonts/LICENSES.txt): stencil = Big Shoulders Stencil Display 800 (headings, codes, plates;
caps 0.80; has ₹ ≈ → ⅓ ½), fig = the same at 900 (hero figures), cond / condb / label = Rajdhani SemiBold / Bold / Medium
(labels, notes, job cards; caps 0.643; ₹ ≈ × · –; NO ½ ⅓ →), mono / monob = Courier Prime (typed sheets; NO ₹: "Rs."),
hand = Kalam (pencil; ₹).

Written for L038 (stage 1):
    concrete_tex  the floor texture (numpy, periodic, built once a process; tiled with drawImageRect)
    HallBoard     the whole world (floor, joints, walkways, bay lines + codes, columns, props, the belt and its bends, the
                  J / U plates, the legend); far away one cached image; base(c, res, rect, t) redraws it (the belt's slats
                  run while the line moves)
    SunBands      soft bands of sun from the roof glazing, world-fixed, drifting slowly (screen-blended, faint)
    draw_car      a GENERIC small hatchback seen from above (body, glass, roof, mirrors, wheels); draw_token: the unit
    Courier       the car riding the belt: keys [(t, x, y)] (scene.py builds them from the stations and the turns)
    CarTop        a big generic car parked in a bay (optionally with a key tag); lit_t brightens it
    CoveredCar    a car under a grey dust cover with a tag (an OPEN QUESTION); uncover_t pulls the cover off
    TrayYard      trays of car shapes on one scale: n trays (fractional), cols, pitch; lit keys; dashed (goals);
                  `glow` [(i, t)] marks a tray; tray_xy(i), span()
    JobCard       a manila job card on a hardboard clipboard (title + subs): laid out pale, lit on its word
    Stencil       floor-painted stencil type (kit.Txt): ghost until lit_t (or hidden), worn edges
    LitTxt        kit Txt drawn dim until lit_t
    Tag           a manila tag on a string (key tag / price tag): lines; lit_t; a small swing
    ShareRack     a 0-100% rack (vertical): a firebrick slider at keyed levels; marks [(pct, text, t, kind)]
    RecSheet      a typed RECREATION sheet (Courier Prime) quoting only real words; lines highlighted on their words
    Disclaimer    the honesty line fixed in the FRAME (top right) for the money sections (stage 4 decides its use)
Copied from L037 (recoloured / refonted): BoardBand, Veil, Flash, PayoffPlate, NumeralLit, Rule, Arrow, Bracket, Ring,
    Ping, wrap_words, type_fade.
Added in stage 2 (chapters II-III; at the end of this file):
    SeatCar       a generic car with its roof cut away: 2 x 2 seats lit firebrick at seat_t; can ride in (frm -> x, y)
    DashCar       a dashed chalk car outline that eases from L0 to L1 (a larger car shrinking onto a small one)
    EngineCrate   an open pine crate with a generic three-cylinder block; cyl_t lights the bores (front board left plain)
    Chassis       a chalk X-ray of a generic car: drive_t lights / turns the front wheels, disc_t adds discs + calipers
    DateStrip     month slats on the floor (labels, years), a lighting wave, firebrick pins
    Stanchions    queue posts joined by ropes (pop in one by one; closed=True rings an area)
    CalendarRow   n (fractional) calendars on one scale: dashed slots, a drop-in wave, a torn last one; end_x()
    PourYard      TrayYard whose shapes fly in from src (add .flight too: it rides over the caption mask), then lit
    Barrier       a boom barrier seen from above: the striped arm swings down at down_t (a clunk, a small shake)
    QueueCars     a queue of generic small cars that roll up and stall
    Crate         a shipping crate with lid rows (hidden until their lit_t); can ride up off the belt (z 97)
    RubberStamp   ch01's _Stamp generalised (rows [(text, size)], w, h, rot)
    QuoteCard     a typed RECREATION quote card: header, the quote as grey rows until lit_t then typed on, source,
                  highlight bands; the RECREATION footer sits on the header line when it fits
    RollCar       CarTop that rides in along a path (z 97); lit_t brightens it with a polish sweep
    ClipYard      TrayYard drawn inside a world clip rect (e.g. a half tray: 4 columns x 5 rows)
Added in stage 3 (chapters IV-V; at the end of this file):
    KitCrate      a CKD kit crate riding up off the belt; lid stencils hidden until lit; open_t slides the lid off (generic
                  parts in straw: a tyre, a seat, a steering wheel, boxes)
    FeederLanes   roller feeder lanes that draw on downwards, parts boxes riding them towards the main belt
    PegBoard      a steel pegboard: n pegs (1 peg = 1 supplier) hung in a wave from lit_t; holes before; span()
    CoinTray      a tray of ₹1 coins (generic): the first n_lit turn brass in a wave at lit_t; the rest stay dull steel
    Container     a shipping container seen from above, riding in (z 97); roof stencils hidden until lit
    PinField      an ILLUSTRATION (not a map): big-city circles and service pins popping up between them
    ShareGauge    a vertical 0-100 % gauge with firebrick dots, each with its own label rows; dots are never joined
    StepRack      ShareRack whose figure STEPS: keys [(t, pct, year)]; the label shows the new figure + its year at once
                  while the slider slides; '?%' until the first key; control (the 50 % line turns firebrick); ghost4
    Envelope      a sealed manila envelope (wax seal) with rows lit on their words
    Certificate   a share certificate drawn in code (RECREATION; source words only): wave border, rows, footer
    Bundles       a tray of tied share bundles (one size: not to scale) that slide out one by one (leave_t, (dx, dy))
    NamePlate     a steel plate: old stencil lines rolled over and new ones stencilled at swap_t; leave_t slides it off
Added in stage 4 (chapter VI and the finale; at the end of this file; nothing above changed):
    Courier.repaint  [(t, rgb)]: the courier takes a new paint from t (a sheen sweeps over it); () = unchanged
    wind_down     wind_down(board, t0, dur): the line's slats slow evenly to a stop (board.stop_t = t0 + dur)
    CityTiles     an ILLUSTRATION (not a map): n city tiles (rooftops, a street, a little parked car); leave_t: the cars
                  drive out in a wave and each tile is ringed firebrick
    FlapBoard     a split-flap board: '?' in every cell until lit_t, then each cell flips ONCE to its character
    ProfitBars    two steel bars on one scale: a reference bar, and a dashed outline whose solid bar fills to `ratio`
                  at fill_t; cut_t hatches the missing part firebrick
    RunCost       a steel tray with a price tag, a fuel can and a spanner (the costs of a car), brightened in turn
    CautionPanel  a floor-painted caution panel (ochre / dark hatch), a stencilled line lit on its word, small rows
    Glint, GlowBox (L037's, recoloured), LineGlow (the whole line glows softly: every belt and bend)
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


# ====================================================================== palette (a sunlit assembly hall, seen from above)
BG = (58, 60, 58)                 # the hall's walls beyond the floor (seen from above: dark)
FLOOR = (198, 193, 182)           # swept concrete
FLOOR_DK = (168, 163, 152)
FLOOR_LT = (214, 209, 198)
JOINT = (120, 116, 108)           # saw-cut joints
JADE = (62, 132, 108)             # walkway paint (floor paint, not meaning)
JADE_DK = (40, 96, 78)
OCHRE = (204, 160, 60)            # bay lines (floor paint, not meaning)
STEEL = (92, 98, 104)
STEEL_DK = (48, 52, 56)
STEEL_LT = (160, 168, 172)
BELT = (46, 48, 50)
PINE = (214, 184, 136)            # pallet and crate wood
PINE_DK = (160, 126, 82)
CARD = (238, 226, 198)            # manila job cards
CARD_SH = (196, 182, 150)
BOARD_HB = (120, 92, 60)          # hardboard clipboards
PAPER = (247, 244, 235)           # typed sheets
INK = (34, 34, 38)                # type on cards / paper / floor
MUTE = (92, 88, 82)               # notes on cards
FINK = (44, 44, 48)               # stencil paint on the concrete
FMUTE = (88, 86, 82)              # notes stencilled small on the concrete
GHOST = (172, 168, 158)           # unlit stencil (a faint ghost on the concrete)
FIRE = (180, 44, 36)              # THE accent: FIREBRICK
FIRE_LT = (214, 74, 58)           # firebrick as a fill
FIRE_DK = (142, 30, 26)           # firebrick as type on cards
TOKEN = (248, 245, 236)           # a car shape (lit)
TOKEN_SH = (120, 116, 108)
COVER = (150, 152, 150)           # a dust cover
HILITE = (255, 214, 196)          # a pale firebrick marker band on paper (dark type on top)
SH = (30, 28, 26)                 # shadow colour
SH_DX, SH_DY = 0.55, 0.85         # shadows fall down and to the RIGHT (low sun from the upper left)

# ====================================================================== geometry (world px; a 16:9 frame at zoom z = 3840/z x 2160/z)
NROW, NCOL = 6, 6                  # six rows of the line (chapters), six bays (stations) per row
RY = 3000.0                        # row pitch (rows go DOWN)
CX = 5400.0                        # station pitch along a row
SW_W, SW_H = 3660.0, 1580.0        # a station's content box: x +- 1830, y - 800 .. y + 780
BELT_Y = 1065.0                    # the belt's centre line, relative to its row's y
BELT_HW = 185.0                    # half the belt's width (slats)
RAIL_HW = 238.0                    # half the width over the side rails
WALK_Y0, WALK_Y1 = -1080.0, -930.0  # the jade walkway band above each row's bays
PLATE_W, PLATE_H = 3600.0, 1500.0  # the J / U floor panels
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the J / U plate bays: -5400 and 32,400
BEND_R = RY / 2.0                  # the bend's radius (row to row)
X_BEND_L, X_BEND_R = X_LEFT - 2350.0, X_RIGHT + 2350.0   # where the straight belt ends and the bend begins
EXTENT = (X_BEND_L - BEND_R - 1800.0, -2100.0, X_BEND_R + BEND_R + 1800.0, (NROW - 1) * RY + BELT_Y + RAIL_HW + 1500.0)
_TEX = {}


def row_y(ch):
    return (ch - 1) * RY


def belt_y(ch):
    return row_y(ch) + BELT_Y


def bend_x(ch):
    """x where row ch's belt turns down to row ch + 1 (right end for odd rows, left end for even ones)"""
    return X_BEND_R if ch % 2 == 1 else X_BEND_L


def bend_point(ch, u):
    """a point on the bend from row ch to row ch + 1, u in 0..1, and the travel direction (deg)"""
    bx = bend_x(ch)
    cy = belt_y(ch) + BEND_R
    s = 1.0 if ch % 2 == 1 else -1.0
    th = -math.pi / 2 + math.pi * u
    return bx + s * BEND_R * math.cos(th), cy + BEND_R * math.sin(th), math.degrees(th) * s + (0 if s > 0 else 180) + 90 * s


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

def concrete_tex():
    """swept concrete: soft blotches, a fine grain, aggregate specks and a few dark spots (periodic, 1024 px)"""
    if "conc" not in _TEX:
        n = 1024
        big = _periodic_noise(n, 60, 11)
        mid = _periodic_noise(n, 9, 12)
        fine = _periodic_noise(n, 1.1, 13)
        rng = np.random.default_rng(14)
        spec = np.zeros((n, n))
        for _ in range(9000):
            x, y = rng.integers(0, n, 2)
            r = rng.choice([1, 1, 1, 2])
            v = rng.choice([-1.0, 1.0], p=[0.6, 0.4]) * rng.uniform(0.5, 1.0)
            spec[max(0, y - r):y + r, max(0, x - r):x + r] += v
        L = 1.0 + 0.016 * big + 0.013 * mid + 0.026 * fine + 0.06 * spec
        base = np.array(FLOOR, float)
        rgb = base[None, None, :] * L[..., None]
        rgb[..., 2] -= 3 * big                                  # warmer / cooler patches
        _TEX["conc"] = _rgba_img(np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), np.full((n, n), 255, np.uint8)]))
    return _TEX["conc"]


def worn_tex():
    """a speckle mask (alpha = where stencil paint has worn off), periodic 512 px"""
    if "worn" not in _TEX:
        n = 512
        a = _periodic_noise(n, 1.4, 21) + 0.6 * _periodic_noise(n, 6, 22)
        m = np.clip((a - 1.25) * 160, 0, 255).astype(np.uint8)
        arr = np.zeros((n, n, 4), np.uint8); arr[..., 3] = m
        _TEX["worn"] = _rgba_img(arr)
    return _TEX["worn"]


# ====================================================================== cars (generic shapes, never the real design)

def draw_car(c, x, y, L, rot=0.0, body=TOKEN, a=1.0, shadow=True, glass=(58, 66, 74), detail=True):
    """A GENERIC small hatchback seen from above, its nose pointing along +x (rot in degrees). L = length."""
    if a <= 0:
        return
    W = L * 0.47
    c.save(); c.translate(x, y); c.rotate(rot)
    R = skia.Rect.MakeLTRB(-L / 2, -W / 2, L / 2, W / 2)
    if shadow:
        c.save(); c.rotate(-rot)
        sh = skia.Path(); sh.addRRect(skia.RRect.MakeRectXY(R, L * 0.16, L * 0.16))
        m = skia.Matrix(); m.setRotate(rot); sh.transform(m)
        sh.offset(L * 0.05 * SH_DX * 2, L * 0.05 * SH_DY * 2)
        c.drawPath(sh, paint(SH, 0.34 * a, blur=max(2.0, L * 0.04)))
        c.restore()
    if detail:                                                   # tyres peeking out
        for sx in (-0.30, 0.30):
            for sy in (-1, 1):
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(L * sx - L * 0.09, sy * W * 0.47 - W * 0.09,
                                                                       L * 0.18, W * 0.18), L * 0.03, L * 0.03), paint((26, 26, 28), a))
    c.drawRRect(skia.RRect.MakeRectXY(R, L * 0.16, L * 0.17), paint(body, a))
    if detail:
        c.drawRRect(skia.RRect.MakeRectXY(R, L * 0.16, L * 0.17), _vgrad(0, -W / 2, 0, W / 2,
                    [(255, 255, 255, 0.16), (0, 0, 0, 0.0), (0, 0, 0, 0.14)], None, a))
    # windscreen (front), roof, rear glass
    ws = skia.Path()
    ws.moveTo(L * 0.17, -W * 0.36); ws.lineTo(L * 0.30, -W * 0.30); ws.lineTo(L * 0.30, W * 0.30); ws.lineTo(L * 0.17, W * 0.36)
    ws.close()
    c.drawPath(ws, paint(glass, a))
    rw = skia.Path()
    rw.moveTo(-L * 0.30, -W * 0.33); rw.lineTo(-L * 0.38, -W * 0.28); rw.lineTo(-L * 0.38, W * 0.28); rw.lineTo(-L * 0.30, W * 0.33)
    rw.close()
    c.drawPath(rw, paint(glass, a))
    roof = skia.Rect.MakeLTRB(-L * 0.29, -W * 0.36, L * 0.16, W * 0.36)
    c.drawRRect(skia.RRect.MakeRectXY(roof, L * 0.05, L * 0.05), paint(_mix(body, (255, 255, 255), 0.10), a))
    if detail:
        c.drawRRect(skia.RRect.MakeRectXY(roof, L * 0.05, L * 0.05), paint((0, 0, 0), 0.10 * a, stroke=max(1.0, L * 0.006)))
        for sy in (-1, 1):                                       # side glass strips and mirrors
            c.drawRect(skia.Rect.MakeLTRB(-L * 0.27, sy * W * 0.40 - W * 0.025, L * 0.15, sy * W * 0.40 + W * 0.025), paint(glass, 0.55 * a))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(L * 0.13, sy * W * 0.5 - W * 0.06 + sy * W * 0.04, L * 0.05, W * 0.12),
                                              L * 0.02, L * 0.02), paint(_mix(body, (0, 0, 0), 0.25), a))
        c.drawRRect(skia.RRect.MakeRectXY(R, L * 0.16, L * 0.17), paint((0, 0, 0), 0.22 * a, stroke=max(1.0, L * 0.008)))
        # bonnet line and headlamps
        c.drawLine(L * 0.31, -W * 0.30, L * 0.31, W * 0.30, paint((0, 0, 0), 0.10 * a, stroke=max(1.0, L * 0.004)))
        for sy in (-1, 1):
            c.drawOval(skia.Rect.MakeXYWH(L * 0.455, sy * W * 0.30 - W * 0.07, L * 0.035, W * 0.14), paint((250, 246, 220), 0.9 * a))
    c.restore()


def draw_token(c, x, y, L, rgb=TOKEN, a=1.0, ghost=False, rot=-90.0):
    """THE UNIT: one car shape (1,000 cars), nose up by default. ghost=True: an outline only."""
    W = L * 0.47
    c.save(); c.translate(x, y); c.rotate(rot)
    R = skia.Rect.MakeLTRB(-L / 2, -W / 2, L / 2, W / 2)
    rr = skia.RRect.MakeRectXY(R, L * 0.18, L * 0.20)
    if ghost:
        c.drawRRect(rr, paint((176, 178, 176), 0.55 * a, stroke=max(1.0, L * 0.06)))
    else:
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOffset(L * 0.05, L * 0.07), L * 0.18, L * 0.20), paint(SH, 0.25 * a))
        c.drawRRect(rr, paint(rgb, a))
        c.drawRect(skia.Rect.MakeLTRB(L * 0.12, -W * 0.34, L * 0.28, W * 0.34), paint((70, 76, 84), 0.85 * a))
        c.drawRect(skia.Rect.MakeLTRB(-L * 0.38, -W * 0.30, -L * 0.28, W * 0.30), paint((70, 76, 84), 0.6 * a))
    c.restore()


# ====================================================================== the world

class HallBoard(Item):
    """THE LINE, the whole world (see the module docstring).
    HallBoard(stations=[(x, y, code)], ulabels=[(x, y, code)], jlabels=[(x, y, numeral, title, sub, code)],
              extent=EXTENT, legend=(...)). base(c, res, rect, t) draws the plain board inside rect.
    belt_speed: world px a second the slats travel (along each row's direction); 0 stops the line."""
    z = -90

    def __init__(self, stations, ulabels, jlabels, extent=EXTENT, legend=(), belt_speed=150.0):
        super().__init__(-1.0, None, None, False)
        self.stations, self.ulabels, self.jlabels, self.legend = stations, ulabels, jlabels, legend
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.floor = self.rect.makeInset(700, 500)
        self.speed = belt_speed
        self.stop_t = None                                   # stage 4 may stop the line (the last car) at stop_t
        self.legend_rect = skia.Rect.MakeXYWH(X_LEFT - 1800, self.floor.bottom() - 1500, 7600, 900)
        self.props = []
        for ch in range(1, NROW + 1):
            y = row_y(ch)
            for p in range(-1, NCOL):
                xx = (p + 0.5) * CX
                h = _hash(ch * 13.1 + p * 3.7)
                self.props.append((xx, y - 120, h, _hash(p * 9.3 + ch * 1.7)))
        self.cols = []
        for ch in range(1, NROW + 1):
            for p in range(-1, NCOL + 1):
                self.cols.append(((p + 0.5) * CX, row_y(ch) + BELT_Y + 620))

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
            self._belts(c, rect, t, sc)
        else:
            cs = 0.085
            key = ("hallboard", id(self), cs)
            if key not in res.cache:
                R = self.rect
                w, h = int(R.width() * cs) + 2, int(R.height() * cs) + 2
                surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.ColorType.kRGBA_8888_ColorType,
                                                                   skia.AlphaType.kPremul_AlphaType))
                with surf as cc:
                    cc.clear(skia.Color(0, 0, 0, 0)); cc.scale(cs, cs); cc.translate(-R.left(), -R.top())
                    cc.drawRect(R, paint(BG, 1.0))
                    self._static(cc, res, R, cs)
                    self._belts(cc, R, None, cs)
                res.cache[key] = surf.makeImageSnapshot().withDefaultMipmaps()
            img = res.cache[key]
            R = self.rect
            src = skia.Rect.MakeLTRB((rect.left() - R.left()) * cs, (rect.top() - R.top()) * cs,
                                     (rect.right() - R.left()) * cs, (rect.bottom() - R.top()) * cs)
            c.drawImageRect(img, src, rect, SAMPLING, skia.Paint(AntiAlias=True), skia.Canvas.kStrict_SrcRectConstraint)

    # ------------------------------------------------------------------ static floor
    def _static(self, c, res, rect, k):
        c.drawRect(rect, paint(BG, 1.0))
        F = self.floor
        Ri = skia.Rect.MakeLTRB(max(rect.left(), F.left()), max(rect.top(), F.top()),
                                min(rect.right(), F.right()), min(rect.bottom(), F.bottom()))
        if Ri.width() <= 0 or Ri.height() <= 0:
            return
        _tile(c, concrete_tex(), Ri, 1700.0, skia.Paint())
        # the walls' shadow on the floor edge (from above)
        c.save(); c.clipRect(F)
        c.drawRect(skia.Rect.MakeLTRB(F.left(), F.top(), F.right(), F.top() + 500), _vgrad(0, F.top(), 0, F.top() + 500,
                   [(0, 0, 0, 0.32), (0, 0, 0, 0.0)]))
        c.drawRect(skia.Rect.MakeLTRB(F.left(), F.top(), F.left() + 500, F.bottom()), _vgrad(F.left(), 0, F.left() + 500, 0,
                   [(0, 0, 0, 0.30), (0, 0, 0, 0.0)]))
        c.restore()
        c.drawRect(F, paint((30, 30, 30), 0.8, stroke=60))
        # saw-cut joints every 2,700 px
        jp = paint(JOINT, 0.55, stroke=max(3.0, 1.2 / max(k, 0.02)))
        jl = paint((236, 232, 222), 0.35, stroke=max(2.0, 0.8 / max(k, 0.02)))
        x = math.floor(Ri.left() / 2700.0) * 2700.0
        while x < Ri.right():
            c.drawLine(x, Ri.top(), x, Ri.bottom(), jp); c.drawLine(x + 4, Ri.top(), x + 4, Ri.bottom(), jl)
            x += 2700.0
        y = math.floor(Ri.top() / 2700.0) * 2700.0 + 450
        while y < Ri.bottom():
            c.drawLine(Ri.left(), y, Ri.right(), y, jp); c.drawLine(Ri.left(), y + 4, Ri.right(), y + 4, jl)
            y += 2700.0
        for ch in range(1, NROW + 1):
            y = row_y(ch)
            band = skia.Rect.MakeLTRB(X_BEND_L - 200, y - 1300, X_BEND_R + 200, y + BELT_Y + 900)
            if not _rect_hit(rect, band):
                continue
            # the jade walkway above the bays, white edge lines
            wk = skia.Rect.MakeLTRB(X_BEND_L + 300, y + WALK_Y0, X_BEND_R - 300, y + WALK_Y1)
            if _rect_hit(rect, wk.makeOutset(0, 60)):
                c.drawRect(wk, paint(JADE, 0.92))
                c.save(); c.clipRect(wk); _tile(c, worn_tex(), wk, 700.0, paint(FLOOR, 0.55)); c.restore()
                for yy in (wk.top() - 26, wk.bottom() + 26):
                    c.drawLine(wk.left(), yy, wk.right(), yy, paint((236, 234, 226), 0.85, stroke=18))
                # walking-figure-free chevrons every bay (direction of the line)
                d = 1 if ch % 2 == 1 else -1
                xx = math.floor(max(rect.left(), wk.left()) / 900.0) * 900.0
                while xx < min(rect.right(), wk.right()):
                    p = skia.Path(); p.moveTo(xx - 40 * d, wk.top() + 30); p.lineTo(xx + 40 * d, (wk.top() + wk.bottom()) / 2)
                    p.lineTo(xx - 40 * d, wk.bottom() - 30)
                    c.drawPath(p, paint((236, 234, 226), 0.55, stroke=14))
                    xx += 900.0
            # oil darkening along the line
            ob = skia.Rect.MakeLTRB(X_BEND_L, y + BELT_Y - RAIL_HW - 90, X_BEND_R, y + BELT_Y + RAIL_HW + 90)
            c.drawRect(ob, paint((90, 84, 74), 0.16, blur=40))
        # bays: ochre outlines with corner gaps, the code stencilled at the top left
        for (x, y, code) in self.stations:
            B = skia.Rect.MakeLTRB(x - 1900, y - 880, x + 1900, y + 830)
            if not _rect_hit(rect, B.makeOutset(100, 100)):
                continue
            p = paint(OCHRE, 0.78, stroke=26)
            g = 260.0
            for (x0, y0, x1, y1) in ((B.left() + g, B.top(), B.right() - g, B.top()), (B.left() + g, B.bottom(), B.right() - g, B.bottom()),
                                     (B.left(), B.top() + g, B.left(), B.bottom() - g), (B.right(), B.top() + g, B.right(), B.bottom() - g)):
                c.drawLine(x0, y0, x1, y1, p)
            for (cx_, cy_, sx, sy) in ((B.left(), B.top(), 1, 1), (B.right(), B.top(), -1, 1), (B.left(), B.bottom(), 1, -1), (B.right(), B.bottom(), -1, -1)):
                c.drawLine(cx_, cy_, cx_ + sx * 150, cy_, paint(OCHRE, 0.78, stroke=26))
                c.drawLine(cx_, cy_, cx_, cy_ + sy * 150, paint(OCHRE, 0.78, stroke=26))
            if res is not None and k > 0.05:
                draw_text(c, res, code, B.left() + 30, B.bottom() - 30, 92, "stencil", FMUTE, 0.80, 0.06, "left")
        # columns and props between the bays
        for (x, y) in self.cols:
            Q = skia.Rect.MakeXYWH(x - 170, y - 170, 340, 340)
            if not _rect_hit(rect, Q.makeOutset(300, 300)):
                continue
            drop(c, Q, 0.35, 90, 40)
            c.drawRect(Q, paint((150, 146, 138), 1.0))
            c.drawRect(Q, _vgrad(Q.left(), Q.top(), Q.right(), Q.bottom(), [(255, 255, 255, 0.18), (0, 0, 0, 0.12)]))
            c.drawRect(Q.makeOutset(26, 26), paint(OCHRE, 0.65, stroke=22))
        for (x, y, h1, h2) in self.props:
            if not _rect_hit(rect, skia.Rect.MakeXYWH(x - 900, y - 900, 1800, 1800)):
                continue
            self._prop(c, x, y, h1, h2)
        # plates
        if res is not None:
            for (x, y, code) in self.ulabels:
                if _rect_hit(rect, skia.Rect.MakeXYWH(x - PLATE_W, y - PLATE_H, 2 * PLATE_W, 2 * PLATE_H)):
                    self._panel(c, x, y)
            for (x, y, num, title, sub, code) in self.jlabels:
                if _rect_hit(rect, skia.Rect.MakeXYWH(x - PLATE_W, y - PLATE_H, 2 * PLATE_W, 2 * PLATE_H)):
                    self._panel(c, x, y)
                    self._jplate(c, res, x, y, num, title, sub)
            L_ = self.legend_rect
            if self.legend and _rect_hit(rect, L_.makeOutset(200, 200)):
                c.drawRect(L_, paint(CARD, 0.96)); c.drawRect(L_, paint(BOARD_HB, 0.9, stroke=10))
                for i, s in enumerate(self.legend):
                    sz = (170, 110, 92)[min(i, 2)]
                    draw_text(c, res, s, L_.left() + 120, L_.top() + 240 + i * 230, min(sz, kit.fit(res, s, L_.width() - 240, "cond", 0.04)),
                              "stencil" if i == 0 else "cond", INK if i < 2 else MUTE, 0.95, 0.04, "left")

    def _panel(self, c, x, y):
        R = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
        c.drawRect(R.makeOutset(70, 70), paint(JADE, 0.92))
        c.drawRect(R, paint(FLOOR_LT, 1.0))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.10), (0, 0, 0, 0.06)]))
        c.drawRect(R.makeOutset(70, 70), paint((236, 234, 226), 0.8, stroke=14))

    def _jplate(self, c, res, x, y, num, title, sub):
        R = skia.Rect.MakeXYWH(x - PLATE_W / 2, y - PLATE_H / 2 - 80, PLATE_W, PLATE_H)
        draw_text(c, res, num, R.left() + 230, y + 300, 700, "fig", GHOST, 0.95, 0.0, "left")
        tx = R.left() + 230 + kit.text_width(res, num, 700, "fig", 0.0) + 170
        wmax = R.right() - 180 - tx
        s1 = min(300, kit.fit(res, title, wmax, "stencil", 0.02))
        draw_text(c, res, title, tx, y + 30, s1, "stencil", FINK, 0.96, 0.02, "left")
        s2 = min(118, kit.fit(res, sub, wmax, "cond", 0.06))
        draw_text(c, res, sub, tx, y + 250, s2, "cond", FMUTE, 0.95, 0.06, "left")

    def _prop(self, c, x, y, h1, h2):
        """small things in the gaps between bays: a pallet of crates, a parts trolley, stacked bins, a hose reel"""
        if h1 < 0.34:                                         # a pallet with two crates
            P = skia.Rect.MakeXYWH(x - 520, y - 380, 1040, 760)
            drop(c, P, 0.30, 60, 30)
            for i in range(6):
                c.drawRect(skia.Rect.MakeXYWH(P.left(), P.top() + i * 130, P.width(), 100), paint(PINE, 1.0))
                c.drawRect(skia.Rect.MakeXYWH(P.left(), P.top() + i * 130 + 92, P.width(), 8), paint(PINE_DK, 0.5))
            for j, (dx, dy, w, h) in enumerate(((-480, -340, 520, 380), (40, -300, 440, 620))):
                Q = skia.Rect.MakeXYWH(x + dx, y + dy, w, h)
                drop(c, Q, 0.32, 40, 20)
                c.drawRect(Q, paint(_mix(PINE, (255, 240, 210), 0.25), 1.0))
                c.drawRect(Q.makeInset(30, 30), paint(PINE_DK, 0.55, stroke=10))
                c.drawLine(Q.left() + 30, Q.top() + 30, Q.right() - 30, Q.bottom() - 30, paint(PINE_DK, 0.45, stroke=10))
        elif h1 < 0.60:                                       # a parts trolley with bins
            T = skia.Rect.MakeXYWH(x - 420, y - 560, 840, 1120)
            drop(c, T, 0.32, 50, 26)
            c.drawRRect(skia.RRect.MakeRectXY(T, 40, 40), paint(STEEL, 1.0))
            c.drawRRect(skia.RRect.MakeRectXY(T.makeInset(30, 30), 30, 30), paint(STEEL_LT, 0.55, stroke=12))
            for i in range(3):
                for j in range(2):
                    Bn = skia.Rect.MakeXYWH(T.left() + 70 + j * 360, T.top() + 80 + i * 340, 330, 300)
                    c.drawRect(Bn, paint((118, 124, 128), 1.0)); c.drawRect(Bn.makeInset(26, 26), paint((70, 74, 78), 1.0))
                    for q in range(3):
                        c.drawCircle(Bn.left() + 90 + q * 75, Bn.top() + 150 + 30 * _hash(h2 * 9 + q + i), 26, paint(STEEL_LT, 0.9))
            c.drawLine(T.left() + 100, T.bottom() + 40, T.right() - 100, T.bottom() + 40, paint(STEEL_DK, 1.0, stroke=30))
        elif h1 < 0.82:                                       # stacked steel bins
            for i in range(2):
                for j in range(2):
                    Bn = skia.Rect.MakeXYWH(x - 470 + j * 480, y - 470 + i * 480, 440, 440)
                    drop(c, Bn, 0.30, 40, 20)
                    c.drawRect(Bn, paint((126, 132, 136), 1.0)); c.drawRect(Bn.makeInset(40, 40), paint((84, 90, 94), 1.0))
                    c.drawRect(Bn.makeInset(40, 40), _vgrad(0, Bn.top(), 0, Bn.bottom(), [(0, 0, 0, 0.25), (0, 0, 0, 0.0)]))
        else:                                                 # a hose reel on its stand
            drop(c, skia.Rect.MakeXYWH(x - 420, y - 420, 840, 840), 0.3, 50, 30, rr=420)
            c.drawCircle(x, y, 420, paint((60, 64, 68), 1.0))
            for r in range(380, 120, -42):
                c.drawCircle(x, y, r, paint((44, 112, 90), 1.0, stroke=36))
            c.drawCircle(x, y, 110, paint(STEEL_LT, 1.0))

    # ------------------------------------------------------------------ the belt (slats run while the line moves)
    def _belts(self, c, rect, t, k):
        for ch in range(1, NROW + 1):
            yb = belt_y(ch)
            x0 = X_BEND_L if ch > 1 or True else X_BEND_L
            S = skia.Rect.MakeLTRB(X_BEND_L, yb - RAIL_HW - 40, X_BEND_R, yb + RAIL_HW + 40)
            if _rect_hit(rect, S):
                self._straight(c, rect, ch, t, k)
            if ch < NROW:
                bx = bend_x(ch)
                Bx = skia.Rect.MakeLTRB(bx - BEND_R - RAIL_HW - 60, yb - RAIL_HW - 60, bx + BEND_R + RAIL_HW + 60, yb + 2 * BEND_R + RAIL_HW + 60)
                if _rect_hit(rect, Bx):
                    self._bend(c, ch, t, k)
            # the line's start (row 1, left) and end (row 6, left): end caps
            for (cx_, cond) in ((X_BEND_L, ch == 1), (X_BEND_L if NROW % 2 == 0 else X_BEND_R, ch == NROW)):
                if cond and _rect_hit(rect, skia.Rect.MakeXYWH(cx_ - 600, yb - 600, 1200, 1200)):
                    E = skia.Rect.MakeLTRB(cx_ - 260, yb - RAIL_HW - 30, cx_ + 20, yb + RAIL_HW + 30)
                    c.drawRRect(skia.RRect.MakeRectXY(E, 60, 60), paint(STEEL_DK, 1.0))
                    c.drawRRect(skia.RRect.MakeRectXY(E.makeInset(30, 30), 40, 40), paint(STEEL, 1.0))

    def _offset(self, t):
        if t is None:
            return 0.0
        te = t if self.stop_t is None else min(t, self.stop_t)
        return te * self.speed

    def _straight(self, c, rect, ch, t, k):
        yb = belt_y(ch)
        x0, x1 = max(X_BEND_L, rect.left() - 100), min(X_BEND_R, rect.right() + 100)
        if x1 <= x0:
            return
        R = skia.Rect.MakeLTRB(x0, yb - RAIL_HW, x1, yb + RAIL_HW)
        c.drawRect(R.makeOffset(30 * SH_DX, 60 * SH_DY), paint(SH, 0.30, blur=30))
        c.drawRect(R, paint(STEEL_DK, 1.0))
        B = skia.Rect.MakeLTRB(x0, yb - BELT_HW, x1, yb + BELT_HW)
        c.drawRect(B, paint(BELT, 1.0))
        pitch = 64.0
        if k * pitch > 2.2:                                         # slats (only when they would show)
            d = 1.0 if ch % 2 == 1 else -1.0
            off = (self._offset(t) * d) % pitch
            xs = math.floor((x0 - off) / pitch) * pitch + off
            sp = paint((70, 72, 74), 1.0); hp = paint((110, 112, 114), 0.7)
            while xs < x1:
                c.drawRect(skia.Rect.MakeLTRB(xs, yb - BELT_HW + 8, xs + pitch - 12, yb + BELT_HW - 8), sp)
                c.drawRect(skia.Rect.MakeLTRB(xs, yb - BELT_HW + 8, xs + 8, yb + BELT_HW - 8), hp)
                xs += pitch
        c.drawRect(B, _vgrad(0, B.top(), 0, B.bottom(), [(0, 0, 0, 0.35), (0, 0, 0, 0.0), (0, 0, 0, 0.0), (0, 0, 0, 0.35)],
                                [0.0, 0.2, 0.8, 1.0]))
        for sy in (-1, 1):                                          # rails with bolts
            yr = yb + sy * (BELT_HW + (RAIL_HW - BELT_HW) / 2)
            c.drawLine(x0, yr, x1, yr, paint(STEEL, 1.0, stroke=RAIL_HW - BELT_HW - 6))
            c.drawLine(x0, yr - sy * 8, x1, yr - sy * 8, paint(STEEL_LT, 0.6, stroke=6))
            if k > 0.12:
                xb = math.floor(x0 / 450.0) * 450.0
                while xb < x1:
                    c.drawCircle(xb, yr, 11, paint(STEEL_DK, 1.0)); xb += 450.0

    def _bend(self, c, ch, t, k):
        bx = bend_x(ch)
        cy = belt_y(ch) + BEND_R
        s = 1.0 if ch % 2 == 1 else -1.0
        R0 = skia.Rect.MakeLTRB(bx - BEND_R, cy - BEND_R, bx + BEND_R, cy + BEND_R)
        start = -90.0 if s > 0 else 270.0
        sweep = 180.0 if s > 0 else -180.0
        arc = skia.Path(); arc.addArc(R0, start, sweep)
        sh = skia.Path(arc); sh.offset(30 * SH_DX, 60 * SH_DY)
        c.drawPath(sh, paint(SH, 0.30, stroke=2 * RAIL_HW, blur=30))
        c.drawPath(arc, paint(STEEL_DK, 1.0, stroke=2 * RAIL_HW))
        c.drawPath(arc, paint(BELT, 1.0, stroke=2 * BELT_HW))
        if k > 0.03:
            n = int(math.pi * BEND_R / 64.0)
            off = (self._offset(t) % 64.0) / 64.0
            for i in range(n):
                u = (i + off) / n
                th = math.radians(start + sweep * u)
                xa, ya = bx + (BEND_R - BELT_HW + 8) * math.cos(th), cy + (BEND_R - BELT_HW + 8) * math.sin(th)
                xb, yb2 = bx + (BEND_R + BELT_HW - 8) * math.cos(th), cy + (BEND_R + BELT_HW - 8) * math.sin(th)
                c.drawLine(xa, ya, xb, yb2, paint((84, 86, 88), 1.0, stroke=40))
        for rr_ in (BEND_R - (BELT_HW + RAIL_HW) / 2, BEND_R + (BELT_HW + RAIL_HW) / 2):
            Rr = skia.Rect.MakeLTRB(bx - rr_, cy - rr_, bx + rr_, cy + rr_)
            a2 = skia.Path(); a2.addArc(Rr, start, sweep)
            c.drawPath(a2, paint(STEEL, 1.0, stroke=RAIL_HW - BELT_HW - 6))


class SunBands(Item):
    """Soft bands of morning sun from the north-light roof glazing lying across the floor, world-fixed, drifting slowly
    (the morning passing). Screen-blended, faint; drawn over the floor but under the stations' objects (z = -80)."""
    z = -80

    def __init__(self, extent=EXTENT, strength=0.16, pitch=3300.0, width=1300.0, angle=-24.0, drift=0.9, t_in=-1.0):
        super().__init__(t_in, None, None, False)
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.strength, self.pitch, self.width, self.angle, self.drift = strength, pitch, width, angle, drift

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        v = res.view
        sc = abs(c.getTotalMatrix().getScaleX())
        if sc < 0.05:
            return
        dx = self.drift * (t or 0.0)
        ta = math.tan(math.radians(self.angle))
        lp = paint((255, 236, 200), self.strength, blur=self.width * 0.28)
        lp.setBlendMode(skia.BlendMode.kScreen)
        sp = paint((70, 80, 110), self.strength * 0.30, blur=self.width * 0.3)
        sp.setBlendMode(skia.BlendMode.kMultiply)
        top, bot = max(v.top(), self.rect.top()), min(v.bottom(), self.rect.bottom())
        # a band: x = x0 + (y - top) * ta  (slanted)
        xl = v.left() - abs(ta) * (bot - top) - self.width
        k = math.floor((xl - dx) / self.pitch)
        while True:
            x0 = dx + k * self.pitch
            if x0 > v.right() + abs(ta) * (bot - top) + self.width:
                break
            p = skia.Path()
            p.moveTo(x0, top); p.lineTo(x0 + self.width, top)
            p.lineTo(x0 + self.width + (bot - top) * ta, bot); p.lineTo(x0 + (bot - top) * ta, bot); p.close()
            c.drawPath(p, lp)
            k += 1


class Courier(Item):
    """The generic car riding the belt: keys [(t, x, y, rot)] (positions on the belt; scene.py builds them). Between keys
    it moves smoothly; it sits on the belt's centre line. z = 96: it rides OVER the caption mask (the belt is the bottom of
    the frame); at a hold it parks at the bay's far edge (scene.py), clear of the centred captions."""
    z = 96

    def __init__(self, keys, L=330.0, body=(236, 232, 222), t_in=-1.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.keys = sorted(keys)
        self.L, self.body = L, body

    def pos(self, t):
        ks = self.keys
        if t <= ks[0][0]:
            return ks[0][1:]
        for a, b in zip(ks, ks[1:]):
            if a[0] <= t < b[0]:
                u = ease_in_out((t - a[0]) / max(1e-6, b[0] - a[0]))
                ra, rb = a[3], b[3]
                while rb - ra > 180: rb -= 360
                while ra - rb > 180: rb += 360
                return (a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u, ra + (rb - ra) * u)
        return ks[-1][1:]

    def bounds(self, res):
        return None

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        x, y, rot = self.pos(t)
        v = res.view
        if not (v.left() - 600 < x < v.right() + 600 and v.top() - 600 < y < v.bottom() + 600):
            return
        draw_car(c, x, y, self.L, rot, self.body, a)


class CarTop(Item):
    """A big generic car parked in a bay (seen from above). lit_t brightens it from a pale grey."""
    z = 35

    def __init__(self, x, y, L, t_in, rot=0.0, body=TOKEN, lit_t=None, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.L, self.rot, self.body, self.lit_t = x, y, L, rot, body, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.L, self.y - self.L, 2 * self.L, 2 * self.L)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.4)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.4) if self.lit_t is not None else 1.0
        draw_car(c, self.x, self.y, self.L, self.rot, _mix((196, 192, 184), self.body, v), a)


class CoveredCar(Item):
    """An OPEN QUESTION: a generic car under a grey dust cover with a manila tag (letter). uncover_t pulls the cover
    off (it slides away and fades), revealing the car; lit_t lights the tag's letter in firebrick.
    CoveredCar(x, y, L, t_in, letter, lit_t=None, uncover_t=None, rot=0)"""
    z = 36

    def __init__(self, x, y, L, t_in, letter="?", lit_t=None, uncover_t=None, rot=0.0, body=TOKEN, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.L, self.letter, self.lit_t, self.uncover_t, self.rot, self.body = x, y, L, letter, lit_t, uncover_t, rot, body

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.L, self.y - self.L, 2 * self.L, 2 * self.L)

    def cues(self):
        out = []
        if self.sfx and self.lit_t is not None and self.lit_t > 0.1:
            out.append(("pop", self.lit_t, 0.3, {}))
        if self.sfx and self.uncover_t is not None:
            out.append(("slide", self.uncover_t, 0.5, {}))
        return out

    def _cover(self, c, res, L, a, t):
        """the dust cover follows the car's outline (a little larger, the hem drooping at the sides), tyres showing at
        the corners, folds; a manila tag tied at the front carries the letter (firebrick from lit_t)"""
        W = L * 0.47
        for sx in (-0.30, 0.30):                                   # tyres under the hem
            for sy in (-1, 1):
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(L * sx - L * 0.09, sy * W * 0.56 - W * 0.09, L * 0.18, W * 0.18),
                                                  L * 0.03, L * 0.03), paint((26, 26, 28), a))
        R = skia.Rect.MakeLTRB(-L * 0.53, -W * 0.56, L * 0.53, W * 0.56)
        p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(R, L * 0.20, L * 0.22))
        sh = skia.Path(p); sh.offset(L * 0.04, L * 0.06)
        c.drawPath(sh, paint(SH, 0.30 * a, blur=L * 0.04))
        c.drawPath(p, paint(COVER, a))
        c.drawPath(p, _vgrad(0, -W * 0.6, 0, W * 0.6, [(255, 255, 255, 0.26), (0, 0, 0, 0.0), (0, 0, 0, 0.20)], None, a))
        roof = skia.Rect.MakeLTRB(-L * 0.31, -W * 0.40, L * 0.20, W * 0.40)       # the roof's shape under the cloth
        c.drawRRect(skia.RRect.MakeRectXY(roof, L * 0.07, L * 0.07), paint((255, 255, 255), 0.10 * a))
        c.drawRRect(skia.RRect.MakeRectXY(roof, L * 0.07, L * 0.07), paint((0, 0, 0), 0.12 * a, stroke=L * 0.008))
        for (x0, y0, x1, y1) in ((-L * 0.46, -W * 0.50, -L * 0.34, -W * 0.30), (L * 0.36, W * 0.52, L * 0.46, W * 0.30),
                                 (-L * 0.10, W * 0.54, -L * 0.02, W * 0.40), (L * 0.22, -W * 0.54, L * 0.30, -W * 0.40),
                                 (L * 0.22, -W * 0.30, L * 0.46, -W * 0.10)):
            c.drawLine(x0, y0, x1, y1, paint((0, 0, 0), 0.16 * a, stroke=L * 0.012))
        c.drawPath(p, paint((0, 0, 0), 0.25 * a, stroke=L * 0.008))
        # the tag on the bonnet
        T = skia.Rect.MakeXYWH(L * 0.28, -W * 0.22, L * 0.22, W * 0.44)
        c.drawLine(L * 0.20, 0, T.left(), 0, paint((90, 74, 50), a, stroke=L * 0.008))
        c.drawRect(T.makeOffset(L * 0.01, L * 0.015), paint(SH, 0.3 * a, blur=L * 0.01))
        c.drawRect(T, paint(CARD, a)); c.drawRect(T, paint(CARD_SH, a, stroke=L * 0.006))
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        if res is not None:
            c.save(); c.translate(T.centerX(), T.centerY())
            draw_text(c, res, self.letter, 0, L * 0.085, L * 0.21, "fig", _mix(GHOST, FIRE, v), a, 0.0, "center")
            c.restore()

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.4)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.uncover_t, 0.9)) if self.uncover_t is not None else 0.0
        if u > 0:
            draw_car(c, self.x, self.y, self.L, self.rot, self.body, a * clamp(u * 1.6))
        if u < 1:
            c.save(); c.translate(self.x + u * self.L * 0.9, self.y - u * self.L * 0.25); c.rotate(self.rot + u * 12)
            self._cover(c, res, self.L, a * (1 - u), t)
            c.restore()


class TrayYard(Item):
    """Trays of car shapes on ONE scale (THE UNIT). n trays (fractional: the last tray holds round(frac * 40) shapes),
    `cols` trays a row at `pitch` (x, y) from the top-left tray's centre (x0, y0). Each tray: TRAY_COLS x TRAY_ROWS shapes.
    lit: [(i_from, i_to, t, dur)] trays light (shapes cream) in a wave; before, they show as ghost outlines (or not at all
    with ghost=False). dashed=True draws dashed chalk tray outlines instead (a goal / a plan, nothing in them).
    glow: [(i, t)] a firebrick frame around tray i from t. tray_xy(i), span() for labels and the camera."""
    z = 32
    TRAY_COLS, TRAY_ROWS = 8, 5

    def __init__(self, x0, y0, n, t_in, cols=10, pitch=(232.0, 250.0), token=26.0, lit=None, ghost=True, dashed=False,
                 glow=(), t_out=None, z=None, sfx=True, tray_rgb=(78, 84, 90)):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.n, self.cols, self.px, self.py, self.tok = x0, y0, n, cols, pitch[0], pitch[1], token
        self.lit = list(lit or [])
        self.ghost, self.dashed, self.glow, self.tray_rgb = ghost, dashed, list(glow), tray_rgb
        self.ntr = int(math.ceil(n - 1e-9))
        self.tw, self.th = self.TRAY_COLS * token * 0.62 + token * 0.8, self.TRAY_ROWS * token * 1.08 + token * 0.6

    def tray_xy(self, i):
        return self.x0 + (i % self.cols) * self.px, self.y0 + (i // self.cols) * self.py

    def span(self):
        xs = [self.tray_xy(i)[0] for i in range(self.ntr)]
        ys = [self.tray_xy(i)[1] for i in range(self.ntr)]
        return (min(xs) - self.tw / 2, min(ys) - self.th / 2, max(xs) + self.tw / 2, max(ys) + self.th / 2)

    def bounds(self, res):
        l, t, r, b = self.span()
        return skia.Rect.MakeLTRB(l - 200, t - 200, r + 200, b + 200)

    def cues(self):
        return [("tick", t0, 0.25, {}) for (_a, _b, t0, _d) in self.lit if self.sfx and t0 > 0.1]

    def _lit_u(self, i, t):
        best = 0.0
        for (a_, b_, t0, dur) in self.lit:
            if a_ <= i <= b_:
                k = (i - a_) / max(1, b_ - a_)
                best = max(best, ramp(t, t0 + k * dur, 0.25))
        return best

    def _tray_img(self, res, lit):
        key = ("trayimg", self.tok, lit, self.TRAY_COLS, self.TRAY_ROWS)
        if key not in res.cache:
            sc = 4.0
            w, h = int(self.tw * sc) + 4, int(self.th * sc) + 4
            surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.ColorType.kRGBA_8888_ColorType, skia.AlphaType.kPremul_AlphaType))
            with surf as cc:
                cc.clear(skia.Color(0, 0, 0, 0)); cc.scale(sc, sc); cc.translate(self.tw / 2 + 0.5, self.th / 2 + 0.5)
                for r_ in range(self.TRAY_ROWS):
                    for q in range(self.TRAY_COLS):
                        x = (q - (self.TRAY_COLS - 1) / 2) * self.tok * 0.62
                        y = (r_ - (self.TRAY_ROWS - 1) / 2) * self.tok * 1.08
                        draw_token(cc, x, y, self.tok, TOKEN, 1.0, ghost=not lit)
            res.cache[key] = surf.makeImageSnapshot().withDefaultMipmaps()
        return res.cache[key]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        v = res.view
        on = self._tray_img(res, True)
        off = self._tray_img(res, False)
        for i in range(self.ntr):
            x, y = self.tray_xy(i)
            R = skia.Rect.MakeXYWH(x - self.tw / 2, y - self.th / 2, self.tw, self.th)
            if not _rect_hit(R.makeOutset(80, 80), v):
                continue
            frac = min(1.0, self.n - i)
            if self.dashed:
                p = paint((250, 250, 246), 0.85 * a, stroke=max(6.0, self.tok * 0.22))
                p.setPathEffect(skia.DashPathEffect.Make([self.tok * 0.9, self.tok * 0.6], 0))
                Rd = skia.Rect.MakeLTRB(R.left(), R.top(), R.left() + R.width() * frac, R.bottom())
                c.drawRect(Rd, p)
                continue
            c.drawRect(R.makeOffset(self.tok * 0.25, self.tok * 0.35), paint(SH, 0.22 * a, blur=self.tok * 0.4))
            c.drawRect(R, paint(self.tray_rgb, 0.95 * a))
            c.drawRect(R, paint(STEEL_DK, 0.9 * a, stroke=max(3.0, self.tok * 0.12)))
            c.drawRect(R.makeInset(self.tok * 0.12, self.tok * 0.12), paint(STEEL_LT, 0.35 * a, stroke=max(1.5, self.tok * 0.05)))
            u = self._lit_u(i, t)
            src_w = on.width() if frac >= 1 else on.width() * self._frac_cols(frac)
            Ri = skia.Rect.MakeXYWH(R.left() - 0.5, R.top() - 0.5, self.tw + 1, self.th + 1)
            if frac < 1:
                c.save(); c.clipPath(self._frac_clip(R, frac), skia.ClipOp.kIntersect, True)
            if self.ghost and u < 1:
                c.drawImageRect(off, Ri, SAMPLING, paint((255, 255, 255), a * (1 - u)))
            if u > 0:
                c.drawImageRect(on, Ri, SAMPLING, paint((255, 255, 255), a * u))
            if frac < 1:
                c.restore()
            for (gi, gt) in self.glow:
                if gi == i and t >= gt:
                    g = ease_out_cubic(ramp(t, gt, 0.35))
                    c.drawRect(R.makeOutset(26 + 30 * (1 - g), 26 + 30 * (1 - g)), paint(FIRE, a * g, stroke=max(8.0, self.tok * 0.32)))

    def _frac_cols(self, frac):
        return frac

    def _frac_clip(self, R, frac):
        """the last tray: whole rows of shapes from the top (frac of 40, rounded), the rest empty"""
        n = int(round(frac * self.TRAY_COLS * self.TRAY_ROWS))
        rows, rem = divmod(n, self.TRAY_COLS)
        path = skia.Path()
        rh = self.tok * 1.08
        top = R.top() + self.tok * 0.3
        if rows:
            path.addRect(skia.Rect.MakeLTRB(R.left(), R.top(), R.right(), top + rows * rh))
        if rem:
            path.addRect(skia.Rect.MakeLTRB(R.left(), top + rows * rh, R.left() + self.tok * 0.4 + rem * self.tok * 0.62, top + (rows + 1) * rh))
        return path


def draw_clip_card(c, R, a=1.0, lit=1.0, clip=True, rot=0.0):
    """a manila job card on a hardboard clipboard with a steel clip at the top (rect R = the card face)"""
    Bd = R.makeOutset(34, 34)
    Bd = skia.Rect.MakeLTRB(Bd.left(), Bd.top() - (40 if clip else 0), Bd.right(), Bd.bottom())
    drop(c, Bd, 0.32 * a, 30, 18)
    c.drawRRect(skia.RRect.MakeRectXY(Bd, 22, 22), paint(BOARD_HB, a))
    c.drawRRect(skia.RRect.MakeRectXY(Bd, 22, 22), paint((80, 58, 36), 0.8 * a, stroke=5))
    c.drawRect(R, paint(_mix((214, 204, 180), CARD, lit), a))
    c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 252, 240, 0.12), (60, 50, 30, 0.07)], None, a))
    if clip:
        cw = min(420.0, R.width() * 0.45)
        Cl = skia.Rect.MakeXYWH((R.left() + R.right()) / 2 - cw / 2, Bd.top() - 26, cw, 110)
        c.drawRRect(skia.RRect.MakeRectXY(Cl.makeOffset(10, 16), 18, 18), paint(SH, 0.3 * a, blur=8))
        c.drawRRect(skia.RRect.MakeRectXY(Cl, 18, 18), _vgrad(0, Cl.top(), 0, Cl.bottom(), [STEEL_LT, STEEL, STEEL_DK], None, a))
        c.drawCircle((Cl.left() + Cl.right()) / 2, Cl.top() + 40, 16, paint(STEEL_DK, a))


class JobCard(Item):
    """A manila job card on a clipboard, laid out pale from t_in and lit at lit_t: a title (cond / condb, or fig for a
    figure) and sub lines (subs hidden until lit unless subs_early). (x, y) = the card's LEFT-CENTRE.
    JobCard(x, y, w, h, t_in, lit_t, title, subs=(), size=None, sub_size=None, title_font='condb', title_rgb=INK, rot=0)"""
    z = 40

    def __init__(self, x, y, w, h, t_in, lit_t, title, subs=(), size=None, sub_size=None, title_font="condb",
                 title_rgb=INK, rot=0.0, t_out=None, z=None, sfx=True, subs_early=False, title_early=True, align="left",
                 sub_rgb=MUTE, clip=True, title_lit=True, sub_fonts=None, sub_rgbs=None):
        super().__init__(t_in, t_out, z, sfx)
        self.title_lit = title_lit
        self.x, self.y, self.w, self.h, self.lit_t, self.title = x, y, w, h, lit_t, title
        self.subs, self.rot = list(subs), rot
        self.size = size or h * 0.30
        self.sub_size = sub_size or max(84, self.size * 0.62)
        self.title_font, self.title_rgb, self.subs_early, self.title_early = title_font, title_rgb, subs_early, title_early
        self.align, self.sub_rgb, self.clip = align, sub_rgb, clip
        self.sub_fonts = list(sub_fonts) if sub_fonts else ["cond"] * len(self.subs)
        self.sub_rgbs = list(sub_rgbs) if sub_rgbs else [sub_rgb] * len(self.subs)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - self.h * 2, self.w + 600, self.h * 4)

    def cues(self):
        return [("pop", self.lit_t, 0.3, {})] if (self.sfx and self.lit_t is not None and self.lit_t > 0.1) else []

    def _layout(self, res):
        pad = 56.0
        wmax = self.w - 2 * pad
        s0 = min(self.size, kit.fit(res, self.title, wmax, self.title_font, 0.03)) if self.title else 0
        ss = [min(self.sub_size, kit.fit(res, s, wmax, f, 0.04)) for s, f in zip(self.subs, self.sub_fonts)]
        tot = (s0 * 0.68 if self.title else 0) + sum(s * 1.28 for s in ss) - (ss[0] * 0.60 if (ss and not self.title) else 0)
        y0 = -tot / 2 + (s0 * 0.68 if self.title else ss[0] * 0.68 if ss else 0)
        ys, yy = [y0], y0
        for k, s in enumerate(ss):
            if k == 0 and not self.title:
                ys.append(yy)
                continue
            yy += s * 1.28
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
            w = kit.text_width(res, s, sz, f, 0.04)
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
        draw_clip_card(c, R, a, 0.7 + 0.3 * v, self.clip)
        pad, s0, ss, ys = self._layout(res)
        al = "center" if self.align == "center" else "left"
        tx = self.w / 2 if self.align == "center" else pad
        ta = a * (1.0 if self.title_early else v)
        if self.title:
            vt = 1.0 if self.title_lit else v
            draw_text(c, res, self.title, tx, ys[0], s0, self.title_font, _mix((150, 142, 124), self.title_rgb, vt), ta, 0.03, al)
        for s, sz, yb, f, rgb in zip(self.subs, ss, ys[1:], self.sub_fonts, self.sub_rgbs):
            sv = 1.0 if self.subs_early else v
            if sv > 0:
                draw_text(c, res, s, tx, yb, sz, f, rgb, a * sv, 0.04, al)
        c.restore()


class Stencil(kit.Txt):
    """Floor-painted stencil type on the concrete (worn a little). Before lit_t it shows as a faint ghost (laid out,
    not readable) when ghost=True, else hidden. Stencil(text, x, y, size, t_in, lit_t=None, rgb=FINK, font='stencil',
    ghost=False, **Txt_kwargs). y is the baseline."""

    def __init__(self, text, x, y, size, t_in, lit_t=None, rgb=FINK, font="stencil", ghost=False, worn=True, **k):
        k.setdefault("track", 0.05)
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
        if not self.worn or self.size < 60:
            return super().draw(c, res, t)
        b = self.bounds(res)
        c.saveLayer(b, None)
        super().draw(c, res, t)
        p = skia.Paint(); p.setBlendMode(skia.BlendMode.kDstOut)
        _tile(c, worn_tex(), b, max(260.0, self.size * 2.2), p, off=(self.x * 0.37, self.y * 0.23))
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


class ShareRack(Item):
    """A 0-100% share rack lying HORIZONTALLY on the floor (x0 = 0 %, x1 = 100 %, at y): a steel bar with ticks every 10 %
    (0 / 50 / 100 labelled) and a dashed 50 % line across; a firebrick slider block at keyed levels (keys [(t, pct)], eased
    between keys, hidden before the first key's t; a single key = it lands at once) with its figure ABOVE it; a dashed
    ghost block at ghost = (pct, t, text) with its text above (row -2); marks [(pct, text, t, row)] write labels BELOW the
    bar (row 1 = first line, 2 = second line) with a leader tick. texts_for_check reports the marks, ghost text, figure."""
    z = 38
    ROW_DY = {1: 175.0, 2: 300.0, -1: -150.0, -2: -380.0}

    def __init__(self, x0, x1, y, t_in, keys=(), marks=(), ghost=None, label_size=92, fig_size=200, t_out=None, z=None,
                 sfx=True, fig_fmt=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.keys, self.marks = x0, x1, y, list(keys), list(marks)
        self.ghost = ghost
        self.ls, self.fs = label_size, fig_size
        self.fig_fmt = fig_fmt or (lambda p: f"{p:g}%")

    def x_of(self, pct):
        return self.x0 + (self.x1 - self.x0) * pct / 100.0

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 900, self.y - 700, self.x1 + 900, self.y + 600)

    def cues(self):
        return [("slide", k[0], 0.35, {}) for k in self.keys if self.sfx and k[0] > 0.1]

    def _pct(self, t):
        return _keyed(self.keys, t) if self.keys else None

    def texts_for_check(self, res, t=None):
        out = []
        for (pct, text, mt, row) in self.marks:
            if t is None or t >= mt:
                out.append((text, self.ls, "cond", (self.x_of(pct), self.y + self.ROW_DY[row])))
        if self.ghost is not None and self.ghost[2] and (t is None or t >= self.ghost[1]):
            out.append((self.ghost[2], self.ls, "condb", (self.x_of(self.ghost[0]), self.y + self.ROW_DY[-2])))
        if self.keys and (t is None or t >= self.keys[0][0]):
            p = self._pct(t if t is not None else self.keys[-1][0])
            out.append((self.fig_fmt(round(p, 2)), self.fs, "fig", (self.x_of(p), self.y + self.ROW_DY[-1])))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        x0, x1, y = self.x0, self.x1, self.y
        S = skia.Rect.MakeLTRB(x0 - 40, y - 48, x1 + 40, y + 48)
        drop(c, S, 0.32 * a, 40, 20)
        c.drawRRect(skia.RRect.MakeRectXY(S, 22, 22), _vgrad(0, S.top(), 0, S.bottom(), [STEEL_LT, STEEL, STEEL_DK], None, a))
        for k in range(11):
            xx = self.x_of(k * 10)
            big = k in (0, 5, 10)
            c.drawLine(xx, y + 48, xx, y + 48 + (80 if big else 44), paint(FINK, 0.8 * a, stroke=10 if big else 6))
        draw_text(c, res, "0%", x0 - 80, y + 30, 84, "condb", FMUTE, a, 0.02, "right")
        draw_text(c, res, "100%", x1 + 80, y + 30, 84, "condb", FMUTE, a, 0.02, "left")
        x50 = self.x_of(50)
        p50 = paint(FINK, 0.55 * a, stroke=8); p50.setPathEffect(skia.DashPathEffect.Make([40, 26], 0))
        c.drawLine(x50, y - 440, x50, y + 130, p50)
        draw_text(c, res, "50%", x50, y - 470, 84, "condb", FMUTE, a, 0.02, "center")
        for (pct, text, mt, row) in self.marks:
            u = ramp(t, mt, 0.3)
            if u <= 0:
                continue
            xx = self.x_of(pct)
            yb = y + self.ROW_DY[row]
            c.drawLine(xx, y + 48, xx, yb - self.ls * 0.8, paint(FINK, 0.7 * a * u, stroke=6))
            draw_text(c, res, text, xx, yb, self.ls, "cond", INK, a * u, 0.03, "center")
        if self.ghost is not None:
            gp, gt, gtext = self.ghost
            u = ramp(t, gt, 0.3)
            if u > 0:
                xx = self.x_of(gp)
                G = skia.Rect.MakeLTRB(xx - 60, y - 110, xx + 60, y + 110)
                p = paint(FIRE, 0.85 * a * u, stroke=10); p.setPathEffect(skia.DashPathEffect.Make([26, 18], 0))
                c.drawRect(G, p)
                if gtext:
                    draw_text(c, res, gtext, xx, y + self.ROW_DY[-2], self.ls, "condb", FIRE_DK, a * u, 0.03, "center")
        p = self._pct(t)
        if p is not None and t >= self.keys[0][0]:
            u = ramp(t, self.keys[0][0], 0.25)
            xx = self.x_of(p)
            c.drawRect(skia.Rect.MakeLTRB(x0, y - 22, xx, y + 22), paint(FIRE, 0.75 * a * u))
            Bk = skia.Rect.MakeLTRB(xx - 60, y - 110, xx + 60, y + 110)
            drop(c, Bk, 0.35 * a * u, 30, 14)
            c.drawRRect(skia.RRect.MakeRectXY(Bk, 16, 16), paint(FIRE_LT, a * u))
            c.drawRRect(skia.RRect.MakeRectXY(Bk, 16, 16), paint(FIRE_DK, a * u, stroke=8))
            draw_text(c, res, self.fig_fmt(round(p, 2)), xx, y + self.ROW_DY[-1], self.fs, "fig", FIRE, a * u, 0.01, "center")


class RecSheet(Item):
    """A typed RECREATION sheet (Courier Prime) quoting only real words: a header, the lines, a footer; hi = [(line index,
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
            out.append((self.header, 76, "monob", (self.x, top + 170)))
        for s, y in self._rows():
            out.append((s, self.size, "mono", (self.x, y)))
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
            draw_text(c, res, self.header, self.x, top + 170, 76, "monob", INK, a, 0.02, "center")
        for k, (s, y) in enumerate(self._rows()):
            for (hi_i, hi_t) in self.hi:
                if hi_i == k:
                    u = ease_out_cubic(ramp(t, hi_t, 0.5))
                    if u > 0:
                        w = kit.text_width(res, s, self.size, "mono", 0.0)
                        c.drawRect(skia.Rect.MakeLTRB(self.x - w / 2 - 20, y - self.size * 0.85, self.x - w / 2 - 20 + (w + 40) * u, y + self.size * 0.25),
                                   paint(HILITE, 0.9 * a))
            draw_text(c, res, s, self.x, y, self.size, "mono", INK, a, 0.0, "center")
        if self.footer:
            draw_text(c, res, self.footer, self.x, R.bottom() - 70, 76, "condb", FIRE_DK, a, 0.08, "center")
        c.restore()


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

    def __init__(self, x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=FIRE, t_out=None, z=None, sfx=True):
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
    """A painted ring (stroke) drawn on clockwise from 12 o'clock. Ring(x, y, r, t_in, width=12, rgb=FIRE)"""
    z = 45

    def __init__(self, x, y, r, t_in, width=12, rgb=FIRE, dur=0.35, dash=None, ry=None, t_out=None, z=None, sfx=False):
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

    def __init__(self, x, y, t_in, r=260, rings=2, t_out=None, z=None, sfx=True, rgb=FIRE):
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
        c.drawRect(rr, paint(FIRE, 0.7 * fl, stroke=22))


class PayoffPlate(Item):
    """The chapter's payoff STENCILLED onto its U panel at t_in (left -> right, line by line): a kicker, the line, and
    the accent line in firebrick. PayoffPlate(x, y, t_in, kicker, line, accent)"""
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
        return (120, min(190, kit.fit(res, self.line, self.w, "stencil", 0.03)),
                min(250, kit.fit(res, self.accent or " ", self.w, "fig", 0.02)))

    def texts_for_check(self, res, t=None):
        s0, s1, s2 = self._sizes(res)
        return [(self.kicker, s0, "condb", (self.x, self.y - 360)), (self.line, s1, "stencil", (self.x, self.y + 30)),
                (self.accent, s2, "fig", (self.x, self.y + 400))]

    def draw(self, c, res, t):
        f = self.fade(t)
        if f <= 0 or t < self.t_in:
            return
        s0, s1, s2 = self._sizes(res)
        rows = [(self.kicker, s0, "condb", FMUTE, self.y - 360, 0.12, 0.0),
                (self.line, s1, "stencil", FINK, self.y + 30, 0.03, 0.12),
                (self.accent, s2, "fig", FIRE, self.y + 400, 0.02, 0.30)]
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
    """A J panel's numeral is re-painted FIREBRICK as its chapter starts (a small flash, a ring). (x, y) = the plate's centre."""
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
        draw_text(c, res, self.numeral, R.left() + 230, self.y + 300, 700, "fig", FIRE, a, 0.0, "left")
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            c.drawRect(R.makeOutset(60 + 160 * (1 - fl), 60 + 160 * (1 - fl)), paint(FIRE, 0.55 * fl, stroke=22))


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
# SeatCar, DashCar, EngineCrate, Chassis, DateStrip, Stanchions, CalendarRow, PourYard (+ its flight), Barrier,
# QueueCars, Crate, RubberStamp, QuoteCard. All world px, t_in / t_out, bounds(); texts_for_check where they carry type.

def _slide(t, t0, dur, a, b):
    """(x, y) along a -> b, eased, from t0 over dur (b before t0 is a; after is b)"""
    if t0 is None or a is None:
        return b
    u = ease_in_out(ramp(t, t0, dur))
    return a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u


class SeatCar(Item):
    """A GENERIC small car seen from above with its roof cut away: the cabin shows 2 x 2 seats, each a ghost until its
    time in seat_t, then lit firebrick (a steering wheel on the right, as in India). It can arrive along a short path:
    from frm at t_in, landing at (x, y) after dur. Nose along +x rotated by rot (180 = facing LEFT)."""
    z = 36

    def __init__(self, x, y, L, t_in, seat_t=(None, None, None, None), rot=180.0, frm=None, dur=0.9, body=TOKEN,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.L, self.seat_t, self.rot, self.frm, self.dur, self.body = x, y, L, list(seat_t), rot, frm, dur, body

    def bounds(self, res):
        xs = [self.x] + ([self.frm[0]] if self.frm else [])
        ys = [self.y] + ([self.frm[1]] if self.frm else [])
        return skia.Rect.MakeLTRB(min(xs) - self.L, min(ys) - self.L, max(xs) + self.L, max(ys) + self.L)

    def cues(self):
        out = [("pop", t_, 0.2, {}) for t_ in self.seat_t if self.sfx and t_ is not None and t_ > 0.1]
        if self.sfx and self.frm is not None and self.t_in > 0.1:
            out.append(("slide", self.t_in, 0.35, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in - 0.05, 0.15)
        if a <= 0:
            return
        x, y = _slide(t, self.t_in, self.dur, self.frm, (self.x, self.y))
        L = self.L
        W = L * 0.47
        c.save(); c.translate(x, y); c.rotate(self.rot)
        R = skia.Rect.MakeLTRB(-L / 2, -W / 2, L / 2, W / 2)
        sh = skia.Path(); sh.addRRect(skia.RRect.MakeRectXY(R, L * 0.16, L * 0.16))
        c.save(); c.rotate(-self.rot); c.translate(L * 0.05 * SH_DX * 2, L * 0.05 * SH_DY * 2); c.rotate(self.rot)
        c.drawPath(sh, paint(SH, 0.34 * a, blur=max(2.0, L * 0.04)))
        c.restore()
        for sx in (-0.30, 0.30):                                     # tyres
            for sy in (-1, 1):
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(L * sx - L * 0.09, sy * W * 0.47 - W * 0.09, L * 0.18, W * 0.18),
                                                  L * 0.03, L * 0.03), paint((26, 26, 28), a))
        c.drawRRect(skia.RRect.MakeRectXY(R, L * 0.16, L * 0.17), paint(self.body, a))
        c.drawRRect(skia.RRect.MakeRectXY(R, L * 0.16, L * 0.17), _vgrad(0, -W / 2, 0, W / 2,
                    [(255, 255, 255, 0.16), (0, 0, 0, 0.0), (0, 0, 0, 0.14)], None, a))
        glass = (58, 66, 74)
        ws = skia.Path()                                              # windscreen
        ws.moveTo(L * 0.20, -W * 0.38); ws.lineTo(L * 0.31, -W * 0.31); ws.lineTo(L * 0.31, W * 0.31); ws.lineTo(L * 0.20, W * 0.38)
        ws.close(); c.drawPath(ws, paint(glass, a))
        cab = skia.Rect.MakeLTRB(-L * 0.36, -W * 0.39, L * 0.19, W * 0.39)        # the open cabin
        c.drawRRect(skia.RRect.MakeRectXY(cab, L * 0.05, L * 0.05), paint((66, 68, 70), a))
        c.drawRRect(skia.RRect.MakeRectXY(cab, L * 0.05, L * 0.05), paint((0, 0, 0), 0.35 * a, stroke=max(1.0, L * 0.008)))
        c.drawRect(skia.Rect.MakeLTRB(L * 0.15, -W * 0.37, L * 0.19, W * 0.37), paint((40, 42, 44), a))   # dashboard
        sw, sl = W * 0.27, L * 0.13                                   # a seat: width across, length along
        seats = [(L * 0.04, -W * 0.18), (L * 0.04, W * 0.18), (-L * 0.21, -W * 0.18), (-L * 0.21, W * 0.18)]
        order = [1, 0, 3, 2]                                          # driver (front right) first
        for k, (sx_, sy_) in enumerate(seats):
            tt = self.seat_t[order.index(k)] if order.index(k) < len(self.seat_t) else None
            v = ramp(t, tt, 0.25) if tt is not None else 0.0
            S = skia.Rect.MakeLTRB(sx_ - sl / 2, sy_ - sw / 2, sx_ + sl / 2, sy_ + sw / 2)
            Bk = skia.Rect.MakeLTRB(sx_ - sl / 2 - L * 0.035, sy_ - sw / 2, sx_ - sl / 2 + L * 0.005, sy_ + sw / 2)   # backrest
            base = _mix((150, 150, 146), FIRE_LT, v)
            c.drawRRect(skia.RRect.MakeRectXY(S, L * 0.025, L * 0.025), paint(base, a))
            c.drawRRect(skia.RRect.MakeRectXY(Bk, L * 0.02, L * 0.02), paint(_mix((120, 120, 116), FIRE_DK, v), a))
            c.drawRRect(skia.RRect.MakeRectXY(S, L * 0.025, L * 0.025), paint(_mix((40, 40, 40), FIRE_DK, v), a, stroke=max(1.0, L * 0.006)))
            if 0 < v < 1:
                c.drawRRect(skia.RRect.MakeRectXY(S.makeOutset(L * 0.03 * (1 - v), L * 0.03 * (1 - v)), L * 0.03, L * 0.03),
                            paint(FIRE, 0.6 * (1 - v) * a, stroke=max(2.0, L * 0.008)))
        c.drawCircle(L * 0.125, W * 0.18, W * 0.085, paint((30, 30, 32), a, stroke=max(2.0, L * 0.012)))   # steering wheel (RHD)
        rw = skia.Path()                                              # rear glass
        rw.moveTo(-L * 0.38, -W * 0.33); rw.lineTo(-L * 0.44, -W * 0.28); rw.lineTo(-L * 0.44, W * 0.28); rw.lineTo(-L * 0.38, W * 0.33)
        rw.close(); c.drawPath(rw, paint(glass, 0.85 * a))
        c.drawRRect(skia.RRect.MakeRectXY(R, L * 0.16, L * 0.17), paint((0, 0, 0), 0.22 * a, stroke=max(1.0, L * 0.008)))
        for sy in (-1, 1):
            c.drawOval(skia.Rect.MakeXYWH(L * 0.455, sy * W * 0.30 - W * 0.07, L * 0.035, W * 0.14), paint((250, 246, 220), 0.9 * a))
        c.restore()


class DashCar(Item):
    """A dashed chalk outline of a car (top view, length L) that eases from L0 to L1 over [t0, t0 + dur] (a larger car
    shrinking onto a small one). DashCar(x, y, L0, t_in, L1=None, t0=None, dur=0.9, rot=180)"""
    z = 37

    def __init__(self, x, y, L0, t_in, L1=None, t0=None, dur=0.9, rot=180.0, rgb=(250, 250, 246), t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.L0, self.L1, self.t0, self.dur, self.rot, self.rgb = x, y, L0, L1 or L0, t0, dur, rot, rgb

    def bounds(self, res):
        L = max(self.L0, self.L1)
        return skia.Rect.MakeXYWH(self.x - L, self.y - L, 2 * L, 2 * L)

    def cues(self):
        return [("slide", self.t0, 0.3, {})] if (self.sfx and self.t0 is not None and self.t0 > 0.1) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.t0, self.dur)) if self.t0 is not None else 0.0
        L = self.L0 + (self.L1 - self.L0) * u
        W = L * 0.47
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeLTRB(-L / 2, -W / 2, L / 2, W / 2)
        p = paint(self.rgb, 0.9 * a, stroke=14)
        p.setPathEffect(skia.DashPathEffect.Make([46, 30], 0))
        c.drawRRect(skia.RRect.MakeRectXY(R, L * 0.16, L * 0.17), p)
        for sx in (-0.30, 0.30):                                     # dashed wheel arches
            for sy in (-1, 1):
                q = paint(self.rgb, 0.7 * a, stroke=8); q.setPathEffect(skia.DashPathEffect.Make([22, 18], 0))
                c.drawRect(skia.Rect.MakeXYWH(L * sx - L * 0.09, sy * W * 0.5 - W * 0.09, L * 0.18, W * 0.18), q)
        c.restore()


def _pine(c, R, a, planks=4, horiz=True, rgb=PINE):
    """a pine board area (planks with grain lines and gaps)"""
    c.drawRect(R, paint(rgb, a))
    n = planks
    for k in range(1, n):
        if horiz:
            yy = R.top() + R.height() * k / n
            c.drawLine(R.left(), yy, R.right(), yy, paint(PINE_DK, 0.75 * a, stroke=6))
        else:
            xx = R.left() + R.width() * k / n
            c.drawLine(xx, R.top(), xx, R.bottom(), paint(PINE_DK, 0.75 * a, stroke=6))
    for k in range(9):                                                # grain
        f = _hash(k * 7 + int(R.left()) % 97)
        if horiz:
            yy = R.top() + R.height() * (0.05 + 0.9 * f)
            c.drawLine(R.left() + 20, yy, R.right() - 20, yy + 6, paint(PINE_DK, 0.18 * a, stroke=3))
        else:
            xx = R.left() + R.width() * (0.05 + 0.9 * f)
            c.drawLine(xx, R.top() + 20, xx + 6, R.bottom() - 20, paint(PINE_DK, 0.18 * a, stroke=3))
    c.drawRect(R, paint(PINE_DK, a, stroke=8))


class EngineCrate(Item):
    """An open pine crate seen from above holding a GENERIC three-cylinder engine block (a steel block, three round bores
    in a row, a pulley at one end, bolts). The crate's front board (bottom strip, height board_h) is left plain for floor
    stencils. cyl_t: the three bores light firebrick one after another. EngineCrate(x, y, w, h, t_in, cyl_t=None)"""
    z = 34

    def __init__(self, x, y, w, h, t_in, cyl_t=None, board_h=230.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.cyl_t, self.bh = x, y, w, h, cyl_t, board_h

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 200, self.y - self.h / 2 - 200, self.w + 400, self.h + 400)

    def cues(self):
        return [("tick", self.cyl_t + 0.14 * k, 0.2, {}) for k in range(3)] if (self.sfx and self.cyl_t is not None and self.cyl_t > 0.1) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.34 * a, 44, 24)
        fr = 70.0                                                     # the crate's side boards
        _pine(c, skia.Rect.MakeLTRB(R.left(), R.top(), R.right(), R.top() + fr), a, 1)
        _pine(c, skia.Rect.MakeLTRB(R.left(), R.top() + fr, R.left() + fr, R.bottom() - self.bh), a, 1, False)
        _pine(c, skia.Rect.MakeLTRB(R.right() - fr, R.top() + fr, R.right(), R.bottom() - self.bh), a, 1, False)
        _pine(c, skia.Rect.MakeLTRB(R.left(), R.bottom() - self.bh, R.right(), R.bottom()), a, 2)   # the front board
        In = skia.Rect.MakeLTRB(R.left() + fr, R.top() + fr, R.right() - fr, R.bottom() - self.bh)
        c.drawRect(In, paint((120, 98, 66), a))                       # the crate's floor (in shadow)
        c.drawRect(skia.Rect.MakeLTRB(In.left(), In.top(), In.right(), In.top() + 40), paint(SH, 0.25 * a, blur=14))
        for k in range(5):                                            # straw / packing
            yy = In.top() + In.height() * (0.15 + 0.17 * k)
            c.drawLine(In.left() + 30, yy, In.right() - 30, yy + 14, paint((196, 170, 110), 0.35 * a, stroke=5))
        # the block
        bw, bh = In.width() * 0.74, In.height() * 0.70
        B = skia.Rect.MakeXYWH(In.centerX() - bw / 2 + In.width() * 0.04, In.centerY() - bh / 2, bw, bh)
        drop(c, B, 0.45 * a, 30, 16, rr=40)
        c.drawRRect(skia.RRect.MakeRectXY(B, 40, 40), _vgrad(0, B.top(), 0, B.bottom(), [STEEL_LT, STEEL, STEEL_DK], None, a))
        c.drawRRect(skia.RRect.MakeRectXY(B, 40, 40), paint(STEEL_DK, a, stroke=8))
        hd = B.makeInset(bw * 0.05, bh * 0.12)                        # the head face
        c.drawRRect(skia.RRect.MakeRectXY(hd, 26, 26), paint((132, 138, 142), a))
        c.drawRRect(skia.RRect.MakeRectXY(hd, 26, 26), paint(STEEL_DK, 0.7 * a, stroke=5))
        r = min(hd.height() * 0.36, hd.width() / 7.6)
        for k in range(3):
            cx = hd.left() + hd.width() * (0.22 + 0.28 * k)
            cy = hd.centerY()
            v = ramp(t, self.cyl_t + 0.14 * k, 0.25) if self.cyl_t is not None else 0.0
            c.drawCircle(cx, cy, r, paint((46, 48, 52), a))
            c.drawCircle(cx, cy, r * 0.78, paint(_mix((86, 90, 94), FIRE_LT, v), a))
            c.drawCircle(cx, cy, r, paint(_mix(STEEL_DK, FIRE_DK, v), a, stroke=10))
            if 0 < v < 1:
                c.drawCircle(cx, cy, r * (1.0 + 0.5 * (1 - v)), paint(FIRE, 0.6 * (1 - v) * a, stroke=8))
            for q in range(4):                                        # head bolts round each bore
                ang = math.pi / 4 + q * math.pi / 2
                c.drawCircle(cx + math.cos(ang) * r * 1.25, cy + math.sin(ang) * r * 1.25, 12, paint(STEEL_DK, a))
        px = B.left() - 10                                            # the pulley at the left end
        c.drawCircle(px, B.centerY(), bh * 0.26, paint((70, 74, 78), a))
        c.drawCircle(px, B.centerY(), bh * 0.26, paint(STEEL_DK, a, stroke=10))
        c.drawCircle(px, B.centerY(), bh * 0.08, paint(STEEL_LT, a))


class Chassis(Item):
    """A GENERIC small car drawn as a chalk X-ray from above (nose along +x rotated by rot; 180 = facing LEFT): the body
    outline, four wheels, the engine box at the front. drive_t: the FRONT wheels light firebrick, drive lines run from the
    engine to them and short arcs turn round them; disc_t: brake discs with calipers appear on the front wheels."""
    z = 35

    def __init__(self, x, y, L, t_in, drive_t=None, disc_t=None, rot=180.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.L, self.drive_t, self.disc_t, self.rot = x, y, L, drive_t, disc_t, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.L, self.y - self.L, 2 * self.L, 2 * self.L)

    def cues(self):
        out = []
        for tt in (self.drive_t, self.disc_t):
            if self.sfx and tt is not None and tt > 0.1:
                out.append(("pop", tt, 0.3, {}))
        return out

    def wheel_xy(self, front=True, side=1):
        """world point of a wheel centre (front / rear, side +1 / -1)"""
        L, W = self.L, self.L * 0.47
        lx, ly = (L * 0.30 if front else -L * 0.30), side * W * 0.47
        th = math.radians(self.rot)
        return self.x + lx * math.cos(th) - ly * math.sin(th), self.y + lx * math.sin(th) + ly * math.cos(th)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        L, W = self.L, self.L * 0.47
        chalk = (250, 250, 246)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeLTRB(-L / 2, -W / 2, L / 2, W / 2)
        c.drawRRect(skia.RRect.MakeRectXY(R, L * 0.16, L * 0.17), paint((214, 210, 200), 0.55 * a))
        c.drawRRect(skia.RRect.MakeRectXY(R, L * 0.16, L * 0.17), paint(FINK, 0.75 * a, stroke=12))
        cab = skia.Rect.MakeLTRB(-L * 0.34, -W * 0.38, L * 0.18, W * 0.38)
        p = paint(FINK, 0.4 * a, stroke=7); p.setPathEffect(skia.DashPathEffect.Make([30, 20], 0))
        c.drawRRect(skia.RRect.MakeRectXY(cab, L * 0.05, L * 0.05), p)
        Eb = skia.Rect.MakeLTRB(L * 0.22, -W * 0.22, L * 0.40, W * 0.22)          # the engine box (front)
        c.drawRRect(skia.RRect.MakeRectXY(Eb, 14, 14), paint(STEEL, 0.85 * a))
        c.drawRRect(skia.RRect.MakeRectXY(Eb, 14, 14), paint(STEEL_DK, a, stroke=6))
        vd = ramp(t, self.drive_t, 0.35) if self.drive_t is not None else 0.0
        vb = ramp(t, self.disc_t, 0.35) if self.disc_t is not None else 0.0
        c.drawLine(-L * 0.30, -W * 0.40, -L * 0.30, W * 0.40, paint(FINK, 0.5 * a, stroke=10))      # rear axle
        if vd > 0:                                                    # drive lines to the front wheels
            for sy in (-1, 1):
                c.drawLine(L * 0.30, sy * W * 0.20, L * 0.30, sy * W * (0.20 + 0.20 * ease_out_cubic(vd)), paint(FIRE, a * vd, stroke=16))
        for fx in (-0.30, 0.30):
            for sy in (-1, 1):
                front = fx > 0
                Wr = skia.Rect.MakeXYWH(L * fx - L * 0.095, sy * W * 0.47 - W * 0.10, L * 0.19, W * 0.20)
                v = vd if front else 0.0
                c.drawRRect(skia.RRect.MakeRectXY(Wr, L * 0.03, L * 0.03), paint(_mix((30, 30, 32), FIRE_LT, v), a))
                c.drawRRect(skia.RRect.MakeRectXY(Wr, L * 0.03, L * 0.03), paint(_mix((20, 20, 22), FIRE_DK, v), a, stroke=6))
                for q in range(4):                                    # tread
                    xx = Wr.left() + Wr.width() * (0.2 + 0.2 * q)
                    c.drawLine(xx, Wr.top() + 8, xx, Wr.bottom() - 8, paint((0, 0, 0), 0.25 * a, stroke=4))
                if front and vd > 0:                                  # turning arcs
                    ph = (t - self.drive_t) * 2.2
                    Rc = Wr.makeOutset(L * 0.05, L * 0.05)
                    pa = skia.Path(); pa.addArc(Rc, (ph * 360) % 360, 70)
                    c.drawPath(pa, paint(FIRE, 0.8 * a * vd, stroke=10))
                    pb = skia.Path(); pb.addArc(Rc, (ph * 360 + 180) % 360, 70)
                    c.drawPath(pb, paint(FIRE, 0.8 * a * vd, stroke=10))
                if front and vb > 0:                                  # disc + caliper, inboard of the wheel
                    dy = -sy * W * 0.10
                    cx_, cy_ = L * fx, sy * W * 0.47 + dy * 1.6
                    s = 0.6 + 0.4 * ease_out_back(vb)
                    c.drawCircle(cx_, cy_, L * 0.06 * s, paint(STEEL_LT, a * min(1.0, vb * 1.5)))
                    c.drawCircle(cx_, cy_, L * 0.06 * s, paint(STEEL_DK, a * min(1.0, vb * 1.5), stroke=6))
                    c.drawCircle(cx_, cy_, L * 0.02 * s, paint(STEEL_DK, a * min(1.0, vb * 1.5)))
                    Cp = skia.Rect.MakeXYWH(cx_ - L * 0.02, cy_ - sy * L * 0.075 - L * 0.025, L * 0.04, L * 0.05)
                    c.drawRRect(skia.RRect.MakeRectXY(Cp, 8, 8), paint(FIRE, a * vb))
        c.restore()


class DateStrip(Item):
    """A strip of steel month slats laid on the floor (x0 .. x1 at y; months = [(label, year)]): each slat carries its month
    (condb), the year is painted under the first slat of each year. wave = (t0, dur): the slats light (steel -> manila)
    left to right; pins = [(index, t)]: a firebrick pin drops on a slat. Labels are readable from t_in (they are months)."""
    z = 33

    def __init__(self, x0, x1, y, t_in, months, wave=None, pins=(), slat_h=150.0, size=76, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.months, self.wave, self.pins, self.sh, self.size = x0, x1, y, list(months), wave, list(pins), slat_h, size
        n = len(self.months)
        self.pitch = (x1 - x0) / n
        self.sw = self.pitch - 18

    def slat_x(self, i):
        return self.x0 + (i + 0.5) * self.pitch

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - self.sh - 300, self.x1 + 200, self.y + self.sh + 300)

    def cues(self):
        out = [("tick", tt, 0.25, {}) for (_i, tt) in self.pins if self.sfx and tt > 0.1]
        return out

    def texts_for_check(self, res, t=None):
        out = []
        for i, (lab, yr) in enumerate(self.months):
            out.append((lab, self.size, "condb", (self.slat_x(i), self.y + self.size * 0.36)))
            if i == 0 or self.months[i - 1][1] != yr:
                out.append((str(yr), self.size, "condb", (self.slat_x(i), self.y + self.sh / 2 + 30 + self.size)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        n = len(self.months)
        for i, (lab, yr) in enumerate(self.months):
            cx = self.slat_x(i)
            v = 0.0
            if self.wave is not None:
                v = ramp(t, self.wave[0] + self.wave[1] * i / max(1, n - 1), 0.2)
            R = skia.Rect.MakeXYWH(cx - self.sw / 2, self.y - self.sh / 2, self.sw, self.sh)
            drop(c, R, 0.25 * a, 18, 10)
            c.drawRRect(skia.RRect.MakeRectXY(R, 12, 12), paint(_mix((150, 156, 160), CARD, v), a))
            c.drawRRect(skia.RRect.MakeRectXY(R, 12, 12), paint(_mix(STEEL_DK, CARD_SH, v), a, stroke=6))
            draw_text(c, res, lab, cx, self.y + self.size * 0.36, self.size, "condb", INK, a, 0.02, "center")
            if i == 0 or self.months[i - 1][1] != yr:
                draw_text(c, res, str(yr), cx, self.y + self.sh / 2 + 30 + self.size, self.size, "condb", FMUTE, a, 0.02, "center")
                c.drawLine(cx - self.sw / 2, self.y + self.sh / 2 + 16, cx - self.sw / 2, self.y + self.sh / 2 + 40 + self.size,
                           paint(FMUTE, 0.6 * a, stroke=5))
        for (i, tt) in self.pins:
            u = ramp(t, tt, 0.3)
            if u <= 0:
                continue
            cx = self.slat_x(i)
            yy = self.y - self.sh / 2 - 10 - 60 * (1 - ease_out_cubic(u))
            c.drawCircle(cx + 8, yy + 12, 34, paint(SH, 0.3 * a * u, blur=8))
            c.drawCircle(cx, yy, 34, paint(FIRE_LT, a * u))
            c.drawCircle(cx, yy, 34, paint(FIRE_DK, a * u, stroke=8))
            c.drawCircle(cx - 10, yy - 10, 9, paint((255, 255, 255), 0.5 * a * u))


class Stanchions(Item):
    """Queue posts (chrome tops) joined by ropes, seen from above: pts = [(x, y)], posts appear one by one from t_in
    (stagger), ropes hook on at rope_t (or with the posts). closed=True joins the last post to the first."""
    z = 41

    def __init__(self, pts, t_in, rope_t=None, stagger=0.05, closed=False, rope=(150, 40, 34), t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.rope_t, self.stagger, self.closed, self.rope = list(pts), rope_t, stagger, closed, rope

    def bounds(self, res):
        xs, ys = [p[0] for p in self.pts], [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 200, min(ys) - 200, max(xs) + 200, max(ys) + 200)

    def cues(self):
        return [("tick", self.t_in, 0.2, {})] if (self.sfx and self.t_in > 0.1) else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t_in:
            return
        n = len(self.pts)
        segs = list(zip(self.pts, self.pts[1:])) + ([(self.pts[-1], self.pts[0])] if self.closed else [])
        rt = self.rope_t if self.rope_t is not None else self.t_in + self.stagger * n
        for k, (p, q) in enumerate(segs):
            u = ease_out_cubic(ramp(t, rt + 0.04 * k, 0.3))
            if u <= 0:
                continue
            ex, ey = p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u
            c.drawLine(p[0] + 10, p[1] + 16, ex + 10, ey + 16, paint(SH, 0.25 * a, stroke=16, blur=6))
            c.drawLine(p[0], p[1], ex, ey, paint(self.rope, a, stroke=16))
            c.drawLine(p[0], p[1] - 4, ex, ey - 4, paint((255, 255, 255), 0.18 * a, stroke=4))
        for k, (x, y) in enumerate(self.pts):
            u = ramp(t, self.t_in + self.stagger * k, 0.25)
            if u <= 0:
                continue
            s = 0.6 + 0.4 * ease_out_back(u)
            c.drawCircle(x + 14, y + 20, 46 * s, paint(SH, 0.35 * a * u, blur=10))
            c.drawCircle(x, y, 46 * s, paint((60, 62, 66), a * u))
            c.drawCircle(x, y, 32 * s, _vgrad(0, y - 32, 0, y + 32, [STEEL_LT, STEEL, STEEL_DK], None, a * u))
            c.drawCircle(x - 9, y - 9, 9 * s, paint((255, 255, 255), 0.6 * a * u))


class CalendarRow(Item):
    """n (fractional) wall calendars in a row on ONE scale (1 calendar = 1 year of something): dashed chalk slots for
    every calendar from t_in; the calendars drop in left to right from fill_t (stagger s each); the last one is cut to
    its fraction (a torn edge). (x0, y) = the first calendar's centre; w x h each, pitch apart."""
    z = 36

    def __init__(self, x0, y, n, t_in, fill_t=None, w=150.0, h=190.0, pitch=190.0, stagger=0.035, slots=True,
                 bind=INK, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.n, self.fill_t, self.w, self.h, self.p, self.st, self.slots, self.bind = x0, y, n, fill_t, w, h, pitch, stagger, slots, bind
        self.ncal = int(math.ceil(n - 1e-9))

    def cal_x(self, i):
        return self.x0 + i * self.p

    def span(self):
        return (self.x0 - self.w / 2, self.y - self.h / 2, self.cal_x(self.ncal - 1) + self.w / 2, self.y + self.h / 2)

    def end_x(self):
        """the right edge of the filled row (the fraction included)"""
        i = self.ncal - 1
        frac = self.n - i
        return self.cal_x(i) - self.w / 2 + self.w * frac

    def bounds(self, res):
        l, t_, r, b = self.span()
        return skia.Rect.MakeLTRB(l - 200, t_ - 200, r + 200, b + 200)

    def cues(self):
        return [("tick", self.fill_t, 0.3, {})] if (self.sfx and self.fill_t is not None and self.fill_t > 0.1) else []

    def _cal(self, c, R, a):
        drop(c, R, 0.28 * a, 16, 9)
        c.drawRect(R, paint(PAPER, a))
        c.drawRect(R, paint(CARD_SH, a, stroke=4))
        bh = R.height() * 0.20
        c.drawRect(skia.Rect.MakeLTRB(R.left(), R.top(), R.right(), R.top() + bh), paint(self.bind, a))
        for fx in (0.3, 0.7):
            c.drawCircle(R.left() + R.width() * fx, R.top(), R.width() * 0.05, paint(STEEL_DK, a, stroke=5))
        gx0, gy0 = R.left() + R.width() * 0.12, R.top() + bh + R.height() * 0.10
        cw, ch = R.width() * 0.76 / 5, (R.height() - bh) * 0.70 / 4
        for r_ in range(4):
            for q in range(5):
                c.drawRect(skia.Rect.MakeXYWH(gx0 + q * cw + cw * 0.15, gy0 + r_ * ch + ch * 0.2, cw * 0.7, ch * 0.55), paint((150, 146, 136), 0.55 * a))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        for i in range(self.ncal):
            cx = self.cal_x(i)
            frac = min(1.0, self.n - i)
            R = skia.Rect.MakeXYWH(cx - self.w / 2, self.y - self.h / 2, self.w, self.h)
            if self.slots:
                p = paint((250, 250, 246), 0.85 * a, stroke=9); p.setPathEffect(skia.DashPathEffect.Make([26, 18], 0))
                c.drawRect(skia.Rect.MakeLTRB(R.left(), R.top(), R.left() + R.width() * frac, R.bottom()), p)
            if self.fill_t is None:
                continue
            u = ramp(t, self.fill_t + self.st * i, 0.22)
            if u <= 0:
                continue
            s = 1.18 - 0.18 * ease_out_cubic(u)
            Rs = skia.Rect.MakeXYWH(cx - self.w * s / 2, self.y - self.h * s / 2 - 30 * (1 - u), self.w * s, self.h * s)
            if frac < 1:
                c.save()
                clip = skia.Path()
                xr = Rs.left() + Rs.width() * frac
                clip.moveTo(Rs.left() - 30, Rs.top() - 30); clip.lineTo(xr, Rs.top() - 30)
                k = 8
                for j in range(k + 1):                                # a torn edge
                    clip.lineTo(xr + (14 if j % 2 else -14), Rs.top() + Rs.height() * j / k)
                clip.lineTo(xr, Rs.bottom() + 30); clip.lineTo(Rs.left() - 30, Rs.bottom() + 30); clip.close()
                c.clipPath(clip, skia.ClipOp.kIntersect, True)
            self._cal(c, Rs, a * u)
            if frac < 1:
                c.restore()


class PourYard(TrayYard):
    """TrayYard whose shapes POUR in: every shape flies from src (x, y) along an arc into its slot, one after another
    from pour_t over pour_dur (the trays laid out empty, with ghost outlines, from t_in). Shapes in flight are drawn by
    .flight (add it too: it rides over the caption mask, so they come up off the belt)."""

    def __init__(self, x0, y0, n, t_in, src, pour_t, pour_dur=1.2, fly=0.45, **k):
        super().__init__(x0, y0, n, t_in, **k)
        self.src, self.pour_t, self.pour_dur, self.fly = src, pour_t, pour_dur, fly
        self.slots = []
        for i in range(self.ntr):
            frac = min(1.0, n - i)
            m = int(round(frac * self.TRAY_COLS * self.TRAY_ROWS))
            tx, ty = self.tray_xy(i)
            for j in range(m):
                r_, q = divmod(j, self.TRAY_COLS)
                self.slots.append((tx + (q - (self.TRAY_COLS - 1) / 2) * self.tok * 0.62,
                                   ty + (r_ - (self.TRAY_ROWS - 1) / 2) * self.tok * 1.08))
        N = len(self.slots)
        order = sorted(range(N), key=lambda j: (self.slots[j][1], self.slots[j][0]))[::-1]   # bottom rows first
        self.t_land = [0.0] * N
        for rank, j in enumerate(order):
            self.t_land[j] = pour_t + fly + pour_dur * rank / max(1, N - 1)
        self.t_end = max(self.t_land) if N else pour_t
        self.lit = [(0, self.ntr - 1, self.t_end - 0.3, 0.0)]           # once every shape has landed: the lit trays
        self.flight = _PourFlight(self)

    def cues(self):
        return [("tick", self.pour_t + self.pour_dur * k / 6, 0.18, {}) for k in range(7)] if self.sfx and self.pour_t > 0.1 else []

    def draw(self, c, res, t):
        if t >= self.t_end + 0.05:
            return super().draw(c, res, t)                            # all landed: the lit tray images
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        off = self._tray_img(res, False)
        for i in range(self.ntr):
            x, y = self.tray_xy(i)
            R = skia.Rect.MakeXYWH(x - self.tw / 2, y - self.th / 2, self.tw, self.th)
            c.drawRect(R.makeOffset(self.tok * 0.25, self.tok * 0.35), paint(SH, 0.22 * a, blur=self.tok * 0.4))
            c.drawRect(R, paint(self.tray_rgb, 0.95 * a))
            c.drawRect(R, paint(STEEL_DK, 0.9 * a, stroke=max(3.0, self.tok * 0.12)))
            c.drawRect(R.makeInset(self.tok * 0.12, self.tok * 0.12), paint(STEEL_LT, 0.35 * a, stroke=max(1.5, self.tok * 0.05)))
            Ri = skia.Rect.MakeXYWH(R.left() - 0.5, R.top() - 0.5, self.tw + 1, self.th + 1)
            c.drawImageRect(off, Ri, SAMPLING, paint((255, 255, 255), a))
        for (sx, sy), tl in zip(self.slots, self.t_land):
            if t >= tl:
                bump = 1.0 + 0.25 * (1 - ramp(t, tl, 0.15))
                draw_token(c, sx, sy, self.tok * bump, TOKEN, a)


class _PourFlight(Item):
    """the shapes of a PourYard while they fly (drawn over the caption mask)"""
    z = 97

    def __init__(self, yard):
        super().__init__(yard.pour_t, None, None, False)
        self.y_ = yard

    def visible(self, t):
        return self.y_.pour_t - 0.01 <= t <= self.y_.t_end + 0.02

    def bounds(self, res):
        return None

    def draw(self, c, res, t):
        Y = self.y_
        sx0, sy0 = Y.src
        for (tx, ty), tl in zip(Y.slots, Y.t_land):
            t0 = tl - Y.fly
            if not (t0 <= t < tl):
                continue
            u = (t - t0) / Y.fly
            e = ease_out_cubic(u)
            lift = 420.0 * math.sin(math.pi * u)
            x = sx0 + (tx - sx0) * e
            y = sy0 + (ty - sy0) * e - lift * (1 - e * 0.3)
            rot = -90.0 + 140.0 * (1 - u)
            draw_token(c, x, y, Y.tok * (1.0 + 0.3 * math.sin(math.pi * u)), TOKEN, min(1.0, u * 4), rot=rot)


class Barrier(Item):
    """A boom barrier seen from above: a steel post box at (x, y) and a striped arm (firebrick / white) reaching along
    +x rot (length L). The arm is UP (foreshortened to a stub) until down_t, then swings DOWN across the lane."""
    z = 44

    def __init__(self, x, y, L, t_in, down_t=None, rot=90.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.L, self.down_t, self.rot = x, y, L, down_t, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.L - 200, self.y - self.L - 200, 2 * self.L + 400, 2 * self.L + 400)

    def cues(self):
        return [("stamp", self.down_t + 0.35, 0.35, {})] if (self.sfx and self.down_t is not None and self.down_t > 0.1) else []

    def shakes(self):
        return [(self.down_t + 0.38, 3, 0.18)] if self.down_t is not None else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.down_t, 0.45)) if self.down_t is not None else 0.0
        if u >= 0.98:
            u = 1.0 + 0.03 * math.sin((t - self.down_t - 0.45) * 18) * math.exp(-(t - self.down_t - 0.45) * 6)   # it bounces
        ln = self.L * (0.10 + 0.90 * u)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        Ar = skia.Rect.MakeLTRB(40, -34, 40 + ln, 34)
        c.drawRect(Ar.makeOffset(22, 30), paint(SH, 0.30 * a, blur=10))
        c.drawRect(Ar, paint((246, 244, 238), a))
        n = max(1, int(ln / 150))
        for k in range(n):
            if k % 2 == 0:
                x0 = 40 + ln * k / n
                c.drawRect(skia.Rect.MakeLTRB(x0, -34, x0 + ln / n, 34), paint(FIRE, a))
        c.drawRect(Ar, paint((60, 40, 36), 0.6 * a, stroke=5))
        c.drawCircle(40 + ln, 0, 30, paint(FIRE_DK, a))
        P = skia.Rect.MakeXYWH(-90, -90, 180, 180)                    # the post box
        drop(c, P, 0.35 * a, 30, 14)
        c.drawRRect(skia.RRect.MakeRectXY(P, 18, 18), _vgrad(0, -90, 0, 90, [STEEL_LT, STEEL, STEEL_DK], None, a))
        c.drawRRect(skia.RRect.MakeRectXY(P, 18, 18), paint(STEEL_DK, a, stroke=7))
        c.drawCircle(0, 0, 36, paint(STEEL_DK, a))
        c.restore()


class QueueCars(Item):
    """A queue of GENERIC small cars (top view, length L) along a line from (x0, y) back to the left (gap apart), nose
    +x (facing the barrier). They roll up from t_in and stop (stall) at stop_t, bunching nose to tail."""
    z = 37

    def __init__(self, x0, y, n, t_in, stop_t, L=300.0, gap=360.0, roll=420.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.n, self.stop_t, self.L, self.gap, self.roll = x0, y, n, stop_t, L, gap, roll
        self.bodies = [_mix((236, 232, 222), (196, 200, 204), _hash(k * 13) * 0.8) for k in range(n)]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.n * self.gap - self.roll - 400, self.y - 400, self.x0 + 400, self.y + 400)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        for k in range(self.n):
            u = ease_out_cubic(ramp(t, self.t_in + 0.06 * k, max(0.3, self.stop_t - self.t_in - 0.06 * k)))
            x = self.x0 - k * self.gap - self.roll * (1 - u)
            yy = self.y + (12 if k % 2 else -10)
            draw_car(c, x, yy, self.L, 0.0, self.bodies[k], a)


class Crate(Item):
    """A shipping crate seen from above (pine planks, a stencilled lid): rows [(text, size, font, lit_t, rgb)] painted on
    the lid, each hidden until its lit_t (None = readable from the start). It can arrive along a path (frm -> (x, y)
    from t_in over dur), riding over the caption mask (z 97) while it comes up off the belt."""
    z = 97

    def __init__(self, x, y, w, h, t_in, rows, frm=None, dur=0.85, text_dy=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rows, self.frm, self.dur = x, y, w, h, list(rows), frm, dur
        self.text_dy = text_dy

    def bounds(self, res):
        xs = [self.x] + ([self.frm[0]] if self.frm else [])
        ys = [self.y] + ([self.frm[1]] if self.frm else [])
        return skia.Rect.MakeLTRB(min(xs) - self.w, min(ys) - self.h, max(xs) + self.w, max(ys) + self.h)

    def cues(self):
        out = [("slide", self.t_in, 0.35, {})] if (self.sfx and self.frm is not None and self.t_in > 0.1) else []
        out += [("pop", r[3], 0.25, {}) for r in self.rows if self.sfx and r[3] is not None and r[3] > 0.1]
        return out

    def _ys(self):
        tot = sum(r[1] * 1.3 for r in self.rows)
        y = self.y + self.text_dy - tot / 2
        out = []
        for r in self.rows:
            y += r[1] * 1.0
            out.append(y)
            y += r[1] * 0.3
        return out

    def texts_for_check(self, res, t=None):
        if t is not None and t < self.t_in + self.dur:
            return []
        return [(r[0], r[1], r[2], (self.x, yb)) for r, yb in zip(self.rows, self._ys())]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in - 0.05, 0.15)
        if a <= 0:
            return
        x, y = _slide(t, self.t_in, self.dur, self.frm, (self.x, self.y))
        c.save(); c.translate(x - self.x, y - self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.36 * a, 46, 24)
        _pine(c, R, a, 5)
        for fx in (0.0, 1.0):                                         # end battens
            xx = R.left() + (R.width() - 90) * fx
            c.drawRect(skia.Rect.MakeXYWH(xx, R.top(), 90, R.height()), paint(PINE_DK, 0.55 * a))
        for (yy, xx) in ((R.top() + 60, R.left() + 45), (R.bottom() - 60, R.left() + 45), (R.top() + 60, R.right() - 45), (R.bottom() - 60, R.right() - 45)):
            c.drawCircle(xx, yy, 12, paint(STEEL_DK, a))
        for r, yb in zip(self.rows, self._ys()):
            txt, size, font, lt, rgb = r
            v = ramp(t, lt, 0.25) if lt is not None else 1.0        # a row that carries a figure is hidden until its word
            if v > 0:
                draw_text(c, res, txt, self.x, yb, size, font, rgb, a * v, 0.05, "center")
        c.restore()


class RubberStamp(Item):
    """A rubber-stamp impression slammed on at t_in (ch01's _Stamp, generalised): a firebrick box with rows
    [(text, size)], rotated; a small shake and a "stamp" sound."""
    z = 98

    def __init__(self, x, y, t_in, rows, w=860.0, h=360.0, rot=-5.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.rows, self.w, self.h, self.rot = x, y, list(rows), w, h, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def cues(self):
        return [("stamp", self.t_in, 0.6, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.03, 5, 0.25)]

    def _ys(self):
        tot = sum(s * 1.25 for _, s in self.rows)
        y = -tot / 2
        out = []
        for _, s in self.rows:
            y += s * 1.0
            out.append(y)
            y += s * 0.25
        return out

    def texts_for_check(self, res, t=None):
        return [(txt, s, "stencil", (self.x, self.y + yb)) for (txt, s), yb in zip(self.rows, self._ys())]

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.18)
        a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        s = 1.25 - 0.25 * ease_out_cubic(u)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        R = skia.Rect.MakeLTRB(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2)
        c.drawRect(R, paint(FIRE, 0.85 * u * a, stroke=18))
        c.drawRect(R.makeInset(30, 30), paint(FIRE, 0.6 * u * a, stroke=6))
        for (txt, sz), yb in zip(self.rows, self._ys()):
            draw_text(c, res, txt, 0, yb, sz, "stencil", FIRE, 0.9 * u * a, 0.08, "center")
        c.restore()


class QuoteCard(Item):
    """A typed quote card (a RECREATION of published words): a white card on a clipboard, a header (monob) readable from
    t_in, the quote typed in Courier Prime and shown as grey rows until lit_t (then typed on, left to right), a source
    line (condb) and the RECREATION footer. hi = [(line index, t)] lays a pale firebrick band under a line.
    (x, y) = LEFT-CENTRE (like JobCard). The quote is wrapped to the card's width."""
    z = 40

    def __init__(self, x, y, w, h, t_in, lit_t, quote, header="", source="", size=76, hi=(), footer="RECREATION",
                 type_dur=0.5, t_out=None, z=None, sfx=True, quote_marks=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t = x, y, w, h, lit_t
        self.quote = ("“" + quote + "”") if quote_marks else quote
        self.header, self.source, self.size, self.hi, self.footer, self.td = header, source, size, list(hi), footer, type_dur
        self._lines = None

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - self.h / 2 - 300, self.w + 400, self.h + 600)

    def cues(self):
        out = [("pop", self.lit_t, 0.3, {})] if (self.sfx and self.lit_t is not None and self.lit_t > 0.1) else []
        out += [("pencil", tt, 0.3, {}) for (_i, tt) in self.hi if self.sfx and tt > 0.1]
        return out

    def lines(self, res):
        if self._lines is None:
            self._lines = wrap_words(res, self.quote, self.size, self.w - 120, "mono", 0.0)
        return self._lines

    def _layout(self, res):
        top = self.y - self.h / 2
        y = top + 60
        rows = []
        if self.header:
            y += 76
            rows.append(("header", self.header, y))
            y += 40
        for s in self.lines(res):
            y += self.size * 1.32
            rows.append(("q", s, y))
        if self.source:
            y += 30 + 80
            rows.append(("src", self.source, y))
        return rows

    def texts_for_check(self, res, t=None):
        out = []
        for kind, s, y in self._layout(res):
            if kind == "q" and t is not None and self.lit_t is not None and t < self.lit_t:
                continue
            size, font = {"header": (76, "monob"), "q": (self.size, "mono"), "src": (80, "condb")}[kind]
            w = kit.text_width(res, s, size, font, 0.02)
            out.append((s, size, font, (self.x + 60 + w / 2, y)))
        if self.footer:
            w = kit.text_width(res, self.footer, 76, "condb", 0.08)
            out.append((self.footer, 76, "condb", (self.x + self.w - 50 - w / 2, self._footer_y(res))))
        return out

    def footer_on_header(self, res):
        """the RECREATION footer sits on the header line (right) when both fit, else at the card's bottom"""
        if not (self.header and self.footer):
            return False
        return (kit.text_width(res, self.header, 76, "monob", 0.02) + kit.text_width(res, self.footer, 76, "condb", 0.08)
                + 80 < self.w - 110)

    def _footer_y(self, res):
        if self.footer_on_header(res):
            return self.y - self.h / 2 + 60 + 76
        return self.y + self.h / 2 - 40

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x, self.y - self.h / 2, self.w, self.h)
        Bd = R.makeOutset(34, 34)
        Bd = skia.Rect.MakeLTRB(Bd.left(), Bd.top() - 40, Bd.right(), Bd.bottom())
        drop(c, Bd, 0.32 * a, 30, 18)
        c.drawRRect(skia.RRect.MakeRectXY(Bd, 22, 22), paint(BOARD_HB, a))
        c.drawRRect(skia.RRect.MakeRectXY(Bd, 22, 22), paint((80, 58, 36), 0.8 * a, stroke=5))
        c.drawRect(R, paint(PAPER, a))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 255, 0.1), (80, 70, 50, 0.06)], None, a))
        cw = min(420.0, R.width() * 0.45)
        Cl = skia.Rect.MakeXYWH(R.centerX() - cw / 2, Bd.top() - 26, cw, 110)
        c.drawRRect(skia.RRect.MakeRectXY(Cl.makeOffset(10, 16), 18, 18), paint(SH, 0.3 * a, blur=8))
        c.drawRRect(skia.RRect.MakeRectXY(Cl, 18, 18), _vgrad(0, Cl.top(), 0, Cl.bottom(), [STEEL_LT, STEEL, STEEL_DK], None, a))
        c.drawCircle(Cl.centerX(), Cl.top() + 40, 16, paint(STEEL_DK, a))
        v = ramp(t, self.lit_t, self.td) if self.lit_t is not None else 1.0
        qi = -1
        for kind, s, y in self._layout(res):
            if kind == "header":
                draw_text(c, res, s, self.x + 60, y, 76, "monob", INK, a, 0.02, "left")
            elif kind == "src":
                draw_text(c, res, s, self.x + 60, y, 80, "condb", MUTE, a * (0.35 + 0.65 * min(1.0, v * 2)), 0.02, "left")
            else:
                qi += 1
                w = kit.text_width(res, s, self.size, "mono", 0.0)
                for (hi_i, hi_t) in self.hi:
                    if hi_i == qi:
                        u = ease_out_cubic(ramp(t, hi_t, 0.5))
                        if u > 0:
                            c.drawRect(skia.Rect.MakeLTRB(self.x + 40, y - self.size * 0.85, self.x + 40 + (w + 40) * u, y + self.size * 0.25),
                                       paint(HILITE, 0.9 * a))
                if v < 1:                                             # grey rows (not yet readable)
                    c.drawRect(skia.Rect.MakeLTRB(self.x + 60 + w * v, y - self.size * 0.55, self.x + 60 + w, y - self.size * 0.05),
                               paint((196, 192, 182), a))
                if v > 0:
                    n = len(s)
                    nn = n if v >= 1 else int(n * v)
                    if nn > 0:
                        draw_text(c, res, s[:nn], self.x + 60, y, self.size, "mono", INK, a, 0.0, "left")
        if self.footer:
            draw_text(c, res, self.footer, self.x + self.w - 50, self._footer_y(res), 76, "condb", FIRE_DK, a, 0.08, "right")


class RollCar(CarTop):
    """CarTop that arrives along a short path (frm -> (x, y) from t_in over dur), e.g. off the belt into its bay (z 97:
    it rides over the caption mask while it comes up). lit_t brightens it from pale grey (CarTop)."""
    z = 97

    def __init__(self, x, y, L, t_in, frm=None, dur=0.85, **k):
        super().__init__(x, y, L, t_in, **k)
        self.frm, self.dur = frm, dur

    def bounds(self, res):
        xs = [self.x] + ([self.frm[0]] if self.frm else [])
        ys = [self.y] + ([self.frm[1]] if self.frm else [])
        return skia.Rect.MakeLTRB(min(xs) - self.L, min(ys) - self.L, max(xs) + self.L, max(ys) + self.L)

    def cues(self):
        return [("slide", self.t_in, 0.35, {})] if (self.frm is not None and self.t_in > 0.1) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in - 0.05, 0.15)
        if a <= 0:
            return
        x, y = _slide(t, self.t_in, self.dur, self.frm, (self.x, self.y))
        v = ramp(t, self.lit_t, 0.6) if self.lit_t is not None else 1.0
        draw_car(c, x, y, self.L, self.rot, _mix((188, 184, 176), self.body, v), a)
        if self.lit_t is not None and 0 < v < 1:                        # a polish sweep across the body
            W = self.L * 0.47
            c.save(); c.translate(x, y); c.rotate(self.rot)
            R = skia.Rect.MakeLTRB(-self.L / 2, -W / 2, self.L / 2, W / 2)
            c.clipRRect(skia.RRect.MakeRectXY(R, self.L * 0.16, self.L * 0.17), skia.ClipOp.kIntersect, True)
            sx = -self.L * 0.7 + self.L * 1.4 * v
            p = skia.Path(); p.moveTo(sx - 60, -W); p.lineTo(sx + 60, -W); p.lineTo(sx - 60, W); p.lineTo(sx - 180, W); p.close()
            c.drawPath(p, paint((255, 255, 255), 0.55 * a * math.sin(math.pi * v)))
            c.restore()


class ClipYard(TrayYard):
    """TrayYard drawn only inside a world rect clip = (x0, y0, x1, y1) (e.g. the left half of a tray: 20 of 40 shapes as
    4 columns x 5 rows)."""

    def __init__(self, x0, y0, n, t_in, clip=None, **k):
        super().__init__(x0, y0, n, t_in, **k)
        self.clip = clip

    def draw(self, c, res, t):
        if self.clip is None:
            return super().draw(c, res, t)
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(*self.clip), skia.ClipOp.kIntersect, True)
        super().draw(c, res, t)
        c.restore()


# ===================================================================== stage 3 (chapters IV-V): new items
# KitCrate, FeederLanes, PegBoard, CoinTray, Container, PinField, ShareGauge, StepRack, Envelope, Certificate, Bundles,
# NamePlate. All world px, t_in / t_out, bounds(); texts_for_check where they carry type (centre x, baseline y).

def _rows_ys(rows, cy):
    """baselines for rows [(text, size, ...)] stacked around cy (1.0 x size each, 0.3 x size gaps)"""
    tot = sum(r[1] * 1.3 for r in rows) - (rows[-1][1] * 0.3 if rows else 0)
    y = cy - tot / 2
    out = []
    for r in rows:
        y += r[1] * 1.0
        out.append(y)
        y += r[1] * 0.3
    return out


def _draw_tyre(c, x, y, r, a):
    c.drawCircle(x + r * 0.08, y + r * 0.12, r, paint(SH, 0.3 * a, blur=r * 0.15))
    c.drawCircle(x, y, r, paint((30, 30, 32), a))
    c.drawCircle(x, y, r * 0.58, paint((120, 124, 128), a))
    c.drawCircle(x, y, r * 0.58, paint((60, 62, 66), a, stroke=r * 0.06))
    for k in range(5):
        ang = math.radians(72 * k)
        c.drawCircle(x + math.cos(ang) * r * 0.32, y + math.sin(ang) * r * 0.32, r * 0.06, paint((60, 62, 66), a))
    for k in range(18):                                                # tread blocks
        ang = math.radians(20 * k)
        c.drawLine(x + math.cos(ang) * r * 0.82, y + math.sin(ang) * r * 0.82, x + math.cos(ang) * r * 0.98,
                   y + math.sin(ang) * r * 0.98, paint((70, 70, 74), a, stroke=r * 0.06))


def _draw_seat(c, x, y, w, h, a, rgb=(64, 70, 82)):
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    drop(c, R, 0.3 * a, 18, 10)
    c.drawRRect(skia.RRect.MakeRectXY(R, w * 0.22, w * 0.22), paint(rgb, a))
    B = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h * 0.32)                     # the backrest
    c.drawRRect(skia.RRect.MakeRectXY(B, w * 0.2, w * 0.2), paint(_mix(rgb, (0, 0, 0), 0.25), a))
    for k in range(1, 4):
        xx = x - w / 2 + w * k / 4
        c.drawLine(xx, y - h * 0.1, xx, y + h / 2 - h * 0.08, paint((255, 255, 255), 0.12 * a, stroke=4))


class KitCrate(Item):
    """A CKD kit crate seen from above (pine), riding up off the belt along frm -> (x, y) from t_in over dur (z 97 while it
    rides). rows [(text, size, font, lit_t, rgb)] are stencilled on its lid (hidden until lit_t). open_t slides the lid off
    to the right (it tips and fades) and shows the kit inside: generic parts packed in straw (a tyre, a seat, a steering
    wheel, boxed parts). Parts are generic, never a real part's design."""
    z = 97

    def __init__(self, x, y, w, h, t_in, rows=(), frm=None, dur=0.85, open_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rows, self.frm, self.dur, self.open_t = x, y, w, h, list(rows), frm, dur, open_t

    def bounds(self, res):
        xs = [self.x] + ([self.frm[0]] if self.frm else [])
        ys = [self.y] + ([self.frm[1]] if self.frm else [])
        return skia.Rect.MakeLTRB(min(xs) - self.w * 1.5, min(ys) - self.h, max(xs) + self.w * 1.5, max(ys) + self.h)

    def cues(self):
        out = [("slide", self.t_in, 0.35, {})] if (self.sfx and self.frm is not None and self.t_in > 0.1) else []
        out += [("pop", r[3], 0.25, {}) for r in self.rows if self.sfx and r[3] is not None and r[3] > 0.1]
        if self.sfx and self.open_t is not None:
            out.append(("slide", self.open_t, 0.4, {}))
        return out

    def texts_for_check(self, res, t=None):
        if t is not None and t < self.t_in + self.dur:
            return []
        if self.open_t is not None and t is not None and t > self.open_t:
            return []
        return [(r[0], r[1], r[2], (self.x, yb)) for r, yb in zip(self.rows, _rows_ys(self.rows, self.y))]

    def _inside(self, c, R, a):
        c.drawRect(R, paint((92, 70, 44), a))
        for k in range(26):                                           # straw
            f1, f2, f3 = _hash(k * 3 + 1), _hash(k * 5 + 2), _hash(k * 7 + 3)
            x0 = R.left() + R.width() * f1
            y0 = R.top() + R.height() * f2
            c.drawLine(x0, y0, x0 + 120 * (f3 - 0.5), y0 + 60 * (f1 - 0.5), paint((214, 182, 112), 0.7 * a, stroke=6))
        w, h = R.width(), R.height()
        _draw_tyre(c, R.left() + w * 0.20, R.top() + h * 0.50, min(w, h) * 0.30, a)
        _draw_seat(c, R.left() + w * 0.50, R.top() + h * 0.50, w * 0.20, h * 0.70, a)
        sx, sy, sr = R.left() + w * 0.80, R.top() + h * 0.30, min(w, h) * 0.17        # a steering wheel
        c.drawCircle(sx, sy, sr, paint((40, 40, 44), a, stroke=sr * 0.22))
        c.drawCircle(sx, sy, sr * 0.25, paint((40, 40, 44), a))
        for ang in (90, 210, 330):
            rr = math.radians(ang)
            c.drawLine(sx, sy, sx + math.cos(rr) * sr, sy + math.sin(rr) * sr, paint((40, 40, 44), a, stroke=sr * 0.14))
        for k in range(3):                                            # boxed parts
            B = skia.Rect.MakeXYWH(R.left() + w * (0.68 + 0.1 * k), R.top() + h * 0.58, w * 0.085, h * 0.30)
            c.drawRect(B, paint((196, 160, 110), a))
            c.drawRect(B, paint((120, 92, 60), a, stroke=4))
            c.drawLine(B.centerX(), B.top(), B.centerX(), B.bottom(), paint((150, 120, 80), a, stroke=6))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in - 0.05, 0.15)
        if a <= 0:
            return
        x, y = _slide(t, self.t_in, self.dur, self.frm, (self.x, self.y))
        c.save(); c.translate(x - self.x, y - self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.36 * a, 46, 24)
        c.drawRect(R, paint(PINE_DK, a))
        u = ease_in_out(ramp(t, self.open_t, 0.7)) if self.open_t is not None else 0.0
        if u > 0:
            self._inside(c, R.makeInset(46, 46), a)
        if u < 1:
            c.save()
            c.translate(self.x + u * self.w * 0.30, self.y - u * self.h * 0.45); c.rotate(u * 8); c.translate(-self.x, -self.y)
            la = a * (1 - u) ** 1.5
            _pine(c, R, la, 5)
            for fx in (0.0, 1.0):
                xx = R.left() + (R.width() - 90) * fx
                c.drawRect(skia.Rect.MakeXYWH(xx, R.top(), 90, R.height()), paint(PINE_DK, 0.55 * la))
            for (yy, xx) in ((R.top() + 60, R.left() + 45), (R.bottom() - 60, R.left() + 45), (R.top() + 60, R.right() - 45),
                             (R.bottom() - 60, R.right() - 45)):
                c.drawCircle(xx, yy, 12, paint(STEEL_DK, la))
            for r, yb in zip(self.rows, _rows_ys(self.rows, self.y)):
                txt, size, font, lt, rgb = r
                v = ramp(t, lt, 0.25) if lt is not None else 1.0
                if v > 0:
                    draw_text(c, res, txt, self.x, yb, size, font, rgb, la * v, 0.05, "center")
            c.restore()
        c.restore()


class FeederLanes(Item):
    """Roller feeder lanes seen from above: lanes [(x, y_top, y_bot, t_in)] draw on downwards from their t_in (steel side
    rails, rollers), then small taped parts boxes ride them down towards the main belt (spacing, speed). A pallet dock at
    the top of each lane. (Boxes are generic; nothing carries a maker's mark.)"""
    z = 31

    def __init__(self, lanes, t_in, width=170.0, speed=240.0, spacing=330.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.lanes, self.wd, self.speed, self.spacing = list(lanes), width, speed, spacing

    def bounds(self, res):
        xs = [l[0] for l in self.lanes]
        y0 = min(l[1] for l in self.lanes)
        y1 = max(l[2] for l in self.lanes)
        return skia.Rect.MakeLTRB(min(xs) - 600, y0 - 400, max(xs) + 600, y1 + 200)

    def cues(self):
        return [("tick", l[3], 0.2, {}) for l in self.lanes if self.sfx and l[3] > 0.1]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        hw = self.wd / 2
        for (x, y0, y1, t0) in self.lanes:
            u = ease_out_cubic(ramp(t, t0, 0.55))
            if u <= 0:
                continue
            ye = y0 + (y1 - y0) * u
            R = skia.Rect.MakeLTRB(x - hw, y0, x + hw, ye)
            c.drawRect(R.makeOffset(18, 26), paint(SH, 0.22 * a, blur=10))
            c.drawRect(R, paint((70, 74, 78), a))
            k = 0
            yy = y0 + 18
            while yy < ye - 10:                                        # rollers
                c.drawRect(skia.Rect.MakeLTRB(x - hw + 16, yy - 9, x + hw - 16, yy + 9),
                           _vgrad(0, yy - 9, 0, yy + 9, [STEEL_LT, STEEL, STEEL_DK], None, a))
                yy += 36; k += 1
            for sx in (-1, 1):                                         # side rails
                c.drawRect(skia.Rect.MakeLTRB(x + sx * hw - 14, y0, x + sx * hw + 14, ye),
                           _vgrad(x + sx * hw - 14, 0, x + sx * hw + 14, 0, [STEEL_LT, STEEL_DK], None, a))
            # boxes riding down
            if t > t0 + 0.4:
                s = (t - t0 - 0.4) * self.speed
                n = int((y1 - y0) / self.spacing) + 2
                c.save(); c.clipRect(skia.Rect.MakeLTRB(x - hw - 40, y0 + 10, x + hw + 40, ye))
                for j in range(n):
                    by = y0 + 60 + (s - j * self.spacing)
                    if by < y0 + 40 or by > y1 + 80:
                        continue
                    bw, bh = self.wd * 0.80, self.wd * 0.66
                    B = skia.Rect.MakeXYWH(x - bw / 2, by - bh / 2, bw, bh)
                    c.drawRect(B.makeOffset(12, 18), paint(SH, 0.3 * a, blur=8))
                    c.drawRect(B, paint((200, 166, 116), a))
                    c.drawRect(B, paint((128, 98, 62), a, stroke=4))
                    c.drawRect(skia.Rect.MakeLTRB(B.centerX() - 10, B.top(), B.centerX() + 10, B.bottom()), paint((226, 214, 180), a))
                c.restore()


class PegBoard(Item):
    """A perforated steel board with n pegs (small manila tags) on ONE scale (1 peg = 1 supplier): cols a row at pitch p from
    the top-left peg (x0, y0). Holes show from t_in; the pegs are hung in a wave from lit_t over dur (left to right, top
    to bottom). panel=True draws the board's backing a margin around the pegs; extra_rows adds empty holes below (room)."""
    z = 33

    def __init__(self, x0, y0, n, t_in, cols=25, pitch=52.0, lit_t=None, dur=1.0, panel=True, extra_rows=0, t_out=None,
                 z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.n, self.cols, self.p, self.lit_t, self.dur, self.panel = x0, y0, n, cols, pitch, lit_t, dur, panel
        self.rows = int(math.ceil(n / cols)) + extra_rows

    def span(self):
        return (self.x0 - self.p * 0.6, self.y0 - self.p * 0.6, self.x0 + (self.cols - 1) * self.p + self.p * 0.6,
                self.y0 + (self.rows - 1) * self.p + self.p * 0.6)

    def bounds(self, res):
        l, t, r, b = self.span()
        return skia.Rect.MakeLTRB(l - 100, t - 100, r + 100, b + 100)

    def cues(self):
        return [("tick", self.lit_t + self.dur * k / 5, 0.15, {}) for k in range(6)] if (self.sfx and self.lit_t is not None and self.lit_t > 0.1) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        l, tp, r, b = self.span()
        P = skia.Rect.MakeLTRB(l, tp, r, b)
        if self.panel:
            drop(c, P, 0.30 * a, 30, 16)
            c.drawRect(P, paint((96, 100, 104), a))
            c.drawRect(P, paint(STEEL_DK, a, stroke=10))
        p = self.p
        N = self.rows * self.cols
        for i in range(N):
            q, rr = i % self.cols, i // self.cols
            x, y = self.x0 + q * p, self.y0 + rr * p
            if i < self.n and self.lit_t is not None:
                u = ramp(t, self.lit_t + self.dur * i / max(1, self.n - 1), 0.18)
            else:
                u = 0.0
            if u < 1:
                c.drawCircle(x, y - p * 0.22, p * 0.08, paint((40, 42, 44), a))
            if u > 0:
                s = 0.7 + 0.3 * ease_out_back(u)
                tw, th = p * 0.56 * s, p * 0.72 * s
                T = skia.Rect.MakeXYWH(x - tw / 2, y - th / 2, tw, th)
                c.drawRect(T.makeOffset(p * 0.06, p * 0.08), paint(SH, 0.3 * a * u))
                c.drawRect(T, paint(CARD, a * u))
                c.drawCircle(x, y - th * 0.28, p * 0.06, paint((96, 100, 104), a * u))


class CoinTray(Item):
    """A steel tray of n coins (cols a row, pitch p): every coin a ₹1 piece seen from above (generic: a ₹ sign, no emblem).
    From lit_t the first n_lit coins turn bright brass in a wave over dur; the rest stay dull steel (not labelled)."""
    z = 34

    def __init__(self, x0, y0, n, n_lit, t_in, lit_t, cols=10, pitch=86.0, dur=0.9, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.n, self.n_lit, self.lit_t, self.cols, self.p, self.dur = x0, y0, n, n_lit, lit_t, cols, pitch, dur
        self.rows = int(math.ceil(n / cols))

    def span(self):
        m = self.p * 0.75
        return (self.x0 - m, self.y0 - m, self.x0 + (self.cols - 1) * self.p + m, self.y0 + (self.rows - 1) * self.p + m)

    def bounds(self, res):
        l, t, r, b = self.span()
        return skia.Rect.MakeLTRB(l - 100, t - 100, r + 100, b + 100)

    def cues(self):
        return [("tick", self.lit_t + self.dur * k / 6, 0.15, {}) for k in range(7)] if (self.sfx and self.lit_t > 0.1) else []

    def _coin(self, c, res, x, y, r, a, u):
        base = _mix((150, 152, 150), (224, 178, 84), u)
        c.drawCircle(x + r * 0.10, y + r * 0.16, r, paint(SH, 0.35 * a, blur=r * 0.2))
        c.drawCircle(x, y, r, _vgrad(x - r, y - r, x + r, y + r, [_mix(base, (255, 255, 255), 0.35), base, _mix(base, (0, 0, 0), 0.25)], None, a))
        c.drawCircle(x, y, r * 0.84, paint(_mix(base, (0, 0, 0), 0.30), a, stroke=r * 0.06))
        draw_text(c, res, "₹", x, y + r * 0.36, r * 1.0, "stencil", _mix(base, (0, 0, 0), 0.45), a, 0.0, "center")

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        l, tp, r, b = self.span()
        T = skia.Rect.MakeLTRB(l, tp, r, b)
        drop(c, T, 0.32 * a, 36, 18)
        c.drawRRect(skia.RRect.MakeRectXY(T, 30, 30), paint((70, 76, 82), a))
        c.drawRRect(skia.RRect.MakeRectXY(T, 30, 30), paint(STEEL_DK, a, stroke=12))
        c.drawRRect(skia.RRect.MakeRectXY(T.makeInset(16, 16), 22, 22), paint(STEEL_LT, 0.3 * a, stroke=4))
        for i in range(self.n):
            q, rr = i % self.cols, i // self.cols
            x, y = self.x0 + q * self.p, self.y0 + rr * self.p
            u = ramp(t, self.lit_t + self.dur * i / max(1, self.n_lit - 1), 0.2) if i < self.n_lit else 0.0
            c.drawCircle(x, y, self.p * 0.44, paint((44, 48, 52), a))
            self._coin(c, res, x, y, self.p * 0.38 * (1 + 0.12 * math.sin(math.pi * u)), a, u)


class Container(Item):
    """A steel shipping container seen from above (corrugated roof, door end, corner castings) riding in along frm -> (x,
    y) from t_in over dur (z 97 while it rides); rows [(text, size, font, lit_t, rgb)] stencilled on the roof."""
    z = 97

    def __init__(self, x, y, w, h, t_in, rows=(), frm=None, dur=0.9, body=(168, 176, 180), text_dy=0.0, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rows, self.frm, self.dur, self.body = x, y, w, h, list(rows), frm, dur, body
        self.tdy = text_dy

    def bounds(self, res):
        xs = [self.x] + ([self.frm[0]] if self.frm else [])
        ys = [self.y] + ([self.frm[1]] if self.frm else [])
        return skia.Rect.MakeLTRB(min(xs) - self.w, min(ys) - self.h, max(xs) + self.w, max(ys) + self.h)

    def cues(self):
        out = [("slide", self.t_in, 0.45, {})] if (self.sfx and self.frm is not None and self.t_in > 0.1) else []
        out += [("pop", r[3], 0.25, {}) for r in self.rows if self.sfx and r[3] is not None and r[3] > 0.1]
        return out

    def texts_for_check(self, res, t=None):
        if t is not None and t < self.t_in + self.dur:
            return []
        return [(r[0], r[1], r[2], (self.x, yb)) for r, yb in zip(self.rows, _rows_ys(self.rows, self.y + self.tdy))
                if t is None or r[3] is None or t >= r[3]]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in - 0.05, 0.15)
        if a <= 0:
            return
        x, y = _slide(t, self.t_in, self.dur, self.frm, (self.x, self.y))
        c.save(); c.translate(x - self.x, y - self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.38 * a, 50, 26)
        c.drawRect(R, paint(self.body, a))
        n = int(self.w / 46)
        for k in range(n):                                             # corrugations across the roof
            xx = R.left() + 30 + (self.w - 60) * k / max(1, n - 1)
            c.drawLine(xx, R.top() + 20, xx, R.bottom() - 20, paint(_mix(self.body, (0, 0, 0), 0.28), 0.8 * a, stroke=8))
            c.drawLine(xx + 12, R.top() + 20, xx + 12, R.bottom() - 20, paint(_mix(self.body, (255, 255, 255), 0.25), 0.6 * a, stroke=5))
        c.drawRect(R, _vgrad(0, R.top(), 0, R.bottom(), [(255, 255, 255, 0.14), (0, 0, 0, 0.0), (0, 0, 0, 0.18)], None, a))
        D = skia.Rect.MakeLTRB(R.right() - 70, R.top(), R.right(), R.bottom())       # door end
        c.drawRect(D, paint(_mix(self.body, (0, 0, 0), 0.3), a))
        for (cx_, cy_) in ((R.left(), R.top()), (R.right(), R.top()), (R.left(), R.bottom()), (R.right(), R.bottom())):
            c.drawRect(skia.Rect.MakeXYWH(cx_ - 34, cy_ - 34, 68, 68), paint(STEEL_DK, a))
        c.drawRect(R, paint(STEEL_DK, a, stroke=10))
        for r, yb in zip(self.rows, _rows_ys(self.rows, self.y + self.tdy)):
            txt, size, font, lt, rgb = r
            v = ramp(t, lt, 0.25) if lt is not None else 1.0
            if v > 0:
                tw = kit.text_width(res, txt, size, font, 0.05)
                c.drawRect(skia.Rect.MakeXYWH(self.x - tw / 2 - 30, yb - size * 0.95, tw + 60, size * 1.2),
                           paint((236, 232, 222), 0.82 * a * v))
                draw_text(c, res, txt, self.x, yb, size, font, rgb, a * v, 0.05, "center")
        c.restore()


class PinField(Item):
    """An ILLUSTRATION, not a map: a few large pale circles (big cities) and small service pins (dark teardrops with a white
    spanner) that pop up in the gaps between them, one after another from t_pins over dur."""
    z = 36

    def __init__(self, cities, pins, t_in, t_pins, dur=1.4, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.cities, self.pins, self.t_pins, self.dur = list(cities), list(pins), t_pins, dur

    def bounds(self, res):
        xs = [c_[0] for c_ in self.cities] + [p[0] for p in self.pins]
        ys = [c_[1] for c_ in self.cities] + [p[1] for p in self.pins]
        return skia.Rect.MakeLTRB(min(xs) - 500, min(ys) - 500, max(xs) + 500, max(ys) + 500)

    def cues(self):
        return [("tick", self.t_pins + self.dur * k / 5, 0.15, {}) for k in range(6)] if (self.sfx and self.t_pins > 0.1) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        for (x, y, r) in self.cities:
            c.drawCircle(x, y, r, paint((236, 232, 220), 0.85 * a))
            c.drawCircle(x, y, r, paint(FINK, 0.55 * a, stroke=10))
            c.drawCircle(x, y, r * 0.22, paint(FINK, 0.7 * a))
        n = len(self.pins)
        for k, (x, y) in enumerate(self.pins):
            u = ramp(t, self.t_pins + self.dur * k / max(1, n - 1), 0.25)
            if u <= 0:
                continue
            s = 0.4 + 0.6 * ease_out_back(u)
            R = 46 * s
            c.save(); c.translate(x, y)
            p = skia.Path(); p.moveTo(0, R * 1.9); p.lineTo(-R * 0.8, R * 0.55); p.lineTo(R * 0.8, R * 0.55); p.close()
            c.drawCircle(R * 0.25, R * 0.35, R, paint(SH, 0.3 * a * u, blur=8))
            c.drawPath(p, paint(FINK, a * u))
            c.drawCircle(0, 0, R, paint(FINK, a * u))
            w_ = paint((246, 244, 236), a * u, stroke=R * 0.22); w_.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawLine(-R * 0.42, R * 0.42, R * 0.30, -R * 0.30, w_)
            c.drawCircle(R * 0.36, -R * 0.36, R * 0.28, paint((246, 244, 236), a * u, stroke=R * 0.16))
            c.restore()


class ShareGauge(Item):
    """A VERTICAL 0-100 % gauge painted on the floor (a steel rule, ticks every 10 %, 0 / 50 / 100 labelled) at x from
    y_bot (0 %) to y_top (100 %). dots [(pct, t, rows)] pop on at t, each a firebrick puck with its own label rows
    [(text, size, font, rgb)] to the right; the dots are NEVER joined (different years / measures)."""
    z = 38

    def __init__(self, x, y_top, y_bot, t_in, dots=(), label_dx=110.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y0, self.y1, self.dots, self.ldx = x, y_top, y_bot, list(dots), label_dx

    def y_of(self, pct):
        return self.y1 + (self.y0 - self.y1) * pct / 100.0

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 500, self.y0 - 300, self.x + 1800, self.y1 + 300)

    def cues(self):
        return [("pop", d[1], 0.3, {}) for d in self.dots if self.sfx and d[1] > 0.1]

    def _label_ys(self, pct, rows):
        yc = self.y_of(pct)
        return _rows_ys(rows, yc)

    def texts_for_check(self, res, t=None):
        out = [("0%", 80, "condb", (self.x - 120, self.y1 + 28)), ("50%", 80, "condb", (self.x - 120, self.y_of(50) + 28)),
               ("100%", 80, "condb", (self.x - 140, self.y0 + 28))]
        for (pct, dt, rows) in self.dots:
            if t is None or t >= dt:
                for r, yb in zip(rows, self._label_ys(pct, rows)):
                    w = kit.text_width(res, r[0], r[1], r[2], 0.03)
                    out.append((r[0], r[1], r[2], (self.x + self.ldx + w / 2, yb)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        x = self.x
        S = skia.Rect.MakeLTRB(x - 30, self.y0 - 30, x + 30, self.y1 + 30)
        drop(c, S, 0.3 * a, 30, 14)
        c.drawRRect(skia.RRect.MakeRectXY(S, 18, 18), _vgrad(S.left(), 0, S.right(), 0, [STEEL_LT, STEEL, STEEL_DK], None, a))
        for k in range(11):
            yy = self.y_of(k * 10)
            big = k in (0, 5, 10)
            c.drawLine(x - 30 - (70 if big else 40), yy, x - 30, yy, paint(FINK, 0.8 * a, stroke=10 if big else 6))
        draw_text(c, res, "0%", x - 120, self.y1 + 28, 80, "condb", FMUTE, a, 0.02, "right")
        draw_text(c, res, "50%", x - 120, self.y_of(50) + 28, 80, "condb", FMUTE, a, 0.02, "right")
        draw_text(c, res, "100%", x - 120, self.y0 + 28, 80, "condb", FMUTE, a, 0.02, "right")
        for (pct, dt, rows) in self.dots:
            u = ramp(t, dt, 0.25)
            if u <= 0:
                continue
            yy = self.y_of(pct)
            s = 0.6 + 0.4 * ease_out_back(u)
            c.drawCircle(x + 10, yy + 14, 52 * s, paint(SH, 0.35 * a * u, blur=10))
            c.drawCircle(x, yy, 52 * s, paint(FIRE_LT, a * u))
            c.drawCircle(x, yy, 52 * s, paint(FIRE_DK, a * u, stroke=8))
            c.drawLine(x + 60, yy, x + self.ldx - 20, yy, paint(FINK, 0.6 * a * u, stroke=6))
            for r, yb in zip(rows, self._label_ys(pct, rows)):
                draw_text(c, res, r[0], x + self.ldx, yb, r[1], r[2], r[3], a * u, 0.03, "left")


class StepRack(ShareRack):
    """ShareRack (1F's rack, same drawing and scale) whose figure STEPS: keys [(t, pct, year)]; from each key's t the slider
    slides to its pct (a picture, 0.45 s) while its label shows the NEW figure and its year at once (never a value in
    between; the year changes with the figure). q_from: '?%' sits at 0 % until the first key. marks [(pct, text, t, row)]
    as ShareRack (years under the bar); control = (t, text): the 50 % line turns firebrick, labelled; ghost = (pct, t_in,
    t_out, text): a dashed block (a plan) until t_out. fig_fmt formats a pct. year_size: the year beside the figure."""

    ROW_DY = {1: 175.0, 2: 290.0, 3: 405.0, -1: -150.0, -2: -380.0}

    def __init__(self, x0, x1, y, t_in, keys=(), q_from=None, control=None, ghost4=None, year_size=104, slide=0.45, **k):
        k.setdefault("fig_fmt", lambda p: f"{p:g}%")
        super().__init__(x0, x1, y, t_in, keys=[(kk[0], kk[1]) for kk in keys], **k)
        self.steps = list(keys)
        self.q_from, self.control, self.ghost4, self.ys, self.sl = q_from, control, ghost4, year_size, slide

    def _step(self, t):
        cur = None
        for st in self.steps:
            if t >= st[0]:
                cur = st
        return cur

    def _pos(self, t):
        """the slider's pct: eased from the previous step to the current one over `slide` s from the step's t"""
        prev, cur = None, None
        for st in self.steps:
            if t >= st[0]:
                prev, cur = cur, st
        if cur is None:
            return None
        if prev is None:
            return cur[1]
        u = ease_in_out(ramp(t, cur[0], self.sl))
        return prev[1] + (cur[1] - prev[1]) * u

    def cues(self):
        out = [("slide", s[0], 0.35, {}) for s in self.steps if self.sfx and s[0] > 0.1]
        if self.control and self.sfx:
            out.append(("pencil", self.control[0], 0.35, {}))
        return out

    def _label_xy(self, res, t):
        st = self._step(t)
        p = self._pos(t)
        fig = self.fig_fmt(st[1])
        wf = kit.text_width(res, fig, self.fs, "fig", 0.01)
        wy = kit.text_width(res, st[2], self.ys, "stencil", 0.05) if st[2] else 0
        tot = wf + (40 + wy if wy else 0)
        xl = self.x_of(p) - wf / 2                                     # the figure centred over the slider, the year to its right
        xl = min(xl, self.x1 + 80 - tot) if tot > wf else xl
        return st, fig, wf, xl

    def texts_for_check(self, res, t=None):
        out = []
        tt = t if t is not None else 1e9
        for (pct, text, mt, row) in self.marks:
            if tt >= mt:
                out.append((text, self.ls, "condb", (self.x_of(pct), self.y + self.ROW_DY[row])))
        if self.ghost4 is not None and self.ghost4[3]:
            gp, g0, g1, gtext = self.ghost4
            if g0 <= tt < (g1 if g1 is not None else 1e9):
                out.append((gtext, self.ls, "condb", (self.x_of(gp), self.y + self.ROW_DY[-2])))
        if self.control is not None and tt >= self.control[0]:
            out.append((self.control[1], 84, "condb", (self.x_of(50), self.y - 560)))
        if self._step(tt) is not None:
            st, fig, wf, xl = self._label_xy(res, tt)
            out.append((fig, self.fs, "fig", (xl + wf / 2, self.y + self.ROW_DY[-1])))
            if st[2]:
                wy = kit.text_width(res, st[2], self.ys, "stencil", 0.05)
                out.append((st[2], self.ys, "stencil", (xl + wf + 40 + wy / 2, self.y + self.ROW_DY[-1])))
        elif self.q_from is not None and tt >= self.q_from:
            out.append(("?%", self.fs, "fig", (self.x_of(0) + 20, self.y + self.ROW_DY[-1])))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        x0, x1, y = self.x0, self.x1, self.y
        S = skia.Rect.MakeLTRB(x0 - 40, y - 48, x1 + 40, y + 48)
        drop(c, S, 0.32 * a, 40, 20)
        c.drawRRect(skia.RRect.MakeRectXY(S, 22, 22), _vgrad(0, S.top(), 0, S.bottom(), [STEEL_LT, STEEL, STEEL_DK], None, a))
        for k in range(11):
            xx = self.x_of(k * 10)
            big = k in (0, 5, 10)
            c.drawLine(xx, y + 48, xx, y + 48 + (80 if big else 44), paint(FINK, 0.8 * a, stroke=10 if big else 6))
        draw_text(c, res, "0%", x0 - 80, y + 30, 84, "condb", FMUTE, a, 0.02, "right")
        draw_text(c, res, "100%", x1 + 80, y + 30, 84, "condb", FMUTE, a, 0.02, "left")
        x50 = self.x_of(50)
        cu = ramp(t, self.control[0], 0.4) if self.control is not None else 0.0
        c.save()
        if self._step(t) is not None:                                  # the line stops short of the figure label
            st_, fig_, wf_, xl_ = self._label_xy(res, t)
            wy_ = kit.text_width(res, st_[2], self.ys, "stencil", 0.05) if st_[2] else 0
            yb_ = y + self.ROW_DY[-1]
            c.clipRect(skia.Rect.MakeLTRB(xl_ - 30, yb_ - self.fs * 0.82 - 16, xl_ + wf_ + (40 + wy_ if wy_ else 0) + 30, yb_ + 24),
                       skia.ClipOp.kDifference, True)
        p50 = paint(FINK, 0.55 * a * (1 - cu), stroke=8); p50.setPathEffect(skia.DashPathEffect.Make([40, 26], 0))
        c.drawLine(x50, y - 440, x50, y + 130, p50)
        if cu > 0:
            c.drawLine(x50, y + 130, x50, y + 130 - (570 + 0) * ease_out_cubic(cu), paint(FIRE, a, stroke=14))
        c.restore()
        if cu > 0:
            draw_text(c, res, self.control[1], x50, y - 560, 84, "condb", FIRE, a * cu, 0.03, "center")
        draw_text(c, res, "50%", x50, y - 470, 84, "condb", FMUTE, a * (1 - cu), 0.02, "center")
        for (pct, text, mt, row) in self.marks:
            u = ramp(t, mt, 0.3)
            if u <= 0:
                continue
            xx = self.x_of(pct)
            yb = y + self.ROW_DY[row]
            c.drawLine(xx, y + 48, xx, yb - self.ls * 0.8, paint(FINK, 0.7 * a * u, stroke=6))
            draw_text(c, res, text, xx, yb, self.ls, "condb", INK, a * u, 0.03, "center")
        if self.ghost4 is not None:
            gp, g0, g1, gtext = self.ghost4
            u = ramp(t, g0, 0.3) * (1 - (ramp(t, g1, 0.3) if g1 is not None else 0.0))
            if u > 0:
                xx = self.x_of(gp)
                G = skia.Rect.MakeLTRB(xx - 60, y - 110, xx + 60, y + 110)
                p = paint(FIRE, 0.85 * a * u, stroke=10); p.setPathEffect(skia.DashPathEffect.Make([26, 18], 0))
                c.drawRect(G, p)
                if gtext:
                    draw_text(c, res, gtext, xx, y + self.ROW_DY[-2], self.ls, "condb", FIRE_DK, a * u, 0.03, "center")
        st = self._step(t)
        if st is None:
            if self.q_from is not None and t >= self.q_from:
                q = 0.75 + 0.25 * math.sin((t - self.q_from) * 5.0)
                draw_text(c, res, "?%", self.x_of(0) + 20, y + self.ROW_DY[-1], self.fs, "fig", GHOST, a * q, 0.01, "center")
            return
        u = ramp(t, self.steps[0][0], 0.25)
        p = self._pos(t)
        xx = self.x_of(p)
        c.drawRect(skia.Rect.MakeLTRB(x0, y - 22, xx, y + 22), paint(FIRE, 0.75 * a * u))
        Bk = skia.Rect.MakeLTRB(xx - 60, y - 110, xx + 60, y + 110)
        drop(c, Bk, 0.35 * a * u, 30, 14)
        c.drawRRect(skia.RRect.MakeRectXY(Bk, 16, 16), paint(FIRE_LT, a * u))
        c.drawRRect(skia.RRect.MakeRectXY(Bk, 16, 16), paint(FIRE_DK, a * u, stroke=8))
        st, fig, wf, xl = self._label_xy(res, t)
        k_ = ramp(t, st[0], 0.12)                                     # the new figure + year pop in together
        draw_text(c, res, fig, xl, y + self.ROW_DY[-1], self.fs, "fig", FIRE, a * u * (0.4 + 0.6 * k_), 0.01, "left")
        if st[2]:
            draw_text(c, res, st[2], xl + wf + 40, y + self.ROW_DY[-1], self.ys, "stencil", FINK, a * u * (0.4 + 0.6 * k_), 0.05, "left")


class Envelope(Item):
    """A sealed manila envelope seen from above (flap lines, a firebrick wax seal): rows [(text, size, font, lit_t, rgb)]
    written on its face (hidden until lit_t; None = from t_in). (x, y) = centre."""
    z = 40

    def __init__(self, x, y, w, h, t_in, rows=(), rot=-2.0, text_dy=60.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rows, self.rot, self.tdy = x, y, w, h, list(rows), rot, text_dy

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def cues(self):
        return [("pop", r[3], 0.25, {}) for r in self.rows if self.sfx and r[3] is not None and r[3] > 0.1]

    def texts_for_check(self, res, t=None):
        out = []
        for r, yb in zip(self.rows, _rows_ys(self.rows, self.y + self.tdy)):
            if t is None or r[3] is None or t >= r[3]:
                out.append((r[0], r[1], r[2], (self.x, yb)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.32 * a, 36, 18)
        c.drawRect(R, paint((222, 196, 144), a))
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 250, 230, 0.15), (60, 40, 20, 0.10)], None, a))
        p = skia.Path()                                                # the flap (a V from the top edge)
        p.moveTo(R.left(), R.top()); p.lineTo(self.x, R.top() + self.h * 0.36); p.lineTo(R.right(), R.top())
        c.drawPath(p, paint((150, 120, 76), 0.8 * a, stroke=6))
        c.drawRect(R, paint((150, 120, 76), a, stroke=6))
        sx, sy = self.x, R.top() + self.h * 0.36
        c.drawCircle(sx + 8, sy + 12, 62, paint(SH, 0.35 * a, blur=8))
        c.drawCircle(sx, sy, 62, paint(FIRE, a))
        c.drawCircle(sx, sy, 44, paint(FIRE_DK, a, stroke=6))
        for r, yb in zip(self.rows, _rows_ys(self.rows, self.y + self.tdy)):
            txt, size, font, lt, rgb = r
            v = ramp(t, lt, 0.25) if lt is not None else 1.0
            if v > 0:
                draw_text(c, res, txt, self.x, yb, size, font, rgb, a * v, 0.05, "center")
        c.restore()


class Certificate(Item):
    """A share certificate drawn in code (a RECREATION: only words from the sources): cream paper, a double border with a
    fine wave pattern (generic, no emblem), rows [(text, size, font, lit_t, rgb)] centred (hidden until lit_t), a footer
    note (condb, FIRE_DK) inside the bottom border. (x, y) = centre."""
    z = 40

    def __init__(self, x, y, w, h, t_in, rows=(), footer="", rot=-1.0, text_dy=-40.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rows, self.footer, self.rot = x, y, w, h, list(rows), footer, rot
        self.tdy = text_dy

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def cues(self):
        return [("pop", r[3], 0.25, {}) for r in self.rows if self.sfx and r[3] is not None and r[3] > 0.1]

    def _ys(self):
        return _rows_ys(self.rows, self.y + (self.tdy if self.footer else 0))

    def texts_for_check(self, res, t=None):
        out = [(r[0], r[1], r[2], (self.x, yb)) for r, yb in zip(self.rows, self._ys())
               if t is None or r[3] is None or t >= r[3]]
        if self.footer:
            out.append((self.footer, 76, "condb", (self.x, self.y + self.h / 2 - 70)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.32 * a, 36, 18)
        c.drawRect(R, paint((246, 240, 222), a))
        B1, B2 = R.makeInset(34, 34), R.makeInset(70, 70)
        ink = (96, 108, 100)
        c.drawRect(B1, paint(ink, 0.8 * a, stroke=8))
        c.drawRect(B2, paint(ink, 0.6 * a, stroke=4))
        for side in range(4):                                          # a fine wave band between the borders
            path = skia.Path()
            if side in (0, 1):
                yy = B1.top() + 18 if side == 0 else B1.bottom() - 18
                path.moveTo(B1.left() + 10, yy)
                xx = B1.left() + 10
                while xx < B1.right() - 10:
                    path.quadTo(xx + 10, yy - 10, xx + 20, yy); path.quadTo(xx + 30, yy + 10, xx + 40, yy); xx += 40
            else:
                xx0 = B1.left() + 18 if side == 2 else B1.right() - 18
                path.moveTo(xx0, B1.top() + 10)
                yy = B1.top() + 10
                while yy < B1.bottom() - 10:
                    path.quadTo(xx0 - 10, yy + 10, xx0, yy + 20); path.quadTo(xx0 + 10, yy + 30, xx0, yy + 40); yy += 40
            c.drawPath(path, paint(ink, 0.45 * a, stroke=3))
        for r, yb in zip(self.rows, self._ys()):
            txt, size, font, lt, rgb = r
            v = ramp(t, lt, 0.25) if lt is not None else 1.0
            if v > 0:
                draw_text(c, res, txt, self.x, yb, size, font, rgb, a * v, 0.04, "center")
        if self.footer:
            draw_text(c, res, self.footer, self.x, R.bottom() - 70, 76, "condb", FIRE_DK, a, 0.08, "center")
        c.restore()


class Bundles(Item):
    """A steel tray of tied bundles of share papers, seen from above (NOT TO SCALE: the bundles are all one size). bundles
    [(label, leave_t, (dx, dy))]: each sits in its slot (a column) and slides by (dx, dy) from leave_t over 0.7 s, then
    fades. Labels (stencil, `size`) on the bundles. tray=(x, y) centre, slot pitch."""
    z = 42

    def __init__(self, x, y, t_in, bundles, pitch=330.0, bw=280.0, bh=380.0, size=84, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.bundles, self.p, self.bw, self.bh, self.size = x, y, list(bundles), pitch, bw, bh, size

    def slot(self, i):
        n = len(self.bundles)
        return self.x + (i - (n - 1) / 2) * self.p, self.y

    def bounds(self, res):
        n = len(self.bundles)
        dxs = [b[2][0] for b in self.bundles] + [0]
        dys = [b[2][1] for b in self.bundles] + [0]
        return skia.Rect.MakeLTRB(self.x - n * self.p / 2 - 300 + min(dxs), self.y - self.bh - 300 + min(dys),
                                  self.x + n * self.p / 2 + 300 + max(dxs), self.y + self.bh + 300 + max(dys))

    def cues(self):
        return [("slide", b[1], 0.4, {}) for b in self.bundles if self.sfx and b[1] is not None and b[1] > 0.1]

    def _pos(self, i, t):
        x, y = self.slot(i)
        lab, lt, (dx, dy) = self.bundles[i]
        u = ease_in_out(ramp(t, lt, 0.7)) if lt is not None else 0.0
        return x + dx * u, y + dy * u, u

    def texts_for_check(self, res, t=None):
        out = []
        for i, b in enumerate(self.bundles):
            x, y, u = self._pos(i, t if t is not None else 0.0)
            if u < 0.5 and b[0]:
                out.append((b[0], self.size, "stencil", (x, y + self.size * 0.35)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        n = len(self.bundles)
        T = skia.Rect.MakeXYWH(self.x - n * self.p / 2 - 10, self.y - self.bh / 2 - 50, n * self.p + 20, self.bh + 100)
        drop(c, T, 0.3 * a, 30, 16)
        c.drawRRect(skia.RRect.MakeRectXY(T, 20, 20), paint((70, 76, 82), a))
        c.drawRRect(skia.RRect.MakeRectXY(T, 20, 20), paint(STEEL_DK, a, stroke=10))
        for i in range(1, n):
            xx = T.left() + T.width() * i / n
            c.drawLine(xx, T.top() + 14, xx, T.bottom() - 14, paint(STEEL_LT, 0.5 * a, stroke=6))
        for i, b in enumerate(self.bundles):
            x, y, u = self._pos(i, t)
            ba = a * (1 - ramp(t, (b[1] or 1e9) + 0.55, 0.3))
            if ba <= 0:
                continue
            B = skia.Rect.MakeXYWH(x - self.bw / 2, y - self.bh / 2, self.bw, self.bh)
            c.drawRect(B.makeOffset(16, 24), paint(SH, 0.35 * ba, blur=10))
            for k in range(3):                                         # a stack of sheets
                c.drawRect(B.makeOffset(-6 * k, -6 * k), paint(_mix((246, 240, 222), (214, 206, 186), k / 2), ba))
                c.drawRect(B.makeOffset(-6 * k, -6 * k), paint((150, 140, 120), ba, stroke=3))
            B0 = B.makeOffset(-12, -12)
            c.drawLine(B0.centerX(), B0.top(), B0.centerX(), B0.bottom(), paint((150, 40, 34), ba, stroke=10))
            c.drawLine(B0.left(), B0.centerY(), B0.right(), B0.centerY(), paint((150, 40, 34), ba, stroke=10))
            if b[0] and u < 0.5:
                tw = kit.text_width(res, b[0], self.size, "stencil", 0.04)
                c.drawRect(skia.Rect.MakeXYWH(B0.centerX() - tw / 2 - 16, B0.centerY() - self.size * 0.65, tw + 32, self.size * 1.25),
                           paint((246, 240, 222), ba))
                draw_text(c, res, b[0], B0.centerX(), B0.centerY() + self.size * 0.35, self.size, "stencil", INK, ba, 0.04, "center")


class NamePlate(Item):
    """A brushed-steel plate bolted to the floor: two lines of painted stencil (old). At swap_t a paint roller wipes it grey
    (left to right) and the new lines are stencilled on behind it (FIRE first line). leave_t slides the whole plate off by
    leave_vec and fades it (a plate removed). (x, y) = centre."""
    z = 40

    def __init__(self, x, y, w, h, t_in, old, new=None, swap_t=None, size=120, leave_t=None, leave_vec=(0.0, 0.0),
                 new_rgbs=(FIRE, FINK), old_rgb=FINK, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.old, self.new, self.swap_t, self.size = x, y, w, h, list(old), list(new or []), swap_t, size
        self.leave_t, self.lv, self.new_rgbs, self.old_rgb = leave_t, leave_vec, new_rgbs, old_rgb

    def bounds(self, res):
        dx, dy = self.lv
        return skia.Rect.MakeLTRB(self.x - self.w + min(0, dx), self.y - self.h + min(0, dy), self.x + self.w + max(0, dx),
                                  self.y + self.h + max(0, dy))

    def cues(self):
        out = []
        if self.sfx and self.swap_t is not None:
            out.append(("slide", self.swap_t, 0.4, {}))
        if self.sfx and self.leave_t is not None:
            out.append(("slide", self.leave_t, 0.4, {}))
        return out

    def _ys(self, rows):
        return _rows_ys([(s, self.size) for s in rows], self.y)

    def texts_for_check(self, res, t=None):
        tt = t if t is not None else 0.0
        if self.leave_t is not None and tt >= self.leave_t:
            return []
        rows = self.new if (self.swap_t is not None and tt >= self.swap_t + 0.5) else self.old
        return [(s, self.size, "stencil", (self.x, yb)) for s, yb in zip(rows, self._ys(rows))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if self.leave_t is not None:
            a *= 1 - ramp(t, self.leave_t + 0.35, 0.35)
        if a <= 0:
            return
        lu = ease_in_out(ramp(t, self.leave_t, 0.7)) if self.leave_t is not None else 0.0
        c.save(); c.translate(self.lv[0] * lu, self.lv[1] * lu)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.32 * a, 30, 16)
        c.drawRRect(skia.RRect.MakeRectXY(R, 18, 18), _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(214, 216, 214), (170, 174, 176), (200, 202, 200)], None, a))
        for k in range(12):                                            # brushed lines
            yy = R.top() + R.height() * (k + 0.5) / 12
            c.drawLine(R.left() + 20, yy, R.right() - 20, yy, paint((255, 255, 255), 0.10 * a, stroke=3))
        c.drawRRect(skia.RRect.MakeRectXY(R, 18, 18), paint(STEEL_DK, a, stroke=8))
        for (bx, by) in ((R.left() + 40, R.top() + 40), (R.right() - 40, R.top() + 40), (R.left() + 40, R.bottom() - 40), (R.right() - 40, R.bottom() - 40)):
            c.drawCircle(bx, by, 16, paint(STEEL_DK, a)); c.drawCircle(bx - 4, by - 4, 5, paint((255, 255, 255), 0.5 * a))
        u = ramp(t, self.swap_t, 0.6) if self.swap_t is not None else 0.0
        xr = R.left() + R.width() * u                                  # the roller's position
        if u < 1:
            c.save(); c.clipRect(skia.Rect.MakeLTRB(xr, R.top(), R.right() + 10, R.bottom()))
            for s, yb in zip(self.old, self._ys(self.old)):
                draw_text(c, res, s, self.x, yb, self.size, "stencil", self.old_rgb, a, 0.05, "center")
            c.restore()
        if u > 0:
            c.save(); c.clipRect(skia.Rect.MakeLTRB(R.left() - 10, R.top(), xr, R.bottom()))
            c.drawRect(R.makeInset(14, 14), paint((150, 154, 156), 0.55 * a))
            nu = ramp(t, self.swap_t + 0.25, 0.4)
            for k, (s, yb) in enumerate(zip(self.new, self._ys(self.new))):
                rgb = self.new_rgbs[min(k, len(self.new_rgbs) - 1)]
                draw_text(c, res, s, self.x, yb, self.size, "stencil", rgb, a * nu, 0.05, "center")
            c.restore()
            if u < 1:                                                  # the paint roller
                c.drawRect(skia.Rect.MakeLTRB(xr - 30, R.top() - 20, xr + 30, R.bottom() + 20), paint((60, 62, 66), a))
                c.drawRect(skia.Rect.MakeLTRB(xr - 22, R.top() - 12, xr + 22, R.bottom() + 12), paint((150, 154, 156), a))
        c.restore()


# ===================================================================== stage 4 (chapter VI and the finale): new items
# Courier.repaint (the courier's new paint: the last 800), wind_down (the line slows to a stop), CityTiles, FlapBoard,
# ProfitBars, RunCost, CautionPanel, Glint, GlowBox, LineGlow. Nothing above this line changed: the two patches below keep
# every frame before their times exactly as it was (Courier.repaint = () and no wind_down: the old behaviour).

Courier.repaint = ()                                        # [(t, rgb)]: chapter VI sets it (the courier turns firebrick)
_courier_draw0 = Courier.draw


def _courier_draw(self, c, res, t):
    rp = getattr(Courier, "repaint", ())
    if not rp or t < min(t0 for t0, _ in rp) - 0.01:
        return _courier_draw0(self, c, res, t)
    a = self.fade(t)
    if a <= 0:
        return
    x, y, rot = self.pos(t)
    v = res.view
    if not (v.left() - 600 < x < v.right() + 600 and v.top() - 600 < y < v.bottom() + 600):
        return
    body = self.body
    for (t0, rgb) in rp:
        body = _mix(body, rgb, ramp(t, t0, 0.7))
    draw_car(c, x, y, self.L, rot, body, a)
    for (t0, rgb) in rp:                                     # a sheen sweeps over the new paint
        u = ramp(t, t0, 0.7)
        if 0 < u < 1:
            W = self.L * 0.47
            c.save(); c.translate(x, y); c.rotate(rot)
            R = skia.Rect.MakeLTRB(-self.L / 2, -W / 2, self.L / 2, W / 2)
            c.clipRRect(skia.RRect.MakeRectXY(R, self.L * 0.16, self.L * 0.17), skia.ClipOp.kIntersect, True)
            sx = -self.L * 0.7 + self.L * 1.4 * u
            p = skia.Path(); p.moveTo(sx - 30, -W); p.lineTo(sx + 30, -W); p.lineTo(sx - 30, W); p.lineTo(sx - 90, W); p.close()
            c.drawPath(p, paint((255, 255, 255), 0.5 * a * math.sin(math.pi * u)))
            c.restore()


Courier.draw = _courier_draw


def wind_down(board, t0, dur=1.6):
    """(stage 4) the line slows to a stop: from t0 the slats decelerate evenly and stand still from t0 + dur (board.stop_t
    is set to t0 + dur). Before t0 the slats run exactly as before."""
    v = board.speed
    board.stop_t = t0 + dur

    def _offset(t, _t0=t0, _d=dur, _v=v):
        if t is None:
            return 0.0
        if t <= _t0:
            return t * _v
        u = min(t - _t0, _d)
        return _t0 * _v + _v * (u - u * u / (2 * _d))
    board._offset = _offset
    return board


class CityTiles(Item):
    """(6A) n city tiles, an ILLUSTRATION (not a map): small blocks of rooftops seen from above with a street through them,
    each with a little generic car parked in the street; from leave_t the cars drive out of their tiles in a wave (down and
    away, fading) and each tile is ringed in thin firebrick paint. (x0, y0) = the top-left tile's centre; cols a row at
    pitch p; tile side s."""
    z = 34

    def __init__(self, x0, y0, n, t_in, leave_t=None, cols=5, p=300.0, s=250.0, dur=0.9, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.n, self.leave_t, self.cols, self.p, self.s, self.dur = x0, y0, n, leave_t, cols, p, s, dur

    def tile_xy(self, i):
        return self.x0 + (i % self.cols) * self.p, self.y0 + (i // self.cols) * self.p

    def span(self):
        xs = [self.tile_xy(i)[0] for i in range(self.n)]
        ys = [self.tile_xy(i)[1] for i in range(self.n)]
        h = self.s / 2
        return min(xs) - h, min(ys) - h, max(xs) + h, max(ys) + h

    def bounds(self, res):
        l, t, r, b = self.span()
        return skia.Rect.MakeLTRB(l - 200, t - 200, r + 200, b + 400)

    def cues(self):
        return [("tick", self.leave_t, 0.25, {"dur": self.dur})] if (self.sfx and self.leave_t is not None) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        s = self.s
        for i in range(self.n):
            x, y = self.tile_xy(i)
            R = skia.Rect.MakeXYWH(x - s / 2, y - s / 2, s, s)
            drop(c, R, 0.22 * a, 18, 12, rr=s * 0.08)
            c.drawRRect(skia.RRect.MakeRectXY(R, s * 0.08, s * 0.08), paint((206, 202, 192), a))
            c.drawLine(R.left() + 8, y + s * 0.10, R.right() - 8, y + s * 0.10, paint((150, 146, 138), a, stroke=s * 0.13))
            c.drawLine(x - s * 0.12, R.top() + 8, x - s * 0.12, R.bottom() - 8, paint((150, 146, 138), a, stroke=s * 0.10))
            for q in range(6):                                  # rooftops in the four blocks
                h0, h1 = _hash(i * 7.3 + q * 1.9), _hash(i * 3.1 + q * 5.7)
                bx = (R.left() + 18) if q % 2 == 0 else (x - s * 0.12 + s * 0.08)
                bw = (x - s * 0.12 - s * 0.06 - bx) if q % 2 == 0 else (R.right() - 18 - bx)
                by = (R.top() + 18 + (q // 2) * s * 0.11) if q < 4 else (y + s * 0.22)
                bh = s * (0.09 + 0.05 * h0) if q < 4 else s * 0.20
                if by + bh > y + s * 0.03 and q < 4:
                    continue
                g = (152 + int(30 * h1), 150 + int(26 * h1), 144 + int(22 * h1))
                rr = skia.Rect.MakeXYWH(bx, by, max(10.0, bw * (0.8 + 0.2 * h0)), bh)
                c.drawRect(rr.makeOffset(5, 8), paint(SH, 0.18 * a))
                c.drawRect(rr, paint(g, a))
            c.drawRRect(skia.RRect.MakeRectXY(R, s * 0.08, s * 0.08), paint(STEEL_DK, 0.5 * a, stroke=4))
            k = i / max(1, self.n - 1)
            u = ease_in_out(ramp(t, self.leave_t + k * 0.35, self.dur)) if self.leave_t is not None else 0.0
            if u < 1:                                           # the little car in the street, driving out
                draw_car(c, x + s * 0.22 - u * s * 0.9, y + s * 0.10, s * 0.34, 180.0, TOKEN, a * (1 - u), detail=False)
            if self.leave_t is not None and u > 0:
                c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(10, 10), s * 0.1, s * 0.1), paint(FIRE, a * u, stroke=10))


class FlapBoard(Item):
    """(6E) a split-flap board in a steel frame: one cell per character of `text`. Each cell shows '?' (a figure not yet
    said; spaces stay blank) until lit_t, then flips ONCE to its character (a wave left to right): no other character ever
    shows. (x, y) = centre; cells cw x ch; size = the character size (stencil)."""
    z = 40

    def __init__(self, x, y, text, t_in, lit_t, cw=150.0, ch=240.0, size=180.0, gap=12.0, t_out=None, z=None, sfx=True,
                 rgb=(236, 104, 84)):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.text, self.lit_t, self.cw, self.ch, self.size, self.gap, self.rgb = x, y, text, lit_t, cw, ch, size, gap, rgb

    def width(self):
        return len(self.text) * (self.cw + self.gap) - self.gap

    def bounds(self, res):
        w = self.width()
        return skia.Rect.MakeXYWH(self.x - w / 2 - 200, self.y - self.ch / 2 - 200, w + 400, self.ch + 400)

    def cues(self):
        return [("flap", self.lit_t, 0.3, {"dur": 0.035 * len(self.text) + 0.2})] if (self.sfx and self.lit_t is not None) else []

    def texts_for_check(self, res, t=None):
        tt = t if t is not None else 0.0
        if tt < self.lit_t + 0.5:
            return []
        return [(self.text, self.size, "stencil", (self.x, self.y + self.size * 0.40))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        w, h = self.width(), self.ch
        F = skia.Rect.MakeXYWH(self.x - w / 2 - 50, self.y - h / 2 - 50, w + 100, h + 100)
        drop(c, F, 0.35 * a, 40, 24, rr=24)
        c.drawRRect(skia.RRect.MakeRectXY(F, 24, 24), _vgrad(0, F.top(), 0, F.bottom(), [(96, 100, 104), (62, 66, 70)], None, a))
        c.drawRRect(skia.RRect.MakeRectXY(F.makeInset(16, 16), 14, 14), paint((24, 25, 27), a))
        for k, ch_ in enumerate(self.text):
            cx = self.x - w / 2 + k * (self.cw + self.gap) + self.cw / 2
            R = skia.Rect.MakeXYWH(cx - self.cw / 2, self.y - h / 2, self.cw, h)
            c.drawRRect(skia.RRect.MakeRectXY(R, 10, 10), paint((44, 46, 50), a))
            tk = self.lit_t + 0.035 * k
            u = ramp(t, tk, 0.16)
            old = "?" if ch_ != " " else ""
            new = ch_ if ch_ != " " else ""
            yb = self.y + self.size * 0.40
            if u <= 0:
                if old:
                    draw_text(c, res, old, cx, yb, self.size, "stencil", (120, 120, 118), a, 0.0, "center")
            elif u >= 1:
                if new:
                    draw_text(c, res, new, cx, yb, self.size, "stencil", self.rgb, a, 0.0, "center")
            else:                                               # the flap falls: old top half / new bottom half, then new
                top = skia.Rect.MakeLTRB(R.left(), R.top(), R.right(), self.y)
                bot = skia.Rect.MakeLTRB(R.left(), self.y, R.right(), R.bottom())
                c.save(); c.clipRect(top)
                if u < 0.5 and old:
                    draw_text(c, res, old, cx, yb, self.size, "stencil", (120, 120, 118), a, 0.0, "center")
                if u >= 0.5 and new:
                    draw_text(c, res, new, cx, yb, self.size, "stencil", self.rgb, a, 0.0, "center")
                c.restore()
                c.save(); c.clipRect(bot)
                if old and u < 1:
                    draw_text(c, res, old if u < 0.5 else (new or ""), cx, yb, self.size, "stencil",
                              (120, 120, 118) if u < 0.5 else self.rgb, a, 0.0, "center")
                c.restore()
                fh = abs(math.cos(math.pi * u)) * h / 2                # the moving flap
                fr = skia.Rect.MakeLTRB(R.left(), self.y - fh if u < 0.5 else self.y, R.right(), self.y if u < 0.5 else self.y + fh)
                c.drawRect(fr, paint((58, 60, 64), a))
            c.drawLine(R.left(), self.y, R.right(), self.y, paint((10, 10, 12), a, stroke=6))   # the hinge
            c.drawRRect(skia.RRect.MakeRectXY(R, 10, 10), paint((0, 0, 0), 0.5 * a, stroke=3))


class ProfitBars(Item):
    """(6D) two steel bars on ONE scale: the reference bar (full length L) from t_in, and a dashed outline of the same
    length under it with a solid bar that fills to `ratio` at fill_t (one value: a picture, no number on it); from cut_t the
    missing part is hatched firebrick. (x0, y0) = the first bar's left end, centre line; pitch between the bars."""
    z = 36

    def __init__(self, x0, y0, L, t_in, ratio, fill_t, cut_t=None, pitch=150.0, bh=90.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.L, self.ratio, self.fill_t, self.cut_t, self.pitch, self.bh = x0, y0, L, ratio, fill_t, cut_t, pitch, bh

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y0 - 300, self.L + 400, self.pitch + 600)

    def cues(self):
        out = [("slide", self.fill_t, 0.3, {})] if self.sfx else []
        if self.sfx and self.cut_t is not None:
            out.append(("pencil", self.cut_t, 0.3, {}))
        return out

    def _bar(self, c, R, a):
        drop(c, R, 0.30 * a, 20, 12, rr=10)
        c.drawRRect(skia.RRect.MakeRectXY(R, 10, 10), _vgrad(0, R.top(), 0, R.bottom(), [(196, 200, 202), (128, 134, 138), (170, 174, 176)], None, a))
        c.drawRRect(skia.RRect.MakeRectXY(R, 10, 10), paint(STEEL_DK, a, stroke=5))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        h = self.bh
        self._bar(c, skia.Rect.MakeXYWH(self.x0, self.y0 - h / 2, self.L, h), a)
        y1 = self.y0 + self.pitch
        R1 = skia.Rect.MakeXYWH(self.x0, y1 - h / 2, self.L, h)
        p = paint((120, 116, 108), 0.75 * a, stroke=6)
        p.setPathEffect(skia.DashPathEffect.Make([26.0, 18.0], 0))
        c.drawRRect(skia.RRect.MakeRectXY(R1, 10, 10), p)
        u = ease_out_cubic(ramp(t, self.fill_t, 0.5))
        if u > 0:
            self._bar(c, skia.Rect.MakeXYWH(self.x0, y1 - h / 2, max(20.0, self.L * self.ratio * u), h), a)
        if self.cut_t is not None:
            v = ramp(t, self.cut_t, 0.35)
            if v > 0:
                G = skia.Rect.MakeLTRB(self.x0 + self.L * self.ratio + 10, y1 - h / 2, self.x0 + self.L, y1 + h / 2)
                c.save(); c.clipRect(G)
                c.drawRect(G, paint(FIRE_LT, 0.18 * a * v))
                xx = G.left() - h
                while xx < G.right() + h:
                    c.drawLine(xx, G.bottom(), xx + h, G.top(), paint(FIRE, 0.75 * a * v, stroke=8))
                    xx += 34
                c.restore()
                c.drawLine(G.left(), y1 - h * 0.9, G.left(), y1 + h * 0.9, paint(FIRE, a * v, stroke=12))


class RunCost(Item):
    """(6F, lesson 4) a small steel tray seen from above holding the three costs of a car: a manila price tag (a ₹ sign),
    a fuel can and a spanner; pale until lit_t, then each brightens in turn (the price is one of three). (x, y) = centre."""
    z = 36

    def __init__(self, x, y, w, h, t_in, lit_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t = x, y, w, h, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        w, h = self.w, self.h
        T = skia.Rect.MakeXYWH(self.x - w / 2, self.y - h / 2, w, h)
        drop(c, T, 0.3 * a, 22, 14, rr=16)
        c.drawRRect(skia.RRect.MakeRectXY(T, 16, 16), paint((92, 98, 104), a))
        c.drawRRect(skia.RRect.MakeRectXY(T.makeInset(14, 14), 10, 10), paint((70, 76, 82), a))
        vs = [ramp(t, (self.lit_t or 0) + 0.25 * k, 0.3) if self.lit_t is not None else 1.0 for k in range(3)]
        pale = (196, 192, 184)
        # the price tag (left)
        cx = self.x - w * 0.32
        R = skia.Rect.MakeXYWH(cx - w * 0.12, self.y - h * 0.30, w * 0.24, h * 0.60)
        c.drawRect(R.makeOffset(6, 9), paint(SH, 0.25 * a))
        c.drawRect(R, paint(_mix(pale, CARD, vs[0]), a)); c.drawRect(R, paint(CARD_SH, a, stroke=4))
        c.drawCircle(cx, R.top() + h * 0.08, h * 0.035, paint((70, 76, 82), a))
        if res is not None:
            draw_text(c, res, "₹", cx, self.y + h * 0.16, h * 0.34, "stencil", _mix(GHOST, FIRE_DK, vs[0]), a, 0.0, "center")
        # the fuel can (middle)
        cx = self.x
        R = skia.Rect.MakeXYWH(cx - w * 0.11, self.y - h * 0.32, w * 0.22, h * 0.64)
        col = _mix(pale, (176, 64, 50), vs[1])
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOffset(6, 9), 14, 14), paint(SH, 0.25 * a))
        c.drawRRect(skia.RRect.MakeRectXY(R, 14, 14), paint(col, a))
        c.drawLine(R.left() + 18, R.top() + 18, R.right() - 18, R.bottom() - 18, paint((0, 0, 0), 0.18 * a, stroke=10))
        c.drawLine(R.right() - 18, R.top() + 18, R.left() + 18, R.bottom() - 18, paint((0, 0, 0), 0.18 * a, stroke=10))
        c.drawRect(skia.Rect.MakeXYWH(R.left() + w * 0.03, R.top() - h * 0.06, w * 0.06, h * 0.08), paint(_mix(pale, (60, 62, 66), vs[1]), a))
        # the spanner (right)
        cx = self.x + w * 0.32
        sp = paint(_mix(pale, STEEL_LT, vs[2]), a, stroke=h * 0.10)
        c.drawLine(cx - w * 0.08, self.y + h * 0.26, cx + w * 0.06, self.y - h * 0.20, sp)
        c.drawCircle(cx + w * 0.075, self.y - h * 0.24, h * 0.11, paint(_mix(pale, STEEL_LT, vs[2]), a))
        c.drawCircle(cx + w * 0.09, self.y - h * 0.29, h * 0.05, paint((70, 76, 82), a))
        c.drawCircle(cx - w * 0.085, self.y + h * 0.29, h * 0.09, paint(_mix(pale, STEEL_LT, vs[2]), a))
        c.drawCircle(cx - w * 0.085, self.y + h * 0.29, h * 0.035, paint((70, 76, 82), a))


class CautionPanel(Item):
    """(6F, the limits) a floor-painted caution panel: an ochre and dark hatched border round a pale centre, one stencilled
    line (a ghost until lit_t) and optional small rows under it [(text, size, font, rgb)] (hidden until lit_t).
    (x, y) = LEFT-centre; w x h."""
    z = 38

    def __init__(self, x, y, w, h, t_in, lit_t, text, size=96, rows=(), t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.text, self.size, self.rows = x, y, w, h, lit_t, text, size, list(rows)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 100, self.y - self.h, self.w + 200, self.h * 2)

    def cues(self):
        return [("stamp", self.lit_t, 0.3, {})] if (self.sfx and self.lit_t is not None) else []

    def _ys(self):
        tot = self.size * 0.80 + sum(s * 1.25 for _s, s, _f, _r in self.rows)
        y = self.y - tot / 2 + self.size * 0.80
        out = [y]
        for _s, s, _f, _r in self.rows:
            y += s * 1.25
            out.append(y)
        return out

    def texts_for_check(self, res, t=None):
        tt = t if t is not None else 0.0
        if tt < self.lit_t:
            return []
        ys = self._ys()
        out = [(self.text, self.size, "stencil", (self.x + 70 + kit.text_width(res, self.text, self.size, "stencil", 0.05) / 2, ys[0]))]
        for (s, sz, f, _r), yb in zip(self.rows, ys[1:]):
            out.append((s, sz, f, (self.x + 70 + kit.text_width(res, s, sz, f, 0.04) / 2, yb)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x, self.y - self.h / 2, self.w, self.h)
        c.save(); c.clipRect(R)
        c.drawRect(R, paint(OCHRE, 0.80 * a))
        xx = R.left() - self.h
        while xx < R.right() + self.h:
            c.drawLine(xx, R.bottom(), xx + self.h, R.top(), paint((52, 50, 46), 0.70 * a, stroke=14))
            xx += 56
        c.restore()
        I = R.makeInset(18, 18)
        c.drawRect(I, paint((214, 210, 200), a))
        c.drawRect(I, _vgrad(0, I.top(), 0, I.bottom(), [(255, 255, 255, 0.10), (0, 0, 0, 0.05)]))
        v = ramp(t, self.lit_t, 0.25)
        ys = self._ys()
        draw_text(c, res, self.text, self.x + 70, ys[0], self.size, "stencil", _mix(GHOST, FINK, v), a, 0.05, "left")
        if v > 0:
            for (s, sz, f, rgb), yb in zip(self.rows, ys[1:]):
                draw_text(c, res, s, self.x + 70, yb, sz, f, rgb, a * v, 0.04, "left")
        tw_ = kit.text_width(res, self.text, self.size, "stencil", 0.05) if res is not None else 0.0
        if v > 0 and self.x + 70 + tw_ + 150 < R.right():      # a firebrick tick at the right end (when there is room)
            u = ease_out_cubic(v)
            cx, cy = R.right() - 90, self.y
            p = paint(FIRE, a * u, stroke=14)
            c.drawLine(cx - 34, cy, cx - 8, cy + 26, p); c.drawLine(cx - 8, cy + 26, cx + 34, cy - 30, p)


class Glint(Item):
    """(the finale) a brief sparkle at a world point: a soft warm glow and a four-point star that swell and fade over dur.
    r = the star's arm length in world px. Glint(x, y, t_in, r, dur=1.1)  (L037's, recoloured)"""
    z = 96

    def __init__(self, x, y, t_in, r, dur=1.1, t_out=None, z=None, sfx=False, strength=1.0, rgb=(255, 224, 196)):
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
        c.drawCircle(self.x, self.y, r * 0.22, paint((255, 248, 236), 0.95 * e, blur=r * 0.10))
        p = paint((255, 242, 226), 0.9 * e, stroke=max(2.0, r * 0.07)); p.setStrokeCap(skia.Paint.kRound_Cap)
        for ang in (0, 90):
            ra = math.radians(ang + 20 * u)
            c.drawLine(self.x - math.cos(ra) * r, self.y - math.sin(ra) * r, self.x + math.cos(ra) * r, self.y + math.sin(ra) * r, p)


class GlowBox(Item):
    """(the finale) a soft glow laid over an area of the hall (1A's tray, 1A's yard): it swells in over 0.6 s from t_in,
    breathes gently, and fades from t_out. GlowBox(x0, y0, x1, y1, t_in, t_out=None, blur=300, rgb=FIRE_LT)  (L037's)"""
    z = 95

    def __init__(self, x0, y0, x1, y1, t_in, t_out=None, blur=300.0, strength=0.55, z=None, rgb=FIRE_LT, core=(255, 196, 170)):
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


class LineGlow(Item):
    """(the finale, "many hands") the whole line glows softly: a warm blurred stroke along every row's belt and every bend,
    swelling in over 1.2 s from t_in and breathing gently (z 95: over the type-faded stations, under the closing rows)."""
    z = 95

    def __init__(self, t_in, width=700.0, blur=520.0, strength=0.5, rgb=(255, 214, 160), t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.w, self.blur, self.k, self.rgb = width, blur, strength, rgb
        p = skia.Path()
        for ch in range(1, NROW + 1):
            yb = belt_y(ch)
            xa, xb = (X_BEND_L, X_BEND_R) if ch % 2 == 1 else (X_BEND_R, X_BEND_L)
            if ch == 1:
                p.moveTo(xa, yb)
            else:
                p.lineTo(xa, yb)
            p.lineTo(xb, yb)
            if ch < NROW:
                for k in range(1, 25):
                    bx, by, _ = bend_point(ch, k / 24)
                    p.lineTo(bx, by)
        self.path = p

    def bounds(self, res):
        return skia.Rect.MakeLTRB(X_BEND_L - BEND_R - 2000, -2000, X_BEND_R + BEND_R + 2000, belt_y(NROW) + 2000)

    def draw(self, c, res, t):
        a = self.fade(t) * ease_in_out(ramp(t, self.t_in, 1.2))
        if a <= 0:
            return
        a *= self.k * (0.9 + 0.1 * math.sin(2 * math.pi * (t - self.t_in) / 3.0))
        p = paint(self.rgb, 0.55 * a, stroke=self.w, blur=self.blur)
        c.drawPath(self.path, p)
        c.drawPath(self.path, paint((255, 240, 214), 0.35 * a, stroke=self.w * 0.25, blur=self.blur * 0.3))
