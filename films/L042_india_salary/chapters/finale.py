"""Finale  (the turn onto U6 after line 92, the lift-off, lines 93-95, then the end-screen hold to the last frame, 7:41.8).

Chapter 6 ends on station 6F at E(92) - 0.15 with its yellow arrow pointing left along the row. From there (LAYOUT's finale;
L033-L041's method):
    the turn       the camera follows row 6 left to U6 (x -5,400, the end of the row). U6's payoff (CLOSED · VI · QUESTIONS TO
                   ASK / WHOSE? WHICH MEASURE? WHICH YEAR? / 5 QUESTIONS · 3 HABITS · NOT ADVICE: the STAGE-4 override) slides
                   in early and fast (from E(92) - 0.20, as U1-U5), so the whole board is in as the camera lands (E + 0.45) and
                   reads for about a second (held to E + 1.30, zoom 0.62-0.63; line 92's gap is 3.0 s)
    the lift-off   from E + 1.30 to L(93) - 0.45 (1.25 s): ONE zoom about a fixed point (log zoom, smoothstep) out to the WHOLE
                   STATION at ctx.Z_END, its centre at ctx.END_AT (30 % across, 38 % down: it spans 6-54 % across); every
                   station's small type fades as it begins (far away it would be specks; the U payoffs too; U6's stays to
                   t_go + 0.7); the stations' veils lift, so the six platforms read evenly as one story, top to bottom; the
                   board's legend card (over U6) is left out
    the end screen from L(94) - 0.4 (meta.json end_screen.start, 445.828 s) NOTHING enters the right 40 % of the frame (the
                   plain dark beyond the station): YouTube puts its end-screen elements there. The frame-fixed honesty line
                   (ctx.disclaimer) is off from the finale's start; the closing rows carry the honesty lines
    line 93        "₹22,699 a month is a true number, for fewer than one in four.": chapter I's hundred comes back above the
                   station (10 x 10, as 1A), pale; the first 24 fill blue on "Twenty-two" and 24 · ₹22,699 lands, / MONTH on
                   "month"; 1A itself is ringed in the world on "true" and 1B's three open-question tickets are punched (all
                   answered); a yellow bracket beside the 24 on "four"
    line 94        "Beside it stand ₹14,861 gross in thirty days, and ₹453 a day worked.": the next 56 fill terracotta and 56 ·
                   ₹14,861 lands on "fourteen", GROSS / 30 DAYS on "gross"; the last 20 fill green and 20 · ₹453 lands on "four
                   hundred", / DAY WORKED on "day": every figure lit in its own colour, each row with its own unit, never a sum
    line 95        "A hundred workers, three worlds of work, and one number never described them all.": a wave over the hundred on
                   "hundred", the three rows flash on "three", NO SUM · NO SINGLE FIGURE under the station on "never" (no sum,
                   no single figure is shown: not words of the line)
    from E(93) + 0.2  the closing rows under the station, left of 54 %, at 64-70 % of the height: F.END_ROWS (FOR EDUCATION
                   ONLY · NOT FINANCIAL OR CAREER ADVICE / EVERY FIGURE DATED AND SOURCED / TAX RULES CHANGE)
    the hold       to the end: a slow 1.2 % push-in about the station's centre; fade-out 0.6 s (scene.py)
CARE: no swell, no "the end" card, no person, no logo, nothing anthemic; every figure dated (AVERAGES · PLFS 2025 · JAN-DEC 2025).
The sound of the whole film lives at the end of this file (_sound).
"""
import json
import math
import pathlib

import kit
from kit import Txt

import items as IT
from items import ACC, CAS, FINK, SAL, SE, UNLIT_FILL, FigureGrid, Ring, Rule

LIGHT = (243, 239, 227)
LIGHT2 = (214, 210, 198)


def _bright(rgb, k=0.18):
    return tuple(int(c + (255 - c) * k) for c in rgb)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e92 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole station is reached here
    t_end = L(ctx.FINALE[0] + 1) - 0.4                                # the end screen starts (meta.json end_screen.start)
    meta = json.loads((pathlib.Path(__file__).resolve().parents[1] / "meta.json").read_text())
    assert abs(meta["end_screen"]["start"] - t_end) < 0.01, (meta["end_screen"]["start"], t_end)
    assert abs(meta["end_screen"]["end"] - film.duration) < 0.01
    assert ctx.disclaimer.t_out == ctx.t_final and ctx.t_final + 0.6 < t_end   # the frame-fixed line is gone before the end screen

    ctx.board.legend = ()          # the legend card sits over U6 (and far away it is a pale blur): out
    # ---------------------------------------------------------------- U6: slid in early and fast (as U1-U5), so it reads
    ctx.marks[6].t_in, ctx.marks[6].dur = e92 - 0.20, 0.40
    ctx.marks[6].tack.t_in = e92 + 0.42
    # ---------------------------------------------------------------- the turn onto U6 (as in every turn)
    ux, uy = ctx.ulabel(6)
    lift = 0.10 * 2160 / 0.62
    dxc, dyc = ctx.B_CX - ux, ctx.B_CY - uy
    n_ = math.hypot(dxc, dyc); dxc, dyc = dxc / n_, dyc / n_
    c0 = (ux + 160 * dxc, uy - 80 + 160 * dyc + lift)
    t_h0 = e92 + 0.45
    film.cam(t_h0, c0[0] - 60 * dxc, c0[1] - 60 * dyc, 0.62, 0.0)
    film.focus(t_h0, ux, uy - 80, 3600, 0.25)
    z0 = 0.63
    t_go = e92 + 1.30                                                 # the payoff is fully in by E + 0.50
    film.cam(t_go, c0[0], c0[1], z0, 0.0)
    film.focus(t_go, ux, uy - 80, 3600, 0.24)
    assert ctx.marks[6].t_in + 0.30 + 0.40 <= t_h0 + 0.06 and t_land - t_go > 1.2, (t_go, t_land)

    # ---------------------------------------------------------------- the lift-off: one zoom about a fixed point
    z1 = ctx.Z_END
    c1 = ctx.CAM_END
    q = ((c0[0] * z0 - c1[0] * z1) / (z0 - z1), (c0[1] * z0 - c1[1] * z1) / (z0 - z1))    # stays put on screen
    steps = 16
    for k in range(1, steps + 1):
        u = k / steps
        e = u * u * (3 - 2 * u)
        z = math.exp(math.log(z0) + (math.log(z1) - math.log(z0)) * e)
        cx_, cy_ = q[0] + (c0[0] - q[0]) * z0 / z, q[1] + (c0[1] - q[1]) * z0 / z
        t = t_go + (t_land - t_go) * u
        film.cam(t, cx_, cy_, z, 0.0)
        film.focus(t, ux + (ctx.B_CX - ux) * e, uy + (ctx.B_CY - uy) * e, 3600 + (80000 - 3600) * e, 0.24 - 0.22 * e)
    assert abs(cx_ - c1[0]) < 1 and abs(cy_ - c1[1]) < 1
    z2 = z1 * 1.012
    ex_, ey_ = ctx.END_AT
    l_, t_, r_, b_ = ctx.BOARD
    film.cam(film.duration, ctx.B_CX + (0.5 - ex_) * kit.FW / z2, ctx.B_CY + (0.5 - ey_) * 2160.0 / z2, z2, 0.0)
    film.focus(film.duration, ctx.B_CX, ctx.B_CY, 80000, 0.02)

    def sx(x, z=z2):                                                  # world -> screen fraction in the end framing
        return ex_ + (x - ctx.B_CX) * z / kit.FW

    def sy(y, z=z2):
        return ey_ + (y - ctx.B_CY) * z / 2160.0

    def wx(f, z=z2):                                                  # screen fraction -> world
        return ctx.B_CX + (f - ex_) * kit.FW / z

    def wy(f, z=z2):
        return ctx.B_CY + (f - ey_) * 2160.0 / z

    # every station's small type fades as the camera lifts off (far away it would be 1-3 px specks): the station keeps its
    # objects (figures, lanes, bars, boards, tickets, the photo), the J numerals; the U payoffs are type too. The stations'
    # veils lift, so all six platforms read evenly far away.
    t_fade = t_go + 0.25
    nfade = nwrap = nveil = 0
    for it in list(film.items):
        if (it is ctx.board or it is ctx.band or it is ctx.disclaimer or it.t_in > t_go
                or isinstance(it, (IT.NumeralLit, IT.Flash, IT.MorningLight))):
            continue
        if isinstance(it, IT.Veil):
            if it.t_out is None or it.t_out > t_go:
                it.t_out = t_go
                nveil += 1
        elif isinstance(it, (kit.Txt, kit.Num)):
            if it.t_out is None or it.t_out > t_fade:
                it.t_out = t_fade
                nfade += 1
        elif getattr(it, "type_out", None) is None and (it.t_out is None or it.t_out > t_fade):
            IT.type_fade(it, t_fade if it is not ctx.marks[6] else t_go + 0.7)
            nwrap += 1
    assert nfade >= 200 and nwrap >= 200 and nveil >= 6, (nfade, nwrap, nveil)

    res = doc.res()
    lw = 1.0 / (0.5 * z2)                                             # world px for 1 px at 1080p
    capw = lambda px, ratio: px / (ratio * 0.5 * z2)                  # noqa: E731  world size for a cap height in px
    tw = lambda s, size, font="condb", tr=0.03: kit.text_width(res, s, size, font, tr)   # noqa: E731
    t93t, t93m, t93u, t93f = W(93, "Twenty-two"), W(93, "month"), W(93, "true"), W(93, "four")
    t94f, t94g, t94h, t94d = W(94, "fourteen"), W(94, "gross"), W(94, "four hundred"), W(94, "day", nth=1)
    t95h, t95t, t95n = W(95, "hundred"), W(95, "three"), W(95, "never")
    t_lay = t_land + 0.15
    X_END = 0.534
    # ---------------------------------------------------------------- chapter I's hundred (10 x 10, as 1A) above the station
    PP = 11.6 * lw                                                    # 11.6 px a square at 1080p
    GX0, GY0 = wx(0.066), wy(0.071)
    order = ("sal", "se", "cas")
    rgb_of = dict(sal=SAL, se=SE, cas=CAS)
    t_fill = dict(sal=t93t - 0.05, se=t94f - 0.05, cas=t94h - 0.05)
    cells, i0 = [], 0
    for key in order:
        n = F.PER100[key]
        for j in range(n):
            cells.append(dict(rgb=rgb_of[key], lit_t=t_fill[key] + 0.45 * j / max(1, n - 1), dur=0.2))
        i0 += n
    assert len(cells) == 100
    grid = FigureGrid(GX0, GY0, PP, 10, 10, t_lay, cells, fig=0.92, pulse_t=t95h - 0.05, unlit_fill=UNLIT_FILL, squares=False,
                      sfx=False, wave=0.025)
    grid.z = 96
    film.add(grid)
    # the bracket beside the 24 (rows 1-3, as 1A) on "four"
    bx = GX0 + 10 * PP + 5 * lw
    for a_, b_ in (((bx, GY0 + 2 * lw), (bx, GY0 + 3 * PP - 2 * lw)), ((bx, GY0 + 2 * lw), (bx - 4 * lw, GY0 + 2 * lw)),
                   ((bx, GY0 + 3 * PP - 2 * lw), (bx - 4 * lw, GY0 + 3 * PP - 2 * lw))):
        rl = Rule(a_, b_, t93f - 0.05, dur=0.2, width=2.2 * lw, rgb=ACC)
        rl.z = 96
        film.add(rl)
    # ---------------------------------------------------------------- the rows: count · figure · unit (one row per world), dated
    s_head = capw(20.6, 0.696)                                        # Amiko Bold: 20.6 px caps
    s_row = capw(23.0, 0.644)                                         # Kanit: 23 px caps
    XN = wx(0.166)                                                    # counts right-aligned here
    XL = wx(0.178)                                                    # figures from here
    film.add(Txt(F.S7_HEAD, wx(0.142), wy(0.0955), s_head, t_lay, rgb=LIGHT2, font="condb", align="left", track=0.04, z=96))
    ybase = (0.1265, 0.1570, 0.1875)
    t_fig = dict(sal=t93t, se=t94f, cas=t94h)
    t_unit = dict(sal=t93m, se=t94g, cas=t94d)
    rows = {}
    for (key, n, fig, unit), yb in zip(F.S7_ROWS, ybase):
        rgb = _bright(rgb_of[key])
        y_ = wy(yb)
        film.add(ctx.Land(XN, y_, s_row, 1.0, t_fig[key], fmt=lambda v, s=str(n): s, align="right", rgb=rgb, font="fig",
                          spin_from=t_lay, z=96))
        film.add(ctx.Land(XL, y_, s_row, 1.0, t_fig[key], fmt=lambda v, s=fig: s, align="left", rgb=rgb, font="fig",
                          spin_from=t_lay, z=96))
        xu = XL + tw(fig, s_row, "fig", 0.0) + 0.5 * s_row
        film.add(IT.Inlay(unit, xu, y_, s_row, t_unit[key] - 0.25, lit_t=t_unit[key], rgb=LIGHT, font="head", worn=False,
                          align="left", track=0.03, z=96))
        rows[key] = (y_, xu + tw(unit, s_row, "head", 0.03))
        assert sx(rows[key][1]) < X_END and sx(rows[key][1], z1) < X_END, (key, sx(rows[key][1]))
    # line 95: the three rows flash on "three" (a short yellow underline each)
    for k, key in enumerate(order):
        y_, xr = rows[key]
        ul = Rule((wx(0.142), y_ + 6 * lw), (xr, y_ + 6 * lw), t95t + 0.08 * k, dur=0.3, width=2.0 * lw, rgb=ACC, t_out=t95t + 1.6 + 0.08 * k)
        ul.z = 96
        film.add(ul)
    # 1A itself (where the film began) ringed in the world on "true"; 1B's three open-question tickets punched (all answered)
    ax, ay = ctx.st(1, 0)
    rg = Ring(ax - 700, ay - 30, 1100, t93u - 0.05, width=3.2 * lw, rgb=ACC, ry=900, dur=0.5)
    rg.z = 96
    film.add(rg)
    for k, tk in enumerate(ctx.loops):
        tk.punch_t = t93u + 0.15 * k
        tk.sfx = False
    # ---------------------------------------------------------------- under the station: NO SUM on "never"; the closing rows
    s_c0 = capw(26.0, 0.696)
    s_c = capw(24.0, 0.696)
    x_l = wx(0.066)
    film.add(IT.Inlay(F.S7_NOSUM, x_l, wy(0.584), s_c, t95n - 0.25, lit_t=t95n, rgb=ACC, font="condb", worn=False, align="left",
                      track=0.04, z=96))
    t_close = E(ctx.FINALE[0]) + 0.2
    rows_c = F.END_ROWS[0].split(" · ") + list(F.END_ROWS[1:])          # the first row on two lines (it reads at 24-26 px)
    ys = (0.630, 0.661, 0.692, 0.723)
    for k, (row, y_) in enumerate(zip(rows_c, ys)):
        film.add(Txt(row, x_l, wy(y_), s_c0 if k == 0 else s_c, t_close + 0.12 * k, rgb=LIGHT if k < 2 else LIGHT2,
                     font="condb", align="left", track=0.04 if k == 0 else 0.03, z=96))
    for s_, sz_, tr_ in [(rows_c[0], s_c0, 0.04)] + [(r, s_c, 0.03) for r in rows_c[1:]] + [(F.S7_NOSUM, s_c, 0.04)]:
        x_r2 = x_l + kit.text_width(res, s_, sz_, "condb", tr_)
        assert sx(x_r2) < 0.54 and sx(x_r2, z1) < 0.54, (s_, sx(x_r2))
    caps = dict(grid_px=PP * 0.5 * z2, head=s_head * 0.696 * 0.5 * z2, row=s_row * 0.644 * 0.5 * z2,
                close=(s_c0 * 0.696 * 0.5 * z2, s_c * 0.696 * 0.5 * z2))
    assert caps["row"] > 20 and min(caps["close"]) > 20 and caps["head"] > 20, caps
    # the right 40 % stays the plain dark: the station, the hundred, the rows and the closing rows are left of 54 %
    assert sx(r_) < 0.56 and sx(r_, z1) < 0.56 and sx(l_) > 0.04
    assert sx(GX0 + 10 * PP) < X_END and sy(GY0, z1) > 0.05 and sy(GY0 + 10 * PP) < sy(-1150) - 0.01
    assert sy(GY0) > 0.05 and ys[-1] < 0.74
    ctx.t_close = t_close
    ctx.finale_times = dict(t_go=t_go, t_land=t_land, t_close=t_close, caps=caps)
    snd = globals().get("_sound")
    if snd:                                   # deferred: built only when the cue list is asked for (render.py --cues)
        _all = type(film).all_cues

        def all_cues(_f=film):
            if not getattr(_f, "_l042_sound", False):
                snd(_f, ctx, t_go, t_land)
                _f._l042_sound = True
            return _all(_f)
        film.all_cues = all_cues


# ---------------------------------------------------------------- the sound of the platforms at 7:40
# item class -> {its cue kind: (our kind, gain)}; a kind not listed is dropped (None = silent on purpose). make_sfx.py
# synthesises the kinds: a suburban platform at 7:40, restrained (no cash register, no siren, no announcement voice, no
# crowd chatter with words, no sting).
VOICE = {
    "IndicatorPlates": {"slide": ("tin", 0.08)}, "Flash": {"stamp": None}, "NumeralLit": {"pop": ("bell", 0.045)},
    "PaintBlock": {"slide": ("roller", 0.05)}, "PBar": {"tick": ("roller", 0.045)}, "SignBlock": {"slide": ("roller", 0.05)},
    "AvgDemo": {"slide": ("roller", 0.045), "pencil": ("brush", 0.04)},
    "FigureGrid": {"tick": ("dabs", 0.05), "pop": ("dabs", 0.04)}, "FigureLane": {"tick": ("dabs", 0.05)},
    "MiniGrid": {"tick": ("dabs", 0.05)}, "CellBar": {"tick": ("dabs", 0.045)}, "CellSquare": {"tick": ("dabs", 0.045)},
    "DayStrip": {"tick": ("tick", 0.05)}, "Dial": {"tick": ("tick", 0.05)}, "ClockFace": {"tick": ("tick", 0.05)},
    "DatePlate": {"tick": ("tap", 0.05)}, "PlatformMirror": {"pop": ("tap", 0.04)}, "Loupe": {"pop": ("tap", 0.04)},
    "HabitBoard": {"pop": ("tap", 0.045)}, "MiniBoard": {"slide": ("tin", 0.06)},
    "DaySheet": {"pop": ("paper", 0.05)}, "Ticket": {"pop": ("paper", 0.05), "stamp": ("clip", 0.08)},
    "Slip": {"pop": ("paper", 0.05)}, "SlipPale": {"pop": ("paper", 0.05)}, "MonthPage": {"slide": ("paper", 0.05)},
    "SlipStack": {"slide": ("paper", 0.05)}, "LetterOut": {"slide": ("paper", 0.05)}, "RackTicket": {"slide": ("card", 0.06)},
    "Stamp": {"stamp": ("thump", 0.06)},
    "RecCard": {"pencil": ("brush", 0.04)}, "Bracket": {"pencil": ("brush", 0.04)}, "VBracket": {"pencil": ("brush", 0.04)},
    "TileMarks": {"pencil": ("brush", 0.04)}, "StrikeMark": {"pencil": ("brush", 0.045)}, "Newspaper": {"pencil": ("brush", 0.05)},
    "TickLine": {"pencil": ("brush", 0.035)}, "ReturnForm": {"pencil": ("brush", 0.04)},
}
TEXTURES = ("platform", "air", "steps", "horn")
DURS = {"roller": 0.5, "dabs": 0.5}
HITS = ("tin", "bell", "clip", "card", "paper", "tap", "thump", "tick", "dabs")


def _sound(film, ctx, t_go, t_land):
    """The whole film's effects, restrained and of the platform: the items' own cues re-voiced by the item that makes them
    (make_sfx.py synthesises the kinds), plus, placed here: the platform at 7:40 under everything (an open-air bed, the faint
    hum of the overhead wires, now and then a train passing far off, the rails ticking, only in the pauses between words; 12 s
    segments, so the word guard can turn one down), a very soft air movement under the camera glides, footsteps on the
    footbridge's steel plate at each turn, the air of the lift-off and, once, a far train horn (in line 92's 3 s gap, as the
    camera lifts off over the whole station); the first line is the voice alone (the platform fades in as it ends). Restraint
    (L036-L041's rules): one of a kind per gap, hits nudged into the gaps between words, no small tick on a line's first word,
    the gender lines 58-61 sparser and softer; the voice always wins (make_sfx.py's guard turns down anything still under a
    word). Builds the final cue list (film.sfx) and turns the automatic cues off, so render.py --cues writes it."""
    L, E, W = ctx.L, ctx.E, ctx.W
    n_lines = ctx.FINALE[1]
    speech = [(L(i) - 0.12, E(i)) for i in range(1, n_lines + 1)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    calm = [(L(58) - 0.3, E(61) + 0.4)]

    def zone_gain(t):
        return 0.6 if any(a_ <= t <= b_ for a_, b_ in calm) else 1.0

    out = []
    ctx.unvoiced = {}
    for it in film.items:
        if not it.sfx:
            continue
        name = type(it).__name__
        table = VOICE.get(name, {})
        cues = [c for c in it.cues() if c[1] is not None and 0 <= c[1] <= film.duration and c[1] >= it.t_in - 0.05]
        for kind, t, gain, kw in cues:
            if t < E(1) - 0.2 or t > t_land:                          # the hook: the voice alone; the end screen: no hits
                continue
            if kind not in table:
                ctx.unvoiced[(name, kind)] = ctx.unvoiced.get((name, kind), 0) + 1
                continue
            v = table[kind]
            if v is None:
                continue
            c = {"type": v[0], "t": round(t, 3), "gain": round(v[1] * zone_gain(t), 4)}
            if v[0] in DURS:
                c["dur"] = round(min(1.5, max(0.3, float(kw.get("dur", DURS[v[0]])))), 3) if "dur" in kw else DURS[v[0]]
            out.append(c)
    # the camera glides between stations: a very soft air movement (not in the turns: they have their steps; not the lift-off)
    turns = [(E(ctx.LINES[ch][1]), L(ctx.LINES[ch + 1][0])) for ch in range(1, 6)]
    whoosh = [c for c in type(film).all_cues(film) if c["type"] == "whoosh"] if film.auto_whoosh else []
    for c in whoosh:
        t = c["t"]
        if t_go - 0.3 < t < t_land + 0.5 or t < E(1) or any(a_ - 0.2 < t < b_ for a_, b_ in turns):
            continue
        out.append({"type": "air", "t": round(t, 3), "gain": round(0.035 * zone_gain(t), 4), "dur": 0.9})
    # restrained: never two of a kind within its gap, never two hits within 0.12 s; the calm span sparser still
    out.sort(key=lambda c: (c["t"], 0 if c["type"] in HITS else 1))
    kept, last, last_any = [], {}, -9.0
    for c in out:
        k = c["type"]
        gap = 0.6 if k in ("tin", "bell", "clip", "card", "paper", "thump", "brush") else \
            0.5 if k in ("roller", "dabs", "tap", "tick") else 0.25
        if k in last and c["t"] - last[k] < gap:
            continue
        if k not in TEXTURES:
            min_any = 1.5 if zone_gain(c["t"]) < 1 else 0.12
            if c["t"] - last_any < min_any:
                continue
        last[k] = c["t"]
        if k not in TEXTURES:
            last_any = c["t"]
        kept.append(c)
    out = kept
    # the turns: footsteps on the footbridge's steel plate (the camera crosses it); the lift-off: air and, once, a far horn
    for a_, b_ in turns:
        out.append({"type": "steps", "t": round(a_ + 1.15, 3), "gain": 0.05, "dur": round(b_ - 0.5 - (a_ + 1.15), 3)})
    out.append({"type": "steps", "t": round(E(ctx.LINES[6][1]) - 0.05, 3), "gain": 0.04, "dur": 0.5})   # 6F -> U6
    out.append({"type": "air", "t": round(t_go - 0.05, 3), "gain": 0.05, "dur": round(t_land - t_go + 0.3, 3)})
    out.append({"type": "horn", "t": round(t_go - 0.25, 3), "gain": 0.9, "dur": 1.5})
    # the platform at 7:40 (12 s segments every 10 s) from the end of line 1 (the hook: the voice alone) to the end
    seg, pitch = 12.0, 10.0
    t0 = E(1) - 1.0
    while t0 < film.duration - 1.0:
        d = min(seg, film.duration - t0)
        out.append({"type": "platform", "t": round(t0, 3), "gain": 0.022, "dur": round(d, 3)})
        t0 += pitch
    # no small tick on a line's first word (it can turn a consonant into another)
    starts = [L(i) for i in range(1, n_lines + 1)]
    out = [c for c in out if not (c["type"] in ("paper", "brush", "tap", "tick", "bell", "card", "dabs", "tin", "thump", "clip")
                                  and any(s0_ - 0.06 < c["t"] < s0_ + 0.42 for s0_ in starts))]
    # a run of dabs / a roller never runs into a line's first word: moved to end before it, or left out
    for c in out:
        if c["type"] in ("dabs", "roller"):
            d = c.get("dur", 0.5) + 0.25
            for s0_ in starts:
                if c["t"] < s0_ + 0.42 and c["t"] + d > s0_ - 0.06:
                    c["t"] = round(s0_ - 0.06 - d, 3) if s0_ - 0.06 - d > c["t"] - 0.6 else c["t"]
                    if c["t"] + d > s0_ - 0.06:
                        c["gain"] = 0.0
    out = [c for c in out if c["gain"] > 0]
    # the hit sounds are nudged into the nearest gap between words (at most 0.1 s earlier or 0.45 s later)
    wl = json.loads((pathlib.Path(__file__).resolve().parents[1] / "audio" / "words.json").read_text())["lines"]
    spans = sorted((a_, max(b_, a_ + 0.08)) for ws in wl.values() for a_, b_ in ws)

    def free(t0_, d):
        return not any(a_ < t0_ + d and t0_ < b_ for a_, b_ in spans if a_ < t0_ + d + 1 and b_ > t0_ - 1)
    soft = {"brush": 0.3, "roller": 0.3, "dabs": 0.25, "tap": 0.12, "tick": 0.06}
    for c in out:
        d = {"tin": 0.35, "bell": 0.3, "clip": 0.15, "card": 0.25, "paper": 0.15, "thump": 0.15}.get(c["type"], soft.get(c["type"]))
        if d is None or free(c["t"], d):
            continue
        for dt in [k * 0.02 for k in range(1, 23)] + [-k * 0.02 for k in range(1, 6)]:
            if free(c["t"] + dt, d):
                c["t"] = round(c["t"] + dt, 3)
                break
        else:                                       # a soft touch that finds no gap: a brush stroke is left out; rollers,
            if c["type"] in ("brush",):              # dabs and taps stay, very low
                c["gain"] = 0.0
            elif c["type"] in soft:
                c["gain"] = round(c["gain"] * 0.4, 4)
    out = [c for c in out if c["gain"] > 0]
    # soft touches never sit under a word at full gain (hits keep theirs; make_sfx.py guards the rest)
    for c in out:
        if c["type"] in ("air", "brush", "tap", "tick", "roller", "dabs", "paper", "card") and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.6, 4)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
