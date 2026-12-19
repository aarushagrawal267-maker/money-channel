"""Chapter 5  THE IMAC + THE BORING FIX  (lines 46-58).  Entry 5 of the ledger (y = 12000); read LEFT -> RIGHT.

Stations (ctx.st(5, k), k = 0..5, left to right):
    A k=0  lines 46-47  the reveal: a plain sheet of paper lies over a photo (it is already there in the margin label's hold);
                        MAY 6, 1998 on "May"; on "unveiled" the sheet slides away and the iMac is there (P06, the 1998 model,
                        a museum photo), ALL-IN-ONE on its word; a price tag hangs from it, $1,299 ("?" until "twelve");
                        line 47: an AUGUST 1998 calendar page (one square = one day; Aug 1 was a Saturday) drops in and the 15th
                        is ringed in red on "fifteenth": ON SALE
    B k=1  lines 48-49  line 48 a closer shot of the team: the iMac's translucent shell (P05, the 1998 model on display) and
                        two index cards: Jony Ive (head of industrial design, at Apple since 1992; THE IMAC'S LOOK on "look"),
                        Jon Rubinstein (Apple's hardware chief, ex-NeXT; THE IMAC'S HARDWARE on "hardware"); line 49 pulls back:
                        one bar = all Macs shipped JUL–SEPT 1998, its first 33 % inks black: 278,000 IMACS on "two hundred",
                        33% on "third"
    C k=2  lines 50-51  the quarterly bottom line written in the ledger: eight cells, fiscal 1997's four quarters in red ink
                        (120) (708) (56) (161) on "four losing quarters", fiscal 1998's in black 47 55 101 106 on "every
                        quarter"; line 51: IMAC ON SALE under the last cell, a red pencil ring round the first three black
                        cells on "before": $203M WITHOUT THE IMAC; COST CUTS on "Cost", POWER MACS on "Power"
    D k=3  lines 52-53  THE TWIST. A close-up on chapter 1's red "?" box (THE BORING FIX · 2× MICROSOFT'S $150M): on
                        "inventory" the "?" lifts and the box becomes a shelf of unsold goods: computers on "computers", parts
                        on "parts"; line 53 pulls back: INVENTORY on one scale (4.4 px per $1M, the scale of entry 2's NeXT bar):
                        SEPT 1997 $437M on "four hundred", it shrinks to $78M (SEPT 1998) on "seventy-eight" leaving a dashed
                        ghost; the DAYS motif: 31 day squares on "thirty-one" shrink to 6 on "six" (the squares and the bar
                        shrink alike); then the ghost fills black and the $359M lifts out and RIDES WITH THE CAMERA into E
    E k=4  lines 54-55  the block lands on "released": CASH FREED, $359M; Microsoft's $150M block (chapter 3) under it on one
                        scale; on "twice" the $359M bar is ruled at every $150M and two more $150M outlines line up beside
                        Microsoft's: 2.4× ($359M ÷ $150M), the answer to chapter 1's "?"; line 55 pulls back: BEHIND THE FIX:
                        the small grid (FEWER PRODUCTS) and Tim Cook (P09 cropped, A LATER PHOTO; a card WORLDWIDE OPERATIONS,
                        FROM COMPAQ, JOINED MARCH 1998, his name on "Tim")
    F k=5  lines 56-58  FISCAL 1998: +$309M NET PROFIT on "three hundred"; Apple's cash SEPT 1997 $1.46B -> SEPT 1998 $2.30B
                        on one scale; a black stamp ALIVE on "alive"; line 57 pulls back: net sales 1997 -> 1998 shrinking
                        (the lost part hatched red), STILL SHRINKING on "shrinking"; line 58: the NeXT card again (bought Feb
                        1997; its software, NEXTSTEP) and a red pencil arrow out to the money column (the turn inks 309 FISCAL
                        1998)
Every number comes from ctx.F (facts.py) and lands at once. Nothing here is added after E(58) + 0.4.
"""
import kit
from kit import Tag, Txt
from engine import PenMark, Print, Stamp, ease_in_out

from items import (INK, MUTE, PAPER, PENCIL, RED, Arrow, Block, Bracket, CalendarPage, Cartons, Cover, CropPrint, DayCells,
                   Grid2x2, Hatch, InkFig, NameCard, PriceTag, Rule, Shift, Veil)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    M = lambda v: f"${abs(v) / 1e6:,.0f}M"                                              # noqa: E731
    B = lambda v: f"${v / 1e9:.2f}B"                                                    # noqa: E731
    slot = lambda x, y, w, h, t, t_out=None: add(Block(x - w / 2, y - h / 2, x + w / 2, y + h / 2, t, rgb=PENCIL,  # noqa: E731
                                                       dash=(30, 24), width=7, radius=8, z=5, t_out=t_out))
    D = lambda d: f"{d.strftime('%b').upper()} {d.day}, {d.year}"                      # noqa: E731  (MAY 6, 1998)
    assert D(F.IMAC_UNVEILED) == "MAY 6, 1998" and D(F.IMAC_ON_SALE) == "AUG 15, 1998"

    # ================================================================ A  the iMac, unveiled: lines 46-47
    ax, ay = ctx.st(5, 0)
    t_may, t_unv, t_imc, t_aio, t_12 = W(46, "May"), W(46, "unveiled"), W(46, "iMac"), W(46, "all-in-one"), W(46, "twelve")
    t_aug, t_15 = W(47, "August"), W(47, "fifteenth")
    px_, py_, pw_ = ax - 1150, ay + 10, 1260
    ph = add(Print("P06", px_, py_, pw_, rot=-1.0, t_in=L(46) - 0.95, pin=False, border=0.025, sfx=False))
    _, phh = ph.size_from(doc.meta)
    # the reveal: a plain sheet lies over the photo (whole in the margin label's hold) and slides away on "unveiled"
    add(Cover(px_, py_, pw_ + 100, phh + 100, L(46) - 0.95, t_unv - 0.05, vec=(-420, 1900), dur=0.75, rot=-1.0))
    note("THE IMAC, 1998 MODEL  ·  A MUSEUM PHOTO", px_, py_ + phh / 2 + 115, t_imc, max_w=1250)
    add(Tag("ALL-IN-ONE", px_ + 60, py_ + phh / 2 - 190, 105, t_aio - 0.05, rgb=INK, rot=-1.0))
    rx = ax + 880
    add(Txt(D(F.IMAC_UNVEILED), rx, ay - 580, 210, t_may - 0.05))
    add(PriceTag(rx + 20, ay - 300, 920, 360, t_imc + 0.15, f"${F.IMAC_PRICE:,}", t_num=t_12,
                 sub="APPLE PRESS RELEASE  ·  " + D(F.IMAC_UNVEILED), rot=-4, string_to=(px_ + pw_ / 2 - 40, ay - 330)))
    cx_, cy_ = ax + 1090, ay + 370
    t_cal = E(46) - 0.3                                             # the month page lands as line 46 ends
    slot(cx_, cy_, 1300, 820, L(46) + 0.5, t_out=t_cal + 0.05)
    cal = add(CalendarPage(cx_, cy_, 1300, 820, t_cal, title="AUGUST 1998", days=31, first=F.AUG_1998_FIRST,
                           ring=(F.IMAC_ON_SALE.day, t_15 + 0.05), rot=0.8))
    lx, ly = cal.day_xy(31)
    add(Tag("ON SALE: SAT, " + D(F.IMAC_ON_SALE)[:6], lx + 125, ly - 60, 90, W(47, "sale") - 0.05, rgb=INK, align="left", rot=0.8))
    frame(L(46) + 0.5, ax - 60, ay, SW, SH, zoom=Z, rot=-0.2, strength=0.2, light=(rx, ay - 500), radius=2600)
    frame(t_unv + 0.35, ax - 70, ay + 5, SW, SH, zoom=Z * 1.015, rot=-0.15, strength=0.2, light=(px_, ay), radius=2400)
    frame(t_aio + 0.3, ax - 60, ay + 10, SW, SH, zoom=Z * 1.025, rot=-0.1, strength=0.2, light=(px_, ay + 200), radius=2400)
    frame(t_12 + 0.3, ax - 40, ay + 10, SW, SH, zoom=Z * 1.035, rot=0.0, strength=0.2, light=(rx, ay - 250), radius=2400)
    frame(t_15 + 0.25, ax - 30, ay + 20, SW, SH, zoom=Z * 1.045, rot=0.1, strength=0.2, light=(rx, ay + 400), radius=2400)
    frame(E(47) - 0.2, ax - 25, ay + 20, SW, SH, zoom=Z * 1.05, rot=0.15, strength=0.2, light=(rx, ay + 400), radius=2400)

    # ================================================================ B  the team; a third of the Macs: lines 48-49
    bx, by = ctx.st(5, 1)
    t_tm, t_jny, t_look, t_jon, t_hw = W(48, "team"), W(48, "Jony"), W(48, "look"), W(48, "Jon "), W(48, "hardware")
    t_two, t_3rd, t_all = W(49, "two"), W(49, "third"), W(49, "all the")
    add(Print("P05", bx - 1170, by - 330, 920, rot=1.2, t_in=L(48) - 0.6, pin=False, border=0.025))
    note("THE IMAC, 1998 MODEL, ON DISPLAY", bx - 1170, by + 85, L(48) - 0.4, max_w=900)
    head("THE TEAM", bx - 280, by - 705, t_tm - 0.1, align="left", size=105)
    slot(bx + 170, by - 320, 900, 700, L(48) - 0.4, t_out=t_jny - 0.2)
    slot(bx + 1230, by - 320, 900, 700, L(48) - 0.35, t_out=t_jon - 0.2)
    ive = add(NameCard(bx + 170, by - 320, 900, 700, t_jny - 0.15, kicker="HEAD OF INDUSTRIAL DESIGN", name="Jony Ive", t_name=t_jny,
                 name_size=170, lines=[(f"AT APPLE SINCE {F.IVE_JOINED}", W(48, "led")), ("THE IMAC'S LOOK", t_look - 0.05)],
                 line_size=100, rot=-0.7, bar=INK))
    rub = add(NameCard(bx + 1230, by - 320, 900, 700, t_jon - 0.15, kicker="APPLE'S HARDWARE CHIEF", name="Jon Rubinstein", t_name=t_jon,
                 name_size=170, lines=[("ex-NeXT", t_jon + 0.3, INK, "serif"), ("THE IMAC'S HARDWARE", t_hw - 0.05)],
                 line_size=100, rot=0.6, bar=INK))
    assert min(ive.spare(res), rub.spare(res)) >= 0.06, (ive.spare(res), rub.spare(res))
    note("IVE: CNN / MACWORLD, JUN 27, 2019  ·  RUBINSTEIN: " + F.SRC_K98 + " (OFFICERS)", bx + 700, by + 105, t_jon + 0.4,
         max_w=1900)
    # line 49: all the Macs shipped in the iMac's first quarter on sale, one bar; the iMacs are its first third
    X0, X1, b0, b1 = bx - 1700, bx + 1700, by + 380, by + 560
    xs = X0 + (X1 - X0) * F.IMAC_SHARE_Q4_98
    add(Block(X0, b0, X1, b1, L(49) - 0.4, rgb=PENCIL, dash=(34, 26), width=8, radius=6, z=5))
    add(Txt(f"ALL MACS SHIPPED  ·  {F.FQ[3]} 1998", X1, by + 330, 95, L(49) - 0.3, rgb=MUTE, align="right", track=0.08))
    add(Block(X0, b0, xs, b1, t_two - 0.15, dur=0.5, rgb=INK, radius=6, sfx=True))
    add(Block(xs + 8, b0, X1, b1, t_all - 0.1, dur=0.5, rgb=PENCIL, radius=6, alpha=0.35))
    add(Land(X0, by + 330, 150, F.IMAC_Q4_98, t_two, fmt=lambda v: f"{v:,.0f} IMACS", align="left", hit=0.25))
    add(Land((X0 + xs) / 2, b1 - 45, 130, F.IMAC_SHARE_Q4_98 * 100, t_3rd, fmt=lambda v: f"{v:.0f}%", rgb=PAPER, z=72))
    note(F.SRC_K98, bx, by + 690, L(49) + 0.3, max_w=2000)
    frame(L(48) + 0.45, bx - 5, by - 300, 3600, 1000, zoom=0.97, rot=0.2, strength=0.2, light=(bx - 1170, by - 330), radius=2300)
    frame(t_jny + 0.35, bx - 3, by - 300, 3600, 1000, zoom=0.98, rot=0.1, strength=0.2, light=(bx + 170, by - 330), radius=2200)
    frame(t_jon + 0.35, bx + 0, by - 300, 3600, 1000, zoom=0.99, rot=0.0, strength=0.2, light=(bx + 1230, by - 330), radius=2200)
    frame(E(48) - 0.2, bx + 0, by - 295, 3600, 1000, zoom=0.995, rot=-0.1, strength=0.2, light=(bx + 900, by - 250), radius=2400)
    frame(L(49) + 0.45, bx - 20, by + 0, SW, SH, zoom=Z, rot=-0.2, strength=0.2, light=(bx - 900, by + 400), radius=2600)
    frame(t_3rd + 0.2, bx - 15, by + 4, SW, SH, zoom=Z * 1.015, rot=-0.1, strength=0.2, light=(bx - 1100, by + 450), radius=2500)
    frame(E(49) - 0.2, bx - 10, by + 6, SW, SH, zoom=Z * 1.025, rot=0.0, strength=0.2, light=(bx, by + 450), radius=2700)

    # ================================================================ C  the quarterly bottom line: lines 50-51
    cx, cy = ctx.st(5, 2)
    t_4, t_evr = W(50, "four"), W(50, "every")
    t_bef, t_shp, t_cst, t_pow = W(51, "before"), W(51, "shipped"), W(51, "Cost"), W(51, "Power")
    head("NET INCOME BY QUARTER, $ MILLIONS", cx - 1660, cy - 650, L(50) - 0.4, align="left", size=110)
    qx = [cx - 1470 + 400 * k for k in range(4)] + [cx + 270 + 400 * k for k in range(4)]
    quarters = [(v, 1997) for v in F.Q_1997] + [(v, 1998) for v in F.Q_1998]
    for g, (yr, t_) in enumerate(((1997, L(50) - 0.3), (1998, L(50) - 0.25))):
        x0, x1 = qx[4 * g] - 190, qx[4 * g + 3] + 190
        add(Txt(f"FISCAL {yr}", (x0 + x1) / 2, cy - 445, 110, t_, track=0.1))
        add(Bracket(x0, x1, cy - 400, t_ + 0.1, tick=40, width=9, rgb=INK, sfx=False))
    for k, ((v, yr), x) in enumerate(zip(quarters, qx)):
        add(Txt(F.FQ[k % 4], x, cy - 250, 84, L(50) - 0.2, rgb=MUTE, track=0.06))
        add(Block(x - 185, cy - 190, x + 185, cy + 120, L(50) - 0.35 + 0.03 * k, rgb=PENCIL, dash=(26, 20), width=7, radius=6, z=5))
        t_ = (t_4 - 0.1 + 0.16 * k) if yr == 1997 else (t_evr - 0.1 + 0.16 * (k - 4))
        add(InkFig(F.ledger(v), x, cy + 45, 165, t_, rgb=RED if v < 0 else INK, align="center", dur=0.35, sfx=(k in (0, 4))))
    assert F.Q_1998[0] == F.BOTTOM_LINE[4][0]                       # the first black cell is chapter 4's bottom line (47)
    # line 51: the iMac's quarter, and the three profitable quarters before it
    x8 = qx[7]
    add(Arrow((x8, cy + 400), (x8, cy + 150), t_shp - 0.25, dur=0.3, width=12, head=55, rgb=INK))
    add(Tag("IMAC ON SALE", x8, cy + 420, 86, t_shp - 0.15, rgb=INK))
    rx0, rx1 = qx[4] - 210, qx[6] + 210
    add(PenMark("ellipse", (rx0 + rx1) / 2, cy - 60, rx1 - rx0 + 60, 520, t_in=t_bef - 0.05, dur=0.55, width=15, seed=51, rgb=RED))
    add(Txt(f"{M(sum(F.Q_1998[:3]))} WITHOUT THE IMAC", rx0, cy + 335, 115, t_bef + 0.35, align="left"))
    add(Tag("COST CUTS", rx0 + 20, cy + 420, 96, t_cst - 0.05, rgb=INK, align="left"))
    add(Tag("POWER MACS", rx0 + 540, cy + 420, 96, t_pow - 0.05, rgb=INK, align="left"))
    note(f"{F.SRC_K97}  ·  {F.SRC_K98}  ·  {F.FY_NOTE}", cx - 1660, cy + 720, L(50) + 0.4, align="left", max_w=3300)
    frame(L(50) + 0.45, cx - 30, cy, SW, SH, zoom=Z, rot=0.2, strength=0.2, light=(cx - 870, cy - 100), radius=2500)
    frame(t_4 + 0.4, cx - 25, cy, SW, SH, zoom=Z * 1.015, rot=0.1, strength=0.2, light=(cx - 870, cy - 50), radius=2400)
    frame(t_evr + 0.5, cx - 15, cy + 10, SW, SH, zoom=Z * 1.025, rot=0.0, strength=0.2, light=(cx + 870, cy - 50), radius=2400)
    frame(t_bef + 0.3, cx + 0, cy + 15, SW, SH, zoom=Z * 1.04, rot=-0.1, strength=0.2, light=(cx + 670, cy + 100), radius=2400)
    frame(E(51) - 0.2, cx + 10, cy + 20, SW, SH, zoom=Z * 1.05, rot=-0.2, strength=0.2, light=(cx + 700, cy + 250), radius=2500)

    # ================================================================ D  the boring fix, revealed: lines 52-53
    dx, dy = ctx.st(5, 3)
    t_gl, t_inv, t_cmp, t_prt = W(52, "glamorous"), W(52, "inventory"), W(52, "computers"), W(52, "parts")
    t_437, t_78, t_31, t_6 = W(53, "four"), W(53, "seventy"), W(53, "thirty-one"), W(53, "six")
    tx_, ty_, tw_, th_ = dx - 1150, dy - 120, 1150, 820          # chapter 1's "?" box, bigger
    add(Block(tx_ - tw_ / 2, ty_ - th_ / 2, tx_ + tw_ / 2, ty_ + th_ / 2, L(52) - 0.6, rgb=RED, dash=(40, 28), width=14, radius=8))
    add(Txt("?", tx_, ty_ + 190, 560, L(52) - 0.5, rgb=RED, t_out=t_inv - 0.2))
    add(Txt("THE BORING FIX", tx_, dy + 400, 130, L(52) - 0.45, track=0.08))
    add(Txt(f"2× MICROSOFT'S {M(F.MSFT)}", tx_, dy + 495, 100, L(52) - 0.4, rgb=RED, track=0.04))
    add(Tag("INVENTORY", tx_, ty_ - 370, 115, t_inv - 0.05, rgb=INK))
    sl, sr, s1, s2 = tx_ - 470, tx_ + 470, ty_ + 30, ty_ + 270  # the shelf: two boards and two uprights
    for k, (a_, b_) in enumerate((((sl, ty_ - 250), (sl, s2 + 20)), ((sr, ty_ - 250), (sr, s2 + 20)))):
        add(Rule(a_, b_, t_inv + 0.05 + 0.05 * k, dur=0.35, width=14, rgb=INK))
    for k, yy in enumerate((s1, s2)):
        add(Rule((sl - 30, yy), (sr + 30, yy), t_inv + 0.15 + 0.1 * k, dur=0.4, width=16, rgb=INK, sfx=(k == 0)))
    add(Cartons([dict(x=tx_ - 290 + 290 * k, y=s1 - 115, w=260, h=210, rot=(-2, 1.5, -1)[k], t=t_cmp - 0.15 + 0.1 * k, glyph="screen")
                 for k in range(3)]))
    add(Cartons([dict(x=tx_ - 350 + 175 * k, y=s2 - 80, w=150, h=140, rot=(2, -3, 1, -2, 3)[k], t=t_prt - 0.15 + 0.06 * k, glyph="part")
                 for k in range(5)], sfx=False))
    add(Txt("COMPUTERS", tx_, s1 + 85, 84, t_cmp + 0.1, rgb=MUTE, track=0.1))
    add(Txt("PARTS", tx_, s2 + 85, 84, t_prt + 0.1, rgb=MUTE, track=0.1))
    # line 53: on one scale (4.4 px per $1M, as entry 2's NeXT bar); the items appear only after the close-up
    s = 4.4e-6
    X0 = dx - 330
    r0, r1 = dy - 430, dy - 230
    x78, x437 = X0 + F.INV[1998] * s, X0 + F.INV[1997] * s
    t_r = L(53) - 0.35
    head(f"INVENTORY  ·  ONE SCALE  ·  {F.SRC_K98}", X0, dy - 650, t_r, align="left", size=95, max_w=2050)
    add(Block(X0, r0, x437, r1, t_r + 0.05, rgb=PENCIL, dash=(34, 26), width=8, radius=6, z=5))
    add(Txt("SEPT 1997", X0, r0 - 45, 95, t_r + 0.1, rgb=MUTE, align="left", track=0.08))
    add(Block(X0, r0, x437, r1, t_437 - 0.15, dur=0.5, rgb=INK, radius=6, sfx=True, t_out=t_78 - 0.05))
    add(Land(x437, r0 - 40, 170, F.INV[1997], t_437, fmt=M, align="right", spin_from=t_r + 0.1))
    add(Block(X0, r0, x78, r1, t_78 - 0.06, dur=0.01, rgb=INK, radius=6))
    add(Block(x78 + 10, r0, x437, r1, t_78 + 0.1, rgb=PENCIL, dash=(30, 22), width=9, radius=6, z=6))   # the ghost of what went
    add(Land(X0, r1 + 175, 170, F.INV[1998], t_78, fmt=M, align="left", hit=0.2))
    add(Txt("SEPT 1998", X0 + 360, r1 + 170, 95, t_78 + 0.15, rgb=MUTE, align="left", track=0.08))
    # the days motif: days of supply, one square = one day (31 squares as wide as the bar; they shrink alike)
    # the days motif: days of supply as a month of day squares (7 a row, like a calendar page) that shrinks to 6
    dc, dg = 104, 16
    dyy = dy + 40
    add(DayCells(X0, dyy, F.INV_DAYS[1997], 7, dc, t_r + 0.2, gap=dg, appear=0.0, state="dash", steps=[
        dict(t=t_31 - 0.1, a=0, b=F.INV_DAYS[1997], state="ink", dur=0.5),
        dict(t=t_6 - 0.05, a=F.INV_DAYS[1998], b=F.INV_DAYS[1997], state="dash", dur=0.45, order="rev")], sfx=True))
    lx2 = X0 + 7 * (dc + dg) + 90                                   # the labels, right of the block
    add(Txt("SUPPLY, IN DAYS", lx2, dyy + 60, 95, t_r + 0.2, rgb=MUTE, align="left", track=0.08))
    add(Txt("SEPT 1997", lx2, dyy + 200, 95, t_31, rgb=MUTE, align="left", track=0.08))
    add(Land(lx2 + 400, dyy + 215, 190, F.INV_DAYS[1997], t_31 + 0.05, fmt=lambda v: f"{v:.0f} DAYS", align="left"))
    add(Txt("SEPT 1998", lx2, dyy + 420, 95, t_6, rgb=MUTE, align="left", track=0.08))
    add(Land(lx2 + 400, dyy + 435, 190, F.INV_DAYS[1998], t_6 + 0.05, fmt=lambda v: f"{v:.0f} DAYS", align="left", hit=0.2))
    note("AT FISCAL YEAR-END (LATE SEPTEMBER)  ·  THE SHELF: AN ILLUSTRATION", X0, dy + 740, t_r + 0.3, align="left", max_w=2050)
    # the freed $359M: the ghost fills black and lifts out with the camera into E (it lands there on "released")
    ex, ey = ctx.st(5, 4)
    EX0 = ex - 1700
    t_go = E(53) - 0.3
    freed = Block(x78 + 10, r0, x437, r1, t_go - 0.2, dur=0.2, rgb=INK, radius=6)
    add(Shift(freed, a=(0, 0), b=(EX0 - (x78 + 10), 0), t0=t_go, dur=1.25, ease=ease_in_out))
    # camera: a close-up on the box for line 52, then the pull-back for line 53
    cam(L(52) + 0.45, tx_, dy - 40, 1.25, -0.3, radius=1800, strength=0.2, light=(tx_, ty_))
    cam(t_inv + 0.3, tx_ + 5, dy - 40, 1.265, -0.2, radius=1800, strength=0.2, light=(tx_, ty_ - 100))
    cam(E(52) - 0.15, tx_ + 10, dy - 38, 1.28, -0.1, radius=1800, strength=0.2, light=(tx_, ty_ + 150))
    frame(L(53) + 0.4, dx - 20, dy, SW, SH, zoom=Z, rot=0.0, strength=0.2, light=(dx + 600, dy - 300), radius=2600)
    frame(t_78 + 0.3, dx - 10, dy, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, light=(dx + 500, dy - 250), radius=2500)
    frame(t_6 + 0.05, dx + 0, dy + 10, SW, SH, zoom=Z * 1.03, rot=0.15, strength=0.2, light=(dx + 500, dy + 100), radius=2500)
    frame(E(53) - 0.2, dx + 10, dy + 10, SW, SH, zoom=Z * 1.035, rot=0.2, strength=0.2, light=(dx + 800, dy - 200), radius=2600)

    # ================================================================ E  more than twice Microsoft's money; who did it: 54-55
    t_rel, t_359, t_csh, t_mor, t_twc, t_ms = (W(54, "released"), W(54, "three"), W(54, "cash"), W(54, "More"), W(54, "twice"),
                                                W(54, "Microsoft"))
    head("THE BORING FIX  ·  CASH FREED IN FISCAL 1998", ex - 1750, ey - 650, L(54) - 0.4, align="left", size=110)
    x359 = EX0 + F.INV_CASH_1998 * s
    add(Land(x359, r0 - 40, 160, F.INV_CASH_1998, t_359, fmt=M, align="right", spin_from=L(54) - 0.3, hit=0.3))
    add(Txt("CASH FREED", EX0, r0 - 45, 110, t_csh - 0.1, align="left", track=0.06))
    note(F.SRC_K98 + " (CASH FLOW: LOWER INVENTORIES)  ·  SAME SCALE AS THE INVENTORY BARS", ex - 900, ey + 735, L(55) - 0.2,
         max_w=1650)
    m0, m1 = ey - 90, ey + 100                                      # row 2: Microsoft's $150M, the same scale
    x150 = EX0 + F.MSFT * s
    add(Txt(f"MICROSOFT'S {M(F.MSFT)}  ·  AUG 1997", EX0, m0 - 32, 92, L(54) - 0.2, rgb=MUTE, align="left", track=0.08))
    add(Block(EX0, m0, x150, m1, L(54) - 0.3, rgb=PENCIL, dash=(30, 22), width=8, radius=6, z=5))
    add(Block(EX0, m0, x150, m1, t_mor - 0.1, dur=0.3, rgb=INK, radius=6, sfx=True))
    add(Txt(M(F.MSFT), (EX0 + x150) / 2, m1 - 55, 120, t_mor + 0.05, rgb=PAPER, z=72))
    for k in (1, 2):                                                # on "twice": the $359M ruled at every $150M ...
        xk = EX0 + k * F.MSFT * s
        add(Rule((xk, r0 + 14), (xk, r1 - 14), t_twc - 0.15 + 0.12 * k, dur=0.2, width=14, rgb=PAPER, dash=(22, 16)))
        add(Block(xk + 8, m0, xk + F.MSFT * s, m1, t_twc - 0.1 + 0.12 * k, rgb=INK, dash=(30, 22), width=8, radius=6))   # ... and two more
    ratio = F.INV_CASH_1998 / F.MSFT
    bxc, byc = (EX0 + x359) / 2, ey + 390                           # chapter 1's red "?" box again; it gets its answer
    add(Block(bxc - 420, byc - 225, bxc + 420, byc + 225, L(54) - 0.2, rgb=RED, dash=(40, 28), width=14, radius=8))
    add(Txt("?", bxc, byc + 150, 300, L(54) - 0.1, rgb=RED, t_out=t_twc - 0.2))
    add(Land(bxc, byc + 95, 300, ratio, t_twc + 0.1, fmt=lambda v: f"{v:.1f}×", hit=0.5))
    add(Txt(f"{M(F.INV_CASH_1998)} ÷ {M(F.MSFT)}", bxc, byc + 190, 90, t_ms, rgb=MUTE, track=0.06))
    # line 55: behind the fix (on the right; nothing there until the line, so the line-54 shot cuts nothing)
    t_few, t_ops, t_cpq, t_mar, t_tim = W(55, "Fewer"), W(55, "operations"), W(55, "Compaq"), W(55, "March"), W(55, "Tim")
    rx_ = ex + 330
    head("BEHIND THE FIX", rx_, ey - 650, L(55) - 0.3, align="left", size=105)
    add(Grid2x2(rx_ + 20, ey - 520, 170, 110, t_few - 0.2, t_few - 0.1, dur=0.45, width=10, size=60))
    add(Txt("FEWER PRODUCTS", rx_ + 430, ey - 375, 130, t_few + 0.05, align="left"))
    add(Txt("+", rx_ + 210, ey - 135, 150, W(55, "so did") - 0.05))
    pcx, pcy = rx_ + 260, ey + 235
    add(CropPrint("P09", pcx, pcy, 450, crop=(0.13, 0.45, 0.375, 0.98), rot=-1.2, t_in=t_ops - 0.1, border=0.03))
    note("A LATER PHOTO", pcx, ey + 680, t_ops + 0.1)
    cook = add(NameCard(ex + 1300, pcy - 10, 860, 700, t_ops - 0.05, kicker="WORLDWIDE OPERATIONS", name="Tim Cook",
                        t_name=t_tim - 0.05, name_size=165, lines=[(f"FROM {F.COOK_FROM}", t_cpq - 0.05),
                                                                    (f"JOINED {F.COOK_JOINED}", t_mar - 0.05)],
                        line_size=98, rot=0.8, bar=INK))
    assert cook.spare(res) >= 0.06, cook.spare(res)
    frame(L(54) + 0.45, ex - 720, ey - 60, 2100, 1400, zoom=1.06, rot=-0.2, strength=0.2, light=(ex - 900, ey - 330), radius=2200)
    frame(t_359 + 0.4, ex - 715, ey - 60, 2100, 1400, zoom=1.065, rot=-0.1, strength=0.2, light=(ex - 900, ey - 330), radius=2200)
    frame(t_twc + 0.35, ex - 705, ey - 58, 2100, 1400, zoom=1.075, rot=0.0, strength=0.2, light=(ex - 900, ey + 100), radius=2300)
    frame(E(54) - 0.15, ex - 700, ey - 58, 2100, 1400, zoom=1.08, rot=0.1, strength=0.2, light=(ex - 900, ey + 250), radius=2300)
    frame(L(55) + 0.45, ex + 30, ey, SW, SH, zoom=Z, rot=0.15, strength=0.2, light=(ex + 900, ey - 400), radius=2600)
    frame(t_ops + 0.35, ex + 40, ey + 5, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, light=(ex + 900, ey + 150), radius=2500)
    frame(t_tim + 0.15, ex + 45, ey + 10, SW, SH, zoom=Z * 1.035, rot=0.0, strength=0.2, light=(ex + 1300, ey + 150), radius=2400)
    frame(E(55) - 0.2, ex + 50, ey + 10, SW, SH, zoom=Z * 1.04, rot=-0.05, strength=0.2, light=(ex + 1300, ey + 150), radius=2400)

    # ================================================================ F  the year; still shrinking; NeXT: lines 56-58
    fx, fy = ctx.st(5, 5)
    t_309, t_cash, t_grw, t_23 = W(56, "three"), W(56, "cash"), W(56, "grown"), W(56, "two")
    t_alv, t_but, t_stl, t_shr = W(57, "alive"), W(57, "But"), W(57, "still"), W(57, "shrinking")
    t_sw, t_bgt, t_nxt = W(58, "software"), W(58, "bought"), W(58, "Next")
    head("FISCAL 1998", fx - 1750, fy - 650, L(56) - 0.4, align="left", size=110)
    add(Land(fx - 1750, fy - 270, 380, F.NET[1998], t_309, fmt=lambda v: f"+${v / 1e6:.0f}M", align="left",
             spin_from=L(56) - 0.3, hit=0.4))
    add(Txt("NET PROFIT", fx - 1740, fy - 115, 120, t_309 + 0.2, rgb=MUTE, align="left", track=0.1))
    add(Stamp("ALIVE", fx - 380, fy - 520, size=150, rot=-8, t_in=t_alv - 0.04, rgb=INK))
    kc = 1500 / F.CASH[1998]
    add(Txt("APPLE'S CASH", fx - 1750, fy + 85, 95, L(56) - 0.2, rgb=MUTE, align="left", track=0.08))
    for k, (yr, t_, y0) in enumerate(((1997, t_cash - 0.1, fy + 125), (1998, t_grw - 0.05, fy + 295))):
        x1 = fx - 1750 + F.CASH[yr] * kc
        add(Block(fx - 1750, y0, x1, y0 + 135, L(56) - 0.3 + 0.08 * k, rgb=PENCIL, dash=(30, 22), width=7, radius=5, z=5))
        add(Block(fx - 1750, y0, x1, y0 + 135, t_, dur=0.45 if k == 0 else 0.6, rgb=INK, radius=5, sfx=True))
        add(Txt(f"SEPT {yr}", fx - 1720, y0 + 100, 88, t_ + 0.15, rgb=PAPER, align="left", track=0.06, z=72))
        add(Land(x1 - 30, y0 + 103, 95, F.CASH[yr], t_ + 0.1 if k == 0 else t_23, fmt=B, rgb=PAPER, align="right", z=72))
    note(f"{F.SRC_K98}  ·  CASH, CASH EQUIVALENTS AND SHORT-TERM INVESTMENTS", fx - 1750, fy + 560, t_cash + 0.3, align="left",
         max_w=1650)
    # line 57: net sales, still shrinking (one scale; the lost part hatched red)
    ks = 480 / F.SALES[1997]
    base = fy - 40
    sx = {1997: fx + 250, 1998: fx + 700}
    for yr in (1997, 1998):
        add(Block(sx[yr] - 140, base - F.SALES[1997] * ks, sx[yr] + 140, base, t_alv + 0.3, rgb=PENCIL, dash=(30, 22), width=7,
                  radius=6, z=5))
        add(Txt(str(yr), sx[yr], base + 100, 95, t_alv + 0.35, rgb=MUTE, track=0.06))
    for yr, t_ in ((1997, t_but - 0.2), (1998, t_stl - 0.1)):
        h = F.SALES[yr] * ks
        add(Block(sx[yr] - 140, base - h, sx[yr] + 140, base, t_, dur=0.45, grow="up", rgb=INK, radius=6, sfx=True))
        add(Land(sx[yr], base - h + 110, 88, F.SALES[yr], t_ + 0.25, fmt=B, rgb=PAPER, z=72))
    add(Hatch(sx[1998] - 140, base - F.SALES[1997] * ks, sx[1998] + 140, base - F.SALES[1998] * ks, t_shr - 0.1, dur=0.4,
              grow="down", spacing=30, width=7))
    add(Tag("STILL SHRINKING", (sx[1997] + sx[1998]) / 2, fy - 690, 100, t_shr - 0.05, rgb=RED))
    note("NET SALES, FISCAL YEARS", (sx[1997] + sx[1998]) / 2, base + 190, t_alv + 0.4, max_w=880)
    # line 58: the software bought from NeXT; a red pencil arrow out to the money column
    nx_, ny_ = fx + 470, fy + 470
    slot(nx_, ny_, 900, 560, L(58) - 0.4, t_out=t_sw - 0.3)
    nxt = add(NameCard(nx_, ny_, 900, 560, t_sw - 0.25, kicker="BOUGHT FEB 1997", name="NeXT", t_name=t_nxt - 0.05, name_size=170,
                       lines=[("ITS SOFTWARE: NEXTSTEP", t_sw + 0.1)], line_size=100, rot=-0.8, bar=INK))
    assert nxt.spare(res) >= 0.06, nxt.spare(res)
    add(Arrow((nx_ + 460, ny_), (fx + 2050, ny_), t_bgt - 0.1, dur=0.65, width=16, head=80, rgb=RED, sfx=True))
    # stage 4: as the NeXT card lands, the cash block (line 56's beat) sinks back into the sheet, so the last hold reads as
    # three things: the year's profit (+$309M, ALIVE), sales still shrinking, and the NeXT card with its arrow out
    add(Veil(film, ctx.ledger, fx - 1800, fy + 20, fx - 30, fy + 600, t_sw - 0.35, strength=0.88, dur=0.6))
    frame(L(56) + 0.45, fx - 850, fy - 70, 2000, 1400, zoom=1.06, rot=0.2, strength=0.2, light=(fx - 1200, fy - 350), radius=2200)
    frame(t_309 + 0.4, fx - 845, fy - 70, 2000, 1400, zoom=1.07, rot=0.1, strength=0.2, light=(fx - 1200, fy - 300), radius=2200)
    frame(t_23 + 0.3, fx - 840, fy - 68, 2000, 1400, zoom=1.075, rot=0.0, strength=0.2, light=(fx - 1000, fy + 250), radius=2300)
    frame(t_alv + 0.25, fx - 835, fy - 68, 2000, 1400, zoom=1.08, rot=-0.1, strength=0.2, light=(fx - 700, fy - 400), radius=2300)
    frame(t_but + 0.3, fx - 60, fy - 10, SW, SH, zoom=Z, rot=-0.15, strength=0.2, light=(fx + 475, fy - 250), radius=2500)
    frame(E(57) - 0.1, fx - 50, fy - 10, SW, SH, zoom=Z * 1.01, rot=-0.05, strength=0.2, light=(fx + 475, fy - 250), radius=2500)
    # line 58 (stage 4 re-frame): no push past Z * 1.02, the keys a little higher, so FISCAL 1998 keeps >= 8 % from the top
    # and +$309M >= 8 % from the left while the light moves to the NeXT card and its arrow
    frame(L(58) + 0.4, fx - 40, fy - 20, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.2, light=(fx + 470, fy + 300), radius=2500)
    frame(t_nxt + 0.2, fx - 30, fy - 18, SW, SH, zoom=Z * 1.016, rot=0.12, strength=0.2, light=(fx + 550, fy + 400), radius=2400)
    frame(E(58) + 0.1, fx - 20, fy - 15, SW, SH, zoom=Z * 1.02, rot=0.2, strength=0.2, light=(fx + 800, fy + 450), radius=2500)
