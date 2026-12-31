"""Chapter 6  VI · THE LEVERS AND THE LESSON  (lines 87-107: three things matter more than the number -> OPEN QUESTION C
answered; lever 1 flexibility: Bengen (Oct 1994): his 1929 retiree who cut the 1930 withdrawal by 5% had 20% more wealth
by 1949; Morningstar (published 3 Dec 2025): 3.9% for steady inflation-adjusted spending, flexible methods up to 5.7%;
the trade-off: spending that moves; Bengen: spending is what the client controls (RECREATION, exact); lever 2 other
income: at a 4% start every ₹1 lakh a year cuts the pot by ₹25 lakh, every $10,000 a year by $250,000 (COMPUTED,
separate examples); lever 3 guaranteed income (pension, annuity: concepts only) and US Social Security's yearly
cost-of-living raise (as Morningstar describes it, 3 Dec 2025); what to take away (re-worded so no card repeats the
voice); start early, review yearly; the limits; a starting point, not personal advice). Shelf 6 (y = 15,000), travelled
RIGHT -> LEFT: 6A..6F at x = 27,000, 21,600 ... 0.

Stations (ctx.st(6, k), k = 0..5 in visiting order):
    A k=0  lines 87-92  THREE LEVERS (lit on "Three"): OPEN QUESTION C answered: a NEW lying glass C stands up on
                        "matter", ringed, the card QUESTION C / THREE LEVERS THAT COUNT / FOR MORE THAN 25× OR 33× /
                        ANSWERED: LEVERS 1, 2 AND 3; LEVER 1 (a brass signal-box lever) is pulled over on "flexibility"
                        (LEVER 1 / FLEXIBILITY); BENGEN · HIS 1929 RETIREE: A 5% CUT IN 1930 lands on "five", two lying
                        tubes on one scale (WEALTH IN 1949 · NO CUT = 100) fill to 100 on "early", the cut one on to 120
                        and 20% MORE WEALTH BY 1949 on "twenty"; MORNINGSTAR · PUBLISHED DEC 2025: STEADY,
                        INFLATION-ADJUSTED: 3.9% / FLEXIBLE METHODS: UP TO 5.7% (lands on "seven") on a 0-6% scale;
                        TRADE-OFF: / YEARLY SPENDING MOVES (on "trade-off"): eight glasses whose sand rises and falls
                        (ILLUSTRATION · NOT DATA); for line 92 Bengen's sentence on a RECREATION page takes the card's
                        place, its "markets" line highlighted on "markets", its "controls completely: his spending" line
                        on "controls".
    B k=1  lines 93-95  LEVER 2 · OTHER INCOME (pulled over on "other"): ₹ EXAMPLE · 25 GLASSES OF ₹6 LAKH = ₹1.5 CRORE on
                        an oak ledge: + ₹1 LAKH A YEAR (on "lakh"), FROM WORK · RENT · PENSION; on "twenty-five" ≈ 4.2
                        glasses lift off and turn to dashed outlines: ₹25 LAKH LESS POT / ≈ 4.2 GLASSES FEWER · COMPUTED;
                        $ EXAMPLE · 25 GLASSES OF $40,000 = $1,000,000 on the shelf: + $10,000 A YEAR (on "ten"), on
                        "quarter" 6¼ glasses go: $250,000 LESS / 6¼ GLASSES FEWER · COMPUTED. Separate examples.
    C k=2  lines 96-98  LEVER 3 · GUARANTEED INCOME (pulled over on "guaranteed"), PENSION · ANNUITY lit on their words
                        (CONCEPTS ONLY · NO PRODUCT, INSURER OR SCHEME SHOWN); twelve tubes, one per year, taller each year
                        with prices (ILLUSTRATION · PRICES +3% A YEAR (AS IN V) · NO FIGURES); a brass rail pours a gold
                        guaranteed share into each on "guaranteed": the share stays at year 1's height until "rises", then
                        rises in step with the tubes: SOCIAL SECURITY (US) / A YEARLY COST-OF-LIVING RAISE / MORNINGSTAR ·
                        3 DEC 2025; EACH LEVER: A LOWER NUMBER OR A SAFER ONE lands on "lowers".
    D k=3  lines 99-103 WHAT TO TAKE AWAY (lit on "take"), a 2 x 2 of lessons, each beside the object that taught it, its
                        brass disc and words lit on its line: 1 ONE YEAR'S SPENDING / × A MULTIPLE (one big glass, then 25
                        small ones light on "multiple"); 2 25×: A FIRST ESTIMATE / BUILT ON US HISTORY (1C's notched ruler of the 51
                        start years, 1926-1976, lights on "history": BENGEN · 51 START YEARS); 3 CHECK: three brass tags YEARS / INFLATION / FEES
                        (4C's tags) polished on their words; 4 INDIA: HIGHER INFLATION, / A LONG TAIL (5A's thermometer
                        rises to ≈ 6.1% on "inflation") / SAFER: START LOWER OR FLEX on "lower" (RESEARCHERS: 3–3.5%).
    E k=4  lines 104-106 START EARLY (on "early"): two rows of glasses filling (EARLIER START, LATER START; SCHEMATIC · NO
                        FIGURES); REVIEW YEARLY (on "again"): five glasses ringed one a year on "every year"; THE LIMITS (on
                        "limits"): PAST DATA (US HISTORY) beside a row of past tubes up to a dashed TODAY line, UNKNOWN
                        FUTURE beside dashed empty tubes whose '?' appear on "future", TAXES · FEES · HEALTH COSTS beside a
                        tube drained by a siphon (1% FEES: 3.9% TO 3.4% · MORNINGSTAR · DEC 2025) on "taxes".
    F k=5  line 107     A STARTING POINT, / NOT PERSONAL ADVICE (on "rule" / "advice") over 1A's two rows (25× / 33⅓×);
                        FOR EDUCATION ONLY · NOT FINANCIAL ADVICE / PAST RESULTS DON'T GUARANTEE FUTURE RETURNS painted in
                        the world; the gold arrow out LEFT; Veil 0.30 at E(107) + 0.1; last key E(107) − 0.15.
Every number comes from ctx.F (facts.py, the STAGE-4 BLOCK and the blocks above it); facts land at once ("?" until
spoken); sand, glasses, tubes, levers and tags move as pictures. Nothing here appears before L(87) − 0.8 (= 351.88 s, after
the 5 -> 6 turn's mid-point where the final render is cut) and nothing is keyed after E(107) − 0.15; chapters/finale.py
owns the turn onto U6 and the lift-off.
"""
import kit
from kit import Txt

from items import (CMUTE, CREAM, INK, SAND_DEEP, SAND_LT, Arrow, BrassTag, Card, DashTubes, GlassRow, HTube, KeyGlasses,
                   Lever, LyingGlass, OakLedge, Paint, Ping, Pour, RecPage, Ring, Rule, SandRail, SandTube, ShareTubes,
                   Siphon, Thermometer, TrimRow, TubeRow, Veil, YearRuler, _engraved, frac_text, wrap_words)
import items as IT


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    res = doc.res()
    Z = 0.885
    SY = ctx.SHELF_Y

    def hold(t_a, t_b, x, y, z=Z, strength=0.26, light=None, dz=0.006, dx=-10.0):
        """arrive on (x, y) at t_a and drift slowly (LEFT, the chapter's way) until t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light)
        if t_b > t_a + 0.15:
            ctx.frame(t_b, x + dx, y - 6, zoom=z + dz, strength=strength, light=light)

    def tw(s, size, font="cond", track=0.04):
        return kit.text_width(res, s, size, font, track)

    def land(x, y, size, text, t, spin_from, font="fig", rgb=SAND_LT, align="left", **k):
        return add(ctx.Land(x, y, size, 0, t, fmt=lambda v, s_=text: s_, spin_from=spin_from, font=font, rgb=rgb,
                            align=align, track=0.01, **k))

    def lit(text, x, y, size, t, rgb=CREAM, font="cond", align="left", track=0.04, ghost=False, t_in=None, **k):
        """sign-writing that appears on its word (hidden before; ghost=True: a faint ghost before, for words only)"""
        return add(Paint(text, x, y, size, (t - 0.2) if t_in is None else t_in, lit_t=t, rgb=rgb, font=font, align=align,
                         track=track, ghost=ghost, **k))

    class Disc(IT.Item):
        """a small numbered brass disc on the panel (a lesson's number), dull until lit_t"""
        z = 36

        def __init__(self, x, y, r, t_in, lit_t, num):
            super().__init__(t_in, None, None, False)
            self.x, self.y, self.r, self.lit_t, self.num = x, y, r, lit_t, num

        def bounds(self, res_):
            return IT.skia.Rect.MakeXYWH(self.x - 2 * self.r, self.y - 2 * self.r, 4 * self.r, 4 * self.r)

        def texts_for_check(self, res_, t=None):
            return [(self.num, self.r * 1.25, "fig", (self.x, self.y + self.r * 0.44))]

        def draw(self, c, res_, t):
            a = self.fade(t) * IT.ramp(t, self.t_in, 0.3)
            if a <= 0:
                return
            lv = IT.ramp(t, self.lit_t, 0.3)
            p = IT.skia.Path(); p.addCircle(self.x, self.y, self.r)
            c.drawCircle(self.x - 8, self.y + 12, self.r, IT.paint(IT.SH, 0.35 * a, blur=10))
            IT._brass_path(c, p, a, lit=0.3 + 0.7 * lv, stroke=4)
            _engraved(c, res_, self.num, self.x, self.y + self.r * 0.44, self.r * 1.25, a)

    # ================================================================== 6A  lines 87-92: three levers; loop C; flexibility
    x, y = ctx.st(6, 0)
    tin = L(87) - 0.8
    t_three, t_matter = W(87, "Three") - 0.05, W(87, "matter") - 0.05
    lit(F.S6_HEAD_A, x - 1830, y - 640, 112, t_three, rgb=CREAM, track=0.10, ghost=True, t_in=tin)
    add(Txt(F.S6_NOTE_A, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.04))
    # OPEN QUESTION C: a NEW lying glass stands up (1B's stays lying) and is ringed; the card answers it
    gxC = x + 1450
    t_q92 = L(92) - 0.45                                   # the card gives its place to Bengen's page for line 92
    add(LyingGlass(gxC, y + SY, 340, 680, tin, F.S6_LOOP_C[0][-1], lit_t=tin, stand_t=t_matter))
    add(Ring(gxC, y + SY - 350, 260, t_matter + 0.75, width=12, ry=370, t_out=L(89)))
    add(Ping(gxC, y + SY - 410, t_matter + 0.8, r=230))
    add(Card(x + 330, y - 300, 1500, 430, tin, t_matter + 0.2, F.S6_LOOP_C[0], list(F.S6_LOOP_C[1:]), size=96, sub_size=84,
             title_rgb=SAND_DEEP, sub_rgb=INK, t_out=t_q92 - 0.25))
    # LEVER 1: flexibility
    t_flex = W(88, "flexibility") - 0.05
    add(Lever(x - 1560, y + SY, tin, t_flex, 1, h=900))
    lit(F.S6_LEVER[1][0], x - 1830, y - 430, 96, t_flex, rgb=SAND_LT, track=0.06)
    lit(F.S6_LEVER[1][1], x - 1830, y - 330, 110, t_flex, rgb=CREAM, track=0.05)
    # Bengen 1994: the 1929 retiree's 5% cut in 1930 -> 20% more wealth by 1949
    bx = x - 1100
    t_ben, t_five, t_early, t_20 = W(89, "Bengen") - 0.05, W(89, "five") - 0.05, W(89, "early") - 0.05, W(89, "twenty") - 0.05
    lit(F.S6_BEN_HEAD, bx, y - 450, 80, t_ben, rgb=CREAM, track=0.04)
    land(bx, y - 335, 110, F.S6_CUT, t_five, t_ben, font="cond", rgb=CREAM)
    ppu, hx0 = 7.0, bx + 340
    yt1, yt2 = y - 210, y - 95
    add(Txt(F.S6_BEN_TUBES[0], bx, yt1 + 28, 80, tin, rgb=CMUTE, align="left", track=0.04))
    lit(F.S6_BEN_TUBES[1], bx, yt2 + 28, 80, t_five, rgb=CMUTE, track=0.04)          # "5% CUT": on "five"
    add(HTube(hx0, yt1, 70, 125, ppu, tin, keys=[(t_early, 0.0), (t_early + 0.6, F.S6_BEN_VALS[0])], minor=10, major=50,
              chocks="clips"))
    add(HTube(hx0, yt2, 70, 125, ppu, tin, keys=[(t_early, 0.0), (t_early + 0.6, F.S6_BEN_VALS[0]), (t_20, F.S6_BEN_VALS[0]),
                                                 (t_20 + 0.5, F.S6_BEN_VALS[1])], minor=10, major=50, chocks="clips",
              glow_t=t_20 + 0.4))
    add(Rule((hx0 + 100 * ppu, yt1 - 60), (hx0 + 100 * ppu, yt2 + 60), tin, dur=0.01, width=6, rgb=CREAM, dash=(16, 10)))
    land(bx, y + 40, 110, F.S6_MORE, t_20, t_ben, font="cond", rgb=SAND_LT)
    lit(F.S6_BEN_SCALE, bx, y + 125, 80, t_20, rgb=CMUTE, track=0.03)                # "1949 · = 100": with the result
    # Morningstar, published 3 Dec 2025: steady 3.9% vs flexible up to 5.7% (one 0-6% scale)
    t_ms, t_57 = W(90, "Morningstar") - 0.05, W(90, "seven") - 0.05
    lit(F.S6_MS_HEAD, bx, y + 255, 80, t_ms, rgb=CREAM, track=0.04, ghost=True, t_in=tin)
    mppu = 150.0
    ym1, ym2 = y + 440, y + 635
    lit(F.S6_MS_ROWS[0][0], bx, ym1 - 70, 80, t_ms, rgb=CMUTE, track=0.04)
    lit(F.S6_MS_ROWS[1][0], bx, ym2 - 70, 80, W(90, "flexible") - 0.05, rgb=CMUTE, track=0.04)
    add(HTube(bx, ym1, 64, 6, mppu, tin, keys=[(t_ms, 0.0), (t_ms + 0.5, F.S6_MS_VALS[0])], minor=1, major=2, chocks="clips"))
    add(HTube(bx, ym2, 64, 6, mppu, tin, keys=[(W(90, "flexible"), 0.0), (t_57 + 0.1, F.S6_MS_VALS[1])], minor=1, major=2,
              chocks="clips", glow_t=t_57 + 0.2))
    fx_ = bx + 6 * mppu + 60
    land(fx_, ym1 + 38, 110, F.S6_MS_ROWS[0][1], t_ms, tin, rgb=CREAM)
    land(fx_, ym2 + 38, 110, F.S6_MS_ROWS[1][1], t_57, t_ms, rgb=SAND_LT)
    for v, s_ in F.S6_MS_SCALE.items():
        add(Txt(s_, bx + v * mppu, ym2 + 115, 80, tin, rgb=CMUTE, align="center", track=0.02))
    # the trade-off: eight years' spending that rises and falls (ILLUSTRATION)
    t_trade, t_rise, t_fall = W(91, "trade") - 0.05, W(91, "rises") - 0.05, W(91, "falls") - 0.05
    ox = x + 380
    lit(F.S6_TRADE[0], ox, y + 335, 80, t_trade, rgb=SAND_LT, track=0.05)
    lit(F.S6_TRADE[1], ox, y + 420, 80, t_trade, rgb=CREAM, track=0.04)
    lit(F.S6_TRADE_NOTE, ox, y + 500, 80, t_trade + 0.1, rgb=CMUTE, track=0.03)
    pa = [0.95, 0.55, 0.85, 0.45, 1.00, 0.60, 0.80, 0.50]
    pb = [0.60, 0.90, 0.50, 0.85, 0.55, 1.00, 0.65, 0.90]
    keys = [[(tin, 0.72), (t_rise, 0.72), (t_rise + 0.45, pa[k]), (t_fall + 0.05, pa[k]), (t_fall + 0.55, pb[k]),
             (E(91) + 0.3, pb[k]), (E(91) + 1.0, 0.5 * (pa[k] + pb[k]))] for k in range(8)]
    add(KeyGlasses([ox + 50 + 92 * k for k in range(8)], y + SY, 66, 190, tin, keys))
    # line 92: Bengen's sentence on a RECREATION page (exact), in the card's place
    qsz = 72
    pw_, ph_ = 1500.0, 740.0
    qlines = wrap_words(res, "…" + F.S6_SPEND_Q, qsz, pw_ * 0.86, "serif")
    k_mk = next(i for i, s_ in enumerate(qlines) if "markets" in s_)
    k_ct = next(i for i, s_ in enumerate(qlines) if "controls" in s_)
    add(RecPage(x + 330 + pw_ / 2, y - 280, pw_, ph_, t_q92, qlines, size=qsz, header=F.S6_SPEND_HEAD, footer=F.S6_SPEND_FOOT,
                hi=[(k_mk, W(92, "markets") - 0.05), (k_ct, W(92, "controls") - 0.05)], at=0, rows=len(qlines), rot=0.4, hsize=72,
                lead=1.40))
    hold(L(87) + 0.5, E(87), x, y, strength=0.26, light=(x + 900, y), dz=0.004)
    ctx.frame(W(88, "flexibility") + 0.1, x - 10, y, zoom=0.888, strength=0.26, light=(x - 1300, y + 150))
    ctx.frame(W(89, "Bengen") + 0.1, x - 10, y, zoom=0.888, strength=0.26, light=(x - 600, y - 200))
    ctx.frame(W(90, "Morningstar") + 0.1, x - 10, y, zoom=0.888, strength=0.26, light=(x - 500, y + 450))
    ctx.frame(W(91, "trade") + 0.1, x - 10, y, zoom=0.888, strength=0.26, light=(x + 500, y + 450))
    hold(L(92) + 0.1, E(92) - 0.1, x - 15, y, z=0.889, strength=0.26, light=(x + 1000, y - 250), dz=0.002)

    # ================================================================== 6B  lines 93-95: other income (COMPUTED at 4%)
    x, y = ctx.st(6, 1)
    tin = L(93) - 0.8
    t_oth = W(93, "other") - 0.05
    lit(F.S6_LEVER[2][0] + " · " + F.S6_LEVER[2][1], x - 1830, y - 640, 112, t_oth, rgb=CREAM, track=0.10, ghost=True, t_in=tin)
    add(Txt(F.S6_NOTE_B, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03))
    add(Lever(x - 1520, y + SY, tin, t_oth, 2, h=900))
    P, GW, GH = 100.0, 80.0, 170.0
    g0 = x - 1080.0
    rx = x + 1830
    # the ₹ example on an oak ledge
    t_lakh, t_work, t_25 = W(94, "lakh") - 0.05, W(94, "work") - 0.05, W(94, "twenty") - 0.05
    yA = y + 40.0
    add(OakLedge(g0 - 70, g0 + 24 * P + 70, yA, tin))
    add(TrimRow(g0, yA, 25, tin, t_25 + 0.1, F.S6_KEEP_IN, w=GW, h=GH, pitch=P))
    add(Txt(F.S6_ROW_IN, g0 - 50, y - 440, 84, tin, rgb=CMUTE, align="left", track=0.03))
    land(g0 - 50, y - 330, 100, F.S6_INC_IN[0], t_lakh, tin, font="cond", rgb=CREAM)
    lit(F.S6_INC_IN[1], g0 - 50, y - 250, 80, t_work, rgb=CMUTE, track=0.04)
    land(rx, y - 330, 110, F.S6_LESS_IN, t_25, t_lakh - 0.3, rgb=SAND_LT, align="right")
    lit(F.S6_FEWER_IN, rx, y - 245, 80, t_25 + 0.25, rgb=CREAM, align="right", track=0.03)
    add(Ping(g0 + 22.5 * P, yA - GH / 2, t_25 + 0.55, r=200))
    # the $ example on the shelf
    t_ten, t_qtr = W(95, "ten") - 0.05, W(95, "quarter") - 0.05
    add(TrimRow(g0, y + SY, 25, tin, t_qtr + 0.1, F.S6_KEEP_US, w=GW, h=GH, pitch=P))
    add(Txt(F.S6_ROW_US, g0 - 50, y + 300, 84, tin, rgb=CMUTE, align="left", track=0.03))
    land(g0 - 50, y + 420, 100, F.S6_INC_US[0], t_ten, tin, font="cond", rgb=CREAM)
    land(rx, y + 420, 110, F.S6_LESS_US, t_qtr, t_ten - 0.3, rgb=SAND_LT, align="right")
    lit(F.S6_FEWER_US, rx, y + 505, 80, t_qtr + 0.25, rgb=CREAM, align="right", track=0.03)
    add(Ping(g0 + 21.5 * P, y + SY - GH / 2, t_qtr + 0.55, r=200))
    hold(L(93) + 0.45, E(93) + 0.2, x - 10, y, strength=0.26, light=(x - 1300, y + 200), dz=0.003)
    ctx.frame(W(94, "lakh") + 0.1, x - 10, y, zoom=0.888, strength=0.26, light=(x + 100, y - 200))
    ctx.frame(W(94, "twenty") + 0.2, x - 10, y, zoom=0.888, strength=0.26, light=(x + 700, y - 150))
    hold(W(95, "ten") + 0.05, E(95) - 0.1, x - 15, y, z=0.889, strength=0.26, light=(x + 500, y + 450), dz=0.002)

    # ================================================================== 6C  lines 96-98: guaranteed income (concepts only)
    x, y = ctx.st(6, 2)
    tin = L(96) - 0.8
    t_gua, t_pen, t_ann = W(96, "guaranteed") - 0.05, W(96, "pension") - 0.05, W(96, "annuity") - 0.05
    t_rises, t_low = W(97, "rises") - 0.05, W(98, "lowers") - 0.05
    lit(F.S6_LEVER[3][0] + " · " + F.S6_LEVER[3][1], x - 1830, y - 640, 112, t_gua, rgb=CREAM, track=0.10, ghost=True, t_in=tin)
    add(Txt(F.S6_CONCEPT, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03))
    add(Lever(x - 1520, y + SY, tin, t_gua, 3, h=900))
    cx0 = x - 1100
    lit(F.S6_KINDS[0], cx0, y - 430, 100, t_pen, rgb=CREAM, track=0.06)
    lit("· " + F.S6_KINDS[1], cx0 + tw(F.S6_KINDS[0] + " ", 100, "cond", 0.06), y - 430, 100, t_ann, rgb=CREAM, track=0.06)
    add(Txt(F.S6_TUBES_C[0], cx0, y - 320, 80, tin, rgb=CMUTE, align="left", track=0.03))
    lit(F.S6_TUBES_C[1], cx0, y - 240, 80, t_gua + 0.3, rgb=SAND_LT, track=0.03)
    add(Txt(F.S6_TUBES_NOTE, cx0, y - 160, 80, tin, rgb=CMUTE, align="left", track=0.03))
    sx_ = x + 640
    lit(F.S6_SS[0], sx_, y - 430, 100, t_rises, rgb=CREAM, track=0.05)
    lit(F.S6_SS[1], sx_, y - 340, 80, t_rises + 0.1, rgb=CREAM, track=0.04)
    lit(F.S6_SS[2], sx_, y - 260, 80, t_rises + 0.2, rgb=CMUTE, track=0.03)
    lit(F.S6_EACH, cx0, y - 20, 110, t_low, rgb=SAND_LT, track=0.04, ghost=True, t_in=tin)
    n_, p_, w_ = 12, 230.0, 110.0
    tx0 = x - 1020.0
    t_fill = t_gua + 0.25
    st_ = ShareTubes(tx0, y + SY, n_, tin, t_fill, w=w_, pitch=p_, h0=330.0, g=1.0 + F.INFL_US, share=0.45, raise_t=t_rises + 0.1,
                     stagger=0.06)
    add(st_)
    yr = y + 210
    add(SandRail(tx0 - 60, tx0 + (n_ - 1) * p_ + 60, yr, tin, nozzles=[tx0 + k * p_ for k in range(n_)]))
    for k in range(n_):
        add(Pour((tx0 + k * p_, yr + 30), (tx0 + k * p_, y + SY - 30), t_fill - 0.15 + 0.06 * k, dur=0.55, width=8,
                 sfx=(k == 0)))
    add(Ping(tx0 + (n_ - 1) * p_, st_.top(n_ - 1) + 60, t_rises + 0.9, r=180))
    hold(L(96) + 0.45, E(96), x - 10, y, strength=0.26, light=(x - 900, y - 100), dz=0.004)
    ctx.frame(W(97, "US") + 0.1, x - 10, y, zoom=0.888, strength=0.26, light=(x + 700, y + 100))
    hold(W(98, "Each") + 0.05, E(98) - 0.1, x - 15, y, z=0.889, strength=0.26, light=(x - 300, y + 100), dz=0.002)

    # ================================================================== 6D  lines 99-103: what to take away (2 x 2)
    x, y = ctx.st(6, 3)
    tin = L(99) - 0.8
    lit(F.S6_HEAD_D, x - 1830, y - 640, 112, W(99, "take") - 0.05, rgb=CREAM, track=0.10, ghost=True, t_in=tin)
    add(Txt(F.S6_NOTE_D, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03))
    yL = y + 0.0                                            # the upper row stands on an oak ledge
    add(OakLedge(x - 1830, x + 1830, yL, tin))
    cells = {1: (x - 1830, y - 430), 2: (x + 60, y - 430), 3: (x - 1830, y + 175), 4: (x + 60, y + 175)}
    t_l = {1: W(100, "spending") - 0.05, 2: W(101, "twenty") - 0.05, 3: W(102, "Check") - 0.05, 4: W(103, "India") - 0.05}
    for k, (cx, cy) in cells.items():
        add(Disc(cx + 55, cy - 30, 55, tin, t_l[k], str(k)))
    # 1: one year's spending × a multiple
    cx, cy = cells[1]
    t_mul = W(100, "multiple") - 0.05
    lit(F.S6_LES[1][0], cx + 150, cy, 84, t_l[1], rgb=CREAM, track=0.04)
    lit(F.S6_LES[1][1], cx + 150, cy + 95, 96, t_mul, rgb=SAND_LT, track=0.04)
    add(GlassRow(x - 700, yL, 1, tin, t_l[1], w=150, h=400, glow_t=t_l[1] + 0.2))
    lit("×", x - 545, yL - 150, 130, t_mul, rgb=SAND_LT, font="fig", align="center", track=0.0)
    add(GlassRow(x - 430, yL, 25, tin, t_mul, w=34, h=74, pitch=46, cols=5, row_pitch=92, stagger=0.02))
    # 2: 25× a first estimate, built on US history (1E's 51 start years, small)
    cx, cy = cells[2]
    t_hist = W(101, "history") - 0.05
    lit(F.S6_LES[2][0], cx + 150, cy, 84, t_l[2], rgb=CREAM, track=0.04)
    lit(F.S6_LES[2][1], cx + 150, cy + 90, 84, t_hist, rgb=CREAM, track=0.04)
    rx0_, rx1_ = x + 330, x + 1720
    add(IT.NotchRuler(rx0_, rx1_, y - 250, int(F.TEST_N_S), tin, t_hist - 0.25, t_hist + 0.75,
                      labels={0: str(F.YEARS_FIRST), int(F.TEST_N_S) - 1: str(F.YEARS_LAST)}, label_size=80))
    lit(F.S6_LES2_SUB, (rx0_ + rx1_) / 2, y - 30, 80, t_hist + 0.1, rgb=CMUTE, align="center", track=0.03)
    # 3: check what the estimate assumes: three brass tags (4C's)
    cx, cy = cells[3]
    lit(F.S6_LES[3][0], cx + 150, cy, 96, t_l[3], rgb=SAND_LT, track=0.06)
    t_tags = [W(102, "years") - 0.05, W(102, "inflation") - 0.05, W(102, "fees") - 0.05]
    ry_ = y + 270
    tgw = 470.0
    txs = [x - 1600 + tgw / 2 + k * 500 for k in range(3)]
    add(Rule((txs[0] - tgw / 2 - 20, ry_), (txs[-1] + tgw / 2 + 20, ry_), tin, dur=0.01, width=12, rgb=(150, 116, 52)))
    for k in range(3):
        add(BrassTag(txs[k], ry_, tgw, 300, tin, t_tags[k], F.S6_LES_TAGS[k], "", big_size=84, cord=50))
    # 4: India: higher inflation, a long tail; safer: start lower or flex
    cx, cy = cells[4]
    t_infl, t_lower = W(103, "inflation") - 0.05, W(103, "lower") - 0.05
    lit(F.S6_LES[4][0], cx + 150, cy, 84, t_l[4], rgb=CREAM, track=0.04)
    lit(F.S6_LES[4][1], cx + 150, cy + 95, 84, W(103, "long") - 0.05, rgb=CREAM, track=0.04)
    lit(F.S6_LES[4][2], cx + 150, cy + 215, 84, t_lower, rgb=SAND_LT, track=0.04)
    lit(F.S6_LES4_SUB, cx + 150, cy + 300, 80, t_lower + 0.1, rgb=CMUTE, track=0.03)
    thx = x + 1560
    add(Thermometer(thx, y + SY, 520, 8, tin, keys=[(tin, 0.0), (t_l[4], 0.0), (t_infl + 0.1, F.S5_TH_VAL[0])],
                    labels={4: "4%", 8: "8%"}, minor=2, mark=(F.S5_TH_VAL[0], t_infl + 0.1)))
    land(thx + 105, y + 205, 100, F.S6_LES4_TH, t_infl, tin, align="center")
    hold(L(99) + 0.45, E(99), x - 10, y, strength=0.26, light=(x, y - 300), dz=0.003)
    ctx.frame(L(100) + 0.1, x - 10, y, zoom=0.888, strength=0.26, light=(x - 1000, y - 250))
    ctx.frame(L(101) + 0.1, x - 10, y, zoom=0.888, strength=0.26, light=(x + 900, y - 250))
    ctx.frame(L(102) + 0.1, x - 10, y, zoom=0.888, strength=0.26, light=(x - 900, y + 420))
    hold(L(103) + 0.1, E(103) - 0.1, x - 15, y, z=0.889, strength=0.26, light=(x + 900, y + 420), dz=0.002)

    # ================================================================== 6E  lines 104-106: start early, review yearly, the limits
    x, y = ctx.st(6, 4)
    tin = L(104) - 0.8
    t_early_, t_again, t_lim = W(104, "early") - 0.05, W(105, "again") - 0.05, W(106, "limits") - 0.05
    # start early: two rows fill (schematic)
    c1 = x - 1830
    lit(F.S6_EARLY[0], c1, y - 470, 110, t_early_, rgb=SAND_LT, font="fig", track=0.0, ghost=True, t_in=tin)
    lit(F.S6_EARLY[1], c1, y - 370, 80, t_early_ + 0.1, rgb=CREAM, track=0.03)
    add(Txt(F.S6_EARLY[2], c1, y - 290, 80, tin, rgb=CMUTE, align="left", track=0.03))
    P, GW, GH = 100.0, 66.0, 150.0
    gx0 = x - 1760.0
    yA = y + 150.0
    add(OakLedge(gx0 - 60, gx0 + 9 * P + 60, yA, tin))
    t_f0, t_f1 = L(104) + 0.15, E(104) + 0.2
    add(Txt(F.S6_EARLY_ROWS[0], c1, yA - GH - 50, 80, tin, rgb=CMUTE, align="left", track=0.04))
    add(GlassRow(gx0, yA, 10, tin, t_f0, w=GW, h=GH, pitch=P, stagger=(t_f1 - t_f0) / 10))
    add(Txt(F.S6_EARLY_ROWS[1], c1, y + SY - GH - 50, 80, tin, rgb=CMUTE, align="left", track=0.04))
    add(GlassRow(gx0, y + SY, 5, tin, 1e9, w=GW, h=GH, pitch=P, sfx=False))
    add(GlassRow(gx0 + 5 * P, y + SY, 5, tin, t_f0 + (t_f1 - t_f0) / 2, w=GW, h=GH, pitch=P, stagger=(t_f1 - t_f0) / 10))
    # review yearly: five glasses, ringed one a year
    c2 = x - 450
    lit(F.S6_REVIEW[0], c2, y - 470, 110, t_again, rgb=SAND_LT, font="fig", track=0.0, ghost=True, t_in=tin)
    for k, s_ in enumerate(F.S6_REVIEW[1].split(" · ")):
        lit(s_, c2, y - 360 + 85 * k, 84, t_again + 0.1 + 0.12 * k, rgb=CREAM, track=0.04)
    rx0, rp = c2 + 80, 170.0
    add(GlassRow(rx0, y + SY, 5, tin, tin, w=90, h=200, pitch=rp))
    t_ev = W(105, "every") - 0.05
    add(YearRuler(rx0, rx0 + 4 * rp, y + 420, 5, tin, [t_ev + 0.18 * k for k in range(5)],
                  labels={k: str(k + 1) for k in range(5)}, label_size=80))
    add(Txt("YEAR", c2, y + 330, 80, tin, rgb=CMUTE, align="left", track=0.05))
    for k in range(5):
        add(Ring(rx0 + k * rp, y + SY - 100, 85, t_ev + 0.18 * k, width=8, ry=140, t_out=E(105) + 0.6))
    # the limits: past data | today | unknown future | taxes, fees, health costs
    c3 = x + 560
    t_past, t_fut, t_tax = W(106, "past") - 0.05, W(106, "future") - 0.05, W(106, "taxes") - 0.05
    lit(F.S6_LIMITS[0], c3, y - 470, 110, t_lim, rgb=SAND_LT, font="fig", track=0.0, ghost=True, t_in=tin)
    lit(F.S6_LIMITS[1] + " · " + F.S6_PAST_SUB, c3, y - 365, 84, t_past, rgb=CREAM, track=0.04)
    lit(F.S6_LIMITS[2], c3, y - 280, 84, t_fut, rgb=CREAM, track=0.04)
    lit(F.S6_LIMITS[3], c3, y - 195, 84, t_tax, rgb=CREAM, track=0.04)
    lit(F.S6_FEES_SUB, c3, y - 115, 80, t_tax + 0.15, rgb=CMUTE, track=0.03)
    lit(F.S6_FEES_SRC, c3, y - 40, 80, t_tax + 0.25, rgb=CMUTE, track=0.03)
    items_p = [("full", F.RES_CAP)] * 4 + [("range", (F.RES_SHORT, F.RES_CAP))] * 2 + [("short", F.RES_SHORT)]
    add(TubeRow(c3 + 30, y + SY, items_p, tin, t_past, w=36, pitch=56, px_per_year=8.0, cap=F.RES_CAP, stagger=0.03,
                range_t=t_past + 0.2))
    xt = c3 + 30 + 7 * 56
    add(Rule((xt, y + SY - 540), (xt, y + SY), tin, dur=0.01, width=6, rgb=CREAM, dash=(18, 12)))
    add(Txt(F.S6_TODAY, xt, y + SY - 565, 80, tin, rgb=CREAM, align="center", track=0.05))
    add(DashTubes(xt + 60, y + SY, 4, tin, t_fut, w=40, pitch=62, h=420, size=90))
    fx = x + 1450
    lv = lambda v: v / 5.0                                     # noqa: E731  the fee tube's 0-5% scale (as 4C)
    add(SandTube(fx, y + SY, 120, 460, tin, keys=[(tin, lv(F.FEES_S[0])), (t_tax + 0.2, lv(F.FEES_S[0])),
                                                  (t_tax + 1.1, lv(F.FEES_S[1]))], ticks=10, major=2, ghost=lv(F.FEES_S[0]),
                 ghost_t=t_tax + 0.4))
    bkx = x + 1730
    add(SandTube(bkx, y + SY, 130, 200, tin, keys=[(tin, 0.0), (t_tax + 0.4, 0.0), (t_tax + 1.2, 0.5)], ticks=0, major=1,
                 sfx=False))
    sy_ = y + SY - 300
    add(Siphon([(fx + 60, sy_), (fx + 160, sy_), (fx + 160, y + SY - 260), (bkx - 20, y + SY - 260), (bkx - 20, y + SY - 160)],
               tin, t_tax + 0.15, t_tax + 1.1, width=24, tap=1))
    hold(L(104) + 0.45, E(104), x - 10, y, strength=0.26, light=(x - 1200, y + 150), dz=0.003)
    ctx.frame(L(105) + 0.1, x - 10, y, zoom=0.888, strength=0.26, light=(x - 150, y + 250))
    hold(L(106) + 0.1, E(106) - 0.1, x - 15, y, z=0.889, strength=0.26, light=(x + 1100, y + 100), dz=0.002)

    # ================================================================== 6F  line 107: a starting point, not personal advice
    x, y = ctx.st(6, 5)
    tin = L(107) - 0.9
    t_rule, t_adv = W(107, "rule") - 0.05, W(107, "advice") - 0.05
    lit(F.S6_START[0], x - 1830, y - 450, 200, t_rule, rgb=CREAM, font="fig", track=0.0, ghost=True, t_in=tin)
    lit(F.S6_START[1], x - 1830, y - 235, 200, t_adv, rgb=SAND_LT, font="fig", track=0.0, ghost=True, t_in=tin)
    add(Txt(F.S6_HONEST[0], x - 1830, y - 95, 84, tin, rgb=CREAM, align="left", track=0.04))
    add(Txt(F.S6_HONEST[1], x - 1830, y - 5, 84, tin, rgb=CREAM, align="left", track=0.04))
    P, GW, GH = 105.0, 84.0, 170.0
    g0 = x - 1780.0
    yA = y + 420.0
    add(OakLedge(g0 - 60, g0 + 24 * P + 60, yA, tin))
    add(GlassRow(g0, yA, F.GLASSES_A, tin, tin, w=GW, h=GH, pitch=P))
    add(GlassRow(g0, y + SY, F.GLASSES_B, tin, tin, w=GW, h=GH, pitch=P))
    add(Txt(F.S6_ROWS_F[0], g0 + 24 * P + 140, yA - 20, 170, tin, rgb=SAND_LT, font="fig", align="left", track=0.0))
    wb = tw(F.S6_ROWS_F[1][0], 150, "fig", 0.01) + tw(F.S6_ROWS_F[1][1], 150, "serif", 0.01) + 20
    add(IT.FracTxt(F.S6_ROWS_F[1][0], F.S6_ROWS_F[1][1], x + 1830 - wb, y + SY - GH - 70, 150, tin, rgb=SAND_LT, font="fig"))
    t_arr = E(107) - 0.75
    add(Arrow((x - 900, y - 680), (x - 1830, y - 680), t_arr, dur=0.5, width=16, head=80, rgb=SAND_LT))
    hold(L(107) + 0.45, E(107) - 0.15, x - 10, y, strength=0.26, light=(x - 600, y - 100), dz=0.004)
    add(Veil(ctx.board, x - 2400, y - 1000, x + 2400, y + 1000, E(107) + 0.1, strength=0.30))
    ctx.s6 = dict(lever_x=ctx.st(6, 0)[0] - 1560, lever_y=y + SY, glassC=(gxC, y + SY),
                  one_glass=(ctx.st(6, 3)[0] - 700, ctx.st(6, 3)[1]))
