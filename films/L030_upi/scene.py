r"""L030_upi  HOW INDIA'S UPI WORKS: 800 MILLION PAYMENTS A DAY   16:9 long film (1920x1080),
THE EXCHANGE look: a 1970s telephone-exchange switchboard seen face-on under one lamp: a long cabinet of oiled TEAK on a
dark distempered wall; its face is black BAKELITE filled with JACK FIELDS (brass-ringed jacks, an opal lamp cap over
each, ivory designation strips), with generic exchange hardware between the stations (hanging patch cords with brass
plugs, lever keys, an operator's rotary dial, a bell, call meters, card holders, a fuse panel). The stations are
POSITIONS: satin black Bakelite faces in chrome rims, one ROW of six per chapter (odd rows visited left -> right, even
rows right -> left). Under every row runs THE TRUNK LINE (a chrome rail with a row of lamp caps): the route through the
film; behind the camera its lamps LIGHT GREEN, a lead lamp running ahead. Signs at the row ends: J = ivory enamel
(numeral, title, sub; the numeral repainted green as the chapter starts), U = ivory under a black DROP SHUTTER that falls
when the chapter ends (the payoff). The whole board's jack-field lamps flicker with the story (ctx.glow_keys): a blaze
at frame 0, nearly dark "ten years ago", a trickle in 2016, a blaze by the curve. Ivory type on black; ONE accent:
GREEN (a lit lamp = a payment that went through; the key figure of a line). The unit: ONE LAMP = one unit, said on every
panel (lamps compared side by side share one pitch: one scale).

Built in stages. This file is the SCAFFOLD: it makes the Film, the look, the board (items.ExchangeBoard: the wall, the
cabinet, the jack fields, the hardware, the trunk line, the 36 positions, the 6 U signs and the 6 J signs), the caption
mask and the `ctx` every chapter gets, then calls chapters/ch01.py ... ch06.py and chapters/finale.py in order. A chapter
module that does not exist yet is replaced by a placeholder (camera keys along its positions), so the film always builds
and any chapter can be probed.

    READ STATE.md AND LAYOUT.md FIRST.  One chapter = one module:  chapters/chNN.py  ->  build(film, doc, ctx)

The board (world px; 4K px at zoom 1, a 16:9 frame at zoom z shows 3840/z x 2160/z; position 1A = (0, 0)):

    Row r = chapter r + 1 at y = r * 2700; columns c = 0..5 at x = c * 5400. Odd chapters travel RIGHT along their row
    (position A at the left, column 0), even chapters LEFT (position A at the right, column 5). The two sign columns:
    x = -5400 (left) and x = 32,400 (right). Chapter n's U sign (its payoff) sits at the END of its row; chapter n+1's
    J sign (numeral, title, sub) sits right under it, at the START of the next row. J1 sits left of position 1A.
    Positions are 3800 x 1760 (content box 3600 x 1600) centred on ctx.st(ch, k). THE TRUNK LINE runs 1230 px below each
    row's centre (under the burned captions at the position zoom) and turns 2300 px beyond the sign columns.
    Between two chapters scene.py owns the camera (the TURN, in the 2.8 s pause): the chapter's payoff is revealed on its
    U sign (the drop shutter falls), the camera follows the trunk line down to the next J sign, its numeral is repainted
    green, then the chapter takes over. The trunk line LIGHTS behind the camera by itself (ExchangeBoard.lit_s).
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
from items import (CORNER_DX, FACE, GHOST, INK, LABEL_H, LABEL_W, LAMP, LAMP_DEEP, MUTE, NCOL, NROW, PRINT, RY,  # noqa: E402
                   SEAM_DY, WALL, X_LEFT, X_RIGHT, BoardBand, DropMark, ExchangeBoard, Flash, LabelLit,
                   rounded_polyline)

# the look: one lamp over a switchboard in a dark exchange hall (the board itself is items.ExchangeBoard)
LOOK = dict(LOOKS["charcoal"], bg=WALL, grade=(1.03, 1.0, 0.97), grain=0.025, glow=0.16, vignette=0.62, curve=0.12,
            dim=(5, 5, 5))
SW, SH = 3600, 1600               # a position's content box (inside its chrome rim, 3800 x 1760)
NST = 6                           # positions per chapter
SAFE = 0.74                       # heroes stay in the top 74 % of the frame (captions take the bottom 26 %)
LINES = {1: (1, 17), 2: (18, 35), 3: (36, 48), 4: (49, 67), 5: (68, 82), 6: (83, 100)}      # first, last line id
FINALE = (101, 102)
MARGIN_X, MARGIN_Y = 3600.0, 2800.0                        # the wall's margin beyond the sign columns / outer rows
EXTENT = (X_LEFT - LABEL_W / 2 - MARGIN_X, -RY / 2 - 1500 - MARGIN_Y * 0.55,
          X_RIGHT + LABEL_W / 2 + MARGIN_X, (NROW - 1) * RY + SEAM_DY + MARGIN_Y)
BOARD = EXTENT
B_CX, B_CY = (EXTENT[0] + EXTENT[2]) / 2, (EXTENT[1] + EXTENT[3]) / 2
B_W, B_H = EXTENT[2] - EXTENT[0], EXTENT[3] - EXTENT[1]
END_AT = (0.305, 0.37)                                     # where the board's centre sits in the final frame (x, y fractions)
Z_END = 0.48 * kit.FW / B_W                                # the final zoom: the whole switchboard in the left 55 % of the frame
CAM_END = (B_CX + (0.5 - END_AT[0]) * kit.FW / Z_END, B_CY + (0.5 - END_AT[1]) * 2160.0 / Z_END)
P_END = (B_CX + (0.60 - END_AT[0]) * kit.FW / Z_END, B_CY)  # the point 60 % across (nothing to its right in the end screen)
_bw, _bh = B_W * Z_END / kit.FW, B_H * Z_END / 2160.0
assert END_AT[0] + _bw / 2 < 0.56 and END_AT[0] - _bw / 2 > 0.04, _bw      # the board: 6 %..55 % across
assert END_AT[1] + _bh / 2 < 0.74 and END_AT[1] - _bh / 2 > 0.04, _bh      # above the captions
LEGEND = F.LEGEND


def row_y(ch):
    return (ch - 1) * RY


def st_xy(ch, k):
    """centre of position k (0..5, VISITING order) of chapter ch: odd chapters left -> right, even ones right -> left"""
    col = k if ch % 2 == 1 else NCOL - 1 - k
    return col * 5400.0, row_y(ch)


def ulabel_xy(ch):
    """chapter ch's U sign (its payoff): at the END of its row"""
    return (X_RIGHT if ch % 2 == 1 else X_LEFT), row_y(ch)


def jlabel_xy(ch):
    """chapter ch's J sign (numeral, title, sub): at the START of its row"""
    return (X_LEFT if ch % 2 == 1 else X_RIGHT), row_y(ch)


def seam_y(ch):
    return row_y(ch) + SEAM_DY


def seam_points():
    """The trunk line's centre line: in from the board's top-left, down to row 1, then along every row (turning 2300 px
    beyond the sign columns), ending past U6 at the left, down toward the board's edge; corners rounded."""
    xl, xr = X_LEFT - CORNER_DX, X_RIGHT + CORNER_DX
    pts = [(xl, EXTENT[1] + 1600), (xl, seam_y(1))]
    for ch in range(1, NROW + 1):
        x_end = xr if ch % 2 == 1 else xl
        pts.append((x_end, seam_y(ch)))
        if ch < NROW:
            pts.append((x_end, seam_y(ch + 1)))
    pts.append((xl, EXTENT[3] - 1500))
    return rounded_polyline(pts)


def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    film.items.remove(film.board)                          # the engine's tiled board: items.ExchangeBoard draws everything
    S = kit.use_look("charcoal")
    kit._cur.update(ink=INK, mute=MUTE, accent=LAMP, good=LAMP, bad=LAMP, panel=FACE, rail=GHOST,
                    on_accent=PRINT, dim=LOOK["dim"], glow=0.0)
    for k_ in ("ink", "mute", "accent", "good", "bad", "panel", "rail", "on_accent", "dim"):
        setattr(S, k_, kit._cur[k_])
    cam = Cam(film, "long", at=0.40)                       # a hero point sits 50 % across, 40 % down

    def st(ch, k=0):
        return st_xy(ch, k)

    def along(ch, k=5):
        """unit vector of the route's direction of travel along chapter ch's row (right for odd, left for even)"""
        return (1.0, 0.0) if ch % 2 == 1 else (-1.0, 0.0)

    def fit(w, h, margin=0.90):
        return margin * min(kit.FW / w, SAFE * 2160.0 / h)

    def frame(t, x, y, w=SW, h=SH, zoom=None, rot=0.0, strength=0.3, radius=None, light=None):
        """Camera + lamp key that frames a block (centre x, y; size w x h) inside the safe box. Returns the zoom."""
        z = zoom or fit(w, h)
        cam(t, x, y, z, rot, radius=radius or max(w, h) * 0.8, strength=strength, at=0.39, ax=0.5, light=light)
        return z

    def head(text, x, y, t, size=110, **k):
        """A position's small header line (grey, tracked)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", MUTE), track=k.pop("track", 0.07), **k))

    def note(text, x, y, t, size=86, **k):
        """A source / assumption line (the smallest type allowed: 86 world px = 24 px Teko caps at 1080p)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", MUTE), track=k.pop("track", 0.06), **k))

    def Land(x, y, size, value, t, **k):
        """A FACT that lands at once on its word: no roll (start = value), so no frame ever shows a passing number.
        Before t it shows breathing question marks if spin_from= is given."""
        return Num(x, y, size, value, t, dur=0.01, start=value, **k)

    def t0(ch):
        return L(LINES[ch][0])

    def t1(ch):
        return E(LINES[ch][1])

    # ---------------------------------------------------------------- the board: wall, cabinet, jacks, hardware, trunk line, positions, signs
    zones = [(*st(ch, k), f"{ch}{'ABCDEF'[k]}") for ch in range(1, NROW + 1) for k in range(NST)]
    ulabels = [(*ulabel_xy(ch), f"U{ch}") for ch in range(1, NROW + 1)]
    jlabels = [(*jlabel_xy(ch), F.CHAPTERS[ch][0], F.CHAPTERS[ch][1], F.CHAPTERS[ch][2], f"J{ch}") for ch in range(1, NROW + 1)]
    board = film.add(ExchangeBoard(zones, ulabels, jlabels, seam_points(), EXTENT, legend=LEGEND))
    board.film = film                                      # the trunk line lights behind the camera (ExchangeBoard.lit_s)

    # ---------------------------------------------------------------- the exchange's lamps follow the story (glow keys)
    # (t, g): g = the share of jack-field lamps lit at a moment (0..1). Chapters may add keys inside their own time range
    # (ctx.glow_keys.append((t, g))); the board interpolates linearly between keys, sorted. Stage 1's plan:
    #   frame 0 .. line 8: a blaze (the exchange today, 9,500 payments a second) -> "Ten years ago" (line 10): nearly dark
    #   -> chapter II: a few lamps (the pilot, the trickle) -> III: a jump after 8 Nov 2016 -> IV: rising with the curve
    #   -> V, VI and the finale: a blaze.
    glow_keys = [(-1.0, 0.42), (W(10, "Ten") - 0.2, 0.42), (W(10, "Ten") + 1.0, 0.012), (t1(1), 0.012),
                 (t0(2), 0.006), (t1(2), 0.02), (t0(3), 0.02), (t0(3) + 6.0, 0.06), (t1(3), 0.10), (t0(4), 0.12),
                 (t1(4), 0.45), (t0(5), 0.45), (E(LINES[6][1]), 0.45), (doc.duration + 1.0, 0.55)]

    def glow(t, _k=glow_keys):
        ks = sorted(_k)
        if t <= ks[0][0]:
            return ks[0][1]
        for (ta, ga), (tb, gb) in zip(ks, ks[1:]):
            if ta <= t <= tb:
                return ga + (gb - ga) * (t - ta) / max(1e-6, tb - ta)
        return ks[-1][1]
    board.glow = glow

    ctx = types.SimpleNamespace(
        film=film, doc=doc, T=T, L=L, E=E, W=W, S=S, F=F, cam=cam, frame=frame, fit=fit, st=st, ulabel=ulabel_xy,
        jlabel=jlabel_xy, along=along, seam_y=seam_y, head=head, note=note, Land=Land, t0=t0, t1=t1, add=film.add,
        INK=INK, MUTE=MUTE, ACCENT=LAMP, ACCENT_DEEP=LAMP_DEEP, GHOST=GHOST, SW=SW, SH=SH, NST=NST, SAFE=SAFE,
        LINES=LINES, FINALE=FINALE, BOARD=BOARD, B_CX=B_CX, B_CY=B_CY, P_END=P_END, Z_END=Z_END, CAM_END=CAM_END,
        END_AT=END_AT, board=board, glow_keys=glow_keys, t_final=E(LINES[6][1]) + 0.1, marks={}, built=[], missing=[])

    # ---------------------------------------------------------------- the caption mask: the plain board over the bottom 20 %
    ctx.band = film.add(BoardBand(film, board, top=0.80, soft=0.03))

    # ---------------------------------------------------------------- the payoffs (U signs) and the J numerals
    for ch in range(1, NROW + 1):
        ux, uy = ulabel_xy(ch)
        kick, line, acc = F.PAYOFF[ch]
        t_h = t1(ch) + 0.30 if ch < NROW else ctx.t_final
        ctx.marks[ch] = film.add(DropMark(ux, uy, t_h, kicker=kick, line=line, accent=acc, board=board))
        ctx.marks[ch].tack = film.add(Flash(ux, uy, LABEL_W - 200, LABEL_H - 200, t_h))
    for ch in range(2, NROW + 1):
        jx, jy = jlabel_xy(ch)
        film.add(LabelLit(jx, jy, t0(ch) - 0.30, F.CHAPTERS[ch][0]))
        film.add(Flash(jx, jy, LABEL_W, LABEL_H, t0(ch) - 0.30, sfx=False, shake=False, flash=0.12))
    film.add(LabelLit(*jlabel_xy(1), -1.0, F.CHAPTERS[1][0], sfx=False))         # J1 is lit from the start

    # ---------------------------------------------------------------- chapters
    for ch in range(1, NROW + 1):
        path = HERE / "chapters" / f"ch{ch:02d}.py"
        if path.exists():
            spec = importlib.util.spec_from_file_location(f"l030_ch{ch:02d}", path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            mod.build(film, doc, ctx)
            ctx.built.append(ch)
        else:
            _placeholder(film, ctx, ch)
            ctx.missing.append(ch)

    # ---------------------------------------------------------------- the turns between chapters (owned by the scaffold)
    # In the 2.8 s pause after chapter ch: the camera follows the trunk line to the U sign (the shutter falls at E + 0.30),
    # holds it (E + 0.55 .. E + 1.10: the words are readable for about 0.8 s), follows the line DOWN to the next J sign and
    # holds it while its numeral is repainted green (L(next) - 0.30). The U hold leans a little down (toward the J
    # sign); the J hold does not lean (position A is 5,400 px away).
    for ch in range(1, NROW):
        a_, b_ = t1(ch), t0(ch + 1)
        (ux, uy), (jx, jy) = ulabel_xy(ch), jlabel_xy(ch + 1)
        lift = 0.08 * 2160 / 0.62                               # the sign sits at about 42 % down (above the captions)
        dy = jy - uy
        film.cam(a_ + 0.55, ux, uy + 0.04 * dy + lift, 0.62, 0.0)
        film.focus(a_ + 0.55, ux, uy, 3600, 0.28)
        film.cam(a_ + 1.10, ux, uy + 0.06 * dy + lift, 0.63, 0.0)
        film.focus(a_ + 1.10, ux, uy, 3600, 0.28)
        film.cam(b_ - 0.45, jx, jy + lift, 0.60, 0.0)
        film.focus(b_ - 0.45, jx, jy, 3600, 0.28)
        film.cam(b_ - 0.10, jx, jy + lift, 0.61, 0.0)
        film.focus(b_ - 0.10, jx, jy, 3600, 0.28)
        assert ctx.marks[ch].t_in < a_ + 0.55 and b_ - 0.45 > a_ + 1.10 + 0.5, (ch, a_, b_)

    path = HERE / "chapters" / "finale.py"
    if path.exists():
        spec = importlib.util.spec_from_file_location("l030_finale", path)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        mod.build(film, doc, ctx)
    else:
        _placeholder_finale(film, ctx)
    film.fade_in = 0.0                                     # frame 0 is the hook
    film.fade_out = 0.6
    film.ctx = ctx
    return film


def _placeholder(film, ctx, ch):
    """A chapter that is not built yet: the camera visits its six positions in turn over its line range."""
    lo, hi = ctx.LINES[ch]
    a, b = ctx.t0(ch) + 0.55, ctx.t1(ch) - 0.15
    for k in range(ctx.NST):
        x, y = ctx.st(ch, k)
        film.add(Txt(f"CHAPTER {ch}  ·  POSITION {ch}{'ABCDEF'[k]}  ·  LINES {lo}–{hi}  ·  TO BUILD", x, y, 170,
                     ctx.t0(ch) - 1.0, rgb=ctx.MUTE, max_w=3300))
        ctx.frame(a + (b - a) * k / (ctx.NST - 1), x, y, strength=0.2)


def _placeholder_finale(film, ctx):
    """No finale yet: from chapter 6's last key (line 100 ends; its gap_after is the lift-off), the camera lifts off
    the U6 sign and pulls back until the whole switchboard sits LEFT of the middle (its centre at END_AT, 6-55 %
    across, above the captions); from the end screen's start (L(101) - 0.4) nothing enters the right 40 %. Lines
    101-102 are spoken over the whole board. Replace with chapters/finale.py."""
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
    film.focus(t_b, ctx.B_CX, ctx.B_CY, 60000, 0.02)
    z2 = zf * 1.012
    ex, ey = ctx.END_AT
    film.cam(film.duration, ctx.B_CX + (0.5 - ex) * kit.FW / z2, ctx.B_CY + (0.5 - ey) * 2160.0 / z2, z2, 0.0)
    film.focus(film.duration, ctx.B_CX, ctx.B_CY, 60000, 0.02)
