"""Chapter 2  REEL 2 · THE LATE FEE  (lines 17-29).  Run 2 of the film (y = 3000); visited LEFT -> RIGHT.

Stations (frames; ctx.st(2, k), k = 0..5 in visiting order: x = 0, 4600, 9200, 13800, 18400, 23000):
    A k=0  lines 17-19  the store model: P02 (a Blockbuster store) big and centred, a tag THE STORE MODEL on "old"; on
                        "drove" it slides left and shrinks (the editor makes room) and a short strip of film whose frames
                        are DAYS runs on (items.DayStrip): RENT on "picked", NIGHT 1-3 on "few nights" (AT HOME), a dashed
                        DUE BACK line on "return", a cerise LATE frame on "late", a cerise + FEE sticker on "extra"
    B k=1  lines 20-22  BLOCKBUSTER'S REVENUE · JAN–MAR 1999 as ONE ROW of cases (ONE TOKEN = $100M): 11.1 dashed
                        skeletons fill on "big money" (≈ $1.11B, implied); FORM 10-Q tag on "filing"; 1.8 of the cases turn
                        cerise + 16.1% LATE FEES on "sixteen"; $179.4M IN LATE FEES on "hundred"; a bracket 3 MONTHS on "three"
    C k=2  lines 23-24  a big cerise LATE FEE sticker slaps on "hated"; a typeset excerpt of the 2006 10-K (a recreation)
                        whose words "our most prevalent customer complaint" get a cerise highlight from "most prevalent"
    D k=3  lines 25-26  NETFLIX: SEPT 1999 on "September", A SUBSCRIPTION tag on "subscription", $19.95 (cerise) on
                        "nineteen", A MONTH on "month"; one drawn mailer from the arrival, two more fan out on "three": 3 OUT
                        AT ONCE
    E k=4  lines 27-28  a typeset excerpt of Netflix's S-1 (a recreation): "no due dates, late fees or shipping charges",
                        a cerise underline on each spoken "No" (close-up); then the loop on the right: KEEP IT on "Keep",
                        MAIL IT BACK on "Send", NEXT DVD SHIPS on "next", the loop closes round $19.95 A MONTH on "arrives"
    F k=5  line 29      the LATE FEE sticker flips over on "became": ZERO LATE FEES (BLOCKBUSTER'S FEE -> NETFLIX'S SELLING
                        POINT); a cerise arrow out RIGHT on "point" to the reel's tail (the turn: tape note LATE FEES ·
                        16.1% OF REVENUE, the loop, REEL 3's slate claps)
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll). Camera keys: first L(17) + 0.55, last
E(29) - 0.15 (stage 2: a softer move into the turn).
"""
import kit
from kit import Tag, Txt
from engine import PenMark, Print

from items import (ACCENT, FILM_EDGE, INK, MUTE, Arrow, Bracket, DayStrip, Excerpt, Grow, LoopArrow, Mailer, Marker, Shift,
                   Sticker, Tokens)


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    # ================================================================ A  the store model; a rental, day by day: 17-19
    ax, ay = ctx.st(2, 0)
    t_slide = W(18, "drove") - 0.05                                 # the print slides aside as "you drove to the store"
    px_, py_, pw_ = ax - 1000, ay + 10, 1440                        # P02's final place (left half)
    p2 = Print("P02", px_, py_, pw_, rot=-1.0, t_in=L(17) - 0.8, border=0.0, pin=False)
    tag = Tag("THE STORE MODEL", px_ - pw_ / 2 + 50, py_ + 400, 100, W(17, "old") - 0.1, rgb=FILM_EDGE, text_rgb=INK, align="left")
    big = kit.Group([p2, tag])
    add(Shift(Grow(big, px_, py_, s0=1.25, s1=1.0, t0=t_slide, dur=0.65), a=(ax - px_, 0), b=(0, 0), t0=t_slide, dur=0.65))
    add(Txt("A BLOCKBUSTER STORE  ·  SHIRLEY, UK", px_ - pw_ / 2, py_ + 690, 92, W(18, "store") + 0.15, rgb=MUTE, align="left",
            track=0.06))
    # the rental as a strip of film whose frames are days (an example: the voice says "a few nights")
    t_pick, t_few = W(18, "picked"), W(18, "few")
    t_ret, t_late, t_extra = W(19, "return"), W(19, "late"), W(19, "extra")
    sx0, sy0 = ax - 80, ay + 60
    days = add(DayStrip(sx0, sy0, [
        dict(t=t_pick - 0.03, icon="case", text="RENT"),
        dict(t=t_few - 0.05, icon="moon", text="NIGHT 1"),
        dict(t=t_few + 0.1, icon="moon", text="NIGHT 2"),
        dict(t=t_few + 0.25, icon="moon", text="NIGHT 3"),
        dict(t=t_late - 0.03, icon="moon", text="LATE", style="accent"),
    ], t_pick - 0.03, cw=320, ch=420, gap=30, due=dict(after=3, t=t_ret - 0.05, label="DUE BACK", size=92)))
    head("ONE RENTAL  ·  AN EXAMPLE", sx0, ay - 600, t_pick, align="left")
    add(Bracket(days.cell_x(1) - 160, days.cell_x(3) + 160, sy0 + 396, t_few + 0.35, tick=-50, rgb=INK, width=10, sfx=False))
    add(Txt("AT HOME", days.cell_x(2), sy0 + 530, 110, t_few + 0.45, track=0.08))
    add(Sticker(days.cell_x(4) + 30, sy0 + 440, 175, t_extra - 0.04, text="+ FEE", rot=-10))
    assert days.right() < ax + 1780, days.right()
    # camera: close on the centred print (line 17), pull back as it slides; the light walks along the days
    za = frame(L(17) + 0.55, ax, ay + 10, 1800, 1500, rot=0.2, strength=0.16, light=(ax, ay), radius=2200)
    frame(t_slide - 0.1, ax + 5, ay + 15, 1800, 1500, zoom=za * 1.02, rot=0.1, strength=0.16, light=(ax, ay), radius=2200)
    frame(t_slide + 0.7, ax + 0, ay + 5, SW, SH, rot=0.0, strength=0.2, light=(sx0 + 300, sy0), radius=2500)
    frame(t_few + 0.4, ax + 15, ay + 5, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(days.cell_x(2), sy0), radius=2400)
    frame(t_ret + 0.3, ax + 30, ay + 10, SW, SH, zoom=Z * 1.035, rot=-0.15, strength=0.2, light=(days.cell_x(3) + 150, sy0), radius=2300)
    frame(E(19) - 0.1, ax + 45, ay + 15, SW, SH, zoom=Z * 1.05, rot=-0.25, strength=0.2, light=(days.cell_x(4), sy0 + 150), radius=2200)

    # ================================================================ B  Q1 1999: 16.1% of revenue was late fees: 20-22
    bx, by = ctx.st(2, 1)
    t_big, t_fil, t_16 = W(20, "big"), W(21, "filing"), W(21, "sixteen")
    t_180, t_3 = W(22, "hundred"), W(22, "three")
    cell, gap = 220, 36
    rx0, base = bx - 1518, by + 130                                 # ONE ROW of 12 cells: x rx0 .. rx0 + 3036
    head("BLOCKBUSTER'S REVENUE  ·  JAN–MAR 1999", rx0, by - 600, L(20) - 0.6, align="left")
    row = add(Tokens(rx0, base, "case", 12, cell, L(20) - 0.6, gap=gap, ghost=(F.Q99_TOK, L(20) - 0.6, t_big + 0.5),
                     counts=[(t_big - 0.05, F.Q99_TOK, 0.7)], paint=[(0, F.LATE99_TOK, t_16 - 0.02, "accent")]))
    assert abs(row.width() - 3036) < 1
    add(Txt("ALL REVENUE", rx0 + row.width(), by - 330, 92, t_big + 0.2, rgb=MUTE, align="right", track=0.08))
    add(Land(rx0 + row.width(), by - 150, 170, F.Q99_REV, t_big + 0.3, fmt=lambda v: F.Q99_S, align="right", spin_from=L(20) - 0.5))
    add(Tag("BLOCKBUSTER FORM 10-Q", rx0 + row.width(), by - 645, 92, t_fil - 0.05, rgb=FILM_EDGE, text_rgb=INK, align="right"))
    add(Land(rx0, by - 230, 300, F.BB_LATE_SHARE_Q1_99, t_16 - 0.02, fmt=lambda v: F.LATE99_PCT, rgb=ACCENT, align="left", hit=0.3,
             spin_from=L(20) - 0.5))
    add(Txt("LATE FEES", rx0 + tw(F.LATE99_PCT, 300, 0.03) + 70, by - 230, 130, t_16 + 0.15, align="left", track=0.06))
    add(Bracket(rx0, rx0 + F.LATE99_TOK * row.pitch - gap, by - 145, t_16 + 0.1, tick=45, width=12))
    add(Land(rx0, by + 440, 220, F.BB_LATE_Q1_99, t_180 - 0.02, fmt=lambda v: F.LATE99_S, rgb=ACCENT, align="left"))
    add(Txt("IN LATE FEES", rx0 + tw(F.LATE99_S, 220, 0.03) + 60, by + 440, 110, t_180 + 0.2, align="left", track=0.06))
    add(Bracket(rx0, rx0 + F.Q99_TOK * row.pitch - gap, base + 60, t_3 - 0.05, tick=-50, rgb=INK, width=10, sfx=False))
    add(Txt(f"{F.MONTHS_Q} MONTHS  ·  JAN · FEB · MAR", bx + 800, base + 230, 120, t_3, align="center", track=0.06))
    note(F.SRC_10Q + "  ·  TOTAL IMPLIED: " + F.Q99_IMPLIED + "  ·  " + F.UNIT, bx, by + 750, t_fil, max_w=3200)
    frame(L(20) + 0.45, bx + 0, by + 0, SW, SH, rot=0.15, strength=0.2, light=(bx, by), radius=2600)
    frame(t_big + 0.6, bx + 10, by + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(bx, by), radius=2700)
    frame(t_16 + 0.3, bx - 20, by + 5, SW, SH, zoom=Z * 1.04, rot=-0.05, strength=0.2, light=(rx0 + 500, by - 50), radius=2200)
    frame(t_180 + 0.3, bx - 30, by + 15, SW, SH, zoom=Z * 1.05, rot=-0.15, strength=0.2, light=(rx0 + 700, by + 300), radius=2300)
    frame(E(22) - 0.1, bx - 25, by + 20, SW, SH, zoom=Z * 1.055, rot=-0.2, strength=0.2, light=(bx, by + 200), radius=2800)

    # ================================================================ C  customers hated them; the 10-K's words: 23-24
    cx, cy = ctx.st(2, 2)
    t_hated, t_rep, t_most = W(23, "hated"), W(24, "annual"), W(24, "most")
    add(Sticker(cx - 1000, cy - 120, 440, t_hated - 0.04, text="LATE\nFEE", rot=-10))
    ex_ = add(Excerpt(cx + 820, cy - 40, 1720, 1180, L(23) - 0.7, kicker=F.SRC_10K06 + "\nTYPESET EXCERPT · A RECREATION",
                      text="… " + F.Q_COMPLAINT + " …", size=135, rows_before=1, rows_after=1, rot=1.0, lead=135 * 1.3))
    assert ex_.margin(res) >= 0.07, ex_.margin(res)
    for (qx, qy), w_ in ex_.spans(res, F.Q_COMPLAINT):
        add(Marker(qx, qy, w_, 150, t_most - 0.05, dur=0.75, rot=1.0))
    note("IN ITS OWN WORDS, ON LATE FEES", cx + 820, cy + 740, t_rep + 0.2, max_w=1800)
    frame(L(23) + 0.45, cx - 20, cy + 0, SW, SH, rot=0.2, strength=0.2, light=(cx - 1000, cy - 100), radius=2200)
    frame(t_hated + 0.4, cx - 10, cy + 5, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, light=(cx - 700, cy - 80), radius=2400)
    frame(t_rep + 0.3, cx + 140, cy - 10, SW, SH, zoom=Z * 1.05, rot=-0.05, strength=0.2, light=(cx + 820, cy - 40), radius=2100)
    frame(E(24) - 0.1, cx + 170, cy - 5, SW, SH, zoom=Z * 1.07, rot=-0.15, strength=0.2, light=(cx + 820, cy + 50), radius=2000)

    # ================================================================ D  Sept 1999: the subscription: 25-26
    dx, dy = ctx.st(2, 3)
    t_sep, t_sub = W(25, "September"), W(25, "subscription")
    t_19, t_mo, t_three = W(26, "nineteen"), W(26, "month"), W(26, "three")
    lx = dx - 1700
    head("NETFLIX", lx, dy - 600, L(25) - 0.6, align="left")
    add(Land(lx, dy - 330, 240, 1999, t_sep - 0.02, fmt=lambda v: F.SUB_LAUNCH, align="left", spin_from=L(25) - 0.5))
    add(Tag("A SUBSCRIPTION", lx, dy - 220, 110, t_sub - 0.05, rgb=FILM_EDGE, text_rgb=INK, align="left"))
    add(Land(lx, dy + 330, 420, F.NF_PRICE_1999, t_19 - 0.02, fmt=lambda v: F.PRICE_S, rgb=ACCENT, align="left", hit=0.3,
             spin_from=L(25) - 0.5))
    add(Txt("A MONTH", lx + tw(F.PRICE_S, 420, 0.03) + 70, dy + 330, 150, t_mo - 0.05, align="left", track=0.06))
    note(F.SRC_S1_SUB + "  ·  ILLUSTRATED MAILERS", lx, dy + 750, L(25) - 0.3, align="left")
    add(Mailer(dx + 560, dy - 330, 900, t_three + 0.02, rot=-6.0))
    add(Mailer(dx + 1220, dy + 190, 900, t_three + 0.16, rot=-3.0))
    add(Mailer(dx + 890, dy - 70, 900, L(25) - 0.6, rot=3.0))       # one mailer from the arrival; two more fan out on "three"
    add(Txt(f"{F.TITLES_OUT} OUT AT ONCE", dx + 890, dy + 660, 140, t_three + 0.3, track=0.06))
    frame(L(25) + 0.45, dx + 0, dy + 0, SW, SH, rot=0.15, strength=0.2, light=(lx + 500, dy - 300), radius=2200)
    frame(t_sub + 0.2, dx + 10, dy + 5, SW, SH, zoom=Z * 1.02, rot=0.05, strength=0.2, light=(lx + 500, dy - 200), radius=2300)
    frame(t_19 + 0.3, dx + 5, dy + 10, SW, SH, zoom=Z * 1.035, rot=-0.05, strength=0.2, light=(lx + 600, dy + 200), radius=2300)
    frame(t_three + 0.35, dx + 30, dy + 10, SW, SH, zoom=Z * 1.045, rot=-0.15, strength=0.2, light=(dx + 890, dy), radius=2400)
    frame(E(26) - 0.15, dx + 40, dy + 15, SW, SH, zoom=Z * 1.05, rot=-0.2, strength=0.2, light=(dx + 600, dy + 100), radius=2600)

    # ================================================================ E  no due dates, no late fees; the loop: 27-28
    ex, ey = ctx.st(2, 4)
    t_no = [W(27, "No", nth=k) for k in range(3)]
    s1 = add(Excerpt(ex - 820, ey - 60, 1700, 1150, L(27) - 0.9, kicker=F.SRC_S1 + "\nTYPESET EXCERPT · A RECREATION",
                     text="… " + F.Q_SUBSCRIPTION + " …", size=130, rows_before=1, rows_after=1, rot=-1.0, lead=130 * 1.3))
    assert s1.margin(res) >= 0.07, s1.margin(res)
    for k, ph in enumerate(("no due dates", "late fees", "shipping charges")):
        for (qx, qy), w_ in s1.spans(res, ph):
            add(PenMark("underline", qx, qy + 130 * 0.5, w_ + 30, 30, t_in=t_no[k] + 0.02, dur=0.3, width=16, seed=11 + k, rot=-1.0,
                        rgb=ACCENT))
    # the loop: keep it -> mail it back -> next one ships -> (keep it), round the same monthly price
    t_keep, t_send, t_next, t_arr = W(28, "Keep"), W(28, "Send"), W(28, "next"), W(28, "arrives")
    ox_, oy_, r_ = ex + 960, ey + 10, 500
    import math
    pt = lambda deg: (ox_ + r_ * math.cos(math.radians(deg)), oy_ + r_ * math.sin(math.radians(deg)))   # noqa: E731
    for (deg, text, t_) in ((-90, "KEEP IT", t_keep), (30, "MAIL IT BACK", t_send), (150, "NEXT DVD SHIPS", t_next)):
        x_, y_ = pt(deg)
        add(Tag(text, x_, y_ - 70, 112, t_ - 0.05, rgb=FILM_EDGE, text_rgb=INK))
    add(LoopArrow(ox_, oy_, r_, -58, 62, t_send - 0.1, dur=0.45, width=16, head=60, rgb=INK))
    add(LoopArrow(ox_, oy_, r_, 64, 52, t_next - 0.1, dur=0.4, width=16, head=60, rgb=INK))
    add(LoopArrow(ox_, oy_, r_, 186, 52, t_arr - 0.05, dur=0.4, width=16, head=60, rgb=INK))
    add(Txt(F.SUB_PRICE_S, ox_, oy_ + 10, 130, t_arr + 0.2, track=0.05))
    add(Txt("THE SAME EVERY MONTH", ox_, oy_ + 115, 90, t_arr + 0.3, rgb=MUTE, track=0.06))
    note(F.SRC_S1_SUB + "  ·  LOOP DRAWN FOR THIS VIDEO", ex + 960, ey + 750, t_keep, max_w=1600)
    assert pt(30)[0] + tw("MAIL IT BACK", 112, 0.06) / 2 + 60 < ex + 1780
    ze = frame(L(27) + 0.1, ex - 650, ey - 40, 1750, 1220, zoom=1.15, rot=0.2, radius=1700, strength=0.16, light=(ex - 900, ey - 60))
    frame(t_no[1] + 0.2, ex - 645, ey - 38, 1750, 1220, zoom=ze * 1.012, rot=0.1, radius=1700, strength=0.16, light=(ex - 800, ey - 20))
    frame(t_no[2] + 0.5, ex - 640, ey - 35, 1750, 1220, zoom=ze * 1.025, rot=0.0, radius=1700, strength=0.16, light=(ex - 700, ey + 20))
    frame(L(28) - 0.2, ex - 635, ey - 33, 1750, 1220, zoom=ze * 1.03, rot=0.0, radius=1700, strength=0.16, light=(ex - 700, ey + 20))
    frame(L(28) + 0.45, ex + 0, ey - 10, SW, SH, rot=-0.05, strength=0.2, light=(ox_, oy_ - 300), radius=2300)
    frame(t_next + 0.2, ex + 15, ey - 5, SW, SH, zoom=Z * 1.025, rot=-0.15, strength=0.2, light=(ox_, oy_ + 100), radius=2300)
    frame(E(28) - 0.1, ex + 25, ey + 0, SW, SH, zoom=Z * 1.035, rot=-0.2, strength=0.2, light=(ox_ - 200, oy_), radius=2500)

    # ================================================================ F  the annoyance becomes the selling point: 29
    fx, fy = ctx.st(2, 5)
    t_bec, t_pt = W(29, "became"), W(29, "point")
    add(Sticker(fx - 250, fy - 120, 440, L(29) - 0.5, text="LATE\nFEE", rot=-10, flip_t=t_bec - 0.12, back="ZERO\nLATE FEES", sfx=False,
                shake=False))
    add(Txt("BLOCKBUSTER'S FEE", fx - 250, fy + 520, 130, L(29) - 0.3, rgb=MUTE, track=0.06, t_out=t_bec + 0.15))
    add(Txt("NETFLIX'S SELLING POINT", fx - 250, fy + 520, 140, t_bec + 0.4, rgb=ACCENT, track=0.05))
    add(Arrow((fx + 700, fy + 480), (fx + 2150, fy + 480), t_pt - 0.1, dur=0.55, width=22, head=95, rgb=ACCENT, sfx=True))
    frame(L(29) + 0.3, fx - 10, fy + 0, SW, SH, rot=0.1, strength=0.18, light=(fx - 250, fy), radius=2400)
    frame(t_bec + 0.3, fx + 0, fy + 5, SW, SH, zoom=Z * 1.02, rot=-0.05, strength=0.18, light=(fx - 250, fy + 100), radius=2400)
    frame(E(29) - 0.15, fx + 15, fy + 10, SW, SH, zoom=Z * 1.03, rot=-0.15, strength=0.18, light=(fx + 300, fy + 300), radius=2600)
