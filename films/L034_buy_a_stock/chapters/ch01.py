"""Chapter 1  I · THE TAP  (lines 1-25: the hook, then Monday morning, the app, the order type, the session, the send, and
then vs now: open outcry before 1994).  Row 1 (the top row, y = 0), running LEFT -> RIGHT: stations 1A..1F at
x = 0, 5400 ... 27,000, each a brushed-steel tray on the jute runner.

Stations (ctx.st(1, k), k = 0..5 in visiting order):
    A k=0  lines 1-2    FRAME 0, the hook, TRUE SCALE (ONE TIER = ONE DAY): 2000 · SETTLEMENT, ABOUT 7–14 DAYS, a row of
                        7 steel tiers + 7 pale dashed ones (the scale's 7 and 14 light on their words; CALENDAR DAYS ·
                        ACCOUNT-PERIOD SETTLEMENT · NSE REVIEW 2000); below, TODAY: ONE tier (lit orange on "Today"),
                        T+1 (orange), ONE BUSINESS DAY, PAID OUT TO YOUR DEMAT BY 3:30 PM (lit on "three thirty"),
                        NSE CLEARING's payout note. Everything but the two lights is on screen at t = 0.
    B k=1  lines 3-6    ONE TAP: a GENERIC phone with an order ticket (BUY · ₹10,000 · LIMIT | MARKET · an orange BUY
                        button) tapped on "tap"; ONE TRADE · FOUR HANDS: four numbered cards BROKER / EXCHANGE / CLEARING
                        CORPORATION / DEPOSITORY (laid out pale on "four", lit on their words, linked by orange arrows);
                        THE ORDER (the courier, a steel tiffin carrier coded BUY) lands on the dock on "order", with the
                        order slip ONE ORDER · ₹10,000
    C k=2  lines 7-12   THREE OPEN QUESTIONS (cards A / B / C lit on their words) and THE ROUTE: six stop cards I-VI lit
                        on "tap", "book", "middle", "vault", "bill", "guard"; rings A, B, C beside stops IV, V, VI (where
                        each is answered)
    D k=3  lines 13-16  MONDAY · BEFORE 9:00 AM (a steel clock at 8:55); the generic app again (₹10,000); YOUR
                        STOCKBROKER · SEBI-REGISTERED FIRM (lit on "stockbroker"); 1 SHARE · MARKET LOT IN DEMAT (lit on
                        "one")
    E k=4  lines 17-21  LIMIT · YOU NAME THE PRICE and MARKET · BEST PRICE ON OFFER, NOW (lit on their words); the trading
                        day on ONE scale (DayStrip, 9:00 -> 3:30 PM): the pre-open sliver lit on "pre-open" and magnified
                        (ORDERS IN 9:00–9:10 · MATCH + BUFFER TO 9:15), the normal market on "normal"; TO THE EXCHANGE ·
                        NSE lit on "N S E"; the courier leaves on "sends", re-coded NSE
    F k=5  lines 22-25  THEN: 1994 · NSE BEGINS SCREEN TRADING; P03 (A TRADING FLOOR, NEW YORK, never India) pinned; the
                        NSE review's sentence on open outcry (RECREATION page, highlighted on "outcry" and "match");
                        NEXT STOP: THE BOOK on "book"; the orange arrow out RIGHT along the runner into the turn
Every number comes from ctx.F (facts.py). Facts land with Land (no roll) or are static at frame 0; the tiers are
pictures of the unit. Nothing here may be added after E(25) + 0.4; scene.py adds the turn (U1, J2) and builds the
courier from ctx.hop().
"""
import kit
from kit import Txt
from engine import Print, ramp
import skia

from items import (ACCENT, ACCENT_DEEP, DIMTXT, INK, MUTE, Arrow, DayStrip, DocPage, LitTxt, Phone, Pins, Plate,
                   Ring, TierRow, Clock, Veil, wrap_words)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, note = ctx.add, ctx.frame, ctx.note
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731

    def photo(key, x, y, w, aspect, t_in, rot=0.0):
        h = w / aspect
        add(Print(key, x, y, w, rot=rot, t_in=t_in, border=0.035, pin=False, sfx=False))
        add(Pins(x, y - h / 2 - w * 0.035, w, t_in, rot=rot))
        return h

    def tag(text, x, y, t, size=96, rgb=ACCENT, align="left"):
        """an orange tag (TOP-LEFT or TOP-RIGHT at x, y by align), light type"""
        tg = kit.Tag(text, 0, 0, size, t, rgb=rgb, text_rgb=(255, 250, 244))
        tg.x = x + (tg.width(res) / 2 if align == "left" else -tg.width(res) / 2)
        tg.y = y
        return add(tg)

    def hold(t_a, t_b, x, y, z0=0.885, z1=0.900, dx=10.0, light=None):
        """arrive on a station at t_a (framed), drift gently until t_b"""
        frame(t_a, x, y, zoom=z0, strength=0.24, light=light)
        frame(t_b, x + dx, y + 4, zoom=z1, strength=0.24, light=light)

    # ================================================================ A  the hook (frame 0), true scale: lines 1-2
    ax, ay = ctx.st(1, 0)
    x0 = ax - 1750
    add(Txt("2000 · SETTLEMENT", x0, ay - 650, 110, -1.0, rgb=MUTE, align="left", track=0.08))
    add(Txt(F.THEN_S, x0, ay - 440, 250, -1.0, rgb=INK, align="left", track=0.0, font="fig"))
    TW, TH, TG = 170.0, 270.0, 14.0
    r1 = add(TierRow(x0, ay - 225, F.THEN_LO, -1.0, ghost=F.THEN_HI - F.THEN_LO, w=TW, h=TH, gap=TG, sfx=False))
    t7, t14 = W(1, "seven"), W(1, "fourteen")
    add(LitTxt("7", r1.x_at(6) + TW / 2, ay - 10, 100, -1.0, t7, rgb=ACCENT_DEEP, dim_rgb=MUTE, font="fig", track=0.0))
    add(LitTxt("14", r1.x_at(13) + TW / 2, ay - 10, 100, -1.0, t14, rgb=ACCENT_DEEP, dim_rgb=MUTE, font="fig", track=0.0))
    nx = r1.x_at(14) + 90
    note("CALENDAR DAYS", nx, ay - 300, -1.0, size=96, align="left", rgb=INK)
    note("ACCOUNT-PERIOD", nx, ay - 210, -1.0, size=84, align="left")
    note("SETTLEMENT", nx, ay - 128, -1.0, size=84, align="left")
    note("NSE REVIEW · 2000", nx, ay - 46, -1.0, size=84, align="left")
    # row 2: today, the same tier
    t_today, t_330 = W(2, "Today"), W(2, "three")
    add(Txt("TODAY", x0, ay + 150, 110, -1.0, rgb=MUTE, align="left", track=0.08))
    add(TierRow(x0, ay + 345, 1, -1.0, w=TW, h=TH, gap=TG, lit=[(0, 1, t_today)], sfx=True))
    add(Txt(F.NOW_S, x0 + TW + 110, ay + 440, 300, -1.0, rgb=ACCENT_DEEP, align="left", track=0.0, font="fig"))
    rx = x0 + TW + 110 + tw(F.NOW_S, 300, "fig", 0.0) + 120
    add(Txt("ONE BUSINESS DAY", rx, ay + 290, 130, -1.0, rgb=INK, align="left", track=0.04))
    add(LitTxt("PAID OUT TO YOUR DEMAT BY 3:30 PM", rx, ay + 430, 120, -1.0, t_330, rgb=ACCENT_DEEP, dim_rgb=DIMTXT,
               align="left", track=0.04))
    note("NSE CLEARING · DIRECT TO CLIENTS SINCE 11 NOV 2024", rx, ay + 540, -1.0, size=84, align="left")
    tag(F.UNIT_DAY, ax + 1750, ay - 735, -1.0, size=96, align="right")
    # the example week: trade on Monday, the shares arrive on Tuesday (if neither is a holiday)
    for i, (d_, s_) in enumerate((("MON", "YOU BUY"), ("TUE", "SHARES IN"))):
        add(Plate(ax + 1150 + i * 420, ay + 290, 330, 210, -1.0, t_today if i else -1.0, d_, size=120, title_font="sten",
                  edge=False, sfx=False))
        add(LitTxt(s_, ax + 1150 + i * 420, ay + 480, 88, -1.0, t_today if i else -1.0, rgb=INK, dim_rgb=DIMTXT, track=0.04))
    add(Arrow((ax + 1325, ay + 290), (ax + 1395, ay + 290), t_today, dur=0.2, width=12, head=30, rgb=ACCENT))
    note("IF NEITHER IS A HOLIDAY", ax + 1360, ay + 575, -1.0, size=80)
    hold(0.0, E(2) - 0.1, ax, ay, z0=0.86, z1=0.90, dx=14, light=(ax - 300, ay))

    # ================================================================ B  one tap, four hands, one order: lines 3-6
    bx, by = ctx.st(1, 1)
    tb = L(3) - 0.6
    ph = add(Phone(bx - 1330, by - 40, 700, 1380, tb, amount=F.ORDER_S, tap_t=W(3, "tap"), mode_t=[(tb, "LIMIT")]))
    note(F.GENERIC_APP, bx - 1330, by + 725, tb, size=80)
    t_four = W(4, "four")
    add(LitTxt("ONE TRADE · FOUR HANDS", bx - 760, by - 700, 110, tb, t_four, rgb=ACCENT_DEEP, dim_rgb=MUTE, align="left",
               track=0.08))
    lit = [W(5, "broker"), W(5, "exchange"), W(5, "clearing"), W(5, "depository")]
    PW, PH, PY0, PP = 1520.0, 250.0, by - 455, 310.0
    pxc = bx - 760 + PW / 2
    for i, (ttl, sub) in enumerate(zip(F.INSTITUTIONS, F.INST_SUB)):
        add(Plate(pxc, PY0 + i * PP, PW, PH, tb + 0.08 * i, lit[i], ttl, subs=[sub], size=112, sub_size=84,
                  num=str(i + 1)))
        if i > 0:
            add(Arrow((pxc - PW / 2 + 120, PY0 + (i - 1) * PP + PH / 2 + 6), (pxc - PW / 2 + 120, PY0 + i * PP - PH / 2 - 6),
                      lit[i] - 0.15, dur=0.25, width=12, head=34, rgb=ACCENT))
    t_order = W(6, "order")
    add(Plate(bx + 1290, by + 150, 860, 420, W(6, "ten") - 0.2, W(6, "ten"), "ONE ORDER", subs=[F.ORDER_S + " · BUY"],
              size=120, sub_size=110))
    note("FOLLOWED TO THE END", bx + 1290, by + 470, W(6, "follows"), size=84)
    ctx.courier_from = (t_order - 0.15, (1, 1))
    ctx.tags.append((t_order - 0.15, "BUY"))
    hold(L(3) + 0.45, E(6) - 0.05, bx, by, light=(bx - 400, by))

    # ================================================================ C  three open questions, the route: lines 7-12
    cx, cy = ctx.st(1, 2)
    tc = L(7) - 0.6
    QW, QH = 2050.0, 380.0
    qx = cx - 1750 + QW / 2
    qs = [(F.LOOP_A, W(7, "holding")), (("B", F.LOOP_B[1], "OVER HALF IS A SINGLE TAX", F.LOOP_B[3]), W(8, "thirty")),
          (("C", "2019 · SEBI ORDER: A BROKER MOVED", "CLIENTS' SHARES. WHAT STOPS IT NOW?", F.LOOP_C[3]), W(10, "undisclosed"))]
    for i, ((letter, l1, l2, l3), tl) in enumerate(qs):
        add(Plate(qx, cy - 560 + i * (QH + 60), QW, QH, tc + 0.08 * i, tl, l1, subs=[l2, l3], size=104, sub_size=92,
                  num=letter))
    add(Txt("THE ROUTE · SIX STOPS", cx + 420, cy - 330, 100, tc, rgb=MUTE, align="left", track=0.08))
    stop_t = [W(12, "tap"), W(12, "book"), W(12, "middle"), W(12, "vault"), W(12, "bill"), W(12, "guard")]
    SWd, SH_, SY0, SP = 1180.0, 140.0, cy - 205, 162.0
    sx = cx + 420 + SWd / 2
    for i in range(6):
        num, title, _sub = F.CHAPTERS[i + 1]
        add(Plate(sx, SY0 + i * SP, SWd, SH_, tc + 0.05 * i, stop_t[i], title.replace("THE ", ""), size=92, num=num, edge=True))
    for i, letter in ((3, "A"), (4, "B"), (5, "C")):
        rx_, ry_ = sx + SWd / 2 + 110, SY0 + i * SP
        add(Ring(rx_, ry_, 62, stop_t[i] + 0.1, width=10, rgb=ACCENT, dur=0.25))
        add(LitTxt(letter, rx_, ry_ + 32, 92, stop_t[i] + 0.1, stop_t[i] + 0.1, rgb=ACCENT_DEEP, dim_rgb=ACCENT_DEEP,
                   font="sten", track=0.0))
    ctx.hop(1, 2, L(7) + 0.35)
    hold(L(7) + 0.45, E(11) - 0.05, cx, cy, light=(cx - 700, cy))
    frame(W(12, "Six") + 0.2, cx + 60, cy, zoom=0.905, strength=0.24, light=(cx + 1000, cy + 200))
    frame(E(12) - 0.05, cx + 70, cy + 4, zoom=0.91, strength=0.24, light=(cx + 1000, cy + 200))

    # ================================================================ D  Monday, the app, your broker, one share: lines 13-16
    dx, dy = ctx.st(1, 3)
    td = L(13) - 0.6
    add(Clock(dx - 1300, dy - 230, 400, td, hm0=(8, 55), lit_t=W(13, "nine")))
    add(Txt("MONDAY", dx - 1300, dy + 390, 170, td, rgb=INK, font="sten", track=0.02))
    add(LitTxt("BEFORE 9:00 AM", dx - 1300, dy + 540, 110, td, W(13, "nine"), rgb=ACCENT_DEEP, dim_rgb=DIMTXT, track=0.06))
    add(Phone(dx - 250, dy - 50, 700, 1300, W(14, "app") - 0.3, amount=F.ORDER_S, mode_t=[(td, "LIMIT")]))
    note(F.GENERIC_APP, dx - 250, dy + 700, W(14, "app") - 0.3, size=80)
    add(Plate(dx + 1060, dy - 180, 1300, 380, td + 0.1, W(15, "stockbroker"), F.BROKER_S, subs=["SEBI-REGISTERED FIRM"],
              size=124, sub_size=96))
    add(Plate(dx + 1060, dy + 330, 1300, 420, td + 0.2, W(16, "one"), F.LOT_S, subs=["MARKET LOT IN DEMAT", "NSE TRADING SYSTEM PAGE"],
              size=150, sub_size=88, title_font="fig"))
    ctx.hop(1, 3, L(13) + 0.35)
    hold(L(13) + 0.45, E(16) - 0.05, dx, dy, light=(dx - 300, dy))

    # ================================================================ E  order types, the trading day, the send: lines 17-21
    ex, ey = ctx.st(1, 4)
    te = L(17) - 0.6
    add(Plate(ex - 1250, ey - 560, 1000, 280, te, W(17, "limit"), F.LIMIT_S, subs=[F.LIMIT_SUB], size=120, sub_size=88))
    add(Plate(ex - 120, ey - 560, 1180, 280, te + 0.08, W(18, "market"), F.MARKET_S, subs=[F.MARKET_SUB], size=120, sub_size=88))
    note("NSE'S DEFINITIONS · TRADING SYSTEM PAGE", ex - 1750, ey - 330, te, size=80, align="left")
    t_pre, t_norm = W(19, "pre-open"), W(20, "normal")
    ds = add(DayStrip(ex - 1700, ey + 470, 3250, te, t_pre, t_norm, h=130, callout_w=2300))
    X0, Y0, X1, Y1 = ds.callout()
    add(LitTxt(F.PRE_OPEN_S, X0, Y0 - 50, 110, te, t_pre, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left", track=0.04))
    cw = X1 - X0
    add(LitTxt("ORDERS IN · 9:00–9:10", X0 + 10, Y1 + 95, 84, te, t_pre, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
    add(LitTxt("MATCH · BUFFER · TO 9:15", X0 + cw * 10 / 15 + 10, Y1 + 95, 84, te, t_pre, rgb=INK, dim_rgb=DIMTXT,
               align="left", track=0.04, max_w=cw * 5 / 15 + 400))
    add(LitTxt(F.NORMAL_S, ds.px(12, 0), ey + 360, 110, te, t_norm, rgb=INK, dim_rgb=DIMTXT, track=0.04))
    note("9:00 AM", ds.px(9, 0), ey + 650, te, size=84, align="left")
    note("3:30 PM", ds.px(15, 30), ey + 650, te, size=84, align="right")
    note(F.SRC_NSE_PRE, ds.px(12, 15), ey + 650, te, size=80)
    t_nse, t_send = W(21, "N S E"), W(21, "sends")
    add(Plate(ex + 1290, ey - 40, 860, 380, te + 0.16, t_nse, "TO THE EXCHANGE", subs=["NSE"], size=104, sub_size=150))
    ctx.hop(1, 4, L(17) + 0.35)
    ctx.tags.append((t_send + 0.5, "NSE"))
    hold(L(17) + 0.45, E(18) - 0.05, ex, ey, light=(ex - 700, ey - 400))
    frame(W(19, "pre-open") + 0.15, ex, ey + 40, zoom=0.90, strength=0.24, light=(ex - 600, ey + 200))
    frame(E(21) - 0.05, ex + 12, ey + 44, zoom=0.905, strength=0.24, light=(ex + 400, ey + 200))
    ctx.hop(1, 5, t_send + 1.25, dur=1.2)                 # the order leaves on "sends" and waits on 1F's dock

    # ================================================================ F  then: open outcry before 1994: lines 22-25
    fx, fy = ctx.st(1, 5)
    tf = L(22) - 0.6
    add(Txt(F.SCREEN_1994_S, fx - 1750, fy - 580, 300, tf, rgb=INK, align="left", track=0.0, font="fig"))
    sx_ = fx - 1750 + tw(F.SCREEN_1994_S, 300, "fig", 0.0) + 90
    add(LitTxt(F.SCREEN_1994_SUB, sx_, fy - 660, 104, tf, W(23, "nineteen"), rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
    note(F.SRC_NSE_ABOUT, sx_, fy - 572, tf, size=80, align="left")
    pw = 1300.0
    ph_h = photo("P03", fx - 950, fy + 40, pw, 1024 / 695, tf)
    note("A TRADING FLOOR, NEW YORK · NOT INDIA", fx - 950, fy + 40 + ph_h / 2 + 110, tf, size=88, rgb=INK)
    note("BERNARD GOTFRYD / LIBRARY OF CONGRESS · CC0", fx - 950, fy + 40 + ph_h / 2 + 200, tf, size=80)
    lines = wrap_words(res, F.OUTCRY_QUOTE, 64, 1180, "serif")
    hi = []
    for i, s_ in enumerate(lines):
        if "outcry" in s_:
            hi.append((i, W(23, "outcry") - 0.1))
        if "matching" in s_ or "recording" in s_:
            hi.append((i, W(24, "match") - 0.1))
    add(DocPage(fx + 740, fy + 90, 1420, 1030, tf + 0.1, lines, size=64, header="NSE'S MARKET REVIEW · 2000",
                footer=F.RECREATION, hi=hi, at=0, rows=12, hsize=68, lead=1.42))
    add(LitTxt("NEXT STOP: THE BOOK", fx + 1430, fy + 715, 100, tf + 0.2, W(25, "book"), rgb=ACCENT_DEEP, dim_rgb=DIMTXT,
               align="right", track=0.05))
    ctx.hop(1, 5, t_send + 1.25, dur=1.2)
    hold(L(22) + 0.45, E(24) - 0.05, fx, fy, light=(fx - 600, fy))
    frame(E(25) - 0.15, fx + 20, fy + 6, zoom=0.905, strength=0.24, light=(fx + 600, fy))
    add(Arrow((fx + 1820, fy - 600), (fx + 2650, fy - 600), E(25) - 0.05, dur=0.35, width=18, head=60, rgb=ACCENT))
    add(Veil(ctx.board, fx - 1950, fy - 900, fx + 1950, fy + 900, E(25) + 0.25, strength=0.30))
