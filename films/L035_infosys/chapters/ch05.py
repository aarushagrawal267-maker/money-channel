"""Chapter 5  V · THE SHARE  (lines 63-78: 1994, one of the first employee stock option plans in India: ₹100 a share,
well below the market, five-year vesting; the founders could not join; US accounting rules from fiscal 1995 and audited
results every quarter from fiscal 1998, one of the first; Nasdaq, March 1999: the 20-F's words, about $70 million raised,
never below the $34 offer that month; around 270 dollar millionaires by April 2000, "a huge success", turnover 9.2%; 99 of
every 100 offered options by March 2001; the founders on the board stayed out of all three plans by their own choice;
$1 billion of revenue in the year to March 2004, 23 years on; a one-time incentive of about $23 million; "here is where it
stands").  Row 5 (y = 16,800), travelled LEFT -> RIGHT: stations 5A..5F at x = 0 ... 27,000; THE DOCK is each panel's
TOP-RIGHT corner (x + 800 .. x + 1800, y - 800 .. y - 430: kept free).

Stations (ctx.st(5, k), k = 0..5 in visiting order):
    A k=0  lines 63-65  1994 (coral) on "ninety-four"; the 1999 prospectus's sentence on a RECREATION clipping, 'one of the
                        first employee stock option plans in India' lit on "one"; a GENERIC option certificate (STOCK OPTION /
                        FOR EMPLOYEES · SEP 1994 / GENERIC · AN EXAMPLE): ₹100 lands in its price box on "hundred",
                        SUBSTANTIALLY / BELOW MARKET (the prospectus's words) on "below", its five vesting tabs tear away
                        one by one from "vesting" and FIVE-YEAR VESTING lights on "five"; seven paper-doll founders stand
                        OUTSIDE the certificate: lit on "founders", a coral dashed border drawn round the plan and FOUNDERS
                        NOT ELIGIBLE · 1999 PROSPECTUS on "not"
    B k=1  lines 66-67  HOW IT REPORTED: a LEDGER (illustration) opens on its spine on "also"; FROM FISCAL 1995 on
                        "ninety-five"; US GAAP stamped on its left page on "accounting"; the prospectus's excerpt on a
                        RECREATION page ('U.S. GAAP reporting in fiscal 1995' on "accounting", 'one of the first public
                        Indian companies' on "one", 'quarterly audited Indian financial statements in fiscal 1998' on
                        "quarter"); QUARTERLY AUDITS · FROM FISCAL 1998 on "ninety-eight"; tabs Q1-Q4 slide out on "every"
    C k=2  lines 68-70  P02 (the Nasdaq MarketSite, NEW YORK · A LATER PHOTO · PHOTO: BFISHADOW · CC BY 2.0) tipped in; a
                        listing ticket punched on "ninety-nine": NASDAQ · LISTED / 11 MAR 1999 / $34 PER ADS / 2 ADS = 1 SHARE
                        (THEN) (the chain re-tagged 1999); the FY1999 20-F letter's sentence on a RECREATION page, the 20-F's
                        words lit as the voice reads them; $70.38M (RAISED · 2.07M ADS) on "seventy"; a price ruler: OFFER
                        $34 (a coral dashed line), the March 1999 range slip set down on "never": HIGH $50.00, LOW $37.375
    D k=3  lines 71-73  1D's flap C (BY APRIL 2000 · THE STAFF / ≈ 270 DOLLAR MILLIONAIRES / OPEN QUESTION C · ANSWERED)
                        lit and ringed on "two hundred" (the chain re-tagged 2000 on "thousand"); ONE DOT = ONE PERSON: ≈ 5,390
                        staff dots (31 Mar 2000) at 4C's pitch with ≈ 270 coral dots scattered among them on "two hundred";
                        the camera pushes in among the dots and pulls back (the chapter's revealing move); their letter (11
                        Apr 2000) on a RECREATION page (EXCERPT), its second sentence printing in on "two hundred" ('around
                        270 dollar-equivalent millionaires' lit), 'a huge success' lit on "huge"; the flap opens on "plan":
                        THE STOCK OFFER PLAN; ATTRITION · FY2000 9.2% on "nine"
    E k=4  lines 74-75  OPTIONS OFFERED · MAR 2001: 9,767 OF 9,831 on "ninety-nine" (EMPLOYEES · ≈ 99.3% · COMPUTED); a 10 x 10
                        grid of paper squares (ONE SQUARE = 1% OF EMPLOYEES), 99 turn coral on "ninety-nine", a coral dashed
                        border (the plans) drawn round it on "offered" (the chain re-tagged 2001 on "one"); outside it
                        (stage 4's fix: no headcount drawn) FOUNDERS ON THE BOARD on "board" and the Annual Report 2001's
                        sentence on a short RECREATION slip (ANNUAL REPORT 2001 / RECREATION · EXCERPT: "The executive
                        directors who are also founders of the company have voluntarily excluded themselves …"), its lines
                        printing in on "founders", 'voluntarily excluded themselves' lit on "their"; FROM THE 1994, 1998 AND
                        1999 PLANS on "three"
    F k=5  lines 76-78  REVENUE · US$ · ONE SCALE: FY1999 $121.0M (4C's bar again) and the FY2004 coral bar rising past a
                        printed $1 BILLION line on "passed": $1,062.6M and PAST $1 BILLION on "billion" (the chain re-tagged
                        2004 on "four"); 23 YEARS (COMPUTED) on "twenty-three" as 23 year tabs pull out (1981–2004 · ONE TAB =
                        ONE YEAR); the 20-F's words on a RECREATION page ('a one-time incentive payment to employees' lit on
                        "one-time"); ≈ $23 MILLION · PROVIDED FOR IT / IN FY2004 on "twenty-three"; NEXT: VI · TODAY on
                        "More"; the coral arrow out RIGHT along the card into the turn
Every number comes from ctx.F (facts.py; the stage-3 block). Facts land at once. Nothing here is keyed after E(78) + 0.4;
scene.py adds the turn (U5, J6).
"""
import math
import random

import kit
from kit import Txt
from engine import Print

from items import (ACCENT, ACCENT_DEEP, DIMTXT, INK, MUTE, PAPER, Arrow, Dolls, DotField, Flap, InkStamp, Ledger, LitTxt,
                   Loop, OptionCert, PaperBars, PhrasePage, Pins, Ping, PrintPage, RangeScale, Ring, TabStrip, Ticket,
                   TileGrid, Veil, wrap_words)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, note = ctx.add, ctx.frame, ctx.note
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731

    def tag(text, x, y, t, size=90, rgb=ACCENT, align="left"):
        tg = kit.Tag(text, 0, 0, size, t, rgb=rgb, text_rgb=(255, 248, 240))
        tg.x = x + (tg.width(res) / 2 if align == "left" else -tg.width(res) / 2)
        tg.y = y
        return add(tg)

    def hold(t_a, t_b, x, y, z0=0.885, z1=0.900, dx=10.0, light=None):
        frame(t_a, x, y, zoom=z0, strength=0.24, light=light)
        frame(t_b, x + dx, y + 4, zoom=z1, strength=0.24, light=light)

    def page_h(n, size, hs=66):
        return hs * 3.6 + n * 1.62 * size + hs * 2.2 + 30

    def page(x, y_top, w, lines, size, header, footer, hi, hs=66, t_in=0.0, cls=PhrasePage, **k):
        """a PhrasePage (or PrintPage) whose height fits its lines; (x, y_top) = its top centre"""
        h = page_h(len(lines), size, hs)
        return add(cls(x, y_top + h / 2, w, h, t_in, lines, size=size, header=header, footer=footer, hi=hi, at=0,
                       rows=len(lines) + 2, hsize=hs, **k)), h

    def spans(lines, phrase, t):
        full = " ".join(lines)
        i0 = full.index(phrase)
        i1 = i0 + len(phrase)
        out, pos = [], 0
        for k, s_ in enumerate(lines):
            a_, b_ = max(i0, pos), min(i1, pos + len(s_))
            if a_ < b_:
                out.append((k, s_[a_ - pos:b_ - pos], t + 0.12 * len(out)))
            pos += len(s_) + 1
        return out

    # ================================================================ A  1994: the plan, ₹100, five-year vesting; founders out: 63-65
    ax, ay = ctx.st(5, 0)
    ta = L(63) - 0.6
    t_94, t_one, t_100 = W(63, "ninety-four"), W(63, "one"), W(64, "hundred")
    t_below, t_vest, t_five = W(64, "below"), W(64, "vesting"), W(64, "five")
    t_fnd, t_not = W(65, "founders"), W(65, "not")
    add(LitTxt(F.ESOP_YEAR_S, ax - 1780, ay - 600, 220, ta, t_94, rgb=ACCENT_DEEP, dim_rgb=PAPER, align="left", track=0.0,
               font="fig"))
    CW_ = 2040.0
    el = wrap_words(res, "\u201c" + F.ESOP_SENT + " \u2026\u201d", 66, CW_ * 0.82 - 10, "serif")
    assert len(el) == 2, el
    page(ax - 1260 + CW_ / 2, ay - 820, CW_, el, 66, F.ESOP_HEAD, "RECREATION · EXCERPT",
         spans(el, F.ESOP_PHRASE, t_one - 0.05), t_in=ta)
    cert = add(OptionCert(ax - 740, ay + 220, 2080, 700, ta + 0.05, t_vest - 0.05, F.OPT_TITLE_S, F.OPT_SUB_S,
                          F.OPT_PRICE_LBL_S, F.OPT_VEST_TABS, F.OPT_FOOT_S, step=0.15))
    B = cert.box()
    add(ctx.Land(B.centerX(), B.centerY() + 66, 200, F.ESOP_1994["price_rs"], t_100, fmt=lambda v: F.OPT_PRICE_S,
                 font="fig", align="center", rgb=ACCENT_DEEP, spin_from=ta))
    RX = B.right() + 70
    b1, b2 = F.OPT_BELOW_S.split(" BELOW ")
    add(LitTxt(b1, RX, B.top() + 55, 84, ta, t_below, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    add(LitTxt("BELOW " + b2, RX, B.top() + 145, 84, ta, t_below, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    add(LitTxt(F.OPT_VEST_S, RX, cert.R.bottom() - 60, 88, ta, t_five, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left",
               track=0.05))
    DXc = ax + 1110
    add(Dolls(DXc, ay + 150, 7, 330, ta + 0.2, lit=[t_fnd] * 7, pitch=180))
    add(Loop(cert.R.left() - 45, cert.R.top() - 45, cert.R.right() + 45, cert.R.bottom() + 215, t_not - 0.05,
             radii=(50, 50, 50, 50), width=10, rgb=ACCENT, dur=0.55, dash=(30, 18)))
    add(LitTxt(F.FOUNDERS_NE_S, DXc, ay + 480, 88, ta, t_not, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="center", track=0.05))
    note(F.FOUNDERS_NE_SRC_S, DXc, ay + 570, ta, size=76, align="center")
    ctx.hop(5, 0, L(63) + 1.0)
    hold(L(63) + 0.45, E(63) - 0.05, ax, ay, light=(ax - 900, ay - 450))
    frame(L(64) + 0.2, ax + 10, ay + 6, zoom=0.895, strength=0.24, light=(B.centerX(), B.centerY()))
    frame(E(64) - 0.05, ax + 20, ay + 8, zoom=0.90, strength=0.24, light=(ax - 600, ay + 450))
    frame(L(65) + 0.15, ax + 25, ay + 10, zoom=0.90, strength=0.24, light=(DXc, ay + 200))
    frame(E(65) - 0.05, ax + 30, ay + 12, zoom=0.905, strength=0.24, light=(DXc - 400, ay + 250))

    # ================================================================ B  US GAAP from fiscal 1995; quarterly audits from fiscal 1998: 66-67
    bx, by = ctx.st(5, 1)
    tb = L(66) - 0.7
    t_95, t_also, t_acc, t_one6 = W(66, "ninety-five"), W(66, "also"), W(66, "accounting"), W(66, "one")
    t_98, t_every, t_q = W(67, "ninety-eight"), W(67, "every"), W(67, "quarter")
    add(Txt(F.GAAP_HEAD_S, bx - 1640, by - 700, 88, tb, rgb=MUTE, align="left", track=0.07))
    add(LitTxt(F.GAAP_FROM_S, bx - 1640, by - 540, 100, tb, t_95, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    note(F.LEDGER_NOTE_S, bx + 120, by - 460, tb, size=76, align="right")
    SPX = bx - 760
    add(Ledger(SPX, by + 90, 880, 940, tb + 0.05, t_also - 0.05,
               tabs=[(q, t_every - 0.05 + 0.13 * k) for k, q in enumerate(F.QTR_TABS)], cover="LEDGER"))
    add(InkStamp(F.GAAP_STAMP_S, SPX - 440, by - 30, 150, t_acc - 0.02, rot=-7))
    add(LitTxt(F.QTR_FROM_S, bx - 1640, by + 690, 92, tb, t_98, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    GW = 1410.0
    gl = wrap_words(res, "\u201c\u2026 " + F.GAAP_SENT + " \u2026\u201d", 66, GW * 0.82 - 10, "serif")
    hi = (spans(gl, F.GAAP_HI[1], t_acc - 0.05) + spans(gl, F.GAAP_HI[0], t_one6 - 0.05) + spans(gl, F.GAAP_HI[2], t_q - 0.3))
    page(bx + 1790 - GW / 2, by - 390, GW, gl, 66, F.GAAP_PAGE_HEAD, F.GAAP_PAGE_FOOT, hi, t_in=tb + 0.1)
    ctx.hop(5, 1, L(66) + 0.35)
    hold(L(66) + 0.45, t_acc - 0.2, bx, by, light=(SPX, by))
    frame(t_one6 - 0.1, bx + 15, by + 6, zoom=0.90, strength=0.24, light=(bx + 1100, by + 50))
    frame(E(66) - 0.05, bx + 20, by + 8, zoom=0.90, strength=0.24, light=(bx + 1000, by + 100))
    frame(L(67) + 0.3, bx + 25, by + 10, zoom=0.90, strength=0.24, light=(bx - 600, by + 450))
    frame(E(67) - 0.05, bx + 35, by + 12, zoom=0.905, strength=0.24, light=(SPX + 700, by + 100))

    # ================================================================ C  Nasdaq, 11 Mar 1999; the 20-F's words; $70.38M; never below $34: 68-70
    cx, cy = ctx.st(5, 2)
    tc = L(68) - 0.7
    t_99, t_first = W(68, "ninety-nine"), W(69, "first")
    t_70, t_never, t_34 = W(70, "seventy"), W(70, "never"), W(70, "thirty-four")
    PWD = 1150.0
    PHH = PWD * 478 / 1024
    pcx_, pcy_ = cx - 1200, cy - 530
    add(Print("P02", pcx_, pcy_, PWD, rot=-1.0, t_in=tc, border=0.035, pin=False, sfx=False))
    add(Pins(pcx_, pcy_ - PHH / 2 - 10, PWD, tc + 0.1))
    l1, l2 = F.P02_LABEL_S.split(" · ")
    note(l1, cx - 1760, cy - 165, tc, size=76, align="left")
    note(l2, cx - 1760, cy - 80, tc, size=76, align="left", rgb=INK)
    note(F.P02_CREDIT_S, cx - 1760, cy + 5, tc, size=76, align="left")
    rows = [(F.NAS_NAME_S + " · LISTED", 84, "cond", INK, None, 110), (F.NAS_DATE_S, 120, "fig", ACCENT_DEEP, t_99, 248),
            (F.NAS_PRICE_S, 84, "cond", INK, t_99, 345), (F.NAS_ADS_S, 76, "cond", MUTE, t_99, 425)]
    add(Ticket(cx + 100, cy - 590, 1320, 470, tc + 0.05, t_99 - 0.05, rows))
    NW = 1240.0
    nl = wrap_words(res, "\u201c" + F.NAS_LETTER + "\u201d", 68, NW * 0.82 - 10, "serif")
    page(cx + 700 - NW / 2, cy - 300, NW, nl, 68, F.SRC_20F99.replace("FY1999 · FILED ", ""),
         "RECREATION · ITS LETTER", spans(nl, F.FIRST_US_LISTING_WORDS, t_first - 0.05), t_in=tc + 0.1)
    add(ctx.Land(cx - 1760, cy + 330, 190, F.NASDAQ["raised_usd"], t_70, fmt=lambda v: F.NAS_RAISED_S, font="fig",
                 align="left", rgb=ACCENT_DEEP, spin_from=tc))
    add(LitTxt(F.NAS_RAISED_SUB_S, cx - 1760, cy + 435, 84, tc, t_70, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    note(F.SRC_20F99.replace("FY1999 · FILED ", ""), cx - 1760, cy + 520, tc, size=76, align="left")
    RXr, RYb, RU = cx + 900, cy + 640, 40.0
    SXc = cx + 1300                                       # the range slip's centre (its labels clear the ruler)
    rs = add(RangeScale(RXr, RYb, RU, tc, axis=F.RNG_AXIS, mark=F.NASDAQ["price_usd"], mark_t=t_99, lo=F.NASDAQ["mar1999_low"],
                        hi=F.NASDAQ["mar1999_high"], slip_t=t_never - 0.05, mark_w=560, slip_cx=SXc))
    add(Txt(F.RNG_HEAD_S, cx + 1780, cy - 330, 76, tc, rgb=MUTE, align="right", track=0.05))
    add(LitTxt(F.RNG_HIGH_S, SXc, rs.y_of(F.NASDAQ["mar1999_high"]) - 45, 76, tc, t_never, rgb=INK, dim_rgb=PAPER,
               align="center", track=0.04))
    add(LitTxt(F.RNG_LOW_S, SXc, rs.y_of(F.NASDAQ["mar1999_low"]) + 90, 76, tc, W(70, "below"), rgb=ACCENT_DEEP, dim_rgb=PAPER,
               align="center", track=0.04))
    add(LitTxt(F.RNG_OFFER_S, SXc, rs.y_of(F.NASDAQ["price_usd"]) + 92, 76, tc, t_99, rgb=ACCENT_DEEP, dim_rgb=PAPER,
               align="center", track=0.04))
    ctx.tags.append((t_99, F.TAG_1999))
    add(Ping(*ctx.dock(5, 2), t_99 + 0.05, r=200))
    ctx.hop(5, 2, L(68) + 0.35)
    hold(L(68) + 0.45, E(68) - 0.05, cx, cy, light=(cx - 400, cy - 450))
    frame(t_first - 0.1, cx + 10, cy + 6, zoom=0.895, strength=0.24, light=(cx + 150, cy + 150))
    frame(E(69) - 0.05, cx + 20, cy + 8, zoom=0.90, strength=0.24, light=(cx + 150, cy + 200))
    frame(t_70 + 0.1, cx + 25, cy + 10, zoom=0.90, strength=0.24, light=(cx - 1100, cy + 400))
    frame(E(70) - 0.05, cx + 35, cy + 12, zoom=0.905, strength=0.24, light=(cx + 1300, cy + 200))

    # ================================================================ D  OPEN QUESTION C: ≈ 270 of ≈ 5,390; "a huge success"; 9.2%: 71-73
    dx_, dy_ = ctx.st(5, 3)
    td = L(71) - 0.7
    t_k, t_270, t_plan, t_huge = W(71, "thousand"), W(71, "two hundred"), W(72, "plan"), W(72, "huge")
    t_92 = W(73, "nine")
    FW_, FH_ = 1700.0, 360.0
    fxc, fyc = dx_ - 1780 + FW_ / 2, dy_ - 620
    letter, title, front, foot = F.FLAP_C
    t_c = E(71) + 0.05                                   # (lit after line 71: its front would repeat "270 dollar millionaires")
    add(Flap(fxc, fyc, FW_, FH_, td + 0.05, t_c, letter, title, front, foot, size=80,
             under=[(F.FLAP_C_UNDER_S, 84, "fig", ACCENT_DEEP)], open_t=t_plan - 0.05, open_to=0.62 * math.pi))
    add(Ring(fxc - FW_ / 2 + FH_ * 0.40, fyc, FH_ * 0.33, t_c + 0.1, width=12, rgb=ACCENT, dur=0.35, z=40))
    P = F.PPL_PITCH
    mc, mr = F.MIL_GRID
    rnd = random.Random(35)
    cidx = sorted(rnd.sample(range(F.MIL_STAFF), F.MIL_N))
    fx0, fy0 = dx_ - 1780, dy_ - 330
    add(DotField(fx0, fy0, mc, mr, F.MIL_STAFF, P, td, print_t=td + 0.3, reveal=0.8, coral_idx=cidx, coral_t=t_270))
    add(LitTxt(F.MIL_FIG_S + " IN CORAL · 11 APR 2000", fx0, dy_ + 565, 80, td, t_270, rgb=ACCENT_DEEP, dim_rgb=PAPER,
               align="left", track=0.05))
    note(F.MIL_L2_S.replace("EMPLOYEES", "STAFF"), fx0, dy_ + 645, td, size=76, align="left")
    tag(F.UNIT_DOT, fx0, dy_ + 668, td + 0.2, size=70)
    LW = 2040.0
    la = wrap_words(res, "\u201c" + F.LET_A_EX[0] + " \u2026 " + F.LET_A_EX[1] + " \u2013", 66, LW * 0.82 - 10, "serif")
    lb = wrap_words(res, F.LET_B + " \u2026\u201d", 66, LW * 0.82 - 10, "serif")
    ll = la + lb
    hi = spans(ll, "a huge success", t_huge - 0.05) + spans(ll, "around 270 dollar-equivalent millionaires", t_270 + 0.35)
    show = {len(la) + k: t_270 - 0.05 + 0.2 * k for k in range(len(lb))}
    pg, lh = page(dx_ + 1790 - LW / 2, dy_ - 400, LW, ll, 66, F.LET_HEAD, F.LET_FOOT_EX, hi, t_in=td + 0.1, cls=PrintPage,
                  show=show)
    ay_ = dy_ - 400 + lh
    add(ctx.Land(dx_ + 150, ay_ + 200, 170, F.ATTRITION_FY2000 * 100, t_92, fmt=lambda v: F.ATT_FIG_S, font="fig",
                 align="left", rgb=ACCENT_DEEP, spin_from=td))
    att_x = dx_ + 150 + tw(F.ATT_FIG_S, 170, "fig", 0.0) + 80
    add(LitTxt(F.ATT_L1_S, att_x, ay_ + 130, 88, td, t_92, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    note(F.ATT_SRC_S, att_x, ay_ + 215, td, size=76, align="left")
    ctx.tags.append((t_k, F.TAG_2000))
    add(Ping(*ctx.dock(5, 3), t_k + 0.05, r=200))
    ctx.hop(5, 3, L(71) + 0.35)
    hold(L(71) + 0.45, t_270 - 0.75, dx_, dy_, light=(fxc, fyc))
    # in among the dots as the coral ones light (the flap and the page wholly out), out again for the letter
    hx, hy = fx0 + mc * P / 2 - 150, fy0 + mr * P * 0.42
    ctx.cam(t_270 + 0.1, hx, hy, 1.9, 0.0, radius=1100, strength=0.14)
    ctx.cam(E(71) - 0.3, hx + 6, hy + 3, 1.95, 0.0, radius=1100, strength=0.14)
    frame(L(72) + 0.45, dx_ + 10, dy_ + 6, zoom=0.895, strength=0.24, light=(dx_ + 800, dy_ - 100))
    frame(E(72) - 0.05, dx_ + 20, dy_ + 8, zoom=0.90, strength=0.24, light=(dx_ + 600, dy_ - 150))
    frame(L(73) + 0.3, dx_ + 25, dy_ + 10, zoom=0.90, strength=0.24, light=(dx_ + 300, dy_ + 450))
    frame(E(73) - 0.05, dx_ + 35, dy_ + 12, zoom=0.905, strength=0.24, light=(dx_ + 300, dy_ + 500))

    # ================================================================ E  9,767 of 9,831 (Mar 2001); the founders out by choice: 74-75
    ex, ey = ctx.st(5, 4)
    te = L(74) - 0.7
    t_one1, t_99b, t_off = W(74, "one"), W(74, "ninety-nine"), W(74, "offered")
    t_fd, t_brd, t_by = W(75, "founders"), W(75, "board"), W(75, "by")
    add(Txt(F.OPT5_HEAD_S, ex - 1780, ey - 720, 88, te, rgb=MUTE, align="left", track=0.07))
    add(ctx.Land(ex - 1780, ey - 520, 170, F.EMPLOYEES_OFFERED_OPTIONS_MAR2001, t_99b, fmt=lambda v: F.OPT5_FIG_S,
                 font="fig", align="left", rgb=ACCENT_DEEP, spin_from=te))
    add(LitTxt(F.OPT5_L1_S, ex - 1780, ey - 410, 80, te, t_99b, rgb=INK, dim_rgb=PAPER, align="left", track=0.05))
    note(F.OPT5_SRC_S, ex - 1780, ey - 325, te, size=76, align="left")
    SQ, GAP = 78.0, 9.0
    gx0, gy0 = ex - 1780, ey - 240
    grid = add(TileGrid(gx0, gy0, 10, 10, SQ, GAP, te + 0.05, F.GRID5_LIT, t_99b - 0.05, dur=0.6))
    G = grid.rect()
    add(Loop(G.left() - 35, G.top() - 35, G.right() + 35, G.bottom() + 35, t_off - 0.05, radii=(40, 40, 40, 40), width=10,
             rgb=ACCENT, dur=0.5, dash=(30, 18)))
    tag(F.UNIT_SQ5, gx0, G.bottom() + 55, te + 0.2, size=70)
    # (stage 4) the founders who stayed out: the Annual Report 2001's own sentence on a short RECREATION slip outside the
    # grid (it names no count, so no headcount is drawn); its lines print in on "founders", 'voluntarily excluded
    # themselves' is lit on "their own choice"
    t_three, t_their = W(75, "three"), W(75, "their")
    SLW, SLX, SLT = 2150.0, ex + 650, ey - 165
    sl = wrap_words(res, F.BRD_SLIP_TEXT, 68, SLW * 0.82 - 10, "serif")
    assert len(sl) == 2, sl
    page(SLX, SLT, SLW, sl, 68, F.BRD_SLIP_HEAD, F.BRD_SLIP_FOOT, spans(sl, F.BRD_SLIP_HI, t_their - 0.05), t_in=te + 0.1,
         cls=PrintPage, show={k: t_fd - 0.05 + 0.2 * k for k in range(len(sl))})
    add(LitTxt(F.BRD_S, SLX - SLW / 2, ey - 232, 88, te, t_brd, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    add(LitTxt(F.BRD_SRC_S, SLX - SLW / 2, ey + 590, 88, te, t_three, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    ctx.tags.append((t_one1, F.TAG_2001))
    add(Ping(*ctx.dock(5, 4), t_one1 + 0.05, r=200))
    ctx.hop(5, 4, L(74) + 0.35)
    hold(L(74) + 0.45, E(74) - 0.05, ex, ey, light=(ex - 1100, ey - 100))
    frame(L(75) + 0.2, ex + 15, ey + 6, zoom=0.90, strength=0.24, light=(SLX, ey - 50))
    frame(E(75) + 0.25, ex + 25, ey + 10, zoom=0.905, strength=0.24, light=(SLX - 300, ey + 150))

    # ================================================================ F  FY2004: past $1 billion; 23 years; ≈ $23 million; next: 76-78
    fx, fy = ctx.st(5, 5)
    tf = L(76) - 0.7
    t_4, t_pass, t_bil, t_23 = W(76, "four"), W(76, "passed"), W(76, "billion"), W(76, "twenty-three")
    t_onet, t_23m, t_more = W(77, "one-time"), W(77, "twenty-three"), W(78, "More")
    add(Txt(F.BIL_HEAD_S, fx - 1780, fy - 700, 84, tf, rgb=MUTE, align="left", track=0.07))
    BASE, UNIT, BWd = fy + 500, 0.9, 280.0
    xs = [fx - 1500, fx - 950]
    bars = add(PaperBars(BASE, [(xs[0], F.BIL_BARS[0][1], tf + 0.25, "paper"), (xs[1], F.BIL_BARS[1][1], t_pass - 0.05,
                                                                              "accent")],
                         BWd, UNIT, tf, base=(fx - 1760, fx - 700), line=(F.BIL_LINE, fx - 1780, fx - 650), line_t=t_bil))
    add(Txt(F.BIL_BARS[0][2], xs[0], bars.top(0) - 40, 110, tf, rgb=INK, align="center", track=0.0, font="fig"))
    add(ctx.Land(xs[1], bars.top(1) - 40, 130, F.BIL_BARS[1][1], t_bil, fmt=lambda v: F.BIL_BARS[1][2], font="fig",
                 align="center", rgb=ACCENT_DEEP, spin_from=tf))
    add(Txt(F.BIL_LINE_S, fx - 1780, BASE - F.BIL_LINE * UNIT - 30, 80, tf, rgb=INK, align="left", track=0.04))
    for i in range(2):
        add(Txt(F.BIL_BARS[i][0], xs[i], BASE + 90, 80, tf, rgb=INK, align="center", track=0.04))
    note(F.SRC_20F04, fx - 1780, fy + 680, tf, size=76, align="left")
    add(LitTxt(F.BIL_PAST_S, fx - 560, fy - 330, 88, tf, t_bil, rgb=ACCENT_DEEP, dim_rgb=PAPER, align="left", track=0.05))
    # 23 years: the year tabs pull out
    YX, YY = fx - 560, fy - 555
    add(ctx.Land(YX, YY - 95, 140, F.YRS_N, t_23, fmt=lambda v: F.YRS_S, font="fig", align="left", rgb=ACCENT_DEEP,
                 spin_from=tf))
    add(LitTxt(F.COMPUTED, YX + tw(F.YRS_S, 140, "fig", 0.0) + 90, YY - 100, 76, tf, t_23, rgb=MUTE, dim_rgb=PAPER,
               align="left", track=0.05))
    add(TabStrip(YX, YY, F.YRS_N, 50.0, 100, tf, t_23 - 0.2, dur=0.7, labels=[""] * F.YRS_N, lit_t=t_23 + 0.5))
    note("1981–2004 · " + F.UNIT_TAB5, YX, YY + 120, tf, size=76, align="left")
    # the one-time incentive: the 20-F's words, ≈ $23 million
    BW_ = 1430.0
    bl = wrap_words(res, "\u201c\u2026 " + F.BON_SENT + " \u2026\u201d", 66, BW_ * 0.82 - 10, "serif")
    page(fx + 1780 - BW_ / 2, fy - 360, BW_, bl, 66, F.SRC_20F04.replace("FY2004 · FILED ", ""), "RECREATION · ITS WORDS",
         spans(bl, "a one-time incentive payment to employees", t_onet - 0.05), t_in=tf + 0.1)
    add(ctx.Land(fx - 560, fy + 140, 110, F.BILLION_BONUS_USD, t_23m, fmt=lambda v: F.BON_FIG_S, font="fig", align="left",
                 rgb=ACCENT_DEEP, spin_from=tf))
    p1, p2 = F.BON_L1_S.split(" · ")
    add(LitTxt(p1, fx - 560, fy + 240, 80, tf, t_23m, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    add(LitTxt("IN " + p2, fx - 560, fy + 325, 80, tf, t_23m, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    add(LitTxt(F.NEXT_5, fx + 1780, fy + 620, 100, tf, t_more, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="right", track=0.05))
    ctx.tags.append((t_4, F.TAG_2004))
    add(Ping(*ctx.dock(5, 5), t_4 + 0.05, r=200))
    ctx.hop(5, 5, L(76) + 0.35)
    hold(L(76) + 0.45, E(76) - 0.05, fx, fy, light=(fx - 1100, fy - 100))
    frame(L(77) + 0.2, fx + 15, fy + 6, zoom=0.90, strength=0.24, light=(fx + 600, fy))
    frame(E(77) - 0.05, fx + 20, fy + 8, zoom=0.90, strength=0.24, light=(fx + 300, fy + 150))
    frame(E(78) - 0.15, fx + 30, fy + 12, zoom=0.905, strength=0.24, light=(fx + 1000, fy + 500))
    add(Arrow((fx + 1850, fy - 560), (fx + 2650, fy - 560), E(78) - 0.05, dur=0.35, width=18, head=60, rgb=ACCENT))
    add(Veil(ctx.board, fx - 2700, fy - 1050, fx + 2700, fy + 1050, E(78) + 0.25, strength=0.30))
