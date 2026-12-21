"""Chapter 5  V · WHO PAYS FOR REWARDS  (lines 73-90).  Column 5 (x = 20,800), travelled DOWN: stations 5A..5F at y = 0,
2700 ... 13,500 (A at the top, row 0; the moves run downward; the arrow out points down to U5).

Stations (ctx.st(5, k), k = 0..5 in visiting order):
    A k=0  lines 73-75  REWARDS NEXT TO WHAT CARDHOLDERS PAID: left, REWARDS EARNED · 2024: $47.5B lands on "forty-seven" and
                        47.5 pads fill gold (the unit's grid, 20 a row); three LEDs CASH BACK / POINTS / MILES light on their
                        words. Right, INTEREST + FEES PAID · 2024: 191.3 pad slots (= 1A's 160 + 31.3) fill gold on
                        "interest" ($191.3B = $160B INTEREST + $31.3B FEES); on "quarter" the first 47.5 of them light blue
                        and ≈ 25% lands (OF INTEREST + FEES). Laid out at L(73) - 0.1 (the J5 hold sees the zone's top)
    B k=1  lines 76-78  WHERE REWARDS COME FROM (Capital One, 2024, consolidated): STORES -> 13.9 big pads (7 a row) ->
                        REWARDS · TO CARDHOLDERS, as chips and traces. REWARDS pings on "where"; on "swipe" STORES lights,
                        gold runs into the pads, they fill and $13.9B lands (INTERCHANGE, BEFORE REWARDS); on "nine" the last
                        9.0 pads go HOLLOW and −$9.0B lands over REWARDS; gold runs out to it on "taken" and "back out"; $4.9B
                        KEPT on "income"; 65% (OF ITS INTERCHANGE) on "two". Note 18's own words in a note
    C k=2  lines 79-81  THE REWARDS LOOP: five chips on a closed loop of three traces (LoopBus): a blue lap on "loop";
                        REWARDS on "Rewards", the arc lights to MORE SPENDING ("more"), SWIPE FEES ("swipe"), BIGGER BALANCES
                        · FOR SOME ("bigger"), INTEREST + FEES ("interest") and back to REWARDS ("fund", ping on "richer");
                        gold money beads then keep running round; EACH TURN FEEDS THE NEXT in the middle. An illustration
    D k=3  lines 82-84  REWARDS REDEEMED BY CREDIT SCORE: four rows of pads (the unit), SUPERPRIME 18.5 (on "Superprime",
                        $18.5B on "eighteen"), PRIME PLUS 16.6 and PRIME 5.0 (in the pause), BELOW PRIME 2.9 (on
                        "Below-prime", $2.9B on "three"); on "two best" the top two rows light blue and a bracket draws,
                        82% lands on "four" (TOP TWO GROUPS)
    E k=4  lines 85-87  CASH PAYS TOO: left, AT THE CHECKOUT: a STORE chip, ONE PRICE (on "one price"), two household chips
                        PAYS CASH / PAYS BY CARD wired up to it (gold up on "pay"); on "hands" gold runs from the cash
                        household to the card household. Right, BOSTON FED · 2010 STUDY (on "Boston"): two gold bars on one
                        zero line, PER HOUSEHOLD, PER YEAR: −$149 (down, on "forty-nine"), +$1,133 (up, on "eleven")
    F k=5  lines 88-90  $15B A YEAR: P04 (the Fed's Eccles Building; FEDS 2023-007, the authors' views); $15B lands on
                        "fifteen" with 15 pads; POORER AREAS · LESS EDUCATED -> a thick trace with gold running from "move"
                        -> RICHER AREAS · MORE EDUCATED (lit on their words); under it a dashed ghost arrow the other way,
                        ROBIN HOOD (lit on "critics"), struck on "reverse"; the arrow out DOWN on "Hood"
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Nothing here may be added after
E(90) + 0.4; scene.py adds the turn (U5, J6).
"""
import kit
from kit import Txt
from engine import Print

from items import (ACCENT, GHOST, GOLD, INK, MUTE, Arrow, Block, LED, LitTxt, LoopBus, PadGrid, PartChip, Ping, Rule,
                   Strike, Wire)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    # ================================================================ A  $47.5B of rewards next to $191.3B paid: lines 73-75
    ax, ay = ctx.st(5, 0)
    t_lay = L(73) - 0.1                  # the J5 hold sees the top of 5A: nothing may be on it before L(73) - 0.1
    t_loves = W(73, "loves")
    t_475, t_cash, t_pts, t_miles = W(74, "forty-seven"), W(74, "Cash"), W(74, "points"), W(74, "miles")
    t_int, t_q = W(75, "interest"), W(75, "quarter")
    add(Rule((ax + 40, ay - 700), (ax + 40, ay + 600), t_lay, dur=0.01, width=8, rgb=GHOST, dash=(34, 26)))
    # -- left: rewards earned
    head("REWARDS EARNED  ·  2024 DATA", ax - 1780, ay - 620, t_lay + 0.1, align="left")
    add(Land(ax - 1780, ay - 330, 280, F.REWARDS_PADS, t_475 - 0.02, fmt=lambda v: F.REWARDS_S, rgb=ACCENT, align="left",
             spin_from=t_lay))
    gp, gg = 62, 16
    gr = add(PadGrid(ax - 1780, ay - 230, 20, gp, t_lay, F.REWARDS_PADS, gap=gg,
                     fills=[(t_lay, 0, F.REWARDS_PADS, "ghost", 0.0), (t_475 - 0.05, 0, F.REWARDS_PADS, "gold", 0.5)]))
    add(Ping(ax - 1780 + gr.width() / 2, ay - 230 + gr.height() / 2, t_loves - 0.05, r=320, rings=1, sfx=False))
    assert ax - 1780 + gr.width() < ax - 60
    xl_ = ax - 1730
    for lab, t_ in (("CASH BACK", t_cash), ("POINTS", t_pts), ("MILES", t_miles)):
        add(LED(xl_, ay + 140, t_ - 0.03, size=56, t_in=t_lay, label=lab, label_size=115, label_rgb=INK))
        xl_ += 56 * 1.9 + tw(lab, 115, 0.06) + 150
    assert xl_ - 150 < ax - 60
    add(Land(ax - 1780, ay + 500, 280, F.rewards_vs_cost, t_q - 0.02, fmt=lambda v: F.QUARTER_S, rgb=ACCENT, align="left",
             spin_from=t_lay))
    xq = ax - 1780 + tw(F.QUARTER_S, 280, 0.03) + 60
    add(LitTxt("OF INTEREST + FEES", xq, ay + 400, 120, t_lay, t_q, align="left", track=0.05))
    add(LitTxt("WHAT CARDHOLDERS PAID", xq, ay + 500, 90, t_lay, t_q + 0.1, rgb=MUTE, align="left", track=0.07))
    assert xq + tw("OF INTEREST + FEES", 120, 0.05) < ax - 60
    # -- right: what cardholders paid (the hook's 160 + 31.3 pads, 20 a row)
    gx = ax + 1780 - (20 * gp + 19 * gg)
    head("INTEREST + FEES PAID  ·  2024 DATA", gx, ay - 620, t_lay + 0.1, align="left")
    gpd = add(PadGrid(gx, ay - 500, 20, gp, t_lay, F.PAID24_PADS, gap=gg,
                      fills=[(t_lay, 0, F.PAID24_PADS, "ghost", 0.0), (t_int - 0.05, 0, F.PAID24_PADS, "gold", 0.8),
                             (t_q - 0.05, 0, F.REWARDS_PADS, "lit", 0.4)]))
    assert gx > ax + 120 and ay - 500 + gpd.height() < ay + 300
    yv = ay + 440
    add(Land(gx, yv, 200, F.PAID24 / 1e9, t_int - 0.02, fmt=lambda v: F.PAID24_S, rgb=INK, align="left", spin_from=t_lay))
    add(LitTxt(F.INT24_S + " INTEREST + " + F.FEES24_S + " FEES", gx, yv + 110, 96, t_lay, t_int + 0.2, rgb=MUTE, align="left",
               track=0.06))
    add(LitTxt("BLUE = REWARDS", ax + 1780, yv - 20, 90, t_lay, t_q + 0.1, rgb=ACCENT, align="right", track=0.07))
    assert gx + tw(F.PAID24_S, 200, 0.03) + 60 < ax + 1780 - tw("BLUE = REWARDS", 90, 0.07)
    note(F.UNIT + "  ·  " + F.SRC_CFPB, ax - 1780, ay + 745, t_lay + 0.1, align="left", max_w=3480)
    frame(L(73) + 0.45, ax + 10, ay, SW, SH, rot=0.1, strength=0.2, light=(ax - 900, ay - 200), radius=2600)
    frame(t_475 + 0.3, ax + 15, ay + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(ax - 900, ay - 100), radius=2400)
    frame(t_cash + 0.2, ax + 20, ay + 5, SW, SH, zoom=Z * 1.022, rot=0.0, strength=0.2, light=(ax - 1000, ay + 150), radius=2300)
    frame(L(75) + 0.3, ax + 25, ay + 10, SW, SH, zoom=Z * 1.03, rot=-0.08, strength=0.2, light=(ax + 900, ay - 100), radius=2500)
    frame(E(75) - 0.1, ax + 30, ay + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(ax, ay + 150), radius=2900)

    # ================================================================ B  rewards come out of swipe fees: lines 76-78
    bx, by = ctx.st(5, 1)
    t_lay = L(76) - 0.5
    t_where, t_swipe = W(76, "where"), W(76, "swipe")
    t_cap, t_rew, t_9, t_taken, t_inc = W(77, "Capital"), W(77, "rewards"), W(77, "nine"), W(77, "taken"), W(77, "income")
    t_two, t_back = W(78, "two"), W(78, "back")
    hd = "CAPITAL ONE  ·  INTERCHANGE (SWIPE) FEES  ·  2024"
    add(LitTxt(hd, bx - 1780, by - 620, 110, t_lay, t_cap - 0.05, rgb=INK, dim_rgb=MUTE, align="left", track=0.07))
    yr = by - 60
    sto = add(PartChip(bx - 1440, yr, 560, 230, t_lay, "STORES", "ON EVERY CARD SALE", lit_t=t_swipe - 0.05, pins="r",
                       name_size=110, sub_size=84, sub_gap=70))
    pad_, gap_, cols_ = 150, 36, 7
    px0 = bx - 930
    pw = cols_ * pad_ + (cols_ - 1) * gap_
    pg = add(PadGrid(px0, yr - pad_ - gap_ / 2, cols_, pad_, t_lay, F.C_IX_GROSS_PADS, gap=gap_,
                     fills=[(t_lay, 0, F.C_IX_GROSS_PADS, "ghost", 0.0), (t_swipe + 0.15, 0, F.C_IX_GROSS_PADS, "gold", 0.6),
                            (t_9 - 0.05, F.C_IX_NET_PADS, F.C_IX_GROSS_PADS, "hollow", 0.5)]))
    rw = add(PartChip(bx + 1290, yr, 760, 260, t_lay, "REWARDS", "TO CARDHOLDERS", lit_t=t_rew - 0.05, pins="l",
                      name_size=130, sub_size=90, sub_gap=55))
    add(Ping(rw.x - 410 + 44, rw.y - 130 + 44, t_where - 0.02, r=200, rings=1))
    sx_, sy_ = sto.pin("r")
    add(Wire([(sx_, sy_), (px0 - 30, sy_)], t_lay, dur=0.01, width=22, lit=t_swipe,
             pulses=[(t_swipe - 0.05, 0.45), (t_swipe + 0.3, 0.45)], gold=3, bead=60))
    lx_, ly_ = rw.pin("l")
    add(Wire([(px0 + pw + 30, ly_), (lx_, ly_)], t_lay, dur=0.01, width=22, lit=t_9 + 0.2,
             pulses=[(t_9 + 0.25, 0.5), (t_taken - 0.05, 0.5), (t_taken + 0.45, 0.5), (t_back - 0.1, 0.5), (t_back + 0.4, 0.5)],
             gold=3, bead=60))
    add(Land(px0, by - 330, 200, F.C_IX_GROSS_PADS, t_swipe + 0.2, fmt=lambda v: F.C_IX_GROSS_S, rgb=INK, align="left",
             spin_from=t_lay))
    add(LitTxt("INTERCHANGE, BEFORE REWARDS", px0 + tw(F.C_IX_GROSS_S, 200, 0.03) + 40, by - 340, 90, t_lay, t_swipe + 0.2,
               rgb=MUTE, align="left", track=0.07))
    add(Land(rw.x, by - 330, 240, -F.C_REWARDS, t_9 - 0.02, fmt=lambda v: "−" + F.C_REWARDS_S, rgb=ACCENT, spin_from=t_lay))
    add(LitTxt(F.C_IX_NET_S + " KEPT", px0, by + 330, 150, t_lay, t_inc - 0.05, align="left", track=0.05))
    add(LitTxt("NET OF REWARDS", px0 + tw(F.C_IX_NET_S + " KEPT", 150, 0.05) + 40, by + 320, 96, t_lay, t_inc, rgb=MUTE,
               align="left", track=0.07))
    add(Land(rw.x, by + 440, 260, F.rewards_of_ix, t_two - 0.02, fmt=lambda v: F.TWO_OF_3_S, rgb=ACCENT, spin_from=t_lay))
    add(LitTxt("OF ITS INTERCHANGE", rw.x, by + 545, 100, t_lay, t_two + 0.1, track=0.05))
    note(F.COF_NOTE, bx - 1780, by + 640, t_lay + 0.1, align="left", max_w=3480)
    note(F.SRC_COF + "  ·  HOLLOW PADS = MONEY PAID OUT", bx - 1780, by + 745, t_lay + 0.1, align="left", max_w=3480)
    frame(L(76) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.2, light=(bx + 900, by - 100), radius=2600)
    frame(t_swipe + 0.2, bx + 15, by + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(bx - 800, by - 100), radius=2500)
    frame(L(77) + 0.3, bx + 20, by + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(bx + 300, by - 100), radius=2500)
    frame(L(78) + 0.3, bx + 25, by + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(bx + 900, by + 150), radius=2500)
    frame(E(78) - 0.1, bx + 30, by + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(bx + 400, by + 50), radius=2800)

    # ================================================================ C  the loop: lines 79-81
    cx, cy = ctx.st(5, 2)
    t_lay = L(79) - 0.5
    t_loop = W(79, "loop")
    t_r0, t_use, t_more, t_means, t_sw, t_some, t_big = (W(80, "Rewards"), W(80, "use"), W(80, "more"), W(80, "means"),
                                                         W(80, "swipe"), W(80, "for some"), W(80, "bigger"))
    t_i, t_help, t_fund, t_rich = W(81, "interest"), W(81, "help"), W(81, "fund"), W(81, "richer")
    head("THE REWARDS LOOP", cx - 1780, cy - 620, t_lay + 0.1, align="left")
    lp = add(LoopBus(cx, cy - 10, 1290, 470, t_lay,
                     lit=[(0.0, 0.2, t_use - 0.1), (0.2, 0.4, t_means - 0.05), (0.4, 0.6, t_some - 0.1), (0.6, 0.8, t_i - 0.15),
                          (0.8, 1.0, t_help - 0.1)],
                     beads_t=t_fund, period=2.6, n_beads=4, width=18, gap=40, laps=[(t_loop - 0.25, 1.0)]))
    nodes = [(0.0, "REWARDS", None, t_r0 - 0.03), (0.2, "MORE SPENDING", None, t_more - 0.03),
             (0.4, "SWIPE FEES", None, t_sw - 0.03), (0.6, "BIGGER BALANCES", "FOR SOME", t_big - 0.03),
             (0.8, "INTEREST + FEES", None, t_i + 0.25)]
    for a_, name, sub, t_ in nodes:
        x_, y_ = lp.point(a_)
        add(PartChip(x_, y_, 620, 190, t_lay, name, sub, lit_t=t_, pins="tb", name_size=96, sub_size=84, sub_gap=60))
        assert abs(x_ - cx) + 310 < 1780 and tw(name, 96, 0.05) < 600, name
    x0_, y0_ = lp.point(0.0)
    add(Ping(x0_ - 310 + 44, y0_ - 95 + 44, t_rich - 0.02, r=220, rings=2))
    add(LitTxt("EACH TURN FEEDS THE NEXT", cx, cy + 30, 110, t_lay, t_fund, rgb=MUTE, dim_rgb=(30, 70, 50), track=0.07))
    note("AN ILLUSTRATION  ·  HOW REWARDS, SPENDING AND BALANCES FEED EACH OTHER", cx - 1780, cy + 745, t_lay + 0.1,
         align="left", max_w=3480)
    frame(L(79) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.2, light=(cx, cy), radius=3000)
    frame(L(80) + 0.2, cx + 15, cy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(cx + 500, cy - 250), radius=2600)
    frame(t_sw, cx + 20, cy + 5, SW, SH, zoom=Z * 1.022, rot=0.0, strength=0.2, light=(cx + 500, cy + 300), radius=2600)
    frame(L(81) + 0.2, cx + 25, cy + 10, SW, SH, zoom=Z * 1.028, rot=-0.06, strength=0.2, light=(cx - 700, cy), radius=2600)
    frame(E(81) - 0.1, cx + 30, cy + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(cx, cy - 100), radius=2900)

    # ================================================================ D  who collects: rewards redeemed by tier, lines 82-84
    dx, dy = ctx.st(5, 3)
    t_lay = L(82) - 0.5
    t_who, t_best = W(82, "who"), W(82, "best")
    t_sp, t_185, t_dol, t_bp, t_3 = W(83, "Superprime"), W(83, "eighteen"), W(83, "dollars"), W(83, "Below"), W(83, "three")
    t_two, t_4 = W(84, "two best"), W(84, "four")
    head("REWARDS REDEEMED BY CREDIT SCORE  ·  2024 DATA", dx - 1780, dy - 620, t_lay + 0.1, align="left")
    rp, rg, rx0 = 66, 18, dx - 1050
    rows_y = [dy - 380, dy - 150, dy + 80, dy + 310]
    plan = {"Superprime": (t_sp - 0.05, 0.9, t_185 - 0.02, ACCENT),
            "Prime plus": (t_dol - 0.1, 0.35, t_dol + 0.3, INK),
            "Prime": (t_dol + 0.3, 0.2, t_dol + 0.55, INK),
            "Below prime": (t_bp - 0.05, 0.3, t_3 - 0.02, ACCENT)}
    for i, (key, lab) in enumerate(F.TIER_ROWS):
        y_ = rows_y[i]
        n_ = F.REDEEMED_PADS[key]
        t_f, d_f, t_v, vrgb = plan[key]
        fills = [(t_lay, 0, n_, "ghost", 0.0), (t_f, 0, n_, "gold", d_f)]
        if i < 2:
            fills.append((t_two - 0.05 + 0.15 * i, 0, n_, "lit", 0.4))
        g = add(PadGrid(rx0, y_ - rp / 2, int(-(-n_ // 1)), rp, t_lay, n_, gap=rg, fills=fills))       # one row of ceil(n) pads
        add(LitTxt(lab, dx - 1780, y_ + 46, 130, t_lay, t_f, rgb=ACCENT if i == 0 else INK, align="left", track=0.05))
        assert tw(lab, 130, 0.05) < rx0 - (dx - 1780) - 60
        xv = rx0 + n_ * (rp + rg) + 40
        add(Land(xv, y_ + 52, 150, F.REDEEMED[key] / 1e9, t_v, fmt=lambda v, k_=key: F.REDEEMED_S[k_], rgb=vrgb, align="left",
                 spin_from=t_lay))
    add(Ping(dx - 1780 + 200, rows_y[0], t_best - 0.02, r=220, rings=1, sfx=False))
    # the top two: a bracket on their right, 82%
    xb = rx0 + F.REDEEMED_PADS["Superprime"] * (rp + rg) + 40 + tw(F.REDEEMED_S["Superprime"], 150, 0.03) + 70
    y_a, y_b = rows_y[0] - 60, rows_y[1] + 60
    for a_, b_ in (((xb - 50, y_a), (xb, y_a)), ((xb, y_a), (xb, y_b)), ((xb, y_b), (xb - 50, y_b))):
        add(Rule(a_, b_, t_two - 0.05, dur=0.3, width=12, rgb=ACCENT))
    add(Land(xb + 60, (y_a + y_b) / 2 + 60, 230, F.top2, t_4 - 0.02, fmt=lambda v: F.TOP2_S, rgb=ACCENT, align="left",
             spin_from=t_lay))
    add(LitTxt("TOP TWO GROUPS", xb + 60, y_b + 110, 100, t_lay, t_two, align="left", track=0.05))
    assert xb + 60 + tw("TOP TWO GROUPS", 100, 0.05) < dx + 1780 and xb + 60 + tw(F.TOP2_S, 230, 0.03) < dx + 1780, xb
    note(F.UNIT + "  ·  REDEEMED IN 2024, BY THE CARDHOLDER'S CREDIT TIER (CFPB FIGURE 103)", dx - 1780, dy + 640, t_lay + 0.1,
         align="left", max_w=3480)
    note(F.SRC_CFPB, dx - 1780, dy + 745, t_lay + 0.1, align="left", max_w=3480)
    frame(L(82) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.2, light=(dx - 800, dy - 100), radius=2700)
    frame(t_best + 0.1, dx + 15, dy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(dx - 900, dy - 300), radius=2400)
    frame(L(83) + 0.3, dx + 20, dy + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(dx - 300, dy - 300), radius=2400)
    frame(t_bp + 0.1, dx + 25, dy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(dx - 500, dy + 250), radius=2400)
    frame(L(84) + 0.3, dx + 30, dy + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(dx + 700, dy - 250), radius=2500)
    frame(E(84) - 0.1, dx + 30, dy + 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, light=(dx + 300, dy - 150), radius=2800)

    # ================================================================ E  cash pays too: lines 85-87
    ex, ey = ctx.st(5, 4)
    t_lay = L(85) - 0.5
    t_cash, t_stores, t_one, t_how, t_pay = W(85, "Cash"), W(85, "stores"), W(85, "one price"), W(85, "however"), W(85, "pay")
    t_bos, t_hh, t_hands, t_149 = W(86, "Boston"), W(86, "household"), W(86, "hands"), W(86, "forty-nine")
    t_cu, t_1133 = W(87, "card-using"), W(87, "eleven")
    add(Rule((ex + 20, ey - 700), (ex + 20, ey + 600), t_lay, dur=0.01, width=8, rgb=GHOST, dash=(34, 26)))
    # -- left: at the checkout
    head("AT THE CHECKOUT", ex - 1780, ey - 620, t_lay + 0.1, align="left")
    sw_, sxc = 1460, ex - 930
    st_ = add(PartChip(sxc, ey - 340, sw_, 220, t_lay, "STORE", lit_t=t_stores - 0.03, pins="b", name_size=120))
    add(LitTxt("ONE PRICE", sxc, ey - 25, 120, t_lay, t_one - 0.05, rgb=ACCENT, track=0.05))
    kc = dict(pins="tb", name_size=100)
    csh = add(PartChip(ex - 1330, ey + 200, 640, 210, t_lay, "PAYS CASH", lit_t=t_cash - 0.03, **kc))
    crd = add(PartChip(ex - 530, ey + 200, 640, 210, t_lay, "PAYS BY CARD", lit_t=t_cu - 0.03, **kc))
    assert tw("ONE PRICE", 120, 0.05) / 2 < (crd.x - csh.x) / 2 - 80
    for ch_, k_ in ((csh, 0), (crd, 1)):
        px_, py_ = ch_.pin("t")
        qx_, qy_ = st_.pin("b", (px_ - (sxc - sw_ / 2)) / sw_)
        add(Wire([(px_, py_), (qx_, qy_)], t_lay, dur=0.01, width=20, lit=t_how + 0.1 * k_,
                 pulses=[(t_pay - 0.1 + 0.1 * k_, 0.5)], gold=2, bead=56))
    (bx0_, by0_), (bx1_, by1_) = csh.pin("b"), crd.pin("b")
    yb_ = ey + 470
    add(Wire([(bx0_, by0_), (bx0_, yb_), (bx1_, yb_), (bx1_, by1_)], t_lay, dur=0.01, width=22, lit=t_hands - 0.1,
             pulses=[(t_hands - 0.05 + 0.55 * k, 0.75) for k in range(int((E(87) + 0.2 - t_hands) / 0.55))], gold=2, bead=58))
    # -- right: per household, per year (Boston Fed, 2010): two gold bars on one zero line
    add(LitTxt("BOSTON FED  ·  2010 STUDY", ex + 1780, ey - 620, 110, t_lay, t_bos - 0.05, rgb=INK, dim_rgb=MUTE, align="right",
               track=0.07))
    y0z, kz, bw_ = ey + 260, 520 / F.CARD_GETS, 340
    xc_cash, xc_card = ex + 560, ex + 1330
    add(Rule((ex + 220, y0z), (ex + 1760, y0z), t_lay, dur=0.01, width=8, rgb=INK))
    add(Block(xc_cash - bw_ / 2, y0z + 4, xc_cash + bw_ / 2, y0z + 4 + F.CASH_PAYS * kz, t_lay, rgb=GHOST, dash=(26, 18),
              width=7, radius=10))
    add(Block(xc_card - bw_ / 2, y0z - 4 - F.CARD_GETS * kz, xc_card + bw_ / 2, y0z - 4, t_lay, rgb=GHOST, dash=(26, 18),
              width=7, radius=10))
    add(Block(xc_cash - bw_ / 2, y0z + 4, xc_cash + bw_ / 2, y0z + 4 + F.CASH_PAYS * kz, t_149 - 0.25, dur=0.35, rgb=GOLD,
              grow="down", radius=10))
    add(Block(xc_card - bw_ / 2, y0z - 4 - F.CARD_GETS * kz, xc_card + bw_ / 2, y0z - 4, t_1133 - 0.4, dur=0.5, rgb=GOLD,
              grow="up", radius=10))
    add(LitTxt("PAYS CASH", xc_cash, y0z - 60, 100, t_lay, t_hh - 0.05, track=0.05))
    add(LitTxt("PAYS BY CARD", xc_card, y0z + 120, 100, t_lay, t_cu - 0.05, track=0.05))
    add(Land(xc_cash, y0z + F.CASH_PAYS * kz + 230, 190, -F.CASH_PAYS, t_149 - 0.02, fmt=lambda v: F.CASH_PAYS_S, rgb=ACCENT,
             spin_from=t_lay))
    add(Land(xc_card, y0z - F.CARD_GETS * kz - 50, 190, F.CARD_GETS, t_1133 - 0.02, fmt=lambda v: F.CARD_GETS_S, rgb=ACCENT,
             spin_from=t_lay))
    add(Txt("PER HOUSEHOLD, PER YEAR", ex + 1780, ey - 530, 90, t_lay, rgb=MUTE, align="right", track=0.07))
    assert y0z - F.CARD_GETS * kz - 50 - 190 * 0.74 > ey - 530 + 30
    note(F.SRC_BOS, ex - 1780, ey + 745, t_lay + 0.1, align="left", max_w=3480)
    frame(L(85) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.2, light=(ex - 900, ey - 100), radius=2400)
    frame(t_one + 0.1, ex + 15, ey + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(ex - 900, ey - 50), radius=2400)
    frame(L(86) + 0.3, ex + 20, ey + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(ex - 200, ey + 150), radius=2700)
    frame(t_149 + 0.2, ex + 25, ey + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(ex + 700, ey + 250), radius=2400)
    frame(L(87) + 0.3, ex + 30, ey + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(ex + 1100, ey - 150), radius=2400)
    frame(E(87) - 0.1, ex + 30, ey + 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, light=(ex + 600, ey), radius=2800)

    # ================================================================ F  $15B a year, poorer to richer: lines 88-90
    fx, fy = ctx.st(5, 5)
    t_lay = L(88) - 0.5
    t_fed, t_move, t_15 = W(88, "Federal"), W(88, "move"), W(88, "fifteen")
    t_poor, t_rich2 = W(89, "poorer"), W(89, "richer")
    t_crit, t_rev, t_hood = W(90, "critics"), W(90, "reverse"), W(90, "Hood")
    add(Print("P04", fx - 1430, fy - 420, 700, rot=-1.0, t_in=t_lay, border=0.0, pin=False))
    add(Ping(fx - 1430, fy - 420, t_fed - 0.02, r=260, rings=1, sfx=False))
    note("PHOTO: THE FED'S ECCLES BUILDING", fx - 1780, fy - 110, t_lay + 0.1, align="left")
    xf = fx - 940
    add(Land(xf, fy - 320, 320, F.REDISTRIB / 1e9, t_15 - 0.02, fmt=lambda v: F.B(F.REDISTRIB, 0), rgb=ACCENT, align="left",
             spin_from=t_lay))
    xa = xf + tw(F.B(F.REDISTRIB, 0), 320, 0.03) + 50
    add(LitTxt("A YEAR", xa, fy - 400, 140, t_lay, t_15 + 0.1, align="left", track=0.05))
    add(LitTxt("MOVED BY REWARDS CARDS", xa, fy - 300, 90, t_lay, t_move - 0.05, rgb=MUTE, align="left", track=0.07))
    assert F.REDISTRIB_S == F.B(F.REDISTRIB, 0) + " A YEAR"
    add(LitTxt("FEDS WORKING PAPER 2023-007", fx + 1780, fy - 560, 100, t_lay, t_fed - 0.05, rgb=INK, dim_rgb=MUTE,
               align="right", track=0.07))
    add(LitTxt("THE AUTHORS' VIEWS, NOT THE FED'S", fx + 1780, fy - 470, 84, t_lay, t_fed, rgb=MUTE, dim_rgb=GHOST,
               align="right", track=0.07))
    # the flow: poorer areas -> richer areas, and the 15 pads of a year
    yfl = fy + 110
    kc = dict(name_size=110, sub_size=84, sub_gap=60)
    po = add(PartChip(fx - 1330, yfl, 780, 240, t_lay, "POORER AREAS", "LESS EDUCATED", lit_t=t_poor - 0.03, pins="r", **kc))
    ri = add(PartChip(fx + 1330, yfl, 780, 240, t_lay, "RICHER AREAS", "MORE EDUCATED", lit_t=t_rich2 - 0.03, pins="l", **kc))
    pulses = [(t_move - 0.1 + 0.6 * k, 0.9) for k in range(int((E(90) + 0.3 - t_move) / 0.6))]
    add(Wire([po.pin("r"), ri.pin("l")], t_lay, dur=0.01, width=60, lit=t_move - 0.05, pulses=pulses, gold=3, bead=100, head=130))
    n15 = F.REDISTRIB_PADS
    pw15 = n15 * 66 + (n15 - 1) * 18
    add(PadGrid(fx - pw15 / 2, yfl - 230, 15, 66, t_lay, n15, gap=18,
                fills=[(t_lay, 0, n15, "ghost", 0.0), (t_15 - 0.05, 0, n15, "gold", 0.6)]))
    add(Txt(F.UNIT, fx + 1780, fy + 745, 84, t_lay, rgb=MUTE, align="right", track=0.07))
    # Robin Hood's direction, drawn the other way, struck on "reverse"
    yrh = fy + 470
    add(Arrow((fx + 640, yrh), (fx - 640, yrh), t_lay, dur=0.01, width=14, head=70, rgb=GHOST, dash=(36, 26)))
    add(LitTxt("ROBIN HOOD", fx, yrh - 70, 110, t_lay, t_crit - 0.05, rgb=INK, dim_rgb=GHOST, track=0.07))
    add(Strike(fx - 700, yrh - 170, fx + 700, yrh + 40, t_rev - 0.05, dur=0.3, width=22, rgb=ACCENT))
    note("AGARWAL, PRESBITERO, SILVA & WIX", fx - 1780, fy + 640, t_lay + 0.1, align="left")
    note("FEDS 2023-007  ·  JAN 2023", fx - 1780, fy + 745, t_lay + 0.1, align="left")
    # the arrow out, DOWN the bus to U5
    vx, vy = ctx.along(5, 5)
    xo = fx
    add(Arrow((xo, fy + 660), (xo + vx * 400, fy + 660 + vy * 520), t_hood - 0.05, dur=0.45, width=20, head=85, rgb=ACCENT,
              sfx=True))
    frame(L(88) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.2, light=(fx - 900, fy - 300), radius=2500)
    frame(t_15 + 0.2, fx + 15, fy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(fx - 300, fy - 200), radius=2500)
    frame(L(89) + 0.2, fx + 20, fy + 5, SW, SH, zoom=Z * 1.025, rot=0.0, strength=0.2, light=(fx, fy + 100), radius=2800)
    frame(L(90) + 0.2, fx + 25, fy + 10, SW, SH, zoom=Z * 1.03, rot=-0.06, strength=0.2, light=(fx, fy + 400), radius=2700)
    # last key 0.15 s BEFORE the line ends: the camera leans down after the arrow, into the turn
    frame(E(90) - 0.15, fx + 20, fy + 40, SW, SH, zoom=Z * 1.035, rot=0.0, strength=0.2, light=(fx, fy + 300), radius=2800)
