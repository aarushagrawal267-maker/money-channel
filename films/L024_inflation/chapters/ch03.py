"""Chapter 3  III · WHAT CAUSES IT  (lines 38-55).  The outer turn climbs the left side of the coin, bottom -> top
(stations 3A..3F = slots 16-21); the moves run upward, then up-right.

Stations (ctx.st(3, k), k = 0..5 in visiting order):
    A k=0  lines 38-39  THE THREE ENGINES: three copper medallions (items.Disc), blank on arrival, struck 1 · 2 · 3 (with
                        their icons: basket, oil drop, bank) in a quick triple stamp on "three engines"; DEMAND, SUPPLY
                        SHOCKS, MONEY & CREDIT land under them on their words
    B k=1  lines 40-42  ENGINE 1 · DEMAND (an illustration): three buyers (person, shop, a columned building) light up on
                        "people", "businesses", "governments"; their money piles up on "buy more" (bills); five crates of
                        goods light on "economy"; the price tags over the goods lift on "raise prices"; on "too much
                        money" the pile grows again and bills stream toward the crates on "chasing"
    C k=2  lines 43-45  ENGINE 2 · SUPPLY SHOCKS: P02 (a gas price sign, PHOTO, MAY 2011, not a 2022 price); an oil drop
                        lights on "oil" and the cost ripples through a truck, a crate and a basket on "ripples through
                        everything"; ENERGY +42% on "forty-two", GASOLINE +60% (verdigris) on "sixty" (12 months to
                        June 2022)
    D k=3  lines 46-48  AND AGAIN, SEPT 2026: four horizontal bars on one scale (45 px a point) over the dashed June 2022
                        bars (ENERGY +42%, GASOLINE +60%, from C): ENERGY +20.4% on "twenty", GASOLINE +34.2% on
                        "thirty-four", ALL ITEMS +3.7% on "But", CORE +2.6% (verdigris) on "two point six"
    E k=4  lines 49-51  ENGINE 3 · MONEY & CREDIT (an illustration on the left half): a bank and CHEAP LOANS on "cheap",
                        bills stream from it on "flows", SPENDING outruns OUTPUT on "outrun" (the overshoot hatched
                        verdigris); the FOMC statement (a typeset excerpt of its real words, R2) lies on the right from the
                        arrival, sunk dim, and lights up on "Fed" (stage 3: the station holds centred; the old off-centre
                        close-up showed the field's corner); "primarily determined by monetary policy" marked from "primarily"
    F k=5  lines 52-55  THE LOOP (an illustration): three medallions on a ring, struck in turn (EXPECTATIONS on "expect",
                        WAGES UP on "raises", PRICES UP on "raise prices"), the ring's arrows drawing on between them; on
                        "turning" a verdigris bead starts running round; "?" on "who's" and the arrow out on "stop"
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Nothing here is added after
E(55) + 0.4; scene.py adds the turn (hallmark III, medallion IV).
"""
import kit
from kit import Txt
from engine import Print

from items import (ACCENT, ACCENT_FILL, GHOST, INK, MUTE, Arrow, BillFlow, Block, CurveArrow, Disc, Excerpt, Hatch, Icon,
                   LoopArrow, Marker, Orbit, PriceTags, Rule, Units, Veil)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    def engine(n, x, y, t_in, t_strike, label, t_label):
        """the engine's own small medallion and its name: the station's header"""
        add(Disc(x + 150, y + 60, 150, t_in, strike_t=t_strike, big=str(n), big_size=150, shake=False))
        add(Txt(label, x + 360, y + 120, 160, t_label, align="left", track=0.05))

    # ================================================================ A  the three engines: lines 38-39
    ax, ay = ctx.st(3, 0)
    t_a0 = L(38) - 0.8
    head("WHAT CAUSES INFLATION", ax - 1740, ay - 620, t_a0, align="left", max_w=1900)
    t_3 = W(38, "three")
    names = [("1", "basket", "DEMAND", W(39, "Demand")), ("2", "drop", "SUPPLY SHOCKS", W(39, "Supply")),
             ("3", "bank", "MONEY & CREDIT", W(39, "money"))]
    xs_a = [ax - 1180, ax, ax + 1180]
    for j, ((num, icon, lab, t_lab), x) in enumerate(zip(names, xs_a)):
        add(Disc(x, ay - 90, 430, t_a0, strike_t=t_3 - 0.05 + 0.14 * j, big=num, icon=icon, layout="icon", big_size=250))
        add(Txt(lab, x, ay + 520, 150, t_lab - 0.05, track=0.05, max_w=1080))
        add(Rule((x - tw(lab, 150) / 2, ay + 570), (x + tw(lab, 150) / 2, ay + 570), t_lab + 0.05, dur=0.35, width=12, rgb=ACCENT))
    frame(L(38) + 0.55, ax + 10, ay, SW, SH, rot=0.1, strength=0.18, light=(ax, ay - 100), radius=3000)
    frame(t_3 + 0.45, ax + 15, ay + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(ax, ay - 50), radius=2800)
    for j, (_, _, _, t_lab) in enumerate(names):
        frame(t_lab + 0.2, ax + 20 + 5 * j, ay + 5 + 3 * j, SW, SH, zoom=Z * (1.02 + 0.008 * j), rot=-0.05 * j, strength=0.2,
              light=(xs_a[j], ay + 150), radius=2000)
    frame(E(39) - 0.1, ax + 40, ay + 10, SW, SH, zoom=Z * 1.045, rot=-0.15, strength=0.2, light=(ax, ay), radius=2900)

    # ================================================================ B  demand: lines 40-42 (an illustration)
    bx, by = ctx.st(3, 1)
    t_b0 = L(40) - 0.8
    engine(1, bx - 1740, by - 620, t_b0, W(40, "demand") - 0.05, "DEMAND", W(40, "demand") - 0.05)
    t_buy, t_eco, t_make, t_raise = W(41, "buy"), W(41, "economy"), W(41, "make"), W(41, "raise")
    t_money, t_chase = W(42, "money"), W(42, "chasing")
    for kind, x, wd in (("person", bx - 1450, "people"), ("shop", bx - 1000, "businesses"), ("bank", bx - 550, "governments")):
        add(Icon(kind, x, by - 230, 290, t_b0, rgb=GHOST, recolor=[(W(41, wd) - 0.05, INK)], sfx=False))
    pile = add(Units(bx - 1700, by + 20, "bill", 8, 140, t_b0, gap=14,
                     counts=[(t_b0, 8, 0.01), (t_buy - 0.05, 24, 0.7), (t_money - 0.05, 40, 0.7)],
                     paint=[(0, 8, t_b0, "dim"), (0, 8, t_buy - 0.05, "ink")]))
    add(Txt("MONEY TO SPEND", bx - 1700, by + 560, 120, t_buy + 0.2, align="left", track=0.06))
    crates = [bx + 420 + 300 * j for j in range(5)]
    for x in crates:
        add(Icon("box", x, by + 150, 270, t_b0, rgb=GHOST, recolor=[(t_eco - 0.05, INK)], sfx=False))
    add(Txt("WHAT GETS MADE", (crates[0] + crates[-1]) / 2, by + 420, 120, t_make - 0.05, track=0.06))
    add(PriceTags([(x, t_raise - 0.05 + 0.07 * j, -170) for j, x in enumerate(crates)], by - 540, t_b0, w=170))
    add(CurveArrow((bx - 430, by + 300), (crates[0] - 170, by + 200), t_chase - 0.1, bend=0.25, dur=0.45, width=16, head=64,
                   rgb=ACCENT))
    add(BillFlow((bx - 420, by + 320), (crates[0] - 200, by + 230), t_chase, n=4, trip=1.0, w=120))
    note("AN ILLUSTRATION  ·  NO REAL AMOUNTS", bx + 1740, by + 700, t_b0 + 0.3, align="right")
    frame(L(40) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.2, light=(bx - 1100, by - 350), radius=2600)
    frame(W(41, "people") + 0.3, bx + 15, by + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(bx - 1000, by - 200),
          radius=2300)
    frame(t_buy + 0.3, bx + 20, by + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(bx - 1100, by + 200), radius=2300)
    frame(t_eco + 0.3, bx + 25, by + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(crates[2], by + 100), radius=2300)
    frame(t_raise + 0.25, bx + 30, by + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(crates[2], by - 200), radius=2300)
    frame(L(42) + 0.3, bx + 35, by + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(bx - 200, by + 150), radius=2600)
    frame(E(42) - 0.1, bx + 40, by + 15, SW, SH, zoom=Z * 1.045, rot=-0.18, strength=0.2, light=(bx, by + 100), radius=2900)

    # ================================================================ C  supply shocks: lines 43-45
    cx, cy = ctx.st(3, 2)
    t_c0 = L(43) - 0.8
    engine(2, cx - 1740, cy - 620, t_c0, W(43, "supply") - 0.05, "SUPPLY SHOCKS", W(43, "supply") - 0.05)
    add(Print("P02", cx - 950, cy - 20, 1500, rot=-1.0, t_in=t_c0, border=0.0, pin=False))
    add(Txt("PHOTO: A GAS STATION SIGN, MAY 2011", cx - 1700, cy + 430, 92, t_c0, rgb=MUTE, align="left", track=0.06, max_w=1500))
    add(Txt("ITS PRICE IS NOT A 2022 FIGURE", cx - 1700, cy + 540, 84, t_c0, rgb=MUTE, align="left", track=0.06, max_w=1500))
    t_oil, t_rip, t_every = W(44, "oil"), W(44, "ripples"), W(44, "everything")
    chain = [("drop", cx + 150, t_oil - 0.05), ("truck", cx + 620, t_rip + 0.05), ("box", cx + 1090, t_rip + 0.35),
             ("basket", cx + 1560, t_every + 0.05)]
    yc = cy - 300
    for j, (kind, x, tt) in enumerate(chain):
        rec = [(tt, ACCENT)] if j == 0 else [(tt, INK), (tt + 0.45, ACCENT)]
        add(Icon(kind, x, yc, 230, t_c0, rgb=GHOST, recolor=rec, sfx=False))
        if j:
            add(Arrow((chain[j - 1][1] + 150, yc), (x - 150, yc), tt - 0.3, dur=0.3, width=12, head=46, rgb=ACCENT))
    t_jun, t_42, t_gas, t_60 = W(45, "June"), W(45, "forty-two"), W(45, "Gasoline"), W(45, "sixty")
    add(Txt("12 MONTHS TO JUNE 2022", cx + 60, cy - 30, 100, t_jun - 0.05, rgb=MUTE, align="left", track=0.08))
    add(Txt("ENERGY", cx + 60, cy + 130, 120, t_c0, align="left", track=0.06))
    add(Land(cx + 60, cy + 420, 300, F.SHOCK22_V[0], t_42 - 0.02, fmt=lambda v: F.SHOCK22[0], align="left", spin_from=t_c0 + 0.3))
    add(Txt("GASOLINE", cx + 960, cy + 130, 120, t_c0, align="left", track=0.06))
    add(Land(cx + 960, cy + 420, 300, F.SHOCK22_V[1], t_60 - 0.02, fmt=lambda v: F.SHOCK22[1], rgb=ACCENT, align="left",
             spin_from=t_c0 + 0.3))
    note(F.SRC_SHOCK22, cx + 60, cy + 700, t_c0 + 0.3, align="left", max_w=1680)
    frame(L(43) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.2, light=(cx - 950, cy - 20), radius=2400)
    frame(t_oil + 0.2, cx + 15, cy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(cx + 300, yc), radius=2200)
    frame(t_rip + 0.4, cx + 20, cy + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(cx + 900, yc), radius=2300)
    frame(t_42 + 0.3, cx + 25, cy + 5, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(cx + 450, cy + 300), radius=2300)
    frame(t_gas + 0.3, cx + 30, cy + 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, light=(cx + 1250, cy + 300), radius=2300)
    frame(E(45) - 0.1, cx + 35, cy + 10, SW, SH, zoom=Z * 1.045, rot=-0.18, strength=0.2, light=(cx + 800, cy + 250), radius=2600)

    # ================================================================ D  happening again, Sept 2026: lines 46-48
    dx_, dy_ = ctx.st(3, 3)
    t_d0 = L(46) - 0.8
    head("AGAIN  ·  12 MONTHS TO SEPT 2026", dx_ - 1740, dy_ - 620, t_d0, align="left", max_w=1900)
    add(Txt("DASHED: 12 MONTHS TO JUNE 2022", dx_ + 1740, dy_ - 620, 88, t_d0, rgb=MUTE, align="right", track=0.07))
    x0d, kd = dx_ - 1740, 52.0                                     # one scale: 52 px a percentage point
    t_en, t_20 = W(47, "rose"), W(47, "twenty", nth=2)
    t_gs, t_34 = W(47, "gasoline"), W(47, "thirty-four")
    t_but, t_wo, t_26 = W(48, "But"), W(48, "without"), W(48, "two")
    rows = [("ENERGY", F.SHOCK26_V[0], F.SHOCK26[0], F.SHOCK22_V[0], F.SHOCK22[0], t_en - 0.05, t_20, INK, INK),
            ("GASOLINE", F.SHOCK26_V[1], F.SHOCK26[1], F.SHOCK22_V[1], F.SHOCK22[1], t_gs - 0.05, t_34, INK, INK),
            ("ALL ITEMS", F.SHOCK26_V[2], F.YOY_PLUS, None, None, t_but - 0.05, t_but + 0.05, MUTE, INK),
            ("CORE (EX. FOOD, ENERGY)", F.SHOCK26_V[3], F.SHOCK26[2], None, None, t_wo - 0.05, t_26, ACCENT_FILL, ACCENT)]
    for j, (lab, v, vs, gv, gs, t_bar, t_val, bar_rgb, val_rgb) in enumerate(rows):
        yc_ = dy_ - 350 + 295 * j                                  # the bar's centre
        y0, y1 = yc_ - 70, yc_ + 70
        add(Txt(lab, x0d, y0 - 30, 120, t_d0, rgb=MUTE if j < 3 else INK, align="left", track=0.06))
        add(Land(x0d + tw(lab, 120, 0.06) + 50, y0 - 30, 170, v, t_val - 0.02, fmt=(lambda s_: (lambda v_: s_))(vs), rgb=val_rgb,
                 align="left", spin_from=t_d0 + 0.3))
        if gv is not None:
            add(Block(x0d, y0, x0d + gv * kd, y1, t_d0, dur=0.01, rgb=GHOST, dash=(34, 22), width=8, radius=10))
            add(Txt(gs, x0d + gv * kd + 40, yc_ + 34, 100, t_d0, rgb=MUTE, align="left", track=0.04))
        add(Block(x0d, y0, x0d + v * kd, y1, t_bar, dur=0.6 if v > 10 else 0.3, rgb=bar_rgb, radius=10))
    note(F.SRC_CPI, x0d, dy_ + 730, t_d0 + 0.3, align="left", max_w=3400)
    frame(L(46) + 0.45, dx_ + 10, dy_, SW, SH, rot=0.1, strength=0.2, light=(dx_ - 400, dy_ - 200), radius=2600)
    frame(t_20 + 0.3, dx_ + 15, dy_ + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(dx_ - 800, dy_ - 380), radius=2300)
    frame(t_34 + 0.3, dx_ + 20, dy_ + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(dx_ - 500, dy_ - 100), radius=2300)
    frame(L(48) + 0.35, dx_ + 25, dy_ + 5, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(dx_ - 1100, dy_ + 350), radius=2300)
    frame(t_26 + 0.3, dx_ + 30, dy_ + 10, SW, SH, zoom=Z * 1.045, rot=-0.15, strength=0.2, light=(dx_ - 1000, dy_ + 450), radius=2200)
    frame(E(48) - 0.1, dx_ + 35, dy_ + 10, SW, SH, zoom=Z * 1.05, rot=-0.18, strength=0.2, light=(dx_ - 600, dy_ + 200), radius=2800)

    # ================================================================ E  money and credit; the Fed's words: lines 49-51
    ex, ey = ctx.st(3, 4)
    t_e0 = L(49) - 0.8
    engine(3, ex - 1740, ey - 620, t_e0, W(49, "money") - 0.05, "MONEY & CREDIT", W(49, "money") - 0.05)
    t_cheap, t_flow, t_spend, t_out, t_prod = W(50, "cheap"), W(50, "flows"), W(50, "spending"), W(50, "outrun"), W(50, "produces")
    add(Icon("bank", ex - 1450, ey - 170, 270, t_e0, rgb=INK, sfx=False))
    add(Txt("CHEAP LOANS", ex - 1450, ey + 60, 110, t_cheap - 0.05, rgb=ACCENT, track=0.06))
    add(Icon("basket", ex - 120, ey - 170, 270, t_e0, rgb=INK, sfx=False))
    add(Rule((ex - 1240, ey - 170), (ex - 330, ey - 170), t_e0, dur=0.01, width=6, rgb=GHOST, dash=(26, 18)))
    add(BillFlow((ex - 1220, ey - 170), (ex - 350, ey - 170), t_flow - 0.1, n=4, trip=0.9, w=140))
    xb0, wb = ex - 1740, 1100
    yb_s, yb_o = ey + 240, ey + 470
    add(Txt("SPENDING", xb0, yb_s - 25, 100, t_e0, align="left", track=0.06))
    add(Block(xb0, yb_s, xb0 + wb, yb_s + 100, t_e0, dur=0.01, rgb=INK, radius=10))
    add(Block(xb0 + wb - 10, yb_s, xb0 + wb * 1.55, yb_s + 100, t_out - 0.1, dur=0.6, rgb=INK, radius=10))
    add(Hatch(xb0 + wb, yb_s, xb0 + wb * 1.55, yb_s + 100, t_out + 0.45, dur=0.35, rgb=ACCENT, spacing=28, width=7))
    add(Txt("OUTPUT", xb0, yb_o - 25, 100, t_e0, rgb=MUTE, align="left", track=0.06))
    add(Block(xb0, yb_o, xb0 + wb, yb_o + 100, t_e0, dur=0.01, rgb=(98, 84, 78), radius=10))
    add(Rule((xb0 + wb, yb_s - 60), (xb0 + wb, yb_o + 140), t_prod - 0.1, dur=0.3, width=8, rgb=MUTE, dash=(22, 16)))
    # line 51: the Fed's own words (a typeset excerpt, recreation R2)
    t_fed, t_prim = W(51, "Fed"), W(51, "primarily")
    exc = add(Excerpt(ex + 1000, ey + 40, 1440, 1000, t_e0 + 0.1, kicker=F.Q_FED_KICKER.replace(" · REAFFIRMED", "\nREAFFIRMED"),
                      text=F.Q_FED + ".", size=106, rows_before=0, rows_after=0, rot=-1.0))
    assert exc.margin(res) >= 0.07, exc.margin(res)
    for k, ((mx_, my_), mw) in enumerate(exc.spans(res, F.Q_FED_MARK)):
        add(Marker(mx_, my_ - 30, mw, 100, t_prim - 0.15 + 0.35 * k, dur=0.4, rot=-1.0, rgb=ACCENT, alpha=0.55))
    # stage 3: the excerpt lies on the field from the arrival, sunk dim (an unlit document), and lights up on "Fed"
    add(Veil(ctx.board, ex + 1000 - 770, ey + 40 - 540, ex + 1000 + 790, ey + 40 + 590, t_e0, t_out=t_fed - 0.25, strength=0.8,
             dur=0.01))
    note("AN ILLUSTRATION  ·  NO REAL AMOUNTS", xb0, ey + 660, t_e0 + 0.3, align="left", max_w=1800)
    note(F.SRC_FED + ", REAFFIRMED " + F.GOAL_REAFFIRMED, ex + 1720, ey + 765, t_fed + 0.3, align="right", max_w=3400)
    # lines 49-50: the station centred (stage 3: the off-centre close-up showed the field's corner), the light on the left
    frame(L(49) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.2, light=(ex - 1100, ey - 250), radius=1900)
    frame(t_cheap + 0.3, ex + 15, ey + 3, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.2, light=(ex - 950, ey - 100), radius=1900)
    frame(t_spend + 0.2, ex + 18, ey + 5, SW, SH, zoom=Z * 1.017, rot=0.0, strength=0.2, light=(ex - 950, ey + 300), radius=1900)
    frame(E(50) + 0.05, ex + 20, ey + 5, SW, SH, zoom=Z * 1.02, rot=-0.03, strength=0.2, light=(ex - 800, ey + 300), radius=2000)
    frame(t_fed + 0.6, ex + 10, ey + 5, SW, SH, zoom=Z * 1.02, rot=-0.05, strength=0.2, light=(ex + 1000, ey), radius=2400)
    frame(t_prim + 0.4, ex + 20, ey + 5, SW, SH, zoom=Z * 1.035, rot=-0.1, strength=0.2, light=(ex + 1000, ey + 150), radius=2200)
    frame(E(51) - 0.1, ex + 30, ey + 10, SW, SH, zoom=Z * 1.045, rot=-0.15, strength=0.2, light=(ex + 600, ey + 100), radius=2700)

    # ================================================================ F  the loop: lines 52-55 (an illustration)
    fx, fy = ctx.st(3, 5)
    t_f0 = L(52) - 0.8
    head("THE LOOP  ·  AN ILLUSTRATION", fx - 1740, fy - 620, t_f0, align="left", max_w=1300)
    ox, oy, R = fx - 200, fy + 90, 600
    t_exp, t_wk, t_rs = W(53, "expect"), W(53, "workers"), W(53, "raises")
    t_bs, t_rp, t_cyc, t_turn = W(54, "Businesses"), W(54, "raise"), W(54, "cycle"), W(54, "turning")
    import math
    nodes = [(-90, "chart", "EXPECTATIONS", t_exp - 0.05, (ox + 270, oy - R + 55), "left"),
             (30, "person", "WAGES UP", t_rs - 0.05, (ox + R * 0.866 + 260, oy + R * 0.5 + 55), "left"),
             (150, "shop", "PRICES UP", t_rp - 0.05, (ox - R * 0.866 - 260, oy + R * 0.5 + 55), "right")]
    for ang, icon, lab, tt, (lx, ly), al in nodes:
        nx, ny = ox + R * math.cos(math.radians(ang)), oy + R * math.sin(math.radians(ang))
        add(Disc(nx, ny, 215, t_f0, strike_t=tt, icon=icon, big="", shake=False))
        add(Txt(lab, lx, ly, 160, tt + 0.1, align=al, track=0.05))
    add(Txt("INFLATION", ox, oy + 50, 140, t_f0, rgb=MUTE, track=0.08))
    for (a0, tt) in ((-90 + 24, t_wk - 0.05), (30 + 24, t_bs - 0.05), (150 + 24, t_cyc - 0.1)):
        add(LoopArrow(ox, oy, R, a0, 72, tt, dur=0.45, width=16, head=60, rgb=INK))
    add(Orbit(ox, oy, R, t_turn - 0.05, period=1.7, size=34, rgb=ACCENT, a0=-90 + 24))
    t_who, t_stop = W(55, "who"), W(55, "stop")
    add(Txt("?", fx + 1400, fy + 60, 420, t_who - 0.05, rgb=ACCENT))
    vx, vy = ctx.along(3, 5)
    add(Arrow((fx + 1000, fy + 640), (fx + 1000 + vx * 1700, fy + 640 + vy * 1700), t_stop - 0.1, dur=0.5, width=20, head=85,
              rgb=ACCENT, sfx=True))
    frame(L(52) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.2, light=(ox, oy), radius=2600)
    frame(t_exp + 0.3, fx + 15, fy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(ox + 100, oy - R), radius=2200)
    frame(t_rs + 0.3, fx + 20, fy + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(ox + 500, oy + 250), radius=2200)
    frame(t_rp + 0.3, fx + 25, fy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(ox - 500, oy + 250), radius=2200)
    frame(t_turn + 0.3, fx + 30, fy + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(ox, oy), radius=2600)
    frame(L(55) + 0.3, fx + 25, fy + 10, SW, SH, zoom=Z * 1.03, rot=-0.08, strength=0.2, light=(fx + 900, fy + 100), radius=2700)
    frame(E(55) - 0.15, fx + 15 + vx * 60, fy + 5 + vy * 60, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2,
          light=(fx + 1200, fy + 300), radius=2900)
