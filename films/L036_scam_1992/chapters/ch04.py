"""Chapter 4  IV · THE BREAK  (lines 56-72: the RBI's enquiries since January 1992, the request to SBI on 2 April 1992 and
only January's statement; SBI's ₹649 crore hole, the ₹623 crore paid back and the ₹489.75 crore of it traced to seven
cheques of the National Housing Bank: one hole filled by opening another; the committee's musical chairs; the report of
23 April 1992 and the committee a week later; the fall (RBI monthly averages, about −47%); the honest scale (the problem
exposure about 1% of market value), IIM Ahmedabad's 1992 view ATTRIBUTED, and line 71 said plainly).
Roof 4 (y = 14,400), running RIGHT -> LEFT: stations 4A..4F at x = 27,000, 21,600 ... 0 (ctx.st(4, k), k = 0..5).

CARE (STATE.md): the committee's numbers are PROBLEM EXPOSURE; institutions only as the reports named them, dated (SBI, the
National Housing Bank); "musical chairs" is THE COMMITTEE'S IMAGE (a RECREATION page quotes it); the 23 Apr 1992 report is
the same plain dated card as 1A; the crash honestly (monthly averages, one scale, IIMA's view as theirs); no person named.

Stations (all laid out on arrival; things light on their words):
    A k=0  lines 56-58  SBI'S BOOKS · APRIL 1992: a painted month strip JAN-APR 1992; the blue RBI ENQUIRIES SINCE JAN 1992
                        arrow draws along it on "January"; a pin at 2 APR with the tag 2 APR 1992 / THE REQUEST TO SBI on
                        "second"; 3F's SBI strongbox and three statement slots (JAN / FEB / MAR 1992, dashed, "?"): only the
                        JAN sheet is laid in on "January's" (ringed; ONLY JANUARY'S STATEMENT).
    B k=1  lines 59-62  SBI'S HOLE: SBI's bay with 6.49 dashed bucket slots (THE UNIT); ₹649 CRORE SHORT lands on "six";
                        6.23 buckets pour in on "six hundred twenty-three" (≈ ₹623 CRORE PAID BACK · ₹622.72 CRORE · 13-24 APR
                        1992); on "four hundred ninety" 4.90 of them are ringed and ₹489.75 CRORE lands; on "traced" a pipe
                        draws on from the other bay and seven numbered cheque slips ride it (TRACED TO SEVEN NHB CHEQUES); the
                        bay's stencil NHB lights on "National"; on "opening" NHB's 4.90 buckets drain: the hole has moved.
    C k=2  lines 63-64  MUSICAL CHAIRS · THE COMMITTEE'S IMAGE: its sentence on a RECREATION page (final report, an excerpt;
                        highlighted on "musical", "moved", "detected"); a ring of six tanks on a pipe loop (EACH TANK = A BANK
                        · NO REAL BANK), one of them empty: the hole hops from tank to tank faster and faster from "musical"
                        and stops on "stopped" (ringed: CAUGHT HERE).
    D k=3  line 65      APRIL 1992: a strip of day cells 23-30; cell 23 and the plain dated card A TIMES OF INDIA REPORT / 23
                        APR 1992 / A SHORTFALL AT SBI on "April"; on "week" the cells fill to 30, 7 DAYS, and the tag RBI
                        COMMITTEE SET UP / 30 APR 1992 on "later".
    E k=4  lines 66-67  1A's TUBE (a callback, RBI monthly averages): water to the Apr 1992 peak (4,131 · APR 1992), running on
                        down the tube from "fell" to Jul 1993 on "forty-seven" (2,190 · JUL 1993); a dashed peak level and a
                        drop arrow; ≈ −47% / SENSEX MONTHLY AVERAGE / APR 1992 TO JUL 1993 · RBI; P02 Dalal Street pinned (A
                        LATER PHOTO (NOT 1992) · PHOTO: NIYANTHA · CC BY 2.0).
    F k=5  lines 68-72  THE HONEST SCALE (the chapter's camera move): arrives PUSHED IN on a tiny cluster of 35.43 buckets
                        (> ₹3,500 CRORE · PROBLEM EXPOSURE · JUL 1992 on "three thousand") beside 3C's field of ≈ 3,234 (BSE
                        market value, end-Mar 1992, the same pitch) and pulls back on "rupees" to show the whole field: ≈ 1%
                        (COMPUTED) lands on "one"; THEIR VIEW · IIM AHMEDABAD WORKING PAPER · 1 SEP 1992 on "Ahmedabad", the
                        cluster ringed on "alone"; “TAINTED” SHARES · PANIC, IN THEIR VIEW · ORDINANCE OF 6 JUN 1992 on
                        "tainted"; ORDINARY INVESTORS: NOT AT FAULT painted on "done"; NEXT: V · WHAT WAS FOUND and the arrow
                        out LEFT.
Every number comes from ctx.F (facts.py; the stage-3 block for the new ones). Facts land at once (Land, lit tags, Paint lit on
the word). Nothing here may be added after E(72) + 0.4; scene.py adds the turn (U4, J5) and builds the stream from ctx.hop().
"""
from kit import Txt
from engine import Print

from items import (ACCENT_LT, CMUTE, CREAM, INK, Arrow, Bracket, BucketField, ChairsRing, DayStrip, Paint, PaperSlot, Pins,
                   Ping, PipeRun, RecPage, Ring, Rule, SensexTube, SlipTrain, SlotBuckets, StrongBox, Tag, Veil, wrap_words)

BAY = (236, 230, 210)
STRING = (228, 222, 206)


def bay(add, x, ytop, ybot, w, t, label=None, lsize=88, lit_t=None):
    """a painted bay outline (open at the bottom); its label stencilled inside the top (lit on lit_t if given)"""
    add(Rule((x - w / 2, ytop), (x + w / 2, ytop), t, dur=0.01, width=16, rgb=BAY))
    add(Rule((x - w / 2, ytop), (x - w / 2, ybot), t, dur=0.01, width=16, rgb=BAY))
    add(Rule((x + w / 2, ytop), (x + w / 2, ybot), t, dur=0.01, width=16, rgb=BAY))
    if label:
        ly = ytop + 70 + lsize * 0.7
        if lit_t is None:
            add(Txt(label, x, ly, lsize, t, rgb=CREAM, font="sten", track=0.08))
        else:
            add(Paint(label, x, ly, lsize, lit_t, lit_t=lit_t, rgb=CREAM, font="sten", track=0.08))


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    res = doc.res()
    Z = 0.885

    def hold(t_a, t_b, x, y, z=Z, strength=0.26, light=None, dz=0.012, dx=-30.0):
        """arrive on (x, y) at t_a and drift slowly (LEFT: this roof runs right -> left) until t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light)
        if t_b > t_a + 0.6:
            ctx.frame(t_b, x + dx, y - 10, zoom=z + dz, strength=strength, light=light)

    def lit(text, x, y, size, t, **k):
        """painted type that appears on its word (not readable before it)"""
        return add(Paint(text, x, y, size, t, lit_t=t, **k))

    src6 = F.SRC_JC6.replace("RBI JANAKIRAMAN COMMITTEE", "RBI COMMITTEE")       # "RBI COMMITTEE · FINAL REPORT · 29 APR 1993"

    # ================================================================== 4A  lines 56-58: THE RBI'S QUESTION TO SBI
    x, y = ctx.st(4, 0)
    tin = L(56) - 0.6
    t_jan = W(56, "January") - 0.05
    t_apr = W(57, "second") - 0.05
    t_only = W(58, "January's") - 0.05
    add(Txt(F.S4_HEAD_A, x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S4_SRC_A, x + 1700, y - 640, 80, tin, rgb=CMUTE, align="right", track=0.04))
    # the month strip, 1992 (painted)
    sy = y - 330
    mx0, mw = x - 1650, 825.0
    add(Rule((mx0, sy), (mx0 + 4 * mw, sy), tin, dur=0.01, width=10, rgb=BAY))
    for k in range(5):
        add(Rule((mx0 + k * mw, sy - 30), (mx0 + k * mw, sy + 30), tin, dur=0.01, width=8, rgb=BAY))
    for k, mlab in enumerate(F.S4_MONTH_STRIP):
        add(Txt(mlab + (" 1992" if k == 0 else ""), mx0 + (k + 0.5) * mw, sy + 105, 84, tin, rgb=CMUTE, font="sten",
                track=0.08))
    # the RBI's enquiries since January (a blue arrow along the strip)
    add(Arrow((mx0 + 10, sy - 70), (mx0 + 4 * mw - 10, sy - 70), t_jan, dur=1.3, width=18, head=70, rgb=ACCENT_LT))
    lit(F.S4_ENQ_S, mx0, sy - 120, 96, t_jan, rgb=ACCENT_LT, align="left", track=0.05)
    # 2 April: a pin on the strip and the dated tag
    xa = mx0 + 3 * mw + mw * 1.5 / 30
    add(Ring(xa, sy, 34, t_apr - 0.05, width=12, dur=0.2))
    add(Ping(xa, sy, t_apr + 0.05, r=110))
    add(Rule((xa, sy + 36), (x + 970, y - 60), t_apr - 0.1, dur=0.25, width=8, rgb=STRING))
    add(Tag(x + 930, y - 60, 820, 240, t_apr - 0.15, t_apr, F.S3_ASK_D, [F.S4_ASK_S.split(" · ")[1]], size=130, sub_size=86,
            title_font="fig", title_early=False, string=False))
    # SBI's strongbox (3F) and three statement slots: only January's comes back
    add(StrongBox([(tin, x - 1050, y + 360)], tin, w=700, h=420, label="SBI"))
    sxs = (x - 200, x + 360, x + 920)
    for k, (sx_, mlab) in enumerate(zip(sxs, F.S4_MONTHS)):
        add(PaperSlot(sx_, y + 380, 500, 560, tin, t_only if k == 0 else None, mlab, sfx=(k == 0)))
    add(Ring(sxs[0], y + 380, 350, t_only + 0.25, width=12, ry=330))
    lit(F.S4_ONLY_S, sxs[0] - 250, y + 40, 96, t_only, rgb=ACCENT_LT, align="left", track=0.04)
    hold(L(56) + 0.5, E(57), x, y + 20, strength=0.24, dz=0.010)
    hold(L(58) + 0.05, E(58), x - 20, y + 40, z=0.895, strength=0.24, dz=0.004)
    ctx.hop(4, 0, L(56) + 0.4)

    # ================================================================== 4B  lines 59-62: SBI'S HOLE, PAID BACK, NHB'S CHEQUES
    x, y = ctx.st(4, 1)
    tin = L(59) - 0.6
    t_649 = W(59, "six") - 0.05
    t_623 = W(60, "six") - 0.05
    t_490 = W(61, "four") - 0.05
    t_tr = W(61, "traced") - 0.05
    t_nhb = W(61, "National") - 0.05
    t_open = W(62, "opening") - 0.05
    add(Txt(F.S4_HEAD_B, x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(src6, x + 1600, y - 640, 80, tin, rgb=CMUTE, align="right", track=0.04))
    r_, g_ = 100, 30
    # SBI's bay: 6.49 bucket slots, dashed (the hole); 6.23 poured back; 4.90 of them ringed (traced to NHB)
    sbx = x - 950
    bay(add, sbx, y - 380, y + 330, 1300, tin, "SBI")
    add(SlotBuckets(sbx - (4 * 2 * r_ + 3 * g_) / 2 + r_, y - 80, F.S4_SHORT_B, tin,
                    level=[(tin, 0.0), (t_623, 0.0), (t_623 + 1.3, F.S4_REPAID_B)], r=r_, cols=4, gap=g_,
                    marks=(t_490 + 0.05, F.S4_NHB_B)))
    add(Ping(sbx, y + 30, t_649 + 0.05, r=160))
    add(ctx.Land(x - 1600, y + 450, 130, F.SBI_SHORTFALL_CRORE, t_649, prefix="₹", suffix=" CRORE SHORT", rgb=ACCENT_LT,
                 font="fig", align="left", spin_from=tin))
    lit(F.S4_REPAID_S, x - 1600, y + 555, 96, t_623, rgb=ACCENT_LT, align="left", track=0.03)
    lit(F.S4_REPAID_SUB, x - 1600, y + 645, 80, t_623, rgb=CMUTE, align="left", track=0.04)
    # the other bay (NHB): 4.90 buckets; its stencil lights on "National"; they drain on "opening" (another hole)
    nbx = x + 1100
    bay(add, nbx, y - 380, y + 330, 1100, tin, "NHB", lit_t=t_nhb)
    add(SlotBuckets(nbx - (3 * 2 * r_ + 2 * g_) / 2 + r_, y - 80, F.S4_NHB_B, tin,
                    level=[(tin, F.S4_NHB_B), (t_open, F.S4_NHB_B), (t_open + 1.0, 0.0)], r=r_, cols=3, gap=g_))
    lit("NATIONAL HOUSING BANK (NHB)", nbx, y + 450, 88, E(61) + 0.1, rgb=CREAM, align="center", track=0.05)
    add(Ping(nbx, y + 35, t_open + 0.4, r=170))
    # the pipe from NHB's bay to SBI's, drawn on "traced", and the seven cheques riding it
    add(PipeRun([(nbx - 400, y - 250), (sbx + 520, y - 250)], tin, width=56, rim=16, draw_t=t_tr, draw_dur=0.7,
                t_flow=t_tr + 0.2, dur=0.9))
    add(SlipTrain((nbx - 420, y - 250), x - 180, y - 345, 100, F.S4_CHEQUES, t_tr, t_tr + 0.15, dur=0.9, w=88, h=60))
    add(ctx.Land(x + 120, y - 520, 120, F.NHB_FUNDED_CRORE, t_490, decimals=2, prefix="₹", suffix=" CRORE", rgb=ACCENT_LT,
                 font="fig", align="center", spin_from=t_490 - 0.35))
    lit(F.S4_NHB_SUB, x + 120, y - 435, 84, t_tr + 0.3, rgb=CREAM, align="center", track=0.04)
    hold(L(59) + 0.4, E(60), x - 200, y + 20, strength=0.24, dz=0.008, light=(x - 700, y))
    ctx.frame(L(61) + 0.25, x - 60, y + 10, zoom=0.885, strength=0.24, light=(x, y - 100))
    hold(t_tr + 0.3, E(62), x + 20, y + 10, strength=0.24, dz=0.010, light=(x + 200, y))
    ctx.hop(4, 1, L(59) + 0.3)

    # ================================================================== 4C  lines 63-64: MUSICAL CHAIRS (the committee's image)
    x, y = ctx.st(4, 2)
    tin = L(63) - 0.6
    t_mus = W(63, "musical") - 0.05
    t_mov = W(64, "moved") - 0.05
    t_det = W(64, "detected") - 0.05
    t_stop = W(64, "stopped") - 0.02
    pw, sz = 1700, 80
    lines = wrap_words(res, F.S4_CHAIRS_QUOTE, sz, pw * 0.84, "mono")
    i_mus = next(i for i, s in enumerate(lines) if "musical" in s)
    i_tr = next(i for i, s in enumerate(lines) if "transferred" in s)
    i_det = next(i for i, s in enumerate(lines) if "detected" in s)
    hi = {i_mus: t_mus, i_tr: t_mov, i_det: t_det}
    for i in range(i_tr + 1, i_det):
        hi.setdefault(i, t_mov + 0.25 * (i - i_tr))
    for i in range(i_det + 1, len(lines)):
        hi.setdefault(i, t_det + 0.3 * (i - i_det))
    add(RecPage(x - 850, y - 30, pw, 1230, tin, lines, size=sz, header="JANAKIRAMAN COMMITTEE REPORT",
                footer="RECREATION · EXCERPT · 29 APR 1993", hi=sorted(hi.items()), at=0, rows=9, rot=-0.8, hsize=84,
                lead=1.45))
    rcx, rcy = x + 960, y + 20
    add(ChairsRing(rcx, rcy, 600, 420, 6, tin, t_mus, t_stop, stop_k=0, tank_r=125, hops=11))
    lit(F.S4_CHAIRS_TAG, rcx, y - 640, 90, t_mus, rgb=CREAM, align="center", track=0.05)
    add(Txt(F.S4_CHAIRS_NOTE, rcx, y + 700, 80, tin, rgb=CMUTE, align="center", track=0.05))
    add(Ring(rcx, rcy + 420, 185, t_stop + 0.1, width=14))
    add(Ping(rcx, rcy + 420, t_stop + 0.05, r=150))
    lit(F.S4_CAUGHT_S, rcx + 230, rcy + 470, 90, t_stop + 0.15, rgb=ACCENT_LT, align="left", track=0.06)
    hold(L(63) + 0.35, E(64) - 0.05, x + 10, y + 20, strength=0.24, dz=0.010)
    ctx.hop(4, 2, L(63) + 0.25)

    # ================================================================== 4D  line 65: THE REPORT, THEN THE COMMITTEE (a week)
    x, y = ctx.st(4, 3)
    tin = L(65) - 0.6
    t_23 = W(65, "April") - 0.05
    t_wk = W(65, "week") - 0.05
    t_lat = W(65, "later") - 0.05
    add(Txt("APRIL 1992", x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S4_SRC_A, x + 1700, y - 640, 80, tin, rgb=CMUTE, align="right", track=0.04))
    cx0, cw = x - 1500, 375.0
    add(DayStrip(cx0, cx0 + cw, y - 60, 1, tin, t_23, t_23 + 0.01))
    add(DayStrip(cx0 + cw, cx0 + 8 * cw, y - 60, 7, tin, t_wk, t_wk + 0.45))
    for k, d in enumerate(F.S4_DAYS):
        add(Txt(str(d), cx0 + (k + 0.5) * cw, y - 170, 100, tin, rgb=CREAM, font="sten", track=0.02))
    c23, c30 = cx0 + 0.5 * cw, cx0 + 7.5 * cw
    add(Bracket(c23, c30, y - 300, t_wk, tick=50, width=12))
    lit(F.S4_WEEK_S, (c23 + c30) / 2, y - 345, 110, t_wk + 0.1, rgb=ACCENT_LT, font="fig", align="center", track=0.02)
    add(Rule((c23, y - 10), (x - 1610, y + 260), t_23 - 0.1, dur=0.25, width=8, rgb=STRING))
    t1, s1, s2 = F.S4_TOI
    add(Tag(x - 1650, y + 260, 1000, 320, t_23 - 0.15, t_23, t1, [s1, s2], size=88, sub_size=86, title_early=False,
            string=False))
    add(Rule((c30, y - 10), (x + 1560, y + 100), t_lat - 0.1, dur=0.25, width=8, rgb=STRING))
    k1, k2, k3 = F.S4_COMMITTEE_S
    add(Tag(x + 500, y + 260, 1150, 320, t_lat - 0.15, t_lat, k1, [k2, k3], size=96, sub_size=86, title_early=False,
            string=False))
    hold(L(65) + 0.35, E(65) - 0.05, x, y + 30, strength=0.24, dz=0.010)
    ctx.hop(4, 3, L(65) + 0.25)

    # ================================================================== 4E  lines 66-67: THE FALL (1A's tube, monthly averages)
    x, y = ctx.st(4, 4)
    tin = L(66) - 0.6
    t_fell = W(66, "fell") - 0.05
    t_47 = W(67, "forty") - 0.05
    add(Txt("THE SENSEX, MONTHLY AVERAGES", x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.SRC_HBS05.split(" · ")[1], x - 1700, y - 545, 80, tin, rgb=CMUTE, align="left", track=0.04))
    tube = add(SensexTube(x - 1700, y - 430, x + 350, y + 470, F.TUBE_PTS, tin,
                          fills=[(tin, tin + 0.01, 0, F.TUBE_PEAK_I), (t_fell, t_47 + 0.05, F.TUBE_PEAK_I, F.TUBE_END_I)],
                          vmax=5000.0, m0=0, m1=F.TUBE_END_I,
                          x_labels=[(0, "JAN 1991"), (F.TUBE_PEAK_I, "APR 1992"), (F.TUBE_END_I, "JUL 1993")],
                          y_ticks=[1000, 2000, 3000, 4000], width=44))
    (ia, va, sa, da), (ib, vb, sb, db) = F.S4_AVG_TAGS
    pa, pb = tube.xy(ia, va), tube.xy(ib, vb)
    add(Rule(pa, (x - 760, y - 330), tin, dur=0.01, width=8, rgb=STRING))
    add(Tag(x - 1640, y - 380, 880, 230, tin, tin, sa, [da], size=140, sub_size=84, title_font="fig", title_rgb=INK,
            sfx=False, string=False))
    # the peak's level carried across (dashed) and the drop to Jul 1993
    xd = x + 470
    add(Rule((pa[0] + 40, pa[1]), (xd + 40, pa[1]), t_fell, dur=0.6, width=7, rgb=CREAM, dash=(26, 20)))
    add(Arrow((xd, pa[1] + 10), (xd, pb[1] - 10), t_47, dur=0.35, width=14, head=60, rgb=ACCENT_LT))
    add(Rule(pb, (x + 430, y + 160), t_47 - 0.1, dur=0.2, width=8, rgb=STRING))
    add(Tag(x - 450, y + 260, 880, 230, t_47 - 0.15, t_47, sb, [db], size=140, sub_size=84, title_font="fig", title_rgb=INK,
            string=False, title_early=False))
    add(Ping(pb[0], pb[1], t_47 + 0.05, r=110))
    lit(F.S4_FALL_S, x + 570, y + 20, 200, t_47, rgb=ACCENT_LT, font="fig", align="left", track=0.01)
    lit(F.S4_FALL_SUB[0], x + 575, y + 125, 88, t_47, rgb=CREAM, align="left", track=0.04)
    lit(F.S4_FALL_SUB[1], x + 575, y + 215, 80, t_47, rgb=CMUTE, align="left", track=0.04)
    # P02: Dalal Street, a later photo, pinned (no person in the crop)
    pw_ = 620
    ph_ = pw_ * 384 / 461
    pcx, pcy = x + 1410, y - 440
    add(Print("P02", pcx, pcy, pw_, rot=-1.2, t_in=tin, border=0.035, pin=False, sfx=False))
    add(Pins(pcx, pcy - ph_ / 2 - 30, pw_, tin + 0.1, rot=-1.2))
    add(Txt("A LATER PHOTO (NOT 1992)", x + 1040, y - 610, 84, tin, rgb=CREAM, align="right", track=0.04))
    add(Txt("DALAL STREET, MUMBAI", x + 1040, y - 520, 80, tin, rgb=CMUTE, align="right", track=0.04))
    add(Txt("PHOTO: NIYANTHA · CC BY 2.0", x + 1040, y - 435, 80, tin, rgb=CMUTE, align="right", track=0.04))
    hold(L(66) + 0.3, E(67) - 0.05, x, y + 20, strength=0.24, dz=0.010)
    ctx.hop(4, 4, L(66) + 0.2)

    # ================================================================== 4F  lines 68-72: THE HONEST SCALE (push-in, pull-back)
    x, y = ctx.st(4, 5)
    tin = L(68) - 0.6
    t_35 = W(68, "three") - 0.05
    t_back = W(68, "rupees") - 0.05
    t_1 = W(68, "one") - 0.05
    t_mkt = W(68, "market") - 0.05
    t_iima = W(69, "Ahmedabad") - 0.05
    t_alone = W(69, "alone") - 0.05
    t_taint = W(70, "tainted") - 0.05
    t_kind = W(71, "done") - 0.05
    t_next = W(72, "what") - 0.1
    t_arr = W(72, "inquiries") - 0.1
    add(Txt("ONE SCALE · " + F.UNIT_S, x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    # 3C's field (BSE market value, end-Mar 1992: ≈ 3,234 buckets) and, on the same pitch, the exposure's 35.43
    fx0, fyb, pf = x + 1000, y + 640, 16
    add(BucketField(fx0, fyb, F.S3_MCAP92_B, F.S3_FIELD_COLS, pf, tin, tin, tin + 0.01))
    lit(F.S4_MCAP_LAB[0], fx0 - 40, y - 520, 90, t_mkt, rgb=CREAM, align="right", track=0.05)
    lit(F.S4_MCAP_LAB[1], fx0 - 40, y - 430, 80, t_mkt, rgb=CMUTE, align="right", track=0.04)
    cl0 = x + 840
    add(BucketField(cl0, fyb, F.S4_EXPO_B, 6, pf, tin, t_35 + 0.1, t_35 + 0.7))
    bx0, by0, bx1, by1 = cl0 - 16, fyb - 6 * pf - 16, cl0 + 6 * pf + 16, fyb + 16   # a blue frame round the small sum
    for (a_, b_) in (((bx0, by0), (bx1, by0)), ((bx1, by0), (bx1, by1)), ((bx1, by1), (bx0, by1)), ((bx0, by1), (bx0, by0))):
        add(Rule(a_, b_, t_35, dur=0.25, width=6, rgb=ACCENT_LT))
    add(ctx.Land(x + 750, y + 460, 120, 3500, t_35, fmt=lambda v: F.S4_EXPO_GT_S, rgb=ACCENT_LT, font="fig", align="right",
                 spin_from=tin))
    add(Txt(F.S4_EXPO_LAB[0] + " · JUL 1992", x + 750, y + 555, 88, tin, rgb=CREAM, align="right", track=0.05))
    lit(F.S4_EXPO_B_S, x + 750, y + 640, 84, t_35, rgb=CMUTE, align="right", track=0.05)
    # ≈ 1% (computed), on the pull-back
    add(ctx.Land(x - 1700, y - 330, 230, 1, t_1, prefix="≈ ", suffix="%", rgb=ACCENT_LT, font="fig", align="left",
                 spin_from=tin))
    lit(F.S4_PCT_LAB, x - 1220, y - 410, 90, t_1, rgb=CREAM, align="left", track=0.04)
    lit(F.S4_PCT_NOTE, x - 1220, y - 320, 80, t_1, rgb=CMUTE, align="left", track=0.04)
    # IIM Ahmedabad's 1992 view, attributed (two tags), the small sum ringed
    a1, a2, a3 = F.S4_IIMA_TAG
    add(Tag(x - 1700, y - 20, 1200, 330, t_iima - 0.15, t_iima, a1, [a2, a3], size=110, sub_size=84, title_early=False))
    add(Ring(cl0 + 3 * pf, fyb - 3 * pf, 100, t_alone, width=12, dash=(26, 18)))
    b2, b3 = F.S4_TAINTED_SUB
    add(Tag(x - 420, y - 20, 1150, 330, t_taint - 0.15, t_taint, F.S4_TAINTED_S, [b2, b3], size=110, sub_size=84,
            title_early=False))
    # line 71, plainly; then NEXT and the arrow out LEFT
    lit(F.S4_KIND_S, x - 1700, y + 330, 110, t_kind, rgb=CREAM, align="left", track=0.04)
    lit(F.NEXT_V, x - 1700, y + 560, 96, t_next, rgb=CREAM, align="left", track=0.06)
    add(Arrow((x - 950, y + 655), (x - 1750, y + 655), t_arr, dur=0.5, width=18, head=90, rgb=ACCENT_LT))
    ctx.cam(L(68) + 0.45, x + 680, y + 330, 2.0, radius=1300, strength=0.30)
    ctx.cam(t_back - 0.05, x + 670, y + 325, 2.03, radius=1300, strength=0.30)
    hold(t_back + 0.9, E(70), x - 20, y + 20, strength=0.24, dz=0.010)
    hold(L(71) + 0.05, E(72) - 0.15, x - 60, y + 30, z=0.895, strength=0.24, dz=0.006)
    ctx.hop(4, 5, L(68) + 0.35)
    add(Veil(ctx.board, x - 1900, y - 900, x + 1900, y + 900, E(72) + 0.1, strength=0.30))
