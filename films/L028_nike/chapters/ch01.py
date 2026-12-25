"""Chapter 1  I · THE SHOE DOG  (lines 1-18).  Row 1 (y = 0), travelled LEFT -> RIGHT: cards 1A..1F at
x = 0, 5400 ... 27,000.

Cards (ctx.st(1, k), k = 0..5 in visiting order):
    A k=0  lines 1-3    FRAME 0, the hook: $46.4 BILLION / NIKE'S SALES · FISCAL 2026 (left, huge); right a rubber
                        sole sheet of 46.4 black studs (ONE STUD = $1 BILLION); below the number two rows laid out dim:
                        1964: $8,000 IN SALES (a speck in a blue ring: at this scale too small to see) and the logo's
                        invoice. All on screen at t = 0 (fade_in 0). The 1964 row lights on "started" / "trunk"
                        (FROM A CAR TRUNK · KNIGHT'S ACCOUNT, SHOE DOG); on "invoice" a small paper slip (a RECREATION)
                        drops in, $35 is written on it and lands big in blue on "thirty-five"
    B k=1  lines 4-7    THE GROWTH TRAP (the tease of chapter IV): left two sole sheets on ONE scale (ONE STUD = $1
                        MILLION): 1972 = 1.96 studs, FISCAL 1981 = 457.7 studs, laid out in pencil, set down in black on
                        "doubled" with ≈ +83% A YEAR; right a strip of eight BLUE studs = CASH, six punched through on
                        "short"; two chips: 1971 · THE ONLY SUPPLIER: AN OFFER FOR 51% (on "supplier") and 1975 · THE
                        BANK DROPS IT (on "bank"); a blue ? on "broke"; the tag THE GROWTH TRAP · CHAPTER IV on "trap"
    C k=2  lines 8-9    Stanford, around 1962: a typed page (a RECREATION, the question as Nike quotes it), its three
                        lines highlighted blue as they are spoken; right PHIL KNIGHT · STANFORD, C. 1962 and the question
                        as a picture: SPORTS SHOES (GERMANY | JAPAN, a dashed arrow and a ?) on "shoes", CAMERAS (a solid
                        arrow: Japan's cameras took on Germany's) on "cameras"
    D k=3  lines 10-13  P03 (Onitsuka Tiger shoes, a modern reissue) with ONITSUKA TIGER · JAPAN; SALES RIGHTS: THE
                        WESTERN U.S. on "western"; a blue prize ribbon + BLUE RIBBON / SPORTS · 1964 on "Blue"; BILL
                        BOWERMAN · TRACK COACH, UNIVERSITY OF OREGON on "Bill"; JAN 25, 1964 · PORTLAND, OREGON on
                        "January"; two half studs ($500 KNIGHT, $500 BOWERMAN) slide into ONE STUD = $1,000 on "five"
    E k=4  lines 14-15  P02 (a 1962 Plymouth Valiant, not Knight's car) with KNIGHT'S ACCOUNT · SHOE DOG, a blue ring
                        round its trunk on "trunk"; right 1964 · YEAR ONE: 13 shoe-pair icons (ONE ICON = 100 PAIRS)
                        and 1,300 PAIRS on "thirteen"; 8 black studs (ONE STUD = $1,000) and $8,000 on "eight"; ≈ $6 A
                        PAIR on "six dollars"
    F k=5  lines 16-18  1965 · YEAR TWO: 20 studs laid out in pencil, set down on "twenty" ($20,000), ×2.5 on "half";
                        chips SIDE BUSINESS (on "side") and DAY JOB: TEACHING ACCOUNTING · PORTLAND STATE (on
                        "accounting"); on "one supplier" blue threads run from all 20 studs to ONE tag (ONITSUKA ·
                        JAPAN), 100% OF ITS SHOES (on "supplier"); they pull taut on "problem" and the blue arrow points
                        out right along the seam, into the turn (U1)
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static at frame 0. Nothing here may
be added after E(18) + 0.4; scene.py adds the turn (U1, J2).
"""
import kit
from kit import Txt
from engine import Print

from items import (BLUE, BLUE_DEEP, INK, MUTE, Analogy, Arrow, Chip, Invoice, LitTxt, Mount, PairRow, Ring, Rosette,
                   StakeJoin, StudSheet, Tacks, TermPaper, Threads)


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

    # ================================================================ A  the hook (frame 0): lines 1-3
    ax, ay = ctx.st(1, 0)
    x0 = ax - 1740
    t_st, t_tr = W(2, "started"), W(2, "trunk")
    t_sw, t_inv, t_35 = W(3, "Swoosh"), W(3, "invoice"), W(3, "thirty")
    add(Txt(F.HOOK_BIG, x0, ay - 330, 300, -1.0, rgb=INK, align="left", track=0.03, max_w=1960))
    add(Txt(F.HOOK_KICK, x0, ay - 180, 120, -1.0, rgb=MUTE, align="left", track=0.06, max_w=1900))
    # the 1964 row: a speck in a blue ring (at $1 billion a stud, 1964's $8,000 is far too small to draw)
    add(StudSheet(x0 + 64, ay + 41, 1, 1, 10, -1.0, fills=[(-1.0, 0, 1, "black", 0.0)], sfx=False))
    add(Ring(x0 + 69, ay + 46, 66, t_st - 0.05, width=10, rgb=BLUE, dur=0.35))
    add(LitTxt("1964: " + F.SALES64_S + " IN SALES", x0 + 190, ay + 84, 110, -1.0, t_st, rgb=INK, align="left", track=0.04))
    add(LitTxt("FROM A CAR TRUNK  ·  " + F.SRC_SD, x0 + 190, ay + 192, 84, -1.0, t_tr, rgb=BLUE_DEEP, align="left", track=0.05,
               max_w=1800))
    add(LitTxt("AT THIS SCALE: TOO SMALL TO SEE", x0 + 190, ay + 285, 84, -1.0, t_tr + 0.3, rgb=MUTE, align="left", track=0.05))
    # the logo's invoice (a RECREATION: no real document's words, no logo drawn), $35 written in, then big in blue
    add(Invoice(x0 + 270, ay + 510, 520, 360, t_inv - 0.1, t_35 - 0.05, amount=F.SWOOSH_S, rot=-4.0))
    add(Land(x0 + 590, ay + 615, 255, F.SWOOSH_FEE, t_35 - 0.02, fmt=lambda v: F.SWOOSH_S, align="left", rgb=BLUE_DEEP,
             spin_from=-1.0))
    # (stage 4: the $35 and its label a little bigger, for the thumbnail at phone size)
    add(LitTxt("THE LOGO'S DESIGN FEE  ·  1971", x0 + 1010, ay + 530, 112, -1.0, t_sw, rgb=INK, align="left", track=0.05))
    add(LitTxt("NIKE'S ACCOUNT  ·  INVOICE: " + F.RECREATION, x0 + 1010, ay + 628, 84, -1.0, t_sw + 0.2, rgb=MUTE, align="left",
               track=0.05, max_w=1000))
    # right: 46.4 black studs on one sheet (ONE STUD = $1 BILLION)
    p_ = 165.0
    sheet = add(StudSheet(ax + 300, ay - 600, F.REV26_STUDS, 8, p_, -1.0, fills=[(-1.0, 0, 50, "black", 0.0)], sfx=False))
    add(Txt(F.UNIT_B, ax + 300 + 8 * p_, ay + 500, 92, -1.0, rgb=MUTE, align="right", track=0.06))
    note("SOURCE: " + F.SRC_K26 + "  ·  " + F.NO_INFL, x0, ay + 745, -1.0, align="left", max_w=3480)
    # camera: a tight, nearly still hold at frame 0 (the thumbnail's frame); the lamp walks number -> 1964 -> invoice
    zt = 0.95
    frame(0.0, ax - 10, ay - 10, 3600, 1500, zoom=zt, rot=-0.1, strength=0.22, radius=3300)
    frame(0.8, ax - 10, ay - 10, 3600, 1500, zoom=zt * 0.999, rot=-0.1, strength=0.22, radius=3300)
    frame(t_st + 0.3, ax - 6, ay - 6, 3600, 1500, zoom=zt * 0.996, rot=-0.06, strength=0.24, radius=3100,
          light=(ax - 900, ay + 150))
    frame(t_inv + 0.2, ax - 2, ay - 2, 3600, 1500, zoom=zt * 0.993, rot=0.0, strength=0.24, radius=3100,
          light=(ax - 900, ay + 450))
    # (stage 4) a short still hold, framed as close as the 5 % margins allow (the thumbnail's frame, meta.json thumb_t 14.5):
    # every text of 1A inside, the $35 landed; two identical keys stop the camera dead
    frame(t_35 + 0.30, ax - 60, ay + 15, SW, SH, zoom=1.0, rot=0.0, strength=0.24, radius=3200, light=(ax - 500, ay + 300))
    frame(E(3) + 0.06, ax - 60, ay + 15, SW, SH, zoom=1.0, rot=0.0, strength=0.24, radius=3200, light=(ax - 500, ay + 300))

    # ================================================================ B  the growth trap (the tease): lines 4-7
    bx, by = ctx.st(1, 1)
    t_lay = L(4) - 0.5
    t_sh, t_db = W(4, "short"), W(5, "doubled")
    t_sup, t_bk, t_br, t_trap = W(6, "supplier"), W(6, "bank"), W(7, "broke"), W(7, "trap")
    pm = 52.0
    big = add(StudSheet(bx - 1480, by + 520, F.FY81_STUDS, 22, pm, t_lay, rows_up=True,
                        fills=[(t_lay, 0, 460, "ghost", 0.0), (t_db - 0.05, 0, F.FY81_STUDS, "black", 0.9)]))
    add(StudSheet(bx - 1740, by + 520, F.EARLY_STUDS[1972], 2, pm, t_lay, rows_up=True,
                  fills=[(t_lay, 0, 2, "ghost", 0.0), (t_db - 0.25, 0, F.EARLY_STUDS[1972], "black", 0.1)]))
    add(LitTxt("FISCAL 1981: " + F.S81_S, bx - 1480, big.top() - 50, 110, t_lay, t_db + 0.6, rgb=INK, align="left", track=0.04))
    add(LitTxt(F.S72_S, bx - 1745, by + 380, 92, t_lay, t_db - 0.2, rgb=INK, align="left", track=0.03))
    add(LitTxt("1972", bx - 1745, by + 290, 92, t_lay, t_db - 0.2, rgb=INK, align="left", track=0.03))
    add(Txt(F.UNIT_M, bx - 1480, by + 640, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    # right: CASH as eight blue studs, six punched through on "short" (a picture of Knight's account, not data)
    rx = bx + 120
    add(Txt("CASH", rx, by - 560, 130, t_lay, rgb=BLUE_DEEP, align="left", track=0.06))
    add(StudSheet(rx + 420, by - 690, 8, 8, 130, t_lay,
                  fills=[(t_lay, 0, 8, "blue", 0.0), (t_sh - 0.05, 2, 8, "hole", 0.55)]))
    add(LitTxt("NEVER ENOUGH  ·  " + F.SRC_SD, rx, by - 440, 84, t_lay, t_sh + 0.1, rgb=MUTE, align="left", track=0.05))
    add(Txt("?", rx + 1560, by - 500, 230, t_br - 0.05, rgb=BLUE_DEEP))
    add(Land(rx, by - 180, 170, F.cagr_72_81, t_db - 0.02, fmt=lambda v: F.CAGR_S, align="left", rgb=BLUE_DEEP,
             spin_from=t_lay))
    add(LitTxt("AVERAGE SALES GROWTH  ·  1972 TO FISCAL 1981", rx, by - 80, 84, t_lay, t_db + 0.1, rgb=INK, align="left",
               track=0.05, max_w=1640))
    add(Chip(rx + 810, by + 90, 1620, 150, t_lay, t_sup - 0.05, "1971  ·  THE ONLY SUPPLIER: AN OFFER FOR " + F.OFFER_S, size=84))
    add(Chip(rx + 810, by + 290, 1620, 150, t_lay, t_bk - 0.05, "1975  ·  THE BANK DROPS IT  ·  KNIGHT'S ACCOUNT", size=84))
    tag("THE GROWTH TRAP  ·  CHAPTER IV", rx, by + 450, t_trap, size=100)
    note("SOURCES: " + F.SRC_IDCH + " (1972)  ·  " + F.SRC_AP81 + "  ·  KGW  ·  SHOE DOG", bx - 1740, by + 745, t_lay,
         align="left", max_w=3480)
    frame(L(4) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.28, light=(bx + 800, by - 450), radius=2500)
    frame(t_sh + 0.4, bx + 15, by + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(bx + 900, by - 500), radius=2400)
    frame(L(5) + 0.3, bx + 20, by + 5, SW, SH, zoom=Z * 1.018, rot=-0.03, strength=0.28, light=(bx - 800, by), radius=2600)
    frame(L(6) + 0.3, bx + 25, by + 8, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(bx + 900, by + 180), radius=2600)
    frame(L(7) + 0.3, bx + 30, by + 10, SW, SH, zoom=Z * 1.032, rot=-0.12, strength=0.28, light=(bx + 300, by + 100), radius=2900)
    frame(E(7) - 0.1, bx + 35, by + 10, SW, SH, zoom=Z * 1.036, rot=-0.14, strength=0.28, light=(bx + 600, by + 300), radius=2900)

    # ================================================================ C  Stanford, around 1962: lines 8-9
    cx, cy = ctx.st(1, 2)
    t_lay = L(8) - 0.5
    t_ph, t_q = W(8, "Phil"), W(8, "question")
    t_can, t_ger, t_cam = W(9, "Can"), W(9, "German"), W(9, "cameras")
    t_sho = W(9, "shoes")
    lines_q = ("Can Japanese sports shoes", "do to German sports shoes", "what Japanese cameras did", "to German cameras?")
    t_wh = W(9, "what")
    add(TermPaper(cx - 900, cy - 790, 1640, 1400, t_lay, lines_q, hl=(t_can - 0.05, t_ger - 0.25, t_wh - 0.05, t_cam + 0.45),
                  size=86, rot=-1.4, note=F.RECREATION + " · THE QUESTION AS NIKE QUOTES IT", top_rows=3, bottom_rows=2,
                  note_size=80))
    add(LitTxt("PHIL KNIGHT", cx + 150, cy - 560, 150, t_lay, t_ph, rgb=INK, align="left", track=0.04))
    add(LitTxt("STANFORD  ·  C. 1962  ·  HIS CLASS PAPER", cx + 150, cy - 450, 92, t_lay, t_ph + 0.2, rgb=MUTE, align="left",
               track=0.06))
    add(Analogy(cx + 150, cy - 300, 1600, t_lay, (t_sho - 0.05, t_cam - 0.05), labels=("SPORTS SHOES", "CAMERAS"),
                kinds=("shoe", "camera"), open_row=0, size=92, row_h=420))
    note("SOURCE: " + F.SRC_NHS, cx - 1740, cy + 745, t_lay, align="left", max_w=3480)
    frame(L(8) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.28, light=(cx + 700, cy - 400), radius=2700)
    frame(t_q + 0.1, cx + 15, cy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(cx - 800, cy - 100), radius=2600)
    frame(L(9) + 0.4, cx + 20, cy + 5, SW, SH, zoom=Z * 1.022, rot=-0.05, strength=0.28, light=(cx - 700, cy - 50), radius=2700)
    frame(t_cam + 0.2, cx + 25, cy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.28, light=(cx + 500, cy + 50), radius=2900)
    frame(E(9) - 0.1, cx + 30, cy + 10, SW, SH, zoom=Z * 1.035, rot=-0.14, strength=0.28, light=(cx + 100, cy), radius=3000)

    # ================================================================ D  Onitsuka, Blue Ribbon, Bowerman, the handshake: lines 10-13
    dx, dy = ctx.st(1, 3)
    t_lay = L(10) - 0.5
    t_oni, t_wst = W(10, "Onitsuka"), W(10, "western")
    t_blu, t_bil = W(11, "Blue"), W(12, "Bill")
    t_jan, t_5 = W(13, "January"), W(13, "five")
    pw = 1240
    px_, py_ = dx - 1780 + 70 + pw / 2, dy - 110
    ph = photo("P03", px_, py_, pw, 1024 / 683, t_lay, -0.8)
    tag("ONITSUKA TIGER  ·  JAPAN", px_ - pw / 2 + 20, py_ - ph / 2 - 120, t_oni - 0.05, size=92)
    note("PHOTO: ONITSUKA TIGER SHOES  ·  " + F.MODERN_REISSUE, dx - 1740, py_ + ph / 2 + 150, t_lay, align="left", max_w=1400)
    add(LitTxt("SALES RIGHTS: THE WESTERN U.S.", dx - 1740, py_ + ph / 2 + 300, 110, t_lay, t_wst, rgb=BLUE_DEEP, align="left",
               track=0.04, max_w=1460))
    rx = dx - 150
    add(Rosette(rx + 1660, dy - 470, 190, t_blu - 0.05, text="1964", size=100, rot=8.0))
    add(LitTxt("BLUE RIBBON", rx + 30, dy - 470, 200, t_lay, t_blu, rgb=BLUE_DEEP, align="left", track=0.03))
    add(LitTxt("SPORTS  ·  THE COMPANY'S NAME", rx + 30, dy - 360, 92, t_lay, t_blu + 0.15, rgb=INK, align="left", track=0.06))
    add(LitTxt("BILL BOWERMAN", rx + 30, dy - 150, 150, t_lay, t_bil, rgb=INK, align="left", track=0.04))
    add(LitTxt("TRACK COACH  ·  UNIVERSITY OF OREGON", rx + 30, dy - 50, 84, t_lay, t_bil + 0.15, rgb=MUTE, align="left",
               track=0.06))
    add(LitTxt(F.HANDSHAKE_S, rx + 30, dy + 90, 100, t_lay, t_jan, rgb=INK, align="left", track=0.05))
    add(StakeJoin(rx + 430, dy + 500, 200, t_lay, t_5 + 0.25, left=F.STAKE_S, right=F.STAKE_S, sub_l="KNIGHT",
                  sub_r="BOWERMAN", gap=360, size=110, sub_size=84))
    add(Land(rx + 900, dy + 520, 130, F.STUD_K, t_5 + 0.62, fmt=lambda v: "= ONE STUD", align="left", rgb=BLUE_DEEP))
    add(Land(rx + 900, dy + 630, 100, F.STUD_K, t_5 + 0.62, fmt=lambda v: "= " + F.USD(F.STUD_K), align="left", rgb=BLUE_DEEP))
    note("SOURCES: " + F.SRC_NHS + "  ·  " + F.SRC_IDCH + " (THE $500 STAKES)", dx - 1740, dy + 745, t_lay, align="left",
         max_w=3480)
    frame(L(10) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.28, light=(dx - 900, dy - 150), radius=2600)
    frame(t_wst + 0.2, dx + 15, dy + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(dx - 900, dy + 200), radius=2600)
    frame(L(11) + 0.3, dx + 20, dy + 5, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(dx + 700, dy - 400), radius=2600)
    frame(L(12) + 0.3, dx + 25, dy + 8, SW, SH, zoom=Z * 1.024, rot=-0.06, strength=0.28, light=(dx + 500, dy - 100), radius=2600)
    frame(L(13) + 0.3, dx + 28, dy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.28, light=(dx + 600, dy + 250), radius=2700)
    frame(E(13) - 0.1, dx + 32, dy + 10, SW, SH, zoom=Z * 1.036, rot=-0.14, strength=0.28, light=(dx + 700, dy + 400), radius=2800)

    # ================================================================ E  the car trunk, year one: lines 14-15
    ex, ey = ctx.st(1, 4)
    t_lay = L(14) - 0.5
    t_tel, t_trk = W(14, "telling"), W(14, "trunk")
    t_13, t_8, t_6 = W(15, "thirteen"), W(15, "eight"), W(15, "six dollars")
    pw = 1240
    asp = (0.72 * 1024) / (0.83 * 768)
    px_, py_ = ex - 1780 + 70 + pw / 2, ey - 100
    ph = photo("P02", px_, py_, pw, asp, t_lay, 0.7)
    tag(F.SRC_SD, px_ - pw / 2 + 20, py_ - ph / 2 - 120, t_tel - 0.05, size=92)
    add(Ring(px_ - pw * 0.36, py_ - ph * 0.27, 210, t_trk - 0.05, width=14, rgb=BLUE, dur=0.45, ry=125))
    note("PHOTO: A 1962 PLYMOUTH VALIANT  ·  NOT KNIGHT'S OWN CAR", ex - 1740, py_ + ph / 2 + 150, t_lay, align="left", max_w=1440)
    rx = ex + 30
    head("1964  ·  YEAR ONE", rx, ey - 620, t_lay, align="left")
    add(PairRow(rx + 70, ey - 400, 13, 128, t_lay, t_13 - 0.05, pitch=128, dur=0.55))
    add(Land(rx, ey - 150, 150, F.PAIRS_64, t_13 - 0.02, fmt=lambda v: F.PAIRS64_S + " PAIRS", align="left", rgb=INK,
             spin_from=t_lay))
    add(Txt("ONE ICON = 100 PAIRS", rx + 1700, ey - 150, 84, t_lay, rgb=MUTE, align="right", track=0.06))
    add(StudSheet(rx, ey - 40, F.SALES64_STUDS, 8, 150, t_lay,
                  fills=[(t_lay, 0, 8, "ghost", 0.0), (t_8 - 0.05, 0, F.SALES64_STUDS, "black", 0.45)]))
    add(Land(rx, ey + 330, 190, F.SALES_64, t_8 - 0.02, fmt=lambda v: F.SALES64_S, align="left", rgb=INK, spin_from=t_lay))
    add(Land(rx + 760, ey + 320, 150, F.per_pair_64, t_6 - 0.02, fmt=lambda v: F.PER_PAIR_S, align="left", rgb=BLUE_DEEP,
             spin_from=t_lay))
    add(Txt(F.UNIT_K, rx, ey + 470, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    note("SOURCES: " + F.SRC_SD + " (THE TRUNK)  ·  " + F.SRC_IDCH + " (1964)", ex - 1740, ey + 745, t_lay, align="left",
         max_w=3480)
    frame(L(14) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.28, light=(ex - 800, ey - 100), radius=2600)
    frame(t_trk + 0.2, ex + 15, ey + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(ex - 1000, ey), radius=2500)
    frame(L(15) + 0.3, ex + 20, ey + 5, SW, SH, zoom=Z * 1.02, rot=-0.05, strength=0.28, light=(ex + 800, ey - 250), radius=2600)
    frame(t_8 + 0.2, ex + 25, ey + 10, SW, SH, zoom=Z * 1.028, rot=-0.1, strength=0.28, light=(ex + 800, ey + 150), radius=2700)
    frame(E(15) - 0.1, ex + 30, ey + 10, SW, SH, zoom=Z * 1.034, rot=-0.14, strength=0.28, light=(ex + 700, ey + 250), radius=2800)

    # ================================================================ F  year two, one supplier: lines 16-18
    fx, fy = ctx.st(1, 5)
    t_lay = L(16) - 0.5
    t_20, t_hf = W(16, "twenty"), W(16, "half")
    t_sd, t_acc = W(17, "side"), W(17, "accounting")
    t_one, t_sup2, t_pb = W(18, "one supplier"), W(18, "supplier"), W(18, "problem")
    head("1965  ·  YEAR TWO", fx - 1740, fy - 620, t_lay, align="left")
    ps = 150.0
    s20 = add(StudSheet(fx - 1740, fy - 500, F.SALES65_STUDS, 10, ps, t_lay,
                        fills=[(t_lay, 0, 20, "ghost", 0.0), (t_20 - 0.05, 0, F.SALES65_STUDS, "black", 0.6)]))
    add(Land(fx - 1740, fy + 30, 200, F.SALES_65, t_20 - 0.02, fmt=lambda v: F.SALES65_S, align="left", rgb=INK,
             spin_from=t_lay))
    add(Land(fx - 1740 + tw(F.SALES65_S, 200) + 70, fy + 30, 170, 2.5, t_hf - 0.02, fmt=lambda v: F.X65_S + " IN A YEAR",
             align="left", rgb=BLUE_DEEP, spin_from=t_lay))
    add(Txt(F.UNIT_K, fx - 1740, fy + 140, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    add(Chip(fx - 1740 + 520, fy + 330, 1040, 150, t_lay, t_sd - 0.05, "SIDE BUSINESS", size=92))
    add(Chip(fx - 1740 + 1000, fy + 520, 2000, 150, t_lay, t_acc - 0.05, "DAY JOB: TEACHING ACCOUNTING  ·  PORTLAND STATE", size=84))
    # one supplier: blue threads from every stud to ONE tag
    sx_, sy_ = fx + 1230, fy - 60
    add(Threads([s20.cell(i) for i in range(20)], (sx_ - 470, sy_), t_one - 0.1, spread=0.5, taut_t=t_pb - 0.05, width=8, sag=110))
    add(Chip(sx_, sy_, 900, 170, t_lay, t_one - 0.05, "ONITSUKA  ·  JAPAN", size=100))
    add(LitTxt("100% OF ITS SHOES", sx_ - 450, sy_ + 260, 130, t_lay, t_sup2 + 0.1, rgb=BLUE_DEEP, align="left", track=0.04))
    add(LitTxt("ONE SUPPLIER", sx_ - 450, sy_ + 370, 92, t_lay, t_sup2 + 0.2, rgb=INK, align="left", track=0.08))
    add(Txt("?", sx_ + 420, sy_ + 560, 240, t_pb - 0.05, rgb=BLUE_DEEP))
    note("SOURCES: " + F.SRC_IDCH + "  ·  " + F.SRC_NSW, fx - 1740, fy + 745, t_lay, align="left", max_w=2900)
    vx_, vy_ = ctx.along(1, 5)
    add(Arrow((fx + 1250, fy + 760), (fx + 1250 + vx_ * 520, fy + 760), t_pb + 0.05, dur=0.45, width=20, head=85, rgb=BLUE,
              sfx=True))
    frame(L(16) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.28, light=(fx - 900, fy - 300), radius=2600)
    frame(t_hf + 0.2, fx + 15, fy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(fx - 800, fy - 100), radius=2600)
    frame(L(17) + 0.3, fx + 20, fy + 5, SW, SH, zoom=Z * 1.02, rot=-0.05, strength=0.28, light=(fx - 500, fy + 350), radius=2700)
    frame(L(18) + 0.2, fx + 25, fy + 10, SW, SH, zoom=Z * 1.026, rot=-0.1, strength=0.28, light=(fx + 400, fy - 250), radius=2800)
    frame(t_sup2 + 0.4, fx + 30, fy + 10, SW, SH, zoom=Z * 1.03, rot=-0.12, strength=0.28, light=(fx + 700, fy - 200), radius=2800)
    # last key 0.15 s BEFORE the line ends: the camera follows the seam out into the turn
    frame(E(18) - 0.15, fx + 60, fy + 20, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.28, light=(fx + 900, fy + 300), radius=2900)
