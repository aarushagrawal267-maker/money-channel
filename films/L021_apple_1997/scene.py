"""L021_apple_1997  APPLE IN 1997: HOW A $1 BILLION LOSS BECAME A COMEBACK   16:9 long film (1920x1080), paper look,
ONE red accent (red ink = a loss, a cut, a warning).

Built in stages. This file is the SCAFFOLD: it makes the Film, the shared look, the board (ONE accountant's ledger
sheet lying on a paper desk), the margin labels, the money column and the `ctx` every chapter gets, then calls
chapters/ch01.py ... ch06.py and chapters/finale.py in order. A chapter module that does not exist yet is replaced by
a placeholder (camera keys on its band), so the film always builds and any chapter can be probed on its own.

    READ STATE.md AND LAYOUT.md FIRST.  One chapter = one module:  chapters/chNN.py  ->  build(film, doc, ctx)

The board (world px; 4K px at zoom 1, a 16:9 frame at zoom z shows 3840/z x 2160/z):

    APPLE'S BOOKS (sheet title)                                                     NET INCOME, $ MILLIONS
    ENTRY          | WHAT HAPPENED                                                  | BOTTOM LINE
    ===============|================================================================|===============
    1  THE HOLE    |  k0 ->   k1 ->   k2 ->   k3 ->   k4 ->   k5                    |   (1,045)  red
    ===============|================================================================|===============
    2  THE $427M   |  k0 ->   k1 ->   ...                                           |     (708)  red
    ...            |  (every entry is read LEFT -> RIGHT, like a line of a ledger)  |   ...
    6  WHAT IT     |  k0 ->   ...                                       k5          |  132,175  black, double rule
    Six ENTRIES (bands), one per chapter, pitch 3000 (ctx.BP); six STATIONS per band (box 3600 x 1600), pitch 4600
    (ctx.PX) at x = 0, 4600, ... 23000, always visited left -> right. ctx.st(ch, k) = centre of station k of chapter ch.
    Between two chapters scene.py owns the camera (the TURN): it runs right into the money column, where that
    chapter's bottom line is inked (red in parentheses = a loss), then makes the carriage return: a fast pull-back
    across the sheet and down into the next entry's margin label (number + title + dates), then the chapter takes over.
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
from engine import Film                                    # noqa: E402

import facts as F                                          # noqa: E402  (re-runs the old spec's asserts on import)
from items import INK, MUTE, RED, InkFig, Ledger, LedgerBand, Rule   # noqa: E402

LOOK = "paper"                    # a warm light desk; on it ONE cream ledger sheet with pale blue rules
SW, SH = 3600, 1600               # a station's box (fills the safe box at zoom 0.90)
PX, BP, NST = 4600, 3000, 6       # station pitch along a band, band (entry) pitch, stations per band
SAFE = 0.74                       # heroes stay in the top 74 % of the frame (captions take the bottom 26 %)
XL = -SW / 2 - 500                # the margin column's double red rule (x = -2300)
XR = (NST - 1) * PX + SW / 2 + 500    # the money column's double red rule (x = 25300)
XM0, XM1 = XL - 4400, XR + 4600   # outer edges of the margin column (-6700) and the money column (29900)
XMC = (XR + XM1) / 2              # centre of the money column (27600)
XNC = (XM0 + XL) / 2              # centre of the margin column (-4500)
LINES = {1: (1, 16), 2: (17, 27), 3: (28, 36), 4: (37, 45), 5: (46, 58), 6: (59, 72)}          # first, last line id
FINALE = (73, 74)
TITLES = {1: ("THE", "HOLE"), 2: ("THE $427M", "BET"), 3: ("THE RIVAL'S", "LIFELINE"), 4: ("FOUR", "BOXES"),
          5: ("THE IMAC +", "THE BORING FIX"), 6: ("WHAT IT", "BOUGHT")}
DATES = {1: "FISCAL 1995–1997", 2: "DEC 1996–SEPT 1997", 3: "AUGUST 1997", 4: "1997–1999", 5: "1998", 6: "2001–2026"}
Y_TOP = -BP / 2                                            # top rule of entry 1 (y = -1500)
Y_BOT = Y_TOP + 6 * BP                                     # bottom rule of entry 6 (y = 16500)
HEAD = (Y_TOP - 1150, Y_TOP)                               # the column-head strip (y -2650 .. -1500)
SHEET = (XM0 - 400, Y_TOP - 2900, XM1 + 400, Y_BOT + 600)  # the ledger sheet (-7100, -4400, 30300, 17100)
assert F.BOTTOM_LINE[2][0] == F.Q_1997[1] and TITLES[2][0] == f"THE ${F.NEXT_TOTAL / 1e6:.0f}M"


def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    S = kit.use_look(LOOK)
    kit._cur.update(accent=RED, good=INK, bad=RED, ink=INK, mute=MUTE)   # one accent: red ink; black ink for the rest
    S.accent = S.bad = RED
    S.good = S.ink = INK
    S.mute = MUTE
    cam = Cam(film, "long", at=0.40)                       # a hero point sits 50 % across, 40 % down

    def band_y(ch):
        """y of entry ch's centre line (= the y of all its stations)."""
        return (ch - 1) * BP

    def col_x(c):
        """x of station column c (0 = next to the margin column, 5 = next to the money column)."""
        return c * PX

    def st(ch, k=0):
        """Centre (x, y) of station k (0..NST-1; every entry is read left -> right) of chapter ch."""
        return col_x(k), band_y(ch)

    def rect(ch):
        """(left, top, right, bottom) of a chapter's stations (its six boxes plus a margin)."""
        return col_x(0) - SW / 2 - 100, band_y(ch) - SH / 2 - 100, col_x(NST - 1) + SW / 2 + 100, band_y(ch) + SH / 2 + 100

    def fit(w, h, margin=0.90):
        return margin * min(kit.FW / w, SAFE * 2160.0 / h)

    def frame(t, x, y, w=SW, h=SH, zoom=None, rot=0.0, strength=0.25, radius=None, light=None):
        """Camera + light key that frames a block (centre x, y; size w x h) inside the safe box. Returns the zoom."""
        z = zoom or fit(w, h)
        cam(t, x, y, z, rot, radius=radius or max(w, h) * 0.8, strength=strength, at=0.39, ax=0.5, light=light)
        return z

    def head(text, x, y, t, size=120, **k):
        """A station's small header line (grey, tracked)."""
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

    def sign_xy(ch):
        """Centre of entry ch's margin label (number + title + dates)."""
        return XNC, band_y(ch)

    wall = (SHEET[0] - 900, SHEET[1] - 900, SHEET[2] + 900, SHEET[3] + 900)    # the sheet and a strip of desk
    ctx = types.SimpleNamespace(
        film=film, doc=doc, T=T, L=L, E=E, W=W, S=S, F=F, cam=cam, frame=frame, fit=fit, st=st, band_y=band_y, lane_y=band_y,
        col_x=col_x, rect=rect, head=head, note=note, Land=Land, t0=t0, t1=t1, sign_xy=sign_xy, add=film.add,
        INK=INK, MUTE=MUTE, RED=RED, SW=SW, SH=SH, PX=PX, BP=BP, NST=NST, SAFE=SAFE, XL=XL, XR=XR, XM0=XM0, XM1=XM1,
        XMC=XMC, XNC=XNC, Y_TOP=Y_TOP, Y_BOT=Y_BOT, HEAD=HEAD, SHEET=SHEET, LINES=LINES, TITLES=TITLES, DATES=DATES,
        FINALE=FINALE, t_final=E(LINES[6][1]) + 0.1,       # the final pull-back starts right after line 72 (LAYOUT.md)
        wall=wall, board=wall, signs={}, entries={}, built=[], missing=[])

    # ---------------------------------------------------------------- the ledger sheet (the whole world)
    ctx.ledger = film.add(Ledger(SHEET, rule=375, bands=[Y_TOP + k * BP for k in range(7)], cols=[XL, XR], head=HEAD))
    # the caption mask: desk + plain sheet over the bottom 20 % of the frame (subtitles sit at 82-93 %)
    ctx.band = film.add(LedgerBand(film, ctx.ledger, top=0.80, soft=0.03))

    # the sheet's title and column heads (seen in the turns and the final pull-back)
    hy = Y_TOP - 330
    ctx.head_items = [
        film.add(Txt("APPLE'S BOOKS", XM0 + 300, Y_TOP - 1850, 1150, -5.0, align="left", track=0.06)),
        film.add(Txt("A LEDGER DRAWN FOR THIS FILM  ·  FIGURES FROM APPLE'S 10-K FILINGS", XM0 + 330, Y_TOP - 1450, 300, -5.0,
                     rgb=MUTE, align="left", track=0.08)),
        film.add(Txt("ENTRY", XNC, hy, 420, -5.0, rgb=MUTE, track=0.14)),
        film.add(Txt("WHAT HAPPENED", (XL + XR) / 2, hy, 420, -5.0, rgb=MUTE, track=0.14)),
        film.add(Txt("BOTTOM LINE", XMC, hy, 420, -5.0, rgb=MUTE, track=0.14)),
        film.add(Txt("NET INCOME, $ MILLIONS  ·  ( ) IN RED = A LOSS", XM1 - 300, Y_TOP - 1850, 300, -5.0, rgb=MUTE, align="right", track=0.06)),
    ]

    # ---------------------------------------------------------------- margin labels (one per entry)
    for ch in range(1, 7):
        sx, sy = sign_xy(ch)
        nm = film.add(Txt(str(ch), XM0 + 750, sy + 560, 1500, -5.0, rgb=INK, track=0.0))
        l1 = film.add(Txt(TITLES[ch][0], XM0 + 1450, sy - 120, 430, -5.0, align="left", max_w=XL - XM0 - 1700))
        l2 = film.add(Txt(TITLES[ch][1], XM0 + 1450, sy + 350, 430, -5.0, align="left", max_w=XL - XM0 - 1700))
        dt = film.add(Txt(DATES[ch], XM0 + 1460, sy + 700, 230, -5.0, rgb=MUTE, align="left", track=0.08, max_w=XL - XM0 - 1700))
        ctx.signs[ch] = types.SimpleNamespace(num=nm, title=(l1, l2), date=dt, x=sx, y=sy)

    # ---------------------------------------------------------------- the money column: one bottom line per entry
    # inked right after the chapter's last line (the camera visits it in the turn; chapter 6's entry is inked as the
    # finale begins). Figures from facts.BOTTOM_LINE (net income, $ millions; red + parentheses = a loss).
    for ch in range(1, 7):
        v, period = F.BOTTOM_LINE[ch]
        yb = band_y(ch)
        tin = t1(ch) + 0.1                                 # written while the camera swings in from the last station
        if ch == 6:                                        # stage 4: the last one is written as chapter 6's camera lands on it
            tin = W(LINES[6][1], "work") + 0.1             # (ch06.py follows the team's arrow into the column on "work")
        red = v < 0
        lab = film.add(Txt(period, XM1 - 400, yb - 620, 300, tin - 0.15, rgb=MUTE, align="right", track=0.08))
        fig = film.add(InkFig(F.ledger(v), XM1 - 400, yb + 420, 1150, tin, rgb=RED if red else INK, align="right", dur=0.5,
                              total=(ch == 6), t_total=tin + 0.7))
        kind = film.add(Txt("NET LOSS" if red else "NET PROFIT", XM1 - 400, yb + (930 if ch == 6 else 760), 200, tin + 0.3,
                            rgb=RED if red else MUTE, align="right", track=0.12))   # (ch 6: under its double rule)
        ctx.entries[ch] = types.SimpleNamespace(period=lab, fig=fig, kind=kind, t=tin, x=XM1 - 400, y=yb + 420)

    # ---------------------------------------------------------------- chapters
    for ch in range(1, 7):
        path = HERE / "chapters" / f"ch{ch:02d}.py"
        if path.exists():
            spec = importlib.util.spec_from_file_location(f"l021_ch{ch:02d}", path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            mod.build(film, doc, ctx)
            ctx.built.append(ch)
        else:
            _placeholder(film, ctx, ch)
            ctx.missing.append(ch)

    # ---------------------------------------------------------------- the turns between chapters (owned by the scaffold)
    # In the 2.0 s pause after chapter ch: right into the money column (its bottom line is inked at E(last) + 0.1 and
    # stands complete from about E + 0.6), then the carriage return (E + 0.85 .. L(next) - 0.55): a fast pull-back
    # across the sheet and down into the next entry's margin label, held from L(next) - 0.55 to L(next) - 0.05.
    # Stage 4: chapter 1's station F keeps its right column (MAC OS, AGING, LATE 1996:, A NEW OS? from x = fx + 1058) in
    # the hold, so its hold is aimed further LEFT and a little closer: those labels sit >= 6 % inside the frame instead of
    # 1-3 % from its edge, and (1,045) keeps >= 6 % on the right (ch01.py sinks the 10-K excerpt beside them on line 16).
    # Chapters 2-5 keep F's text left of fx + 950, which the standard aim leaves fully out of frame.
    hold = {1: ((XMC - 726, 0.60), (XMC - 817, 0.62))}
    for ch in range(1, 6):
        e = ctx.entries[ch]
        a_, b_ = t1(ch), t0(ch + 1)
        yb, yn = band_y(ch), band_y(ch + 1)
        (h1x, h1z), (h2x, h2z) = hold.get(ch, ((XMC - 200, 0.56), (XMC - 340, 0.58)))
        film.cam(a_ + 0.50, h1x, yb + 140, h1z, 0.4)                      # the money column: the bottom line is inked
        film.focus(a_ + 0.50, XMC, yb, 3600, 0.15)
        film.cam(a_ + 0.85, h2x, yb + 160, h2z, 0.3)
        film.focus(a_ + 0.85, XMC, yb, 3600, 0.15)
        tm = a_ + 0.85 + 0.5 * (b_ - 0.55 - a_ - 0.85)                  # the carriage return: a fast pull-back across the sheet
        film.cam(tm, (XL + XR) / 2, (yb + yn) / 2 + 300, 0.19, 0.0)
        film.focus(tm, (XL + XR) / 2, (yb + yn) / 2, 16000, 0.05)
        film.cam(b_ - 0.55, XNC + 650, yn + 150, 0.50, -0.4)            # the next entry's margin label, held half a second
        film.focus(b_ - 0.55, XNC, yn, 3800, 0.15)
        film.cam(b_ - 0.05, XNC + 760, yn + 160, 0.515, -0.3)
        film.focus(b_ - 0.05, XNC, yn, 3800, 0.15)
        assert e.t + 0.5 < a_ + 0.85 and b_ - 0.55 > tm + 0.12, (ch, a_, b_)

    path = HERE / "chapters" / "finale.py"
    if path.exists():
        spec = importlib.util.spec_from_file_location("l021_finale", path)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        mod.build(film, doc, ctx)
    else:
        _placeholder_finale(film, ctx)
    film.fade_in = 0.0                                     # frame 0 is the hook
    film.fade_out = 0.6                                    # a light look: only a short fade at the very end
    film.ctx = ctx
    return film


def _placeholder(film, ctx, ch):
    """A chapter that is not built yet: the camera runs along its entry for the whole of its line range."""
    lo, hi = ctx.LINES[ch]
    for k in (0, ctx.NST - 1):
        x, y = ctx.st(ch, k)
        film.add(Txt(f"CHAPTER {ch}  ·  LINES {lo}–{hi}  ·  TO BUILD", x, y, 300, ctx.t0(ch) - 1.0, rgb=ctx.MUTE, max_w=3400))
    ctx.frame(ctx.t0(ch) + 0.45, *ctx.st(ch, 0), strength=0.15)
    ctx.frame(ctx.t1(ch) + 0.1, *ctx.st(ch, ctx.NST - 1), strength=0.15)


def _placeholder_finale(film, ctx):
    """No finale yet: a plain pull-back to the whole sheet, the sheet on the LEFT 60 % (the right 40 % stays calm for
    the end screen). Replace with chapters/finale.py."""
    l, t, r, b = ctx.SHEET
    w, h = r - l, b - t
    z = 0.58 * kit.FW / w
    cx, cy = l - 0.03 * kit.FW / z + kit.FW / z / 2, t - 0.11 * 2160 / z + 2160 / z / 2
    t_in = ctx.t_final + 1.6
    film.cam(t_in, cx, cy, z, 0.0); film.focus(t_in, (l + r) / 2, (t + b) / 2, w * 0.9, 0.03)
    film.cam(film.duration, cx + 250, cy + 120, z * 1.015, 0.0); film.focus(film.duration, (l + r) / 2, (t + b) / 2, w * 0.9, 0.03)
