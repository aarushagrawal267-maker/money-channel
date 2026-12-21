"""Finale  (the pull-back after line 117, lines 118-119, then the end-screen hold to the last frame at 8:13.1).

Chapter 6 ends on station 6F at E(117) − 0.15 with its arrow pointing on along the groove. From there:
    the turn      as in every turn: the camera follows the groove to hallmark plate VI, which is struck at E(117) + 0.30
                  (KEEP PACE / MEASURE AGAINST PRICES), and holds it E + 0.55 .. E + 0.85 (zoom 0.62-0.63)
    the lift-off  from E + 0.85 to L(118) − 0.45: ONE zoom about a fixed point (log-zoom, smoothstep) up to the WHOLE coin at
                  ctx.Z_END, its centre at ctx.END_AT (30 % across, 42 % down; the coin spans 9-51 % across): the whole
                  journey (the spiral, every station, every hallmark) seen at once
    the end screen from L(118) − 0.4 (meta.json end_screen.start) NOTHING enters the right 40 % of the frame
    line 118      "Inflation never takes your money.": on "never" a dashed verdigris ring draws round the whole coin (ch1
                  A's frame round all 100 bills: it is all still there)
    line 119      "It takes what your money can do.": on "takes" a wedge of the coin's face (F.FINALE_SHARE = 3.6 %, the
                  drawer's year) turns hollow like the bills (sweeping open from 12 o'clock); after "do" −$360 is struck
                  into the raised centre boss (the hook's figure: the answer to WHO TOOK $360?)
    the hold      to the end: a slow push-in about the coin's centre (its right edge stays left of 56 %); fade-out 0.6 s
Sound for the whole film lives at the end of this file (_sound).
"""
import math

import kit
from engine import Stamp

import items as IT
from items import ACCENT, ACCENT_DEEP, R_COIN, BossMark, CoinWedge, Ring


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e117 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole coin is reached here
    t_end = L(ctx.FINALE[0]) - 0.4                                    # the end screen starts (meta.json end_screen.start)

    # ---------------------------------------------------------------- the turn onto hallmark VI
    hm = ctx.hallmarks[6]
    hm.t_in = e117 + 0.30                                             # struck as in every turn (scene.py planted it at t_final)
    px_, py_ = ctx.plate(6)
    lift = 0.08 * 2160 / 0.62                                        # the plate about 42 % down (as scene.py's turns)
    ux, uy = -px_, -py_                                              # lean a little toward the coin's centre (where we go)
    n_ = math.hypot(ux, uy); ux, uy = ux / n_, uy / n_
    c0 = (px_ + 260 * ux, py_ + 260 * uy + lift)
    film.cam(e117 + 0.55, c0[0] - 80 * ux, c0[1] - 80 * uy, 0.62, 0.0)
    film.focus(e117 + 0.55, px_, py_, 3600, 0.12)
    z0 = 0.63
    t_go = e117 + 0.85
    film.cam(t_go, c0[0], c0[1], z0, 0.0)
    film.focus(t_go, px_, py_, 3600, 0.12)

    # ---------------------------------------------------------------- the lift-off: one zoom about a fixed point
    z1 = ctx.Z_END
    c1 = ctx.CAM_END
    q = ((c0[0] * z0 - c1[0] * z1) / (z0 - z1), (c0[1] * z0 - c1[1] * z1) / (z0 - z1))   # stays put on screen
    steps = 16
    for k in range(1, steps + 1):
        u = k / steps
        e = u * u * (3 - 2 * u)
        z = math.exp(math.log(z0) + (math.log(z1) - math.log(z0)) * e)
        cx_, cy_ = q[0] + (c0[0] - q[0]) * z0 / z, q[1] + (c0[1] - q[1]) * z0 / z
        t = t_go + (t_land - t_go) * u
        film.cam(t, cx_, cy_, z, 0.0)
        film.focus(t, px_ * (1 - e), py_ * (1 - e), 3600 + (30000 - 3600) * e, 0.12 - 0.10 * e)
    assert abs(cx_ - c1[0]) < 1 and abs(cy_ - c1[1]) < 1
    # the hold: a slow push-in about the coin's centre (END_AT stays put; the coin's right edge stays left of 56 %)
    z2 = z1 * 1.015
    ex_, ey_ = ctx.END_AT
    assert ex_ + R_COIN * z2 / kit.FW < 0.56
    film.cam(film.duration, (0.5 - ex_) * kit.FW / z2, (0.5 - ey_) * 2160.0 / z2, z2, 0.0)
    film.focus(film.duration, 0, 0, 30000, 0.02)

    # ---------------------------------------------------------------- lines 118-119 over the whole coin
    t_never, t_takes = W(118, "never"), W(119, "takes")
    t_do = E(ctx.FINALE[1]) + 0.02                                  # struck just after the last word, "do" (the voice wins)
    assert t_never > t_end
    k_end = 1920.0 / kit.FW * z1                                     # screen px (1080p) per world px at the end
    film.add(Ring(0, 0, R_COIN + 520, t_never - 0.05, width=4.0 / k_end, rgb=ACCENT, dur=0.9,
                  dash=(26 / k_end, 16 / k_end), z=96))
    film.add(CoinWedge(F.FINALE_SHARE, t_takes - 0.05, dur=0.6, sfx=False))
    film.cue("snip", t_takes - 0.05, 0.25)
    film.add(BossMark(F.LOST_S, t_do, size=2500, rgb=ACCENT_DEEP))
    # the right 40 % stays plain: the ring's right edge is the right-most thing drawn
    assert ex_ + (R_COIN + 520 + 2.5 / k_end) * z2 / kit.FW < 0.60

    _sound(film, ctx, t_go, t_land, t_never, t_takes, t_do)


def _sound(film, ctx, t_go, t_land, t_never, t_takes, t_do):
    """Hand-placed cues for the whole film: the ONE boom, the turns' soft groove whooshes, the finale's riser; the
    camera's own whooshes on the narrator's words and the rubber stamps softened; the texture sounds halved under the
    voice. Restrained: the items' own cues already mark most hits (coins, stamps, strikes, bills)."""
    L, E, W = ctx.L, ctx.E, ctx.W
    speech = [(L(i) - 0.15, E(i)) for i in range(1, 120)]
    # the turns: the camera runs along the groove from the hallmark to the next medallion: one soft whoosh each
    for ch in range(1, 6):
        a_ = E(ctx.LINES[ch][1])
        film.cue("whoosh", a_ + 0.95, 0.28)
    # the finale: the groove to hallmark VI, then the lift-off (a riser that peaks as the whole coin is reached)
    film.cue("whoosh", E(117) + 0.05, 0.3)
    film.cue("riser", t_go - 0.1, 0.22, dur=t_land - t_go + 0.1)
    film.cue("shimmer", t_never, 0.22)                              # the ring round the whole coin
    # the ONE boom: −$360 struck into the centre boss just after "do" (the answer to the hook's question), and the coin rings
    film.cue("boom", t_do, 0.42)
    film.cue("coin", t_do + 0.03, 0.34)
    # coin rings: every copper medallion or disc struck on its word rings a little after the stamp (the turns' medallions a
    # little louder); the discs that strike silently (ch6 C's 2-4, the quick run on "Four") ring softly instead of stamping
    for it in film.items:
        it = getattr(it, "child", it)
        if isinstance(it, IT.Strike_) and it.oval and 0 < it.t_in < film.duration:
            film.cue("coin", it.t_in + 0.03, 0.22)
        elif isinstance(it, IT.Disc) and 0.5 < it.strike_t < film.duration:
            film.cue("coin", it.strike_t + 0.03, 0.17 if it.sfx else 0.12)
    # bill flutters: a soft paper slide when bills of a drawer or a pile turn hollow on their word (once per item and moment)
    for it in film.items:
        it = getattr(it, "child", it)
        if not isinstance(it, IT.Units) or it.kind != "bill":
            continue
        last = -9.0
        for lo, hi, tp, sty in it.paints:
            if sty == "lost" and tp > it.t_in + 0.3 and tp > 0.5 and tp - last > 1.2:
                film.cue("slide", tp, 0.2)
                last = tp
        prev = None
        for tc, nc, dc in it.counts:
            if prev is not None and nc > prev and tc > it.t_in + 0.3 and tc - last > 1.2:
                film.cue("slide", tc, 0.18)
                last = tc
            prev = nc
    # camera whooshes: on the narrator's words softer (<= 0.34), in the pauses at most 0.5
    placed = {(c["type"], round(c["t"], 2)) for c in film.sfx}
    for c in film.all_cues():
        if c["type"] == "whoosh" and ("whoosh", round(c["t"], 2)) not in placed:
            on_words = any(a_ <= c["t"] + 0.2 <= b_ for a_, b_ in speech)
            film.cue("whoosh", c["t"], min(c["gain"], 0.34 if on_words else 0.5))
    # rubber stamps (engine Stamp) at a softer level, if any
    for it in film.items:
        it = getattr(it, "child", it)
        if isinstance(it, Stamp) and it.sfx and 0 < it.t_in < film.duration:
            film.cue("stamp", it.t_in, 0.6)
    # the voice always wins: texture sounds (pencil, slide, ticks, whoosh, marker, snip) at half gain while the narrator
    # speaks (stamps, pops and impacts keep theirs: they are the hits on the words)
    for c in film.all_cues():
        if c["type"] in ("pencil", "slide", "ticks", "whoosh", "marker") and any(a_ <= c["t"] + 0.1 <= b_ for a_, b_ in speech):
            own = [h for h in film.sfx if h["type"] == c["type"] and abs(h["t"] - c["t"]) < 1e-3]
            if own:
                for h in own:
                    h["gain"] = round(h["gain"] * 0.5, 3)
            else:
                film.cue(c["type"], c["t"], round(c["gain"] * 0.5, 3), **{k: v for k, v in c.items() if k not in ("type", "t", "gain")})
