"""L020_index_funds  WHY 93% OF FUND MANAGERS LOSE TO A SIMPLE INDEX FUND   16:9 long film (1920x1080), blueprint look,
one GREEN accent (the index).

Built in stages. This file is the SCAFFOLD: it makes the Film, the shared look, the board geometry (a running track
seen from above, drawn as a blueprint), the lane signs and the `ctx` every chapter gets, then calls chapters/ch01.py
... ch06.py and chapters/finale.py in order. A chapter module that does not exist yet is replaced by a placeholder
(camera keys on its lane), so the film always builds and any chapter can be probed on its own.

    READ STATE.md AND LAYOUT.md FIRST.  One chapter = one module:  chapters/chNN.py  ->  build(film, doc, ctx)

The board (world px; 4K px at zoom 1, a 16:9 frame at zoom z shows 3840/z x 2160/z):

    the main stand (rows of seats)                          START            FINISH
    ----------------------------------------------------------|------------------|##-----------------
    sign 1 |  k0 ->   k1 ->   k2 ->   k3 ->   k4 ->   k5      |  lane 1 (ch 1)   |## sign 2
           |  k5   <- k4   <- k3   <- k2   <- k1   <- k0      |  lane 2 (ch 2)   |##
    sign 3 |  k0 ->   ...                                     |  lane 3 (ch 3)   |## sign 4
           |  ...                                             |  lane 4 (ch 4)   |##
    sign 5 |  ...                                             |  lane 5 (ch 5)   |## sign 6
           |  k5 (the last station of the film) <- ...  k0    |  lane 6 (ch 6)   |##
    Six LANES, one per chapter, pitch 3000 (ctx.LP); six STATIONS per lane (box 3600 x 1600), pitch 4600 (ctx.PX) at
    x = 0, 4600, ... 23000. Odd lanes run LEFT -> RIGHT (from the START line), even lanes RIGHT -> LEFT (from the
    FINISH line). ctx.st(ch, k) is the centre of station k (0..5, IN VISITING ORDER) of chapter ch.
    The sign of a lane (lane numeral + chapter title, painted on the track) lies in the end zone the camera enters
    from; scene.py itself adds the camera keys that swing past it between two chapters (the turn).
"""
import importlib.util
import pathlib
import sys
import types

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[0] / "_kit"))          # films/_kit (shared kit)
sys.path.insert(0, str(HERE))                              # this film: facts.py, items.py
import kit                                                 # noqa: E402
from kit import Cam, CaptionBand, Tag, Timing, Txt         # noqa: E402
from engine import Film                                    # noqa: E402

import facts as F                                          # noqa: E402  (re-runs the old spec's asserts on import)
from items import GREEN, WHITE, Track                     # noqa: E402

LOOK = "blueprint"                # deep blue paper with a grid: a stadium plan; white line drawing; one green
SW, SH = 3600, 1600               # a station's box (fills the safe box at zoom 0.90)
PX, LP, NST = 4600, 3000, 6       # station pitch along a lane, lane pitch, stations per lane
SAFE = 0.74                       # heroes stay in the top 74 % of the frame (captions take the bottom 26 %)
END = 4200                        # depth of the end zones beyond the START / FINISH lines (lane signs, turns)
XS = -SW / 2 - 600                # the START line (x)
XF = (NST - 1) * PX + SW / 2 + 600    # the FINISH line (x)
LINES = {1: (1, 15), 2: (16, 29), 3: (30, 45), 4: (46, 59), 5: (60, 74), 6: (75, 89)}          # first, last line id
FINALE = (90, 91)
TITLES = {1: ("THE", "RACE"), 2: ("TWO WAYS", "TO RUN"), 3: ("THE", "ARITHMETIC"), 4: ("THE", "BET"),
          5: ("PICKING", "WINNERS"), 6: ("THE HONEST", "CATCH")}
Y_TOP = -LP / 2                                            # top edge of lane 1
Y_BOT = Y_TOP + 6 * LP                                     # bottom edge of lane 6
STAND = (Y_TOP - 3300, Y_TOP - 1100)                       # the main stand above lane 1 (seat rows)
TX0, TX1 = XS - END - 300, XF + END + 300                  # the track's left and right ends


def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    S = kit.use_look(LOOK)
    kit._cur.update(accent=GREEN, good=GREEN, bad=S.mute, ink=WHITE, on_accent=kit.NAVY)   # one accent: green
    S.accent = S.good = GREEN
    S.bad = S.mute
    S.ink = WHITE
    cam = Cam(film, "long", at=0.40)                       # a hero point sits 50 % across, 40 % down

    def lane_y(ch):
        """y of lane ch's centre line (= the y of all its stations)."""
        return (ch - 1) * LP

    def right(ch):
        """True when the camera travels LEFT -> RIGHT along this lane (odd lanes), False for right -> left."""
        return ch % 2 == 1

    def col_x(c):
        """x of station column c (0 = next to the START line, 5 = next to the FINISH line)."""
        return c * PX

    def st(ch, k=0):
        """Centre (x, y) of station k (0..NST-1, in VISITING order) of chapter ch."""
        return col_x(k if right(ch) else NST - 1 - k), lane_y(ch)

    def rect(ch):
        """(left, top, right, bottom) of a chapter's lane (its six stations plus a margin)."""
        return col_x(0) - SW / 2 - 100, lane_y(ch) - SH / 2 - 100, col_x(NST - 1) + SW / 2 + 100, lane_y(ch) + SH / 2 + 100

    def fit(w, h, margin=0.90):
        return margin * min(kit.FW / w, SAFE * 2160.0 / h)

    def frame(t, x, y, w=SW, h=SH, zoom=None, rot=0.0, strength=0.4, radius=None, light=None):
        """Camera + light key that frames a block (centre x, y; size w x h) inside the safe box. Returns the zoom."""
        z = zoom or fit(w, h)
        cam(t, x, y, z, rot, radius=radius or max(w, h) * 0.75, strength=strength, at=0.39, ax=0.5, light=light)
        return z

    def head(text, x, y, t, size=120, **k):
        """A station's small header line (mute, tracked)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", S.mute), track=k.pop("track", 0.07), **k))

    def note(text, x, y, t, size=84, **k):
        """A source / assumption line (the smallest type allowed: 84)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", S.mute), track=k.pop("track", 0.06), **k))

    def t0(ch):
        return L(LINES[ch][0])

    def t1(ch):
        return E(LINES[ch][1])

    def sign_xy(ch):
        """Centre of lane ch's sign: in the end zone the camera enters the lane from (START side for odd lanes)."""
        return (XS - END / 2 if right(ch) else XF + END / 2), lane_y(ch)

    wall = (TX0, STAND[0] - 300, TX1, Y_BOT + 300)            # the whole stadium plan
    ctx = types.SimpleNamespace(
        film=film, doc=doc, T=T, L=L, E=E, W=W, S=S, F=F, cam=cam, frame=frame, fit=fit, st=st, lane_y=lane_y, right=right,
        col_x=col_x, rect=rect, head=head, note=note, t0=t0, t1=t1, sign_xy=sign_xy, add=film.add,
        GREEN=GREEN, WHITE=WHITE, SW=SW, SH=SH, PX=PX, LP=LP, NST=NST, SAFE=SAFE, END=END, XS=XS, XF=XF,
        Y_TOP=Y_TOP, Y_BOT=Y_BOT, STAND=STAND, LINES=LINES, TITLES=TITLES, FINALE=FINALE,
        t_final=L(FINALE[0]),                              # the final pull-back starts with line 90 (see LAYOUT.md)
        wall=wall, board=wall, signs={}, built=[], missing=[])

    # the caption mask: the plain board again over the bottom 20 % of the frame (subtitles sit at 82-93 %)
    ctx.band = film.add(CaptionBand(film, top=0.80, soft=0.03))

    # ---------------------------------------------------------------- the track (seen in moves and wide shots)
    ctx.track = film.add(Track(6, LP, TX0, TX1, XS, XF, Y_TOP, stand=STAND))
    ctx.word_start = film.add(Txt("START", XS - END / 2, Y_TOP - 330, 640, -5.0, rgb=S.mute, track=0.18))
    ctx.word_finish = film.add(Txt("FINISH", XF + END / 2, Y_TOP - 330, 640, -5.0, rgb=S.mute, track=0.18))

    # ---------------------------------------------------------------- lane signs (turns and wide shots)
    for ch in range(1, 7):
        sx, sy = sign_xy(ch)
        nm = film.add(Txt(str(ch), sx - 1250, sy + 760, 1900, -5.0, rgb=WHITE, align="center", track=0.0))
        tg = film.add(Tag(f"LANE {ch}", sx - 450, sy - 980, 260, -5.0, rgb=WHITE, align="left", sfx=False))
        l1 = film.add(Txt(TITLES[ch][0], sx - 450, sy + 130, 560, -5.0, align="left", max_w=2500))
        l2 = film.add(Txt(TITLES[ch][1], sx - 450, sy + 760, 560, -5.0, align="left", max_w=2500))
        ox = XF + 700 if right(ch) else XS - 700           # the small lane number at the other end of the lane
        film.add(Txt(str(ch), ox, sy + 260, 760, -5.0, rgb=S.mute, track=0.0))
        ctx.signs[ch] = types.SimpleNamespace(num=nm, tag=tg, title=(l1, l2), x=sx, y=sy)

    # ---------------------------------------------------------------- chapters
    for ch in range(1, 7):
        path = HERE / "chapters" / f"ch{ch:02d}.py"
        if path.exists():
            spec = importlib.util.spec_from_file_location(f"l020_ch{ch:02d}", path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            mod.build(film, doc, ctx)
            ctx.built.append(ch)
        else:
            _placeholder(film, ctx, ch)
            ctx.missing.append(ch)

    # ---------------------------------------------------------------- the turns between chapters (owned by the scaffold)
    # In the pause between two chapters the camera swings out over the end zone, past the next lane's sign, and back in.
    for ch in range(1, 6):
        sx, sy = sign_xy(ch + 1)
        gap = t0(ch + 1) - t1(ch)
        zu = 0.50
        d = 1 if right(ch) else -1                         # the camera comes from the left (lane ends at the FINISH) or the right
        for u, dx, zz in ((0.50, -510 * d, zu), (0.76, -370 * d, zu * 1.04)):     # two keys = a short hold on the sign
            tm = t1(ch) + u * gap
            film.cam(tm, sx + dx, sy + 0.05 * 2160 / zz, zz, 0.5 * d)
            film.focus(tm, sx - 300, sy, 4200, 0.25)

    path = HERE / "chapters" / "finale.py"
    if path.exists():
        spec = importlib.util.spec_from_file_location("l020_finale", path)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        mod.build(film, doc, ctx)
    else:
        _placeholder_finale(film, ctx)
    film.fade_in = 0.0                                     # frame 0 is the hook
    film.ctx = ctx
    return film


def _placeholder(film, ctx, ch):
    """A chapter that is not built yet: the camera runs along its lane for the whole of its line range."""
    lo, hi = ctx.LINES[ch]
    for k in (0, ctx.NST - 1):
        x, y = ctx.st(ch, k)
        film.add(Txt(f"CHAPTER {ch}  ·  LINES {lo}–{hi}  ·  TO BUILD", x, y, 300, ctx.t0(ch) - 1.0, rgb=ctx.S.mute, t_out=ctx.t_final, max_w=3400))
    ctx.frame(ctx.t0(ch) + 0.45, *ctx.st(ch, 0), strength=0.2)
    ctx.frame(ctx.t1(ch) + 0.1, *ctx.st(ch, ctx.NST - 1), strength=0.2)


def _placeholder_finale(film, ctx):
    """No finale yet: a plain pull-back to the whole track, the board in the LEFT 60 % (the right third stays calm for
    the end screen). Replace with chapters/finale.py."""
    l, t, r, b = ctx.board
    w, h = r - l, b - t
    z = 0.60 * kit.FW / w
    cx, cy = l - 0.04 * kit.FW / z + kit.FW / z / 2, t - 0.10 * 2160 / z + 2160 / z / 2
    film.cam(ctx.t_final + 1.8, cx, cy, z, 0.0); film.focus(ctx.t_final + 1.8, (l + r) / 2, (t + b) / 2, w * 0.9, 0.05)
    film.cam(film.duration, cx + 200, cy + 100, z * 1.02, 0.0); film.focus(film.duration, (l + r) / 2, (t + b) / 2, w * 0.9, 0.05)
