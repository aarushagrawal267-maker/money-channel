"""L034_buy_a_stock: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE RELAY. One ₹10,000 order travels like a Mumbai tiffin carrier handed from relay to relay: a polished
KOTA-STONE floor (blue-green-grey limestone slabs, thin grout) seen from straight above in warm morning sun from the top
left (shadows fall right and down; soft leaf shade drifts over the floor). Across it runs ONE woven JUTE RUNNER, laid in
six long rows (one per chapter; rows go DOWN; odd rows run left -> right, even rows right -> left), folded down at the
row ends with mitred folds. The STATIONS are BRUSHED-STEEL TRAYS lying on the runner (3900 x 1800, rolled rims; content
box 3600 x 1600), each with its relay code chalked on the stone at its top-left corner (1A, 1B ...). At the row ends lie
PLYWOOD BOARDS: J = the chapter's numeral, title and sub hand-painted in black (the numeral re-painted orange as the
chapter starts: NumeralLit); U = a blank board on which the chapter's payoff is hand-painted as the chapter ends
(PaintMark). THE ORDER is one three-tier steel tiffin carrier (draw_tiffin / Courier) carried along the runner from tray
to tray, its middle tier re-coded in orange at every hand-off. Empty carriers and small crates stand on the stone at the
floor's edges (decoration only). ONE accent: DABBA-CODE ORANGE (the paint the relay codes its carriers with): ACCENT
fills / rings / painted marks, ACCENT_DEEP as type on steel and paper, ACCENT_LT on the stone. Dark ink on the steel;
cream on the stone. The unit: ONE TIER (one steel tiffin tier lying flat) = one stated unit, said on every station that
counts with tiers (hook: ONE TIER = ONE DAY); tiers compared side by side share one size and pitch (TierRow).

Fonts (fonts/<role>.ttf, all OFL, see fonts/LICENSES.txt): cond = Khand SemiBold (labels), fig = Rajdhani Bold (hero
figures), sten = Yatra One (the hand-painted boards, numerals, codes), serif / serifb = Laila Medium / SemiBold (printed
pages), mono = Space Mono Bold (slips, time stamps), hand = Kalam (chalk codes). None of them has an arrow glyph: use Arrow.

Written for L034 (stage 1):
    kota_tex / jute_tex / steel_tex / ply_tex / paper_tex   tileable textures (numpy, deterministic, built once a process;
                  tiled with drawImageRect, no shaders)
    draw_tray, draw_ply, draw_tier, draw_tiffin, draw_phone   the world's things, drawn at any (x, y)
    RelayBoard    the whole world: the Kota floor (per-slab tone, the morning light), the runner and its folds, the trays,
                  the J / U boards, the chalked codes, the props, the legend plate; live leaf shade close up. Far away one
                  cached image. base(c, res, rect, t) redraws the plain board (t=None: no shade).
    BoardBand     the caption mask: the plain board over the bottom of the frame
    Veil          lets an old cluster sink back (the plain board drawn over a world rect)
    Flash         a board is struck: a soft flash, an accent ring, a small shake (sound "stamp")
    PaintMark     the chapter's payoff hand-painted onto its U board: kicker, line, the accent line in orange
    NumeralLit    a J board's numeral re-painted orange (the next chapter starts)
    SpeechPage / DocPage   a printed page (a RECREATION quoting only published words): grey rows for the rest, the real
                  sentences set in lines and highlighted (hi=)
    Pins          two brass tacks holding a print or a page
    Ticket        a small paper tag laid out pale and lit at lit_t (orange edge, dark type)
    LitTxt        kit Txt drawn faint until lit_t (a position laid out on arrival, never half-empty)
    Rule, Arrow, Bracket, Ring, Loop, Ping, Check, Strike, wrap_words   marks (from L032 / L033)
    TierRow       THE UNIT: n tiffin tiers on one scale (fractional last tier; ghost = pale dashed 'up to' tiers; lit
                  ranges painted orange); .x_at(k), .width()
    Courier       THE ORDER travelling: one tiffin carrier moving between keys (t, x, y), re-coded at tags (t, text)
    Plate         a printed card laid out pale and lit (orange edge): a title and sub lines (subs hidden until lit), an
                  optional numeral roundel
    Phone         a GENERIC phone with an order ticket (BUY, amount, LIMIT | MARKET switch, an orange BUY button, a tap)
    Clock         a round steel clock lying on the tray; hands that can turn between two times
    DayStrip      the trading day 9:00-15:30 on one scale, the pre-open sliver magnified in a callout
Added in stage 2 (chapters II-III: real objects on the trays; "stage-2 items" at the end of this file):
    Slip          a paper ORDER SLIP (GENERIC EXAMPLE): side, price, the receipt stamp (number + time, mono) pressed on at
                  stamp_t; slides between keys [(t, x, y, rot)] lifted; an orange word after the side (BUY · YOURS / LIMIT), lit edge,
                  a ring round the stamp; texts_for_check(res, t) follows its keys
    Stamper       a rubber stamp + its ink pad: flies to each hit (t, x, y), presses, returns to the pad (sound 'stamp')
    Twine         the orange tying string drawn on from a to b with a sag and a knot (.mid())
    Paperweight   a brass paperweight set down on a slip (sound 'drop')
    FaceCard      a BUYER / SELLER card (never a person: a title and a blank NAME line) that flips over to a plain back
                  with a '?' (HIDDEN)
    DotGrid       a TRUE-SCALE tally: cols x rows dots filled at `rate` a second (the newest flash orange)
    Bar           one flat bar on a common scale, a dashed outline of its length first, filled at t_fill
    BanyanLeaf    a dried banyan leaf (a prop)
    StrongBox     a steel strongbox with a brass padlock: unlock_t (shackle up, lock drops), open_t (the lid swings up
                  over its hinge, the felt inside shows: .inner)
    PriceSketch   a small falling price line on a paper card (an ILLUSTRATION, no company), the drop bracketed in orange
    InkStamp      a stamp's mark slammed on (text in a double-ruled box, rotated, orange)
    ClockKeys     1D's Clock drawing with hands sweeping through keys [(t, minutes from Monday 0:00)] and a MON / TUE
                  day window
    NightVeil     night over a world rect, under the cards and type (z 24): strength from keys [(t, s)]
    ClearBlock    a heavy steel block with a paper label set down between the parties (NSE CLEARING), lit edges
    MonthTape     a cloth measuring tape at TRUE SCALE in days, month ticks, labelled marks; unrolls
    TickBox       a ruled square that lights orange with '?' or a tick
    StepLabel     a label that changes on cue (steps [(t, text)], a spin placeholder before; no roll)
    TierSteps     the unit shrinking on cue: n_max tiers on 1A's scale, steps [(t, n)] (the rest back to ghosts), lit
Sound cue kinds the stage-2 items add: 'stamp' (Stamper, InkStamp), 'slide' (Slip moves, FaceCard flip, StrongBox
lid), 'drop' (Paperweight, ClearBlock), 'click' (padlock), 'pencil' (Twine, PriceSketch), 'ticks' (DotGrid), 'tick'
(Bar), 'pop' (TickBox), 'clock' (ClockKeys with cue=(t, dur)).
Added in stage 3 (chapters IV-V: the vault and the bill; "stage-3 items" at the end of this file):
    Locker        a GENERIC steel locker cabinet lying on its back: a printed top band, doors with blank brass plates; one
                  door swings open about its left hinge (open_t; .inner(k) = the compartment), a brass card holder with a
                  name card (hand font) lit orange; lit = an orange outline
    Certificate   a GENERIC paper share certificate (ILLUSTRATION: engraved double border, title, blank ruled lines, an
                  empty seal, scribbles); tear_t tears its bottom-right corner off
    WindowPhone   the generic phone whose screen is a WINDOW onto the locker compartment (the carrier inside); win_t lights
                  the frame orange (.win_rect())
    Envelope      a paper window envelope, part='back' (with its open flap) / 'front' (the pocket and the address window)
    SlidePage     DocPage that slides between keys [(t, x, y, rot)] (out of an Envelope); no text reported while moving or
                  before shown_t
    NoteSheet     THE CONTRACT NOTE: a printed sheet unrolling from a paper roll, rows [(label, rate, amount, lit_t)] in
                  three columns that ink in on their words (amounts '?' until then, rate lines appear with them)
    Till          a small GENERIC steel receipt printer whose paper strip prints out (grey rows, a title)
    SplitBar      a flat bar of blocks on ONE scale (dicts v / rgb / label / lit_t), filled left -> right; labels inside
                  blocks that fit; .xs(i), .width()
    Magnifier     a brass magnifying glass set down over a point, with dashed call-out lines to a box
    PctGrid       10 x 10 squares (ONE SQUARE = 1 %), fractional orange fills on cue
    CalendarSlips a paper year planner (12 months) that small receipts fly into, `per` a month, between t0 and t1
    PaleTierRow   TierRow drawn pale with an orange-deep outline (a second unit beside the solid tiers: people vs accounts)
    PaperClip     a brass paper clip
    MonthRuler    a steel ruler at TRUE SCALE in months, labelled ticks, an orange mark on cue
Sound cue kinds the stage-3 items add: Locker 'click' + 'slide' (the door), Certificate 'slide' (the tear), WindowPhone
'pop', NoteSheet 'slide' (unroll) + 'stamp' (a row printed), Till 'ticks', SplitBar / PctGrid 'tick', Magnifier 'drop',
CalendarSlips 'ticks' (with dur).
Added in stage 4 (chapter VI and the finale; "stage-4 items" at the end of this file):
    CalendarLeaf  a desk-calendar leaf (binding strip, two rings, month + year, the day printed big on lit_t; '?' before)
    GuardRail     a steel guard rail on bolted posts lying along the tray; an orange stripe painted along it at lit_t
    SafetyNet     a cord safety net between four posts seen from above (sagging, pinched to its centre); drop = (t, title,
                  sub): a paper slip falls into it and the net dips
    PathsCard     a price card (ILLUSTRATION): the past drawn solid to a dashed TODAY mark, three pale dashed futures
                  fanning out, each ending in '?'
    Halo          (from L033, orange) a soft glow round a world rect for the far view (fill= a wash over it too)
    runner_path_pts, Glint   the courier's route along the runner (rows and folds) and a glint running it (the finale)
Sound cue kinds the stage-4 items add: CalendarLeaf 'leaf', GuardRail 'rail', SafetyNet 'net', PathsCard 'pencil'.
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

# ====================================================================== palette (morning light on Kota stone, steel, jute)
KOTA = (118, 134, 128)            # the floor: polished Kota stone slabs (blue-green-grey limestone)
GROUT = (78, 90, 86)
JUTE = (196, 166, 116)            # the relay runner (woven jute)
JUTE_DK = (138, 106, 66)          # its bound edge
STEEL = (204, 208, 210)           # the station trays (brushed stainless steel)
STEEL_HI = (246, 247, 248)
STEEL_LO = (118, 124, 128)
PLY = (214, 186, 138)             # the J / U boards (plywood, hand-painted)
PLY_EDGE = (166, 132, 86)
PAPER = (246, 242, 232)           # printed pages, slips, tags
INK = (28, 32, 36)                # type on the steel (dark ink)
MUTE = (84, 90, 96)               # notes, sources on the steel
DIMTXT = (164, 170, 174)          # LitTxt's unlit colour on the steel (faint, laid out)
GHOST = (176, 182, 186)           # unlit things on the steel (pale tiers, skeleton lines)
ACCENT = (232, 110, 18)           # THE accent: DABBA-CODE ORANGE (the paint the relay codes its carriers with)
ACCENT_DEEP = (176, 66, 0)        # orange as TYPE on the steel / paper
ACCENT_LT = (255, 172, 92)        # orange on the stone / jute
HILITE = (255, 214, 168)          # a pale orange marker band on paper (dark type on top)
CREAM = (240, 236, 224)           # type on the stone
WARM = (255, 222, 170)            # morning sun

# ====================================================================== geometry (world px; a 16:9 frame at zoom z = 3840/z x 2160/z)
NROW, NCOL = 6, 6                  # six rows (chapters), six stations per row
RY = 4200.0                        # row pitch (rows go DOWN)
CX = 5400.0                        # station pitch along a row
TRAY_W, TRAY_H = 3900.0, 1800.0    # a station tray
SW_W, SW_H = 3600.0, 1600.0        # its content box
TICKET_W, TICKET_H = 3000.0, 1500.0   # the J / U plywood boards
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the board columns: -5400 (left) and 32,400 (right)
FOLD_DX = 2600.0                   # the runner's folds lie this far beyond the board columns
RUN_W = 1300.0                     # the jute runner's width
SLAB = 1300.0                      # one Kota slab (world px)
EXTENT = (-12500.0, -3300.0, 39300.0, (NROW - 1) * RY + 3300.0)   # the world (floor) rect
_TEX = {}


def row_y(ch):
    return (ch - 1) * RY


def fold_xy(ch):
    """centre x of the fold between row ch and row ch + 1"""
    return (X_RIGHT + FOLD_DX) if ch % 2 == 1 else (X_LEFT - FOLD_DX)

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

# ====================================================================== textures (tiles; numpy, deterministic, built once a process)

def paper_tex():
    if "paper" not in _TEX:
        n = 512
        v = 1 + _periodic_noise(n, 2.0, 141) * 0.012 + _periodic_noise(n, 60.0, 142) * 0.02
        base = np.array(PAPER, np.float32)
        _TEX["paper"] = _img(base[None, None, :] * v[..., None])
    return _TEX["paper"]


def kota_tex():
    """1024 px tile = 2 x 2 Kota slabs (tiled at 2 * SLAB world px): a fine limestone mottle, faint fossil streaks, soft
    clouds, a thin dark grout line round every slab and a worn polish."""
    if "kota" not in _TEX:
        n = 1024
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        mot = _periodic_noise(n, 3.0, 401) * 0.035 + _periodic_noise(n, 18.0, 402) * 0.05 + _periodic_noise(n, 90.0, 403) * 0.05
        streak = np.clip(_aniso_noise(n, 60.0, 4.0, 404) - 1.9, 0, 3) * 0.10
        slab = ((yy // 512) * 2 + (xx // 512)).astype(int)
        tone = np.array([1.0, 0.955, 0.975, 1.025])[slab]
        gx, gy = xx % 512, yy % 512
        g = np.minimum(np.minimum(gx, 511 - gx), np.minimum(gy, 511 - gy))
        grout = np.exp(-(g ** 2) / 4.0)
        edge = 0.035 * np.exp(-((g - 5.0) ** 2) / 10.0)              # the slab's polished edge catches light
        v = tone * (0.98 + mot - streak) - 0.42 * grout + edge
        base = np.array(KOTA, np.float32)
        tint = np.dstack([1.0 + 0.04 * _periodic_noise(n, 120.0, 405), np.ones((n, n)), 1.0 - 0.03 * _periodic_noise(n, 120.0, 405)])
        _TEX["kota"] = _img(base[None, None, :] * v[..., None] * tint)
    return _TEX["kota"]


def jute_tex():
    """256 px tile (tiled at 520 world px) of woven jute: warp and weft ridges, slubs, a little fibre fuzz."""
    if "jute" not in _TEX:
        n = 256
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        per = 8.0
        warp = 0.5 + 0.5 * np.sin(xx * 2 * math.pi / per)
        weft = 0.5 + 0.5 * np.sin(yy * 2 * math.pi / per)
        chk = ((xx // per + yy // per) % 2).astype(np.float32)
        wv = chk * warp + (1 - chk) * weft
        slub = _aniso_noise(n, 1.0, 14.0, 411) * 0.05 + _aniso_noise(n, 14.0, 1.0, 412) * 0.05
        v = 0.86 + 0.20 * wv + slub + _periodic_noise(n, 1.0, 413) * 0.03
        base = np.array(JUTE, np.float32)
        _TEX["jute"] = _img(base[None, None, :] * v[..., None])
    return _TEX["jute"]


def steel_tex():
    """512 px tile (tiled at 1600 world px) of brushed stainless steel: long fine streaks along x, a faint cloud."""
    if "steel" not in _TEX:
        n = 512
        br = _aniso_noise(n, 90.0, 0.6, 421) * 0.035 + _aniso_noise(n, 30.0, 0.3, 422) * 0.025
        cl = _periodic_noise(n, 70.0, 423) * 0.025
        v = 1.0 + br + cl
        base = np.array(STEEL, np.float32)
        _TEX["steel"] = _img(base[None, None, :] * v[..., None])
    return _TEX["steel"]


def ply_tex():
    """512 px tile (tiled at 1500 world px) of sanded plywood: broad soft grain bands along x, a few darker streaks."""
    if "ply" not in _TEX:
        n = 512
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        wav = 6.0 * _aniso_noise(n, 140.0, 40.0, 431)
        bands = 0.5 + 0.5 * np.sin((yy + wav) * 2 * math.pi / 37.0 + 1.5 * _aniso_noise(n, 80.0, 2.0, 432))
        v = 0.96 + 0.05 * bands + 0.03 * _aniso_noise(n, 60.0, 1.0, 433)
        base = np.array(PLY, np.float32)
        _TEX["ply"] = _img(base[None, None, :] * v[..., None])
    return _TEX["ply"]


def _shadow(c, rect_or_rrect, a=0.42, dx=46, dy=64, blur=36):
    """the morning sun stands at the top left: shadows fall right and down"""
    if isinstance(rect_or_rrect, skia.RRect):
        r = skia.RRect(rect_or_rrect); r.offset(dx, dy)
        c.drawRRect(r, paint((10, 14, 14), a, blur=blur))
    else:
        c.drawRect(rect_or_rrect.makeOffset(dx, dy), paint((10, 14, 14), a, blur=blur))


def draw_tray(c, x, y, w, h, a=1.0):
    """a brushed-steel station tray seen from above: a rounded rim (rolled edge), the flat floor a little darker"""
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    rr = skia.RRect.MakeRectXY(R, 110, 110)
    _shadow(c, rr, 0.45 * a)
    c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
    pp = skia.Paint(); pp.setAlphaf(a)
    _tile(c, steel_tex(), R, 1600.0, pp, off=(R.left(), R.top()))
    c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 246, 226, 0.20), (255, 255, 255, 0.0), (20, 30, 40, 0.14)],
                         [0.0, 0.45, 1.0], a))
    sheen = skia.Path()                                  # the window's soft reflection, a broad diagonal band
    sx = R.left() + w * 0.18
    sheen.moveTo(sx, R.top()); sheen.lineTo(sx + w * 0.16, R.top()); sheen.lineTo(sx + w * 0.16 - h * 0.9, R.bottom())
    sheen.lineTo(sx - h * 0.9, R.bottom()); sheen.close()
    c.drawPath(sheen, paint((255, 252, 240), 0.10 * a, blur=120))
    c.restore()
    # the rolled rim: a bright inner line (top-left lit), a dark outer line, a soft groove where the floor meets it
    c.drawRRect(rr, paint(STEEL_LO, 0.85 * a, stroke=10))
    r2 = skia.RRect.MakeRectXY(R.makeInset(26, 26), 88, 88)
    c.drawRRect(r2, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [STEEL_HI, (214, 218, 220), (150, 156, 160)], [0.0, 0.5, 1.0], 0.95 * a)
                if False else paint(STEEL_HI, 0.55 * a, stroke=16))
    r3 = skia.RRect.MakeRectXY(R.makeInset(58, 58), 64, 64)
    c.drawRRect(r3, paint((120, 126, 130), 0.40 * a, stroke=8, blur=4))


def draw_ply(c, x, y, w, h, a=1.0):
    """a plywood board lying on the runner: sanded face, the laminations showing on its lit and shaded edges"""
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    _shadow(c, R, 0.48 * a, 40, 56, 30)
    pp = skia.Paint(); pp.setAlphaf(a)
    _tile(c, ply_tex(), R, 1500.0, pp, off=(R.left(), R.top()))
    c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 240, 210, 0.14), (0, 0, 0, 0.0), (40, 20, 0, 0.16)], [0, 0.5, 1], a))
    for k, (col, al) in enumerate(((PLY_EDGE, 0.9), ((236, 214, 170), 0.8), (PLY_EDGE, 0.7))):
        c.drawRect(R.makeInset(4 + k * 9, 4 + k * 9), paint(col, al * a, stroke=8))


def draw_tier(c, x, y, w, h, a=1.0, lit=0.0, ghost=False, cut=1.0):
    """ONE TIER of a steel tiffin carrier lying on its side, seen from above: a short steel cylinder (w along the
    carrier's axis, h its diameter) with a rolled lip at its open end; lit (0..1) paints its band in the accent; ghost: a
    pale dashed outline (an 'up to' tier); cut < 1 draws only that fraction of it (from the left)."""
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w * cut, h)
    if ghost:
        c.drawRoundRect(R, w * 0.18, w * 0.18, paint((255, 255, 255), 0.16 * a))
        p = paint((112, 118, 124), 0.95 * a, stroke=10)
        p.setPathEffect(skia.DashPathEffect.Make([34, 22], 0))
        c.drawRoundRect(R, w * 0.18, w * 0.18, p)
        return
    c.drawRoundRect(R.makeOffset(16, 24), w * 0.2, w * 0.2, paint((10, 14, 14), 0.32 * a, blur=14))
    body = _vgrad(0, R.top(), 0, R.bottom(), [(252, 253, 254), (214, 218, 222), (150, 156, 162), (198, 202, 206), (120, 126, 132)],
                  [0.0, 0.22, 0.55, 0.78, 1.0], a)
    c.drawRoundRect(R, w * 0.18, w * 0.18, body)
    if lit > 0:
        band = skia.Rect.MakeLTRB(R.left() + w * 0.18, R.top() + 6, R.left() + w * 0.18 + max(0.0, R.width() - w * 0.36), R.bottom() - 6)
        c.drawRect(band, paint(ACCENT, 0.88 * a * lit))
        c.drawRect(skia.Rect.MakeLTRB(band.left(), band.top(), band.right(), band.top() + h * 0.18), paint((255, 230, 190), 0.35 * a * lit))
    if cut >= 0.999:
        c.drawLine(R.right() - w * 0.12, R.top() + 4, R.right() - w * 0.12, R.bottom() - 4, paint((96, 102, 108), 0.7 * a, stroke=6))
        c.drawLine(R.left() + w * 0.10, R.top() + 4, R.left() + w * 0.10, R.bottom() - 4, paint((255, 255, 255), 0.6 * a, stroke=5))
    c.drawRoundRect(R, w * 0.18, w * 0.18, paint((92, 98, 104), 0.8 * a, stroke=4))


def draw_tiffin(c, x, y, s=1.0, a=1.0, code="", code_rgb=None, res=None, rot=0.0):
    """THE ORDER: a three-tier steel tiffin carrier lying on its side, seen from above (axis along x, lid to the right),
    the clip handle across the tiers, the lid painted with the relay's code in the accent. (x, y) = centre; s = scale
    (s 1.0: 900 x 380 world px)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    W_, H_ = 900.0, 380.0
    c.drawRoundRect(skia.Rect.MakeXYWH(-W_ / 2 + 30, -H_ / 2 + 50, W_, H_), 60, 60, paint((10, 14, 14), 0.40 * a, blur=26))
    tw = 250.0
    for k in range(3):
        draw_tier(c, -W_ / 2 + 40 + tw / 2 + k * (tw + 8), 0, tw, H_ - 40, a)
    for k in range(4):                                   # the rolled rims where the tiers fit into each other
        xr = -W_ / 2 + 36 + k * (tw + 8)
        c.drawRoundRect(skia.Rect.MakeXYWH(xr - 14, -H_ / 2 + 10, 28, H_ - 20), 12, 12,
                        _vgrad(0, -H_ / 2, 0, H_ / 2, [(250, 250, 250), (170, 176, 182), (110, 116, 122)], [0, 0.5, 1], a))
    # the lid (a domed cap at the right end), painted in the accent
    L = skia.Rect.MakeXYWH(W_ / 2 - 120, -H_ / 2 + 4, 116, H_ - 8)
    c.drawRoundRect(L, 50, 50, _vgrad(0, L.top(), 0, L.bottom(), [_shade(ACCENT, 1.25), ACCENT, _shade(ACCENT, 0.62)], [0, 0.4, 1], a))
    # the clip handle: two side rods along the carrier and a loop over the lid
    rod = paint((70, 74, 78), 0.95 * a, stroke=16); rod.setStrokeCap(skia.Paint.kRound_Cap)
    for yy in (-H_ / 2 + 30, H_ / 2 - 30):
        c.drawLine(-W_ / 2 + 20, yy, W_ / 2 - 40, yy, rod)
    hp = skia.Path(); hp.moveTo(W_ / 2 - 40, -H_ / 2 + 30); hp.cubicTo(W_ / 2 + 120, -H_ / 2 + 30, W_ / 2 + 120, H_ / 2 - 30, W_ / 2 - 40, H_ / 2 - 30)
    c.drawPath(hp, rod)
    c.drawLine(-W_ / 2 + 20, -H_ / 2 + 30, -W_ / 2 + 20, H_ / 2 - 30, rod)
    if code and res is not None:
        # the code painted on the middle tier's side (as the relay paints its carriers)
        draw_text(c, res, code, -W_ / 2 + 40 + tw * 1.5 + 8, 46, 120, "sten", code_rgb or ACCENT_DEEP, a, 0.0, "center")
    c.restore()


def draw_phone(c, x, y, w, h, a=1.0):
    """a GENERIC smartphone seen from above (no real model, no brand): a dark rounded slab, a pale screen. Returns the
    screen rect (world)."""
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    c.drawRoundRect(R.makeOffset(26, 40), w * 0.14, w * 0.14, paint((10, 14, 14), 0.45 * a, blur=26))
    c.drawRoundRect(R, w * 0.14, w * 0.14, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(70, 74, 80), (34, 36, 40), (22, 24, 26)], [0, 0.4, 1], a))
    S = R.makeInset(w * 0.06, w * 0.06)
    c.drawRoundRect(S, w * 0.09, w * 0.09, paint((246, 244, 238), a))
    c.drawRoundRect(R, w * 0.14, w * 0.14, paint((120, 124, 130), 0.7 * a, stroke=6))
    return S


# ====================================================================== the world

class RelayBoard(Item):
    """THE RELAY, the whole world (see the module docstring).
    RelayBoard(stations=[(x, y, label)], ulabels=[(x, y, label)], jlabels=[(x, y, numeral, title, sub, label)],
               extent=EXTENT, legend=(...))
    base(c, res, rect, t) draws the plain board inside rect (t=None: no moving shade)."""
    z = -90

    def __init__(self, stations, ulabels, jlabels, extent=EXTENT, legend=()):
        super().__init__(-1.0, None, None, False)
        self.stations, self.ulabels, self.jlabels, self.legend = stations, ulabels, jlabels, legend
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.legend_rect = skia.Rect.MakeXYWH(l + 900, b - 1300, 7600, 900)
        # the runner: one jute strip along every row, folded down at the row ends (mitred folds)
        self.segs = []                                               # rects of the runner
        self.folds = []                                              # (x, y, dir_x, dir_y): the fold corners
        hw = RUN_W / 2
        for ch in range(1, NROW + 1):
            y = row_y(ch)
            xl = (X_LEFT - FOLD_DX) if ch > 1 else l - 200
            xr = (X_RIGHT + FOLD_DX)
            if ch == NROW:
                xl = l - 200
            if ch % 2 == 0 and ch == 1:
                pass
            self.segs.append(skia.Rect.MakeLTRB(xl - (hw if ch > 1 and ch != NROW else 0), y - hw, xr + hw, y + hw))
        for ch in range(1, NROW):
            fx = fold_xy(ch)
            self.segs.append(skia.Rect.MakeLTRB(fx - hw, row_y(ch) - hw, fx + hw, row_y(ch + 1) + hw))
            self.folds.append((fx, row_y(ch), 1 if ch % 2 == 1 else -1, 1))
            self.folds.append((fx, row_y(ch + 1), 1 if ch % 2 == 1 else -1, -1))
        # trays and boards
        self.trays = [(x, y) for (x, y, _l) in stations]
        self.boards = [(x, y) for (x, y, _l) in ulabels] + [(j[0], j[1]) for j in jlabels]
        self.codes = [(x - TRAY_W / 2 + 60, y - TRAY_H / 2 - 120, lab) for (x, y, lab) in stations]
        # decoration: empty carriers and crates stacked at the floor's edges (never near a station's frame)
        self.props = []
        for i in range(26):
            ch = 1 + i % (NROW - 1)
            yy = row_y(ch) + RY / 2 + (520 * (_hash(i * 3.3) - 0.5))
            xx = X_LEFT + (X_RIGHT - X_LEFT) * _hash(i * 7.1 + 0.3)
            self.props.append((xx, yy, _hash(i * 5.7), _hash(i * 9.9)))

    def bounds(self, res):
        return self.rect

    def base(self, c, res, rect, t, shadow=True):
        """the plain board inside a world rect (the caption mask, Veil): the dark beyond the floor, the floor itself
        (cached far away), the edge fade"""
        c.drawRect(rect, paint((14, 18, 18), 1.0))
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
            self._live(c, res, rect, t)
        else:
            cs = 0.10
            key = ("relayboard", id(self), cs)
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
        self._edge_fade(c, rect)

    def _edge_fade(self, c, rect):
        R = self.rect
        m = 2200.0
        for (x0, y0, x1, y1, ex) in ((R.left(), R.top(), R.left() + m, R.bottom(), (R.left(), 0, R.left() + m, 0)),
                                     (R.right() - m, R.top(), R.right(), R.bottom(), (R.right(), 0, R.right() - m, 0)),
                                     (R.left(), R.top(), R.right(), R.top() + m, (0, R.top(), 0, R.top() + m)),
                                     (R.left(), R.bottom() - m, R.right(), R.bottom(), (0, R.bottom(), 0, R.bottom() - m))):
            E_ = skia.Rect.MakeLTRB(x0, y0, x1, y1)
            if _rect_hit(rect, E_):
                c.drawRect(E_, _vgrad(ex[0], ex[1], ex[2], ex[3], [(14, 18, 18, 0.9), (14, 18, 18, 0.0)]))

    def _static(self, c, res, rect, k):
        R = self.rect
        _tile(c, kota_tex(), rect, 2 * SLAB, skia.Paint(), off=(R.left(), R.top()))
        # per-slab tone (so the 2 x 2 tile never reads as a repeat)
        i0, i1 = int((rect.left() - R.left()) // SLAB), int((rect.right() - R.left()) // SLAB) + 1
        j0, j1 = int((rect.top() - R.top()) // SLAB), int((rect.bottom() - R.top()) // SLAB) + 1
        for i in range(i0, i1):
            for j in range(j0, j1):
                hsh = _hash(i * 17.3 + j * 31.7 + 0.5)
                if 0.32 < hsh < 0.68:
                    continue
                col = (255, 250, 236) if hsh > 0.5 else (20, 34, 34)
                al = 0.06 * abs(hsh - 0.5) * 2 + 0.01
                c.drawRect(skia.Rect.MakeXYWH(R.left() + i * SLAB + 4, R.top() + j * SLAB + 4, SLAB - 8, SLAB - 8), paint(col, al))
        # the morning sun: a warm pool from the top left, cooler toward the bottom right
        g = skia.GradientShader.MakeRadial(skia.Point(R.left() + R.width() * 0.22, R.top() + R.height() * 0.10),
                                           max(R.width(), R.height()) * 0.85,
                                           [skia.Color(255, 222, 170, 46), skia.Color(0, 0, 0, 0), skia.Color(0, 10, 30, 70)],
                                           [0.0, 0.55, 1.0])
        gp = skia.Paint(); gp.setShader(g); c.drawRect(rect, gp)
        for (xx, yy, h1, h2) in self.props:
            if _rect_hit(rect, skia.Rect.MakeXYWH(xx - 900, yy - 600, 1800, 1200)):
                self._prop(c, res, xx, yy, h1, h2)
        # the runner
        for S in self.segs:
            if _rect_hit(rect, S.makeOutset(120, 120)):
                c.drawRect(S.makeOffset(30, 42), paint((10, 14, 14), 0.30, blur=24))
        for S in self.segs:
            if not _rect_hit(rect, S.makeOutset(40, 40)):
                continue
            _tile(c, jute_tex(), S, 520.0, skia.Paint(), off=(0.0, 0.0))
            ein = 46.0
            if S.width() > S.height():
                for yy in (S.top() + ein / 2, S.bottom() - ein / 2):
                    c.drawLine(S.left(), yy, S.right(), yy, paint(JUTE_DK, 0.85, stroke=ein))
                c.drawRect(skia.Rect.MakeLTRB(S.left(), S.top(), S.right(), S.top() + 60), paint((255, 236, 200), 0.12))
            else:
                for xx in (S.left() + ein / 2, S.right() - ein / 2):
                    c.drawLine(xx, S.top(), xx, S.bottom(), paint(JUTE_DK, 0.85, stroke=ein))
        for (fx, fy, dx, dy) in self.folds:
            hw = RUN_W / 2
            Rf = skia.Rect.MakeLTRB(fx - hw, fy - hw, fx + hw, fy + hw)
            if not _rect_hit(rect, Rf.makeOutset(100, 100)):
                continue
            _tile(c, jute_tex(), Rf, 520.0, skia.Paint(), off=(0.0, 0.0))
            # the mitre: the fold's diagonal seam, a shaded half (the strip lies over itself here)
            p = skia.Path()
            a_ = (fx - hw * dx, fy - hw * dy)
            b_ = (fx + hw * dx, fy + hw * dy)
            p.moveTo(*a_); p.lineTo(*b_); p.lineTo(fx + hw * dx, fy - hw * dy); p.close()
            c.drawPath(p, paint((60, 40, 20), 0.16))
            c.drawLine(a_[0], a_[1], b_[0], b_[1], paint(JUTE_DK, 0.9, stroke=18))
            c.drawLine(a_[0] + 10, a_[1] + 10, b_[0] + 10, b_[1] + 10, paint((255, 236, 200), 0.25, stroke=8))
            ein = 46.0
            for (x0, y0, x1, y1) in ((fx - hw, fy - hw + ein / 2, fx + hw, fy - hw + ein / 2), (fx - hw, fy + hw - ein / 2, fx + hw, fy + hw - ein / 2)):
                pass
            c.drawRect(Rf, paint(JUTE_DK, 0.55, stroke=ein))
        # station codes chalked on the stone (as the relay marks its stops)
        if k > 0.05:
            for (xx, yy, lab) in self.codes:
                if _rect_hit(rect, skia.Rect.MakeXYWH(xx - 100, yy - 300, 900, 400)):
                    draw_text(c, res, lab, xx, yy, 190, "hand", CREAM, 0.42, 0.0, "left")
        for (x, y) in self.trays:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - TRAY_W / 2 - 200, y - TRAY_H / 2 - 200, TRAY_W + 500, TRAY_H + 500)):
                draw_tray(c, x, y, TRAY_W, TRAY_H)
        for (x, y) in self.boards:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - TICKET_W / 2 - 200, y - TICKET_H / 2 - 200, TICKET_W + 500, TICKET_H + 500)):
                draw_ply(c, x, y, TICKET_W, TICKET_H)
        for (x, y, num, title, sub, _l) in self.jlabels:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - TICKET_W / 2, y - TICKET_H / 2, TICKET_W, TICKET_H)):
                self._jboard(c, res, x, y, num, title, sub)
        if self.legend and _rect_hit(rect, self.legend_rect.makeOutset(200, 200)):
            L = self.legend_rect
            draw_tray(c, L.centerX(), L.centerY(), L.width(), L.height())
            for i, s in enumerate(self.legend):
                sz = 170 if i == 0 else 120
                sz = min(sz, kit.fit(res, s, L.width() - 500, "cond", 0.05))
                draw_text(c, res, s, L.centerX(), L.top() + 300 + i * 220, sz, "cond", INK if i == 0 else MUTE, 0.95, 0.05, "center")

    def _prop(self, c, res, x, y, h1, h2):
        """an empty steel carrier or a small wooden crate on the stone (decoration)"""
        if h1 < 0.55:
            draw_tiffin(c, x, y, 0.85, 0.9, rot=-20 + 40 * h2, res=None)
        else:
            R = skia.Rect.MakeXYWH(x - 520, y - 300, 1040, 600)
            c.save(); c.rotate(0)
            _shadow(c, R, 0.4)
            pp = skia.Paint()
            _tile(c, ply_tex(), R, 1500.0, pp, off=(R.left(), R.top()))
            for i in range(1, 4):
                c.drawLine(R.left() + i * 260, R.top(), R.left() + i * 260, R.bottom(), paint(PLY_EDGE, 0.7, stroke=12))
            c.drawRect(R, paint(PLY_EDGE, 0.9, stroke=16))
            c.restore()

    def _live(self, c, res, rect, t):
        """soft leaf shade drifting slowly over the floor (a tree outside the window; life in the long holds)"""
        if t is None:
            return
        for i in range(10):
            cx_ = rect.left() + rect.width() * ((_hash(i * 3.7) + 0.012 * t * (0.5 + _hash(i * 1.3))) % 1.0)
            cy_ = rect.top() + rect.height() * (0.15 + 0.7 * _hash(i * 5.9)) + 120 * math.sin(t * 0.25 + i)
            r_ = rect.width() * (0.05 + 0.06 * _hash(i * 8.1))
            c.drawOval(skia.Rect.MakeXYWH(cx_ - r_, cy_ - r_ * 0.6, 2 * r_, 1.2 * r_), paint((10, 20, 20), 0.045, blur=r_ * 0.5))

    def _jboard(self, c, res, x, y, num, title, sub):
        R = skia.Rect.MakeXYWH(x - TICKET_W / 2, y - TICKET_H / 2, TICKET_W, TICKET_H)
        draw_text(c, res, num, R.left() + 260, y + 230, 560, "sten", (40, 34, 30), 0.92, 0.0, "left")
        tx = R.left() + 260 + kit.text_width(res, num, 560, "sten", 0.0) + 130
        wmax = R.right() - 200 - tx
        s1 = min(230, kit.fit(res, title, wmax, "sten", 0.02))
        draw_text(c, res, title, tx, y + 10, s1, "sten", INK, 0.95, 0.02, "left")
        s2 = min(120, kit.fit(res, sub, wmax, "cond", 0.06))
        draw_text(c, res, sub, tx, y + 230, s2, "cond", (96, 80, 60), 0.95, 0.06, "left")


# ===================================================================== generic items (from L033 / L032, recoloured)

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
    """Lets an old cluster sink back into the floor: the plain board drawn over a world rect at `strength`; t_out lifts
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
    """A ticket is struck: a soft flash over it, a accent ring that grows and fades, a small shake (sound "stamp").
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
    kicker, the line, and the accent line in the accent. PaintMark(x, y, t_in, kicker, line, accent)"""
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
    """A J ticket's numeral is re-inked ORANGE as the next chapter starts (a small flash, a ring).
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



# ====================================================================== stage-1 items of THE RELAY

class DocPage(SpeechPage):
    """SpeechPage with its own paper weight: a printed page (a review, an order, a statement) as a RECREATION."""
    z = 30


class TierRow(Item):
    """THE UNIT: n steel tiffin tiers lying side by side on ONE scale (one tier = one stated unit, said on the station).
    (x, y) = LEFT edge, vertical centre. n may be fractional (the last tier cut to its fraction); ghost = how many more
    tiers to draw as pale dashed outlines after them ('up to'). lit = [(k0, k1, t)]: tiers k0..k1-1 painted with the
    accent band from t (0.06 s apart). TierRow(x, y, n, t_in, ghost=0, w=160, h=260, gap=14, lit=())"""
    z = 26

    def __init__(self, x, y, n, t_in, ghost=0, w=160.0, h=260.0, gap=14.0, lit=(), t_out=None, z=None, sfx=True, rise=0.04):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.ghost, self.w, self.h, self.gap = x, y, n, ghost, w, h, gap
        self.lit, self.rise = list(lit), rise

    def x_at(self, k):
        """left edge x of tier k (k may be fractional)"""
        return self.x + k * (self.w + self.gap)

    def width(self, n=None):
        n = self.n + self.ghost if n is None else n
        return n * (self.w + self.gap) - self.gap

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 100, self.y - self.h, self.width() + 200, self.h * 2)

    def cues(self):
        return [("tick", t, 0.3, {}) for (_, _, t) in self.lit] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t_in - 0.01:
            return
        full = int(math.floor(self.n + 1e-9))
        frac = self.n - full
        tot = full + (1 if frac > 1e-6 else 0)
        for k in range(tot):
            u = ease_out_cubic(ramp(t, self.t_in + k * self.rise, 0.25))
            if u <= 0:
                continue
            lit = 0.0
            for (k0, k1, tl) in self.lit:
                if k0 <= k < k1:
                    lit = max(lit, ramp(t, tl + (k - k0) * 0.06, 0.2))
            cut = frac if (k == full and frac > 1e-6) else 1.0
            draw_tier(c, self.x_at(k) + self.w / 2, self.y + (1 - u) * 60, self.w, self.h, a * u, lit, cut=cut)
        for g in range(self.ghost):
            k = tot + g
            u = ramp(t, self.t_in + k * self.rise, 0.25)
            if u > 0:
                draw_tier(c, self.x_at(k) + self.w / 2, self.y, self.w, self.h, a * u, ghost=True)


class Courier(Item):
    """THE ORDER on its way: one steel tiffin carrier (draw_tiffin) travelling the relay. keys = [(t, x, y), ...] sorted:
    between two keys at the same place it waits; between two different places it slides (eased) along the straight
    line, a soft dust trail behind it. tags = [(t, text)]: the code painted on its middle tier changes at t (the relay
    re-codes it at every hand-off). Courier(keys, tags=(), s=0.8, t_in=None)"""
    z = 48

    def __init__(self, keys, tags=(), s=0.8, t_in=None, t_out=None, z=None, sfx=True):
        keys = sorted(keys)
        super().__init__(keys[0][0] if t_in is None else t_in, t_out, z, sfx)
        self.keys, self.tags, self.s = keys, sorted(tags), s

    def pos(self, t):
        K = self.keys
        if t <= K[0][0]:
            return K[0][1], K[0][2], 0.0
        for (t0, x0, y0), (t1, x1, y1) in zip(K, K[1:]):
            if t0 <= t <= t1:
                if abs(x1 - x0) + abs(y1 - y0) < 1:
                    return x0, y0, 0.0
                u = ease_in_out((t - t0) / max(1e-6, t1 - t0))
                return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, math.sin(math.pi * u)
        return K[-1][1], K[-1][2], 0.0

    def bounds(self, res):
        xs = [k[1] for k in self.keys]; ys = [k[2] for k in self.keys]
        return skia.Rect.MakeLTRB(min(xs) - 900, min(ys) - 600, max(xs) + 900, max(ys) + 600)

    def cues(self):
        out = []
        if self.sfx:
            for (t0, x0, y0), (t1, x1, y1) in zip(self.keys, self.keys[1:]):
                if abs(x1 - x0) + abs(y1 - y0) > 1 and t1 - t0 > 0.3:
                    out.append(("slide", t0, 0.25, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, mv = self.pos(t)
        if mv > 0.05:
            # direction of travel: a short dust trail
            x2, y2, _ = self.pos(t - 0.12)
            dx, dy = x - x2, y - y2
            d = math.hypot(dx, dy) or 1.0
            for i in range(4):
                c.drawCircle(x - dx / d * (500 + i * 160), y - dy / d * (500 + i * 160) + 120, 110 - i * 18,
                             paint((236, 220, 190), 0.10 * mv * a, blur=40))
        code = ""
        for (tt, txt) in self.tags:
            if t >= tt:
                code = txt
        draw_tiffin(c, x, y - 40 * mv, self.s, a, code=code, res=res)


def _card(c, R, a, lit, edge=True):
    c.drawRect(R.makeOffset(14, 20), paint((10, 14, 14), 0.30 * a, blur=14))
    c.drawRect(R, paint(_mix((226, 224, 216), PAPER, lit), a))
    c.drawRect(R.makeInset(14, 14), paint(_mix((190, 190, 184), (120, 110, 96), lit), 0.6 * a, stroke=4))
    if edge and lit > 0:
        c.drawRect(skia.Rect.MakeXYWH(R.left(), R.top(), 30, R.height()), paint(ACCENT, a * lit))


class Plate(Item):
    """A printed card laid out pale on the tray from t_in and lit at lit_t (an orange edge, dark type): a title and up to
    two sub lines (subs stay hidden until lit, so nothing is read early). num = a small numeral roundel at the left.
    (x, y) = centre. Plate(x, y, w, h, t_in, lit_t, title, subs=(), size=None, sub_size=None, num=None, align='left')"""
    z = 28

    def __init__(self, x, y, w, h, t_in, lit_t, title, subs=(), size=None, sub_size=None, num=None, align="left",
                 t_out=None, z=None, sfx=True, edge=True, title_font="cond", subs_early=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.title = x, y, w, h, lit_t, title
        self.subs, self.num, self.align, self.edge = list(subs), num, align, edge
        self.size = size or h * 0.36
        self.sub_size = sub_size or max(80, self.size * 0.62)
        self.title_font, self.subs_early = title_font, subs_early

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 2, self.w * 2, self.h * 4)

    def cues(self):
        return [("pop", self.lit_t, 0.35, {})] if (self.sfx and self.lit_t is not None) else []

    def _tx(self):
        return -self.w / 2 + (self.h * 0.95 if self.num else 90)

    def _layout(self, res):
        wmax = self.w / 2 - self._tx() - 60
        s0 = min(self.size, kit.fit(res, self.title, wmax, self.title_font, 0.04))
        ss = [min(self.sub_size, kit.fit(res, s, wmax, "cond", 0.05)) for s in self.subs]
        n = len(self.subs)
        tot = s0 + sum(s * 1.35 for s in ss)
        y0 = -tot / 2 + s0 * 0.86
        ys = [y0]
        yy = y0
        for s in ss:
            yy += s * 1.38
            ys.append(yy)
        return s0, ss, ys

    def texts_for_check(self, res):
        s0, ss, ys = self._layout(res)
        out = []
        w = kit.text_width(res, self.title, s0, self.title_font, 0.04)
        out.append((self.title, s0, self.title_font, (self.x + self._tx() + w / 2, self.y + ys[0])))
        for s, sz, yb in zip(self.subs, ss, ys[1:]):
            w = kit.text_width(res, s, sz, "cond", 0.05)
            out.append((s, sz, "cond", (self.x + self._tx() + w / 2, self.y + yb)))
        if self.num:
            out.append((self.num, self.h * 0.5, "sten", (self.x - self.w / 2 + self.h * 0.5, self.y + self.h * 0.17)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        c.save(); c.translate(self.x, self.y)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        _card(c, R, a, v, self.edge)
        s0, ss, ys = self._layout(res)
        tx = self._tx()
        if self.num:
            cx_ = -self.w / 2 + self.h * 0.5
            c.drawCircle(cx_, 0, self.h * 0.34, paint(_mix((206, 204, 198), ACCENT, v), a))
            draw_text(c, res, self.num, cx_, self.h * 0.17, self.h * 0.46, "sten", _mix((150, 148, 140), (255, 250, 244), v), a, 0.0, "center")
        draw_text(c, res, self.title, tx, ys[0], s0, self.title_font, _mix((168, 168, 162), INK, v), a, 0.04, "left")
        for s, sz, yb in zip(self.subs, ss, ys[1:]):
            sv = 1.0 if self.subs_early else v
            if sv > 0:
                draw_text(c, res, s, tx, yb, sz, "cond", MUTE, a * sv, 0.05, "left")
        c.restore()


class Phone(Item):
    """A GENERIC phone lying on the tray with an order ticket on its screen (no real app, no brand): a plain header bar,
    the side (BUY), the amount, a LIMIT | MARKET switch, an orange BUY button. tap_t: a finger tap ripples on the button;
    sent_t: the button turns to SENT. (x, y) = centre. Phone(x, y, w, h, t_in, amount='₹10,000', tap_t=None, sent_t=None,
    mode_t=())  mode_t = [(t, 'LIMIT' | 'MARKET')] lights one side of the switch from t."""
    z = 30

    def __init__(self, x, y, w, h, t_in, amount="₹10,000", tap_t=None, sent_t=None, mode_t=(), t_out=None, z=None, sfx=True,
                 sent_text="SENT"):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.amount = x, y, w, h, amount
        self.tap_t, self.sent_t, self.mode_t, self.sent_text = tap_t, sent_t, sorted(mode_t), sent_text

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        out = []
        if self.sfx and self.tap_t is not None:
            out.append(("click", self.tap_t, 0.4, {}))
        return out

    def button_xy(self):
        return self.x, self.y + self.h * 0.30

    def texts_for_check(self, res):
        S = self._S()
        return [("BUY", self.w * 0.16, "cond", (self.x, S.top() + self.h * 0.20)),
                (self.amount, self.w * 0.19, "fig", (self.x, S.top() + self.h * 0.36)),
                ("LIMIT", self.w * 0.10, "cond", (self.x - self.w * 0.20, S.top() + self.h * 0.50)),
                ("MARKET", self.w * 0.10, "cond", (self.x + self.w * 0.20, S.top() + self.h * 0.50))]

    def _S(self):
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        return R.makeInset(self.w * 0.06, self.w * 0.06)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        S = draw_phone(c, self.x, self.y, self.w, self.h, a)
        w, h = self.w, self.h
        c.drawRect(skia.Rect.MakeLTRB(S.left(), S.top() + h * 0.02, S.right(), S.top() + h * 0.09), paint((214, 216, 214), a))
        for i in range(3):
            c.drawRoundRect(skia.Rect.MakeXYWH(S.left() + w * 0.08 + i * w * 0.10, S.top() + h * 0.045, w * 0.07, h * 0.02), 8, 8,
                            paint((170, 172, 170), a))
        draw_text(c, res, "BUY", self.x, S.top() + h * 0.20, w * 0.16, "cond", INK, a, 0.08, "center")
        draw_text(c, res, self.amount, self.x, S.top() + h * 0.36, w * 0.19, "fig", INK, a, 0.0, "center")
        c.drawLine(S.left() + w * 0.12, S.top() + h * 0.385, S.right() - w * 0.12, S.top() + h * 0.385, paint(GHOST, a, stroke=6))
        mode = None
        for (tm, m) in self.mode_t:
            if t >= tm:
                mode = (m, tm)
        sw = skia.Rect.MakeLTRB(S.left() + w * 0.08, S.top() + h * 0.445, S.right() - w * 0.08, S.top() + h * 0.525)
        c.drawRoundRect(sw, 30, 30, paint((222, 222, 218), a))
        for side, lab in ((-1, "LIMIT"), (1, "MARKET")):
            half = skia.Rect.MakeLTRB(sw.left() if side < 0 else sw.centerX(), sw.top(), sw.centerX() if side < 0 else sw.right(), sw.bottom())
            on = mode is not None and mode[0] == lab
            if on:
                u = ramp(t, mode[1], 0.25)
                c.drawRoundRect(half.makeInset(8, 8), 26, 26, paint(INK, a * u))
            col = (250, 250, 248) if on else (110, 112, 112)
            draw_text(c, res, lab, half.centerX(), S.top() + h * 0.50, w * 0.10, "cond", col, a, 0.06, "center")
        bx, by = self.button_xy()
        B = skia.Rect.MakeXYWH(S.left() + w * 0.10, by - h * 0.06, S.width() - w * 0.20, h * 0.12)
        sent = self.sent_t is not None and t >= self.sent_t
        c.drawRoundRect(B, 40, 40, paint(_shade(ACCENT, 0.75) if sent else ACCENT, a))
        draw_text(c, res, self.sent_text if sent else "BUY", bx, by + w * 0.045, w * 0.13, "cond", (255, 250, 244), a, 0.08, "center")
        if self.tap_t is not None:
            u = ramp(t, self.tap_t, 0.7)
            if 0 < u < 1:
                c.drawCircle(bx + w * 0.12, by, w * (0.08 + 0.3 * u), paint((40, 40, 40), 0.35 * (1 - u) * a, stroke=10))
                c.drawCircle(bx + w * 0.12, by, w * 0.06, paint((40, 40, 40), 0.25 * (1 - u) * a))


class Clock(Item):
    """A round steel wall clock lying on the tray (from above): a cream dial, twelve ticks, two hands. The hands show
    hm0 (hours, minutes) and, if hm1 is given, turn to it between t0 and t1. (x, y) = centre, r = radius.
    Clock(x, y, r, t_in, hm0=(8, 55), hm1=None, t0=None, t1=None, label=None)"""
    z = 28

    def __init__(self, x, y, r, t_in, hm0=(8, 55), hm1=None, t0=None, t1=None, t_out=None, z=None, sfx=True, lit_t=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.hm0, self.hm1, self.t0, self.t1, self.lit_t = x, y, r, hm0, hm1, t0, t1, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 1.5, self.y - self.r * 1.5, self.r * 3, self.r * 3)

    def cues(self):
        return [("tick", self.t0, 0.3, {})] if (self.sfx and self.t0 is not None) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + 26, y + 38, r * 1.06, paint((10, 14, 14), 0.40 * a, blur=26))
        c.drawCircle(x, y, r * 1.06, _vgrad(x - r, y - r, x + r, y + r, [STEEL_HI, (180, 184, 188), (110, 116, 120)], None, a))
        c.drawCircle(x, y, r * 0.95, paint((250, 246, 236), a))
        for i in range(12):
            ang = i / 12 * 2 * math.pi
            r0 = r * (0.78 if i % 3 == 0 else 0.84)
            c.drawLine(x + math.sin(ang) * r0, y - math.cos(ang) * r0, x + math.sin(ang) * r * 0.90, y - math.cos(ang) * r * 0.90,
                       paint(INK, a, stroke=r * (0.05 if i % 3 == 0 else 0.025)))
        hm = self.hm0
        mins = hm[0] * 60 + hm[1]
        if self.hm1 is not None and self.t0 is not None:
            m1 = self.hm1[0] * 60 + self.hm1[1]
            mins = mins + (m1 - mins) * ease_in_out(ramp(t, self.t0, max(0.05, self.t1 - self.t0)))
        ah = (mins / 60.0) / 12 * 2 * math.pi
        am = (mins % 60) / 60 * 2 * math.pi
        hp = paint(INK, a, stroke=r * 0.07); hp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x, y, x + math.sin(ah) * r * 0.48, y - math.cos(ah) * r * 0.48, hp)
        mp = paint(ACCENT if (self.lit_t is not None and t >= self.lit_t) else INK, a, stroke=r * 0.045); mp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x, y, x + math.sin(am) * r * 0.74, y - math.cos(am) * r * 0.74, mp)
        c.drawCircle(x, y, r * 0.06, paint(ACCENT, a))


class DayStrip(Item):
    """The trading day on ONE scale: a strip from 9:00 to 15:30 (true scale), the pre-open (9:00-9:15) a sliver at the
    left, magnified in a callout above it (orders in 9:00-9:10, match 9:10-9:12, buffer 9:12-9:15), the normal market
    filling the rest. (x, y) = left end, centre; w = full width. Lit parts: pre_t (the sliver + callout), norm_t (the
    rest). DayStrip(x, y, w, t_in, pre_t, norm_t, h=150)"""
    z = 26

    def __init__(self, x, y, w, t_in, pre_t, norm_t, h=150.0, callout_w=1500.0, labels=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.pre_t, self.norm_t, self.cw = x, y, w, h, pre_t, norm_t, callout_w
        self.labels = labels or ("ORDERS IN", "MATCH", "BUFFER")

    def px(self, hh, mm):
        return self.x + self.w * ((hh * 60 + mm) - 540) / 390.0

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - 1200, self.w + 600, 1600)

    def cues(self):
        return [("tick", self.pre_t, 0.3, {}), ("tick", self.norm_t, 0.3, {})] if self.sfx else []

    def callout(self):
        """(x0, y0, x1, y1) of the magnified pre-open strip"""
        return self.x, self.y - 640, self.x + self.cw, self.y - 640 + self.h

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        R = skia.Rect.MakeXYWH(x, y - h / 2, w, h)
        c.drawRect(R.makeOffset(10, 16), paint((10, 14, 14), 0.25 * a, blur=10))
        c.drawRect(R, paint((226, 226, 222), a))
        x15 = self.px(9, 15)
        u = ramp(t, self.norm_t, 0.6)
        if u > 0:
            c.drawRect(skia.Rect.MakeLTRB(x15, y - h / 2, x15 + (x + w - x15) * u, y + h / 2), paint(INK, 0.85 * a))
        v = ramp(t, self.pre_t, 0.3)
        c.drawRect(skia.Rect.MakeLTRB(x, y - h / 2, x15, y + h / 2), paint(_mix(GHOST, ACCENT, v), a))
        c.drawRect(R, paint((110, 114, 118), 0.8 * a, stroke=5))
        # the hour ticks along the bottom edge
        for hh in range(9, 16):
            xx = self.px(hh, 0)
            c.drawLine(xx, y + h / 2, xx, y + h / 2 + 50, paint(MUTE, a, stroke=6))
        # the callout: the 15 minutes, magnified
        if v > 0:
            X0, Y0, X1, Y1 = self.callout()
            cw = X1 - X0
            p = skia.Path(); p.moveTo(x, y - h / 2); p.lineTo(X0, Y1); p.moveTo(x15, y - h / 2); p.lineTo(X1, Y1)
            c.drawPath(p, paint(ACCENT, 0.7 * a * v, stroke=6))
            parts = ((0, 10, 1.0), (10, 12, 0.72), (12, 15, 0.45))
            for i, (m0, m1, al) in enumerate(parts):
                rr = skia.Rect.MakeLTRB(X0 + cw * m0 / 15, Y0, X0 + cw * m1 / 15 - 8, Y1)
                c.drawRect(rr, paint(ACCENT, al * a * v))


# ====================================================================== stage-2 items (chapters II-III: real objects on the trays)

def _keys_at(keys, t):
    """keys = [(t, x, y, rot)] sorted: eased position between keys; returns x, y, rot, moving (0..1 bump)"""
    if t <= keys[0][0]:
        return keys[0][1], keys[0][2], keys[0][3], 0.0
    for (t0, x0, y0, r0), (t1, x1, y1, r1) in zip(keys, keys[1:]):
        if t0 <= t <= t1:
            if abs(x1 - x0) + abs(y1 - y0) + abs(r1 - r0) < 0.5:
                return x0, y0, r0, 0.0
            u = ease_in_out((t - t0) / max(1e-6, t1 - t0))
            return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, r0 + (r1 - r0) * u, math.sin(math.pi * u)
    k = keys[-1]
    return k[1], k[2], k[3], 0.0


SLIP_W, SLIP_H = 760.0, 240.0


class Slip(Item):
    """A paper ORDER SLIP (a GENERIC EXAMPLE: no company, no ticker): side (BUY / SELL), price, and the stamp the
    exchange puts on it on receipt (a number and a time, mono, in a ruled box). keys = [(t, x, y, rot)]: it slides
    between keys (lifted a little while it moves); stamp_t: the stamp is pressed on (None = blank, 'pre' = stamped
    from the start); tag = (text, t) an orange corner tag (YOURS, LIMIT); lit = [(t_on, t_off)] an orange edge;
    mark = [(t, 'ring')] rings the stamp. Slip(keys, t_in, side, price, num, time, stamp_t=None, tag=None, lit=())"""
    z = 32

    def __init__(self, keys, t_in, side, price, num="", time="", stamp_t=None, tag=None, lit=(), ring=(), w=SLIP_W,
                 h=SLIP_H, t_out=None, z=None, sfx=True, fade_in=0.25, hide=()):
        super().__init__(t_in, t_out, z, sfx)
        self.hide = list(hide)                                    # [(t0, t1)]: covered (in a pile): not read, not checked
        self.keys = sorted(keys)
        self.side, self.price, self.num, self.time = side, price, num, time
        self.stamp_t, self.tag, self.lit, self.ring, self.w, self.h = stamp_t, tag, list(lit), list(ring), w, h
        self.fade_in = fade_in

    def pos(self, t):
        return _keys_at(self.keys, t)

    def bounds(self, res):
        xs = [k[1] for k in self.keys]; ys = [k[2] for k in self.keys]
        return skia.Rect.MakeLTRB(min(xs) - self.w, min(ys) - self.h * 1.5, max(xs) + self.w, max(ys) + self.h * 1.5)

    def cues(self):
        out = []
        if self.sfx:
            for (t0, x0, y0, _), (t1, x1, y1, _) in zip(self.keys, self.keys[1:]):
                if abs(x1 - x0) + abs(y1 - y0) > 1 and t0 >= self.t_in:
                    out.append(("slide", t0, 0.10, {}))
        return out

    def _stamped(self, t):
        if self.stamp_t == "pre":
            return 1.0
        if self.stamp_t is None:
            return 0.0
        return ramp(t, self.stamp_t, 0.06)

    def texts_for_check(self, res, t=None):
        if t is not None:
            if any(h0 <= t < h1 for (h0, h1) in self.hide) or self.pos(t)[3] > 0.02:
                return []                                         # covered by a later slip in a pile, or sliding
        x, y, rot, _ = self.pos(self.keys[-1][0] if t is None else t)
        L = x - self.w / 2
        ws = kit.text_width(res, self.side, 76, "cond", 0.06); wp = kit.text_width(res, self.price, 104, "fig", 0.0)
        out = [(self.side, 76, "cond", (L + 70 + ws / 2, y - self.h / 2 + 92)),
               (self.price, 104, "fig", (L + 70 + wp / 2, y + self.h / 2 - 46))]
        if t is None or self._stamped(t) > 0.5:
            sx = L + self.w - 160
            out += [(self.num, 66, "mono", (sx, y - 12)), (self.time, 66, "mono", (sx, y + 66))]
        if self.tag and (t is None or t >= self.tag[1]):
            xs = L + 70 + kit.text_width(res, self.side + " · ", 76, "cond", 0.06)
            wt = kit.text_width(res, self.tag[0], 76, "cond", 0.06)
            out.append((self.tag[0], 76, "cond", (xs + wt / 2, y - self.h / 2 + 92)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, self.fade_in)
        if a <= 0:
            return
        x, y, rot, mv = self.pos(t)
        w, h = self.w, self.h
        lift = mv
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(1 + 0.04 * lift, 1 + 0.04 * lift)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.drawRect(R.makeOffset(12 + 30 * lift, 18 + 44 * lift), paint((10, 14, 14), (0.30 + 0.08 * lift) * a, blur=12 + 18 * lift))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 700.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((150, 140, 120), 0.55 * a, stroke=4))
        # the side band: BUY solid ink, SELL an open band with ink edges
        band = skia.Rect.MakeXYWH(-w / 2, -h / 2, 34, h)
        if self.side == "BUY":
            c.drawRect(band, paint(INK, 0.88 * a))
        else:
            c.drawRect(band, paint((226, 222, 212), a))
            c.drawRect(band.makeInset(5, 5), paint(INK, 0.85 * a, stroke=8))
        L = -w / 2 + 70
        draw_text(c, res, self.side, L, -h / 2 + 92, 76, "cond", MUTE, a, 0.06, "left")
        if self.tag and t >= self.tag[1]:                         # the inline tag: "BUY · YOURS", "BUY · LIMIT"
            u = ramp(t, self.tag[1], 0.25)
            xs = L + kit.text_width(res, self.side + " · ", 76, "cond", 0.06)
            draw_text(c, res, "·", L + kit.text_width(res, self.side + " ", 76, "cond", 0.06), -h / 2 + 92, 76, "cond", MUTE, a * u, 0.0, "left")
            draw_text(c, res, self.tag[0], xs, -h / 2 + 92, 76, "cond", ACCENT_DEEP, a * u, 0.06, "left")
        draw_text(c, res, self.price, L, h / 2 - 46, 104, "fig", INK, a, 0.0, "left")
        # the receipt stamp: a ruled box, the number and the time (pressed on at stamp_t)
        s = self._stamped(t)
        if s > 0:
            k = 1.0 + 0.25 * (1 - ease_out_cubic(ramp(t, self.stamp_t, 0.12))) if self.stamp_t not in (None, "pre") else 1.0
            sx = w / 2 - 160
            c.save(); c.translate(sx, 10); c.rotate(-4); c.scale(k, k)
            ink = (52, 58, 78)
            B = skia.Rect.MakeXYWH(-120, -98, 240, 196)
            c.drawRoundRect(B, 14, 14, paint(ink, 0.80 * a * s, stroke=7))
            c.drawRoundRect(B.makeInset(14, 14), 8, 8, paint(ink, 0.45 * a * s, stroke=3))
            draw_text(c, res, self.num, 0, -22, 66, "mono", ink, 0.92 * a * s, 0.0, "center")
            draw_text(c, res, self.time, 0, 56, 66, "mono", ink, 0.92 * a * s, 0.0, "center")
            c.restore()
            for (tr, kind) in self.ring:
                u = ease_out_cubic(ramp(t, tr, 0.3))
                if u > 0:
                    R2 = skia.Rect.MakeXYWH(sx - 165, 10 - 140, 330, 280)
                    p = paint(ACCENT, a, stroke=12); _chalky(p, True)
                    ov = skia.Path(); ov.addOval(R2)
                    c.drawPath(partial_path(ov, u), p)
        # orange edge when lit
        lv = 0.0
        for (t_on, t_off) in self.lit:
            lv = max(lv, ramp(t, t_on, 0.25) * (1 - (ramp(t, t_off, 0.3) if t_off is not None else 0.0)))
        if lv > 0:
            c.drawRect(R.makeOutset(10, 10), paint(ACCENT, a * lv, stroke=14))
        c.restore()


class Stamper(Item):
    """A rubber stamp (a turned wooden knob on a rubber block, seen from above) resting on its ink pad (a steel tin).
    hits = [(t, x, y)]: it lifts off, travels, presses at t (the slip's stamp is pressed on at the same t) and, after
    the last hit, goes back to the pad. Stamper(pad_xy, hits, t_in, travel=0.22)"""
    z = 50

    def __init__(self, pad_xy, hits, t_in, t_out=None, travel=0.22, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.pad = pad_xy
        self.hits = sorted(hits)
        self.travel = travel
        px, py = pad_xy
        keys = [(t_in - 1.0, px, py, 0.0)]
        prev = (px, py)
        for i, (th, hx, hy) in enumerate(self.hits):
            t_dep = th - self.travel
            if t_dep > keys[-1][0] + 0.02:
                keys.append((t_dep, prev[0], prev[1], 0.0))
            keys.append((th, hx, hy, 0.0))
            keys.append((th + 0.07, hx, hy, 0.0))
            prev = (hx, hy)
            nxt = self.hits[i + 1][0] if i + 1 < len(self.hits) else None
            if nxt is None or nxt - th >= 2 * self.travel + 0.22:        # back to the pad (re-inked) between hits
                keys.append((th + 0.07 + self.travel, px, py, 0.0))
                prev = (px, py)
        self.keys = keys

    def bounds(self, res):
        xs = [k[1] for k in self.keys]; ys = [k[2] for k in self.keys]
        return skia.Rect.MakeLTRB(min(xs) - 500, min(ys) - 500, max(xs) + 500, max(ys) + 500)

    def cues(self):
        return [("stamp", th, 0.22, {}) for (th, _, _) in self.hits] if self.sfx else []

    def _lift(self, t):
        """0 resting / pressed, 1 lifted (between hits it rises and falls)"""
        best = 1.0
        for (th, _, _) in self.hits:
            best = min(best, clamp(abs(t - th) / 0.12))
        if not self.hits:
            return 0.0
        x, y, _r, _mv = _keys_at(self.keys, t)
        best = min(best, clamp(math.hypot(x - self.pad[0], y - self.pad[1]) / 180.0))   # it settles on the pad
        return ease_in_out(best)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        # the ink pad (a steel tin with a dark felt pad)
        px, py = self.pad
        P = skia.Rect.MakeXYWH(px - 210, py - 150, 420, 300)
        c.drawRoundRect(P.makeOffset(16, 24), 30, 30, paint((10, 14, 14), 0.35 * a, blur=14))
        c.drawRoundRect(P, 30, 30, _vgrad(0, P.top(), 0, P.bottom(), [STEEL_HI, (176, 180, 184), (120, 126, 130)], [0, 0.5, 1], a))
        c.drawRoundRect(P.makeInset(34, 34), 16, 16, paint((40, 44, 56), a))
        c.drawRoundRect(P.makeInset(34, 34), 16, 16, paint((80, 86, 100), 0.5 * a, stroke=4))
        x, y, _r, _mv = _keys_at(self.keys, t)
        lift = self._lift(t)
        s = 1.0 + 0.10 * lift
        c.save(); c.translate(x, y)
        # shadow grows and moves away as it lifts
        c.drawRoundRect(skia.Rect.MakeXYWH(-150 + 20 + 70 * lift, -95 + 30 + 100 * lift, 300, 190), 24, 24,
                        paint((10, 14, 14), (0.40 - 0.14 * lift) * a, blur=14 + 26 * lift))
        c.scale(s, s)
        B = skia.Rect.MakeXYWH(-150, -95, 300, 190)                    # the wooden mount on the rubber block
        c.drawRoundRect(B, 22, 22, _vgrad(B.left(), B.top(), B.right(), B.bottom(), [(196, 150, 98), (150, 104, 62), (104, 70, 40)], [0, 0.5, 1], a))
        c.drawRoundRect(B, 22, 22, paint((70, 46, 26), 0.8 * a, stroke=5))
        c.drawCircle(14, 20, 92, paint((10, 14, 14), 0.30 * a, blur=10))
        c.drawCircle(0, 0, 90, _vgrad(-90, -90, 90, 90, [(232, 196, 140), (176, 124, 74), (110, 72, 40)], None, a))
        c.drawCircle(-26, -28, 26, paint((255, 238, 200), 0.40 * a))
        c.restore()


class Twine(Item):
    """An orange cord (the relay's tying string) drawn on from a to b with a slight sag; knot=True ties a small knot at
    the middle as it finishes; t_out lets it fall away (fades). Twine(a, b, t_in, dur=0.45, sag=40, width=14)"""
    z = 52

    def __init__(self, a, b, t_in, dur=0.45, sag=40.0, width=14.0, rgb=ACCENT, knot=True, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.dur, self.sag, self.wd, self.rgb, self.knot = a, b, dur, sag, width, rgb, knot

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.a, self.b
        return skia.Rect.MakeLTRB(min(x0, x1) - 300, min(y0, y1) - 300, max(x0, x1) + 300, max(y0, y1) + 300 + self.sag)

    def cues(self):
        return [("pencil", self.t_in, 0.25, {})] if self.sfx else []

    def mid(self):
        (x0, y0), (x1, y1) = self.a, self.b
        return (x0 + x1) / 2, (y0 + y1) / 2 + self.sag / 2

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        (x0, y0), (x1, y1) = self.a, self.b
        p = skia.Path(); p.moveTo(x0, y0); p.quadTo((x0 + x1) / 2, (y0 + y1) / 2 + self.sag, x1, y1)
        part = partial_path(p, u)
        shp = skia.Path(part); shp.offset(10, 16)
        c.drawPath(shp, paint((10, 14, 14), 0.30 * a, stroke=self.wd, blur=6))
        c.drawPath(part, paint(_shade(self.rgb, 0.70), a, stroke=self.wd + 4))
        c.drawPath(part, paint(self.rgb, a, stroke=self.wd))
        tw = paint(_shade(self.rgb, 1.25), 0.75 * a, stroke=self.wd * 0.35)
        tw.setPathEffect(skia.DashPathEffect.Make([self.wd * 0.9, self.wd * 1.1], 0))
        c.drawPath(part, tw)
        if self.knot and u >= 0.999:
            k = ease_out_back(ramp(t, self.t_in + self.dur, 0.25))
            mx, my = self.mid()
            c.drawCircle(mx + 8, my + 12, 30 * k, paint((10, 14, 14), 0.3 * a, blur=6))
            c.drawCircle(mx, my, 30 * k, paint(_shade(self.rgb, 0.80), a))
            tail = paint(self.rgb, a, stroke=self.wd * 0.9)
            c.drawLine(mx, my, mx - 40 * k, my + 90 * k, tail)
            c.drawLine(mx, my, mx + 46 * k, my + 84 * k, tail)


class Paperweight(Item):
    """A brass paperweight (a domed disc seen from above) set down at t_in: it comes down from above (scale 1.35 -> 1,
    the shadow tightening) with a small bounce (sound 'drop'). Paperweight(x, y, r, t_in)"""
    z = 54

    def __init__(self, x, y, r, t_in, t_out=None, z=None, sfx=True):
        super().__init__(t_in - 0.35, t_out, z, sfx)
        self.x, self.y, self.r, self.t_land = x, y, r, t_in

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 2.5, self.y - self.r * 2.5, self.r * 5, self.r * 5)

    def cues(self):
        return [("drop", self.t_land, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.12)
        if a <= 0:
            return
        u = ramp(t, self.t_in, self.t_land - self.t_in)
        h = (1 - u * u)                                              # height above the slip
        if t > self.t_land:
            h = 0.06 * math.sin(math.pi * clamp((t - self.t_land) / 0.22)) * (1 - clamp((t - self.t_land) / 0.22))
        s = 1 + 0.35 * h
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + 26 + 120 * h, y + 36 + 160 * h, r * (1.0 + 0.1 * h), paint((10, 14, 14), (0.45 - 0.25 * h) * a, blur=16 + 40 * h))
        c.save(); c.translate(x, y); c.scale(s, s)
        c.drawCircle(0, 0, r, _vgrad(-r, -r, r, r, [(255, 236, 170), (214, 168, 76), (132, 92, 30)], [0, 0.45, 1], a))
        c.drawCircle(0, 0, r * 0.80, paint((120, 84, 26), 0.45 * a, stroke=6))
        c.drawCircle(-r * 0.32, -r * 0.34, r * 0.28, paint((255, 250, 220), 0.45 * a, blur=10))
        c.restore()


class FaceCard(Item):
    """A paper party card (BUYER / SELLER: never a named or drawn person) lying face up: its title and a NAME line left
    blank; at flip_t it turns over (scale x 1 -> 0 -> 1) to its plain back (a fine cross-hatch and a big '?').
    lit_t: an orange edge. FaceCard(x, y, w, h, t_in, title, flip_t=None, lit_t=None)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, title, flip_t=None, lit_t=None, t_out=None, z=None, sfx=True, back_label="HIDDEN"):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.title, self.flip_t, self.lit_t = x, y, w, h, title, flip_t, lit_t
        self.back_label = back_label

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("slide", self.flip_t, 0.18, {})] if (self.sfx and self.flip_t is not None) else []

    def _phase(self, t):
        if self.flip_t is None:
            return 0.0
        return ease_in_out(ramp(t, self.flip_t, 0.45))

    def texts_for_check(self, res, t=None):
        back = t is not None and self._phase(t) > 0.5
        if back:
            return [("?", 260, "sten", (self.x, self.y + 60)), (self.back_label, 76, "cond", (self.x, self.y + self.h / 2 - 70))]
        return [(self.title, 104, "cond", (self.x, self.y - self.h / 2 + 150)), ("NAME", 76, "cond", (self.x - self.w / 2 + 120, self.y + 70))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        ph = self._phase(t)
        sx = abs(math.cos(math.pi * ph))
        back = ph > 0.5
        lift = math.sin(math.pi * ph)
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y - 30 * lift); c.scale(max(0.02, sx), 1.0)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.drawRoundRect(R.makeOffset(14 + 40 * lift, 20 + 50 * lift), 30, 30, paint((10, 14, 14), 0.32 * a, blur=14 + 20 * lift))
        if not back:
            pp = skia.Paint(); pp.setAlphaf(a)
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, 30, 30), skia.ClipOp.kIntersect, True)
            _tile(c, paper_tex(), R, 700.0, pp, off=(R.left(), R.top()))
            c.restore()
            c.drawRoundRect(R, 30, 30, paint((150, 140, 120), 0.6 * a, stroke=5))
            draw_text(c, res, self.title, 0, -h / 2 + 150, 104, "cond", INK, a, 0.08, "center")
            c.drawLine(-w / 2 + 90, -h / 2 + 200, w / 2 - 90, -h / 2 + 200, paint(MUTE, 0.5 * a, stroke=4))
            draw_text(c, res, "NAME", -w / 2 + 70, 70, 76, "cond", MUTE, a, 0.06, "left")
            ln = paint(MUTE, 0.7 * a, stroke=5); ln.setPathEffect(skia.DashPathEffect.Make([18, 14], 0))
            c.drawLine(-w / 2 + 70, 140, w / 2 - 70, 140, ln)
            c.drawLine(-w / 2 + 70, 260, w / 2 - 70, 260, ln)
        else:
            c.drawRoundRect(R, 30, 30, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(92, 98, 108), (60, 64, 72), (44, 48, 54)], [0, 0.5, 1], a))
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(R.makeInset(30, 30), 18, 18), skia.ClipOp.kIntersect, True)
            hp = paint((150, 156, 166), 0.22 * a, stroke=4)
            for k in range(-30, 30):
                c.drawLine(-w / 2 + k * 46, -h / 2, -w / 2 + k * 46 + h, h / 2, hp)
                c.drawLine(-w / 2 + k * 46, h / 2, -w / 2 + k * 46 + h, -h / 2, hp)
            c.restore()
            c.drawRoundRect(R.makeInset(30, 30), 18, 18, paint((200, 204, 210), 0.5 * a, stroke=4))
            draw_text(c, res, "?", 0, 60, 260, "sten", (236, 238, 240), a, 0.0, "center")
            draw_text(c, res, self.back_label, 0, h / 2 - 70, 76, "cond", (220, 224, 228), a, 0.10, "center")
        if self.lit_t is not None and t >= self.lit_t:
            c.drawRoundRect(R.makeOutset(10, 10), 36, 36, paint(ACCENT, a * ramp(t, self.lit_t, 0.25), stroke=14))
        c.restore()


class DotGrid(Item):
    """A TRUE-SCALE tally: n dots in cols x rows (one dot = one stated unit), laid out as faint rings from t_in and
    filled one by one at `rate` per second from t_fill (dot k at t_fill + k / rate); the newest dots flash orange and
    settle to ink. DotGrid(x, y, cols, rows, t_in, t_fill, rate, pitch=26, r=8)  (x, y) = top-left."""
    z = 30

    def __init__(self, x, y, cols, rows, t_in, t_fill, rate, pitch=26.0, r=8.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.rows, self.t_fill, self.rate, self.pitch, self.r = x, y, cols, rows, t_fill, rate, pitch, r
        self.n = cols * rows

    def width(self):
        return (self.cols - 1) * self.pitch

    def height(self):
        return (self.rows - 1) * self.pitch

    def t_full(self):
        return self.t_fill + self.n / self.rate

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 200, self.width() + 400, self.height() + 400)

    def cues(self):
        return [("ticks", self.t_fill, 0.30, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        P = skia.Rect.MakeXYWH(self.x - 60, self.y - 60, self.width() + 120, self.height() + 120)
        c.drawRect(P.makeOffset(12, 18), paint((10, 14, 14), 0.25 * a, blur=12))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), P, 700.0, pp, off=(P.left(), P.top()))
        c.drawRect(P, paint((150, 140, 120), 0.5 * a, stroke=4))
        k_lit = int(clamp((t - self.t_fill) * self.rate, 0, self.n)) if t >= self.t_fill else 0
        ghost = paint((190, 184, 172), 0.9 * a, stroke=3)
        inkp = paint(INK, 0.92 * a)
        pts_g, pts_i = [], []
        for k in range(self.n):
            cx = self.x + (k % self.cols) * self.pitch
            cy = self.y + (k // self.cols) * self.pitch
            if k < k_lit:
                pts_i.append((k, cx, cy))
            else:
                pts_g.append((cx, cy))
        for (cx, cy) in pts_g:
            c.drawCircle(cx, cy, self.r, ghost)
        for (k, cx, cy) in pts_i:
            age = t - (self.t_fill + k / self.rate)
            if age < 0.18:
                c.drawCircle(cx, cy, self.r * 1.25, paint(ACCENT, a))
            else:
                c.drawCircle(cx, cy, self.r, inkp)


class Bar(Item):
    """One flat bar on a common scale (x = left end, y = centre): the scale's full length w laid out as a faint dashed
    outline from t_in, filled left -> right to w * frac from t_fill over dur. Bar(x, y, w, h, t_in, t_fill, rgb=INK, frac=1)"""
    z = 28

    def __init__(self, x, y, w, h, t_in, t_fill, rgb=INK, dur=0.35, frac=1.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_fill, self.rgb, self.dur, self.frac = x, y, w, h, t_fill, rgb, dur, frac

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 100, self.y - self.h, self.w + 200, self.h * 2)

    def cues(self):
        return [("tick", self.t_fill, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x, self.y - self.h / 2, self.w, self.h)
        g = paint((112, 118, 124), 0.8 * a, stroke=6); g.setPathEffect(skia.DashPathEffect.Make([26, 18], 0))
        c.drawRect(R, paint((255, 255, 255), 0.14 * a))
        c.drawRect(R, g)
        u = ease_out_cubic(ramp(t, self.t_fill, self.dur))
        if u > 0:
            F_ = skia.Rect.MakeXYWH(self.x, self.y - self.h / 2, self.w * self.frac * u, self.h)
            c.drawRect(F_.makeOffset(10, 14), paint((10, 14, 14), 0.25 * a, blur=10))
            c.drawRect(F_, _vgrad(0, F_.top(), 0, F_.bottom(), [_shade(self.rgb, 1.25), self.rgb, _shade(self.rgb, 0.75)], [0, 0.5, 1], a))


class BanyanLeaf(Item):
    """A dried banyan leaf lying on the tray (a prop: ovate, leathery, a blunt tip, a pale midrib and veins), set down
    at t_in (it drifts in a little and settles). BanyanLeaf(x, y, size, t_in, rot=-18)"""
    z = 26

    def __init__(self, x, y, size, t_in, rot=-18.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.size, self.rot = x, y, size, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.size, self.y - self.size, self.size * 2, self.size * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.4)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.6))
        s = self.size
        c.save(); c.translate(self.x - 60 * (1 - u), self.y - 40 * (1 - u)); c.rotate(self.rot - 8 * (1 - u))
        L, W2 = s * 0.95, s * 0.36                                   # half length, half width
        p = skia.Path()
        p.moveTo(-L, 0)
        p.cubicTo(-L * 0.80, -W2 * 1.15, L * 0.55, -W2 * 1.25, L * 0.92, -W2 * 0.20)
        p.quadTo(L * 1.02, 0, L * 0.92, W2 * 0.20)
        p.cubicTo(L * 0.55, W2 * 1.25, -L * 0.80, W2 * 1.15, -L, 0)
        p.close()
        c.save(); c.translate(26, 40); c.drawPath(p, paint((10, 14, 14), 0.35 * a, blur=16)); c.restore()
        c.drawPath(p, _vgrad(-L, -W2, L, W2, [(186, 160, 102), (150, 122, 70), (112, 86, 48)], [0, 0.55, 1], a))
        c.drawPath(p, paint((92, 70, 38), 0.75 * a, stroke=6))
        vein = paint((222, 204, 160), 0.80 * a, stroke=9)
        c.drawLine(-L - 70, 4, L * 0.88, 0, vein)                    # the midrib and a short stalk
        thin = paint((212, 192, 146), 0.55 * a, stroke=4)
        for k in range(1, 7):
            xk = -L + 2 * L * k / 7.4
            for sgn in (-1, 1):
                q = skia.Path(); q.moveTo(xk, 0)
                q.quadTo(xk + L * 0.10, sgn * W2 * 0.45, xk + L * 0.24, sgn * W2 * 0.78)
                c.drawPath(q, thin)
        c.restore()


class StrongBox(Item):
    """A steel strongbox lying on the tray, seen from above, shut with a brass padlock. unlock_t: the shackle lifts and
    the lock drops away; open_t: the lid (hinged at the box's top edge) swings up and over (its projection shrinks to the
    hinge, then shows its lining beyond it) and the dark felt inside shows (self.inner, a world rect, takes a slip drawn
    on top by the caller). StrongBox(x, y, w, h, t_in, unlock_t, open_t)"""
    z = 27

    def __init__(self, x, y, w, h, t_in, unlock_t, open_t, t_out=None, z=None, sfx=True, label=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.unlock_t, self.open_t, self.label = x, y, w, h, unlock_t, open_t, label
        self.inner = skia.Rect.MakeXYWH(x - w / 2 + 70, y - h / 2 + 70, w - 140, h - 140)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 1.6, self.w * 2, self.h * 3)

    def cues(self):
        return [("click", self.unlock_t, 0.35, {}), ("slide", self.open_t, 0.25, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        c.drawRoundRect(R.makeOffset(40, 56), 40, 40, paint((10, 14, 14), 0.45 * a, blur=30))
        c.drawRoundRect(R, 40, 40, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(150, 156, 162), (104, 110, 116), (70, 74, 80)], [0, 0.5, 1], a))
        c.drawRoundRect(R, 40, 40, paint((40, 44, 48), 0.8 * a, stroke=8))
        # the inside (dark felt), seen once the lid moves
        ang = 100.0 * ease_in_out(ramp(t, self.open_t, 0.6))
        if ang > 0:
            I = self.inner
            c.drawRoundRect(I, 20, 20, paint((36, 38, 44), a))
            c.drawRoundRect(I, 20, 20, paint((14, 16, 20), 0.7 * a, stroke=10, blur=6))
        # the lid: hinged at the top edge
        cosv = math.cos(math.radians(ang))
        top = R.top()
        ly = top + h * cosv
        if ang < 90:
            Lr = skia.Rect.MakeLTRB(R.left(), top, R.right(), ly)
            if Lr.height() > 2:
                c.drawRoundRect(Lr, 40, 40, _vgrad(Lr.left(), Lr.top(), Lr.right(), Lr.bottom(),
                                                   [(214, 218, 222), (168, 174, 178), (120, 126, 130)], [0, 0.5, 1], a))
                c.drawRoundRect(Lr, 40, 40, paint((60, 64, 68), 0.8 * a, stroke=8))
                for rx in (Lr.left() + 70, Lr.right() - 70):            # rivets
                    for ry in (Lr.top() + 60, Lr.bottom() - 60):
                        if Lr.height() > 160:
                            c.drawCircle(rx, ry, 14, paint((90, 94, 98), a))
                            c.drawCircle(rx - 4, ry - 4, 6, paint((240, 240, 240), 0.6 * a))
                if self.label and Lr.height() > h * 0.5:
                    draw_text(c, res, self.label, x, (Lr.top() + Lr.bottom()) / 2 + 30, 84, "cond", (40, 44, 48), a * clamp((cosv - 0.5) * 2),
                              0.08, "center")
        else:
            Lr = skia.Rect.MakeLTRB(R.left(), ly, R.right(), top)
            if Lr.height() > 2:
                c.drawRoundRect(Lr.makeOffset(20, -10), 40, 40, paint((10, 14, 14), 0.35 * a, blur=20))
                c.drawRoundRect(Lr, 40, 40, _vgrad(Lr.left(), Lr.top(), Lr.right(), Lr.bottom(),
                                                   [(96, 100, 106), (76, 80, 86)], [0, 1], a))
                c.drawRoundRect(Lr.makeInset(30, 18), 20, 20, paint((44, 46, 52), a))
        # the padlock on the front edge (bottom): the shackle lifts, then the lock drops away
        if ang < 60:
            v = ease_in_out(ramp(t, self.unlock_t, 0.25))
            gone = ease_in_out(ramp(t, self.unlock_t + 0.25, 0.35))
            la = a * (1 - gone)
            if la > 0:
                bx, by = x, R.bottom() + 40 + 120 * gone
                c.drawRoundRect(skia.Rect.MakeXYWH(bx - 90 + 16, by - 20 + 24, 180, 170), 30, 30, paint((10, 14, 14), 0.35 * la, blur=12))
                sh = paint((150, 154, 158), la, stroke=26); sh.setStrokeCap(skia.Paint.kButt_Cap)
                arc = skia.Path(); arc.addArc(skia.Rect.MakeXYWH(bx - 60, by - 120 - 70 * v, 120, 150), 180, 180)
                c.drawPath(arc, sh)
                c.drawLine(bx - 60, by - 45 - 70 * v, bx - 60, by + 10 - 70 * v, sh)
                if v < 0.5:
                    c.drawLine(bx + 60, by - 45, bx + 60, by + 10, sh)
                c.drawRoundRect(skia.Rect.MakeXYWH(bx - 90, by - 20, 180, 170), 30, 30,
                                _vgrad(bx - 90, by - 20, bx + 90, by + 150, [(252, 226, 150), (206, 160, 70), (130, 90, 30)], None, la))
                c.drawCircle(bx, by + 55, 18, paint((70, 46, 16), la))
                c.drawRect(skia.Rect.MakeXYWH(bx - 6, by + 60, 12, 40), paint((70, 46, 16), la))


class PriceSketch(Item):
    """A small price line on a paper card: an ILLUSTRATION of one share's price falling (no company, no ticker, no
    real data). pts = [(fx, fy)] in 0..1 of the plot (fy 0 = top); drawn on from t_draw over dur; fall_from = the index
    where the fall starts: from fall_t a dashed level and an orange bracket mark the drop. PriceSketch(x, y, w, h,
    t_in, t_draw, pts, fall_from, fall_t)"""
    z = 29

    def __init__(self, x, y, w, h, t_in, t_draw, pts, fall_from, fall_t, dur=0.9, fall_draw=None, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_draw, self.pts, self.fall_from, self.fall_t, self.dur = x, y, w, h, t_draw, pts, fall_from, fall_t, dur
        self.fall_draw = fall_draw                                   # None: one stroke; else the fall is drawn from fall_draw
        self.P = skia.Rect.MakeXYWH(x - w / 2 + 90, y - h / 2 + 90, w - 180, h - 200)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pencil", self.t_draw, 0.3, {})] if self.sfx else []

    def xy(self, i):
        fx, fy = self.pts[i]
        return self.P.left() + fx * self.P.width(), self.P.top() + fy * self.P.height()

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(16, 24), paint((10, 14, 14), 0.30 * a, blur=14))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 800.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((150, 140, 120), 0.5 * a, stroke=4))
        P = self.P
        gp = paint((200, 192, 178), 0.8 * a, stroke=3)
        for k in range(1, 5):
            yy = P.top() + P.height() * k / 5
            c.drawLine(P.left(), yy, P.right(), yy, gp)
        c.drawLine(P.left(), P.bottom(), P.right(), P.bottom(), paint(MUTE, 0.8 * a, stroke=5))
        c.drawLine(P.left(), P.top(), P.left(), P.bottom(), paint(MUTE, 0.8 * a, stroke=5))
        segs = [(0, len(self.pts) - 1, self.t_draw, self.dur)] if self.fall_draw is None else \
            [(0, self.fall_from, self.t_draw, self.dur), (self.fall_from, len(self.pts) - 1, self.fall_draw, 0.55)]
        for (i0, i1, t0, d0) in segs:
            u = ramp(t, t0, d0)
            if u > 0:
                path = skia.Path()
                path.moveTo(*self.xy(i0))
                for i in range(i0 + 1, i1 + 1):
                    path.lineTo(*self.xy(i))
                c.drawPath(partial_path(path, u), paint(INK, a, stroke=14))
        v = ease_out_cubic(ramp(t, self.fall_t, 0.4))
        if v > 0:
            xa, ya = self.xy(self.fall_from)
            xb, yb = self.xy(len(self.pts) - 1)
            dl = paint(ACCENT, 0.9 * a, stroke=6); dl.setPathEffect(skia.DashPathEffect.Make([22, 16], 0))
            c.drawLine(xa, ya, xa + (xb + 60 - xa) * v, ya, dl)
            bx = xb + 60
            br = paint(ACCENT, a, stroke=12)
            c.drawLine(bx, ya, bx, ya + (yb - ya) * v, br)
            c.drawLine(bx - 30, ya, bx + 30, ya, br)
            if v > 0.98:
                c.drawLine(bx - 30, yb, bx + 30, yb, br)


class InkStamp(Item):
    """A rubber stamp's mark slammed onto paper or steel at t_in: the text in a double-ruled box, rotated, in ink
    (orange by default), landing big and settling (scale 1.5 -> 1, a small shake, sound 'stamp').
    InkStamp(text, x, y, size, t_in, rot=-6, rgb=ACCENT_DEEP)"""
    z = 66

    def __init__(self, text, x, y, size, t_in, rot=-6.0, rgb=ACCENT_DEEP, t_out=None, z=None, sfx=True, shake=True):
        super().__init__(t_in, t_out, z, sfx)
        self.text, self.x, self.y, self.size, self.rot, self.rgb, self.shake = text, x, y, size, rot, rgb, shake

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 2000, self.y - 600, 4000, 1200)

    def cues(self):
        return [("stamp", self.t_in, 0.35, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.02, 3, 0.15)] if self.shake else []

    def texts_for_check(self, res, t=None):
        return [(self.text, self.size, "cond", (self.x, self.y + self.size * 0.34))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.05)
        if a <= 0:
            return
        k = 1 + 0.5 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.14)))
        tw = kit.text_width(res, self.text, self.size, "cond", 0.08)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(k, k)
        B = skia.Rect.MakeXYWH(-tw / 2 - self.size * 0.45, -self.size * 0.62, tw + self.size * 0.9, self.size * 1.24)
        c.drawRoundRect(B, 16, 16, paint(self.rgb, 0.90 * a, stroke=max(8, self.size * 0.07)))
        c.drawRoundRect(B.makeInset(self.size * 0.13, self.size * 0.13), 10, 10, paint(self.rgb, 0.60 * a, stroke=max(4, self.size * 0.03)))
        draw_text(c, res, self.text, 0, self.size * 0.34, self.size, "cond", self.rgb, 0.95 * a, 0.08, "center")
        c.restore()


class ClockKeys(Clock):
    """1D's steel clock (the same drawing), its hands sweeping through keys [(t, minutes)] (minutes from Monday 00:00;
    past 24 h is fine), with a small DAY WINDOW in the dial (days[int(minutes // 1440)]: MON / TUE).
    ClockKeys(x, y, r, t_in, keys, days=('MON', 'TUE'), lit_t=None)"""

    def __init__(self, x, y, r, t_in, keys, days=("MON", "TUE"), t_out=None, z=None, sfx=True, lit_t=None, cue=None):
        super().__init__(x, y, r, t_in, hm0=(0, keys[0][1]), t_out=t_out, z=z, sfx=sfx, lit_t=lit_t)
        self.mkeys, self.days, self.cue = sorted(keys), days, cue

    def cues(self):
        return [("clock", self.cue[0], 0.30, {"dur": self.cue[1]})] if (self.sfx and self.cue) else []

    def minutes(self, t):
        K = self.mkeys
        if t <= K[0][0]:
            return K[0][1]
        for (t0, m0), (t1, m1) in zip(K, K[1:]):
            if t0 <= t <= t1:
                return m0 + (m1 - m0) * ease_in_out((t - t0) / max(1e-6, t1 - t0))
        return K[-1][1]

    def texts_for_check(self, res, t=None):
        d = self.days[min(len(self.days) - 1, int(self.minutes(t if t is not None else self.mkeys[-1][0]) // 1440))]
        return [(d, self.r * 0.215, "sten", (self.x + self.r * 0.31, self.y + self.r * 0.508))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + 26, y + 38, r * 1.06, paint((10, 14, 14), 0.40 * a, blur=26))
        c.drawCircle(x, y, r * 1.06, _vgrad(x - r, y - r, x + r, y + r, [STEEL_HI, (180, 184, 188), (110, 116, 120)], None, a))
        c.drawCircle(x, y, r * 0.95, paint((250, 246, 236), a))
        for i in range(12):
            ang = i / 12 * 2 * math.pi
            r0 = r * (0.78 if i % 3 == 0 else 0.84)
            c.drawLine(x + math.sin(ang) * r0, y - math.cos(ang) * r0, x + math.sin(ang) * r * 0.90, y - math.cos(ang) * r * 0.90,
                       paint(INK, a, stroke=r * (0.05 if i % 3 == 0 else 0.025)))
        mins = self.minutes(t)
        day = self.days[min(len(self.days) - 1, int(mins // 1440))]
        Wn = skia.Rect.MakeXYWH(x + r * 0.05, y + r * 0.30, r * 0.52, r * 0.27)     # between 4 and 5 o'clock: clear of
        c.drawRect(Wn, paint((255, 255, 255), a))                                   # the hands at 9:00, 10:30 and 3:30
        c.drawRect(Wn, paint(INK, 0.8 * a, stroke=r * 0.012))
        draw_text(c, res, day, x + r * 0.31, y + r * 0.508, r * 0.215, "sten", INK, a, 0.0, "center")
        ah = (mins / 60.0) / 12 * 2 * math.pi
        am = (mins % 60) / 60 * 2 * math.pi
        hp = paint(INK, a, stroke=r * 0.07); hp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x, y, x + math.sin(ah) * r * 0.48, y - math.cos(ah) * r * 0.48, hp)
        mp = paint(ACCENT if (self.lit_t is not None and t >= self.lit_t) else INK, a, stroke=r * 0.045)
        mp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x, y, x + math.sin(am) * r * 0.74, y - math.cos(am) * r * 0.74, mp)
        c.drawCircle(x, y, r * 0.06, paint(ACCENT, a))


class NightVeil(Item):
    """Night over a world rect (soft edges): a dark blue-grey wash whose strength follows keys [(t, s)]; it sits UNDER
    the cards and type (z 24), so the steel and the stone darken while the labels stay bright. NightVeil(x0, y0, x1, y1,
    keys)"""
    z = 24

    def __init__(self, x0, y0, x1, y1, keys, z=None):
        keys = sorted(keys)
        super().__init__(keys[0][0], None, z, False)
        self.rect = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        self.keys = keys

    def visible(self, t):
        return self.keys[0][0] - 0.01 <= t <= self.keys[-1][0] + 0.01

    def bounds(self, res):
        return self.rect.makeOutset(600, 600)

    def s(self, t):
        K = self.keys
        for (t0, s0), (t1, s1) in zip(K, K[1:]):
            if t0 <= t <= t1:
                return s0 + (s1 - s0) * ease_in_out((t - t0) / max(1e-6, t1 - t0))
        return K[-1][1] if t > K[-1][0] else K[0][1]

    def draw(self, c, res, t):
        s = self.s(t)
        if s <= 0.003:
            return
        c.drawRoundRect(self.rect, 300, 300, paint((12, 18, 34), s, blur=220))


class ClearBlock(Item):
    """A heavy steel block (the clearing corporation) set down between the two parties at t_in: it comes down from
    above (scale 1.3 -> 1, shadow tightening, a small shake); a paper label on its face (title, sub); lit_t: orange
    edges. ClearBlock(x, y, w, h, t_in, title, sub='', lit=())"""
    z = 34

    def __init__(self, x, y, w, h, t_in, title, sub="", lit=(), t_out=None, z=None, sfx=True):
        super().__init__(t_in - 0.3, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_land, self.title, self.sub, self.lit = x, y, w, h, t_in, title, sub, list(lit)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w * 1.2, self.y - self.h * 1.2, self.w * 2.4, self.h * 2.4)

    def cues(self):
        return [("drop", self.t_land, 0.45, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_land + 0.02, 4, 0.18)]

    def texts_for_check(self, res, t=None):
        out = [(self.title, 116, "cond", (self.x, self.y + 10))]
        if self.sub:
            out.append((self.sub, 80, "cond", (self.x, self.y + 120)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.12)
        if a <= 0:
            return
        h_ = 1 - ease_in_out(ramp(t, self.t_in, self.t_land - self.t_in))
        s = 1 + 0.3 * h_
        x, y, w, h = self.x, self.y, self.w, self.h
        c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2 + 40 + 140 * h_, y - h / 2 + 56 + 180 * h_, w, h), 40, 40,
                        paint((10, 14, 14), (0.5 - 0.25 * h_) * a, blur=24 + 40 * h_))
        c.save(); c.translate(x, y); c.scale(s, s)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.drawRoundRect(R, 40, 40, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(236, 238, 240), (176, 182, 186), (112, 118, 124)], [0, 0.5, 1], a))
        c.drawRoundRect(R, 40, 40, paint((70, 74, 78), 0.9 * a, stroke=10))
        c.drawRoundRect(R.makeInset(34, 34), 24, 24, paint((255, 255, 255), 0.35 * a, stroke=6))
        Lb = skia.Rect.MakeXYWH(-w / 2 + 70, -110, w - 140, 290 if self.sub else 200)
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), Lb, 700.0, pp, off=(Lb.left(), Lb.top()))
        c.drawRect(Lb, paint((150, 140, 120), 0.6 * a, stroke=4))
        draw_text(c, res, self.title, 0, 10, 116, "cond", INK, a, 0.06, "center")
        if self.sub:
            draw_text(c, res, self.sub, 0, 120, 80, "cond", MUTE, a, 0.05, "center")
        lv = 0.0
        for (t_on, t_off) in self.lit:
            lv = max(lv, ramp(t, t_on, 0.25) * (1 - (ramp(t, t_off, 0.3) if t_off is not None else 0.0)))
        if lv > 0:
            c.drawRoundRect(R.makeOutset(12, 12), 48, 48, paint(ACCENT, a * lv, stroke=16))
        c.restore()


class MonthTape(Item):
    """A cloth measuring tape laid on the tray at TRUE SCALE in days (x0..x1 = day 0..days): unrolls from x0 at t_in
    over dur; a tick at every month start (ticks = [day offsets]), longer ticks with labels at `marks` = [(day, text)].
    MonthTape(x0, x1, y, days, t_in, ticks, marks=(), h=110)"""
    z = 27

    def __init__(self, x0, x1, y, days, t_in, ticks, marks=(), h=110.0, dur=0.6, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.days, self.ticks, self.marks, self.h, self.dur = x0, x1, y, days, list(ticks), list(marks), h, dur

    def px(self, d):
        return self.x0 + (self.x1 - self.x0) * d / self.days

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 400, self.x1 + 300, self.y + 400)

    def texts_for_check(self, res, t=None):
        return [(txt, 76, "cond", (self.px(d), self.y + self.h / 2 + 100)) for (d, txt) in self.marks]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        xe = self.x0 + (self.x1 + 60 - self.x0) * u
        R = skia.Rect.MakeLTRB(self.x0 - 60, self.y - self.h / 2, xe, self.y + self.h / 2)
        c.drawRect(R.makeOffset(12, 18), paint((10, 14, 14), 0.28 * a, blur=10))
        c.drawRect(R, _vgrad(0, R.top(), 0, R.bottom(), [(250, 236, 196), (236, 214, 160), (214, 188, 132)], [0, 0.5, 1], a))
        c.drawRect(R, paint((150, 120, 70), 0.7 * a, stroke=4))
        c.save(); c.clipRect(R)
        for d in self.ticks:
            xx = self.px(d)
            c.drawLine(xx, self.y - self.h / 2, xx, self.y - self.h / 2 + self.h * 0.45, paint(INK, 0.85 * a, stroke=6))
        for d in range(0, int(self.days) + 1, 7):
            xx = self.px(d)
            c.drawLine(xx, self.y - self.h / 2, xx, self.y - self.h / 2 + self.h * 0.18, paint(INK, 0.5 * a, stroke=3))
        c.restore()
        for (d, txt) in self.marks:
            xx = self.px(d)
            if xx > xe:
                continue
            c.drawLine(xx, self.y - self.h / 2, xx, self.y + self.h / 2 + 20, paint(INK, a, stroke=8))
            draw_text(c, res, txt, xx, self.y + self.h / 2 + 100, 76, "cond", MUTE, a, 0.05, "center")


class TickBox(Item):
    """A ruled square on paper: empty and pale from t_in; at lit_t it lights orange with a mark: '?' (an open question)
    or 'tick' (done). TickBox(x, y, s, t_in, lit_t, mark='?')"""
    z = 31

    def __init__(self, x, y, s, t_in, lit_t, mark="?", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.lit_t, self.mark = x, y, s, lit_t, mark

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s, self.y - self.s, self.s * 2, self.s * 2)

    def cues(self):
        return [("pop", self.lit_t, 0.3, {})] if self.sfx else []

    def texts_for_check(self, res, t=None):
        return [("?", self.s * 0.70, "sten", (self.x, self.y + self.s * 0.24))] if self.mark == "?" else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.25)
        s = self.s
        R = skia.Rect.MakeXYWH(self.x - s / 2, self.y - s / 2, s, s)
        c.drawRoundRect(R.makeOffset(10, 14), 18, 18, paint((10, 14, 14), 0.25 * a, blur=10))
        c.drawRoundRect(R, 18, 18, paint(PAPER, a))
        c.drawRoundRect(R, 18, 18, paint(_mix((170, 166, 158), ACCENT, v), a, stroke=10 + 4 * v))
        if v > 0:
            if self.mark == "?":
                draw_text(c, res, "?", self.x, self.y + s * 0.24, s * 0.70, "sten", ACCENT_DEEP, a * v, 0.0, "center")
            else:
                p = skia.Path(); p.moveTo(self.x - s * 0.28, self.y + s * 0.02); p.lineTo(self.x - s * 0.06, self.y + s * 0.24)
                p.lineTo(self.x + s * 0.30, self.y - s * 0.26)
                q = paint(ACCENT, a, stroke=s * 0.12); q.setStrokeCap(skia.Paint.kRound_Cap); q.setStrokeJoin(skia.Paint.kRound_Join)
                c.drawPath(partial_path(p, ease_out_cubic(v)), q)


class StepLabel(Item):
    """A label that CHANGES on cue (no roll, no in-between): steps = [(t, text)] or [(t, text, rgb)] (e.g. a dim '????'
    placeholder between a cycle and its year); before the first step it shows
    `spin` (e.g. 'T+?') or nothing; each new text lands with a small pop. StepLabel(x, y, size, steps, t_in, font='fig',
    rgb=INK, align='left', spin=None, spin_rgb=DIMTXT)"""
    z = 70

    def __init__(self, x, y, size, steps, t_in, font="fig", rgb=INK, align="left", spin=None, spin_rgb=DIMTXT, track=0.0,
                 t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.size, self.steps, self.font, self.rgb, self.align = x, y, size, sorted(steps), font, rgb, align
        self.spin, self.spin_rgb, self.track = spin, spin_rgb, track

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 3000, self.y - self.size * 1.5, 6000, self.size * 2.5)

    def text_at(self, t):
        cur, t0 = None, None
        for st in self.steps:
            if t >= st[0]:
                cur, t0 = st[1], st[0]
        return cur, t0

    def rgb_at(self, t):
        rgb = self.rgb
        for st in self.steps:
            if t >= st[0]:
                rgb = st[2] if len(st) > 2 else self.rgb
        return rgb

    def texts_for_check(self, res, t=None):
        txt, _ = self.text_at(self.steps[-1][0] if t is None else t)
        txt = txt if txt is not None else self.spin
        if not txt:
            return []
        w = kit.text_width(res, txt, self.size, self.font, self.track)
        cx = self.x + (w / 2 if self.align == "left" else -w / 2 if self.align == "right" else 0)
        return [(txt, self.size, self.font, (cx, self.y))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        txt, t0 = self.text_at(t)
        rgb = self.rgb_at(t)
        k = 1.0
        if txt is None:
            if not self.spin:
                return
            txt, rgb = self.spin, self.spin_rgb
        else:
            k = 1 + 0.14 * (1 - ease_out_cubic(ramp(t, t0, 0.4)))
        w = kit.text_width(res, txt, self.size, self.font, self.track)
        cx = self.x + (w / 2 if self.align == "left" else -w / 2 if self.align == "right" else 0)
        cy = self.y - self.size * 0.35
        c.save(); c.translate(cx, cy); c.scale(k, k); c.translate(-cx, -cy)
        draw_text(c, res, txt, cx, self.y, self.size, self.font, rgb, a, self.track, "center")
        c.restore()


class TierSteps(Item):
    """THE UNIT, shrinking on cue: up to n_max tiffin tiers on 1A's scale (x = left edge, y = centre), laid out as pale
    dashed 'ghost' tiers from t_in; steps = [(t, n)]: from t the first n tiers are solid steel and the rest turn back to
    ghosts (so the old length stays as a trace); lit = (t, k0, k1): tiers k0..k1-1 painted orange from t.
    TierSteps(x, y, n_max, steps, t_in, w=170, h=270, gap=14, lit=None)"""
    z = 26

    def __init__(self, x, y, n_max, steps, t_in, w=170.0, h=270.0, gap=14.0, lit=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n_max, self.steps, self.w, self.h, self.gap, self.lit = x, y, n_max, sorted(steps), w, h, gap, lit

    def x_at(self, k):
        return self.x + k * (self.w + self.gap)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 100, self.y - self.h, self.n_max * (self.w + self.gap) + 200, self.h * 2)

    def cues(self):
        return [("tick", t, 0.3, {}) for (t, _) in self.steps] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        n_cur, n_prev, ts = 0, 0, None
        for (t_s, n) in self.steps:
            if t >= t_s:
                n_prev, n_cur, ts = n_cur, n, t_s
        for k in range(self.n_max):
            if ts is None:
                solid = 0.0
            elif k < n_cur:
                solid = 1.0 if k < n_prev else ramp(t, ts + 0.05 * k, 0.2)
            elif k < n_prev:
                solid = 1 - ramp(t, ts + 0.06 * (n_prev - 1 - k), 0.25)
            else:
                solid = 0.0
            cx = self.x_at(k) + self.w / 2
            if solid < 1:
                draw_tier(c, cx, self.y, self.w, self.h, a * (1 - solid), ghost=True)
            if solid > 0:
                lit = 0.0
                if self.lit and self.lit[1] <= k < self.lit[2]:
                    lit = ramp(t, self.lit[0], 0.25)
                draw_tier(c, cx, self.y + (1 - solid) * 40, self.w, self.h, a * solid, lit)


# ====================================================================== stage-3 items (chapters IV-V: the vault, the bill)

class Locker(Item):
    """A GENERIC steel locker cabinet lying on its back on the tray (doors face the camera; no brand, no real vault).
    (x, y) = centre, w x h. band = (height, text): a top band with a printed label. doors = [(dx, dy, dw, dh)] door
    rects (centre offsets from the cabinet's centre); each door has a blank brass number plate, a handle and vent slits.
    open_k / open_t: that door swings open about its LEFT hinge (to ~100 deg: the leaf ends as a thin strip at the hinge)
    and the dark felt inside shows (self.inner(k): the world rect of a compartment). card = (cx, cy, w, h, text, lit_t): a
    brass card holder on the frame with a cream name card (hand font), lit orange at lit_t. lit = [t]: an orange outline.
    Locker(x, y, w, h, t_in, doors, band=None, open_k=None, open_t=None, card=None, lit=())"""
    z = 27

    def __init__(self, x, y, w, h, t_in, doors, band=None, open_k=None, open_t=None, card=None, lit=(), t_out=None, z=None,
                 sfx=True, band_size=84):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.doors, self.band = x, y, w, h, list(doors), band
        self.open_k, self.open_t, self.card, self.lit, self.band_size = open_k, open_t, card, list(lit), band_size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        out = []
        if self.sfx and self.open_t is not None:
            out.append(("click", self.open_t - 0.05, 0.3, {}))
            out.append(("slide", self.open_t + 0.05, 0.25, {}))
        return out

    def inner(self, k):
        dx, dy, dw, dh = self.doors[k]
        return skia.Rect.MakeXYWH(self.x + dx - dw / 2 + 18, self.y + dy - dh / 2 + 18, dw - 36, dh - 36)

    def _band_y(self):
        return self.y - self.h / 2 + self.band[0] / 2 + 10 if self.band else None

    def texts_for_check(self, res, t=None):
        out = []
        if self.band and self.band[1]:
            out.append((self.band[1], self.band_size, "cond", (self.x, self._band_y() + self.band_size * 0.34)))
        if self.card:
            cx, cy, cw, ch, txt, _lt = self.card
            out.append((txt, ch * 0.52, "hand", (cx, cy + ch * 0.20)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        c.drawRoundRect(R.makeOffset(40, 56), 34, 34, paint((10, 14, 14), 0.42 * a, blur=28))
        c.drawRoundRect(R, 34, 34, _vgrad(R.left(), R.top(), R.right(), R.bottom(),
                                          [(196, 202, 206), (150, 156, 162), (104, 110, 116)], [0, 0.5, 1], a))
        c.drawRoundRect(R, 34, 34, paint((52, 56, 60), 0.85 * a, stroke=8))
        c.drawRoundRect(R.makeInset(16, 16), 24, 24, paint((255, 255, 255), 0.25 * a, stroke=5))
        if self.band:
            bh, txt = self.band
            B = skia.Rect.MakeXYWH(R.left() + 40, R.top() + 18, w - 80, bh - 16)
            pp = skia.Paint(); pp.setAlphaf(a)
            _tile(c, paper_tex(), B, 700.0, pp, off=(B.left(), B.top()))
            c.drawRect(B, paint((150, 140, 120), 0.6 * a, stroke=4))
            if txt:
                draw_text(c, res, txt, x, self._band_y() + self.band_size * 0.34, self.band_size, "cond", INK, a, 0.06, "center")
        for k, (dx, dy, dw, dh) in enumerate(self.doors):
            D = skia.Rect.MakeXYWH(x + dx - dw / 2, y + dy - dh / 2, dw, dh)
            ang = 0.0
            if k == self.open_k and self.open_t is not None:
                ang = 96.0 * ease_in_out(ramp(t, self.open_t, 0.55))
            if ang > 0:                                              # the compartment: dark felt, a lit rim
                I = D.makeInset(14, 14)
                c.drawRect(I, paint((30, 32, 38), a))
                c.drawRect(I, paint((10, 12, 16), 0.8 * a, stroke=16, blur=8))
                c.drawRect(I, paint(ACCENT, 0.9 * a * ramp(t, self.open_t + 0.3, 0.3), stroke=8))
            cosv = math.cos(math.radians(ang))
            if ang < 90:
                L = skia.Rect.MakeLTRB(D.left(), D.top(), D.left() + dw * cosv, D.bottom())
                if L.width() > 3:
                    c.drawRect(L.makeOffset(10, 14), paint((10, 14, 14), 0.25 * a, blur=8))
                    c.drawRect(L, _vgrad(L.left(), L.top(), L.right(), L.bottom(),
                                         [(226, 230, 232), (182, 188, 192), (138, 144, 150)], [0, 0.5, 1], a))
                    c.drawRect(L, paint((70, 74, 78), 0.8 * a, stroke=5))
                    if ang < 30:
                        u = 1.0
                        for i in range(4):                           # vent slits near the top
                            yy = D.top() + 34 + i * 20
                            c.drawLine(D.left() + dw * 0.18, yy, D.left() + dw * 0.18 + dw * 0.3 * u, yy,
                                       paint((90, 96, 100), 0.7 * a, stroke=6))
                        P = skia.Rect.MakeXYWH(D.centerX() - dw * 0.09, D.bottom() - dh * 0.32, dw * 0.18, dh * 0.14)
                        c.drawRoundRect(P, 8, 8, _vgrad(P.left(), P.top(), P.right(), P.bottom(),
                                                        [(250, 226, 150), (198, 156, 70), (130, 92, 34)], None, a))
                        c.drawRoundRect(skia.Rect.MakeXYWH(D.right() - dw * 0.10, D.centerY() - dh * 0.14, dw * 0.035, dh * 0.28), 10, 10,
                                        paint((50, 54, 58), 0.9 * a))
            else:
                Lr = skia.Rect.MakeLTRB(D.left() + dw * cosv, D.top(), D.left(), D.bottom())
                if Lr.width() > 3:
                    c.drawRect(Lr.makeOffset(-8, 12), paint((10, 14, 14), 0.3 * a, blur=10))
                    c.drawRect(Lr, _vgrad(Lr.left(), Lr.top(), Lr.right(), Lr.bottom(), [(150, 156, 162), (196, 200, 204)], [0, 1], a))
                    c.drawRect(Lr, paint((70, 74, 78), 0.8 * a, stroke=4))
        if self.card:
            cx, cy, cw, ch, txt, lt = self.card
            v = ramp(t, lt, 0.3) if lt is not None else 1.0
            H = skia.Rect.MakeXYWH(cx - cw / 2 - 20, cy - ch / 2 - 16, cw + 40, ch + 32)
            c.drawRoundRect(H, 12, 12, _vgrad(H.left(), H.top(), H.right(), H.bottom(),
                                              [(250, 226, 150), (198, 156, 70), (130, 92, 34)], None, a))
            K = skia.Rect.MakeXYWH(cx - cw / 2, cy - ch / 2, cw, ch)
            c.drawRect(K, paint(_mix((232, 226, 210), PAPER, v), a))
            if v > 0:
                c.drawRect(K.makeOutset(10, 10), paint(ACCENT, a * v, stroke=10))
            draw_text(c, res, txt, cx, cy + ch * 0.20, ch * 0.52, "hand", _mix((150, 146, 138), INK, v), a, 0.0, "center")
        lv = 0.0
        for tl in self.lit:
            lv = max(lv, ramp(t, tl, 0.3))
        if lv > 0:
            c.drawRoundRect(R.makeOutset(12, 12), 44, 44, paint(ACCENT, a * lv, stroke=14))


class Certificate(Item):
    """A GENERIC paper share certificate (an ILLUSTRATION: no company, no real design): an engraved double border with a
    looped pattern, a title, blank ruled lines, an empty seal and two signature scribbles. tear_t: its bottom-right corner
    tears off along a jagged line and drifts a little (mutilation). (x, y) = centre. Certificate(x, y, w, h, t_in, title,
    tear_t=None, rot=0)"""
    z = 29

    def __init__(self, x, y, w, h, t_in, title, tear_t=None, rot=0.0, t_out=None, z=None, sfx=True, title_size=96):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.title, self.tear_t, self.rot = x, y, w, h, title, tear_t, rot
        self.ts = title_size

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - m, self.y - m, 2 * m, 2 * m)

    def cues(self):
        return [("slide", self.tear_t, 0.3, {})] if (self.sfx and self.tear_t is not None) else []

    def texts_for_check(self, res, t=None):
        return [(self.title, self.ts, "serifb", (self.x, self.y - self.h / 2 + self.h * 0.24))]

    def _tear(self):
        """the corner polygon (local coords): from a point on the bottom edge up to a point on the right edge, jagged"""
        w, h = self.w, self.h
        x0, y0 = w / 2 - w * 0.30, h / 2                 # on the bottom edge
        x1, y1 = w / 2, h / 2 - h * 0.34                 # on the right edge
        pts = [(x0, y0)]
        n = 9
        for i in range(1, n):
            u = i / n
            jx = (_hash(i * 3.1) - 0.5) * 34
            jy = (_hash(i * 5.7) - 0.5) * 34
            pts.append((x0 + (x1 - x0) * u + jx, y0 + (y1 - y0) * u + jy))
        pts.append((x1, y1))
        return pts

    def _body(self, c, res, a, R):
        w, h = self.w, self.h
        c.drawRect(R.makeOffset(18, 28), paint((0, 0, 0), 0.32 * a, blur=22))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((236, 226, 196), 0.35 * a))
        ink = (104, 88, 62)
        B1 = R.makeInset(34, 34); B2 = R.makeInset(70, 70)
        c.drawRect(B1, paint(ink, 0.8 * a, stroke=6))
        c.drawRect(B2, paint(ink, 0.7 * a, stroke=4))
        loop = paint(ink, 0.45 * a, stroke=3)                          # the looped band between the two rules
        step = 36.0
        xx = B1.left() + 18
        while xx < B1.right() - 18:
            for yy in (B1.top() + 18, B1.bottom() - 18):
                c.drawCircle(xx, yy, 16, loop)
            xx += step
        yy = B1.top() + 18 + step
        while yy < B1.bottom() - 18 - step / 2:
            for xx2 in (B1.left() + 18, B1.right() - 18):
                c.drawCircle(xx2, yy, 16, loop)
            yy += step
        draw_text(c, res, self.title, 0, -h / 2 + h * 0.24, self.ts, "serifb", (70, 56, 36), a, 0.08, "center")
        c.drawLine(-w * 0.30, -h / 2 + h * 0.29, w * 0.30, -h / 2 + h * 0.29, paint(ink, 0.6 * a, stroke=4))
        for i, (l0, l1) in enumerate(((-0.36, 0.36), (-0.36, 0.20), (-0.36, 0.30))):   # blank ruled lines (no words)
            yy = -h / 2 + h * (0.42 + i * 0.12)
            dl = paint(ink, 0.55 * a, stroke=4); dl.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
            c.drawLine(w * l0, yy, w * l1, yy, dl)
            c.drawRoundRect(skia.Rect.MakeLTRB(w * l0, yy - h * 0.06, w * l0 + w * 0.16, yy - h * 0.025), 6, 6,
                            paint((200, 188, 160), 0.9 * a))
        sx, sy = -w * 0.30, h / 2 - h * 0.20                            # the empty seal
        c.drawCircle(sx, sy, h * 0.11, paint(ink, 0.55 * a, stroke=5))
        c.drawCircle(sx, sy, h * 0.085, paint(ink, 0.35 * a, stroke=3))
        for k in range(24):
            an = k / 24 * 2 * math.pi
            c.drawLine(sx + math.cos(an) * h * 0.09, sy + math.sin(an) * h * 0.09, sx + math.cos(an) * h * 0.105,
                       sy + math.sin(an) * h * 0.105, paint(ink, 0.4 * a, stroke=3))
        for j in range(2):                                              # two signature scribbles over a rule
            base_x = w * 0.04
            base_y = h / 2 - h * (0.30 if j == 0 else 0.16)
            p = skia.Path()
            p.moveTo(base_x, base_y)
            for i in range(10):
                p.quadTo(base_x + w * 0.012 * (2 * i + 1), base_y - h * 0.05 * (1 if i % 2 == 0 else -0.6),
                         base_x + w * 0.012 * (2 * i + 2), base_y)
            c.drawPath(p, paint((46, 52, 80), 0.65 * a, stroke=4))
            c.drawLine(base_x, base_y + h * 0.03, base_x + w * 0.26, base_y + h * 0.03, paint(ink, 0.5 * a, stroke=3))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        pts = self._tear()
        torn = self.tear_t is not None and t >= self.tear_t
        if not torn:
            self._body(c, res, a, R)
        else:
            u = ease_out_cubic(ramp(t, self.tear_t, 0.5))
            main = skia.Path(); main.moveTo(-w / 2, -h / 2); main.lineTo(w / 2, -h / 2); main.lineTo(*pts[-1])
            for p_ in reversed(pts[1:-1]):
                main.lineTo(*p_)
            main.lineTo(*pts[0]); main.lineTo(-w / 2, h / 2); main.close()
            c.save(); c.clipPath(main, skia.ClipOp.kIntersect, True); self._body(c, res, a, R); c.restore()
            corner = skia.Path(); corner.moveTo(*pts[0])
            for p_ in pts[1:]:
                corner.lineTo(*p_)
            corner.lineTo(w / 2, h / 2); corner.close()
            gx = (sum(p_[0] for p_ in pts) + w / 2) / (len(pts) + 1)     # turn the piece about its own centre
            gy = (sum(p_[1] for p_ in pts) + h / 2) / (len(pts) + 1)
            c.save(); c.translate(gx + 40 * u, gy + 6 * u); c.rotate(8 * u); c.translate(-gx, -gy)
            c.save(); c.clipPath(corner, skia.ClipOp.kIntersect, True); self._body(c, res, a, R); c.restore()
            c.drawPath(corner, paint((250, 246, 232), 0.9 * a, stroke=5))
            c.restore()
            edge = skia.Path(); edge.moveTo(*pts[0])
            for p_ in pts[1:]:
                edge.lineTo(*p_)
            c.drawPath(edge, paint((250, 246, 232), 0.9 * a, stroke=6))
        c.restore()


class WindowPhone(Item):
    """A GENERIC phone (no real app, no brand) whose screen is a WINDOW: a plain header (title), then a window frame
    (four panes) through which a small drawing of the locker compartment shows, the order's carrier inside. win_t: the
    window frame lights orange (the app is a window onto the account). (x, y) = centre.
    WindowPhone(x, y, w, h, t_in, win_t, title='HOLDINGS')"""
    z = 30

    def __init__(self, x, y, w, h, t_in, win_t, title="HOLDINGS", t_out=None, z=None, sfx=True, title_size=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.win_t, self.title = x, y, w, h, win_t, title
        self.ts = title_size or w * 0.15

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pop", self.win_t, 0.35, {})] if self.sfx else []

    def _S(self):
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        return R.makeInset(self.w * 0.06, self.w * 0.06)

    def win_rect(self):
        S = self._S()
        return skia.Rect.MakeLTRB(S.left() + self.w * 0.07, S.top() + self.h * 0.17, S.right() - self.w * 0.07, S.bottom() - self.h * 0.12)

    def texts_for_check(self, res, t=None):
        S = self._S()
        return [(self.title, self.ts, "cond", (self.x, S.top() + self.h * 0.115))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        S = draw_phone(c, self.x, self.y, self.w, self.h, a)
        w, h = self.w, self.h
        c.drawRect(skia.Rect.MakeLTRB(S.left(), S.top() + h * 0.02, S.right(), S.top() + h * 0.045), paint((214, 216, 214), a))
        draw_text(c, res, self.title, self.x, S.top() + h * 0.115, self.ts, "cond", INK, a, 0.08, "center")
        Wn = self.win_rect()
        # the view: the compartment (dark felt, an orange rim) with the carrier inside, seen through the window
        c.drawRect(Wn, paint((204, 208, 210), a))
        I = Wn.makeInset(w * 0.06, h * 0.08)
        c.drawRect(I, paint((30, 32, 38), a))
        c.drawRect(I, paint(ACCENT, 0.9 * a, stroke=6))
        s = min(I.width() * 0.8 / 900.0, I.height() * 0.6 / 380.0)
        draw_tiffin(c, I.centerX() - 20 * s, I.centerY(), s, a)
        v = ramp(t, self.win_t, 0.3)
        fr = _mix((96, 70, 44), ACCENT, v)                             # the window frame and its cross bars
        c.drawRect(Wn, paint(fr, a, stroke=w * 0.045))
        c.drawLine(Wn.centerX(), Wn.top(), Wn.centerX(), Wn.bottom(), paint(fr, a, stroke=w * 0.03))
        c.drawLine(Wn.left(), Wn.centerY(), Wn.right(), Wn.centerY(), paint(fr, a, stroke=w * 0.03))
        c.drawRect(Wn, paint((255, 255, 255), 0.10 * a))                # glass
        gl = skia.Path(); gl.moveTo(Wn.left() + w * 0.05, Wn.top()); gl.lineTo(Wn.left() + w * 0.22, Wn.top())
        gl.lineTo(Wn.left(), Wn.top() + h * 0.18); gl.lineTo(Wn.left(), Wn.top() + h * 0.08); gl.close()
        c.drawPath(gl, paint((255, 255, 255), 0.22 * a))
        if 0 < v < 1:
            c.drawRect(Wn.makeOutset(30 * v, 30 * v), paint(ACCENT_LT, 0.6 * (1 - v) * a, stroke=10))


class Envelope(Item):
    """A paper window envelope lying on the tray, open at the top (its flap folded up). part='back' draws the back and
    the open flap (under a page), part='front' the front pocket with the address window (over the page): put a moving
    page between them. (x, y) = centre of the pocket. Envelope(x, y, w, h, t_in, part, to_text='', sender='')"""
    z = 29

    def __init__(self, x, y, w, h, t_in, part="front", to_text="", sender="", t_out=None, z=None, sfx=False, size=84):
        super().__init__(t_in, t_out, z if z is not None else (29 if part == "back" else 33), sfx)
        self.x, self.y, self.w, self.h, self.part, self.to_text, self.sender, self.size = x, y, w, h, part, to_text, sender, size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 1.5, self.w * 2, self.h * 3)

    def texts_for_check(self, res, t=None):
        if self.part != "front":
            return []
        out = []
        if self.sender:
            ws = kit.text_width(res, self.sender, self.size * 0.86, "cond", 0.05)
            out.append((self.sender, self.size * 0.86, "cond", (self.x - self.w / 2 + 80 + ws / 2, self.y - self.h / 2 + 130)))
        if self.to_text:
            wt = kit.text_width(res, self.to_text, self.size, "cond", 0.05)
            out.append((self.to_text, self.size, "cond", (self.x - self.w * 0.05 + wt / 2, self.y + self.h * 0.12)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        pp = skia.Paint(); pp.setAlphaf(a)
        if self.part == "back":
            c.drawRect(R.makeOffset(20, 30), paint((0, 0, 0), 0.32 * a, blur=22))
            c.drawRect(R, paint((222, 210, 182), a))
            fl = skia.Path(); fl.moveTo(R.left(), R.top()); fl.lineTo(R.right(), R.top())
            fl.lineTo(R.centerX() + self.w * 0.10, R.top() - self.h * 0.42); fl.lineTo(R.centerX() - self.w * 0.10, R.top() - self.h * 0.42); fl.close()
            fs = skia.Path(fl); fs.offset(14, 20)
            c.drawPath(fs, paint((0, 0, 0), 0.18 * a, blur=14))
            c.drawPath(fl, paint((214, 200, 170), a))
            c.drawPath(fl, paint((150, 132, 100), 0.6 * a, stroke=4))
            return
        c.save(); c.clipRect(R)
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((228, 214, 184), 0.45 * a))
        c.restore()
        c.drawRect(R, paint((150, 132, 100), 0.7 * a, stroke=4))
        side = paint((190, 172, 138), 0.55 * a, stroke=4)                # the folded seams
        c.drawLine(R.left(), R.bottom(), R.centerX(), R.centerY() + self.h * 0.05, side)
        c.drawLine(R.right(), R.bottom(), R.centerX(), R.centerY() + self.h * 0.05, side)
        Wn = skia.Rect.MakeLTRB(self.x - self.w * 0.10, self.y - self.h * 0.10, self.x + self.w * 0.44, self.y + self.h * 0.26)
        c.drawRect(Wn, paint((246, 244, 236), a))
        c.drawRect(Wn, paint((160, 150, 130), 0.7 * a, stroke=4))
        if self.to_text:
            draw_text(c, res, self.to_text, self.x - self.w * 0.05, self.y + self.h * 0.12, self.size, "cond", INK, a, 0.05, "left")
        if self.sender:
            draw_text(c, res, self.sender, R.left() + 80, R.top() + 130, self.size * 0.86, "cond", MUTE, a, 0.05, "left")
        for i in range(3):                                               # a franking mark (lines, no text)
            c.drawLine(R.right() - 420, R.top() + 70 + i * 26, R.right() - 120, R.top() + 70 + i * 26, paint((120, 110, 100), 0.4 * a, stroke=6))


class SlidePage(DocPage):
    """DocPage that slides between keys [(t, x, y, rot)] (e.g. out of an Envelope); reports no text while it moves or
    before `shown_t` (still inside the envelope). SlidePage(keys, w, h, t_in, lines, shown_t=None, **DocPage kwargs)"""
    z = 30

    def __init__(self, keys, w, h, t_in, lines, shown_t=None, **k):
        k0 = sorted(keys)[0]
        super().__init__(k0[1], k0[2], w, h, t_in, lines, rot=k0[3], **k)
        self.keys, self.shown_t = sorted(keys), shown_t

    def bounds(self, res):
        xs = [k[1] for k in self.keys]; ys = [k[2] for k in self.keys]
        m = max(self.w, self.h)
        return skia.Rect.MakeLTRB(min(xs) - m, min(ys) - m, max(xs) + m, max(ys) + m)

    def texts_for_check(self, res, t=None):
        if t is not None:
            x, y, rot, mv = _keys_at(self.keys, t)
            if mv > 0.02 or (self.shown_t is not None and t < self.shown_t):
                return []
            self.x, self.y, self.rot = x, y, rot
        else:
            self.x, self.y, self.rot = self.keys[-1][1], self.keys[-1][2], self.keys[-1][3]
        return super().texts_for_check(res)

    def draw(self, c, res, t):
        self.x, self.y, self.rot, _mv = _keys_at(self.keys, t)
        super().draw(c, res, t)


class NoteSheet(Item):
    """THE CONTRACT NOTE as a printed sheet (an EXAMPLE): it unrolls down from a paper roll at its top edge (from t_unroll
    over dur), then each row is printed / lit on its word. rows = [(label, rate, amount, lit_t)]: before lit_t the label
    is pale, the amount shows '?' per digit and the rate is hidden; at lit_t the row inks in (an orange mark at its left,
    the amount lands at once, the rate line appears). cols = (x of labels, x of rates, x of amounts' RIGHT edge) as
    offsets from the sheet's left edge. (x, y) = centre. NoteSheet(x, y, w, h, t_in, rows, t_unroll, cols, row0, pitch)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, rows, t_unroll, cols, row0, pitch, dur=0.9, label_size=92, rate_size=80,
                 amt_size=100, t_out=None, z=None, sfx=True, done=None, foot=None, foot_size=80):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rows, self.t_unroll, self.cols = x, y, w, h, list(rows), t_unroll, cols
        self.foot, self.fs = foot, foot_size                             # a source line at the sheet's bottom
        self.row0, self.pitch, self.dur = row0, pitch, dur
        self.ls, self.rs, self.amts = label_size, rate_size, amt_size
        self.done = done                                                 # (t, rows): an orange bracket over rows when done

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        out = [("slide", self.t_unroll, 0.3, {})] if self.sfx else []
        if self.sfx:
            out += [("stamp", r[3], 0.18, {}) for r in self.rows if r[3] is not None and r[3] > self.t_unroll + 0.5]
        return out

    def row_y(self, i):
        """baseline of row i (world)"""
        return self.y - self.h / 2 + self.row0 + i * self.pitch

    def _shown(self, t):
        return self.h * ease_out_cubic(ramp(t, self.t_unroll, self.dur))

    def texts_for_check(self, res, t=None):
        out = []
        L = self.x - self.w / 2
        bottom = self.y - self.h / 2 + (self._shown(t) if t is not None else self.h)
        for i, (lab, rate, amt, lt) in enumerate(self.rows):
            yb = self.row_y(i)
            if yb > bottom - 10:
                continue
            lit = t is None or lt is None or t >= lt
            wl = kit.text_width(res, lab, self.ls, "cond", 0.04)
            out.append((lab, self.ls, "cond", (L + self.cols[0] + wl / 2, yb)))
            s_amt = amt if lit else "".join("?" if ch.isdigit() else ch for ch in amt)
            wa = kit.text_width(res, s_amt, self.amts, "fig", 0.0)
            out.append((s_amt, self.amts, "fig", (L + self.cols[2] - wa / 2, yb)))
            if lit and rate:
                wr = kit.text_width(res, rate, self.rs, "cond", 0.04)
                out.append((rate, self.rs, "cond", (L + self.cols[1] + wr / 2, yb)))
        if self.foot and self.y + self.h / 2 - 50 < bottom:
            wf = kit.text_width(res, self.foot, self.fs, "cond", 0.04)
            out.append((self.foot, self.fs, "cond", (L + self.cols[0] + wf / 2, self.y + self.h / 2 - 50)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        L, T = self.x - self.w / 2, self.y - self.h / 2
        sh = self._shown(t)
        if sh > 2:
            R = skia.Rect.MakeXYWH(L, T, self.w, sh)
            c.drawRect(R.makeOffset(16, 24), paint((0, 0, 0), 0.30 * a, blur=18))
            pp = skia.Paint(); pp.setAlphaf(a)
            _tile(c, paper_tex(), R, 900.0, pp, off=(L, T))
            c.drawRect(R, paint((150, 140, 120), 0.5 * a, stroke=4))
            c.save(); c.clipRect(R)
            for i, (lab, rate, amt, lt) in enumerate(self.rows):
                yb = self.row_y(i)
                v = 1.0 if lt is None else ramp(t, lt, 0.25)
                if i > 0:
                    rl = paint((200, 192, 176), 0.8 * a, stroke=3); rl.setPathEffect(skia.DashPathEffect.Make([14, 12], 0))
                    c.drawLine(L + 50, yb - self.pitch * 0.66, L + self.w - 50, yb - self.pitch * 0.66, rl)
                if v > 0:
                    c.drawRect(skia.Rect.MakeXYWH(L + 14, yb - self.ls * 0.78, 22, self.ls * 0.86), paint(ACCENT, a * v))
                draw_text(c, res, lab, L + self.cols[0], yb, self.ls, "cond", _mix((178, 172, 160), INK, v), a, 0.04, "left")
                if lt is not None and t < lt:
                    s_amt = "".join("?" if ch.isdigit() else ch for ch in amt)
                    draw_text(c, res, s_amt, L + self.cols[2], yb, self.amts, "fig", (178, 172, 160), a, 0.0, "right")
                else:
                    k = 1 + 0.14 * (1 - ease_out_cubic(ramp(t, lt, 0.4))) if lt is not None else 1.0
                    wa = kit.text_width(res, amt, self.amts, "fig", 0.0)
                    cx, cy = L + self.cols[2] - wa / 2, yb - self.amts * 0.35
                    c.save(); c.translate(cx, cy); c.scale(k, k); c.translate(-cx, -cy)
                    draw_text(c, res, amt, L + self.cols[2], yb, self.amts, "fig", INK, a, 0.0, "right")
                    c.restore()
                    if rate:
                        draw_text(c, res, rate, L + self.cols[1], yb, self.rs, "cond", MUTE, a * v, 0.04, "left")
            if self.foot:
                draw_text(c, res, self.foot, L + self.cols[0], self.y + self.h / 2 - 50, self.fs, "cond", MUTE, a, 0.04, "left")
            c.restore()
        # the paper roll at the top edge (a cylinder seen from above) and the unrolling edge
        Rr = skia.Rect.MakeXYWH(L - 40, T - 70, self.w + 80, 110)
        c.drawRoundRect(Rr.makeOffset(12, 20), 50, 50, paint((0, 0, 0), 0.28 * a, blur=14))
        c.drawRoundRect(Rr, 50, 50, _vgrad(0, Rr.top(), 0, Rr.bottom(), [(252, 250, 244), (226, 220, 204), (170, 162, 144)], [0, 0.45, 1], a))
        c.drawRoundRect(Rr, 50, 50, paint((140, 130, 110), 0.6 * a, stroke=4))
        if 2 < sh < self.h - 2:
            c.drawLine(L, T + sh, L + self.w, T + sh, paint((120, 110, 90), 0.5 * a, stroke=6, blur=3))


class Till(Item):
    """A small GENERIC steel receipt printer (no brand) seen from above: a paper strip comes out of its slot from t_print
    over dur (grey printed rows, a title row). (x, y) = the printer's centre; the strip runs DOWN from its slot.
    Till(x, y, w, t_in, t_print, length, title='')"""
    z = 30

    def __init__(self, x, y, w, t_in, t_print, length, title="", dur=1.6, t_out=None, z=None, sfx=True, size=80):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.t_print, self.length, self.title, self.dur, self.size = x, y, w, t_print, length, title, dur, size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.w, self.w * 2, self.length + self.w * 2)

    def cues(self):
        return [("ticks", self.t_print, 0.25, {})] if self.sfx else []

    def _strip(self):
        sw = self.w * 0.72
        return sw, self.y + self.w * 0.30

    def texts_for_check(self, res, t=None):
        sw, y0 = self._strip()
        L = self.length * ramp(t if t is not None else 1e9, self.t_print, self.dur)
        if self.title and L > 200:
            return [(self.title, self.size, "cond", (self.x, y0 + 150))]
        return []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        sw, y0 = self._strip()
        L = self.length * ease_in_out(ramp(t, self.t_print, self.dur))
        if L > 2:
            R = skia.Rect.MakeXYWH(self.x - sw / 2, y0, sw, L)
            c.drawRect(R.makeOffset(12, 18), paint((0, 0, 0), 0.25 * a, blur=12))
            pp = skia.Paint(); pp.setAlphaf(a)
            _tile(c, paper_tex(), R, 700.0, pp, off=(R.left(), R.top()))
            c.drawRect(R, paint((150, 140, 120), 0.5 * a, stroke=3))
            c.save(); c.clipRect(R)
            if self.title:
                draw_text(c, res, self.title, self.x, y0 + 150, self.size, "cond", INK, a, 0.06, "center")
            yy = y0 + 240
            k = 0
            while yy < y0 + L - 40:
                ln = sw * (0.45 + 0.35 * _hash(k * 3.3))
                c.drawRoundRect(skia.Rect.MakeXYWH(self.x - sw / 2 + 60, yy - 16, ln, 22), 6, 6, paint((194, 186, 172), 0.9 * a))
                c.drawRoundRect(skia.Rect.MakeXYWH(self.x + sw / 2 - 60 - 140, yy - 16, 140, 22), 6, 6, paint((176, 168, 152), 0.9 * a))
                yy += 70; k += 1
            c.restore()
        B = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.w * 0.36, self.w, self.w * 0.72)
        c.drawRoundRect(B.makeOffset(24, 34), 40, 40, paint((10, 14, 14), 0.4 * a, blur=22))
        c.drawRoundRect(B, 40, 40, _vgrad(B.left(), B.top(), B.right(), B.bottom(), [(226, 230, 232), (168, 174, 178), (112, 118, 124)], [0, 0.5, 1], a))
        c.drawRoundRect(B, 40, 40, paint((60, 64, 68), 0.85 * a, stroke=7))
        c.drawRoundRect(skia.Rect.MakeXYWH(self.x - sw / 2 - 20, y0 - 30, sw + 40, 34), 12, 12, paint((30, 32, 36), a))
        c.drawCircle(B.right() - 90, B.top() + 90, 26, paint(ACCENT, a))
        for i in range(3):
            c.drawLine(B.left() + 70, B.top() + 70 + i * 26, B.left() + 300, B.top() + 70 + i * 26, paint((90, 96, 100), 0.6 * a, stroke=8))


class SplitBar(Item):
    """A flat bar made of blocks on ONE scale (x = left end, y = centre): blocks = [dict(v, rgb, label, lit_t, txt_rgb)]
    each v * scale wide; laid out as a faint dashed outline of the whole from t_in, filled left -> right from t_fill
    over dur; a block's label is drawn inside it when it fits (else not at all: label it outside); lit_t: the block
    turns ACCENT. SplitBar(x, y, h, blocks, scale, t_in, t_fill, dur=0.6, label_size=80)"""
    z = 31

    def __init__(self, x, y, h, blocks, scale, t_in, t_fill, dur=0.6, label_size=80, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.h, self.blocks, self.scale, self.t_fill, self.dur, self.ls = x, y, h, list(blocks), scale, t_fill, dur, label_size

    def width(self):
        return sum(b["v"] for b in self.blocks) * self.scale

    def xs(self, i):
        """left and right x of block i"""
        x0 = self.x + sum(b["v"] for b in self.blocks[:i]) * self.scale
        return x0, x0 + self.blocks[i]["v"] * self.scale

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 100, self.y - self.h, self.width() + 200, self.h * 2)

    def cues(self):
        return [("tick", self.t_fill, 0.3, {})] if self.sfx else []

    def _fits(self, res, i):
        lab = self.blocks[i].get("label")
        if not lab:
            return False
        x0, x1 = self.xs(i)
        return kit.text_width(res, lab, self.ls, "cond", 0.04) < (x1 - x0) - 40

    def texts_for_check(self, res, t=None):
        if t is not None and t < self.t_fill + self.dur:
            return []
        out = []
        for i, b in enumerate(self.blocks):
            if self._fits(res, i):
                x0, x1 = self.xs(i)
                out.append((b["label"], self.ls, "cond", ((x0 + x1) / 2, self.y + self.ls * 0.34)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        W_ = self.width()
        R = skia.Rect.MakeXYWH(self.x, self.y - self.h / 2, W_, self.h)
        g = paint((112, 118, 124), 0.8 * a, stroke=6); g.setPathEffect(skia.DashPathEffect.Make([26, 18], 0))
        c.drawRect(R, paint((255, 255, 255), 0.14 * a))
        c.drawRect(R, g)
        u = ease_out_cubic(ramp(t, self.t_fill, self.dur))
        if u <= 0:
            return
        xe = self.x + W_ * u
        c.drawRect(skia.Rect.MakeLTRB(self.x, R.top(), xe, R.bottom()).makeOffset(10, 14), paint((10, 14, 14), 0.25 * a, blur=10))
        for i, b in enumerate(self.blocks):
            x0, x1 = self.xs(i)
            if x0 >= xe:
                break
            v = ramp(t, b["lit_t"], 0.3) if b.get("lit_t") is not None else 0.0
            rgb = _mix(b["rgb"], ACCENT, v)
            B = skia.Rect.MakeLTRB(x0, R.top(), min(x1, xe), R.bottom())
            c.drawRect(B, _vgrad(0, B.top(), 0, B.bottom(), [_shade(rgb, 1.18), rgb, _shade(rgb, 0.78)], [0, 0.5, 1], a))
            c.drawLine(x0, R.top(), x0, R.bottom(), paint((250, 248, 240), 0.8 * a, stroke=4))
            if x1 <= xe and self._fits(res, i):
                lum = 0.3 * rgb[0] + 0.59 * rgb[1] + 0.11 * rgb[2]
                tr = b.get("txt_rgb") or ((255, 250, 244) if lum < 150 else INK)
                draw_text(c, res, b["label"], (x0 + x1) / 2, self.y + self.ls * 0.34, self.ls, "cond", tr, a, 0.04, "center")
        c.drawRect(skia.Rect.MakeLTRB(self.x, R.top(), xe, R.bottom()), paint((60, 64, 68), 0.7 * a, stroke=4))


class Magnifier(Item):
    """A brass-rimmed magnifying glass laid on the tray over a point (x, y) (the lens centred there, its handle down to
    the right), set down at t_in (scale 1.3 -> 1). call = (x0, y0, x1, y1, t): two thin lines from the lens to a box
    (the magnified view drawn by the caller). Magnifier(x, y, r, t_in, call=None)"""
    z = 64

    def __init__(self, x, y, r, t_in, call=None, t_out=None, z=None, sfx=True, handle=(0.7, 0.7)):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.call, self.handle = x, y, r, call, handle

    def bounds(self, res):
        R = self.r * 4
        xs, ys = [self.x - R, self.x + R], [self.y - R, self.y + R]
        if self.call:
            x0, y0, x1, y1, _ = self.call
            xs += [x0, x1]; ys += [y0, y1]
        return skia.Rect.MakeLTRB(min(xs) - 50, min(ys) - 50, max(xs) + 50, max(ys) + 50)

    def cues(self):
        return [("drop", self.t_in, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        if self.call:
            x0, y0, x1, y1, tc = self.call
            v = ease_out_cubic(ramp(t, tc, 0.4))
            if v > 0:
                lp = paint(ACCENT, 0.85 * a * v, stroke=6); lp.setPathEffect(skia.DashPathEffect.Make([20, 14], 0))
                for (bx, by) in ((x0, y1), (x1, y1)):
                    c.drawLine(self.x, self.y - self.r * 0.9, self.x + (bx - self.x) * v, self.y - self.r * 0.9 + (by - self.y + self.r * 0.9) * v, lp)
        k = 1 + 0.3 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.35)))
        x, y, r = self.x, self.y, self.r
        hx, hy = self.handle
        c.save(); c.translate(x, y); c.scale(k, k)
        c.drawLine(r * 0.95 * hx + 20, r * 0.95 * hy + 30, r * 2.3 * hx + 20, r * 2.3 * hy + 30, paint((10, 14, 14), 0.35 * a, stroke=r * 0.34, blur=12))
        hp = paint((96, 62, 34), a, stroke=r * 0.30); hp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(r * 0.95 * hx, r * 0.95 * hy, r * 2.3 * hx, r * 2.3 * hy, hp)
        c.drawCircle(18, 26, r * 1.05, paint((10, 14, 14), 0.3 * a, blur=14))
        c.drawCircle(0, 0, r, paint((230, 240, 244), 0.18 * a))
        c.drawCircle(0, 0, r, paint((198, 156, 70), a, stroke=r * 0.13))
        c.drawCircle(0, 0, r * 1.04, paint((120, 86, 30), 0.8 * a, stroke=r * 0.03))
        gl = skia.Path(); gl.addArc(skia.Rect.MakeXYWH(-r * 0.72, -r * 0.72, r * 1.44, r * 1.44), 200, 60)
        c.drawPath(gl, paint((255, 255, 255), 0.55 * a, stroke=r * 0.07))
        c.restore()


class PctGrid(Item):
    """cols x rows squares on paper, ONE square = 1 % of something (said on screen); fills = [(cells, t)]: from t the
    first `cells` squares (fractional) fill orange, the last one partly (left -> right). (x, y) = top-left.
    PctGrid(x, y, cell, t_in, fills, cols=10, rows=10, gap=10)"""
    z = 30

    def __init__(self, x, y, cell, t_in, fills, cols=10, rows=10, gap=10.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cell, self.fills, self.cols, self.rows, self.gap = x, y, cell, sorted(fills, key=lambda f: f[1]), cols, rows, gap

    def size(self):
        return self.cols * (self.cell + self.gap) - self.gap, self.rows * (self.cell + self.gap) - self.gap

    def bounds(self, res):
        w, h = self.size()
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 200, w + 400, h + 400)

    def cues(self):
        return [("tick", t, 0.3, {}) for (_, t) in self.fills] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        w, h = self.size()
        P = skia.Rect.MakeXYWH(self.x - 50, self.y - 50, w + 100, h + 100)
        c.drawRect(P.makeOffset(12, 18), paint((10, 14, 14), 0.25 * a, blur=12))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), P, 700.0, pp, off=(P.left(), P.top()))
        c.drawRect(P, paint((150, 140, 120), 0.5 * a, stroke=4))
        n = 0.0
        tf = None
        for (cells, tt) in self.fills:
            if t >= tt:
                n, tf = cells, tt
        grow = ease_out_cubic(ramp(t, tf, 0.35)) if tf is not None else 0.0
        for k in range(self.cols * self.rows):
            cx = self.x + (k % self.cols) * (self.cell + self.gap)
            cy = self.y + (k // self.cols) * (self.cell + self.gap)
            Rk = skia.Rect.MakeXYWH(cx, cy, self.cell, self.cell)
            c.drawRect(Rk, paint((196, 190, 178), 0.9 * a, stroke=3))
            f = clamp(n * grow - k)
            if f > 0:
                c.drawRect(skia.Rect.MakeXYWH(cx, cy, self.cell * f, self.cell), paint(ACCENT, a))


class CalendarSlips(Item):
    """A paper year planner (12 month cells, 4 x 3) on the tray; slips (small paper receipts) fly into the cells one by
    one from t0 to t1, `per` to a month (the newest flash orange). (x, y) = centre. CalendarSlips(x, y, w, h, t_in,
    months, per, t0, t1)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, months, per, t0, t1, t_out=None, z=None, sfx=True, size=80):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.months, self.per, self.t0, self.t1, self.size = x, y, w, h, list(months), per, t0, t1, size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("ticks", self.t0, 0.3, {"dur": self.t1 - self.t0})] if self.sfx else []

    def _cell(self, m):
        cw, ch = (self.w - 60) / 4, (self.h - 60) / 3
        return self.x - self.w / 2 + 30 + (m % 4) * cw, self.y - self.h / 2 + 30 + (m // 4) * ch, cw, ch

    def n_at(self, t):
        n = len(self.months) * self.per
        return int(clamp((t - self.t0) / max(1e-6, self.t1 - self.t0)) * n + 1e-6) if t >= self.t0 else 0

    def texts_for_check(self, res, t=None):
        out = []
        for m, name in enumerate(self.months):
            x0, y0, cw, ch = self._cell(m)
            w_ = kit.text_width(res, name, self.size, "cond", 0.06)
            out.append((name, self.size, "cond", (x0 + 40 + w_ / 2, y0 + 30 + self.size * 0.72)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(16, 24), paint((0, 0, 0), 0.28 * a, blur=18))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((150, 140, 120), 0.5 * a, stroke=4))
        n = len(self.months) * self.per
        dt = (self.t1 - self.t0) / n
        for m, name in enumerate(self.months):
            x0, y0, cw, ch = self._cell(m)
            c.drawRect(skia.Rect.MakeXYWH(x0, y0, cw, ch), paint((190, 182, 166), 0.8 * a, stroke=3))
            draw_text(c, res, name, x0 + 40, y0 + 30 + self.size * 0.72, self.size, "cond", MUTE, a, 0.06, "left")
            sw, sh_ = (cw - 80) / self.per - 16, ch * 0.46
            for j in range(self.per):
                k = m * self.per + j
                tk = self.t0 + k * dt
                u = ease_out_cubic(ramp(t, tk, 0.25))
                if u <= 0:
                    rr = skia.Rect.MakeXYWH(x0 + 40 + j * (sw + 16), y0 + ch * 0.42, sw, sh_)
                    gp = paint((196, 190, 178), 0.8 * a, stroke=3); gp.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
                    c.drawRect(rr, gp)
                    continue
                sx = x0 + 40 + j * (sw + 16)
                sy = y0 + ch * 0.42
                ox, oy = (1 - u) * 380, -(1 - u) * 260
                Rs = skia.Rect.MakeXYWH(sx + ox, sy + oy, sw, sh_)
                c.drawRect(Rs.makeOffset(6, 10), paint((0, 0, 0), 0.25 * a, blur=6))
                c.drawRect(Rs, paint(PAPER, a))
                fl = 1 - ramp(t, tk + 0.25, 0.35)
                c.drawRect(Rs, paint(_mix((150, 140, 120), ACCENT, fl), a, stroke=4 + 4 * fl))
                for q in range(3):
                    c.drawLine(Rs.left() + 12, Rs.top() + 22 + q * 22, Rs.right() - 12 - (q % 2) * 20, Rs.top() + 22 + q * 22,
                               paint((176, 168, 152), 0.9 * a, stroke=6))


class PaleTierRow(TierRow):
    """TierRow drawn PALE (a lighter, half-transparent tier with a dark outline): a second kind of unit beside the solid
    one (4E: accounts solid, people pale). Same arguments as TierRow."""

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t_in - 0.01:
            return
        full = int(math.floor(self.n + 1e-9))
        frac = self.n - full
        tot = full + (1 if frac > 1e-6 else 0)
        for k in range(tot):
            u = ease_out_cubic(ramp(t, self.t_in + k * self.rise, 0.25))
            if u <= 0:
                continue
            cut = frac if (k == full and frac > 1e-6) else 1.0
            x0 = self.x_at(k)
            R = skia.Rect.MakeXYWH(x0, self.y - self.h / 2 + (1 - u) * 60, self.w * cut, self.h)
            c.drawRoundRect(R, self.w * 0.18, self.w * 0.18, paint((250, 236, 214), 0.85 * a * u))
            c.drawRoundRect(R, self.w * 0.18, self.w * 0.18, paint(ACCENT_DEEP, 0.9 * a * u, stroke=6))
            c.drawLine(R.left() + self.w * 0.14, R.top() + 8, R.left() + self.w * 0.14, R.bottom() - 8, paint(ACCENT_DEEP, 0.4 * a * u, stroke=4))


class PaperClip(Item):
    """A brass paper clip (seen from above) holding two papers at (x, y), long axis vertical. PaperClip(x, y, t_in, size=200)"""
    z = 60

    def __init__(self, x, y, t_in, size=200.0, rot=0.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.size, self.rot = x, y, size, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.size, self.y - self.size, self.size * 2, self.size * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        s = self.size
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        p = skia.Path()
        w1, w2 = s * 0.22, s * 0.14
        p.moveTo(-w2, s * 0.30); p.lineTo(-w2, -s * 0.38)
        p.arcTo(skia.Rect.MakeLTRB(-w2, -s * 0.38 - w2, w2, -s * 0.38 + w2), 180, 180, False)
        p.lineTo(w2, s * 0.40)
        p.arcTo(skia.Rect.MakeLTRB(-w1, s * 0.40 - w1, w1, s * 0.40 + w1), 0, 180, False)
        p.lineTo(-w1, -s * 0.46)
        q = skia.Path(p); q.offset(8, 12)
        c.drawPath(q, paint((10, 14, 14), 0.35 * a, stroke=14, blur=5))
        c.drawPath(p, paint((176, 136, 60), a, stroke=14))
        c.drawPath(p, paint((250, 226, 160), 0.6 * a, stroke=4))
        c.restore()


class MonthRuler(Item):
    """A steel ruler at TRUE SCALE in months (x0 .. x1 = 0 .. months): a tick each month, longer ticks with labels at
    `labels` (month numbers), a mark at `mark` (an orange line from mark_t). MonthRuler(x0, x1, y, months, t_in,
    labels=(0, 6, 12, 18, 24), mark=12, mark_t=None, h=110)"""
    z = 27

    def __init__(self, x0, x1, y, months, t_in, labels=(0, 6, 12, 18, 24), mark=None, mark_t=None, h=110.0, unit="MONTHS",
                 t_out=None, z=None, sfx=False, size=80):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.months, self.labels, self.mark, self.mark_t, self.h, self.unit = x0, x1, y, months, labels, mark, mark_t, h, unit
        self.size = size

    def px(self, m):
        return self.x0 + (self.x1 - self.x0) * m / self.months

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 400, self.x1 + 600, self.y + 400)

    def _lab(self, m):
        return f"{m} {self.unit}" if m == self.labels[-1] else str(m)

    def texts_for_check(self, res, t=None):
        out = []
        for m in self.labels:
            s = self._lab(m)
            w_ = kit.text_width(res, s, self.size, "cond", 0.05)
            cx = self.px(m) + (w_ / 2 - kit.text_width(res, str(m), self.size, "cond", 0.05) / 2 if m == self.labels[-1] else 0)
            out.append((s, self.size, "cond", (cx, self.y + self.h / 2 + 100)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeLTRB(self.x0 - 50, self.y - self.h / 2, self.x1 + 50, self.y + self.h / 2)
        c.drawRect(R.makeOffset(12, 18), paint((10, 14, 14), 0.28 * a, blur=10))
        c.drawRect(R, _vgrad(0, R.top(), 0, R.bottom(), [STEEL_HI, (200, 204, 208), (150, 156, 160)], [0, 0.5, 1], a))
        c.drawRect(R, paint((80, 86, 90), 0.8 * a, stroke=4))
        for m in range(self.months + 1):
            xx = self.px(m)
            ln = self.h * (0.62 if m in self.labels else 0.32)
            c.drawLine(xx, self.y - self.h / 2, xx, self.y - self.h / 2 + ln, paint(INK, 0.85 * a, stroke=6 if m in self.labels else 4))
        for m in self.labels:
            s = self._lab(m)
            if m == self.labels[-1]:
                draw_text(c, res, s, self.px(m) - kit.text_width(res, str(m), self.size, "cond", 0.05) / 2, self.y + self.h / 2 + 100,
                          self.size, "cond", MUTE, a, 0.05, "left")
            else:
                draw_text(c, res, s, self.px(m), self.y + self.h / 2 + 100, self.size, "cond", MUTE, a, 0.05, "center")
        if self.mark is not None and self.mark_t is not None:
            v = ease_out_cubic(ramp(t, self.mark_t, 0.4))
            if v > 0:
                xx = self.px(self.mark)
                c.drawLine(xx, self.y + self.h / 2, xx, self.y + self.h / 2 - (self.h + 120) * v, paint(ACCENT, a, stroke=14))


# ======================================================================== stage-4 items (chapter VI and the finale)
class CalendarLeaf(Item):
    """A desk-calendar leaf lying on the tray (6B): a paper card with a dark binding strip and two steel rings at its top,
    the month and year printed in the strip, the day as a big printed figure; laid out pale ("?" day) from t_in, the day
    printed and an orange edge lit at lit_t. (x, y) = centre. CalendarLeaf(x, y, w, h, t_in, lit_t, day, month)"""
    z = 29

    def __init__(self, x, y, w, h, t_in, lit_t, day, month, rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.day, self.month, self.rot = x, y, w, h, lit_t, day, month, rot
        self.band = h * 0.20

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - m, self.y - m, 2 * m, 2 * m)

    def cues(self):
        return [("leaf", self.lit_t, 0.3, {})] if self.sfx else []

    def _sizes(self, res):
        ms = min(self.band * 0.50, kit.fit(res, self.month, self.w * 0.80, "cond", 0.08))
        ds = min(self.h * 0.50, kit.fit(res, self.day, self.w * 0.78, "fig", 0.0))
        return ms, ds

    def texts_for_check(self, res, t=None):
        ms, ds = self._sizes(res)
        top = self.y - self.h / 2
        out = [(self.month, ms, "cond", (self.x, top + self.band * 0.5 + ms * 0.34 + 10))]
        if t is None or t >= self.lit_t:
            out.append((self.day, ds, "fig", (self.x, top + self.band + (self.h - self.band) * 0.5 + ds * 0.33)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3)
        ms, ds = self._sizes(res)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(18, 26), paint((10, 14, 14), 0.32 * a, blur=16))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 800.0, pp, off=(R.left(), R.top()))
        for k in range(1, 4):                                         # the leaves under it (a pad), a few px offset
            c.drawLine(R.left() + 8, R.bottom() + 6 * k, R.right() + 4 * k, R.bottom() + 6 * k, paint((214, 206, 190), 0.7 * a, stroke=4))
        B = skia.Rect.MakeXYWH(R.left(), R.top(), self.w, self.band)
        c.drawRect(B, paint(_mix((64, 70, 78), (120, 58, 18), v), a))
        for fx in (0.28, 0.72):                                       # two steel rings through the strip
            cx_ = R.left() + self.w * fx
            c.drawCircle(cx_, R.top() + 4, 30, paint((24, 26, 28), 0.6 * a))
            c.drawRoundRect(skia.Rect.MakeXYWH(cx_ - 18, R.top() - 46, 36, 84), 18, 18, paint(STEEL_LO, a, stroke=12))
        draw_text(c, res, self.month, 0, R.top() + self.band * 0.5 + ms * 0.34 + 10, ms, "cond", (246, 242, 232), a, 0.08, "center")
        yb = R.top() + self.band + (self.h - self.band) * 0.5 + ds * 0.33
        if v > 0:
            draw_text(c, res, self.day, 0, yb, ds, "fig", INK, a * v, 0.0, "center")
        if v < 1:
            draw_text(c, res, "?" * len(self.day), 0, yb, ds, "fig", (206, 200, 188), a * (1 - v), 0.0, "center")
        c.drawRect(R, paint(_mix((150, 140, 120), ACCENT, v), a, stroke=4 + 8 * v))
        c.restore()


class GuardRail(Item):
    """A steel guard rail lying along the tray (6C): a polished tube from x0 to x1 at y on round bolted posts (seen from
    above), its shadow on the steel; at lit_t an orange painted stripe runs along it (left -> right over dur) and its posts
    light. GuardRail(x0, x1, y, t_in, lit_t, posts=3, w=36)"""
    z = 27

    def __init__(self, x0, x1, y, t_in, lit_t, posts=3, w=36.0, dur=0.6, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.lit_t, self.posts, self.w, self.dur = x0, x1, y, lit_t, posts, w, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 200, self.x1 + 200, self.y + 200)

    def cues(self):
        return [("rail", self.lit_t, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ease_out_cubic(ramp(t, self.lit_t, self.dur))
        w, y = self.w, self.y
        R = skia.Rect.MakeLTRB(self.x0, y - w / 2, self.x1, y + w / 2)
        c.drawRoundRect(R.makeOffset(26, 34), w / 2, w / 2, paint((10, 14, 14), 0.30 * a, blur=12))
        xs = [self.x0 + (self.x1 - self.x0) * k / (self.posts - 1) for k in range(self.posts)]
        for px in xs:                                                 # the posts: round flanges with four bolts
            c.drawCircle(px + 18, y + 24, w * 1.5, paint((10, 14, 14), 0.25 * a, blur=10))
            c.drawCircle(px, y, w * 1.45, _vgrad(0, y - w * 1.45, 0, y + w * 1.45, [STEEL_HI, STEEL, STEEL_LO], [0, 0.45, 1], a))
            c.drawCircle(px, y, w * 1.45, paint(_mix(STEEL_LO, ACCENT, v), a, stroke=5 + 3 * v))
            for k in range(4):
                ang = math.pi / 4 + k * math.pi / 2
                c.drawCircle(px + math.cos(ang) * w * 1.0, y + math.sin(ang) * w * 1.0, 6, paint((80, 84, 88), a))
        c.drawRoundRect(R, w / 2, w / 2, _vgrad(0, R.top(), 0, R.bottom(), [STEEL_LO, STEEL_HI, STEEL, STEEL_LO],
                                                 [0, 0.3, 0.6, 1], a))
        c.drawRoundRect(R, w / 2, w / 2, paint((90, 96, 100), 0.6 * a, stroke=3))
        if v > 0:
            Rp = skia.Rect.MakeLTRB(self.x0, y - w * 0.30, self.x0 + (self.x1 - self.x0) * v, y + w * 0.30)
            c.drawRoundRect(Rp.makeOutset(10, 10), w / 2, w / 2, paint(ACCENT, 0.25 * a, blur=14))
            c.drawRoundRect(Rp, w * 0.3, w * 0.3, paint(ACCENT, 0.95 * a))


class SafetyNet(Item):
    """A cord safety net hung between four steel posts, seen from straight above (6D): the mesh sags toward its centre
    (drawn pinched, its middle darker); `drop` = (t, title, sub): a paper slip falls into the middle at t (from above:
    big with a far shadow, then landing; the net dips under it). (x, y) = centre. SafetyNet(x, y, w, h, t_in, drop=None)"""
    z = 28

    def __init__(self, x, y, w, h, t_in, drop=None, cell=110.0, sag=0.16, slip=(980.0, 300.0), t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.drop, self.cell, self.sag, self.slip = x, y, w, h, drop, cell, sag, slip

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("net", self.drop[0] + 0.40, 0.3, {})] if (self.sfx and self.drop) else []

    def _sizes(self, res):
        sw, sh = self.slip
        ts = min(sh * 0.34, kit.fit(res, self.drop[1], sw * 0.80, "cond", 0.05))
        ss = min(sh * 0.24, kit.fit(res, self.drop[2], sw * 0.86, "cond", 0.05))
        return ts, ss

    def texts_for_check(self, res, t=None):
        if not self.drop or (t is not None and t < self.drop[0] + 0.45):
            return []
        ts, ss = self._sizes(res)
        sh = self.slip[1]
        return [(self.drop[1], ts, "cond", (self.x, self.y - sh * 0.08)), (self.drop[2], ss, "cond", (self.x, self.y + sh * 0.30))]

    def _pt(self, u, v, dip):
        """mesh point (u, v in -1..1) -> world, pinched toward the centre by the sag (deeper = smaller from above)"""
        r2 = min(1.0, (u * u + v * v) / 2.0)
        k = 1.0 - (self.sag + dip) * (1.0 - r2) * (1.0 - 0.35 * max(abs(u), abs(v)))
        return self.x + u * self.w / 2 * k, self.y + v * self.h / 2 * k

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        dip = 0.0
        if self.drop:
            td = self.drop[0]
            u = ramp(t, td + 0.40, 0.7)
            dip = 0.10 * math.sin(math.pi * min(1.0, u * 1.0)) * (1 - u) * 2.2 if u > 0 else 0.0
        W2, H2 = self.w / 2, self.h / 2
        c.drawOval(skia.Rect.MakeXYWH(self.x - W2 * 0.75, self.y - H2 * 0.7, W2 * 1.5, H2 * 1.4), paint((10, 14, 14), 0.20 * a, blur=60))
        nu, nv = max(4, int(self.w / self.cell)), max(4, int(self.h / self.cell))
        cord = paint((226, 214, 186), 0.95 * a, stroke=7)
        cord_sh = paint((10, 14, 14), 0.22 * a, stroke=7, blur=4)
        for pass_ in (0, 1):
            for i in range(nu + 1):
                p = skia.Path()
                for j in range(0, 41):
                    uu, vv = -1 + 2 * i / nu, -1 + 2 * j / 40
                    px, py = self._pt(uu, vv, dip)
                    if pass_ == 0:
                        px, py = px + 18, py + 26
                    (p.moveTo if j == 0 else p.lineTo)(px, py)
                c.drawPath(p, cord_sh if pass_ == 0 else cord)
            for j in range(nv + 1):
                p = skia.Path()
                for i in range(0, 41):
                    uu, vv = -1 + 2 * i / 40, -1 + 2 * j / nv
                    px, py = self._pt(uu, vv, dip)
                    if pass_ == 0:
                        px, py = px + 18, py + 26
                    (p.moveTo if i == 0 else p.lineTo)(px, py)
                c.drawPath(p, cord_sh if pass_ == 0 else cord)
        rope = paint((196, 176, 132), a, stroke=16)                   # the border rope and the four posts
        p = skia.Path()
        for k, (uu, vv) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))):
            (p.moveTo if k == 0 else p.lineTo)(*self._pt(uu, vv, dip))
        c.drawPath(p, rope)
        for (uu, vv) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            px, py = self._pt(uu, vv, dip)
            c.drawCircle(px + 20, py + 26, 48, paint((10, 14, 14), 0.3 * a, blur=10))
            c.drawCircle(px, py, 46, _vgrad(0, py - 46, 0, py + 46, [STEEL_HI, STEEL, STEEL_LO], [0, 0.45, 1], a))
            c.drawCircle(px, py, 46, paint(STEEL_LO, a, stroke=5))
        if not self.drop:
            return
        td, title, sub = self.drop
        u = ramp(t, td, 0.45)
        if u <= 0:
            return
        e = u * u                                                     # falling: accelerating, from above (bigger)
        k = 1.35 - 0.35 * e - 0.04 * (dip / 0.1 if dip > 0 else 0)
        sw, sh = self.slip
        sx_, sy_ = self.x, self.y - 160 * (1 - e)
        c.save(); c.translate(sx_, sy_); c.rotate(-4 + 3 * e); c.scale(k, k)
        R = skia.Rect.MakeXYWH(-sw / 2, -sh / 2, sw, sh)
        off = 30 + 150 * (1 - e)
        c.drawRect(R.makeOffset(off * 0.7, off), paint((10, 14, 14), (0.18 + 0.14 * e) * a, blur=12 + 30 * (1 - e)))
        c.drawRect(R, paint(PAPER, a * min(1.0, u * 3)))
        c.drawRect(skia.Rect.MakeXYWH(-sw / 2, -sh / 2, 30, sh), paint(ACCENT, a * min(1.0, u * 3)))
        c.drawRect(R.makeInset(14, 14), paint((150, 130, 110), 0.6 * a, stroke=4))
        ts, ss = self._sizes(res)
        draw_text(c, res, title, 0, -sh * 0.08, ts, "cond", INK, a * min(1.0, u * 3), 0.05, "center")
        draw_text(c, res, sub, 0, sh * 0.30, ss, "cond", MUTE, a * min(1.0, u * 3), 0.05, "center")
        c.restore()


class PathsCard(Item):
    """A small price card (6F's lesson 5, an ILLUSTRATION: no company, no data): the past drawn as one solid line up to a
    dashed TODAY mark (from t_past), then `n` pale dashed paths fanning out into the future (from t_fut), each ending in a
    small '?'. (x, y) = centre. PathsCard(x, y, w, h, t_in, t_past, t_fut, now='TODAY')"""
    z = 29

    def __init__(self, x, y, w, h, t_in, t_past, t_fut, now="TODAY", dur=0.7, t_out=None, z=None, sfx=True, size=72):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_past, self.t_fut, self.now, self.dur, self.size = x, y, w, h, t_past, t_fut, now, dur, size
        self.P = skia.Rect.MakeXYWH(x - w / 2 + 80, y - h / 2 + 110, w - 160, h - 210)
        past = [(0.0, 0.62), (0.06, 0.55), (0.12, 0.60), (0.18, 0.44), (0.24, 0.50), (0.30, 0.36), (0.36, 0.42),
                (0.42, 0.30), (0.48, 0.34), (0.54, 0.24)]
        self.past = past
        self.split = 0.54
        self.futs = [[(0.54, 0.24), (0.66, 0.14), (0.80, 0.10), (0.96, 0.04)],
                     [(0.54, 0.24), (0.68, 0.30), (0.82, 0.26), (0.96, 0.34)],
                     [(0.54, 0.24), (0.66, 0.44), (0.80, 0.58), (0.96, 0.72)]]

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pencil", self.t_past, 0.3, {})] if self.sfx else []

    def xy(self, p):
        return self.P.left() + p[0] * self.P.width(), self.P.top() + p[1] * self.P.height()

    def texts_for_check(self, res, t=None):
        w_ = kit.text_width(res, self.now, self.size, "cond", 0.06)
        x_, _ = self.xy((self.split, 0))
        return [(self.now, self.size, "cond", (x_, self.P.bottom() + self.size * 1.05))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(16, 24), paint((10, 14, 14), 0.30 * a, blur=14))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 800.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((150, 140, 120), 0.5 * a, stroke=4))
        P = self.P
        gp = paint((200, 192, 178), 0.8 * a, stroke=3)
        for k in range(1, 5):
            yy = P.top() + P.height() * k / 5
            c.drawLine(P.left(), yy, P.right(), yy, gp)
        c.drawLine(P.left(), P.bottom(), P.right(), P.bottom(), paint(MUTE, 0.8 * a, stroke=5))
        c.drawLine(P.left(), P.top(), P.left(), P.bottom(), paint(MUTE, 0.8 * a, stroke=5))
        xn, _ = self.xy((self.split, 0))
        dl = paint(ACCENT, 0.9 * a, stroke=6); dl.setPathEffect(skia.DashPathEffect.Make([22, 16], 0))
        c.drawLine(xn, P.top() - 30, xn, P.bottom(), dl)
        draw_text(c, res, self.now, xn, P.bottom() + self.size * 1.05, self.size, "cond", ACCENT_DEEP, a, 0.06, "center")
        u = ramp(t, self.t_past, self.dur)
        if u > 0:
            path = skia.Path(); path.moveTo(*self.xy(self.past[0]))
            for p in self.past[1:]:
                path.lineTo(*self.xy(p))
            c.drawPath(partial_path(path, u), paint(INK, a, stroke=14))
        for k, f in enumerate(self.futs):
            v = ramp(t, self.t_fut + 0.12 * k, 0.6)
            if v <= 0:
                continue
            path = skia.Path(); path.moveTo(*self.xy(f[0]))
            for p in f[1:]:
                path.lineTo(*self.xy(p))
            q = paint((150, 156, 162), a, stroke=10); q.setPathEffect(skia.DashPathEffect.Make([26, 20], 0))
            c.drawPath(partial_path(path, v), q)
            if v > 0.95:
                ex, ey = self.xy(f[-1])
                draw_text(c, res, "?", ex + 34, ey + 26, 76, "sten", ACCENT_DEEP, a * ramp(t, self.t_fut + 0.12 * k + 0.55, 0.2), 0.0, "left")


class Halo(Item):
    """Finale: a soft orange glow round a world rect (seen from far away: a few screen px of light), rising over dur from
    t_in, held, settling to `rest` from t_down. (x, y) = centre, w x h, width = the glow's reach (world px). (From L033.)
    Halo(x, y, w, h, t_in, width=500, dur=0.6, t_down=None, rest=0.45, strength=0.6)"""
    z = 70

    def __init__(self, x, y, w, h, t_in, width=500.0, dur=0.6, t_down=None, rest=0.45, strength=0.6, t_out=None, z=None,
                 sfx=False, rgb=ACCENT_LT, fill=0.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.width, self.dur = x, y, w, h, width, dur
        self.t_down, self.rest, self.strength, self.rgb, self.fill = t_down, rest, strength, rgb, fill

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
        if self.fill > 0:                                            # (L034) a soft wash of light over the rect itself
            c.drawRoundRect(R, self.width * 0.3, self.width * 0.3, paint(self.rgb, self.fill * self.strength * u, blur=self.width * 0.4))
        c.drawRoundRect(R, self.width * 0.5, self.width * 0.5,
                        paint(self.rgb, 0.55 * self.strength * u, stroke=self.width * 0.9, blur=self.width * 0.6))
        c.drawRoundRect(R, self.width * 0.3, self.width * 0.3, paint(self.rgb, 0.9 * self.strength * u, stroke=self.width * 0.22))


def runner_path_pts(start, end, step=400.0):
    """The courier's route along the runner, as world points: from `start` (x, y) on row 1 along every row and round every
    fold to `end` (x, y) on a later row (odd rows run right, even rows left; the folds at FOLD x). For the finale's glint."""
    (xs, ys), (xe, ye) = start, end
    r0, r1 = int(round(ys / RY)), int(round(ye / RY))
    corners = [(xs, ys)]
    for r in range(r0, r1):
        y = r * RY
        fx = X_RIGHT + FOLD_DX if r % 2 == 0 else X_LEFT - FOLD_DX       # row index r = chapter r + 1
        corners += [(fx, y), (fx, y + RY)]
    corners.append((xe, ye))
    pts = []
    for (x0, y0), (x1, y1) in zip(corners, corners[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
        pts += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(n)]
    pts.append(corners[-1])
    return pts


class Glint(Item):
    """Finale: a soft orange GLINT running the courier's route along the runner (pts, e.g. runner_path_pts) from t_in to
    t_end: a bright head and a fading tail of `tail` world px (screen-blended), leaving a faint sheen that fades after
    t_end + hold. Glint(pts, t_in, t_end, width=900, tail=40000, hold=3.0). (L033's river glint, for a runner.)"""
    z = 72

    def __init__(self, pts, t_in, t_end, width=900.0, tail=40000.0, hold=3.0, t_out=None, z=None, sfx=False, rgb=ACCENT_LT):
        super().__init__(t_in, t_out, z, sfx)
        self.t_end, self.width, self.tail, self.rgb, self.hold = t_end, width, tail, rgb, hold
        self.pts = list(pts)
        self.cum = [0.0]
        for (x0, y0), (x1, y1) in zip(self.pts, self.pts[1:]):
            self.cum.append(self.cum[-1] + math.hypot(x1 - x0, y1 - y0))
        self.total = self.cum[-1]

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

    def _at(self, s):
        for i in range(1, len(self.cum)):
            if self.cum[i] >= s:
                u = (s - self.cum[i - 1]) / max(1e-6, self.cum[i] - self.cum[i - 1])
                (x0, y0), (x1, y1) = self.pts[i - 1], self.pts[i]
                return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        return self.pts[-1]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ease_in_out(ramp(t, self.t_in, self.t_end - self.t_in))
        head = u * self.total
        fade_all = 1.0 - ramp(t, self.t_end + self.hold, 1.5)
        if fade_all <= 0:
            return
        c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kScreen))
        nseg = 10
        for k in range(nseg):                                        # the tail, brighter toward the head
            s1 = head - self.tail * k / nseg
            s0 = head - self.tail * (k + 1) / nseg
            if s1 <= 0:
                continue
            al = (1.0 - k / nseg) ** 1.6 * (1.0 - 0.7 * ramp(t, self.t_end, 0.8))
            pth = self._sub(max(0.0, s0), min(self.total, s1))
            c.drawPath(pth, paint(self.rgb, 0.55 * al * fade_all, stroke=self.width * (0.6 + 0.4 * al), blur=self.width * 0.5))
        hx, hy = self._at(min(head, self.total))
        hl = fade_all * (1.0 - 0.5 * ramp(t, self.t_end + 0.6, 1.2))
        c.drawCircle(hx, hy, self.width * 1.6, paint(self.rgb, 0.85 * hl, blur=self.width * 0.9))
        c.drawCircle(hx, hy, self.width * 0.6, paint((255, 246, 232), 0.9 * hl, blur=self.width * 0.3))
        sheen = ramp(t, self.t_in, 0.6) * fade_all                   # a faint sheen on the runner it passed
        if sheen > 0:
            pth = self._sub(0.0, min(self.total, head))
            c.drawPath(pth, paint(self.rgb, 0.12 * sheen, stroke=self.width * 1.4, blur=self.width * 0.8))
        c.restore()
