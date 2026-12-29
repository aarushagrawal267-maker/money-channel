"""Chapter 1  I · THE START  (lines 1-17: the hook, then July 1981: Pune, the seven founders, the ₹10,000 from the ₹10,250
Sudha Murty had, "a start, not a fortune", and the turn into the waiting).  Row 1 (the top row, y = 0), running
LEFT -> RIGHT: stations 1A..1F at x = 0, 5400 ... 27,000, each one panel of the concertina.

Stations (ctx.st(1, k), k = 0..5 in visiting order):
    A k=0  lines 1-2    FRAME 0, the hook, a TRUE-SCALE contrast in TIME: 1981 · ₹10,000 · FROM SUDHA MURTY'S SAVINGS
                        (left) vs FY2025-26 · ₹10,000 OF REVENUE, ON AVERAGE, EVERY 0.18 s (right); between them a paper
                        stopwatch dial (ONE SECOND round the face, the 0.18 s wedge coral, a split-pin hand turning once a
                        second); under it WHILE YOU WATCH: a counter stepping ₹10,000 at a time at the FY2025-26 average.
                        Everything is on screen at t = 0; the wedge pings on "fifth".
    B k=1  line 3       ONE DOT = ONE PERSON, TRUE SCALE: a printed field of 3,28,594 dots (640 x 514, the last row cut
                        short) with the first 7 dots coral (the founders, 1981), a coral ring and a magnifier callout on
                        them; 3,28,594 EMPLOYEES · 31 MAR 2026 lands on "Three"; ≈ 46,942 FOR EVERY FOUNDER; the camera
                        pushes in until the grey resolves into dots, then pulls back
    C k=2  lines 4-5    A TELEPHONE CONNECTION: a cut-paper rotary phone (silent); a 12-month strip pulled out from under
                        it on "year" (≈ 1 YEAR, Murthy's words, Wharton 2001); right, two lift-the-flaps WHAT YOU CAN COPY
                        / WHAT YOU CAN'T, closed: OPENS AT STOP VI
    D k=3  lines 6-9    THREE OPEN QUESTIONS (lift-the-flaps A / B / C, laid out pale, lit on their words, flaps closed):
                        A 1990 · AN OFFER TO SELL THE COMPANY / PRICE: $ ? / OPENS AT STOP II; B 1993 · THE FIRST PUBLIC
                        ISSUE / 100 SHARES → ₹ ? / OPENS AT STOP VI; C BY APRIL 2000 · THE STAFF / ≈ 270 DOLLAR
                        MILLIONAIRES / OPENS AT STOP V (+ FOUNDERS · OUTSIDE THE PLAN on "out"); right, THE ROUTE · SIX
                        STOPS (I-VI) with coral rings A, B, C beside II, VI, V
    E k=4  lines 10-11  INCORPORATED · 2 JUL 1981 · PUNE · INFOSYS CONSULTANTS PVT. LTD. (a printed card); the seven
                        founders as seven identical paper-doll figures holding hands, each lit (a coral dot) with its
                        name tag on its name; THE CHAIN (the courier: the same seven, small) peels off onto the dock,
                        tagged 1981
    F k=5  lines 12-17  SHE HAD ₹10,250 (on "two hundred"): a perforated strip of 41 squares (ONE SQUARE = ₹250); on
                        "gave" 40 squares turn coral and come away as one piece (₹10,000 · 97.6%), one square stays
                        (₹250 LEFT); her quote is spoken (a coral quotation mark + its source, no typed words); a pencilled
                        write-off? (her words, 2024); ≈ $1,100 AT THE TIME (FRED, COMPUTED) on "eleven"; NEXT: II · THE
                        WAIT on "waiting"; the coral arrow out RIGHT along the card into the turn
Every number comes from ctx.F (facts.py). Facts land with Land (no roll) or are static at frame 0 (WatchCounter steps in
whole ₹10,000). Nothing here may be added after E(17) + 0.4; scene.py adds the turn (U1, J2) and builds the chain from
ctx.hop().
"""
import kit
from kit import Txt

from items import (ACCENT, ACCENT_DEEP, DIMTXT, INK, MUTE, PAPER, Arrow, Bracket, Callout, Dolls, DotField, Flap,
                   LitTxt, MonthPull, PerfStrip, Ping, Plate, QuoteMark, Ring, RotaryPhone, Veil, Volvelle,
                   WatchCounter, draw_card)
from engine import Item, ramp
import skia


class CardBack(Item):
    """a plain piece of cream card lying on the panel (a backing for type), rising in at t_in"""
    z = 22

    def __init__(self, x, y, w, h, t_in, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)

    def bounds(self, res):
        return self.R.makeOutset(200, 200)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a > 0:
            draw_card(c, self.R, a)


class Thread(Item):
    """a thin thread from a to b (a name tag hangs from a figure's hand)"""
    z = 29

    def __init__(self, a, b, t_in, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.a, self.b = a, b

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.a, self.b
        return skia.Rect.MakeLTRB(min(x0, x1) - 100, min(y0, y1) - 100, max(x0, x1) + 100, max(y0, y1) + 100)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a > 0:
            p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3,
                           Color=skia.Color(120, 104, 84, int(220 * a)))
            c.drawLine(self.a[0], self.a[1], self.b[0], self.b[1], p)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, note = ctx.add, ctx.frame, ctx.note
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731

    def tag(text, x, y, t, size=90, rgb=ACCENT, align="left"):
        """a coral tag (TOP-LEFT or TOP-RIGHT at x, y by align), light type"""
        tg = kit.Tag(text, 0, 0, size, t, rgb=rgb, text_rgb=(255, 248, 240))
        tg.x = x + (tg.width(res) / 2 if align == "left" else -tg.width(res) / 2)
        tg.y = y
        return add(tg)

    def hold(t_a, t_b, x, y, z0=0.885, z1=0.900, dx=10.0, light=None):
        """arrive on a station at t_a (framed), drift gently until t_b"""
        frame(t_a, x, y, zoom=z0, strength=0.24, light=light)
        frame(t_b, x + dx, y + 4, zoom=z1, strength=0.24, light=light)

    # ================================================================ A  the hook (frame 0), true scale in time: lines 1-2
    ax, ay = ctx.st(1, 0)
    xl = ax - 1760
    add(Txt(F.HOOK_YEAR, xl, ay - 560, 200, -1.0, rgb=INK, align="left", track=0.0, font="fig"))
    add(Txt(F.SEED_S, xl, ay - 190, 330, -1.0, rgb=ACCENT_DEEP, align="left", track=0.0, font="fig"))
    add(Txt(F.HOOK_L_SUB, xl, ay - 30, 100, -1.0, rgb=INK, align="left", track=0.04, max_w=1260))
    note("HER OWN ACCOUNT, 2024", xl, ay + 85, -1.0, size=80, align="left")
    note("BUSINESS TODAY · 15 MAR 2024", xl, ay + 175, -1.0, size=80, align="left", max_w=1260)
    vx, vy, vr = ax + 80, ay - 120, 560
    add(Volvelle(vx, vy, vr, -1.0, wedge=F.seconds_per_seed, label="FY2025-26 AVERAGE"))
    add(Ping(vx + 120, vy - 420, W(2, "fifth") - 0.05, r=180, sfx=True))
    xr = ax + 800
    add(Txt(F.HOOK_R_HEAD, xr, ay - 590, 150, -1.0, rgb=INK, align="left", track=0.0, font="fig"))
    add(Txt("₹10,000 OF REVENUE,", xr, ay - 445, 96, -1.0, rgb=INK, align="left", track=0.04, max_w=980))
    add(Txt("ON AVERAGE, EVERY", xr, ay - 335, 96, -1.0, rgb=INK, align="left", track=0.04, max_w=980))
    add(Txt(F.SECS_S, xr, ay - 30, 320, -1.0, rgb=ACCENT_DEEP, align="left", track=0.0, font="fig"))
    note(F.FY26_REV_CR_S + " A YEAR", xr, ay + 90, -1.0, size=80, align="left", max_w=990)
    note("= " + F.PER_SEC_S + " A SECOND", xr, ay + 180, -1.0, size=80, align="left", max_w=990)
    note("NOMINAL ₹", xr, ay + 270, -1.0, size=80, align="left")
    note("INFOSYS · 23 APR 2026", xr, ay + 360, -1.0, size=80, align="left")
    # the counter: whole ₹10,000 steps at the FY2025-26 average (never an in-between value)
    note(F.WATCH_LABEL, vx, ay + 585, -1.0, size=80)
    add(WatchCounter(vx, ay + 750, 170, F.watch_rs, -1.0, fmt=F.inr, font="fig", rgb=INK, align="center",
                     sample="₹99,99,99,999"))
    hold(0.0, E(2) - 0.1, ax, ay, z0=0.885, z1=0.905, dx=14, light=(ax, ay - 100))

    # ================================================================ B  seven founders vs 3,28,594: line 3 (one dot scale)
    bx, by = ctx.st(1, 1)
    tb = L(3) - 0.7
    P = 2.9
    GW = F.DOT_GROUPS * F.DOT_G_COLS * P + (F.DOT_GROUPS - 1) * 14.0
    fx0, fy0 = bx + 1790 - GW, by - 690
    t_seven = W(3, "Seven")
    field = add(DotField(fx0, fy0, F.DOT_G_COLS, F.DOT_G_ROWS, F.DOT_G_N, P, tb, groups=F.DOT_GROUPS, gutter=14.0,
                         heads=True, head_gap=44.0, print_t=L(3) + 0.15, coral_t=t_seven, reveal=1.2))
    for g in range(F.DOT_GROUPS):
        add(Ring(*field.head_xy(g), 30, t_seven + 0.06 * g, width=7, rgb=ACCENT, dur=0.25))
    hx0, hy0 = field.head_xy(0)
    add(Callout(field, hx0, hy0 + 34, 52, bx - 690, by - 440, 250, t_seven + 0.5))
    xl = bx - 1760
    add(LitTxt(F.FOUNDERS_S, xl, by - 40, 300, tb, t_seven, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left",
               track=0.0, font="fig"))
    add(LitTxt("FOUNDERS · 1981", xl + tw(F.FOUNDERS_S, 300, "fig", 0.0) + 60, by - 50, 96, tb, W(3, "Seven"),
               rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
    t3 = W(3, "Three")
    add(ctx.Land(xl, by + 250, 240, F.FY26["employees"], t3, fmt=lambda v: F.EMP26_S, font="fig", align="left",
                 rgb=INK, spin_from=tb))
    add(LitTxt("EMPLOYEES · 31 MAR 2026", xl, by + 365, 92, tb, t3, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04,
               max_w=1300))
    add(LitTxt(F.PER_FOUNDER_S, xl, by + 470, 80, tb, W(3, "March"), rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left",
               track=0.04, max_w=1300))
    note(F.SRC_20F, xl, by + 555, tb, size=76, align="left", max_w=1300)
    tag(F.UNIT_DOT, xl, by + 610, tb, size=90)
    t_emp, t_mar = W(3, "employees"), W(3, "March")
    frame(L(3) + 0.45, bx, by, zoom=0.885, strength=0.24, light=(bx + 400, by))
    frame(t3 + 0.45, bx + 10, by + 4, zoom=0.90, strength=0.24, light=(bx + 200, by))
    zx, zy = hx0 + 150, hy0 + 90                                     # in on the first two blocks' tops: the grey is people
    ctx.cam(t3 + 1.25, zx, zy, 6.0, 0.0, radius=500, strength=0.15)
    ctx.cam(max(t3 + 2.3, t_mar - 0.45), zx + 12, zy + 6, 6.15, 0.0, radius=500, strength=0.15)
    frame(t_mar + 0.45, bx + 10, by, zoom=0.90, strength=0.24, light=(bx, by))
    frame(E(3) - 0.05, bx + 16, by + 4, zoom=0.905, strength=0.24, light=(bx - 600, by + 300))

    # ================================================================ C  the question; what can you copy?: lines 4-5
    cx, cy = ctx.st(1, 2)
    tc = L(4) - 0.7
    add(Txt(F.PHONE_HEAD, cx - 1760, cy - 640, 104, tc, rgb=INK, align="left", track=0.05))
    add(RotaryPhone(cx - 1330, cy - 230, 700, tc))
    t_year = W(4, "year")
    sx0, sw = cx - 980, 1700
    add(MonthPull(sx0, cy + 40, sw, 210, tc, t_year - 0.35, dur=0.9, lit_t=t_year + 0.55))
    add(Bracket(sx0, sx0 + sw, cy - 110, t_year + 0.55, tick=60, width=12, rgb=ACCENT, dur=0.4))
    add(LitTxt("≈ " + F.PHONE_WAIT_S, sx0 + sw / 2, cy - 170, 170, t_year + 0.45, t_year + 0.55, rgb=ACCENT_DEEP, dim_rgb=PAPER,
               align="center", track=0.0, font="fig"))
    note("IN N. R. NARAYANA MURTHY'S WORDS", cx - 1760, cy + 470, tc, size=80, align="left")
    note(F.SRC_KW, cx - 1760, cy + 560, tc, size=76, align="left")
    t_copy = W(5, "copy")
    for i, (ttl, yy) in enumerate(zip(F.COPY_CARDS, (cy - 330, cy + 170))):
        add(Flap(cx + 1290, yy, 1000, 400, tc + 0.1 * i, t_copy + 0.12 * i, "?", ttl, "?", "OPENS AT STOP VI",
                 size=74))
    hold(L(4) + 0.45, E(4) - 0.05, cx, cy, light=(cx - 700, cy))
    frame(E(5) - 0.1, cx + 12, cy + 4, zoom=0.90, strength=0.24, light=(cx + 900, cy))

    # ================================================================ D  three open questions, the route: lines 6-9
    dx, dy = ctx.st(1, 3)
    td = L(6) - 0.7
    QW, QH = 2250.0, 400.0
    qx = dx - 1780 + QW / 2
    qs = [(F.LOOP_A, "1990 · AN OFFER TO SELL THE COMPANY", "PRICE: $ ?", W(6, "how")),
          (F.LOOP_B, "1993 · THE FIRST PUBLIC ISSUE", "100 SHARES: ₹ ?", W(7, "hundred")),
          (F.LOOP_C, "BY APRIL 2000 · THE STAFF", F.MILLIONAIRES_S + " DOLLAR MILLIONAIRES", W(8, "seventy"))]
    for i, ((letter, _t1, _f, foot), title, front, tl) in enumerate(qs):
        add(Flap(qx, dy - 560 + i * (QH + 60), QW, QH, td + 0.08 * i, tl, letter, title, front, foot, size=84))
    add(LitTxt(F.FOUNDERS_OUT_S, qx + QW / 2, dy - 560 + 2 * (QH + 60) + QH / 2 + 110, 88, td, W(9, "out"),
               rgb=ACCENT_DEEP, dim_rgb=PAPER, align="right", track=0.05))
    rx0 = dx + 700
    add(Txt("THE ROUTE · SIX STOPS", rx0, dy - 650, 90, td, rgb=MUTE, align="left", track=0.08))
    SWd, SH_, SY0, SP = 960.0, 150.0, dy - 500, 185.0
    sx = rx0 + SWd / 2
    t_rest = E(9) - 0.5
    stop_t = [td + 0.3, qs[0][3], t_rest, t_rest, qs[2][3], qs[1][3]]
    for i, (num, title) in enumerate(F.ROUTE):
        add(Plate(sx, SY0 + i * SP, SWd, SH_, td + 0.05 * i, stop_t[i], title, size=84, num=num, edge=True))
    for i, letter in ((1, "A"), (5, "B"), (4, "C")):
        rx_, ry_ = sx + SWd / 2 + 105, SY0 + i * SP
        add(Ring(rx_, ry_, 58, stop_t[i] + 0.1, width=10, rgb=ACCENT, dur=0.25))
        add(LitTxt(letter, rx_, ry_ + 30, 84, stop_t[i] + 0.1, stop_t[i] + 0.1, rgb=ACCENT_DEEP, dim_rgb=ACCENT_DEEP,
                   font="sten", track=0.0))
    hold(L(6) + 0.45, E(7) - 0.05, dx, dy, light=(dx - 600, dy - 300))
    frame(W(8, "seventy") + 0.2, dx + 10, dy + 30, zoom=0.90, strength=0.24, light=(dx - 500, dy + 300))
    frame(E(9) - 0.1, dx + 20, dy + 34, zoom=0.905, strength=0.24, light=(dx + 300, dy + 100))

    # ================================================================ E  2 July 1981, Pune; the seven founders: lines 10-11
    ex, ey = ctx.st(1, 4)
    te = L(10) - 0.7
    t_reg = W(10, "registered")
    add(CardBack(ex - 1290, ey - 215, 940, 1090, te))
    add(Txt("INCORPORATED · 20-F", ex - 1290, ey - 620, 76, te, rgb=MUTE, track=0.06))
    add(LitTxt(F.REG_DAY, ex - 1290, ey - 360, 230, te, t_reg, rgb=INK, dim_rgb=DIMTXT, font="fig", track=0.0))
    add(LitTxt(F.REG_YEAR, ex - 1290, ey - 150, 200, te, W(10, "nineteen"), rgb=ACCENT_DEEP, dim_rgb=DIMTXT, font="fig",
               track=0.0))
    add(LitTxt(F.REG_PLACE, ex - 1290, ey - 10, 110, te, W(10, "Pune"), rgb=INK, dim_rgb=DIMTXT, track=0.12))
    nm1, nm2 = F.REG_NAME.split(" PVT")
    add(LitTxt(nm1, ex - 1290, ey + 200, 78, te, W(10, "Consultants"), rgb=INK, dim_rgb=DIMTXT, track=0.03, max_w=900))
    add(LitTxt("PVT" + nm2, ex - 1290, ey + 290, 78, te, W(10, "Consultants"), rgb=INK, dim_rgb=DIMTXT, track=0.03))
    names = ["NARAYANA MURTHY", "NANDAN NILEKANI", "N. S. RAGHAVAN", "S. GOPALAKRISHNAN", "K. DINESH",
             "S. D. SHIBULAL", "ASHOK ARORA"]
    words = ["Murthy", "Nilekani", "Raghavan", "Gopalakrishnan", "Dinesh", "Shibulal", "Arora"]
    lit = [W(11, w_) for w_ in words]
    dl = add(Dolls(ex + 560, ey - 60, 7, 540, te + 0.2, lit=lit, pitch=380))
    for i, (nm, tl) in enumerate(zip(names, lit)):
        fx_ = dl.fx(i)
        ty = ey + (390 if i % 2 == 0 else 545)
        add(Thread((fx_, ey + 215), (fx_, ty - 70), te + 0.3))
        sz = 70
        w_ = tw(nm, sz, "cond", 0.04) + 200
        add(Plate(fx_, ty, w_, 118, te + 0.3 + 0.04 * i, tl, nm, size=sz, edge=False))
    note(F.NAMES_NOTE, ex + 560, ey + 665, te + 0.3, size=76, max_w=2500)
    ctx.courier_from = (E(11) + 0.05, (1, 4))
    ctx.tags.append((E(11) + 0.05, F.REG_YEAR))
    add(Ping(*ctx.dock(1, 4), E(11) + 0.1, r=220))
    hold(L(10) + 0.45, E(10) - 0.05, ex, ey, light=(ex - 1000, ey - 200))
    frame(L(11) + 0.3, ex + 20, ey + 10, zoom=0.895, strength=0.24, light=(ex + 500, ey))
    frame(E(11) - 0.05, ex + 30, ey + 14, zoom=0.90, strength=0.24, light=(ex + 600, ey))

    # ================================================================ F  ₹10,250 -> ₹10,000; a start, not a fortune: lines 12-17
    fx, fy = ctx.st(1, 5)
    tf = L(12) - 0.7
    t_had = W(12, "two hundred")
    add(LitTxt("SHE HAD", fx - 1760, fy - 535, 96, tf, t_had, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.06))
    add(ctx.Land(fx - 1760 + tw("SHE HAD", 96, "cond", 0.06) + 50, fy - 520, 230, F.SUDHA_HAD_RS, t_had,
                 fmt=lambda v: F.HAD_S, font="fig", align="left", rgb=INK, spin_from=tf))
    note(F.SRC_SUDHA, fx - 1760, fy - 410, tf, size=76, align="left", max_w=2300)
    tag(F.UNIT_SQ, fx - 300, fy - 650, tf + 0.2, size=84)
    t_gave, t_ten, t_start = W(13, "gave"), W(13, "ten"), W(13, "start")
    SQ, GAP, COLS = 112.0, 10.0, 8
    sx0, sy0 = fx - 1760, fy - 330
    DX = 1150.0
    ps = add(PerfStrip(sx0, sy0, F.SQ_N, tf + 0.1, cols=COLS, sq=SQ, gap=GAP, lit=[(0, F.SQ_GAVE, t_ten)],
                       tear=(0, F.SQ_GAVE, t_start - 0.1, DX, 0.0)))
    lx, ly = ps.sq_xy(F.SQ_N - 1)
    add(LitTxt(F.LEFT_S + " LEFT", lx + SQ / 2 + 50, ly + 30, 84, tf, t_start + 0.5, rgb=INK, dim_rgb=PAPER,
               align="left", track=0.04))
    bx0 = sx0 + DX
    add(ctx.Land(bx0, fy + 470, 170, F.SEED_RS, t_ten, fmt=lambda v: F.GAVE_S, font="fig", align="left",
                 rgb=ACCENT_DEEP, spin_from=tf))
    add(LitTxt(F.SHARE_S + " OF IT, GIVEN", bx0 + tw(F.GAVE_S, 170, "fig", 0.0) + 50, fy + 455, 96, tf, t_start + 0.5,
               rgb=INK, dim_rgb=PAPER, align="left", track=0.04))
    t_wo = W(15, "write")
    add(LitTxt("write-off?", fx + 520, fy - 230, 140, tf, t_wo, rgb=ACCENT_DEEP, dim_rgb=PAPER, align="left", track=0.0,
               font="hand"))
    add(LitTxt("HER WORDS, 2024", fx + 530, fy - 150, 76, tf, t_wo, rgb=MUTE, dim_rgb=PAPER, align="left", track=0.04))
    t_risk = W(14, "risk")
    add(QuoteMark(fx + 500, fy + 10, 240, W(14, "took") - 0.2))
    for i, (s_, sz, rgb) in enumerate((("SUDHA MURTY", 96, INK), ("INDIA TODAY CONCLAVE", 76, MUTE), ("15 MAR 2024", 76, MUTE),
                                       ("VIA BUSINESS TODAY", 76, MUTE))):
        add(LitTxt(s_, fx + 760, fy + 40 + i * 82 + (12 if i else 0), sz, tf, t_risk if i == 0 else W(14, "took"), rgb=rgb,
                   dim_rgb=PAPER, align="left", track=0.04))
    t11 = W(16, "eleven")
    add(ctx.Land(fx + 1780, fy + 610, 170, F.USD81, t11, fmt=lambda v: F.USD81_S, font="fig", align="right", rgb=INK,
                 spin_from=tf))
    note(F.SRC_FRED81, fx + 1780, fy + 700, tf, size=76, align="right")
    add(LitTxt(F.NEXT_I, fx - 1760, fy + 650, 92, tf + 0.2, W(17, "waiting"), rgb=ACCENT_DEEP, dim_rgb=DIMTXT,
               align="left", track=0.05))
    ctx.hop(1, 5, L(12) + 0.35)
    hold(L(12) + 0.45, E(12) - 0.05, fx, fy, light=(fx - 600, fy - 300))
    frame(t_gave + 0.1, fx - 40, fy + 6, zoom=0.905, strength=0.24, light=(fx - 900, fy))
    frame(t_start + 0.9, fx - 30, fy + 8, zoom=0.905, strength=0.24, light=(fx - 300, fy))
    frame(L(14) + 0.2, fx - 20, fy + 10, zoom=0.90, strength=0.24, light=(fx + 900, fy + 200))
    frame(E(15) - 0.05, fx - 10, fy + 14, zoom=0.90, strength=0.24, light=(fx + 700, fy))
    frame(E(16) - 0.05, fx, fy + 16, zoom=0.90, strength=0.24, light=(fx + 1100, fy + 500))
    frame(E(17) - 0.15, fx + 10, fy + 18, zoom=0.905, strength=0.24, light=(fx - 900, fy + 500))
    add(Arrow((fx + 1850, fy - 560), (fx + 2650, fy - 560), E(17) - 0.05, dur=0.35, width=18, head=60, rgb=ACCENT))
    add(Veil(ctx.board, fx - 2700, fy - 1050, fx + 2700, fy + 1050, E(17) + 0.25, strength=0.30))
    ctx.hop(1, 4, E(11) + 0.05)
