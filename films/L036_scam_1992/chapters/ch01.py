"""Chapter 1  I · TWO MARKETS  (lines 1-27: the hook, then 1991: where bank money had to sit, the two markets on one
scale, the price of money, the ready forward as a pawnbroker's loan, and the committee's "the stage was set").
Roof 1 (the top row, y = 0), running LEFT -> RIGHT: stations 1A..1F at x = 0, 5400 ... 27,000.

Stations (ctx.st(1, k), k = 0..5 in visiting order):
    A k=0  lines 1-5    FRAME 0, the hook, TRUE SCALE: a clear tube laid on painted axes along RBI's monthly averages of
                        the Sensex (Jan 1991 -> Jul 1993), already full of blue water from Jan 1991 to the Apr 1992 peak;
                        WHERE DID THE MONEY COME FROM? painted big; the committee's two closes on manila tags (956 · CLOSE
                        25 JAN 1991, 4,467 · CLOSE 22 APR 1992, both on screen at t = 0, each pinged on its word); × 4.67 IN
                        453 DAYS; on "Times" the dated plain card A TIMES OF INDIA REPORT · 23 APR 1992 tied to the tube at
                        the peak; on "March" the water runs down the tube to Mar 1993 and −42% (BSE market value, end-Mar
                        1992 to end-Mar 1993) lands. The tube's last months (Apr-Jul 1993) stay empty for chapter IV.
    B k=1  lines 6-11   THREE OPEN QUESTIONS: three capped pipe stubs (A, B, C) through the roof, each with a manila tag,
                        lit on their words: A THE OTHER MARKET (answered at 1D), B WHICH DOCUMENT? (answered in II), C SEBI'S
                        LEGAL POWERS · DATED BEFORE THE NEWS (answered in VI). Stages 2 and 4 UNSCREW the caps (Stub(...,
                        cap_off_t=)) where they answer.
    C k=2  lines 12-16  A BANK'S DEPOSITS · 1991: an open concrete cistern in three compartments by width: 38.5% GOVERNMENT
                        SECURITIES (SLR) fills on "thirty-eight", 25% CASH WITH THE RBI (CRR, of new deposits) on "quarter",
                        both hatched as 63.5% · LITTLE OR NO RETURN (the committee's sum) on "sixty-three"; THE REST; on
                        "higher" an arrow out of THE REST: WANTED: A HIGHER RETURN, and a tag ₹20,700 CRORE · PSU BONDS.
    D k=3  lines 17-21  TWO MARKETS, ONE SCALE (THE UNIT: ONE BUCKET = ₹100 CRORE): a wide open channel of government
                        securities pours into 30 buckets on "three thousand" (+10 pale on "four thousand"); a hair-thin channel
                        of shares into half a bucket on "fifty" (+ a pale one on "two hundred"); channel WIDTH = money a day on
                        the same scale; tags MONEY 18–20% A YEAR and BADLA 35–40% on their words; ≈ 2× on "double". Stub A's
                        letter ringed: open question A is answered here.
    E k=4  lines 22-25  READY FORWARD (REPO): two painted bays BANK A / BANK B; a steel strongbox GOVT SECURITIES in A,
                        five buckets of cash in B; on "lends" the cash slides to A, on "securities" the box slides to B (a
                        pawnbroker's loan, IIM Ahmedabad's picture); on "fortnight" 14 day ticks fill; then both slide back.
    F k=5  lines 26-27  THE COMMITTEE'S SENTENCE on a typed RECREATION page (final report, 29 Apr 1993), highlighted on its
                        words; NEXT: II · THE PAPER; the blue arrow out RIGHT along the roof into the turn.
Every number comes from ctx.F (facts.py). Facts land with Land (no roll), as tags lit on their words, or are static at
frame 0. Nothing here may be added after E(27) + 0.4; scene.py adds the turn (U1, J2) and builds the stream from ctx.hop().
"""
import math

import kit
from kit import Txt

from items import (ACCENT, ACCENT_DEEP, ACCENT_LT, CMUTE, CREAM, GHOSTP, INK, Arrow, Bracket, Buckets, Channel,
                   Cistern, DayStrip, Paint, Ping, RecPage, Ring, Rule, SensexTube, StrongBox, Stub, Tag, Veil, wrap_words)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    res = doc.res()
    Z = 0.885

    def hold(t_a, t_b, x, y, z=Z, strength=0.26, light=None, dz=0.018, dx=30.0):
        """arrive on (x, y) at t_a and drift slowly until t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light)
        if t_b > t_a + 0.6:
            ctx.frame(t_b, x + dx, y - 10, zoom=z + dz, strength=strength, light=light)

    # ================================================================== 1A  lines 1-5: THE SENSEX TUBE (frame 0)
    x, y = ctx.st(1, 0)
    tube = add(SensexTube(x - 1560, y - 360, x + 560, y + 470, F.TUBE_PTS, -1.0,
                          fills=[(-1.0, -0.9, 0, F.TUBE_PEAK_I), (W(5, "March") - 0.1, W(5, "forty") + 0.2, F.TUBE_PEAK_I, F.TUBE_MAR93_I)],
                          vmax=5000.0, m0=0, m1=F.TUBE_END_I,
                          x_labels=[(0, "JAN 1991"), (F.TUBE_PEAK_I, "APR 1992"), (F.TUBE_MAR93_I, "MAR 1993")],
                          y_ticks=[1000, 2000, 3000, 4000], width=44))
    add(Txt(F.HOOK_Q, x - 1640, y - 600, 200, -1.0, rgb=CREAM, font="fig", align="left", track=0.02, max_w=3300))
    add(Txt(F.HOOK_KICK, x - 1640, y - 455, 96, -1.0, rgb=CMUTE, align="left", track=0.08))
    # the committee's two closes (manila tags tied to the tube; both on screen at frame 0)
    ax_, ay_ = tube.xy(0.8, 956.11)
    add(Rule((ax_, ay_), (ax_ + 60, ay_ - 330), -1.0, dur=0.01, width=8, rgb=(228, 222, 206)))
    add(Tag(ax_ + 60, ay_ - 330, 760, 250, -1.0, -1.0, F.CLOSE_A_S, [F.CLOSE_A_D], size=150, sub_size=84, title_font="fig",
            title_rgb=INK, sfx=False, string=False))
    add(Ping(ax_, ay_, W(1, "fifty") + 0.05, r=120))
    bx_, by_ = tube.xy(15.7, 4467.32)
    add(Rule((bx_, by_), (bx_ + 170, by_ - 150), -1.0, dur=0.01, width=8, rgb=(228, 222, 206)))
    add(Tag(bx_ + 170, by_ - 150, 800, 250, -1.0, -1.0, F.CLOSE_B_S, [F.CLOSE_B_D], size=150, sub_size=84, title_font="fig",
            title_rgb=ACCENT_DEEP, sfx=False, string=False))
    add(Ping(bx_, by_, W(2, "four thousand") + 0.05, r=120))
    # right column: × 4.67 IN 453 DAYS (frame 0), the TOI card (line 4), −42% (line 5)
    rx = x + 980
    add(Txt(F.RISE_S, rx, y - 70, 250, -1.0, rgb=ACCENT_LT, font="fig", align="left", track=0.01))
    add(Txt(F.DAYS_S, rx + 10, y + 50, 100, -1.0, rgb=CREAM, align="left", track=0.06))
    add(Ping(rx + 230, y - 150, W(3, "five") + 0.05, r=150))
    toi = add(Tag(rx - 60, y - 560, 900, 300, W(4, "Times") - 0.15, W(4, "Times"), F.TOI_CARD.split(" · ")[0],
                  [F.TOI_CARD.split(" · ")[1], F.TOI_SUB], size=88, sub_size=86, title_early=False, string=False))
    add(Rule((bx_ + 60, by_ - 60), (rx - 60, y - 560), W(4, "Times") - 0.1, dur=0.35, width=8, rgb=(228, 222, 206)))
    add(Txt(F.MCAP_FALL_S, rx, y + 330, 230, W(5, "forty") - 0.05, rgb=ACCENT_LT, font="fig", align="left", track=0.01))
    add(Txt("BSE MARKET VALUE", rx + 5, y + 440, 84, W(5, "forty") - 0.05, rgb=CREAM, align="left", track=0.05))
    add(Txt("END-MAR 1992 TO END-MAR 1993", rx + 5, y + 540, 84, W(5, "forty") - 0.05, rgb=CMUTE, align="left", track=0.04))
    add(Txt(F.LINE_NOTE, x - 1640, y + 730, 80, -1.0, rgb=CMUTE, align="left", track=0.04, max_w=2500))
    hold(-1.0, L(4) - 0.4, x - 120, y + 40, z=0.885, strength=0.22, dz=0.012)
    ctx.frame(W(4, "Times") + 0.3, x + 80, y - 20, zoom=0.905, strength=0.24)
    hold(W(5, "March") + 0.1, E(5) - 0.1, x + 60, y + 30, z=0.905, strength=0.24, dz=0.01)
    ctx.hop(1, 0, 0.3)

    # ================================================================== 1B  lines 6-11: THREE OPEN QUESTIONS (capped stubs)
    x, y = ctx.st(1, 1)
    tin = L(6) - 0.6
    add(Txt("THREE OPEN QUESTIONS", x - 1560, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    loops = [(F.LOOP_A, W(6, "never"), W(7, "fifteen")), (F.LOOP_B, W(8, "paper"), W(9, "What")),
             (F.LOOP_C, W(10, "powers"), W(11, "fixed"))]
    ctx.stubs = []
    for i, ((title, s1, s2), t_lit, t_sub) in enumerate(loops):
        sx = x - 1150 + i * 1150
        st_ = add(Stub(sx, y - 250, 205, tin, "ABC"[i], lit_t=t_lit))
        ctx.stubs.append(st_)
        add(Rule((sx, y - 60), (sx - 520, y + 220), tin, dur=0.01, width=8, rgb=(228, 222, 206)))
        add(Tag(sx - 520, y + 330, 1020, 380, tin, t_sub, title, [s1, s2], size=96, sub_size=88, title_early=True, string=False))
    add(Ring(x + 1150, y - 250, 350, W(11, "fixed") + 0.05, width=14))
    hold(L(6) + 0.45, E(7), x - 120, y, strength=0.26, light=(x - 1150, y))
    ctx.frame(W(8, "paper") + 0.25, x, y + 20, zoom=0.89, strength=0.26, light=(x, y))
    hold(W(10, "powers") + 0.25, E(11) - 0.1, x + 120, y + 10, strength=0.26, light=(x + 1150, y), dz=0.01)
    ctx.hop(1, 1, L(6) + 0.4)

    # ================================================================== 1C  lines 12-16: A BANK'S DEPOSITS (a cistern)
    x, y = ctx.st(1, 2)
    tin = L(12) - 0.6
    cx_, cw, ch_ = x - 560, 2300, 1080
    cis = add(Cistern(cx_, y - 40, cw, ch_, tin, [
        dict(frac=0.385, t=W(13, "thirty") - 0.05), dict(frac=0.25, t=W(14, "quarter") - 0.05), dict(frac=0.365, t=None)],
        wall=70, hatch=[(0, W(15, "sixty") + 0.1), (1, W(15, "sixty") + 0.1)]))
    add(Txt(F.TANK_HEAD, x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    r0, r1, r2 = cis.comp_rect(0), cis.comp_rect(1), cis.comp_rect(2)
    add(Txt(F.SLR_S, r0.centerX(), y - 70, 210, W(13, "thirty") - 0.05, rgb=CREAM, font="fig", track=0.01))
    add(Txt(F.SLR_LAB[0], r0.centerX(), y + 50, 84, W(13, "government") - 0.05, rgb=CREAM, track=0.04, max_w=r0.width() - 80))
    add(Txt(F.SLR_LAB[1], r0.centerX(), y + 150, 80, W(13, "government") - 0.05, rgb=CMUTE, track=0.04, max_w=r0.width() - 80))
    add(Txt(F.CRR_S, r1.centerX(), y - 70, 210, W(14, "quarter") - 0.05, rgb=CREAM, font="fig", track=0.01))
    add(Txt(F.CRR_LAB[0], r1.centerX(), y + 50, 84, W(14, "Reserve") - 0.05, rgb=CREAM, track=0.03, max_w=r1.width() - 70))
    add(Txt(F.CRR_LAB[1], r1.centerX(), y + 150, 80, W(14, "Reserve") - 0.05, rgb=CMUTE, track=0.03, max_w=r1.width() - 70))
    add(Txt(F.REST_LAB, r2.centerX(), y + 10, 96, tin, rgb=GHOSTP, track=0.08))
    add(Txt(F.SLR_CODE, r0.centerX(), y - 290, 90, W(13, "thirty") - 0.05, rgb=ACCENT_LT, font="sten", track=0.1))
    add(Txt(F.CRR_CODE, r1.centerX(), y - 290, 90, W(14, "quarter") - 0.05, rgb=ACCENT_LT, font="sten", track=0.1))
    # 63.5%: a bracket over both compartments
    yb_ = y - 40 + ch_ / 2 + 60
    add(Bracket(r0.left() + 10, r1.right() - 10, yb_, W(15, "sixty") - 0.05, tick=-50, width=12))
    add(Txt(F.LOW_S, r0.left() + 30, yb_ + 150, 130, W(15, "sixty") - 0.05, rgb=ACCENT_LT, font="fig",
            align="left", track=0.01))
    add(Txt(F.LOW_LAB, r0.left() + 430, yb_ + 140, 84, W(15, "interest") - 0.05, rgb=CREAM, align="left",
            track=0.04, max_w=1500))
    # line 16: THE REST wants out
    add(Arrow((r2.right() - 60, y - 40), (x + 780, y - 40), W(16, "higher") - 0.1, dur=0.4, width=16, head=80, rgb=ACCENT_LT))
    add(Tag(x + 720, y + 250, 1060, 360, W(16, "public") - 0.15, W(16, "public"), F.PSU_S, list(F.PSU_SUB),
            size=130, sub_size=86, title_font="fig", title_early=False))
    add(Txt(F.WANT_S, x + 800, y - 120, 90, W(16, "higher") - 0.05, rgb=ACCENT_LT, align="left", track=0.04, max_w=980))
    add(Txt("SOURCE: " + F.SRC_JC6.replace("RBI JANAKIRAMAN COMMITTEE", "RBI COMMITTEE"), x + 1700, y - 560, 80, tin,
            rgb=CMUTE, align="right", track=0.04, max_w=1700))
    hold(L(12) + 0.45, E(14), x - 200, y, strength=0.26)
    hold(W(15, "sixty") + 0.2, E(15), x - 150, y - 30, z=0.895, strength=0.26, dz=0.008)
    hold(L(16) + 0.15, E(16) - 0.1, x + 100, y, strength=0.26, dz=0.008)
    ctx.hop(1, 2, L(12) + 0.4)

    # ================================================================== 1D  lines 17-21: TWO MARKETS, ONE SCALE (buckets)
    x, y = ctx.st(1, 3)
    tin = L(17) - 0.6
    k_w = 0.16                                                             # channel width: world px per ₹ crore a day
    g_lo, g_hi = F.GSEC_MARKET_PER_DAY_CRORE
    s_lo, s_hi = F.STOCK_MARKET_PER_DAY_CRORE
    gy = y - 400
    sy = y + 230
    cx0, cx1 = x - 880, x + 120
    add(Channel(cx0, cx1, gy + g_lo * k_w / 2 - 230, g_lo * k_w, tin, W(17, "three thousand") - 0.2, dur=0.6,
                band=((g_hi - g_lo) * k_w, W(17, "four thousand") - 0.05)))
    add(Channel(cx0, cx1, sy, s_lo * k_w, tin, W(18, "fifty") - 0.2, dur=0.6, band=((s_hi - s_lo) * k_w, W(18, "two hundred") - 0.05),
                rim=14))
    rb, gap = 62, 22
    add(Buckets(cx1 + 160, gy - 230 + 20, F.buckets(g_lo), tin, W(17, "three thousand") + 0.3, E(17) - 0.2, r=rb, cols=10,
                gap=gap, ghost=F.buckets(g_hi - g_lo), ghost_t=W(17, "four thousand") + 0.1))
    add(Buckets(cx1 + 160, sy, F.buckets(s_lo), tin, W(18, "fifty") + 0.3, W(18, "fifty") + 0.31, r=rb, cols=10, gap=gap,
                ghost=F.buckets(s_hi - s_lo), ghost_t=W(18, "two hundred") + 0.1))
    lx = x - 1760
    add(Txt("GOVERNMENT", lx, gy - 140, 104, tin, rgb=CREAM, align="left", track=0.05))
    add(Txt("SECURITIES", lx, gy - 30, 104, tin, rgb=CREAM, align="left", track=0.05))
    add(Txt(F.GSEC_DAY_S.replace(" / DAY", ""), lx, gy + 110, 104, W(17, "three thousand") - 0.05, rgb=ACCENT_LT, font="fig",
            align="left", track=0.01, max_w=860))
    add(Txt("A DAY · " + F.GSEC_BROKERS_S, lx, gy + 210, 80, W(17, "three thousand") - 0.05, rgb=CMUTE, align="left",
            track=0.03, max_w=860))
    add(Txt(F.STOCK_HEAD, lx, sy - 40, 104, tin, rgb=CREAM, align="left", track=0.05))
    add(Txt(F.STOCK_DAY_S.replace(" / DAY", ""), lx, sy + 80, 104, W(18, "fifty") - 0.05, rgb=ACCENT_LT, font="fig",
            align="left", track=0.01, max_w=860))
    add(Txt("A DAY · " + F.STOCK_BROKERS_S, lx, sy + 180, 80, W(18, "fifty") - 0.05, rgb=CMUTE, align="left", track=0.03,
            max_w=860))
    add(Txt(F.UNIT_S, cx1 + 100, y + 50, 84, tin, rgb=CREAM, align="left", track=0.05))
    add(Txt(F.WIDTH_NOTE, cx1 + 600, sy + 30, 80, tin, rgb=CMUTE, align="left", track=0.04, max_w=1100))
    # the price of money: two tags hung on the channels' far ends
    add(Tag(x - 560, sy + 360, 680, 250, W(19, "eighteen") - 0.15, W(19, "eighteen"), F.COST_A_S, [F.COST_A_LAB], size=120, sub_size=80,
            title_font="fig", title_early=False))
    add(Tag(x + 240, sy + 360, 560, 250, W(20, "thirty") - 0.15, W(20, "thirty"), F.COST_B_S, [F.COST_B_LAB], size=120, sub_size=80,
            title_font="fig", title_rgb=ACCENT_DEEP, title_early=False))
    add(Txt(F.DOUBLE_S, x + 930, sy + 410, 170, W(21, "double") - 0.05, rgb=ACCENT_LT, font="fig", align="left", track=0.01))
    add(Txt(F.SRC_IIMA, cx1 + 600, sy + 130, 80, tin, rgb=CMUTE, align="left", track=0.04, max_w=1100))
    hold(L(17) + 0.45, E(17), x - 100, y - 120, strength=0.26, dz=0.01)
    hold(L(18) + 0.1, E(18), x - 100, y + 40, strength=0.26, dz=0.008)
    hold(L(19) + 0.1, E(21) - 0.1, x + 120, y + 60, strength=0.26, dz=0.012)
    ctx.hop(1, 3, L(17) + 0.4)

    # ================================================================== 1E  lines 22-25: READY FORWARD (a pawnbroker's loan)
    x, y = ctx.st(1, 4)
    tin = L(22) - 0.6
    ax, bx = x - 1050, x + 1050
    by = y + 80
    add(Txt(F.RF_HEAD, x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    for (px, lab) in ((ax, "BANK A"), (bx, "BANK B")):
        add(Rule((px - 620, by - 440), (px + 620, by - 440), tin, dur=0.01, width=16, rgb=(236, 230, 210)))
        add(Rule((px - 620, by - 440), (px - 620, by + 440), tin, dur=0.01, width=16, rgb=(236, 230, 210)))
        add(Rule((px + 620, by - 440), (px + 620, by + 440), tin, dur=0.01, width=16, rgb=(236, 230, 210)))
        add(Txt(lab, px, by - 360, 92, tin, rgb=CREAM, font="sten", track=0.08))
    t_lend = W(24, "lends") - 0.1
    t_sec = W(24, "securities") - 0.1
    add(StrongBox([(tin, ax, by - 40), (t_sec, ax, by - 40), (t_sec + 0.8, bx, by - 40)], tin, w=820, h=520,
                  label=F.RF_BOX))
    add(Buckets(bx - 300, by - 160, 5, tin, tin, tin + 0.01, r=80, cols=3, gap=40, keys=[(t_lend + 0.8, -2100, 0)]))
    add(DayStrip(x - 100, x + 1000, y - 470, F.RF_DAYS, W(25, "fortnight") - 0.4, W(25, "fortnight") - 0.1, W(25, "fortnight") + 1.1))
    add(Txt(F.RF_DAYS_S + " · " + F.RF_PRICE_S, x + 560, y - 575, 80, W(25, "fortnight") - 0.1, rgb=CREAM, track=0.03,
            max_w=1520))
    add(Tag(x - 1700, y - 500, 1450, 210, W(23, "Ahmedabad") - 0.15, W(23, "Ahmedabad"), "A PAWNBROKER'S LOAN",
            [F.SRC_IIMA], size=84, sub_size=80, title_early=False))
    add(Ring(bx, by + 290, 130, W(25, "safety") - 0.05, width=12))
    hold(L(22) + 0.45, E(23), x, y, strength=0.26, dz=0.01)
    hold(L(24) + 0.1, E(24), x, y + 20, z=0.89, strength=0.26, dz=0.01)
    hold(L(25) + 0.1, E(25) - 0.1, x + 40, y + 10, z=0.89, strength=0.26, dz=0.01)
    ctx.hop(1, 4, L(22) + 0.4)

    # ================================================================== 1F  lines 26-27: THE COMMITTEE'S SENTENCE
    x, y = ctx.st(1, 5)
    tin = L(26) - 0.6
    pw, ph, sz = 2700, 1380, 82
    lines = wrap_words(res, F.STAGE_SET, sz, pw * 0.84, "mono")
    i_stage = 0
    i_irreg = next(i for i, s in enumerate(lines) if "irregular" in s)
    i_disg = next(i for i, s in enumerate(lines) if "disguised" in s)
    page = add(RecPage(x - 350, y - 40, pw, ph, tin, lines, size=sz, header="JANAKIRAMAN COMMITTEE · FINAL REPORT",
                       footer="RECREATION · " + F.SRC_JC6.replace("RBI JANAKIRAMAN COMMITTEE · ", ""),
                       hi=sorted({(i_stage, W(26, "stage") - 0.05), (i_irreg, W(27, "irregular") - 0.05),
                                  (i_disg, W(27, "disguised") - 0.05)}), at=3, rows=14, rot=-1.0, hsize=84))
    add(Txt(F.NEXT_II, x + 1020, y + 420, 96, W(27, "transactions") - 0.3, rgb=CREAM, align="left", track=0.06))
    add(Arrow((x + 1020, y + 520), (x + 1700, y + 520), W(27, "transactions") - 0.2, dur=0.5, width=18, head=90, rgb=ACCENT_LT))
    hold(L(26) + 0.45, E(27) - 0.15, x - 150, y, strength=0.26, dz=0.014)
    ctx.hop(1, 5, L(26) + 0.4)
    add(Veil(ctx.board, x - 1900, y - 900, x + 1900, y + 900, E(27) + 0.1, strength=0.30))
