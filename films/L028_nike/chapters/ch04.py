"""Chapter 4  IV · GROWING BROKE  (lines 42-54).  Row 4 (y = 8100), travelled RIGHT -> LEFT: cards 4A..4F at
x = 27,000, 21,600 ... 0.

Cards (ctx.st(4, k), k = 0..5 in visiting order):
    A k=0  lines 42-43  THE CASH GAP, the film's central picture (no figures: a picture of how it works). 1B's blue tag
                        THE GROWTH TRAP · CHAPTER IV comes back (a pulse on arrival, after "trap"). A pattern-maker's rule
                        marked in MONTHS (no numerals) runs across the card; 3F's blue ? waits over it. On "factories"
                        the FACTORY chip lights and blue studs hang under the rule at month 0 (cash out, PAID UP FRONT);
                        as the voice runs to "stores" the months pass and a row of PUNCHED HOLES opens along the rule
                        (cash that is not there yet); on "pay" a taller column of blue studs stands over the rule months
                        later (STORES, the price: the top stud is + PROFIT), the bracket closes and the ? becomes THE
                        CASH GAP. On "bigger" a BIGGER ORDER: both columns double in pencil, then fill (on "cash" /
                        "profit") while the punched gap deepens: the bigger the order, the bigger the hole
    B k=1  lines 44-45  AN ILLUSTRATIVE EXAMPLE · NOT NIKE'S NUMBERS: a generic shoe drawn as a pattern (inked on "Each
                        pair") with two pattern-maker's dimension lines: COST $10 (on "ten"), PRICE $15 (on "fifteen"),
                        the extra length in blue. YEAR 1 · 1,000 PAIRS (on "thousand"): the CASH sheet (ONE STUD =
                        $1,000) holds ten blue studs; on "pay" they fly off to the FACTORY chip (−$10,000), on "fifteen
                        thousand back" fifteen fly in from the STORES chip (+$15,000) and fill the sheet; on "Five" its
                        third row is looped: +$5,000 PROFIT
    C k=2  lines 46-47  YEAR 2 · 2,000 PAIRS · DEMAND ×2: left the CASH FROM YEAR 1 (15 blue studs, $15,000); on "factory"
                        THE FACTORY'S BILL is laid out in pencil, 20 studs, $20,000 on "twenty"; on "fifteen"
                        the 15 blue studs fly over and fill 15 of the 20; STILL PROFITABLE lights on "profitable"; on
                        "short" a steel punch goes down the last five: punched through, SHORT $5,000 lands in blue
    D k=3  lines 48-49  KNIGHT'S ACCOUNT · SHOE DOG: P05 (shoeboxes in a Nike stockroom today: stock paid for before it
                        sells); THE SQUEEZE; ≈ +83% A YEAR on "doubled" (1972 to fiscal 1981, as 1B); the bill sheet again
                        as a picture (15 blue, 5 holes); on "bigger" a fifth row of the order is punched (10 holes); on
                        "borrowed" ten GUM studs fly in from the BANK LOANS tag and fill the holes: BORROWED
    E k=4  lines 50-51  1975 · KNIGHT'S ACCOUNT: the HIS BANK tag; the sheet with its ten gum studs; on "nervous" a pulse;
                        on "dropped" a stamp THE BANK DROPS IT and the gum studs are pulled back out (holes again); on
                        "Nissho" 2B's NISSHO IWAI tag lights (same recipe); on "paid off" ten gum studs fly from it into
                        the holes; BANK PAID OFF with a tick on "bank"; the KNIGHT'S ACCOUNT tag pulses on "account"
    F k=5  lines 52-54  1976 AND 1977 · SALES on 3F's scale (ONE STUD = $1 MILLION, pitch 170, five a row, black): 14
                        studs and $14M on "fourteen", 28.7 studs and $28.7M on "twenty-eight"; BORROWED · KEPT IT ALIVE
                        (gum studs with a return arrow: MUST BE REPAID) on "Borrowing" / "alive"; THE COMPANY (an
                        ownership sheet, a picture) on "company"; on "piece" a piece of it is cut round in blue and
                        lifted: FOR SALE; the blue arrow out LEFT along the seam, into the turn (U4)
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static text. Nothing here is added
after E(54) + 0.4; scene.py adds the turn (U4, J5).
"""
import kit
from kit import Txt
from engine import Print

from items import (BLUE, BLUE_DEEP, GUM_DK, GUM_INK, INK, MUTE, Arrow, BlockSheet, Bracket, Check, Chip, CropPrint,
                   CurveArrow, InkStamp, LeatherTag, LitTxt, Loop, MonthRule, Mount, Ping, Punch, Rule, ShoeOutline,
                   StudMove, StudSheet, Tacks)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    def tag(text, x, y, t, size=84, left=True, t_out=None):
        tg = kit.Tag(text, 0, 0, size, t, rgb=BLUE, text_rgb=(255, 255, 255), t_out=t_out)
        tg.x = x + (tg.width(res) / 2 if left else 0)
        tg.y = y
        return add(tg)

    def grid(x, y, cols, n, p):
        """centres of n studs laid out from (x, y) = top-left, cols a row"""
        return [(x + (i % cols + 0.5) * p, y + (i // cols + 0.5) * p) for i in range(n)]

    # ================================================================ A  THE CASH GAP: lines 42-43
    ax, ay = ctx.st(4, 0)
    t_lay = L(42) - 0.6                                  # card A is 5,400 px from J4: laid out before the J hold ends
    t_trap, t_fac, t_sto, t_pay = W(42, "trap"), W(42, "factories"), W(42, "stores"), W(42, "pay for")
    t_shoe = W(42, "shoes")
    t_big, t_cash, t_upf, t_prof, t_arr = W(43, "bigger"), W(43, "cash"), W(43, "up front"), W(43, "profit"), W(43, "arrives")
    o1, o2 = F.GAP_OUT
    b1, b2 = F.GAP_BACK
    tg = tag("THE GROWTH TRAP  ·  CHAPTER IV", ax - 1740, ay - 730, t_lay, size=100)     # 1B's tag, paid off here
    add(Ping(ax - 1740 + tg.width(res) / 2, ay - 668, max(t_trap, L(42) + 0.45) + 0.05, r=260))
    p = 110.0
    x0, yr, step, months, mb = ax - 1050, ay + 10, 260.0, 7, 6     # month 0, the rule's centre line, px a month, BACK at
    rule = add(MonthRule(x0, yr, step, months, t_lay, h=110))
    xb = rule.mx(mb)
    top_out, bot_back = yr + 55 + 10, yr - 55 - 10
    # OUT at month 0: blue studs hang under the rule (paid to the factory up front)
    add(StudSheet(x0 - p / 2, top_out, o2, 1, p, t_lay, sfx=True,
                  fills=[(t_lay, 0, o1, "ghost", 0.0), (t_fac - 0.05, 0, o1, "blue", 0.2),
                         (t_big - 0.02, o1, o2, "ghost", 0.15), (t_cash - 0.05, o1, o2, "blue", 0.2)]))
    # BACK months later: a taller column stands over the rule (the stores pay: cost + profit)
    add(StudSheet(xb - p / 2, bot_back, b2, 1, p, t_lay, rows_up=True,
                  fills=[(t_lay, 0, b1, "ghost", 0.0), (t_pay - 0.05, 0, b1, "blue", 0.25),
                         (t_big - 0.02, b1, b2, "ghost", 0.15), (t_prof - 0.08, b1, b2, "blue", 0.25)]))
    # the punched gap: the months the cash is out, column by column as they pass; deeper with the bigger order
    ncol = int((xb - x0 - 120) // p)
    gx0 = x0 + (xb - x0 - ncol * p) / 2
    for j in range(ncol):
        u = j / max(1, ncol - 1)
        t1 = t_fac + 0.15 + (t_sto - t_fac - 0.1) * u
        t2 = t_cash + 0.05 + (t_prof - t_cash - 0.1) * u
        add(StudSheet(gx0 + j * p, top_out, o2, 1, p, t_lay, sfx=(j == 0),
                      fills=[(t1, 0, o1, "hole", 0.06), (t2, o1, o2, "hole", 0.06)]))
    add(Bracket(x0 + 30, xb - 60, yr - 265, t_fac + 0.1, tick=70, dur=max(0.4, t_sto - t_fac), width=12, rgb=BLUE))
    gcx = (x0 + xb) / 2
    add(Txt("?", gcx, yr - 320, 300, t_lay, rgb=BLUE_DEEP, t_out=t_pay - 0.5))                  # 3F's question ...
    add(Txt("THE CASH GAP", gcx, yr - 320, 200, t_pay + 0.12, rgb=BLUE_DEEP, track=0.04))       # ... answered
    add(Chip(ax - 1440, ay + 150, 580, 150, t_lay, t_fac - 0.05, "FACTORY", size=92))
    add(LitTxt("PAID UP FRONT", ax - 1720, ay + 310, 92, t_lay, t_fac + 0.15, rgb=INK, align="left", track=0.06))
    add(Chip(ax + 1300, yr, 620, 150, t_lay, t_sto - 0.05, "STORES", size=92))
    add(LitTxt("PAY MONTHS LATER", ax + 1010, yr + 165, 92, t_lay, t_sto + 0.15, rgb=INK, align="left", track=0.06))
    add(Txt("MONTHS", rule.mx(months) + 60, yr + 160, 92, t_lay, rgb=MUTE, align="right", track=0.12))
    yp1 = bot_back - (b1 - 0.5) * p
    yp2 = bot_back - (b2 - 1.0) * p
    # the profit studs: a short blue bar beside them and + PROFIT (the top stud of 3, then the top two of 6)
    add(Rule((xb + p / 2 + 30, yp1 - p / 2 + 12), (xb + p / 2 + 30, yp1 + p / 2 - 12), t_pay + 0.3, dur=0.2, width=12,
             rgb=BLUE, t_out=t_big + 0.05))
    add(Txt("+ PROFIT", xb + p / 2 + 70, yp1 + 32, 92, t_pay + 0.3, rgb=BLUE_DEEP, align="left", track=0.06, t_out=t_big + 0.05))
    add(Rule((xb + p / 2 + 30, yp2 - p + 12), (xb + p / 2 + 30, yp2 + p - 12), t_prof + 0.15, dur=0.25, width=12, rgb=BLUE))
    add(Txt("+ PROFIT", xb + p / 2 + 70, yp2 + 32, 92, t_prof + 0.15, rgb=BLUE_DEEP, align="left", track=0.06))
    add(LitTxt("A BIGGER ORDER", ax - 1720, ay + 520, 110, t_lay, t_big, rgb=INK, align="left", track=0.04))
    # the code of the picture
    lx, ly = ax + 700, ay + 400
    add(StudSheet(lx, ly - 50, 1, 1, 90, t_lay, fills=[(t_lay, 0, 1, "blue", 0.0)], sfx=False))
    add(Txt("CASH", lx + 130, ly + 30, 92, t_lay, rgb=INK, align="left", track=0.06))
    add(StudSheet(lx, ly + 90, 1, 1, 90, t_lay, fills=[(t_lay, 0, 1, "hole", 0.0)], sfx=False))
    add(Txt("CASH STILL OUT", lx + 130, ly + 170, 92, t_lay, rgb=INK, align="left", track=0.06))
    note("A PICTURE OF HOW IT WORKS  ·  NO REAL DATES OR AMOUNTS", ax - 1740, ay + 745, t_lay, align="left", max_w=3480)
    frame(L(42) + 0.45, ax - 10, ay, SW, SH, rot=-0.1, strength=0.28, light=(ax - 900, ay - 300), radius=2700)
    frame(t_fac + 0.1, ax - 15, ay + 5, SW, SH, zoom=Z * 1.008, rot=-0.06, strength=0.28, light=(ax - 900, ay + 100),
          radius=2700)
    frame(t_pay + 0.2, ax - 20, ay + 5, SW, SH, zoom=Z * 1.016, rot=-0.02, strength=0.28, light=(ax - 100, ay - 200),
          radius=2800)
    frame(t_big + 0.2, ax - 25, ay + 8, SW, SH, zoom=Z * 1.024, rot=0.04, strength=0.28, light=(ax - 600, ay + 200),
          radius=2800)
    frame(E(43) - 0.1, ax - 30, ay + 10, SW, SH, zoom=Z * 1.032, rot=0.1, strength=0.28, light=(ax - 200, ay), radius=3000)

    # ================================================================ B  the example, year 1: lines 44-45
    bx, by = ctx.st(4, 1)
    t_lay = L(44) - 0.5
    t_ex, t_each, t_10, t_15 = W(44, "example"), W(44, "Each"), W(44, "ten"), W(44, "fifteen")
    t_th, t_pay2, t_15k, t_5 = W(45, "thousand"), W(45, "pay"), W(45, "fifteen"), W(45, "Five")
    add(LitTxt(F.EXAMPLE_NOTE, bx - 1740, by - 620, 110, t_lay, t_ex, rgb=INK, align="left", track=0.06))
    # a generic shoe drawn as a pattern, with two pattern-maker's dimension lines (one length unit = $1 a pair)
    add(ShoeOutline(bx - 1080, by - 40, 1080, t_lay, lit_t=t_each - 0.05))
    u_ = 78.0
    xs0 = bx - 1700
    yc, yq = by + 230, by + 470
    add(Bracket(xs0, xs0 + F.COST * u_, yc, t_10 - 0.05, tick=-50, dur=0.3, width=12, rgb=INK))
    add(Land(xs0, yc - 50, 130, F.COST, t_10 - 0.02, fmt=lambda v: "COST " + F.COST_S, align="left", rgb=INK,
             spin_from=t_lay))
    add(Bracket(xs0, xs0 + F.PRICE * u_, yq, t_15 - 0.05, tick=-50, dur=0.35, width=12, rgb=INK))
    add(Bracket(xs0 + F.COST * u_, xs0 + F.PRICE * u_, yq, t_15 + 0.25, tick=-50, dur=0.3, width=16, rgb=BLUE))
    add(Land(xs0, yq - 50, 130, F.PRICE, t_15 - 0.02, fmt=lambda v: "PRICE " + F.PRICE_S, align="left", rgb=BLUE_DEEP,
             spin_from=t_lay))
    add(Txt("A PAIR", xs0 + F.PRICE * u_ + 60, yq + 10, 92, t_lay, rgb=MUTE, align="left", track=0.08))
    # YEAR 1: the cash sheet (ONE STUD = $1,000)
    x1 = bx - 160
    add(LitTxt("YEAR 1", x1, by - 430, 150, t_lay, L(45), rgb=INK, align="left", track=0.03))
    add(Land(x1 + tw("YEAR 1", 150, 0.03) + 60, by - 430, 150, F.Y1, t_th - 0.02, fmt=lambda v: F.PAIRS_Y1_S, align="left",
             rgb=INK, spin_from=t_lay))
    ps = 150.0
    sy = by - 280
    add(Txt("CASH", x1, sy - 30, 92, t_lay, rgb=BLUE_DEEP, align="left", track=0.08))
    cells = grid(x1, sy, F.ROW5, int(F.EX_STUDS["back1"]), ps)
    add(StudSheet(x1, sy, F.EX_STUDS["back1"], F.ROW5, ps, t_lay, fills=[(t_lay, 0, 15, "ghost", 0.0)], sfx=False))
    fx_, fy_ = bx + 1390, by - 300                       # FACTORY chip
    sx_, sy2 = bx + 1390, by + 160                       # STORES chip
    add(StudMove(cells[:10], [(fx_ - 330, fy_)] * 10, ps, t_lay, t_pay2 - 0.05, style="blue", stagger=0.55, dur=0.45,
                 vanish=True, arc=0.12))
    add(StudMove([(sx_ - 330, sy2)] * 15, cells, ps, t_15k - 0.2, t_15k - 0.05, style="blue", stagger=0.65, dur=0.45,
                 show_src=False, arc=0.10))
    add(Chip(fx_, fy_, 600, 150, t_lay, t_pay2 - 0.05, "FACTORY", size=92))
    add(Land(fx_ - 300, fy_ + 220, 140, F.y1_outlay, t_pay2 + 0.3, fmt=lambda v: F.OUT1_S, align="left", rgb=INK,
             spin_from=t_lay))
    add(Chip(sx_, sy2, 600, 150, t_lay, t_15k - 0.1, "STORES", size=92))
    add(Land(sx_ - 300, sy2 + 220, 140, F.y1_back, t_15k + 0.1, fmt=lambda v: F.BACK1_S, align="left", rgb=INK,
             spin_from=t_lay))
    r3 = sy + 2 * ps
    add(Loop(x1 - 20, r3 - 4, x1 + 5 * ps + 20, r3 + ps + 20, t_5 - 0.05, radii=(40, 40, 40, 40), width=14, rgb=BLUE, dur=0.35))
    add(Land(x1, r3 + ps + 190, 150, F.y1_profit, t_5 - 0.02, fmt=lambda v: F.PROFIT1_S + " PROFIT", align="left",
             rgb=BLUE_DEEP, spin_from=t_lay))
    add(Txt(F.UNIT_K + "  ·  IN THIS EXAMPLE", x1, r3 + ps + 310, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    note("THE PAIRS, COSTS AND PRICES ARE MADE UP TO SHOW HOW THE TRAP WORKS", bx - 1740, by + 745, t_lay, align="left",
         max_w=3480)
    frame(L(44) + 0.45, bx - 10, by, SW, SH, rot=-0.1, strength=0.28, light=(bx - 900, by - 100), radius=2600)
    frame(t_15 + 0.1, bx - 15, by + 5, SW, SH, zoom=Z * 1.01, rot=-0.06, strength=0.28, light=(bx - 900, by + 250),
          radius=2600)
    frame(L(45) + 0.3, bx - 20, by + 5, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(bx + 500, by - 200),
          radius=2700)
    frame(t_15k + 0.3, bx - 25, by + 8, SW, SH, zoom=Z * 1.026, rot=0.04, strength=0.28, light=(bx + 600, by), radius=2800)
    frame(E(45) - 0.1, bx - 30, by + 10, SW, SH, zoom=Z * 1.032, rot=0.1, strength=0.28, light=(bx + 200, by + 200),
          radius=2900)

    # ================================================================ C  the example, year 2: lines 46-47
    cx, cy = ctx.st(4, 2)
    t_lay = L(46) - 0.5
    t_dbl, t_2k, t_fac2, t_20 = W(46, "doubles"), W(46, "two"), W(46, "factory"), W(46, "twenty")
    t_15b, t_pr, t_sh = W(47, "fifteen"), W(47, "profitable"), W(47, "short")
    x0c = cx - 1740
    add(LitTxt("YEAR 2", x0c, cy - 600, 150, t_lay, L(46), rgb=INK, align="left", track=0.03))
    xa = x0c + tw("YEAR 2", 150, 0.03) + 60
    add(Land(xa, cy - 600, 150, F.Y2, t_2k - 0.02, fmt=lambda v: F.PAIRS_Y2_S, align="left", rgb=INK, spin_from=t_lay))
    xd = xa + tw(F.PAIRS_Y2_S, 150, 0.03) + 70
    add(Land(xd, cy - 600, 150, 2, t_dbl - 0.02, fmt=lambda v: "DEMAND " + F.DEMAND_X_S, align="left", rgb=BLUE_DEEP,
             spin_from=t_lay))
    pc = 140.0
    csx, csy = cx - 1740, cy - 260                       # the cash from year 1 (15 blue studs)
    bsx, bsy = cx - 520, cy - 330                        # the factory's bill (20 studs)
    cash = grid(csx, csy, F.ROW5, 15, pc)
    bill = grid(bsx, bsy, F.ROW5, 20, pc)
    add(LitTxt("CASH FROM YEAR 1", csx, csy - 50, 92, t_lay, t_lay + 0.6, rgb=BLUE_DEEP, align="left", track=0.06))
    add(StudSheet(csx, csy, 15, F.ROW5, pc, t_lay, fills=[(t_lay, 0, 15, "ghost", 0.0)], sfx=False))
    add(StudMove(cash, bill[:15], pc, t_lay, t_15b - 0.15, style="blue", stagger=0.6, dur=0.5, arc=0.10))
    add(Txt(F.EX_S["back1"], csx, csy + 3 * pc + 150, 130, t_lay, rgb=INK, align="left", track=0.03))
    add(LitTxt("THE FACTORY'S BILL", bsx, bsy - 50, 92, t_lay, t_fac2 - 0.05, rgb=INK, align="left", track=0.06))
    holes = [(t_sh - 0.05 + 0.08 * k) for k in range(5)]
    add(StudSheet(bsx, bsy, 20, F.ROW5, pc, t_fac2 - 0.1, sfx=False,                 # (the punch clicks)
                  fills=[(t_fac2 - 0.1, 0, 20, "ghost", 0.45)] + [(holes[k], 15 + k, 16 + k, "hole", 0.02) for k in range(5)]))
    add(Punch(bill[15:], holes, pc))
    add(Land(bsx, bsy + 4 * pc + 150, 130, F.y2_outlay, t_20 - 0.02, fmt=lambda v: F.OUT2_S, align="left",
             rgb=INK, spin_from=t_lay))
    xr = cx + 380
    add(Land(xr, cy - 90, 200, F.short, t_sh - 0.02, fmt=lambda v: "SHORT " + F.SHORT_S, align="left", rgb=BLUE_DEEP,
             spin_from=t_lay))
    add(LitTxt("STILL PROFITABLE", xr, cy + 90, 130, t_lay, t_pr, rgb=INK, align="left", track=0.04))
    add(LitTxt("YEAR 1 MADE " + F.PROFIT1_S, xr, cy + 200, 92, t_lay, t_pr + 0.2, rgb=MUTE, align="left", track=0.06))
    add(Txt(F.UNIT_K + "  ·  IN THIS EXAMPLE", xr, cy + 420, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    note(F.EXAMPLE_NOTE, cx - 1740, cy + 745, t_lay, align="left", max_w=3480)
    frame(L(46) + 0.45, cx - 10, cy, SW, SH, rot=-0.1, strength=0.28, light=(cx - 900, cy - 300), radius=2700)
    frame(t_fac2 + 0.1, cx - 15, cy + 5, SW, SH, zoom=Z * 1.01, rot=-0.06, strength=0.28, light=(cx - 100, cy - 100),
          radius=2700)
    frame(L(47) + 0.2, cx - 20, cy + 5, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(cx - 600, cy - 50),
          radius=2700)
    frame(t_sh + 0.15, cx - 25, cy + 8, SW, SH, zoom=Z * 1.026, rot=0.04, strength=0.28, light=(cx + 500, cy), radius=2800)
    # SHORT $5,000 lands on the line's last word: hold 0.45 s on it before the glide (it reaches 4D at L(48) + 0.5)
    frame(t_sh + 0.45, cx - 30, cy + 10, SW, SH, zoom=Z * 1.03, rot=0.1, strength=0.28, light=(cx + 500, cy - 50),
          radius=2900)

    # ================================================================ D  Knight's squeeze; borrowing: lines 48-49
    dx, dy = ctx.st(4, 3)
    t_lay = L(48) - 0.5
    t_sq, t_kn, t_dbl2, t_ord, t_bg = W(48, "squeeze"), W(48, "Knight"), W(48, "doubled"), W(48, "orders"), W(48, "bigger")
    t_bor, t_lend = W(49, "borrowed"), W(49, "lend")
    pw = 760
    crop = (0.0, 0.10, 1.0, 1.0)                         # the top 10 % (a poster on the stockroom wall) left out
    ph = pw * (1023 * 0.9) / 687
    px_, py_ = dx - 1780 + 60 + pw / 2, dy + 20
    add(Mount(px_, py_, pw, ph, t_lay, rot=-0.6, pad=34))
    add(CropPrint("P05", px_, py_, pw, crop, t_lay, rot=-0.6))
    add(Tacks(px_, py_, pw, ph, t_lay, rot=-0.6, inset=8))
    tag(F.SRC_SD, px_ - pw / 2 + 10, py_ - ph / 2 - 130, t_kn - 0.05, size=92)
    note("PHOTO: A MODERN NIKE STOCKROOM", dx - 1740, py_ + ph / 2 + 125, t_lay, align="left", max_w=1000)
    x0d = dx - 780
    add(LitTxt("THE SQUEEZE", x0d, dy - 360, 150, t_lay, t_sq, rgb=INK, align="left", track=0.03))
    xg = x0d + tw("THE SQUEEZE", 150, 0.03) + 90
    add(Land(xg, dy - 360, 150, F.cagr_72_81, t_dbl2 - 0.02, fmt=lambda v: F.CAGR_S, align="left", rgb=BLUE_DEEP,
             spin_from=t_lay))
    add(LitTxt("AVERAGE SALES GROWTH  ·  1972 TO FISCAL 1981", xg, dy - 262, 84, t_lay, t_dbl2 + 0.15, rgb=INK, align="left",
               track=0.05))
    pd = 130.0
    ssx, ssy = x0d, dy - 120                              # the order sheet: 15 blue, 5 holes; a fifth row punched on "bigger"
    sheet = grid(ssx, ssy, F.ROW5, 25, pd)
    add(LitTxt("EACH ORDER, PAID FOR FIRST", ssx, ssy - 30, 84, t_lay, t_ord, rgb=INK, align="left", track=0.06))
    tb = [t_bg - 0.05 + 0.08 * k for k in range(5)]     # the bigger order: a fifth row punched through
    add(StudSheet(ssx, ssy, 25, F.ROW5, pd, t_lay, sfx=False,
                  fills=[(t_lay, 0, 15, "blue", 0.0), (t_lay, 15, 20, "hole", 0.0)] +
                        [(tb[k], 20 + k, 21 + k, "hole", 0.02) for k in range(5)]))
    add(Punch(sheet[20:25], tb, pd))
    add(Txt("A PICTURE, NOT DATA", ssx + 5 * pd + 50, ssy + 5 * pd - 20, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    lt = add(LeatherTag(dx + 1180, dy + 60, 960, 260, t_lay, t_bor - 0.1, lines=[("BANK LOANS", 120)]))
    add(StudMove([(lt.x - lt.w / 2 - 40, lt.y)] * 10, sheet[15:25], pd, t_bor - 0.05, t_bor, style="gum", stagger=max(0.6, t_lend - t_bor),
                 dur=0.45, show_src=False, arc=0.14))
    add(LitTxt("BORROWED", dx + 700, dy + 340, 150, t_lay, t_bor, rgb=GUM_INK, align="left", track=0.04))
    add(StudSheet(dx + 700, dy + 420, 1, 1, 80, t_lay, fills=[(t_lay, 0, 1, "gum", 0.0)], sfx=False))
    add(Txt("GUM = BORROWED MONEY", dx + 820, dy + 485, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    note("SOURCES: " + F.SRC_SD + " (THE SQUEEZE, THE LOANS)  ·  " + F.SRC_IDCH + " (1972)  ·  " + F.SRC_AP81,
         dx - 1740, dy + 745, t_lay, align="left", max_w=3480)
    frame(L(48) + 0.5, dx - 10, dy, SW, SH, rot=-0.1, strength=0.28, light=(dx - 1000, dy - 200), radius=2600)
    frame(t_dbl2 + 0.1, dx - 15, dy + 5, SW, SH, zoom=Z * 1.01, rot=-0.06, strength=0.28, light=(dx + 300, dy - 350),
          radius=2600)
    frame(t_bg + 0.2, dx - 20, dy + 5, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(dx - 300, dy + 50), radius=2700)
    frame(t_bor + 0.3, dx - 25, dy + 8, SW, SH, zoom=Z * 1.026, rot=0.04, strength=0.28, light=(dx + 500, dy + 150),
          radius=2800)
    frame(E(49) - 0.1, dx - 30, dy + 10, SW, SH, zoom=Z * 1.032, rot=0.1, strength=0.28, light=(dx + 300, dy + 100),
          radius=2900)

    # ================================================================ E  1975: the bank drops it; Nissho Iwai pays it off: lines 50-51
    ex, ey = ctx.st(4, 4)
    t_lay = L(50) - 0.5
    t_tel, t_banks, t_nerv, t_75 = W(50, "telling"), W(50, "banks"), W(50, "nervous"), W(50, "nineteen")
    t_drop = W(50, "dropped")
    t_nis, t_paid, t_bk2, t_acc = W(51, "Nissho"), W(51, "paid"), W(51, "bank"), W(51, "account")
    add(LitTxt(str(F.BANK_YEAR), ex - 1740, ey - 590, 170, t_lay, t_75, rgb=INK, align="left", track=0.03))
    xt = ex - 1740 + tw(str(F.BANK_YEAR), 170, 0.03) + 70
    tg2 = tag(F.SRC_SD, xt, ey - 700, t_tel - 0.05, size=100)
    add(Ping(xt + tg2.width(res) / 2, ey - 640, t_acc, r=130))
    pe = 150.0
    esx, esy = ex - 375, ey - 380
    sh2 = grid(esx, esy, F.ROW5, 25, pe)
    holes_t = t_drop + 0.12
    add(StudSheet(esx, esy, 25, F.ROW5, pe, t_lay, fills=[(t_lay, 0, 15, "blue", 0.0), (t_lay, 15, 25, "hole", 0.0)], sfx=False))
    bank = add(LeatherTag(ex - 1260, ey - 120, 900, 260, t_lay, t_banks - 0.05, lines=[("HIS BANK", 130)]))
    add(Ping(bank.x, bank.y, t_nerv, r=280))
    add(StudMove(sh2[15:], [(bank.x + 250, bank.y)] * 10, pe, t_lay, holes_t, style="gum", stagger=0.45, dur=0.45,
                 vanish=True, arc=0.10))
    add(InkStamp(ex - 1260, ey + 170, "THE BANK DROPS IT", 110, t_drop - 0.02, rot=-6.0, sub=str(F.BANK_YEAR), sub_size=70,
                 seed=11))
    add(Check(ex - 1650, ey + 430, 120, t_bk2 + 0.1, rgb=BLUE_DEEP, sfx=True))
    add(LitTxt("BANK PAID OFF", ex - 1560, ey + 470, 130, t_lay, t_bk2, rgb=INK, align="left", track=0.04))
    ni = add(LeatherTag(ex + 1190, ey - 110, 1080, 320, t_lay, t_nis - 0.05,
                        lines=[("NISSHO IWAI", 140), ("TRADING HOUSE  ·  JAPAN", 84)]))
    add(LitTxt("SINCE " + str(F.NISSHO_FROM) + ": CREDIT FOR ORDERS", ex + 650, ey + 160, 92, t_lay, t_nis + 0.3, rgb=MUTE,
               align="left", track=0.06))
    add(StudMove([(ni.x - ni.w / 2 - 40, ni.y)] * 10, sh2[15:], pe, t_paid - 0.1, t_paid - 0.05, style="gum", stagger=0.5, dur=0.45,
                 show_src=False, arc=0.12))
    add(StudSheet(ex + 650, ey + 405, 1, 1, 80, t_lay, fills=[(t_lay, 0, 1, "gum", 0.0)], sfx=False))
    add(Txt("GUM = BORROWED MONEY", ex + 770, ey + 470, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    note("SOURCE: " + F.SRC_SD + " (THE BANK, NISSHO IWAI)  ·  " + F.SRC_IDCH + " (CREDIT FROM 1971)",
         ex - 1740, ey + 745, t_lay, align="left", max_w=3480)
    frame(L(50) + 0.45, ex - 10, ey, SW, SH, rot=-0.1, strength=0.28, light=(ex - 900, ey - 250), radius=2700)
    frame(t_drop + 0.15, ex - 15, ey + 5, SW, SH, zoom=Z * 1.01, rot=-0.06, strength=0.28, light=(ex - 700, ey + 50),
          radius=2700)
    frame(L(51) + 0.3, ex - 20, ey + 5, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(ex + 700, ey - 100),
          radius=2700)
    frame(t_paid + 0.4, ex - 25, ey + 8, SW, SH, zoom=Z * 1.026, rot=0.04, strength=0.28, light=(ex + 100, ey), radius=2900)
    frame(E(51) - 0.1, ex - 30, ey + 10, SW, SH, zoom=Z * 1.032, rot=0.1, strength=0.28, light=(ex - 500, ey + 150),
          radius=3000)

    # ================================================================ F  sales kept climbing; the lasting fix: lines 52-54
    fx, fy = ctx.st(4, 5)
    t_lay = L(52) - 0.5
    t_14, t_287 = W(52, "fourteen"), W(52, "twenty-eight")
    t_bw, t_alive, t_comp, t_piece = W(53, "Borrowing"), W(53, "alive"), W(53, "company", nth=1), W(54, "piece")
    head("1976 AND 1977  ·  SALES", fx - 1740, fy - 620, t_lay, align="left")
    ps4 = 170.0
    yb4 = fy + 330
    s76x, s77x = fx - 1740, fx - 600
    add(StudSheet(s76x, yb4, F.S76_STUDS, 5, ps4, t_lay, rows_up=True,
                  fills=[(t_lay, 0, 14, "ghost", 0.0), (t_14 - 0.05, 0, F.S76_STUDS, "black", 0.45)]))
    add(StudSheet(s77x, yb4, F.S77_STUDS, 5, ps4, t_lay, rows_up=True,
                  fills=[(t_lay, 0, 29, "ghost", 0.0), (t_287 - 0.05, 0, F.S77_STUDS, "black", 0.7)]))
    add(Txt("1976", s76x, yb4 + 160, 120, t_lay, rgb=INK, align="left", track=0.03))
    add(Land(s76x + tw("1976", 120, 0.03) + 50, yb4 + 160, 140, F.EARLY[1976], t_14 - 0.02, fmt=lambda v: F.S76_S,
             align="left", rgb=INK, spin_from=t_lay))
    add(Txt("1977", s77x, yb4 + 160, 120, t_lay, rgb=INK, align="left", track=0.03))
    add(Land(s77x + tw("1977", 120, 0.03) + 50, yb4 + 160, 140, F.EARLY[1977], t_287 - 0.02, fmt=lambda v: F.S77_S,
             align="left", rgb=INK, spin_from=t_lay))
    add(Txt(F.UNIT_M, s76x, yb4 + 280, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    x0f = fx + 480
    add(LitTxt("BORROWED  ·  KEPT IT ALIVE", x0f, fy - 590, 110, t_lay, t_alive, rgb=GUM_INK, align="left", track=0.04))
    add(StudSheet(x0f, fy - 545, 4, 4, 130, t_lay, fills=[(t_lay, 0, 4, "dim", 0.0), (t_bw - 0.05, 0, 4, "gum", 0.3)]))
    gx1 = x0f + 4 * 130 + 30
    add(CurveArrow((gx1, fy - 520), (gx1, fy - 395), t_bw + 0.3, bend=-1.9, dur=0.5, width=14, head=56, rgb=GUM_DK))
    add(LitTxt("MUST BE REPAID", x0f, fy - 285, 92, t_lay, t_bw + 0.5, rgb=GUM_INK, align="left", track=0.06))
    pco = 120.0
    cox, coy = x0f, fy - 40
    add(LitTxt("THE COMPANY", cox, coy - 70, 110, t_lay, t_comp, rgb=INK, align="left", track=0.04))
    add(BlockSheet(cox, coy, 6, 3, pco, t_lay, 4, t_piece - 0.05, cut_t=t_piece - 0.02, lift_t=t_piece + 0.15,
                   lift_vec=(40, -40), block_style="dim"))
    add(Txt("FOR SALE", cox + 6 * pco + 60, coy + 95, 110, t_piece + 0.2, rgb=BLUE_DEEP, align="left", track=0.06))
    add(Txt("OWNERSHIP, AS A PICTURE", cox, coy + 3 * pco + 110, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    note("SOURCES: " + F.SRC_IDCH + " (1976)  ·  " + F.SRC_AP81 + " (1977)", fx - 1080, fy + 745, t_lay, align="left",
         max_w=2820)
    vx_, vy_ = ctx.along(4, 5)
    add(Arrow((fx - 1250, fy + 760), (fx - 1250 + vx_ * 520, fy + 760), t_piece + 0.1, dur=0.4, width=20, head=85, rgb=BLUE,
              sfx=True))
    frame(L(52) + 0.45, fx - 10, fy, SW, SH, rot=-0.1, strength=0.28, light=(fx - 900, fy - 100), radius=2700)
    frame(t_287 + 0.2, fx - 15, fy + 5, SW, SH, zoom=Z * 1.012, rot=-0.05, strength=0.28, light=(fx - 400, fy - 200),
          radius=2700)
    frame(L(53) + 0.3, fx - 20, fy + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.28, light=(fx + 900, fy - 350),
          radius=2700)
    frame(t_comp + 0.1, fx - 25, fy + 8, SW, SH, zoom=Z * 1.026, rot=0.05, strength=0.28, light=(fx + 900, fy + 100),
          radius=2800)
    # last key 0.15 s BEFORE the line ends: the camera follows the seam out into the turn
    frame(E(54) - 0.15, fx - 60, fy + 20, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.28, light=(fx + 600, fy + 150),
          radius=2900)
