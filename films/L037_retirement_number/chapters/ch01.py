"""Chapter 1  I · WHERE 4% CAME FROM  (lines 1-25: the hook, then Bengen's 1994 test, how the rule really works, what he
found, and the Trinity study of 1998). Shelf 1 (the top row, y = 0), running LEFT -> RIGHT: stations 1A..1F at
x = 0, 5400 ... 27,000.

Stations (ctx.st(1, k), k = 0..5 in visiting order):
    A k=0  lines 1-6    FRAME 0, the hook, TRUE SCALE (ONE GLASS = ONE YEAR OF SPENDING): HOW MUCH DO YOU NEED / TO
                        RETIRE? sign-written big; on an oak ledge row A: 25 hourglasses (THE 4% RULE · 25× · ₹1.5 CRORE);
                        on the shelf row B: 33⅓ hourglasses (INDIA STUDIES: 3% · 33⅓× · ₹2 CRORE), a tick at 28.6 (3.5%);
                        the unit card; $1,000,000 lands on "million"; on "gap" 8⅓ GHOST glasses appear at row A's end, a
                        bracket and ₹50 LAKH over them.
    B k=1  lines 7-10   THREE OPEN QUESTIONS: three glasses under linen drapes with the letters A B C, a question card
                        above each arriving on its word (A WHICH START YEARS NEARLY FAILED? -> III, B WHY DOES ONE INDIAN
                        STUDY LAND BELOW 4%? -> V, C THREE LEVERS ... -> VI). Stages 2-4 lift a NEW Drape(..., lift_t=)
                        where each is answered (the drapes of 1B stay on: the film moves on).
    C k=2  lines 11-14  THE PAPER AND THE TEST: a RECREATION title page (Journal of Financial Planning, October 1994;
                        "Determining Withdrawal Rates Using Historical Data"; William P. Bengen), highlighted on "paper"
                        and "Bengen"; 51 lands on "fifty-one" and a notched oak ruler counts 51 start years 1926 -> 1976;
                        the test card HALF US STOCKS · HALF US TREASURY NOTES on "half".
    D k=3  lines 15-17  THE RULE, YEAR BY YEAR (₹ ILLUSTRATION, 6% inflation): the pot (a tube graduated in 25 years of
                        spending, ₹1.5 CRORE AT THE START); on "four percent" sand pours into YEAR 1 (₹6.00 LAKH), on
                        "last year's" into YEAR 2 (₹6.36 LAKH, +6%), on "inflation" YEAR 3 (₹6.74 LAKH); Bengen's own
                        sentence on a RECREATION page; on "Not" the card 4% OF WHAT'S LEFT is struck through.
    E k=4  lines 18-21  THE 51 RESULTS, SORTED BY RESULT (honest: only the 1966 height and the count at the cap are in the
                        text): 40 tubes full to the chart's 50-year top, 10 with a pale range 33-50, the shortest at 33
                        (ringed: 1966 · THE SHORTEST); the 30-year goal line; 4¼%: AS LITTLE AS 28 (a pale dashed tube);
                        his "absolutely safe" sentence on a RECREATION slip.
    F k=5  lines 22-25  TRINITY UNIVERSITY: a 5 x 5 rack of small tubes filled to each share of past 30-year periods that
                        lasted (their 1999 update), the 4% column lit, 95% (the 1998 study, half stocks) lands; 43 PAST
                        PERIODS COUNTED · NOT A FORECAST; NEXT: II · THE 25× SHORTCUT and the gold arrow out RIGHT.
Every number comes from ctx.F (facts.py). Facts land at once (Land, no roll), as cards lit on their words, or are static
at frame 0. Nothing here is added after E(25) + 0.4; scene.py adds the turn (U1, J2).
"""
import kit
from kit import Txt

from items import (CMUTE, CREAM, INK, MUTE, SAND_DEEP, SAND_LT, Arrow, Bracket, Card, FracTxt, GlassRow, LitTxt, LyingGlass,
                   NotchRuler, OakLedge, Paint, PctGrid, Ping, Pour, RecPage, Ring, Rule, SandTube, TubeRow, Veil,
                   wrap_words)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    res = doc.res()
    Z = 0.885
    SY = ctx.SHELF_Y                                       # the shelf's top surface (relative to the row's y)

    def hold(t_a, t_b, x, y, z=Z, strength=0.26, light=None, dz=0.012, dx=30.0):
        """arrive on (x, y) at t_a and drift slowly until t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light)
        if t_b > t_a + 0.6:
            ctx.frame(t_b, x + dx, y - 10, zoom=z + dz, strength=strength, light=light)

    def tw(s, size, font="cond", track=0.04):
        return kit.text_width(res, s, size, font, track)

    # ================================================================== 1A  lines 1-6: THE HOOK (frame 0), true scale
    x, y = ctx.st(1, 0)
    P, GW, GH = 112.0, 96.0, 200.0                          # one glass = one year of spending (same size in both rows)
    x0 = x - 1850.0                                        # the first glass's centre
    ya, yb = y + 60.0, y + SY                              # row A stands on an oak ledge, row B on the shelf
    add(OakLedge(x - 1950, x + 1950, ya, -1.0))
    rowA = add(GlassRow(x0, ya, F.GLASSES_A, -1.0, -1.0, w=GW, h=GH, pitch=P, glow_t=W(3, "twenty") - 0.1, sfx=False))
    add(GlassRow(x0 + 25 * P, ya, F.GLASSES_GAP, W(6, "gap") - 0.25, 1e9, w=GW, h=GH, pitch=P, sfx=False))   # 8⅓ ghosts
    rowB = add(GlassRow(x0, yb, F.GLASSES_B, -1.0, -1.0, w=GW, h=GH, pitch=P, glow_t=W(5, "thirty") - 0.1, sfx=False))
    # the question (the title's), sign-written big; the last line in gold
    add(Txt(F.HOOK_Q[0], x - 1840, y - 662, 155, -1.0, rgb=CREAM, font="fig", align="left", track=0.01, max_w=2250))
    add(Txt(F.HOOK_Q[1], x - 1840, y - 512, 155, -1.0, rgb=SAND_LT, font="fig", align="left", track=0.01, max_w=2250))
    add(Txt(F.HOOK_NOTE.replace("AN EXAMPLE HOUSEHOLD · ", ""), x - 1840, y - 428, 80, -1.0, rgb=CMUTE, align="left",
            track=0.04, max_w=2250))
    # the unit card (top right): ONE GLASS = ONE YEAR OF SPENDING
    add(Card(x + 330, y - 590, 1550, 310, -1.0, W(2, "fifty") - 0.05, F.UNIT_S, [F.UNIT_IN, F.UNIT_US], size=84,
             sub_size=84, title_rgb=INK, title_lit=True))
    # row A's label line: THE 4% RULE  25×  ₹1.5 CRORE  ($1,000,000)
    lx, ly = x - 1840, y - 285
    add(Txt(F.ROW_A_HEAD, lx, ly - 30, 96, -1.0, rgb=CREAM, align="left", track=0.06))
    ax_ = lx + tw(F.ROW_A_HEAD, 96, track=0.06) + 70
    add(Txt(F.ROW_A_X, ax_, ly, 160, -1.0, rgb=SAND_LT, font="fig", align="left", track=0.01))
    ax2 = ax_ + tw(F.ROW_A_X, 160, "fig", 0.01) + 90
    add(Txt(F.ROW_A_SUM, ax2, ly, 160, -1.0, rgb=SAND_LT, font="fig", align="left", track=0.01))
    ax3 = ax2 + tw(F.ROW_A_SUM, 160, "fig", 0.01) + 70
    add(Paint("· " + F.ROW_A_USD, ax3, ly - 30, 96, W(4, "million") - 0.35, lit_t=W(4, "million") - 0.05, rgb=CREAM,
              align="left", track=0.04))
    add(Ping(ax_ + 120, ly - 60, W(3, "twenty") + 0.05, r=150))
    add(Ping(ax2 + 380, ly - 60, W(3, "point") + 0.05, r=170))
    # row B's label line: INDIA STUDIES: 3%  33⅓×  ₹2 CRORE, and the study's note
    ly2 = y + 468
    add(Txt(F.ROW_B_HEAD, lx, ly2 - 30, 96, -1.0, rgb=CREAM, align="left", track=0.06))
    bx_ = lx + tw(F.ROW_B_HEAD, 96, track=0.06) + 70
    add(FracTxt(F.ROW_B_X[0], F.ROW_B_X[1], bx_, ly2, 170, -1.0, rgb=SAND_LT))
    bx2 = bx_ + tw("33⅓×0", 170, "fig", 0.01) + 40
    add(Txt(F.ROW_B_SUM, bx2, ly2, 170, -1.0, rgb=SAND_LT, font="fig", align="left", track=0.01))
    add(Ping(bx_ + 170, ly2 - 60, W(5, "thirty") + 0.05, r=150))
    add(Ping(bx2 + 300, ly2 - 60, W(5, "two crore") + 0.05, r=160))
    nx = x + 660
    for k_, s_ in enumerate(F.ROW_B_NOTE):
        add(Paint(s_, nx, y + 355 + 90 * k_, 80, W(5, "Studies") - 0.3, lit_t=W(5, "Studies"), rgb=CMUTE, align="left",
                  track=0.03, max_w=1180))
    tx35 = x0 - P / 2 + F.GLASSES_B_TOP * P
    add(Rule((tx35, y + 548), (tx35, y + 592), W(5, "Studies"), dur=0.2, width=14, rgb=SAND_LT))
    # the gap: 8⅓ ghost glasses at row A's end, a bracket over them, ₹50 LAKH
    gx0, gx1 = x0 - P / 2 + 25 * P, x0 - P / 2 + F.GLASSES_B * P
    add(Bracket(gx0 + 6, gx1 - 6, ya - GH - 40, W(6, "gap") - 0.05, tick=34, width=12))
    add(Txt(F.GAP_S, (gx0 + gx1) / 2, ya - GH - 85, 150, W(6, "fifty") - 0.05, rgb=SAND_LT, font="fig", track=0.01))
    add(Txt(F.GAP_SUB, gx0 + 60, ya - GH - 85, 84, W(6, "gap") - 0.05, rgb=CMUTE, align="right", track=0.10))
    add(Ping((gx0 + gx1) / 2, ya - GH - 140, W(6, "fifty") + 0.05, r=200))
    hold(-1.0, L(3) - 0.2, x + 10, y - 10, z=0.872, strength=0.20, dz=0.008)
    ctx.frame(L(3) + 0.2, x - 20, y - 60, zoom=0.882, strength=0.24, light=(x - 600, y - 200))
    ctx.frame(E(4) - 0.2, x - 20, y - 50, zoom=0.884, strength=0.24, light=(x - 600, y - 200))
    ctx.frame(L(5) + 0.2, x - 10, y + 30, zoom=0.882, strength=0.24, light=(x - 300, y + 500))
    hold(L(6) + 0.1, E(6) - 0.1, x + 20, y - 10, z=0.878, strength=0.24, light=(x + 1000, y - 100), dz=0.006)

    # ================================================================== 1B  lines 7-10: THREE OPEN QUESTIONS (drapes)
    x, y = ctx.st(1, 1)
    tin = L(7) - 0.6
    add(Txt(F.LOOPS_HEAD, x - 1840, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Paint(F.ASSUME_HEAD, x + 1830, y - 640, 96, tin, lit_t=W(8, "history") - 0.1, ghost=True, rgb=SAND_LT,
              align="right", track=0.06))
    words = [(8, "broke"), (9, "lower"), (10, "matter")]
    ctx.loops = []
    for i, ((letter, q1, q2, ans), (li, wd)) in enumerate(zip(F.LOOPS, words)):
        dx = x - 1200 + i * 1200
        t_l = W(li, wd)
        ctx.loops.append(add(LyingGlass(dx, y + SY, 460, 1000, tin, letter, lit_t=t_l - 0.05)))
        add(Card(dx - 540, y - 190, 1080, 460, tin, t_l - 0.05, "QUESTION " + letter, [q1, q2, ans], size=92, sub_size=86,
                 sub_rgb=INK, title_rgb=SAND_DEEP))
        add(Ping(dx, y + SY - 300, t_l + 0.05, r=220))
    hold(L(7) + 0.45, E(7), x, y, strength=0.24, dz=0.008, dx=10)
    ctx.frame(W(8, "broke") + 0.2, x - 40, y, zoom=0.887, strength=0.26, light=(x - 1200, y))
    ctx.frame(W(9, "lower") + 0.2, x, y, zoom=0.887, strength=0.26, light=(x, y))
    hold(W(10, "matter") + 0.2, E(10) - 0.1, x + 40, y, z=0.887, strength=0.26, light=(x + 1200, y), dz=0.004, dx=10)

    # ================================================================== 1C  lines 11-14: THE PAPER AND THE TEST
    x, y = ctx.st(1, 2)
    tin = L(11) - 0.6
    psz = 92
    title_lines = wrap_words(res, F.PAPER_TITLE, psz, 1480 * 0.84, "serif")
    page_lines = [F.PAPER_JOURNAL, ""] + title_lines + ["", F.PAPER_BY]
    add(RecPage(x - 1060, y - 20, 1480, 1560, tin, page_lines, size=psz, header=F.PAPER_HEAD, footer=F.PAPER_FOOT,
                hi=[(2, W(11, "paper") - 0.05), (len(title_lines) + 3, W(12, "Bengen") - 0.05)], at=0, rows=13, rot=-1.0,
                hsize=76))
    rx = x + 250
    add(Txt("HOW HE TESTED IT", rx, y - 640, 112, E(12) - 0.8, rgb=CMUTE, align="left", track=0.10))
    add(ctx.Land(rx, y - 290, 330, 51, W(13, "fifty") - 0.05, rgb=SAND_LT, font="fig", align="left"))
    add(Paint("START YEARS", rx + 560, y - 420, 110, W(13, "fifty") - 0.25, lit_t=W(13, "fifty") - 0.05, rgb=CREAM,
              align="left", track=0.06))
    add(Paint("ONE RETIREMENT EACH", rx + 560, y - 310, 88, W(13, "fifty") - 0.25, lit_t=W(13, "fifty") - 0.05, rgb=CMUTE,
              align="left", track=0.06))
    add(NotchRuler(rx + 60, x + 1780, y - 110, 51, E(12) - 0.7, W(13, "every") - 0.1, W(13, "fifty") + 0.05,
                   labels={0: str(F.YEARS_FIRST), 50: str(F.YEARS_LAST)}, label_size=88))
    add(Card(rx - 20, y + 360, 1590, 330, W(14, "half") - 0.25, W(14, "half") - 0.05, F.TEST_MIX, list(F.TEST_MIX_SUB), size=88,
             sub_size=80, title_rgb=INK))
    hold(L(11) + 0.45, E(12) - 1.3, x - 1060, y - 280, z=1.28, strength=0.30, light=(x - 1060, y - 300), dz=0.03, dx=10)
    hold(L(13) + 0.2, E(14) - 0.1, x + 20, y - 20, z=0.887, strength=0.26, light=(x + 900, y - 100), dz=0.006, dx=10)

    # ================================================================== 1D  lines 15-17: THE RULE, YEAR BY YEAR (₹ ILLUSTRATION)
    x, y = ctx.st(1, 3)
    tin = L(15) - 0.6
    add(Txt("THE RULE, YEAR BY YEAR", x - 1840, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.RULE_NOTE, x - 1840, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03, max_w=2400))
    px_, ph = x - 1520, 1150.0
    t_p1, t_p2, t_p3 = W(15, "four") + 0.05, W(16, "last") - 0.05, W(16, "inflation") - 0.05
    lv0 = 1.0
    lv1 = lv0 - F.RULE_W[0] / F.RULE_POT
    lv2 = lv1 - F.RULE_W[1] / F.RULE_POT
    lv3 = lv2 - F.RULE_W[2] / F.RULE_POT
    add(SandTube(px_, y + SY, 300, ph, tin, keys=[(tin, lv0), (t_p1 + 0.1, lv0), (t_p1 + 0.8, lv1), (t_p2 + 0.1, lv1),
                                                  (t_p2 + 0.8, lv2), (t_p3 + 0.1, lv2), (t_p3 + 0.8, lv3)],
                 ticks=25, major=5))
    add(Txt("THE POT · 25 YEARS OF SPENDING", x - 1840, y - 465, 84, tin, rgb=CREAM, align="left", track=0.04))
    add(Txt(F.RULE_POT_S, x - 1840, y - 385, 84, tin, rgb=SAND_LT, align="left", track=0.04))
    mxs = [x - 870, x - 295, x + 280]
    ytop_pot = y + SY - ph
    for k, (mx, t_p, lab) in enumerate(zip(mxs, (t_p1, t_p2, t_p3), F.RULE_W_S)):
        lvl = F.RULE_W[k] / (7.5 * F.LAKH)                  # the three measures share one scale (to ₹7.5 lakh)
        add(SandTube(mx, y + SY, 220, 560, tin, keys=[(tin, 0.0), (t_p + 0.15, 0.0), (t_p + 0.85, lvl)], ticks=15, major=5))
        add(Txt(f"YEAR {k + 1}", mx, y + 30, 88, tin, rgb=CREAM, track=0.08))
        add(Paint(lab, mx, y + 140, 88, t_p + 0.4, lit_t=t_p + 0.6, rgb=SAND_LT, font="fig", track=0.0, max_w=520))
        add(Pour((px_ + 60, ytop_pot + 40), (mx, y + SY - 520), t_p, dur=0.9, width=14))
        if k > 0:
            add(Txt(F.RULE_STEP, (mxs[k - 1] + mx) / 2, y + 390, 84, t_p + 0.3, rgb=SAND_LT, track=0.02))
            add(Arrow(((mxs[k - 1] + mx) / 2 - 110, y + 430), ((mxs[k - 1] + mx) / 2 + 110, y + 430), t_p + 0.3, dur=0.3,
                      width=10, head=46, rgb=SAND_LT))
    add(Card(x - 860, y - 300, 1180, 230, W(17, "Not") - 0.2, W(17, "Not") - 0.05, F.RULE_NOT, [F.RULE_NOT_SUB], size=96,
             sub_size=80, title_rgb=INK))
    add(Rule((x - 840, y - 318), (x + 300, y - 288), W(17, "whatever") - 0.05, dur=0.35, width=16, rgb=(178, 60, 40)))
    qsz = 66
    qlines = wrap_words(res, F.HOW_QUOTE, qsz, 1180 * 0.84, "serif")
    add(RecPage(x + 1240, y - 110, 1180, 1300, tin, qlines, size=qsz, header="W. BENGEN · OCT 1994",
                footer="RECREATION · HIS WORDS", hi=[(0, W(16, "After") - 0.05), (len(qlines) - 1, W(16, "plus") - 0.05)],
                at=0, rows=12, rot=0.8, hsize=76))
    hold(L(15) + 0.45, E(15), x - 30, y, strength=0.26, light=(x - 900, y + 200), dz=0.006, dx=10)
    hold(L(16) + 0.1, E(16), x, y, z=0.887, strength=0.26, light=(x + 300, y), dz=0.004, dx=10)
    hold(L(17) + 0.05, E(17) - 0.1, x - 20, y - 20, z=0.888, strength=0.26, light=(x - 300, y - 200), dz=0.006)

    # ================================================================== 1E  lines 18-21: THE 51 RESULTS (sorted, honest)
    x, y = ctx.st(1, 4)
    tin = L(18) - 0.6
    add(Txt(F.RES_HEAD, x - 1840, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.RES_SORT, x - 1840, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.04, max_w=2700))
    k_yr, pitch = 22.0, 46.0
    t0x = x - 1560.0
    items_ = [("full", F.RES_CAP)] * F.RES_AT_CAP + [("range", (F.RES_SHORT, F.RES_CAP))] * F.RES_MID + [("short", F.RES_SHORT)]
    t_fill = W(18, "result") - 0.1
    tr = add(TubeRow(t0x, y + SY, items_, tin, t_fill, w=34, pitch=pitch, px_per_year=k_yr, cap=F.RES_CAP, stagger=0.022,
                     range_t=W(18, "thirty") - 0.1))
    gy = tr.y_of(30)
    add(Rule((t0x - 60, gy), (t0x + 52 * pitch, gy), tin, dur=0.01, width=8, rgb=(236, 232, 216), dash=(30, 20)))
    add(Txt("30 YRS", x - 1840, gy + 30, 80, tin, rgb=CREAM, align="left", track=0.04))
    add(Txt("50+", x - 1840, tr.y_of(50) + 30, 80, tin, rgb=CMUTE, align="left", track=0.04))
    add(Paint(F.RES_CAP_S, t0x, tr.y_of(50) - 80, 80, t_fill + 0.4, lit_t=t_fill + 0.9, rgb=CREAM, align="left", track=0.03))
    xs_short = tr.x(F.BENGEN["n_start_years"] - 1)
    add(Paint(str(F.RES_SHORT), xs_short, tr.y_of(F.RES_SHORT) - 80, 100, W(18, "thirty") - 0.2,
              lit_t=W(18, "thirty") - 0.05, rgb=SAND_LT, font="fig", track=0.0))
    add(Ring(xs_short, tr.y_of(F.RES_SHORT) + 140, 120, W(19, "sixty") - 0.05, width=12, ry=260))
    cx_ = x + 950
    add(Paint(F.RES_WORST, cx_, y + 185, 150, W(19, "sixty") - 0.25, lit_t=W(19, "sixty") - 0.05, rgb=SAND_LT, font="fig",
              align="left", track=0.0))
    add(Paint(F.RES_WORST_SUB + " · " + F.RES_SHORT_S, cx_, y + 280, 84, W(19, "sixty") - 0.25, lit_t=W(19, "sixty") - 0.05,
              rgb=CREAM, align="left", track=0.04))
    add(Paint(F.RES_MID_S[0], cx_, y - 50, 84, t_fill + 0.6, lit_t=W(18, "thirty"), rgb=CREAM, align="left", track=0.03,
              max_w=900))
    add(Paint(F.RES_MID_S[1], cx_, y + 35, 84, t_fill + 0.6, lit_t=W(18, "thirty"), rgb=CMUTE, align="left", track=0.03,
              max_w=900))
    add(TubeRow(x + 880, y + SY, [("alt", F.BENGEN_425["shortest"])], W(20, "quarter") - 0.3, W(20, "twenty") - 0.2,
                w=34, pitch=pitch, px_per_year=k_yr, cap=F.RES_CAP, sfx=False))
    add(Paint(F.RES_425, cx_, y + 430, 100, W(20, "quarter") - 0.3, lit_t=W(20, "twenty") - 0.05, rgb=CREAM, align="left",
              track=0.03, max_w=900))
    add(Paint(F.RES_425_SUB, cx_, y + 525, 84, W(20, "quarter") - 0.3, lit_t=W(20, "twenty") - 0.05, rgb=CMUTE,
              align="left", track=0.03, max_w=900))
    ssz = 64
    slines = wrap_words(res, F.SAFE_QUOTE, ssz, 900 * 0.84, "serif")
    add(RecPage(x + 1370, y - 485, 900, 650, W(21, "Three") - 0.3, slines, size=ssz, header="BENGEN · 1994",
                footer="RECREATION", hi=[(0, W(21, "absolutely") - 0.05), (len(slines) - 1, W(21, "guide") - 0.1)],
                at=0, rows=7, rot=1.0, hsize=72, lead=1.38))
    hold(L(18) + 0.45, E(18), x - 20, y, strength=0.26, light=(x - 600, y + 100), dz=0.006, dx=10)
    ctx.frame(W(19, "sixty") + 0.2, x + 10, y, zoom=0.887, strength=0.26, light=(x + 800, y + 100))
    hold(L(20) + 0.1, E(20), x + 20, y + 10, z=0.887, strength=0.26, light=(x + 1000, y + 250), dz=0.003, dx=10)
    hold(L(21) + 0.05, E(21) - 0.1, x + 30, y - 10, z=0.887, strength=0.26, light=(x + 1300, y - 350), dz=0.003, dx=10)

    # ================================================================== 1F  lines 22-25: TRINITY UNIVERSITY (the grid), 95%
    x, y = ctx.st(1, 5)
    tin = L(22) - 0.6
    add(Txt("TRINITY UNIVERSITY", x - 1840, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt("SHARE OF PAST 30-YEAR PERIODS THAT LASTED", x - 1840, y - 560, 84, tin, rgb=CREAM, align="left", track=0.04))
    gx0, gy0, cw, chh = x - 960, y - 210, 330, 200
    add(PctGrid(gx0, gy0, F.TRIN_VALUES, tin, L(22) + 0.6, cell_w=cw, cell_h=chh, tube_w=54, tube_h=160, hi_col=1,
                hi_t=W(23, "four") - 0.05, show_vals=(1,), val_t=W(23, "survived") - 0.1, val_size=80, dim_t=W(23, "four"),
                tray=(gx0 - 230, gy0 - 170, gx0 + 4 * cw + 230, gy0 + 4 * chh + 150)))
    add(Txt("WITHDRAWAL:", x - 1840, gy0 - 230, 80, tin, rgb=CMUTE, align="left", track=0.04))
    for k, s in enumerate(F.TRIN_COL_S):
        add(Txt(s, gx0 + k * cw, gy0 - 230, 88, tin, rgb=CREAM, track=0.02))
    for r, s in enumerate(F.TRIN_ROW_S):
        add(Txt(s, x - 1840, gy0 + r * chh + 28, 80, tin, rgb=CREAM, align="left", track=0.03, max_w=600))
    add(Txt(F.TRIN_AXIS_R, x - 1840, gy0 - 130, 72 + 8, tin, rgb=CMUTE, align="left", track=0.03))
    add(Ring(gx0 + cw, gy0 + 2 * chh, 120, W(23, "ninety") - 0.05, width=12, ry=120))
    rx = x + 700
    add(ctx.Land(rx, y - 170, 260, 95, W(23, "ninety") - 0.05, suffix="%", rgb=SAND_LT, font="fig", align="left"))
    for k_, s_ in enumerate(F.TRIN_98_SUB):
        add(Paint(s_, rx, y - 70 + 85 * k_, 80, W(23, "ninety") - 0.25, lit_t=W(23, "ninety") - 0.05, rgb=CREAM, align="left",
                  track=0.03, max_w=1120))
    add(Card(rx, y + 250, 1110, 400, tin, None, "COOLEY, HUBBARD & WALZ", ["AAII JOURNAL · FEB 1998",
             "GRID: THEIR 1999 UPDATE,", "US DATA 1926–1997"], size=86, sub_size=80, title_rgb=INK, subs_early=True))
    for k_, s_ in enumerate(F.TRIN_COUNT):
        add(Paint(s_, rx, y + 530 + 85 * k_, 84, W(24, "count") - 0.3, lit_t=W(24, "count") - 0.05, rgb=SAND_LT,
                  align="left", track=0.03, max_w=1120))
    add(Paint(F.NEXT_II[0] + " · " + F.NEXT_II[1], x + 1830, y - 640, 96, W(25, "come") - 0.4, lit_t=W(25, "come") - 0.2,
              rgb=SAND_LT, align="right", track=0.05))
    add(Arrow((x + 900, y - 560), (x + 1830, y - 560), W(25, "come") - 0.2, dur=0.5, width=16, head=80, rgb=SAND_LT))
    hold(L(22) + 0.45, E(22), x - 30, y, strength=0.26, light=(x - 500, y), dz=0.006, dx=10)
    ctx.frame(W(23, "four") + 0.2, x, y, zoom=0.887, strength=0.26, light=(x - 300, y + 100))
    hold(L(24) + 0.05, E(25) - 0.15, x + 30, y, z=0.887, strength=0.26, light=(x + 900, y + 100), dz=0.004, dx=10)
    add(Veil(ctx.board, x - 2400, y - 1000, x + 2400, y + 1000, E(25) + 0.1, strength=0.30))
