r"""L033_nokia  WHY NOKIA LOST: ONE YEAR OF PHONE PROFIT BEAT THE SALE PRICE   16:9 long film (1920x1080),
THE RIVER look: one Finnish river seen from straight above in the low light of a northern evening, flowing in six long
REACHES (rows), one per chapter, joined by five wide bends (rows go DOWN; odd reaches flow left -> right, even reaches
right -> left: downstream = forward in time). The river rises in white-water rapids at the top left and leaves the world
at the bottom left; its banks are glacier-smoothed granite with reeds, then pine and birch forest. The STATIONS are pale
pine RAFTS moored mid-river (deck 3900 x 1800, content 3600 x 1600). At the reach ends, on tar-edged rafts, the BOARDS:
J = the chapter's numeral, title, sub stencilled in black (the numeral re-painted violet as the chapter starts), U = a
blank board (the payoff stencil-sprayed on as the chapter ends). The water flows; logs drift in the outer lanes. Dark ink
on the pine; ONE accent: TIMBER-MARKING VIOLET. The unit: ONE LOG = one stated unit (bundles of ten).

Built in stages. This file is the SCAFFOLD: it makes the Film, the look, the board (items.RiverBoard), the caption mask
and the `ctx` every chapter gets, then calls chapters/ch01.py ... ch06.py and chapters/finale.py in order. A chapter
module that does not exist yet is replaced by a placeholder (camera keys along its stations), so the film always builds
and any chapter can be probed.

    READ STATE.md AND LAYOUT.md FIRST.  One chapter = one module:  chapters/chNN.py  ->  build(film, doc, ctx)

The board (world px; 4K px at zoom 1, a 16:9 frame at zoom z shows 3840/z x 2160/z; station 1A = (0, 0)):

    Reach r = chapter r at y = (r - 1) * 4200 (rows go DOWN; the river is 2600 wide, y ± 1300; 1600 of land between
    reaches); columns c = 0..5 at x = c * 5400. Odd chapters travel RIGHT (station A at column 0), even chapters LEFT
    (station A at column 5). The board columns: x = -5400 (left) and x = 32,400 (right). Chapter n's U board (its
    payoff) sits at the END of its reach; chapter n+1's J board sits right BELOW it, at the START of the next reach. J1
    sits left of station 1A; the rapids (1865) are row 1's stretch round station 1D. The bends' centres lie 2600 px beyond
    the board columns. Between two chapters scene.py owns the camera (the TURN, in the 2.8 s pause): the payoff is
    stencilled onto the U board, the camera follows the bend down to the next J board, its numeral is re-painted violet,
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
from items import (ACCENT, ACCENT_DEEP, ACCENT_LT, CREAM, CX, DIMTXT, EXTENT, FOLD_DX, GHOST, INK, MUTE, NCOL,  # noqa: E402
                   NROW, PAPER, RY, SW_H, SW_W, TICKET_H, TICKET_W, X_LEFT, X_RIGHT, BoardBand, Flash, NumeralLit,
                   PaintMark, RiverBoard)

# the look: a northern river at evening (the board itself is items.RiverBoard)
LOOK = dict(LOOKS["charcoal"], bg=(10, 14, 12), grade=(1.02, 1.0, 0.98), grain=0.03, glow=0.10, vignette=0.50, curve=0.10,
            dim=(6, 10, 10))
SW, SH = SW_W, SW_H               # a station's content box (on its 3900 x 1800 raft)
NST = 6                           # stations per chapter
SAFE = 0.74                       # heroes stay in the top 74 % of the frame (captions take the bottom)
LINES = {1: (1, 21), 2: (22, 31), 3: (32, 44), 4: (45, 65), 5: (66, 76), 6: (77, 98)}      # first, last line id
FINALE = (99, 100)


def row_y(ch):
    return (ch - 1) * RY


BOARD = EXTENT                                             # the world (RiverBoard's land rect)
B_CX, B_CY = (BOARD[0] + BOARD[2]) / 2, (BOARD[1] + BOARD[3]) / 2
B_W, B_H = BOARD[2] - BOARD[0], BOARD[3] - BOARD[1]
END_AT = (0.30, 0.39)                                      # where the world's centre sits in the final frame
Z_END = 0.47 * kit.FW / B_W                                # the final zoom: the whole river in the left 54 % of the frame
CAM_END = (B_CX + (0.5 - END_AT[0]) * kit.FW / Z_END, B_CY + (0.5 - END_AT[1]) * 2160.0 / Z_END)
P_END = (B_CX + (0.60 - END_AT[0]) * kit.FW / Z_END, B_CY)  # the point 60 % across (nothing to its right in the end screen)
_bw, _bh = B_W * Z_END / kit.FW, B_H * Z_END / 2160.0
assert END_AT[0] + _bw / 2 < 0.56 and END_AT[0] - _bw / 2 > 0.04, _bw      # the world: 6 %..54 % across
assert END_AT[1] + _bh / 2 < 0.74 and END_AT[1] - _bh / 2 > 0.04, _bh      # above the captions
LEGEND = F.LEGEND

# things on the banks, seen from above (decoration; later stages may add theirs): (kind, x, y, w, h, rot)
BUILDINGS = [("mill", 14700, -2380, 1500, 760, -3), ("mill", 17400, -2480, 900, 520, 4),        # the pulp mills (1D)
             ("works", 21600, -2420, 1300, 700, 0), ("works", 24700, -2380, 1600, 780, 2)]      # rubber, cable works (1E)


def st_xy(ch, k):
    """centre of station k (0..5, VISITING order) of chapter ch: odd chapters left -> right, even ones right -> left"""
    col = k if ch % 2 == 1 else NCOL - 1 - k
    return col * CX, row_y(ch)


def ulabel_xy(ch):
    """chapter ch's U board (its payoff): at the END of its reach"""
    return (X_RIGHT if ch % 2 == 1 else X_LEFT), row_y(ch)


def jlabel_xy(ch):
    """chapter ch's J board (numeral, title, sub): at the START of its reach"""
    return (X_LEFT if ch % 2 == 1 else X_RIGHT), row_y(ch)


def fold_x(ch):
    """x of the bend's centre between reach ch and reach ch + 1"""
    return X_RIGHT + FOLD_DX if ch % 2 == 1 else X_LEFT - FOLD_DX


def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    film.items.remove(film.board)                          # the engine's tiled board: items.RiverBoard draws everything
    S = kit.use_look("paper")                              # dark ink on the pale pine
    kit._cur.update(ink=INK, mute=MUTE, accent=ACCENT, good=ACCENT, bad=ACCENT, panel=PAPER, rail=GHOST,
                    on_accent=(252, 246, 248), dim=LOOK["dim"], glow=0.0, shadow=False)
    for k_ in ("ink", "mute", "accent", "good", "bad", "panel", "rail", "on_accent", "dim"):
        setattr(S, k_, kit._cur[k_])
    cam = Cam(film, "long", at=0.40)                       # a hero point sits 50 % across, 40 % down

    def st(ch, k=0):
        return st_xy(ch, k)

    def along(ch, k=5):
        """unit vector of the river's flow along chapter ch's reach (right for odd, left for even)"""
        return (1.0, 0.0) if ch % 2 == 1 else (-1.0, 0.0)

    def fit(w, h, margin=0.90):
        return margin * min(kit.FW / w, SAFE * 2160.0 / h)

    def frame(t, x, y, w=SW, h=SH, zoom=None, rot=0.0, strength=0.3, radius=None, light=None):
        """Camera + light key that frames a block (centre x, y; size w x h): its centre at 42 % down (a strip of water shows
        above the raft; nothing readable below y + 760 at zoom 0.88-0.90). Returns the zoom."""
        z = zoom or fit(w, h)
        cam(t, x, y, z, rot, radius=radius or max(w, h) * 0.8, strength=strength, at=0.42, ax=0.5, light=light)
        return z

    def head(text, x, y, t, size=120, **k):
        """A station's small header line (grey, tracked)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", MUTE), track=k.pop("track", 0.07), **k))

    def note(text, x, y, t, size=96, **k):
        """A source / assumption line (84 world px Fira Condensed is the floor: about 23 px caps at the station zoom)."""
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
    board = film.add(RiverBoard(stations, ulabels, jlabels, BOARD, legend=LEGEND, buildings=BUILDINGS))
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

    # ---------------------------------------------------------------- the payoffs (U boards) and the J numerals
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
            spec = importlib.util.spec_from_file_location(f"l033_ch{ch:02d}", path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            mod.build(film, doc, ctx)
            ctx.built.append(ch)
        else:
            _placeholder(film, ctx, ch)
            ctx.missing.append(ch)

    # ---------------------------------------------------------------- the turns between chapters (owned by the scaffold)
    # In the 2.8 s pause after chapter ch: the camera follows the river to the U board (the payoff is stencilled at
    # E + 0.30), holds it (E + 0.55 .. E + 1.10), follows the bend DOWN to the next J board (one reach lower) and holds it
    # while its numeral is re-painted violet (L(next) - 0.30), then the chapter takes over.
    for ch in range(1, NROW):
        a_, b_ = t1(ch), t0(ch + 1)
        (ux, uy), (jx, jy) = ulabel_xy(ch), jlabel_xy(ch + 1)
        lift = 0.10 * 2160 / 0.62                               # the board sits at about 40 % down (above the captions)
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
        spec = importlib.util.spec_from_file_location("l033_finale", path)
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
    """No finale yet: from chapter 6's last key (line 98 ends; its 3.6 s gap_after is the lift-off), the camera lifts off
    the U6 board and pulls back until the whole river sits LEFT of the middle (its centre at END_AT, about 6-54 % across,
    above the captions); from the end screen's start (L(99) - 0.4) nothing enters the right 40 % (the dark forest edge).
    Lines 99-100 are spoken over the whole river. Replace with chapters/finale.py."""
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
