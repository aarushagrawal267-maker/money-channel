"""Chapter 6  VI · WHAT WAS LEFT  (lines 77-98: 2014 to today, then what to take from it).  Reach 6 (y = 21,000), flowing
RIGHT -> LEFT: stations 6A..6F at x = 27,000, 21,600 ... 0 (ctx.st(6, k), k = 0..5 in visiting order), each a pale pine
raft. Pays off 1F's network (6A) and OPEN QUESTION B (6C); 2F's tally stick gets its second notch (6E); 4D's memo page
returns with its own hindsight sentence (6F). Facts only, plain: Apple, Microsoft, HMD, Alcatel-Lucent, Bell Labs in plain
type (no logos); Apple's terms not public; the Chennai factory is never claimed to be the old phone plant; the lessons are
general, with their limits; FOR EDUCATION ONLY · NOT FINANCIAL ADVICE on screen where the lessons and the end appear.

Stations:
    A k=0  line 77      1F's GENERIC network sketch returns, the same drawing at the same scale (two phones, three masts),
                        its links drawing on on "call"; 1 JUL 1991 (on "first") · FIRST CALL ON GSM · NOKIA PHONE ·
                        NOKIA-BUILT NETWORK · THE NETWORK OF CHAPTER I; right, 5F's three planks again (LEFT AFTER THE SALE
                        · 2014): NOKIA NETWORKS lit on "kept" and KEPT stencil-sprayed in violet (5A's KEPT)
    B k=1  lines 78-80  three arrivals, three pictures: 15 APR 2015 (on "twenty fifteen") · ALCATEL-LUCENT · €15.6 BILLION
                        (violet, on "fifteen point six") · ALL-SHARE DEAL (a fan of generic share certificates, a violet
                        seal pressed on "shares": ILLUSTRATION) · COMPLETED JAN 2016; BELL LABS (on "Bell Labs") · a
                        transistor's circuit symbol inked violet on "transistor" · 1947 (lands on "transistor") · 10 NOBEL
                        PRIZES · NOKIA SAYS; FROM 2016 (on "twenty sixteen") · a GENERIC phone with a paper NAME TAG (NOKIA,
                        plain type, printed on "Nokia name") · HMD (plain, on "HMD") · NOKIA-BRANDED PHONES · UNDER LICENCE
                        (on "licence") · EXCLUSIVE TO MAR 2026 · NOKIA 20-F 2025
    C k=2  lines 81-83  NOKIA TECHNOLOGIES (5F's third plank's name): 26,000+ (violet, on "twenty-six") PATENT FAMILIES as 26
                        log ends hammered one by one with a violet TIMBER MARK (the owner's mark: ONE MARKED LOG = 1,000
                        FAMILIES); right, 250+ (on "two hundred") LICENSEES: 250 paper licence tags inked from "two hundred"
                        to "companies" (ONE TAG = ONE LICENSEE), one pulled out: APPLE (plain type, lit on "Apple"); line 83:
                        1B's ring B returns and closes as 4E's ring A did: OPEN QUESTION B · ANSWERED · WHY DOES APPLE PAY
                        NOKIA TODAY? · SETTLEMENT 14 JUN 2011 · ONE-TIME PAYMENT + ONGOING ROYALTIES · AMOUNTS NOT PUBLIC
    D k=3  lines 84-86  NET SALES on one scale (ONE LOG = €1 BILLION, said on screen; NOT ADJUSTED FOR INFLATION): 2007 · THE
                        PHONE UNIT ALONE €37.7B (chapter III's figure) and 2025 · ALL OF NOKIA, 19.9 logs filling on
                        "nineteen point nine": €19.9 BILLION (violet); right, three generic masts whose arcs light: 4.4
                        BILLION+ (on "four point four") MOBILE SUBSCRIPTIONS · ON NOKIA NETWORKS · NOKIA SAYS; bottom left,
                        78 small figures (ONE FIGURE = 1,000 PEOPLE, 13 x 6) lit on "seventy-eight" (≈ 78,000), 18.3 of them
                        violet on "Eighteen" (18,300 IN INDIA), ≈ 1 IN 4 · COMPUTED on "one in four"; bottom right, NOKIA
                        FACTORY · 2025: CHENNAI (on "Chennai") · BASE STATIONS (on "base stations") · RADIO CONTROLLERS,
                        TRANSMISSION · 15,500 m² · LARGEST SITE NOKIA OWNS (20-F 2025, by floor area) and a generic mast;
                        no claim about which building it is
    E k=4  lines 87-94  THE SELL-OFFS: 2F's tally stick, its first notch cut (1ST · 1989-1996 · 9 BUSINESSES), its pencilled
                        second notch CUT violet on "Twice" (2ND · 2013-2014 · THE PHONES); WHAT TO TAKE FROM IT (on "take"):
                        five lesson planks nailed down on "First" ... "And for investors" (each re-worded: no plank repeats
                        3 spoken words), a violet numeral each, a small sub naming the chapter that showed it; line 94: 4F's
                        share-price bars, small (€28.60 → €1.33, −95% on "protect", Q4 2007 HIGH → Q3 2012 LOW, PAST
                        PRICES · NOT A FORECAST) beside 1A's ten phones, four lit on "four" (4 IN 10 · PHONES · Q4 2007);
                        FOR EDUCATION ONLY · NOT FINANCIAL ADVICE under the lessons
    F k=5  lines 95-98  HINDSIGHT: 4D's memo page again (NOKIA · CEO'S MEMO TO STAFF; RECREATION · ONLY THE MEMO'S OWN WORDS /
                        MEMO TEXT AS PUBLISHED BY ENGADGET · 8 FEB 2011) with its own hindsight sentence highlighted on its
                        words across lines 95-96; right, SURVIVORSHIP BIAS (on "survivorship") as a picture: a patch of water
                        with 24 small rafts, all but one sinking dark on "one famous story", the one left ringed violet (ONE
                        STORY TOLD · MANY NEVER TOLD · ILLUSTRATION); line 98: PAST RESULTS · NO PREDICTION and NOT A
                        RECOMMENDATION (re-worded) and F.DISCLAIMER on two rows; the violet arrow out LEFT; the last key at
                        E(98) - 0.15 (the finale owns the turn onto U6)
Every number comes from ctx.F (facts.py, the stage-4 block). Nothing here is added after E(98) + 0.4.
"""
import os

import kit
from kit import Txt

from items import (ACCENT, ACCENT_DEEP, ACCENT_LT, DIMTXT, GHOST, INK, MUTE, Arrow, DocPage, LessonPlank, LitTxt,
                   LogBoom, MarkedLogs, MastRow, NetSketch, People, PhoneRow, Pins, Plank, RaftField, Ring, Rule,
                   ShareCerts, Spray, Tally, TagField, TagPhone, Ticket, Transistor, VBars, Veil, wrap_words)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note = ctx.add, ctx.frame, ctx.head, ctx.note
    board = ctx.board
    SW, SH = ctx.SW, ctx.SH
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731
    SPIN = dict(spin_rgb=DIMTXT, accent=(160, 140, 108))
    warn = os.environ.get("L033_WARN")

    def fits(s_, size, maxw, font="cond", track=0.04):
        w_ = tw(s_, size, font, track)
        if warn and w_ > maxw:
            print(f"ch06 WIDTH {s_!r} {w_:.0f} > {maxw:.0f}")
        return w_

    def Land(*a, **k):
        return add(ctx.Land(*a, **k))

    # ================================================================ A  1F's network returns: KEPT: line 77
    ax, ay = ctx.st(6, 0)
    t_lay = L(77) - 0.6
    t_net, t_first, t_gsm, t_call, t_kept = W(77, "network"), W(77, "first"), W(77, "G S M"), W(77, "call"), W(77, "kept")
    lx = ax - 1760
    Land(lx, ay - 460, 250, 1991, t_first - 0.05, fmt=lambda v: F.NET6_DATE_S, rgb=INK, font="sten", align="left",
         spin_from=t_lay, **SPIN)
    add(LitTxt(F.NET6_WHAT_S, lx, ay - 320, 116, t_lay, t_gsm, rgb=ACCENT_DEEP, align="left", track=0.04))
    add(LitTxt(F.NET6_SUB_S, lx, ay - 225, 84, t_lay, t_gsm + 0.15, rgb=MUTE, align="left", track=0.05))
    add(NetSketch(ax - 820, ay + 520, 1860, t_lay, t_call - 0.1, masts=3, s=1.30))         # 1F's drawing, again
    note(F.NET6_REF_S, lx, ay + 700, t_lay, size=80, align="left")
    rx = ax + 230
    head(F.LEFT6_HEAD_S, rx, ay - 650, t_lay, size=92, align="left")
    pw6 = 1300
    for j, nm in enumerate(F.LEFT_PLANKS_S):                                             # 5F's three planks
        add(Plank(rx + pw6 / 2, ay - 450 + j * 250, pw6, 215, t_lay, nm, lit_t=(t_kept - 0.05 if j == 0 else 1e9),
                  size=104, sfx=(j == 0)))
    add(Spray(F.KEPT6_S, rx + 200, ay + 530, 300, t_kept + 0.05, rot=-4, align="left", dur=0.35))
    frame(L(77) + 0.45, ax - 5, ay + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.22, radius=3300, light=(ax - 820, ay))
    frame(t_call + 0.2, ax - 2, ay + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.24, radius=3200, light=(ax - 700, ay + 250))
    frame(t_kept + 0.05, ax + 2, ay, SW, SH, zoom=0.90, rot=0.01, strength=0.24, radius=3200, light=(rx + 650, ay + 100))
    frame(E(77) - 0.15, ax + 4, ay - 1, SW, SH, zoom=0.902, rot=0.02, strength=0.24, radius=3200, light=(rx + 650, ay + 200))

    # ================================================================ B  Alcatel-Lucent, Bell Labs, HMD: lines 78-80
    bx, by = ctx.st(6, 1)
    t_lay = L(78) - 0.6
    t_15, t_alu, t_156, t_sh = W(78, "twenty fifteen"), W(78, "Alcatel-Lucent"), W(78, "fifteen point six"), W(78, "shares")
    t_bell, t_tr, t_inv = W(79, "Bell Labs"), W(79, "transistor"), W(79, "invented")
    t_16, t_ph, t_name, t_hmd, t_lic = (W(80, "twenty sixteen"), W(80, "phones"), W(80, "Nokia name"), W(80, "HMD"),
                                        W(80, "licence"))
    c1, c2, c3 = bx - 1760, bx - 450, bx + 760
    Land(c1, by - 470, 210, 2015, t_15 - 0.05, fmt=lambda v: F.ALU_DATE_S, rgb=INK, font="sten", align="left",
         spin_from=t_lay, **SPIN)
    add(LitTxt(F.ALU_NAME_S, c1, by - 335, 116, t_lay, t_alu, align="left", track=0.04))
    Land(c1, by - 120, 200, 15.6, t_156 - 0.05, fmt=lambda v: F.ALU_FIG_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    add(LitTxt(F.ALU_HOW_S, c1, by - 10, 100, t_lay, t_sh, align="left", track=0.04))
    add(ShareCerts(c1 + 470, by + 300, 560, t_lay, t_sh + 0.1))
    note(F.ALU_CERT_S, c1, by + 610, t_lay, size=80, align="left")
    note(F.ALU_DONE_S, c1, by + 695, t_lay, size=80, align="left")
    fits(F.ALU_CERT_S, 80, c2 - c1 - 90, track=0.05)
    add(LitTxt(F.BELL_NAME_S, c2, by - 470, 150, t_lay, t_bell, align="left", track=0.04))
    note(F.BELL_VIA_S, c2, by - 375, t_lay, size=80, align="left")
    add(Transistor(c2 + 360, by + 40, 175, t_lay, t_tr - 0.05))
    Land(c2 + 650, by + 20, 220, 1947, t_tr - 0.05, fmt=lambda v: F.BELL_YEAR_S, rgb=ACCENT_DEEP, font="sten",
         align="left", spin_from=t_lay, **SPIN)
    note(F.BELL_SYM_S, c2 + 655, by + 120, t_lay, size=80, align="left")
    add(LitTxt(F.BELL_WHAT_S, c2, by + 470, 110, t_lay, t_tr, align="left", track=0.04))
    nob1, nob2 = F.BELL_NOBEL_S.split(" · ")                                              # "10 NOBEL PRIZES" · "NOKIA SAYS"
    add(Txt(nob1, c2, by + 585, 88, t_inv + 0.3, rgb=INK, align="left", track=0.04))     # appears (never laid out early)
    note(nob2 + " · " + F.BELL_SRC_S.split(" · ")[0], c2, by + 680, t_inv + 0.4, size=80, align="left")
    Land(c3, by - 470, 210, 2016, t_16 - 0.05, fmt=lambda v: F.HMD_YEAR_S, rgb=INK, font="sten", align="left",
         spin_from=t_lay, **SPIN)
    add(TagPhone(c3 + 150, by - 115, 360, t_lay, t_ph, t_name, F.HMD_TAG_S, size=84))
    note(F.HMD_GEN_S, c3, by + 140, t_lay, size=80, align="left")
    add(LitTxt(F.HMD_NAME_S, c3, by + 330, 200, t_lay, t_hmd, align="left", track=0.03, font="fig"))
    add(LitTxt(F.HMD_WHAT_S, c3, by + 445, 90, t_lay, t_hmd + 0.1, align="left", track=0.04))
    add(LitTxt(F.HMD_HOW_S, c3, by + 555, 100, t_lay, t_lic, rgb=ACCENT_DEEP, align="left", track=0.04))
    note(F.HMD_TERMS_S, c3, by + 650, t_lay, size=80, align="left")
    note(F.HMD_SRC_S, c3, by + 732, t_lay, size=80, align="left")
    frame(L(78) + 0.45, bx - 6, by + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(c1 + 600, by - 100))
    frame(t_156 + 0.2, bx - 3, by + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.25, radius=3200, light=(c1 + 600, by + 100))
    frame(t_bell + 0.2, bx, by + 1, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3200, light=(c2 + 500, by))
    frame(t_16 + 0.2, bx + 3, by, SW, SH, zoom=0.903, rot=0.01, strength=0.25, radius=3200, light=(c3 + 500, by))
    frame(t_hmd + 0.2, bx + 5, by - 1, SW, SH, zoom=0.906, rot=0.02, strength=0.25, radius=3200, light=(c3 + 500, by + 250))
    frame(E(80) - 0.15, bx + 7, by - 2, SW, SH, zoom=0.908, rot=0.03, strength=0.25, radius=3200, light=(c3 + 500, by + 250))

    # ================================================================ C  patents, licensees; OPEN QUESTION B answered: 81-83
    cx, cy = ctx.st(6, 2)
    t_lay = L(81) - 0.6
    t_pat, t_more, t_26, t_pf = W(81, "patents"), W(81, "more than"), W(81, "twenty-six"), W(81, "patent families")
    t_250, t_comp, t_lic2, t_apple = W(82, "two hundred"), W(82, "companies"), W(82, "license them"), W(82, "Apple")
    t_so, t_iph, t_pays, t_inv2 = W(83, "So"), W(83, "iPhone"), W(83, "pays"), W(83, "inventions")
    lx = cx - 1760
    head(F.PAT_HEAD_S.split(" · ")[0], lx, cy - 650, t_lay, size=92, align="left")
    Land(lx, cy - 400, 290, 26000, t_26 - 0.05, fmt=lambda v: F.PAT_FIG_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    add(LitTxt(F.PAT_LABEL_S, lx, cy - 270, 116, t_lay, t_pf, align="left", track=0.04))
    ml = add(MarkedLogs(lx + 75, cy - 60, F.PAT_N, 9, 126, 170, t_lay, t_more, t_26 - 0.05))
    note(F.PAT_UNIT_S, lx, cy + 440, t_lay, size=80, align="left")
    note(F.PAT_SRC_S + " · BOTH FIGURES", lx, cy + 525, t_lay, size=80, align="left")
    rx = cx + 40
    Land(rx, cy - 470, 250, 250, t_250 - 0.05, fmt=lambda v: F.LIC_FIG_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    add(LitTxt(F.LIC_LABEL_S, rx + tw(F.LIC_FIG_S, 250, "fig", 0.03) + 60, cy - 470, 116, t_lay, t_lic2, align="left",
               track=0.04))
    pick = 242
    tf = add(TagField(rx, cy - 400, F.LIC_N, 25, 54, 25, 10, t_lay, t_250 - 0.05, t_comp + 0.35, pick=pick))
    note(F.LIC_UNIT_S, rx, cy - 0, t_lay, size=80, align="left")
    px_, py_ = tf.pos(pick)
    tkx, tky = rx + 1360, cy + 40
    add(Rule((px_, py_ + 12), (tkx - 150, tky - 40), t_lay, dur=0.01, width=5, rgb=GHOST, dash=(16, 12)))
    add(Ticket(tkx, tky, 470, 150, t_lay, t_apple - 0.05, F.LIC_APPLE_S, size=96, rot=-3, sfx=True))
    ay_ = cy + 255
    add(Ring(rx + 66, ay_ - 34, 66, t_so - 0.05, width=10, dur=0.35, rgb=ACCENT))
    Land(rx + 66, ay_ + 2, 96, 0, t_so - 0.1, fmt=lambda v: "B", rgb=ACCENT_DEEP, font="sten")
    fits(F.LOOP_B_ANS_S[0], 104, cx + 1780 - rx - 170)
    add(LitTxt(F.LOOP_B_ANS_S[0], rx + 170, ay_, 104, t_lay, t_so, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left",
               track=0.04))
    add(LitTxt(F.LOOP_B_ANS_S[1], rx, ay_ + 115, 92, t_lay, t_iph, align="left", track=0.02))
    add(LitTxt(F.SETTLE_S[0].split(": ")[0], rx, ay_ + 230, 88, t_lay, t_pays, align="left", track=0.04))
    add(LitTxt(F.SETTLE_S[0].split(": ")[1], rx, ay_ + 325, 80, t_lay, t_pays + 0.15, rgb=MUTE, align="left", track=0.05))
    add(LitTxt(F.SETTLE_S[1], rx, ay_ + 410, 80, t_lay, t_inv2, rgb=MUTE, align="left", track=0.05))
    frame(L(81) + 0.45, cx - 5, cy + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(lx + 700, cy - 200))
    frame(t_26 + 0.2, cx - 2, cy + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(lx + 700, cy))
    frame(t_250 + 0.2, cx + 1, cy, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3200, light=(rx + 800, cy - 250))
    frame(t_apple + 0.2, cx + 3, cy - 1, SW, SH, zoom=0.903, rot=0.01, strength=0.25, radius=3200, light=(tkx - 200, cy))
    frame(t_so + 0.3, cx + 5, cy - 2, SW, SH, zoom=0.906, rot=0.02, strength=0.26, radius=3200, light=(rx + 800, ay_ + 150))
    frame(E(83) - 0.15, cx + 7, cy - 3, SW, SH, zoom=0.908, rot=0.03, strength=0.26, radius=3200, light=(rx + 800, ay_ + 150))

    # ================================================================ D  Nokia today: sales, networks, people, Chennai: 84-86
    dx, dy = ctx.st(6, 3)
    t_lay = L(84) - 0.6
    t_25, t_199, t_supp, t_44, t_subs = (W(84, "twenty twenty-five"), W(84, "nineteen point nine"), W(84, "support"),
                                         W(84, "four point four"), W(84, "mobile subscriptions"))
    t_78, t_183, t_ind, t_one = W(85, "seventy-eight"), W(85, "Eighteen"), W(85, "India"), W(85, "one in four")
    t_fac, t_chn, t_base = W(86, "factory"), W(86, "Chennai"), W(86, "base stations")
    lx = dx - 1760
    head(F.FY_HEAD_S, lx, dy - 650, t_lay, size=90, align="left")
    PITCH, D_, LEN, BG = 29.0, 25.0, 150.0, 22.0
    add(Txt(F.FY07_ROW_S, lx, dy - 562, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    b07 = add(LogBoom(lx, dy - 450, F.LOGS_DS07_SALES, t_lay, fill_t=t_lay, fill_dur=0.0, pitch=PITCH, d=D_, length=LEN,
                      bgap=BG, sfx=False))
    add(Txt(F.FY07_S, b07.x_at(37) + D_ + 50, dy - 423, 92, t_lay, rgb=MUTE, align="left", track=0.04))
    Land(lx, dy - 306, 84, 2025, t_25 - 0.05, fmt=lambda v: F.FY25_ROW_S, rgb=INK, font="cond", align="left",
         spin_from=t_lay, track=0.05, **SPIN)
    b25 = add(LogBoom(lx, dy - 200, F.LOGS_FY25, t_lay, fill_t=t_199 - 0.1, fill_dur=0.3, pitch=PITCH, d=D_, length=LEN,
                      bgap=BG, faint=0.2))
    Land(b25.x_at(19) + D_ + 60, dy - 145, 170, 19.9, t_199 - 0.05, fmt=lambda v: F.FY25_FIG_S, rgb=ACCENT_DEEP, font="fig",
         align="left", spin_from=t_lay, **SPIN)
    note(F.FY_NOTE_S.split(" · ")[0] + " · " + F.FY_NOTE_S.split(" · ")[1], lx, dy - 50, t_lay, size=80, align="left")
    rx = dx + 300
    add(MastRow(rx + 640, dy - 430, 3, 360, 0.90, t_lay, t_supp))
    Land(rx, dy - 262, 200, 4.4, t_44 - 0.05, fmt=lambda v: F.SUBS_FIG_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    add(LitTxt("MOBILE SUBSCRIPTIONS", rx, dy - 160, 96, t_lay, t_subs, align="left", track=0.04))
    note(F.SUBS_LABEL_S.replace("SUBSCRIPTIONS ", "") + " · " + F.SUBS_SRC_S.split(" · ")[0], rx, dy - 75, t_lay, size=80,
         align="left")
    head(F.STAFF6_HEAD_S, lx, dy + 78, t_lay, size=88, align="left")
    ps, pg_, cols = 76, 13, 13
    add(People(lx, dy + 112, F.STAFF6_N, cols, ps, pg_, t_lay, steps=[(t_78 - 0.05, F.STAFF6_N)], each=0.006))
    add(People(lx, dy + 112, F.INDIA6_N, cols, ps, pg_, t_lay, steps=[(t_183 - 0.05, F.INDIA6_N)], each=0.03,
               rgb=ACCENT_DEEP, pale=0.0, sfx=False))
    gx_ = lx + 880
    Land(gx_, dy + 250, 170, 78000, t_78 - 0.05, fmt=lambda v: F.STAFF6_FIG_S, rgb=INK, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    i1, i2 = F.INDIA6_FIG_S.split(" ", 1)                                                 # "18,300" + "IN INDIA"
    Land(gx_, dy + 440, 170, 18300, t_183 - 0.05, fmt=lambda v: i1, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    add(LitTxt(i2, gx_ + tw(i1, 170, "fig", 0.03) + 40, dy + 440, 100, t_lay, t_ind, rgb=ACCENT_DEEP, align="left",
               track=0.04))
    Land(gx_, dy + 560, 88, 0.235, t_one - 0.05, fmt=lambda v: F.ONE_IN_4_S, rgb=INK, font="cond", align="left",
         spin_from=t_lay, track=0.04, **SPIN)
    note(F.STAFF6_UNIT_S + " · " + F.STAFF6_SRC_S.replace("NOKIA ", ""), lx, dy + 736, t_lay, size=80, align="left")
    head(F.CHN6_HEAD_S, rx, dy + 75, t_lay, size=88, align="left")
    add(LitTxt(F.CHN6_NAME_S, rx, dy + 240, 150, t_lay, t_chn, align="left", track=0.04))
    add(MastRow(rx + 1335, dy + 355, 1, 0, 0.95, t_lay, t_base, sfx=False))
    w1, w2 = F.CHN6_WHAT_S.split(", ", 1)                                                 # "BASE STATIONS" · the rest
    add(LitTxt(w1, rx, dy + 365, 110, t_lay, t_base, align="left", track=0.04))
    add(LitTxt(w2, rx, dy + 455, 80, t_lay, t_base + 0.2, rgb=MUTE, align="left", track=0.05))
    s1, s2 = F.CHN6_SIZE_S.split(" · ")                                                   # "15,500 m²" · "LARGEST SITE ..."
    add(LitTxt(s1 + " · " + s2, rx, dy + 570, 84, t_lay, t_fac, align="left", track=0.04))
    note(F.CHN6_SRC_S, rx, dy + 665, t_lay, size=80, align="left")
    fits(s1 + " · " + s2, 84, dx + 1780 - rx)
    frame(L(84) + 0.45, dx - 5, dy + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3300, light=(lx + 700, dy - 350))
    frame(t_199 + 0.2, dx - 3, dy + 2, SW, SH, zoom=0.893, rot=-0.02, strength=0.25, radius=3300, light=(lx + 700, dy - 300))
    frame(t_44 + 0.2, dx - 1, dy + 1, SW, SH, zoom=0.896, rot=-0.01, strength=0.25, radius=3300, light=(rx + 700, dy - 350))
    frame(t_78 + 0.2, dx + 1, dy, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3300, light=(lx + 700, dy + 350))
    frame(t_one + 0.2, dx + 3, dy - 1, SW, SH, zoom=0.903, rot=0.01, strength=0.25, radius=3300, light=(lx + 700, dy + 350))
    frame(t_chn + 0.2, dx + 5, dy - 2, SW, SH, zoom=0.906, rot=0.02, strength=0.25, radius=3300, light=(rx + 700, dy + 350))
    frame(E(86) - 0.15, dx + 7, dy - 3, SW, SH, zoom=0.908, rot=0.03, strength=0.25, radius=3300, light=(rx + 700, dy + 350))

    # ================================================================ E  twice; what to take from it: lines 87-94
    ex, ey = ctx.st(6, 4)
    t_lay = L(87) - 0.6
    t_surv, t_sell, t_twice = W(87, "survived"), W(87, "selling"), W(87, "Twice")
    t_take = W(88, "take")
    t_les = (W(89, "First"), W(90, "Second"), W(91, "Third"), W(92, "Fourth"), W(93, "investors"))
    t_four, t_did, t_prot = W(94, "four"), W(94, "did not"), W(94, "protect")
    lx = ex - 1780
    head(F.TWICE_HEAD_S, lx, ey - 650, t_lay, size=96, align="left")
    ta = add(Tally(lx + 720, ey - 450, 1400, t_lay, cuts=(t_lay, t_twice - 0.05), ghosts=(None, t_lay)))
    n1x, n2x = ta.notch_x(0), ta.notch_x(1)
    add(Txt(F.TWICE_1_S[0], n1x, ey - 205, 140, t_lay, rgb=ACCENT_DEEP, align="center", track=0.06, font="sten"))
    add(Txt(F.TWICE_1_S[1], n1x, ey - 110, 88, t_lay, rgb=MUTE, align="center", track=0.05))
    add(Txt(F.TWICE_1_S[2], n1x, ey - 25, 80, t_lay, rgb=MUTE, align="center", track=0.05))
    add(LitTxt(F.TWICE_2_S[0], n2x, ey - 205, 140, t_lay, t_twice, rgb=ACCENT_DEEP, align="center", track=0.06,
               font="sten"))
    Land(n2x, ey - 110, 88, 2013, t_twice - 0.05, fmt=lambda v: F.TWICE_2_S[1], rgb=MUTE, font="cond", align="center",
         spin_from=t_lay, track=0.05, **SPIN)
    add(LitTxt(F.TWICE_2_S[2], n2x, ey - 25, 80, t_lay, t_twice + 0.1, rgb=MUTE, align="center", track=0.05))
    # bottom left (line 94): 1A's ten phones, four lit; 4F's share-price bars, small
    head(F.PRICE6_HEAD_S, lx, ey + 115, t_lay, size=84, align="left")
    add(PhoneRow(lx + 150, ey + 265, 10, 4, t_lay, t_four - 0.05, w=44, h=88, gap=12, cols=5))
    add(LitTxt(F.FOUR6_S[0], lx + 330, ey + 255, 104, t_lay, t_four, rgb=ACCENT_DEEP, align="left", track=0.04))
    add(LitTxt(F.FOUR6_S[1], lx + 330, ey + 340, 80, t_lay, t_four + 0.1, rgb=MUTE, align="left", track=0.05))
    kp = 250 / F.PRICE_HI
    b1x, b2x, base = lx + 1230, lx + 1390, ey + 690
    add(VBars(lx + 1170, lx + 1450, base, [(b1x, F.PRICE_HI * kp, t_lay + 0.2, INK), (b2x, F.PRICE_LO * kp, t_did, ACCENT)],
              t_lay, w=100))
    add(Txt(F.PRICE_HI_S.split(" · ")[0], b1x, base - F.PRICE_HI * kp - 28, 84, t_lay, rgb=INK, align="center", track=0.03))
    Land(b2x, base - F.PRICE_LO * kp - 40, 84, F.PRICE_LO, t_did - 0.05, fmt=lambda v: F.PRICE_LO_S.split(" · ")[0],
         rgb=INK, font="cond", align="center", spin_from=t_lay, track=0.03, **SPIN)
    Land(lx, ey + 545, 180, 95, t_prot - 0.05, fmt=lambda v: F.PRICE_FALL4_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    assert F.PRICE6_SPAN_S == F.PRICE_HI_S.split(" · ")[1] + " → " + F.PRICE_LO_S.split(" · ")[1]
    note(F.PRICE6_SPAN_S, lx, ey + 635, t_lay, size=80, align="left")
    note(F.PRICE_NOTE_S, lx, ey + 718, t_lay, size=80, align="left")
    # right: what to take from it, five planks nailed down on their words
    px0 = ex - 200
    plw, plh, pitch = 1980, 178, 204
    add(LitTxt(F.LESSON_HEAD_S, px0, ey - 640, 116, t_lay, t_take, align="left", track=0.06))
    for k, ((num, txt, sub), tl_) in enumerate(zip(F.LESSONS6, t_les)):
        fits(txt, 92, plw - plh * 1.15 - 200)
        add(LessonPlank(px0 + plw / 2, ey - 450 + k * pitch, plw, plh, t_lay, tl_ - 0.05, num, txt, sub=sub, size=92,
                        sub_size=76))
    note(F.LESSON_NOTE_S, px0, ey + 590, t_lay, size=80, align="left")
    frame(L(87) + 0.45, ex - 6, ey + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(lx + 700, ey - 350))
    frame(t_twice + 0.25, ex - 4, ey + 3, SW, SH, zoom=0.893, rot=-0.02, strength=0.26, radius=3000, light=(n2x, ey - 300))
    frame(t_take + 0.2, ex - 2, ey + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.24, radius=3300, light=(px0 + 900, ey - 400))
    for k, tl_ in enumerate(t_les):
        frame(tl_ + 0.25, ex + k * 1.0, ey + 1 - k * 0.5, SW, SH, zoom=0.897 + 0.002 * k, rot=0.004 * k, strength=0.26,
              radius=3000, light=(px0 + 900, ey - 450 + k * pitch))
    frame(t_four + 0.2, ex + 6, ey - 2, SW, SH, zoom=0.908, rot=0.02, strength=0.26, radius=3000, light=(lx + 650, ey + 400))
    frame(E(94) - 0.15, ex + 7, ey - 3, SW, SH, zoom=0.91, rot=0.025, strength=0.26, radius=3000, light=(lx + 650, ey + 400))

    # ================================================================ F  the limits: hindsight, survivorship; the end: 95-98
    fx, fy = ctx.st(6, 5)
    t_lay = L(95) - 0.6
    t_hind, t_memo = W(95, "hindsight"), W(95, "memo")
    t_famous, t_rule, t_sb = W(97, "famous story"), W(97, "rule"), W(97, "survivorship")
    t_past, t_rec = W(98, "Past results"), W(98, "recommendation")
    lx = fx - 1760
    add(LitTxt(F.HIND_HEAD_S, lx, fy - 655, 130, t_lay, t_hind, align="left", track=0.04))
    add(LitTxt(F.HIND_SUB_S, lx, fy - 555, 80, t_lay, t_hind + 0.3, rgb=MUTE, align="left", track=0.05))
    pw, ph, psz, hs = 1860, 1040, 68, 66
    pcx, pcy = fx - 830, fy + 60
    qlines = wrap_words(res, F.Q_HINDSIGHT, psz, pw * 0.82, "serif")
    lines = [None] + qlines + [None]
    # each set line is highlighted as the voice reaches its first word (lines 95-96)
    wl = [(w_, t_) for i in (95, 96) for w_, t_ in zip(_spoken(doc, i), _wtimes(doc, i))]
    k_w = next(j for j, (w_, _) in enumerate(wl) if w_.lower().startswith("at"))         # "At that time, ..."
    hi, j = [], k_w
    for li, s_ in enumerate(qlines):
        hi.append((1 + li, wl[min(j, len(wl) - 1)][1] - 0.12))
        j += len(s_.split())
    pg = add(DocPage(pcx, pcy, pw, ph, t_lay, lines, size=psz, header=F.MEMO_HEAD_S, footer="", hi=hi, at=0,
                     rows=len(lines) + 1, rot=0.0, hsize=hs, sfx=True, hi_dur=0.55))
    add(Pins(pcx, pcy - ph / 2, pw, t_lay))
    fl = pcx - pw / 2 + pw * 0.09
    fits(F.MEMO_SRC_S, hs, pw * 0.82)
    add(Txt(F.MEMO_FOOT_S, fl, pcy + ph / 2 - hs * 2.1, hs, t_lay, rgb=MUTE, align="left", track=0.05))
    add(Txt(F.MEMO_SRC_S, fl, pcy + ph / 2 - hs * 0.8, hs, t_lay, rgb=MUTE, align="left", track=0.05))
    rx = fx + 270
    add(LitTxt(F.SURV_HEAD_S, rx, fy - 640, 120, t_lay, t_sb, align="left", track=0.04))
    keep = 9
    rf = add(RaftField(rx, fy - 560, 1490, 620, 6, 4, t_lay, t_famous, t_sb - 0.05, keep=keep))
    kx_, ky_ = rf.pos(keep)
    add(LitTxt(F.SURV_ONE_S, rx, fy + 170, 96, t_lay, t_sb, rgb=ACCENT_DEEP, align="left", track=0.04))
    add(LitTxt("· " + F.SURV_MANY_S, rx + tw(F.SURV_ONE_S, 96) + 30, fy + 170, 80, t_lay, t_sb + 0.2, rgb=MUTE,
               align="left", track=0.05))
    note(F.SURV_ILL_S, rx, fy + 255, t_lay, size=80, align="left")
    add(LitTxt(F.PAST6_S[0], rx, fy + 420, 100, t_lay, t_past, align="left", track=0.04))
    add(LitTxt(F.PAST6_S[1], rx, fy + 530, 100, t_lay, t_rec, rgb=ACCENT_DEEP, align="left", track=0.04))
    dx0 = fx + 1780 - tw(F.CLOSE_ROWS[1], 80, "cond", 0.05)
    note(F.CLOSE_ROWS[0], dx0, fy + 672, t_lay, size=80, align="left")
    note(F.CLOSE_ROWS[1], dx0, fy + 752, t_lay, size=80, align="left")
    add(Arrow((fx - 1500, fy + 860), (fx - 2700, fy + 860), E(98) - 0.05, dur=0.5, width=22, head=90, rgb=ACCENT_LT))
    add(Veil(board, fx - 2000, fy - 960, fx + 2000, fy + 960, E(98) + 0.05, strength=0.30))
    frame(L(95) + 0.45, fx - 6, fy + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(pcx, fy - 300))
    frame(t_memo + 0.2, fx - 4, fy + 3, SW, SH, zoom=0.893, rot=-0.02, strength=0.27, radius=2900, light=(pcx, fy))
    frame(L(96) + 0.3, fx - 2, fy + 2, SW, SH, zoom=0.896, rot=-0.01, strength=0.27, radius=2900, light=(pcx, fy + 150))
    frame(t_famous + 0.2, fx + 1, fy, SW, SH, zoom=0.90, rot=0.0, strength=0.26, radius=3000, light=(rx + 750, fy - 250))
    frame(t_past + 0.1, fx + 3, fy - 1, SW, SH, zoom=0.903, rot=0.01, strength=0.24, radius=3300, light=(rx + 700, fy + 450))
    frame(E(98) - 0.15, fx + 5, fy - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.22, radius=3500, light=(fx, fy + 200))
    ctx.ch6 = dict(ax=ax, bx=bx, cx=cx, dx=dx, ex=ex, fx=fx, y=ay)


def _spoken(doc, i):
    import json
    import pathlib
    d = json.loads((pathlib.Path(doc.dir) / "script.json").read_text())
    for tk in d["takes"]:
        for ln in tk["lines"]:
            if ln["id"] == i:
                return ln["spoken"].split()
    raise KeyError(i)


def _wtimes(doc, i):
    import json
    import pathlib
    return [a for a, _b in json.loads((pathlib.Path(doc.dir) / "audio" / "words.json").read_text())["lines"][str(i)]]
