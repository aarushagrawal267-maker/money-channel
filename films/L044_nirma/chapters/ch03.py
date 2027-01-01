"""Chapter III · THE GIANT'S ANSWER (lines 35-47; row 3, pan row 3, running RIGHT; stations 3A..3F at x = 0 ... 27,000,
y = 6,000). Answers OPEN QUESTION B (1C's plate B: THE GIANT'S REPLY?) in 3F.

3A (35-36) THE CASE WRITERS: the INSEAD case abstract on a RECREATION card (INSEAD CASE 4985 · BUTLER & GHOSHAL · 18 DEC 2002;
           "overtakes the long-time market leader" marked on "overtook"); Prahalad & Hart's card lies face down (their names on its
           back) and flips over on line 36: “HLL, in typical MNC fashion, initially dismissed Nirma's strategy.” (their EXACT words;
           the voice says "multinational"), marked on "typical" and "dismissed"; HLL = HINDUSTAN LEVER (LATER HUL).
3B (37-38) A CODE NAME · A NEW BRAND: a manila file (DARDEN CASE SERIES · 3 SEP 2004 / HINDUSTAN LEVER (HLL) / HLL'S CODE NAME:)
           stamped PROJECT STING on "sting" (the name only; never its expansion); a dashed spot where a plain white pouch drops in
           on "Wheel" with the typed word WHEEL on its tag (no pack design); LAUNCHED IN THE 1980s on "eighties" (no year), HUL'S
           OWN WORDS · NO EXACT YEAR, HUL WHEEL PAGE · READ 31 DEC 2026.
3C (39-42) HOW WHEEL WAS BUILT · SOURCE: PRAHALAD & HART, 2002 (visible for lines 39-42). CHAPTER III's REVEALING MOVE: the camera
           arrives pushed in on a river-wash diagram painted on a tin sheet (a river, a washing stone, suds, a simple figure; a
           jar whose oil layer thins on "less"): FOR RIVERS · PUBLIC WATER SYSTEMS / OIL : WATER RATIO · REDUCED; it pulls back on
           line 40 while one plant pictogram splits into five small ones with dashed delivery lines (DECENTRALISED · SCHEMATIC,
           NOT A MAP); line 41: a stack of plain teak blocks is re-stacked wider and lower (COST STRUCTURE: CHANGED · DIAGRAM, NOT
           TO SCALE · NO FIGURES GIVEN), a dashed rose LOW PRICE POINT line at its new top; line 42: NOT ONLY A PRICE CUT: and
           COSTS REBUILT stencilled in rose on "rebuilt".
3D (43-45) THE SHARE CARDS · NOT A LINE: two dated tin cards set down, never a line or one axis: 40% · NIRMA'S SHARE ·
           DETERGENTS + WASHING POWDER · OUTLOOK, 18 OCT 1997 ("forty"); 38% EACH · NIRMA AND HLL · DETERGENTS · c.2001 ·
           PRAHALAD & HART, JAN 2002 · CITING INDIAINFOLINE.COM ("thirty-eight"); a rose ≠ between them and DIFFERENT MEASURES ·
           TWO SNAPSHOTS, NOT A LINE on "measures"; “CLOSE COMPETITORS” · c.2001 stencilled on "But" (Prahalad & Hart's words;
           not the voice's "the gap had closed").
3E (46)    WHEEL, DECADES ON: the plain WHEEL pouch again with ₹93 · WHEEL 1 KG MRP · AS REPORTED 10 NOV 2026 (1B's figure);
           a tin card: 167 MILLION on "sixty-seven" · HOUSEHOLDS · HUL'S CLAIM · HUL WEBSITE · UNDATED PAGE / READ 31 DEC 2026.
3F (47)    QUESTION B · ANSWERED: a NEW small tin plate B · THE GIANT'S REPLY? · ITS OWN COSTS, REBUILT with a rose tick ·
           PRAHALAD & HART'S ACCOUNT; 1C's plate C (SODA ASH IN CALIFORNIA?) lights on "ingredients"; NEXT: IV · MAKING THE
           INGREDIENTS and the arrow out RIGHT; the station sinks back (Veil 0.30) at E(47) + 0.1.
Facts from ctx.F only (the FILM BLOCK and the STAGE-2 BLOCK); every figure lands at once on its word ("?" before, or hidden).
No "the giant was beaten", no hero or villain: dated sources, different measures labelled.
"""
import kit

from items import (ACC, INK, MUTE, Arrow, CaseCard, CostStack, DropPlate, FileFolder, Flash, Inlay, Pack, PlantSplit,
                   PouchOutline, RecCard, RiverWash, Rule, StampMark, Stencil, TickMark, TinPlate, Veil, wrap_words)

Q_RGB = (150, 142, 134)
SPOT = (196, 190, 180)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105
    res = doc.res()

    def hold(t_a, t_b, x, y, z=Z, dz=0.006, light=None, strength=0.18, radius=None):
        """two keys (a slow drift in; odd rows drift RIGHT) that hold a station from t_a to t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x + 6, y + 3, zoom=z + dz, strength=strength, light=light, radius=radius)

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

    def card(cx_, cy_, w, quote, size, t_in, head_, foot, marks, rot, flip=None, back=None):
        lines = wrap_words(res, quote, size, w - 200)
        hi = []
        for word, tt in marks:
            i_ = next(i for i, s in enumerate(lines) if word in s)
            if i_ not in [h[0] for h in hi]:
                hi.append((i_, tt))
        hh = RecCard.need_h(len(lines), size, True, 74, True, 74)
        kw = dict(header=head_, footer=foot, size=size, header_size=74, footer_size=74, hi=hi, align="left", rot=rot)
        if flip is not None:
            add(CaseCard(cx_, cy_, w, hh, t_in, lines, flip, back=back, **kw))
        else:
            add(RecCard(cx_, cy_, w, hh, t_in, lines, **kw))
        for px_ in (cx_ - w / 2 + 70, cx_ + w / 2 - 70):                   # two drawing pins per card
            add(Rule((px_, cy_ - hh / 2 + 45), (px_ + 1, cy_ - hh / 2 + 45), t_in + 0.1, dur=0.01, width=34, rgb=(120, 124, 130)))
        return hh

    # ======================================================================== 3A · THE CASE WRITERS (lines 35-36)
    x, y = ctx.st(3, 0)
    tA = L(35) - 0.8
    paint_(F.S3A_HEAD, x - 1830, y - 690, 104, tA, lit_t=L(35) + 0.1, ghost=True, font="head")
    t35o, t35h = W(35, "overtook"), W(35, "Hindustan")
    t36t, t36d = W(36, "typical"), W(36, "dismissed")
    card(x - 900, y - 40, 1800, F.S3A_INSEAD, 100, tA, F.S3A_INSEAD_HEAD, F.S3A_INSEAD_FOOT, (("overtakes", t35o),), -0.5)
    card(x + 960, y - 40, 1700, F.S3A_PH, 116, tA + 0.1, F.S3A_PH_HEAD, F.S3A_PH_FOOT, (("typical", t36t), ("dismissed", t36d)),
         0.5, flip=L(36) + 0.05, back=("PRAHALAD & HART", "THEIR ACCOUNT"))
    paint_(F.S3A_KEY, x - 1830, y + 620, 88, tA, lit_t=t35h, ghost=True, font="head")
    hold(L(35) + 0.45, E(35) - 0.10, x - 30, y, light=(x - 900, y - 40))
    hold(L(36) + 0.30, E(36) - 0.10, x + 30, y + 5, light=(x + 960, y - 40))

    # ======================================================================== 3B · A CODE NAME · A NEW BRAND (lines 37-38)
    x, y = ctx.st(3, 1)
    tB = L(37) - 0.8
    paint_(F.S3B_HEAD, x - 1830, y - 690, 104, tB, lit_t=L(37) + 0.1, ghost=True, font="head")
    t37d, t37l, t37s = W(37, "Darden"), W(37, "Lever"), W(37, "sting")
    t38e, t38a, t38w = W(38, "eighties"), W(38, "account"), W(38, "Wheel")
    FX = x - 880
    add(FileFolder(FX, y - 110, 1560, 820, tB, F.S3B_STING[2], [
        (F.S3B_FILE_ROW, 100, "head", INK, t37l),
        (F.S3B_STING[1], 88, "condb", INK, t37l + 0.4)], rot=0.5, gap=1.35))
    add(StampMark(F.S3B_STING[0], FX - 60, y + 170, 130, t37s - 0.05, rot=-5.0))
    # the plain white pouch (no pack design: the typed word only) drops into its dashed spot on "Wheel"
    WX, WY = x + 1020, y - 160
    add(PouchOutline(WX, WY, 600, 720, tB, rgb=SPOT, t_out=t38w + 0.2))
    add(Pack(WX, WY, 600, 720, t38w - 0.15, kind="white", tag=F.S3B_WHEEL_TAG, tag_size=110, drop_in=True))
    add(Flash(WX, WY, 660, 780, t38w + 0.15, shake=False, flash=0.08, sfx=False))
    paint_(F.S3B_WHEEL[0], WX, y + 390, 96, t38e, font="head", align="center")
    txt(F.S3B_WHEEL[1], WX, y + 480, 80, t38a, rgb=INK, align="center")
    txt(F.S3B_WHEEL[2], WX, y + 565, 76, t38a + 0.2, rgb=MUTE, align="center")
    hold(L(37) + 0.35, E(37) - 0.10, x - 30, y, light=(FX, y - 50))
    hold(L(38) + 0.30, E(38) - 0.10, x + 30, y + 5, light=(WX, y))

    # ======================================================================== 3C · HOW WHEEL WAS BUILT (lines 39-42; P&H)
    x, y = ctx.st(3, 2)
    tC = L(39) - 0.8
    paint_(F.S3C_HEAD, x - 1830, y - 690, 104, tC, lit_t=L(39) + 0.1, ghost=True, font="head")
    txt(F.S3C_SRC, x - 1830, y - 600, 80, tC, rgb=INK)
    t39r, t39l = W(39, "rivers"), W(39, "less")
    t40p, t40d = W(40, "production"), W(40, "decentralised")
    t41c, t41s, t41l = W(41, "changed"), W(41, "structure"), W(41, "low")
    t42p, t42r = W(42, "price"), W(42, "rebuilt")
    t_back = t40d - 0.10                                      # the camera has pulled back to the whole station
    # line 39: the river-wash diagram (inked on the line), the jar's oil layer thins on "less"
    RX = x - 1280
    add(RiverWash(RX, y - 150, 1100, 700, tC, L(39) + 0.1, jar_t=t39l - 0.1, labels=F.S3C_RIVER[2:]))
    paint_(F.S3C_RIVER[0], x - 1830, y + 300, 74, tC, lit_t=t39r, ghost=True, font="condb", rgb=INK)
    paint_(F.S3C_RIVER[1], x - 1830, y + 385, 76, tC, lit_t=t39l, ghost=True, font="condb", rgb=INK)
    # line 40: one plant splits into five small ones (production and distribution decentralised)
    dests = [(x - 300, y - 230), (x + 300, y - 230), (x - 330, y + 150), (x + 330, y + 150), (x, y - 20)]
    add(PlantSplit(x, y + 120, 620, tC, t40d - 0.25, dests, s_small=250))
    paint_(F.S3C_PLANT[0], x, y + 300, 96, tC, lit_t=t40d, ghost=True, font="head", align="center", rgb=ACC)
    paint_(F.S3C_PLANT[1], x, y + 385, 76, t40p, lit_t=t40d + 0.3, ghost=True, font="condb", align="center", rgb=INK)
    # line 41: plain blocks (unlabelled) re-stacked wider and lower; a dashed LOW PRICE POINT line at the new top
    KX, KB = x + 1240, y + 180
    cs = add(CostStack(KX, KB, 6, 240, 96, tC, t41c, cols=3, line_w=1000))
    paint_(F.S3C_COST[1], KX - 490, cs.top_after() - 70, 80, t41l, font="condb", rgb=ACC)
    paint_(F.S3C_COST[0], KX, y + 300, 76, t_back, lit_t=t41s, ghost=True, font="head", align="center")
    paint_(F.S3C_COST[2], KX, y + 385, 76, t_back, lit_t=t41s + 0.3, ghost=True, font="condb", align="center", rgb=INK)
    paint_(F.S3C_COST[3], KX, y + 465, 76, t_back, lit_t=t41s + 0.3, ghost=True, font="condb", align="center", rgb=INK)
    # line 42: the spine
    sw1 = tw(F.S3C_NOT + " ", 90, "head")
    sw2 = kit.text_width(res, F.S3C_REBUILT, 130, "display", 0.04)
    sx0 = x - (sw1 + 60 + sw2) / 2
    paint_(F.S3C_NOT, sx0, y + 690, 90, t_back, lit_t=t42p, ghost=True, font="head")
    add(Stencil(F.S3C_REBUILT, sx0 + sw1 + 60, y + 690, 130, t42r - 0.05, align="left"))
    # the camera: pushed in on the river sheet for line 39, pulls back on line 40 (the plants split as it lands)
    ctx.frame(L(39) + 0.35, x - 800, y - 150, zoom=1.22, strength=0.14, light=(RX, y - 150))
    ctx.frame(t40p - 0.05, x - 806, y - 148, zoom=1.232, strength=0.14, light=(RX, y - 150))
    ctx.frame(t_back, x - 10, y, zoom=Z, strength=0.16, light=(x, y))
    ctx.frame(E(40) - 0.05, x - 4, y + 3, zoom=Z + 0.003, strength=0.16, light=(x, y - 50))
    hold(L(41) + 0.25, E(41) - 0.10, x + 20, y + 5, light=(KX, y))
    hold(L(42) + 0.30, E(42) + 0.15, x, y + 10, light=(x, y + 400))

    # ======================================================================== 3D · THE SHARE CARDS (lines 43-45): never a line
    x, y = ctx.st(3, 3)
    tD = L(43) - 0.8
    paint_(F.S3D_HEAD, x - 1760, y - 690, 104, tD, lit_t=L(43) + 0.1, ghost=True, font="head")
    t43o, t43n, t43f, t43d = W(43, "Outlook"), W(43, "Nirma"), W(43, "forty"), W(43, "detergents")
    t44p, t44t = W(44, "Prahalad"), W(44, "thirty-eight")
    t45m, t45s, t45b = W(45, "measures"), W(45, "snapshots"), W(45, "But")
    c1, c2 = F.S3D_CARD1, F.S3D_CARD2
    for cx_ in (x - 1060, x + 1060):                          # the two cards' spots, laid out on arrival (dashed)
        x0_, x1_, y0_, y1_ = cx_ - 730, cx_ + 730, y - 550, y + 270
        for a_, b_ in (((x0_, y0_), (x1_, y0_)), ((x1_, y0_), (x1_, y1_)), ((x1_, y1_), (x0_, y1_)), ((x0_, y1_), (x0_, y0_))):
            add(Rule(a_, b_, tD, dur=0.01, width=10, rgb=SPOT, dash=(50, 36), z=30))
    add(DropPlate(x - 1060, y - 140, 1460, 820, L(43) + 0.45, [
        (c1[0], 230, "fig", ACC, t43f),
        (c1[1], 96, "head", INK, t43n),
        (c1[2], 84, "condb", INK, t43d),
        (c1[3], 80, "condb", MUTE, t43o)], pad=110, gap=1.22, qmark=True, rot=-0.8))
    add(DropPlate(x + 1060, y - 140, 1460, 820, L(43) + 1.10, [
        (c2[0], 200, "fig", ACC, t44t),
        (c2[1], 88, "condb", INK, t44t + 0.2),
        (c2[2], 78, "condb", MUTE, t44p),
        (c2[3], 76, "condb", MUTE, t44p + 0.2)], pad=110, gap=1.24, qmark=True, rot=0.8))
    # the two cards are DIFFERENT MEASURES: a painted ≠ between them, the label under them
    for dy in (-45, 45):
        add(Rule((x - 120, y - 140 + dy), (x + 120, y - 140 + dy), t45m - 0.05, dur=0.25, width=26, rgb=ACC))
    add(Rule((x + 70, y - 260), (x - 70, y - 20), t45m + 0.15, dur=0.25, width=26, rgb=ACC))
    paint_(" · ".join(F.S3D_MID), x, y + 440, 88, tD, lit_t=t45m, ghost=True, font="head", align="center")
    add(Stencil(F.S3D_CLOSE, x, y + 650, 120, t45b - 0.05, font="head"))
    hold(L(43) + 0.40, E(43) - 0.10, x - 30, y, light=(x - 1060, y - 140))
    hold(L(44) + 0.30, E(44) - 0.10, x + 30, y + 5, light=(x + 1060, y - 140))
    hold(L(45) + 0.30, L(46) - 0.05, x, y + 10, light=(x, y + 250))

    # ======================================================================== 3E · WHEEL, DECADES ON (line 46)
    x, y = ctx.st(3, 4)
    tE = L(46) - 0.8
    paint_(F.S3E_HEAD, x - 1830, y - 690, 104, tE, lit_t=L(46) + 0.1, ghost=True, font="head")
    t46w, t46t, t46s = W(46, "website"), W(46, "trusted"), W(46, "sixty-seven")
    PX = x - 1180
    add(Pack(PX, y - 170, 560, 680, tE, kind="white", tag=F.S3B_WHEEL_TAG, tag_size=110))
    t46h = W(46, "Hindustan")                                 # (the camera arrives here)
    land(PX - 380, y + 350, 130, F.S3E_NOW[0], t46h + 0.1, q_from=tE, rgb=INK)
    w1, w2 = F.S3E_NOW[1].split(" · ")
    assert w1 + " · " + w2 == F.SRC_WHEEL
    txt(w1, PX - 380, y + 450, 80, t46h + 0.25, rgb=INK)
    txt(w2, PX - 380, y + 535, 78, t46h + 0.25, rgb=MUTE)
    s1, s2 = F.S3E_SRC.split(" · READ ")
    QX = x + 740
    add(TinPlate(QX, y - 110, 2000, 840, tE, [
        (F.S3E_FIG, 220, "fig", ACC, t46s),
        (F.S3E_LAB, 100, "head", INK, t46t),
        (s1, 84, "condb", INK, t46w),
        ("READ " + s2, 80, "condb", MUTE, t46w + 0.2)], pad=120, gap=1.24, qmark=True, rot=0.5))
    assert s1 + " · READ " + s2 == F.S3E_SRC
    add(Flash(QX, y - 110, 2060, 900, t46s + 0.05, shake=False, flash=0.08, sfx=False))
    hold(L(46) + 0.95, E(46) - 0.10, x + 20, y + 5, light=(QX - 300, y - 60))

    # ======================================================================== 3F · ANSWER B (line 47)
    x, y = ctx.st(3, 5)
    tF = L(47) - 0.8
    paint_(F.S3F_HEAD, x - 1830, y - 690, 104, tF, lit_t=L(47) + 0.1, ghost=True, font="head")
    t47i = W(47, "ingredients")
    t_ans = L(47) + 0.25
    AX, AW = x - 830, 1880
    pB = add(TinPlate(AX, y - 30, AW, 1040, tF, [
        (F.S3F_B[0], 200, "display", ACC, tF),
        (F.S3F_B[1], 104, "head", INK, tF),
        (F.S3F_B[2], 104, "fig", ACC, t_ans),
        (F.S3F_B[3], 84, "condb", INK, t_ans + 0.3)], pad=120, gap=1.26, pale=False, rot=0.6))
    add(TickMark(AX - AW / 2 + 120 + tw(F.S3F_B[2], 104, "fig") + 100, pB.row_y(res, 2) - 4, 110, t_ans + 0.12))
    add(Flash(AX, y - 30, AW + 60, 1100, t_ans, shake=False, flash=0.10, sfx=False))
    letter, q1, q2, ans = F.LOOPS["C"]
    CX3 = x + 1090
    add(TinPlate(CX3, y - 30, 1300, 1040, tF, [
        (letter, 200, "display", ACC, t47i - 0.1),
        (q1, 100, "head", INK, t47i - 0.1),
        (q2, 100, "head", INK, t47i - 0.1),
        (ans, 78, "condb", MUTE, t47i + 0.15)], pad=110, gap=1.22, rot=-0.8))
    add(Flash(CX3, y - 30, 1360, 1100, t47i - 0.15, shake=False, flash=0.08, sfx=False))
    t47e = E(47)
    nw = tw(F.S3F_NEXT, 84, "head")
    txt(F.S3F_NEXT, x + 1500 - nw, y + 700, 84, t47e - 0.95, rgb=ACC, font="head")
    add(Arrow((x + 1540, y + 672), (x + 1820, y + 672), t47e - 0.65, dur=0.35, width=16, head=60, rgb=ACC))
    hold(L(47) + 0.25, E(47) - 0.15, x + 20, y + 10, light=(x - 600, y))
    add(Veil(ctx.board, x - 1900, y - 860, x + 1900, y + 840, E(47) + 0.1, strength=0.30))
