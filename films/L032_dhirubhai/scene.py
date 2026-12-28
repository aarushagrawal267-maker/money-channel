r"""L032_dhirubhai  HOW DHIRUBHAI AMBANI BUILT RELIANCE FROM A TABLE AND A CHAIR   16:9 long film (1920x1080),
THE THAAN look: a merchant's long dark teak counter in a Mumbai cloth market, seen from straight above under a warm lamp;
across it ONE continuous bolt of cloth (a thaan) unrolled from its roll at the top left and folded back and forth in six
rows, one per chapter (rows go DOWN; odd rows travelled left -> right, even rows right -> left; the bolt is folded flat
at the row ends). The bolt CHANGES MATERIAL as the story moves back along the chain: loose cotton YARN (I), woven SUITING
(II), SHIRTING (III), then POLYESTER filament, brushed STEEL and the crude-oil PIPELINE (IV), the pipeline on (V, VI).
The stations are positions on the bolt (content 3600 x 1600 inside the 1900-high band). At the row ends, THAAN TICKETS
on the bolt: J = printed (numeral, title, sub; the numeral re-inked rani pink as the chapter starts), U = blank (the
payoff stamped on as the chapter ends). Above row 1 the hook's SWATCH FIELD (16,799 swatches: ONE SWATCH = ₹70 crore).
Dark ink on the bolt; ONE accent: RANI PINK. The unit: ONE SWATCH = one stated unit.

Built in stages. This file is the SCAFFOLD: it makes the Film, the look, the board (items.CounterBoard), the caption mask
and the `ctx` every chapter gets, then calls chapters/ch01.py ... ch06.py and chapters/finale.py in order. A chapter
module that does not exist yet is replaced by a placeholder (camera keys along its stations), so the film always builds
and any chapter can be probed.

    READ STATE.md AND LAYOUT.md FIRST.  One chapter = one module:  chapters/chNN.py  ->  build(film, doc, ctx)

The board (world px; 4K px at zoom 1, a 16:9 frame at zoom z shows 3840/z x 2160/z; station 1A = (0, 0)):

    Row r = chapter r at y = (r - 1) * 2900 (rows go DOWN); columns c = 0..5 at x = c * 5400. Odd chapters travel
    RIGHT (station A at column 0), even chapters LEFT (station A at column 5). The ticket columns: x = -5400 (left) and
    x = 32,400 (right). Chapter n's U ticket (its payoff) sits at the END of its row; chapter n+1's J ticket sits right
    BELOW it, at the START of the next row. J1 sits left of station 1A; the roll is beyond it. The bolt folds 2700 px
    beyond the ticket columns. Between two chapters scene.py owns the camera (the TURN, in the 2.8 s pause): the payoff is
    stamped onto the U ticket, the camera follows the fold down to the next J ticket, its numeral is re-inked rani pink,
    then the chapter takes over.
"""
import importlib.util
import pathlib
import sys
import types

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[0] / "_kit"))          # films/_kit (shared kit)
sys.path.insert(0, str(HERE))                              # this film: facts.py, items.py
import kit                                                 # noqa: E402
from kit import Cam, Num, Timing, Txt                      # noqa: E402
from engine import LOOKS, Film                             # noqa: E402

import facts as F                                          # noqa: E402  (re-runs the research file's asserts on import)
from items import (ACCENT, ACCENT_DEEP, ACCENT_LT, CREAM, CX, DIMTXT, FOLD_DX, GHOST, INK, MUTE, NCOL, NROW, PAPER,  # noqa: E402
                   ROLL_X, RY, SW_H, SW_W, TICKET_H, TICKET_W, X_LEFT, X_RIGHT, BoardBand, CounterBoard, Flash,
                   NumeralLit, PaintMark)

# the look: a teak counter under a warm lamp (the board itself is items.CounterBoard)
LOOK = dict(LOOKS["charcoal"], bg=(18, 14, 12), grade=(1.05, 1.0, 0.95), grain=0.03, glow=0.10, vignette=0.55, curve=0.10,
            dim=(14, 8, 6))
SW, SH = SW_W, SW_H               # a station's content box (inside the 1900-high bolt)
NST = 6                           # stations per chapter
SAFE = 0.74                       # heroes stay in the top 74 % of the frame (captions take the bottom)
LINES = {1: (1, 18), 2: (19, 29), 3: (30, 40), 4: (41, 54), 5: (55, 63), 6: (64, 81)}      # first, last line id
FINALE = (82, 83)


def row_y(ch):
    return (ch - 1) * RY


BOARD = (-11000.0, -8500.0, 38000.0, 17500.0)             # the counter (CounterBoard's extent)
B_CX, B_CY = (BOARD[0] + BOARD[2]) / 2, (BOARD[1] + BOARD[3]) / 2
B_W, B_H = BOARD[2] - BOARD[0], BOARD[3] - BOARD[1]
END_AT = (0.30, 0.37)                                      # where the counter's centre sits in the final frame
Z_END = 0.47 * kit.FW / B_W                                # the final zoom: the whole counter in the left 54 % of the frame
CAM_END = (B_CX + (0.5 - END_AT[0]) * kit.FW / Z_END, B_CY + (0.5 - END_AT[1]) * 2160.0 / Z_END)
P_END = (B_CX + (0.60 - END_AT[0]) * kit.FW / Z_END, B_CY)  # the point 60 % across (nothing to its right in the end screen)
_bw, _bh = B_W * Z_END / kit.FW, B_H * Z_END / 2160.0
assert END_AT[0] + _bw / 2 < 0.56 and END_AT[0] - _bw / 2 > 0.04, _bw      # the counter: 6 %..54 % across
assert END_AT[1] + _bh / 2 < 0.74 and END_AT[1] - _bh / 2 > 0.04, _bh      # above the captions
LEGEND = F.LEGEND

# the merchant's things on the counter (kind, x, y, scale, rot): in the strips between the rows and round the roll
PROPS = [("phone", -1900, 1480, 0.95, 0), ("shears", 2700, 1500, 1.0, -14), ("hank", 8100, 1450, 0.95, 4),
         ("chalk", 13500, 1380, 1.0, 18), ("chai", 18900, 1450, 1.0, 0), ("rod", 24300, 1450, 1.0, 0),
         ("spool", 29700, 1450, 1.0, 0), ("hank", -3600, -2200, 0.9, -8), ("chai", -6400, -1900, 1.0, 0),
         ("spool", 27000 - 2700, 4350, 1.0, 0), ("shears", 13500, 4380, 1.0, 12), ("chalk", 2700, 4300, 1.0, -22),
         ("spool", 8100, 7250, 1.0, 0), ("pellets", 18900, 7250, 1.0, 0), ("chalk", 29700, 7300, 1.0, 30),
         ("valve", 2700, 10150, 1.0, 0), ("pellets", 13500, 10150, 1.0, 0), ("valve", 24300, 10150, 0.9, 0),
         ("valve", 8100, 13050, 0.9, 0), ("spool", 18900, 13050, 1.0, 0), ("pellets", 29700, 13050, 1.0, 0),
         ("rod", 13500, 16300, 1.2, 0)]


def st_xy(ch, k):
    """centre of station k (0..5, VISITING order) of chapter ch: odd chapters left -> right, even ones right -> left"""
    col = k if ch % 2 == 1 else NCOL - 1 - k
    return col * CX, row_y(ch)


def ulabel_xy(ch):
    """chapter ch's U ticket (its payoff): at the END of its row"""
    return (X_RIGHT if ch % 2 == 1 else X_LEFT), row_y(ch)


def jlabel_xy(ch):
    """chapter ch's J ticket (numeral, title, sub): at the START of its row"""
    return (X_LEFT if ch % 2 == 1 else X_RIGHT), row_y(ch)


def fold_x(ch):
    """x of the fold between row ch and row ch + 1"""
    return X_RIGHT + FOLD_DX if ch % 2 == 1 else X_LEFT - FOLD_DX


def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    film.items.remove(film.board)                          # the engine's tiled board: items.CounterBoard draws everything
    S = kit.use_look("paper")                              # dark ink on the light bolt
    kit._cur.update(ink=INK, mute=MUTE, accent=ACCENT, good=ACCENT, bad=ACCENT, panel=PAPER, rail=GHOST,
                    on_accent=(252, 246, 248), dim=LOOK["dim"], glow=0.0, shadow=False)
    for k_ in ("ink", "mute", "accent", "good", "bad", "panel", "rail", "on_accent", "dim"):
        setattr(S, k_, kit._cur[k_])
    cam = Cam(film, "long", at=0.40)                       # a hero point sits 50 % across, 40 % down

    def st(ch, k=0):
        return st_xy(ch, k)

    def along(ch, k=5):
        """unit vector of the route's direction along chapter ch's row (right for odd, left for even)"""
        return (1.0, 0.0) if ch % 2 == 1 else (-1.0, 0.0)

    def fit(w, h, margin=0.90):
        return margin * min(kit.FW / w, SAFE * 2160.0 / h)

    def frame(t, x, y, w=SW, h=SH, zoom=None, rot=0.0, strength=0.3, radius=None, light=None):
        """Camera + light key that frames a block (centre x, y; size w x h) inside the safe box. Returns the zoom."""
        z = zoom or fit(w, h)
        cam(t, x, y, z, rot, radius=radius or max(w, h) * 0.8, strength=strength, at=0.39, ax=0.5, light=light)
        return z

    def head(text, x, y, t, size=120, **k):
        """A station's small header line (grey, tracked)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", MUTE), track=k.pop("track", 0.07), **k))

    def note(text, x, y, t, size=96, **k):
        """A source / assumption line (the smallest type allowed: 96 world px Teko = 26 px caps at the station zoom)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", MUTE), track=k.pop("track", 0.05), **k))

    def Land(x, y, size, value, t, **k):
        """A FACT that lands at once on its word: no roll (start = value), so no frame ever shows a passing number.
        Before t it shows breathing question marks if spin_from= is given. Returns the Num (add it)."""
        return Num(x, y, size, value, t, dur=0.01, start=value, **k)

    def t0(ch):
        return L(LINES[ch][0])

    def t1(ch):
        return E(LINES[ch][1])

    # ---------------------------------------------------------------- the board
    stations = [(*st(ch, k), f"{ch}{'ABCDEF'[k]}") for ch in range(1, NROW + 1) for k in range(NST)]
    ulabels = [(*ulabel_xy(ch), f"U{ch}") for ch in range(1, NROW + 1)]
    jlabels = [(*jlabel_xy(ch), F.CHAPTERS[ch][0], F.CHAPTERS[ch][1], F.CHAPTERS[ch][2], f"J{ch}") for ch in range(1, NROW + 1)]
    board = film.add(CounterBoard(stations, ulabels, jlabels, BOARD, legend=LEGEND, props=PROPS, sw_n=F.SW_FY26_N))
    board.film = film

    ctx = types.SimpleNamespace(
        film=film, doc=doc, T=T, L=L, E=E, W=W, S=S, F=F, cam=cam, frame=frame, fit=fit, st=st, ulabel=ulabel_xy,
        jlabel=jlabel_xy, along=along, row_y=row_y, fold_x=fold_x, head=head, note=note, Land=Land, t0=t0, t1=t1,
        add=film.add, INK=INK, MUTE=MUTE, ACCENT=ACCENT, ACCENT_DEEP=ACCENT_DEEP, ACCENT_LT=ACCENT_LT, GHOST=GHOST,
        DIMTXT=DIMTXT, CREAM=CREAM, SW=SW, SH=SH, NST=NST, SAFE=SAFE, LINES=LINES, FINALE=FINALE, BOARD=BOARD,
        B_CX=B_CX, B_CY=B_CY, P_END=P_END, Z_END=Z_END, CAM_END=CAM_END, END_AT=END_AT, board=board,
        t_final=E(LINES[6][1]) + 0.1, marks={}, built=[], missing=[])

    # ---------------------------------------------------------------- the caption mask: the plain board over the bottom 20 %
    ctx.band = film.add(BoardBand(film, board, top=0.80, soft=0.03))

    # ---------------------------------------------------------------- the payoffs (U tickets) and the J numerals
    for ch in range(1, NROW + 1):
        ux, uy = ulabel_xy(ch)
        kick, line, acc = F.PAYOFF[ch]
        t_h = t1(ch) + 0.30 if ch < NROW else ctx.t_final
        ctx.marks[ch] = film.add(PaintMark(ux, uy, t_h, kicker=kick, line=line, accent=acc))
        ctx.marks[ch].tack = film.add(Flash(ux, uy, TICKET_W - 120, TICKET_H - 120, t_h, flash=0.18))
    for ch in range(2, NROW + 1):
        jx, jy = jlabel_xy(ch)
        film.add(NumeralLit(jx, jy, t0(ch) - 0.30, F.CHAPTERS[ch][0]))
        film.add(Flash(jx, jy, TICKET_W, TICKET_H, t0(ch) - 0.30, sfx=False, shake=False, flash=0.10))
    film.add(NumeralLit(*jlabel_xy(1), -1.0, F.CHAPTERS[1][0], sfx=False))         # J1 is inked from the start

    # ---------------------------------------------------------------- chapters
    for ch in range(1, NROW + 1):
        path = HERE / "chapters" / f"ch{ch:02d}.py"
        if path.exists():
            spec = importlib.util.spec_from_file_location(f"l032_ch{ch:02d}", path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            mod.build(film, doc, ctx)
            ctx.built.append(ch)
        else:
            _placeholder(film, ctx, ch)
            ctx.missing.append(ch)

    # ---------------------------------------------------------------- the turns between chapters (owned by the scaffold)
    # In the 2.8 s pause after chapter ch: the camera follows the bolt to the U ticket (the payoff is stamped at E + 0.30),
    # holds it (E + 0.55 .. E + 1.10), follows the fold DOWN to the next J ticket (one row lower) and holds it while its
    # numeral is re-inked rani pink (L(next) - 0.30), then the chapter takes over.
    for ch in range(1, NROW):
        a_, b_ = t1(ch), t0(ch + 1)
        (ux, uy), (jx, jy) = ulabel_xy(ch), jlabel_xy(ch + 1)
        lift = 0.10 * 2160 / 0.62                               # the ticket sits at about 40 % down (above the captions)
        dy = jy - uy
        film.cam(a_ + 0.55, ux, uy - 0.03 * dy + lift, 0.62, 0.0)
        film.focus(a_ + 0.55, ux, uy, 3600, 0.24)
        film.cam(a_ + 1.10, ux, uy - 0.01 * dy + lift, 0.63, 0.0)
        film.focus(a_ + 1.10, ux, uy, 3600, 0.24)
        film.cam(b_ - 0.45, jx, jy + lift, 0.60, 0.0)
        film.focus(b_ - 0.45, jx, jy, 3600, 0.24)
        film.cam(b_ - 0.10, jx, jy + lift, 0.61, 0.0)
        film.focus(b_ - 0.10, jx, jy, 3600, 0.24)
        assert ctx.marks[ch].t_in < a_ + 0.55 and b_ - 0.45 > a_ + 1.10 + 0.5, (ch, a_, b_)

    path = HERE / "chapters" / "finale.py"
    if path.exists():
        spec = importlib.util.spec_from_file_location("l032_finale", path)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        mod.build(film, doc, ctx)
    else:
        _placeholder_finale(film, ctx)
    film.fade_in = 0.0                                     # frame 0 is the hook
    film.fade_out = 0.6
    film.ctx = ctx
    return film


def _placeholder(film, ctx, ch):
    """A chapter that is not built yet: the camera visits its six stations in turn over its line range."""
    lo, hi = ctx.LINES[ch]
    a, b = ctx.t0(ch) + 0.55, ctx.t1(ch) - 0.15
    for k in range(ctx.NST):
        x, y = ctx.st(ch, k)
        film.add(Txt(f"CHAPTER {ch}  ·  STATION {ch}{'ABCDEF'[k]}  ·  LINES {lo}–{hi}  ·  TO BUILD", x, y, 190,
                     ctx.t0(ch) - 1.0, rgb=ctx.MUTE, max_w=3300))
        ctx.frame(a + (b - a) * k / (ctx.NST - 1), x, y, strength=0.2)


def _placeholder_finale(film, ctx):
    """No finale yet: from chapter 6's last key (line 81 ends; its 3.6 s gap_after is the lift-off), the camera lifts off
    the U6 ticket and pulls back until the whole counter sits LEFT of the middle (its centre at END_AT, 6-54 % across,
    above the captions); from the end screen's start (L(82) - 0.4) nothing enters the right 40 % (the dark shop floor).
    Lines 82-83 are spoken over the whole counter. Replace with chapters/finale.py."""
    zf = ctx.Z_END
    x6, y6 = ctx.ulabel(6)
    t_a = ctx.t_final - 0.05
    t_b = ctx.L(ctx.FINALE[0]) - 0.45
    film.cam(t_a, x6, y6 + 60, 0.62, 0.0); film.focus(t_a, x6, y6, 3600, 0.16)
    n = 9
    cx_end, cy_end = ctx.CAM_END
    for i in range(1, n + 1):
        u = i / n
        e = u * u * (3 - 2 * u)
        z = 0.62 * (zf / 0.62) ** e
        film.cam(t_a + (t_b - t_a) * u, x6 + (cx_end - x6) * e, y6 + 60 + (cy_end - y6 - 60) * e, z, 0.0)
    film.focus(t_b, ctx.B_CX, ctx.B_CY, 80000, 0.02)
    z2 = zf * 1.012
    ex, ey = ctx.END_AT
    film.cam(film.duration, ctx.B_CX + (0.5 - ex) * kit.FW / z2, ctx.B_CY + (0.5 - ey) * 2160.0 / z2, z2, 0.0)
    film.focus(film.duration, ctx.B_CX, ctx.B_CY, 80000, 0.02)
