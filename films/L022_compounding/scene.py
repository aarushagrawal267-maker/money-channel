r"""L022_compounding  COMPOUND INTEREST EXPLAINED: SAME $96K, 2.4X THE MONEY   16:9 long film (1920x1080), snow look,
ONE orange accent (orange = growth: money made by money; also the key figure, pen marks, warnings).

Built in stages. This file is the SCAFFOLD: it makes the Film, the look, the board (THE LONG HILL: a snowfield seen
from above with ONE snowball rolling down a switchback track, one stretch per chapter), the trail signs at the bends,
the snowball's run and the `ctx` every chapter gets, then calls chapters/ch01.py ... ch06.py and chapters/finale.py
in order. A chapter module that does not exist yet is replaced by a placeholder (camera keys on its band), so the film
always builds and any chapter can be probed on its own.

    READ STATE.md AND LAYOUT.md FIRST.  One chapter = one module:  chapters/chNN.py  ->  build(film, doc, ctx)

The board (world px; 4K px at zoom 1, a 16:9 frame at zoom z shows 3840/z x 2160/z):

    THE LONG HILL (title, top left)                                               (the ball starts top right)
          .------------------------------------------------------------------------------------------------ START
    [2:  ] (  <-  F  <-  E  <-  D  <-  C  <-  B  <-  A    ch 1, read RIGHT -> LEFT  )  [1 THE SNOWBALL ]
     \__________________________________________________________________________________________________
          (  A  ->  B  ->  C  ->  D  ->  E  ->  F    ch 2, read LEFT -> RIGHT  )                   [payoff 2]
     [1 LEVER 1 ]                                                                                       |
     ___________________________________________________________________________________________________/
    ... six stretches; the track (a rolled groove) sits 1400 above each band's centre line and turns in a hairpin
    (radius 1500) at the end where the chapter finishes; the ball (and the track) grow all the way down.
    Every chapter has six STATIONS (box 3600 x 1600) at x = 0, 4600, ... 23000 on its band (y = (ch - 1) * 3000);
    ctx.st(ch, k) gives station k in VISITING order (k = 0 is where the chapter starts). Left of x = -2300 and right
    of x = 25300 are the ZONES with the signs: the chapter's number + title where it starts, its payoff where it ends.
    Between two chapters scene.py owns the camera (the TURN): the payoff sign plants, the ball rolls round the bend
    with the camera, the next chapter's sign holds half a second, then the chapter takes over.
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
from items import (ICE, INK, MUTE, ORANGE, SNOW_SH, WHITE, Run, Sign, Snow, SnowBand)   # noqa: E402

# the look: the engine's light studio finish, cooled for snow; the board itself is items.Snow
LOOK = dict(LOOKS["studio"], bg=(228, 234, 242), grade=(0.99, 1.0, 1.02), grain=0.012, glow=0.04, vignette=0.26,
            curve=0.10, dim=(62, 82, 110))
SW, SH = 3600, 1600               # a station's box (fills the safe box at zoom 0.90)
PX, BP, NST = 4600, 3000, 6       # station pitch along a band, band (chapter) pitch, stations per band
SAFE = 0.74                       # heroes stay in the top 74 % of the frame (captions take the bottom 26 %)
XL = -SW / 2 - 500                # inner edge of the left zone (x = -2300)
XR = (NST - 1) * PX + SW / 2 + 500    # inner edge of the right zone (x = 25300)
XZL, XZR = -4600, 27600           # centres of the zone signs (left / right)
XHL, XHR = -6700, 29700           # x where the track turns (the hairpin's centre x), left / right
TRACK_DY, BEND_R = -1400, 1500    # the track runs 1400 above each band's centre line; hairpin radius (= BP / 2)
SIGN_W, SIGN_H = 3400, 1300
DIR = {1: -1, 2: 1, 3: -1, 4: 1, 5: -1, 6: 1}             # -1 = the chapter is read (and the ball rolls) right -> left
LINES = {1: (1, 18), 2: (19, 28), 3: (29, 39), 4: (40, 52), 5: (53, 66), 6: (67, 78)}          # first, last line id
FINALE = (79, 80)
TITLES = {1: ("WHAT COMPOUNDING IS", "THE SNOWBALL"), 2: ("LEVER 1 OF 4", "THE AMOUNT"), 3: ("LEVER 2 OF 4", "THE RATE"),
          4: ("LEVER 3 OF 4", "TIME"), 5: ("LEVER 4 OF 4", "THE LEAKS"), 6: ("THE TEST", "WHICH LEVER WINS?")}
LEVER = {2: 1, 3: 2, 4: 3, 5: 4}  # the orange disc on a chapter's sign = its LEVER number (ch1 D: 1 AMOUNT, 2 RATE, 3 TIME,
                                  # 4 LEAKS), not the chapter number; chapters 1 and 6 are not a lever: no disc
X_START = XHR + 1100              # where the ball starts (top right)
X_FINISH = XZR + 900              # where the ball stops (above chapter 6's payoff sign)
Y_TITLE = TRACK_DY - 1900         # the hill's title (baseline)
BOARD = (XHL - BEND_R - 500, Y_TITLE - 1500, XHR + BEND_R + 400, 5 * BP + SH / 2 + 400)   # everything drawn (finale)
P_END = (XHR + BEND_R + 350, 5 * BP)   # the end screen's fixed point: right of every drawn thing (see LAYOUT.md)


def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    S = kit.use_look("studio")
    kit._cur.update(ink=INK, mute=MUTE, accent=ORANGE, good=ORANGE, bad=MUTE, panel=WHITE, rail=SNOW_SH,
                    on_accent=(255, 255, 255), dim=LOOK["dim"], shadow=False, glow=0.0)
    for k_ in ("ink", "mute", "accent", "good", "bad", "panel", "rail", "on_accent", "dim"):
        setattr(S, k_, kit._cur[k_])
    cam = Cam(film, "long", at=0.40)                       # a hero point sits 50 % across, 40 % down

    def band_y(ch):
        """y of chapter ch's centre line (= the y of all its stations)."""
        return (ch - 1) * BP

    def col_x(c):
        """x of station column c (0 = next to the left zone, 5 = next to the right zone)."""
        return c * PX

    def st(ch, k=0):
        """Centre (x, y) of station k (0..NST-1) of chapter ch, in VISITING order (k = 0 is where it starts)."""
        return col_x(k if DIR[ch] > 0 else NST - 1 - k), band_y(ch)

    def zone_x(ch, end="start"):
        """x of the sign at the chapter's start or finish zone."""
        left = (DIR[ch] > 0) == (end == "start")
        return XZL if left else XZR

    def rect(ch):
        """(left, top, right, bottom) of a chapter's stations (its six boxes plus a margin)."""
        return col_x(0) - SW / 2 - 100, band_y(ch) - SH / 2 - 100, col_x(NST - 1) + SW / 2 + 100, band_y(ch) + SH / 2 + 100

    def fit(w, h, margin=0.90):
        return margin * min(kit.FW / w, SAFE * 2160.0 / h)

    def frame(t, x, y, w=SW, h=SH, zoom=None, rot=0.0, strength=0.2, radius=None, light=None):
        """Camera + light key that frames a block (centre x, y; size w x h) inside the safe box. Returns the zoom."""
        z = zoom or fit(w, h)
        cam(t, x, y, z, rot, radius=radius or max(w, h) * 0.8, strength=strength, at=0.39, ax=0.5, light=light)
        return z

    def head(text, x, y, t, size=110, **k):
        """A station's small header line (grey-blue, tracked)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", MUTE), track=k.pop("track", 0.07), **k))

    def note(text, x, y, t, size=84, **k):
        """A source / assumption line (the smallest type allowed: 84)."""
        return film.add(Txt(text, x, y, size, t, rgb=k.pop("rgb", MUTE), track=k.pop("track", 0.06), **k))

    def Land(x, y, size, value, t, **k):
        """A FACT that lands at once on its word: no roll (start = value), so no frame ever shows a passing number.
        Before t it shows breathing orange question marks if spin_from= is given."""
        return Num(x, y, size, value, t, dur=0.01, start=value, **k)

    def t0(ch):
        return L(LINES[ch][0])

    def t1(ch):
        return E(LINES[ch][1])

    snow = film.add(Snow((BOARD[0] - 6000, BOARD[1] - 6000, BOARD[2] + 9000, BOARD[3] + 6000)))
    ctx = types.SimpleNamespace(
        film=film, doc=doc, T=T, L=L, E=E, W=W, S=S, F=F, cam=cam, frame=frame, fit=fit, st=st, band_y=band_y,
        col_x=col_x, zone_x=zone_x, rect=rect, head=head, note=note, Land=Land, t0=t0, t1=t1, add=film.add,
        INK=INK, MUTE=MUTE, ORANGE=ORANGE, ICE=ICE, SW=SW, SH=SH, PX=PX, BP=BP, NST=NST, SAFE=SAFE, XL=XL, XR=XR,
        XZL=XZL, XZR=XZR, XHL=XHL, XHR=XHR, TRACK_DY=TRACK_DY, BEND_R=BEND_R, DIR=DIR, LINES=LINES, TITLES=TITLES, LEVER=LEVER,
        FINALE=FINALE, BOARD=BOARD, P_END=P_END, snow=snow, t_final=E(LINES[6][1]) + 0.1,
        signs={}, payoffs={}, built=[], missing=[])

    # ---------------------------------------------------------------- the caption mask: plain snow over the bottom 20 %
    ctx.band = film.add(SnowBand(film, snow, top=0.80, soft=0.03))

    # ---------------------------------------------------------------- the hill's title (seen in wide shots and the finale)
    ctx.head_items = [
        film.add(Txt("THE LONG HILL", BOARD[0] + 500, Y_TITLE, 1150, -5.0, align="left", track=0.06)),
        film.add(Txt("YOUR MONEY IS THE SNOWBALL  ·  THE HILL IS TIME  ·  AN ILLUSTRATION", BOARD[0] + 530, Y_TITLE + 420, 300,
                     -5.0, rgb=MUTE, align="left", track=0.08)),
    ]

    # ---------------------------------------------------------------- the snowball's run (track + ball)
    import math
    pts = []

    def line_pts(x0, x1, y):
        n = max(2, int(abs(x1 - x0) / 400))
        return [(x0 + (x1 - x0) * i / n, y) for i in range(n + 1)]

    def bend_pts(xc, yc, side):
        """Half circle from the top (yc - R) round the outer side (side -1 = left, +1 = right) to the bottom."""
        out = []
        for i in range(1, 48):
            th = math.pi * i / 48
            out.append((xc + side * BEND_R * math.sin(th), yc - BEND_R * math.cos(th)))
        return out

    marks = {}                                                  # s along the path at key places, per chapter
    for ch in range(1, 7):
        yt = band_y(ch) + TRACK_DY
        xs = X_START if ch == 1 else (XHL if DIR[ch] > 0 else XHR)
        xe = X_FINISH if ch == 6 else (XHR if DIR[ch] > 0 else XHL)
        pts += line_pts(xs, xe, yt)[(1 if pts else 0):]
        if ch < 6:
            pts += bend_pts(xe, yt + BEND_R, DIR[ch])
    run = Run(pts, [(0.0, 0.0)], r0=70, r1=430)
    # the ball's timetable: slow along each stretch during its chapter (out of shot, above the stations), then through
    # the bend in the turn with the camera
    keys = [(-5.0, 0.0), (L(1), 0.0)]
    for ch in range(1, 7):
        yt = band_y(ch) + TRACK_DY
        xf = zone_x(ch, "finish")
        s_in = run.s_of_point(xf - DIR[ch] * 3400, yt)           # approaching the payoff sign as the chapter ends
        s_sign = run.s_of_point(xf + DIR[ch] * 150, yt)
        keys.append((t1(ch) - 1.2, s_in))
        if ch < 6:
            xh = XHR if DIR[ch] > 0 else XHL
            s_b0 = run.s_of_point(xh, yt)
            s_b1 = run.s_of_point(xh, yt + 2 * BEND_R)
            keys += [(t1(ch) + 0.80, s_b0 - 150), (t0(ch + 1) - 0.45, s_b1 + 250)]   # with the camera round the bend
            marks[ch] = dict(s_in=s_in, s_sign=s_sign, s_b0=s_b0, s_b1=s_b1)
        else:
            keys.append((t1(ch) + 1.2, run.s_of_point(X_FINISH, yt)))
            marks[ch] = dict(s_in=s_in, s_sign=s_sign)
    run.keys = sorted(keys)
    ctx.run = film.add(run)
    ctx.run_marks = marks

    # ---------------------------------------------------------------- the signs: number + title where a chapter starts
    for ch in range(1, 7):
        xz, yb = zone_x(ch, "start"), band_y(ch)
        kick, title = TITLES[ch]
        ctx.signs[ch] = film.add(Sign(xz, yb, SIGN_W, SIGN_H, -5.0, num=LEVER.get(ch), kicker=kick, title=title, sfx=False))
    # ... and the chapter's payoff where it ends (planted as the chapter's last line ends; facts.PAYOFF)
    for ch in range(1, 7):
        xz, yb = zone_x(ch, "finish"), band_y(ch)
        kick, fig = F.PAYOFF[ch]
        tin = t1(ch) + 0.1
        ctx.payoffs[ch] = film.add(Sign(xz, yb, SIGN_W, SIGN_H, tin, kicker=kick, figure=fig))

    # ---------------------------------------------------------------- chapters
    for ch in range(1, 7):
        path = HERE / "chapters" / f"ch{ch:02d}.py"
        if path.exists():
            spec = importlib.util.spec_from_file_location(f"l022_ch{ch:02d}", path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            mod.build(film, doc, ctx)
            ctx.built.append(ch)
        else:
            _placeholder(film, ctx, ch)
            ctx.missing.append(ch)

    # ---------------------------------------------------------------- the turns between chapters (owned by the scaffold)
    # In the 2.0 s pause after chapter ch: the camera pulls out to the payoff sign at the finish zone (planted at
    # E(last) + 0.1), holds it while the ball rolls in above it, follows the ball round the hairpin and holds the next
    # chapter's number + title sign half a second. The aim leans toward the bend so the hold shows the turning track,
    # and keeps the stations of both chapters out of the frame.
    for ch in range(1, 6):
        a_, b_ = t1(ch), t0(ch + 1)
        yb, yn = band_y(ch), band_y(ch + 1)
        xz = zone_x(ch, "finish")
        out = -1 if xz < 0 else 1                               # the side the bend is on
        xh = XHL if out < 0 else XHR
        film.cam(a_ + 0.50, xz + out * 330, yb + 80, 0.62, 0.3 * out)      # the payoff sign at 45 % of the height
        film.focus(a_ + 0.50, xz, yb, 3600, 0.12)
        # (stage 2: the bend takes 0.75 s instead of 0.6, so it reads as a swoop, not a jolt: the payoff hold ends at
        # a + 0.80 and the next sign's hold starts at b - 0.45 and runs to b - 0.02)
        film.cam(a_ + 0.80, xz + out * 360, yb + 90, 0.635, 0.2 * out)
        film.focus(a_ + 0.80, xz, yb, 3600, 0.12)
        tm = 0.5 * (a_ + 0.80 + b_ - 0.45)                      # round the bend with the ball
        film.cam(tm, xh + out * 500, (yb + yn) / 2 + 300, 0.40, 0.0)
        film.focus(tm, xh, (yb + yn) / 2, 6000, 0.06)
        film.cam(b_ - 0.45, xz + out * 650, yn + 100, 0.56, -0.2 * out)    # the next chapter's sign, held about half a second
        film.focus(b_ - 0.45, xz, yn, 3600, 0.12)
        film.cam(b_ - 0.02, xz + out * 680, yn + 110, 0.575, -0.3 * out)
        film.focus(b_ - 0.02, xz, yn, 3600, 0.12)
        assert ctx.payoffs[ch].t_in + 0.4 < a_ + 0.80 and b_ - 0.45 > tm + 0.12, (ch, a_, b_)

    path = HERE / "chapters" / "finale.py"
    if path.exists():
        spec = importlib.util.spec_from_file_location("l022_finale", path)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        mod.build(film, doc, ctx)
    else:
        _placeholder_finale(film, ctx)
    film.fade_in = 0.0                                     # frame 0 is the hook
    film.fade_out = 0.6                                    # a light look: only a short fade at the very end
    film.ctx = ctx
    return film


def _placeholder(film, ctx, ch):
    """A chapter that is not built yet: the camera runs along its band for the whole of its line range."""
    lo, hi = ctx.LINES[ch]
    for k in (0, ctx.NST - 1):
        x, y = ctx.st(ch, k)
        film.add(Txt(f"CHAPTER {ch}  ·  LINES {lo}–{hi}  ·  TO BUILD", x, y, 300, ctx.t0(ch) - 1.0, rgb=ctx.MUTE, max_w=3400))
    ctx.frame(ctx.t0(ch) + 0.45, *ctx.st(ch, 0), strength=0.15)
    ctx.frame(ctx.t1(ch) + (0.1 if ch < 6 else -0.6), *ctx.st(ch, ctx.NST - 1), strength=0.15)   # (ch 6: the finale's key follows)


def _placeholder_finale(film, ctx):
    """No finale yet: from chapter 6's last key, the camera goes to chapter 6's payoff sign (the bottom right of the
    hill) with the fixed point P_END at 60 % across, then zooms out about P_END until the whole hill fills the LEFT
    60 % of the frame: nothing ever enters the right 40 % (the end screen). Replace with chapters/finale.py."""
    l, t, r, b = ctx.BOARD
    px, py = ctx.P_END
    zf = 0.57 * kit.FW / (px - l)                          # the board from 3 % to 60 % across
    def at(z, fy=0.62):
        """camera centre that puts P_END at 60 % across and fy down at zoom z"""
        return px + (0.5 - 0.60) * kit.FW / z, py + (0.5 - fy) * 2160 / z
    t_a = ctx.t_final + 0.6
    z0 = 0.38
    cx, cy = at(z0, 0.47)                                  # chapter 6 ends ON its payoff sign, P_END at 60 % across
    film.cam(ctx.t_final, cx - 60, cy, z0 * 1.02, 0.0); film.focus(ctx.t_final, ctx.XZR, py, 4000, 0.1)
    cx, cy = at(z0, 0.47)
    film.cam(t_a, cx, cy, z0, 0.0); film.focus(t_a, ctx.XZR, py, 4000, 0.1)
    n = 10
    for i in range(1, n + 1):
        u = i / n
        z = z0 * (zf / z0) ** (u * u * (3 - 2 * u))
        fy = 0.47 + (0.66 - 0.47) * u
        cx, cy = at(z, fy)
        film.cam(t_a + 1.6 * u, cx, cy, z, 0.0)
    film.focus(t_a + 1.6, (l + r) / 2, (t + b) / 2, (r - l) * 0.9, 0.03)
    cx, cy = at(zf * 1.012, 0.66)
    film.cam(film.duration, cx, cy, zf * 1.012, 0.0); film.focus(film.duration, (l + r) / 2, (t + b) / 2, (r - l) * 0.9, 0.03)
