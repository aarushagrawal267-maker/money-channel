"""Chapter 6  REEL 6 · THE LESSONS  (lines 87-108).  Run 6, the bottom strip of film (y = 15000); visited LEFT -> RIGHT.

Stations (frames; ctx.st(6, k), k = 0..5 in visiting order: x = 0, 4600, 9200, 13800, 18400, 23000):
    A k=0  lines 87-90   Netflix today. Close on the left half: P06 (the envelope art marking 1998-2023), a cerise THE END
                         stamp on "shut"; SEPT 29, 2023 (cerise) on "September", 25 YEARS on "twenty-five". Pull back
                         (line 89): a disc (DISCS BY MAIL) struck on "replaced", a cerise arrow to a screen (STREAMING,
                         from JAN 16, 2007) whose play button pops on "winner"; BEFORE A RIVAL DID on "someone". Line 90:
                         YEAR-END 2025 on "end", 325M+ (cerise) on "three", PAID MEMBERSHIPS on "paid"
    B k=1  lines 91-94   one quarter as discs (ONE DISC = $100M, 16 a row): 128.7 discs pour in, $12.9B on "twelve";
                         the costs use the pile up in the letter's order, each row landing on its word (−$6.1B SHOWS +
                         DELIVERY, −$0.8B MARKETING, −$1.0B TECHNOLOGY, −$0.5B ADMIN: the discs go dim); $4.5B OPERATING
                         PROFIT (the 44.5 discs left turn cerise) on "four"; 34.6% · ≈ 35¢ OF EACH $1 on "thirty-five".
                         Line 94: the rows fade, the whole pile is revenue again; ch1 C's Blockbuster 2004 (ITS BEST
                         YEAR, $6.05B) at the SAME scale: 60.5 cases beside it; 2.1× (cerise) on "twice"
    C k=2  lines 95-97   THREE LESSONS: three small slates drop in on "Three things"; LESSON 1 claps on "One" (2 and 3
                         sink back); PAIN (cerise) = OPPORTUNITY on their words; ch1 D's rental case with ch2's LATE FEE
                         sticker: THE PAIN; it flips to ZERO LATE FEES on "removing" (THE PRODUCT); FEES / WAITS tags on
                         their words, = A RIVAL'S OPENING (cerise) on "opening"
    D k=3  lines 98-100  LESSON 2 claps on "Two"; DON'T DEFEND A HATED FEE on "protect"; ch2 B's quarter again (11.1
                         cases, cell 220): 16.1% (cerise) of its revenue, late fees, on "Sixteen", the 1.8 cerise cases
                         ringed on "liked"; on "hurt" they turn to hatched losses; a rail SEPT 1999 ... JAN 1, 2005: on
                         "waited" a cerise line runs between them (BLOCKBUSTER KEPT ITS LATE FEES, then dropped them);
                         on "rival" NETFLIX: ZERO LATE FEES (cerise), ringed on "promised"
    E k=4  lines 101-103 LESSON 3 claps on "Three"; SMALL FIRST, BIG LATER on "small"; NETFLIX SUBSCRIBERS on one scale:
                         2000 a sliver, 292K on "few"; 2009 the bar runs out from "Nine", 12.3M; 42× (cerise) on
                         "forty"; right: ch4 E's frames at the same scale (ONE FRAME = 1,000 TITLES): STREAMING, JAN 2007,
                         one cerise frame, ~1,000 on "thousand", the 70 frames of the DVD library dim behind it; on "Both"
                         cerise rings round the two small things; on "not" a ring round 42×
    F k=5  lines 104-108 close on the left half: YOUR MONEY on "money"; AN EXAMPLE BILL (an illustration: label rows,
                         grey bars, no figures): ACCOUNT FEE ringed on "fees", PAPER BILL FEE on "pay", EXIT FEE
                         underlined on "leaving", THE HASSLE on "hassle"; a cerise ZERO FEES sticker (a rival) on "rival",
                         the ringed fees struck on "remove". Pull back: an editor's tape note ASK, OF ANY BUSINESS /
                         WHICH PROFITS / NEED NO RIVAL? on "ask"; P07 (a TV showing Netflix) with a cerise NO GUARANTEE
                         stamp on "guaranteed"; four generic screens (other services, drawn) on "many"; LESSONS 1–3:
                         NETFLIX TOO on "same"; A FAIR DEAL, OR THEY GO (cerise) on "Customers"; a cerise arrow out RIGHT.
                         The camera leaves at E(108) - 0.95 and lands ON reel 6's tape note (planted at E(108) + 0.1 =
                         ctx.t_final by scene.py) with ctx.P_END at 60 % across: ctx.end_at / ctx.end_cam hand it on to
                         finale.py (the end screen's right 40 % stays plain table from then on)
Every number comes from ctx.F (facts.py); facts land with ctx.Land (no roll) or as static text on their word. Inside the
chapter the moves C -> D and D -> E end on the lesson's number word (the slate claps as the camera lands).
"""
import kit
from kit import Tag, Txt
from engine import PenMark, Print, Stamp

from items import (ACCENT, ACCENT_FILL, FILM, FILM_EDGE, INK, MUTE, Arrow, BigToken, Bill, Block, Case, Icon, Rule, Slate,
                   Sticker, Strike, TapeNote, Tokens, Veil)


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    # ================================================================ A  Netflix today: the last discs; 325M+: 87-90
    ax, ay = ctx.st(6, 0)
    t0a = L(87) - 0.6
    t_shut = W(87, "shut")
    t_sep, t_25 = W(88, "September"), W(88, "twenty-five")
    t_repl, t_win, t_some = W(89, "replaced"), W(89, "winner"), W(89, "someone")
    t_end, t_325, t_paid = W(90, "end"), W(90, "three"), W(90, "paid")
    pw = 1560
    p6 = add(Print("P06", ax - 880, ay - 170, pw, rot=-1.0, t_in=t0a, border=0.0, pin=False))
    del p6
    add(Stamp("THE END", ax - 470, ay + 200, size=190, rot=-8, t_in=t_shut - 0.03, rgb=ACCENT))
    lx = ax - 1690
    add(Txt("NETFLIX'S DISC-BY-MAIL ENVELOPE ART  ·  PHOTO", lx, ay + 445, 92, t0a, rgb=MUTE, align="left", track=0.07))
    add(Txt(F.DVD_LAST, lx, ay + 610, 190, t_sep - 0.03, rgb=ACCENT, align="left", track=0.03))
    x25 = lx + tw(F.DVD_LAST, 190, 0.03) + 110
    add(Land(x25, ay + 610, 190, F.DVD_YEARS, t_25 - 0.02, fmt=lambda v: f"{F.DVD_YEARS} YEARS", align="left"))
    assert x25 + tw(f"{F.DVD_YEARS} YEARS", 190, 0.03) < ax - 60
    note("DISCS BY MAIL, " + F.DVD_SPAN + "  ·  " + F.SRC_DVD, lx, ay + 750, t_sep + 0.2, align="left", max_w=1640)
    # the right half (pull-back, line 89): its own winner replaced; line 90: 325M+
    rx = ax + 100
    dk_x, sc_x, iy = ax + 470, ax + 1390, ay - 360
    add(BigToken(dk_x, iy, 380, L(89) - 0.45, kind="disc", ghost=False, sweep=0.01, sfx=False))
    add(Txt("DISCS BY MAIL", dk_x, iy + 330, 104, L(89) - 0.4, track=0.06))
    add(Strike(dk_x - 240, iy - 170, dk_x + 240, iy + 170, t_repl - 0.02, dur=0.3, width=26))
    add(Arrow((dk_x + 300, iy), (sc_x - 360, iy), t_repl + 0.1, dur=0.35, width=20, head=80, rgb=ACCENT, sfx=False))
    add(Icon("screen", sc_x, iy - 10, 560, t_repl + 0.15, play_t=t_win - 0.03))
    add(Txt("STREAMING", sc_x, iy + 330, 110, t_repl + 0.25, track=0.06))
    add(Txt("FROM " + F.STREAM_FROM, sc_x, iy + 430, 84, t_repl + 0.35, rgb=MUTE, track=0.06))
    add(Tag("BEFORE A RIVAL DID", rx, ay + 40, 100, t_some - 0.05, rgb=ACCENT_FILL, text_rgb=(255, 255, 255), align="left"))
    add(Txt("YEAR-END 2025", rx, ay + 330, 110, t_end - 0.05, rgb=MUTE, align="left", track=0.07))
    add(Land(rx, ay + 590, 300, F.NF_PAID_MEMBERS, t_325 - 0.02, fmt=lambda v: F.MEMBERS25, rgb=ACCENT, align="left", hit=0.3,
             spin_from=t_end - 0.05))
    add(Txt("PAID MEMBERSHIPS", rx + tw(F.MEMBERS25, 300, 0.03) + 70, ay + 590, 120, t_paid - 0.05, align="left", track=0.06))
    assert rx + tw(F.MEMBERS25, 300, 0.03) + 70 + tw("PAID MEMBERSHIPS", 120, 0.06) < ax + 1740
    note(F.SRC_N25, rx, ay + 750, t_end, align="left", max_w=1640)
    za = frame(L(87) + 0.55, ax - 870, ay - 40, 1800, 1500, rot=0.15, strength=0.16, light=(ax - 880, ay - 170), radius=1500)
    frame(t_shut + 0.3, ax - 865, ay - 35, 1800, 1500, zoom=za * 1.01, rot=0.1, strength=0.16, light=(ax - 600, ay + 100), radius=1500)
    frame(L(88) + 0.3, ax - 860, ay - 25, 1800, 1500, zoom=za * 1.02, rot=0.05, strength=0.16, light=(ax - 900, ay + 400), radius=1600)
    frame(t_25 + 0.3, ax - 855, ay - 20, 1800, 1500, zoom=za * 1.03, rot=0.0, strength=0.16, light=(ax - 700, ay + 450), radius=1600)
    frame(L(89) + 0.35, ax + 0, ay + 0, SW, SH, rot=-0.05, strength=0.2, light=(ax + 900, iy), radius=2000)
    frame(t_some + 0.2, ax + 10, ay + 5, SW, SH, zoom=Z * 1.015, rot=-0.1, strength=0.2, light=(ax + 800, ay - 150), radius=2200)
    frame(L(90) + 0.3, ax + 20, ay + 10, SW, SH, zoom=Z * 1.025, rot=-0.15, strength=0.2, light=(ax + 800, ay + 450), radius=2100)
    frame(t_paid + 0.2, ax + 30, ay + 15, SW, SH, zoom=Z * 1.035, rot=-0.2, strength=0.2, light=(ax + 800, ay + 500), radius=2100)
    frame(E(90) - 0.1, ax + 35, ay + 15, SW, SH, zoom=Z * 1.04, rot=-0.2, strength=0.2, light=(ax + 700, ay + 450), radius=2200)

    # ================================================================ B  one quarter as discs; 2.1× Blockbuster's best year: 91-94
    bx, by = ctx.st(6, 1)
    t0b = L(91) - 0.6
    t_nfx, t_129 = W(91, "Netflix"), W(91, "twelve")
    t_cost = [W(92, "shows"), W(92, "marketing"), W(92, "technology"), W(92, "admin")]
    t_45, t_op = W(92, "four"), W(92, "operating")
    t_35 = W(93, "thirty-five")
    t_cmp, t_brought, t_twice, t_bb = L(94) - 0.25, W(94, "brought"), W(94, "twice"), W(94, "Blockbuster")
    cell, gap, cols = 96, 14, 15
    px0, pbase = bx - 1740, by + 600
    head("NETFLIX  ·  " + F.Q3_PERIOD, px0, by - 660, t0b, align="left")
    add(Land(px0, by - 440, 220, F.Q3["rev"], t_129 - 0.02, fmt=lambda v: F.Q3_REV_S, align="left", spin_from=t0b))
    add(Txt("REVENUE", px0 + tw(F.Q3_REV_S, 220, 0.03) + 60, by - 440, 110, t_129 + 0.15, rgb=MUTE, align="left", track=0.07))
    cut_tok = [int(round(c_)) for c_ in F.Q3_CUTS]                 # the picture uses whole discs (the labels carry the figures)
    paints = [(0, ct, tc - 0.02, "dim") for ct, tc in zip(cut_tok, t_cost)]
    paints += [(cut_tok[-1], F.Q3_PILE, t_45 - 0.02, "accent"), (0, F.Q3_PILE, t_cmp, "ink")]
    pile = add(Tokens(px0, pbase, "disc", cols, cell, t0b, gap=gap, ghost=(F.Q3_PILE, t0b, t_129 + 0.4),
                      counts=[(t_nfx - 0.05, F.Q3_PILE, t_129 - t_nfx - 0.05)], paint=paints))
    assert pile.top_y() > by - 385 and px0 + pile.width() < bx - 90, (pile.top_y(), pile.width())
    x0r = bx + 80
    t_rows_out = t_cmp
    for k, ((fig, lab), tc) in enumerate(zip(F.Q3_ROWS, t_cost)):
        yk = by - 250 + 150 * k
        add(Land(x0r, yk, 150, -1, tc - 0.02, fmt=lambda v, f_=fig: f_, align="left", t_out=t_rows_out))
        add(Txt(lab, x0r + 520, yk, 104, tc + 0.05, rgb=MUTE, align="left", track=0.07, t_out=t_rows_out))
    add(Rule((x0r, by + 290), (bx + 1700, by + 290), t_cost[-1] + 0.4, dur=0.35, width=8, rgb=MUTE, t_out=t_rows_out))
    add(Land(x0r, by + 490, 240, F.Q3["op"], t_45 - 0.02, fmt=lambda v: F.Q3_OP_S, rgb=ACCENT, align="left", hit=0.3,
             t_out=t_rows_out))
    add(Txt("OPERATING PROFIT", x0r + tw(F.Q3_OP_S, 240, 0.03) + 70, by + 490, 120, t_op - 0.05, align="left", track=0.06,
            t_out=t_rows_out))
    add(Land(x0r, by + 680, 160, F.NF_MARGIN_Q3_26, t_35 - 0.02, fmt=lambda v: F.MARGIN_S, align="left", t_out=t_rows_out))
    add(Txt(F.CENTS_S, x0r + tw(F.MARGIN_S, 160, 0.03) + 70, by + 680, 130, t_35 + 0.05, rgb=ACCENT, align="left", track=0.05,
            t_out=t_rows_out))
    assert x0r + tw(F.MARGIN_S, 160, 0.03) + 70 + tw(F.CENTS_S, 130, 0.05) < bx + 1740
    # line 94: the same scale, Blockbuster's best year beside the quarter
    bb = add(Tokens(x0r, pbase, "case", cols, cell, t_cmp + 0.25, gap=gap, ghost=(F.BB04_TOK, t_cmp + 0.25, t_brought + 0.6),
                    counts=[(t_brought - 0.05, F.BB04_TOK, 0.6)]))
    add(Land(x0r, by - 250, 300, F.q3_vs_bb_peak, t_twice - 0.02, fmt=lambda v: F.X_Q3, rgb=ACCENT, align="left", hit=0.35,
             spin_from=t_cmp + 0.25))
    add(Txt(F.Q3_PERIOD + " ÷ " + "BLOCKBUSTER, 2004", x0r + tw(F.X_Q3, 300, 0.03) + 70, by - 250, 100, t_twice + 0.15, rgb=MUTE,
            align="left", track=0.06))
    add(Txt(F.BB04_S, x0r, by - 20, 170, t_cmp + 0.35, align="left", track=0.03))
    bbx = x0r + tw(F.BB04_S, 170, 0.03) + 60
    add(Txt("BLOCKBUSTER  ·  2004", bbx, by - 85, 96, t_cmp + 0.3, align="left", track=0.06))
    add(Txt("ITS BEST YEAR", bbx, by + 25, 96, t_cmp + 0.3, rgb=MUTE, align="left", track=0.06))
    assert bbx + tw("BLOCKBUSTER  ·  2004", 96, 0.06) < bx + 1740
    assert bb.top_y() > by + 30, bb.top_y()
    note(F.SRC_N26 + "  ·  BLOCKBUSTER 10-K FOR 2004  ·  ONE DISC OR CASE = $100M", bx, by + 760, t0b, max_w=3400)
    frame(L(91) + 0.45, bx + 0, by + 0, SW, SH, rot=0.1, strength=0.2, light=(bx - 900, by + 50), radius=2400)
    frame(t_129 + 0.3, bx - 10, by + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(bx - 900, by - 100), radius=2300)
    frame(L(92) + 0.3, bx + 10, by + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(bx + 300, by - 50), radius=2600)
    frame(t_45 + 0.3, bx + 20, by + 10, SW, SH, zoom=Z * 1.035, rot=-0.05, strength=0.2, light=(bx + 500, by + 300), radius=2400)
    frame(L(93) + 0.3, bx + 25, by + 15, SW, SH, zoom=Z * 1.04, rot=-0.1, strength=0.2, light=(bx + 400, by + 450), radius=2400)
    frame(L(94) + 0.3, bx + 10, by + 10, SW, SH, zoom=Z * 1.03, rot=-0.05, strength=0.2, light=(bx, by + 100), radius=3000)
    frame(t_twice + 0.3, bx + 20, by + 15, SW, SH, zoom=Z * 1.045, rot=0.05, strength=0.2, light=(bx + 500, by - 100), radius=2600)
    frame(E(94) - 0.1, bx + 25, by + 15, SW, SH, zoom=Z * 1.05, rot=0.1, strength=0.2, light=(bx + 300, by + 100), radius=2800)

    # ================================================================ C  three lessons; lesson 1: pain = opportunity: 95-97
    cx, cy = ctx.st(6, 2)
    t0c = L(95) - 0.6
    t_three, t_one = W(95, "Three"), W(96, "One")
    t_pain, t_opp, t_bus, t_rem = W(96, "pain"), W(96, "opportunity"), W(96, "business"), W(96, "removing")
    t_fee, t_wait, t_open = W(97, "fee"), W(97, "wait"), W(97, "opening")
    sl_y = cy - 420
    for k in range(3):
        add(Slate(cx - 1180 + 1180 * k, sl_y, 1000, 400, t_three - 0.08 + 0.1 * k, title=f"LESSON {k + 1}",
                  t_clap=(t_one + 0.02) if k == 0 else 1e4, rot=(-1.2, 0.8, -0.6)[k], sizes=(0.15, 0.42, 0.2), sfx=(k == 0)))
    add(Veil(ctx.board, cx - 640, cy - 760, cx + 1760, cy - 180, t_one + 0.15, strength=0.62, dur=0.5))
    add(Txt("PAIN", cx - 1740, cy + 0, 220, t_pain - 0.03, rgb=ACCENT, align="left", track=0.04))
    add(Txt("= OPPORTUNITY", cx - 1740 + tw("PAIN", 220) + 60, cy + 0, 220, t_opp - 0.03, align="left", track=0.04))
    kx, ky = cx - 1450, cy + 420
    add(Case(kx, ky, 470, t0c, title="A MOVIE"))
    add(Sticker(kx + 190, ky + 200, 150, t0c, text="LATE\nFEE", rot=-10, flip_t=t_rem - 0.1, back="ZERO\nLATE FEES", sfx=False,
                shake=False))
    film.cue("whoosh", t_rem - 0.1, 0.25)
    add(Txt("THE PAIN", kx + 400, ky - 60, 120, t_pain + 0.1, rgb=MUTE, align="left", track=0.07))
    add(Txt("THE PRODUCT", kx + 400, ky + 130, 140, t_bus - 0.03, rgb=ACCENT, align="left", track=0.05))
    tx_ = cx + 150
    tag_kw = dict(rgb=ACCENT_FILL, text_rgb=(255, 255, 255), align="left")
    ft = add(Tag("FEES", tx_, cy + 200, 170, t_fee - 0.04, **tag_kw))
    add(Tag("WAITS", tx_ + ft.width(res) + 80, cy + 200, 170, t_wait - 0.04, **tag_kw))
    add(Txt("= A RIVAL'S OPENING", tx_, cy + 600, 170, t_open - 0.03, rgb=ACCENT, align="left", track=0.04))
    assert tx_ + tw("= A RIVAL'S OPENING", 170) < cx + 1740
    frame(L(95) + 0.55, cx + 0, cy + 0, SW, SH, rot=0.1, strength=0.18, light=(cx, sl_y), radius=2800)
    frame(t_one + 0.25, cx - 20, cy + 5, SW, SH, zoom=Z * 1.02, rot=0.05, strength=0.2, light=(cx - 1180, sl_y + 100), radius=2000)
    frame(t_opp + 0.3, cx - 30, cy + 10, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, light=(cx - 1000, cy + 150), radius=2200)
    frame(t_rem + 0.3, cx - 35, cy + 15, SW, SH, zoom=Z * 1.04, rot=-0.05, strength=0.2, light=(cx - 1250, cy + 400), radius=2000)
    frame(L(97) + 0.3, cx + 10, cy + 15, SW, SH, zoom=Z * 1.04, rot=-0.1, strength=0.2, light=(cx + 800, cy + 350), radius=2100)
    frame(E(97) - 0.2, cx + 30, cy + 20, SW, SH, zoom=Z * 1.05, rot=-0.15, strength=0.2, light=(cx + 800, cy + 450), radius=2200)

    # ================================================================ D  lesson 2: a profit customers hate: 98-100
    dx, dy = ctx.st(6, 3)
    t0d = L(98) - 0.6
    t_two, t_prot = W(98, "Two"), W(98, "protect")
    t_16, t_pct, t_liked = W(99, "Sixteen"), W(99, "percent"), W(99, "liked")
    t_hurt, t_waited, t_rival, t_prom = W(100, "hurt"), W(100, "waited"), W(100, "rival"), W(100, "promised")
    add(Slate(dx - 1290, dy - 470, 900, 360, t0d, title="LESSON 2", t_clap=t_two + 0.08, rot=1.2, sizes=(0.15, 0.42, 0.2),
              drop=False))                                      # (it is there before the camera arrives: no drop, no pop)
    add(Txt("DON'T DEFEND A HATED FEE", dx - 700, dy - 430, 170, t_prot - 0.05, align="left", track=0.04))
    assert dx - 700 + tw("DON'T DEFEND A HATED FEE", 170) < dx + 1740
    cell2, gap2 = 220, 36                                           # ch2 B's quarter, at its own scale
    r0, rbase = dx - 1518, dy + 290
    row = add(Tokens(r0, rbase, "case", 12, cell2, t0d, gap=gap2, counts=[(-1.0, F.Q99_TOK, 0.01)], sfx=False,
                     paint=[(0, F.LATE99_TOK, t_16 - 0.02, "accent"), (0, F.LATE99_TOK, t_hurt - 0.02, "loss")]))
    assert abs(row.width() - 3036) < 1
    add(Land(r0, dy - 60, 220, F.BB_LATE_SHARE_Q1_99, t_16 - 0.02, fmt=lambda v: F.LATE99_PCT, rgb=ACCENT, align="left", hit=0.3,
             spin_from=t0d))
    lab16 = "OF ITS REVENUE: LATE FEES  ·  JAN–MAR 1999  ·  FORM 10-Q"
    add(Txt(lab16, r0 + tw(F.LATE99_PCT, 220, 0.03) + 60, dy - 60, 100, t_pct + 0.05, align="left", track=0.05))
    assert r0 + tw(F.LATE99_PCT, 220, 0.03) + 60 + tw(lab16, 100, 0.05) < dx + 1740
    rc = r0 + (F.LATE99_TOK * row.pitch - gap2) / 2
    add(PenMark("ellipse", rc, rbase - cell2 / 2, 640, 340, t_in=t_liked + 0.05, dur=0.45, width=14, seed=71, rgb=ACCENT))
    ry_ = dy + 480
    xa, xb = dx - 1150, dx + 1300
    add(Rule((dx - 1518, ry_), (dx + 1518, ry_), L(100) - 0.3, dur=0.4, width=8, rgb=MUTE))
    for xx in (xa, xb):
        add(Rule((xx, ry_ - 40), (xx, ry_ + 40), L(100) - 0.2, dur=0.15, width=10, rgb=MUTE))
    add(Txt(F.SUB_LAUNCH, xa, ry_ + 130, 110, L(100) - 0.2, track=0.05))
    add(Txt(F.DATES_04["nofee"], xb, ry_ + 130, 110, L(100) - 0.2, track=0.05))
    add(Rule((xa, ry_), (xb, ry_), t_waited - 0.05, dur=0.7, width=18, rgb=ACCENT, sfx=True))
    add(Txt("BLOCKBUSTER KEPT ITS LATE FEES", dx, ry_ - 50, 100, t_waited + 0.05, align="center", track=0.06))
    add(Txt("THEN DROPPED THEM", xb, ry_ + 250, 92, t_waited + 0.5, rgb=MUTE, track=0.07))
    add(Txt("NETFLIX: ZERO LATE FEES", xa, ry_ + 250, 100, t_rival - 0.03, rgb=ACCENT, track=0.05))
    add(PenMark("ellipse", xa, ry_ + 215, tw("NETFLIX: ZERO LATE FEES", 100, 0.05) + 130, 170, t_in=t_prom + 0.05, dur=0.45, width=12,
                seed=73, rgb=ACCENT))
    frame(t_two + 0.08, dx + 0, dy + 0, SW, SH, rot=0.1, strength=0.2, light=(dx - 1100, dy - 400), radius=2400)
    frame(t_prot + 0.3, dx + 10, dy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(dx - 300, dy - 400), radius=2600)
    frame(L(99) + 0.3, dx - 10, dy + 10, SW, SH, zoom=Z * 1.025, rot=0.0, strength=0.2, light=(dx - 800, dy + 100), radius=2400)
    frame(t_liked + 0.3, dx - 20, dy + 15, SW, SH, zoom=Z * 1.035, rot=-0.05, strength=0.2, light=(dx - 1000, dy + 150), radius=2200)
    frame(t_waited + 0.3, dx + 0, dy + 20, SW, SH, zoom=Z * 1.04, rot=-0.1, strength=0.2, light=(dx, dy + 450), radius=2600)
    frame(t_prom + 0.3, dx - 10, dy + 25, SW, SH, zoom=Z * 1.05, rot=-0.15, strength=0.2, light=(xa, dy + 600), radius=2400)
    frame(E(100) - 0.2, dx - 5, dy + 25, SW, SH, zoom=Z * 1.055, rot=-0.15, strength=0.2, light=(xa + 300, dy + 550), radius=2500)

    # ================================================================ E  lesson 3: disruption starts small: 101-103
    ex, ey = ctx.st(6, 4)
    t0e = L(101) - 0.6
    t_3, t_small = W(101, "Three"), W(101, "small")
    t_few, t_nine, t_later, t_40 = W(102, "few"), W(102, "Nine"), W(102, "later"), W(102, "forty")
    t_1k, t_both, t_not = W(103, "thousand"), W(103, "Both"), W(103, "not")
    add(Slate(ex - 1290, ey - 470, 900, 360, t0e, title="LESSON 3", t_clap=t_3 + 0.08, rot=-1.0, sizes=(0.15, 0.42, 0.2),
              drop=False))
    add(Txt("SMALL FIRST, BIG LATER", ex - 700, ey - 430, 170, t_small - 0.03, align="left", track=0.04))
    xs, LS = ex - 1740, 1150.0                                      # subscribers, one scale: 12.3M = 1150 px
    add(Txt("NETFLIX SUBSCRIBERS  ·  ONE SCALE", xs, ey - 150, 100, t0e, rgb=MUTE, align="left", track=0.07))
    lanes = ((ey - 40, "2000", F.NF_SUBS[2000], t_few - 0.05, 0.25, F.SUBS00, t_few, INK),
             (ey + 290, "2009", F.NF_SUBS[2009], t_nine - 0.05, t_later - t_nine + 0.3, F.SUBS09, t_later + 0.25, INK))
    for ly, yr, v, tb, db, vs, tv, vrgb in lanes:
        add(Txt(yr, xs, ly, 110, t0e, align="left", track=0.05))
        add(Block(xs, ly + 30, xs + LS, ly + 170, t0e, dur=0.4, rgb=FILM, radius=20))
        bl = max(LS * v / F.NF_SUBS[2009], 14)
        add(Block(xs, ly + 30, xs + bl, ly + 170, tb, dur=db, rgb=INK, radius=12))
        add(Land(xs + bl + 50, ly + 160, 160, v, tv - 0.02, fmt=lambda v_, s_=vs: s_, rgb=vrgb, align="left", spin_from=t0e))
    assert xs + LS + 50 + tw(F.SUBS09, 160, 0.03) < ex - 60
    add(Land(xs, ey + 690, 230, F.subs_growth, t_40 - 0.02, fmt=lambda v: F.X_SUBS, rgb=ACCENT, align="left", hit=0.35,
             spin_from=t0e))
    note("IN 9 YEARS  ·  NETFLIX S-1 (2002), 10-K FOR 2009", xs + tw(F.X_SUBS, 230, 0.03) + 60, ey + 690, t_40 + 0.1, align="left",
         max_w=1300)
    tx0 = ex + 150                                                  # ch4 E's frames, at their scale (ONE FRAME = 1,000 TITLES)
    fcell, fgap = 95, 18
    add(Txt("STREAMING  ·  " + F.STREAM_FROM, tx0, ey - 150, 104, t0e, align="left", track=0.06))
    add(Land(ex + 1714, ey - 150, 170, F.STREAM_TITLES, t_1k - 0.02, fmt=lambda v: F.STREAM_S, rgb=ACCENT, align="right", spin_from=t0e))
    one = add(Tokens(tx0, ey + 30, "frame", 14, fcell, t0e, gap=fgap, ghost=(F.STREAM_FRAMES, t0e, t_1k + 0.3),
                     counts=[(t_1k - 0.05, F.STREAM_FRAMES, 0.2)], paint=[(0, 1, t_1k - 0.05, "accent")]))
    add(Txt("DVD LIBRARY", tx0, ey + 160, 104, t0e, rgb=MUTE, align="left", track=0.06))
    add(Txt(F.DVD_S, ex + 1714, ey + 160, 150, t0e, rgb=MUTE, align="right", track=0.03))
    lib = add(Tokens(tx0, ey + 770, "frame", 14, fcell, t0e, gap=fgap, counts=[(-1.0, F.DVD_FRAMES, 0.01)],
                     paint=[(0, F.DVD_FRAMES, -1.0, "dim")], sfx=False))
    assert lib.top_y() > ey + 175 and tx0 + lib.width() < ex + 1740, (lib.top_y(), lib.width())
    add(PenMark("ellipse", xs + 260, ey + 95, 660, 290, t_in=t_both + 0.03, dur=0.4, width=12, seed=77, rgb=ACCENT))
    f0x, f0y = one.cell_xy(0)
    add(PenMark("ellipse", f0x, f0y, 260, 210, t_in=t_both + 0.15, dur=0.4, width=12, seed=78, rgb=ACCENT))
    add(PenMark("ellipse", xs + tw(F.X_SUBS, 230, 0.03) / 2, ey + 610, tw(F.X_SUBS, 230, 0.03) + 200, 290, t_in=t_not - 0.05, dur=0.4,
                width=14, seed=79, rgb=ACCENT))
    frame(t_3 + 0.08, ex + 0, ey + 0, SW, SH, rot=-0.1, strength=0.2, light=(ex - 1100, ey - 400), radius=2400)
    frame(t_small + 0.3, ex + 10, ey + 5, SW, SH, zoom=Z * 1.015, rot=-0.05, strength=0.2, light=(ex - 300, ey - 400), radius=2600)
    frame(L(102) + 0.3, ex - 20, ey + 10, SW, SH, zoom=Z * 1.025, rot=0.0, strength=0.2, light=(ex - 1000, ey + 150), radius=2200)
    frame(t_40 + 0.3, ex - 25, ey + 15, SW, SH, zoom=Z * 1.035, rot=0.05, strength=0.2, light=(ex - 1000, ey + 400), radius=2300)
    frame(L(103) + 0.3, ex + 20, ey + 10, SW, SH, zoom=Z * 1.035, rot=0.1, strength=0.2, light=(ex + 900, ey + 100), radius=2300)
    frame(t_both + 0.25, ex + 10, ey + 10, SW, SH, zoom=Z * 1.03, rot=0.05, strength=0.18, light=(ex, ey + 150), radius=3200)
    frame(E(103) - 0.2, ex + 15, ey + 15, SW, SH, zoom=Z * 1.04, rot=0.0, strength=0.18, light=(ex - 800, ey + 450), radius=3000)

    # ================================================================ F  your own money; Netflix too; to the tape note: 104-108
    fx, fy = ctx.st(6, 5)
    t0f = L(104) - 0.6
    t_money, t_fees, t_pay, t_leave, t_hassle = W(104, "money"), W(104, "fees"), W(104, "pay"), W(104, "leaving"), W(104, "hassle")
    t_riv, t_remove = W(105, "rival"), W(105, "remove")
    t_ask = W(106, "ask")
    t_guar, t_many = W(107, "guaranteed"), W(107, "many")
    t_same, t_cust, t_stay = W(108, "same"), W(108, "Customers"), W(108, "stay")
    head("YOUR MONEY", fx - 1740, fy - 620, t_money - 0.05, align="left", size=120)
    bw_, bh_ = 1500, 1180
    bxc, byc = fx - 960, fy + 80
    bill = add(Bill(bxc, byc, bw_, bh_, t0f + 0.2, title="AN EXAMPLE BILL", sub="ILLUSTRATION  ·  NO REAL COMPANY",
                    rows=[("MONTHLY PLAN", 1.0), ("ACCOUNT FEE", 0.45), ("PAPER BILL FEE", 0.3), ("EXIT FEE", 0.8)], size=118))
    spans = [bill.label_span(res, i) for i in range(4)]
    for i, t_, seed in ((1, t_fees, 81), (2, t_pay, 82)):
        x0_, x1_ = spans[i]
        add(PenMark("ellipse", (x0_ + x1_) / 2, bill.row_y(i) - 40, x1_ - x0_ + 120, 180, t_in=t_ + 0.05, dur=0.4, width=12, seed=seed,
                    rgb=ACCENT))
    x0_, x1_ = spans[3]
    add(PenMark("underline", (x0_ + x1_) / 2, bill.row_y(3) + 30, x1_ - x0_ + 40, 30, t_in=t_leave + 0.02, dur=0.35, width=14, seed=84,
                rgb=ACCENT))
    add(Tag("THE HASSLE", bxc + bw_ / 2 + 60, bill.row_y(3) - 120, 110, t_hassle - 0.05, rgb=ACCENT_FILL, text_rgb=(255, 255, 255),
            align="left", t_out=L(107) - 0.5))
    add(Sticker(bxc + bw_ / 2 - 30, byc - 330, 230, t_riv - 0.04, text="A RIVAL:\nZERO\nFEES", rot=12))
    for i in (1, 2):
        x0_, x1_ = spans[i]
        add(Strike(x0_ - 30, bill.row_y(i) - 100, x1_ + 30, bill.row_y(i) + 10, t_remove - 0.02 + 0.12 * (i - 1), dur=0.3, width=24,
                   sfx=(i == 1)))
    # the right half: ask; Netflix is not guaranteed; the same rules
    add(TapeNote(fx + 930, fy - 420, 1620, 620, t_ask - 0.1, kicker="ASK, OF ANY BUSINESS", line="WHICH PROFITS", accent="NEED NO RIVAL?",
                 rot=1.2, sizes=(0.15, 0.30, 0.30)))
    p7x, p7y, p7w = fx + 520, fy + 190, 780
    add(Print("P07", p7x, p7y, p7w, rot=1.0, t_in=L(107) - 0.3, border=0.0, pin=False))
    add(Stamp("NO GUARANTEE", p7x + 60, p7y + 120, size=115, rot=-7, t_in=t_guar - 0.03, rgb=ACCENT))
    for k in range(4):
        ix, iy_ = fx + 1210 + 330 * (k % 2), fy + 40 + 240 * (k // 2)
        add(Icon("screen", ix, iy_, 250, t_many - 0.05 + 0.12 * k, play_t=t_many + 0.05 + 0.12 * k, sfx=(k == 0)))
    add(Txt("OTHER SERVICES · DRAWN", fx + 1375, fy + 440, 84, t_many + 0.4, rgb=MUTE, track=0.06))
    add(Txt("LESSONS 1–3: NETFLIX TOO", fx + 130, fy + 600, 112, t_same - 0.03, align="left", track=0.06))
    add(Txt("A FAIR DEAL, OR THEY GO", fx + 130, fy + 715, 112, t_cust - 0.03, rgb=ACCENT, align="left", track=0.06))
    assert fx + 130 + tw("LESSONS 1–3: NETFLIX TOO", 112, 0.06) < fx + 1300
    add(Arrow((fx + 1400, fy + 650), (fx + 2150, fy + 650), t_stay - 0.05, dur=0.5, width=22, head=95, rgb=ACCENT, sfx=True))
    zf_ = frame(L(104) + 0.4, fx - 900, fy + 20, 1900, 1520, rot=0.15, strength=0.16, light=(fx - 900, fy - 100), radius=1500)
    frame(t_hassle + 0.2, fx - 890, fy + 25, 1900, 1520, zoom=zf_ * 1.015, rot=0.1, strength=0.16, light=(fx - 700, fy + 350), radius=1600)
    frame(t_riv + 0.2, fx - 880, fy + 25, 1900, 1520, zoom=zf_ * 1.02, rot=0.05, strength=0.16, light=(fx - 500, fy - 50), radius=1700)
    frame(E(105) - 0.05, fx - 870, fy + 25, 1900, 1520, zoom=zf_ * 1.025, rot=0.0, strength=0.16, light=(fx - 700, fy + 100), radius=1700)
    frame(L(106) + 0.55, fx + 0, fy + 0, SW, SH, rot=-0.05, strength=0.2, light=(fx + 900, fy - 420), radius=2100)
    frame(t_ask + 0.4, fx + 10, fy + 5, SW, SH, zoom=Z * 1.015, rot=-0.1, strength=0.2, light=(fx + 900, fy - 400), radius=2000)
    frame(L(107) + 0.3, fx + 20, fy + 10, SW, SH, zoom=Z * 1.025, rot=-0.15, strength=0.2, light=(fx + 700, fy + 300), radius=2100)
    frame(t_many + 0.2, fx + 30, fy + 15, SW, SH, zoom=Z * 1.035, rot=-0.15, strength=0.2, light=(fx + 1000, fy + 300), radius=2300)
    frame(L(108) + 0.3, fx + 35, fy + 15, SW, SH, zoom=Z * 1.04, rot=-0.2, strength=0.2, light=(fx + 600, fy + 650), radius=2300)
    t_leave_f = E(108) - 1.05
    frame(t_leave_f, fx + 40, fy + 20, SW, SH, zoom=Z * 1.045, rot=-0.2, strength=0.2, light=(fx + 600, fy + 700), radius=2400)

    # ---------------------------------------------------------------- onto reel 6's tape note: the end screen's fixed point
    px, py = ctx.P_END
    PX_ = 0.60                                                     # P_END's share of the width, from here to the end

    def end_at(z, fy_):
        """camera centre that puts P_END at 60 % across and fy_ down at zoom z"""
        return px + (0.5 - PX_) * kit.FW / z, py + (0.5 - fy_) * 2160 / z
    z1 = 0.30                                                      # the tape note from 7 % to 33 % across
    fy1 = (py - (py - 1600)) * z1 / 2160                           # the frame's top at y = 13400 (the table between reels)
    ctx.end_at, ctx.end_px = end_at, PX_
    ctx.end_cam = (ctx.t_final, z1, fy1)
    t_land = E(108) - 0.02
    film.cam(t_land, *end_at(z1 * 1.012, fy1), z1 * 1.012, 0.0)
    film.focus(t_land, ctx.XZR + 800, py + 900, 5200, 0.08)
    film.cam(ctx.t_final, *end_at(z1 * 1.008, fy1), z1 * 1.008, 0.0)
    film.focus(ctx.t_final, ctx.XZR + 800, py + 900, 5200, 0.08)
    # the note must sit inside the frame with a 5 % margin at this zoom
    fw = kit.FW / z1
    left = px - PX_ * fw
    note6 = ctx.notes[6]
    assert (note6.x - note6.w / 2 - left) / fw > 0.05, (note6.x - note6.w / 2 - left) / fw
