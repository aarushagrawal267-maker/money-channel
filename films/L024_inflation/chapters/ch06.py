"""Chapter 6  VI · WHAT YOU CAN DO  (lines 95-117).  The inner turn of the groove, from the top right of the coin down its
right side and along the bottom (stations 6A..6F = slots 40-45); the moves run down, then down-left, then left.

Stations (ctx.st(6, k), k = 0..5 in visiting order):
    A k=0  lines 95-98   THREE HOMES: the drawer's $10,000 three times over (three drawers of 100 bills, ONE BILL = $100),
                         laid out dim on arrival; they light on "three homes"; each column lights on its line: CASH · 0%
                         (the last 3.6 bills go hollow, −$360 on "three"), AVERAGE SAVINGS · 0.39% (3.23 hollow, −$323),
                         EXAMPLE RATE · 3.5% (3.5% on "three"; 0.23 of the last bill hollow, −$23 on "twenty-three",
                         ringed on "only"); PRICES +3.74% is the yardstick in the header
    B k=1  lines 99-100  TWENTY YEARS (an example, not a forecast; ASSUMED: 3% INFLATION on "three"): two piles of 100 bills
                         (buying power in today's prices); a rail's bead runs YEAR 0 -> 20 while the cash pile's bills
                         go hollow year by year, ≈ $5,500 on "five"; then the 3.5% pile's rail runs and it grows to 110
                         bills, ≈ $11,000 on "eleven"
    C k=2  lines 101-104 THE FOUR MOVES: four blank copper discs struck 1-4 on "Four" (EMERGENCY FUND, TIPS · I BONDS,
                         LONG-TERM MONEY, YOUR RAISE), EDUCATION, NOT ADVICE on "None"; on "First" disc 1 is ringed, 2-4
                         sink, and the lower half (sunk under a veil until then) lights: P06 (a piggy bank), SAFE on
                         "safe", QUICK ACCESS on "easy", EARNS SOMETHING on "earn"; the FDIC's US average 0.39% ringed on
                         "national", three generic banks with ?% tags lift on "more", shift on "change", COMPARE RATES on
                         "compare" (the banks are an illustration)
    D k=3  lines 105-107 MOVE 2 · TIPS: disc 2 struck on "Second"; P07 (the US Treasury Building); an illustration in three
                         columns: AT THE START (the principal, lit on "principal"), IF PRICES RISE (its top grows
                         verdigris on "rises", + CPI on "CPI", interest coins on "interest"), IF PRICES FALL (on
                         "maturity" the principal sinks below its start; on "never" a dashed floor at the start level, on
                         "original" the gap fills: AT MATURITY: THE GREATER OF THE TWO)
    E k=4  lines 108-112 MOVE 2 · I BONDS: a CLOSE-UP on the left half for lines 108-109: the rate as one bar, its
                         INFLATION PART (verdigris) on "inflation", CHANGES TWICE A YEAR on "resets"; NOV 2026 – APR 2027 on
                         "November", 5.51% on "five", 1.40% FIXED on "one point four" (the bar's fixed part, FOR THE
                         BOND'S LIFE); line 110 pulls back: TRADE-OFFS as three sunk plates: $10,000 on "ten", 12 MONTHS on
                         "twelve", −3 MONTHS on "three"; a seal KEEPS PACE on "keep", NOT A WAY TO GET RICH on "not"
    F k=5  lines 113-117 left: MOVE 3 · LONG-TERM MONEY: an illustration (not real data): a wavy line of mixed investments
                         against a dashed KEEPING PACE line, drawn on over line 114; on "fall" its long dip is ringed (DROPS
                         CAN LAST YEARS); a hollow seal NO GUARANTEE on "guarantee"; right: MOVE 4 · YOUR RAISE VS PRICES
                         as paper tags on one scale (ch2 F / ch5 D's look): RAISE +3% on "three", PRICES +3.7% on
                         "three point", a hollow REAL PAY tag sinks −0.7% on "cut"; the arrow out (left, up) on "disguise"
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Chapter 6's last key is at
E(117) − 0.15; chapters/finale.py owns everything after it (hallmark VI, the pull-back to the whole coin).
"""
import kit
from kit import Tag, Txt
from engine import PenMark, Print

from items import (ACCENT, ACCENT_FILL, GHOST, INK, MUTE, PAPER, PAPER_INK, PAPER_MUTE, Arrow, Block, Bracket, Disc, Icon,
                   LitTxt, MiniPlate, PaperTag, Rail, Ring, Rule, Seal, Series, Shift, Units, Veil)

DIM2 = (84, 66, 58)                                                # an unlit small line (dimmer than GHOST)
SEAL_INK = (10, 34, 28)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    same = lambda s_: (lambda v_: s_)                                                  # noqa: E731  (a fixed label for Land)

    def move_head(n, x, y, t_in, t_strike, title, sub=None, size=150, sfx=True):
        """a move's header: its own small struck copper disc and its name (ch3's engine headers)"""
        add(Disc(x + 150, y + 60, 150, t_in, strike_t=t_strike, big=str(n), big_size=150, shake=False, sfx=sfx))
        add(Txt(title, x + 360, y + 120, size, t_in, align="left", track=0.05, max_w=1500))
        if sub:
            add(Txt(sub, x + 360 + tw(title, size, 0.05) + 60, y + 115, 92, t_in, rgb=MUTE, align="left", track=0.07,
                    max_w=1700))

    # ================================================================ A  three homes for the same $10,000: lines 95-98
    ax, ay = ctx.st(6, 0)
    t_a0 = L(95) - 0.1                                            # after medallion VI's hold (its frame shows this field's edge)
    head("$10,000  ·  THREE HOMES  ·  ONE YEAR", ax - 1740, ay - 620, t_a0, align="left", max_w=2300)
    add(Txt(F.R_PLUS, ax + 1740, ay - 615, 130, t_a0, align="right", track=0.03))
    add(Txt("PRICES", ax + 1740 - tw(F.R_PLUS, 130, 0.03) - 40, ay - 620, 110, t_a0, rgb=MUTE, align="right", track=0.07))
    t_three = W(95, "three")
    cols = [(F.HOMES[0][0], F.HOMES[0][1], W(96, "cash") - 0.05, W(96, "three")),
            (F.HOMES[1][0], F.HOMES[1][1], W(97, "average") - 0.05, W(97, "three")),
            ("EXAMPLE RATE", F.EX_RATE_S, W(98, "three") - 0.05, W(98, "twenty"))]
    xs_a = [ax - 1180, ax, ax + 1180]
    bw_, bg_ = 96, 12
    grids = []
    for k, ((name, rate, t_lab, t_hit), x) in enumerate(zip(cols, xs_a)):
        lab = name + "  ·  "
        wl, wr = tw(lab, 120, 0.05), tw(rate, 120, 0.03)
        x0 = x - (wl + wr) / 2
        add(LitTxt(lab, x0, ay - 400, 120, t_a0, t_lab, align="left", track=0.05))
        if k < 2:
            add(LitTxt(rate, x0 + wl, ay - 400, 120, t_a0, t_lab, align="left", track=0.03))
        else:
            add(Land(x0 + wl, ay - 400, 120, F.ex_rate * 100, t_lab + 0.03, fmt=same(rate), align="left", spin_from=t_a0 + 0.3,
                     track=0.03))
        gw = 10 * (bw_ + bg_) - bg_
        lost_b = F.HOMES_LOST_BILLS[k]
        g = add(Units(x - gw / 2, ay - 300, "bill", 10, bw_, t_a0, gap=bg_, counts=[(t_a0, F.N_BILLS, 0.01)],
                      paint=[(0, 100, t_a0, "dim"), (0, 100, t_three + 0.12 * k, "ink"), (100 - lost_b, 100, t_hit + 0.05, "lost")],
                      sfx=False))
        grids.append(g)
        add(Land(x, ay + 500, 200, -F.HOMES_LOST_V[k], t_hit - 0.02, fmt=same(F.HOMES[k][2]), rgb=ACCENT, spin_from=t_a0 + 0.3,
                 track=0.03))
    # line 98: "down ONLY about twenty-three": ring the sliver of the last bill
    hx, hy = grids[2].cell_xy(99)
    add(PenMark("ellipse", hx + 10, hy, 330, 170, t_in=W(98, "only") - 0.05, dur=0.45, width=12, seed=6, rgb=ACCENT))
    note("WHAT EACH BUYS AFTER ONE YEAR, IN SEPT 2025 PRICES  ·  ONE BILL = $100  ·  BEFORE TAX", ax - 1740, ay + 690, t_a0 + 0.3,
         align="left", max_w=3400)
    note("3.5%: AN EXAMPLE ONLY  ·  " + F.SRC_FDIC_AVG + " (SAVINGS)  ·  CPI-U, " + F.PERIOD, ax - 1740, ay + 775, t_a0 + 0.4,
         align="left", max_w=3400)
    frame(L(95) + 0.55, ax + 10, ay, SW, SH, rot=0.1, strength=0.18, light=(ax, ay - 150), radius=3000)
    frame(t_three + 0.45, ax + 15, ay + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.2, light=(ax, ay), radius=2900)
    for k, ((_, _, t_lab, t_hit), x) in enumerate(zip(cols, xs_a)):
        frame(t_lab + 0.25, ax + 18 + 6 * k, ay + 5, SW, SH, zoom=Z * (1.015 + 0.01 * k), rot=0.02 - 0.05 * k, strength=0.2,
              light=(x, ay), radius=2100)
        frame(t_hit + 0.35, ax + 21 + 6 * k, ay + 7, SW, SH, zoom=Z * (1.02 + 0.01 * k), rot=-0.02 - 0.05 * k, strength=0.2,
              light=(x, ay + 150), radius=2100)
    frame(E(98) - 0.1, ax + 40, ay + 10, SW, SH, zoom=Z * 1.045, rot=-0.18, strength=0.2, light=(ax, ay), radius=2900)

    # ================================================================ B  twenty years at an assumed 3%: lines 99-100
    bx, by = ctx.st(6, 1)
    t_b0 = L(99) - 0.8
    head("20 YEARS  ·  AN EXAMPLE, NOT A FORECAST", bx - 1740, by - 620, t_b0, align="left", max_w=2300)
    t_20, t_3 = W(99, "twenty"), W(99, "three")
    add(LitTxt(F.ASSUMED_S, bx + 1740, by - 620, 110, t_b0, t_3 - 0.05, rgb=ACCENT, align="right", track=0.06))
    t_cash, t_5k, t_35, t_11k = W(100, "Cash"), W(100, "five"), W(100, "three"), W(100, "eleven")
    bw2, bg2 = 96, 12
    gw2 = 10 * (bw2 + bg2) - bg2
    base_y = by + 250
    piles = [("CASH", "0% A YEAR", F.Y20[0], F.cash20, t_20 + 0.05, t_5k - 0.05, t_5k, "CASH"),
             ("AT " + F.EX_RATE_S, "THE EXAMPLE RATE", F.Y20[1], F.ex20, t_35 - 0.05, t_11k - 0.05, t_11k, "EXAMPLE")]
    for k, (name, sub, val, v, r0, r1, t_val, key) in enumerate(piles):
        x0 = bx - 1740 + k * 1800
        pth = F.Y20_PATH[key]
        steps = [r0 + (r1 - r0) * n / 20 for n in range(21)]
        if key == "CASH":
            paints = [(pth[n], 100, steps[n], "lost") for n in range(1, 21)]
            counts = [(t_b0, F.N_BILLS, 0.01)]
        else:
            paints = []
            counts = [(t_b0, F.N_BILLS, 0.01)] + [(steps[n], min(pth[n], F.Y20_BILLS[1]), (r1 - r0) / 20) for n in range(1, 21)]
            counts[-1] = (steps[20], F.Y20_BILLS[1], (r1 - r0) / 20)
        add(Units(x0, base_y, "bill", 10, bw2, t_b0, gap=bg2, origin="bottom", counts=counts, paint=paints, sfx=False))
        add(Rail(x0, x0 + gw2, by - 430, t_b0, r0, r1))
        add(Txt("YEAR 0", x0, by - 480, 84, t_b0, rgb=MUTE, align="left", track=0.07))
        add(Txt("YEAR 20", x0 + gw2, by - 480, 84, t_b0, rgb=MUTE, align="right", track=0.07))
        tx = x0 + gw2 + 60
        add(Txt(name, tx, by - 190, 130, t_b0, align="left", track=0.05))
        add(Txt(sub, tx, by - 90, 84, t_b0, rgb=MUTE, align="left", track=0.07))
        add(Land(tx, by + 130, 160, v, t_val - 0.02, fmt=same(val), rgb=ACCENT, align="left", spin_from=t_b0 + 0.3, track=0.03,
                 max_w=1800 - gw2 - 90))
        add(LitTxt("BUYS, IN TODAY'S PRICES", tx, by + 225, 84, t_b0, t_val + 0.15, rgb=MUTE, dim_rgb=DIM2, align="left",
                   track=0.06, max_w=1800 - gw2 - 90))
    add(Rule((bx - 1740, base_y + 30), (bx - 1740 + gw2, base_y + 30), t_b0, dur=0.01, width=6, rgb=MUTE))
    add(Rule((bx + 60, base_y + 30), (bx + 60 + gw2, base_y + 30), t_b0, dur=0.01, width=6, rgb=MUTE))
    note("AN EXAMPLE, BEFORE TAX: $10,000 AT 0% AND AT 3.5% A YEAR  ·  PRICES +3% EVERY YEAR, COMPOUNDED", bx - 1740, by + 690,
         t_b0 + 0.3, align="left", max_w=3400)
    note("A BILL SHOWS BUYING POWER ($100 IN TODAY'S PRICES), NOT THE DOLLAR COUNT  ·  ONE BILL = $100", bx - 1740, by + 775,
         t_b0 + 0.4, align="left", max_w=3400)
    frame(L(99) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.2, light=(bx - 900, by - 100), radius=2600)
    frame(t_3 + 0.3, bx + 15, by + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.2, light=(bx - 900, by - 50), radius=2200)
    frame(t_5k + 0.3, bx + 20, by + 5, SW, SH, zoom=Z * 1.022, rot=-0.02, strength=0.2, light=(bx - 650, by), radius=2200)
    frame(t_35 + 0.1, bx + 25, by + 8, SW, SH, zoom=Z * 1.028, rot=-0.06, strength=0.2, light=(bx + 900, by - 50), radius=2200)
    frame(t_11k + 0.3, bx + 30, by + 10, SW, SH, zoom=Z * 1.036, rot=-0.1, strength=0.2, light=(bx + 1000, by), radius=2300)
    frame(E(100) - 0.1, bx + 35, by + 10, SW, SH, zoom=Z * 1.042, rot=-0.14, strength=0.2, light=(bx, by), radius=2900)

    # ================================================================ C  the four moves; 1 · the emergency fund: lines 101-104
    cx, cy = ctx.st(6, 2)
    t_c0 = L(101) - 0.8
    head("THE FOUR MOVES", cx - 1740, cy - 620, t_c0, align="left", max_w=1600)
    t_four, t_none = W(101, "Four"), W(101, "None")
    add(Tag("EDUCATION, NOT ADVICE", cx + 1740, cy - 705, 96, t_none - 0.05, rgb=ACCENT_FILL, text_rgb=SEAL_INK, align="right",
            rot=-1.5))
    moves = ["EMERGENCY FUND", "TIPS  ·  I BONDS", "LONG-TERM MONEY", "YOUR RAISE"]
    xs_c = [cx - 1350, cx - 450, cx + 450, cx + 1350]
    for j, (lab, x) in enumerate(zip(moves, xs_c)):
        ts = t_four - 0.05 + 0.13 * j
        add(Disc(x, cy - 365, 150, t_c0, strike_t=ts, big=str(j + 1), big_size=160, shake=False, sfx=(j == 0)))
        add(LitTxt(lab, x, cy - 88, 110, t_c0, ts + 0.05, track=0.05, max_w=840))
    t_first = W(102, "First")
    add(Ring(xs_c[0], cy - 365, 176, t_first - 0.05, width=14, rgb=ACCENT, dur=0.4))
    add(Veil(ctx.board, cx - 910, cy - 520, cx + 1790, cy - 40, t_first + 0.1, strength=0.6))
    # the lower half: laid out from the arrival, sunk under a veil until "First"
    add(Veil(ctx.board, cx - 1790, cy - 10, cx + 1790, cy + 700, t_c0 - 0.4, t_out=t_first - 0.35, strength=0.8, dur=0.01, z=91))
    add(Print("P06", cx - 1340, cy + 290, 720, rot=-1.0, t_in=t_c0, border=0.0, pin=False))
    add(Txt("PHOTO: A PIGGY BANK", cx - 1700, cy + 650, 84, t_c0, rgb=MUTE, align="left", track=0.06))
    props = [("SAFE", W(102, "safe")), ("QUICK ACCESS", W(102, "easy")), ("EARNS SOMETHING", W(103, "earn"))]
    for k, (lab, t_p) in enumerate(props):
        yp = cy + 140 + 175 * k
        add(Ring(cx - 840, yp - 42, 46, t_p - 0.05, width=12, rgb=ACCENT, dur=0.3))
        add(Ring(cx - 840, yp - 42, 11, t_p + 0.15, width=22, rgb=ACCENT, dur=0.01))
        add(Ring(cx - 840, yp - 42, 46, t_c0, width=8, rgb=GHOST, dur=0.01, dash=(18, 14), t_out=t_p - 0.3))
        add(LitTxt(lab, cx - 750, yp, 120, t_c0, t_p - 0.05, align="left", track=0.05))
    # line 104: the FDIC's US average vs other banks (an illustration: no real banks, no real rates)
    t_banks, t_more, t_nat, t_chg, t_cmp = W(104, "banks"), W(104, "more"), W(104, "national"), W(104, "change"), W(104, "compare")
    mpx, mpy = cx + 560, cy + 300
    add(MiniPlate(mpx, mpy, 600, 460, t_c0, radius=50))
    add(Txt("US AVERAGE", mpx, mpy - 120, 90, t_c0, rgb=MUTE, track=0.07))
    add(Txt(F.SAV_S, mpx, mpy + 70, 170, t_c0, track=0.03))
    add(Txt("NOV 16, 2026", mpx, mpy + 170, 84, t_c0, rgb=MUTE, track=0.06, max_w=540))
    add(PenMark("ellipse", mpx, mpy + 10, 470, 230, t_in=t_nat + 0.05, dur=0.45, width=12, seed=8, rgb=ACCENT))
    bxs = [cx + 1050, cx + 1340, cx + 1630]
    for j, x in enumerate(bxs):
        add(Icon("bank", x, cy + 150, 170, t_c0, rgb=GHOST, recolor=[(t_banks - 0.05 + 0.06 * j, INK)], sfx=False))
        tag = PaperTag(x, cy + 290, 220, 150, t_c0, lines=[("?%", 92, 118)])
        dy1 = (-70, -110, -85)[j]
        dy2 = (40, -30, 25)[j]
        add(Shift(Shift(tag, a=(0, 0), b=(0, dy1), t0=t_more - 0.05 + 0.08 * j, dur=0.45), a=(0, 0), b=(0, dy2),
                  t0=t_chg + 0.05 * j, dur=0.4))
        add(Arrow((x + 135, cy + 430), (x + 135, cy + 300), t_more + 0.1 + 0.08 * j, dur=0.3, width=10, head=40, rgb=ACCENT))
    add(Bracket(cx + 260, cx + 1745, cy + 575, t_cmp - 0.05, tick=-60, dur=0.45, width=12, rgb=ACCENT))
    add(Txt("COMPARE RATES", cx + 1745, cy + 685, 100, t_cmp + 0.1, rgb=ACCENT, align="right", track=0.06))
    note("US AVERAGE: " + F.SRC_FDIC + "  ·  THE BANKS: AN ILLUSTRATION", cx - 1740, cy + 770, t_c0 + 0.4, align="left",
         max_w=2300)
    frame(L(101) + 0.55, cx + 10, cy, SW, SH, rot=0.1, strength=0.18, light=(cx, cy - 330), radius=3000)
    frame(t_four + 0.6, cx + 15, cy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.2, light=(cx, cy - 300), radius=2900)
    frame(t_first + 0.35, cx + 20, cy + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(cx - 1100, cy + 100), radius=2300)
    frame(W(102, "easy") + 0.3, cx + 22, cy + 7, SW, SH, zoom=Z * 1.025, rot=-0.03, strength=0.2, light=(cx - 700, cy + 250),
          radius=2200)
    frame(W(103, "earn") + 0.3, cx + 25, cy + 8, SW, SH, zoom=Z * 1.03, rot=-0.06, strength=0.2, light=(cx - 500, cy + 400),
          radius=2300)
    frame(t_banks + 0.3, cx + 28, cy + 10, SW, SH, zoom=Z * 1.035, rot=-0.09, strength=0.2, light=(cx + 1000, cy + 250), radius=2200)
    frame(t_cmp + 0.3, cx + 32, cy + 10, SW, SH, zoom=Z * 1.04, rot=-0.12, strength=0.2, light=(cx + 1000, cy + 400), radius=2400)
    frame(E(104) - 0.1, cx + 35, cy + 12, SW, SH, zoom=Z * 1.043, rot=-0.14, strength=0.2, light=(cx, cy + 100), radius=2900)

    # ================================================================ D  move 2 · TIPS: lines 105-107 (an illustration)
    dx_, dy_ = ctx.st(6, 3)
    t_d0 = L(105) - 0.8
    move_head(2, dx_ - 1740, dy_ - 620, t_d0, W(105, "Second") - 0.05, "TIPS", sub="TREASURY INFLATION-PROTECTED SECURITIES")
    add(Print("P07", dx_ - 1290, dy_ - 30, 880, rot=1.0, t_in=t_d0, border=0.0, pin=False))
    add(Txt("PHOTO: THE TREASURY BUILDING,", dx_ - 1720, dy_ + 360, 84, t_d0, rgb=MUTE, align="left", track=0.06))
    add(Txt("WASHINGTON DC", dx_ - 1720, dy_ + 450, 84, t_d0, rgb=MUTE, align="left", track=0.06))
    t_pr, t_rise, t_cpi, t_int, t_adj = W(106, "principal"), W(106, "rises"), W(106, "CPI"), W(106, "interest"), W(106, "adjusted")
    t_mat, t_never, t_orig = W(107, "maturity"), W(107, "never"), W(107, "original")
    y0, H0, cw2 = dy_ + 330, 420.0, 190                            # the base line, the original principal, half a column
    c1, c2, c3 = dx_ - 380, dx_ + 380, dx_ + 1140
    h_up, h_dn = H0 * 1.22, H0 * 0.86                              # an illustration: no real amounts
    add(LitTxt("INTEREST = FIXED RATE × ADJUSTED PRINCIPAL", dx_ - 700, dy_ - 330, 92, t_d0, t_int - 0.05, align="left",
               track=0.05, max_w=1700))
    add(LitTxt("PAID EVERY 6 MONTHS", dx_ - 700, dy_ - 245, 84, t_d0, t_adj, rgb=MUTE, dim_rgb=DIM2, align="left", track=0.07))
    add(Rule((dx_ - 640, y0), (dx_ + 1380, y0), t_d0, dur=0.01, width=6, rgb=MUTE))
    for x in (c1, c2, c3):
        add(Block(x - cw2, y0 - H0, x + cw2, y0, t_d0, dur=0.01, rgb=GHOST, dash=(34, 22), width=8, radius=8,
                  t_out=(t_pr + 0.1) if x != c3 else (t_mat + 0.2)))
    add(Block(c1 - cw2, y0 - H0, c1 + cw2, y0, t_pr - 0.05, dur=0.45, rgb=PAPER, grow="up", radius=8))
    add(Block(c2 - cw2, y0 - H0, c2 + cw2, y0, t_pr + 0.05, dur=0.45, rgb=PAPER, grow="up", radius=8))
    add(Block(c2 - cw2, y0 - h_up, c2 + cw2, y0 - H0 - 6, t_rise - 0.05, dur=0.6, rgb=ACCENT_FILL, grow="up", radius=8))
    add(Txt("+ CPI", c2 + cw2 + 40, y0 - H0 - 20, 110, t_cpi - 0.05, rgb=ACCENT, align="left", track=0.04))
    add(Units(c2 - 150, y0 - h_up - 70, "cent", 3, 80, t_int - 0.05, gap=30, counts=[(t_int - 0.05, 3, 0.45)], sfx=True))
    add(Block(c3 - cw2, y0 - h_dn, c3 + cw2, y0, t_mat - 0.05, dur=0.5, rgb=PAPER, grow="up", radius=8))
    add(Block(c3 - cw2, y0 - H0, c3 + cw2, y0 - h_dn, t_mat + 0.2, dur=0.01, rgb=GHOST, dash=(26, 18), width=7, radius=8,
              t_out=t_orig))
    add(Rule((c1 - cw2 - 40, y0 - H0), (c3 + cw2 + 40, y0 - H0), t_never - 0.05, dur=0.6, width=12, rgb=ACCENT, dash=(40, 26)))
    add(Block(c3 - cw2, y0 - H0, c3 + cw2, y0 - h_dn - 6, t_orig - 0.05, dur=0.4, rgb=ACCENT_FILL, grow="up", radius=8))
    add(Arrow((c3, y0 - h_dn + 120), (c3, y0 - H0 + 40), t_orig, dur=0.3, width=12, head=46, rgb=SEAL_INK))
    xr = c3 + cw2 + 70
    add(LitTxt("AT MATURITY:", xr, y0 - H0 - 120, 84, t_d0, t_mat - 0.05, rgb=MUTE, dim_rgb=DIM2, align="left", track=0.07))
    add(LitTxt("THE GREATER", xr, y0 - H0 - 20, 96, t_d0, t_never - 0.05, rgb=ACCENT, align="left", track=0.05))
    add(LitTxt("OF THE TWO", xr, y0 - H0 + 85, 96, t_d0, t_never - 0.05, rgb=ACCENT, align="left", track=0.05))
    for x, l1, l2, tl in ((c1, "AT THE START", "ORIGINAL PRINCIPAL", t_pr - 0.05), (c2, "IF PRICES RISE", "PRINCIPAL GOES UP", t_rise),
                          (c3, "IF PRICES FALL", "PRINCIPAL GOES DOWN", t_mat)):
        add(LitTxt(l1, x, y0 + 110, 100, t_d0, tl, track=0.05, max_w=740))
        add(LitTxt(l2, x, y0 + 200, 84, t_d0, tl + 0.1, rgb=MUTE, dim_rgb=DIM2, track=0.06, max_w=740))
    note("AN ILLUSTRATION  ·  NO REAL AMOUNTS  ·  TERMS: " + F.TIPS_TERMS + "  ·  " + F.SRC_TIPS, dx_ - 1740, dy_ + 690,
         t_d0 + 0.4, align="left", max_w=3400)
    frame(L(105) + 0.45, dx_ + 10, dy_, SW, SH, rot=0.1, strength=0.2, light=(dx_ - 1000, dy_ - 150), radius=2500)
    frame(t_pr + 0.2, dx_ + 15, dy_ + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.2, light=(dx_ + 200, dy_ + 100), radius=2300)
    frame(t_cpi + 0.2, dx_ + 20, dy_ + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(dx_ + 300, dy_ - 50), radius=2300)
    frame(t_adj + 0.2, dx_ + 24, dy_ + 7, SW, SH, zoom=Z * 1.026, rot=-0.04, strength=0.2, light=(dx_ + 300, dy_ - 150), radius=2400)
    frame(t_never + 0.3, dx_ + 28, dy_ + 9, SW, SH, zoom=Z * 1.034, rot=-0.08, strength=0.2, light=(dx_ + 1100, dy_), radius=2300)
    frame(E(107) - 0.1, dx_ + 33, dy_ + 10, SW, SH, zoom=Z * 1.04, rot=-0.12, strength=0.2, light=(dx_ + 400, dy_), radius=2900)

    # ================================================================ E  move 2 · I bonds: lines 108-112
    ex, ey = ctx.st(6, 4)
    t_e0 = L(108) - 0.8
    move_head(2, ex - 1740, ey - 620, t_e0, t_e0 + 0.05, "I BONDS", sub="US SAVINGS BONDS", sfx=False)
    t_rate, t_inf, t_res = W(108, "rate"), W(108, "inflation"), W(108, "resets")
    t_nov, t_start, t_551, t_140, t_fix = W(109, "November"), W(109, "start"), W(109, "five"), W(109, "one point"), W(109, "fixed")
    # left half (a close-up for lines 108-109): the rate as one bar, its two parts
    add(Land(ex - 1740, ey - 80, 300, F.IBOND_V[0], t_551 - 0.02, fmt=same(F.IBOND[0]), rgb=ACCENT, align="left",
             spin_from=t_e0 + 0.3, track=0.02))
    xr2 = ex - 1740 + tw(F.IBOND[0], 300, 0.02) + 90
    add(LitTxt("BONDS BOUGHT", xr2, ey - 300, 92, t_e0, t_nov - 0.05, rgb=MUTE, dim_rgb=DIM2, align="left", track=0.07))
    add(LitTxt(F.IBOND_ISSUED, xr2, ey - 185, 120, t_e0, t_nov - 0.05, align="left", track=0.04, max_w=ex - 120 - xr2))
    add(LitTxt("THE FIRST 6 MONTHS", xr2, ey - 80, 92, t_e0, t_start - 0.05, rgb=MUTE, dim_rgb=DIM2, align="left", track=0.07))
    bx0, bx1, by0, by1 = ex - 1740, ex - 200, ey + 80, ey + 240
    xf = bx0 + (bx1 - bx0) * F.IBOND_FIXED_SHARE
    add(Block(bx0, by0, bx1, by1, t_e0, dur=0.01, rgb=GHOST, dash=(34, 22), width=8, radius=12))
    add(LitTxt("THE RATE", bx0, by0 - 40, 84, t_e0, t_rate - 0.05, rgb=MUTE, dim_rgb=DIM2, align="left", track=0.08))
    add(Block(xf + 6, by0, bx1, by1, t_inf - 0.05, dur=0.6, rgb=ACCENT_FILL, radius=12))
    add(Block(bx0, by0, xf - 6, by1, t_140 - 0.05, dur=0.4, rgb=PAPER, radius=12))
    add(Land(bx0, by1 + 160, 130, F.IBOND_V[1], t_140 - 0.02, fmt=same(F.IBOND[1] + " FIXED"), align="left", spin_from=t_e0 + 0.3,
             track=0.03))
    add(LitTxt("FOR THE BOND'S LIFE", bx0, by1 + 255, 84, t_e0, t_fix - 0.05, rgb=MUTE, dim_rgb=DIM2, align="left", track=0.07))
    add(LitTxt("INFLATION PART", bx1, by1 + 160, 120, t_e0, t_inf - 0.05, rgb=ACCENT, align="right", track=0.05))
    add(LitTxt("CHANGES TWICE A YEAR", bx1, by1 + 255, 84, t_e0, t_res - 0.05, rgb=MUTE, dim_rgb=DIM2, align="right", track=0.07))
    # line 110: the pull-back; the right half appears as the camera leaves the close-up
    t_pb = L(110) - 0.1                                           # (the close-up's last key is at L(110) - 0.55)
    t_10k, t_12, t_5y, t_3m = W(110, "ten"), W(110, "twelve"), W(111, "five"), W(111, "three")
    t_keep, t_not = W(112, "keep"), W(112, "not")
    add(Txt("TRADE-OFFS", ex + 150, ey - 445, 100, t_pb, rgb=MUTE, align="left", track=0.08))
    rows_e = [(F.IBOND[2], F.IBOND_LIMIT, "MAXIMUM PER SSN, EACH CALENDAR YEAR  ·  ELECTRONIC", t_10k, t_10k + 0.25),
              (F.IBOND_HOLD_S, 12, "BEFORE YOU CAN CASH IN", t_12, t_12 + 0.2),
              ("−3 MONTHS", -3, "OF INTEREST LOST IF CASHED IN UNDER " + F.IBOND_EARLY_S, t_3m, t_5y - 0.05)]
    for k, (fig, v, sub, t_v, t_s) in enumerate(rows_e):
        yr_ = ey - 250 + 320 * k
        add(MiniPlate(ex + 930, yr_, 1560, 280, t_pb, radius=50))
        add(Land(ex + 230, yr_ + 15, 150, v, t_v - 0.02, fmt=same(fig), align="left", spin_from=t_pb + 0.2, track=0.03,
                 rgb=ACCENT if k == 2 else INK))
        add(LitTxt(sub, ex + 232, yr_ + 105, 84, t_pb, t_s, rgb=MUTE, dim_rgb=DIM2, align="left", track=0.06, max_w=1400))
    add(Seal(ex + 1555, ey - 585, 170, t_keep - 0.05, "KEEPS\nPACE", style="solid", rot=-8, ghost_from=t_pb + 0.2))
    add(LitTxt("NOT A WAY TO GET RICH", ex + 1345, ey - 555, 92, t_pb, t_not - 0.05, rgb=MUTE, dim_rgb=DIM2, align="right",
               track=0.06))
    note(F.SRC_IBOND + "  ·  5.51% APPLIES TO A BOND'S FIRST 6 MONTHS", ex - 1740, ey + 700, t_pb + 0.1, align="left", max_w=3400)
    # camera: close on the left half for lines 108-109, then the whole station
    zc = frame(L(108) + 0.45, ex - 920, ey - 100, 1640, 1270, rot=0.12, strength=0.18, light=(ex - 1000, ey + 150), radius=1900)
    frame(t_inf + 0.3, ex - 915, ey - 98, 1640, 1270, zoom=zc * 1.008, rot=0.08, strength=0.2, light=(ex - 700, ey + 200), radius=1700)
    frame(t_nov + 0.3, ex - 910, ey - 96, 1640, 1270, zoom=zc * 1.014, rot=0.04, strength=0.2, light=(ex - 700, ey - 200), radius=1700)
    frame(t_551 + 0.3, ex - 905, ey - 94, 1640, 1270, zoom=zc * 1.02, rot=0.0, strength=0.2, light=(ex - 1300, ey - 150), radius=1700)
    frame(t_140 + 0.3, ex - 900, ey - 92, 1640, 1270, zoom=zc * 1.026, rot=-0.04, strength=0.2, light=(ex - 1400, ey + 250),
          radius=1700)
    frame(L(110) - 0.55, ex - 898, ey - 91, 1640, 1270, zoom=zc * 1.028, rot=-0.05, strength=0.2, light=(ex - 1000, ey), radius=1900)
    frame(L(110) + 0.75, ex + 10, ey, SW, SH, rot=0.05, strength=0.2, light=(ex + 900, ey - 250), radius=2400)
    frame(t_10k + 0.3, ex + 15, ey + 5, SW, SH, zoom=Z * 1.008, rot=0.02, strength=0.2, light=(ex + 900, ey - 250), radius=2300)
    frame(t_12 + 0.3, ex + 18, ey + 6, SW, SH, zoom=Z * 1.016, rot=-0.02, strength=0.2, light=(ex + 900, ey + 70), radius=2300)
    frame(t_3m + 0.3, ex + 22, ey + 8, SW, SH, zoom=Z * 1.024, rot=-0.06, strength=0.2, light=(ex + 900, ey + 390), radius=2300)
    frame(t_keep + 0.3, ex + 26, ey + 9, SW, SH, zoom=Z * 1.032, rot=-0.1, strength=0.2, light=(ex + 1100, ey - 400), radius=2600)
    frame(E(112) - 0.1, ex + 30, ey + 10, SW, SH, zoom=Z * 1.038, rot=-0.13, strength=0.2, light=(ex, ey), radius=2900)

    # ================================================================ F  move 3 · long-term money; move 4 · your raise: 113-117
    fx, fy = ctx.st(6, 5)
    t_f0 = L(113) - 0.8
    move_head(3, fx - 1740, fy - 620, t_f0, W(113, "Third") - 0.05, "LONG-TERM MONEY", size=140)
    t_long, t_beat, t_fall, t_gua = W(114, "long"), W(114, "beating"), W(115, "fall"), W(115, "guarantee")
    # left: an illustration (not real data): mixed investments against a dashed keeping-pace line
    x0c, x1c, ys_c, unit = fx - 1700, fx - 700, fy + 80, 300.0
    us = [0, .07, .13, .2, .28, .36, .44, .5, .56, .62, .68, .75, .82, .88, .94, 1.0]
    vs = [0, .12, .05, .28, .38, .52, .22, -.22, -.36, -.18, .08, .34, .52, .46, .74, .92]
    pts = [(x0c + (x1c - x0c) * u, ys_c - unit * v) for u, v in zip(us, vs)]
    add(Rule((x0c, ys_c), (x1c, ys_c), t_f0, dur=0.01, width=8, rgb=MUTE, dash=(30, 20)))
    add(Arrow((x0c, fy + 430), (x1c + 90, fy + 430), t_f0, dur=0.01, width=6, head=34, rgb=MUTE))
    add(Txt("TIME", x1c + 90, fy + 520, 84, t_f0, rgb=MUTE, align="right", track=0.08))
    add(Series(pts, t_long - 0.05, dur=t_beat - t_long + 0.1, width=16, rgb=INK, dot=0, sfx=True))
    add(LitTxt("MIXED", x1c + 40, pts[-1][1] - 10, 110, t_f0, t_beat - 0.05, align="left", track=0.05))
    add(LitTxt("INVESTMENTS", x1c + 40, pts[-1][1] + 100, 110, t_f0, t_beat - 0.05, align="left", track=0.05))
    add(Txt("KEEPING PACE", x1c + 40, ys_c + 20, 92, t_f0, rgb=MUTE, align="left", track=0.06))
    add(Txt("WITH PRICES", x1c + 40, ys_c + 105, 84, t_f0, rgb=MUTE, align="left", track=0.06))
    dpx, dpy = pts[8]
    add(PenMark("ellipse", (pts[7][0] + pts[9][0]) / 2, dpy - 20, 420, 230, t_in=t_fall - 0.05, dur=0.45, width=12, seed=5, rgb=ACCENT))
    add(Txt("DROPS CAN LAST YEARS", (pts[7][0] + pts[9][0]) / 2, fy + 345, 92, t_fall + 0.25, rgb=ACCENT, track=0.06))
    add(Seal(fx - 300, fy + 430, 185, t_gua - 0.05, "NO\nGUARANTEE", style="hollow", rot=-9, ghost_from=t_f0 + 0.2))
    note("AN ILLUSTRATION  ·  NOT REAL DATA  ·  NOT A FORECAST", fx - 1740, fy + 690, t_f0 + 0.3, align="left", max_w=1700)
    # right: move 4: a raise against prices as paper tags on one scale (ch2 F / ch5 D's look)
    t_4 = W(116, "Fourth")
    move_head(4, fx + 100, fy - 620, t_f0, t_4 - 0.05, "YOUR RAISE VS PRICES", size=140)
    add(Veil(ctx.board, fx + 40, fy - 760, fx + 1800, fy + 820, t_f0 - 0.4, t_out=t_4 - 0.35, strength=0.7, dur=0.01, z=91))
    t_r3, t_rise2, t_p37, t_small, t_pay, t_cut = (W(117, "three"), W(117, "rise"), W(117, "three", nth=1), W(117, "small"),
                                                   W(117, "pay"), W(117, "cut"))
    ybf, kf = fy + 210, 170.0                                      # last year's level; px per % point
    tag_w, tag_h = 380, 270
    v_r, v_p, v_real = F.RAISE_V
    add(Rule((fx + 220, ybf), (fx + 1600, ybf), t_f0, dur=0.01, width=6, rgb=MUTE, dash=(30, 20)))
    tags = [(fx + 440, "RAISE", v_r, t_r3 - 0.05, 0.6, t_r3, F.RAISE_EX[0], False, t_f0),
            (fx + 900, "PRICES", v_p, t_rise2 - 0.05, 0.6, t_p37, F.RAISE_EX[1], False, t_f0),
            (fx + 1360, "REAL PAY", v_real, t_pay - 0.05, 0.45, t_cut, F.RAISE_EX[2], True, t_small - 0.15)]
    for (x, lab, v, t_mv, dur, t_v, txt, hollow, t_in) in tags:
        sz = 96 if hollow else 104
        tag = PaperTag(x, ybf, tag_w, tag_h, t_in, lines=[(lab, sz, 148)], hollow=hollow)
        num = Land(x, ybf + 248, 135, v, t_v - 0.02, fmt=same(txt), rgb=ACCENT if hollow else PAPER_INK,
                   spin_rgb=ACCENT if hollow else PAPER_MUTE, spin_from=t_in + 0.1, shadow=False)
        add(Shift(kit.Group([tag, num]), a=(0, 0), b=(0, -v * kf), t0=t_mv, dur=dur))
        y_end = ybf - v * kf + (tag_h if v > 0 else 0)
        add(Rule((x, ybf), (x, y_end), t_mv + dur * 0.8, dur=0.3, width=6, rgb=ACCENT if hollow else MUTE, dash=(20, 16)))
    note("AN EXAMPLE  ·  REAL PAY: " + F.RAISE_MATH, fx + 100, fy + 690, t_f0 + 0.4, align="left", max_w=1640)
    note("AS IN THE YEAR TO SEPT 2026 (BLS)", fx + 100, fy + 775, t_f0 + 0.5, align="left", max_w=1640)
    vx, vy = ctx.along(6, 5)
    add(Arrow((fx - 1650, fy + 560), (fx - 1650 + vx * 1600, fy + 560 + vy * 1600), W(117, "disguise") - 0.1, dur=0.5, width=20,
              head=85, rgb=ACCENT, sfx=True))
    frame(L(113) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.22, light=(fx - 900, fy - 150), radius=1900)
    frame(t_long + 0.2, fx + 14, fy + 4, SW, SH, zoom=Z * 1.01, rot=0.06, strength=0.22, light=(fx - 1100, fy), radius=1800)
    frame(t_beat + 0.3, fx + 18, fy + 6, SW, SH, zoom=Z * 1.018, rot=0.02, strength=0.22, light=(fx - 800, fy - 100), radius=1800)
    frame(t_fall + 0.3, fx + 22, fy + 8, SW, SH, zoom=Z * 1.025, rot=-0.02, strength=0.22, light=(fx - 1050, fy + 150), radius=1800)
    frame(t_gua + 0.3, fx + 25, fy + 9, SW, SH, zoom=Z * 1.03, rot=-0.05, strength=0.22, light=(fx - 600, fy + 250), radius=1900)
    frame(t_4 + 0.35, fx + 28, fy + 10, SW, SH, zoom=Z * 1.034, rot=-0.08, strength=0.2, light=(fx + 900, fy - 150), radius=2000)
    frame(t_p37 + 0.3, fx + 32, fy + 10, SW, SH, zoom=Z * 1.038, rot=-0.11, strength=0.2, light=(fx + 900, fy), radius=2000)
    frame(E(117) - 0.15, fx + 30 + vx * 60, fy + 8 + vy * 60, SW, SH, zoom=Z * 1.04, rot=-0.06, strength=0.2,
          light=(fx + 300, fy + 100), radius=2900)
