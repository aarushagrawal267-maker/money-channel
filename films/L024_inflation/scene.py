r"""L024_inflation  INFLATION EXPLAINED: WHY YOUR MONEY QUIETLY SHRINKS   16:9 long film (1920x1080),
THE PENNY look: one giant copper coin on navy velvet, a spiral groove cut into its face from the rim to the centre;
the film travels the groove INWARD (every turn smaller than the last: money that quietly shrinks). Dark aged copper,
cream type, ONE accent: VERDIGRIS (the green time leaves on copper). ONE BILL = $100 is the film's unit.

Built in stages. This file is the SCAFFOLD: it makes the Film, the look, the board (items.Coin: the coin, the groove,
the 36 stations' mirror fields, the 6 hallmark plates and 5 medallions on the groove), the caption mask and the `ctx`
every chapter gets, then calls chapters/ch01.py ... ch06.py and chapters/finale.py in order. A chapter module that does
not exist yet is replaced by a placeholder (camera keys along its stations), so the film always builds and any chapter
can be probed alone.

    READ STATE.md AND LAYOUT.md FIRST.  One chapter = one module:  chapters/chNN.py  ->  build(film, doc, ctx)

The board (world px; 4K px at zoom 1, a 16:9 frame at zoom z shows 3840/z x 2160/z; coin centre = (0, 0)):

    The groove starts at the rim at 12 o'clock and runs CLOCKWISE and INWARD: r = R0 - 732 * phi (R0 = 18,749,
    2.66 turns, radial pitch 4,600). Along it, every 4,600 px of arc, a SLOT (47 in all):
        ch1: stations 1A..1F (slots 0-5), hallmark plate 1 (slot 6)
        ch n >= 2: medallion n (slot 8n-9), stations nA..nF (slots 8n-8 .. 8n-3), hallmark plate n (slot 8n-2)
    ch1 runs along the top of the coin (left -> right), ch2 down the right side and along the bottom, ch3 up the left,
    ch4 across the top again (one turn in), ... ch6 ends at r = 6,500 next to the raised centre (the finale).
    Stations are UPRIGHT mirror fields 3800 x 1760 (content box 3600 x 1600) centred on the groove: ctx.st(ch, k).
    Between two chapters scene.py owns the camera (the TURN, in the 2.0 s pause): the chapter's payoff is struck into
    its hallmark plate, the camera follows the groove to the next medallion, the medallion is struck, then the chapter
    takes over.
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
from items import (ACCENT, GHOST, INK, MUTE, PLATE_H, PLATE_W, R_BOSS, R_COIN, SLOT, WIN_H, WIN_W, Coin,  # noqa: E402
                   CoinBand, Hallmark, Spiral, Strike_)

# the look: dark copper under a warm key light (the board itself is items.Coin)
LOOK = dict(LOOKS["charcoal"], bg=(12, 20, 36), grade=(1.0, 1.0, 1.0), grain=0.022, glow=0.16, vignette=0.40, curve=0.20,
            dim=(8, 8, 12))
SW, SH = 3600, 1600               # a station's content box (inside its mirror field, 3800 x 1760)
NST = 6                           # stations per chapter
SAFE = 0.74                       # heroes stay in the top 74 % of the frame (captions take the bottom 26 %)
LINES = {1: (1, 22), 2: (23, 37), 3: (38, 55), 4: (56, 74), 5: (75, 94), 6: (95, 117)}         # first, last line id
FINALE = (118, 119)
N_SLOTS = 47
SPIRAL = Spiral(N_SLOTS)
S_END = (N_SLOTS - 1) * SLOT + 3200                        # the groove runs on into the centre boss
BOARD = (-R_COIN - 600, -R_COIN - 600, R_COIN + 600, R_COIN + 600)
Z_END = 0.0345                                            # the final zoom: the coin's diameter = 76 % of the frame height
END_AT = (0.30, 0.42)                                      # where the coin's centre sits in the final frame (x, y fractions)
CAM_END = ((0.5 - END_AT[0]) * kit.FW / Z_END, (0.5 - END_AT[1]) * 2160.0 / Z_END)   # the camera centre for that frame
P_END = (R_COIN + (0.60 - END_AT[0]) * kit.FW / Z_END - R_COIN, 0.0)   # the end screen's fixed point: 60 % across, right of the coin
assert (END_AT[0] + R_COIN * Z_END / kit.FW) < 0.56 and (END_AT[0] - R_COIN * Z_END / kit.FW) > 0.05   # coin: 9 %..51 % across
assert (END_AT[1] + R_COIN * Z_END / 2160.0) < 0.80                                                    # above the captions


def slot_of(ch, k):
    """slot index of station k (0..5) of chapter ch; k = 6: its hallmark plate; k = -1: its medallion (ch >= 2)"""
    base = 0 if ch == 1 else 8 * ch - 8
    return base + k


def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    S = kit.use_look("charcoal")
    kit._cur.update(ink=INK, mute=MUTE, accent=ACCENT, good=ACCENT, bad=ACCENT, panel=(52, 34, 28), rail=GHOST,
                    on_accent=(10, 30, 26), dim=LOOK["dim"], shadow=True, glow=0.0)
    for k_ in ("ink", "mute", "accent", "good", "bad", "panel", "rail", "on_accent", "dim"):
        setattr(S, k_, kit._cur[k_])
    cam = Cam(film, "long", at=0.40)                       # a hero point sits 50 % across, 40 % down

    def st(ch, k=0):
        """centre (x, y) of station k (0..5, in VISITING order: the groove's order) of chapter ch"""
        return SPIRAL.slot(slot_of(ch, k))

    def plate(ch):
        """centre of chapter ch's hallmark plate (after its station F)"""
        return SPIRAL.slot(slot_of(ch, 6))

    def medal(ch):
        """centre of chapter ch's medallion (before its station A; ch >= 2)"""
        return SPIRAL.slot(slot_of(ch, -1))

    def along(ch, k):
        """unit vector of the groove's direction of travel at station k of chapter ch (for arrows out, leans)"""
        return SPIRAL.tangent(slot_of(ch, k) * SLOT)

    def fit(w, h, margin=0.90):
        return margin * min(kit.FW / w, SAFE * 2160.0 / h)

    def frame(t, x, y, w=SW, h=SH, zoom=None, rot=0.0, strength=0.2, radius=None, light=None):
        """Camera + light key that frames a block (centre x, y; size w x h) inside the safe box. Returns the zoom."""
        z = zoom or fit(w, h)
        cam(t, x, y, z, rot, radius=radius or max(w, h) * 0.8, strength=strength, at=0.39, ax=0.5, light=light)
        return z

    def head(text, x, y, t, size=110, **k):
        """A station's small header line (warm grey, tracked)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", MUTE), track=k.pop("track", 0.07), **k))

    def note(text, x, y, t, size=84, **k):
        """A source / assumption line (the smallest type allowed: 84)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", MUTE), track=k.pop("track", 0.06), **k))

    def Land(x, y, size, value, t, **k):
        """A FACT that lands at once on its word: no roll (start = value), so no frame ever shows a passing number.
        Before t it shows breathing verdigris question marks if spin_from= is given."""
        return Num(x, y, size, value, t, dur=0.01, start=value, **k)

    def t0(ch):
        return L(LINES[ch][0])

    def t1(ch):
        return E(LINES[ch][1])

    # ---------------------------------------------------------------- the board: velvet, the coin, the groove
    fields = [st(ch, k) for ch in range(1, 7) for k in range(NST)]
    plates = [plate(ch) for ch in range(1, 7)]
    medals = [(*medal(ch), *F.CHAPTERS[ch]) for ch in range(2, 7)]
    board = film.add(Coin(SPIRAL, fields, plates, medals, S_END))
    board.film = film                                      # the key light's reflection lags the camera (items.Coin._light)
    ctx = types.SimpleNamespace(
        film=film, doc=doc, T=T, L=L, E=E, W=W, S=S, F=F, cam=cam, frame=frame, fit=fit, st=st, plate=plate, medal=medal,
        along=along, slot_of=slot_of, spiral=SPIRAL, head=head, note=note, Land=Land, t0=t0, t1=t1, add=film.add,
        INK=INK, MUTE=MUTE, ACCENT=ACCENT, GHOST=GHOST, SW=SW, SH=SH, NST=NST, SAFE=SAFE, LINES=LINES, FINALE=FINALE,
        BOARD=BOARD, P_END=P_END, Z_END=Z_END, CAM_END=CAM_END, END_AT=END_AT, R_COIN=R_COIN, R_BOSS=R_BOSS, board=board, t_final=E(LINES[6][1]) + 0.1,
        hallmarks={}, built=[], missing=[])

    # ---------------------------------------------------------------- the caption mask: the plain board over the bottom 20 %
    ctx.band = film.add(CoinBand(film, board, top=0.80, soft=0.03))

    # ---------------------------------------------------------------- the hallmarks (payoffs) and the medallion strikes
    for ch in range(1, 7):
        px_, py_ = plate(ch)
        kick, line, acc = F.PAYOFF[ch]
        t_h = t1(ch) + 0.30 if ch < 6 else ctx.t_final
        ctx.hallmarks[ch] = film.add(Hallmark(px_, py_, t_h, kicker=kick, line=line, accent=acc))
    for ch in range(2, 7):
        mx, my = medal(ch)
        film.add(Strike_(mx, my, PLATE_W, PLATE_H, t0(ch) - 0.30, oval=True))

    # ---------------------------------------------------------------- chapters
    for ch in range(1, 7):
        path = HERE / "chapters" / f"ch{ch:02d}.py"
        if path.exists():
            spec = importlib.util.spec_from_file_location(f"l024_ch{ch:02d}", path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            mod.build(film, doc, ctx)
            ctx.built.append(ch)
        else:
            _placeholder(film, ctx, ch)
            ctx.missing.append(ch)

    # ---------------------------------------------------------------- the turns between chapters (owned by the scaffold)
    # In the 2.0 s pause after chapter ch: the camera follows the groove to the hallmark plate (struck at E + 0.30),
    # holds it, follows the groove on to the next medallion and holds it while it is struck (L(next) - 0.30). The aim
    # leans a little along the groove, so the hold shows where the groove goes next.
    for ch in range(1, 6):
        a_, b_ = t1(ch), t0(ch + 1)
        (px_, py_), (mx, my), (nx, ny) = plate(ch), medal(ch + 1), st(ch + 1, 0)
        lift = 0.08 * 2160 / 0.62                               # the sign sits at about 42 % down (above the captions)
        dx, dy = mx - px_, my - py_
        film.cam(a_ + 0.55, px_ + 0.05 * dx, py_ + 0.05 * dy + lift, 0.62, 0.0)
        film.focus(a_ + 0.55, px_, py_, 3600, 0.12)
        film.cam(a_ + 0.85, px_ + 0.07 * dx, py_ + 0.07 * dy + lift, 0.63, 0.0)
        film.focus(a_ + 0.85, px_, py_, 3600, 0.12)
        ex_, ey_ = nx - mx, ny - my
        film.cam(b_ - 0.45, mx + 0.03 * ex_, my + 0.03 * ey_ + lift, 0.60, 0.0)
        film.focus(b_ - 0.45, mx, my, 3600, 0.12)
        film.cam(b_ - 0.10, mx + 0.05 * ex_, my + 0.05 * ey_ + lift, 0.61, 0.0)
        film.focus(b_ - 0.10, mx, my, 3600, 0.12)
        assert ctx.hallmarks[ch].t_in < a_ + 0.55 and b_ - 0.45 > a_ + 0.85 + 0.5, (ch, a_, b_)

    path = HERE / "chapters" / "finale.py"
    if path.exists():
        spec = importlib.util.spec_from_file_location("l024_finale", path)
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
    """No finale yet: from chapter 6's last key (line 117 ends; its gap_after is the pull-back), the camera lifts off
    the groove and pulls back until the whole coin sits LEFT of the middle (centre at END_AT, 9-51 % across, above the
    captions); from the end screen's start (L(118) - 0.4) nothing enters the right 40 %. Lines 118-119 are spoken over
    the whole coin. Replace with chapters/finale.py."""
    zf = ctx.Z_END
    x6, y6 = ctx.plate(6)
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
    film.focus(t_b, 0, 0, 30000, 0.02)
    # the hold: a slow push-in about the coin's centre (its right edge stays left of 56 %)
    z2 = zf * 1.015
    ex, ey = ctx.END_AT
    film.cam(film.duration, (0.5 - ex) * kit.FW / z2, (0.5 - ey) * 2160.0 / z2, z2, 0.0)
    film.focus(film.duration, 0, 0, 30000, 0.02)
