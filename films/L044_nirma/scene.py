r"""L044_nirma  NIRMA SUCCESS STORY: FROM A BICYCLE TO SODA ASH AND CEMENT   16:9 long film (1920x1080),
THE SALT WORKS AT NOON look: a Gujarat salt works and soda-ash yard seen from straight above at hot noon; six long drained
crystalliser pans of white salt crust (the crust cracked into polygons), one pan row per chapter (rows go DOWN; odd rows run
left -> right, even rows right -> left), edged by raked clay bunds; a grey-green brine canal between the rows, under the burned
captions; at each row's end a plank footbridge over the canal beside a diesel brine pump on a brick plinth (the turn crosses
it); white salt heaps with short noon shadows, wooden rakes, bamboo baskets, plain steel drums, a wheelbarrow between the
stations; a white enamel tin board (J: the chapter) at each row's start and another (U: the payoff, painted on) at its end.
THE UNITS: 1 POUCH = 1 KILO (every price is for one kilo) and, from stage 2, 1 PAN = ₹100 CRORE OF SALES A YEAR. Prices are teak
troughs filled with white powder on ONE linear axis per chart. Drawn packs are generic (plain pouches / cartons, typed tags).
ONE accent: BRINE ROSE (the key figure, the mark, the lit numeral, the painted question). Type: dark bitumen ink on the salt.

Built in stages. This file is the SCAFFOLD: it makes the Film, the look, the board (items.SaltWorksBoard), the noon light, the
caption mask, the `ctx` every chapter gets, then calls chapters/ch01.py ... ch06.py and chapters/finale.py in order. A chapter
module that does not exist yet is replaced by a placeholder (camera keys along its stations), so the film always builds and any
chapter can be probed.

    READ STATE.md AND LAYOUT.md FIRST.  One chapter = one module:  chapters/chNN.py  ->  build(film, doc, ctx)

The board (world px; 4K px at zoom 1, a 16:9 frame at zoom z shows 3840/z x 2160/z; station 1A = (0, 0)):
    Row r = chapter r at y = (r - 1) * 3000. A station's content box is 3660 x 1580 centred on it (x +- 1830,
    y - 800 .. y + 780); its pan's salt floor ends at y + 960 and the canal below it (under the captions at the station zoom)
    runs to the next pan row at y + 1850. Stations c = 0..5 at x = c * 5400; props half-way between. Odd chapters travel
    RIGHT (station A at x = 0), even chapters LEFT (station A at x = 27,000).
    The J tin boards (chapter titles) and U tin boards (the payoff, painted on as the chapter ends) lie in the end bays at
    x = -5400 and x = 32,400: chapter n's U board at the END of its row, chapter n+1's J board right BELOW it at the START of
    the next row, the footbridge and pump between them. Between two chapters scene.py owns the camera (the TURN, in the 2.8 s
    pause): the payoff is painted on, the camera glides over the footbridge to the next J board, its numeral turns rose,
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
from items import (ACC, ACC_DK, ACC_LT, BG, CARD, CX, EXTENT, FINK, FMUTE, GHOST, GRAIN, INK, JUTE, MUTE, NCOL, ON_ACC,  # noqa: E402
                   NROW, PLATE_H, PLATE_W, RY, SW_H, SW_W, X_LEFT, X_RIGHT, BoardBand, Disclaimer, Flash, NoonLight,
                   NumeralLit, PayoffBoard, SaltWorksBoard, wood_y)

# the look: a salt works at noon (a LIGHT look: dark ink on white salt, rose marks; fade_out 0, Veil not Shade)
LOOK = dict(LOOKS["studio"], bg=BG, grade=(1.01, 1.0, 0.985), grain=0.012, glow=0.04, vignette=0.30, curve=0.08,
            dim=(112, 98, 84))
SW, SH = SW_W, SW_H               # a station's content box
NST = 6                           # stations per chapter
SAFE = 0.74                       # heroes stay in the top 74 % of the frame (captions take the bottom)
LINES = {1: (1, 22), 2: (23, 34), 3: (35, 47), 4: (48, 60), 5: (61, 75), 6: (76, 91)}      # first, last line id
FINALE = (92, 94)


def row_y(ch):
    return (ch - 1) * RY


BOARD = EXTENT
B_CX, B_CY = (BOARD[0] + BOARD[2]) / 2, (BOARD[1] + BOARD[3]) / 2
B_W, B_H = BOARD[2] - BOARD[0], BOARD[3] - BOARD[1]
END_AT = (0.30, 0.38)                                      # where the world's centre sits in the final frame
Z_END = 0.47 * kit.FW / B_W                                # the final zoom: the whole salt works in the left 54 % of the frame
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
    """chapter ch's U tin board (its payoff): at the END of its row"""
    return (X_RIGHT if ch % 2 == 1 else X_LEFT), row_y(ch)


def jlabel_xy(ch):
    """chapter ch's J tin board (numeral, title, sub): at the START of its row"""
    return (X_LEFT if ch % 2 == 1 else X_RIGHT), row_y(ch)


def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    film.items.remove(film.board)                          # the engine's tiled board: items.SaltWorksBoard draws everything
    S = kit.use_look("studio")                             # dark ink on the white salt
    kit._cur.update(ink=INK, mute=MUTE, accent=ACC, good=GRAIN, bad=ACC, panel=CARD, rail=GHOST,
                    on_accent=ON_ACC, dim=LOOK["dim"], glow=0.0, shadow=False)
    for k_ in ("ink", "mute", "accent", "good", "bad", "panel", "rail", "on_accent", "dim"):
        setattr(S, k_, kit._cur[k_])
    cam = Cam(film, "long", at=0.40)                       # a hero point sits 50 % across, 40 % down

    def st(ch, k=0):
        return st_xy(ch, k)

    def along(ch, k=5):
        return (1.0, 0.0) if ch % 2 == 1 else (-1.0, 0.0)

    def fit(w, h, margin=0.90):
        return margin * min(kit.FW / w, SAFE * 2160.0 / h)

    def frame(t, x, y, w=SW, h=SH, zoom=None, rot=0.0, strength=0.18, radius=None, light=None):
        """Camera + light key that frames a block (centre x, y; size w x h): its centre at 42 % down. Returns the zoom."""
        z = zoom or fit(w, h)
        cam(t, x, y, z, rot, radius=radius or max(w, h) * 0.8, strength=strength, at=0.42, ax=0.5, light=light)
        return z

    def head(text, x, y, t, size=110, **k):
        """A station's heading, painted on the salt."""
        from items import Inlay
        return film.add(Inlay(text, x, y, size, t, rgb=k.pop("rgb", INK), track=k.pop("track", 0.04), **k))

    def note(text, x, y, t, size=80, **k):
        """A source / assumption line, small (Jaldi Bold; 74 world px is the floor at the hold zoom)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", MUTE), font=k.pop("font", "condb"),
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
    board = film.add(SaltWorksBoard(stations, ulabels, jlabels, BOARD, legend=LEGEND))
    board.film = film
    film.add(NoonLight(BOARD))

    ctx = types.SimpleNamespace(
        film=film, doc=doc, T=T, L=L, E=E, W=W, S=S, F=F, cam=cam, frame=frame, fit=fit, st=st, ulabel=ulabel_xy,
        jlabel=jlabel_xy, along=along, row_y=row_y, wood_y=wood_y, head=head, note=note, Land=Land, t0=t0,
        t1=t1, add=film.add, INK=INK, MUTE=MUTE, FINK=FINK, FMUTE=FMUTE, ACC=ACC, ACC_DK=ACC_DK, ACC_LT=ACC_LT,
        GHOST=GHOST, CARD=CARD, GRAIN=GRAIN, JUTE=JUTE, ON_ACC=ON_ACC, SW=SW, SH=SH, NST=NST, SAFE=SAFE,
        LINES=LINES, FINALE=FINALE, BOARD=BOARD, B_CX=B_CX, B_CY=B_CY, P_END=P_END, Z_END=Z_END, CAM_END=CAM_END,
        END_AT=END_AT, board=board, t_final=E(LINES[6][1]) + 0.1, marks={}, built=[], missing=[], loops=[], hook={})

    # ---------------------------------------------------------------- the caption mask: the plain board over the bottom 20 %
    ctx.band = film.add(BoardBand(film, board, top=0.80, soft=0.03))
    # ---------------------------------------------------------------- the honesty line (fixed in the frame): FOR EDUCATION
    # ONLY · NOT FINANCIAL ADVICE from the start of chapter I proper (line 14, "First, the market ...") to the finale's start,
    # top right inside the top 5 % (no station content sits there). It is OFF for the end screen. Stage 4 decides on the
    # finale (closing rows in the world, left of 54 %).
    ctx.disclaimer = film.add(Disclaimer(F.EDUCATION, L(14), t_out=ctx.t_final))

    # ---------------------------------------------------------------- the payoffs (U tin boards) and the J numerals
    payoff = dict(F.PAYOFF)
    payoff.update(getattr(F, "PAYOFF_OVERRIDE", {}))
    for ch in range(1, NROW + 1):
        ux, uy = ulabel_xy(ch)
        kick, line, acc = payoff[ch]
        # (stage 4, continuity) painted from E(last) - 1.60 while the camera is still on station F (the board off frame),
        # so all three lines and the underline are whole before the camera turns to it (it lands at E + 0.55): no figure
        # is ever seen typed letter by letter (stages 1-3 painted from E - 0.20: the third line was still being written)
        t_h = t1(ch) - 1.60 if ch < NROW else ctx.t_final
        ctx.marks[ch] = film.add(PayoffBoard(ux, uy, t_h, kick, line, acc))
        ctx.marks[ch].tack = film.add(Flash(ux, uy - 80, PLATE_W - 120, PLATE_H - 120, t1(ch) + 1.00 if ch < NROW else t_h + 0.8,
                                            flash=0.12, shake=False))
    for ch in range(2, NROW + 1):
        jx, jy = jlabel_xy(ch)
        film.add(NumeralLit(jx, jy, t0(ch) - 0.30, F.CHAPTERS[ch][0]))
        film.add(Flash(jx, jy - 80, PLATE_W, PLATE_H, t0(ch) - 0.30, sfx=False, shake=False, flash=0.08))
    film.add(NumeralLit(*jlabel_xy(1), -1.0, F.CHAPTERS[1][0], sfx=False))         # J1 is lit from the start

    # ---------------------------------------------------------------- chapters
    for ch in range(1, NROW + 1):
        path = HERE / "chapters" / f"ch{ch:02d}.py"
        if path.exists():
            spec = importlib.util.spec_from_file_location(f"l044_ch{ch:02d}", path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            mod.build(film, doc, ctx)
            ctx.built.append(ch)
        else:
            _placeholder(film, ctx, ch)
            ctx.missing.append(ch)

    # ---------------------------------------------------------------- the turns between chapters (owned by the scaffold)
    # In the 2.8 s pause after chapter ch: the camera glides to the U tin board (the payoff is painted on from E - 0.20),
    # holds it (E + 0.55 .. E + 1.10), glides over the canal (the footbridge and the pump) to the next J board (one row lower)
    # and holds it while its numeral turns rose (L(next) - 0.30), then the chapter takes over.
    for ch in range(1, NROW):
        a_, b_ = t1(ch), t0(ch + 1)
        (ux, uy), (jx, jy) = ulabel_xy(ch), jlabel_xy(ch + 1)
        lift = 0.10 * 2160 / 0.62                               # the board sits at about 40 % down (above the captions)
        film.cam(a_ + 0.55, ux, uy - 80 + lift, 0.62, 0.0)
        film.focus(a_ + 0.55, ux, uy - 80, 3600, 0.16)
        film.cam(a_ + 1.10, ux, uy - 80 + 0.01 * RY + lift, 0.63, 0.0)
        film.focus(a_ + 1.10, ux, uy - 80, 3600, 0.16)
        tm = (a_ + 1.10 + b_ - 0.45) / 2
        film.cam(tm, ux, wood_y(ch) + lift * 0.4, 0.46, 0.0)
        film.focus(tm, ux, wood_y(ch), 6000, 0.10)
        film.cam(b_ - 0.45, jx, jy - 80 + lift, 0.60, 0.0)
        film.focus(b_ - 0.45, jx, jy - 80, 3600, 0.16)
        film.cam(b_ - 0.10, jx, jy - 80 + lift, 0.61, 0.0)
        film.focus(b_ - 0.10, jx, jy - 80, 3600, 0.16)
        assert ctx.marks[ch].t_in < a_ + 0.55 and b_ - 0.45 > a_ + 1.10 + 0.5, (ch, a_, b_)

    path = HERE / "chapters" / "finale.py"
    if path.exists():
        spec = importlib.util.spec_from_file_location("l044_finale", path)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        mod.build(film, doc, ctx)
    else:
        _placeholder_finale(film, ctx)

    film.fade_in = 0.0                                     # frame 0 is the hook
    film.fade_out = 0.0                                    # a light look: no fade to black (FILM_BRIEF lessons)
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
        ctx.frame(tk, x, y, strength=0.12)


def _placeholder_finale(film, ctx):
    """No finale yet: from chapter 6's last key (line 91 ends; its 3.0 s gap_after is the lift-off), the camera lifts off
    the U6 board and pulls back until the whole salt works sits LEFT of the middle (its centre at END_AT, about 6-54 % across,
    above the captions); from the end screen's start (meta.json end_screen) nothing enters the right 40 %. Lines 92-94 are
    spoken over the whole works. Replace with chapters/finale.py (the hook's kilos BIG with the ₹93 kilo and the soda ash heap)."""
    zf = ctx.Z_END
    x6, y6 = ctx.ulabel(6)
    t_a = ctx.t_final - 0.05
    t_b = ctx.L(ctx.FINALE[0]) - 0.45
    film.cam(t_a, x6, y6 + 60, 0.62, 0.0); film.focus(t_a, x6, y6, 3600, 0.10)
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
