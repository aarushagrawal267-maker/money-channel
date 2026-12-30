"""Chapter 4  IV · WHAT RESEARCHERS SAY NOW  (lines 59-71: Morningstar's yearly estimate since 2021, each dated by its
PUBLICATION month: 3.3% / 3.8 / 4.0 / 3.7 / 3.9, and 4.1% (published 8 Dec 2026, a record, as reported by Bloomberg); why it
moves (bond yields up -> up; shares expensive -> down); what it assumes (30 years, 9 in 10, about 40% in shares; taxes and
fees NOT included; 1% fees cut Dec 2025's 3.9% to 3.4%); 35 years -> 3.5% (Dec 2025); Bengen now 4.7% (Money.com, 15 Aug
2025); beyond the US: 4% safe in only 4 of 17 developed markets (Pfau, Dec 2010; India not in the sample)).
Shelf 4 (y = 9,000), travelled RIGHT -> LEFT: stations 4A..4F at x = 27,000, 21,600 ... 0.

Stations (ctx.st(4, k), k = 0..5 in visiting order):
    A k=0  lines 59-61  MORNINGSTAR'S YEARLY ESTIMATE: six empty measuring tubes on ONE 0-5% scale (never from 3%), a dashed
                        line at 4% (Bengen 1994); the publication labels appear on "every year" (2021 / 2022 / NOV 2023 /
                        DEC 2024 / DEC 2025; 2021-22 months are second-hand: the year only, "as cited in the 2023-25
                        reports"); each tube fills and its figure lands ("?.?%" until then) on its word: 3.3 / 3.8 / 4.0 / 3.7
                        / 3.9 in line 60; DEC 2026 on "December", 4.1% on "one", A RECORD on "record" (ringed, pinged).
    B k=1  lines 62-63  WHY THE ESTIMATE MOVES: a seesaw (an oak plank on a brass fulcrum) with the estimate's tube at its
                        right end; a brass weight YIELDS drops onto the left end on "yields" and the tube rises (BOND YIELDS UP
                        · US 10-YEAR TREASURY 4.15% TO 5.01% · START OF 2026 TO 4 DEC 2026 · VIA BLOOMBERG; NOV 2023: UP TO
                        4.0%); THE ESTIMATE: UP on "rise"; a weight SHARES drops beside the tube on "shares" and it sinks
                        (SHARES EXPENSIVE; DEC 2024: DOWN TO 3.7%); DOWN on "fall". A picture, not a model.
    C k=2  lines 64-66  WHAT THE ESTIMATE ASSUMES: four brass tags on hooks, a '?' each until their word: 30 YEARS ("thirty"),
                        9 IN 10 TRIALS PASS ("nine-in-ten"), ≈ 40% IN SHARES ("forty"), TAXES & FEES ("taxes"), struck
                        through on "fees" (NOT INCLUDED); right: Dec 2025's tube at 3.9% (on a 0-5% scale) drains through a
                        brass siphon into a FEES beaker on "cut" and 3.4% lands on "four" (WITH 1% FEES).
    D k=3  line 67      LONGER RETIREMENT, LOWER START: 30 glasses on a ledge (30 YEARS) and 35 on the shelf (the last five
                        light on "thirty-five": +5 YEARS); two tubes on the 0-5% scale: 30 YEARS 3.9% and 35 YEARS filling to
                        3.5% on "five" under a dashed 3.9% line.
    E k=4  line 68      BENGEN, THEN AND NOW: two tubes on the same scale: 1994 4% and AUG 2025 filling to 4.7% on "seven"
                        (= $47,000 IN YEAR 1 ON $1M); cards HIS 1994 TEST (half US stocks, half US Treasury notes) and HIS
                        2025 UPDATE ADDS (international stocks, small & mid-size company stocks) lit on "more kinds".
    F k=5  lines 69-71  BEYOND THE US: the camera ARRIVES PUSHED IN on one big glowing glass, THE US (the data behind 4%; a
                        favorable century for returns, lit on "good"), and PULLS BACK on "seventeen" to reveal 17 glasses
                        for 17 developed markets (109 years of data) that fill; on "only" 13 dim and 4 glow (bracketed; 4%
                        SAFE IN 4 OF 17 lands on "four"; schematic, sorted, which four not shown; INDIA WAS NOT ONE OF THE
                        17); NEXT: V · INDIA and the gold arrow out LEFT.
Every number comes from ctx.F (facts.py: the MODEL BLOCK, the FILM BLOCK and the STAGE-3 BLOCK); facts land at once (Land
with "?" until spoken, or lit Paint/Card/tag); sand, tubes and the seesaw move as pictures. Nothing here is keyed after
E(71) + 0.4; scene.py adds the turn (U4, J5).
"""
import kit
from kit import Txt

from items import (CMUTE, CREAM, INK, SAND_DEEP, SAND_LT, Arrow, BrassTag, Bracket, Card, GlassRow, OakLedge, Paint,
                   Ping, Pour, Ring, Rule, SandTube, Seesaw, Siphon, Veil)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    res = doc.res()
    Z = 0.885
    SY = ctx.SHELF_Y

    def hold(t_a, t_b, x, y, z=Z, strength=0.26, light=None, dz=0.006, dx=-10.0):
        """arrive on (x, y) at t_a and drift slowly (LEFT, the chapter's way) until t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light)
        if t_b > t_a + 0.15:
            ctx.frame(t_b, x + dx, y - 6, zoom=z + dz, strength=strength, light=light)

    def tw(s, size, font="cond", track=0.04):
        return kit.text_width(res, s, size, font, track)

    def land(x, y, size, text, t, spin_from, font="fig", rgb=SAND_LT, align="left", **k):
        return add(ctx.Land(x, y, size, 0, t, fmt=lambda v, s_=text: s_, spin_from=spin_from, font=font, rgb=rgb,
                            align=align, track=0.01, **k))

    def lit(text, x, y, size, t, rgb=CREAM, font="cond", align="left", track=0.04, ghost=False, t_in=None):
        """sign-writing that appears on its word (hidden before; ghost=True: a faint ghost before, for words only)"""
        return add(Paint(text, x, y, size, (t - 0.2) if t_in is None else t_in, lit_t=t, rgb=rgb, font=font, align=align,
                         track=track, ghost=ghost))

    # one 0-5% scale for every rate tube in the chapter (never from 3%)
    TH, TW = 840.0, 150.0

    def lvl(rate):
        return rate / F.S4_SCALE_MAX

    def tube_y(yb, rate):
        foot = 0.06 * TH
        return yb - foot - (TH - foot - 0.04 * TH) * lvl(rate)

    # ================================================================== 4A  lines 59-61: six dated estimates
    x, y = ctx.st(4, 0)
    tin = L(59) - 0.8
    lit(F.S4_HEAD_A, x - 1830, y - 640, 112, W(59, "Since") - 0.05, rgb=CMUTE, track=0.10, ghost=True, t_in=tin)
    add(Txt(F.S4_NOTE_A, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03))
    xs = [x - 700 + 420 * k for k in range(6)]
    yb = y + SY
    t_fig = [W(60, "three", 1), W(60, "eight"), W(60, "four"), W(60, "seven"), W(60, "nine"), W(61, "one")]
    t_fig = [tt - 0.05 for tt in t_fig]
    t_every = W(59, "every") - 0.05
    t_pub = [W(59, "Since") - 0.05] + [t_every + 0.10 * k for k in range(1, 5)] + [W(61, "December") - 0.05]
    t_rec = W(61, "record") - 0.05
    for k, xk in enumerate(xs):
        r = F.S4_RATES[k]
        add(SandTube(xk, yb, TW, TH, tin, keys=[(tin, 0.0), (t_fig[k] - 0.45, 0.0), (t_fig[k], lvl(r))], ticks=10, major=2,
                     glow_t=t_fig[k] if k < 5 else t_rec))
        lit(F.S4_PUB[k], xk, y - 230, 84, t_pub[k], rgb=CREAM if k < 5 else SAND_LT, align="center", track=0.04)
        land(xk, y - 90, 130, F.S4_RATES_S[k], t_fig[k], tin, align="center", rgb=SAND_LT if k == 5 else CREAM)
    # the scale (0-5%), the 4% line (Bengen 1994), the row heads and the source notes
    for v, s_ in F.S4_SCALE.items():
        add(Txt(s_, x - 820, min(tube_y(yb, v) + 28, y + 745), 80, tin, rgb=SAND_LT if v == 4 else CMUTE, align="right", track=0.02))
    add(Rule((x - 800, tube_y(yb, 4.0)), (xs[-1] + 140, tube_y(yb, 4.0)), tin, dur=0.01, width=7, rgb=SAND_LT, dash=(26, 16)))
    add(Txt(F.S4_ROW_HEAD[0], x - 1830, y - 230, 84, tin, rgb=CMUTE, align="left", track=0.06))
    add(Txt(F.S4_ROW_HEAD[1], x - 1830, y - 90, 84, tin, rgb=CMUTE, align="left", track=0.06))
    for k, s_ in enumerate(F.S4_BENGEN_LINE):
        add(Txt(s_, x - 1830, y + 60 + 90 * k, 84, tin, rgb=SAND_LT if k == 0 else CREAM, align="left", track=0.04))
    for k, s_ in enumerate(F.S4_CITED):
        add(Txt(s_, x - 1830, y + 380 + 90 * k, 80, tin, rgb=CMUTE, align="left", track=0.03))
    lit(F.S4_RECORD[0], xs[5], y - 350, 96, t_rec, rgb=SAND_LT, align="center", track=0.06)
    add(Ring(xs[5], tube_y(yb, 4.1), 150, t_rec + 0.05, width=10, ry=90))
    add(Ping(xs[5], y - 130, t_rec + 0.05, r=220))
    hold(L(59) + 0.5, E(59), x, y, strength=0.24, light=(x - 900, y - 150), dz=0.004)
    ctx.frame(W(60, "three", 1) + 0.1, x - 10, y, zoom=0.888, strength=0.26, light=(x - 450, y + 150))
    ctx.frame(W(60, "nine") + 0.15, x - 10, y, zoom=0.888, strength=0.26, light=(x + 500, y + 150))
    hold(W(61, "one") + 0.2, E(61) - 0.1, x - 15, y, z=0.889, strength=0.26, light=(x + 1200, y + 50), dz=0.002)

    # ================================================================== 4B  lines 62-63: why it moves (a seesaw)
    x, y = ctx.st(4, 1)
    tin = L(62) - 0.8
    add(Txt(F.S4_HEAD_B, x - 1830, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S4_NOTE_B, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03))
    t_bond, t_yld = W(62, "bond") - 0.05, W(62, "yields") - 0.05
    t_up = W(62, "rise", 1) - 0.05
    t_sh, t_exp, t_fall = W(63, "shares") - 0.05, W(63, "expensive") - 0.05, W(63, "fall") - 0.05
    up, dn = 5.5, -5.0
    keys = [(tin, 0.0), (t_yld + 0.32, 0.0), (t_up, up), (t_sh + 0.32, up), (t_fall, dn)]
    saw = add(Seesaw(x, y + SY, 3000, tin, keys=keys, pivot_h=250, tube_level=0.62,
                     weights=[(-1150, t_yld, F.S4_PAN_S), (900, t_sh, F.S4_WEIGHT_S)]))
    # left column: bond yields
    lx = x - 1830
    lit(F.S4_BOND_S, lx, y - 420, 110, t_bond, rgb=SAND_LT, font="fig", track=0.0, ghost=True, t_in=tin)
    lit(F.S4_UST_FIG, lx, y - 300, 96, t_yld, rgb=CREAM, font="fig", track=0.0)
    lit(F.S4_UST_SUB[0], lx, y - 210, 80, t_yld, rgb=CREAM, track=0.03)
    sub2 = F.S4_UST_SUB[1].split(" · ")
    lit(sub2[0], lx, y - 130, 80, t_yld + 0.1, rgb=CMUTE, track=0.03)
    lit(sub2[1], lx, y - 50, 80, t_yld + 0.1, rgb=CMUTE, track=0.03)
    lit(F.S4_EG_UP[0], lx, y + 60, 80, t_up, rgb=CREAM, track=0.03)
    lit(F.S4_EG_UP[1], lx, y + 140, 80, t_up, rgb=CMUTE, track=0.03)
    # right column: shares expensive
    rx = x + 1830
    lit(F.S4_SHARES_S, rx, y - 420, 110, t_exp, rgb=SAND_LT, font="fig", align="right", track=0.0, ghost=True, t_in=tin)
    lit(F.S4_EG_DOWN[0], rx, y - 300, 84, t_fall, rgb=CREAM, align="right", track=0.03)
    lit(F.S4_EG_DOWN[1], rx, y - 210, 80, t_fall, rgb=CMUTE, align="right", track=0.03)
    # centre: the estimate's answer (UP, then DOWN) with an arrow
    cx = x + 20
    add(Txt(F.S4_TUBE_S + ":", cx, y - 440, 84, tin, rgb=CMUTE, track=0.06))
    w_up, w_dn = tw(F.S4_UP_S.split()[-1], 200, "fig", 0.0), tw(F.S4_DOWN_S.split()[-1], 200, "fig", 0.0)
    add(Paint(F.S4_UP_S.split()[-1], cx + 60, y - 230, 200, t_up - 0.2, lit_t=t_up, rgb=SAND_LT, font="fig", track=0.0,
              t_out=t_exp))
    add(Arrow((cx + 60 - w_up / 2 - 90, y - 240), (cx + 60 - w_up / 2 - 90, y - 400), t_up, dur=0.35, width=16, head=60,
              rgb=SAND_LT, t_out=t_exp))
    add(Paint(F.S4_DOWN_S.split()[-1], cx + 60, y - 230, 200, t_fall - 0.2, lit_t=t_fall, rgb=CREAM, font="fig", track=0.0))
    add(Arrow((cx + 60 - w_dn / 2 - 90, y - 400), (cx + 60 - w_dn / 2 - 90, y - 240), t_fall, dur=0.35, width=16, head=60,
              rgb=CREAM))
    hold(L(62) + 0.45, E(62), x, y, strength=0.26, light=(x - 900, y - 100), dz=0.004)
    hold(W(63, "shares") + 0.05, E(63) + 0.2, x - 10, y, z=0.888, strength=0.26, light=(x + 800, y - 100), dz=0.002)

    # ================================================================== 4C  lines 64-66: what it assumes; 1% fees
    x, y = ctx.st(4, 2)
    tin = L(64) - 0.8
    add(Txt(F.S4_HEAD_C, x - 1830, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S4_NOTE_C, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03))
    t_tag = [W(64, "thirty"), W(64, "nine"), W(64, "forty"), W(65, "taxes")]
    t_tag = [tt - 0.05 for tt in t_tag]
    t_x = W(65, "fees") - 0.05
    tgw, tgh, tgp = 540.0, 560.0, 590.0
    tx0 = x - 1830 + tgw / 2
    add(Rule((x - 1830, y - 420), (tx0 + 3 * tgp + tgw / 2, y - 420), tin, dur=0.01, width=14, rgb=(150, 116, 52)))
    for k, (big, sub) in enumerate(F.S4_TAGS):
        add(BrassTag(tx0 + k * tgp, y - 420, tgw, tgh, tin, t_tag[k], big, sub, big_size=130, sub_size=84,
                     cross_t=t_x if k == 3 else None))
    lit(F.S4_TAG_X, tx0 + 3 * tgp, y + 360, 90, t_x + 0.15, rgb=SAND_LT, align="center", track=0.06)
    lit(F.S4_TAG_SRC[0], x - 1830, y + 480, 80, t_tag[1], rgb=CMUTE, track=0.03)
    lit(F.S4_TAG_SRC[1], x - 1830, y + 570, 80, t_tag[2], rgb=CMUTE, track=0.03)
    # the fee tube (Dec 2025), a siphon and the FEES beaker
    ftx = x + 830
    t_fees, t_cut, t_39, t_34 = W(66, "fees") - 0.05, W(66, "cut") - 0.05, W(66, "nine") - 0.05, W(66, "three", 1) - 0.05
    add(SandTube(ftx, y + SY, 200, TH, tin, keys=[(tin, lvl(3.9)), (t_cut, lvl(3.9)), (t_34 - 0.15, lvl(3.4))], ticks=10,
                 major=2, ghost=lvl(3.9), ghost_t=t_cut + 0.4, glow_t=t_34))
    for v in (3, 4):
        add(Txt(F.S4_SCALE[v], ftx - 130, tube_y(y + SY, v) + 28, 80, tin, rgb=CMUTE, align="right", track=0.02))
    bx = x + 1560
    add(SandTube(bx, y + SY, 240, 300, tin, keys=[(tin, 0.0), (t_cut + 0.2, 0.0), (t_34, 0.55)], ticks=0, major=1, sfx=False))
    add(Txt(F.S4_FEE_DISH, bx, y + 440, 90, tin, rgb=CREAM, track=0.08))
    sy_ = y + SY - 140
    add(Siphon([(ftx + 100, sy_), (ftx + 300, sy_), (ftx + 300, y + 400), (bx - 40, y + 400), (bx - 40, y + 520)], tin,
               t_cut, t_34 - 0.1, width=30, tap=1))
    fx = x + 1030
    add(Txt(F.S4_FEE_HEAD, fx, y - 330, 84, tin, rgb=CMUTE, align="left", track=0.05))
    lit(F.S4_FEE_NO.split(": ")[0] + ":", fx, y - 200, 84, t_39, rgb=CREAM, track=0.04, ghost=True, t_in=tin)
    land(fx + tw("NO FEES:", 84) + 40, y - 200, 110, F.S4_FEE_NO.split(": ")[1], t_39, tin, rgb=CREAM)
    lit(F.S4_FEE_WITH, fx, y - 40, 84, W(66, "one") - 0.05, rgb=CREAM, track=0.04)
    land(fx, y + 200, 200, F.S4_FEE_FIG, t_34, tin, rgb=SAND_LT)
    add(Ping(fx + 200, y + 120, t_34 + 0.05, r=220))
    hold(L(64) + 0.55, E(64), x, y, strength=0.26, light=(x - 800, y - 50), dz=0.004)
    ctx.frame(L(65) + 0.1, x - 10, y, zoom=0.888, strength=0.26, light=(x - 50, y))
    hold(W(66, "one") + 0.05, E(66) - 0.1, x - 10, y, z=0.888, strength=0.26, light=(x + 1100, y + 150), dz=0.002)

    # ================================================================== 4D  line 67: 35 years -> 3.5%
    x, y = ctx.st(4, 3)
    tin = L(67) - 0.8
    add(Txt(F.S4_HEAD_D, x - 1830, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S4_NOTE_D, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03))
    t_35, t_5 = W(67, "thirty") - 0.05, W(67, "five", 1) - 0.05
    P, GW, GH = 76.0, 66.0, 200.0
    gx0 = x - 1780.0
    ya = y + 60.0
    add(OakLedge(x - 1830, gx0 + 29 * P + 70, ya, tin))
    add(GlassRow(gx0, ya, 30, tin, tin, w=GW, h=GH, pitch=P))
    add(Txt(F.S4_ROWS_D[0][0], x - 1830, ya - GH - 60, 84, tin, rgb=CREAM, align="left", track=0.05))
    add(GlassRow(gx0, y + SY, 35, tin, tin, w=GW, h=GH, pitch=P, ghost_after=30, ghost_lit_t=t_35, stagger=0.04,
                 glow_t=t_35 + 0.2))
    lit(F.S4_ROWS_D[1][0], x - 1830, y + SY - GH - 80, 84, t_35, rgb=CREAM, track=0.05)
    b0, b1 = gx0 + 29.5 * P, gx0 + 34.5 * P
    add(Bracket(b0 + 6, b1 - 6, y + SY - GH - 40, t_35, tick=24, width=10))
    lit(F.S4_PLUS5, (b0 + b1) / 2, y + SY - GH - 80, 84, t_35, rgb=SAND_LT, align="center", track=0.05)
    add(Txt(F.UNIT_S, x - 1830, y + 300, 80, tin, rgb=CMUTE, align="left", track=0.03))
    tx1, tx2 = x + 1230, x + 1640
    add(SandTube(tx1, y + SY, TW, TH, tin, keys=[(tin, lvl(3.9))], ticks=10, major=2))
    add(SandTube(tx2, y + SY, TW, TH, tin, keys=[(tin, 0.0), (t_5 - 0.6, 0.0), (t_5, lvl(3.5))], ticks=10, major=2,
                 glow_t=t_5))
    add(Txt(F.S4_ROWS_D[0][0], tx1, y - 230, 84, tin, rgb=CREAM, track=0.04))
    add(Txt(F.S4_ROWS_D[0][1], tx1, y - 90, 130, tin, rgb=CREAM, font="fig", track=0.01))
    lit(F.S4_ROWS_D[1][0], tx2, y - 230, 84, t_35, rgb=CREAM, align="center", track=0.04)
    land(tx2, y - 90, 130, F.S4_ROWS_D[1][1], t_5, tin, align="center")
    add(Rule((tx1 - 90, tube_y(y + SY, 3.9)), (tx2 + 110, tube_y(y + SY, 3.9)), t_5 - 0.3, dur=0.4, width=6, rgb=CREAM,
             dash=(20, 14)))
    add(Ping(tx2, tube_y(y + SY, 3.5), t_5 + 0.05, r=200))
    hold(L(67) + 0.45, E(67) - 0.1, x - 10, y, strength=0.26, light=(x + 300, y + 300), dz=0.004)

    # ================================================================== 4E  line 68: Bengen now 4.7% (Money.com, Aug 2025)
    x, y = ctx.st(4, 4)
    tin = L(68) - 0.8
    add(Txt(F.S4_HEAD_E, x - 1830, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S4_NOTE_E, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03))
    t_47, t_more = W(68, "seven") - 0.05, W(68, "more") - 0.05
    ta, tb_ = x - 1450, x - 960
    add(SandTube(ta, y + SY, TW, TH, tin, keys=[(tin, lvl(4.0))], ticks=10, major=2))
    add(SandTube(tb_, y + SY, TW, TH, tin, keys=[(tin, 0.0), (W(68, "four") - 0.05, 0.0), (t_47 + 0.1, lvl(F.BENGEN_NOW))],
                 ticks=10, major=2, glow_t=t_47 + 0.1))
    add(Rule((ta - 110, tube_y(y + SY, 4.0)), (tb_ + 110, tube_y(y + SY, 4.0)), tin, dur=0.01, width=6, rgb=SAND_LT,
             dash=(20, 14)))
    (y1_, f1_), (y2_, f2_) = F.S4_TUBES_E
    add(Txt(y1_, ta, y - 230, 84, tin, rgb=CREAM, track=0.04))
    add(Txt(f1_, ta, y - 90, 130, tin, rgb=CREAM, font="fig", track=0.01))
    add(Txt(y2_, tb_, y - 230, 84, tin, rgb=SAND_LT, track=0.04))
    land(tb_, y - 90, 130, f2_, t_47, tin, align="center")
    add(Ping(tb_, tube_y(y + SY, F.BENGEN_NOW), t_47 + 0.1, r=200))
    cxl = x - 560
    (h1, s1), (h2, s2) = F.S4_MIX
    add(Card(cxl, y - 230, 2380, 360, tin, L(68) + 0.3, h1, list(s1), size=96, sub_size=84, title_rgb=INK, sub_rgb=INK))
    add(Card(cxl, y + 250, 2380, 360, tin, t_more, h2, list(s2), size=96, sub_size=84, title_rgb=SAND_DEEP, sub_rgb=INK))
    lit(F.S4_NOW_USD, cxl, y + 600, 84, t_47 + 0.35, rgb=CREAM, track=0.04)
    hold(L(68) + 0.45, E(68) - 0.1, x - 10, y, strength=0.26, light=(x - 900, y + 250), dz=0.004)
    ctx.frame(t_more + 0.1, x - 10, y, zoom=0.888, strength=0.26, light=(x + 500, y + 200))

    # ================================================================== 4F  lines 69-71: beyond the US (pushed in, pulled back)
    x, y = ctx.st(4, 5)
    tin = L(69) - 0.9
    add(Txt(F.S4_HEAD_F, x + 1830, y - 640, 112, tin, rgb=CMUTE, align="right", track=0.10))
    add(Txt(F.S4_NOTE_F, x + 1830, y - 560, 80, tin, rgb=CMUTE, align="right", track=0.03))
    t_good, t_17, t_only, t_4 = W(69, "good") - 0.05, W(70, "seventeen") - 0.05, W(70, "only") - 0.05, W(70, "four", 1) - 0.05
    t_safe = W(70, "safe") - 0.05
    # the US: one big glass (the data behind 4%)
    ux = x - 1450
    add(GlassRow(ux, y + SY, 1, tin, tin, w=300, h=620, pitch=300, glow_t=W(69, "unusually")))
    ulx = x - 1830
    add(Txt(F.S4_US[0], ulx, y - 250, 150, tin, rgb=SAND_LT, font="fig", align="left", track=0.0))
    add(Txt(F.S4_US[1], ulx, y - 140, 84, tin, rgb=CREAM, align="left", track=0.04))
    lit(F.S4_US[2], ulx, y - 50, 84, t_good, rgb=CREAM, track=0.04, ghost=True, t_in=tin)
    # 17 developed markets: sorted (the 4 safe ones first), which four not shown
    P, GW, GH = 128.0, 106.0, 320.0
    gx0 = x - 380.0
    t_fill = t_17 + 0.25
    add(GlassRow(gx0, y + SY, 4, tin, t_fill, w=GW, h=GH, pitch=P, stagger=0.03, glow_t=t_only + 0.1))
    add(GlassRow(gx0 + 4 * P, y + SY, 13, tin, t_fill + 0.12, w=GW, h=GH, pitch=P, stagger=0.03, dim_after=(t_only, 0)))
    add(Bracket(gx0 - GW / 2 + 4, gx0 + 3 * P + GW / 2 - 4, y + SY - GH - 40, t_only, tick=26, width=10))
    rx = x + 1830
    land(rx, y - 330, 130, F.S4_SAFE_FIG, t_4, tin, align="right")
    lit(F.S4_SAFE_SUB[0], rx, y - 220, 84, t_safe, rgb=CREAM, align="right", track=0.03)
    lit(F.S4_SAFE_SUB[1], rx, y - 135, 84, t_safe, rgb=CMUTE, align="right", track=0.03)
    lit(F.S4_TRAY, rx, y + 230, 84, t_17 + 0.3, rgb=CREAM, align="right", track=0.03)
    lit(F.S4_SORTED, rx, y + 325, 80, t_4, rgb=CMUTE, align="right", track=0.03)
    lit(F.S4_INDIA_NOT, rx, y + 415, 80, t_4 + 0.3, rgb=SAND_LT, align="right", track=0.04)
    t_next = L(71) + 0.05
    add(Paint(F.NEXT_V[0] + " · " + F.NEXT_V[1], x - 1830, y - 640, 96, t_next - 0.2, lit_t=t_next, rgb=SAND_LT,
              align="left", track=0.05))
    add(Arrow((x - 900, y - 560), (x - 1830, y - 560), t_next, dur=0.5, width=16, head=80, rgb=SAND_LT))
    # arrive pushed in on THE US; pull back on "seventeen" to the whole station
    ctx.frame(L(69) + 0.45, x - 1120, y + 230, w=1600, h=1300, zoom=1.22, strength=0.30, light=(ux, y + 300))
    ctx.frame(t_17 - 0.05, x - 1110, y + 225, w=1600, h=1300, zoom=1.235, strength=0.30, light=(ux, y + 300))
    ctx.frame(t_17 + 0.95, x, y, zoom=0.886, strength=0.26, light=(x + 400, y + 300))
    ctx.frame(W(70, "only") + 0.1, x - 5, y, zoom=0.887, strength=0.26, light=(x + 500, y + 150))
    hold(L(71) + 0.1, E(71) - 0.15, x - 10, y, z=0.888, strength=0.26, light=(x - 300, y - 200), dz=0.002)
    add(Veil(ctx.board, x - 2400, y - 1000, x + 2400, y + 1000, E(71) + 0.1, strength=0.30))
