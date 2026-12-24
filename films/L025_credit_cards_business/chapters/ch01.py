"""Chapter 1  I · ONE TAP  (lines 1-20).  Column 1 (x = 0), travelled DOWN: stations 1A..1F at y = 0, 2700 ... 13,500.

Stations (ctx.st(1, k), k = 0..5 in visiting order):
    A k=0  lines 1-2    FRAME 0, the hook: WHO REALLY / PAYS? (left; PAYS? signal blue), one pad = $1 BILLION; right:
                        $160B (blue) INTEREST · CHARGED, 2024 over 160 gold pads (20 x 8); 31.3 dashed pad slots under
                        them fill gold on "thirty-one": +$31.3B FEES. All on screen at t = 0 (fade_in 0)
    B k=1  lines 3-5    a generic card (left) and its statement slip (right, an illustration): ON TIME on "on time",
                        PAID IN FULL stamped on "full", PURCHASE INTEREST $0.00 (blue) on "no interest"; on "back" gold
                        pads run from the slip into the card: + REWARDS; a blue ? on "who"; on "tap" the card's chip
                        pings (the signal leaves; the bus carries it down to C)
    C k=2  lines 6-10   P01 (a card tapped on a terminal) + $100 · AN EXAMPLE PURCHASE on "hundred"; the five parties as
                        five chips (the classic four-party loop), laid out dark on arrival, each lit on its word: YOU
                        (CARDHOLDER), YOUR BANK (THE ISSUER), NETWORK (E.G. VISA, MASTERCARD), STORE (THE MERCHANT),
                        STORE'S BANK (THE ACQUIRER); 5 (blue) on "five"; the loop's traces draw on as the chips light
    D k=3  lines 11-13  two big chips: NETWORK ≠ YOUR BANK (≠ on "mix"), the lower half laid out from the arrival (dark
                        labels): THE RAILS (five traces under the network chip, lit with pulses on "move"); THE LOAN
                        (gold pads run from the bank to a card on "lends"); THE BILL (a statement, pings on "bill")
    E k=4  lines 14-16  P03 (Visa headquarters, a photo) and a typeset excerpt of Visa's FY2026 10-K (a recreation
                        quoting its real words); "We do not issue cards, extend credit or set rates and fees" marked
                        blue from "issue"; "That's your bank's job" (1.1 s): a YOUR BANK chip (laid out dark from the
                        arrival) lights on "bank's", CARDS / CREDIT / RATES / FEES ticked one by one
    F k=5  lines 17-20  the tap in order, on the full loop: a blue signal runs YOU -> STORE -> STORE'S BANK -> NETWORK ->
                        YOUR BANK (1 · REQUEST); the bank's LED: 2 · APPROVED; gold pads run back YOUR BANK -> NETWORK
                        -> STORE'S BANK -> STORE (3 · THE $100 COMES BACK), and three -? cuts pop under the bottom chips
                        on "cuts"; on "biggest" the cut your bank keeps is ringed in blue (the rest dim); the arrow out
                        down the bus on "see"
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static at frame 0. Nothing here may
be added after E(20) + 0.4; scene.py adds the turn (U1, J2).
"""
import math

import kit
from kit import Txt
from engine import Print

from items import (ACCENT, ACCENT_DEEP, INK, MUTE, Arrow, Check, Excerpt, LED, LitTxt, Marker, PadGrid, PartChip, PayCard,
                   Ping, Ring, Slip, Veil, Wire)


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
    add(Txt(F.HOOK_Q[0], qx, ay - 300, 330, -1.0, align="left", track=0.03))
    add(Txt(F.HOOK_Q[1], qx, ay + 40, 330, -1.0, rgb=ACCENT, align="left", track=0.03))
    add(PadGrid(qx, ay + 175, 1, 104, -1.0, 1, fills=[(-1.0, 0, 1, "gold", 0.0)], sfx=False))
    add(Txt("ONE PAD = $1 BILLION", qx + 150, ay + 272, 120, -1.0, align="left", track=0.06, max_w=1450))
    note(F.SRC_CFPB.split(" · ")[0], qx, ay + 640, -1.0, align="left", max_w=1600)
    note("DEC 30, 2025  ·  " + F.D_CFPB, qx, ay + 745, -1.0, align="left", max_w=1600)
    # right: $160B over 160 pads (20 x 8); the 31.3 fee pads wait as dashed slots and fill gold on "thirty-one"
    cols, pad, gap = 20, 66, 18
    gx = ax + 100
    pitch = pad + gap
    t_31 = W(2, "thirty")
    add(Txt(F.INT24_S, gx, ay - 470, 290, -1.0, rgb=ACCENT, align="left", track=0.02))
    lx2 = gx + tw(F.INT24_S, 290, 0.02) + 70
    add(Txt("INTEREST", lx2, ay - 585, 130, -1.0, align="left", track=0.05))
    add(Txt("CHARGED  ·  2024", lx2, ay - 478, 100, -1.0, rgb=MUTE, align="left", track=0.07))
    gi = add(PadGrid(gx, ay - 400, cols, pad, -1.0, F.INT24_PADS, gap=gap, fills=[(-1.0, 0, F.INT24_PADS, "gold", 0.0)], sfx=False))
    fy0 = ay - 400 + 8 * pitch + 40
    add(PadGrid(gx, fy0, cols, pad, -1.0, F.FEES24_PADS, gap=gap,
                fills=[(-1.0, 0, F.FEES24_PADS, "ghost", 0.0), (t_31 - 0.05, 0, F.FEES24_PADS, "gold", 0.45)]))
    add(Land(gx, ay + 690, 200, F.FEES_24 / 1e9, t_31 - 0.02, fmt=lambda v: "+" + F.FEES24_S, rgb=ACCENT, align="left",
             spin_from=-1.0))
    add(Txt("FEES  ·  2024", gx + tw("+" + F.FEES24_S, 200, 0.04) + 60, ay + 680, 120, -1.0, align="left", track=0.06))
    gw = gi.width()
    # camera: a tight, nearly still hold at frame 0 (the thumbnail's frame), then a slow pull-back over lines 1-2;
    # the light walks question -> $160B -> the fee pads
    zt = 0.975
    frame(0.0, ax - 6, ay - 10, 3500, 1500, zoom=zt, rot=-0.1, strength=0.14, radius=3300)
    frame(0.6, ax - 6, ay - 10, 3500, 1500, zoom=zt * 0.999, rot=-0.1, strength=0.14, radius=3300)
    # (stage 4: the tight hold lasts until the fees have landed, so the thumbnail frame, meta.json thumb_t, has +$31.3B
    # on it with the camera at rest; then the pull-back over the end of line 2 into the glide to B)
    frame(W(1, "hundred") + 0.1, ax - 4, ay - 8, 3500, 1500, zoom=zt * 0.997, rot=-0.06, strength=0.15, radius=3200,
          light=(gx + gw * 0.4, ay - 200))
    frame(t_31 + 0.3, ax - 2, ay - 6, 3500, 1500, zoom=zt * 0.995, rot=-0.03, strength=0.14, radius=3300,
          light=(ax + 300, fy0 - 100))
    frame(t_31 + 1.05, ax, ay - 5, 3500, 1500, zoom=zt * 0.993, rot=-0.02, strength=0.14, radius=3300,
          light=(ax + 300, fy0 - 100))
    frame(E(2) + 0.05, ax + 25, ay + 5, SW, SH, zoom=0.935, rot=0.12, strength=0.18, radius=2900, light=(ax, ay))

    # ================================================================ B  pay in full: no interest, even rewards; who pays? 3-5
    bx, by = ctx.st(1, 1)
    card = add(PayCard(bx - 950, by - 130, 1400, L(3) - 0.6, rot=-5, tier="rewards", sfx=False))
    t_full, t_time, t_noint = W(3, "full"), W(3, "on time"), W(3, "no interest")
    add(Slip(bx + 860, by - 70, 1480, 1180, L(3) - 0.5, title="STATEMENT", size=104, rot=1.5,
             rows=[("DUE DATE", "PAID ON TIME", t_time, None), ("PURCHASE INTEREST", "$0.00", t_noint, ACCENT_DEEP)],
             stamp=("PAID IN FULL", t_full), stamp_at=(0.0, 0.3), grey_rows=2, sfx=True))
    note("A GENERIC CARD AND STATEMENT  ·  AN ILLUSTRATION", bx - 1740, by + 640, L(3) - 0.5, align="left", max_w=1700)
    note("MOST CARDS  ·  PURCHASES ONLY  ·  BY THE DUE DATE", bx + 160, by + 745, t_noint + 0.2, align="left", max_w=1600)
    t_back, t_rew = W(4, "back"), W(4, "rewards")
    add(Wire([(bx + 150, by + 330), (bx - 120, by + 330), (bx - 420, by + 180)], t_back - 0.25, dur=0.3, width=18,
             pulses=[(t_back - 0.1, 0.9), (t_back + 0.25, 0.9)], gold=3, bead=90, lit=t_back))
    add(Txt("+ REWARDS", bx - 950, by + 520, 150, t_rew - 0.05, rgb=ACCENT, track=0.05))
    t_who, t_tap = W(5, "who"), W(5, "tap")
    add(Txt("?", bx - 60, by + 140, 520, t_who - 0.05, rgb=ACCENT))
    chx, chy = card.chip_xy()
    add(Ping(chx, chy, t_tap - 0.02, r=300))
    frame(L(3) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.2, light=(bx + 900, by - 100), radius=2600)
    frame(t_full + 0.3, bx + 15, by + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(bx + 950, by + 150), radius=2400)
    frame(L(4) + 0.3, bx + 25, by + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(bx - 500, by + 250), radius=2500)
    frame(L(5) + 0.3, bx + 30, by + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(bx - 200, by), radius=2600)
    frame(E(5) - 0.1, bx + 30, by + 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, light=(chx, chy), radius=2600)

    # ================================================================ C  a $100 tap; the five parties: lines 6-10
    cx, cy = ctx.st(1, 2)
    add(Print("P01", cx - 1120, cy - 70, 1240, rot=-1.0, t_in=L(6) - 0.5, border=0.0, pin=False))
    note("PHOTO: A CARD TAP AT A TERMINAL", cx - 1740, cy + 520, L(6) - 0.4, align="left", max_w=1240)
    t_100 = W(6, "hundred")
    add(Land(cx - 1740, cy - 600, 200, F.TAP, t_100 - 0.02, fmt=lambda v: F.TAP_S, align="left", spin_from=L(6) - 0.5))
    add(Txt(F.EXAMPLE, cx - 1740 + tw(F.TAP_S, 200) + 50, cy - 610, 96, L(6) - 0.4, rgb=MUTE, align="left", track=0.07))
    head("WHO TOUCHES IT", cx - 360, cy - 620, L(6) - 0.4, align="left")
    t_5 = W(7, "five")
    add(Land(cx + 1760, cy - 560, 230, 5, t_5 - 0.02, align="right", rgb=ACCENT, spin_from=L(6) - 0.4))
    cw_, ch_ = 500, 210
    xs = (cx - 60, cx + 700, cx + 1460)
    ytop, ybot = cy - 300, cy + 250
    t_you, t_yb, t_net = W(8, "You"), W(8, "Your bank"), W(9, "network")
    t_st, t_sb = W(10, "store"), W(10, "store's bank")
    t_lay = L(6) - 0.4
    kw = dict(name_size=96, sub_size=84, sub_gap=90)
    you = add(PartChip(xs[0], ytop, cw_, ch_, t_lay, "YOU", F.PARTIES[0][1], lit_t=t_you, **kw))
    store = add(PartChip(xs[2], ytop, cw_, ch_, t_lay, "STORE", F.PARTIES[3][1], lit_t=t_st, **kw))
    ybank = add(PartChip(xs[0], ybot, cw_, ch_, t_lay, "YOUR BANK", F.PARTIES[1][1], lit_t=t_yb, **kw))
    net = add(PartChip(xs[1], ybot, cw_, ch_, t_lay, "NETWORK", F.PARTIES[2][1], lit_t=t_net, **kw))
    sbank = add(PartChip(xs[2], ybot, cw_, ch_, t_lay, "STORE'S BANK", F.PARTIES[4][1], lit_t=t_sb, **kw))
    # the loop's traces: drawn on as both ends light (copper), the purchase line YOU -> STORE last
    wk = dict(dur=0.45, width=22)
    add(Wire([(xs[0], ytop + ch_ / 2), (xs[0], ybot - ch_ / 2)], W(8, "gave"), **wk))
    add(Wire([you.pin("r", 0.5), store.pin("l", 0.5)], t_st + 0.05, **wk))
    add(Wire([ybank.pin("r", 0.5), net.pin("l", 0.5)], t_net + 0.1, **wk))
    add(Wire([(xs[2], ytop + ch_ / 2), (xs[2], ybot - ch_ / 2)], t_sb + 0.1, **wk))
    add(Wire([net.pin("r", 0.5), sbank.pin("l", 0.5)], t_sb + 0.2, **wk))
    frame(L(6) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.2, light=(cx - 1100, cy - 100), radius=2400)
    frame(t_100 + 0.3, cx + 15, cy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(cx - 900, cy - 300), radius=2400)
    frame(L(7) + 0.3, cx + 20, cy + 5, SW, SH, zoom=Z * 1.02, rot=-0.05, strength=0.2, light=(cx + 700, cy - 100), radius=2400)
    frame(L(8) + 0.3, cx + 25, cy + 5, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(cx + 300, cy), radius=2300)
    frame(L(10) + 0.2, cx + 30, cy + 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, light=(cx + 900, cy), radius=2300)
    frame(E(10) - 0.1, cx + 35, cy + 10, SW, SH, zoom=Z * 1.045, rot=-0.18, strength=0.2, light=(cx + 700, cy), radius=2500)

    # ================================================================ D  network vs bank: lines 11-13
    dx, dy = ctx.st(1, 3)
    t_lay = L(11) - 0.5
    t_mix, t_n2, t_b2 = W(11, "mix"), W(11, "network"), W(11, "your bank")
    bw_, bh_ = 1240, 400
    nx_, bx_ = dx - 1000, dx + 1000
    yy = dy - 330
    kw2 = dict(name_size=170, sub_size=92, sub_gap=70)
    netc = add(PartChip(nx_, yy, bw_, bh_, t_lay, "NETWORK", F.PARTIES[2][1], lit_t=t_n2, **kw2))
    bank = add(PartChip(bx_, yy, bw_, bh_, t_lay, "YOUR BANK", F.PARTIES[1][1], lit_t=t_b2, **kw2))
    add(Txt("≠", dx, yy + 110, 330, t_mix - 0.05, rgb=ACCENT))
    # the rails: five traces under the network chip, laid out from the arrival, lit and pulsing on "move"
    t_rails, t_move = W(12, "rails"), W(12, "move")
    for j in range(5):
        ry = dy + 110 + j * 48
        add(Wire([(dx - 1780, ry), (dx - 230, ry)], t_lay, dur=0.01, width=20, lit=t_rails - 0.1,
                 pulses=[(t_move - 0.05 + 0.07 * j, 1.0)], bead=70))
    add(LitTxt("THE RAILS", nx_, dy + 500, 150, t_lay, t_rails - 0.05, track=0.05))
    add(LitTxt("BETWEEN THE BANKS", nx_, dy + 620, 96, t_lay, t_rails + 0.1, rgb=MUTE, track=0.07))
    # the bank: THE LOAN (gold pads run to a card) and THE BILL (a statement), laid out from the arrival
    t_lend, t_bill = W(13, "lends"), W(13, "bill")
    add(PayCard(dx + 520, dy + 220, 470, t_lay, rot=-3, tier="plain", sfx=False))
    add(Wire([bank.pin("b", 0.3), (dx + 520, dy + 70)], t_lend - 0.25, dur=0.25, width=18, lit=t_lend,
             pulses=[(t_lend - 0.05, 0.7), (t_lend + 0.3, 0.7)], gold=3, bead=70))
    add(LitTxt("THE LOAN", dx + 520, dy + 560, 130, t_lay, t_lend + 0.05, track=0.05))
    slip = add(Slip(dx + 1450, dy + 220, 430, 360, t_lay, title="STATEMENT", size=70, rows=(), grey_rows=2, rot=3, sfx=False))
    add(Ping(dx + 1450, dy + 220, t_bill - 0.02, r=260, rings=1))
    add(LitTxt("THE BILL", dx + 1450, dy + 560, 130, t_lay, t_bill + 0.05, track=0.05))
    frame(L(11) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.2, light=(dx, dy - 250), radius=2600)
    frame(t_mix + 0.3, dx + 15, dy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(dx, dy - 200), radius=2500)
    frame(L(12) + 0.3, dx + 20, dy + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(nx_, dy + 100), radius=2300)
    frame(L(13) + 0.3, dx + 30, dy + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(bx_, dy + 150), radius=2300)
    frame(E(13) - 0.1, dx + 35, dy + 10, SW, SH, zoom=Z * 1.04, rot=-0.18, strength=0.2, light=(bx_ - 100, dy + 200), radius=2400)

    # ================================================================ E  Visa's own words: lines 14-16
    ex, ey = ctx.st(1, 4)
    add(Print("P03", ex - 1185, ey - 170, 1110, rot=1.0, t_in=L(14) - 0.5, border=0.0, pin=False))
    note("PHOTO: VISA HEADQUARTERS,", ex - 1740, ey + 430, L(14) - 0.4, align="left", max_w=1150)
    note("SAN FRANCISCO", ex - 1740, ey + 535, L(14) - 0.4, align="left", max_w=1150)
    exc = add(Excerpt(ex + 650, ey - 140, 2200, 1120, L(14) - 0.3,
                      kicker="VISA FORM 10-K  ·  FISCAL 2026  ·  FILED NOV 5, 2026\nTYPESET EXCERPT OF ITS OWN WORDS",
                      text=F.Q_VISA + " …", size=110, rows_before=1, rows_after=1, rot=-0.6))
    assert exc.margin(res) >= 0.07, exc.margin(res)
    t_iss = W(15, "issue")
    for (mx_, my_), mw in exc.spans(res, F.Q_VISA_MARK):
        add(Marker(mx_, my_ - 4, mw, 110, t_iss - 0.1, dur=0.7, rot=-0.6, rgb=ACCENT, alpha=0.5))
    # line 16 (1.1 s): the bank's row is laid out dark from the arrival and lights on "bank's", ticked on "job"
    t_bk, t_job = W(16, "bank's"), W(16, "job")
    ycb = ey + 620
    add(PartChip(ex - 330, ycb, 520, 200, L(14) - 0.3, "YOUR BANK", None, lit_t=t_bk, name_size=96))
    x_ = ex + 110
    for j, word in enumerate(("CARDS", "CREDIT", "RATES", "FEES")):
        tj = min(t_job, t_bk + 0.25) + 0.07 * j
        add(Check(x_ + 40, ycb - 30, 100, tj, width=18))
        add(LitTxt(word, x_ + 105, ycb + 10, 104, L(14) - 0.3, tj, align="left", track=0.05))
        x_ += 105 + tw(word, 104, 0.05) + 75
    assert x_ - 75 < ex + 1780, x_
    frame(L(14) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.2, light=(ex - 1100, ey - 100), radius=2400)
    frame(L(15) + 0.3, ex + 15, ey + 5, SW, SH, zoom=Z * 1.02, rot=0.05, strength=0.2, light=(ex + 640, ey - 150), radius=2300)
    frame(t_iss + 0.6, ex + 25, ey + 5, SW, SH, zoom=Z * 1.03, rot=-0.05, strength=0.2, light=(ex + 640, ey - 100), radius=2200)
    frame(L(16) + 0.2, ex + 30, ey + 10, SW, SH, zoom=Z * 1.035, rot=-0.1, strength=0.2, light=(ex + 600, ycb), radius=2300)
    frame(E(16) - 0.1, ex + 35, ey + 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, light=(ex + 400, ey + 300), radius=2500)

    # ================================================================ F  the tap in order: lines 17-20
    fx, fy = ctx.st(1, 5)
    t_lay = L(17) - 0.5
    cw3, ch3 = 600, 240
    X0, X1, X2 = fx - 1250, fx, fx + 1250
    yt, yb = fy - 400, fy + 260
    kw3 = dict(name_size=104, glow=True)
    pyou = add(PartChip(X0, yt, cw3, ch3, t_lay, "YOU", lit_t=t_lay, **kw3))
    pst = add(PartChip(X2, yt, cw3, ch3, t_lay, "STORE", lit_t=t_lay, **kw3))
    pyb = add(PartChip(X0, yb, cw3, ch3, t_lay, "YOUR BANK", lit_t=t_lay, **kw3))
    pnet = add(PartChip(X1, yb, cw3, ch3, t_lay, "NETWORK", lit_t=t_lay, **kw3))
    psb = add(PartChip(X2, yb, cw3, ch3, t_lay, "STORE'S BANK", lit_t=t_lay, **kw3))
    t_tap2, t_sb2, t_req, t_net2, t_yb2 = W(17, "tap"), W(17, "store's bank"), W(17, "request"), W(17, "network"), W(17, "to your bank")
    t_app, t_mon, t_cut = W(18, "approves"), W(19, "money"), W(19, "cuts")
    # the request: a blue signal along the loop, each trace lit as it passes
    top_w = [pyou.pin("r", 0.5), pst.pin("l", 0.5)]
    right_w = [(X2, yt + ch3 / 2), (X2, yb - ch3 / 2)]
    sb_net = [psb.pin("l", 0.5), pnet.pin("r", 0.5)]
    net_yb = [pnet.pin("l", 0.5), pyb.pin("r", 0.5)]
    left_w = [(X0, yb - ch3 / 2), (X0, yt + ch3 / 2)]
    wk = dict(width=24, dur=0.01, bead=80)
    add(Wire(top_w, t_lay, lit=t_tap2 + 0.3, pulses=[(t_tap2 - 0.05, 0.5)], **wk))
    add(Wire(right_w, t_lay, lit=t_sb2 + 0.25, pulses=[(t_sb2 - 0.15, 0.5)], **wk))
    add(Wire(sb_net, t_lay, lit=t_net2 + 0.1, pulses=[(t_req - 0.05, max(0.4, t_net2 - t_req + 0.1))], **wk))
    add(Wire(net_yb, t_lay, lit=t_yb2 + 0.25, pulses=[(t_yb2 - 0.2, 0.5)], **wk))
    add(Wire(left_w, t_lay, **wk))
    add(Ping(*pst.pin("l", 0.5), t_tap2 - 0.05, r=180, rings=1, sfx=False))
    # the money back: gold pads along the bottom and up the right side
    add(Wire(net_yb[::-1], t_lay, dur=0.01, width=1, line=False, pulses=[(t_mon - 0.05, 0.6)], gold=3, bead=74))
    add(Wire(sb_net[::-1], t_lay, dur=0.01, width=1, line=False, pulses=[(t_mon + 0.45, 0.6)], gold=3, bead=74))
    add(Wire(right_w[::-1], t_lay, dur=0.01, width=1, line=False, pulses=[(t_mon + 0.95, 0.6)], gold=3, bead=74))
    # the steps, in the middle of the loop
    sx = fx - 700
    add(Txt("1  ·  REQUEST", sx, fy - 150, 112, t_req - 0.05, align="left", track=0.06))
    add(LED(sx + 60, fy - 45, t_app - 0.02, size=60))
    add(Txt("2  ·  APPROVED", sx + 200, fy - 8, 112, t_app - 0.02, rgb=ACCENT, align="left", track=0.06))
    add(Ping(pyb.x + cw3 / 2 - 40, pyb.y - ch3 / 2 + 40, t_app - 0.02, r=160, rings=1, sfx=False))
    add(Txt("3  ·  THE $100 COMES BACK", sx, fy + 135, 112, t_mon - 0.05, align="left", track=0.06))
    # the cuts: one under each bottom chip; the one your bank keeps is the biggest (ringed on "biggest")
    t_big, t_never = W(20, "biggest"), W(20, "never")
    cut_y = yb + ch3 / 2 + 300
    for j, (xc, tj) in enumerate(((X0, t_cut - 0.05), (X1, t_cut + 0.1), (X2, t_cut + 0.25))):
        add(Txt("−  ?", xc, cut_y, 150, tj, rgb=ACCENT if j == 0 else INK, track=0.02))
    add(Veil(ctx.board, X1 - 520, cut_y - 160, X2 + 520, cut_y + 60, t_big, strength=0.6, dur=0.4))
    add(Ring(X0, cut_y - 52, 190, t_big - 0.05, width=16, rgb=ACCENT, dur=0.45))
    vx, vy = ctx.along(1, 5)
    add(Arrow((fx, fy + 660), (fx + vx * 400, fy + 660 + vy * 520), t_never + 0.1, dur=0.45, width=20, head=85, rgb=ACCENT,
              sfx=True))
    frame(L(17) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.2, light=(fx + 600, fy - 100), radius=2600)
    frame(t_req + 0.2, fx + 15, fy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(fx, fy + 150), radius=2500)
    frame(L(18) + 0.3, fx + 20, fy + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(fx - 700, fy + 100), radius=2400)
    frame(L(19) + 0.3, fx + 25, fy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(fx, fy + 200), radius=2500)
    frame(L(20) + 0.2, fx + 25, fy + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(X0, cut_y - 100), radius=2300)
    # last key 0.15 s BEFORE the line ends: the camera follows the arrow out into the turn
    frame(E(20) - 0.15, fx + 20, fy + 40, SW, SH, zoom=Z * 1.035, rot=0.0, strength=0.2, light=(fx, fy + 600), radius=2800)
