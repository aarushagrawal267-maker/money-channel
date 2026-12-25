"""Chapter 2  II · THE BREAKUP, AND A $35 LOGO  (lines 19-29).  Row 2 (y = 2700), travelled RIGHT -> LEFT: cards 2A..2F at
x = 27,000, 21,600 ... 0.

Cards (ctx.st(2, k), k = 0..5 in visiting order):
    A k=0  lines 19-20  1971 · THE OFFER: the company as a sheet of 100 grey studs (ONE STUD = 1% OF THE COMPANY), still
                        tied by 1F's blue threads to ONITSUKA · JAPAN (the only supplier). On "fifty-one" 51 studs turn
                        blue, a cut line runs round them, 51% lands (ONITSUKA'S OFFER · 51 OF 100 STUDS · AS REPORTED BY
                        KGW · FROM THE LAWSUIT'S RECORDS) and the block lifts toward Onitsuka (a dashed arrow). On
                        "ending" a round knife cuts the threads (they fall slack and fade), the block settles back and
                        the ONITSUKA chip goes pale; on "factories" new threads run to three FACTORY chips (OWN
                        FACTORIES): one source becomes several (callback of 1F)
    B k=1  lines 21-22  FROM 1971 · FINANCING: a gum-leather tag NISSHO IWAI / TRADING HOUSE · JAPAN (gum = borrowed money;
                        chapter IV brings it back) lit on "Nissho"; CREDIT FOR ITS SHOE ORDERS; three orders (shoe-pair
                        icons) set down and stamped FINANCED in gum ink on "financing". Right: THE BRAND / NOT YET NAMED
                        (on "brand") and a dark leather brand tag with a pencil layout (a dashed box, corner ticks, the
                        pencil word NAME) and an empty brass die lying face up beside it: a gap left on purpose
    C k=2  lines 23-24  1971 · THE LOGO: the invoice (a RECREATION, bigger than 1A's; no logo drawn); CAROLYN DAVIDSON on
                        "Carolyn", DESIGN STUDENT · PORTLAND STATE on "design", the chip KNIGHT TAUGHT ACCOUNTING THERE
                        (callback of 1F) on "Knight"; $35 written on the invoice and landed big in blue on "thirty-five",
                        HER FEE FOR THE LOGO · 1971 · NIKE'S ACCOUNT · INVOICE: RECREATION
    D k=3  lines 25-26  P01 (the logo on a Nike store sign: the only Swoosh, in a credited photo) with the blue tag
                        KNIGHT'S VERDICT · NIKE'S ACCOUNT on "verdict" (the quote is spoken, never typed); right THE NAME
                        and the brand tag again: on "Nike" a brass die strikes it and leaves NIKE in plain serif type in
                        cream foil; IN GREEK MYTH / THE GODDESS NIKE = VICTORY on "goddess" / "victory"
    E k=4  lines 27-28  THE FIRST NIKE SHOE: a generic football boot drawn as a pattern (pencil; no stripes, no logo);
                        MEXICO · NIKE'S ARCHIVE on "Mexico"; a pencil running shoe inked on "running" and struck through
                        in blue on "shoe"; on "soccer" SOCCER BOOT lights, the boot is inked and its studs pressed in
                        black rubber; a paper price tag swings in and $16.95 lands on it, written by hand, on "sixteen"
    F k=5  line 29      THE PIECES SO FAR: three places: the NIKE tag (NAME, a tick on "name"), the $35 invoice
                        (LOGO, a tick on "logo"), an empty dashed sole (THE SHOE) with a blue ? on "nobody"; from "idea"
                        a pencil grid of square studs draws inside the empty sole (the tease of chapter III); on "kitchen"
                        the blue arrow points out LEFT along the seam, into the turn (U2)
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static text. Nothing here is added
after E(29) + 0.4; scene.py adds the turn (U2, J3).
"""
import kit
from kit import Txt
from engine import Print

from items import (BLUE, BLUE_DEEP, GUM, GUM_INK, INK, MUTE, Arrow, BlockSheet, BootPattern, BrandTag, Check, Chip, InkStamp,
                   Invoice, LeatherTag, LitTxt, Mount, PairRow, Rule, ShoeOutline, SoleSlot, SwingTag, Tacks, Threads,
                   RoundKnife)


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

    # ================================================================ A  the offer, and the threads cut: lines 19-20
    ax, ay = ctx.st(2, 0)
    t_lay = L(19) - 0.6                                  # card A is 5,400 px from J2: laid out before the J hold ends
    t_rec, t_oni, t_51, t_pct = W(19, "records"), W(19, "Onitsuka"), W(19, "fifty"), W(19, "percent")
    t_end, t_fac = W(20, "ending"), W(20, "factories")
    head("1971  ·  THE OFFER", ax - 1740, ay - 620, t_lay, align="left")
    x0 = ax - 1740
    add(Land(x0, ay - 230, 300, F.OWN_SHARE_OFFER, t_51 - 0.02, fmt=lambda v: F.OFFER_S, align="left", rgb=BLUE_DEEP,
             spin_from=t_lay))
    add(LitTxt("ONITSUKA'S OFFER", x0, ay - 70, 130, t_lay, t_oni, rgb=INK, align="left", track=0.04))
    add(LitTxt(F.OFFER_OF_S, x0, ay + 50, 100, t_lay, t_51 + 0.2, rgb=INK, align="left", track=0.06))
    add(LitTxt(F.SRC_KGW, x0, ay + 330, 84, t_lay, t_rec, rgb=MUTE, align="left", track=0.05, max_w=1080))
    add(LitTxt("FROM THE LAWSUIT'S RECORDS", x0, ay + 430, 84, t_lay, t_rec + 0.15, rgb=MUTE, align="left", track=0.05))
    # the company: 100 studs, ONE STUD = 1% OF THE COMPANY
    p = 100.0
    sx, sy = ax - 560, ay - 500
    sheet = add(BlockSheet(sx, sy, 10, 10, p, t_lay, F.OFFER_STUDS, t_51 - 0.05, cut_t=t_51 + 0.2, lift_t=t_pct + 0.05,
                           drop_t=t_end - 0.05, lift_vec=(70, -60)))
    add(Txt(F.UNIT_PCT, sx, sy + 10 * p + 120, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    edge = [(sx + 10 * p + 6, sy + (r + 0.5) * p) for r in range(10)]
    # 1F's threads to the one supplier, cut on "ending"
    ox, oy = ax + 1310, ay - 380
    add(Threads(edge, (ox - 450, oy), t_lay, spread=0.0, width=8, sag=50, cut_t=t_end + 0.02, cut_u=0.42, sfx=False))
    add(Chip(ox, oy, 900, 170, t_lay, t_lay, "ONITSUKA  ·  JAPAN", size=100, off_t=t_end + 0.1, sfx=False))
    add(Txt("THE ONLY SUPPLIER", ox - 450, oy + 190, 84, t_lay, rgb=MUTE, align="left", track=0.06, t_out=t_end + 0.1))
    add(Arrow((sx + 10 * p + 100, sy - 60), (ox - 470, oy - 150), t_pct + 0.25, dur=0.4, width=14, head=60, rgb=BLUE,
              dash=(36, 24), t_out=t_end - 0.1))
    add(RoundKnife((ax + 610, ay - 560), (ax + 610, ay + 560), t_end - 0.12, dur=0.32, s=150))
    # own factories: new threads from the sheet to three chips
    fys = (ay + 90, ay + 290, ay + 490)
    add(LitTxt("OWN FACTORIES", ox - 450, ay - 40, 110, t_lay, t_fac, rgb=BLUE_DEEP, align="left", track=0.05))
    groups = ((0, 4), (3, 7), (6, 10))
    for k, (fy_, (lo, hi)) in enumerate(zip(fys, groups)):
        add(Threads(edge[lo:hi], (ox - 450, fy_), t_fac - 0.1 + 0.08 * k, spread=0.2, width=7, sag=60, sfx=(k == 0)))
        add(Chip(ox, fy_, 900, 150, t_lay, t_fac + 0.1 + 0.08 * k, "FACTORY", size=92, sfx=(k == 0)))
    note("SOURCES: " + F.SRC_KGW + " (THE OFFER)  ·  " + F.SRC_IDCH, x0, ay + 745, t_lay, align="left", max_w=3480)
    frame(L(19) + 0.45, ax - 10, ay, SW, SH, rot=-0.1, strength=0.28, light=(ax - 900, ay - 250), radius=2600)
    frame(t_oni + 0.2, ax - 15, ay + 5, SW, SH, zoom=Z * 1.008, rot=-0.06, strength=0.28, light=(ax + 200, ay - 250),
          radius=2600)
    frame(t_51 + 0.3, ax - 20, ay + 5, SW, SH, zoom=Z * 1.016, rot=-0.02, strength=0.28, light=(ax - 500, ay - 200),
          radius=2700)
    frame(L(20) + 0.3, ax - 25, ay + 8, SW, SH, zoom=Z * 1.022, rot=0.04, strength=0.28, light=(ax + 500, ay - 250),
          radius=2700)
    frame(t_fac + 0.1, ax - 30, ay + 10, SW, SH, zoom=Z * 1.03, rot=0.1, strength=0.28, light=(ax + 900, ay + 150),
          radius=2800)
    frame(E(20) - 0.1, ax - 35, ay + 10, SW, SH, zoom=Z * 1.034, rot=0.14, strength=0.28, light=(ax + 600, ay + 200),
          radius=2900)

    # ================================================================ B  Nissho Iwai's financing; the brand not yet named: lines 21-22
    bx, by = ctx.st(2, 1)
    t_lay = L(21) - 0.5
    t_nis, t_fin = W(21, "Nissho"), W(21, "financing")
    t_br = W(22, "brand")
    head("FROM 1971  ·  FINANCING", bx - 1740, by - 620, t_lay, align="left")
    add(LeatherTag(bx - 1200, by - 330, 1080, 320, t_lay, t_nis - 0.05,
                   lines=[("NISSHO IWAI", 140), ("TRADING HOUSE  ·  JAPAN", 84)]))
    add(LitTxt("CREDIT FOR ITS SHOE ORDERS", bx - 1740, by - 60, 100, t_lay, t_fin, rgb=GUM_INK, align="left", track=0.05))
    for k, ry in enumerate((by + 110, by + 300, by + 490)):
        add(PairRow(bx - 1650, ry, 6, 110, t_lay, t_fin + 0.05 + 0.15 * k, pitch=125, dur=0.3, sfx=(k == 0)))
        add(Txt("ORDER", bx - 900, ry + 30, 84, t_lay, rgb=MUTE, align="left", track=0.08))
        add(InkStamp(bx - 430, ry - 5, "FINANCED", 84, t_fin + 0.25 + 0.15 * k, rot=-7 + 3 * k, rgb=GUM_INK, seed=k + 3,
                     shake=(k == 0), sfx=(k == 0)))
    add(LitTxt("THE BRAND", bx + 200, by - 520, 140, t_lay, t_br, rgb=INK, align="left", track=0.04))
    add(LitTxt("NOT YET NAMED", bx + 200, by - 410, 92, t_lay, t_br + 0.15, rgb=MUTE, align="left", track=0.08))
    add(BrandTag(bx + 840, by + 140, 1240, 560, t_lay, die="bed", die_off=(560, -560)))
    note("SOURCE: " + F.SRC_IDCH + " (FINANCING FROM 1971)", bx - 1740, by + 745, t_lay, align="left", max_w=3480)
    frame(L(21) + 0.45, bx - 10, by, SW, SH, rot=-0.1, strength=0.28, light=(bx - 900, by - 250), radius=2500)
    frame(t_fin + 0.2, bx - 15, by + 5, SW, SH, zoom=Z * 1.012, rot=-0.05, strength=0.28, light=(bx - 900, by + 200), radius=2500)
    frame(L(22) + 0.15, bx - 20, by + 5, SW, SH, zoom=Z * 1.022, rot=0.04, strength=0.28, light=(bx + 900, by - 100), radius=2500)
    frame(E(22) - 0.1, bx - 25, by + 8, SW, SH, zoom=Z * 1.03, rot=0.1, strength=0.28, light=(bx + 900, by), radius=2600)

    # ================================================================ C  the logo, and its $35 invoice: lines 23-24
    cx, cy = ctx.st(2, 2)
    t_lay = L(23) - 0.5
    t_car, t_des, t_kn = W(23, "Carolyn"), W(23, "design"), W(23, "Knight")
    t_inv, t_35 = W(24, "invoice"), W(24, "thirty")
    head("1971  ·  THE LOGO", cx - 1740, cy - 620, t_lay, align="left")
    add(Invoice(cx - 900, cy + 30, 1300, 980, t_lay, t_35 - 0.05, amount=F.SWOOSH_S, rot=-3.0, ring_t=t_35 + 0.35))
    x0 = cx + 100
    add(LitTxt("CAROLYN DAVIDSON", x0, cy - 420, 170, t_lay, t_car, rgb=INK, align="left", track=0.03))
    add(LitTxt("DESIGN STUDENT  ·  PORTLAND STATE", x0, cy - 300, 92, t_lay, t_des, rgb=MUTE, align="left", track=0.06))
    add(Chip(x0 + 800, cy - 90, 1600, 150, t_lay, t_kn - 0.05, "KNIGHT TAUGHT ACCOUNTING THERE", size=88))
    add(Land(x0, cy + 370, 270, F.SWOOSH_FEE, t_35 - 0.02, fmt=lambda v: F.SWOOSH_S, align="left", rgb=BLUE_DEEP,
             spin_from=t_lay))
    x1 = x0 + tw(F.SWOOSH_S, 270, 0.03) + 90
    add(LitTxt("HER FEE FOR THE LOGO", x1, cy + 200, 100, t_lay, t_inv, rgb=INK, align="left", track=0.05))
    add(LitTxt("1971  ·  NIKE'S ACCOUNT", x1, cy + 295, 84, t_lay, t_inv + 0.15, rgb=MUTE, align="left", track=0.06))
    add(LitTxt("INVOICE: " + F.RECREATION, x1, cy + 385, 84, t_lay, t_inv + 0.25, rgb=MUTE, align="left", track=0.06))
    note("SOURCE: " + F.SRC_NSW, cx - 1740, cy + 745, t_lay, align="left", max_w=3480)
    frame(L(23) + 0.45, cx - 10, cy, SW, SH, rot=-0.1, strength=0.28, light=(cx + 800, cy - 350), radius=2500)
    frame(t_kn + 0.1, cx - 15, cy + 5, SW, SH, zoom=Z * 1.012, rot=-0.05, strength=0.28, light=(cx + 800, cy - 200), radius=2500)
    frame(L(24) + 0.1, cx - 20, cy + 5, SW, SH, zoom=Z * 1.022, rot=0.04, strength=0.28, light=(cx - 200, cy + 150), radius=2700)
    frame(E(24) - 0.1, cx - 25, cy + 8, SW, SH, zoom=Z * 1.03, rot=0.1, strength=0.28, light=(cx, cy + 150), radius=2800)

    # ================================================================ D  the verdict (P01), and the name stamped: lines 25-26
    dx, dy = ctx.st(2, 3)
    t_lay = L(25) - 0.5
    t_ver = W(25, "verdict")
    t_nike, t_god, t_vic = W(26, "Nike"), W(26, "goddess"), W(26, "victory")
    pw = 1240
    px_, py_ = dx - 1780 + 70 + pw / 2, dy - 100
    ph = photo("P01", px_, py_, pw, 1023 / 687, t_lay, -0.6)
    tag("KNIGHT'S VERDICT  ·  NIKE'S ACCOUNT", px_ - pw / 2 + 20, py_ - ph / 2 - 120, t_ver - 0.05, size=92)
    note("PHOTO: THE LOGO TODAY, ON A NIKE STORE SIGN", dx - 1740, py_ + ph / 2 + 150, t_lay, align="left", max_w=1400)
    x0 = dx + 150
    add(LitTxt("THE NAME", x0, dy - 560, 110, t_lay, t_nike - 0.3, rgb=MUTE, align="left", track=0.08))
    add(BrandTag(dx + 930, dy - 150, 1300, 600, t_lay, stamp_t=t_nike - 0.02, text="NIKE"))
    add(LitTxt("IN GREEK MYTH", x0, dy + 340, 92, t_lay, t_god - 0.1, rgb=MUTE, align="left", track=0.08))
    g_s = "THE GODDESS NIKE ="
    add(LitTxt(g_s, x0, dy + 480, 120, t_lay, t_god, rgb=INK, align="left", track=0.04))
    add(LitTxt("VICTORY", x0 + tw(g_s, 120) + 50, dy + 480, 120, t_lay, t_vic, rgb=BLUE_DEEP, align="left", track=0.04))
    note("SOURCE: " + F.SRC_NSW + " (THE QUOTE)", dx - 1740, dy + 745, t_lay, align="left", max_w=3480)
    frame(L(25) + 0.45, dx - 10, dy, SW, SH, rot=-0.1, strength=0.28, light=(dx - 900, dy - 200), radius=2500)
    frame(W(25, "grow"), dx - 15, dy + 5, SW, SH, zoom=Z * 1.012, rot=-0.05, strength=0.28, light=(dx - 800, dy - 100),
          radius=2600)
    frame(L(26) + 0.2, dx - 20, dy + 5, SW, SH, zoom=Z * 1.022, rot=0.04, strength=0.28, light=(dx + 900, dy - 150),
          radius=2600)
    frame(E(26) - 0.1, dx - 25, dy + 8, SW, SH, zoom=Z * 1.03, rot=0.1, strength=0.28, light=(dx + 900, dy + 150), radius=2700)

    # ================================================================ E  the first shoe: lines 27-28
    ex, ey = ctx.st(2, 4)
    t_lay = L(27) - 0.5
    t_mex, t_run, t_shoe = W(27, "Mexico"), W(27, "running"), W(27, "shoe", nth=1)
    t_soc, t_16 = W(28, "soccer"), W(28, "sixteen")
    head("THE FIRST NIKE SHOE", ex - 1740, ey - 620, t_lay, align="left")      # no year: the archive's note gives none
    add(BootPattern(ex - 860, ey + 180, 1700, t_lay, t_soc - 0.1, stud_t=t_soc + 0.45))
    x0 = ex + 250
    add(LitTxt("SOCCER BOOT", x0, ey - 400, 180, t_lay, t_soc, rgb=INK, align="left", track=0.03))
    add(LitTxt("MEXICO  ·  NIKE'S ARCHIVE", x0, ey - 285, 92, t_lay, t_mex, rgb=MUTE, align="left", track=0.06))
    rx, ry = ex + 640, ey + 180
    add(ShoeOutline(rx, ry, 640, t_lay, lit_t=t_run - 0.05))
    add(LitTxt("RUNNING SHOE", rx, ry + 140, 92, t_lay, t_run, rgb=MUTE, align="center", track=0.06))
    add(Rule((rx - 300, ry - 230), (rx + 300, ry + 20), t_shoe + 0.02, dur=0.18, width=18, rgb=BLUE))
    add(Rule((rx - 300, ry + 20), (rx + 300, ry - 230), t_shoe + 0.14, dur=0.18, width=18, rgb=BLUE))
    add(SwingTag(ex + 1370, ey - 150, 600, 520, t_16 - 0.45, lines=[("PRICE", 96, MUTE)], hand=F.FIRST_SHOE_TAG,
                 hand_t=t_16 - 0.02, hand_size=190, rot0=4.0, amp=16.0, hand_font="cond"))
    note("SOURCE: " + F.SRC_NSW + " (NIKE'S ARCHIVE)", ex - 1740, ey + 745, t_lay, align="left", max_w=3480)
    frame(L(27) + 0.45, ex - 10, ey, SW, SH, rot=-0.1, strength=0.28, light=(ex - 200, ey - 250), radius=2700)
    frame(t_mex + 0.1, ex - 15, ey + 5, SW, SH, zoom=Z * 1.01, rot=-0.06, strength=0.28, light=(ex + 600, ey - 250),
          radius=2600)
    frame(t_run + 0.2, ex - 20, ey + 5, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(ex + 600, ey + 100),
          radius=2600)
    frame(L(28) + 0.3, ex - 25, ey + 8, SW, SH, zoom=Z * 1.025, rot=0.04, strength=0.28, light=(ex - 700, ey), radius=2700)
    frame(t_16 + 0.2, ex - 30, ey + 10, SW, SH, zoom=Z * 1.03, rot=0.1, strength=0.28, light=(ex + 600, ey - 50), radius=2900)
    frame(E(28) - 0.1, ex - 35, ey + 10, SW, SH, zoom=Z * 1.034, rot=0.14, strength=0.28, light=(ex + 200, ey), radius=3000)

    # ================================================================ F  the pieces so far; the shoe still missing: line 29
    fx, fy = ctx.st(2, 5)
    t_lay = L(29) - 0.5
    t_name, t_logo, t_shoe2, t_nob = W(29, "name"), W(29, "logo"), W(29, "shoe"), W(29, "nobody")
    t_kit = W(29, "kitchen")
    head("THE PIECES SO FAR", fx - 1740, fy - 620, t_lay, align="left")
    s1, s2, s3 = fx - 1100, fx + 40, fx + 1200
    yl = fy + 450
    add(BrandTag(s1 + 50, fy - 130, 1120, 510, t_lay, text="NIKE", stamped=True))
    add(Invoice(s2, fy - 120, 800, 600, t_lay, t_lay, amount=F.SWOOSH_S, rot=3.0, note="", sfx=False))
    add(SoleSlot(s3, fy - 110, 960, t_lay, grid_t=W(29, "idea"), cell=72))      # drawn in on "That idea ...", done by "kitchen"
    add(Txt("?", s3, fy + 60, 380, t_nob - 0.05, rgb=BLUE_DEEP))
    for (sx_, lab, t_) in ((s1, "NAME", t_name), (s2, "LOGO", t_logo)):
        add(LitTxt(lab, sx_, yl, 130, t_lay, t_, rgb=INK, align="center", track=0.08))
        add(Check(sx_ + tw(lab, 130, 0.08) / 2 + 110, yl - 45, 120, t_ + 0.05, rgb=BLUE_DEEP, sfx=True))
    add(LitTxt("THE SHOE", s3, yl, 130, t_lay, t_shoe2, rgb=INK, align="center", track=0.08))
    add(Txt(F.SWOOSH_S + "  ·  INVOICE: " + F.RECREATION, s2, yl + 110, 84, t_lay, rgb=MUTE, track=0.06))
    note("SOURCES: " + F.SRC_NSW + "  ·  " + F.SRC_NMS, fx - 1080, fy + 745, t_lay, align="left", max_w=2820)
    vx_, vy_ = ctx.along(2, 5)
    add(Arrow((fx - 1250, fy + 760), (fx - 1250 + vx_ * 520, fy + 760), t_kit + 0.05, dur=0.45, width=20, head=85, rgb=BLUE,
              sfx=True))
    frame(L(29) + 0.45, fx - 10, fy, SW, SH, rot=-0.1, strength=0.28, light=(fx - 1000, fy - 150), radius=2600)
    frame(t_logo + 0.15, fx - 15, fy + 5, SW, SH, zoom=Z * 1.012, rot=-0.05, strength=0.28, light=(fx - 300, fy - 150),
          radius=2600)
    frame(t_nob + 0.2, fx - 20, fy + 5, SW, SH, zoom=Z * 1.022, rot=0.02, strength=0.28, light=(fx + 700, fy - 100),
          radius=2700)
    # last key 0.15 s BEFORE the line ends: the camera follows the seam out into the turn
    frame(E(29) - 0.15, fx - 60, fy + 20, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.28, light=(fx - 900, fy + 300),
          radius=2900)
