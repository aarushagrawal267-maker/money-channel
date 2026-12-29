"""Chapter 2  II · THE BOOK  (lines 26-39: NSE's order book, price-time priority, the match, a limit that waits, anonymity,
one day at NSE in numbers, BSE's story as BSE tells it, matched but not settled).  Row 2 (y = 4,200), travelled RIGHT ->
LEFT: stations 2A..2F at x = 27,000, 21,600 ... 0 (the dock is each tray's TOP-LEFT corner: kept free).

Stations (ctx.st(2, k), k = 0..5 in visiting order). Real objects on the trays, cards only for labels and sources:
    A k=0  lines 26-27  THE ORDER BOOK: NSE · NEAT+; GENERIC EXAMPLE order slips fly in from upstream and pile up in the
                        middle; a rubber stamp (its ink pad below) presses each one with its number and time (the camera
                        pushes in on the stamp while "numbers and time-stamps" is spoken, then pulls back);
                        EVERY ORDER TIME-STAMPED ON RECEIPT lights on "time-stamps"; on "Buy orders" the BUY slips slide
                        into a column on the left, on "sell orders" the SELL slips into a column on the right (orange chalk
                        loops round each); EXAMPLE ORDERS · NO REAL COMPANY
    B k=1  lines 28-29  NSE · PRICE-TIME PRIORITY: the same book; on "price" both columns re-sort, best price first (rule
                        card 1 lights); the two ₹100.00 buys light on "same", their stamps are ringed and the earlier one
                        (#0417, YOURS) moves ahead on "earlier" (rule card 2); BEST BUY / BEST SELL on their words; on
                        "matched" the orange string ties the two top slips (a knot, MATCHED); the courier re-coded MATCHED
    C k=2  lines 30-31  a LIMIT slip (₹98.50) slides in under the lowest sell (₹100.10): BELOW THE LOWEST SELL on "low"; on
                        "waits" it is set aside and a brass paperweight comes down on it: IT WAITS; right, ANONYMOUS:
                        a BUYER and a SELLER card (never a person: a blank NAME line), lit on their words, flipped face down
                        on "never" ('?', HIDDEN); NSE REVIEW 2000's 'an anonymous order driven system'
    D k=3  lines 32-35  ONE DAY AT NSE · NOV 2026 (cash market, daily averages): a paper day sheet, ≈ 4 CRORE trades
                        (on "four") and ≈ ₹1.28 LAKH CRORE turnover (on "one"); a TRUE-SCALE tally of 1,800 dots filling in
                        exactly one second on "eighteen" (1 DOT = 1 TRADE: the average pace); our order vs the average trade
                        as two bars on one scale (₹31,330 and ₹10,000), ≈ 1/3 on "third" (COMPUTED)
    E k=4  lines 36-38  AS BSE TELLS IT: P01 the BSE tower pinned (credited); a short timeline on a jute string with brass
                        tacks: MID-1800s · BANYAN TREE (a dried banyan leaf set down on "banyan"), 1875 · 9 JUL 1875 ·
                        BROKERS' ASSOCIATION, 1995 · 14 MAR 1995 · BOLT · BSE'S ON-LINE SYSTEM, each landing on its year
    F k=5  line 39      YOUR ORDER · ₹10,000: the matched pair (YOURS and the seller's slip, tied) and a docket of three
                        boxes: MATCHED (ticked on "matched"), PAID? (on "paid"), DELIVERED? (on "delivered"); the orange
                        arrow out LEFT along the runner; the tray sinks back
Every number comes from ctx.F (facts.py, the STAGE-2 BLOCK); facts land with Land ("?" until spoken) or StepLabel; the
slips' prices, numbers and times are a GENERIC EXAMPLE (F.SLIPS). Nothing here is keyed after E(39) + 0.4; scene.py adds
the turn (U2, J3) and builds the courier from ctx.hop().
"""
import kit
from kit import Txt
from engine import Print

from items import (ACCENT, ACCENT_DEEP, DIMTXT, INK, MUTE, SLIP_W, SLIP_H, Arrow, BanyanLeaf, Bar, DotGrid, FaceCard,
                   LitTxt, Loop, Paperweight, Pins, Ping, Plate, Rule, Slip, Stamper, TickBox, Twine, Veil)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, note = ctx.add, ctx.frame, ctx.note
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731

    def hold(t_a, t_b, x, y, z0=0.885, z1=0.900, dx=-10.0, light=None, mid=None):
        """arrive on a station at t_a (framed), drift gently until t_b (mid = [(t, light)] extra light keys)"""
        frame(t_a, x, y, zoom=z0, strength=0.24, light=light)
        for (tm, lm) in (mid or []):
            u = (tm - t_a) / (t_b - t_a)
            frame(tm, x + dx * u, y + 4 * u, zoom=z0 + (z1 - z0) * u, strength=0.24, light=lm)
        frame(t_b, x + dx, y + 4, zoom=z1, strength=0.24, light=light if not mid else mid[-1][1])

    def tag(text, x, y, t, size=96, rgb=ACCENT, align="left"):
        tg = kit.Tag(text, 0, 0, size, t, rgb=rgb, text_rgb=(255, 250, 244))
        tg.x = x + (tg.width(res) / 2 if align == "left" else -tg.width(res) / 2)
        tg.y = y
        return add(tg)

    def land(x, y, size, text, t, spin_from, font="fig", rgb=INK, align="left", **k):
        return add(ctx.Land(x, y, size, 0, t, fmt=lambda v, s_=text: s_, spin_from=spin_from, font=font, rgb=rgb,
                            align=align, track=0.0, **k))

    P = F.SLIP_PRICE_S
    slips = F.SLIPS
    by_num = {s[2]: s for s in slips}

    # ================================================================ A  the order book: lines 26-27
    ax, ay = ctx.st(2, 0)
    ta = L(26) - 0.6
    t_buy, t_sell = W(27, "Buy"), W(27, "sell")
    add(Txt(F.NEAT_S, ax - 850, ay - 700, 120, ta, rgb=INK, align="left", track=0.06))
    note(F.SRC_NSE_TS, ax + 1750, ay - 700, ta, size=80, align="right")
    PX, PY = ax, ay - 140                                        # the pile, under the stamp
    add(LitTxt(F.STAMP_RULE_S, ax, ay + 215, 92, ta, W(26, "time-stamps"), rgb=ACCENT_DEEP, dim_rgb=DIMTXT, track=0.05))
    note(F.EXAMPLE_ORDERS_S, ax, ay + 310, ta, size=84)
    SLOTS = [ay - 240, ay + 12, ay + 264, ay + 516]
    COLX = {"BUY": ax - 1300, "SELL": ax + 1300}
    # arrival: the first two are already in (stamped); the rest fly in from upstream (the right) and are stamped
    t_arr = [ta, ta, 100.25, 100.95, 101.65, 102.35, 103.05, 103.75]
    jit = [(-30, 18, -3), (26, -16, 2), (-12, -26, -1.5), (34, 22, 3), (-28, 8, -2.5), (16, -20, 1.5), (-20, 26, -1), (8, -8, 2)]
    hits = []
    order_in_col = {"BUY": [], "SELL": []}
    a_slips = {}
    for i, (side, price, num, tm, yours) in enumerate(slips):
        jx, jy, jr = jit[i]
        land_xy = (PX + jx, PY + jy, jr)
        col_i = len(order_in_col[side]); order_in_col[side].append(num)
        t_go = (t_buy if side == "BUY" else t_sell) + 0.10 * col_i
        dest = (COLX[side], SLOTS[col_i], 0.0)
        if i < 2:
            keys = [(ta, *land_xy), (t_go, *land_xy), (t_go + 0.45, *dest)]
            st_t = "pre"
        else:
            t0 = t_arr[i]
            keys = [(t0 - 0.35, ax + 2150, ay - 420 + 60 * (i % 3), 10.0), (t0, *land_xy), (t_go, *land_xy), (t_go + 0.45, *dest)]
            st_t = t0 + 0.18
            hits.append((st_t, land_xy[0] + SLIP_W / 2 - 160, land_xy[1] + 10))
        tg = (F.YOURS_S, st_t + 0.25) if yours else None
        covered = [(t_arr[i + 1], t_go)] if i + 1 < len(slips) else []     # in the pile under the next slip
        a_slips[num] = add(Slip(keys, keys[0][0], side, P[price], num, tm, stamp_t=st_t, tag=tg, fade_in=0.15 if i >= 2 else 0.3,
                                hide=covered))
    add(Stamper((ax, ay + 545), hits, ta))
    for side, t_s in (("BUY", t_buy), ("SELL", t_sell)):
        x0 = COLX[side] - SLIP_W / 2 - 50
        add(Loop(x0, ay - 390, x0 + SLIP_W + 100, ay + 666, t_s + 0.1, dur=0.5, width=12, radii=(50, 50, 50, 50)))
    ctx.hop(2, 0, L(26) + 0.35)
    frame(L(26) + 0.50, ax, ay, zoom=0.885, strength=0.24, light=(ax, ay - 100))
    frame(100.95, ax - 4, ay + 2, zoom=0.892, strength=0.24, light=(ax, ay - 100))
    ctx.cam(W(26, "numbers") + 0.05, ax + 100, ay - 40, 1.35, radius=1500, strength=0.22, light=(ax + 100, ay - 100))
    ctx.cam(103.95, ax + 96, ay - 36, 1.37, radius=1500, strength=0.22, light=(ax + 100, ay - 100))
    frame(t_buy - 0.10, ax - 6, ay + 2, zoom=0.893, strength=0.24, light=(ax - 500, ay + 100))
    frame(E(27) - 0.05, ax - 12, ay + 4, zoom=0.90, strength=0.24, light=(ax + 500, ay + 100))

    # ================================================================ B  price first, then time; the match: lines 28-29
    bx, by = ctx.st(2, 1)
    tb = L(28) - 0.6
    t_sort, t_same, t_earl = W(28, "price") + 0.25, W(28, "same"), W(28, "earlier")
    t_bb, t_match, t_bs = W(29, "best"), W(29, "matched"), W(29, "best", nth=1)
    add(Txt(F.PRIORITY_S, bx - 850, by - 700, 110, tb, rgb=INK, align="left", track=0.06))
    note(F.SRC_NSE_TS, bx, by + 700, tb, size=80)
    COLB = {"BUY": bx - 1300, "SELL": bx + 1300}
    arrival = {side: [s[2] for s in slips if s[0] == side] for side in ("BUY", "SELL")}
    by_price = {"BUY": [s[2] for s in sorted([s for s in slips if s[0] == "BUY"], key=lambda s: (-s[1], -int(s[2][1:])))],
                "SELL": [s[2] for s in F.SELLS_SORTED]}       # step 1: price only (the ₹100.00 buys still the wrong way round)
    final = {"BUY": [s[2] for s in F.BUYS_SORTED], "SELL": [s[2] for s in F.SELLS_SORTED]}
    assert by_price["BUY"][:2] == final["BUY"][1::-1]           # the swap on "earlier" puts the earlier one first
    top_buy, top_sell = final["BUY"][0], final["SELL"][0]
    same_pair = final["BUY"][:2]
    out = {"BUY": -1, "SELL": 1}
    for side in ("BUY", "SELL"):
        for num in arrival[side]:
            s_ = by_num[num]
            i0, i1, i2 = arrival[side].index(num), by_price[side].index(num), final[side].index(num)
            cx = COLB[side]
            keys = [(tb, cx, SLOTS[i0], 0.0)]
            if i1 != i0:                                         # slide out a little, along, and back in
                d = 120 + 40 * abs(i1 - i0)
                keys += [(t_sort, cx, SLOTS[i0], 0.0), (t_sort + 0.22, cx + out[side] * d, (SLOTS[i0] + SLOTS[i1]) / 2, out[side] * 3.0),
                         (t_sort + 0.5, cx, SLOTS[i1], 0.0)]
            if i2 != i1:
                d = 150
                keys += [(t_earl, cx, SLOTS[i1], 0.0), (t_earl + 0.22, cx + out[side] * d * (1 if i2 < i1 else 0.4), (SLOTS[i1] + SLOTS[i2]) / 2,
                                                         out[side] * 3.0), (t_earl + 0.5, cx, SLOTS[i2], 0.0)]
            lit = []
            ring = []
            if num in same_pair:
                lit.append((t_same, t_bb - 0.2))
                ring.append((t_earl - 0.25, "ring"))
            if num in (top_buy, top_sell):
                lit.append((t_bb if num == top_buy else t_bs, None))
            add(Slip(keys, tb, side, P[s_[1]], num, s_[3], stamp_t="pre", tag=(F.YOURS_S, tb) if s_[4] else None, lit=lit,
                     ring=ring, sfx=False))
    # the rules (cards, lit on their words) between the columns
    add(Plate(bx, by + 140, 1500, 230, tb + 0.05, t_sort, F.RULE1_S, subs=[F.RULE1_SUB], size=104,
              sub_size=84, num="1"))
    add(Plate(bx, by + 400, 1500, 230, tb + 0.12, t_earl, F.RULE2_S, subs=[F.RULE2_SUB], size=104,
              sub_size=84, num="2"))
    add(LitTxt(F.BEST_BUY_S, bx - 880, by - 330, 88, tb, t_bb, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left", track=0.05))
    add(LitTxt(F.BEST_SELL_S, bx + 880, by - 330, 88, tb, t_bs, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="right", track=0.05))
    tw_ = add(Twine((bx - 1300 + SLIP_W / 2 + 8, SLOTS[0]), (bx + 1300 - SLIP_W / 2 - 8, SLOTS[0]), t_match, dur=0.45, sag=70))
    tag(F.MATCHED_S, bx - tw(F.MATCHED_S, 96, "cond", 0.06) / 2 - 43, by - 125, t_match + 0.40, size=96)
    t_code2 = t_match + 0.30
    ctx.tags.append((t_code2, F.MATCHED_S))
    add(Ping(*ctx.dock(2, 1), t_code2, r=300, sfx=False))
    ctx.hop(2, 1, L(28) + 0.35)
    hold(L(28) + 0.45, E(29) - 0.05, bx, by, light=(bx, by - 100),
         mid=[(t_earl - 0.3, (bx - 700, by - 150)), (t_bb - 0.1, (bx, by - 200))])

    # ================================================================ C  a low limit waits; the book is anonymous: lines 30-31
    cx, cy = ctx.st(2, 2)
    tc = L(30) - 0.6
    t_lim, t_low, t_wait = W(30, "limit"), W(30, "low"), W(30, "waits")
    t_anon, t_buyer, t_seller, t_never = W(31, "anonymous"), W(31, "buyer"), W(31, "seller"), W(31, "never")
    s_ = F.SELLS_SORTED[1]
    add(Slip([(tc, cx - 1250, cy - 250, 0.0)], tc, "SELL", F.NEXT_SELL_S, s_[2], s_[3], stamp_t="pre", sfx=False))
    add(Txt(F.LOWEST_SELL_S, cx - 820, cy - 232, 92, tc, rgb=MUTE, align="left", track=0.06))
    lim_keys = [(t_lim - 0.40, cx + 400, cy + 160, 8.0), (t_lim, cx - 1250, cy + 110, 0.0), (t_wait, cx - 1250, cy + 110, 0.0),
                (t_wait + 0.45, cx - 1060, cy + 500, -3.0)]
    add(Slip(lim_keys, t_lim - 0.40, "BUY", F.LOW_LIMIT_S, "#0431", "09:18", stamp_t="pre", tag=(F.LIMIT_TAG_S, t_lim - 0.4),
             fade_in=0.15))
    add(LitTxt(F.WAIT_HEAD_S, cx - 1250, cy - 42, 84, tc, t_low, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, track=0.05))
    add(Paperweight(cx - 1500, cy + 480, 100, t_wait + 0.55))       # holds the slip down by its left end (its words stay clear)
    add(LitTxt(F.WAITS_S, cx - 560, cy + 540, 124, tc, t_wait + 0.55, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left", track=0.05))
    add(LitTxt(F.ANON_S, cx + 90, cy - 580, 140, tc, t_anon, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left", track=0.06))
    note(F.ANON_SRC_S, cx + 90, cy - 470, tc, size=80, align="left")
    add(FaceCard(cx + 640, cy + 110, 600, 720, tc + 0.05, F.BUYER_S, flip_t=t_never, lit_t=t_buyer))
    add(FaceCard(cx + 1380, cy + 110, 600, 720, tc + 0.10, F.SELLER_S, flip_t=t_never + 0.12, lit_t=t_seller))
    add(LitTxt(F.ANON_SUB_S, cx + 1010, cy + 640, 84, tc, t_never + 0.3, rgb=INK, dim_rgb=DIMTXT, track=0.05))
    ctx.hop(2, 2, L(30) + 0.35)
    hold(L(30) + 0.45, E(31) - 0.05, cx, cy, light=(cx - 800, cy),
         mid=[(t_anon - 0.2, (cx + 800, cy)), (E(31) - 0.6, (cx + 900, cy + 100))])

    # ================================================================ D  one day at NSE, Nov 2026: lines 32-35
    dx, dy = ctx.st(2, 3)
    td = L(32) - 0.6
    t4, t128, t1800, tavg = W(32, "four"), W(33, "one"), W(34, "eighteen"), W(34, "average")
    t_our, t3 = W(35, "Our"), W(35, "third")
    add(Txt(F.DAY_HEAD_S, dx - 850, dy - 700, 110, td, rgb=INK, align="left", track=0.06))
    note(F.DAY_SUB_S, dx + 1750, dy - 700, td, size=84, align="right")
    add(Plate(dx - 1000, dy - 60, 1500, 640, td, None, "", edge=False, sfx=False))          # the paper day sheet
    note(F.TRADES_LBL_S, dx - 1650, dy - 270, td, size=88, align="left")
    land(dx - 1650, dy - 110, 180, F.TRADES_DAY_S, t4, td, rgb=ACCENT_DEEP)
    add(Rule((dx - 1660, dy - 50), (dx - 340, dy - 50), td, dur=0.01, width=4, rgb=(180, 172, 158)))
    note(F.ADT_LBL_S, dx - 1650, dy + 35, td, size=88, align="left")
    land(dx - 1650, dy + 195, 145, F.ADT_S, t128, td, rgb=ACCENT_DEEP)
    note(F.SRC_MP, dx + 110, dy - 440, td, size=80, align="left")
    add(DotGrid(dx + 170, dy - 350, F.GRID_COLS, F.GRID_ROWS, td, t1800, float(F.GRID_N), pitch=26.0, r=8.0))
    land(dx + 110, dy + 560, 130, F.PER_SEC_LBL_S, t1800, td, rgb=ACCENT_DEEP)
    add(LitTxt(F.PER_SEC_NOTE_S, dx + 110, dy + 665, 80, td, tavg, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
    BW = 1400.0
    bx0 = dx - 1700
    note(F.AVG_LBL_S + " · " + F.AVG_TRADE_S, bx0, dy + 365, td, size=84, align="left")
    add(Bar(bx0, dy + 412, BW, 50, td, t_our + 0.05, rgb=(96, 102, 110)))
    add(LitTxt(F.OURS_LBL_S + " · " + F.ORDER_S, bx0, dy + 510, 84, td, t_our + 0.25, rgb=INK, dim_rgb=DIMTXT, align="left",
               track=0.05))
    add(Bar(bx0, dy + 557, BW * F.THIRD_FRAC, 50, td, t_our + 0.35, rgb=ACCENT))     # the same scale: 10,000 / 31,330 of it
    land(bx0 + BW * F.THIRD_FRAC + 60, dy + 595, 110, F.THIRD_S, t3, td, rgb=ACCENT_DEEP)
    add(LitTxt(F.THIRD_NOTE_S, bx0, dy + 690, 80, t3, t3, rgb=MUTE, dim_rgb=MUTE, align="left", track=0.05))   # its figures appear with the word
    ctx.hop(2, 3, L(32) + 0.35)
    hold(L(32) + 0.45, E(35) - 0.05, dx, dy, light=(dx - 900, dy),
         mid=[(t1800 - 0.3, (dx + 900, dy)), (t_our - 0.1, (dx - 900, dy + 400))])

    # ================================================================ E  BSE, as BSE tells it: lines 36-38
    ex, ey = ctx.st(2, 4)
    te = L(36) - 0.6
    t_tree, t_mid, t75, t_assoc = W(36, "banyan"), W(36, "mid"), W(37, "eighteen"), W(37, "association")
    t95, t_bolt = W(38, "nineteen"), W(38, "launched")
    pw = 1100.0
    ph_h = pw / (1024 / 768)
    px_, py_ = ex - 1200, ey + 70
    add(Print("P01", px_, py_, pw, rot=0.0, t_in=te, border=0.035, pin=False, sfx=False))
    add(Pins(px_, py_ - ph_h / 2 - pw * 0.035, pw, te))
    note(F.P01_LBL_S, px_, py_ + ph_h / 2 + 115, te, size=88, rgb=INK)
    note(F.P01_CREDIT_S, px_, py_ + ph_h / 2 + 205, te, size=80)
    tag(F.BSE_HEAD_S, ex - 450, ey - 800, te, size=96)
    LX = ex - 380
    ys = [ey - 300, ey + 110, ey + 500]
    add(Twine((LX, ey - 470), (LX, ey + 590), te, dur=0.01, sag=0.0, width=10, rgb=(176, 142, 92), knot=False, sfx=False))
    for yy in ys:
        add(Pins(LX, yy - 32, 0.0, te))
    land(ex - 300, ys[0] + 60, 170, F.BSE_MID_S, t_mid, te)
    add(LitTxt(F.BSE_TREE_S, ex + 470, ys[0] - 20, 100, te, t_tree, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    add(LitTxt(F.BSE_TREE_SUB, ex + 470, ys[0] + 70, 84, te, t_tree, rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    add(BanyanLeaf(ex + 1470, ys[0] + 10, 270, t_tree, rot=-24.0))
    land(ex - 300, ys[1] + 60, 200, F.BSE_1875_S, t75, te)
    land(ex + 130, ys[1] - 20, 100, F.BSE_1875_DAY, t75, te, font="cond", rgb=INK)
    add(LitTxt(F.BSE_1875_ASSOC, ex + 130, ys[1] + 70, 96, te, t_assoc, rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    land(ex - 300, ys[2] + 60, 200, F.BSE_1995_S, t95, te)
    land(ex + 130, ys[2] - 20, 100, F.BOLT_DAY_S, t95, te, font="cond", rgb=INK)
    add(LitTxt(F.BOLT_SUB_S, ex + 130, ys[2] + 70, 96, te, t_bolt, rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    note(F.BSE_SRC_S, ex + 1750, ey + 700, te, size=80, align="right")
    ctx.hop(2, 4, L(36) + 0.35)
    hold(L(36) + 0.45, E(38) - 0.05, ex, ey, light=(ex - 1000, ey),
         mid=[(t_tree - 0.2, (ex + 400, ey - 250)), (t75 - 0.1, (ex + 300, ey + 150)), (t95 - 0.1, (ex + 300, ey + 450))])

    # ================================================================ F  matched, not paid, not delivered: line 39
    fx, fy = ctx.st(2, 5)
    tf = L(39) - 0.6
    t_m, t_paid, t_del = W(39, "matched"), W(39, "paid"), W(39, "delivered")
    b_, s2 = by_num[top_buy], by_num[top_sell]
    add(Slip([(tf, fx - 1150, fy - 170, 0.0)], tf, "BUY", P[b_[1]], b_[2], b_[3], stamp_t="pre", tag=(F.YOURS_S, tf), sfx=False,
             lit=[(t_m, None)]))
    add(Slip([(tf, fx - 1150, fy + 330, 0.0)], tf, "SELL", P[s2[1]], s2[2], s2[3], stamp_t="pre", sfx=False, lit=[(t_m, None)]))
    tw2 = add(Twine((fx - 1150, fy - 170 + SLIP_H / 2 + 4), (fx - 1150, fy + 330 - SLIP_H / 2 - 4), tf, dur=0.01, sag=0.0))
    tag(F.MATCHED_S, fx - 1010, fy + 25, tf, size=90)
    add(Plate(fx + 700, fy + 60, 1800, 1150, tf, None, "", edge=False, sfx=False))        # the docket
    add(Txt(F.ORDER_HEAD_S, fx - 90, fy - 380, 104, tf, rgb=INK, align="left", track=0.06))
    add(Rule((fx - 100, fy - 330), (fx + 1500, fy - 330), tf, dur=0.01, width=4, rgb=(180, 172, 158)))
    rows = [(F.MATCHED_S, "tick", t_m), (F.PAID_S, "?", t_paid), (F.DELIVERED_S, "?", t_del)]
    for i, (lab, mark, tl) in enumerate(rows):
        yy = fy - 160 + i * 270
        add(TickBox(fx + 20, yy, 200, tf + 0.05 * i, tl, mark=mark))
        add(LitTxt(lab, fx + 200, yy + 44, 124, tf, tl, rgb=ACCENT_DEEP if mark == "?" else INK, dim_rgb=DIMTXT, align="left",
                   track=0.05))
    ctx.hop(2, 5, L(39) + 0.35)
    hold(L(39) + 0.45, E(39) - 0.15, fx, fy, light=(fx - 300, fy))
    add(Arrow((fx - 1820, fy - 600), (fx - 2650, fy - 600), E(39) - 0.05, dur=0.35, width=18, head=60, rgb=ACCENT))
    add(Veil(ctx.board, fx - 1950, fy - 900, fx + 1950, fy + 900, E(39) + 0.25, strength=0.30))
