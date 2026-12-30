"""Chapter 5  V · WHAT WAS FOUND  (lines 73-87: the first report's "systematic diversion" (31 May 1992); the problem exposure
₹3,542.79 crore (Jul 1992) as its three parts, what it is (bank money paid out, nothing real held in return) and is not
(not a profit, not the fall in prices), about $1.2 billion; the Special Court Act (18 Aug 1992) and the CBI's 32 cases;
why nobody caught it (the RBI's hand-kept ledger, the committee's parking image, "no inkling"); the court outcomes only
(1999 / 2001 / 2003); "Punishment came slowly. The plumbing changed faster.").
Roof 5 (y = 19,200), running LEFT -> RIGHT: stations 5A..5F at x = 0, 5,400 ... 27,000 (ctx.st(5, k), k = 0..5).

CARE (STATE.md): the committee's numbers are PROBLEM EXPOSURE (never losses, loot, stolen); its sentences only as facts.py
gives them, on RECREATION pages or tags labelled with the report and date; the parking picture is THE COMMITTEE'S IMAGE;
5E is COURT OUTCOMES ONLY: one plain mention of the name (the header), three plain dated cards in ink and grey, no photo,
silhouette or portrait, no adjectives, no colour, no movement but a plain fade, no sound cue (stage 4: silence or very
soft room tone under lines 84-86).

Stations (all laid out on arrival; things light on their words):
    A k=0  line 73      THE FIRST REPORT (31 May 1992): its sentence on a RECREATION page (an excerpt), highlighted line by
                        line as the voice reads it; beside it a tank of BANK MONEY with a pipe running on, and on
                        "diversion" a branch draws on down into three small tanks (BROKERS' ACCOUNTS) that fill on
                        "accounts" (DIVERTED).
    B k=1  lines 74-77  THE COMMITTEE'S COUNT (second report, Jul 1992): a ledger of its three parts (₹1,967.84 / ₹1,470.12 /
                        ₹104.83, each with what it was) lands from "total", the sum ₹3,542.79 CRORE on "three" (PROBLEM
                        EXPOSURE · JUL 1992; GROSS, FINAL REPORT · 29 APR 1993: ₹4,024.45 CRORE); 35.43 buckets fill in THE
                        BANKS' bay and slide out on "paid" (PAID OUT); a strongbox slides in and opens EMPTY on "real" (IN
                        RETURN: EMPTY); IT IS NOT: A PROFIT and THE FALL IN PRICES struck through on "profit" and "drop";
                        ≈ $1.2 BILLION (AT ₹28.56 PER $ · JUL 1992 AVERAGE · FRED · COMPUTED · DUAL-RATE YEAR) on "one".
    C k=2  lines 78-79  SPECIAL COURT ACT, 1992 (ACT 27): a time axis 1991-1992; the act's date marked on "ninety-two"
                        (DATED 18 AUG 1992 · IN FORCE FROM 6 JUN 1992); the window of offences covered (1 APR 1991 - 6 JUN
                        1992) fills as a channel on "offences"; 32 case files turn manila and 32 lands on "thirty-two" (CBI
                        CASES UNDER THE ACT · SOURCE: SUPREME COURT OF INDIA · 14 JAN 2003; no case named).
    D k=3  lines 80-83  THE FINAL REPORT (29 Apr 1993): THE LEDGER · RBI PUBLIC DEBT OFFICE, an open ledger book written by
                        a pen from "ledger" (“MANUALLY MAINTAINED” · THE COMMITTEE'S WORDS on "hand"); a hatched NO PARKING
                        bay painted on the roof on "parking" (THE COMMITTEE'S IMAGE · 29 APR 1993); a bucket of water slides
                        into it on "park" and a FINE slip drops on it on "fine"; “NO INKLING” (THE RBI, IN THE COMMITTEE'S
                        WORDS · FINAL REPORT · 29 APR 1993) on "no inkling".
    E k=4  lines 84-86  THE COURTS · HARSHAD MEHTA (the name's one appearance on screen, plain type): three plain cards over
                        faint dashed outlines and a timeline strip 1999-2003 (to scale): SEP 1999 · SPECIAL COURT, BOMBAY:
                        CONVICTED · ≈ ₹39 CRORE · MARUTI UDYOG FUNDS (on "nineteen"); 31 DEC 2001 · DIED, APPEAL PENDING (on
                        "thirty-first"); 14 JAN 2003 · SUPREME COURT, 2–1: CONVICTION CONFIRMED (on "January"). The camera
                        rests; no colour, no sound; AS RECORDED IN THE SUPREME COURT'S JUDGMENT · 14 JAN 2003.
    F k=5  line 87      SLOW and FAST: a desk calendar whose page turns slowly from 1992 to 2003 on "slowly" (THE COURTS ·
                        1992 TO 2003) beside a valve wheel that spins fast on a pipe whose water speeds up on "faster" (THE
                        PLUMBING · FROM JUN 1992); NEXT: VI · WHAT CHANGED and the arrow out RIGHT into the turn.
Every number comes from ctx.F (facts.py; the stage-3 block for the new ones). Facts land at once (Land, lit tags, Paint lit on
the word). Nothing here may be added after E(87) + 0.4; scene.py adds the turn (U5, J6) and builds the stream from ctx.hop().
"""
import kit
from kit import Txt

from items import (ACCENT_LT, CMUTE, CREAM, Arrow, Buckets, CourtCard, EmptyBox, FileGrid, FlipCalendar, FlowChannel,
                   HandLedger, HatchBay, Paint, Ping, PipeRun, RecPage, Ring, Rule, SquareTank, Tag, TicketSlip, ValveWheel,
                   Veil, wrap_words)

BAY = (236, 230, 210)


def bay(add, x, ytop, ybot, w, t, label=None, lsize=80):
    """a painted bay outline (open at the bottom), its label stencilled inside the top"""
    add(Rule((x - w / 2, ytop), (x + w / 2, ytop), t, dur=0.01, width=16, rgb=BAY))
    add(Rule((x - w / 2, ytop), (x - w / 2, ybot), t, dur=0.01, width=16, rgb=BAY))
    add(Rule((x + w / 2, ytop), (x + w / 2, ybot), t, dur=0.01, width=16, rgb=BAY))
    if label:
        add(Txt(label, x, ytop + 70 + lsize * 0.7, lsize, t, rgb=CREAM, font="sten", track=0.08))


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

    # ================================================================== 5A  line 73: THE FIRST REPORT'S SENTENCE (31 MAY 1992)
    x, y = ctx.st(5, 0)
    tin = L(73) - 0.6
    t_div = W(73, "diversion") - 0.05
    t_acc = W(73, "accounts") - 0.05
    pw, sz = 1950, 82
    lines = wrap_words(res, F.S5_DIV_QUOTE, sz, pw * 0.84, "mono")
    keyw = ("systematic", "diversion", "funds", "banking", "system", "individual", "accounts", "certain", "brokers")
    hi = []
    for i, s in enumerate(lines):
        ws = [w_.strip("“”.,").lower() for w_ in s.split()]
        k_ = next((w_ for w_ in ws if w_ in keyw), None)
        if k_ is not None:
            hi.append((i, W(73, k_) - 0.05))
    add(RecPage(x - 780, y - 20, pw, 1000, tin, lines, size=sz, header="JANAKIRAMAN COMMITTEE REPORT",
                footer=F.S5_DIV_FOOT, hi=hi, at=0, rows=6, rot=-0.8, hsize=84))
    tx_, ty_ = x + 700, y - 230
    add(SquareTank(tx_, ty_, 500, tin, tin, wall=40))
    add(Txt(F.S5_DIV_LABS[0], tx_, y - 540, 88, tin, rgb=CREAM, align="center", track=0.06))
    add(PipeRun([(tx_ + 250, ty_), (x + 1720, ty_)], tin, width=70, t_flow=tin - 0.6, dur=0.3, rim=18))
    bx_ = x + 1250
    add(PipeRun([(bx_, ty_ + 35), (bx_, y + 120)], tin, width=56, rim=16, draw_t=t_div, draw_dur=0.5, t_flow=t_div + 0.25,
                dur=0.5))
    add(PipeRun([(x + 930, y + 120), (x + 1570, y + 120)], tin, width=56, rim=16, draw_t=t_div + 0.35, draw_dur=0.5,
                t_flow=t_div + 0.7, dur=0.5))
    for k, xi in enumerate((x + 950, x + 1250, x + 1550)):
        add(PipeRun([(xi, y + 120), (xi, y + 250)], tin, width=44, rim=14, draw_t=t_div + 0.6, draw_dur=0.3,
                    t_flow=t_div + 1.0, dur=0.3, sfx=False))
        add(SquareTank(xi, y + 350, 200, tin, t_acc + 0.1 * k, wall=24, sfx=(k == 0)))
    add(Txt(F.S5_DIV_LABS[1], bx_, y + 560, 88, tin, rgb=CREAM, align="center", track=0.06))
    lit("DIVERTED", bx_ + 70, y - 20, 84, t_div + 0.2, rgb=ACCENT_LT, align="left", track=0.10)
    hold(L(73) + 0.5, E(73) - 0.05, x, y + 10, strength=0.24, dz=0.010)
    ctx.hop(5, 0, L(73) + 0.4)

    # ================================================================== 5B  lines 74-77: PROBLEM EXPOSURE, WHAT IT IS AND IS NOT
    x, y = ctx.st(5, 1)
    tin = L(74) - 0.6
    t_p0 = W(74, "total") - 0.05
    t_tot = W(74, "three") - 0.05
    t_out = W(75, "paid") - 0.05
    t_box = W(75, "paid") + 0.05
    t_open = W(75, "real") - 0.05
    t_not = W(76, "Not") - 0.05
    t_s1 = W(76, "profit") - 0.05
    t_s2 = W(76, "drop") - 0.05
    t_usd = W(77, "one") - 0.05
    add(Txt("THE COMMITTEE'S COUNT", x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    # the ledger of the three parts, then the sum
    for i, (fig, lab) in enumerate(F.S5_PARTS):
        yr = y - 470 + i * 110
        lit(fig, x - 1060, yr, 100, t_p0 + 0.18 * i, rgb=CREAM, font="fig", align="right", track=0.01)
        add(Txt(lab, x - 1010, yr, 84, tin, rgb=CMUTE, align="left", track=0.04))
    add(Rule((x - 1500, y - 205), (x + 110, y - 205), t_p0 + 0.5, dur=0.3, width=8, rgb=CREAM))
    add(ctx.Land(x - 1700, y - 55, 170, F.exposure, t_tot, fmt=lambda v: F.EXPO_S, rgb=ACCENT_LT, font="fig", align="left",
                 spin_from=tin))
    lit(F.S5_EXPO_LAB[0], x - 1700, y + 50, 92, t_tot, rgb=CREAM, align="left", track=0.05)
    add(Txt(F.S5_EXPO_LAB[1], x - 1700, y + 135, 80, tin, rgb=CMUTE, align="left", track=0.04))
    lit(F.S5_GROSS_NOTE, x - 1700, y + 215, 80, t_tot + 0.3, rgb=CMUTE, align="left", track=0.04)
    # what it is: bank money paid out, an EMPTY box in return
    bcx = x + 1375
    bay(add, bcx, y - 480, y + 330, 760, tin, F.S5_BAY)
    add(Txt(F.UNIT_S, x + 1000, y - 560, 84, tin, rgb=CREAM, align="left", track=0.05))
    add(Buckets(bcx - (6 * 98 - 14) / 2 + 42, y - 250, F.S5_EXPO_B, tin, t_tot + 0.05, t_tot + 0.9, r=42, cols=6, gap=14,
                empty_rgb=(126, 130, 132), keys=[(t_out + 0.8, -820, 0)]))
    add(Arrow((x + 990, y - 390), (x + 330, y - 390), t_out, dur=0.6, width=16, head=70, rgb=ACCENT_LT))
    lit(F.S5_OUT_S, x + 660, y - 420, 84, t_out, rgb=CREAM, align="center", track=0.08)
    add(EmptyBox([(t_box, x + 2300, y + 40), (t_box + 0.8, bcx, y + 40)], t_box, t_open, w=560, h=400, label=""))
    lit(F.S5_BACK_S, bcx + 25, y + 480, 88, t_open + 0.3, rgb=ACCENT_LT, align="center", track=0.05)
    # what it is not (struck through on the words)
    lit(F.S5_NOT_HEAD, x - 1700, y + 340, 90, t_not, rgb=CMUTE, align="left", track=0.10)
    n1, n2 = F.S5_NOT
    lit(n1, x - 1700, y + 470, 120, t_not, rgb=CREAM, align="left", track=0.04)
    lit(n2, x - 1050, y + 470, 120, t_not + 0.1, rgb=CREAM, align="left", track=0.04)
    w1 = kit.text_width(res, n1, 120, "cond", 0.04)
    w2 = kit.text_width(res, n2, 120, "cond", 0.04)
    add(Rule((x - 1725, y + 430), (x - 1700 + w1 + 25, y + 430), t_s1, dur=0.3, width=14, rgb=ACCENT_LT, sfx=True))
    add(Rule((x - 1075, y + 430), (x - 1050 + w2 + 25, y + 430), t_s2, dur=0.35, width=14, rgb=ACCENT_LT, sfx=True))
    # about $1.2 billion at the time (computed, dated)
    add(ctx.Land(x - 1700, y + 640, 140, 1.2, t_usd, decimals=1, prefix="≈ $", suffix=" BILLION", rgb=ACCENT_LT, font="fig",
                 align="left", spin_from=t_usd - 0.9))
    lit(F.S5_USD_SUB[0], x - 830, y + 580, 80, t_usd, rgb=CREAM, align="left", track=0.04)
    lit(F.S5_USD_SUB[1], x - 830, y + 665, 80, t_usd, rgb=CMUTE, align="left", track=0.04)
    hold(L(74) + 0.4, E(74), x - 60, y + 10, strength=0.24, dz=0.008, light=(x - 700, y - 200))
    hold(L(75) + 0.05, E(75), x + 80, y + 20, strength=0.24, dz=0.006, light=(x + 800, y))
    hold(L(76) + 0.05, E(77) - 0.1, x - 60, y + 40, strength=0.24, dz=0.008, light=(x - 600, y + 400))
    ctx.hop(5, 1, L(74) + 0.3)

    # ================================================================== 5C  lines 78-79: THE SPECIAL COURT ACT, 32 CBI CASES
    x, y = ctx.st(5, 2)
    tin = L(78) - 0.6
    t_aug = W(78, "ninety-two") - 0.05
    t_off = W(78, "offences") - 0.05
    t_32 = W(79, "thirty-two") - 0.05
    add(Txt(F.S5_ACT_HEAD, x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))

    def xm(m):
        return x - 1600 + m * 3200 / 24.0

    ay = y - 170
    add(Rule((xm(0), ay), (xm(24), ay), tin, dur=0.01, width=10, rgb=BAY))
    for m in range(0, 25, 3):
        big = m % 12 == 0
        add(Rule((xm(m), ay - (45 if big else 22)), (xm(m), ay + (45 if big else 22)), tin, dur=0.01, width=8 if big else 6,
                 rgb=BAY))
    for (m, lab) in ((6, "1991"), (18, "1992")):
        add(Txt(lab, xm(m), ay + 135, 90, tin, rgb=CMUTE, font="sten", track=0.06))
    m0, m1, ma = F.S5_WIN_M
    add(FlowChannel(xm(m0), xm(m1), ay, 80, tin, t_off, dur=0.9, dir=1, rim=16, speed=200.0, dry_rgb=(126, 130, 132)))
    lit(F.S5_WINDOW, (xm(m0) + xm(m1)) / 2, ay - 120, 88, t_off, rgb=CREAM, align="center", track=0.04)
    xa = xm(ma)
    add(Rule((xa, ay - 170), (xa, ay + 60), t_aug, dur=0.3, width=12, rgb=ACCENT_LT))
    add(Ping(xa, ay, t_aug + 0.05, r=110))
    lit(F.S5_ACT_D, xa + 50, ay - 190, 90, t_aug, rgb=ACCENT_LT, align="left", track=0.04)
    lit(F.S5_ACT_FORCE, xa + 50, ay - 105, 80, t_aug, rgb=CREAM, align="left", track=0.04)
    add(FileGrid(x - 1600, y + 130, F.S5_CASES, 8, tin, t_32, t_32 + 0.6, w=130, h=86, gap=30))
    add(ctx.Land(x - 150, y + 450, 260, F.S5_CASES, t_32, rgb=ACCENT_LT, font="fig", align="left", spin_from=tin))
    lit(F.S5_CASES_LAB, x - 150, y + 560, 96, t_32, rgb=CREAM, align="left", track=0.05)
    add(Txt(F.S5_CASES_SRC, x - 150, y + 650, 80, tin, rgb=CMUTE, align="left", track=0.04))
    hold(L(78) + 0.35, E(79) - 0.05, x, y + 20, strength=0.24, dz=0.010)
    ctx.hop(5, 2, L(78) + 0.25)

    # ================================================================== 5D  lines 80-83: WHY NOBODY CAUGHT IT (the final report)
    x, y = ctx.st(5, 3)
    tin = L(80) - 0.6
    t_led = W(80, "ledger") - 0.1
    t_hand = W(80, "hand") - 0.05
    t_bay = W(81, "parking") - 0.1
    t_park = W(82, "park") - 0.05
    t_fine = W(82, "fine") - 0.05
    t_ink = W(83, "no inkling") - 0.05
    add(Txt(F.S5_HEAD_D, x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S5_LEDGER_HEAD, x - 1630, y - 520, 90, tin, rgb=CREAM, align="left", track=0.05))
    add(HandLedger(x - 880, y - 20, 1500, 860, tin, t_led, dur=2.0))
    lit(F.S5_MANUAL, x - 1630, y + 530, 84, t_hand, rgb=CREAM, align="left", track=0.04)
    bxc, byc = x + 900, y - 80
    for (a_, b_) in (((bxc - 650, byc - 380), (bxc + 650, byc - 380)), ((bxc - 650, byc - 380), (bxc - 650, byc + 380)),
                     ((bxc + 650, byc - 380), (bxc + 650, byc + 380)), ((bxc - 650, byc + 380), (bxc + 650, byc + 380))):
        add(Rule(a_, b_, tin, dur=0.01, width=18, rgb=BAY))           # a plain painted bay on the roof, from arrival
    add(HatchBay(bxc, byc, 1300, 760, t_bay, F.S5_NOPARK, size=110))
    lit(F.S5_IMAGE_LAB, bxc, y - 520, 88, t_bay, rgb=CREAM, align="center", track=0.05)
    add(Buckets(x + 2350, byc + 200, 1, t_park - 0.35, t_park - 0.35, t_park - 0.34, r=110, cols=1, gap=0,
                keys=[(t_park + 0.5, -1450, 0)]))
    add(TicketSlip(bxc + 240, byc + 250, t_fine, F.S5_FINE, w=300, h=210, rot=10.0))
    i2, i3 = F.S5_INKLING_SUB
    add(Tag(x + 250, y + 520, 1360, 340, t_ink - 0.15, t_ink, F.S5_INKLING, [i2, i3], size=110, sub_size=84,
            title_early=False, string=False))
    hold(L(80) + 0.35, E(80), x - 300, y + 20, strength=0.24, dz=0.006, light=(x - 900, y))
    ctx.frame(L(81) + 0.1, x - 60, y + 20, zoom=0.885, strength=0.24, light=(x + 400, y))
    hold(L(82) + 0.05, E(83) - 0.1, x + 60, y + 40, strength=0.24, dz=0.008, light=(x + 700, y + 100))
    ctx.hop(5, 3, L(80) + 0.25)

    # ================================================================== 5E  lines 84-86: THE COURTS (court outcomes only)
    x, y = ctx.st(5, 4)
    tin = L(84) - 0.6
    t_c = (W(84, "nineteen") - 0.05, W(85, "thirty-first") - 0.05, W(86, "January") - 0.05)
    add(Txt(F.S5_COURT_HEAD, x - 1700, y - 640, 104, tin, rgb=CMUTE, align="left", track=0.08))
    # the timeline strip, to scale (1 Jan 1999 .. 30 Jun 2003)
    sy = y + 330
    ya0 = 1999.0
    k_ = 3200 / 4.5

    def xd(d):
        return x - 1600 + (d.year + (d.timetuple().tm_yday - 1) / 365.25 - ya0) * k_

    add(Rule((x - 1600, sy), (x + 1600, sy), tin, dur=0.01, width=8, rgb=(200, 194, 180)))
    for yr in F.S5_COURT_YEARS:
        xx = x - 1600 + (yr - ya0) * k_
        add(Rule((xx, sy - 26), (xx, sy + 26), tin, dur=0.01, width=6, rgb=(200, 194, 180)))
        add(Txt(str(yr), xx, sy + 110, 84, tin, rgb=CMUTE, align="center", track=0.04))
    cw, ch_ = 1100, 500
    for k, ((date_s, r1, r2), d, tp) in enumerate(zip(F.S5_COURT_CARDS, F.S5_COURT_DATES, t_c)):
        cx_ = x + (k - 1) * 1180
        add(CourtCard(cx_, y - 170, cw, ch_, tin, tp, date_s, [r1, r2]))
        ex = xd(d)
        add(Ring(ex, sy, 22, tin, width=6, rgb=(200, 194, 180), dur=0.01))
        add(Ring(ex, sy, 22, tp, width=14, rgb=CREAM, dur=0.4))
        add(Rule((cx_, y - 170 + ch_ / 2 + 10), (ex, sy - 30), tp, dur=0.4, width=5, rgb=CREAM))
    add(Txt(F.S5_COURT_SRC, x - 1700, y + 600, 80, tin, rgb=CMUTE, align="left", track=0.04))
    ctx.frame(L(84) + 0.2, x, y + 30, zoom=0.885, strength=0.22)
    ctx.frame(E(86) - 0.05, x, y + 30, zoom=0.885, strength=0.22)
    ctx.hop(5, 4, L(84) + 0.1)

    # ================================================================== 5F  line 87: SLOW AND FAST
    x, y = ctx.st(5, 5)
    tin = L(87) - 0.6
    t_slow = W(87, "slowly") - 0.05
    t_fast = W(87, "faster") - 0.1
    t_nx = W(87, "faster")
    y0, y1 = F.S5_CAL_YEARS
    cx_ = x - 1250
    yrs = [(tin, str(y0)), (t_slow, str(F.S5_COURT_DATES[0].year)), (t_slow + 0.95, str(y1))]
    add(FlipCalendar(cx_, y - 60, 700, 600, tin, yrs, flip_dur=0.8))
    lit(F.S5_SLOW, cx_, y + 430, 120, t_slow, rgb=CREAM, font="sten", align="center", track=0.08)
    add(Txt(F.S5_SLOW_NOTE, cx_, y + 540, 84, tin, rgb=CMUTE, align="center", track=0.05))
    vx = x + 250
    add(PipeRun([(x - 500, y - 60), (x + 1720, y - 60)], tin - 0.4, width=90, rim=22, t_flow=tin - 0.4, dur=0.3, speed=200.0,
                fast_t=t_fast, fast=6.0, sfx=False))                  # no cue: line 86 (5E) is still being spoken
    add(ValveWheel(vx, y - 60, 230, tin, t_fast, speed=1100.0))
    lit(F.S5_FAST, vx, y + 430, 120, t_fast, rgb=ACCENT_LT, font="sten", align="center", track=0.08)
    add(Txt(F.S5_FAST_NOTE, vx, y + 540, 84, tin, rgb=CMUTE, align="center", track=0.05))
    lit(F.NEXT_VI, x + 1020, y + 330, 96, t_nx, rgb=CREAM, align="left", track=0.06)
    add(Arrow((x + 1020, y + 430), (x + 1700, y + 430), t_nx + 0.1, dur=0.45, width=18, head=90, rgb=ACCENT_LT))
    hold(L(87) + 0.3, E(87) - 0.15, x, y + 20, strength=0.24, dz=0.006)
    ctx.hop(5, 5, L(87) + 0.2)
    add(Veil(ctx.board, x - 1900, y - 900, x + 1900, y + 900, E(87) + 0.1, strength=0.30))
