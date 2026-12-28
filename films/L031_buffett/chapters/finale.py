"""Finale  (the turn onto U6 after line 91, the lift-off, lines 92-93, then the end-screen hold to the last frame at 8:00.4).

Chapter 6 ends on loom 6F (the habits, past results, the disclaimer) at E(91) - 0.15 with its arrow pointing left along the
line shaft. From there (LAYOUT's finale; the method of L025-L030):
    the turn      the camera follows the shaft left to U6, where the payoff is brushed on at ctx.t_final = E(91) + 0.1
                  (VI · WHAT TO COPY / HIS WILL: 90% IN A LOW-COST INDEX FUND / THE BET: INDEX FUND +125.8%,
                  FUNDS-OF-FUNDS +36.3%), held E + 0.55 .. E + 1.10 (zoom 0.62-0.63, leaning toward the mill's centre)
    the lift-off  from E + 1.10 to L(92) - 0.45: ONE zoom about a fixed point (log zoom, smoothstep) out to the WHOLE MILL
                  in the morning at ctx.Z_END, its centre at ctx.END_AT (30 % across, 37 % down: it spans 6-54 % across);
                  every loom's small type fades as it begins (from far away it would be specks; the U signs' payoffs
                  too; the J numerals stay); storeys 1, 2, 5 and 6 spin up gently (their belts and floor machines run
                  with the shafts); storey 4 keeps running at full speed since line 58 and STOREY 3 STAYS STILL since
                  line 41 (the textile floor that stopped in 1985: the story)
    the end screen from L(92) - 0.4 (meta.json end_screen.start) NOTHING enters the right 40 % of the frame (the plain
                  morning sky over the mill pond): YouTube puts its end-screen elements there
    line 92       "It began with a quarrel over 12.5 cents.": on "twelve" 1A's 12.5¢ returns as a small cobalt enamel
                  plate hung over loom 1A on the ground floor, where the film began (a soft halo round it)
    line 93       "For most people, his own advice was simpler: a low-cost index fund, and time.": on "index fund" a soft
                  cobalt halo round loom 6D (the index fund's filled rack, the bet's result) on the top floor
    from L(92) + 0.1  the closing line under the mill, about 28 px caps at 1080p, left of 56 %: F.DISCLAIMER on two rows
                  (FOR EDUCATION ONLY · NOT FINANCIAL ADVICE / NOT AFFILIATED WITH BERKSHIRE HATHAWAY), not words of
                  line 93
    the hold      to the end: a slow 1.2 % push-in about the mill's centre; fade-out 0.6 s (scene.py)
Care rules: nothing about his death here, no portrait, no tribute, no sentimental cue: the finale is about the idea (12.5
cents -> a low-cost index fund, and time). The sound of the whole film lives at the end of this file (_sound).
"""
import json
import math
import pathlib

import kit
from kit import Txt

import items as IT
from items import EndPlate, Halo
from engine import clamp, ease_in_out

LIGHT = (240, 234, 216)
LIGHT2 = (200, 194, 178)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e91 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole mill is reached here
    t_end = L(ctx.FINALE[0]) - 0.4                                    # the end screen starts (meta.json end_screen.start)
    meta = json.loads((pathlib.Path(__file__).resolve().parents[1] / "meta.json").read_text())
    assert abs(meta["end_screen"]["start"] - t_end) < 0.01, (meta["end_screen"]["start"], t_end)
    assert ctx.marks[6].t_in == ctx.t_final

    # ---------------------------------------------------------------- the turn onto U6 (as in every turn)
    ux, uy = ctx.ulabel(6)
    lift = 0.08 * 2160 / 0.62
    dxc, dyc = ctx.B_CX - ux, ctx.B_CY - uy
    n_ = math.hypot(dxc, dyc); dxc, dyc = dxc / n_, dyc / n_
    c0 = (ux + 180 * dxc, uy + 180 * dyc + lift)
    t_h0 = e91 + 0.55
    film.cam(t_h0, c0[0] - 60 * dxc, c0[1] - 60 * dyc, 0.62, 0.0)
    film.focus(t_h0, ux, uy, 3600, 0.26)
    z0 = 0.63
    t_go = e91 + 1.10
    film.cam(t_go, c0[0], c0[1], z0, 0.0)
    film.focus(t_go, ux, uy, 3600, 0.25)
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
        film.focus(t, ux + (ctx.B_CX - ux) * e, uy + (ctx.B_CY - uy) * e, 3600 + (70000 - 3600) * e, 0.25 - 0.23 * e)
    assert abs(cx_ - c1[0]) < 1 and abs(cy_ - c1[1]) < 1
    z2 = z1 * 1.012
    ex_, ey_ = ctx.END_AT
    l_, t_, r_, b_ = ctx.BOARD
    assert ex_ + (r_ - ctx.B_CX) * z2 / kit.FW < 0.56
    film.cam(film.duration, ctx.B_CX + (0.5 - ex_) * kit.FW / z2, ctx.B_CY + (0.5 - ey_) * 2160.0 / z2, z2, 0.0)
    film.focus(film.duration, ctx.B_CX, ctx.B_CY, 70000, 0.02)

    def sx(x, z=z2):                                                  # world -> screen fraction in the end framing
        return ex_ + (x - ctx.B_CX) * z / kit.FW

    def sy(y, z=z2):
        return ey_ + (y - ctx.B_CY) * z / 2160.0

    def wx(f, z=z2):                                                  # screen fraction -> world
        return ctx.B_CX + (f - ex_) * kit.FW / z

    def wy(f, z=z2):
        return ctx.B_CY + (f - ey_) * 2160.0 / z

    # every loom's small type fades as the camera lifts off (from far away it would be 1-3 px specks): the mill keeps its
    # looms' drawings (bobbins, racks, bands, pages' grey rows, photos), the signs' paint and the J numerals
    t_fade = t_go + 0.25
    nfade = 0
    for it in film.items:
        if it is ctx.board or it is ctx.band or it.t_in > t_go or isinstance(it, (IT.NumeralLit, IT.Flash)):
            continue
        if isinstance(it, (kit.Txt, kit.Num, kit.Tag, IT.PaintMark)):     # (a payoff is only type: it goes)
            if it.t_out is None or it.t_out > t_fade:
                it.t_out = t_fade
                nfade += 1
        elif getattr(it, "type_out", None) is None and (it.t_out is None or it.t_out > t_fade):
            IT.type_out(it, t_fade)                                   # the object stays, its own type fades
    assert nfade > 300, nfade

    # the other storeys wake gently with the lift-off (never storey 3: its looms stopped in 1985 and stay still)
    board = ctx.board
    for ch in (1, 2, 5, 6):
        zy = ctx.row_y(ch)
        assert zy not in board.spinup and zy not in board.machines
        board.spinup[zy] = (t_go + 0.2 + 0.12 * (ch % 3), 1.6, 1.6)
    assert ctx.row_y(3) in board.machines and ctx.row_y(3) not in board.spinup and ctx.row_y(4) in board.spinup

    # ---------------------------------------------------------------- lines 92-93 over the whole mill
    t_12, t_idx, t_time = W(92, "twelve"), W(93, "index"), W(93, "time")
    assert t_12 > t_end
    res = doc.res()
    cap_slab = lambda px: px / (0.65 * 0.5 * z2)                     # noqa: E731  world size for a cap height in px
    cap_cond = lambda px: px / (0.81 * 0.5 * z2)                     # noqa: E731
    ax, ay = ctx.st(1, 0)                                             # loom 1A: where the film began
    pw, ph = 4400, 1900
    psz = cap_slab(22.5)
    assert kit.text_width(res, F.END_PLATE_S, psz, "slab", 0.01) < pw * 0.92
    film.add(Halo(ax, ay, pw, ph, t_12 - 0.12, width=520, dur=0.6, t_down=t_12 + 1.6, rest=0.45, strength=0.55))
    film.add(EndPlate(ax, ay, pw, ph, t_12 - 0.1, F.END_PLATE_S, psz, dur=0.45))
    dx6, dy6 = ctx.st(6, 3)                                           # loom 6D: the index fund's filled rack (the bet)
    film.add(Halo(dx6, dy6, 3800, 1760, t_idx - 0.05, width=520, dur=0.7, t_down=t_time + 0.8, rest=0.5, strength=0.6))
    # from the landing: the closing line under the mill (F.DISCLAIMER on two rows), about 28 px caps at 1080p
    t_close = L(ctx.FINALE[0]) + 0.1
    size_ = cap_cond(28.0)
    x_l = wx(0.075)
    y1, y2 = wy(0.655), wy(0.705)
    film.add(Txt(F.CLOSE_ROWS[0], x_l, y1, size_, t_close, rgb=LIGHT, align="left", track=0.06, z=96))
    film.add(Txt(F.CLOSE_ROWS[1], x_l, y2, size_, t_close + 0.2, rgb=LIGHT2, align="left", track=0.06, z=96))
    for s_ in F.CLOSE_ROWS:
        x_r = x_l + kit.text_width(res, s_, size_, "cond", 0.06)
        assert sx(x_r) < 0.56 and sx(x_r, z1) < 0.56, sx(x_r)
    # the right 40 % stays the plain sky: the mill, the plate, the halos and the closing rows are all left of 56 %
    assert sx(ctx.BLD[2] + 400) < 0.56 and sx(ctx.BLD[2] + 400, z1) < 0.56
    for (x_, w_) in ((ax, pw + 2 * 520 * 3), (dx6, 3800 + 2 * 520 * 3)):
        assert sx(x_ + w_ / 2) < 0.56 and sx(x_ - w_ / 2) > 0.04
    assert sy(ctx.BLD[3], z1) < 0.64 and 0.705 < 0.74
    ctx.t_close = t_close
    ctx.finale_times = dict(t_go=t_go, t_land=t_land, t_12=t_12, t_idx=t_idx, t_time=t_time, t_close=t_close)
    _sound(film, ctx, t_go, t_land)


# ---------------------------------------------------------------- the sound of the mill
# item class -> {its cue kind: (our kind, gain)}; a kind not listed is dropped (None = silent on purpose)
VOICE = {
    "PaintMark": {"stamp": ("brush", 0.30)}, "Flash": {"stamp": None},           # a U sign's payoff painted on: a brush
    "NumeralLit": {"pop": ("numeral", 0.18)}, "ClothTag": {"pop": ("tap", 0.13)}, "Ping": {"pop": ("tap", 0.12)},
    "LetterPage": {"pencil": ("type", 0.15)}, "Dial": {"ticks": ("tick", 0.15)}, "InkStamp": {"stamp": ("stamp", 0.32)},
    "BrassPlate": {"pop": ("brass", 0.16)}, "DateBeam": {"pop": ("brass", 0.11)}, "Swatches": {"pencil": ("stitch", 0.16)},
    "Train": {"slide": ("train", 0.24)}, "Unwind": {"slide": ("unwind", 0.18)}, "Gauge": {"ticks": ("gauge", 0.20)},
    "TallyCounter": {"ticks": ("counter", 0.15)}, "NameSlat": {"slide": ("slide", 0.16)},
    "ScoreCloth": {"slide": ("weave", 0.16)}, "LogLadder": {"slide": ("wind", 0.13)},
    "ShuttleRace": {"shuttle": ("shuttle", 0.17)}, "SplitBand": {"weave": ("weave", 0.15)},
    "EndPlate": {"plate": ("brass", 0.12)}, "Bracket": {"pencil": ("pen", 0.11)},
    "Num": {"ticks": None, "impact": None}, "Tag": {"slide": None},
}


def _sound(film, ctx, t_go, t_land):
    """The whole film's effects, restrained and of the mill: the items' own cues re-voiced by the item that makes them
    (make_sfx.py synthesises the kinds); plus, placed here: a bobbin's wind while a big bobbin field or a creel fills (only
    while the camera is on it), storey 3's working floor under chapter III that coasts to a stop on line 41's "looms",
    storey 4 spinning up on line 58, the pen strikes of 6A and the ticks of 6F, a mill bell's single soft strike at two
    turns only (into II and into IV), the lift-off's air and the whole mill running far off under the end screen; camera
    glides along the shaft are the line shaft's low hum with a belt slap (short). NOTHING at line 75 (no cue in its span or
    the half second around it). Textures at half gain while the narrator speaks; the voice always wins (make_sfx.py's
    guard turns down anything still under a word). Builds the final cue list itself (film.sfx) and turns the automatic
    cues off, so render.py --cues writes it."""
    L, E, W = ctx.L, ctx.E, ctx.W
    speech = [(L(i) - 0.12, E(i)) for i in range(1, 94)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    def cam_near(x, y, t, dx=2600, dy=1500):
        cx, cy, z = film.camera(max(0.0, min(film.duration, t)))[:3]
        return abs(cx - x) < dx and abs(cy - y) < dy and z > 0.45

    out = []
    ctx.unvoiced = {}
    seen_pages = set()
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
                continue
            v = table[kind]
            if v is None:
                continue
            c = {"type": v[0], "t": round(t, 3), "gain": v[1]}
            if name == "LetterPage":                                  # a typed page: a few keys at its first highlight only
                if id(it) in seen_pages:
                    continue
                seen_pages.add(id(it))
            if name == "Dial":
                c["dur"] = 0.9
            if name == "TallyCounter":
                c["dur"] = round(max(0.4, it.t_stop - it.t_run), 3)
            if name == "Train":
                c["dur"] = round(getattr(it, "roll_dur", 1.3), 3)
            if name == "Unwind":
                c["dur"] = 1.3
            if name == "LogLadder":
                c["dur"] = round(getattr(it, "dur", 1.2), 3)
            if name in ("ScoreCloth", "SplitBand"):
                c["dur"] = round(min(1.6, getattr(it, "dur", 0.7)), 3)
            if name == "Gauge":
                c["dur"] = round(getattr(it, "dur", 1.0), 3)
            out.append(c)

    # a bobbin's wind while a big field of bobbins or a creel fills (sampled from each item's own wound count, only while
    # the camera is on it): one 'wind' cue per run
    for it in film.items:
        if not isinstance(it, (IT.Bobbins, IT.Creel)) or not callable(it.lit):
            continue
        t0_ = max(0.0, it.t_in)
        ts = [t0_ + 0.03 * k for k in range(int(min(film.duration - t0_, 150) / 0.03))]
        if not ts:
            continue
        prev = float(it.lit(ts[0]))
        run = []
        for tt in ts[1:]:
            v = float(it.lit(tt))
            if v - prev > 0.01:
                run.append((tt, v - prev))
            prev = v
        groups, g = [], []
        for tt, dv in run:
            if g and tt - g[-1][0] > 0.25:
                groups.append(g); g = []
            g.append((tt, dv))
        if g:
            groups.append(g)
        for g in groups:
            tot = sum(dv for _, dv in g)
            if tot < 3:
                continue
            a_, b_ = g[0][0], g[-1][0]
            if not cam_near(it.x, it.y, (a_ + b_) / 2, dx=3200, dy=1800):
                continue
            out.append({"type": "wind", "t": round(a_ - 0.02, 3), "gain": 0.13, "dur": round(max(0.4, b_ - a_), 3)})

    # 6A's pen strikes, 6F's ticks
    t6 = L(ctx.LINES[6][0]) - 1.0
    for it in film.items:
        if isinstance(it, IT.Strike) and it.t_in > t6:
            out.append({"type": "strike", "t": round(it.t_in, 3), "gain": 0.14})
        if isinstance(it, IT.Check) and it.t_in > t6:
            out.append({"type": "check", "t": round(it.t_in, 3), "gain": 0.12})

    # storey 3's working floor under chapter III, from the climb onto the storey; it coasts to a stop on line 41's
    # "looms" (the machines coast over 0.9 s: MillBoard.belt_phase) and only the shaft's hum stays through "quiet"
    t_stop, dur_stop = ctx.board.machines[ctx.row_y(3)]
    f0 = E(ctx.LINES[2][1]) + 1.1
    hold = max(0.5, E(41) + 0.3 - (t_stop + dur_stop))
    out.append({"type": "floor", "t": round(f0, 3), "gain": 0.16, "dur": round(t_stop + dur_stop + hold - f0, 3),
                "wind": round(dur_stop, 3), "hold": round(hold, 3)})
    # storey 4 spins up on line 58 ("The old mill had become a machine."): full speed as "machine" is said, a steady
    # louder run under the U4 turn, thinning as the camera climbs to J5
    s0, s_dur, s_k = ctx.board.spinup[ctx.row_y(4)]
    out.append({"type": "spinup", "t": round(s0, 3), "gain": 0.24, "rise": round(s_dur, 3),
                "dur": round(L(ctx.LINES[5][0]) - 0.5 - s0, 3)})
    # a mill bell's single soft strike at two turns only: into II (the engine) and into IV (going big)
    for ch in (2, 4):
        out.append({"type": "bell", "t": round(L(ctx.LINES[ch][0]) - 0.30, 3), "gain": 0.13})

    # camera glides: the engine's fast-move detector, re-voiced as the line shaft's low hum with a belt slap (short)
    film.sfx = []
    whoosh = [c for c in film.all_cues() if c["type"] == "whoosh"] if film.auto_whoosh else []
    for c in whoosh:
        t = c["t"]
        if t_go - 0.3 < t < t_land + 0.5:
            continue                                                  # the lift-off has its own sound
        quiet = not any(on_words(t + d) for d in (0.0, 0.15, 0.3, 0.45, 0.6))
        out.append({"type": "hum", "t": round(t, 3), "gain": 0.16 if quiet else 0.10})

    # restrained: never two of a kind within 0.25 s (taps 0.6 s, hum 1.0 s), never two hits within 0.12 s
    hits_first = ("brush", "bell", "stamp", "brass", "shuttle", "strike", "check")
    out.sort(key=lambda c: (c["t"], 0 if c["type"] in hits_first else 1))
    textures = ("hum", "wind", "unwind", "train", "counter", "tick", "weave", "floor", "spinup", "air", "millrun", "stitch")
    kept, last, last_any = [], {}, -9.0
    for c in out:
        k = c["type"]
        gap = 0.6 if k in ("tap", "numeral") else 1.0 if k == "hum" else 0.25
        if k in last and c["t"] - last[k] < gap:
            continue
        if k not in textures and c["t"] - last_any < 0.12:
            continue
        last[k] = c["t"]
        if k not in textures:
            last_any = c["t"]
        kept.append(c)
    out = kept
    # the finale: the lift-off's air; the whole mill running far off under the end screen (fading with the picture)
    out.append({"type": "air", "t": round(t_go - 0.05, 3), "gain": 0.10, "dur": round(t_land - t_go + 0.2, 3)})
    out.append({"type": "millrun", "t": round(t_go + 0.3, 3), "gain": 0.10, "dur": round(film.duration - t_go - 0.6, 3)})
    # no small tick (a tap, a typewriter key, a pen) on a line's first word: it can turn a consonant into another
    starts = [L(i) for i in range(1, 94)]
    out = [c for c in out if not (c["type"] in ("tap", "type", "check", "strike", "numeral")
                                  and any(s0_ - 0.06 < c["t"] < s0_ + 0.42 for s0_ in starts))]
    # NOTHING at line 75 (the care rules): no cue starts in its span or the half second around it, and no long texture
    # runs into it
    a75, b75 = L(75) - 0.6, E(75) + 0.25
    out = [c for c in out if not (a75 < c["t"] < b75)]
    for c in out:
        if c["t"] < a75 and c["t"] + c.get("dur", 0.0) + 0.6 > a75:
            raise AssertionError(f"a texture runs into line 75: {c}")
    # the hero sounds are nudged into the nearest gap between words (at most 0.1 s earlier or 0.45 s later)
    wl = json.loads((pathlib.Path(__file__).resolve().parents[1] / "audio" / "words.json").read_text())["lines"]
    spans = sorted((a_, max(b_, a_ + 0.08)) for ws in wl.values() for a_, b_ in ws)

    def free(t0, d):
        return not any(a_ < t0 + d and t0 < b_ for a_, b_ in spans if a_ < t0 + d + 1 and b_ > t0 - 1)
    for c in out:
        d = {"bell": 0.35, "brush": 0.2, "stamp": 0.2, "brass": 0.18, "shuttle": 0.12}.get(c["type"])
        if d is None or free(c["t"], d):
            continue
        far = 23 if c["type"] == "bell" else 8
        for dt in [k * 0.02 for k in range(1, far)] + [-k * 0.02 for k in range(1, 6)]:
            if free(c["t"] + dt, d) and not (a75 < c["t"] + dt < b75):
                c["t"] = round(c["t"] + dt, 3)
                break
    # the voice always wins: textures never sit under a word at full gain (hits keep theirs; make_sfx.py guards the rest)
    for c in out:
        if c["type"] in ("hum", "wind", "unwind", "train", "counter", "tick", "weave", "stitch", "pen") \
                and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.5, 3)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
