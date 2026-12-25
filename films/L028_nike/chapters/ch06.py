"""Chapter 6  VI · NIKE TODAY, AND THREE LESSONS  (lines 70-91).  Row 6 (y = 13,500), travelled RIGHT -> LEFT: cards
6A..6F at x = 27,000, 21,600 ... 0. The longest chapter (22 lines, 113 s): Nike today on four cards, then the three lessons
on two (lesson one on E; lessons two and three on F, one half each, with half-card close-ups; then the whole of F for the
hindsight warning and the team). (LAYOUT.md planned A 70 / B 71-72 / C 73-74 / D 75-76 / E 77-79 / F 80-91; the stations
are re-cut so that the twelve lesson lines get two cards: A = 70-72, B = 73-74, C = 75-77, D = 78-79, E = 80-83,
F = 84-91. Every callback of the plan is kept.)

Cards (ctx.st(6, k), k = 0..5 in visiting order):
    A k=0  lines 70-72  answering ch5's "?" at once: P07 (a Nike store, Canada) with the blue tag JUNE 2017 (on "announced")
                        and the 10-K's own name for the push, 'CONSUMER DIRECT OFFENSE' (on "push"); right NIKE DIRECT (on
                        "directly") · ITS OWN SHOPS + ITS APP (on "stores"); three strips of 25 studs, each = 100% of that
                        year's NIKE Brand revenue (ONE STUD = 4%), laid out in pencil: blue = sold direct, black = the
                        rest: FISCAL 2017 28% (on "twenty-eight"), FISCAL 2024 44% (on "forty-four"), FISCAL 2026 39% (on
                        "thirty-nine"; 2024's level stays in pencil and a dashed blue mark drops from it on "slipped")
    B k=1  lines 73-74  a RECREATED 10-K page (serif, a blue FISCAL 2026 index tab; the only words besides FORM 10-K are the
                        filing's own: "Repositioning NIKE Brand Digital as a full-price platform and reinvesting in
                        wholesale distribution"), a pencil bracket on "report", highlighted line by line on "online" /
                        "full-price" / "reinvesting" / "wholesale"; right FISCAL 2026 VS 2025 at ONE STUD = $1 BILLION (the
                        unit back to card 1A's): WHOLESALE 27.5 black studs (its 2025 level 25.9; the extra studs set down
                        on "rose"), +6% on "six"; NIKE DIRECT 18.8 blue studs, the last 1.1 go back to pencil on "fell",
                        −6% on "six"
    C k=2  lines 75-77  1A's sheet again (46.4 black studs, ONE STUD = $1 BILLION · THE SHEET OF CARD 1A): $46.4B on
                        "forty-six" (REVENUE · YEAR ENDED MAY 31, 2026; FY2024 $51.4B · FY2025 $46.3B); PROFIT on the same
                        scale: FY2024 5.7 blue studs ($5.7B), FY2026 3.1 blue (on "three", $3.1B), the rest of 2024's in
                        pencil, −45% on "forty-five" (IN TWO YEARS); line 77: 5E's swing tag swings in on "bet" (THE BET,
                        1984) and JORDAN BRAND lands on it on "Brand"; the first 7.0 studs of the sheet turn blue with a
                        loop and $7.0B lands on "seven"; ≈ 15% (OF ALL SALES) on "fifteen"
    D k=3  lines 78-79  P08 (the Nike World Campus sign) with the blue tag PHIL KNIGHT · 'OUR CHAIRMAN EMERITUS' (on
                        "chairman"); WHO CONTROLS NIKE: 5B's two class chips (CLASS A lit on "Class"; CLASS B pale); CLASS A
                        STOCK = 100% as a leather strip: on "seventy-nine" a blue thread is sewn along 79% of it, SWOOSH, LLC
                        · FORMED BY KNIGHT (on "company"), ≈ 79% · JUN 30, 2026; four seats (a picture, not the board's
                        size), three lit blue on "three-quarters": 3/4 OF THE SEATS · ELECTED BY CLASS A
    E k=4  lines 80-83  THREE LESSONS (SINCE 1964 · 60+ YEARS on "sixty"; FOR EDUCATION ONLY · NOT INVESTMENT ADVICE): three
                        leather lesson tags laid out (1 · CASH FIRST lit on "one"; 2 and 3 light on F). Lesson one: card 4C
                        again (20 studs, 15 blue: the punch goes through the last five on "cash"; STILL PROFITABLE / $5,000
                        SHORT); TIED UP · MAY 31, 2026: 13.4 GUM studs ($1 BILLION each) set down on "thirteen" with
                        = $13.4B, INVENTORY $7.5B (on "unsold"), OWED BY STORES $5.9B (on "bills"); CASH, THEN GROWTH
                        (on "before"): a row of ten pencil studs, four set in blue on "cash", six in black on "growth";
                        chips SIDE BUSINESS (on "side", 1F's) and HOUSEHOLD (on "household")
    F k=5  lines 84-91  the RIGHT half close (84-86): 2 · A NAME IS EARNED (on "two"); 2C's $35 invoice (a RECREATION) and
                        5C's plain ring; $35 on "thirty-five" (a blue ring on the invoice); a blue thread 1971 -> 2026 and
                        55 YEARS on "fifty-five"; WHAT GAVE IT VALUE: PRODUCTS · ATHLETES; YOUR REPUTATION (on
                        "reputation"), CHEAP AT FIRST (on "cheap"), a leather strip sewn stitch by stitch from "builds" to
                        "promise" (EACH PROMISE KEPT, ONE MORE STITCH). The LEFT half close (87-88): 3 · NEVER ONE SOURCE (on
                        "three"); 1971 · BLUE RIBBON: studs tied by 1F's blue threads to ONITSUKA · ONE SUPPLIER, cut by the
                        round knife on "turned" (2A's cut); YOUR INCOME: threads to EMPLOYER / CLIENT, then a second, thinner
                        thread to SOURCE NO. 2 on "second", SMALL IS FINE on "small". Then the camera pulls back to the whole
                        card (the band below is laid out as it starts; the two halves sink back a little): HINDSIGHT stamped
                        in brown ink on "hindsight", SIMILAR BETS SANK OTHERS (on "companies"), A SURVIVOR'S STORY, NOT A
                        RECIPE (on "failed"); the people as leather chips on their words: LUCK, PATIENT LENDERS, KNIGHT,
                        BOWERMAN, DAVIDSON, NISSHO IWAI, THOUSANDS MORE (≈ 73,000 PEOPLE WORK AT NIKE TODAY); NO LONE GENIUS
                        (on "genius"), a blue stitched loop round the chips and A TEAM on "team"; the blue arrow out LEFT
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. The last key is E(91) + 0.2 (A TEAM
lands on the line's last word: the card holds 0.6 s after it); chapters/finale.py adds the turn onto U6 and the lift-off.
"""
import kit
from kit import Txt
from engine import Print

from items import (BLUE, BLUE_DEEP, CHESTNUT, CHESTNUT_HI, FOIL, GUM_INK, INK, MUTE, Arrow, Chip, FilingPage, GoldRing,
                   InkStamp, Invoice, LeatherTag, LitTxt, Loop, Mount, Punch, RoundKnife, Rule, Seats, ShareBar, StitchRow,
                   StudSheet, SwingTag, Tacks, Threads, Veil)

NEVER = 1e9


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    def photo(key, x, y, w, aspect, t_in, rot):
        h = w / aspect
        add(Mount(x, y, w, h, t_in, rot=rot, pad=36))
        add(Print(key, x, y, w, rot=rot, t_in=t_in, border=0.0, pin=False, sfx=False))
        add(Tacks(x, y, w, h, t_in, rot=rot, inset=8))
        return h

    def tag(text, x, y, t, size=84, left=True):
        tg = kit.Tag(text, 0, 0, size, t, rgb=BLUE, text_rgb=(255, 255, 255))
        tg.x = x + (tg.width(res) / 2 if left else 0)
        tg.y = y
        return add(tg)

    def lesson_tag(x, y, w, h, t_in, lit_t, text, size=100):
        return add(LeatherTag(x, y, w, h, t_in, lit_t, lines=[(text, size)], base=CHESTNUT, hi=CHESTNUT_HI, ink=FOIL))

    # ================================================================ A  the direct push and its reversal: lines 70-72
    ax, ay = ctx.st(6, 0)
    t_lay = L(70) - 0.6                                  # card A is 5,400 px from J6: laid out before the J hold ends
    t_ann, t_push, t_dir, t_sto = W(70, "announced"), W(70, "push"), W(70, "directly"), W(70, "stores")
    t_28, t_44, t_39, t_slip = W(71, "twenty-eight"), W(71, "forty-four"), W(72, "thirty-nine"), W(72, "slipped")
    pw = 1180
    asp = 1024 / 683
    px_, py_ = ax - 1780 + 70 + pw / 2, ay - 130
    ph = photo("P07", px_, py_, pw, asp, t_lay, -0.6)
    tag(F.CDO_DATE, px_ - pw / 2 + 20, py_ - ph / 2 - 125, t_ann - 0.05, size=92)
    note("PHOTO: A NIKE STORE, CANADA", ax - 1740, py_ + ph / 2 + 150, t_lay, align="left", max_w=1400)
    add(LitTxt("'" + F.CDO_WORDS + "'", ax - 1740, py_ + ph / 2 + 300, 120, t_lay, t_push, rgb=BLUE_DEEP, align="left",
               track=0.04, max_w=1420))
    xr = ax + 100
    add(LitTxt("NIKE DIRECT", xr, ay - 560, 150, t_lay, t_dir, rgb=INK, align="left", track=0.04))
    add(LitTxt("ITS OWN SHOPS + ITS APP", xr, ay - 455, 92, t_lay, t_sto, rgb=MUTE, align="left", track=0.06))
    add(Txt("EACH STRIP = 100% OF THE NIKE BRAND'S REVENUE", xr, ay - 330, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    ps = 58.0
    rows = [(2017, ay - 200, t_28), (2024, ay + 50, t_44), (2026, ay + 300, t_39)]
    for yr, yl, t_ in rows:
        n_d = F.DIRECT_STUDS[yr]
        add(Txt(f"FISCAL {yr}", xr, yl, 92, t_lay, rgb=INK, align="left", track=0.05))
        fills = [(t_lay, 0, F.STRIP_N, "ghost", 0.0), (t_ - 0.05, 0, n_d, "blue", 0.35)]
        if yr == 2026:                                   # 2024's level stays in pencil: the slip back
            fills.append((t_ + 0.3, F.DIRECT_STUDS[2024], F.STRIP_N, "black", 0.3))
        else:
            fills.append((t_ + 0.3, n_d, F.STRIP_N, "black", 0.3))
        add(StudSheet(xr, yl + 30, F.STRIP_N, F.STRIP_N, ps, t_lay, fills=fills, sfx=(yr != 2017)))
        add(Land(ax + 1780, yl + 30 + ps, 150, F.direct_share[yr], t_ - 0.02, fmt=lambda v, y_=yr: F.DIRECT_S[y_],
                 align="right", rgb=BLUE_DEEP, spin_from=t_lay))
    x24 = xr + F.DIRECT_STUDS[2024] * ps                 # 2024's level, dropped as a dashed mark onto 2026's strip
    add(Rule((x24, ay + 50 + 30 + ps + 12), (x24, ay + 300 + 30 + ps + 14), t_slip - 0.05, dur=0.4, width=10, rgb=BLUE,
             dash=(26, 18)))
    add(Txt("BLUE = SOLD DIRECT  ·  BLACK = THE REST  ·  " + F.STRIP_UNIT, xr, ay + 500, 84, t_lay, rgb=MUTE, align="left",
            track=0.05, max_w=1680))
    note("SOURCES: " + F.SRC_K17 + " (ITS WORDS, 28%)  ·  " + F.SRC_K24 + " (44%)  ·  " + F.SRC_K26_S + " (39%)", ax - 1740,
         ay + 745, t_lay, align="left", max_w=3480)
    frame(L(70) + 0.45, ax - 10, ay, SW, SH, rot=-0.1, strength=0.28, light=(ax - 900, ay - 250), radius=2700)
    frame(t_dir + 0.1, ax - 15, ay + 5, SW, SH, zoom=Z * 1.01, rot=-0.05, strength=0.28, light=(ax + 700, ay - 450), radius=2700)
    frame(L(71) + 0.3, ax - 20, ay + 5, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(ax + 900, ay - 100), radius=2700)
    frame(t_44 + 0.2, ax - 25, ay + 8, SW, SH, zoom=Z * 1.024, rot=0.05, strength=0.28, light=(ax + 900, ay + 100), radius=2700)
    frame(L(72) + 0.2, ax - 28, ay + 10, SW, SH, zoom=Z * 1.03, rot=0.1, strength=0.28, light=(ax + 900, ay + 300), radius=2800)
    frame(E(72) - 0.1, ax - 32, ay + 10, SW, SH, zoom=Z * 1.034, rot=0.13, strength=0.28, light=(ax + 700, ay + 250),
          radius=2900)

    # ================================================================ B  the filing's words; wholesale vs Nike Direct: lines 73-74
    bx, by = ctx.st(6, 1)
    t_lay = L(73) - 0.5
    t_rep, t_onl, t_full, t_rein, t_whl = (W(73, "report"), W(73, "online"), W(73, "full-price"), W(73, "reinvesting"),
                                           W(73, "wholesale"))
    t_rose, t_6a, t_fell, t_6b = W(74, "rose"), W(74, "six"), W(74, "fell"), W(74, "six", nth=1)
    add(FilingPage(bx - 930, by - 770, 1640, 1410, t_lay, F.K26_QUOTE, hl=(t_onl - 0.05, t_full - 0.1, t_rein - 0.05,
                                                                          t_whl + 0.1),
                   size=82, rot=0.8, head="FORM 10-K", tab="FISCAL 2026", note=F.RECREATION + " · THE FILING'S OWN WORDS",
                   bracket_t=t_rep))
    note("SOURCE: " + F.SRC_K26_S + " (FILED JUL 15, 2026): ITS WORDS (THE QUOTE) AND ITS FIGURES  ·  THE PAGE: " + F.RECREATION,
         bx - 1740, by + 745, t_lay, align="left", max_w=3480)
    x1 = bx + 160
    head("FISCAL 2026 VS 2025", x1, by - 620, t_lay, align="left")
    pb = 110.0
    add(Txt("WHOLESALE", x1, by - 470, 130, t_lay, rgb=INK, align="left", track=0.04))
    add(Txt(F.WHOLE26_S, x1 + 10 * pb, by - 470, 110, t_lay, rgb=INK, align="right", track=0.03))
    add(StudSheet(x1, by - 430, F.WHOLE26_STUDS, 10, pb, t_lay,
                  fills=[(t_lay, 0, F.WHOLE25_STUDS, "black", 0.0), (t_lay, F.WHOLE25_STUDS, 28, "ghost", 0.0),
                         (t_rose - 0.05, F.WHOLE25_STUDS, F.WHOLE26_STUDS, "black", 0.35)]))
    add(Land(bx + 1780, by - 150, 200, F.whole_chg, t_6a - 0.02, fmt=lambda v: F.WHOLE_CHG_S, align="right", rgb=BLUE_DEEP,
             spin_from=t_lay))
    add(Txt("NIKE DIRECT", x1, by + 30, 130, t_lay, rgb=INK, align="left", track=0.04))
    add(Txt(F.DIRECT26_S, x1 + 10 * pb, by + 30, 110, t_lay, rgb=INK, align="right", track=0.03))
    add(StudSheet(x1, by + 70, F.DIRECT25_STUDS, 10, pb, t_lay,
                  fills=[(t_lay, 0, F.DIRECT25_STUDS, "blue", 0.0), (t_fell - 0.05, F.DIRECT26_STUDS, F.DIRECT25_STUDS, "ghost",
                                                                     0.3)]))
    add(Land(bx + 1780, by + 280, 200, F.direct_chg, t_6b - 0.02, fmt=lambda v: F.DIRECT_CHG_S, align="right", rgb=BLUE_DEEP,
             spin_from=t_lay))
    add(Txt("FISCAL 2025: WHOLESALE " + F.WHOLE25_S + "  ·  NIKE DIRECT " + F.DIRECT25_S, x1, by + 420, 84, t_lay, rgb=MUTE,
            align="left", track=0.05, max_w=1620))
    add(Txt("PENCIL = THE CHANGE", x1, by + 515, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    add(Txt(F.UNIT_BACK, x1, by + 610, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    frame(L(73) + 0.45, bx - 10, by, SW, SH, rot=-0.1, strength=0.28, light=(bx - 900, by - 200), radius=2700)
    frame(t_full + 0.1, bx - 15, by + 5, SW, SH, zoom=Z * 1.012, rot=-0.05, strength=0.28, light=(bx - 900, by), radius=2600)
    frame(L(74) + 0.3, bx - 20, by + 5, SW, SH, zoom=Z * 1.022, rot=0.02, strength=0.28, light=(bx + 900, by - 250),
          radius=2700)
    frame(E(74) - 0.1, bx - 28, by + 10, SW, SH, zoom=Z * 1.032, rot=0.1, strength=0.28, light=(bx + 900, by + 50), radius=2800)

    # ================================================================ C  fiscal 2026 on 1A's sheet; profit; Jordan Brand: lines 75-77
    cx, cy = ctx.st(6, 2)
    t_lay = L(75) - 0.5
    t_rev, t_46 = W(75, "revenue"), W(75, "forty-six")
    t_prof, t_31, t_45 = W(76, "Profit"), W(76, "three"), W(76, "forty-five")
    t_bet, t_brand, t_7, t_15 = W(77, "bet"), W(77, "Brand"), W(77, "seven"), W(77, "fifteen")
    head("NIKE TODAY  ·  FISCAL 2026", cx - 1740, cy - 620, t_lay, align="left")
    add(Txt(F.UNIT_B + "  ·  THE SHEET OF CARD 1A", cx + 1740, cy - 620, 84, t_lay, rgb=MUTE, align="right", track=0.06))
    pc = 140.0
    sx0, sy0 = cx + 1740 - 8 * pc, cy - 480
    add(StudSheet(sx0, sy0, F.REV26_STUDS, 8, pc, t_lay,
                  fills=[(t_lay, 0, 47, "black", 0.0), (t_7 - 0.05, 0, F.JORDAN_STUDS, "blue", 0.4)]))
    add(Loop(sx0 - 10, sy0 - 10, sx0 + F.JORDAN_STUDS * pc + 10, sy0 + pc + 10, t_7 + 0.3, radii=(18, 18, 18, 18), width=12,
             rgb=BLUE, dur=0.35))
    x0 = cx - 1740
    add(Land(x0, cy - 330, 240, F.REV[2026], t_46 - 0.02, fmt=lambda v: F.REV26_S, align="left", rgb=INK, spin_from=t_lay))
    add(LitTxt("REVENUE  ·  " + F.FY_END_S, x0, cy - 215, 92, t_lay, t_rev, rgb=INK, align="left", track=0.05))
    add(Txt(F.REV_PAST_S, x0, cy - 125, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    add(LitTxt("PROFIT", x0, cy + 10, 110, t_lay, t_prof, rgb=INK, align="left", track=0.04))
    xs_ = cx - 1420
    add(Txt("FY2024", x0, cy + 135, 92, t_lay, rgb=INK, align="left", track=0.04))
    add(StudSheet(xs_, cy + 50, F.NET24_STUDS, 6, pc, t_lay, fills=[(t_lay, 0, F.NET24_STUDS, "blue", 0.0)], sfx=False))
    add(Txt(F.NET_S[2024], xs_ + 6 * pc + 50, cy + 150, 120, t_lay, rgb=BLUE_DEEP, align="left", track=0.03))
    add(Txt("FY2026", x0, cy + 315, 92, t_lay, rgb=INK, align="left", track=0.04))
    add(StudSheet(xs_, cy + 230, F.NET24_STUDS, 6, pc, t_lay,
                  fills=[(t_lay, 0, F.NET24_STUDS, "ghost", 0.0), (t_31 - 0.05, 0, F.NET26_STUDS, "blue", 0.3)]))
    add(Land(xs_ + 6 * pc + 50, cy + 330, 120, F.NET[2026], t_31 - 0.02, fmt=lambda v: F.NET_S[2026], align="left",
             rgb=BLUE_DEEP, spin_from=t_lay))
    add(Land(x0, cy + 580, 200, F.profit_drop_24_26, t_45 - 0.02, fmt=lambda v: F.PROFIT_DROP_S, align="left", rgb=BLUE_DEEP,
             spin_from=t_lay))
    add(LitTxt("IN TWO YEARS  ·  PENCIL = FY2024'S PROFIT", x0 + tw(F.PROFIT_DROP_S, 200, 0.03) + 60, cy + 575, 84, t_lay,
               t_45 + 0.2, rgb=MUTE, align="left", track=0.05))
    # Jordan Brand: 5E's swing tag again, and 7.0 of the 46.4 studs
    xm = cx + 290                                        # the middle column: 5E's tag, then Jordan Brand's figures
    add(SwingTag(xm, cy - 520, 600, 500, t_bet - 0.05, lines=[("THE BET, 1984", 84, MUTE)], hand="JORDAN BRAND",
                 hand_t=t_brand - 0.02, hand_size=110, rot0=-3.0, amp=12.0, hand_font="cond"))
    xj = cx - 30
    add(Land(xj, cy + 230, 170, F.JORDAN_26, t_7 - 0.02, fmt=lambda v: F.JORDAN_S, align="left", rgb=BLUE_DEEP, spin_from=t_lay))
    add(Land(xj, cy + 380, 130, F.jordan_share, t_15 - 0.02, fmt=lambda v: "≈ " + F.JORDAN_SHARE_S, align="left", rgb=BLUE_DEEP,
             spin_from=t_lay))
    add(LitTxt("OF ALL SALES", xj, cy + 480, 84, t_lay, t_15 + 0.1, rgb=INK, align="left", track=0.06))
    note("SOURCE: " + F.SRC_K26_S + " (REVENUE, PROFIT, JORDAN BRAND)  ·  " + F.NO_INFL, x0, cy + 745, t_lay, align="left",
         max_w=2300)
    frame(L(75) + 0.45, cx - 10, cy, SW, SH, rot=-0.1, strength=0.28, light=(cx - 900, cy - 250), radius=2700)
    frame(t_46 + 0.2, cx - 15, cy + 5, SW, SH, zoom=Z * 1.01, rot=-0.05, strength=0.28, light=(cx - 300, cy - 300), radius=2800)
    frame(L(76) + 0.3, cx - 20, cy + 5, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(cx - 900, cy + 250), radius=2700)
    frame(t_45 + 0.2, cx - 25, cy + 8, SW, SH, zoom=Z * 1.024, rot=0.05, strength=0.28, light=(cx - 900, cy + 400), radius=2700)
    frame(L(77) + 0.3, cx - 28, cy + 10, SW, SH, zoom=Z * 1.03, rot=0.1, strength=0.28, light=(cx + 900, cy + 100), radius=2800)
    frame(E(77) - 0.1, cx - 32, cy + 10, SW, SH, zoom=Z * 1.036, rot=0.14, strength=0.28, light=(cx + 900, cy + 300),
          radius=2900)

    # ================================================================ D  who controls Nike: lines 78-79
    dx, dy = ctx.st(6, 3)
    t_lay = L(78) - 0.5
    t_chair, t_co, t_79, t_cls = W(78, "chairman"), W(78, "company"), W(78, "seventy-nine"), W(78, "Class")
    t_34 = W(79, "three-quarters")
    pw = 1100
    asp = 1024 / 768
    px_, py_ = dx - 1780 + 70 + pw / 2, dy - 90
    ph = photo("P08", px_, py_, pw, asp, t_lay, 0.6)
    tag("PHIL KNIGHT  ·  'OUR CHAIRMAN EMERITUS'", px_ - pw / 2 + 20, py_ - ph / 2 - 125, t_chair - 0.05, size=92)
    note("PHOTO: THE NIKE WORLD CAMPUS SIGN, OREGON", dx - 1740, py_ + ph / 2 + 150, t_lay, align="left", max_w=1400)
    x1 = dx + 120
    head("WHO CONTROLS NIKE", x1, dy - 620, t_lay, align="left")
    add(LeatherTag(x1 + 330, dy - 450, 660, 200, t_lay, t_cls - 0.05, lines=[("CLASS A", 120)], base=CHESTNUT, hi=CHESTNUT_HI,
                   ink=FOIL))
    add(LeatherTag(x1 + 1080, dy - 450, 660, 200, t_lay, t_lay + 0.3, lines=[("CLASS B", 120)], base=(196, 150, 104),
                   hi=(228, 196, 150), ink=INK))
    add(Txt("CHIPS AS ON CARD 5B", x1 + 1660, dy - 620, 84, t_lay, rgb=MUTE, align="right", track=0.06))
    sb = add(ShareBar(x1, dy - 200, 1640, 170, t_lay, F.SWOOSH_LLC_A, t_79 - 0.35, dur=0.6, label="CLASS A STOCK = 100%",
                      label_size=84))
    add(Land(x1, dy + 50, 190, F.SWOOSH_LLC_A, t_79 - 0.02, fmt=lambda v: F.SWOOSH_LLC_S, align="left", rgb=BLUE_DEEP,
             spin_from=t_lay))
    xs2 = x1 + tw(F.SWOOSH_LLC_S, 190, 0.03) + 60
    add(LitTxt("SWOOSH, LLC  ·  FORMED BY KNIGHT", xs2, dy - 30, 100, t_lay, t_co, rgb=INK, align="left", track=0.04))
    add(Txt("OF CLASS A  ·  " + F.SWOOSH_LLC_DATE, xs2, dy + 55, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    k_, n_ = F.BOARD_PIC
    add(Seats(x1, dy + 310, n_, k_, 160, t_lay, t_34 - 0.1, gap=50, stagger=0.14))
    xb = x1 + 4 * 160 + 3 * 50 + 80
    add(Land(xb, dy + 330, 190, 0.75, t_34 - 0.02, fmt=lambda v: F.BOARD_S, align="left", rgb=BLUE_DEEP, spin_from=t_lay))
    add(LitTxt("OF THE SEATS", xb + tw(F.BOARD_S, 190, 0.03) + 40, dy + 330, 92, t_lay, t_34 + 0.1, rgb=INK, align="left",
               track=0.05))
    add(LitTxt("ELECTED BY CLASS A", xb, dy + 440, 92, t_lay, t_34 + 0.25, rgb=INK, align="left", track=0.05))
    add(Txt("FOUR SEATS: A PICTURE, NOT THE BOARD'S SIZE", x1, dy + 560, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    note("SOURCE: " + F.SRC_K26_S + " (SWOOSH, LLC'S STAKE AT " + F.SWOOSH_LLC_DATE + "; THE BOARD; ITS WORDS)", dx - 1740,
         dy + 745, t_lay, align="left", max_w=3480)
    frame(L(78) + 0.45, dx - 10, dy, SW, SH, rot=-0.1, strength=0.28, light=(dx - 900, dy - 300), radius=2700)
    frame(t_co + 0.1, dx - 15, dy + 5, SW, SH, zoom=Z * 1.012, rot=-0.04, strength=0.28, light=(dx + 900, dy - 250), radius=2700)
    frame(t_79 + 0.2, dx - 20, dy + 5, SW, SH, zoom=Z * 1.022, rot=0.02, strength=0.28, light=(dx + 900, dy - 100), radius=2700)
    frame(L(79) + 0.2, dx - 25, dy + 8, SW, SH, zoom=Z * 1.028, rot=0.07, strength=0.28, light=(dx + 800, dy + 300), radius=2800)
    frame(E(79) - 0.1, dx - 30, dy + 10, SW, SH, zoom=Z * 1.034, rot=0.12, strength=0.28, light=(dx + 700, dy + 350),
          radius=2900)

    # ================================================================ E  three lessons; lesson one: lines 80-83
    ex, ey = ctx.st(6, 4)
    t_lay = L(80) - 0.5
    t_60, t_use = W(80, "sixty"), W(80, "use")
    t_one, t_gr, t_cash = W(81, "one"), W(81, "growth"), W(81, "cash")
    t_13, t_tied, t_uns, t_bills = W(82, "thirteen"), W(82, "tied"), W(82, "unsold"), W(82, "bills")
    t_side, t_hh, t_plan = W(83, "side"), W(83, "household"), W(83, "plan")
    t_c83, t_bef, t_g83 = W(83, "cash"), W(83, "before"), W(83, "growth")
    head("THREE LESSONS", ex - 1740, ey - 620, t_lay, align="left", size=120)
    add(LitTxt(F.SINCE_S, ex + 1740, ey - 620, 84, t_lay, t_60, rgb=INK, align="right", track=0.06))
    add(Txt(" · ".join(F.NOT_ADVICE.split(" · ")[:2]), ex + 1740, ey - 530, 84, t_lay, rgb=MUTE, align="right", track=0.05))
    lw, lh = 1080, 180
    lesson_tag(ex - 1180, ey - 360, lw, lh, t_lay, t_one - 0.05, "1 · CASH FIRST")
    lesson_tag(ex, ey - 360, lw, lh, t_lay, NEVER, "2 · A NAME IS EARNED")
    lesson_tag(ex + 1180, ey - 360, lw, lh, t_lay, NEVER, "3 · NEVER ONE SOURCE")
    # left: what is tied up today (GUM = tied up), ONE STUD = $1 BILLION
    xl = ex - 1740
    pg = 120.0
    add(LitTxt("TIED UP  ·  " + F.TIED_DATE, xl, ey - 140, 110, t_lay, t_tied, rgb=GUM_INK, align="left", track=0.04))
    add(LitTxt("INVENTORY", xl, ey - 30, 92, t_lay, t_uns, rgb=INK, align="left", track=0.05))
    add(StudSheet(xl, ey + 0, F.INV_STUDS, 8, pg, t_lay, fills=[(t_lay, 0, 8, "ghost", 0.0), (t_13 - 0.05, 0, F.INV_STUDS, "gum", 0.4)]))
    add(LitTxt(F.INV_S, xl + 8 * pg + 50, ey + 95, 110, t_lay, t_uns + 0.1, rgb=GUM_INK, align="left", track=0.03))
    add(LitTxt("OWED BY STORES", xl, ey + 200, 92, t_lay, t_bills, rgb=INK, align="left", track=0.05))
    add(StudSheet(xl, ey + 230, F.AR_STUDS, 8, pg, t_lay, fills=[(t_lay, 0, 6, "ghost", 0.0), (t_13 + 0.15, 0, F.AR_STUDS, "gum", 0.35)]))
    add(LitTxt(F.AR_S, xl + 8 * pg + 50, ey + 325, 110, t_lay, t_bills + 0.1, rgb=GUM_INK, align="left", track=0.03))
    add(Land(xl, ey + 560, 190, F.tied_up, t_13 - 0.02, fmt=lambda v: "= " + F.TIED_S, align="left", rgb=BLUE_DEEP,
             spin_from=t_lay))
    add(Txt(F.UNIT_B + "  ·  GUM = TIED UP", xl + tw("= " + F.TIED_S, 190, 0.03) + 60, ey + 555, 84, t_lay, rgb=MUTE,
            align="left", track=0.05))
    # right: card 4C again (the example), then the order: cash, then growth
    xr = ex + 150
    add(LitTxt("CARD 4C, AGAIN", xr, ey - 140, 100, t_lay, t_gr, rgb=INK, align="left", track=0.05))
    p4 = 84.0
    s4 = add(StudSheet(xr, ey - 90, 20, 5, p4, t_lay, sfx=False,
                       fills=[(t_lay, 0, 15, "blue", 0.0), (t_lay, 15, 20, "ghost", 0.0)] +
                             [(t_cash - 0.05 + 0.09 * k, 15 + k, 16 + k, "hole", 0.02) for k in range(5)]))
    add(Punch([s4.cell(15 + k) for k in range(5)], [t_cash - 0.05 + 0.09 * k for k in range(5)], p4))
    xq = xr + 5 * p4 + 90
    add(LitTxt("STILL PROFITABLE", xq, ey - 30, 100, t_lay, t_gr + 0.1, rgb=INK, align="left", track=0.04))
    add(LitTxt(F.SHORT_S + " SHORT", xq, ey + 110, 150, t_lay, t_cash + 0.2, rgb=BLUE_DEEP, align="left", track=0.03))
    add(Txt("THE EXAMPLE  ·  " + F.UNIT_K, xq, ey + 210, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    add(LitTxt("CASH, THEN GROWTH", xr, ey + 400, 120, t_lay, t_bef, rgb=BLUE_DEEP, align="left", track=0.04))
    p5 = 80.0
    add(StudSheet(xr, ey + 460, 10, 10, p5, t_lay,
                  fills=[(t_lay, 0, 10, "ghost", 0.0), (t_c83 - 0.05, 0, 4, "blue", 0.25), (t_g83 - 0.05, 4, 10, "black", 0.35)]))
    add(Chip(ex + 1430, ey + 350, 600, 130, t_lay, t_side - 0.05, "SIDE BUSINESS", size=84))
    add(Chip(ex + 1430, ey + 510, 600, 130, t_lay, t_hh - 0.05, "HOUSEHOLD", size=84))
    note("SOURCES: " + F.SRC_K26_S + " (INVENTORIES, RECEIVABLES AT " + F.TIED_DATE + ")  ·  CARD 4C: " + F.EXAMPLE_NOTE,
         ex - 1740, ey + 745, t_lay, align="left", max_w=3480)
    frame(L(80) + 0.45, ex - 10, ey, SW, SH, rot=-0.1, strength=0.28, light=(ex, ey - 450), radius=3000)
    frame(t_use + 0.1, ex - 15, ey + 5, SW, SH, zoom=Z * 1.01, rot=-0.05, strength=0.28, light=(ex - 1000, ey - 350), radius=2800)
    frame(L(81) + 0.3, ex - 18, ey + 5, SW, SH, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(ex + 700, ey - 100), radius=2700)
    frame(L(82) + 0.3, ex - 22, ey + 8, SW, SH, zoom=Z * 1.022, rot=0.04, strength=0.28, light=(ex - 900, ey + 150), radius=2700)
    frame(W(82, "bills") + 0.2, ex - 25, ey + 8, SW, SH, zoom=Z * 1.027, rot=0.07, strength=0.28, light=(ex - 900, ey + 350),
          radius=2700)
    frame(L(83) + 0.3, ex - 28, ey + 10, SW, SH, zoom=Z * 1.031, rot=0.1, strength=0.28, light=(ex + 900, ey + 400), radius=2700)
    frame(E(83) - 0.1, ex - 32, ey + 10, SW, SH, zoom=Z * 1.035, rot=0.13, strength=0.28, light=(ex + 600, ey + 450),
          radius=2800)

    # ================================================================ F  lessons two and three (half-card close-ups), then the
    #                                                                  whole card: hindsight and the team: lines 84-91
    fx, fy = ctx.st(6, 5)
    t_lay = L(84) - 0.5
    t_two, t_sw, t_35 = W(84, "two"), W(84, "Swoosh"), W(84, "thirty-five")
    t_55, t_prod = W(85, "fifty-five"), W(85, "products")
    t_repu, t_cheap, t_bld, t_prom = W(86, "reputation"), W(86, "cheap"), W(86, "builds"), W(86, "promise")
    t_3x, t_blue, t_turn = W(87, "three"), W(87, "Blue"), W(87, "turned")
    t_inc, t_emp, t_2nd, t_small = W(88, "income"), W(88, "employer"), W(88, "second"), W(88, "small")
    t_hind, t_comp, t_fail = W(89, "hindsight"), W(89, "companies"), W(89, "failed")
    t_luck, t_lend, t_ppl, t_bow, t_dav, t_jap, t_fin = (W(90, "luck"), W(90, "lenders"), W(90, "people"), W(90, "Bowerman"),
                                                         W(90, "Davidson"), W(90, "Japanese"), W(90, "financiers"))
    t_gen, t_team = W(91, "genius"), W(91, "team")
    disc1, disc2 = F.NOT_ADVICE.split(" · ")[:2]
    y_t, y_b = fy - 765, fy + 200                        # each half: a block from y_t to y_b (a close-up at about zoom 1.5)
    # ---- the RIGHT half (visited first): lesson two
    r0, r1 = fx + 260, fx + 1780
    lesson_tag(r0 + 380, fy - 680, 760, 170, t_lay, t_two - 0.05, "2 · A NAME IS EARNED", size=90)
    add(Txt(disc1, r1, fy - 655, 84, t_lay, rgb=MUTE, align="right", track=0.05))
    add(Txt(disc2, r1, fy - 572, 84, t_lay, rgb=MUTE, align="right", track=0.05))
    add(Invoice(r0 + 270, fy - 370, 500, 360, t_lay, t_lay - 1.0, amount=F.SWOOSH_S, rot=-4.0, ring_t=t_35 - 0.05,
                note=F.RECREATION, sfx=False))
    add(GoldRing(r0 + 560, fy - 215, 95, t_lay, sfx=False))
    add(Txt("INVOICE: " + F.RECREATION, r0, fy - 40, 84, t_lay, rgb=MUTE, align="left", track=0.05, max_w=680))
    xt0 = r0 + 720
    add(Land(xt0, fy - 450, 160, F.SWOOSH_FEE, t_35 - 0.02, fmt=lambda v: F.SWOOSH_S, align="left", rgb=BLUE_DEEP,
             spin_from=t_lay))
    add(LitTxt("THE LOGO'S FEE", xt0 + tw(F.SWOOSH_S, 160, 0.03) + 40, fy - 455, 84, t_lay, t_sw, rgb=INK, align="left",
               track=0.05))
    yl_ = fy - 290
    add(Txt(str(F.SWOOSH_YEAR), xt0, yl_ - 40, 84, t_lay, rgb=INK, align="left", track=0.05))
    add(Txt("2026", r1, yl_ - 40, 84, t_lay, rgb=INK, align="right", track=0.05))
    add(Rule((xt0, yl_), (r1, yl_), t_lay, dur=0.01, width=8, rgb=(196, 180, 146), dash=(26, 20)))
    add(Rule((xt0, yl_), (r1, yl_), t_55 - 0.1, dur=0.6, width=14, rgb=BLUE))
    add(Land((xt0 + r1) / 2, yl_ + 140, 150, F.years_since_swoosh, t_55 - 0.02, fmt=lambda v: F.YEARS_S, align="center",
             rgb=BLUE_DEEP, spin_from=t_lay))
    add(LitTxt("PRODUCTS · ATHLETES", (xt0 + r1) / 2, fy - 45, 92, t_lay, t_prod, rgb=INK, align="center", track=0.05))
    add(LitTxt("YOUR REPUTATION", r0, fy + 85, 100, t_lay, t_repu, rgb=INK, align="left", track=0.04))
    add(LitTxt("CHEAP AT FIRST", r0, fy + 180, 84, t_lay, t_cheap, rgb=MUTE, align="left", track=0.05))
    n_st = 11
    st_times = [t_bld - 0.05 + (t_prom + 0.25 - t_bld) * k / (n_st - 2) for k in range(n_st - 1)]
    add(StitchRow(xt0 + 20, fy + 50, r1 - xt0 - 20, 100, n_st, t_lay, st_times))
    add(LitTxt("A STITCH PER PROMISE KEPT", xt0 + 20, fy + 190, 84, t_lay, t_prom + 0.2, rgb=MUTE, align="left",
               track=0.04, max_w=r1 - xt0 - 20))
    # ---- the LEFT half: lesson three
    l0, l1 = fx - 1780, fx - 340
    lesson_tag(l0 + 330, fy - 680, 660, 170, t_lay, t_3x - 0.05, "3 · NEVER ONE SOURCE", size=90)
    add(Txt(disc1, l1, fy - 655, 84, t_lay, rgb=MUTE, align="right", track=0.05))
    add(Txt(disc2, l1, fy - 572, 84, t_lay, rgb=MUTE, align="right", track=0.05))
    pt = 84.0
    add(LitTxt("1971  ·  BLUE RIBBON", l0, fy - 470, 100, t_lay, t_blue, rgb=INK, align="left", track=0.04))
    s1 = add(StudSheet(l0, fy - 420, 6, 6, pt, t_lay, fills=[(t_lay, 0, 6, "black", 0.0)], sfx=False))
    c1 = (l1 - 330, fy - 378)
    add(Threads([s1.cell(i) for i in range(6)], (c1[0] - 330, c1[1]), t_lay, spread=0.01, width=7, sag=60, cut_t=t_turn,
                cut_u=0.5, sfx=False))
    add(Chip(c1[0], c1[1], 660, 130, t_lay, t_lay + 0.05, "ONITSUKA · ONE SUPPLIER", size=84, off_t=t_turn + 0.2, sfx=False))
    xk = (l0 + 6 * pt + c1[0] - 330) / 2
    add(RoundKnife((xk, fy - 490), (xk, fy - 270), t_turn - 0.02, dur=0.3, s=150))
    add(LitTxt("YOUR INCOME", l0, fy - 150, 100, t_lay, t_inc, rgb=INK, align="left", track=0.04))
    s2 = add(StudSheet(l0, fy - 100, 6, 6, pt, t_lay, fills=[(t_lay, 0, 6, "ghost", 0.0), (t_inc - 0.05, 0, 6, "blue", 0.3)]))
    c2 = (l1 - 330, fy - 58)
    add(Threads([s2.cell(i) for i in range(6)], (c2[0] - 330, c2[1]), t_inc + 0.05, spread=0.3, width=7, sag=60, sfx=False))
    add(Chip(c2[0], c2[1], 660, 130, t_lay, t_emp - 0.05, "EMPLOYER / CLIENT", size=84))
    c3 = (l1 - 330, fy + 110)
    add(Threads([s2.cell(5)], (c3[0] - 330, c3[1]), t_2nd - 0.05, spread=0.01, width=5, sag=40, taut_t=t_2nd + 0.4))
    add(Chip(c3[0], c3[1], 660, 130, t_lay, t_2nd + 0.15, "SOURCE NO. 2", size=84))
    add(LitTxt("SMALL IS FINE", l0, fy + 150, 92, t_lay, t_small, rgb=BLUE_DEEP, align="left", track=0.05))
    # ---- the band below (laid out as the pull-back starts): hindsight and the team; the halves' lessons sink back a
    # little (their tags and the disclaimers stay bright)
    t_band = E(88) + 0.05
    add(Veil(ctx.board, fx - 1880, fy - 560, fx + 1880, fy + 250, t_hind - 0.6, strength=0.62, dur=0.6, feather=60))
    add(InkStamp(fx - 1230, fy + 370, "HINDSIGHT", 210, t_hind - 0.02, rot=-5.0, rgb=INK, alpha=0.88, seed=7))
    add(LitTxt("SIMILAR BETS SANK OTHERS", fx - 1740, fy + 625, 110, t_band, t_comp, rgb=INK, align="left", track=0.04))
    add(LitTxt("A SURVIVOR'S STORY, NOT A RECIPE", fx - 1740, fy + 710, 84, t_band, t_fail, rgb=MUTE, align="left", track=0.05))
    xc = fx - 420
    hc = 110
    chips = [  # text, left x, row y, width, lit t
        ("LUCK", xc, fy + 330, 330, t_luck), ("PATIENT LENDERS", xc + 380, fy + 330, 700, t_lend),
        ("KNIGHT", xc, fy + 470, 430, t_ppl), ("BOWERMAN", xc + 475, fy + 470, 530, t_bow),
        ("DAVIDSON", xc + 1050, fy + 470, 530, t_dav),
        ("NISSHO IWAI", xc, fy + 610, 620, t_jap), ("THOUSANDS MORE", xc + 665, fy + 610, 800, t_fin + 0.25)]
    for (s_, x_, y_, w_, t_) in chips:
        add(Chip(x_ + w_ / 2, y_, w_, hc, t_band, t_ - 0.05, s_, size=80))
    add(Loop(xc - 40, fy + 330 - hc / 2 - 30, xc + 1580 + 40, fy + 610 + hc / 2 + 20, t_team - 0.1, radii=(60, 60, 60, 60),
             width=12, rgb=BLUE, dur=0.45, dash=(36, 22)))
    add(LitTxt("NO LONE GENIUS", fx + 1740, fy + 340, 84, t_band, t_gen, rgb=MUTE, align="right", track=0.06))
    add(Txt("A TEAM", fx + 1740, fy + 630, 180, t_team - 0.03, rgb=BLUE_DEEP, align="right", track=0.04))
    note(F.EMP_S + "  ·  " + F.SRC_K26_S, fx + 1740, fy + 765, t_band, align="right", max_w=2900)
    vx_, vy_ = ctx.along(6, 5)
    add(Arrow((fx - 1500, fy + 765), (fx - 1500 + vx_ * 560, fy + 765), t_team + 0.05, dur=0.4, width=20, head=85, rgb=BLUE,
              sfx=True))
    # the camera: a close-up on each half (the other half stays out of frame), then the whole card
    bh_ = y_b - y_t
    c2x, c3x, cyc = (r0 + r1) / 2, (l0 + l1) / 2, (y_t + y_b) / 2
    z2 = ctx.fit(max(r1 - r0, l1 - l0), bh_)
    frame(L(84) + 0.45, c2x, cyc, r1 - r0, bh_, zoom=z2, strength=0.28, light=(fx + 700, fy - 450), radius=1900)
    frame(t_35 + 0.2, c2x - 5, cyc + 5, r1 - r0, bh_, zoom=z2 * 1.004, strength=0.28, light=(fx + 600, fy - 350), radius=1900)
    frame(L(85) + 0.3, c2x - 8, cyc + 5, r1 - r0, bh_, zoom=z2 * 1.007, strength=0.28, light=(fx + 1300, fy - 250), radius=1900)
    frame(L(86) + 0.3, c2x - 10, cyc + 8, r1 - r0, bh_, zoom=z2 * 1.01, strength=0.28, light=(fx + 900, fy + 100), radius=1900)
    frame(E(86) - 0.1, c2x - 12, cyc + 10, r1 - r0, bh_, zoom=z2 * 1.012, strength=0.28, light=(fx + 1200, fy + 120), radius=1900)
    frame(L(87) + 0.35, c3x, cyc, l1 - l0, bh_, zoom=z2, strength=0.28, light=(fx - 1200, fy - 450), radius=1900)
    frame(t_turn + 0.2, c3x - 5, cyc + 5, l1 - l0, bh_, zoom=z2 * 1.004, strength=0.28, light=(fx - 900, fy - 380), radius=1900)
    frame(L(88) + 0.3, c3x - 8, cyc + 5, l1 - l0, bh_, zoom=z2 * 1.007, strength=0.28, light=(fx - 1000, fy - 100), radius=1900)
    frame(E(88) - 0.05, c3x - 12, cyc + 8, l1 - l0, bh_, zoom=z2 * 1.012, strength=0.28, light=(fx - 900, fy + 50), radius=1900)
    # the other half never enters a close-up (asserted with the deepest zoom's visible width, 2 % to spare)
    half_w = kit.FW / z2 / 2 * 1.02
    assert c2x - half_w > l1 and c3x + half_w < r0, (c2x - half_w, l1, c3x + half_w, r0)
    # the band is not in frame before it is laid out: the close-ups end at E(88) - 0.05, the band appears at E(88) + 0.05
    frame(L(89) + 0.25, fx + 10, fy, SW, SH, rot=0.0, strength=0.28, light=(fx - 1000, fy + 400), radius=2700)
    frame(t_fail + 0.2, fx + 5, fy + 5, SW, SH, zoom=Z * 1.008, rot=0.04, strength=0.28, light=(fx - 900, fy + 480), radius=2700)
    frame(L(90) + 0.3, fx, fy + 5, SW, SH, zoom=Z * 1.014, rot=0.07, strength=0.28, light=(fx + 500, fy + 450), radius=2700)
    frame(t_fin + 0.3, fx - 5, fy + 8, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.28, light=(fx + 700, fy + 480), radius=2800)
    frame(L(91) + 0.1, fx - 8, fy + 10, SW, SH, zoom=Z * 1.024, rot=0.12, strength=0.28, light=(fx + 1000, fy + 480), radius=2800)
    # last key: A TEAM lands on the line's LAST word ("team"): the card holds 0.6 s after it, then the finale's turn
    frame(E(91) + 0.2, fx - 40, fy + 15, SW, SH, zoom=Z * 1.026, rot=0.0, strength=0.28, light=(fx + 600, fy + 480),
          radius=2900)
    ctx.ch6_last_key = E(91) + 0.2
