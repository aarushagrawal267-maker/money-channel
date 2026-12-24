"""Chapter 2  II · THE MONTHLY BILL  (lines 21-35).  Row 2 (y = 2,700), travelled RIGHT -> LEFT: stations 2A..2F at
x = 27,000, 21,600 ... 0 (A at the right end, next to J2; the arrow out points LEFT to U2).

The owner's monthly bill is pieced like a quilt strip set: one fabric strip per cost, all on ONE scale (1 world px =
$1), sewn on piece by piece along the bottom of stations A-D (THE BILL row: MORTGAGE, then TAX, INSURANCE, REPAIRS).
Each yearly cost is cut into 12 month-patches (a 3 x 4 block = a year); one patch is lifted out and sewn onto the bill.

Stations (ctx.st(2, k), k = 0..5 in visiting order):
    A k=0  lines 21-23  MORTGAGE: the terracotta mortgage strip sews onto the bill on "mortgage" (PRINCIPAL + INTEREST lit
                        on "principal"); $2,309 A MONTH lands on "two thousand"; right: 360 PAYMENTS as a 30 x 12 grid of
                        chalk stitches, sewn in marigold column by column from "fixed" (EVERY PAYMENT THE SAME); a linen
                        sampler tag (ASSUMPTIONS: NO PMI · 20% DOWN / NO MORTGAGE-INTEREST DEDUCTION) lit on "PMI"
    B k=1  lines 24-26  PROPERTY TAX: on "three" three chalk slots wait on the bill (TAX · INSURANCE · REPAIRS); left: the
                        home as a little quilt of 100 patches (ONE PATCH = 1%); 0.9% lands on "zero" and 0.9 of the last
                        patch turns marigold on "nine" (ATTOM lit on "ATTOM"); $3,797 A YEAR on "year" and the 12 month-
                        patches sew in; $316 A MONTH on "three"; one patch flies onto the bill (+$316)
    C k=2  lines 27-28  HOME INSURANCE: P04 (PHOTO: HOMES IN SNOW (ILLUSTRATIVE)) left; $2,564 A YEAR on "two thousand"
                        (NERDWALLET · EARLY 2026 lit on "NerdWallet's"); 12 month-patches; $214 A MONTH on "two hundred";
                        VARIES WIDELY BY STATE on "states"; one patch flies onto the bill (+$214)
    D k=3  lines 29-30  REPAIRS: the buyer's house block gets a marigold repair patch sewn on (on "repairs"); 1% lands on
                        "one" (ASSUMPTION); $4,219 A YEAR on "every year" (= one patch of 2B's 100); 12 month-patches;
                        $352 A MONTH on "three"; one patch flies onto the bill (+$352); AN ESTIMATE, NOT DATA on "rough",
                        OLDER HOMES: OFTEN MORE on "older"
    E k=4  lines 31-33  THE WHOLE BILL vs THE RENT on one scale: the four pieces (laid out) are stitched into one bar on
                        "Add" and $3,191 lands on "three thousand" (OWNING); the renter's single indigo strip sews in on
                        "Renting" and $2,243 lands on "two thousand"; on "nine" a marigold line at the rent's end, a
                        bracket over the overhang and +$948 A MONTH
    F k=5  lines 34-35  A YEAR OF THE GAP: 12 marigold month-patches of $948 sew in on "year" and $11,376 A YEAR lands on
                        "eleven"; below, the buyer's house (lit on "buyer") and the mortgage strip $2,309; on "Part" its
                        principal sliver glints (twice), is outlined in marigold and a big ? appears; the thread's arrow out
                        to the LEFT on "all"
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Nothing here may be added after
E(35) + 0.4; scene.py adds the turn (U2, J3).
"""
import kit
from kit import Txt
from engine import Print

from items import (ACCENT, ACCENT_DEEP, INDIGO, INK, MUTE, TERRA, TERRA_HI, Arrow, Block, Glint, House, LitTxt, MendPatch,
                   MonthGrid, Patch, Piece, Ping, Ring, Rule, Sampler, StitchGrid, ValueSquare)

BILL_RGB = [TERRA, (136, 60, 40), (204, 120, 84), (154, 98, 68)]      # mortgage, tax, insurance, repairs (one family)
BILL_NAMES = ["MORTGAGE", "TAX", "INSURANCE", "REPAIRS"]


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    V = F.BILL_V                                         # $ amounts of the four pieces (1 world px = $1 on the bill)
    edges = [0.0]
    for v in V:
        edges.append(edges[-1] + v)

    BY0, BY1, BYL, BYN = 480, 590, 445, 680               # THE BILL row: bar top / bottom, labels above, names below

    def bill(x, y, t_lay, sewn, land=None, t_land=None, names_t=None, label_mort=True):
        """THE BILL row along the bottom of a station: pieces < sewn are sewn already; the rest are chalk slots with a
        breathing +$??? over them (piece `land` gets its amount at t_land). names_t: TAX / INSURANCE / REPAIRS appear
        under the bar (None: not yet). Returns the slot rects (l, t, r, b) of the four pieces."""
        x0, y0, y1 = x - 1700, y + BY0, y + BY1
        rects = [(x0 + edges[k], y0, x0 + edges[k + 1], y1) for k in range(4)]
        for k in range(4):
            if k < sewn:
                add(Piece(*rects[k], t_lay, rgb=BILL_RGB[k], dur=0.01, sfx=False))
            else:
                add(Piece(*rects[k], 1e9, ghost_t=t_lay, sfx=False))
        if label_mort:
            add(Txt("MORTGAGE  " + F.PMT_S, x0, y + BYL, 92, t_lay, rgb=INK, align="left", track=0.05))
        for k in range(1, 4):
            cxk = (rects[k][0] + rects[k][2]) / 2
            if k < sewn:
                add(Txt("+" + F.BILL_S[k], cxk, y + BYL, 92, t_lay, rgb=INK, track=0.03))
            else:
                tl_ = t_land if k == land else 1e9
                add(Land(cxk, y + BYL, 92, V[k], tl_, fmt=lambda v, k=k: "+" + F.BILL_S[k], rgb=INK, spin_from=t_lay))
            tn = t_lay if k < sewn else names_t
            if tn is not None:
                add(Txt(BILL_NAMES[k], cxk + (-14 if k == 2 else 16 if k == 3 else 0), y + BYN, 84,
                        tn + (0.12 * (k - 1) if k >= sewn else 0.0), rgb=MUTE, track=0.02))
        return rects

    def year_block(x0, y0, amount, rgb, t_lay, fill_t, lift_t, dst, pw_scale=1.0):
        """A year cut into 12 month-patches (3 across, 4 down; each patch = one month on the bill's scale), and the
        patch that flies onto the bill at lift_t. Returns the MonthGrid."""
        pw, ph, gap = amount * pw_scale, 70, 20
        g = add(MonthGrid(x0, y0, 12, 3, pw, ph, gap, t_lay, rgb, fill_t, fill_dur=0.55, lift_t=lift_t, lift=(0,)))
        add(Piece(*dst, lift_t, rgb=rgb, dur=0.6, src=g.patch_rect(0), lift=140))
        return g


    # ================================================================ A  the mortgage: lines 21-23
    ax, ay = ctx.st(2, 0)
    t_lay = L(21) - 0.6                                  # 2A is 5,400 px from J2: not in the J hold
    t_mort, t_pi, t_2309 = W(21, "mortgage"), W(21, "principal"), W(22, "two thousand")
    t_fixed, t_pmi, t_ins = W(22, "fixed"), W(23, "PMI"), W(23, "insurance")
    head("MORTGAGE", ax - 1740, ay - 620, t_lay, align="left")
    add(Land(ax - 1740, ay - 300, 320, F.pmt, t_2309 - 0.02, fmt=lambda v: F.PMT_S, align="left", rgb=TERRA,
             spin_from=t_lay))
    add(LitTxt("A MONTH", ax - 1740 + tw(F.PMT_S, 320, 0.03) + 60, ay - 310, 130, t_lay, t_2309 + 0.1, rgb=INK,
               align="left", track=0.05))
    add(LitTxt("PRINCIPAL + INTEREST", ax - 1740, ay - 160, 120, t_lay, t_pi, rgb=INK, align="left", track=0.05))
    add(Txt(F.RATE_S + "  ·  30-YEAR FIXED  ·  ON A " + F.LOAN_S + " LOAN", ax - 1740, ay - 60, 84, t_lay, rgb=MUTE,
            align="left", track=0.06))
    # the sampler tag: this film's assumptions, lit on "PMI"
    sx_, sy_, sw_, sh_ = ax - 970, ay + 195, 1540, 300
    add(Sampler(sx_, sy_, sw_, sh_, t_lay))
    add(LitTxt("ASSUMED:  NO PMI  ·  20% DOWN", sx_, sy_ - 12, 100, t_lay, t_pmi - 0.05, rgb=INK, track=0.05))
    add(LitTxt("NO MORTGAGE-INTEREST DEDUCTION", sx_, sy_ + 88, 84, t_lay, t_pmi + 0.25, rgb=INK, track=0.04))
    # right: 360 payments, a 30 x 12 grid of stitches (years across, months down), sewn on "fixed"
    gx0, gpx, gpy = ax + 30, 57.0, 52.0
    head("360 PAYMENTS  ·  30 YEARS × 12", gx0, ay - 620, t_lay, align="left")
    add(StitchGrid(gx0, ay - 520, 30, 12, gpx, gpy, t_lay, sew_t=t_fixed - 0.05, dur=1.5, width=13))
    gx1 = gx0 + 29 * gpx + gpx * 0.62
    add(Txt("YEAR 1", gx0, ay + 150, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    add(Txt("YEAR 30", gx1, ay + 150, 84, t_lay, rgb=MUTE, align="right", track=0.06))
    add(LitTxt("EVERY PAYMENT THE SAME", (gx0 + gx1) / 2, ay + 150, 92, t_lay, t_fixed + 0.3, rgb=ACCENT_DEEP,
               track=0.06))
    # the bill row: the mortgage strip is its first piece, sewn on "mortgage"; three chalk slots wait with +$???
    bill(ax, ay, t_lay, 0, label_mort=False)
    bx0 = ax - 1700
    add(Piece(bx0, ay + BY0, bx0 + edges[1], ay + BY1, t_mort - 0.05, rgb=BILL_RGB[0], dur=0.6))
    add(LitTxt("THE BILL  ·  MORTGAGE", bx0, ay + BYL, 92, t_lay, t_mort, rgb=INK, align="left", track=0.05))
    add(Txt("ONE SCALE  ·  EACH COST A STRIP", bx0, ay + BYN, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    frame(L(21) + 0.5, ax + 10, ay, SW, SH, rot=0.1, strength=0.28, light=(ax - 700, ay + 100), radius=2900)
    frame(t_2309 + 0.2, ax + 15, ay + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(ax - 600, ay - 200),
          radius=2700)
    frame(t_fixed + 0.4, ax + 20, ay + 5, SW, SH, zoom=Z * 1.022, rot=-0.05, strength=0.28, light=(ax + 800, ay - 150),
          radius=2700)
    frame(L(23) + 0.3, ax + 25, ay + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.28, light=(ax + 800, ay + 300),
          radius=2700)
    frame(E(23) - 0.1, ax + 35, ay + 10, SW, SH, zoom=Z * 1.04, rot=-0.16, strength=0.28, light=(ax + 400, ay + 300),
          radius=2900)

    # ================================================================ B  property tax: lines 24-26
    bx, by = ctx.st(2, 1)
    t_lay = L(24) - 0.5
    t_three, t_attom, t_zero, t_nine = W(24, "three"), W(25, "ATTOM"), W(25, "zero"), W(25, "nine")
    t_yr, t_316, t_here = W(25, "year"), W(26, "three"), W(26, "Here")
    head("PROPERTY TAX", bx - 1740, by - 620, t_lay, align="left")
    t_fly = t_316 + 0.55
    rects = bill(bx, by, t_lay, 1, land=1, t_land=t_fly + 0.6, names_t=t_three + 0.1)
    # left: the home as 100 patches, 0.9 of the last one lit
    vs = add(ValueSquare(bx - 1740, by - 555, 10, 70, 6, t_lay, lit_frac=F.TAX_PATCHES, lit_t=t_nine - 0.05))
    l_, t_, r_, b_ = vs.last_rect()
    add(Ring((l_ + r_) / 2, (t_ + b_) / 2, 66, t_nine + 0.05, width=12, rgb=ACCENT, dur=0.35))
    add(Txt("THE HOME  ·  " + F.PRICE_S + "  ·  100 PATCHES", bx - 1740, by + 325, 84, t_lay, rgb=MUTE, align="left",
            track=0.05))
    # middle: the rate
    mx = bx - 860
    add(Land(mx, by - 330, 300, F.TAX_RATE * 100, t_zero - 0.02, fmt=lambda v: F.TAX_RATE_S, align="left",
             rgb=ACCENT_DEEP, spin_from=t_lay))
    add(LitTxt("OF THE VALUE, YEARLY", mx, by - 200, 104, t_lay, t_zero + 0.1, rgb=INK, align="left", track=0.05))
    add(LitTxt("ATTOM  ·  AVERAGE RATE", mx, by - 105, 84, t_lay, t_attom, rgb=INK, align="left", track=0.05))
    add(LitTxt("ONE PATCH = 1%", mx, by + 0, 84, t_lay, t_nine + 0.2, rgb=MUTE, align="left", track=0.05))
    # right: a year = 12 month-patches of $316; one flies onto the bill
    yx = bx + 640
    add(Land(yx, by - 440, 170, F.TAX_Y, t_yr - 0.02, fmt=lambda v: F.TAX_Y_S, align="left", rgb=INK, spin_from=t_lay))
    add(LitTxt("A YEAR", yx + tw(F.TAX_Y_S, 170, 0.03) + 40, by - 445, 104, t_lay, t_yr + 0.1, rgb=INK, align="left",
               track=0.05))
    year_block(yx, by - 380, F.tax_m, BILL_RGB[1], t_lay, t_yr + 0.1, t_fly, rects[1])
    add(LitTxt("÷ 12 =", yx, by + 180, 120, t_lay, t_here, rgb=INK, align="left", track=0.05))
    xm = yx + tw("÷ 12 =", 120, 0.05) + 40
    add(Land(xm, by + 190, 220, F.tax_m, t_316 - 0.02, fmt=lambda v: F.TAX_M_S, align="left", rgb=BILL_RGB[1],
             spin_from=t_lay))
    add(LitTxt("A MONTH", xm + tw(F.TAX_M_S, 220, 0.03) + 40, by + 180, 104, t_lay, t_316 + 0.1, rgb=INK, align="left",
               track=0.05))
    note(F.SRC_AT + "  ·  AVERAGE EFFECTIVE RATE, U.S. SINGLE-FAMILY HOMES", bx, by + 770, t_lay, max_w=3480)
    frame(L(24) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.28, light=(bx + 600, by + 450), radius=2900)
    frame(L(25) + 0.3, bx + 15, by + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(bx - 900, by - 100),
          radius=2700)
    frame(t_yr + 0.2, bx + 20, by + 5, SW, SH, zoom=Z * 1.022, rot=-0.05, strength=0.28, light=(bx + 900, by - 200),
          radius=2700)
    frame(t_fly + 0.2, bx + 28, by + 10, SW, SH, zoom=Z * 1.032, rot=-0.12, strength=0.28, light=(bx + 500, by + 300),
          radius=2900)
    frame(E(26) - 0.1, bx + 35, by + 10, SW, SH, zoom=Z * 1.04, rot=-0.16, strength=0.28, light=(bx + 300, by + 300),
          radius=2900)

    # ================================================================ C  home insurance: lines 27-28
    cx, cy = ctx.st(2, 2)
    t_lay = L(27) - 0.5
    t_nw, t_2564, t_yr = W(27, "NerdWallet"), W(27, "two thousand"), W(27, "year")
    t_214, t_states = W(28, "two hundred"), W(28, "states")
    t_fly = t_214 + 0.75
    rects = bill(cx, cy, t_lay, 2, land=2, t_land=t_fly + 0.6, names_t=t_lay)
    pw = 1000
    ph = pw * 577 / 1023
    px_, py_ = cx - 1740 + 40 + pw / 2, cy - 250
    add(Patch(px_, py_, pw, ph, t_lay, rot=-0.8, pad=50))
    add(Print("P04", px_, py_, pw, rot=-0.8, t_in=t_lay, border=0.0, pin=False))
    note("PHOTO: HOMES IN SNOW (ILLUSTRATIVE)", cx - 1740, cy + 160, t_lay, align="left")
    rx = cx - 420
    head("HOME INSURANCE", rx, cy - 620, t_lay, align="left")
    add(Land(rx, cy - 330, 260, F.INSURANCE, t_2564 - 0.02, fmt=lambda v: F.INS_Y_S, align="left", rgb=INK,
             spin_from=t_lay))
    add(LitTxt("A YEAR", rx + tw(F.INS_Y_S, 260, 0.03) + 50, cy - 340, 120, t_lay, t_yr, rgb=INK, align="left", track=0.05))
    add(LitTxt("NERDWALLET  ·  TYPICAL U.S. PREMIUM", rx, cy - 225, 84, t_lay, t_nw, rgb=INK, align="left", track=0.05))
    add(LitTxt("EARLY 2026", rx, cy - 135, 84, t_lay, t_nw + 0.3, rgb=MUTE, align="left", track=0.05))
    g = year_block(rx, cy - 40, F.ins_m, BILL_RGB[2], t_lay, t_yr + 0.1, t_fly, rects[2])
    mx = rx + g.width() + 120
    add(LitTxt("÷ 12 =", mx, cy + 40, 120, t_lay, t_214 - 0.3, rgb=INK, align="left", track=0.05))
    add(Land(mx, cy + 250, 240, F.ins_m, t_214 - 0.02, fmt=lambda v: F.INS_M_S, align="left", rgb=BILL_RGB[2],
             spin_from=t_lay))
    add(LitTxt("A MONTH", mx + tw(F.INS_M_S, 240, 0.03) + 40, cy + 240, 104, t_lay, t_214 + 0.1, rgb=INK, align="left",
               track=0.05))
    add(Txt("VARIES WIDELY BY STATE", rx + 1980, cy - 135, 92, t_states - 0.05, rgb=ACCENT_DEEP, align="right",
            track=0.05))
    note(F.SRC_NW + "  ·  REPORT OF OCT 2, 2026", cx, cy + 770, t_lay, max_w=3480)
    frame(L(27) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.28, light=(cx - 900, cy - 200), radius=2800)
    frame(t_2564 + 0.2, cx + 15, cy + 5, SW, SH, zoom=Z * 1.014, rot=0.05, strength=0.28, light=(cx + 300, cy - 250),
          radius=2600)
    frame(L(28) + 0.3, cx + 22, cy + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.28, light=(cx + 400, cy + 150),
          radius=2700)
    frame(E(28) - 0.1, cx + 32, cy + 10, SW, SH, zoom=Z * 1.036, rot=-0.14, strength=0.28, light=(cx + 300, cy + 300),
          radius=2900)

    # ================================================================ D  repairs: lines 29-30
    dx, dy = ctx.st(2, 3)
    t_lay = L(29) - 0.5
    t_rep, t_1, t_ey = W(29, "repairs"), W(29, "one percent"), W(29, "every year")
    t_352, t_rough, t_older = W(30, "three"), W(30, "rough"), W(30, "older")
    t_fly = t_352 + 0.75
    rects = bill(dx, dy, t_lay, 3, land=3, t_land=t_fly + 0.6, names_t=t_lay)
    head("REPAIRS", dx - 1740, dy - 620, t_lay, align="left")
    hx_, hb_ = dx - 1330, dy + 250
    add(House(hx_, hb_, 760, t_lay, rgb=TERRA, key=True))
    add(MendPatch(hx_ - 60, hb_ - 550, 150, t_rep + 0.1, dur=0.6, rot=7))
    mx = dx - 820
    add(Land(mx, dy - 330, 320, F.MAINT * 100, t_1 - 0.02, fmt=lambda v: F.MAINT_RATE_S, align="left", rgb=ACCENT_DEEP,
             spin_from=t_lay))
    add(LitTxt("OF THE VALUE, YEARLY", mx, dy - 200, 104, t_lay, t_1 + 0.1, rgb=INK, align="left", track=0.05))
    add(LitTxt("ASSUMPTION", mx, dy - 100, 92, t_lay, t_1 + 0.2, rgb=ACCENT_DEEP, align="left", track=0.1))
    add(LitTxt("AN ESTIMATE, NOT DATA", mx, dy + 5, 84, t_lay, t_rough, rgb=INK, align="left", track=0.05))
    add(LitTxt("OLDER HOMES: OFTEN MORE", mx, dy + 100, 84, t_lay, t_older, rgb=INK, align="left", track=0.05))
    yx = dx + 640
    add(Land(yx, dy - 440, 170, F.MAINT_Y, t_ey - 0.02, fmt=lambda v: F.MAINT_Y_S, align="left", rgb=INK,
             spin_from=t_lay))
    add(LitTxt("A YEAR", yx + tw(F.MAINT_Y_S, 170, 0.03) + 40, dy - 445, 104, t_lay, t_ey + 0.1, rgb=INK,
               align="left", track=0.05))
    year_block(yx, dy - 380, F.maint_m, BILL_RGB[3], t_lay, t_ey + 0.15, t_fly, rects[3])
    add(LitTxt("÷ 12 =", yx, dy + 180, 120, t_lay, t_352 - 0.3, rgb=INK, align="left", track=0.05))
    xm = yx + tw("÷ 12 =", 120, 0.05) + 40
    add(Land(xm, dy + 190, 220, F.maint_m, t_352 - 0.02, fmt=lambda v: F.MAINT_M_S, align="left", rgb=BILL_RGB[3],
             spin_from=t_lay))
    add(LitTxt("A MONTH", xm + tw(F.MAINT_M_S, 220, 0.03) + 40, dy + 180, 104, t_lay, t_352 + 0.1, rgb=INK, align="left",
               track=0.05))
    note("REPAIRS AND UPKEEP: 1% OF VALUE YEARLY  ·  THIS FILM'S ASSUMPTION, NOT A SOURCED FIGURE", dx,
         dy + 770, t_lay, max_w=3480)
    frame(L(29) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.28, light=(dx - 1100, dy - 200), radius=2800)
    frame(t_1 + 0.2, dx + 15, dy + 5, SW, SH, zoom=Z * 1.014, rot=0.05, strength=0.28, light=(dx - 400, dy - 200),
          radius=2600)
    frame(L(30) + 0.3, dx + 22, dy + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.28, light=(dx + 900, dy - 50),
          radius=2700)
    frame(t_rough + 0.2, dx + 28, dy + 10, SW, SH, zoom=Z * 1.032, rot=-0.12, strength=0.28, light=(dx - 300, dy + 100),
          radius=2800)
    frame(E(30) - 0.1, dx + 35, dy + 10, SW, SH, zoom=Z * 1.04, rot=-0.16, strength=0.28, light=(dx, dy + 300),
          radius=2900)

    # ================================================================ E  the whole bill vs the rent: lines 31-33
    ex, ey = ctx.st(2, 4)
    t_lay = L(31) - 0.5
    t_add, t_3191, t_rent, t_2243 = W(31, "Add"), W(31, "three thousand"), W(32, "Renting"), W(32, "two thousand")
    t_948, t_every = W(33, "nine"), W(33, "every")
    head("THE WHOLE BILL  ·  AND THE RENT  ·  ONE SCALE", ex, ey - 620, t_lay)
    ex0 = ex - 1430
    r1, r2 = (ey - 290, ey - 90), (ey + 230, ey + 430)
    t_sew = W(31, "about") - 0.1                         # the four pieces (laid out loose) slide into one strip
    add(House(ex - 1615, r1[1], 290, t_lay, rgb=TERRA, lit_t=t_add + 0.3, key=True))
    add(House(ex - 1615, r2[1], 290, t_lay, rgb=INDIGO, lit_t=t_rent))
    for k in range(4):
        dy_ = (0, -46, 40, -34)[k]
        dst = (ex0 + edges[k], r1[0], ex0 + edges[k + 1], r1[1])
        src = (dst[0] + 14 * (k - 1.5), dst[1] + dy_, dst[2] + 14 * (k - 1.5), dst[3] + dy_)
        add(Piece(*dst, t_sew, rgb=BILL_RGB[k], dur=0.35, src=src, src_from=t_lay, lift=0, sfx=(k == 0)))
        cxk = ex0 + (edges[k] + edges[k + 1]) / 2
        txt = F.BILL_S[k] if k else BILL_NAMES[0] + "  " + F.BILL_S[0]
        add(Txt(txt, cxk, r1[1] - 70, 84, t_sew + 0.35, rgb=INK if k == 2 else (240, 230, 210), track=0.03))
    add(Glint(ex0, r1[0], ex0 + edges[4], r1[1], t_sew + 0.45, dur=0.7))
    add(LitTxt("OWNING", ex0, r1[0] - 70, 110, t_lay, t_add + 0.3, rgb=TERRA, align="left", track=0.06))
    wm = tw("A MONTH", 104, 0.05)
    add(LitTxt("A MONTH", ex0 + edges[4], r1[0] - 70, 104, t_lay, t_3191 + 0.1, rgb=INK, align="right", track=0.05))
    add(Land(ex0 + edges[4] - wm - 40, r1[0] - 60, 230, F.own_m, t_3191 - 0.02, fmt=lambda v: F.OWN_M_S, align="right",
             spin_from=t_lay))
    xr = ex0 + F.RENT
    add(Piece(ex0, r2[0], xr, r2[1], t_rent, rgb=INDIGO, dur=0.6))
    add(Piece(ex0, r2[0], xr, r2[1], 1e9, ghost_t=t_lay, sfx=False))
    add(Txt("RENT", ex0 + 140, r2[1] - 70, 84, t_rent + 0.3, rgb=(232, 226, 214), align="left", track=0.08))
    add(LitTxt("RENTING", ex0, r2[0] - 70, 110, t_lay, t_rent, rgb=INDIGO, align="left", track=0.06))
    add(LitTxt("A MONTH", xr, r2[0] - 70, 104, t_lay, t_2243 + 0.1, rgb=INK, align="right", track=0.05))
    add(Land(xr - wm - 40, r2[0] - 60, 230, F.RENT, t_2243 - 0.02, fmt=lambda v: F.RENT_S, align="right", rgb=INDIGO,
             spin_from=t_lay))
    # the gap: a marigold line at the rent's end and the overhang picked out; +$948
    add(Rule((xr, r1[0] - 20), (xr, r2[1] + 30), t_948 - 0.1, dur=0.35, width=12, rgb=ACCENT, dash=(30, 20)))
    add(Block(xr, r1[0] - 14, ex0 + edges[4] + 12, r1[1] + 14, t_948 - 0.05, rgb=ACCENT, dash=(40, 24), width=14,
              dur=0.3))
    gx = (xr + ex0 + edges[4]) / 2
    add(Land(gx, ey + 190, 240, F.gap_m, t_948 - 0.02, fmt=lambda v: "+" + F.GAP_M_S, rgb=ACCENT_DEEP, spin_from=t_lay))
    add(LitTxt("A MONTH", gx, ey + 290, 96, t_lay, t_948 + 0.1, rgb=INK, track=0.08))
    note("OWNING = MORTGAGE + TAX + INSURANCE + REPAIRS, YEAR ONE  ·  RENT: " + F.SRC_Z_S, ex, ey + 690, t_lay, max_w=3480)
    frame(L(31) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.28, light=(ex + 200, ey - 250), radius=2900)
    frame(t_3191 + 0.25, ex + 15, ey + 5, SW, SH, zoom=Z * 1.014, rot=0.05, strength=0.28, light=(ex + 400, ey - 250),
          radius=2800)
    frame(L(32) + 0.3, ex + 22, ey + 5, SW, SH, zoom=Z * 1.024, rot=-0.05, strength=0.28, light=(ex - 300, ey + 250),
          radius=2800)
    frame(L(33) + 0.3, ex + 28, ey + 10, SW, SH, zoom=Z * 1.032, rot=-0.12, strength=0.28, light=(ex + 900, ey),
          radius=2700)
    frame(E(33) - 0.1, ex + 35, ey + 10, SW, SH, zoom=Z * 1.04, rot=-0.16, strength=0.28, light=(ex + 800, ey),
          radius=2800)

    # ================================================================ F  a year of the gap; part of the payment: lines 34-35
    fx, fy = ctx.st(2, 5)
    t_lay = L(34) - 0.5
    t_over, t_11k = W(34, "Over"), W(34, "eleven")
    t_unfair, t_buyer, t_part, t_cost, t_all = W(35, "unfair"), W(35, "buyer"), W(35, "Part"), W(35, "cost"), W(35, "all")
    head("THE GAP, FOR A YEAR", fx, fy - 620, t_lay)
    pw, ph, gap = 232, 150, 20
    g = add(MonthGrid(fx - (12 * pw + 11 * gap) / 2, fy - 530, 12, 12, pw, ph, gap, t_lay, ACCENT, t_over, fill_dur=0.75,
                      stitch=True))
    for i in range(12):
        l_, t_, r_, b_ = g.patch_rect(i)
        add(Txt(F.GAP_M_S, (l_ + r_) / 2, b_ - 48, 84, t_over + 0.75 * i / 11 + 0.15, rgb=(90, 50, 0), track=0.02))
    add(LitTxt("12 × " + F.GAP_M_S, fx - 330, fy - 155, 130, t_lay, t_over + 0.4, rgb=INK, align="right", track=0.05))
    add(Land(fx - 270, fy - 140, 250, 12 * F.gap_m, t_11k - 0.02, fmt=lambda v: "= " + F.GAP_Y_S, align="left",
             rgb=ACCENT_DEEP, spin_from=t_lay))
    add(LitTxt("A YEAR", fx - 270 + tw("= " + F.GAP_Y_S, 250, 0.03) + 50, fy - 155, 130, t_lay, t_11k + 0.1, rgb=INK,
               align="left", track=0.05))
    # below: the buyer, and one mortgage payment; its principal sliver glints on "Part"
    mx0, my0, my1 = fx - 1180, fy + 250, fy + 440
    add(House(fx - 1520, my1, 400, t_lay, rgb=TERRA, lit_t=t_buyer - 0.05, key=True, sfx=True))
    xi = mx0 + F.INT_M1
    add(Piece(mx0, my0, mx0 + F.pmt, my1, t_lay, rgb=TERRA, dur=0.01, sfx=False))
    add(Rule((xi, my0 - 10), (xi, my1 + 10), t_lay, dur=0.01, width=6, rgb=(20, 14, 10)))
    add(Txt("ONE PAYMENT  ·  " + F.PMT_S, mx0, my0 - 45, 100, t_lay, rgb=INK, align="left", track=0.05))
    add(Piece(xi, my0, mx0 + F.pmt, my1, t_part - 0.05, rgb=TERRA_HI, dur=0.3))
    add(Glint(xi, my0, mx0 + F.pmt, my1, t_part - 0.05, dur=0.6, n=2, every=0.7, alpha=0.9))
    add(Block(xi, my0 - 10, mx0 + F.pmt, my1 + 10, t_part, rgb=ACCENT, dash=(30, 18), width=14, dur=0.3))
    add(Ping((xi + mx0 + F.pmt) / 2, (my0 + my1) / 2, t_part + 0.05, r=180))
    add(Txt("?", mx0 + F.pmt + 260, my1 + 10, 330, t_cost - 0.05, rgb=ACCENT_DEEP))
    note("YEAR ONE  ·  " + F.OWN_M_S + " − " + F.RENT_S + " = " + F.GAP_M_S + " A MONTH  ·  THIS FILM'S MODEL", fx,
         fy + 640, t_lay, max_w=3480)
    vx_, vy_ = ctx.along(2, 5)
    add(Arrow((fx - 1500, fy + 760), (fx - 1500 + vx_ * 560, fy + 760), t_all - 0.1, dur=0.45, width=20, head=85,
              rgb=ACCENT, sfx=True))
    frame(L(34) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.28, light=(fx, fy - 300), radius=2900)
    frame(t_11k + 0.25, fx + 15, fy + 5, SW, SH, zoom=Z * 1.014, rot=0.05, strength=0.28, light=(fx, fy - 200), radius=2800)
    frame(L(35) + 0.3, fx + 22, fy + 5, SW, SH, zoom=Z * 1.024, rot=-0.05, strength=0.28, light=(fx - 600, fy + 250),
          radius=2800)
    frame(t_part + 0.2, fx + 28, fy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.28, light=(fx + 500, fy + 300),
          radius=2800)
    # last key 0.15 s BEFORE the line ends: the camera follows the thread out (left) into the turn
    frame(E(35) - 0.15, fx - 60, fy + 20, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.28, light=(fx - 900, fy + 300),
          radius=2900)
