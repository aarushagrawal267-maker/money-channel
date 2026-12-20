"""Chapter 1  THE SNOWBALL  (lines 1-18).  Band 1, the top stretch of the hill; read RIGHT -> LEFT (the ball rolls left).

Stations (ctx.st(1, k), k = 0..5 in visiting order: x = 23000, 18400, 13800, 9200, 4600, 0):
    A k=0  lines 1-3    FRAME 0, the hook: SAME $96,000 IN. / WHY 2.4× THE MONEY? and two piles of snow blocks already
                        built (ONE BLOCK = $1,000): the same 96 white blocks at the foot of each, orange growth on top:
                        SAM $203K, MAYA $494K (AT 65). "same": an orange bracket under each white base (96 = 96);
                        "two hundred": Sam's figure underlined; "half a million": Maya's underlined in orange
    B k=1  lines 4-5    the two plans on one age ruler (25 ... 65): Maya's deposit strip, $200 / month for 40 years; Sam's
                        dashed empty years (25-45), then a strip twice as tall for 20 years: = $96,000 in both
                        (the same area)
    C k=2  lines 6-7    balance by age, assumed 7 %: Sam's line (navy) from 45, Maya's (orange) from 25; $203K / $494K at
                        the ends; 2.4× on "two and a half"; line 7: Maya's head start bracketed on the age axis
    D k=3  lines 8-9    a snowball rolls in and grows along a little track: COMPOUND INTEREST; four sign slots wait (1-4),
                        then AMOUNT / RATE / TIME / LEAKS plant on "each one works"; an orange ? tag: WHICH ONE IS
                        MOST UNDERESTIMATED? on "underestimate" (not answered until chapter 4)
    E k=4  lines 10-14  $10,000 at 7 %: $10,000 lands on "ten", 7% A YEAR on "seven", ASSUMED stamped on "example";
                        YEAR 1 · 7% × $10,000: an orange bar of $700; YEAR 2 · 7% × $10,700: a bar of $749 = the same
                        $700 + a $49 sliver (bright orange, ringed): +$49 · 7% OF LAST YEAR'S $700, an arrow from the
                        year-1 bar into the sliver on "interest on"
    F k=5  lines 15-18  thirty columns ($10,000 at 7 %, nothing added; white = the $10,000, orange = growth) cascade in;
                        year 30's last slice bracketed: +$4,980 IN YEAR 30; a dashed navy line: SIMPLE $31,000; COMPOUND
                        $76,123 at the top; an orange arrow runs out LEFT to the bend (the turn: payoff sign
                        INTEREST ON INTEREST · $76K VS $31K, the ball rolls round the bend into chapter 2)
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll). Nothing here may be added after
E(18) + 0.4; scene.py adds the turn.
"""
import kit
from kit import Tag, Txt
from engine import PenMark, Stamp

from items import (ICE, INK, MUTE, ORANGE, ORANGE_FILL, WHITE, Arrow, Ball, Block, Blocks, Bracket, Columns, Curve, Rule,
                   Ruler, Run, Sign, Strip, Veil, Words)


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    Kf = F.K

    # ================================================================ A  the hook (frame 0): lines 1-3
    ax, ay = ctx.st(1, 0)
    qx = ax - 1760                                                  # the question, left-aligned
    add(Words([("SAME ", INK), ("$96,000", INK), (" IN.", INK)], qx, ay - 470, 250, -1.0))
    add(Words([("WHY ", INK), (f"{F.maya / F.sam:.1f}×", ORANGE), (" THE MONEY?", INK)], qx, ay - 200, 250, -1.0))
    # the legend: what a block is
    ly = ay + 120
    add(Blocks(qx, ly + 20, [(1, "white")], 1, 90, -1.0, appear=0, sfx=False))
    add(Txt("YOUR MONEY IN", qx + 140, ly, 110, -1.0, align="left", track=0.06))
    add(Blocks(qx, ly + 200, [(1, "orange")], 1, 90, -1.0, appear=0, sfx=False))
    add(Txt("GROWTH", qx + 140, ly + 180, 110, -1.0, rgb=ORANGE, align="left", track=0.06))
    add(Txt(F.UNIT, qx, ly + 390, 120, -1.0, align="left", track=0.06))
    note(f"{F.EXAMPLE}  ·  {F.ASSUMED.split(' · ')[0]}  ·  AT AGE 65", qx, ay + 760, -1.0, align="left", max_w=1500)
    # the two piles (20 blocks a row, one scale): Sam left, Maya right
    cell, gap, cols = 36, 6, 20
    pw = cols * (cell + gap) - gap
    base = ay + 600
    sx0, mx0 = ax - 160, ax + 1800 - pw
    w_in = F.IN_BLOCKS
    sam = add(Blocks(sx0, base, [(w_in, "white"), (F.SAM_BLOCKS - w_in, "orange")], cols, cell, -1.0, gap=gap, appear=0, sfx=False))
    maya = add(Blocks(mx0, base, [(w_in, "white"), (F.MAYA_BLOCKS - w_in, "orange")], cols, cell, -1.0, gap=gap, appear=0, sfx=False))
    add(Rule((sx0 - 60, base + 12), (mx0 + pw + 60, base + 12), -1.0, dur=0.01, width=10, rgb=INK))
    add(Txt("SAM", sx0 + pw / 2, base + 140, 110, -1.0, track=0.1))
    add(Txt("MAYA", mx0 + pw / 2, base + 140, 110, -1.0, track=0.1))
    ys, ym = sam.top_y() - 55, maya.top_y() - 55
    add(Land(sx0 + pw / 2, ys, 190, F.sam, -1.0, fmt=Kf))
    add(Land(mx0 + pw / 2, ym, 190, F.maya, -1.0, fmt=Kf, rgb=ORANGE))
    assert ym - 190 * 0.72 > ay - 700, ym                       # Maya's figure stays inside the top of the station
    # "the same": both white bases bracketed in orange
    t_same = W(1, "same")
    wtop = base - ((w_in + cols - 1) // cols) * (cell + gap) + gap
    for x0 in (sx0, mx0):
        add(Rule((x0 + pw + 40, wtop), (x0 + pw + 40, base), t_same + 0.05, dur=0.35, width=16, rgb=ORANGE, sfx=True))
        add(Txt(f"{w_in}", x0 + pw + 70, wtop + 120, 120, t_same + 0.2, rgb=ORANGE, align="left"))
    t_200, t_half = W(2, "two hundred"), W(3, "half")
    add(PenMark("underline", sx0 + pw / 2, ys + 40, tw(Kf(F.sam), 190) + 60, 14, t_in=t_200 + 0.1, dur=0.45, width=14, seed=3, rgb=INK))
    add(PenMark("underline", mx0 + pw / 2, ym + 40, tw(Kf(F.maya), 190) + 60, 14, t_in=t_half + 0.05, dur=0.45, width=16, seed=4, rgb=ORANGE))
    # camera: nearly still at frame 0 (the hook reads at once), then the light walks Sam -> Maya
    z0 = frame(0.0, ax - 20, ay - 10, SW, 1700, rot=-0.25, strength=0.16, radius=3300)
    frame(W(1, "ninety") + 0.2, ax + 10, ay - 10, SW, 1700, zoom=z0 * 1.012, rot=-0.1, strength=0.18, radius=3200,
          light=(ax + 300, ay + 200))
    frame(t_200 + 0.3, ax + 40, ay, SW, 1700, zoom=z0 * 1.025, rot=0.05, strength=0.2, radius=2600, light=(sx0 + pw / 2, ay + 250))
    frame(t_half + 0.2, ax + 60, ay - 10, SW, 1700, zoom=z0 * 1.04, rot=0.2, strength=0.2, radius=2600, light=(mx0 + pw / 2, ay - 50))
    frame(E(3) + 0.1, ax + 70, ay - 15, SW, 1700, zoom=z0 * 1.045, rot=0.25, strength=0.2, radius=2600, light=(mx0 + pw / 2, ay - 50))

    # ================================================================ B  the two plans: lines 4-5
    bx, by = ctx.st(1, 1)
    head("TWO PLANS  ·  " + F.EXAMPLE, bx - 1750, by - 620, L(4) - 0.4, align="left")
    a0, a1 = bx - 1600, bx + 1600                                   # age 25 .. 65 on one ruler
    px_y = (a1 - a0) / 40.0
    ax_ = lambda age: a0 + (age - 25) * px_y                        # noqa: E731
    ry = by + 470
    add(Ruler(a0, a1, ry, L(4) - 0.4, ticks=[(ax_(a), f"AGE {a}" if a == 25 else str(a)) for a in (25, 35, 45, 55, 65)],
              minor=[ax_(a) for a in range(25, 66, 5)], size=100, dur=0.6))
    hm = 160                                                        # Maya: $200 a month -> 160 tall; Sam twice as tall
    m0, m1 = by - 350, by - 350 + hm                                # (clear of the header: MAYA's label 134 px under it)
    s1 = by + 350
    s0 = s1 - 2 * hm
    assert abs((a1 - a0) * hm - (a1 - ax_(45)) * 2 * hm) < 1e-6     # the same area = the same $96,000
    t_maya, t_m200 = W(4, "Maya"), W(4, "two hundred")
    add(Strip(a0, m0, a1, m1, L(4) - 0.35, dash=(30, 22), width=7, t_out=t_m200 + 0.5))           # skeletons wait
    add(Strip(a0, s1 - 2 * hm, a1, s1, L(4) - 0.25, dash=(30, 22), width=7, t_out=W(5, "waits") - 0.1))
    add(Txt("MAYA", a0, m0 - 50, 120, L(4) - 0.3, align="left", track=0.1))
    add(Txt(f"${F.MAYA_PLAN['monthly']} / MONTH  ·  {F.MAYA_PLAN['years']} YEARS", a0 + 330, m0 - 50, 100, t_m200, rgb=MUTE, align="left",
            track=0.06))
    add(Strip(a0, m0, a1, m1, t_m200 - 0.1, dur=1.4, dividers=F.MAYA_PLAN["years"], width=8))
    t_sam, t_wait, t_400 = W(5, "Sam"), W(5, "waits"), W(5, "four hundred")
    add(Txt("SAM", a0, s0 - 50, 120, L(4) - 0.2, align="left", track=0.1))
    add(Strip(a0, s0, ax_(45), s1, t_wait - 0.05, dash=(30, 22), width=8))
    add(Txt("WAITS 20 YEARS", (a0 + ax_(45)) / 2, (s0 + s1) / 2 + 40, 110, t_wait + 0.15, rgb=MUTE, track=0.08))
    add(Txt(f"${F.SAM_PLAN['monthly']} / MONTH  ·  {F.SAM_PLAN['years']} YEARS", ax_(45), s0 - 50, 100, t_400, rgb=MUTE, align="left",
            track=0.06))
    add(Strip(ax_(45), s0, a1, s1, t_400 - 0.1, dur=0.9, dividers=F.SAM_PLAN["years"], width=8))
    t_eq = W(5, "catch") - 0.1
    add(Land((a0 + a1) / 2, m1 - 40, 120, F.maya_in, t_eq, fmt=lambda v: f"= ${v:,.0f}", z=72))
    add(Land((ax_(45) + a1) / 2, (s0 + s1) / 2 + 45, 120, F.sam_in, t_eq + 0.15, fmt=lambda v: f"= ${v:,.0f}", z=72))
    note(F.MONTHLY_NOTE, bx, by + 760, L(4) - 0.2, max_w=3000)                   # from the start: the frame is never half empty
    frame(L(4) + 0.45, bx + 20, by, SW, SH, rot=0.2, strength=0.2, light=(bx, m0), radius=2600)
    frame(t_m200 + 0.5, bx + 0, by, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, light=(bx, m0 + 100), radius=2700)
    frame(L(5) + 0.4, bx - 20, by + 10, SW, SH, zoom=Z * 1.03, rot=-0.05, strength=0.2, light=(bx, s0 + 100), radius=2700)
    frame(t_400 + 0.4, bx - 30, by + 15, SW, SH, zoom=Z * 1.045, rot=-0.15, strength=0.2, light=(bx + 400, s0 + 150), radius=2600)
    frame(E(5) - 0.15, bx - 35, by + 20, SW, SH, zoom=Z * 1.055, rot=-0.2, strength=0.2, light=(bx, by - 50), radius=2800)

    # ================================================================ C  balance by age: lines 6-7
    cx, cy = ctx.st(1, 2)
    head("BALANCE BY AGE  ·  " + F.ASSUMED.split(" · ")[0], cx - 1750, cy - 620, L(6) - 0.4, align="left")
    g0, g1 = cx - 1650, cx + 700                                    # age 25 .. 65
    gb, gt = cy + 300, cy - 540                                     # $0 .. $500K
    vmax = 500e3
    gx = lambda age: g0 + (age - 25) * (g1 - g0) / 40.0              # noqa: E731
    gy = lambda v: gb - (gb - gt) * v / vmax                         # noqa: E731
    add(Ruler(g0, g1, gb, L(6) - 0.45, ticks=[(gx(a), f"AGE {a}" if a == 25 else str(a)) for a in (25, 35, 45, 55, 65)],
              minor=[gx(a) for a in range(25, 66, 5)], size=100, dur=0.5))
    sam_pts = [(gx(a), gy(v)) for a, v in zip(F.ages, F.sam_path) if a >= 45]
    maya_pts = [(gx(a), gy(v)) for a, v in zip(F.ages, F.maya_path)]
    t_s6, t_m6, t_25 = W(6, "Sam"), W(6, "Maya"), W(6, "two and")
    add(Curve(sam_pts, t_s6 - 0.05, dur=1.0, width=14, rgb=INK))
    add(Curve(maya_pts, t_m6 - 0.1, dur=0.85, width=20, rgb=ORANGE))                  # ends before "two and" (2.4x)
    add(Land(g1 + 60, gy(F.sam) + 60, 160, F.sam, t_s6 + 0.95, fmt=Kf, align="left", spin_from=L(6) - 0.4))
    add(Land(g1 + 60, gy(F.maya) + 60, 160, F.maya, t_m6 + 0.78, fmt=Kf, align="left", rgb=ORANGE, spin_from=L(6) - 0.4))
    add(Txt("SAM", g1 + 60, gy(F.sam) + 170, 95, t_s6 + 0.6, align="left", track=0.1))
    add(Txt("MAYA", g1 + 60, gy(F.maya) + 170, 95, t_m6 + 0.8, rgb=ORANGE, align="left", track=0.1))
    rx_ = cx + 1380                                                 # 2.4x in the right column, between the two ends
    add(Rule((g1 + 520, gy(F.maya) - 20), (g1 + 520, gy(F.sam) - 50), t_25 - 0.2, dur=0.4, width=12, rgb=ORANGE, sfx=True))
    add(Land(rx_ + 60, (gy(F.maya) + gy(F.sam)) / 2 + 110, 300, F.maya / F.sam, t_25, fmt=lambda v: f"{v:.1f}×", rgb=ORANGE, hit=0.3, max_w=520))
    add(Txt("AS MUCH", rx_ + 60, (gy(F.maya) + gy(F.sam)) / 2 + 230, 100, t_25 + 0.2, rgb=MUTE, track=0.1))
    # line 7: the same dollars in; the only difference is WHEN: Maya's head start on the age axis
    t_when = W(7, "when")
    add(Bracket(gx(25), gx(45), gb + 215, t_when - 0.1, tick=-50, dur=0.5, width=14, rgb=ORANGE))
    add(Txt("MAYA'S HEAD START: 20 YEARS", (gx(25) + gx(45)) / 2, gb + 340, 100, t_when + 0.15, rgb=ORANGE, track=0.06))
    add(Txt("BOTH PUT IN", rx_ + 60, cy + 420, 100, W(7, "Same") + 0.1, rgb=MUTE, track=0.08))
    add(Land(rx_ + 60, cy + 560, 150, F.maya_in, W(7, "Same") + 0.15, fmt=lambda v: f"${v:,.0f}"))
    note(f"{F.EXAMPLE}  ·  {F.MONTHLY_NOTE}", cx, cy + 760, L(6) + 0.4, max_w=3200)
    frame(L(6) + 0.45, cx + 0, cy, SW, SH, rot=-0.2, strength=0.2, light=(gx(55), gy(F.sam)), radius=2600)
    frame(t_m6 + 0.6, cx + 10, cy - 10, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(gx(50), gy(250e3)), radius=2800)
    frame(t_25 + 0.3, cx + 30, cy - 10, SW, SH, zoom=Z * 1.035, rot=0.05, strength=0.2, light=(g1, gy(350e3)), radius=2600)
    frame(L(7) + 0.4, cx + 10, cy + 10, SW, SH, zoom=Z * 1.04, rot=0.15, strength=0.2, light=(gx(35), gb), radius=2700)
    frame(E(7) - 0.15, cx + 0, cy + 15, SW, SH, zoom=Z * 1.05, rot=0.2, strength=0.2, light=(gx(35), gb + 100), radius=2700)

    # ================================================================ D  compound interest: the snowball; four numbers: lines 8-9
    dx, dy = ctx.st(1, 3)
    t_comp, t_four = W(8, "compound"), W(8, "four")
    # a snowball rolls in from the left along its own little track and grows as it comes (the film's picture of it)
    import math
    pts = [(dx - 1750 + i * 28, dy + 260 - 120 * math.sin(i / 40 * math.pi / 2)) for i in range(41)]
    bxr, byr = pts[-1]
    mini = Run(pts, [(t_comp - 1.0, 0.0), (t_comp + 0.6, 1e9)], r0=45, r1=330, step=20, t_in=t_comp - 1.0)
    mini.z = 35
    mini.keys = [(t_comp - 1.0, 0.0), (t_comp + 0.6, mini.length)]
    add(mini)
    add(Txt("COMPOUND INTEREST", dx - 1000, dy + 700, 150, t_comp + 0.1, rgb=ORANGE, track=0.06))
    add(Txt("IT GROWS ON WHAT IT HAS ALREADY GATHERED", dx - 950, dy - 520, 100, t_comp + 0.5, rgb=MUTE, track=0.06, max_w=1450))
    # four signs: dashed slots, then the levers
    sw_, sh_ = 760, 330
    slots = [(dx + 520, dy - 330), (dx + 1350, dy - 330), (dx + 520, dy + 120), (dx + 1350, dy + 120)]
    names = ("AMOUNT", "RATE", "TIME", "LEAKS")
    t_each = W(9, "each")
    for k, (x, y) in enumerate(slots):
        add(Strip(x - sw_ / 2, y - sh_ / 2, x + sw_ / 2, y + sh_ / 2, L(8) - 0.35 + 0.08 * k, dash=(28, 20), width=7,
                  t_out=t_each + 0.12 * k - 0.45))
        add(Txt(str(k + 1), x, y + 50, 150, t_four - 0.1 + 0.1 * k, rgb=ICE, t_out=t_each + 0.12 * k - 0.45))
        add(Sign(x, y, sw_, sh_, t_each + 0.12 * k, num=k + 1, title=names[k], sfx=(k == 0)))
    add(Txt("FOUR NUMBERS", dx + 935, dy - 620, 110, t_four, rgb=MUTE, track=0.1))
    t_und = W(9, "underestimate")
    add(Tag("?  ONE OF THESE IS THE MOST UNDERESTIMATED", dx + 935, dy + 430, 92, t_und - 0.1, rgb=ORANGE))
    frame(L(8) + 0.45, dx - 60, dy, SW, SH, rot=-0.2, strength=0.2, light=(dx - 900, dy + 100), radius=2400)
    frame(t_comp + 0.5, dx - 40, dy + 5, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(dx - 900, dy + 200), radius=2500)
    frame(t_four + 0.3, dx + 0, dy, SW, SH, zoom=Z * 1.03, rot=0.05, strength=0.2, light=(dx + 900, dy - 100), radius=2600)
    frame(t_each + 0.6, dx + 15, dy + 10, SW, SH, zoom=Z * 1.045, rot=0.15, strength=0.2, light=(dx + 900, dy), radius=2600)
    frame(E(9) - 0.1, dx + 20, dy + 15, SW, SH, zoom=Z * 1.055, rot=0.2, strength=0.2, light=(dx + 900, dy + 250), radius=2600)

    # ================================================================ E  $10,000, year one, year two: lines 10-14
    ex, ey = ctx.st(1, 4)
    lx = ex - 1150                                                  # the left column's centre
    t_10k, t_7 = W(10, "ten"), W(10, "seven")
    add(Land(lx, ey - 330, 300, F.L0, t_10k, fmt=lambda v: f"${v:,.0f}", spin_from=L(10) - 0.4))
    add(Txt("YOU INVEST ONCE", lx, ey - 650, 100, L(10) - 0.4, rgb=MUTE, track=0.1))
    add(Land(lx, ey - 40, 200, F.R * 100, t_7, fmt=lambda v: f"{v:.0f}% A YEAR", rgb=ORANGE))
    add(Stamp("ASSUMED", lx, ey + 150, size=120, rot=-6, t_in=W(11, "example") - 0.05, rgb=INK))
    t_10700 = W(13, "ten thousand seven")
    add(Land(lx + 70, ey + 470, 160, F.bal(1), t_10700 - 0.05, fmt=lambda v: f"YEAR 2 STARTS AT ${v:,.0f}", rgb=INK, max_w=1250))
    add(Txt(f"= ${F.L0:,} + ${F.YEAR1}", lx + 70, ey + 610, 100, t_10700 + 0.2, rgb=MUTE, track=0.06))
    # the right column: what each year earns, on one scale ($749 -> 1500 px)
    x0 = ex - 300
    sc = 1500.0 / F.YEAR2
    w700, w49 = F.YEAR1 * sc, F.EXTRA49 * sc
    t_earned, t_700 = W(12, "earned"), W(12, "seven")
    y1a, y1b = ey - 360, ey - 200
    add(Txt(f"YEAR 1  ·  7% × ${F.L0:,}", x0, y1a - 60, 110, L(12) - 0.2, align="left", track=0.06))
    add(Block(x0, y1a, x0 + w700, y1b, L(12) - 0.2, rgb=ICE, dash=(30, 22), width=8, radius=6, z=5, t_out=t_earned))   # waits
    add(Block(x0, y1a, x0 + w700, y1b, t_earned - 0.05, dur=0.5, rgb=ORANGE_FILL, radius=6, sfx=True))
    add(Land(x0 + w700 + 50, y1b - 30, 150, F.YEAR1, t_700, fmt=lambda v: f"${v:,.0f}", align="left", spin_from=L(12) - 0.2))
    t_y2, t_749 = W(13, "two"), W(14, "seven")
    y2a, y2b = ey + 40, ey + 200
    add(Txt(f"YEAR 2  ·  7% × ${F.bal(1):,.0f}", x0, y2a - 60, 110, t_y2 - 0.05, align="left", track=0.06))
    add(Block(x0, y2a, x0 + w700 + w49, y2b, t_y2 - 0.05, rgb=ICE, dash=(30, 22), width=8, radius=6, z=5, t_out=t_749))   # waits
    add(Block(x0, y2a, x0 + w700, y2b, t_749 - 0.15, dur=0.45, rgb=ORANGE_FILL, radius=6, sfx=True))
    add(Block(x0 + w700 + 6, y2a, x0 + w700 + w49, y2b, t_749 + 0.25, dur=0.25, rgb=ORANGE, radius=4))
    add(Land(x0 + w700 + w49 + 50, y2b - 30, 150, F.YEAR2, W(14, "forty-nine") - 0.05, fmt=lambda v: f"${v:,.0f}", align="left",
             spin_from=t_y2))
    t_49, t_ioi = W(14, "forty-nine", nth=1), W(14, "interest on")
    add(PenMark("ellipse", x0 + w700 + w49 / 2, (y2a + y2b) / 2, w49 + 150, 290, t_in=t_49 - 0.05, dur=0.45, width=14, seed=6, rgb=ORANGE))
    add(Land(x0 + w700 + w49 / 2, y2b + 260, 190, F.EXTRA49, t_49, fmt=lambda v: f"+${v:,.0f}", rgb=ORANGE))
    add(Txt(f"7% OF LAST YEAR'S ${F.YEAR1}", x0 + w700 + w49 / 2, y2b + 380, 100, t_49 + 0.25, rgb=ORANGE, track=0.06, max_w=1350))
    add(Arrow((x0 + w700 - 40, y1b + 30), (x0 + w700 + w49 / 2, y2a - 30), t_ioi - 0.1, dur=0.5, width=14, head=60, rgb=ORANGE, sfx=True))
    add(Txt(f"THE SAME ${F.YEAR1}", x0 + w700 / 2, (y2a + y2b) / 2 + 40, 110, t_749 + 0.3, rgb=WHITE, track=0.06))
    cam(L(10) + 0.45, lx + 230, ey - 210, 1.22, 0.2, radius=1500, strength=0.18, light=(lx, ey - 250))   # close: the left half
    cam(t_7 + 0.4, lx + 250, ey - 190, 1.25, 0.1, radius=1500, strength=0.18, light=(lx, ey - 100))
    cam(E(11) - 0.1, lx + 260, ey - 180, 1.27, 0.0, radius=1500, strength=0.18, light=(lx, ey))
    # the pulled-back group spans ey - 724 (YOU INVEST ONCE) .. ey + 610: keys at ey - 60 .. ey - 40 centre it in the safe box
    frame(L(12) + 0.4, ex - 20, ey - 60, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(x0 + 700, y1a), radius=2600)
    frame(L(13) + 0.4, ex - 10, ey - 55, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(x0 + 500, ey + 100), radius=2700)
    frame(t_749 + 0.4, ex + 0, ey - 50, SW, SH, zoom=Z * 1.045, rot=-0.15, strength=0.2, light=(x0 + 900, y2a + 100), radius=2500)
    frame(t_ioi + 0.4, ex + 5, ey - 45, SW, SH, zoom=Z * 1.06, rot=-0.25, strength=0.2, light=(x0 + w700, ey + 150), radius=2400)
    frame(E(14) - 0.1, ex + 5, ey - 40, SW, SH, zoom=Z * 1.065, rot=-0.3, strength=0.2, light=(x0 + w700, ey + 200), radius=2400)

    # ================================================================ F  thirty years: lines 15-18
    fx, fy = ctx.st(1, 5)
    head(f"${F.L0:,} AT 7% A YEAR  ·  NOTHING ADDED", fx - 1750, fy - 620, L(15) - 0.4, align="left")
    cb = fy + 520                                                   # the columns' base
    csc = 1150.0 / F.bal(30)                                        # $76,123 -> 1150 px
    c0, cp, cw = fx - 520, 75, 54                                   # 30 columns from fx - 520 to fx + 1730
    data = [(F.L0 * csc, (F.bal(y) - F.L0) * csc) for y in range(1, 31)]
    t_each15 = W(15, "each")
    colm = add(Columns(c0, cb, data, L(15) + 0.05, w=cw, pitch=cp, cascade=W(15, "more") - L(15) - 0.3, highlight=29,
                       t_hi=W(16, "thirty") + 0.1))
    add(Ruler(c0 - 30, c0 + 30 * cp, cb + 10, L(15) - 0.45, ticks=[(c0 + (y - 1) * cp + cw / 2, str(y)) for y in (1, 10, 20, 30)],
              size=90, dur=0.4))
    add(Txt("YEAR", c0 - 80, cb + 135, 90, L(15) - 0.3, rgb=MUTE, align="right", track=0.08))
    # year 30's own growth: the last slice
    x30 = c0 + 29 * cp
    y29, y30 = cb - F.bal(29) * csc, cb - F.bal(30) * csc
    t_5k = W(16, "five")
    add(Rule((x30 - 40, y30), (x30 - 40, y29), t_5k - 0.2, dur=0.3, width=14, rgb=ORANGE, sfx=True))
    add(Rule((x30 - 60, y30), (x30 - 20, y30), t_5k - 0.2, dur=0.2, width=12, rgb=ORANGE))
    add(Rule((x30 - 60, y29), (x30 - 20, y29), t_5k - 0.2, dur=0.2, width=12, rgb=ORANGE))
    lx2 = fx - 1750                                                 # the labels' column (left)
    add(Land(lx2, fy - 300, 200, F.int30, t_5k, fmt=lambda v: f"+${v:,.0f}", rgb=ORANGE, align="left"))
    add(Txt("EARNED IN YEAR 30 ALONE", lx2, fy - 190, 100, t_5k + 0.2, rgb=ORANGE, align="left", track=0.06))
    add(Arrow((lx2 + 1000, fy - 360), (x30 - 90, (y29 + y30) / 2), t_5k + 0.3, dur=0.5, width=12, head=55, rgb=ORANGE))
    # simple interest: a dashed straight line, $10,000 -> $31,000 over 30 years
    t_simple, t_31 = W(17, "Simple"), W(17, "thirty-one")
    sp = [(c0 + cw / 2 - cp, cb - F.L0 * csc), (x30 + cw / 2, cb - F.simple30 * csc)]
    add(Curve(sp, t_simple, dur=1.0, width=12, rgb=INK, dot=True, dash=(40, 28)))
    add(Land(lx2, fy + 100, 160, F.simple30, t_31, fmt=lambda v: f"SIMPLE: ${v:,.0f}", align="left"))
    add(Txt("INTEREST ON THE ORIGINAL $10,000 ONLY", lx2, fy + 210, 95, t_31 + 0.2, rgb=MUTE, align="left", track=0.06))
    t_76 = W(18, "seventy")
    add(Land(lx2, fy + 430, 180, F.bal(30), t_76, fmt=lambda v: f"COMPOUND: ${v:,.0f}", rgb=ORANGE, align="left", max_w=1250))
    add(PenMark("ellipse", x30 + cw / 2, y30 - 10, 200, 150, t_in=t_76 + 0.1, dur=0.4, width=12, seed=8, rgb=ORANGE))
    add(Arrow((lx2 + 300, fy + 600), (fx - 2050, fy + 600), W(18, "to grow") - 0.3, dur=0.55, width=16, head=80, rgb=ORANGE, sfx=True))
    note(f"{F.ASSUMED.split(' · ')[0]} ({F.EXAMPLE})  ·  WHITE: THE $10,000  ·  ORANGE: GROWTH", fx - 200, fy + 760, L(15) + 0.4,
         max_w=3000)
    frame(L(15) + 0.45, fx + 60, fy, SW, SH, rot=-0.2, strength=0.2, light=(fx + 600, fy + 200), radius=2600)
    frame(t_each15 + 1.6, fx + 40, fy - 5, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(fx + 900, fy), radius=2700)
    frame(t_5k + 0.4, fx + 0, fy - 10, SW, SH, zoom=Z * 1.035, rot=0.05, strength=0.2, light=(fx, fy - 250), radius=2700)
    frame(t_31 + 0.4, fx - 20, fy, SW, SH, zoom=Z * 1.045, rot=0.15, strength=0.2, light=(fx - 700, fy + 100), radius=2700)
    frame(E(18) + 0.1, fx - 40, fy + 10, SW, SH, zoom=Z * 1.05, rot=0.25, strength=0.2, light=(fx - 900, fy + 400), radius=2600)
