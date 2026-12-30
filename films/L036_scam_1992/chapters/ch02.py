"""Chapter 2  II · THE PAPER  (lines 28-44: how the pawnbroker's loan changed shape in three steps (IIM Ahmedabad, 1992),
the bank receipt (BR), the committee's "a kind of paper money" and "stage army", one small bank's paper on one scale,
four foreign banks in two-thirds of the deals, and the money looking for somewhere to go).
Roof 2 (y = 4,800), running RIGHT -> LEFT: stations 2A..2F at x = 27,000, 21,600 ... 0 (ctx.st(2, k), k = 0..5).

Stations (all laid out on arrival; things light on their words):
    A k=0  lines 28-32  A READY FORWARD, RE-ROUTED: 1E's two bays again (BANK A with the strongbox, BANK B with the cash)
                        and the DIRECT pipe between them; on "change" it sinks to a ghost and a new route draws on down
                        through a BROKER box; on "three" three numbered joints appear pale (IIMA tag lit on "Ahmedabad");
                        joint 1 lit on "through" (the water runs from B to the broker), joint 2 on "broker's" (a generic
                        cheque PAY: BANK A drops into the broker's own bucket, which fills; the pipe on to A stays dry),
                        joint 3 on "dropped" (the strongbox lifts away: no security delivered). ILLUSTRATION.
    B k=1  lines 33-35  THE BANK RECEIPT (BR): the lender's bay (BANK B) with a dashed outline where the securities were due;
                        a GENERIC receipt form (ILLUSTRATION: field labels only) is laid in on "bank"; IIMA's own words on a
                        tag on "I O U"; a row of 16 receipt slips, 9 go hollow on "more" (> ½ · NOTHING BEHIND THEM ·
                        IIM AHMEDABAD'S ESTIMATE on "half": no number).
    C k=2  lines 36-39  OPEN QUESTION B ANSWERED: a new stub B unscrews on "became" (ringed; tag B · ANSWERED); the
                        committee's sentence on a RECREATION page (final report, 29 Apr 1993): the camera pushes in on "a kind
                        of paper money" (highlighted on "kind"), pulls back on line 38; THE STAGE ARMY (the committee's image):
                        numbered receipt slips go round an oval pipe through four bank tanks from "circulated", a tally board
                        adds a mark at every pass from "same" (no number); "stage army of soldiers" highlighted on "stage".
    D k=3  lines 40-42  ONE SMALL BANK'S PAPER, ONE SCALE: the camera starts pushed in on a tiny square tank (a co-op bank,
                        < ₹10 CRORE of assets = a tenth of a bucket's water, lands on "ten"), pulls back on "large" to a large
                        bank's bay where 5.76 buckets fill on "five" (₹576 CRORE lands); > 57× COMPUTED on "fifty".
    E k=4  line 43      4 BANKS, ALL FOREIGN (the report's aggregate): two 100-cell grids, 3 cells fill on "three" (≈ 3% OF
                        ALL DEPOSITS, 1990-91), 68 on "two-thirds" (≈ 68% OF ALL DEALS); RBI COMMITTEE · SECOND REPORT.
    F k=5  line 44      the bank money rushes LEFT: a wide channel fed by two pipes speeds up on "somewhere" (streaks);
                        NEXT: III · THE BOOM; the blue arrow out LEFT into the turn.
Every number comes from ctx.F (facts.py, the stage-2 block for the new ones). Facts land at once (Land, lit tags, static).
Nothing here may be added after E(44) + 0.4; scene.py adds the turn (U2, J3) and builds the stream from ctx.hop().
"""
import math

import kit
from kit import Txt

from items import (ACCENT_DEEP, ACCENT_LT, CMUTE, CREAM, GHOSTP, INK, Arrow, ArmyLoop, Bracket, Buckets, Cheque, FlowChannel,
                   Grid100, Joint, LiftBox, Paint, PipeRun, Ping, ReceiptForm, RecPage, Ring, Rule, SlipRow, SquareTank,
                   Stub, Tag, Veil, wrap_words)

BAY = (236, 230, 210)


def bay(add, x, ytop, ybot, w, t, label=None, sub=None, lsize=88):
    """a painted parking-bay outline (open at the bottom), its label stencilled inside the top"""
    add(Rule((x - w / 2, ytop), (x + w / 2, ytop), t, dur=0.01, width=16, rgb=BAY))
    add(Rule((x - w / 2, ytop), (x - w / 2, ybot), t, dur=0.01, width=16, rgb=BAY))
    add(Rule((x + w / 2, ytop), (x + w / 2, ybot), t, dur=0.01, width=16, rgb=BAY))
    if label:
        add(Txt(label, x, ytop + 70 + lsize * 0.7, lsize, t, rgb=CREAM, font="sten", track=0.08))
    if sub:
        add(Txt(sub, x, ytop + 70 + lsize * 0.7 + 100, 84, t, rgb=CMUTE, track=0.05))


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    res = doc.res()
    Z = 0.885

    def hold(t_a, t_b, x, y, z=Z, strength=0.26, light=None, dz=0.012, dx=-30.0):
        """arrive on (x, y) at t_a and drift slowly (LEFT: this roof runs right -> left) until t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light)
        if t_b > t_a + 0.6:
            ctx.frame(t_b, x + dx, y - 10, zoom=z + dz, strength=strength, light=light)

    # ================================================================== 2A  lines 28-32: THE LOAN CHANGES SHAPE (3 steps)
    x, y = ctx.st(2, 0)
    tin = L(28) - 0.6
    ax, bx = x - 1150, x + 1150
    add(Txt(F.S2_STEP_HEAD, x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    bay(add, ax, y - 420, y + 180, 900, tin, "BANK A")
    bay(add, bx, y - 420, y + 180, 900, tin, "BANK B")
    t_change = W(28, "change") - 0.05
    t_three = W(29, "three") - 0.05
    t_j1 = W(30, "through") - 0.05
    t_cheque = W(31, "cheque") - 0.1
    t_cred = W(31, "credited")
    t_drop = W(31, "broker's") - 0.05
    t_j3 = W(32, "dropped") - 0.1
    # the direct route (B pays A), given up on "change"
    add(PipeRun([(bx - 460, y - 110), (ax + 460, y - 110)], tin, width=56, ghost_t=t_change + 0.2, rim=16))
    add(Paint("DIRECT", x, y - 175, 84, tin, rgb=GHOSTP, track=0.10, t_out=t_change + 0.2))
    # the new route: down out of B's bay, along to the broker's bucket; on from the broker to A's bay (stays DRY)
    brx, bry, pyy = x, y + 430, y + 380                         # the broker box (centre) and the new route's level
    add(Rule((brx - 420, bry - 230), (brx + 420, bry - 230), tin, dur=0.01, width=14, rgb=BAY))
    add(Rule((brx - 420, bry - 230), (brx - 420, bry + 230), tin, dur=0.01, width=14, rgb=BAY))
    add(Rule((brx + 420, bry - 230), (brx + 420, bry + 230), tin, dur=0.01, width=14, rgb=BAY))
    add(Rule((brx - 420, bry + 230), (brx + 420, bry + 230), tin, dur=0.01, width=14, rgb=BAY))
    add(Txt("BROKER", brx, bry + 190, 80, tin, rgb=CREAM, font="sten", track=0.08))
    seg1 = [(bx - 250, y + 60), (bx - 250, pyy), (brx + 100, pyy)]
    add(PipeRun(seg1, tin, width=56, draw_t=t_change, draw_dur=0.8, t_flow=t_j1 + 0.05, dur=1.1, rim=16))
    add(PipeRun([(brx - 100, pyy), (ax + 250, pyy), (ax + 250, y + 60)], tin, width=56, draw_t=t_change + 0.35,
                draw_dur=0.8, rim=16))
    add(Buckets(brx, pyy, 1, tin, t_drop + 0.25, t_drop + 0.26, r=95, cols=1, gap=0, empty_rgb=(126, 130, 132)))   # the broker's own
    # the strongbox (A's pawn) and the cash (B's) as 1E began; the box lifts away on "dropped"
    add(LiftBox([(tin, ax, y - 30)], tin, t_j3, w=800, h=420, label=F.RF_BOX))
    add(Buckets(bx - 160, y - 200, 6, tin, tin, tin + 0.01, r=66, cols=3, gap=26))
    # the cheque made out to a bank, credited to the broker's bucket
    add(Cheque([(t_cheque, bx - 250, y - 300), (t_cheque + 0.6, x + 220, y - 300), (t_cred, x + 220, y - 300),
                (t_drop - 0.05, brx, pyy - 60)], t_cheque, t_drop, pay=F.S2_CHEQUE_PAY, w=700, h=300))
    # the three joints (numbers pale on "three", lit on their words) and their labels (on their words)
    j1 = (bx - 250, y + 240)
    add(Joint(j1[0], j1[1], bx + 90, j1[1], "1", t_three - 0.1, t_three, t_j1, w=56, vertical=True, r=80))
    add(Paint(F.S2_STEPS[0], bx + 90, y + 430, 88, t_j1, lit_t=t_j1, rgb=ACCENT_LT, align="center", track=0.05))
    add(Joint(brx + 300, pyy, brx + 640, y + 240, "2", t_three + 0.02, t_three + 0.12, t_drop, w=56, r=80))
    add(Paint(F.S2_STEPS[1], brx, y + 750, 88, t_drop, lit_t=t_drop, rgb=ACCENT_LT, align="center", track=0.05))
    add(Joint(ax + 330, y - 30, ax - 250, y + 300, "3", t_three + 0.14, t_three + 0.24, t_j3, w=0, r=80, collar=False))
    add(Paint(F.S2_STEPS[2], ax - 250, y + 490, 88, t_j3, lit_t=t_j3, rgb=ACCENT_LT, align="center", track=0.05))
    for (px, py, tp) in ((j1[0], j1[1], t_j1), (brx, pyy, t_drop + 0.2), (ax, y - 30, t_j3 + 0.3)):
        add(Ping(px, py, tp, r=150))
    t_iima = W(29, "Ahmedabad") - 0.1
    add(Tag(x + 380, y - 610, 1320, 200, t_iima - 0.15, t_iima, "THREE STEPS", [F.SRC_IIMA], size=92, sub_size=80,
            title_early=False))
    add(Txt(F.ILLUSTRATION + " · NO REAL BANK", x - 1700, y - 545, 80, tin, rgb=CMUTE, align="left", track=0.05))
    hold(L(28) + 0.5, E(29), x, y + 20, strength=0.24, dz=0.008)
    ctx.frame(L(30) + 0.1, x + 90, y + 30, zoom=0.89, strength=0.24)
    ctx.frame(L(31) + 0.1, x + 20, y + 40, zoom=0.895, strength=0.24)
    hold(L(32) + 0.05, E(32) + 0.2, x - 80, y + 30, z=0.895, strength=0.24, dz=0.006)
    ctx.hop(2, 0, L(28) + 0.4)

    # ================================================================== 2B  lines 33-35: THE BANK RECEIPT (BR)
    x, y = ctx.st(2, 1)
    tin = L(33) - 0.6
    add(Txt("THE BANK RECEIPT (BR)", x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    lx = x - 900
    bay(add, lx, y - 520, y + 560, 1560, tin, "BANK B")
    add(Txt("THE LENDER", lx, y - 292, 84, tin, rgb=CMUTE, track=0.06))
    for (a_, b_) in (((lx - 330, y - 60), (lx + 330, y - 60)), ((lx + 330, y - 60), (lx + 330, y + 340)),
                     ((lx + 330, y + 340), (lx - 330, y + 340)), ((lx - 330, y + 340), (lx - 330, y - 60))):
        add(Rule(a_, b_, tin, dur=0.01, width=8, rgb=GHOSTP, dash=(30, 22), t_out=W(33, "bank") - 0.1))
    add(Txt("SECURITIES DUE", lx, y + 170, 84, tin, rgb=GHOSTP, track=0.08, t_out=W(33, "bank") - 0.45))
    add(ReceiptForm(lx, y + 150, 1220, 760, tin, W(33, "bank") - 0.1, "BANK RECEIPT (BR)",
                    ["RECEIVED: Rs.", "SECURITIES:", "HELD FOR THE BUYER"], F.ILLUSTRATION + " · NO REAL BANK", rot=-1.5))
    t_iou = W(34, "I O U") - 0.1
    add(Tag(x + 200, y - 470, 1550, 300, t_iou - 0.15, t_iou, F.S2_IOU_Q,
            ["THE BR, IN THEIR WORDS", "IIM AHMEDABAD · 1 SEP 1992"], size=104, sub_size=84, title_early=False))
    sx0, sx1, sy = x + 150, x + 1750, y - 90
    add(SlipRow(sx0, sx1, sy, F.S2_BR_SLIPS, tin, F.S2_BR_EMPTY, W(35, "more") - 0.05, rows=2, h=200))
    mid = (sx0 + sx1) / 2
    add(Rule((mid, sy - 60), (mid, sy + 470), tin, dur=0.01, width=8, rgb=CMUTE, dash=(24, 18)))
    add(Txt("HALF", mid, sy - 85, 80, tin, rgb=CMUTE, track=0.08))
    add(Txt(F.S2_TOTAL_LAB, sx0 + 10, sy - 85, 80, tin, rgb=CMUTE, align="left", track=0.06))
    add(Bracket(sx0 + 10, sx0 + (sx1 - sx0) * 5 / 8 - 10, sy + 490, W(35, "half") - 0.05, tick=-40, width=12))
    add(Txt(F.S2_HALF_S, sx0, sy + 660, 150, W(35, "half") - 0.05, rgb=ACCENT_LT, font="fig", align="left", track=0.01))
    add(Txt(F.S2_HALF_LAB[0], sx0 + 300, sy + 595, 84, W(35, "half") - 0.05, rgb=CREAM, align="left", track=0.05))
    add(Txt(F.S2_HALF_LAB[1], sx0 + 300, sy + 690, 80, W(35, "half") - 0.05, rgb=CMUTE, align="left", track=0.04,
            max_w=sx1 - sx0 - 300))
    hold(L(33) + 0.55, E(33), x - 60, y + 30, strength=0.26, dz=0.008)
    hold(L(34) + 0.1, E(35) - 0.1, x + 40, y + 30, strength=0.26, dz=0.01)
    ctx.hop(2, 1, L(33) + 0.3)

    # ================================================================== 2C  lines 36-39: "A KIND OF PAPER MONEY" (question B)
    x, y = ctx.st(2, 2)
    tin = L(36) - 0.6
    pw, ph, sz = 1950, 1300, 80
    px_, py_ = x - 800, y + 10
    lines = wrap_words(res, F.PAPER_MONEY, sz, pw * 0.84, "mono")
    i_kind = next(i for i, s in enumerate(lines) if "kind" in s)
    i_stage = next(i for i, s in enumerate(lines) if "stage" in s)
    hi = sorted({(i_kind, W(37, "kind") - 0.1), (i_stage, W(38, "stage") - 0.05)})
    if i_stage + 1 < len(lines) and "soldiers" not in lines[i_stage]:
        hi.append((i_stage + 1, W(38, "soldiers") - 0.05))
    add(RecPage(px_, py_, pw, ph, tin, lines, size=sz, header="JANAKIRAMAN COMMITTEE REPORT",
                footer="RECREATION · " + F.SRC_JC6.replace("RBI JANAKIRAMAN COMMITTEE · ", ""), hi=hi, at=0, rows=9,
                rot=-0.8, hsize=84, lead=1.45))
    t_bec = W(36, "became") - 0.1
    sbx, sby = x + 540, y - 450
    add(Stub(sbx, sby, 140, tin, "B", cap_off_t=t_bec, lit_t=tin))
    add(Ring(sbx, sby, 250, t_bec + 0.15, width=14))
    add(Tag(x + 1090, sby, 690, 230, t_bec - 0.15, t_bec, F.S2_B_TAG[0].replace("OPEN QUESTION ", ""), [F.S2_B_TAG[1]],
            size=92, sub_size=84, title_early=False))
    add(Txt("EACH TANK = A BANK", x + 1100, y - 230, 80, tin, rgb=CMUTE, align="left", track=0.06))
    lcx, lcy = x + 1150, y + 240
    add(ArmyLoop(lcx, lcy, 600, 320, tin, W(38, "circulated") - 0.1, W(39, "same") - 0.1, n=5, period=1.3, n_tanks=4,
                 tank_label="", tally_label="TIMES COUNTED", tank_r=120, slip=(200, 130)))
    add(Txt("STAGE ARMY: THE COMMITTEE'S IMAGE", lcx, y + 700, 84, W(38, "stage") - 0.05, rgb=CREAM, track=0.05))
    hold(L(36) + 0.4, E(36), x, y + 20, strength=0.24, dz=0.006)
    ctx.frame(L(37) + 0.2, x - 90, y + 20, zoom=0.89, strength=0.26, light=(px_, py_))
    ctx.frame(E(37) - 0.1, x - 110, y + 15, zoom=0.895, strength=0.26, light=(px_, py_))
    hold(L(38) + 0.3, E(39) - 0.1, x + 80, y + 20, z=0.89, strength=0.24, dz=0.01, light=(x + 400, y + 100))
    ctx.hop(2, 2, L(36) + 0.3)

    # ================================================================== 2D  lines 40-42: ONE SMALL BANK'S PAPER, ONE SCALE
    x, y = ctx.st(2, 3)
    tin = L(40) - 0.6
    add(Txt("ONE SMALL BANK'S PAPER", x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    rb = 120                                                    # bucket radius; its water is a disc of radius 0.82 rb
    side = math.sqrt(F.S2_MCB_B * math.pi * (0.82 * rb) ** 2)   # true scale: a tenth of one bucket's water, as a square
    cx_, cy_ = x - 1400, y + 30
    bay(add, cx_, y - 330, y + 300, 600, tin, "CO-OP BANK", lsize=72)
    wall = 9
    add(SquareTank(cx_, cy_, side + 2 * wall, tin, tin + 0.01, wall=wall))
    t_ten = W(40, "ten") - 0.05
    add(Ring(cx_, cy_, 95, t_ten + 0.1, width=10))
    add(Ping(cx_, cy_, t_ten + 0.05, r=110))
    add(ctx.Land(x - 1020, y - 40, 130, F.MCB_ASSETS_BELOW_CRORE, t_ten, prefix="< ₹", suffix=" CRORE", rgb=ACCENT_LT,
                 font="fig", align="left", spin_from=tin))
    add(Txt("ALL ITS ASSETS", x - 1015, y + 70, 84, t_ten, rgb=CREAM, align="left", track=0.05))
    # the large bank's bay: 5.76 buckets of the co-op's paper
    lbx = x + 950
    bay(add, lbx, y - 380, y + 300, 1600, tin, "LARGE BANK", lsize=72)
    t_five = W(41, "five") - 0.05
    add(Buckets(lbx - 280, y - 90, F.S2_MCB_BR_B, tin, t_five + 0.05, t_five + 0.9, r=rb, cols=3, gap=40,
                empty_rgb=(126, 130, 132)))
    add(ctx.Land(lbx, y + 470, 150, round(F.MCB_BR_HELD_BY_ONE_BANK_CRORE), t_five, prefix="₹", suffix=" CRORE",
                 rgb=ACCENT_LT, font="fig", spin_from=tin))
    add(Txt("THE CO-OP'S RECEIPTS AND SGL FORMS", lbx, y + 575, 84, t_five, rgb=CREAM, track=0.04))
    add(Txt(F.UNIT_S + " · ONE SCALE", x + 150, y - 470, 88, tin, rgb=CREAM, align="left", track=0.05))
    t_57 = W(42, "fifty") - 0.05
    add(Txt(F.S2_MCB_X_S, x - 1020, y + 340, 200, t_57, rgb=ACCENT_LT, font="fig", align="left", track=0.01))
    add(Txt(F.COMPUTED, x - 1015, y + 440, 80, t_57, rgb=CMUTE, align="left", track=0.06))
    add(Ring(cx_, cy_, 95, W(42, "small") - 0.05, width=10))
    add(Txt(F.S2_MCB_SRC, x - 1700, y + 700, 80, tin, rgb=CMUTE, align="left", track=0.04))
    ctx.frame(L(40) + 0.45, cx_ + 300, cy_ - 20, zoom=1.6, strength=0.30)
    ctx.frame(E(40), cx_ + 320, cy_ - 20, zoom=1.63, strength=0.30)
    hold(W(41, "large") + 0.6, E(42) - 0.1, x, y + 20, strength=0.26, dz=0.01)
    ctx.hop(2, 3, L(40) + 0.35)

    # ================================================================== 2E  line 43: FOUR FOREIGN BANKS, 3% vs 68%
    x, y = ctx.st(2, 4)
    tin = L(43) - 0.6
    add(Txt("4 BANKS, ALL FOREIGN · THE REPORT'S GROUPING", x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left",
            track=0.08, max_w=3400))
    add(Txt(F.SRC_JC2, x - 1700, y - 530, 80, tin, rgb=CMUTE, align="left", track=0.04))
    cs, gs = 72, 12
    gy = y - 360
    t3, t68 = W(43, "three") - 0.05, W(43, "two-thirds") - 0.05
    add(Grid100(x - 1650, gy, F.S2_DEP_CELLS, tin, t3, t3 + 0.25, c=cs, g=gs))
    add(Grid100(x + 150, gy, F.S2_DEAL_CELLS, tin, t68, t68 + 0.7, c=cs, g=gs))
    gw = 10 * cs + 9 * gs
    for (gx, val, tt, lab, sub) in ((x - 1650, F.S2_DEP_CELLS, t3, "OF BANK DEPOSITS", "1990–91"),
                                    (x + 150, F.S2_DEAL_CELLS, t68, "OF DEALS EXAMINED", "1 APR 1991 – 23 MAY 1992")):
        fx = gx + gw + 90
        add(ctx.Land(fx, y - 60, 190, val, tt, prefix="≈ ", suffix="%", rgb=ACCENT_LT, font="fig", align="left",
                     spin_from=tin))
        add(Txt(lab, fx + 5, y + 50, 84, tin, rgb=CREAM, align="left", track=0.05))
        add(Txt(sub, fx + 5, y + 145, 80, tin, rgb=CMUTE, align="left", track=0.04, max_w=1700 - (fx - x)))
    add(Txt("100 SQUARES = ALL", x - 1650, gy + gw + 130, 80, tin, rgb=CMUTE, align="left", track=0.06))
    hold(L(43) + 0.4, E(43) - 0.1, x + 20, y + 20, strength=0.26, dz=0.01)
    ctx.hop(2, 4, L(43) + 0.3)

    # ================================================================== 2F  line 44: LOOKING FOR SOMEWHERE TO GO
    x, y = ctx.st(2, 5)
    tin = L(44) - 0.7
    t_some = W(44, "somewhere") - 0.05
    add(FlowChannel(x - 1750, x + 1500, y + 80, 420, tin, tin - 0.6, dur=0.6, dir=-1, fast_t=t_some, fast=5.0, rim=30,
                    speed=360.0, floaters=7))
    add(PipeRun([(x + 300, y - 600), (x + 300, y - 160)], tin - 0.4, width=70, t_flow=tin - 0.4, dur=0.3, rim=18,
                speed=300.0, fast_t=t_some, fast=4.0))
    add(PipeRun([(x - 500, y + 720), (x - 500, y + 300)], tin - 0.4, width=70, t_flow=tin - 0.4, dur=0.3, rim=18,
                speed=300.0, fast_t=t_some, fast=4.0))
    add(PipeRun([(x + 1300, y - 600), (x + 1300, y - 140)], tin - 0.4, width=90, t_flow=tin - 0.4, dur=0.3, rim=20,
                speed=300.0, fast_t=t_some, fast=4.0))
    add(PipeRun([(x + 800, y + 720), (x + 800, y + 300)], tin - 0.4, width=90, t_flow=tin - 0.4, dur=0.3, rim=20,
                speed=300.0, fast_t=t_some, fast=4.0))
    add(Txt(F.NEXT_III, x - 1700, y - 440, 100, W(44, "money") - 0.1, rgb=CREAM, align="left", track=0.06))
    add(Txt(F.CHAPTERS[3][2], x - 1695, y - 335, 84, W(44, "money") - 0.1, rgb=CMUTE, align="left", track=0.05))
    add(Arrow((x - 600, y - 220), (x - 1750, y - 220), t_some, dur=0.45, width=18, head=90, rgb=ACCENT_LT))
    hold(L(44) + 0.3, E(44) - 0.15, x - 40, y + 10, strength=0.26, dz=0.006, dx=-60)
    ctx.hop(2, 5, L(44) + 0.2)
    add(Veil(ctx.board, x - 1900, y - 900, x + 1900, y + 900, E(44) + 0.1, strength=0.30))
