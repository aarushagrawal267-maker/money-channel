r"""L035_infosys  HOW INFOSYS STARTED WITH ₹10,000, AND WHO GOT RICH   16:9 long film (1920x1080),
THE FOLD-OUT look: the story printed and paper-engineered on ONE long concertina of cream cotton card, lying unfolded on a
graphite-blue wool felt under a warm lamp, seen from straight above. The strip runs in six long ROWS (one per chapter;
rows go DOWN; odd rows run left -> right, even rows right -> left) and turns down at the row ends with diagonal folds.
Each STATION is one concertina PANEL (5400 wide, content box 3600 x 1600, a hairline printed frame, its code printed at
the top left). At the row ends the J panel (a printed title page: numeral, title, sub; the numeral re-inked CORAL as the
chapter starts) and the U panel (a blank printed frame: the payoff is printed on it as the chapter ends). THE CHAIN (the
courier) is seven paper-doll figures holding hands (the founding team, never portraits) carried from panel to panel and
round the folds, a coral year tag over it. Ink-dark type on the card; ONE accent: CORAL. The unit: ONE DOT = ONE PERSON.

Built in stages. This file is the SCAFFOLD: it makes the Film, the look, the board (items.FoldBoard), the caption mask,
the `ctx` every chapter gets, the chain (built last from every chapter's hops), then calls chapters/ch01.py ... ch06.py
and chapters/finale.py in order. A chapter module that does not exist yet is replaced by a placeholder (camera keys along
its stations), so the film always builds and any chapter can be probed.

    READ STATE.md AND LAYOUT.md FIRST.  One chapter = one module:  chapters/chNN.py  ->  build(film, doc, ctx)

The board (world px; 4K px at zoom 1, a 16:9 frame at zoom z shows 3840/z x 2160/z; station 1A = (0, 0)):

    Row r = chapter r at y = (r - 1) * 4200 (rows go DOWN; the card is 2100 tall); panels c = 0..5 at x = c * 5400.
    Odd chapters travel RIGHT (station A at panel 0), even chapters LEFT (station A at panel 5). The J / U panels:
    x = -5400 (left) and x = 32,400 (right). Chapter n's U panel (its payoff) sits at the END of its row; chapter n+1's J
    panel sits right BELOW it, at the START of the next row. J1 sits left of station 1A. The folds lie 3750 px beyond the
    J / U columns. Between two chapters scene.py owns the camera (the TURN, in the 2.8 s pause): the payoff is printed on
    the U panel, the camera follows the fold down to the next J panel, its numeral is re-inked coral, then the chapter
    takes over. The chain goes the same way along the card.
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
from items import (ACCENT, ACCENT_DEEP, ACCENT_LT, BG, CREAM, CX, DIMTXT, EXTENT, FOLD_DX, GHOST, INK, MUTE, NCOL,  # noqa: E402
                   NROW, PAPER, RY, SW_H, SW_W, TICKET_H, TICKET_W, X_LEFT, X_RIGHT, BoardBand, Chain, Flash,
                   FoldBoard, NumeralLit, PaintMark)

# the look: a warm lamp over cream card on graphite felt (the board itself is items.FoldBoard)
LOOK = dict(LOOKS["charcoal"], bg=BG, grade=(1.04, 1.0, 0.95), grain=0.028, glow=0.05, vignette=0.40, curve=0.07,
            dim=(16, 18, 24))
SW, SH = SW_W, SW_H               # a station's content box (on its 5400-wide panel)
NST = 6                           # stations per chapter
SAFE = 0.74                       # heroes stay in the top 74 % of the frame (captions take the bottom)
LINES = {1: (1, 17), 2: (18, 34), 3: (35, 49), 4: (50, 62), 5: (63, 78), 6: (79, 97)}      # first, last line id
FINALE = (98, 99)
DOCK_DX, DOCK_DY = 1300.0, -560.0  # the chain's dock on a panel: its downstream top corner (keep it free: see LAYOUT.md)


def row_y(ch):
    return (ch - 1) * RY


BOARD = EXTENT                                             # the world (FoldBoard's felt rect)
B_CX, B_CY = (BOARD[0] + BOARD[2]) / 2, (BOARD[1] + BOARD[3]) / 2
B_W, B_H = BOARD[2] - BOARD[0], BOARD[3] - BOARD[1]
END_AT = (0.30, 0.39)                                      # where the world's centre sits in the final frame
Z_END = 0.47 * kit.FW / B_W                                # the final zoom: the whole world in the left 54 % of the frame
CAM_END = (B_CX + (0.5 - END_AT[0]) * kit.FW / Z_END, B_CY + (0.5 - END_AT[1]) * 2160.0 / Z_END)
P_END = (B_CX + (0.60 - END_AT[0]) * kit.FW / Z_END, B_CY)  # the point 60 % across (nothing to its right in the end screen)
_bw, _bh = B_W * Z_END / kit.FW, B_H * Z_END / 2160.0
assert END_AT[0] + _bw / 2 < 0.56 and END_AT[0] - _bw / 2 > 0.04, _bw      # the world: 6 %..54 % across
assert END_AT[1] + _bh / 2 < 0.74 and END_AT[1] - _bh / 2 > 0.04, _bh      # above the captions
LEGEND = F.LEGEND


def st_xy(ch, k):
    """centre of station k (0..5, VISITING order) of chapter ch: odd chapters left -> right, even ones right -> left"""
    col = k if ch % 2 == 1 else NCOL - 1 - k
    return col * CX, row_y(ch)


def ulabel_xy(ch):
    """chapter ch's U panel (its payoff): at the END of its row"""
    return (X_RIGHT if ch % 2 == 1 else X_LEFT), row_y(ch)


def jlabel_xy(ch):
    """chapter ch's J panel (numeral, title, sub): at the START of its row"""
    return (X_LEFT if ch % 2 == 1 else X_RIGHT), row_y(ch)


def fold_x(ch):
    """x of the card's fold between row ch and row ch + 1"""
    return X_RIGHT + FOLD_DX if ch % 2 == 1 else X_LEFT - FOLD_DX


def dock_xy(ch, k):
    """where the chain waits on station k of chapter ch: the panel's downstream top corner"""
    x, y = st_xy(ch, k)
    d = 1 if ch % 2 == 1 else -1
    return x + d * DOCK_DX, y + DOCK_DY


def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    film.items.remove(film.board)                          # the engine's tiled board: items.FoldBoard draws everything
    S = kit.use_look("paper")                              # dark ink on the card
    kit._cur.update(ink=INK, mute=MUTE, accent=ACCENT, good=ACCENT, bad=ACCENT, panel=PAPER, rail=GHOST,
                    on_accent=(255, 248, 240), dim=LOOK["dim"], glow=0.0, shadow=False)
    for k_ in ("ink", "mute", "accent", "good", "bad", "panel", "rail", "on_accent", "dim"):
        setattr(S, k_, kit._cur[k_])
    cam = Cam(film, "long", at=0.40)                       # a hero point sits 50 % across, 40 % down

    def st(ch, k=0):
        return st_xy(ch, k)

    def along(ch, k=5):
        """unit vector of the story's direction along chapter ch's row (right for odd, left for even)"""
        return (1.0, 0.0) if ch % 2 == 1 else (-1.0, 0.0)

    def fit(w, h, margin=0.90):
        return margin * min(kit.FW / w, SAFE * 2160.0 / h)

    def frame(t, x, y, w=SW, h=SH, zoom=None, rot=0.0, strength=0.3, radius=None, light=None):
        """Camera + light key that frames a block (centre x, y; size w x h): its centre at 42 % down (nothing readable
        below y + 760 at zoom 0.88-0.90). Returns the zoom."""
        z = zoom or fit(w, h)
        cam(t, x, y, z, rot, radius=radius or max(w, h) * 0.8, strength=strength, at=0.42, ax=0.5, light=light)
        return z

    def head(text, x, y, t, size=110, **k):
        """A station's small header line (grey, tracked)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", MUTE), track=k.pop("track", 0.07), **k))

    def note(text, x, y, t, size=84, **k):
        """A source / assumption line (76 world px Plex Condensed is the floor: about 21 px caps at the station zoom)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", MUTE), track=k.pop("track", 0.04), **k))

    def Land(x, y, size, value, t, **k):
        """A FACT that lands at once on its word: no roll (start = value), so no frame ever shows a passing number.
        Before t it shows breathing question marks if spin_from= is given. Returns the Num (add it)."""
        return Num(x, y, size, value, t, dur=0.01, start=value, **k)

    def t0(ch):
        return L(LINES[ch][0])

    def t1(ch):
        return E(LINES[ch][1])

    hops = {}                                              # (ch, k) -> the time the chain lands on that station's dock

    def hop(ch, k, t_arrive, dur=1.1):
        """register the chain's arrival on station k of chapter ch at t_arrive (it leaves the previous dock dur
        earlier). Every chapter calls this once per station it uses (placeholders do it for themselves)."""
        hops[(ch, k)] = (t_arrive, dur)

    # ---------------------------------------------------------------- the board
    stations = [(*st(ch, k), f"{ch}{'ABCDEF'[k]}") for ch in range(1, NROW + 1) for k in range(NST)]
    ulabels = [(*ulabel_xy(ch), f"U{ch}") for ch in range(1, NROW + 1)]
    jlabels = [(*jlabel_xy(ch), F.CHAPTERS[ch][0], F.CHAPTERS[ch][1], F.CHAPTERS[ch][2], f"J{ch}") for ch in range(1, NROW + 1)]
    board = film.add(FoldBoard(stations, ulabels, jlabels, BOARD, legend=LEGEND))
    board.film = film

    ctx = types.SimpleNamespace(
        film=film, doc=doc, T=T, L=L, E=E, W=W, S=S, F=F, cam=cam, frame=frame, fit=fit, st=st, ulabel=ulabel_xy,
        jlabel=jlabel_xy, along=along, row_y=row_y, fold_x=fold_x, dock=dock_xy, hop=hop, hops=hops, tags=[],
        courier_from=None, head=head, note=note, Land=Land, t0=t0, t1=t1,
        add=film.add, INK=INK, MUTE=MUTE, ACCENT=ACCENT, ACCENT_DEEP=ACCENT_DEEP, ACCENT_LT=ACCENT_LT, GHOST=GHOST,
        DIMTXT=DIMTXT, CREAM=CREAM, PAPER=PAPER, SW=SW, SH=SH, NST=NST, SAFE=SAFE, LINES=LINES, FINALE=FINALE,
        BOARD=BOARD, B_CX=B_CX, B_CY=B_CY, P_END=P_END, Z_END=Z_END, CAM_END=CAM_END, END_AT=END_AT, board=board,
        t_final=E(LINES[6][1]) + 0.1, marks={}, built=[], missing=[], extra_keys=[],
        chain_counts=[], chain_away=[])        # (stage 2) items.Chain(counts=, away=): the chain splits / grows

    # ---------------------------------------------------------------- the caption mask: the plain board over the bottom 20 %
    ctx.band = film.add(BoardBand(film, board, top=0.80, soft=0.03))

    # ---------------------------------------------------------------- the payoffs (U panels) and the J numerals
    for ch in range(1, NROW + 1):
        ux, uy = ulabel_xy(ch)
        kick, line, acc = F.PAYOFF[ch]
        t_h = t1(ch) + 0.30 if ch < NROW else ctx.t_final
        ctx.marks[ch] = film.add(PaintMark(ux, uy, t_h, kicker=kick, line=line, accent=acc))
        ctx.marks[ch].tack = film.add(Flash(ux, uy, TICKET_W - 120, TICKET_H - 120, t_h, flash=0.14))
    for ch in range(2, NROW + 1):
        jx, jy = jlabel_xy(ch)
        film.add(NumeralLit(jx, jy, t0(ch) - 0.30, F.CHAPTERS[ch][0]))
        film.add(Flash(jx, jy, TICKET_W, TICKET_H, t0(ch) - 0.30, sfx=False, shake=False, flash=0.08))
    film.add(NumeralLit(*jlabel_xy(1), -1.0, F.CHAPTERS[1][0], sfx=False))         # J1 is inked from the start

    # ---------------------------------------------------------------- chapters
    for ch in range(1, NROW + 1):
        path = HERE / "chapters" / f"ch{ch:02d}.py"
        if path.exists():
            spec = importlib.util.spec_from_file_location(f"l035_ch{ch:02d}", path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            mod.build(film, doc, ctx)
            ctx.built.append(ch)
        else:
            _placeholder(film, ctx, ch)
            ctx.missing.append(ch)

    # ---------------------------------------------------------------- the turns between chapters (owned by the scaffold)
    # In the 2.8 s pause after chapter ch: the camera follows the card to the U panel (the payoff is printed at E + 0.30),
    # holds it (E + 0.55 .. E + 1.10), follows the fold DOWN to the next J panel (one row lower) and holds it while its
    # numeral is re-inked coral (L(next) - 0.30), then the chapter takes over.
    turn_keys = []
    for ch in range(1, NROW):
        a_, b_ = t1(ch), t0(ch + 1)
        (ux, uy), (jx, jy) = ulabel_xy(ch), jlabel_xy(ch + 1)
        lift = 0.10 * 2160 / 0.62                               # the panel sits at about 40 % down (above the captions)
        dy = jy - uy
        film.cam(a_ + 0.55, ux, uy - 0.03 * dy + lift, 0.62, 0.0)
        film.focus(a_ + 0.55, ux, uy, 3600, 0.24)
        film.cam(a_ + 1.10, ux, uy - 0.01 * dy + lift, 0.63, 0.0)
        film.focus(a_ + 1.10, ux, uy, 3600, 0.24)
        d_ = 1 if ch % 2 == 1 else -1                           # down the fold: the camera swings toward it (no empty felt)
        tm = (a_ + 1.10 + b_ - 0.45) / 2
        film.cam(tm, ux + d_ * 2100, (uy + jy) / 2 + lift * 0.5, 0.50, 0.0)
        film.focus(tm, ux + d_ * 2100, (uy + jy) / 2, 6000, 0.18)
        film.cam(b_ - 0.45, jx, jy + lift, 0.60, 0.0)
        film.focus(b_ - 0.45, jx, jy, 3600, 0.24)
        film.cam(b_ - 0.10, jx, jy + lift, 0.61, 0.0)
        film.focus(b_ - 0.10, jx, jy, 3600, 0.24)
        assert ctx.marks[ch].t_in < a_ + 0.55 and b_ - 0.45 > a_ + 1.10 + 0.5, (ch, a_, b_)
        # the chain: off the last panel, along the card past the U panel, down the fold, past the J panel
        d = 1 if ch % 2 == 1 else -1
        fx = fold_x(ch)
        bx = ux + d * 2000                                       # on the card, beyond the U / J frames
        by_u, by_j = uy - 760, jy - 760                          # along the card's top margin
        turn_keys.append((ch, [(a_ + 0.15, *dock_xy(ch, 5)), (a_ + 0.95, bx, by_u), (a_ + 1.35, fx, by_u),
                               (b_ - 0.85, fx, by_j), (b_ - 0.40, bx, by_j), (b_ - 0.10, bx, by_j)]))

    path = HERE / "chapters" / "finale.py"
    if path.exists():
        spec = importlib.util.spec_from_file_location("l035_finale", path)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        mod.build(film, doc, ctx)
    else:
        _placeholder_finale(film, ctx)

    # ---------------------------------------------------------------- the chain (THE FOUNDING TEAM), from every chapter's hops
    keys = []
    if ctx.courier_from is not None:
        t_start, k_start = ctx.courier_from                    # (t, (ch, k)): when and where the chain first appears
        keys.append((t_start - 0.01, *dock_xy(*k_start)))
        prev = k_start
        for ch in range(1, NROW + 1):
            for k in range(NST):
                if (ch, k) not in hops or (ch, k) == k_start or hops[(ch, k)][0] <= t_start:
                    continue
                ta, dur = hops[(ch, k)]
                if prev is not None and prev[0] != ch:          # a turn lies between: the scaffold's path round the fold
                    for (tc, ks) in turn_keys:
                        if tc == prev[0]:
                            keys.extend(ks)
                    keys.append((ta, *dock_xy(ch, k)))
                else:
                    keys.append((ta - dur, *keys[-1][1:3]))
                    keys.append((ta, *dock_xy(ch, k)))
                prev = (ch, k)
        keys.extend(ctx.extra_keys)
        keys = sorted(keys)
        ctx.courier = film.add(Chain(keys, ctx.tags, n=7, H=230.0, t_in=t_start, counts=ctx.chain_counts,
                                     away=ctx.chain_away))
    film.fade_in = 0.0                                     # frame 0 is the hook
    film.fade_out = 0.6
    film.ctx = ctx
    return film


def _placeholder(film, ctx, ch):
    """A chapter that is not built yet: the camera visits its six stations in turn over its line range; the chain hops
    with it."""
    lo, hi = ctx.LINES[ch]
    a, b = ctx.t0(ch) + 0.55, ctx.t1(ch) - 0.15
    for k in range(ctx.NST):
        x, y = ctx.st(ch, k)
        film.add(Txt(f"CHAPTER {ch}  ·  STATION {ch}{'ABCDEF'[k]}  ·  LINES {lo}–{hi}  ·  TO BUILD", x, y, 150,
                     ctx.t0(ch) - 1.0, rgb=ctx.MUTE, max_w=3000))
        tk = a + (b - a) * k / (ctx.NST - 1)
        ctx.frame(tk, x, y, strength=0.2)
        ctx.hop(ch, k, tk - 0.05)


def _placeholder_finale(film, ctx):
    """No finale yet: from chapter 6's last key (line 97 ends; its 3.6 s gap_after is the lift-off), the camera lifts
    off the U6 panel and pulls back until the whole world sits LEFT of the middle (its centre at END_AT, about 6-54 %
    across, above the captions); from the end screen's start (L(98) - 0.4) nothing enters the right 40 % (the dark beyond
    the felt). Lines 98-99 are spoken over the whole world. Replace with chapters/finale.py."""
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
