"""Finale  (lines 90-91, 6:30.5-6:36.9, then a 9.5 s hold to 6:46.4).  One pull-back from chapter 6's last station (the
principles card, lane 6) to the WHOLE stadium plan, then a held, slowly drifting frame for the end screen.

The final composition (arrives about 391.6 s, held to the last frame, `film.fade_out` = 0.7):
    above the board  the end label: WHY THE PROS LOSE:  + a white tag COSTS, EVERY YEAR (on "costs")
    the stand        92.6% TRAILED THE S&P 500 near the finish (lands as the field finishes, on "jobs")
    the track        six lanes, their numerals, START and FINISH brightened (ctx.track.lift_t); the stations' content
                     dimmed (a Shade per lane) so the race reads: the hook's race at stadium scale, 100 runner dots in
                     the free strips of all six lanes against the green pacer (one line across every lane, a dot in front
                     of the stand); at the end the pacer stands on the FINISH line, 93 dots behind it (dimmed), 7 past it
    under the board  the key: ONE DOT = ONE FUND IN 100 (ILLUSTRATION) and the source and period of 92.6%
Everything sits in the LEFT 60 % of the frame (the board: 3.5 % to 55.5 % across, 14 % to 69 % down). THE RIGHT 40 % STAYS
BLANK BLUEPRINT on purpose: YouTube's end-screen cards go there during the last 16 s. Do not put anything in it.
"""
import math

import kit
from kit import Num, Shade, Tag, Txt

from items import FinalField


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add = ctx.add
    WHITE, GREEN = ctx.WHITE, ctx.GREEN
    res = doc.res()
    bl, bt, br, bb = ctx.board
    bw, bh = br - bl, bb - bt
    t_lose, t_jobs, t_costs = W(90, "lose"), W(90, "jobs"), W(91, "costs")

    # ---------------------------------------------------------------- the final frame
    share = 0.52                                            # the board's share of the frame width
    zf = share * kit.FW / bw
    fw, fh = kit.FW / zf, 2160 / zf
    left, top = bl - 0.035 * fw, bt - 0.142 * fh            # the final frame's top left corner
    c1 = (left + fw / 2, top + fh / 2)
    c2 = (c1[0] + 0.003 * fw, c1[1] + 0.002 * fh)           # the drift during the hold (the board moves left and up a hair)
    z2 = zf * 1.012

    # ---------------------------------------------------------------- the pull-back: a zoom about one screen point
    k0 = sorted(film.cam_keys)[-1]                          # chapter 6's last key (E(89) + 0.1, station F)
    assert abs(k0[0] - (E(89) + 0.1)) < 1e-6, k0
    c0, z0 = (k0[1], k0[2]), k0[3]
    px, py = ((c0[0] * z0 - c1[0] * zf) / (z0 - zf), (c0[1] * z0 - c1[1] * zf) / (z0 - zf))
    t_go, t_arr = k0[0], E(89) + 1.55                       # 390.17 -> 391.62
    fx, fy = ctx.st(6, 5)
    bx, by = (bl + br) / 2, (bt + bb) / 2
    steps = 7
    for k in range(1, steps + 1):
        u = k / steps
        e = u * u * (3 - 2 * u)                             # ease in and out, in log zoom
        z = math.exp(math.log(z0) + (math.log(zf) - math.log(z0)) * e)
        t = t_go + (t_arr - t_go) * u
        film.cam(t, px + (c0[0] - px) * z0 / z, py + (c0[1] - py) * z0 / z, z, k0[4] * (1 - e))
        film.focus(t, bx * e + fx * (1 - e), by * e + fy * (1 - e), 2400 + bw * 0.95 * e, 0.40 - 0.36 * e)
    film.cam(film.duration, c2[0], c2[1], z2, 0.0)
    film.focus(film.duration, bx, by, bw * 0.95, 0.04)
    ctx.track.lift_t = t_go + 0.3                           # the lane lines, START and FINISH brighten as the frame opens
    ctx.track.lift = 2.1

    # ---------------------------------------------------------------- the stations step back (dimmed) so the race reads
    for ch in range(1, 7):
        y = ctx.lane_y(ch)
        add(Shade(-ctx.SW / 2 - 150, y - 860, ctx.col_x(ctx.NST - 1) + ctx.SW / 2 + 150, y + 860, t_go + 0.35, strength=0.5, blur=160))

    # ---------------------------------------------------------------- the race of 100, the whole straight, all six lanes
    assert round(F.under20 * 100) == 93
    strips = []
    for ch in range(1, 7):
        y = ctx.lane_y(ch)
        strips += [y - 1210, y + 1180]                      # the free strips between the stations and the lane lines
    t_run0, t_run1 = L(90) + 0.25, t_jobs
    field = add(FinalField(ctx.XS, ctx.XF, strips, t_run0, t_run1, n=100, behind=93, r=230, jit=35, seed=29, t_dim=t_run1 + 0.1,
                           dim=0.55, pacer_y=ctx.Y_TOP - 600, line=(ctx.Y_TOP - 600, ctx.Y_BOT), t_in=t_run0 - 0.2,
                           behind_x=(ctx.XS + 0.40 * (ctx.XF - ctx.XS), ctx.XF - 520), ahead_x=(ctx.XF + 700, ctx.XF + 1450)))
    assert int((~field.isb).sum()) == 7 and all(field.end[~field.isb] > ctx.XF) and all(field.end[field.isb] < ctx.XF)

    # ---------------------------------------------------------------- labels: sized as a share of the FINAL frame height
    n0 = len(film.items)
    big, lab, key = 0.051 * fh, 0.036 * fh, 0.030 * fh      # world sizes: 5.1 %, 3.6 %, 3.0 % of the frame height
    # above the board: the end label (the question, then the answer on "costs")
    yb = top + 0.110 * fh
    q = "WHY THE PROS LOSE:"
    add(Txt(q, bl, yb, big, t_lose - 0.1, align="left", track=0.04))
    qx = bl + kit.text_width(res, q, big, "cond", 0.04) + 0.45 * big
    add(Tag("COSTS, EVERY YEAR", qx, yb - big * 0.72 / 2 - big * 0.78 * 1.25 / 2, big * 0.78, t_costs - 0.1, rgb=WHITE, align="left"))
    # the stand: the hook's figure, paid off as the field finishes
    ys = ctx.STAND[1] - 400
    words = "OF LARGE-CAP US FUNDS TRAILED THE S&P 500"
    w_words = kit.text_width(res, words, lab, "cond", 0.05)
    n926 = Num(0, ys, big * 1.2, F.LC_UNDER["20 yrs"], t_jobs + 0.05, dur=0.01, start=F.LC_UNDER["20 yrs"], decimals=1, suffix="%",
               align="left", hit=0.45)
    x926 = ctx.XF - 500 - w_words - 0.4 * lab - n926.width(res)
    n926.x = x926
    add(n926)
    add(Txt(words, x926 + n926.width(res) + 0.4 * lab, ys, lab, t_jobs + 0.25, align="left", track=0.05))
    # under the board: the key and the source of the race (on screen while the race runs)
    yk = top + 0.733 * fh
    add(Txt(f"ONE DOT = ONE FUND IN 100 · ILLUSTRATION  ·  S&P DJI SPIVA, {F.L20Y}", bl, yk, key, t_go + 0.9, rgb=S.mute,
            align="left", track=0.04, max_w=bw))
    for it in film.items[n0:]:
        it.z = 96                                           # above the caption mask (CaptionBand, z 95) and the Shades (90)
    film.fade_out = 0.7                                     # hold the last frame for the end screen

    # ---------------------------------------------------------------- sound (the whole film): a quiet riser into each new lane,
    # and the film's ONE boom: chapter 5's "Zero." (0 of 164 top-quarter funds stayed there), under its own impact
    for ch in range(2, 7):
        film.cue("riser", ctx.t0(ch) - 1.3, 0.25, dur=1.3)
    film.cue("boom", W(64, "Zero"), 0.5)
    ctx.final_frame = (left, top, fw, fh, zf)
