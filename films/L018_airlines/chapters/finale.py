"""Finale  (lines 79-80, 6:41-6:52).  One pull-back from chapter 6's last station to the WHOLE board, then a hold.

The final composition (it is held from about 6:44 to the last frame, with a slow drift and a short fade):
    the board (six regions, their GATE tags and titles) fills the LEFT 65 % of the frame, between 17 % and 59 % of
    its height; the end label sits above it, the film's opening number ($4.50, net profit per passenger) under it.
    THE RIGHT THIRD STAYS EMPTY BOARD on purpose: YouTube's end-screen cards go there (as they do over chapter 6's
    last station, which is laid out in the left two thirds of its frame). Do not put anything in it.
What happens: the pull-back is a zoom about one screen point (the last station stays where it is and shrinks into the
bottom-left corner of the board); a thick gold round-trip line runs under the gate titles (out along the top row,
round the right-hand end, back along the bottom row to gate 6, which sits under gate 1) with six numbered stops; on "miles" gate 3 turns gold, on "fees" gate 4, with a ring on the
station each word belongs to; on "Now you know where to look" the end label wipes in.
The small gold takeaway lines of scene.py's gate signs are NOT shown: at this zoom they would be 15 px high.
"""
import math

import kit
from kit import Coins, Num, Tag, Txt

from items import Ping, Trail


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add = ctx.add
    GOLD = ctx.GOLD
    res = doc.res()
    bl, bt, br, bb = ctx.board
    t0 = ctx.t_final

    for n in range(1, 7):                                   # the 560-px takeaway lines are unreadable from this far
        ctx.signs[n].takeaway.t_in = film.duration + 10

    # ---------------------------------------------------------------- the final frame
    zf = 0.61 * kit.FW / (br - bl)                          # the board takes 62 % of the frame width
    fw, fh = kit.FW / zf, 2160 / zf
    lab = 0.052 * fh                                        # end label type: 5.2 % of the frame height
    top = bt - lab * 0.75 - lab * 1.25                      # top of the label bar
    c1 = (bl - 0.045 * fw + fw / 2, top - 0.075 * fh + fh / 2)
    c2 = (c1[0] + 0.004 * fw, c1[1] + 0.003 * fh)           # the drift during the hold
    z2 = zf * 1.025

    # ---------------------------------------------------------------- the pull-back: a zoom about one screen point
    k0 = sorted(film.cam_keys)[-1]                          # chapter 6's last key (station F)
    c0, z0 = (k0[1], k0[2]), k0[3]
    px, py = ((c0[0] * z0 - c1[0] * zf) / (z0 - zf), (c0[1] * z0 - c1[1] * zf) / (z0 - zf))
    t_go, t_arr = t0 + 0.1, W(79, "They") + 0.25
    film.cam(t_go, c0[0], c0[1], z0, k0[4]); film.focus(t_go, ctx.st(6, 0, 1)[0] + 350, ctx.st(6, 0, 1)[1], 2000, 0.4)
    steps = 7
    for k in range(1, steps + 1):
        u = k / steps
        e = u * u * (3 - 2 * u)                             # ease in and out, in log zoom
        z = math.exp(math.log(z0) + (math.log(zf) - math.log(z0)) * e)
        t = t_go + (t_arr - t_go) * u
        film.cam(t, px + (c0[0] - px) * z0 / z, py + (c0[1] - py) * z0 / z, z, k0[4] * (1 - e))
        film.focus(t, (bl + br) / 2 * e + c0[0] * (1 - e), (bt + bb) / 2 * e + c0[1] * (1 - e), 2000 + (br - bl) * 0.9 * e, 0.4 - 0.35 * e)
    film.cam(film.duration, c2[0], c2[1], z2, 0.0)
    film.focus(film.duration, (bl + br) / 2, (bt + bb) / 2, (br - bl) * 0.9, 0.05)

    # ---------------------------------------------------------------- the round trip
    # A line under the gate titles (in the slot of the hidden takeaway lines): out along the top row, round the
    # right-hand end, back along the bottom row. Six numbered stops, one under each GATE tag, pop as the line passes.
    y1, y2 = ctx.rect(1)[1] - 400, ctx.rect(6)[1] - 400
    xr = br + 900
    t_tr, d_tr = t0 + 0.45, 2.9
    add(Trail([(bl, y1), (xr, y1), (xr, y2), (bl, y2)], t_tr, dur=d_tr, width=210, rgb=GOLD, corner=2200, z=5))
    leg = xr - bl
    total = 2 * leg + (y2 - y1)

    def t_at(dist):                                         # when the line's head is `dist` along (ease_in_out inverted)
        lo, hi = 0.0, 1.0
        for _ in range(30):
            m = (lo + hi) / 2
            if m * m * (3 - 2 * m) < dist / total:
                lo = m
            else:
                hi = m
        return t_tr + d_tr * lo

    for ch in range(1, 7):
        sx = ctx.rect(ch)[0] + 520
        dist = sx - bl if ch <= 3 else leg + (y2 - y1) + (xr - sx)
        add(Coins(sx, y1 if ch <= 3 else y2, 1, max(t_tr, t_at(dist) - 0.1), r=500, symbol=str(ch), sfx=False))

    # ---------------------------------------------------------------- the four words
    def gate_on(ch, t):
        l, tp, r, b = ctx.rect(ch)
        add(Txt(ctx.TITLES[ch], l, tp - 1050, 1500, t, rgb=GOLD, align="left", max_w=r - l))
        add(Tag(f"GATE {ch}", l, tp - 3050, 560, t, rgb=S.ink, text_rgb=kit.NAVY, align="left", sfx=False))

    t_m, t_f, t_s, t_c = W(79, "miles"), W(79, "fees"), W(79, "front"), W(79, "freight")
    gate_on(3, t_m); gate_on(4, t_f)
    pr = 1750
    add(Ping(*ctx.st(3, 1, 1), pr, t_m))                    # $8.2B from American Express
    add(Ping(*ctx.st(4, 2, 0), pr, t_f))                    # bag fees
    add(Ping(*ctx.st(4, 0, 0), pr, t_s))                    # premium cabins
    add(Ping(*ctx.st(4, 1, 0), pr, t_c))                    # fees & extras against air cargo

    # ---------------------------------------------------------------- the opening number, paid off
    assert F.PER_PAX_26 == 4.5
    by = bb + 3900
    hs = 3300
    add(Num(bl, by, hs, F.PER_PAX_26, t_arr - 0.4, dur=0.01, decimals=2, prefix="$", rgb=GOLD, align="left", sfx=False))
    hw = kit.text_width(res, "$4.50", hs, "cond", 0.03)
    add(Txt("NET PROFIT PER PASSENGER", bl + hw + 900, by - 1500, 1450, t_arr - 0.3, align="left", track=0.05))
    add(Txt("ALL THE WORLD'S AIRLINES  ·  IATA 2026 FORECAST", bl + hw + 900, by - 60, 1050, t_arr - 0.2, rgb=S.mute, align="left", track=0.06))

    # ---------------------------------------------------------------- the end label
    tag = add(Tag("HOW AIRLINES REALLY MAKE MONEY", bl, top, lab, L(80) - 0.1, rgb=GOLD, align="left"))
    tag.z = 96
    film.fade_out = 0.7                                     # hold the last frame for the end screen

    # ---------------------------------------------------------------- sound: a quiet riser into each new gate
    for ch in range(2, 7):
        film.cue("riser", ctx.t0(ch) - 1.3, 0.28, dur=1.3)
