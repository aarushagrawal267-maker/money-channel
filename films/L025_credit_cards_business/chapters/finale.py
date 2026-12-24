"""Finale  (the turn onto U6 after line 107, the lift-off, lines 108-109, then the end-screen hold to the last frame at 7:01.7).

Chapter 6 ends on station 6F at E(107) − 0.15 with its arrow pointing up the bus. From there:
    the turn      as in every turn: the camera follows the bus up to U6, whose payoff is etched at E(107) + 0.30
                  (VI · THE BOTTOM LINE / PAY IN FULL / BE THE CHEAPEST CUSTOMER), and holds it E + 0.55 .. E + 0.85
    the lift-off  from E + 0.85 to L(108) − 0.45: ONE zoom about a fixed point (log zoom, smoothstep) up to the WHOLE BOARD at
                  ctx.Z_END, its centre at ctx.END_AT (30.5 % across, 39 % down; it spans about 6-55 % across): the whole
                  meander lit blue, the journey of one tap
    the end screen from L(108) − 0.4 (meta.json end_screen.start) NOTHING enters the right 40 % of the frame
    line 108      "This business makes the most from people who pay late and carry balances.": a train of gold pads runs the
                  whole bus from J1 to U6 (the money's path) from "business"; on "late" chapter IV's fee stations (4E, 4F:
                  the fees, late fees by score) light up blue, on "carry" its interest stations (4C, 4D: the rate, the
                  interest) too: where the business makes the most
    line 109      "Be the customer it makes the least from.": on "least" chapter IV's glow goes out and 6F (the four habits)
                  and U6 (PAY IN FULL) light instead
    the hold      to the end: a slow push-in about the board's centre (its right edge stays left of 57 %); fade-out 0.6 s
Sound for the whole film lives at the end of this file (_sound): this board's own sounds (make_sfx.py: 'blip' soft electronic
ticks for message beads, 'clink' / 'clinks' gold pads, 'chirp' a card tap, 'relay' clicks in the turns).
"""
import math

import kit
from kit import Txt

import items as IT
from items import CHIP_H, CHIP_W, ZONE_H, ZONE_W, BusRun, ZoneGlow


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e107 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole board is reached here
    t_end = L(ctx.FINALE[0]) - 0.4                                    # the end screen starts (meta.json end_screen.start)

    # ---------------------------------------------------------------- the turn onto U6 (etched as in every turn)
    mk = ctx.marks[6]
    old = mk.t_in
    mk.t_in = mk.etch.t_in = e107 + 0.30                              # scene.py planted it at t_final; the shakes move too
    film.shakes = [s for s in film.shakes if abs(s[0] - (old + 0.03)) > 1e-6 and abs(s[0] - (old + 0.04)) > 1e-6]
    for it in (mk, mk.etch):
        for sh in it.shakes():
            film.shake(*sh)
    ux, uy = ctx.uchip(6)
    lift = 0.08 * 2160 / 0.62                                         # the chip about 42 % down (as scene.py's turns)
    dxc, dyc = ctx.B_CX - ux, ctx.B_CY - uy                           # lean a little toward the board's centre (where we go)
    n_ = math.hypot(dxc, dyc); dxc, dyc = dxc / n_, dyc / n_
    c0 = (ux + 200 * dxc, uy + 200 * dyc + lift)
    film.cam(e107 + 0.55, c0[0] - 70 * dxc, c0[1] - 70 * dyc, 0.62, 0.0)
    film.focus(e107 + 0.55, ux, uy, 3600, 0.12)
    z0 = 0.63
    t_go = e107 + 0.85
    film.cam(t_go, c0[0], c0[1], z0, 0.0)
    film.focus(t_go, ux, uy, 3600, 0.12)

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
        film.focus(t, ux + (ctx.B_CX - ux) * e, uy + (ctx.B_CY - uy) * e, 3600 + (40000 - 3600) * e, 0.12 - 0.10 * e)
    assert abs(cx_ - c1[0]) < 1 and abs(cy_ - c1[1]) < 1
    # the hold: a slow push-in about the board's centre (END_AT stays put; the board's right edge stays left of 57 %)
    z2 = z1 * 1.012
    ex_, ey_ = ctx.END_AT
    l_, t_, r_, b_ = ctx.BOARD
    assert ex_ + (r_ - ctx.B_CX) * z2 / kit.FW < 0.57
    film.cam(film.duration, ctx.B_CX + (0.5 - ex_) * kit.FW / z2, ctx.B_CY + (0.5 - ey_) * 2160.0 / z2, z2, 0.0)
    film.focus(film.duration, ctx.B_CX, ctx.B_CY, 40000, 0.02)

    # ---------------------------------------------------------------- lines 108-109 over the whole board
    t_bus, t_late, t_carry = W(108, "business"), W(108, "late"), W(108, "carry")
    t_least = W(109, "least")
    assert t_bus > t_end
    board = ctx.board
    s_end = board.cum[-1]
    film.add(BusRun(board, 0.0, s_end, t_bus - 0.05, 2.6, n=14, size=640, spacing=2600))
    pad_ = 260
    zw, zh = ZONE_W + 2 * pad_, ZONE_H + 2 * pad_
    st = ctx.st
    fees = [(*st(4, 4), zw, zh), (*st(4, 5), zw, zh)]                 # 4E the fees, 4F late fees by credit score
    intr = [(*st(4, 2), zw, zh), (*st(4, 3), zw, zh)]                 # 4C the rate and balances, 4D the interest
    film.add(ZoneGlow(fees, t_late - 0.05, t_out=t_least, width=150))
    film.add(ZoneGlow(intr, t_carry - 0.05, t_out=t_least, width=150))
    habits = [(*st(6, 5), zw, zh), (*ctx.uchip(6), CHIP_W + 2 * pad_, CHIP_H + 2 * pad_)]
    film.add(ZoneGlow(habits, t_least - 0.03, width=150))
    # the right 40 % stays plain: the right-most thing drawn is the board's edge (and its shadow), left of 57 %
    k_end = kit.FW / 3840.0 * z2 / kit.FW                             # (frame width fraction per world px) at the end
    for (x_, y_, w_, h_) in fees + intr + habits:
        assert ex_ + (x_ + w_ / 2 + 400 - ctx.B_CX) * z2 / kit.FW < 0.58, x_

    # after the last word: U6's payoff re-set under the board, big enough to read on a phone (the board's own etching is too
    # small from this far): PAY IN FULL · BE THE CHEAPEST CUSTOMER, left-aligned with the board, above the captions' band
    t_pay = E(ctx.FINALE[1]) + 0.25
    kick, line1, line2 = F.PAYOFF[6]
    yb_ = ctx.B_CY + (0.762 - ey_) * 2160.0 / z2                      # baseline at 76 % of the height (captions: 84-92 %)
    size_ = 1500.0                                                    # about 30 px cap height at 1080p
    x_l = l_ + 700
    film.add(Txt(line1, x_l, yb_, size_, t_pay, rgb=IT.INK, align="left", track=0.05, z=96))
    sep = "  ·  "
    res = doc.res()
    w1 = kit.text_width(res, line1 + sep, size_, "cond", 0.05)
    film.add(Txt(line2, x_l + w1, yb_, size_, t_pay + 0.15, rgb=IT.ACCENT, align="left", track=0.05, z=96))
    film.add(Txt("·", x_l + kit.text_width(res, line1 + "  ", size_, "cond", 0.05), yb_, size_, t_pay, rgb=IT.MUTE,
                 align="left", z=96))
    x_r = x_l + w1 + kit.text_width(res, line2, size_, "cond", 0.05)
    assert ex_ + (x_r - ctx.B_CX) * z2 / kit.FW < 0.57, (x_r - ctx.B_CX) * z2 / kit.FW + ex_
    assert 0.725 < ey_ + (yb_ - size_ * 0.72 - ctx.B_CY) * z2 / 2160 and ey_ + (b_ - ctx.B_CY) * z2 / 2160 < 0.72
    ctx.t_payoff_line = t_pay

    _sound(film, ctx, t_go, t_land, t_bus, t_late, t_carry, t_least)


def _sound(film, ctx, t_go, t_land, t_bus, t_late, t_carry, t_least):
    """The whole film's effects, restrained: the items' own cues, re-voiced for this board (gold pads clink instead of
    ticking, PayCard taps chirp), soft electronic blips for some message beads, a relay click in every turn, a riser
    under the lift-off and the film's ONE boom on U6's payoff; camera whooshes softened; texture sounds halved while the
    narrator speaks. The voice always wins. Builds the final cue list itself (film.sfx) and turns the automatic cues off,
    so render.py --cues writes exactly this list."""
    L, E, W = ctx.L, ctx.E, ctx.W
    speech = [(L(i) - 0.12, E(i)) for i in range(1, 110)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    cues = [dict(c) for c in film.all_cues()]                         # the items' own cues + whooshes, as the engine sees them
    out = []
    # 1. re-voice the items' cues
    card_chips = [it.chip_xy() for it in film.items if isinstance(it, IT.PayCard)]
    pings = {round(it.t_in, 3): (it.x, it.y) for it in film.items if isinstance(it, IT.Ping)}
    # pad fills that only lay out dashed slots or dim pads make no sound (only gold, blue or hollow pads arriving do)
    loud = {round(f[0], 3) for it in film.items if isinstance(it, IT.PadGrid) for f in it.fills
            if f[3] in ("gold", "lit", "hollow")}
    cues = [c for c in cues if not (c["type"] in ("tick", "ticks") and round(c["t"], 3) not in loud
                                    and not any(abs(c["t"] - t_) < 0.15 for t_ in loud))]
    for c in cues:
        k, t = c["type"], c["t"]
        if k == "ticks":                                              # a PadGrid fill of many pads: a run of gold clinks
            c["type"], c["gain"] = "clinks", 0.28
        elif k == "tick":
            c["type"], c["gain"] = "clink", 0.3
        elif k == "pop" and round(t, 3) in pings:
            px, py = pings[round(t, 3)]
            if any(math.hypot(px - cx, py - cy) < 30 for cx, cy in card_chips):
                c["type"], c["gain"], c["t"] = "chirp", 0.3, round(t + 0.15, 3)   # a card's chip pinged: the reader answers
        elif k == "whoosh":                                           # a whoosh lasts 0.55 s: softer if any word falls in it
            c["gain"] = min(c["gain"], 0.22 if any(on_words(t + d) for d in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5)) else 0.45)
        elif k == "clink":
            c["gain"] = min(c["gain"], 0.22 if on_words(t) else 0.3)
        elif k == "stamp":
            c["gain"] = min(c["gain"], 0.55)
        out.append(c)
    # 2. the taps the voice names, where no card chip pings: chirps (line 6 "tap your card", line 17 "When you tap")
    for t in (W(6, "tap"), W(17, "tap")):
        if not any(c["type"] == "chirp" and abs(c["t"] - t) < 0.3 for c in out):
            out.append({"type": "chirp", "t": round(t + 0.15, 3), "gain": 0.26})
    # 3. message beads and money on the traces: one soft blip (blue bead) or clink (gold) per wire, on its first pulse after
    #    the wire is laid out; never two within 0.45 s of each other or of another hit
    last = -9.0
    hits = sorted(c["t"] for c in out if c["type"] in ("pop", "stamp", "clink", "clinks", "chirp"))
    for it in sorted((i for i in film.items if isinstance(i, IT.Wire) and i.pulses), key=lambda i: i.pulses[0][0]):
        t0 = it.pulses[0][0]
        if t0 < 0.5 or t0 < it.t_in + 0.2 or t0 - last < 0.45 or any(abs(h - t0) < 0.3 for h in hits):
            continue
        kind, g = ("clink", 0.2) if it.gold else ("blip", 0.22)
        out.append({"type": kind, "t": round(t0, 3), "gain": g})
        last = t0
    # 4. the turns: a relay clicks as the signal leaves each U chip along the turn row, and as the next J header's LED lights
    for ch in range(1, 6):
        a_, b_ = E(ctx.LINES[ch][1]), L(ctx.LINES[ch + 1][0])
        out.append({"type": "relay", "t": round(a_ + 0.86, 3), "gain": 0.4})
        out = [c for c in out if not (c["type"] == "pop" and abs(c["t"] - (b_ - 0.30)) < 0.02)]
        out.append({"type": "relay", "t": round(b_ - 0.30, 3), "gain": 0.36})
    # 5. the finale: the ONE boom on U6's payoff (in the pause after line 107), a relay as the camera lifts off, a riser that
    #    peaks as the whole board is reached, a soft shimmer as the gold runs the bus, blips as the zones light
    e107 = E(ctx.LINES[6][1])
    out.append({"type": "boom", "t": round(e107 + 0.30, 3), "gain": 0.4})
    out.append({"type": "relay", "t": round(t_go, 3), "gain": 0.36})
    out.append({"type": "riser", "t": round(t_go - 0.05, 3), "gain": 0.2, "dur": round(t_land - t_go + 0.05, 3)})
    out.append({"type": "shimmer", "t": round(t_bus, 3), "gain": 0.14})
    for t in (t_late, t_carry, t_least):
        out.append({"type": "blip", "t": round(t - 0.05, 3), "gain": 0.2})
    out.append({"type": "chirp", "t": round(ctx.t_payoff_line, 3), "gain": 0.16})
    # 6. a chirp (the reader answering a tap) goes in the first gap after its word, so it never sits on a syllable
    import json, pathlib
    wj = json.loads((pathlib.Path(__file__).resolve().parents[1] / "audio" / "words.json").read_text())["lines"]
    spans = sorted((a, b) for ws in wj.values() for a, b in ws)
    for c in out:
        if c["type"] != "chirp":
            continue
        t = c["t"] - 0.15
        for (a, b), (a2, _) in zip(spans, spans[1:] + [(1e9, 0)]):
            if b >= t - 0.05 and a2 - b >= 0.1:
                c["t"] = round(b + 0.01, 3)
                break
    # 7. the voice always wins: texture sounds at half gain while the narrator speaks (hits keep theirs)
    for c in out:
        if c["type"] in ("pencil", "slide", "clinks", "whoosh", "marker") and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.5, 3)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
