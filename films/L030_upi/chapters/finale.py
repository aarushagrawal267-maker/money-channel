"""Finale  (the turn onto U6 after line 100, the lift-off, lines 101-102, then the end-screen hold to the last frame at 7:50.2).

Chapter 6 ends on position 6F (the phones) at E(100) - 0.15 with its arrow pointing left along the trunk line. From there
(LAYOUT's method, as L025-L029):
    the turn      the camera follows the trunk line left to U6, whose drop shutter falls at ctx.t_final = E(100) + 0.1 (VI ·
                  WHERE IT CAN CRACK / TWO APPS 77% · FRAUD ≈ ₹4 PER ₹1 LAKH / CHECK THE NAME BEFORE THE PIN), held
                  E + 0.55 .. E + 1.10 (zoom 0.62-0.63, leaning toward the board's centre)
    the lift-off  from E + 1.10 to L(101) - 0.45: ONE zoom about a fixed point (log zoom, smoothstep) out to the WHOLE
                  SWITCHBOARD at ctx.Z_END, its centre at ctx.END_AT (30.5 % across, 37 % down: it spans about 6.5-54.5 %
                  across); every position's small type fades as it begins (from far away it would be specks; the two
                  STATUS plates lose theirs just before, out of frame, so no lift-off frame shows a status); the lead lamp
                  runs the last stretch of the trunk line, so the whole line is lit when the camera lands; 4A's curve is
                  fully lit on row 4
    the end screen from L(101) - 0.4 (meta.json end_screen.start) NOTHING enters the right 40 % of the frame (the plain wall)
    line 101      "Ten years ago, a country of cash. Now, about 9,500 payments a second.": on "Ten" the board's lamps go
                  nearly dark (as on line 10), on "Now" the whole board blazes (glow 0.8); on "nine" 1A's call meter
                  glows on the board and so does its big twin under the board (the same clock: payments since this film
                  began at Nov 2026's average rate, about 4.5 million at the last frame, labelled as on 1A)
    line 102      "Free to use. Never free to run.": on "run" the board settles (glow 0.5), the glows rest
    from L(101) + 0.1  the closing line under the board, about 28 px caps at 1080p, left of 56 %: F.DISCLAIMER on two rows
                  (FOR EDUCATION ONLY · NOT FINANCIAL ADVICE / NOT AFFILIATED WITH NPCI OR ANY APP OR BANK), not words of
                  line 102
    the hold      to the end: a slow 1.2 % push-in about the board's centre; fade-out 0.6 s (scene.py)
Sound for the whole film lives at the end of this file (_sound): the items' own cues re-voiced for the exchange (make_sfx.py
synthesises them).
"""
import json
import math
import pathlib

import kit
from kit import Txt

import items as IT
from items import LABEL_H, LABEL_W, CallMeter, Glow
from engine import clamp, ease_in_out

LIGHT = (232, 226, 210)
LIGHT2 = (176, 170, 156)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e100 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole board is reached here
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
    t_h0 = e100 + 0.55
    film.cam(t_h0, c0[0] - 60 * dxc, c0[1] - 60 * dyc, 0.62, 0.0)
    film.focus(t_h0, ux, uy, 3600, 0.28)
    z0 = 0.63
    t_go = e100 + 1.10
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
    z2 = z1 * 1.012
    ex_, ey_ = ctx.END_AT
    l_, t_, r_, b_ = ctx.BOARD
    assert ex_ + (r_ - ctx.B_CX) * z2 / kit.FW < 0.56
    film.cam(film.duration, ctx.B_CX + (0.5 - ex_) * kit.FW / z2, ctx.B_CY + (0.5 - ey_) * 2160.0 / z2, z2, 0.0)
    film.focus(film.duration, ctx.B_CX, ctx.B_CY, 60000, 0.02)

    def sx(x, z=z2):                                                  # world -> screen fraction in the end framing
        return ex_ + (x - ctx.B_CX) * z / kit.FW

    def sy(y, z=z2):
        return ey_ + (y - ctx.B_CY) * z / 2160.0

    def wx(f, z=z2):                                                  # screen fraction -> world
        return ctx.B_CX + (f - ex_) * kit.FW / z

    def wy(f, z=z2):
        return ctx.B_CY + (f - ey_) * 2160.0 / z

    # every position's small type fades as the camera lifts off (from far away it would be 1-3 px specks): the board keeps
    # its lamps, fields, photos, dials, keys and phones, the signs and the green trunk line. The two STATUS plates lose
    # their type just before the lift-off, while they are out of frame (rerender_status.sh then re-renders only 5E / 6C).
    t_fade = t_go + 0.25
    nfade = 0
    for it in film.items:
        if it is ctx.board or it is ctx.band or it.t_in > t_go or isinstance(it, (IT.LabelLit, IT.Flash, Glow)):
            continue
        if isinstance(it, (kit.Txt, kit.Num, kit.Tag)):
            if it.t_out is None or it.t_out > t_fade:
                it.t_out = t_fade
                nfade += 1
        elif isinstance(it, IT.StatusPlate):
            IT.type_out(it, t_go - 0.35, dur=0.05)
        elif getattr(it, "type_out", None) is None and it.t_out is None:
            IT.type_out(it, t_fade)                                   # the object stays, its own type fades
    assert nfade > 300, nfade
    for sp_ in [it for it in film.items if isinstance(it, IT.StatusPlate)]:
        cx_, cy_, zz = film.camera(t_go - 0.35)[:3]
        assert abs(sp_.x - cx_) * zz > kit.FW * 0.75, "a status plate would be in frame when its type fades"

    # the lead lamp runs the last stretch of the trunk line during the lift-off: the whole line is lit when it lands
    board = ctx.board
    s_end = board.cum[-1]
    orig_lit = board.lit_s

    def lit_s(t, _o=orig_lit):
        v = _o(t)
        if t <= t_go:
            return v
        v0 = _o(t_go)
        u = ease_in_out(clamp((t - t_go) / (t_land - 0.3 - t_go)))
        return max(v, v0 + (s_end - v0) * u)
    board.lit_s = lit_s

    # ---------------------------------------------------------------- lines 101-102 over the whole board
    t_ten, t_now, t_9k = W(101, "Ten"), W(101, "Now"), W(101, "nine")
    t_run = W(102, "run")
    assert t_ten > t_end
    ctx.glow_keys += [(t_ten - 0.1, 0.45), (t_ten + 0.6, 0.03), (t_now - 0.08, 0.03), (t_now + 0.45, 0.80),
                      (t_run - 0.05, 0.80), (t_run + 0.9, 0.50), (film.duration - 0.2, 0.50)]
    # 1A's call meter (on the board) glows on "nine thousand"; its big twin under the board (the same clock)
    ax, ay = ctx.st(1, 0)
    m1 = (ax - 1730 + 650, ay + 590, 1300 + 700, 250 + 600)           # ch01: CallMeter(x0 + 650, ay + 590, 1300, ...)
    film.add(Glow([m1], t_9k - 0.03, width=170, radius=180, t_down=t_run, rest=0.3))
    mw_f, mx_f, my_f = 0.135, 0.07, 0.592                             # the meter: 13.5 % wide from 7 % across, at 59 % down
    mw = mw_f * kit.FW / z2
    mcx, mcy = wx(mx_f + mw_f / 2), wy(my_f)
    meter = film.add(CallMeter(mcx, mcy, mw, t_land, lambda t: F.METER_RATE * max(0.0, t), digits=9, label="", z=90))
    mh = meter.h
    film.add(Glow([(mcx, mcy, mw + 900, mh + 900)], t_9k - 0.03, width=170, radius=240, t_down=t_run, rest=0.3))
    res = doc.res()
    cap = lambda px: px / (0.636 * 0.5 * z2)                          # noqa: E731  world size for a cap height in px at 1080p
    lab_x = wx(mx_f + mw_f + 0.016)
    s_lab = cap(22.0)
    film.add(Txt(F.METER_LABEL_END, lab_x, mcy + s_lab * 0.636 / 2, s_lab, t_land + 0.1, rgb=LIGHT2, align="left",
                 track=0.06, z=96))
    assert sx(lab_x + kit.text_width(res, F.METER_LABEL_END, s_lab, "cond", 0.06)) < 0.55
    cab_bottom = b_ - 900
    assert sy(cab_bottom, z1) + 0.012 < my_f - mh * z1 / 2160 / 2, (sy(cab_bottom, z1), my_f - mh * z1 / 4320)
    # from the landing: the closing line under the board (F.DISCLAIMER on two rows), about 28 px caps at 1080p
    t_close = L(ctx.FINALE[0]) + 0.1
    size_ = cap(28.0)
    x_l = wx(0.07)
    y1, y2 = wy(0.655), wy(0.705)
    film.add(Txt(F.CLOSE_1, x_l, y1, size_, t_close, rgb=LIGHT, align="left", track=0.06, z=96))
    film.add(Txt(F.CLOSE_2, x_l, y2, size_, t_close + 0.2, rgb=LIGHT2, align="left", track=0.06, z=96))
    for s_ in (F.CLOSE_1, F.CLOSE_2):
        x_r = x_l + kit.text_width(res, s_, size_, "cond", 0.06)
        assert sx(x_r) < 0.56 and sx(x_r, z1) < 0.56, sx(x_r)
    assert my_f + mh * z2 / 2160 / 2 + 0.012 < 0.655 - 28 / 1080 and 0.705 < 0.74
    # the right 40 % stays the plain wall: the board, the glows, the meter, its label and the closing rows are all left of it
    for (x_, y_, w_, h_) in (m1, (mcx, mcy, mw + 900, mh + 900)):
        assert sx(x_ + w_ / 2 + 600) < 0.57 and sx(x_ + w_ / 2 + 600, z1) < 0.57
    for (px_, py_) in board.path:
        assert sx(px_ + 1500) < 0.57
    ctx.t_close = t_close
    ctx.finale_times = dict(t_go=t_go, t_land=t_land, t_ten=t_ten, t_now=t_now, t_9k=t_9k, t_run=t_run, t_close=t_close)
    _sound(film, ctx, t_go, t_land)


# ---------------------------------------------------------------- the sound of the exchange
# item class -> {its cue kind: (our kind, gain)}; anything not listed keeps a soft tap or is dropped (None)
VOICE = {
    "DropMark": {"stamp": ("shutter", 0.36)}, "Flash": {"stamp": None},             # the drop shutter falls: a Bakelite clack
    "StatusPlate": {"stamp": ("stamp", 0.30)}, "Breaker": {"stamp": ("breaker", 0.22)},
    "LabelLit": {"pop": ("relay", 0.16)}, "Plate": {"pop": ("tap", 0.15)}, "Strip": {"pop": ("lampk", 0.14)},
    "Cord": {"slide": ("plug", 0.26)}, "DirCard": {"slide": ("cardslide", 0.20)}, "LeverKey": {"click": ("lever", 0.32)},
    "LitPath": {"pop": ("relay", 0.13)}, "Ping": {"pop": ("relay", 0.13)}, "PlanCard": {"click": ("tele", 0.20)},
    "QRSticker": {"pop": ("tap", 0.14)}, "QuoteCard": {"pencil": ("marker", 0.15)}, "Bracket": {"pencil": ("pen", 0.14)},
    "Tag": {"slide": ("slide", 0.15)}, "Num": {"ticks": None, "impact": None},
}


def _lit_count(it, t):
    """how many lamps an item has lit at t (lamp fields, trays, the big field, jack grids, the curve's columns)"""
    if isinstance(it, IT.CurveColumns):
        return sum(n * it.fill(s, t) for (s, n, _p) in it.cols)
    v = it.lit(t) if callable(it.lit) else it.lit
    return float(v)


def _sound(film, ctx, t_go, t_land):
    """The whole film's effects, restrained and of the exchange: the items' own cues re-voiced by the item that makes them
    (make_sfx.py synthesises the kinds); plus, placed here: soft relay-click bursts while a big lamp field, the curve or a
    jack grid lights (only while the camera is on it), a plug seated as a patch cord goes in, a lever key's clack, the call
    meter's ticking (1A at the start, 4B on its day figure, the finale on "nine thousand"), a faint electrical buzz under the
    faulty lamps (5F, 6A), a relay drop-out and a beat of near-silence on 6A's "disrupted", a bell's single soft ring at
    three turns (into II, into IV, after the last word); camera glides along the trunk line are the exchange's low hum
    (short). Texture sounds at half gain while the narrator speaks. The voice always wins (make_sfx.py's guard turns down
    anything still under a word). Builds the final cue list itself (film.sfx) and turns the automatic cues off, so
    render.py --cues writes it."""
    L, E, W = ctx.L, ctx.E, ctx.W
    speech = [(L(i) - 0.12, E(i)) for i in range(1, 103)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    def cam_near(x, y, t, dx=2400, dy=1400):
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
                continue
            v = table[kind]
            if v is None:
                continue
            if name == "Cord":
                t = it.t_in + it.dur - 0.04                            # the plug is seated at the end of its run
            out.append({"type": v[0], "t": round(t, 3), "gain": v[1]})

    # relay-click bursts while lamps light in numbers (a picture of payments going through): sampled from each item's
    # own lit count, only while the camera is on it; one 'relays' cue per run, its click rate following the run's speed
    lampish = (IT.LampField, IT.LampTray, IT.FieldRows, IT.JackGrid, IT.CurveColumns)
    for it in film.items:
        if not isinstance(it, lampish) or (not isinstance(it, IT.CurveColumns) and not callable(it.lit)):
            continue
        if isinstance(it, IT.CurveColumns) and not callable(it.front):
            continue
        t0_ = max(0.0, it.t_in)
        ts = [t0_ + 0.03 * k for k in range(int(min(film.duration - t0_, 150) / 0.03))]
        prev = _lit_count(it, ts[0]) if ts else 0.0
        run = []
        for tt in ts[1:]:
            v = _lit_count(it, tt)
            if v - prev > 0.05:
                run.append((tt, v - prev))
            prev = v
        groups, g = [], []
        for tt, dv in run:
            if g and tt - g[-1][0] > 0.25:
                groups.append(g); g = []
            g.append((tt, dv))
        if g:
            groups.append(g)
        bx_ = it.bounds(None) if not isinstance(it, IT.CurveColumns) else None
        for g in groups:
            tot = sum(dv for _, dv in g)
            if tot < 4:
                continue
            a_, b_ = g[0][0], g[-1][0]
            x_ = it.x if hasattr(it, "x") else it.x0
            y_ = it.y if hasattr(it, "y") else it.base
            if isinstance(it, IT.CurveColumns):
                x_, y_ = it.slot_x(it.nslot / 2), it.base - 400
            if not cam_near(x_, y_, (a_ + b_) / 2, dx=3200, dy=1700):
                continue
            dur = max(0.25, b_ - a_)
            rate = min(38.0, max(8.0, tot / dur))
            out.append({"type": "relays", "t": round(a_ - 0.02, 3), "gain": 0.15, "dur": round(dur, 3),
                        "rate": round(rate, 1)})

    # the call meter's ticking: 1A at the very start (under the hook), 4B on its day figure; the finale on "nine thousand"
    fin = ctx.finale_times
    out.append({"type": "meter", "t": 0.05, "gain": 0.12, "dur": 2.6})
    out.append({"type": "meter", "t": round(W(57, "eight") - 0.5, 3), "gain": 0.11, "dur": 2.2})
    out.append({"type": "meter", "t": round(fin["t_9k"] - 0.25, 3), "gain": 0.12, "dur": 3.0})

    # a faint electrical buzz under the faulty lamp: 5F as its strip VI · THE CRACKS lights ("only"), 6A as the camera lands
    out.append({"type": "buzz", "t": round(W(82, "only") - 0.35, 3), "gain": 0.07, "dur": round(E(82) - W(82, "only") + 0.4, 3)})
    out.append({"type": "buzz", "t": round(L(83) + 0.3, 3), "gain": 0.07, "dur": 1.5})
    # 6A: "disrupted": a relay drop-out, then near-silence for the half second the board is dark
    d0, d1 = ctx.dip_6a
    out.append({"type": "dropout", "t": round(d0 - 0.06, 3), "gain": 0.30})
    # a bell's single soft ring at three turns: into II (the idea), into IV (the curve), after the last word
    for t in (L(18) - 0.30, L(49) - 0.30, fin["t_run"] + 0.55):
        out.append({"type": "bell", "t": round(t, 3), "gain": 0.15})

    # camera glides: the engine's fast-move detector, re-voiced as the exchange's low hum with a whisper of relays (short)
    film.sfx = []
    whoosh = [c for c in film.all_cues() if c["type"] == "whoosh"] if film.auto_whoosh else []
    for c in whoosh:
        t = c["t"]
        if t_go - 0.3 < t < t_land + 0.5:
            continue                                                  # the lift-off has its own sounds
        quiet = not any(on_words(t + d) for d in (0.0, 0.15, 0.3, 0.45, 0.6))
        out.append({"type": "hum", "t": round(t, 3), "gain": 0.16 if quiet else 0.10})

    # restrained: never two of a kind within 0.25 s (taps / lamp clicks / relays 0.6 s, hum 1.0 s), never two hits within
    # 0.12 s (the first stays)
    hits_first = ("shutter", "stamp", "breaker", "lever", "plug", "bell", "dropout")
    out.sort(key=lambda c: (c["t"], 0 if c["type"] in hits_first else 1))
    textures = ("hum", "relays", "meter", "buzz", "tele")
    kept, last, last_any = [], {}, -9.0
    for c in out:
        k = c["type"]
        gap = 0.6 if k in ("tap", "lampk", "relay") else 1.0 if k == "hum" else 0.3 if k == "relays" else 0.25
        if k in last and c["t"] - last[k] < gap:
            continue
        if k not in textures and c["t"] - last_any < 0.12:
            continue
        last[k] = c["t"]
        if k not in textures:
            last_any = c["t"]
        kept.append(c)
    out = kept
    # the finale: the lead lamp running the trunk line's last stretch under the lift-off (relays), a soft riser, the board
    # blazing on "Now" (a cascade of relays), the meter ticking on "nine thousand" (above), a bell after "run" (above)
    out.append({"type": "relays", "t": round(t_go + 0.05, 3), "gain": 0.12, "dur": round(t_land - t_go - 0.4, 3), "rate": 16.0})
    out.append({"type": "riser", "t": round(t_go - 0.05, 3), "gain": 0.08, "dur": round(t_land - t_go + 0.05, 3)})
    out.append({"type": "cascade", "t": round(fin["t_now"] + 0.05, 3), "gain": 0.16, "dur": 0.6})
    out.append({"type": "dropall", "t": round(fin["t_ten"] + 0.1, 3), "gain": 0.12})        # the board goes dark: relays drop
    # no small tick (a lamp, a plate, a relay) on a line's first word: it can turn a consonant into another (Whisper on the
    # mix heard 6A's "Crack one" as "Preq1" with a lamp tick on "Crack")
    starts = [L(i) for i in range(1, 103)]
    out = [c for c in out if not (c["type"] in ("lampk", "tap", "relay") and any(s0 - 0.06 < c["t"] < s0 + 0.42
                                                                                     for s0 in starts))]
    # near-silence while the board is dark on "disrupted": nothing else sounds in that half second
    out = [c for c in out if not (d0 - 0.02 < c["t"] < d1 + 0.05) or c["type"] == "dropout"]
    # the hero sounds (a bell, a lever, a plug, the shutter, a stamp) are nudged into the nearest gap between words (at most
    # 0.1 s earlier or 0.45 s later), so they are heard without masking a word
    wl = json.loads((pathlib.Path(__file__).resolve().parents[1] / "audio" / "words.json").read_text())["lines"]
    spans = sorted((a_, max(b_, a_ + 0.08)) for ws in wl.values() for a_, b_ in ws)

    def free(t0, d):
        return not any(a_ < t0 + d and t0 < b_ for a_, b_ in spans if a_ < t0 + d + 1 and b_ > t0 - 1)
    for c in out:
        d = {"bell": 0.35, "lever": 0.18, "plug": 0.18, "shutter": 0.2, "stamp": 0.2, "breaker": 0.2}.get(c["type"])
        if d is None or free(c["t"], d):
            continue
        far = 23 if c["type"] == "bell" else 8
        for dt in [k * 0.02 for k in range(1, far)] + [-k * 0.02 for k in range(1, 6)]:
            if free(c["t"] + dt, d):
                c["t"] = round(c["t"] + dt, 3)
                break
    # the voice always wins: textures never sit under a word at full gain (hits keep theirs; make_sfx.py guards the rest)
    for c in out:
        if c["type"] in ("hum", "relays", "meter", "buzz", "tele", "pen", "marker", "slide", "cardslide", "cascade") \
                and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.5, 3)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
