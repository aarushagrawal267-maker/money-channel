"""Chapter VI · WHY IT WORKED, AND WHERE IT FALLS SHORT (lines 78-93; row 6, y = 15,000, running LEFT; stations 6A..6F at
x = 27,000 ... 0).

6A (78-79) WHY IT WORKED: 1C's chain recalled (1945: VILLAGES -> CONTRACTOR -> MIDDLEMAN -> POLSON, pale) and struck through
           on "owned"; below it the farmers' own route draws on to the customer (village cans -> SOCIETY -> the union's dairy
           tank -> the BRAND (generic products) -> the MARKET), a lime hand print pressed at every step (EVERY STEP OWNED BY
           THE FARMERS); the steps light on "dairy", "brand", "market". Right: three objects from II-IV recalled, each lit on
           its word: the dryer (FOR BUFFALO MILK · 1955) on "technology", the federation's depot (ONE SELLER) on "unions", the
           ballot box (AN ELECTED BOARD · IT HIRES THE MANAGERS) on "managers".
6B (80-81) OUTSIDE MONEY · TWICE: 2D's three aid crates open again on "powder" (1955 · THE POWDER PLANT · UNICEF · NEW
           ZEALAND · FAO), 4C's gift sacks and drums light on "Operation" (1970-1996 · OPERATION FLOOD · EEC GIFT VIA THE WFP ·
           WORLD BANK LOANS); a low lime-washed compound wall around a little yard of cans (A PROTECTED MARKET, an
           ILLUSTRATION) edges neel on "sheltered"; Sudha Narayanan's own words on a RECREATION card (R9: THE INDIA FORUM,
           2 DEC 2019), its words appearing on "Narayanan", marked on "sheltered" / "global".
6C (82-84) NOT EVERYWHERE: six lime prints of the pattern (copies, ILLUSTRATION); three wash out on "everywhere"; the World
           Bank's review (OED, 1998): STATE INTERFERENCE on "interference"; critics, as Narayanan reports (2019): POLITICS ·
           CULTURE · CASTE on "caste"; ANSWER C: a NEW sealed can C cut open on "caste" and ringed (C · ANSWERED); her words
           on two RECREATION cards (R10, R11): "...increased the burden on women..." (on "writes", marked on "burden") and
           "...'behave like multinationals'..." (observers she cites; on "Observers", marked on "multinationals").
6D (85-87) THE BOARD · 2006: the federation's board as 12 blank union plaques (12 UNION CHAIRMEN · UNI); NO-CONFIDENCE MOVE BY
           MOST OF THEM on "majority"; V. KURIEN · GCMMF CHAIRMAN 1973-2006 (role and dates) on "Kurien"; RESIGNED · 20 MAR
           2006 stamped on "resigned" (UNI · 20 MAR 2006 · ACCEPTED 24 MAR 2006). COSTS · DEC 2026: two bars on ONE axis from
           0 % (FAT PRICE · PER KG ₹875 TO ₹895; FEED · 70 KG BAG ₹1,720 TO ₹1,920): +2.3% on "two point", +11.6% on "eleven"
           ("?" until then); ONE UNION, ONE MONTH · AMUL DAIRY (KAIRA UNION) · FROM 1 DEC 2026 · AS REPORTED · DESHGUJARAT.
6E (88)    Kurien's own caution (1987, quoted in his May 2004 case study) on a big RECREATION card (R12), its words appearing
           on "Operation", marked on "not" and "poverty"; HIS OWN CAUTION · V. KURIEN · NDDB CHAIRMAN 1965-1998 (role and
           dates); 4C's gift (two sacks and a drum) beside it.
6F (89-93) FOUR LESSONS as four numbered objects, lit one by one on lines 90-93 (re-worded, rule 5): 1 OWN THE ROUTE (a
           milk route from a can to a market sign), 2 POOL TO BARGAIN (six small cans pour into one), 3 FIX THE BOTTLENECK (a
           dryer that starts), 4 CHECK SOURCE AND DATE (a claim chit stamped SOURCED · DATED); GENERAL LESSONS · NOT ADVICE;
           FOR EDUCATION ONLY · AMUL IS A CO-OPERATIVE, NOT A LISTED COMPANY printed in the world from "lessons"; the neel
           arrow out LEFT (to U6) on "date"; the station sinks back at E(93) + 0.1. The finale (chapters/finale.py) owns the
           turn onto U6 and the lift-off.
Facts from ctx.F only (FILM, STAGE-2, STAGE-3 and STAGE-4 BLOCKS). CARE: no politics (no state government, party or minister
named), people by role and dates, no honorific, each limit attributed and dated, factual tone, no "scandal" framing.
"""
import kit

from items import (LitTxt, ACC, ACC_DK, FINK, FMUTE, INK, MUTE, Arrow, BallotBox, CanGrid, Chit, DryerTop, HandPrints, MilkRoute,
                   OilDrum, OpenCrate, Paint, Pin, Ping, RecCard, RecCardLate, Ring, RubberStamp, Rule, Sack, SealedCan,
                   Shed, SignGrid, Tank, TinSign, Veil, WashedPrints, YardWall, draw_can, _hash)
from engine import Item, ramp, ease_out_cubic


class _Can(Item):
    """one generic can (the unit), dim until lit_t (as ch01's)"""
    z = 32

    def __init__(self, x, y, r, t_in, lit_t=None, lid=True, t_out=None, milk=False):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.r, self.lit_t, self.lid, self.milk = x, y, r, lit_t, lid, milk

    def bounds(self, res):
        import skia
        return skia.Rect.MakeXYWH(self.x - self.r * 2, self.y - self.r * 2, self.r * 4, self.r * 4)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        lit = 1.0 if self.lit_t is None else 0.55 + 0.45 * ramp(t, self.lit_t, 0.3)
        draw_can(c, self.x, self.y, self.r, a=a, lid=self.lid, milk=self.milk, lit=lit)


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

    def land(x, y, size, s, t, rgb=FINK, align="left", font="fig", q_from=None, **k):
        """a fact that lands at once on its word (no roll; '?' for each digit from q_from)"""
        return add(ctx.Land(x, y, size, 1, t, fmt=lambda v, s_=s: s_, align=align, rgb=rgb, font=font, spin_from=q_from, **k))

    # ======================================================================== 6A · WHY IT WORKED (lines 78-79)
    x, y = ctx.st(6, 0)
    tA = L(78) - 0.8
    t78w, t78o, t78c = W(78, "worked"), W(78, "owned"), W(78, "customer")
    t78d, t78b, t78m = W(78, "dairy"), W(78, "brand"), W(78, "market")
    t79t, t79u, t79m = W(79, "technology"), W(79, "unions"), W(79, "managers")
    paint(F.S6A_HEAD, x - 1830, y - 650, 118, tA, lit_t=t78w, ghost=True, align="left")
    # 1C's chain, recalled pale (1945), struck through on "owned"
    oy = y - 455
    txt(F.S6A_OLD[0], x - 1830, oy - 95, 66, tA, font="cond")
    for k in range(4):
        add(_Can(x - 1790 + k * 82, oy, 34, tA, lit_t=None))
    txt(F.S6A_OLD[1], x - 1830, oy + 105, 66, tA, font="cond")
    old = [(x - 1400, 610, F.S6A_OLD[2]), (x - 730, 570, F.S6A_OLD[3]), (x - 100, 420, F.S6A_OLD[4])]
    for cx_, w_, s_ in old:
        chit(cx_, oy, w_, 140, tA, None, s_, (), size=72, title_rgb=MUTE, title_lit=False)
    for x_a, x_b in ((x - 1500, x - 1415), (x - 780, x - 745), (x - 150, x - 115)):
        add(Arrow((x_a, oy), (x_b, oy), tA, dur=0.01, width=8, head=26, rgb=FMUTE))
    add(Rule((x - 1420, oy), (x - 150, oy), t78o, dur=0.45, width=14, rgb=ACC))
    txt(F.S6A_OLD_NOTE, x - 1400, oy + 125, 66, tA, font="cond")
    # the farmers' own route: cans -> society -> union dairy -> brand -> market, a hand print at every step
    ry = y + 170
    paint(F.S6A_NEW, x - 1830, y - 130, 92, tA, lit_t=t78o, ghost=True, align="left", font="head")
    for k in range(5):
        add(_Can(x - 1785 + (k % 3) * 92, ry - 60 + (k // 3) * 100, 40, tA, lit_t=t78o))
    add(TinSign(x - 1180, ry, 420, 150, tA, F.S6A_STEPS[0], size=70, lit_t=t78o + 0.3))
    add(Tank(x - 560, ry, 165, tA, lit_t=t78d))
    add(Sack(x - 90, ry - 40, 170, 205, tA, rot=-6, pop=False, sfx=False, lit_t=t78b))
    add(OilDrum(x + 120, ry + 20, 85, tA, pop=False, sfx=False))
    add(Pin(x + 420, ry - 20, F.S6A_STEPS[3], tA, size=80, side="b", lit_t=t78m))
    route = [(x - 1530, ry), (x - 1400, ry), (x - 960, ry), (x - 740, ry), (x - 380, ry), (x - 200, ry), (x + 220, ry),
             (x + 380, ry - 15)]
    add(MilkRoute(route, t78o, dur=1.3, width=14))
    txt(F.S6A_STEPS[1], x - 560, ry + 250, 70, t78d, rgb=FINK, align="center")
    txt(F.S6A_STEPS[2], x + 15, ry + 250, 70, t78b, rgb=FINK, align="center")
    steps = [(x - 1400, ry - 150), (x - 870, ry - 150), (x - 330, ry - 170), (x + 230, ry - 150)]
    add(HandPrints([(px, py, 84, -20 + 15 * k) for k, (px, py) in enumerate(steps)],
                   [t78o + 0.35 + 0.28 * k for k in range(4)], tA))
    txt(F.S6A_OWNED, x - 1830, y + 610, 76, t78c, rgb=FINK)
    txt(F.S6A_OWNED_SRC, x - 1830, y + 685, 66, t78c, font="cond")
    # the three things from II-IV (right column), each lit on its word
    RX = x + 640
    add(DryerTop(RX + 120, y - 470, 135, tA, run_t=t79t, lit_t=t79t))
    add(Shed(RX + 130, y + 30, 330, 220, tA, roof="tin", chimney=False, dock=True, lit_t=t79u))
    box = add(BallotBox(RX + 130, y + 500, 270, 180, tA, lit_t=t79m, pulse_t=(t79m + 0.1,)))
    for k, (tt, (ti, su)) in enumerate(zip((t79t, t79u, t79m), F.S6A_WHY)):
        yy = (y - 470, y + 30, y + 500)[k]
        paint(ti, RX + 380, yy - 10, 84, tA, lit_t=tt, ghost=True, align="left", font="head")
        txt(su, RX + 380, yy + 70, 66, tt, rgb=FMUTE, font="cond")
    hold(L(78) + 0.40, E(79) - 0.2, x, y, light=(x - 400, y))

    # ======================================================================== 6B · OUTSIDE MONEY · TWICE; SHELTERED (lines 80-81)
    x, y = ctx.st(6, 1)
    tB = L(80) - 0.8
    t80o, t80p, t80f = W(80, "Outside"), W(80, "powder"), W(80, "Operation")
    t81n, t81s, t81g = W(81, "Narayanan"), W(81, "sheltered"), W(81, "global")
    paint(F.S6B_HEAD, x - 1830, y - 650, 118, tB, lit_t=t80o, ghost=True, align="left")
    for k in range(3):                                       # 2D's three aid crates, opened again on "powder"
        add(OpenCrate(x - 1620 + k * 400, y - 330, 340, 230, tB, t80p + 0.12 * k, contents=("cans", "gear", "papers")[k],
                      rot=(-3, 2, -2)[k]))
    chit(x - 1830, y + 70, 1150, 250, tB, t80p, F.S6B_1955[0], [F.S6B_1955[1]], size=76, sub_size=72, title_rgb=INK,
         title_lit=False, sub_fonts=["condb"], sub_rgbs=[ACC_DK])
    for k, (sx, sy, r_) in enumerate([(x - 450, y - 350, -6), (x - 240, y - 320, 5), (x - 30, y - 360, -3)]):
        add(Sack(sx, sy, 180, 225, tB, rot=r_, pop=False, sfx=False, lit_t=t80f))
    for dx in (x + 190, x + 395):
        add(OilDrum(dx, y - 340, 95, tB, pop=False, sfx=False))
    add(Ping(x - 80, y - 345, t80f, r=330, rings=1))
    chit(x - 560, y + 70, 1150, 320, tB, t80f, F.S6B_OF[0], F.S6B_OF[1].split(" · "), size=76, sub_size=72, title_rgb=INK,
         title_lit=False, sub_fonts=["condb", "condb"], sub_rgbs=[ACC_DK, INK])
    src1, src2 = F.S6B_SRC.split(" · NDDB")
    txt(src1, x - 1830, y + 270, 66, t80p, font="cond")
    src2a, src2b = ("NDDB" + src2).split(" · WORLD")
    txt(src2a, x - 560, y + 300, 66, t80f, font="cond")
    txt("WORLD" + src2b, x - 560, y + 365, 66, t80f, font="cond")
    # right: a little protected yard (ILLUSTRATION) and her words
    wx0, wy0, wx1, wy1 = x + 800, y - 640, x + 1760, y - 270
    add(YardWall(wx0, wy0, wx1, wy1, tB, lit_t=t81s))
    add(CanGrid(wx0 + 150, wy0 + 120, 42, [(tB, 10)], tB, cols=5, pitch=140, sfx=False))
    for k, (a_, b_) in enumerate([((x + 1060, y - 800), (x + 1060, wy0 - 45)), ((x + 1500, y - 800), (x + 1500, wy0 - 45)),
                                  ((x + 1880, y - 450), (wx1 + 45, y - 450))]):
        add(Arrow(a_, b_, t81s + 0.12 * k, dur=0.35, width=8, head=30, rgb=FMUTE, dash=(30, 22)))
    txt(F.S6B_WALL[0], wx0, wy1 + 95, 76, t81s, rgb=FINK)
    txt(F.S6B_WALL[1], wx0, wy1 + 160, 66, t81s, font="cond")
    txt("S. NARAYANAN · ECONOMIST", x + 1830, y - 5, 70, t81n, rgb=FINK, font="condb", align="right")
    hq = RecCard.need_h(len(F.S6B_Q), 76)
    add(RecCardLate(x + 1255, y + 40 + hq / 2, 1150, hq, tB, F.S6B_Q, t81n, header="THE INDIA FORUM · 2 DEC 2019",
                    footer=F.RECREATION, size=76, hi=[(1, t81s + 0.05), (2, t81g + 0.05)], header_size=66))
    hold(L(80) + 0.35, E(81) - 0.2, x, y)

    # ======================================================================== 6C · NOT EVERYWHERE; ANSWER C (lines 82-84)
    x, y = ctx.st(6, 2)
    tC = L(82) - 0.8
    t82e, t82i, t82c = W(82, "everywhere"), W(82, "interference"), W(82, "caste")
    t83w, t83b = W(83, "writes"), W(83, "burden")
    t84o, t84m = W(84, "Observers"), W(84, "multinationals")
    paint(F.S6C_HEAD, x - 1830, y - 650, 118, tC, lit_t=t82e, ghost=True, align="left")
    pts = [(x - 1660 + (k % 3) * 340, y - 440 + (k // 3) * 260, 200) for k in range(6)]
    add(WashedPrints(pts, tC, fail={1: t82e + 0.05, 3: t82e + 0.30, 5: t82e + 0.55}))
    txt(F.S6C_COPIES, x - 760, y - 160, 66, tC, font="cond")
    chit(x - 1830, y + 200, 1620, 300, tC, t82i, F.S6C_WB[0], [F.S6C_WB[1], F.S6C_WB[2]], size=70, sub_size=84,
         title_rgb=INK, title_lit=False, sub_fonts=["head", "cond"], sub_rgbs=[ACC_DK, INK])
    chit(x - 1830, y + 540, 1620, 230, tC, t82c, F.S6C_CRIT[0], [F.S6C_CRIT[1]], size=70, sub_size=84,
         title_rgb=INK, title_lit=False, sub_fonts=["head"], sub_rgbs=[ACC_DK])
    # her words: two RECREATION cards (her own; observers she cites)
    h1 = RecCard.need_h(1, 76)
    add(RecCardLate(x + 1000, y - 790 + h1 / 2, 1660, h1, tC, [F.S6C_Q[0]], t83w, header=F.S6C_Q_HDR, footer=F.RECREATION,
                    size=76, hi=[(0, t83b)], header_size=66))
    add(RecCardLate(x + 1000, y - 790 + h1 + 40 + h1 / 2, 1660, h1, tC, [F.S6C_Q[1]], t84o,
                    header=F.S6C_Q2_HDR, footer=F.RECREATION, size=76,
                    hi=[(0, t84m)], header_size=66))
    # ANSWER C: a NEW sealed can, cut open on "caste" and ringed (1B's three stay sealed; 5F's handed it over)
    cyC = y + 470
    scC = add(SealedCan(x + 330, cyC, 150, tC, "C", lit_t=t82e, open_t=t82c))
    add(Ring(x + 330, cyC, 270, t82c + 0.35, width=12, rgb=ACC))
    chit(x + 650, cyC, 1180, 400, t82c - 0.1, t82c + 0.2, F.S6C_ANS[0], [F.S6C_ANS[1], F.S6C_ANS[2]], size=92, sub_size=80,
         sub_fonts=["condb", "condb"], sub_rgbs=[INK, INK], title_rgb=ACC_DK)
    ctx.answer_C = scC
    hold(L(82) + 0.35, E(84) - 0.2, x, y)

    # ======================================================================== 6D · THE BOARD, 2006; COSTS, DEC 2026 (lines 85-87)
    x, y = ctx.st(6, 3)
    tD = L(85) - 0.8
    t85m, t85b, t85k, t85r = W(85, "majority"), W(85, "board"), W(85, "Kurien"), W(85, "resigned")
    t86c, t86d, t86p, t86t = W(86, "Costs"), W(86, "December"), W(86, "price"), W(86, "two point")
    t87r, t87s, t87e = W(87, "report"), W(87, "seventy-kilo"), W(87, "eleven")
    paint(F.S6D_HEAD, x - 1830, y - 650, 118, tD, lit_t=t85b, ghost=True, align="left")
    add(SignGrid(x - 1730, y - 470, 180, 96, [(tD, 12)], tD, cols=6, sfx=False))
    add(Ping(x - 1215, y - 410, t85m, r=420, rings=1))
    chit(x - 1830, y - 60, 1600, 270, tD, t85m, F.S6D_BOARD[0] + " · " + F.S6D_BOARD[1], [F.S6D_BOARD[2]], size=72,
         sub_size=76, title_rgb=INK, title_lit=False, sub_fonts=["condb"], sub_rgbs=[ACC_DK])
    chit(x - 1830, y + 360, 1150, 290, tD, t85k, F.S6D_CHAIR[0], [F.S6D_CHAIR[1], F.S6D_CHAIR[2]], size=84, sub_size=72,
         title_rgb=INK, title_lit=False, sub_fonts=["condb", "cond"], sub_rgbs=[INK, ACC_DK])
    add(RubberStamp(F.S6D_STAMP[0], x - 360, y + 340, 92, t85r, rot=-7, sub=F.S6D_STAMP[1], rgb=FINK, sub_size=66))
    txt(F.S6D_SRC, x - 1830, y + 610, 66, t85r, font="cond")
    # costs, December 2026: two horizontal bars on ONE axis from 0 %
    CX0 = x + 150
    k_pc = 96.0                                              # world px per percentage point (12 % = 1,152 px)
    paint(F.S6D_COST_HEAD, CX0, y - 650, 118, tD, lit_t=t86c, ghost=True, align="left")
    txt(F.S6D_SRC2, CX0, y - 565, 66, t86d, font="cond")
    rows = [(y - 330, F.S6D_FAT, F.S6_FAT[0], t86p, t86t, F.S6D_FAT_Q[0]),
            (y - 60, F.S6D_FEED, F.S6_FAT[1], t87s, t87e, F.S6D_FAT_Q[1])]
    for (by, (name, rs, val), v, t_lab, t_val, q) in rows:
        add(LitTxt(name, CX0 + 40, by - 85, 76, tD, t_lab - 0.2, font="condb", align="left", track=0.03))
        txt("· " + rs, CX0 + 40 + kit.text_width(doc.res(), name + " ", 76, "condb", 0.03), by - 85, 76, t_lab - 0.2, rgb=FINK)
        add(_HBar(CX0, by, v * k_pc, 100, t_val - 0.05, tD, lit_t=t_val))
        land(CX0 + v * k_pc + 40, by + 45, 130, val, t_val, rgb=ACC, q_from=t_lab - 0.2, font="fig")
    ax_y = y + 90
    add(Rule((CX0, y - 390), (CX0, ax_y), tD, dur=0.01, width=9, rgb=FINK))
    add(Rule((CX0, ax_y), (CX0 + 12 * k_pc + 40, ax_y), tD, dur=0.01, width=9, rgb=FINK))
    for v in F.S6D_AXIS[1]:
        add(Rule((CX0 + v * k_pc, ax_y), (CX0 + v * k_pc, ax_y + 30), tD, dur=0.01, width=8, rgb=FINK))
        txt(f"{v}%", CX0 + v * k_pc, ax_y + 105, 66, tD, align="center", font="cond")
    txt(F.S6D_AXIS[0] + " · ONE AXIS FROM 0", CX0, ax_y + 180, 66, tD, align="left", font="cond")
    txt(F.S6D_ONE[1], CX0, y + 420, 96, t87r, rgb=FINK, font="head")
    txt(F.S6D_ONE[0], CX0, y + 500, 66, t87r, font="cond")
    hold(L(85) + 0.35, E(87) - 0.2, x, y)

    # ======================================================================== 6E · KURIEN'S OWN CAUTION, 1987 (line 88)
    x, y = ctx.st(6, 4)
    tE = L(88) - 0.8
    t88k, t88o, t88n, t88p = W(88, "Kurien"), W(88, "Operation"), W(88, "not"), W(88, "poverty")
    for k, (sx, sy, r_) in enumerate([(x - 1660, y + 330, -6), (x - 1440, y + 360, 5)]):
        add(Sack(sx, sy, 180, 225, tE, rot=r_, pop=False, sfx=False))
    add(OilDrum(x - 1220, y + 340, 95, tE, pop=False, sfx=False))
    txt(F.S6B_OF[0].split(" · ")[1], x - 1830, y + 560, 70, tE, font="condb", rgb=FMUTE)
    txt(F.S6B_OF[0].split(" · ")[0], x - 1830, y + 630, 66, tE, font="cond")
    QS = 124
    hq = RecCard.need_h(len(F.S6E_Q), QS, hs=70)
    add(RecCardLate(x + 100, y - 780 + hq / 2, 3300, hq, tE, F.S6E_Q, t88o, header=F.S6E_Q_HDR, footer=F.RECREATION, size=QS,
                    hi=[(0, t88n), (1, t88p)], header_size=70))
    chit(x - 450, y + 380, 2100, 300, tE, t88k + 0.05, F.S6E_CHIT[0], [F.S6E_CHIT[1], F.S6E_CHIT[2]], size=84, sub_size=72,
         title_rgb=ACC_DK, title_lit=False, sub_fonts=["condb", "cond"], sub_rgbs=[INK, ACC_DK])
    hold(L(88) + 0.30, E(88) - 0.2, x, y)

    # ======================================================================== 6F · FOUR LESSONS (lines 89-93)
    x, y = ctx.st(6, 5)
    tF = L(89) - 0.8
    t89l = W(89, "lessons")
    tl = [W(90, "owns"), W(91, "bargaining"), W(92, "bottleneck"), W(93, "claim")]
    t93d = W(93, "date")
    paint(F.S6F_HEAD, x - 1830, y - 650, 118, tF, lit_t=t89l, ghost=True, align="left")
    txt(F.S6F_GENERAL, x + 1830, y - 660, 70, t89l, rgb=FMUTE, align="right")
    cols = [x - 1400, x - 480, x + 440, x + 1360]
    oy = y - 230
    for k, cx_ in enumerate(cols):
        paint(str(k + 1), cx_ - 420, oy - 200, 150, tF, lit_t=tl[k], ghost=True, align="left", font="fig", rgb=ACC)
        paint(F.S6F_LESSONS[k], cx_, y + 170, 76, tl[k] - 0.3, lit_t=tl[k], align="center", font="head")
        txt(F.S6F_SUBS[k], cx_, y + 250, 66, tl[k] + 0.2, rgb=FMUTE, align="center", font="cond")
    # 1: a milk route from a can to a market sign
    c0 = cols[0]
    add(_Can(c0 - 280, oy + 30, 80, tF, lit_t=tl[0]))
    add(MilkRoute([(c0 - 180, oy + 30), (c0 - 50, oy - 50), (c0 + 60, oy + 40), (c0 + 140, oy)], tl[0], dur=0.8, width=13))
    add(TinSign(c0 + 270, oy, 400, 150, tF, "MARKET", size=70, lit_t=tl[0] + 0.5))
    add(HandPrints([(c0 - 50, oy + 150, 90, -10)], [tl[0] + 0.6], tF))
    # 2: six small cans pour into one big can (pooling)
    c1 = cols[1]
    add(CanGrid(c1 - 350, oy - 120, 44, [(tF, 6)], tF, cols=2, pitch=120, sfx=False))
    for k in range(3):
        add(Arrow((c1 - 170, oy - 120 + k * 120), (c1 + 60, oy + 5), tl[1] + 0.1 * k, dur=0.35, width=9, head=30, rgb=FINK))
    add(_Can(c1 + 230, oy + 10, 140, tF, lit_t=tl[1] + 0.35, lid=False, milk=True))
    # 3: the bottleneck fixed: a dryer that starts
    add(DryerTop(cols[2], oy, 200, tF, run_t=tl[2], lit_t=tl[2]))
    # 4: a claim chit stamped SOURCED · DATED
    c3 = cols[3]
    chit(c3 - 400, oy, 800, 360, tF, None, "A CLAIM", (), size=76, title_rgb=MUTE, title_lit=False)
    add(RubberStamp("SOURCED · DATED", c3, oy + 125, 72, tl[3] + 0.15, rot=-3, rgb=ACC_DK))
    # honesty in the world (readable from "lessons", long before line 93 ends)
    txt(F.S6F_HONEST[0], x, y + 450, 100, t89l, rgb=FINK, align="center", font="head")
    txt(F.S6F_HONEST[1], x, y + 535, 76, t89l, rgb=FINK, align="center")
    add(Arrow((x - 1250, y + 660), (x - 1820, y + 660), t93d, dur=0.4, width=14, head=64, rgb=ACC))
    hold(L(89) + 0.35, E(93) - 0.15, x, y)
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(93) + 0.1, strength=0.30))


class _HBar(Item):
    """one horizontal bar from x0 (0 %) to x0 + w, h tall, centred on y: it grows from t over 0.45 s (a picture of the rise;
    its figure is a separate Land); lime plaster, edged neel from lit_t"""
    z = 28

    def __init__(self, x0, y, w, h, t, t_in, lit_t=None):
        super().__init__(t_in, None, None, True)
        self.x0, self.y, self.w, self.h, self.t, self.lit_t = x0, y, w, h, t, lit_t

    def bounds(self, res):
        import skia
        return skia.Rect.MakeLTRB(self.x0 - 50, self.y - self.h, self.x0 + self.w + 80, self.y + self.h)

    def cues(self):
        return [("slide", self.t, 0.05, {})] if self.sfx else []

    def draw(self, c, res, t):
        import skia
        from engine import paint as _p
        a = self.fade(t)
        u = ease_out_cubic(ramp(t, self.t, 0.45))
        if a <= 0:
            return
        R0 = skia.Rect.MakeLTRB(self.x0, self.y - self.h / 2, self.x0 + self.w, self.y + self.h / 2)
        pe = _p((230, 224, 208), 0.35 * a, stroke=5)
        pe.setPathEffect(skia.DashPathEffect.Make([24, 18], 0))
        if u <= 0:
            return
        R = skia.Rect.MakeLTRB(self.x0, self.y - self.h / 2, self.x0 + self.w * u, self.y + self.h / 2)
        c.drawRect(skia.Rect.MakeLTRB(R.left() + 18, R.top() + 16, R.right() + 18, R.bottom() + 16), _p((30, 20, 12), 0.4 * a, blur=14))
        c.drawRect(R, _p((230, 224, 208), 0.92 * a))
        if self.lit_t is not None and t >= self.lit_t:
            c.drawRect(R, _p(ACC, 0.95 * a * ramp(t, self.lit_t, 0.3), stroke=12))
