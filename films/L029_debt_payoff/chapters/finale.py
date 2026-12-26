"""Finale  (the turn onto U6 after line 96, the lift-off, lines 97-98, then the end-screen hold to the last frame at 8:09.0).

Chapter 6 ends on panel 6F (YOUR PLAN, the four valves) at E(96) - 0.15 with its arrow pointing left along the main pipe.
From there (LAYOUT's method):
    the turn      the camera follows the pipe left to U6, whose payoff is revealed at ctx.t_final = E(96) + 0.1 (the brass
                  cover plate drops away: VI · THE MINIMUM TRAP, AND YOUR PLAN / MINIMUMS ONLY: 259 MONTHS / ONE FIXED
                  NUMBER: 30 MONTHS), held E + 0.55 .. E + 1.10 (zoom 0.62-0.63, leaning toward the wall's centre)
    the lift-off  from E + 1.10 to L(97) - 0.45: ONE zoom about a fixed point (log zoom, smoothstep) up to the WHOLE CONTROL
                  WALL at ctx.Z_END, its centre at ctx.END_AT (30.5 % across, 37 % down; it spans about 6.5-54.5 % across);
                  every panel's small type fades as it begins (from far away it would be specks): the wall keeps its
                  tanks, pipes, photos, gauges, valves, the signs and the vermilion main pipe
    the end screen from L(97) - 0.4 (meta.json end_screen.start) NOTHING enters the right 40 % of the frame (plain plaster)
    line 97       "Same $25,000. Avalanche or snowball: about 30 months. Minimums only: more than 21 years.": on "thirty"
                  panel 1A (the hook: $25,000, 30 MONTHS vs 21+ YEARS) glows; on "twenty-one" its 259-month pipe glows
    line 98       "The method matters less than the plan. And the plan only works if you start.": on "plan" a run of bright
                  vermilion travels the whole main pipe, end to end, and leaves it lit; on "start" the U6 sign glows (1A
                  pulses)
    from the landing  (L(97) + 0.1) a closing line under the wall, about 28 px caps at 1080p, left of 56 %, at 64.5 % and
                  70 % of the height: FOR EDUCATION ONLY · NOT FINANCIAL ADVICE / WE DON'T RECOMMEND ANY LENDER, CARD OR
                  COMPANY (not words of line 98)
    the hold      to the end: a slow push-in about the wall's centre (its right edge stays left of 56 %); fade-out 0.6 s
Sound for the whole film lives at the end of this file (_sound): the items' own cues re-voiced for the pump room
(make_sfx.py synthesises them: a brass cover plate's clank, a valve wheel's squeak and clunk, water plinks, water in the
pipes, an odometer's ticks, a pen on chart paper, a timer's ticking and ding, a pour, a small bell).
"""
import json
import math
import pathlib

import kit
from kit import Txt

import items as IT
from items import LABEL_H, LABEL_W, ZONE_H, ZONE_W, Glow, RouteRun

LIGHT = (232, 226, 210)
LIGHT2 = (182, 186, 180)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e96 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole wall is reached here
    t_end = L(ctx.FINALE[0]) - 0.4                                    # the end screen starts (meta.json end_screen.start)
    meta = json.loads((pathlib.Path(__file__).resolve().parents[1] / "meta.json").read_text())
    assert abs(meta["end_screen"]["start"] - t_end) < 0.01, (meta["end_screen"]["start"], t_end)
    assert ctx.marks[6].t_in == ctx.t_final

    # ---------------------------------------------------------------- the turn onto U6 (as in every turn)
    ux, uy = ctx.ulabel(6)
    lift = 0.08 * 2160 / 0.62                                         # the sign about 42 % down (as scene.py's turns)
    dxc, dyc = ctx.B_CX - ux, ctx.B_CY - uy                           # lean a little toward the wall's centre (where we go)
    n_ = math.hypot(dxc, dyc); dxc, dyc = dxc / n_, dyc / n_
    c0 = (ux + 180 * dxc, uy + 180 * dyc + lift)
    t_h0 = e96 + 0.55
    film.cam(t_h0, c0[0] - 60 * dxc, c0[1] - 60 * dyc, 0.62, 0.0)
    film.focus(t_h0, ux, uy, 3600, 0.28)
    z0 = 0.63
    t_go = e96 + 1.10
    film.cam(t_go, c0[0], c0[1], z0, 0.0)
    film.focus(t_go, ux, uy, 3600, 0.26)
    assert ctx.t_final < t_h0 and t_land - t_go > 1.5, (t_go, t_land)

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
        film.focus(t, ux + (ctx.B_CX - ux) * e, uy + (ctx.B_CY - uy) * e, 3600 + (60000 - 3600) * e, 0.26 - 0.24 * e)
    assert abs(cx_ - c1[0]) < 1 and abs(cy_ - c1[1]) < 1
    # the hold: a slow push-in about the wall's centre (END_AT stays put; the wall's right edge stays left of 56 %)
    z2 = z1 * 1.012
    ex_, ey_ = ctx.END_AT
    l_, t_, r_, b_ = ctx.BOARD
    assert ex_ + (r_ - ctx.B_CX) * z2 / kit.FW < 0.56
    film.cam(film.duration, ctx.B_CX + (0.5 - ex_) * kit.FW / z2, ctx.B_CY + (0.5 - ey_) * 2160.0 / z2, z2, 0.0)
    film.focus(film.duration, ctx.B_CX, ctx.B_CY, 60000, 0.02)

    # every panel's small type fades as the camera lifts off (from far away it would be 1-3 px specks, never meant to be
    # read): the wall keeps its tanks, pipes, photos, dials, valves, the signs (the U payoffs stay: their LabelMarks also
    # hold the cover plates away) and the vermilion main pipe
    t_fade = t_go + 0.25
    nfade = 0
    for it in film.items:
        if it is ctx.board or it.t_in > t_go:
            continue
        if isinstance(it, (kit.Txt, kit.Num, kit.Tag, IT.Plate, IT.EngravedPlate, IT.Badge)):
            if it.t_out is None or it.t_out > t_fade:
                it.t_out = t_fade
                nfade += 1
        elif isinstance(it, (IT.LabelMark, IT.Pump, IT.RateGauge, IT.RateRail, IT.Excerpt, IT.OfferLetter, IT.CardBlank,
                             IT.PromoTimer, IT.MonthCells, IT.MonthDial, IT.ListForm, IT.BigValve, IT.HomeGauge)):
            if it.t_out is None or it.t_out > t_fade:
                IT.type_out(it, t_fade)                               # the object stays, its own type fades
    assert nfade > 300, nfade

    # ---------------------------------------------------------------- lines 97-98 over the whole wall
    t_30, t_21 = W(97, "thirty"), W(97, "twenty-one")
    t_plan, t_start = W(98, "plan"), W(98, "start")
    assert t_30 > t_end
    board = ctx.board
    st = ctx.st
    pad_ = 300
    ax, ay = st(1, 0)
    hook = [(ax, ay, ZONE_W + 2 * pad_, ZONE_H + 2 * pad_)]           # 1A: $25,000, 30 MONTHS vs 21+ YEARS
    film.add(Glow(hook, t_30 - 0.03, width=170, pulse_t=t_start - 0.03))
    pipe = [(ax + 140 + 790, ay + 110, 1580 + 700, 96 + 560)]         # 1A's 259-month pipe (ch01: rx = ax + 140, L259 1580)
    film.add(Glow(pipe, t_21 - 0.03, width=130, radius=300))
    run_dur = max(1.2, t_start - 0.05 - t_plan)
    film.add(RouteRun(board, 0.0, board.cum[-1], t_plan - 0.05, run_dur, size=950))
    u6 = [(ux, uy, LABEL_W + 2 * pad_, LABEL_H + 2 * pad_)]
    film.add(Glow(u6, t_start - 0.05, width=170, radius=200))
    for (x_, y_, w_, h_) in hook + pipe + u6:                         # the right 40 % stays the plain plaster
        assert ex_ + (x_ + w_ / 2 + 500 - ctx.B_CX) * z2 / kit.FW < 0.57, x_
    for (px_, py_) in board.path:
        assert ex_ + (px_ + 1500 - ctx.B_CX) * z2 / kit.FW < 0.57

    # from the landing: a closing line under the wall, readable on a phone (about 28 px caps at 1080p)
    t_close = L(ctx.FINALE[0]) + 0.1
    res = doc.res()
    size_ = 28.0 / (0.7 * 0.5 * z2)                                   # world px for a 28 px cap height at 1080p
    x_l = l_ + 700
    y1 = ctx.B_CY + (0.645 - ey_) * 2160.0 / z2                       # baselines at 64.5 % and 70 % of the height
    y2 = ctx.B_CY + (0.700 - ey_) * 2160.0 / z2
    film.add(Txt(F.CLOSE_1, x_l, y1, size_, t_close, rgb=LIGHT, align="left", track=0.06, z=96))
    film.add(Txt(F.CLOSE_2, x_l, y2, size_, t_close + 0.2, rgb=LIGHT2, align="left", track=0.06, z=96))
    for s_ in (F.CLOSE_1, F.CLOSE_2):
        x_r = x_l + kit.text_width(res, s_, size_, "cond", 0.06)
        assert ex_ + (x_r - ctx.B_CX) * z2 / kit.FW < 0.56, (x_r - ctx.B_CX) * z2 / kit.FW + ex_
    assert ey_ + (b_ - ctx.B_CY) * z2 / 2160 < 0.60 < ey_ + (y1 - size_ * 0.72 - ctx.B_CY) * z2 / 2160
    ctx.t_close = t_close
    ctx.finale_times = dict(t_go=t_go, t_land=t_land, t_30=t_30, t_21=t_21, t_plan=t_plan, t_start=t_start, t_close=t_close)

    _sound(film, ctx, t_go, t_land, t_30, t_21, t_plan, t_start, t_close, run_dur)


# ---------------------------------------------------------------- the sound of the pump room
# item class -> {its cue kind: (our kind, gain)}; anything not listed keeps a soft tap or is dropped (None)
VOICE = {
    "LabelMark": {"stamp": ("clank", 0.40)}, "Flash": {"stamp": None},                # the cover plate drops: a brass clank
    "LabelLit": {"pop": ("tap", 0.18)},
    "Plate": {"pop": ("tap", 0.20)}, "EngravedPlate": {"pop": ("tap", 0.22)}, "Badge": {"pop": ("tap", 0.2)},
    "TankBand": {"pop": ("tap", 0.18)}, "Ping": {"pop": ("tap", 0.2)}, "Warn": {"pop": ("tap", 0.2)},
    "HandWheel": {"click": ("valve", 0.30)}, "TwoWayValve": {"click": ("valve", 0.28)}, "StepIcon": {"click": ("valve", 0.26),
                                                                                                     "pencil": ("pen", 0.2)},
    "Pump": {"click": ("valve", 0.30), "stamp": ("clunk", 0.30)},
    "PromoTimer": {"click": ("ding", 0.22)},
    "FlowPipe": {"slide": ("water", 0.18)}, "TimePipe": {"slide": ("water", 0.18)},
    "ChartRecorder": {"pencil": ("pen", 0.22)}, "ListForm": {"pencil": ("pen", 0.2), "slide": ("slide", 0.2)},
    "StatementSheet": {"pencil": ("pen", 0.22)}, "Bracket": {"pencil": ("pen", 0.18)},
    "Excerpt": {"marker": ("marker", 0.2)}, "OfferLetter": {"marker": ("marker", 0.2)},
    "RateGauge": {"tick": ("tick", 0.22)}, "RateRail": {"tick": ("tick", 0.2)}, "HomeGauge": {"tick": ("tick", 0.22)},
    "MonthCells": {"tick": ("tick", 0.16)}, "People": {"ticks": ("ticks", 0.18)},
    "Chain": {"slide": ("chain", 0.24)}, "Tag": {"slide": ("slide", 0.18)},
    "FinishFlag": {"pop": ("bell", 0.20)},
    "Num": {"ticks": None, "impact": None},
}


def _sound(film, ctx, t_go, t_land, t_30, t_21, t_plan, t_start, t_close, run_dur):
    """The whole film's effects, restrained and of the pump room: the items' own cues re-voiced by the item that makes them
    (make_sfx.py synthesises the kinds); plus, placed here: soft water plinks for the drops on the HERO tanks (1E, 4F, 5B, 5D,
    6B: only while the camera is on that tank, never constant), a valve wheel's squeak and clunk where a lever turns
    vermilion while the camera is there, an odometer's ticks while a month dial runs, a timer's ticking through 5D's 15
    months and its ding, a pour for 5B's + $270; camera glides along the main pipe are water running in the pipes (low and
    short); texture sounds at half gain while the narrator speaks. The voice always wins (make_sfx.py's guard turns down
    anything still under a word). Builds the final cue list itself (film.sfx) and turns the automatic cues off, so
    render.py --cues writes it."""
    L, E, W = ctx.L, ctx.E, ctx.W
    speech = [(L(i) - 0.12, E(i)) for i in range(1, 99)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    def cam_near(x, y, t, dx=2300, dy=1300):
        cx, cy, z = film.camera(max(0.0, min(film.duration, t)))[:3]
        return abs(cx - x) < dx and abs(cy - y) < dy and z > 0.5

    out = []
    ctx.unvoiced = {}
    for it in film.items:
        if not it.sfx:
            continue
        name = type(it).__name__
        table = VOICE.get(name, {})
        for kind, t, gain, kw in it.cues():
            if t is None or not (0 <= t <= film.duration):
                continue
            if kind not in table:
                ctx.unvoiced[(name, kind)] = ctx.unvoiced.get((name, kind), 0) + 1
                if kind in ("pop", "tick"):
                    out.append({"type": "tap", "t": round(t, 3), "gain": 0.16})
                continue
            v = table[kind]
            if v is None:
                continue
            out.append({"type": v[0], "t": round(t, 3), "gain": v[1]})

    # water plinks: drops landing on the hero tanks (the big taps, and 6B's Card A), only while the camera is on them, and
    # never constant: a few per hero moment (at most `n` from one tap, `gap` s apart)
    sources = []
    for it in film.items:
        if isinstance(it, IT.Faucet):
            times = list(it.drop_t)
            if it.t_drip is not None:
                k = 0
                while it.t_drip + k * it.per < min(film.duration, it.t_drip + 40):
                    t0 = it.t_drip + k * it.per
                    if it.on is None or it.on(t0):
                        times.append(t0)
                    k += 1
            lands = sorted(t0 + 0.38 for t0 in times if cam_near(it.x, it.y + 600, t0 + 0.38))   # the drop lands
            fast = it.per < 0.5
            sources.append((lands, 4 if fast else 3, 0.7 if fast else 1.0))
        elif isinstance(it, IT.Tank) and it.tap and it.seed == 200:   # 6B: Card A, minimums only (the tap keeps dripping)
            per = 1.0 / IT._val(it.drip, it.t_in)
            ph = (it.seed * 0.37) % 1.0
            lands = []
            for kk in range(int(it.t_in / per), int(min(film.duration, it.t_in + 20) / per) + 1):
                t0 = (kk + ph) * per
                if t0 < it.t_in:
                    continue
                fall = max(0.12, (it.ink_y(t0) - (it.top() - it.w * 0.10)) / 2600.0 + 0.10)
                if cam_near(it.x, it.base, t0 + fall):
                    lands.append(t0 + fall)
            sources.append((lands, 3, 1.6))
    for lands, n, gap in sources:
        last, k = -9.0, 0
        for tl in lands:
            if tl - last < gap or k >= n:
                continue
            last, k = tl, k + 1
            out.append({"type": "plink", "t": round(tl, 3), "gain": 0.16 if on_words(tl) else 0.22})

    # a valve wheel's squeak and clunk where a tank's lever turns vermilion (the extra aimed) while the camera is there
    for it in film.items:
        if isinstance(it, IT.Tank) and it.aim_t is not None and it.t_in < it.aim_t < film.duration:
            if cam_near(it.x, it.base, it.aim_t) and it.aim_t - it.t_in > 0.3:
                out.append({"type": "valve", "t": round(it.aim_t, 3), "gain": 0.2})

    # an odometer's ticks while a month dial runs (a clock: sampled for when its month changes)
    for it in film.items:
        if isinstance(it, IT.MonthDial):
            ts = [it.t_in + 0.02 * k for k in range(int((min(film.duration, it.t_in + 120) - it.t_in) / 0.02))]
            run = []
            prev = int(it.clock(ts[0]))
            for tt in ts:
                m = int(it.clock(tt))
                if m != prev:
                    run.append(tt)
                    prev = m
            if not run:
                continue
            # group into runs (gaps < 0.6 s), one 'odo' cue per run
            groups, g = [], [run[0]]
            for tt in run[1:]:
                if tt - g[-1] < 0.6:
                    g.append(tt)
                else:
                    groups.append(g); g = [tt]
            groups.append(g)
            for g in groups:
                if not cam_near(it.x, it.y, g[0]):
                    continue
                rate = min(9.0, max(3.0, len(g) / max(0.2, g[-1] - g[0])))
                out.append({"type": "odo", "t": round(g[0], 3), "gain": 0.16, "dur": round(max(0.25, g[-1] - g[0]), 3),
                            "rate": round(rate, 2)})
        elif isinstance(it, IT.PromoTimer):
            # 5D: the timer's ticking through its months, its ding at the end (the PromoTimer's own click)
            a_ = next((it.t_in + 0.02 * k for k in range(3000) if it.clock(it.t_in + 0.02 * k) > 0.05), None)
            if a_ is not None and it.end_t is not None:
                out.append({"type": "timer", "t": round(a_, 3), "gain": 0.20, "dur": round(it.end_t - a_, 3)})

    # 5B: + $270 poured into Card A's tank (the vermilion stream on "two hundred")
    t_270 = W(62, "two")
    out.append({"type": "pour", "t": round(t_270 - 0.03, 3), "gain": 0.22})

    # camera glides: the engine's fast-move detector, re-voiced as water running in the main pipe (low and short)
    film.sfx = []
    whoosh = [c for c in film.all_cues() if c["type"] == "whoosh"] if film.auto_whoosh else []
    for c in whoosh:
        t = c["t"]
        if t_go - 0.3 < t < t_land + 0.5:
            continue                                                  # the lift-off has its own riser
        quiet = not any(on_words(t + d) for d in (0.0, 0.15, 0.3, 0.45, 0.6))
        out.append({"type": "glide", "t": round(t, 3), "gain": 0.18 if quiet else 0.11})

    # restrained: never two of a kind within 0.25 s (taps 0.6 s, valves 0.6 s, markers 0.5 s, glides / water 1.0 s), and
    # never two hits of any kind within 0.12 s (the first one stays)
    out.sort(key=lambda c: (c["t"], 0 if c["type"] in ("plink", "pour", "clank", "valve") else 1))   # these win a tie
    kept, last, last_any = [], {}, -9.0
    for c in out:
        k = c["type"]
        gap = 0.6 if k in ("tap", "valve", "tick") else 0.5 if k == "marker" else 1.0 if k in ("glide", "water") else 0.25
        if k in last and c["t"] - last[k] < gap:
            continue
        if k not in ("glide", "odo", "timer", "water") and c["t"] - last_any < 0.12:
            continue
        last[k] = c["t"]
        if k not in ("glide", "odo", "timer", "water"):
            last_any = c["t"]
        kept.append(c)
    out = kept
    # the finale: a soft riser under the lift-off, water running the length of the main pipe under the vermilion run,
    # soft taps as 1A and its pipe glow, a small bell on "start"
    out.append({"type": "riser", "t": round(t_go - 0.05, 3), "gain": 0.12, "dur": round(t_land - t_go + 0.05, 3)})
    out.append({"type": "pipeflow", "t": round(t_plan - 0.05, 3), "gain": 0.12, "dur": round(run_dur + 0.4, 3)})
    for t in (t_30, t_21):
        out.append({"type": "tap", "t": round(t - 0.03, 3), "gain": 0.16})
    out.append({"type": "bell", "t": round(t_start + 0.25, 3), "gain": 0.18})
    # the hero sounds (a drop's plink, a bell, the timer's ding, the pour, a valve's squeak) are nudged into the nearest
    # gap between words (at most 0.1 s earlier or 0.45 s later), so they are heard without masking a word
    wl = json.loads((pathlib.Path(__file__).resolve().parents[1] / "audio" / "words.json").read_text())["lines"]
    spans = sorted((a_, max(b_, a_ + 0.08)) for ws in wl.values() for a_, b_ in ws)

    def free(t0, d):
        return not any(a_ < t0 + d and t0 < b_ for a_, b_ in spans if a_ < t0 + d + 1 and b_ > t0 - 1)
    for (li, wi) in ((93, 7), (94, 0), (96, 0)):                      # 6F's numbered valves: a soft clunk in the colon's pause
        a_, b_ = wl[str(li)][wi]                                      # after "One:" / "Two:" / "Four:" (never on the number)
        for c in out:
            if c["type"] == "valve" and a_ - 0.2 < c["t"] < b_:
                c["type"], c["t"] = "valvek", round(b_ + 0.01, 3)
    for c in out:                  # a valve on a word: its squeak in the gap just before the word, the clunk on it; on a
        if c["type"] == "valve" and not free(c["t"], 0.42):           # line's first word only its low clunk; else softer
            if free(c["t"] - 0.25, 0.21):
                c["t"] = round(c["t"] - 0.21, 3)
            elif any(L(i) - 0.15 < c["t"] < L(i) + 0.4 for i in range(1, 99)):
                c["type"] = "valvek"                                  # a line's first word: no squeak at all
            else:
                c["gain"] = round(c["gain"] * 0.6, 3)                 # mid-line: a softer squeak (make_sfx.py's guard checks)
    for c in out:
        d = {"plink": 0.14, "bell": 0.35, "ding": 0.3, "pour": 0.45, "valve": 0.2, "valvek": 0.12}.get(c["type"])
        if d is None or free(c["t"], d):
            continue
        far = 36 if c["type"] in ("bell", "ding", "plink") else 23            # a bell / ding / drop may ring just after a line
        for dt in [k * 0.02 for k in range(1, far)] + [-k * 0.02 for k in range(1, 6)]:
            if free(c["t"] + dt, d):
                c["t"] = round(c["t"] + dt, 3)
                break
    # the voice always wins: textures never sit under a word at full gain (hits keep theirs)
    for c in out:
        if c["type"] in ("glide", "water", "pen", "marker", "slide", "pour", "odo", "ticks", "chain",
                         "pipeflow") and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.5, 3)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
