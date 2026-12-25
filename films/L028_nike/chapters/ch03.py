"""Chapter 3  III · THE WAFFLE IRON  (lines 30-41).  Row 3 (y = 5400), travelled LEFT -> RIGHT: cards 3A..3F at
x = 0, 5400 ... 27,000.

Cards (ctx.st(3, k), k = 0..5 in visiting order):
    A k=0  line 30      P04 (Hayward Field, Eugene) with the blue tag EUGENE, OREGON (on "Eugene"); BILL BOWERMAN /
                        TRACK COACH · KNIGHT'S PARTNER SINCE 1964; a beech last and an awl on the card and three sole
                        sketches inked one by one on "tinkering" (ribs, chevrons, square studs: drawn, an impression)
    B k=1  lines 31-32  1971 · THE KITCHEN EXPERIMENT: a generic waffle iron from above, open; GOAL: MORE GRIP, LESS WEIGHT
                        on "grip"; on "poured" dark urethane spreads over the left plate's pockets; LIQUID URETHANE on
                        "urethane"; on "glued" the lid swings shut (a thud), urethane squeezed out at the seam, and GLUED
                        SHUT appears in blue where the open lid lay;
                        a pinned gift tag A WEDDING PRESENT jolts and RUINED is written on it in blue on "ruined"
    C k=2  lines 33-34  1971–1972 · THE STUDDED SOLE: the iron open again; on "worked" the studded sheet peels off it,
                        travels and lands bigger; its studs pop on "square"; one stud turns BLUE with a ring on "studs":
                        THE UNIT GROWS ×1,000 / ONE STUD = $1 MILLION / IN 1964–65 IT WAS $1,000 (the unit for chapters
                        III-V); right a generic studded sole set in rubber on "Moon": MOON SHOE, 1972 U.S. OLYMPIC TRIALS ·
                        EUGENE on "Olympic"
    D k=3  lines 35-36  the patent drawing (a RECREATION: the patent's own words US 3,793,750 · W. J. BOWERMAN / ATHLETIC
                        SHOE FOR ARTIFICIAL TURF, a studded sole in top and side view) inked on "patent"; right 1972 ·
                        SALES OF ITS OWN SHOES: 1.96 studs set in black rubber and $2.0M on "two" (ONE STUD = $1 MILLION);
                        BOWERMAN'S PATENT, FILED AUG 30, 1972 on "August", GRANTED FEB 26, 1974 on "February" (a tick)
    E k=4  lines 37-38  1973–1974 · IN COURT: 1973 · KNIGHT SUES ONITSUKA (on "breakup"), APR 1974 · A 10-DAY TRIAL (on
                        "ten"); a gavel held over its block strikes on "sided" and FOR KNIGHT / THE JUDGE'S RULING is
                        stamped in blue; right THE SETTLEMENT, ≈ $400,000 on "four" (AS REPORTED BY KGW, PORTLAND), 0.4 of
                        one stud in blue (ONE STUD = $1 MILLION): ≈ 0.4 OF ONE STUD
    F k=5  lines 39-41  1972 AND 1974 · SALES: 1.96 studs vs 5 studs on one scale (ONE STUD = $1 MILLION), the 1974 studs
                        set down and $5M on "five"; 1975 · WAFFLE TRAINER (a generic trainer, a row of black studs under
                        its sole) on "Waffle", IN NIKE'S WORDS: 'FIRST BLOCKBUSTER' on "blockbuster"; ≈ ×2.6 IN TWO YEARS
                        on "exploding"; on "So" an empty CASH slot (five pencil studs) appears, a blue ? lands over it on
                        "why" and pulses on "money", the blue arrow out RIGHT along the seam, into the turn (U3)
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static text. Nothing here is added
after E(41) + 0.4; scene.py adds the turn (U3, J4).
"""
import kit
from kit import Txt
from engine import Print

from items import (BLUE, BLUE_DEEP, INK, MUTE, Arrow, Check, Gavel, InkStamp, LitTxt, Mount, PatentSheet, PeelSheet, Ping, Prop,
                   Ring, Rule, ShoeOutline, SoleSketches, StudSheet, StudSole, SwingTag, Tacks, WaffleIron)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    def photo(key, x, y, w, aspect, t_in, rot):
        h = w / aspect
        add(Mount(x, y, w, h, t_in, rot=rot, pad=36))
        add(Print(key, x, y, w, rot=rot, t_in=t_in, border=0.0, pin=False, sfx=False))
        add(Tacks(x, y, w, h, t_in, rot=rot, inset=8))
        return h

    def tag(text, x, y, t, size=84, left=True):
        tg = kit.Tag(text, 0, 0, size, t, rgb=BLUE, text_rgb=(255, 255, 255))
        tg.x = x + (tg.width(res) / 2 if left else 0)
        tg.y = y
        return add(tg)

    # ================================================================ A  Bowerman in Eugene, tinkering: line 30
    ax, ay = ctx.st(3, 0)
    t_lay = L(30) - 0.6                                  # card A is 5,400 px from J3: laid out before the J hold ends
    t_bill, t_eug, t_tink = W(30, "Bill"), W(30, "Eugene"), W(30, "tinkering")
    pw = 1240
    px_, py_ = ax - 1780 + 70 + pw / 2, ay - 100
    ph = photo("P04", px_, py_, pw, 1024 / 683, t_lay, 0.7)
    tag("EUGENE, OREGON", px_ - pw / 2 + 20, py_ - ph / 2 - 120, t_eug - 0.05, size=92)
    note("PHOTO: HAYWARD FIELD, EUGENE", ax - 1740, py_ + ph / 2 + 150, t_lay, align="left", max_w=1400)
    x0 = ax + 150
    add(LitTxt("BILL BOWERMAN", x0, ay - 450, 180, t_lay, t_bill, rgb=INK, align="left", track=0.03))
    add(LitTxt("TRACK COACH  ·  KNIGHT'S PARTNER SINCE 1964", x0, ay - 330, 92, t_lay, t_bill + 0.3, rgb=MUTE, align="left",
               track=0.06, max_w=1620))
    add(Prop("last", x0 + 300, ay + 60, 560, -24, t_lay))
    add(Prop("awl", x0 + 330, ay + 400, 560, 10, t_lay))
    add(SoleSketches(x0 + 860, ay + 160, 440, 310, t_lay, (t_tink - 0.25, t_tink + 0.1, t_tink + 0.45)))
    add(Txt("DRAWN: AN IMPRESSION, NOT HIS DESIGNS", x0 + 1600, ay + 530, 84, t_lay, rgb=MUTE, align="right", track=0.05))
    note("SOURCES: " + F.SRC_NHS + "  ·  " + F.SRC_NMS, ax - 1740, ay + 745, t_lay, align="left", max_w=3480)
    frame(L(30) + 0.45, ax + 10, ay, SW, SH, rot=0.1, strength=0.28, light=(ax + 600, ay - 300), radius=2600)
    frame(t_eug + 0.1, ax + 15, ay + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(ax - 900, ay - 100), radius=2600)
    frame(t_tink + 0.1, ax + 20, ay + 5, SW, SH, zoom=Z * 1.024, rot=-0.04, strength=0.28, light=(ax + 900, ay + 150),
          radius=2700)
    frame(E(30) - 0.1, ax + 28, ay + 10, SW, SH, zoom=Z * 1.032, rot=-0.12, strength=0.28, light=(ax + 700, ay + 100),
          radius=2800)

    # ================================================================ B  the waffle iron: lines 31-32
    bx, by = ctx.st(3, 1)
    t_lay = L(31) - 0.5
    t_grip, t_pour, t_ure, t_waf = W(31, "grip"), W(31, "poured"), W(31, "urethane"), W(31, "waffle")
    t_glue, t_ruin = W(32, "glued"), W(32, "ruined")
    head("1971  ·  THE KITCHEN EXPERIMENT", bx - 1740, by - 620, t_lay, align="left")
    add(WaffleIron(bx - 500, by - 30, 760, t_lay, pour_t=t_pour - 0.05, shut_t=t_glue - 0.25))
    x0 = bx + 720
    add(LitTxt("GOAL: MORE GRIP, LESS WEIGHT", x0, by - 440, 92, t_lay, t_grip, rgb=MUTE, align="left", track=0.06,
               max_w=1040))
    add(LitTxt("LIQUID URETHANE", x0, by - 280, 150, t_lay, t_ure, rgb=INK, align="left", track=0.03, max_w=1040))
    # on "glued" the words take the place where the open lid lay (a plain Txt: nothing sits over the open plate before)
    add(Txt("GLUED SHUT", bx - 330, by + 90, 200, t_glue + 0.12, rgb=BLUE_DEEP, align="left", track=0.03))
    add(SwingTag(bx + 1300, by + 20, 620, 580, t_lay, lines=[("A WEDDING", 96, INK), ("PRESENT", 96, INK)], hand="RUINED",
                 hand_t=t_ruin, hand_size=150, rot0=-4.0, amp=12.0, jolt_t=t_ruin - 0.05, hand_y=500, hand_font="cond"))
    note("SOURCE: " + F.SRC_NMS, bx - 1740, by + 745, t_lay, align="left", max_w=3480)
    frame(L(31) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.28, light=(bx + 900, by - 350), radius=2600)
    frame(t_pour + 0.1, bx + 15, by + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(bx - 800, by - 50), radius=2500)
    frame(t_waf + 0.1, bx + 20, by + 5, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(bx - 500, by), radius=2700)
    frame(t_glue + 0.3, bx + 25, by + 8, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(bx - 300, by - 100),
          radius=2700)
    frame(t_ruin + 0.2, bx + 30, by + 10, SW, SH, zoom=Z * 1.032, rot=-0.12, strength=0.28, light=(bx + 1000, by + 150),
          radius=2700)
    frame(E(32) - 0.1, bx + 35, by + 10, SW, SH, zoom=Z * 1.036, rot=-0.14, strength=0.28, light=(bx + 600, by + 100),
          radius=2900)

    # ================================================================ C  the studded sole; the unit grows; the Moon Shoe: lines 33-34
    cx, cy = ctx.st(3, 2)
    t_lay = L(33) - 0.5
    t_wk, t_sq, t_st = W(33, "worked"), W(33, "square"), W(33, "studs")
    t_moon, t_oly = W(34, "Moon"), W(34, "Olympic")
    head("1971–1972  ·  THE STUDDED SOLE", cx - 1740, cy - 620, t_lay, align="left")
    iron = add(WaffleIron(cx - 1080, cy + 150, 480, t_lay, cured=True, peel_t=t_wk))
    gx, gy, gp, gn = iron.grid(-1)
    p1 = 112.0
    shx, shy = cx - 300, cy - 500
    peel = add(PeelSheet(gx, gy, shx, shy, gn, gn, gp, p1, t_lay, t_wk, pop_t=t_sq - 0.05, unit_t=t_st + 0.12, hi_i=0))
    ux, uy = peel.cell(0)
    add(Ring(ux, uy, p1 * 0.78, t_st + 0.12, width=12, rgb=BLUE, dur=0.35))
    yb = shy + gn * p1
    # the unit's words appear once the sheet has landed (laid out earlier they would sit under its flight)
    add(Txt("THE UNIT GROWS ×" + f"{F.UNIT_GROWS:,}", shx, yb + 120, 92, t_st + 0.05, rgb=MUTE, align="left", track=0.06))
    add(Txt(F.UNIT_M, shx, yb + 270, 150, t_st + 0.15, rgb=BLUE_DEEP, align="left", track=0.03))
    add(Txt("IN 1964–65 IT WAS " + F.UNIT_FROM_S, shx, yb + 375, 84, t_st + 0.4, rgb=MUTE, align="left", track=0.06))
    x0 = cx + 620
    add(StudSole(cx + 1180, cy - 260, 1000, t_lay, t_moon - 0.05, rot=90.0, cell=74))
    add(LitTxt("MOON SHOE", x0, cy + 120, 170, t_lay, t_moon, rgb=INK, align="left", track=0.03))
    add(LitTxt("1972 U.S. OLYMPIC TRIALS  ·  EUGENE", x0, cy + 240, 92, t_lay, t_oly, rgb=MUTE, align="left", track=0.06,
               max_w=1140))
    note("SOURCE: " + F.SRC_NMS, cx - 1740, cy + 745, t_lay, align="left", max_w=3480)
    frame(L(33) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.28, light=(cx - 700, cy - 50), radius=2600)
    frame(t_st + 0.3, cx + 15, cy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(cx - 100, cy - 50), radius=2600)
    frame(L(34) + 0.3, cx + 20, cy + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.28, light=(cx + 900, cy - 150), radius=2600)
    frame(t_oly + 0.1, cx + 25, cy + 8, SW, SH, zoom=Z * 1.028, rot=-0.08, strength=0.28, light=(cx + 900, cy + 50), radius=2700)
    frame(E(34) - 0.1, cx + 30, cy + 10, SW, SH, zoom=Z * 1.034, rot=-0.14, strength=0.28, light=(cx + 400, cy), radius=2900)

    # ================================================================ D  1972 sales; the patent: lines 35-36
    dx, dy = ctx.st(3, 3)
    t_lay = L(35) - 0.5
    t_prod, t_2 = W(35, "products"), W(35, "two")
    t_pat, t_aug, t_feb, t_74 = W(36, "patent"), W(36, "August"), W(36, "February"), W(36, "seventy")
    add(PatentSheet(dx - 1110, dy - 10, 1200, 1440, t_lay, t_pat - 0.05,
                    header=[(F.PAT_NO + "  ·  " + F.PAT_BY, 84), (F.PAT_TITLE, 84)],
                    note=F.RECREATION, rot=-1.2, note_size=84))
    x0 = dx - 300
    add(LitTxt("SALES OF ITS OWN SHOES", x0, dy - 600, 92, t_lay, t_prod, rgb=MUTE, align="left", track=0.06))
    add(Txt("1972", x0, dy - 300, 160, t_lay, rgb=INK, align="left", track=0.03))
    pz = 250.0
    sx72 = x0 + 400
    add(StudSheet(sx72, dy - 530, F.S72_STUDS, 2, pz, t_lay,
                  fills=[(t_lay, 0, 2, "ghost", 0.0), (t_2 - 0.05, 0, F.S72_STUDS, "black", 0.2)]))
    add(Land(sx72 + 2 * pz + 90, dy - 300, 250, F.EARLY[1972], t_2 - 0.02, fmt=lambda v: F.S72_S, align="left", rgb=INK,
             spin_from=t_lay))
    add(Txt(F.UNIT_M, sx72, dy - 170, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    # the patent: a dated span, filed -> granted (the line draws on between the two words)
    add(LitTxt("BOWERMAN'S PATENT", x0, dy + 40, 140, t_lay, t_pat, rgb=INK, align="left", track=0.04))
    ya, xa, xb = dy + 270, x0 + 60, dx + 1640
    add(Rule((xa, ya), (xb, ya), t_lay, dur=0.01, width=10, rgb=(196, 180, 146), dash=(30, 22)))
    add(Rule((xa, ya), (xb, ya), t_aug + 0.1, dur=max(0.3, t_feb - t_aug - 0.1), width=12, rgb=BLUE))
    add(Ring(xa, ya, 34, t_aug - 0.05, width=12, rgb=INK, dur=0.25))
    add(Ring(xb, ya, 34, t_feb - 0.05, width=12, rgb=BLUE, dur=0.25))
    add(LitTxt("FILED", xa - 30, ya - 70, 100, t_lay, t_aug, rgb=INK, align="left", track=0.06))
    add(LitTxt(F.PAT_FILED_D, xa - 30, ya + 150, 110, t_lay, t_aug, rgb=INK, align="left", track=0.05))
    add(LitTxt("GRANTED", xb + 30, ya - 70, 100, t_lay, t_feb, rgb=BLUE_DEEP, align="right", track=0.06))
    add(LitTxt(F.PAT_GRANTED_D, xb + 30, ya + 150, 110, t_lay, t_feb, rgb=BLUE_DEEP, align="right",
               track=0.05))
    add(Check(xb - tw(F.PAT_GRANTED_D, 110, 0.05) - 90, ya + 110, 110, t_74 + 0.1, rgb=BLUE_DEEP, sfx=True))
    note("SOURCE: " + F.SRC_IDCH + " (1972)", dx - 400, dy + 650, t_lay, align="left", max_w=2140)
    note("SOURCE: " + F.PAT_NO.replace("US ", "US PATENT "), dx - 400, dy + 745, t_lay, align="left", max_w=2140)
    frame(L(35) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.28, light=(dx + 500, dy - 350), radius=2600)
    frame(t_2 + 0.2, dx + 15, dy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(dx + 400, dy - 300), radius=2600)
    frame(L(36) + 0.2, dx + 20, dy + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.28, light=(dx - 800, dy), radius=2700)
    frame(t_feb + 0.1, dx + 25, dy + 8, SW, SH, zoom=Z * 1.028, rot=-0.08, strength=0.28, light=(dx + 300, dy + 250), radius=2700)
    frame(E(36) - 0.1, dx + 30, dy + 10, SW, SH, zoom=Z * 1.034, rot=-0.14, strength=0.28, light=(dx, dy + 100), radius=3000)

    # ================================================================ E  the lawsuit, the ruling, the settlement: lines 37-38
    ex, ey = ctx.st(3, 4)
    t_lay = L(37) - 0.5
    t_brk, t_ten, t_sid = W(37, "breakup"), W(37, "ten"), W(37, "sided")
    t_por, t_set, t_400 = W(38, "Portland"), W(38, "settlement"), W(38, "four")
    head("1973–1974  ·  IN COURT", ex - 1740, ey - 620, t_lay, align="left")
    add(LitTxt(f"{F.SUIT_YEAR}  ·  KNIGHT SUES ONITSUKA", ex - 1740, ey - 470, 110, t_lay, t_brk, rgb=INK, align="left",
               track=0.04))
    add(LitTxt(f"{F.TRIAL_S}  ·  A {F.TRIAL_DAYS}-DAY TRIAL", ex - 1740, ey - 345, 110, t_lay, t_ten, rgb=INK, align="left",
               track=0.04))
    add(Gavel(ex - 1180, ey + 200, 380, t_lay, t_sid - 0.02))
    add(InkStamp(ex - 440, ey + 210, "FOR KNIGHT", 150, t_sid + 0.12, rot=-7.0, sub="THE JUDGE'S RULING", sub_size=78, seed=7))
    x0 = ex + 300
    add(LitTxt("THE SETTLEMENT", x0, ey - 470, 130, t_lay, t_set, rgb=INK, align="left", track=0.04))
    add(Land(x0, ey - 260, 220, F.SETTLEMENT, t_400 - 0.02, fmt=lambda v: F.SETTLE_S, align="left", rgb=BLUE_DEEP,
             spin_from=t_lay))
    add(LitTxt(F.SRC_KGW, x0, ey - 150, 84, t_lay, t_por, rgb=MUTE, align="left", track=0.05))
    add(StudSheet(x0, ey - 30, 1, 1, 440, t_lay,
                  fills=[(t_lay, 0, 1, "ghost", 0.0), (t_400 + 0.1, 0, F.SETTLE_STUDS, "blue", 0.25)]))
    add(LitTxt(F.SETTLE_OF_S, x0 + 540, ey + 170, 130, t_lay, t_400 + 0.25, rgb=BLUE_DEEP, align="left", track=0.04))
    add(Txt(F.UNIT_M, x0 + 540, ey + 290, 92, t_lay, rgb=MUTE, align="left", track=0.06))
    note("SOURCES: " + F.SRC_KGW + " (THE SUIT, THE TRIAL, THE RULING, THE SETTLEMENT)", ex - 1740, ey + 745, t_lay,
         align="left", max_w=3480)
    frame(L(37) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.28, light=(ex - 800, ey - 350), radius=2600)
    frame(t_ten + 0.1, ex + 15, ey + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(ex - 800, ey - 100), radius=2600)
    frame(t_sid + 0.3, ex + 20, ey + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.28, light=(ex - 800, ey + 150), radius=2700)
    frame(L(38) + 0.2, ex + 25, ey + 8, SW, SH, zoom=Z * 1.028, rot=-0.08, strength=0.28, light=(ex + 800, ey - 200),
          radius=2700)
    frame(E(38) - 0.1, ex + 30, ey + 10, SW, SH, zoom=Z * 1.034, rot=-0.14, strength=0.28, light=(ex + 800, ey), radius=2900)

    # ================================================================ F  sales explode, cash does not: lines 39-41
    fx, fy = ctx.st(3, 5)
    t_lay = L(39) - 0.5
    t_5 = W(39, "five")
    t_waf, t_blk = W(40, "Waffle"), W(40, "blockbuster")
    t_exp, t_so, t_why, t_mon = W(41, "exploding"), W(41, "So"), W(41, "why"), W(41, "money")
    head("1972 AND 1974  ·  SALES", fx - 1740, fy - 620, t_lay, align="left")
    ps = 170.0
    xs = fx - 1450
    add(Txt("1972", fx - 1740, fy - 360, 120, t_lay, rgb=INK, align="left", track=0.03))
    add(StudSheet(xs, fy - 490, F.S72_STUDS, 5, ps, t_lay, fills=[(t_lay, 0, 2, "black", 0.0)], sfx=False))
    add(Txt(F.S72_S, xs + 2 * ps + 70, fy - 360, 120, t_lay, rgb=INK, align="left", track=0.03))
    add(Txt("1974", fx - 1740, fy - 120, 120, t_lay, rgb=INK, align="left", track=0.03))
    add(StudSheet(xs, fy - 250, F.S74_STUDS, 5, ps, t_lay,
                  fills=[(t_lay, 0, 5, "ghost", 0.0), (t_5 - 0.05, 0, F.S74_STUDS, "black", 0.45)]))
    add(Land(xs + 5 * ps + 80, fy - 100, 170, F.EARLY[1974], t_5 - 0.02, fmt=lambda v: F.S74_S, align="left", rgb=INK,
             spin_from=t_lay))
    add(Txt(F.UNIT_M, xs, fy + 30, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    add(Land(fx - 1740, fy + 260, 150, F.X72_74, t_exp - 0.02, fmt=lambda v: F.X74_S + " IN TWO YEARS", align="left",
             rgb=BLUE_DEEP, spin_from=t_lay))
    x0 = fx + 300
    add(ShoeOutline(fx + 1020, fy - 300, 960, t_lay, lit_t=t_waf - 0.05, waffle=True))
    add(LitTxt(f"{F.TRAINER_YEAR}  ·  WAFFLE TRAINER", x0, fy - 100, 120, t_lay, t_waf, rgb=INK, align="left", track=0.04))
    add(LitTxt("IN NIKE'S WORDS: 'FIRST BLOCKBUSTER'", x0, fy + 5, 92, t_lay, t_blk, rgb=MUTE, align="left", track=0.05,
               max_w=1400))
    add(Txt("CASH", x0, fy + 480, 130, t_so - 0.1, rgb=BLUE_DEEP, align="left", track=0.06))
    sx_c = x0 + 470
    add(StudSheet(sx_c, fy + 365, 5, 5, 130, t_so - 0.1, fills=[(t_so - 0.1, 0, 5, "ghost", 0.3)], sfx=False))
    add(Txt("?", sx_c + 325, fy + 345, 300, t_why - 0.03, rgb=BLUE_DEEP))     # the ? over the empty slot, on "why"
    add(Ping(sx_c + 325, fy + 240, t_mon - 0.03, r=200))                       # and a pulse on "money"
    note("SOURCE (SALES): " + F.SRC_IDCH, fx - 1740, fy + 650, t_lay, align="left", max_w=2900)
    note("SOURCE (THE TRAINER): " + F.SRC_NMS, fx - 1740, fy + 745, t_lay, align="left", max_w=2900)
    vx_, vy_ = ctx.along(3, 5)
    add(Arrow((fx + 1250, fy + 760), (fx + 1250 + vx_ * 520, fy + 760), t_mon + 0.05, dur=0.45, width=20, head=85, rgb=BLUE,
              sfx=True))
    frame(L(39) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.28, light=(fx - 800, fy - 250), radius=2600)
    frame(L(40) + 0.3, fx + 15, fy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(fx + 900, fy - 250), radius=2600)
    frame(t_blk + 0.2, fx + 20, fy + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.28, light=(fx + 800, fy - 100), radius=2700)
    frame(t_exp + 0.2, fx + 25, fy + 8, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(fx - 600, fy + 100), radius=2800)
    # last key 0.15 s BEFORE the line ends: the camera follows the seam out into the turn
    frame(E(41) - 0.15, fx + 60, fy + 20, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.28, light=(fx + 900, fy + 300), radius=2900)
