"""Chapter II · CHEAP BY DESIGN (lines 23-34; row 2, pan row 2, running LEFT; stations 2A..2F at x = 27,000 ... 0, y = 3,000).
Answers OPEN QUESTION A (1C's plate A: PRICE OR COST?) in 2F.

2A (23-25) THE FIRST SALES · 1969. CHAPTER II's REVEALING MOVE: the camera arrives pushed in on a plain manila office file (no
           emblem, no photo, no likeness): KARSANBHAI PATEL / B.SC. CHEMISTRY · GUJARAT UNIVERSITY / GEOLOGY AND MINING DEPT,
           GUJARAT (typed on as line 23 names them; the sources NUVOCO DRHP, 2021 · BUSINESS TODAY); on line 24 it pulls back to
           the whole station: a bicycle painted on the salt (a side-view pictogram with a woven basket of plain pouches) rides a
           painted path from HOME to OFFICE, dropping a plain pouch at each doorstep: 15 solid, then 5 more as rose outlines (the
           range); 15–20 lands on "twenty" with PACKETS EACH DAY and AS TOLD BY BUSINESS TODAY (rule 5: not the voice's "as
           Business Today tells it"); line 25: small money-back slips flutter down onto the pouches and a manila slip lands: MONEY
           BACK / WITH EVERY PACKET / THEBETTERINDIA.COM / 4 FEB 2019.
2B (26-27) CHEAPER BECAUSE …: two RECREATION cards pinned side by side, each "cheaper because" with its source: Nirma's own words
           (NIRMA.CO.IN · READ 31 DEC 2026; "indigenous process", "packaging", "low-profiled marketing" marked on their words) and
           Prahalad & Hart's (10 JAN 2002; "new product formulation", "low-cost manufacturing process" marked); BY SOURCE · NEITHER
           GIVES A COST FIGURE.
2C (28-29) THE PACK · THE SELLING: 1A's plain clear pouch (HOME-MADE) and plain white carton (BRANDED) side by side, the pouch rimmed
           rose on "plain": “IN PLASTIC POUCHES” · OUTLOOK, 18 OCT 1997; a tin plate painted line by line: AGENCY: POORNIMA
           ADVERTISING ("agency") / THE JINGLE ("jingle") / FIRST AIRED: LATE 1970s ("seventies"; "?" before) / AFAQS · 15 DEC
           2025, painted sound arcs pulsing while the voice says the title phrase (the title phrase is spoken, never typed; no
           lyric, no melody, no ad).
2D (30-32) THE PROCESS · THE RULES, side by side as two facts: 1E's spray tower (SPRAY-DRIED · 1968 GRADE, lit on "spray-dried")
           beside a dry-mix pan whose paddle turns on "dry-mixed" (DRY-MIXED · 1978 GRADE, "1978" on "seventy-eight"); IS 4955 ·
           BUREAU OF INDIAN STANDARDS; a RECREATION citation card lying face down (THE RULES / A COURT CASE) flips over on
           "eighty-one": GUJARAT HIGH COURT · 1981 E.L.T. 617 (GUJ.) / Nirma Chemical Works & Ors. v. Union of India & Ors. / “… no
           process is ordinarily carried on with the aid of power” (the exemption's words, cited by the Supreme Court, 17 Sep 1991),
           marked on "powered"; EXCISE DUTY · EXEMPT on "exempt"; line 32: A COURT-UPHELD EXEMPTION stamped on "upheld" (never
           evasion; no duty-saved figure). Never "Nirma invented / used dry mixing".
2E (33)    MANY HANDS: simple generic figures painted on the salt (pictograms, no likeness) inked on their words: WORKERS · MIXING at
           1F's mixing pan (the paddle turns on "mixed"), WORKERS · PACKING (plain pouches fill on "packed"), SHOPKEEPERS ·
           STOCKING (plain pouches set on a teak counter on "stocked"); a tin plate (screen only): NIRMA PRIVATE LIMITED ·
           INCORPORATED 25 FEB 1980 / FIRST FACTORY: TRIKAMPURA · NUVOCO DRHP, 2021 · NIRMA'S TIMELINE.
2F (34)    QUESTION A · ANSWERED: a NEW small tin plate A · PRICE OR COST? · THE COST with a rose tick, KEPT LOW, BY DESIGN; 1C's
           plate B (THE GIANT'S REPLY?) lights on "giant"; NEXT: III · THE GIANT'S ANSWER and the arrow out LEFT; the station
           sinks back (Veil 0.30) at E(34) + 0.1.
Facts from ctx.F only (the FILM BLOCK and the STAGE-2 BLOCK); every figure lands at once on its word ("?" before, or hidden).
Pictures move (the bicycle rides, pouches drop, slips flutter, a paddle turns, a card flips, a stamp lands, pouches fill).
"""
import kit

from items import (ACC, INK, MUTE, Arrow, CaseCard, FileFolderLand, Figures, Flash, Inlay, MixingPan, Pack, PaintedBicycle,
                   PouchOutline, RecCard, Rule, ShopCounter, Slips, SoundArcs, SprayTower, StampMark, Tag, TickMark, TinPlate,
                   Veil, wrap_words)

Q_RGB = (150, 142, 134)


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

    # ======================================================================== 2A · THE FIRST SALES (lines 23-25)
    x, y = ctx.st(2, 0)
    tA = L(23) - 0.8
    paint_(F.S2A_HEAD, x - 1830, y - 690, 104, tA, lit_t=L(23) + 0.1, ghost=True, font="head")
    # the plain office file (role and department; no emblem, no photo), typed on as line 23 names them
    t23n, t23p, t23d = W(23, "name"), W(23, "Patel"), W(23, "Department")
    # (stage 4, continuity) FileFolderLand: the source row NUVOCO DRHP, 2021 lands whole (it typed through "20", "202")
    add(FileFolderLand(x - 1080, y - 190, 1500, 760, tA, F.S2A_FILE_HEAD, [
        (F.S2A_FILE[0], 100, "head", INK, t23n),
        (F.S2A_FILE[1], 76, "condb", INK, t23p + 0.25),
        (F.S2A_FILE[2], 76, "condb", INK, t23d),
        (F.S2A_FILE[3], 74, "condb", MUTE, t23d + 0.45)], rot=-0.6, gap=1.30))
    # the painted cycle path: HOME (right) -> OFFICE (left), a doorstep tick at each of the 20 stops
    GY = y + 640                                              # the path's ground line
    XH, XO = x + 1600, x - 1560                               # home, office
    t24s, t24f, t24t, t24p = W(24, "sold"), W(24, "fifteen"), W(24, "twenty"), W(24, "packets")
    add(Rule((x + 1800, GY), (x - 1800, GY), tA, dur=0.01, width=14, rgb=(176, 168, 156), dash=(60, 40)))
    stops = [x + 1250 - k * (2300 / 19) for k in range(F.S2A_RANGE)]
    for sx in stops:
        add(Rule((sx, GY - 30), (sx, GY + 30), tA, dur=0.01, width=8, rgb=(176, 168, 156)))
    t_pull = W(24, "tells") + 0.05                             # the camera pulls back from here
    paint_(F.S2A_PATH[0], XH, GY + 95, 80, t_pull + 0.4, font="head", align="center")
    paint_(F.S2A_PATH[1], XO, GY + 95, 80, t_pull + 0.4, font="head", align="center")
    # the bicycle rides HOME -> OFFICE; a plain pouch drops at each doorstep as it passes (15 solid, 5 outlined: the range)
    r0, r1 = t24s - 0.15, E(24) - 0.25
    bike = add(PaintedBicycle([(tA, XH), (r0, XH), (r1, XO)], GY, 600, tA, facing=-1))
    for k, sx in enumerate(stops):
        tk = r0 + (r1 - r0) * (XH - sx) / (XH - XO)
        if k < F.S2A_SOLID:
            add(Pack(sx, GY - 80, 106, 140, tk, kind="pouch", drop_in=True))
        else:
            add(PouchOutline(sx, GY - 80, 106, 140, tk))
    assert abs(bike.x_at(r1) - XO) < 1
    # the count (the range, as Business Today tells it): "?" from the line's start, 15–20 on "twenty"
    land(x - 170, y - 150, 170, F.S2A_COUNT, t24t, q_from=tA, rgb=ACC)
    paint_(F.S2A_COUNT_LAB, x - 170, y - 45, 92, t_pull + 0.4, lit_t=t24p, ghost=True, font="head")
    paint_(F.S2A_BT, x - 170, y + 45, 80, t_pull + 0.4, lit_t=t_pull + 0.5, ghost=True, font="condb", rgb=INK)
    # line 25: money-back slips flutter down onto the pouches; a manila slip lands with the source
    t25m = W(25, "money-back")
    slips = [(sx + 6, GY - 92, L(25) + 0.55 + (t25m + 0.25 - L(25) - 0.55) * k / (F.S2A_SOLID - 1), (-14, 9, -4, 12, -9)[k % 5])
             for k, sx in enumerate(stops[:F.S2A_SOLID])]
    add(Slips(slips, 88, 58, L(25)))
    add(Tag(x + 1040, y - 450, 790, t25m - 0.25, [
        (F.S2A_MB[0], 96, ACC, t25m - 0.15),
        (F.S2A_MB[1], 76, INK, t25m + 0.05),
        (F.S2A_MB[2].split(" · ")[0], 76, MUTE, t25m + 0.25),
        (F.S2A_MB[2].split(" · ")[1], 76, MUTE, t25m + 0.25)], rot=1.2))
    assert " · ".join(F.S2A_MB[2].split(" · ")) == F.S2A_MB[2]
    # the camera: pushed in on the file for line 23 (the right half is out of frame), pulls back on "sold" to reveal the path
    ctx.frame(L(23) + 0.45, x - 580, y - 215, zoom=1.35, strength=0.14, light=(x - 1080, y - 190))
    ctx.frame(t_pull, x - 586, y - 213, zoom=1.362, strength=0.14, light=(x - 1080, y - 190))
    ctx.frame(t24f + 0.25, x + 10, y, zoom=Z, strength=0.16, light=(x + 300, y + 300))
    ctx.frame(E(24) - 0.10, x + 4, y + 3, zoom=Z + 0.004, strength=0.16, light=(x - 200, y + 350))
    hold(L(25) + 0.25, E(25) - 0.10, x - 10, y + 5, light=(x + 400, y + 100))

    # ======================================================================== 2B · CHEAPER BECAUSE … (lines 26-27)
    x, y = ctx.st(2, 1)
    tB = L(26) - 0.8
    paint_(F.S2B_HEAD, x - 1760, y - 690, 104, tB, lit_t=L(26) + 0.1, ghost=True, font="head")
    t26n, t26i, t26p, t26l = W(26, "Nirma's"), W(26, "indigenous"), W(26, "packaging"), W(26, "low-profiled")
    t27p, t27f, t27m = W(27, "Prahalad"), W(27, "formulation"), W(27, "manufacturing")
    paint_(F.S2B_SUB, x - 1760 + tw(F.S2B_HEAD, 104, "head") + 90, y - 690, 80, tB, lit_t=t27m + 0.3, ghost=True, font="condb", rgb=INK)
    CW, CY, CS = 1780, y + 40, 92
    for side, (head_, quote, foot, marks, tag, t_tag) in enumerate((
            (F.S2B_NIRMA_HEAD, F.S2B_NIRMA, F.S2B_NIRMA_FOOT, (("indigenous", t26i), ("packaging", t26p), ("low-profiled", t26l)),
             F.S2B_TAGS[0], t26n),
            (F.S2B_PH_HEAD, F.S2B_PH, F.S2B_PH_FOOT, (("formulation", t27f), ("manufacturing", t27m)), F.S2B_TAGS[1], t27p))):
        cx_ = x - 920 + 1840 * side
        lines = wrap_words(res, quote, CS, CW - 200)
        hi = []
        for word, tt in marks:
            i_ = next(i for i, s in enumerate(lines) if word in s)
            if i_ not in [h[0] for h in hi]:
                hi.append((i_, tt))
        hh = RecCard.need_h(len(lines), CS, True, 74, True, 74)
        add(RecCard(cx_, CY, CW, hh, tB + 0.1 * side, lines, header=head_, footer=foot, size=CS, header_size=74, footer_size=74,
                    hi=hi, align="left", rot=(-0.5, 0.4)[side]))
        for px_ in (cx_ - CW / 2 + 70, cx_ + CW / 2 - 70):                 # two drawing pins per card
            add(Rule((px_, CY - hh / 2 + 45), (px_ + 1, CY - hh / 2 + 45), tB + 0.2, dur=0.01, width=34, rgb=(120, 124, 130)))
        paint_(tag, cx_ - CW / 2 + 40, CY + hh / 2 + 125, 88, tB, lit_t=t_tag, ghost=True, font="head")
    hold(L(26) + 0.35, E(26) - 0.10, x - 30, y, light=(x - 920, y + 50))
    hold(L(27) + 0.30, E(27) - 0.10, x + 30, y + 5, light=(x + 920, y + 50))

    # ======================================================================== 2C · THE PACK · THE SELLING (lines 28-29)
    x, y = ctx.st(2, 2)
    tC = L(28) - 0.8
    paint_(F.S2C_HEAD, x - 1830, y - 690, 104, tC, lit_t=L(28) + 0.1, ghost=True, font="head")
    t28p, t28s, t28o = W(28, "plain"), W(28, "pouches"), W(28, "Outlook")
    # 1A's plain clear pouch beside 1A's plain white carton (generic packs, typed tags only)
    add(Pack(x - 1360, y - 80, 540, 650, tC, kind="pouch", tag=F.A_POUCH_TAG, tag_size=80, lit=t28p,
             tilt=[(tC, 0.0), (t28p, 0.0), (t28p + 0.25, -5.0), (t28p + 0.6, 0.0)]))
    add(Pack(x - 620, y - 80, 540, 620, tC, kind="carton", tag=F.A_CARTON_TAG, tag_size=80))
    paint_(F.S2C_POUCH, x - 1790, y + 440, 88, tC, lit_t=t28s, ghost=True, font="head")
    txt(F.S2C_POUCH_SRC, x - 1790, y + 530, 80, t28o, rgb=INK)
    add(Rule((x - 10, y - 520), (x - 10, y + 560), tC, dur=0.01, width=6, rgb=(196, 188, 176), dash=(30, 24)))
    # the selling: a tin plate painted line by line; the title phrase is spoken, never typed
    t29a, t29j, t29s, t29w = W(29, "agency"), W(29, "jingle"), W(29, "seventies"), W(29, "Washing")
    PX, PY, PW, PH = x + 930, y + 0, 1660, 860
    add(TinPlate(PX, PY, PW, PH, tC, [
        (F.S2C_JINGLE[0], 120, "head", INK, t29j),
        (F.S2C_JINGLE[1], 104, "head", ACC, t29s),
        (F.S2C_JINGLE[2], 84, "condb", INK, t29a),
        (F.S2C_JINGLE[3], 78, "condb", MUTE, t29a + 0.3)], pad=110, gap=1.42, qmark=True, rot=0.6))
    add(SoundArcs(PX + PW / 2 - 230, PY - PH / 2 + 170, 170, tC, t29w - 0.05, dur=1.3))
    hold(L(28) + 0.30, E(28) - 0.10, x - 30, y, light=(x - 1000, y + 50))
    hold(L(29) + 0.30, E(29) - 0.10, x + 30, y + 5, light=(PX, PY))

    # ======================================================================== 2D · THE PROCESS · THE RULES (lines 30-32)
    x, y = ctx.st(2, 3)
    tD = L(30) - 0.8
    paint_(F.S2D_HEAD, x - 1760, y - 690, 104, tD, lit_t=L(30) + 0.1, ghost=True, font="head")
    t30y, t30m, t30s = W(30, "seventy-eight"), W(30, "dry-mixed"), W(30, "spray-dried")
    t31y, t31p, t31e = W(31, "eighty-one"), W(31, "powered"), W(31, "exempt")
    t32n, t32u = W(32, "Nirma"), W(32, "upheld")
    # THE PROCESS: 1E's spray tower (already inked, droplets falling) beside a dry-mix pan; labels light on their words
    TX, MX = x - 1380, x - 560
    add(SprayTower(TX, y - 150, 700, 860, tD, tD - 1.0))
    add(MixingPan(MX, y - 140, 235, tD, t30m - 0.1, stir_dur=2.0))
    paint_(F.S2D_TOWER[0], TX, y + 390, 86, tD, lit_t=t30s, ghost=True, font="head", align="center")
    txt(F.S2D_TOWER[1], TX, y + 480, 80, t30s + 0.15, rgb=INK, align="center")
    paint_(F.S2D_PAN[0], MX, y + 390, 86, tD, lit_t=t30m, ghost=True, font="head", align="center")
    land(MX, y + 490, 96, F.S2D_PAN[1], t30y, q_from=L(30), rgb=ACC, align="center", font="head")
    txt(F.S2D_STD, x - 1830, y + 610, 76, L(30) + 0.3, rgb=MUTE)
    txt(F.S2D_NOTE, x - 1830, y + 695, 76, tD, rgb=MUTE)
    add(Rule((x - 40, y - 560), (x - 40, y + 620), tD, dur=0.01, width=6, rgb=(196, 188, 176), dash=(30, 24)))
    # THE RULES: the citation card lies face down, flips over on "eighty-one"; marked on "powered" and "Nirma"
    CX2, CW2 = x + 930, 1800
    name_l = wrap_words(res, F.S2D_CASE_NAME, 80, CW2 - 200)
    q_l = wrap_words(res, F.S2D_CASE_Q, 80, CW2 - 200)
    lines = name_l + q_l
    hh = RecCard.need_h(len(lines), 80, True, 74, True, 74)
    CY2 = y - 150
    add(CaseCard(CX2, CY2, CW2, hh, tD + 0.1, lines, t31y - 0.05, back=F.S2D_CASE_BACK, header=F.S2D_CASE_HEAD,
                 footer=F.S2D_CASE_FOOT, size=80, header_size=74, footer_size=74, align="left", rot=0.4,
                 hi=[(len(name_l) + k, t31p + 0.12 * k) for k in range(len(q_l))] + [(k, t32n + 0.12 * k) for k in range(len(name_l))]))
    stamp_y = CY2 + hh / 2 + 100
    add(StampMark(F.S2D_STAMP, CX2 + 40, stamp_y, 88, t32u - 0.05, rot=-3.5))
    add(Flash(CX2, CY2, CW2 + 60, hh + 60, t32u + 0.1, shake=False, flash=0.08, sfx=False))
    paint_(F.S2D_EXEMPT, CX2, stamp_y + 200, 84, tD, lit_t=t31e, ghost=True, font="head", align="center")
    hold(L(30) + 0.35, E(30) - 0.10, x - 30, y, light=(x - 950, y))
    hold(L(31) + 0.30, E(31) - 0.10, x + 30, y + 5, light=(CX2, CY2))
    hold(L(32) + 0.30, E(32) - 0.10, x + 24, y + 10, light=(CX2, CY2 + 250))

    # ======================================================================== 2E · MANY HANDS (line 33)
    x, y = ctx.st(2, 4)
    tE = L(33) - 0.8
    paint_(F.S2E_HEAD, x - 1830, y - 690, 104, tE, lit_t=L(33) + 0.1, ghost=True, font="head")
    txt(F.S2E_GENERIC, x - 1830, y - 600, 76, tE, rgb=MUTE)
    t33b, t33m, t33p, t33s, t33k = W(33, "built"), W(33, "mixed"), W(33, "packed"), W(33, "shopkeepers"), W(33, "stocked")
    # the workers who mixed: 1F's mixing pan, its paddle turning on "mixed"
    add(MixingPan(x - 1150, y - 210, 240, tE, t33m - 0.1, stir_dur=1.8))
    # the workers who packed: plain pouches filled one by one on "packed"
    for k in range(4):
        tk = t33p + 0.12 * k
        add(Pack(x - 120 + 170 * k, y - 60, 140, 180, tE, kind="pouch", fill=[(tE, 0.05), (tk, 0.05), (tk + 0.35, 1.0)]))
    # the shopkeepers who stocked a plain pouch: pouches set on a teak counter on "stocked"
    add(ShopCounter(x + 1290, y + 60, 1000, 250, tE, [(-330 + 165 * k, t33k + 0.10 * k) for k in range(5)], pw=130, ph=165, z=37))
    add(Figures([(x - 1640, y + 170, 440, "stir", t33m, 1),
                 (x - 440, y + 170, 440, "scoop", t33p, 1),
                 (x + 1290, y + 40, 440, "give", t33s, -1)], tE))
    for gx, lab, tt in ((x - 1830, F.S2E_LABS[0], t33m), (x - 640, F.S2E_LABS[1], t33p), (x + 700, F.S2E_LABS[2], t33s)):
        paint_(lab, gx, y + 330, 84, tE, lit_t=tt, ghost=True, font="head")
    add(TinPlate(x, y + 585, 3200, 300, tE, [
        (F.S2E_CO[0] + " · " + F.S2E_CO[1], 84, "head", INK, t33b),
        (F.S2E_CO[2] + " · " + F.S2E_CO[3], 76, "condb", MUTE, t33b + 0.2)], pad=110, gap=1.30, qmark=True))
    hold(L(33) + 0.30, E(33) - 0.15, x - 20, y + 5, light=(x, y))

    # ======================================================================== 2F · ANSWER A (line 34)
    x, y = ctx.st(2, 5)
    tF = L(34) - 0.8
    paint_(F.S2F_HEAD, x - 1830, y - 690, 104, tF, lit_t=L(34) + 0.1, ghost=True, font="head")
    t34g = W(34, "giant")
    t_ans = L(34) + 0.25
    AX, AW = x - 830, 1880
    pA = add(TinPlate(AX, y - 30, AW, 1040, tF, [
        (F.S2F_A[0], 200, "display", ACC, tF),
        (F.S2F_A[1], 104, "head", INK, tF),
        (F.S2F_A[2], 150, "fig", ACC, t_ans),
        (F.S2F_A[3], 84, "condb", INK, t_ans + 0.3)], pad=120, gap=1.22, pale=False, rot=-0.6))
    add(TickMark(AX - AW / 2 + 120 + tw(F.S2F_A[2], 150, "fig") + 110, pA.row_y(res, 2) - 6, 120, t_ans + 0.12))
    add(Flash(AX, y - 30, AW + 60, 1100, t_ans, shake=False, flash=0.10, sfx=False))
    letter, q1, q2, ans = F.LOOPS["B"]
    BX = x + 1090
    add(TinPlate(BX, y - 30, 1300, 1040, tF, [
        (letter, 200, "display", ACC, t34g),
        (q1, 100, "head", INK, t34g),
        (q2, 100, "head", INK, t34g),
        (ans, 78, "condb", MUTE, t34g + 0.25)], pad=110, gap=1.22, rot=0.8))
    add(Flash(BX, y - 30, 1360, 1100, t34g - 0.05, shake=False, flash=0.08, sfx=False))
    t34e = E(34)
    txt(F.S2F_NEXT, x - 1450, y + 700, 84, t34e - 0.95, rgb=ACC, font="head")
    add(Arrow((x - 1490, y + 672), (x - 1810, y + 672), t34e - 0.65, dur=0.35, width=16, head=60, rgb=ACC))
    hold(L(34) + 0.25, E(34) - 0.15, x - 20, y + 10, light=(x - 600, y))
    add(Veil(ctx.board, x - 1900, y - 860, x + 1900, y + 840, E(34) + 0.1, strength=0.30))
