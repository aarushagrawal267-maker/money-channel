"""Chapter I · THE MIDDLEMAN PROBLEM (lines 1-23; row 1, running RIGHT; stations 1A..1F at x = 0 ... 27,000, y = 0).

1A (1-5)   THE HOOK at true scale (frame 0): the question HOW DID 250 LITRES A DAY / BECOME 3.1 CRORE?; ONE CAN (the whole
           day of June 1948, about 250 litres: 1 CAN = 250 LITRES); the camera pulls back through x10 steps (10, 100, 1,000
           cans, 10,000 = one Olympic pool) to 12.4 pools (FY2025-26, GCMMF, 5 Apr 2026): x1,24,000; the 1948 day ringed.
1B (6-9)   NOT ONE HERO · MANY HANDS: lime hand prints pressed one by one; a can, a fat-test bottle, a spanner, an aid crate
           and a buffalo light on their words (no labels: the voice names them); three SEALED CANS (the open questions A B C,
           tags; stages 2-4 cut the wire of a NEW sealed can at the answer).
1C (10-13) BOMBAY'S MILK · 1945: a schematic map painted on the clay: ANAND (Kaira) to BOMBAY, 427 km, milk drops flowing;
           village cans -> a contractor -> a middleman -> POLSON (private dairy, since 1929); PRICE TO THE FARMER: NOT FIXED;
           the Amul Dairy history line on a RECREATION card.
1D (14-16) SAMARKHA, FRI 4 JAN 1946: the meeting pin; THE DEMAND chit; the milk route to Polson stops (a bamboo pole drops
           across it); 15 day chits flip; 15 DAYS; the strike line on a RECREATION card.
1E (17-19) the demand chit is stamped ACCEPTED; THE KAIRA UNION, registered SAT 14 DEC 1946 (a second stamp); the founding
           chairman's name chit (role only).
1F (20-23) JUNE 1948: ONE CAN (the unit, from two village societies) -> END OF 1948: 20 CANS (5,000 L a day), 432 FARMERS, x20
           in about six months; a can overflows (milk spills): NEXT: II · TOO MUCH MILK; the neel arrow out RIGHT.
Facts from ctx.F only; every figure lands at once on its word (a lit chit, a lit Paint label or ctx.Land).
"""
import kit

from items import (ACC, ACC_DK, FINK, FMUTE, GHOST, INK, MUTE, AidCrate, Arrow, Barrier, BuffaloTop, CanGrid, CanZoom, Chit,
                   DayChits, HandPrints, LitTxt, MilkRoute, Paint, Pin, Ping, RecCard, Ring, RubberStamp, Rule, SealedCan,
                   Spanner, Spill, TestBottle, TinSign, Veil, _hash, draw_can)
from engine import Item, ramp


class _Can(Item):
    """one generic can (lit_t brightens it; rise on t_in)"""
    z = 30

    def __init__(self, x, y, r, t_in, lit_t=None, lid=True, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.r, self.lit_t, self.lid = x, y, r, lit_t, lid

    def bounds(self, res):
        import skia
        return skia.Rect.MakeXYWH(self.x - self.r * 2, self.y - self.r * 2, self.r * 4, self.r * 4)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        draw_can(c, self.x, self.y, self.r, a, lid=self.lid, lit=0.55 + 0.45 * lit)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105                                               # the station zoom (a 3660 x 1580 box in the safe area)

    def hold(t_a, t_b, x, y, z=Z, dz=0.012, light=None, strength=0.22, radius=None):
        """two keys (a slow drift in) that hold a station from t_a to t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x + 8, y + 4, zoom=z + dz, strength=strength, light=light, radius=radius)

    def chit(x, y, w, h, t_in, lit_t, title, subs=(), **k):
        return add(Chit(x, y, w, h, t_in, lit_t, title, subs, **k))

    def paint(text, x, y, size, t_in, lit_t=None, **k):
        return add(Paint(text, x, y, size, t_in, lit_t=lit_t, **k))

    def txt(text, x, y, size, t_in, rgb=FMUTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    # ======================================================================== 1A · THE HOOK (lines 1-5), frame 0
    x, y = ctx.st(1, 0)
    T0 = -1.0
    paint(F.HOOK_Q[0][:7], x - 1830, y - 620, 150, T0, align="left", track=0.02)                 # HOW DID
    paint(F.HOOK_Q[0][8:], x - 1830, y - 460, 150, T0, align="left", track=0.02)                 # 250 LITRES A DAY
    paint(F.HOOK_Q[1], x - 1830, y - 300, 150, T0, align="left", track=0.02, rgb=ACC)             # BECOME 3.1 CRORE?
    # the 1948 day (on screen at frame 0: the hook)
    txt(F.A_1948["head"], x - 1830, y - 130, 84, T0, rgb=FINK)
    add(ctx.Land(x - 1830, y + 30, 160, 250, T0, fmt=lambda v: F.A_1948["fig"], align="left", rgb=FINK, sfx=False))
    txt(F.A_1948["note1"], x - 1830, y + 110, 70, T0, rgb=FMUTE, font="cond")
    txt(F.A_1948["note2"], x - 1830, y + 180, 68, T0, rgb=FMUTE, font="cond")
    # the 2025-26 day (laid out pale; lands on "three")
    t2m, t2n = W(2, "March"), W(2, "three")
    add(LitTxt(F.A_NOW["head"], x - 1830, y + 330, 84, T0, t2m, font="condb", align="left"))
    add(ctx.Land(x - 1830, y + 490, 160, 3.1, t2n, fmt=lambda v: F.A_NOW["fig"], align="left", rgb=ACC, spin_from=T0))
    txt(F.A_NOW["note1"], x - 1830, y + 570, 70, t2n, rgb=FMUTE, font="cond")
    txt(F.A_NOW["note2"], x - 1830, y + 640, 66, t2n, rgb=FMUTE, font="cond")
    # the pull-back: one can -> x10 -> x100 -> x1,000 -> one pool -> 12.4 pools (true scale)
    WX0, WY0, WW, WH = x - 150, y - 800, 1980, 1560
    t_go, t_end = L(2) + 0.45, t2n + 0.25
    sv = [1300.0, 616.0, 300.0, 76.0, 23.5]
    keys = [(T0, 1950.0), (E(1), 1880.0), (t_go, 1880.0)]
    n_st = len(sv)
    span = (t_end - t_go) / n_st
    for k in range(1, n_st):
        keys += [(t_go + span * (k - 0.25), sv[k] * 1.02), (t_go + span * k, sv[k])]
    zoom = add(CanZoom(WX0, WY0, WW, WH, keys + [(t_end, 0.0)], T0, glow_t=W(4, "twelve"), margin=0.84, dy_end=60.0))
    zoom.keys[-1] = (t_end, zoom.s_end)
    add(Chit(x + 300, y + 560, 1160, 230, T0, None, F.UNIT_CAN, [F.UNIT_CAN_SUB], size=96, sub_size=78,
             sub_fonts=["condb"], sub_rgbs=[ACC_DK], subs_early=True, t_out=t_go + 0.6))
    t3, t4, t5 = W(3, "lakh"), W(4, "twelve"), W(5, "strike")
    gr = zoom.grid_rect(t_end + 1)
    paint(F.A_TIMES, x + 1830, y - 560, 190, t3 - 0.3, lit_t=t3 - 0.05, rgb=ACC, font="fig", align="right", track=0.0)
    txt(F.A_TIMES_SUB, x + 1830, y - 470, 70, t3, rgb=FINK, align="right")
    paint(F.A_POOLS, x + 1830, gr.bottom() + 130, 110, t4 - 0.3, lit_t=t4 - 0.05, rgb=FINK, font="head", align="right")
    txt(F.UNIT_POOL + " · " + F.UNIT_POOL_SUB, x + 1830, gr.bottom() + 210, 66, t_end - 0.3, rgb=FMUTE, font="cond", align="right")
    txt(F.TRUE_SCALE_NOTE, x + 1830, y - 700, 68, t_go + 0.4, rgb=FMUTE, font="cond", align="right", t_out=t3 - 0.2)
    # line 5: the 1948 day ringed (a ten-thousandth of one pool), the question underlined
    sx, sy = zoom.speck_xy(t_end + 1)
    add(Ring(sx, sy, 55, t5 - 0.25, width=10, rgb=ACC))
    add(Arrow((sx + 150, sy - 150), (sx + 40, sy - 40), t5 - 0.1, dur=0.35, width=12, head=50, rgb=ACC))
    txt(F.A_SPECK, sx + 90, sy - 250, 80, t5 - 0.1, rgb=FINK, align="left")
    txt("1/10,000 OF ONE POOL", sx + 90, sy - 175, 66, t5 - 0.1, rgb=FMUTE, align="left")
    add(Rule((x - 1830, y - 270), (x - 1830 + 1500, y - 270), t5 + 0.1, dur=0.5, width=14, rgb=ACC))
    ctx.frame(0.0, x, y, zoom=Z - 0.012, strength=0.22)
    ctx.frame(t_go, x + 6, y + 2, zoom=Z - 0.008, strength=0.22)
    ctx.frame(t_end + 0.4, x + 20, y + 6, zoom=Z - 0.004, strength=0.22, light=(x + 700, y))
    ctx.frame(E(4) - 0.1, x + 26, y + 8, zoom=Z, strength=0.22, light=(x + 800, y + 50))
    ctx.frame(E(5) - 0.2, x + 32, y + 10, zoom=Z + 0.004, strength=0.22, light=(x + 200, y - 100))

    # ======================================================================== 1B · MANY HANDS; THREE SEALED CANS (lines 6-9)
    x, y = ctx.st(1, 1)
    tB = L(6) - 0.8
    t6h = W(6, "hero")
    paint(F.B_HANDS, x - 1830, y - 650, 112, tB, lit_t=t6h, ghost=True, align="left")
    t6k = W(6, "took")
    pts, times = [], []
    n_pr = 26
    for k in range(n_pr):
        px = x - 1700 + (k % 9) * 190 + 60 * _hash(k * 2.3)
        py = y - 470 + (k // 9) * 170 + 50 * _hash(k * 5.1)
        pts.append((px, py, 92 + 30 * _hash(k * 1.7), -25 + 50 * _hash(k * 3.3)))
        times.append(t6k + 2.4 * (k / n_pr) ** 0.9)
    add(HandPrints(pts, times, tB))
    obj_y = y + 210
    tw = [W(6, w_) for w_ in ("farmers", "testers", "engineers", "donors", "buffaloes")]
    add(_Can(x - 1640, obj_y, 120, tB, lit_t=tw[0]))
    add(TestBottle(x - 1240, obj_y, 360, tB, rot=-14, lit_t=tw[1]))
    add(Spanner(x - 860, obj_y + 10, 330, tB, rot=24, lit_t=tw[2]))
    add(AidCrate(x - 510, obj_y, 250, 190, tB, lit_t=tw[3], rot=-5))
    BX_, BY_ = x - 330, obj_y + 230                        # the buffalo (BuffaloTop: horns, ears and tail read at 1080p)
    add(BuffaloTop(BX_, BY_, 560, tB, rot=-6, lit_t=tw[4]))
    for k, tk in enumerate(tw):
        add(Ping((x - 1640, x - 1240, x - 860, x - 510, BX_)[k], obj_y if k < 4 else BY_, tk, r=110 if k < 4 else 190,
                 rings=1, sfx=False))
    # the three open questions: sealed cans, tags A B C, a question chit beside each
    tq = [W(7, "sink"), W(8, "brand"), W(9, "everywhere")]
    for k, key in enumerate(("A", "B", "C")):
        letter, title, *subs = F.LOOPS[key]
        cy = (y - 570, y - 30, y + 560)[k]                 # stage 4: B and C apart, so the dated brand note has room
        sc = add(SealedCan(x + 300, cy, 150, tB, letter, lit_t=tq[k]))
        ctx.loops.append(sc)
        chit(x + 620, cy, 1210, 330 if len(subs) == 2 else 400, tq[k] - 0.35, tq[k], title, subs, size=96, sub_size=76,
             sub_fonts=["condb"] * (len(subs) - 1) + ["cond"], sub_rgbs=[INK] * (len(subs) - 1) + [ACC_DK], title_rgb=ACC_DK)
    txt(F.B_BRAND[0], x + 640, y + 262, 66, W(8, "brand"), rgb=FINK, font="condb")
    txt(F.B_BRAND[1], x + 640, y + 327, 66, W(8, "brand"), rgb=FMUTE, font="cond")
    hold(L(6) + 0.35, E(9) - 0.2, x, y)

    # ======================================================================== 1C · BOMBAY'S MILK, 1945 (lines 10-13)
    x, y = ctx.st(1, 2)
    tC = L(10) - 0.8
    t10b, t11k, t11a, t11n = W(10, "Bombay"), W(11, "Kaira"), W(11, "Anand"), W(11, "four")
    paint(F.C_HEAD, x - 1830, y - 650, 118, tC, lit_t=t10b, ghost=True, align="left")
    txt(F.C_SCHEME[0] + " · " + F.SRC_HIST, x - 1830, y - 565, 66, t10b, rgb=FMUTE, font="cond")
    # the map: Anand (Kaira district) to Bombay, not to scale
    AX, AY = x - 600, y - 360
    BX, BY = x - 1640, y + 560
    add(Pin(AX, AY, F.C_ANAND, tC, size=110, side="r", sub=F.C_KAIRA, lit_t=t11a, sub_size=66))
    add(Pin(BX, BY, F.C_BOMBAY, tC, size=100, side="r", lit_t=t10b))
    route = [(AX, AY), (x - 760, y - 60), (x - 1020, y + 200), (x - 1350, y + 400), (BX, BY)]
    add(MilkRoute(route, t11a - 0.1, dur=1.2, width=16))
    add(ctx.Land(x - 860, y + 380, 130, 427, t11n, fmt=lambda v: F.C_KM, align="left", rgb=ACC, spin_from=tC))
    txt(F.NOT_TO_SCALE, x - 860, y + 455, 66, t11n, rgb=FMUTE, font="cond")
    # the chain at Anand: village cans -> a contractor -> a middleman -> Polson (the private dairy)
    t12p, t12c, t12m = W(12, "Polson"), W(12, "contractors"), W(12, "middlemen")
    for k in range(5):                                                      # the villages' cans
        add(_Can(x - 1770 + k * 95, y - 440, 40, tC))
    txt("VILLAGES", x - 1830, y - 350, 66, tC, rgb=FMUTE, font="cond")
    chit(x - 1830, y - 200, 640, 140, tC, t12c, "CONTRACTOR", (), size=72, title_rgb=INK, title_lit=False)
    chit(x - 1830, y + 20, 640, 140, tC, t12m, "MIDDLEMAN", (), size=72, title_rgb=INK, title_lit=False)
    add(Arrow((x - 1560, y - 395), (x - 1560, y - 285), t12c, dur=0.3, width=10, head=36, rgb=FINK))
    add(Arrow((x - 1560, y - 125), (x - 1560, y - 65), t12m, dur=0.3, width=10, head=36, rgb=FINK))
    add(Arrow((x - 1180, y + 0), (AX - 70, AY + 60), t12p - 0.1, dur=0.35, width=10, head=36, rgb=FINK))
    chit(x + 480, y - 560, 1350, 250, tC, t12p, F.C_POLSON[0], [F.C_POLSON[1]], size=100, sub_size=72,
         sub_fonts=["condb"], sub_rgbs=[MUTE], title_rgb=ACC_DK)
    # line 13: the price nobody fixed; Amul Dairy's own line on a RECREATION card
    t13 = W(13, "fixed")
    chit(x + 480, y - 200, 1350, 240, tC, t13, F.C_PRICE[0], [F.C_PRICE[1]], size=84, sub_size=110,
         sub_fonts=["head"], sub_rgbs=[ACC_DK], title_rgb=INK)
    q13 = ["“No one had taken the trouble", "to fix the price of milk to be", "paid to the producers.”"]
    h13 = RecCard.need_h(len(q13), 76)
    add(RecCard(x + 1155, y + 90 + h13 / 2, 1350, h13, t13 - 0.2, q13,
                header=F.C_QUOTE_SRC, footer=F.RECREATION, size=76, hi=[(1, t13 + 0.05)], header_size=66))
    hold(L(10) + 0.35, E(13) - 0.2, x, y)

    # ======================================================================== 1D · SAMARKHA AND THE STRIKE (lines 14-16)
    x, y = ctx.st(1, 3)
    tD = L(14) - 0.8
    t14f, t14s = W(14, "fourth"), W(14, "Samarkha")
    add(Pin(x - 1700, y - 600, F.D_MEET[0], tD, size=110, side="r", sub=F.D_MEET[1], sub_size=84, lit_t=t14s))
    # the meeting: hand prints pressed in a ring around a lime circle (lines 14-15), gone when the days are counted
    import math as _m
    mx, my, mr = x - 650, y + 330, 300
    pts14, tt14 = [], []
    for k in range(16):
        a_ = 2 * _m.pi * k / 16
        pts14.append((mx + _m.cos(a_) * mr, my + _m.sin(a_) * mr * 0.78, 96, _m.degrees(a_) + 90))
        tt14.append(t14s + 0.15 + 1.4 * k / 16)
    t16f = W(16, "fifteen")
    add(HandPrints(pts14, tt14, tD, t_out=t16f - 0.8))
    add(Ring(mx, my, 150, t14s, width=10, rgb=FINK, ry=120, t_out=t16f - 0.8))
    t15d, t15s = W(15, "demanded"), W(15, "strike")
    chit(x - 1830, y - 170, 1250, 260, t15d - 0.3, t15d, F.D_DEMAND[0], [F.D_DEMAND[1]], size=88, sub_size=96,
         sub_fonts=["head"], sub_rgbs=[ACC_DK], title_rgb=INK)
    # the milk route from the villages to Polson: it stops when the strike starts
    for k in range(6):
        add(_Can(x - 260 + (k % 3) * 115, y - 600 + (k // 3) * 115, 48, tD))
    txt("VILLAGES", x - 300, y - 400, 66, tD, rgb=FMUTE, font="cond")
    rt = [(x + 110, y - 540), (x + 1300, y - 540)]
    add(MilkRoute(rt, tD, dur=0.6, width=16, stop_t=t15s))
    add(_Can(x + 1480, y - 540, 95, tD, lid=True))
    txt(F.C_POLSON[0], x + 1480, y - 380, 72, tD, rgb=FINK, font="condb", align="center")
    add(Barrier((x + 680, y - 740), (x + 740, y - 340), t15s - 0.05))
    paint(F.D_STRIKE, x + 260, y - 190, 120, tD, lit_t=t15s, rgb=ACC, align="left")
    # line 16: fifteen days, not a drop sold
    t16d, t16m = W(16, "drop"), W(16, "merchants")
    add(DayChits(x - 1830, y + 260, 15, 140, 180, 20, t16f - 0.3, t16f + 0.25, wave=1.0))        # the count only on its word
    add(ctx.Land(x - 1830, y + 600, 170, 15, t16f + 0.9, fmt=lambda v: F.D_DAYS, align="left", rgb=ACC, spin_from=t15s))
    q16 = ["“The farmers called a ‘milk", "strike’. It lasted 15 days.", "Not a drop of milk was sold", "to the milk merchants.”"]
    h16 = RecCard.need_h(len(q16), 76)
    add(RecCard(x + 1270, y + 745 - h16 / 2, 1120, h16, t16d - 0.35, q16,
                header=F.SRC_HIST, footer=F.RECREATION, size=76, hi=[(2, t16d + 0.05), (3, t16m - 0.2)], header_size=66))
    hold(L(14) + 0.35, E(16) - 0.2, x, y)

    # ======================================================================== 1E · ACCEPTED; REGISTERED; THE CHAIRMAN (lines 17-19)
    x, y = ctx.st(1, 4)
    tE = L(17) - 0.8
    t17 = W(17, "accepted")
    chit(x - 1830, y - 420, 1950, 330, tE, None, "THEIR DEMAND", ["A CO-OPERATIVE OF THEIR OWN"], size=86, sub_size=84,
         sub_fonts=["head"], sub_rgbs=[INK], title_rgb=MUTE, subs_early=True)
    add(RubberStamp("ACCEPTED", x - 80, y - 400, 100, t17 - 0.05, rot=-7, rgb=ACC_DK))
    txt("BY THE MILK COMMISSIONER · " + F.SRC_HIST, x - 1830, y - 180, 66, t17, rgb=FMUTE, font="cond")
    t18r = W(18, "registered")
    paint(F.E_UNION, x + 330, y - 520, 150, tE, lit_t=t18r - 0.1, ghost=True, align="left", rgb=FINK)
    chit(x + 330, y - 160, 1500, 330, t18r - 0.3, t18r, F.E_REG[0], [F.E_REG[1], F.E_UNDER], size=90, sub_size=92,
         sub_fonts=["head", "cond"], sub_rgbs=[ACC_DK, MUTE], title_rgb=INK)
    add(RubberStamp("REGISTERED", x + 1500, y - 250, 76, t18r + 0.35, rot=6, rgb=ACC_DK))
    t19 = W(19, "Tribhuvandas")
    chit(x - 1830, y + 330, 1750, 300, t19 - 0.3, t19, F.E_CHAIR[0], [F.E_CHAIR[1]], size=110, sub_size=84,
         sub_fonts=["condb"], sub_rgbs=[ACC_DK], title_rgb=INK, title_early=False)
    txt("ROLE AND DATES ONLY · " + F.SRC_HIST, x - 1830, y + 560, 66, t19, rgb=FMUTE, font="cond")
    for k, (dx, dy) in enumerate(((650, 430), (930, 470), (1210, 420))):        # the union's first cans, waiting
        add(_Can(x + dx, y + dy, 110, tE))
    hold(L(17) + 0.35, E(19) - 0.2, x, y)

    # ======================================================================== 1F · JUNE 1948 -> END OF 1948 (lines 20-23)
    x, y = ctx.st(1, 5)
    tF = L(20) - 0.8
    t20j, t20v = W(20, "June"), W(20, "village")
    paint(F.F_JUNE[0], x - 1830, y - 640, 120, tF, lit_t=t20j, ghost=True, align="left")
    txt(F.F_JUNE[1], x - 1830, y - 555, 76, t20v, rgb=FINK)
    txt(F.F_JUNE[2], x - 1830, y - 480, 70, t20v, rgb=FMUTE)
    add(_Can(x - 1290, y - 150, 115, tF))                                    # the June 1948 day: ONE can (the unit)
    add(Ring(x - 1290, y - 150, 160, t20v, width=10, rgb=ACC))
    for k, sx_ in enumerate((x - 1560, x - 960)):
        add(TinSign(sx_, y + 300, 520, 180, tF, "SOCIETY", size=72, lit_t=t20v))
        add(Rule((sx_, y + 205), (x - 1290 + (k * 2 - 1) * 60, y - 30), t20v + 0.1 * k, dur=0.4, width=8, rgb=FINK, dash=(30, 20)))
    txt(F.UNIT_CAN + " · " + F.UNIT_CAN_SUB, x - 1830, y + 690, 66, tF, rgb=FMUTE, font="cond")
    t21e, t21f, t21v = W(21, "end"), W(21, "four"), W(21, "five")
    paint(F.F_DEC[0], x - 450, y - 640, 120, tF, lit_t=t21e, ghost=True, align="left")
    add(CanGrid(x - 380, y - 380, 80, [(tF, 0), (t21v - 0.05, 20)], tF, cols=5, pitch=190, wave=0.9))
    add(ctx.Land(x + 520, y - 300, 140, 5000, t21v, fmt=lambda v: F.F_DEC[1], align="left", rgb=FINK, spin_from=tF))
    add(ctx.Land(x + 520, y - 140, 120, 432, t21f, fmt=lambda v: F.F_DEC[2], align="left", rgb=FINK, spin_from=tF))
    txt(F.F_CANS + " · " + F.SRC_HIST, x + 520, y - 60, 66, t21v + 0.6, rgb=FMUTE, font="cond")
    t22 = W(22, "Twenty")
    add(ctx.Land(x + 1830, y + 230, 240, 20, t22, fmt=lambda v: F.F_TIMES, align="right", rgb=ACC, spin_from=tF))
    txt(F.F_TIMES_SUB, x + 1830, y + 320, 72, t22, rgb=FINK, align="right")
    # line 23: one more can, and the milk spills over
    t23 = W(23, "problem")
    add(_Can(x - 290, y + 470, 100, L(23) - 0.1))
    add(Spill(x - 290, y + 470, 280, L(23) + 0.3, dur=1.6, dx=1.2, dy=0.15))
    paint(F.F_NEXT, x + 1830, y + 560, 104, tF, lit_t=t23 - 0.2, align="right", font="head", rgb=FINK)
    add(Arrow((x + 1250, y + 650), (x + 1820, y + 650), t23 + 0.15, dur=0.4, width=14, head=64, rgb=ACC))
    hold(L(20) + 0.35, E(23) - 0.15, x, y)
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(23) + 0.1, strength=0.30))
