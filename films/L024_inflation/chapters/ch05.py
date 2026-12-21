"""Chapter 5  V · WHO WINS, WHO LOSES  (lines 75-94).  The second turn runs on along the bottom of the coin and up its left
side (stations 5A..5F = slots 32-37); the moves run left, then up, then up-right.

Stations (ctx.st(5, k), k = 0..5 in visiting order):
    A k=0  lines 75-77  THE LOSERS: a hollow verdigris seal LOSE stamped on "losers" (a dashed '?' slot on arrival), CASH
                        SAVERS on "cash"; three columns on one scale (185 px a point), laid out on arrival: CASH 0% on
                        "drawer", SAVINGS (its bar on "account"), PRICES +3.7% (its bar jumps on "inflation"); on "loses"
                        a dashed verdigris line at the prices level and the gaps under it hatched: BEHIND PRICES; the
                        FDIC's 0.39% lands on "zero" and is ringed on "according"
    B k=1  lines 78-81  THE WINNERS (pays off chapter I's WHO WINS? tag): P04 (house keys on dollar bills) with a solid
                        verdigris seal WIN on "winners"; AN EXAMPLE: the same payment as 20 bills (ONE BILL = $100) in three
                        rows, dim on arrival: START $2,000 on "two"; YEAR 10: the last 5.1 bills go hollow, ≈ $1,490 on
                        "fourteen"; YEAR 20: the last 8.9 go hollow, ≈ $1,100 on "eleven"; ASSUMED: 3% INFLATION on "three"
    C k=2  lines 82-84  THE TWIST (an illustration): a beam balance, LENDER (a pile of bills) and FIXED-RATE BORROWER; on
                        "moves" bills slide along the beam to the borrower and the beam tips the borrower's way (VALUE);
                        on "cheaper" every bill left with the lender turns partly hollow (THE BANK IS REPAID IN DOLLARS THAT
                        BUY LESS); two conditions struck in turn: INFLATION HIGHER THAN PEOPLE EXPECTED on "higher", INCOME
                        STILL GROWING on "income"
    D k=3  lines 85-87  WORKERS: P05 (an illustrative photo) with a cream seal IT DEPENDS on "depends"; PAY VS PRICES, 12
                        MONTHS TO SEPT 2026, as paper price tags on one scale from the Sept 2025 level (120 px a point; a
                        callback to chapter II's tags): PAY rises 3.0 on "rose" (+3.0% on "three"), PRICES 3.7 on "Prices"
                        (+3.7% on "three point"), a hollow REAL PAY tag on "Real" sinks 0.7 on "fell" (−0.7% on "zero")
    E k=4  lines 88-89  THE SCOREBOARD (roughly): one sunk plate, three rows laid out dim with '?' seal slots: CASH SAVERS ·
                        LENDERS (LOSE on "lose"), FIXED-RATE BORROWERS (WIN on "win"), WORKERS (IT DEPENDS on "depending")
    F k=5  lines 90-94  THE REAL RETURN: left, the formula on a sunk plate, laid out dim and lit term by term as the voice
                        reads it (REAL RETURN =, 1 + RATE, the bar on "divided", 1 + INFLATION, − 1); ≈ RATE − INFLATION on
                        "rate"; right, chapter I's drawer (100 bills, dim) lights on "drawer", its last 3.6 go hollow on
                        "lost": −$360 on "three"; −$370 (RATE − INFLATION) on "not", struck through on "seventy"; line 94:
                        PRICES +3.74% on "three", then $10,000 ÷ 1.0374 ≈ $9,640 (verdigris) piece by piece; arrow out
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Nothing here is added after
E(94) + 0.4; scene.py adds the turn (hallmark V, medallion VI).
"""
import kit
from kit import Txt
from engine import PenMark, Print

from items import (ACCENT, ACCENT_FILL, GHOST, INK, MUTE, PAPER_INK, PAPER_MUTE, Arrow, Balance, Block, Disc, Hatch, Icon,
                   JumpBar, LitTxt, MiniPlate, OnPan, PaperTag, Rule, Seal, Shift, Strike, Units)

DIM2 = (84, 66, 58)                                                # an unlit small line (dimmer than GHOST)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    same = lambda s_: (lambda v_: s_)                                                  # noqa: E731  (a fixed label for Land)

    # ================================================================ A  the losers: cash savers: lines 75-77
    ax, ay = ctx.st(5, 0)
    t_a0 = L(75) - 0.1                                            # after medallion V's hold (its frame shows this field's edge)
    head("RATE PER YEAR  ·  WHAT THE MONEY EARNS VS PRICES", ax - 1740, ay - 620, t_a0, align="left", max_w=2400)
    t_los, t_cash = W(75, "losers"), W(75, "cash")
    t_dr, t_acc, t_inf, t_loses, t_buy = W(76, "drawer"), W(76, "account"), W(76, "inflation"), W(76, "loses"), W(76, "buying")
    t_mid, t_zero, t_acc2 = W(77, "mid"), W(77, "zero"), W(77, "according")
    sx, sy = ax - 1330, ay - 170
    add(Seal(sx, sy, 320, t_los + 0.05, "LOSE", style="hollow", rot=-10, ghost_from=t_a0))
    add(LitTxt("CASH SAVERS", sx, ay + 330, 150, t_a0, t_cash - 0.05, track=0.05))
    add(LitTxt("CASH AT HOME,", sx, ay + 450, 92, t_a0, t_dr - 0.05, rgb=MUTE, dim_rgb=DIM2, track=0.07))
    add(LitTxt("LOW-RATE ACCOUNTS", sx, ay + 550, 92, t_a0, t_acc - 0.05, rgb=MUTE, dim_rgb=DIM2, track=0.07))
    y0, ky, bw = ay + 260, 160.0, 180                              # base line; px per % point; half a column's width
    cols = [("CASH", ax - 250, 0.0, "NO INTEREST", t_dr - 0.05),
            ("SAVINGS", ax + 550, F.SAV_V, "US AVG, " + F.SRC_FDIC.split(", ")[1].split(" (")[0], t_acc - 0.05),
            ("PRICES", ax + 1380, F.YOY_SEP26 * 100, "CPI-U, TO SEPT 2026", t_inf - 0.05)]
    yp = y0 - F.YOY_SEP26 * 100 * ky                               # the prices level
    add(Rule((ax - 520, y0), (ax + 1660, y0), t_a0, dur=0.01, width=8, rgb=MUTE))
    for name, x, v, sub, t_c in cols:
        add(Txt(name, x, y0 + 120, 110, t_a0, track=0.06))
        add(LitTxt(sub, x, y0 + 215, 84, t_a0, t_c + 0.1 if name != "SAVINGS" else t_mid - 0.05, rgb=MUTE, dim_rgb=DIM2,
                   track=0.06))
        if v > 0:
            add(JumpBar(x - bw, x + bw, y0, y0 - v * ky, t_c, dur=0.5 if v > 1 else 0.3, rgb=INK if name == "PRICES" else INK,
                        back=1.3, ghost=t_a0 if name == "PRICES" else None, radius=8))
    add(Txt("0%", cols[0][1], y0 - 40, 170, t_dr - 0.05, track=0.03))
    xs_ = cols[1][1]
    sav = add(Land(xs_, y0 - F.SAV_V * ky - 40, 170, F.SAV_V, t_zero - 0.02, fmt=same(F.SAV_S), rgb=ACCENT, spin_from=t_a0 + 0.3))
    add(Txt(F.YOY_PLUS, cols[2][1], yp - 40, 170, t_inf + 0.25, track=0.03))
    # what the cash and the savings fall behind each year: the gap up to the prices level
    add(Rule((ax - 470, yp), (cols[2][1] - bw - 20, yp), t_loses - 0.15, dur=0.5, width=10, rgb=ACCENT, dash=(34, 22)))
    for name, x, v, _, _ in cols[:2]:
        add(Hatch(x - bw, yp, x + bw, y0 - v * ky - 230, t_loses + 0.15, dur=0.45, rgb=ACCENT, grow="down", spacing=30, width=6))
    add(Txt("BEHIND PRICES", (cols[0][1] + cols[1][1]) / 2, yp - 50, 120, t_buy, rgb=ACCENT, track=0.06))
    add(PenMark("ellipse", xs_, y0 - F.SAV_V * ky - 100, 520, 220, t_in=t_acc2, dur=0.45, width=12, seed=4, rgb=ACCENT))
    note(F.SRC_FDIC, ax - 1740, ay + 690, t_mid, align="left", max_w=3400)
    note("PRICES: CPI-U, 12 MONTHS TO SEPT 2026  ·  " + F.SRC_CPI, ax - 1740, ay + 775, t_a0 + 0.4, align="left", max_w=3400)
    frame(L(75) + 0.55, ax + 10, ay, SW, SH, rot=0.1, strength=0.18, light=(sx, sy), radius=2400)
    frame(t_dr + 0.3, ax + 15, ay + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.2, light=(ax + 300, ay + 100), radius=2500)
    frame(t_loses + 0.4, ax + 20, ay + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(ax + 150, ay - 100), radius=2400)
    frame(t_zero + 0.3, ax + 25, ay + 5, SW, SH, zoom=Z * 1.03, rot=-0.06, strength=0.2, light=(xs_, ay), radius=2300)
    frame(t_acc2 + 0.5, ax + 30, ay + 10, SW, SH, zoom=Z * 1.036, rot=-0.1, strength=0.2, light=(xs_ - 200, ay + 300), radius=2500)
    frame(E(77) - 0.1, ax + 35, ay + 10, SW, SH, zoom=Z * 1.045, rot=-0.15, strength=0.2, light=(ax, ay), radius=2900)

    # ================================================================ B  the winners: fixed-rate borrowers: lines 78-81
    bx, by = ctx.st(5, 1)
    t_b0 = L(78) - 0.8
    head("FIXED-RATE BORROWERS  ·  AN EXAMPLE", bx - 1740, by - 620, t_b0, align="left", max_w=1900)
    t_win = W(78, "winners")
    t_two, t_3, t_ten, t_14 = W(79, "two"), W(80, "three"), W(80, "ten"), W(80, "fourteen")
    t_20, t_11 = W(81, "twenty"), W(81, "eleven")
    add(Print("P04", bx - 1100, by - 40, 1240, rot=-1.2, t_in=t_b0, border=0.0, pin=False))
    add(Txt("PHOTO: HOUSE KEYS ON DOLLAR BILLS", bx - 1720, by + 530, 88, t_b0, rgb=MUTE, align="left", track=0.06, max_w=1240))
    add(Seal(bx - 560, by - 320, 210, t_win - 0.05, "WIN", style="solid", rot=12, ghost_from=t_b0 + 0.2))
    add(Txt(F.ASSUMED_S, bx + 1740, by - 620, 100, t_3 - 0.05, rgb=ACCENT, align="right", track=0.06))
    gx, cw, cg = bx + 420, 118, 14
    rows = [("START", F.PAY_S, INK, F.PAY_BILLS, t_two, t_two, "THE PAYMENT: 20 BILLS"),
            ("YEAR 10", F.PAY10_S, ACCENT, F.PAY10_BILLS, t_ten, t_14, "IN TODAY'S PRICES"),
            ("YEAR 20", F.PAY20_S, ACCENT, F.PAY20_BILLS, t_20, t_11, "IN TODAY'S PRICES")]
    for k, (name, val, vrgb, kept, t_on, t_val, sub) in enumerate(rows):
        yk = by - 470 + 400 * k
        add(LitTxt(name, bx - 260, yk + 10, 110, t_b0, t_on - 0.05, align="left", track=0.06))
        add(Land(bx - 260, yk + 230, 190, kept * 100, t_val - 0.02, fmt=same(val), rgb=vrgb, align="left", spin_from=t_b0 + 0.3,
                 max_w=620))
        paints = [(0, 20, t_b0, "dim"), (0, 20, t_on - 0.05, "ink")]
        if kept < 20:
            paints.append((kept, 20, t_val + 0.1, "lost"))
        add(Units(gx, yk - 60, "bill", 10, cw, t_b0, gap=cg, counts=[(t_b0, 20, 0.01)], paint=paints, sfx=False))
        add(LitTxt(sub, gx + 10 * (cw + cg) - cg, yk + 165, 84, t_b0, t_val + 0.2 if k else t_on + 0.2, rgb=MUTE, dim_rgb=DIM2,
                   align="right", track=0.06))
    note("AN EXAMPLE, NOT A QUOTE  ·  THE PAYMENT DEFLATED AT THE ASSUMED 3%, COMPOUNDED YEARLY  ·  ONE BILL = $100",
         bx - 1740, by + 690, t_3 + 0.2, align="left", max_w=3400)
    frame(L(78) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.2, light=(bx - 900, by - 200), radius=2500)
    frame(t_two + 0.3, bx + 15, by + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.2, light=(gx + 500, by - 400), radius=2300)
    frame(t_14 + 0.3, bx + 20, by + 5, SW, SH, zoom=Z * 1.022, rot=-0.02, strength=0.2, light=(gx + 300, by - 50), radius=2300)
    frame(t_11 + 0.3, bx + 25, by + 10, SW, SH, zoom=Z * 1.032, rot=-0.08, strength=0.2, light=(gx + 300, by + 330), radius=2300)
    frame(E(81) - 0.1, bx + 30, by + 10, SW, SH, zoom=Z * 1.04, rot=-0.12, strength=0.2, light=(bx, by), radius=2900)

    # ================================================================ C  the twist: lender -> borrower: lines 82-84 (an illustration)
    cx, cy = ctx.st(5, 2)
    t_c0 = L(82) - 0.8
    head("THE TWIST  ·  AN ILLUSTRATION", cx - 1740, cy - 620, t_c0, align="left", max_w=1900)
    t_mv, t_val, t_lend, t_borr = W(82, "moves"), W(82, "value"), W(82, "lenders"), W(82, "borrowers")
    t_paid, t_chp = W(83, "paid"), W(83, "cheaper")
    t_hi, t_inc = W(84, "higher"), W(84, "income")
    px0, py0, arm = cx - 650, cy - 300, 760
    bal = add(Balance(px0, py0, arm, 400, t_c0, tilt=[(t_mv + 0.35, 8.0, 1.0)], post=780, pan_w=520,
                      flow=(t_mv - 0.05, t_mv + 1.0, 3, 0.9, 100)))
    pw_, pg_ = 100, 12
    (lx, ly), (rx, ry) = bal.pan_xy("L", -1), bal.pan_xy("R", -1)
    left = Units(lx - 2 * (pw_ + pg_) + pg_ / 2, ly - 12, "bill", 4, pw_, t_c0, gap=pg_, origin="bottom",
                 counts=[(t_c0, 12, 0.01), (t_mv + 0.05, 9, 0.6)],
                 paint=[(i + 0.7, i + 1, t_chp - 0.05 + 0.03 * i, "lost") for i in range(9)], sfx=False)
    right = Units(rx - 2 * (pw_ + pg_) + pg_ / 2, ry - 12, "bill", 4, pw_, t_c0, gap=pg_, origin="bottom",
                  counts=[(t_c0, 4, 0.01), (t_mv + 0.75, 7, 0.5)], sfx=False)
    add(OnPan(left, bal, "L")); add(OnPan(right, bal, "R"))
    add(Txt("VALUE", px0 + 260, py0 - 170, 110, t_val - 0.05, rgb=ACCENT, track=0.08))
    add(Icon("bank", lx, cy + 440, 170, t_c0, rgb=GHOST, recolor=[(t_lend - 0.05, INK)], sfx=False))
    add(LitTxt("LENDER", lx, cy + 640, 120, t_c0, t_lend - 0.05, track=0.06))
    add(Icon("home", rx, cy + 440, 170, t_c0, rgb=GHOST, recolor=[(t_borr - 0.05, INK)], sfx=False))
    add(LitTxt("FIXED-RATE BORROWER", rx, cy + 640, 120, t_c0, t_borr - 0.05, track=0.06))
    qx = cx + 650
    add(LitTxt("THE BANK IS REPAID IN", qx, cy - 470, 92, t_c0, t_paid - 0.05, rgb=MUTE, dim_rgb=DIM2, align="left", track=0.07))
    add(LitTxt("DOLLARS THAT BUY LESS", qx, cy - 340, 110, t_c0, t_chp - 0.05, rgb=ACCENT, align="left", track=0.05, max_w=1080))
    add(Txt("THE TWIST IS BIGGEST WHEN", qx, cy - 150, 88, t_c0 + 0.2, rgb=MUTE, align="left", track=0.07))
    for k, (num, l1, l2, tt) in enumerate((("1", "INFLATION HIGHER", "THAN PEOPLE EXPECTED", t_hi - 0.05),
                                           ("2", "INCOME STILL", "GROWING", t_inc - 0.05))):
        yy = cy + 30 + 330 * k
        add(Disc(qx + 80, yy - 30, 80, t_c0, strike_t=tt, big=num, big_size=100, shake=False))
        add(LitTxt(l1, qx + 210, yy - 20, 120, t_c0, tt + 0.05, align="left", track=0.05, max_w=860))
        add(LitTxt(l2, qx + 210, yy + 100, 120, t_c0, tt + 0.1, align="left", track=0.05, max_w=860))
    note("AN ILLUSTRATION  ·  NO REAL AMOUNTS", cx - 1740, cy + 770, t_c0 + 0.4, align="left", max_w=1900)
    frame(L(82) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.2, light=(px0, cy), radius=2600)
    frame(t_mv + 0.3, cx + 15, cy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.2, light=(px0, py0 + 200), radius=2400)
    frame(t_borr + 0.2, cx + 20, cy + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(rx, cy + 300), radius=2300)
    frame(t_chp + 0.2, cx + 25, cy + 5, SW, SH, zoom=Z * 1.026, rot=-0.05, strength=0.2, light=(lx + 900, cy - 250), radius=2500)
    frame(t_hi + 0.3, cx + 30, cy + 10, SW, SH, zoom=Z * 1.034, rot=-0.1, strength=0.2, light=(qx + 500, cy + 50), radius=2200)
    frame(t_inc + 0.3, cx + 35, cy + 10, SW, SH, zoom=Z * 1.04, rot=-0.14, strength=0.2, light=(qx + 500, cy + 300), radius=2300)
    frame(E(84) - 0.1, cx + 40, cy + 15, SW, SH, zoom=Z * 1.045, rot=-0.18, strength=0.2, light=(cx, cy), radius=2900)

    # ================================================================ D  workers: pay vs prices, Sept 2026: lines 85-87
    dx_, dy_ = ctx.st(5, 3)
    t_d0 = L(85) - 0.8
    head("PAY VS PRICES  ·  12 MONTHS TO SEPT 2026", dx_ - 1740, dy_ - 620, t_d0, align="left", max_w=1900)
    t_dep = W(85, "depends")
    t_rose, t_3p, t_pr, t_37 = W(86, "rose"), W(86, "three"), W(86, "Prices"), W(86, "three", nth=1)
    t_real, t_fell, t_07 = W(87, "Real"), W(87, "fell"), W(87, "zero")
    add(Print("P05", dx_ - 1110, dy_ - 60, 1250, rot=1.0, t_in=t_d0, border=0.0, pin=False))
    add(Txt("AN ILLUSTRATIVE PHOTO:", dx_ - 1730, dy_ + 470, 88, t_d0, rgb=MUTE, align="left", track=0.06))
    add(Txt("AN UNNAMED WORKER", dx_ - 1730, dy_ + 570, 88, t_d0, rgb=MUTE, align="left", track=0.06))
    add(Seal(dx_ - 580, dy_ - 300, 210, t_dep - 0.05, "IT\nDEPENDS", style="plain", rot=-8, ghost_from=t_d0 + 0.2))
    ybf, kf = dy_ + 130, 120.0                                     # the Sept 2025 level; px per % point
    tag_w, tag_h = 520, 330
    v_pay, v_pri, v_real = F.WAGE26_V
    add(Rule((dx_ - 400, ybf), (dx_ + 1480, ybf), t_d0, dur=0.01, width=6, rgb=MUTE, dash=(30, 20)))
    add(Txt("SEPT 2025", dx_ + 1740, ybf - 40, 92, t_d0, rgb=MUTE, align="right", track=0.07))
    tags = [(dx_ - 90, "PAY", v_pay, t_rose - 0.05, 0.6, t_3p, F.WAGE26[0], False, t_d0),
            (dx_ + 560, "PRICES", v_pri, t_pr - 0.05, 0.7, t_37, F.WAGE26[1], False, t_d0),
            (dx_ + 1210, "REAL PAY", v_real, t_fell - 0.05, 0.5, t_07, F.WAGE26[2], True, t_real - 0.1)]
    for (x, lab, v, t_mv2, dur, t_v, txt, hollow, t_in) in tags:
        sz = 112 if hollow else 124
        tag = PaperTag(x, ybf, tag_w, tag_h, t_in, lines=[(lab, sz, 160)], hollow=hollow)
        num = Land(x, ybf + 300, 175, v, t_v - 0.02, fmt=same(txt), rgb=ACCENT if hollow else PAPER_INK,
                   spin_rgb=ACCENT if hollow else PAPER_MUTE, spin_from=t_in + 0.1, shadow=False)
        add(Shift(kit.Group([tag, num]), a=(0, 0), b=(0, -v * kf), t0=t_mv2, dur=dur))
        y_end = ybf - v * kf + (tag_h if v > 0 else 0)
        add(Rule((x, ybf), (x, y_end), t_mv2 + dur * 0.8, dur=0.3, width=6, rgb=ACCENT if hollow else MUTE, dash=(20, 16)))
    note("PAY: AVERAGE HOURLY EARNINGS  ·  PRICES: CPI-U  ·  REAL PAY: PAY ADJUSTED FOR PRICES", dx_ - 1740, dy_ + 690,
         t_d0 + 0.4, align="left", max_w=3400)
    note(F.SRC_RE26, dx_ - 1740, dy_ + 775, t_d0 + 0.5, align="left", max_w=3400)
    frame(L(85) + 0.45, dx_ + 10, dy_, SW, SH, rot=0.1, strength=0.2, light=(dx_ - 900, dy_ - 200), radius=2500)
    frame(t_dep + 0.3, dx_ + 15, dy_ + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.2, light=(dx_ - 600, dy_ - 300), radius=2400)
    frame(t_3p + 0.3, dx_ + 20, dy_ + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(dx_ + 200, dy_ - 100), radius=2300)
    frame(t_37 + 0.3, dx_ + 25, dy_ + 5, SW, SH, zoom=Z * 1.028, rot=-0.06, strength=0.2, light=(dx_ + 500, dy_ - 100), radius=2300)
    frame(t_07 + 0.2, dx_ + 30, dy_ + 10, SW, SH, zoom=Z * 1.036, rot=-0.1, strength=0.2, light=(dx_ + 900, dy_ + 200), radius=2400)
    frame(E(87) - 0.1, dx_ + 35, dy_ + 10, SW, SH, zoom=Z * 1.042, rot=-0.14, strength=0.2, light=(dx_ + 400, dy_), radius=2900)

    # ================================================================ E  the scoreboard: lines 88-89
    ex, ey = ctx.st(5, 4)
    t_e0 = L(88) - 0.8
    head("THE SCOREBOARD  ·  ROUGHLY", ex - 1740, ey - 620, t_e0, align="left", max_w=1900)
    add(MiniPlate(ex, ey + 20, 3500, 1180, t_e0, radius=70))
    rows_e = [(("drawer", "bank"), "CASH SAVERS  ·  LENDERS", "EARNING LESS THAN PRICES RISE", W(88, "cash"), "LOSE", "hollow",
               W(88, "lose")),
              (("home",), "FIXED-RATE BORROWERS", "REPAYING WITH CHEAPER DOLLARS", W(88, "Fixed"), "WIN", "solid", W(88, "win")),
              (("person",), "WORKERS", "DEPENDS ON PAY VS PRICES", W(89, "Workers"), "IT\nDEPENDS", "plain", W(89, "depending"))]
    for k, (icons, name, sub, t_n, verdict, style, t_v) in enumerate(rows_e):
        yr_ = ey - 330 + 350 * k
        for j, ic in enumerate(icons):
            add(Icon(ic, ex - 1480 + 250 * j, yr_ - 10, 200, t_e0, rgb=GHOST, recolor=[(t_n - 0.05, INK)], sfx=False))
        add(LitTxt(name, ex - 980, yr_ + 10, 150, t_e0, t_n - 0.05, align="left", track=0.05, max_w=1800))
        add(LitTxt(sub, ex - 978, yr_ + 115, 88, t_e0, t_n + 0.1, rgb=MUTE, dim_rgb=DIM2, align="left", track=0.07))
        add(Seal(ex + 1400, yr_ + 10, 168, t_v - 0.05, verdict, style=style, rot=-8 + 6 * k, ghost_from=t_e0 + 0.2))
        if k:
            add(Rule((ex - 1600, yr_ - 175), (ex + 1600, yr_ - 175), t_e0, dur=0.01, width=4, rgb=GHOST))
    note("TENDENCIES, NOT RULES  ·  THE FIGURES ARE IN THIS CHAPTER'S STATIONS", ex - 1740, ey + 765, t_e0 + 0.4, align="left",
         max_w=3400)
    frame(L(88) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.2, light=(ex - 600, ey - 330), radius=2500)
    frame(W(88, "lose") + 0.2, ex + 15, ey + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.2, light=(ex + 300, ey - 330),
          radius=2400)
    frame(W(88, "win") + 0.2, ex + 20, ey + 5, SW, SH, zoom=Z * 1.022, rot=-0.02, strength=0.2, light=(ex + 300, ey + 20),
          radius=2400)
    frame(W(89, "depending") + 0.25, ex + 25, ey + 10, SW, SH, zoom=Z * 1.032, rot=-0.08, strength=0.2, light=(ex + 300, ey + 370),
          radius=2400)
    frame(E(89) - 0.1, ex + 30, ey + 10, SW, SH, zoom=Z * 1.038, rot=-0.12, strength=0.2, light=(ex, ey), radius=2900)

    # ================================================================ F  the formula; the drawer's math: lines 90-94
    fx, fy = ctx.st(5, 5)
    t_f0 = L(90) - 0.8
    head("THE REAL RETURN  ·  WHICH SIDE ARE YOU ON?", fx - 1740, fy - 620, t_f0, align="left", max_w=1600)
    t_side, t_form = W(90, "side"), W(90, "formula")
    t_rr, t_n1, t_div, t_n2, t_min = W(91, "real"), W(91, "one"), W(91, "divided"), W(91, "one", nth=1), W(91, "minus")
    t_sc, t_rate = W(92, "shortcut"), W(92, "rate")
    t_dw, t_lost, t_360, t_not, t_370 = W(93, "drawer"), W(93, "lost"), W(93, "three"), W(93, "not"), W(93, "seventy")
    t_374, t_10k, t_dv, t_964, t_40 = W(94, "three"), W(94, "ten"), W(94, "divided"), W(94, "nine"), W(94, "forty")
    # left: the formula on a sunk plate, laid out dim on arrival, lit term by term as the voice reads it
    add(MiniPlate(fx - 900, fy - 215, 1640, 660, t_f0, radius=60))
    add(LitTxt("REAL RETURN =", fx - 1620, fy - 420, 120, t_f0, t_form - 0.05, rgb=MUTE, dim_rgb=DIM2, align="left", track=0.07))
    xf = fx - 1060
    add(LitTxt("1 + RATE", xf, fy - 200, 170, t_f0, t_n1 - 0.05, track=0.04))
    add(Rule((xf - 500, fy - 150), (xf + 500, fy - 150), t_f0, dur=0.01, width=10, rgb=GHOST, t_out=t_div))
    add(Rule((xf - 500, fy - 150), (xf + 500, fy - 150), t_div - 0.05, dur=0.35, width=10, rgb=INK))
    add(LitTxt("1 + INFLATION", xf, fy + 20, 170, t_f0, t_n2 - 0.05, track=0.04))
    add(LitTxt("− 1", xf + 600, fy - 95, 170, t_f0, t_min - 0.05, align="left", track=0.04))
    add(LitTxt("SHORTCUT", fx - 1720, fy + 255, 92, t_f0, t_sc - 0.05, rgb=MUTE, dim_rgb=DIM2, align="left", track=0.08))
    add(LitTxt("≈ RATE − INFLATION", fx - 1720, fy + 420, 170, t_f0, t_rate - 0.05, rgb=ACCENT, align="left", track=0.03))
    # line 94: the drawer's own numbers in the formula
    add(Txt(F.P_S, fx - 1720, fy + 600, 140, t_10k - 0.05, align="left", track=0.03))
    add(Txt("÷ " + F.R4_S, fx - 1720 + tw(F.P_S + " ", 140, 0.03), fy + 600, 140, t_dv - 0.05, align="left", track=0.03))
    add(Land(fx - 1720 + tw(F.P_S + " ÷ " + F.R4_S + " ", 140, 0.03), fy + 600, 140, F.cash_real, t_964 - 0.02, fmt=same(F.KEPT_S),
             rgb=ACCENT, align="left"))
    note("CPI-U: " + F.IDX_STEP_S, fx - 1720, fy + 760, t_f0 + 0.4, align="left", max_w=1600)
    # right: chapter I's drawer, dim on arrival; it lights on "drawer"; its last 3.6 bills go hollow on "lost"
    gx, gy, gw_, gg = fx + 230, fy - 600, 120, 14
    add(Txt("THE DRAWER  ·  CHAPTER I", gx, fy - 620 - 0, 88, t_f0, rgb=MUTE, align="left", track=0.07))
    gy += 40
    grid = add(Units(gx, gy, "bill", 10, gw_, t_f0, gap=gg, counts=[(t_f0, F.N_BILLS, 0.01)],
                     paint=[(0, 100, t_f0, "dim"), (0, 100, t_dw - 0.05, "ink"), (F.KEPT_BILLS, F.N_BILLS, t_lost + 0.1, "lost")],
                     sfx=False))
    yb_ = gy + grid.height()
    add(Land(gx, yb_ + 250, 230, -F.lost, t_360 - 0.02, fmt=same(F.LOST_S), rgb=ACCENT, align="left", spin_from=t_f0 + 0.3))
    add(Txt("BUYING POWER GONE", gx + 5, yb_ + 350, 84, t_360 + 0.2, rgb=ACCENT, align="left", track=0.07))
    x370 = gx + 830
    add(Txt(F.NOT_370, x370, yb_ + 250, 190, t_not - 0.05, rgb=MUTE, align="left", track=0.02))
    add(Txt("RATE − INFLATION", x370 + 5, yb_ + 350, 84, t_not + 0.1, rgb=MUTE, align="left", track=0.07))
    w370 = tw(F.NOT_370, 190, 0.02)
    add(Strike(x370 - 30, yb_ + 110, x370 + w370 + 30, yb_ + 270, t_370 + 0.05, dur=0.3, width=22, rgb=ACCENT))
    add(LitTxt("PRICES", gx, yb_ + 560, 110, t_f0, t_374 - 0.05, rgb=MUTE, dim_rgb=DIM2, align="left", track=0.07))
    add(Land(gx + tw("PRICES ", 110, 0.07) + 20, yb_ + 560, 150, (F.r - 1) * 100, t_374 - 0.02, fmt=same(F.R_PLUS), align="left",
             spin_from=t_f0 + 0.3))
    vx, vy = ctx.along(5, 5)
    add(Arrow((fx + 1560, fy + 300), (fx + 1560 + vx * 1700, fy + 300 + vy * 1700), t_40 - 0.1, dur=0.5, width=20, head=85,
              rgb=ACCENT, sfx=True))
    frame(L(90) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.18, light=(fx - 900, fy - 200), radius=2600)
    frame(t_form + 0.2, fx + 15, fy + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.2, light=(fx - 900, fy - 250), radius=2200)
    frame(t_div + 0.3, fx + 20, fy + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(fx - 1000, fy - 150), radius=2100)
    frame(t_rate + 0.3, fx + 25, fy + 5, SW, SH, zoom=Z * 1.026, rot=-0.04, strength=0.2, light=(fx - 1000, fy + 250), radius=2200)
    frame(t_lost + 0.3, fx + 30, fy + 10, SW, SH, zoom=Z * 1.032, rot=-0.08, strength=0.2, light=(gx + 800, fy - 150), radius=2300)
    frame(t_370 + 0.3, fx + 35, fy + 10, SW, SH, zoom=Z * 1.038, rot=-0.12, strength=0.2, light=(gx + 700, yb_ + 250), radius=2300)
    frame(t_dv + 0.3, fx + 30, fy + 10, SW, SH, zoom=Z * 1.036, rot=-0.1, strength=0.2, light=(fx - 900, fy + 500), radius=2500)
    frame(E(94) - 0.15, fx + 20 + vx * 60, fy + 5 + vy * 60, SW, SH, zoom=Z * 1.032, rot=0.0, strength=0.2,
          light=(fx + 200, fy + 300), radius=2900)
