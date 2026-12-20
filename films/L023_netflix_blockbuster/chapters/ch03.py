"""Chapter 3  REEL 3 · THE MEETING  (lines 30-47).  Run 3 of the film (y = 6000); visited RIGHT -> LEFT.

Stations (frames; ctx.st(3, k), k = 0..5 in visiting order: x = 23000, 18400, 13800, 9200, 4600, 0):
    A k=0  lines 30-32  BLOCKBUSTER · 2000 as a pile of 49.6 cases (ONE TOKEN = $100M; dashed skeletons until it fills on
                        "five"): $4.96B REVENUE on "five", 7,677 STORES on "seven"; 7.9 of the cases turn cerise + 16% LATE
                        FEES on "sixteen" (WASHINGTON POST, VIA UPI on "Washington"); ≈ $794M on "eight" (ESTIMATE: 16% ×
                        $4.96B); a cerise LATE sticker slaps on the cerise cases on "late"
    B k=1  lines 33-34  NETFLIX · 2000 as TWO BIG DISCS (each a dashed outline = ONE DISC = $100M, labelled REVENUE / NET
                        LOSS from the arrival): 0.36 of the first sweeps in ink + $35.9M on "thirty-six", 0 STORES · RENTALS BY
                        MAIL on "no stores"; 0.57 of the second sweeps in hatched cerise + −$57.4M on "fifty-seven"
    C k=2  lines 35-37  CLOSE on a scene slate THE MEETING · 2000 / DALLAS / BLOCKBUSTER HQ that claps on "Dallas"; CLOSE
                        on a white card AS HE TELLS IT · NO RULES RULES (2020) / Reed Hastings / BLOCKBUSTER: 1,000× OUR SIZE
                        (reported speech, no quote marks: his exact wording is not in the sources; the line lands on
                        "thousand"); line 37 pulls back: one scale, 49.6 cases vs 0.36 of a disc; the card's line struck in
                        cerise on "more", REALLY: 138× (cerise) on "forty", the sliver ringed
    D k=3  lines 38-42  TAKE 1 slate (PER THE FOUNDERS' BOOKS) claps on "books"; the pitch drawn: BLOCKBUSTER and NETFLIX
                        boxes on "pitch", BUYS arrow on "buys", RUNS ONLINE / BLOCKBUSTER BRAND, RUNS THE STORES, THE
                        PRICE: $50M = half a disc on "fifty"; a name card John Antioco (BLOCKBUSTER'S CEO, no photo) on
                        "John"; a cerise NO stamp on "no"
    E k=4  lines 43-45  TAKE 2 slate (PER JOHN ANTIOCO) claps on "differ"; the same two boxes; a dashed box A SALE? crossed
                        out on "sale"; a PARTNERSHIP PITCH arrow (Netflix -> Blockbuster) on "partnership"; a quote slip
                        "off-the-cuff offer" (Next TV, 2022; a recreation) on "off-the-cuff"; SERIOUS TALKS: EARLY 2007 ·
                        HIS ACCOUNT with an arrow pointing on (forward in time) on "years"
    F k=5  lines 46-47  right: THE ASKING PRICE $50M (half a disc) vs NETFLIX'S LOSS, 2000 −$57.4M (0.57 of a disc, hatched
                        cerise) on their words, 2000 · DOT-COM BUST on "dot-com", a cerise RISKY stamp on "risky"; left:
                        TAKE 1 / TAKE 2 side by side (they clap again on "Both versions"), one cerise PASSED stamp across
                        both on "passed"; a cerise arrow out LEFT on "next" (the turn: TWO VERSIONS · ONE ANSWER: NO)
Every number comes from ctx.F (facts.py); facts land with ctx.Land (no roll). The meeting is told ONLY as two takes, each
with its source on screen. Camera keys: first L(30) + 0.55, last E(47) - 0.15.
"""
import kit
from kit import Node, Tag, Txt
from engine import PenMark, Stamp

from items import (ACCENT, ACCENT_DEEP, FILM_EDGE, INK, MUTE, Arrow, BigToken, NameCard, QuoteSlip, Slate, Sticker, Strike, Tokens)


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    # ================================================================ A  Blockbuster, 2000: size and late fees: 30-32
    ax, ay = ctx.st(3, 0)
    t5, t7, t_wp, t16 = W(30, "five"), W(30, "seven"), W(31, "Washington"), W(31, "sixteen")
    t8, t_late = W(32, "eight"), W(32, "late")
    cell, gap = 140, 28
    px0, base = ax - 1740, ay + 470                                 # the pile: 10 a row, 5 rows: x px0 .. px0 + 1652
    head("BLOCKBUSTER  ·  2000", px0, ay - 600, L(30) - 0.6, align="left")
    add(Txt(F.UNIT.replace("TOKEN", "CASE"), px0, ay - 430, 92, L(30) - 0.4, rgb=MUTE, align="left", track=0.08))
    pile = add(Tokens(px0, base, "case", 10, cell, L(30) - 0.6, gap=gap, ghost=(F.BB00_TOK, L(30) - 0.6, t5 + 0.7),
                      counts=[(t5 - 0.05, F.BB00_TOK, 0.9)], paint=[(0, F.LATE00_TOK, t16 - 0.02, "accent")]))
    assert pile.top_y() > ay - 360, pile.top_y()
    rx = ax + 100                                                   # the figures column
    add(Land(rx, ay - 330, 280, F.BB_REV[2000], t5 - 0.02, fmt=lambda v: F.BB00_S, align="left", spin_from=L(30) - 0.5))
    add(Txt("REVENUE", rx + tw(F.BB00_S, 280, 0.03) + 60, ay - 330, 110, t5 + 0.15, rgb=MUTE, align="left", track=0.08))
    add(Land(rx, ay - 40, 220, F.BB_STORES[2000], t7 - 0.02, fmt=lambda v: F.STORES00, align="left", spin_from=L(30) - 0.5))
    add(Txt("STORES", rx + tw(F.STORES00, 220, 0.03) + 55, ay - 40, 110, t7 + 0.15, rgb=MUTE, align="left", track=0.08))
    add(Land(rx, ay + 260, 240, F.BB_LATE_SHARE_2000, t16 - 0.02, fmt=lambda v: F.LATE00_PCT, rgb=ACCENT, align="left",
             spin_from=L(30) - 0.5))
    add(Txt("LATE FEES", rx + tw(F.LATE00_PCT, 240, 0.03) + 55, ay + 260, 120, t16 + 0.15, align="left", track=0.06))
    note(F.SRC_WP, rx, ay + 365, t_wp - 0.05, align="left")
    add(Land(rx, ay + 630, 240, F.late_2000, t8 - 0.02, fmt=lambda v: F.LATE00_S, rgb=ACCENT, align="left", hit=0.3,
             spin_from=L(30) - 0.5))
    add(Txt("LATE FEES, 2000", rx + tw(F.LATE00_S, 240, 0.03) + 55, ay + 630, 110, t8 + 0.2, align="left", track=0.06))
    assert rx + tw(F.LATE00_S, 240, 0.03) + 55 + tw("LATE FEES, 2000", 110, 0.06) < ax + 1780
    note(F.ESTIMATE, rx, ay + 745, t8 + 0.3, align="left")
    lx_, ly_ = pile.cell_xy(4)
    add(Sticker(lx_ + 70, base + 130, 160, t_late - 0.04, text="LATE", rot=-12))
    frame(L(30) + 0.55, ax + 0, ay + 0, SW, SH, rot=0.15, strength=0.2, light=(ax, ay), radius=2800)
    frame(t5 + 0.5, ax + 10, ay + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(ax - 600, ay - 100), radius=2500)
    frame(t7 + 0.5, ax + 20, ay + 5, SW, SH, zoom=Z * 1.025, rot=0.0, strength=0.2, light=(ax + 200, ay - 150), radius=2500)
    frame(t16 + 0.3, ax - 40, ay + 15, SW, SH, zoom=Z * 1.05, rot=-0.1, strength=0.2, light=(ax - 700, ay + 250), radius=2300)
    frame(t8 + 0.3, ax - 30, ay + 20, SW, SH, zoom=Z * 1.06, rot=-0.2, strength=0.2, light=(ax + 300, ay + 550), radius=2300)
    frame(E(32) - 0.1, ax - 20, ay + 20, SW, SH, zoom=Z * 1.065, rot=-0.25, strength=0.2, light=(ax - 600, ay + 400), radius=2400)

    # ================================================================ B  Netflix, 2000: a sliver and a loss: 33-34
    bx, by = ctx.st(3, 1)
    t36, t_ns, t57 = W(33, "thirty-six"), W(33, "no stores"), W(34, "fifty-seven")
    d_, dyc = 820, by - 80
    head("NETFLIX  ·  2000", bx - 1740, by - 600, L(33) - 0.7, align="left")
    add(BigToken(bx - 880, dyc, d_, t36 - 0.02, frac=F.NF00_TOK, t_ghost=L(33) - 0.7))
    add(BigToken(bx + 880, dyc, d_, t57 - 0.02, frac=F.LOSS00_TOK, style="loss", t_ghost=L(33) - 0.7))
    add(Txt(F.UNIT.replace("TOKEN", "DISC"), bx, dyc + 30, 92, L(33) - 0.5, rgb=MUTE, track=0.08))
    add(Land(bx - 880, by + 540, 200, F.NF_REV_2000, t36 - 0.02, fmt=lambda v: F.NF00_S, spin_from=L(33) - 0.6))
    add(Txt("REVENUE", bx - 880, by + 650, 92, L(33) - 0.6, rgb=MUTE, track=0.1))
    add(Land(bx + 880, by + 540, 200, F.NF_LOSS_2000, t57 - 0.02, fmt=lambda v: F.NF00_LOSS_S, rgb=ACCENT, hit=0.3,
             spin_from=L(33) - 0.6))
    add(Txt("NET LOSS", bx + 880, by + 650, 92, L(33) - 0.6, rgb=MUTE, track=0.1))
    add(Txt(f"{F.NF_STORES00} STORES", bx + 1740, by - 560, 170, t_ns - 0.03, align="right", track=0.05))
    add(Txt("RENTALS BY MAIL", bx + 1740, by - 450, 92, t_ns + 0.2, rgb=MUTE, align="right", track=0.08))
    note(F.SRC_S1, bx, by + 760, L(33) - 0.3)
    frame(L(33) + 0.45, bx + 0, by + 0, SW, SH, rot=0.15, strength=0.2, light=(bx - 700, by - 50), radius=2500)
    frame(t36 + 0.4, bx - 10, by + 5, SW, SH, zoom=Z * 1.02, rot=0.05, strength=0.2, light=(bx - 800, by), radius=2400)
    frame(t_ns + 0.3, bx + 5, by + 5, SW, SH, zoom=Z * 1.03, rot=-0.05, strength=0.2, light=(bx + 200, by - 200), radius=2800)
    frame(t57 + 0.3, bx + 20, by + 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, light=(bx + 800, by), radius=2400)
    frame(E(34) - 0.1, bx + 30, by + 15, SW, SH, zoom=Z * 1.05, rot=-0.2, strength=0.2, light=(bx + 600, by + 100), radius=2600)

    # ================================================================ C  Dallas; "a thousand times"; really 138×: 35-37
    cx, cy = ctx.st(3, 2)
    t_dal, t_more, t_40 = W(35, "Dallas"), W(37, "more"), W(37, "forty")
    sl_x, sl_y = cx - 850, cy - 300
    add(Slate(sl_x, sl_y, 1400, 600, L(35) - 0.5, kicker="THE MEETING  ·  2000", title="DALLAS", sub="BLOCKBUSTER HQ",
              t_clap=t_dal - 0.03, rot=-1.2, sizes=(0.13, 0.36, 0.15)))
    q_x, q_y = cx + 900, cy - 290
    # his line, told as reported speech on a card (NOT a verbatim quote slip: the exact wording is not in the sources)
    t_thou = W(36, "thousand")
    ls_, cw_ = 118, 1560
    card = add(NameCard(q_x, q_y, cw_, 660, L(36) - 0.15, kicker=F.SRC_SIZE_CARD, name="Reed Hastings", name_size=165,
                        line_size=ls_, lines=[(F.SIZE_LINE, t_thou - 0.05, ACCENT_DEEP)], rot=0.6))
    assert card.spare(res) >= 0.06, card.spare(res)
    pad_ = cw_ * 0.08
    ks_ = min(ls_ * 0.82, kit.fit(res, F.SRC_SIZE_CARD, cw_ - 2 * pad_, "cond", 0.08))
    ly_ = q_y - 330 + 660 * 0.11 + ks_ + 165 * 1.02 + ls_ * 0.5 + ls_ * 1.36           # the line's baseline (NameCard layout)
    lsz_ = min(ls_, kit.fit(res, F.SIZE_LINE, cw_ - 2 * pad_, "cond", 0.04))
    lx0_ = q_x - cw_ / 2 + pad_
    # line 37 (the pull-back): one scale, 2000 revenue
    cell2, gap2 = 48, 10
    bp0, bbase = cx - 1700, cy + 580
    t_sc = L(37) - 0.15
    add(Txt("BLOCKBUSTER  ·  " + F.BB00_S, bp0, cy + 400, 100, t_sc, align="left", track=0.06))
    add(Tokens(bp0, bbase, "case", 25, cell2, t_sc, gap=gap2, counts=[(t_sc, F.BB00_TOK, 0.5)], sfx=False))
    nfx = bp0 + 25 * (cell2 + gap2) + 90
    nf = add(Tokens(nfx, bbase, "disc", 1, cell2, t_sc, gap=gap2, counts=[(t_sc + 0.3, F.NF00_TOK, 0.2)], sfx=False))
    add(Txt("NETFLIX  ·  " + F.NF00_S, nfx - 20, cy + 400, 100, t_sc + 0.3, align="left", track=0.06))
    sx_, sy_ = nf.cell_xy(0)
    add(PenMark("ellipse", sx_, sy_, 170, 150, t_in=t_40 + 0.05, dur=0.4, width=12, seed=21, rgb=ACCENT))
    sc_x = cx + 1180
    add(Strike(lx0_ - 20, ly_ - lsz_ * 0.75, lx0_ + tw(F.SIZE_LINE, lsz_) + 20, ly_ + lsz_ * 0.05, t_more - 0.03, dur=0.3, width=22))
    add(Txt("REALLY:", sc_x, cy + 330, 120, t_more + 0.1, rgb=MUTE, track=0.08))
    add(Land(sc_x, cy + 640, 330, F.size_ratio, t_40 - 0.02, fmt=lambda v: F.X_SIZE, rgb=ACCENT, hit=0.3, spin_from=t_sc))
    note("BY REVENUE, 2000", sc_x, cy + 750, t_40 + 0.2)
    cam(L(35) + 0.45, sl_x, sl_y - 10, 1.55, 0.2, radius=1500, strength=0.15, light=(sl_x, sl_y))           # close: the slate
    cam(t_dal + 0.3, sl_x + 10, sl_y - 5, 1.58, 0.1, radius=1500, strength=0.15, light=(sl_x, sl_y))
    cam(L(36) + 0.6, q_x + 130, q_y + 10, 1.68, -0.1, radius=1500, strength=0.15, light=(q_x, q_y))           # close: the quote
    cam(E(36) - 0.15, q_x + 140, q_y + 15, 1.72, -0.15, radius=1500, strength=0.15, light=(q_x, q_y))
    frame(L(37) + 0.35, cx + 0, cy + 0, SW, SH, rot=-0.1, strength=0.2, light=(cx + 300, cy + 450), radius=2600)
    frame(E(37) - 0.1, cx + 15, cy + 10, SW, SH, zoom=Z * 1.02, rot=-0.2, strength=0.2, light=(sc_x - 200, cy + 450), radius=2500)

    # ================================================================ D  TAKE 1: the founders' books: 38-42
    dx, dy = ctx.st(3, 3)
    t_books, t_pitch, t_buys = W(38, "books"), W(38, "pitch"), W(39, "buys")
    t_onl, t_name, t_sto, t_50 = W(39, "online"), W(39, "name"), W(40, "stores"), W(40, "fifty")
    t_ceo, t_john, t_str, t_no = W(41, "chief"), W(41, "John"), W(41, "struggling"), W(42, "no")
    take_kw = dict(kicker="THE 2000 MEETING", sub_rgb=INK, sizes=(0.15, 0.36, 0.16))
    add(Slate(dx - 1100, dy - 270, 1150, 600, L(38) - 0.6, title="TAKE 1", sub="PER THE FOUNDERS' BOOKS", t_clap=t_books - 0.03,
              rot=-1.5, **take_kw))
    note("TAKE 1, SOURCES: " + " · ".join(F.SRC_TAKE1), dx, dy + 750, L(38) - 0.3, max_w=3300)
    bbx, nnx, ny_ = dx + 180, dx + 1320, dy - 430                   # the two boxes (the same in TAKE 2)
    box_kw = dict(rgb=MUTE, title_size=100, radius=30)
    add(Node(bbx, ny_, 820, 250, t_pitch - 0.05, title="BLOCKBUSTER", **box_kw))
    add(Node(nnx, ny_, 820, 250, t_pitch + 0.1, title="NETFLIX", **box_kw))
    add(Arrow((bbx + 430, ny_), (nnx - 440, ny_), t_buys - 0.1, dur=0.35, width=18, head=70, rgb=INK, sfx=True))
    add(Txt("BUYS", (bbx + nnx) / 2, ny_ - 60, 110, t_buys - 0.02, track=0.08))
    add(Txt("RUNS ONLINE", nnx, ny_ + 270, 120, t_onl - 0.05, track=0.06))
    add(Txt("BLOCKBUSTER BRAND", nnx, ny_ + 385, 92, t_name - 0.1, rgb=MUTE, track=0.08))
    add(Txt("RUNS THE STORES", bbx, ny_ + 270, 120, t_sto - 0.05, track=0.06))
    pr_y = dy + 300
    add(Txt("THE PRICE", dx + 250, pr_y - 250, 100, t_50 - 0.6, rgb=MUTE, align="left", track=0.08))
    add(Land(dx + 250, pr_y, 280, F.OFFER, t_50 - 0.02, fmt=lambda v: F.OFFER_S, rgb=ACCENT, align="left", hit=0.3))
    add(BigToken(dx + 1050, pr_y - 100, 300, t_50 + 0.05, frac=F.OFFER_TOK, sweep=0.35))
    add(Txt("HALF A DISC", dx + 1050, pr_y + 150, 92, t_50 + 0.25, rgb=MUTE, track=0.08))
    add(NameCard(dx - 1100, dy + 400, 1150, 520, t_ceo - 0.1, kicker="BLOCKBUSTER'S CEO", name="John Antioco",
                 t_name=t_john - 0.05, name_size=150, line_size=96, lines=[("IN RANDOLPH'S ACCOUNT", t_str)], rot=-1.0))
    add(Stamp("NO", (bbx + nnx) / 2, ny_ - 10, size=250, rot=-9, t_in=t_no - 0.03, rgb=ACCENT))   # on the BUYS arrow
    frame(L(38) + 0.45, dx + 0, dy + 0, SW, SH, rot=0.15, strength=0.2, light=(dx - 1100, dy - 300), radius=2200)
    frame(t_pitch + 0.4, dx + 10, dy + 0, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(dx + 300, dy - 300), radius=2600)
    frame(t_onl + 0.3, dx + 60, dy - 10, SW, SH, zoom=Z * 1.04, rot=-0.05, strength=0.2, light=(nnx - 200, dy - 250), radius=2300)
    frame(t_sto + 0.3, dx + 80, dy + 0, SW, SH, zoom=Z * 1.05, rot=-0.1, strength=0.2, light=(bbx + 300, dy - 150), radius=2300)
    frame(t_50 + 0.3, dx + 90, dy + 20, SW, SH, zoom=Z * 1.055, rot=-0.15, strength=0.2, light=(dx + 800, pr_y - 100), radius=2200)
    frame(t_john + 0.3, dx + 20, dy + 25, SW, SH, zoom=Z * 1.04, rot=-0.1, strength=0.2, light=(dx - 1100, dy + 350), radius=2200)
    frame(t_no + 0.25, dx + 30, dy + 10, SW, SH, zoom=Z * 1.05, rot=0.0, strength=0.2, light=(dx + 500, dy - 150), radius=2600)
    frame(E(42) - 0.1, dx + 35, dy + 10, SW, SH, zoom=Z * 1.055, rot=0.05, strength=0.2, light=(dx + 500, dy - 150), radius=2700)

    # ================================================================ E  TAKE 2: Antioco's account: 43-45
    ex, ey = ctx.st(3, 4)
    t_dif, t_meet, t_sale = W(43, "differ"), W(43, "meeting"), W(43, "sale")
    t_part, t_cuff, t_yrs = W(44, "partnership"), W(44, "off-the-cuff"), W(45, "years")
    add(Slate(ex - 1100, ey - 270, 1150, 600, L(43) - 0.6, title="TAKE 2", sub="PER JOHN ANTIOCO", t_clap=t_dif - 0.03, rot=1.5,
              **take_kw))
    note("TAKE 2, SOURCE: " + F.SRC_ANTIOCO, ex, ey + 750, L(43) - 0.3, max_w=3300)
    bbx2, nnx2 = ex + 180, ex + 1320
    add(Node(bbx2, ny_ - dy + ey, 820, 250, L(43) - 0.5, title="BLOCKBUSTER", **box_kw))
    add(Node(nnx2, ny_ - dy + ey, 820, 250, L(43) - 0.4, title="NETFLIX", **box_kw))
    ny2 = ny_ - dy + ey
    add(Node((bbx2 + nnx2) / 2, ey - 110, 760, 230, t_meet - 0.1, title="A SALE?", kind="dashed", rgb=MUTE, title_size=110, radius=30,
             cross_t=t_sale + 0.05))
    add(Arrow((nnx2 - 440, ny2 + 40), (bbx2 + 430, ny2 + 40), t_part - 0.15, dur=0.35, width=16, head=64, rgb=INK, sfx=True))
    add(Txt("PARTNERSHIP PITCH", (bbx2 + nnx2) / 2, ny2 - 180, 110, t_part - 0.05, track=0.06))
    cq = add(QuoteSlip(ex + 760, ey + 400, 1300, 460, t_cuff - 0.12, lines=[F.Q_OFF_CUFF],
                       source=F.SRC_ANTIOCO.replace(", AS REPORTED", "\nAS REPORTED"), size=130, rot=-1.2, src_size=70))
    assert cq.spare(res) > 0.3 * 130, cq.spare(res)
    ar_y = ey + 430
    add(Txt("SERIOUS TALKS: " + F.TALKS_LATER, ex - 1700, ar_y - 120, 120, t_yrs - 0.05, align="left", track=0.06))
    add(Txt("HIS ACCOUNT", ex - 1700, ar_y + 120, 92, t_yrs + 0.15, rgb=MUTE, align="left", track=0.1))
    add(Arrow((ex - 300, ar_y), (ex - 1700, ar_y), t_yrs - 0.1, dur=0.5, width=16, head=64, rgb=INK, sfx=True))
    frame(L(43) + 0.45, ex + 0, ey + 0, SW, SH, rot=-0.15, strength=0.2, light=(ex - 1100, ey - 300), radius=2200)
    frame(t_meet + 0.2, ex + 20, ey + 0, SW, SH, zoom=Z * 1.02, rot=-0.05, strength=0.2, light=(ex + 700, ey - 250), radius=2400)
    frame(t_part + 0.3, ex + 50, ey + 10, SW, SH, zoom=Z * 1.04, rot=0.05, strength=0.2, light=(ex + 750, ey - 300), radius=2300)
    frame(t_cuff + 0.3, ex + 60, ey + 15, SW, SH, zoom=Z * 1.05, rot=0.1, strength=0.2, light=(ex + 760, ey + 350), radius=2100)
    frame(t_yrs + 0.3, ex + 20, ey + 15, SW, SH, zoom=Z * 1.055, rot=0.15, strength=0.2, light=(ex - 1000, ey + 400), radius=2300)
    frame(E(45) - 0.1, ex + 10, ey + 15, SW, SH, zoom=Z * 1.06, rot=0.2, strength=0.2, light=(ex - 900, ey + 350), radius=2400)

    # ================================================================ F  fair to Blockbuster; both takes: passed: 46-47
    fx, fy = ctx.st(3, 5)
    t_f50, t_ml, t_dot, t_risk = W(46, "fifty"), W(46, "money-losing"), W(46, "dot-com"), W(46, "risky")
    t_both, t_ver, t_pass, t_next = W(47, "Both"), W(47, "versions"), W(47, "passed"), W(47, "next")
    # right half (line 46): the price vs Netflix's 2000 loss, at one scale
    tk_y, d2 = fy - 130, 640
    add(BigToken(fx + 520, tk_y, d2, t_f50 - 0.02, frac=F.OFFER_TOK, t_ghost=L(46) - 0.6))
    add(BigToken(fx + 1330, tk_y, d2, t_ml - 0.02, frac=F.LOSS00_TOK, style="loss", t_ghost=L(46) - 0.6))
    add(Land(fx + 520, fy + 400, 200, F.OFFER, t_f50 - 0.02, fmt=lambda v: F.OFFER_S, spin_from=L(46) - 0.5))
    add(Txt("THE ASKING PRICE", fx + 520, fy + 500, 92, L(46) - 0.5, rgb=MUTE, track=0.08))
    add(Land(fx + 1330, fy + 400, 200, F.NF_LOSS_2000, t_ml - 0.02, fmt=lambda v: F.NF00_LOSS_S, rgb=ACCENT, spin_from=L(46) - 0.5))
    add(Txt("NETFLIX'S LOSS, 2000", fx + 1330, fy + 500, 92, L(46) - 0.5, rgb=MUTE, track=0.08))
    add(Tag(F.DOTCOM, fx + 925, fy + 590, 100, t_dot - 0.05, rgb=FILM_EDGE, text_rgb=INK))
    add(Stamp("RISKY", fx + 925, fy - 560, size=170, rot=-7, t_in=t_risk - 0.03, rgb=ACCENT))
    # left half (line 47): both takes, one answer
    for k, (x_, title, sub, rot_, tc) in enumerate(((fx - 1320, "TAKE 1", "PER THE FOUNDERS", -1.5, t_both),
                                                    (fx - 450, "TAKE 2", "PER ANTIOCO", 1.5, t_ver))):
        add(Slate(x_, fy - 100, 850, 470, L(46) - 0.6 + 0.1 * k, kicker="THE 2000 MEETING", title=title, sub=sub, t_clap=tc - 0.03,
                  rot=rot_, sub_rgb=INK, sizes=(0.15, 0.36, 0.16)))
    head("BOTH TAKES", fx - 1740, fy - 600, L(46) - 0.6, align="left")
    add(Stamp("PASSED", fx - 885, fy - 90, size=240, rot=-7, t_in=t_pass - 0.03, rgb=ACCENT))
    add(Arrow((fx - 300, fy + 480), (fx - 2150, fy + 480), t_next - 0.1, dur=0.6, width=22, head=95, rgb=ACCENT, sfx=True))
    frame(L(46) + 0.45, fx + 0, fy + 0, SW, SH, rot=0.1, strength=0.2, light=(fx + 900, fy - 100), radius=2300)
    frame(t_ml + 0.3, fx + 20, fy + 5, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, light=(fx + 1000, fy), radius=2300)
    frame(t_risk + 0.2, fx + 30, fy + 10, SW, SH, zoom=Z * 1.045, rot=-0.1, strength=0.2, light=(fx + 900, fy - 100), radius=2400)
    frame(t_ver + 0.3, fx - 10, fy + 10, SW, SH, zoom=Z * 1.05, rot=-0.15, strength=0.2, light=(fx - 900, fy - 100), radius=2300)
    frame(t_pass + 0.3, fx - 25, fy + 15, SW, SH, zoom=Z * 1.06, rot=-0.2, strength=0.2, light=(fx - 900, fy - 50), radius=2300)
    frame(E(47) - 0.15, fx - 40, fy + 15, SW, SH, zoom=Z * 1.065, rot=-0.25, strength=0.2, light=(fx - 1100, fy + 300), radius=2600)
