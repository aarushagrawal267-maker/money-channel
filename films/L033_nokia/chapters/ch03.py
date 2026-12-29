"""Chapter 3  III · FOUR IN TEN  (lines 32-44: 2003 to January 2007, India first).  Reach 3 (y = 8,400), flowing LEFT ->
RIGHT: stations 3A..3F at x = 0, 5400 ... 27,000 (ctx.st(3, k), k = 0..5 in visiting order), each a pale pine raft.

Stations:
    A k=0  lines 32-35  2003 (lands on its year) · NOKIA 1100 (type on screen only; the voice never says it) lit on "simple
                        phone"; one GENERIC candybar phone lying on the deck whose torch switches on on "torch" (a warm
                        beam across the boards); the Knowledge@Wharton page (RECREATION · 23 AUG 2007: the article's
                        title as the research gives it, and "The Nokia 1100, the first made-for-India phone" highlighted
                        from "first"); right, THE GUINNESS RECORD (violet tag) on "Guinness", BIGGEST-SELLING / MOBILE
                        PHONE (the record's title on two lines), MORE THAN · 250 (violet, lands on "two hundred") MILLION
                        UNITS SHIPPED · GUINNESS'S OWN FIGURE; 'THE PENNY' sprayed violet through a stencil plate on "The
                        Penny" (a reusable items.Spray: the finale may show it again), WHAT ITS DEVELOPERS CALLED IT
    B k=1  lines 36-37  PRODUCTION FROM · 2 JAN 2006 (lands on "two thousand six") · PTI · 11 MAR 2006; SRIPERUMBUDUR / NEAR
                        CHENNAI · INDIA / NOKIA'S 10TH FACTORY WORLDWIDE lit on their words; BUILT IN · 23 (violet, on
                        "twenty-three") WEEKS: 23 week blocks fill one by one, ending on "weeks"; 'A RECORD PERIOD OF 23
                        WEEKS' (PTI); ONE BLOCK = ONE WEEK OF BUILDING. No photo, no map, no factory drawing
    C k=2  lines 38-39  INDIA · 2007: ten GENERIC phones (two rows), 5.8 lit on "fifty-eight": 58% (violet) SHARE OF INDIA'S
                        / PHONE MARKET; right, CHENNAI PLANT: 25 wooden crates (ONE CRATE = 1 MILLION HANDSETS) stamped
                        one by one to land on "million": 25 (violet) MILLION+ HANDSETS MADE · BY AUG 2007; both figures
                        KNOWLEDGE@WHARTON · AUG 2007
    D k=3  lines 40-41  2007 · WORLDWIDE: 437 (violet, on "four hundred") MILLION PHONES SHIPPED; ≈ 1.2 MILLION (on "one point
                        two") PHONES PER DAY · COMPUTED (÷ 365) · 20-F 2007; ten GENERIC smartphones, five lit on "half":
                        ≈ 50% (violet) OF SMARTPHONES · 2007 · NOKIA'S OWN ESTIMATE (never "one in two phones"); right,
                        SHARE OF ALL PHONES · NOKIA'S ESTIMATES 1997-2007 as a line (dashed where the research has no
                        estimate, 1998-99) and the violet Q4 2007 point: 40% · Q4 2007 (the chapter's title)
    E k=4  lines 42-43  1A's profit boom returns at the same unit (ONE LOG = €100 MILLION, the same proportions, smaller):
                        the phone unit's 2007 SALES as five rows of logs the length of the profit boom (377.05 logs:
                        75.84 x 4 + 73.69), filling from "came from"; €37.7B (lands on "thirty-seven point seven") OF
                        SALES; the profit row's log ends painted violet and ≈ 1 EURO IN 5 (20.1% · COMPUTED) on "one euro";
                        MARKET VALUE · END 2007: ≈ €102 BILLION (violet) on "hundred billion" · CALCULATED FROM NOKIA'S
                        ANNUAL REPORTS (SHARES × PRICE)
    F k=5  line 44      P02 (STEVE JOBS TALKS ABOUT THE IPHONE · PHOTO: TOM COATES · CC BY 2.0; no date claimed for the
                        photo) pinned left; 9 JAN 2007 (lands on "January") · SAN FRANCISCO · APPLE ANNOUNCES THE IPHONE ·
                        APPLE NEWSROOM; a GENERIC keypad phone beside a GENERIC touch-screen slab, the slab ringed violet on
                        "no keyboard" (GENERIC DRAWINGS · NO REAL MODEL); the violet arrow out RIGHT into the turn (U3 ->
                        the bend -> J4). Dates and facts only: no praise for the iPhone, no mockery of Nokia
Every number comes from ctx.F (facts.py, stage-2 block). Nothing here is added after E(44) + 0.4; scene.py adds the turn.
"""
import kit
from kit import Txt
from engine import Print

from items import (ACCENT, ACCENT_DEEP, ACCENT_LT, DIMTXT, INK, MUTE, Arrow, DocPage, LitTxt, LogBoom, Loop, Pins,
                   ShareLine,
                   ShareRow, Spray, Tiles, TorchPhone, TwoShapes, Veil, wrap_words)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note = ctx.add, ctx.frame, ctx.head, ctx.note
    board = ctx.board
    SW, SH = ctx.SW, ctx.SH
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731
    SPIN = dict(spin_rgb=DIMTXT, accent=(160, 140, 108))

    def Land(*a, **k):
        return add(ctx.Land(*a, **k))

    def tag(text, x, y, t, size=96, rgb=ACCENT):
        """a violet tag (TOP-LEFT at x, y), light type"""
        tg = kit.Tag(text, 0, 0, size, t, rgb=rgb, text_rgb=(250, 246, 255))
        tg.x = x + tg.width(res) / 2
        tg.y = y
        return add(tg)

    def photo(key, x, y, w, aspect, t_in, rot=0.0):
        h = w / aspect
        add(Print(key, x, y, w, rot=rot, t_in=t_in, border=0.035, pin=False, sfx=False))
        add(Pins(x, y - h / 2 - w * 0.035, w, t_in, rot=rot))
        return h

    # ================================================================ A  the simple phone, India, Guinness, The Penny: 32-35
    ax, ay = ctx.st(3, 0)
    t_lay = L(32) - 0.6
    t_03, t_simple, t_torch = W(32, "two thousand three"), W(32, "simple phone"), W(32, "torch")
    t_first = W(33, "first")
    t_gwr, t_big, t_more, t_250 = W(34, "Guinness"), W(34, "biggest"), W(34, "more than"), W(34, "two hundred")
    t_dev, t_penny = W(35, "developers"), W(35, "The Penny")
    lx = ax - 1760
    Land(lx, ay - 430, 330, F.N1100["launched"], t_03 - 0.05, fmt=lambda v: F.N1100_YEAR_S, rgb=INK, font="sten",
         align="left", spin_from=t_lay, **SPIN)
    add(LitTxt(F.N1100_NAME_S, lx, ay - 265, 132, t_lay, t_simple, align="left", track=0.04))
    add(TorchPhone(lx + 470, ay + 300, 200, 450, t_lay, t_torch, rot=32, length=640, spread=19))
    note("A GENERIC DRAWING, NOT THE REAL PHONE", lx, ay + 725, t_lay, size=80, align="left")
    pw, phh, psz = 1320, 1330, 68
    pcx, pcy = ax - 110, ay - 40
    title = wrap_words(res, F.KW_TITLE_S, psz, pw * 0.80, "serif")
    quote = wrap_words(res, F.Q_KW_1100, psz, pw * 0.80, "serif")
    lines = title + [""] + quote
    q0 = len(title) + 1
    hi = [(q0 + j, t_first - 0.25 + 0.32 * j) for j in range(len(quote))]
    add(DocPage(pcx, pcy, pw, phh, t_lay, lines, size=psz, header=F.KW_HEAD_S, footer=F.KW_FOOT_S, hi=hi, at=1, rows=10,
                rot=-0.8, hsize=66, sfx=True))
    add(Pins(pcx, pcy - phh / 2, pw, t_lay, rot=-0.8))
    rx = ax + 720
    tag(F.GWR_TAG_S, rx, ay - 700, t_gwr - 0.05, size=84)
    add(LitTxt(F.GWR_T1_S, rx, ay - 445, 128, t_lay, t_big, align="left", track=0.03))
    add(LitTxt(F.GWR_T2_S, rx, ay - 320, 128, t_lay, t_big + 0.15, align="left", track=0.03))
    add(LitTxt(F.GWR_MORE_S, rx, ay - 170, 96, t_lay, t_more, align="left", track=0.05))
    Land(rx - 8, ay + 90, 300, F.N1100["units_m"], t_250 - 0.05, fmt=lambda v: f"{F.N1100['units_m']}",
         rgb=ACCENT_DEEP, font="fig", align="left", spin_from=t_lay, **SPIN)
    ux = rx + tw("250", 300, "fig", 0.03) + 40
    m1, m2 = F.GWR_UNITS_S.split(" ", 1)
    add(LitTxt(m1, ux, ay - 10, 112, t_lay, t_250 + 0.3, align="left", track=0.05))
    add(LitTxt(m2, ux, ay + 90, 90, t_lay, t_250 + 0.4, align="left", track=0.05))
    note(F.GWR_SRC_S.split(" · ")[0], rx, ay + 195, t_lay, size=80, align="left")
    add(Spray(F.PENNY_S, rx, ay + 470, 210, t_penny - 0.05, rot=-2, align="left", dur=0.35, plate_from=t_lay))
    add(LitTxt(F.PENNY_SUB_S, rx, ay + 630, 84, t_lay, t_dev, rgb=MUTE, align="left", track=0.05, max_w=1020))
    frame(L(32) + 0.45, ax - 6, ay + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.24, radius=3200, light=(lx + 500, ay - 100))
    frame(t_torch + 0.3, ax - 4, ay + 3, SW, SH, zoom=0.893, rot=-0.03, strength=0.25, radius=3200, light=(lx + 600, ay + 100))
    frame(t_first + 0.3, ax - 2, ay + 2, SW, SH, zoom=0.897, rot=-0.01, strength=0.25, radius=3200, light=(pcx, ay))
    frame(t_250 + 0.3, ax + 2, ay, SW, SH, zoom=0.90, rot=0.01, strength=0.25, radius=3200, light=(rx + 500, ay - 200))
    frame(t_penny + 0.2, ax + 5, ay - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.26, radius=3200, light=(rx + 500, ay + 300))
    frame(E(35) + 0.25, ax + 7, ay - 3, SW, SH, zoom=0.91, rot=0.03, strength=0.26, radius=3200, light=(rx + 500, ay + 300))

    # ================================================================ B  Sriperumbudur, 2 Jan 2006, 23 weeks: lines 36-37
    bx, by = ctx.st(3, 1)
    t_lay = L(36) - 0.6
    t_06, t_fac, t_sri, t_che = W(36, "two thousand six"), W(36, "new factory"), W(36, "Shree-perum"), W(36, "Chennai")
    t_built, t_23, t_wk = W(37, "built"), W(37, "twenty-three"), W(37, "weeks")
    lx = bx - 1760
    head(F.CHENNAI_KICK_S, lx, by - 650, t_lay, size=96, align="left")
    Land(lx, by - 340, 300, 2006, t_06 - 0.05, fmt=lambda v: F.CHENNAI_DATE_S, rgb=INK, font="sten", align="left",
         spin_from=t_lay, **SPIN)
    note(F.CHENNAI_SRC, lx, by - 230, t_lay, size=80, align="left")
    rx = bx + 260
    add(LitTxt(F.CHENNAI_PLACE_S[0], rx, by - 500, 150, t_lay, t_sri, align="left", track=0.03))
    add(LitTxt(F.CHENNAI_PLACE_S[1], rx, by - 385, 100, t_lay, t_che, align="left", track=0.05))
    add(LitTxt(F.CHENNAI_NTH_S, rx, by - 285, 88, t_lay, t_fac, rgb=MUTE, align="left", track=0.05))
    add(LitTxt(F.WEEKS_PRE_S, lx, by + 60, 120, t_lay, t_built, align="left", track=0.05))
    Land(lx, by + 370, 330, F.WEEKS, t_23 - 0.05, fmt=lambda v: f"{F.WEEKS}", rgb=ACCENT_DEEP, font="fig",
         align="left", spin_from=t_lay, **SPIN)
    add(LitTxt(F.WEEKS_POST_S, lx + tw("23", 330, "fig", 0.03) + 50, by + 370, 140, t_lay, t_wk, align="left", track=0.05))
    tl = add(Tiles(bx + 690, by + 270, F.WEEKS, 12, 140, 140, 20, t_lay, t_built + 0.1, t_wk - t_built - 0.1,
                   style="week"))
    tW, _tH = tl.size()
    tx0 = bx + 690 - tW / 2
    add(Txt(F.WEEKS_QUOTE_S, tx0, by + 545, 84, t_wk, rgb=MUTE, align="left", track=0.04))
    note(F.WEEKS_UNIT_S, tx0, by + 640, t_lay, size=80, align="left")
    frame(L(36) + 0.45, bx - 6, by + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.24, radius=3200, light=(lx + 500, by - 350))
    frame(t_sri + 0.3, bx - 2, by + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.25, radius=3200, light=(rx + 600, by - 350))
    frame(t_built + 0.2, bx + 2, by, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3200, light=(bx, by + 300))
    frame(t_wk + 0.25, bx + 5, by - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.26, radius=3200, light=(bx, by + 300))
    frame(E(37) - 0.15, bx + 7, by - 3, SW, SH, zoom=0.91, rot=0.03, strength=0.26, radius=3200, light=(bx, by + 300))

    # ================================================================ C  India 58%; Chennai 25 million: lines 38-39
    cx, cy = ctx.st(3, 2)
    t_lay = L(38) - 0.6
    t_58, t_whar = W(38, "fifty-eight"), W(38, "Wharton")
    t_plant, t_25, t_mil = W(39, "Chennai"), W(39, "twenty-five"), W(39, "million")
    lx = cx - 1760
    head(F.INDIA_HEAD_S, lx, cy - 650, t_lay, size=100, align="left")
    add(ShareRow(lx + 430, cy + 20, 10, t_lay, [(t_58, F.LIT_INDIA)], w=146, h=300, gap=36, cols=5))
    gx = lx + 940
    Land(gx, cy - 10, 320, 58, t_58, fmt=lambda v: F.INDIA_SHARE_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    l1, l2 = "SHARE OF INDIA'S", "PHONE MARKET"
    assert l1 + " " + l2 == F.INDIA_LABEL_S
    add(LitTxt(l1, gx, cy + 120, 100, t_lay, t_58 + 0.1, align="left", track=0.04))
    add(LitTxt(l2, gx, cy + 225, 100, t_lay, t_58 + 0.2, align="left", track=0.04))
    rx = cx + 260
    head(F.PLANT_HEAD_S, rx, cy - 650, t_lay, size=100, align="left")
    tc = add(Tiles(rx + 420, cy + 10, F.PLANT_N, 5, 152, 152, 22, t_lay, t_25 - 0.25, t_mil - t_25 + 0.2, style="crate"))
    gx2 = rx + 940
    Land(gx2, cy - 90, 320, F.PLANT_N, t_25 - 0.05, fmt=lambda v: f"{F.PLANT_N}", rgb=ACCENT_DEEP, font="fig",
         align="left", spin_from=t_lay, **SPIN)
    add(LitTxt(F.PLANT_FIG_S.split(" ", 1)[1], gx2, cy + 35, 120, t_lay, t_mil, align="left", track=0.04))
    h1, h2 = F.PLANT_LABEL_S.split(" · ")
    add(LitTxt(h1, gx2, cy + 140, 92, t_lay, t_mil + 0.2, align="left", track=0.04))
    add(LitTxt(h2, gx2, cy + 240, 88, t_lay, t_mil + 0.3, rgb=MUTE, align="left", track=0.05))
    note(F.PLANT_UNIT_S, rx, cy + 560, t_lay, size=80, align="left")
    note(F.INDIA_SRC + " · BOTH FIGURES", lx, cy + 720, t_lay, size=80, align="left")
    frame(L(38) + 0.45, cx - 6, cy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.24, radius=3200, light=(lx + 700, cy - 100))
    frame(t_58 + 0.3, cx - 2, cy + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.25, radius=3200, light=(lx + 800, cy))
    frame(t_plant + 0.2, cx + 2, cy, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3200, light=(rx + 700, cy - 100))
    frame(t_mil + 0.3, cx + 5, cy - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.26, radius=3200, light=(rx + 800, cy))
    frame(E(39) - 0.15, cx + 7, cy - 3, SW, SH, zoom=0.91, rot=0.03, strength=0.26, radius=3200, light=(rx + 800, cy))

    # ================================================================ D  2007 worldwide: lines 40-41
    dx, dy = ctx.st(3, 3)
    t_lay = L(40) - 0.6
    t_ww, t_437, t_mil = W(40, "Worldwide"), W(40, "four hundred"), W(40, "million")
    t_12, t_half, t_smart = W(40, "one point two"), W(41, "half"), W(41, "smartphones")
    lx = dx - 1760
    head(F.UNITS07_YEAR_S, lx, dy - 650, t_lay, size=100, align="left")
    Land(lx, dy - 330, 340, F.UNITS07_N, t_437 - 0.05, fmt=lambda v: f"{F.UNITS07_N}", rgb=ACCENT_DEEP, font="fig",
         align="left", spin_from=t_lay, **SPIN)
    add(LitTxt(F.UNITS07_LABEL_S, lx, dy - 200, 100, t_lay, t_mil, align="left", track=0.04))
    Land(lx, dy - 20, 180, 1.2, t_12 - 0.05, fmt=lambda v: F.PER_DAY07_FIG_S, rgb=INK, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    add(LitTxt(F.PER_DAY07_LABEL_S, lx, dy + 80, 84, t_lay, t_12 + 0.2, rgb=MUTE, align="left", track=0.05))
    note(F.UNITS07_SRC, lx, dy + 170, t_lay, size=80, align="left")
    add(ShareRow(lx + 481, dy + 420, 10, t_lay, [(t_half, F.LIT_SMART)], w=80, h=176, gap=18, smart=True))
    Land(lx + 1010, dy + 500, 190, 50, t_half, fmt=lambda v: F.SMART07_FIG_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    add(LitTxt(F.SMART07_LABEL_S, lx, dy + 640, 96, t_lay, t_smart, align="left", track=0.04))
    note(F.SMART07_SRC.replace("NOKIA ANNUAL REPORT (20-F)", "20-F"), lx, dy + 730, t_lay, size=80, align="left")
    hx = dx - 130
    head(F.SHARE_LINE_HEAD_S, hx, dy - 650, t_lay, size=92, align="left")
    sl = add(ShareLine(dx + 930, dy - 120, 1560, 680, F.SHARE_LINE_PTS, t_lay, L(40) + 0.4, dur=1.2, y_max=45,
                       gaps=[F.SHARE_LINE_GAP], peak=(2007.85, F.SHARE_Q4_2007), peak_t=t_ww + 0.9,
                       years=(1997, 2000, 2007), yticks=(0, 20, 40), size=80, x0_year=1997, x1_year=2008))
    pkx, pky = sl.px(2007.85), sl.py(F.SHARE_Q4_2007)
    add(Txt(F.SHARE_PEAK_S, pkx - 80, pky - 40, 100, t_ww + 0.95, rgb=ACCENT_DEEP, align="right", track=0.04))
    note(F.SHARE_LINE_SRC, dx + 40, dy + 470, t_lay, size=80, align="left")
    note("DASHED: NO ESTIMATE FOR 1998-99", dx + 40, dy + 560, t_lay, size=80, align="left")
    frame(L(40) + 0.45, dx - 6, dy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.24, radius=3200, light=(lx + 600, dy - 250))
    frame(t_437 + 0.3, dx - 2, dy + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.25, radius=3200, light=(lx + 600, dy - 250))
    frame(t_12 + 0.3, dx + 1, dy, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3200, light=(lx + 600, dy))
    frame(t_half + 0.3, dx + 4, dy - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.26, radius=3200, light=(lx + 800, dy + 450))
    frame(E(41) - 0.15, dx + 6, dy - 3, SW, SH, zoom=0.91, rot=0.03, strength=0.26, radius=3200, light=(lx + 800, dy + 450))

    # ================================================================ E  one euro in five; ≈ €102 billion: lines 42-43
    ex, ey = ctx.st(3, 4)
    t_lay = L(42) - 0.6
    t_came, t_377, t_one5 = W(42, "came from"), W(42, "thirty-seven"), W(42, "one euro")
    t_end, t_100 = W(43, "end"), W(43, "hundred billion")
    lx = ex - 1760
    head(F.DS07_HEAD_S + " · " + F.UNIT_LOG, lx, ey - 650, t_lay, size=96, align="left")
    k_ = 0.66                                                  # 1A's logs, the same unit and proportions, smaller
    PITCH, D_, LEN, BG = 29.0 * k_, 25.0 * k_, 300.0 * k_, 22.0 * k_
    rows_y = [ey - 470 + 228 * i for i in range(5)]
    booms = []
    for i, n in enumerate(F.DS_ROWS):
        if i == 0:
            b = add(LogBoom(lx, rows_y[i], n, t_lay, fill_t=t_lay, fill_dur=0.0, pitch=PITCH, d=D_, length=LEN, bgap=BG,
                            sfx=False))
        else:
            b = add(LogBoom(lx, rows_y[i], n, t_lay, fill_t=t_came + 0.02 + 0.10 * (i - 1), fill_dur=0.25, pitch=PITCH,
                            d=D_, length=LEN, bgap=BG, sfx=(i == 1), faint=0.2))
        booms.append(b)
    booms[0].marks = [(0, 75, t_one5 + 0.05)]
    add(Loop(lx - 36, rows_y[0] - LEN / 2 - 26, booms[0].x_at(75) + D_ / 2 + 36, rows_y[0] + LEN / 2 + 26, t_one5 - 0.05,
             radii=(40, 40, 40, 40), width=14, dur=0.45))
    rx0 = booms[0].x_at(75) + D_ / 2 + 60
    add(Txt(F.DS07_PROFIT_S, rx0, rows_y[0] + 38, 104, t_lay, rgb=ACCENT_DEEP, align="left", track=0.04))
    rx = ex + 330
    Land(rx, ey - 90, 250, 37.7, t_377 - 0.05, fmt=lambda v: F.DS07_SALES_S, rgb=INK, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    add(LitTxt(F.DS07_SALES_LABEL_S + " · ALL FIVE ROWS", rx, ey + 15, 96, t_lay, t_377 + 0.3, align="left", track=0.04))
    Land(rx, ey + 220, 140, 5, t_one5 - 0.05, fmt=lambda v: F.ONE_IN_FIVE_S, rgb=ACCENT_DEEP, font="cond", align="left",
         spin_from=None, track=0.03)
    add(Txt(F.ONE_IN_FIVE_NOTE_S + " · THE TOP ROW", rx, ey + 310, 84, t_one5 + 0.1, rgb=MUTE, align="left", track=0.05))
    add(LitTxt(F.MV07_HEAD_S, rx, ey + 450, 92, t_lay, t_end, rgb=MUTE, align="left", track=0.06))
    Land(rx, ey + 625, 170, 102, t_100 - 0.05, fmt=lambda v: F.MV07_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    note(F.DS07_SRC, lx, ey + 645, t_lay, size=80, align="left")
    note(F.CALC_MV, lx, ey + 735, t_end, size=80, align="left")
    frame(L(42) + 0.45, ex - 6, ey + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.24, radius=3200, light=(lx + 800, ey - 450))
    frame(t_377 + 0.3, ex - 2, ey + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.25, radius=3200, light=(ex - 300, ey - 50))
    frame(t_one5 + 0.3, ex + 1, ey, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3200, light=(ex - 300, ey - 200))
    frame(t_100 + 0.3, ex + 4, ey - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.26, radius=3200, light=(rx + 500, ey + 500))
    frame(E(43) - 0.15, ex + 6, ey - 3, SW, SH, zoom=0.91, rot=0.03, strength=0.26, radius=3200, light=(rx + 500, ey + 500))

    # ================================================================ F  9 Jan 2007, San Francisco: line 44
    fx, fy = ctx.st(3, 5)
    t_lay = L(44) - 0.6
    t_jan, t_san, t_apple, t_nokb = W(44, "January"), W(44, "San"), W(44, "Apple"), W(44, "no keyboard")
    lx = fx - 1760
    ph = photo("P02", fx - 1010, fy - 130, 1380, 1024 / 683, t_lay, rot=-0.8)
    add(Txt(F.P02_LABEL_S[0], lx + 50, fy + 470, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    add(Txt(F.P02_LABEL_S[1], lx + 50, fy + 560, 80, t_lay, rgb=MUTE, align="left", track=0.05))
    rx = fx + 110
    Land(rx, fy - 420, 260, 2007, t_jan - 0.05, fmt=lambda v: F.IPHONE_DATE_S, rgb=INK, font="sten", align="left",
         spin_from=t_lay, **SPIN)
    add(LitTxt(F.IPHONE_PLACE_S, rx, fy - 265, 120, t_lay, t_san, align="left", track=0.05))
    add(LitTxt(F.IPHONE_WHAT_S, rx, fy - 145, 108, t_lay, t_apple, align="left", track=0.03))
    note(F.IPHONE_SRC, rx, fy - 55, t_lay, size=80, align="left")
    shp = add(TwoShapes(fx + 880, fy + 320, 460, t_lay, t_nokb, gap=420))
    (xk, _wk), (xs, _ws) = shp.xs()
    add(LitTxt(F.SHAPES_S[0], xk, fy + 645, 88, t_lay, t_lay + 0.1, rgb=MUTE, align="center", track=0.05))
    add(LitTxt(F.SHAPES_S[1], xs, fy + 645, 88, t_lay, t_nokb, rgb=ACCENT_DEEP, dim_rgb=MUTE, align="center", track=0.05))
    note(F.SHAPES_S[2], rx, fy + 735, t_lay, size=80, align="left")
    add(Arrow((fx + 1500, fy + 760), (fx + 2700, fy + 760), E(44) - 0.05, dur=0.5, width=22, head=90, rgb=ACCENT_LT))
    add(Veil(board, fx - 2000, fy - 960, fx + 2000, fy + 960, E(44) + 0.05, strength=0.30))
    frame(L(44) + 0.45, fx - 4, fy + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(fx - 900, fy - 100))
    frame(t_apple + 0.2, fx - 1, fy + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(rx + 600, fy - 250))
    frame(t_nokb + 0.25, fx + 3, fy, SW, SH, zoom=0.90, rot=0.02, strength=0.25, radius=3200, light=(fx + 800, fy + 300))
    frame(E(44) - 0.15, fx + 6, fy - 2, SW, SH, zoom=0.905, rot=0.03, strength=0.25, radius=3200, light=(fx + 500, fy + 100))
