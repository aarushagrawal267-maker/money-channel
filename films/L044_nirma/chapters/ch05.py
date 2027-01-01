"""Chapter V · TWO COUNTRIES AND CEMENT (lines 61-75; row 5, pan row 5, running RIGHT; stations 5A..5F at x = 0 ... 27,000,
y = 12,000). The film's payoff; answers OPEN QUESTION C (1C's plate C: SODA ASH IN CALIFORNIA?) in 5F.

5A (61-62) THE SECOND COUNTRY · 2007: a coastline map on a tin sheet (land only, Natural Earth; no borders; ROUTE SCHEMATIC): a
           dashed rose route draws from GUJARAT over Asia and the Pacific to TRONA, CALIFORNIA through line 61; Nirma's own timeline
           on a RECREATION card (“Acquisition of Searles Valley Minerals Inc., US, with product portfolio like natural Soda ash and
           Boron”), marked on "Searles" and "Natural"; a tin plate: 27 DEC 2007 ("seven") · COMPLETED · NIRMA AR (AOC-1) · 3 PLANTS
           ("three") · ARGUS · TRONA · WESTEND · 30-MILE RAILWAY ("thirty-mile"); a rose stamp TERMS NOT DISCLOSED on "disclosed" (no
           invented price); ONEINDIA, 27 NOV 2007 · PROGRESSIVE RAILROADING, 11 DEC 2007; the photograph P01 (a Searles Valley
           Minerals facility in Trona, Mds08011, CC BY 4.0; cropped to the works, no sign) with a manila tag: SODA ASH, NATURAL ·
           NOT FROM SALT + LIMESTONE · PHOTO: MDS08011 · CC BY 4.0 · TRONA, CALIFORNIA · 22 MAY 2023: a desert works, visibly not
           IV's Gujarat pans.
5B (63)    THE SHARES · DATES ONLY: IV's listing file again (NIRMA LTD · EQUITY SHARES · DATES ONLY: LISTED · BSE · 4 APR 1994);
           28 MAR 2012 types on "twelve", DELISTED · BSE + NSE on "delisted", a rose stamp DELISTED · 28 MAR 2012 lands; PRIVATE /
           AGAIN stencilled on "private"; NUVOCO DRHP, 2021 · NO PRICES SHOWN.
5C (64-67) CEMENT · 2014 – 2021, SEPARATE LABELLED PANELS (never one axis), laid out pale ("?") from arrival: NIMBOL · 2014 · 2.3
           MMTPA ("three") · GREENFIELD PLANT with 2.3 plain kraft bags (1 BAG = 1 MMTPA · MILLION TONNES EACH YEAR; the last bag cut
           to its fraction); LAFARGE INDIA · 2016 · ≈ 11 MMTPA ("eleven") · 3 PLANTS + 2 GRINDING STATIONS with 11 bags; line 66: EV
           ≈ $1.4 BN ("four") · EV = ENTERPRISE VALUE · LAFARGEHOLCIM, 11 JUL 2016 and ≈ ₹9,400 CRORE ("nine") · $1.4 BN × ₹67.2 PER $
           · COMPUTED · 2016 AVERAGE RATE; line 67: NOW: NUVOCO VISTAS · RENAMED 2017 · OWNER: NIYOGI ENTERPRISE · THE FOUNDER'S
           COMPANY (2019-20) · NUVOCO DRHP, 2021 and a rose stamp LISTED · 23 AUG 2021 on "listed" (a DATE only; BUSINESS TODAY).
5D (68-69) PHARMA, 2024 · CEMENT, FY2025-26: a painted ring fills rose to 74.87% on "control" (A STAKE HELD; screen only, no share
           talk): PHARMA INGREDIENTS · ALIVUS LIFE SCIENCES · FORMERLY GLENMARK LIFE SCIENCES · HELD SINCE 6 MAR 2024 · NIRMA AR
           2025-26 (AOC-1); the third cement panel, a separate labelled panel: 27 MMTPA ("twenty-seven") · NUVOCO · CEMENT · NUVOCO ·
           FY2025-26 (REPORTED 12 OCT 2026) · 14 UNITS · FREE PRESS JOURNAL with 27 kraft bags set down; HELD VIA THE FOUNDER'S
           COMPANY.
5E (70-74) FY2025-26 · BY BUSINESS. CHAPTER V's REVEALING MOVE: the camera arrives pushed in on a plain annual report (NIRMA LTD ·
           46TH ANNUAL REPORT · BOARD'S REPORT, 28 MAY 2026, typed on line 70) and the consolidated plate (₹12,005 CRORE on
           "twelve" · CONSOLIDATED · FY2025-26 · THE GROUP, INCL. US AND PHARMA · ANNUAL REPORT, 28 MAY 2026); on line 72 it pulls
           back while 71 salt pans are dug in a wave beside it: ₹7,091 CRORE ("seven") · STANDALONE · FY2025-26 · THE INDIA
           COMPANY · = 71 PANS · THE LAST ONE 91% FULL, and 1 PAN = ₹100 CRORE OF SALES A YEAR stencilled where first used; line 73:
           the pans fill business by business, TRUE TO SCALE (a pan shared by two businesses is split): soda ash 25.2 pans, white
           (SODA ASH ₹2,520 CR · 36% on "twenty"), soaps and detergents 18.46 pans, kraft (SOAPS + DETERGENTS ₹1,846 CR · 26% on
           "forty-six"), then LAB 16% · CAUSTIC SODA 10% · SALT 7% · OTHER ≈ 6% (shares COMPUTED); line 74: the powder heap is
           there, the soda ash heap grows past it on "overtaken" (HEAP AREAS TO SCALE), the soda ash pans rimmed rose, THE
           INGREDIENT / OUTSELLS THE POWDER stencilled (rule 5: not "had overtaken the powder"), ₹2,520 CR > ₹1,846 CR ·
           STANDALONE · FY2025-26.
5F (75)    QUESTION C · ANSWERED: a NEW small tin plate C · SODA ASH IN CALIFORNIA? · OWNING ITS RAW MATERIALS (rose tick) · AT
           HOME, THEN ABROAD; 1C's plate D (CHEAP: DID IT LAST?) lights on "cheap"; NEXT: VI · WHAT CHEAP COSTS and the rose arrow
           out RIGHT; Veil 0.30 at E(75) + 0.1; then scene.py's turn (U5, overridden: the report's date and "SOAPS + DETERGENTS").
Facts from ctx.F only (the FILM, STAGE-2 and STAGE-3 BLOCKS); every figure lands at once on its word ("?" before, or hidden).
Pictures move (a route draws, a stamp lands, bags are set down, a ring fills, pans are dug and filled, a heap outgrows a heap).
"""
import kit
from engine import Print

from items import (ACC, INK, KRAFT, MUTE, SALT_HI, Arrow, CementBags, CoastMap, Drum, FileFolderLand, Flash, Inlay, PanGrid, RecCard,
                   Rule, StakeRing, StampMark, Stencil, Tag, TickMark, TinPlate, TintHeap, Veil, wrap_words)

Q_RGB = (150, 142, 134)
WHITE_P = (252, 252, 250)                          # soda ash in the pans
KRAFT_P = (214, 176, 118)                          # soaps and detergents (kraft)
LAB_P = (150, 156, 166)                            # LAB (steel grey)
CAUS_P = (170, 196, 186)                           # caustic soda (pale brine)
SALT_P = (228, 222, 206)                           # salt (crust)
OTHER_P = (196, 188, 176)                          # other (grey)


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

    def card(cx_, top, w, quote, size, t_in, head_, foot, marks, rot):
        lines = wrap_words(res, quote, size, w - 200)
        hi = []
        for word, tt in marks:
            i_ = next(i for i, s in enumerate(lines) if word in s)
            if i_ not in [h[0] for h in hi]:
                hi.append((i_, tt))
        hh = RecCard.need_h(len(lines), size, True, 74, True, 74)
        cy_ = top + hh / 2
        add(RecCard(cx_, cy_, w, hh, t_in, lines, header=head_, footer=foot, size=size, header_size=74, footer_size=74, hi=hi,
                    align="left", rot=rot))
        for px_ in (cx_ - w / 2 + 70, cx_ + w / 2 - 70):                   # two drawing pins per card
            add(Rule((px_, cy_ - hh / 2 + 45), (px_ + 1, cy_ - hh / 2 + 45), t_in + 0.1, dur=0.01, width=34, rgb=(120, 124, 130)))
        return hh

    # ======================================================================== 5A · THE SECOND COUNTRY · 2007 (61-62)
    x, y = ctx.st(5, 0)
    tA = L(61) - 0.8
    paint_(F.S5A_HEAD, x - 1830, y - 690, 104, tA, lit_t=L(61) + 0.1, ghost=True, font="head")
    t61d, t61s7, t61sv, t61c = W(61, "December"), W(61, "seven"), W(61, "Searles"), W(61, "California")
    t62n, t62t, t62p, t62r, t62d = W(62, "Natural"), W(62, "three"), W(62, "plants"), W(62, "thirty-mile"), W(62, "disclosed")
    # the route map: land only (Natural Earth), no borders; the route is schematic; the Trona label says what kind of soda ash
    MX, MY, MW = x - 580, y - 330, 2500
    cm0 = CoastMap(MX, MY, MW, tA, "route")
    tg = F.S5A_PHOTO_TAG
    cm = add(CoastMap(MX, MY, MW, tA, "route", places=[
        dict(key="GUJARAT", lit_t=tA, dx=0, dy=-80, align="center", lines=[(F.S5A_MAP[0], 84, "head", INK)]),
        dict(key="TRONA", lit_t=t61c, dx=-50, dy=60, align="right",
             lines=[(F.S5A_MAP[1], 84, "head", INK), (tg[0], 80, "condb", ACC, t62n), (tg[1], 76, "condb", INK, t62n + 0.15)]),
        dict(key=(MX - MW / 2 + 110, MY - cm0.h / 2 + 150), dot=False, dx=0, dy=0, align="left", lit_t=tA,
             lines=[(F.S5A_MAP_NOTE.replace("COASTLINES ONLY: ", "MAP: "), 74, "condb", MUTE)])],
        route=dict(a="GUJARAT", b="TRONA", t0=t61d, dur=t61c - t61d - 0.1, bend=0.13, width=16)))
    txt(F.S5A_PLATE_SRC, MX - MW / 2, MY + cm.h / 2 + 105, 74, t61s7 + 0.3)
    # the plate: the completion date, 3 plants, a 30-mile railway; TERMS NOT DISCLOSED stamped under it on "disclosed"
    PX_, PY_, PW, PH = x + 1270, MY, 1080, cm.h
    add(TinPlate(PX_, PY_, PW, PH, tA, [
        (F.S5A_PLATE[0], 120, "fig", ACC, t61s7),
        (F.S5A_PLATE[1], 74, "condb", MUTE, t61s7 + 0.2),
        (F.S5A_PLATE[2].split(" · ")[0], 92, "head", INK, t62t),
        (" · ".join(F.S5A_PLATE[2].split(" · ")[1].split(", ")), 76, "condb", INK, t62p),
        (F.S5A_PLATE[3].split(" · ")[0], 92, "head", INK, t62r)], pad=56, gap=1.16, qmark=True, rot=0.4))
    plate_bot = PY_ + PH / 2 + 26 + PW / 2 * 0.007                 # the plate's rolled edge, its 0.4° tilt
    PHX, PHY, PHW = x + 1040, y + 535, 1500
    ph_h = PHW * 979 / 2496 * (1 + 0.07)                             # P01's crop aspect, the print's border
    photo_top = PHY - ph_h / 2 - PHW / 2 * 0.009                     # its 0.5° tilt
    add(StampMark(F.S5A_STAMP, PX_, (plate_bot + photo_top) / 2, 80, t62d - 0.05, rot=-0.8))
    # Nirma's own timeline on a RECREATION card; the photograph (P01) of a desert soda ash works, its credit on a small tag
    card(x - 980, y + 135, 1700, F.S5A_Q, 80, tA + 0.1, F.S5A_CARD_HEAD, F.S5A_CARD_FOOT, (("Searles", t61sv), ("natural", t62n)),
         -0.4)
    add(Print("P01", PHX, PHY, PHW, rot=0.5, t_in=tA + 0.2, pin=False, sfx=False))
    add(Tag(PHX + PHW / 2 - 1180, PHY - PHW / 2 / 2.55 + 14, 1150, tA + 0.3, [
        (tg[2], 74, INK, tA + 0.3), (tg[3].replace(" · 22 MAY", ", 22 MAY"), 74, MUTE, tA + 0.3)], rot=0.8))
    hold(L(61) + 0.40, E(61) - 0.10, x - 30, y, light=(x - 500, y - 330))
    hold(L(62) + 0.30, E(62) - 0.10, x + 30, y + 5, light=(x + 700, y + 150))

    # ======================================================================== 5B · THE SHARES · DATES ONLY (63)
    x, y = ctx.st(5, 1)
    tB = L(63) - 0.8
    paint_(F.S5B_HEAD, x - 1760, y - 690, 104, tB, lit_t=L(63) + 0.1, ghost=True, font="head")
    t63t, t63d, t63p = W(63, "twelve"), W(63, "delisted"), W(63, "private")
    FXf = x - 620
    add(FileFolderLand(FXf, y - 80, 2100, 880, tB, F.S5B_FILE_HEAD, [
        (F.S5B_FILE[0], 96, "head", INK, None),
        (F.S5B_FILE[1], 96, "head", INK, t63d - 0.1),
        (F.S5B_FILE[2], 130, "fig", ACC, t63t)], rot=-0.5, gap=1.36))
    add(StampMark(F.S5B_STAMP, FXf + 120, y + 250, 96, t63d - 0.05, rot=-4.0))
    txt(F.S5B_SRC, x - 1670, y + 640, 76, tB, rgb=MUTE)
    for k_, word in enumerate(F.S5B_PRIVATE):                # laid out ghost-pale on the salt, sprayed rose on "private"
        paint_(word, x + 1250, y - 150 + 210 * k_, 170, tB, ghost=True, lit_t=t63p + 20.0, font="display", align="center",
               t_out=t63p - 0.05 + 0.15 * k_)
        add(Stencil(word, x + 1250, y - 150 + 210 * k_, 170, t63p - 0.05 + 0.15 * k_))
    hold(L(63) + 0.30, E(63) - 0.10, x, y + 5, light=(x - 200, y))

    # ======================================================================== 5C · CEMENT · 2014 – 2021 (64-67): separate panels
    x, y = ctx.st(5, 2)
    tC = L(64) - 0.8
    paint_(F.S5C_HEAD, x - 1830, y - 690, 104, tC, lit_t=L(64) + 0.1, ghost=True, font="head")
    t64y, t64c, t64n, t64t, t64m = W(64, "fourteen"), W(64, "cement"), W(64, "Nimbol"), W(64, "three"), W(64, "million")
    t65y, t65l, t65e = W(65, "sixteen"), W(65, "Lafarge's"), W(65, "eleven")
    t66e, t66f, t66n, t66a = W(66, "enterprise"), W(66, "four"), W(66, "nine"), W(66, "average")
    t67r, t67n, t67h, t67f, t67l = W(67, "Renamed"), W(67, "Nuvoco"), W(67, "held"), W(67, "founder's"), W(67, "listed")
    txt(F.S5C_UNIT, x + 1830, y - 690, 76, t64m, rgb=INK, align="right")
    CWc, CHc, CYc = 1120, 900, y - 170
    C1, C2, C3 = x - 1270, x - 20, x + 1230
    # panel 1: Nimbol, 2014 (2.3 bags); panel 2: Lafarge India, 2016 (11 bags): each its own panel, never one axis
    add(TinPlate(C1, CYc, CWc, CHc, tC, [
        (F.S5C_NIMBOL[0], 130, "fig", ACC, t64t),
        (F.S5C_NIMBOL[1], 88, "head", INK, t64n),
        (F.S5C_NIMBOL[2], 78, "condb", INK, t64c)], pad=90, gap=1.22, top=40, qmark=True, rot=-0.4))
    add(CementBags(C1 - 130, CYc + 170, F.CEMENT["nimbol_mmtpa"], tC, t64t + 0.1, cols=9, bw=110, bh=140, px=130, py=160, z=41))
    txt(F.S5C_NIMBOL[3].replace(", 2021", "").replace("CONSTRUCTION WORLD, 2026", "CW, OCT 2026"), C1, CYc + CHc / 2 - 60,
        74, tC, align="center")
    sites = F.S5C_LAFARGE[2].split(" + ")
    add(TinPlate(C2, CYc, CWc, CHc, tC, [
        (F.S5C_LAFARGE[0], 130, "fig", ACC, t65e),
        (F.S5C_LAFARGE[1], 88, "head", INK, t65l),
        (sites[0] + " +", 78, "condb", INK, t65l + 0.3),
        (sites[1], 78, "condb", INK, t65l + 0.3)], pad=90, gap=1.18, top=40, qmark=True, rot=0.3))
    add(CementBags(C2 - 325, CYc + 95, F.CEMENT["lafarge_mtpa"], tC, t65e + 0.1, cols=6, bw=100, bh=120, px=130, py=140,
                   step=0.04, z=41))
    txt(F.S5C_LAFARGE[3], C2, CYc + CHc / 2 - 60, 74, tC, align="center")
    # panel 3: the same company, renamed; its owner; listed 23 AUG 2021 (a DATE only), stamped on "listed"
    nv = F.S5C_NUVOCO
    add(TinPlate(C3, CYc, CWc, CHc, tC, [
        (nv[0].split(" · ")[0], 92, "head", INK, t67n),
        (nv[0].split(" · ")[1], 80, "condb", INK, t67n + 0.2),
        (nv[1], 80, "condb", INK, t67h),
        (nv[2].split(" · ")[0], 78, "condb", INK, t67f),
        (nv[2].split(" · ")[1] + " · " + nv[3], 74, "condb", MUTE, t67f + 0.2)], pad=80, gap=1.24, top=60, qmark=True, rot=-0.4))
    add(StampMark(F.S5C_LISTED, C3, CYc + 225, 88, t67l - 0.05, rot=-3.0))
    txt(F.S5C_LISTED_SRC.split(" · ")[0], C3, CYc + CHc / 2 - 60, 74, t67l + 0.2, align="center")
    add(Arrow((C2 + CWc / 2 + 10, CYc - 250), (C3 - CWc / 2 - 10, CYc - 250), t67r, dur=0.35, width=14, head=50, rgb=ACC))
    # line 66: the enterprise value, converted at the 2016 average rate (COMPUTED); two plates joined by ≈
    BYc, BH = y + 590, 320
    ev = F.S5C_EV
    EVX, RSX, BW_ = x - 80, x + 1230, 1200
    add(TinPlate(EVX, BYc, BW_, BH, tC, [
        (ev[0], 110, "fig", ACC, t66f),
        (ev[4].split(" · ")[0], 76, "condb", INK, t66e),
        (ev[4].split(" · ")[1] + ", 11 JUL 2016", 74, "condb", MUTE, t66e + 0.2)], pad=80, gap=1.18, qmark=True, rot=0.3))
    add(TinPlate(RSX, BYc, BW_, BH, tC, [
        (ev[1], 110, "fig", ACC, t66n),
        (ev[2], 76, "condb", INK, t66a),
        (ev[3], 76, "condb", ACC, t66a + 0.15)], pad=70, gap=1.18, qmark=True, rot=-0.3))
    add(Arrow((EVX + BW_ / 2 + 14, BYc), (RSX - BW_ / 2 - 14, BYc), t66n - 0.1, dur=0.3, width=14, head=40, rgb=ACC))
    # the unit, with one bag (where it is first used)
    add(CementBags(C1 - 440, BYc, 1.0, tC, tC + 0.1, cols=1, bw=150, bh=190))
    txt(F.S5C_UNIT.split(" · ")[0], C1 - 320, BYc - 20, 84, tC, rgb=INK, font="head")
    txt(F.S5C_UNIT.split(" · ")[1].replace("MILLION TONNES EACH YEAR", "MILLION TONNES"), C1 - 320, BYc + 62, 76, tC, rgb=MUTE)
    txt("EACH YEAR", C1 - 320, BYc + 140, 76, tC, rgb=MUTE)
    hold(L(64) + 0.35, E(64) - 0.10, x - 30, y, light=(C1, CYc))
    hold(L(65) + 0.30, E(65) - 0.10, x - 10, y + 5, light=(C2, CYc))
    hold(L(66) + 0.30, E(66) - 0.10, x + 10, y + 10, light=(x + 600, BYc))
    hold(L(67) + 0.30, E(67) - 0.10, x + 30, y + 5, light=(C3, CYc))

    # ======================================================================== 5D · PHARMA, 2024 · CEMENT, FY2025-26 (68-69)
    x, y = ctx.st(5, 3)
    tD = L(68) - 0.8
    paint_(F.S5D_HEAD, x - 1830, y - 690, 104, tD, lit_t=L(68) + 0.1, ghost=True, font="head")
    t68y, t68n, t68c, t68p = W(68, "twenty-four"), W(68, "Nirma"), W(68, "control"), W(68, "pharmaceutical")
    t69t, t69c, t69p, t69m = W(69, "twenty-seven"), W(69, "cement"), W(69, "capacity"), W(69, "March")
    ph = F.S5D_PHARMA
    RX, RY, RR = x - 1390, y - 200, 280
    add(StakeRing(RX, RY, RR, F.ALIVUS["stake_pct"] / 100, tD, t68c - 0.1, width=80, dur=0.6))
    land(RX, RY + 38, 100, ph[0], t68c, q_from=tD, rgb=ACC, align="center")
    txt(ph[6], RX, RY + RR + 150, 78, t68c + 0.2, rgb=INK, align="center")
    add(TinPlate(x - 450, y - 170, 1060, 780, tD, [
        (ph[4], 88, "head", INK, t68p),
        (ph[2], 80, "condb", INK, t68n),
        (ph[3].rsplit(" LIFE", 1)[0], 74, "condb", MUTE, t68n + 0.15),
        ("LIFE" + ph[3].rsplit(" LIFE", 1)[1], 74, "condb", MUTE, t68n + 0.15),
        (ph[1], 80, "condb", ACC, t68y),
        (ph[5], 74, "condb", MUTE, t68y + 0.2)], pad=70, gap=1.26, qmark=True, rot=0.4))
    for k in range(4):                                       # generic drums (ingredients): a picture, no product, no brand
        add(Drum(x - 1620 + 300 * k, y + 450, 105, t68p - 0.1 + 0.12 * k))
    txt(F.S5D_DRUMS, x - 1725, y + 660, 76, t68p + 0.4, rgb=MUTE)
    # the third cement panel (separate, labelled, dated): Nuvoco FY2025-26, 27 bags set down on "twenty-seven"
    nu = F.S5D_NUVOCO
    NX, NW, NH = x + 1000, 1620, 1120
    NY = y - 80
    add(TinPlate(NX, NY, NW, NH, tD, [
        (nu[0], 150, "fig", ACC, t69t),
        (nu[1], 88, "head", INK, t69c),
        (nu[2], 76, "condb", INK, t69m),
        (nu[3], 74, "condb", MUTE, t69p)], pad=90, gap=1.18, top=40, qmark=True, rot=-0.3))
    add(CementBags(NX - 4 * 130, NY + 100, F.CEMENT["capacity_mmtpa"]["FY2025-26"], tD, t69t + 0.05, cols=9, bw=100, bh=126,
                   px=130, py=148, step=0.03, z=41))
    txt(nu[4] + " · " + F.S5C_UNIT.split(" · ")[0], NX, NY + NH / 2 + 110, 76, t69c, rgb=INK, align="center")
    hold(L(68) + 0.30, E(68) - 0.10, x - 30, y, light=(RX + 400, RY))
    hold(L(69) + 0.30, E(69) - 0.10, x + 30, y + 5, light=(NX, NY))

    # ======================================================================== 5E · FY2025-26 · BY BUSINESS (70-74): the payoff
    x, y = ctx.st(5, 4)
    tE = L(70) - 0.8
    paint_(F.S5E_HEAD, x - 1830, y - 690, 104, tE, lit_t=L(70) + 0.1, ghost=True, font="head")
    t70a, t70r, t70s = W(70, "annual"), W(70, "report"), W(70, "twenty-six")
    t71g, t71t = W(71, "group's"), W(71, "twelve")
    t72i, t72s, t72c = W(72, "Indian"), W(72, "seven"), W(72, "crore")
    t73s, t73t, t73p, t73f, t73r = W(73, "Soda"), W(73, "twenty"), W(73, "Soaps"), W(73, "forty-six"), W(73, "rupees", nth=1)
    t74o, t74p = W(74, "overtaken"), W(74, "powder")
    LX0, LW = x - 1830, 1480
    LXc = LX0 + LW / 2
    # the report: a plain file (no logo, no cover art), typed on as line 70 names it
    add(FileFolderLand(LXc, y - 470, LW, 330, tE, F.S5E_REPORT[0], [
        (F.S5E_REPORT[2], 84, "condb", INK, t70s)], rot=-0.4, gap=1.30))
    # the two totals, labelled CONSOLIDATED / STANDALONE and dated, every time
    add(TinPlate(LXc, y - 20, LW, 440, tE, [
        (F.S5E_CONSO[0], 120, "fig", INK, t71t),
        (F.S5E_CONSO_ROW, 80, "head", INK, t71g),
        (F.S5E_CONSO[2], 76, "condb", INK, t71g + 0.15),
        (F.S5E_SRC_ROW, 74, "condb", MUTE, t71g + 0.3)], pad=80, gap=1.20, qmark=True, rot=0.3))
    add(TinPlate(LXc, y + 480, LW, 440, tE, [
        (F.S5E_STAND[0], 120, "fig", ACC, t72s),
        (F.S5E_STAND_ROW, 80, "head", INK, t72i),
        (F.S5E_STAND[2] + " " + F.S5E_PANS_LAB.split(" · ")[0], 76, "condb", INK, t72c),
        (F.S5E_SRC_ROW, 74, "condb", MUTE, t72i + 0.3)], pad=80, gap=1.20, qmark=True, rot=-0.3))
    # THE PAN UNIT: 71 pans (the last one 91% full), column by column (4 pans deep): each business a band, true to scale
    GX, GY, GDEEP, GS, GP = x - 150, y - 585, 4, 92, 110
    segs = F.S5E_SEGS
    fills = [(segs[0][2], WHITE_P, t73s, t73t - t73s), (segs[1][2], KRAFT_P, t73p, t73f - t73p),
             (segs[2][2], LAB_P, t73r - 0.45, 0.30), (segs[3][2], CAUS_P, t73r - 0.15, 0.22),
             (segs[4][2], SALT_P, t73r + 0.07, 0.18), (segs[5][2], OTHER_P, t73r + 0.25, 0.16)]
    grid = add(PanGrid(GX, GY, F.S5E_PANS, GDEEP, GS, GP, tE, t72s - 0.2, fills, ring=[(0, t74o)], by="cols"))
    add(Stencil(F.S5E_UNIT, GX, GY - 30, 84, t72s + 0.25, font="head", align="left"))
    ly = grid.box()[3] + 125
    rows = [(F.S5E_SODA, 96, "head", ACC, t73t, WHITE_P), (F.S5E_SD, 96, "head", INK, t73f, KRAFT_P),
            (F.S5E_REST, 80, "condb", INK, t73r + 0.3, None)]
    for (s_, size, font, rgb, tt, sw) in rows:
        if sw is not None:
            add(PanGrid(GX, ly - size * 0.66, 1.0, 1, 64, 64, tt - 0.1, tt - 0.1, [(1.0, sw, tt - 0.05, 0.01)]))
            land(GX + 125, ly, size, s_, tt, rgb=rgb, font=font)
        else:                                                # one swatch per business, the colour of its pans
            sx_ = GX
            for piece, sw_ in zip(s_.split(" · "), (LAB_P, CAUS_P, SALT_P, OTHER_P)):
                add(PanGrid(sx_, ly - 74 * 0.62, 1.0, 1, 48, 48, tt - 0.1, tt - 0.1, [(1.0, sw_, tt - 0.05, 0.01)]))
                txt(piece, sx_ + 86, ly, 74, tt, rgb=rgb, font=font)
                sx_ += 86 + tw(piece, 74, font) + 44
            assert sx_ - 44 < x + 1830, sx_
        ly += size * 1.22
    txt(F.S5E_NOTE.split(" · ANNUAL")[0], GX, ly, 74, t73r + 0.45, rgb=MUTE)
    # line 74: the powder heap is there; the soda ash heap grows past it on "overtaken" (heap AREAS to scale)
    o1, o2 = F.S5E_OVER2
    add(Stencil(o1 + " " + o2, GX, ly + 125, 92, t74o + 0.15, font="head", align="left"))
    rs_ = 175
    rp_ = rs_ * (F.FY26["soaps_detergents"] / F.FY26["soda_ash"]) ** 0.5
    HYh = y + 625
    add(TintHeap(GX + 180, HYh, rs_, t74o - 0.3, grow_t=t74o - 0.05, dur=0.7, rgb=WHITE_P))
    add(TintHeap(GX + 560, HYh + 14, rp_, L(74) - 0.1, grow_t=L(74) - 0.1, dur=0.4, rgb=KRAFT_P))
    sub = F.S5E_OVER_SUB.split(" · ")
    txt(sub[0], GX + 800, HYh - 45, 88, t74p - 0.1, rgb=ACC, font="head")
    txt(sub[1] + " · " + sub[2], GX + 800, HYh + 40, 76, t74p, rgb=INK)
    txt(F.S5E_HEAPS[2], GX + 800, HYh + 120, 74, t74p + 0.1, rgb=MUTE)
    # the camera: pushed in on the report and the consolidated plate (lines 70-71), pulls back on line 72 as the pans are dug
    ctx.frame(L(70) + 0.35, LXc + 300, y + 125, zoom=1.12, strength=0.14, light=(LXc, y - 250))
    ctx.frame(E(70) - 0.10, LXc + 304, y + 127, zoom=1.126, strength=0.14, light=(LXc, y - 250))
    ctx.frame(L(71) + 0.25, LXc + 306, y + 128, zoom=1.128, strength=0.14, light=(LXc, y))
    ctx.frame(E(71) - 0.05, LXc + 310, y + 130, zoom=1.132, strength=0.14, light=(LXc, y))
    ctx.frame(t72s - 0.10, x, y, zoom=Z, strength=0.16, light=(x + 400, y - 300))
    ctx.frame(E(72) - 0.10, x + 4, y + 3, zoom=Z + 0.003, strength=0.16, light=(x + 700, y - 300))
    hold(L(73) + 0.25, E(73) - 0.05, x + 10, y + 5, light=(x + 700, y - 200))
    hold(L(74) + 0.10, E(74) + 0.02, x + 20, y + 10, light=(x + 700, y + 400))

    # ======================================================================== 5F · ANSWER C (75)
    x, y = ctx.st(5, 5)
    tF = L(75) - 1.2
    paint_(F.S5F_HEAD, x - 1760, y - 690, 104, tF, lit_t=L(75) - 0.3, ghost=True, font="head")
    t75c = W(75, "cheap")
    t_ans = L(75) - 0.2
    AX, AW = x - 830, 1880
    pC = add(TinPlate(AX, y - 30, AW, 1040, tF, [
        (F.S5F_C[0], 200, "display", ACC, tF),
        (F.S5F_C[1], 104, "head", INK, tF),
        (F.S5F_C[2], 96, "head", ACC, t_ans),
        (F.S5F_C[3], 84, "condb", INK, t_ans + 0.25)], pad=120, gap=1.24, pale=False, rot=-0.5))
    add(TickMark(AX - AW / 2 + 120 + tw(F.S5F_C[2], 96, "head") + 80, pC.row_y(res, 2) - 4, 110, t_ans + 0.12))
    add(Flash(AX, y - 30, AW + 60, 1100, t_ans, shake=False, flash=0.10, sfx=False))
    letter, q1, q2, ans = F.LOOPS["D"]
    DXp = x + 1090
    add(TinPlate(DXp, y - 30, 1300, 1040, tF, [
        (letter, 200, "display", ACC, t75c - 0.1),
        (q1, 100, "head", INK, t75c - 0.1),
        (q2, 100, "head", INK, t75c - 0.1),
        (ans, 78, "condb", MUTE, t75c + 0.15)], pad=110, gap=1.22, rot=0.8))
    add(Flash(DXp, y - 30, 1360, 1100, t75c - 0.15, shake=False, flash=0.08, sfx=False))
    t75e = E(75)
    nw = tw(F.S5F_NEXT, 84, "head")
    txt(F.S5F_NEXT, x + 1500 - nw, y + 700, 84, t75e - 0.95, rgb=ACC, font="head")
    add(Arrow((x + 1540, y + 672), (x + 1820, y + 672), t75e - 0.65, dur=0.35, width=16, head=60, rgb=ACC))
    ctx.frame(L(75) - 0.15, x + 20, y + 10, zoom=Z, strength=0.18, light=(x - 600, y))
    ctx.frame(E(75) - 0.15, x + 26, y + 13, zoom=Z + 0.005, strength=0.18, light=(x - 600, y))
    add(Veil(ctx.board, x - 1900, y - 860, x + 1900, y + 840, E(75) + 0.1, strength=0.30))
