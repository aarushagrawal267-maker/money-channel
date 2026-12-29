"""L035_infosys: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE FOLD-OUT. The story of how Infosys was built is printed and paper-engineered on ONE long CONCERTINA of
heavy cream cotton card, lying unfolded on a graphite-blue wool FELT under a warm lamp, seen from straight above. The
strip runs in six long ROWS (one per chapter; rows go DOWN; odd rows run left -> right, even rows right -> left) and turns
down at the row ends with diagonal folds. Along each row the card is creased into PANELS (a mountain / valley crease
every 5400 px, so each panel catches the lamp a little differently); each STATION is one panel (content box 3600 x
1600, a hairline printed frame, its code printed small at the top left). At the row ends: the J panel (a printed title
page: the chapter's numeral, title and sub; the numeral re-inked CORAL as the chapter starts: NumeralLit) and the U
panel (a blank printed frame on which the chapter's payoff is printed as the chapter ends: PaintMark). The stations are
built from PAPER OBJECTS THAT MOVE AND CHANGE (a paper stopwatch dial with a split-pin hand, a true-scale dot field, a
cut-paper telephone, lift-the-flaps, paper-doll figures, a perforated strip that tears): cards only for labels and
sources. THE CHAIN (the courier): seven paper-doll figures cut from one strip, holding hands (the founding team: seven
identical figures, never portraits), that travels from panel to panel along the strip and round the folds; the leading
figure carries a small coral tag (the year). Paper offcuts, pencils and a bone folder lie on the felt between the rows
(decoration only). ONE accent: CORAL (a gulmohar flame red): ACCENT fills / rings / marks, ACCENT_DEEP as type on the
card, ACCENT_LT on the felt. Ink-dark type on the card; cream on the felt. The unit: ONE DOT = ONE PERSON (DotField):
people compared side by side share one dot size and pitch; the unit is said on every station that counts with dots.

Fonts (fonts/<role>.ttf, all OFL, see fonts/LICENSES.txt; all have ₹): cond = IBM Plex Sans Condensed SemiBold (labels,
notes), fig = Eczar Bold (hero figures, titles), sten = Eczar ExtraBold (numerals, printed payoffs), serif / serifb =
Gelasio Regular / SemiBold (printed pages), mono = IBM Plex Mono Medium (recreations, codes), hand = Caveat SemiBold
(pencil notes). cond, serif and mono have an arrow glyph (→); fig / sten / hand do not: use Arrow for drawn arrows.

Written for L035 (stage 1):
    felt_tex / paper_tex / dot_tile   tileable textures (numpy, deterministic, built once a process; tiled with
                  drawImageRect, no shaders)
    FoldBoard     the whole world: the felt, the lamp, the concertina strip with its creases, panel shading, folds, the
                  J / U panels, station codes, the props, the legend card. Far away one cached image. base(c, res, rect, t)
                  redraws the plain board.
    draw_figure / figure_path   one paper-doll figure (cream card, ink edge, shadow) at any (x, y, scale)
    Chain         THE CHAIN travelling: n paper-doll figures holding hands, moving between keys (t, x, y[, s]); tags =
                  [(t, text)] put a coral tag in the leader's hand (the year)
    Dolls         a row of n large paper-doll figures standing on a panel (lit one by one: lit=[t, ...])
    NameTag       a small paper tag on a thread (a name), laid out pale and lit on its word
    Volvelle      a paper stopwatch dial (one second round the face, ticks, labels), a coral wedge, a split-pin hand that
                  turns once a second
    WatchCounter  a printed counter that steps in whole units (a function of t: never an in-between value)
    DotField      THE UNIT at TRUE SCALE: cols x rows dots (one dot = one person), the last row cut short, the first k dots
                  coral; printed in by rows (tiled from one dot tile: fast at any zoom); .dot_xy(i)
    Callout       a magnifier callout: a small ring on the field, a big paper disc showing those dots enlarged
    Flap          a lift-the-flap card: a hinged flap over a window; front text; under text revealed at open_t
    PerfStrip     a perforated strip of n squares (one square = a stated sum); squares k0..k1-1 torn off as one piece at
                  tear_t and moved by (dx, dy)
    RotaryPhone   a cut-paper rotary telephone seen from above (silent): base, handset, dial with finger holes, coiled cord
    MonthPull     a pull-out paper strip of 12 month tabs slid out from under an object at t (a year)
    QuoteMark     a big printed coral quotation mark (the quote is spoken, not typed)
Copied from L034 / L033 (recoloured): draw_text, type_out, BoardBand, Veil, Flash, PaintMark (printed payoff), NumeralLit,
    SpeechPage / DocPage (RECREATION pages), Pins, LitTxt, Rule, Arrow, Bracket, Ring, Loop, Ping, Check, Strike,
    wrap_words, Plate (a printed card laid out pale and lit: a coral edge).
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

# ====================================================================== palette (cream card on graphite felt, a warm lamp)
FELT = (54, 60, 70)               # the table: graphite-blue wool felt
FELT_DK = (30, 34, 40)
BG = (18, 20, 24)                 # beyond the felt
PAPER = (243, 236, 221)           # the concertina card, cards, tags (warm cream cotton card)
PAPER_SH = (220, 210, 190)        # the card in its own shade
INK = (34, 36, 44)                # type on the card (ink)
MUTE = (106, 100, 92)             # notes, sources on the card
DIMTXT = (198, 190, 174)          # LitTxt's unlit colour on the card (faint, laid out)
GHOST = (212, 204, 188)           # unlit things on the card (pale dots, skeleton lines)
ACCENT = (226, 86, 58)            # THE accent: CORAL (a gulmohar flame red)
ACCENT_DEEP = (172, 46, 26)       # coral as TYPE on the card
ACCENT_LT = (255, 158, 132)       # coral on the felt
HILITE = (255, 214, 196)          # a pale coral marker band on paper (dark type on top)
CREAM = (238, 232, 218)           # type on the felt
WARM = (255, 226, 180)            # the lamp

# ====================================================================== geometry (world px; a 16:9 frame at zoom z = 3840/z x 2160/z)
NROW, NCOL = 6, 6                  # six rows (chapters), six stations (panels) per row
RY = 4200.0                        # row pitch (rows go DOWN)
CX = 5400.0                        # station pitch along a row = one concertina panel
STRIP_H = 2100.0                   # the concertina card's height (a row: y - 1050 .. y + 1050)
SW_W, SW_H = 3600.0, 1600.0        # a station's content box (centred on its panel)
TICKET_W, TICKET_H = 3600.0, 1500.0   # the J / U panels' printed frames
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the J / U panel columns: -5400 (left) and 32,400 (right)
X_END_L, X_END_R = X_LEFT - CX / 2, X_RIGHT + CX / 2      # the strip's row ends: -8100 and 35,100
FOLD_DX = CX / 2 + STRIP_H / 2     # the folds' centre lines lie this far beyond the board columns (2700 + 1050)
EXTENT = (-12500.0, -3300.0, 39300.0, (NROW - 1) * RY + 3300.0)   # the world (felt) rect
_TEX = {}


def row_y(ch):
    return (ch - 1) * RY


def fold_xy(ch):
    """centre x of the fold between row ch and row ch + 1"""
    return (X_RIGHT + FOLD_DX) if ch % 2 == 1 else (X_LEFT - FOLD_DX)
