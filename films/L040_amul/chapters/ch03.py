"""Chapter III · THE ANAND PATTERN (lines 39-51; row 3, y = 6,000, running RIGHT; stations 3A..3F at x = 0 ... 27,000).

3A (39-40) TIER 1 · A VILLAGE SOCIETY: the society's tin sign over a wooden counter with its collection can; a member's
           passbook opens on "share" (MEMBER · 1 SHARE, stamped PAID); MEMBERSHIP · BUY 1 SHARE · SELL MILK ONLY TO THE
           SOCIETY (NDDB); a member's can slides in and milk flows to the counter on "pours" (DAILY).
3B (41-43) PAY · BONUS · VOTE: the fat-test bottle glints on "tested"; the PAYMENT SLIP · PAID ON FAT % + SNF % lights on
           "fat"; three members (an ILLUSTRATION: 3, 2 and 1 cans) get YEAR-END BONUS coins in proportion on "bonus" (SHARED BY
           LITRES POURED); OPEN TO ALL · REGARDLESS OF CASTE, CREED OR COMMUNITY (Amul Dairy); each member drops ONE slip into
           a tin ballot box on "One member" (ONE VOTE EACH · WHATEVER THEY POUR).
3C (44-45) MILK OUT · MONEY BACK: the societies -> a DISTRICT UNION (a steel tank and feed; OWNED BY THE SOCIETIES; PROCESSING ·
           FEED / VET CARE · BREEDING) -> a STATE FEDERATION (a depot with a dock; OWNED BY THE UNIONS; ONE BRAND): milk routes
           flow out tier by tier, brass coins flow back (NDDB).
3D (46-48) WHO HIRES WHOM: PROFESSIONALS (hired by the board) on "Professionals", THE BOARD (elected by members) and the members'
           hand prints on "boards" / "farmers"; ACCOUNTABLE TO ELECTED LEADERS (NDDB); Kurien's words on two RECREATION cards
           (grey rows until spoken): "They can hire me, they can fire me." (recalling 1964) and "first find a Bombay" (May 2004);
           ANSWER B, PART 1: a NEW sealed can B is cut open on "market" and ringed (OWNERS: THE FARMERS · WHERE THE RUPEES GO:
           SEE V).
3E (49-50) FOUR TIERS · TODAY (chapter III's revealing move): the camera arrives low and close on the base and rises as the
           PYRAMID is built tier by tier with real dated counts: 36 LAKH FARMERS (FY2025-26 · GCMMF · 5 APR 2026), ≈ 18,600
           VILLAGE SOCIETIES (AMUL.COM · READ 31 DEC 2026), 18 DISTRICT UNIONS, 1 FEDERATION · GCMMF; AREAS NOT TO SCALE; THE
           AVERAGE SOCIETY: ≈ 194 FARMERS, ≈ 1,700 L A DAY = 6.8 CANS on the unit (AVERAGES · COMPUTED).
3F (51)    the pattern's stamp is pressed again and again across the clay (ILLUSTRATION · COPIES); NEXT: IV · OPERATION FLOOD and
           the neel arrow out RIGHT; the station sinks back.
Facts from ctx.F only (the FILM BLOCK and the STAGE-2 BLOCK); every figure lands at once on its word.
"""
import kit

from items import (ACC, ACC_DK, FINK, FMUTE, INK, MUTE, Arrow, BallotBox, CanGrid, Chit, CoinRoute, CoinRow, Counter,
                   HandPrints, LitTxt, MilkRoute, Paint, PartCan, Passbook, Ping, Pyramid, RecCardLate, RecCard, Ring, Sack,
                   SealedCan, Shed, SlipFly, StampPrints, Tank, TestBottle, TinSign, Veil, _hash, draw_can)
from engine import Item, ramp


class _Can(Item):
    """one generic can that slides in from (dx, dy) at t_in (a member bringing the daily can)"""
    z = 30

    def __init__(self, x, y, r, t_in, dx=0.0, dy=0.0, milk=False, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.r, self.dx, self.dy, self.milk = x, y, r, dx, dy, milk

    def bounds(self, res):
        import skia
        return skia.Rect.MakeXYWH(self.x - self.r * 2 - abs(self.dx), self.y - self.r * 2 - abs(self.dy),
                                  self.r * 4 + 2 * abs(self.dx), self.r * 4 + 2 * abs(self.dy))

    def draw(self, c, res, t):
        from engine import ease_out_cubic
        u = ramp(t, self.t_in, 0.45)
        a = self.fade(t) * min(1.0, u * 3)
        if a <= 0:
            return
        e = 1 - ease_out_cubic(u)
        draw_can(c, self.x + self.dx * e, self.y + self.dy * e, self.r, a, lid=not self.milk, milk=self.milk)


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

    def lit(text, x, y, size, t_in, lit_t, rgb=FINK, align="left", font="condb", **k):
        return add(LitTxt(text, x, y, size, t_in, lit_t, font=font, align=align, rgb=rgb, track=k.pop("track", 0.03), **k))

    # ======================================================================== 3A · TIER 1: A VILLAGE SOCIETY (lines 39-40)
    x, y = ctx.st(3, 0)
    tA = L(39) - 0.8
    t39o = W(39, "owned")
    t40sh, t40so, t40p, t40e = W(40, "share"), W(40, "society"), W(40, "pours"), W(40, "every")
    paint(F.S3A_HEAD, x - 1830, y - 650, 118, tA, lit_t=t39o, ghost=True, align="left")
    add(Counter(x - 1260, y - 40, 980, 300, tA))
    add(TinSign(x - 1300, y - 400, 760, 200, tA, F.S3A_SIGN, size=84, lit_t=t40so))
    add(_Can(x - 1420, y - 40, 120, tA, milk=True))
    add(_Can(x - 520, y + 330, 105, t40p - 0.55, dx=380, dy=160))                 # a member brings the day's can
    add(MilkRoute([(x - 600, y + 260), (x - 900, y + 120), (x - 1300, y + 20)], t40p, dur=0.5, width=14, speed=600, gap=240))
    paint(F.S3A_DAILY, x - 1000, y + 360, 84, tA, lit_t=t40e, ghost=True, font="condb", align="center")
    add(HandPrints([(x - 300, y + 470, 100, -15)], [t40p - 0.3], tA))
    add(Passbook(x + 620, y - 200, 560, 720, tA, t40sh, title=F.S3A_BOOK, page=F.S3A_PAGE))
    chit(x + 100, y + 470, 1500, 330, tA, t40sh, F.S3A_RULE[0], [F.S3A_RULE[1], F.S3A_RULE[2]], size=84, sub_size=84,
         sub_fonts=["head", "cond"], sub_rgbs=[ACC_DK, INK], title_rgb=INK, title_lit=False)
    txt(F.S3A_SRC, x + 100, y + 700, 66, t40sh, font="cond")
    hold(L(39) + 0.40, E(40) - 0.2, x, y)

    # ======================================================================== 3B · PAY · BONUS · VOTE (lines 41-43)
    x, y = ctx.st(3, 1)
    tB = L(41) - 0.8
    t41t, t41f = W(41, "tested"), W(41, "fat")
    t42e, t42b, t42p = W(42, "end"), W(42, "bonus"), W(42, "poured")
    t43o, t43c, t43m, t43v = W(43, "open"), W(43, "caste"), W(43, "One member"), W(43, "vote")
    paint(F.S3B_HEAD, x - 1830, y - 650, 118, tB, lit_t=t41t, ghost=True, align="left")
    add(TestBottle(x - 1330, y - 280, 820, tB, rot=-8, lit_t=t41t))
    add(Ping(x - 1340, y - 300, t41t, r=200, rings=1))
    chit(x - 1830, y + 330, 1100, 330, tB, t41f, F.S3B_SLIP[0], [F.S3B_SLIP[1], F.S3B_SLIP[2]], size=84, sub_size=84,
         sub_fonts=["head", "cond"], sub_rgbs=[ACC_DK, INK], title_rgb=INK, title_lit=False)
    txt(F.S3A_SRC, x - 1830, y + 560, 66, t41f, font="cond")
    # the bonus: three members (3, 2, 1 cans: an illustration) and bonus coins in proportion
    paint(F.S3B_BONUS[0], x - 560, y - 470, 96, tB, lit_t=t42e, ghost=True, align="left", font="head")
    rows = [y - 300, y - 60, y + 180]
    for k, (n, ry) in enumerate(zip(F.S3B_MEMBERS, rows)):
        add(HandPrints([(x - 490, ry, 96, 80)], [tB + 0.1 * k], tB))
        add(CanGrid(x - 320, ry, 55, [(tB, n)], tB, cols=3, pitch=128))
        add(CoinRow(x + 110, ry, n, 44, t42b + 0.18 * k, wave=0.4, pitch=104))
    txt(F.S3B_BONUS[1], x - 560, y + 380, 76, t42p - 0.1, rgb=FINK)
    txt(F.S3B_ILLUS, x - 560, y + 452, 66, tB, font="cond")
    # open to all; one vote each (each member drops ONE slip, whatever they pour)
    paint(F.S3B_OPEN[0], x + 700, y - 470, 110, tB, lit_t=t43o, ghost=True, align="left", font="head")
    lit(F.S3B_OPEN[1], x + 700, y - 385, 76, tB, t43c - 0.1)
    lit(F.S3B_OPEN[2], x + 700, y - 305, 76, tB, t43c - 0.1)
    txt(F.SRC_PEOPLE, x + 700, y - 235, 66, t43c - 0.1, font="cond")
    bx, by = x + 1265, y + 40
    pulses = [t43m + 0.18 * k + 0.75 for k in range(3)]
    box = add(BallotBox(bx, by, 520, 340, tB, lit_t=t43m, pulse_t=pulses))
    for k, ry in enumerate(rows):
        add(SlipFly((x - 490, ry), box.slot(), t43m + 0.18 * k, dur=0.75, lift=220))
    paint(F.S3B_VOTE[0], bx, y + 390, 100, t43v - 0.3, lit_t=t43v, align="center", font="head", rgb=ACC)
    txt(F.S3B_VOTE[1], bx, y + 470, 76, t43v, rgb=FINK, align="center")
    hold(L(41) + 0.35, E(43) - 0.2, x, y)

    # ======================================================================== 3C · MILK OUT, MONEY BACK (lines 44-45)
    x, y = ctx.st(3, 2)
    tC = L(44) - 0.8
    t44s, t44o, t44d, t44b, t44p = W(44, "societies"), W(44, "own"), W(44, "district"), W(44, "buys"), W(44, "processes")
    t45u, t45o, t45f, t45s, t45b = W(45, "unions"), W(45, "own"), W(45, "federation"), W(45, "sells"), W(45, "brand")
    paint("MILK OUT · MONEY BACK", x - 1830, y - 650, 118, tC, lit_t=t44s, ghost=True, align="left")
    for k in range(3):                                       # the village societies (tier 1)
        sy = y - 460 + k * 180
        add(TinSign(x - 1560, sy, 440, 140, tC, F.S3A_SIGN, size=66, lit_t=t44s))
        add(CanGrid(x - 1230, sy, 62, [(tC, 1)], tC, cols=1))
    paint(F.S3C_SOC, x - 1560, y + 70, 100, tC, lit_t=t44s, ghost=True, align="center", font="head")
    txt(F.S3C_SRC, x - 1830, y + 400, 66, tC, font="cond")
    # the district union (tier 2): a tank, feed
    add(Tank(x - 150, y - 290, 250, tC, lit_t=t44d))
    add(Sack(x + 200, y - 470, 170, 210, tC, rot=8, pop=False, sfx=False))
    add(Sack(x + 230, y - 250, 170, 210, tC, rot=-6, pop=False, sfx=False))
    paint(F.S3C_UNION[0], x - 150, y + 60, 100, tC, lit_t=t44d, ghost=True, align="center", font="head")
    txt(F.S3C_UNION[1], x - 150, y + 140, 72, t44d, font="cond", align="center")
    lit(F.S3C_UNION[2], x - 150, y + 230, 76, tC, t44p, align="center")
    lit(F.S3C_UNION[3], x - 150, y + 310, 76, tC, t44p, align="center")
    # the state federation (tier 3): a depot with a loading dock
    add(Shed(x + 1260, y - 360, 900, 440, tC, roof="tin", chimney=False, dock=True, lit_t=t45f))
    paint(F.S3C_FED[0], x + 1260, y + 150, 100, tC, lit_t=t45f, ghost=True, align="center", font="head")
    txt(F.S3C_FED[1], x + 1260, y + 230, 72, t45f, font="cond", align="center")
    paint(F.S3C_FED[2], x + 1260, y + 370, 110, t45b - 0.3, lit_t=t45b, align="center", font="head", rgb=ACC)
    # milk flows out tier by tier; money flows back
    add(MilkRoute([(x - 1120, y - 300), (x - 440, y - 300)], t44b, dur=0.6, width=14))
    add(MilkRoute([(x + 140, y - 120), (x + 790, y - 160)], t45f, dur=0.6, width=14))
    add(CoinRoute([(x + 790, y - 20), (x + 140, y - 20)], t45s + 0.2, dur=0.6, width=10, rgb=(214, 178, 110), drop_r=30))
    add(CoinRoute([(x - 440, y - 150), (x - 1120, y - 150)], t45s + 0.6, dur=0.6, width=10, rgb=(214, 178, 110), drop_r=30))
    lit(F.S3C_MILK, x - 780, y - 345, 70, tC, t44b, align="center")
    lit(F.S3C_MONEY, x - 780, y - 70, 70, tC, t45s + 0.6, align="center")
    lit(F.S3C_MILK, x + 465, y - 200, 70, tC, t45f, align="center")
    lit(F.S3C_MONEY, x + 465, y + 60, 70, tC, t45s + 0.2, align="center")
    hold(L(44) + 0.35, E(45) - 0.2, x, y)

    # ======================================================================== 3D · WHO HIRES WHOM; KURIEN'S WORDS; ANSWER B, PART 1 (46-48)
    x, y = ctx.st(3, 3)
    tD = L(46) - 0.8
    t46r, t46p, t46a, t46b, t46f, t46e = W(46, "runs"), W(46, "Professionals"), W(46, "answerable"), W(46, "boards"), W(46, "farmers"), W(46, "elect")
    t47k, t47h, t47f = W(47, "Kurien"), W(47, "hire"), W(47, "fire")
    t48r, t48a, t48b, t48m = W(48, "rule"), W(48, "Anand"), W(48, "Bombay"), W(48, "market")
    paint(F.S3D_HEAD, x - 1830, y - 650, 118, tD, lit_t=t46r, ghost=True, align="left")
    pts, tt = [], []
    for k in range(6):                                       # the members' hand prints
        pts.append((x - 1760 + (k % 3) * 150 + 30 * _hash(k * 1.9), y - 520 + (k // 3) * 150 + 20 * _hash(k * 2.7), 96, -20 + 40 * _hash(k * 3.1)))
        tt.append(t46f + 0.08 * k)
    add(HandPrints(pts, tt, tD))
    lit(F.S3D_FARMERS, x - 1830, y - 250, 76, tD, t46f)
    add(Arrow((x - 1300, y - 450), (x - 1080, y - 450), t46e, dur=0.35, width=12, head=46, rgb=FINK))
    chit(x - 1050, y - 450, 1110, 250, tD, t46b, F.S3D_BOARD[0], [F.S3D_BOARD[1]], size=90, sub_size=76,
         sub_fonts=["cond"], sub_rgbs=[ACC_DK], title_rgb=INK, title_lit=False)
    add(Arrow((x - 500, y - 320), (x - 500, y - 250), t46b + 0.3, dur=0.3, width=12, head=42, rgb=FINK))
    chit(x - 1050, y - 110, 1110, 250, tD, t46p, F.S3D_PROS[0], [F.S3D_PROS[1]], size=90, sub_size=76,
         sub_fonts=["cond"], sub_rgbs=[ACC_DK], title_rgb=INK, title_lit=False)
    lit(F.S3D_ACC[0], x - 1830, y + 110, 70, tD, t46a)
    txt(F.S3D_ACC[1], x - 1830, y + 180, 66, t46a, font="cond")
    scB = add(SealedCan(x - 1600, y + 470, 140, tD, "B", lit_t=t48r, open_t=t48m))
    add(Ring(x - 1600, y + 470, 255, t48m + 0.35, width=12, rgb=ACC))
    chit(x - 1300, y + 470, 1360, 330, tD, t48m + 0.2, F.S3D_ANS[0], [F.S3D_ANS[1], F.S3D_ANS[2]], size=92, sub_size=80,
         sub_fonts=["condb", "cond"], sub_rgbs=[INK, ACC_DK], title_rgb=ACC_DK, title_lit=False)
    h1, h2 = RecCard.need_h(len(F.S3D_Q1), 84), RecCard.need_h(len(F.S3D_Q2), 84)
    add(RecCardLate(x + 1030, y - 790 + h1 / 2, 1600, h1, tD, F.S3D_Q1, t47k, header=F.S3D_Q1_HDR, footer=F.RECREATION,
                    size=84, hi=[(0, t47h + 0.05), (1, t47f + 0.05)], header_size=66))
    add(RecCardLate(x + 1030, y - 790 + h1 + 40 + h2 / 2, 1600, h2, tD, F.S3D_Q2, t48r, header=F.S3D_Q2_HDR, footer=F.RECREATION,
                    size=84, hi=[(2, t48b + 0.05)], header_size=66))
    txt(F.S3D_SRC, x + 230, y - 790 + h1 + 40 + h2 + 75, 66, tD, font="cond")
    hold(L(46) + 0.35, E(48) - 0.2, x, y)
    ctx.answer_B1 = scB

    # ======================================================================== 3E · THE PYRAMID WITH REAL COUNTS (lines 49-50)
    x, y = ctx.st(3, 4)
    tE = L(49) - 0.8
    t49p, t49t, t49e, t49u, t49o = W(49, "pyramid"), W(49, "thirty-six"), W(49, "eighteen"), W(49, "eighteen unions"), W(49, "one federation")
    t50a, t50n, t50s, t50l = W(50, "average"), W(50, "ninety-four"), W(50, "seventeen"), W(50, "litres")
    paint(F.S3E_HEAD, x - 1830, y - 650, 118, tE, lit_t=t49p, ghost=True, align="left")
    lit(F.S3E_NTS, x - 1830, y - 570, 70, tE, t49p)
    PX = x - 900
    tiers_t = [t49t, t49e, t49u, t49o]
    pyr = add(Pyramid(PX, y + 720, [1850, 1400, 950, 500], 270, tiers_t, tE, gap=20, slope=200))
    sizes = [150, 140, 140, 130]
    for k, ((fig, words, src), tk) in enumerate(zip(F.S3E_TIERS, tiers_t)):
        ty = pyr.tier_y(k)
        add(ctx.Land(PX, ty + sizes[k] * 0.30, sizes[k], 1, tk + 0.05, fmt=lambda v, f_=fig: f_, align="center", rgb=ACC_DK))
        lx = PX + pyr.widths[k] / 2 + 40                    # clear of the tier's foot
        txt(words, lx, ty - 6, 90 if k else 96, tk + 0.05, rgb=FINK, font="head")
        parts = src.rsplit(" · ", 1) if " · " in src else [src]
        for j, part in enumerate(parts):
            txt(part, lx, ty + 64 + j * 66, 66, tk + 0.05, font="cond")
    add(Ping(PX, pyr.tier_y(0), t49t, r=300, rings=1))
    # the average society (computed) on the unit
    AX = x + 950
    lit(F.S3E_AVG, AX, y - 600, 78, tE, t50a)
    add(ctx.Land(AX, y - 450, 120, F.S3_PER_SOC[0], t50n, fmt=lambda v: F.S3E_FARMERS, align="left", rgb=ACC, spin_from=tE))
    add(ctx.Land(AX, y - 290, 112, F.S3_PER_SOC[1], t50s, fmt=lambda v: F.S3E_LITRES, align="left", rgb=FINK, spin_from=tE))
    add(CanGrid(AX + 60, y - 150, 54, [(tE, 0), (t50l, 6)], tE, cols=7, pitch=124, wave=0.6))
    add(PartCan(AX + 60 + 6 * 124, y - 150, 54, F.S3E_CANS_N - 6, t50l + 0.65))
    cans_txt, unit_txt = F.S3E_CANS.split(" · ")
    add(ctx.Land(AX, y - 5, 96, F.S3E_CANS_N, t50l + 0.75, fmt=lambda v: cans_txt, align="left", rgb=FINK, font="head",
                 spin_from=tE))
    txt(unit_txt, AX, y + 68, 66, tE, font="cond")
    txt(F.S3E_AVG_NOTE[0], AX, y + 190, 70, t50a, rgb=FINK, font="condb")
    a1, a2 = F.S3E_AVG_NOTE[1].split(" · ")
    txt(a1, AX, y + 258, 66, t50a, font="cond")
    txt(a2, AX, y + 324, 66, t50a, font="cond")
    # the camera: arrives low and close on the base, rises and pulls back as the tiers are built (the reveal)
    ctx.frame(L(49) + 0.35, x - 600, y + 400, zoom=1.28, strength=0.20)
    ctx.frame(t49t + 0.95, x - 596, y + 396, zoom=1.29, strength=0.20)
    ctx.frame(t49u + 0.10, x, y, zoom=Z, strength=0.22)
    ctx.frame(E(50) - 0.1, x + 8, y + 4, zoom=Z + 0.010, strength=0.22)

    # ======================================================================== 3F · THE COPIES; HAND-OFF (line 51)
    x, y = ctx.st(3, 5)
    tF = L(51) - 0.8
    t51w, t51c, t51p = W(51, "whole"), W(51, "country"), W(51, "copied")
    add(StampPrints([(x - 1350, y - 80, 760)], [tF], tF, sfx=False))
    paint(F.S3F_MODEL, x - 1350, y + 420, 90, tF, align="center", font="condb", rgb=FINK)
    pts, tt = [], []
    for k in range(12):
        col, row = k % 4, k // 4
        pts.append((x - 420 + col * 520 + 60 * _hash(k * 1.3), y - 470 + row * 330 + 40 * _hash(k * 2.9), 250))
        tt.append(t51w + 1.15 * (k / 11) ** 0.8)
    add(StampPrints(pts, tt, tF))
    txt(F.S3F_COPIES, x - 500, y + 430, 66, t51w, font="cond")
    paint(F.S3F_NEXT, x + 1830, y + 560, 104, tF, lit_t=t51c - 0.1, ghost=True, align="right", font="head", rgb=FINK)
    add(Arrow((x + 1250, y + 660), (x + 1820, y + 660), t51p + 0.1, dur=0.4, width=14, head=64, rgb=ACC))
    hold(L(51) + 0.30, E(51) - 0.15, x, y)
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(51) + 0.1, strength=0.30))
