"""Chapter 4  IV · WHAT RESEARCH SAYS  (lines 47-58).  Row 4 (y = 8,100), travelled RIGHT -> LEFT: panels 4A..4F at
x = 27,000, 21,600 ... 0. Chapter III ended on an open question (3F: a vermilion ? and the tag WHAT RESEARCH SAYS ·
CHAPTER IV); this chapter answers it, fairly: the research LINKS small wins to finishing (LINKED TO, NOT PROOF), and the
math still favours the avalanche (≈ $587 in the example).

Panels (ctx.st(4, k), k = 0..5 in visiting order):
    A k=0  lines 47-48  GAL & MCSHANE · 2012: the tag WHAT RESEARCH SAYS · CHAPTER IV (3F's, back); GAL & MCSHANE lights
                        on "Gal", 2012 · KELLOGG on "Kellogg"; ≈ 6,000 PEOPLE lands on "six" and sixty small figures ink in
                        a sweep (ONE FIGURE = 100 PEOPLE); right: the paper's own words (F.GM_QUOTE) typed on a card behind
                        glass in a brass frame (a RECREATION), highlighted in vermilion on "Closing" (closing debt accounts)
                        and "predicted" (predicted successful debt elimination)
    B k=1  lines 49-51  KETTLE, TRUDEL, BLANCHARD & HÄUBL · 2016 on "Kettle"; two rigs of the example's four tanks (an
                        illustration): ONE ACCOUNT AT A TIME (one valve opens wide on "Focusing", one thick vermilion flow)
                        vs SPREAD ACROSS ALL FOUR (four valves half-open on "spreading", four thin flows: the same money,
                        one width scale); MORE MOTIVATION under the focused rig on "boosted"; on "smallest" a dashed ring
                        round its smallest tank and MOST OF ALL: THE SMALLEST TANK
    C k=2  lines 52-53  TWO CAVEATS (badges 1 and 2 on "Two" / "caveats"): 1 · WHAT THE STUDIES SHOW: SMALL WINS and
                        FINISHING joined by a brass chain on "link" (LINKED), the vermilion plate LINKED TO, NOT PROOF on
                        "prove" (FIELD DATA + LAB STUDIES); 2 · THE MATH STAYS THE SAME on "math": 3F's two interest
                        cylinders return (≈ $4,470 / ≈ $5,055, one scale), the snowball's extra turns vermilion and ≈ $587
                        lands on "costs"
    D k=3  lines 54-55  WHICH WAY FOR YOU?: the month's extra rises into a brass THREE-WAY VALVE; its vermilion lever
                        swings left on "avalanche" (IF YOU'LL STAY ON TRACK -> AVALANCHE: LEAST INTEREST, ≈ $587 LESS; that
                        arm fills) and right on "snowball's" (IF A QUICK FIRST WIN HELPS -> SNOWBALL: FIRST WIN 16 MONTHS
                        SOONER, ≈ $587 MORE; the other arm empties, this one fills)
    E k=4  line 56      THE FINISH, as a picture: the example's four tanks drain into one pipe (AVALANCHE OR SNOWBALL), the
                        vermilion flow runs to a chequered FINISH flag that springs up on "finish", the last tank rings dry
                        and $0 lands
    F k=5  lines 57-58  1E's dripping tap returns over Card A's tank ($9,000 at 24%); on "shrink" a vermilion turn arrow
                        round its wheel and a ?; on its supply pipe two gate valves light on their words: BALANCE TRANSFER /
                        CONSOLIDATION LOAN; a vermilion tick under each on "help", a warning triangle on "traps"; the tag
                        LOWER THE RATE? · CHAPTER V; the vermilion arrow out LEFT
Every number comes from ctx.F (facts.py); facts land with ctx.Land (no roll) or are static callbacks (3F's figures);
tank levels are the model's numbers or pictures (4B, 4E: illustrations, said on the panel). Nothing here may be added
after E(58) + 0.4; scene.py adds the turn (U4, J5).
"""
import kit
from kit import Txt

from items import (DEBT, DEBT_INK, INK, MUTE, VERM, VERM_DEEP, Arrow, Badge, Chain, Check, Excerpt, Faucet, FinishFlag,
                   Fitting, FlowPipe, HandWheel, LitTxt, Manifold, People, PipeRun, Plate, Ring, Rule, Tank, TankBand,
                   TurnArrow, TwoWayValve, Warn)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    def tag(text, x, y, t, size=84, left=True):
        tg = kit.Tag(text, 0, 0, size, t, rgb=VERM, text_rgb=(255, 255, 255))
        tg.x = x + (tg.width(res) / 2 if left else -tg.width(res) / 2)
        tg.y = y
        return add(tg)

    def fill_to(v, t0, dur=0.7):
        return lambda t: 0.0 if t <= t0 else v * (1 - (1 - min(1.0, (t - t0) / dur)) ** 3)

    # ================================================================ A  Gal & McShane, 2012: lines 47-48
    ax, ay = ctx.st(4, 0)
    t_lay = L(47) - 0.6
    t_12, t_kel, t_gal = W(47, "twenty twelve"), W(47, "Kellogg"), W(47, "Gal")
    t_six, t_debt = W(47, "six"), W(47, "debt")
    t_close, t_pred = W(48, "Closing"), W(48, "predicted")
    x0 = ax - 1740
    tag("WHAT RESEARCH SAYS  ·  CHAPTER IV", x0, ay - 735, t_lay, size=84)
    add(LitTxt("GAL & MCSHANE", x0, ay - 440, 170, t_lay, t_gal - 0.05, rgb=INK, align="left", track=0.05))
    add(LitTxt("2012  ·  KELLOGG SCHOOL OF MANAGEMENT", x0, ay - 330, 92, t_lay, t_kel - 0.05, rgb=INK, align="left",
               track=0.05))
    add(Land(x0, ay - 95, 210, F.GM_N, t_six - 0.02, fmt=lambda v: F.GM_N_S, align="left", rgb=VERM_DEEP, spin_from=t_lay))
    add(LitTxt("ENROLLED IN DEBT SETTLEMENT", x0, ay + 25, 92, t_lay, t_debt - 0.05, rgb=INK, align="left", track=0.05))
    add(People(x0 + 50, ay + 175, 15, 4, 92, t_lay, t_six + 0.05, dt=0.010, s=86))
    add(Txt(F.GM_FIG_S, x0, ay + 590, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    # the paper's own words on a typed card behind glass (a RECREATION), highlighted on "Closing" / "predicted"
    q = "“" + F.GM_QUOTE + "”"
    lines = ["“closing debt accounts,", "independent of the", "dollar balances of the", "closed accounts,",
             "predicted successful", "debt elimination”"]
    assert " ".join(lines) == q
    cx_card, w_card = ax + 935, 1560
    exc = add(Excerpt(cx_card, ay - 495, w_card, lines, t_lay, size=90, lead=1.52, pad=100,
                      label="THE PAPER'S OWN WORDS", label_size=84,
                      hl=[(t_close - 0.05, [(0, 1, 22)]), (t_pred - 0.05, [(4, 0, 20), (5, 0, 16)])]))
    del exc
    note("SOURCE: " + F.SRC_GM + "  ·  " + F.SRC_GM_K, x0, ay + 690, t_lay, align="left", max_w=3480)
    note(F.RECREATION + ": THE CARD, WITH THE QUOTE AS PUBLISHED  ·  FIELD DATA: " + F.LINKED, x0, ay + 780, t_lay,
         align="left", max_w=3480)
    frame(L(47) + 0.45, ax - 10, ay, SW, SH, rot=-0.1, strength=0.28, light=(ax - 900, ay - 250), radius=2600)
    frame(t_six + 0.2, ax - 15, ay + 5, SW, SH, zoom=Z * 1.01, rot=-0.05, strength=0.28, light=(ax - 1000, ay + 150), radius=2500)
    frame(L(48) + 0.2, ax - 20, ay + 5, SW, SH, zoom=Z * 1.02, rot=0.03, strength=0.28, light=(ax + 900, ay - 100), radius=2500)
    frame(E(48) - 0.15, ax - 25, ay + 8, SW, SH, zoom=Z * 1.028, rot=0.08, strength=0.28, light=(ax + 900, ay + 50), radius=2700)

    # ================================================================ B  Kettle, Trudel et al., 2016: lines 49-51
    bx, by = ctx.st(4, 1)
    t_lay = L(49) - 0.6
    t_ket = W(49, "Kettle")
    t_foc, t_one, t_spr, t_boost = W(50, "Focusing"), W(50, "one"), W(50, "spreading"), W(50, "boosted")
    t_big, t_small = W(51, "biggest"), W(51, "smallest")
    add(LitTxt("KETTLE, TRUDEL, BLANCHARD & HÄUBL  ·  2016", bx - 1740, by - 645, 120, t_lay, t_ket - 0.05, rgb=INK,
               align="left", track=0.05, max_w=3480))
    ppm_b, tw_b, pitch_b = 38.0, 165.0, 290.0
    base_b = by + 100
    hy = by + 330
    rigs = ((bx - 930, "ONE ACCOUNT AT A TIME", t_one - 0.05, "focus"), (bx + 930, "SPREAD ACROSS ALL FOUR", t_spr - 0.05, "spread"))
    for (cx_, lab, t_lab, kind) in rigs:
        xs = [cx_ - 1.5 * pitch_b + pitch_b * k for k in range(4)]
        add(LitTxt(lab, cx_, by - 475, 100, t_lay, t_lab, rgb=INK, track=0.06))
        for k in range(4):
            if kind == "focus":
                opn = (lambda t, k_=k: (0.95 if (k_ == 1 and t > t_foc) else 0.0))
                aim = t_foc if k == 1 else None
            else:
                opn = (lambda t: 0.5 if t > t_spr else 0.0)
                aim = None
            add(Tank(xs[k], base_b, tw_b, ppm_b, 10_000, F.BAL0[k], t_lay, tap=False, seed=100 + k + (4 if kind == "spread" else 0),
                     open=opn, aim_t=aim))
            add(Txt(F.SHORT[k], xs[k], base_b - 10_000 / 1000 * ppm_b - 0.28 * tw_b - 44, 84, t_lay, rgb=MUTE, track=0.04))
        # flows out of the valves into a brass header: the same money each month, one width scale
        y_v = base_b + 0.62 * tw_b - 6
        if kind == "focus":
            add(FlowPipe([(xs[1], y_v), (xs[1], hy - 40)], 96, t_lay, VERM, fill_t=t_foc + 0.1, dur=0.35, glass=130,
                         round_ends=False, speed=300))
        else:
            for k in range(4):
                add(FlowPipe([(xs[k], y_v), (xs[k], hy - 40)], 24, t_lay, VERM, fill_t=t_spr + 0.1 + 0.05 * k, dur=0.35,
                             glass=60, round_ends=False, speed=300))
        add(Fitting(cx_, hy, 3 * pitch_b + 230, 90, t_lay))
    add(Plate(bx - 930, by + 452, 760, 112, t_lay, t_boost - 0.05, "MORE MOTIVATION", size=82, style="enamel", align="center"))
    add(Plate(bx + 930, by + 452, 1000, 112, t_lay, t_spr + 0.1, "THE SAME MONEY, SPLIT FOUR WAYS", size=84, style="enamel",
              align="center"))
    xB = bx - 930 - 0.5 * pitch_b
    add(Ring(xB, base_b - 205, 135, t_small - 0.05, width=12, rgb=VERM, dur=0.4, ry=232, dash=(40, 26)))
    add(LitTxt("MOST OF ALL: THE SMALLEST TANK", bx - 930, by + 580, 92, t_lay, t_small - 0.05, rgb=VERM_DEEP, track=0.05,
               dim_rgb=(236, 230, 214)))
    add(Txt("VS", bx, by - 60, 120, t_lay, rgb=(176, 170, 156), track=0.06))
    note("ILLUSTRATION: THE EXAMPLE'S FOUR DEBTS  ·  " + F.UNIT + "  ·  FLOW WIDTH = MONEY, ONE SCALE",
         bx - 1740, by + 690, t_lay, align="left", max_w=3480)
    note("SOURCE: " + F.SRC_KT + "  ·  " + F.LINKED, bx - 1740, by + 780, t_lay, align="left", max_w=3480)
    frame(L(49) + 0.45, bx - 10, by, SW, SH, rot=-0.1, strength=0.28, light=(bx - 300, by - 450), radius=2800)
    frame(t_foc + 0.2, bx - 15, by + 5, SW, SH, zoom=Z * 1.01, rot=-0.05, strength=0.28, light=(bx - 900, by + 100), radius=2400)
    frame(t_boost + 0.2, bx - 20, by + 5, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(bx, by + 150), radius=2900)
    frame(L(51) + 0.3, bx - 25, by + 8, SW, SH, zoom=Z * 1.024, rot=0.05, strength=0.28, light=(bx - 700, by + 100), radius=2700)
    frame(E(51) - 0.15, bx - 28, by + 10, SW, SH, zoom=Z * 1.03, rot=0.08, strength=0.28, light=(bx - 200, by + 200), radius=2900)

    # ================================================================ C  two caveats: linked, not proof; the math: lines 52-53
    cx, cy = ctx.st(4, 2)
    t_lay = L(52) - 0.6
    t_two, t_cav, t_these, t_link = W(52, "Two"), W(52, "caveats"), W(52, "These"), W(52, "link")
    t_prove, t_math, t_aval, t_costs = W(53, "prove"), W(53, "math"), W(53, "avalanche"), W(53, "costs")
    # 1: what the studies show
    add(Badge(cx - 1680, cy - 625, 58, t_lay, t_two - 0.05, "1", hot=True))
    add(LitTxt("WHAT THE STUDIES SHOW", cx - 1590, cy - 590, 100, t_lay, t_these - 0.05, rgb=INK, align="left", track=0.06))
    pa, pb = (cx - 1380, cy - 230), (cx - 480, cy - 230)
    add(Plate(pa[0], pa[1], 520, 130, t_lay, t_these, "SMALL WINS", size=88, style="enamel", align="center"))
    add(Plate(pb[0], pb[1], 520, 130, t_lay, t_these + 0.1, "FINISHING", size=88, style="enamel", align="center"))
    add(Chain((pa[0] + 260, pa[1]), (pb[0] - 260, pb[1]), t_link - 0.1, dur=0.45, link=70))
    add(LitTxt("LINKED", (pa[0] + pb[0]) / 2, cy - 330, 92, t_lay, t_link - 0.02, rgb=INK, track=0.08, dim_rgb=(236, 230, 214)))
    add(Plate((pa[0] + pb[0]) / 2, cy + 80, 1300, 150, t_lay, t_prove - 0.05, F.LINKED, size=104, style="verm", align="center"))
    add(LitTxt(F.STUDY_KIND + ": A LINK, NOT THE CAUSE", (pa[0] + pb[0]) / 2, cy + 280, 92, t_lay, t_prove + 0.15, rgb=MUTE,
               track=0.05))
    add(LitTxt("GAL & MCSHANE 2012  ·  KETTLE ET AL. 2016", (pa[0] + pb[0]) / 2, cy + 400, 84, t_lay, t_these, rgb=MUTE,
               track=0.05))
    # 2: the math stays the same (3F's cylinders, one scale)
    rx0 = cx + 120
    add(Badge(rx0 + 60, cy - 625, 58, t_lay, t_cav - 0.05, "2", hot=True))
    add(LitTxt("THE MATH STAYS THE SAME", rx0 + 150, cy - 590, 100, t_lay, t_math - 0.05, rgb=INK, align="left", track=0.06))
    ppm_c, tw_c = 120.0, 270.0
    base_c = cy + 380
    xA, xS = rx0 + 300, rx0 + 750
    tkA = add(Tank(xA, base_c, tw_c, ppm_c, F.INT_CAP, F.A["interest"], t_lay, valve=False, tap=False, seed=120))
    tkS = add(Tank(xS, base_c, tw_c, ppm_c, F.INT_CAP, F.SN["interest"], t_lay, valve=False, tap=False, seed=121))
    del tkA
    for (xx, name, val_s) in ((xA, "AVALANCHE", F.A_INT_S), (xS, "SNOWBALL", F.SN_INT_S)):
        add(Txt(name, xx, base_c - F.INT_CAP / 1000 * ppm_c - 0.18 * tw_c - 70, 92, t_lay, rgb=INK, track=0.06))
        add(Txt(val_s, xx, base_c + 150, 104, t_lay, rgb=DEBT_INK, track=0.03))
    yA_ = base_c - F.A["interest"] / 1000 * ppm_c
    yS_ = base_c - F.SN["interest"] / 1000 * ppm_c
    add(Rule((xA - tw_c * 0.6, yA_), (xS + tw_c * 0.65, yA_), t_aval - 0.25, dur=0.35, width=8, rgb=VERM, dash=(26, 18)))
    add(TankBand(tkS, F.A["interest"], F.SN["interest"], t_aval - 0.05, rgb=VERM, dur=0.4))
    lx = xS + tw_c * 0.75
    add(LitTxt("INTEREST, IN ALL", lx, yS_ - 120, 84, t_lay, t_math, rgb=MUTE, align="left", track=0.05))
    add(Land(lx, (yA_ + yS_) / 2 + 70, 170, F.SAVE, t_costs - 0.02, fmt=lambda v: F.SAVE_S, align="left", rgb=VERM_DEEP,
             spin_from=t_lay))
    add(LitTxt("LESS FOR THE AVALANCHE", lx, (yA_ + yS_) / 2 + 175, 84, t_lay, t_costs + 0.05, rgb=INK, align="left",
               track=0.05))
    note("INTEREST PAID IN ALL  ·  " + F.EXAMPLE + "  ·  " + F.UNIT, cx + 1740, cy + 690, t_lay, align="right", max_w=3480)
    note("CHAPTER III'S RESULT, UNCHANGED  ·  " + F.LINKED, cx + 1740, cy + 780, t_lay, align="right", max_w=3480)
    frame(L(52) + 0.45, cx - 10, cy, SW, SH, rot=-0.1, strength=0.28, light=(cx - 900, cy - 300), radius=2700)
    frame(t_link + 0.2, cx - 15, cy + 5, SW, SH, zoom=Z * 1.01, rot=-0.05, strength=0.28, light=(cx - 950, cy - 150), radius=2400)
    frame(t_prove + 0.3, cx - 20, cy + 5, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(cx - 900, cy + 100), radius=2500)
    frame(t_math + 0.2, cx - 25, cy + 8, SW, SH, zoom=Z * 1.024, rot=0.05, strength=0.28, light=(cx + 900, cy), radius=2600)
    frame(E(53) - 0.15, cx - 28, cy + 10, SW, SH, zoom=Z * 1.03, rot=0.08, strength=0.28, light=(cx + 900, cy + 50), radius=2700)

    # ================================================================ D  a fair rule: a three-way valve: lines 54-55
    dx, dy = ctx.st(4, 3)
    t_lay = L(54) - 0.6
    t_rule, t_stick, t_av = W(54, "rule"), W(54, "stick"), W(54, "avalanche")
    t_early, t_snow, t_cost = W(55, "early"), W(55, "snowball's"), W(55, "cost")
    vx, vy, vs = dx, dy + 120, 300
    sw_a, sw_s = t_av - 0.12, t_snow - 0.12

    def lever(t):
        if t < sw_a:
            return -90.0
        if t < sw_s:
            u = min(1.0, (t - sw_a) / 0.3)
            return -90.0 - 90.0 * (1 - (1 - u) ** 3)
        u = min(1.0, (t - sw_s) / 0.35)
        return -180.0 + 180.0 * (1 - (1 - u) ** 3)
    add(LitTxt("WHICH WAY FOR YOU?", dx - 1740, dy - 640, 110, t_lay, t_rule - 0.05, rgb=INK, align="left", track=0.07))
    # the inlet: the month's extra rises into the valve
    add(FlowPipe([(vx, dy + 530), (vx, vy + vs * 0.95)], 70, t_lay, VERM, fill_t=t_lay + 0.2, dur=0.5, glass=110,
                 round_ends=False))
    add(Txt("THE EXTRA, EACH MONTH", vx, dy + 650, 84, t_lay, rgb=MUTE, track=0.05))
    add(TwoWayValve(vx, vy, vs, t_lay, lever, clicks=(sw_a, sw_s)))
    ax_ = 1060
    arm_w_a = lambda t: 70.0 if t < sw_s + 0.05 else max(0.0, 70.0 * (1 - (t - sw_s - 0.05) / 0.3))     # noqa: E731
    add(FlowPipe([(vx - vs * 0.95, vy), (vx - ax_, vy), (vx - ax_, dy - 130)], arm_w_a, t_lay, VERM, fill_t=sw_a + 0.15,
                 dur=0.45, glass=110, radius=60, round_ends=False))
    add(FlowPipe([(vx + vs * 0.95, vy), (vx + ax_, vy), (vx + ax_, dy - 130)], 70, t_lay, VERM, fill_t=sw_s + 0.2,
                 dur=0.45, glass=110, radius=60, round_ends=False))
    for sx_ in (-1, 1):
        add(Fitting(vx + sx_ * ax_, dy - 150, 170, 60, t_lay))
    for (sx_, cond, t_cond, name, t_name, d1, d2) in (
            (-1, "IF YOU'LL STAY ON TRACK", t_stick - 0.05, "AVALANCHE", t_av - 0.05, "LEAST INTEREST", F.SAVE_LESS_S),
            (1, "IF A QUICK FIRST WIN HELPS", t_early - 0.05, "SNOWBALL", t_snow - 0.05,
             "FIRST WIN " + F.GAP_FIRST_S + " SOONER", F.SAVE_MORE_S)):
        xx = vx + sx_ * ax_
        add(LitTxt(cond, xx, dy - 480, 96, t_lay, t_cond, rgb=INK, track=0.05))
        add(LitTxt(name, xx, dy - 250, 160, t_lay, t_name, rgb=VERM_DEEP, track=0.08))
        add(LitTxt(d1, xx, vy + 220, 92, t_lay, t_name + 0.15, rgb=INK, track=0.05))
        add(LitTxt(d2, xx, vy + 335, 110, t_lay, t_name + 0.25 if sx_ < 0 else t_cost - 0.05, rgb=DEBT_INK, track=0.04))
    note(F.EXAMPLE, dx + 1740, dy + 690, t_lay, align="right", max_w=1400)
    note("BOTH PAY " + F.BUDGET_S + " A MONTH", dx + 1740, dy + 780, t_lay, align="right", max_w=1400)
    frame(L(54) + 0.45, dx - 10, dy, SW, SH, rot=-0.1, strength=0.28, light=(dx, dy - 200), radius=2800)
    frame(t_av + 0.2, dx - 15, dy + 5, SW, SH, zoom=Z * 1.01, rot=-0.05, strength=0.28, light=(dx - 800, dy - 100), radius=2500)
    frame(L(55) + 0.3, dx - 20, dy + 5, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(dx + 700, dy - 100), radius=2500)
    frame(E(55) - 0.15, dx - 25, dy + 8, SW, SH, zoom=Z * 1.026, rot=0.06, strength=0.28, light=(dx + 800, dy), radius=2700)

    # ================================================================ E  the finish, as a picture: line 56
    ex, ey = ctx.st(4, 4)
    t_lay = L(56) - 0.6
    t_meth, t_fin = W(56, "method"), W(56, "finish")
    t_go = t_lay + 0.75
    ppm_e, tw_e, pitch_e = 64.0, 220.0, 330.0
    base_e = ey + 230
    xs_e = [ex - 1560 + pitch_e * k for k in range(4)]

    def drain(k):
        b0 = F.BAL0[k]
        t_end = t_fin - 0.15 if k == 3 else t_go + (t_fin - 0.15 - t_go) * (0.55 + 0.12 * k)

        def f(t):
            if t <= t_go:
                return b0
            u = min(1.0, (t - t_go) / max(0.1, t_end - t_go))
            return b0 * (1 - u) ** 1.6
        return f, t_end
    for k in range(4):
        lev, t_end = drain(k)
        add(Tank(xs_e[k], base_e, tw_e, ppm_e, 10_000, lev, t_lay, tap=False, seed=130 + k,
                 open=(lambda t: 0.95 if t > t_go - 0.1 else 0.1), aim_t=t_go - 0.1, dry_t=t_end))
        add(Txt(F.SHORT[k], xs_e[k], base_e + 300, 84, t_lay, rgb=MUTE, track=0.04))
    man_y = base_e + 0.62 * tw_e + 26
    add(Manifold(xs_e[0] - 40, xs_e[3] + 60, man_y, xs_e, base_e + 0.62 * tw_e - 4, t_lay, d=40))
    py_ = man_y
    add(FlowPipe([(xs_e[3] + 80, py_), (ex + 1250, py_)], 110, t_lay, VERM, fill_t=t_go, dur=t_fin - 0.1 - t_go, glass=160,
                 round_ends=False, speed=500))
    add(Fitting(ex + 1270, py_, 60, 200, t_lay))
    add(FinishFlag(ex + 1020, py_ - 80, 900, t_lay, t_fin - 0.08, fw=560))
    add(LitTxt("AVALANCHE", ex + 290, ey - 330, 150, t_lay, t_meth - 0.05, rgb=INK, track=0.08))
    add(LitTxt("OR", ex + 290, ey - 220, 92, t_lay, t_meth - 0.05, rgb=MUTE, track=0.08))
    add(LitTxt("SNOWBALL", ex + 290, ey - 60, 150, t_lay, t_meth - 0.05, rgb=INK, track=0.08))
    add(Land(ex + 1020, py_ + 290, 230, 0, t_fin - 0.02, fmt=lambda v: F.ZERO_S + " OWED", rgb=VERM_DEEP, spin_from=t_lay))
    note(F.EXAMPLE + "  ·  " + F.UNIT, ex - 1740, ey + 690, t_lay, align="left", max_w=2000)
    note("PICTURED: EVERY TANK EMPTY", ex - 1740, ey + 780, t_lay, align="left", max_w=2000)
    frame(L(56) + 0.45, ex - 10, ey, SW, SH, rot=-0.1, strength=0.28, light=(ex + 300, ey - 100), radius=2900)
    frame(t_fin + 0.15, ex - 14, ey + 4, SW, SH, zoom=Z * 1.012, rot=-0.04, strength=0.28, light=(ex + 800, ey - 100), radius=2700)
    t_e_out = E(56) + 0.3
    frame(t_e_out, ex - 17, ey + 6, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(ex + 800, ey), radius=2800)

    # ================================================================ F  the tap again: turn the rate down?: lines 57-58
    fx, fy = ctx.st(4, 5)
    t_lay = L(57) - 0.6
    t_shrink, t_rate = W(57, "shrink"), W(57, "rate")
    t_pitch, t_bt, t_cons = W(58, "pitch"), W(58, "balance"), W(58, "consolidation")
    t_help, t_traps = W(58, "help"), W(58, "traps")
    tank_x, tank_base = fx - 1250, fy + 530
    ppm_f, tw_f = 66.0, 340.0
    tkf = add(Tank(tank_x, tank_base, tw_f, ppm_f, 10_000, F.BAL0[0], t_lay, valve=False, tap=False, seed=140))
    surf = tkf.ink_y(0)
    s_ = 130.0
    mouth_y = tkf.top() - 90
    add(Faucet(tank_x, mouth_y, s_, t_lay, t_drip=t_lay, per=0.55, fall=surf - mouth_y - 30,
               wheel=lambda t: -60.0 * min(1.0, max(0.0, (t - t_shrink) / 0.5)) if t > t_shrink else 0.0))
    wx, wy = tank_x + s_ * 1.9, mouth_y - s_ * 2.35
    add(TurnArrow(wx, wy, s_ * 1.05, -20, -200, t_shrink - 0.05, dur=0.45, width=18, head=62))
    add(Txt("?", wx + 330, wy + 210, 260, t_shrink + 0.15, rgb=VERM_DEEP))
    add(LitTxt(F.NAMES[0] + "  ·  " + F.BAL0_S[0], tank_x + tw_f * 0.7, tank_base - 330, 100, t_lay, t_lay, rgb=INK,
               align="left", track=0.05))
    add(Plate(tank_x + tw_f * 0.7 + 260, tank_base - 170, 520, 116, t_lay, t_rate - 0.05, F.RATE_S[0] + " A YEAR", size=84,
              style="enamel", align="center"))
    add(Txt("THE DRIP = THE RATE", tank_x + tw_f * 0.7, tank_base - 20, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    # the tap's supply pipe, with two gate valves on it: the two ways to turn the rate down
    sup_y = mouth_y - s_ * 1.9
    p0x = tank_x + s_ * 4.5
    add(PipeRun([(p0x, sup_y), (fx + 1660, sup_y), (fx + 1660, fy + 640)], t_lay, d=s_ * 0.5))
    for (vx_, lab, t_l, sw_) in ((fx + 420, "BALANCE TRANSFER", t_bt - 0.05, 680), (fx + 1200, "CONSOLIDATION LOAN", t_cons - 0.05, 760)):
        add(HandWheel(vx_, sup_y, 150, t_lay, stem=250, up=False, lit_t=t_l,
                      rot=(lambda t, t_=t_l: -40.0 * min(1.0, max(0.0, (t - t_) / 0.4)))))
        add(Plate(vx_, sup_y + 530, sw_, 124, t_lay, t_l, lab, size=86, style="enamel", align="center"))
        add(Check(vx_ - 100, sup_y + 730, 160, t_help - 0.05 + (0.08 if vx_ > fx + 800 else 0.0), rgb=VERM_DEEP, dur=0.25))
        add(Warn(vx_ + 120, sup_y + 730, 180, t_traps - 0.05 + (0.08 if vx_ > fx + 800 else 0.0)))
    add(LitTxt("THE PITCH: A LOWER RATE", fx + 810, sup_y - 110, 92, t_lay, t_pitch - 0.05, rgb=INK, track=0.06))
    tag("LOWER THE RATE?  ·  CHAPTER V", fx + 1560, fy + 470, t_help - 0.3, size=84, left=False)
    note(F.EXAMPLE + "  ·  " + F.UNIT, fx - 1740, fy + 690, t_lay, align="left", max_w=1700)
    note("DRIP SPEED: A PICTURE OF THE RATE", fx - 1740, fy + 780, t_lay, align="left", max_w=1700)
    add(Arrow((fx - 1820, ctx.seam_y(4) - 460), (fx - 2500, ctx.seam_y(4) - 460), t_traps + 0.05, dur=0.45, width=18,
              head=80, rgb=VERM))
    frame(L(57) + 0.45, fx - 10, fy, SW, SH, rot=-0.1, strength=0.28, light=(fx - 1000, fy - 300), radius=2600)
    frame(t_shrink + 0.3, fx - 14, fy + 4, SW, SH, zoom=Z * 1.01, rot=-0.05, strength=0.28, light=(fx - 900, fy - 400), radius=2400)
    frame(t_pitch, fx - 18, fy + 6, SW, SH, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(fx + 600, fy - 200), radius=2600)
    frame(t_help + 0.1, fx - 22, fy + 8, SW, SH, zoom=Z * 1.022, rot=0.05, strength=0.28, light=(fx + 800, fy), radius=2700)
    frame(E(58) - 0.15, fx - 25, fy + 10, SW, SH, zoom=Z * 1.028, rot=0.08, strength=0.28, light=(fx + 700, fy + 100), radius=2900)
