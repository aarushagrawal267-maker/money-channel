"""Chapter 2  II · ONE ADDRESS FOR EVERY BANK  (lines 18-35: the idea, how it works, the 2016 launch).  Row 2 (y = 2,700),
travelled RIGHT -> LEFT: positions 2A..2F at x = 27,000, 21,600 ... 0 (2A sits 5,400 px left of the J2 sign).

Positions (ctx.st(2, k), k = 0..5 in visiting order):
    A k=0  lines 18-19  THE DIRECTORY CARD: an exchange directory card (RECREATION, generic) hangs over a chrome holder and
                        drops in on "address", a cord runs from it to a jack, A BANK ACCOUNT (the account gets an address);
                        name@bank types on as it is spoken; "@bank" turns green and UPI ID lights on "I-D" (IMF: "a unique
                        virtual ID")
    B k=1  lines 20-22  THE PATCHBOARD: 1F's switch returns (NPCI hub, five APP plugs corded in, six BANK jacks); three calls
                        are put through, app to bank, on "pay" / "any address" / "any bank"; right: PAY · PUSH (payer ->
                        payee) on "push", REQUEST · APPROVE · PULL (a request back, a tick, then the money) on "request" /
                        "approve" (IMF: "push (pay) and pull (receive)"); the plate INTEROPERABLE on "interoperability"
    C k=2  lines 23-25  WHERE THE MONEY SITS: one APP plate corded to a BANK jack whose ivory lamps are the money (THE MONEY
                        STAYS HERE on "stays"; THE APP HOLDS NO MONEY on "app"; IMF: "funds remain in users' bank accounts");
                        two more cords run to two more banks on "several"; TWO FACTORS: a generic phone outline (lit on
                        "phone") and a PIN pad (dots fill on "PIN"), RECREATIONS
    D k=3  lines 26-29  four pieces in four quarters, each lit on its word: a QR sticker (EXAMPLE, not scannable) scanned on
                        "scan"; 1E's 24-hour clock returning small, with the layers UPI over IMPS (BUILT OVER IMPS, IMF) on
                        "I-M-P-S"; INDIA STACK as three stacked strips IDENTITY · PAYMENTS · DATA lit on their words (the UPI
                        layer on "layer"); a face outline (no person) locking on, then PIN dots, on "face" / "PIN"
    E k=4  lines 30-32  THE LAUNCH: PILOT · 11 APR 2016 lights on "eleventh"; 21 bank jacks (one jack = one bank) light on
                        "twenty-one" and 21 lands; PUBLIC · 25 AUG 2016 on "twenty-fifth"; the debut month: 9 lamps (ONE LAMP
                        = 10,000 PAYMENTS) and ≈ 90,000 (REPORTED, APPROXIMATE) on "ninety"; ≈ 9 SECONDS OF UPI TODAY on
                        "payments"; the board barely glows; the camera holds through the beat
    F k=5  lines 33-35  a calendar strip 25 AUG -> 5 SEP 2016: day lamps run on "Eleven days", 11 DAYS lands, 5 SEP turns
                        green on "fifth", JIO SERVICES BEGIN on "Jio" (RIL, 2 SEP 2016); MOBILE DATA COST: ten ivory lamps,
                        nine go dark on "ninety" and −90% lands (IMF WP 23/78); the plate ? -> 8 NOV 2016 on "eighth" (the
                        open loop); the green arrow out LEFT along the trunk line, into the turn (U2, J3)
Every number comes from ctx.F (facts.py, stage-2 block). Facts land with ctx.Land / Plate(pre=) / Strip(pre=) on their
word (no roll); lamp sweeps are pictures of the unit. Nothing is added after E(35) + 0.4; scene.py adds the turn.
"""
import kit
from kit import Txt
from engine import Print

from items import (CORD, CORD2, GHOST, INK, IVORY, LAMP, MUTE, PRINT, Arrow, Bezel, Bracket, Check, Cord, DayTiles, Dial24,
                   DirCard, FaceOutline, Glint, Jack, LampField, LitPath, LitTxt, Loop, PhoneOutline, Ping, PinPad, Plate,
                   QRSticker, Ring, Rule, Strip)
import items as I

CASH = (214, 206, 186)                 # neutral ivory lamps (money / cost, not an accent)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note = ctx.add, ctx.frame, ctx.head, ctx.note

    def Land(*a, **k):
        return add(ctx.Land(*a, **k))
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    # ================================================================ A  the directory card: lines 18-19
    ax, ay = ctx.st(2, 0)
    t_lay = L(18) - 0.6
    t_addr = W(18, "address")
    t_name, t_bank, t_id = W(19, "name"), W(19, "bank"), W(19, "I-D")
    head("THE IDEA  ·  ONE ADDRESS PER ACCOUNT", ax - 1730, ay - 650, t_lay, size=100, align="left")
    cx_, cy_ = ax - 620, ay + 70
    add(DirCard(cx_, cy_, 2060, 860, t_lay, t_addr - 0.12, F.VPA_EXAMPLE, t_name - 0.05, t_bank + 0.3,
                green_from=len(F.VPA_NAME), green_t=t_id, header="VIRTUAL ADDRESS", corner=F.RECREATION,
                size=250, lift=160))
    jx, jy = ax + 880, ay - 330
    add(Jack(jx, jy, 56, t_lay, label="A BANK ACCOUNT", lit_t=t_addr + 0.55, size=96))
    add(Cord((cx_ + 1065, cy_ - 160), (jx - 64, jy + 4), t_addr + 0.05, dur=0.5, sag=170, width=24, rgb=CORD2, plug=120))
    add(LitTxt("UPI ID", ax + 760, ay + 130, 200, t_lay, t_id, rgb=LAMP, align="left", track=0.04))
    note('"' + F.IMF_VID.upper() + '"', ax + 760, ay + 250, t_lay, align="left")
    note("IMF · 25 JUN 2025", ax + 760, ay + 340, t_lay, align="left")
    note("VIRTUAL ADDRESSES:", ax + 760, ay + 470, t_lay, align="left")
    note("PIB · 24 MAR 2025", ax + 760, ay + 560, t_lay, align="left")
    note("AN EXAMPLE ADDRESS, NOT A REAL ONE", ax - 1730, ay + 690, t_lay, align="left")
    frame(L(18) + 0.45, ax, ay, zoom=Z, strength=0.3, light=(cx_, cy_ - 120))
    frame(t_addr + 0.45, ax - 4, ay + 2, zoom=Z * 1.01, rot=-0.03, strength=0.3, light=(cx_, cy_))
    frame(t_name + 0.2, ax - 8, ay + 2, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(cx_ - 150, cy_ + 60))
    frame(t_id + 0.1, ax - 10, ay + 4, zoom=Z * 1.022, rot=0.02, strength=0.28, light=(ax + 500, ay))
    frame(E(19) - 0.15, ax - 13, ay + 5, zoom=Z * 1.026, rot=0.04, strength=0.28, light=(ax + 300, ay + 20))

    # ================================================================ B  the patchboard: any app, any bank: lines 20-22
    bx, by = ctx.st(2, 1)
    t_lay = L(20) - 0.6
    t_r1, t_r2, t_r3 = W(20, "pay") - 0.08, W(20, "any", 1) + 0.1, W(20, "any", 2)
    t_push, t_req, t_appr = W(21, "push"), W(21, "request"), W(21, "approve")
    t_int = W(22, "interoperability")
    head("ANY TO ANY  ·  THE SHARED SWITCH", bx - 1730, by - 650, t_lay, size=100, align="left")
    hx, hy = bx - 640, by - 80
    add(Ring(hx, hy, 250, t_lay, width=24, rgb=I.CHROME_DK))
    add(Ring(hx, hy, 250, t_lay, width=14, rgb=LAMP))
    add(Txt(F.NPCI_S, hx, hy + 58, 170, t_lay, rgb=INK, track=0.03))
    apps = [(bx - 1560, by - 500 + i * 210) for i in range(5)]
    banks = [(bx + 120, by - 520 + i * 190) for i in range(6)]
    routes = [(1, 4, t_r1), (3, 0, t_r2), (0, 2, t_r3)]
    app_t = {i: t for (i, j, t) in routes}
    bank_t = {j: t + 0.55 for (i, j, t) in routes}
    for i, (px_, py_) in enumerate(apps):
        add(LitTxt("APP", px_ - 70, py_ + 30, 90, t_lay, app_t.get(i, 1e9), rgb=INK, dim_rgb=MUTE, align="right",
                   track=0.06))
        add(Cord((px_, py_), (hx - 252, hy - 100 + i * 50), t_lay - 0.5, dur=0.01, sag=110, width=22,
                 rgb=CORD if i % 2 else CORD2, plug=110, sfx=False))
    for j, (jx_, jy_) in enumerate(banks):
        add(Jack(jx_, jy_, 32, t_lay, label="BANK", lit_t=bank_t.get(j), size=88))
        add(Rule((hx + 262, hy - 60 + j * 24), (jx_ - 62, jy_), t_lay, dur=0.01, width=5, rgb=GHOST))
    for (i, j, t) in routes:
        (px_, py_), (jx_, jy_) = apps[i], banks[j]
        add(LitPath([(hx - 252, hy - 100 + i * 50), (hx - 90, hy - 30 + i * 15), (hx + 90, hy - 30 + j * 12),
                     (hx + 262, hy - 60 + j * 24), (jx_ - 62, jy_)], t, dur=0.55, width=13, t_dim=t_push - 0.2, dim_a=0.5))
    note("GENERIC APPS AND BANKS", bx - 1730, by + 610, t_lay, align="left")
    note(F.SRC_IMF25, bx - 1730, by + 700, t_lay, align="left")
    # right: push and pull
    rx = bx + 450
    add(LitTxt("PAY  ·  PUSH", rx, by - 540, 104, t_lay, t_push, align="left", track=0.05))
    p1, q1 = (bx + 640, by - 360), (bx + 1580, by - 360)
    for (xx, yy), s_ in ((p1, "PAYER"), (q1, "PAYEE")):
        add(Jack(xx, yy, 34, t_lay, lit_t=(t_push + 0.45 if s_ == "PAYEE" else t_push)))
        add(Txt(s_, xx, yy + 130, 90, t_lay, rgb=MUTE, track=0.06))
    add(Arrow((p1[0] + 80, p1[1]), (q1[0] - 80, q1[1]), t_push, dur=0.45, width=14, head=56, rgb=LAMP))
    add(LitTxt("REQUEST  ·  APPROVE  ·  PULL", rx, by - 60, 104, t_lay, t_req, align="left", track=0.05))
    p2, q2 = (bx + 640, by + 140), (bx + 1580, by + 140)
    for (xx, yy), s_ in ((p2, "PAYER"), (q2, "PAYEE")):
        add(Jack(xx, yy, 34, t_lay, lit_t=(t_appr + 0.6 if s_ == "PAYEE" else t_appr)))
        add(Txt(s_, xx, yy + 130, 90, t_lay, rgb=MUTE, track=0.06))
    add(Arrow((q2[0] - 80, q2[1] - 30), (p2[0] + 80, p2[1] - 30), t_req, dur=0.4, width=10, head=44, rgb=INK))
    add(Check(p2[0] - 150, p2[1] - 10, 120, t_appr, rgb=LAMP))
    add(Arrow((p2[0] + 80, p2[1] + 40), (q2[0] - 80, q2[1] + 40), t_appr + 0.15, dur=0.45, width=14, head=56, rgb=LAMP))
    note('"' + F.IMF_PUSHPULL.upper() + '"', rx, by + 380, t_lay, align="left")
    pl = add(Plate(bx + 1100, by + 560, 1300, 200, t_lay, t_int + 0.1, "INTEROPERABLE", size=140, align="center"))
    pl.sfx = True
    frame(L(20) + 0.45, bx, by, zoom=Z, strength=0.3, light=(hx, hy))
    frame(t_r3 + 0.35, bx - 4, by + 2, zoom=Z * 1.01, rot=-0.03, strength=0.28, light=(hx + 200, hy))
    frame(t_push + 0.25, bx - 8, by + 2, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(bx + 1100, by - 330))
    frame(t_req + 0.3, bx - 10, by + 4, zoom=Z * 1.02, rot=0.02, strength=0.28, light=(bx + 1100, by + 120))
    frame(t_int + 0.3, bx - 12, by + 4, zoom=Z * 1.024, rot=0.04, strength=0.28, light=(bx + 1050, by + 450))
    frame(E(22) - 0.15, bx - 14, by + 6, zoom=Z * 1.027, rot=0.05, strength=0.28, light=(bx + 900, by + 450))

    # ================================================================ C  where the money sits; two factors: lines 23-25
    cx, cy = ctx.st(2, 2)
    t_lay = L(23) - 0.6
    t_app, t_stays = W(23, "app"), W(23, "stays")
    t_sev = W(24, "several")
    t_phone, t_pin, t_two = W(25, "phone"), W(25, "PIN"), W(25, "two")
    head("WHERE THE MONEY SITS", cx - 1730, cy - 650, t_lay, size=100, align="left")
    appx, appy = cx - 1480, cy - 120
    add(Plate(appx, appy, 420, 260, t_lay, None, "APP", size=150, align="center", sfx=False))
    jxs = cx - 760
    jys = [cy - 430, cy - 120, cy + 190]
    blk = []
    for k, jy_ in enumerate(jys):
        lit_t = t_lay if k == 0 else t_sev + 0.45 + 0.12 * (k - 1)
        add(Jack(jxs, jy_, 40, t_lay, label="BANK", lit_t=lit_t, size=92))
        x0 = cx - 380
        add(LampField(x0, jy_ - 24, 4, 2, 48, t_lay, lit=8, r=16, rgb=CASH))
        blk.append((x0, jy_))
        if k == 0:
            add(Cord((appx + 212, appy - 40), (jxs - 66, jy_), t_lay - 0.4, dur=0.01, sag=90, width=22, rgb=CORD2,
                     plug=100, sfx=False))
        else:
            add(Cord((appx + 212, appy - 40 + 40 * k), (jxs - 66, jy_), t_sev + 0.12 * (k - 1), dur=0.45, sag=90,
                     width=22, rgb=CORD if k == 1 else CORD2, plug=100))
    x0, jy0 = blk[0]
    add(Loop(x0 - 46, jy0 - 70, x0 + 3 * 48 + 46, jy0 + 70, t_stays, radii=(30, 30, 30, 30), width=10, dur=0.4))
    add(LitTxt("THE MONEY STAYS HERE", x0 - 30, cy - 545, 96, t_lay, t_stays, align="left", track=0.05))
    for k in (1, 2):
        xk, yk = blk[k]
        add(Loop(xk - 46, yk - 70, xk + 3 * 48 + 46, yk + 70, t_sev + 0.5 + 0.12 * (k - 1), radii=(30, 30, 30, 30),
                 width=8, dur=0.35, rgb=I.CHROME))
    add(LitTxt("THE APP HOLDS NO MONEY", cx - 1730, cy + 380, 100, t_lay, t_app, align="left", track=0.05))
    add(LitTxt("ONE APP, MANY ACCOUNTS", cx - 1730, cy + 480, 100, t_lay, t_sev + 0.2, align="left", track=0.05))
    note('"' + F.IMF_FUNDS.upper() + '"', cx - 1730, cy + 590, t_lay, align="left")
    note("IMF · 25 JUN 2025  ·  PIB · 24 MAR 2025", cx - 1730, cy + 680, t_lay, align="left")
    # right: two factors (a chrome divider between the two halves)
    add(Rule((cx + 250, cy - 600), (cx + 250, cy + 420), t_lay, dur=0.01, width=6, rgb=I.CHROME_DK))
    add(LitTxt("TWO FACTORS", cx + 1010, cy - 640, 120, t_lay, t_two, track=0.05))
    add(PhoneOutline(cx + 640, cy - 50, 440, 800, t_lay, lit_t=t_phone))
    add(LitTxt("1 · THE PHONE", cx + 640, cy + 480, 100, t_lay, t_phone, track=0.05))
    add(PinPad(cx + 1380, cy + 70, 145, t_lay, lit_t=t_pin, dots=4, dot_dt=0.1))
    add(LitTxt("2 · THE PIN", cx + 1380, cy + 480, 100, t_lay, t_pin, track=0.05))
    note(F.RECREATION + " · A GENERIC PHONE AND PIN PAD", cx + 1010, cy + 590, t_lay)
    note(F.SRC_PIB26, cx + 1010, cy + 680, t_lay)
    frame(L(23) + 0.45, cx, cy, zoom=Z, strength=0.3, light=(cx - 950, cy - 150))
    frame(t_stays + 0.25, cx - 4, cy + 2, zoom=Z * 1.01, rot=-0.03, strength=0.28, light=(cx - 700, cy - 300))
    frame(t_sev + 0.35, cx - 8, cy + 2, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(cx - 900, cy))
    frame(t_phone + 0.15, cx - 10, cy + 4, zoom=Z * 1.02, rot=0.02, strength=0.28, light=(cx + 700, cy - 50))
    frame(t_pin + 0.25, cx - 12, cy + 4, zoom=Z * 1.024, rot=0.04, strength=0.28, light=(cx + 1100, cy))
    frame(E(25) - 0.15, cx - 14, cy + 6, zoom=Z * 1.027, rot=0.05, strength=0.28, light=(cx + 1000, cy - 100))

    # ================================================================ D  QR, IMPS, India Stack, the face check: lines 26-29
    dx, dy = ctx.st(2, 3)
    t_lay = L(26) - 0.6
    t_scan = W(26, "scan")
    t_imps = W(27, "I-M-P-S")
    t_layer, t_stack, t_ident, t_paym, t_data = (W(28, "layer"), W(28, "India Stack"), W(28, "identity"),
                                                 W(28, "payments"), W(28, "data"))
    t_face, t_pin2 = W(29, "face"), W(29, "PIN")
    # top-left: the QR sticker
    add(QRSticker(dx - 1440, dy - 380, 600, t_lay, lit_t=t_scan))
    add(LitTxt("SCAN TO PAY", dx - 1050, dy - 480, 130, t_lay, t_scan, align="left", track=0.05))
    note("EXAMPLE · NOT A REAL CODE", dx - 1050, dy - 370, t_lay, align="left")
    note(F.RECREATION, dx - 1050, dy - 280, t_lay, align="left")
    note("QR PAYMENTS: PIB, MAR 2025", dx - 1050, dy - 190, t_lay, align="left")
    # top-right: the rails underneath (1E's clock, small) and the layers UPI over IMPS
    add(Dial24(dx + 320, dy - 400, 205, t_lay, hand=lambda t: (t * 3.0) % 24.0))
    add(Txt("IMPS", dx + 320, dy - 85, 110, t_lay, rgb=INK, track=0.05))
    add(Plate(dx + 1200, dy - 530, 860, 170, t_lay, None, "UPI", size=120, style="green", align="center", sfx=False))
    add(Plate(dx + 1200, dy - 340, 1080, 170, t_lay, t_imps, "IMPS", size=120, align="center"))
    add(LitTxt("BUILT OVER IMPS", dx + 660, dy - 165, 104, t_lay, t_imps, align="left", track=0.05))
    note("IMF FINTECH NOTE · 25 JUN 2025", dx + 660, dy - 75, t_lay, align="left")
    # bottom-left: India Stack, three layers
    add(LitTxt("INDIA STACK", dx - 1730, dy + 175, 140, t_lay, t_stack, align="left", track=0.04))
    note("IMF WP 23/78 · 31 MAR 2023", dx - 1730 + tw("INDIA STACK", 140) + 60, dy + 175, t_lay, align="left")
    sy = {"DATA": dy + 300, "PAYMENTS": dy + 460, "IDENTITY": dy + 620}
    lt = {"IDENTITY": t_ident, "PAYMENTS": t_layer, "DATA": t_data}
    for (lay, ex_) in F.STACK:
        add(Strip(dx - 1730, sy[lay], 1700, 140, t_lay, lt[lay], f"{lay}  ·  {ex_}", size=100))
    add(Loop(dx - 1760, sy["PAYMENTS"] - 92, dx - 1730 + 1730, sy["PAYMENTS"] + 92, t_layer + 0.1, radii=(24,) * 4,
             width=10, dur=0.4))
    # bottom-right: a face outline locks on, then the PIN
    add(LitTxt("FACE AUTHENTICATION · " + F.FACE_YEAR, dx + 150, dy + 130, 100, t_lay, t_face, align="left", track=0.05))
    add(FaceOutline(dx + 430, dy + 440, 560, t_lay, lit_t=t_face))
    add(Arrow((dx + 760, dy + 440), (dx + 1050, dy + 440), t_face + 0.5, dur=0.35, width=12, head=48, rgb=LAMP))
    add(LitTxt("SETTING THE PIN", dx + 1400, dy + 300, 100, t_lay, t_pin2 - 0.1, track=0.05))
    add(PinPad(dx + 1400, dy + 440, 150, t_lay, lit_t=t_pin2 - 0.1, dots=4, dot_dt=0.08, keys=False))
    note("PIB · 24 AUG 2026", dx + 1400, dy + 600, t_lay)
    note("AN OUTLINE, NOT A PERSON", dx + 860, dy + 690, t_lay, align="left")
    frame(L(26) + 0.45, dx, dy, zoom=Z, strength=0.32, light=(dx - 1150, dy - 380))
    frame(t_scan + 0.3, dx - 4, dy + 2, zoom=Z * 1.008, rot=-0.03, strength=0.32, light=(dx - 1150, dy - 380))
    frame(t_imps + 0.2, dx - 7, dy + 2, zoom=Z * 1.012, rot=-0.01, strength=0.32, light=(dx + 800, dy - 380))
    frame(t_layer + 0.2, dx - 9, dy + 3, zoom=Z * 1.016, rot=0.01, strength=0.32, light=(dx - 900, dy + 430))
    frame(t_data + 0.2, dx - 11, dy + 4, zoom=Z * 1.02, rot=0.02, strength=0.32, light=(dx - 900, dy + 430))
    frame(t_face + 0.25, dx - 13, dy + 5, zoom=Z * 1.024, rot=0.04, strength=0.32, light=(dx + 850, dy + 430))
    frame(E(29) - 0.15, dx - 15, dy + 6, zoom=Z * 1.027, rot=0.05, strength=0.32, light=(dx + 1000, dy + 430))

    # ================================================================ E  the launch: lines 30-32
    ex, ey = ctx.st(2, 4)
    t_lay = L(30) - 0.6
    t_11, t_21 = W(30, "eleventh"), W(30, "twenty-one")
    t_25 = W(31, "twenty-fifth")
    t_first, t_90, t_paym2 = W(32, "first"), W(32, "ninety"), W(32, "payments")
    head("THE LAUNCH  ·  2016", ex - 1730, ey - 650, t_lay, size=100, align="left")
    add(Strip(ex - 1730, ey - 470, 1650, 170, t_lay, t_11, F.PILOT_STRIP, size=104, pre="PILOT"))
    for k in range(21):
        c_, r_ = k % 7, k // 7
        add(Jack(ex - 1620 + c_ * 150, ey - 175 + r_ * 190, 30, t_lay, lit_t=t_21 + 0.022 * k))
    Land(ex - 480, ey + 90, 280, F.PILOT_BANKS, t_21, fmt=lambda v: F.BANKS_S, align="left", rgb=LAMP, spin_from=t_lay)
    add(LitTxt("BANKS", ex - 480, ey + 210, 110, t_lay, t_21, align="left", track=0.05))
    note("ONE JACK = ONE BANK", ex - 1730, ey + 330, t_lay, align="left")
    add(Strip(ex - 1730, ey + 470, 1650, 170, t_lay, t_25, F.PUBLIC_STRIP, size=104, pre="PUBLIC"))
    note("PILOT: PIB · 24 AUG 2026 · NEWS ON AIR · 1 MAY 2026", ex - 1730, ey + 640, t_lay, align="left", max_w=1900)
    note("PUBLIC: NPCI, AS REPORTED BY PTI · 25 AUG 2016", ex - 1730, ey + 725, t_lay, align="left", max_w=1900)
    # right: the debut month, ONE LAMP = 10,000 PAYMENTS
    add(LitTxt("THE DEBUT MONTH · AUG 2016", ex + 300, ey - 470, 104, t_lay, t_first, align="left", track=0.05))
    add(LampField(ex + 400, ey - 290, 9, 1, 150, t_lay, r=50,
                  lit=lambda t: F.FIRST_LAMPS * kit.clamp((t - t_90) / 0.35) if t > t_90 else 0.0))
    note("ONE LAMP = 10,000 PAYMENTS", ex + 300, ey - 105, t_lay, align="left")
    Land(ex + 300, ey + 110, 250, F.FIRST_MONTH, t_90, fmt=lambda v: F.FIRST_MONTH_S, align="left", rgb=LAMP,
         spin_from=t_lay)
    add(LitTxt("PAYMENTS · REPORTED, APPROXIMATE", ex + 300, ey + 220, 96, t_lay, t_90, align="left", track=0.05))
    note("MINISTRY OF FINANCE, AS REPORTED", ex + 300, ey + 315, t_lay, align="left")
    note("BUSINESS TODAY · 24 AUG 2026", ex + 300, ey + 405, t_lay, align="left")
    add(Plate(ex + 1030, ey + 560, 1450, 180, t_lay, t_paym2 + 0.15, F.FIRST_SECS_S, size=110, align="center",
              pre="≈ ? SECONDS OF UPI TODAY"))
    note("AT NOV 2026'S AVERAGE RATE", ex + 300, ey + 735, t_lay, align="left")
    frame(L(30) + 0.45, ex, ey, zoom=Z, strength=0.3, light=(ex - 900, ey - 300))
    frame(t_11 + 0.3, ex - 4, ey + 2, zoom=Z * 1.008, rot=-0.03, strength=0.3, light=(ex - 900, ey - 200))
    frame(t_21 + 0.3, ex - 7, ey + 2, zoom=Z * 1.013, rot=-0.01, strength=0.28, light=(ex - 800, ey))
    frame(t_25 + 0.3, ex - 9, ey + 3, zoom=Z * 1.017, rot=0.01, strength=0.28, light=(ex - 900, ey + 450))
    frame(t_90 + 0.3, ex - 11, ey + 4, zoom=Z * 1.021, rot=0.03, strength=0.28, light=(ex + 950, ey - 100))
    frame(E(32) + 0.25, ex - 14, ey + 6, zoom=Z * 1.026, rot=0.05, strength=0.28, light=(ex + 1000, ey + 300))
    # (holds through line 32's 0.98 s beat so ≈ 9 SECONDS is read; 2F is in the same chapter)

    # ================================================================ F  11 days, cheap data, 8 Nov: lines 33-35
    fx, fy = ctx.st(2, 5)
    t_lay = L(33) - 0.8
    t_eleven, t_days, t_fifth, t_jio = W(33, "Eleven"), W(33, "days"), W(33, "fifth"), W(33, "Jio")
    t_cost, t_90b = W(34, "cost"), W(34, "ninety")
    t_8 = W(35, "eighth")
    x_t0 = fx - 1600
    pitch = 272.0
    cal = add(DayTiles(x_t0, fy - 390, pitch, 232, 190, t_lay, F.CAL_DAYS, months=[(0, "AUG 2016"), (7, "SEP 2016")],
                       run=(1, 11, t_eleven + 0.05, t_days + 0.5), hi=[(0, t_lay), (11, t_fifth)]))
    add(Bracket(x_t0, x_t0 + 11 * pitch, fy - 225, t_days, tick=-40, dur=0.45, width=12))
    Land(x_t0 + 5.5 * pitch, fy - 70, 170, F.JIO_DAYS.days, t_days + 0.1, fmt=lambda v: F.JIO_DAYS_S, rgb=LAMP,
         spin_from=t_lay)
    add(Txt("UPI LIVE", x_t0 - 116, fy - 70, 96, t_lay, rgb=INK, align="left", track=0.05))
    note("NPCI · 25 AUG 2016", x_t0 - 116, fy + 20, t_lay, align="left")
    add(LitTxt("JIO SERVICES BEGIN", x_t0 + 11 * pitch + 116, fy - 70, 96, t_lay, t_jio, align="right", track=0.05))
    note("RIL MEDIA RELEASE · 2 SEP 2016", x_t0 + 11 * pitch + 116, fy + 20, t_lay, align="right")
    # bottom-left: the cost of mobile data, ten lamps -> one
    add(LitTxt("MOBILE DATA COST", fx - 1716, fy + 190, 110, t_lay, t_cost, align="left", track=0.05))
    add(LampField(fx - 1660, fy + 320, 10, 1, 110, t_lay, r=40, rgb=CASH,
                  lit=lambda t: F.DATA_BEFORE if t < t_90b else F.DATA_AFTER))
    Land(fx - 520, fy + 395, 230, -F.DATA_COST_FALL_2016 * 100, t_90b, fmt=lambda v: F.DATA_FALL_NEG_S, align="left",
         rgb=LAMP, spin_from=t_lay)
    add(LitTxt("IMF: AFTER A NEW OPERATOR ARRIVED, 2016", fx - 1716, fy + 490, 96, t_lay, t_90b, align="left", track=0.05))
    note("ONE LAMP = A TENTH OF THE EARLIER COST", fx - 1716, fy + 585, t_lay, align="left")
    note(F.SRC_IMF23, fx - 1716, fy + 675, t_lay, align="left")
    # bottom-right: the open loop
    pl8 = add(Plate(fx + 1010, fy + 420, 1200, 360, t_lay, t_8, F.DEMON_S, size=250, align="center", pre="?"))
    pl8.sfx = True
    add(Ping(fx + 1010, fy + 420, t_8 + 0.05, r=300))
    add(Arrow((fx - 1430, fy + 770), (fx - 1860, fy + 770), t_8 + 0.35, dur=0.4, width=16, head=60, rgb=LAMP))
    frame(L(33) + 0.3, fx, fy, zoom=Z, strength=0.3, light=(fx - 100, fy - 380))
    frame(t_fifth + 0.2, fx - 4, fy + 2, zoom=Z * 1.008, rot=-0.03, strength=0.3, light=(fx + 500, fy - 330))
    frame(t_cost + 0.1, fx - 7, fy + 2, zoom=Z * 1.013, rot=-0.01, strength=0.28, light=(fx - 1000, fy + 380))
    frame(t_90b + 0.35, fx - 9, fy + 3, zoom=Z * 1.017, rot=0.01, strength=0.28, light=(fx - 900, fy + 400))
    frame(t_8 + 0.2, fx - 11, fy + 4, zoom=Z * 1.021, rot=0.03, strength=0.3, light=(fx + 1000, fy + 380))
    frame(E(35) - 0.15, fx - 14, fy + 5, zoom=Z * 1.025, rot=0.05, strength=0.32, light=(fx + 900, fy + 380))
