r"""L039_rupee_vs_dollar  WHY DOES THE RUPEE KEEP FALLING? AND IS A WEAKER RUPEE BAD?   16:9 long film (1920x1080),
THE GADDI look: the floor of an old Indian exchange house seen from straight above in late-afternoon light; white cotton
gaddis (floor mattresses, tufted) in six long runs (one per chapter; rows go DOWN; odd rows run left -> right, even rows
right -> left), white bolsters along the top of each run, strips of dark polished sheesham between the runs (under the
burned captions), low writing desks, brass trays, tied ledgers and cash boxes between the stations, an engraved brass
plaque at each row's end, warm light through a carved jaali window drifting across the cotton.
THE UNIT: ONE COIN = ₹1; a RATE is a ROW of coins in a wooden groove beside a brass rule (the rupees one US dollar cost).
Stations are built from physical objects that move and change (coin rows that grow, a thread that ties the rate and
snaps, a brass bar that shortens, tied ledgers, a crate of gold, week slips); cream paper slips for labels and sources
only; ink printed on the cotton for headings and figures. ONE accent: PEACOCK.

Built in stages. This file is the SCAFFOLD: it makes the Film, the look, the board (items.GaddiBoard), the jaali light,
the caption mask, the `ctx` every chapter gets, then calls chapters/ch01.py ... ch06.py and chapters/finale.py in order.
A chapter module that does not exist yet is replaced by a placeholder (camera keys along its stations), so the film always
builds and any chapter can be probed.

    READ STATE.md AND LAYOUT.md FIRST.  One chapter = one module:  chapters/chNN.py  ->  build(film, doc, ctx)

The board (world px; 4K px at zoom 1, a 16:9 frame at zoom z shows 3840/z x 2160/z; station 1A = (0, 0)):
    Row r = chapter r at y = (r - 1) * 3000. A station's content box is 3660 x 1580 centred on it (x +- 1830,
    y - 800 .. y + 780); its run's cotton ends at y + 960 and the sheesham strip below it (the bottom of the frame at the
    station zoom, under the captions) runs to the next run's top at y + 1850. Stations c = 0..5 at x = c * 5400; props
    half-way between. Odd chapters travel RIGHT (station A at x = 0), even chapters LEFT (station A at x = 27,000). The J
    plaques (chapter titles) and U plaques (the payoff engraved as the chapter ends) lie in the end bays at x = -5400 and
    x = 32,400: chapter n's U plaque at the END of its row, chapter n+1's J plaque right BELOW it at the START of the next
    row. Between two chapters scene.py owns the camera (the TURN, in the 2.8 s pause): the payoff is engraved on the U
    plaque, the camera glides down across the sheesham strip to the next J plaque, its numeral is filled with peacock
    enamel, then the chapter takes over.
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
from items import (ACC, ACC_DK, ACC_LT, BG, BRASS, CARD, COIN, CX, EXTENT, FINK, FMUTE, GHOST, INK, MUTE, NCOL,  # noqa: E402
                   NROW, PLATE_H, PLATE_W, RY, SW_H, SW_W, X_LEFT, X_RIGHT, BoardBand, Disclaimer, Flash, GaddiBoard,
                   JaaliLight, NumeralLit, PayoffPlate, wood_y)

# the look: white cotton in late-afternoon light (a LIGHT look: dark ink, no glow, a warm grade)
LOOK = dict(LOOKS["studio"], bg=BG, grade=(1.04, 1.0, 0.95), grain=0.020, glow=0.0, vignette=0.32, curve=0.05,
            dim=(150, 140, 126))
SW, SH = SW_W, SW_H               # a station's content box
NST = 6                           # stations per chapter
SAFE = 0.74                       # heroes stay in the top 74 % of the frame (captions take the bottom)
LINES = {1: (1, 24), 2: (25, 37), 3: (38, 51), 4: (52, 67), 5: (68, 80), 6: (81, 95)}      # first, last line id
FINALE = (96, 97)


def row_y(ch):
    return (ch - 1) * RY


BOARD = EXTENT
B_CX, B_CY = (BOARD[0] + BOARD[2]) / 2, (BOARD[1] + BOARD[3]) / 2
B_W, B_H = BOARD[2] - BOARD[0], BOARD[3] - BOARD[1]
END_AT = (0.30, 0.38)                                      # where the world's centre sits in the final frame
Z_END = 0.47 * kit.FW / B_W                                # the final zoom: the whole room in the left 54 % of the frame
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
    """chapter ch's U plaque (its payoff): at the END of its row"""
    return (X_RIGHT if ch % 2 == 1 else X_LEFT), row_y(ch)


def jlabel_xy(ch):
    """chapter ch's J plaque (numeral, title, sub): at the START of its row"""
    return (X_LEFT if ch % 2 == 1 else X_RIGHT), row_y(ch)


def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    film.items.remove(film.board)                          # the engine's tiled board: items.GaddiBoard draws everything
    S = kit.use_look("studio")                             # dark ink on the cotton
    kit._cur.update(ink=FINK, mute=FMUTE, accent=ACC, good=ACC, bad=ACC, panel=CARD, rail=GHOST,
                    on_accent=(250, 246, 236), dim=LOOK["dim"], glow=0.0, shadow=False)
    for k_ in ("ink", "mute", "accent", "good", "bad", "panel", "rail", "on_accent", "dim"):
        setattr(S, k_, kit._cur[k_])
    cam = Cam(film, "long", at=0.40)                       # a hero point sits 50 % across, 40 % down

    def st(ch, k=0):
        return st_xy(ch, k)

    def along(ch, k=5):
        return (1.0, 0.0) if ch % 2 == 1 else (-1.0, 0.0)

    def fit(w, h, margin=0.90):
        return margin * min(kit.FW / w, SAFE * 2160.0 / h)

    def frame(t, x, y, w=SW, h=SH, zoom=None, rot=0.0, strength=0.22, radius=None, light=None):
        """Camera + light key that frames a block (centre x, y; size w x h): its centre at 42 % down. Returns the zoom."""
        z = zoom or fit(w, h)
        cam(t, x, y, z, rot, radius=radius or max(w, h) * 0.8, strength=strength, at=0.42, ax=0.5, light=light)
        return z

    def head(text, x, y, t, size=118, **k):
        """A station's heading, printed on the cotton (dark ink, tracked)."""
        from items import Ink
        return film.add(Ink(text, x, y, size, t, rgb=k.pop("rgb", FINK), track=k.pop("track", 0.04), **k))

    def note(text, x, y, t, size=80, **k):
        """A source / assumption line, small, on the cotton (Martel Sans; 74 world px is the floor at the hold zoom)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", FMUTE), font=k.pop("font", "condb"),
                            track=k.pop("track", 0.03), **k))

    def Land(x, y, size, value, t, **k):
        """A FACT that lands at once on its word: no roll (start = value), so no frame ever shows a passing number.
        Before t it shows breathing question marks if spin_from= is given. Returns the Num (add it)."""
        k.setdefault("font", "fig")
        return Num(x, y, size, value, t, dur=0.01, start=value, **k)

    def t0(ch):
        return L(LINES[ch][0])

    def t1(ch):
        return E(LINES[ch][1])

    # ---------------------------------------------------------------- the board
    stations = [(*st(ch, k), f"{ch}{'ABCDEF'[k]}") for ch in range(1, NROW + 1) for k in range(NST)]
    ulabels = [(*ulabel_xy(ch), f"U{ch}") for ch in range(1, NROW + 1)]
    jlabels = [(*jlabel_xy(ch), F.CHAPTERS[ch][0], F.CHAPTERS[ch][1], F.CHAPTERS[ch][2], f"J{ch}") for ch in range(1, NROW + 1)]
    board = film.add(GaddiBoard(stations, ulabels, jlabels, BOARD, legend=LEGEND))
    board.film = film
    film.add(JaaliLight(BOARD))

    ctx = types.SimpleNamespace(
        film=film, doc=doc, T=T, L=L, E=E, W=W, S=S, F=F, cam=cam, frame=frame, fit=fit, st=st, ulabel=ulabel_xy,
        jlabel=jlabel_xy, along=along, row_y=row_y, wood_y=wood_y, head=head, note=note, Land=Land, t0=t0,
        t1=t1, add=film.add, INK=INK, MUTE=MUTE, FINK=FINK, FMUTE=FMUTE, ACC=ACC, ACC_DK=ACC_DK, ACC_LT=ACC_LT,
        GHOST=GHOST, CARD=CARD, BRASS=BRASS, COIN=COIN, SW=SW, SH=SH, NST=NST, SAFE=SAFE,
        LINES=LINES, FINALE=FINALE, BOARD=BOARD, B_CX=B_CX, B_CY=B_CY, P_END=P_END, Z_END=Z_END, CAM_END=CAM_END,
        END_AT=END_AT, board=board, t_final=E(LINES[6][1]) + 0.1, marks={}, built=[], missing=[], loops=[], rates={})

    # ---------------------------------------------------------------- the caption mask: the plain board over the bottom 20 %
    ctx.band = film.add(BoardBand(film, board, top=0.80, soft=0.03))
    # ---------------------------------------------------------------- the honesty line (fixed in the frame): hidden; the
    # chapters print F.NOT_ADVICE in the world where needed. Stage 4 decides for VI / the finale.
    ctx.disclaimer = film.add(Disclaimer(F.NOT_ADVICE, 1e9))

    # ---------------------------------------------------------------- the payoffs (U plaques) and the J numerals
    payoff = dict(F.PAYOFF)
    payoff.update(getattr(F, "PAYOFF_OVERRIDE", {}))
    for ch in range(1, NROW + 1):
        ux, uy = ulabel_xy(ch)
        kick, line, acc = payoff[ch]
        t_h = t1(ch) + 0.30 if ch < NROW else ctx.t_final
        ctx.marks[ch] = film.add(PayoffPlate(ux, uy, t_h, kicker=kick, line=line, accent=acc))
        ctx.marks[ch].tack = film.add(Flash(ux, uy - 80, PLATE_W - 120, PLATE_H - 120, t_h, flash=0.14))
    for ch in range(2, NROW + 1):
        jx, jy = jlabel_xy(ch)
        film.add(NumeralLit(jx, jy, t0(ch) - 0.30, F.CHAPTERS[ch][0]))
        film.add(Flash(jx, jy - 80, PLATE_W, PLATE_H, t0(ch) - 0.30, sfx=False, shake=False, flash=0.08))
    film.add(NumeralLit(*jlabel_xy(1), -1.0, F.CHAPTERS[1][0], sfx=False))         # J1 is enamelled from the start

    # ---------------------------------------------------------------- chapters
    for ch in range(1, NROW + 1):
        path = HERE / "chapters" / f"ch{ch:02d}.py"
        if path.exists():
            spec = importlib.util.spec_from_file_location(f"l039_ch{ch:02d}", path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            mod.build(film, doc, ctx)
            ctx.built.append(ch)
        else:
            _placeholder(film, ctx, ch)
            ctx.missing.append(ch)

    # ---------------------------------------------------------------- the turns between chapters (owned by the scaffold)
    # In the 2.8 s pause after chapter ch: the camera glides to the U plaque (the payoff is engraved at E + 0.30), holds it
    # (E + 0.55 .. E + 1.10), glides DOWN across the sheesham strip to the next J plaque (one row lower) and holds it
    # while its numeral is enamelled peacock (L(next) - 0.30), then the chapter takes over.
    for ch in range(1, NROW):
        a_, b_ = t1(ch), t0(ch + 1)
        (ux, uy), (jx, jy) = ulabel_xy(ch), jlabel_xy(ch + 1)
        lift = 0.10 * 2160 / 0.62                               # the plaque sits at about 40 % down (above the captions)
        film.cam(a_ + 0.55, ux, uy - 80 + lift, 0.62, 0.0)
        film.focus(a_ + 0.55, ux, uy - 80, 3600, 0.20)
        film.cam(a_ + 1.10, ux, uy - 80 + 0.01 * RY + lift, 0.63, 0.0)
        film.focus(a_ + 1.10, ux, uy - 80, 3600, 0.20)
        tm = (a_ + 1.10 + b_ - 0.45) / 2
        film.cam(tm, ux, wood_y(ch) + lift * 0.4, 0.46, 0.0)
        film.focus(tm, ux, wood_y(ch), 6000, 0.12)
        film.cam(b_ - 0.45, jx, jy - 80 + lift, 0.60, 0.0)
        film.focus(b_ - 0.45, jx, jy - 80, 3600, 0.20)
        film.cam(b_ - 0.10, jx, jy - 80 + lift, 0.61, 0.0)
        film.focus(b_ - 0.10, jx, jy - 80, 3600, 0.20)
        assert ctx.marks[ch].t_in < a_ + 0.55 and b_ - 0.45 > a_ + 1.10 + 0.5, (ch, a_, b_)

    path = HERE / "chapters" / "finale.py"
    if path.exists():
        spec = importlib.util.spec_from_file_location("l039_finale", path)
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
        film.add(Txt(f"CHAPTER {ch}  ·  STATION {ch}{'ABCDEF'[k]}  ·  LINES {lo}–{hi}  ·  TO BUILD", x, y, 140,
                     ctx.t0(ch) - 1.0, rgb=ctx.FMUTE, max_w=3000))
        tk = a + (b - a) * k / (ctx.NST - 1)
        ctx.frame(tk, x, y, strength=0.15)


def _placeholder_finale(film, ctx):
    """No finale yet: from chapter 6's last key (line 95 ends; its 3.0 s gap_after is the lift-off), the camera lifts off
    the U6 plaque and pulls back until the whole room sits LEFT of the middle (its centre at END_AT, about 6-54 % across,
    above the captions); from the end screen's start (L(96) - 0.4) nothing enters the right 40 %. Lines 96-97 are spoken
    over the whole room. Replace with chapters/finale.py."""
    zf = ctx.Z_END
    x6, y6 = ctx.ulabel(6)
    t_a = ctx.t_final - 0.05
    t_b = ctx.L(ctx.FINALE[0]) - 0.45
    film.cam(t_a, x6, y6 + 60, 0.62, 0.0); film.focus(t_a, x6, y6, 3600, 0.12)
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
