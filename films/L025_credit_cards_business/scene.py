r"""L025_credit_cards_business  HOW CREDIT CARD COMPANIES REALLY MAKE MONEY   16:9 long film (1920x1080),
THE PAYMENT CIRCUIT look: one giant printed circuit board on a dark bench mat; the money's path is a BUS of five traces
that runs as a meander down column 1, up column 2, ... (one column per chapter); white silkscreen type, gold pads, ONE
accent: SIGNAL BLUE (a lit status LED: the money's path, the key figure). ONE GOLD PAD = $1 BILLION is the film's unit.

Built in stages. This file is the SCAFFOLD: it makes the Film, the look, the board (items.Circuit: the PCB, the bus,
the 36 stations' zones, the 6 U chips and the 6 J section headers), the caption mask and the `ctx` every chapter gets,
then calls chapters/ch01.py ... ch06.py and chapters/finale.py in order. A chapter module that does not exist yet is
replaced by a placeholder (camera keys along its stations), so the film always builds and any chapter can be probed
alone.

    READ STATE.md AND LAYOUT.md FIRST.  One chapter = one module:  chapters/chNN.py  ->  build(film, doc, ctx)

The board (world px; 4K px at zoom 1, a 16:9 frame at zoom z shows 3840/z x 2160/z; station 1A = (0, 0)):

    Column c = chapter c + 1 at x = c * 5200; rows r = 0..5 at y = r * 2700. Odd chapters travel DOWN their column
    (station A at the top, row 0), even chapters UP (station A at the bottom, row 5). The turn rows: y = -2700 (top)
    and y = 16,200 (bottom). Chapter n's U chip (its payoff) sits at the END of its column on a turn row; chapter n+1's
    J section header sits at the START of the next column on the same turn row. J1 sits above station 1A.
    Zones are UPRIGHT 3800 x 1760 (content box 3600 x 1600) centred on the bus: ctx.st(ch, k).
    Between two chapters scene.py owns the camera (the TURN, in the 2.0 s pause): the chapter's payoff is etched into
    its U chip, the camera follows the bus to the next J header, its LED lights, then the chapter takes over.
    The bus LIGHTS UP behind the camera by itself (items.Circuit.lit_s samples the camera path).
"""
import importlib.util
import math
import pathlib
import sys
import types

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[0] / "_kit"))          # films/_kit (shared kit)
sys.path.insert(0, str(HERE))                              # this film: facts.py, items.py
import kit                                                 # noqa: E402
from kit import Cam, Num, Timing, Txt                      # noqa: E402
from engine import LOOKS, Film                             # noqa: E402

import facts as F                                          # noqa: E402  (re-runs the old spec's asserts on import)
from items import (ACCENT, CHIP_H, CHIP_W, CX, GHOST, INK, MAT, MUTE, NCOL, NROW, RY, Y_BOT, Y_TOP, ZONE_H, ZONE_W,  # noqa: E402
                   BoardBand, ChipMark, Circuit, Etch, SectionLit)

# the look: the engine's charcoal finish over the dark bench mat (the board itself is items.Circuit)
LOOK = dict(LOOKS["charcoal"], bg=MAT, grade=(1.0, 1.0, 1.0), grain=0.02, glow=0.2, vignette=0.38, curve=0.2, dim=(4, 15, 11))
SW, SH = 3600, 1600               # a station's content box (inside its zone, 3800 x 1760)
NST = 6                           # stations per chapter
SAFE = 0.74                       # heroes stay in the top 74 % of the frame (captions take the bottom 26 %)
LINES = {1: (1, 20), 2: (21, 37), 3: (38, 50), 4: (51, 72), 5: (73, 90), 6: (91, 107)}         # first, last line id
FINALE = (108, 109)
MARGIN_X, MARGIN_Y = 2800.0, 2600.0                        # board margin beyond the outer zones / turn rows (the turns'
                                                           # holds must not see the board's edge, holes or legend)
EXTENT = (-ZONE_W / 2 - MARGIN_X, Y_TOP - CHIP_H / 2 - MARGIN_Y,
          (NCOL - 1) * CX + ZONE_W / 2 + MARGIN_X, Y_BOT + CHIP_H / 2 + MARGIN_Y)
BOARD = EXTENT
B_CX, B_CY = (EXTENT[0] + EXTENT[2]) / 2, (EXTENT[1] + EXTENT[3]) / 2
Z_END = 0.0535                                             # the final zoom: the whole board in the left 56 % of the frame
END_AT = (0.305, 0.39)                                     # where the board's centre sits in the final frame (x, y fractions)
CAM_END = (B_CX + (0.5 - END_AT[0]) * kit.FW / Z_END, B_CY + (0.5 - END_AT[1]) * 2160.0 / Z_END)
P_END = (B_CX + (0.60 - END_AT[0]) * kit.FW / Z_END, B_CY)  # the point 60 % across (nothing to its right in the end screen)
_bw, _bh = (EXTENT[2] - EXTENT[0]) * Z_END / kit.FW, (EXTENT[3] - EXTENT[1]) * Z_END / 2160.0
assert END_AT[0] + _bw / 2 < 0.57 and END_AT[0] - _bw / 2 > 0.04, _bw      # board: 5 %..56 % across
assert END_AT[1] + _bh / 2 < 0.78 and END_AT[1] - _bh / 2 > 0.04, _bh      # above the captions
LEGEND = "HOW CREDIT CARD COMPANIES REALLY MAKE MONEY  ·  ONE PAD = $1 BILLION  ·  DRAWN FOR THIS VIDEO, NOT A REAL BOARD"


def col_x(ch):
    return (ch - 1) * CX


def st_xy(ch, k):
    """centre of station k (0..5, VISITING order) of chapter ch: odd chapters down their column, even ones up"""
    row = k if ch % 2 == 1 else NROW - 1 - k
    return col_x(ch), row * RY


def uchip_xy(ch):
    """chapter ch's U chip (its payoff): at the END of its column"""
    return col_x(ch), (Y_BOT if ch % 2 == 1 else Y_TOP)


def jsec_xy(ch):
    """chapter ch's J section header: at the START of its column"""
    return col_x(ch), (Y_TOP if ch % 2 == 1 else Y_BOT)


def bus_points():
    pts = [jsec_xy(1)]
    for ch in range(1, NCOL + 1):
        pts.append(uchip_xy(ch))
        if ch < NCOL:
            pts.append(jsec_xy(ch + 1))
    return pts


def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    film.items.remove(film.board)                          # the engine's tiled board: items.Circuit draws everything
    S = kit.use_look("charcoal")
    kit._cur.update(ink=INK, mute=MUTE, accent=ACCENT, good=ACCENT, bad=ACCENT, panel=(24, 26, 29), rail=GHOST,
                    on_accent=(6, 30, 52), dim=LOOK["dim"], shadow=True, glow=0.0)
    for k_ in ("ink", "mute", "accent", "good", "bad", "panel", "rail", "on_accent", "dim"):
        setattr(S, k_, kit._cur[k_])
    cam = Cam(film, "long", at=0.40)                       # a hero point sits 50 % across, 40 % down

    def st(ch, k=0):
        return st_xy(ch, k)

    def along(ch, k=5):
        """unit vector of the bus's direction of travel at a station of chapter ch (down for odd, up for even)"""
        return (0.0, 1.0) if ch % 2 == 1 else (0.0, -1.0)

    def fit(w, h, margin=0.90):
        return margin * min(kit.FW / w, SAFE * 2160.0 / h)

    def frame(t, x, y, w=SW, h=SH, zoom=None, rot=0.0, strength=0.2, radius=None, light=None):
        """Camera + light key that frames a block (centre x, y; size w x h) inside the safe box. Returns the zoom."""
        z = zoom or fit(w, h)
        cam(t, x, y, z, rot, radius=radius or max(w, h) * 0.8, strength=strength, at=0.39, ax=0.5, light=light)
        return z

    def head(text, x, y, t, size=110, **k):
        """A station's small header line (pale green-grey, tracked)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", MUTE), track=k.pop("track", 0.07), **k))

    def note(text, x, y, t, size=84, **k):
        """A source / assumption line (the smallest type allowed: 84)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", MUTE), track=k.pop("track", 0.06), **k))

    def Land(x, y, size, value, t, **k):
        """A FACT that lands at once on its word: no roll (start = value), so no frame ever shows a passing number.
        Before t it shows breathing blue question marks if spin_from= is given."""
        return Num(x, y, size, value, t, dur=0.01, start=value, **k)

    def t0(ch):
        return L(LINES[ch][0])

    def t1(ch):
        return E(LINES[ch][1])

    # ---------------------------------------------------------------- the board: mat, PCB, bus, zones, chips, sections
    zones = [(*st(ch, k), f"{ch}{'ABCDEF'[k]}") for ch in range(1, NCOL + 1) for k in range(NST)]
    chips = [(*uchip_xy(ch), f"U{ch}") for ch in range(1, NCOL + 1)]
    sections = [(*jsec_xy(ch), F.CHAPTERS[ch][0], F.CHAPTERS[ch][1], F.CHAPTERS[ch][2], f"J{ch}") for ch in range(1, NCOL + 1)]
    board = film.add(Circuit(zones, chips, sections, bus_points(), EXTENT, legend=LEGEND))
    board.film = film                                      # the lit bus follows the camera (items.Circuit.lit_s)
    ctx = types.SimpleNamespace(
        film=film, doc=doc, T=T, L=L, E=E, W=W, S=S, F=F, cam=cam, frame=frame, fit=fit, st=st, uchip=uchip_xy,
        jsec=jsec_xy, along=along, head=head, note=note, Land=Land, t0=t0, t1=t1, add=film.add,
        INK=INK, MUTE=MUTE, ACCENT=ACCENT, GHOST=GHOST, SW=SW, SH=SH, NST=NST, SAFE=SAFE, LINES=LINES, FINALE=FINALE,
        BOARD=BOARD, B_CX=B_CX, B_CY=B_CY, P_END=P_END, Z_END=Z_END, CAM_END=CAM_END, END_AT=END_AT, board=board,
        t_final=E(LINES[6][1]) + 0.1, marks={}, built=[], missing=[])

    # ---------------------------------------------------------------- the caption mask: the plain board over the bottom 20 %
    ctx.band = film.add(BoardBand(film, board, top=0.80, soft=0.03))

    # ---------------------------------------------------------------- the payoffs (U chips) and the section LEDs (J)
    for ch in range(1, NCOL + 1):
        ux, uy = uchip_xy(ch)
        kick, line, acc = F.PAYOFF[ch]
        t_h = t1(ch) + 0.30 if ch < NCOL else ctx.t_final
        ctx.marks[ch] = film.add(ChipMark(ux, uy, t_h, kicker=kick, line=line, accent=acc))
        ctx.marks[ch].etch = film.add(Etch(ux, uy, CHIP_W - 400, CHIP_H - 300, t_h))
    for ch in range(2, NCOL + 1):
        jx, jy = jsec_xy(ch)
        film.add(SectionLit(jx, jy, t0(ch) - 0.30, F.CHAPTERS[ch][0]))
        film.add(Etch(jx, jy, CHIP_W, CHIP_H, t0(ch) - 0.30, sfx=False, shake=False, flash=0.15))
    film.add(SectionLit(*jsec_xy(1), -1.0, F.CHAPTERS[1][0], sfx=False))       # J1 is lit from the start

    # ---------------------------------------------------------------- chapters
    for ch in range(1, NCOL + 1):
        path = HERE / "chapters" / f"ch{ch:02d}.py"
        if path.exists():
            spec = importlib.util.spec_from_file_location(f"l025_ch{ch:02d}", path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            mod.build(film, doc, ctx)
            ctx.built.append(ch)
        else:
            _placeholder(film, ctx, ch)
            ctx.missing.append(ch)

    # ---------------------------------------------------------------- the turns between chapters (owned by the scaffold)
    # In the 2.0 s pause after chapter ch: the camera follows the bus to the U chip (etched at E + 0.30), holds it,
    # follows the bus along the turn row to the next J header and holds it while its LED lights (L(next) - 0.30). The
    # aim leans a little along the bus, so the hold shows where the bus goes next.
    for ch in range(1, NCOL):
        a_, b_ = t1(ch), t0(ch + 1)
        (ux, uy), (jx, jy), (nx, ny) = uchip_xy(ch), jsec_xy(ch + 1), st(ch + 1, 0)
        lift = 0.08 * 2160 / 0.62                               # the sign sits at about 42 % down (above the captions)
        dx, dy = jx - ux, jy - uy
        film.cam(a_ + 0.55, ux + 0.05 * dx, uy + 0.05 * dy + lift, 0.62, 0.0)
        film.focus(a_ + 0.55, ux, uy, 3600, 0.12)
        film.cam(a_ + 0.85, ux + 0.07 * dx, uy + 0.07 * dy + lift, 0.63, 0.0)
        film.focus(a_ + 0.85, ux, uy, 3600, 0.12)
        ex_, ey_ = nx - jx, ny - jy
        film.cam(b_ - 0.45, jx + 0.03 * ex_, jy + 0.03 * ey_ + lift, 0.60, 0.0)
        film.focus(b_ - 0.45, jx, jy, 3600, 0.12)
        film.cam(b_ - 0.10, jx + 0.05 * ex_, jy + 0.05 * ey_ + lift, 0.61, 0.0)
        film.focus(b_ - 0.10, jx, jy, 3600, 0.12)
        assert ctx.marks[ch].t_in < a_ + 0.55 and b_ - 0.45 > a_ + 0.85 + 0.5, (ch, a_, b_)

    path = HERE / "chapters" / "finale.py"
    if path.exists():
        spec = importlib.util.spec_from_file_location("l025_finale", path)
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
        film.add(Txt(f"CHAPTER {ch}  ·  STATION {'ABCDEF'[k]}  ·  LINES {lo}–{hi}  ·  TO BUILD", x, y, 170, ctx.t0(ch) - 1.0,
                     rgb=ctx.MUTE, max_w=3300))
        ctx.frame(a + (b - a) * k / (ctx.NST - 1), x, y, strength=0.15)


def _placeholder_finale(film, ctx):
    """No finale yet: from chapter 6's last key (line 107 ends; its gap_after is the pull-back), the camera lifts off
    the U6 chip and pulls back until the whole board sits LEFT of the middle (its centre at END_AT, 5-56 % across, above
    the captions); from the end screen's start (L(108) - 0.4) nothing enters the right 40 %. Lines 108-109 are spoken
    over the whole board. Replace with chapters/finale.py."""
    zf = ctx.Z_END
    x6, y6 = ctx.uchip(6)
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
    film.focus(t_b, ctx.B_CX, ctx.B_CY, 40000, 0.02)
    # the hold: a slow push-in about the board's centre (its right edge stays left of 57 %)
    z2 = zf * 1.012
    ex, ey = ctx.END_AT
    film.cam(film.duration, ctx.B_CX + (0.5 - ex) * kit.FW / z2, ctx.B_CY + (0.5 - ey) * 2160.0 / z2, z2, 0.0)
    film.focus(film.duration, ctx.B_CX, ctx.B_CY, 40000, 0.02)
