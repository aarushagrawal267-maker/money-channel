"""Finale  (lines 79-80, 6:15.2-6:23.5, then the hold to the last frame at 6:31.1).  The whole hill, the four numbers.

Chapter 6 ends ON its payoff sign (WHICH LEVER WINS · TIME, planted at E(78) + 0.1 = ctx.t_final) with the end screen's
fixed point ctx.P_END (right of every drawn thing) at 59 % across (`ctx.end_at`). From there:
    hold        to L(79) + 0.05: a slight pull on the sign (the snowball rolls in above it and stops)
    pull-back   ONE zoom about P_END (P_END stays at 59 % across in every key; 14 keys, smoothstep in log zoom) to the whole
                hill from 3 % to 59 % across, its top at 19 % down: nothing ever enters the right 40 % (the end screen)
    the signs   the six PAYOFF signs are re-set bigger during the pull-back (`ReSign`: 2.0 x the height, 6000 wide,
                anchored at their outer edge, between the tracks) and their text cross-fades to a short form that reads
                from far away, zig-zag top to bottom: $76K VS $31K · 2× IN = 2× OUT · +$160K · −$391K · −$58K · TIME
    the row     on "Four numbers" the four numbers drop in above the hill, sized as a share of the FINAL frame (8.5 % of
                its height): 1 AMOUNT · 2 RATE · 3 TIME · 4 LEAKS (ch1 D / ch4 A / ch6 D's signs, big)
    line 80     on "time" an orange ring round TIME (sized for the final frame); the other three sink back; the hill's
                TIME signs swell (ch4's lever sign, the −$391K and TIME payoffs)
    hold        to the end: a 1.2 % push about P_END; film.fade_out = 0.6 (scene.py)
Sound for the whole film lives at the end of this file (the one boom, the rolls, risers).
"""
import math

import kit
from engine import PenMark

from items import Grow, ReSign, Sign


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    at, PX = ctx.end_at, ctx.end_px
    px, py = ctx.P_END
    bl, bt, br, bb = ctx.BOARD

    # ---------------------------------------------------------------- the final frame
    left_pct, top_pct = 0.03, 0.19
    zf = (PX - left_pct) * kit.FW / (px - bl)                        # the board from 3 % to 59 % across
    fyf = top_pct + (py - bt) * zf / 2160                            # P_END's height in the final frame
    fw, fh = kit.FW / zf, 2160 / zf
    left_f, top_f = px - PX * fw, py - fyf * fh
    assert (bb - top_f) / fh < 0.72, (bb - top_f) / fh                # the hill stays above the caption band
    ctx.final_frame = (left_f, top_f, fw, fh, zf)

    # ---------------------------------------------------------------- camera: hold on the sign, then ONE zoom about P_END
    t_fin, zc, fyc = ctx.end_cam
    assert abs(t_fin - (E(78) + 0.1)) < 1e-6
    z0 = zc / 1.015
    t_go, t_arr = L(79) + 0.05, L(79) + 1.85                         # 375.30 -> 377.10
    film.cam(t_go, *at(z0, fyc), z0, 0.0)
    film.focus(t_go, ctx.XZR, py, 4200, 0.1)
    steps = 14
    for k in range(1, steps + 1):
        u = k / steps
        e = u * u * (3 - 2 * u)
        z = math.exp(math.log(z0) + (math.log(zf) - math.log(z0)) * e)
        fy_ = fyc + (fyf - fyc) * e
        t = t_go + (t_arr - t_go) * u
        film.cam(t, *at(z, fy_), z, 0.0)
        cxf, cyf = (bl + br) / 2, (bt + bb) / 2
        film.focus(t, ctx.XZR * (1 - e) + cxf * e, py * (1 - e) + cyf * e, 4200 + (br - bl) * 0.9 * e, 0.1 - 0.07 * e)
    z_end = zf * 1.012
    film.cam(film.duration, *at(z_end, fyf), z_end, 0.0)
    film.focus(film.duration, (bl + br) / 2, (bt + bb) / 2, (br - bl) * 0.9, 0.03)

    # ---------------------------------------------------------------- the payoff signs re-set bigger (they read from far away)
    t_time80 = W(80, "time")
    H1, W1 = 2.0 * 1300, 6000.0
    for ch in range(1, 7):
        src = ctx.payoffs[ch]
        left = src.x < 0
        x_edge = src.x - src.w / 2 if left else src.x + src.w / 2   # anchored at the sign's outer edge
        x1 = x_edge + W1 / 2 if left else x_edge - W1 / 2
        y1 = src.y + (350 if ch == 6 else 100)                      # between the track above and the one below (6: under the ball)
        kick, fig = F.PAYOFF_BIG[ch]
        pulses = [(t_time80 + 0.25 + 0.2 * (ch == 6), 0.06, 0.55)] if ch in (4, 6) else []
        rs = ReSign(src, x1, y1, W1, H1, t_go + 0.3 + 0.08 * (6 - ch), dur=1.3, kicker=kick, figure=fig, ks=(0.25, 0.30, 0.44),
                    pulses=pulses, z=96)                            # above the stations it overlaps
        film.items[film.items.index(src)] = rs
    # the hill's own TIME lever sign swells too on line 80
    s4 = ctx.signs[4]
    film.items[film.items.index(s4)] = Grow(s4, s4.x, s4.y, 1.0, 1.0, t0=0.0, dur=0.1, pulses=[(t_time80 + 0.1, 0.07, 0.55)])

    # ---------------------------------------------------------------- the four numbers, above the hill (sized for the final frame)
    t_four = W(79, "Four")
    t_only = W(80, "only")
    Hs = 0.085 * fh
    row_l, row_r = left_f + 0.03 * fw, left_f + 0.575 * fw
    Ws = (row_r - row_l) / (4 + 3 * 0.1)
    gap = 0.1 * Ws
    ys = top_f + 0.12 * fh
    names = ("AMOUNT", "RATE", "TIME", "LEAKS")
    big = []
    for k in range(4):
        xk = row_l + Ws / 2 + k * (Ws + gap)
        tk = t_four - 0.05 + 0.16 * k
        big.append(ctx.add(Sign(xk, ys, Ws, Hs, tk, num=k + 1, title=names[k], ks=(0.15, 0.42, 0.27), z=96, sfx=False,
                                dim=(t_only - 0.1, 0.32, 0.5) if k != 2 else None)))
        film.cue("impact" if k == 0 else "pop", tk + 0.05, 0.35 if k == 0 else 0.3)
    assert big[-1].x + Ws / 2 < left_f + 0.58 * fw                  # the row ends left of the end-screen area
    tx = big[2].x
    film.add(PenMark("ellipse", tx, ys + 0.004 * fh, Ws * 1.14, Hs * 1.35, t_in=t_time80 + 0.05, dur=0.5, width=0.0055 * fh, seed=81,
                     rgb=ctx.ORANGE, z=97))

    # ---------------------------------------------------------------- sound for the whole film (items cue their own hits)
    _sound(film, ctx)


def _sound(film, ctx):
    """Hand-placed cues: the ONE boom, the snowballs rolling (Lane / Run / FadeTrack make no sound of their own), the turns,
    the riser under the last pull-back. Restrained: the items' own cues already mark most hits."""
    L, E, W = ctx.L, ctx.E, ctx.W
    # ONE boom: chapter 4 E's −$391K (ten years late), the film's biggest reveal; under it the impact of the figure
    film.cue("boom", W(50, "four hundred") + 0.02, 0.5)
    film.cue("impact", W(50, "four hundred") + 0.02, 0.35)
    # "Time wins" (ch6 B): a low impact, not a second boom
    film.cue("impact", W(72, "Time") + 0.02, 0.4)
    # snowballs rolling: a soft slide of snow under each roll
    rolls = [(W(8, "compound") - 1.0, 1.6),                         # ch1 D: the ball rolls in
             (W(28, "whatever"), 1.4),                               # ch2 F: it gathers the deposit piles
             (W(47, "start") - 0.05, 1.5), (W(48, "start") - 0.05, 1.3), (W(48, "start", nth=1) - 0.05, 1.3),   # ch4 D's lanes
             (W(55, "compounds") - 1.2, 2.3),                        # ch5 A: the ball rolls left and melts
             (W(75, "time") + 0.15, 2.5)]                            # ch6 D: the years behind it melt
    for t, _d in rolls:                                             # (slide is 1.4 s long; it has no dur)
        film.cue("slide", t, 0.22)
    # the camera's own whooshes (fast moves: the whips, the turns): those that land on the narrator's words are re-placed by
    # hand at the same time, softer (an automatic whoosh within 0.15 s of a hand-placed one is dropped)
    speech = [(L(i) - 0.15, E(i)) for i in range(1, 81)]
    for c in film.all_cues():
        if c["type"] == "whoosh" and any(a_ <= c["t"] + 0.2 <= b_ for a_, b_ in speech):
            film.cue("whoosh", c["t"], min(c["gain"], 0.38))
    # rubber stamps cue themselves at full gain: softer, under the voice
    import engine
    for it in film.items:
        if isinstance(it, engine.Stamp) and it.sfx and 0 < it.t_in < film.duration:
            film.cue("stamp", it.t_in, 0.6)
    # the last pull-back over the whole hill
    film.cue("riser", L(79) + 0.05 - 0.2, 0.2, dur=1.6)
