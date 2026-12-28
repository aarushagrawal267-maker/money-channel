"""L032_dhirubhai: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE THAAN. A merchant's long dark TEAK COUNTER in a Mumbai cloth market, seen from straight above, under a warm
lamp. Across it lies ONE continuous BOLT (a thaan) unrolled from its roll at the top left and folded back and forth in six
rows, one row per chapter (rows go DOWN the counter; odd rows are travelled left -> right, even rows right -> left; at the
row ends the bolt is folded flat, two diagonal creases, onto the next row). The bolt CHANGES MATERIAL as the story moves
back along the chain (the chain as one material changing form):
    row 1 (I THE DESK)          loose cotton YARN: a flat warp of cream threads, not yet woven
    row 2 (II TRADER BECOMES MAKER)  woven SUITING: a warm stone-coloured herringbone (the mill's cloth)
    row 3 (III THE EQUITY CULT) SHIRTING: an off-white poplin with a fine grey pinstripe
    row 4 (IV THE CHAIN)        glossy white POLYESTER filament (station A) -> brushed STEEL (B, petrochemicals) ->
                                the crude-oil PIPELINE (C-F): a pale grey painted pipe seen from above, flanges and bolts
    rows 5-6 (V, VI)            the PIPELINE goes on (stage 4 may light its end for the finale)
The stations are positions on the bolt (content box 3600 x 1600 inside the 1900-high band), marked by the transverse
creases a folded bolt keeps; between them the material runs on, and on the counter strips between the rows lie the
merchant's things (a black telephone, brass shears, tailor's chalk, a hank of yarn, a glass of chai, polyester spools, a
valve wheel, a dish of polyester chips). At the row ends, on the bolt, the THAAN TICKETS: J = a printed mill ticket (the
chapter's numeral, title, sub; the numeral is re-inked RANI PINK as the chapter starts: NumeralLit); U = a blank
merchant's ticket on which the payoff is stamped as the chapter ends (PaintMark). Above row 1, on the bare counter, the
hook's SWATCH FIELD: 16,799 small cut swatches of undyed cloth (130 x 130 places), ONE SWATCH = ₹70 crore of sales, all
of 1977 (the first swatch, rani pink, at the bottom-left corner; the rest are laid out on line 5).
ONE accent: RANI PINK (the Indian dye: the key figure, marks, the chalk of the turn, the numerals): ACCENT fills / rings,
ACCENT_DEEP as type on the light materials, ACCENT_LT on the dark teak. Dark ink on the bolt; cream on the teak. The unit:
ONE SWATCH = one stated unit (said wherever swatches count; swatches compared share one size and pitch).

Written for L032 (stage 1):
    yarn_tex / suiting_tex / shirting_tex / poly_tex / steel_tex / teak_tex / paper_tex    tileable textures (numpy,
                  deterministic, built once a process; tiled with drawImageRect, no shaders)
    CounterBoard  the whole world: the counter (teak, brass edge strip, the lamp's warm pool), the roll, the bolt (six rows,
                  five folds, per-row materials, creases, selvedges), the tickets (J printed, U blank until PaintMark), the
                  props, the swatch field (lit by sw_lit(t)), the legend plate. Far away one cached image; close up live
                  vectors (culled to the view). base(c, res, rect, t) redraws the plain board.
    BoardBand     the caption mask: the plain board over the bottom of the frame
    Veil          lets an old cluster sink back into the bolt (the plain board drawn over a world rect)
    Flash         a ticket is struck: a soft flash, a pink ring, a small shake (sound "stamp")
    PaintMark     the chapter's payoff stamped onto its U ticket: kicker, line, the accent line in rani pink
    NumeralLit    a J ticket's numeral re-inked rani pink (the next chapter starts)
    SpeechPage    a printed speech page (RECREATION quoting only his published words): grey rows for the rest of the
                  page, the real sentences set in lines, highlighted in pale pink at given times (hi=)
    Pins          two dressmaker's pins (glass heads) holding a print or a page onto the bolt
    Ticket        a small thaan ticket laid out pale and lit at lit_t (pink edge, dark type): 1C's IN THIS FILM
    LitTxt        kit Txt drawn faint until lit_t (a position laid out on arrival, never half-empty)
    ChalkMap      a schematic map chalked on the cloth (coasts from rough lat/lon, places, dashed routes drawing on)
    Chit          a paper chit pinned to the bolt with one or two words (1F: MAKER / TRADER / BUYER)
    Swatch        one cut swatch (pinked edges), used as a hero of the unit
    ChainStrip    THE CHAIN: five small linked tickets (year, product, place), each '?' until its reveal time and lit
                  rani pink on its word; links drawn as two interlocked rings (planned for II, III, IV, VI)
    Rule, Arrow, Bracket, Ring, Loop, Ping, Check, Strike   marks (from L031, recoloured; chalk=True: a chalk stroke)
Added in stage 2 (chapters II-III):
    ChainStrip    (extended) a link may carry a 4th element, a NOTE line (the first ticket: 1957 OR 1958 · ACCOUNTS
                  DIFFER); q_lit=[t] inks a ticket's '?' rani pink and lets it breathe. Size for every stage: 3560 x 480,
                  gap 100 (facts.CHAIN_W / CHAIN_H / CHAIN_GAP)
    SpeechPage._paper   the sheet drawn by a method (a subclass draws another paper)
    Clipping      a news clipping (SpeechPage with torn top / bottom edges and newsprint): the outlet's words only
    BoltTicket    a printed bolt ticket (clipped corners, double rule, brass eyelet and cord), plain-type rows printed
                  on their words (2B VIMAL / ONLY VIMAL; 2F's plain card)
    BrassClip     a brass bulldog clip holding a photo at its top edge (2E, 3E)
    MoneyPlate    an engraved brass plate "₹ ?" whose "?" is inked pink (the money question, no figure: 2D, 2F)
    FoldSlip      a plain slip folded in half that unfolds: face A -> face B with small swatches (3C: A LOAN -> SHARES)
    SwatchPile    n swatches (fractional: the last cut to its fraction) in a grid, one size and pitch, laid out pale then
                  coloured one by one (3B 1 vs 7, 3C ≈ 6 vs ≈ 94 at ONE SWATCH = 10 LAKH SHARES)
    PaperCrowd    a chalked oval ground filling with cut-paper figures, back row to front (3D: numberless, ILLUSTRATION)
    TapeMeasure   a tailor's tape measure unrolling along a curve (2C, a prop: its numbers are decoration)
Added in stage 3 (chapters IV-V):
    poly_tex      (re-made) glossy polyester FILAMENT: round strands along x, pearly streaks (it read as cloth before)
    ChainStrip    (extended) dashed=[...]: an unrevealed ticket drawn as an empty dashed slot (1C's slot style)
    draw_figure   one cut-paper figure (PaperCrowd's drawing) for any item
    FilamentSpool a spool of shiny polyester filament lying on its side, a strand drawing off it (4A)
    SteelPlate    a riveted steel nameplate whose rows are STAMPED at their times ('????' before) (4B)
    GaugeDial     a pressure gauge on the pipe: unnumbered ticks, the needle swings to a mark (a picture) (4C)
    CrudeDrop     a drop of crude oil falls into the open-question slot and spreads into a glossy dark square (4D)
    FigureRung    one rung of the shareholder ladder: n paper figures (fractional last), filled column by column (4F, 5A)
    PlainCard     a plain printed card, rows printed by a plain fade (no movement) or lit from faint (5C, 5E, 5F)
    draw_table_chair / Pictogram   a line pictogram of a table and a chair on a card (5F)
Added in stage 4 (chapter VI and the finale; nothing above was changed):
    Stencil       lettering STENCILLED on the pipe: a faint '????' ghost, then sprayed on at once with an overspray mist and
                  the stencil's bridge across every letter (6A)
    Ledger        a merchant's ACCOUNT BOOK (bahi-khata) lying open: pink-ruled columns, entries written in the merchant's
                  hand on their times, the amount appearing at once, a total double-ruled (6B; an ILLUSTRATION)
    HangTicket    BoltTicket with a short cord and a rani-pink edge band when chosen (6E's lesson tickets)
    IssueField    a field of 10,000+ small swatches from one cached image, laid out pale, laid row by row (6C)
    LogRod        a brass measuring rod engraved as a LOG SCALE (a mark per x10), its spans inked pink one by one (6D)
    TicketCrowd   a field of blank merchant's tickets, one lit pink, the rest greying (6F: survivorship, an ILLUSTRATION)
    EndPlate      the finale's small rani-pink plate (1A's ₹150 desk card, with the table-and-chair pictogram)
    Halo          the finale's soft rani-pink glow round a world rect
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

# ---------------------------------------------------------------- colours (a teak counter under a warm lamp)
TEAK = (96, 56, 32)                # the counter
TEAK_DK = (48, 26, 14)
FLOOR = (18, 14, 12)               # beyond the counter: the shop in shadow
BRASS = (198, 158, 76)
BRASS_HI = (248, 222, 150)
BRASS_DK = (118, 86, 34)
YARN = (232, 222, 198)             # row 1: loose cotton yarn
SUITING = (206, 190, 160)          # row 2: the mill's herringbone suiting
SHIRTING = (242, 244, 246)         # row 3: poplin shirting, fine pinstripe
POLY = (242, 242, 246)             # row 4 A: glossy polyester filament
STEEL = (178, 184, 190)            # row 4 B: brushed steel (petrochemicals)
PIPE = (198, 204, 198)             # rows 4 C-F, 5, 6: the pipeline (painted pale grey)
PAPER = (246, 240, 226)            # printed pages, tickets, chits
INK = (38, 30, 34)                 # type on the bolt (dark ink)
MUTE = (108, 96, 86)               # notes, sources on the bolt
DIMTXT = (182, 172, 154)           # LitTxt's unlit colour on the light materials (faint, laid out)
GHOST = (172, 162, 146)            # unlit things on the bolt (bare swatches, skeleton lines)
ACCENT = (214, 36, 112)            # THE accent: RANI PINK (fills, rings, chalk marks, the key figure's tag)
ACCENT_DEEP = (166, 18, 84)        # rani pink as TYPE on the light materials
ACCENT_LT = (248, 120, 176)        # rani pink on the dark teak (far rings, the field's first swatch glow)
HILITE = (250, 200, 222)           # a pale pink highlighter band on paper (dark type on top)
CREAM = (240, 228, 204)            # type on the teak
CHALK = (250, 246, 238)            # tailor's chalk (white) on the darker materials
WARM = (255, 214, 150)             # lamp light

# ---------------------------------------------------------------- geometry (shared with scene.py)
BAND_H = 1900.0                    # the bolt's width (a row's height)
SW_W, SW_H = 3600.0, 1600.0        # a station's content box
CX, RY = 5400.0, 2900.0            # station pitch along a row; row pitch (rows go DOWN)
NCOL, NROW = 6, 6
TICKET_W, TICKET_H = 3200.0, 1500.0  # a thaan ticket at a row end (on the bolt)
LABEL_W, LABEL_H = TICKET_W, TICKET_H
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the two ticket columns (-5400, 32,400)
FOLD_DX = 2700.0                   # the bolt folds this far beyond the ticket columns (fold column centre)
ROLL_X = X_LEFT - FOLD_DX - 200    # the roll the bolt comes off (row 1, far left)
SW_P, SW_S = 46.0, 40.0            # the swatch field: pitch, swatch size
SW_COLS, SW_ROWS = 130, 130
SW_X0 = 1 * CX - SW_COLS * SW_P / 2 + SW_P / 2     # centre of the field's first column (above station 1B)
SW_YB = -BAND_H / 2 - 330.0 - SW_S / 2              # centre of the field's bottom row (just above row 1's top edge)
_TEX = {}


def row_y(ch):
    return (ch - 1) * RY


def material(ch, x):
    """The bolt's material at (row ch, world x)."""
    if ch == 1:
        return "yarn"
    if ch == 2:
        return "suiting"
    if ch == 3:
        return "shirting"
    if ch == 4:
        if x > 4.5 * CX:
            return "poly"
        if x > 3.5 * CX:
            return "steel"
        return "pipe"
    return "pipe"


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


# ====================================================================== textures (tiles along x = the bolt's length)

def yarn_tex():
    """512 px tile (tiled at 1100 world px) of loose cotton yarn laid flat: parallel cream threads along x (about 23
    world px each), each a plied thread (a round crown, a diagonal twist highlight, a dark gap to the next), slubs, a
    little waviness; not woven."""
    if "yarn" not in _TEX:
        n = 512
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        wav = 0.9 * _aniso_noise(n, 90.0, 6.0, 71)
        pitch = 10.666667
        yw = yy + wav
        ph = (yw % pitch) / pitch
        crown = np.clip(1.0 - np.abs(ph - 0.5) * 2.0, 0, 1) ** 0.5           # 0 at the gaps, 1 at a thread's crown
        twist = 0.5 + 0.5 * np.cos((xx + (yw % pitch) * 1.4) * 2 * math.pi / 8.0)   # the ply's diagonal ridges
        tone = _aniso_noise(n, 1.4, 120.0, 72)                        # per-thread tone (nearly constant along x)
        slub = _aniso_noise(n, 36.0, 1.2, 73)
        v = 0.74 + 0.24 * crown + 0.07 * (twist - 0.5) * crown + 0.03 * tone + 0.02 * slub
        base = np.array(YARN, np.float32)
        _TEX["yarn"] = _img(base[None, None, :] * v[..., None])
    return _TEX["yarn"]


def suiting_tex():
    """512 px tile (tiled at 1300 world px) of a herringbone suiting: a 2/2 twill (period 12 px) in 64 px columns that
    change direction, warm sand colour; the zig-zag reads from zoom ~0.5 up."""
    if "suiting" not in _TEX:
        n = 512
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        col = (xx // 64).astype(int) % 2
        d = np.where(col == 0, xx + yy, xx - yy)
        tw = np.clip(np.sin(d * 2 * math.pi / 12.8) * 1.6, -1, 1)
        v = 0.95 + 0.055 * tw + 0.015 * _periodic_noise(n, 1.0, 81) + 0.012 * _periodic_noise(n, 40.0, 82)
        seam = (np.abs((xx % 64) - 0) < 1.5).astype(np.float32)
        v -= 0.05 * seam
        base = np.array(SUITING, np.float32)
        _TEX["suiting"] = _img(base[None, None, :] * v[..., None])
    return _TEX["suiting"]


def shirting_tex():
    """512 px tile (tiled at 900 world px) of a poplin shirting in a soft blue Bengal stripe: pale blue bands 26 px wide
    every 64 px (about 46 / 112 world px) along x, a fine plain weave, a crisp edge to each band."""
    if "shirting" not in _TEX:
        n = 512
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        weave = 0.5 + 0.25 * (np.sin(xx * 2 * math.pi / 4.0) + np.sin(yy * 2 * math.pi / 4.0))
        v = 0.98 + 0.03 * weave + 0.008 * _periodic_noise(n, 30.0, 91)
        ph = yy % 64
        band = np.clip(np.minimum(ph - 19, 45 - ph) * 0.8, 0, 1)[..., None]
        base = np.array(SHIRTING, np.float32)
        blue = np.array((206, 218, 238), np.float32)
        img = (base * (1 - band) + blue * band) * v[..., None]
        _TEX["shirting"] = _img(img)
    return _TEX["shirting"]


def poly_tex():
    """512 px tile of glossy POLYESTER FILAMENT (stage 3): a flat warp of continuous round filaments along x (bright
    centres, fine dark separations, a slight periodic wave), long pearly specular streaks: shiny strands, not cloth."""
    if "poly" not in _TEX:
        n = 512
        rng = np.random.default_rng(101)
        strands, y = [], 0.0
        while y < n:
            w = rng.uniform(3.5, 8.5)
            strands.append((y, w, rng.uniform(-1, 1)))
            y += w
        sc = n / y
        yy = np.arange(n)[:, None].astype(np.float32)
        xx = np.arange(n)[None, :].astype(np.float32)
        off = 1.6 * np.sin(2 * math.pi * xx / n * 2 + 0.7) + 0.9 * np.sin(2 * math.pi * xx / n * 5 + 2.1)
        yv = (yy + off) % n
        bright = np.zeros((n, n), np.float32)
        edge = np.zeros((n, n), np.float32)
        for (y0, w, b) in strands:
            a0, w0 = y0 * sc, w * sc
            d = (yv - a0) % n
            inside = d < w0
            u = np.where(inside, d / w0, 0)
            bright += np.where(inside, np.sin(math.pi * u) ** 0.6, 0) * (0.92 + 0.08 * b)
            edge += np.where(inside, (np.abs(u - 0.5) > 0.42).astype(np.float32), 0)
        sheen = np.clip(_aniso_noise(n, 140.0, 10.0, 102) - 0.4, 0, None) ** 1.3
        fine = _aniso_noise(n, 30.0, 0.6, 103)
        v = 0.80 + 0.17 * bright - 0.08 * edge + 0.11 * sheen + 0.015 * fine
        base = np.array((238, 240, 246), np.float32)
        _TEX["poly"] = _img(np.clip(base[None, None, :] * v[..., None], 0, 255))
    return _TEX["poly"]


def steel_tex():
    """512 px tile of brushed steel: fine brushed lines along x, soft cloudy reflections."""
    if "steel" not in _TEX:
        n = 512
        br = _aniso_noise(n, 80.0, 0.6, 111)
        cl = _periodic_noise(n, 70.0, 112)
        v = 0.97 + 0.035 * br + 0.04 * cl
        base = np.array(STEEL, np.float32)
        _TEX["steel"] = _img(base[None, None, :] * v[..., None])
    return _TEX["steel"]


def pipe_tex():
    """512 px tile of a painted pipe's top surface: faint brush marks along x, a little grime."""
    if "pipe" not in _TEX:
        n = 512
        br = _aniso_noise(n, 40.0, 1.5, 121)
        gr = _periodic_noise(n, 25.0, 122)
        v = 0.98 + 0.02 * br + 0.025 * gr
        base = np.array(PIPE, np.float32)
        _TEX["pipe"] = _img(base[None, None, :] * v[..., None])
    return _TEX["pipe"]


def teak_tex():
    """1024 x 512 tile of an old polished teak counter: long grain along x, board seams every 512 px, darker pores."""
    if "teak" not in _TEX:
        n, m = 1024, 512
        g1 = _aniso_noise(n, 90.0, 2.0, 131, m)
        g2 = _aniso_noise(n, 12.0, 0.8, 132, m)
        rings = 0.5 + 0.5 * np.sin((np.arange(m)[:, None] + 18 * g1) * 2 * math.pi / 37.0)
        v = 0.92 + 0.10 * rings * 0.6 + 0.06 * g1 + 0.03 * g2
        yy = np.arange(m)[:, None].repeat(n, 1)
        seam = (np.abs(yy - 0) < 3).astype(np.float32)
        v = v * (1 - 0.35 * seam)
        base = np.array(TEAK, np.float32)
        _TEX["teak"] = _img(base[None, None, :] * v[..., None])
    return _TEX["teak"]


def paper_tex():
    if "paper" not in _TEX:
        n = 512
        v = 1 + _periodic_noise(n, 2.0, 141) * 0.012 + _periodic_noise(n, 60.0, 142) * 0.02
        base = np.array(PAPER, np.float32)
        _TEX["paper"] = _img(base[None, None, :] * v[..., None])
    return _TEX["paper"]


TEXF = {"yarn": yarn_tex, "suiting": suiting_tex, "shirting": shirting_tex, "poly": poly_tex, "steel": steel_tex,
        "pipe": pipe_tex}
TEX_TILE = {"yarn": 1100.0, "suiting": 1300.0, "shirting": 900.0, "poly": 900.0, "steel": 900.0, "pipe": 900.0}


# ====================================================================== small drawings (props)

def _shadow(c, path_or_rect, a=0.45, dx=26, dy=34, blur=22):
    p = paint((0, 0, 0), a, blur=blur)
    if isinstance(path_or_rect, skia.Path):
        q = skia.Path(path_or_rect); q.offset(dx, dy); c.drawPath(q, p)
    else:
        c.drawRoundRect(path_or_rect.makeOffset(dx, dy), 30, 30, p)


def draw_phone(c, x, y, s=1.0):
    """A black rotary desk telephone from above (x, y = centre; ~760 x 640 at s=1)."""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-8)
    body = skia.Path(); body.addRoundRect(skia.Rect.MakeXYWH(-330, -230, 660, 520), 150, 150)
    _shadow(c, body, 0.5)
    c.drawPath(body, _vgrad(-330, -230, 330, 290, [(46, 46, 50), (14, 14, 16)]))
    c.drawCircle(0, 70, 190, paint((26, 26, 28), 1.0))
    c.drawCircle(0, 70, 190, paint((90, 90, 96), 0.6, stroke=10))
    for k in range(10):
        a = math.radians(-60 + k * 27)
        c.drawCircle(math.cos(a) * 130, 70 + math.sin(a) * 130, 30, paint((210, 206, 196), 0.9))
        c.drawCircle(math.cos(a) * 130, 70 + math.sin(a) * 130, 30, paint((20, 20, 22), 0.9, stroke=6))
    c.drawCircle(0, 70, 62, paint((236, 230, 214), 1.0))
    hs = skia.Path(); hs.addRoundRect(skia.Rect.MakeXYWH(-380, -330, 760, 170), 80, 80)
    _shadow(c, hs, 0.55, 14, 20, 14)
    c.drawPath(hs, _vgrad(0, -330, 0, -160, [(60, 60, 64), (10, 10, 12)]))
    for dx in (-290, 290):
        c.drawCircle(dx, -245, 95, paint((20, 20, 22), 1.0))
        c.drawCircle(dx - 20, -265, 50, paint((90, 90, 96), 0.35))
    cord = skia.Path(); cord.moveTo(330, 150)
    for k in range(1, 14):
        cord.lineTo(330 + k * 30, 150 + math.sin(k * 1.7) * 28 + k * 18)
    c.drawPath(cord, paint((16, 16, 18), 1.0, stroke=16))
    c.restore()


def draw_shears(c, x, y, s=1.0, rot=-20):
    """Brass-handled tailor's shears from above (~900 long)."""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(rot)
    for sgn in (-1, 1):
        bl = skia.Path(); bl.moveTo(-40, 0); bl.lineTo(520, sgn * 28); bl.lineTo(540, sgn * 6); bl.lineTo(-40, -sgn * 30); bl.close()
        _shadow(c, bl, 0.45, 18, 24, 12)
        c.drawPath(bl, _vgrad(0, -40, 0, 40, [(220, 224, 228), (130, 136, 142)]))
    for sgn in (-1, 1):
        ring = skia.Rect.MakeXYWH(-360, sgn * 70 - 75, 260, 150)
        c.drawOval(ring.makeOffset(16, 22), paint((0, 0, 0), 0.4, blur=12))
        c.drawOval(ring, paint(BRASS, 1.0, stroke=34))
        c.drawLine(-110, sgn * 60, -20, sgn * 12, paint(BRASS_DK, 1.0, stroke=34))
    c.drawCircle(-30, 0, 26, paint(BRASS_HI, 1.0))
    c.restore()


def draw_chalk(c, x, y, s=1.0, rgb=(232, 120, 170), rot=12):
    """A flat triangle of tailor's chalk (~300 px)."""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(rot)
    p = skia.Path(); p.moveTo(-170, 110); p.lineTo(170, 110); p.lineTo(0, -170); p.close()
    _shadow(c, p, 0.4, 14, 20, 12)
    c.drawPath(p, _vgrad(0, -170, 0, 110, [_shade(rgb, 1.1), _shade(rgb, 0.85)]))
    c.drawPath(p, paint(_shade(rgb, 0.7), 0.6, stroke=6))
    c.restore()


def draw_hank(c, x, y, s=1.0, rgb=(206, 184, 140), rot=0):
    """A hank of yarn: a long twisted skein of many threads, folded on itself, tied with two red bands (~1100 x 340)."""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(rot)
    o = skia.Path(); o.addRoundRect(skia.Rect.MakeXYWH(-560, -170, 1120, 340), 170, 170)
    _shadow(c, o, 0.40)
    c.drawPath(o, paint(_shade(rgb, 0.95), 1.0))
    for k in range(-15, 16):                                   # the twist: diagonal threads across the skein
        xx = k * 36
        c.drawLine(xx - 90, -150, xx + 90, 150, paint(_shade(rgb, 0.72 if k % 2 else 1.12), 0.9, stroke=10))
    c.save(); c.clipPath(o, skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeXYWH(-560, -170, 1120, 70), paint((0, 0, 0), 0.10))
    c.restore()
    c.drawPath(o, paint(_shade(rgb, 0.6), 0.9, stroke=10))
    for bx in (-250, 250):
        c.drawRect(skia.Rect.MakeXYWH(bx - 28, -186, 56, 372), paint((168, 54, 64), 1.0))
    c.restore()


def draw_chai(c, x, y, s=1.0):
    """A glass of cutting chai on its saucer-less ring, from above (~260 across)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawCircle(18, 24, 130, paint((0, 0, 0), 0.4, blur=16))
    c.drawCircle(0, 0, 128, paint((230, 236, 236), 0.35))
    c.drawCircle(0, 0, 128, paint((240, 246, 246), 0.8, stroke=10))
    c.drawCircle(0, 0, 104, _vgrad(-100, -100, 100, 100, [(196, 134, 70), (150, 92, 40)]))
    c.drawCircle(-34, -38, 30, paint((240, 210, 170), 0.35))
    c.restore()


def draw_spool(c, x, y, s=1.0, rgb=POLY):
    """A cone of polyester yarn from above: concentric rings, a dark centre (~420 across)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawCircle(20, 28, 215, paint((0, 0, 0), 0.45, blur=18))
    c.drawCircle(0, 0, 210, _vgrad(-210, -210, 210, 210, [_shade(rgb, 1.05), _shade(rgb, 0.82)]))
    for r in range(70, 210, 16):
        c.drawCircle(0, 0, r, paint(_shade(rgb, 0.86), 0.5, stroke=3))
    c.drawCircle(0, 0, 62, paint((90, 70, 52), 1.0))
    c.drawCircle(0, 0, 30, paint((20, 16, 12), 1.0))
    c.restore()


def draw_valve(c, x, y, s=1.0):
    """A cast-iron gate-valve hand wheel from above (~560 across), red-brown paint."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawCircle(24, 30, 280, paint((0, 0, 0), 0.45, blur=20))
    rim = paint((120, 50, 40), 1.0, stroke=60)
    c.drawCircle(0, 0, 250, rim)
    for k in range(5):
        a = math.radians(k * 72 + 10)
        c.drawLine(0, 0, math.cos(a) * 250, math.sin(a) * 250, paint((110, 46, 36), 1.0, stroke=44))
    c.drawCircle(0, 0, 80, paint((90, 38, 30), 1.0))
    c.drawCircle(0, 0, 36, paint((170, 176, 180), 1.0))
    c.restore()


def draw_pellets(c, x, y, s=1.0):
    """A small steel dish of white polyester chips (PET pellets) (~420 across)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawCircle(20, 26, 215, paint((0, 0, 0), 0.45, blur=18))
    c.drawCircle(0, 0, 210, _vgrad(-210, -210, 210, 210, [(200, 204, 208), (120, 126, 132)]))
    c.drawCircle(0, 0, 176, paint((150, 156, 160), 1.0))
    for k in range(140):
        r = 160 * math.sqrt(_hash(k * 3.1)); a = _hash(k * 7.7) * 6.283
        px, py = math.cos(a) * r, math.sin(a) * r
        c.drawOval(skia.Rect.MakeXYWH(px - 13, py - 9, 26, 18), paint((246, 246, 240), 0.95))
        c.drawOval(skia.Rect.MakeXYWH(px - 13, py - 9, 26, 18), paint((170, 170, 166), 0.6, stroke=2))
    c.restore()


def draw_rod(c, x, y, s=1.0, rot=0):
    """A brass merchant's measuring rod with engraved ticks (~2000 long)."""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(rot)
    R = skia.Rect.MakeXYWH(-1000, -45, 2000, 90)
    c.drawRect(R.makeOffset(20, 26), paint((0, 0, 0), 0.45, blur=14))
    c.drawRect(R, _vgrad(0, -45, 0, 45, [BRASS_HI, BRASS, BRASS_DK]))
    for k in range(41):
        xx = -1000 + k * 50
        c.drawLine(xx, -45, xx, -45 + (40 if k % 10 == 0 else 22 if k % 5 == 0 else 12), paint(BRASS_DK, 0.9, stroke=4))
    c.restore()


PROPS = {"phone": draw_phone, "shears": draw_shears, "chalk": draw_chalk, "hank": draw_hank, "chai": draw_chai,
         "spool": draw_spool, "valve": draw_valve, "pellets": draw_pellets, "rod": draw_rod}


def draw_swatch(c, x, y, s, rgb, a=1.0, rot=0.0, pinked=True):
    """One cut swatch of cloth (pinked edges), centre (x, y), s across."""
    if s * 1.0 < 6 or not pinked:
        c.drawRect(skia.Rect.MakeXYWH(x - s / 2, y - s / 2, s, s), paint(rgb, a))
        return
    c.save(); c.translate(x, y); c.rotate(rot)
    n = 7
    p = skia.Path()
    h = s / 2
    pts = []
    for side in range(4):
        for k in range(n):
            u = (k + 0.5) / n
            o = h * (1.0 if k % 2 == 0 else 0.93)
            if side == 0:
                pts.append((-h + 2 * h * u, -o))
            elif side == 1:
                pts.append((o, -h + 2 * h * u))
            elif side == 2:
                pts.append((h - 2 * h * u, o))
            else:
                pts.append((-o, h - 2 * h * u))
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    if s > 60:
        q = skia.Path(p); q.offset(s * 0.06, s * 0.08); c.drawPath(q, paint((0, 0, 0), 0.35 * a, blur=s * 0.06))
    c.drawPath(p, paint(rgb, a))
    if s > 60:
        c.drawPath(p, paint(_shade(rgb, 0.8), 0.5 * a, stroke=max(1.5, s * 0.02)))
    c.restore()


# ====================================================================== the board

class CounterBoard(Item):
    """THE THAAN, the whole world (see the module docstring).
    CounterBoard(stations=[(x, y, label)], ulabels=[(x, y, label)], jlabels=[(x, y, numeral, title, sub, label)],
                 extent=(l, t, r, b) (the counter), legend="...", props=[(kind, x, y, s, rot)])
    .sw_lit(t) -> how many swatches of the field are laid (0 .. SW_N; the first is the 1977 one; scene.py sets it).
    base(c, res, rect, t) draws the plain board inside rect (t=None: the field as at its last state, no live layer)."""
    z = -90

    def __init__(self, stations, ulabels, jlabels, extent, legend="", props=(), sw_n=16_799):
        super().__init__(-1.0, None, None, False)
        self.stations, self.ulabels, self.jlabels, self.legend = stations, ulabels, jlabels, legend
        self.props = list(props)
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.sw_n = sw_n
        self.sw_lit = lambda t: sw_n
        self.legend_rect = skia.Rect.MakeXYWH(l + 700, b - 900, 7400, 460)
        # the bolt as rectangles: rows and folds, each with (rect, material function)
        self.segs = []
        for ch in range(1, NROW + 1):
            y = row_y(ch)
            xl = (ROLL_X if ch == 1 else X_LEFT - FOLD_DX - BAND_H / 2)
            xr = X_RIGHT + FOLD_DX + BAND_H / 2
            if ch == NROW:
                xl = X_LEFT - FOLD_DX + 300           # the last row ends past U6 (a pipe end cap)
            self.segs.append(("row", ch, skia.Rect.MakeLTRB(xl, y - BAND_H / 2, xr, y + BAND_H / 2)))
        for ch in range(1, NROW):
            xf = X_RIGHT + FOLD_DX if ch % 2 == 1 else X_LEFT - FOLD_DX
            y0, y1 = row_y(ch), row_y(ch + 1)
            self.segs.append(("fold", ch, skia.Rect.MakeLTRB(xf - BAND_H / 2, y0 - BAND_H / 2, xf + BAND_H / 2,
                                                              y1 + BAND_H / 2)))
        self.field = skia.Rect.MakeLTRB(SW_X0 - SW_P / 2, SW_YB - SW_ROWS * SW_P + SW_P / 2,
                                        SW_X0 + SW_COLS * SW_P - SW_P / 2, SW_YB + SW_P / 2)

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
        c.drawRect(rect, paint(FLOOR, 1.0))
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
            key = ("counter", id(self))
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
        self._field(c, res, r2, k, t)

    # ---------------------------------------------------------------- the counter, the bolt, the tickets, the props
    def _static(self, c, res, rect, k):
        R = self.rect
        _tile(c, teak_tex(), rect, 1700.0, skia.Paint(), off=(R.left(), R.top()))
        # the lamp's warm pool and the counter's darker ends
        g = skia.GradientShader.MakeRadial(skia.Point(R.centerX() - 3000, R.centerY() - 2000), max(R.width(), R.height()) * 0.62,
                                           [skia.Color(255, 214, 150, 34), skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 120)],
                                           [0.0, 0.55, 1.0])
        gp = skia.Paint(); gp.setShader(g); c.drawRect(rect, gp)
        # the brass edge strip along the counter's front (bottom) and left edges
        for E_ in (skia.Rect.MakeLTRB(R.left(), R.bottom() - 120, R.right(), R.bottom()),
                   skia.Rect.MakeLTRB(R.left(), R.top(), R.left() + 120, R.bottom()),
                   skia.Rect.MakeLTRB(R.right() - 120, R.top(), R.right(), R.bottom()),
                   skia.Rect.MakeLTRB(R.left(), R.top(), R.right(), R.top() + 120)):
            if _rect_hit(rect, E_):
                c.drawRect(E_, _vgrad(E_.left(), E_.top(), E_.right(), E_.bottom(), [BRASS_HI, BRASS, BRASS_DK]))
        if _rect_hit(rect, self.field.makeOutset(400, 400)):
            c.drawRect(self.field.makeOutset(120, 120).makeOffset(30, 40), paint((0, 0, 0), 0.18, blur=60))
        for (kind, x, y, s, rot) in self.props:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - 1300 * s, y - 900 * s, 2600 * s, 1800 * s)):
                f = PROPS[kind]
                if kind in ("shears", "chalk", "hank", "rod"):
                    f(c, x, y, s, rot=rot)
                else:
                    f(c, x, y, s)
        # the roll the bolt comes off (row 1, far left)
        rr = skia.Rect.MakeLTRB(ROLL_X - 520, -BAND_H / 2 - 60, ROLL_X + 520, BAND_H / 2 + 60)
        if _rect_hit(rect, rr.makeOutset(300, 300)):
            c.drawRoundRect(rr.makeOffset(40, 50), 120, 120, paint((0, 0, 0), 0.5, blur=40))
            c.drawRoundRect(rr, 120, 120, _vgrad(rr.left(), 0, rr.right(), 0,
                                                 [_shade(YARN, 0.55), _shade(YARN, 1.02), _shade(YARN, 0.9), _shade(YARN, 0.5)],
                                                 [0, 0.4, 0.7, 1]))
            for j in range(1, 14):
                xx = rr.left() + j * rr.width() / 14
                c.drawLine(xx, rr.top() + 30, xx, rr.bottom() - 30, paint(_shade(YARN, 0.75), 0.35, stroke=6))
            core = skia.Rect.MakeLTRB(ROLL_X - 120, rr.top() - 90, ROLL_X + 120, rr.top() + 40)
            c.drawRoundRect(core, 30, 30, paint((150, 112, 70), 1.0))
            core2 = skia.Rect.MakeLTRB(ROLL_X - 120, rr.bottom() - 40, ROLL_X + 120, rr.bottom() + 90)
            c.drawRoundRect(core2, 30, 30, paint((150, 112, 70), 1.0))
        # the bolt
        for (kind, ch, S) in self.segs:
            if not _rect_hit(rect, S.makeOutset(200, 200)):
                continue
            if kind == "row":
                self._row(c, res, rect, ch, S, k)
        for (kind, ch, S) in self.segs:
            if kind == "fold" and _rect_hit(rect, S.makeOutset(200, 200)):
                self._fold(c, res, rect, ch, S, k)
        for (x, y, lab) in self.ulabels:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - TICKET_W, y - TICKET_H, 2 * TICKET_W, 2 * TICKET_H)):
                self._ticket(c, res, x, y, None, None, None, k)
        for (x, y, num, title, sub, lab) in self.jlabels:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - TICKET_W, y - TICKET_H, 2 * TICKET_W, 2 * TICKET_H)):
                self._ticket(c, res, x, y, num, title, sub, k)
        if self.legend and _rect_hit(rect, self.legend_rect.makeOutset(200, 200)):
            L = self.legend_rect
            c.drawRoundRect(L.makeOffset(20, 26), 30, 30, paint((0, 0, 0), 0.45, blur=18))
            c.drawRoundRect(L, 30, 30, _vgrad(0, L.top(), 0, L.bottom(), [BRASS_HI, BRASS, BRASS_DK]))
            c.drawRoundRect(L.makeInset(26, 26), 18, 18, paint(BRASS_DK, 0.8, stroke=8))
            sz = min(170, kit.fit(res, self.legend, L.width() - 260, "cond", 0.06))
            draw_text(c, res, self.legend, L.centerX(), L.centerY() + sz * 0.30, sz, "cond", (52, 34, 14), 0.95, 0.06, "center")

    def _fill_material(self, c, rect, S, mat, k):
        if mat == "pipe":
            _tile(c, pipe_tex(), S, TEX_TILE[mat], skia.Paint(), off=(0.0, S.top()))
            # the pipe is a cylinder seen from above: darker towards both edges, a soft highlight off-centre
            top, bot = S.top(), S.bottom()
            c.drawRect(S, _vgrad(0, top, 0, bot, [color_t((0, 0, 0), 0.55), color_t((0, 0, 0), 0.10), color_t((0, 0, 0), 0.0),
                                                 color_t((255, 255, 255), 0.10), color_t((0, 0, 0), 0.0),
                                                 color_t((0, 0, 0), 0.12), color_t((0, 0, 0), 0.60)],
                                  [0.0, 0.07, 0.16, 0.36, 0.6, 0.92, 1.0]))
        else:
            off = (0.0, S.top())
            _tile(c, TEXF[mat](), S, TEX_TILE[mat], skia.Paint(), off=off)
            if mat == "poly":     # (stage 3) a glossy sheet of filament: two specular bands, slightly darker edges
                c.drawRect(S, _vgrad(0, S.top(), 0, S.bottom(),
                                     [color_t((0, 0, 0), 0.10), color_t((255, 255, 255), 0.0), color_t((255, 255, 255), 0.30),
                                      color_t((255, 255, 255), 0.0), color_t((255, 255, 255), 0.14), color_t((255, 255, 255), 0.0),
                                      color_t((0, 0, 0), 0.12)], [0.0, 0.16, 0.30, 0.44, 0.62, 0.78, 1.0]))

    def _row(self, c, res, rect, ch, S, k):
        y = row_y(ch)
        # shadow of the bolt on the counter
        c.drawRect(S.makeOffset(34, 46), paint((0, 0, 0), 0.5, blur=36))
        if ch == 4:      # three materials along this row, changing in the gaps (A polyester, B steel, C-F pipe)
            cuts = [(4.5 * CX, S.right(), "poly"), (3.5 * CX, 4.5 * CX, "steel"), (S.left(), 3.5 * CX, "pipe")]
        else:
            cuts = [(S.left(), S.right(), material(ch, 0.0))]
        for (x0, x1, mat) in cuts:
            Sp = skia.Rect.MakeLTRB(max(x0, S.left()), S.top(), min(x1, S.right()), S.bottom())
            if not _rect_hit(rect, Sp.makeOutset(50, 50)):
                continue
            c.save(); c.clipRect(Sp, skia.ClipOp.kIntersect, True)
            self._fill_material(c, rect, Sp, mat, k)
            c.restore()
            self._edges(c, Sp, mat, ch)
        if ch == 4:      # the joins between materials: a crimped ferrule (poly -> steel) and a weld + flange (steel -> pipe)
            for xj, kind in ((4.5 * CX, "crimp"), (3.5 * CX, "flange")):
                self._join(c, xj, y, kind)
        # creases between stations (a folded bolt keeps them) / flanges on the pipe
        for col in range(-1, NCOL + 1):
            xg = col * CX + CX / 2
            if not (S.left() + 200 < xg < S.right() - 200):
                continue
            mat = material(ch, xg)
            if mat == "pipe":
                self._join(c, xg, y, "flange")
            elif mat == "steel":
                c.drawLine(xg, S.top(), xg, S.bottom(), paint((90, 94, 98), 0.8, stroke=10))
                c.drawLine(xg + 8, S.top(), xg + 8, S.bottom(), paint((230, 232, 236), 0.5, stroke=4))
            else:
                c.drawRect(skia.Rect.MakeLTRB(xg - 60, S.top(), xg, S.bottom()), _vgrad(xg - 60, 0, xg, 0,
                           [color_t((0, 0, 0), 0.0), color_t((0, 0, 0), 0.10)]))
                c.drawRect(skia.Rect.MakeLTRB(xg, S.top(), xg + 50, S.bottom()), _vgrad(xg, 0, xg + 50, 0,
                           [color_t((255, 255, 255), 0.22), color_t((255, 255, 255), 0.0)]))
        if ch == NROW:   # the pipe's end cap past U6
            self._join(c, S.left() + 60, y, "cap")

    def _edges(self, c, S, mat, ch):
        if mat in ("yarn", "suiting", "shirting"):
            # selvedges: a denser woven edge along both sides
            for yy, sgn in ((S.top(), 1), (S.bottom(), -1)):
                E_ = skia.Rect.MakeLTRB(S.left(), min(yy, yy + sgn * 46), S.right(), max(yy, yy + sgn * 46))
                base = YARN if mat == "yarn" else SUITING if mat == "suiting" else SHIRTING
                c.drawRect(E_, paint(_shade(base, 0.86), 0.9))
                c.drawLine(S.left(), yy + sgn * 46, S.right(), yy + sgn * 46, paint(_shade(base, 0.7), 0.6, stroke=4))
        elif mat == "poly":
            c.drawLine(S.left(), S.top() + 6, S.right(), S.top() + 6, paint((255, 255, 255), 0.8, stroke=10))
        elif mat == "steel":
            c.drawRect(S, paint((70, 74, 80), 0.8, stroke=16))

    def _join(self, c, x, y, kind):
        h = BAND_H / 2
        if kind == "flange":
            R = skia.Rect.MakeLTRB(x - 70, y - h - 60, x + 70, y + h + 60)
            c.drawRect(R.makeOffset(24, 30), paint((0, 0, 0), 0.45, blur=18))
            c.drawRect(R, _vgrad(R.left(), 0, R.right(), 0, [(120, 122, 120), (214, 214, 208), (150, 152, 148), (96, 98, 96)],
                                 [0, 0.35, 0.7, 1]))
            for j in range(9):
                by = y - h + 40 + j * (2 * h - 80) / 8
                c.drawCircle(x - 115, by, 26, paint((70, 72, 74), 1.0))
                c.drawCircle(x + 115, by, 26, paint((70, 72, 74), 1.0))
                c.drawCircle(x - 120, by - 6, 10, paint((200, 200, 196), 0.6))
                c.drawCircle(x + 110, by - 6, 10, paint((200, 200, 196), 0.6))
        elif kind == "crimp":
            R = skia.Rect.MakeLTRB(x - 110, y - h - 30, x + 110, y + h + 30)
            c.drawRect(R.makeOffset(20, 26), paint((0, 0, 0), 0.4, blur=16))
            c.drawRect(R, _vgrad(R.left(), 0, R.right(), 0, [(140, 144, 150), (226, 228, 232), (120, 124, 130)]))
            for j in range(12):
                yy = y - h + j * 2 * h / 11
                c.drawLine(R.left(), yy, R.right(), yy, paint((90, 94, 100), 0.6, stroke=6))
        elif kind == "cap":
            R = skia.Rect.MakeLTRB(x - 160, y - h - 40, x + 60, y + h + 40)
            c.drawRoundRect(R.makeOffset(24, 30), 60, 60, paint((0, 0, 0), 0.5, blur=18))
            c.drawRoundRect(R, 60, 60, _vgrad(R.left(), 0, R.right(), 0, [(100, 102, 100), (200, 200, 194), (120, 122, 118)]))

    def _fold(self, c, res, rect, ch, S, k):
        """The bolt folded flat onto the next row: the vertical run between two rows, its two corner squares carrying
        the diagonal creases; the upper half in this row's material, the lower half in the next row's."""
        right = ch % 2 == 1
        y0, y1 = row_y(ch), row_y(ch + 1)
        ym = (y0 + y1) / 2
        c.drawRect(S.makeOffset(34, 46), paint((0, 0, 0), 0.5, blur=36))
        for (ya, yb, chm) in ((S.top(), ym, ch), (ym, S.bottom(), ch + 1)):
            xm = S.centerX()
            mat = material(chm, X_RIGHT if right else X_LEFT) if chm != 4 else ("poly" if right else "pipe")
            Sp = skia.Rect.MakeLTRB(S.left(), ya, S.right(), yb)
            c.save(); c.clipRect(Sp, skia.ClipOp.kIntersect, True)
            self._fill_material(c, rect, Sp, mat, k)
            c.restore()
        # the material change at the middle of the run: a seam
        c.drawLine(S.left(), ym, S.right(), ym, paint((0, 0, 0), 0.25, stroke=14))
        # creases: diagonal across each corner square, a shadow on the folded-under side
        for (ys, sgn) in ((y0, 1), (y1, -1)):
            xa = S.left() if right else S.right()
            xb = S.right() if right else S.left()
            ya_, yb_ = ys - sgn * BAND_H / 2, ys + sgn * BAND_H / 2
            p = skia.Path(); p.moveTo(xa, yb_); p.lineTo(xb, ya_)
            c.drawPath(p, paint((0, 0, 0), 0.35, stroke=26, blur=8))
            c.drawPath(p, paint((255, 255, 255), 0.25, stroke=8))
            tri = skia.Path(); tri.moveTo(xa, yb_); tri.lineTo(xb, ya_); tri.lineTo(xb, yb_); tri.close()
            c.drawPath(tri, paint((0, 0, 0), 0.10))

    def _ticket(self, c, res, x, y, num, title, sub, k):
        """A thaan ticket on the bolt: printed (J: numeral, title, sub) or blank (U: ruled for the payoff)."""
        R = skia.Rect.MakeXYWH(x - TICKET_W / 2, y - TICKET_H / 2, TICKET_W, TICKET_H)
        c.drawRect(R.makeOffset(28, 38), paint((0, 0, 0), 0.45, blur=28))
        pp = skia.Paint()
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        c.drawRect(R.makeInset(60, 60), paint((92, 64, 50), 0.9, stroke=10))
        c.drawRect(R.makeInset(90, 90), paint((92, 64, 50), 0.6, stroke=4))
        for (cx_, cy_) in ((R.left() + 60, R.top() + 60), (R.right() - 60, R.top() + 60), (R.left() + 60, R.bottom() - 60),
                           (R.right() - 60, R.bottom() - 60)):
            c.drawCircle(cx_, cy_, 22, paint((92, 64, 50), 0.9))
        # the eyelet and its thread (a ticket is tied to the bolt)
        ex = R.left() + 210
        c.drawCircle(ex, y, 46, paint((92, 64, 50), 1.0, stroke=10))
        c.drawCircle(ex, y, 36, paint((60, 40, 30), 0.5))
        if num is not None:
            draw_text(c, res, num, R.left() + 360, y + 250, 620, "display", INK, 1.0, 0.0, "left")
            tx = R.left() + 360 + kit.text_width(res, num, 620, "display", 0.0) + 120
            wmax = R.right() - 140 - tx
            ts = min(200, kit.fit(res, title, wmax, "serif", 0.01))
            draw_text(c, res, title, tx, y + 10, ts, "serif", INK, 1.0, 0.01, "left")
            ss = min(110, kit.fit(res, sub, wmax, "cond", 0.06))
            draw_text(c, res, sub, tx, y + 10 + ss * 1.6, ss, "cond", MUTE, 1.0, 0.06, "left")
            c.drawLine(tx, y - ts * 1.05, R.right() - 140, y - ts * 1.05, paint((92, 64, 50), 0.6, stroke=5))
        else:
            for j in range(3):
                yy = y - 260 + j * 330
                c.drawLine(R.left() + 360, yy + 120, R.right() - 180, yy + 120, paint((150, 128, 110), 0.45, stroke=5))

    # ---------------------------------------------------------------- the swatch field (live: lit grows on line 5)
    def _sw_pos(self, i):
        r, cidx = i // SW_COLS, i % SW_COLS
        return SW_X0 + cidx * SW_P, SW_YB - r * SW_P

    def _sw_rgb(self, i):
        """undyed and natural cottons (cream, ecru, oatmeal, light khaki, grey): a merchant's swatches, never pink"""
        h, g = _hash(i * 1.618), _hash(i * 7.31 + 2.0)
        pal = ((236, 228, 206), (222, 208, 178), (210, 196, 168), (200, 190, 170), (226, 222, 212), (190, 178, 150))
        a_, b_ = pal[int(h * 6) % 6], pal[int(g * 6) % 6]
        return _mix(a_, b_, 0.35)

    def _field(self, c, res, rect, k, t):
        F_ = self.field
        if not _rect_hit(rect, F_.makeOutset(200, 200)):
            return
        n = self.sw_n if t is None else int(clamp(self.sw_lit(t), 0, self.sw_n))
        if n <= 0:
            return
        r2 = skia.Rect.MakeLTRB(max(rect.left(), F_.left()), max(rect.top(), F_.top()),
                                min(rect.right(), F_.right()), min(rect.bottom(), F_.bottom()))
        cols_vis = r2.width() / SW_P + 2
        rows_vis = r2.height() / SW_P + 2
        live = cols_vis * rows_vis < 5000
        if live:
            c0 = max(0, int((r2.left() - SW_X0) / SW_P) - 1)
            c1 = min(SW_COLS - 1, int((r2.right() - SW_X0) / SW_P) + 1)
            rw0 = max(0, int((SW_YB - r2.bottom()) / SW_P) - 1)
            rw1 = min(SW_ROWS - 1, int((SW_YB - r2.top()) / SW_P) + 1)
            pinked = SW_S * k > 9
            for rw in range(rw0, rw1 + 1):
                for cc in range(c0, c1 + 1):
                    i = rw * SW_COLS + cc
                    if i >= n:
                        break
                    x, y = self._sw_pos(i)
                    rgb = ACCENT if i == 0 else self._sw_rgb(i)
                    draw_swatch(c, x, y, SW_S, rgb, 1.0, (_hash(i * 3.3) - 0.5) * 6, pinked)
            return
        key = ("field", id(self))
        if key not in res.cache:
            cs = min(res.scale, 4096 / F_.width())
            w, h = int(F_.width() * cs) + 2, int(F_.height() * cs) + 2
            surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.ColorType.kRGBA_8888_ColorType,
                                                               skia.AlphaType.kPremul_AlphaType))
            with surf as cc_:
                cc_.clear(skia.Color(0, 0, 0, 0)); cc_.scale(cs, cs); cc_.translate(-F_.left(), -F_.top())
                for i in range(1, self.sw_n):
                    x, y = self._sw_pos(i)
                    jx, jy = (_hash(i * 2.7) - 0.5) * 5, (_hash(i * 5.9) - 0.5) * 5
                    cc_.drawRect(skia.Rect.MakeXYWH(x - SW_S / 2 + jx, y - SW_S / 2 + jy, SW_S, SW_S),
                                 paint(self._sw_rgb(i), 1.0))
            res.cache[key] = (surf.makeImageSnapshot().withDefaultMipmaps(), cs)
        img, cs = res.cache[key]
        full_rows = n // SW_COLS
        part = n % SW_COLS
        c.save()
        clip = skia.Path()
        yb = F_.bottom()
        clip.addRect(skia.Rect.MakeLTRB(F_.left(), yb - full_rows * SW_P, F_.right(), yb))
        if part:
            clip.addRect(skia.Rect.MakeLTRB(F_.left(), yb - (full_rows + 1) * SW_P, F_.left() + part * SW_P,
                                            yb - full_rows * SW_P))
        c.clipPath(clip, skia.ClipOp.kIntersect, True)
        c.drawImageRect(img, skia.Rect.MakeLTRB(0, 0, img.width(), img.height()),
                        skia.Rect.MakeLTRB(F_.left(), F_.top(), F_.left() + img.width() / cs, F_.top() + img.height() / cs),
                        SAMPLING, skia.Paint(AntiAlias=True), skia.Canvas.kStrict_SrcRectConstraint)
        c.restore()
        x, y = self._sw_pos(0)
        c.drawRect(skia.Rect.MakeXYWH(x - SW_S / 2, y - SW_S / 2, SW_S, SW_S), paint(ACCENT, 1.0))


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
        return (130, min(190, kit.fit(res, self.line, self.w, "serif", 0.01)),
                min(170, kit.fit(res, self.accent, self.w, "cond", 0.04)))

    def _cx(self):
        return self.x + 120

    def texts_for_check(self, res):
        s0, s1, s2 = self._sizes(res)
        return [(self.kicker, s0, "cond", (self._cx(), self.y - 330)), (self.line, s1, "serif", (self._cx(), self.y + 40)),
                (self.accent, s2, "cond", (self._cx(), self.y + 380))]

    def draw(self, c, res, t):
        f = self.fade(t)
        if f <= 0 or t < self.t_in:
            return
        s0, s1, s2 = self._sizes(res)
        cx = self._cx()
        rows = [(self.kicker, s0, "cond", MUTE, self.y - 330, 0.12, 0.0),
                (self.line, s1, "serif", INK, self.y + 40, 0.01, 0.12),
                (self.accent, s2, "cond", ACCENT_DEEP, self.y + 380, 0.04, 0.30)]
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
        draw_text(c, res, self.numeral, R.left() + 360, self.y + 250, 620, "display", ACCENT_DEEP, a, 0.0, "left")
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            c.drawRect(R.makeOutset(60 + 160 * (1 - fl), 60 + 160 * (1 - fl)), paint(ACCENT_LT, 0.55 * fl, stroke=22))


# ====================================================================== documents

class SpeechPage(Item):
    """A printed speech page (a RECREATION quoting only his published words): off-white paper, a small header (the
    occasion and date), grey rows standing in for the rest of the page (never filler words), the real sentences set in
    `lines` (wrapped by the caller) starting at row `at`, each line highlighted in pale pink at its own time
    (hi = [(line_index, t), ...], swept left -> right). (x, y) = centre; w x h; rot (degrees). footer = RECREATION + source.
    SpeechPage(x, y, w, h, t_in, lines, size=80, header='', footer='', hi=(), at=2, rows=9, rot=0)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, lines, size=80, header="", footer="", hi=(), at=2, rows=9, rot=0.0,
                 lead=1.62, hsize=66, t_out=None, z=None, sfx=True, hi_dur=0.4, font="book"):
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
            if r in typed:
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
    """Two dressmaker's pins (glass heads, steel shafts) holding a print or a page onto the bolt: at the top edge,
    x ± w * 0.36. Pins(x, y_top, w, t_in, rgb=ACCENT)"""
    z = 34

    def __init__(self, x, y_top, w, t_in, t_out=None, z=None, rot=0.0, rgb=ACCENT):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.rot, self.rgb = x, y_top, w, rot, rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - 300, self.w * 2, 600)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        for k_, dx in enumerate((-self.w * 0.40, self.w * 0.40)):
            ang = -38 if k_ == 0 else 36
            c.save(); c.translate(dx, -10); c.rotate(ang)
            c.drawLine(10, 14, 10, 150, paint((0, 0, 0), 0.35 * a, stroke=10, blur=5))
            c.drawLine(0, 0, 0, 135, paint((196, 200, 206), a, stroke=8))
            c.drawCircle(14, 18, 44, paint((0, 0, 0), 0.4 * a, blur=10))
            c.drawCircle(0, 0, 42, _vgrad(-40, -40, 40, 40, [_shade(self.rgb, 1.3), _shade(self.rgb, 0.8)], None, a))
            c.drawCircle(-13, -14, 13, paint((255, 255, 255), 0.6 * a))
            c.restore()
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
            out.append((self.num, self.h * 0.62, "display", (self.x - self.w / 2 + self.h * 0.62, self.y + self.h * 0.20)))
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
            draw_text(c, res, self.num, -self.w / 2 + self.h * 0.62, self.h * 0.20, self.h * 0.62, "display",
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


class Chit(Item):
    """A paper chit pinned to the bolt, one word (and an optional small sub) set on it. (x, y) = centre.
    Chit(x, y, w, h, t_in, text, sub='', size=None, lit_t=None, rot=0)"""
    z = 26

    def __init__(self, x, y, w, h, t_in, text, sub="", size=None, lit_t=None, rot=0.0, t_out=None, z=None, sfx=False,
                 move=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.w, self.h, self.text, self.sub, self.rot = x, y, w, h, text, sub, rot
        self.size = size or h * 0.34
        self.lit_t = lit_t
        self.move = move            # (t0, dur, dx, dy): the chit slides by (dx, dy)
        self.x, self.y = x, y

    def pos(self, t):
        if not self.move:
            return self.x0, self.y0
        t0, d, dx, dy = self.move
        u = ease_in_out(ramp(t, t0, d))
        return self.x0 + dx * u, self.y0 + dy * u

    def bounds(self, res):
        dx = abs(self.move[2]) if self.move else 0
        dy = abs(self.move[3]) if self.move else 0
        return skia.Rect.MakeXYWH(self.x0 - self.w - dx, self.y0 - self.h - dy, 2 * (self.w + dx), 2 * (self.h + dy))

    def texts_for_check(self, res):
        out = [(self.text, self.size, "serif", (self.x0, self.y0 + (0 if self.sub else self.size * 0.35)))]
        if self.sub:
            out.append((self.sub, self.size * 0.5, "cond", (self.x0, self.y0 + self.size * 0.95)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y = self.pos(t)
        v = 1.0 if self.lit_t is None else ramp(t, self.lit_t, 0.3)
        c.save(); c.translate(x, y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(16, 24), paint((0, 0, 0), 0.35 * a, blur=16))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 700.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((150, 140, 120), 0.5 * a, stroke=4))
        if self.lit_t is not None and v > 0:
            c.drawRect(R.makeInset(-10, -10), paint(ACCENT, 0.9 * a * v, stroke=16))
        rgb = INK
        if self.sub:
            draw_text(c, res, self.text, 0, -self.size * 0.05, self.size, "serif", rgb, a, 0.02, "center")
            draw_text(c, res, self.sub, 0, self.size * 0.95, self.size * 0.5, "cond", MUTE, a, 0.06, "center")
        else:
            draw_text(c, res, self.text, 0, self.size * 0.35, self.size, "serif", rgb, a, 0.02, "center")
        c.drawCircle(0, -self.h / 2 + 40, 20, paint(ACCENT, a))
        c.restore()


class Swatch(Item):
    """One cut swatch (pinked edges) as a hero of the unit: centre (x, y), s across, drops in at t_in.
    Swatch(x, y, s, t_in, rgb=ACCENT)"""
    z = 24

    def __init__(self, x, y, s, t_in, rgb=ACCENT, rot=-4.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.rgb, self.rot = x, y, s, rgb, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s, self.y - self.s, 2 * self.s, 2 * self.s)

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.35)
        a = self.fade(t) * min(1.0, u * 2)
        if a <= 0:
            return
        k = 1.0 + 0.25 * (1 - ease_out_cubic(u))
        draw_swatch(c, self.x, self.y, self.s * k, self.rgb, a, self.rot)


# ====================================================================== the chalk map (1D)

# rough coasts of the Arabian Sea (lat, lon), schematic only
COAST_INDIA = [(24.7, 67.2), (23.6, 68.4), (23.0, 68.8), (22.4, 69.1), (22.2, 70.0), (22.6, 70.5), (21.7, 69.6),
               (21.0, 70.3), (20.7, 71.0), (20.8, 72.0), (21.6, 72.6), (22.3, 72.6), (21.2, 72.8), (20.0, 72.75),
               (19.0, 72.85), (18.0, 73.1), (16.9, 73.3), (15.5, 73.8), (14.4, 74.4), (12.9, 74.8), (11.2, 75.8),
               (9.9, 76.2), (8.3, 77.1)]
COAST_ARABIA = [(25.6, 57.1), (24.4, 56.6), (23.6, 58.4), (22.5, 59.8), (21.3, 59.3), (20.4, 58.8), (19.0, 57.8),
                (17.9, 56.3), (17.0, 54.6), (16.4, 52.6), (15.6, 52.2), (14.9, 50.2), (14.5, 49.1), (13.9, 48.0),
                (13.3, 46.7), (12.8, 45.0), (12.6, 43.5), (13.6, 43.2), (15.0, 42.7)]
COAST_PAK = [(25.6, 57.1), (25.4, 59.5), (25.2, 61.6), (25.3, 63.5), (25.4, 65.0), (24.9, 66.7), (24.7, 67.2)]
COAST_AFRICA = [(11.6, 43.2), (11.0, 44.5), (11.3, 46.0), (11.2, 48.5), (11.8, 51.2), (10.4, 51.3), (8.4, 50.1),
                (6.0, 49.0)]


class ChalkMap(Item):
    """A schematic map of the Arabian Sea chalked on the cloth: coasts (white chalk), places (dots + labels set by
    the chapter), routes (pink dashed chalk arcs drawing on at their times). proj: (lat, lon) -> world via the box.
    ChalkMap(x, y, w, h, t_in, lat=(7, 27), lon=(41, 79), routes=[((lat, lon), (lat, lon), t, bend)], dots=[...])"""
    z = 18

    def __init__(self, x, y, w, h, t_in, lat=(7.0, 27.0), lon=(41.0, 79.0), routes=(), dots=(), t_out=None, z=None,
                 sfx=False, rgb=(120, 110, 96)):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lat, self.lon = x, y, w, h, lat, lon
        self.routes, self.dots, self.rgb = list(routes), list(dots), rgb

    def p(self, lat, lon):
        u = (lon - self.lon[0]) / (self.lon[1] - self.lon[0])
        v = (self.lat[1] - lat) / (self.lat[1] - self.lat[0])
        return self.x - self.w / 2 + u * self.w, self.y - self.h / 2 + v * self.h

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 200, self.y - self.h / 2 - 200, self.w + 400, self.h + 400)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.5)
        if a <= 0:
            return
        chalk = paint(self.rgb, 0.85 * a, stroke=14)
        chalk.setStrokeCap(skia.Paint.kRound_Cap); chalk.setStrokeJoin(skia.Paint.kRound_Join)
        chalk.setPathEffect(skia.DiscretePathEffect.Make(18, 3.5, 7))
        for coast in (COAST_INDIA, COAST_ARABIA, COAST_PAK, COAST_AFRICA):
            p = skia.Path()
            x0, y0 = self.p(*coast[0]); p.moveTo(x0, y0)
            for q in coast[1:]:
                p.lineTo(*self.p(*q))
            c.drawPath(p, chalk)
        # a faint hatch on the land side of India's coast
        for (lat_, lon_, t_d, r_) in self.dots:
            if t >= t_d:
                x_, y_ = self.p(lat_, lon_)
                u = ease_out_back(ramp(t, t_d, 0.3))
                c.drawCircle(x_, y_, r_ * u, paint(ACCENT, a))
                c.drawCircle(x_, y_, r_ * u, paint((255, 255, 255), 0.5 * a, stroke=6))
        for (pa, pb, t_r, bend) in self.routes:
            u = ease_in_out(ramp(t, t_r, 1.0))
            if u <= 0:
                continue
            xa, ya = self.p(*pa); xb, yb = self.p(*pb)
            mx, my = (xa + xb) / 2, (ya + yb) / 2
            nx, ny = -(yb - ya), (xb - xa)
            d = math.hypot(nx, ny) or 1.0
            cx_, cy_ = mx + nx / d * bend, my + ny / d * bend
            path = skia.Path(); path.moveTo(xa, ya); path.quadTo(cx_, cy_, xb, yb)
            q = paint(ACCENT, a, stroke=16)
            q.setStrokeCap(skia.Paint.kRound_Cap)
            q.setPathEffect(skia.DashPathEffect.Make([60, 40], 0))
            c.drawPath(partial_path(path, u), q)
            if u > 0.97:
                th = math.atan2(yb - cy_, xb - cx_)
                h = 70
                ah = skia.Path()
                ah.moveTo(xb + math.cos(th) * 10, yb + math.sin(th) * 10)
                ah.lineTo(xb + math.cos(th + 2.6) * h, yb + math.sin(th + 2.6) * h)
                ah.lineTo(xb + math.cos(th - 2.6) * h, yb + math.sin(th - 2.6) * h); ah.close()
                c.drawPath(ah, paint(ACCENT, a))


# ====================================================================== marks (from L031, recoloured; chalk=True)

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


def wrap_words(res, text, size, width, font="book", track=0.0):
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


class ChainStrip(Item):
    """THE CHAIN: n small linked tickets in a row (x = the strip's centre, y = its centre line), each showing
    (top: year, middle: product, bottom: place). Before reveal[i] a ticket shows only '?'; from lit[i] it gets a rani-pink
    edge and dark type (between reveal and lit: pale type). Links between tickets: two interlocked rings.
    A link may carry a 4th element, a NOTE drawn as the ticket's last line (stage 2: the first ticket's year is
    "1957 OR 1958" with the note ACCOUNTS DIFFER). q_lit[i] (stage 2): from that time ticket i's '?' is inked rani pink
    and breathes (a link that is coming next, still unknown).
    ChainStrip(x, y, w, t_in, links=[(year, product, place[, note])], reveal=[t or None], lit=[t or None], h=360,
               gap=None, q_lit=None)   (stage 2 on: w=3560, h=480, gap=100 everywhere: facts.CHAIN_W / _H / _GAP)"""
    z = 28

    def __init__(self, x, y, w, t_in, links, reveal=None, lit=None, h=360, gap=None, t_out=None, z=None, sfx=True,
                 q_lit=None, dashed=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.links, self.h = x, y, w, list(links), h
        n = len(self.links)
        self.reveal = list(reveal) if reveal else [None] * n
        self.lit = list(lit) if lit else [None] * n
        self.q_lit = list(q_lit) if q_lit else [None] * n
        self.dashed = list(dashed) if dashed else [False] * n     # (stage 3) an unrevealed ticket drawn as a dashed slot
        self.gap = gap if gap is not None else w * 0.06
        self.tw = (w - self.gap * (n - 1)) / n

    def cx(self, i):
        return self.x - self.w / 2 + self.tw / 2 + i * (self.tw + self.gap)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 200, self.y - self.h, self.w + 400, self.h * 2)

    def cues(self):
        return [("pop", t, 0.4, {}) for t in self.lit if t is not None] if self.sfx else []

    def _rows(self, res, i):
        """[(text, size, dy, kind)] of ticket i: kind = year / prod / place / note"""
        lk = self.links[i]
        yr, prod, place = lk[0], lk[1], lk[2]
        note = lk[3] if len(lk) > 3 else None
        h = self.h
        if note:
            s1 = min(h * 0.24, kit.fit(res, prod, self.tw - 60, "cond", 0.04))
            return [(yr, h * 0.18, -h * 0.30, "year"), (prod, s1, -h * 0.05, "prod"), (place, h * 0.16, h * 0.15, "place"),
                    (note, min(h * 0.16, kit.fit(res, note, self.tw - 60, "cond", 0.06)), h * 0.35, "note")]
        s1 = min(h * 0.30, kit.fit(res, prod, self.tw - 60, "cond", 0.04))
        return [(yr, h * 0.20, -h * 0.22, "year"), (prod, s1, h * 0.08, "prod"), (place, h * 0.17, h * 0.33, "place")]

    def texts_for_check(self, res, t=None):
        out = []
        for i in range(len(self.links)):
            for (txt, sz, dy, kind) in self._rows(res, i):
                out.append((txt, sz, "cond", (self.cx(i), self.y + dy)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        n = len(self.links)
        for i in range(n - 1):                    # the links: two interlocked rings in the gap
            gx = self.cx(i) + self.tw / 2 + self.gap / 2
            on = self.lit[i + 1] is not None and t >= self.lit[i + 1]
            rgb = ACCENT if on else (150, 140, 124)
            r = min(self.gap * 0.42, self.h * 0.16)
            c.drawOval(skia.Rect.MakeXYWH(gx - r * 1.5, self.y - r * 0.8, r * 2.0, r * 1.6), paint(rgb, a, stroke=r * 0.32))
            c.drawOval(skia.Rect.MakeXYWH(gx - r * 0.5, self.y - r * 0.8, r * 2.0, r * 1.6), paint(rgb, a, stroke=r * 0.32))
        for i in range(n):
            cx = self.cx(i)
            rv = self.reveal[i]
            shown = rv is not None and t >= rv
            v = ramp(t, self.lit[i], 0.3) if self.lit[i] is not None else 0.0
            R = skia.Rect.MakeXYWH(cx - self.tw / 2, self.y - self.h / 2, self.tw, self.h)
            if self.dashed[i] and not shown:                       # (stage 3) an empty slot: no card, a dashed edge
                dp = paint((150, 138, 120), 0.9 * a, stroke=10)
                dp.setPathEffect(skia.DashPathEffect.Make([34, 22], 0))
                c.drawRoundRect(R.makeInset(6, 6), 30, 30, paint((0, 0, 0), 0.06 * a))
                c.drawRoundRect(R.makeInset(6, 6), 30, 30, dp)
                q = self.q_lit[i]
                qv = ramp(t, q, 0.3) if q is not None else 0.0
                k = 1.0 + (0.06 * math.sin(max(0.0, t - q) * 5.0) if qv > 0 else 0.0)
                if qv > 0:
                    dq = paint(ACCENT, 0.9 * a * qv, stroke=10)
                    dq.setPathEffect(skia.DashPathEffect.Make([34, 22], 0))
                    c.drawRoundRect(R.makeInset(6, 6), 30, 30, dq)
                draw_text(c, res, "?", cx, self.y + self.h * 0.16 * k, self.h * 0.5 * k, "display",
                          _mix((160, 150, 134), ACCENT_DEEP, qv), a, 0.0, "center")
                continue
            c.drawRect(R.makeOffset(10, 14), paint((0, 0, 0), 0.28 * a, blur=10))
            c.drawRect(R, paint(_mix((226, 218, 200), PAPER, max(v, 0.4 if shown else 0.0)), a))
            c.drawRect(R.makeInset(14, 14), paint(_mix((176, 164, 146), (92, 64, 50), v), 0.7 * a, stroke=4))
            if v > 0:
                c.drawRect(skia.Rect.MakeXYWH(R.left(), R.top(), self.tw, 26), paint(ACCENT, a * v))
            trgb = _mix((150, 140, 126), INK, v)
            if not shown:
                q = self.q_lit[i]
                qv = ramp(t, q, 0.3) if q is not None else 0.0
                k = 1.0 + (0.06 * math.sin(max(0.0, t - q) * 5.0) if qv > 0 else 0.0)
                if qv > 0:
                    c.drawRect(R.makeInset(14, 14), paint(ACCENT, 0.9 * a * qv, stroke=10))
                draw_text(c, res, "?", cx, self.y + self.h * 0.16 * k, self.h * 0.5 * k, "display",
                          _mix((160, 150, 134), ACCENT_DEEP, qv), a, 0.0, "center")
                continue
            for (txt, sz, dy, kind) in self._rows(res, i):
                if kind == "year":
                    rgb, tr = _mix((150, 140, 126), ACCENT_DEEP, v), 0.06
                elif kind == "prod":
                    rgb, tr = trgb, 0.04
                elif kind == "place":
                    rgb, tr = _mix((170, 160, 146), MUTE, v), 0.06
                else:
                    rgb, tr = _mix((170, 160, 146), ACCENT_DEEP, v), 0.06
                draw_text(c, res, txt, cx, self.y + dy, sz, "cond", rgb, a, tr, "center")


# ====================================================================== stage 2 (chapters II-III, 28 Dec 2026)

_CLOTHS = [(232, 224, 206), (214, 204, 182), (240, 236, 226), (198, 188, 166), (226, 214, 190), (208, 200, 186),
           (236, 228, 210), (190, 180, 160)]          # undyed cottons (the swatch field's family)


class BoltTicket(Item):
    """A printed BOLT TICKET (the paper ticket a mill ties to a bolt of cloth): a cream card with clipped top corners, a
    double printed rule, a punched eyelet with a brass ring and its cord, and printed rows. Plain type only (no logo).
    (x, y) = centre. rows = [(text, size, font, rgb, dy, lit_t)] (dy = baseline below the centre); laid out pale from
    t_in, each row printed in full ink at its lit_t. BoltTicket(x, y, w, h, t_in, rows, rot=0)"""
    z = 26

    def __init__(self, x, y, w, h, t_in, rows, rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rows, self.rot = x, y, w, h, list(rows), rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 1.3, self.w * 2, self.h * 2.6)

    def cues(self):
        return [("pop", r[5], 0.4, {}) for r in self.rows[:1] if r[5] is not None] if self.sfx else []

    def texts_for_check(self, res):
        return [(r[0], r[1], r[2], (self.x, self.y + r[4])) for r in self.rows]

    def _shape(self):
        w, h, k = self.w / 2, self.h / 2, self.w * 0.11
        p = skia.Path()
        p.moveTo(-w + k, -h); p.lineTo(w - k, -h); p.lineTo(w, -h + k); p.lineTo(w, h); p.lineTo(-w, h); p.lineTo(-w, -h + k)
        p.close()
        return p

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        p = self._shape()
        q = skia.Path(p); q.offset(20, 30); c.drawPath(q, paint((0, 0, 0), 0.4 * a, blur=20))
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        pp = skia.Paint(); pp.setAlphaf(a)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        _tile(c, paper_tex(), R, 800.0, pp, off=(R.left(), R.top()))
        c.restore()
        c.drawPath(p, paint((150, 140, 120), 0.5 * a, stroke=4))
        for ins, wd in ((44, 8), (66, 3)):                        # the printed double rule
            m = skia.Matrix.Scale((self.w - 2 * ins) / self.w, (self.h - 2 * ins) / self.h)
            r2 = skia.Path(p); r2.transform(m)
            c.drawPath(r2, paint((92, 64, 50), 0.75 * a, stroke=wd))
        ey = -self.h / 2 + 120                                    # the eyelet, its brass ring and the cord
        cord = skia.Path(); cord.moveTo(0, ey); cord.cubicTo(-60, ey - 260, 140, ey - 420, 60, ey - 620)
        c.drawPath(cord, paint((0, 0, 0), 0.3 * a, stroke=22, blur=8))
        c.drawPath(cord, paint((222, 210, 186), a, stroke=16))
        c.drawCircle(0, ey, 50, paint(BRASS_DK, a))
        c.drawCircle(0, ey, 44, _vgrad(-40, ey - 40, 40, ey + 40, [BRASS_HI, BRASS, BRASS_DK], None, a))
        c.drawCircle(0, ey, 22, paint((40, 30, 24), a))
        for (txt, size, font, rgb, dy, lit_t) in self.rows:
            v = 1.0 if lit_t is None else ramp(t, lit_t, 0.3)
            col = _mix((196, 186, 168), rgb, v)
            draw_text(c, res, txt, 0, dy, size, font, col, a, 0.05 if font == "cond" else 0.02, "center")
        c.restore()


class BrassClip(Item):
    """A brass bulldog clip holding a print or a page at its top edge (x = centre, y_top = the paper's top edge).
    BrassClip(x, y_top, t_in, s=1.0, rot=0)"""
    z = 36

    def __init__(self, x, y_top, t_in, s=1.0, rot=0.0, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.s, self.rot = x, y_top, s, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 400 * self.s, self.y - 400 * self.s, 800 * self.s, 700 * self.s)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(self.s, self.s)
        body = skia.Rect.MakeLTRB(-170, -70, 170, 120)
        c.drawRoundRect(body.makeOffset(18, 26), 26, 26, paint((0, 0, 0), 0.45 * a, blur=16))
        lever = skia.Path(); lever.moveTo(-120, -40); lever.cubicTo(-130, -190, -60, -250, 0, -250)
        lever.cubicTo(60, -250, 130, -190, 120, -40)
        c.drawPath(lever, paint((0, 0, 0), 0.3 * a, stroke=20, blur=6))
        c.drawPath(lever, paint((176, 180, 186), a, stroke=14))
        c.drawRoundRect(body, 26, 26, _vgrad(0, body.top(), 0, body.bottom(), [BRASS_HI, BRASS, BRASS_DK], None, a))
        c.drawLine(-160, 40, 160, 40, paint(BRASS_DK, 0.8 * a, stroke=6))
        c.drawRoundRect(skia.Rect.MakeLTRB(-150, -58, 150, -30), 12, 12, paint((255, 240, 200), 0.35 * a))
        c.restore()


class MoneyPlate(Item):
    """A plain engraved BRASS PLATE with a money sign and a question mark ("₹ ?": the money question, no figure). The
    '?' is inked rani pink at lit_t (a ring of pink round it). (x, y) = centre.
    MoneyPlate(x, y, w, h, t_in, lit_t, sign='₹', size=None)"""
    z = 26

    def __init__(self, x, y, w, h, t_in, lit_t, sign="₹", size=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.sign = x, y, w, h, lit_t, sign
        self.size = size or h * 0.62

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pop", self.lit_t, 0.45, {})] if self.sfx else []

    def _layout(self, res):
        ws = kit.text_width(res, self.sign, self.size, "display", 0.0)
        wq = kit.text_width(res, "?", self.size, "display", 0.0)
        gap = self.size * 0.30
        x0 = self.x - (ws + gap + wq) / 2
        return x0, x0 + ws + gap, ws, wq

    def texts_for_check(self, res):
        return [(self.sign + " ?", self.size, "display", (self.x, self.y + self.size * 0.28))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRoundRect(R.makeOffset(24, 34), 40, 40, paint((0, 0, 0), 0.45 * a, blur=24))
        c.drawRoundRect(R, 40, 40, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [BRASS_HI, BRASS, BRASS_DK], None, a))
        c.drawRoundRect(R.makeInset(34, 34), 24, 24, paint(BRASS_DK, 0.85 * a, stroke=8))
        c.drawRoundRect(R.makeInset(48, 48), 18, 18, paint(BRASS_HI, 0.5 * a, stroke=3))
        for (sx, sy) in ((R.left() + 70, R.top() + 70), (R.right() - 70, R.top() + 70), (R.left() + 70, R.bottom() - 70),
                         (R.right() - 70, R.bottom() - 70)):
            c.drawCircle(sx, sy, 18, paint(BRASS_DK, a)); c.drawLine(sx - 12, sy, sx + 12, sy, paint(BRASS_HI, 0.7 * a, stroke=4))
        xs, xq, ws, wq = self._layout(res)
        yb = self.y + self.size * 0.28
        eng = (70, 46, 16)
        draw_text(c, res, self.sign, xs + 5, yb + 6, self.size, "display", BRASS_HI, 0.6 * a, 0.0, "left")
        draw_text(c, res, self.sign, xs, yb, self.size, "display", eng, a, 0.0, "left")
        v = ramp(t, self.lit_t, 0.3)
        draw_text(c, res, "?", xq + 5, yb + 6, self.size, "display", BRASS_HI, 0.6 * a * (1 - v), 0.0, "left")
        draw_text(c, res, "?", xq, yb, self.size, "display", _mix(eng, ACCENT_DEEP, v), a, 0.0, "left")


class Clipping(SpeechPage):
    """A news CLIPPING (a RECREATION quoting only the outlet's published words, its own spelling kept): newsprint with torn
    top and bottom edges, the outlet and date as a plain-type header (no masthead, no logo), grey rows for the rest, the
    real sentence set in lines and highlighted at given times. Same arguments as SpeechPage."""

    def _torn(self, R):
        p = skia.Path()
        n = max(8, int(R.width() / 46))
        p.moveTo(R.left(), R.top() + 10)
        for k in range(1, n + 1):
            p.lineTo(R.left() + R.width() * k / n, R.top() + 4 + 26 * _hash(k * 3.1 + self.w))
        for k in range(n, -1, -1):
            p.lineTo(R.left() + R.width() * k / n, R.bottom() - 4 - 26 * _hash(k * 5.7 + self.h))
        p.close()
        return p

    def _paper(self, c, R, a):
        p = self._torn(R)
        q = skia.Path(p); q.offset(22, 34); c.drawPath(q, paint((0, 0, 0), 0.35 * a, blur=26))
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 700.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((206, 198, 176), 0.42 * a))           # newsprint: greyer, warmer than the speech pages
        c.restore()
        c.drawPath(p, paint((150, 140, 120), 0.4 * a, stroke=3))


class FoldSlip(Item):
    """A plain paper SLIP folded in half that UNFOLDS (an ILLUSTRATION: no invented certificate): the left half shows face
    A (a word) from t_in, edged rani pink at lit_a; at open_t the right half swings open about the fold and shows face B
    (a word in rani pink over a row of small swatches). (x, y) = centre of the OPEN slip.
    FoldSlip(x, y, w, h, t_in, a_text, b_text, open_t, lit_a=None, size=None, swatches=3)"""
    z = 26

    def __init__(self, x, y, w, h, t_in, a_text, b_text, open_t, lit_a=None, size=None, swatches=3, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.a_text, self.b_text = x, y, w, h, a_text, b_text
        self.open_t, self.lit_a, self.size, self.nsw = open_t, lit_a, size or h * 0.26, swatches

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("slide", self.open_t, 0.4, {})] if self.sfx else []

    def texts_for_check(self, res):
        return [(self.a_text, self.size, "serif", (self.x - self.w / 4, self.y + self.size * 0.35)),
                (self.b_text, self.size, "serif", (self.x + self.w / 4, self.y - self.h * 0.06))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        hw, hh = self.w / 2, self.h / 2
        u = ease_in_out(ramp(t, self.open_t, 0.7))
        L = skia.Rect.MakeLTRB(self.x - hw, self.y - hh, self.x, self.y + hh)
        c.drawRect(skia.Rect.MakeLTRB(L.left(), L.top(), self.x + hw * u, L.bottom()).makeOffset(16, 24),
                   paint((0, 0, 0), 0.35 * a, blur=16))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), L, 700.0, pp, off=(L.left(), L.top()))
        c.drawRect(L, paint((150, 140, 120), 0.5 * a, stroke=4))
        if self.lit_a is not None:
            v = ramp(t, self.lit_a, 0.3)
            if v > 0:
                c.drawRect(L.makeInset(-10, -10), paint(ACCENT, 0.9 * a * v, stroke=14))
        draw_text(c, res, self.a_text, self.x - hw / 2, self.y + self.size * 0.35, self.size, "serif", INK, a, 0.02, "center")
        if u <= 0.001:
            return
        Rr = skia.Rect.MakeLTRB(self.x, self.y - hh, self.x + hw * u, self.y + hh)
        _tile(c, paper_tex(), Rr, 700.0, pp, off=(self.x, L.top()))
        c.drawRect(Rr, paint((0, 0, 0), 0.25 * a * (1 - u)))     # the inside half, shaded as it swings open
        c.drawRect(Rr, paint((150, 140, 120), 0.5 * a, stroke=4))
        c.drawLine(self.x, self.y - hh + 10, self.x, self.y + hh - 10, paint((150, 140, 120), 0.8 * a, stroke=4))
        c.save(); c.clipRect(Rr); c.translate(self.x, self.y); c.scale(max(u, 0.01), 1.0)
        bx = hw / 2
        draw_text(c, res, self.b_text, bx, -self.h * 0.06, self.size, "serif", ACCENT_DEEP, a * u, 0.02, "center")
        s = min(self.h * 0.20, hw / (self.nsw * 1.6))
        for k in range(self.nsw):
            draw_swatch(c, bx + (k - (self.nsw - 1) / 2) * s * 1.35, self.h * 0.24, s, _CLOTHS[k % len(_CLOTHS)], a * u, -3 + 3 * k)
        c.restore()


class SwatchPile(Item):
    """A pile of n swatches (n may be fractional: the last one is cut to its fraction, straight edge) laid in a grid of
    `cols`, size s at pitch p (every pile on one scale shares s and p; the unit is stated beside it). From t_in every
    place is laid out pale; the swatches take their colour one by one from t0 to t1 (row by row from the top-left).
    (x, y) = centre of the top-left swatch. SwatchPile(x, y, n, cols, s, p, t_in, t0, t1, rgb=None, seed=0)"""
    z = 24

    def __init__(self, x, y, n, cols, s, p, t_in, t0, t1, rgb=None, seed=0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cols, self.s, self.p = x, y, n, cols, s, p
        self.t0, self.t1, self.rgb, self.seed = t0, t1, rgb, seed
        self.cells = int(math.ceil(n))

    def rows(self):
        return int(math.ceil(self.cells / self.cols))

    def xy(self, k):
        return self.x + (k % self.cols) * self.p, self.y + (k // self.cols) * self.p

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.p, self.y - self.p, self.x + self.cols * self.p,
                                  self.y + self.rows() * self.p)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        lit = self.cells * ramp(t, self.t0, max(0.01, self.t1 - self.t0)) if t >= self.t0 else 0.0
        for k in range(self.cells):
            x, y = self.xy(k)
            frac = min(1.0, self.n - k)
            rot = -4 + 8 * _hash(k * 1.7 + self.seed)
            rgb = self.rgb or _CLOTHS[int(_hash(k * 2.3 + self.seed) * len(_CLOTHS)) % len(_CLOTHS)]
            v = clamp(lit - k)
            if frac < 1.0:
                c.save(); c.clipRect(skia.Rect.MakeLTRB(x - self.s, y - self.s, x - self.s / 2 + self.s * frac, y + self.s))
            draw_swatch(c, x, y, self.s, GHOST, a * 0.22 * (1 - v), rot)
            if v > 0:
                k_ = 1.0 + 0.3 * (1 - ease_out_cubic(v))
                draw_swatch(c, x, y, self.s * k_, rgb, a * min(1.0, v * 2), rot)
            if frac < 1.0:
                c.restore()


class PaperCrowd(Item):
    """A field of small CUT-PAPER FIGURES (head and shoulders, in cream, kraft and grey papers) lying inside a chalked oval
    ground: an ILLUSTRATION of a big crowd, NUMBERLESS. The ground is laid out from t_in; the figures appear from the back
    row to the front between t0 and t1. (x, y) = centre of the ground.
    PaperCrowd(x, y, rx, ry, t_in, t0, t1, s=64, seed=3, power=1.0, pre=0.0)  (power < 1: few at first, most near t1;
    pre = the share of figures scattered over the ground between t_in and t0, so it never arrives empty)"""
    z = 24
    PAPERS = [(236, 228, 210), (206, 178, 136), (190, 184, 172), (226, 210, 180), (172, 150, 118), (244, 240, 230)]

    def __init__(self, x, y, rx, ry, t_in, t0, t1, s=64, seed=3, power=1.0, pre=0.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.rx, self.ry, self.t0, self.t1, self.s = x, y, rx, ry, t0, t1, s
        pts = []
        dy, dx = s * 0.95, s * 0.98
        j = 0
        yy = -ry + s * 0.8
        while yy < ry - s * 0.3:
            half = rx * math.sqrt(max(0.0, 1 - (yy / ry) ** 2)) - s * 0.6
            xx = -half + (dx / 2 if j % 2 else 0)
            while xx <= half:
                h1, h2 = _hash(len(pts) * 1.31 + seed), _hash(len(pts) * 2.77 + seed)
                pts.append((xx + (h1 - 0.5) * s * 0.35, yy + (h2 - 0.5) * s * 0.3, int(_hash(len(pts) * 3.9 + seed) * 6) % 6,
                            0.85 + 0.3 * _hash(len(pts) * 4.3 + seed)))
                xx += dx
            yy += dy
            j += 1
        pts.sort(key=lambda q: q[1])
        n = len(pts)
        early = [_hash(k * 9.7 + seed) < pre for k in range(n)]
        n_late = max(1, sum(1 for e in early if not e) - 1)
        self.figs, j = [], 0
        for k, (px, py, col, sc) in enumerate(pts):
            if early[k]:
                ta = t_in + 0.3 + (t0 - t_in - 0.3) * _hash(k * 5.3 + seed)
            else:
                ta = t0 + (t1 - t0) * (j / n_late) ** power * (0.85 + 0.15 * _hash(k * 7.1 + seed))
                j += 1
            self.figs.append((px, py, col, sc, ta))

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.rx - 200, self.y - self.ry - 200, 2 * self.rx + 400, 2 * self.ry + 400)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        g = skia.Rect.MakeXYWH(self.x - self.rx, self.y - self.ry, 2 * self.rx, 2 * self.ry)
        c.drawOval(g, paint((210, 214, 210), 0.35 * a))
        op = paint((120, 116, 104), 0.75 * a, stroke=12)
        op.setPathEffect(skia.DiscretePathEffect.Make(16, 2.6, 11))
        c.drawOval(g, op)
        s = self.s
        for (px, py, col, sc, ta) in self.figs:
            u = ramp(t, ta, 0.18)
            if u <= 0:
                continue
            k = sc * (0.6 + 0.4 * ease_out_cubic(u))
            c.save(); c.translate(self.x + px, self.y + py); c.scale(k, k)
            body = skia.Path()
            body.moveTo(-s * 0.42, s * 0.42); body.cubicTo(-s * 0.42, s * 0.02, -s * 0.30, -s * 0.06, 0, -s * 0.06)
            body.cubicTo(s * 0.30, -s * 0.06, s * 0.42, s * 0.02, s * 0.42, s * 0.42); body.close()
            sh = skia.Path(body); sh.offset(s * 0.06, s * 0.08)
            c.drawPath(sh, paint((0, 0, 0), 0.30 * a * u, blur=s * 0.05))
            c.drawCircle(s * 0.06, -s * 0.26, s * 0.19, paint((0, 0, 0), 0.30 * a * u, blur=s * 0.05))
            rgb = self.PAPERS[col]
            c.drawPath(body, paint(rgb, a * u))
            c.drawCircle(0, -s * 0.33, s * 0.19, paint(_shade(rgb, 1.04), a * u))
            c.drawPath(body, paint(_shade(rgb, 0.75), 0.5 * a * u, stroke=2.5))
            c.restore()


class TapeMeasure(Item):
    """A tailor's cloth TAPE MEASURE lying on the bolt along a gentle curve (a prop: its tiny numbers are decoration, not
    to be read), unrolled from its start between t_in and t_in + dur. TapeMeasure(pts, t_in, width=90, dur=0.8)"""
    z = 22

    def __init__(self, pts, t_in, width=90, dur=0.8, t_out=None, z=None, rgb=(226, 208, 150)):
        super().__init__(t_in, t_out, z, False)
        self.pts, self.wd, self.dur, self.rgb = list(pts), width, dur, rgb
        p = skia.Path(); p.moveTo(*self.pts[0])
        for k in range(1, len(self.pts) - 1, 2):
            p.quadTo(*self.pts[k], *self.pts[k + 1])
        self.path = p

    def bounds(self, res):
        xs, ys = [q[0] for q in self.pts], [q[1] for q in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        if a <= 0 or u <= 0:
            return
        pp = partial_path(self.path, u)
        c.drawPath(pp, paint((0, 0, 0), 0.35 * a, stroke=self.wd, blur=10))
        c.drawPath(pp, paint(self.rgb, a, stroke=self.wd))
        pm = skia.PathMeasure(pp, False)
        L = pm.getLength()
        d, k = 20.0, 0
        while d < L - 10:
            r = pm.getPosTan(d)
            if r:
                (px, py), (tx, ty) = (r[0].x(), r[0].y()), (r[1].x(), r[1].y())
                nx, ny = -ty, tx
                ln = self.wd * (0.42 if k % 10 == 0 else 0.26 if k % 5 == 0 else 0.16)
                x0, y0 = px - nx * self.wd / 2, py - ny * self.wd / 2
                c.drawLine(x0, y0, x0 + nx * ln, y0 + ny * ln, paint((70, 60, 40), 0.8 * a, stroke=3))
                if k % 10 == 0 and k > 0:
                    draw_text(c, res, str(k // 10), px + nx * self.wd * 0.12, py + ny * self.wd * 0.12 + 10, self.wd * 0.34,
                              "cond", (70, 60, 40), 0.8 * a, 0.0, "center")
            d += 14.0
            k += 1


# ====================================================================== stage 3 (chapters IV-V, 28 Dec 2026)

def draw_figure(c, x, y, s, rgb, a=1.0, shadow=True):
    """one small CUT-PAPER FIGURE (head and shoulders, PaperCrowd's drawing): (x, y) = the figure's centre, s its size"""
    if a <= 0:
        return
    c.save(); c.translate(x, y)
    body = skia.Path()
    body.moveTo(-s * 0.42, s * 0.42); body.cubicTo(-s * 0.42, s * 0.02, -s * 0.30, -s * 0.06, 0, -s * 0.06)
    body.cubicTo(s * 0.30, -s * 0.06, s * 0.42, s * 0.02, s * 0.42, s * 0.42); body.close()
    if shadow:
        sh = skia.Path(body); sh.offset(s * 0.06, s * 0.08)
        c.drawPath(sh, paint((0, 0, 0), 0.30 * a, blur=s * 0.05))
        c.drawCircle(s * 0.06, -s * 0.26, s * 0.19, paint((0, 0, 0), 0.30 * a, blur=s * 0.05))
    c.drawPath(body, paint(rgb, a))
    c.drawCircle(0, -s * 0.33, s * 0.19, paint(_shade(rgb, 1.04), a))
    c.drawPath(body, paint(_shade(rgb, 0.75), 0.5 * a, stroke=max(1.5, s * 0.035)))
    c.restore()


class FilamentSpool(Item):
    """A spool of glossy POLYESTER FILAMENT lying on its side on the bolt (seen from above, axis along x): two end
    flanges, the cross-wound body with a specular band, and one strand running off it in a gentle curve that draws on
    from strand_t (to `strand_to`, a world point). (x, y) = centre of the body; s = scale (body 900 x 440 at s=1).
    FilamentSpool(x, y, s, t_in, strand_t=None, strand_to=None, lit_t=None)  (lit_t: a rani-pink tag ring round it)"""
    z = 24

    def __init__(self, x, y, s, t_in, strand_t=None, strand_to=None, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.s, self.strand_t, self.strand_to = x, y, s, strand_t, strand_to

    def bounds(self, res):
        R = skia.Rect.MakeXYWH(self.x - 700 * self.s, self.y - 420 * self.s, 1400 * self.s, 840 * self.s)
        if self.strand_to:
            R.join(skia.Rect.MakeXYWH(self.strand_to[0] - 100, self.strand_to[1] - 100, 200, 200))
        return R

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        s = self.s
        bw, bh, fw, fh = 900 * s, 440 * s, 70 * s, 600 * s
        x0, y0 = self.x - bw / 2, self.y - bh / 2
        # the strand (under the spool): from the body's lower right, a gentle S along the bolt
        if self.strand_to and self.strand_t is not None:
            u = ease_in_out(ramp(t, self.strand_t, 0.9))
            if u > 0:
                p = skia.Path()
                sx, sy = self.x + bw * 0.18, self.y + bh * 0.48
                tx, ty = self.strand_to
                p.moveTo(sx, sy)
                p.cubicTo(sx + (tx - sx) * 0.15 + 120 * s, sy + (ty - sy) * 0.55 + 120 * s, tx - (tx - sx) * 0.3,
                          ty - (ty - sy) * 0.45, tx, ty)
                pp = partial_path(p, u)
                c.drawPath(pp, paint((0, 0, 0), 0.30 * a, stroke=14 * s, blur=5))
                c.drawPath(pp, paint((120, 126, 140), a, stroke=11 * s))
                c.drawPath(pp, paint((255, 255, 255), 0.9 * a, stroke=4 * s))
        body = skia.Rect.MakeXYWH(x0, y0, bw, bh)
        c.drawRect(body.makeOffset(26 * s, 34 * s), paint((0, 0, 0), 0.40 * a, blur=22 * s))
        c.save(); c.clipRect(body, skia.ClipOp.kIntersect, True)
        c.drawRect(body, _vgrad(0, y0, 0, y0 + bh, [(96, 102, 118), (200, 204, 216), (255, 255, 255), (214, 218, 230),
                                                     (120, 126, 142)], [0, 0.22, 0.36, 0.66, 1.0], a))
        k = 0                                                       # the winding: fine circumferential filaments
        xx = x0
        while xx < x0 + bw:
            c.drawLine(xx, y0, xx, y0 + bh, paint((110, 116, 132), 0.40 * a, stroke=2.4 * s))
            xx += (6 + 3 * _hash(k * 1.3)) * s
            k += 1
        for j in range(-6, 16):                                     # the cross-wind (a faint diamond pattern)
            xa = x0 + j * 70 * s
            c.drawLine(xa, y0, xa + bh * 0.55, y0 + bh, paint((255, 255, 255), 0.35 * a, stroke=3 * s))
            c.drawLine(xa + bh * 0.55, y0, xa, y0 + bh, paint((100, 106, 122), 0.22 * a, stroke=3 * s))
        c.drawRect(skia.Rect.MakeXYWH(x0, y0 + bh * 0.28, bw, bh * 0.10), paint((255, 255, 255), 0.75 * a, blur=10 * s))
        c.restore()
        c.drawRect(body, paint((60, 64, 76), 0.6 * a, stroke=4 * s))
        for fx in (x0 - fw, x0 + bw):                               # the two end flanges (dark plastic, seen edge-on)
            F_ = skia.Rect.MakeXYWH(fx, self.y - fh / 2, fw, fh)
            c.drawRoundRect(F_.makeOffset(18 * s, 26 * s), 18 * s, 18 * s, paint((0, 0, 0), 0.45 * a, blur=14 * s))
            c.drawRoundRect(F_, 18 * s, 18 * s, _vgrad(fx, 0, fx + fw, 0, [(40, 44, 54), (110, 116, 130), (34, 38, 46)],
                                                         None, a))


class SteelPlate(Item):
    """A riveted STEEL NAMEPLATE (darker brushed steel, bevelled edge, four screws) with STAMPED rows: each row is
    pressed into the plate at its lit_t (engraved: dark type with a light lower edge, a brief bright flash); before
    that it shows `pre` (e.g. '????') faintly engraved, or nothing. (x, y) = centre.
    rows = [(text, size, font, dx, dy, lit_t, align, pre)]  (dx, dy: the text's anchor from the centre; dy = baseline)
    SteelPlate(x, y, w, h, t_in, rows, rot=0)"""
    z = 24

    def __init__(self, x, y, w, h, t_in, rows, rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rows, self.rot = x, y, w, h, list(rows), rot

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - m, self.y - m, 2 * m, 2 * m)

    def cues(self):
        return [("stamp", r[5], 0.3, {}) for r in self.rows if r[5] is not None and r[7] is not None] if self.sfx else []

    def texts_for_check(self, res):
        out = []
        for (txt, size, font, dx, dy, lit_t, align, pre) in self.rows:
            w = kit.text_width(res, txt, size, font, 0.04)
            cx = self.x + dx + (w / 2 if align == "left" else -w / 2 if align == "right" else 0)
            out.append((txt, size, font, (cx, self.y + dy)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRoundRect(R.makeOffset(26, 36), 26, 26, paint((0, 0, 0), 0.45 * a, blur=26))
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, 26, 26), skia.ClipOp.kIntersect, True)
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, steel_tex(), R, 700.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((60, 66, 74), 0.30 * a))                 # darker than the bolt's steel
        c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [color_t((255, 255, 255), 0.10), color_t((0, 0, 0), 0.0),
                                                                       color_t((0, 0, 0), 0.14)], [0, 0.5, 1], a))
        c.restore()
        c.drawRoundRect(R, 26, 26, paint((236, 240, 244), 0.55 * a, stroke=8))
        c.drawRoundRect(R.makeInset(18, 18), 18, 18, paint((40, 44, 50), 0.55 * a, stroke=5))
        for (sx, sy) in ((R.left() + 70, R.top() + 70), (R.right() - 70, R.top() + 70), (R.left() + 70, R.bottom() - 70),
                         (R.right() - 70, R.bottom() - 70)):
            c.drawCircle(sx + 4, sy + 6, 26, paint((0, 0, 0), 0.4 * a, blur=4))
            c.drawCircle(sx, sy, 24, _vgrad(sx - 24, sy - 24, sx + 24, sy + 24, [(230, 234, 238), (120, 126, 134)], None, a))
            c.drawLine(sx - 15, sy - 6, sx + 15, sy + 6, paint((70, 76, 84), 0.9 * a, stroke=5))
        for (txt, size, font, dx, dy, lit_t, align, pre) in self.rows:
            v = 1.0 if lit_t is None else (1.0 if t >= lit_t else 0.0)
            tr = 0.04 if font == "cond" else 0.0
            if v <= 0:
                if pre:
                    draw_text(c, res, pre, dx, dy, size, font, (88, 94, 102), 0.45 * a, tr, align)
                continue
            fl = (1 - ramp(t, lit_t, 0.35)) if lit_t is not None else 0.0
            draw_text(c, res, txt, dx + 3, dy + 4, size, font, (226, 230, 236), 0.55 * a, tr, align)   # the stamped edge
            draw_text(c, res, txt, dx, dy, size, font, _mix((28, 30, 36), (255, 255, 255), 0.5 * fl), a, tr, align)
        c.restore()


class GaugeDial(Item):
    """A round PRESSURE GAUGE fitted to the pipe (seen from above): chrome bezel, a white face with UNNUMBERED ticks on a
    270-degree arc, a dark needle that rests at zero and swings at t_swing to `frac` of the arc (a picture: the figure is
    set by the chapter, landing at once), a rani-pink mark at that point. (x, y) = centre; r = the bezel's radius.
    GaugeDial(x, y, r, t_in, t_swing, frac=0.8)"""
    z = 24

    def __init__(self, x, y, r, t_in, t_swing, frac=0.8, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.t_swing, self.frac = x, y, r, t_swing, frac

    def bounds(self, res):
        R = self.r * 1.3
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R + self.r * 0.6)

    def cues(self):
        return [("tick", self.t_swing, 0.3, {})] if self.sfx else []

    def _ang(self, u):
        return math.radians(135 + 270 * u)                          # 0 at the lower left, 1 at the lower right

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        st = skia.Rect.MakeXYWH(x - r * 0.18, y + r * 0.85, r * 0.36, r * 0.55)   # the stem into the pipe
        c.drawRect(st.makeOffset(16, 22), paint((0, 0, 0), 0.35 * a, blur=10))
        c.drawRect(st, _vgrad(st.left(), 0, st.right(), 0, [(120, 104, 60), (214, 186, 110), (118, 98, 54)], None, a))
        c.drawCircle(x + 22, y + 30, r * 1.02, paint((0, 0, 0), 0.45 * a, blur=22))
        c.drawCircle(x, y, r, _vgrad(x - r, y - r, x + r, y + r, [(246, 248, 250), (150, 156, 164), (228, 232, 236),
                                                                  (110, 116, 124)], [0, 0.35, 0.65, 1], a))
        c.drawCircle(x, y, r * 0.88, paint((250, 248, 242), a))
        c.drawCircle(x, y, r * 0.88, paint((60, 64, 70), 0.5 * a, stroke=4))
        for k in range(41):
            u = k / 40
            th = self._ang(u)
            major = k % 5 == 0
            r0, r1 = r * (0.66 if major else 0.72), r * 0.80
            c.drawLine(x + math.cos(th) * r0, y + math.sin(th) * r0, x + math.cos(th) * r1, y + math.sin(th) * r1,
                       paint((60, 54, 50), 0.85 * a, stroke=(9 if major else 4)))
        arc = skia.Path(); arc.addArc(skia.Rect.MakeXYWH(x - r * 0.80, y - r * 0.80, r * 1.6, r * 1.6), 135, 270)
        c.drawPath(arc, paint((60, 54, 50), 0.6 * a, stroke=4))
        u = clamp(ease_out_back(ramp(t, self.t_swing, 0.9), 1.1)) * self.frac if t >= self.t_swing else 0.0
        if t >= self.t_swing + 0.5:
            th = self._ang(self.frac)
            v = ramp(t, self.t_swing + 0.5, 0.3)
            c.drawCircle(x + math.cos(th) * r * 0.73, y + math.sin(th) * r * 0.73, r * 0.06, paint(ACCENT, a * v))
        th = self._ang(u)
        nx, ny = x + math.cos(th) * r * 0.70, y + math.sin(th) * r * 0.70
        bx, by = x - math.cos(th) * r * 0.14, y - math.sin(th) * r * 0.14
        c.drawLine(bx + 8, by + 12, nx + 8, ny + 12, paint((0, 0, 0), 0.3 * a, stroke=r * 0.05, blur=6))
        c.drawLine(bx, by, nx, ny, paint((30, 28, 30), a, stroke=r * 0.045))
        c.drawCircle(x, y, r * 0.09, _vgrad(x - r * 0.09, y - r * 0.09, x + r * 0.09, y + r * 0.09,
                                            [(200, 204, 210), (60, 64, 70)], None, a))
        g = skia.Path(); g.addArc(skia.Rect.MakeXYWH(x - r * 0.86, y - r * 0.86, r * 1.72, r * 1.72), 200, 70)
        c.drawPath(g, paint((255, 255, 255), 0.5 * a, stroke=r * 0.05))   # the glass's reflection


class CrudeDrop(Item):
    """The open question answered: a drop of CRUDE OIL falls into the slot at t_in and spreads into a glossy dark square
    the size of the slot (a 'swatch' of crude: black-brown, a specular streak), with a soft ripple. (x, y) = centre,
    s = the square's side. CrudeDrop(x, y, s, t_in)"""
    z = 46

    def __init__(self, x, y, s, t_in, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s = x, y, s

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s * 1.5, self.y - self.s * 2.5, self.s * 3, self.s * 4)

    def cues(self):
        return [("pop", self.t_in + 0.22, 0.5, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t_in:
            return
        x, y, s = self.x, self.y, self.s
        fall = ramp(t, self.t_in, 0.22)
        if fall < 1:                                                 # the drop falling in
            yy = y - s * 1.2 * (1 - ease_in_out(fall) ** 1.6)
            d = s * 0.22
            p = skia.Path(); p.moveTo(x, yy - d * 1.6)
            p.cubicTo(x + d * 0.9, yy - d * 0.4, x + d, yy + d, x, yy + d); p.cubicTo(x - d, yy + d, x - d * 0.9, yy - d * 0.4, x, yy - d * 1.6)
            c.drawPath(p, paint((22, 16, 12), a))
            c.drawCircle(x - d * 0.3, yy, d * 0.2, paint((255, 255, 255), 0.6 * a))
            return
        u = ease_out_cubic(ramp(t, self.t_in + 0.22, 0.45))          # spreads into a SWATCH of crude (pinked edges)
        h = s / 2 * (0.25 + 0.75 * u)
        pk = u * u                                                   # the pinking appears as the pool settles
        n = 9
        pts = []
        for side in range(4):
            for k in range(n):
                w_ = (k + 0.5) / n
                o = h * (1.0 if k % 2 == 0 else 1.0 - 0.08 * pk)
                c_ = -h + 2 * h * w_
                pts.append({0: (c_, -o), 1: (o, c_), 2: (-c_, o), 3: (-o, -c_)}[side])
        rnd = 1.0 - pk                                               # a round pool first, a square swatch last
        path = skia.Path()
        for j, (px, py) in enumerate(pts):
            ang = math.atan2(py, px)
            rr = h * 1.05
            qx, qy = x + px * pk + math.cos(ang) * rr * rnd, y + py * pk + math.sin(ang) * rr * rnd
            path.moveTo(qx, qy) if j == 0 else path.lineTo(qx, qy)
        path.close()
        sh = skia.Path(path); sh.offset(s * 0.04, s * 0.06)
        c.drawPath(sh, paint((0, 0, 0), 0.35 * a, blur=s * 0.05))
        c.drawPath(path, _vgrad(x - h, y - h, x + h, y + h, [(62, 46, 32), (18, 13, 10), (6, 5, 5)], [0, 0.5, 1], a))
        c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
        hl = skia.Path(); hl.addOval(skia.Rect.MakeXYWH(x - h * 0.78, y - h * 0.82, h * 1.05, h * 0.34))
        c.drawPath(hl, paint((255, 250, 240), 0.32 * a, blur=s * 0.03))
        c.drawCircle(x + h * 0.42, y + h * 0.38, h * 0.12, paint((255, 250, 240), 0.20 * a, blur=s * 0.02))
        for k in range(3):                                           # a faint oily sheen (no colour beyond warm greys)
            c.drawArc(skia.Rect.MakeXYWH(x - h * (0.9 - 0.2 * k), y - h * (0.3 - 0.15 * k), h * (1.6 - 0.3 * k),
                                         h * (1.2 - 0.2 * k)), 200, 70, False,
                      paint((200, 190, 170), 0.10 * a, stroke=s * 0.012))
        c.restore()
        rp = ramp(t, self.t_in + 0.22, 0.8)                          # a ripple as it lands
        if 0 < rp < 1:
            c.drawCircle(x, y, s * (0.3 + 0.6 * rp), paint((40, 30, 24), 0.4 * (1 - rp) * a, stroke=s * 0.03))


class FigureRung(Item):
    """One rung of the SHAREHOLDER LADDER: n small cut-paper figures (ONE FIGURE = a stated number of shareholders; n may
    be fractional: the last figure is cut to its fraction, straight edge) in `rows` rows, filled COLUMN by column so the
    rung's length is the count. Every place is laid out pale from t_in; the figures take their paper colour one by one
    from t0 to t1 (a picture: the count's label lands at once, set by the chapter). (x, y) = centre of the top-left
    figure; s = size, px / py = the pitch (every rung on one scale shares s, px, py). rgb = one paper colour for all.
    FigureRung(x, y, n, rows, s, px, py, t_in, t0, t1, seed=0, rgb=None)"""
    z = 24
    PAPERS = PaperCrowd.PAPERS

    def __init__(self, x, y, n, rows, s, px, py, t_in, t0, t1, seed=0, rgb=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.rows, self.s, self.px, self.py = x, y, n, rows, s, px, py
        self.t0, self.t1, self.seed, self.rgb = t0, t1, seed, rgb
        self.cells = int(math.ceil(n - 1e-9))

    def cols(self):
        return int(math.ceil(self.cells / self.rows))

    def xy(self, k):
        return self.x + (k // self.rows) * self.px, self.y + (k % self.rows) * self.py

    def right(self):
        """world x of the rung's right end (the last figure's right edge)"""
        return self.x + (self.cols() - 1) * self.px + self.s / 2

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.px, self.y - self.py, self.x + (self.cols() + 1) * self.px,
                                  self.y + (self.rows + 1) * self.py)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        lit = self.cells * ramp(t, self.t0, max(0.01, self.t1 - self.t0)) if t >= self.t0 else 0.0
        for k in range(self.cells):
            x, y = self.xy(k)
            frac = min(1.0, self.n - k)
            rgb = self.rgb or self.PAPERS[int(_hash(k * 2.3 + self.seed) * len(self.PAPERS)) % len(self.PAPERS)]
            v = clamp(lit - k)
            if frac < 1.0:
                c.save(); c.clipRect(skia.Rect.MakeLTRB(x - self.s, y - self.s, x - self.s / 2 + self.s * frac, y + self.s))
            draw_figure(c, x, y, self.s, GHOST, a * 0.28 * (1 - v), shadow=False)
            if v > 0:
                k_ = 0.75 + 0.25 * ease_out_cubic(v)
                draw_figure(c, x, y + self.s * 0.1 * (1 - v), self.s * k_, rgb, a * min(1.0, v * 2))
            if frac < 1.0:
                c.restore()


class PlainCard(Item):
    """A PLAIN PRINTED CARD lying on the bolt: off-white card, one thin printed rule inside its edge, no eyelet, no brass,
    no ornament. rows = [(text, size, font, rgb, dx, dy, lit_t, align, mode)]: mode 'fade' = the row is printed (a plain
    0.5 s fade, no movement) at lit_t; 'dim' = laid out faint until lit_t; None = there from t_in. (x, y) = centre.
    PlainCard(x, y, w, h, t_in, rows, rot=0, rule=True)"""
    z = 26

    def __init__(self, x, y, w, h, t_in, rows, rot=0.0, rule=True, t_out=None, z=None, sfx=False, dim_rgb=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rows, self.rot, self.rule = x, y, w, h, list(rows), rot, rule
        self.dim_rgb = dim_rgb or (196, 186, 168)

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - m, self.y - m, 2 * m, 2 * m)

    def texts_for_check(self, res):
        out = []
        for (txt, size, font, rgb, dx, dy, lit_t, align, mode) in self.rows:
            w = kit.text_width(res, txt, size, font, 0.04)
            cx = self.x + dx + (w / 2 if align == "left" else -w / 2 if align == "right" else 0)
            out.append((txt, size, font, (cx, self.y + dy)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(20, 30), paint((0, 0, 0), 0.38 * a, blur=22))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 800.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((150, 140, 120), 0.5 * a, stroke=4))
        if self.rule:
            c.drawRect(R.makeInset(50, 50), paint((120, 108, 96), 0.55 * a, stroke=4))
        for (txt, size, font, rgb, dx, dy, lit_t, align, mode) in self.rows:
            tr = 0.05 if font == "cond" else 0.01
            if mode == "fade" and lit_t is not None:
                v = ramp(t, lit_t, 0.5)
                if v > 0:
                    draw_text(c, res, txt, dx, dy, size, font, rgb, a * v, tr, align)
            elif mode == "dim" and lit_t is not None:
                v = ramp(t, lit_t, 0.3)
                draw_text(c, res, txt, dx, dy, size, font, _mix(self.dim_rgb, rgb, v), a, tr, align)
            else:
                draw_text(c, res, txt, dx, dy, size, font, rgb, a, tr, align)
        c.restore()


def draw_table_chair(c, x, y, s, rgb=INK, a=1.0):
    """a plain line PICTOGRAM of a small table and a chair (side view, printed on a card): (x, y) = the floor line's
    centre, s = scale (about 520 wide, 300 high at s=1)"""
    p = paint(rgb, a, stroke=14 * s)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawLine(-260, 0, 260, 0, paint(rgb, 0.35 * a, stroke=6))                  # the floor
    c.drawLine(-250, -200, 60, -200, p)                                         # the table top
    c.drawLine(-220, -200, -220, 0, p); c.drawLine(30, -200, 30, 0, p)          # its legs
    c.drawLine(130, -110, 230, -110, p)                                         # the chair's seat
    c.drawLine(230, -110, 230, -300, p)                                         # its back
    c.drawLine(140, -110, 140, 0, p); c.drawLine(225, -110, 225, 0, p)          # its legs
    c.restore()


class Pictogram(Item):
    """draw_table_chair as an item (5F: 1A's desk returns small). Pictogram(x, y, s, t_in, rgb=INK)"""
    z = 30

    def __init__(self, x, y, s, t_in, rgb=INK, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.s, self.rgb = x, y, s, rgb

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300 * self.s, self.y - 340 * self.s, 600 * self.s, 380 * self.s)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a > 0:
            draw_table_chair(c, self.x, self.y, self.s, self.rgb, a)


# ====================================================================== stage 4 (chapter VI and the finale, 28 Dec 2026)

_CAPS = {"cond": 0.62, "serif": 0.76, "display": 0.56, "book": 0.76, "hand": 0.74}


class Stencil(Item):
    """Lettering STENCILLED onto the pipe (spray paint through a cut stencil, as pipelines are marked). From t_in a faint
    ghost marks its place (`ghost`: '????' for a figure not said yet, else the text itself, dim); at t_spray a soft
    overspray mist and the letters appear together over 0.2 s (at once: never a partial figure), each letter broken at
    mid-height by the stencil's bridge. (x, y) = the baseline point given by align.
    Stencil(text, x, y, size, t_in, t_spray, rgb=INK, font='cond', align='left', ghost=None, dim_rgb=(150, 156, 152))"""
    z = 22

    def __init__(self, text, x, y, size, t_in, t_spray, rgb=INK, font="cond", align="left", ghost=None, track=0.06,
                 dim_rgb=(150, 156, 152), t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.text, self.x, self.y, self.size, self.t_spray, self.rgb = text, x, y, size, t_spray, rgb
        self.font, self.align, self.ghost, self.track, self.dim_rgb = font, align, ghost, track, dim_rgb

    def bounds(self, res):
        w = self.size * 0.75 * max(len(self.text), 4) + 400
        return skia.Rect.MakeXYWH(self.x - w, self.y - self.size * 1.4, 2 * w, self.size * 2.0)

    def cues(self):
        return [("spray", self.t_spray, 0.3, {})] if self.sfx else []

    def _x0(self, res, s):
        w = kit.text_width(res, s, self.size, self.font, self.track)
        return self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x, w

    def texts_for_check(self, res):
        x0, w = self._x0(res, self.text)
        return [(self.text, self.size, self.font, (x0 + w / 2, self.y))]

    def draw(self, c, res, t):
        k = _TEXT_K[0]
        a = self.fade(t) * ramp(t, self.t_in, 0.3) * k
        if a <= 0:
            return
        v = ramp(t, self.t_spray, 0.2)
        if v < 1:
            g = self.ghost if self.ghost is not None else self.text
            x0, _ = self._x0(res, g)
            _engine_draw_text(c, res, g, x0, self.y, self.size, self.font, self.dim_rgb, a * (1 - v), self.track, "left")
        if v <= 0:
            return
        x0, w = self._x0(res, self.text)
        cap = _CAPS.get(self.font, 0.62) * self.size
        mist = skia.Rect.MakeLTRB(x0 - self.size * 0.25, self.y - cap - self.size * 0.22, x0 + w + self.size * 0.25,
                                  self.y + self.size * 0.2)
        c.drawRoundRect(mist, self.size * 0.3, self.size * 0.3, paint(self.rgb, 0.05 * a * v, blur=self.size * 0.18))
        f = res.font(self.font, self.size)
        c.saveLayer(None, None)
        _engine_draw_text(c, res, self.text, x0 + self.size * 0.012, self.y + self.size * 0.012, self.size, self.font,
                          self.rgb, 0.35 * a * v, self.track, "left")
        _engine_draw_text(c, res, self.text, x0, self.y, self.size, self.font, self.rgb, 0.9 * a * v, self.track, "left")
        clr = skia.Paint(); clr.setBlendMode(skia.BlendMode.kClear)
        bw = max(3.0, self.size * 0.045)
        c.drawRect(skia.Rect.MakeLTRB(x0 - 20, self.y - cap * 0.52 - bw / 2, x0 + w + 20, self.y - cap * 0.52 + bw / 2), clr)
        c.restore()


class Ledger(Item):
    """A merchant's ACCOUNT BOOK (a bahi-khata) lying open on the pipe: a dark madder-brown cloth cover round two pages, the
    centre fold, columns ruled in faint rani pink and rows in grey, a short printed head in the top margin, a footer.
    Entries are written in the merchant's hand (Kalam) at their times: the date and particulars are written on left ->
    right over 0.4 s; the AMOUNT appears at once (a fact: never a partial figure); a total gets a double rule under it.
    An ILLUSTRATION (the figures are the caller's facts). (x, y) = centre; w x h (the open spread).
    rows = [(date, particulars, amount, t, amount_rgb, total)]
    Ledger(x, y, w, h, t_in, rows, head='', foot='', size=70, asize=150)"""
    z = 26
    COVER = (86, 36, 32)

    def __init__(self, x, y, w, h, t_in, rows, head="", foot="", size=70, asize=150, rot=0.0, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rows, self.head, self.foot = x, y, w, h, list(rows), head, foot
        self.size, self.asize, self.rot = size, asize, rot

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - m, self.y - m, 2 * m, 2 * m)

    def cues(self):
        return [("pen", r[3], 0.3, {}) for r in self.rows] if self.sfx else []

    def row_y(self, i):
        return -self.h / 2 + self.h * 0.44 + i * self.h * 0.28

    def amount_xy(self, i):
        """world point (right end, baseline) of row i's amount"""
        return self.x + self.w * 0.43, self.y + self.row_y(i)

    def texts_for_check(self, res):
        out = []
        L = -self.w / 2
        if self.head:
            w = kit.text_width(res, self.head, 80, "cond", 0.06)
            out.append((self.head, 80, "cond", (self.x + L + self.w * 0.05 + w / 2, self.y - self.h / 2 + self.h * 0.14)))
        for i, (d, p, amt, t_, rgb, tot) in enumerate(self.rows):
            yb = self.y + self.row_y(i)
            for s, sz, fx, al, dy in ((d, self.size * 0.9, 0.05, "left", -self.size * 1.25), (p, self.size, 0.05, "left", 0.0),
                                      (amt, self.asize, 0.93, "right", 0.0)):
                w = kit.text_width(res, s, sz, "hand", 0.0)
                cx = self.x + L + self.w * fx + (w / 2 if al == "left" else -w / 2)
                out.append((s, sz, "hand", (cx, yb + dy)))
        if self.foot:
            w = kit.text_width(res, self.foot, 76, "cond", 0.05)
            out.append((self.foot, 76, "cond", (self.x + L + self.w * 0.05 + w / 2, self.y + self.h / 2 - self.h * 0.07)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        W, H = self.w, self.h
        cov = skia.Rect.MakeXYWH(-W / 2 - 46, -H / 2 - 40, W + 92, H + 80)
        c.drawRoundRect(cov.makeOffset(24, 34), 30, 30, paint((0, 0, 0), 0.45 * a, blur=26))
        c.drawRoundRect(cov, 30, 30, _vgrad(cov.left(), cov.top(), cov.right(), cov.bottom(),
                                            [_shade(self.COVER, 1.15), self.COVER, _shade(self.COVER, 0.8)], None, a))
        c.drawRoundRect(cov.makeInset(14, 14), 22, 22, paint(_shade(self.COVER, 1.35), 0.35 * a, stroke=4))
        for side in (-1, 1):                                          # the two pages (the fold at x = 0)
            R = skia.Rect.MakeLTRB(min(0, side * W / 2), -H / 2, max(0, side * W / 2), H / 2)
            pp = skia.Paint(); pp.setAlphaf(a)
            _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        g = skia.GradientShader.MakeLinear([skia.Point(-90, 0), skia.Point(90, 0)],
                                           [skia.Color(0, 0, 0, 0), skia.Color(60, 40, 20, int(90 * a)), skia.Color(0, 0, 0, 0)],
                                           [0.0, 0.5, 1.0])
        gp = skia.Paint(); gp.setShader(g); c.drawRect(skia.Rect.MakeLTRB(-90, -H / 2, 90, H / 2), gp)
        L = -W / 2
        for fx in (0.03, 0.485, 0.53, 0.95):                          # the columns, ruled in faint rani pink
            c.drawLine(L + W * fx, -H / 2 + H * 0.20, L + W * fx, H / 2 - H * 0.14, paint(ACCENT, 0.35 * a, stroke=5))
        c.drawLine(L + W * 0.02, -H / 2 + H * 0.20, L + W * 0.98, -H / 2 + H * 0.20, paint(ACCENT, 0.4 * a, stroke=5))
        for j in range(8):                                            # the rows, in grey
            yy = -H / 2 + H * 0.20 + (j + 1) * H * 0.13
            if yy > H / 2 - H * 0.14:
                break
            c.drawLine(L + W * 0.02, yy, L + W * 0.98, yy, paint((150, 140, 124), 0.30 * a, stroke=3))
        if self.head:
            draw_text(c, res, self.head, L + W * 0.05, -H / 2 + H * 0.14, 80, "cond", MUTE, a, 0.06, "left")
        for i, (d, p, amt, t_w, rgb, tot) in enumerate(self.rows):
            yb = self.row_y(i)
            u = ramp(t, t_w, 0.4)
            if u > 0:
                for s, sz, dy in ((d, self.size * 0.9, -self.size * 1.25), (p, self.size, 0.0)):
                    wl = kit.text_width(res, s, sz, "hand", 0.0)
                    c.save()
                    c.clipRect(skia.Rect.MakeLTRB(L + W * 0.05 - 20, yb + dy - sz * 1.2, L + W * 0.05 + wl * u + 10, yb + dy + sz * 0.5))
                    draw_text(c, res, s, L + W * 0.05, yb + dy, sz, "hand", MUTE if dy else INK, a, 0.0, "left")
                    c.restore()
            v = ramp(t, t_w + 0.25, 0.12)
            if v > 0:
                draw_text(c, res, amt, L + W * 0.93, yb, self.asize, "hand", rgb, a * v, 0.0, "right")
                if tot:
                    wl = kit.text_width(res, amt, self.asize, "hand", 0.0)
                    q = ease_out_cubic(ramp(t, t_w + 0.45, 0.35))
                    for dy in (self.asize * 0.24, self.asize * 0.36):
                        c.drawLine(L + W * 0.93 - wl, yb + dy, L + W * 0.93 - wl + wl * q, yb + dy,
                                   paint(rgb, 0.9 * a, stroke=10))
        if self.foot:
            draw_text(c, res, self.foot, L + W * 0.05, H / 2 - H * 0.07, 76, "cond", MUTE, a, 0.05, "left")
        c.restore()


class HangTicket(BoltTicket):
    """BoltTicket (2B's printed bolt ticket) with a SHORT cord (cord = its length as a share of 2B's), for a row of
    tickets that must stay inside the bolt. HangTicket(x, y, w, h, t_in, rows, rot=0, cord=0.35, edge_t=None)
    edge_t: from then a rani-pink band runs along its left edge (the ticket is chosen)."""

    def __init__(self, x, y, w, h, t_in, rows, rot=0.0, cord=0.35, edge_t=None, **k):
        super().__init__(x, y, w, h, t_in, rows, rot=rot, **k)
        self.cord, self.edge_t = cord, edge_t

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        p = self._shape()
        q = skia.Path(p); q.offset(20, 30); c.drawPath(q, paint((0, 0, 0), 0.4 * a, blur=20))
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        pp = skia.Paint(); pp.setAlphaf(a)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        _tile(c, paper_tex(), R, 800.0, pp, off=(R.left(), R.top()))
        if self.edge_t is not None:
            v = ramp(t, self.edge_t, 0.3)
            if v > 0:
                c.drawRect(skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, 40, self.h), paint(ACCENT, a * v))
        c.restore()
        c.drawPath(p, paint((150, 140, 120), 0.5 * a, stroke=4))
        for ins, wd in ((44, 8), (66, 3)):
            m = skia.Matrix.Scale((self.w - 2 * ins) / self.w, (self.h - 2 * ins) / self.h)
            r2 = skia.Path(p); r2.transform(m)
            c.drawPath(r2, paint((92, 64, 50), 0.75 * a, stroke=wd))
        ey = -self.h / 2 + 110
        k_ = self.cord
        cord = skia.Path(); cord.moveTo(0, ey); cord.cubicTo(-60 * k_, ey - 260 * k_, 140 * k_, ey - 420 * k_, 60 * k_, ey - 620 * k_)
        c.drawPath(cord, paint((0, 0, 0), 0.3 * a, stroke=22, blur=8))
        c.drawPath(cord, paint((222, 210, 186), a, stroke=16))
        c.drawCircle(0, ey, 50, paint(BRASS_DK, a))
        c.drawCircle(0, ey, 44, _vgrad(-40, ey - 40, 40, ey + 40, [BRASS_HI, BRASS, BRASS_DK], None, a))
        c.drawCircle(0, ey, 22, paint((40, 30, 24), a))
        for (txt, size, font, rgb, dy, lit_t) in self.rows:
            v = 1.0 if lit_t is None else ramp(t, lit_t, 0.3)
            col = _mix((196, 186, 168), rgb, v)
            draw_text(c, res, txt, 0, dy, size, font, col, a, 0.05 if font == "cond" else 0.02, "center")
        c.restore()


class IssueField(Item):
    """ISSUE VS ISSUE: a field of n small swatches (ONE SWATCH = one stated unit) in `cols` columns, laid row by row from
    the bottom-left between t0 and t1 (a picture: the figure lands at once beside it); every place is laid out pale (and a
    dashed outline) from t_in. Drawn from one cached image (n can be 10,000+), clipped to the laid count; s / p = size and
    pitch (the single swatch it is compared with is drawn by the caller at the same size). (x, y) = the field's
    bottom-left corner. IssueField(x, y, n, cols, s, p, t_in, t0, t1, seed=5)"""
    z = 20

    def __init__(self, x, y, n, cols, s, p, t_in, t0, t1, seed=5, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cols, self.s, self.p, self.t0, self.t1, self.seed = x, y, n, cols, s, p, t0, t1, seed
        self.rows = int(math.ceil(n / cols))

    def rect(self):
        return skia.Rect.MakeLTRB(self.x, self.y - self.rows * self.p, self.x + self.cols * self.p, self.y)

    def bounds(self, res):
        return self.rect().makeOutset(200, 200)

    def laid(self, t):
        if t < self.t0:
            return 0
        u = ramp(t, self.t0, max(0.01, self.t1 - self.t0))
        return int(round(self.n * (u ** 1.15)))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = self.rect()
        dp = paint((120, 112, 100), 0.55 * a, stroke=6)
        dp.setPathEffect(skia.DashPathEffect.Make([24, 18], 0))
        c.drawRect(R.makeOutset(18, 18), dp)
        n = self.laid(t)
        key = ("issuefield", id(self))
        if key not in res.cache:
            cs = min(res.scale * 2.0, 4096 / R.width())
            w, h = int(R.width() * cs) + 2, int(R.height() * cs) + 2
            surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.ColorType.kRGBA_8888_ColorType,
                                                               skia.AlphaType.kPremul_AlphaType))
            with surf as cc:
                cc.clear(skia.Color(0, 0, 0, 0)); cc.scale(cs, cs); cc.translate(-R.left(), -R.top())
                for i in range(self.n):
                    r_, k_ = i // self.cols, i % self.cols
                    x = self.x + (k_ + 0.5) * self.p + (_hash(i * 2.7 + self.seed) - 0.5) * self.p * 0.12
                    y = self.y - (r_ + 0.5) * self.p + (_hash(i * 5.9 + self.seed) - 0.5) * self.p * 0.12
                    rgb = _CLOTHS[int(_hash(i * 1.3 + self.seed) * len(_CLOTHS)) % len(_CLOTHS)]
                    cc.drawRect(skia.Rect.MakeXYWH(x - self.s / 2, y - self.s / 2, self.s, self.s), paint(rgb, 1.0))
            res.cache[key] = (surf.makeImageSnapshot().withDefaultMipmaps(), cs)
        img, cs = res.cache[key]
        c.drawRect(R, paint((112, 118, 114), 0.20 * a))                    # every place laid out pale from t_in
        gp = skia.Paint(AntiAlias=True); gp.setAlphaf(0.40 * a)
        c.drawImageRect(img, skia.Rect.MakeLTRB(0, 0, img.width(), img.height()),
                        skia.Rect.MakeLTRB(R.left(), R.top(), R.left() + img.width() / cs, R.top() + img.height() / cs),
                        SAMPLING, gp, skia.Canvas.kStrict_SrcRectConstraint)
        if n <= 0:
            return
        full, part = n // self.cols, n % self.cols
        clip = skia.Path()
        clip.addRect(skia.Rect.MakeLTRB(R.left(), self.y - full * self.p, R.right(), self.y))
        if part:
            clip.addRect(skia.Rect.MakeLTRB(R.left(), self.y - (full + 1) * self.p, R.left() + part * self.p,
                                            self.y - full * self.p))
        c.save(); c.clipPath(clip, skia.ClipOp.kIntersect, True)
        c.drawRect(R.makeOffset(8, 10), paint((0, 0, 0), 0.25 * a, blur=10))
        pp = skia.Paint(AntiAlias=True); pp.setAlphaf(a)
        c.drawImageRect(img, skia.Rect.MakeLTRB(0, 0, img.width(), img.height()),
                        skia.Rect.MakeLTRB(R.left(), R.top(), R.left() + img.width() / cs, R.top() + img.height() / cs),
                        SAMPLING, pp, skia.Canvas.kStrict_SrcRectConstraint)
        c.restore()


class LogRod(Item):
    """A brass MEASURING ROD (a merchant's gaj) lying along the pipe, engraved as a LOG SCALE: a mark every x10 (labels
    above it, laid out from t_in), the 1977 end and the far end marked; from t_lit[k] the span from mark k-1 to mark k is
    inked rani pink along the rod (span k = 1..len; the last span may be fractional: `end` marks), so the inked length is
    the multiple on a log scale (never a linear bar). (x0, y) = the 1977 mark; `pitch` = world px per x10.
    LogRod(x0, y, pitch, marks=[(k, label)], end, t_in, t_lit=[t per span], length=None)"""
    z = 24

    def __init__(self, x0, y, pitch, marks, end, t_in, t_lit, length=None, lsize=80, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.pitch, self.marks, self.end, self.t_lit = x0, y, pitch, list(marks), end, list(t_lit)
        self.length = length or (end + 0.4) * pitch + 260
        self.lsize = lsize

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 500, self.y - 500, self.x0 + self.length + 500, self.y + 400)

    def cues(self):
        return [("chalk", t, 0.3, {}) for t in self.t_lit[-1:]] if self.sfx else []

    def mx(self, k):
        return self.x0 + k * self.pitch

    def texts_for_check(self, res):
        return [(s, self.lsize, "cond", (self.mx(k), self.y - 120)) for k, s in self.marks]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        h = 120
        R = skia.Rect.MakeLTRB(self.x0 - 240, self.y - h / 2, self.x0 - 240 + self.length, self.y + h / 2)
        c.drawRoundRect(R.makeOffset(20, 30), 24, 24, paint((0, 0, 0), 0.45 * a, blur=18))
        c.drawRoundRect(R, 24, 24, _vgrad(0, R.top(), 0, R.bottom(), [BRASS_HI, BRASS, BRASS_DK], None, a))
        c.drawLine(R.left() + 20, self.y - h * 0.32, R.right() - 20, self.y - h * 0.32, paint(BRASS_HI, 0.5 * a, stroke=6))
        for k in range(int(self.end) + 1):                            # the x10 marks, engraved
            x = self.mx(k)
            c.drawLine(x, self.y - h / 2 + 8, x, self.y + h / 2 - 8, paint(BRASS_DK, a, stroke=10))
            c.drawLine(x + 5, self.y - h / 2 + 8, x + 5, self.y + h / 2 - 8, paint(BRASS_HI, 0.5 * a, stroke=3))
            if k < int(self.end):
                for j in range(2, 10):                                # the log minor ticks between marks
                    xm = x + math.log10(j) * self.pitch
                    c.drawLine(xm, self.y - h / 2 + 8, xm, self.y - h / 2 + 40, paint(BRASS_DK, 0.7 * a, stroke=4))
        xe = self.mx(self.end)                                        # the far end: a deeper engraved mark
        c.drawLine(xe, self.y - h / 2 - 30, xe, self.y + h / 2 + 30, paint(BRASS_DK, a, stroke=12))
        for k, s in self.marks:
            draw_text(c, res, s, self.mx(k), self.y - 120, self.lsize, "cond", INK, a, 0.04, "center")
        for k, tl in enumerate(self.t_lit):                           # the inked spans (a rani-pink cord on the rod)
            if tl is None:
                continue
            u = ease_out_cubic(ramp(t, tl, 0.22))
            if u <= 0:
                continue
            xa = self.mx(k)
            xb = self.mx(min(k + 1, self.end))
            p = paint(ACCENT, 0.95 * a, stroke=34)
            c.drawLine(xa, self.y + 6, xa + (xb - xa) * u, self.y + 6, p)


class TicketCrowd(Item):
    """SURVIVORSHIP: a field of small blank merchant's tickets (cols x rows), all laid out pale from t_in; at lit_t ONE
    (index `hero`) gets a rani-pink edge and full paper, and from dim_t the others sink a little greyer. An ILLUSTRATION
    (not a count). (x, y) = centre. TicketCrowd(x, y, cols, rows, tw, th, gap, t_in, lit_t, hero, dim_t=None, seed=4)"""
    z = 26

    def __init__(self, x, y, cols, rows, tw, th, gap, t_in, lit_t, hero, dim_t=None, seed=4, t_out=None, z=None,
                 sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.rows, self.tw, self.th, self.gap = x, y, cols, rows, tw, th, gap
        self.lit_t, self.hero, self.dim_t, self.seed = lit_t, hero, dim_t, seed

    def xy(self, i):
        W = self.cols * self.tw + (self.cols - 1) * self.gap
        H = self.rows * self.th + (self.rows - 1) * self.gap
        r, k = i // self.cols, i % self.cols
        return (self.x - W / 2 + self.tw / 2 + k * (self.tw + self.gap),
                self.y - H / 2 + self.th / 2 + r * (self.th + self.gap))

    def bounds(self, res):
        W = self.cols * (self.tw + self.gap) + 400
        H = self.rows * (self.th + self.gap) + 400
        return skia.Rect.MakeXYWH(self.x - W / 2, self.y - H / 2, W, H)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3)
        dv = ramp(t, self.dim_t, 0.6) if self.dim_t is not None else 0.0
        for i in range(self.cols * self.rows):
            x, y = self.xy(i)
            rot = (_hash(i * 3.1 + self.seed) - 0.5) * 6
            c.save(); c.translate(x, y); c.rotate(rot)
            R = skia.Rect.MakeXYWH(-self.tw / 2, -self.th / 2, self.tw, self.th)
            hero = i == self.hero
            c.drawRect(R.makeOffset(6, 9), paint((0, 0, 0), 0.25 * a, blur=6))
            base = _mix((226, 218, 200), (200, 196, 188), dv) if not hero else _mix((226, 218, 200), PAPER, v)
            c.drawRect(R, paint(base, a))
            c.drawRect(R.makeInset(8, 8), paint((176, 164, 146), 0.6 * a, stroke=3))
            c.drawCircle(-self.tw / 2 + 26, 0, 9, paint((150, 140, 124), 0.8 * a))
            if hero and v > 0:
                c.drawRect(skia.Rect.MakeXYWH(-self.tw / 2, -self.th / 2, 18, self.th), paint(ACCENT, a * v))
                c.drawRect(R.makeInset(8, 8), paint(ACCENT, 0.9 * a * v, stroke=6))
            c.restore()


class EndPlate(Item):
    """Finale: a small RANI-PINK plate over a station (line 82: 1A's ₹150 desk card returns), the table-and-chair
    pictogram and one short text in cream on it, fading in over dur from t_in. (x, y) = centre; w x h; size = the text's
    size (Rozha One). EndPlate(x, y, w, h, t_in, text, size, pict=True)"""
    z = 70

    def __init__(self, x, y, w, h, t_in, text, size, dur=0.5, pict=True, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.text, self.size, self.dur, self.pict = x, y, w, h, text, size, dur, pict

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def cues(self):
        return [("plate", self.t_in, 0.3, {})] if self.sfx else []

    def _tx(self):
        return self.x + (self.h * 0.42 if self.pict else 0.0)

    def texts_for_check(self, res):
        return [(self.text, self.size, "display", (self._tx(), self.y + self.size * 0.30))]

    def draw(self, c, res, t):
        a = self.fade(t) * ease_in_out(ramp(t, self.t_in, self.dur))
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        rr = self.h * 0.10
        c.drawRoundRect(R.makeOffset(self.h * 0.05, self.h * 0.07), rr, rr, paint((0, 0, 0), 0.5 * a, blur=self.h * 0.06))
        c.drawRoundRect(R, rr, rr, _vgrad(0, R.top(), 0, R.bottom(), [_shade(ACCENT, 1.12), ACCENT, ACCENT_DEEP], None, a))
        c.drawRoundRect(R.makeInset(self.h * 0.06, self.h * 0.06), rr * 0.7, rr * 0.7,
                        paint((252, 240, 244), 0.85 * a, stroke=self.h * 0.025))
        if self.pict:
            s = self.h * 0.0016
            draw_table_chair(c, self.x - self.w / 2 + self.h * 0.62, self.y + self.h * 0.24, s, (252, 240, 244), a)
        _engine_draw_text(c, res, self.text, self._tx(), self.y + self.size * 0.30, self.size, "display",
                          (252, 240, 244), a, 0.01, "center")


class Halo(Item):
    """Finale: a soft rani-pink glow round a world rect (x, y = centre; w x h), fading in from t_in over dur and easing to
    `rest` of its strength after t_down. Halo(x, y, w, h, t_in, width=300, dur=0.6, t_down=None, rest=0.5, strength=0.5)"""
    z = 8

    def __init__(self, x, y, w, h, t_in, width=300, dur=0.6, t_down=None, rest=0.5, strength=0.5, t_out=None, z=None):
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
                        paint(ACCENT_LT, a, stroke=self.wd, blur=self.wd * 0.9))
        c.drawRoundRect(R.makeOutset(self.wd * 0.15, self.wd * 0.15), self.wd * 0.4, self.wd * 0.4,
                        paint(ACCENT_LT, min(1.0, a * 1.4), stroke=self.wd * 0.25))
