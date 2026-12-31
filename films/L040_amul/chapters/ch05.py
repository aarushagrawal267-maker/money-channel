"""Chapter V · AMUL TODAY (lines 69-77; row 5, y = 12,000, running RIGHT; stations 5A..5F at x = 0 ... 27,000).

5A (69-71) ITS OWN BOOKS: the date first: FY2025-26 on "twenty", RELEASED 5 APR 2026 · GCMMF on "fifth"; two closed ledgers
           (GCMMF / AMUL BRAND), two measures, two labels: the first opens on "own": GCMMF'S OWN SALES · THE FEDERATION ALONE,
           ₹73,450 CRORE on "seventy-three", +11.4% on "eleven" (on ₹65,911 crore, FY2024-25); the second opens on
           "Everything": AMUL BRAND · GCMMF + MEMBER UNIONS, OVER ₹1 LAKH CRORE on "over", OVER $10 BILLION on the second
           "Over"; each with FY2025-26 · GCMMF · 5 APR 2026; TWO MEASURES · NEVER ADDED TOGETHER.
5B (72)    1A'S POOLS RETURN: 36 LAKH FARMERS on "thirty-six", 18 UNIONS on "eighteen" and one Olympic pool of milk; on
           "three" 3.1 CRORE L A DAY lands and the other pools pop in to 12.4 (= 12.4 POOLS on "litres"; the milk glows neel);
           the 1948 day ringed as a speck on pool 1.
5C (73)    IN REAL TERMS: ONE brass coin = GCMMF's 1973 turnover in 2025 rupees (₹121 crore then, ≈ ₹4,780 crore); 15.4
           coins for FY2025-26 (₹73,450 crore) arrive on "federation's sales"; ≈ 15× AFTER INFLATION (COMPUTED · CPI, WORLD
           BANK) on "fifteen"; the 1973 coin ringed on "first".
5D (74-75) WHERE THE RUPEES GO: a bar of 100 squares (₹100 paid by consumers); 80 light neel and 80% lands on "eighty" with
           TO FARMERS, GCMMF SAYS · GCMMF STATEMENT · 11 NOV 2026 · GCMMF'S OWN FIGURE · NOT AN AUDIT; GCMMF's own words on a
           RECREATION card (as reported, 11 Nov 2026); ANSWER B, PART 2: a NEW sealed can B is cut open on "farmers" and
           ringed (B · PART 2 OF 2); NOT AN AUDIT underlined on "audit". No turnover × 80%, no per-farmer income, no profit.
5E (76)    INDIA'S MILK (chapter V's revealing move): the camera arrives pushed in on ONE big milk drop (253.81 MILLION
           TONNES, BAHS 2026); on "one" it splits into 20 drops, ONE lit neel, and the camera pulls back: ≈ 1 LITRE IN 20 ·
           OF ALL MILK MADE IN INDIA (COMPUTED · APPROXIMATE, with the arithmetic).
5F (77)    hand-off: the pattern's stamp (why it worked) and a still-sealed can C (where it falls short: LIMITS · OPENED IN
           VI); NEXT: VI · WHY IT WORKED and the neel arrow out RIGHT; the station sinks back.
Facts from ctx.F only (FILM, STAGE-2 and STAGE-3 BLOCKS); every "today" figure carries its date and source; every figure
lands at once on its word. The Short 098's drawings are NOT reused; no logo, mascot or brand colours.
"""
import kit

from items import (ACC, ACC_DK, FINK, FMUTE, INK, MUTE, Arrow, Chit, CoinRow, DropSplit, Ledger, LitTxt, Paint, PartCoin,
                   Ping, PoolGrid, RecCardLate, RecCard, Ring, Rule, SealedCan, SquareBar, StampPrints, Veil)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105                                               # the station zoom (a 3660 x 1580 box in the safe area)

    def hold(t_a, t_b, x, y, z=Z, dz=0.012, light=None, strength=0.22, radius=None):
        """two keys (a slow drift in) that hold a station from t_a to t_b (odd rows drift RIGHT)"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x + 8, y + 4, zoom=z + dz, strength=strength, light=light, radius=radius)

    def chit(x, y, w, h, t_in, lit_t, title, subs=(), **k):
        return add(Chit(x, y, w, h, t_in, lit_t, title, subs, **k))

    def paint(text, x, y, size, t_in, lit_t=None, **k):
        return add(Paint(text, x, y, size, t_in, lit_t=lit_t, **k))

    def txt(text, x, y, size, t_in, rgb=FMUTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    def land(x, y, size, s, t, rgb=FINK, align="left", font="fig", q_from=None, **k):
        """a fact that lands at once on its word (no roll; '?' for each digit from q_from)"""
        return add(ctx.Land(x, y, size, 1, t, fmt=lambda v, s_=s: s_, align=align, rgb=rgb, font=font, spin_from=q_from, **k))

    # ======================================================================== 5A · ITS OWN BOOKS: TWO MEASURES, TWO LEDGERS (69-71)
    x, y = ctx.st(5, 0)
    tA = L(69) - 0.8
    t69a, t69y, t69f = W(69, "Amul"), W(69, "twenty"), W(69, "fifth")
    t70o, t70s, t70e = W(70, "own"), W(70, "seventy-three"), W(70, "eleven")
    t71e, t71o, t71O = W(71, "Everything"), W(71, "over"), W(71, "Over", nth=1)
    paint(F.S5A_HEAD, x - 1830, y - 650, 118, tA, lit_t=t69a, ghost=True, align="left")
    paint(F.S5A_FY, x - 1830, y - 495, 130, t69y - 0.3, lit_t=t69y, rgb=ACC, font="head", align="left")
    txt(F.S5A_REL, x - 1010, y - 505, 84, t69f, rgb=FINK)
    LW, LH, LY = 1680, 760, y + 175
    books = [(x - 930, t70o - 0.45, "GCMMF", F.S5A_L1, F.S5A_L1_FIG, t70s, F.S5A_L1_UP, t70e, F.S5A_L1_PREV),
             (x + 930, t71e - 0.15, "AMUL BRAND", F.S5A_L2, F.S5A_L2_FIG, t71o, F.S5A_L2_USD, t71O, None)]
    for (lx, t_open, cover, (title, sub), fig, t_fig, fig2, t_fig2, note) in books:
        add(Ledger(lx, LY, LW, LH, tA, t_open, cover=cover, cover_size=96))
        t_pg = t_open + 0.35
        txt(title, lx - 660, LY - 225, 84, t_pg, rgb=ACC_DK)
        txt(sub, lx - 660, LY - 153, 70, t_pg, rgb=MUTE)
        land(lx, LY + 70, 150 if len(fig) < 15 else 130, fig, t_fig, rgb=INK, align="center", q_from=t_pg, spin_rgb=MUTE)
        land(lx, LY + 215, 100 if fig2.startswith("OVER") else 110, fig2, t_fig2, rgb=ACC_DK, align="center", q_from=t_pg,
             spin_rgb=MUTE)
        if note:
            txt(note, lx, LY + 290, 66, t_fig2, rgb=MUTE, align="center", font="cond")
        txt(F.S5A_SRC, lx, y + 640, 66, t_fig, align="center", font="cond")
    txt(F.S5A_TWO[0] + " · " + F.S5A_TWO[1], x, y + 725, 70, t71o + 0.4, rgb=FINK, align="center")
    ctx.frame(L(69) + 0.40, x, y, zoom=Z, strength=0.22, light=(x, y - 100))
    ctx.frame(t70o - 0.3, x + 4, y + 2, zoom=Z + 0.003, strength=0.22, light=(x - 900, y + 100))
    ctx.frame(t71e - 0.3, x + 10, y + 4, zoom=Z + 0.006, strength=0.22, light=(x - 300, y + 100))
    ctx.frame(E(71) - 0.2, x + 16, y + 6, zoom=Z + 0.010, strength=0.22, light=(x + 900, y + 100))

    # ======================================================================== 5B · 36 LAKH · 18 UNIONS · 3.1 CRORE L = 12.4 POOLS (line 72)
    x, y = ctx.st(5, 1)
    tB = L(72) - 0.8
    t72f, t72e, t72t, t72L = W(72, "Thirty-six"), W(72, "eighteen"), W(72, "three"), W(72, "litres")
    t_rev = t72L + 0.25                                      # the pull-back ends: all 12.4 pools in view
    land(x - 1830, y - 540, 160, F.S5B_FARMERS[0], t72f, rgb=ACC, q_from=tB)
    txt(F.S5B_FARMERS[1], x - 1830, y - 455, 96, t72f, rgb=FINK, font="head")
    land(x - 1830, y - 260, 160, F.S5B_UNIONS[0], t72e, q_from=tB)
    txt(F.S5B_UNIONS[1], x - 1830, y - 175, 96, t72e, rgb=FINK, font="head")
    txt(F.S5B_SRC, x - 1830, y - 105, 66, t72f, font="cond")
    land(x - 1830, y + 120, 110, F.S5B_LITRES, t72t, q_from=tB)
    land(x - 1830, y + 250, 120, F.S5B_POOLS, t72L, rgb=ACC, font="head")
    P0X, P0Y, PW = x - 420, y - 640, 520.0
    add(PoolGrid(P0X, P0Y, PW, F.POOLS_TODAY, tB, t72t, cols=4, gap=40.0, wave=0.9, first=1, glow_t=t72L))
    txt(F.S5B_UNIT[0] + " · " + F.S5B_UNIT[1], P0X + 4 * PW + 3 * 40.0, y + 640, 66, t_rev, align="right", font="cond")
    tile = PW / 50.0 * F.CAN_SIDE_M                          # the 1948 can at true scale on pool 1 (a speck)
    P1Y = P0Y
    add(Ring(P0X + 8 + tile / 2, P1Y + 8 + tile / 2, 6, t_rev, width=12, rgb=ACC))
    add(Ring(P0X + 8 + tile / 2, P1Y + 8 + tile / 2, 46, t_rev + 0.1, width=8, rgb=ACC))
    txt(F.S5B_SPECK[0] + " · " + F.S5B_SPECK[1], P0X + 60, P0Y - 45, 66, t_rev + 0.1, rgb=FINK)
    hold(L(72) + 0.35, E(72) - 0.2, x, y, light=(x - 300, y))

    # ======================================================================== 5C · ≈ 15× THE FIRST YEAR, AFTER INFLATION (line 73)
    x, y = ctx.st(5, 2)
    tC = L(73) - 0.8
    t73i, t73f, t73x, t73y = W(73, "inflation"), W(73, "federation"), W(73, "fifteen"), W(73, "first")
    paint(F.S5C_HEAD, x - 1830, y - 650, 118, tC, lit_t=t73i, ghost=True, align="left")
    a_, b_, c_ = F.S5C_1973
    txt(a_, x - 1830, y - 420, 84, tC, rgb=FINK)
    txt(b_, x - 1830, y - 350, 76, tC, rgb=FMUTE)
    txt(c_, x - 1830, y - 285, 70, tC, rgb=FINK)
    CX0, CR, CP = x - 560, 80.0, 180.0
    add(CoinRow(CX0, y - 380, 1, CR, tC, sfx=False))
    a_, b_, c_ = F.S5C_NOW
    txt(a_, x - 1830, y + 40, 84, tC, rgb=FINK)
    txt(b_, x - 1830, y + 110, 76, tC, rgb=FMUTE)
    txt(c_, x - 1830, y + 175, 66, tC, font="cond")
    nfull = int(F.S5C_COINS)
    add(CoinRow(CX0, y + 20, nfull, CR, t73f, wave=0.9, cols=8, pitch=CP))
    add(PartCoin(CX0 + (nfull % 8) * CP, y + 20 + (nfull // 8) * CP, CR, F.S5C_COINS - nfull, t73f + 0.95))
    txt(F.S5C_COIN, CX0 - CR, y + 360, 66, tC, font="cond")
    land(x + 1830, y - 120, 220, F.S5C_X[0], t73x, rgb=ACC, align="right", q_from=tC)
    txt(F.S5C_X[1], x + 1830, y - 30, 84, t73x, rgb=FINK, align="right")
    txt(F.S5C_X[2], x + 1830, y + 35, 66, t73x, align="right", font="cond")
    add(Ring(CX0, y - 380, 125, t73y, width=12, rgb=ACC))
    hold(L(73) + 0.35, E(73) - 0.2, x, y)

    # ======================================================================== 5D · WHERE THE RUPEES GO; ANSWER B, PART 2 (lines 74-75)
    x, y = ctx.st(5, 3)
    tD = L(74) - 0.8
    t74m, t74e, t74c, t74f = W(74, "money"), W(74, "eighty"), W(74, "consumers"), W(74, "farmers")
    t75o, t75a = W(75, "own"), W(75, "audit")
    paint(F.S5D_HEAD, x - 1830, y - 650, 118, tD, lit_t=t74m, ghost=True, align="left")
    add(SquareBar(x - 1830, y - 545, 20, 5, 66, 12, tD, F.S5_SHARE, t74e - 0.05, wave=0.6))
    txt(F.S5D_BAR, x - 1830, y - 60, 70, tD)
    land(x - 1830, y + 190, 210, F.S5D_80, t74e, rgb=ACC, q_from=tD)
    txt(F.S5D_80_SUB, x - 1830, y + 285, 84, t74e, rgb=FINK)
    txt(F.S5D_80_SRC, x - 1830, y + 350, 66, t74e, font="cond")
    txt(F.S5D_OWN[0], x - 1830, y + 450, 76, t74e, rgb=FINK)
    txt(F.S5D_OWN[1], x - 1830, y + 560, 104, t74e, rgb=ACC, font="head")
    add(Rule((x - 1830, y + 590), (x - 1830 + 780, y + 590), t75a - 0.05, dur=0.45, width=12, rgb=ACC))
    hq = RecCard.need_h(len(F.S5D_Q), 76)
    add(RecCardLate(x + 990, y - 780 + hq / 2, 1680, hq, tD, F.S5D_Q, t74e, header=F.S5D_Q_HDR, footer=F.RECREATION, size=76,
                    hi=[(1, t74e + 0.1), (2, t74c + 0.05)], header_size=66))
    scB = add(SealedCan(x + 360, y + 360, 150, tD, "B", lit_t=t74m, open_t=t74f))
    add(Ring(x + 360, y + 360, 270, t74f + 0.35, width=12, rgb=ACC))
    chit(x + 680, y + 360, 1150, 330, t74f - 0.1, t74f + 0.2, F.S5D_ANS[0], [F.S5D_ANS[1], F.S5D_ANS[2]], size=92, sub_size=80,
         sub_fonts=["condb", "cond"], sub_rgbs=[INK, ACC_DK], title_rgb=ACC_DK)
    hold(L(74) + 0.35, E(75) - 0.2, x, y)
    ctx.answer_B2 = scB

    # ======================================================================== 5E · ≈ 1 LITRE IN 20 OF INDIA'S MILK (line 76)
    x, y = ctx.st(5, 4)
    tE = L(76) - 0.8
    t76h, t76o = W(76, "handles"), W(76, "one")
    t_rev = t76o + 0.9                                       # the pull-back ends (chapter V's revealing move)
    paint(F.S5E_HEAD, x - 1830, y - 650, 118, t76o + 0.5, lit_t=t76o + 0.5, ghost=True, align="left")
    txt(F.S5E_YEAR, x - 1830, y - 575, 66, t76o + 0.6, font="cond")
    add(DropSplit(x - 1000, y + 10, 300, tE, t76o, n=20, cols=10, pitch=170, r=60, lit=1, gx=x - 1750, gy=y - 130, wave=0.7))
    txt("INDIA: " + F.S5E_ALL[0], x - 1000, y + 430, 84, tE, rgb=FINK, align="center")
    txt(F.S5E_DROP, x - 1810, y + 210, 66, t76o + 0.6, font="cond")
    txt(F.S5E_GCMMF[0], x - 1810, y - 330, 76, t76o + 0.3, rgb=FINK)
    txt(F.S5E_GCMMF[1], x - 1810, y - 265, 66, t76o + 0.3, font="cond")
    land(x + 1830, y - 250, 170, F.S5E_ONE, t76o, rgb=ACC, align="right", q_from=tE)
    txt(F.S5E_ONE_SUB, x + 1830, y - 150, 84, t76o, rgb=FINK, align="right")
    txt(F.S5E_NOTE[0], x + 1830, y - 70, 70, t76o, align="right")
    txt(F.S5E_NOTE[1], x + 1830, y - 5, 66, t76o, align="right", font="cond")
    ctx.frame(L(76) + 0.35, x - 1000, y - 20, zoom=1.50, strength=0.20)          # pushed in on the one big drop ...
    ctx.frame(t76o - 0.15, x - 996, y - 18, zoom=1.51, strength=0.20)
    ctx.frame(t_rev, x, y, zoom=Z, strength=0.22)                                 # ... pulled back as it splits: 1 in 20
    ctx.frame(E(76) - 0.2, x + 8, y + 4, zoom=Z + 0.006, strength=0.22)

    # ======================================================================== 5F · HAND-OFF: WHY IT WORKED; WHERE IT FALLS SHORT (line 77)
    x, y = ctx.st(5, 5)
    tF = L(77) - 0.8
    t77w, t77s = W(77, "work"), W(77, "short")
    add(StampPrints([(x - 1150, y - 120, 520)], [tF], tF, sfx=False))
    txt(F.S3F_MODEL, x - 1150, y + 250, 76, tF, rgb=FINK, align="center")
    add(Ping(x - 1150, y - 120, t77w, r=300, rings=1))
    letter, title, *subs = F.S5F_C
    add(SealedCan(x + 300, y - 150, 150, tF, letter, lit_t=t77s))
    chit(x + 620, y - 150, 1210, 330, tF, t77s, title, subs, size=96, sub_size=76, sub_fonts=["condb", "cond"],
         sub_rgbs=[INK, ACC_DK], title_rgb=ACC_DK, title_lit=False)
    paint(F.S5F_NEXT, x + 1830, y + 560, 104, t77s - 0.4, lit_t=t77s - 0.1, align="right", font="head", rgb=FINK)
    add(Arrow((x + 1250, y + 660), (x + 1820, y + 660), t77s + 0.25, dur=0.4, width=14, head=64, rgb=ACC))
    hold(L(77) + 0.20, E(77) - 0.15, x, y)
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(77) + 0.1, strength=0.30))
