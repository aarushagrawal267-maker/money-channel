"""Chapter 3  III · THE NETWORK'S SLICE  (lines 38-50).  Column 3 (x = 10,400), travelled DOWN: stations 3A..3F at y = 0,
2700 ... 13,500 (A at the top, row 0; the moves run downward; the arrow out points down to U3).

Stations (ctx.st(3, k), k = 0..5 in visiting order):
    A k=0  lines 38-39  THE HUB: a big NETWORK chip with traces fanning out on all four sides (laid out in copper); it
                        lights on "network", every trace turns blue and beads stream in and out from "every tap" (gold
                        beads out to the right, the money); VISA lights on the chip on "Visa"; right: $15.3T lands on
                        "fifteen" (NOMINAL PAYMENTS VOLUME, FISCAL 2026 · YEAR TO SEPT 30, 2026; Visa's 10-K)
    B k=1  lines 40-42  REVENUE AND ITS SLICE: left: $45.9B on "forty-five" and 45.9 pads fill gold (the unit, 20 a row);
                        right: one $100 bar with a LOUPE on its end: the lens shows the bar's last cents, the 0.3 % share
                        lights blue and ≈ 30¢ lands on "thirty" (PER $100 PAID on "hundred", = $45.9B ÷ $15.3T); the slice
                        pings on "tiny slice"; a light sweeps the whole bar on "giant flow"
    C k=2  lines 43-45  PROFIT: the same 45.9 pads (callback), 23.5 of them light blue on "twenty-three" and $23.5B lands
                        (OF $45.9B REVENUE); right: PROFIT PER $1 OF REVENUE as two $1 bars on one scale: VISA 51¢ (blue
                        share) on "fifty-one", COSTCO 3¢ (P06) on "three"; each with its arithmetic
    D k=3  lines 46-48  POPULATED VS EMPTY: NETWORK | YOUR BANK with a silkscreen divider; under the network two IC
                        footprints with NO PART FITTED (NO LOANS on "lend", NO CREDIT LOSSES on "loses", the frames lit blue);
                        under your bank the same two footprints get parts dropped in: LOANS on "risk" (TAKES THE RISK),
                        REWARDS on "funds" (gold beads run into it; FUNDS THE REWARDS on "rewards"); note: Visa's 10-K "NOT A
                        FINANCIAL INSTITUTION"
    E k=4  lines 49     MONEY THAT WENT ELSEWHERE: Visa's revenue before incentives, $64.2B as 64.2 gold pads (20 a row);
                        on "eighteen" the last 18.3 go HOLLOW and $18.3B lands; CLIENT INCENTIVES on "incentives"; gold beads
                        run from the hollow pads to a CLIENTS chip (BANKS, PARTNERS) lit on "banks"; on "win" $45.9B KEPT ·
                        NET REVENUE lights (callback); the revenue lines in a note
    F k=5  line 50      THE HANDOFF: the NETWORK chip with ≈ 30¢ PER $100 (lit on "cents", the $100 bar's end ringed); a
                        blue signal runs to a big YOUR BANK chip (lit on "bank"); a big blue ? on "real"; the arrow out
                        DOWN on "money"
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Nothing here may be added after
E(50) + 0.4; scene.py adds the turn (U3, J4).
"""
import kit
from kit import Txt
from engine import Print

from items import (ACCENT, GHOST, INK, MUTE, Arrow, Footprint, LitTxt, Loupe, MoneyBar, PadGrid, PartChip, Ping, Ring,
                   Rule, ShareBar, Shine, Wire)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    PAD, GAP, COLS = 66, 18, 20                                # the unit's grid look (as 1A)

    # ================================================================ A  the network in the middle of every tap: lines 38-39
    ax, ay = ctx.st(3, 0)
    t_lay = L(38) - 0.1                  # the J3 hold sees the top of 3A: nothing may be on it before L(38) - 0.1
    t_net, t_tap, t_visa = W(38, "network"), W(38, "every"), W(38, "Visa")
    t_fisc, t_15, t_paid = W(39, "fiscal"), W(39, "fifteen"), W(39, "paid")
    hx, hy, hw, hh = ax - 930, ay - 130, 900, 520
    hub = add(PartChip(hx, hy, hw, hh, t_lay, "NETWORK", lit_t=t_net - 0.02, pins="lrtb", name_size=170, glow=True))
    add(LitTxt("VISA", hx, hy + 165, 120, t_lay, t_visa - 0.05, rgb=ACCENT, track=0.1))
    add(Ping(hx - hw / 2 + 44, hy - hh / 2 + 44, t_visa - 0.02, r=220, rings=1))
    # the fan-out: traces from the pins to the zone's edges, copper until the chip lights, then blue with beads
    t_on = t_net + 0.05
    fan = []
    n_lr, n_tb = max(2, int(hh / 70)), max(2, int(hw / 70))
    for i in (0, 2, 4, 6):                                   # left: to the banks' side (messages coming in)
        py = hy - hh / 2 + (i + 0.5) * hh / n_lr
        s_ = -1 if i < 3 else 1
        k_ = 40 + 50 * abs(i - 3)
        fan.append(([(hx - hw / 2 - 70, py), (hx - hw / 2 - 200, py), (hx - hw / 2 - 200 - k_, py + s_ * k_),
                     (ax - 1880, py + s_ * k_)][::-1], 0, 0))
    for i in (1, 4, 7, 10):                                  # top
        px = hx - hw / 2 + (i + 0.5) * hw / n_tb
        s_ = -1 if i < 6 else 1
        k_ = 60 + 35 * abs(i - 5.5)
        fan.append(([(px, hy - hh / 2 - 70), (px, hy - hh / 2 - 170), (px + s_ * k_, hy - hh / 2 - 170 - k_),
                     (px + s_ * k_, ay - 800)], 1, 0))
    for i in (1, 4, 7, 10):                                  # bottom
        px = hx - hw / 2 + (i + 0.5) * hw / n_tb
        s_ = -1 if i < 6 else 1
        k_ = 60 + 35 * abs(i - 5.5)
        fan.append(([(px, hy + hh / 2 + 70), (px, hy + hh / 2 + 170), (px + s_ * k_, hy + hh / 2 + 170 + k_),
                     (px + s_ * k_, ay + 640)][::-1], 2, 0))
    for i in (1, 3, 5):                                      # right: the money out (gold), toward the year's volume
        py = hy - hh / 2 + (i + 0.5) * hh / n_lr
        fan.append(([(hx + hw / 2 + 70, py), (ax + 60, py)], 3, 3))
    for j, (pts, side, gold) in enumerate(fan):
        ph = (j * 0.37) % 1.0
        pulses = [(t_tap - 0.1 + ph * 0.6 + k * 0.85, 0.6) for k in range(9) if t_tap - 0.1 + ph * 0.6 + k * 0.85 < E(39)]
        if side in (1, 2):                                   # top and bottom: every other trace carries beads OUT
            pts = pts if j % 2 else pts[::-1]
        add(Wire(pts, t_lay, dur=0.01, width=20, lit=t_on + 0.02 * j, pulses=pulses, gold=gold, bead=60 if not gold else 54))
    # right: the year's payments volume
    rx = ax + 150
    add(LitTxt(F.D_VISA, rx, ay - 620, 104, t_lay, t_fisc - 0.05, rgb=INK, dim_rgb=MUTE, align="left", track=0.07))
    add(Land(rx, ay - 40, 400, F.V_PAY_VOL / 1e12, t_15 - 0.02, fmt=lambda v: F.V_VOL_S, rgb=ACCENT, align="left",
             spin_from=t_lay))
    assert rx + tw(F.V_VOL_S, 400, 0.03) < ax + 1780
    add(LitTxt("NOMINAL PAYMENTS VOLUME", rx, ay + 150, 130, t_lay, t_paid - 0.05, align="left", track=0.05))
    add(LitTxt("ALL PAYMENTS MADE WITH VISA CARDS", rx, ay + 265, 90, t_lay, t_paid + 0.1, rgb=MUTE, align="left", track=0.07))
    note(F.SRC_V10K, ax - 1740, ay + 745, t_lay + 0.1, align="left")
    frame(L(38) + 0.45, ax + 10, ay, SW, SH, rot=0.1, strength=0.2, light=(hx, hy), radius=2500)
    frame(t_visa + 0.2, ax + 15, ay + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(hx + 200, hy), radius=2500)
    frame(L(39) + 0.3, ax + 20, ay + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(ax + 700, ay - 200), radius=2500)
    frame(t_15 + 0.3, ax + 25, ay + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(ax + 800, ay - 100), radius=2400)
    frame(E(39) - 0.1, ax + 30, ay + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(ax + 300, ay), radius=2700)

    # ================================================================ B  $45.9B revenue = 30¢ per $100: lines 40-42
    bx, by = ctx.st(3, 1)
    t_lay = L(40) - 0.5
    t_45 = W(40, "forty-five")
    t_30, t_hun = W(41, "thirty"), W(41, "hundred")
    t_slice, t_flow = W(42, "slice"), W(42, "giant")
    head("VISA  ·  NET REVENUE  ·  FISCAL 2026", bx - 1740, by - 620, t_lay + 0.1, align="left")
    add(Land(bx - 1740, by - 200, 300, F.V_REV / 1e9, t_45 - 0.02, fmt=lambda v: F.V_REV_S, rgb=ACCENT, align="left",
             spin_from=t_lay))
    gx, gy = bx - 1760, by - 40
    add(PadGrid(gx, gy, COLS, PAD, t_lay, F.V_REV_PADS, gap=GAP,
                fills=[(t_lay, 0, F.V_REV_PADS, "ghost", 0.0), (t_45 - 0.05, 0, F.V_REV_PADS, "gold", 0.6)]))
    note(F.UNIT, bx - 1740, by + 360, t_lay + 0.1, align="left", size=90)
    # right: one $100 bar and a loupe on its end
    head("ITS SLICE OF EACH $100 PAID", bx + 150, by - 620, t_lay + 0.1, align="left")
    b0, bw_, byy, bh_ = bx + 150, 1590, by - 330, 200
    add(MoneyBar(b0, byy, bw_, bh_, t_lay, label=F.TAP_S, label_size=120))
    add(Shine(b0, byy - bh_ / 2, b0 + bw_, byy + bh_ / 2, t_flow - 0.1, dur=0.9, passes=2))
    lp = add(Loupe(b0 + bw_ - 6, byy, 120, bx + 1180, by + 270, 360, t_lay, F.V_SLICE_FRAC, t_30 - 0.05, span=0.01))
    add(Ping(lp.sliver_x(), by + 270, t_slice - 0.05, r=170, rings=1, sfx=False))
    add(Land(bx + 760, by + 250, 230, F.v_per_100, t_30 - 0.02, fmt=lambda v: F.V_PER100_LBL, rgb=ACCENT, align="right",
             spin_from=t_lay))
    add(LitTxt("PER $100 PAID", bx + 760, by + 390, 110, t_lay, t_hun - 0.05, align="right", track=0.05))
    add(Txt("= " + F.V_REV_S + "  ÷  " + F.V_VOL_S, bx + 760, by + 500, 90, t_lay, rgb=MUTE, align="right", track=0.07))
    note(F.SRC_V10K, bx - 1740, by + 745, t_lay + 0.1, align="left")
    frame(L(40) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.2, light=(bx - 900, by - 150), radius=2500)
    frame(t_45 + 0.3, bx + 15, by + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(bx - 900, by - 50), radius=2400)
    frame(L(41) + 0.3, bx + 20, by + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(bx + 900, by + 150), radius=2400)
    frame(L(42) + 0.2, bx + 25, by + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(bx + 900, by - 100), radius=2600)
    frame(E(42) - 0.1, bx + 30, by + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(bx + 600, by), radius=2800)

    # ================================================================ C  $23.5B profit = 51¢ per $1 (Costco 3¢): lines 43-45
    cx, cy = ctx.st(3, 2)
    t_lay = L(43) - 0.5
    t_np, t_23 = W(43, "profit"), W(43, "twenty-three")
    t_51, t_cost, t_3 = W(44, "fifty-one"), W(45, "Costco"), W(45, "three")
    head("VISA  ·  NET INCOME  ·  FISCAL 2026", cx - 1740, cy - 620, t_lay + 0.1, align="left")
    add(Land(cx - 1740, cy - 200, 300, F.V_NI / 1e9, t_23 - 0.02, fmt=lambda v: F.V_NI_S, rgb=ACCENT, align="left",
             spin_from=t_lay))
    add(LitTxt("OF " + F.V_REV_S + " REVENUE", cx - 1740 + tw(F.V_NI_S, 300, 0.03) + 60, cy - 205, 110, t_lay, t_np,
               align="left", track=0.05))
    add(PadGrid(cx - 1760, cy - 40, COLS, PAD, t_lay, F.V_REV_PADS, gap=GAP,
                fills=[(t_lay, 0, F.V_REV_PADS, "gold", 0.0), (t_23 - 0.05, 0, F.V_NI_PADS, "lit", 0.6)]))
    note(F.UNIT + "  ·  BLUE = PROFIT", cx - 1740, cy + 360, t_lay + 0.1, align="left", size=90)
    # right: profit per $1 of revenue, two $1 bars on one scale
    head("PROFIT PER $1 OF REVENUE", cx + 150, cy - 620, t_lay + 0.1, align="left")
    bx0, bw3, bh3 = cx + 680, 760, 170
    rows = [("VISA", cy - 330, F.V_MARGIN_FRAC, t_51, F.V_MARGIN_S, "FISCAL 2026  ·  " + F.V_NI_S + " ÷ " + F.V_REV_S),
            ("COSTCO", cy + 200, F.COSTCO_FRAC, t_3, F.COSTCO_S, "FY2026  ·  $9.2B ÷ $303.2B")]
    assert "$9.2B" in F.SRC_COSTCO_2 and "$303.2B" in F.SRC_COSTCO_2           # rows[1]'s arithmetic = Costco's FY2026 figures
    for name, y_, frac, t_, val, sub in rows:
        add(ShareBar(bx0, y_, bw3, bh3, t_lay, frac, t_ - 0.25, dur=0.45))
        add(Land(bx0 + bw3 + 60, y_ + 68, 190, frac, t_ - 0.02, fmt=lambda v, s_=val: s_, rgb=ACCENT, align="left",
                 spin_from=t_lay))
        add(Txt("$1", bx0 + bw3, y_ - bh3 / 2 - 30, 84, t_lay, rgb=MUTE, align="right", track=0.06))
        add(Txt(sub, bx0, y_ + bh3 / 2 + 105, 84, t_lay, rgb=MUTE, align="left", track=0.06))
        assert bx0 + bw3 + 60 + tw(val, 190, 0.03) < cx + 1780
    add(LitTxt("VISA", cx + 150, cy - 330 + 55, 160, t_lay, t_51 - 0.6, align="left", track=0.05))
    add(Print("P06", cx + 375, cy + 200, 450, rot=-1.0, t_in=t_lay, border=0.0, pin=False))
    note("PHOTO: A COSTCO SIGN", cx + 150, cy + 470, t_lay + 0.1, align="left")
    add(Ping(cx + 375, cy + 200, t_cost - 0.02, r=200, rings=1, sfx=False))
    note(F.SRC_V10K + "  ·  " + F.SRC_COSTCO_2, cx - 1740, cy + 745, t_lay + 0.1, align="left", max_w=3480)
    frame(L(43) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.2, light=(cx - 900, cy - 150), radius=2500)
    frame(t_23 + 0.3, cx + 15, cy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(cx - 900, cy - 50), radius=2400)
    frame(L(44) + 0.3, cx + 20, cy + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(cx + 900, cy - 300), radius=2400)
    frame(L(45) + 0.3, cx + 25, cy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(cx + 900, cy + 150), radius=2400)
    frame(E(45) - 0.1, cx + 30, cy + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(cx + 500, cy), radius=2800)

    # ================================================================ D  why so much? no loans, no losses: lines 46-48
    dx, dy = ctx.st(3, 3)
    t_lay = L(46) - 0.5
    t_vis, t_lend = W(46, "Visa"), W(46, "lend")
    t_loses, t_cant = W(47, "loses"), W(47, "can't")
    t_yb, t_risk, t_funds, t_rew = W(48, "Your bank"), W(48, "risk"), W(48, "funds"), W(48, "rewards")
    add(Rule((dx, dy - 720), (dx, dy + 600), t_lay, dur=0.01, width=8, rgb=GHOST, dash=(34, 26)))
    kc = dict(name_size=140, glow=True)
    nch = add(PartChip(dx - 930, dy - 430, 1000, 300, t_lay, "NETWORK", lit_t=t_vis - 0.05, **kc))
    bch = add(PartChip(dx + 930, dy - 430, 1000, 300, t_lay, "YOUR BANK", lit_t=t_yb - 0.02, **kc))
    fw, fh, fy_ = 440, 230, dy + 150
    spots = [(dx - 1340, "NO LOANS", t_lend - 0.05, None), (dx - 520, "NO CREDIT LOSSES", t_loses - 0.05, None),
             (dx + 480, "TAKES THE RISK", t_risk - 0.05, ("LOANS", t_risk - 0.15)),
             (dx + 1360, "FUNDS THE REWARDS", t_rew - 0.05, ("REWARDS", t_funds - 0.15))]
    for x_, lab, t_l, part in spots:
        add(Footprint(x_, fy_, fw, fh, t_lay, lit_t=t_l if part is None else None))
        ch_ = nch if x_ < dx else bch
        top = (x_, ch_.y + ch_.h / 2 + 4)
        end = (x_, fy_ - fh / 2 - 52)
        if part is None:                                      # a trace that leads to nothing
            add(Wire([top, end], t_lay, dur=0.01, width=20))
        else:
            gold = 3 if part[0] == "REWARDS" else 0
            add(Wire([top, end], t_lay, dur=0.01, width=20, lit=part[1], pulses=[(part[1] - 0.05, 0.4), (part[1] + 0.45, 0.4)],
                     gold=gold, bead=60))
            add(PartChip(x_, fy_, fw, fh, part[1], part[0], lit_t=part[1] + 0.05, name_size=96, glow=True))
        add(LitTxt(lab, x_, fy_ + 330, 120, t_lay, t_l, rgb=ACCENT, track=0.05))
        assert tw(lab, 120, 0.05) / 2 < 440, lab
    add(Ping(dx - 520, fy_, t_cant - 0.02, r=200, rings=1, sfx=False))
    note('VISA FORM 10-K, FISCAL 2026: "VISA IS NOT A FINANCIAL INSTITUTION"', dx - 1740, dy + 720, t_lay + 0.1, align="left",
         max_w=1650)
    note("YOUR BANK: THE ISSUER, WHICH LENDS", dx + 150, dy + 720, t_lay + 0.1, align="left", max_w=1600)
    frame(L(46) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.2, light=(dx - 900, dy - 150), radius=2400)
    frame(t_lend + 0.2, dx + 15, dy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(dx - 1000, dy + 150), radius=2300)
    frame(L(47) + 0.3, dx + 20, dy + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(dx - 700, dy + 200), radius=2300)
    frame(L(48) + 0.3, dx + 25, dy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(dx + 900, dy), radius=2400)
    frame(E(48) - 0.1, dx + 30, dy + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(dx + 900, dy + 150), radius=2600)

    # ================================================================ E  $18.3B of incentives to banks and partners: line 49
    ex, ey = ctx.st(3, 4)
    t_lay = L(49) - 0.5
    t_18, t_inc, t_bks, t_win = W(49, "eighteen"), W(49, "incentives"), W(49, "banks"), W(49, "win")
    head("VISA  ·  REVENUE BEFORE INCENTIVES  ·  FISCAL 2026", ex - 1740, ey - 620, t_lay + 0.1, align="left")
    add(Txt(F.V_GROSS_S, ex - 1740, ey - 400, 180, t_lay, align="left", track=0.03))
    gx, gy = ex - 1760, ey - 300
    g = add(PadGrid(gx, gy, COLS, PAD, t_lay, F.V_GROSS_PADS, gap=GAP,
                    fills=[(t_lay, 0, F.V_GROSS_PADS, "gold", 0.0), (t_18 - 0.05, F.V_REV_PADS, F.V_GROSS_PADS, "hollow", 0.5)]))
    add(LitTxt(F.V_REV_S + " KEPT  ·  NET REVENUE", ex - 1740, gy + g.height() + 190, 130, t_lay, t_win - 0.05, align="left",
               track=0.05))
    cli = add(PartChip(ex + 1150, ey - 170, 900, 300, t_lay, "CLIENTS", "BANKS, PARTNERS", lit_t=t_bks - 0.02, name_size=140,
                       sub_size=90, sub_gap=70, glow=True))
    sx_, sy_ = gx + g.width() + 20, gy + 2 * (PAD + GAP) + PAD / 2
    add(Wire([(sx_, sy_), (ex + 200, sy_), (ex + 200 + (sy_ - cli.y), cli.y), cli.pin("l")], t_lay, dur=0.01, width=22,
             lit=t_18 + 0.3, pulses=[(t_inc - 0.1, t_bks - t_inc + 0.1), (t_bks + 0.2, 0.6)], gold=3, bead=60))
    add(Land(cli.x, ey + 380, 260, F.V_INCENTIVES / 1e9, t_18 - 0.02, fmt=lambda v: F.V_INC_S, rgb=ACCENT, spin_from=t_lay))
    add(LitTxt("CLIENT INCENTIVES", cli.x, ey + 520, 120, t_lay, t_inc - 0.05, track=0.05))
    add(Ping(cli.x - 450 + 44, cli.y - 150 + 44, t_bks - 0.02, r=200, rings=1))
    lines_ = "  ·  ".join(f"{n_} {v_}" for n_, v_ in F.V_LINES_S)
    note("BEFORE INCENTIVES:  " + lines_, ex - 1740, ey + 640, t_lay + 0.1, align="left", max_w=3480)
    note(F.SRC_V10K + "  ·  HOLLOW PADS = MONEY PAID OUT", ex - 1740, ey + 745, t_lay + 0.1, align="left", max_w=3480)
    frame(L(49) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.2, light=(ex - 800, ey - 150), radius=2600)
    frame(t_18 + 0.3, ex + 15, ey + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(ex - 400, ey - 100), radius=2600)
    frame(t_inc + 0.2, ex + 20, ey + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(ex + 800, ey + 50), radius=2500)
    frame(E(49) - 0.1, ex + 30, ey + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(ex - 300, ey + 100), radius=2800)

    # ================================================================ F  where does your bank make its money? line 50
    fx, fy = ctx.st(3, 5)
    t_lay = L(50) - 0.5
    t_cents, t_where, t_bk, t_real, t_mon = W(50, "cents"), W(50, "where"), W(50, "bank"), W(50, "real"), W(50, "money")
    nt = add(PartChip(fx - 1050, fy - 330, 1000, 300, t_lay, "NETWORK", lit_t=t_lay + 0.3, name_size=140, glow=True))
    add(LitTxt(F.V_PER100_LBL + " PER $100", fx - 1050, fy + 80, 150, t_lay, t_cents - 0.05, rgb=ACCENT, track=0.04))
    mb_x0, mb_w = fx - 1700, 1300
    add(MoneyBar(mb_x0, fy + 330, mb_w, 150, t_lay, label=F.TAP_S, label_size=100))
    add(Ring(mb_x0 + mb_w - 4, fy + 330, 120, t_cents - 0.05, width=14, rgb=ACCENT, dur=0.35))
    yb = add(PartChip(fx + 900, fy - 330, 1100, 380, t_lay, "YOUR BANK", "THE ISSUER", lit_t=t_bk - 0.02, name_size=170,
                      sub_size=90, sub_gap=70, glow=True))
    add(Wire([nt.pin("r"), yb.pin("l")], t_lay, dur=0.01, width=24, lit=t_where, pulses=[(t_where - 0.05, t_bk - t_where + 0.05)],
             bead=80))
    add(Ping(yb.x - 550 + 44, yb.y - 190 + 44, t_bk - 0.02, r=230, rings=1))
    add(Txt("?", yb.x, fy + 560, 520, t_real - 0.05, rgb=ACCENT))
    vx, vy = ctx.along(3, 5)
    add(Arrow((fx, fy + 660), (fx + vx * 400, fy + 660 + vy * 520), t_mon - 0.05, dur=0.45, width=20, head=85, rgb=ACCENT,
              sfx=True))
    frame(L(50) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.2, light=(fx - 900, fy - 100), radius=2500)
    frame(t_where + 0.1, fx + 15, fy + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(fx + 500, fy - 200), radius=2600)
    # last key 0.15 s BEFORE the line ends: the camera follows the arrow out into the turn
    frame(E(50) - 0.15, fx + 20, fy + 40, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, light=(fx + 300, fy + 300), radius=2800)
