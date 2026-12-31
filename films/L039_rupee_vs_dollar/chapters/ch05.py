"""Chapter V · WHO WINS, WHO LOSES (lines 68-80; row 5, y = 12,000, running RIGHT; stations 5A..5F at x = 0 ... 27,000).

5A (68-70) ONE RUPEE MORE PER DOLLAR (chapter V's revealing move): the 23 Dec 2026 row (92.91 coins, FBIL) gets ONE peacock
           coin on "one" (+ ₹1, IF A DOLLAR COST ₹1 MORE · ILLUSTRATION); the camera pushes in on the added coin, then pulls
           back on "year of dollar flows" as two brass trays fill with tokens (a year's flows, ONE BRASS TOKEN = $1 BILLION):
           software exports $221.4 bn (FY2025-26, RBI survey; invoiced mainly in dollars) -> + ≈ ₹22,140 CRORE on
           "twenty-two"; money sent home $150.7 bn (World Bank, calendar 2025) -> + ≈ ₹15,071 CRORE on "fifteen"; each on
           paper, COMPUTED (EACH TOKEN ($1 BN) × ₹1 = ₹100 CRORE).
5B (71-72) WHO PAYS: petroleum imports $173.9 bn (FY2025-26, RBI) -> − ≈ ₹17,390 CRORE on "seventeen"; a cream slip sums the
           three; an ON PAPER · COMPUTED stamp slams on "paper"; REAL RESULTS DIFFER: contract terms, currency hedges, price
           changes, volumes; no company's gain or loss is shown.
5C (73)    AT THE PUMP · MAY 2026: two pump dials tick to +7.4% (petrol, on "seven") and +8.4% (diesel, on "eight"), each
           figure landing at once (RBI, 5 Jun 2026).
5D (74-75) A YEAR ABROAD: a generic suitcase; $50,000 · ONE YEAR OF STUDY ABROAD (ILLUSTRATION) on "fifty"; two price tags:
           ≈ ₹39.33 LAKH (2022 average rate ₹78.65, FBIL) on "thirty-nine", ≈ ₹46.45 LAKH (rate on 23 Dec 2026, ₹92.91, FBIL)
           on "forty-six"; +18% COMPUTED; P05 (suitcases at a baggage claim, credited).
5E (76-79) NOMINAL VS REAL (40 currencies, trade-weighted, 2015-16 = 100; FY2024-25; RBI Bulletin 23 Oct 2026): two brass
           bars from 0 start at the base 100; NEER shortens to 91.03 on "nine" (−9.0% · weaker), REER lengthens to 105.41 on
           "five" (+5.4% · stronger); the difference is prices: India's rose ≈ 16% more than its partners' (COMPUTED: REER ÷
           NEER); later, Sep 2026 (provisional): NEER 78.10 · REER 92.24.
5F (80)    QUESTION C, ANSWERED: a NEW ledger "C" untied and opened on "automatically"; in pencil: C · weaker = worse? / 1 · not
           by itself / 2 · speed matters (peacock, on "Speed"); ringed; WEAKER ≠ WORSE / BUT FAST FALLS HURT; NEXT: VI; the
           arrow out RIGHT.
Facts from ctx.F only (FILM, STAGE-2 and STAGE-3 BLOCKS); every figure lands at once on its word. No company named.
"""
import kit
from engine import Print

from items import (ACC, ACC_DK, ACC_LT, BRASS, FINK, FMUTE, GHOST, INK, AnswerLedger, Arrow, BrassBar, BrassTray, Bracket,
                   CoinRow, Dial, DropCoin, Ink, InkStamp, LitTxt, RateRule, Ring, Rule, Sheen, Slip, Suitcase, Tag,
                   TokenPile, Veil)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105

    def hold(t_a, t_b, x, y, z=Z, dz=0.012, light=None, strength=0.22, radius=None):
        """two keys (a slow drift in) that hold a station from t_a to t_b (odd rows drift RIGHT)"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x + 8, y + 4, zoom=z + dz, strength=strength, light=light, radius=radius)

    def slip(x, y, w, h, t_in, lit_t, title, subs=(), **k):
        return add(Slip(x, y, w, h, t_in, lit_t, title, subs, **k))

    def ink(text, x, y, size, t_in, lit_t=None, **k):
        return add(Ink(text, x, y, size, t_in, lit_t=lit_t, **k))

    def txt(text, x, y, size, t_in, rgb=FMUTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    def lit(text, x, y, size, t_in, lit_t, rgb=INK, align="left", font="condb", **k):
        return add(LitTxt(text, x, y, size, t_in, lit_t, font=font, align=align, rgb=rgb, **k))

    def fig(x, y, size, value, t, s, rgb=FINK, align="left", spin=None, **k):
        return add(ctx.Land(x, y, size, value, t, fmt=lambda v, s=s: s, align=align, rgb=rgb, spin_from=spin, **k))

    TS, TG = 34.0, 6.0                                         # ONE BRASS TOKEN = $1 BILLION (3D's size)

    # ======================================================================== 5A · ONE RUPEE MORE PER DOLLAR (68-70)
    x, y = ctx.st(5, 0)
    tA = L(68) - 0.8
    t68a, t68o, t68r, t68y = W(68, "add"), W(68, "one"), W(68, "rate"), W(68, "year")
    t69s, t69t = W(69, "Software"), W(69, "twenty-two")
    t70f, t70t = W(70, "Families"), W(70, "fifteen")
    t_pull = t68y
    ink(F.S5A_HEAD, x - 1830, y - 690, 118, t68a, lit_t=t68a, align="left")
    txt(F.UNIT_TOKEN, x + 1830, y - 700, 72, t_pull + 0.4, align="right")
    D = 30.0
    X0, YR = x - 1780, y - 450
    add(RateRule(X0, y - 540, D, 100, tA, step=10, label_size=68, h=28))
    row = add(CoinRow(X0, YR, D, [(tA, F.LATEST["rate"])], tA, groove=False, sfx=False))
    xc = row.x_of(F.LATEST["rate"]) + D / 2
    add(DropCoin(xc, YR, D * 0.46, t68o))
    add(Ring(xc, YR, 38, t68o + 0.3, width=6))
    fig(xc + 45, YR + 38, 110, 1, t68o, F.S5A_PLUS, rgb=ACC, spin=tA)
    txt(F.S5A_ROW[0], X0, y - 360, 72, tA, rgb=INK)
    txt(F.S5A_ROW[1], X0, y - 290, 66, tA)
    lit(F.S5A_PLUS_SUB[0], x + 380, y - 360, 72, tA, t68o + 0.2)
    lit(F.S5A_PLUS_SUB[1], x + 380, y - 290, 66, tA, t68o + 0.2, rgb=FMUTE)
    # two trays of a year's dollar flows: the tokens pop in on "year"
    NP = 16
    for (TX, n, labels, res_s, res_t, res_v, lab_t) in (
            (x - 1830, F.S5A_SW_N, F.S5A_SW, F.S5A_SW_R, t69t, F.S5_CR["sw"], t69s),
            (x + 60, F.S5A_REM_N, F.S5A_REM, F.S5A_REM_R, t70t, F.S5_CR["rem"], t70f)):
        ncol = int(-(-n // NP))
        tw = ncol * (TS + TG) - TG + 60
        add(BrassTray(TX, y - 200, tw, NP * (TS + TG) - TG + 60, tA))
        pile = add(TokenPile(TX + 30, y - 170, [(t_pull, n)], tA, s=TS, g=TG, n_per=NP, order="col", wave=0.8))
        pl, pt, pr, pb = pile.span()
        add(Sheen(pl - 10, pt - 10, pr + 10, pb + 10, res_t, dur=0.9))
        LX = TX + tw + 60
        ink(labels[0], LX, y - 120, 80, t_pull, lit_t=lab_t, ghost=True, font="condb", align="left", rgb=INK)
        for k, s in enumerate(labels[1:]):
            lit(s, LX, y - 45 + 72 * k, 72 if k == 0 else 66, t_pull + 0.4, t_pull + 0.4, rgb=FINK if k == 0 else FMUTE)
        fig(LX, y + 330, 100, res_v, res_t, res_s, rgb=ACC, spin=t_pull + 0.4)
        lit(F.S5_PAPER, LX, y + 405, 66, t_pull + 0.4, res_t + 0.2, rgb=FMUTE)
    lit(F.S5A_EACH, x - 1830, y + 640, 76, t_pull + 0.6, t_pull + 0.6, rgb=INK)
    # the camera holds, pushes in on the added coin ("to the rate"), then pulls back on "year of dollar flows"
    hold(L(68) + 0.4, t68o + 0.1, x, y, dz=0.004)
    ctx.frame(t68o + 0.65, x + 930, y - 430, zoom=2.4, strength=0.18)
    ctx.frame(t_pull - 0.05, x + 934, y - 428, zoom=2.44, strength=0.18)
    hold(t_pull + 0.85, E(70) - 0.2, x, y)

    # ======================================================================== 5B · WHO PAYS; ON PAPER (71-72)
    x, y = ctx.st(5, 1)
    tB = L(71) - 0.8
    t71p, t71s = W(71, "petroleum"), W(71, "seventeen")
    t72p, t72c, t72h, t72r, t72s = W(72, "paper"), W(72, "contracts"), W(72, "hedges"), W(72, "prices"), W(72, "shift")
    ink(F.S5B_HEAD, x - 1830, y - 690, 118, t71p, lit_t=t71p, align="left")
    txt(F.UNIT_TOKEN, x + 1830, y - 700, 72, tB, align="right")
    NP = 16
    ncol = int(-(-F.S5B_POL_N // NP))
    tw = ncol * (TS + TG) - TG + 60
    add(BrassTray(x - 1830, y - 520, tw, NP * (TS + TG) - TG + 60, tB))
    pile = add(TokenPile(x - 1800, y - 490, [(tB, F.S5B_POL_N)], tB, s=TS, g=TG, n_per=NP, order="col", sfx=False))
    pl, pt, pr, pb = pile.span()
    add(Sheen(pl - 10, pt - 10, pr + 10, pb + 10, t71s, dur=0.9))
    LX = x - 1830 + tw + 60
    ink(F.S5B_POL[0], LX, y - 440, 80, tB, lit_t=t71p, ghost=True, font="condb", align="left", rgb=INK)
    lit(F.S5B_POL[1], LX, y - 365, 72, tB, t71p, rgb=FINK)
    lit(F.S5B_POL[2], LX, y - 293, 66, tB, t71p, rgb=FMUTE)
    fig(LX, y - 120, 100, F.S5_CR["pol"], t71s, F.S5B_POL_R, rgb=ACC, spin=tB)
    lit(F.S5_PAPER, LX, y - 45, 66, tB, t71s + 0.2, rgb=FMUTE)
    # the slip that sums the three, and the stamp
    SX, SY, SW_, SH_ = x - 40, y - 330, 1870, 560
    slip(SX, SY, SW_, SH_, tB, tB, "", [], sfx=False)
    lit(F.S5B_RECAP[0], SX + 90, SY - 175, 76, tB, tB, rgb=INK)
    for k, (name, val) in enumerate(F.S5B_RECAP[1:]):
        lt = t71s if k == 2 else tB
        ry = SY - 80 + 95 * k
        lit(name, SX + 90, ry, 72, tB, lt, rgb=INK)
        if k == 2:
            fig(SX + SW_ - 70, ry, 80, F.S5_CR["pol"], t71s, val, rgb=ACC_DK, align="right", font="condb", spin=tB)
        else:
            lit(val, SX + SW_ - 70, ry, 80, tB, tB, rgb=ACC_DK, align="right")
    add(InkStamp(SX + 1330, SY + 250, [F.S5_PAPER], 92, t72p, rot=-6))
    # what really moves (no company named)
    MY = y + 330
    ink(F.S5B_MOVES[0], x - 1830, MY, 88, tB, lit_t=t72c, ghost=True, font="condb", align="left", rgb=INK)
    items = F.S5B_MOVES[1].split(" · ") + F.S5B_MOVES[2].split(" · ")
    for k, (s_, t_) in enumerate(zip(items, (t72c, t72h, t72r, t72s))):
        ink(s_, x - 1830 + 950 * (k % 2), MY + 115 + 100 * (k // 2), 88, tB, lit_t=t_, ghost=True, font="condb", align="left",
            rgb=ACC)
    ink(F.S5B_MOVES[3], x + 1830, MY + 330, 72, tB, lit_t=t72s, ghost=True, font="condb", align="right", rgb=FMUTE)
    hold(L(71) + 0.35, E(72) - 0.2, x, y)

    # ======================================================================== 5C · AT THE PUMP · MAY 2026 (73)
    x, y = ctx.st(5, 2)
    tC = L(73) - 0.8
    t73m, t73s, t73g = W(73, "May"), W(73, "seven"), W(73, "eight")
    t73p, t73d = W(73, "petrol"), W(73, "diesel")
    ink(F.S5C_HEAD, x - 1830, y - 690, 118, t73m, lit_t=t73m, align="left")
    pct = lambda v: f"{v:g}%"
    for (DX, data, t_name, t_fig) in ((x - 880, F.S5C_PETROL, t73p, t73s), (x + 880, F.S5C_DIESEL, t73d, t73g)):
        add(Dial(DX, y - 60, 440, tC, 0, 10, [(tC, 0.0), (t_fig, data[2])], step=1, lab=2, fmt=pct, move=0.35,
                 label_size=72))
        ink(data[0], DX, y + 190, 96, tC, lit_t=t_name, ghost=True, font="condb", align="center", rgb=INK)
        fig(DX, y + 580, 180, data[2], t_fig, data[1], rgb=ACC, align="center", spin=tC)
    txt(F.S5C_SRC[0] + " · " + F.S5C_SRC[1], x, y + 700, 72, tC, align="center")
    hold(L(73) + 0.35, E(73) - 0.2, x, y)

    # ======================================================================== 5D · A YEAR ABROAD (74-75)
    x, y = ctx.st(5, 3)
    tD = L(74) - 0.8
    t74f, t74y, t74t = W(74, "fifty-thousand-dollar"), W(74, "year"), W(74, "thirty-nine")
    t75t, t75f = W(75, "twenty-third"), W(75, "forty-six")
    ink(F.S5D_HEAD, x - 1830, y - 690, 118, t74y, lit_t=t74y, align="left")
    add(Suitcase(x - 900, y + 40, 1700, 860, tD))
    # two price tags: the rate rows show when the tag is tied on, the lakh figure lands on its word
    for (hx, rot, rows, t_tag, lt) in ((x - 1350, 3.0, F.S5D_T1, tD, t74t), (x - 450, -3.0, F.S5D_T2, t75t - 0.3, t75f)):
        add(Tag(hx, y - 420, 760, 420, t_tag, [(rows[0], 96, "fig", INK), (rows[1], 66, "condb", (104, 94, 86)),
                                              (rows[2], 72, "condb", INK)], lit_t=lt, rot=rot, drop_len=130,
                rows_lit=[lt, None, None]))
    slip(x - 1730, y + 360, 1650, 230, tD, t74f, F.S5D_USD[0] + " · " + F.S5D_USD[1], [F.S5D_USD[2]], size=76, sub_size=66,
         title_early=False, sub_fonts=["condb"], sub_rgbs=[ACC_DK])
    add(Print("P05", x + 1050, y - 290, 1460, rot=0.8, t_in=tD, pin=False, sfx=False))
    txt(F.S5D_PHOTO[0], x + 1780, y + 140, 72, tD, rgb=INK, align="right")
    txt(F.S5D_PHOTO[1], x + 1780, y + 215, 66, tD, align="right")
    fig(x + 1780, y + 470, 150, F.tuition_rise * 100, t75f + 0.5, F.S5D_RISE.split(" · ")[0], rgb=ACC, align="right",
        spin=tD)
    lit(F.S5D_RISE.split(" · ")[1] + " · THE SAME $50,000", x + 1780, y + 550, 66, t75f + 0.5, t75f + 0.5, rgb=FMUTE,
        align="right")
    hold(L(74) + 0.35, E(75) - 0.2, x, y)

    # ======================================================================== 5E · NOMINAL VS REAL (76-79)
    x, y = ctx.st(5, 4)
    tE = L(76) - 0.8
    t76r, t76i = W(76, "real"), W(76, "inflation")
    t77f, t77n, t77p = W(77, "forty"), W(77, "nine"), W(77, "plain")
    t78a, t78f = W(78, "after"), W(78, "five")
    t79k, t79h, t79i = W(79, "kept"), W(79, "higher"), W(79, "inflation")
    ink(F.S5E_HEAD[0], x - 1830, y - 690, 118, t76r, lit_t=t76r, align="left")
    ink(F.S5E_HEAD[1], x - 1830, y - 600, 76, t77f, lit_t=t77f, font="condb", align="left", rgb=INK)
    txt(F.S5E_SRC[0], x + 1830, y - 700, 72, tE, align="right")
    txt(F.S5E_SRC[1], x + 1830, y - 630, 66, tE, align="right")
    K = 25.0
    BX0 = x - 1780
    add(RateRule(BX0, y - 450, K, 110, tE, step=10, label_size=66, prefix="", major=2, h=28))
    X100 = BX0 + 100 * K
    add(Rule((X100, y - 420), (X100, y + 280), tE, dur=0.01, width=8, rgb=ACC, dash=(26, 18)))
    txt(F.S5E_BASE, X100 - 40, y - 335, 66, tE, rgb=ACC_DK, align="right")
    rows = ((F.S5E_NEER, y - 170, t77n, F.NEER_40["2024-25"], t77p), (F.S5E_REER, y + 170, t78f, F.REER_40["2024-25"], t78a))
    for (data, by, t_step, val, t_lab) in rows:
        ink(data[0], BX0, by - 105, 88, tE, lit_t=min(t_lab, t_step), ghost=True, font="condb", align="left", rgb=INK)
        add(BrassBar(BX0, by, 140, [(tE, 100 * K), (t_step, val * K)], tE, slide=0.5))
        add(Rule((BX0 + val * K + 20, by), (x + 930, by), t_step + 0.4, dur=0.3, width=4, rgb=FMUTE, dash=(10, 12)))
        fig(x + 960, by + 35, 130, val, t_step, data[1], rgb=ACC if val > 100 else FINK, spin=tE)
        lit(data[2], x + 960, by + 110, 72, t_step, t_step, rgb=ACC_DK if val > 100 else FMUTE)
    txt(F.S5E_WHAT, BX0, y + 380, 76, t76i, rgb=INK)
    add(Bracket(BX0 + F.NEER_40["2024-25"] * K, BX0 + F.REER_40["2024-25"] * K, y, t79k, tick=-50, width=10))
    for k, s in enumerate(F.S5E_GAP):
        lit(s, BX0, y + 480 + 78 * k, 80 if k == 0 else 72, t79k if k == 0 else t79h, t79k if k == 0 else t79h,
            rgb=(INK, ACC_DK, FMUTE)[k])
    t79f = W(79, "fall")
    lit(F.S5E_LATER[0], x + 1830, y + 560, 72, t79f, t79f, rgb=FMUTE, align="right")
    lit(F.S5E_LATER[1], x + 1830, y + 640, 72, t79f, t79f, rgb=INK, align="right")
    hold(L(76) + 0.35, E(79) - 0.15, x, y)

    # ======================================================================== 5F · QUESTION C, ANSWERED; NEXT: VI (80)
    x, y = ctx.st(5, 5)
    tF = L(80) - 0.8
    t80a, t80o, t80s = W(80, "automatically"), W(80, "worse"), W(80, "Speed")
    t_openC = t80a
    ink(F.S5F_HEAD, x - 1830, y - 690, 118, tF, align="left")
    LX, LY = x - 1380, y - 240
    add(AnswerLedger(LX, LY, 900, 620, tF, "C", lit_t=tF, open_t=t_openC))
    for k, (s, tk) in enumerate(zip(F.S5F_PAGE, (t_openC + 0.45, t80o, t80s))):
        ink(s, LX - 335, LY - 175 + 110 * k, 72, tk, lit_t=tk, font="hand", align="left", worn=False, track=0.0,
            rgb=ACC if k == 2 else FINK)
    add(Ring(LX, LY, 520, t80o + 0.3, width=10, ry=375))
    slip(x - 1830, y + 420, 1600, 330, tF, t80o + 0.2, F.S5F_SLIP[0], [F.S5F_SLIP[1], F.S5F_SLIP[2]], size=96,
         sub_size=80, sub_fonts=["condb", "condb"], sub_rgbs=[INK, ACC_DK])
    ink(F.S5F_BIG[0], x + 1830, y - 380, 200, t80o, lit_t=t80o, font="fig", align="right", rgb=FINK, track=0.0)
    ink(F.S5F_BIG[1], x + 1830, y - 170, 200, t80o, lit_t=t80o, font="fig", align="right", rgb=ACC, track=0.0)
    ink(F.S5F_BIG[2], x + 1830, y + 10, 110, t80s, lit_t=t80s, font="head", align="right", rgb=INK)
    ink(F.S5F_NEXT, x + 1830, y + 645, 100, tF, lit_t=t80s + 0.4, align="right", font="head", rgb=INK)
    add(Arrow((x + 1320, y + 705), (x + 1820, y + 705), E(80) - 0.05, dur=0.4, width=14, head=64, rgb=ACC))
    hold(L(80) + 0.1, E(80) - 0.15, x, y)
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(80) + 0.1, strength=0.30))
