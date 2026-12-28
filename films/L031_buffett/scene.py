r"""L031_buffett  WARREN BUFFETT'S 'DUMBEST' STOCK IS NOW WORTH $1.2 TRILLION   16:9 long film (1920x1080),
THE MILL AT FIRST LIGHT look: a face-on cut-away of an imaginary six-storey New England brick textile mill (soot-dark red
brick, oak beams, maple floors, cast-iron columns painted mill green-grey, tall round-arched windows whose glass shows
the sky, one LINE SHAFT under every ceiling with pulleys and leather belts running down past the windows to the machines
on the floor). The stations are LOOMS seen from the front: unbleached cotton cloth stretched in a cast-iron loom frame
(3800 x 1760), one STOREY of six per chapter: chapter 1 on the ground floor, one storey higher per chapter (odd storeys
visited left -> right, even ones right -> left); the turns climb the stair towers at the ends. THE LINE SHAFT is the
route: behind the camera it RUNS (MillBoard.lit_s), ahead it stands still. Signs painted on the brick at the storey ends:
J = numeral, title, sub (the numeral repainted cobalt as the chapter starts); U = a blank painted panel on which the
payoff is brushed on as the chapter ends. The SKY in every window follows story time (ctx.sky_keys): night over the dying
mill, dawn as the insurance engine starts, sunrise through the big buys, morning at the end. Dark ink on the cloth;
ONE accent: COBALT (thread on the bobbins, the key figure, the running shaft). The unit: ONE BOBBIN = one stated unit.

Built in stages. This file is the SCAFFOLD: it makes the Film, the look, the board (items.MillBoard), the caption mask
and the `ctx` every chapter gets, then calls chapters/ch01.py ... ch06.py and chapters/finale.py in order. A chapter
module that does not exist yet is replaced by a placeholder (camera keys along its looms), so the film always builds and
any chapter can be probed.

    READ STATE.md AND LAYOUT.md FIRST.  One chapter = one module:  chapters/chNN.py  ->  build(film, doc, ctx)

The board (world px; 4K px at zoom 1, a 16:9 frame at zoom z shows 3840/z x 2160/z; loom 1A = (0, 0)):

    Storey r = chapter r + 1 at y = -r * 2700 (storeys go UP); columns c = 0..5 at x = c * 5400. Odd chapters travel
    RIGHT (loom A at the left, column 0), even chapters LEFT (loom A at the right, column 5). The two sign columns:
    x = -5400 (left) and x = 32,400 (right). Chapter n's U sign (its payoff) sits at the END of its storey; chapter n+1's
    J sign sits right ABOVE it, at the START of the next storey. J1 sits left of loom 1A.
    Looms are 3800 x 1760 (content box 3600 x 1600) centred on ctx.st(ch, k). THE LINE SHAFT runs 1130 px above each
    storey's centre (just above the frame at the loom zoom; seen in every glide); the route climbs 2300 px beyond the
    sign columns. Between two chapters scene.py owns the camera (the TURN, in the 2.8 s pause): the payoff is brushed onto
    the U sign, the camera climbs to the next J sign, its numeral is repainted cobalt, then the chapter takes over.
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
from items import (CLOTH, COBALT, COBALT_DEEP, CORNER_DX, CREAM, DIMTXT, GHOST, INK, LABEL_H, LABEL_W, MUTE, NCOL,  # noqa: E402
                   NROW, RY, SHAFT_DY, X_LEFT, X_RIGHT, BoardBand, Flash, MillBoard, NumeralLit, PaintMark,
                   rounded_polyline)

# the look: a brick mill at first light (the board itself is items.MillBoard)
LOOK = dict(LOOKS["charcoal"], bg=(14, 18, 34), grade=(1.04, 1.0, 0.96), grain=0.03, glow=0.12, vignette=0.58, curve=0.10,
            dim=(10, 8, 8))
SW, SH = 3600, 1600               # a loom's content box (inside its iron frame, 3800 x 1760)
NST = 6                           # looms per chapter
SAFE = 0.74                       # heroes stay in the top 74 % of the frame (captions take the bottom 26 %)
LINES = {1: (1, 20), 2: (21, 33), 3: (34, 45), 4: (46, 58), 5: (59, 75), 6: (76, 91)}      # first, last line id
FINALE = (92, 93)


def row_y(ch):
    return -(ch - 1) * RY


BLD = (X_LEFT - LABEL_W / 2 - 1000, row_y(NROW) - RY / 2, X_RIGHT + LABEL_W / 2 + 1000, row_y(1) + RY / 2)
EXTENT = (BLD[0] - 3500, BLD[1] - 4200, BLD[2] + 3500, BLD[3] + 2600)
BOARD = (BLD[0] - 400, BLD[1] - 3600, BLD[2] + 400, BLD[3] + 1750)          # the mill, roof to mill race
B_CX, B_CY = (BOARD[0] + BOARD[2]) / 2, (BOARD[1] + BOARD[3]) / 2
B_W, B_H = BOARD[2] - BOARD[0], BOARD[3] - BOARD[1]
END_AT = (0.30, 0.37)                                      # where the mill's centre sits in the final frame (x, y fractions)
Z_END = 0.47 * kit.FW / B_W                                # the final zoom: the whole mill in the left 54 % of the frame
CAM_END = (B_CX + (0.5 - END_AT[0]) * kit.FW / Z_END, B_CY + (0.5 - END_AT[1]) * 2160.0 / Z_END)
P_END = (B_CX + (0.60 - END_AT[0]) * kit.FW / Z_END, B_CY)  # the point 60 % across (nothing to its right in the end screen)
_bw, _bh = B_W * Z_END / kit.FW, B_H * Z_END / 2160.0
assert END_AT[0] + _bw / 2 < 0.56 and END_AT[0] - _bw / 2 > 0.04, _bw      # the mill: 6 %..54 % across
assert END_AT[1] + _bh / 2 < 0.74 and END_AT[1] - _bh / 2 > 0.04, _bh      # above the captions
LEGEND = F.LEGEND


def st_xy(ch, k):
    """centre of loom k (0..5, VISITING order) of chapter ch: odd chapters left -> right, even ones right -> left"""
    col = k if ch % 2 == 1 else NCOL - 1 - k
    return col * 5400.0, row_y(ch)


def ulabel_xy(ch):
    """chapter ch's U sign (its payoff): at the END of its storey"""
    return (X_RIGHT if ch % 2 == 1 else X_LEFT), row_y(ch)


def jlabel_xy(ch):
    """chapter ch's J sign (numeral, title, sub): at the START of its storey"""
    return (X_LEFT if ch % 2 == 1 else X_RIGHT), row_y(ch)


def shaft_y(ch):
    return row_y(ch) + SHAFT_DY


def route_points():
    """The route (the line shafts): in along storey 1's shaft from beyond J1, along every storey, climbing the stair
    tower 2300 px beyond the sign columns to the next storey; ending past U6 at the left; corners rounded."""
    xl, xr = X_LEFT - CORNER_DX, X_RIGHT + CORNER_DX
    pts = [(xl - 1500, shaft_y(1)), (xl, shaft_y(1))]
    for ch in range(1, NROW + 1):
        x_end = xr if ch % 2 == 1 else xl
        pts.append((x_end, shaft_y(ch)))
        if ch < NROW:
            pts.append((x_end, shaft_y(ch + 1)))
    pts.append((xl - 1500 if NROW % 2 == 0 else xr + 1500, shaft_y(NROW)))
    return rounded_polyline(pts)


def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    film.items.remove(film.board)                          # the engine's tiled board: items.MillBoard draws everything
    S = kit.use_look("paper")                              # dark ink on the light cloth
    kit._cur.update(ink=INK, mute=MUTE, accent=COBALT, good=COBALT, bad=COBALT, panel=CLOTH, rail=GHOST,
                    on_accent=(250, 248, 240), dim=LOOK["dim"], glow=0.0, shadow=False)
    for k_ in ("ink", "mute", "accent", "good", "bad", "panel", "rail", "on_accent", "dim"):
        setattr(S, k_, kit._cur[k_])
    cam = Cam(film, "long", at=0.40)                       # a hero point sits 50 % across, 40 % down

    def st(ch, k=0):
        return st_xy(ch, k)

    def along(ch, k=5):
        """unit vector of the route's direction along chapter ch's storey (right for odd, left for even)"""
        return (1.0, 0.0) if ch % 2 == 1 else (-1.0, 0.0)

    def fit(w, h, margin=0.90):
        return margin * min(kit.FW / w, SAFE * 2160.0 / h)

    def frame(t, x, y, w=SW, h=SH, zoom=None, rot=0.0, strength=0.3, radius=None, light=None):
        """Camera + light key that frames a block (centre x, y; size w x h) inside the safe box. Returns the zoom."""
        z = zoom or fit(w, h)
        cam(t, x, y, z, rot, radius=radius or max(w, h) * 0.8, strength=strength, at=0.39, ax=0.5, light=light)
        return z

    def head(text, x, y, t, size=104, **k):
        """A loom's small header line (grey, tracked)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", MUTE), track=k.pop("track", 0.07), **k))

    def note(text, x, y, t, size=78, **k):
        """A source / assumption line (the smallest type allowed: 78 world px = 24 px Oswald caps at 1080p)."""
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
    zones = [(*st(ch, k), f"{ch}{'ABCDEF'[k]}") for ch in range(1, NROW + 1) for k in range(NST)]
    ulabels = [(*ulabel_xy(ch), f"U{ch}") for ch in range(1, NROW + 1)]
    jlabels = [(*jlabel_xy(ch), F.CHAPTERS[ch][0], F.CHAPTERS[ch][1], F.CHAPTERS[ch][2], f"J{ch}") for ch in range(1, NROW + 1)]
    board = film.add(MillBoard(zones, ulabels, jlabels, route_points(), EXTENT, BLD, legend=LEGEND))
    board.film = film                                      # the shaft runs behind the camera (MillBoard.lit_s)

    # ---------------------------------------------------------------- the sky follows story time (sky keys)
    # (t, s): s = 0 night .. 0.35 dawn .. 0.7 sunrise .. 1 morning, linear between keys (sorted). Chapters may add keys
    # inside their own time range (ctx.sky_keys.append((t, s))); keep it rising, never a dramatic cue (no dimming at the
    # death line in V: the care rules). Stage 1's plan: night through the dying mill (I), first grey on "float" (II),
    # dawn through the first buys (III), sunrise through the big buys (IV), full morning by the scoreboard (V) and the end.
    sky_keys = [(-1.0, 0.02), (t1(1), 0.06), (t0(2), 0.08), (W(27, "float"), 0.12), (t1(2), 0.30), (t0(3), 0.32),
                (t1(3), 0.52), (t0(4), 0.54), (t1(4), 0.74), (t0(5), 0.76), (t1(5), 0.92), (t0(6), 0.93),
                (doc.duration + 1.0, 1.0)]

    def sky(t, _k=sky_keys):
        ks = sorted(_k)
        if t <= ks[0][0]:
            return ks[0][1]
        for (ta, ga), (tb, gb) in zip(ks, ks[1:]):
            if ta <= t <= tb:
                return ga + (gb - ga) * (t - ta) / max(1e-6, tb - ta)
        return ks[-1][1]
    board.sky = sky

    ctx = types.SimpleNamespace(
        film=film, doc=doc, T=T, L=L, E=E, W=W, S=S, F=F, cam=cam, frame=frame, fit=fit, st=st, ulabel=ulabel_xy,
        jlabel=jlabel_xy, along=along, shaft_y=shaft_y, row_y=row_y, head=head, note=note, Land=Land, t0=t0, t1=t1,
        add=film.add, INK=INK, MUTE=MUTE, ACCENT=COBALT, ACCENT_DEEP=COBALT_DEEP, GHOST=GHOST, DIMTXT=DIMTXT,
        CREAM=CREAM, SW=SW, SH=SH, NST=NST, SAFE=SAFE, LINES=LINES, FINALE=FINALE, BOARD=BOARD, BLD=BLD, B_CX=B_CX,
        B_CY=B_CY, P_END=P_END, Z_END=Z_END, CAM_END=CAM_END, END_AT=END_AT, board=board, sky_keys=sky_keys,
        t_final=E(LINES[6][1]) + 0.1, marks={}, built=[], missing=[])

    # ---------------------------------------------------------------- the caption mask: the plain board over the bottom 20 %
    ctx.band = film.add(BoardBand(film, board, top=0.80, soft=0.03))

    # ---------------------------------------------------------------- the payoffs (U signs) and the J numerals
    for ch in range(1, NROW + 1):
        ux, uy = ulabel_xy(ch)
        kick, line, acc = F.PAYOFF[ch]
        t_h = t1(ch) + 0.30 if ch < NROW else ctx.t_final
        ctx.marks[ch] = film.add(PaintMark(ux, uy, t_h, kicker=kick, line=line, accent=acc))
        ctx.marks[ch].tack = film.add(Flash(ux, uy, LABEL_W - 120, LABEL_H - 120, t_h, flash=0.18))
    for ch in range(2, NROW + 1):
        jx, jy = jlabel_xy(ch)
        film.add(NumeralLit(jx, jy, t0(ch) - 0.30, F.CHAPTERS[ch][0]))
        film.add(Flash(jx, jy, LABEL_W, LABEL_H, t0(ch) - 0.30, sfx=False, shake=False, flash=0.10))
    film.add(NumeralLit(*jlabel_xy(1), -1.0, F.CHAPTERS[1][0], sfx=False))         # J1 is lit from the start

    # ---------------------------------------------------------------- chapters
    for ch in range(1, NROW + 1):
        path = HERE / "chapters" / f"ch{ch:02d}.py"
        if path.exists():
            spec = importlib.util.spec_from_file_location(f"l031_ch{ch:02d}", path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            mod.build(film, doc, ctx)
            ctx.built.append(ch)
        else:
            _placeholder(film, ctx, ch)
            ctx.missing.append(ch)

    # ---------------------------------------------------------------- the turns between chapters (owned by the scaffold)
    # In the 2.8 s pause after chapter ch: the camera follows the shaft to the U sign (the payoff is brushed on at
    # E + 0.30), holds it (E + 0.55 .. E + 1.10), climbs the stair tower to the next J sign (one storey UP) and holds it
    # while its numeral is repainted cobalt (L(next) - 0.30), then the chapter takes over.
    for ch in range(1, NROW):
        a_, b_ = t1(ch), t0(ch + 1)
        (ux, uy), (jx, jy) = ulabel_xy(ch), jlabel_xy(ch + 1)
        lift = 0.08 * 2160 / 0.62                               # the sign sits at about 42 % down (above the captions)
        dy = jy - uy
        film.cam(a_ + 0.55, ux, uy + 0.04 * dy + lift, 0.62, 0.0)
        film.focus(a_ + 0.55, ux, uy, 3600, 0.24)
        film.cam(a_ + 1.10, ux, uy + 0.06 * dy + lift, 0.63, 0.0)
        film.focus(a_ + 1.10, ux, uy, 3600, 0.24)
        film.cam(b_ - 0.45, jx, jy + lift, 0.60, 0.0)
        film.focus(b_ - 0.45, jx, jy, 3600, 0.24)
        film.cam(b_ - 0.10, jx, jy + lift, 0.61, 0.0)
        film.focus(b_ - 0.10, jx, jy, 3600, 0.24)
        assert ctx.marks[ch].t_in < a_ + 0.55 and b_ - 0.45 > a_ + 1.10 + 0.5, (ch, a_, b_)

    path = HERE / "chapters" / "finale.py"
    if path.exists():
        spec = importlib.util.spec_from_file_location("l031_finale", path)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        mod.build(film, doc, ctx)
    else:
        _placeholder_finale(film, ctx)
    film.fade_in = 0.0                                     # frame 0 is the hook
    film.fade_out = 0.6
    film.ctx = ctx
    return film


def _placeholder(film, ctx, ch):
    """A chapter that is not built yet: the camera visits its six looms in turn over its line range."""
    lo, hi = ctx.LINES[ch]
    a, b = ctx.t0(ch) + 0.55, ctx.t1(ch) - 0.15
    for k in range(ctx.NST):
        x, y = ctx.st(ch, k)
        film.add(Txt(f"CHAPTER {ch}  ·  LOOM {ch}{'ABCDEF'[k]}  ·  LINES {lo}–{hi}  ·  TO BUILD", x, y, 170,
                     ctx.t0(ch) - 1.0, rgb=ctx.MUTE, max_w=3300))
        ctx.frame(a + (b - a) * k / (ctx.NST - 1), x, y, strength=0.2)


def _placeholder_finale(film, ctx):
    """No finale yet: from chapter 6's last key (line 91 ends; its 3.6 s gap_after is the lift-off), the camera lifts off
    the U6 sign and pulls back until the whole mill sits LEFT of the middle (its centre at END_AT, 6-54 % across, above
    the captions); from the end screen's start (L(92) - 0.4) nothing enters the right 40 % (the morning sky). Lines 92-93
    are spoken over the whole mill. Replace with chapters/finale.py."""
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
