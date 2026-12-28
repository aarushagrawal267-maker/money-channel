"""Chapter 6  VI · WHAT TO COPY  (lines 76-91: what an ordinary investor cannot copy, the edge that shrank, his will, the
bet's result, the fees and the charity, the habits, past results and the disclaimer).
Storey 6, the top floor (y = -13,500), travelled RIGHT -> LEFT: looms 6A..6F at x = 27,000, 21,600 ... 0 (6A sits 5,400 px
left of J6; U6, the last sign, sits 5,400 px left of 6F: the finale starts there).

Looms (ctx.st(6, k), k = 0..5 in visiting order):
    A k=0  lines 76-77  BERKSHIRE'S ADVANTAGES (laid out on arrival while the question is asked): three woven name tapes
                        like 1C's, INSURANCE FLOAT · $44 BILLION DEALS · A HEAD START FROM 1965, each with its chapter
                        under it (THE ENGINE · CHAPTER II; BNSF, 2009 · CHAPTER IV; CONTROL IN MAY 1965, AGED 34 ·
                        CHAPTER I); each tape lights on its "Not" and is struck through in ink as the thing is named;
                        NOT FOR COPYING lights on the first "Not" (labels that are not line 77's words)
    B k=1  lines 78-81  % A YEAR · COMPUTED FROM BERKSHIRE'S TABLE, three rows of a SHUTTLE RACE on ONE scale (0-30%,
                        ticks every 10%): 1965-1994 (FIRST 30 YEARS) Berkshire ≈ 28% on "twenty-eight", 1996-2025 (LAST
                        30 YEARS) ≈ 11% on "eleven", the S&P 500 ≈ 10% in both on "ten"; 2016-2025 (LAST 10 YEARS): THE
                        INDEX WON tagged on "won", the S&P 500's 14.8% on "fourteen point eight", Berkshire's 14.3% on
                        "fourteen point three"; a shuttle flies out with each thread and the figure lands on its word;
                        below, his Thanksgiving letter of 10 Nov 2025 (RECREATION: QUOTES["size"], the last typed line
                        "our size takes its toll." highlighted as it is read)
    C k=2  lines 82-83  HIS WILL · THE TRUSTEE'S INSTRUCTIONS · 2013 LETTER: the 2013 letter page (RECREATION:
                        INDEX_WORDS exactly, no fund brand) highlighted as read (the 90% line first, as spoken, then the
                        10% line); a woven band split 90 / 10: the cobalt 90% woven on "Ninety" (90% · AN S&P 500 INDEX
                        FUND, LOW-COST), the grey 10% on "Ten" (10% · GOVERNMENT BONDS, SHORT-TERM); FOR EDUCATION ONLY ·
                        NOT FINANCIAL ADVICE
    D k=3  lines 84-85  PAYS OFF 4C's OPEN LOOP B: THE BET · THE RESULT; 4C's two creels re-created exactly (items.Creel at
                        st ± (950, -25), 1150 x 720, 6 x 4 pegs, the names F.BET_SIDES_S above in Zilla Slab 130, the subs
                        under them, VS between), ONE BOBBIN = $100,000; each holds 10 bare bobbins on arrival (START:
                        $1,000,000 EACH); on "gained" the index fund's rack winds to 22.58 bobbins (cobalt) and +125.8%
                        lands on "one hundred", $1M BECAME $2.26 MILLION; on "averaged" the funds' rack winds to 13.63
                        (grey thread) and +36.3% lands on "thirty-six", AVERAGE OF THE FIVE · COMPUTED; 2008-2017 · the
                        2017 letter
    E k=4  lines 86-87  HIS VERDICT: the 2017 letter page (RECREATION: QUOTES["fees"] exactly), each typed line highlighted
                        as read; THE FUNDS' FEES ≈ 2.5% OF ASSETS, A YEAR on "Fees"; right, HIS CHARITY in plain type:
                        GIRLS INC. / OF OMAHA on their words, RECEIVED, $2,222,279 on "two point two" (cobalt), INSTEAD OF
                        THE $1,000,000 PRIZE, the 2017 letter
    F k=5  lines 88-91  THE HABITS: three tapes, LOW COSTS · CIRCLE OF COMPETENCE · PATIENCE (labels that are not line 88's
                        words), each lit on its word and ticked in cobalt (6A's tapes were struck; these are kept); the
                        1996 letter page (QUOTES["ten_years"]) highlighted on line 89, the 1986 letter page
                        (QUOTES["fearful_1986"], the letter's own wording) on line 90; along the foot F.PAST_RESULTS (laid
                        out, lit on "Past") and F.DISCLAIMER (on screen from arrival) while line 91 plays; the cobalt arrow
                        out LEFT at E(91) - 0.05. Last key E(91) - 0.15; the finale (chapters/finale.py) takes over.
Every number comes from ctx.F (facts.py: the STAGE 4 BLOCK and the blocks above). Facts land with Land (no roll); threads,
windings, the band and the shuttles are pictures. Nothing about his death here (the care rules); past tense for him.
Rule 4: no typed string repeats 3+ spoken words, except the quotes on their typed pages and F.PAST_RESULTS, which the brief
requires on screen while line 91 says it.
"""
import kit
from kit import Txt

from items import (COBALT, COBALT_DEEP, INK, MUTE, Arrow, Check, ClothTag, Creel, LetterPage, LitTxt, ShuttleRace,
                   SplitBand, Strike)

GREY = (92, 86, 84)                 # neutral thread / fills (money not at work, or the comparison)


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

    def spread(lines, t_a, t_b):
        """highlight times for typed lines, spread over t_a .. t_b by their character offsets"""
        n = sum(len(s_) + 1 for s_ in lines)
        out, k = [], 0
        for i, s_ in enumerate(lines):
            out.append((i, t_a + (t_b - t_a) * k / n))
            k += len(s_) + 1
        return out

    # ================================================================ A  what you cannot copy: lines 76-77
    ax, ay = ctx.st(6, 0)
    t_lay = L(76) - 0.6
    t_nots = [W(77, "Not", k) for k in range(3)]
    t_ends = [W(77, "float"), W(77, "deals"), W(77, "start")]
    head(F.CANT_HEAD[0], ax - 1760, ay - 650, t_lay, align="left")
    add(LitTxt(F.CANT_HEAD[1], ax + 1760, ay - 650, 104, t_lay, t_nots[0] - 0.05, align="right", track=0.06))
    tp_w, tp_h, tp_sz = 3400, 250, 160
    for k_, ((lab, sub), ty) in enumerate(zip(F.CANT_COPY, (ay - 400, ay + 10, ay + 420))):
        add(ClothTag(ax, ty, tp_w, tp_h, t_lay, t_nots[k_] - 0.05, lab, size=tp_sz))
        x_txt = ax - tp_w / 2 + 80
        add(Txt(sub, x_txt, ty + tp_h / 2 + 105, 84, t_lay, rgb=MUTE, align="left", track=0.05))
        sw_ = tw(lab, tp_sz, "cond", 0.05)
        t_st = max(t_nots[k_] + 0.25, t_ends[k_] - 0.05)
        add(Strike(x_txt - 30, x_txt + sw_ + 40, ty - 4, t_st, width=18, rgb=INK, dur=0.3))
    frame(L(76) + 0.45, ax - 6, ay + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.25, radius=3400, light=(ax - 300, ay - 100))
    frame(t_nots[0] + 0.2, ax - 3, ay + 2, SW, SH, zoom=0.894, rot=-0.02, strength=0.26, radius=3300, light=(ax - 500, ay - 390))
    frame(t_nots[1] + 0.2, ax, ay, SW, SH, zoom=0.898, rot=0.0, strength=0.26, radius=3300, light=(ax - 400, ay + 10))
    frame(t_nots[2] + 0.2, ax + 3, ay - 1, SW, SH, zoom=0.902, rot=0.02, strength=0.26, radius=3300, light=(ax - 300, ay + 420))
    frame(E(77) - 0.15, ax + 5, ay - 2, SW, SH, zoom=0.905, rot=0.03, strength=0.26, radius=3400, light=(ax, ay + 150))

    # ================================================================ B  the edge shrank: lines 78-81
    bx, by = ctx.st(6, 1)
    t_lay = L(78) - 0.6
    t_28, t_11, t_ten = W(78, "twenty-eight"), W(78, "eleven"), W(79, "ten")
    t_won, t_148, t_143 = W(80, "won"), W(80, "fourteen"), W(80, "fourteen", 1)
    t_last10, t_our = W(80, "last"), W(81, "our")
    head(F.EDGE_HEAD, bx - 1760, by - 650, t_lay, align="left", size=96)
    # the key (top right): BERKSHIRE cobalt, S&P 500 ink (as 5E)
    from items import Bar
    add(Txt("S&P 500", bx + 1760, by - 650, 84, t_lay, rgb=INK, align="right", track=0.05))
    add(Bar(bx + 1360, by - 680, 60, 50, t_lay, t_lay, rgb=(70, 66, 70), dur=0.01, track=False))
    add(Txt("BERKSHIRE", bx + 1320, by - 650, 84, t_lay, rgb=COBALT_DEEP, align="right", track=0.05))
    add(Bar(bx + 790, by - 680, 60, 50, t_lay, t_lay, rgb=COBALT, dur=0.01, track=False))
    x0, rl, vmax = bx - 1050, 2300, F.EDGE_MAX
    rows_y = (by - 430, by - 190, by + 50)
    times = ((t_28, t_ten), (t_11, t_ten + 0.15), (t_143, t_148))       # (Berkshire, S&P 500) for each row
    lit_lab = (t_28, t_11, t_last10)
    for k_, ((yrs, sub, vb, vs), (sb, ss), ry, (tb, ts), tl) in enumerate(zip(F.EDGE_ROWS, F.EDGE_S, rows_y, times, lit_lab)):
        race = add(ShuttleRace(x0, ry, rl, vmax, t_lay, [(vb * 100, tb - 0.35, COBALT, 0), (vs * 100, ts - 0.35, INK, 1)]))
        add(LitTxt(yrs, bx - 1760, ry - 8, 104, t_lay, tl - 0.05, align="left", track=0.02, font="slab"))
        add(LitTxt(sub, bx - 1760, ry + 78, 76, t_lay, tl, align="left", track=0.05, rgb=MUTE))
        for lane, (v_s, t_v, rgb) in enumerate(((sb, tb, COBALT_DEEP), (ss, ts, INK))):
            Land(race.head_x(lane) + 165, race.lane_y(lane) + 32, 96, 0.0, t_v - 0.05, fmt=lambda v, s_=v_s: s_,
                 align="left", rgb=rgb, font="slab", spin_from=t_lay, track=0.01)
        if k_ == 0:                                     # the scale, once: 0% and 30% over the first row's ticks
            for v_ in (0, vmax):
                add(Txt(f"{v_}%", x0 + rl * v_ / vmax, ry - 120, 72, t_lay, rgb=MUTE, track=0.04))
        if k_ == 2:
            tag(F.EDGE_WON_S, bx + 700, ry - 60, t_won - 0.05, size=84)
    note(F.SRC_2025, bx - 1760, by + 225, t_lay, align="left", size=72)
    # his Thanksgiving letter of 10 Nov 2025 (RECREATION): the last typed line is what the narrator reads
    q = F.Q_SIZE
    qlines = ["a decade or two from now, there will be many companies", "that have done better than Berkshire;",
              "our size takes its toll."]
    assert " ".join(qlines) == q
    add(LetterPage(bx, by + 540, 3400, 520, t_lay, qlines, size=76, footer="RECREATION  ·  " + F.SRC_PR1110,
                   hi=[(2, t_our - 0.1)], at=0, rows=3, rot=0.2, hsize=70))
    frame(L(78) + 0.45, bx - 6, by + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.25, radius=3400, light=(bx - 300, by - 430))
    frame(t_28 + 0.3, bx - 4, by + 3, SW, SH, zoom=0.893, rot=-0.03, strength=0.26, radius=3300, light=(bx + 200, by - 430))
    frame(t_11 + 0.3, bx - 3, by + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.26, radius=3300, light=(bx - 300, by - 190))
    frame(t_ten + 0.3, bx - 2, by + 2, SW, SH, zoom=0.897, rot=-0.01, strength=0.26, radius=3300, light=(bx - 500, by - 300))
    frame(t_won + 0.2, bx, by + 1, SW, SH, zoom=0.899, rot=0.0, strength=0.26, radius=3300, light=(bx + 100, by + 50))
    frame(t_143 + 0.3, bx + 1, by, SW, SH, zoom=0.90, rot=0.01, strength=0.26, radius=3300, light=(bx, by + 50))
    frame(L(81) + 0.2, bx + 3, by - 1, SW, SH, zoom=0.902, rot=0.02, strength=0.26, radius=3400, light=(bx - 200, by + 540))
    frame(E(81) - 0.15, bx + 5, by - 2, SW, SH, zoom=0.904, rot=0.03, strength=0.26, radius=3400, light=(bx - 100, by + 560))

    # ================================================================ C  his will: lines 82-83
    cx, cy = ctx.st(6, 2)
    t_lay = L(82) - 0.6
    t_will, t_90, t_idx = W(82, "will"), W(83, "Ninety"), W(83, "index")
    t_fund, t_10, t_bonds = W(83, "fund"), W(83, "Ten"), W(83, "bonds")
    # the 2013 letter page (RECREATION: the published words, no fund brand), highlighted in the order the voice reads
    pl = ["Put 10% of the cash in", "short-term government bonds", "and 90% in a very low-cost", "S&P 500 index fund."]
    assert " ".join(pl) == F.INDEX_WORDS
    hi = [(2, t_90 - 0.1), (3, W(83, "S and P") - 0.1), (0, t_10 - 0.1), (1, W(83, "short-term") - 0.05)]
    add(LetterPage(cx - 1000, cy - 20, 1500, 1250, t_lay, pl, size=80, header="BERKSHIRE HATHAWAY · 2013 LETTER",
                   footer="RECREATION  ·  28 FEB 2014", hi=hi, at=3, rows=9, rot=-0.5, hsize=70))
    rx = cx - 60
    head(F.WILL_HEAD[0], rx, cy - 650, t_lay, align="left")
    add(LitTxt(F.WILL_HEAD[1], rx, cy - 545, 92, t_lay, t_will - 0.05, align="left", track=0.05))
    band = add(SplitBand(rx, cy + 60, 1800, 230, t_lay, F.WILL_SPLIT, (t_90 - 0.05, t_10 - 0.05), (COBALT, GREY), gap=40))
    Land(rx, cy - 140, 300, 90, t_90 - 0.05, fmt=lambda v: F.WILL_S[0], align="left", rgb=COBALT_DEEP, font="slab",
         spin_from=t_lay, track=0.0)
    lx = rx + tw(F.WILL_S[0], 300, "slab", 0.0) + 60
    add(LitTxt(F.WILL_LABELS[0][0], lx, cy - 260, 96, t_lay, t_idx - 0.05, align="left", track=0.05))
    add(LitTxt(F.WILL_LABELS[0][1], lx, cy - 150, 96, t_lay, t_idx - 0.05, align="left", track=0.05))
    r10 = band.part_r(1)
    Land(r10, cy + 400, 200, 10, t_10 - 0.05, fmt=lambda v: F.WILL_S[1], align="right", rgb=INK, font="slab",
         spin_from=t_lay, track=0.0)
    l10 = r10 - tw(F.WILL_S[1], 200, "slab", 0.0) - 60
    add(LitTxt(F.WILL_LABELS[1][0], l10, cy + 300, 92, t_lay, t_bonds - 0.3, align="right", track=0.05))
    add(LitTxt(F.WILL_LABELS[1][1], l10, cy + 400, 92, t_lay, t_bonds - 0.3, align="right", track=0.05))
    note(F.NOT_ADVICE, cx + 1760, cy + 700, t_lay, align="right", size=74)
    frame(L(82) + 0.45, cx - 6, cy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.25, radius=3300, light=(cx - 900, cy - 300))
    frame(W(82, "wife's") + 0.1, cx - 3, cy + 2, SW, SH, zoom=0.894, rot=-0.02, strength=0.26,
          radius=3300, light=(cx + 500, cy - 450))
    frame(t_90 + 0.3, cx - 1, cy + 1, SW, SH, zoom=0.897, rot=0.0, strength=0.27, radius=3200, light=(cx + 300, cy - 50))
    frame(t_10 + 0.3, cx + 2, cy, SW, SH, zoom=0.90, rot=0.02, strength=0.27, radius=3200, light=(cx + 900, cy + 200))
    frame(E(83) - 0.15, cx + 5, cy - 2, SW, SH, zoom=0.903, rot=0.03, strength=0.26, radius=3300, light=(cx + 400, cy + 100))

    # ================================================================ D  the bet's result (open loop B pays off): lines 84-85
    dx, dy = ctx.st(6, 3)
    t_lay = L(84) - 0.6
    t_bet, t_10y, t_idx = W(84, "bet"), W(84, "ten years"), W(84, "index")
    t_gain, t_125 = W(84, "gained"), W(84, "one hundred")
    t_5f, t_avg, t_363 = W(85, "five funds"), W(85, "averaged"), W(85, "thirty-six")
    head("THE BET", dx - 1760, dy - 650, t_lay, align="left")
    add(LitTxt(F.BET_RESULT_HEAD, dx - 1760 + tw("THE BET", 104, "cond", 0.07) + 60, dy - 650, 104, t_lay, t_bet - 0.05,
               align="left", track=0.05))
    note(F.UNIT_BET, dx + 1760, dy - 650, t_lay, align="right", size=96, rgb=COBALT_DEEP)
    note(F.BET_START_S, dx - 1760, dy - 560, t_lay, align="left", size=74)
    add(LitTxt(F.BET_YEARS_S + "  ·  " + F.SRC_BET, dx + 1760, dy - 560, 72, t_lay, t_10y - 0.05, align="right",
               track=0.05, rgb=MUTE))
    cols, rows = F.BET_RACK
    rk_w, rk_h, rk_y = 1150, 720, dy - 25                        # 4C's racks, exactly
    n0 = F.BET_START_BOB
    fills = ((F.BET_BOB[0], t_gain - 0.1, 1.3, COBALT), (F.BET_BOB[1], t_avg - 0.05, 1.0, GREY))
    names = ((F.BET_SIDES_S[0], t_idx), (F.BET_SIDES_S[1], t_5f))
    results = ((F.BET_PLUS_S[0], t_125, COBALT_DEEP), (F.BET_PLUS_S[1], t_363, INK))
    for k_, (rxx, (n_end, t_w, d_w, rgb), ((nm, sub), t_nm), (r_s, t_r, r_rgb)) in enumerate(zip(
            (dx - 950, dx + 950), fills, names, results)):
        add(Creel(rxx, rk_y, rk_w, rk_h, cols, rows, t_lay, rgb=rgb,
                  lit=lambda t, a_=t_w, n_=n_end, d_=d_w: n_ * kit.clamp((t - a_) / d_),
                  placed=lambda t, n_=n0: n_))
        add(LitTxt(nm, rxx, dy - 440, 130, t_lay, t_nm - 0.05, track=0.02, font="slab"))
        add(LitTxt(sub, rxx, dy + 450, 84, t_lay, t_nm + 0.1, track=0.05))
        Land(rxx, dy + 640, 170, 0.0, t_r - 0.05, fmt=lambda v, s_=r_s: s_, rgb=r_rgb, font="slab", spin_from=t_lay,
             track=0.01)
    Land(dx - 950, dy + 750, 80, 0.0, t_125 + 0.35, fmt=lambda v: F.BET_FROM_S[0], rgb=INK, spin_from=t_lay, track=0.05)
    add(LitTxt(F.BET_FROM_S[1], dx + 950, dy + 750, 80, t_lay, t_363 + 0.35, track=0.05))
    add(Txt("VS", dx, dy + 40, 150, t_lay, rgb=MUTE, track=0.04, font="slab"))
    frame(L(84) + 0.45, dx - 6, dy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.25, radius=3400, light=(dx, dy - 200))
    frame(t_idx + 0.1, dx - 4, dy + 3, SW, SH, zoom=0.893, rot=-0.03, strength=0.26, radius=3300, light=(dx - 950, dy - 100))
    frame(t_125 + 0.3, dx - 2, dy + 2, SW, SH, zoom=0.896, rot=-0.01, strength=0.27, radius=3200, light=(dx - 950, dy + 200))
    frame(t_5f + 0.2, dx, dy + 1, SW, SH, zoom=0.899, rot=0.0, strength=0.27, radius=3200, light=(dx + 950, dy - 100))
    frame(t_363 + 0.3, dx + 2, dy, SW, SH, zoom=0.902, rot=0.02, strength=0.27, radius=3200, light=(dx + 950, dy + 200))
    frame(E(85) - 0.15, dx + 4, dy - 1, SW, SH, zoom=0.904, rot=0.03, strength=0.26, radius=3400, light=(dx, dy + 300))

    # ================================================================ E  his verdict; the fees; the charity: lines 86-87
    ex, ey = ctx.st(6, 4)
    t_lay = L(86) - 0.6
    t_perf, t_perf2, t_fees = W(86, "performance"), W(86, "performance", 1), W(86, "Fees")
    t_girls, t_omaha, t_rec, t_22 = W(87, "Girls"), W(87, "Omaha"), W(87, "received"), W(87, "two point two")
    head("HIS VERDICT", ex - 1760, ey - 650, t_lay, align="left")
    fl = ["Performance comes,", "performance goes.", "Fees never falter."]
    assert " ".join(fl) == F.Q_FEES
    add(LetterPage(ex - 930, ey - 80, 1640, 900, t_lay, fl, size=84, header="BERKSHIRE HATHAWAY · 2017 LETTER",
                   footer="RECREATION  ·  24 FEB 2018", hi=[(0, t_perf - 0.1), (1, t_perf2 - 0.1), (2, t_fees - 0.1)],
                   at=1, rows=6, rot=0.5, hsize=70))
    add(LitTxt(F.FEES_LINES[0], ex - 1760, ey + 520, 96, t_lay, t_fees - 0.05, align="left", track=0.06))
    Land(ex - 1760, ey + 715, 190, 2.5, t_fees - 0.05, fmt=lambda v: F.FEES_S, align="left", rgb=INK, font="slab",
         spin_from=t_lay, track=0.0)
    add(LitTxt(F.FEES_LINES[1] + "  ·  2017 LETTER", ex - 1760 + tw(F.FEES_S, 190, "slab", 0.0) + 50, ey + 700, 84, t_lay,
               t_fees + 0.1, align="left", track=0.05))
    gx = ex + 180
    head("HIS CHARITY", gx, ey - 650, t_lay, align="left")
    add(LitTxt(F.GIRLS_NAME[0], gx, ey - 400, 230, t_lay, t_girls - 0.05, align="left", track=0.02, font="slab"))
    add(LitTxt(F.GIRLS_NAME[1], gx, ey - 170, 230, t_lay, t_omaha - 0.05, align="left", track=0.02, font="slab"))
    add(LitTxt("RECEIVED", gx, ey + 20, 110, t_lay, t_rec - 0.05, align="left", track=0.06))
    Land(gx, ey + 330, 280, F.BET["payout"], t_22 - 0.05, fmt=lambda v: F.GIRLS_S, align="left", rgb=COBALT_DEEP,
         font="slab", spin_from=t_lay, track=0.01)
    add(Txt(F.GIRLS_NOTE, gx, ey + 460, 88, t_22 + 0.3, rgb=INK, align="left", track=0.05))
    note(F.SRC_BET, gx, ey + 560, t_lay, align="left", size=72)
    frame(L(86) + 0.45, ex - 6, ey + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.25, radius=3300, light=(ex - 900, ey - 200))
    frame(t_perf2 + 0.2, ex - 3, ey + 2, SW, SH, zoom=0.894, rot=-0.02, strength=0.26, radius=3200, light=(ex - 900, ey))
    frame(t_fees + 0.25, ex - 1, ey + 1, SW, SH, zoom=0.897, rot=0.0, strength=0.27, radius=3200, light=(ex - 1100, ey + 450))
    frame(t_girls + 0.2, ex + 1, ey, SW, SH, zoom=0.90, rot=0.01, strength=0.27, radius=3200, light=(ex + 900, ey - 300))
    frame(t_22 + 0.3, ex + 3, ey - 1, SW, SH, zoom=0.902, rot=0.02, strength=0.27, radius=3200, light=(ex + 900, ey + 250))
    frame(E(87) - 0.15, ex + 5, ey - 2, SW, SH, zoom=0.904, rot=0.03, strength=0.26, radius=3400, light=(ex + 700, ey + 300))

    # ================================================================ F  the habits; two letters; past results: lines 88-91
    fx, fy = ctx.st(6, 5)
    t_lay = L(88) - 0.6
    t_costs, t_und, t_pat = W(88, "costs"), W(88, "understand"), W(88, "patient")
    t_fear, t_fear2 = W(90, "fearful"), W(90, "fearful", 1)
    t_past, t_nothing = W(91, "Past"), W(91, "nothing")
    head("THE HABITS", fx - 1760, fy - 650, t_lay, align="left")
    note("BERKSHIRE HATHAWAY 1996 AND 1986 LETTERS", fx + 1760, fy - 650, t_lay, align="right", size=80)
    hw, hh = 1120, 180
    for k_, (lab, t_h) in enumerate(zip(F.HABITS, (t_costs - 0.05, t_und - 0.2, t_pat - 0.05))):
        hx = fx + (k_ - 1) * (hw + 60)
        add(ClothTag(hx, fy - 470, hw, hh, t_lay, t_h, lab, size=84))
        add(Check(hx + hw / 2 - 62, fy - 474, 80, t_h + 0.2, rgb=COBALT, width=15, dur=0.25))
    pw, ph_ = 1700, 780
    tl = ["If you aren't willing to own a stock", "for ten years, don't even think", "about owning it for ten minutes."]
    assert " ".join(tl) == F.Q_TEN
    add(LetterPage(fx - 890, fy + 70, pw, ph_, t_lay, tl, size=76, header="BERKSHIRE HATHAWAY · 1996 LETTER",
                   footer="RECREATION  ·  28 FEB 1997", hi=spread(tl, L(89) - 0.05, W(89, "about") - 0.05),
                   at=0, rows=4, rot=-0.4, hsize=70))
    fl2 = ["we simply attempt to be fearful", "when others are greedy and to be", "greedy only when others are",
           "fearful."]
    assert " ".join(fl2) == F.Q_FEAR
    add(LetterPage(fx + 890, fy + 70, pw, ph_, t_lay, fl2, size=76, header="BERKSHIRE HATHAWAY · 1986 LETTER",
                   footer="RECREATION  ·  27 FEB 1987", hi=spread(fl2, t_fear - 0.3, t_fear2 - 0.1),
                   at=0, rows=4, rot=0.4, hsize=70))
    add(LitTxt(F.PAST_RESULTS, fx, fy + 600, 84, t_lay, t_past - 0.05, track=0.04, max_w=3520))
    add(Txt(F.DISCLAIMER, fx, fy + 705, 78, t_lay, rgb=MUTE, track=0.05, max_w=3520))
    add(Arrow((fx - 1250, fy + 790), (fx - 1900, fy + 790), E(91) - 0.05, dur=0.45, width=20, head=80, rgb=COBALT))
    frame(L(88) + 0.45, fx - 6, fy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.25, radius=3400, light=(fx, fy - 470))
    frame(t_und + 0.2, fx - 4, fy + 3, SW, SH, zoom=0.892, rot=-0.03, strength=0.26, radius=3400, light=(fx, fy - 400))
    frame(L(89) + 0.3, fx - 3, fy + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.27, radius=3000, light=(fx - 890, fy + 70))
    frame(E(89) - 0.1, fx - 2, fy + 2, SW, SH, zoom=0.897, rot=-0.01, strength=0.27, radius=3000, light=(fx - 880, fy + 80))
    frame(L(90) + 0.3, fx, fy + 1, SW, SH, zoom=0.899, rot=0.0, strength=0.27, radius=3000, light=(fx + 890, fy + 70))
    frame(E(90) - 0.1, fx + 1, fy, SW, SH, zoom=0.90, rot=0.01, strength=0.27, radius=3000, light=(fx + 880, fy + 80))
    frame(L(91) + 0.3, fx + 3, fy - 1, SW, SH, zoom=0.902, rot=0.02, strength=0.25, radius=3600, light=(fx, fy + 500))
    frame(E(91) - 0.15, fx + 5, fy - 2, SW, SH, zoom=0.904, rot=0.03, strength=0.24, radius=3800, light=(fx, fy + 400))
