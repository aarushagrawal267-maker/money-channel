"""Chapter 1  I · THE QUIET LOSS  (lines 1-22).  The outer turn of the groove, along the top of the coin, left -> right
and curving down the right side (stations 1A..1F = slots 0-5, clockwise from 12 o'clock).

Stations (ctx.st(1, k), k = 0..5 in visiting order):
    A k=0  lines 1-2    FRAME 0, the hook: WHO TOOK / $360? (left), THE DRAWER: 100 bills (ONE BILL = $100), the last
                        3.6 hollow (verdigris, dashed), −$360 · BUYING POWER GONE; all on screen at t = 0. "single": a
                        verdigris frame round all 100 bills, ALL 100 STILL IN THE DRAWER
    B k=1  lines 3-5    THE SAME $10,000, A YEAR LATER: ON PAPER $10,000 (a full cream bar) / WHAT IT BUYS ≈ $9,640 (the
                        same bar, 96.4 %, the missing 3.6 % hatched verdigris: −$360); +3.7% US CONSUMER PRICES on "three"
    C k=2  lines 6-10   close-up (left half): INFLATION, a dashed envelope that never comes ("never sends you a bill"), a
                        $1 bill whose right part turns hollow: BUYS ≈ 96¢; then the tease WHO WINS? · CHAPTER V and the
                        price tags: most lift on "rise", a few sink (an illustration)
    D k=3  lines 11-14  P01 a supermarket aisle; BUREAU OF LABOR STATISTICS, ≈ 80,000 PRICES EVERY MONTH, 200+ CATEGORIES;
                        six icons on their words (rent, groceries, gas, car insurance, doctor, phone) gather in a basket:
                        = CPI (verdigris), CPI-U COVERS 90%+ OF THE US POPULATION
    E k=4  lines 15-17  the basket as ONE bar (100 %) that splits on cue: it arrives as a dashed bar holding station D's
                        six icons (100% OF WHAT GOES IN THE BASKET); on "weighted" it fills grey and the icons slide to
                        their shares (dashed borders, ??% skeletons); SHELTER 36% (verdigris), FOOD 14%, ENERGY 6%,
                        EVERYTHING ELSE 44% (BLS relative importance, Dec 2025); stage 2 filled the 5 s that were empty
    F k=5  lines 18-22  THE INDEX: SEPT 2025 324.8 -> SEPT 2026 336.9 = +3.7% (AS CHECKED NOV 25, 2026); OCT 2026: no
                        12-month figure (a labelled dash) + the BLS notice (a typeset excerpt quoting its real words) with
                        "did not collect" marked; "So is it?": a verdigris ? and an arrow on along the groove
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static at frame 0. Nothing here may
be added after E(22) + 0.4; scene.py adds the turn (hallmark 1, medallion II).
"""
import math

import kit
from kit import Tag, Txt
from engine import PenMark, Print

from items import (ACCENT, ACCENT_FILL, GHOST, INK, MUTE, PAPER, Arrow, BigBill, Block, Bracket, Envelope, Excerpt, Hatch,
                   Icon, Marker, PriceTags, Rule, Shift, Units)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    # ================================================================ A  the hook (frame 0): lines 1-2
    ax, ay = ctx.st(1, 0)
    qx = ax - 1740
    add(Txt("WHO TOOK", qx, ay - 300, 330, -1.0, align="left", track=0.03))
    add(Txt("$360?", qx, ay + 40, 330, -1.0, rgb=ACCENT, align="left", track=0.03))
    add(Txt("THE DRAWER: 100 BILLS", qx, ay + 270, 120, -1.0, align="left", track=0.06, max_w=1700))
    add(Txt(F.UNIT + "  ·  NOTHING SPENT", qx, ay + 390, 96, -1.0, rgb=MUTE, align="left", track=0.07, max_w=1700))
    note(F.EXAMPLE, qx, ay + 640, -1.0, align="left", max_w=1700)
    note(f"{F.PERIOD}  ·  BLS CPI-U", qx, ay + 745, -1.0, align="left", max_w=1700)
    # the drawer: 100 bills, the last 3.6 hollow (their buying power is gone; the bills are still there)
    bw, gap = 140, 16
    gx, gy = ax + 180, ay - 740
    grid = add(Units(gx, gy, "bill", 10, bw, -1.0, gap=gap, counts=[(-1.0, F.N_BILLS, 0.01)],
                     paint=[(F.KEPT_BILLS, F.N_BILLS, -1.0, "lost")], sfx=False))
    gw, gh = grid.width(), grid.height()
    add(Txt(F.LOST_S, gx + gw, gy + gh + 520, 300, -1.0, rgb=ACCENT, align="right", track=0.02))
    add(Txt("BUYING POWER GONE", gx + gw, gy + gh + 650, 100, -1.0, rgb=ACCENT, align="right", track=0.07))
    hx, hy = grid.cell_xy(97)                                     # the hollow bills (96.4 .. 100), bottom right
    t_single = W(2, "single")
    add(Block(gx - 40, gy - 40, gx + gw + 40, gy + gh + 40, t_single - 0.05, dur=0.4, rgb=ACCENT, dash=(46, 30), width=12,
              radius=30))
    add(Txt("ALL 100 STILL THERE", gx + gw, gy + gh + 170, 104, t_single + 0.05, align="right", track=0.06))
    add(PenMark("ellipse", hx + 40, hy, 700, 200, t_in=W(1, "quietly") + 0.05, dur=0.45, width=12, seed=3, rgb=ACCENT))
    # camera: nearly still at frame 0 (the hook reads at once); the light walks question -> bills -> the hollow ones
    # frame 0 (stage 4): a tighter hold on the whole hook (the thumbnail's frame, meta.json thumb_t), then a slow pull-back
    # to the station's framing over lines 1-2 (the hook's content box: question left, drawer right, notes bottom left)
    zt = 0.985
    frame(0.0, ax - 8, ay - 10, 3470, 1490, zoom=zt, rot=-0.1, strength=0.14, radius=3300)
    frame(0.55, ax - 8, ay - 10, 3470, 1490, zoom=zt * 0.999, rot=-0.1, strength=0.14, radius=3300)
    frame(W(1, "quietly") - 0.2, ax - 2, ay + 4, SW, SH, zoom=0.97, rot=-0.05, strength=0.16, radius=3000,
          light=(gx + gw * 0.6, gy + gh * 0.6))
    frame(W(1, "year") + 0.1, ax + 10, ay + 5, SW, SH, zoom=0.955, rot=0.05, strength=0.18, radius=2800,
          light=(gx + gw * 0.7, ay + 300))
    frame(t_single + 0.3, ax + 22, ay + 5, SW, SH, zoom=0.943, rot=0.12, strength=0.18, radius=2900,
          light=(gx + gw / 2, gy + gh / 2))
    frame(E(2) + 0.05, ax + 30, ay + 5, SW, SH, zoom=0.935, rot=0.15, strength=0.18, radius=2900,
          light=(gx + gw / 2, gy + gh / 2))

    # ================================================================ B  on paper vs what it buys; +3.7%: lines 3-5
    bx, by = ctx.st(1, 1)
    x0b, x1b = bx - 1740, bx + 1740
    full = x1b - x0b
    head("THE SAME $10,000, ONE YEAR ON", x0b, by - 620, L(3) - 0.5, align="left")
    t_10, t_96, t_37 = W(3, "ten"), W(4, "nine"), W(5, "three point")
    add(Txt("ON PAPER", x0b, by - 380, 120, L(3) - 0.2, align="left", track=0.06))
    add(Land(x1b, by - 360, 200, F.P, t_10, fmt=lambda v: F.P_S, align="right", spin_from=L(3) - 0.2))
    add(Block(x0b, by - 300, x0b + full, by - 160, L(3) - 0.2, dur=0.01, rgb=GHOST, dash=(40, 26), width=8, radius=12))
    add(Block(x0b, by - 300, x0b + full, by - 160, t_10 - 0.05, dur=0.6, rgb=PAPER, radius=12))
    add(Txt("WHAT IT BUYS  ·  IN SEPT 2025 PRICES", x0b, by + 80, 120, L(3) - 0.1, align="left", track=0.06, max_w=2400))
    add(Land(x1b, by + 100, 200, F.cash_real, t_96, fmt=lambda v: F.KEPT_S, rgb=ACCENT, align="right", spin_from=L(3) - 0.1))
    kept = full * F.cash_real / F.P
    add(Block(x0b, by + 160, x0b + full, by + 300, L(3) - 0.1, dur=0.01, rgb=GHOST, dash=(40, 26), width=8, radius=12))
    add(Block(x0b, by + 160, x0b + kept, by + 300, t_96 - 0.05, dur=0.7, rgb=PAPER, radius=12))
    add(Hatch(x0b + kept, by + 160, x0b + full, by + 300, t_96 + 0.6, dur=0.3, rgb=ACCENT, spacing=30, width=7))
    add(Arrow((x1b - 300, by + 520), (x0b + kept + (full - kept) / 2, by + 330), t_96 + 0.7, dur=0.35, width=14, head=60,
              rgb=ACCENT))
    add(Txt(F.LOST_S, x1b - 340, by + 600, 150, t_96 + 0.75, rgb=ACCENT, align="right", track=0.03))
    # line 5: why: US prices rose 3.7% over the same year
    add(Txt("US PRICES", x0b, by + 610, 120, L(3) - 0.1, align="left", track=0.06))
    add(Land(x0b + tw("US PRICES", 120, 0.06) + 60, by + 620, 230, F.YOY_SEP26 * 100, t_37 - 0.02, fmt=lambda v: F.YOY_PLUS,
             rgb=ACCENT, align="left", spin_from=L(3) - 0.1))
    note(f"{F.PERIOD}  ·  {F.SRC_CPI}", x0b, by + 750, L(5) + 0.3, align="left", max_w=2400)
    frame(L(3) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.2, light=(bx, by - 250), radius=2600)
    frame(t_10 + 0.4, bx + 15, by + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(bx + 600, by - 250), radius=2600)
    frame(L(4) + 0.4, bx + 20, by + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(bx, by + 200), radius=2600)
    frame(t_96 + 0.8, bx + 30, by + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(bx + 1300, by + 250), radius=2400)
    frame(L(5) + 0.4, bx + 35, by + 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, light=(bx - 700, by + 500), radius=2600)
    frame(E(5) - 0.1, bx + 40, by + 15, SW, SH, zoom=Z * 1.045, rot=-0.2, strength=0.2, light=(bx - 400, by + 400), radius=2700)

    # ================================================================ C  inflation, the bill that never comes, the tease, tags: 6-10
    cx, cy = ctx.st(1, 2)
    t_inf, t_never, t_shr = W(6, "inflation"), W(6, "never"), W(7, "shrinks")
    add(Txt("INFLATION", cx - 1660, cy - 400, 330, t_inf - 0.1, align="left", track=0.03))
    add(Envelope(cx - 1200, cy - 10, 760, t_never - 0.05, rot=-3, dashed=True))
    add(Txt("NO BILL", cx - 1200, cy + 340, 110, t_never + 0.25, rgb=ACCENT, track=0.08))
    add(BigBill(cx - 160, cy - 30, 980, W(6, "bill") + 0.05, label="$1", rot=2.0, cut=(t_shr - 0.05, 1 / F.r, 0.7)))
    add(Txt("$1 NOW BUYS " + F.DOLLAR_NOW_S, cx - 160, cy + 340, 110, t_shr + 0.5, rgb=ACCENT, track=0.06))
    add(Txt("OF LAST YEAR'S BASKET", cx - 160, cy + 440, 84, t_shr + 0.6, rgb=MUTE, track=0.06))
    # line 8: the tease (pays off in chapter V)
    t_ahead = W(8, "ahead")
    add(Tag("WHO WINS?  ·  CHAPTER V", cx + 1740, cy - 700, 110, t_ahead - 0.05, rgb=ACCENT_FILL, text_rgb=(10, 34, 28),
            align="right"))
    # lines 9-10: prices across the economy: most tags lift, a few sink (an illustration: no real prices)
    t_rise, t_most = W(9, "rise"), W(10, "most")
    xs = [cx + 380 + j * 175 for j in range(8)]
    ups = [0, 1, 2, 4, 5, 7]
    tags = [(xs[j], t_rise + 0.08 * j + (0.0 if j in ups else 0.25), -170 if j in ups else 110) for j in range(8)]
    add(PriceTags(tags, cy - 330, L(9) - 0.3, w=150))
    add(Bracket(xs[0] - 80, xs[-1] + 80, cy - 440, t_most + 0.05, tick=50, width=12, rgb=ACCENT))
    add(Txt("MOST GO UP", cx + 992, cy + 420, 160, t_most + 0.1, rgb=ACCENT, track=0.05))
    add(Txt("AN ILLUSTRATION  ·  NO REAL PRICES", cx + 992, cy + 530, 84, L(9), rgb=MUTE, track=0.07, max_w=1300))
    # lines 6-7: CLOSE on the left half (the right half fills on the pull-back)
    cam(L(6) + 0.45, cx - 560, cy - 170, 1.18, 0.15, radius=1700, strength=0.18, light=(cx - 1100, cy - 150))
    cam(t_never + 0.3, cx - 550, cy - 165, 1.195, 0.05, radius=1700, strength=0.18, light=(cx - 650, cy + 60))
    cam(t_shr + 0.3, cx - 530, cy - 160, 1.21, -0.05, radius=1700, strength=0.18, light=(cx - 200, cy + 150))
    frame(L(8) + 0.35, cx + 0, cy - 10, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(cx + 900, cy - 400), radius=2600)
    frame(L(9) + 0.3, cx + 10, cy - 5, SW, SH, zoom=Z * 1.03, rot=-0.15, strength=0.2, light=(cx + 1100, cy - 150), radius=2500)
    frame(L(10) + 0.3, cx + 20, cy + 0, SW, SH, zoom=Z * 1.04, rot=-0.2, strength=0.2, light=(cx + 1100, cy - 100), radius=2400)
    frame(E(10) - 0.1, cx + 25, cy + 5, SW, SH, zoom=Z * 1.045, rot=-0.25, strength=0.2, light=(cx + 800, cy), radius=2600)

    # ================================================================ D  the BLS, the basket, the CPI: lines 11-14
    dx, dy = ctx.st(1, 3)
    p1 = add(Print("P01", dx - 900, dy - 40, 1640, rot=-1.0, t_in=L(11) - 0.4, border=0.0, pin=False))
    add(Txt("THE BASKET: WHAT HOUSEHOLDS BUY", dx - 1720, dy + 700, 92, L(11) - 0.2, rgb=MUTE, align="left", track=0.07,
            max_w=1640))
    rx = dx + 160
    t_bls, t_80, t_200 = W(11, "Bureau"), W(12, "eighty"), W(12, "two hundred")
    add(Txt("BLS", rx, dy - 520, 200, t_bls - 0.1, align="left", track=0.05))
    add(Txt("MEASURES US CONSUMER PRICES", rx + 330, dy - 540, 92, t_bls + 0.1, rgb=MUTE, align="left", track=0.07, max_w=1240))
    add(Land(rx, dy - 300, 220, F.ITEMS_PRICED, t_80, fmt=lambda v: F.ITEMS_S, align="left", spin_from=L(11) + 0.3))
    add(Txt("PRICES EVERY MONTH", rx + 20, dy - 180, 92, L(11) + 0.4, rgb=MUTE, align="left", track=0.07))
    add(Land(rx + 1000, dy - 300, 220, F.CATEGORIES, t_200, fmt=lambda v: F.CATS_S, align="left", spin_from=L(11) + 0.3))
    add(Txt("CATEGORIES", rx + 1020, dy - 180, 92, L(11) + 0.4, rgb=MUTE, align="left", track=0.07))
    # line 13: six things in the basket, each on its word (icons, not words: the voice says them)
    words = [("home", "Rent"), ("basket", "groceries"), ("pump", "gas"), ("car", "car"), ("cross", "doctor"), ("phone", "phone")]
    iw, ip = 220, 270
    ix0, iy = rx + 95, dy + 90
    for j, (kind, wd) in enumerate(words):
        add(Icon(kind, ix0 + j * ip, iy, iw, W(13, wd) - 0.05, rgb=INK, t_hi=W(14, "basket")))
    t_bk, t_cpi = W(14, "basket"), W(14, "CPI")
    add(Block(rx, dy - 50, rx + 6 * ip - 40, dy + 250, t_bk - 0.05, dur=0.35, rgb=ACCENT, dash=(40, 26), width=12, radius=40))
    add(Txt("= CPI", rx, dy + 520, 240, t_cpi - 0.02, rgb=ACCENT, align="left", track=0.03))
    add(Txt("CPI-U COVERS " + F.POP_S, rx + 560, dy + 380, 110, t_cpi + 0.2, rgb=INK, align="left", track=0.05, max_w=1060))
    add(Txt("OF THE US POPULATION", rx + 560, dy + 490, 100, t_cpi + 0.25, rgb=INK, align="left", track=0.06, max_w=1060))
    note(F.SRC_FAQ, rx + 560, dy + 600, t_cpi + 0.3, align="left", max_w=1060)
    frame(L(11) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.2, light=(dx - 900, dy), radius=2600)
    frame(L(12) + 0.3, dx + 15, dy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(rx + 800, dy - 300), radius=2400)
    frame(L(13) + 0.3, dx + 25, dy + 5, SW, SH, zoom=Z * 1.03, rot=-0.05, strength=0.2, light=(rx + 750, dy + 100), radius=2400)
    frame(L(14) + 0.3, dx + 35, dy + 10, SW, SH, zoom=Z * 1.04, rot=-0.12, strength=0.2, light=(rx + 600, dy + 300), radius=2500)
    frame(E(14) - 0.1, dx + 40, dy + 10, SW, SH, zoom=Z * 1.045, rot=-0.18, strength=0.2, light=(dx, dy + 100), radius=2800)

    # ================================================================ E  the weights: lines 15-17
    ex, ey = ctx.st(1, 4)
    x0e, x1e = ex - 1740, ex + 1740
    fw = x1e - x0e
    head("THE BASKET'S WEIGHTS  ·  CPI-U  ·  DEC 2025", x0e, ey - 620, L(15) - 0.4, align="left", max_w=3400)
    t_wt = W(15, "weighted")
    yb0, yb1 = ey - 140, ey + 160
    add(Block(x0e, yb0, x1e, yb1, L(15) - 0.3, dur=0.01, rgb=GHOST, dash=(44, 28), width=10, radius=16))
    add(Block(x0e, yb0, x1e, yb1, t_wt - 0.05, dur=0.6, rgb=(98, 84, 78), radius=16))
    t_sh, t_36 = W(16, "Shelter"), W(16, "thirty")
    add(Txt("100% OF WHAT GOES IN THE BASKET", ex, yb0 - 70, 110, L(15) - 0.3, rgb=INK, track=0.08, t_out=t_sh - 0.1))
    segs, xcur = [], x0e
    for name, wv in F.WEIGHTS:
        segs.append((name, wv, xcur, xcur + fw * wv / 100))
        xcur += fw * wv / 100
    (_, w_sh, s0, s1), (_, w_fd, f0, f1), (_, w_en, e0, e1), (_, w_ot, o0, o1) = segs
    t_fd, t_14, t_en, t_6 = W(17, "Food"), W(17, "fourteen"), W(17, "Energy"), W(17, "six")
    # the basket from station D arrives with the bar: its six icons in a row; on "weighted" they slide to the share of
    # spending they belong to (home -> shelter, basket -> food, pump -> energy, the rest -> everything else)
    iy_e = (yb0 + yb1) / 2 + 10
    ink_on = {"sh": (10, 44, 36), "fd": (44, 30, 26), "en": (44, 30, 26)}
    dest = [("home", (s0 + s1) / 2, [(t_sh, ink_on["sh"])]), ("basket", (f0 + f1) / 2, [(t_fd, ink_on["fd"])]),
            ("pump", (e0 + e1) / 2 - 4, [(t_en, ink_on["en"])]), ("car", o0 + (o1 - o0) * 0.25, []),
            ("cross", o0 + (o1 - o0) * 0.5, []), ("phone", o0 + (o1 - o0) * 0.75, [])]
    t_mv = t_wt + 0.15
    for j, (kind, xd, rec) in enumerate(dest):
        x_start = x0e + fw * (j + 0.5) / 6
        add(Shift(Icon(kind, xd, iy_e, 190, L(15) - 0.3, rgb=INK, recolor=rec, sfx=False), a=(x_start - xd, 0), b=(0, 0),
                  t0=t_mv + 0.04 * j, dur=0.75))
    t_div = t_mv + 0.6                                      # the weights' borders show before the voice names them
    for xb, t_o in ((s1, t_fd + 0.3), (f1, t_en + 0.3), (e1, t_6 + 0.4)):
        add(Rule((xb - 4, yb0 - 40), (xb - 4, yb1 + 40), t_div, dur=0.3, width=8, rgb=INK, dash=(26, 18), t_out=t_o))
    add(Block(s0, yb0, s1 - 8, yb1, t_sh - 0.05, dur=0.5, rgb=ACCENT_FILL, radius=16))
    add(Txt("SHELTER", s0, yb0 - 70, 150, t_sh, align="left", track=0.05))
    add(Land(s0, yb1 + 330, 300, w_sh, t_36 - 0.02, fmt=lambda v: F.WEIGHTS_S["SHELTER"], rgb=ACCENT, align="left",
             spin_from=t_div))
    note("RENT + OWNERS' EQUIVALENT RENT", s0, yb1 + 450, W(16, "rent") + 0.1, align="left", max_w=1250)
    add(Block(f0, yb0, f1 - 8, yb1, t_fd - 0.05, dur=0.4, rgb=PAPER, radius=16))
    add(Txt("FOOD", f0, yb0 - 70, 150, t_fd, align="left", track=0.05))
    add(Land(f0, yb1 + 330, 300, w_fd, t_14 - 0.02, fmt=lambda v: F.WEIGHTS_S["FOOD"], align="left", spin_from=t_div))
    add(Block(e0, yb0, e1 - 8, yb1, t_en - 0.05, dur=0.35, rgb=(226, 196, 160), radius=16))
    add(Txt("ENERGY", e0, yb0 - 260, 150, t_en, align="left", track=0.05))
    add(Block(e0 + 20, yb0 - 230, e0 + 30, yb0 - 10, t_en, dur=0.3, rgb=MUTE, grow="down", radius=4))
    add(Land(e0 + 60, yb1 + 330, 300, w_en, t_6 - 0.02, fmt=lambda v: F.WEIGHTS_S["ENERGY"], align="left", spin_from=t_div))
    add(Txt("EVERYTHING ELSE", x1e, yb0 - 70, 120, t_6 + 0.35, rgb=MUTE, align="right", track=0.06))
    add(Land(x1e, yb1 + 330, 300, F.W_OTHER, t_6 + 0.35, fmt=lambda v: F.WEIGHTS_S["EVERYTHING ELSE"], rgb=MUTE, align="right",
             spin_from=t_div))
    note(F.SRC_RI, x0e, ey + 750, t_6 + 0.4, align="left", max_w=3400)
    frame(L(15) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.2, light=(ex, ey), radius=2800)
    frame(t_sh + 0.3, ex + 15, ey + 5, SW, SH, zoom=Z * 1.02, rot=0.05, strength=0.2, light=(s0 + 600, ey + 150), radius=2300)
    frame(t_36 + 0.5, ex + 25, ey + 5, SW, SH, zoom=Z * 1.03, rot=-0.05, strength=0.2, light=(s0 + 700, ey + 200), radius=2300)
    frame(L(17) + 0.3, ex + 30, ey + 10, SW, SH, zoom=Z * 1.04, rot=-0.12, strength=0.2, light=(e0, ey + 150), radius=2300)
    frame(E(17) - 0.1, ex + 35, ey + 10, SW, SH, zoom=Z * 1.045, rot=-0.18, strength=0.2, light=(ex + 300, ey + 100), radius=2800)

    # ================================================================ F  the index, the 3.7%, the October gap: lines 18-22
    fx, fy = ctx.st(1, 5)
    lx = fx - 1740
    head("THE INDEX  ·  " + F.IDX_BASE, lx, fy - 620, L(18) - 0.4, align="left", max_w=1900)
    t_324, t_336 = W(18, "three twenty"), W(18, "three thirty")
    add(Txt("SEPT 2025", lx, fy - 380, 110, L(18) - 0.2, rgb=MUTE, align="left", track=0.07))
    add(Land(lx, fy - 120, 260, F.CPI["2025-09"], t_324 - 0.02, fmt=lambda v: F.IDX0_S, align="left", spin_from=L(18) - 0.2))
    add(Arrow((lx + 830, fy - 210), (lx + 1060, fy - 210), t_336 - 0.3, dur=0.3, width=16, head=60, rgb=MUTE))
    add(Txt("SEPT 2026", lx + 1140, fy - 380, 110, t_336 - 0.3, rgb=MUTE, align="left", track=0.07))
    add(Land(lx + 1140, fy - 120, 260, F.CPI["2026-09"], t_336 - 0.02, fmt=lambda v: F.IDX1_S, align="left",
             spin_from=L(18) - 0.2))
    t_37b = W(19, "three point")
    add(Txt("=", lx, fy + 250, 200, t_37b - 0.1, rgb=MUTE, align="left"))
    add(Land(lx + 170, fy + 250, 300, F.YOY_SEP26 * 100, t_37b - 0.02, fmt=lambda v: F.YOY_PLUS, rgb=ACCENT, align="left",
             spin_from=L(19) - 0.1))
    add(Txt("IN 12 MONTHS", lx + 175, fy + 370, 100, t_37b + 0.2, align="left", track=0.07))
    note("BLS SERIES CUUR0000SA0  ·  " + F.IDX_BASE.split(" · ")[0], lx, fy + 745, W(19, "checked"), align="left", max_w=1900)
    # right column. line 19: when these numbers were checked; lines 20-21: October 2026 has no 12-month figure, and why
    rx2 = fx + 420
    t_chk, t_oct, t_none = W(19, "checked"), W(20, "October"), W(20, "no yearly")
    add(Txt("AS CHECKED " + F.CHECKED, rx2, fy - 600, 130, t_chk - 0.05, align="left", track=0.05, max_w=1400))
    add(Txt("LATEST: SEPT 2026  ·  RELEASED " + F.RELEASED, rx2, fy - 490, 92, t_chk + 0.15, rgb=MUTE, align="left", track=0.06,
            max_w=1400))
    add(Txt("OCT 2026", rx2, fy - 310, 110, L(19) + 0.6, rgb=MUTE, align="left", track=0.07))
    add(Block(rx2, fy - 270, rx2 + 620, fy - 70, L(19) + 0.6, dur=0.01, rgb=GHOST, dash=(36, 24), width=8, radius=14))
    add(Txt("?", rx2 + 310, fy - 115, 170, L(19) + 0.6, rgb=GHOST, t_out=t_none - 0.6))
    add(Txt("—", rx2 + 310, fy - 125, 200, t_none - 0.02, rgb=ACCENT))
    add(Txt("NO 12-MONTH FIGURE", rx2 + 700, fy - 145, 100, t_none + 0.1, rgb=ACCENT, align="left", track=0.06, max_w=680))
    t_shut, t_coll = W(21, "shutdown"), W(21, "collected")
    exc = add(Excerpt(fx + 1150, fy + 400, 1420, 720, t_shut - 0.3, kicker="BLS NOTICE  ·  " + F.NOTICE + "  ·  TYPESET EXCERPT",
                      text=F.Q_NO_DATA + ".", size=100, rows_before=0, rows_after=0, rot=1.0))
    for (mx_, my_), mw in exc.spans(res, "did not collect survey data for October 2025"):
        add(Marker(mx_, my_ - 30, mw, 100, t_coll - 0.15, dur=0.5, rot=1.0, rgb=ACCENT, alpha=0.55))
    t_small, t_is = W(22, "sounds small"), W(22, "is it")
    add(Txt("?", lx + 1000, fy + 280, 330, t_is - 0.05, rgb=ACCENT, align="left"))
    vx, vy = ctx.along(1, 5)
    ax2, ay2 = fx + vx * 1500, fy + 860 + vy * 200
    add(Arrow((fx + vx * 400, fy + 860), (ax2 + vx * 900, ay2 + vy * 900), t_is + 0.05, dur=0.5, width=20, head=85, rgb=ACCENT,
              sfx=True))
    # line 18: CLOSE on the index pair (the rest of the field fills on the pull-back)
    frame(L(18) + 0.5, lx + 880, fy - 370, 1900, 760, zoom=1.60, rot=0.1, strength=0.18, light=(lx + 500, fy - 250), radius=1500)
    frame(t_336 + 0.25, lx + 890, fy - 365, 1900, 760, zoom=1.63, rot=0.05, strength=0.18, light=(lx + 1300, fy - 250), radius=1500)
    frame(E(18) + 0.05, lx + 895, fy - 362, 1900, 760, zoom=1.64, rot=0.03, strength=0.18, light=(lx + 1300, fy - 250), radius=1500)
    frame(L(19) + 0.55, fx + 20, fy + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(lx + 600, fy + 250), radius=2400)
    frame(L(20) + 0.3, fx + 30, fy + 5, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(rx2 + 600, fy - 350), radius=2300)
    frame(L(21) + 0.3, fx + 35, fy + 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, light=(fx + 1060, fy + 200), radius=2300)
    frame(L(22) + 0.2, fx + 25, fy + 10, SW, SH, zoom=Z * 1.035, rot=-0.1, strength=0.2, light=(lx + 700, fy + 250), radius=2600)
    # last key 0.15 s BEFORE the line ends: the camera follows the arrow out into the turn
    frame(E(22) - 0.15, fx + 30 + vx * 60, fy + 5, SW, SH, zoom=Z * 1.035, rot=0.0, strength=0.2,
          light=(fx + vx * 600, fy + 500), radius=2900)
