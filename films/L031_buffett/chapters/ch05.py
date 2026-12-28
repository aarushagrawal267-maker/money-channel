"""Chapter 5  V · THE SCOREBOARD  (lines 59-75: Apple sold, the $1 trillion close, the tax, the handover, Berkshire's own
table, the share, the succession, his death).
Storey 5 (y = -10,800), travelled LEFT -> RIGHT: looms 5A..5F at x = 0, 5,400 ... 27,000 (5A sits 5,400 px right of J5).

Looms (ctx.st(5, k), k = 0..5 in visiting order):
    A k=0  lines 59-60  APPLE · END-2023: $174 BILLION lands on "one hundred seventy" (market value, end-2023) with two bars
                        on one scale (COST, END-2018 $36 BILLION in grey; VALUE, END-2023 in cobalt), ≈ 4.8× THE COST ·
                        COMPUTED on "five times"; right, SHARES HELD · SEC 13F, ONE BOBBIN = 100 MILLION APPLE SHARES: 9.16
                        bobbins (915.6 MILLION · 30 SEP 2023) UNWIND to 3 on "sold" (loose cobalt thread spins off),
                        300 MILLION · 30 SEP 2024, −67% OF THE SHARES · COMPUTED on "two-thirds"
    B k=1  line 61      MARKET VALUE: 28 AUG 2024 on "August"; FIRST US COMPANY OUTSIDE OF TECH (CNBC's words) on "outside
                        tech"; a brass pressure gauge ($0 ... $1.25T) whose needle swings past the cobalt $1T mark on
                        "close", $1 TRILLION lands on "one trillion", MARKET VALUE AT THE CLOSE, CLASS A CLOSE $696,502.02;
                        a dashed mark at 1B's $1.2 TRILLION (18 DEC 2026, AS OF) lights on "market value"
    C k=2  lines 62-65  PAYS OFF 1C's OPEN LOOP: P05 (the US Treasury Building, credited); 1C's plate INCOME TAX PAID returns:
                        1965 $0 (THE MILL, 1965) and 2024 $26.8 BILLION landing on "twenty-six point eight", FOUR PAYMENTS
                        TO THE IRS, ABOUT 5% OF ALL US CORPORATE TAX; the tag A US RECORD FOR ANY COMPANY on "ever"; the
                        mill's tally counter runs on "check" to 26,352 checks of $1 MILLION (EVERY 20 MINUTES, ALL OF 2024)
                        while a cobalt bar fills toward the $26.8 BILLION mark and stops short: = $26.35 BILLION, STILL
                        SHORT ($448 MILLION SHORT · COMPUTED); line 65: the mill icon lights on "mill", $0 ringed on "dime"
    D k=3  line 66      THE HANDOVER (plain type): 3 MAY 2025 · THE ANNUAL MEETING, 4 MAY 2025 · THE BOARD VOTES,
                        UNANIMOUSLY, 1 JAN 2026 · ABEL BECOMES CEO; the mill office's roster board BERKSHIRE HATHAWAY ·
                        CEO: WARREN E. BUFFETT · CEO UNTIL 31 DEC 2025 (it greys back a little) and the slat GREG ABEL ·
                        CEO FROM 1 JAN 2026 slides in on "Greg Abel"; no photo of Greg Abel (none available)
    E k=4  lines 67-72  THE SCOREBOARD, Berkshire's own table (2025 letter): 61 pairs of warp threads woven on "sixty-one"
                        (BERKSHIRE cobalt, S&P 500 ink, real yearly rows, one scale); 19.7% A YEAR on "nineteen point
                        seven", 10.5% on "ten point five"; ≈ 6,000,000% vs ≈ 46,000% on their words with the table's
                        exact figures small; line 71: $1,000 IN THE TABLE, ONE BOBBIN ≈ $462,000 (the index's result):
                        BERKSHIRE ≈ $61 MILLION = 132 bobbins wound on "sixty-one million" vs the index's ONE bobbin on
                        "four hundred" (ONE SCALE: 132 TO 1, COMPUTED FROM BERKSHIRE'S TABLE); line 72: the selvedge
                        lights a cobalt cell for each year ahead from "beat", 40 OF 61 YEARS AHEAD on "forty", rings on
                        1974 (−48.7%) and 2008 (−31.8%) on "almost half"
    F k=5  lines 73-75  ONE CLASS A SHARE on a ladder that is a LOG SCALE ($1 ... $1M, each rung ×10): $7.50 (DEC 1962 · HIS
                        FIRST BUY) on "seven dollars", a cobalt thread climbs to $863,236.63 (CLOSE · AS OF 18 DEC 2026,
                        the dated close; never the 24 Dec close) on "eight hundred", ×115,098 · COMPUTED; right, 18 SEP
                        2026 · CHAIRMAN EMERITUS · HOWARD G. BUFFETT, CHAIRMAN (plain type); LINE 75 BY THE CARE RULES: the
                        rest of the loom sinks back softly (the usual Veil) and a plain painted plate fades in with plain
                        ink type, 1 DEC 2026 on "first of December", AGED 96 on "ninety-six", BERKSHIRE HATHAWAY RELEASE ·
                        1 DEC 2026; no portrait, no band, no colour, no darkening, no camera change (the sky keeps
                        rising); the cobalt arrow out RIGHT after the line; then scene.py's normal turn (U5, J6).
Every number comes from ctx.F (facts.py: stage 1's FILM BLOCK + the stage 2 and 3 blocks). Facts land with Land (no
roll); bars, threads, windings, the needle and the counter's wheels are pictures. Nothing is added after E(75) + 0.4.
Rule 4: no typed string repeats 3+ spoken words.
"""
import kit
from kit import Txt
from engine import Print

from items import (COBALT, COBALT_DEEP, INK, MUTE, Arrow, Bar, Bobbins, Clips, DatePlate, Gauge, LitTxt, LogLadder,
                   MillIcons, NameSlat, Ring, RosterBoard, Rule, ScoreCloth, TallyCounter, Unwind, Veil)

GREY = (92, 86, 84)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note = ctx.add, ctx.frame, ctx.head, ctx.note

    def Land(*a, **k):
        return add(ctx.Land(*a, **k))
    SW, SH = ctx.SW, ctx.SH
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731

    def tag(text, x, y, t, size=84, rgb=COBALT):
        """a cobalt tag (TOP-LEFT at x, y), light type"""
        tg = kit.Tag(text, 0, 0, size, t, rgb=rgb, text_rgb=(248, 246, 238))
        tg.x = x + tg.width(res) / 2
        tg.y = y
        return add(tg)

    def photo(key, x, y, w, aspect, t_in, rot=0.0):
        h = w / aspect
        add(Print(key, x, y, w, rot=rot, t_in=t_in, border=0.03, pin=False, sfx=False))
        add(Clips(x, y - h / 2 - w * 0.03, w, t_in, rot=rot))
        return h

    # ================================================================ A  Apple at its peak, then mostly sold: lines 59-60
    ax, ay = ctx.st(5, 0)
    t_lay = L(59) - 0.6
    t_apl, t_worth, t_174 = W(59, "Apple"), W(59, "worth"), W(59, "one hundred seventy")
    t_5x, t_cost = W(59, "five times"), W(59, "cost")
    t_sold, t_23 = W(60, "sold"), W(60, "two-thirds")
    lx = ax - 1760
    head("APPLE  ·  END-2023", lx, ay - 650, t_lay, align="left")
    Land(lx, ay - 340, 260, F.APPLE["value_ye2023"] / 1e9, t_174 - 0.05, fmt=lambda v: F.APPLE_2023_S, align="left",
         rgb=COBALT_DEEP, font="slab", spin_from=t_lay, track=0.01, max_w=1700)
    add(LitTxt("MARKET VALUE, END-2023", lx, ay - 220, 96, t_lay, t_worth - 0.05, align="left", track=0.06))
    blen = 1640                                         # one scale: $174.3 BILLION = blen
    c_, v_ = F.APPLE_BARS
    add(Txt("COST, END-2018", lx, ay - 40, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    add(Bar(lx, ay + 40, blen * c_ / v_, 96, t_lay, t_lay, rgb=GREY, dur=0.3))
    add(Txt(F.APPLE_COST_S, lx + blen * c_ / v_ + 40, ay + 72, 92, t_lay, rgb=INK, align="left", track=0.04))
    add(LitTxt("VALUE, END-2023", lx, ay + 185, 84, t_lay, t_174 - 0.05, align="left", track=0.06))
    add(Bar(lx, ay + 265, blen, 96, t_lay, t_174 - 0.1, rgb=COBALT, dur=0.6))
    Land(lx, ay + 560, 200, F.apple_peak_mult, t_5x - 0.05, fmt=lambda v: F.APPLE_MULT_S, align="left", rgb=COBALT_DEEP,
         font="slab", spin_from=t_lay, track=0.0)
    add(LitTxt("THE COST  ·  COMPUTED", lx + tw(F.APPLE_MULT_S, 200, "slab", 0.0) + 50, ay + 530, 96, t_lay,
               t_cost - 0.05, align="left", track=0.06))
    note("2018 LETTER  ·  2023 ANNUAL REPORT", lx, ay + 680, t_lay, align="left", size=72)
    rx = ax + 200
    head("SHARES HELD  ·  " + F.SRC_13F, rx, ay - 650, t_lay, align="left", size=96)
    note(F.UNIT_APPLE_SH, rx, ay - 555, t_lay, align="left", size=80, rgb=COBALT_DEEP)
    s0, s1 = F.APPLE_SH_BOB

    def level(t, a_=t_sold - 0.1):
        u = kit.clamp((t - a_) / 1.3)
        return s0 - (s0 - s1) * (u * u * (3 - 2 * u))
    add(Unwind(rx + 90, ay - 140, 10, 155, 112, 320, t_lay, level))
    add(Txt(F.APPLE_SH_S[0], rx, ay + 160, 92, t_lay, rgb=INK, align="left", track=0.05))
    add(Txt(F.APPLE_SH_S[1], rx, ay + 270, 92, t_sold + 0.9, rgb=COBALT_DEEP, align="left", track=0.05))
    Land(rx, ay + 560, 200, F.apple_sold_2324, t_23 - 0.05, fmt=lambda v: F.APPLE_SOLD_S, align="left", rgb=COBALT_DEEP,
         font="slab", spin_from=t_lay, track=0.0)
    add(LitTxt("OF THE SHARES", rx + tw(F.APPLE_SOLD_S, 200, "slab", 0.0) + 50, ay + 530, 96, t_lay, t_23, align="left",
               track=0.06))
    note(F.SRC_13F + ", APPLE INC.  ·  CHANGE COMPUTED", rx, ay + 680, t_lay, align="left", size=72)
    frame(L(59) + 0.45, ax - 6, ay + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(ax - 900, ay - 300))
    frame(t_174 + 0.3, ax - 3, ay + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.27, radius=3200, light=(ax - 900, ay))
    frame(t_5x + 0.25, ax - 1, ay + 1, SW, SH, zoom=0.898, rot=0.0, strength=0.27, radius=3200, light=(ax - 900, ay + 400))
    frame(L(60) + 0.3, ax + 2, ay, SW, SH, zoom=0.90, rot=0.02, strength=0.27, radius=3200, light=(ax + 900, ay - 100))
    frame(t_23 + 0.2, ax + 4, ay - 1, SW, SH, zoom=0.903, rot=0.03, strength=0.27, radius=3200, light=(ax + 900, ay + 300))
    frame(E(60) - 0.15, ax + 6, ay - 2, SW, SH, zoom=0.905, rot=0.04, strength=0.27, radius=3200, light=(ax + 900, ay + 300))

    # ================================================================ B  the $1 trillion close: line 61
    bx, by = ctx.st(5, 1)
    t_lay = L(61) - 0.6
    t_aug, t_out_, t_close, t_1t, t_mv = (W(61, "August"), W(61, "outside tech"), W(61, "close"), W(61, "one trillion"),
                                          W(61, "market value"))
    lx = bx - 1760
    head("MARKET VALUE", lx, by - 650, t_lay, align="left")
    add(LitTxt(F.T1_DATE_S, lx, by - 410, 170, t_lay, t_aug - 0.05, align="left", track=0.02, font="slab"))
    Land(lx, by - 100, 280, 1.0, t_1t - 0.05, fmt=lambda v: F.T1_S, align="left", rgb=COBALT_DEEP, font="slab",
         spin_from=t_lay, track=0.01, max_w=1750)
    add(LitTxt(F.T1_NOTE_S, lx, by + 30, 100, t_lay, t_1t + 0.1, align="left", track=0.06))
    add(LitTxt(F.T1_FIRST_S, lx, by + 240, 110, t_lay, t_out_ - 0.05, align="left", track=0.04))
    add(Txt(F.T1_CLOSE_S, lx, by + 360, 84, t_1t + 0.45, rgb=INK, align="left", track=0.05))
    add(LitTxt(F.T1_GHOST_S, lx, by + 470, 78, t_lay, t_mv, align="left", track=0.05, rgb=COBALT_DEEP))
    note(F.SRC_T1, lx, by + 600, t_lay, align="left", size=74)
    add(Gauge(bx + 1000, by + 20, 610, t_lay, t_close - 0.15, F.mcap_aug2024 / 1e12, F.GAUGE_MAX_T, 1.0,
              labels=F.GAUGE_LABELS, dur=1.0, ghost=F.MCAP / 1e12, ghost_t=t_mv, label_size=72))
    frame(L(61) + 0.45, bx - 6, by + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(bx - 900, by - 300))
    frame(t_out_ + 0.2, bx - 3, by + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.27, radius=3200, light=(bx - 900, by + 200))
    frame(t_1t + 0.25, bx, by, SW, SH, zoom=0.90, rot=0.0, strength=0.27, radius=3300, light=(bx + 300, by - 100))
    frame(E(61) - 0.15, bx + 4, by - 2, SW, SH, zoom=0.905, rot=0.03, strength=0.27, radius=3300, light=(bx + 700, by + 100))

    # ================================================================ C  the tax: 1C's plate returns (loop A closes): 62-65
    cx, cy = ctx.st(5, 2)
    t_lay = L(62) - 0.6
    t_paid, t_268, t_itax = W(62, "paid"), W(62, "twenty-six"), W(62, "income tax")
    t_ever = W(63, "ever")
    t_chk, t_all, t_still, t_short = W(64, "check"), W(64, "all year"), W(64, "still"), W(64, "short")
    t_mill, t_dime = W(65, "mill"), W(65, "dime")
    php = photo("P05", cx - 1260, cy - 290, 1000, 1024 / 684, t_lay, rot=-0.7)
    note(F.PHOTO_TREASURY_S[0], cx - 1760, cy - 290 + php / 2 + 105, t_lay, align="left", size=76, rgb=INK)
    note(F.PHOTO_TREASURY_S[1], cx - 1760, cy - 290 + php / 2 + 185, t_lay, align="left", size=72)
    ox = cx - 600
    head("INCOME TAX PAID", ox, cy - 650, t_lay, align="left")
    add(Txt("1965", ox, cy - 450, 130, t_lay, rgb=INK, align="left", track=0.03, font="slab"))
    zx = ox + 520
    add(Txt("$0", zx, cy - 450, 190, t_lay, rgb=INK, align="left", track=0.0, font="slab"))
    add(LitTxt("THE MILL, 1965", zx + 330, cy - 475, 92, t_lay, t_mill - 0.05, align="left", track=0.06))
    add(MillIcons(zx + 1300, cy - 440, 1, 0, 300, t_lay))
    add(Ring(zx + tw("$0", 190, "slab", 0.0) / 2, cy - 512, 165, t_dime - 0.05, width=14, dur=0.45, ry=125))
    add(LitTxt("2024", ox, cy - 180, 130, t_lay, t_paid - 0.1, align="left", track=0.03, font="slab"))
    Land(zx, cy - 180, 200, F.TAX_2024 / 1e9, t_268 - 0.05, fmt=lambda v: F.TAX_2024_S, align="left", rgb=COBALT_DEEP,
         font="slab", spin_from=t_lay, track=0.01, max_w=1700)
    add(Txt(F.TAX_PAYMENTS_S + "  ·  " + F.TAX_SHARE_S, ox, cy - 65, 80, t_itax - 0.1, rgb=INK, align="left", track=0.05,
            max_w=2350))
    tag(F.TAX_RECORD_S, ox, cy + 15, t_ever - 0.05, size=80)
    note(F.SRC_2024, cx + 1760, cy + 195, t_lay, align="right", size=72)
    # the check counter: one $1 million check every 20 minutes, all of 2024
    t_run, t_stop = t_chk + 0.1, t_still - 0.05
    add(TallyCounter(cx - 1230, cy + 545, 820, 240, t_lay, t_run, t_stop, F.CHECKS_2024, digits=5))
    add(LitTxt("CHECKS OF $1 MILLION", cx - 1230, cy + 760, 84, t_lay, t_stop, track=0.06))
    k0 = cx - 650
    add(Txt(F.CHECK_RULE_S[0], k0, cy + 390, 84, t_chk - 0.05, rgb=INK, align="left", track=0.05))
    add(Txt(F.CHECK_RULE_S[1], k0, cy + 480, 76, t_all - 0.05, rgb=MUTE, align="left", track=0.05))
    Land(k0, cy + 640, 120, F.checks_2024 / 1e9, t_stop, fmt=lambda v: F.CHECKS_SUM_S, align="left", rgb=INK,
         font="slab", spin_from=t_lay, track=0.01, max_w=1150)
    add(Txt(F.STILL_SHORT_S, k0 + tw(F.CHECKS_SUM_S, 120, "slab", 0.01) + 70, cy + 635, 100, t_short - 0.05,
            rgb=COBALT_DEEP, align="left", track=0.06))
    trk0, trkL = k0, 2350                                # the track = the tax bill ($26.8 BILLION); the checks fill it
    add(Bar(trk0, cy + 715, trkL * F.CHECK_FRAC, 54, t_lay, t_run, rgb=COBALT, dur=t_stop - t_run, track=False))
    add(Bar(trk0, cy + 715, trkL, 54, t_lay, t_lay + 99, rgb=COBALT, track=True))
    add(Txt("THE 2024 BILL", trk0 + trkL, cy + 640, 76, t_lay, rgb=MUTE, align="right", track=0.05))
    add(Rule((trk0 + trkL, cy + 670), (trk0 + trkL, cy + 760), t_lay, dur=0.01, width=12, rgb=COBALT_DEEP))
    note(F.TAX_GAP_S, trk0 + trkL, cy + 800, t_short + 0.3, align="right", size=72)
    frame(L(62) + 0.45, cx - 6, cy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(cx - 1100, cy - 250))
    frame(t_268 + 0.3, cx - 3, cy + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.27, radius=3200, light=(cx + 500, cy - 200))
    frame(t_ever + 0.2, cx - 1, cy + 1, SW, SH, zoom=0.897, rot=0.0, strength=0.27, radius=3200, light=(cx + 900, cy - 100))
    frame(t_chk + 0.2, cx + 1, cy, SW, SH, zoom=0.90, rot=0.01, strength=0.27, radius=3200, light=(cx + 300, cy + 450))
    frame(t_short + 0.2, cx + 3, cy - 1, SW, SH, zoom=0.902, rot=0.02, strength=0.27, radius=3200, light=(cx + 800, cy + 550))
    frame(L(65) + 0.3, cx + 4, cy - 1, SW, SH, zoom=0.903, rot=0.03, strength=0.27, radius=3200, light=(cx + 300, cy - 450))
    frame(E(65) - 0.15, cx + 6, cy - 2, SW, SH, zoom=0.905, rot=0.04, strength=0.27, radius=3200, light=(cx + 300, cy - 400))

    # ================================================================ D  the handover: line 66
    dx, dy = ctx.st(5, 3)
    t_lay = L(66) - 0.6
    t_may, t_rec, t_greg, t_took, t_jan = (W(66, "May"), W(66, "recommend"), W(66, "Greg Abel"), W(66, "Abel took"),
                                           W(66, "first of January"))
    lx = dx - 1760
    head("THE HANDOVER", lx, dy - 650, t_lay, align="left")
    rows_ = ((F.HANDOVER_S[0], t_may - 0.05, dy - 400), (F.HANDOVER_S[1], t_rec - 0.05, dy - 120))
    for (txt, tl, yy) in rows_:
        d_, w_ = txt.split(" · ")
        add(LitTxt(d_, lx, yy, 140, t_lay, tl, align="left", track=0.02, font="slab"))
        add(LitTxt(w_ + (", UNANIMOUSLY" if "BOARD" in w_ else ""), lx, yy + 110, 92, t_lay, tl + 0.15, align="left",
                   track=0.05))
    add(LitTxt(F.ROSTER_NEW_S[1].split("FROM ")[1], lx, dy + 200, 140, t_lay, t_jan - 0.05, align="left", track=0.02,
               font="slab", rgb=COBALT_DEEP))
    add(LitTxt("ABEL BECOMES CEO", lx, dy + 310, 92, t_lay, t_jan + 0.1, align="left", track=0.05))
    note(F.SRC_PR0505, lx, dy + 520, t_lay, align="left", size=72)
    note("31 DEC 2025: REUTERS · 2 JAN 2026", lx, dy + 610, t_lay, align="left", size=72)
    rbx = dx + 930
    rb = add(RosterBoard(rbx, dy + 10, 1640, 1380, t_lay, "BERKSHIRE HATHAWAY  ·  CEO", slots=2))
    add(NameSlat(rbx, rb.slot_y(0), 1380, 380, t_lay, F.ROSTER_OLD_S[0], F.ROSTER_OLD_S[1], dim_t=t_took, name_size=120))
    add(NameSlat(rbx, rb.slot_y(1), 1380, 380, t_greg - 0.05, F.ROSTER_NEW_S[0], F.ROSTER_NEW_S[1], slide=900,
                 clip=(rbx - 770, rbx + 770), name_size=130))
    frame(L(66) + 0.45, dx - 6, dy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(dx - 1000, dy - 300))
    frame(t_greg + 0.4, dx - 2, dy + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.27, radius=3200, light=(dx + 900, dy + 200))
    frame(t_jan + 0.2, dx + 2, dy, SW, SH, zoom=0.90, rot=0.02, strength=0.27, radius=3200, light=(dx + 200, dy + 150))
    frame(E(66) - 0.15, dx + 5, dy - 2, SW, SH, zoom=0.905, rot=0.04, strength=0.27, radius=3200, light=(dx + 300, dy + 150))

    # ================================================================ E  THE SCOREBOARD: lines 67-72
    ex, ey = ctx.st(5, 4)
    t_lay = L(67) - 0.6
    t_own, t_61 = W(67, "own scoreboard"), W(67, "sixty-one")
    t_197, t_105 = W(68, "nineteen point seven"), W(69, "ten point five")
    t_6m, t_46k = W(70, "six million"), W(70, "forty-six thousand")
    t_th, t_61m, t_462 = W(71, "thousand dollars"), W(71, "sixty-one million"), W(71, "four hundred")
    t_beat, t_40, t_half = W(72, "beat"), W(72, "forty"), W(72, "almost half")
    t_sw = L(71) + 0.05                        # row B: the rates go, the $1,000 picture comes
    x0, pitch, k_, y0 = ex - 1760, 3520 / len(F.TABLE), 3.9, ey - 80
    head(F.SCORE_HEAD_S, x0, ey - 650, t_lay, align="left")
    # the key (top right) and the source
    add(Txt("S&P 500", ex + 1760, ey - 650, 84, t_lay, rgb=INK, align="right", track=0.05))
    add(Bar(ex + 1360, ey - 680, 60, 50, t_lay, t_lay, rgb=(70, 66, 70), dur=0.01, track=False))
    add(Txt("BERKSHIRE", ex + 1320, ey - 650, 84, t_lay, rgb=COBALT_DEEP, align="right", track=0.05))
    add(Bar(ex + 790, ey - 680, 60, 50, t_lay, t_lay, rgb=COBALT, dur=0.01, track=False))
    note(F.SRC_2025, ex + 1760, ey - 565, t_lay, align="right", size=72)
    sc = add(ScoreCloth(x0, y0, pitch, k_, F.TABLE, t_lay, t_61 - 0.45, dur=1.6, t_ahead=t_beat, y_sel=ey + 168))
    add(Txt(str(min(F.TABLE)), x0, ey + 288, 72, t_lay, rgb=MUTE, align="left", track=0.04))
    add(Txt(str(max(F.TABLE)), ex + 1760, ey + 288, 72, t_lay, rgb=MUTE, align="right", track=0.04))
    # row B, phase 1 (lines 68-70): the rates and the overall gains
    b1, b2, b3 = ex - 1760, ex - 850, ex + 150
    Land(b1, ey + 585, 250, F.CAGR_BRK * 100, t_197 - 0.05, fmt=lambda v: F.CAGR_S[0], align="left", rgb=COBALT_DEEP,
         font="slab", spin_from=t_lay, track=0.0, t_out=t_sw)
    add(LitTxt(F.CAGR_LABEL_S[0], b1, ey + 700, 92, t_lay, t_197 + 0.1, align="left", track=0.06, t_out=t_sw))
    Land(b2, ey + 585, 250, F.CAGR_SP * 100, t_105 - 0.05, fmt=lambda v: F.CAGR_S[1], align="left", rgb=INK,
         font="slab", spin_from=t_lay, track=0.0, t_out=t_sw)
    add(LitTxt(F.CAGR_LABEL_S[1], b2, ey + 700, 92, t_lay, t_105 + 0.1, align="left", track=0.06, t_out=t_sw))
    add(LitTxt("OVERALL GAIN  ·  1964-2025", b3, ey + 385, 92, t_lay, L(70) + 0.1, align="left", track=0.06, t_out=t_sw))
    Land(b3, ey + 545, 150, F.OVERALL_BRK_PCT, t_6m - 0.05, fmt=lambda v: F.OVERALL_ROUND_S[0], align="left",
         rgb=COBALT_DEEP, font="slab", spin_from=t_lay, track=0.0, t_out=t_sw)
    Land(b3, ey + 700, 150, F.OVERALL_SP_PCT, t_46k - 0.05, fmt=lambda v: F.OVERALL_ROUND_S[1], align="left",
         rgb=INK, font="slab", spin_from=t_lay, track=0.0, t_out=t_sw)
    add(Txt("TABLE: " + F.OVERALL_S[0], ex + 1760, ey + 545, 74, t_6m + 0.2, rgb=MUTE, align="right", track=0.05,
            t_out=t_sw))
    add(Txt("TABLE: " + F.OVERALL_S[1], ex + 1760, ey + 700, 74, t_46k + 0.2, rgb=MUTE, align="right", track=0.05,
            t_out=t_sw))
    # row B, phase 2 (line 71): $1,000 on one scale, ONE BOBBIN = the index's result
    t_b = t_sw + 0.45
    add(Txt(F.THOUSAND_HEAD_S, x0, ey + 400, 92, t_b, rgb=INK, align="left", track=0.05))
    Land(ex + 1760, ey + 405, 110, F.thousand_brk, t_61m - 0.05, fmt=lambda v: F.THOUSAND_DISP[0], align="right",
         rgb=COBALT_DEEP, font="slab", spin_from=t_b, track=0.01)
    add(Txt("BERKSHIRE", ex + 1720 - tw(F.THOUSAND_DISP[0], 110, "slab", 0.01), ey + 400, 92, t_b, rgb=INK,
            align="right", track=0.05))
    add(Bobbins(ex - 1705, ey + 552, 1, 1, 0, 0, 42, 72, t_b, lit=lambda t, a_=t_462: kit.clamp((t - a_ + 0.1) / 0.4),
                rgb=(70, 66, 70)))
    add(Txt("S&P 500", ex - 1640, ey + 530, 84, t_b, rgb=INK, align="left", track=0.05))
    Land(ex - 1640, ey + 640, 100, F.thousand_sp, t_462 - 0.05, fmt=lambda v: F.THOUSAND_DISP[1], align="left", rgb=INK,
         font="slab", spin_from=t_b, track=0.01)
    add(Txt(F.THOUSAND_UNIT_S, x0, ey + 760, 74, t_b, rgb=COBALT_DEEP, align="left", track=0.05))
    nk = F.THOUSAND_BOB
    add(Bobbins(ex - 860, ey + 485, 44, 3, 59, 82, 42, 72, t_b, lit=lambda t, a_=t_61m: nk * kit.clamp((t - a_ + 0.1) / 0.9)))
    add(Txt(F.THOUSAND_RATIO_S, ex + 1760, ey + 775, 72, t_b, rgb=MUTE, align="right", track=0.05))
    # line 72: the years ahead (the selvedge), 40 of 61, the worst years ringed
    Land(ex + 1760, ey - 400, 150, F.years_beat, t_40 - 0.05, fmt=lambda v: F.BEAT_S, align="right", rgb=COBALT_DEEP,
         font="slab", spin_from=L(72) - 0.2, track=0.0)
    add(Txt("COBALT CELL BELOW = A YEAR AHEAD", ex + 1760, ey - 315, 72, t_beat, rgb=MUTE, align="right", track=0.05))
    for yr, tr in ((1974, t_half - 0.05), (2008, t_half + 0.2)):
        tx, ty = sc.tip(yr)
        add(Ring(tx, ty, 72, tr, width=12, dur=0.35))
        add(Txt(F.WORST_S[yr], sc.x_of(yr), ey + 290, 96, tr, rgb=COBALT_DEEP, track=0.04))
    frame(L(67) + 0.45, ex - 4, ey + 4, SW, SH, zoom=0.86, rot=-0.03, strength=0.22, radius=3600, light=(ex - 600, ey - 300))
    frame(t_61 + 0.3, ex - 3, ey + 3, SW, SH, zoom=0.885, rot=-0.02, strength=0.24, radius=3600, light=(ex, ey - 250))
    frame(t_197 + 0.3, ex - 2, ey + 2, SW, SH, zoom=0.893, rot=-0.01, strength=0.26, radius=3300, light=(ex - 1300, ey + 400))
    frame(t_105 + 0.3, ex - 1, ey + 1, SW, SH, zoom=0.896, rot=0.0, strength=0.26, radius=3300, light=(ex - 500, ey + 450))
    frame(t_46k + 0.3, ex, ey, SW, SH, zoom=0.898, rot=0.01, strength=0.26, radius=3300, light=(ex + 900, ey + 500))
    frame(t_61m + 0.3, ex + 1, ey, SW, SH, zoom=0.90, rot=0.015, strength=0.26, radius=3300, light=(ex + 400, ey + 500))
    frame(t_462 + 0.3, ex + 2, ey - 1, SW, SH, zoom=0.90, rot=0.02, strength=0.26, radius=3300, light=(ex - 1100, ey + 500))
    frame(t_40 + 0.2, ex + 3, ey - 1, SW, SH, zoom=0.902, rot=0.025, strength=0.26, radius=3400, light=(ex + 700, ey - 200))
    frame(E(72) - 0.15, ex + 5, ey - 2, SW, SH, zoom=0.905, rot=0.03, strength=0.26, radius=3400, light=(ex - 500, ey + 0))

    # ================================================================ F  the share; the succession; line 75: 73-75
    fx, fy = ctx.st(5, 5)
    t_lay = L(73) - 0.6
    t_750, t_800, t_share = W(73, "seven dollars"), W(73, "eight hundred"), W(73, "share")
    t_sep, t_em, t_how = W(74, "September"), W(74, "Emeritus"), W(74, "Howard")
    t_died, t_dec1, t_96 = W(75, "died"), W(75, "first of December"), W(75, "ninety-six")
    head("ONE CLASS A SHARE", fx - 1760, fy - 650, t_lay, align="left")
    lad = add(LogLadder(fx - 1350, fy + 600, 420, 180, t_lay, F.FIRST_BUY_PRICE, F.PRICE_NOW, t_750 + 0.25, dur=1.7,
                        rungs=len(F.LADDER_RUNGS)))
    for v, s_ in zip(F.LADDER_RUNGS, F.LADDER_RUNG_SHORT):
        add(Txt(s_, fx - 1610, lad.y_of(v) + 28, 78, t_lay, rgb=MUTE, align="right", track=0.04))
    px_ = fx - 1000
    Land(px_, fy - 420, 150, F.PRICE_NOW, t_800 - 0.05, fmt=lambda v: F.PRICE_NOW_S, align="left", rgb=COBALT_DEEP,
         font="slab", spin_from=t_lay, track=0.0, max_w=1150)
    add(LitTxt("CLOSE  ·  AS OF " + F.LATEST_CLOSE_DATE.upper(), px_, fy - 320, 84, t_lay, t_800, align="left", track=0.05))
    note(F.SRC_CLOSE.split(" · ")[1], px_, fy - 235, t_lay, align="left", size=72)
    add(Txt(F.PRICE_MULT_DISP, px_, fy + 30, 110, t_share - 0.1, rgb=INK, align="left", track=0.04))
    note(F.LADDER_NOTE_S, px_, fy + 140, t_lay, align="left", size=78)
    Land(px_, fy + 470, 150, F.FIRST_BUY_PRICE, t_750 - 0.05, fmt=lambda v: F.PRICE_1962_S, align="left", rgb=INK,
         font="slab", spin_from=t_lay, track=0.0)
    add(LitTxt(F.LADDER_POINTS[0][2], px_, fy + 570, 84, t_lay, t_750, align="left", track=0.05))
    rx = fx + 350
    add(LitTxt(F.EMERITUS_S[0], rx, fy - 560, 130, t_lay, t_sep - 0.05, align="left", track=0.02, font="slab"))
    add(LitTxt(F.EMERITUS_S[1], rx, fy - 380, 128, t_lay, t_em - 0.05, align="left", track=0.02, font="slab"))
    add(LitTxt(F.EMERITUS_S[2], rx, fy - 240, 100, t_lay, t_how - 0.05, align="left", track=0.05))
    note(F.SRC_PR0918, rx, fy - 150, t_lay, align="left", size=72)
    # line 75 (care rules): the loom sinks back softly; a plain painted plate, plain ink type, the release as source
    t_v = L(75) - 0.05
    add(Veil(ctx.board, fx - 1900, fy - 880, fx + 300, fy + 880, t_v, strength=0.30, dur=0.9))
    add(Veil(ctx.board, fx + 300, fy - 880, fx + 1900, fy + 60, t_v, strength=0.30, dur=0.9))
    pcx = fx + 1065
    add(DatePlate(pcx, fy + 400, 1400, 500, t_dec1 - 0.25, dur=0.6))
    add(Txt(F.DIED_PLATE_S[0], pcx, fy + 380, 170, t_dec1 - 0.1, rgb=INK, track=0.03, font="slab"))
    add(Txt(F.DIED_PLATE_S[1], pcx, fy + 560, 130, t_96 - 0.1, rgb=INK, track=0.06))
    add(Txt(F.SRC_PR1201, pcx, fy + 735, 72, t_dec1 - 0.1, rgb=MUTE, track=0.05))
    add(Arrow((fx + 1250, fy + 795), (fx + 1900, fy + 795), E(75) - 0.05, dur=0.45, width=20, head=80, rgb=COBALT))
    frame(L(73) + 0.45, fx - 6, fy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(fx - 1000, fy + 300))
    frame(t_750 + 0.25, fx - 4, fy + 3, SW, SH, zoom=0.893, rot=-0.03, strength=0.26, radius=3200, light=(fx - 900, fy + 300))
    frame(t_800 + 0.3, fx - 2, fy + 2, SW, SH, zoom=0.897, rot=-0.01, strength=0.27, radius=3200, light=(fx - 900, fy - 300))
    frame(L(74) + 0.3, fx, fy, SW, SH, zoom=0.90, rot=0.0, strength=0.27, radius=3200, light=(fx + 800, fy - 400))
    frame(t_how + 0.2, fx + 2, fy, SW, SH, zoom=0.902, rot=0.01, strength=0.27, radius=3200, light=(fx + 900, fy - 300))
    # line 75: the same calm drift (no push, no change of light strength), the light resting between the plate and the loom
    frame(L(75) + 0.3, fx + 3, fy, SW, SH, zoom=0.903, rot=0.015, strength=0.26, radius=3400, light=(fx + 500, fy + 150))
    frame(E(75) - 0.15, fx + 5, fy - 1, SW, SH, zoom=0.905, rot=0.02, strength=0.26, radius=3400, light=(fx + 600, fy + 250))
