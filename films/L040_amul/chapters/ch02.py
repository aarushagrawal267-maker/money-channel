"""Chapter II · THE WINTER FLOOD (lines 24-38; row 2, y = 3,000, running LEFT; stations 2A..2F at x = 27,000 ... 0).

2A (24-25) A GOVERNMENT CREAMERY · ANAND: a generic creamery drawn from above (ILLUSTRATION; tile roof, a boiler chimney
           smoking); the name chit VERGHESE KURIEN · ENGINEER · ANAND FROM 13 MAY 1949 lights on "Kurien" (role and dates
           only, no portrait); a lime footpath runs from the creamery to the KAIRA UNION's tin sign on "stayed"; the role chit
           THE KAIRA UNION · MANAGER FROM APR 1950 · LATER GENERAL MANAGER on "manager".
2B (26-28) THE BUFFALO (chapter II's revealing move): the camera arrives pushed in on the buffalo and ONE summer row of
           cans; on "two" ten winter cans (2.5 rows) arrive and the camera pulls back as ×2.5 lands (WINTER YIELD VS SUMMER ·
           Amul Dairy; ROWS SHOW THE RATIO, NOT LITRES); BY 1953 on "fifty-three", NO REGULAR MARKET · FOR THE WINTER SURPLUS
           on "nowhere"; the winter pile overflows on "extra" (1F's spill, again).
2C (29-31) a fresh can sours (SPOILS); a sack of powder and a block of butter pop in (KEEPS); Amul Dairy's words on buffalo
           milk ("...considered unsuitable for spray-drying due to its high fat content...") on a RECREATION card, marked on
           "fat" / "unsuitable"; H. M. DALAYA · DAIRY TECHNOLOGIST · 1921–2004 (role and dates only); his team's hand prints;
           a generic SPRAY-DRYER sketched on a sheet (ILLUSTRATION) starts to mist on "found".
2D (32-34) OUTSIDE HELP: three crates open on their words (UNICEF; NEW ZEALAND · COLOMBO PLAN; FAO · TECHNICAL AID); a plant
           plan is painted on in lime (ILLUSTRATION · NOT THE REAL PLAN) and ₹50 LAKH lands on "fifty" (POWDER + BUTTER PLANT ·
           Amul Dairy); MON 31 OCT 1955 on "thirty-first", stamped COMPLETED; a sack and a butter block pop in on "powder" /
           "butter"; AMUL SAYS · A WORLD FIRST (its own claim) on "Amool".
2E (35-36) the winter pile (2.5 rows) empties can by can into a spray-dryer (drawn from above) and sacks pop out; the spilt
           milk dries up; MILK ACCEPTED · YEAR-ROUND and PRICES · STEADIER (Amul Dairy) on their words; AMUL painted in lime
           as a word on "name" ('AMULYA' (SANSKRIT) = PRICELESS) - never the logo.
2F (37-38) Kurien's 2004 line on the SNF surplus on a RECREATION card; SNF = SOLIDS-NOT-FAT; ANSWER A: a NEW sealed can A is
           cut open on "worked" and ringed (1B's three stay sealed); the dryer dims on "dryer"; NEXT: III · THE ANAND PATTERN
           and the neel arrow out LEFT; the station sinks back.
Facts from ctx.F only (the FILM BLOCK and the STAGE-2 BLOCK); every figure lands at once on its word.
"""
import kit

from items import (ACC, ACC_DK, FINK, FMUTE, INK, MUTE, Arrow, BuffaloTop, ButterBlock, CanGrid, CanPile, Chit, DryerSketch,
                   DryerTop, FreshCan, HandPrints, LitTxt, MonthChits, OpenCrate, Paint, Ping, PlantPlan, RecCard, Ring, RubberStamp, Rule,
                   Sack, SealedCan, Shed, Spill, TinSign, Veil, _hash)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105                                               # the station zoom (a 3660 x 1580 box in the safe area)

    def hold(t_a, t_b, x, y, z=Z, dz=0.012, light=None, strength=0.22, radius=None):
        """two keys (a slow drift in) that hold a station from t_a to t_b (even rows drift LEFT)"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x - 8, y + 4, zoom=z + dz, strength=strength, light=light, radius=radius)

    def chit(x, y, w, h, t_in, lit_t, title, subs=(), **k):
        return add(Chit(x, y, w, h, t_in, lit_t, title, subs, **k))

    def paint(text, x, y, size, t_in, lit_t=None, **k):
        return add(Paint(text, x, y, size, t_in, lit_t=lit_t, **k))

    def txt(text, x, y, size, t_in, rgb=FMUTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    def lit(text, x, y, size, t_in, lit_t, rgb=FINK, align="left", font="condb", **k):
        return add(LitTxt(text, x, y, size, t_in, lit_t, font=font, align=align, rgb=rgb, track=k.pop("track", 0.03), **k))

    # ======================================================================== 2A · THE ENGINEER ARRIVES (lines 24-25)
    x, y = ctx.st(2, 0)
    tA = L(24) - 0.8
    t24k, t24c = W(24, "Kurien"), W(24, "creamery")
    t25s, t25u, t25m = W(25, "stayed"), W(25, "union"), W(25, "manager")
    paint(F.S2A_HEAD, x - 1830, y - 650, 118, tA, lit_t=t24c, ghost=True, align="left")
    txt(F.S2A_DRAWN, x - 1830, y - 562, 66, tA, font="cond")
    add(Shed(x - 1060, y - 10, 1200, 640, tA, roof="tile", chimney=True, lit_t=t24c - 0.1, yard=True))
    chit(x + 80, y - 420, 1750, 300, tA, t24k, F.S2A_KURIEN[0], [F.S2A_KURIEN[1]], size=110, sub_size=84,
         sub_fonts=["condb"], sub_rgbs=[ACC_DK], title_rgb=INK, title_lit=False)
    txt(F.S2A_NOTE, x + 80, y - 200, 66, t24k, font="cond")
    add(TinSign(x + 540, y + 90, 760, 190, tA, F.S2A_SIGN, size=80, lit_t=t25u))
    add(CanGrid(x + 1150, y + 90, 92, [(tA, 3)], tA, cols=3, pitch=230))
    add(Arrow((x - 370, y + 70), (x + 130, y + 90), t25s, dur=0.8, width=12, head=44, rgb=FINK, dash=(34, 24)))
    add(Ping(x + 540, y + 90, t25u, r=200, rings=1))
    chit(x + 80, y + 480, 1750, 320, tA, t25m, F.S2A_ROLE[0], [F.S2A_ROLE[1], F.S2A_ROLE[2]], size=88, sub_size=92,
         sub_fonts=["head", "condb"], sub_rgbs=[ACC_DK, MUTE], title_rgb=INK, title_lit=False)
    hold(L(24) + 0.40, E(25) - 0.2, x, y)

    # ======================================================================== 2B · THE BUFFALO; SUMMER VS WINTER (lines 26-28)
    x, y = ctx.st(2, 1)
    tB = L(26) - 0.8
    t26b = W(26, "buffalo")
    t27w, t27two, t27s = W(27, "winter"), W(27, "two"), W(27, "summer")
    t28y, t28n, t28e = W(28, "fifty-three"), W(28, "nowhere"), W(28, "extra")
    paint(F.S2B_HEAD, x - 1740, y - 640, 118, tB, lit_t=t26b, ghost=True, align="left")
    txt(F.S2B_RATIO, x - 1740, y - 560, 66, tB, font="cond")
    add(BuffaloTop(x - 1180, y - 20, 760, tB, rot=-10, lit_t=t26b))
    add(BuffaloTop(x - 1430, y + 470, 600, tB, rot=14, lit_t=t26b + 0.15, tone=0.4))
    add(BuffaloTop(x - 760, y + 520, 560, tB, rot=-28, lit_t=t26b + 0.3, tone=0.2))
    add(Ping(x - 1100, y - 30, t26b, r=260, rings=1))
    CX0, P = x + 20, 190                                     # the rows: 4 cans in summer, 2.5 rows (10) in winter: the ratio
    paint(F.S2B_SUMMER, x - 640, y - 418, 96, tB, lit_t=t27s, ghost=True, align="left")
    paint(F.S2B_WINTER, x - 640, y - 138, 96, tB, lit_t=t27w, ghost=True, align="left")
    add(CanGrid(CX0, y - 450, 80, [(tB, F.S2B_ROWS[0])], tB, cols=4, pitch=P))
    add(CanGrid(CX0, y - 170, 80, [(tB, 0), (t27two - 0.05, F.S2B_ROWS[1])], tB, cols=4, pitch=P, wave=0.9))
    add(ctx.Land(x + 1830, y - 80, 230, F.S2_WINTER, t27two, fmt=lambda v: F.S2B_X, align="right", rgb=ACC, spin_from=tB))
    txt(F.S2B_X_SUB, x + 1830, y + 10, 72, t27two, rgb=FINK, align="right")
    txt(F.SRC_HIST, x + 1830, y + 82, 66, t27two, font="cond", align="right")
    # line 28: by 1953 no regular market; the winter pile overflows (1F's spill, again)
    paint(F.S2B_1953, x + 1830, y + 300, 120, t28y - 0.3, lit_t=t28y, align="right", font="head")
    chit(x + 640, y + 540, 1190, 300, t27two + 1.0, t28n, F.S2B_NOMKT[0], [F.S2B_NOMKT[1], F.SRC_HIST], size=84, sub_size=72,
         sub_fonts=["condb", "cond"], sub_rgbs=[ACC_DK, MUTE], title_rgb=INK, title_lit=False)
    add(Spill(CX0 + P, y + 210, 230, t28e - 0.1, dur=1.7, dx=0.6, dy=1.0))
    add(Spill(CX0 + 3 * P, y + 20, 190, t28e + 0.25, dur=1.6, dx=1.2, dy=0.6))
    add(Spill(CX0 + 3 * P, y - 450, 150, t28e + 0.5, dur=1.4, dx=1.4, dy=0.2))
    # the camera: arrives pushed in on the buffalo and the summer row, pulls back as the winter pile lands (the reveal)
    ctx.frame(L(26) + 0.35, x - 600, y - 200, zoom=1.42, strength=0.20)
    ctx.frame(t27two - 0.15, x - 590, y - 196, zoom=1.44, strength=0.20)
    ctx.frame(t27two + 0.95, x, y, zoom=Z, strength=0.22)
    ctx.frame(E(28) - 0.2, x - 8, y + 4, zoom=Z + 0.010, strength=0.22)

    # ======================================================================== 2C · SPOILS / KEEPS; THOUGHT UNSUITABLE; DALAYA (29-31)
    x, y = ctx.st(2, 2)
    tC = L(29) - 0.8
    t29s, t29p, t29b, t29k = W(29, "spoils"), W(29, "powder"), W(29, "butter"), W(29, "keep")
    t30b, t30f, t30u, t30s = W(30, "buffalo"), W(30, "fat"), W(30, "unsuitable"), W(30, "spray")
    t31d, t31t, t31f = W(31, "Duh"), W(31, "team"), W(31, "found")
    add(FreshCan(x - 1640, y - 560, 105, tC, spoil_t=t29s - 0.1))
    paint(F.S2C_SPOILS, x - 1640, y - 388, 84, tC, lit_t=t29s, ghost=True, font="condb", align="center")
    add(Sack(x - 1180, y - 565, 220, 270, t29p - 0.1, rot=-6))
    add(ButterBlock(x - 840, y - 555, 260, 165, t29b - 0.1, rot=4))
    paint(F.S2C_KEEPS, x - 1010, y - 388, 84, tC, lit_t=t29k, ghost=True, font="condb", align="center")
    h30 = RecCard.need_h(len(F.S2C_Q), 76)
    add(RecCard(x - 1080, y - 270 + h30 / 2, 1500, h30, t30b - 0.25, F.S2C_Q, header=F.S2C_Q_SRC, footer=F.RECREATION,
                size=76, hi=[(2, t30f + 0.05), (0, t30u + 0.05), (1, t30s + 0.05)], header_size=66))
    add(BuffaloTop(x - 70, y + 30, 440, tC, rot=-90, lit_t=t30b))
    chit(x - 1830, y + 560, 1500, 320, tC, t31d, F.S2C_DALAYA[0], [F.S2C_DALAYA[1], F.S2C_NOTE],
         size=100, sub_size=80, sub_fonts=["condb", "cond"], sub_rgbs=[ACC_DK, MUTE], title_rgb=INK, title_lit=False)
    pts, times = [], []
    for k in range(5):                                       # his team's hand prints (many hands)
        pts.append((x - 230 + k * 130 + 30 * _hash(k * 2.1), y + 470 + 90 * _hash(k * 3.7) - (k % 2) * 110, 100, -20 + 40 * _hash(k * 1.3)))
        times.append(t31t + 0.12 * k)
    add(HandPrints(pts, times, tC))
    add(DryerSketch(x + 1080, y - 40, 1300, 1480, tC, F.S2C_DRYER, run_t=t31f))
    hold(L(29) + 0.35, E(31) - 0.2, x, y)

    # ======================================================================== 2D · OUTSIDE HELP; ₹50 LAKH; 31 OCT 1955; AMUL SAYS (32-34)
    x, y = ctx.st(2, 3)
    tD = L(32) - 0.8
    t32 = [W(32, "UNICEF"), W(32, "Zealand"), W(32, "F A O")]
    t32h, t32b, t32f = W(32, "helped"), W(32, "build"), W(32, "fifty")
    t33t, t33p, t33b = W(33, "thirty-first"), W(33, "powder"), W(33, "butter")
    t34a = W(34, "Amool")
    paint(F.S2D_HEAD, x - 1830, y - 650, 118, tD, lit_t=t32[0], ghost=True, align="left")
    for k, (cname, sub) in enumerate(F.S2D_HELP):
        cx_ = x - 1465 + k * 750
        add(OpenCrate(cx_, y - 400, 500, 320, tD, t32[k] + 0.05, contents=("cans", "gear", "papers")[k], rot=(-3, 2, -2)[k]))
        chit(cx_ - 365, y - 60, 730, 230 if sub else 170, tD, t32[k], cname, [sub] if sub else [], size=84, sub_size=72,
             sub_fonts=["cond"], sub_rgbs=[ACC_DK], title_rgb=ACC_DK, title_lit=False)
        add(Ping(cx_, y - 400, t32[k] + 0.1, r=200, rings=1, sfx=False))
    add(Arrow((x + 320, y - 400), (x + 590, y - 450), t32h, dur=0.45, width=12, head=46, rgb=FINK, dash=(30, 22)))
    add(PlantPlan(x + 1215, y - 455, 1190, 500, t32b, dur=1.1, ghost_t=tD))
    txt(F.S2D_PLAN, x + 620, y - 150, 66, t32b + 0.4, font="cond")
    add(ctx.Land(x + 620, y + 40, 170, F.S2_PLANT_LAKH, t32f, fmt=lambda v: F.S2D_LAKH, align="left", rgb=ACC, spin_from=tD))
    txt(F.S2D_LAKH_SUB, x + 620, y + 128, 76, t32f, rgb=FINK)
    txt(F.SRC_HIST, x + 620, y + 198, 66, t32f, font="cond")
    chit(x + 620, y + 450, 1210, 290, tD, t33t, F.S2D_READY, [F.S2D_DONE], size=80, sub_size=110, sub_fonts=["head"],
         sub_rgbs=[ACC_DK], title_rgb=INK, title_lit=False)
    add(RubberStamp(F.S2D_STAMP, x + 1520, y + 630, 72, t33t + 0.45, rot=-7, rgb=FINK))
    add(Sack(x + 60, y + 470, 220, 270, t33p - 0.05, rot=5))
    add(ButterBlock(x + 370, y + 500, 250, 160, t33b - 0.05, rot=-4))
    chit(x - 1830, y + 500, 1600, 420, tD, t34a, F.S2D_SAYS[0], list(F.S2D_SAYS[1:]), size=96, sub_size=78,
         sub_fonts=["head", "cond", "cond"], sub_rgbs=[ACC_DK, INK, MUTE], title_rgb=INK, title_lit=False)
    hold(L(32) + 0.35, E(34) - 0.2, x, y)

    # ======================================================================== 2E · INTO THE DRYER; ALL YEAR; THE NAME (35-36)
    x, y = ctx.st(2, 4)
    tE = L(35) - 0.8
    t35n, t35t, t35y, t35s = W(35, "Now"), W(35, "take"), W(35, "year"), W(35, "steadier")
    t36n, t36a, t36y = W(36, "name"), W(36, "Amul"), W(36, "amulya")
    paint(F.S2E_PILE, x - 1830, y - 650, 110, tE, lit_t=t35n, ghost=True, align="left")
    add(Spill(x - 1430, y + 140, 190, tE - 3.0, dur=0.2, t_out=t35y, sfx=False))
    add(Spill(x - 1120, y + 60, 150, tE - 3.0, dur=0.2, dx=1.3, t_out=t35y + 0.3, sfx=False))
    DX, DY, DR = x - 250, y - 190, 330
    add(DryerTop(DX, DY, DR, tE, run_t=t35t + 0.3))
    add(CanPile(x - 1700, y - 430, 80, F.S2B_ROWS[1], tE, t35t, (DX - DR * 1.24, DY), cols=4, pitch=190, wave=2.0))
    for k in range(6):                                       # the sacks of powder that come out of the dryer
        add(Sack(x + 470 + (k % 3) * 245, y - 380 + (k // 3) * 300, 205, 255, t35t + 0.75 + 0.34 * k, rot=(-5, 4, -3, 6, -6, 3)[k]))
    chit(x + 1100, y - 420, 730, 230, tE, t35y, F.S2E_YEAR[0], [F.S2E_YEAR[1]], size=76, sub_size=96,
         sub_fonts=["head"], sub_rgbs=[ACC_DK], title_rgb=INK, title_lit=False)
    chit(x + 1100, y - 150, 730, 230, tE, t35s, F.S2E_PRICES[0], [F.S2E_PRICES[1]], size=76, sub_size=96,
         sub_fonts=["head"], sub_rgbs=[ACC_DK], title_rgb=INK, title_lit=False)
    txt(F.S2E_SRC, x + 1830, y + 100, 66, t35y, font="cond", align="right")
    add(MonthChits(x + 560, y + 330, 170, 200, 36, tE, W(35, "all"), cols=6, wave=1.2))
    paint(F.S2E_NAME, x - 1830, y + 560, 300, tE, lit_t=t36a - 0.05, ghost=True, align="left", font="head", track=0.06)
    txt(F.S2E_NAME_SUB, x - 1830, y + 655, 84, t36y - 0.1, rgb=FINK)
    txt(F.S2E_NAME_SRC, x - 1830, y + 725, 66, t36y - 0.1, font="cond")
    add(Ping(x - 1430, y + 460, t36a, r=320, rings=1))
    hold(L(35) + 0.35, E(36) - 0.2, x, y)

    # ======================================================================== 2F · THE SNF LINE; ANSWER A (37-38)
    x, y = ctx.st(2, 5)
    tF = L(37) - 0.8
    t37s, t37o, t37p = W(37, "surplus"), W(37, "solids"), W(37, "powerful")
    t38w, t38r, t38d = W(38, "worked"), W(38, "strength"), W(38, "dryer")
    h37 = RecCard.need_h(len(F.S2F_Q), 76)
    add(RecCard(x - 980, y - 720 + h37 / 2, 1700, h37, tF, F.S2F_Q, header=F.S2F_Q_SRC, footer=F.RECREATION, size=76,
                hi=[(0, t37s + 0.05), (2, t37p + 0.05)], header_size=66))
    lit(F.S2F_SNF, x - 1830, y + 150, 84, tF, t37o)
    sc = add(SealedCan(x + 430, y - 420, 150, tF, "A", lit_t=L(37) + 0.3, open_t=t38w))
    add(Ring(x + 430, y - 420, 270, t38w + 0.35, width=12, rgb=ACC))
    chit(x + 760, y - 420, 1070, 330, tF, t38w + 0.2, F.S2F_ANS[0], [F.S2F_ANS[1], F.S2F_ANS[2]], size=92, sub_size=80,
         sub_fonts=["condb", "cond"], sub_rgbs=[INK, ACC_DK], title_rgb=ACC_DK, title_lit=False)
    add(DryerTop(x + 760, y + 330, 230, tF, run_t=tF, dim_t=t38d - 0.1))
    add(Sack(x + 1290, y + 230, 200, 245, tF, rot=-5, pop=False, sfx=False))
    add(Sack(x + 1540, y + 360, 200, 245, tF, rot=6, pop=False, sfx=False))
    paint(F.S2F_NEXT, x - 1830, y + 560, 104, t38r - 0.4, lit_t=t38r - 0.1, align="left", font="head", rgb=FINK)
    add(Arrow((x - 1250, y + 660), (x - 1820, y + 660), t38r + 0.3, dur=0.4, width=14, head=64, rgb=ACC))
    hold(L(37) + 0.35, E(38) - 0.15, x, y)
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(38) + 0.1, strength=0.30))
    ctx.answer_A = sc
