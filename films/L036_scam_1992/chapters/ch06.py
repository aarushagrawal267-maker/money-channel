"""Chapter 6  VI · WHAT CHANGED  (lines 88-107: SEBI's legal powers came first, 19 days before the report (open question C);
the RBI's June 1992 rules for the banks, following the committee (no bank-to-bank ready forwards in dated securities,
every government-securities deal through SGL, pay only on the transfer form, the broker only brings the sides together),
the ledger computerised, a central depository recommended; IN THE YEARS AFTER: NSE screens, DvP, a clearing corporation,
depositories and demat, the end of carry-forward, the share-buying film; three lessons; the limits).
Roof 6 (y = 24,000), running RIGHT -> LEFT: stations 6A..6F at x = 27,000, 21,600 ... 0 (ctx.st(6, k), k = 0..5).

CARE (STATE.md): only three things are tied to the scam and are shown as such (the RBI's June 1992 rules "following the
initial recommendations of the Janakiraman Committee", the computerised SGL processing reported in Aug 1992, the
committee's call for a central depository, Apr 1993); everything in 6C is IN THE YEARS AFTER (never "because of"); SEBI's
statutory powers came BEFORE the report; no person named; institutions in plain type only, dated; no advice: the lessons
are general, the limits are said plainly, PAST RESULTS ≠ FUTURE RETURNS and FOR EDUCATION ONLY · NOT FINANCIAL ADVICE are on
screen while line 107 plays.

Stations (all laid out on arrival; things light on their words; tags arrive on their words):
    A k=0  lines 88-89  OPEN QUESTION C · SEBI'S POWERS: a new stub C unscrews on "legal" (ringed; C · ANSWERED, as A and B
                        were); SEBI ACT, 1992 (NO. 15) · DATED 4 APR 1992 · IN FORCE FROM 30 JAN 1992 on "legal powers";
                        a painted strip Jan-Apr 1992 with posts at 30 JAN, 4 APR and 23 APR; under it the 19 days from the
                        Act to the report enlarged as 19 cells that fill on "nineteen" (19 DAYS BEFORE THE 23 APR REPORT ·
                        COMPUTED); 30 JAN lights on "thirtieth".
    B k=1  lines 90-95  NEW VALVES · FROM JUN 1992 (1E's bays again: BANK A with its box of securities, BANK B with its
                        cash): two pipes between them; on "banking" a valve is fitted on each; on "barred" the upper pipe's
                        valve turns shut and the bank-to-bank ready-forward route sinks to a ghost (NO BANK-TO-BANK READY
                        FORWARDS · IN DATED GOVT SECURITIES · FROM 22 JUN 1992 · RBI); on "ledger" the RBI's ledger (5D's
                        hand-kept book) lands on the lower pipe and the money runs into it (EVERY G-SEC DEAL VIA SGL); on
                        "transfer" a generic SGL FORM slides from A to B, and only on "arrived" does the lower valve open
                        and the money run on to A (PAYMENT ONLY ON RECEIPT OF THE SGL FORM); on "broker" a BROKER box lands
                        above the pipes, tied to both banks by dashed lines only (BROKER'S ROLE: BRINGING THE PARTIES
                        TOGETHER); on "computerising" the book turns into a small terminal (SGL PROCESSING COMPUTERISED ·
                        RBI COMMITTEE · THIRD REPORT · AUG 1992); on "central" a dashed tank is drawn on the roof with a
                        dashed pipe from the banks (CENTRAL DEPOSITORY · RECOMMENDED · RBI COMMITTEE · 29 APR 1993).
    C k=2  lines 96-99  IN THE YEARS AFTER (painted after line 96 says it; THE SOURCES DO NOT TIE THESE TO THE SCAM from
                        arrival): a terminal's screen lights on "screen" (NOV 1994 · NSE · SCREEN TRADING); DvP as a coupled
                        valve: one wheel lifts both gates and a box of securities and the water pass together on "payment"
                        (DvP · RBI, MUMBAI · JUL 1995 · SECURITIES FOR MONEY, AT ONCE); a clearing hub fills on "clearing",
                        paper certificates drop into a depository tank and dissolve on "demat", a cap is screwed onto the
                        carry-forward branch on "end" (APR 1996 · CLEARING CORPORATION (NSCCL); NOV 1996 · DEPOSITORY: NSDL;
                        DEC 1996 · DEMAT TRADING BEGINS; 2 JUL 2001 · NO NEW CARRY-FORWARD POSITIONS); SEE ALSO: WHAT
                        HAPPENS WHEN YOU BUY A SHARE IN INDIA? on "another".
    D k=3  lines 100-104 THREE LESSONS (2A's numbered discs, 1 2 3 pale from arrival, lit on "One" / "Two" / "Three"): 1 a
                        bucket fed by a pipe from two tanks, BORROWED? and DIVERTED?, a blue trace runs back up the pipe on
                        "Ask" (TRACE THE MONEY · A BORROWED BOOM CAN REVERSE); 2 two receipts slide aside on "behind": a steel
                        box under one, nothing under the other (CHECK THE BACKING · RECORDS > TIPS on "records"); 3 a generic
                        depository statement (ILLUSTRATION) lands on "depository's", its NAME row ringed (CHECK YOUR CAS ·
                        IT LISTS WHAT YOU HOLD).
    E k=4  lines 105-106 THE LIMITS: 1A's tube again with its line after Apr 1992 hidden (SEEN IN APR 1992: TO HERE); the
                        rest shows on "hindsight" (HINDSIGHT · THE REST: KNOWN ONLY LATER); a valve narrows a flow on
                        "reduced" but the water keeps running, ringed on "remove" (RISK REDUCED, NOT REMOVED).
    F k=5  line 107     PAST RESULTS ≠ FUTURE RETURNS: a channel with water up to its middle (SO FAR) and dry ahead with a
                        '?' (AHEAD: NOT KNOWN); FOR EDUCATION ONLY · NOT FINANCIAL ADVICE and ALL ₹ FIGURES NOMINAL from
                        arrival; the blue arrow out LEFT into the turn; last key E(107) - 0.15.
Every string comes from ctx.F (facts.py's STAGE-4 BLOCK). Nothing here may be added after E(107) + 0.4; the finale
(chapters/finale.py) owns the turn onto U6, the lift-off and the end screen.
"""
import kit
from kit import Txt

from items import (ACCENT_LT, CMUTE, CREAM, GHOSTP, Arrow, Buckets, Channel, CoupledValve, DayStrip, DematTank,
                   EndCap, FlowChannel, HandLedger, Joint, LiftSlip, NarrowFlow, Paint, PaperSlot, Ping, PipeRun, ReceiptForm, Ring,
                   Rule, SensexTube, SlideSlip, SquareTank, StrongBox, Stub, Tag, Terminal, TracePath, TurnValve, Veil)

BAY = (236, 230, 210)
STRING = (228, 222, 206)


def bay(add, x, ytop, ybot, w, t, label=None, lsize=80):
    """a painted bay outline (open at the bottom), its label stencilled inside the top (1E's bays)"""
    add(Rule((x - w / 2, ytop), (x + w / 2, ytop), t, dur=0.01, width=16, rgb=BAY))
    add(Rule((x - w / 2, ytop), (x - w / 2, ybot), t, dur=0.01, width=16, rgb=BAY))
    add(Rule((x + w / 2, ytop), (x + w / 2, ybot), t, dur=0.01, width=16, rgb=BAY))
    if label:
        add(Txt(label, x, ytop + 70 + lsize * 0.7, lsize, t, rgb=CREAM, font="sten", track=0.08))


def dashed_rect(add, x0, y0, x1, y1, t, width=12, rgb=BAY, dur=0.35):
    for a_, b_ in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        add(Rule(a_, b_, t, dur=dur, width=width, rgb=rgb, dash=(46, 30)))


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    res = doc.res()
    Z = 0.885

    def hold(t_a, t_b, x, y, z=Z, strength=0.26, light=None, dz=0.012, dx=-30.0):
        """arrive on (x, y) at t_a and drift slowly (LEFT: this roof runs right -> left) until t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light)
        if t_b > t_a + 0.6:
            ctx.frame(t_b, x + dx, y - 10, zoom=z + dz, strength=strength, light=light)

    def lit(text, x, y, size, t, **k):
        """painted type that appears on its word (not readable before it)"""
        return add(Paint(text, x, y, size, t, lit_t=t, **k))

    # ================================================================== 6A  lines 88-89: OPEN QUESTION C (SEBI'S POWERS)
    x, y = ctx.st(6, 0)
    tin = L(88) - 0.6
    t_leg = W(88, "legal") - 0.1
    t_19 = W(89, "nineteen") - 0.05
    t_30 = W(89, "thirtieth") - 0.05
    add(Txt(F.S6_HEAD_A, x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S6_SRC_A, x + 1700, y - 640, 80, tin, rgb=CMUTE, align="right", track=0.04))
    # stub C, unscrewed (as stub B was in 2C), ringed, its tag
    sx_, sy_ = x - 1260, y - 150
    add(Stub(sx_, sy_, 195, tin, "C", cap_off_t=t_leg, lit_t=tin))
    add(Ring(sx_, sy_, 340, t_leg + 0.15, width=14))
    add(Tag(x - 1700, y + 400, 1050, 260, t_leg - 0.15, t_leg, F.S6_C_TAG[0], [F.S6_C_TAG[1]], size=100, sub_size=86,
            title_early=False))
    # the Act (on "legal powers")
    lit(F.S6_ACT_S, x - 450, y - 430, 120, t_leg, rgb=CREAM, align="left", track=0.03)
    lit(F.S6_ACT_D, x - 450, y - 310, 104, t_leg + 0.1, rgb=ACCENT_LT, align="left", track=0.04)
    lit(F.S6_ACT_FORCE, x - 450, y - 205, 88, t_leg + 0.2, rgb=CREAM, align="left", track=0.04)
    # a painted strip 1 Jan - 30 Apr 1992 (121 days): posts at 30 JAN, 4 APR and 23 APR
    ax0, ax1, ay = x - 450, x + 1650, y + 20
    kd = (ax1 - ax0) / 121.0

    def xd(day):                                                   # day of 1992, 0 = 1 Jan
        return ax0 + day * kd

    add(Rule((ax0, ay), (ax1, ay), tin, dur=0.01, width=10, rgb=BAY))
    for d0 in (0, 31, 60, 91, 121):
        add(Rule((xd(d0), ay - 26), (xd(d0), ay + 26), tin, dur=0.01, width=7, rgb=BAY))
    add(Txt("JAN – APR 1992", ax0, ay + 100, 80, tin, rgb=CMUTE, align="left", track=0.05))
    d_force, d_act, d_rep = 29, 94, 113
    assert d_rep - d_act == F.S6_DAYS
    for d_, t_, lab in ((d_act, t_leg + 0.1, "4 APR"), (d_rep, tin, "23 APR")):
        add(Rule((xd(d_), ay - 60), (xd(d_), ay + 40), tin, dur=0.01, width=10, rgb=CREAM))
        add(Txt(lab, xd(d_), ay - 85, 80, tin, rgb=CMUTE, align="center", track=0.04))
    add(Rule((xd(d_force), ay - 60), (xd(d_force), ay + 40), tin, dur=0.01, width=10, rgb=CREAM))
    add(Ring(xd(d_force), ay, 46, t_30 + 0.05, width=12, dur=0.25))
    add(Ping(xd(d_force), ay, t_30 + 0.08, r=120))
    lit(F.S6_MARK_FORCE, xd(d_force), ay - 85, 84, t_30, rgb=ACCENT_LT, align="center", track=0.04)
    # the 19 days, enlarged under the strip
    dy = y + 360
    add(Rule((xd(d_act), ay + 40), (ax0 + 10, dy - 60), tin, dur=0.01, width=6, rgb=STRING))
    add(Rule((xd(d_rep), ay + 40), (ax1 - 10, dy - 60), tin, dur=0.01, width=6, rgb=STRING))
    add(DayStrip(ax0, ax1, dy, F.S6_DAYS, tin, t_19, t_19 + 1.1))
    lit(F.S6_DAYS_S, ax0, dy + 175, 96, t_19, rgb=ACCENT_LT, align="left", track=0.04)
    lit(F.S6_DAYS_SUB, ax0, dy + 265, 80, t_19 + 0.2, rgb=CMUTE, align="left", track=0.04)
    lit(F.S6_MARK_TOI, ax1, dy + 120, 80, t_19 + 0.4, rgb=CREAM, align="right", track=0.04)
    hold(L(88) + 0.5, E(88), x - 80, y + 10, strength=0.24, dz=0.008, light=(x - 700, y - 100))
    hold(L(89) + 0.05, E(89) - 0.05, x + 60, y + 30, strength=0.24, dz=0.008, light=(x + 500, y + 150))
    ctx.hop(6, 0, L(88) + 0.4)

    # ================================================================== 6B  lines 90-95: NEW VALVES (THE RBI'S JUNE 1992 RULES)
    x, y = ctx.st(6, 1)
    tin = L(90) - 0.6
    t_fit = W(90, "banking") - 0.1
    t_bar = W(91, "barred") - 0.05
    t_route = W(92, "through") - 0.1
    t_led = W(92, "ledger") - 0.1
    t_form = W(93, "transfer") - 0.1
    t_arr = W(93, "arrived") - 0.05
    t_brk = W(93, "broker") - 0.1
    t_comp = W(94, "computerising") - 0.1
    t_dep = W(95, "central") - 0.1
    add(Txt(F.S6_HEAD_B, x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    xa, xb, yb_ = x - 1380, x + 100, y - 130
    bay(add, xa, y - 430, y + 240, 680, tin, "BANK A")
    bay(add, xb, y - 430, y + 240, 680, tin, "BANK B")
    add(StrongBox([(tin, xa, yb_ + 110)], tin, w=430, h=270, label=""))
    add(Buckets(xb - 70, yb_ + 40, 4, tin, tin, tin + 0.01, r=60, cols=2, gap=20))
    yu, yl = y - 150, y + 120                                     # the upper (ready forward) and lower (deal) pipes
    wa, wb = xa + 340, xb - 340                                  # the bays' inner walls
    add(PipeRun([(wb, yu), (wa, yu)], tin, width=66, t_flow=tin - 0.5, dur=0.3, rim=18, ghost_t=t_bar + 0.45))
    add(TurnValve((wa + wb) / 2, yu, 95, t_fit, turns=[(t_bar, -300, 0.6)], shut_t=t_bar + 0.25))
    xv2 = wa + 170
    add(PipeRun([(wb, yl), (xv2, yl)], tin, width=66, rim=18, t_flow=t_led + 0.15, dur=0.7))
    add(PipeRun([(xv2, yl), (wa, yl)], tin, width=66, rim=18, t_flow=t_arr + 0.25, dur=0.35, sfx=False))
    add(TurnValve(xv2, yl, 80, t_fit + 0.12, turns=[(t_arr, 300, 0.5)], start_shut=True, open_t=t_arr + 0.2))
    xl_ = (xv2 + wb) / 2 + 40
    add(HandLedger(xl_, yl + 20, 400, 250, t_route, t_led - 0.2, dur=1.0, rows=5, t_out=t_comp + 0.1))
    add(Terminal(xl_, yl + 20, 400, 260, t_comp, t_comp + 0.25, rows=4, dur=0.8))
    # line 91: the ready forward between banks barred (the RBI, following the committee)
    add(Tag(x + 470, y - 430, 1230, 420, t_bar - 0.15, t_bar, F.S6_RF_TAG[0], list(F.S6_RF_TAG[1:]), size=92, sub_size=80,
            title_early=False, string=False))
    # line 93: the transfer form first (A -> B), then the money (B -> A); the broker only brings the sides together
    add(SlideSlip([(t_form - 0.3, xa, y - 520), (t_form + 0.05, xa, y - 520), (t_form + 0.85, xb, y - 520)], t_form - 0.3,
                  F.S6_FORM, w=400, h=200, rot=-3.0, size=74))
    bkx, bky = (wa + wb) / 2, y - 470
    for (a_, b_) in (((bkx - 220, bky - 85), (bkx + 220, bky - 85)), ((bkx + 220, bky - 85), (bkx + 220, bky + 85)),
                     ((bkx + 220, bky + 85), (bkx - 220, bky + 85)), ((bkx - 220, bky + 85), (bkx - 220, bky - 85))):
        add(Rule(a_, b_, t_brk - 0.1, dur=0.25, width=14, rgb=BAY))          # 2A's painted BROKER box, again
    add(Paint(F.S6_BROKER_BOX, bkx, bky + 28, 80, t_brk - 0.1, lit_t=t_brk - 0.1, rgb=CREAM, font="sten", align="center",
              track=0.08))
    add(Rule((bkx - 220, bky), (wa - 10, y - 425), t_brk + 0.2, dur=0.3, width=9, rgb=ACCENT_LT, dash=(30, 22)))
    add(Rule((bkx + 220, bky), (wb + 10, y - 425), t_brk + 0.3, dur=0.3, width=9, rgb=ACCENT_LT, dash=(30, 22)))
    # the bottom rows (left): SGL, the form, the broker; the computerised ledger (middle)
    lit(F.S6_SGL[0], x - 1700, y + 440, 92, t_led, rgb=CREAM, align="left", track=0.04)
    lit(F.S6_SGL[1], x - 1700, y + 525, 80, t_led + 0.1, rgb=CMUTE, align="left", track=0.04)
    lit(F.S6_PAY, x - 1700, y + 620, 88, t_form, rgb=ACCENT_LT, align="left", track=0.04)
    lit(F.S6_BROKER, x - 1700, y + 710, 84, t_brk, rgb=CREAM, align="left", track=0.04)
    lit(F.S6_COMP[0], x - 560, y + 440, 88, t_comp, rgb=ACCENT_LT, align="left", track=0.04)
    lit(F.S6_COMP[1], x - 560, y + 525, 80, t_comp + 0.1, rgb=CMUTE, align="left", track=0.04)
    # line 95: a central depository, recommended (a dashed tank: a recommendation, drawn as a plan)
    dx0, dx1, dy0, dy1 = x + 1020, x + 1680, y - 120, y + 330
    dashed_rect(add, dx0, dy0, dx1, dy1, t_dep, width=14, rgb=ACCENT_LT)
    add(Rule((wb + 680, yl), (dx0 - 10, yl), t_dep + 0.25, dur=0.4, width=10, rgb=ACCENT_LT, dash=(30, 22)))
    lit("CENTRAL", (dx0 + dx1) / 2, y + 70, 84, t_dep + 0.05, rgb=CREAM, font="sten", align="center", track=0.05)
    lit("DEPOSITORY", (dx0 + dx1) / 2, y + 190, 84, t_dep + 0.05, rgb=CREAM, font="sten", align="center", track=0.05)
    dlab1, dlab2 = F.S6_DEPO[1].split(" · ", 1)
    lit(dlab1, dx1, y + 440, 88, t_dep + 0.2, rgb=ACCENT_LT, align="right", track=0.05)
    lit(dlab2, dx1, y + 525, 80, t_dep + 0.3, rgb=CMUTE, align="right", track=0.04)
    add(Txt(F.S6_SRC_B, x + 1700, y + 655, 80, tin, rgb=CMUTE, align="right", track=0.04))
    hold(L(90) + 0.45, E(91), x - 60, y - 90, strength=0.24, dz=0.008, light=(x - 300, y - 200))
    hold(L(92) + 0.05, E(93), x - 120, y + 40, strength=0.24, dz=0.006, light=(x - 600, y + 200))
    hold(L(94) + 0.05, E(95) - 0.1, x + 60, y + 40, strength=0.24, dz=0.008, light=(x + 300, y + 150))
    ctx.hop(6, 1, L(90) + 0.4)

    # ================================================================== 6C  lines 96-99: IN THE YEARS AFTER
    x, y = ctx.st(6, 2)
    tin = L(96) - 0.6
    t_scr = W(96, "screen") - 0.1
    t_dvp = W(97, "delivery") - 0.05
    t_pay = W(97, "payment") - 0.1
    t_clr = W(98, "clearing") - 0.05
    t_dps = W(98, "depositories") - 0.05
    t_dmt = W(98, "demat") - 0.1
    t_end = W(98, "end") - 0.05
    t_film = W(99, "another") - 0.1
    lit(F.S6_HEAD_C, x - 1700, y - 640, 112, E(96) + 0.05, rgb=CMUTE, align="left", track=0.10)
    add(Txt(F.S6_NOT_TIED, x + 1640, y - 640, 80, tin, rgb=CMUTE, align="right", track=0.04))
    oy = y - 200
    # Nov 1994: screen trading (a terminal's screen lights)
    nx = x - 1300
    add(Terminal(nx, oy, 560, 400, tin, t_scr, rows=5, dur=0.9))
    lit(F.S6_NSE[1], nx, y + 180, 110, t_scr, rgb=ACCENT_LT, font="fig", align="center", track=0.02)
    lit(F.S6_NSE[0], nx, y + 285, 88, t_scr + 0.1, rgb=CREAM, align="center", track=0.04)
    # Jul 1995: DvP, a coupled valve
    vx = x - 330
    add(CoupledValve(vx, oy, 900, tin, t_pay, gap=300))
    lit(F.S6_DVP[0], vx, y + 200, 150, t_dvp, rgb=ACCENT_LT, font="fig", align="center", track=0.02)
    lit(F.S6_DVP[1], vx, y + 300, 88, t_dvp + 0.1, rgb=CREAM, align="center", track=0.04)
    lit(F.S6_DVP[2], vx, y + 390, 84, t_pay + 0.3, rgb=CMUTE, align="center", track=0.04)
    # 1996-2001: a clearing hub, a depository tank (demat), a cap on the carry-forward branch
    hx, hy = x + 480, oy
    for (p0, p1) in (((hx - 260, hy), (hx - 120, hy)), ((hx + 120, hy), (hx + 260, hy)), ((hx, hy - 260), (hx, hy - 120)),
                     ((hx, hy + 120), (hx, hy + 260))):
        add(PipeRun([p0, p1], tin, width=50, rim=14, t_flow=t_clr + 0.15, dur=0.3, sfx=False))
    add(SquareTank(hx, hy, 260, tin, t_clr))
    add(DematTank(x + 1000, oy, 330, tin, t_dmt, n=4, pitch=0.26))
    add(PipeRun([(x + 1165, oy), (x + 1480, oy)], tin, width=60, rim=16, t_flow=tin - 0.5, dur=0.3, sfx=False))
    add(EndCap(x + 1480, oy, 105, tin, t_end))
    rx = x + 230
    rows = ((t_clr, "APR 1996", "CLEARING CORPORATION (NSCCL)"), (t_dps, "NOV 1996", "DEPOSITORY: NSDL"),
            (t_dmt, "DEC 1996", "DEMAT TRADING BEGINS"), (t_end, "2 JUL 2001", "NO NEW CARRY-FORWARD POSITIONS"))
    assert rows[0][2].startswith(F.S6_CLEAR[0]) and F.S6_CF[0] == rows[3][2] and F.S6_DEMAT[1].startswith("NSDL")
    for k, (t_, d_, s_) in enumerate(rows):
        yy = y + 180 + k * 92
        lit(d_, rx, yy, 88, t_, rgb=ACCENT_LT, font="fig", align="left", track=0.02)
        lit(s_, rx + 410, yy, 84, t_ + 0.05, rgb=CREAM, align="left", track=0.04)
    add(Tag(x - 1700, y + 560, 1660, 250, t_film - 0.15, t_film, F.S6_FILM[0], [F.S6_FILM[1]], size=92, sub_size=84,
            title_early=False))
    hold(L(96) + 0.45, E(96), x - 200, y + 20, strength=0.24, dz=0.006, light=(x - 1000, y - 100))
    hold(L(97) + 0.05, E(97), x - 150, y + 30, strength=0.24, dz=0.006, light=(x - 300, y))
    hold(L(98) + 0.05, E(98), x + 120, y + 30, strength=0.24, dz=0.006, light=(x + 900, y))
    hold(L(99) + 0.05, E(99) - 0.1, x, y + 40, strength=0.24, dz=0.006, light=(x - 500, y + 300))
    ctx.hop(6, 2, L(96) + 0.4)

    # ================================================================== 6D  lines 100-104: THREE LESSONS
    x, y = ctx.st(6, 3)
    tin = L(100) - 0.6
    t1, t2, t3 = W(101, "One") - 0.05, W(102, "Two") - 0.05, W(104, "Three") - 0.05
    add(Txt(F.S6_HEAD_D, x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.NOT_ADVICE, x + 1700, y - 640, 80, tin, rgb=CMUTE, align="right", track=0.04))
    cxs = (x - 1200, x, x + 1200)
    for (cx_, (num, _ti, _su), tl) in zip(cxs, F.S6_LESSONS, (t1, t2, t3)):       # 2A's numbered discs: pale, then lit
        add(Joint(cx_ - 450, y - 470, cx_ - 450, y - 470, num, tin, tin, tl, collar=False, r=75))
    # 1: a bucket fed by a pipe from two tanks; the trace runs back up to them on "Ask"
    c1 = cxs[0]
    t_rise = W(101, "rising") - 0.1
    t_bor, t_div = W(101, "borrowed") - 0.05, W(101, "diverted") - 0.05
    t_ask = W(101, "Ask") - 0.05
    ty1, ty2, jx_, jy_ = y - 290, y + 70, c1 - 120, y - 110
    for ty_ in (ty1, ty2):
        add(SquareTank(c1 - 430, ty_, 160, tin, tin))
        add(PipeRun([(c1 - 350, ty_), (jx_, ty_), (jx_, jy_)], tin, width=40, rim=12, t_flow=tin - 0.5, dur=0.3, sfx=False))
    add(PipeRun([(jx_, jy_), (c1 + 200, jy_)], tin, width=50, rim=14, t_flow=t_rise - 0.3, dur=0.35, sfx=False))
    add(Buckets(c1 + 300, jy_, 1, tin, t_rise, t_rise + 0.6, r=105, cols=1, gap=0, empty_rgb=(126, 130, 132)))
    lit(F.S6_SRC_Q[0], c1 - 330, ty1 - 95, 80, t_bor, rgb=CREAM, align="left", track=0.04)
    lit(F.S6_SRC_Q[1], c1 - 330, ty2 + 150, 80, t_div, rgb=CREAM, align="left", track=0.04)
    add(TracePath([(c1 + 170, jy_ - 62), (jx_ + 52, jy_ - 62), (jx_ + 52, ty1 + 52), (c1 - 330, ty1 + 52)], t_ask, dur=1.1))
    add(TracePath([(jx_ + 52, jy_ + 62), (jx_ + 52, ty2 - 52), (c1 - 330, ty2 - 52)], t_ask + 0.5, dur=0.8))
    # 2: two receipts slide aside on "behind": a box under one, nothing under the other
    c2 = cxs[1]
    t_beh = W(102, "behind") - 0.1
    t_rec = W(103, "records") - 0.05
    add(LiftSlip(c2 - 270, y - 130, 440, 300, tin, t_beh, backed=True))
    add(LiftSlip(c2 + 270, y - 130, 440, 300, tin, t_beh + 0.12, backed=False))
    lit(F.S6_BACKED[0], c2 - 270, y + 120, 84, t_beh + 0.5, rgb=CREAM, align="center", track=0.06)
    lit(F.S6_BACKED[1], c2 + 270, y + 120, 84, t_beh + 0.6, rgb=ACCENT_LT, align="center", track=0.06)
    # 3: a depository statement (a generic ILLUSTRATION) lands on "Three"; its NAME row ringed on "name"
    c3 = cxs[2]
    t_nm = W(104, "name") - 0.1
    t_st = W(104, "depository's") - 0.1
    hd, flds, foot = F.S6_CAS_FORM
    fx_, fy_ = c3 + 110, y - 150
    add(PaperSlot(fx_, fy_, 900, 760, tin, None, "CAS", sfx=False, t_out=t3 + 0.05))
    add(ReceiptForm(fx_, fy_, 900, 760, tin, t3 + 0.25, hd, list(flds), foot, rot=1.5, size=80, hsize=84))
    add(Ring(fx_ - 60, fy_ - 380 + 300 - 26, 260, t_nm, width=12, ry=74))
    add(Ping(fx_, fy_, t_st + 0.05, r=220))
    # the three lessons, arriving on their numbers; their second lines on their own words
    for (cx_, (num, ti, su), tl, ts) in zip(cxs, F.S6_LESSONS, (t1, t2, t3), (t1 + 0.5, t_rec, t_st)):
        add(Tag(cx_ - 540, y + 330, 1080, 230, tl - 0.15, tl, ti, [], size=96, title_early=False))
        lit(su, cx_ - 330, y + 560, 84, ts, rgb=CREAM, align="left", track=0.04)
    hold(L(100) + 0.45, E(100), x, y + 20, strength=0.24, dz=0.006)
    hold(L(101) + 0.05, E(101), x - 40, y + 30, strength=0.24, dz=0.006, light=(x - 1200, y))
    hold(L(102) + 0.05, E(103), x - 20, y + 30, strength=0.24, dz=0.006, light=(x, y))
    hold(L(104) + 0.05, E(104) - 0.1, x + 40, y + 30, strength=0.24, dz=0.006, light=(x + 1200, y))
    ctx.hop(6, 3, L(100) + 0.4)

    # ================================================================== 6E  lines 105-106: THE LIMITS (hindsight; risk reduced)
    x, y = ctx.st(6, 4)
    tin = L(105) - 0.6
    t_h = W(105, "hindsight") - 0.05
    t_red = W(106, "reduced") - 0.05
    t_rem = W(106, "remove") - 0.05
    add(Txt(F.S6_HEAD_E, x - 1700, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    tube = add(SensexTube(x - 1450, y - 390, x + 250, y + 300, F.TUBE_PTS, tin,
                          fills=[(tin, tin + 0.01, 0, F.TUBE_END_I)], vmax=5000.0, m0=0, m1=F.TUBE_END_I,
                          x_labels=[(0, "JAN 1991"), (F.TUBE_PEAK_I, "APR 1992"), (F.TUBE_END_I, "JUL 1993")],
                          y_ticks=[2000, 4000], width=40))
    px_, _py = tube.xy(F.TUBE_PEAK_I, 0)
    add(Veil(ctx.board, px_ + 34, y - 470, x + 330, y + 285, tin - 0.6, t_out=t_h, strength=0.97, dur=0.01))
    add(Rule((px_, y - 430), (px_, y + 300), tin, dur=0.01, width=8, rgb=CREAM, dash=(26, 20)))
    add(Txt(F.S6_HIND[1], px_ - 40, y - 470, 84, tin, rgb=CREAM, align="right", track=0.04))
    lit(F.S6_HIND[2], px_ + 60, y - 470, 84, t_h + 0.3, rgb=ACCENT_LT, align="left", track=0.04)
    lit(F.S6_HIND[0], x - 1450, y + 560, 130, t_h, rgb=ACCENT_LT, font="sten", align="left", track=0.06)
    add(Txt(F.SRC_HBS05, x - 1450, y + 670, 80, tin, rgb=CMUTE, align="left", track=0.04))
    # the flow narrows on "reduced"; it still runs (ringed on "remove")
    fx0, fx1, fy = x + 520, x + 1700, y - 120
    add(NarrowFlow(fx0, fx1, fy, 230, tin, [(tin, 200), (t_red + 0.1, 200), (t_red + 1.0, 46)]))
    add(TurnValve(x + 840, fy, 120, tin, turns=[(t_red, 220, 0.9)]))
    add(Ring(x + 1380, fy, 190, t_rem + 0.05, width=13, ry=120))
    lit(F.S6_RISK[0], fx0, y + 190, 112, t_red, rgb=CREAM, align="left", track=0.04)
    lit(F.S6_RISK[1], fx0, y + 320, 112, t_rem, rgb=ACCENT_LT, align="left", track=0.04)
    hold(L(105) + 0.45, E(105), x - 250, y + 20, strength=0.24, dz=0.006, light=(x - 600, y))
    hold(L(106) + 0.05, E(106) - 0.1, x + 80, y + 30, strength=0.24, dz=0.006, light=(x + 900, y))
    ctx.hop(6, 4, L(105) + 0.4)

    # ================================================================== 6F  line 107: PAST RESULTS ≠ FUTURE RETURNS
    x, y = ctx.st(6, 5)
    tin = L(107) - 0.6
    t_past = W(107, "past") - 0.05
    t_fut = W(107, "future") - 0.05
    lit(F.S6_PAST, x - 1600, y - 420, 150, t_past, rgb=CREAM, font="fig", align="left", track=0.02)
    cy_ = y - 60
    add(Channel(x - 1600, x + 40, cy_, 150, tin, tin - 0.6, dur=0.3, rim=24))
    add(Channel(x + 0, x + 1650, cy_, 150, tin, 1e9, dur=0.3, rim=24, sfx=False))
    add(Rule((x + 20, cy_ - 150), (x + 20, cy_ + 150), tin, dur=0.01, width=8, rgb=CREAM, dash=(24, 18)))
    lit("?", x + 830, cy_ + 80, 230, t_fut, rgb=CREAM, font="sten", align="center")
    add(Txt(F.S6_SOFAR[0], x - 800, cy_ + 230, 92, tin, rgb=CREAM, align="center", track=0.06))
    add(Txt(F.S6_SOFAR[1], x + 830, cy_ + 230, 92, tin, rgb=CMUTE, align="center", track=0.06))
    add(Txt(F.NOT_ADVICE, x - 1600, y + 450, 96, tin, rgb=CREAM, align="left", track=0.05))
    add(Txt(F.NOMINAL_ALL, x - 1600, y + 545, 80, tin, rgb=CMUTE, align="left", track=0.04))
    add(Arrow((x - 900, y + 640), (x - 1750, y + 640), E(107) - 0.6, dur=0.5, width=18, head=90, rgb=ACCENT_LT))
    hold(L(107) + 0.4, E(107) - 0.15, x, y + 20, strength=0.24, dz=0.006)
    ctx.hop(6, 5, L(107) + 0.3)
    add(Veil(ctx.board, x - 1900, y - 900, x + 1900, y + 900, E(107) + 0.1, strength=0.30))
