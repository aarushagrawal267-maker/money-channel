"""Chapter 6  VI · WHERE IT CAN CRACK  (lines 83-100: outages, fraud in proportion, concentration and the cap's STATUS,
growth cooling, then three lessons).  Row 6 (y = 13,500), travelled RIGHT -> LEFT: positions 6A..6F at x = 27,000, 21,600
... 0 (6A sits 5,400 px left of J6). Calm throughout: no red, no alarm, nobody shown as a victim; apps, banks and NPCI in
plain type only (no logo, no app colour, no app UI); the cap's status ONLY from F.CAP_STATUS_S (screen only).

Positions (ctx.st(6, k), k = 0..5 in visiting order):
    A k=0  lines 83-85  OUTAGES, answering 5F's tease at once: the faulty lamp and VI · THE CRACKS (lit on "Crack");
                        a calendar strip of 18 day tiles, 26 MAR -> 12 APR 2025, every day lamp lit (the system running);
                        17 DAYS under a bracket on "weeks"; on "disrupted" the WHOLE BOARD's lamps dip to dark for half a
                        second (a glow key) and the strip's lamps with it, the three fault days (26 MAR, 2 APR, 12 APR)
                        go out for good and their tiles turn dark; 3 DISRUPTIONS on "times"; line 84: 1F's NPCI hub
                        returns, its ring flickering (intermittent) beside the plate NPCI · 12 APR 2025 (the statement is
                        spoken, never typed; NEWS ON AIR · GREATER KASHMIR); line 85: the board's lamps come back and 1A's
                        10 x 10 square returns, 87 lamps lit on "most" (87% OF ALL DIGITAL PAYMENTS, BY COUNT · RBI)
    B k=1  lines 86-90  FRAUD, IN PROPORTION (calm, ivory, no red): 17.25 LAKH / CASES · FY 2025-26 on "seventeen",
                        ₹1,300 CRORE / AMOUNT INVOLVED on "thirteen" (LOK SABHA WRITTEN REPLY, 21 DEC 2026, AS REPORTED);
                        ONE LAMP = ₹1,000: a rail of 100 lamps (₹1 lakh of UPI payments) sweeps on at "Worth"; a chrome
                        loupe shows ONE of them big, and on "four" an ivory wedge of 0.4 % of it appears (≈ ₹4 PER ₹1
                        LAKH PAID: the true share, a hairline), ringed on "Small"; a pulse runs the rail on "flow"; the
                        two figures are looped on "Real"; line 90: four safeguard strips light on their words (DEVICE
                        BINDING · PIN, TWO FACTORS · DAILY LIMITS · NPCI, FRAUD MONITORING), as listed in the same reply
    C k=2  lines 91-94  CONCENTRATION (ONE LAMP = 1% OF UPI PAYMENTS, NOV 2026): three lamp columns, OTHER APPS (23, ivory,
                        on "apps"), PhonePe (45, green, on its name), Google Pay (32, green, on its name), names in plain
                        type; 77% TOGETHER over a bracket on "seventy-seven" (REPORTED · INC42 · 15 DEC 2026); a dashed
                        30% CAP PER APP line across on "thirty"; ANNOUNCED NOV 2020 on "books"; THE COMPLIANCE DEADLINE:
                        31 DEC 2022 on "years", struck and 31 DEC 2024 on "deadline", struck and 31 DEC 2026 on "pushed";
                        then the STATUS plate drops in under glass, built ONLY from F.CAP_STATUS_S (its AS OF date
                        included); the camera holds it about 1.5 s
    D k=3  line 95      GROWTH, on 4A's scale (ONE LAMP = 10 CRORE PAYMENTS IN A MONTH): two lamp columns, NOV 2025
                        (204.7 lamps) and NOV 2026 (247.2 lamps), a dashed level at Nov 2025's top, a green arrow up over
                        the 42.5 lamps more, +21% on "twenty-one", IN 12 MONTHS on "year"; 4A's whole curve small (the
                        callback: flattening at the top), the two Novembers ringed on "November"
    E k=4  lines 96-98  THREE LESSONS: three exchange lever keys laid out; key 1 thrown on "One" (WHO PAYS?), key 2 on "Two"
                        (₹1,260 A TIME), key 3 on "Three" (NAME FIRST): labels that are not the spoken words, each with
                        two small lines (the bill, the average payment, fast and hard to reverse); FOR EDUCATION ONLY
    F k=5  lines 99-100 THE PHONE (a generic RECREATION: no app, no logo, no real name): PAYING: the payee row is checked
                        on "name" (1 · NAME FIRST), then the PIN dots fill on "PIN" (2 · THEN THE PIN); RECEIVING: money
                        comes in on "receive", the PIN pad dims under a calm ring-and-slash: RECEIVING: NO PIN; FOR
                        EDUCATION ONLY; the green arrow out LEFT along the trunk line (into the finale's turn onto U6)
Every number comes from ctx.F (facts.py, stage-4 block). Facts land with ctx.Land / Plate(pre=) / Strip(pre=) on their
word (no roll); lamp sweeps are pictures of the unit. Chapter 6 ends at E(100) - 0.15; chapters/finale.py owns the rest.
"""
import math

import kit
from kit import Txt

from items import (CHROME_DK, GHOST, INK, IVORY, LAMP, LAMP_DEEP, MUTE, PRINT, Arrow, Bracket, Check, CurveColumns,
                   Flicker, LampField, LampTray, LeverKey, LitPath, LitTxt, Loop, NoMark, OutageStrip, PhoneOutline,
                   PhoneRow, PinPad, Plate, Ring, Rule, SliverLoupe, StatusPlate, Strip, draw_lamp)
import items as I

CASH = (214, 206, 186)                 # neutral ivory lamps (other apps; the cash colour of 1D)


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

    # ================================================================ A  outages: lines 83-85
    ax, ay = ctx.st(6, 0)
    t_lay = L(83) - 0.6
    t_crack, t_outw = W(83, "Crack"), W(83, "outages")
    t_weeks, t_dis, t_three2, t_times = W(83, "weeks"), W(83, "disrupted"), W(83, "three", nth=1), W(83, "times")
    t_npci, t_inter, t_issues = W(84, "N-P-C-I"), W(84, "intermittent"), W(84, "issues")
    t_most, t_every = W(85, "most"), W(85, "everywhere")
    # the board's lamps: a dip to dark on "disrupted" (half a second), a few flickering back, all back on line 85
    g0 = 0.45
    dip_keys = [(t_dis - 0.08, g0), (t_dis + 0.04, 0.0), (t_dis + 0.56, 0.0), (t_dis + 1.5, 0.10), (L(85) - 0.05, 0.12),
                (L(85) + 0.9, g0)]
    ctx.glow_keys += dip_keys

    def dip(t, _k=dip_keys):
        if t <= _k[0][0] or t >= _k[-1][0]:
            return 1.0
        for (ta, ga), (tb, gb) in zip(_k, _k[1:]):
            if ta <= t <= tb:
                return (ga + (gb - ga) * (t - ta) / max(1e-6, tb - ta)) / g0
        return 1.0
    ctx.dip_6a = (t_dis + 0.04, t_dis + 0.56)                # (for the sound: a relay drop-out and near-silence)
    # top row: 5F's tease answered (the faulty lamp, VI · THE CRACKS), the crack's name
    add(Flicker(ax - 1690, ay - 652, 40, t_lay))
    add(Strip(ax - 1610, ay - 652, 990, 150, t_lay, t_crack, "VI  ·  THE CRACKS", size=100, lamp=False, sfx=False))  # (no tick
    # on "Crack": Whisper on the mix heard "Crack one" as "Preq1" with it)
    add(LitTxt(F.OUT_HEAD, ax + 1730, ay - 615, 104, t_lay, t_outw, dim_rgb=MUTE, align="right", track=0.07))
    # the calendar strip: 26 Mar -> 12 Apr 2025, every day running; three fault days
    pitch, tws, ths = 192.0, 164.0, 140.0
    x_t0, y_t = ax - 1640, ay - 250
    k0, k1, k2 = F.OUT_FAULT_K
    strip = add(OutageStrip(x_t0, y_t, pitch, tws, ths, t_lay, F.OUT_LABELS, months=F.OUT_MONTHS,
                            faults=[(k0, t_dis - 0.04), (k1, t_dis + 0.24), (k2, t_three2 + 0.06)], dip=dip, lamp_t=t_lay))
    xb0, xb1 = x_t0 - tws / 2, strip.tile_x(len(F.OUT_LABELS) - 1) + tws / 2
    add(Bracket(xb0, xb1, ay - 128, t_weeks - 0.15, tick=-42, dur=0.45, width=10, rgb=INK))
    Land((xb0 + xb1) / 2, ay - 12, 130, F.OUTAGE_DAYS, t_weeks - 0.05, fmt=lambda v: F.OUT_DAYS_S, spin_from=t_lay)
    Land(ax + 1706, ay - 12, 130, 3, t_times - 0.05, fmt=lambda v: F.OUT_COUNT_S, align="right", spin_from=t_lay)
    note(F.OUT_KEY_S, ax - 1730, ay - 22, t_lay, align="left")
    assert ax - 1730 + tw(F.OUT_KEY_S, 86, 0.06) < (xb0 + xb1) / 2 - tw(F.OUT_DAYS_S, 130) / 2 - 80
    # bottom left: 1F's NPCI hub returns, its ring flickering through line 84 (intermittent)
    hx, hy = ax - 1400, ay + 440
    add(Ring(hx, hy, 220, t_lay, width=22, rgb=CHROME_DK))
    add(_HubRing(hx, hy, 220, t_lay, t_npci - 0.05, E(84) + 0.1))
    add(Txt("NPCI", hx, hy + 50, 150, t_lay, rgb=INK, track=0.03))
    add(Plate(ax - 560, ay + 330, 1000, 130, t_lay, t_npci, F.NPCI_PLATE_S, size=92, align="center"))
    s1, _, s2 = F.SRC_OUT.replace("AS REPORTED: ", "").rpartition(" · ")
    note(s1, ax - 1060, ay + 500, t_lay, align="left")
    note(s2 + "  ·  AS REPORTED", ax - 1060, ay + 590, t_lay, align="left")
    # bottom right: 1A's square returns: 87 of 100 lamps on "most" (most payments run on this one system)
    sp = 50.0
    sx0, sy0 = ax + 330, ay + 270
    add(LampField(sx0, sy0, 10, 10, sp, t_lay, r=16.5, order="up",
                  lit=lambda t, t_=t_most: F.SHARE_LAMPS * kit.clamp((t - t_ + 0.1) / 0.5) if t > t_ - 0.1 else 0.0))
    lx = sx0 + 9 * sp + 120
    Land(lx, ay + 400, 210, F.SHARE_DIG * 100, t_most - 0.05, fmt=lambda v: F.SHARE_S, rgb=LAMP, align="left",
         spin_from=t_lay)
    add(LitTxt("OF ALL DIGITAL", lx, ay + 500, 96, t_lay, t_most, align="left", track=0.05))
    add(LitTxt("PAYMENTS, BY COUNT", lx, ay + 590, 96, t_lay, t_most, align="left", track=0.05))
    note("RBI · SEPTEMBER 2026", lx, ay + 680, t_lay, align="left")
    note("ONE LAMP = 1%", lx, ay + 765, t_lay, align="left")
    frame(L(83) + 0.45, ax, ay, zoom=Z, strength=0.3, light=(ax - 1100, ay - 500))
    frame(t_weeks + 0.25, ax - 4, ay + 2, zoom=Z * 1.008, rot=-0.03, strength=0.28, light=(ax, ay - 200))
    frame(t_times + 0.35, ax - 7, ay + 3, zoom=Z * 1.014, rot=-0.01, strength=0.28, light=(ax + 300, ay - 150))
    frame(t_inter + 0.1, ax - 10, ay + 4, zoom=Z * 1.019, rot=0.02, strength=0.28, light=(ax - 900, ay + 400))
    frame(t_most + 0.3, ax - 12, ay + 5, zoom=Z * 1.023, rot=0.04, strength=0.28, light=(ax + 900, ay + 450))
    frame(E(85) - 0.15, ax - 14, ay + 6, zoom=Z * 1.026, rot=0.05, strength=0.28, light=(ax + 300, ay + 100))

    # ================================================================ B  fraud, in proportion: lines 86-90
    bx, by = ctx.st(6, 1)
    t_lay = L(86) - 0.6
    t_fraud = W(86, "fraud")
    t_17, t_cases = W(87, "seventeen"), W(87, "cases")
    t_worth, t_1300, t_crore, t_four, t_lakh = W(88, "Worth"), W(88, "thirteen"), W(88, "crore"), W(88, "four"), W(88, "lakh")
    t_small, t_flow, t_real = W(89, "Small"), W(89, "flow"), W(89, "Real")
    t_banks, t_device, t_pins, t_daily, t_mon = W(90, "Banks"), W(90, "device"), W(90, "PINs"), W(90, "daily"), \
        W(90, "monitoring")
    add(LitTxt(F.FRAUD_HEAD, bx - 1730, by - 650, 100, t_lay, t_fraud, dim_rgb=MUTE, align="left", track=0.07))
    add(Txt(F.UNIT_FRAUD, bx + 1730, by - 650, 92, t_lay, rgb=LAMP, align="right", track=0.05))
    # left: the two figures (ivory: calm), their source
    Land(bx - 1730, by - 455, 220, 17.25, t_17 - 0.05, fmt=lambda v: F.FRAUD_CASES_S, align="left", spin_from=t_lay)
    add(LitTxt(F.FRAUD_CASES_L + "  ·  FY 2025-26", bx - 1730, by - 345, 96, t_lay, t_cases, align="left", track=0.05))
    Land(bx - 1730, by - 170, 200, 1300, t_1300 - 0.05, fmt=lambda v: F.FRAUD_RS_S, align="left", spin_from=t_lay)
    add(LitTxt(F.FRAUD_RS_L + "  ·  FY 2025-26", bx - 1730, by - 65, 96, t_lay, t_crore, align="left", track=0.05))
    note(F.SRC_FRAUD_1, bx - 1730, by + 48, t_lay, align="left")
    note(F.SRC_FRAUD_2, bx - 1730, by + 130, t_lay, align="left")
    wl = max(tw(F.FRAUD_CASES_S, 220), tw(F.FRAUD_RS_S, 200), tw(F.FRAUD_RS_L + "  ·  FY 2025-26", 96, 0.05))
    add(Loop(bx - 1770, by - 605, bx - 1730 + wl + 60, by - 30, t_real, radii=(30,) * 4, width=10, dur=0.5, rgb=INK))
    # left bottom: the safeguards (as listed in the same reply), lit on their words
    add(LitTxt(F.SRC_SAFE, bx - 1730, by + 228, 86, t_lay, t_banks, dim_rgb=MUTE, rgb=INK, align="left", track=0.06))
    for k, (s_, t_) in enumerate(zip(F.SAFEGUARDS, (t_device, t_pins, t_daily, t_mon))):
        add(Strip(bx - 1730, by + 312 + k * 122, 1640, 104, t_lay, t_ - 0.05, s_, size=90))
    # right: the proportion: ≈ ₹4 per ₹1 lakh paid; 100 lamps of ₹1,000; one lamp magnified with its ₹4 wedge
    rx = bx + 80
    LandT(F.FRAUD_PER_LAKH_S, rx, by - 470, 150, t_four - 0.05, t_lay, align="left")
    add(LitTxt(F.FRAUD_DERIV_S, rx, by - 372, 86, t_lay, t_four, dim_rgb=GHOST, rgb=MUTE, align="left", track=0.06))
    rp = 33.0
    t_rail = t_worth
    trays = []
    for row in range(2):
        trays.append(add(LampTray(rx, by + 300 + row * 72, F.RAIL_N // 2, rp, t_lay, r=11.0,
                                  lit=(lambda t, row=row, t_=t_rail: (F.RAIL_N // 2) * kit.clamp((t - t_ - 0.4 * row) / 0.45)
                                       if t > t_ else 0.0))))
    tx_, ty_ = trays[0].right(), by + 300                     # the lamp the loupe shows (the rail's last lamp, top row)
    lup = add(SliverLoupe(bx + 1390, by - 40, 215, t_lay, (tx_, ty_), F.FRAUD_SLIVER, t_rail + 0.4, t_four + 0.05,
                          ring_t=t_small))
    add(LitTxt("ONE LAMP, MAGNIFIED", rx, by - 120, 96, t_lay, t_rail + 0.4, align="left", track=0.05))
    LandT(F.SLIVER_S, rx, by - 20, 96, t_four + 0.1, t_lay, align="left")
    assert rx + max(tw("ONE LAMP, MAGNIFIED", 96, 0.05), tw(F.SLIVER_S, 96)) < bx + 1390 - 215 * 1.08 - 60
    LandT(F.RAIL_NOTE, rx, by + 470, 92, t_lakh, t_lay, align="left")
    add(LitPath([(rx - 40, by + 336), (trays[0].right() + 40, by + 336)], t_flow - 0.1, dur=0.7, width=10, hold_a=0.0,
                period=0.0, sfx=False))
    frame(L(86) + 0.45, bx, by, zoom=Z, strength=0.3, light=(bx - 900, by - 350))
    frame(t_17 + 0.3, bx - 4, by + 2, zoom=Z * 1.006, rot=-0.03, strength=0.28, light=(bx - 1000, by - 380))
    frame(t_1300 + 0.3, bx - 7, by + 3, zoom=Z * 1.011, rot=-0.01, strength=0.28, light=(bx - 900, by - 150))
    frame(t_four + 0.4, bx - 9, by + 3, zoom=Z * 1.015, rot=0.01, strength=0.28, light=(bx + 900, by - 150))
    frame(t_flow + 0.2, bx - 11, by + 4, zoom=Z * 1.018, rot=0.02, strength=0.28, light=(bx + 900, by + 250))
    frame(t_real + 0.4, bx - 12, by + 4, zoom=Z * 1.02, rot=0.03, strength=0.28, light=(bx - 900, by - 300))
    frame(t_daily, bx - 14, by + 5, zoom=Z * 1.023, rot=0.04, strength=0.28, light=(bx - 900, by + 450))
    frame(E(90) - 0.15, bx - 16, by + 6, zoom=Z * 1.026, rot=0.05, strength=0.28, light=(bx - 900, by + 500))

    # ================================================================ C  concentration and the cap's status: lines 91-94
    cx, cy = ctx.st(6, 2)
    t_lay = L(91) - 0.6
    t_conc = W(91, "concentration")
    t_apps, t_pp, t_gp, t_77 = W(92, "apps"), W(92, "Phone-Pay"), W(92, "Google"), W(92, "seventy-seven")
    t_30, t_books, t_years = W(93, "thirty"), W(93, "books"), W(93, "years")
    t_dl, t_pushed, t_more = W(94, "deadline"), W(94, "pushed"), W(94, "more")
    t_status = t_more
    t_leave_c = L(95) - 0.15                                   # the camera holds the status about 1.5 s
    add(LitTxt(F.CONC_HEAD, cx - 1730, cy - 650, 100, t_lay, t_conc, dim_rgb=MUTE, align="left", track=0.07))
    add(Txt(F.UNIT_APP, cx - 1730, cy - 555, 92, t_lay, rgb=LAMP, align="left", track=0.05))
    cp, cw = 56.0, 5
    base = cy + 300
    cols = [cx - 1295, cx - 775, cx - 255]                     # PhonePe, Google Pay, the others (left x of each column)
    ns = F.APP_LAMPS + [F.OTHER_LAMPS]
    t_cols = [t_pp - 0.05, t_gp - 0.05, t_apps]
    for i, (x_, n_) in enumerate(zip(cols, ns)):
        rows = -(-n_ // cw)
        add(LampField(x_, base - (rows - 1) * cp, cw, rows, cp, t_lay, r=19, order="up", n=n_,
                      rgb=(LAMP if i < 2 else CASH),
                      lit=(lambda t, n_=n_, t_=t_cols[i]: n_ * kit.clamp((t - t_) / 0.35) if t > t_ else 0.0)))
    names = F.APP_NAMES + ["OTHERS"]
    for i, (x_, nm) in enumerate(zip(cols, names)):
        xc_ = x_ + (cw - 1) * cp / 2
        add(LitTxt(nm, xc_, cy + 440, 104, t_lay, t_cols[i], track=0.03))
        LandT(F.APP_SHARE_S[i], xc_, cy + 555, 110, t_cols[i], t_lay)
    xcs = [x_ + (cw - 1) * cp / 2 for x_ in cols]
    for i in range(2):
        assert xcs[i] + tw(names[i], 104, 0.03) / 2 + 40 < xcs[i + 1] - tw(names[i + 1], 104, 0.03) / 2
    top_pp = base - (-(-ns[0] // cw) - 1) * cp
    add(Bracket(cols[0] - 30, cols[1] + (cw - 1) * cp + 30, top_pp - 75, t_77 - 0.15, tick=40, dur=0.4, width=10,
                rgb=LAMP))
    Land((cols[0] + cols[1] + (cw - 1) * cp) / 2, top_pp - 120, 130, 77, t_77 - 0.05, fmt=lambda v: F.TOP2_LINE,
         rgb=LAMP, spin_from=t_lay)
    # the cap: a dashed line across at 30 lamps (6 rows of 5), its label at the line's left end
    y_cap = base - (F.CAP_LAMPS / cw - 0.5) * cp
    add(Rule((cols[0] - 30, y_cap), (cols[2] + (cw - 1) * cp + 40, y_cap), t_30 - 0.05, dur=0.5, width=8, rgb=IVORY,
             dash=(26, 18)))
    cap1, cap2 = F.CAP_LINE.split(" CAP ")[0] + " CAP", F.CAP_LINE.split(" CAP ")[1]
    LandT(cap1, cols[0] - 70, y_cap - 108, 104, t_30, t_lay, align="right")
    add(LitTxt(cap2, cols[0] - 70, y_cap - 24, 96, t_lay, t_30, align="right", track=0.05))
    assert cols[0] - 70 - max(tw(cap1, 104), tw(cap2, 96, 0.05)) > cx - 1735
    note(F.SRC_APP_1, cx - 1730, cy + 670, t_lay, align="left")
    note(F.SRC_APP_2, cx - 1730, cy + 752, t_lay, align="left")
    # right: announced, the deadlines pushed back, the STATUS (built only from F.CAP_STATUS_S)
    rx0, rw = cx + 130, 1600
    rxc = rx0 + rw / 2
    add(Plate(rxc, cy - 560, rw, 130, t_lay, t_books, F.CAP_ANN_S, size=100, align="center", pre="ANNOUNCED  ·  ?"))
    add(LitTxt(F.CAP_DL_HEAD, rx0, cy - 385, 96, t_lay, t_dl, dim_rgb=MUTE, align="left", track=0.06))
    dw_, dh_ = 450.0, 120.0
    dxs = [rx0 + dw_ / 2, rxc, rx0 + rw - dw_ / 2]
    t_dates = [t_years, t_dl, t_pushed]
    for i, (x_, s_, t_) in enumerate(zip(dxs, F.CAP_DEADLINES_S, t_dates)):
        add(Plate(x_, cy - 255, dw_, dh_, t_lay, t_ - 0.03, s_, size=92, align="center", pre="31 DEC ?"))
        if i < 2:
            add(Rule((x_ - dw_ / 2 + 30, cy - 255), (x_ + dw_ / 2 - 30, cy - 255), t_dates[i + 1] + 0.1, dur=0.3, width=10,
                     rgb=PRINT))
            add(Arrow((x_ + dw_ / 2 + 8, cy - 255), (dxs[i + 1] - dw_ / 2 - 8, cy - 255), t_dates[i + 1] - 0.08, dur=0.25,
                      width=8, head=26, rgb=INK))
    sp_ = add(StatusPlate(rxc, cy + 195, rw, 400, t_status, F.CAP_STATUS_LINES, size=132, size2=100, size3=90, stack=True))
    ctx.status_plates = getattr(ctx, "status_plates", []) + [sp_]
    note(F.SRC_CAP_1, rx0, cy + 540, t_lay, align="left")
    note(F.SRC_CAP_2, rx0, cy + 622, t_lay, align="left")
    frame(L(91) + 0.45, cx, cy, zoom=Z, strength=0.3, light=(cx - 900, cy - 300))
    frame(t_pp + 0.2, cx - 4, cy + 2, zoom=Z * 1.006, rot=-0.03, strength=0.28, light=(cx - 1000, cy))
    frame(t_77 + 0.3, cx - 7, cy + 3, zoom=Z * 1.011, rot=-0.01, strength=0.28, light=(cx - 900, cy - 200))
    frame(t_30 + 0.3, cx - 9, cy + 3, zoom=Z * 1.015, rot=0.01, strength=0.28, light=(cx - 800, cy))
    frame(t_books + 0.2, cx - 11, cy + 4, zoom=Z * 1.018, rot=0.02, strength=0.28, light=(rxc, cy - 450))
    frame(t_status + 0.35, cx - 13, cy + 5, zoom=Z * 1.022, rot=0.03, strength=0.28, light=(rxc, cy + 100))
    frame(t_leave_c, cx - 15, cy + 6, zoom=Z * 1.025, rot=0.05, strength=0.28, light=(rxc, cy + 150))
    ctx.cap_status_t = (t_status, t_leave_c)

    # ================================================================ D  growth, on 4A's scale: line 95
    dx, dy = ctx.st(6, 3)
    t_lay = L(95) - 0.6
    t_arr = t_leave_c + 1.1                                    # the camera arrives here (the glide from 6C)
    t_growth, t_21, t_year, t_nov = W(95, "growth"), W(95, "twenty-one"), W(95, "year"), W(95, "November")
    add(LitTxt(F.YOY_HEAD.split("  ·  ")[1], dx - 1730, dy - 650, 100, t_lay, t_growth, dim_rgb=MUTE, align="left",
               track=0.07))
    unit_ = F.UNIT_MONTH_IN
    add(Txt(unit_, dx + 1730, dy - 650, 92, t_lay, rgb=LAMP, align="right", track=0.05))
    note("THE CURVE'S SCALE, AS IN CHAPTER IV", dx + 1730, dy - 560, t_lay, align="right")
    assert dx - 1730 + tw(F.YOY_HEAD.split("  ·  ")[1], 100, 0.07) + 120 < dx + 1730 - tw(unit_, 92, 0.05)
    qp, qc = 40.0, 10
    qbase = dy + 500
    qx = [dx - 1640, dx - 1010]
    t_q = [t_arr - 0.15, t_arr + 0.2]
    for i in range(2):
        n_ = F.YOY_LAMPS[i]
        cnt = int(math.ceil(n_))
        rows = -(-cnt // qc)
        add(LampField(qx[i], qbase - (rows - 1) * qp, qc, rows, qp, t_lay, r=13.5, order="up", n=cnt,
                      lit=(lambda t, n_=n_, t_=t_q[i]: n_ * kit.clamp((t - t_) / 0.45) ** 1.3 if t > t_ else 0.0)))
        xc_ = qx[i] + (qc - 1) * qp / 2
        add(LitTxt(F.YOY_MON_S[i], xc_, dy + 640, 104, t_lay, t_q[i], track=0.04))
        top_ = qbase - (rows - 1) * qp
        add(LitTxt(F.YOY_VOL_S[i], xc_, top_ - 70, 110, t_lay, t_q[i] + 0.2, track=0.03))
    lvl = qbase - (F.YOY_LAMPS[0] / qc - 0.5) * qp
    topb = qbase - (F.YOY_LAMPS[1] / qc - 0.5) * qp
    xr_ = qx[1] + (qc - 1) * qp + 70
    add(Rule((qx[0] - 30, lvl), (xr_ + 20, lvl), t_21 - 0.45, dur=0.4, width=8, rgb=IVORY, dash=(24, 16)))
    add(Arrow((xr_, lvl - 8), (xr_, topb - 10), t_21 - 0.25, dur=0.3, width=12, head=44, rgb=LAMP))
    tx3 = dx - 380
    Land(tx3, dy - 250, 320, 21, t_21 - 0.05, fmt=lambda v: F.YOY_S, rgb=LAMP, align="left", spin_from=t_lay)
    add(LitTxt(F.YOY_SPAN_S, tx3, dy - 125, 110, t_lay, t_year, align="left", track=0.05))
    note("NPCI DATA, AS REPORTED", tx3, dy - 25, t_lay, align="left")
    note("INC42 · 1 DEC 2026", tx3, dy + 58, t_lay, align="left")
    # 4A's whole curve, small: the callback (it flattens at the top); the two Novembers ringed on "November"
    mx0, mbase = dx - 330, dy + 545
    keys = F.CURVE_KEYS
    mini = add(CurveColumns(mx0, mbase, 16.0, 5.0, 3.2, 1.9, t_lay, [F.CURVE_SLOT[k] for k in keys],
                            [F.CURVE_LAMPS[k] for k in keys], F.CURVE_NSLOT + 3.0, w=F.CURVE_W, lag=3.0,
                            nslot=F.CURVE_NSLOT, axis=True, glow=False))
    for i, k_ in enumerate((F.YOY_A, F.YOY_B)):
        xk, yk = mini.slot_x(F.CURVE_SLOT[k_]), mini.top_y(F.CURVE_LAMPS[k_])
        add(Ring(xk, yk, 46, t_nov + 0.1 * i, width=8, rgb=LAMP, dur=0.3))
    add(Txt(F.CURVE_MINI_S, mx0 - 20, mbase + 130, 86, t_lay, rgb=MUTE, align="left", track=0.05))
    frame(t_arr, dx, dy, zoom=Z, strength=0.3, light=(dx - 1100, dy))
    frame(t_21 + 0.3, dx - 4, dy + 2, zoom=Z * 1.01, rot=-0.02, strength=0.28, light=(dx - 500, dy - 200))
    frame(E(95) - 0.15, dx - 8, dy + 3, zoom=Z * 1.018, rot=0.03, strength=0.28, light=(dx + 500, dy + 300))

    # ================================================================ E  three lessons: lines 96-98 (and "Three:")
    ex, ey = ctx.st(6, 4)
    t_lay = L(96) - 0.6
    t_less = W(96, "lessons")
    t_one, t_two, t_three = W(97, "One"), W(98, "Two"), W(99, "Three")
    t_throw = [t_one - 0.02, t_two - 0.02, t_three - 0.02]
    t_leave_e = W(99, "ways") - 0.2                           # key 3 and its lines are read before the glide
    add(LitTxt(F.LESSON_HEAD, ex - 1730, ey - 650, 110, t_lay, t_less, dim_rgb=MUTE, align="left", track=0.07))
    kxs = [ex - 1150, ex, ex + 1150]
    for i, (kx, lab, (sub1, sub2)) in enumerate(zip(kxs, F.LESSONS, F.LESSON_SUBS)):
        add(LeverKey(kx, ey - 70, 225, t_lay, t_throw[i], numeral=str(i + 1)))
        add(Plate(kx, ey + 285, 900, 140, t_lay, t_throw[i] + 0.08, lab, size=120, align="center", pre="·  ·  ·"))
        add(Txt(sub1, kx, ey + 445, 86, t_throw[i] + 0.15, rgb=INK, track=0.05))
        add(Txt(sub2, kx, ey + 530, 86, t_throw[i] + 0.25, rgb=MUTE, track=0.05))
        for s_ in (sub1, sub2):
            assert tw(s_, 86, 0.05) < 1080, s_
    note(F.NOT_ADVICE, ex - 1730, ey + 720, t_lay, align="left")
    frame(L(96) + 0.45, ex, ey, zoom=Z, strength=0.3, light=(ex - 800, ey - 300))
    frame(t_one + 0.3, ex - 4, ey + 2, zoom=Z * 1.008, rot=-0.03, strength=0.28, light=(kxs[0], ey + 100))
    frame(W(97, "how") + 0.1, ex - 7, ey + 3, zoom=Z * 1.012, rot=-0.01, strength=0.28, light=(kxs[0] + 200, ey + 200))
    frame(t_two + 0.3, ex - 9, ey + 3, zoom=Z * 1.016, rot=0.01, strength=0.28, light=(kxs[1], ey + 100))
    frame(W(98, "bill") + 0.1, ex - 11, ey + 4, zoom=Z * 1.02, rot=0.03, strength=0.28, light=(kxs[1] + 200, ey + 200))
    frame(t_leave_e, ex - 13, ey + 5, zoom=Z * 1.023, rot=0.04, strength=0.28, light=(kxs[2], ey + 100))

    # ================================================================ F  the phone: lines 99-100
    fx, fy = ctx.st(6, 5)
    t_lay = L(99) - 0.6
    t_arr_f = t_leave_e + 0.95
    t_name, t_pin = W(99, "name"), W(99, "PIN")
    t_recv, t_money = W(100, "receive"), W(100, "money")
    head("LESSON 3  ·  ON THE PHONE", fx - 1730, fy - 650, t_lay, size=100, align="left")
    pw_, ph_ = 640.0, 1180.0
    p1x, p2x, py_ = fx - 1250, fx + 400, fy - 30
    for px_, lab in ((p1x, F.PHONE_PAY), (p2x, F.PHONE_GET)):
        add(PhoneOutline(px_, py_, pw_, ph_, t_lay, lamp=False))
        add(Txt(lab, px_, py_ - 395, 96, t_lay, rgb=INK, track=0.06, z=36))
    # paying: the name first, then the PIN
    add(PhoneRow(p1x, py_ - 265, 520, 150, t_lay, F.NAME_ROW, lit_t=t_name, bars=1, size=88))
    add(Check(p1x + 195, py_ - 272, 90, t_name + 0.1))
    add(PinPad(p1x, py_ + 230, 104, t_lay, lit_t=t_pin - 0.05, dots=4, dot_dt=0.08, keys=True))
    add(Plate(fx - 440, py_ - 265, 760, 130, t_lay, t_name, F.NAME_TAG, size=100, style="green", align="center"))
    add(Plate(fx - 440, py_ + 140, 760, 130, t_lay, t_pin, F.PIN_TAG, size=100, align="center"))
    # receiving: money comes in; no PIN
    add(PhoneRow(p2x, py_ - 265, 520, 150, t_lay, F.GET_ROW, lit_t=t_recv, bars=1, size=88))
    add(Arrow((p2x + 560, py_ - 265), (p2x + 270, py_ - 265), t_recv - 0.2, dur=0.3, width=12, head=44, rgb=LAMP))
    add(PinPad(p2x, py_ + 230, 104, t_lay, lit_t=None, dots=4, keys=True))
    add(NoMark(p2x, py_ + 230, 230, t_recv + 0.05, dim_rect=(p2x - 230, py_ - 150, p2x + 230, py_ + 440)))
    add(Plate(fx + 1268, py_ + 160, 900, 140, t_lay, t_recv + 0.05, F.NOPIN_S, size=110, align="center",
              pre="RECEIVING:  ?"))
    note(F.PHONE_NOTE, fx + 1730, fy + 680, t_lay, align="right")
    note(F.NOT_ADVICE, fx + 1730, fy + 765, t_lay, align="right")
    add(Arrow((fx - 1430, fy + 770), (fx - 1860, fy + 770), t_money, dur=0.35, width=16, head=60, rgb=LAMP))
    frame(t_arr_f, fx, fy, zoom=Z, strength=0.3, light=(p1x, fy - 200))
    frame(t_name + 0.2, fx - 4, fy + 2, zoom=Z * 1.008, rot=-0.03, strength=0.28, light=(p1x + 300, fy - 250))
    frame(t_pin + 0.25, fx - 7, fy + 3, zoom=Z * 1.014, rot=0.0, strength=0.28, light=(p1x + 300, fy + 150))
    frame(t_recv + 0.2, fx - 10, fy + 4, zoom=Z * 1.02, rot=0.03, strength=0.3, light=(p2x + 400, fy + 100))
    frame(E(100) - 0.15, fx - 12, fy + 5, zoom=Z * 1.024, rot=0.05, strength=0.32, light=(p2x + 300, fy + 150))


class _HubRing(I.Item):
    """6A: 1F's NPCI hub ring, lit green from t_in, flickering irregularly between t0 and t1 (intermittent), then steady"""
    z = 31

    def __init__(self, x, y, r, t_in, t0, t1):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.r, self.t0, self.t1 = x, y, r, t0, t1

    def bounds(self, res):
        return I.skia.Rect.MakeXYWH(self.x - self.r * 1.6, self.y - self.r * 1.6, self.r * 3.2, self.r * 3.2)

    def draw(self, c, res, t):
        a = I.ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = 1.0
        if self.t0 <= t <= self.t1:
            s = math.sin(t * 29.0) * math.sin(t * 6.1 + 0.7) + 0.3 * math.sin(t * 47.0)
            v = 1.0 if s > 0.1 else (0.25 if s > -0.45 else 0.05)
        c.drawCircle(self.x, self.y, self.r, I.paint(LAMP, 0.28 * a * v, stroke=60, blur=26))
        c.drawCircle(self.x, self.y, self.r, I.paint(LAMP, a * (0.25 + 0.75 * v), stroke=16))
