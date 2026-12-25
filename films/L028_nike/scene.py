r"""L028_nike  HOW PHIL KNIGHT BUILT NIKE, AND NEARLY RAN OUT OF CASH   16:9 long film (1920x1080),
THE PATTERN BENCH look: a shoemaker's pattern-cutting bench seen from straight above under one warm lamp: a dark walnut
bench, one big vegetable-tanned HIDE on it, the tools of the trade between the work; the stations are manila PATTERN
CARDS laid on the hide, one ROW of six cards per chapter (odd rows visited left -> right, even rows right -> left); ONE
SEAM runs under every row and turns at the ends: the route through the film, pricked into the hide and STITCHED in BLUE
waxed thread behind the camera, a steel harness needle leading; dark brown ink on the manila; ONE accent: BLUE (Blue
Ribbon blue: cash, the key figure). The unit: ONE STUD of a rubber sole sheet (Bowerman's waffle idea, drawn generic) =
$1,000 / $1 MILLION / $1 BILLION as each card says (black rubber = sales, blue = cash, gum = owed, a hole = cash missing).

Built in stages. This file is the SCAFFOLD: it makes the Film, the look, the board (items.BenchBoard: the bench, the
hide, the tools, the seam, the 36 cards, the 6 U tags and the 6 J tags), the caption mask and the `ctx` every chapter
gets, then calls chapters/ch01.py ... ch06.py and chapters/finale.py in order. A chapter module that does not exist yet
is replaced by a placeholder (camera keys along its cards), so the film always builds and any chapter can be probed.

    READ STATE.md AND LAYOUT.md FIRST.  One chapter = one module:  chapters/chNN.py  ->  build(film, doc, ctx)

The board (world px; 4K px at zoom 1, a 16:9 frame at zoom z shows 3840/z x 2160/z; card 1A = (0, 0)):

    Row r = chapter r + 1 at y = r * 2700; columns c = 0..5 at x = c * 5400. Odd chapters travel RIGHT along their row
    (card A at the left, column 0), even chapters LEFT (card A at the right, column 5). The two tag columns:
    x = -5400 (left) and x = 32,400 (right). Chapter n's U tag (its payoff) sits at the END of its row; chapter n+1's
    J tag (numeral, title, dates) sits right under it, at the START of the next row. J1 sits left of card 1A.
    Cards are 3800 x 1760 (content box 3600 x 1600) centred on ctx.st(ch, k). The SEAM runs 1230 px below each row's
    centre (under the burned captions at the card zoom) and turns 2300 px beyond the tag columns.
    Between two chapters scene.py owns the camera (the TURN, in the 2.8 s pause): the chapter's payoff is stamped into
    its U tag, the camera follows the seam down to the next J tag, its numeral is foil-stamped blue, then the chapter
    takes over. The seam is STITCHED behind the camera by itself (items.BenchBoard.lit_s samples the camera path).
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

import facts as F                                          # noqa: E402  (re-runs the old spec's asserts on import)
from items import (BLUE, BLUE_DEEP, CORNER_DX, CX, GHOST, INK, LABEL_H, LABEL_W, MANILA, MUTE, NCOL, NROW, RY,  # noqa: E402
                   SEAM_DY, WALNUT, X_LEFT, X_RIGHT, BenchBoard, BoardBand, Flash, LabelLit, LabelMark,
                   rounded_polyline)

# the look: one warm lamp over a pattern bench (the board itself is items.BenchBoard; the engine's tiled board is removed)
LOOK = dict(LOOKS["studio"], bg=WALNUT, grade=(1.025, 1.0, 0.965), grain=0.02, glow=0.06, vignette=0.6, curve=0.16,
            dim=(26, 17, 12))
SW, SH = 3600, 1600               # a card's content box (inside its pattern board, 3800 x 1760)
NST = 6                           # cards per chapter
SAFE = 0.74                       # heroes stay in the top 74 % of the frame (captions take the bottom 26 %)
LINES = {1: (1, 18), 2: (19, 29), 3: (30, 41), 4: (42, 54), 5: (55, 69), 6: (70, 91)}      # first, last line id
FINALE = (92, 93)
MARGIN_X, MARGIN_Y = 3600.0, 2800.0                        # the hide's margin beyond the tag columns / outer rows
EXTENT = (X_LEFT - LABEL_W / 2 - MARGIN_X, -RY / 2 - 1500 - MARGIN_Y * 0.55,
          X_RIGHT + LABEL_W / 2 + MARGIN_X, (NROW - 1) * RY + SEAM_DY + MARGIN_Y)
BOARD = EXTENT
B_CX, B_CY = (EXTENT[0] + EXTENT[2]) / 2, (EXTENT[1] + EXTENT[3]) / 2
B_W, B_H = EXTENT[2] - EXTENT[0], EXTENT[3] - EXTENT[1]
END_AT = (0.305, 0.37)                                     # where the hide's centre sits in the final frame (x, y fractions)
Z_END = 0.48 * kit.FW / B_W                                # the final zoom: the whole bench work in the left 55 % of the frame
CAM_END = (B_CX + (0.5 - END_AT[0]) * kit.FW / Z_END, B_CY + (0.5 - END_AT[1]) * 2160.0 / Z_END)
P_END = (B_CX + (0.60 - END_AT[0]) * kit.FW / Z_END, B_CY)  # the point 60 % across (nothing to its right in the end screen)
_bw, _bh = B_W * Z_END / kit.FW, B_H * Z_END / 2160.0
assert END_AT[0] + _bw / 2 < 0.56 and END_AT[0] - _bw / 2 > 0.04, _bw      # hide: 6 %..55 % across
assert END_AT[1] + _bh / 2 < 0.74 and END_AT[1] - _bh / 2 > 0.04, _bh      # above the captions
LEGEND = ("HOW PHIL KNIGHT BUILT NIKE · A PATTERN BENCH\n"
          "ONE STUD = $1,000 · $1 MILLION · $1 BILLION, AS MARKED · DOLLARS NOT ADJUSTED FOR INFLATION\n"
          "DRAWN FOR THIS VIDEO · NOT AFFILIATED WITH NIKE · NOT INVESTMENT ADVICE")


def row_y(ch):
    return (ch - 1) * RY


def st_xy(ch, k):
    """centre of card k (0..5, VISITING order) of chapter ch: odd chapters left -> right, even ones right -> left"""
    col = k if ch % 2 == 1 else NCOL - 1 - k
    return col * CX, row_y(ch)


def ulabel_xy(ch):
    """chapter ch's U tag (its payoff): at the END of its row"""
    return (X_RIGHT if ch % 2 == 1 else X_LEFT), row_y(ch)


def jlabel_xy(ch):
    """chapter ch's J tag (numeral, title, dates): at the START of its row"""
    return (X_LEFT if ch % 2 == 1 else X_RIGHT), row_y(ch)


def seam_y(ch):
    return row_y(ch) + SEAM_DY


def seam_points():
    """The route's centre line: in from the hide's top-left, down to row 1's seam, then along every row (turning
    2300 px beyond the tag columns), ending past U6 at the left, down toward the hide's edge; corners rounded."""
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
    film.items.remove(film.board)                          # the engine's tiled board: items.BenchBoard draws everything
    S = kit.use_look("studio")
    kit._cur.update(ink=INK, mute=MUTE, accent=BLUE_DEEP, good=BLUE_DEEP, bad=BLUE_DEEP, panel=MANILA, rail=GHOST,
                    on_accent=(255, 255, 255), dim=LOOK["dim"], shadow=False, glow=0.0)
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
        """A card's small header line (brown-grey, tracked)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", MUTE), track=k.pop("track", 0.07), **k))

    def note(text, x, y, t, size=84, **k):
        """A source / assumption line (the smallest type allowed: 84)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", MUTE), track=k.pop("track", 0.06), **k))

    def Land(x, y, size, value, t, **k):
        """A FACT that lands at once on its word: no roll (start = value), so no frame ever shows a passing number.
        Before t it shows breathing question marks if spin_from= is given."""
        return Num(x, y, size, value, t, dur=0.01, start=value, **k)

    def t0(ch):
        return L(LINES[ch][0])

    def t1(ch):
        return E(LINES[ch][1])

    # ---------------------------------------------------------------- the board: bench, hide, tools, seam, cards, tags
    zones = [(*st(ch, k), f"{ch}{'ABCDEF'[k]}") for ch in range(1, NROW + 1) for k in range(NST)]
    ulabels = [(*ulabel_xy(ch), f"U{ch}") for ch in range(1, NROW + 1)]
    jlabels = [(*jlabel_xy(ch), F.CHAPTERS[ch][0], F.CHAPTERS[ch][1], F.CHAPTERS[ch][2], f"J{ch}") for ch in range(1, NROW + 1)]
    board = film.add(BenchBoard(zones, ulabels, jlabels, seam_points(), EXTENT, legend=LEGEND))
    board.film = film                                      # the seam is stitched behind the camera (items.BenchBoard.lit_s)
    ctx = types.SimpleNamespace(
        film=film, doc=doc, T=T, L=L, E=E, W=W, S=S, F=F, cam=cam, frame=frame, fit=fit, st=st, ulabel=ulabel_xy,
        jlabel=jlabel_xy, along=along, seam_y=seam_y, head=head, note=note, Land=Land, t0=t0, t1=t1, add=film.add,
        INK=INK, MUTE=MUTE, ACCENT=BLUE, ACCENT_DEEP=BLUE_DEEP, GHOST=GHOST, SW=SW, SH=SH, NST=NST, SAFE=SAFE,
        LINES=LINES, FINALE=FINALE, BOARD=BOARD, B_CX=B_CX, B_CY=B_CY, P_END=P_END, Z_END=Z_END, CAM_END=CAM_END,
        END_AT=END_AT, board=board, t_final=E(LINES[6][1]) + 0.1, marks={}, built=[], missing=[])

    # ---------------------------------------------------------------- the caption mask: the plain board over the bottom 20 %
    ctx.band = film.add(BoardBand(film, board, top=0.80, soft=0.03))

    # ---------------------------------------------------------------- the payoffs (U tags) and the J numerals
    for ch in range(1, NROW + 1):
        ux, uy = ulabel_xy(ch)
        kick, line, acc = F.PAYOFF[ch]
        t_h = t1(ch) + 0.30 if ch < NROW else ctx.t_final
        ctx.marks[ch] = film.add(LabelMark(ux, uy, t_h, kicker=kick, line=line, accent=acc))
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
            spec = importlib.util.spec_from_file_location(f"l028_ch{ch:02d}", path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            mod.build(film, doc, ctx)
            ctx.built.append(ch)
        else:
            _placeholder(film, ctx, ch)
            ctx.missing.append(ch)

    # ---------------------------------------------------------------- the turns between chapters (owned by the scaffold)
    # In the 2.8 s pause after chapter ch: the camera follows the seam to the U tag (stamped at E + 0.30), holds it
    # (E + 0.55 .. E + 1.10: the words are readable for about 0.8 s), follows the seam DOWN to the next J tag and
    # holds it while its numeral is foil-stamped blue (L(next) - 0.30). The U hold leans a little down (toward the J
    # tag); the J hold does not lean (card A is 5,400 px away).
    for ch in range(1, NROW):
        a_, b_ = t1(ch), t0(ch + 1)
        (ux, uy), (jx, jy) = ulabel_xy(ch), jlabel_xy(ch + 1)
        lift = 0.08 * 2160 / 0.62                               # the tag sits at about 42 % down (above the captions)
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
        spec = importlib.util.spec_from_file_location("l028_finale", path)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        mod.build(film, doc, ctx)
    else:
        _placeholder_finale(film, ctx)
    film.fade_in = 0.0                                     # frame 0 is the hook
    film.fade_out = 0.6
    film.ctx = ctx
    return film


def _placeholder(film, ctx, ch):
    """A chapter that is not built yet: the camera visits its six cards in turn over its line range."""
    lo, hi = ctx.LINES[ch]
    a, b = ctx.t0(ch) + 0.55, ctx.t1(ch) - 0.15
    for k in range(ctx.NST):
        x, y = ctx.st(ch, k)
        film.add(Txt(f"CHAPTER {ch}  ·  CARD {ch}{'ABCDEF'[k]}  ·  LINES {lo}–{hi}  ·  TO BUILD", x, y, 170, ctx.t0(ch) - 1.0,
                     rgb=ctx.MUTE, max_w=3300))
        ctx.frame(a + (b - a) * k / (ctx.NST - 1), x, y, strength=0.2)


def _placeholder_finale(film, ctx):
    """No finale yet: from chapter 6's last key (line 91 ends; its gap_after is the lift-off), the camera lifts off
    the U6 tag and pulls back until the whole hide sits LEFT of the middle (its centre at END_AT, 6-55 % across,
    above the captions); from the end screen's start (L(92) - 0.4) nothing enters the right 40 %. Lines 92-93 are
    spoken over the whole bench. Replace with chapters/finale.py."""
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
    # the hold: a slow push-in about the hide's centre (its right edge stays left of 56 %)
    z2 = zf * 1.012
    ex, ey = ctx.END_AT
    film.cam(film.duration, ctx.B_CX + (0.5 - ex) * kit.FW / z2, ctx.B_CY + (0.5 - ey) * 2160.0 / z2, z2, 0.0)
    film.focus(film.duration, ctx.B_CX, ctx.B_CY, 60000, 0.02)
