r"""L023_netflix_blockbuster  NETFLIX VS BLOCKBUSTER: WHY BLOCKBUSTER REALLY FAILED   16:9 long film (1920x1080),
THE CUTTING ROOM look: a black-and-white film print on an editor's light table, ONE cerise accent (the editor's grease
pencil: the key figure, the marks, the fee customers hated).

Built in stages. This file is the SCAFFOLD: it makes the Film, the look, the board (ONE 35mm film strip laid in a
switchback across a light table: six runs = six REELS = six chapters, joined by loops of film), the clapper slates at
the head of every reel, the editor's tape notes at their tails, the caption mask and the `ctx` every chapter gets, then
calls chapters/ch01.py ... ch06.py and chapters/finale.py in order. A chapter module that does not exist yet is
replaced by a placeholder (camera keys on its band), so the film always builds and any chapter can be probed alone.

    READ STATE.md AND LAYOUT.md FIRST.  One chapter = one module:  chapters/chNN.py  ->  build(film, doc, ctx)

The board (world px; 4K px at zoom 1, a 16:9 frame at zoom z shows 3840/z x 2160/z):

    WHY BLOCKBUSTER REALLY FAILED (title on the table, top left)                              the film's HEAD -> (top right)
    (loop) [tape 1] [ F ] <- [ E ] <- [ D ] <- [ C ] <- [ B ] <- [ A ]  [SLATE 1]  ====   reel 1, read RIGHT -> LEFT
      \__  [SLATE 2] [ A ] -> [ B ] -> [ C ] -> [ D ] -> [ E ] -> [ F ]  [tape 2]  __     reel 2, read LEFT -> RIGHT
           ...                                                                       /   (loop)
    six runs of film, pitch 3000 (ctx.BP); each run has six FRAMES (windows 3800 x 1760; a station's content box is
    3600 x 1600 inside it) at x = 0, 4600, ... 23000 (ctx.col_x); ctx.st(ch, k) = station k in VISITING order. Left
    of x = -2300 and right of x = 25300 the film is plain LEADER: the chapter's clapper slate where it starts, the
    editor's tape note (its payoff) where it ends. Between two chapters scene.py owns the camera (the TURN): the tape
    note is stuck on, the camera follows the film round its loop, the next reel's slate claps, then the chapter takes over.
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
from items import (ACCENT, GHOST, INK, MUTE, PAPER, STRIP_W, TABLE_INK, WIN_H, WIN_W, CuttingRoom, FilmBand, Slate,  # noqa: E402
                   TapeNote)

# the look: a black-and-white print on a light table (the board itself is items.CuttingRoom)
LOOK = dict(LOOKS["charcoal"], bg=(18, 17, 17), grade=(1.0, 1.0, 1.0), grain=0.024, glow=0.14, vignette=0.42, curve=0.22,
            dim=(12, 11, 11))
SW, SH = 3600, 1600               # a station's content box (inside its frame window, 3800 x 1760)
PX, BP, NST = 4600, 3000, 6       # frame pitch along a run, run (chapter) pitch, frames per run
SAFE = 0.74                       # heroes stay in the top 74 % of the frame (captions take the bottom 26 %)
XL = -SW / 2 - 500                # inner edge of the left leader zone (x = -2300)
XR = (NST - 1) * PX + SW / 2 + 500    # inner edge of the right leader zone (x = 25300)
XZL, XZR = -4600, 27600           # centres of the zone signs (left / right)
XHL, XHR = -6700, 29700           # x where the film loops (a loop's centre x), left / right
LOOP_R = BP / 2                   # the loops' centre-line radius (1500)
SIGN_W, SIGN_H = 3400, 1300       # slates and tape notes at the zones
DIR = {1: -1, 2: 1, 3: -1, 4: 1, 5: -1, 6: 1}             # -1 = the reel is visited right -> left
LINES = {1: (1, 16), 2: (17, 29), 3: (30, 47), 4: (48, 65), 5: (66, 86), 6: (87, 108)}         # first, last line id
FINALE = (109, 110)
X_HEAD = XZR + 2900               # the film's head (top right, beyond reel 1's slate)
X_TAIL = XZR + 2900               # the film's tail (bottom right, beyond reel 6's tape)
Y_TITLE = -STRIP_W / 2 - 1500     # the table's title (baseline), above reel 1
BOARD = (XHL - LOOP_R - STRIP_W / 2 - 500, Y_TITLE - 1500, XHR + LOOP_R + STRIP_W / 2 + 400, 5 * BP + STRIP_W / 2 + 400)
P_END = (XHR + LOOP_R + STRIP_W / 2 + 250, 5 * BP)       # the end screen's fixed point: right of every drawn thing


def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    S = kit.use_look("charcoal")
    kit._cur.update(ink=INK, mute=MUTE, accent=ACCENT, good=ACCENT, bad=ACCENT, panel=(44, 41, 40), rail=GHOST,
                    on_accent=(255, 255, 255), dim=LOOK["dim"], shadow=True, glow=0.0)
    for k_ in ("ink", "mute", "accent", "good", "bad", "panel", "rail", "on_accent", "dim"):
        setattr(S, k_, kit._cur[k_])
    cam = Cam(film, "long", at=0.40)                       # a hero point sits 50 % across, 40 % down

    def band_y(ch):
        """y of reel ch's centre line (= the y of all its frames)."""
        return (ch - 1) * BP

    def col_x(c):
        """x of frame column c (0 = next to the left leader, 5 = next to the right leader)."""
        return c * PX

    def st(ch, k=0):
        """Centre (x, y) of station (frame) k (0..NST-1) of chapter ch, in VISITING order (k = 0 is where it starts)."""
        return col_x(k if DIR[ch] > 0 else NST - 1 - k), band_y(ch)

    def zone_x(ch, end="start"):
        """x of the sign at the reel's start (its slate) or finish (its tape note)."""
        left = (DIR[ch] > 0) == (end == "start")
        return XZL if left else XZR

    def rect(ch):
        """(left, top, right, bottom) of a chapter's frames (its six windows)."""
        return col_x(0) - WIN_W / 2, band_y(ch) - WIN_H / 2, col_x(NST - 1) + WIN_W / 2, band_y(ch) + WIN_H / 2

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
        Before t it shows breathing cerise question marks if spin_from= is given."""
        return Num(x, y, size, value, t, dur=0.01, start=value, **k)

    def t0(ch):
        return L(LINES[ch][0])

    def t1(ch):
        return E(LINES[ch][1])

    # ---------------------------------------------------------------- the board: the light table and ONE film strip
    segs, windows = [], []
    for ch in range(1, 7):
        y = band_y(ch)
        xs = X_HEAD if ch == 1 else (XHL if DIR[ch] > 0 else XHR)
        xe = X_TAIL if ch == 6 else (XHR if DIR[ch] > 0 else XHL)
        segs.append(("line", xs, xe, y))
        if ch < 6:
            segs.append(("loop", xe, y, DIR[ch]))
        windows += [(st(ch, k)[0], y, f"{ch}{'ABCDEF'[k]}") for k in range(NST)]     # edge print: reel + frame letter
    board = film.add(CuttingRoom(segs, windows, LOOP_R, BOARD))
    ctx = types.SimpleNamespace(
        film=film, doc=doc, T=T, L=L, E=E, W=W, S=S, F=F, cam=cam, frame=frame, fit=fit, st=st, band_y=band_y,
        col_x=col_x, zone_x=zone_x, rect=rect, head=head, note=note, Land=Land, t0=t0, t1=t1, add=film.add,
        INK=INK, MUTE=MUTE, ACCENT=ACCENT, GHOST=GHOST, SW=SW, SH=SH, PX=PX, BP=BP, NST=NST, SAFE=SAFE, XL=XL, XR=XR,
        XZL=XZL, XZR=XZR, XHL=XHL, XHR=XHR, LOOP_R=LOOP_R, DIR=DIR, LINES=LINES, FINALE=FINALE, BOARD=BOARD, P_END=P_END,
        board=board, t_final=E(LINES[6][1]) + 0.1, slates={}, notes={}, built=[], missing=[])

    # ---------------------------------------------------------------- the caption mask: the plain board over the bottom 20 %
    ctx.band = film.add(FilmBand(film, board, top=0.80, soft=0.03))

    # ---------------------------------------------------------------- the table's title (wide shots and the finale)
    ctx.head_items = [
        film.add(Txt("WHY BLOCKBUSTER REALLY FAILED", BOARD[0] + 500, Y_TITLE, 1150, -5.0, rgb=TABLE_INK, align="left",
                     track=0.06, shadow=False)),
        film.add(Txt("ONE FILM, SIX REELS  ·  ONE CASE OR DISC = $100M  ·  DRAWN FOR THIS VIDEO", BOARD[0] + 530, Y_TITLE + 420, 300,
                     -5.0, rgb=(92, 94, 100), align="left", track=0.08, shadow=False)),
    ]

    # ---------------------------------------------------------------- the slates (where a reel starts) and the tape notes
    for ch in range(1, 7):
        xz, yb = zone_x(ch, "start"), band_y(ch)
        kick, title, sub = F.REELS[ch]
        t_clap = -4.0 if ch == 1 else t0(ch) - 0.30            # claps while the turn holds it (scene.py's turn)
        ctx.slates[ch] = film.add(Slate(xz, yb + 120, SIGN_W, SIGN_H, -5.0, kicker=kick, title=title, sub=sub, t_clap=t_clap,
                                        rot=-1.2 * DIR[ch], drop=False))
    for ch in range(1, 7):
        xz, yb = zone_x(ch, "finish"), band_y(ch)
        line, acc = F.PAYOFF[ch]
        # (stage 4: reels 1-5 stick their note on at E(last) - 0.25, off-screen while the camera leaves station F, so it is
        # complete when the camera arrives at E + 0.5: legible for the whole hold instead of ~0.3 s. Reel 6: at t_final.)
        t_note = t1(ch) + 0.1 if ch == 6 else t1(ch) - 0.25
        ctx.notes[ch] = film.add(TapeNote(xz, yb, SIGN_W, SIGN_H, t_note, kicker=f"END OF REEL {ch}  ·  EDITOR'S NOTE",
                                          line=line, accent=acc, rot=1.6 * DIR[ch]))

    # ---------------------------------------------------------------- chapters
    for ch in range(1, 7):
        path = HERE / "chapters" / f"ch{ch:02d}.py"
        if path.exists():
            spec = importlib.util.spec_from_file_location(f"l023_ch{ch:02d}", path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            mod.build(film, doc, ctx)
            ctx.built.append(ch)
        else:
            _placeholder(film, ctx, ch)
            ctx.missing.append(ch)

    # ---------------------------------------------------------------- the turns between chapters (owned by the scaffold)
    # In the 2.0 s pause after chapter ch: the camera pulls out to the tape note at the finish zone (stuck on at
    # E(last) + 0.1), holds it, follows the film round its loop and holds the next reel's slate while it claps
    # (L(next) - 0.30). The aim leans toward the loop so the hold shows the film turning and keeps both chapters'
    # frames out of shot.
    for ch in range(1, 6):
        a_, b_ = t1(ch), t0(ch + 1)
        yb, yn = band_y(ch), band_y(ch + 1)
        xz = zone_x(ch, "finish")
        out = -1 if xz < 0 else 1                               # the side the loop is on
        xh = XHL if out < 0 else XHR
        film.cam(a_ + 0.50, xz + out * 330, yb + 60, 0.62, 0.3 * out)      # the tape note
        film.focus(a_ + 0.50, xz, yb, 3600, 0.12)
        film.cam(a_ + 0.80, xz + out * 360, yb + 70, 0.635, 0.2 * out)
        film.focus(a_ + 0.80, xz, yb, 3600, 0.12)
        tm = 0.5 * (a_ + 0.80 + b_ - 0.45)                      # round the loop
        film.cam(tm, xh + out * 700, (yb + yn) / 2, 0.40, 0.0)
        film.focus(tm, xh, (yb + yn) / 2, 6000, 0.06)
        film.cam(b_ - 0.45, xz + out * 650, yn + 60, 0.56, -0.2 * out)     # the next reel's slate, held while it claps
        film.focus(b_ - 0.45, xz, yn, 3600, 0.12)
        film.cam(b_ - 0.10, xz + out * 680, yn + 70, 0.575, -0.3 * out)     # (stage 2: was L - 0.02; with the
        film.focus(b_ - 0.10, xz, yn, 3600, 0.12)                          # first key at L + 0.55: a 0.65 s move in)
        assert ctx.notes[ch].t_in + 0.4 < a_ + 0.80 and b_ - 0.45 > tm + 0.12, (ch, a_, b_)

    path = HERE / "chapters" / "finale.py"
    if path.exists():
        spec = importlib.util.spec_from_file_location("l023_finale", path)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        mod.build(film, doc, ctx)
    else:
        _placeholder_finale(film, ctx)
    film.fade_in = 0.0                                     # frame 0 is the hook
    film.fade_out = 0.6
    film.ctx = ctx
    return film


def _placeholder(film, ctx, ch):
    """A chapter that is not built yet: the camera runs along its reel for the whole of its line range."""
    lo, hi = ctx.LINES[ch]
    for k in (0, ctx.NST - 1):
        x, y = ctx.st(ch, k)
        film.add(Txt(f"REEL {ch}  ·  LINES {lo}–{hi}  ·  TO BUILD", x, y, 300, ctx.t0(ch) - 1.0, rgb=ctx.MUTE, max_w=3400))
    ctx.frame(ctx.t0(ch) + 0.45, *ctx.st(ch, 0), strength=0.15)
    ctx.frame(ctx.t1(ch) + (0.1 if ch < 6 else -0.6), *ctx.st(ch, ctx.NST - 1), strength=0.15)   # (ch 6: the finale's key follows)


def _placeholder_finale(film, ctx):
    """No finale yet: from chapter 6's last key, the camera goes to reel 6's tape note (the bottom right of the board)
    with the fixed point P_END at 60 % across, then zooms out about P_END until the whole board fills the LEFT 60 %
    of the frame: nothing ever enters the right 40 % (the end screen). Replace with chapters/finale.py."""
    l, t, r, b = ctx.BOARD
    px, py = ctx.P_END
    zf = 0.57 * kit.FW / (px - l)                          # the board from 3 % to 60 % across

    def at(z, fy=0.62):
        """camera centre that puts P_END at 60 % across and fy down at zoom z"""
        return px + (0.5 - 0.60) * kit.FW / z, py + (0.5 - fy) * 2160 / z
    t_a = ctx.t_final + 0.6
    z0 = 0.38
    cx, cy = at(z0, 0.47)
    film.cam(ctx.t_final, cx - 60, cy, z0 * 1.02, 0.0); film.focus(ctx.t_final, ctx.XZR, py, 4000, 0.1)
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
