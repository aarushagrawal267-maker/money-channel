r"""L045_car_true_cost  HOW MUCH DOES A NEW CAR REALLY COST? $1,072 A MONTH   16:9 long film (1920x1080),
THE GARAGE FLOOR AT FOUR look: an American two-car garage's sealed concrete floor seen from straight above at four in the
afternoon, the door open: warm low sun falls in as long slanted patches over each station, the rest in cool shade, dust drifting
in the light; six long bays of floor, one per chapter (rows go DOWN; odd rows run left -> right, even rows right -> left), cut
into slabs by saw-cut joints; a galvanised trench drain between worn yellow lines runs between the rows, under the burned
captions; at each row's end a round floor drain and a coiled garden hose (the turn crosses there); tires, a drip pan, a fuel can,
a floor jack, a creeper, a cord, a broom, boxes and oil stains between the stations; a flattened cardboard panel (J: the chapter)
at each row's start and another (U: the payoff, written on in marker) at its end.
THE UNIT: every monthly figure is a strip of vinyl FLOOR-MARKING TAPE printed with a joint every $100 (1 TAPE SEGMENT = $100 A
MONTH); amounts compared share ONE linear axis from $0, a steel TAPE MEASURE printed in dollars. AAA's six parts = six tape
colours; depreciation is a DASHED empty block until it is named. Labels: marker on masking tape; sources and dates: thermal
receipts; headings: stencil spray. ONE accent: SAFETY ORANGE. Drawn cars are generic (no badge, no grille, no plate).

Built in stages. This file is the SCAFFOLD: it makes the Film, the look, the board (items.GarageBoard), the sunlight, the caption
mask, the `ctx` every chapter gets, then calls chapters/ch01.py ... ch06.py and chapters/finale.py in order. A chapter module
that does not exist yet is replaced by a placeholder (camera keys along its stations), so the film always builds and any chapter
can be probed.

    READ STATE.md AND LAYOUT.md FIRST.  One chapter = one module:  chapters/chNN.py  ->  build(film, doc, ctx)

The board (world px; 4K px at zoom 1, a 16:9 frame at zoom z shows 3840/z x 2160/z; station 1A = (0, 0)):
    Row r = chapter r at y = (r - 1) * 3000. A station's content box is 3660 x 1580 centred on it (x +- 1830,
    y - 800 .. y + 780); the trench drain under the row (under the captions at the station zoom) is centred at y + 1405.
    Stations c = 0..5 at x = c * 5400; props half-way between. Odd chapters travel RIGHT (station A at x = 0), even chapters
    LEFT (station A at x = 27,000).
    The J panels (chapter titles) and U panels (the payoff, written on as the chapter ends) lie in the end bays at x = -5400 and
    x = 32,400: chapter n's U panel at the END of its row, chapter n+1's J panel right BELOW it at the START of the next row, the
    floor drain and the hose between them. Between two chapters scene.py owns the camera (the TURN, in the 2.8 s pause): the
    payoff is written on, the camera glides over the floor drain to the next J panel, its numeral is sprayed orange, then the
    chapter takes over.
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
                   NROW, PART_RGB, PLATE_H, PLATE_W, RY, SW_H, SW_W, X_LEFT, X_RIGHT, BoardBand, Disclaimer, Flash,
                   GarageBoard, NumeralLit, PayoffBoard, SunLight, wood_y)

# the look: a garage floor at four (a LIGHT look: dark ink on light concrete, safety-orange marks; fade_out 0, Veil not Shade)
LOOK = dict(LOOKS["studio"], bg=BG, grade=(1.03, 1.0, 0.97), grain=0.012, glow=0.03, vignette=0.22, curve=0.06,
            dim=(96, 90, 84))
SW, SH = SW_W, SW_H               # a station's content box
NST = 6                           # stations per chapter
SAFE = 0.74                       # heroes stay in the top 74 % of the frame (captions take the bottom)
LINES = {1: (1, 23), 2: (24, 37), 3: (38, 47), 4: (48, 61), 5: (62, 71), 6: (72, 89)}      # first, last line id
FINALE = (90, 92)


def row_y(ch):
    return (ch - 1) * RY


BOARD = EXTENT
B_CX, B_CY = (BOARD[0] + BOARD[2]) / 2, (BOARD[1] + BOARD[3]) / 2
B_W, B_H = BOARD[2] - BOARD[0], BOARD[3] - BOARD[1]
END_AT = (0.30, 0.38)                                      # where the world's centre sits in the final frame
Z_END = 0.47 * kit.FW / B_W                                # the final zoom: the whole garage floor in the left 54 % of the frame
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
    film.items.remove(film.board)                          # the engine's tiled board: items.GarageBoard draws everything
    S = kit.use_look("studio")                             # dark ink on the light concrete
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

    def head(text, x, y, t, size=120, **k):
        """A station's heading, sprayed through a stencil (items.Stencil; align left by default)."""
        from items import Stencil
        return film.add(Stencil(text, x, y, size, t, rgb=k.pop("rgb", INK), align=k.pop("align", "left"), **k))

    def note(text, x, y, t, size=66, **k):
        """A source / assumption line, small (Hanken Grotesk SemiBold; 66 world px is the 20 px floor at the hold zoom)."""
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
    chap = dict(F.CHAPTERS); chap.update(getattr(F, "CHAPTERS_OVERRIDE", {}))          # (stage 2) a later stage may override a J panel
    jlabels = [(*jlabel_xy(ch), chap[ch][0], chap[ch][1], chap[ch][2], f"J{ch}") for ch in range(1, NROW + 1)]
    board = film.add(GarageBoard(stations, ulabels, jlabels, BOARD, legend=LEGEND))
    board.film = film
    spots = [(x_, y_) for (x_, y_, _c) in stations] + [(x_, y_) for (x_, y_, _c) in ulabels] + [(j[0], j[1]) for j in jlabels]
    film.add(SunLight(spots, BOARD))

    ctx = types.SimpleNamespace(
        film=film, doc=doc, T=T, L=L, E=E, W=W, S=S, F=F, cam=cam, frame=frame, fit=fit, st=st, ulabel=ulabel_xy,
        jlabel=jlabel_xy, along=along, row_y=row_y, wood_y=wood_y, head=head, note=note, Land=Land, t0=t0,
        t1=t1, add=film.add, INK=INK, MUTE=MUTE, FINK=FINK, FMUTE=FMUTE, ACC=ACC, ACC_DK=ACC_DK, ACC_LT=ACC_LT, PART_RGB=PART_RGB,
        GHOST=GHOST, CARD=CARD, GRAIN=GRAIN, JUTE=JUTE, ON_ACC=ON_ACC, SW=SW, SH=SH, NST=NST, SAFE=SAFE,
        LINES=LINES, FINALE=FINALE, BOARD=BOARD, B_CX=B_CX, B_CY=B_CY, P_END=P_END, Z_END=Z_END, CAM_END=CAM_END,
        END_AT=END_AT, board=board, t_final=E(LINES[6][1]) + 0.1, marks={}, built=[], missing=[], loops=[], hook={})

    # ---------------------------------------------------------------- the caption mask: the plain board over the bottom 20 %
    ctx.band = film.add(BoardBand(film, board, top=0.80, soft=0.03))
    # ---------------------------------------------------------------- the honesty line (fixed in the frame): FOR EDUCATION
    # ONLY · NOT FINANCIAL ADVICE from the start of chapter I proper (line 12, "First, the price of getting in.") to the
    # finale's start, top right inside the top 5 % (no station content sits there). It is OFF for the end screen. Stage 4
    # decides on the finale (closing rows in the world, left of 54 %, with F.EDUCATION).
    ctx.disclaimer = film.add(Disclaimer(F.EDUCATION, L(12), t_out=ctx.t_final))

    # ---------------------------------------------------------------- the payoffs (U cardboard panels) and the J numerals
    payoff = dict(F.PAYOFF)
    payoff.update(getattr(F, "PAYOFF_OVERRIDE", {}))
    for ch in range(1, NROW + 1):
        ux, uy = ulabel_xy(ch)
        kick, line, acc = payoff[ch]
        # written from E(last) - 1.60 while the camera is still on station F (the panel off frame), so all three lines and
        # the underline are whole before the camera turns to it (it lands at E + 0.55): no figure is ever seen typed letter
        # by letter (L044's stage-4 lesson)
        t_h = t1(ch) - 1.60 if ch < NROW else ctx.t_final
        ctx.marks[ch] = film.add(PayoffBoard(ux, uy, t_h, kick, line, acc))
        ctx.marks[ch].tack = film.add(Flash(ux, uy - 80, PLATE_W - 120, PLATE_H - 120, t1(ch) + 1.00 if ch < NROW else t_h + 0.8,
                                            flash=0.12, shake=False))
    for ch in range(2, NROW + 1):
        jx, jy = jlabel_xy(ch)
        film.add(NumeralLit(jx, jy, t0(ch) - 0.30, F.CHAPTERS[ch][0]))
        film.add(Flash(jx, jy - 80, PLATE_W, PLATE_H, t0(ch) - 0.30, sfx=False, shake=False, flash=0.08))
    film.add(NumeralLit(*jlabel_xy(1), -1.0, F.CHAPTERS[1][0], sfx=False))         # J1 is sprayed from the start

    # ---------------------------------------------------------------- chapters
    for ch in range(1, NROW + 1):
        path = HERE / "chapters" / f"ch{ch:02d}.py"
        if path.exists():
            spec = importlib.util.spec_from_file_location(f"l045_ch{ch:02d}", path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            mod.build(film, doc, ctx)
            ctx.built.append(ch)
        else:
            _placeholder(film, ctx, ch)
            ctx.missing.append(ch)

    # ---------------------------------------------------------------- the turns between chapters (owned by the scaffold)
    # In the 2.8 s pause after chapter ch: the camera glides to the U panel (the payoff written from E - 1.60), holds it
    # (E + 0.55 .. E + 1.10), glides over the trench drain (the floor drain and the hose) to the next J panel (one row lower)
    # and holds it while its numeral is sprayed orange (L(next) - 0.30), then the chapter takes over.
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
        spec = importlib.util.spec_from_file_location("l045_finale", path)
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
    """No finale yet: from chapter 6's last key (line 89 ends; its 3.0 s gap_after is the lift-off), the camera lifts off
    the U6 panel and pulls back until the whole floor sits LEFT of the middle (its centre at END_AT, about 6-54 % across,
    above the captions); from the end screen's start (meta.json end_screen) nothing enters the right 40 %. Lines 90-92 are
    spoken over the whole floor. Replace with chapters/finale.py (the hook's two tapes BIG: $773 and the $1,072 in its six
    coloured parts, the depreciation block labelled; key figures about 56 px cap height; F.EDUCATION in the world)."""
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
