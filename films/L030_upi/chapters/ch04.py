"""Chapter 4  IV · THE CURVE  (lines 49-67: how fast a free thing grew; smaller payments; abroad; the bill again).
Row 4 (y = 8,100), travelled RIGHT -> LEFT: positions 4A..4F at x = 27,000, 21,600 ... 0 (4A sits 5,400 px left of J4).

Positions (ctx.st(4, k), k = 0..5 in visiting order):
    A k=0  lines 49-54  THE CURVE: one lamp column for every month that has a figure in the research (F.MONTHLY: 37
                        months, Aug 2016 -> Nov 2026), x by DATE, 2 lamps wide, ONE LAMP = 10 CRORE PAYMENTS IN A MONTH
                        (one scale). The dim curve is laid out on arrival; a green front fills the columns month by month
                        as the voice climbs (a lead lamp riding the top), the board's glow rising with it: 1 BN · OCT 2019 /
                        38 MONTHS IN; 5 BN · MAR 2022; the plates 2022 · ACI WORLDWIDE · INDIA 46%, PAYNOW LINK · 21 FEB
                        2023, 2023 · ... 49% (ACI, not the IMF); 10 BN · AUG 2023; 20 BN · AUG 2025 with a dashed 10 BN
                        level line, an arrow and ×1.89. The camera rides it: pushes into the low left (2016-2019) on line
                        49, holds the whole curve through 2022-2023, then rides up to the top right (2025) on line 54;
                        the rest of the curve (to Nov 2026) lights as it leaves
    B k=1  lines 55-57  THE TRAFFIC BOARD (on 4A's scale): two horizontal lamp bars 5 lamps high, OCT 2026 (254.7 lamps,
                        THE RECORD tag, 25.47 BILLION · REPORTED) and NOV 2026 (247.2 lamps, 24.72 BILLION, ₹31.13 LAKH
                        CRORE), each lit on its word; 1A's call meter returns (payments since this film began, at the
                        average rate) beside ≈ 824 MILLION A DAY on "eight"
    C k=2  lines 58-61  A YEAR OF UPI, THEN AND NOW (ONE LAMP = 1 CRORE PAYMENTS): a chrome loupe over the corner of a field
                        shows FY 2016-17's 1.79 lamps on "first"; the whole field (24,162 lamps, FY 2025-26) sweeps on
                        and OVER 13,000× lands on "thirteen"; VALUE · OVER 4,000× on "four"; BANKS LIVE ON UPI: a panel
                        of 741 small jacks (one jack = one bank), 21 lit on "twenty-one", all on "seven hundred"; strips
                        55.49 CRORE USERS SIGNED UP · JUN 2026 on "fifty-five", OVER 40 PAYMENTS PER USER, PER MONTH on
                        "forty"
    D k=3  lines 62-64  SMALLER PAYMENTS: the average payment as two lamp rows on one scale (ONE LAMP = ₹100): FY 2016-17
                        38.8 lamps, ≈ ₹3,900 on "three thousand"; NOV 2026 12.6 lamps, ≈ ₹1,260 on "twelve"; a 10 x 10
                        square, 86 lit on "Eighty-six" (OF SHOP PAYMENTS UNDER ₹500, FY 2025-26, reported); P03 (a
                        store's shelves) and P05 (a vegetable market) ringed on "kirana" / "vegetable"
    E k=4  line 65      BY COUNT vs BY VALUE, the SAME period (FY 2025-26, RBI): two 10 x 10 squares, 85.8% (lit on
                        arrival) and 9.7% (on "tenth"); THE OTHER 90.3% OF THE VALUE: RTGS (plain type) on "R-T-G-S"
    F k=5  lines 66-67  UPI ABROAD: eleven country jacks with plain-type names (no flags) light on "eleven", 11 COUNTRIES;
                        a small copy of the curve on "Billions", PAYER ₹0 on "free"; 1C's tag THE BILL · CHAPTER V and its
                        plate ₹ ? CRORE A YEAR (still ?) lit on "who", a ping on "bill"; the green arrow out LEFT
Every number comes from ctx.F (facts.py, stage-3 block). Facts land with ctx.Land / Plate(pre=) / Strip(pre=) on their
word (no roll); lamp sweeps are pictures of the unit. Nothing is added after E(67) + 0.4; scene.py adds the turn (U4, J5).
"""
import kit
from kit import Txt
from engine import Print

from items import (GHOST, INK, IVORY, IVORY_DK, LAMP, MUTE, PRINT, Arrow, Bezel, CallMeter, Check, CurveColumns,
                   FieldRows, Glint, Jack, JackGrid, LampField, LitTxt, Loop, Loupe, Ping, Plate, Rule, Strip)
import items as I

CASH = (214, 206, 186)                 # neutral ivory lamps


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

    def photo(key, x, y, w, aspect, t_in):
        h = w / aspect
        add(Bezel(x, y, w, h, t_in, pad=40))
        add(Print(key, x, y, w, t_in=t_in, border=0.0, pin=False, sfx=False))
        add(Glint(x, y, w, h, t_in))
        return h

    def tag(text, x, y, t, size=86, right=False):
        """a green tag (TOP-LEFT at x, y; right=True: x is its right edge), dark type"""
        tg = kit.Tag(text, 0, 0, size, t, rgb=LAMP, text_rgb=PRINT)
        wdt = tg.width(res)
        tg.x = (x - wdt / 2) if right else (x + wdt / 2)
        tg.y = y
        add(tg)
        return wdt

    # ================================================================ A  the curve: lines 49-54
    ax, ay = ctx.st(4, 0)
    t_lay = L(49) - 0.6
    t_first, t_three = W(49, "first"), W(49, "three")
    t_five, t_march = W(50, "Five"), W(50, "March")
    t_aci, t_46 = W(51, "A-C-I"), W(51, "forty-six")
    t_feb, t_23, t_sg = W(52, "February"), W(52, "twenty-three"), W(52, "Singapore's")
    t_ten, t_aug3 = W(53, "Ten"), W(53, "August")
    t_aci2, t_49 = W(53, "A-C-I's"), W(53, "forty-nine")
    t_twenty, t_aug5 = W(54, "Twenty"), W(54, "August")
    t_nearly, t_double, t_two = W(54, "nearly"), W(54, "double"), W(54, "two")
    keys = F.CURVE_KEYS
    slots = [F.CURVE_SLOT[k] for k in keys]
    lamps = [F.CURVE_LAMPS[k] for k in keys]
    s_of = F.CURVE_SLOT
    x0, slot_w, base = ax - 1660, 27.2, ay + 545
    # the time front (a slot index): it climbs with the voice, milestone by milestone
    fk = [(t_lay, -3.0), (L(49) + 0.1, -2.0), (t_first - 0.1, s_of["2019-10"]),
          (t_five - 0.1, s_of["2019-10"]), (t_march + 0.05, s_of["2022-03"]),
          (t_feb, s_of["2022-03"]), (t_23 + 0.1, s_of["2023-03"]),
          (t_ten - 0.1, s_of["2023-03"]), (t_aug3 + 0.05, s_of["2023-08"]),
          (t_twenty - 0.1, s_of["2023-08"]), (t_aug5 + 0.05, s_of["2025-08"]),
          (E(54) - 0.45, s_of["2025-08"]), (E(54) + 0.35, F.CURVE_NSLOT - 1 + 3.0)]

    def front(t, _k=fk):
        if t <= _k[0][0]:
            return _k[0][1]
        for (ta, fa), (tb, fb) in zip(_k, _k[1:]):
            if ta <= t <= tb:
                u = (t - ta) / max(1e-6, tb - ta)
                return fa + (fb - fa) * u
        return _k[-1][1]
    jan = [s for s in range(F.CURVE_NSLOT) if (s + 7) % 12 == 0]          # slot of each January (slot 0 = Aug 2016)
    # (stage 4) the axis's own marks: a small triangle under each AS REPORTED month (keyed under the axis); the months
    # without a figure (Feb 2017 - Aug 2019) are a break in the axis, NO MONTHLY FIGURE written in it
    xg0, xg1 = x0 + s_of[F.GAP_FROM] * slot_w + 30, x0 + s_of[F.GAP_TO] * slot_w - 30
    xgc = (xg0 + xg1) / 2
    assert tw(F.GAP_S, 86, 0.06) < xg1 - xg0 - 60
    curve = add(CurveColumns(x0, base, slot_w, 11.0, 10.4, 4.0, t_lay, slots, lamps, front, w=F.CURVE_W, jan=jan,
                             marks=[s_of[k] for k in F.CURVE_REPORTED], lag=2.5, nslot=F.CURVE_NSLOT, mark_shape="tri",
                             mark_dy=36.0, axis_hole=(xg0, xg1)))
    for s in jan:
        add(Txt(str(2017 + (s - 5) // 12), curve.slot_x(s), base + 133, 86, t_lay, rgb=MUTE, track=0.04))
    # the board follows the curve: its lamps light up as the curve climbs
    ctx.glow_keys += [(t_first, 0.14), (t_march + 0.1, 0.20), (t_aug3 + 0.1, 0.28), (t_aug5 + 0.1, 0.40),
                      (E(54) + 0.4, 0.45)]
    # the left block: what the columns are (it ends left of ax - 590: the push to the top right leaves it out)
    head("UPI PAYMENTS EACH MONTH", ax - 1730, ay - 650, t_lay, size=100, align="left")
    add(Txt(F.UNIT_MONTH_L1, ax - 1730, ay - 555, 92, t_lay, rgb=LAMP, align="left", track=0.05))
    add(Txt(F.UNIT_MONTH_L2, ax - 1730, ay - 465, 92, t_lay, rgb=LAMP, align="left", track=0.05))
    pw, ph_ = 1120, 112
    px_ = ax - 1730 + pw / 2
    add(Plate(px_, ay - 252, pw, ph_, t_lay, t_46 - 0.05, F.ACI_PLATE2[2022], size=88,
              pre=F.ACI_PLATE2[2022].replace(F.ACI_S[2022], "?%")))
    add(Plate(px_, ay - 122, pw, ph_, t_lay, t_23, F.PAYNOW_S, size=88, pre="PAYNOW LINK  ·  ?"))
    add(Plate(px_, ay + 8, pw, ph_, t_lay, t_49 - 0.05, F.ACI_PLATE2[2023], size=88,
              pre=F.ACI_PLATE2[2023].replace(F.ACI_S[2023], "?%")))
    # the plates' sources, clear of the plates (stage 4: the reported-months key moved to the axis)
    note(F.ACI_NOTE1, ax - 1730, ay + 190, t_lay, align="left")
    note(F.ACI_NOTE2, ax - 1730, ay + 270, t_lay, align="left")
    note(F.ACI_SRC_S, ax - 1730, ay + 350, t_lay, align="left")
    add(LitTxt(F.SRC_PAYNOW_S, ax - 1730, ay + 430, 86, t_lay, t_sg, dim_rgb=MUTE, rgb=INK, align="left", track=0.06))
    # the axis: NO MONTHLY FIGURE in the dashed stretch's break; the key to the triangles under the years
    axis_y = base + 4.0 + 16
    add(Txt(F.GAP_S, xgc, axis_y + 0.636 * 86 / 2, 86, t_lay, rgb=MUTE, track=0.06))       # Feb 2017 - Aug 2019
    kx = ax - 1080                                        # wholly inside the first push-in's frame (ends left of ax + 849)
    assert kx + 40 + tw(F.AXIS_KEY_S, 86, 0.06) < ax + 820
    add(I.MarkTri(kx, base + 225 - 26, t_lay))
    note(F.AXIS_KEY_S, kx + 40, base + 225, t_lay, align="left")
    # milestone tags at their columns
    m1, m5, m10, m20 = F.MILE_TAGS
    c1 = curve.slot_x(s_of[m1[1]])
    tag(m1[0], ax - 545, ay + 300, t_first, size=86)
    add(Rule((ax - 545, ay + 405), (c1 + 6, curve.top_y(F.CURVE_LAMPS[m1[1]]) - 16), t_first, dur=0.25, width=6, rgb=LAMP))
    LandT(F.MONTHS_IN_S, ax - 545, ay + 268, 92, t_three, t_lay, align="left")
    c5 = curve.slot_x(s_of[m5[1]])
    y5 = curve.top_y(F.CURVE_LAMPS[m5[1]])
    tag(m5[0], c5 + 14, ay + 55, t_march, size=86, right=True)
    add(Rule((c5 + 2, ay + 167), (c5 + 2, y5 - 16), t_march, dur=0.2, width=6, rgb=LAMP))
    c10 = curve.slot_x(s_of[m10[1]])
    tag(m10[0], c10 + 14, curve.top_y(F.CURVE_LAMPS[m10[1]]) - 165, t_aug3, size=86, right=True)
    c20 = curve.slot_x(s_of[m20[1]])
    y20 = curve.top_y(F.CURVE_LAMPS[m20[1]])
    tag(m20[0], c20 + 14, ay - 705, t_aug5, size=86, right=True)
    # the doubling: a dashed level at 10 BN from Aug 2023 to Aug 2025, an arrow up to 20 BN, ×1.89
    y10 = base - (m10[2] / F.CURVE_W - 0.5) * 10.4
    add(Rule((c10 + 12, y10), (c20 - 30, y10), t_nearly, dur=0.5, width=8, rgb=IVORY, dash=(26, 18)))
    xa = curve.slot_x(s_of["2025-08"] - 4)                                   # Apr 2025: no column there
    add(Arrow((xa, y10 - 10), (xa, y20 - 20), t_nearly + 0.2, dur=0.45, width=12, head=46, rgb=LAMP))
    Land(xa - 40, ay - 430, 180, F.double_23_25, t_double - 0.05, fmt=lambda v: F.DOUBLE_S, rgb=LAMP, align="right")
    sub_ = F.DOUBLE_SPAN_S
    LandT(sub_, xa - 40 - tw(F.DOUBLE_S, 180, 0.04) - 60, ay - 432, 96, t_two, t_double, align="right")
    # camera: arrive whole; push into the low left (the first years, 1 BN); back to the whole curve (2022-2023: the
    # plates, 10 BN), the lamp riding the front; ride up to the top right on line 54 (20 BN, ×1.89); leave as the rest
    # of the curve lights
    fx_ = lambda s: curve.slot_x(s)                                            # noqa: E731
    frame(L(49) + 0.5, ax, ay, zoom=Z, strength=0.26, light=(ax - 900, ay + 300))
    frame(L(49) + 0.85, ax - 6, ay + 2, zoom=Z * 1.005, strength=0.26, light=(ax - 900, ay + 350))
    ctx.cam(t_first + 0.15, ax - 480, ay + 232, 1.30, -0.06, radius=2000, strength=0.3, light=(c1, ay + 380))
    ctx.cam(t_three + 0.9, ax - 484, ay + 236, 1.30, -0.04, radius=2000, strength=0.3, light=(c1 + 100, ay + 360))
    frame(t_march + 0.1, ax, ay, zoom=Z, strength=0.28, light=(c5, ay + 200))
    frame(t_aci + 0.2, ax - 4, ay + 2, zoom=Z * 1.006, rot=-0.03, strength=0.28, light=(ax - 1000, ay - 120))
    frame(t_46 + 0.3, ax - 7, ay + 3, zoom=Z * 1.012, rot=-0.01, strength=0.28, light=(ax - 1000, ay - 150))
    frame(t_23 + 0.3, ax - 9, ay + 4, zoom=Z * 1.016, rot=0.01, strength=0.28, light=(ax - 1000, ay - 30))
    frame(t_aug3 + 0.3, ax - 11, ay + 4, zoom=Z * 1.02, rot=0.02, strength=0.28, light=(c10, ay - 60))
    frame(t_49 + 0.3, ax - 13, ay + 5, zoom=Z * 1.024, rot=0.03, strength=0.28, light=(ax - 900, ay + 120))
    frame(t_twenty + 0.05, ax - 15, ay + 6, zoom=Z * 1.026, rot=0.04, strength=0.28, light=(fx_(96), ay - 150))
    ctx.cam(t_aug5 + 0.25, ax + 990, ay - 505, 1.56, 0.06, radius=1900, strength=0.3, light=(c20, y20))
    ctx.cam(E(54) - 0.15, ax + 998, ay - 508, 1.57, 0.08, radius=1900, strength=0.3, light=(xa, ay - 300))

    # ================================================================ B  the traffic board: lines 55-57
    bx, by = ctx.st(4, 1)
    t_lay = L(55) - 0.6
    t_rec, t_oct, t_25 = W(55, "record"), W(55, "October"), W(55, "twenty-five")
    t_nov, t_24, t_31 = W(56, "November"), W(56, "twenty-four"), W(56, "thirty-one")
    t_8, t_day = W(57, "eight"), W(57, "day")
    head("THE RECORD", bx - 1730, by - 650, t_lay, size=100, align="left")
    add(Txt(F.UNIT_MONTH_IN + "  ·  THE CURVE'S SCALE", bx + 1730, by - 650, 92, t_lay, rgb=LAMP, align="right",
            track=0.05))
    pb = 46.0
    bx0 = bx - 1690
    rows_ = F.BAR_ROWS
    # October: the record
    add(Txt(F.OCT_S, bx - 1730, by - 470, 120, t_lay, rgb=INK, align="left", track=0.04))
    tag("THE RECORD", bx - 1730 + tw(F.OCT_S, 120) + 50, by - 555, t_rec, size=86)
    yo = by - 385
    add(LampField(bx0, yo, F.BAR_COLS, rows_, pb, t_lay, r=15.5, order="cols", n=F.BAR_COLS * rows_,
                  lit=lambda t: F.REC_LAMPS * kit.clamp((t - t_oct) / 0.9) ** 1.4 if t > t_oct else 0.0))
    xr = bx0 + F.BAR_COLS * pb + 120
    Land(xr, yo + 120, 150, F.REC_LAMPS, t_25 - 0.05, fmt=lambda v: F.RECORD_S, align="left", spin_from=t_lay)
    add(LitTxt("PAYMENTS  ·  " + F.REPORTED, xr, yo + 225, 92, t_lay, t_25, align="left", track=0.05))
    # November
    add(Txt(F.NOV_S, bx - 1730, by - 5, 120, t_lay, rgb=INK, align="left", track=0.04))
    yn = by + 80
    add(LampField(bx0, yn, F.BAR_COLS, rows_, pb, t_lay, r=15.5, order="cols", n=F.BAR_COLS * rows_,
                  lit=lambda t: F.NOV_LAMPS * kit.clamp((t - t_nov) / 0.9) ** 1.4 if t > t_nov else 0.0))
    Land(xr, yn + 100, 150, F.NOV_LAMPS, t_24 - 0.05, fmt=lambda v: F.NOV_VOL_S, align="left", rgb=LAMP,
         spin_from=t_lay)
    Land(xr, yn + 225, 110, 31.13, t_31 - 0.05, fmt=lambda v: F.NOV_VAL_S, align="left", spin_from=t_lay)
    add(Loop(bx0 + (F.BAR_COLS - 1.5) * pb - 30, yo - 50, bx0 + (F.BAR_COLS - 1) * pb + 50, yo + (rows_ - 1) * pb + 50,
             t_25 + 0.1, radii=(26,) * 4, width=9, dur=0.35))
    note(F.SRC_NOV, bx - 1730, yn + (rows_ - 1) * pb + 120, t_lay, align="left", max_w=2400)
    # the day: 1A's call meter returns (a clock: payments since this film began, at Nov 2026's average rate)
    add(CallMeter(bx - 1030, by + 655, 1240, t_lay, lambda t: F.METER_RATE * max(0.0, t), digits=9,
                  label=F.METER_LABEL4))
    Land(bx - 220, by + 630, 150, F.per_day_nov, t_8 - 0.05, fmt=lambda v: F.PER_DAY_S, align="left", rgb=LAMP,
         spin_from=t_lay)
    note(F.PER_DAY_NOTE, bx - 220, by + 730, t_lay, align="left")
    frame(L(55) + 0.45, bx, by, zoom=Z, strength=0.3, light=(bx - 400, by - 330))
    frame(t_25 + 0.3, bx - 4, by + 2, zoom=Z * 1.01, rot=-0.03, strength=0.28, light=(bx + 600, by - 280))
    frame(t_24 + 0.3, bx - 8, by + 3, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(bx + 600, by + 180))
    frame(t_8 + 0.2, bx - 11, by + 4, zoom=Z * 1.022, rot=0.03, strength=0.28, light=(bx - 400, by + 560))
    frame(E(57) - 0.15, bx - 14, by + 5, zoom=Z * 1.026, rot=0.05, strength=0.28, light=(bx - 300, by + 520))

    # ================================================================ C  ten years in one field: lines 58-61
    cx, cy = ctx.st(4, 2)
    t_lay = L(58) - 0.6
    t_fin, t_yearly, t_13 = W(58, "financial"), W(58, "yearly"), W(58, "thirteen")
    t_4k = W(59, "four")
    t_21, t_741 = W(60, "twenty-one"), W(60, "seven")
    t_55, t_40 = W(61, "fifty-five"), W(61, "forty")
    head("A YEAR OF UPI PAYMENTS  ·  THEN AND NOW", cx - 1730, cy - 650, t_lay, size=100, align="left")
    add(Txt(F.UNIT_FY, cx - 1730, cy - 560, 92, t_lay, rgb=LAMP, align="left", track=0.05))
    fc, fr = F.FY_GRID
    fp = 6.8
    gx, gy = cx - 980, cy - 495
    t_sweep = t_yearly - 0.1
    add(FieldRows(gx, gy, fc, fr, fp, t_lay, F.FY26_N, r=2.4,
                  lit=lambda t: 0.0 if t < t_sweep else F.FY26_N * kit.clamp((t - t_sweep) / 1.25) ** 1.25))
    lx_, ly_ = cx - 1440, cy - 150
    add(Loupe(lx_, ly_, 235, t_lay, (gx, gy), fp, 5, 4, 92.0,
              lit=lambda t: F.FY17_LAMPS if t >= t_fin + 0.05 else 0.0, lamp_r=30))
    add(Txt("FY 2016-17", lx_, ly_ + 400, 110, t_lay, rgb=INK, track=0.04))
    Land(lx_, ly_ + 520, 110, F.FY17_LAMPS, t_fin + 0.05, fmt=lambda v: F.FY17_S, spin_from=t_lay)
    fcx = gx + (fc - 1) * fp / 2
    pl13 = add(Plate(fcx, cy - 210, 1050, 280, t_lay, t_13 - 0.05, F.FY_MULT_S, size=210, align="center", pre="?"))
    add(Plate(fcx, cy + 40, 1100, 140, t_lay, None, F.FIELD26_S, size=92, align="center", sfx=False))
    add(Plate(fcx, cy + 260, 1050, 180, t_lay, t_4k - 0.05, "VALUE  ·  " + F.FY_VAL_MULT_S, size=120, align="center",
              pre="VALUE  ·  ?"))
    # right: banks live on UPI, one jack = one bank
    rx = cx + 390
    head("BANKS LIVE ON UPI", rx, cy - 650, t_lay, size=100, align="left")
    Land(rx, cy - 450, 170, F.BANKS_A, t_21 - 0.05, fmt=lambda v: f"{F.BANKS_A}", align="left", spin_from=t_lay)
    add(Arrow((rx + 230, cy - 505), (rx + 470, cy - 505), t_741 - 0.2, dur=0.3, width=12, head=46, rgb=LAMP))
    Land(rx + 530, cy - 450, 170, F.BANKS_B, t_741 - 0.05, fmt=lambda v: f"{F.BANKS_B}", align="left", rgb=LAMP,
         spin_from=t_lay)
    add(LitTxt("AT LAUNCH", rx, cy - 360, 86, t_lay, t_21, align="left", track=0.05))
    add(LitTxt("JUL 2026", rx + 530, cy - 360, 86, t_lay, t_741, align="left", track=0.05))
    jc, jr = F.BANK_GRID
    add(JackGrid(rx + 40, cy - 240, jc, jr, 32.0, t_lay,
                 lit=lambda t: 0.0 if t < t_21 else (F.BANKS_A if t < t_741 else
                                                     F.BANKS_A + (F.BANKS_B - F.BANKS_A) * kit.clamp((t - t_741) / 0.7))))
    note(F.BANKS_NOTE, rx, cy - 240 + (jr - 1) * 32 + 125, t_lay, align="left")
    # bottom: users signed up, payments per user
    add(Strip(cx - 1730, cy + 560, 1700, 170, t_lay, t_55 - 0.05, F.USERS_STRIP, size=100, pre="USERS SIGNED UP"))
    add(Strip(cx + 30, cy + 560, 1700, 170, t_lay, t_40 - 0.05, F.PER_USER_STRIP, size=100, pre="PAYMENTS PER USER"))
    note(F.SRC_FY_USERS, cx - 1730, cy + 745, t_lay, align="left", max_w=3460)
    frame(L(58) + 0.45, cx, cy, zoom=Z, strength=0.3, light=(lx_, ly_))
    frame(t_fin + 0.4, cx - 4, cy + 2, zoom=Z * 1.008, rot=-0.03, strength=0.3, light=(lx_ + 100, ly_))
    frame(t_13 + 0.3, cx - 7, cy + 2, zoom=Z * 1.013, rot=-0.01, strength=0.28, light=(fcx, cy - 100))
    frame(t_4k + 0.2, cx - 9, cy + 3, zoom=Z * 1.017, rot=0.01, strength=0.28, light=(fcx, cy + 150))
    frame(t_741 + 0.3, cx - 11, cy + 4, zoom=Z * 1.021, rot=0.03, strength=0.28, light=(rx + 650, cy - 150))
    frame(t_55 + 0.2, cx - 13, cy + 5, zoom=Z * 1.024, rot=0.04, strength=0.28, light=(cx - 600, cy + 450))
    frame(E(61) - 0.15, cx - 15, cy + 6, zoom=Z * 1.027, rot=0.05, strength=0.28, light=(cx + 700, cy + 450))

    # ================================================================ D  smaller payments: lines 62-64
    dx, dy = ctx.st(4, 3)
    t_lay = L(62) - 0.6
    t_smaller = W(62, "smaller")
    t_3900, t_1260 = W(63, "three thousand"), W(63, "twelve")
    t_86, t_500 = W(64, "Eighty-six"), W(64, "five hundred")
    t_kirana, t_veg, t_tea = W(64, "kirana"), W(64, "vegetable"), W(64, "tea")
    add(LitTxt("SMALLER PAYMENTS  ·  AVERAGE SIZE", dx - 1730, dy - 650, 100, t_lay, t_smaller, dim_rgb=MUTE,
               align="left", track=0.07))
    add(Txt(F.UNIT_AVG, dx + 1730, dy - 650, 92, t_lay, rgb=LAMP, align="right", track=0.05))
    pa = 56.0
    lx0 = dx - 1300
    add(Txt("FY 2016-17", dx - 1730, dy - 410, 104, t_lay, rgb=INK, align="left", track=0.04))
    n17 = int(-(-F.AVG17_LAMPS // 1))
    add(LampField(lx0, dy - 445, n17, 1, pa, t_lay, r=19, rgb=LAMP,
                  lit=lambda t: F.AVG17_LAMPS * kit.clamp((t - t_3900 + 0.1) / 0.5) if t > t_3900 - 0.1 else 0.0))
    Land(lx0 + n17 * pa + 30, dy - 400, 150, F.AVG17_LAMPS, t_3900 - 0.05, fmt=lambda v: F.AVG_FY17_S, align="left",
         spin_from=t_lay)
    add(Txt(F.NOV_S, dx - 1730, dy - 230, 104, t_lay, rgb=INK, align="left", track=0.04))
    n26 = int(-(-F.AVGNOV_LAMPS // 1))
    add(LampField(lx0, dy - 265, n26, 1, pa, t_lay, r=19, rgb=LAMP,
                  lit=lambda t: F.AVGNOV_LAMPS * kit.clamp((t - t_1260 + 0.1) / 0.3) if t > t_1260 - 0.1 else 0.0))
    Land(lx0 + n26 * pa + 30, dy - 220, 150, F.AVGNOV_LAMPS, t_1260 - 0.05, fmt=lambda v: F.AVG_NOV_S, align="left",
         rgb=LAMP, spin_from=t_lay)
    note(F.AVG_NOTE, dx - 1730, dy - 95, t_lay, align="left", max_w=3460)
    # bottom left: 86 of 100 shop payments under ₹500
    sp = 62.0
    sx0, sy0 = dx - 1690, dy + 115
    add(LampField(sx0, sy0, 10, 10, sp, t_lay, r=21, order="up",
                  lit=lambda t: F.UNDER500_LAMPS * kit.clamp((t - t_86 + 0.1) / 0.6) if t > t_86 - 0.1 else 0.0))
    tx = sx0 + 9 * sp + 110
    Land(tx, dy + 310, 250, F.UNDER500_LAMPS, t_86 - 0.05, fmt=lambda v: F.UNDER500_S, align="left", rgb=LAMP,
         spin_from=t_lay)
    add(LitTxt("OF SHOP PAYMENTS", tx, dy + 425, 100, t_lay, t_86, align="left", track=0.05))
    LandT(F.UNDER500_LINE, tx, dy + 525, 100, t_500, t_lay, align="left")
    note(F.UNDER500_NOTE1, tx, dy + 610, t_lay, align="left")
    note(F.UNDER500_NOTE2, tx, dy + 695, t_lay, align="left")
    # bottom right: two photos, ringed on their words
    pwid = 600
    p3x, p5x, pyy = dx + 600, dx + 1350, dy + 320
    h3 = photo("P03", p3x, pyy, pwid, 1024 / 768, t_lay)
    photo("P05", p5x, pyy, pwid, 1024 / 768, t_lay)
    for (xx, tt) in ((p3x, t_kirana), (p5x, t_veg)):
        add(Loop(xx - pwid / 2 - 70, pyy - h3 / 2 - 70, xx + pwid / 2 + 70, pyy + h3 / 2 + 70, tt, radii=(30,) * 4,
                 width=12, dur=0.4))
    add(LitTxt("SHOP SHELVES", p3x, pyy + h3 / 2 + 150, 92, t_lay, t_kirana, track=0.05))
    add(LitTxt("VEGETABLE MARKET", p5x, pyy + h3 / 2 + 150, 92, t_lay, t_veg, track=0.05))
    note("PHOTOS: DJANIMAL · SHANKAR S. · CC BY 2.0", dx + 950, pyy + h3 / 2 + 240, t_lay)
    frame(L(62) + 0.45, dx, dy, zoom=Z, strength=0.3, light=(dx - 500, dy - 330))
    frame(t_3900 + 0.3, dx - 4, dy + 2, zoom=Z * 1.008, rot=-0.03, strength=0.28, light=(dx - 400, dy - 400))
    frame(t_1260 + 0.3, dx - 7, dy + 2, zoom=Z * 1.013, rot=-0.01, strength=0.28, light=(dx - 700, dy - 250))
    frame(t_86 + 0.3, dx - 9, dy + 3, zoom=Z * 1.017, rot=0.01, strength=0.28, light=(dx - 1000, dy + 400))
    frame(t_kirana + 0.1, dx - 11, dy + 4, zoom=Z * 1.021, rot=0.03, strength=0.28, light=(p3x, pyy))
    frame(t_veg + 0.2, dx - 13, dy + 5, zoom=Z * 1.024, rot=0.04, strength=0.28, light=(p5x, pyy))
    frame(E(64) - 0.15, dx - 15, dy + 6, zoom=Z * 1.027, rot=0.05, strength=0.28, light=((p3x + p5x) / 2, pyy))

    # ================================================================ E  by count vs by value: line 65
    ex, ey = ctx.st(4, 4)
    t_lay = L(65) - 1.0
    t_value, t_tenth, t_rtgs = W(65, "value"), W(65, "tenth"), W(65, "R-T-G-S")
    head(F.SHARE_HEAD, ex - 1730, ey - 650, t_lay, size=100, align="left")
    q = 86.0
    s1x, s2x, sqy = ex - 1700, ex - 690, ey - 430
    add(Txt("BY COUNT", s1x, sqy - 110, 110, t_lay, rgb=INK, align="left", track=0.05))
    add(LitTxt("BY VALUE", s2x, sqy - 110, 110, t_lay, t_value, align="left", track=0.05))
    add(LampField(s1x, sqy, 10, 10, q, t_lay, r=29, order="up",
                  lit=lambda t, t0_=t_lay: F.COUNT_FY26 * 100 * kit.clamp((t - t0_ - 0.3) / 0.6)))
    add(LampField(s2x, sqy, 10, 10, q, t_lay, r=29, order="up",
                  lit=lambda t: F.share_value_fy26 * 100 * kit.clamp((t - t_tenth + 0.1) / 0.3) if t > t_tenth - 0.1 else 0.0))
    Land(s1x + 4.5 * q, sqy + 9 * q + 250, 200, F.COUNT_FY26, t_lay + 0.6, fmt=lambda v: F.COUNT_FY26_S)
    Land(s2x + 4.5 * q, sqy + 9 * q + 250, 200, F.share_value_fy26, t_tenth - 0.05, fmt=lambda v: F.VALUE_SHARE_S,
         rgb=LAMP, spin_from=t_lay)
    rx_ = ex + 420
    # (stage 4) the arrow runs from the value square's UNLIT lamps (the other 90.3%) to their label, never to RTGS
    ya_ = ey - 330 - 0.636 * 104 / 2
    add(Arrow((s2x + 9 * q + 90, ya_), (rx_ - 60, ya_), t_tenth + 0.35, dur=0.35, width=12, head=46, rgb=INK))
    LandT(F.REST_VALUE_LINE2, rx_, ey - 330, 104, t_tenth + 0.3, t_lay, align="left")
    add(LitTxt("RTGS", rx_, ey + 90, 300, t_lay, t_rtgs, align="left", track=0.04))
    add(LitTxt(F.RTGS_SUB, rx_, ey + 220, 104, t_lay, t_rtgs, align="left", track=0.05))
    note("ONE LAMP = 1% · SAME YEAR", rx_, ey + 520, t_lay, align="left")
    note(F.SRC_RBI_FY26S, rx_, ey + 610, t_lay, align="left")
    frame(L(65) + 0.45, ex, ey, zoom=Z, strength=0.3, light=(ex - 900, ey - 50))
    frame(t_tenth + 0.3, ex - 5, ey + 2, zoom=Z * 1.012, rot=-0.02, strength=0.28, light=(ex - 400, ey - 50))
    frame(E(65) - 0.15, ex - 10, ey + 4, zoom=Z * 1.022, rot=0.03, strength=0.28, light=(ex + 700, ey))

    # ================================================================ F  abroad; the bill again: lines 66-67
    fx, fy = ctx.st(4, 5)
    t_lay = L(66) - 0.6
    t_11 = W(66, "eleven")
    t_bil, t_free, t_so, t_who, t_bill = W(67, "Billions"), W(67, "free"), W(67, "So"), W(67, "who"), W(67, "bill")
    head("UPI ABROAD", fx - 1730, fy - 650, t_lay, size=100, align="left")
    Land(fx - 1730 + tw("UPI ABROAD", 100, 0.07) + 60, fy - 650, 100, F.COUNTRIES_LIVE, t_11 - 0.05,
         fmt=lambda v: F.COUNTRIES_S, align="left", rgb=LAMP, spin_from=t_lay)
    names = F.COUNTRY_NAMES
    for i, nm in enumerate(names):
        col, row = i // 6, i % 6
        add(Jack(fx - 1660 + col * 820, fy - 460 + row * 172, 38, t_lay, label=nm, lit_t=t_11 + 0.04 * i, size=96))
    note(F.ABROAD_NOTE, fx - 1730, fy + 610, t_lay, align="left", max_w=1600)
    note(F.SRC_PIB26 + "  ·  PLAIN TYPE, NO FLAGS", fx - 1730, fy + 700, t_lay, align="left", max_w=1600)
    # right: billions a month (a small copy of 4A's curve), free to the payer, the bill
    mx0 = fx + 120
    add(CurveColumns(mx0, fy - 170, 8.6, 3.6, 3.15, 1.4, t_lay, slots, lamps,
                     lambda t: -3.0 + (F.CURVE_NSLOT + 6.0) * kit.clamp((t - t_bil + 0.1) / 0.8), w=F.CURVE_W, lag=3.0,
                     nslot=F.CURVE_NSLOT, axis=True, glow=False))
    add(LitTxt("THE CURVE, AUG 2016 – NOV 2026", mx0 - 40, fy - 80, 86, t_lay, t_bil, align="left", track=0.05))
    add(Txt("PAYER", fx + 1240, fy - 360, 110, t_lay, rgb=INK, align="left", track=0.05))
    add(LitTxt(F.FREE_S, fx + 1240, fy - 160, 220, t_lay, t_free, rgb=LAMP, align="left", track=0.02))
    add(Check(fx + 1600, fy - 250, 150, t_free + 0.05))
    tag(F.BILL_TEASE, fx + 120, fy + 120, t_so, size=90)
    pb_ = add(Plate(fx + 120 + 640, fy + 450, 1280, 210, t_lay, t_who, "₹ ?  CRORE A YEAR", size=150, align="center"))
    pb_.sfx = True
    add(Ping(fx + 760, fy + 450, t_bill + 0.02, r=260))
    note("FROM CHAPTER I · THE COST COMES NEXT", fx + 120, fy + 640, t_lay, align="left")
    add(Arrow((fx - 1430, fy + 770), (fx - 1860, fy + 770), t_bill + 0.05, dur=0.35, width=16, head=60, rgb=LAMP))
    frame(L(66) + 0.45, fx, fy, zoom=Z, strength=0.3, light=(fx - 900, fy))
    frame(t_bil + 0.2, fx + 4, fy + 2, zoom=Z * 1.01, rot=-0.02, strength=0.28, light=(fx + 700, fy - 300))
    frame(t_so + 0.05, fx + 8, fy + 3, zoom=Z * 1.018, rot=0.02, strength=0.3, light=(fx + 760, fy + 300))
    frame(E(67) - 0.15, fx + 12, fy + 4, zoom=Z * 1.024, rot=0.05, strength=0.32, light=(fx + 760, fy + 420))

