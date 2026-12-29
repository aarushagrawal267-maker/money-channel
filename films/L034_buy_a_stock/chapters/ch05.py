"""Chapter 5  V · THE BILL  (lines 73-85: a contract note for our ₹10,000, bought and sold at the same price with zero
brokerage, line by line with every rate and its effective date; about ₹38 in all, under 0.4 %, ₹20 of it STT (OPEN
QUESTION B answered); brokerage of ₹20 or 0.1 %: about ₹69; the flat DP charge; four round trips a month: about ₹1,800 a
year; tax on gains, one dated line; "fast, cheap, but is it safe?").  Row 5 (y = 16,800), travelled LEFT -> RIGHT:
stations 5A..5F at x = 0, 5400 ... 27,000 (the dock is each tray's TOP-RIGHT corner: kept free).

Stations (ctx.st(5, k), k = 0..5 in visiting order):
    A k=0  lines 73-77  CONTRACT NOTE · AN EXAMPLE (RATES AS OF 29 DEC 2026 · NO BROKER NAMED · SCENARIO A · ZERO DELIVERY
                        BROKERAGE); 2A's slip BUY · YOURS ₹100.00 #0417 clipped to it; the note unrolls from its paper roll
                        on "contract" and each row inks in on its word, the amount landing at once with its rate and
                        effective date beside it: BUY / SELL 100 × ₹100.00 = ₹10,000.00 ("ten", "sold"; SAME PRICE),
                        BROKERAGE ₹0.00 ("zero"), STT · BUY / SELL ₹10.00 (0.1 % ON DELIVERY · UNCHANGED FROM 1 APR 2026),
                        STAMP DUTY · BUY ONLY ₹1.50 (0.015 % · FROM 1 JUL 2020), EXCHANGE + SEBI ₹0.63 (NSE ₹307/CR FROM 1
                        MAR 2026 + SEBI ₹10/CR · EACH SIDE), GST ₹0.11 (18 % ON EXCHANGE + SEBI CHARGES), DP CHARGE · SELL
                        ₹15.34 (PER SCRIP SOLD · INCL. GST); the source line NSE CIRCULARS 27 FEB & 31 MAR 2026
    B k=1  lines 78-79  TOTAL · SCENARIO A ₹37.59 on "thirty-eight", UNDER 0.4 % on "under" (COMPUTED); THE TRADE · ₹10,000 as
                        a bar at TRUE SCALE with the bill as a 12-px orange sliver at its end: the camera pushes in on the
                        sliver, pulls back as a magnifier is set on it and the bill is drawn MAGNIFIED (STT ₹20.00 · DP
                        ₹15.34 · STAMP 1.50 · EXCH. + SEBI 0.63 · GST 0.11); ₹20 = STT (OVER HALF · ≈ 53 % · COMPUTED) on
                        "twenty", the STT block lit; 1C's OPEN QUESTION B (ring B) stamped ANSWERED on "S T T"
    C k=2  lines 80-81  ONE ROUND TRIP · TWO TARIFFS (AS PUBLISHED BY LARGE BROKERS · 29 DEC 2026 · BOTH BARS ON ONE SCALE):
                        SCENARIO A · ZERO DELIVERY BROKERAGE ₹37.59 and SCENARIO B · BROKERAGE ₹20 OR 0.1 % PER ORDER, THE
                        LOWER · MIN ₹5,
                        its bar drawn on "whichever", ≈ ₹69 (₹69.45 · ≈ 0.7 %) on "sixty-nine"; the two STT blocks lit and
                        looped: THE SAME ₹20 OF STT IN BOTH; SMALL · FOR ONE ROUND TRIP on "small"
    D k=3  line 82      DP CHARGE: FLAT · ₹15.34 PER SCRIP SOLD on "flat"; 1 SQUARE = 1 % OF THE SALE: two 10 x 10 grids, a
                        ₹10,000 sale (≈ 0.15 %: a sliver of one square, on "flat") and a ₹1,000 sale (≈ 1.5 %: one and a
                        half squares, on "one and a half"), both COMPUTED
    E k=4  line 83      A YEAR OF ROUND TRIPS · ILLUSTRATION: a year planner that 48 small receipts fly into (4 A MONTH, × 12 =
                        48 ROUND TRIPS); ≈ ₹1,800 A YEAR on "eighteen" (COMPUTED · 48 × ₹37.59 = ₹1,804 · ARITHMETIC
                        ILLUSTRATION · NOT A STRATEGY)
    F k=5  lines 84-85  CAPITAL-GAINS TAX · LISTED SHARES, the one dated line RATES AS ANNOUNCED 23 JUL 2024 · NOT TAX ADVICE;
                        a holding-period ruler at true scale (0-24 months, the 12-month mark): SHORT-TERM 20 % on "twenty",
                        LONG-TERM 12.5 % on "twelve", FIRST ₹1.25 LAKH A YEAR OF LONG-TERM GAINS: EXEMPT on "one point two
                        five"; FAST (tick) on "fast" · CHEAP (tick) on "cheap" · SAFE? on "But (is it safe?)"; the orange
                        arrow out RIGHT
Every number comes from ctx.F (facts.py, the STAGE-3 BLOCK); facts land at once ("?" until spoken); bars, grids and slips
are pictures on stated scales. Nothing is keyed after E(85) + 0.4; scene.py adds the turn (U5, J6).
"""
import kit
from kit import Txt

from items import (ACCENT, ACCENT_DEEP, DIMTXT, GHOST, INK, MUTE, Arrow, Bracket, CalendarSlips, Check, InkStamp, LitTxt,
                   Loop, Magnifier, MonthRuler, NoteSheet, PaperClip, PctGrid, Ring, Rule, Slip, SplitBar, TickBox, Veil)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, note = ctx.add, ctx.frame, ctx.note
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731

    def hold(t_a, t_b, x, y, z0=0.885, z1=0.900, dx=10.0, light=None, mid=None):
        frame(t_a, x, y, zoom=z0, strength=0.24, light=light)
        for (tm, lm) in (mid or []):
            u = (tm - t_a) / (t_b - t_a)
            frame(tm, x + dx * u, y + 4 * u, zoom=z0 + (z1 - z0) * u, strength=0.24, light=lm)
        frame(t_b, x + dx, y + 4, zoom=z1, strength=0.24, light=light if not mid else mid[-1][1])

    def tag(text, x, y, t, size=96, rgb=ACCENT, align="left", text_rgb=(255, 250, 244)):
        tg = kit.Tag(text, 0, 0, size, t, rgb=rgb, text_rgb=text_rgb)
        tg.x = x + (tg.width(res) / 2 if align == "left" else -tg.width(res) / 2)
        tg.y = y
        return add(tg)

    def land(x, y, size, text, t, spin_from, font="fig", rgb=INK, align="left", **k):
        return add(ctx.Land(x, y, size, 0, t, fmt=lambda v, s_=text: s_, spin_from=spin_from, font=font, rgb=rgb,
                            align=align, track=0.0, **k))

    STEEL_DK, BROK, PALE, DPC = (64, 70, 78), (96, 102, 110), (206, 200, 188), (132, 138, 146)

    # ================================================================ A  the contract note, line by line: lines 73-77
    ax, ay = ctx.st(5, 0)
    ta = L(73) - 0.6
    t_contract, t_ten, t_sold, t_zero = W(73, "contract"), W(73, "ten"), W(73, "sold"), W(73, "zero")
    lits = [t_ten, t_sold, t_zero, W(74, "ten"), W(74, "ten", nth=1), W(75, "one"), W(76, "sixty-three"), W(76, "eleven"),
            W(77, "fifteen")]
    add(Txt(F.NOTE_HEAD_S, ax - 1750, ay - 675, 120, ta, rgb=INK, align="left", track=0.05))
    tag(F.EXAMPLE_TAG_S, ax - 1750 + tw(F.NOTE_HEAD_S, 120, "cond", 0.05) + 50, ay - 768, ta, size=96)
    note(F.NOTE_META1_S, ax - 1750, ay - 582, ta, size=84, align="left", rgb=INK)
    note(F.NOTE_META2_S, ax - 1750, ay - 497, ta, size=84, align="left", rgb=INK)
    NW, NH = 3460.0, 1120.0
    rows = [(lab, rate, amt, lt) for (lab, rate, amt), lt in zip(F.NOTE_TABLE, lits)]
    add(NoteSheet(ax, ay - 380 + NH / 2, NW, NH, ta, rows, t_contract - 0.1, (80.0, 1060.0, NW - 80.0), 122.0, 108.0, dur=1.2,
                  label_size=92, rate_size=80, amt_size=100, foot=F.SRC_LEVIES))
    ours = [s_ for s_ in F.SLIPS if s_[4]][0]                          # 2A's slip: BUY · YOURS ₹100.00 #0417
    SX, SY = ax + 500, ay - 545
    add(Slip([(ta, SX, SY, -3.0)], ta, ours[0], F.SLIP_PRICE_S[ours[1]], ours[2], ours[3], stamp_t="pre",
             tag=(F.YOURS_S, ta), lit=[(t_ten, None)], sfx=False))
    add(PaperClip(SX - 392, SY - 92, ta, size=190, rot=-3))
    ctx.hop(5, 0, L(73) + 0.35)
    hold(L(73) + 0.45, E(77) - 0.05, ax, ay, light=(ax - 600, ay - 400),
         mid=[(lits[3] - 0.5, (ax - 300, ay + 10)), (lits[5] - 0.4, (ax - 300, ay + 230)), (lits[6] - 0.5, (ax, ay + 330)),
              (lits[8] - 0.5, (ax + 200, ay + 560))])

    # ================================================================ B  ≈ ₹38, under 0.4 %, ₹20 of it STT: lines 78-79
    bx, by = ctx.st(5, 1)
    tb = L(78) - 0.6
    t38, t_under, t20, t_stt = W(78, "thirty-eight"), W(78, "under"), W(79, "twenty"), W(79, "S T T")
    # 1C's open question B (ring B as 1C drew it)
    RBX, RBY = bx - 1690, by - 640
    add(Ring(RBX, RBY, 62, tb, width=10, rgb=ACCENT, dur=0.01))
    add(LitTxt("B", RBX, RBY + 32, 92, tb, tb, rgb=ACCENT_DEEP, dim_rgb=ACCENT_DEEP, font="sten", track=0.0))
    add(Txt(F.OPEN_B_HEAD_S, RBX + 110, RBY - 22, 80, tb, rgb=MUTE, align="left", track=0.06))
    add(Txt(F.LOOP_B_CARD[2], RBX + 110, RBY + 75, 96, tb, rgb=INK, align="left", track=0.04))
    add(InkStamp(F.ANSWERED_S, bx - 180, by - 600, 96, t_stt, rot=-5))
    # the total (left)
    add(Txt(F.TOTAL_LBL_S, bx - 1750, by - 330, 84, tb, rgb=MUTE, align="left", track=0.06))
    land(bx - 1750, by - 110, 220, F.BILL_A_S, t38, tb, rgb=ACCENT_DEEP)
    xu = bx - 1750 + tw(F.BILL_A_S, 220, "fig", 0.0) + 60
    land(xu, by - 110, 130, F.BILL_A_PCT, t_under, tb, rgb=INK)
    add(LitTxt(F.TOTAL_PCT_NOTE_S, bx - 1750, by - 15, 80, t_under, t_under, rgb=MUTE, dim_rgb=MUTE, align="left", track=0.05))
    # the trade at true scale; the bill a sliver at its end
    BX0, BW_, BY_ = bx - 1700, 3300.0, by + 380
    scale = BW_ / F.TRADE_VALUE
    add(Txt(F.TRADE_BAR_S, BX0, by + 250, 96, tb, rgb=INK, align="left", track=0.05))
    note(F.TRUE_SCALE_S, BX0 + tw(F.TRADE_BAR_S, 96, "cond", 0.05) + 50, by + 250, tb, size=80, align="left")
    add(SplitBar(BX0, BY_, 110, [dict(v=F.TRADE_VALUE - F.a_rt, rgb=(150, 156, 162)), dict(v=F.a_rt, rgb=(150, 156, 162), lit_t=t38)],
                 scale, tb, tb, dur=0.01, sfx=False))
    XS = BX0 + BW_                                                    # the sliver's right end
    land(XS - 190, by + 545, 110, F.BILL_A_S, t38, tb, rgb=ACCENT_DEEP, align="right")
    land(XS - 250 - tw(F.BILL_A_S, 110, "fig", 0.0), by + 545, 90, F.BILL_A_PCT, t_under, tb, rgb=INK, align="right")
    # magnified: the bill's blocks on a stretched scale
    MX0, MW, MY = bx - 250, 1550.0, by - 140
    t_mag = 318.45
    blocks = [dict(v=F.MAG_BLOCKS[0][1], rgb=STEEL_DK, label=F.MAG_STT_S, lit_t=t20), dict(v=F.MAG_BLOCKS[1][1], rgb=DPC, label=F.MAG_DP_S),
              dict(v=F.MAG_BLOCKS[2][1], rgb=PALE)]
    add(SplitBar(MX0, MY, 120, blocks, MW / F.a_rt, t_mag, t_mag + 0.1, dur=0.5, label_size=80))
    add(Magnifier(XS - 6, BY_, 140, t_mag, call=(MX0 + MW - 2, MY + 60, MX0 + MW, MY + 60, t_mag + 0.05)))
    add(LitTxt(F.MAG_S, MX0, by + 20, 80, t_mag + 0.1, t_mag + 0.1, rgb=MUTE, dim_rgb=MUTE, align="left", track=0.06))
    add(LitTxt(F.MAG_SMALL_S, MX0 + MW, by + 105, 80, t_mag + 0.1, t_mag + 0.1, rgb=MUTE, dim_rgb=MUTE, align="right", track=0.05))
    land(MX0, by - 330, 140, F.STT_S, t20, tb, rgb=ACCENT_DEEP)
    add(LitTxt(F.OVER_HALF_S, MX0 + tw(F.STT_S, 140, "fig", 0.0) + 50, by - 330, 80, t20, t20, rgb=MUTE, dim_rgb=MUTE, align="left",
               track=0.05))
    ctx.hop(5, 1, L(78) + 0.35)
    frame(L(78) + 0.45, bx, by, zoom=0.885, strength=0.24, light=(bx - 900, by - 100))
    ctx.cam(t38 + 0.45, XS - 380, BY_ + 30, 1.80, radius=900, strength=0.22, light=(XS, BY_))
    ctx.cam(t_under + 0.75, XS - 382, BY_ + 28, 1.83, radius=900, strength=0.22, light=(XS, BY_))
    frame(t_mag + 0.75, bx + 4, by + 1, zoom=0.890, strength=0.24, light=(bx + 600, by - 100))
    frame(t_stt - 0.2, bx + 8, by + 3, zoom=0.895, strength=0.24, light=(bx + 200, by - 250))
    frame(E(79) - 0.05, bx + 10, by + 4, zoom=0.90, strength=0.24, light=(bx - 900, by - 500))

    # ================================================================ C  scenario B on one scale: lines 80-81
    cx, cy = ctx.st(5, 2)
    tc = L(80) - 0.6
    t_brok, t_which, t_same, t69, t_small = W(80, "brokerage"), W(80, "whichever"), W(80, "same"), W(80, "sixty-nine"), W(81, "small")
    add(Txt(F.TARIFF_HEAD_S, cx - 1750, cy - 680, 104, tc, rgb=INK, align="left", track=0.05))
    note(F.SRC_TARIFFS, cx - 1750, cy - 590, tc, size=80, align="left")
    note(F.ONE_SCALE_S, cx + 1750, cy - 220, tc, size=80, align="right", rgb=INK)
    SC = 40.0                                                         # ₹1 = 40 px for both bars
    X0 = cx - 1750
    AY, BYY = cy - 250, cy + 160
    add(Txt(F.SCEN_A_LBL_S, X0, AY - 115, 96, tc, rgb=INK, align="left", track=0.04))
    lab = F.BAR_LBL
    add(SplitBar(X0, AY, 150, [dict(v=F.BAR_A[0][1], rgb=STEEL_DK, label=lab["STT"], lit_t=t_same),
                               dict(v=F.BAR_A[1][1], rgb=PALE), dict(v=F.BAR_A[2][1], rgb=DPC, label=lab["DP_A"])],
                 SC, tc, tc, dur=0.01, label_size=80, sfx=False))
    add(Txt(F.A_EXACT_S, X0 + F.a_rt * SC + 60, AY + 38, 110, tc, rgb=INK, align="left", track=0.0, font="fig"))
    add(LitTxt(F.SCEN_B_LBL_S, X0, BYY - 115, 96, tc, t_brok, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
    add(SplitBar(X0, BYY, 150, [dict(v=F.BAR_B[0][1], rgb=STEEL_DK, label=lab["STT"], lit_t=t_same),
                                dict(v=F.BAR_B[1][1], rgb=BROK, label=lab["BROKERAGE"]), dict(v=F.BAR_B[2][1], rgb=PALE),
                                dict(v=F.BAR_B[3][1], rgb=DPC, label=lab["DP_B"])],
                 SC, tc, t_which, dur=0.9, label_size=80))
    xb = X0 + F.b_rt * SC + 60
    land(xb, BYY + 50, 150, F.B_TOTAL_S, t69, tc, rgb=ACCENT_DEEP)
    add(LitTxt(F.B_EXACT_S, xb, BYY + 150, 80, t69, t69, rgb=MUTE, dim_rgb=MUTE, align="left", track=0.05))
    for yy in (AY, BYY):                                              # the identical STT block, looped in both bars
        add(Loop(X0 - 26, yy - 96, X0 + 20 * SC + 26, yy + 96, t_same, radii=(26, 26, 26, 26), width=10, dur=0.45, dash=(26, 18)))
    add(LitTxt(F.STT_BOTH_S, X0, cy + 400, 84, tc, t_same, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left", track=0.05))
    note(F.SMALL_KEY_S, cx + 1750, cy + 400, tc, size=80, align="right")
    add(LitTxt(F.SMALL_S, X0, cy + 600, 120, tc, t_small, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left", track=0.05))
    ctx.hop(5, 2, L(80) + 0.35)
    hold(L(80) + 0.45, E(81) - 0.05, cx, cy, light=(cx - 800, cy - 300),
         mid=[(t_which - 0.3, (cx - 200, cy + 150)), (t69 - 0.3, (cx + 900, cy + 150)), (t_small - 0.3, (cx - 900, cy + 500))])

    # ================================================================ D  the DP charge is flat: line 82
    dx, dy = ctx.st(5, 3)
    td = L(82) - 0.6
    t_flat, t_1k, t_15 = W(82, "flat"), W(82, "one-thousand"), W(82, "one and a half")
    add(LitTxt(F.DP_HEAD_S, dx - 1750, dy - 660, 110, td, t_flat, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
    tag(F.GRID_UNIT_S, dx - 1750, dy - 575, td, size=84, rgb=INK)
    CELL, GAP = 70.0, 10.0
    G1X, G2X, GY = dx - 1650, dx + 150, dy - 330
    add(PctGrid(G1X, GY, CELL, td, [(F.DP_CELLS[0], t_flat)], gap=GAP))
    add(PctGrid(G2X, GY, CELL, td + 0.05, [(F.DP_CELLS[1], t_15)], gap=GAP))
    GS = 10 * (CELL + GAP) - GAP
    add(Txt(F.SALE_10K_S, G1X, GY + GS + 150, 104, td, rgb=INK, align="left", track=0.04))
    add(LitTxt(F.SALE_1K_S, G2X, GY + GS + 150, 104, td, t_1k, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
    land(G1X + GS + 110, dy - 120, 150, F.DP_10K_PCT_S, t_flat, td, rgb=INK)
    add(LitTxt(F.COMPUTED, G1X + GS + 110, dy - 20, 80, t_flat, t_flat, rgb=MUTE, dim_rgb=MUTE, align="left", track=0.05))
    add(LitTxt(F.DP_10K_NOTE_S, G1X + GS + 110, dy + 65, 80, t_flat, t_flat, rgb=MUTE, dim_rgb=MUTE, align="left", track=0.05))
    land(G2X + GS + 110, dy - 120, 200, F.DP_1K_PCT_S, t_15, td, rgb=ACCENT_DEEP)
    add(LitTxt(F.COMPUTED, G2X + GS + 110, dy - 20, 80, t_15, t_15, rgb=MUTE, dim_rgb=MUTE, align="left", track=0.05))
    add(LitTxt(F.DP_1K_NOTE_S, G2X + GS + 110, dy + 65, 80, t_15, t_15, rgb=MUTE, dim_rgb=MUTE, align="left", track=0.05))
    ctx.hop(5, 3, L(82) + 0.35)
    hold(L(82) + 0.45, E(82) - 0.05, dx, dy, light=(dx - 900, dy - 200), mid=[(t_1k - 0.2, (dx + 700, dy))])

    # ================================================================ E  four round trips a month: line 83
    ex, ey = ctx.st(5, 4)
    te = L(83) - 0.6
    t_month, t_10k, t_18 = W(83, "month"), W(83, "ten thousand"), W(83, "eighteen")
    add(Txt(F.CAL_HEAD_S, ex - 1750, ey - 680, 104, te, rgb=INK, align="left", track=0.05))
    note(F.ILLUSTRATION, ex - 1750, ey - 590, te, size=80, align="left", rgb=INK)
    s0, s1 = L(83) + 0.55, t_18 - 0.35
    add(CalendarSlips(ex - 760, ey + 120, 1980, 1080, te, F.CAL_MONTHS, F.PER_MONTH, s0, s1))
    RX = ex + 380
    add(LitTxt(F.PER_MONTH_S, RX, ey - 300, 130, te, t_month, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
    add(LitTxt(F.TRIPS_YEAR_S, RX, ey - 175, 96, te, s1, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
    add(LitTxt(F.SAME_10K_S, RX, ey - 85, 80, te, t_10k, rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    land(RX, ey + 170, 230, F.FREQ_FIG_S, t_18, te, rgb=ACCENT_DEEP)
    add(LitTxt(F.FREQ_UNIT_S, RX, ey + 300, 120, te, t_18, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left", track=0.04))
    add(LitTxt(F.FREQ_NOTE_S, RX, ey + 410, 80, t_18, t_18, rgb=MUTE, dim_rgb=MUTE, align="left", track=0.05))
    ctx.hop(5, 4, L(83) + 0.35)
    hold(L(83) + 0.45, E(83) - 0.05, ex, ey, light=(ex - 700, ey + 100), mid=[(t_18 - 0.3, (ex + 900, ey + 150))])

    # ================================================================ F  tax on gains; fast, cheap, safe?: lines 84-85
    fx, fy = ctx.st(5, 5)
    tf = L(84) - 0.6
    t_within, t20b, t_after, t12, t125 = W(84, "within"), W(84, "twenty"), W(84, "after"), W(84, "twelve"), W(84, "one point two five")
    t_fast, t_cheap, t_safe = W(85, "fast"), W(85, "cheap"), W(85, "But")      # SAFE? from "But is it safe?": the
    # question starts 0.57 s before "safe", so the box holds about 0.9 s before the turn (the line's last word)
    add(Txt(F.CGT_HEAD_S, fx - 1750, fy - 680, 104, tf, rgb=INK, align="left", track=0.05))
    note(F.CGT_DATE_S, fx - 1750, fy - 590, tf, size=84, align="left", rgb=INK)
    note(F.CGT_SRC_S, fx - 1750, fy - 505, tf, size=80, align="left")
    RX0, RX1, RY_ = fx - 1650, fx + 1350, fy - 250
    ru = add(MonthRuler(RX0, RX1, RY_, F.MONTHS_RULER, tf, mark=12, mark_t=t_after))
    add(Bracket(RX0 + 10, ru.px(12) - 20, RY_ - 100, t_within, tick=40, dur=0.4, width=12))
    add(Bracket(ru.px(12) + 20, RX1 - 10, RY_ - 100, t_after, tick=40, dur=0.4, width=12))
    add(LitTxt(F.ST_LBL_S, RX0, fy + 30, 84, tf, t_within, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    land(RX0, fy + 280, 250, F.ST_RATE_S, t20b, tf, rgb=ACCENT_DEEP)
    XL = ru.px(12) + 60
    add(LitTxt(F.LT_LBL_S, XL, fy + 30, 84, tf, t_after, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    land(XL, fy + 280, 250, F.LT_RATE_S, t12, tf, rgb=ACCENT_DEEP)
    XE = XL + tw(F.LT_RATE_S, 250, "fig", 0.0) + 70
    add(LitTxt(F.EXEMPT1_S, XE, fy + 175, 84, tf, t125, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
    add(LitTxt(F.EXEMPT2_S, XE, fy + 270, 84, tf, t125, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
    for i, (word, tl, mark, rgb) in enumerate(((F.FAST_S, t_fast, "tick", INK), (F.CHEAP_S, t_cheap, "tick", INK),
                                                (F.SAFE_S, t_safe, "?", ACCENT_DEEP))):
        x_ = fx - 1550 + i * 1150
        add(TickBox(x_, fy + 560, 130, tf, tl, mark=mark))
        add(LitTxt(word, x_ + 110, fy + 610, 130, tf, tl, rgb=rgb, dim_rgb=DIMTXT, font="sten", align="left", track=0.02))
    ctx.hop(5, 5, L(84) + 0.35)
    hold(L(84) + 0.45, E(85) - 0.15, fx, fy, light=(fx - 900, fy - 200),
         mid=[(t12 - 0.3, (fx + 700, fy + 100)), (t_fast - 0.4, (fx - 400, fy + 450))])
    add(Arrow((fx + 1820, fy - 600), (fx + 2650, fy - 600), E(85) - 0.05, dur=0.35, width=18, head=60, rgb=ACCENT))
    add(Veil(ctx.board, fx - 1950, fy - 900, fx + 1950, fy + 900, E(85) + 0.25, strength=0.30))
