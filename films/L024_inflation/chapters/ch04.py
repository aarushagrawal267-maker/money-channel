"""Chapter 4  IV · THE FED'S BRAKE  (lines 56-74).  The second turn of the groove, from the top right of the coin down
its right side (stations 4A..4F = slots 24-29); the moves run down-right, then down, then down-left.

Stations (ctx.st(4, k), k = 0..5 in visiting order):
    A k=0  lines 56-58  THE GOAL: P03 (the Eccles Building) left; right a target whose bullseye takes 2% (verdigris) on
                        "two"; two index plates, CPI (chapter I's index, dim) and PCE, which lights on "PCE" (an arrow
                        from it to the target on "Measured", a dashed link to the CPI on "cousin"); a ruler from ADOPTED
                        JAN 24, 2012 draws on to a verdigris tag REAFFIRMED JAN 27, 2026 on "reaffirmed"
    B k=1  lines 59-63  WHY AIM FOR 2%: 0%? on "zero"; three sunk plates laid out on arrival (blank copper numerals, dim
                        titles), each struck and lit on its line: MEASUREMENT BIAS (a measured bar and a dashed shorter
                        one with ?), DEFLATION (three paper tags sink), SPACE FOR RATE CUTS (a rate bar, a verdigris arrow
                        down on "cut"); SOME ECONOMISTS DISAGREE (a verdigris tag) on "Not"; the St. Louis Fed's post
    C k=2  lines 64-66  THE KEY RATE: the target range at four dated FOMC decisions on one scale (140 px a point), laid out
                        on arrival as dashed bricks with ? labels: MAR 2022 0–¼% on "near", JUL 2023 5¼–5½% (verdigris)
                        on "five", SEPT 2024 4¾–5% on "cut", DEC 2025 3½–3¾% (verdigris) on "three"; a dashed line joins
                        them as the voice moves (selected decisions only)
    D k=3  lines 67-68  2026: a magnified ruler (3¼-4¼%, 880 px a point): the DEC 2025 range, and on "quarter" the SEPT
                        2026 range slides up out of it (verdigris), +¼ POINT; 3¾–4% on "three"; AS OF NOV 25, 2026 on
                        "late"; HELD OCT 28, 2026; the FOMC's words "Inflation remains elevated." (a typeset slip, R3),
                        marked on "elevated"
    E k=4  lines 69-71  THE BRAKE, HOW IT WORKS (an illustration): three sunk plates, each lit on its words: RATES UP (a
                        bank, an arrow up) on "Higher", SPENDING DOWN (a person and a shop, an arrow down) on "People",
                        INFLATION EASES (a gauge whose needle drops out of the verdigris band) on "cools"; a verdigris
                        bracket under all three and LAG (a clock) on "lag"; a rear-view mirror on "rear"
    F k=5  lines 72-74  DOUBLING TIME (simple math, not a forecast): two time bars on one scale (60 px a year) that grow as
                        the voice speaks: 2% (THE GOAL) to ≈ 35 YEARS on "thirty-five", 3.7% (12 MONTHS TO SEPT 2026)
                        to ≈ 19 YEARS on "nineteen"; at each bar's end one bill turns half hollow (it buys half); three
                        people on "everyone" who move apart on "same" (a lead into chapter V); the arrow out on "way"
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Nothing here is added after
E(74) + 0.4; scene.py adds the turn (hallmark IV, medallion V).
"""
import math

import kit
from kit import Tag, Txt
from engine import Print

from items import (ACCENT, ACCENT_FILL, GHOST, INK, MUTE, PAPER, PAPER_INK, Arrow, Block, Bracket, Disc, Gauge, Icon,
                   JumpBar, LitTxt, Marker, MiniPlate, PaperTag, QuoteSlip, Ring, Rule, Shift, Units, Words)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    # ================================================================ A  the goal, its measure, reaffirmed: lines 56-58
    ax, ay = ctx.st(4, 0)
    t_a0 = L(56) - 0.1                                            # after medallion IV's hold (its frame shows this field's edge)
    head("THE GOAL  ·  FEDERAL RESERVE", ax - 1740, ay - 620, t_a0, align="left", max_w=1500)
    add(Print("P03", ax - 1020, ay - 70, 1440, rot=-1.0, t_in=t_a0, border=0.0, pin=False))
    add(Txt("PHOTO: THE ECCLES BUILDING,", ax - 1740, ay + 500, 88, t_a0, rgb=MUTE, align="left", track=0.06, max_w=1440))
    add(Txt("FEDERAL RESERVE BOARD, WASHINGTON DC", ax - 1740, ay + 600, 84, t_a0, rgb=MUTE, align="left", track=0.06,
            max_w=1440))
    t_2, t_meas, t_cous, t_cpi, t_pce, t_idx = (W(56, "two"), W(57, "Measured"), W(57, "cousin"), W(57, "CPI"), W(57, "PCE"),
                                                 W(57, "index"))
    t_reaf = W(58, "reaffirmed")
    # the target: three rings and a cross; 2% lands in the bullseye
    tx, ty = ax + 330, ay - 170
    for rr, rgb, wd in ((420, MUTE, 10), (300, MUTE, 8), (180, INK, 10)):
        add(Ring(tx, ty, rr, t_a0, width=wd, rgb=rgb))
    for (x0_, y0_, x1_, y1_) in ((tx - 500, ty, tx - 200, ty), (tx + 200, ty, tx + 500, ty), (tx, ty - 500, tx, ty - 200),
                                 (tx, ty + 200, tx, ty + 500)):
        add(Rule((x0_, y0_), (x1_, y1_), t_a0, dur=0.01, width=6, rgb=MUTE))
    add(Land(tx, ty + 85, 240, F.FED_TARGET * 100, t_2 - 0.02, fmt=lambda v: F.GOAL_S, rgb=ACCENT, spin_from=t_a0 + 0.3))
    add(Txt("INFLATION, PER YEAR", tx, ay + 335, 100, t_2 + 0.15, track=0.07))
    # the two indexes: CPI (chapter I's) and PCE (the goal's measure)
    px_ = ax + 1330
    add(MiniPlate(px_, ay - 420, 780, 250, t_a0))
    add(LitTxt("CPI", px_ - 330, ay - 395, 150, t_a0, t_cpi - 0.05, rgb=INK, dim_rgb=MUTE, align="left", track=0.05))
    add(Txt("CHAPTER I", px_ + 340, ay - 405, 92, t_a0, rgb=MUTE, align="right", track=0.07))
    add(MiniPlate(px_, ay - 40, 780, 300, t_a0))
    add(LitTxt("PCE", px_ - 330, ay + 5, 190, t_a0, t_pce - 0.05, rgb=ACCENT, align="left", track=0.05))
    add(LitTxt("THE GOAL'S", px_ + 340, ay - 55, 88, t_a0, t_idx - 0.05, rgb=INK, dim_rgb=GHOST, align="right", track=0.06))
    add(LitTxt("YARDSTICK", px_ + 340, ay + 45, 88, t_a0, t_idx - 0.05, rgb=INK, dim_rgb=GHOST, align="right", track=0.06))
    add(Arrow((px_ - 400, ay - 40), (tx + 440, ty + 90), t_meas, dur=0.4, width=12, head=46, rgb=ACCENT))
    # the ruler: adopted 2012 ... reaffirmed 2026
    yr = ay + 450
    add(Rule((ax - 80, yr - 30), (ax - 80, yr + 30), t_a0, dur=0.01, width=8, rgb=MUTE))
    add(Txt("ADOPTED " + F.GOAL_SINCE, ax - 80, yr + 125, 88, t_a0, rgb=MUTE, align="left", track=0.06))
    add(Rule((ax - 80, yr), (ax + 1720, yr), t_reaf - 0.1, dur=0.6, width=8, rgb=MUTE, dash=(30, 20)))
    add(Rule((ax + 1720, yr - 30), (ax + 1720, yr + 30), t_reaf + 0.4, dur=0.15, width=8, rgb=ACCENT))
    add(Tag("REAFFIRMED " + F.GOAL_REAFFIRMED, ax + 1740, yr + 50, 86, t_reaf + 0.35, rgb=ACCENT_FILL, text_rgb=(10, 34, 28),
            align="right"))
    note(F.SRC_FED, ax - 1740, ay + 760, t_a0 + 0.3, align="left", max_w=3400)
    frame(L(56) + 0.55, ax + 10, ay, SW, SH, rot=0.1, strength=0.18, light=(ax - 1000, ay - 80), radius=2600)
    frame(t_2 + 0.3, ax + 15, ay + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(tx, ty), radius=2300)
    frame(t_pce + 0.25, ax + 20, ay + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(px_ - 200, ay - 200), radius=2300)
    frame(L(58) + 0.4, ax + 30, ay + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(ax + 900, yr), radius=2400)
    frame(E(58) - 0.1, ax + 35, ay + 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, light=(ax + 300, ay), radius=2800)

    # ================================================================ B  why 2% and not 0%: lines 59-63
    bx, by = ctx.st(4, 1)
    t_b0 = L(59) - 0.8
    head("WHY AIM FOR 2%", bx - 1740, by - 620, t_b0, align="left", max_w=1100)
    t_zero = W(59, "zero")
    add(Words([("0%", INK), ("?", ACCENT)], bx - 1740, by - 140, 330, t_zero - 0.05, align="left", track=0.03))
    add(Txt("AS THE GOAL,", bx - 1740, by + 10, 100, t_zero + 0.2, rgb=MUTE, align="left", track=0.07))
    add(Txt("INSTEAD OF 2%", bx - 1740, by + 115, 100, t_zero + 0.25, rgb=MUTE, align="left", track=0.07))
    t_not = W(63, "Not")
    add(Tag("SOME ECONOMISTS DISAGREE", bx - 1740, by + 300, 96, t_not - 0.05, rgb=ACCENT_FILL, text_rgb=(10, 34, 28),
            align="left", rot=-2.0))
    xp, wp, hp = bx + 590, 2300, 300
    ys = [by - 330, by + 15, by + 360]
    reasons = [("1", "MEASUREMENT BIAS", "THE INDEXES MAY READ A LITTLE HIGH", W(60, "Price") - 0.05, W(60, "high") - 0.05),
               ("2", "DEFLATION", "FALLING PRICES MAY HURT MORE", W(61, "Falling") - 0.05, W(61, "deflation") - 0.05),
               ("3", "SPACE FOR RATE CUTS", "WHEN A RECESSION HITS", L(62) + 0.05, W(62, "recession") - 0.05)]
    for (num, title, sub, t_n, t_s), yc in zip(reasons, ys):
        add(MiniPlate(xp, yc, wp, hp, t_b0))
        add(Disc(bx - 390, yc, 105, t_b0, strike_t=t_n, big=num, big_size=130, shake=False))
        add(LitTxt(title, bx - 230, yc - 10, 130, t_b0, t_n + 0.05, align="left", track=0.05, max_w=1420))
        add(LitTxt(sub, bx - 228, yc + 100, 88, t_b0, t_s, rgb=MUTE, dim_rgb=(84, 66, 58), align="left", track=0.06,
                   max_w=1420))
    # 1: a measured bar, and a shorter dashed one: maybe closer to zero
    y1 = ys[0]
    add(Block(bx + 1260, y1 - 85, bx + 1660, y1 - 25, W(60, "two") - 0.05, dur=0.4, rgb=INK, radius=8))
    add(Block(bx + 1260, y1 + 25, bx + 1340, y1 + 85, W(60, "closer") - 0.05, dur=0.01, rgb=ACCENT, dash=(16, 12), width=6,
              radius=8))
    add(Txt("?", bx + 1420, y1 + 95, 120, W(60, "closer"), rgb=ACCENT))
    # 2: three paper tags sink
    y2 = ys[1]
    t_harm = W(61, "harm")
    for j, x in enumerate((bx + 1300, bx + 1440, bx + 1580)):
        tag = PaperTag(x, y2 - 120, 110, 140, t_b0 + 0.2)
        add(Shift(tag, a=(0, 0), b=(0, 70), t0=W(61, "Falling") + 0.1 * j, dur=0.5))
    add(Arrow((bx + 1680, y2 - 110), (bx + 1680, y2 + 100), t_harm - 0.3, dur=0.35, width=10, head=38, rgb=MUTE))
    # 3: a rate bar and the room below it
    y3 = ys[2]
    add(Block(bx + 1330, y3 - 110, bx + 1430, y3 + 110, L(62) + 0.1, dur=0.35, rgb=INK, grow="up", radius=8))
    add(Arrow((bx + 1530, y3 - 100), (bx + 1530, y3 + 95), W(62, "cut") - 0.1, dur=0.35, width=12, head=44, rgb=ACCENT))
    note(F.SRC_STL, bx - 1740, by + 660, W(59, "Louis") - 0.1, align="left", max_w=3400)
    note("POST: " + F.STL_TITLE, bx - 1740, by + 760, W(59, "Louis"), align="left", max_w=3400)
    frame(L(59) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.2, light=(bx - 1200, by - 200), radius=2500)
    frame(W(59, "three") + 0.2, bx + 15, by + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.2, light=(bx - 300, by + 100),
          radius=2700)
    frame(L(60) + 0.35, bx + 20, by + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(xp, ys[0]), radius=2200)
    frame(L(61) + 0.3, bx + 25, by + 5, SW, SH, zoom=Z * 1.028, rot=-0.05, strength=0.2, light=(xp, ys[1]), radius=2200)
    frame(L(62) + 0.3, bx + 30, by + 10, SW, SH, zoom=Z * 1.034, rot=-0.1, strength=0.2, light=(xp, ys[2]), radius=2200)
    frame(L(63) + 0.2, bx + 35, by + 10, SW, SH, zoom=Z * 1.04, rot=-0.14, strength=0.2, light=(bx - 1000, by + 250), radius=2500)
    frame(E(63) - 0.1, bx + 40, by + 15, SW, SH, zoom=Z * 1.045, rot=-0.18, strength=0.2, light=(bx - 300, by + 100), radius=2900)

    # ================================================================ C  the key rate, 2022-2025: lines 64-66
    cx, cy = ctx.st(4, 2)
    t_c0 = L(64) - 0.8
    head("THE KEY RATE  ·  ITS TARGET RANGE, DECISION BY DECISION", cx - 1740, cy - 620, t_c0, align="left", max_w=2900)
    xa, kx = cx - 1350, 2850.0 / F.RATE_MONTHS["DEC 2025"]       # x: months after Mar 2022
    y0, ky = cy + 340, 130.0                                      # y: % points (one scale: 130 px a point)
    add(Rule((xa - 150, y0), (cx + 1740, y0), t_c0, dur=0.01, width=8, rgb=MUTE))
    for v in (2, 4):
        add(Rule((xa - 150, y0 - v * ky), (cx + 1740, y0 - v * ky), W(64, "interest") - 0.1 + 0.15 * v / 2, dur=0.5, width=5,
                 rgb=GHOST, dash=(26, 20)))
    for v in (0, 2, 4):
        add(Txt(f"{v}%", xa - 180, y0 - v * ky + 30, 88, t_c0 if v == 0 else W(64, "interest") + 0.1 * v / 2, rgb=MUTE,
                align="right", track=0.04))
    t_near, t_five, t_cut, t_35 = W(65, "near"), W(65, "five"), W(66, "cut"), W(66, "three")
    hits = [t_near - 0.05, t_five - 0.05, t_cut - 0.02, t_35 - 0.05]
    key = [False, True, False, True]                               # the line's key figure in verdigris
    mids = []
    for (date, (lo, hi), s, sub), t_h, acc in zip(F.RATE_BANDS, hits, key):
        x = xa + F.RATE_MONTHS[date] * kx
        yt, yb = y0 - hi * ky, y0 - lo * ky
        mids.append((x, (yt + yb) / 2))
        # the column up to the range's top (dim), a dashed skeleton until its word; the range itself (a quarter point) on top
        add(JumpBar(x - 120, x + 120, y0, yt, t_h, dur=0.45, rgb=(78, 68, 64), back=1.3, ghost=t_c0, radius=6))
        add(Block(x - 120, yt, x + 120, yb, t_h + 0.3, dur=0.2, rgb=ACCENT_FILL if acc else INK, grow="up", radius=6))
        add(Land(x, yt - 45, 150, hi, t_h + 0.03, fmt=(lambda s_: (lambda v_: s_))(s), rgb=ACCENT if acc else INK,
                 spin_from=t_c0 + 0.3))
        add(Txt(date, x, y0 + 110, 92, t_c0, rgb=MUTE, track=0.06))
        first = date == F.RATE_BANDS[0][0]
        add(Txt(sub, x - 100 if first else x, y0 + 210, 84, t_h + 0.15, rgb=MUTE, track=0.06, align="left" if first else "center"))
    t_rs = W(65, "raised")
    add(Rule(mids[0], mids[1], t_rs, dur=t_five - t_rs, width=8, rgb=MUTE, dash=(24, 18)))
    add(Rule(mids[1], mids[2], t_cut - 0.25, dur=0.3, width=8, rgb=MUTE, dash=(24, 18)))
    add(Rule(mids[2], mids[3], t_35 - 0.4, dur=0.4, width=8, rgb=MUTE, dash=(24, 18)))
    note(F.SRC_FOMC, cx - 1740, cy + 680, t_c0 + 0.4, align="left", max_w=3400)
    note("SELECTED DECISIONS ONLY  ·  OTHER MEETINGS NOT SHOWN", cx - 1740, cy + 770, t_c0 + 0.5, align="left", max_w=3400)
    frame(L(64) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.2, light=(cx, cy), radius=2800)
    frame(t_near + 0.2, cx + 15, cy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(mids[0][0] + 300, cy + 100),
          radius=2300)
    frame(t_five + 0.3, cx + 20, cy + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(mids[1][0], cy - 150), radius=2300)
    frame(t_cut + 0.3, cx + 25, cy + 5, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(mids[2][0], cy - 100), radius=2300)
    frame(t_35 + 0.3, cx + 30, cy + 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, light=(mids[3][0], cy), radius=2300)
    frame(E(66) - 0.1, cx + 35, cy + 10, SW, SH, zoom=Z * 1.045, rot=-0.18, strength=0.2, light=(cx + 400, cy), radius=2800)

    # ================================================================ D  Sept 2026: up a quarter point; Nov 25: lines 67-68
    dx_, dy_ = ctx.st(4, 3)
    t_d0 = L(67) - 0.8
    head("THE KEY RATE IN 2026  ·  TARGET RANGE", dx_ - 1740, dy_ - 620, t_d0, align="left", max_w=1900)
    t_sep, t_elev, t_q = W(67, "September"), W(67, "elevated"), W(67, "quarter")
    t_334, t_4, t_late = W(68, "three"), W(68, "four"), W(68, "late")
    xr, kd = dx_ - 1280, 880.0                                     # the ruler: 880 px a point
    yv = lambda v: dy_ + 380 - (v - 3.25) * kd                     # noqa: E731
    add(Rule((xr, yv(3.25) + 40), (xr, yv(4.25) - 40), t_d0, dur=0.01, width=10, rgb=MUTE))
    for v, lab in ((3.25, "3¼%"), (3.5, "3½%"), (3.75, "3¾%"), (4.0, "4%"), (4.25, "4¼%")):
        add(Rule((xr - 40, yv(v)), (xr + 40, yv(v)), t_d0, dur=0.01, width=8, rgb=MUTE))
        add(Txt(lab, xr - 80, yv(v) + 36, 100, t_d0, rgb=MUTE, align="right", track=0.04))
    (lo0, hi0), (lo1, hi1) = F.RATE_BANDS[3][1], F.RATE_NOW
    bx0, bx1 = xr + 70, xr + 600
    old = Block(bx0, yv(hi0), bx1, yv(lo0), t_d0, dur=0.01, rgb=(150, 132, 120), radius=10)
    add(old)
    add(Txt("DEC 2025", (bx0 + bx1) / 2, yv((lo0 + hi0) / 2) + 34, 96, t_d0, rgb=PAPER_INK, track=0.06))
    dy_mv = yv(lo1) - yv(lo0)                                      # a quarter point up (negative = up)
    new = kit.Group([Block(bx0, yv(hi0), bx1, yv(lo0), t_q - 0.05, dur=0.01, rgb=ACCENT_FILL, radius=10),
                     Txt("SEPT 2026", (bx0 + bx1) / 2, yv((lo0 + hi0) / 2) + 34, 96, t_q - 0.05, rgb=(10, 34, 28), track=0.06)])
    add(Shift(new, a=(0, 0), b=(0, dy_mv), t0=t_q, dur=0.5))
    add(Arrow((bx1 + 90, yv((lo0 + hi0) / 2)), (bx1 + 90, yv((lo1 + hi1) / 2)), t_q + 0.35, dur=0.3, width=14, head=50, rgb=ACCENT))
    cx2 = dx_ - 480
    add(Txt(F.RATE_RAISED, cx2, dy_ - 470, 110, t_sep - 0.05, rgb=MUTE, align="left", track=0.06))
    add(Txt(F.STEP_S, cx2, dy_ - 240, 220, t_q + 0.05, rgb=ACCENT, align="left", track=0.03))
    add(Land(cx2, dy_ + 130, 280, hi1, t_334 - 0.02, fmt=lambda v: F.RATE_NOW_S, align="left", spin_from=t_d0 + 0.3))
    add(Txt("AS OF " + F.CHECKED, cx2 + 5, dy_ + 285, 110, t_late - 0.05, align="left", track=0.06))
    add(Txt("HELD " + F.RATE_HELD, cx2 + 5, dy_ + 395, 92, t_4 + 0.3, rgb=MUTE, align="left", track=0.07))
    slip = add(QuoteSlip(dx_ + 1170, dy_ - 120, 1100, 760, t_d0, lines=["Inflation remains", "elevated."],
                         source="FOMC STATEMENT  ·  " + F.RATE_RAISED + "\nTYPESET EXCERPT", size=150, rot=1.2, src_size=66))
    assert slip.spare(res) > 0.3 * 150, slip.spare(res)
    (lx_, ly_), lw_ = slip.spans(res)[1]
    w_el = kit.text_width(res, "elevated", slip._size(res), "serif", 0.0)
    th_ = math.radians(1.2)
    sh_ = (lw_ - w_el) / 2
    add(Marker(lx_ - sh_ * math.cos(th_), ly_ - sh_ * math.sin(th_) - 20, w_el, 120, t_elev - 0.1, dur=0.45, rot=1.2, rgb=ACCENT,
               alpha=0.55))
    note(F.SRC_FOMC26, dx_ - 1740, dy_ + 760, t_d0 + 0.4, align="left", max_w=3400)
    frame(L(67) + 0.45, dx_ + 10, dy_, SW, SH, rot=0.1, strength=0.2, light=(dx_ - 200, dy_ - 300), radius=2600)
    frame(t_elev + 0.25, dx_ + 15, dy_ + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(dx_ + 1150, dy_ - 150),
          radius=2200)
    frame(t_q + 0.3, dx_ + 20, dy_ + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(dx_ - 700, dy_ - 150), radius=2300)
    frame(t_334 + 0.35, dx_ + 25, dy_ + 5, SW, SH, zoom=Z * 1.032, rot=-0.1, strength=0.2, light=(cx2 + 500, dy_ + 100),
          radius=2300)
    frame(t_late + 0.15, dx_ + 30, dy_ + 10, SW, SH, zoom=Z * 1.04, rot=-0.14, strength=0.2, light=(cx2 + 500, dy_ + 250),
          radius=2400)
    frame(E(68) - 0.1, dx_ + 35, dy_ + 10, SW, SH, zoom=Z * 1.045, rot=-0.18, strength=0.2, light=(dx_, dy_), radius=2900)

    # ================================================================ E  how the brake works: lines 69-71 (an illustration)
    ex, ey = ctx.st(4, 4)
    t_e0 = L(69) - 0.8
    head("THE BRAKE  ·  HOW IT WORKS", ex - 1740, ey - 620, t_e0, align="left", max_w=1900)
    t_hi, t_exp = W(69, "Higher"), W(69, "expensive")
    t_ppl, t_bus, t_less, t_pr, t_cool = W(70, "People"), W(70, "businesses"), W(70, "less"), W(70, "price"), W(70, "cools")
    t_lag, t_rear = W(71, "lag"), W(71, "rear")
    xs_e = [ex - 1180, ex, ex + 1180]
    yp, wpl, hpl = ey - 100, 1020, 800
    for x in xs_e:
        add(MiniPlate(x, yp, wpl, hpl, t_e0))
    # 1: rates up
    add(Icon("bank", xs_e[0] - 120, yp - 130, 260, t_e0, rgb=GHOST, recolor=[(t_hi - 0.05, INK)], sfx=False))
    add(Arrow((xs_e[0] + 220, yp - 20), (xs_e[0] + 220, yp - 270), t_hi, dur=0.35, width=16, head=60, rgb=ACCENT))
    add(LitTxt("RATES UP", xs_e[0], yp + 190, 140, t_e0, t_hi - 0.05, track=0.05))
    add(LitTxt("BORROWING COSTS MORE", xs_e[0], yp + 305, 88, t_e0, t_exp - 0.1, rgb=MUTE, dim_rgb=(84, 66, 58), track=0.06,
               max_w=900))
    # 2: spending down
    add(Icon("person", xs_e[1] - 230, yp - 130, 230, t_e0, rgb=GHOST, recolor=[(t_ppl - 0.05, INK)], sfx=False))
    add(Icon("shop", xs_e[1] + 30, yp - 130, 230, t_e0, rgb=GHOST, recolor=[(t_bus - 0.05, INK)], sfx=False))
    add(Arrow((xs_e[1] + 300, yp - 270), (xs_e[1] + 300, yp - 20), t_less - 0.1, dur=0.35, width=16, head=60, rgb=ACCENT))
    add(LitTxt("SPENDING DOWN", xs_e[1], yp + 190, 140, t_e0, t_less - 0.1, track=0.05, max_w=900))
    add(LitTxt("PEOPLE AND FIRMS BUY LESS", xs_e[1], yp + 305, 88, t_e0, t_less, rgb=MUTE, dim_rgb=(84, 66, 58), track=0.06,
               max_w=900))
    # 3: price pressure eases (a gauge drops out of its verdigris band)
    add(Gauge(xs_e[2], yp + 20, 270, t_e0, v0=0.86, keys=[(t_cool - 0.1, 0.42, 0.9)]))
    add(LitTxt("INFLATION EASES", xs_e[2], yp + 190, 140, t_e0, t_cool - 0.05, track=0.05, max_w=900))
    add(LitTxt("PRICES RISE MORE SLOWLY", xs_e[2], yp + 305, 88, t_e0, t_cool + 0.1, rgb=MUTE, dim_rgb=(84, 66, 58), track=0.06,
               max_w=900))
    add(Arrow((xs_e[0] + 520, yp), (xs_e[1] - 520, yp), t_ppl - 0.25, dur=0.3, width=14, head=50, rgb=MUTE))
    add(Arrow((xs_e[1] + 520, yp), (xs_e[2] - 520, yp), t_pr - 0.15, dur=0.3, width=14, head=50, rgb=MUTE))
    # line 71: the lag, and the rear-view mirror
    yl = ey + 420
    add(Rule((xs_e[0], yl), (xs_e[2], yl), t_e0, dur=0.01, width=8, rgb=GHOST, dash=(30, 22), t_out=t_lag + 0.3))
    add(Bracket(xs_e[0], xs_e[2], yl, t_lag - 0.35, tick=-50, dur=0.6, width=12, rgb=ACCENT))
    add(Icon("clock", ex - 190, yl + 125, 170, t_lag - 0.05, rgb=ACCENT))
    add(Txt("LAG", ex - 70, yl + 180, 150, t_lag, rgb=ACCENT, align="left", track=0.06))
    add(Icon("mirror", ex + 1490, yl + 130, 380, t_rear - 0.1, rgb=INK))
    note("AN ILLUSTRATION  ·  " + F.SRC_FED, ex - 1740, ey + 750, t_e0 + 0.4, align="left", max_w=3000)
    frame(L(69) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.2, light=(xs_e[0], yp), radius=2300)
    frame(t_exp + 0.2, ex + 15, ey + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.2, light=(xs_e[0] + 200, yp), radius=2300)
    frame(t_ppl + 0.3, ex + 20, ey + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(xs_e[1], yp), radius=2200)
    frame(t_cool + 0.2, ex + 25, ey + 5, SW, SH, zoom=Z * 1.028, rot=-0.06, strength=0.2, light=(xs_e[2], yp), radius=2200)
    frame(t_lag + 0.25, ex + 30, ey + 10, SW, SH, zoom=Z * 1.035, rot=-0.1, strength=0.2, light=(ex, yl + 100), radius=2600)
    frame(t_rear + 0.1, ex + 35, ey + 10, SW, SH, zoom=Z * 1.04, rot=-0.14, strength=0.2, light=(ex + 900, yl), radius=2600)
    frame(E(71) - 0.1, ex + 40, ey + 15, SW, SH, zoom=Z * 1.045, rot=-0.18, strength=0.2, light=(ex + 300, ey), radius=2900)

    # ================================================================ F  doubling time: lines 72-74
    fx, fy = ctx.st(4, 5)
    t_f0 = L(72) - 0.8
    head("DOUBLING TIME  ·  " + F.NOT_FORECAST_S, fx - 1740, fy - 620, t_f0, align="left", max_w=2600)
    t_two, t_dbl, t_35y = W(72, "two"), W(72, "double"), W(72, "thirty")
    t_if, t_37, t_19 = W(73, "If"), W(73, "three"), W(73, "nineteen")
    t_ev, t_same, t_way = W(74, "everyone"), W(74, "same"), W(74, "way")
    x0, kx = fx - 820, 60.0                                        # one scale: 60 px a year
    rows = [(fy - 250, F.GOAL_S, "THE GOAL", t_two - 0.05, INK, F.DBL_V[0], F.DBL_YRS_S[0], t_dbl - 0.1, t_35y),
            (fy + 260, F.YOY_S, "12 MONTHS TO SEPT 2026", t_37 - 0.05, ACCENT, F.DBL_V[1], F.DBL_YRS_S[1], t_if, t_19)]
    for (yc, lab, sub, t_lab, lab_rgb, yrs, yrs_s, t_g0, t_g1) in rows:
        add(LitTxt(lab, fx - 1740, yc + 70, 220, t_f0, t_lab, rgb=lab_rgb, align="left", track=0.03))
        add(Txt(sub, fx - 1738, yc + 175, 88, t_f0, rgb=MUTE, align="left", track=0.06, max_w=880))
        xe = x0 + yrs * kx
        add(Block(x0, yc - 60, xe, yc + 60, t_f0, dur=0.01, rgb=GHOST, dash=(30, 20), width=6, radius=12, t_out=t_g1 + 0.3))
        add(Block(x0, yc - 60, xe, yc + 60, t_g0, dur=t_g1 - t_g0, rgb=ACCENT_FILL if lab_rgb == ACCENT else PAPER, radius=12,
                  ease=lambda u: u))
        add(Land(xe, yc - 110, 190, yrs, t_g1 - 0.02, fmt=(lambda s_: (lambda v_: s_))(yrs_s), rgb=ACCENT, align="right",
                 spin_from=t_f0 + 0.3))
        # one bill at the bar's end: once prices double, it buys half (its right half turns hollow)
        add(Units(xe + 60, yc - 83, "bill", 1, 360, t_f0, counts=[(t_f0, 1, 0.01)], paint=[(0.5, 1.0, t_g1 + 0.1, "lost")],
                  sfx=False))
    add(Txt("ONE BILL BUYS HALF", fx + 1740, rows[0][0] + 175, 88, t_35y + 0.3, rgb=ACCENT, align="right", track=0.06))
    ya = fy + 560
    add(Rule((x0, ya), (x0 + 35 * kx, ya), t_f0, dur=0.01, width=6, rgb=MUTE))
    for yr_ in (0, 10, 20, 30):
        add(Rule((x0 + yr_ * kx, ya - 20), (x0 + yr_ * kx, ya + 20), t_f0, dur=0.01, width=6, rgb=MUTE))
        add(Txt(str(yr_) + (" YEARS" if yr_ == 30 else ""), x0 + yr_ * kx, ya + 110, 84, t_f0, rgb=MUTE, track=0.05,
                align="center" if yr_ < 30 else "left"))
    # line 74: not everyone is hit the same way (a lead into chapter V)
    for j, (x, dy_e, rgb_e) in enumerate(((fx + 980, -90, ACCENT), (fx + 1230, 0, INK), (fx + 1480, 90, GHOST))):
        ic = Icon("person", x, fy + 300, 200, t_ev - 0.05 + 0.08 * j, rgb=INK, recolor=[(t_same, rgb_e)])
        add(Shift(ic, a=(0, 0), b=(0, dy_e), t0=t_same - 0.05, dur=0.45))
    note(F.DBL_MATH, fx + 1740, fy + 760, t_f0 + 0.4, align="right", max_w=2000)
    vx, vy = ctx.along(4, 5)
    add(Arrow((fx - 1250, fy + 640), (fx - 1250 + vx * 1700, fy + 640 + vy * 1700), t_way - 0.1, dur=0.5, width=20, head=85,
              rgb=ACCENT, sfx=True))
    frame(L(72) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.2, light=(fx - 1100, fy - 200), radius=2500)
    frame(t_dbl + 0.2, fx + 15, fy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.2, light=(fx, rows[0][0]), radius=2500)
    frame(t_35y + 0.35, fx + 20, fy + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.2, light=(fx + 900, rows[0][0]), radius=2300)
    frame(t_37 + 0.3, fx + 25, fy + 5, SW, SH, zoom=Z * 1.028, rot=-0.06, strength=0.2, light=(fx - 600, rows[1][0]), radius=2400)
    frame(t_19 + 0.3, fx + 30, fy + 10, SW, SH, zoom=Z * 1.034, rot=-0.1, strength=0.2, light=(fx + 100, rows[1][0]), radius=2400)
    frame(L(74) + 0.3, fx + 25, fy + 10, SW, SH, zoom=Z * 1.03, rot=-0.06, strength=0.2, light=(fx + 900, fy + 250), radius=2700)
    frame(E(74) - 0.15, fx + 15 + vx * 60, fy + 5 + vy * 60, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2,
          light=(fx - 600, fy + 400), radius=2900)
