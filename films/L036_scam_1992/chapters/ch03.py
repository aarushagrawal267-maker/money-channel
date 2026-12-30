"""Chapter 3  III · THE BOOM  (lines 45-55: BSE market value end-Mar 1991, the Sensex's monthly averages climbing to April
1992, market value end-Mar 1992 (about 3.56 times), everyone holding shares felt richer, what the committee traced into
shares, SBI's monthly deals nearly ninefold and 35.6% through one broker, then the RBI's question).
Roof 3 (y = 9,600), running LEFT -> RIGHT: stations 3A..3F at x = 0, 5,400 ... 27,000 (ctx.st(3, k), k = 0..5).

Stations (all laid out on arrival; things light on their words):
    A k=0  line 45      BSE MARKET VALUE · END-MAR 1991: a field of ≈ 908 buckets (ONE BUCKET = ₹100 CRORE) laid out as
                        empty rims, filling bottom-up as ₹90,836 CRORE lands on "ninety thousand".
    B k=1  lines 46-48  1A's TUBE AGAIN (a callback: the same axes, RBI's monthly averages): the water climbs month by month
                        from Mar 1991 on "kept" to Jan 1992, then Mar, then Apr 1992; the tags 2,074 (JAN 1992, on "above"),
                        3,487 (MAR 1992, on "three"), 4,131 (APR 1992, on "four") each land with their own month.
    C k=2  lines 49-50  THE SAME SCALE, ONE YEAR LATER: the camera starts pushed in on the 1991 field (≈ 908 buckets) and
                        pulls back on "market" as the 1992 field (≈ 3,234) rises beside it on one scale; ₹3,23,363 CRORE
                        lands on "three lakh", × 3.56 COMPUTED on "three and"; P01 the BSE tower pinned (A LATER PHOTO (NOT
                        1992) · PHOTO: NIYANTHA · CC BY 2.0); on "felt" a glint runs over every bucket.
    D k=3  lines 51-52  WHAT THE COMMITTEE TRACED: its words on a RECREATION page (final report, 29 Apr 1993, an EXCERPT);
                        six broker-account tanks (six banks) drain into one pipe on "traced"; 4.33 buckets fill and OVER ₹433
                        CRORE lands on "four hundred"; INTO SHARES · DEBENTURES · MF UNITS.
    E k=4  lines 53-54  SBI · SECURITIES DEALS A MONTH: a thin channel (APR 1991 ≈ ₹1,000 CRORE) and one ≈ 8.7× wider (MAR
                        1992 ≈ ₹8,700 CRORE) on one width scale, flowing on "grew", ≈ 8.7× on "ninefold"; a round tank whose
                        35.6% wedge slides out on "third" (OF SBI'S G-SEC DEALS, 1991-92 · VIA A SINGLE BROKER: unnamed).
    F k=5  line 55      SBI's strongbox with a big tag INVESTMENT STATEMENT? (THE RBI ASKS SBI · 2 APR 1992), lit on
                        "asked"; NEXT: IV · THE BREAK; the blue arrow out RIGHT into the turn.
Every number comes from ctx.F (facts.py, the stage-2 block for the new ones). Facts land at once (Land, lit tags, static).
Nothing here may be added after E(55) + 0.4; scene.py adds the turn (U3, J4) and builds the stream from ctx.hop().
"""
import kit
from kit import Txt
from engine import Print

from items import (ACCENT_DEEP, ACCENT_LT, CMUTE, CREAM, GHOSTP, INK, Arrow, BucketField, Buckets, FlowChannel, Paint,
                   Pins, PipeRun, Ping, RecPage, Ring, Rule, SensexTube, SliceTank, SquareTank, StrongBox, Tag, Veil,
                   wrap_words)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    res = doc.res()
    Z = 0.885

    def hold(t_a, t_b, x, y, z=Z, strength=0.26, light=None, dz=0.012, dx=30.0):
        """arrive on (x, y) at t_a and drift slowly (RIGHT: this roof runs left -> right) until t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light)
        if t_b > t_a + 0.6:
            ctx.frame(t_b, x + dx, y - 10, zoom=z + dz, strength=strength, light=light)

    def lit(text, x, y, size, t, **k):
        """painted type that appears on its word (not readable before it)"""
        return add(Paint(text, x, y, size, t, lit_t=t, **k))

    # ================================================================== 3A  line 45: BSE MARKET VALUE, END-MAR 1991
    x, y = ctx.st(3, 0)
    tin = L(45) - 0.6
    t_91 = W(45, "ninety thousand") - 0.05
    add(Txt("BSE MARKET VALUE", x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(BucketField(x - 1700, y + 600, F.S3_MCAP91_B, 38, 40, tin, t_91 - 0.1, t_91 + 1.2))
    rx = x + 0
    add(Txt("END-MAR 1991", rx, y - 360, 100, tin, rgb=CREAM, align="left", track=0.06))
    add(ctx.Land(rx, y - 160, 190, F.mcap[1991], t_91, prefix="₹", suffix=" CRORE", rgb=ACCENT_LT, font="fig",
                 align="left", spin_from=tin, fmt=lambda v: "₹" + F.grp(v) + " CRORE"))
    lit(F.S3_MCAP91_B_S, rx + 5, y - 30, 100, t_91, rgb=CREAM, align="left", track=0.05)
    add(Txt(F.UNIT_S, rx + 5, y + 90, 88, tin, rgb=CREAM, align="left", track=0.05))
    add(Txt("ALL SHARES LISTED ON THE BSE", rx + 5, y + 400, 84, tin, rgb=CMUTE, align="left", track=0.04))
    add(Txt(F.SRC_HBS04, rx + 5, y + 500, 80, tin, rgb=CMUTE, align="left", track=0.04))
    hold(L(45) + 0.5, E(45) - 0.1, x, y + 20, strength=0.26, dz=0.01)
    ctx.hop(3, 0, L(45) + 0.4)

    # ================================================================== 3B  lines 46-48: 1A's TUBE AGAIN (monthly averages)
    x, y = ctx.st(3, 1)
    tin = L(46) - 0.6
    add(Txt("THE SENSEX, MONTHLY AVERAGES", x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt("RBI HANDBOOK OF STATISTICS 2005", x - 1700, y - 540, 80, tin, rgb=CMUTE, align="left", track=0.04))
    t_kept = W(46, "kept") - 0.1
    t_above = W(47, "above") - 0.05
    t_mar = W(48, "three") - 0.05
    t_apr = W(48, "four thousand") - 0.05
    tube = add(SensexTube(x - 1600, y - 480, x + 1500, y + 520, F.TUBE_PTS, tin,
                          fills=[(tin, tin + 0.01, 0, F.S3_MAR91_I), (t_kept, t_above + 0.1, F.S3_MAR91_I, F.S3_JAN92_I),
                                 (W(48, "March") - 0.05, t_mar + 0.05, F.S3_JAN92_I, F.S3_MAR92_I),
                                 (W(48, "April") - 0.05, t_apr + 0.1, F.S3_MAR92_I, F.TUBE_PEAK_I)],
                          vmax=5000.0, m0=0, m1=F.TUBE_END_I,
                          x_labels=[(0, "JAN 1991"), (F.TUBE_PEAK_I, "APR 1992"), (F.TUBE_MAR93_I, "MAR 1993")],
                          y_ticks=[1000, 2000, 3000, 4000], width=48))
    # the three monthly averages, each tag with its own month, landed on its word
    (i1, v1, s1, d1), (i2, v2, s2, d2), (i3, v3, s3, d3) = F.S3_AVG_TAGS
    p1, p2, p3 = tube.xy(i1, v1), tube.xy(i2, v2), tube.xy(i3, v3)
    # JAN 1992: below right of its point
    add(Rule(p1, (p1[0] + 170, p1[1] + 225), t_above - 0.1, dur=0.2, width=8, rgb=(228, 222, 206)))
    add(Tag(p1[0] + 170, p1[1] + 225, 960, 240, t_above - 0.15, t_above, s1, [d1], size=150, sub_size=84, title_font="fig",
            title_rgb=INK, string=False, title_early=False))
    # MAR 1992: up left of its point (the string to the tag's right end)
    m_tag = (x - 1480, p2[1] - 130)
    add(Rule(p2, (m_tag[0] + 960, m_tag[1] + 60), t_mar - 0.1, dur=0.2, width=8, rgb=(228, 222, 206)))
    add(Tag(m_tag[0], m_tag[1], 960, 240, t_mar - 0.15, t_mar, s2, [d2], size=150, sub_size=84, title_font="fig",
            title_rgb=INK, string=False, title_early=False))
    # APR 1992: up right of the peak
    add(Rule(p3, (p3[0] + 220, p3[1] - 250), t_apr - 0.1, dur=0.2, width=8, rgb=(228, 222, 206)))
    add(Tag(p3[0] + 220, p3[1] - 250, 960, 240, t_apr - 0.15, t_apr, s3, [d3], size=150, sub_size=84, title_font="fig",
            title_rgb=ACCENT_DEEP, string=False, title_early=False))
    for (pp, tp) in ((p1, t_above), (p2, t_mar), (p3, t_apr)):
        add(Ping(pp[0], pp[1], tp + 0.05, r=110))
    add(Txt("LINE AND TAGS: MONTHLY AVERAGES OF DAILY CLOSES", x + 1700, y + 750, 80, tin, rgb=CMUTE, align="right",
            track=0.04))
    hold(L(46) + 0.4, E(47), x - 60, y + 20, strength=0.24, dz=0.008)
    hold(L(48) + 0.05, E(48) - 0.1, x + 20, y + 0, z=0.895, strength=0.24, dz=0.008)
    ctx.hop(3, 1, L(46) + 0.3)

    # ================================================================== 3C  lines 49-50: ONE YEAR LATER, ONE SCALE (P01)
    x, y = ctx.st(3, 2)
    tin = L(49) - 0.6
    cols, pf = F.S3_FIELD_COLS, 16
    fw = cols * pf
    f1x, f2x, fy = x - 1700, x - 880, y + 600
    t_rich = W(50, "felt") - 0.1
    t_mkt = W(49, "market") - 0.05
    t_lakh = W(49, "three lakh") - 0.05
    t_x = W(49, "three and") - 0.05
    add(BucketField(f1x, fy, F.S3_MCAP91_B, cols, pf, tin, tin, tin + 0.01, glints=[t_rich, t_rich + 1.1]))
    add(BucketField(f2x, fy, F.S3_MCAP92_B, cols, pf, tin, t_mkt, t_lakh + 1.8, glints=[t_rich + 0.15, t_rich + 1.25]))
    add(Txt(F.MCAP91_S, f1x + fw / 2, fy - 22 * pf - 150, 104, tin, rgb=CREAM, font="fig", track=0.01))
    add(Txt(F.S3_MCAP91_B_S, f1x + fw / 2, fy - 22 * pf - 50, 84, tin, rgb=CMUTE, track=0.04))
    add(Txt("END-MAR 1991", f1x + fw / 2, fy + 100, 84, tin, rgb=CMUTE, track=0.05))
    add(Txt("END-MAR 1992", f2x + fw / 2, fy + 100, 84, tin, rgb=CMUTE, track=0.05))
    cx3 = x - 80
    add(ctx.Land(cx3, y - 520, 130, F.mcap[1992], t_lakh, rgb=ACCENT_LT, font="fig", align="left", spin_from=t_mkt,
                 fmt=lambda v: "₹" + F.grp(v) + " CRORE"))
    lit(F.S3_MCAP92_B_S, cx3 + 5, y - 405, 92, t_lakh, rgb=CREAM, align="left", track=0.05)
    lit(F.S3_MCAP_X_S, cx3, y - 140, 220, t_x, rgb=ACCENT_LT, font="fig", align="left", track=0.01)
    lit(F.COMPUTED + " · IN ONE YEAR", cx3 + 5, y - 30, 84, t_x, rgb=CMUTE, align="left", track=0.05)
    t_wide = t_mkt + 0.35                                       # the right column arrives as the camera pulls back
    add(Txt(F.UNIT_S + " · ONE SCALE", cx3 + 5, y + 420, 84, t_wide, rgb=CREAM, align="left", track=0.05))
    add(Txt("BSE MARKET VALUE, END-MARCH", cx3 + 5, y + 520, 80, t_wide, rgb=CMUTE, align="left", track=0.04))
    add(Txt("RBI HANDBOOK 2004", cx3 + 5, y + 610, 80, t_wide, rgb=CMUTE, align="left", track=0.04))
    # P01: the BSE tower, a later photo, pinned to the roof with two brass tacks
    pw_ = 820
    ph_ = pw_ * 768 / 1024
    pcx, pcy = x + 1310, y - 330
    add(Print("P01", pcx, pcy, pw_, rot=1.2, t_in=tin, border=0.035, pin=False, sfx=False))
    add(Pins(pcx, pcy - ph_ / 2 - 30, pw_, tin + 0.1, rot=1.2))
    add(Tag(x + 560, y + 170, 1160, 300, tin, tin, "A LATER PHOTO (NOT 1992)", ["BSE TOWER, MUMBAI",
                                                                              "PHOTO: NIYANTHA · CC BY 2.0"],
            size=88, sub_size=84, sfx=False, string=False))
    ctx.frame(L(49) + 0.45, f1x + 680, fy - 320, zoom=1.45, strength=0.30)
    ctx.frame(t_mkt - 0.1, f1x + 700, fy - 330, zoom=1.47, strength=0.30)
    hold(t_lakh + 0.3, E(49) - 0.05, x + 10, y + 20, strength=0.26, dz=0.008)
    hold(L(50) + 0.1, E(50) - 0.1, x + 40, y + 20, z=0.895, strength=0.24, dz=0.008)
    ctx.hop(3, 2, L(49) + 0.35)

    # ================================================================== 3D  lines 51-52: WHAT THE COMMITTEE TRACED
    x, y = ctx.st(3, 3)
    tin = L(51) - 0.6
    pw, ph, sz = 1600, 1000, 80
    quote = "“... " + F.S3_TRACED_WORDS + " ...”"
    lines = wrap_words(res, quote, sz, pw * 0.84, "mono")
    t_tr = W(51, "traced") - 0.05
    t_433 = W(52, "four hundred") - 0.05
    t_sh = W(52, "shares") - 0.05
    i433 = next(i for i, s in enumerate(lines) if "433" in s)
    hi = [(i433, t_433)] + [(i, t_sh + 0.15 * (i - i433)) for i in range(i433 + 1, len(lines))]
    add(RecPage(x - 950, y - 60, pw, ph, tin, lines, size=sz, header="JANAKIRAMAN COMMITTEE REPORT",
                footer="RECREATION · EXCERPT · 29 APR 1993", hi=hi, at=1, rows=7, rot=0.8, hsize=84))
    add(Txt("BROKER ACCOUNTS · 6 BANKS", x + 60, y - 560, 90, tin, rgb=CREAM, align="left", track=0.05))
    tx0, tpitch, ty = x + 160, 280, y - 380
    for k in range(F.S3_ACCOUNTS):
        add(SquareTank(tx0 + k * tpitch, ty, 170, tin, tin + 0.01, wall=22))
    col_y = y - 170
    for k in range(F.S3_ACCOUNTS):
        add(PipeRun([(tx0 + k * tpitch, ty + 60), (tx0 + k * tpitch, col_y)], tin, width=40, rim=12, t_flow=t_tr,
                    dur=0.35, speed=200.0))
    xm = tx0 + 2.5 * tpitch
    add(PipeRun([(tx0, col_y), (tx0 + 5 * tpitch, col_y)], tin, width=60, rim=16, t_flow=t_tr + 0.3, dur=0.5))
    add(PipeRun([(xm, col_y), (xm, y + 20)], tin, width=60, rim=16, t_flow=t_tr + 0.75, dur=0.4))
    add(Paint("TRACED", xm + 70, col_y + 140, 84, t_tr + 0.4, lit_t=t_tr + 0.4, rgb=ACCENT_LT, align="left", track=0.1))
    bk_r, bk_g = 95, 30
    nb = 5
    bx0 = xm - (nb * (2 * bk_r + bk_g) - bk_g) / 2 + bk_r
    add(Buckets(bx0, y + 150, F.S3_TRACED_B, tin, t_433 + 0.05, t_433 + 0.7, r=bk_r, cols=nb, gap=bk_g,
                empty_rgb=(126, 130, 132)))
    add(ctx.Land(xm, y + 440, 140, F.FUNDS_TRACED["shares_units_crore"], t_433, prefix="> ₹", suffix=" CRORE",
                 rgb=ACCENT_LT, font="fig", spin_from=tin))
    lit("USED TO BUY SHARES · DEBENTURES · MF UNITS", xm, y + 545, 84, t_sh, rgb=CREAM, align="center", track=0.04)
    add(Txt(F.UNIT_S, xm, y + 640, 80, tin, rgb=CMUTE, align="center", track=0.05))
    hold(L(51) + 0.4, E(52) - 0.1, x, y + 20, strength=0.26, dz=0.012)
    ctx.hop(3, 3, L(51) + 0.3)

    # ================================================================== 3E  lines 53-54: SBI, NINEFOLD; ONE BROKER'S SHARE
    x, y = ctx.st(3, 4)
    tin = L(53) - 0.6
    add(Txt("SBI · SECURITIES DEALS A MONTH", x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    kw = 0.06                                                    # channel width: world px per ₹ crore a month
    t_mon = W(53, "monthly") - 0.05
    t_grew = W(53, "grew") - 0.05
    t_nine = W(53, "ninefold") - 0.05
    c0, c1 = x - 1700, x - 250
    w_a, w_b = F.SBI_VOLUME_CRORE["Apr 1991"] * kw, F.SBI_VOLUME_CRORE["Mar 1992"] * kw
    add(FlowChannel(c0, c1, y - 340, w_a, tin, tin - 0.6, dur=0.5, dir=1, rim=18, speed=260.0))
    add(FlowChannel(c0, c1, y + 140, w_b, tin, t_grew, dur=0.7, dir=1, rim=26, speed=260.0, dry_rgb=(126, 130, 132)))
    add(Txt("APR 1991", c0, y - 430, 90, tin, rgb=CREAM, align="left", track=0.06))
    lit(F.S3_SBI_APR91_S, c0 + 430, y - 430, 90, t_mon, rgb=ACCENT_LT, align="left", track=0.04)
    add(Txt("MAR 1992", c0, y - 165, 90, tin, rgb=CREAM, align="left", track=0.06))
    lit(F.S3_SBI_MAR92_S, c0 + 430, y - 165, 90, t_nine, rgb=ACCENT_LT, align="left", track=0.04)
    lit(F.SBI_X_S, c0, y + 600, 190, t_nine, rgb=ACCENT_LT, font="fig", align="left", track=0.01)
    lit(F.COMPUTED + " · WIDTH = DEALS A MONTH", c0 + 560, y + 520, 80, t_nine, rgb=CMUTE, align="left", track=0.04)
    add(Txt("RBI COMMITTEE · FIRST REPORT · 31 MAY 1992", c0 + 560, y + 610, 80, tin, rgb=CMUTE, align="left", track=0.04))
    t_third = W(54, "third") - 0.05
    tcx, tcy, tr = x + 1150, y - 180, 370
    add(SliceTank(tcx, tcy, tr, F.sbi_one_broker_share, tin, t_third, gap=110, ccw=True))
    add(ctx.Land(tcx, y + 360, 150, round(F.sbi_one_broker_share * 1000) / 10, t_third, decimals=1, suffix="%",
                 rgb=ACCENT_LT, font="fig", spin_from=tin))
    lit("OF SBI'S G-SEC DEALS, 1991–92", tcx, y + 460, 84, t_third, rgb=CREAM, align="center", track=0.04)
    lit("VIA A SINGLE BROKER", tcx, y + 555, 84, t_third, rgb=CREAM, align="center", track=0.05)
    add(Txt(F.S3_SBI_PART_S + " · 29 APR 1993", tcx, y + 645, 80, tin, rgb=CMUTE, align="center", track=0.04))
    hold(L(53) + 0.4, E(53), x - 40, y + 20, strength=0.26, dz=0.008)
    hold(L(54) + 0.05, E(54) - 0.1, x + 60, y + 20, z=0.89, strength=0.26, dz=0.008)
    ctx.hop(3, 4, L(53) + 0.3)

    # ================================================================== 3F  line 55: THE RBI'S QUESTION
    x, y = ctx.st(3, 5)
    tin = L(55) - 0.7
    t_ask = W(55, "asked") - 0.05
    add(StrongBox([(tin, x - 900, y - 80)], tin, w=1000, h=620, label="SBI"))
    add(Rule((x - 900, y + 340), (x - 300, y - 60), tin, dur=0.01, width=9, rgb=(228, 222, 206)))
    add(Tag(x - 300, y - 60, 1650, 420, t_ask - 0.15, t_ask, "INVESTMENT STATEMENT?",
            ["THE RBI ASKS SBI · " + F.S3_ASK_D, "RBI COMMITTEE · 31 MAY 1992"], size=130, sub_size=84, string=False,
            title_early=False))
    add(Ring(x - 900, y + 300, 120, t_ask + 0.1, width=12))
    t_nx = W(55, "list") - 0.1
    add(Txt(F.NEXT_IV, x + 1020, y + 420, 96, t_nx, rgb=CREAM, align="left", track=0.06))
    add(Arrow((x + 1020, y + 520), (x + 1700, y + 520), t_nx + 0.1, dur=0.5, width=18, head=90, rgb=ACCENT_LT))
    hold(L(55) + 0.35, E(55) - 0.15, x - 60, y + 20, strength=0.26, dz=0.008)
    ctx.hop(3, 5, L(55) + 0.25)
    add(Veil(ctx.board, x - 1900, y - 900, x + 1900, y + 900, E(55) + 0.1, strength=0.30))
