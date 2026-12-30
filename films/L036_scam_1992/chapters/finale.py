"""Finale  (the turn onto U6 after line 107, the lift-off, lines 108-109, then the end-screen hold to the last frame, 7:57.6).

Chapter 6 ends on station 6F at E(107) - 0.15 with its blue arrow pointing left along the roof. From there (LAYOUT's finale;
L033-L035's method):
    the turn       the camera follows the roof left to U6 (x -5,400, the end of row 6), where the payoff is painted at
                   ctx.t_final = E(107) + 0.1 (F.PAYOFF_OVERRIDE[6]: STOP VI · WHAT CHANGED / RF BAN · SGL · PAY AFTER THE
                   FORM · JUN 1992 / RISK REDUCED, NOT REMOVED), held E + 0.55 .. E + 1.10 (zoom 0.62-0.63); THE STREAM runs
                   on from 6F's dock to the far end of roof 6's gutter (every gutter now carries water)
    the lift-off   from E + 1.10 to L(108) - 0.45 (inside line 107's 3.6 s gap): ONE zoom about a fixed point (log zoom,
                   smoothstep) out to the WHOLE ROOFSCAPE at ctx.Z_END, its centre at ctx.END_AT (30 % across, 39 % down: it
                   spans 6-54 % across); every station's small type fades as it begins (far away it would be specks; the U
                   payoffs too; the J numerals stay; U6's payoff stays to t_go + 0.7 so it reads whole); the stations' veils
                   lift, so the six roofs read evenly; I .. VI are painted small beside the six roofs (in the dark left of
                   the world): two markets, the paper, the boom, the break, the findings, the fix
    the end screen from L(108) - 0.4 (meta.json end_screen.start) NOTHING enters the right 40 % of the frame (the plain dark
                   lanes beyond the roofs): YouTube puts its end-screen elements there
    line 108       "956, to 4,467, and down again.": 1A's tube, where the film began, lights water-blue again: the glow
                   starts at Jan 1991 on "fifty-six", runs up to the Apr 1992 peak on "sixty-seven" and down to Mar 1993 on
                   "down" (as far as 1A's water ran); above the world, small: 956 and 4,467 (the committee's closes, thin
                   leaders to the tube) and CLOSES · 25 JAN 1991 · 22 APR 1992
    line 109       "And under the line, paper that promised securities nobody held.": a bright pulse runs along THE STREAM
                   in every gutter and down every downpipe from "under" to "held"; 2B's receipts (more than half of them
                   with nothing behind them) glint once on "nobody"
    from L(108) + 0.1  the closing rows under the world, left of 54 %, at 68 % / 71.5 % of the height: FOR EDUCATION ONLY ·
                   NOT FINANCIAL ADVICE (28 px caps) and ALL ₹ FIGURES NOMINAL (22 px caps): not words of line 109
    the hold       to the end: a slow 1.2 % push-in about the world's centre; fade-out 0.6 s (scene.py)
CARE: no swell, no "the end" card, no person: the finale restates the line (the closes, the fall) and the paper under it.
The sound of the whole film lives at the end of this file (_sound).
"""
import json
import math
import pathlib

import kit
from kit import Txt

import items as IT
from items import ACCENT_LT, CMUTE, CREAM, GUT_Y, NROW, PAR_W, RY, X_END_L, X_END_R, Halo, PathGlint, Rule, TubeGlow

LIGHT = (240, 236, 224)
LIGHT2 = (206, 200, 188)


def _stream_len(ctx):
    """THE STREAM's path length (scene.stream_path, recomputed here: the finale runs before scene.py builds the stream)"""
    pts = []
    for ch in range(1, NROW + 1):
        gy = ctx.row_y(ch) + GUT_Y
        xa = X_END_L + PAR_W + 260 if ch % 2 == 1 else X_END_R - PAR_W - 260
        xb = ctx.pipe_x(ch) if ch < NROW else (X_END_R - PAR_W - 260 if ch % 2 == 1 else X_END_L + PAR_W + 260)
        if ch == 1:
            pts.append((xa, gy))
        pts.append((xb, gy))
        if ch < NROW:
            pts.append((xb, ctx.row_y(ch + 1) + GUT_Y))
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])), pts[-1]


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e107 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole roofscape is reached here
    t_end = L(ctx.FINALE[0]) - 0.4                                    # the end screen starts (meta.json end_screen.start)
    meta = json.loads((pathlib.Path(__file__).resolve().parents[1] / "meta.json").read_text())
    assert abs(meta["end_screen"]["start"] - t_end) < 0.01, (meta["end_screen"]["start"], t_end)
    assert ctx.marks[6].t_in == ctx.t_final

    # ---------------------------------------------------------------- the turn onto U6 (as in every turn)
    ux, uy = ctx.ulabel(6)
    lift = 0.10 * 2160 / 0.62
    dxc, dyc = ctx.B_CX - ux, ctx.B_CY - uy
    n_ = math.hypot(dxc, dyc); dxc, dyc = dxc / n_, dyc / n_
    c0 = (ux + 160 * dxc, uy + 160 * dyc + lift)
    t_h0 = e107 + 0.55
    film.cam(t_h0, c0[0] - 60 * dxc, c0[1] - 60 * dyc, 0.62, 0.0)
    film.focus(t_h0, ux, uy, 3600, 0.25)
    z0 = 0.63
    t_go = e107 + 1.10
    film.cam(t_go, c0[0], c0[1], z0, 0.0)
    film.focus(t_go, ux, uy, 3600, 0.24)
    assert ctx.t_final < t_h0 and t_land - t_go > 1.5, (t_go, t_land)
    # the stream: on from 6F's dock to the far end of roof 6's gutter (the last stretch of the path)
    s_tot, (xe, ye) = _stream_len(ctx)
    d6x, d6y = ctx.dock(6, 5)
    assert abs(d6y - ye) < 1e-6
    s_6f = s_tot - abs(d6x - xe)
    ctx.extra_keys += [(e107 + 0.2, s_6f), (e107 + 1.4, s_tot)]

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

    # every station's small type fades as the camera lifts off (far away it would be 1-3 px specks): the roofscape keeps the
    # stations' drawings (tubes, stubs, cisterns, channels, buckets, boxes, pages' grey rows, cards, valves), the J numerals;
    # the U payoffs are type too. The stations' veils lift, so all six roofs read evenly far away.
    t_fade = t_go + 0.25
    nfade = nwrap = nveil = 0
    for it in list(film.items):
        if it is ctx.board or it is ctx.band or it.t_in > t_go or isinstance(it, (IT.NumeralLit, IT.Flash, IT.Stream)):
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
    assert nfade >= 250 and nwrap >= 250 and nveil >= 6, (nfade, nwrap, nveil)

    def find(cls, ch, k=None, pick=None):
        out = []
        for it in film.items:
            if type(it).__name__ != cls:
                continue
            y = getattr(it, "y", None)
            if y is None and hasattr(it, "r") and isinstance(it.r, tuple):
                y = (it.r[1] + it.r[3]) / 2
            x = getattr(it, "x", None)
            if x is None and hasattr(it, "x0"):
                x = (it.x0 + it.x1) / 2
            if x is None and hasattr(it, "r") and isinstance(it.r, tuple):
                x = (it.r[0] + it.r[2]) / 2
            if y is None or abs(y - ctx.row_y(ch)) > 1100:
                continue
            if k is not None and abs(x - ctx.st(ch, k)[0]) > 2700:
                continue
            out.append(it)
        if pick is not None:
            out = [o for o in out if pick(o)]
        assert len(out) == 1, (cls, ch, k, len(out))
        return out[0]

    res = doc.res()
    cap_cond = lambda px: px / (0.64 * 0.5 * z2)                     # noqa: E731  world size for a cap height in px
    cap_sten = lambda px: px / (0.72 * 0.5 * z2)                     # noqa: E731

    # ---------------------------------------------------------------- I .. VI beside the six roofs (left of the world)
    xn = (l_ + X_END_L) / 2
    for ch in range(1, NROW + 1):
        film.add(Txt(F.END_NUMERALS[ch - 1], xn, ctx.row_y(ch) + cap_sten(22.0) * 0.36, cap_sten(22.0), t_land - 0.5,
                     rgb=CREAM, font="sten", align="center", track=0.0, z=96))
    assert sx(xn) > 0.05 and sx(xn) < sx(X_END_L)

    # ---------------------------------------------------------------- line 108: 1A's tube lights again; the closes above
    t956, t4467, t_down = W(108, "fifty-six"), W(108, "sixty-seven"), W(108, "down")
    tube = find("SensexTube", 1, 0)
    film.add(TubeGlow(tube, [(t956 - 0.25, 0.4), (W(108, "to") - 0.05, 0.4), (t4467 + 0.25, F.TUBE_PEAK_I),
                             (t_down - 0.05, F.TUBE_PEAK_I), (t_down + 0.8, F.TUBE_MAR93_I)],
                      t_down=E(109) + 0.6, width=460.0, rest=0.4))
    pa = tube.xy(0.8, 956.11)                                         # the committee's closes, as 1A tagged them
    pb = tube.xy(15.7, 4467.32)
    y_f = wy(0.112)
    s_fig = cap_cond(26.0)
    xa_r = wx(0.128)
    xb_l = wx(0.188)
    film.add(Txt(F.END_FIGS[0], xa_r, y_f, s_fig, t956 - 0.05, rgb=ACCENT_LT, font="fig", align="right", track=0.0, z=96))
    film.add(Txt(F.END_FIGS[1], xb_l, y_f, s_fig, t4467 - 0.05, rgb=ACCENT_LT, font="fig", align="left", track=0.0, z=96))
    wb_ = kit.text_width(res, F.END_FIGS[1], s_fig, "fig", 0.0)
    film.add(Txt(F.END_FIG_SUB, xb_l + wb_ + cap_cond(14.0), y_f, cap_cond(21.0), t4467 + 0.1, rgb=LIGHT2, align="left",
                 track=0.05, z=96))
    lw = 1.6 / (0.5 * z2)
    film.add(Rule((xa_r + cap_cond(6.0), y_f + cap_cond(4.0)), pa, t956 + 0.05, dur=0.3, width=lw, rgb=ACCENT_LT, z=95))
    film.add(Rule((xb_l + wb_ * 0.3, y_f + cap_cond(5.0)), pb, t4467 + 0.05, dur=0.3, width=lw, rgb=ACCENT_LT, z=95))
    w_sub = kit.text_width(res, F.END_FIG_SUB, cap_cond(21.0), "cond", 0.05)
    assert sx(xb_l + wb_ + cap_cond(14.0) + w_sub) < 0.54 and sx(xa_r - kit.text_width(res, "956", s_fig, "fig", 0.0)) > 0.06
    assert 0.07 < sy(y_f - s_fig * 0.64) and sy(y_f) < sy(t_) - 0.01

    # ---------------------------------------------------------------- line 109: the stream in every gutter; 2B's receipts glint
    t_under, t_held, t_nobody = W(109, "under"), W(109, "held"), W(109, "nobody")
    ctx.finale_glint = (t_under - 0.1, t_held + 0.2)                  # PathGlint is added once the stream exists (below)
    rows = find("SlipRow", 2, 1)
    cs = rows.cells()
    hx0, hx1 = min(r.left() for r in cs), max(r.right() for r in cs)
    hy0, hy1 = min(r.top() for r in cs), max(r.bottom() for r in cs)
    film.add(Halo((hx0 + hx1) / 2, (hy0 + hy1) / 2, hx1 - hx0 + 200, hy1 - hy0 + 200, t_nobody - 0.1, t_nobody + 0.9,
                  width=700.0, dur=0.35, strength=1.0))

    # ---------------------------------------------------------------- from the landing: the closing rows under the world
    t_close = L(ctx.FINALE[0]) + 0.1
    x_l = wx(0.062)
    s1, s2 = cap_cond(28.0), cap_cond(22.0)
    y1, y2 = wy(0.682), wy(0.716)
    film.add(Txt(F.END_ROWS[0], x_l, y1, s1, t_close, rgb=LIGHT, align="left", track=0.05, z=96))
    film.add(Txt(F.END_ROWS[1], x_l, y2, s2, t_close + 0.2, rgb=LIGHT2, align="left", track=0.05, z=96))
    for s_, sz_ in zip(F.END_ROWS, (s1, s2)):
        x_r2 = x_l + kit.text_width(res, s_, sz_, "cond", 0.05)
        assert sx(x_r2) < 0.54 and sx(x_r2, z1) < 0.54, (s_, sx(x_r2))
    # the right 40 % stays the plain dark: the world, the glows and the rows are left of 56 %
    assert sx(r_) < 0.56 and sx(r_, z1) < 0.56 and sx(l_) > 0.04
    assert sy(b_, z1) < 0.66 and 0.716 < 0.74
    ctx.t_close = t_close
    ctx.finale_times = dict(t_go=t_go, t_land=t_land, t956=t956, t4467=t4467, t_down=t_down, t_under=t_under,
                            t_nobody=t_nobody, t_held=t_held, t_close=t_close)
    film.add(PathGlint(ctx, ctx.finale_glint[0], ctx.finale_glint[1], width=380.0))   # resolves ctx.stream when drawn
    snd = globals().get("_sound")
    if snd:                                   # deferred: the stream (scene.py builds it after this file) must exist
        _all = type(film).all_cues

        def all_cues(_f=film):
            if not getattr(_f, "_l036_sound", False):
                snd(_f, ctx, t_go, t_land)
                _f._l036_sound = True
            return _all(_f)
        film.all_cues = all_cues


# ---------------------------------------------------------------- the sound of the rooftops
# item class -> {its cue kind: (our kind, gain)}; a kind not listed is dropped (None = silent on purpose). make_sfx.py
# synthesises the kinds: the rooftop / water world, restrained.
VOICE = {
    "PayoffPlate": {"stamp": ("stamp", 0.14)}, "Flash": {"stamp": None},           # a U plate's payoff: a rubber stamp
    "NumeralLit": {"pop": ("brush", 0.08)}, "Tag": {"pop": ("tag", 0.05)}, "Ping": {"pop": None},
    "Stub": {"pop": ("tap", 0.06), "slide": ("capoff", 0.12)}, "Joint": {"pop": ("tap", 0.06)},
    "Cistern": {"slide": ("pour", 0.10)}, "Channel": {"slide": ("trickle", 0.09)}, "FlowChannel": {"slide": ("trickle", 0.09)},
    "PipeRun": {"slide": ("trickle", 0.08), "pencil": ("tap", 0.05)},
    "Buckets": {"tick": ("pour", 0.10), "slide": ("clunk", 0.08)}, "BucketField": {"tick": ("pour", 0.07)},
    "SquareTank": {"tick": ("pour", 0.07)}, "SlotBuckets": {"tick": ("pour", 0.08)},
    "StrongBox": {"slide": ("clunk", 0.11)}, "LiftBox": {"slide": ("clunk", 0.10)}, "EmptyBox": {"slide": ("clunk", 0.10)},
    "DayStrip": {"tick": ("tick", 0.06)}, "RecPage": {"pencil": ("pen", 0.08)}, "Bracket": {"pencil": ("brush", 0.06)},
    "Rule": {"pencil": ("pen", 0.06)}, "Cheque": {"slide": ("paper", 0.08), "drop": ("paper", 0.07)},
    "ReceiptForm": {"drop": ("paper", 0.09)}, "SlipRow": {"pencil": ("paper", 0.07)}, "ArmyLoop": {"tick": ("tick", 0.05)},
    "Grid100": {"tick": ("tick", 0.06)}, "SliceTank": {"slide": ("trickle", 0.08)}, "SlipTrain": {"slide": ("paper", 0.07)},
    "ChairsRing": {"tick": ("tick", 0.06)}, "PaperSlot": {"drop": ("paper", 0.08)}, "HandLedger": {"pencil": ("pen", 0.09)},
    "HatchBay": {"pencil": ("brush", 0.08)}, "TicketSlip": {"drop": ("paper", 0.07)}, "FileGrid": {"tick": ("tick", 0.05)},
    "FlipCalendar": {"slide": ("paper", 0.08)}, "ValveWheel": {"slide": ("valve", 0.10)}, "CourtCard": {},
    "TurnValve": {"valvefit": ("clunk", 0.09), "valve": ("valve", 0.11)},
    "CoupledValve": {"valve": ("valve", 0.12), "slide": ("trickle", 0.08)}, "Terminal": {"relay": ("relay", 0.07)},
    "SlideSlip": {"paper": ("paper", 0.08)}, "DematTank": {"drip": ("drip", 0.07)}, "EndCap": {"capon": ("capon", 0.11)},
    "LiftSlip": {"paper": ("paper", 0.08)}, "NarrowFlow": {"slide": ("trickle", 0.08)},
}
TEXTURES = ("room", "air", "trickle", "gurgle", "crow")
DURS = {"trickle": 1.1, "pour": 0.9, "tick": 0.8, "valve": 0.7}
HITS = ("stamp", "clunk", "capon", "capoff", "relay", "drip", "tap")


def _sound(film, ctx, t_go, t_land):
    """The whole film's effects, restrained and of the rooftop world: the items' own cues re-voiced by the item that makes
    them (make_sfx.py synthesises the kinds; a page sounds a pen at its FIRST highlight only), plus, placed here: a quiet
    city-roof room tone at dusk under everything (very far traffic; 12 s segments, so the word guard can turn one down), a
    far crow twice (in the turns after I and III), the stream gurgling down the downpipe at every turn and running on to
    the end of roof 6 in the finale, a soft air movement under the camera glides and under the lift-off; the first line is
    the voice alone (the room fades in as it ends). CARE: nothing
    dramatic, no sting; under lines 66-71 (the fall, "investors did nothing wrong") the cues are sparse and soft (gains x 0.6,
    at most one hit every 1.5 s); under lines 84-86 (the courts: from the whip into 5E to the whip out of it) NO effect at
    all, only the room tone, lower; the voice always wins (make_sfx.py's guard turns down anything still under a word).
    Builds the final cue list (film.sfx) and turns the automatic cues off, so render.py --cues writes it."""
    L, E, W = ctx.L, ctx.E, ctx.W
    n_lines = ctx.FINALE[1]
    speech = [(L(i) - 0.12, E(i)) for i in range(1, n_lines + 1)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    calm = [(L(66) - 0.3, E(71) + 0.4)]
    hush = (L(84) - 0.9, E(86) + 0.95)                                # the whips into and out of 5E included

    def zone_gain(t):
        return 0.6 if any(a_ <= t <= b_ for a_, b_ in calm) else 1.0

    def in_hush(t, d=0.0):
        return hush[0] - d <= t <= hush[1]

    out = []
    ctx.unvoiced = {}
    seen_pages = set()
    for it in film.items:
        if not it.sfx:
            continue
        name = type(it).__name__
        table = VOICE.get(name, {})
        cues = [c for c in it.cues() if c[1] is not None and 0 <= c[1] <= film.duration and c[1] >= it.t_in - 0.05]
        for kind, t, gain, kw in cues:
            if kind not in table:
                ctx.unvoiced[(name, kind)] = ctx.unvoiced.get((name, kind), 0) + 1
                continue
            v = table[kind]
            if v is None:
                continue
            if name == "RecPage":                                     # a page: one pen stroke at its first highlight
                if id(it) in seen_pages:
                    continue
                seen_pages.add(id(it))
            c = {"type": v[0], "t": round(t, 3), "gain": round(v[1] * zone_gain(t), 4)}
            if "dur" in kw:
                c["dur"] = round(min(2.5, max(0.3, float(kw["dur"]))), 3)
            elif v[0] in DURS:
                c["dur"] = DURS[v[0]]
            out.append(c)
    # the camera glides: a very soft air movement (never in the lift-off: it has its own)
    whoosh = [c for c in type(film).all_cues(film) if c["type"] == "whoosh"] if film.auto_whoosh else []
    for c in whoosh:
        t = c["t"]
        if t_go - 0.3 < t < t_land + 0.5:
            continue
        out.append({"type": "air", "t": round(t, 3), "gain": round(0.045 * zone_gain(t), 4), "dur": 0.9})
    # the turns: the stream gurgles down the downpipe while the camera follows it; a far crow after I and III
    for ch in range(1, 6):
        a_, b_ = E(ctx.LINES[ch][1]), L(ctx.LINES[ch + 1][0])
        out.append({"type": "gurgle", "t": round(a_ + 1.0, 3), "gain": 0.06, "dur": round(b_ - a_ - 1.3, 3)})
    out.append({"type": "crow", "t": round(E(27) + 1.5, 3), "gain": 0.020})
    out.append({"type": "crow", "t": round(E(55) + 1.4, 3), "gain": 0.016})
    # restrained: never two of a kind within its gap, never two hits within 0.12 s; the calm span sparser still
    out.sort(key=lambda c: (c["t"], 0 if c["type"] in HITS else 1))
    kept, last, last_any = [], {}, -9.0
    for c in out:
        k = c["type"]
        gap = 0.6 if k in ("tag", "tap", "brush", "clunk") else 0.45 if k in ("pen", "paper", "pour", "trickle") else 0.25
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
    # the finale: the stream runs on to the end of roof 6 during the turn; the lift-off's air
    e107 = E(ctx.LINES[6][1])
    out.append({"type": "trickle", "t": round(e107 + 0.25, 3), "gain": 0.06, "dur": 1.3})
    out.append({"type": "air", "t": round(t_go - 0.05, 3), "gain": 0.07, "dur": round(t_land - t_go + 0.2, 3)})
    # the room bed: a quiet city roof at dusk (12 s segments every 10 s); lower over the courts
    seg, pitch = 12.0, 10.0
    t0 = E(1) - 1.0                                                   # the first line: the voice alone (the bed fades in after)
    while t0 < film.duration - 1.0:
        d = min(seg, film.duration - t0)
        g = 0.022 * (0.6 if (t0 < hush[1] and t0 + d > hush[0]) else 1.0)
        out.append({"type": "room", "t": round(t0, 3), "gain": round(g, 4), "dur": round(d, 3)})
        t0 += pitch
    # the courts (84-86): nothing but the room
    out = [c for c in out if c["type"] == "room" or not (hush[0] - c.get("dur", 0.5) < c["t"] <= hush[1])]
    # no small tick on a line's first word (it can turn a consonant into another)
    starts = [L(i) for i in range(1, n_lines + 1)]
    out = [c for c in out if not (c["type"] in ("tag", "tap", "brush", "pen", "tick", "drip")
                                  and any(s0_ - 0.06 < c["t"] < s0_ + 0.42 for s0_ in starts))]
    # the hit sounds are nudged into the nearest gap between words (at most 0.1 s earlier or 0.45 s later)
    wl = json.loads((pathlib.Path(__file__).resolve().parents[1] / "audio" / "words.json").read_text())["lines"]
    spans = sorted((a_, max(b_, a_ + 0.08)) for ws in wl.values() for a_, b_ in ws)

    def free(t0_, d):
        return not any(a_ < t0_ + d and t0_ < b_ for a_, b_ in spans if a_ < t0_ + d + 1 and b_ > t0_ - 1)
    for c in out:
        d = {"stamp": 0.2, "clunk": 0.2, "capon": 0.3, "capoff": 0.3, "relay": 0.2, "drip": 0.15, "tap": 0.1}.get(c["type"])
        if d is None or free(c["t"], d):
            continue
        for dt in [k * 0.02 for k in range(1, 23)] + [-k * 0.02 for k in range(1, 6)]:
            if free(c["t"] + dt, d):
                c["t"] = round(c["t"] + dt, 3)
                break
    # soft touches never sit under a word at full gain (hits keep theirs; make_sfx.py guards the rest)
    for c in out:
        if c["type"] in ("air", "pen", "paper", "tag", "brush", "tick", "trickle", "pour", "valve") and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.6, 4)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
