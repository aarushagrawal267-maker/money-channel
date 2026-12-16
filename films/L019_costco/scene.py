"""L019_costco  HOW COSTCO MAKES MONEY (IT'S NOT THE GROCERIES)   16:9 long film (1920x1080), charcoal look, one red accent.

Built in stages. This file is the SCAFFOLD: it makes the Film, the shared look, the board geometry (a warehouse
floor plan), the aisle signs and the `ctx` every chapter gets, then calls chapters/ch01.py ... ch06.py and
chapters/finale.py in order. A chapter module that does not exist yet is replaced by a placeholder (camera keys on
its aisle), so the film always builds and any chapter can be probed on its own.

    READ STATE.md AND LAYOUT.md FIRST.  One chapter = one module:  chapters/chNN.py  ->  build(film, doc, ctx)

The board (world px; 4K px at zoom 1, a 16:9 frame at zoom z shows 3840/z x 2160/z):

    a warehouse seen from above. Six AISLES side by side (one per chapter), pitch 6000, racks of pallets between them.
    The camera is the shopping cart: DOWN aisle 1, round the rack end, UP aisle 2, down 3, up 4, down 5, up 6.
        ENTRANCE                                              EXIT
        | 1 v |   | 2 ^ |   | 3 v |   | 4 ^ |   | 5 v |   | 6 ^ |        each aisle: 6 STATIONS, box 3600 x 1600,
        |     |___|     |   |     |___|     |   |     |___|     |        pitch 2700 along the aisle.
    ctx.st(ch, k) is the centre of station k (0..5, IN VISITING ORDER) of chapter ch.
    The sign of an aisle (big numeral, AISLE n, the chapter title) lies on the floor at the end the cart enters from;
    scene.py itself adds the camera key that swings past it between two chapters (the U-turn).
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
from items import FloorPlan                                # noqa: E402

LOOK = "charcoal"                 # neutral black "concrete"; colour photos and white paper carry the frame
RED = (232, 38, 62)               # THE one accent: Costco red (a touch brighter than #E31837 so thin type reads on black)
WHITE = (246, 243, 236)           # products, sales, plain values (= the look's ink)
SW, SH = 3600, 1600               # a station's box (fills the safe box at zoom 0.90)
AX, PY, NST = 6000, 2700, 6       # aisle pitch, station pitch along an aisle, stations per aisle
SAFE = 0.74                       # heroes stay in the top 74 % of the frame (captions take the bottom 26 %)
END = 2300                        # depth of the open floor at both ends of the aisles (signs, U-turns)
LINES = {1: (1, 17), 2: (18, 27), 3: (28, 38), 4: (39, 53), 5: (54, 69), 6: (70, 83)}          # first, last line id
FINALE = (84, 85)
TITLES = {1: ("THE TWO-CENT", "STORE"), 2: ("A FEE", "TO GET IN"), 3: ("PRICES", "ON PURPOSE"), 4: ("THE MEMBERSHIP", "MACHINE"),
          5: ("THE", "FLYWHEEL"), 6: ("IS THE CARD", "WORTH IT?")}
Y_TOP, Y_BOT = 0, (NST - 1) * PY                           # y of the first and last station row


def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    S = kit.use_look(LOOK)
    kit._cur.update(accent=RED, bad=RED, on_accent=(255, 255, 255))      # every kit item made from here on: red accent
    S.accent = S.bad = RED
    cam = Cam(film, "long", at=0.40)                       # a hero point sits 50 % across, 40 % down

    def ax(ch):
        """x of aisle ch's centre line."""
        return (ch - 1) * AX

    def down(ch):
        """True when the cart travels DOWN this aisle (odd aisles), False when it travels up."""
        return ch % 2 == 1

    def st(ch, k=0):
        """Centre (x, y) of station k (0..NST-1, in VISITING order) of chapter ch."""
        return ax(ch), (k if down(ch) else NST - 1 - k) * PY

    def rect(ch):
        """(left, top, right, bottom) of a chapter's aisle (its six stations plus a margin)."""
        return ax(ch) - SW / 2 - 100, Y_TOP - SH / 2 - 100, ax(ch) + SW / 2 + 100, Y_BOT + SH / 2 + 100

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
        """Centre of aisle ch's sign: on the open floor at the end the cart enters from."""
        return ax(ch), (Y_TOP - SH / 2 - 200 - END / 2) if down(ch) else (Y_BOT + SH / 2 + 200 + END / 2)

    wall = (ax(1) - AX / 2 - 500, Y_TOP - SH / 2 - 200 - END - 200, ax(6) + AX / 2 + 500, Y_BOT + SH / 2 + 200 + END + 200)
    ctx = types.SimpleNamespace(
        film=film, doc=doc, T=T, L=L, E=E, W=W, S=S, F=F, cam=cam, frame=frame, fit=fit, st=st, ax=ax, down=down, rect=rect,
        head=head, note=note, t0=t0, t1=t1, sign_xy=sign_xy, add=film.add,
        RED=RED, WHITE=WHITE, SW=SW, SH=SH, AX=AX, PY=PY, NST=NST, SAFE=SAFE, END=END,
        LINES=LINES, TITLES=TITLES, FINALE=FINALE,
        t_final=L(FINALE[0]),                              # the final pull-back starts with line 84
        wall=wall, board=(wall[0], wall[1] - 1100, wall[2], wall[3]),          # everything, ENTRANCE / EXIT words included
        signs={}, built=[], missing=[])

    # the caption mask: the plain board again over the bottom 20 % of the frame (subtitles sit at 82-93 %)
    ctx.band = film.add(CaptionBand(film, top=0.80, soft=0.03))

    # ---------------------------------------------------------------- the floor plan (seen in moves and wide shots only)
    y0, y1 = Y_TOP - SH / 2 - 100, Y_BOT + SH / 2 + 100
    racks = [(ax(n) + AX / 2, 1100, y0, y1, 2) for n in range(1, 6)]                    # back-to-back racks between the aisles
    racks += [(ax(1) - AX / 2 + 100, 520, y0, y1, 1), (ax(6) + AX / 2 - 100, 520, y0, y1, 1)]      # single racks along the side walls
    chev = [(ax(n), (k + 0.5) * PY, 1 if down(n) else -1) for n in range(1, 7) for k in range(NST - 1)
            if (n, k) != (1, 0)]                           # chapter 1 uses the floor under its hook
    doors = [(ax(1) - 1500, ax(1) + 1500, "top"), (ax(6) - 1500, ax(6) + 1500, "top")]
    ctx.plan = film.add(FloorPlan(wall, doors=doors, racks=racks, chevrons=chev))
    ctx.door_in = film.add(Txt("ENTRANCE", ax(1), wall[1] - 330, 760, -5.0, rgb=S.mute, track=0.12))
    ctx.door_out = film.add(Txt("EXIT", ax(6), wall[1] - 330, 760, -5.0, rgb=S.mute, track=0.12))

    # ---------------------------------------------------------------- aisle signs (U-turns and wide shots)
    for ch in range(1, 7):
        sx, sy = sign_xy(ch)
        nm = film.add(Txt(str(ch), sx - 2500, sy + 720, 2050, -5.0, rgb=RED, align="left", track=0.0))
        tg = film.add(Tag(f"AISLE {ch}", sx - 1300, sy - 950, 300, -5.0, rgb=RED, align="left", sfx=False))
        l1 = film.add(Txt(TITLES[ch][0], sx - 1300, sy + 130, 700, -5.0, align="left", max_w=3900))
        l2 = film.add(Txt(TITLES[ch][1], sx - 1300, sy + 860, 700, -5.0, align="left", max_w=3900))
        ctx.signs[ch] = types.SimpleNamespace(num=nm, tag=tg, title=(l1, l2), x=sx, y=sy)

    # ---------------------------------------------------------------- chapters
    for ch in range(1, 7):
        path = HERE / "chapters" / f"ch{ch:02d}.py"
        if path.exists():
            spec = importlib.util.spec_from_file_location(f"l019_ch{ch:02d}", path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            mod.build(film, doc, ctx)
            ctx.built.append(ch)
        else:
            _placeholder(film, ctx, ch)
            ctx.missing.append(ch)

    # ---------------------------------------------------------------- the U-turns between chapters (owned by the scaffold)
    # In the pause between two chapters the cart rounds the rack end: two wide keys (a short hold) over the next aisle's sign.
    for ch in range(1, 6):
        sx, sy = sign_xy(ch + 1)
        gap = t0(ch + 1) - t1(ch)
        zu = 0.56
        d = 1 if down(ch) else -1                           # the cart comes in from above (odd -> even aisle) or from below
        for u, dy, zz in ((0.50, -90 * d, zu), (0.76, 90 * d, zu * 1.04)):         # two keys = a short hold on the title card
            tm = t1(ch) + u * gap
            film.cam(tm, sx - 350, sy + dy + 0.15 * 2160 / zz, zz, 0.6 * d)
            film.focus(tm, sx - 300, sy, 4200, 0.25)

    path = HERE / "chapters" / "finale.py"
    if path.exists():
        spec = importlib.util.spec_from_file_location("l019_finale", path)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        mod.build(film, doc, ctx)
    else:
        _placeholder_finale(film, ctx)
    film.fade_in = 0.0                                     # frame 0 is the hook
    film.ctx = ctx
    return film


def _placeholder(film, ctx, ch):
    """A chapter that is not built yet: the cart rolls along its aisle for the whole of its line range."""
    lo, hi = ctx.LINES[ch]
    for k in (0, ctx.NST - 1):
        x, y = ctx.st(ch, k)
        film.add(Txt(f"CHAPTER {ch}  ·  LINES {lo}–{hi}  ·  TO BUILD", x, y, 330, ctx.t0(ch) - 1.0, rgb=ctx.S.mute, t_out=ctx.t_final, max_w=3400))
    ctx.frame(ctx.t0(ch) + 0.45, *ctx.st(ch, 0), strength=0.2)
    ctx.frame(ctx.t1(ch) + 0.3, *ctx.st(ch, ctx.NST - 1), strength=0.2)


def _placeholder_finale(film, ctx):
    """No finale yet: a plain pull-back to the whole floor plan (replace with chapters/finale.py)."""
    l, t, r, b = ctx.board
    w, h = r - l, b - t
    z = 0.60 * kit.FW / w
    cx, cy = l - 0.04 * kit.FW / z + kit.FW / z / 2, t - 0.12 * 2160 / z + 2160 / z / 2
    film.cam(ctx.t_final + 1.8, cx, cy, z, 0.0); film.focus(ctx.t_final + 1.8, (l + r) / 2, (t + b) / 2, w * 0.9, 0.05)
    film.cam(film.duration, cx + 200, cy + 100, z * 1.02, 0.0); film.focus(film.duration, (l + r) / 2, (t + b) / 2, w * 0.9, 0.05)
