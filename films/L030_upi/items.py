"""L030_upi: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE EXCHANGE. A 1970s telephone-exchange switchboard seen face-on under one lamp: a long cabinet of oiled
TEAK on a dark distempered wall; its face is black BAKELITE filled with JACK FIELDS (rows of brass-ringed jacks, each
with a small opal LAMP CAP above it and an ivory designation strip under the row), with generic exchange hardware
between the stations (hanging patch cords with brass plugs, lever-key strips, an operator's rotary dial, a bell, a bank
of call meters, card holders, a fuse panel). The stations are POSITIONS: clean faces of satin black Bakelite in a
chrome rim (3800 x 1760; POSITION 1A ... 6F on a small ivory plate), one ROW of six per chapter (odd chapters left ->
right, even ones right -> left). Under every row runs THE TRUNK LINE: a chrome rail with a row of lamp caps, the route
through the whole film; behind the camera its lamps LIGHT GREEN one by one (ExchangeBoard.lit_s samples the camera
path; nothing to key by hand) and a bright lead lamp runs ahead while the camera glides. At the row ends: J signs
(ivory enamel: the chapter's numeral, title and sub in black; the numeral repainted green as the chapter starts:
LabelLit) and U signs (ivory enamel covered by a black Bakelite DROP SHUTTER engraved CALL: when the chapter ends the
shutter drops on its hinge and the payoff is left in black, the key line in green: DropMark).
THE LAMPS OF THE WHOLE BOARD follow the story: ExchangeBoard.glow(t) (set by scene.py) says how busy the exchange is;
the jack-field lamps flicker green in proportion (a blaze at frame 0, nearly dark "ten years ago", a trickle in 2016,
a blaze again by the curve). ONE accent: GREEN (a lit lamp = a payment that went through; the key figure of a line).
Ivory type on black Bakelite; black type on ivory. The unit: ONE LAMP = one unit, said on every panel (1B: 1 lakh;
1D: 10 crore; IV: 10 crore payments a month; V: ₹100 crore): lamps compared side by side share one pitch (one scale).

Written for L030 (stage 1):
    wall_tex / teak_tex / bakelite_tex / face_tex / ivory_tex / jack_tex   tileable textures (deterministic, built once
                  a process; tiled with drawImageRect, no shaders)
    draw_screw, draw_lamp, draw_jack, draw_plug, draw_cord, draw_key, draw_rotary, draw_bell, draw_meters,
    draw_cardholder, draw_fuses (the board's hardware, face-on, generic; no maker's name)
    ExchangeBoard the board: the wall, the teak cabinet, the Bakelite face with its jack fields (lamps flickering with
                  glow(t)), the hardware between the positions, THE TRUNK LINE (lamps lit green behind the camera, a lead
                  lamp running ahead), the POSITIONS, the SIGNS (J ivory; U ivory under a black drop shutter until
                  DropMark), the legend card. Far away it is drawn from a cached image, close up live.
                  base(c, res, rect, t) redraws the plain board inside a world rect (caption mask, veils). lit_s(t)
    BoardBand     the caption mask: the plain board over the bottom of the frame
    Veil          lets an old cluster sink back into its position (the plain board drawn over a world rect)
    Flash         a sign is struck: a soft flash, a green ring and a small shake (sound "stamp")
    DropMark      the chapter's payoff revealed on its U sign (the drop shutter falls): kicker, line, green line
    LabelLit      a J sign's numeral is repainted green (the next chapter starts)
    LampField     a grid of lamp caps (the unit: ONE LAMP = ...); lit(t) = how many are lit (a float: the last lamp lit
                  in part), lit in order 'rows' / 'cols' / 'random'; flicker=; texts_for_check
    LampRow       a short row of lamps for a small count (13.9 card machines, 6.7 card uses), same drawing as LampField
    CallMeter     an exchange call meter: a Bakelite box with white-on-black number drums; value(t) is a CLOCK (payments
                  at the average rate since frame 0), never a fact that rolls
    Dial24        a 24-hour exchange clock face: hour ticks, sectors [(h0, h1, rgb, t_in, dur)] sweeping on (NEFT's
                  banking hours, 6.4 hours of a UPI day)
    Strip         an ivory designation strip with a lamp at its left: laid out from t_in (lamp dark, type grey), lit at
                  lit_t (lamp green, type black)
    Cord          a patch cord drawn on between two points (a sagging braided cable, a brass plug at its end)
    Jack          a jack socket with its lamp cap and a small designation label (a bank or an app, generic)
    CardBlank     a GENERIC debit card (no name, number or logo): a satin plastic card, a brass chip, grey dot groups
    Bezel, Glint  a chrome frame with four screws round a photo; the glass over it
    Plate         a small designation plate laid out dim and lit at lit_t ('ivory' or 'green')
Added in stage 2 (chapters II-III):
    DirCard       2A: an exchange directory card (RECREATION) in a chrome holder: drops in, an address types on, part of it
                  turns green; header / corner mono lines; grey rows; the holder's lamp lights when seated
    LitPath       a call put through the switch: a green route along a polyline, drawn on with a pulse, then a pulse travels
    PhoneOutline  a GENERIC phone outline (RECREATION: no brand, no app), its screen lamp lights at lit_t
    PinPad        a GENERIC PIN pad (RECREATION): PIN dots filling green over a 3 x 4 key grid (keys=False: dots only)
    QRSticker     a GENERIC QR sticker (RECREATION / EXAMPLE: random modules crossed by an EXAMPLE band: not scannable)
    FaceOutline   a GENERIC face outline (no features, no real person) with green lock-on corner marks
    Breaker       a breaker on the fuse panel: the lever snaps from ON to OFF (spark, shake, sound 'stamp')
    QuoteCard     a typed quote card (RECREATION of published words) with a clip; lines highlighted pale green in turn
    DayTiles      a calendar strip of ivory day tiles with lamps that run left -> right; tiles turn green
    Strip(pre=)   (new optional argument) the text shown before lit_t
Added in stage 3 (chapters IV-V):
    CurveColumns  4A: lamp columns at x by DATE (slot = months since the first), w lamps wide, filled by a time front
                  front(t) with a lead lamp; unlit lamps dim (the shape is laid out); a chrome axis, January ticks, dots
    FieldRows     a very big lamp field (4C's 24,162 lamps), points cached by row; lit(t) in row order
    Loupe         a chrome magnifier over a field's corner: leader lines and the corner's lamps drawn big inside
    JackGrid      many small jacks with lamp caps (4C: 741 banks); lit(t) in row order
    LampTray      a chrome-rimmed tray of n lamps (5A / 5C: ONE LAMP = ₹100 CRORE); lit lamps may cross-fade to rgb2 at t2
    StatusPlate   a black plate under glass that drops in at t_in; lines built from a constant (5E: facts.FEE_STATUS_S)
    PlanCard      5E: a typed designation card (RECREATION) in a holder; rows type on at their own times; footer=
    Flicker       a faulty lamp that flickers irregularly (5F: the next crack)
Added in stage 4 (chapter VI, the finale):
    MarkTri       4A's axis key: the small ivory triangle under a month whose figure is AS REPORTED
    OutageStrip   6A: a DayTiles calendar strip whose day lamps run lit; faults=[(k, t)] put a day's lamp out and darken
                  its tile; dip(t) dims every running lamp (the board going dark on "disrupted")
    SliverLoupe   6B: a chrome magnifier over ONE lamp of a rail, drawn big, with an ivory wedge of `frac` of it (the ₹4 in
                  every ₹1 lakh: 0.4 % of a ₹1,000 lamp, to scale); ring_t rings the wedge
    LeverKey      6E: an exchange lever key face-on, thrown at throw_t (sound 'click'), its lamp and numeral turning green
    PhoneRow      6F: a row on a generic phone's screen (RECREATION): a label, grey placeholder strokes, lit green when checked
    NoMark        6F: a calm ivory ring-and-slash over a dimmed PIN pad (no PIN needed to receive)
    Glow          the finale: green outlines glowing round some rects seen from far away (pulse_t, t_down/rest)
    optional arguments (defaults unchanged): CurveColumns(mark_shape='tri', mark_dy=, axis_dash=, axis_hole=) (4A's axis),
                  PhoneOutline(lamp=False), StatusPlate(stack=True, size3=) (6C's long status on three rows);
    ExchangeBoard._field_lamps: far away (zoom under about 0.35: only the finale) a sampled lamp is drawn bigger with a soft
                  bloom, so the board visibly blazes or goes dark in the end screen
Copied from films/L029_debt_payoff/items.py (via L028 ... L025) and recoloured: Rule, Arrow, Bracket, LitTxt, Ring,
    Loop, Ping, Check; the texture, tiling and polyline helpers.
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

import kit

_TEXT_K = [1.0]                    # a factor on every item's own type while it draws (see type_out)


def draw_text(c, res, text, x, y, size, font="cond", rgb=(238, 230, 208), a=1.0, *args, **kw):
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

# ---------------------------------------------------------------- colours (an exchange hall under one lamp)
WALL = (38, 33, 30)                # the distempered wall round the switchboard (the end screen's right side)
TEAK = (118, 66, 34)               # the cabinet
TEAK_DK = (70, 36, 16)
TEAK_HI = (168, 104, 58)
BAKE = (17, 15, 14)                # the switchboard's black Bakelite face (the jack fields)
BAKE_HI = (52, 46, 42)
FACE = (31, 29, 27)                # a POSITION's satin Bakelite face (a shade lighter, no jacks)
FACE_HI = (58, 54, 50)
IVORY = (236, 226, 202)            # ivory designation strips, signs, plates
IVORY_DK = (196, 184, 156)
INK = (238, 230, 208)              # type on the dark faces (ivory)
MUTE = (160, 152, 136)             # notes, sources on the dark faces
DIMTXT = (92, 88, 80)              # LitTxt's unlit colour on the dark faces
GHOST = (72, 68, 62)               # unlit things (lamp caps off, skeletons)
PRINT = (24, 22, 20)               # type on ivory
PRINT_MUTE = (98, 90, 76)
LAMP = (74, 232, 142)              # THE accent: a lit lamp's green (fills, rings, arrows, key figures on dark faces)
LAMP_HI = (190, 255, 214)          # the hot centre of a lit lamp
LAMP_DK = (18, 96, 56)
LAMP_DEEP = (0, 112, 62)           # green as TYPE on ivory
LAMP_OFF = (64, 66, 58)            # an unlit opal lamp cap
CHROME = (186, 190, 194)
CHROME_DK = (96, 100, 106)
BRASS = (196, 158, 78)
BRASS_HI = (248, 224, 150)
BRASS_DK = (120, 88, 34)
CORD = (34, 30, 28)                # cloth-covered patch cords (black, brown)
CORD2 = (78, 52, 34)
RED_LAMP = (150, 44, 36)           # the fuse panel's alarm lamps (never lit: not an accent)

# ---------------------------------------------------------------- geometry (shared with scene.py)
ZONE_W, ZONE_H = 3800.0, 1760.0    # a position (content box 3600 x 1600)
CX, RY = 5400.0, 2700.0            # position pitch along a row, row pitch (chapter to chapter)
NCOL, NROW = 6, 6                  # six positions a row, six rows (chapters)
LABEL_W, LABEL_H = 3400, 1500      # a chapter sign (U payoff / J title)
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the two sign columns (J1 / U2 / J3 / U4 / J5 / U6 left; U1 / J2 / ... right)
SEAM_DY = 1230.0                   # the trunk line's centre below a row's centre (under the captions at the panel zoom)
CORNER_DX = 2300.0                 # the turning trunk line's x beyond the sign columns
CORNER_R = 520.0
RAIL_H = 150.0                     # the trunk line's chrome rail
LAMP_STEP = 150.0                  # its lamp caps
JX, JY = 120.0, 150.0              # the jack-field grid (a lamp cap over a jack in every cell)
_TEX = {}


def _rgba_img(arr):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()


def _periodic_noise(n, sigma, seed):
    """Smooth tileable noise (n x n), unit variance."""
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((n, n)))
    k = np.fft.fftfreq(n)
    kx, ky = np.meshgrid(k, k)
    f *= np.exp(-(kx ** 2 + ky ** 2) * (2 * math.pi * sigma) ** 2 / 2)
    out = np.real(np.fft.ifft2(f))
    return (out - out.mean()) / (out.std() + 1e-9)


def _aniso_noise(n, sx, sy, seed):
    """Tileable noise smooth over sx px along x and sy px along y: wood grain when sy >> sx (vertical boards)."""
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((n, n)))
    k = np.fft.fftfreq(n)
    kx, ky = np.meshgrid(k, k)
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


def _arr_img(base, v, n, m=None):
    m = m or n
    arr = np.clip(np.array(base, np.float32)[None, None, :] * v[..., None], 0, 255).astype(np.uint8)
    return _rgba_img(np.dstack([arr, np.full((m, n), 255, np.uint8)]))


# ====================================================================== path helpers (from L026 ... L029)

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
        for k in range(n + 1):
            u = k / n
            qx = (1 - u) ** 2 * ax + 2 * (1 - u) * u * x1 + u * u * bx
            qy = (1 - u) ** 2 * ay + 2 * (1 - u) * u * y1 + u * u * by
            out.append((qx, qy))
    out.append(corners[-1])
    return out


def _shadow(c, path, dx=30, dy=46, a=0.42, blur=30):
    c.save(); c.translate(dx, dy)
    c.drawPath(path, paint((0, 0, 0), a, blur=blur))
    c.restore()


# ====================================================================== textures

def wall_tex():
    """1024 px tile of the exchange hall's wall: dark warm distemper, matt and blotchy, a few brush marks."""
    if "wall" not in _TEX:
        n = 1024
        rng = np.random.default_rng(301)
        v = 1.0 + 0.07 * _periodic_noise(n, 50.0, 302) + 0.04 * _periodic_noise(n, 7.0, 303) + \
            0.03 * _aniso_noise(n, 2.0, 30.0, 304) + 0.04 * (rng.random((n, n)) - 0.5)
        _TEX["wall"] = _arr_img(WALL, v, n)
    return _TEX["wall"]


def teak_tex():
    """1024 px tile of oiled teak: vertical grain (long streaks), darker lines, a warm sheen."""
    if "teak" not in _TEX:
        n = 1024
        g1 = _aniso_noise(n, 1.4, 160.0, 311)
        g2 = _aniso_noise(n, 5.0, 60.0, 312)
        lines = np.abs(np.sin(np.linspace(0, 40 * math.pi, n)[None, :] + 2.2 * g2)) ** 18
        v = 1.0 + 0.10 * g1 + 0.06 * g2 - 0.18 * lines
        arr = np.array(TEAK, np.float32)[None, None, :] * v[..., None]
        arr[..., 0] *= 1.0 + 0.03 * g2
        _TEX["teak"] = _rgba_img(np.dstack([np.clip(arr, 0, 255).astype(np.uint8), np.full((n, n), 255, np.uint8)]))
    return _TEX["teak"]


def bakelite_tex(base=BAKE, key="bake", seed=321, mott_a=0.16):
    """1024 px tile of black Bakelite: near-black with a faint brown mottle (the wood-flour filler) and fine specks."""
    if key not in _TEX:
        n = 1024
        rng = np.random.default_rng(seed)
        mott = _periodic_noise(n, 26.0, seed + 1)
        fine = _periodic_noise(n, 1.5, seed + 2)
        specks = (rng.random((n, n)) < 0.0015).astype(np.float32)
        v = 1.0 + mott_a * mott + 0.5 * mott_a * fine + 0.8 * specks
        arr = np.array(base, np.float32)[None, None, :] * v[..., None]
        arr[..., 0] += 2.5 * (mott > 0.8)                    # warm (brown) flecks
        _TEX[key] = _rgba_img(np.dstack([np.clip(arr, 0, 255).astype(np.uint8), np.full((n, n), 255, np.uint8)]))
    return _TEX[key]


def face_tex():
    """the position's satin Bakelite face: a shade lighter, smoother"""
    return bakelite_tex(FACE, "face", 331, 0.05)


def ivory_tex():
    """512 px tile of ivory enamel / celluloid: smooth, a faint mottle."""
    if "ivory" not in _TEX:
        n = 512
        v = 1.0 + 0.012 * _periodic_noise(n, 30.0, 341) + 0.008 * _periodic_noise(n, 1.6, 342)
        _TEX["ivory"] = _arr_img(IVORY, v, n)
    return _TEX["ivory"]


def jack_tex():
    """A tile of the switchboard's jack field: 8 x 4 cells (JX x JY world px each) drawn at 2 px per world px over
    Bakelite: in every cell an opal lamp cap (unlit) over a brass-ringed jack, an ivory designation strip with grey
    marks under every row, a thin chrome divider every 4 rows... The tile is 960 x 600 world px."""
    if "jack" not in _TEX:
        s = 1.0                                           # image px per world px
        cols, rows = 8, 4
        W, H = int(JX * cols * s), int(JY * rows * s)
        surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(W, H, skia.ColorType.kRGBA_8888_ColorType,
                                                           skia.AlphaType.kPremul_AlphaType))
        with surf as c:
            c.clear(skia.Color(*BAKE, 255))
            c.drawImageRect(bakelite_tex(), skia.Rect.MakeWH(1024, 1024), skia.Rect.MakeWH(W, H), SAMPLING, skia.Paint())
            c.scale(s, s)
            for r in range(rows):
                y0 = r * JY
                # the ivory designation strip under the row (with grey writing marks)
                c.drawRect(skia.Rect.MakeXYWH(0, y0 + JY - 30, JX * cols, 20), paint(_shade(IVORY, 0.62), 1.0))
                for k in range(cols):
                    if _hash(r * 31 + k * 7 + 3) < 0.7:
                        w = 30 + 46 * _hash(r * 17 + k * 5)
                        c.drawRect(skia.Rect.MakeXYWH(k * JX + 22, y0 + JY - 24, w, 7), paint((70, 66, 58), 0.8))
                for k in range(cols):
                    x = k * JX + JX / 2
                    # the lamp cap: a domed opal button in a dark bezel
                    c.drawCircle(x, y0 + 38, 25, paint((6, 6, 6), 1.0))
                    g = skia.GradientShader.MakeRadial(skia.Point(x - 6, y0 + 32), 22,
                                                       [color((96, 100, 90)), color(LAMP_OFF), color((30, 32, 28))],
                                                       [0.0, 0.55, 1.0])
                    gp = skia.Paint(AntiAlias=True); gp.setShader(g)
                    c.drawCircle(x, y0 + 38, 19, gp)
                    # the jack: a brass ring round a black hole
                    c.drawCircle(x, y0 + 92, 21, paint(BRASS_DK, 1.0))
                    c.drawCircle(x, y0 + 92, 17, paint(BRASS, 1.0))
                    c.drawCircle(x - 3, y0 + 89, 12, paint(BRASS_HI, 0.5))
                    c.drawCircle(x, y0 + 92, 10, paint((4, 4, 4), 1.0))
        _TEX["jack"] = surf.makeImageSnapshot().withDefaultMipmaps()
    return _TEX["jack"]


# ====================================================================== the board's hardware (face-on, generic)

def _chrome_grad(x0, y0, x1, y1, base=CHROME, a=1.0):
    """a polished chrome sheen across the line (x0, y0) -> (x1, y1)"""
    g = skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                       [color(_shade(base, 0.55), a), color((250, 252, 255), a), color(base, a),
                                        color(_shade(base, 0.62), a), color(_shade(base, 0.9), a)],
                                       [0.0, 0.18, 0.45, 0.78, 1.0])
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    return p


def _brass_grad(x0, y0, x1, y1, base=BRASS, a=1.0):
    g = skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                       [color(_shade(base, 0.55), a), color(BRASS_HI, a), color(base, a),
                                        color(_shade(base, 0.78), a), color(_shade(base, 0.5), a)],
                                       [0.0, 0.22, 0.45, 0.8, 1.0])
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    return p


def draw_screw(c, x, y, r, a=1.0, rgb=CHROME, slot=True):
    """a domed slotted screw head"""
    c.drawCircle(x + r * 0.25, y + r * 0.35, r * 1.05, paint((0, 0, 0), 0.4 * a, blur=r * 0.4))
    g = skia.GradientShader.MakeRadial(skia.Point(x - r * 0.35, y - r * 0.35), r * 1.6,
                                       [color(_shade(rgb, 1.25), a), color(rgb, a), color(_shade(rgb, 0.5), a)],
                                       [0.0, 0.45, 1.0])
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    c.drawCircle(x, y, r, p)
    if slot:
        c.drawLine(x - r * 0.62, y + r * 0.2, x + r * 0.62, y - r * 0.2, paint(_shade(rgb, 0.35), a, stroke=max(2.0, r * 0.2)))


def draw_lamp(c, x, y, r, lit=0.0, a=1.0, glow=True, rgb=LAMP):
    """an opal lamp cap seen face-on: dark when off; lit = 0..1 glows green (a halo, a hot centre)"""
    c.drawCircle(x, y, r * 1.28, paint((6, 6, 6), a))
    if lit < 1.0:
        g = skia.GradientShader.MakeRadial(skia.Point(x - r * 0.3, y - r * 0.3), r * 1.1,
                                           [color((96, 100, 90), a), color(LAMP_OFF, a), color((28, 30, 26), a)],
                                           [0.0, 0.55, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawCircle(x, y, r, gp)
    if lit > 0.0:
        if glow:
            c.drawCircle(x, y, r * 2.6, paint(rgb, 0.22 * lit * a, blur=r * 1.3))
        g = skia.GradientShader.MakeRadial(skia.Point(x - r * 0.2, y - r * 0.2), r * 1.05,
                                           [color(LAMP_HI, lit * a), color(rgb, lit * a), color(_shade(rgb, 0.55), lit * a)],
                                           [0.0, 0.5, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawCircle(x, y, r, gp)


def draw_jack(c, x, y, r, a=1.0):
    """a jack socket: a brass ring round a black hole"""
    c.drawCircle(x, y, r * 1.2, paint(BRASS_DK, a))
    c.drawCircle(x, y, r, _brass_grad(x - r, y - r, x + r, y + r, BRASS, a))
    c.drawCircle(x, y, r * 0.55, paint((4, 4, 4), a))


def draw_plug(c, x, y, ang, s, a=1.0):
    """a patch-cord plug seen from the side, its tip at (x, y) pointing along ang (degrees): brass tip and sleeve, a
    black Bakelite handle"""
    c.save(); c.translate(x, y); c.rotate(ang)
    c.drawRoundRect(skia.Rect.MakeXYWH(-s * 0.15, -s * 0.09, s * 0.55, s * 0.18), s * 0.06, s * 0.06,
                    _brass_grad(0, -s * 0.09, 0, s * 0.09, BRASS, a))
    c.drawRoundRect(skia.Rect.MakeXYWH(s * 0.35, -s * 0.16, s * 0.9, s * 0.32), s * 0.1, s * 0.1,
                    paint((22, 20, 18), a))
    c.drawRoundRect(skia.Rect.MakeXYWH(s * 0.38, -s * 0.13, s * 0.84, s * 0.08), s * 0.04, s * 0.04,
                    paint((90, 84, 76), 0.6 * a))
    c.restore()


def cord_path(p0, p1, sag):
    """a sagging cable between two points (quadratic Bezier dropped by `sag`)"""
    (x0, y0), (x1, y1) = p0, p1
    p = skia.Path()
    p.moveTo(x0, y0)
    p.quadTo((x0 + x1) / 2, max(y0, y1) + sag, x1, y1)
    return p


def draw_cord(c, path, w, a=1.0, rgb=CORD):
    """a cloth-covered cord along a path: a dark body, a woven highlight (dashes) and a soft shadow"""
    c.save(); c.translate(w * 0.5, w * 0.9)
    c.drawPath(path, paint((0, 0, 0), 0.45 * a, stroke=w, blur=w * 0.6))
    c.restore()
    p = paint(rgb, a, stroke=w); p.setStrokeCap(skia.Paint.kRound_Cap)
    c.drawPath(path, p)
    q = paint(_shade(rgb, 2.4), 0.35 * a, stroke=w * 0.35); q.setStrokeCap(skia.Paint.kRound_Cap)
    q.setPathEffect(skia.DashPathEffect.Make([w * 0.5, w * 0.45], 0))
    c.save(); c.translate(0, -w * 0.18)
    c.drawPath(path, q)
    c.restore()


def draw_key(c, x, y, s, a=1.0, up=True):
    """a lever key on a key strip: a chrome lever with a black knob"""
    c.drawRoundRect(skia.Rect.MakeXYWH(x - s * 0.35, y - s * 0.2, s * 0.7, s * 0.4), s * 0.1, s * 0.1, paint((10, 10, 10), a))
    d = -1 if up else 1
    c.drawLine(x, y, x, y + d * s * 0.9, paint(CHROME, a, stroke=s * 0.14))
    c.drawCircle(x, y + d * s * 0.95, s * 0.22, paint((14, 13, 12), a))
    c.drawCircle(x - s * 0.06, y + d * s * 0.95 - s * 0.07, s * 0.08, paint((120, 114, 104), 0.6 * a))


def draw_rotary(c, res, x, y, r, a=1.0):
    """an operator's rotary dial: chrome finger plate with ten holes over an ivory number ring, a finger stop"""
    c.drawCircle(x + r * 0.08, y + r * 0.12, r * 1.05, paint((0, 0, 0), 0.45 * a, blur=r * 0.12))
    c.drawCircle(x, y, r, paint(IVORY_DK, a))
    c.drawCircle(x, y, r * 0.98, _chrome_grad(x - r, y - r, x + r, y + r, CHROME, a))
    for k in range(10):
        ang = math.radians(-60 - k * 28)
        hx, hy = x + math.cos(ang) * r * 0.72, y - math.sin(ang) * r * 0.72
        c.drawCircle(hx, hy, r * 0.15, paint(IVORY, a))
        if res is not None:
            draw_text(c, res, "1234567890"[k], hx, hy + r * 0.06, r * 0.16, "cond", PRINT, a, 0.0, "center")
        c.drawCircle(hx, hy, r * 0.15, paint(CHROME_DK, a, stroke=max(2.0, r * 0.02)))
    c.drawCircle(x, y, r * 0.34, paint(IVORY, a))
    c.drawCircle(x, y, r * 0.34, paint(CHROME_DK, a, stroke=max(2.0, r * 0.02)))
    c.drawLine(x + r * 0.55, y + r * 0.62, x + r * 0.9, y + r * 0.3, paint(CHROME_DK, a, stroke=r * 0.06))


def draw_bell(c, x, y, r, a=1.0):
    """an exchange bell: a chrome gong on a black base, the hammer beside it"""
    c.drawCircle(x + r * 0.1, y + r * 0.14, r, paint((0, 0, 0), 0.45 * a, blur=r * 0.15))
    c.drawCircle(x, y, r, _chrome_grad(x - r, y - r, x + r, y + r, CHROME, a))
    c.drawCircle(x, y, r * 0.72, paint(_shade(CHROME, 0.78), 0.6 * a, stroke=max(2.0, r * 0.03)))
    c.drawCircle(x, y, r * 0.16, paint(CHROME_DK, a))
    c.drawLine(x + r * 1.05, y + r * 0.6, x + r * 0.7, y + r * 0.15, paint((20, 20, 20), a, stroke=r * 0.08))
    c.drawCircle(x + r * 0.68, y + r * 0.12, r * 0.12, paint((20, 20, 20), a))


def draw_meters(c, res, x, y, w, h, a=1.0, seed=1):
    """a bank of call meters: small Bakelite boxes with white-on-black number windows in a chrome frame"""
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    c.drawRect(R.makeOffset(18, 26), paint((0, 0, 0), 0.45 * a, blur=18))
    c.drawRect(R, paint((12, 11, 10), a))
    c.drawRect(R, paint(CHROME_DK, a, stroke=10))
    nr, nc = 5, 2
    for r in range(nr):
        for k in range(nc):
            cx = R.left() + (k + 0.5) * w / nc
            cy = R.top() + (r + 0.5) * h / nr
            W_ = w / nc * 0.78
            H_ = h / nr * 0.46
            c.drawRect(skia.Rect.MakeXYWH(cx - W_ / 2, cy - H_ / 2, W_, H_), paint((4, 4, 4), a))
            if res is not None:
                digits = "".join(str(int(_hash(seed * 13 + r * 7 + k * 3 + j) * 10)) for j in range(5))
                draw_text(c, res, digits, cx, cy + H_ * 0.3, H_ * 0.8, "mono", (214, 210, 196), 0.85 * a, 0.0, "center")


def draw_cardholder(c, res, x, y, w, h, a=1.0, seed=1):
    """a chrome card holder with an ivory card of grey typed rows (illegible: body copy is grey rows)"""
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    c.drawRect(R.makeOffset(14, 20), paint((0, 0, 0), 0.4 * a, blur=14))
    c.drawRect(R, ivory_paint(a))
    rows = max(3, int(h / 70))
    for r in range(rows):
        ww = w * (0.5 + 0.38 * _hash(seed * 7 + r))
        c.drawRect(skia.Rect.MakeXYWH(R.left() + w * 0.08, R.top() + h * 0.14 + r * (h * 0.74 / rows), ww, h * 0.035),
                   paint((120, 112, 96), 0.7 * a))
    c.drawRect(R, _chrome_grad(R.left(), R.top(), R.left(), R.bottom(), CHROME, 0.0))
    c.drawRect(R.makeOutset(10, 10), paint(CHROME, a, stroke=18))


def ivory_paint(a=1.0):
    return paint(IVORY, a)


def draw_fuses(c, x, y, w, h, a=1.0):
    """a fuse and alarm panel: a row of fuse carriers and two small (unlit) alarm lamps"""
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    c.drawRoundRect(R.makeOffset(16, 22), 20, 20, paint((0, 0, 0), 0.45 * a, blur=16))
    c.drawRoundRect(R, 20, 20, paint((44, 46, 48), a))
    c.drawRoundRect(R, 20, 20, paint(CHROME_DK, a, stroke=8))
    n = 6
    for k in range(n):
        fx = R.left() + (k + 0.5) * w / n
        c.drawRoundRect(skia.Rect.MakeXYWH(fx - w / n * 0.25, R.top() + h * 0.14, w / n * 0.5, h * 0.5), 10, 10,
                        paint(IVORY_DK, a))
        c.drawRect(skia.Rect.MakeXYWH(fx - 6, R.top() + h * 0.2, 12, h * 0.38), paint((60, 56, 50), a))
    for k in range(2):
        lx = R.left() + w * (0.3 + 0.4 * k)
        c.drawCircle(lx, R.bottom() - h * 0.18, h * 0.08, paint((6, 6, 6), a))
        c.drawCircle(lx, R.bottom() - h * 0.18, h * 0.06, paint(RED_LAMP if k == 0 else (210, 200, 170), 0.55 * a))


FILLER_KINDS = ("cords", "keys", "rotary", "meters", "cards", "bell", "cords2", "fuses")


# ====================================================================== the board

class ExchangeBoard(Item):
    """THE EXCHANGE, the whole world: the distempered wall, the teak cabinet, the black Bakelite face with its JACK FIELDS
    (lamps flickering green with glow(t)), the hardware between the positions, THE TRUNK LINE (a chrome rail with a row
    of lamp caps, lit green behind the camera with a lead lamp running ahead), the POSITIONS (satin Bakelite faces in a
    chrome rim), the SIGNS (J: ivory enamel with the numeral / title / sub; U: ivory under a black drop shutter until
    DropMark) and the legend card.
    ExchangeBoard(zones=[(x, y, label)], ulabels=[(x, y, label)], jlabels=[(x, y, numeral, title, sub, label)],
                  path=[(x, y)] (the trunk line's centre line), extent=(l, t, r, b), legend="...")
    Set .film = film (scene.py does) for the trunk line, and .glow = a function t -> 0..1 for the jack-field lamps.
    base(c, res, rect, t) draws the plain board inside rect."""
    z = -90

    def __init__(self, zones, ulabels, jlabels, path, extent, legend=""):
        super().__init__(-1.0, None, None, False)
        self.zones, self.ulabels, self.jlabels, self.path, self.extent, self.legend = zones, ulabels, jlabels, path, extent, legend
        self.cum = _poly_len(path)
        self.film = None
        self.glow = lambda t: 0.0
        self._ts = self._s = None
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.cab = self.rect.makeInset(900, 900)                   # the teak cabinet inside the wall's margin
        self.face = self.cab.makeInset(260, 260)                   # the Bakelite face inside the teak frame
        self.route_bb = skia.Rect.MakeLTRB(min(p[0] for p in path) - 400, min(p[1] for p in path) - 400,
                                           max(p[0] for p in path) + 400, max(p[1] for p in path) + 400)
        self._rail_path = _poly_path(path, 0.0, None, self.cum)
        self.lamps = []                                            # (s, x, y) along the trunk line
        s = LAMP_STEP * 0.5
        while s < self.cum[-1]:
            x_, y_ = _poly_point(path, self.cum, s)
            self.lamps.append((s, x_, y_))
            s += LAMP_STEP
        self._lamp_s = np.array([q[0] for q in self.lamps])
        rows = sorted({zy for (_, zy, _) in zones})
        self.legend_rect = skia.Rect.MakeXYWH(X_LEFT - LABEL_W / 2 + 200, rows[-1] + SEAM_DY + 560, 7600, 1150)
        # where the jack field is covered (positions, signs, hardware, the legend): no live lamps there
        self.solid = [skia.Rect.MakeXYWH(zx - ZONE_W / 2 - 60, zy - ZONE_H / 2 - 60, ZONE_W + 120, ZONE_H + 120)
                      for (zx, zy, _) in zones]
        self.solid += [skia.Rect.MakeXYWH(x - LABEL_W / 2 - 60, y - LABEL_H / 2 - 60, LABEL_W + 120, LABEL_H + 120)
                       for (x, y, *_r) in list(ulabels) + list(jlabels)]
        self.solid.append(self.legend_rect.makeOutset(60, 60))
        self.fillers = [f for f in self._make_fillers()
                        if not (self.legend and skia.Rect.Intersects(f[1], self.legend_rect.makeOutset(300, 300)))]
        self.solid += [f[1].makeInset(f[1].width() * 0.18, f[1].height() * 0.12) for f in self.fillers
                       if f[0] in ("meters", "cards", "fuses", "rotary", "bell")]

    # ---------------------------------------------------------------- the hardware between and round the positions
    def _make_fillers(self):
        out = []
        rows = sorted({zy for (_, zy, _) in self.zones})
        cols = sorted({zx for (zx, _, _) in self.zones})
        seed = 0
        for zy in rows:
            xs = [X_LEFT + LABEL_W / 2 + 80] + [v for zx in cols for v in (zx - ZONE_W / 2 - 40, zx + ZONE_W / 2 + 40)] + \
                 [X_RIGHT - LABEL_W / 2 - 80]
            for i in range(0, len(xs), 2):
                x0, x1 = xs[i], xs[i + 1]
                if x1 - x0 < 500:
                    continue
                seed += 1
                out.append((FILLER_KINDS[(seed * 5) % len(FILLER_KINDS)],
                            skia.Rect.MakeLTRB(x0, zy - ZONE_H / 2, x1, zy + ZONE_H / 2), seed))
        for (y0, y1) in ((rows[0] - ZONE_H / 2 - 1450, rows[0] - ZONE_H / 2 - 220),
                         (rows[-1] + SEAM_DY + 420, rows[-1] + SEAM_DY + 1750)):
            x = X_LEFT - LABEL_W / 2 - 700
            while x < X_RIGHT + LABEL_W / 2 + 500:
                w = 1300 + 700 * _hash(seed * 3.1)
                seed += 1
                out.append((FILLER_KINDS[(seed * 3) % len(FILLER_KINDS)], skia.Rect.MakeLTRB(x, y0, x + w, y1), seed))
                x += w + 700
        return out

    # ---------------------------------------------------------------- the route
    def point(self, s):
        return _poly_point(self.path, self.cum, s)

    def direction(self, s):
        return _poly_dir(self.path, self.cum, s)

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
        """How far the trunk line is lit at t: the camera's progress (never going back), the front running at most
        16,000 px a second. Sampled once per process from the camera path, every 0.05 s."""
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
        c.drawRect(rect, paint(WALL, 1.0))
        _tile(c, wall_tex(), rect, 3000.0, skia.Paint())
        if not skia.Rect.Intersects(rect, self.rect):
            return
        r2 = skia.Rect.MakeLTRB(max(rect.left(), self.rect.left()), max(rect.top(), self.rect.top()),
                                min(rect.right(), self.rect.right()), min(rect.bottom(), self.rect.bottom()))
        far = k <= cs * 1.02
        if not far:                                  # close: live vectors, culled to the view (the cache would blur)
            c.save(); c.clipRect(r2, skia.ClipOp.kIntersect, True)
            self._static(c, res, r2, k, shadow)
            c.restore()
        else:                                        # far: one cached image of the static board (built once a process)
            key = ("exchange", id(self))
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
            self._field_lamps(c, res, r2, t, k, far)
            self._trunk(c, res, r2, t, k, far)

    # ---------------------------------------------------------------- the static board
    def _static(self, c, res, rect, k, shadow=True):
        detail = k > 0.06
        mw = max(1.0, 0.9 / max(k, 1e-6))
        C = self.cab
        Fc = self.face
        inner = Fc.makeInset(400, 400).contains(rect)
        if not inner:
            if shadow:
                c.drawRect(C.makeOffset(120, 180), paint((0, 0, 0), 0.7, blur=220))
            # the teak cabinet: a moulded frame (outer bead, a flat, an inner bead)
            _tile(c, teak_tex(), C, 1800.0, skia.Paint(), off=(C.left(), C.top()))
            c.drawRect(C, paint(TEAK_DK, 0.9, stroke=max(26.0, mw)))
            c.drawRect(C.makeInset(40, 40), paint(TEAK_HI, 0.35, stroke=max(10.0, mw)))
            c.drawRect(Fc.makeOutset(60, 60), paint(TEAK_DK, 0.85, stroke=max(30.0, mw)))
            c.drawRect(Fc.makeOutset(90, 90), paint(TEAK_HI, 0.25, stroke=max(8.0, mw)))
            g = skia.GradientShader.MakeLinear([skia.Point(0, C.top()), skia.Point(0, C.bottom())],
                                               [color((255, 230, 190), 0.08), color((0, 0, 0), 0.0), color((0, 0, 0), 0.18)],
                                               [0.0, 0.5, 1.0])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g)
            c.drawRect(C, gp)
        c.save()
        if not inner:
            c.clipRect(Fc, skia.ClipOp.kIntersect, True)
        r3 = skia.Rect.MakeLTRB(max(rect.left(), Fc.left()), max(rect.top(), Fc.top()), min(rect.right(), Fc.right()),
                                min(rect.bottom(), Fc.bottom()))
        if r3.width() > 0 and r3.height() > 0:
            if detail:
                _tile(c, jack_tex(), r3, JX * 8, skia.Paint(), off=(Fc.left(), Fc.top()), tile_h=JY * 4)
            else:
                c.drawRect(r3, paint(BAKE, 1.0))
            # the lamp's soft fall across the face (a sheen high up, darker toward the floor)
            g = skia.GradientShader.MakeLinear([skia.Point(0, Fc.top()), skia.Point(0, Fc.bottom())],
                                               [color((255, 250, 235), 0.05), color((0, 0, 0), 0.0), color((0, 0, 0), 0.16)],
                                               [0.0, 0.45, 1.0])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g)
            c.drawRect(r3, gp)
            # vertical chrome dividers between switchboard sections (every 2700 px)
            x_ = Fc.left() + ((r3.left() - Fc.left()) // 2700) * 2700
            while x_ <= r3.right() + 1:
                if x_ > Fc.left() + 1:
                    c.drawRect(skia.Rect.MakeXYWH(x_ - 22, r3.top(), 44, r3.height()), _chrome_grad(x_ - 22, 0, x_ + 22, 0, CHROME, 0.9))
                x_ += 2700
        c.restore()
        for (kind, R_, seed) in self.fillers:
            if skia.Rect.Intersects(rect, R_.makeOutset(400, 400)):
                self._filler(c, res, kind, R_, seed, detail)
        if skia.Rect.Intersects(rect, self.route_bb):
            self._rail(c, rect, mw, detail)
        for (zx, zy, lab) in self.zones:
            if skia.Rect.Intersects(rect, skia.Rect.MakeXYWH(zx - ZONE_W / 2 - 300, zy - ZONE_H / 2 - 300, ZONE_W + 600, ZONE_H + 600)):
                self._position(c, res, zx, zy, lab, k, detail)
        for (ux, uy, lab) in self.ulabels:
            if skia.Rect.Intersects(rect, skia.Rect.MakeXYWH(ux - LABEL_W / 2 - 400, uy - LABEL_H / 2 - 400, LABEL_W + 800, LABEL_H + 800)):
                self._sign(c, res, ux, uy, k, detail)
                self._shutter(c, res, ux, uy, 1.0, 0.0)
        for jl in self.jlabels:
            jx, jy = jl[0], jl[1]
            if skia.Rect.Intersects(rect, skia.Rect.MakeXYWH(jx - LABEL_W / 2 - 400, jy - LABEL_H / 2 - 400, LABEL_W + 800, LABEL_H + 800)):
                self._sign(c, res, jx, jy, k, detail)
                self._jtitle(c, res, *jl)
        self._legend(c, res, rect)

    def _rail(self, c, rect, mw, detail):
        """the trunk line: a chrome rail with a dark channel and a row of lamp caps (unlit; lit ones are drawn live)"""
        c.save(); c.translate(26, 40)
        c.drawPath(self._rail_path, paint((0, 0, 0), 0.4, stroke=RAIL_H, blur=30 if detail else None))
        c.restore()
        c.drawPath(self._rail_path, paint(CHROME_DK, 1.0, stroke=RAIL_H))
        c.drawPath(self._rail_path, paint(CHROME, 1.0, stroke=RAIL_H - 22))
        c.drawPath(self._rail_path, paint((20, 19, 18), 1.0, stroke=RAIL_H - 46))
        c.save(); c.translate(0, -RAIL_H * 0.40)
        c.drawPath(self._rail_path, paint((255, 255, 255), 0.5, stroke=max(8.0, mw)))
        c.restore()
        if detail:
            for (s, x, y) in self.lamps:
                if rect.left() - 200 < x < rect.right() + 200 and rect.top() - 200 < y < rect.bottom() + 200:
                    draw_lamp(c, x, y, 34, 0.0, 1.0, False)

    def _filler(self, c, res, kind, R, seed, detail):
        w, h = R.width(), R.height()
        cx_, cy_ = R.centerX(), R.centerY()
        rr = res if detail else None
        if kind in ("cords", "cords2"):
            # two or three patch cords hanging in loops from plugs in the jack field
            n = 2 if kind == "cords" else 3
            for i in range(n):
                xa = R.left() + w * (0.2 + 0.6 * i / max(1, n - 1)) + (_hash(seed + i) - 0.5) * 120
                xb = xa + (160 + 200 * _hash(seed * 2 + i)) * (1 if i % 2 == 0 else -1)
                ya = R.top() + h * (0.12 + 0.12 * _hash(seed * 3 + i))
                yb = ya + h * 0.04
                pth = cord_path((xa, ya + 40), (xb, yb + 40), h * (0.45 + 0.3 * _hash(seed * 5 + i)))
                draw_cord(c, pth, 26, 1.0, CORD if (i + seed) % 3 else CORD2)
                draw_plug(c, xa, ya, -90, 140)
                draw_plug(c, xb, yb, -90, 140)
        elif kind == "keys":
            # a strip of lever keys on a chrome-edged Bakelite shelf
            S = skia.Rect.MakeXYWH(cx_ - w * 0.4, cy_ - 110, w * 0.8, 220)
            c.drawRect(S.makeOffset(16, 22), paint((0, 0, 0), 0.4, blur=16))
            c.drawRect(S, paint((26, 24, 22), 1.0))
            c.drawRect(S, paint(CHROME, 0.9, stroke=12))
            nk = max(3, int(S.width() / 170))
            for i in range(nk):
                draw_key(c, S.left() + (i + 0.5) * S.width() / nk, cy_ + 10, 120, 1.0, up=_hash(seed + i) > 0.4)
        elif kind == "rotary":
            draw_rotary(c, rr, cx_, cy_ + (_hash(seed) - 0.5) * h * 0.2, min(w, h) * 0.27)
        elif kind == "meters":
            draw_meters(c, rr, cx_, cy_, min(w * 0.6, 560), min(h * 0.62, 1000), 1.0, seed)
        elif kind == "cards":
            draw_cardholder(c, rr, cx_, cy_ - h * 0.12, min(w * 0.62, 620), min(h * 0.36, 520), 1.0, seed)
            draw_plug(c, cx_ - 160, cy_ + h * 0.28, -90, 130)
            draw_cord(c, cord_path((cx_ - 160, cy_ + h * 0.28 + 30), (cx_ + 200, cy_ + h * 0.46), 120), 24)
        elif kind == "bell":
            draw_bell(c, cx_, cy_ - h * 0.1, min(w, h) * 0.2)
        elif kind == "fuses":
            draw_fuses(c, cx_, cy_, min(w * 0.7, 700), min(h * 0.3, 420))

    def _position(self, c, res, zx, zy, lab, k, detail):
        R = skia.Rect.MakeXYWH(zx - ZONE_W / 2, zy - ZONE_H / 2, ZONE_W, ZONE_H)
        c.drawRoundRect(R.makeOffset(30, 46), 30, 30, paint((0, 0, 0), 0.6, blur=40 if detail else None))
        B = R.makeOutset(34, 34)
        c.drawRoundRect(B, 44, 44, _chrome_grad(B.left(), B.top(), B.left() + 160, B.top() + 220, CHROME, 1.0))
        c.drawRoundRect(B, 44, 44, paint(CHROME_DK, 0.9, stroke=max(5.0, 0.9 / max(k, 1e-6))))
        rr = skia.RRect.MakeRectXY(R, 24, 24)
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        _tile(c, face_tex(), R, 1600.0, skia.Paint(), off=(R.left(), R.top()))
        g = skia.GradientShader.MakeRadial(skia.Point(zx - 700, zy - 520), ZONE_W * 0.85,
                                           [color((255, 245, 225), 0.07), color((0, 0, 0), 0.0), color((0, 0, 0), 0.12)],
                                           [0.0, 0.6, 1.0])
        gp = skia.Paint(); gp.setShader(g); c.drawRect(R, gp)
        c.restore()
        c.drawRRect(rr, paint((0, 0, 0), 0.7, stroke=max(4.0, 0.9 / max(k, 1e-6))))
        if not detail:
            return
        for (bx, by) in ((R.left() + 54, R.top() + 54), (R.right() - 54, R.top() + 54), (R.left() + 54, R.bottom() - 54),
                         (R.right() - 54, R.bottom() - 54)):
            draw_screw(c, bx, by, 22, 1.0)
        P_ = skia.Rect.MakeXYWH(R.left() + 120, R.bottom() - 74, 360, 52)
        c.drawRoundRect(P_, 6, 6, paint(IVORY_DK, 0.92))
        draw_text(c, res, "POSITION " + lab, P_.centerX(), P_.bottom() - 13, 40, "cond", PRINT, 0.9, 0.14, "center")

    def _sign(self, c, res, x, y, k, detail):
        R = skia.Rect.MakeXYWH(x - LABEL_W / 2, y - LABEL_H / 2, LABEL_W, LABEL_H)
        c.drawRoundRect(R.makeOffset(40, 60), 60, 60, paint((0, 0, 0), 0.55, blur=50))
        c.drawRoundRect(R.makeOutset(60, 60), 90, 90, _tile_paint_teak())
        c.drawRoundRect(R.makeOutset(60, 60), 90, 90, paint(TEAK_DK, 0.9, stroke=20))
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, 50, 50), skia.ClipOp.kIntersect, True)
        _tile(c, ivory_tex(), R, 1400.0, skia.Paint(), off=(R.left(), R.top()))
        g = skia.GradientShader.MakeLinear([skia.Point(R.left(), R.top()), skia.Point(R.left() + 1600, R.top() + 1600)],
                                           [color((255, 255, 255), 0.18), color((255, 255, 255), 0.0), color((0, 0, 0), 0.08)],
                                           [0.0, 0.5, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRect(R, gp)
        c.restore()
        if detail:
            c.drawRoundRect(R.makeInset(60, 60), 36, 36, paint(PRINT, 0.75, stroke=12))
            for (bx, by) in ((R.left() + 130, R.top() + 130), (R.right() - 130, R.top() + 130),
                             (R.left() + 130, R.bottom() - 130), (R.right() - 130, R.bottom() - 130)):
                draw_screw(c, bx, by, 30, 1.0)

    def _shutter(self, c, res, x, y, a, drop):
        """a U sign's black Bakelite drop shutter (engraved CALL, a chrome latch); drop = 0..1 falls on its bottom hinge
        (foreshortened toward the hinge, then hanging below the sign)"""
        if a <= 0:
            return
        w, h = LABEL_W - 380, LABEL_H - 380
        hinge = y + h / 2
        if drop < 0.5:                          # falling forward: the face shortens toward the hinge
            sh = h * math.cos(drop * math.pi)   # 1 -> 0
            R = skia.Rect.MakeXYWH(x - w / 2, hinge - sh, w, sh)
            dark = 1.0 - 0.5 * drop
        else:                                   # hanging: its back shows as a short slab below the hinge (in the margin)
            sh = h * 0.15 * math.sin((drop - 0.5) * math.pi)
            R = skia.Rect.MakeXYWH(x - w / 2, hinge, w, max(1.0, sh))
            dark = 0.55
        if R.height() < 2:
            return
        c.drawRoundRect(R.makeOffset(22, 34), 26, 26, paint((0, 0, 0), 0.5 * a, blur=26))
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, 26, 26), skia.ClipOp.kIntersect, True)
        _tile(c, bakelite_tex(), R, 1400.0, skia.Paint())
        c.drawRect(R, paint((0, 0, 0), 1.0 - dark))
        g = skia.GradientShader.MakeLinear([skia.Point(R.left(), R.top()), skia.Point(R.left() + 900, R.bottom())],
                                           [color((255, 255, 255), 0.12 * dark), color((255, 255, 255), 0.0)])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g); c.drawRect(R, gp)
        c.restore()
        c.drawRoundRect(R, 26, 26, paint(CHROME, 0.9 * a, stroke=14))
        if drop < 0.5 and res is not None and R.height() > h * 0.3:
            sy = R.height() / h
            c.save(); c.translate(x, R.top() + R.height() * 0.56); c.scale(1.0, sy)
            draw_text(c, res, "CALL", 0, 60, 230, "cond", (120, 114, 100), 0.85 * a, 0.3, "center")
            c.restore()
            c.drawRoundRect(skia.Rect.MakeXYWH(x - 120, R.top() + 40 * R.height() / h, 240, 60 * max(0.3, R.height() / h)),
                            14, 14, _chrome_grad(x - 120, R.top(), x - 120, R.top() + 60, CHROME, a))

    def _jtitle(self, c, res, x, y, numeral, title, sub, lab):
        R = skia.Rect.MakeXYWH(x - LABEL_W / 2, y - LABEL_H / 2, LABEL_W, LABEL_H)
        draw_text(c, res, numeral, R.left() + 300, y + 250, 640, "cond", PRINT, 0.95, 0.02, "left")
        nx = R.left() + 300 + text_width(res, numeral, 640, "cond", 0.02) + 150
        tsz = min(250, kit.fit(res, title, R.right() - 260 - nx, "cond", 0.03))
        draw_text(c, res, title, nx, y + 40, tsz, "cond", PRINT, 0.97, 0.03, "left")
        ssz = min(110, kit.fit(res, sub, R.right() - 260 - nx, "cond", 0.08))
        draw_text(c, res, sub, nx, y + 215, ssz, "cond", PRINT_MUTE, 0.95, 0.08, "left")

    def _legend(self, c, res, rect):
        if not self.legend:
            return
        LR = self.legend_rect
        lw = LR.width()
        if not skia.Rect.Intersects(rect, LR.makeOutset(200, 200)):
            return
        c.drawRect(LR.makeOffset(30, 44), paint((0, 0, 0), 0.5, blur=30))
        c.drawRect(LR, paint(IVORY, 1.0))
        c.drawRect(LR.makeOutset(26, 26), paint(CHROME, 1.0, stroke=40))
        c.drawLine(LR.left() + 60, LR.top() + 430, LR.right() - 60, LR.top() + 430, paint(PRINT, 0.9, stroke=8))
        lines = self.legend.split("\n")
        for i, s in enumerate(lines):
            sz = 230 if i == 0 else 100
            sz = min(sz, kit.fit(res, s, lw - 300, "cond", 0.06))
            draw_text(c, res, s, LR.left() + 150, LR.top() + (320 if i == 0 else 610 + (i - 1) * 170), sz, "cond", PRINT,
                      0.95, 0.06, "left")

    # ---------------------------------------------------------------- live: the jack-field lamps and the trunk line
    def _field_lamps(self, c, res, r2, t, k, far):
        """the jack-field lamps flicker green in proportion to glow(t) (a lamp = a call: a payment going through).
        Each lamp lights for a moment in its own random slots; deterministic in t."""
        g = clamp(self.glow(t))
        if g <= 0.002:
            return
        Fc = self.face
        x0 = max(r2.left(), Fc.left()); x1 = min(r2.right(), Fc.right())
        y0 = max(r2.top(), Fc.top()); y1 = min(r2.bottom(), Fc.bottom())
        if x1 <= x0 or y1 <= y0:
            return
        i0, i1 = int((x0 - Fc.left()) // JX), int((x1 - Fc.left()) // JX) + 1
        j0, j1 = int((y0 - Fc.top()) // JY), int((y1 - Fc.top()) // JY) + 1
        n = (i1 - i0) * (j1 - j0)
        stride = 1
        if n > 9000:                                  # far away: sample a sparser grid (the cached image is tiny there)
            stride = int(math.ceil(math.sqrt(n / 9000)))
        ii = np.arange(i0, i1, stride)
        jj = np.arange(j0, j1, stride)
        I, J = np.meshgrid(ii, jj)
        I = I.ravel(); J = J.ravel()
        h1 = np.modf(np.sin(I * 12.9898 + J * 78.233) * 43758.5453)[0] % 1.0
        h2 = np.modf(np.sin(I * 39.3468 + J * 11.135) * 23421.631)[0] % 1.0
        slot = np.floor(t * (1.6 + 2.4 * h2) + 13.0 * h1)
        h3 = np.modf(np.sin(I * 7.13 + J * 3.71 + slot * 1.917) * 14341.17)[0] % 1.0
        on = h3 < g
        if not on.any():
            return
        X = Fc.left() + I[on] * JX + JX / 2
        Y = Fc.top() + J[on] * JY + 38
        keep = np.ones(len(X), bool)
        for R in self.solid:
            keep &= ~((X > R.left()) & (X < R.right()) & (Y > R.top()) & (Y < R.bottom()))
        X, Y = X[keep], Y[keep]
        if len(X) == 0:
            return
        pts = [skia.Point(float(a_), float(b_)) for a_, b_ in zip(X, Y)]
        if far:
            # (stage 4) far away (only the finale's lift-off and end screen are this far) one sampled lamp stands for
            # stride x stride lamps: drawn bigger, with a soft bloom, so the board visibly blazes or goes dark
            sw = max(26.0, 1.6 / max(k, 1e-6)) * (1.0 + 0.45 * (stride - 1))
            if g > 0.05:
                gl = paint(LAMP, 0.22, stroke=sw * 2.6, blur=sw * 0.8); gl.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawPoints(skia.Canvas.kPoints_PointMode, pts, gl)
            p = paint(LAMP, 0.95, stroke=sw); p.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawPoints(skia.Canvas.kPoints_PointMode, pts, p)
            return
        gl = paint(LAMP, 0.30, stroke=110, blur=26); gl.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPoints(skia.Canvas.kPoints_PointMode, pts, gl)
        p = paint(LAMP, 1.0, stroke=38); p.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPoints(skia.Canvas.kPoints_PointMode, pts, p)
        q = paint(LAMP_HI, 0.9, stroke=16); q.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPoints(skia.Canvas.kPoints_PointMode, pts, q)

    def _trunk(self, c, res, r2, t, k, far):
        grow = r2.makeOutset(600, 600)
        if not skia.Rect.Intersects(grow, self.route_bb):
            return
        lit = self.lit_s(t) if self.film is not None else 0.0
        if lit <= 1:
            return
        if far:
            w = max(60.0, 2.4 / max(k, 1e-6))
            lp = paint(LAMP, 0.95, stroke=w); lp.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(_poly_path(self.path, 0.0, lit, self.cum), lp)
            return
        n = int(np.searchsorted(self._lamp_s, lit))
        v = lit - self.lit_s(t - 0.3)
        for i in range(n):
            s, x, y = self.lamps[i]
            if not (grow.left() < x < grow.right() and grow.top() < y < grow.bottom()):
                continue
            draw_lamp(c, x, y, 34, 1.0, 1.0, True)
        if v > 60 and n < len(self.lamps):            # the lead lamp, flickering ahead of the front while it moves
            s, x, y = self.lamps[n]
            a = clamp((v - 60) / 500.0) * (0.6 + 0.4 * math.sin(t * 40.0))
            c.drawCircle(x, y, 120, paint(LAMP_HI, 0.35 * a, blur=40))
            draw_lamp(c, x, y, 34, a, 1.0, True, LAMP_HI)


def _tile_paint_teak():
    return paint(TEAK, 1.0)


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
    """Lets an old cluster sink back into its position: the plain board drawn over a world rect at `strength`; t_out
    lifts it again.  Veil(board, x0, y0, x1, y1, t_in, t_out=None, strength=0.8, dur=0.5, feather=0)"""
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
    """A sign is struck: a soft flash over it, a green ring that grows and fades, a small shake (sound "stamp").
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
        p = paint((230, 255, 236), self.flash * fl); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawRoundRect(r, 60, 60, p)
        s = 1 + 0.16 * ease_out_cubic(u)
        rr = skia.Rect.MakeXYWH(self.x - self.w * s / 2, self.y - self.h * s / 2, self.w * s, self.h * s)
        c.drawRoundRect(rr, 80, 80, paint(LAMP, 0.7 * fl, stroke=22))


class DropMark(Item):
    """The chapter's payoff revealed on its U sign at t_in: the black drop shutter (drawn by ExchangeBoard until then)
    falls on its hinge, and the words are left on the ivory: a small kicker, the line, and the accent line in green.
    DropMark(x, y, t_in, kicker, line, accent, board=None) (board: the ExchangeBoard, whose shutter it animates)"""
    z = 64

    def __init__(self, x, y, t_in, kicker="", line="", accent="", accent_t=None, t_out=None, sfx=True, board=None):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.kicker, self.line, self.accent, self.accent_t = x, y, kicker, line, accent, accent_t
        self.w, self.h = LABEL_W - 420, LABEL_H - 300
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
        return [(self.kicker, 100, "cond", (self.x, self.y - self.h / 2 + 210)),
                (self.line, min(190, kit.fit(res, self.line, self.w * 0.88, "cond", 0.03)), "cond", (self.x, self.y + 90)),
                (self.accent, min(160, kit.fit(res, self.accent, self.w * 0.88, "cond", 0.03)), "cond", (self.x, self.y + 340))]

    def _texts(self, c, res, a, aa):
        x = self.x
        draw_text(c, res, self.kicker, x, self.y - self.h / 2 + 210, 100, "cond", PRINT_MUTE, a, 0.14, "center")
        c.drawLine(x - self.w * 0.3, self.y - self.h / 2 + 270, x + self.w * 0.3, self.y - self.h / 2 + 270,
                   paint(PRINT_MUTE, 0.5 * a, stroke=7))
        sz = min(190, kit.fit(res, self.line, self.w * 0.88, "cond", 0.03))
        draw_text(c, res, self.line, x, self.y + 90, sz, "cond", PRINT, a, 0.03, "center")
        if aa > 0:
            sz2 = min(160, kit.fit(res, self.accent, self.w * 0.88, "cond", 0.03))
            draw_text(c, res, self.accent, x, self.y + 340, sz2, "cond", LAMP_DEEP, aa, 0.03, "center")

    def draw(self, c, res, t):
        f = self.fade(t)
        if f <= 0:
            return
        d = t - self.t_in
        # the sign under the shutter is repainted plain ivory (the board's static shutter stays in its cache) ...
        R = skia.Rect.MakeXYWH(self.x - LABEL_W / 2 + 140, self.y - LABEL_H / 2 + 140, LABEL_W - 280, LABEL_H - 140)
        if d > -0.3:
            c.save(); c.clipRect(R)
            _tile(c, ivory_tex(), R, 1400.0, skia.Paint(), off=(self.x - LABEL_W / 2, self.y - LABEL_H / 2))
            S = skia.Rect.MakeXYWH(self.x - LABEL_W / 2, self.y - LABEL_H / 2, LABEL_W, LABEL_H)
            g = skia.GradientShader.MakeLinear([skia.Point(S.left(), S.top()), skia.Point(S.left() + 1600, S.top() + 1600)],
                                               [color((255, 255, 255), 0.18), color((255, 255, 255), 0.0), color((0, 0, 0), 0.08)],
                                               [0.0, 0.5, 1.0])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g); c.drawRect(R, gp)
            c.drawRoundRect(S.makeInset(60, 60), 36, 36, paint(PRINT, 0.75, stroke=12))
            c.restore()
            # the board's teak surround below the sign (where the hanging shutter was cached) is repainted too
        # ... and the shutter drawn live: it jiggles, then falls on its hinge from t_in and hangs below
        if self.board is not None:
            drop = ease_in_out(clamp(d / 0.5)) if d > 0 else 0.0
            jig = 8 * math.sin(d * 90) if -0.14 < d < 0 else 0.0
            c.save(); c.translate(0, jig * 0.4)
            self.board._shutter(c, res, self.x, self.y, f, drop)
            c.restore()
        if d < 0.2:
            return
        a = f * ramp(t, self.t_in + 0.2, 0.25)
        aa = a if self.accent_t is None else a * ramp(t, self.accent_t, 0.3)
        self._texts(c, res, a, aa)


class LabelLit(Item):
    """A J sign's numeral is repainted GREEN as the next chapter starts (a small flash, a ring).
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
        draw_text(c, res, self.numeral, R.left() + 300, self.y + 250, 640, "cond", LAMP_DEEP, a, 0.02, "left")
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            c.drawRoundRect(R.makeOutset(70 + 180 * (1 - fl), 70 + 180 * (1 - fl)), 110, 110, paint(LAMP, 0.55 * fl, stroke=22))


# ====================================================================== lamps as the unit

class LampField(Item):
    """A grid of lamp caps (the unit: ONE LAMP = ..., one pitch per comparison). (x, y) = the TOP-LEFT lamp's centre;
    cols x rows lamps at `pitch`; lit(t) = how many are lit (a float: the last one lit in part), or a number; lit in
    order 'rows' (left -> right, top -> bottom), 'up' (bottom row first), 'cols', or 'random' (seeded).
    flicker > 0 makes the lit lamps shimmer a little (a live board). n = cols * rows unless given (a partial last row).
    LampField(x, y, cols, rows, pitch, t_in, lit=0, r=None, order='rows', n=None, rgb=LAMP, flicker=0.0)"""
    z = 22

    def __init__(self, x, y, cols, rows, pitch, t_in, lit=0.0, r=None, order="rows", n=None, rgb=LAMP, flicker=0.0,
                 t_out=None, z=None, sfx=False, glow=True, frame=True, off_a=1.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.rows, self.pitch = x, y, cols, rows, pitch
        self.lit, self.r, self.order, self.rgb, self.flicker = lit, r or pitch * 0.34, order, rgb, flicker
        self.n = n if n is not None else cols * rows
        self.glow, self.frame, self.off_a = glow, frame, off_a
        idx = np.arange(self.n)
        if order == "cols":
            cc, rr = idx // rows, idx % rows
        elif order == "up":
            cc, rr = idx % cols, rows - 1 - idx // cols
        else:
            cc, rr = idx % cols, idx // cols
        if order == "random":
            perm = np.random.default_rng(7).permutation(self.n)
            cc, rr = cc[perm], rr[perm]
        self.px = x + cc * pitch
        self.py = y + rr * pitch

    def width(self):
        return (self.cols - 1) * self.pitch

    def height(self):
        return (self.rows - 1) * self.pitch

    def bounds(self, res):
        m = self.pitch * 2
        return skia.Rect.MakeLTRB(self.x - m, self.y - m, self.x + self.width() + m, self.y + self.height() + m)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        lit = self.lit(t) if callable(self.lit) else self.lit
        lit = clamp(lit, 0.0, float(self.n))
        k = res.screen_scale
        r = self.r
        if self.frame:
            m = self.pitch * 0.62
            R = skia.Rect.MakeLTRB(self.x - m, self.y - m, self.x + self.width() + m, self.y + self.height() + m)
            c.drawRoundRect(R, m * 0.5, m * 0.5, paint((6, 6, 6), 0.75 * a))
            c.drawRoundRect(R, m * 0.5, m * 0.5, paint(CHROME_DK, 0.6 * a, stroke=max(2.0, 1.0 / max(k, 1e-6))))
        nl = int(lit)
        frac = lit - nl
        off = [skia.Point(float(px), float(py)) for px, py in zip(self.px[nl + (1 if frac > 0 else 0):], self.py[nl + (1 if frac > 0 else 0):])]
        if off:
            p = paint(LAMP_OFF, 0.9 * a * self.off_a, stroke=r * 2.0); p.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawPoints(skia.Canvas.kPoints_PointMode, off, p)
            if r * k > 2.5:
                q = paint((110, 114, 102), 0.45 * a * self.off_a, stroke=r * 0.7); q.setStrokeCap(skia.Paint.kRound_Cap)
                c.save(); c.translate(-r * 0.25, -r * 0.25)
                c.drawPoints(skia.Canvas.kPoints_PointMode, off, q)
                c.restore()
        if nl > 0 or frac > 0:
            on = [skia.Point(float(px), float(py)) for px, py in zip(self.px[:nl], self.py[:nl])]
            alpha = a
            if self.flicker > 0:
                alpha = a * (1.0 - self.flicker * 0.5 * (1 + math.sin(t * 23.0)))
            self._lit_pts(c, on, alpha, r, k)
            if frac > 0:
                self._lit_pts(c, [skia.Point(float(self.px[nl]), float(self.py[nl]))], a * frac, r, k)

    def _lit_pts(self, c, pts, a, r, k):
        if not pts or a <= 0:
            return
        if self.glow:
            gl = paint(self.rgb, 0.26 * a, stroke=r * 4.2, blur=r * 1.2); gl.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawPoints(skia.Canvas.kPoints_PointMode, pts, gl)
        p = paint(self.rgb, a, stroke=r * 2.0); p.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPoints(skia.Canvas.kPoints_PointMode, pts, p)
        if r * k > 2.0:
            q = paint(LAMP_HI, 0.85 * a, stroke=r * 0.9); q.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawPoints(skia.Canvas.kPoints_PointMode, pts, q)


class CallMeter(Item):
    """An exchange call meter: a black Bakelite box in a chrome frame with `digits` white-on-black number drums and an
    ivory label plate. value(t) is a CLOCK (e.g. payments at the average rate since frame 0): the drums roll like a real
    counter (the last drum turns continuously). (x, y) = centre. CallMeter(x, y, w, t_in, value, digits=9, label='')"""
    z = 26

    def __init__(self, x, y, w, t_in, value, digits=9, label="", sub="", t_out=None, z=None, sfx=False, size=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.value, self.digits, self.label, self.sub = x, y, w, value, digits, label, sub
        self.dw = w / (digits + 1.2)
        self.h = self.dw * 1.9
        self.size = size or self.dw * 1.15

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 2.5, self.w * 2, self.h * 5)

    def texts_for_check(self, res):
        out = []
        if self.label:
            out.append((self.label, min(90, kit.fit(res, self.label, self.w, "cond", 0.08)), "cond", (self.x, self.y - self.h / 2 - 70)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = max(0.0, self.value(t) if callable(self.value) else self.value)
        v1 = max(0.0, self.value(t + 1 / 30.0) if callable(self.value) else self.value)
        dv = abs(v1 - v)                                  # the value's change in one frame
        W, H, dw = self.w, self.h, self.dw
        R = skia.Rect.MakeXYWH(self.x - W / 2, self.y - H / 2, W, H)
        c.drawRoundRect(R.makeOffset(20, 30), 24, 24, paint((0, 0, 0), 0.5 * a, blur=22))
        c.drawRoundRect(R.makeOutset(30, 30), 30, 30, _chrome_grad(R.left(), R.top() - 30, R.left(), R.bottom() + 30, CHROME, a))
        c.drawRoundRect(R, 18, 18, paint((10, 9, 8), a))
        x0 = self.x - dw * self.digits / 2
        for i in range(self.digits):
            place = 10 ** (self.digits - 1 - i)
            q = v / place
            d = q % 10
            if dv / place > 0.35:                    # a drum that turns faster than the frames: a crisp digit, no roll
                d = math.floor(q) % 10
            elif i < self.digits - 1:                # odometer carry: a drum turns only while the one right of it rolls 9 -> 0
                below = (v % place) / place
                frac = clamp((below - 0.9) / 0.1) if place > 1 else 0.0
                d = math.floor(q) % 10 + frac
            cx = x0 + (i + 0.5) * dw
            win = skia.Rect.MakeXYWH(cx - dw * 0.42, self.y - H * 0.38, dw * 0.84, H * 0.76)
            c.drawRect(win, paint((24, 22, 20), a))
            c.save(); c.clipRect(win)
            base = math.floor(d)
            off = d - base
            for j in (-1, 0, 1, 2):
                n = int(base + j) % 10
                yy = self.y + self.size * 0.36 - (j - off) * H * 0.62
                draw_text(c, res, str(n), cx, yy, self.size, "mono", (236, 232, 218), a, 0.0, "center")
            g = skia.GradientShader.MakeLinear([skia.Point(0, win.top()), skia.Point(0, win.bottom())],
                                               [color((0, 0, 0), 0.75 * a), color((0, 0, 0), 0.0), color((0, 0, 0), 0.0),
                                                color((0, 0, 0), 0.75 * a)], [0.0, 0.28, 0.72, 1.0])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g); c.drawRect(win, gp)
            c.restore()
            if i < self.digits - 1 and (self.digits - 1 - i) % 3 == 0:
                c.drawCircle(cx + dw * 0.5, self.y + H * 0.3, dw * 0.05, paint((200, 196, 180), 0.7 * a))
        c.drawRect(skia.Rect.MakeXYWH(R.left() + 20, self.y - 3, W - 40, 6), paint(LAMP, 0.35 * a))
        if self.label:
            sz = min(90, kit.fit(res, self.label, self.w, "cond", 0.08))
            draw_text(c, res, self.label, self.x, R.top() - 70, sz, "cond", MUTE, a, 0.08, "center")


class Dial24(Item):
    """A 24-hour exchange clock face: an ivory face in a chrome bezel, hour ticks (numbers every 3 hours), and sectors
    [(h0, h1, rgb, t_in, dur)] that sweep on from h0 to h1 (hours, 0 at the top, clockwise). (x, y) = centre.
    Dial24(x, y, r, t_in, sectors=(), label=None, hand=None) (hand: a function t -> hours for a moving hand, or None)"""
    z = 24

    def __init__(self, x, y, r, t_in, sectors=(), hand=None, batches=(), batch_t=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.sectors, self.hand = x, y, r, list(sectors), hand
        self.batches, self.batch_t = batches, batch_t

    def bounds(self, res):
        R = self.r * 1.4
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + r * 0.05, y + r * 0.08, r * 1.12, paint((0, 0, 0), 0.5 * a, blur=r * 0.08))
        c.drawCircle(x, y, r * 1.1, _chrome_grad(x - r, y - r, x + r, y + r, CHROME, a))
        c.drawCircle(x, y, r, paint(IVORY, a))
        for (h0, h1, rgb, t0, dur) in self.sectors:
            u = ease_in_out(ramp(t, t0, dur))
            if u <= 0:
                continue
            he = h0 + (h1 - h0) * u
            R = skia.Rect.MakeXYWH(x - r * 0.86, y - r * 0.86, r * 1.72, r * 1.72)
            pth = skia.Path(); pth.moveTo(x, y)
            pth.arcTo(R, -90 + h0 * 15, (he - h0) * 15, False); pth.close()
            c.drawPath(pth, paint(rgb, 0.9 * a))
        for h in range(24):
            ang = math.radians(-90 + h * 15)
            r0 = r * (0.86 if h % 3 else 0.80)
            c.drawLine(x + math.cos(ang) * r0, y + math.sin(ang) * r0, x + math.cos(ang) * r * 0.94,
                       y + math.sin(ang) * r * 0.94, paint(PRINT, a, stroke=max(3.0, r * (0.012 if h % 3 else 0.022))))
            if h % 3 == 0:
                draw_text(c, res, f"{h:02d}", x + math.cos(ang) * r * 0.66, y + math.sin(ang) * r * 0.66 + r * 0.055,
                          r * 0.15, "cond", PRINT, a, 0.02, "center")
        if self.batches and self.batch_t is not None:
            for i, h in enumerate(self.batches):
                u = ramp(t, self.batch_t + 0.08 * i, 0.2)
                if u <= 0:
                    continue
                ang = math.radians(-90 + h * 15)
                bx, by = x + math.cos(ang) * r * 0.9, y + math.sin(ang) * r * 0.9
                c.drawCircle(bx, by, r * 0.045 * ease_out_back(u), paint(PRINT, a))
        if self.hand is not None:
            hh = self.hand(t)
            ang = math.radians(-90 + hh * 15)
            c.drawLine(x, y, x + math.cos(ang) * r * 0.78, y + math.sin(ang) * r * 0.78, paint(PRINT, a, stroke=r * 0.03))
        c.drawCircle(x, y, r * 0.05, paint(PRINT, a))


class Strip(Item):
    """An ivory designation strip with a lamp cap at its left: laid out from t_in (lamp dark, type grey) and lit at
    lit_t (the lamp glows green, the type goes black). (x, y) = the strip's LEFT-centre. Strip(x, y, w, h, t_in, lit_t,
    text, size=None, lamp=True)"""
    z = 28

    def __init__(self, x, y, w, h, t_in, lit_t, text, size=None, lamp=True, t_out=None, z=None, sfx=True, sub=None,
                 pre=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.text, self.lamp, self.sub = x, y, w, h, lit_t, text, lamp, sub
        self.size = size or h * 0.56
        self.pre = pre                     # (stage 2) the text shown BEFORE lit_t (e.g. "PILOT" until its date is spoken)

    def _tx(self):
        return self.x + (self.h * 1.25 if self.lamp else 0) + self.h * 0.32

    def _sz(self, res):
        return min(self.size, kit.fit(res, self.text, self.w - (self._tx() - self.x) - self.h * 0.3, "cond", 0.05))

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.h, self.y - self.h * 2, self.w + self.h * 2, self.h * 4)

    def cues(self):
        return [("pop", self.lit_t, 0.35, {})] if (self.sfx and self.lit_t is not None) else []

    def texts_for_check(self, res):
        sz = self._sz(res)
        w = kit.text_width(res, self.text, sz, "cond", 0.05)
        return [(self.text, sz, "cond", (self._tx() + w / 2, self.y + sz * 0.34))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.25) if self.lit_t is not None else 0.0
        h = self.h
        if self.lamp:
            draw_lamp(c, self.x + h * 0.5, self.y, h * 0.36, v, a, True)
        R = skia.Rect.MakeXYWH(self.x + (h * 1.1 if self.lamp else 0), self.y - h / 2, self.w - (h * 1.1 if self.lamp else 0), h)
        c.drawRect(R.makeOffset(8, 12), paint((0, 0, 0), 0.4 * a, blur=10))
        c.drawRect(R, paint(_mix(IVORY_DK, IVORY, v), a))
        c.drawRect(R, paint(CHROME_DK, 0.7 * a, stroke=4))
        sz = self._sz(res)
        txt = self.pre if (self.pre is not None and self.lit_t is not None and t < self.lit_t) else self.text
        draw_text(c, res, txt, self._tx(), self.y + sz * 0.34, sz, "cond", _mix((120, 112, 96), PRINT, v), a, 0.05, "left")


class Cord(Item):
    """A patch cord drawn on from a (where it hangs from) to b (where its plug goes in): a sagging braided cable that
    grows along its curve over dur, its brass plug riding the front, seated at b at the end (a small green flash on the
    jack's lamp is the jack's own business). Cord(a, b, t_in, dur=0.6, sag=300, width=30, rgb=CORD, plug=150)"""
    z = 40

    def __init__(self, a, b, t_in, dur=0.6, sag=300.0, width=30.0, rgb=CORD, plug=150.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.dur, self.sag, self.wd, self.rgb, self.plug = a, b, dur, sag, width, rgb, plug

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.a, self.b
        return skia.Rect.MakeLTRB(min(x0, x1) - 400, min(y0, y1) - 400, max(x0, x1) + 400, max(y0, y1) + self.sag + 400)

    def cues(self):
        return [("slide", self.t_in, 0.4, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        (x0, y0), (x1, y1) = self.a, self.b
        ym = max(y0, y1) + self.sag
        # the cable as the quadratic Bezier, cut at u
        n = 40
        pts = []
        for i in range(n + 1):
            s = u * i / n
            px = (1 - s) ** 2 * x0 + 2 * (1 - s) * s * (x0 + x1) / 2 + s * s * x1
            py = (1 - s) ** 2 * y0 + 2 * (1 - s) * s * ym + s * s * y1
            pts.append((px, py))
        p = skia.Path(); p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        draw_cord(c, p, self.wd, a, self.rgb)
        ex, ey = pts[-1]
        if len(pts) > 2:
            dx, dy = pts[-1][0] - pts[-3][0], pts[-1][1] - pts[-3][1]
            ang = math.degrees(math.atan2(dy, dx))
        else:
            ang = 0.0
        if u >= 0.999:
            ang = math.degrees(math.atan2(y1 - ym, x1 - (x0 + x1) / 2))
        draw_plug(c, ex, ey, ang + 180, self.plug, a)


class Jack(Item):
    """A jack socket with its lamp cap above and a small ivory designation label beside it (a bank or an app; generic).
    lit_t: the lamp lights green. (x, y) = the jack's centre. Jack(x, y, r, t_in, label='', lit_t=None, side='right')"""
    z = 30

    def __init__(self, x, y, r, t_in, label="", lit_t=None, side="right", size=None, t_out=None, z=None, sfx=False,
                 unlit_t=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.label, self.lit_t, self.side = x, y, r, label, lit_t, side
        self.size = size or r * 1.3
        self.unlit_t = unlit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 12, self.y - self.r * 4, self.r * 24, self.r * 8)

    def texts_for_check(self, res):
        if not self.label:
            return []
        w = kit.text_width(res, self.label, self.size, "cond", 0.06)
        cx = self.x + self.r * 2.0 + w / 2 if self.side == "right" else self.x - self.r * 2.0 - w / 2
        return [(self.label, self.size, "cond", (cx, self.y + self.size * 0.34))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.2) if self.lit_t is not None else 0.0
        if self.unlit_t is not None:
            v *= 1 - ramp(t, self.unlit_t, 0.3)
        draw_lamp(c, self.x, self.y - self.r * 2.1, self.r * 0.75, v, a, True)
        draw_jack(c, self.x, self.y, self.r, a)
        if self.label:
            if self.side == "right":
                draw_text(c, res, self.label, self.x + self.r * 2.0, self.y + self.size * 0.34, self.size, "cond",
                          _mix(MUTE, INK, v), a, 0.06, "left")
            else:
                draw_text(c, res, self.label, self.x - self.r * 2.0, self.y + self.size * 0.34, self.size, "cond",
                          _mix(MUTE, INK, v), a, 0.06, "right")


class CardBlank(Item):
    """A GENERIC debit card (no name, number or logo): satin plastic, a brass chip, grey dot groups and a small label
    line under it. (x, y) = centre; w = width (h = 0.63 w). CardBlank(x, y, w, t_in, rot=0, rgb=(52, 58, 66))"""
    z = 24

    def __init__(self, x, y, w, t_in, rot=0.0, rgb=(52, 58, 66), t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rot, self.rgb = x, y, w, w * 0.63, rot, rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.w, self.w * 2, self.w * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.drawRoundRect(R.makeOffset(16, 26), w * 0.05, w * 0.05, paint((0, 0, 0), 0.5 * a, blur=20))
        g = skia.GradientShader.MakeLinear([skia.Point(R.left(), R.top()), skia.Point(R.right(), R.bottom())],
                                           [color(_shade(self.rgb, 1.35), a), color(self.rgb, a), color(_shade(self.rgb, 0.75), a)])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRoundRect(R, w * 0.05, w * 0.05, gp)
        chip = skia.Rect.MakeXYWH(-w * 0.36, -h * 0.12, w * 0.15, h * 0.2)
        c.drawRoundRect(chip, w * 0.015, w * 0.015, _brass_grad(chip.left(), chip.top(), chip.right(), chip.bottom(), BRASS, a))
        for gi in range(4):
            for di in range(4):
                c.drawCircle(-w * 0.36 + gi * w * 0.19 + di * w * 0.036, h * 0.22, w * 0.011, paint((200, 204, 210), 0.7 * a))
        c.drawRect(skia.Rect.MakeXYWH(-w * 0.36, h * 0.33, w * 0.3, h * 0.035), paint((200, 204, 210), 0.5 * a))
        c.restore()


class Bezel(Item):
    """A chrome frame with four screws round a photo (a framed print on the switchboard); z below the Print.
    Bezel(x, y, w, h, t_in, rot=0, pad=46)"""
    z = 9

    def __init__(self, x, y, w, h, t_in, rot=0.0, pad=46, t_out=None, z=None):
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
        c.drawRoundRect(R.makeOffset(26, 40), 18, 18, paint((0, 0, 0), 0.55 * a, blur=30))
        c.drawRoundRect(R, 18, 18, _chrome_grad(R.left(), R.top(), R.left() + 300, R.top() + 420, CHROME, a))
        c.drawRoundRect(R.makeInset(p * 0.5, p * 0.5), 10, 10, paint(CHROME_DK, 0.9 * a, stroke=5))
        c.drawRect(skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h), paint((14, 14, 14), a))
        for (bx, by) in ((R.left() + p * 0.5, R.top() + p * 0.5), (R.right() - p * 0.5, R.top() + p * 0.5),
                         (R.left() + p * 0.5, R.bottom() - p * 0.5), (R.right() - p * 0.5, R.bottom() - p * 0.5)):
            draw_screw(c, bx, by, p * 0.26, a)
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
                                           [color((255, 255, 255), 0.0), color((255, 255, 255), 0.14 * a),
                                            color((255, 255, 255), 0.0), color((255, 255, 255), 0.0)], [0.0, 0.3, 0.42, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRect(R, gp)


class Plate(Item):
    """A small designation plate with a label: laid out dim from t_in and lit at lit_t. style 'ivory' (grey type on a
    dull plate -> black type on bright ivory, a green left edge) or 'green' (a green tag, black type). (x, y) = centre.
    Plate(x, y, w, h, t_in, lit_t, text, size=None, style='ivory', align='left', pre=None)"""
    z = 28

    def __init__(self, x, y, w, h, t_in, lit_t, text, size=None, style="ivory", rot=0.0, t_out=None, z=None, sfx=True,
                 align="left", pre=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.text, self.style, self.rot = x, y, w, h, lit_t, text, style, rot
        self.size = size or h * 0.56
        self.align, self.pre = align, pre

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 2, self.w * 2, self.h * 4)

    def cues(self):
        return [("pop", self.lit_t, 0.4, {})] if (self.sfx and self.lit_t is not None) else []

    def _sz(self, res):
        return min(self.size, kit.fit(res, self.text, self.w - 110, "cond", 0.05))

    def texts_for_check(self, res):
        sz = self._sz(res)
        w = kit.text_width(res, self.text, sz, "cond", 0.05)
        cx = self.x if self.align == "center" else self.x - self.w / 2 + 60 + w / 2
        return [(self.text, sz, "cond", (cx, self.y + sz * 0.34))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        rad = self.h * 0.12
        c.drawRoundRect(R.makeOffset(10, 16), rad, rad, paint((0, 0, 0), 0.4 * a, blur=12))
        if self.style == "green":
            c.drawRoundRect(R, rad, rad, paint(_mix((60, 90, 72), LAMP, v), a))
            trgb = PRINT
        else:
            c.drawRoundRect(R, rad, rad, paint(_mix((120, 114, 100), IVORY, v), a))
            if v > 0:
                c.drawRoundRect(skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, 24, self.h), 8, 8, paint(LAMP, a * v))
            trgb = _mix((70, 66, 58), PRINT, v)
        c.drawRoundRect(R, rad, rad, paint(CHROME_DK, 0.7 * a, stroke=4))
        sz = self._sz(res)
        txt = self.pre if (self.pre is not None and self.lit_t is not None and t < self.lit_t) else self.text
        if self.align == "center":
            draw_text(c, res, txt, 0, sz * 0.34, sz, "cond", trgb, a, 0.05, "center")
        else:
            draw_text(c, res, txt, -self.w / 2 + 60, sz * 0.34, sz, "cond", trgb, a, 0.05, "left")
        c.restore()


# ====================================================================== marks (copied from L029, recoloured)

class Rule(Item):
    """A straight line that draws on from a to b. dash=(on, off) makes it dashed.
    Rule((x0, y0), (x1, y1), t_in, dur=0.5, width=12, rgb=INK, dash=None)"""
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
    """A bracket drawn on left -> right: a line from x0 to x1 at y with end ticks `tick` long (positive = down).
    Bracket(x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=LAMP)"""
    z = 55

    def __init__(self, x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=LAMP, t_out=None, z=None, sfx=True):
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


class Ring(Item):
    """A plain circle (stroke) drawn on clockwise from 12 o'clock over dur: a mark round a figure.
    Ring(x, y, r, t_in, width=10, rgb=LAMP, dur=0.01, dash=None, ry=None)"""
    z = 20

    def __init__(self, x, y, r, t_in, width=10, rgb=LAMP, dur=0.01, dash=None, ry=None, t_out=None, z=None, sfx=False):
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
    """A loop round a group of things: a ROUNDED RECTANGLE with its own corner radii, drawn on clockwise from the top-left
    over dur. dash=(on, off) makes it a stitched line. Loop(x0, y0, x1, y1, t_in, radii=(tl, tr, br, bl), width=16,
    rgb=LAMP, dur=0.5, dash=None)"""
    z = 20

    def __init__(self, x0, y0, x1, y1, t_in, radii=(100, 100, 100, 100), width=16, rgb=LAMP, dur=0.5, dash=None,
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
    """A green pulse from a point (something lights, a hit lands): two expanding rings. Ping(x, y, t_in, r=260, rings=2)"""
    z = 48

    def __init__(self, x, y, t_in, r=260, rings=2, t_out=None, z=None, sfx=True, rgb=LAMP):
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
    """A drawn tick mark (Teko has no check glyph). Check(x, y, size, t_in, rgb=LAMP, width=None, dur=0.25)"""
    z = 50

    def __init__(self, x, y, size, t_in, rgb=LAMP, width=None, dur=0.25, t_out=None, z=None, sfx=False):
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


# ====================================================================== stage 2 (chapters II-III, 27 Dec 2026)

def _ivory_card(c, R, a, rad=14.0, shadow=True, off=(0.0, 0.0)):
    """an ivory card (the board's ivory texture) with a soft shadow and a thin edge"""
    if shadow:
        c.drawRoundRect(R.makeOffset(22, 34), rad, rad, paint((0, 0, 0), 0.5 * a, blur=26))
    c.save()
    rr = skia.RRect.MakeRectXY(R, rad, rad)
    c.clipRRect(rr, skia.ClipOp.kIntersect, True)
    p = skia.Paint(); p.setAlphaf(clamp(a))
    _tile(c, ivory_tex(), R, 1400.0, p, off=off)
    g = skia.GradientShader.MakeLinear([skia.Point(R.left(), R.top()), skia.Point(R.right(), R.bottom())],
                                       [color((255, 255, 255), 0.14 * a), color((255, 255, 255), 0.0), color((0, 0, 0), 0.08 * a)],
                                       [0.0, 0.5, 1.0])
    gp = skia.Paint(AntiAlias=True); gp.setShader(g); c.drawRect(R, gp)
    c.restore()
    c.drawRoundRect(R, rad, rad, paint(IVORY_DK, 0.9 * a, stroke=4))


HILITE = (172, 234, 194)           # a pale green highlighter band on ivory (black type stays on top)


class DirCard(Item):
    """2A: an exchange DIRECTORY CARD (RECREATION, generic) in a chrome card holder. The card hangs raised until t_slide,
    then drops into the holder (0.45 s, sound 'slide'); its lamp lights when it is seated. `text` (mono) types on between
    type_t0 and type_t1 (a blinking caret before); from green_t the characters from green_from on turn green (LAMP_DEEP).
    header / corner: small mono lines at the card's top; rows: grey body rows (illegible). (x, y) = the seated card's
    centre; w x h = the card. DirCard(x, y, w, h, t_in, t_slide, text, type_t0, type_t1, green_from=None, green_t=None,
    header='', corner='', size=None, lift=240, rows=2, holder=True)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, t_slide, text, type_t0, type_t1, green_from=None, green_t=None, header="",
                 corner="", size=None, lift=240.0, rows=2, holder=True, hsize=86, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_slide, self.text = x, y, w, h, t_slide, text
        self.type_t0, self.type_t1, self.green_from, self.green_t = type_t0, type_t1, green_from, green_t
        self.header, self.corner, self.size, self.lift, self.rows, self.holder = header, corner, size or h * 0.29, lift, rows, holder
        self.hs = hsize

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - self.h / 2 - self.lift - 300, self.w + 600,
                                  self.h + self.lift + 600)

    def cues(self):
        return [("slide", self.t_slide, 0.45, {})] if (self.sfx and self.t_slide is not None) else []

    def _geo(self):
        pad = self.w * 0.055
        L = self.x - self.w / 2 + pad
        top = self.y - self.h / 2
        base = self.y + self.h * 0.10
        return pad, L, top, base

    def texts_for_check(self, res):
        pad, L, top, base = self._geo()
        out = []
        if self.header:
            w = kit.text_width(res, self.header, self.hs, "mono", 0.0)
            out.append((self.header, self.hs, "mono", (L + w / 2, top + self.hs * 1.55)))
        if self.corner:
            w = kit.text_width(res, self.corner, self.hs, "mono", 0.0)
            out.append((self.corner, self.hs, "mono", (self.x + self.w / 2 - pad - w / 2, top + self.hs * 1.55)))
        w = kit.text_width(res, self.text, self.size, "mono", 0.0)
        out.append((self.text, self.size, "mono", (L + w / 2, base)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        u = ease_in_out(ramp(t, self.t_slide, 0.45)) if self.t_slide is not None else 1.0
        dy = -self.lift * (1 - u)
        if u >= 1 and self.t_slide is not None:
            dy += -10 * math.sin(clamp((t - self.t_slide - 0.45) / 0.18) * math.pi)      # a small bounce as it seats
        if self.holder:
            back = skia.Rect.MakeXYWH(x - w / 2 - 34, y - h / 2 - 20, w + 68, h + 54)
            c.drawRoundRect(back.makeOffset(20, 30), 16, 16, paint((0, 0, 0), 0.5 * a, blur=24))
            c.drawRoundRect(back, 16, 16, paint((20, 18, 17), a))      # the holder's back plate (dark Bakelite)
            c.drawRoundRect(back.makeInset(10, 10), 10, 10, paint((40, 37, 34), 0.8 * a, stroke=5))
        R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2 + dy, w, h)
        v_seat = u
        _ivory_card(c, R, a * (0.78 + 0.22 * v_seat), rad=10, shadow=not self.holder, off=(x - w / 2, y - h / 2))
        pad, L, top, base = self._geo()
        top += dy; base += dy
        if self.header:
            draw_text(c, res, self.header, L, top + self.hs * 1.55, self.hs, "mono", PRINT_MUTE, a, 0.0, "left")
        if self.corner:
            draw_text(c, res, self.corner, x + w / 2 - pad, top + self.hs * 1.55, self.hs, "mono", PRINT_MUTE, a, 0.0, "right")
        if self.header or self.corner:
            c.drawLine(L, top + self.hs * 2.0, x + w / 2 - pad, top + self.hs * 2.0, paint(PRINT_MUTE, 0.45 * a, stroke=4))
        # the entry line and the typed address
        q = paint(PRINT_MUTE, 0.55 * a, stroke=5)
        q.setPathEffect(skia.DashPathEffect.Make([18, 12], 0))
        c.drawLine(L, base + self.size * 0.24, x + w / 2 - pad, base + self.size * 0.24, q)
        n_all = len(self.text)
        k = ramp(t, self.type_t0, max(0.01, self.type_t1 - self.type_t0))
        n = int(round(n_all * k))
        cw = kit.text_width(res, "M", self.size, "mono", 0.0)
        g = ramp(t, self.green_t, 0.3) if (self.green_t is not None and self.green_from is not None) else 0.0
        for i in range(n):
            col = _mix(PRINT, LAMP_DEEP, g) if (self.green_from is not None and i >= self.green_from) else PRINT
            draw_text(c, res, self.text[i], L + i * cw, base, self.size, "mono", col, a, 0.0, "left")
        if g > 0:
            gx = L + self.green_from * cw
            c.drawRect(skia.Rect.MakeLTRB(gx - 6, base + self.size * 0.30, L + n_all * cw + 6, base + self.size * 0.36),
                       paint(LAMP_DEEP, a * g))
        if n < n_all and t >= self.t_in:
            blink = 1.0 if (t * 2.2) % 1.0 < 0.6 or (self.type_t0 <= t <= self.type_t1) else 0.0
            c.drawRect(skia.Rect.MakeXYWH(L + n * cw + 4, base - self.size * 0.70, cw * 0.55, self.size * 0.82),
                       paint(PRINT, 0.75 * a * blink))
        for r in range(self.rows):
            ww = (w - 2 * pad) * (0.62 - 0.2 * r)
            c.drawRect(skia.Rect.MakeXYWH(L, base + self.size * 0.62 + r * self.size * 0.34, ww, self.size * 0.09),
                       paint((150, 140, 120), 0.6 * a))
        if self.holder:                       # the holder's front: chrome lips over the card's sides and bottom
            lip = 46.0
            for Rl in (skia.Rect.MakeXYWH(x - w / 2 - 50, y - h / 2 - 20, lip + 20, h + 74),
                       skia.Rect.MakeXYWH(x + w / 2 - lip + 30, y - h / 2 - 20, lip + 20, h + 74),
                       skia.Rect.MakeXYWH(x - w / 2 - 50, y + h / 2 - 26, w + 100, lip + 30)):
                c.drawRoundRect(Rl.makeOffset(10, 16), 10, 10, paint((0, 0, 0), 0.4 * a, blur=12))
                c.drawRoundRect(Rl, 10, 10, _chrome_grad(Rl.left(), Rl.top(), Rl.right(), Rl.bottom(), CHROME, a))
            for (sx, sy) in ((x - w / 2 - 20, y + h / 2 + 12), (x + w / 2 + 20, y + h / 2 + 12)):
                draw_screw(c, sx, sy, 14, a)
            lamp_v = ramp(t, self.t_slide + 0.45, 0.2) if self.t_slide is not None else 1.0
            draw_lamp(c, x, y + h / 2 + 12, 20, lamp_v, a, True)


class LitPath(Item):
    """A call put through the switch: a lit route along a polyline that draws on (green) over dur with a bright pulse
    at its front, then holds at hold_a with a pulse travelling along it every `period` s (a payment moving); t_dim dims it
    to dim_a. LitPath(pts, t_in, dur=0.5, width=14, rgb=LAMP, hold_a=0.9, t_dim=None, dim_a=0.25, period=1.3)"""
    z = 45

    def __init__(self, pts, t_in, dur=0.5, width=14.0, rgb=LAMP, hold_a=0.9, t_dim=None, dim_a=0.25, period=1.3,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.dur, self.wd, self.rgb, self.hold_a, self.t_dim, self.dim_a, self.period = \
            list(pts), dur, width, rgb, hold_a, t_dim, dim_a, period
        p = skia.Path(); p.moveTo(*self.pts[0])
        for q in self.pts[1:]:
            p.lineTo(*q)
        self.path = p
        self.len = skia.PathMeasure(p, False).getLength()

    def bounds(self, res):
        xs = [q[0] for q in self.pts]; ys = [q[1] for q in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 200, min(ys) - 200, max(xs) + 200, max(ys) + 200)

    def cues(self):
        return [("pop", self.t_in + self.dur, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        if u >= 1:
            a *= self.hold_a + (1 - self.hold_a) * (1 - ramp(t, self.t_in + self.dur, 0.4))
        if self.t_dim is not None:
            a *= 1 - (1 - self.dim_a) * ramp(t, self.t_dim, 0.4)
        sub = partial_path(self.path, u)
        c.drawPath(sub, paint(self.rgb, 0.3 * a, stroke=self.wd * 3.2, blur=self.wd * 1.3))
        c.drawPath(sub, paint(self.rgb, a, stroke=self.wd))
        c.drawPath(sub, paint(LAMP_HI, 0.6 * a, stroke=self.wd * 0.35))
        pm = skia.PathMeasure(self.path, False)
        if u < 1:
            pos, _ = pm.getPosTan(self.len * u)
            c.drawCircle(pos.x(), pos.y(), self.wd * 2.2, paint(self.rgb, 0.5 * a, blur=self.wd))
            c.drawCircle(pos.x(), pos.y(), self.wd * 1.1, paint(LAMP_HI, a))
        elif self.period:
            s = ((t - self.t_in - self.dur) % self.period) / self.period
            pos, _ = pm.getPosTan(self.len * s)
            k = math.sin(s * math.pi)
            c.drawCircle(pos.x(), pos.y(), self.wd * 1.9, paint(self.rgb, 0.45 * a * k, blur=self.wd))
            c.drawCircle(pos.x(), pos.y(), self.wd * 0.9, paint(LAMP_HI, 0.9 * a * k))


class PhoneOutline(Item):
    """A GENERIC phone outline (RECREATION: no brand, no app, no screen content but a lamp): an ivory outline round a
    dark screen, a speaker slot and a bar; at lit_t the screen's lamp lights green and its edge glows. (x, y) = centre.
    PhoneOutline(x, y, w, h, t_in, lit_t=None)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, lit_t=None, t_out=None, z=None, sfx=False, lamp=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t = x, y, w, h, lit_t
        self.lamp = lamp                   # (stage 4, optional) False: no lamp in the screen (content drawn on top)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.25) if self.lit_t is not None else 0.0
        x, y, w, h = self.x, self.y, self.w, self.h
        R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        rad = w * 0.16
        c.drawRoundRect(R.makeOffset(w * 0.04, w * 0.06), rad, rad, paint((0, 0, 0), 0.5 * a, blur=w * 0.05))
        c.drawRoundRect(R, rad, rad, paint((16, 15, 14), a))
        c.drawRoundRect(R, rad, rad, paint(_mix(IVORY_DK, IVORY, v), a, stroke=max(4.0, w * 0.035)))
        S = skia.Rect.MakeLTRB(R.left() + w * 0.08, R.top() + h * 0.11, R.right() - w * 0.08, R.bottom() - h * 0.11)
        c.drawRoundRect(S, w * 0.04, w * 0.04, paint((6, 8, 7), a))
        if v > 0:
            c.drawRoundRect(S, w * 0.04, w * 0.04, paint(LAMP, 0.10 * v * a))
            c.drawRoundRect(S, w * 0.04, w * 0.04, paint(LAMP, 0.7 * v * a, stroke=max(3.0, w * 0.015)))
        if self.lamp:
            draw_lamp(c, x, y, w * 0.15, v, a, True)
        c.drawRoundRect(skia.Rect.MakeXYWH(x - w * 0.14, R.top() + h * 0.045, w * 0.28, h * 0.018), 6, 6,
                        paint(_mix(GHOST, IVORY_DK, 0.5), a))
        c.drawRoundRect(skia.Rect.MakeXYWH(x - w * 0.18, R.bottom() - h * 0.06, w * 0.36, h * 0.014), 6, 6,
                        paint(_mix(GHOST, IVORY_DK, 0.5), a))


class PinPad(Item):
    """A GENERIC PIN pad (RECREATION): a row of `dots` PIN dots in a dark window that fill green one by one from lit_t
    (dot_dt apart) over a 3 x 4 grid of round ivory keys (1-9, 0); a key flashes as each dot fills. keys=False: the dots
    window only. (x, y) = the keys' centre (keys=False: the window's centre); pitch = key spacing.
    PinPad(x, y, pitch, t_in, lit_t=None, dots=4, dot_dt=0.12, keys=True)"""
    z = 30
    PRESS = (5, 1, 8, 3, 10, 6)        # which key flashes with each dot (index into the 12 keys; not a real PIN)

    def __init__(self, x, y, pitch, t_in, lit_t=None, dots=4, dot_dt=0.12, keys=True, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.p, self.lit_t, self.dots, self.dot_dt, self.keys = x, y, pitch, lit_t, dots, dot_dt, keys

    def win_y(self):
        return self.y - 2.75 * self.p if self.keys else self.y

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.p * 3, self.y - self.p * 4.5, self.p * 6, self.p * 8)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        p, x = self.p, self.x
        wy = self.win_y()
        ww, wh = p * (0.72 * self.dots + 0.6), p * 0.78
        Wr = skia.Rect.MakeXYWH(x - ww / 2, wy - wh / 2, ww, wh)
        c.drawRoundRect(Wr, wh * 0.25, wh * 0.25, paint((6, 6, 6), a))
        c.drawRoundRect(Wr, wh * 0.25, wh * 0.25, paint(CHROME_DK, a, stroke=6))
        filled = []
        for k in range(self.dots):
            dx = x + (k - (self.dots - 1) / 2) * p * 0.72
            v = ramp(t, self.lit_t + k * self.dot_dt, 0.08) if self.lit_t is not None else 0.0
            filled.append(v)
            c.drawCircle(dx, wy, p * 0.15, paint(GHOST, a, stroke=6))
            if v > 0:
                c.drawCircle(dx, wy, p * 0.26, paint(LAMP, 0.3 * v * a, blur=p * 0.1))
                c.drawCircle(dx, wy, p * 0.15, paint(LAMP, v * a))
        if not self.keys:
            return
        labels = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "", "0", ""]
        for i, s in enumerate(labels):
            cx = x + (i % 3 - 1) * p
            cy = self.y + (i // 3 - 1.5) * p
            fl = 0.0
            for k in range(self.dots):
                if self.lit_t is not None and self.PRESS[k % len(self.PRESS)] == i:
                    fl = max(fl, 1 - ramp(t, self.lit_t + k * self.dot_dt, 0.35)) if t >= self.lit_t + k * self.dot_dt else fl
            if not s:
                c.drawCircle(cx, cy, p * 0.36, paint((40, 38, 35), a))
                continue
            c.drawCircle(cx + p * 0.03, cy + p * 0.05, p * 0.37, paint((0, 0, 0), 0.4 * a, blur=p * 0.05))
            c.drawCircle(cx, cy, p * 0.36, paint(_mix(IVORY_DK, IVORY, 0.3), a))
            if fl > 0:
                c.drawCircle(cx, cy, p * 0.36, paint(LAMP, 0.85 * fl * a))
            draw_text(c, res, s, cx, cy + p * 0.15, p * 0.42, "cond", PRINT, a, 0.0, "center")


class QRSticker(Item):
    """A GENERIC QR sticker (RECREATION / EXAMPLE): an ivory sticker with a random black module pattern and three corner
    squares, crossed by a white band printed EXAMPLE (so it is NOT a real or scannable code); at lit_t a green scan line
    sweeps it once and green corner marks lock on (sound 'pop'). (x, y) = centre; s = the sticker's width (height
    1.12 s). QRSticker(x, y, s, t_in, lit_t=None, n=25, seed=11, label='EXAMPLE')"""
    z = 30

    def __init__(self, x, y, s, t_in, lit_t=None, n=25, seed=11, label="EXAMPLE", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.lit_t, self.n, self.label = x, y, s, lit_t, n, label
        rng = np.random.default_rng(seed)
        g = rng.random((n, n)) < 0.47
        fin = np.zeros((7, 7), bool)
        fin[0, :] = fin[-1, :] = fin[:, 0] = fin[:, -1] = True
        fin[2:5, 2:5] = True
        for (r0, c0) in ((0, 0), (0, n - 7), (n - 7, 0)):
            g[max(0, r0 - 1):r0 + 8, max(0, c0 - 1):c0 + 8] = False
            g[r0:r0 + 7, c0:c0 + 7] = fin
        self.grid = g
        self.code = s * 0.80
        m = self.code / n
        cx0, cy0 = x - self.code / 2, self._ctop()
        path = skia.Path()
        for r in range(n):
            for cc in range(n):
                if g[r, cc]:
                    path.addRect(skia.Rect.MakeXYWH(cx0 + cc * m, cy0 + r * m, m + 0.6, m + 0.6))
        self.path = path

    def _ctop(self):
        return self.y - self.s * 0.56 + self.s * 0.10

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s, self.y - self.s, self.s * 2, self.s * 2)

    def cues(self):
        return [("pop", self.lit_t, 0.35, {})] if (self.sfx and self.lit_t is not None) else []

    def texts_for_check(self, res):
        size = self.s * 0.15
        return [(self.label, size, "cond", (self.x, self._ctop() + self.code / 2 + size * 0.34))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        s, x, y = self.s, self.x, self.y
        R = skia.Rect.MakeXYWH(x - s / 2, y - s * 0.56, s, s * 1.12)
        _ivory_card(c, R, a, rad=s * 0.05, off=(R.left(), R.top()))
        c.drawPath(self.path, paint(PRINT, a))
        ctop = self._ctop()
        size = s * 0.15
        band = skia.Rect.MakeXYWH(x - s * 0.45, ctop + self.code / 2 - size * 0.62, s * 0.9, size * 1.24)
        c.drawRect(band, paint(IVORY, a))
        c.drawRect(band, paint(PRINT, a, stroke=4))
        draw_text(c, res, self.label, x, ctop + self.code / 2 + size * 0.34, size, "cond", PRINT, a, 0.08, "center")
        for k in range(3):                     # grey body rows under the code (a generic sticker's small print)
            ww = s * (0.62 - 0.16 * k)
            c.drawRect(skia.Rect.MakeXYWH(x - ww / 2, ctop + self.code + s * 0.05 + k * s * 0.035, ww, s * 0.014),
                       paint((150, 140, 120), 0.6 * a))
        if self.lit_t is None:
            return
        v = ramp(t, self.lit_t, 0.2)
        if v > 0:
            L, T_, Rr, B = x - self.code / 2 - 24, ctop - 24, x + self.code / 2 + 24, ctop + self.code + 24
            k_ = self.code * 0.16
            pp = paint(LAMP, a * v, stroke=max(8.0, s * 0.02))
            for (cx_, cy_, sx, sy) in ((L, T_, 1, 1), (Rr, T_, -1, 1), (L, B, 1, -1), (Rr, B, -1, -1)):
                c.drawLine(cx_, cy_, cx_ + sx * k_, cy_, pp)
                c.drawLine(cx_, cy_, cx_, cy_ + sy * k_, pp)
            sw = ramp(t, self.lit_t, 0.7)
            if 0 < sw < 1:
                yy = ctop + self.code * sw
                c.drawRect(skia.Rect.MakeLTRB(L, yy - 6, Rr, yy + 6), paint(LAMP, 0.9 * a, blur=10))


class FaceOutline(Item):
    """A GENERIC face outline (no features, no real person): a head and shoulders drawn as ivory strokes; at lit_t four
    green corner marks lock on round the head and a scan line passes once. (x, y) = centre; h = height.
    FaceOutline(x, y, h, t_in, lit_t=None)"""
    z = 30

    def __init__(self, x, y, h, t_in, lit_t=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.h, self.lit_t = x, y, h, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.h, self.y - self.h, self.h * 2, self.h * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, h = self.x, self.y, self.h
        v = ramp(t, self.lit_t, 0.25) if self.lit_t is not None else 0.0
        col = _mix(IVORY_DK, IVORY, v)
        hy = y - h * 0.16
        c.drawOval(skia.Rect.MakeLTRB(x - h * 0.17, hy - h * 0.23, x + h * 0.17, hy + h * 0.23), paint(col, a, stroke=h * 0.022))
        sh = skia.Path()
        sh.moveTo(x - h * 0.40, y + h * 0.48)
        sh.cubicTo(x - h * 0.38, y + h * 0.20, x - h * 0.22, y + h * 0.14, x - h * 0.08, y + h * 0.12)
        sh.moveTo(x + h * 0.40, y + h * 0.48)
        sh.cubicTo(x + h * 0.38, y + h * 0.20, x + h * 0.22, y + h * 0.14, x + h * 0.08, y + h * 0.12)
        c.drawPath(sh, paint(col, a, stroke=h * 0.022))
        L, T_, Rr, B = x - h * 0.30, hy - h * 0.34, x + h * 0.30, hy + h * 0.34
        k_ = h * 0.10
        pp = paint(_mix(GHOST, LAMP, v), a, stroke=h * 0.02)
        for (cx_, cy_, sx, sy) in ((L, T_, 1, 1), (Rr, T_, -1, 1), (L, B, 1, -1), (Rr, B, -1, -1)):
            c.drawLine(cx_, cy_, cx_ + sx * k_, cy_, pp)
            c.drawLine(cx_, cy_, cx_, cy_ + sy * k_, pp)
        if self.lit_t is not None:
            sw = ramp(t, self.lit_t, 0.6)
            if 0 < sw < 1:
                yy = T_ + (B - T_) * sw
                c.drawRect(skia.Rect.MakeLTRB(L, yy - 5, Rr, yy + 5), paint(LAMP, 0.9 * a, blur=9))


class Breaker(Item):
    """A breaker on the exchange's fuse panel: a black Bakelite block in a chrome frame with a chrome lever, ON engraved
    above and OFF below; at trip_t the lever snaps from ON to OFF (a short white spark, a shake; sound 'stamp').
    (x, y) = centre; h = height (width 0.46 h). Breaker(x, y, h, t_in, trip_t)"""
    z = 32

    def __init__(self, x, y, h, t_in, trip_t, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.h, self.trip_t = x, y, h, trip_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.h, self.y - self.h, self.h * 2, self.h * 2)

    def cues(self):
        return [("stamp", self.trip_t, 0.6, {})] if self.sfx else []

    def shakes(self):
        return [(self.trip_t + 0.02, 6, 0.25)]

    def texts_for_check(self, res):
        sz = self.h * 0.12
        return [("ON", sz, "cond", (self.x, self.y - self.h * 0.36)), ("OFF", sz, "cond", (self.x, self.y + self.h * 0.44))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, h = self.x, self.y, self.h
        w = h * 0.46
        R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        c.drawRoundRect(R.makeOffset(16, 26), 24, 24, paint((0, 0, 0), 0.5 * a, blur=22))
        c.drawRoundRect(R.makeOutset(26, 26), 30, 30, _chrome_grad(R.left(), R.top(), R.right(), R.bottom(), CHROME, a))
        c.drawRoundRect(R, 20, 20, paint((20, 18, 17), a))
        for (sx, sy) in ((R.left() + 30, R.top() + 30), (R.right() - 30, R.top() + 30), (R.left() + 30, R.bottom() - 30),
                         (R.right() - 30, R.bottom() - 30)):
            draw_screw(c, sx, sy, 12, a)
        off = ramp(t, self.trip_t, 0.12)
        sz = h * 0.12
        draw_text(c, res, "ON", x, y - h * 0.36, sz, "cond", _mix(INK, DIMTXT, off), a, 0.08, "center")
        draw_text(c, res, "OFF", x, y + h * 0.44, sz, "cond", _mix(DIMTXT, INK, off), a, 0.08, "center")
        slot = skia.Rect.MakeXYWH(x - w * 0.16, y - h * 0.24, w * 0.32, h * 0.48)
        c.drawRoundRect(slot, 12, 12, paint((4, 4, 4), a))
        ang = -1.0 + 2.0 * (ease_out_back(off) if off < 1 else 1.0)       # -1 up (ON) .. +1 down (OFF)
        L_ = h * 0.30
        ex, ey = x, y + ang * L_ * 0.82
        c.drawLine(x, y, ex, ey, paint(CHROME, a, stroke=w * 0.14))
        c.drawRoundRect(skia.Rect.MakeXYWH(ex - w * 0.24, ey - h * 0.05, w * 0.48, h * 0.10), 14, 14, paint((10, 10, 10), a))
        c.drawRoundRect(skia.Rect.MakeXYWH(ex - w * 0.2, ey - h * 0.04, w * 0.4, h * 0.025), 8, 8, paint((110, 104, 96), 0.6 * a))
        c.drawCircle(x, y, w * 0.07, paint(CHROME_DK, a))
        sp = ramp(t, self.trip_t, 0.3)
        if 0 < sp < 1:
            fl = (1 - sp) ** 2
            p = paint((255, 250, 235), 0.9 * fl * a, blur=h * 0.06); p.setBlendMode(skia.BlendMode.kScreen)
            c.drawCircle(x, y + h * 0.1, h * 0.22 * (0.6 + sp), p)


class QuoteCard(Item):
    """A typed quote card (a RECREATION of published words: only words the source wrote) under the lamp: an ivory card
    with a chrome clip, a small mono header, the quote's lines in mono (wrapped by the caller), each highlighted with a
    pale green band at its own time (hi = [(line_index, t), ...], swept left -> right), a small footer. (x, y) = centre;
    w x h; rot (degrees). QuoteCard(x, y, w, h, t_in, lines, size=100, header='', footer='', hi=(), rot=0, lead=1.42)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, lines, size=100, header="", footer="", hi=(), rot=0.0, lead=1.42, hsize=86,
                 t_out=None, z=None, sfx=True, hi_dur=0.35, top_pad=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.size = x, y, w, h, list(lines), size
        self.header, self.footer, self.hi, self.rot, self.lead, self.hs, self.hi_dur = header, footer, list(hi), rot, lead, hsize, hi_dur
        self.top_pad = top_pad if top_pad is not None else (hsize * 2.6 + size * 1.25 if header else size * 1.4)

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - m, self.y - m, 2 * m, 2 * m)

    def cues(self):
        return [("pencil", t, 0.3, {}) for (_, t) in self.hi] if self.sfx else []

    def _geo(self):
        pad = self.w * 0.06
        return -self.w / 2 + pad, -self.h / 2

    def line_y(self, i):
        L, top = self._geo()
        return top + self.top_pad + i * self.lead * self.size

    def texts_for_check(self, res):
        L, top = self._geo()
        out = []
        if self.header:
            w = kit.text_width(res, self.header, self.hs, "mono", 0.0)
            out.append((self.header, self.hs, "mono", (self.x + L + w / 2, self.y + top + self.hs * 1.7)))
        for i, s in enumerate(self.lines):
            w = kit.text_width(res, s, self.size, "mono", 0.0)
            out.append((s, self.size, "mono", (self.x + L + w / 2, self.y + self.line_y(i))))
        if self.footer:
            w = kit.text_width(res, self.footer, self.hs, "mono", 0.0)
            out.append((self.footer, self.hs, "mono", (self.x + L + w / 2, self.y + self.h / 2 - self.hs * 0.9)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        _ivory_card(c, R, a, rad=8, off=(self.x - self.w / 2, self.y - self.h / 2))
        L, top = self._geo()
        if self.header:
            draw_text(c, res, self.header, L, top + self.hs * 1.7, self.hs, "mono", PRINT_MUTE, a, 0.0, "left")
            c.drawLine(L, top + self.hs * 2.2, self.w / 2 - self.w * 0.06, top + self.hs * 2.2, paint(PRINT_MUTE, 0.45 * a, stroke=4))
        his = {}
        for (i, th) in self.hi:
            his[i] = th
        for i, s in enumerate(self.lines):
            yb = self.line_y(i)
            if i in his:
                u = ease_in_out(ramp(t, his[i], self.hi_dur))
                if u > 0:
                    wl = kit.text_width(res, s.rstrip(), self.size, "mono", 0.0)
                    c.drawRect(skia.Rect.MakeLTRB(L - 14, yb - self.size * 0.80, L - 14 + (wl + 28) * u, yb + self.size * 0.22),
                               paint(HILITE, 0.95 * a))
            draw_text(c, res, s, L, yb, self.size, "mono", PRINT, a, 0.0, "left")
        if self.footer:
            draw_text(c, res, self.footer, L, self.h / 2 - self.hs * 0.9, self.hs, "mono", PRINT_MUTE, a, 0.0, "left")
        # a chrome clip at the top edge
        cx_ = self.w / 2 - self.w * 0.16
        clip = skia.Rect.MakeXYWH(cx_ - 50, -self.h / 2 - 70, 100, 200)
        c.drawRoundRect(clip.makeOffset(8, 12), 40, 40, paint((0, 0, 0), 0.35 * a, blur=10))
        c.drawRoundRect(clip, 40, 40, paint(CHROME, a, stroke=16))
        c.restore()


class DayTiles(Item):
    """A calendar strip: ivory day tiles in a row (a label each, e.g. '25'), a lamp cap over every tile, month names
    above their first tile. run=(k0, k1, t0, t1): the lamps of tiles k0..k1 light green one by one between t0 and t1;
    hi=[(k, t)]: tile k turns green (LAMP fill, black type) at t. (x, y) = the FIRST tile's centre; pitch; tile tw x th.
    DayTiles(x, y, pitch, tw, th, t_in, labels, months=(), run=None, hi=())"""
    z = 28

    def __init__(self, x, y, pitch, tw, th, t_in, labels, months=(), run=None, hi=(), msize=100, t_out=None, z=None,
                 sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.p, self.tw, self.th, self.labels = x, y, pitch, tw, th, list(labels)
        self.months, self.run, self.hi, self.msize = list(months), run, list(hi), msize

    def lamp_y(self):
        return self.y - self.th / 2 - 62

    def month_y(self):
        return self.lamp_y() - 70

    def tile_x(self, k):
        return self.x + k * self.p

    def bounds(self, res):
        n = len(self.labels)
        return skia.Rect.MakeLTRB(self.x - self.p, self.month_y() - 300, self.x + n * self.p, self.y + self.th + 100)

    def texts_for_check(self, res):
        out = []
        for (k, s) in self.months:
            w = kit.text_width(res, s, self.msize, "cond", 0.06)
            out.append((s, self.msize, "cond", (self.tile_x(k) - self.tw / 2 + w / 2, self.month_y())))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        his = dict(self.hi)
        n = len(self.labels)
        for k, s in enumerate(self.labels):
            cx = self.tile_x(k)
            R = skia.Rect.MakeXYWH(cx - self.tw / 2, self.y - self.th / 2, self.tw, self.th)
            v = ramp(t, his[k], 0.25) if k in his else 0.0
            c.drawRect(R.makeOffset(8, 12), paint((0, 0, 0), 0.4 * a, blur=10))
            c.drawRect(R, paint(_mix(IVORY_DK, LAMP, v), a))
            c.drawRect(R, paint(CHROME_DK, 0.7 * a, stroke=4))
            draw_text(c, res, s, cx, self.y + self.th * 0.2, self.th * 0.52, "cond", PRINT, a, 0.02, "center")
            lv = 0.0
            if self.run is not None:
                k0, k1, t0, t1 = self.run
                if k0 <= k <= k1:
                    tk = t0 + (t1 - t0) * (k - k0) / max(1, k1 - k0)
                    lv = ramp(t, tk, 0.08)
            lv = max(lv, v)
            draw_lamp(c, cx, self.lamp_y(), 24, lv, a, True)
        for (k, s) in self.months:
            draw_text(c, res, s, self.tile_x(k) - self.tw / 2, self.month_y(), self.msize, "cond", MUTE, a, 0.06, "left")


# ====================================================================== stage 3 (chapters IV-V, 27 Dec 2026)

def _pts(xs, ys):
    return [skia.Point(float(px), float(py)) for px, py in zip(xs, ys)]


def _lamp_pts(c, pts, r, a, k, rgb=LAMP, glow=True, hot=True):
    """lit lamps at pts (skia Points), radius r (world), alpha a; k = screen scale"""
    if not pts or a <= 0:
        return
    if glow:
        gl = paint(rgb, 0.24 * a, stroke=r * 4.0, blur=r * 1.1); gl.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPoints(skia.Canvas.kPoints_PointMode, pts, gl)
    p = paint(rgb, a, stroke=r * 2.0); p.setStrokeCap(skia.Paint.kRound_Cap)
    c.drawPoints(skia.Canvas.kPoints_PointMode, pts, p)
    if hot and r * k > 2.0:
        q = paint(LAMP_HI if rgb == LAMP else _mix(rgb, (255, 255, 255), 0.55), 0.8 * a, stroke=r * 0.9)
        q.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPoints(skia.Canvas.kPoints_PointMode, pts, q)


def _off_pts(c, pts, r, a, k, off_a=0.9):
    if not pts or a <= 0:
        return
    p = paint(LAMP_OFF, off_a * a, stroke=r * 2.0); p.setStrokeCap(skia.Paint.kRound_Cap)
    c.drawPoints(skia.Canvas.kPoints_PointMode, pts, p)


class CurveColumns(Item):
    """4A: THE CURVE: one lamp column for every month that has a figure, x by DATE (slot = months since the first
    month), each column `w` lamps wide, filled bottom-up to its value in lamps (ONE LAMP = one stated unit; the last lamp
    lit in part for a fraction). Unlit lamps are drawn as dim caps, so the curve's shape is laid out from t_in; front(t)
    = the time front (a slot index, float): a column fills as the front passes it (fill over `lag` slots), a bright lead
    lamp riding the top of the column that is filling. A chrome axis under the columns with a tick each January;
    `marks` = slots that get a small ivory dot under the axis (e.g. months whose figure is AS REPORTED).
    (x0, base) = the centre of slot 0's bottom lamp row. CurveColumns(x0, base, slot_w, pitch_x, pitch_y, r, t_in,
    slots, lamps, front, w=2, jan=(), marks=(), lag=2.5, axis=True)"""
    z = 22

    def __init__(self, x0, base, slot_w, pitch_x, pitch_y, r, t_in, slots, lamps, front, w=2, jan=(), marks=(),
                 lag=2.5, axis=True, nslot=None, t_out=None, z=None, sfx=False, glow=True, mark_shape="dot", mark_dy=44.0,
                 axis_dash=None, axis_hole=None):
        super().__init__(t_in, t_out, z, sfx)
        # (stage 4, optional; defaults unchanged) mark_shape 'tri': the marks are small up-pointing triangles (a mark of
        # their own, keyed at the axis); axis_dash=(xa, xb): the axis is dashed there (months without a figure);
        # axis_hole=(xa, xb): the axis is not drawn there (a label sits in the break)
        self.mark_shape, self.mark_dy, self.axis_dash, self.axis_hole = mark_shape, mark_dy, axis_dash, axis_hole
        self.x0, self.base, self.sw, self.px, self.py, self.r = x0, base, slot_w, pitch_x, pitch_y, r
        self.slots, self.lamps, self.front, self.w, self.jan, self.marks, self.lag = list(slots), list(lamps), front, w, list(jan), list(marks), lag
        self.axis, self.glow = axis, glow
        self.nslot = nslot if nslot is not None else max(self.slots) + 1
        self.cols = []                       # per column: (slot, lamps, [Points bottom-up], n_full, frac)
        for s, n in zip(self.slots, self.lamps):
            cnt = int(math.ceil(n - 1e-9))
            idx = np.arange(cnt)
            xs = self.slot_x(s) + ((idx % w) - (w - 1) / 2) * pitch_x
            ys = base - (idx // w) * pitch_y
            self.cols.append((s, n, _pts(xs, ys)))

    def slot_x(self, s):
        return self.x0 + s * self.sw

    def top_y(self, n):
        """the centre y of the top lamp of a column of n lamps"""
        return self.base - (max(1, math.ceil(n - 1e-9)) - 1) // self.w * self.py

    def bounds(self, res):
        top = min(self.top_y(n) for n in self.lamps) - 200
        return skia.Rect.MakeLTRB(self.x0 - 300, top, self.slot_x(self.nslot) + 300, self.base + 300)

    def fill(self, s, t):
        f = self.front(t) if callable(self.front) else self.front
        return clamp((f - (s - self.lag)) / self.lag)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = res.screen_scale
        r = self.r
        if self.axis:
            y = self.base + self.r + 16
            xa_, xb_ = self.x0 - self.sw, self.slot_x(self.nslot - 1) + self.sw
            segs = [(xa_, xb_, False)]
            for rng, dash in ((self.axis_dash, True), (self.axis_hole, None)):
                if rng is None:
                    continue
                out_ = []
                for (s0, s1, d0) in segs:
                    if rng[1] <= s0 or rng[0] >= s1:
                        out_.append((s0, s1, d0)); continue
                    if rng[0] > s0:
                        out_.append((s0, rng[0], d0))
                    if dash:
                        out_.append((max(s0, rng[0]), min(s1, rng[1]), True))
                    if rng[1] < s1:
                        out_.append((rng[1], s1, d0))
                segs = out_
            for (s0, s1, d0) in segs:
                p_ = paint(CHROME_DK, a * (0.8 if d0 else 1.0), stroke=6)
                if d0:
                    p_.setPathEffect(skia.DashPathEffect.Make([22.0, 16.0], 0))
                c.drawLine(s0, y, s1, y, p_)
            for s in self.jan:
                if self.axis_hole is not None and self.axis_hole[0] < self.slot_x(s) < self.axis_hole[1]:
                    continue                             # (no tick where the axis is broken)
                c.drawLine(self.slot_x(s), y, self.slot_x(s), y + 36, paint(CHROME_DK, a, stroke=5))
            if self.marks and self.mark_shape == "tri":
                tp = paint(IVORY_DK, 0.95 * a)
                for s in self.marks:
                    mx_, my_ = self.slot_x(s), y + self.mark_dy
                    tri = skia.Path(); tri.moveTo(mx_, my_ - 9); tri.lineTo(mx_ + 9, my_ + 7); tri.lineTo(mx_ - 9, my_ + 7)
                    tri.close(); c.drawPath(tri, tp)
            elif self.marks:
                c.drawPoints(skia.Canvas.kPoints_PointMode, _pts([self.slot_x(s) for s in self.marks],
                                                                [y + self.mark_dy] * len(self.marks)),
                             _round(paint(IVORY_DK, 0.9 * a, stroke=13)))
        lead = None
        for (s, n, pts) in self.cols:
            u = self.fill(s, t)
            lit = n * u
            nl = int(lit)
            frac = lit - nl
            _off_pts(c, pts[nl + (1 if frac > 0 else 0):], r, a, k)
            if nl > 0:
                _lamp_pts(c, pts[:nl], r, a, k, glow=self.glow)
            if frac > 0.002 and nl < len(pts):
                _lamp_pts(c, [pts[nl]], r, a * frac, k, glow=self.glow)
            if 0.0 < u < 1.0 and pts:
                lead = pts[min(len(pts) - 1, nl)]
        if lead is not None:
            c.drawCircle(lead.x(), lead.y(), r * 5.0, paint(LAMP, 0.35 * a, blur=r * 2.5))
            c.drawCircle(lead.x(), lead.y(), r * 1.5, paint(LAMP_HI, a))


def _round(p):
    p.setStrokeCap(skia.Paint.kRound_Cap)
    return p


class FieldRows(Item):
    """A very big lamp field (thousands of lamps: 4C's 24,162) with its points cached by row: lit(t) = how many are
    lit, in row order (left -> right, top -> bottom). No glow (too many). (x, y) = the TOP-LEFT lamp's centre.
    FieldRows(x, y, cols, rows, pitch, t_in, n, lit=0.0, r=None, rgb=LAMP)"""
    z = 22

    def __init__(self, x, y, cols, rows, pitch, t_in, n, lit=0.0, r=None, rgb=LAMP, t_out=None, z=None, sfx=False,
                 frame=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.rows, self.pitch, self.n, self.lit = x, y, cols, rows, pitch, n, lit
        self.r, self.rgb, self.frame = r or pitch * 0.34, rgb, frame
        self.row_pts = []
        for rr in range(rows):
            m = min(cols, n - rr * cols)
            if m <= 0:
                break
            xs = x + np.arange(m) * pitch
            self.row_pts.append(_pts(xs, np.full(m, y + rr * pitch)))

    def width(self):
        return (self.cols - 1) * self.pitch

    def height(self):
        return (self.rows - 1) * self.pitch

    def bounds(self, res):
        m = self.pitch * 3
        return skia.Rect.MakeLTRB(self.x - m, self.y - m, self.x + self.width() + m, self.y + self.height() + m)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = res.screen_scale
        lit = clamp(self.lit(t) if callable(self.lit) else self.lit, 0.0, float(self.n))
        if self.frame:
            m = self.pitch * 2.2
            R = skia.Rect.MakeLTRB(self.x - m, self.y - m, self.x + self.width() + m, self.y + self.height() + m)
            c.drawRoundRect(R, m * 0.4, m * 0.4, paint((6, 6, 6), 0.8 * a))
            c.drawRoundRect(R, m * 0.4, m * 0.4, paint(CHROME_DK, 0.7 * a, stroke=max(2.0, 1.0 / max(k, 1e-6))))
        nl = int(lit)
        full_rows, rem = divmod(nl, self.cols)
        on = paint(self.rgb, a, stroke=self.r * 2.0); on.setStrokeCap(skia.Paint.kRound_Cap)
        off = paint(LAMP_OFF, 0.9 * a, stroke=self.r * 2.0); off.setStrokeCap(skia.Paint.kRound_Cap)
        hot = paint(LAMP_HI, 0.55 * a, stroke=self.r * 0.9); hot.setStrokeCap(skia.Paint.kRound_Cap)
        for i, pts in enumerate(self.row_pts):
            if i < full_rows:
                c.drawPoints(skia.Canvas.kPoints_PointMode, pts, on)
                if self.r * k > 2.0:
                    c.drawPoints(skia.Canvas.kPoints_PointMode, pts, hot)
            elif i == full_rows and rem > 0:
                c.drawPoints(skia.Canvas.kPoints_PointMode, pts[:rem], on)
                c.drawPoints(skia.Canvas.kPoints_PointMode, pts[rem:], off)
            else:
                c.drawPoints(skia.Canvas.kPoints_PointMode, pts, off)


class Loupe(Item):
    """A chrome LOUPE (a magnifier on a short handle) over a corner of a lamp field: a small square marks the region at
    src (world point: the field's first lamp), two thin lines run from it to the lens, and inside the lens the region
    is drawn big: cols x rows lamps at pitch_in, lit(t) of them lit (row order, the last in part). (x, y) = the lens
    centre, r its radius. Loupe(x, y, r, t_in, src, src_pitch, cols, rows, pitch_in, lit=0.0, lamp_r=None)"""
    z = 46

    def __init__(self, x, y, r, t_in, src, src_pitch, cols, rows, pitch_in, lit=0.0, lamp_r=None, rgb=LAMP,
                 t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.src, self.sp = x, y, r, src, src_pitch
        self.cols, self.rows, self.pin, self.lit, self.lr, self.rgb = cols, rows, pitch_in, lit, lamp_r or pitch_in * 0.33, rgb

    def bounds(self, res):
        R = self.r * 1.9
        sx, sy = self.src
        return skia.Rect.MakeLTRB(min(self.x - R, sx - 200), min(self.y - R, sy - 200), max(self.x + R, sx + 200),
                                  max(self.y + R, sy + 200))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = res.screen_scale
        x, y, r = self.x, self.y, self.r
        sx, sy = self.src
        half = self.sp * 0.5
        box = skia.Rect.MakeLTRB(sx - half, sy - half, sx + (self.cols - 0.5) * self.sp, sy + (self.rows - 0.5) * self.sp)
        # lines from the marked region to the lens (tangents, roughly)
        ln = paint(CHROME, 0.55 * a, stroke=5)
        ang = math.atan2(y - box.centerY(), x - box.centerX())
        for sgn in (1, -1):
            px, py = x + math.cos(ang + math.pi / 2 * sgn) * r, y + math.sin(ang + math.pi / 2 * sgn) * r
            qx = box.left() if px < box.centerX() else box.right()
            qy = box.top() if py < box.centerY() else box.bottom()
            c.drawLine(qx, qy, px, py, ln)
        c.drawRect(box.makeOutset(10, 10), paint(CHROME, 0.8 * a, stroke=6))
        # the handle
        hx, hy = x + math.cos(math.radians(135)) * r * 1.05, y + math.sin(math.radians(135)) * r * 1.05
        ex, ey = x + math.cos(math.radians(135)) * r * 1.75, y + math.sin(math.radians(135)) * r * 1.75
        c.drawLine(hx + 10, hy + 14, ex + 10, ey + 14, paint((0, 0, 0), 0.4 * a, stroke=r * 0.2, blur=10))
        hp = paint((26, 22, 20), a, stroke=r * 0.18); hp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(hx, hy, ex, ey, hp)
        hq = paint(BAKE_HI, 0.8 * a, stroke=r * 0.05); hq.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(hx - 6, hy - 6, ex - 6, ey - 6, hq)
        # the lens: a chrome ring, a dark face, the magnified lamps
        c.drawCircle(x + r * 0.06, y + r * 0.09, r * 1.08, paint((0, 0, 0), 0.5 * a, blur=r * 0.08))
        c.drawCircle(x, y, r * 1.08, _chrome_grad(x - r, y - r, x + r, y + r, CHROME, a))
        c.drawCircle(x, y, r, paint((8, 8, 7), a))
        c.save()
        clip = skia.Path(); clip.addCircle(x, y, r * 0.98)
        c.clipPath(clip, skia.ClipOp.kIntersect, True)
        x0 = x - (self.cols - 1) * self.pin / 2
        y0 = y - (self.rows - 1) * self.pin / 2
        lit = clamp(self.lit(t) if callable(self.lit) else self.lit, 0.0, float(self.cols * self.rows))
        nl = int(lit); frac = lit - nl
        allp = [skia.Point(x0 + (i % self.cols) * self.pin, y0 + (i // self.cols) * self.pin)
                for i in range(self.cols * self.rows)]
        _off_pts(c, allp[nl + (1 if frac > 0 else 0):], self.lr, a, k)
        _lamp_pts(c, allp[:nl], self.lr, a, k, self.rgb)
        if frac > 0:
            _lamp_pts(c, [allp[nl]], self.lr, a * frac, k, self.rgb)
        g = skia.GradientShader.MakeLinear([skia.Point(x - r, y - r), skia.Point(x + r, y + r)],
                                           [color((255, 255, 255), 0.16 * a), color((255, 255, 255), 0.0),
                                            color((255, 255, 255), 0.0)], [0.0, 0.45, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g); c.drawCircle(x, y, r, gp)
        c.restore()
        c.drawCircle(x, y, r, paint(CHROME_DK, a, stroke=6))


class JackGrid(Item):
    """A panel of many small jacks (one jack = one unit, e.g. one bank): cols x rows brass-ringed jacks with a lamp cap
    above each; lit(t) of them light green in row order. (x, y) = the TOP-LEFT jack's centre.
    JackGrid(x, y, cols, rows, pitch, t_in, lit=0.0, n=None)"""
    z = 24

    def __init__(self, x, y, cols, rows, pitch, t_in, lit=0.0, n=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.rows, self.p, self.lit = x, y, cols, rows, pitch, lit
        self.n = n if n is not None else cols * rows
        idx = np.arange(self.n)
        self.jx, self.jy = x + (idx % cols) * pitch, y + (idx // cols) * pitch
        self.jack_pts = _pts(self.jx, self.jy + pitch * 0.12)
        self.lamp_pts = _pts(self.jx, self.jy - pitch * 0.26)

    def bounds(self, res):
        m = self.p * 2
        return skia.Rect.MakeLTRB(self.x - m, self.y - m, self.x + (self.cols - 1) * self.p + m, self.y + (self.rows - 1) * self.p + m)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = res.screen_scale
        p = self.p
        m = p * 0.7
        R = skia.Rect.MakeLTRB(self.x - m, self.y - m, self.x + (self.cols - 1) * p + m, self.y + (self.rows - 1) * p + m)
        c.drawRoundRect(R, m * 0.4, m * 0.4, paint((8, 8, 7), 0.85 * a))
        c.drawRoundRect(R, m * 0.4, m * 0.4, paint(CHROME_DK, 0.7 * a, stroke=4))
        rj = p * 0.20
        c.drawPoints(skia.Canvas.kPoints_PointMode, self.jack_pts, _round(paint(BRASS_DK, a, stroke=rj * 2.0)))
        c.drawPoints(skia.Canvas.kPoints_PointMode, self.jack_pts, _round(paint((4, 4, 4), a, stroke=rj * 1.1)))
        lit = clamp(self.lit(t) if callable(self.lit) else self.lit, 0.0, float(self.n))
        nl = int(lit)
        rl = p * 0.13
        _off_pts(c, self.lamp_pts[nl:], rl, a, k)
        _lamp_pts(c, self.lamp_pts[:nl], rl, a, k)


class LampTray(Item):
    """A lamp TRAY: a chrome-rimmed Bakelite strip holding n lamps in a row (pitch apart); lit(t) of them lit (left ->
    right, the last in part), in rgb; from t2 the lit lamps cross-fade to rgb2 over 0.4 s (e.g. ivory -> green).
    (x, y) = the FIRST lamp's centre. LampTray(x, y, n, pitch, t_in, lit=0.0, r=None, rgb=LAMP, rgb2=None, t2=None)"""
    z = 24

    def __init__(self, x, y, n, pitch, t_in, lit=0.0, r=None, rgb=LAMP, rgb2=None, t2=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.p, self.lit, self.r = x, y, n, pitch, lit, r or pitch * 0.33
        self.rgb, self.rgb2, self.t2 = rgb, rgb2, t2
        self.pts = _pts(x + np.arange(n) * pitch, np.full(n, y))

    def right(self):
        return self.x + (self.n - 1) * self.p

    def bounds(self, res):
        m = self.p * 1.5
        return skia.Rect.MakeLTRB(self.x - m, self.y - m, self.right() + m, self.y + m)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k = res.screen_scale
        m = self.p * 0.62
        R = skia.Rect.MakeLTRB(self.x - m, self.y - m, self.right() + m, self.y + m)
        c.drawRoundRect(R.makeOffset(8, 12), m * 0.4, m * 0.4, paint((0, 0, 0), 0.45 * a, blur=10))
        c.drawRoundRect(R.makeOutset(10, 10), m * 0.45, m * 0.45, _chrome_grad(R.left(), R.top(), R.left(), R.bottom(), CHROME, a))
        c.drawRoundRect(R, m * 0.4, m * 0.4, paint((10, 9, 8), a))
        for sx in (R.left() + m * 0.35, R.right() - m * 0.35):
            draw_screw(c, sx, self.y, m * 0.16, a)
        lit = clamp(self.lit(t) if callable(self.lit) else self.lit, 0.0, float(self.n))
        nl = int(lit); frac = lit - nl
        rgb = self.rgb
        if self.rgb2 is not None and self.t2 is not None:
            rgb = _mix(self.rgb, self.rgb2, ramp(t, self.t2, 0.4))
        _off_pts(c, self.pts[nl + (1 if frac > 0 else 0):], self.r, a, k)
        _lamp_pts(c, self.pts[:nl], self.r, a, k, rgb)
        if frac > 0:
            _lamp_pts(c, [self.pts[nl]], self.r, a * frac, k, rgb)


class StatusPlate(Item):
    """A STATUS plate under glass: a black enamel plate in a chrome frame with four screws and a glass glint, ivory
    type: lines[0] big, the rest small (built from a constant, e.g. facts.FEE_STATUS_S: never typed by hand). It drops
    in at t_in from `drop` px above (0.3 s, a small bounce; sound 'stamp'). (x, y) = centre.
    StatusPlate(x, y, w, h, t_in, lines, size=150, size2=90, drop=160)"""
    z = 36

    def __init__(self, x, y, w, h, t_in, lines, size=150, size2=90, drop=160.0, t_out=None, z=None, sfx=True, stack=False,
                 size3=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.size, self.size2, self.drop = x, y, w, h, list(lines), size, size2, drop
        # (stage 4, optional) stack=True: lines[1:] each on its own row (lines[1] at size2 in ivory, the rest at size3 grey)
        self.stack, self.size3 = stack, size3 or size2

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h - self.drop, self.w * 2, self.h * 2 + self.drop)

    def cues(self):
        return [("stamp", self.t_in + 0.28, 0.5, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.3, 3, 0.18)]

    def _rows(self, res):
        """(stack=True) [(text, size, rgb, y)] for every line, centred on the plate"""
        sz = [min(self.size, kit.fit(res, self.lines[0], self.w - 180, "cond", 0.06))]
        for i, ln in enumerate(self.lines[1:]):
            cap = self.size2 if i == 0 else self.size3
            sz.append(min(cap, kit.fit(res, ln, self.w - 180, "cond", 0.07)))
        gaps = [s_ * 0.62 for s_ in sz[1:]]
        tot = sum(s_ * 0.64 for s_ in sz) + sum(gaps)
        y = self.y - tot / 2
        out = []
        for i, (ln, s_) in enumerate(zip(self.lines, sz)):
            if i:
                y += gaps[i - 1]
            y += s_ * 0.64
            out.append((ln, s_, INK if i < 2 else MUTE, y))
        return out

    def _sizes(self, res):
        s1 = min(self.size, kit.fit(res, self.lines[0], self.w - 180, "cond", 0.06))
        s2 = min(self.size2, kit.fit(res, "  ".join(self.lines[1:]), self.w - 180, "cond", 0.08)) if len(self.lines) > 1 else 0
        return s1, s2

    def _ys(self, res):
        s1, s2 = self._sizes(res)
        if len(self.lines) == 1:
            return [self.y + s1 * 0.32], s1, s2
        gap = s2 * 0.75
        tot = s1 * 0.64 + gap + s2 * 0.64
        y1 = self.y - tot / 2 + s1 * 0.64
        return [y1, y1 + gap + s2 * 0.64], s1, s2

    def texts_for_check(self, res):
        if self.stack:
            return [(ln, s_, "cond", (self.x, y)) for (ln, s_, _rgb, y) in self._rows(res)]
        ys, s1, s2 = self._ys(res)
        out = [(self.lines[0], s1, "cond", (self.x, ys[0]))]
        if len(self.lines) > 1:
            out.append(("  ".join(self.lines[1:]), s2, "cond", (self.x, ys[1])))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.12)
        if a <= 0:
            return
        u = ramp(t, self.t_in, 0.3)
        dy = -self.drop * (1 - ease_in_out(u))
        if u >= 1:
            dy += -14 * math.sin(clamp((t - self.t_in - 0.3) / 0.2) * math.pi)
        c.save(); c.translate(0, dy)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRoundRect(R.makeOffset(18, 28), 22, 22, paint((0, 0, 0), 0.55 * a, blur=24))
        c.drawRoundRect(R.makeOutset(34, 34), 26, 26, _chrome_grad(R.left(), R.top() - 34, R.left() + 400, R.bottom() + 34, CHROME, a))
        c.drawRoundRect(R, 14, 14, paint((7, 7, 6), a))
        c.drawRoundRect(R.makeInset(14, 14), 10, 10, paint(LAMP_DK, 0.9 * a, stroke=5))
        for (bx, by) in ((R.left() - 17, R.top() - 17), (R.right() + 17, R.top() - 17), (R.left() - 17, R.bottom() + 17),
                         (R.right() + 17, R.bottom() + 17)):
            draw_screw(c, bx, by, 13, a)
        if self.stack:
            for (ln, s_, rgb_, y_) in self._rows(res):
                draw_text(c, res, ln, self.x, y_, s_, "cond", rgb_, a, 0.06 if rgb_ is INK else 0.08, "center")
        else:
            ys, s1, s2 = self._ys(res)
            draw_text(c, res, self.lines[0], self.x, ys[0], s1, "cond", INK, a, 0.06, "center")
            if len(self.lines) > 1:
                draw_text(c, res, "  ".join(self.lines[1:]), self.x, ys[1], s2, "cond", MUTE, a, 0.08, "center")
        g = skia.GradientShader.MakeLinear([skia.Point(R.left(), R.top()), skia.Point(R.right(), R.bottom())],
                                           [color((255, 255, 255), 0.0), color((255, 255, 255), 0.13 * a),
                                            color((255, 255, 255), 0.0), color((255, 255, 255), 0.0)], [0.0, 0.32, 0.46, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g); c.drawRoundRect(R, 14, 14, gp)
        c.restore()


class PlanCard(Item):
    """5E: a typed DESIGNATION CARD (RECREATION, generic: a plan's terms, not a document's words) in a chrome holder:
    an ivory card with a mono header and corner line, then rows [(text, t, size)] that type on at their own times
    (each row is a dim grey bar until then: the card arrives laid out); a row may be drawn green (LAMP_DEEP) with
    rows[i] = (text, t, size, True). The holder's lamp is lit. (x, y) = centre; w x h.
    PlanCard(x, y, w, h, t_in, header, rows, corner='', hsize=86, lead=1.55, type_dur=0.45, footer='')"""
    z = 30

    def __init__(self, x, y, w, h, t_in, header, rows, corner="", hsize=86, lead=1.55, type_dur=0.45, top=None,
                 footer="", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.header, self.rows, self.corner = x, y, w, h, header, list(rows), corner
        self.footer = footer
        self.hs, self.lead, self.type_dur = hsize, lead, type_dur
        self.top = top if top is not None else hsize * 3.4

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("click", r[1], 0.4, {}) for r in self.rows if r[1] is not None] if self.sfx else []

    def _geo(self):
        pad = self.w * 0.06
        return self.x - self.w / 2 + pad, self.y - self.h / 2

    def row_y(self, i):
        L, top = self._geo()
        y = top + self.top
        for j in range(i):
            y += self.rows[j][2] * self.lead
        return y + self.rows[i][2] * 0.75

    def texts_for_check(self, res):
        L, top = self._geo()
        out = []
        if self.header:
            w = kit.text_width(res, self.header, self.hs, "mono", 0.0)
            out.append((self.header, self.hs, "mono", (L + w / 2, top + self.hs * 1.6)))
        if self.corner:
            w = kit.text_width(res, self.corner, self.hs, "mono", 0.0)
            out.append((self.corner, self.hs, "mono", (self.x + self.w / 2 - self.w * 0.06 - w / 2, top + self.hs * 1.6)))
        for i, row in enumerate(self.rows):
            s, size = row[0], row[2]
            w = kit.text_width(res, s, size, "mono", 0.0)
            out.append((s, size, "mono", (L + w / 2, self.row_y(i))))
        if self.footer:
            w = kit.text_width(res, self.footer, self.hs, "mono", 0.0)
            out.append((self.footer, self.hs, "mono", (L + w / 2, self.y + self.h / 2 - self.hs * 0.9)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        back = skia.Rect.MakeXYWH(x - w / 2 - 34, y - h / 2 - 20, w + 68, h + 54)
        c.drawRoundRect(back.makeOffset(20, 30), 16, 16, paint((0, 0, 0), 0.5 * a, blur=24))
        c.drawRoundRect(back, 16, 16, paint((20, 18, 17), a))
        R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        _ivory_card(c, R, a, rad=10, shadow=False, off=(x - w / 2, y - h / 2))
        L, top = self._geo()
        right = x + w / 2 - w * 0.06
        if self.header:
            draw_text(c, res, self.header, L, top + self.hs * 1.6, self.hs, "mono", PRINT_MUTE, a, 0.0, "left")
        if self.corner:
            draw_text(c, res, self.corner, right, top + self.hs * 1.6, self.hs, "mono", PRINT_MUTE, a, 0.0, "right")
        c.drawLine(L, top + self.hs * 2.1, right, top + self.hs * 2.1, paint(PRINT_MUTE, 0.45 * a, stroke=4))
        if self.footer:
            draw_text(c, res, self.footer, L, y + h / 2 - self.hs * 0.9, self.hs, "mono", PRINT_MUTE, a, 0.0, "left")
        for i, row in enumerate(self.rows):
            s, t0, size = row[0], row[1], row[2]
            green = len(row) > 3 and row[3]
            yb = self.row_y(i)
            cw = kit.text_width(res, "M", size, "mono", 0.0)
            full = cw * len(s)
            u = ramp(t, t0, self.type_dur) if t0 is not None else 1.0
            n = int(round(len(s) * u))
            if n < len(s):            # the rest of the row as a grey placeholder bar (laid out, not empty)
                c.drawRect(skia.Rect.MakeLTRB(L + n * cw, yb - size * 0.42, L + full, yb - size * 0.22),
                           paint((168, 158, 136), 0.55 * a))
            col = LAMP_DEEP if green else PRINT
            for j in range(n):
                draw_text(c, res, s[j], L + j * cw, yb, size, "mono", col, a, 0.0, "left")
            if 0 < u < 1:
                c.drawRect(skia.Rect.MakeXYWH(L + n * cw + 4, yb - size * 0.70, cw * 0.55, size * 0.82), paint(PRINT, 0.75 * a))
        # the holder's chrome lips and its lamp
        lip = 46.0
        for Rl in (skia.Rect.MakeXYWH(x - w / 2 - 50, y - h / 2 - 20, lip + 20, h + 74),
                   skia.Rect.MakeXYWH(x + w / 2 - lip + 30, y - h / 2 - 20, lip + 20, h + 74),
                   skia.Rect.MakeXYWH(x - w / 2 - 50, y + h / 2 - 26, w + 100, lip + 30)):
            c.drawRoundRect(Rl.makeOffset(10, 16), 10, 10, paint((0, 0, 0), 0.4 * a, blur=12))
            c.drawRoundRect(Rl, 10, 10, _chrome_grad(Rl.left(), Rl.top(), Rl.right(), Rl.bottom(), CHROME, a))
        for (sx, sy) in ((x - w / 2 - 20, y + h / 2 + 12), (x + w / 2 + 20, y + h / 2 + 12)):
            draw_screw(c, sx, sy, 14, a)
        draw_lamp(c, x, y + h / 2 + 12, 20, 1.0, a, True)


class Flicker(Item):
    """one lamp cap with a fault: it flickers irregularly (a crack in the system). Flicker(x, y, r, t_in)"""
    z = 30

    def __init__(self, x, y, r, t_in, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r = x, y, r

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 6, self.y - self.r * 6, self.r * 12, self.r * 12)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        s = math.sin(t * 31.0) * math.sin(t * 7.7 + 1.3) + 0.35 * math.sin(t * 53.0)
        v = 0.95 if s > 0.15 else (0.12 if s > -0.4 else 0.0)
        draw_lamp(c, self.x, self.y, self.r, v * a, a, True)


# ====================================================================== stage 4 (chapter VI and the finale, 27 Dec 2026)

class MarkTri(Item):
    """a small ivory up-pointing triangle (4A's axis key: the mark under the months whose figure is AS REPORTED)"""
    z = 30

    def __init__(self, x, y, t_in, s=9.0, rgb=IVORY_DK, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.s, self.rgb = x, y, s, rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 60, self.y - 60, 120, 120)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        s = self.s
        p = skia.Path(); p.moveTo(self.x, self.y - s); p.lineTo(self.x + s, self.y + s * 0.78); p.lineTo(self.x - s, self.y + s * 0.78)
        p.close(); c.drawPath(p, paint(self.rgb, 0.95 * a))


class OutageStrip(DayTiles):
    """6A: a calendar strip whose day lamps are LIT (the system running) from t_in, except where it fails: faults=[(k, t)]
    puts tile k's lamp out at t (a short flicker first) and turns the tile dark (ivory type on charcoal); dip(t) (0..1,
    optional) dims every running lamp (the whole board going dark for a moment). Month names above their first tile.
    OutageStrip(x, y, pitch, tw, th, t_in, labels, months=(), faults=(), dip=None, lamp_t=None)"""
    z = 28

    def __init__(self, x, y, pitch, tw, th, t_in, labels, months=(), faults=(), dip=None, lamp_t=None, msize=100,
                 t_out=None, z=None, sfx=False):
        super().__init__(x, y, pitch, tw, th, t_in, labels, months=months, msize=msize, t_out=t_out, z=z, sfx=sfx)
        self.faults, self.dip = dict(faults), dip
        self.lamp_t = t_in if lamp_t is None else lamp_t

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        d = clamp(self.dip(t)) if self.dip is not None else 1.0
        run = ramp(t, self.lamp_t, 0.4)
        for k, s in enumerate(self.labels):
            cx = self.tile_x(k)
            R = skia.Rect.MakeXYWH(cx - self.tw / 2, self.y - self.th / 2, self.tw, self.th)
            fk = self.faults.get(k)
            f = ramp(t, fk, 0.18) if fk is not None else 0.0
            c.drawRect(R.makeOffset(8, 12), paint((0, 0, 0), 0.4 * a, blur=10))
            c.drawRect(R, paint(_mix(IVORY_DK, (40, 37, 34), f), a))
            c.drawRect(R, paint(_mix(CHROME_DK, IVORY_DK, f), 0.7 * a, stroke=4 + 4 * f))
            draw_text(c, res, s, cx, self.y + self.th * 0.2, self.th * 0.52, "cond", _mix(PRINT, INK, f), a, 0.02, "center")
            lv = run * d
            if fk is not None and t >= fk - 0.25:
                u = (t - (fk - 0.25)) / 0.25
                lv *= 0.0 if u >= 1 else (1.0 if math.sin(u * 40.0) > 0 else 0.15)
            draw_lamp(c, cx, self.lamp_y(), 24, lv, a, True)
        for (k, s) in self.months:
            draw_text(c, res, s, self.tile_x(k) - self.tw / 2, self.month_y(), self.msize, "cond", MUTE, a, 0.06, "left")


class SliverLoupe(Item):
    """6B: a chrome magnifier over ONE lamp of a rail (leader lines down to it): inside, that lamp drawn big, lit green
    (₹1,000 of payments), with an ivory WEDGE of `frac` of its area drawn on at sl_t (the ₹4 of fraud in every ₹1 lakh,
    0.4 % of one lamp: the true share, a hairline). ring_t: an ivory ring marks the wedge.
    (x, y) = the loupe's centre, R its radius, (tx, ty) = the lamp it shows. SliverLoupe(x, y, R, t_in, (tx, ty), frac,
    lit_t, sl_t, ring_t=None)"""
    z = 46

    def __init__(self, x, y, R, t_in, target, frac, lit_t, sl_t, ring_t=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.R, self.target, self.frac, self.lit_t, self.sl_t, self.ring_t = x, y, R, target, frac, lit_t, sl_t, ring_t

    def bounds(self, res):
        tx, ty = self.target
        return skia.Rect.MakeLTRB(min(self.x - self.R, tx) - 200, min(self.y - self.R, ty) - 200,
                                  max(self.x + self.R, tx) + 200, max(self.y + self.R, ty) + 200)

    def wedge_xy(self):
        """a point just outside the wedge's tip (for a label or a ring)"""
        ang = math.radians(-90 + 180 * self.frac)
        r = self.R * 0.62
        return self.x + math.cos(ang) * r * 1.05, self.y + math.sin(ang) * r * 1.05

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, R = self.x, self.y, self.R
        tx, ty = self.target
        # leader lines from the lamp to the glass
        for side in (-1, 1):
            ang = math.atan2(ty - y, tx - x) + side * 1.25
            c.drawLine(tx, ty, x + math.cos(ang) * R, y + math.sin(ang) * R, paint(CHROME_DK, 0.75 * a, stroke=5))
        c.drawCircle(tx, ty, 26, paint(CHROME, 0.8 * a, stroke=5))
        c.drawCircle(x + R * 0.06, y + R * 0.09, R * 1.06, paint((0, 0, 0), 0.5 * a, blur=R * 0.08))
        c.drawCircle(x, y, R * 1.08, _chrome_grad(x - R, y - R, x + R, y + R, CHROME, a))
        c.drawCircle(x, y, R, paint((8, 8, 7), a))
        v = ramp(t, self.lit_t, 0.3)
        r = R * 0.62
        c.drawCircle(x, y, r, paint(LAMP_OFF, a))
        if v > 0:
            c.drawCircle(x, y, r * 1.3, paint(LAMP, 0.25 * v * a, blur=r * 0.25))
            c.drawCircle(x, y, r, paint(LAMP, v * a))
            c.drawCircle(x - r * 0.12, y - r * 0.12, r * 0.42, paint(LAMP_HI, 0.55 * v * a, blur=r * 0.1))
        u = ease_out_cubic(ramp(t, self.sl_t, 0.5))
        if u > 0:
            sweep = 360.0 * self.frac * u
            pth = skia.Path(); pth.moveTo(x, y)
            pth.arcTo(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), -90, max(sweep, 0.01), False); pth.close()
            c.drawPath(pth, paint(IVORY, a))
            c.drawLine(x, y, x, y - r, paint(IVORY, a, stroke=3.0))       # the wedge's edge (a hairline: the true share)
        if self.ring_t is not None:
            w_ = ease_out_cubic(ramp(t, self.ring_t, 0.4))
            if w_ > 0:
                c.drawCircle(x, y - r * 0.82, r * 0.34 * (0.6 + 0.4 * w_), paint(INK, a * w_, stroke=10))
        g = skia.GradientShader.MakeLinear([skia.Point(x - R, y - R), skia.Point(x + R, y + R)],
                                           [color((255, 255, 255), 0.16 * a), color((255, 255, 255), 0.0),
                                            color((255, 255, 255), 0.0)], [0.0, 0.45, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g); c.drawCircle(x, y, R, gp)


class LeverKey(Item):
    """6E: an exchange LEVER KEY face-on: a black Bakelite key plate in a chrome frame, a chrome lever with a round knob
    standing upright; at throw_t it is thrown (it swings to `angle` degrees with a small overshoot: sound 'click'), the
    lamp cap above it lights green and the numeral on its ivory badge turns green. (x, y) = the pivot.
    LeverKey(x, y, s, t_in, throw_t, numeral='1', angle=38)"""
    z = 32

    def __init__(self, x, y, s, t_in, throw_t, numeral="1", angle=38.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.throw_t, self.numeral, self.angle = x, y, s, throw_t, numeral, angle

    def bounds(self, res):
        s = self.s
        return skia.Rect.MakeXYWH(self.x - s * 1.4, self.y - s * 2.6, s * 2.8, s * 4.2)

    def cues(self):
        return [("click", self.throw_t, 0.5, {})] if self.sfx else []

    def lamp_xy(self):
        return self.x, self.y - self.s * 2.05

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, s = self.x, self.y, self.s
        u = ramp(t, self.throw_t, 0.16)
        ang = self.angle * ease_out_back(u) if u > 0 else 0.0
        # the key plate (Bakelite in chrome), the badge, the lamp
        P = skia.Rect.MakeXYWH(x - s * 0.62, y - s * 1.55, s * 1.24, s * 2.55)
        c.drawRoundRect(P.makeOffset(s * 0.06, s * 0.09), s * 0.1, s * 0.1, paint((0, 0, 0), 0.5 * a, blur=s * 0.08))
        c.drawRoundRect(P.makeOutset(14, 14), s * 0.12, s * 0.12, _chrome_grad(P.left(), P.top(), P.right(), P.bottom(), CHROME, a))
        c.drawRoundRect(P, s * 0.1, s * 0.1, paint((14, 13, 12), a))
        for (bx, by) in ((P.centerX(), P.top() + s * 0.14), (P.centerX(), P.bottom() - s * 0.14)):
            draw_screw(c, bx, by, s * 0.06, a)
        lx, ly = self.lamp_xy()
        draw_lamp(c, lx, ly, s * 0.2, ramp(t, self.throw_t + 0.05, 0.15), a, True)
        B = skia.Rect.MakeXYWH(x - s * 0.36, y + s * 0.42, s * 0.72, s * 0.42)
        c.drawRoundRect(B, s * 0.05, s * 0.05, paint(IVORY, a))
        draw_text(c, res, self.numeral, x, B.bottom() - s * 0.07, s * 0.36, "cond", _mix(PRINT, LAMP_DEEP, u), a, 0.0, "center")
        # the slot and the lever
        c.drawRoundRect(skia.Rect.MakeXYWH(x - s * 0.07, y - s * 0.95, s * 0.14, s * 0.95), s * 0.06, s * 0.06,
                        paint((4, 4, 4), a))
        c.save(); c.translate(x, y); c.rotate(ang)
        L = s * 1.05
        c.drawLine(s * 0.03, 0, s * 0.03, -L, paint((0, 0, 0), 0.4 * a, stroke=s * 0.13, blur=s * 0.03))
        g = skia.GradientShader.MakeLinear([skia.Point(-s * 0.06, 0), skia.Point(s * 0.06, 0)],
                                           [color(CHROME_DK, a), color((236, 238, 240), a), color(CHROME_DK, a)])
        gp = skia.Paint(AntiAlias=True, StrokeWidth=s * 0.12, Style=skia.Paint.kStroke_Style); gp.setShader(g)
        gp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(0, 0, 0, -L, gp)
        c.drawCircle(0, -L, s * 0.19, _chrome_grad(-s * 0.19, -L - s * 0.19, s * 0.19, -L + s * 0.19, CHROME, a))
        c.drawCircle(-s * 0.05, -L - s * 0.06, s * 0.06, paint((255, 255, 255), 0.5 * a))
        c.restore()
        c.drawCircle(x, y, s * 0.13, _chrome_grad(x - s * 0.13, y - s * 0.13, x + s * 0.13, y + s * 0.13, CHROME_DK, a))


class PhoneRow(Item):
    """6F: one row on a GENERIC phone's screen (RECREATION, no app): a rounded dark-ivory bar with a label in ivory and
    grey placeholder strokes after it (no real name, no figures); at lit_t its outline lights green (checked); ring_t:
    a green loop round it. (x, y) = centre. PhoneRow(x, y, w, h, t_in, label, lit_t=None, bars=2)"""
    z = 34

    def __init__(self, x, y, w, h, t_in, label, lit_t=None, bars=2, size=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.label, self.lit_t, self.bars = x, y, w, h, label, lit_t, bars
        self.size = size or h * 0.42

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 2, self.w * 2, self.h * 4)

    def texts_for_check(self, res):
        w = kit.text_width(res, self.label, self.size, "cond", 0.05)
        return [(self.label, self.size, "cond", (self.x - self.w / 2 + self.h * 0.35 + w / 2, self.y - self.h * 0.06))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.25) if self.lit_t is not None else 0.0
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRoundRect(R, self.h * 0.18, self.h * 0.18, paint((30, 32, 30), a))
        c.drawRoundRect(R, self.h * 0.18, self.h * 0.18, paint(_mix(GHOST, LAMP, v), a, stroke=5 + 4 * v))
        L = R.left() + self.h * 0.35
        draw_text(c, res, self.label, L, self.y - self.h * 0.06, self.size, "cond", _mix(MUTE, INK, max(v, 0.6)), a, 0.05, "left")
        for i in range(self.bars):
            yy = self.y + self.h * (0.14 + 0.16 * i)
            c.drawRoundRect(skia.Rect.MakeLTRB(L, yy, L + (self.w - self.h * 0.7) * (0.62 - 0.22 * i), yy + self.h * 0.07),
                            4, 4, paint((120, 116, 104), 0.7 * a))


class NoMark(Item):
    """6F: a calm 'not needed' mark over a PIN pad: the pad dims behind a translucent sheet and an ivory ring with a slash
    draws on (no red). (x, y) = centre, r = the ring's radius. NoMark(x, y, r, t_in, dim_rect=None)"""
    z = 40

    def __init__(self, x, y, r, t_in, dim_rect=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.dim_rect = x, y, r, dim_rect

    def bounds(self, res):
        R = self.r * 1.6
        if self.dim_rect is not None:
            l, t_, r_, b = self.dim_rect
            return skia.Rect.MakeLTRB(min(l, self.x - R), min(t_, self.y - R), max(r_, self.x + R), max(b, self.y + R))
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_out_cubic(ramp(t, self.t_in, 0.45))
        if u <= 0 or a <= 0:
            return
        if self.dim_rect is not None:
            l, t_, r_, b = self.dim_rect
            c.drawRoundRect(skia.Rect.MakeLTRB(l, t_, r_, b), 30, 30, paint((8, 8, 8), 0.62 * u * a))
        R = skia.Rect.MakeXYWH(self.x - self.r, self.y - self.r, 2 * self.r, 2 * self.r)
        p = paint(INK, 0.92 * a, stroke=self.r * 0.11); p.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawArc(R, -90, 360 * u, False, p)
        if u > 0.5:
            k = (u - 0.5) / 0.5
            d = self.r * 0.707
            c.drawLine(self.x - d, self.y - d, self.x - d + 2 * d * k, self.y - d + 2 * d * k, p)


class Glow(Item):
    """(the finale) green outlines glowing round some rects (a position, the call meter), seen from far away: what a line
    is about; an optional pulse at pulse_t; t_down: it settles to `rest` alpha. rects=[(x, y, w, h)] (centres).
    Glow(rects, t_in, width=150, pulse_t=None, t_down=None, rest=0.35)"""
    z = 96

    def __init__(self, rects, t_in, t_out=None, width=150, dur=0.5, pulse_t=None, radius=120, t_down=None, rest=0.35,
                 z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.rects, self.wd, self.dur, self.pulse_t, self.radius = list(rects), width, dur, pulse_t, radius
        self.t_down, self.rest = t_down, rest

    def bounds(self, res):
        xs = [r[0] for r in self.rects]; ys = [r[1] for r in self.rects]
        return skia.Rect.MakeLTRB(min(xs) - 4000, min(ys) - 3000, max(xs) + 4000, max(ys) + 3000)

    def draw(self, c, res, t):
        a = self.fade(t) * ease_out_cubic(ramp(t, self.t_in, self.dur))
        if self.t_down is not None:
            a *= 1.0 - (1.0 - self.rest) * ease_in_out(ramp(t, self.t_down, 0.8))
        if a <= 0:
            return
        p = 0.0
        if self.pulse_t is not None and t >= self.pulse_t:
            v = ramp(t, self.pulse_t, 1.0)
            p = math.sin(math.pi * v) if v < 1 else 0.0
        rr = self.radius
        for (x, y, w, h) in self.rects:
            R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
            c.drawRoundRect(R, rr, rr, paint(LAMP_HI, (0.08 + 0.12 * p) * a))
            c.drawRoundRect(R, rr, rr, paint(LAMP, (0.5 + 0.3 * p) * a, stroke=self.wd * (2.2 + 1.5 * p), blur=self.wd * 1.2))
            c.drawRoundRect(R, rr, rr, paint(LAMP_HI, a, stroke=self.wd))
