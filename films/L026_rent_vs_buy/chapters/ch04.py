"""Chapter 4  IV · IN AND OUT  (lines 54-71).  Row 4 (y = 8,100), travelled RIGHT -> LEFT: stations 4A..4F at
x = 27,000, 21,600 ... 0 (A at the right end, next to J4; the arrow out points LEFT to U4).

The fees to get in and out, and the rules of the race. GREY / a hole / a missing button = money gone; TERRACOTTA = the
buyer; INDIGO = the renter; ONE BUTTON = $1,000; ONE PATCH = 1% of the price (as 2B's 100-patch square).

Stations (ctx.st(4, k), k = 0..5 in visiting order):
    A k=0  lines 54-56  THE TWO DOORS (3F's doors come back): each door's leaf is the home as 100 patches (5 x 20, one
                        patch = 1% of the price). IN: lit on "Getting in"; 3% lands on "closing", 3 patches marked and cut
                        out (holes) on "costs" (CLOSING COSTS · ASSUMPTION, = $12,657 · CHAPTER I). OUT: lit on "out",
                        "?%" breathes from "more"; 5.46 patches marked on "five" and 5.46% lands (AGENT COMMISSIONS ·
                        AVERAGE, CLEVER REAL ESTATE · 2026 EDITION lit on "survey"); on "six" the mark grows to 6 patches
                        and 6% lands (IN TOTAL · ASSUMPTION · AGENTS + OTHER COSTS); the 6 are cut out on "sell"
    B k=1  lines 57-58  THE SALE · YEAR 5: P05 (PHOTO: A FOR SALE SIGN (ILLUSTRATIVE)) left over 5 year-stitches sewn on
                        "five" (+3% A YEAR · ASSUMED); right: the buyer's house, VALUE IN YEAR 5 on "worth", $489K on
                        "four"; × 6% TO SELL on "Six", 29.3 horn buttons sew in, = $29K on "twenty-nine" and the buttons go
                        missing (GONE AT THE SALE)
    C k=2  lines 59-60  BOTH FEES: the buyer's house; $13K (on "thirteen": 12.7 missing buttons fill the TO BUY grid) +
                        $29K (B's 29.3 missing buttons, laid out) = $42K on "forty-two" (a marigold loop round both grids);
                        on "win" the 42 missing buttons turn to marigold rings waiting to be sewn back: TO WIN BACK
    D k=3  lines 61-63  WHAT HELPS: left, PRICES RISE (the home's value sewn year by year on "Rising") and LOAN SHRINKS
                        (the loan still owed, sewn on "paying"), the wedge between them = EQUITY; middle, RENT +3% A YEAR
                        (30 indigo year-bars grow from "rent") against the payment, one flat terracotta thread at $2,309
                        sewn on "mortgage", FIXED on "fixed"; right, C's 42 marigold rings: FEES · FIRST on "first", a
                        needle sews them back one by one from "Time", SLOWLY on "slowly" (an illustration)
    E k=4  lines 64-66  THE RULES: a big linen sampler; 30 year-stitches sewn on "Thirty"; THE RULES lit on "rules"; rule 1
                        (the household that pays less each month invests the gap) on "invests", AT 6% A YEAR on "six";
                        rule 2 (rent, prices, tax, insurance, repairs) on "Rent", +3% A YEAR on "three"; rule 3 NOT A
                        FORECAST on "Assumptions"; right column: the assumptions already on screen (20% down, 7.28%, 3% to
                        buy, repairs 1%, no PMI, no deduction)
    F k=5  lines 67-71  CASHING OUT: left, THE RENTER (house lit on "renter"), 15% on "fifteen", a piece flies into a TAX
                        envelope (IRS TOPIC 409); THE BUYER (house lit on "buyer"), 6% on "six", a piece flies into a TO
                        SELL pocket. Right, THE HOME'S PROFIT IF SOLD (this film's model): the $500,000 limit (MARRIED ·
                        IRS TOPIC 701) on "married"; the profit sewn year by year from "profit" (it starts below zero:
                        the fees); YEAR 29 on "end" (a ring where it passes $500,000); the $250,000 limit (SINGLE) on
                        "single", a cross-stitch X and YEAR 19 on "nineteen"; IF SINGLE: BREAK-EVEN YEAR 22 on "later";
                        the arrow out LEFT on "race"
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Nothing here may be added after
E(71) + 0.4; scene.py adds the turn (U4, J5).
"""
import kit
from kit import Txt
from engine import Print

from items import (ACCENT, ACCENT_DEEP, GHOST, GONE, INDIGO, INK, MUSLIN, MUTE, TERRA, TERRA_HI, Arrow, ButtonGrid, House,
                   LitTxt, Loop, PatchDoor, Patch, Piece, Ping, Pocket, Ring, Rule, Sampler, SewnCurve, StitchRun, Wedge,
                   XStitch, YearBars)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    CREAM = (242, 234, 216)

    # ================================================================ A  the two doors, as patches of the home: 54-56
    ax, ay = ctx.st(4, 0)
    t_lay = L(54) - 0.6                                  # 4A is 5,400 px from J4: not in the J hold
    t_gin, t_clo, t_cos = L(54) + 0.05, W(54, "closing"), W(54, "costs", nth=1)
    t_out, t_more = W(54, "out"), W(54, "more")
    t_surv, t_five = W(55, "survey"), W(55, "five")
    t_six, t_sell = W(56, "six"), W(56, "sell")
    head("THE FEES  ·  EACH DOOR = THE HOME IN 100 PATCHES  ·  ONE PATCH = 1% OF THE PRICE", ax - 1740, ay - 620, t_lay,
         align="left", max_w=3480)
    cell, gp = 42, 6
    dyb = ay + 560                                       # both doors stand on this sill
    dxi, dxo = ax - 1500, ax + 80
    add(PatchDoor(dxi, dyb, 5, 20, cell, gp, t_lay,
                  cuts=[(t_clo - 0.02, 0, F.BUY_PATCHES, "mark", 0.25), (t_cos + 0.25, 0, F.BUY_PATCHES, "hole", 0.3)]))
    add(PatchDoor(dxo, dyb, 5, 20, cell, gp, t_lay,
                  cuts=[(t_five - 0.05, 0, F.COMM_PATCHES, "mark", 0.4), (t_six - 0.02, F.COMM_PATCHES, F.SELL_PATCHES, "mark", 0.15),
                        (t_sell - 0.12, 0, F.SELL_PATCHES, "hole", 0.25)]))
    # IN: the text column
    ix = dxi + 280
    add(LitTxt("IN", ix, ay - 330, 220, t_lay, t_gin, rgb=INK, align="left", track=0.06))
    add(LitTxt("TO BUY", ix + tw("IN", 220, 0.06) + 50, ay - 330, 110, t_lay, t_gin + 0.15, rgb=MUTE, align="left",
               track=0.08))
    add(Land(ix, ay - 40, 280, F.BUY_COST * 100, t_clo - 0.02, fmt=lambda v: F.BUY_PCT_S, align="left", rgb=TERRA,
             spin_from=t_lay))
    add(LitTxt("CLOSING COSTS  ·  ASSUMPTION", ix, ay + 80, 96, t_lay, t_clo + 0.1, rgb=INK, align="left", track=0.06))
    add(LitTxt("= " + F.CLOSE_S + "  ·  CHAPTER I", ix, ay + 190, 96, t_lay, t_clo + 0.25, rgb=INK, align="left",
               track=0.05))
    add(LitTxt("3 PATCHES CUT OUT", ix, ay + 370, 92, t_lay, t_cos + 0.4, rgb=MUTE, align="left", track=0.06))
    # OUT: the text column
    ox = dxo + 280
    add(LitTxt("OUT", ox, ay - 330, 220, t_lay, t_out, rgb=INK, align="left", track=0.06))
    add(LitTxt("TO SELL", ox + tw("OUT", 220, 0.06) + 50, ay - 330, 110, t_lay, t_out + 0.15, rgb=MUTE, align="left",
               track=0.08))
    add(Land(ox, ay - 40, 280, F.SELL_COST * 100, t_six - 0.02, fmt=lambda v: F.SELL_PCT_S, align="left",
             rgb=ACCENT_DEEP, spin_from=t_more))
    add(LitTxt("IN TOTAL  ·  ASSUMPTION", ox, ay + 80, 96, t_lay, t_six + 0.1, rgb=INK, align="left", track=0.06))
    add(LitTxt("AGENTS + OTHER COSTS", ox, ay + 180, 84, t_lay, t_six + 0.2, rgb=MUTE, align="left", track=0.06))
    add(Land(ox, ay + 370, 170, F.COMMISSION * 100, t_five - 0.02, fmt=lambda v: F.COMMISSION_S, align="left", rgb=INK,
             spin_from=t_lay))
    add(LitTxt("AGENT COMMISSIONS", ox + tw(F.COMMISSION_S, 170, 0.03) + 40, ay + 370, 96, t_lay, t_five + 0.1,
               rgb=INK, align="left", track=0.05))
    add(LitTxt("AVERAGE  ·  CLEVER REAL ESTATE  ·  2026 EDITION", ox, ay + 470, 84, t_lay, t_surv, rgb=MUTE, align="left",
               track=0.06))
    note("3% TO BUY AND 6% TO SELL: THIS FILM'S ASSUMPTIONS  ·  " + F.COMMISSION_S + ": CLEVER REAL ESTATE, TRUE COST OF "
         "SELLING A HOME, 2026 EDITION (OCT 26, 2026)", ax, ay + 700, t_lay, max_w=3480)
    frame(L(54) + 0.5, ax - 10, ay, SW, SH, rot=-0.1, strength=0.28, light=(ax - 900, ay - 100), radius=2800)
    frame(t_cos + 0.4, ax - 14, ay + 4, SW, SH, zoom=Z * 1.008, rot=-0.06, strength=0.28, light=(ax - 900, ay), radius=2700)
    frame(t_more + 0.1, ax - 18, ay + 5, SW, SH, zoom=Z * 1.014, rot=-0.02, strength=0.28, light=(ax + 500, ay - 100),
          radius=2700)
    frame(L(55) + 0.4, ax - 22, ay + 6, SW, SH, zoom=Z * 1.02, rot=0.02, strength=0.28, light=(ax + 800, ay + 100),
          radius=2700)
    frame(L(56) + 0.3, ax - 28, ay + 8, SW, SH, zoom=Z * 1.03, rot=0.06, strength=0.28, light=(ax + 700, ay), radius=2700)
    frame(E(56) - 0.1, ax - 34, ay + 10, SW, SH, zoom=Z * 1.038, rot=0.1, strength=0.28, light=(ax + 300, ay + 100),
          radius=2900)

    # ================================================================ B  the sale in year 5: lines 57-58
    bx, by = ctx.st(4, 1)
    t_lay = L(57) - 0.5
    t_5, t_house, t_worth, t_4 = W(57, "five"), W(57, "house"), W(57, "worth"), W(57, "four")
    t_s6, t_29 = W(58, "Six"), W(58, "twenty-nine")
    head("THE SALE  ·  YEAR 5", bx - 1740, by - 620, t_lay, align="left")
    pw = 1340
    ph = pw * 505 / 1024
    px_, py_ = bx - 1740 + 40 + pw / 2, by - 230
    add(Patch(px_, py_, pw, ph, t_lay, rot=-0.7, pad=50))
    add(Print("P05", px_, py_, pw, rot=-0.7, t_in=t_lay, border=0.0, pin=False))
    note("PHOTO: A FOR SALE SIGN (ILLUSTRATIVE)", bx - 1740, by + 250, t_lay, align="left", max_w=1400)
    sx0, sx1, sy = bx - 1700, bx - 420, by + 460
    add(StitchRun(sx0, sx1, sy, F.SELL_YEAR, t_lay, sew_t=t_5 - 0.05, dur=0.6, width=30))
    add(Txt("YEAR 1", sx0, sy + 110, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    add(Txt("YEAR 5", sx1, sy + 110, 84, t_lay, rgb=MUTE, align="right", track=0.06))
    add(LitTxt(F.GROWTH_S + " A YEAR  ·  ASSUMED", (sx0 + sx1) / 2, sy - 70, 96, t_lay, t_house, rgb=ACCENT_DEEP, track=0.06))
    # right: the house, its value in year 5, the 6% to sell as missing buttons
    rx = bx - 160
    add(House(rx + 200, by - 80, 380, t_lay, rgb=TERRA, lit_t=t_house - 0.05, key=True, sfx=True))
    vx = rx + 470
    add(LitTxt("VALUE IN YEAR 5", vx, by - 400, 100, t_lay, t_worth, rgb=INK, align="left", track=0.06))
    add(Land(vx, by - 180, 250, F.value_5, t_4 - 0.02, fmt=lambda v: F.VALUE_5_S, align="left", rgb=TERRA,
             spin_from=t_lay))
    add(LitTxt("FROM " + F.PRICE_S + "  ·  " + F.GROWTH_S + " A YEAR", vx, by - 80, 84, t_lay, t_4 + 0.2, rgb=MUTE,
               align="left", track=0.05))
    add(LitTxt("× " + F.SELL_PCT_S + " TO SELL", rx, by + 170, 140, t_lay, t_s6, rgb=INK, align="left", track=0.05))
    add(Land(rx, by + 440, 250, F.sell_5, t_29 - 0.02, fmt=lambda v: "= " + F.SELL_5_S, align="left", rgb=ACCENT_DEEP,
             spin_from=t_lay))
    d_, g_ = 74, 14
    gx0 = bx + 1740 - (10 * d_ + 9 * g_)
    gy0 = by + 120
    add(ButtonGrid(gx0, gy0, 10, d_, t_lay, F.SELL_5_BTN, gap=g_,
                   fills=[(t_lay, 0, F.SELL_5_BTN, "ghost", 0.0), (t_s6 - 0.05, 0, F.SELL_5_BTN, "horn", 0.45),
                          (t_29 - 0.05, 0, F.SELL_5_BTN, "gone", 0.4)]))
    add(LitTxt("GONE AT THE SALE", gx0, gy0 + 3 * d_ + 2 * g_ + 120, 96, t_lay, t_29 + 0.2, rgb=INK, align="left",
               track=0.06))
    note(F.VALUE_5_S + " = " + F.PRICE_S + " + 3% A YEAR FOR 5 YEARS  ·  6% TO SELL: THIS FILM'S ASSUMPTION  ·  AN EXAMPLE, "
         "NOT A FORECAST", bx, by + 700, t_lay, max_w=3480)
    frame(L(57) + 0.45, bx - 10, by, SW, SH, rot=-0.1, strength=0.28, light=(bx - 900, by - 100), radius=2800)
    frame(t_5 + 0.5, bx - 14, by + 4, SW, SH, zoom=Z * 1.01, rot=-0.06, strength=0.28, light=(bx - 700, by + 200),
          radius=2700)
    frame(t_4 + 0.2, bx - 20, by + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.28, light=(bx + 400, by - 200),
          radius=2700)
    frame(L(58) + 0.3, bx - 26, by + 8, SW, SH, zoom=Z * 1.03, rot=0.05, strength=0.28, light=(bx + 600, by + 250),
          radius=2700)
    frame(E(58) - 0.1, bx - 32, by + 10, SW, SH, zoom=Z * 1.038, rot=0.1, strength=0.28, light=(bx + 700, by + 250),
          radius=2800)

    # ================================================================ C  both fees, to win back: lines 59-60
    cx, cy = ctx.st(4, 2)
    t_lay = L(59) - 0.5
    t_13, t_42, t_win = W(59, "thirteen"), W(59, "forty-two"), W(60, "win")
    head("BOTH FEES  ·  ONE BUTTON = $1,000", cx - 1740, cy - 620, t_lay, align="left")
    hx_, hb_ = cx - 1480, cy + 260
    add(House(hx_, hb_, 460, t_lay, rgb=TERRA, key=True))
    add(Txt(F.BUYER, hx_, hb_ + 170, 120, t_lay, rgb=TERRA, track=0.06))
    d_, g_ = 86, 18
    gi_w = 5 * d_ + 4 * g_
    go_w = 10 * d_ + 9 * g_
    gh = 3 * d_ + 2 * g_
    gy0 = cy - 220
    gxi = cx - 1080
    gxo = gxi + gi_w + 170
    add(ButtonGrid(gxi, gy0, 5, d_, t_lay, F.CLOSE_BTN, gap=g_,
                   fills=[(t_lay, 0, F.CLOSE_BTN, "ghost", 0.0), (t_13 - 0.05, 0, F.CLOSE_BTN, "gone", 0.35),
                          (t_win - 0.05, 0, F.CLOSE_BTN, "lost", 0.3)]))
    add(ButtonGrid(gxo, gy0, 10, d_, t_lay, F.SELL_5_BTN, gap=g_,
                   fills=[(t_lay, 0, F.SELL_5_BTN, "gone", 0.0), (t_win + 0.1, 0, F.SELL_5_BTN, "lost", 0.5)]))
    add(Txt("+", gxi + gi_w + 85, gy0 + gh / 2 + 50, 150, t_lay, rgb=INK))
    ey_ = gy0 - 120                                      # the sum above the grids
    add(Land(gxi, ey_, 200, F.closing, t_13 - 0.02, fmt=lambda v: F.CLOSE_K, align="left", rgb=(96, 92, 86),
             spin_from=t_lay))
    add(Txt(F.SELL_5_S, gxo, ey_, 200, t_lay, rgb=(96, 92, 86), align="left", track=0.03))
    add(LitTxt("TO BUY  ·  DAY ONE", gxi, gy0 + gh + 110, 92, t_lay, t_13 + 0.1, rgb=INK, align="left", track=0.06))
    add(Txt("TO SELL  ·  YEAR 5", gxo, gy0 + gh + 110, 92, t_lay, rgb=INK, align="left", track=0.06))
    qx = cx + 1740
    add(Land(qx, ey_ + 10, 300, F.fees_5, t_42 - 0.02, fmt=lambda v: "= " + F.FEES_5_S, align="right", rgb=ACCENT_DEEP,
             spin_from=t_lay))
    add(LitTxt("IN FEES  ·  IF SOLD IN YEAR 5", qx, ey_ + 110, 92, t_lay, t_42 + 0.15, rgb=INK, align="right", track=0.06))
    add(Loop(gxi - 60, gy0 - 50, gxo + go_w + 60, gy0 + gh + 50, t_42 + 0.05, radii=(70, 70, 70, 70), width=14, rgb=ACCENT,
             dur=0.5, dash=(40, 22)))
    add(Txt("TO WIN BACK", (gxi + gxo + go_w) / 2, cy + 400, 200, t_win - 0.02, rgb=ACCENT_DEEP, track=0.06))
    add(LitTxt("42 MARIGOLD RINGS: BUTTONS THE BUYER MUST SEW BACK", (gxi + gxo + go_w) / 2, cy + 510, 84, t_lay,
               t_win + 0.4, rgb=MUTE, track=0.05))
    note(F.CLOSE_K + " = 3% TO BUY (" + F.CLOSE_S + ")  ·  " + F.SELL_5_S + " = 6% OF " + F.VALUE_5_S + " IN YEAR 5  ·  BOTH "
         "THIS FILM'S ASSUMPTIONS", cx, cy + 700, t_lay, max_w=3480)
    frame(L(59) + 0.45, cx - 10, cy, SW, SH, rot=-0.1, strength=0.28, light=(cx - 500, cy - 100), radius=2900)
    frame(t_42 + 0.3, cx - 15, cy + 5, SW, SH, zoom=Z * 1.014, rot=-0.05, strength=0.28, light=(cx + 300, cy - 100),
          radius=2800)
    frame(L(60) + 0.3, cx - 22, cy + 6, SW, SH, zoom=Z * 1.026, rot=0.02, strength=0.28, light=(cx, cy + 200), radius=2800)
    frame(E(60) - 0.1, cx - 30, cy + 10, SW, SH, zoom=Z * 1.036, rot=0.08, strength=0.28, light=(cx, cy + 250),
          radius=2900)

    # ================================================================ D  what helps the buyer catch up: lines 61-63
    dx, dy = ctx.st(4, 3)
    t_lay = L(61) - 0.5
    t_ris, t_pay, t_loan = W(61, "Rising"), W(61, "paying"), W(61, "loan")
    t_rent, t_mort, t_fix = W(62, "rent"), W(62, "mortgage"), W(62, "fixed")
    t_first, t_time, t_slow = W(63, "first"), W(63, "Time"), W(63, "slowly")
    head("HOW THE BUYER CATCHES UP  ·  30 YEARS", dx - 1740, dy - 620, t_lay, align="left")
    base = dy + 380
    # left panel: the home's value rises, the loan shrinks, the wedge between them = equity
    lx0, lx1 = dx - 1700, dx - 640
    kx = (lx1 - lx0) / F.YEARS
    ky = 760 / 1_050_000
    xs = [lx0 + j * kx for j in range(F.YEARS + 1)]
    vy = [base - v * ky for v in F.VALUE_Y]
    by_ = [base - b * ky for b in F.BAL_Y]
    add(Rule((lx0 - 20, base), (lx1 + 20, base), t_lay, dur=0.01, width=8, rgb=GHOST))
    add(Txt("$0", lx0 - 30, base + 28, 84, t_lay, rgb=MUTE, align="right", track=0.04))
    add(Wedge(xs, vy, by_, t_pay, dur=0.9, rgb=TERRA_HI, alpha=0.5))
    add(SewnCurve(list(zip(xs, vy)), t_lay, sew_t=t_ris - 0.05, dur=1.0, rgb=TERRA, width=20))
    add(SewnCurve(list(zip(xs, by_)), t_lay, sew_t=t_pay - 0.05, dur=0.9, rgb=GONE, width=20))
    add(LitTxt("PRICES RISE", lx0, dy - 470, 110, t_lay, t_ris, rgb=TERRA, align="left", track=0.05))
    add(LitTxt(F.GROWTH_S + " A YEAR  ·  ASSUMED", lx0, dy - 380, 84, t_lay, t_ris + 0.2, rgb=MUTE, align="left", track=0.05))
    add(LitTxt("LOAN SHRINKS", lx0 + 40, dy + 305, 96, t_lay, t_pay, rgb=(96, 92, 86), align="left", track=0.05))
    add(LitTxt("EQUITY", xs[22], (vy[22] + by_[22]) / 2 + 40, 110, t_lay, t_loan + 0.2, rgb=TERRA, align="right",
               track=0.1, dim_rgb=MUSLIN))
    add(Txt(F.PRICE_S, lx0, vy[0] - 75, 84, t_lay, rgb=TERRA, align="left", track=0.03))
    add(Txt("YEAR 0", lx0, base + 110, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    add(Txt("YEAR 30", lx1, base + 110, 84, t_lay, rgb=MUTE, align="right", track=0.06))
    # middle panel: rent rises every year, the payment stays fixed (one scale: 0.12 px = $1)
    mx0, pitch, bw = dx - 420, 36, 26
    k_ = 0.12
    add(YearBars(mx0, base, pitch, bw, [r * k_ for r in F.RENT_Y], t_lay, t_rent - 0.05, dur=1.3, rgb=INDIGO))
    mx1 = mx0 + (F.YEARS - 1) * pitch + bw
    py_ = base - F.pmt * k_
    add(SewnCurve([(mx0 - 20, py_), (mx1 + 20, py_)], t_lay, sew_t=t_mort - 0.05, dur=0.6, rgb=TERRA, width=22, z=36))
    add(LitTxt("RENT", mx0, dy - 470, 110, t_lay, t_rent, rgb=INDIGO, align="left", track=0.05))
    add(LitTxt(F.GROWTH_S + " A YEAR", mx0 + tw("RENT", 110, 0.05) + 40, dy - 470, 96, t_lay, t_rent + 0.15, rgb=INDIGO,
               align="left", track=0.05))
    add(LitTxt("THE PAYMENT", mx0, dy - 370, 104, t_lay, t_mort, rgb=TERRA, align="left", track=0.05))
    add(LitTxt(F.PMT_S + "  ·  FIXED", mx0 + tw("THE PAYMENT", 104, 0.05) + 40, dy - 370, 104, t_lay, t_fix, rgb=ACCENT_DEEP,
               align="left", track=0.05))
    add(Txt("YEAR 1", mx0, base + 110, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    add(Txt("YEAR 30", mx1, base + 110, 84, t_lay, rgb=MUTE, align="right", track=0.06))
    # right panel: the fees come first; time sews the buttons back, slowly (an illustration)
    d_, g_ = 74, 16
    fcols = 6
    fw = fcols * d_ + (fcols - 1) * g_
    fx0, fy0 = dx + 1740 - fw, dy - 330
    add(ButtonGrid(fx0, fy0, fcols, d_, t_lay, F.FEES_5_BTN, gap=g_, sfx=False,
                   fills=[(t_lay, 0, F.FEES_5_BTN, "lost", 0.0), (t_time + 0.1, 0, 4, "buyer", 1.4)]))
    add(LitTxt("FEES", fx0, dy - 470, 110, t_lay, t_first - 0.1, rgb=INK, align="left", track=0.06))
    add(LitTxt("FIRST", fx0 + tw("FEES", 110, 0.06) + 40, dy - 470, 110, t_lay, t_first, rgb=ACCENT_DEEP, align="left",
               track=0.06))
    add(Ping(fx0 + fw / 2, fy0 + 3 * (d_ + g_), t_first + 0.05, r=330))
    add(LitTxt("SLOWLY", fx0 + fw / 2, fy0 + 7 * (d_ + g_) + 120, 130, t_lay, t_slow, rgb=ACCENT_DEEP, track=0.1))
    add(Txt("AN ILLUSTRATION", fx0 + fw / 2, base + 110, 84, t_lay, rgb=MUTE, track=0.05))
    note("VALUE: " + F.PRICE_S + " + 3% A YEAR  ·  LOAN: " + F.LOAN_S + " AT " + F.RATE_S + ", 30 YEARS  ·  RENT: " + F.RENT_S
         + " + 3% A YEAR  ·  THIS FILM'S MODEL", dx, dy + 700, t_lay, max_w=3480)
    frame(L(61) + 0.45, dx - 10, dy, SW, SH, rot=-0.1, strength=0.28, light=(dx - 1100, dy), radius=2700)
    frame(t_loan + 0.2, dx - 15, dy + 5, SW, SH, zoom=Z * 1.012, rot=-0.05, strength=0.28, light=(dx - 900, dy + 100),
          radius=2700)
    frame(L(62) + 0.3, dx - 20, dy + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.28, light=(dx + 100, dy), radius=2700)
    frame(L(63) + 0.25, dx - 26, dy + 8, SW, SH, zoom=Z * 1.03, rot=0.05, strength=0.28, light=(dx + 1100, dy),
          radius=2700)
    frame(E(63) - 0.1, dx - 32, dy + 10, SW, SH, zoom=Z * 1.038, rot=0.1, strength=0.28, light=(dx + 1000, dy + 100),
          radius=2900)

    # ================================================================ E  the rules, a sampler: lines 64-66
    ex, ey = ctx.st(4, 4)
    t_lay = L(64) - 0.5
    t_30, t_rules = W(64, "Thirty"), W(64, "rules")
    t_inv, t_6 = W(65, "invests"), W(65, "six")
    t_rent2, t_3, t_ass = W(66, "Rent"), W(66, "three"), W(66, "Assumptions")
    add(Sampler(ex, ey - 40, 3520, 1440, t_lay))
    add(LitTxt("THE RULES", ex, ey - 500, 200, t_lay, t_rules - 0.05, rgb=ACCENT_DEEP, track=0.12))
    add(Txt("OF THIS FILM'S RACE  ·  ASSUMPTIONS, LABELLED", ex, ey - 410, 84, t_lay, rgb=MUTE, track=0.08))
    sr0, sr1, sry = ex - 1500, ex + 1500, ey - 300
    add(StitchRun(sr0, sr1, sry, F.YEARS, t_lay, sew_t=t_30 - 0.05, dur=1.1, width=26))
    add(Txt("YEAR 1", sr0, sry + 90, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    add(LitTxt("30 YEARS  ·  ONE STITCH = ONE YEAR", ex, sry + 90, 84, t_lay, t_30 + 0.3, rgb=INK, track=0.06))
    add(Txt("YEAR 30", sr1, sry + 90, 84, t_lay, rgb=MUTE, align="right", track=0.06))
    rx0 = ex - 1550
    rows = [
        (ey - 60, "WHO PAYS LESS EACH MONTH INVESTS THE GAP", t_inv - 0.05, "EARNING " + F.RETURN_S + " YEARLY", t_6 - 0.02),
        (ey + 170, "RENT, PRICES, TAX, INSURANCE, REPAIRS", t_rent2, F.GROWTH_S + " YEARLY", t_3 - 0.02),
        (ey + 400, "AN EXAMPLE, NOT A FORECAST", t_ass - 0.05, "", None),
    ]
    for j, (ry_, txt, t_l, acc, t_a) in enumerate(rows):
        add(Ring(rx0 + 60, ry_ - 45, 62, t_lay, width=10, rgb=GHOST))
        add(Ring(rx0 + 60, ry_ - 45, 62, t_l, width=12, rgb=ACCENT, dur=0.3))
        add(LitTxt(str(j + 1), rx0 + 60, ry_ - 6, 100, t_lay, t_l, rgb=ACCENT_DEEP, track=0.0))
        add(LitTxt(txt, rx0 + 170, ry_, 120, t_lay, t_l, rgb=INK, align="left", track=0.04))
        if acc:
            add(LitTxt(acc, rx0 + 170, ry_ + 105, 104, t_lay, t_a, rgb=ACCENT_DEEP, align="left", track=0.06))
    # the right column: what is already on screen (from chapters I-III)
    cx2 = ex + 880
    add(Rule((cx2 - 90, ey - 140), (cx2 - 90, ey + 540), t_lay, dur=0.01, width=6, rgb=GHOST, dash=(22, 16)))
    add(Txt("SET EARLIER", cx2, ey - 90, 96, t_lay, rgb=MUTE, align="left", track=0.1))
    for j, s_ in enumerate((F.ASSUME["down"] + "  ·  " + F.RATE_S + " FIXED", F.ASSUME["buy"] + "  ·  " + F.ASSUME["sell"],
                            "REPAIRS 1% A YEAR", F.ASSUME["nopmi"], "NO INTEREST DEDUCTION", F.ASSUME["norins"])):
        add(Txt(s_, cx2, ey + 20 + j * 92, 84, t_lay, rgb=INK, align="left", track=0.04, max_w=ex + 1640 - cx2))
    frame(L(64) + 0.45, ex - 10, ey, SW, SH, rot=-0.1, strength=0.28, light=(ex, ey - 300), radius=2900)
    frame(t_rules + 0.2, ex - 14, ey + 4, SW, SH, zoom=Z * 1.01, rot=-0.06, strength=0.28, light=(ex - 300, ey - 250),
          radius=2800)
    frame(L(65) + 0.3, ex - 18, ey + 5, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(ex - 500, ey - 20),
          radius=2700)
    frame(L(66) + 0.3, ex - 24, ey + 6, SW, SH, zoom=Z * 1.027, rot=0.03, strength=0.28, light=(ex - 500, ey + 200),
          radius=2700)
    frame(t_ass + 0.2, ex - 30, ey + 8, SW, SH, zoom=Z * 1.034, rot=0.07, strength=0.28, light=(ex - 300, ey + 300),
          radius=2800)
    frame(E(66) - 0.1, ex - 34, ey + 10, SW, SH, zoom=Z * 1.04, rot=0.1, strength=0.28, light=(ex, ey + 200),
          radius=2900)

    # ================================================================ F  cashing out; the home's profit and the limits: 67-71
    fx, fy = ctx.st(4, 5)
    t_lay = L(67) - 0.5
    t_rntr, t_15, t_tax = W(67, "renter"), W(67, "fifteen"), W(67, "tax")
    t_buyr, t_s6 = W(68, "buyer"), W(68, "six")
    t_mar, t_prof, t_end = W(69, "married"), W(69, "profit"), W(69, "end")
    t_sing, t_19, t_later = W(70, "single"), W(70, "nineteen"), W(70, "later")
    t_race = W(71, "race")
    head("CASHING OUT", fx - 1740, fy - 620, t_lay, align="left")
    # left: the renter's tax, the buyer's 6%
    hxl, tx_ = fx - 1600, fx - 1420
    add(House(hxl, fy - 150, 250, t_lay, rgb=INDIGO, lit_t=t_rntr - 0.05))
    add(LitTxt(F.RENTER, tx_, fy - 470, 100, t_lay, t_rntr, rgb=INDIGO, align="left", track=0.06))
    add(Land(tx_, fy - 240, 230, F.CGT * 100, t_15 - 0.02, fmt=lambda v: F.CGT_S, align="left", rgb=ACCENT_DEEP,
             spin_from=t_lay))
    add(LitTxt("TAX ON THE GAINS", tx_, fy - 140, 92, t_lay, t_tax, rgb=INK, align="left", track=0.05))
    add(LitTxt("IRS TOPIC 409", tx_, fy - 50, 84, t_lay, t_tax + 0.1, rgb=MUTE, align="left", track=0.06))
    ex1, ey1, ew, eh = fx - 720, fy - 340, 340, 240
    add(Pocket(ex1, ey1, ew, eh, t_lay, part="front", rgb=INDIGO, kind="envelope", z=20))
    add(LitTxt("TAX", ex1, ey1 + 95, 92, t_lay, t_15 + 0.5, rgb=INK, track=0.1))
    add(Piece(ex1 - 70, ey1 - 60, ex1 + 70, ey1 + 30, t_15 + 0.1, rgb=INDIGO, dur=0.5,
              src=(hxl - 70, fy - 300, hxl + 70, fy - 210), z=24, t_out=t_15 + 0.75))
    hb2 = fy + 400
    add(House(hxl, hb2, 250, t_lay, rgb=TERRA, lit_t=t_buyr - 0.05, key=True))
    add(LitTxt(F.BUYER, tx_, fy + 90, 100, t_lay, t_buyr, rgb=TERRA, align="left", track=0.06))
    add(Land(tx_, fy + 320, 230, F.SELL_COST * 100, t_s6 - 0.02, fmt=lambda v: F.SELL_PCT_S, align="left", rgb=ACCENT_DEEP,
             spin_from=t_lay))
    add(LitTxt("TO SELL  ·  ASSUMPTION", tx_, fy + 420, 92, t_lay, t_s6 + 0.1, rgb=INK, align="left", track=0.05))
    ey2 = fy + 220
    add(Pocket(ex1, ey2, ew, eh, t_lay, part="front", rgb=TERRA, kind="pocket", z=20))
    add(LitTxt("FEES", ex1, ey2 + 95, 92, t_lay, t_s6 + 0.5, rgb=INK, track=0.1))
    add(Piece(ex1 - 70, ey2 - 60, ex1 + 70, ey2 + 30, t_s6 + 0.1, rgb=TERRA, dur=0.5,
              src=(hxl - 70, hb2 - 150, hxl + 70, hb2 - 60), z=24, t_out=t_s6 + 0.75))
    add(Rule((fx - 250, fy - 500), (fx - 250, fy + 560), t_lay, dur=0.01, width=6, rgb=GHOST, dash=(22, 16)))
    # right: the home's profit if sold, year by year, against the IRS limits
    cx0, cx1 = fx - 60, fx + 1640
    kxy = (cx1 - cx0) / F.YEARS
    zero = fy + 380
    kg = 760 / 560_000
    gx = [cx0 + j * kxy for j in range(F.YEARS + 1)]
    gy = [zero - g * kg for g in F.GAIN_Y]
    add(LitTxt("THE HOME'S PROFIT IF SOLD", cx0, fy - 520, 104, t_lay, t_prof, rgb=TERRA, align="left", track=0.05))
    add(Rule((cx0 - 20, zero), (cx1 + 20, zero), t_lay, dur=0.01, width=8, rgb=GHOST))
    add(Txt("$0", cx0 - 30, zero + 28, 84, t_lay, rgb=MUTE, align="right", track=0.04))
    y500, y250 = zero - F.EXCL_JOINT * kg, zero - F.EXCL_SINGLE * kg
    add(Rule((cx0, y500), (cx1, y500), t_lay, dur=0.01, width=8, rgb=GHOST, dash=(26, 18)))
    add(Rule((cx0, y500), (cx1, y500), t_mar - 0.05, dur=0.5, width=12, rgb=ACCENT, dash=(26, 18), z=40))
    add(LitTxt(F.EXCL_JOINT_S + "  ·  MARRIED  ·  IRS TOPIC 701", cx0, y500 - 40, 96, t_lay, t_mar, rgb=INK, align="left",
               track=0.05))
    add(Rule((cx0, y250), (cx1, y250), t_lay, dur=0.01, width=8, rgb=GHOST, dash=(26, 18)))
    add(Rule((cx0, y250), (cx1, y250), t_sing - 0.05, dur=0.5, width=12, rgb=ACCENT, dash=(26, 18), z=40))
    add(LitTxt(F.EXCL_SINGLE_S + "  ·  SINGLE", cx0, y250 - 40, 96, t_lay, t_sing, rgb=INK, align="left", track=0.05))
    add(SewnCurve(list(zip(gx, gy)), t_lay, sew_t=t_prof - 0.05, dur=2.0, rgb=TERRA, width=22))
    add(StitchRun(cx0, cx1, zero + 120, F.YEARS, t_lay, sew_t=t_prof - 0.05, dur=2.0, width=20, needle=False, sfx=False))
    add(Txt("YEAR 1", cx0, zero + 220, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    add(Txt("YEAR 30", cx1, zero + 220, 84, t_lay, rgb=MUTE, align="right", track=0.06))
    # year 29: the profit passes the married limit ("until almost the end")
    xj = cx0 + (F.Y_JOINT - 1 + (F.EXCL_JOINT - F.GAIN_Y[F.Y_JOINT - 1]) / (F.GAIN_Y[F.Y_JOINT] - F.GAIN_Y[F.Y_JOINT - 1])) * kxy
    add(Ring(xj, y500, 60, t_end - 0.05, width=12, rgb=ACCENT, dur=0.35))
    add(Land(min(xj, cx1 - 120), y500 - 95, 120, F.Y_JOINT, t_end - 0.02, fmt=lambda v: F.Y_JOINT_S, rgb=ACCENT_DEEP,
             spin_from=t_lay))
    # year 19: the single limit is passed; break-even a year later than the couple
    xs_ = cx0 + (F.Y_SINGLE - 1 + (F.EXCL_SINGLE - F.GAIN_Y[F.Y_SINGLE - 1]) / (F.GAIN_Y[F.Y_SINGLE] - F.GAIN_Y[F.Y_SINGLE - 1])) * kxy
    add(XStitch(xs_, y250, 110, t_19 - 0.05, width=26))
    add(Land(xs_ + 90, y250 + 140, 120, F.Y_SINGLE, t_19 - 0.02, fmt=lambda v: F.Y_SINGLE_S, align="left", rgb=ACCENT_DEEP,
             spin_from=t_lay))
    add(LitTxt("IF SINGLE: BREAK-EVEN", cx0, fy - 140, 104, t_lay, t_later - 0.05, rgb=INK, align="left", track=0.05))
    add(Land(cx0 + tw("IF SINGLE: BREAK-EVEN", 104, 0.05) + 40, fy - 140, 140, F.BE_SINGLE, t_later - 0.02,
             fmt=lambda v: F.BE_SINGLE_S, align="left", rgb=ACCENT_DEEP, spin_from=t_lay))
    note("15%: IRS TOPIC 409  ·  $250,000 / $500,000: IRS TOPIC 701  ·  PROFIT AFTER 3% TO BUY AND 6% TO SELL  ·  THIS FILM'S "
         "MODEL, AN EXAMPLE", fx, fy + 700, t_lay, max_w=3480)
    vx_, vy_ = ctx.along(4, 5)
    add(Arrow((fx - 1500, fy + 760), (fx - 1500 + vx_ * 560, fy + 760), t_race - 0.05, dur=0.45, width=20, head=85,
              rgb=ACCENT, sfx=True))
    frame(L(67) + 0.45, fx - 10, fy, SW, SH, rot=-0.1, strength=0.28, light=(fx - 1000, fy - 250), radius=2700)
    frame(t_15 + 0.4, fx - 13, fy + 3, SW, SH, zoom=Z * 1.006, rot=-0.08, strength=0.28, light=(fx - 1000, fy - 250),
          radius=2600)
    frame(L(68) + 0.2, fx - 16, fy + 4, SW, SH, zoom=Z * 1.012, rot=-0.05, strength=0.28, light=(fx - 1000, fy + 200),
          radius=2600)
    frame(L(69) + 0.3, fx - 20, fy + 5, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(fx + 700, fy - 200),
          radius=2700)
    frame(t_end + 0.1, fx - 24, fy + 6, SW, SH, zoom=Z * 1.024, rot=0.01, strength=0.28, light=(fx + 1000, fy - 200),
          radius=2700)
    frame(L(70) + 0.4, fx - 28, fy + 8, SW, SH, zoom=Z * 1.03, rot=0.04, strength=0.28, light=(fx + 700, fy),
          radius=2700)
    frame(t_later + 0.1, fx - 32, fy + 9, SW, SH, zoom=Z * 1.035, rot=0.07, strength=0.28, light=(fx + 300, fy - 150),
          radius=2800)
    # last key 0.15 s BEFORE the line ends: the camera follows the thread out (left) into the turn
    frame(E(71) - 0.15, fx - 60, fy + 20, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.28, light=(fx - 900, fy + 300),
          radius=2900)
