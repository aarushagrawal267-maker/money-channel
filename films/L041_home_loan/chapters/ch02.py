"""Chapter II · THE TENURE TRADE (lines 27-38; row 2, y = 3,000, running LEFT; stations 2A..2F at x = 27,000 ... 0).

2A (27-28) ONE LOAN · THREE TENURES: three rows, each the unit tread (its WIDTH = the EMI, to scale) and a stair laid as a
           row of flights (12 treads = a year) in 30 empty flight slots; the stairs are set on "twenty" / "twenty-five" /
           "thirty" (240 / 300 / 360 EMIs, two-tone at their true shares); on line 28 the 25- and 30-year treads NARROW to
           scale as ₹40,261 and ₹38,446 land (a dashed sliver is what each no longer pays a month).
2B (29-30) INTEREST OVER THE WHOLE LOAN: three red-oxide columns rise on ONE rupee scale (chapter I's 1 lakh = 11 px) as
           ₹54.1 / ₹70.8 / ₹88.4 LAKH land; line 30 (chapter II's revealing move): the camera pushes in on the EMI treads
           (20 vs 30 years) and a sliver of tread lifts out (₹4,945 A MONTH LESS), then pulls back as the 30-year column's
           block above the 20-year line is bracketed: ₹34.3 LAKH MORE (the honest contrast: a sliver a month vs a tall block).
2C (31-33) 20 YEARS · THREE RATES: three treads at 8% / 8.5% / 9%, widths to scale; the 8% tread narrows on "forty-one"
           (₹41,822), the 9% tread widens on "forty-four" (₹44,986); line 33: the 8% row is edged green, 240 EMIs × ₹41,822 =
           ₹1.004 CRORE and MORE THAN ₹1 CRORE (COMPUTED; never "nearly").
2D (34-35) THE RBI'S CAP · LOAN-TO-VALUE: three floors of 20 terrazzo tiles (1 tile = 5% of a home's value); the bands fill
           on their words: UP TO ₹30 LAKH 90% ("thirty"), ABOVE ₹75 LAKH 75% ("seventy-five"), OVER ₹30 LAKH TO ₹75 LAKH 80%
           ("eighty", framed green); RBI · CREDIT FACILITIES DIRECTIONS · UPDATED 1 OCT 2026.
2E (36-37) the home behind a ₹50 lakh loan: P02 (housing under construction, CC0, credit beside it) and a floor of 20 tiles:
           16 white = LOAN · 80% ₹50 LAKH ("fifty"), the frame lights as HOME ≥ ₹62.5 LAKH lands ("sixty-two"), the bottom row
           edged green = OWN MONEY · 20% ≥ ₹12.5 LAKH ("twelve"); two dashed tiles outside the frame on "stamp": STAMP DUTY +
           REGISTRATION · PAID ON TOP · NOT IN THE HOME'S COST (RBI).
2F (38)    FLOATING RATE: the unit tread (two-tone, EMI 1) starts to rock on "stay" (it does not stay put), green arrows up
           and down; NEXT: III · WHO MOVES YOUR RATE and the green arrow out LEFT; the station sinks back.
No years in this chapter's voice; every loan figure is the ILLUSTRATION (₹50 LAKH · 8.5% unless stated), COMPUTED. Facts from
ctx.F only (the FILM BLOCK and the STAGE-2 BLOCK); every figure lands at once on its word ("?" before, never a value between).
"""
import kit
from engine import Print

from items import (ACC, BRASS_LT, FINK, FMUTE, INK, MUTE, Slip, Arrow, Bracket, FlightRow, InlayBar, Inlay, KeyTread, LitTxt, Ping,
                   Rule, TileGrid, TreadPiece, Veil, WobbleTread)

NOTE = (226, 220, 206)            # notes on the terrazzo: brighter than FMUTE so they read on the chips
LAKH_PX = 11.0                    # chapter I's rupee scale (1 lakh = 11 world px): 2B's interest columns use it too


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105

    def hold(t_a, t_b, x, y, z=Z, dz=0.012, light=None, strength=0.22, radius=None):
        """two keys (a slow drift in) that hold a station from t_a to t_b (even rows drift LEFT)"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x - 8, y + 4, zoom=z + dz, strength=strength, light=light, radius=radius)

    def inlay(text, x, y, size, t_in, lit_t=None, **k):
        return add(Inlay(text, x, y, size, t_in, lit_t=lit_t, **k))

    def txt(text, x, y, size, t_in, rgb=NOTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    def lit(text, x, y, size, t_in, lit_t, rgb=FINK, align="left", font="condb", **k):
        return add(LitTxt(text, x, y, size, t_in, lit_t, font=font, align=align, rgb=rgb, track=k.pop("track", 0.03), **k))

    def land(x, y, size, text, t, q_from=None, rgb=FINK, align="left", font="fig", **k):
        """a fact that lands at once on its word ("?" for each digit from q_from)"""
        return add(ctx.Land(x, y, size, 1.0, t, fmt=lambda v, s=text: s, align=align, rgb=rgb, font=font,
                            spin_from=q_from, **k))

    def vbracket(x, y0, y1, t, tick=-45, width=10, rgb=ACC):
        add(Rule((x + tick, y0), (x, y0), t, dur=0.2, width=width, rgb=rgb))
        add(Rule((x, y0), (x, y1), t + 0.1, dur=0.4, width=width, rgb=rgb))
        add(Rule((x, y1), (x + tick, y1), t + 0.45, dur=0.2, width=width, rgb=rgb))

    Q = (96, 92, 86)                                          # "?" placeholders on a light tread

    # ======================================================================== 2A · ONE LOAN, THREE TENURES (lines 27-28)
    x, y = ctx.st(2, 0)
    tA = L(27) - 0.8
    t27s, t27p = W(27, "Same"), W(27, "percent")
    t27y = [W(27, "twenty"), W(27, "twenty-five"), W(27, "thirty")]
    t28e = [W(28, "forty-three"), W(28, "forty", 1), W(28, "thirty-eight")]
    inlay(F.S2A_HEAD, x - 1830, y - 690, 104, tA, lit_t=t27s, ghost=True, align="left", font="head")
    inlay(F.S2A_NOTE, x - 1830, y - 605, 66, t27p - 0.3, lit_t=t27p, align="left", font="condb", rgb=NOTE, worn=False)
    RS = 1100.0 / F.TEN_EMI[20]                               # the tread scale of 2A: ₹43,391 = 1,100 px
    w20 = F.TEN_EMI[20] * RS
    X0, SX, PITCH, TH = x - 1830, x - 560, 79.0, 18.0
    FW20 = 64.0
    rows = [y - 360, y + 20, y + 400]
    for i, ten in enumerate(F.TENURES):
        ry = rows[i]
        wi = F.TEN_EMI[ten] * RS
        te = t28e[i]
        keys = [(tA, w20)] + ([(te, wi)] if i > 0 else [])
        add(KeyTread(X0, ry, 140, keys, tA, ref=(w20, te) if i > 0 else None, lit_t=te, unlit_t=te + 1.6))
        land(X0 + wi / 2, ry + 30, 84, F.S2A_EMI[i], te, q_from=tA, rgb=INK, align="center", spin_rgb=Q)
        land(X0, ry - 100, 76, F.S2A_YEARS[i], t27y[i], q_from=tA, rgb=FINK, font="condb")
        fwk = [(tA, FW20)] + ([(te, FW20 * F.TEN_EMI[ten] / F.TEN_EMI[20])] if i > 0 else [])
        row = add(FlightRow(SX, ry - 108, F.TEN_SHARES[ten], tA, pitch=PITCH, fw=fwk, th=TH, slots=30,
                            lay=(t27y[i], 0.45)))
        land(row.end_x(), ry - 128, 66, F.S2A_COUNT[i], t27y[i] + 0.45, rgb=FINK, font="condb", align="right")
    txt(F.UNIT_SHORT + " · " + F.TO_SCALE, x - 1830, y + 640, 66, t27y[0], rgb=NOTE)
    hold(L(27) + 0.45, E(27), x, y, light=(x, y))
    ctx.frame(L(28) + 0.3, x - 16, y + 6, zoom=Z + 0.006, light=(x - 900, y))
    ctx.frame(E(28) - 0.15, x - 26, y + 8, zoom=Z + 0.012, light=(x - 900, y + 300))

    # ======================================================================== 2B · INTEREST ON ONE SCALE; A SLIVER VS A BLOCK (29-30)
    x, y = ctx.st(2, 1)
    tB = L(29) - 0.8
    t29i = W(29, "interest")
    t29 = [W(29, "fifty-four"), W(29, "seventy"), W(29, "eighty-eight")]
    t30t, t30s, t30f = W(30, "Thirty"), W(30, "saves"), W(30, "four")
    t30c, t30x = W(30, "costs"), W(30, "thirty-four")
    inlay(F.S2B_HEAD, x - 1830, y - 690, 104, tB, lit_t=t29i, ghost=True, align="left", font="head")
    txt(F.S2B_NOTE, x - 1830, y - 610, 66, tB)
    txt(F.SCALE_NOTE, x - 1830, y - 540, 66, tB)
    BASE = y + 600
    XC, BW = [x - 1560, x - 1000, x - 440], 420
    hs = [F.GRID[(F.RATE, ten)]["interest"] / F.LAKH * LAKH_PX for ten in F.TENURES]
    for i in range(3):
        add(InlayBar(XC[i], BASE, BW, [dict(keys=[(t29[i] - 0.30, 0.0), (t29[i] + 0.12, hs[i])], kind="int")], tB))
        txt(F.S2A_YEARS[i], XC[i], BASE + 95, 76, tB, rgb=FINK, align="center")
        land(XC[i], BASE - hs[i] - 45, 96, F.S2B_INT[i], t29[i], align="center")
    # line 30, right: the EMI treads (20 vs 30 years) and the sliver a month that 30 years saves
    RS = 0.03                                                 # ₹1 = 0.03 px: ₹43,391 = 1,302 px
    w20, w30 = F.TEN_EMI[20] * RS, F.TEN_EMI[30] * RS
    TX = x + 420
    txt(F.S2B_LESS_NOTE, TX, y + 120, 66, tB)
    add(KeyTread(TX, y + 230, 110, [(tB, w20)], tB))
    add(KeyTread(TX, y + 380, 110, [(tB, w20), (t30s, w30)], tB, ref=(w20, t30s)))
    txt(F.S2A_YEARS[0], TX + 40, y + 252, 64, tB, rgb=INK)
    txt(F.S2A_YEARS[2], TX + 40, y + 402, 64, tB, rgb=INK)
    sl_x = TX + (w20 + w30) / 2
    add(TreadPiece([(t30s, sl_x, y + 380), (t30f + 0.35, sl_x, y + 545)], w20 - w30, 110, t30s, lit_t=t30f, dur=0.6))
    land(TX, y + 590, 96, F.S2B_LESS, t30f, q_from=tB, rgb=ACC)
    lit(F.S2B_LESS_SUB, TX + 400, y + 590, 76, t30f - 0.3, t30f, rgb=FINK)
    # the block: the 30-year column above the 20-year line, bracketed
    y20 = BASE - hs[0]
    add(Rule((XC[0] - BW / 2 - 40, y20), (XC[2] + BW / 2 + 40, y20), t30c - 0.2, dur=0.5, width=8, rgb=BRASS_LT,
             dash=(26, 18)))
    vbracket(XC[2] + BW / 2 + 70, BASE - hs[2], y20, t30x - 0.35)
    land(XC[2] + BW / 2 + 130, y - 200, 92, F.S2B_MORE, t30x, rgb=ACC)
    lit(F.S2B_MORE_SUB, XC[2] + BW / 2 + 130, y - 110, 66, t30x - 0.3, t30x, rgb=NOTE)
    hold(L(29) + 0.40, E(29), x, y, light=(x - 900, y))
    ctx.frame(t30f + 0.15, x + 1150, y + 260, zoom=1.6, strength=0.20, light=(x + 1100, y + 400))     # push in: the sliver
    ctx.frame(t30c - 0.15, x + 1144, y + 262, zoom=1.62, strength=0.20, light=(x + 1100, y + 400))
    ctx.frame(t30x + 0.35, x - 8, y + 4, zoom=Z, strength=0.22, light=(x - 300, y - 100))            # pull back: the block
    ctx.frame(E(30) - 0.15, x - 16, y + 6, zoom=Z + 0.006, strength=0.22, light=(x - 300, y - 100))

    # ======================================================================== 2C · 20 YEARS, THREE RATES (lines 31-33)
    x, y = ctx.st(2, 2)
    tC = L(31) - 0.8
    t31r, t31e, t31f = W(31, "rate"), W(31, "eight"), W(31, "forty-one")
    t32n, t32f = W(32, "nine"), W(32, "forty-four")
    t33e, t33o = W(33, "eight"), W(33, "one")
    inlay(F.S2C_HEAD, x - 1830, y - 690, 104, tC, lit_t=t31r, ghost=True, align="left", font="head")
    txt(F.S2C_NOTE, x - 1830, y - 605, 66, tC)
    RS = 0.06                                                 # ₹1 = 0.06 px: ₹43,391 = 2,603 px
    emis = [F.GRID[(r_, 20)]["emi"] for r_ in F.RATES_2C]
    w85 = emis[1] * RS
    TX = x - 1410
    rows = [y - 440, y - 190, y + 60]
    t_rate = [t31e, tC, t32n]
    t_emi = [t31f, tC, t32f]
    for i in range(3):
        wi = emis[i] * RS
        keys = [(tC, w85)] + ([(t_emi[i], wi)] if i != 1 else [])
        add(KeyTread(TX, rows[i], 160, keys, tC, ref=(w85, t_emi[i]) if i != 1 else None,
                     lit_t=t33e if i == 0 else t_emi[i] if i != 1 else None, unlit_t=None if i == 0 else t_emi[i] + 1.5))
        if i == 1:
            land(TX + wi / 2, rows[i] + 34, 96, F.S2C_EMI[i], tC, rgb=INK, align="center")
            land(x - 1830, rows[i] + 38, 104, F.S2C_RATES[i], tC, rgb=FINK)
        else:
            land(TX + wi / 2, rows[i] + 34, 96, F.S2C_EMI[i], t_emi[i], q_from=tC, rgb=INK, align="center", spin_rgb=Q)
            land(x - 1830, rows[i] + 38, 104, F.S2C_RATES[i], t_rate[i], q_from=tC, rgb=FINK)
    add(Rule((TX + w85, rows[0] - 130), (TX + w85, rows[2] + 130), t31f - 0.3, dur=0.5, width=6, rgb=BRASS_LT, dash=(20, 14)))
    add(Slip(x - 1830, y + 325, 2300, 200, tC, tC + 0.6, F.S2C_CARD[0], [F.S2C_CARD[1]], size=72, sub_size=68,
             sub_fonts=["condb"], sub_rgbs=[INK], title_rgb=INK, sfx=False))
    land(x - 1830, y + 540, 80, F.S2C_TOTAL, t33o, rgb=FINK, font="condb")
    land(x - 1830, y + 680, 104, F.S2C_OVER, t33o + 0.15, rgb=ACC, font="head")
    lit(F.S2C_OVER_SUB, x - 1830 + kit.text_width(doc.res(), F.S2C_OVER, 104, "head", 0.03) + 50, y + 680, 70, t33o,
        t33o + 0.2, rgb=NOTE)
    hold(L(31) + 0.45, E(31), x, y, light=(x - 300, y - 300))
    ctx.frame(L(32) + 0.3, x - 16, y + 6, zoom=Z + 0.006, light=(x - 300, y + 100))
    ctx.frame(L(33) + 0.3, x - 22, y + 8, zoom=Z + 0.009, light=(x - 600, y + 200))
    ctx.frame(E(33) - 0.15, x - 28, y + 10, zoom=Z + 0.012, light=(x - 600, y + 300))

    # ======================================================================== 2D · THE RBI'S CAP: LOAN-TO-VALUE (lines 34-35)
    x, y = ctx.st(2, 3)
    tD = L(34) - 0.8
    t34c, t34v = W(34, "caps"), W(34, "value")
    t35t, t35s, t35e = W(35, "thirty"), W(35, "seventy-five"), W(35, "eighty")
    inlay(F.S2D_HEAD, x - 1830, y - 690, 104, tD, lit_t=t34c, ghost=True, align="left", font="head")
    lit(F.S2D_SUB, x - 1830, y - 605, 70, tD, t34v, rgb=FINK)
    TILE, GAP = 160.0, 12.0
    gw, gh = 5 * (TILE + GAP) - GAP, 4 * (TILE + GAP) - GAP
    GX = [x - 1270, x, x + 1270]
    GY = y - 440
    t_band = [t35t, t35e, t35s]                               # band 2 (the ₹50 lakh band) fills last, on "eighty"
    for i in range(3):
        add(TileGrid(GX[i] - gw / 2, GY, 5, 4, TILE, tD, gap=GAP, fills=[(t_band[i], F.S2D_TILES[i])],
                     frame_t=t35e if i == 1 else None))
        land(GX[i], GY - 45, 104, F.S2D_CAPS[i], t_band[i], rgb=ACC if i == 1 else FINK, align="center")
        t_lbl = t35t if i == 0 else t35s
        l1, l2 = F.S2D_BANDS[i]
        land(GX[i], GY + gh + 100, 72, l1, t_lbl, rgb=FINK, font="condb", align="center")
        if l2:
            land(GX[i], GY + gh + 178, 72, l2, t_lbl, rgb=FINK, font="condb", align="center")
    lit(F.S2D_TILE, x - 1830, y + 525, 66, tD, t34v, rgb=NOTE)
    add(Ping(GX[1], GY + gh / 2, t35e, r=300, rings=1))
    txt(F.S2D_SRC, x - 1830, y + 600, 66, t35t - 0.1)
    txt(F.S2D_SRC2, x - 1830, y + 672, 66, t35t)
    hold(L(34) + 0.45, E(34), x, y, light=(x, y - 200))
    ctx.frame(L(35) + 0.3, x - 16, y + 6, zoom=Z + 0.006, light=(x, y))
    ctx.frame(E(35) - 0.15, x - 24, y + 8, zoom=Z + 0.012, light=(x, y))

    # ======================================================================== 2E · THE HOME BEHIND A ₹50 LAKH LOAN (lines 36-37)
    x, y = ctx.st(2, 4)
    tE = L(36) - 0.8
    t36f, t36s = W(36, "fifty"), W(36, "sixty-two")
    t37t, t37s = W(37, "twelve"), W(37, "stamp")
    add(Print("P02", x - 1160, y - 255, 1300, rot=-0.8, t_in=tE, pin=False, sfx=False))
    txt(F.S2E_PHOTO[0], x - 1810, y + 215, 64, tE, rgb=NOTE)
    txt(F.S2E_PHOTO[1], x - 1810, y + 290, 64, tE, rgb=NOTE)
    TILE, GAP = 140.0, 12.0
    GX0, GY0 = x - 250, y - 560
    g = add(TileGrid(GX0, GY0, 4, 5, TILE, tE, gap=GAP, fills=[(t36f, 16)], frame_t=t36s, own_t=t37t, extra=(t37s, 2),
                     extra_below=True))
    gw, gh = g.W(), g.H()
    land(GX0, GY0 - 70, 96, F.S2E_HOME, t36s, q_from=tE, rgb=FINK, font="head")
    LX = GX0 + gw + 110
    vbracket(GX0 + gw + 45, GY0, GY0 + 4 * (TILE + GAP) - GAP, t36f - 0.1, tick=-35, rgb=FINK, width=8)
    land(LX, GY0 + 150, 76, F.S2E_LOAN[0], t36f, rgb=FINK, font="condb")
    land(LX, GY0 + 285, 110, F.S2E_LOAN[1], t36f, rgb=FINK)
    vbracket(GX0 + gw + 45, GY0 + 4 * (TILE + GAP), GY0 + gh, t37t - 0.1, tick=-35, width=8)
    land(LX, GY0 + 4 * (TILE + GAP) + 10, 76, F.S2E_OWN[0], t37t, rgb=FINK, font="condb")
    land(LX, GY0 + 4 * (TILE + GAP) + 135, 104, F.S2E_OWN[1], t37t, q_from=t36s, rgb=ACC)
    ex = g.extra_rect(1)
    land(ex.right() + 60, ex.centerY() - 10, 76, F.S2E_STAMP, t37s, rgb=FINK, font="condb")
    land(ex.right() + 60, ex.centerY() + 70, 66, F.S2E_STAMP2, t37s + 0.2, rgb=NOTE, font="condb")
    land(x - 1810, y + 450, 66, F.S2E_CALC, t36s + 0.2, rgb=NOTE, font="condb")
    txt(F.S2D_SRC, x - 1810, y + 525, 66, t36s + 0.2)
    hold(L(36) + 0.45, E(36), x, y, light=(x + 300, y - 200))
    ctx.frame(L(37) + 0.3, x - 16, y + 6, zoom=Z + 0.006, light=(x + 400, y))
    ctx.frame(E(37) - 0.15, x - 24, y + 8, zoom=Z + 0.012, light=(x + 300, y + 200))

    # ======================================================================== 2F · FLOATING: THE TREAD THAT WON'T STAY PUT (line 38)
    x, y = ctx.st(2, 5)
    tF = L(38) - 0.8
    t38f, t38s, t38w = W(38, "floating"), W(38, "stay"), W(38, "who")
    inlay(F.S2F_HEAD, x - 1830, y - 690, 110, tF, lit_t=t38f, ghost=True, align="left", font="head")
    add(WobbleTread(x + 160, y - 150, 2780, 320, tF, F.FIRST_EMI_INTEREST_SHARE, t38s - 0.15, amp=1.5, freq=0.85,
                    fill_t=tF - 3.0, dur=0.5, lit_t=t38f, sfx=False))
    land(x - 1830, y - 110, 120, F.S2F_RATE, tF, rgb=FINK)
    txt(F.ILLUSTRATION, x - 1830, y - 10, 64, tF)
    for (y0_, y1_) in ((y - 360, y - 600), (y + 60, y + 300)):
        add(Arrow((x + 1700, y0_), (x + 1700, y1_), t38s, dur=0.4, width=14, head=56, rgb=ACC))
    lit(F.S2F_UPDOWN, x + 1830, y + 410, 72, tF, t38s, rgb=FINK, align="right")
    txt(F.UNIT_SHORT, x - 1220, y + 250, 68, tF)
    txt(F.ASSUME_A, x - 1220, y + 335, 68, tF)
    inlay(F.S2F_NEXT, x - 1220, y + 645, 76, t38w - 0.3, lit_t=t38w, ghost=True, align="left", font="condb", rgb=FINK)
    add(Arrow((x - 1260, y + 620), (x - 1820, y + 620), t38w + 0.25, dur=0.4, width=14, head=60, rgb=ACC))
    ctx.frame(L(38) + 0.45, x, y, zoom=Z, light=(x, y - 200))
    ctx.frame(E(38) - 0.15, x - 12, y + 6, zoom=Z + 0.012, light=(x - 300, y))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(38) + 0.1, strength=0.30))
    # the U board: scene.py chalks the payoff at E + 0.30 over 0.55 s a line (the last line ends at E + 1.15, after the camera has
    # begun to leave at E + 1.10). Chalk it earlier and faster so the whole board is written as the camera lands (E + 0.50) and
    # reads for about a second (E + 0.5 .. E + 1.45); its flash strikes as the camera arrives.
    ctx.marks[2].t_in, ctx.marks[2].dur = E(38) - 0.20, 0.40
    ctx.marks[2].tack.t_in = E(38) + 0.55
