"""Chapter III · THE THREE FORCES (lines 38-51; row 3, y = 6,000, running RIGHT; stations 3A..3F at x = 0 ... 27,000).

3A (38-39) QUESTION A ANSWERED (chapter III's revealing move): the camera ARRIVES PUSHED IN on a NEW ledger "A" (1C's three
           stay tied): its string is untied and the cover opens on "move"; in the munim's pencil on its pages: A · the long
           climb: 1 · prices (peacock on "prices"), 2 · money flows, 3 · the current account; it is ringed; the slip QUESTION
           A / WHY THE LONG CLIMB? / ANSWER: THREE FORCES. Then the camera pulls back: FIRST FORCE: PRICES; P04 (an Indian
           market, credited); ONE BASKET = PRICES IN 1993: India's row fills to 7.5 baskets on "seven" (×7.5), the US row to
           2.2 on "two" (×2.2); consumer prices 1993-2025, COMPUTED (World Bank (IMF); BLS CPI-U via FRED).
3B (40-42) THE PRICE GAP AND THE RATE · 1993 = 100: two threads pinned at the years with data for both (1993, 2000, 2024,
           2025) on one axis from 0: the price gap (peacock) to 337 on "gap", rupees per dollar (dark) to 279 on "dollar";
           ≈ 3.9% A YEAR on "three" (line 40), ≈ 3.3% A YEAR on "three" (line 41), CLOSE, BUT NOT THE SAME / THE RUPEE FELL A
           LITTLE LESS on "close"; the HONESTY CHECK slip (from 1960: rupee 4.6% a year, gap 3.3%: the fixed years, then two
           devaluations; COMPUTED); WHAT ₹1 BUYS IN INDIA: a full basket in 1993, ≈ 0.13 of it in 2025 on "buys" (COMPUTED).
3C (43-45) SECOND FORCE: MONEY FLOWS: P03 (the Fed, credited); US RATES UP / OR FEAR on "rates" / "fear"; 22 MAY 2013 on
           "twenty-second", CAUSE, PER THE RBI: THE FED'S TAPER SIGNAL on "hinted"; on "rushed" 13.4 brass tokens fly out of
           the dashed INDIA tray to beside the Fed (OVER $13.4 BILLION OUT · FII NET OUTFLOWS · 22 MAY TO 3 SEP 2013 · RBI);
           98 DAYS on "ninety-eight"; the 2013 row fills to 55.52 coins on "fifty-five" (22 MAY · ₹55.52) and steps to 68.36
           on "sixty-eight" (₹68.36 · 28 AUG 2013), RBI REFERENCE RATE.
3D (46-48) THIRD FORCE: CURRENT ACCOUNT, FY2025-26, ONE BRASS TOKEN = $1 BILLION, bands of tokens on one scale: PAID OUT
           fills with petroleum on "seventy-four" ($173.9 BN, RBI) and gold tokens on "seventy-two" ($72.0 BN, commerce
           ministry data via PTI) = $245.9 BN COMPUTED; EARNED fills with services on "twenty-one" ($421.3 BN, RBI), a peacock
           bracket on "software" (SOFTWARE $221.4 BN · RBI SURVEY).
3E (49-50) SENT HOME, AND THE BALANCE: remittances as a SEPARATE stack in a dashed tray, same token size, on "fifty-one"
           ($150.7 BN · World Bank · calendar 2025; most of any country, 2.3× Mexico, COMPUTED; not added to the RBI's FY
           figures); DEFICIT: 25.2 tokens on "twenty-five", ringed ($25.2 BN), = 0.6% OF GDP on "zero" (RBI; all goods,
           services, income and transfers).
3F (51)    QUESTION A, ANSWERED: PRICES = THE TREND (a dashed peacock line on "prices") / OIL · MONEY FLOWS = THE SWINGS (a dark
           thread winding around it on "Oil"), ILLUSTRATION · NOT DATA; NEXT: IV · WHAT THE RBI DOES; the arrow out RIGHT.
(stage 3) 3D / 3E carry a note on what the trays leave out (F.S3X_NOTE from line 48, F.S3X_NOTE_E at 3E): read alone they
           looked like a surplus, yet the deficit is $25.2 bn.
Facts from ctx.F only (the FILM BLOCK, the STAGE-2 BLOCK and stage 3's S3X note); every figure lands at once on its word.
"""
import kit
from engine import Print

from items import (ACC, ACC_DK, ACC_LT, FINK, FMUTE, GHOST, GOLD_BAR, INK, Arrow, BasketRow, Bracket, CoinRow, DashBox,
                   Ink, AnswerLedger, LitTxt, RateRule, Ring, Rule, Slip, ThreadLine, TokenFlight, TokenPile, Veil, draw_basket,
                   BRASS)
from engine import Item, ramp
import skia


class _Basket(Item):
    """one basket (or a cut part of one) as a static picture, lit at lit_t (3B's 'what ₹1 buys')"""
    z = 30

    def __init__(self, x, y, r, t_in, frac=1.0, lit_t=None):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.r, self.frac, self.lit_t = x, y, r, frac, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 2, self.y - self.r * 2, self.r * 4, self.r * 4)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.3) * (0.35 + 0.65 * (ramp(t, self.lit_t, 0.3) if self.lit_t else 1.0))
        draw_basket(c, self.x, self.y, self.r, a, self.frac)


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

    # ======================================================================== 3A · QUESTION A ANSWERED; FIRST FORCE: PRICES (38-39)
    x, y = ctx.st(3, 0)
    tA = L(38) - 0.8
    t38m, t38f, t38p = W(38, "move"), W(38, "First"), W(38, "prices")
    t39s, t39t = W(39, "seven"), W(39, "two")
    t_open = t38m + 0.25                                      # the string is untied on "move" (+ a beat to read the tag)
    t_pull = t38p + 0.1                                       # the camera starts to pull back from the ledger
    LX, LY = x - 1380, y - 230
    add(AnswerLedger(LX, LY, 900, 620, tA, "A", lit_t=tA, open_t=t_open))
    for k, s in enumerate(F.S3A_PAGE):                        # the answer, in the munim's pencil on the opened pages
        t_k = t38p if k == 1 else t_open + 0.5
        ink(s, LX - 335, LY - 175 + 100 * k, 72, t_k, lit_t=t_k, font="hand", align="left", worn=False, track=0.0,
            rgb=ACC if k == 1 else FINK)
    add(Ring(LX, LY, 520, t_open + 0.85, width=10, ry=375))
    slip(x - 1830, y + 330, 1400, 300, t_pull + 0.3, t_pull + 0.5, F.S3A_Q[0], [F.S3A_Q[1], F.S3A_Q[2]], size=96, sub_size=84,
         sub_fonts=["condb", "condb"], sub_rgbs=[INK, ACC_DK])
    ink(F.S3A_HEAD, x - 1830, y - 690, 118, t_pull + 0.1, lit_t=t_pull + 0.1, align="left")   # (on "prices", as the camera pulls back)
    add(Print("P04", x + 1570, y - 420, 520, rot=0.8, t_in=tA, pin=False, sfx=False))
    for k, s in enumerate(F.S3A_PHOTO):
        txt(s, x + 1240, y - 600 + 75 * k, 72, tA, rgb=INK if k == 0 else FMUTE, align="right")
    txt(F.S3A_UNIT, x + 80, y - 200, 76, t_pull, rgb=INK)
    DB = 150.0
    rIN = add(BasketRow(x + 80, y + 60, DB, [(t39s, F.S3A_IN[2])], t_pull, wave=0.6))
    rUS = add(BasketRow(x + 80, y + 350, DB, [(t39t, F.S3A_US[2])], t_pull, wave=0.3))
    ink(F.S3A_IN[0], x + 80, y - 50, 90, t_pull, lit_t=t39s, ghost=True, align="left", font="condb", rgb=INK)
    ink(F.S3A_US[0], x + 80, y + 240, 90, t_pull, lit_t=t39t, ghost=True, align="left", font="condb", rgb=INK)
    add(ctx.Land(rIN.x_of(F.S3A_IN[2]) + 50, y + 120, 170, F.S3A_IN[2], t39s, fmt=lambda v: F.S3A_IN[1], align="left",
                 rgb=ACC, spin_from=t_pull))
    add(ctx.Land(rUS.x_of(F.S3A_US[2]) + 50, y + 410, 170, F.S3A_US[2], t39t, fmt=lambda v: F.S3A_US[1], align="left",
                 rgb=FINK, spin_from=t_pull))
    txt(F.S3A_SRC[0], x + 80, y + 530, 72, t_pull)
    for k, s in enumerate(F.SRC_CPI.split(" · ")):
        txt(s, x + 80, y + 605 + 75 * k, 72, t_pull)
    # the camera ARRIVES PUSHED IN on the ledger as it opens, then pulls back to the whole station on "First"
    ctx.frame(L(38) + 0.35, LX, LY + 20, zoom=2.1, strength=0.18)
    ctx.frame(t_open + 0.85, LX + 450, LY + 20, zoom=1.8, strength=0.18)
    ctx.frame(t_pull, LX + 455, LY + 22, zoom=1.82, strength=0.18)
    hold(t_pull + 1.1, E(39) - 0.2, x, y)

    # ======================================================================== 3B · THE PRICE GAP AND THE RATE · 1993 = 100 (40-42)
    x, y = ctx.st(3, 1)
    tB = L(40) - 0.8
    t40g, t40t = W(40, "gap"), W(40, "three")
    t41d, t41t, t41c, t41e = W(41, "dollar"), W(41, "three"), W(41, "close"), W(41, "exact")
    t42b = W(42, "buys")
    ink(F.S3B_HEAD, x - 1830, y - 690, 110, tB, align="left")
    X = lambda yr: x - 1550 + (yr - 1993) * 43.75
    Y = lambda v: y + 250 - v * 2.0
    AX0, AX1 = x - 1650, x - 60
    add(Rule((AX0, Y(0)), (AX0, Y(350)), tB, dur=0.01, width=6, rgb=FMUTE))
    add(Rule((AX0, Y(0)), (AX1, Y(0)), tB, dur=0.01, width=6, rgb=FMUTE))
    for v in (100, 200, 300):
        add(Rule((AX0, Y(v)), (AX1, Y(v)), tB, dur=0.01, width=4, rgb=GHOST, dash=(18, 14)))
    for v in (0, 100, 200, 300):
        txt(str(v), AX0 - 30, Y(v) + 25, 72, tB, align="right")
    for yr in (1993, 2000, 2025):
        txt(str(yr), X(yr), Y(0) + 85, 72, tB, align="center")
    gpts = [(X(yr), Y(v)) for yr, v in zip(F.S3B_YEARS, F.S3B_GAP)]
    rpts = [(X(yr), Y(v)) for yr, v in zip(F.S3B_YEARS, F.S3B_RUP)]
    add(ThreadLine(gpts, t40g - 0.25, dur=1.1, rgb=ACC_LT, width=16, pin_r=20))
    add(ThreadLine(rpts, t41d - 0.2, dur=1.1, rgb=FINK, width=12, pin_r=18))
    add(ctx.Land(gpts[-1][0] + 50, gpts[-1][1] + 30, 100, float(F.S3B_GAP_END), t40g + 0.85, fmt=lambda v: F.S3B_GAP_END,
                 align="left", rgb=ACC, sfx=False))
    add(ctx.Land(rpts[-1][0] + 50, rpts[-1][1] + 30, 100, float(F.S3B_RUP_END), t41d + 0.9, fmt=lambda v: F.S3B_RUP_END,
                 align="left", rgb=FINK, sfx=False))
    for k, s in enumerate(F.S3B_SRC_LINES):
        txt(s, x - 1830, y + 420 + 75 * k, 72, tB)
    # the right panel: the two rates of change, keyed to the threads
    RX = x + 300
    add(Rule((RX, y - 632), (RX + 120, y - 632), tB, dur=0.01, width=16, rgb=ACC_LT))
    add(ctx.Land(RX + 160, y - 600, 120, 3.9, t40t, fmt=lambda v: F.S3B_GAP_PA, align="left", rgb=ACC, spin_from=tB))
    txt(F.S3B_GAP_SUB, RX, y - 520, 72, tB)
    add(Rule((RX, y - 412), (RX + 120, y - 412), tB, dur=0.01, width=12, rgb=FINK))
    add(ctx.Land(RX + 160, y - 380, 120, 3.3, t41t, fmt=lambda v: F.S3B_RUP_PA, align="left", rgb=FINK, spin_from=tB))
    txt(F.S3B_RUP_SUB, RX, y - 300, 72, tB)
    ink(F.S3B_CLOSE[0], RX, y - 150, 100, tB, lit_t=t41c, ghost=True, align="left", rgb=ACC)
    lit(F.S3B_CLOSE[1], RX, y - 65, 76, tB, t41c + 0.3)
    slip(RX, y + 215, 1530, 390, tB, t41e + 0.2, F.S3B_CHECK[0], list(F.S3B_CHECK[1:]), size=80, sub_size=72,
         sub_fonts=["condb", "cond", "cond"], sub_rgbs=[INK, INK, INK])
    lit(F.S3B_BUY_S[0], RX, y + 520, 72, tB, t42b)
    add(_Basket(RX + 80, y + 640, 58, tB, 1.0, lit_t=t42b))
    lit(F.S3B_BUY_S[1], RX + 170, y + 665, 72, tB, t42b)
    add(_Basket(RX + 620, y + 640, 58, tB, F.S3B_BUY, lit_t=t42b))
    lit(F.S3B_BUY_S[2], RX + 710, y + 665, 72, tB, t42b)
    hold(L(40) + 0.35, E(42) - 0.2, x, y)

    # ======================================================================== 3C · SECOND FORCE: MONEY FLOWS; 2013 (43-45)
    x, y = ctx.st(3, 2)
    tC = L(43) - 0.8
    t43s, t43r, t43f = W(43, "Second"), W(43, "rates"), W(43, "fear")
    t44d, t44h, t44m, t44r = W(44, "twenty-second"), W(44, "hinted"), W(44, "Money"), W(44, "rushed")
    t45n, t45f, t45s = W(45, "ninety-eight"), W(45, "fifty-five"), W(45, "sixty-eight")
    ink(F.S3C_HEAD, x - 1830, y - 690, 118, tC, lit_t=t43s, align="left")
    add(Print("P03", x - 1355, y - 250, 950, rot=-0.8, t_in=tC, pin=False, sfx=False))
    txt(F.S3C_PHOTO[0], x - 1830, y + 135, 72, tC, rgb=INK)
    txt(F.S3C_PHOTO[1] + " · " + F.S3C_PHOTO[2], x - 1830, y + 210, 72, tC)
    ink(F.S3C_US[0], x - 680, y - 560, 96, tC, lit_t=t43r, ghost=True, align="left", font="condb", rgb=INK)
    ink(F.S3C_US[1], x - 680, y - 460, 96, tC, lit_t=t43f, ghost=True, align="left", font="condb", rgb=INK)
    ink(F.S3C_DATE, x + 1830, y - 560, 160, tC, lit_t=t44d, align="right", font="fig", track=0.0)
    txt(F.S3C_CAUSE[0], x + 1830, y - 470, 72, t44h, align="right")
    ink(F.S3C_CAUSE[1].split(" · ")[0], x + 1830, y - 390, 84, tC, lit_t=t44h, ghost=True, align="right", font="condb", rgb=ACC)
    txt(" · ".join(F.S3C_CAUSE[1].split(" · ")[1:]), x + 1830, y - 315, 72, t44h, align="right")
    # 13.4 tokens rush out of the India tray to beside the Fed
    add(DashBox(x + 1440, y - 140, 520, 230, tC))
    ink("INDIA", x + 1440, y + 45, 76, tC, align="center", font="condb", rgb=FMUTE)
    fl = add(TokenFlight((x + 1220, y - 200), (x - 680, y - 200), F.S3C_OUT_N, t44m - 0.15, t44r, s=56, g=8, n_per=7,
                         dur=0.9, stagger=0.6, arc=-150))
    add(ctx.Land(x - 680, y + 20, 100, F.S3C_OUT_N, t44r + 0.2, fmt=lambda v: F.S3C_OUT, align="left", rgb=ACC,
                 font="head", spin_from=tC))
    txt(F.S3C_OUT_SUB[0].split(" · ")[0], x - 680, y + 95, 72, t44r + 0.2)
    txt(F.S3C_OUT_SUB[1], x - 680, y + 170, 72, t44r + 0.2)
    txt(F.UNIT_TOKEN, x + 1830, y + 130, 72, tC, align="right")
    # the 2013 row: 55.52 coins on "fifty-five", 68.36 on "sixty-eight"; 98 DAYS on "ninety-eight"
    D = 42.0
    X0, YR = x - 1750, y + 500
    add(RateRule(X0, y + 370, D, 70, tC, step=10, label_size=68, h=30))
    row = add(CoinRow(X0, YR, D, [(t45f, F.S3C_R0[1]), (t45s, F.S3C_R1[1])], t45f - 0.3, groove=False, wave=0.5))
    xr0 = row.x_of(F.S3C_R0[1])
    add(Rule((xr0, YR + 25), (xr0, y + 590), t45f + 0.35, dur=0.15, width=6, rgb=FMUTE))
    add(ctx.Land(xr0 - 18, y + 625, 76, F.S3C_R0[1], t45f + 0.35, fmt=lambda v: F.S3C_R0[0], align="right", rgb=INK,
                 font="condb", sfx=False))
    add(ctx.Land(row.x_of(F.S3C_R1[1]) + 40, YR + 40, 120, F.S3C_R1[1], t45s, fmt=lambda v: F.S3C_R1[0], align="left",
                 rgb=FINK, spin_from=tC))
    txt(F.S3C_R1_SUB, row.x_of(F.S3C_R1[1]) + 40, y + 615, 72, t45s)
    add(ctx.Land(x + 1830, y + 430, 130, 98, t45n, fmt=lambda v: F.S3C_DAYS, align="right", rgb=ACC, spin_from=tC))
    txt(F.S3C_ROW_SRC, X0, y + 700, 72, tC)
    hold(L(43) + 0.35, L(45) - 0.1, x, y)
    ctx.frame(E(45) - 0.2, x + 14, y + 30, zoom=Z + 0.016, strength=0.22, light=(x, y + 420))

    # ======================================================================== 3D · THIRD FORCE: CURRENT ACCOUNT; OUT AND IN (46-48)
    x, y = ctx.st(3, 3)
    tD = L(46) - 0.8
    t46t = W(46, "Third")
    t47p, t47s, t47g = W(47, "paid"), W(47, "seventy-four"), W(47, "seventy-two")
    t48e, t48t, t48s = W(48, "earned"), W(48, "twenty-one"), W(48, "software")
    TS, TG, NP = 34.0, 6.0, 8                                 # ONE BRASS TOKEN = $1 BILLION (3D and 3E: one scale)
    PT = TS + TG
    BX = x - 1350
    ink(F.S3D_HEAD, x - 1830, y - 690, 118, tD, lit_t=t46t, align="left")
    txt(F.S3D_SUB.split(" · ")[0], x - 1830, y - 590, 76, tD, rgb=INK)
    txt(F.UNIT_TOKEN, x + 1830, y - 590, 76, tD, align="right")
    t46e, t46s = W(46, "earned"), W(46, "spent")
    for ty in (y - 470, y + 150):                             # two equal trays (generic: no size shown before its word)
        add(DashBox(BX + 1085, ty + 157, 2210, 360, tD))
    # paid out: petroleum, then gold (gold-coloured tokens)
    ink(F.S3D_OUT[0], x - 1830, y - 345, 96, tD, lit_t=t46s, ghost=True, align="left", font="condb", rgb=INK)
    ink(F.S3D_OUT[1], x - 1830, y - 250, 96, tD, lit_t=t46s, ghost=True, align="left", font="condb", rgb=INK)
    out = add(TokenPile(BX, y - 470, [(t47s, F.S3D_POL_N), (t47g, F.S3D_POL_N + F.S3D_GOLD_N)], tD, s=TS, g=TG, n_per=NP,
                        order="col", wave=0.9, segs=[(F.S3D_POL_N, BRASS), (F.S3D_POL_N + F.S3D_GOLD_N, GOLD_BAR)]))
    add(ctx.Land(BX, y - 95, 72, F.S3D_POL_N, t47s, fmt=lambda v: F.S3D_POL, align="left", rgb=INK, font="condb", sfx=False))
    xg = BX + int(F.S3D_POL_N // NP) * PT
    add(ctx.Land(xg, y - 20, 72, F.S3D_GOLD_N, t47g, fmt=lambda v: F.S3D_GOLD, align="left", rgb=INK, font="condb", sfx=False))
    add(Rule((xg, y - 150), (xg, y - 80), t47g, dur=0.2, width=6, rgb=FMUTE))
    ol, ot, orr, ob = out.span()
    add(ctx.Land(orr + 60, y - 290, 110, 245.9, t47g + 0.9, fmt=lambda v: F.S3D_OUT_SUM[0], align="left", rgb=FINK))
    txt(F.S3D_OUT_SUM[1], orr + 60, y - 215, 72, t47g + 0.9)
    # earned: services, the software part bracketed
    ink(F.S3D_IN[0], x - 1830, y + 335, 96, tD, lit_t=t46e, ghost=True, align="left", font="condb", rgb=INK)
    inn = add(TokenPile(BX, y + 150, [(t48t, F.S3D_SERV_N)], tD, s=TS, g=TG, n_per=NP, order="col", wave=1.1))
    il, it_, ir, ib = inn.span()
    add(ctx.Land(BX + 2250, y + 330, 120, F.S3D_SERV_N, t48t, fmt=lambda v: F.S3D_SERV[1].split(" · ")[0], align="left",
                 rgb=FINK, spin_from=tD))
    txt(F.S3D_SERV[0] + " · RBI", BX + 2250, y + 415, 76, t48t, rgb=INK)
    xs = BX + (F.S3D_SW_N / NP) * PT - TG
    add(Bracket(BX, xs, y + 112, t48s - 0.1, tick=26, width=10))
    add(ctx.Land(BX, y + 80, 72, F.S3D_SW_N, t48s, fmt=lambda v: F.S3D_SW, align="left", rgb=ACC_DK,
                 font="condb", sfx=False))
    # (stage 3) what the two trays leave out: read alone they look like a surplus, yet the deficit is $25.2 bn (3E)
    t48n = t48t + 0.55
    lit(F.S3X_NOTE[0], x - 1830, y + 610, 72, t48n, t48n, rgb=INK)
    lit(F.S3X_NOTE[1], x - 1830, y + 685, 72, t48n, t48n, rgb=FMUTE)
    hold(L(46) + 0.35, E(48) - 0.2, x, y)

    # ======================================================================== 3E · SENT HOME, AND THE BALANCE (49-50)
    x, y = ctx.st(3, 4)
    tE = L(49) - 0.8
    t49i, t49s, t49n, t49m = W(49, "Indians"), W(49, "sent"), W(49, "fifty-one"), W(49, "more")
    t50d, t50t, t50z = W(50, "deficit"), W(50, "twenty-five"), W(50, "zero")
    BX = x - 1350
    ink(F.S3E_HEAD, x - 1830, y - 690, 118, tE, lit_t=t49i, align="left")
    txt(F.UNIT_TOKEN, x + 1830, y - 700, 76, tE, align="right")
    # remittances: a SEPARATE stack (World Bank, calendar 2025) in its own dashed tray
    add(DashBox(BX + 377, y - 273, 860, 400, tE))
    ink(F.S3E_REM_T[0], x - 1830, y - 320, 96, tE, lit_t=t49s, ghost=True, align="left", font="condb", rgb=INK)
    ink(F.S3E_REM_T[1], x - 1830, y - 225, 96, tE, lit_t=t49s, ghost=True, align="left", font="condb", rgb=INK)
    add(TokenPile(BX, y - 430, [(t49n, F.S3E_REM_N)], tE, s=TS, g=TG, n_per=NP, order="col", wave=0.8))
    add(ctx.Land(x - 450, y - 300, 130, F.S3E_REM_N, t49n, fmt=lambda v: F.S3E_REM, align="left", rgb=FINK, spin_from=tE))
    txt(F.S3E_REM_SUB[0], x - 450, y - 215, 72, t49n)
    txt(F.S3E_REM_SUB[1], x - 450, y - 140, 72, t49m)
    txt(F.S3E_REM_SUB[2], x - 450, y - 65, 72, t49n + 0.5)
    # the deficit, counting everything: 25.2 tokens
    ink(F.S3E_CAD_T[0], x - 1830, y + 340, 96, tE, lit_t=t50d, ghost=True, align="left", font="condb", rgb=INK)
    add(TokenPile(BX, y + 200, [(t50t, F.S3E_CAD_N)], tE, s=TS, g=TG, n_per=NP, order="col", wave=0.3))
    add(Ring(BX + 77, y + 357, 150, t50t + 0.35, width=10, ry=215))
    add(ctx.Land(x - 1050, y + 420, 200, F.S3E_CAD_N, t50t, fmt=lambda v: F.S3E_CAD, align="left", rgb=FINK, spin_from=tE))
    add(ctx.Land(x + 0, y + 420, 150, 0.6, t50z, fmt=lambda v: "= " + F.S3E_GDP, align="left", rgb=ACC, spin_from=tE))
    txt(F.S3E_CAD_SUB[0], x - 1050, y + 530, 72, t50t)
    txt(F.S3E_CAD_SUB[1], x - 1050, y + 605, 72, t50t)
    # (stage 3) the note carried over from 3D: the trays left most flows out; the deficit counts them all
    lit(F.S3X_NOTE_E[0], x - 450, y + 90, 72, tE, tE, rgb=INK)
    lit(F.S3X_NOTE_E[1], x - 450, y + 165, 72, tE, tE, rgb=FMUTE)
    hold(L(49) + 0.35, E(50) - 0.2, x, y)

    # ======================================================================== 3F · QUESTION A, ANSWERED: TREND AND SWINGS (51)
    x, y = ctx.st(3, 5)
    tF = L(51) - 0.8
    t51p, t51o = W(51, "prices"), W(51, "Oil")
    ink(F.S3F_HEAD, x - 1830, y - 690, 118, tF, align="left")
    txt(F.S3F_NOTE, x + 1830, y - 700, 72, tF, align="right")
    p0, p1 = (x - 1500, y + 520), (x + 1500, y - 420)
    add(ThreadLine([p0, p1], t51p - 0.1, dur=0.8, rgb=ACC, width=14, pin_r=20, dash=(40, 26)))
    offs = [0, 150, -70, 190, -40, 130, -160, 70, 0]
    pts = []
    for k, o in enumerate(offs):
        u = k / (len(offs) - 1)
        pts.append((p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u + o))
    add(ThreadLine(pts, t51o - 0.05, dur=0.9, rgb=FINK, width=12, pin_r=18))
    ink(F.S3F_TREND[0], x - 1830, y - 430, 220, tF, lit_t=t51p, align="left", font="fig", rgb=ACC, track=0.0)
    ink(F.S3F_TREND[1], x - 1830, y - 280, 130, tF, lit_t=t51p + 0.15, align="left")
    ink(F.S3F_SWING[0], x + 1830, y + 200, 150, tF, lit_t=t51o, align="right", font="fig", rgb=FINK, track=0.0)
    ink(F.S3F_SWING[1], x + 1830, y + 340, 120, tF, lit_t=t51o + 0.15, align="right")
    ink(F.S3F_NEXT, x + 1830, y + 640, 100, tF, lit_t=t51o + 0.45, align="right", font="head", rgb=INK)
    add(Arrow((x + 1320, y + 705), (x + 1820, y + 705), E(51) - 0.05, dur=0.4, width=14, head=64, rgb=ACC))
    hold(L(51) + 0.35, E(51) - 0.15, x, y)
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(51) + 0.1, strength=0.30))
