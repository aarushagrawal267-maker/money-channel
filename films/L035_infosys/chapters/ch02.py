"""Chapter 2  II · THE WAIT  (lines 18-34: Bengaluru by 1983, employee Number One and the rented scooter; three founders
in the US and the advances; a year for a phone, two for a computer licence, about fifteen days for foreign currency;
"interminable and frustrating", "floundering"; 1990: an outside offer of $1 million, Forbes India's account, they did not
sell; a year later the rules changed).  Row 2 (y = 4,200), travelled RIGHT -> LEFT: stations 2A..2F at x = 27,000 ...
0, each one panel of the concertina; THE DOCK is each panel's TOP-LEFT corner (x - 1800 .. x - 800, y - 800 .. y - 430:
kept free).

Stations (ctx.st(2, k), k = 0..5 in visiting order):
    A k=0  lines 18-20  a paper STRIP MAP folded in three that unfolds: PUNE (1981 · REGISTERED) -> BENGALURU (BANGALORE),
                        a coral route drawn on, BY 1983 lit on "Bengaluru" (the chain re-tagged 1983); a paper STAFF TAG
                        (illustration): on "Number" the numeral 1 is PUNCHED through it hole by hole, RAGHAVAN, N. S. on
                        "One"; a GENERIC cut-paper scooter rolls a short way on "chauffeur" (wheels turning), a pencil link
                        'its chauffeur' from the tag to its seat on "vehicle", its hire tag 'rented' on "rented", A VESPA
                        SCOOTER, RENTED on "Vespa"; ALL FROM MURTHY'S NOTE · ANNUAL REPORT · 11 APR 2000
    B k=1  lines 21-23  UNITED STATES: a card with a year ruler 1981-1991 (ONE TICK = ONE YEAR); on "United States" three
                        figures of THE CHAIN walk off it onto the card's three rows; on each name a year slip pulls out from
                        under its figure to the year the 1999 prospectus gives (NILEKANI, NANDAN · MARKETING to 1987 on
                        "nineteen"; DINESH, K. · PROJECTS to 1990; SHIBULAL, S. D. · PROJECTS to 1991), TO 1990 / TO 1991 and
                        ≈ A DECADE on "decade"; left, a receipt pad whose ADVANCE slip tears off on "advances" and his words
                        on a small RECREATION clipping (COMPUTERWORLD · 1 AUG 2006), the phrase lit on "advances"; the three
                        walk back into the chain as the line ends
    C k=2  lines 24-26  AT HOME, THE 1980s · ONE TAB = ONE MONTH: three rows on ONE month scale: 1C's rotary phone again with
                        12 month tabs pulled out (≈ 1 YEAR on "year"), an import crate with 24 (≈ 2 YEARS on "two"), a generic
                        currency note with a sliver of half a tab (≈ 15 DAYS · PARAPHRASE on "fifteen"); his talk as source
    D k=3  lines 27-28  his 2001 sentences on a RECREATION page (Wharton talk, 20 May 2001), "interminable and frustrating"
                        highlighted on its words, "floundering" on its word; a strip of ten year tabs '81-'90 lit one by one on
                        "ten"; the camera pushes in on the page (the chapter's revealing move)
    E k=4  lines 29-33  a sealed offer envelope, 1990 · FROM AN EXTERNAL INVESTOR lit on "nineteen" (the chain re-tagged 1990);
                        it opens on "ready" (the coral wax seal splits) and 1D's flap card A slides out, folded, and opens out; the camera pushes in
                        as the flap OPENS on "million": $1 MILLION (ring A; OPEN QUESTION A · ANSWERED); pull back: FORBES
                        INDIA'S ACCOUNT · 5 JUN 2009 on "Forbes", OTHER FOUNDERS: SELL on "sell", MURTHY: A BUY-OUT OFFER on
                        "buy", NO MONEY IN HAND on "money"; NOT SOLD stamped into the empty envelope on "not", the chain at the
                        dock pinged (still together)
    F k=5  line 34      a tear-off desk calendar whose 1990 page flips away to 1991 on "later", ONE YEAR ON, NEXT: III · THE
                        ISSUE (lit just after "later"); the coral arrow out LEFT along the card into the turn
Every number comes from ctx.F (facts.py; the stage-2 block). Facts land at once. Nothing here is keyed after E(34) + 0.4;
scene.py adds the turn (U2, J3).
"""
import math

import kit
from kit import Txt

from items import (ACCENT, ACCENT_DEEP, DIMTXT, INK, MUTE, PAPER, Arrow, Banknote, Crate, Flap, FoldMap, IdTag, InkStamp,
                   LitTxt, OfferEnvelope, PhrasePage, Ping, Plate, ReceiptPad, Ring, RotaryPhone, Rule, Scooter,
                   SlideFlap, TabStrip, TearCalendar, Veil)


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

    def hold(t_a, t_b, x, y, z0=0.885, z1=0.900, dx=-10.0, light=None):
        """arrive on a station at t_a (framed), drift gently (leftwards: the row's direction) until t_b"""
        frame(t_a, x, y, zoom=z0, strength=0.24, light=light)
        frame(t_b, x + dx, y + 4, zoom=z1, strength=0.24, light=light)

    # ================================================================ A  Bengaluru by 1983; employee No. 1; the scooter: 18-20
    ax, ay = ctx.st(2, 0)
    ta = L(18) - 0.6
    t_blr = W(18, "Bengaluru")
    add(FoldMap(ax - 650, ay - 600, 2400, 330, ta, W(18, "company") - 0.05, t_blr - 0.55, route_dur=0.55,
                places=[(0.16, F.MAP_FROM_S, F.MAP_FROM_SUB_S), (0.78, F.MAP_TO_S + " " + F.MAP_TO_OLD_S, F.MAP_TO_SUB_S)],
                size=80))
    note("ALL FROM " + F.SRC_NSR_S.replace(" 'ADIEU, NSR'", ""), ax - 650, ay - 330, ta, size=76, align="left", max_w=2400)
    t_no, t_one = W(19, "Number"), W(19, "One")
    add(IdTag(ax - 1270, ay + 330, 900, 760, ta + 0.1, t_no - 0.05, t_one, F.NSR_TAG_HEAD, F.NSR_TAG_NO, F.NSR_TAG_NAME))
    t_ch, t_veh, t_rent, t_vespa = W(20, "chauffeur"), W(20, "vehicle"), W(20, "rented"), W(20, "Vespa")
    SCW, gx0, gdx = 1000.0, ax + 120, 330.0
    sc = add(Scooter(gx0, ay + 520, SCW, ta + 0.15, roll_t=t_ch - 0.1, dur=1.2, dx=gdx, tag=F.SCOOTER_TAG, tag_t=t_rent))
    seat = (gx0 + gdx - 0.24 * SCW, ay + 520 - 0.49 * SCW)
    add(Rule((ax - 800, ay + 210), (seat[0] - 40, seat[1] + 20), t_veh - 0.15, dur=0.45, width=7, rgb=ACCENT, dash=(18, 14),
             sfx=True))
    add(LitTxt(F.CHAUFFEUR_S, ax - 700, ay + 330, 96, ta, t_veh, rgb=ACCENT_DEEP, dim_rgb=PAPER, align="left", track=0.0,
               font="hand"))
    add(LitTxt(F.SCOOTER_S, ax + 1760, ay + 640, 92, ta, t_vespa, rgb=INK, dim_rgb=DIMTXT, align="right", track=0.04))
    add(LitTxt(F.SCOOTER_SUB_S, ax + 1760, ay + 728, 76, ta, t_veh, rgb=MUTE, dim_rgb=DIMTXT, align="right", track=0.04))
    ctx.hop(2, 0, L(18) + 1.0)
    ctx.tags.append((t_blr, F.BLR_YEAR_S))
    add(Ping(*ctx.dock(2, 0), t_blr + 0.05, r=200))
    hold(L(18) + 0.5, E(18) - 0.05, ax, ay, light=(ax + 500, ay - 500))
    frame(L(19) + 0.25, ax - 20, ay + 6, zoom=0.895, strength=0.24, light=(ax - 1200, ay + 250))
    frame(E(19) - 0.05, ax - 25, ay + 8, zoom=0.90, strength=0.24, light=(ax - 1100, ay + 300))
    frame(t_ch + 0.4, ax - 30, ay + 10, zoom=0.90, strength=0.24, light=(ax + 300, ay + 250))
    frame(E(20) - 0.05, ax - 40, ay + 12, zoom=0.905, strength=0.24, light=(ax + 600, ay + 300))

    # ================================================================ B  three founders in the US; advances: lines 21-23
    bx, by = ctx.st(2, 1)
    tb = L(21) - 0.7
    t_us = W(21, "United")
    CX0, CY0, CW, CH = bx - 560, by - 540, 2320, 1270            # the US card (left, top, w, h)
    add(_Card(CX0 + CW / 2, CY0 + CH / 2, CW, CH, tb))
    add(Txt(F.US_HEAD_S, CX0 + 90, CY0 + 140, 96, tb, rgb=INK, align="left", track=0.06))
    add(LitTxt(F.US_DECADE_S, CX0 + CW - 90, CY0 + 150, 110, tb, W(22, "decade"), rgb=ACCENT_DEEP, dim_rgb=PAPER,
               align="right", track=0.0, font="fig"))
    rx0, YP = bx - 60, 140.0                                     # the ruler: 1981 at rx0, one tick a year
    ry = CY0 + 270
    yrs = range(F.US_AXIS[0], F.US_AXIS[1] + 1)
    add(Rule((rx0, ry), (rx0 + YP * (len(yrs) - 1), ry), tb, dur=0.01, width=6, rgb=(120, 110, 96)))
    for k, yr in enumerate(yrs):
        xk = rx0 + YP * k
        add(Rule((xk, ry - 22), (xk, ry + 22), tb, dur=0.01, width=5, rgb=(120, 110, 96)))
        add(Txt("'" + str(yr)[2:], xk, ry - 44, 70, tb, rgb=MUTE, track=0.0))
    tag(F.UNIT_YEAR, CX0 + CW - 90, by + 530, tb + 0.2, size=76, align="right")
    note(F.SRC_F1, CX0 + 90, by + 700, tb, size=76, align="left")
    rows_y = [by - 110, by + 150, by + 410]
    names = [("Nilekani", "marketing", "nineteen"), ("Dinesh", "projects", None), ("Shibulal", "projects", None)]
    targets = []
    t_dec = W(22, "decade")
    for k, ((nm, role, a, b_), (wn, wr, wy)) in enumerate(zip(F.US_ROWS, names)):
        yk = rows_y[k]
        t_nm = W(22, wn)
        t_rl = W(22, wr)
        n_y = b_ - a
        add(TabStrip(rx0, yk + 20, n_y, YP, 110, tb, t_nm - 0.05, dur=0.6 + 0.04 * n_y, labels=[""] * n_y,
                     lit_t=(W(22, wy) if wy else t_dec)))
        add(LitTxt(nm, rx0, yk - 70, 80, tb, t_nm, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
        add(LitTxt("· " + role, rx0 + tw(nm, 80) + 30, yk - 70, 76, tb, t_rl, rgb=MUTE, dim_rgb=DIMTXT, align="left",
                   track=0.04))
        t_end = W(22, wy) if wy else t_dec
        add(LitTxt(F.US_END_S[k], rx0 + YP * n_y + 30, yk + 50, 84, tb, t_end, rgb=ACCENT_DEEP, dim_rgb=PAPER,
                   align="left", track=0.04))
        targets.append((rx0 - 280, yk - 5, 1.0))
    t_back = E(23) - 0.55
    ctx.chain_away.append((t_us - 0.15, t_back, [4, 5, 6], targets, 0.9))
    # left column: the receipt pad (the advance tears off) and his words (Computerworld, 2006)
    t_adv = W(23, "advances")
    add(ReceiptPad(bx - 1290, by - 175, 900, 470, tb + 0.1, t_adv - 0.05, F.ADV_SLIP_HEAD, F.ADV_SLIP_BIG, F.ADV_SLIP_SUB,
                   "", lit_t=t_adv - 0.05, dx=170.0, dy=-20.0, big_size=110))
    qlines = ["\u201cWe collected advances from", "our customers, and that is", "how we managed\u201d", "\u2014 N. R. Narayana Murthy"]
    assert " ".join(qlines[:3]).strip("\u201c\u201d") == F.ADV_QUOTE
    add(PhrasePage(bx - 1250, by + 415, 1040, 700, tb + 0.15, qlines, size=70, header="COMPUTERWORLD · 1 AUG 2006",
                   footer="RECREATION", hi=[(0, "advances from", t_adv), (1, "our customers", t_adv + 0.25)],
                   at=0, rows=5, hsize=66))
    ctx.hop(2, 1, L(21) + 0.35)
    hold(L(21) + 0.45, E(21) - 0.05, bx, by, light=(bx - 900, by - 300))
    frame(W(22, "Nilekani") + 0.1, bx - 15, by + 4, zoom=0.895, strength=0.24, light=(bx + 600, by - 50))
    frame(E(22) - 0.05, bx - 25, by + 8, zoom=0.90, strength=0.24, light=(bx + 700, by + 250))
    frame(t_adv - 0.3, bx - 30, by + 10, zoom=0.90, strength=0.24, light=(bx - 1200, by + 150))
    frame(E(23) - 0.05, bx - 40, by + 12, zoom=0.905, strength=0.24, light=(bx - 1100, by + 250))

    # ================================================================ C  the licence years on ONE month scale: lines 24-26
    cx, cy = ctx.st(2, 2)
    tc = L(24) - 0.7
    add(Txt(F.WAIT_HEAD_S, cx - 700, cy - 640, 96, tc, rgb=MUTE, align="left", track=0.07))
    tag(F.UNIT_TAB, cx + 1760, cy - 720, tc + 0.2, size=84, align="right")
    TW, SX = 112.0, cx - 1060
    ys = [cy - 190, cy + 185, cy + 540]
    add(RotaryPhone(cx - 1400, ys[0] + 10, 380, tc))
    add(Crate(cx - 1400, ys[1] + 10, 470, 330, tc + 0.05))
    add(Banknote(cx - 1400, ys[2] + 10, 430, 220, tc + 0.1, rot=-4))
    t_tel, t_year = W(24, "telephone"), W(24, "year")
    t_lic, t_imp, t_two = W(25, "licence"), W(25, "import"), W(25, "two")
    t_for, t_abt, t_15 = W(26, "foreign"), W(26, "about"), W(26, "fifteen")
    pulls = [(t_tel, 0.95, t_year, t_tel), (t_imp - 0.1, 1.0, t_two, t_lic), (t_abt - 0.1, 0.3, t_15, t_for)]
    for k, ((label, months, val), (tp, dur, tv, tl)) in enumerate(zip(F.WAITS, pulls)):
        yk = ys[k]
        add(TabStrip(SX, yk + 30, months, TW, 130, tc, tp, dur=dur, lit_t=tv, size=66))
        add(LitTxt(label, SX, yk - 80, 80, tc, tl, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
        if k < 2:
            add(LitTxt(val, SX + months * TW, yk - 80, 120, tv - 0.02, tv, rgb=ACCENT_DEEP, dim_rgb=PAPER, align="right",
                       track=0.0, font="fig"))
        else:
            add(LitTxt(val, SX + 140, yk + 75, 120, tv - 0.02, tv, rgb=ACCENT_DEEP, dim_rgb=PAPER, align="left", track=0.0,
                       font="fig"))
            add(LitTxt(F.PARA_S, SX + 140 + tw(val, 120, "fig", 0.0) + 40, yk + 70, 76, tv - 0.02, tv, rgb=MUTE,
                       dim_rgb=PAPER, align="left", track=0.06))
    note("N. R. NARAYANA MURTHY · WHARTON TALK", cx + 1760, cy + 410, tc, size=76, align="right")
    note("20 MAY 2001 · A YEAR, TWO YEARS: HIS WORDS", cx + 1760, cy + 500, tc, size=76, align="right")
    ctx.hop(2, 2, L(24) + 0.9, dur=1.0)
    hold(L(24) + 0.45, E(24) - 0.05, cx, cy, light=(cx - 600, cy - 250))
    frame(t_lic + 0.2, cx - 15, cy + 6, zoom=0.90, strength=0.24, light=(cx + 200, cy + 150))
    frame(t_for + 0.1, cx - 25, cy + 10, zoom=0.90, strength=0.24, light=(cx - 500, cy + 450))
    frame(E(26) - 0.05, cx - 35, cy + 12, zoom=0.905, strength=0.24, light=(cx - 200, cy + 300))

    # ================================================================ D  "interminable and frustrating", "floundering": 27-28
    dx_, dy_ = ctx.st(2, 3)
    td = L(27) - 0.7
    add(Txt(F.TEN_LABEL_S, dx_ + 1700, dy_ - 735, 76, td, rgb=MUTE, align="right", track=0.06))
    add(TabStrip(dx_ - 600, dy_ - 615, 10, 230, 130, td, td + 0.05, dur=0.01, labels=F.TEN_TABS,
                 lit_seq=(W(27, "ten") - 0.05, 0.05), size=70))
    lines = ["Thus, the first ten years of our marathon seemed", "interminable and frustrating.",
             "Although we managed to keep our heads above water,", "we were floundering."]
    assert " ".join(lines[:2]) == F.MURTHY_TEN_YEARS[0] and " ".join(lines[2:]) == F.MURTHY_TEN_YEARS[1]
    PX, PY = dx_ - 100, dy_ + 170
    add(PhrasePage(PX, PY, 3200, 1100, td, lines, size=80, header=F.TEN_HEAD, footer=F.TEN_FOOT,
                   hi=[(1, "interminable and frustrating", W(27, "interminable") - 0.05),
                       (3, "floundering", W(28, "floundering") - 0.05)], at=1, rows=9))
    ctx.hop(2, 3, L(27) + 0.35)
    frame(L(27) + 0.45, dx_, dy_, zoom=0.885, strength=0.24, light=(dx_ + 500, dy_ - 400))
    frame(W(27, "years") + 0.25, dx_ - 10, dy_ + 4, zoom=0.895, strength=0.24, light=(dx_ + 400, dy_ - 300))
    ctx.cam(W(27, "interminable") + 0.35, PX - 120, PY - 25, 1.24, 0.0, radius=1900, strength=0.18)
    ctx.cam(E(28) - 0.05, PX - 110, PY - 20, 1.27, 0.0, radius=1900, strength=0.18)

    # ================================================================ E  1990: an outside offer; Forbes India; NOT SOLD: 29-33
    ex, ey = ctx.st(2, 4)
    te = L(29) - 0.7
    t_90, t_ready, t_mil = W(29, "nineteen"), W(29, "ready"), W(30, "million")
    EX, EY, EW, EH = ex - 900, ey + 300, 1400, 820
    env_lines = [(F.OFFER_YEAR_S, 130, "fig", INK), ("FROM " + F.OFFER_WHO_S, 76, "cond", INK)]
    add(OfferEnvelope(EX, EY, EW, EH, te, t_ready, part="back"))
    add(OfferEnvelope(EX, EY, EW, EH, te, t_ready, part="front", lines=env_lines, lit_t=t_90, text_y=0.10))
    FW_, FH_ = 2250.0, 400.0
    fx1, fy1 = ex + 330, ey - 330
    letter, title, front, foot = F.FLAP_A
    t_slide = t_ready + 0.45
    fl = add(SlideFlap(EX, EY + 40, FW_, FH_, te, t_slide + 0.3, letter, title, front, foot, size=84,
                       under=[(F.OFFER_S, 120, "fig", ACCENT_DEEP)], open_t=t_mil - 0.05, open_to=0.62 * math.pi,
                       keys=[(t_slide, 0.0, 0.0), (t_slide + 0.45, 0.0, -560.0), (t_slide + 0.95, fx1 - EX, fy1 - EY - 40)],
                       skeys=[(t_slide + 0.40, 0.55), (t_slide + 0.95, 1.0)]))     # folded inside, it opens out
    rlx, rly = fx1 - FW_ / 2 + FH_ * 0.40, fy1
    add(Ring(rlx, rly, FH_ * 0.33, W(30, "dollars"), width=12, rgb=ACCENT, dur=0.35, z=40))
    t_fb = W(31, "Forbes")
    add(LitTxt(F.SRC_FI09, ex + 1700, ey - 30, 80, te, t_fb, rgb=INK, dim_rgb=DIMTXT, align="right", track=0.05))
    plates_t = [W(31, "sell"), W(32, "buy"), W(32, "money")]
    for k, (row, tl) in enumerate(zip(F.FI09_ROWS, plates_t)):
        add(Plate(ex + 950, ey + 112 + k * 205, 1500, 150, te + 0.05 * k, tl, row, size=80, edge=True))
    note(F.FI09_NOTE, ex + 1700, ey + 690, te, size=76, align="right")
    t_not = W(33, "not")
    add(InkStamp(F.NOT_SOLD_S, EX, EY - 290, 170, t_not - 0.02, rot=-7))
    add(Ping(*ctx.dock(2, 4), t_not + 0.05, r=240))
    ctx.tags.append((t_90 + 0.05, F.OFFER_YEAR_S))
    ctx.hop(2, 4, L(29) + 0.35)
    hold(L(29) + 0.45, t_ready - 0.05, ex, ey, light=(ex - 900, ey + 250))
    # push in on the card as its flap opens (the envelope's printed lines stay wholly under the caption mask)
    ctx.cam(t_mil - 0.3, ex + 460, ey - 395, 1.28, 0.0, radius=1500, strength=0.18)
    ctx.cam(E(30) + 0.25, ex + 455, ey - 397, 1.30, 0.0, radius=1500, strength=0.18)
    frame(t_fb + 0.3, ex - 10, ey + 6, zoom=0.895, strength=0.24, light=(ex + 900, ey + 300))
    frame(E(32) - 0.05, ex - 25, ey + 10, zoom=0.90, strength=0.24, light=(ex + 800, ey + 400))
    frame(E(33) - 0.05, ex - 30, ey + 12, zoom=0.905, strength=0.24, light=(ex - 700, ey))

    # ================================================================ F  a year on: 1990 -> 1991; next: line 34
    fx, fy = ctx.st(2, 5)
    tf = L(34) - 0.8
    t_later = W(34, "later")
    add(TearCalendar(fx - 700, fy + 120, 1050, 1000, tf, t_later - 0.05, str(F.CAL_FROM), str(F.CAL_TO)))
    add(LitTxt(F.YEAR_ON_S, fx + 100, fy - 60, 170, tf, t_later + 0.1, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.0,
               font="fig"))
    add(LitTxt(F.NEXT_2, fx + 100, fy + 160, 96, tf, t_later + 0.35, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left",
               track=0.05))                                      # (line 34 is 1.6 s: lit early enough to be read)
    ctx.hop(2, 5, L(34) + 0.35)
    frame(L(34) + 0.45, fx, fy, zoom=0.89, strength=0.24, light=(fx - 500, fy))
    frame(E(34) - 0.15, fx - 12, fy + 4, zoom=0.90, strength=0.24, light=(fx - 200, fy))
    add(Arrow((fx - 1850, fy - 560), (fx - 2650, fy - 560), E(34) - 0.05, dur=0.35, width=18, head=60, rgb=ACCENT))
    add(Veil(ctx.board, fx - 2700, fy - 1050, fx + 2700, fy + 1050, E(34) + 0.25, strength=0.30))


class _Card(__import__("engine").Item):
    """a plain piece of cream card lying on the panel (a backing for a block), rising in at t_in"""
    z = 22

    def __init__(self, x, y, w, h, t_in, t_out=None):
        super().__init__(t_in, t_out, None, False)
        import skia
        self.R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)

    def bounds(self, res):
        return self.R.makeOutset(200, 200)

    def draw(self, c, res, t):
        from engine import ramp
        from items import draw_card
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a > 0:
            draw_card(c, self.R, a)
