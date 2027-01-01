"""Chapter IV · MAKING THE INGREDIENTS (lines 48-60; row 4, pan row 4, running LEFT; stations 4A..4F at x = 27,000 ... 0,
y = 9,000). Answers OPEN QUESTION C (1C's plate C: SODA ASH IN CALIFORNIA?), part 1 (4F); part 2 in V (5F).

4A (48-50) 1987 – 1997 · A WIDER RANGE: a year rail painted along the bottom of the pan, by the bund (ticks a year, 1987 ... 1997):
           a plain white carton (tag CAKE) drops at 1987 on "cake" (DETERGENT CAKE; 1987 on "eighty-seven"), another (SOAP) at
           1990 on "soap" (BATHING SOAP; 1990 on "ninety"), SOURCE: NIRMA'S TIMELINE on "timeline"; line 49: a rose stamp LISTED ·
           BSE · 4 APR 1994 on "listed" (a DATE only; 1994 on "ninety-four"); line 50: TWO SEPARATE PANELS set down, never one
           axis: 15–20 PACKETS EACH DAY · 1969 · AS TOLD BY BUSINESS TODAY (II's figure, with its 20 small pouches) and OVER 7
           LAKH TONNES EACH YEAR · DETERGENT SOLD · 1997 · OUTLOOK, 18 OCT 1997 (a heap of powder grows on "tonnes"); a dashed rose
           line runs from 1997 on the rail up to the second panel; TWO PANELS · TWO UNITS · NOT ONE SCALE.
4B (51-52) THE PLAN · IN HIS WORDS: Karsanbhai Patel's ONLY quote, on a RECREATION card lying face down (his name and TO OUTLOOK
           on its back, no likeness) that flips over on "had": “I had backward integration in mind from day one.” (KARSANBHAI
           PATEL, TO OUTLOOK · 18 OCT 1997 / RECREATION · REAL WORDS · OUTLOOK, 18 OCT 1997), marked on "backward"; line 52: a
           plain pouch (POWDER); two pale heaps (its inputs) grow and rose arrows draw BACKWARD from the pouch to them on
           "Backward"; BACKWARD INTEGRATION painted, = OWNING THE INPUTS stencilled in rose on "making" (rule 5: not "making your
           own raw materials").
4C (53-54) TWO INPUTS · ONE POWDER: a plain steel drum (tag LAB, on "L-A-B") and a white heap (tag SODA ASH, on "soda"), rose arrows
           into a plain pouch (POWDER): BOTH GO INTO ITS SOAPS + DETERGENTS · NIRMA LTD · ANNUAL REPORT, 28 MAY 2026; line 54: a
           Gujarat inset (coastline only, Natural Earth; places approximate): ALINDRA lights on "Alindra" with a plant pictogram
           (LAB PLANT · 1997, BUILT IN 18 MONTHS on "eighteen": NIRMA'S TIMELINE); three generic pictogram figures ink on
           "engineers" (PLANT BUILDERS · GENERIC FIGURES: many hands, no likeness).
4D (55-57) SALT PANS · SODA ASH. CHAPTER IV's REVEALING MOVE: the camera arrives pushed in on THIS world's own pans: six beds
           marked out on the salt flood with brine and crystallise white, a rose line runs round them (KALATALAV · SODA ASH +
           SALT WORKS · 1997 · NIRMA'S TIMELINE · THESE PANS: A GENERIC DRAWING); on line 56 it pulls back to the station: a salt
           heap (a dashed line from the pans) and a grey limestone heap, rose arrows into a white soda ash heap: SALT + LIMESTONE →
           SODA ASH (Jaldi) · THE GUJARAT ROUTE · GENERIC DIAGRAM (kept apart from V's natural soda ash: other pictures, other
           labels); line 57: a tin plate set down with a plant pictogram: PORBANDAR · 2005 ("five") · SAURASHTRA CHEMICALS ·
           BOUGHT · MORE SODA ASH · NIRMA'S TIMELINE · SEBI OPEN OFFER, JUL 2005.
4E (58-59) FIRST ITSELF · THEN OTHERS: Nirma's words on a RECREATION card (“In the beginning industrial products catered to captive
           consumption, however later on started serving other sectoral players including its competitors.”), marked on
           "supplied" and "competitors"; below, a soda ash heap → a plain pouch (CAPTIVE USE, on "supplied") and → two generic plant
           pictograms (OTHER MAKERS, on "others"; the second rimmed rose on "competitors"); line 59: a capacity plate set down into
           its dashed spot: 4,000 TONNES ("four") · EACH DAY · SODA ASH · KALATALAV + PORBANDAR · THE COMPANY SAYS · UNDATED PAGE ·
           NIRMA.CO.IN · READ 31 DEC 2026 (LAB 75,000 t/yr, 1997, is SECOND: left out).
4F (60)    ITS OWN INPUTS · 1997 – 2005: the Gujarat inset again, its three plants lit one after another (ALINDRA · LAB · 1997,
           KALATALAV · SODA ASH · 1997, PORBANDAR · SODA ASH · 2005), a dashed rose route leaving the coast westward on "abroad"
           (ABROAD?); plate C: SODA ASH IN CALIFORNIA? · HALF AN ANSWER: ITS OWN INPUTS · THE REST: CHAPTER V; NEXT: V · TWO
           COUNTRIES AND CEMENT and the rose arrow out LEFT; the station sinks back (Veil 0.30) at E(60) + 0.1.
Facts from ctx.F only (the FILM, STAGE-2 and STAGE-3 BLOCKS); every figure lands at once on its word ("?" before, or hidden).
Pictures move (cartons drop, a stamp lands, a heap grows, a card flips, arrows draw back, beds flood and crystallise, plants light).
"""
import kit

from items import (ACC, INK, MUTE, SALT_HI, Arrow, CaseCard, CoastMap, DropPlate, Drum, Figures, Flash, Inlay, LitTxt, Pack,
                   PanBeds, PlantSplit, PouchOutline, RecCard, Ring, Rule, StampMark, Stencil, TinPlate, TintHeap, Veil,
                   wrap_words)

Q_RGB = (150, 142, 134)
SPOT = (196, 190, 180)
LIME = (184, 180, 170)                                       # limestone grey
POWDER_K = (226, 206, 172)                                   # a kraft-tinted heap (the powder as sold)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105
    res = doc.res()

    def hold(t_a, t_b, x, y, z=Z, dz=0.006, light=None, strength=0.18, radius=None):
        """two keys (a slow drift in; even rows drift LEFT) that hold a station from t_a to t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x - 6, y + 3, zoom=z + dz, strength=strength, light=light, radius=radius)

    def txt(text, x, y, size, t_in, rgb=MUTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    def paint_(text, x, y, size, t_in, lit_t=None, align="left", **k):
        return add(Inlay(text, x, y, size, t_in, lit_t=lit_t, align=align, **k))

    def land(x, y, size, text, t, q_from=None, rgb=INK, align="left", font="fig", **k):
        """a fact that lands at once on its word ("?" for each digit from q_from)"""
        return add(ctx.Land(x, y, size, 1.0, t, fmt=lambda v, s=text: s, align=align, rgb=rgb, font=font,
                            spin_from=q_from, spin_rgb=k.pop("spin_rgb", Q_RGB), **k))

    def tw(s, size, font="condb"):
        return kit.text_width(res, s, size, font, 0.03)

    def spot(cx_, cy_, w, h, t_in, t_out=None):
        """a dashed spot where a plate will be set down (no station arrives half-empty)"""
        x0_, x1_, y0_, y1_ = cx_ - w / 2, cx_ + w / 2, cy_ - h / 2, cy_ + h / 2
        for a_, b_ in (((x0_, y0_), (x1_, y0_)), ((x1_, y0_), (x1_, y1_)), ((x1_, y1_), (x0_, y1_)), ((x0_, y1_), (x0_, y0_))):
            add(Rule(a_, b_, t_in, dur=0.01, width=10, rgb=SPOT, dash=(50, 36), z=30, t_out=t_out))

    # ======================================================================== 4A · A WIDER RANGE · THE LISTING · TWO SCALES (48-50)
    x, y = ctx.st(4, 0)
    tA = L(48) - 0.8
    paint_(F.S4A_HEAD, x - 1830, y - 690, 104, tA, lit_t=L(48) + 0.1, ghost=True, font="head")
    t48c, t48e, t48s, t48n, t48t = W(48, "cake"), W(48, "eighty-seven"), W(48, "soap"), W(48, "ninety"), W(48, "timeline")
    t49y, t49l = W(49, "ninety-four"), W(49, "listed")
    t50y, t50o, t50s, t50t = W(50, "ninety-seven"), W(50, "Outlook"), W(50, "seven", nth=1), W(50, "tonnes")
    # the year rail, painted along the bottom of the pan (by the bund): a tick a year, 1987 ... 1997; names above, years below
    y0_, y1_ = F.S4A_RAIL
    YR, XA, XB = y + 560, x - 1300, x + 1300
    NY, OY, YY = y + 250, y + 400, y + 672                   # names, objects, years

    def yx(yr):
        return XA + (XB - XA) * (yr - y0_) / (y1_ - y0_)
    add(Rule((XA - 90, YR), (XB + 90, YR), tA, dur=0.01, width=12, rgb=INK))
    for yr in range(y0_, y1_ + 1):
        add(Rule((yx(yr), YR - 24), (yx(yr), YR + 24), tA, dur=0.01, width=8, rgb=INK))
    add(LitTxt(str(y0_), yx(y0_), YY, 84, tA, t48e, rgb=ACC, dim_rgb=MUTE, font="condb", align="center", track=0.03))
    add(LitTxt(str(y1_), yx(y1_), YY, 84, tA, t50y, rgb=ACC, dim_rgb=MUTE, font="condb", align="center", track=0.03))
    txt(F.S4A_SRC, XA - 90, y + 748, 74, t48t - 0.05, rgb=MUTE)
    # 1987 and 1990: a plain white carton drops at its year (typed tag only); names and years land on their words
    for (name, yr), tag, t_drop, t_year in ((F.S4A_CAKE, F.S4A_TAGS[0], t48c, t48e), (F.S4A_SOAP, F.S4A_TAGS[1], t48s, t48n)):
        ex = yx(yr)
        add(Pack(ex, OY, 250, 170, t_drop - 0.12, kind="carton", tag=(tag,), tag_size=78, drop_in=True))
        paint_(name, ex, NY, 80, tA, lit_t=t_drop, ghost=True, font="head", align="center")
        add(Rule((ex, YR - 44), (ex, YR + 44), t_year, dur=0.2, width=18, rgb=ACC))
        if yr != y0_:
            land(ex, YY, 84, str(yr), t_year, rgb=ACC, align="center", font="condb")
    # 1994: LISTED · BSE · 4 APR 1994, a rose stamp on "listed" (a DATE only)
    ex = yx(1994)
    land(ex, YY, 84, "1994", t49y, rgb=ACC, align="center", font="condb")
    add(Rule((ex, YR - 44), (ex, YR + 44), t49y, dur=0.2, width=18, rgb=ACC))
    add(StampMark(F.S4A_LISTED, ex + 60, OY, 80, t49l - 0.05, rot=-3.0))
    txt(F.S4A_LISTED_SRC, ex + 60, NY, 76, t49l + 0.25, align="center")
    # 1997: the rail's end lights; a dashed rose line runs up to the second panel
    add(Rule((yx(1997), YR - 44), (yx(1997), YR + 44), t50y, dur=0.2, width=18, rgb=ACC))
    # two SEPARATE panels (never one axis), laid out pale from arrival ("?" for digits): the 1969 packets (II's figure) and the
    # 1997 tonnes; both light on line 50
    PW, PH, PY = 1500, 640, y - 260
    P1X, P2X = x - 900, x + 900
    t_p1 = L(50) + 0.05
    add(TinPlate(P1X, PY, PW, PH, tA, [
        (F.S4A_P1[0], 150, "fig", ACC, t_p1),
        (F.S4A_P1[1], 88, "head", INK, t_p1 + 0.1),
        (F.S4A_P1[2], 76, "condb", MUTE, t_p1 + 0.2)], pad=90, gap=1.22, top=40, qmark=True, rot=-0.5))
    add(Flash(P1X, PY, PW + 60, PH + 60, t_p1, shake=False, flash=0.08, sfx=False))
    for k in range(20):                                       # II's 20 doorsteps: 15 small pouches, 5 outlined (the range)
        kx = P1X - PW / 2 + 130 + k * 64
        if k < 15:
            add(Pack(kx, PY + 200, 50, 70, t_p1 + 0.35 + 0.02 * k, kind="pouch", z=40))
        else:
            add(PouchOutline(kx, PY + 200, 50, 70, t_p1 + 0.35 + 0.02 * k, z=40))
    add(TinPlate(P2X, PY, PW, PH, tA, [
        (F.S4A_P2[0], 150, "fig", ACC, t50s),
        (F.S4A_P2[1], 88, "head", INK, t50t),
        (F.S4A_P2[2], 76, "condb", INK, t50o + 0.1),
        (F.S4A_P2[3], 76, "condb", MUTE, t50o + 0.25)], pad=90, gap=1.22, top=40, qmark=True, rot=0.5))
    add(Flash(P2X, PY, PW + 60, PH + 60, t50s + 0.02, shake=False, flash=0.08, sfx=False))
    add(TintHeap(P2X + PW / 2 - 250, PY + 60, 170, t50o, grow_t=t50t - 0.05, dur=0.7, rgb=SALT_HI, z=41))
    add(Rule((yx(1997), YR - 60), (yx(1997), PY + PH / 2 + 30), t50s + 0.05, dur=0.5, width=10, rgb=ACC, dash=(30, 22)))
    txt(F.S4A_MID, x + 1830, y - 690, 76, L(50) + 0.35, rgb=INK, align="right")
    hold(L(48) + 0.40, E(48) - 0.10, x - 30, y, light=(x - 900, y + 420))
    hold(L(49) + 0.30, E(49) - 0.10, x + 20, y + 5, light=(x + 520, y + 420))
    hold(L(50) + 0.30, E(50) - 0.10, x, y + 8, light=(x + 300, y - 200))

    # ======================================================================== 4B · THE PLAN · IN HIS WORDS (51-52)
    x, y = ctx.st(4, 1)
    tB = L(51) - 0.8
    paint_(F.S4B_HEAD, x - 1760, y - 690, 104, tB, lit_t=L(51) + 0.1, ghost=True, font="head")
    t51h, t51b = W(51, "had"), W(51, "backward")
    t52b, t52m = W(52, "Backward"), W(52, "making")
    CS, CW = 124, 2200
    lines = wrap_words(res, F.S4B_Q, CS, CW - 200)
    i_b = next(i for i, s in enumerate(lines) if "backward" in s)
    hh = RecCard.need_h(len(lines), CS, True, 74, True, 74)
    CX_, CY_ = x - 640, y - 160
    add(CaseCard(CX_, CY_, CW, hh, tB + 0.1, lines, t51h - 0.15, back=F.S4B_BACK, header=F.S4B_CARD_HEAD,
                 footer=F.S4B_CARD_FOOT, size=CS, header_size=74, footer_size=74, align="left", rot=-0.4,
                 hi=[(i_b, t51b)]))
    for px_ in (CX_ - CW / 2 + 70, CX_ + CW / 2 - 70):                    # two drawing pins
        add(Rule((px_, CY_ - hh / 2 + 45), (px_ + 1, CY_ - hh / 2 + 45), tB + 0.2, dur=0.01, width=34, rgb=(120, 124, 130)))
    # line 52: the definition, painted under the card; = OWNING THE INPUTS stencilled in rose on "making"
    paint_(F.S4B_DEF[0], x - 1760, y + 420, 100, tB, lit_t=t52b, ghost=True, font="head")
    add(Stencil(F.S4B_DEF[1], x - 1760, y + 590, 110, t52m - 0.05, align="left"))
    # the diagram: a plain pouch (POWDER); its two inputs grow on "Backward"; rose arrows draw BACKWARD from the pouch to them
    PX_, PY_ = x + 1300, y + 250
    add(Pack(PX_, PY_, 330, 400, tB, kind="pouch", tag=(F.S4B_TAGS[0],), tag_size=78))
    for k, (hx, rgb) in enumerate(((x + 820, SALT_HI), (x + 1560, LIME))):
        add(TintHeap(hx, y - 380, 150, tB, rgb=rgb, rocks=(k == 1), pale=(0.35, t52b + 0.1 * k)))
        add(Arrow((PX_ + (-90 if k == 0 else 90), PY_ - 230), (hx + (60 if k == 0 else -60), y - 210), t52b + 0.3 + 0.15 * k,
                  dur=0.45, width=16, head=60, rgb=ACC))
    hold(L(51) + 0.35, E(51) - 0.10, x - 30, y, light=(CX_, CY_))
    hold(L(52) + 0.25, E(52) - 0.10, x + 30, y + 5, light=(x + 200, y + 150))

    # ======================================================================== 4C · TWO INPUTS · ONE POWDER · ALINDRA (53-54)
    x, y = ctx.st(4, 2)
    tC = L(53) - 0.8
    paint_(F.S4C_HEAD, x - 1830, y - 690, 104, tC, lit_t=L(53) + 0.1, ghost=True, font="head")
    t53l, t53s = W(53, "L-A-B"), W(53, "soda")
    t54y, t54e, t54p, t54a, t54m = W(54, "ninety-seven"), W(54, "engineers"), W(54, "plant"), W(54, "Alindra"), W(54, "eighteen")
    DX, DY, HY = x - 1480, y - 330, y + 250
    add(Drum(DX, DY, 180, tC, tag=(F.S4C_TAGS[0],), tag_t=t53l, lit=t53l))
    add(TintHeap(DX, HY, 170, tC, rgb=SALT_HI, tag=(F.S4C_TAGS[1],), tag_t=t53s, lit=t53s))
    PX_, PY_ = x - 620, y - 40
    add(Pack(PX_, PY_, 320, 400, tC, kind="pouch", tag=(F.S4C_TAGS[2],), tag_size=78))
    add(Arrow((DX + 220, DY + 40), (PX_ - 200, PY_ - 90), t53l + 0.25, dur=0.4, width=16, head=60, rgb=ACC))
    add(Arrow((DX + 220, HY - 40), (PX_ - 200, PY_ + 90), t53s + 0.25, dur=0.4, width=16, head=60, rgb=ACC))
    txt(F.S4C_SRC[0], x - 1250, y + 600, 76, t53s + 0.6, rgb=INK)
    txt(F.S4C_SRC[1], x - 1250, y + 685, 74, t53s + 0.7, rgb=MUTE)
    # the Gujarat inset (coastline only, Natural Earth; places approximate): Alindra lights on its word; its label block sits
    # under the sheet on the salt, a dashed rose leader up to the dot
    MX, MY, MW = x + 1150, y - 160, 1300
    cm = CoastMap(MX, MY, MW, tC, "gujarat")
    mx0, my1 = MX - MW / 2 + 110, MY + cm.h / 2 - 110
    cm = add(CoastMap(MX, MY, MW, tC, "gujarat", places=[
        dict(key="GUJARAT", dot=False, dx=0, dy=0, align="center", ghost=True, lit_t=tC,
             lines=[(F.S4C_MAP[0], 92, "head", MUTE)]),
        dict(key="ALINDRA", lit_t=t54a, plant=170, lines=[])]))
    ax_, ay_ = cm.xy("ALINDRA")
    add(Rule((ax_, ay_ + 40), (ax_, MY + cm.h / 2 + 60), t54a + 0.05, dur=0.35, width=10, rgb=ACC, dash=(26, 18)))
    LBX, LBY = MX + MW / 2, MY + cm.h / 2 + 170
    paint_(F.S4C_ALINDRA[0], LBX, LBY, 96, t54a - 0.02, lit_t=t54a, font="head", align="right")
    txt(F.S4C_ALINDRA[1] + " · " + F.S4C_ALINDRA_SRC, LBX, LBY + 88, 80, t54a + 0.15, rgb=INK, align="right")
    txt(F.S4C_ALINDRA[2], LBX, LBY + 172, 80, t54m, rgb=ACC, align="right")
    txt(F.S4C_MAP_NOTE_S, LBX, LBY + 250, 74, t54a + 0.3, rgb=MUTE, align="right")
    # its engineers: generic pictogram figures (many hands; no likeness)
    FXc = x + 60
    add(Figures([(FXc - 210, y + 300, 300, "stand", t54e, 1), (FXc, y + 300, 300, "scoop", t54e + 0.1, 1),
                 (FXc + 210, y + 300, 300, "give", t54e + 0.2, -1)], tC))
    paint_(F.S4C_HANDS[0], FXc, y + 405, 80, tC, lit_t=t54e, ghost=True, font="head", align="center")
    txt(F.S4C_HANDS[1], FXc, y + 485, 74, t54e + 0.2, align="center")
    hold(L(53) + 0.35, E(53) - 0.10, x - 30, y, light=(x - 1000, y))
    hold(L(54) + 0.30, E(54) - 0.10, x + 30, y + 5, light=(x + 800, y - 60))

    # ======================================================================== 4D · THE PANS · SALT + LIMESTONE · PORBANDAR (55-57)
    x, y = ctx.st(4, 3)
    tD = L(55) - 0.8
    paint_(F.S4D_HEAD, x - 1760, y - 690, 104, tD, lit_t=L(55) + 0.1, ghost=True, font="head")
    t55k, t55o = W(55, "Kalatalav"), W(55, "own")
    t56m, t56s, t56l = W(56, "made"), W(56, "salt"), W(56, "limestone")
    t57y, t57b, t57p = W(57, "five"), W(57, "bought"), W(57, "Porbandar")
    # THIS world's own pans: six beds marked out on the salt; they flood with brine and crystallise white; a rose line round them
    BX, BY = x - 1000, y - 200
    add(PanBeds(BX, BY, 3, 2, 360, 250, tD, t55o - 0.35, gap=44, step=0.09))
    ky = BY + 272 + 160
    paint_(F.S4D_KAL[0], x - 1654, ky, 100, tD, lit_t=t55k, ghost=True, font="head")
    txt(F.S4D_KAL[1], x - 1654, ky + 92, 80, t55k + 0.15, rgb=INK)
    txt(F.S4D_KAL[2].split(" · ")[0], x - 1654, ky + 175, 76, t55k + 0.3, rgb=MUTE)
    txt(F.S4D_KAL[2].split(" · ")[1], x - 1654, ky + 255, 74, t55k + 0.3, rgb=MUTE)
    # line 56: a salt heap (from the pans) and a grey limestone heap; rose arrows into a white soda ash heap
    SX, LX, AX, HY1, HY2 = x - 30, x + 500, x + 235, y - 430, y + 190
    add(TintHeap(SX, HY1, 140, tD, rgb=SALT_HI, tag=(F.S4D_ROUTE_TAGS[0],), tag_t=t56s))
    add(TintHeap(LX, HY1, 140, tD, rgb=LIME, rocks=True, tag=(F.S4D_ROUTE_TAGS[1],), tag_t=t56l))
    add(TintHeap(AX, HY2, 175, tD, rgb=(252, 252, 250), tag=(F.S4D_ROUTE_TAGS[2],), tag_t=L(56) + 0.35, lit=t56l + 0.35))
    add(Rule((BX + 700, BY - 80), (SX - 165, HY1 + 40), t56s - 0.1, dur=0.35, width=10, rgb=ACC, dash=(26, 18)))
    add(Arrow((SX + 60, HY1 + 320), (AX - 80, HY2 - 175), t56l + 0.05, dur=0.35, width=16, head=56, rgb=ACC))
    add(Arrow((LX - 60, HY1 + 320), (AX + 80, HY2 - 175), t56l + 0.15, dur=0.35, width=16, head=56, rgb=ACC))
    rw = tw(F.S4D_ROUTE, 100, "condb")
    paint_(F.S4D_ROUTE, AX - rw / 2, y + 640, 100, t56l - 0.02, lit_t=t56l, font="condb", rgb=ACC)
    txt(F.S4D_ROUTE_SUB, AX, y + 722, 74, t56l + 0.25, align="center")
    # line 57: Porbandar, a tin plate set down as the camera pulls back (pale, "?" for digits), a plant pictogram on it
    QX, QY, QW, QH = x + 1320, y - 120, 1000, 1040
    t_q = L(56) + 0.45
    add(DropPlate(QX, QY, QW, QH, t_q, [
        (F.S4D_POR[0], 104, "head", INK, t57p),
        (F.S4D_POR[1], 150, "fig", ACC, t57y),
        (F.S4D_POR[2], 80, "condb", INK, t57b),
        (F.S4D_POR[3], 80, "condb", INK, t57b + 0.15),
        (F.S4D_POR[4], 76, "condb", MUTE, t57b + 0.3),
        (F.S4D_POR[5], 76, "condb", MUTE, t57b + 0.3)], pad=70, gap=1.20, top=300, qmark=True, rot=0.6))
    add(PlantSplit(QX, QY - QH / 2 + 270, 300, t_q + 0.2, 1e9, [(QX, QY)], z=42))
    add(Flash(QX, QY, QW + 60, QH + 60, t57y + 0.02, shake=False, flash=0.08, sfx=False))
    # the camera: pushed in on the pans for line 55 (the heading and the plate are out of frame), pulls back on line 56
    ctx.frame(L(55) + 0.35, x - 1000, y + 60, zoom=1.22, strength=0.14, light=(BX, BY))
    ctx.frame(E(55) - 0.05, x - 1006, y + 62, zoom=1.232, strength=0.14, light=(BX, BY))
    ctx.frame(L(56) + 0.35, x - 10, y, zoom=Z, strength=0.16, light=(AX, y - 100))
    ctx.frame(E(56) - 0.10, x - 14, y + 3, zoom=Z + 0.003, strength=0.16, light=(AX, y))
    hold(L(57) + 0.30, E(57) - 0.10, x + 30, y + 5, light=(QX, QY))

    # ======================================================================== 4E · FIRST ITSELF · THEN OTHERS · CAPACITY (58-59)
    x, y = ctx.st(4, 4)
    tE = L(58) - 0.8
    paint_(F.S4E_HEAD, x - 1830, y - 690, 104, tE, lit_t=L(58) + 0.1, ghost=True, font="head")
    t58s, t58l, t58x, t58c = W(58, "supplied"), W(58, "Later"), W(58, "others"), W(58, "competitors")
    t59w, t59c, t59f, t59t = W(59, "website"), W(59, "capacity"), W(59, "four"), W(59, "tonnes")
    CS, CW = 80, 2000
    lines = wrap_words(res, F.S4E_Q, CS, CW - 200)
    i_c = next(i for i, s in enumerate(lines) if "captive" in s)
    i_k = [i for i, s in enumerate(lines) if "including" in s or "competitors" in s]
    hh = RecCard.need_h(len(lines), CS, True, 74, True, 74)
    CX_, CY_ = x - 790, y - 600 + hh / 2
    add(RecCard(CX_, CY_, CW, hh, tE + 0.1, lines, header=F.S4E_CARD_HEAD, footer=F.S4E_CARD_FOOT, size=CS, header_size=74,
                footer_size=74, align="left", rot=-0.4, hi=[(i_c, t58s)] + [(i, t58c + 0.1 * k) for k, i in enumerate(i_k)]))
    for px_ in (CX_ - CW / 2 + 70, CX_ + CW / 2 - 70):
        add(Rule((px_, CY_ - hh / 2 + 45), (px_ + 1, CY_ - hh / 2 + 45), tE + 0.2, dur=0.01, width=34, rgb=(120, 124, 130)))
    # the flow: the soda ash heap in the middle; first to a plain pouch on the left (captive use), later to two other makers on
    # the right (generic plant pictograms), the second rimmed rose on "competitors"
    FY, HX = y + 400, x - 700
    add(TintHeap(HX, FY, 150, tE, rgb=SALT_HI, tag=(F.S4C_TAGS[1],)))
    add(Pack(x - 1500, FY - 20, 240, 300, tE, kind="pouch", tag=(F.S4E_FLOW[0],), tag_size=78, lit=t58s))
    add(Arrow((HX - 190, FY - 100), (x - 1360, FY - 100), t58s, dur=0.35, width=16, head=56, rgb=ACC))
    for k, px_ in enumerate((x + 120, x + 580)):
        add(PlantSplit(px_, FY + 110, 300, tE, 1e9, [(px_, FY)], z=36))
    add(Arrow((HX + 190, FY - 20), (x - 80, FY - 20), t58x - 0.05, dur=0.4, width=16, head=56, rgb=ACC))
    add(Ring(x + 580, FY - 30, 185, t58c + 0.05, width=12, rgb=ACC, dur=0.4))
    paint_(F.S4E_FLOW[1], x + 350, FY + 305, 84, tE, lit_t=t58x, ghost=True, font="head", align="center")
    # line 59: the capacity plate, set down as the camera lands (pale, "?" for digits), lit on its words
    QX, QY, QW, QH = x + 1110, y - 240, 1300, 760
    add(DropPlate(QX, QY, QW, QH, L(58) + 0.45, [
        (F.S4E_CAP[0], 140, "fig", ACC, t59f),
        (F.S4E_CAP[1], 84, "head", INK, t59t),
        (F.S4E_CAP[2], 78, "condb", INK, t59c),
        (F.S4E_CAP[3], 76, "condb", MUTE, t59w),
        (F.S4E_CAP[4], 76, "condb", MUTE, t59w + 0.2)], pad=75, gap=1.24, qmark=True, rot=0.5))
    add(Flash(QX, QY, QW + 60, QH + 60, t59f + 0.02, shake=False, flash=0.08, sfx=False))
    hold(L(58) + 0.35, E(58) - 0.10, x - 30, y, light=(x - 700, y))
    hold(L(59) + 0.30, E(59) - 0.10, x + 30, y + 5, light=(QX, QY))

    # ======================================================================== 4F · ITS OWN INPUTS · NEXT (60)
    x, y = ctx.st(4, 5)
    tF = L(60) - 0.8
    paint_(F.S4F_HEAD, x - 1760, y - 690, 104, tF, lit_t=L(60) + 0.1, ghost=True, font="head")
    t60a = W(60, "abroad")
    tl = [L(60) + 0.05, L(60) + 0.25, L(60) + 0.45]
    (n1, s1), (n2, s2), (n3, s3) = F.S4F_PLANTS
    MX, MY, MW = x - 940, y + 10, 1600
    cm = CoastMap(MX, MY, MW, tF, "gujarat2")
    ex1, ey0 = MX + MW / 2 - 110, MY + cm.h / 2 - 100
    cm = add(CoastMap(MX, MY, MW, tF, "gujarat2", places=[
        dict(key="ALINDRA", lit_t=tl[0], plant=120, dx=-90, dy=-175, align="right",
             lines=[(n1, 84, "head", INK), (s1, 76, "condb", INK)]),
        dict(key="KALATALAV", lit_t=tl[1], plant=120, dx=55, dy=115, align="center",
             lines=[(n2, 84, "head", INK), (s2, 76, "condb", INK)]),
        dict(key="PORBANDAR", lit_t=tl[2], plant=120, dx=60, dy=200, align="center",
             lines=[(n3, 84, "head", INK), (s3, 76, "condb", INK)]),
        dict(key=(ex1, ey0), dot=False, dx=0, dy=0, align="right", lit_t=tF, lines=[(F.S4F_NOTE, 74, "condb", MUTE)]),
        dict(key=(MX - MW / 2 + 110, MY - 140), dot=False, dx=0, dy=0, align="left", lit_t=t60a,
             lines=[(F.S4F_ROUTE, 96, "head", ACC)])],
        route=dict(a="PORBANDAR", b=(MX - MW / 2 + 100, MY - 40), t0=t60a - 0.35, dur=0.6, bend=0.25, width=14)))
    CXp = x + 1080
    add(TinPlate(CXp, y - 90, 1240, 1000, tF, [
        (F.S4F_C[0], 200, "display", ACC, tF),
        (F.S4F_C[1], 88, "head", INK, tF),
        (F.S4F_C[2], 78, "condb", MUTE, L(60) + 0.2),
        (F.S4F_C[3], 110, "head", ACC, L(60) + 0.2),
        (F.S4F_C[4], 78, "condb", MUTE, L(60) + 0.4)], pad=110, gap=1.22, rot=-0.6))
    add(Flash(CXp, y - 90, 1300, 1060, L(60) + 0.15, shake=False, flash=0.08, sfx=False))
    t60e = E(60)
    txt(F.S4F_NEXT, x - 1450, y + 720, 84, t60e - 0.95, rgb=ACC, font="head")
    add(Arrow((x - 1490, y + 692), (x - 1810, y + 692), t60e - 0.65, dur=0.35, width=16, head=60, rgb=ACC))
    hold(L(60) + 0.25, E(60) - 0.15, x - 20, y + 10, light=(x - 500, y))
    add(Veil(ctx.board, x - 1900, y - 860, x + 1900, y + 840, E(60) + 0.1, strength=0.30))
