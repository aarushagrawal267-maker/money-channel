"""Chapter I · A FROZEN MARKET (lines 1-22; row 1, running RIGHT; stations 1A..1F at x = 0 ... 27,000, y = 0).

1A (1-4)   THE HOOK at true scale (frame 0): one tray = India's whole car output around 1983 beside the 60.6 trays Maruti
           Suzuki sold in FY2025-26; the question; one tray = about 6 days of its sales.
1B (5-6)   the car (a generic shape), the first delivery's key tag, the price tag (about ₹47,500; other reports).
1C (7-9)   three OPEN QUESTIONS: three cars under dust covers, tags A B C (stages 2-4 pull a NEW cover off to answer).
1D (10-12) 1981 · two makers (the credited photo P01), the whole market in a year: 35-40 shapes in one tray.
1E (13-15) 1981 · Maruti Udyog, the government company; its goal = 2.5 trays (dashed) beside the market's 1 tray.
1F (16-22) the partner: the share rack (40% wanted, 25% offered, 26% at the start, 40% within 5 years), Suzuki's
           conditions, the agreement signed (Sat 2 Oct 1982); NEXT: II · THE CAR; the arrow out RIGHT.
Facts from ctx.F only; every figure lands at once on its word (a lit card, a lit stencil or ctx.Land).
"""
import kit
from engine import Item, ramp

from items import (FINK, FIRE, FIRE_DK, FMUTE, INK, MUTE, Arrow, Bracket, CarTop, CoveredCar, JobCard, LitTxt, Ping, Ring,
                   Rule, ShareRack, Stencil, Tag, TrayYard, Veil)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105                                               # the station zoom (a 3660 x 1580 box in the safe area)

    def hold(t_a, t_b, x, y, z=Z, dz=0.012, light=None, strength=0.22, radius=None):
        """two keys (a slow drift in) that hold a station from t_a to t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x + 8, y + 4, zoom=z + dz, strength=strength, light=light, radius=radius)

    def card(x, y, w, h, t_in, lit_t, title, subs=(), **k):
        return add(JobCard(x, y, w, h, t_in, lit_t, title, subs, **k))

    def sten(text, x, y, size, t_in, lit_t=None, **k):
        return add(Stencil(text, x, y, size, t_in, lit_t=lit_t, **k))

    # ======================================================================== 1A · THE HOOK (lines 1-4), frame 0
    x, y = ctx.st(1, 0)
    T0 = -1.0
    q1 = sten(F.HOOK_Q[0], x - 1830, y - 610, 200, T0, align="left", track=0.04)
    q2 = sten(F.HOOK_Q[1], x - 1830, y - 395, 200, T0, align="left", track=0.04, rgb=FIRE)
    # left (under the question): the whole industry around 1983 = ONE tray (the same tray size as the yard's)
    TK = 21.0
    sten(F.A_L_HEAD, x - 1830, y - 190, 112, T0, align="left")
    one = add(TrayYard(x - 1830 + 62, y - 20, 1, T0, cols=1, token=TK, lit=[(0, 0, -1.0, 0.0)]))
    add(ctx.Land(x - 1660, y + 45, 200, 40_000, T0, fmt=lambda v: F.A_L_FIG, align="left", rgb=FINK, sfx=False))
    add(kit.Txt(F.A_L_NOTE[0], x - 1830, y + 160, 86, T0, rgb=INK, font="condb", align="left", track=0.04))
    add(kit.Txt(F.A_L_SUB, x - 1830, y + 258, 86, T0, rgb=FMUTE, font="condb", align="left", track=0.04))
    add(kit.Txt(F.A_L_NOTE[1], x - 1830, y + 350, 76, T0, rgb=FMUTE, font="cond", align="left", track=0.03, max_w=1650))
    card(x - 1830, y + 585, 1700, 230, T0, None, F.UNIT_TOKEN, [F.UNIT_TRAY], size=96, sub_size=84, clip=False)
    # right: Maruti Suzuki's FY2025-26 sales = 60.6 trays (same tray size), the figure above (beside the question)
    YX0, YY0 = x + 190, y - 140
    yard = add(TrayYard(YX0, YY0, F.TRAYS_FY26, T0, cols=12, pitch=(128.0, 134.0), token=TK, lit=[(0, 61, -1.0, 0.0)]))
    add(kit.Txt(F.A_R_HEAD, x + 330, y - 715, 92, T0, rgb=INK, font="condb", align="left", track=0.05))
    add(ctx.Land(x + 330, y - 505, 205, F.FY26["total_units"], T0, fmt=lambda v: F.A_R_FIG, align="left", rgb=FIRE, sfx=False))
    add(kit.Txt(F.A_R_SUB, x + 330, y - 395, 86, T0, rgb=INK, font="condb", align="left", track=0.04))
    add(kit.Txt("FY2025-26 RESULTS · 28 APR 2026", x + 330, y - 305, 80, T0, rgb=FMUTE, font="cond", align="left", track=0.03, max_w=1480))
    # line 1: the one tray pings on "forty"; line 2: the yard is bracketed on "sixty"; line 3: one tray of the yard = 6 days
    t1f = W(1, "forty")
    add(Ping(x - 1830 + 62, y - 20, t1f, r=150))
    add(Ring(x - 1830 + 62, y - 20, 125, t1f + 0.05, width=12, ry=125))
    t2s = W(2, "sixty")
    l_, t_, r_, b_ = yard.span()
    add(Bracket(l_, r_, t_ - 40, t2s - 0.05, tick=60, width=14))
    add(Ping(x + 700, y - 560, t2s, r=200))
    t3s = W(3, "six")
    yard.glow.append((59, t3s))
    add(ctx.Land(x + 330, y + 650, 170, 6, t3s, fmt=lambda v: F.A_DAYS_FIG, align="left", rgb=FIRE, spin_from=T0))
    add(LitTxt("= ONE TRAY", x + 960, y + 560, 88, T0, t3s, font="condb", align="left", track=0.04, rgb=INK))
    add(LitTxt("AT THE FY2025-26 PACE", x + 960, y + 650, 80, T0, t3s, font="condb", align="left", track=0.04, rgb=FMUTE))
    add(LitTxt("≈ " + F.grp(F.fy26_per_day) + " CARS A DAY", x + 960, y + 740, 80, T0, t3s, font="condb", align="left",
               track=0.04, rgb=FMUTE))
    t4w = W(4, "wheels")
    add(Rule((x - 1830, y - 345), (x - 1830 + 2000, y - 345), t4w - 0.1, dur=0.5, width=16, rgb=FIRE))
    # camera: frame 0 holds the whole hook, a slow push while the voice speaks
    ctx.frame(0.0, x, y, zoom=Z - 0.012, strength=0.22)
    ctx.frame(t2s - 0.15, x + 8, y + 4, zoom=Z - 0.008, strength=0.22)
    ctx.frame(t2s + 0.6, x + 30, y + 6, zoom=Z - 0.004, strength=0.22, light=(x + 950, y + 150))   # the light moves to the yard
    ctx.frame(t3s + 1.3, x + 36, y + 8, zoom=Z, strength=0.22, light=(x + 950, y + 300))
    ctx.frame(L(4) + 0.25, x + 10, y, zoom=Z - 0.006, strength=0.22)                             # back to the question
    ctx.frame(E(4) - 0.15, x + 18, y + 4, zoom=Z + 0.002, strength=0.22)

    # ======================================================================== 1B · THE CAR (lines 5-6)
    x, y = ctx.st(1, 1)
    tB = L(5) - 0.8
    sten(F.B_HEAD, x - 1830, y - 690, 118, tB, align="left")
    car = add(CarTop(x - 820, y + 40, 1650, tB, rot=0.0))
    add(kit.Txt(F.DRAWN_CAR, x - 820, y + 560, 80, tB, rgb=FMUTE, font="condb", track=0.04, max_w=1800))
    t5k = W(5, "fourteenth")
    add(Tag(x + 420, y - 660, 780, 700, tB, [(F.B_KEY[0], 92, "condb", MUTE), (F.B_KEY[1], 126, "stencil", INK),
                                             (F.B_KEY[2], 84, "condb", MUTE)], lit_t=t5k, rot=-5.0, drop_len=110))
    t6p = W(6, "forty")
    add(Tag(x + 1390, y - 660, 800, 700, tB, [("PRICE PAID", 86, "condb", MUTE), (F.B_PRICE, 180, "fig", FIRE),
                                              ("BY THE FIRST BUYER", 80, "condb", MUTE), ("(AUTOCAR)", 80, "condb", MUTE)],
                lit_t=t6p, rot=4.0, drop_len=110))
    t6o = W(6, "Other")
    card(x + 150, y + 470, 1660, 300, tB, t6o, "THE PRICE, REPORTED", [F.B_OTHER, F.B_OTHER_NOTE], size=86, sub_size=96,
         sub_fonts=["condb", "cond"], sub_rgbs=[INK, MUTE], title_rgb=MUTE)
    hold(L(5) + 0.35, E(6) - 0.2, x, y)

    # ======================================================================== 1C · THREE OPEN QUESTIONS (lines 7-9)
    x, y = ctx.st(1, 2)
    tC = L(7) - 0.8
    sten(F.C_HEAD, x - 1830, y - 690, 118, tC, align="left")
    lit = [W(7, "Why"), W(8, "Japanese"), W(9, "end")]
    for k, (title, s1, s2, s3) in enumerate(F.LOOPS):
        cx = x - 1220 + k * 1220
        cc = add(CoveredCar(cx, y + 420, 900, tC, "ABC"[k], lit_t=lit[k], rot=0.0))
        ctx.loops.append(cc)
        card(cx - 575, y - 230, 1150, 540, tC, lit[k], title, [s1, s2, s3], size=110, sub_size=88,
             sub_fonts=["condb", "condb", "cond"], sub_rgbs=[INK, INK, FIRE_DK])
    hold(L(7) + 0.35, E(9) - 0.2, x, y)

    # ======================================================================== 1D · 1981 · TWO MAKERS (lines 10-12)
    x, y = ctx.st(1, 3)
    tD = L(10) - 0.8
    sten(F.D_HEAD, x + 1000, y - 660, 130, tD, lit_t=W(10, "nineteen"), ghost=True)
    from engine import Print
    ph = add(Print("P01", x - 1010, y - 90, 1560, rot=-1.0, t_in=tD, pin=False, sfx=False))
    t11h, t11p = W(11, "Hindustan"), W(11, "Premier")
    # P01: the Padmini is the LEFT car, the Ambassador the RIGHT one
    sten("PREMIER", x - 1420, y + 560, 96, tD, lit_t=t11p, ghost=True)
    sten("PADMINI", x - 1420, y + 680, 96, tD, lit_t=t11p, ghost=True, rgb=FIRE)
    sten("HINDUSTAN MOTORS", x - 620, y + 560, 96, tD, lit_t=t11h, ghost=True)
    sten("AMBASSADOR", x - 620, y + 680, 96, tD, lit_t=t11h, ghost=True, rgb=FIRE)
    add(kit.Txt(F.D_PHOTO_NOTE, x - 1010, y - 742, 80, tD, rgb=INK, font="condb", track=0.03, max_w=1600))
    add(kit.Txt("PHOTO: ANDREW BONE · CC BY 2.0", x - 1010, y - 662, 78, tD, rgb=FMUTE, font="cond", track=0.03, max_w=1600))
    t12 = W(12, "thirty")
    add(kit.Txt(F.D_TRAY_HEAD, x + 1000, y - 450, 92, tD, rgb=INK, font="condb", track=0.05))
    mkt = add(TrayYard(x + 1000, y - 170, 1, tD, cols=1, token=52.0))
    add(TrayYard(x + 1000, y - 170, 35 / 40, tD, cols=1, token=52.0, ghost=False, lit=[(0, 0, t12, 0.0)]))
    add(ctx.Land(x + 1000, y + 190, 190, 35_000, t12, fmt=lambda v: F.D_TRAY_FIG, rgb=FIRE, sfx=False))
    add(kit.Txt("EACH YEAR · 35 TO 40 SHAPES", x + 1000, y + 295, 84, tD, rgb=FMUTE, font="condb", track=0.04))
    card(x + 250, y + 575, 1560, 290, tD, t12 + 0.3, "“STAGNANT”", ["R. C. BHARGAVA, ON THE MARKET THEN", F.SRC_BHAR22[11:]],
         size=110, sub_size=84, title_rgb=INK)
    hold(L(10) + 0.35, E(12) - 0.2, x, y)

    # ======================================================================== 1E · 1981 · MARUTI UDYOG (lines 13-15)
    x, y = ctx.st(1, 4)
    tE = L(13) - 0.8
    t13 = W(13, "Udyog")
    sten(F.E_HEAD, x - 1830, y - 690, 118, tE, align="left", lit_t=t13, ghost=True)
    add(LitTxt(F.E_SUB, x - 1830, y - 560, 96, tE, t13, font="condb", align="left", track=0.05, rgb=INK))
    add(kit.Txt("ESTABLISHED 1981 · " + F.E_SRC, x - 1830, y - 470, 76, tE, rgb=FMUTE, font="cond", align="left", track=0.03))
    TOK = 70.0
    add(kit.Txt(F.E_MARKET, x - 1450, y - 190, 92, tE, rgb=INK, font="condb", track=0.04))
    add(TrayYard(x - 1450, y + 160, 1, tE, cols=1, token=TOK, lit=[(0, 0, tE, 0.0)]))
    t14 = W(14, "lakh")
    t15 = W(15, "two")
    gx0 = x - 700
    goal = add(TrayYard(gx0, y + 160, 2.5, tE, cols=3, pitch=(520.0, 0.0), token=TOK, dashed=True))
    sten(F.E_GOAL, gx0 - 205, y - 190, 104, tE, lit_t=t14, align="left", rgb=INK)
    add(Ping(gx0 + 520, y + 160, t14, r=260))
    add(Bracket(gx0 - 215, gx0 + 2 * 520, y + 440, t15 - 0.05, tick=-60, width=14))
    sten(F.E_TIMES, gx0 + 410, y + 590, 120, tE, lit_t=t15, rgb=FIRE)
    add(kit.Txt(F.SRC_BHAR22, gx0 + 410, y + 700, 80, tE, rgb=FMUTE, font="cond", track=0.03, max_w=1700))
    sten("2½×", x + 1330, y + 210, 420, tE, lit_t=t15, rgb=FIRE, font="fig")
    add(kit.Txt("ALL CARS SOLD THEN", x + 1330, y + 350, 84, tE, rgb=INK, font="condb", track=0.04))
    hold(L(13) + 0.35, E(15) - 0.2, x, y)

    # ======================================================================== 1F · THE PARTNER (lines 16-22)
    x, y = ctx.st(1, 5)
    tF = L(16) - 0.8
    sten("THE PARTNER", x - 1830, y - 690, 118, tF, align="left")
    t17 = W(17, "April")
    sten(F.F_TALKS, x - 1830, y - 560, 100, tF, lit_t=t17, ghost=True, align="left", rgb=FIRE)
    t18 = W(18, "Bhargava")
    card(x + 80, y - 575, 1700, 250, tF, t18, F.F_WHO[0], [F.F_WHO[1]], size=96, sub_size=88)
    t19 = W(19, "hundred")
    card(x + 80, y - 165, 1700, 320, tF, t19, F.F_TERMS[0], [F.F_TERMS[1], F.F_SRC], size=96, sub_size=94,
         sub_fonts=["condb", "cond"], sub_rgbs=[FIRE_DK, MUTE])
    t16 = W(16, "forty")
    t19q = W(19, "quarter")
    t20a, t20b = W(20, "twenty"), W(20, "forty")
    rack = add(ShareRack(x - 1600, x + 250, y + 380, tF, keys=[(t20a, F.SUZUKI_STAKE[1982])],
                         marks=[(F.JV["govt_wanted_foreign_pct"], F.F_WANT, t16, 2), (25.0, F.F_ASK, t19q, 1)],
                         ghost=(F.JV["option_to_pct"], t20b, F.F_OPTION)))
    add(kit.Txt(F.F_RACK, x - 1750, y - 300, 82, tF, rgb=INK, font="condb", align="left", track=0.04))
    t21 = W(21, "second")
    sx, sy = x + 920, y + 320
    add(_Stamp(sx, sy, t21, F.F_SIGNED))
    t22 = W(22, "car")
    sten(F.F_NEXT, x + 1830, y + 700, 104, tF, lit_t=t22, align="right", rgb=FIRE)
    add(Arrow((x + 1300, y + 590), (x + 1820, y + 590), E(22) - 0.05, dur=0.4, width=16, head=70, rgb=FIRE))
    hold(L(16) + 0.35, E(22) - 0.15, x, y)
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(22) + 0.1, strength=0.30))


class _Stamp(Item):
    """A rubber-stamp impression slammed on at t_in: a firebrick box with two lines (rows), rotated (shakes a little)."""
    z = 70

    def __init__(self, x, y, t_in, rows, rot=-5.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.rows, self.rot = x, y, rows, rot

    def bounds(self, res):
        import skia
        return skia.Rect.MakeXYWH(self.x - 700, self.y - 400, 1400, 800)

    def cues(self):
        return [("stamp", self.t_in, 0.6, {})]

    def shakes(self):
        return [(self.t_in + 0.03, 5, 0.25)]

    def texts_for_check(self, res, t=None):
        return [(self.rows[0], 110, "stencil", (self.x, self.y - 40)), (self.rows[1], 130, "stencil", (self.x, self.y + 120))]

    def draw(self, c, res, t):
        import skia
        from engine import ease_out_cubic, paint
        from items import draw_text
        u = ramp(t, self.t_in, 0.18)
        if u <= 0:
            return
        s = 1.25 - 0.25 * ease_out_cubic(u)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        R = skia.Rect.MakeLTRB(-430, -170, 430, 190)
        c.drawRect(R, paint(FIRE, 0.85 * u, stroke=18))
        c.drawRect(R.makeInset(30, 30), paint(FIRE, 0.6 * u, stroke=6))
        draw_text(c, res, self.rows[0], 0, -40, 110, "stencil", FIRE, 0.9 * u, 0.12, "center")
        draw_text(c, res, self.rows[1], 0, 120, 130, "stencil", FIRE, 0.9 * u, 0.04, "center")
        c.restore()
