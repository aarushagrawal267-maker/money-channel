"""Finale  (lines 84-85, 6:15-6:28).  One pull-back from the checkout (chapter 6's last station) to the WHOLE floor
plan, then a hold.

The final composition (held from about 6:19 to the last frame, with a slow drift and a 0.7 s fade):
    top strip      the membership card lying across the ENTRANCE (it pings on "charges you for the right to shop"), the
                   red end label HOW COSTCO MAKES MONEY (on "That is the whole secret"), and EXIT at the far door
    the floor plan six aisles, their red numerals, the racks brightened (ctx.plan.lift_t), and the cart's path in red:
                   out from under the card, along every aisle beside its stations, round each rack end, out at the exit
    under it       the hook paid off, AFTER the last caption has gone (it sits in the caption band, drawn above the
                   caption mask): ≈ 2¢ (operating profit per $1 of products), then ≈ 51 % (the share of operating
                   profit that is membership fees), both FISCAL 2026
All of it sits in the LEFT 65 % of the frame (the wall: 4 % to 65 % across, 13 % to 73 % down). THE RIGHT THIRD STAYS EMPTY FLOOR on purpose: YouTube's end-screen
cards go there (as they do over chapter 6's last station). Do not put anything in it.
The pull-back is a zoom about one screen point (the checkout stays where it is and shrinks into the board's top
right corner). The aisle titles (700 px) are texture at this zoom; the numerals and the path carry the picture.
"""
import math

import kit
from kit import Num, Tag, Txt

from items import MemberCard, Ping, Trail


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add = ctx.add
    RED, WHITE = ctx.RED, ctx.WHITE
    res = doc.res()
    wl, wt, wr, wb = ctx.wall
    t0 = ctx.t_final
    t_chg, t_right = W(84, "charges"), W(84, "right")

    # ---------------------------------------------------------------- the final frame
    share = 0.61                                            # the wall's share of the frame width
    zf = share * kit.FW / (wr - wl)
    fw, fh = kit.FW / zf, 2160 / zf
    cw = 4200                                               # the card at the entrance
    ch = cw / 1.586
    cyy = wt - 1000                                         # it lies across the door line
    left, top = wl - 0.042 * fw, cyy - ch / 2 - 0.055 * fh  # the final frame's top left corner
    c1 = (left + fw / 2, top + fh / 2)
    c2 = (c1[0] + 0.004 * fw, c1[1] + 0.003 * fh)           # the drift during the hold
    z2 = zf * 1.02

    # ---------------------------------------------------------------- the pull-back: a zoom about one screen point
    k0 = sorted(film.cam_keys)[-1]                          # chapter 6's last key (the checkout)
    c0, z0 = (k0[1], k0[2]), k0[3]
    px, py = ((c0[0] * z0 - c1[0] * zf) / (z0 - zf), (c0[1] * z0 - c1[1] * zf) / (z0 - zf))
    t_go, t_arr = t0 + 0.1, t_chg + 0.15
    fx, fy = ctx.st(6, 5)
    film.cam(t_go, c0[0], c0[1], z0, k0[4]); film.focus(t_go, fx, fy + 300, 2200, 0.42)
    bx, by, bw = (wl + wr) / 2, (wt + wb) / 2, wr - wl
    steps = 7
    for k in range(1, steps + 1):
        u = k / steps
        e = u * u * (3 - 2 * u)                             # ease in and out, in log zoom
        z = math.exp(math.log(z0) + (math.log(zf) - math.log(z0)) * e)
        t = t_go + (t_arr - t_go) * u
        film.cam(t, px + (c0[0] - px) * z0 / z, py + (c0[1] - py) * z0 / z, z, k0[4] * (1 - e))
        film.focus(t, bx * e + fx * (1 - e), by * e + fy * (1 - e), 2200 + bw * 0.95 * e, 0.42 - 0.38 * e)
    film.cam(film.duration, c2[0], c2[1], z2, 0.0)
    film.focus(film.duration, bx, by, bw * 0.95, 0.04)
    ctx.plan.lift_t = t0 + 0.3                              # the racks and walls brighten as the frame opens
    ctx.plan.lift = 2.3

    # ---------------------------------------------------------------- the cart's path
    # In at the entrance, down aisle 1 in the lane between its stations and the rack, round each rack end (between
    # the rack and the next aisle's sign), ... up aisle 6 and out at the exit.
    lane = 2175
    y_top, y_bot = -1090, 14560                             # where the cart rounds the rack ends
    pts = [(ctx.ax(1) + 1000, wt - 600), (ctx.ax(1) + 1000, wt + 250), (ctx.ax(1) + lane, wt + 1500)]
    for n in range(1, 7):
        x = ctx.ax(n) + lane
        if n == 6:
            pts += [(x, y_bot), (x, wt + 1500), (ctx.ax(6) + 1250, wt + 250), (ctx.ax(6) + 1250, wt - 1500)]
        elif n % 2:                                         # odd aisle: down, then across the bottom to the next aisle
            pts += [(x, y_bot), (x + ctx.AX, y_bot)]
        else:                                               # even aisle: up, then across the top
            pts += [(x, y_top), (x + ctx.AX, y_top)]
    t_tr, d_tr = t0 + 0.5, t_arr + 0.5 - (t0 + 0.5)
    add(Trail(pts, t_tr, dur=d_tr, width=290, rgb=RED, corner=1300, z=6))

    # ---------------------------------------------------------------- the top strip: the card at the entrance, the label, EXIT
    ctx.door_in.t_out = t0 + 0.2                            # the small ENTRANCE / EXIT words make room
    ctx.door_out.t_out = t0 + 0.2
    lab = 0.046 * fh                                        # end label type: 4.6 % of the frame height
    ccx = ctx.ax(1) - 550
    card = add(MemberCard(ccx, cyy, cw, t_chg - 0.25, rot=-4.0, sfx=False))
    card.z = 96
    add(Ping(ccx, cyy, 3100, t_right - 0.1, n=3, dur=1.1, rgb=WHITE, hold=False, z=97))
    tag = add(Tag("HOW COSTCO MAKES MONEY", ccx + cw / 2 + 700, cyy - lab * 0.625 - 250, lab, L(85) - 0.1, rgb=RED, align="left"))
    tag.z = 96
    ex = add(Txt("EXIT", ctx.ax(6) - 700, wt - 520, 1500, t0 + 1.2, rgb=S.mute, track=0.12))
    ex.z = 96

    # ---------------------------------------------------------------- the hook, paid off: under the board, once the captions are gone
    assert round(F.merch_margin * 100) == 2 and round(F.fee_share_op * 100) == 51
    hs, ls = 0.066 * fh, 0.027 * fh
    yb = top + 0.865 * fh                                   # baseline: 86.5 % down the final frame
    t_p1, t_p2 = E(85) + 0.45, E(85) + 1.25
    n0 = len(film.items)
    n2 = add(Num(wl, yb, hs, 2, t_p1, dur=0.01, prefix="≈ ", suffix="¢", align="left", hit=0.3))
    x2 = wl + n2.width(res) + ls * 0.6
    add(Txt("OPERATING PROFIT", x2, yb - ls * 1.25, ls, t_p1 + 0.15, align="left", track=0.05))
    l2 = add(Txt("PER $1 OF PRODUCTS", x2, yb, ls, t_p1 + 0.25, rgb=S.mute, align="left", track=0.05))
    x3 = x2 + l2.width(res) + ls * 1.7
    n51 = add(Num(x3, yb, hs, F.fee_share_op * 100, t_p2, dur=0.01, prefix="≈ ", suffix="%", rgb=RED, align="left", hit=0.3))
    x4 = x3 + n51.width(res) + ls * 0.6
    add(Txt("OF OPERATING PROFIT:", x4, yb - ls * 1.25, ls, t_p2 + 0.15, align="left", track=0.05))
    add(Txt(f"MEMBERSHIP FEES  ·  {F.FY}", x4, yb, ls, t_p2 + 0.25, rgb=S.mute, align="left", track=0.05))
    for it in film.items[n0:]:
        it.z = 96                                           # above the caption mask (CaptionBand, z 95)
    film.fade_out = 0.7                                     # hold the last frame for the end screen

    # ---------------------------------------------------------------- sound: a quiet riser into each new aisle
    for ch in range(2, 7):
        film.cue("riser", ctx.t0(ch) - 1.3, 0.28, dur=1.3)
