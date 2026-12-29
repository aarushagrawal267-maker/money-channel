r"""L036_scam_1992  1992 SCAM EXPLAINED: HOW ₹3,500 CRORE SLIPPED OUT OF BANKS   16:9 long film (1920x1080),
THE ROOFTOPS look: six flat concrete roofs of six neighbouring Bombay buildings seen from straight above in late-afternoon
sun (one roof = one chapter; rows go DOWN; odd rows run left -> right, even rows right -> left), dark lanes between them.
Money = water: THE STREAM (the courier) is blue water running along each roof's open gutter, its front advancing with the
story and pouring down a pipe over the lane at each turn. Stations are rooftop objects that move and change (a clear tube
filling along the Sensex line, capped pipe stubs, a cistern, open channels whose width is money a day, buckets, a
strongbox); manila tags for labels and sources; cream sign-painting on the concrete. ONE accent: WATER BLUE. The unit: ONE
BUCKET = ₹100 CRORE.

Built in stages. This file is the SCAFFOLD: it makes the Film, the look, the board (items.RoofBoard), the caption mask,
the `ctx` every chapter gets, THE STREAM (built last from every chapter's hops), then calls chapters/ch01.py ... ch06.py
and chapters/finale.py in order. A chapter module that does not exist yet is replaced by a placeholder (camera keys along
its stations), so the film always builds and any chapter can be probed.

    READ STATE.md AND LAYOUT.md FIRST.  One chapter = one module:  chapters/chNN.py  ->  build(film, doc, ctx)

The board (world px; 4K px at zoom 1, a 16:9 frame at zoom z shows 3840/z x 2160/z; station 1A = (0, 0)):
    Roof r = chapter r at y = (r - 1) * 4800 (a roof is 3600 tall: y - 1800 .. y + 1800, a parapet 150 thick, the gutter
    channel at y - 1040); stations c = 0..5 at x = c * 5400. Odd chapters travel RIGHT (station A at x = 0), even
    chapters LEFT (station A at x = 27,000). The J plates (chapter titles painted on the roof) and U plates (the payoff
    painted as the chapter ends) sit at x = -5400 and x = 32,400: chapter n's U plate at the END of its row, chapter
    n+1's J plate right BELOW it at the START of the next row. Between two chapters scene.py owns the camera (the TURN,
    in the 2.8 s pause): the payoff is painted on the U plate, the camera follows the downpipe over the lane to the next
    J plate, its numeral is re-painted blue, then the chapter takes over. THE STREAM pours down the same pipe.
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
from items import (ACCENT, ACCENT_DEEP, ACCENT_LT, BG, CMUTE, CREAM, CX, EXTENT, GHOSTP, GUT_Y, INK, MANILA, MUTE,  # noqa: E402
                   NCOL, NROW, PAR_W, PLATE_H, PLATE_W, RY, SW_H, SW_W, X_END_L, X_END_R, X_LEFT, X_RIGHT, BoardBand,
                   Flash, NumeralLit, PayoffPlate, RoofBoard, Stream)

# the look: late-afternoon sun on concrete (the board itself is items.RoofBoard)
LOOK = dict(LOOKS["charcoal"], bg=BG, grade=(1.05, 1.0, 0.94), grain=0.030, glow=0.06, vignette=0.42, curve=0.08,
            dim=(14, 14, 16))
SW, SH = SW_W, SW_H               # a station's content box
NST = 6                           # stations per chapter
SAFE = 0.74                       # heroes stay in the top 74 % of the frame (captions take the bottom)
LINES = {1: (1, 27), 2: (28, 44), 3: (45, 55), 4: (56, 72), 5: (73, 87), 6: (88, 107)}      # first, last line id
FINALE = (108, 109)
DOCK_DX = 1300.0                  # the stream's front waits on a station this far downstream of its centre


def row_y(ch):
    return (ch - 1) * RY


BOARD = EXTENT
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
    """chapter ch's U plate (its payoff): at the END of its row"""
    return (X_RIGHT if ch % 2 == 1 else X_LEFT), row_y(ch)


def jlabel_xy(ch):
    """chapter ch's J plate (numeral, title, sub): at the START of its row"""
    return (X_LEFT if ch % 2 == 1 else X_RIGHT), row_y(ch)


def pipe_x(ch):
    """x of the downpipe from row ch to row ch + 1 (at the row's far end)"""
    return (X_END_R - PAR_W - 260) if ch % 2 == 1 else (X_END_L + PAR_W + 260)


def stream_path():
    """THE STREAM's path: along every gutter (in reading order) and down every downpipe"""
    pts = []
    for ch in range(1, NROW + 1):
        gy = row_y(ch) + GUT_Y
        xa = X_END_L + PAR_W + 260 if ch % 2 == 1 else X_END_R - PAR_W - 260
        xb = pipe_x(ch) if ch < NROW else (X_END_R - PAR_W - 260 if ch % 2 == 1 else X_END_L + PAR_W + 260)
        if ch == 1:
            pts.append((xa, gy))
        pts.append((xb, gy))
        if ch < NROW:
            pts.append((xb, row_y(ch + 1) + GUT_Y))
    return pts


def dock_xy(ch, k):
    """where the stream's front waits on station k of chapter ch: on the gutter, downstream of the station's centre"""
    x, y = st_xy(ch, k)
    d = 1 if ch % 2 == 1 else -1
    return x + d * DOCK_DX, y + GUT_Y


def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    film.items.remove(film.board)                          # the engine's tiled board: items.RoofBoard draws everything
    S = kit.use_look("charcoal")                           # cream type on the concrete
    kit._cur.update(ink=CREAM, mute=CMUTE, accent=ACCENT_LT, good=ACCENT_LT, bad=ACCENT_LT, panel=MANILA, rail=GHOSTP,
                    on_accent=INK, dim=LOOK["dim"], glow=0.0, shadow=True)
    for k_ in ("ink", "mute", "accent", "good", "bad", "panel", "rail", "on_accent", "dim"):
        setattr(S, k_, kit._cur[k_])
    cam = Cam(film, "long", at=0.40)                       # a hero point sits 50 % across, 40 % down

    def st(ch, k=0):
        return st_xy(ch, k)

    def along(ch, k=5):
        return (1.0, 0.0) if ch % 2 == 1 else (-1.0, 0.0)

    def fit(w, h, margin=0.90):
        return margin * min(kit.FW / w, SAFE * 2160.0 / h)

    def frame(t, x, y, w=SW, h=SH, zoom=None, rot=0.0, strength=0.3, radius=None, light=None):
        """Camera + light key that frames a block (centre x, y; size w x h): its centre at 42 % down. Returns the zoom."""
        z = zoom or fit(w, h)
        cam(t, x, y, z, rot, radius=radius or max(w, h) * 0.8, strength=strength, at=0.42, ax=0.5, light=light)
        return z

    def head(text, x, y, t, size=110, **k):
        """A station's small painted header line (cream, tracked)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", CMUTE), track=k.pop("track", 0.07), **k))

    def note(text, x, y, t, size=84, **k):
        """A source / assumption line painted small on the concrete (84 world px is the floor)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", CMUTE), track=k.pop("track", 0.04), **k))

    def Land(x, y, size, value, t, **k):
        """A FACT that lands at once on its word: no roll (start = value), so no frame ever shows a passing number.
        Before t it shows breathing question marks if spin_from= is given. Returns the Num (add it)."""
        return Num(x, y, size, value, t, dur=0.01, start=value, **k)

    def t0(ch):
        return L(LINES[ch][0])

    def t1(ch):
        return E(LINES[ch][1])

    hops = {}                                              # (ch, k) -> the time the stream's front reaches that station

    def hop(ch, k, t_arrive, dur=1.1):
        """register the stream's arrival at station k of chapter ch at t_arrive (it leaves the previous dock dur
        earlier). Every chapter calls this once per station it uses (placeholders do it for themselves)."""
        hops[(ch, k)] = (t_arrive, dur)

    # ---------------------------------------------------------------- the board
    stations = [(*st(ch, k), f"{ch}{'ABCDEF'[k]}") for ch in range(1, NROW + 1) for k in range(NST)]
    ulabels = [(*ulabel_xy(ch), f"U{ch}") for ch in range(1, NROW + 1)]
    jlabels = [(*jlabel_xy(ch), F.CHAPTERS[ch][0], F.CHAPTERS[ch][1], F.CHAPTERS[ch][2], f"J{ch}") for ch in range(1, NROW + 1)]
    board = film.add(RoofBoard(stations, ulabels, jlabels, BOARD, legend=LEGEND))
    board.film = film

    ctx = types.SimpleNamespace(
        film=film, doc=doc, T=T, L=L, E=E, W=W, S=S, F=F, cam=cam, frame=frame, fit=fit, st=st, ulabel=ulabel_xy,
        jlabel=jlabel_xy, along=along, row_y=row_y, pipe_x=pipe_x, dock=dock_xy, hop=hop, hops=hops, stream_from=None,
        head=head, note=note, Land=Land, t0=t0, t1=t1, add=film.add, INK=INK, MUTE=MUTE, CREAM=CREAM, CMUTE=CMUTE,
        ACCENT=ACCENT, ACCENT_DEEP=ACCENT_DEEP, ACCENT_LT=ACCENT_LT, GHOSTP=GHOSTP, MANILA=MANILA, SW=SW, SH=SH,
        NST=NST, SAFE=SAFE, LINES=LINES, FINALE=FINALE, BOARD=BOARD, B_CX=B_CX, B_CY=B_CY, P_END=P_END, Z_END=Z_END,
        CAM_END=CAM_END, END_AT=END_AT, board=board, t_final=E(LINES[6][1]) + 0.1, marks={}, built=[], missing=[],
        extra_keys=[])

    # ---------------------------------------------------------------- the caption mask: the plain board over the bottom 20 %
    ctx.band = film.add(BoardBand(film, board, top=0.80, soft=0.03))

    # ---------------------------------------------------------------- the payoffs (U plates) and the J numerals
    payoff = dict(F.PAYOFF)
    payoff.update(getattr(F, "PAYOFF_OVERRIDE", {}))
    for ch in range(1, NROW + 1):
        ux, uy = ulabel_xy(ch)
        kick, line, acc = payoff[ch]
        t_h = t1(ch) + 0.30 if ch < NROW else ctx.t_final
        ctx.marks[ch] = film.add(PayoffPlate(ux, uy, t_h, kicker=kick, line=line, accent=acc))
        ctx.marks[ch].tack = film.add(Flash(ux, uy, PLATE_W - 120, PLATE_H - 120, t_h, flash=0.14))
    for ch in range(2, NROW + 1):
        jx, jy = jlabel_xy(ch)
        film.add(NumeralLit(jx, jy, t0(ch) - 0.30, F.CHAPTERS[ch][0]))
        film.add(Flash(jx, jy, PLATE_W, PLATE_H, t0(ch) - 0.30, sfx=False, shake=False, flash=0.08))
    film.add(NumeralLit(*jlabel_xy(1), -1.0, F.CHAPTERS[1][0], sfx=False))         # J1 is painted blue from the start

    # ---------------------------------------------------------------- chapters
    for ch in range(1, NROW + 1):
        path = HERE / "chapters" / f"ch{ch:02d}.py"
        if path.exists():
            spec = importlib.util.spec_from_file_location(f"l036_ch{ch:02d}", path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            mod.build(film, doc, ctx)
            ctx.built.append(ch)
        else:
            _placeholder(film, ctx, ch)
            ctx.missing.append(ch)

    # ---------------------------------------------------------------- the turns between chapters (owned by the scaffold)
    # In the 2.8 s pause after chapter ch: the camera glides to the U plate (the payoff is painted at E + 0.30), holds it
    # (E + 0.55 .. E + 1.10), follows the downpipe DOWN over the lane to the next J plate (one row lower) and holds it while
    # its numeral is re-painted blue (L(next) - 0.30), then the chapter takes over.
    turn_keys = []
    for ch in range(1, NROW):
        a_, b_ = t1(ch), t0(ch + 1)
        (ux, uy), (jx, jy) = ulabel_xy(ch), jlabel_xy(ch + 1)
        lift = 0.10 * 2160 / 0.62                               # the plate sits at about 40 % down (above the captions)
        film.cam(a_ + 0.55, ux, uy + lift, 0.62, 0.0)
        film.focus(a_ + 0.55, ux, uy, 3600, 0.24)
        film.cam(a_ + 1.10, ux, uy + 0.01 * RY + lift, 0.63, 0.0)
        film.focus(a_ + 1.10, ux, uy, 3600, 0.24)
        px_ = pipe_x(ch)
        tm = (a_ + 1.10 + b_ - 0.45) / 2
        film.cam(tm, (ux + px_) / 2, (uy + jy) / 2 + lift * 0.5, 0.48, 0.0)
        film.focus(tm, (ux + px_) / 2, (uy + jy) / 2, 6000, 0.18)
        film.cam(b_ - 0.45, jx, jy + lift, 0.60, 0.0)
        film.focus(b_ - 0.45, jx, jy, 3600, 0.24)
        film.cam(b_ - 0.10, jx, jy + lift, 0.61, 0.0)
        film.focus(b_ - 0.10, jx, jy, 3600, 0.24)
        assert ctx.marks[ch].t_in < a_ + 0.55 and b_ - 0.45 > a_ + 1.10 + 0.5, (ch, a_, b_)
        turn_keys.append((ch, a_ + 0.20, b_ - 0.30))

    path = HERE / "chapters" / "finale.py"
    if path.exists():
        spec = importlib.util.spec_from_file_location("l036_finale", path)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        mod.build(film, doc, ctx)
    else:
        _placeholder_finale(film, ctx)

    # ---------------------------------------------------------------- THE STREAM (money = water), from every chapter's hops
    pts = stream_path()
    stream = Stream(pts, [(-1.0, 0.0)], t_in=-1.0)
    keys = [(-1.0, stream.s_of(*dock_xy(1, 0)) - 600.0)]
    for ch in range(1, NROW + 1):
        for k in range(NST):
            if (ch, k) in hops:
                ta, dur = hops[(ch, k)]
                s_k = stream.s_of(*dock_xy(ch, k))
                if keys and s_k > keys[-1][1] and ta > keys[-1][0]:
                    keys.append((max(keys[-1][0] + 0.05, ta - dur), keys[-1][1]))
                    keys.append((ta, s_k))
        if ch < NROW:
            for (tc, ta_, tb_) in turn_keys:
                if tc == ch:
                    s_j = stream.s_of(*dock_xy(ch + 1, 0)) - 2 * DOCK_DX
                    keys.append((max(keys[-1][0] + 0.05, ta_), keys[-1][1]))
                    keys.append((tb_, max(keys[-1][1], s_j)))
    keys.extend(ctx.extra_keys)
    stream.keys = sorted(keys)
    ctx.stream = film.add(stream)
    ctx.band.stream = stream
    film.fade_in = 0.0                                     # frame 0 is the hook
    film.fade_out = 0.6
    film.ctx = ctx
    return film


def _placeholder(film, ctx, ch):
    """A chapter that is not built yet: the camera visits its six stations in turn over its line range; the stream follows."""
    lo, hi = ctx.LINES[ch]
    a, b = ctx.t0(ch) + 0.55, ctx.t1(ch) - 0.15
    for k in range(ctx.NST):
        x, y = ctx.st(ch, k)
        film.add(Txt(f"CHAPTER {ch}  ·  STATION {ch}{'ABCDEF'[k]}  ·  LINES {lo}–{hi}  ·  TO BUILD", x, y, 150,
                     ctx.t0(ch) - 1.0, rgb=ctx.CMUTE, max_w=3000))
        tk = a + (b - a) * k / (ctx.NST - 1)
        ctx.frame(tk, x, y, strength=0.2)
        ctx.hop(ch, k, tk - 0.05)


def _placeholder_finale(film, ctx):
    """No finale yet: from chapter 6's last key (line 107 ends; its 3.6 s gap_after is the lift-off), the camera lifts off
    the U6 plate and pulls back until the whole world sits LEFT of the middle (its centre at END_AT, about 6-54 % across,
    above the captions); from the end screen's start (L(108) - 0.4) nothing enters the right 40 %. Lines 108-109 are
    spoken over the whole world. Replace with chapters/finale.py."""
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
