"""L018_airlines  HOW AIRLINES REALLY MAKE MONEY: $4.50 A PASSENGER   16:9 long film (1920x1080), night look.

Built in stages. This file is the SCAFFOLD: it makes the Film, the shared look, the board geometry, the gate
signs and the `ctx` every chapter gets, then calls chapters/ch01.py ... ch06.py and chapters/finale.py in order.
A chapter module that does not exist yet is replaced by a placeholder (two camera keys on its region and its
gate sign), so the film always builds and any chapter can be probed on its own.

    READ STATE.md AND LAYOUT.md FIRST.  One chapter = one module:  chapters/chNN.py  ->  build(film, doc, ctx)

The board (world px; 4K px at zoom 1, a 16:9 frame at zoom z shows 3840/z x 2160/z):

    six chapter REGIONS on a 3 x 2 grid, a round trip:     ch1 -> ch2 -> ch3
                                                           ch6 <- ch5 <- ch4
    each region = 3 x 2 STATIONS (one beat or pair of beats each), station box 3600 x 1600, pitch 4600 x 2900.
    ctx.st(ch, col, row) is a station centre.  Above each region sits its gate sign (only seen in wide shots).
"""
import importlib.util
import pathlib
import sys
import types

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[0] / "_kit"))          # films/_kit (shared kit)
sys.path.insert(0, str(HERE))                              # this film: facts.py, items.py
import kit                                                 # noqa: E402
from kit import GOLD, GREEN, RED, Cam, CaptionBand, Tag, Timing, Txt   # noqa: E402
from engine import Film, Route                             # noqa: E402

import facts as F                                          # noqa: E402  (re-runs the old spec's asserts on import)

LOOK = "night"                    # dark navy board, strong glow; brand navy + gold. One accent: GOLD. RED = losses only.
SW, SH = 3600, 1600               # a station's box (fills the safe box at zoom 0.95)
PX, PY = 4600, 2900               # station pitch inside a region
RX, RY = 16100, 8700              # region pitch
SAFE = 0.74                       # heroes stay in the top 74 % of the frame (captions take the bottom 26 %)
ORG = {1: (0, 0), 2: (RX, 0), 3: (2 * RX, 0), 4: (2 * RX, RY), 5: (RX, RY), 6: (0, RY)}       # station (0, 0) of each region
LINES = {1: (1, 16), 2: (17, 29), 3: (30, 45), 4: (46, 56), 5: (57, 66), 6: (67, 80)}          # first, last line id
TITLES = {1: "THE $4.50 PROBLEM", 2: "WHY IT'S SO HARD", 3: "THE MILES MACHINE", 4: "BAGS, SEATS & FREIGHT",
          5: "BUFFETT'S WARNING", 6: "WHAT IT MEANS FOR YOU"}
TAKEAWAY = {1: "2¢ OF EVERY DOLLAR  ·  3 SEATS FROM A LOSS", 2: "LOST 2020–22: $182B  ·  EARNED SINCE: $146B",
            3: "ONE CARD DEAL: $8.2B  ·  MORE THAN DELTA'S PRE-TAX PROFIT", 4: "ONLY 72¢ OF EVERY DOLLAR COMES FROM TICKETS",
            5: "“THINK AIRLINES.”", 6: "EARN AND SPEND  ·  DON'T HOARD"}
ENTRY = {1: (0, 0), 2: (0, 0), 3: (0, 0), 4: (2, 0), 5: (2, 0), 6: (2, 0)}                     # station the camera arrives at
ARRIVE = {2: (-2050, 0), 3: (-2050, 0), 4: (0, -1050), 5: (2050, 0), 6: (2050, 0)}             # where the route line reaches it
assert round(F.lost_20_22 / 1e9) == 182 and round(F.made_23_26 / 1e9) == 146 and round(F.ticket_share * 100) == 72


def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    S = kit.use_look(LOOK)
    cam = Cam(film, "long", at=0.40)                       # a hero point sits 50 % across, 40 % down

    def st(ch, col=0, row=0):
        """Centre (x, y) of station (col 0..2, row 0..1) of chapter ch."""
        ox, oy = ORG[ch]
        return ox + col * PX, oy + row * PY

    def rect(ch):
        """(left, top, right, bottom) of a chapter's region (its six stations plus a margin)."""
        ox, oy = ORG[ch]
        return ox - SW / 2 - 100, oy - SH / 2 - 100, ox + 2 * PX + SW / 2 + 100, oy + PY + SH / 2 + 100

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

    def arrive(ch):
        """World point where the route line from the chapter before reaches chapter ch."""
        x, y = st(ch, *ENTRY[ch]); dx, dy = ARRIVE[ch]
        return x + dx, y + dy

    def route_out(ch, start, t, dur=1.3, bend=0.12, **k):
        """Chapter ch's exit: a thin route line from `start` (x, y) to the next chapter's arrival point.
        It fades at the final pull-back (the finale draws its own thick route)."""
        return film.add(Route(start, arrive(ch + 1), t, dur=dur, bend=bend, width=k.pop("width", 12), t_out=ctx.t_final - 0.3, **k))

    ctx = types.SimpleNamespace(
        film=film, doc=doc, T=T, L=L, E=E, W=W, S=S, F=F, cam=cam, frame=frame, fit=fit, st=st, rect=rect, head=head, note=note,
        t0=t0, t1=t1, arrive=arrive, route_out=route_out, add=film.add,
        GOLD=GOLD, GREEN=GREEN, RED=RED, SW=SW, SH=SH, PX=PX, PY=PY, RX=RX, RY=RY, SAFE=SAFE,
        ORG=ORG, LINES=LINES, TITLES=TITLES, TAKEAWAY=TAKEAWAY, ENTRY=ENTRY,
        t_final=L(79),                                     # the final pull-back starts with line 79
        board=(rect(1)[0], rect(1)[1] - 3500, rect(3)[2], rect(4)[3]),      # everything, gate signs included
        signs={}, built=[], missing=[])

    # the caption mask: the plain board again over the bottom 20 % of the frame (subtitles sit at 82-93 %)
    ctx.band = film.add(CaptionBand(film, top=0.80, soft=0.03))

    # ---------------------------------------------------------------- gate signs (only seen in wide shots)
    for ch in range(1, 7):
        l, t, r, b = rect(ch)
        tg = film.add(Tag(f"GATE {ch}", l, t - 3050, 560, t0(ch) - 0.8, rgb=GOLD, align="left", sfx=False))
        ti = film.add(Txt(TITLES[ch], l, t - 1050, 1500, t0(ch) - 0.8, align="left", max_w=r - l))
        tk = film.add(Txt(TAKEAWAY[ch], l, t - 330, 560, ctx.t_final, rgb=S.accent, align="left", max_w=r - l))
        ctx.signs[ch] = types.SimpleNamespace(tag=tg, title=ti, takeaway=tk, x=l, y=t - 1050)

    # ---------------------------------------------------------------- chapters
    for ch in range(1, 7):
        path = HERE / "chapters" / f"ch{ch:02d}.py"
        if path.exists():
            spec = importlib.util.spec_from_file_location(f"l018_ch{ch:02d}", path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            mod.build(film, doc, ctx)
            ctx.built.append(ch)
        else:
            _placeholder(film, ctx, ch)
            ctx.missing.append(ch)
    path = HERE / "chapters" / "finale.py"
    if path.exists():
        spec = importlib.util.spec_from_file_location("l018_finale", path)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        mod.build(film, doc, ctx)
    film.fade_in = 0.0                                     # frame 0 is the hook
    film.ctx = ctx
    return film


def _placeholder(film, ctx, ch):
    """A chapter that is not built yet: its region and gate sign, framed for the whole of its line range."""
    l, t, r, b = ctx.rect(ch)
    cx, cy, w, h = (l + r) / 2, (t - 3300 + b) / 2, r - l, b - t + 3300
    film.add(Txt(f"CHAPTER {ch}  ·  LINES {ctx.LINES[ch][0]}–{ctx.LINES[ch][1]}  ·  TO BUILD", cx, (t + b) / 2, 700, ctx.t0(ch),
                 rgb=ctx.S.mute, t_out=ctx.t_final))
    ctx.frame(ctx.t0(ch) + 0.3, cx, cy, w, h, strength=0.2)
    ctx.frame(ctx.t1(ch) + 0.2, cx, cy, w, h, zoom=ctx.fit(w, h) * 1.04, strength=0.2)
