"""Chapter 2  II · THE SWIPE FEE  (lines 21-37).  Column 2 (x = 5200), travelled UP: stations 2A..2F at y = 13,500, 10,800
... 0 (A at the bottom, row 5; the moves run upward; the arrow out points up to U2).

Stations (ctx.st(2, k), k = 0..5 in visiting order):
    A k=0  lines 21-22  NAMED: INTERCHANGE FEE (blue, lit on "interchange"), A.K.A. SWIPE FEE (on "swipe"); a typeset excerpt
                        of Visa's FY2026 10-K (R2): "Generally, IRFs are paid by acquirers to issuers." with IRF spelled out;
                        the fee's path as a chain of four chips laid out dark (YOUR BANK · NETWORK · STORE'S BANK · STORE, the
                        callback of 1F's bottom row): STORE lights on "store", gold fee beads run right -> left STORE -> STORE'S
                        BANK -> NETWORK -> YOUR BANK (each trace lit as they pass, YOUR BANK lit + ping on "bank");
                        "acquirers" marked and THE ACQUIRER lit blue on "pays", "issuers" + THE ISSUER on "issued"
    B k=1  lines 23-24  THE STORE'S SIDE: P02 (a terminal on a store counter); the $100 as a gold bar (MoneyBar), a premium card
                        (generic); on "two dollars" a 2.2 % nick drops off the bar's end in blue and $2.20 lands under it
                        (SWIPE FEE / PAID BY THE STORE); the formula etched in silkscreen lights piece by piece: 2.10% on "two
                        point one", × $100 on "sale", + 10¢ on "ten", = $2.20 on "cents" (Visa's default rate, Oct 24, 2026)
    C k=2  lines 25-26  FEE METERS (an upright LED bar-graph part per card, one scale to $2.50): four generic cards plain ->
                        top tier; their chips ping in turn on "fancier", the meters' frames light on "bigger"; the gold columns
                        rise and the fees land: $1.61 on "sixty-one" (blue), $1.75, $2.20, then $2.40 on "two" (blue);
                        Visa's product names under the old labels
    D k=3  lines 27-28  A RATE TABLE ETCHED IN SILKSCREEN (premium card, four kinds of store) beside P07 (a supermarket
                        aisle): the store types light on "shop"; the rates (Visa's, Oct 24, 2026) on "premium"; the
                        SUPERMARKET row is banded blue on "grocery" and $1.70 lands on "dollar seventy"; $2.20, $2.50 follow;
                        RESTAURANT banded on "restaurant", $2.60 on "two sixty"
    E k=4  lines 29-31  FOLLOW THE $100: the bar splits at its end into a thin trace (the fee) and a thick one (the rest);
                        on "swipe" the 2.2 % nick drops and −$2.20 lands; gold beads run the thin trace to YOUR BANK (lit
                        on "bank"); the stores' other fees note lights on "Before"; on "ends up" big beads run the thick trace
                        to the STORE (lit on "store") and $97.80 lands on "ninety-seven"
    F k=5  lines 32-37  THE SCALE AND WHO PAYS: left: seven traces (taps) merge into one bus, beads on "multiply"; $3.6T
                        lands on "three" (CREDIT CARD PURCHASES, 2024 DATA); ≈ 2% × $3.6T = lights on "two" / "that" and 72
                        pads (≈ 2% of $3.6T, one pad = $1 billion) fill on "tens". Right: WHO PAYS IT?: a paper price tag
                        $100; YOU lights on "you" (SEES ONLY THE PRICE), the tag's fee slice lights on "built" (SWIPE FEE
                        INSIDE), on "everyone" both payers' traces light and gold runs up into the price, CASH lights (SAME
                        PRICE on "cash"); the arrow out UP on "cash"
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Nothing here may be added after
E(37) + 0.4; scene.py adds the turn (U2, J3).
"""
import kit
from kit import Txt
from engine import Print

from items import (ACCENT, ACCENT_FILL, GHOST, INK, MUTE, Arrow, Block, Excerpt, FeeMeter, LitTxt, Marker, MoneyBar,
                   PadGrid, PartChip, PayCard, Ping, PriceTag, Rule, Wire)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    # ================================================================ A  the swipe fee, named; who pays whom: lines 21-22
    ax, ay = ctx.st(2, 0)
    t_lay = L(21) - 0.6                  # 2A is not in the J2 hold's frame (checked): it may be laid out early
    t_ich, t_sw = W(21, "interchange"), W(21, "swipe")
    add(LitTxt("INTERCHANGE FEE", ax - 1740, ay - 360, 250, t_lay, t_ich - 0.05, rgb=ACCENT, align="left", track=0.03))
    add(LitTxt("A.K.A.  SWIPE FEE", ax - 1740, ay - 150, 150, t_lay, t_sw - 0.05, align="left", track=0.05))
    assert tw("INTERCHANGE FEE", 250, 0.03) < 1700
    exc = add(Excerpt(ax + 900, ay - 360, 1720, 760, t_lay,
                      kicker="VISA FORM 10-K  ·  FISCAL 2026  ·  FILED NOV 5, 2026\nTYPESET EXCERPT OF ITS OWN WORDS",
                      text=F.Q_IRF, size=112, rows_before=0, rows_after=1, rot=0.5))
    assert exc.margin(res) >= 0.07, exc.margin(res)
    t_st, t_pay, t_bank, t_iss = W(22, "store"), W(22, "pays"), W(22, "bank"), W(22, "issued")
    for (mx_, my_), mw in exc.spans(res, "acquirers"):
        add(Marker(mx_, my_ - 4, mw, 112, t_pay - 0.05, dur=0.4, rot=0.5, rgb=ACCENT, alpha=0.5))
    for (mx_, my_), mw in exc.spans(res, "issuers"):
        add(Marker(mx_, my_ - 4, mw, 112, t_iss - 0.05, dur=0.4, rot=0.5, rgb=ACCENT, alpha=0.5))
    note(F.IRF_NOTE, ax + 900, ay + 120, t_lay, track=0.07)
    # the fee's path: four chips in a row (1F's bottom row + the store), the fee runs right -> left
    cw, chh, yc = 560, 220, ay + 390
    xs = (ax - 1425, ax - 475, ax + 475, ax + 1425)
    t_sb_, t_net_ = t_pay + 0.4, t_pay + 0.8                 # the beads reach STORE'S BANK, then the NETWORK
    kw = dict(name_size=96, glow=True)
    yb = add(PartChip(xs[0], yc, cw, chh, t_lay, "YOUR BANK", lit_t=t_bank - 0.02, **kw))
    nt = add(PartChip(xs[1], yc, cw, chh, t_lay, "NETWORK", lit_t=t_net_, **kw))
    sb = add(PartChip(xs[2], yc, cw, chh, t_lay, "STORE'S BANK", lit_t=t_sb_, **kw))
    st = add(PartChip(xs[3], yc, cw, chh, t_lay, "STORE", lit_t=t_st - 0.02, **kw))
    ys = yc + chh / 2 + 135
    add(LitTxt("THE ISSUER", xs[0], ys, 84, t_lay, t_iss - 0.05, rgb=ACCENT, track=0.07))
    add(LitTxt(F.PARTIES[2][1], xs[1], ys, 84, t_lay, t_net_, rgb=MUTE, track=0.07))
    add(LitTxt("THE ACQUIRER", xs[2], ys, 84, t_lay, t_pay - 0.05, rgb=ACCENT, track=0.07))
    add(LitTxt("THE MERCHANT", xs[3], ys, 84, t_lay, t_st, rgb=MUTE, track=0.07))
    wk = dict(dur=0.01, width=22, gold=3, bead=62, head=64)
    add(Wire([st.pin("l"), sb.pin("r")], t_lay, lit=t_pay, pulses=[(t_pay - 0.05, 0.45)], **wk))
    add(Wire([sb.pin("l"), nt.pin("r")], t_lay, lit=t_sb_, pulses=[(t_sb_ - 0.05, 0.45)], **wk))
    add(Wire([nt.pin("l"), yb.pin("r")], t_lay, lit=t_net_, pulses=[(t_net_ - 0.05, max(0.3, t_bank - t_net_ + 0.05))], **wk))
    add(Ping(xs[0] - cw / 2 + 44, yc - chh / 2 + 44, t_bank - 0.02, r=200, rings=1))
    frame(L(21) + 0.45, ax + 10, ay, SW, SH, rot=0.1, strength=0.2, light=(ax - 900, ay - 260), radius=2600)
    frame(t_sw + 0.25, ax + 15, ay + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(ax - 500, ay - 250), radius=2600)
    frame(L(22) + 0.3, ax + 20, ay + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(ax + 500, ay + 150), radius=2500)
    frame(E(22) - 0.1, ax + 30, ay + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(ax - 300, ay + 200), radius=2600)

    # ================================================================ B  the store's side of a $100 tap: lines 23-24
    bx, by = ctx.st(2, 1)
    t_lay = L(23) - 0.5
    add(Print("P02", bx - 1240, by - 170, 1060, rot=-1.0, t_in=t_lay, border=0.0, pin=False))
    note("PHOTO: A CARD TERMINAL", bx - 1740, by + 330, t_lay + 0.1, align="left", max_w=1060)
    note("ON A STORE COUNTER", bx - 1740, by + 435, t_lay + 0.1, align="left", max_w=1060)
    head("THE STORE'S SIDE OF ONE $100 TAP", bx - 520, by - 620, t_lay + 0.1, align="left")
    t_100, t_prem, t_card = W(23, "hundred"), W(23, "premium"), W(23, "card")
    t_pub, t_two = W(23, "published"), W(23, "two")
    bar_x0, bar_w, bar_y, bar_h = bx - 520, 2260, by - 330, 220
    add(MoneyBar(bar_x0, bar_y, bar_w, bar_h, t_lay, label="$100", cuts=[(t_two - 0.02, F.PREM_FRAC)], label_size=150))
    add(Ping(bar_x0 + 250, bar_y, t_100 - 0.02, r=220, rings=1))
    card = add(PayCard(bx - 170, by + 160, 600, t_lay, rot=-4, tier="premium", sfx=False))
    add(LitTxt("PREMIUM CARD", bx - 170, by + 500, 110, t_lay, t_prem - 0.05, track=0.05))
    add(Ping(*card.chip_xy(), t_card - 0.02, r=180, rings=1, sfx=False))
    # the fee: under the nick at the bar's right end
    xr = bar_x0 + bar_w
    fee_w = tw(F.FEE_S["Premium"], 300, 0.03)
    add(Land(xr, by + 230, 300, F.PREM_FEE, t_two - 0.02, fmt=lambda v: F.FEE_S["Premium"], rgb=ACCENT, align="right",
             spin_from=t_lay))
    lx_ = xr - fee_w - 60
    add(LitTxt("SWIPE FEE", lx_, by + 100, 130, t_lay, t_two, align="right", track=0.05))
    add(LitTxt("PAID BY THE STORE", lx_, by + 215, 90, t_lay, t_two + 0.15, rgb=MUTE, align="right", track=0.07))
    # the formula, etched in silkscreen, lit piece by piece as the voice reads it
    t_21, t_sale, t_10, t_cents = W(24, "two"), W(24, "sale"), W(24, "ten"), W(24, "cents")
    fy_, fsz = by + 520, 130
    parts = [(F.FORMULA_S[0], t_21 - 0.05, ACCENT), (F.FORMULA_S[1], t_sale - 0.1, INK), (F.FORMULA_S[2], t_10 - 0.05, ACCENT),
             (F.FORMULA_S[3], t_cents, INK)]
    gap_ = 55
    tot = sum(tw(p_, fsz) for p_, _, _ in parts) + gap_ * (len(parts) - 1)
    x_ = xr - tot
    assert x_ > bx + 200, x_
    add(LitTxt("VISA'S DEFAULT RATE  ·  PREMIUM CARD, RETAIL", xr, fy_ - 175, 90, t_lay, t_pub - 0.05, rgb=MUTE, align="right",
               track=0.07))
    for p_, tp, rgb in parts:
        add(LitTxt(p_, x_, fy_, fsz, t_lay, tp, rgb=rgb, align="left", track=0.04))
        x_ += tw(p_, fsz) + gap_
    note(F.SRC_VIRF_2 + "  ·  PREMIUM CARD = SIGNATURE PREFERRED", bx - 1740, by + 640, t_lay + 0.1, align="left", max_w=3480)
    note(F.D_VIRF + "  ·  " + F.NEGOTIATE, bx - 1740, by + 745, t_lay + 0.1, align="left", max_w=3480)
    frame(L(23) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.2, light=(bx - 700, by - 250), radius=2600)
    frame(t_prem + 0.3, bx + 15, by + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(bx - 100, by + 50), radius=2500)
    frame(t_two + 0.3, bx + 20, by + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(bx + 1100, by - 50), radius=2400)
    frame(L(24) + 0.3, bx + 25, by + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(bx + 1000, by + 350), radius=2400)
    frame(E(24) - 0.1, bx + 30, by + 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, light=(bx + 900, by + 300), radius=2600)

    # ================================================================ C  the fancier the card, the bigger the fee: lines 25-26
    cx, cy = ctx.st(2, 2)
    t_lay = L(25) - 0.5
    t_fan, t_big = W(25, "fancier"), W(25, "bigger")
    t_basic, t_costs, t_61 = W(26, "basic"), W(26, "costs"), W(26, "sixty-one")
    t_top, t_240 = W(26, "top-tier"), W(26, "two")
    colx = [cx - 1335 + 890 * i for i in range(4)]
    # fill (start, dur), value lands, label lit: basic rises while "costs the store a dollar" is said, lands on "sixty-one";
    # rewards and premium follow in the pause; the top tier rises on "top-tier" and lands on "two (dollars forty)"
    plan = [(t_costs, t_61 - t_costs - 0.05, t_61 - 0.02, t_basic - 0.05, ACCENT),
            (t_61 + 0.1, 0.35, t_61 + 0.45, t_61 + 0.1, INK),
            (t_61 + 0.45, 0.35, t_61 + 0.8, t_61 + 0.45, INK),
            (t_top, max(0.3, t_240 - t_top - 0.05), t_240 - 0.02, t_top - 0.05, ACCENT)]
    yb_m, h_m, w_m = cy + 60, 460, 240
    for i, (key, lab, tier) in enumerate(F.TIERS):
        x_ = colx[i]
        t_fill, dur, t_land, t_lab, vrgb = plan[i]
        add(FeeMeter(x_, yb_m, w_m, h_m, t_lay, F.fee[key], F.FEE_MAX, t_fill, dur=dur, lit_t=t_big - 0.05 + 0.08 * i))
        add(Land(x_, cy - 560, 150, F.fee[key], t_land, fmt=lambda v, k_=key: F.FEE_S[k_], rgb=vrgb, spin_from=t_lay))
        add(Txt(F.RATE_S[key], x_, cy - 470, 76, t_lay, rgb=MUTE, track=0.06))
        pc = add(PayCard(x_, cy + 290, 500, t_lay, rot=(-2.0, 1.5, -1.5, 2.0)[i], tier=tier, sfx=False))
        add(Ping(*pc.chip_xy(), t_fan - 0.05 + 0.13 * i, r=140, rings=1, sfx=(i == 0)))
        add(LitTxt(lab, x_, cy + 565, 110, t_lay, t_lab, track=0.05))
        add(Txt(F.TIER_NAMES[key], x_, cy + 660, 72, t_lay, rgb=MUTE, track=0.06, max_w=860))
    note(F.SRC_VIRF_2 + "  ·  " + F.D_VIRF, cx, cy + 765, t_lay + 0.1, max_w=3480)
    frame(L(25) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.2, light=(cx, cy + 250), radius=2800)
    frame(t_big + 0.25, cx + 15, cy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(cx, cy - 100), radius=2800)
    frame(L(26) + 0.3, cx + 20, cy + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(colx[0] + 300, cy - 150), radius=2400)
    frame(t_top + 0.1, cx + 25, cy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(colx[3] - 300, cy - 200), radius=2400)
    frame(E(26) - 0.1, cx + 30, cy + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(cx + 400, cy - 100), radius=2700)

    # ================================================================ D  where you shop: a rate table etched in silkscreen 27-28
    dx, dy = ctx.st(2, 3)
    t_lay = L(27) - 0.5
    add(Print("P07", dx - 1240, dy - 150, 1060, rot=1.0, t_in=t_lay, border=0.0, pin=False))
    note("PHOTO: A SUPERMARKET AISLE", dx - 1740, dy + 380, t_lay + 0.1, align="left", max_w=1060)
    t_shop, t_prem2 = W(27, "shop"), W(28, "premium")
    t_groc, t_170 = W(28, "grocery"), W(28, "dollar", nth=1)
    t_rest, t_260 = W(28, "restaurant"), W(28, "two")
    head("ONE PREMIUM CARD  ·  FOUR KINDS OF STORE", dx - 560, dy - 620, t_lay + 0.1, align="left")
    c0, c1, c2 = dx - 560, dx + 640, dx + 1740                 # columns: store type (left), Visa rate (left), on $100 (right)
    add(Txt("TYPE OF STORE", c0, dy - 455, 84, t_lay, rgb=MUTE, align="left", track=0.08))
    add(Txt("VISA RATE", c1, dy - 455, 84, t_lay, rgb=MUTE, align="left", track=0.08))
    add(Txt("ON $100", c2, dy - 455, 84, t_lay, rgb=MUTE, align="right", track=0.08))
    add(Rule((c0, dy - 410), (c2, dy - 410), t_lay, dur=0.01, width=8, rgb=MUTE))
    rows_y = [dy - 270, dy - 70, dy + 130, dy + 330]
    lands = {"Supermarket": (t_170 - 0.02, ACCENT), "Retail store": (t_170 + 0.5, INK), "Travel": (t_170 + 0.75, INK),
             "Restaurant": (t_260 - 0.02, ACCENT)}
    bands = {"Supermarket": t_groc - 0.05, "Restaurant": t_rest - 0.05}
    for i, (key, lab) in enumerate(F.STORES):
        y_ = rows_y[i]
        if key in bands:
            add(Block(c0 - 50, y_ - 140, c2 + 30, y_ + 45, bands[key], dur=0.35, rgb=ACCENT_FILL, alpha=0.22, radius=14))
            add(Block(c0 - 50, y_ - 140, c0 - 30, y_ + 45, bands[key], dur=0.2, rgb=ACCENT, grow="down", radius=4))
        add(LitTxt(lab, c0, y_, 130, t_lay, t_shop + 0.08 * i, align="left", track=0.04))
        add(LitTxt(F.RATE_STORE_S[key], c1, y_ - 8, 110, t_lay, t_prem2 + 0.06 * i, rgb=INK, align="left", track=0.04))
        t_l, rgb = lands[key]
        add(Land(c2, y_ + 4, 150, F.fee_store[key], t_l, fmt=lambda v, k_=key: F.STORE_FEE_S[k_], rgb=rgb, align="right",
                 spin_from=t_lay))
        if i < 3:
            add(Rule((c0, y_ + 100), (c2, y_ + 100), t_lay, dur=0.01, width=5, rgb=GHOST, dash=(26, 18)))
    note(F.SRC_VIRF_2.replace("RETAIL · ", "") + "  ·  PREMIUM CARD = SIGNATURE PREFERRED", dx - 1740, dy + 640, t_lay + 0.1,
         align="left", max_w=3480)
    note(F.D_VIRF + "  ·  SUPERMARKET = TIER I  ·  " + F.NEGOTIATE, dx - 1740, dy + 745, t_lay + 0.1, align="left", max_w=3480)
    frame(L(27) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.2, light=(dx + 400, dy - 100), radius=2700)
    frame(L(28) + 0.3, dx + 15, dy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(dx + 600, dy - 150), radius=2500)
    frame(t_groc + 0.2, dx + 20, dy + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(dx + 600, dy - 280), radius=2300)
    frame(t_rest + 0.2, dx + 25, dy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(dx + 600, dy + 250), radius=2300)
    frame(E(28) - 0.1, dx + 30, dy + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(dx + 300, dy + 100), radius=2600)

    # ================================================================ E  follow the $100: lines 29-31
    ex, ey = ctx.st(2, 4)
    t_lay = L(29) - 0.5
    t_fol, t_hun = W(29, "follow"), W(29, "hundred")
    t_swp, t_goes, t_bk = W(30, "swipe"), W(30, "goes"), W(30, "bank")
    t_bef, t_sto, t_ends, t_978 = W(31, "Before"), W(31, "store"), W(31, "ends"), W(31, "ninety-seven")
    head("WHERE THE $100 ENDS UP", ex - 1740, ey - 620, t_lay + 0.1, align="left")
    b0, bw2, byy, bh2 = ex - 1740, 1500, ey - 60, 260
    add(MoneyBar(b0, byy, bw2, bh2, t_lay, label="$100", cuts=[(t_swp - 0.05, F.PREM_FRAC)], label_size=170))
    note(F.EXAMPLE, b0, byy + bh2 / 2 + 140, t_lay + 0.1, align="left")
    add(Ping(b0 + 260, byy, t_fol - 0.02, r=240, rings=1))
    add(Ping(b0 + bw2 * 0.6, byy, t_hun - 0.02, r=240, rings=1, sfx=False))
    kc = dict(name_size=110, sub_size=84, sub_gap=70, glow=True)
    sto = add(PartChip(ex + 1180, ey - 380, 760, 260, t_lay, "STORE", "THE MERCHANT", lit_t=t_sto - 0.02, **kc))
    ybk = add(PartChip(ex + 1180, ey + 300, 760, 260, t_lay, "YOUR BANK", "THE ISSUER", lit_t=t_bk - 0.02, **kc))
    xe = b0 + bw2
    # the thin trace (the fee) from the nick, the thick one (the rest) from the bar's end
    nx_ = xe - bw2 * F.PREM_FRAC / 2
    add(Wire([(nx_, byy + bh2 / 2 + 20), (nx_, ey + 180), (nx_ + 120, ey + 300), ybk.pin("l")], t_lay, dur=0.01, width=22,
             lit=t_swp + 0.1, pulses=[(t_goes - 0.1, t_bk - t_goes + 0.1)], gold=3, bead=60))
    add(Wire([(xe + 30, byy - 40), (ex + 190, byy - 40), (ex + 190 + 280, ey - 380), sto.pin("l")], t_lay, dur=0.01, width=110,
             lit=t_ends - 0.1, pulses=[(t_ends - 0.1, 0.8), (t_ends + 0.35, 0.8)], gold=3, bead=150))
    add(Land(ex + 200, ey + 240, 170, -F.PREM_FEE, t_swp - 0.02, fmt=lambda v: "−" + F.FEE_S["Premium"], rgb=ACCENT,
             align="left", spin_from=t_lay))
    add(Land(sto.x, ey - 560, 200, F.store_keeps, t_978 - 0.02, fmt=lambda v: F.KEEPS_S, rgb=ACCENT, spin_from=t_lay))
    add(Ping(ybk.x - 380 + 44, ybk.y - 130 + 44, t_bk - 0.02, r=200, rings=1, sfx=False))
    add(LitTxt(F.NOT_SHOWN, ex - 1740, ey + 745, 84, t_lay, t_bef - 0.05, rgb=INK, dim_rgb=MUTE, align="left", track=0.06))
    frame(L(29) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.2, light=(ex - 900, ey - 60), radius=2600)
    frame(L(30) + 0.3, ex + 15, ey + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(ex + 300, ey + 250), radius=2500)
    frame(L(31) + 0.3, ex + 20, ey + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(ex + 500, ey - 200), radius=2500)
    frame(t_978 + 0.2, ex + 25, ey + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(ex + 900, ey - 350), radius=2400)
    frame(E(31) - 0.1, ex + 30, ey + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(ex + 400, ey), radius=2700)

    # ================================================================ F  every swipe, and who pays it: lines 32-37
    fx, fy = ctx.st(2, 5)
    t_lay = L(32) - 0.5
    t_mul, t_ev = W(32, "multiply"), W(32, "every")
    t_36, t_tw, t_that, t_tens = W(33, "three"), W(34, "two"), W(34, "that"), W(34, "tens")
    t_you, t_built = W(35, "you."), W(36, "built")
    t_every, t_pays, t_cash = W(37, "everyone"), W(37, "pays"), W(37, "cash")
    # -- left: seven taps merge into one bus that feeds the year's purchases
    head("EVERY SWIPE, ADDED UP", fx - 1740, fy - 620, t_lay + 0.1, align="left")
    nx0, ny0 = fx - 1060, fy - 270
    for i in range(7):
        yi = fy - 560 + i * 80
        dxg = abs(yi - ny0)
        pts = [(fx - 1770, yi), (fx - 1450, yi), (fx - 1450 + dxg, ny0), (nx0, ny0)]
        t0_ = t_mul - 0.1 + 0.17 * ((i * 3) % 7)
        add(Wire(pts, t_lay, dur=0.01, width=18, lit=t0_ + 0.1, pulses=[(t0_ + k * 0.95, 0.7) for k in range(8)], bead=56))
        add(Ping(fx - 1770, yi, t0_, r=80, rings=1, sfx=(i == 0)))
    add(Land(fx - 1000, fy - 180, 260, F.PURCHASES_24 / 1e12, t_36 - 0.02, fmt=lambda v: F.PURCH_S, rgb=ACCENT, align="left",
             spin_from=t_lay))
    add(LitTxt("CREDIT CARD PURCHASES", fx - 1000, fy - 45, 110, t_lay, t_36, align="left", track=0.05))
    add(Txt(F.D_CFPB, fx - 1000, fy + 60, 90, t_lay, rgb=MUTE, align="left", track=0.07))
    # ≈ 2% x $3.6T = 72 pads (one pad = $1 billion): "tens of billions", shown, not typed
    eq_y = fy + 400
    x_ = fx - 1740
    for p_, tp, rgb in (("≈ 2%", t_tw - 0.05, ACCENT), ("×  " + F.PURCH_S + "  =", t_that - 0.05, INK)):
        add(LitTxt(p_, x_, eq_y, 150, t_lay, tp, rgb=rgb, align="left", track=0.04))
        x_ += tw(p_, 150) + 45
    gx0 = fx - 740
    pg = add(PadGrid(gx0, fy + 205, 12, 44, t_lay, F.CUT2_PADS, gap=12,
                     fills=[(t_lay, 0, F.CUT2_PADS, "ghost", 0.0), (t_tens - 0.05, 0, F.CUT2_PADS, "gold", 0.8)]))
    assert x_ < gx0 - 20 and gx0 + pg.width() < fx - 60, (x_, pg.width())
    note(F.UNIT + "  ·  PADS: A YEAR'S CUT AT ≈ 2%", fx - 1740, fy + 640, t_lay + 0.1, align="left")
    note(F.SRC_CFPB, fx - 1740, fy + 745, t_lay + 0.1, align="left", max_w=2400)
    # -- right: who pays it?
    head("WHO PAYS IT?", fx + 1740, fy - 620, t_lay + 0.1, align="right")
    tag = add(PriceTag(fx + 960, fy - 240, 1240, 540, t_lay, price=F.TAP_S, frac=F.PREM_FRAC, fee_t=t_built - 0.05,
                       fee_label="SWIPE FEE INSIDE", rot=-3.0))
    kp = dict(name_size=100, pins="t", glow=True)
    you = add(PartChip(fx + 560, fy + 360, 520, 200, t_lay, "YOU", lit_t=t_you - 0.02, **kp))
    csh = add(PartChip(fx + 1360, fy + 360, 520, 200, t_lay, "CASH", lit_t=t_every, **kp))
    for ch_, ln in ((you, 0), (csh, 1)):
        px, py = ch_.pin("t")
        add(Wire([(px, py), (px, fy + 20)], t_lay, dur=0.01, width=24, lit=t_every + 0.1 * ln,
                 pulses=[(t_pays - 0.05 + 0.1 * ln, 0.5), (t_pays + 0.5 + 0.1 * ln, 0.5)], gold=2, bead=64))
    add(LitTxt("SEES ONLY THE PRICE", you.x, fy + 590, 84, t_lay, t_you - 0.02, rgb=ACCENT, track=0.07))
    add(LitTxt("SAME PRICE", csh.x, fy + 590, 84, t_lay, t_cash - 0.05, rgb=ACCENT, track=0.07))
    add(Ping(csh.x - 260 + 44, csh.y - 100 + 44, t_cash - 0.02, r=170, rings=1))
    # the arrow out, UP the bus to U2
    vx, vy = ctx.along(2, 5)
    add(Arrow((fx, fy - 560), (fx + vx * 400, fy - 560 + vy * 520), t_cash - 0.05, dur=0.45, width=20, head=85, rgb=ACCENT,
              sfx=True))
    frame(L(32) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.2, light=(fx - 1300, fy - 300), radius=2400)
    frame(L(33) + 0.3, fx + 15, fy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.2, light=(fx - 900, fy - 200), radius=2300)
    frame(L(34) + 0.3, fx + 20, fy + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.2, light=(fx - 900, fy + 300), radius=2300)
    frame(L(35) + 0.25, fx + 25, fy + 5, SW, SH, zoom=Z * 1.025, rot=-0.06, strength=0.2, light=(fx + 900, fy + 100), radius=2400)
    frame(L(36) + 0.3, fx + 30, fy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(fx + 950, fy - 200), radius=2300)
    frame(L(37) + 0.3, fx + 30, fy + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(fx + 950, fy + 200), radius=2500)
    # last key 0.15 s BEFORE the line ends: the camera leans up after the arrow, into the turn
    frame(E(37) - 0.15, fx + 20, fy - 40, SW, SH, zoom=Z * 1.035, rot=0.0, strength=0.2, light=(fx, fy - 500), radius=2800)
