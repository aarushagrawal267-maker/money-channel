"""Finale  (lines 73-74, 6:19.9-6:26.3, then the hold to the last frame at 6:35.6).  The money column, read top to bottom.

Chapter 6 ends ON the money column: the camera follows the team's red arrow into it and 132,175 FISCAL 2026 is written as
it lands (E(72) + 0.1 is its last key, the sheet's right edge at 55.5 % of the frame). From there:
    hold        to L(73) + 0.05: the figure's double rule (a ledger total) is drawn
    pull-back   379.9 -> 381.45 s, ONE zoom about a fixed world point ON THE SHEET'S RIGHT EDGE (12 keys, smoothstep in log
                zoom), so the column reveals itself upward: 309, 47, (161), (708), (1,045), then the whole sheet.
                Because the fixed point sits on the sheet's right edge at 55 % of the frame, nothing of the sheet ever
                crosses into the right 40 % (the end screen's area): from 379.58 s (the last 16 s) to the last frame it is
                plain desk.
    the column  the six bottom lines are re-set 1.2 x bigger during the pull-back (a Grow about the column's right edge,
                each entry's period, figure and kind together) so they read in the final frame; on "And this one was built
                on boring work" each figure swells in turn, top to bottom: red, red, red, black, black, black.
    rings       red pencil, sized for the final frame: the team row (entry 6 F) on "team", the grid of four lines (entry 4
                D) on "fewer products", the inventory shelf (entry 5 D) on "shelves"
    labels      sized as a share of the FINAL frame height: THE BOTTOM LINE above the money column (4.6 %), and a key under
                the sheet (2.9 %): NET INCOME, $ MILLIONS · ( ) IN RED = A LOSS · APPLE 10-K FILINGS (z 96, above the
                caption mask)
    hold        381.45 -> 395.58 s: a 1.0 % push about the same fixed point (the sheet's left edge moves left, its right edge
                stays at 55 %); film.fade_out = 0.6 (scene.py)
The final composition: the whole ledger sheet from 5.5 % to 55 % across and 13 % to 63 % down; the right 40 % is desk.
Sound for the whole film lives at the end of this file (the one boom, the risers into each entry).
"""
import math

import kit
from kit import Txt
from engine import PenMark

from items import Grow


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add = ctx.add
    res = doc.res()
    sl, st, sr, sb = ctx.SHEET
    sw, sh = sr - sl, sb - st

    # ---------------------------------------------------------------- the final frame
    share, left_pct, top_pct = 0.495, 0.055, 0.13
    zf = share * kit.FW / sw
    fw, fh = kit.FW / zf, 2160 / zf
    left_f, top_f = sl - left_pct * fw, st - top_pct * fh
    assert (sr - left_f) / fw < 0.56                                    # the sheet's right edge: 55 % across

    # ---------------------------------------------------------------- from chapter 6's money-column shot: hold, then pull back
    left0, top0, z0 = ctx.mc_frame
    k0 = sorted(film.cam_keys)[-1]
    assert abs(k0[0] - (E(72) + 0.1)) < 1e-6 and abs(k0[3] - z0) < 1e-9, k0
    w0, h0 = kit.FW / z0, 2160 / z0
    c0 = (left0 + w0 / 2, top0 + h0 / 2)
    cf = (left_f + fw / 2, top_f + fh / 2)
    # the fixed point: the world point that sits at the same place of the frame at both ends (it lies on the sheet's edge)
    px = (left0 * z0 - left_f * zf) / (z0 - zf)
    py = (top0 * z0 - top_f * zf) / (z0 - zf)
    assert abs(px - sr) < 400, px
    at = lambda z: (px + (c0[0] - px) * z0 / z, py + (c0[1] - py) * z0 / z)   # noqa: E731  centre at zoom z (same fixed point)
    t_go, t_arr = L(73) + 0.05, L(73) + 1.6                              # 379.91 -> 381.46
    zh = z0 * 1.012                                                      # the short hold on 132,175 is a slight push
    film.cam(t_go, *at(zh), zh, 0.05)
    film.focus(t_go, ctx.XMC + 300, ctx.entries[6].y, 3400, 0.12)
    bx, by = (sl + sr) / 2, (st + sb) / 2
    steps = 12
    for k in range(1, steps + 1):
        u = k / steps
        e = u * u * (3 - 2 * u)
        z = math.exp(math.log(zh) + (math.log(zf) - math.log(zh)) * e)
        t = t_go + (t_arr - t_go) * u
        film.cam(t, *at(z), z, 0.05 * (1 - e))
        fx_, fy_ = (ctx.XMC + 300) * (1 - e) + bx * e, ctx.entries[6].y * (1 - e) + by * e
        film.focus(t, fx_, fy_, 3400 + sw * 0.9 * e, 0.12 - 0.09 * e)
    z_end = zf * 1.010
    film.cam(film.duration, *at(z_end), z_end, 0.0)
    film.focus(film.duration, bx, by, sw * 0.9, 0.03)
    ctx.final_frame = (left_f, top_f, fw, fh, zf)
    ctx.fixed_point = (px, py)

    # ---------------------------------------------------------------- the money column, re-set bigger and read top to bottom
    t_bor = W(74, "And this")
    ax_ = ctx.XM1 - 50                                                   # scale about the column's right edge
    for ch in range(1, 7):
        e_ = ctx.entries[ch]
        yb = ctx.band_y(ch)
        pul = [(t_bor + 0.15 + 0.2 * (ch - 1), 0.10, 0.5)]
        for it in (e_.period, e_.fig, e_.kind):
            i = film.items.index(it)
            film.items[i] = Grow(it, ax_, yb, s0=1.0, s1=1.2, t0=t_go + 0.45, dur=1.0, pulses=pul)
    fig_r = ax_ + (ctx.entries[1].x - ax_) * 1.2                         # the figures' right edge once re-set (29430)

    # ---------------------------------------------------------------- red pencil rings, sized for the final frame
    pw = 0.0045 * fh
    t_team, t_few, t_shv = W(73, "team"), W(74, "fewer"), W(74, "shelves")
    fx, fy = ctx.st(6, 5)
    dx4, dy4 = ctx.st(4, 3)
    dx5, dy5 = ctx.st(5, 3)
    rings = [((fx - 60, fy - 20), 4150, 1900, t_team - 0.05, 0.5, 73),            # the team (entry 6, station F)
             ((dx4 + 330, dy4 + 110), 2900, 1650, t_few - 0.05, 0.45, 74),   # the grid of four lines (entry 4, station D)
             ((dx5 - 1150, dy5 + 60), 1900, 1450, t_shv - 0.2, 0.45, 75)]    # the inventory shelf (entry 5, station D)
    for (x, y), w, h, t, d, seed in rings:
        add(PenMark("ellipse", x, y, w, h, t_in=t, dur=d, width=pw, seed=seed, rgb=ctx.RED, z=96))

    # ---------------------------------------------------------------- labels: sized as a share of the FINAL frame height
    lab, key = 0.046 * fh, 0.029 * fh
    add(Txt("THE BOTTOM LINE", fig_r, top_f + 0.100 * fh, lab, t_bor - 0.05, align="right", track=0.05, z=96))
    add(Txt("NET INCOME, $ MILLIONS  ·  ( ) IN RED = A LOSS  ·  APPLE 10-K FILINGS", fig_r, top_f + 0.718 * fh, key, t_arr - 0.1,
            rgb=ctx.MUTE, align="right", track=0.05, z=96, max_w=sw * 0.75))

    # ---------------------------------------------------------------- sound for the whole film
    # ONE boom: chapter 5's "more than twice" (2.4x, the payoff of the hook's red "?" box), under its own impact
    film.cue("boom", W(54, "twice") + 0.1, 0.5)
    # a quiet riser into each new entry (it peaks as the margin label is held), and one under the last pull-back
    for ch in range(2, 7):
        film.cue("riser", ctx.t0(ch) - 1.45, 0.22, dur=1.1)
    film.cue("riser", t_go - 0.2, 0.2, dur=1.5)
