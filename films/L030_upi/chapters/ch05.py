"""Chapter 5  V · WHO PAYS FOR FREE  (lines 68-82: the cost, the incentive, the bill paid off, wallets, the fee plan and
its status, what stays free).  Row 5 (y = 10,800), travelled LEFT -> RIGHT: positions 5A..5F at x = 0, 5,400 ... 27,000.
ONE LAMP = ₹100 CRORE throughout (5A, 5B, 5C share it). The fee is paid by the shop, never the customer; no verdict on
it. The fee's status is shown ONLY by the STATUS plate built from F.FEE_STATUS_S (screen only).

Positions (ctx.st(5, k), k = 0..5 in visiting order):
    A k=0  lines 68-70  THE BILL: three designation strips SERVERS · FRAUD CHECKS · BANK SUPPORT light on their words;
                        ten LAMP TRAYS of 20 (ONE LAMP = ₹100 CRORE) light tray by tray on "twenty thousand" and
                        ₹20,000 CRORE / A YEAR lands (INDUSTRY ESTIMATE, CITED BY NPCI lit on "Industry"); ≈ ₹55 CRORE A
                        DAY on "fifty-five"
    B k=1  lines 71-73  THE GOVERNMENT'S INCENTIVE on the same scale: three lamp columns (4 wide), ₹1,389 / ₹2,210 /
                        ₹3,631 (crore, FY 2021-22 .. 2023-24, REPORTED) light in turn on "payouts" .. "doubled", ×2.6 on
                        "doubled"; THE 2024-25 SCHEME: ten lamps (ONE LAMP = 10% OF THE SCHEME), 8 + 1 ivory and 1 green,
                        and three strips 80% · PAID IN ANY CASE / 10% · IF TECHNICAL DECLINES < 0.75% / 10% · IF UPTIME
                        > 99.5% (ringed on "tenth", lit on "ninety-nine")
    C k=2  lines 74-75  THE BILL, PAID OFF: 1C's tag and plate return and the plate fills in: ₹20,000 CRORE A YEAR; the ten
                        trays (lit ivory: the cost); on "budget" the top tray turns green and ₹2,000 CRORE lands on "two
                        thousand" (FOR 2026-27 · UNION BUDGET); 1/10 · ONE TRAY IN TEN on "tenth"; a bracket over the
                        other nine on "rest": THE OTHER 180 LAMPS: BANKS · PAYMENT COMPANIES on "banks"
    D k=3  lines 76-77  WALLETS: CUSTOMER -> WALLET (PPI) -> SHOP, a payment travelling on "wallet"; on the wallet-to-shop
                        link UP TO 1.1% (ABOVE ₹2,000) lands on "one point one", SINCE 1 APR 2023; CUSTOMER ₹0 with a tick
                        on "customer" ("NO CHARGE" TO CUSTOMERS, the circular's words as reported)
    E k=4  lines 78-80  THE FEE PLAN: a typed designation card (RECREATION) THE PLAN ANNOUNCED 15 SEP 2026, its rows typing
                        on as they are spoken: THE SHOP PAYS, NOT THE CUSTOMER ("paid"), 0.4% ABOVE ₹2,000 ("point four"),
                        CAP ₹300 ("three"), SMALL SHOPS: EXEMPT ("small"); EXAMPLE ₹5,000 -> ₹20 (F.mdr); ANNOUNCED · 15
                        SEP 2026 / DEFERRED · 13 OCT 2026 (on "October"); on "hold" the STATUS plate (F.FEE_STATUS_S, its
                        AS OF date included) drops in under glass
    F k=5  lines 81-82  A 10 x 10 square, 95 lamps green on "ninety-five": OVER 95% OF PAYMENTS TO SHOPS ARE ₹2,000 OR LESS
                        (the five above it ringed on "never": THE PLAN'S SCOPE); TO PAY ₹0 on "free", TO RUN ₹20,000 CRORE
                        A YEAR on "bill"; the strip VI · THE CRACKS beside a faulty, flickering lamp on "only"; the green
                        arrow out RIGHT on "crack"
Every number comes from ctx.F (facts.py, stage-3 block). Facts land with ctx.Land / Plate(pre=) / Strip(pre=) on their
word (no roll); lamp sweeps are pictures of the unit. Nothing is added after E(82) + 0.4; scene.py adds the turn (U5, J6).
"""
import kit
from kit import Txt

from items import (CHROME, GHOST, INK, IVORY, LAMP, LAMP_DEEP, MUTE, PRINT, Arrow, Check, Flicker, Jack, LampField,
                   LampTray, LitPath, LitTxt, Loop, Ping, PlanCard, Plate, Rule, StatusPlate, Strip)
import items as I

CASH = (214, 206, 186)                 # neutral ivory lamps (money that is a cost, not a payment)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note = ctx.add, ctx.frame, ctx.head, ctx.note

    def Land(*a, **k):
        return add(ctx.Land(*a, **k))

    def LandT(text, x, y, size, t, t_lay, **k):
        """a label that carries a figure: '?' for its digits until its word, then the text at once (no roll)"""
        return Land(x, y, size, 0.0, t, fmt=(lambda v, s_=text: s_), spin_from=t_lay, **k)
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    def tag(text, x, y, t, size=86):
        """a green tag (TOP-LEFT at x, y), dark type"""
        tg = kit.Tag(text, 0, 0, size, t, rgb=LAMP, text_rgb=PRINT)
        tg.x = x + tg.width(res) / 2
        tg.y = y
        return add(tg)

    tray_p, tray_r = 70.0, 23.0

    def trays(x0, y0, pitch_y, t_in, lit_fn, rgb2=None, t2=None):
        out = []
        for i in range(F.N_TRAYS):
            out.append(add(LampTray(x0, y0 + i * pitch_y, F.TRAY, tray_p, t_in, lit=(lambda t, i=i: lit_fn(t, i)), r=tray_r,
                                    rgb=CASH, rgb2=(rgb2 if i == 0 else None), t2=(t2 if i == 0 else None))))
        return out

    # ================================================================ A  the running cost: lines 68-70
    ax, ay = ctx.st(5, 0)
    t_lay = L(68) - 0.6
    t_srv, t_fraud, t_bank = W(68, "servers"), W(68, "fraud"), W(68, "bank")
    t_ind, t_20k, t_year = W(69, "Industry"), W(69, "twenty"), W(69, "year")
    t_55 = W(70, "fifty-five")
    head("THE BILL  ·  WHAT RUNNING UPI COSTS", ax - 1730, ay - 650, t_lay, size=100, align="left")
    add(Txt(F.UNIT_RS, ax + 1730, ay - 650, 92, t_lay, rgb=LAMP, align="right", track=0.05))
    for k, (s_, t_) in enumerate((("SERVERS", t_srv), ("FRAUD CHECKS", t_fraud), ("BANK SUPPORT", t_bank))):
        add(Strip(ax - 1730, ay - 440 + k * 220, 1500, 180, t_lay, t_, s_, size=110))
    Land(ax - 1730, ay + 370, 200, F.COST_LAMPS, t_20k - 0.05, fmt=lambda v: F.COST_S, align="left", rgb=LAMP,
         spin_from=t_lay)
    add(LitTxt("A YEAR", ax - 1730 + tw(F.COST_S, 200, 0.04) + 50, ay + 370, 110, t_lay, t_year, align="left", track=0.05))
    add(LitTxt(F.COST_EST, ax - 1730, ay + 475, 96, t_lay, t_ind, align="left", track=0.05))
    Land(ax - 1730, ay + 630, 130, 55, t_55 - 0.05, fmt=lambda v: F.COST_DAY_S, align="left", spin_from=t_lay)
    note(F.SRC_MDR + "  ·  Q10", ax - 1730, ay + 730, t_lay, align="left")
    tx0, ty0, tpy = ax + 250, ay - 500, 106.0
    t_sw = t_20k - 0.1
    trays(tx0, ty0, tpy, t_lay, lambda t, i: F.TRAY * kit.clamp((t - t_sw - 0.11 * i) / 0.22))
    note(F.TRAY_NOTE, tx0 - 50, ty0 + (F.N_TRAYS - 1) * tpy + 140, t_lay, align="left")
    frame(L(68) + 0.45, ax, ay, zoom=Z, strength=0.3, light=(ax - 1000, ay - 200))
    frame(t_bank + 0.3, ax + 4, ay + 2, zoom=Z * 1.01, rot=-0.03, strength=0.28, light=(ax - 1000, ay - 150))
    frame(t_20k + 0.4, ax + 7, ay + 3, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(ax + 900, ay))
    frame(t_55 + 0.2, ax + 10, ay + 4, zoom=Z * 1.021, rot=0.03, strength=0.28, light=(ax - 900, ay + 450))
    frame(E(70) - 0.15, ax + 13, ay + 5, zoom=Z * 1.025, rot=0.05, strength=0.28, light=(ax - 600, ay + 400))

    # ================================================================ B  the incentive: lines 71-73
    bx, by = ctx.st(5, 1)
    t_lay = L(71) - 0.6
    t_inc = W(71, "incentive")
    t_pay, t_more, t_dbl = W(72, "payouts"), W(72, "more"), W(72, "doubled")
    t_scheme, t_tenth, t_up, t_99 = W(73, "scheme"), W(73, "tenth"), W(73, "uptime"), W(73, "ninety-nine")
    head("THE GOVERNMENT'S INCENTIVE", bx - 1730, by - 650, t_lay, size=100, align="left")
    add(Txt(F.UNIT_RS_SAME, bx + 1730, by - 650, 92, t_lay, rgb=LAMP, align="right", track=0.05))
    add(LitTxt(F.PAID_HEAD, bx - 1730, by - 545, 92, t_lay, t_inc, align="left", track=0.05))
    cp = 56.0
    colx = [bx - 1620, bx - 1060, bx - 500]
    base_ = by + 250
    t_cols = [t_pay - 0.05, t_more + 0.05, t_dbl - 0.05]
    for k in range(3):
        n = F.PAID_LAMPS[k]
        add(LampField(colx[k], base_ - 9 * cp, 4, 10, cp, t_lay, r=19, order="up", rgb=LAMP,
                      lit=(lambda t, n=n, tk=t_cols[k]: n * kit.clamp((t - tk) / 0.3) if t > tk else 0.0)))
        rows = -(-n // 4)
        xc = colx[k] + 1.5 * cp
        Land(xc, base_ - (rows - 1) * cp - 95, 130, n, t_cols[k], fmt=(lambda v, s=F.PAID_NUM_S[k]: s), spin_from=t_lay)
        add(LitTxt("FY " + F.PAID_YEARS[k], xc, base_ + 150, 92, t_lay, t_cols[k], track=0.05))
    Land(colx[1] + 1.5 * cp, by - 345, 160, 2.6, t_dbl, fmt=lambda v: F.PAID_MULT_S, rgb=LAMP)
    note(F.PAID_NOTE + "  ·  " + F.REPORTED, bx - 1730, by + 500, t_lay, align="left")
    note(F.SRC_PAID, bx - 1730, by + 590, t_lay, align="left")
    # right: the 2024-25 scheme's split (one lamp = 10% of it)
    rx = bx + 260
    add(LitTxt(F.SPLIT_YEAR, rx, by - 545, 104, t_lay, t_scheme, align="left", track=0.05))
    lp = 140.0
    n8, n1a, n1b = F.SPLIT_LAMPS
    add(LampField(rx + 60, by - 380, n8, 1, lp, t_lay, r=44, rgb=CASH, lit=lambda t: n8 if t >= t_scheme else 0.0))
    add(LampField(rx + 60 + n8 * lp, by - 380, n1a, 1, lp, t_lay, r=44, rgb=CASH, lit=lambda t: n1a if t >= t_scheme else 0.0))
    add(LampField(rx + 60 + (n8 + n1a) * lp, by - 380, n1b, 1, lp, t_lay, r=44, rgb=LAMP,
                  lit=lambda t: n1b if t >= t_up else 0.0))
    note("ONE LAMP = 10% OF THE SCHEME", rx, by - 245, t_lay, align="left")
    sy_ = [by - 90, by + 90, by + 270]
    add(Strip(rx, sy_[0], 1470, 150, t_lay, t_scheme + 0.1, F.SPLIT_S[0], size=92))
    add(Strip(rx, sy_[1], 1470, 150, t_lay, t_scheme + 0.2, F.SPLIT_S[1], size=92))
    add(Strip(rx, sy_[2], 1470, 150, t_lay, t_99 - 0.05, F.SPLIT_S[2], size=92, pre=F.SPLIT_S[2].replace("99.5%", "?")))
    add(Loop(rx - 30, sy_[2] - 100, rx + 1470 + 30, sy_[2] + 100, t_tenth, radii=(26,) * 4, width=10, dur=0.4))
    note(F.SRC_PIB25, rx, by + 470, t_lay, align="left")
    frame(L(71) + 0.45, bx, by, zoom=Z, strength=0.3, light=(bx - 1000, by - 100))
    frame(t_dbl + 0.3, bx + 4, by + 2, zoom=Z * 1.01, rot=-0.03, strength=0.28, light=(bx - 900, by - 50))
    frame(t_scheme + 0.3, bx + 7, by + 3, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(bx + 900, by - 200))
    frame(t_99 + 0.2, bx + 10, by + 4, zoom=Z * 1.021, rot=0.03, strength=0.28, light=(bx + 900, by + 250))
    frame(E(73) - 0.15, bx + 13, by + 5, zoom=Z * 1.025, rot=0.05, strength=0.28, light=(bx + 900, by + 200))

    # ================================================================ C  the bill, paid off: lines 74-75
    cx, cy = ctx.st(5, 2)
    t_lay = L(74) - 0.6
    t_flip = L(74) + 0.75
    t_budget, t_2k, t_tenth2 = W(74, "budget"), W(74, "two"), W(74, "tenth")
    t_rest, t_banks = W(75, "rest"), W(75, "banks")
    tag(F.BILL_TEASE, cx - 1730, cy - 745, t_lay, size=90)
    pl = add(Plate(cx - 1730 + 640, cy - 480, 1280, 210, t_lay, t_flip, F.BILL_PLATE, size=150, align="center",
                   pre="₹ ?  CRORE A YEAR"))
    pl.sfx = True
    add(Ping(cx - 1090, cy - 480, t_flip + 0.03, r=300))
    note(F.COST_EST, cx - 1730, cy - 315, t_lay, align="left")
    cx0, cy0, cpy = cx - 1660, cy - 215, 102.0
    trays(cx0, cy0, cpy, t_lay, lambda t, i: F.TRAY, rgb2=LAMP, t2=t_budget)
    xr_ = cx0 + (F.TRAY - 1) * tray_p + 110
    add(Arrow((xr_, cy0), (xr_ + 150, cy0), t_2k - 0.1, dur=0.3, width=12, head=46, rgb=LAMP))
    Land(xr_ + 200, cy0 + 70, 190, F.SUPPORT_LAMPS, t_2k - 0.05, fmt=lambda v: F.SUPPORT_S, align="left", rgb=LAMP,
         spin_from=t_lay)
    add(LitTxt(F.SUPPORT_SUB, xr_ + 200, cy0 + 175, 96, t_lay, t_budget, align="left", track=0.05))
    add(Txt(F.TENTH_S, xr_ + 200, cy0 + 420, 200, t_tenth2 - 0.05, rgb=INK, align="left", track=0.03))
    add(LitTxt("ONE TRAY IN TEN", xr_ + 200 + tw(F.TENTH_S, 200, 0.03) + 60, cy0 + 400, 110, t_tenth2, t_tenth2,
               align="left", track=0.05))
    yb0, yb1 = cy0 + cpy - 40, cy0 + (F.N_TRAYS - 1) * cpy + 40
    add(Rule((xr_ - 30, yb0), (xr_ - 30, yb1), t_rest, dur=0.4, width=12, rgb=INK))
    for yy in (yb0, yb1):
        add(Rule((xr_ - 30, yy), (xr_ - 80, yy), t_rest + 0.3, dur=0.15, width=12, rgb=INK))
    LandT(F.REST_S, xr_ + 200, cy0 + 600, 104, t_rest, t_lay, align="left")
    add(LitTxt(F.WHO_REST_S, xr_ + 200, cy0 + 730, 130, t_lay, t_banks, align="left", track=0.05))
    note(F.SRC_BUD, xr_ + 200, cy0 + 830, t_lay, align="left")
    note(F.SRC_PCI_REST.replace("WHO CARRIES THE REST: ", "THE REST: "), xr_ + 200, cy0 + 915, t_lay, align="left")
    frame(L(74) + 0.45, cx, cy, zoom=Z, strength=0.3, light=(cx - 1100, cy - 450))
    frame(t_budget + 0.2, cx + 4, cy + 2, zoom=Z * 1.01, rot=-0.03, strength=0.28, light=(cx - 900, cy - 200))
    frame(t_tenth2 + 0.2, cx + 7, cy + 3, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(cx + 300, cy))
    frame(t_banks + 0.2, cx + 10, cy + 4, zoom=Z * 1.021, rot=0.03, strength=0.28, light=(cx + 300, cy + 400))
    frame(E(75) - 0.15, cx + 13, cy + 5, zoom=Z * 1.025, rot=0.05, strength=0.28, light=(cx, cy + 300))

    # ================================================================ D  wallets: lines 76-77
    dx, dy = ctx.st(5, 3)
    t_lay = L(76) - 0.6
    t_charge, t_11, t_wal, t_above = W(76, "charge"), W(76, "one point"), W(76, "wallet"), W(76, "above")
    t_cust, t_doesnt = W(77, "customer"), W(77, "pay")
    add(LitTxt(F.PPI_HEAD, dx - 1730, dy - 650, 100, t_lay, t_charge, dim_rgb=MUTE, align="left", track=0.07))
    yd = dy - 330
    cxn, wxn, sxn = dx - 1450, dx - 250, dx + 1050
    add(Jack(cxn, yd, 50, t_lay, lit_t=t_wal))
    add(Txt("CUSTOMER", cxn, yd + 170, 104, t_lay, rgb=INK, track=0.05))
    add(Plate(wxn, yd, 760, 200, t_lay, t_wal, "WALLET (PPI)", size=120, align="center"))
    add(Jack(sxn, yd, 50, t_lay, lit_t=t_wal + 0.6))
    add(Txt("SHOP", sxn, yd + 170, 104, t_lay, rgb=INK, track=0.05))
    add(LitPath([(cxn + 80, yd), (wxn - 400, yd)], t_wal, dur=0.3, width=12))
    add(LitPath([(wxn + 400, yd), (sxn - 80, yd)], t_wal + 0.3, dur=0.3, width=12))
    mx = (wxn + 380 + sxn - 80) / 2
    add(Plate(mx, yd - 210, 760, 160, t_lay, t_charge, "INTERCHANGE", size=110, style="green", align="center"))
    add(Rule((mx, yd - 130), (mx, yd - 14), t_charge, dur=0.2, width=8, rgb=LAMP))
    LandT(F.PPI_LINK_S, mx, yd + 120, 96, t_above, t_lay)
    note("A GENERIC WALLET · NO APP NAMED", wxn, yd + 190, t_lay)
    # bottom left: the charge; bottom right: the customer
    Land(dx - 1730, dy + 250, 220, 1.1, t_11 - 0.05, fmt=lambda v: F.PPI_LINE, align="left", rgb=LAMP, spin_from=t_lay)
    add(LitTxt("THE MOST IT CAN BE", dx - 1730 + tw(F.PPI_LINE, 220, 0.04) + 130, dy + 250, 100, t_lay, t_11, align="left", track=0.05))
    LandT(F.PPI_ABOVE_S, dx - 1730, dy + 370, 96, t_above, t_lay, align="left")
    add(LitTxt(F.PPI_SINCE + "  ·  AN INTERCHANGE FEE", dx - 1730, dy + 470, 96, t_lay, t_above + 0.2, align="left",
               track=0.05))
    note(F.SRC_PPI, dx - 1730, dy + 570, t_lay, align="left")
    rx2 = dx + 650
    add(LitTxt("CUSTOMER", rx2, dy + 200, 120, t_lay, t_cust, align="left", track=0.05))
    add(LitTxt(F.FREE_S, rx2, dy + 460, 260, t_lay, t_doesnt, rgb=LAMP, align="left", track=0.02))
    add(Check(rx2 + tw(F.FREE_S, 260, 0.02) + 160, dy + 370, 180, t_doesnt + 0.05))
    note(F.NO_CHARGE_S.split(" · ")[0], rx2, dy + 570, t_lay, align="left")
    frame(L(76) + 0.45, dx, dy, zoom=Z, strength=0.3, light=(dx - 300, dy - 330))
    frame(t_11 + 0.3, dx + 4, dy + 2, zoom=Z * 1.01, rot=-0.03, strength=0.28, light=(dx + 300, dy - 350))
    frame(t_wal + 0.4, dx + 7, dy + 3, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(dx - 900, dy + 300))
    frame(t_cust + 0.15, dx + 10, dy + 4, zoom=Z * 1.021, rot=0.03, strength=0.28, light=(rx2 + 400, dy + 350))
    frame(E(77) - 0.15, dx + 13, dy + 5, zoom=Z * 1.025, rot=0.05, strength=0.28, light=(rx2 + 400, dy + 350))

    # ================================================================ E  the fee plan and its status: lines 78-80
    ex, ey = ctx.st(5, 4)
    t_lay = L(78) - 0.6
    t_ann, t_paid = W(78, "announced"), W(78, "paid")
    t_04, t_above2, t_300, t_small = W(79, "point four"), W(79, "above"), W(79, "three"), W(79, "small")
    t_oct, t_hold = W(80, "October"), W(80, "hold")
    head("THE FEE PLAN  ·  " + F.SRC_MDR, ex - 1730, ey - 650, t_lay, size=100, align="left")
    r0, r1, r2, r3 = F.PLAN_CARD_ROWS
    add(PlanCard(ex - 720, ey + 20, 1940, 1120, t_lay, F.PLAN_HEAD, [(r0, t_paid, 86), (r1, t_04 - 0.05, 130, True),
                                                                      (r2, t_300 - 0.05, 130), (r3, t_small, 130)],
                 corner="", footer=F.RECREATION + " · A SUMMARY OF THE PLAN"))
    note(F.SMALL_NOTE, ex - 1690, ey + 700, t_lay, align="left")
    rx3 = ex + 430
    add(LitTxt("EXAMPLE  ·  UNDER THE PLAN", rx3, ey - 520, 96, t_lay, t_above2, dim_rgb=MUTE, align="left", track=0.06))
    Land(rx3, ey - 360, 160, F.EX_AMT, t_above2 + 0.25, fmt=lambda v: F.EX_S, align="left", spin_from=t_lay)
    xa_ = rx3 + tw(F.EX_S, 160, 0.04) + 50
    add(Arrow((xa_, ey - 410), (xa_ + 200, ey - 410), t_above2 + 0.35, dur=0.3, width=12, head=46, rgb=LAMP))
    Land(xa_ + 260, ey - 360, 160, F.EX_FEE, t_above2 + 0.5, fmt=lambda v: F.EX_FEE_S, align="left", rgb=LAMP,
         spin_from=t_lay)
    LandT(F.EX_NOTE, rx3, ey - 260, 92, t_above2 + 0.5, t_lay, align="left")
    add(Plate(rx3 + 640, ey - 100, 1280, 120, t_lay, t_ann, F.ANNOUNCED_S, size=92, align="center"))
    add(Plate(rx3 + 640, ey + 50, 1280, 120, t_lay, t_oct, F.DEFERRED_S, size=92, align="center", pre="DEFERRED  ·  ?"))
    add(StatusPlate(rx3 + 640, ey + 390, 1240, 300, t_hold, F.FEE_STATUS_LINES, size=150, size2=90))
    frame(L(78) + 0.45, ex, ey, zoom=Z, strength=0.3, light=(ex - 700, ey - 300))
    frame(t_paid + 0.2, ex + 4, ey + 2, zoom=Z * 1.008, rot=-0.03, strength=0.28, light=(ex - 700, ey - 250))
    frame(t_04 + 0.3, ex + 7, ey + 3, zoom=Z * 1.013, rot=-0.01, strength=0.28, light=(ex - 500, ey - 50))
    frame(t_small + 0.3, ex + 9, ey + 3, zoom=Z * 1.017, rot=0.01, strength=0.28, light=(ex - 500, ey + 250))
    frame(t_oct + 0.2, ex + 11, ey + 4, zoom=Z * 1.021, rot=0.03, strength=0.28, light=(ex + 1000, ey + 50))
    frame(E(80) - 0.15, ex + 13, ey + 5, zoom=Z * 1.025, rot=0.05, strength=0.3, light=(ex + 1050, ey + 350))

    # ================================================================ F  what stays free; the next crack: lines 81-82
    fx, fy = ctx.st(5, 5)
    t_lay = L(81) - 0.6
    t_95, t_never = W(81, "ninety-five"), W(81, "never")
    t_free, t_bill, t_money, t_only, t_crack = W(82, "free"), W(82, "bill"), W(82, "money"), W(82, "only"), W(82, "crack")
    head("SHOP PAYMENTS BY SIZE", fx - 1730, fy - 650, t_lay, size=100, align="left")
    sq = 88.0
    sx0, sy0 = fx - 1690, fy - 500
    add(LampField(sx0, sy0, 10, 10, sq, t_lay, r=30, order="up",
                  lit=lambda t: F.UPTO2000_LAMPS * kit.clamp((t - t_95 + 0.1) / 0.6) if t > t_95 - 0.1 else 0.0))
    add(Loop(sx0 + 5 * sq - 52, sy0 - 52, sx0 + 9 * sq + 52, sy0 + 52, t_never, radii=(30,) * 4, width=10, dur=0.4,
             rgb=INK))
    tx_ = sx0 + 9 * sq + 150
    add(LitTxt(F.SCOPE_S, tx_, sy0 + 30, 92, t_lay, t_never, align="left", track=0.05))
    Land(tx_, fy - 120, 240, F.UPTO2000_LAMPS, t_95 - 0.05, fmt=lambda v: F.UPTO2000_S, align="left", rgb=LAMP,
         spin_from=t_lay)
    add(LitTxt(F.UPTO_LINE1, tx_, fy, 104, t_lay, t_95, align="left", track=0.05))
    LandT(F.UPTO_LINE2, tx_, fy + 105, 104, W(81, "two"), t_lay, align="left")
    note("ONE LAMP = 1% OF PAYMENTS TO SHOPS, BY COUNT", fx - 1730, sy0 + 9 * sq + 150, t_lay, align="left")
    note(F.SRC_MDR + "  ·  Q2", fx - 1730, sy0 + 9 * sq + 240, t_lay, align="left")
    # right: free to pay, a bill to run
    rx4 = fx + 700
    add(Txt("TO PAY", rx4, fy - 470, 104, t_lay, rgb=INK, align="left", track=0.05))
    add(LitTxt(F.FREE_S, rx4 + tw("TO PAY", 104, 0.05) + 60, fy - 470, 200, t_lay, t_free, rgb=LAMP, align="left",
               track=0.02))
    add(Txt("TO RUN", rx4, fy - 250, 104, t_lay, rgb=INK, align="left", track=0.05))
    add(LitTxt(F.COST_S, rx4 + tw("TO RUN", 104, 0.05) + 60, fy - 250, 130, t_lay, t_bill, align="left", track=0.03))
    add(LitTxt("A YEAR · " + F.COST_EST.split(",")[0], rx4, fy - 150, 86, t_lay, t_bill, dim_rgb=MUTE, rgb=MUTE,
               align="left", track=0.06))
    # the next crack: a faulty lamp beside chapter VI's strip
    add(Flicker(fx + 420, fy + 470, 46, t_lay))
    add(Strip(fx + 520, fy + 470, 1210, 180, t_lay, t_only - 0.1, "VI  ·  THE CRACKS", size=110, lamp=False))
    add(Arrow((fx + 1430, fy + 770), (fx + 1860, fy + 770), t_crack, dur=0.35, width=16, head=60, rgb=LAMP))
    frame(L(81) + 0.45, fx, fy, zoom=Z, strength=0.3, light=(fx - 1200, fy - 100))
    frame(t_95 + 0.3, fx + 4, fy + 2, zoom=Z * 1.01, rot=-0.03, strength=0.28, light=(fx - 800, fy - 150))
    frame(t_free + 0.1, fx + 8, fy + 3, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(fx + 1200, fy - 350))
    frame(t_money + 0.1, fx + 11, fy + 4, zoom=Z * 1.021, rot=0.03, strength=0.3, light=(fx + 1000, fy + 300))
    frame(E(82) - 0.15, fx + 14, fy + 5, zoom=Z * 1.025, rot=0.05, strength=0.32, light=(fx + 1100, fy + 450))
