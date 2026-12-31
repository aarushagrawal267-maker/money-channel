"""Chapter IV · OPERATION FLOOD (lines 52-68; row 4, y = 9,000, running LEFT; stations 4A..4F at x = 27,000 ... 0).

4A (52-53) A NATIONAL COPY: 3F's stamp (THE ANAND PATTERN) on the clay; 1964 lands on "sixty-four", THE DECISION · COPY IT
           ACROSS INDIA lights on "nationally" (nobody named: no visitor, no minister, no ceremony) while copies of the stamp
           are pressed from "copy"; a generic office (ILLUSTRATION) with its tin sign NDDB lights on "Board", a dashed arrow
           from the copies; 1965 on "sixty-five", FOUNDED AT ANAND.
4B (54-55) INDIA'S MILK in MILLION TONNES: the chart (one axis from 0 to 260, bars spaced by real years) with ONE bar, 21.2
           (1968-69, PIB) on "twenty-one"; two glasses drawn to one scale fill: 124 G (1950-51) on "milk", 107 G (1970) on
           "hundred", labelled CONSUMPTION, PER PERSON (PIB's word).
4C (56-59) OPERATION FLOOD · PHASE I: sacks of skimmed milk powder and drums of butter oil pop in on their words (THE GIFT ·
           FROM THE EEC, THROUGH THE WFP); on "sold" they fly to the four cities of a schematic map (SOLD IN THE CITIES); on
           "money" coins fly back out to the milksheds where 18 dairies (tanks) appear (18 MILKSHEDS on "eighteen"); milk
           routes flow to DELHI · MUMBAI · KOLKATA · CHENNAI (1D's stopped route, flowing now); Kurien's words on a
           RECREATION card are laid down over the gift on "Kurien's", marked on "prime" and "disabling".
4D (60-62) 1973 · GCMMF: six blank union plaques on "six", a federation depot (ILLUSTRATION) on "formed", ₹121 CRORE FIRST-YEAR
           TURNOVER (GCMMF statement, 19 Aug 2023); the union ladder steps 6 UNIONS · 1973 -> 12 UNIONS · 2006 -> 18 UNIONS ·
           2023–26 (label, year and source change together); THE WORLD BANK · LOANS FROM MAR 1974 on "World"; village
           societies in the scheme as bars 13,300 (MAR 1981) -> 34,500 (MAR 1985) -> 72,500 (MAR 1996) (Kurien's table);
           ≈ 73,000 BY 1996 on "seventy-three"; ≈ ₹1,700 CRORE on "seventeen".
4E (63-66) THE CHART AGAIN (chapter IV's revealing move): the camera arrives pushed in on the low bars with Operation Flood
           shaded: bars rise through the scheme, UNDER 1% A YEAR -> OVER 4% A YEAR (World Bank OED, 1998); LARGEST PRODUCER ·
           SINCE 1998 (PIB, 25 Nov 2024); on "two hundred" the 2025-26 bar shoots up to 253.81 and the camera pulls back:
           253.81 MILLION TONNES · 2025-26 · BAHS 2026; ×12 SINCE 1968-69 (COMPUTED) as twelve 1968-69 bars are marked on it;
           ≈ 30 DAYS for all of 1968-69's milk (COMPUTED) as its bottom twelfth lights.
4F (67-68) INDIA VS THE WORLD: the same glasses: 492 G A DAY (India, 2025-26, BAHS 2026) and 333 G (world average, DAHD),
           level lines to their labels; AVAILABILITY · NOT WHAT EACH PERSON DRINKS · = PRODUCTION ÷ POPULATION; NEXT: V ·
           AMUL TODAY and the neel arrow out LEFT; the station sinks back.
Facts from ctx.F only (FILM, STAGE-2 and STAGE-3 BLOCKS); every figure lands at once on its word. NO POLITICS: nobody named.
"""
import kit

from items import (ACC, ACC_DK, FINK, FMUTE, INK, MUTE, Arrow, Bar, ChartAxis, Chit, GlassFill, LitTxt, MilkRoute,
                   OilDrum, Paint, Pin, Ping, RecCardLate, RecCard, Ring, Rule, Sack, Shed, SignGrid, StampPrints, StepTxt,
                   Tank, TinSign, TokenFly, Veil, _hash)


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

    def land(x, y, size, s, t, rgb=FINK, align="left", font="fig", q_from=None, **k):
        """a fact that lands at once on its word (no roll; '?' for each digit from q_from)"""
        return add(ctx.Land(x, y, size, 1, t, fmt=lambda v, s_=s: s_, align=align, rgb=rgb, font=font, spin_from=q_from, **k))

    # ---------------------------------------------------------------- the national milk chart (4B and 4E share it)
    def chart(x, y, t_in, band_t=None, unit_t=None):
        X0, X1, BASE, HH = x - 1450, x + 550, y + 560, 1100.0
        lo, hi, step = F.S4B_AXIS
        ax = add(ChartAxis(X0, X1, BASE, HH, t_in, v0=lo, v1=hi, ticks=list(range(lo, hi, step)), yr0=F.S4B_YEARS[0] - 3,
                           yr1=F.S4B_YEARS[1], step=F.S4B_YEARS[2], band=(F.OF["launched"], F.OF["ended"], band_t) if band_t else None))
        for v in range(lo, hi, step):                         # (the top label waits for unit_t: 4E's push-in frame cuts it)
            txt(f"{v}", X0 - 50, ax.Y(v) + 22, 66, t_in if (unit_t is None or v < hi - 50) else unit_t, align="right", font="cond")
        for yr in range(F.S4B_YEARS[0], F.S4B_YEARS[1], 20):
            txt(f"{yr}", ax.X(yr), BASE + 100, 66, t_in, align="center", font="cond")
        txt(F.S4B_UNIT, X0 + 40, ax.Y(hi - 10) - 26, 70, t_in if unit_t is None else unit_t, rgb=FINK)
        ax.bar_h = lambda v: v / (hi - lo) * HH
        return ax

    # ======================================================================== 4A · 1964: A NATIONAL COPY; NDDB 1965 (lines 52-53)
    x, y = ctx.st(4, 0)
    tA = L(52) - 0.8
    t52y, t52c, t52n = W(52, "sixty-four"), W(52, "copy"), W(52, "nationally")
    t53b, t53a, t53y = W(53, "Board"), W(53, "Anand"), W(53, "sixty-five")
    paint(F.S4A_HEAD, x - 1830, y - 650, 118, tA, lit_t=t52c, ghost=True, align="left")
    paint(F.S4A_1964, x - 1830, y - 410, 220, t52y - 0.3, lit_t=t52y, rgb=ACC, font="fig", align="left", track=0.0)
    chit(x - 1830, y - 200, 1200, 250, tA, t52n, F.S4A_DECIDE[0], [F.S4A_DECIDE[1]], size=84, sub_size=96,
         sub_fonts=["head"], sub_rgbs=[ACC_DK], title_rgb=INK, title_lit=False)
    txt(F.S4A_DECIDE_SRC, x - 1830, y - 25, 66, t52n, font="cond")
    add(StampPrints([(x - 1300, y + 330, 440)], [tA], tA, sfx=False))
    txt(F.S4A_MODEL, x - 1300, y + 650, 76, tA, rgb=FINK, align="center")
    pts, tt = [], []
    for k in range(6):                                       # the copies, pressed from "copy" to just after "nationally"
        col, row = k % 3, k // 3
        pts.append((x - 760 + col * 290 + 40 * _hash(k * 1.7), y + 200 + row * 290 + 30 * _hash(k * 2.3), 180))
        tt.append(t52c + (t52n + 0.35 - t52c) * k / 5)
    add(StampPrints(pts, tt, tA))
    txt(F.S4A_COPIES, x - 470, y + 650, 66, t52c, align="center", font="cond")
    add(Shed(x + 960, y - 330, 1240, 560, tA, roof="tin", chimney=False, lit_t=t53b - 0.1))
    txt(F.ILLUSTRATION, x + 1580, y - 650, 66, tA, align="right", font="cond")
    add(TinSign(x + 960, y + 130, 680, 210, tA, F.S4A_NDDB, size=110, lit_t=t53b))
    add(Ping(x + 960, y + 130, t53b, r=230, rings=1))
    add(Arrow((x - 60, y + 330), (x + 560, y + 200), t53b - 0.15, dur=0.5, width=12, head=46, rgb=FINK, dash=(30, 22)))
    paint(F.S4A_1965, x + 960, y + 460, 190, t53y - 0.3, lit_t=t53y, rgb=ACC, font="fig", align="center", track=0.0)
    lit(F.S4A_NDDB_SUB, x + 960, y + 555, 84, tA, t53a, align="center")
    txt(F.S4A_NDDB_SRC, x + 960, y + 630, 66, t53y, align="center", font="cond")
    hold(L(52) + 0.40, E(53) - 0.2, x, y)

    # ======================================================================== 4B · INDIA'S MILK; GLASSES 124 G -> 107 G (lines 54-55)
    x, y = ctx.st(4, 1)
    tB = L(54) - 0.8
    t54i, t54s, t54t = W(54, "India"), W(54, "short"), W(54, "twenty-one")
    t55y, t55m, t55h = W(55, "seventy"), W(55, "milk"), W(55, "hundred")
    paint(F.S4B_HEAD, x - 1830, y - 660, 118, tB, lit_t=t54i, ghost=True, align="left")
    ax = chart(x, y, tB)
    _yr, xa, va, _src = F.CHART[0]                           # 1950-51 for context (from "short"), then 1968-69 on its word
    add(Bar(ax.X(xa), ax.base, 80, ax.bar_h(va), t54s - 0.1, dur=0.4))
    land(ax.X(xa), ax.Y(va) - 28, 80, F.CHART_LBL[0], t54s + 0.2, align="center")
    _yr, xb, vb, _src = F.CHART[1]
    add(Bar(ax.X(xb), ax.base, 80, ax.bar_h(vb), t54t - 0.4, dur=0.4, lit_t=t54t))
    land(ax.X(xb), ax.Y(vb) - 30, 110, F.S4B_1968[0], t54t, rgb=ACC, align="center")
    txt(F.S4B_1968[1], ax.X(xb) - 60, ax.Y(vb) - 150, 66, t54t, font="cond")
    # the glasses: one scale (1 glass = 500 g), CONSUMPTION in the source's word
    GW, GH, GB = 300.0, 640.0, y + 330
    gx = (x + 880, x + 1450)
    txt(F.S4B_G_HEAD, x + 700, y - 560, 84, tB, rgb=FINK)
    txt(F.S4B_G_SUB, x + 700, y - 490, 66, tB, font="cond")
    txt(F.S4B_G_SCALE, x + 700, y - 425, 66, tB, font="cond")
    tfill = (t55m - 0.25, t55h - 0.35)
    tlab = (t55m, t55h)
    for k, ((yr, g), lbl) in enumerate(zip(F.S4B_GLASS, F.S4B_G_LBL)):
        add(GlassFill(gx[k], GB, GW, GH, tB, g / F.GLASS_FULL_G, tfill[k], dur=0.5, lit=(k == 1)))
        txt(yr, gx[k], GB + 85, 76, tlab[k] - 0.15 if k == 0 else t55y, rgb=FINK, align="center")
        land(gx[k], GB + 225, 120, lbl, tlab[k], rgb=ACC if k else FINK, align="center")
    add(Arrow((gx[0] + 170, GB - GH * 0.25 - 40), (gx[1] - 170, GB - GH * 0.21 - 10), t55h + 0.2, dur=0.4, width=12, head=44, rgb=ACC))
    hold(L(54) + 0.40, E(55) - 0.2, x, y)

    # ======================================================================== 4C · THE GIFT, THE CITIES, 18 MILKSHEDS, THE PUMP (56-59)
    x, y = ctx.st(4, 2)
    tC = L(56) - 0.8
    t56o, t56f = W(56, "Operation"), W(56, "first")
    t57p, t57b, t57g, t57s = W(57, "powder"), W(57, "butter"), W(57, "gifted"), W(57, "sold")
    t58m, t58b, t58e, t58l, t58f = W(58, "money"), W(58, "built"), W(58, "eighteen"), W(58, "linked"), W(58, "four")
    t59k, t59p, t59d = W(59, "Kurien"), W(59, "prime"), W(59, "disabling")
    paint(F.S4C_HEAD, x - 1830, y - 660, 118, tC, lit_t=t56o, ghost=True, align="left")
    txt(F.S4C_PHASE, x - 1830, y - 575, 72, t56f - 0.1, rgb=FINK)
    t_gone = t59k - 0.25                                     # the gift leaves the table when Kurien's card is laid down
    sacks = [(x - 1700, y - 400, -6), (x - 1470, y - 370, 5), (x - 1240, y - 410, -3)]
    for k, (sx, sy, r_) in enumerate(sacks):                 # the gift laid out on the clay: powder sacks, butter-oil drums
        add(Sack(sx, sy, 200, 250, tC, rot=r_, pop=False, sfx=False, lit_t=t57p, t_out=t_gone))
    add(Ping(x - 1470, y - 390, t57p, r=260, rings=1))
    drums = [(x - 980, y - 390), (x - 740, y - 380)]
    for k, (dx, dy) in enumerate(drums):
        add(OilDrum(dx, dy, 105, tC, pop=False, sfx=False, t_out=t_gone))
    add(Ping(x - 860, y - 390, t57b, r=240, rings=1))
    chit(x - 1830, y - 50, 1660, 340, t57g - 0.3, t57g, F.S4C_GIFT[0], [F.S4C_GIFT[1], F.S4C_GIFT[2]], size=84, sub_size=90,
         sub_fonts=["condb", "head"], sub_rgbs=[INK, ACC_DK], title_rgb=INK, title_lit=False, t_out=t_gone)
    txt(F.S4C_GIFT_SRC, x - 1830, y + 175, 66, t57g, font="cond", t_out=t_gone)
    # the schematic map (right): four cities, 18 milksheds; the gift sold in the cities, the money back into dairies
    MX = {"DELHI": (x + 720, y - 250, "r"), "MUMBAI": (x + 240, y + 250, "b"), "KOLKATA": (x + 1560, y - 20, "b"),
          "CHENNAI": (x + 1160, y + 400, "r")}
    pins = {}
    for name in F.S4C_METROS:
        mx, my, side = MX[name]
        pins[name] = (mx, my)
        add(Pin(mx, my, name, tC, size=84, side=side, lit_t=t58f))
    sheds = {"DELHI": [(x + 360, y - 360), (x + 420, y - 110), (x + 760, y - 400), (x + 1080, y - 360), (x + 1040, y - 110)],
             "MUMBAI": [(x - 10, y + 60), (x + 560, y + 90), (x - 40, y + 440), (x + 500, y + 380), (x + 250, y - 20)],
             "KOLKATA": [(x + 1360, y - 300), (x + 1740, y - 310), (x + 1300, y - 60), (x + 1790, y - 80)],
             "CHENNAI": [(x + 860, y + 230), (x + 880, y + 520), (x + 1400, y + 250), (x + 1450, y + 530)]}
    assert sum(len(v) for v in sheds.values()) == F.S4_MILKSHEDS
    gift_xy = (x - 1400, y - 260)
    for k, name in enumerate(F.S4C_METROS):                  # on "sold": the gift flies to the four cities
        add(TokenFly(("sack", "drum")[k % 2], gift_xy, pins[name], t57s - 0.05 + 0.10 * k, dur=0.75, size=110, lift=300))
    lit(F.S4C_SOLD[0], x - 60, y - 620, 84, t57s + 0.4, t57s + 0.4, rgb=FINK)
    n = 0
    for name in F.S4C_METROS:
        mx, my = pins[name]
        for (tx, ty) in sheds[name]:
            tc = t58m + 0.04 * n
            add(TokenFly("coin", (mx, my), (tx, ty), tc, dur=0.5, size=70, lift=110, stay=0.05, sfx=(n % 4 == 0)))
            add(Tank(tx, ty, 58, tc + 0.5, lit_t=t58e))
            add(MilkRoute([(tx, ty), (mx, my)], t58l + 0.03 * n, dur=0.45, width=9, drop_r=15, speed=380, gap=130,
                          sfx=(n == 0)))
            n += 1
    lit(F.S4C_SOLD[1], x - 60, y - 545, 76, t58m + 0.3, t58b + 0.2, rgb=FINK)
    land(x + 1830, y - 620, 130, F.S4C_SHEDS, t58e, rgb=ACC, align="right", q_from=t58m)
    txt(F.S4C_SHEDS_SUB, x + 1830, y + 735, 66, t58e, font="cond", align="right")
    txt(F.S4C_MAP_NOTE, x + 1830, y + 670, 66, tC, font="cond", align="right")
    txt(F.S4C_SOLD_SRC, x - 60, y - 480, 66, t57s + 0.4, font="cond")
    # line 59: Kurien's words on a RECREATION card, laid down over the gift's place
    hq = RecCard.need_h(len(F.S4C_Q), 76)
    add(RecCardLate(x - 1000, y - 470 + hq / 2, 1660, hq, t_gone, F.S4C_Q, t59k, header=F.S4C_Q_HDR, footer=F.RECREATION,
                    size=76, hi=[(1, t59p + 0.05), (3, t59d + 0.05)], header_size=66))
    txt(F.S4C_Q_SRC, x - 1830, y - 470 + hq + 75, 66, t59k, font="cond")
    ctx.frame(L(56) + 0.40, x - 30, y, zoom=Z, strength=0.22, light=(x - 900, y - 100))
    ctx.frame(t57s - 0.2, x - 20, y + 2, zoom=Z + 0.004, strength=0.22, light=(x - 700, y - 100))
    ctx.frame(t58l + 0.2, x + 20, y + 4, zoom=Z + 0.008, strength=0.22, light=(x + 800, y))
    ctx.frame(E(59) - 0.2, x - 10, y + 6, zoom=Z + 0.012, strength=0.22, light=(x - 600, y + 100))

    # ======================================================================== 4D · 1973 GCMMF; UNIONS 6 -> 12 -> 18; WORLD BANK; SOCIETIES (60-62)
    x, y = ctx.st(4, 3)
    tD = L(60) - 0.8
    t60y, t60s, t60f = W(60, "seventy-three"), W(60, "six"), W(60, "formed")
    t60c, t60F = W(60, "Co-operative"), W(60, "Federation")
    t61w, t61l = W(61, "World"), W(61, "loans")
    t62e, t62n, t62s, t62x = W(62, "ended"), W(62, "ninety-six"), W(62, "seventy-three"), W(62, "seventeen")
    paint(F.S4D_1973, x - 1830, y - 560, 210, t60y - 0.3, lit_t=t60y, rgb=ACC, font="fig", align="left", track=0.0)
    t_l2, t_l3 = t60c + 0.35, t60F + 0.2                     # the ladder: 6 (1973) -> 12 (2006) -> 18 (2023-26)
    tl = [t60s, t_l2, t_l3]
    add(StepTxt(x - 1180, y - 620, 96, [(tk, f"{c} · {yr}") for tk, (c, yr, _s) in zip(tl, F.S4D_LADDER)], tD, font="head",
                rgb=FINK))
    add(StepTxt(x - 1180, y - 548, 66, [(tk, s) for tk, (_c, _y, s) in zip(tl, F.S4D_LADDER)], tD, font="cond", rgb=FMUTE))
    add(SignGrid(x - 1700, y - 400, 210, 92, [(t60s - 0.05, F.S4D_LADDER_N[0]), (t_l2, F.S4D_LADDER_N[1]),
                                               (t_l3, F.S4D_LADDER_N[2])], tD, cols=6, px=250, py=128, wave=0.45))
    DX_, DY_ = x - 1330, y + 280
    add(Shed(DX_, DY_, 860, 360, tD, roof="tin", chimney=False, dock=True, lit_t=t60f))
    for k in range(3):                                       # the first six unions' milk goes to ONE seller
        add(Arrow((x - 1700 + k * 500 + 60, y - 120), (DX_ - 260 + k * 260, DY_ - 200), t60f + 0.08 * k, dur=0.4, width=10,
                  head=38, rgb=FINK, dash=(26, 18)))
    paint(F.S4D_FED[0], x - 830, y + 170, 120, tD, lit_t=t60f, ghost=True, align="left", font="head")
    lit(F.S4D_FED[1], x - 830, y + 250, 76, tD, t60f)
    land(x - 830, y + 420, 130, F.S4D_121, t60f + 0.45, rgb=FINK, q_from=tD)
    txt(F.S4D_121_SUB, x - 830, y + 500, 76, t60f + 0.45, rgb=FINK)
    a_, b_ = F.S4D_121_SRC.split(" · ")
    txt(a_, x - 830, y + 568, 66, t60f + 0.45, font="cond")
    txt(b_, x - 830, y + 633, 66, t60f + 0.45, font="cond")
    txt(F.ILLUSTRATION, DX_, DY_ + 330, 66, tD, align="center", font="cond")
    # right: the World Bank's loans; village societies in the scheme (Kurien's table); the cost
    chit(x + 150, y - 580, 1680, 300, tD, t61w, F.S4D_WB[0], [F.S4D_WB[1], F.S4D_WB[2]], size=90, sub_size=78,
         sub_fonts=["condb", "condb"], sub_rgbs=[ACC_DK, INK], title_rgb=INK, title_lit=False)
    txt(F.S4D_WB_SRC, x + 150, y - 365, 66, t61w, font="cond")
    lit(F.S4D_SOC_HEAD, x + 150, y - 255, 76, tD, t62e - 0.6)
    SB, SK = y + 430, 7.0                                    # bars: base, px per thousand societies
    sx = (x + 260, x + 580, x + 900)
    st = (t61l + 0.25, t62e, t62n)
    for k, ((lbl, date), v) in enumerate(zip(F.S4D_SOC, F.S4D_SOC_N)):
        add(Bar(sx[k], SB, 170, v * SK, st[k], dur=0.4, style="lime"))
        land(sx[k], SB - v * SK - 30, 84, lbl, st[k] + 0.2, align="center")
        txt(date, sx[k], SB + 80, 66, st[k] + 0.2, align="center", font="cond")
    add(Rule((x + 150, SB), (x + 1030, SB), tD, dur=0.01, width=10, rgb=FINK))
    txt(F.S4D_SOC_SRC, x + 150, SB + 160, 66, st[0] + 0.2, font="cond")
    RX = x + 1110
    land(RX, y - 110, 140, F.S4D_73K, t62s, rgb=ACC, q_from=tD)
    b73, s73 = F.S4D_73K_SUB.split(" · ", 1)
    txt(b73, RX, y - 30, 76, t62s, rgb=FINK)
    txt(s73, RX, y + 35, 66, t62s, font="cond")
    land(RX, y + 250, 100, F.S4D_COST, t62x, rgb=FINK, q_from=tD)
    c1, c2, c3 = F.S4D_COST_SUB.split(" · ")
    txt(c1 + " · " + c2, RX, y + 320, 66, t62x, rgb=FINK, font="cond")
    k1, k2, k3, k4 = F.S4D_COST_SRC.split(" · ")
    txt(c3, RX, y + 385, 66, t62x, font="cond")
    txt(k1 + " · " + k2, RX, y + 450, 66, t62x, font="cond")
    txt(k3 + " · " + k4, RX, y + 515, 66, t62x, font="cond")
    hold(L(60) + 0.35, E(62) - 0.2, x, y)

    # ======================================================================== 4E · GROWTH; LARGEST SINCE 1998; 253.81 MT; ×12; 30 DAYS (63-66)
    x, y = ctx.st(4, 4)
    tE = L(63) - 0.8
    t63g, t63u, t63o = W(63, "growth"), W(63, "under"), W(63, "over")
    t64y, t64l = W(64, "ninety-eight"), W(64, "largest")
    t65p, t65t, t65x = W(65, "produced"), W(65, "two hundred"), W(65, "twelve")
    t66w, t66m = W(66, "whole"), W(66, "month")
    t_pull = t65p - 0.05                                     # the pull-back starts; the tall bar rises into the reveal
    t_full = t65t + 0.95
    paint(F.S4E_HEAD, x - 1830, y - 660, 118, tE, ghost=True, lit_t=tE + 0.1, align="left")
    ax = chart(x, y, tE, band_t=tE, unit_t=t_full)
    ax.edge_to = 95.0                                        # the band's edges stop above the 1995-96 bar's label
    txt(F.S4E_OF.split(" · ")[0], ax.X(1983), y - 365, 76, tE, rgb=FINK, align="center")
    txt(F.S4E_OF.split(" · ")[1], ax.X(1983), y - 300, 66, tE, align="center", font="cond")
    bar_t = {0: tE, 1: tE, 2: t63g - 0.1, 3: t63g + 0.45, 4: t63o - 0.25, 5: t64l - 0.1, 6: t64l + 0.5}
    for k, ((yr, xb, v, _s), lbl) in enumerate(zip(F.CHART, F.CHART_LBL)):
        if k == len(F.CHART) - 1:
            break
        add(Bar(ax.X(xb), ax.base, 80, ax.bar_h(v), bar_t[k], t_in=tE if k < 2 else None, dur=0.45))
        land(ax.X(xb), ax.Y(v) - 28, 80, lbl, bar_t[k] + 0.30 if k >= 2 else tE, align="center")
    # growth (World Bank OED, 1998): under 1% a year before, over 4% a year during the scheme
    (g1, y1), (g2, y2) = F.S4E_GROWTH
    a1, b1 = g1.split(" ", 2)[0] + " " + g1.split(" ", 2)[1], g1.split(" ", 2)[2]
    a2, b2 = g2.split(" ", 2)[0] + " " + g2.split(" ", 2)[1], g2.split(" ", 2)[2]
    land(ax.X(1961.5), y + 300, 100, a1, t63u, align="center")
    txt(b1 + " · " + y1, ax.X(1961.5), y + 365, 66, t63u, align="center", font="cond")
    land(ax.X(1982.5), y + 40, 110, a2, t63o, rgb=ACC, align="center")
    txt(b2 + " · " + y2, ax.X(1982.5), y + 100, 66, t63o, align="center", font="cond")
    txt(F.S4E_GROWTH_SRC, ax.X(1982.5), y + 165, 66, t63o, align="center", font="cond")
    # largest producer since 1998 (PIB)
    xl = ax.X(F.LARGEST_PRODUCER_SINCE + 0.5)
    add(Rule((xl, ax.base), (xl, y - 290), t64y - 0.2, dur=0.4, width=8, rgb=ACC, dash=(24, 16)))
    land(xl - 40, y - 230, 76, F.S4E_1998[0], t64l, align="right", font="condb")
    land(xl - 40, y - 140, 100, F.S4E_1998[1], t64y, rgb=ACC, align="right", font="head")
    txt(F.S4E_1998[2], xl - 40, y - 75, 66, t64y, align="right", font="cond")
    # 2025-26: the tall bar (the reveal); ×12 marked on it; its bottom twelfth = all of 1968-69
    _yr, xb, v, _s = F.CHART[-1]
    X25 = ax.X(xb)
    add(Bar(X25, ax.base, 80, ax.bar_h(v), t65t - 0.45, dur=0.45, lit_t=t65t))
    PX = x + 680
    land(PX, y - 440, 170, F.S4E_NOW[0], t65t, rgb=ACC, q_from=t_pull)
    txt(F.S4E_NOW[1] + " · " + F.S4E_NOW[2], PX, y - 360, 76, t65t, rgb=FINK)
    txt(F.S4E_NOW[3], PX, y - 295, 66, t65t, font="cond")
    add(Arrow((PX - 30, y - 470), (X25 + 70, ax.Y(v) + 40), t65t + 0.1, dur=0.3, width=10, head=36, rgb=ACC))
    v68 = F.S4_1968
    for k in range(1, F.S4_X):                               # twelve 1968-69 bars stacked: the ×12
        yk = ax.Y(v68 * k)
        add(Rule((X25 - 52, yk), (X25 + 52, yk), t65x + 0.04 * k, dur=0.12, width=6, rgb=ACC_DK))
    land(PX, y - 130, 150, F.S4E_X[0], t65x, rgb=ACC)
    txt(F.S4E_X[1], PX, y - 55, 66, t65x, font="cond")
    add(Bar(X25, ax.base, 80, ax.bar_h(v68), t66m - 0.1, dur=0.3, lit_t=t66m - 0.1, sfx=False))
    land(PX, y + 140, 130, F.S4E_DAYS[0], t66m, rgb=FINK, q_from=t66w)
    txt(F.S4E_DAYS[1], PX, y + 215, 70, t66m, rgb=FINK)
    txt(F.S4E_DAYS[2], PX, y + 280, 66, t66m, font="cond")
    txt(F.S4E_SRC, x - 1450, y + 725, 66, t_full, font="cond")
    # the camera: arrives pushed in on the low bars, pulls back as the tall bar rises (the reveal)
    ctx.frame(L(63) + 0.40, x - 450, y + 152, zoom=1.30, strength=0.20)
    ctx.frame(t_pull, x - 456, y + 150, zoom=1.31, strength=0.20)
    ctx.frame(t_full, x, y, zoom=Z, strength=0.22)
    ctx.frame(E(66) - 0.2, x - 8, y + 4, zoom=Z + 0.010, strength=0.22)

    # ======================================================================== 4F · INDIA VS THE WORLD: AVAILABILITY; HAND-OFF (67-68)
    x, y = ctx.st(4, 5)
    tF = L(67) - 0.8
    t67a, t67f, t67w, t67t = W(67, "available"), W(67, "four"), W(67, "world"), W(67, "three")
    t68b = W(68, "become")
    paint("INDIA VS THE WORLD", x - 1830, y - 660, 118, tF, lit_t=t67w, ghost=True, align="left")
    GW, GH, GB = 300.0, 640.0, y + 300
    gx = (x - 1500, x - 900)
    tfill = (t67f - 0.4, t67t - 0.4)
    tlab = (t67f, t67t)
    LX = x - 560
    rows_y = (GB - GH * F.S4_G[0] / F.GLASS_FULL_G, GB - GH * F.S4_G[1] / F.GLASS_FULL_G)
    for k, ((fig, who, src), g) in enumerate(zip(F.S4F_G, F.S4_G)):
        add(GlassFill(gx[k], GB, GW, GH, tF, g / F.GLASS_FULL_G, tfill[k], dur=0.5, lit=(k == 0)))
        ly = rows_y[k]
        add(Rule((gx[k] + 150, ly), (LX - 40, ly), tlab[k], dur=0.35, width=6, rgb=ACC if k == 0 else FINK, dash=(22, 16)))
        land(LX, ly + 40, 120, fig, tlab[k], rgb=ACC if k == 0 else FINK)
        txt(who + " · " + src, LX, ly + 115, 66, tlab[k], font="cond")
    txt(F.S4F_SCALE, (gx[0] + gx[1]) / 2, GB + 90, 66, tF, align="center", font="cond")
    chit(LX, y + 250, 1500, 330, tF, t67a, F.S4F_AV[0], [F.S4F_AV[1], F.S4F_AV[2]], size=96, sub_size=84,
         sub_fonts=["head", "condb"], sub_rgbs=[ACC_DK, INK], title_rgb=ACC_DK, title_lit=False)
    paint(F.S4F_NEXT, x - 1830, y + 560, 104, t68b - 0.5, lit_t=t68b - 0.2, align="left", font="head", rgb=FINK)
    add(Arrow((x - 1250, y + 660), (x - 1820, y + 660), t68b + 0.3, dur=0.4, width=14, head=64, rgb=ACC))
    hold(L(67) + 0.35, E(68) - 0.15, x, y)
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(68) + 0.1, strength=0.30))
