"""Chapter 6  VI · THE GUARD RAILS  (lines 86-104: 1C's question C returns; SEBI's interim order on Karvy Stock Broking (Nov
2019), only in SEBI's words: ≈ ₹2,300 crore of securities of 95,000+ clients moved into an undisclosed demat account,
misusing their powers of attorney, per NSE's interim report; nearly 83,000 had them back by early December (PTI); SEBI's
final order (28 Apr 2023): a seven-year ban, a ₹21 crore penalty; then the rules changed: four dated guard rails (margin
pledge, no client money overnight, UPI block, direct payout) and OPEN QUESTION C answered; NSE's IPF, up to ₹35 lakh per
claim if a broker defaults, never market losses: settlement safety is not investment safety; five lessons, past returns,
nothing here is a recommendation).  Row 6 (y = 21,000), travelled RIGHT -> LEFT: stations 6A..6F at x = 27,000 ... 0
(the dock is each tray's TOP-LEFT corner: kept free).

Stations (ctx.st(6, k), k = 0..5 in visiting order). Real objects on the trays; cards only for labels and sources:
    A k=0  lines 86-89  1C's card C again (2019 · SEBI ORDER: A BROKER MOVED / CLIENTS' SHARES. WHAT STOPS IT NOW?), lit on
                        "broker"; SEBI · INTERIM ORDER · 22 NOV 2019 over a printed RECREATION page of SEBI's order of 29 Nov
                        2019 (its own words only: the sentence quoting NSE's interim report), highlighted as the voice
                        reaches each part ("moved", "undisclosed", "two thousand", "ninety-five", "misusing"); the camera
                        pushes in on the page while line 87 is spoken (the tag 'THIS ACCOUNT': UNDISCLOSED DEMAT ACCOUNT
                        lights on "undisclosed") and pulls back as the figures land: ≈ ₹2,300 CRORE ("two thousand"),
                        95,000+ CLIENTS ("ninety-five"), MISUSE OF CLIENTS' POA ("powers") / PER NSE'S INTERIM REPORT /
                        CITED IN THE ORDER
    B k=1  lines 90-91  two desk-calendar leaves: 2 DEC 2019 (the day printed on "December"): NEARLY 83,000 ("eighty-three")
                        GOT THEIRS BACK, a bar of 83,000 on the 95,000+ clients' scale, PTI · 2 DEC 2019; 28 APR 2023 (on
                        "April"): SEBI · FINAL ORDER, 7-YEAR BAN ("seven years") FROM THE SECURITIES MARKET / BROKER AND
                        PROMOTER, ₹21 CRORE PENALTY ("twenty-one") FOR MISUSE OF CLIENTS' POA, BUSINESS STANDARD · 28 APR
                        2023. Plain, dated, attributed: no stamp, no verdict word
    C k=2  lines 92-96  SINCE 2019 · FOUR DATED RULES; 1C's ring C with OPEN QUESTION C / WHAT STOPS IT NOW? stamped ANSWERED
                        on "changed"; four steel guard rails laid across the tray, each painted orange on its word with
                        its date: 1 AUG 2020 MARGIN: A PLEDGE, NOT A TRANSFER ("margin"), 1 JUL 2023 NO CLIENT MONEY WITH
                        BROKERS OVERNIGHT ("client"), 1 JAN 2024 UPI BLOCK: MONEY STAYS IN YOUR BANK ("blocked"), 11 NOV
                        2024 PAYOUT DIRECT TO THE CLIENT'S DEMAT ("paid"); their sources under each rail
    D k=3  lines 97-99  NSE · IPF / FOR CLAIMS AGAINST A DEFAULTED BROKER (NSE · 13 AUG 2024); a cord safety net into which a
                        claim slip falls on "defaults"; ₹35 LAKH ("thirty-five") LIMIT PER CLAIM / PER INVESTOR / RAISED
                        FROM ₹25 LAKH; 3B's falling price card again (ILLUSTRATION · NO REAL COMPANY), its fall drawn on
                        "market": NOT MARKET LOSSES / NOT THE IPF · NOT THE CORE SGF; 3B's SETTLEMENT SAFETY ≠ INVESTMENT
                        SAFETY returns on "settles"
    E k=4  lines 100-102 FIVE LESSONS · 1–3 OF 5 (FOR EDUCATION ONLY · NOT FINANCIAL ADVICE): 1 READ IT with 5A's contract
                        note (its total row highlighted on "contract"), 2 COSTS ADD UP with 5E's year planner, looped on "add
                        up" (TAXES TOO · ≈ ₹1,800 A YEAR), 3 CHECK YOUR CAS / NOT ONLY THE APP with 4D's CAS page (its
                        holding row highlighted on "statement")
    F k=5  lines 103-104 FIVE LESSONS · 4–5 OF 5: 4 LIMIT OR MARKET? with 1E's two cards (LIMIT on "limit", MARKET on
                        "market"); 5 PAST RETURNS ≠ FUTURE RETURNS ("past") with a price card whose past is drawn solid and
                        whose futures fan out dashed to '?' ("future"), NOT A RECOMMENDATION on "recommendation"; F.DISCLAIMER
                        on two rows; the orange arrow out LEFT; the tray sinks back. Last key E(104) - 0.15
Every number comes from ctx.F (facts.py, the STAGE-4 BLOCK); facts land at once ("?" until spoken). CARE: Karvy only as SEBI
found and ordered, attributed and dated, in its words; no promoter name; no mockery; the reforms as dated rules; the IPF's
limits plainly; no broker or app named; the lessons general. Nothing is keyed after E(104) - 0.15; chapters/finale.py
owns the turn onto U6 and the lift-off.
"""
import kit
from kit import Txt

from items import (ACCENT, ACCENT_DEEP, DIMTXT, GHOST, INK, MUTE, Arrow, Bar, CalendarLeaf, CalendarSlips, DocPage,
                   GuardRail, InkStamp, LitTxt, Loop, PathsCard, Plate, PriceSketch, Ring, Rule, SafetyNet, Ticket, Veil,
                   wrap_words)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, note = ctx.add, ctx.frame, ctx.note
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731

    def hold(t_a, t_b, x, y, z0=0.885, z1=0.900, dx=-10.0, light=None, mid=None):
        """arrive on a station at t_a (framed), drift gently until t_b (mid = [(t, light)] extra light keys)"""
        frame(t_a, x, y, zoom=z0, strength=0.24, light=light)
        for (tm, lm) in (mid or []):
            u = (tm - t_a) / (t_b - t_a)
            frame(tm, x + dx * u, y + 4 * u, zoom=z0 + (z1 - z0) * u, strength=0.24, light=lm)
        frame(t_b, x + dx, y + 4, zoom=z1, strength=0.24, light=light if not mid else mid[-1][1])

    def land(x, y, size, text, t, spin_from, font="fig", rgb=INK, align="left", **k):
        return add(ctx.Land(x, y, size, 0, t, fmt=lambda v, s_=text: s_, spin_from=spin_from, font=font, rgb=rgb,
                            align=align, track=0.0, **k))

    def roundel(x, y, num, t_in, t_lit, r=56):
        """a lesson's number: a pale ring laid out, an orange ring and the numeral lit on its word"""
        add(Ring(x, y, r, t_in, width=8, rgb=GHOST, dur=0.01))
        add(Ring(x, y, r, t_lit, width=12, rgb=ACCENT, dur=0.25))
        add(LitTxt(num, x, y + r * 0.50, r * 1.45, t_in, t_lit, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, font="sten", track=0.0))

    # ================================================================ A  question C; SEBI's interim order: lines 86-89
    ax, ay = ctx.st(6, 0)
    ta = L(86) - 0.6
    t_broker = W(86, "broker")
    t_sebi, t_moved, t_undis = W(87, "Sebi"), W(87, "moved"), W(87, "undisclosed")
    t2300, t95 = W(88, "two thousand"), W(88, "ninety-five")
    t_misusing, t_powers = W(89, "misusing"), W(89, "powers")
    letter, l1, l2, l3 = F.LOOP_C_CARD
    add(Plate(ax + 530, ay - 625, 2500, 330, ta, t_broker, l1, subs=[l2, l3], size=100, sub_size=86, num=letter))
    # the order page: SEBI's own words only (the sentence that quotes NSE's interim report), highlighted as they are named
    PGX, PGY, PGW, PGH = ax + 875, ay + 200, 1750.0, 1100.0
    lines = wrap_words(res, F.K_QUOTE, 64, PGW * 0.80, "serif")
    keys = [("2300", t2300 - 0.1), ("95,000", t95 - 0.1), ("unauthorizedly", t_moved - 0.1), ("into this account", t_undis - 0.1),
            ("misusing", t_misusing - 0.1)]
    hi = []
    for i, s_ in enumerate(lines):
        for k_, th in keys:
            if k_ in s_:
                hi.append((i, th))
    hi.sort(key=lambda h: h[1])
    seen, hi_ = set(), []
    for i, th in hi:                                    # each line once, at its first naming
        if i not in seen:
            seen.add(i); hi_.append((i, th))
    add(DocPage(PGX, PGY, PGW, PGH, ta + 0.1, lines, size=64, header=F.K_PAGE_HEAD_S, footer=F.K_PAGE_FOOT_S, hi=hi_, at=1,
                rows=9, hsize=66, lead=1.55))
    add(Ticket(PGX + 60, PGY + 330, 1500, 150, ta + 0.2, t_undis, F.K_ACCOUNT_S, size=80, rot=-1.0, z=40))
    # the figures, left (each lands on its word)
    X0 = ax - 1750
    add(Txt(F.K_HEAD_S, X0, ay - 330, 80, ta, rgb=INK, align="left", track=0.05))
    land(X0, ay - 165, 170, F.K_AMOUNT_S, t2300, ta, rgb=ACCENT_DEEP)
    add(LitTxt(F.K_AMOUNT_SUB, X0, ay - 70, 80, ta, t2300, rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    land(X0, ay + 120, 150, F.K_CLIENTS_S, t95, ta, rgb=INK)
    add(LitTxt(F.K_POA_S, X0, ay + 330, 100, ta, t_powers, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left", track=0.04))
    add(LitTxt(F.K_POA_SUB[0], X0, ay + 430, 80, ta, t_powers, rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    add(LitTxt(F.K_POA_SUB[1], X0, ay + 520, 80, ta, t_powers, rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    ctx.hop(6, 0, L(86) + 0.35)
    frame(L(86) + 0.45, ax, ay, zoom=0.885, strength=0.24, light=(ax - 300, ay - 500))
    frame(t_sebi - 0.15, ax - 4, ay + 1, zoom=0.888, strength=0.24, light=(ax + 500, ay - 300))
    ctx.cam(t_sebi + 0.65, PGX, PGY, 1.45, radius=1400, strength=0.22, light=(PGX, PGY - 150))
    ctx.cam(t_undis + 0.55, PGX - 4, PGY + 2, 1.47, radius=1400, strength=0.22, light=(PGX, PGY + 150))
    frame(t2300 + 0.05, ax - 6, ay + 2, zoom=0.890, strength=0.24, light=(ax - 900, ay))
    frame(t_powers - 0.2, ax - 8, ay + 3, zoom=0.895, strength=0.24, light=(ax - 800, ay + 350))
    frame(E(89) - 0.05, ax - 10, ay + 4, zoom=0.90, strength=0.24, light=(ax - 600, ay + 200))

    # ================================================================ B  nearly 83,000 back (PTI); the final order: lines 90-91
    bx, by = ctx.st(6, 1)
    tb = L(90) - 0.6
    t_dec, t83, t_pti = W(90, "December"), W(90, "eighty-three"), W(90, "P T I")
    t_apr, t_final, t7, t21 = W(91, "April"), W(91, "final"), W(91, "seven years"), W(91, "twenty-one")
    add(Txt(F.K6B_HEAD_S, bx - 880, by - 690, 104, tb, rgb=INK, align="left", track=0.05))
    add(Rule((bx + 40, by - 470), (bx + 40, by + 640), tb, dur=0.01, width=5, rgb=GHOST, dash=(26, 18)))
    # left: 2 DEC 2019, nearly 83,000 had theirs back
    add(CalendarLeaf(bx - 1420, by + 70, 560, 760, tb, t_dec, F.K_BACK_DAY, F.K_BACK_MON))
    XL = bx - 1040
    add(Txt("NEARLY", XL, by - 300, 96, tb, rgb=MUTE, align="left", track=0.08))
    land(XL, by - 90, 230, F.K_BACK_FIG_S.split(" ", 1)[1], t83, tb, rgb=ACCENT_DEEP)
    add(LitTxt(F.K_BACK_SUB_S, XL, by + 30, 110, tb, t83, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
    add(Bar(XL, by + 150, 920, 70, tb, t83, rgb=ACCENT, dur=0.5, frac=F.K_BAR[0] / F.K_BAR[1]))
    add(Txt(F.K_OF_S, XL, by + 285, 84, tb, rgb=INK, align="left", track=0.05))
    note(F.SRC_PTI, XL, by + 375, tb, size=80, align="left")
    # right: 28 APR 2023, SEBI's final order
    add(CalendarLeaf(bx + 360, by + 70, 520, 760, tb + 0.05, t_apr, F.K_FIN_DAY, F.K_FIN_MON))
    XR = bx + 700
    add(LitTxt(F.K_FINAL_HEAD_S, XR, by - 300, 96, tb, t_final, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.06))
    land(XR, by - 130, 150, F.K_BAN_S, t7, tb, rgb=ACCENT_DEEP)
    add(LitTxt(F.K_BAN_SUB.split(" · ")[0], XR, by - 40, 80, tb, t7, rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    add(LitTxt(F.K_BAN_SUB.split(" · ")[1], XR, by + 45, 80, tb, t7, rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    pen_fig, pen_word = F.K_PEN_S.rsplit(" ", 1)
    land(XR, by + 230, 130, pen_fig, t21, tb, rgb=ACCENT_DEEP)
    add(LitTxt(pen_word, XR + tw(pen_fig, 130, "fig", 0.0) + 45, by + 230, 96, tb, t21, rgb=INK, dim_rgb=DIMTXT, align="left",
               track=0.05))
    add(LitTxt(F.K_PEN_SUB, XR, by + 320, 80, tb, t21, rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    note(F.K_FIN_SRC_S, XR, by + 410, tb, size=80, align="left")
    ctx.hop(6, 1, L(90) + 0.35)
    hold(L(90) + 0.45, E(91) - 0.05, bx, by, light=(bx - 900, by - 100),
         mid=[(t83 - 0.3, (bx - 700, by)), (t_apr - 0.3, (bx + 800, by - 100)), (t21 - 0.3, (bx + 900, by + 200))])

    # ================================================================ C  ring C answered; four dated guard rails: lines 92-96
    cx, cy = ctx.st(6, 2)
    tc = L(92) - 0.6
    t_changed = W(92, "changed")
    lits = [W(93, "margin"), W(94, "client"), W(95, "blocked"), W(96, "paid")]
    add(Txt(F.C_HEAD_S, cx - 880, cy - 690, 104, tc, rgb=INK, align="left", track=0.05))
    RCX, RCY = cx + 650, cy - 640                                     # 1C's ring C, as rings A (4C) and B (5B)
    add(Ring(RCX, RCY, 62, tc, width=10, rgb=ACCENT, dur=0.01))
    add(LitTxt("C", RCX, RCY + 32, 92, tc, tc, rgb=ACCENT_DEEP, dim_rgb=ACCENT_DEEP, font="sten", track=0.0))
    add(Txt(F.OPEN_C_HEAD_S, RCX + 110, RCY - 22, 80, tc, rgb=MUTE, align="left", track=0.06))
    add(Txt(F.LOOP_C_Q_S, RCX + 110, RCY + 75, 96, tc, rgb=INK, align="left", track=0.04))
    add(InkStamp(F.ANSWERED_S, RCX + 560, RCY + 185, 80, t_changed, rot=-4))
    PITCH = 270.0
    for k, ((date, label, sub), tl) in enumerate(zip(F.RAILS, lits)):
        yr = cy - 270 + k * PITCH
        add(LitTxt(date, cx - 1750, yr - 45, 100, tc, tl, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, font="fig", align="left", track=0.0))
        add(LitTxt(label, cx - 1080, yr - 45, 100, tc, tl, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
        add(GuardRail(cx - 1750, cx + 1750, yr + 25, tc + 0.04 * k, tl, posts=4))
        add(LitTxt(sub, cx + 1750, yr + 125, 80, tc, tl, rgb=MUTE, dim_rgb=DIMTXT, align="right", track=0.05))
    note(F.C_SRC_S, cx, cy + 750, tc, size=80)
    ctx.hop(6, 2, L(92) + 0.35)
    hold(L(92) + 0.45, E(96) - 0.05, cx, cy, light=(cx + 900, cy - 500),
         mid=[(lits[0] - 0.4, (cx - 300, cy - 270)), (lits[1] - 0.4, (cx - 300, cy)), (lits[2] - 0.4, (cx - 300, cy + 270)),
              (lits[3] - 0.4, (cx - 300, cy + 540))])

    # ================================================================ D  the IPF, and what no fund covers: lines 97-99
    dx, dy = ctx.st(6, 3)
    td = L(97) - 0.6
    t_def, t35, t_claim = W(97, "defaults"), W(97, "thirty-five"), W(97, "claim")
    t_market, t_settles = W(98, "market"), W(99, "settles")
    add(Txt(F.IPF_HEAD_S, dx - 880, dy - 690, 120, td, rgb=INK, align="left", track=0.05))
    add(Txt(F.IPF_FOR_S, dx - 880, dy - 600, 84, td, rgb=INK, align="left", track=0.05))
    note(F.IPF_SRC_S, dx + 1750, dy - 690, td, size=80, align="right")
    note(F.PRICE_NOTE_S, dx + 1750, dy - 600, td, size=80, align="right")
    add(SafetyNet(dx - 1020, dy + 60, 1350, 780, td, drop=(t_def, F.IPF_CLAIM_S, F.IPF_CLAIM_SUB), slip=(1000.0, 290.0)))
    XC = dx - 230
    land(XC, dy - 130, 220, F.IPF_FIG_S, t35, td, rgb=ACCENT_DEEP)
    add(LitTxt(F.IPF_PER_S, XC, dy - 10, 104, td, t35, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
    sub1, sub2 = F.IPF_SUB_S.split(" · ")
    add(LitTxt(sub1, XC, dy + 85, 80, td, t_claim, rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    add(LitTxt(sub2, XC, dy + 170, 80, td, t_claim, rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    add(LitTxt(F.NOTML_S, dx + 780, dy - 230, 104, td, t_market, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left", track=0.04))
    add(PriceSketch(dx + 1265, dy + 110, 970, 520, td, td + 0.2, F.PRICE_PTS, F.PRICE_FALL_FROM, t_market + 0.30, dur=0.5,
                    fall_draw=t_market - 0.15))
    add(LitTxt(F.NOTML_SUB_S, dx + 1750, dy + 470, 80, td, t_market, rgb=MUTE, dim_rgb=DIMTXT, align="right", track=0.05))
    add(LitTxt(F.SAFETY_S, dx, dy + 690, 130, td, t_settles, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, track=0.04))
    ctx.hop(6, 3, L(97) + 0.35)
    hold(L(97) + 0.45, E(99) - 0.05, dx, dy, light=(dx - 900, dy),
         mid=[(t35 - 0.3, (dx + 100, dy - 100)), (t_market - 0.3, (dx + 1000, dy)), (t_settles - 0.3, (dx, dy + 500))])

    # ================================================================ E  lessons 1-3: lines 100-102
    ex, ey = ctx.st(6, 4)
    te = L(100) - 0.6
    t_l1, t_l2, t_l3 = W(100, "contract"), W(101, "add up"), W(102, "statement")
    add(Txt(F.LESSON_HEAD_S + " · " + F.LESSON_PART_S[0], ex - 880, ey - 690, 104, te, rgb=INK, align="left", track=0.05))
    note(F.NOT_ADVICE, ex + 1750, ey - 600, te, size=80, align="right", rgb=INK)
    cols = [ex - 1170, ex, ex + 1170]
    for (num, title, sub), c_, tl in zip(F.LESSONS6[:3], cols, (t_l1, t_l2, t_l3)):
        x0 = c_ - 550
        roundel(x0 + 56, ey - 335, num, te, tl)
        add(LitTxt(title, x0 + 140, ey - 300, 110, te, tl, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left", track=0.04))
        add(LitTxt(sub, x0, ey - 200, 80, te, tl, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    # 1: 5A's contract note, small (grey rows; its total row highlighted)
    add(DocPage(cols[0], ey + 200, 1000, 760, te + 0.05, [None, None, None, F.L1_TOTAL_S], size=64, header=F.NOTE_HEAD_S,
                footer=F.L1_NOTE_S, hi=[(3, t_l1 + 0.1)], at=0, rows=6, hsize=66, lead=1.5))
    # 2: 5E's year planner, full (48 receipts), looped on "add up"
    add(CalendarSlips(cols[1], ey + 190, 1060, 620, te + 0.05, F.CAL_MONTHS, F.PER_MONTH, te - 3.0, te - 2.9, size=72, sfx=False))
    add(Loop(cols[1] - 560, ey - 150, cols[1] + 560, ey + 530, t_l2, radii=(40, 40, 40, 40), width=10, dur=0.5, dash=(26, 18)))
    note(F.L2_NOTE_S, cols[1], ey + 640, te, size=80)
    # 3: 4D's CAS page, small (its holding row highlighted)
    add(DocPage(cols[2], ey + 200, 1000, 760, te + 0.05, F.L3_ROWS, size=64, header=F.CAS_PAGE_HEAD_S, footer=F.L3_FOOT_S,
                hi=[(3, t_l3 + 0.1)], at=0, rows=6, hsize=66, lead=1.5))
    ctx.hop(6, 4, L(100) + 0.35)
    hold(L(100) + 0.45, E(102) - 0.05, ex, ey, light=(ex - 1100, ey),
         mid=[(t_l2 - 0.3, (ex, ey)), (t_l3 - 0.3, (ex + 1100, ey))])

    # ================================================================ F  lessons 4-5; the disclaimer: lines 103-104
    fx, fy = ctx.st(6, 5)
    tf = L(103) - 0.6
    t_limit, t_mkt = W(103, "limit"), W(103, "market")
    t_past, t_future, t_rec = W(104, "past"), W(104, "future"), W(104, "recommendation")
    add(Txt(F.LESSON_HEAD_S + " · " + F.LESSON_PART_S[1], fx - 880, fy - 690, 104, tf, rgb=INK, align="left", track=0.05))
    (n4, ti4, su4), (n5, ti5, su5) = F.LESSONS6[3], F.LESSONS6[4]
    XA = fx - 1750
    roundel(XA + 56, fy - 335, n4, tf, t_limit)
    add(LitTxt(ti4, XA + 140, fy - 300, 110, tf, t_limit, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left", track=0.04))
    add(LitTxt(su4, XA, fy - 200, 80, tf, t_limit, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    add(Plate(fx - 950, fy + 10, 1600, 240, tf, t_limit, F.LIMIT_S, subs=[F.LIMIT_SUB], size=104, sub_size=84))
    add(Plate(fx - 950, fy + 290, 1600, 240, tf + 0.05, t_mkt, F.MARKET_S, subs=[F.MARKET_SUB], size=104, sub_size=84))
    XB = fx + 100
    roundel(XB + 56, fy - 335, n5, tf, t_past)
    add(LitTxt(ti5, XB + 140, fy - 300, 104, tf, t_past, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left", track=0.03))
    add(LitTxt(su5, XB, fy - 200, 96, tf, t_rec, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    add(PathsCard(fx + 925, fy + 190, 1650, 560, tf, t_past, t_future, now=F.L5_NOW_S))
    note(F.L5_NOTE_S, fx + 1750, fy + 560, tf, size=80, align="right")
    add(Txt(F.CLOSE_ROWS[0], XA, fy + 560, 84, tf, rgb=INK, align="left", track=0.05))
    add(Txt(F.CLOSE_ROWS[1], XA, fy + 650, 80, tf, rgb=MUTE, align="left", track=0.05))
    ctx.hop(6, 5, L(103) + 0.35)
    hold(L(103) + 0.45, E(104) - 0.15, fx, fy, light=(fx - 900, fy),
         mid=[(t_past - 0.3, (fx + 900, fy))])
    add(Arrow((fx - 1820, fy - 600), (fx - 2650, fy - 600), E(104) - 0.05, dur=0.35, width=18, head=60, rgb=ACCENT))
    add(Veil(ctx.board, fx - 1950, fy - 900, fx + 1950, fy + 900, E(104) + 0.25, strength=0.30))
