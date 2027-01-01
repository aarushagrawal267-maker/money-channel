"""Finale  (the turn onto U6 after line 91, the lift-off, lines 92-94, then the end-screen hold to the last frame, 7:32.6).

Chapter 6 ends on station 6F at E(91) - 0.15 with its rose arrow pointing left along the row. From there (LAYOUT's finale;
L033-L043's method):
    the turn       the camera follows row 6 left to U6 (x -5,400, the end of the row). U6's payoff (the STAGE-4 override: CLOSED
                   · VI · WHAT CHEAP COSTS / CHEAPER RIVALS · A US WRITE-DOWN · A WITHDRAWN DEMERGER / ANSWER D: NOT SIMPLY) is
                   painted early (from E(91) - 1.60, off frame, as U1-U5), so the whole board is written as the camera lands
                   (E + 0.50) and reads for about a second (held to E + 1.35, zoom 0.62-0.63; line 91's gap is 3.0 s)
    the lift-off   from E + 1.35 to L(92) - 0.45 (1.2 s): ONE zoom about a fixed point (log zoom, smoothstep) out to the WHOLE
                   SALT WORKS, small, at the bottom left of the end framing; every station's small type fades as it begins (far
                   away it would be specks; the U payoffs too; U6's stays to t_go + 0.7); the stations' veils lift, so the six
                   pan rows read evenly as one story, top to bottom
    the end screen from L(92) - 0.4 (meta.json end_screen.start, 436.58 s) NOTHING enters the right 40 % of the frame (the plain
                   dry earth beyond the works): YouTube puts its end-screen elements there. The frame-fixed honesty line
                   (ctx.disclaimer) is off from the finale's start; the closing rows carry the honesty lines
    the sheet      a white enamel tin sheet laid above the works (x 96-1,036 px, y 56-584 px at 1080p): three parts
    line 92        "Fifty-seven years after that first kilo, a mass-market kilo was reported at ₹93.": 1A's two troughs come back
                   BIG on 1A's own axis (₹0-14, nominal 1969 rupees, one linear scale): ₹3 (NIRMA'S SITE · OUTLOOK, 2017) and
                   ₹3.50 (OUTLOOK, 1997 · BUSINESS TODAY) BY SOURCE on "first", ₹13 (CHEAPEST BRAND · 1969) on "kilo"; beside
                   them, on its OWN plate (never on the 1969 axis), a plain white pouch and ₹93 on "ninety-three": WHEEL 1 KG MRP
                   · AS REPORTED 10 NOV 2026 · 2026 RUPEES · NOT ADJUSTED · NOT THE SAME PRODUCT OR PACK · 1B's callback with its
                   subject and direction: 1969'S KILO ≈ 2× THIS / IN REAL TERMS · COMPUTED (two rows)
    line 93        "And soda ash, the powder's own ingredient, outsold the powder.": the kraft powder heap grows on "powder's"
                   (SOAPS + DETERGENTS ₹1,846 CR lands), the white soda ash heap grows past it on "outsold" (SODA ASH ₹2,520 CR
                   lands; areas to scale: r ∝ √value) · STANDALONE · FY2025-26 · ANNUAL REPORT, 28 MAY 2026
    line 94        "Cheap was never only a price. It was a cost, kept low.": no new figure
    from E(92) + 0.2  the closing rows right of the works, left of 54 %, at 60-70 % of the height: FOR EDUCATION ONLY / NOT
                   FINANCIAL ADVICE / EVERY FIGURE / DATED AND SOURCED (not words of 92-94)
    the hold       to the end: a slow 1.2 % push-in; fade-out 0 (a light look)
CARE: no swell, no "the end" card, no person, no logo, nothing anthemic; every figure dated and sourced.
Key figures 56 px caps at 1080p; every other text at least 20 px caps (asserted). The sound of the whole film lives at the end of
this file (_sound).
"""
import json
import math
import pathlib

import kit
from kit import Txt

import items as IT
from items import ACC, ACC_LT, INK, MUTE, Pack, Rule, Scaled, TinPlate, TintHeap, Trough

LIGHT = INK
Q_RGB = (150, 142, 134)
WHITE_P = (252, 252, 250)
KRAFT_P = (214, 176, 118)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e91 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the end framing is reached here
    t_end = L(ctx.FINALE[0]) - 0.4                                    # the end screen starts (meta.json end_screen.start)
    meta = json.loads((pathlib.Path(__file__).resolve().parents[1] / "meta.json").read_text())
    assert abs(meta["end_screen"]["start"] - t_end) < 0.01, (meta["end_screen"]["start"], t_end)
    assert abs(meta["end_screen"]["end"] - film.duration) < 0.01
    assert ctx.disclaimer.t_out == ctx.t_final and ctx.t_final + 0.6 < t_end   # the frame-fixed line is gone before the end screen

    ctx.board.legend = ()
    # ---------------------------------------------------------------- U6: painted early (off frame), so it reads as the camera lands
    ctx.marks[6].t_in = e91 - 1.60
    ctx.marks[6].tack.t_in = e91 + 0.42
    # ---------------------------------------------------------------- the turn onto U6 (as in every turn)
    ux, uy = ctx.ulabel(6)
    lift = 0.10 * 2160 / 0.62
    c0 = (ux, uy - 80 + lift)
    t_h0 = e91 + 0.50
    film.cam(t_h0, c0[0] + 60, c0[1], 0.62, 0.0)
    film.focus(t_h0, ux, uy - 80, 3600, 0.16)
    z0 = 0.63
    t_go = e91 + 1.35
    film.cam(t_go, c0[0], c0[1], z0, 0.0)
    film.focus(t_go, ux, uy - 80, 3600, 0.16)
    assert ctx.marks[6].t_in + 0.35 * 2 + 0.45 + 0.4 <= e91 + 0.01 and t_land - t_go > 1.1, (t_go, t_land)   # (ucheck44: off frame)

    # ---------------------------------------------------------------- the end framing: the whole works small at the bottom left
    B_L, B_T, B_R, B_B = ctx.BOARD
    WX0, WX1 = 100.0, 500.0                                           # the works' box at 1080p (x), its centre y
    z1 = (WX1 - WX0) / (0.5 * (B_R - B_L))
    GX, GY = (WX0 + WX1) / 2 / 1920.0, 707.5 / 1080.0
    c1 = (ctx.B_CX + (0.5 - GX) * kit.FW / z1, ctx.B_CY + (0.5 - GY) * 2160.0 / z1)
    # ---------------------------------------------------------------- the lift-off: one zoom about a fixed point
    q = ((c0[0] * z0 - c1[0] * z1) / (z0 - z1), (c0[1] * z0 - c1[1] * z1) / (z0 - z1))    # stays put on screen
    steps = 16
    for k in range(1, steps + 1):
        u = k / steps
        e = u * u * (3 - 2 * u)
        z = math.exp(math.log(z0) + (math.log(z1) - math.log(z0)) * e)
        cx_, cy_ = q[0] + (c0[0] - q[0]) * z0 / z, q[1] + (c0[1] - q[1]) * z0 / z
        t = t_go + (t_land - t_go) * u
        film.cam(t, cx_, cy_, z, 0.0)
        film.focus(t, ux + (ctx.B_CX - ux) * e, uy + (ctx.B_CY - uy) * e, 3600 + (80000 - 3600) * e, 0.16 - 0.14 * e)
    assert abs(cx_ - c1[0]) < 1 and abs(cy_ - c1[1]) < 1
    z2 = z1 * 1.006                                                   # a slow 0.6 % push-in to the end
    film.cam(film.duration, ctx.B_CX + (0.5 - GX) * kit.FW / z2, ctx.B_CY + (0.5 - GY) * 2160.0 / z2, z2, 0.0)
    film.focus(film.duration, ctx.B_CX, ctx.B_CY, 80000, 0.02)

    def sx(x, z=z2):                                                  # world -> screen fraction in the end framing
        return GX + (x - ctx.B_CX) * z / kit.FW

    def sy(y, z=z2):
        return GY + (y - ctx.B_CY) * z / 2160.0

    def wx(px_):                                                      # 1080p px (x) -> world, in the end framing
        return ctx.B_CX + (px_ / 1920.0 - GX) * kit.FW / z2

    def wy(px_):
        return ctx.B_CY + (px_ / 1080.0 - GY) * 2160.0 / z2

    lw = 1.0 / (0.5 * z2)                                             # world px for 1 px at 1080p

    # every station's small type fades as the camera lifts off (far away it would be 1-3 px specks): the stations keep their
    # objects (troughs, heaps, pans, plates, pouches), the J numerals; the U payoffs are type too. The veils lift.
    t_fade = t_go + 0.25
    nfade = nwrap = nveil = 0
    for it in list(film.items):
        if (it is ctx.board or it is ctx.band or it is ctx.disclaimer or it.t_in > t_go
                or isinstance(it, (IT.NumeralLit, IT.Flash, IT.NoonLight))):
            continue
        if isinstance(it, IT.Veil):
            if it.t_out is None or it.t_out > t_go:
                it.t_out = t_go
                nveil += 1
        elif isinstance(it, (kit.Txt, kit.Num)):
            if it.t_out is None or it.t_out > t_fade:
                it.t_out = t_fade
                nfade += 1
        elif getattr(it, "type_out", None) is None and (it.t_out is None or it.t_out > t_fade):
            IT.type_fade(it, t_fade if it is not ctx.marks[6] else t_go + 0.7)
            nwrap += 1
    assert nfade >= 200 and nwrap >= 200 and nveil >= 6, (nfade, nwrap, nveil)

    res = doc.res()
    CAP = dict(fig=0.688, head=0.688, condb=0.607)
    capw = lambda px_, font: px_ / (CAP[font] * 0.5 * z2)             # noqa: E731  world size for a cap height in px at 1080p
    pxw = lambda s, size, font, tr=0.03: kit.text_width(res, s, size, font, tr) / lw   # noqa: E731  its width in px
    t92f, t92k, t92m, t92n = W(92, "first"), W(92, "kilo"), W(92, "mass-market"), W(92, "ninety-three")
    t93s, t93p, t93o = W(93, "soda"), W(93, "powder"), W(93, "outsold")
    t_lay = t_land - 0.35                                             # the sheet fades in as the camera arrives
    S_FIG, S_LAB, S_HEAD = capw(56.0, "fig"), capw(20.25, "condb"), capw(20.25, "head")
    boxes = []

    def T(s, x, y, size, t_in, rgb=MUTE, font="condb", align="left", **k):
        """a world Txt placed in px (x, y = baseline) in the end framing; its box is kept for the gap check"""
        film.add(Txt(s, wx(x), wy(y), size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), z=96, **k))
        w = pxw(s, size, font)
        cap = size * CAP[font] * 0.5 * z2
        x0 = x if align == "left" else x - w if align == "right" else x - w / 2
        boxes.append((s, x0, y - cap, x0 + w, y))
        return w

    def LAND(s, x, y, t, rgb=INK, align="left", size=None, font="fig"):
        size = size or S_FIG
        film.add(ctx.Land(wx(x), wy(y), size, 1.0, t, fmt=lambda v, s_=s: s_, align=align, rgb=rgb, font=font,
                          spin_from=t_lay + 0.3, spin_rgb=Q_RGB, z=96))
        w = pxw(s, size, font)
        cap = size * CAP[font] * 0.5 * z2
        x0 = x if align == "left" else x - w if align == "right" else x - w / 2
        boxes.append((s, x0, y - cap, x0 + w, y))
        return w

    # ---------------------------------------------------------------- the tin sheet (local units: 1 local = 0.455 px, a station's)
    SX0, SX1, SY0, SY1 = 96.0, 1036.0, 66.0, 614.0
    k_st = 0.455
    sheet = TinPlate(0.0, 0.0, (SX1 - SX0) / k_st, (SY1 - SY0) / k_st, t_lay, [], sfx=False)
    film.add(Scaled(sheet, 0.0, 0.0, wx((SX0 + SX1) / 2), wy((SY0 + SY1) / 2), k_st * lw, z=90))
    # a painted divider between the kilos (left) and the ₹93 / heaps column (right); one between ₹93 and the heaps
    DVX = 536.0
    film.add(Rule((wx(DVX), wy(SY0 + 24)), (wx(DVX), wy(SY1 - 24)), t_lay, dur=0.01, width=3.0 * lw, rgb=(176, 168, 156),
                  dash=(14 * lw, 10 * lw), z=91))
    film.add(Rule((wx(DVX + 16), wy(340)), (wx(SX1 - 18), wy(340)), t_lay, dur=0.01, width=3.0 * lw, rgb=(176, 168, 156),
                  dash=(14 * lw, 10 * lw), z=91))

    # ---------------------------------------------------------------- K: 1A's two troughs on 1A's own axis (₹0-14, one scale)
    T(F.S7_KILO_HEAD, 116, 102, S_LAB, t_lay, rgb=MUTE)
    SPX, BASE, TOP14 = 166.0, 558.0, 134.0
    ppu_px = (BASE - TOP14) / F.A_AXIS_MAX
    film.add(Rule((wx(SPX), wy(BASE + 4)), (wx(SPX), wy(TOP14 - 4)), t_lay, dur=0.01, width=4.0 * lw, rgb=MUTE, z=91))
    for v, s_ in F.S7_AXIS:
        yy = BASE - v * ppu_px
        film.add(Rule((wx(SPX - 2), wy(yy)), (wx(SPX + 6), wy(yy)), t_lay, dur=0.01, width=3.0 * lw, rgb=MUTE, z=91))
        T(s_, SPX - 10, yy + 7, S_LAB, t_lay, rgb=MUTE, align="right")
    TW_L = 300.0                                                       # a trough's local width (as 1A's)
    XA, XB, TW_PX = 200.0, 248.0, 40.0
    s_tr = TW_PX / TW_L
    ppu_l = ppu_px / s_tr                                              # local px per ₹
    lo, hi, ch = F.LAUNCH_LOW, F.LAUNCH_HIGH, F.CHEAPEST_BRAND_RS_PER_KG
    trA = Trough(0.0, 0.0, TW_L, ppu_l, ch, t_lay, fill=[(t_lay, 0.0), (t92k - 0.35, 0.0), (t92k + 0.05, ch)], inner=ch)
    trB = Trough(0.0, 0.0, TW_L, ppu_l, hi, t_lay, fill=[(t_lay, 0.0), (t92f - 0.35, 0.0), (t92f + 0.0, lo), (t92f + 0.15, lo),
                                                         (t92f + 0.40, hi)], inner=hi, lit=(t92f + 0.3, ACC_LT))
    film.add(Scaled(trA, 0.0, 0.0, wx(XA), wy(BASE), s_tr * lw, z=92))
    film.add(Scaled(trB, 0.0, 0.0, wx(XB), wy(BASE), s_tr * lw, z=92))
    y3, y35, y13 = BASE - lo * ppu_px, BASE - hi * ppu_px, BASE - ch * ppu_px
    film.add(Rule((wx(XB + TW_PX / 2 + 2), wy(y3)), (wx(XB + TW_PX / 2 + 8), wy(y3)), t92f, dur=0.1, width=3.0 * lw, rgb=INK, z=93))
    LX = 286.0
    # ₹13 at its trough's top (right of the ₹3.50 trough's empty space: that trough is only as long as its fill)
    LAND(F.S7_CHEAP[0], LX, y13 + 40, t92k + 0.05)
    T(F.S7_CHEAP[1].split(" ")[0], LX, y13 + 74, S_LAB, t92k + 0.2, rgb=INK)
    T(F.S7_CHEAP[1].split(" ")[1] + " · " + F.S7_CHEAP[2], LX, y13 + 102, S_LAB, t92k + 0.2)
    film.add(Rule((wx(XA + TW_PX / 2 + 8), wy(y13)), (wx(LX - 10), wy(y13 + 10)), t92k + 0.1, dur=0.2, width=2.5 * lw, rgb=MUTE, z=93))
    # ₹3.50 (rose) and ₹3, BY SOURCE, each with its two sources
    y_hi = 372.0
    LAND(F.S7_HI[0], LX, y_hi, t92f + 0.25, rgb=ACC)
    T(F.S7_HI[1], LX, y_hi + 32, S_LAB, t92f + 0.35, rgb=INK)
    T(F.S7_HI[2], LX, y_hi + 60, S_LAB, t92f + 0.35)
    film.add(Rule((wx(XB + TW_PX / 2 + 6), wy(y35 - 2)), (wx(LX - 8), wy(y_hi - 20)), t92f + 0.3, dur=0.2, width=2.5 * lw, rgb=ACC,
                  z=93))
    y_lo = y3 + 52
    LAND(F.S7_LO[0], LX, y_lo, t92f + 0.05)
    lo_src = F.S7_LO[1].replace("NIRMA'S OWN SITE", "NIRMA'S SITE")
    T(lo_src, LX, y_lo + 32, S_LAB, t92f + 0.2, rgb=INK)
    T(F.S7_LO[2], LX, y_lo + 60, S_LAB, t92f + 0.2)

    # ---------------------------------------------------------------- P: the ₹93 kilo on its OWN plate (2026 rupees, not adjusted)
    PX0 = DVX + 14
    pk = Pack(0.0, 0.0, 330.0, 300.0, t92m - 0.15, kind="white", drop_in=True)
    s_pk = 86.0 / 330.0
    film.add(Scaled(pk, 0.0, 0.0, wx(PX0 + 44), wy(144), s_pk * lw, z=92))
    LAND(F.S7_NOW[0], PX0 + 104, 160, t92n + 0.05, rgb=ACC)
    T(F.S7_NOW[1], PX0 + 104 + pxw(F.S7_NOW[0], S_FIG, "fig") + 16, 160, S_LAB, t92n + 0.2, rgb=INK)
    T(F.S7_NOW[2], PX0, 206, S_LAB, t92n + 0.2, rgb=INK)
    T(F.S7_NOW[3], PX0, 236, S_LAB, t92n + 0.3, rgb=INK)
    T(F.S7_NOW[4], PX0, 266, S_LAB, t92n + 0.35)
    T(F.S7_REAL[0], PX0, 296, S_LAB, t92n + 0.45, rgb=ACC)              # (review) the subject and direction on screen:
    T(F.S7_REAL[1], PX0, 326, S_LAB, t92n + 0.45, rgb=ACC)              # 1969's kilo ≈ 2× this one, in real terms

    # ---------------------------------------------------------------- H: the soda ash heap outgrows the powder heap (areas to scale)
    rs_ = 175.0
    rp_ = rs_ * (F.FY26["soaps_detergents"] / F.FY26["soda_ash"]) ** 0.5
    s_hp = 46.0 / rs_                                                  # the soda ash heap 46 px in radius at 1080p
    HXc = PX0 + 50
    hy1, hy2 = 414.0, 512.0
    film.add(Scaled(TintHeap(0.0, 0.0, rs_, t93o - 0.3, grow_t=t93o - 0.05, dur=0.7, rgb=WHITE_P, lit=t93o + 0.7), 0.0, 0.0,
                    wx(HXc), wy(hy1), s_hp * lw, z=92))
    film.add(Scaled(TintHeap(0.0, 0.0, rp_, t_lay, grow_t=t93p - 0.1, dur=0.45, rgb=KRAFT_P), 0.0, 0.0, wx(HXc), wy(hy2),
                    s_hp * lw, z=92))
    HLX = HXc + 58
    T(F.S7_SODA[0], HLX, 370, S_HEAD, t93s, rgb=ACC, font="head")
    LAND(F.S7_SODA[1], HLX, 434, t93o + 0.05, rgb=ACC)
    T("> " + F.S7_SD[0], HLX, 470, S_HEAD, t93p, rgb=INK, font="head")
    LAND(F.S7_SD[1], HLX, 534, t93p + 0.05)
    T(F.S7_HEAP_SRC[0], PX0, 576, S_LAB, t93p + 0.2, rgb=INK)
    T(F.S7_HEAP_SRC[1], PX0, 604, S_LAB, t93p + 0.2)

    # ---------------------------------------------------------------- the closing rows right of the works (from E(92) + 0.2)
    t_close = E(ctx.FINALE[0]) + 0.2
    CRX = 534.0
    ys = (680.0, 714.0, 748.0, 782.0)
    sizes = (capw(24.0, "condb"), capw(24.0, "condb"), capw(22.0, "condb"), capw(22.0, "condb"))
    for k, (row, y_, sz) in enumerate(zip(F.S7_END, ys, sizes)):
        T(row, CRX, y_, sz, t_close + 0.12 * k, rgb=INK if k < 2 else MUTE, track=0.04 if k < 2 else 0.03)

    # ---------------------------------------------------------------- the checks: everything left of 54 %, the gaps, the caps
    X_END = 0.54
    for (s_, x0, y0, x1, y1) in boxes:
        assert x1 < DVX - 8 or x0 > DVX + 8 or y0 > SY1, (s_, x0, x1)
    for (s_, x0, y0, x1, y1) in boxes:
        assert x1 <= X_END * 1920 - 4 and x0 >= 0.05 * 1920 - 1 and y0 >= 0.07 * 1080 and y1 <= 0.74 * 1080, (s_, x0, x1, y0, y1)
        assert sx(wx(x1), z1) < X_END, s_

    def _gap(a, b):
        return math.hypot(max(0.0, max(a[1], b[1]) - min(a[3], b[3])), max(0.0, max(a[2], b[2]) - min(a[4], b[4])))
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            g = _gap(boxes[i], boxes[j])
            assert g >= 6, (boxes[i][0], boxes[j][0], g)
    assert sx(B_R) < X_END and sx(B_L) > 0.05 and sy(B_B) < 0.74 and sy(B_T) > SY1 / 1080 + 0.002, (sx(B_R), sy(B_T))
    assert sx(B_R, z1) < X_END and sy(B_B, z1) < 0.74
    caps = dict(fig=S_FIG * 0.688 * 0.5 * z2, lab=S_LAB * 0.607 * 0.5 * z2, head=S_HEAD * 0.688 * 0.5 * z2, zoom=(z1, z2))
    assert caps["fig"] > 55 and caps["lab"] * z1 / z2 >= 20.0 and caps["head"] * z1 / z2 >= 20.0, caps
    ctx.t_close = t_close
    ctx.finale_times = dict(t_go=t_go, t_land=t_land, t_close=t_close, caps=caps, works=(WX0, WX1, GY * 1080), boxes=boxes)
    snd = globals().get("_sound")
    if snd:                                   # deferred: built only when the cue list is asked for (render.py --cues)
        _all = type(film).all_cues

        def all_cues(_f=film):
            if not getattr(_f, "_l044_sound", False):
                snd(_f, ctx, t_go, t_land)
                _f._l044_sound = True
            return _all(_f)
        film.all_cues = all_cues


# ---------------------------------------------------------------- the sound of the salt works at noon
# item class -> {its cue kind: (our kind, gain)}; a kind not listed is dropped (None = silent on purpose). make_sfx.py
# synthesises the kinds: a Gujarat salt works at hot noon, restrained (no cash register, no coins, no siren, no voices with
# words, no crowd chatter, no ticker beeps).
VOICE = {
    "Trough": {"pour": ("pour", 0.05)}, "Scaled": {"pour": ("pour", 0.045)}, "TintHeap": {"pour": ("sift", 0.05)},
    "PowderHeap": {"pour": ("sift", 0.05)}, "PanGrid": {"pour": ("lap", 0.05), "paint": ("rake", 0.045)},
    "PanBeds": {"pour": ("lap", 0.05)},
    "TinPlate": {"paint": ("brush", 0.05)}, "DropPlate": {"plate": ("plate", 0.07), "paint": ("brush", 0.045)},
    "PayoffBoard": {"paint": ("brush", 0.05)}, "NumeralLit": {"paint": ("brush", 0.05)}, "TickMark": {"paint": ("brush", 0.06)},
    "FileFolder": {"paint": ("paper", 0.045)}, "FileFolderLand": {"paint": ("paper", 0.045)}, "CoastMap": {"paint": ("brush", 0.04)},
    "StakeRing": {"paint": ("brush", 0.05)}, "Stencil": {"spray": ("spray", 0.05)}, "StampMark": {"stamp": ("stamp", 0.08)},
    "Flash": {"stamp": None}, "RecCard": {"pencil": ("marker", 0.045)}, "CaseCard": {"pencil": ("marker", 0.045),
                                                                                    "paper": ("paper", 0.055)},
    "Slips": {"paper": ("paper", 0.05)}, "Copies": {"tick": ("tick", 0.045)}, "ShopCounter": {"tick": ("tick", 0.045)},
    "CementBags": {"plate": ("bag", 0.06)}, "MixingPan": {"scrape": ("paddle", 0.06)}, "SprayTower": {"hiss": ("hiss", 0.04),
                                                                                                    "paint": ("brush", 0.04)},
    "CostStack": {"slide": ("slide", 0.05)}, "PlantSplit": {"slide": ("slide", 0.045)},
}
TEXTURES = ("works", "air", "pump", "kite", "lapbed")
DURS = {"pour": 0.8, "sift": 0.6, "lap": 0.9}
HITS = ("plate", "stamp", "tick", "paper", "bag", "paddle", "slide", "rake")
STAMPS_KEPT = 2                                   # "a rubber stamp once or twice": the two stamps kept (below), the rest silent


def _sound(film, ctx, t_go, t_land):
    """The whole film's effects, restrained and of the salt works at noon: the items' own cues re-voiced by the item that makes
    them (make_sfx.py synthesises the kinds), plus, placed here: the works at noon under everything (wind over the pans, a far
    faint lap of brine only in the pauses between words; 12 s segments, so the word guard can turn one down), a very soft air
    movement under the camera glides, the diesel brine pump's slow thump at each turn (the camera crosses the footbridge beside
    the pump), the air of the lift-off and, once, a far kite's call (in line 91's 3 s gap, as the camera lifts off over the whole
    works); the first line is the voice alone (the bed fades in as it ends); no hits in the end screen. Restraint (L036-L043's
    rules): one of a kind per gap, hits nudged into the gaps between words, no small hit on a line's first word; only two rubber
    stamps in the whole film; the voice always wins (make_sfx.py's guard turns down anything still under a word). Builds the final
    cue list (film.sfx) and turns the automatic cues off, so render.py --cues writes it."""
    L, E, W = ctx.L, ctx.E, ctx.W
    n_lines = ctx.FINALE[1]
    speech = [(L(i) - 0.12, E(i)) for i in range(1, n_lines + 1)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    out = []
    ctx.unvoiced = {}
    # the two stamps kept: 2D's A COURT-UPHELD EXEMPTION (line 32) and 6E's WITHDRAWN (line 85)
    keep_stamp = (W(32, "upheld") - 0.05, W(85, "withdrew") - 0.05)
    for it in film.items:
        if not it.sfx:
            continue
        name = type(it).__name__
        table = VOICE.get(name, {})
        cues = [c for c in it.cues() if c[1] is not None and 0 <= c[1] <= film.duration and c[1] >= it.t_in - 0.05]
        for kind, t, gain, kw in cues:
            if t < E(1) - 0.2 or t > t_land:                          # the hook: the voice alone; the end screen: no hits
                continue
            if kind not in table:
                ctx.unvoiced[(name, kind)] = ctx.unvoiced.get((name, kind), 0) + 1
                continue
            v = table[kind]
            if v is None:
                continue
            if v[0] == "stamp" and not any(abs(t - k_) < 0.1 for k_ in keep_stamp):
                continue
            c = {"type": v[0], "t": round(t, 3), "gain": round(v[1], 4)}
            if v[0] in DURS:
                c["dur"] = round(min(1.5, max(0.3, float(kw.get("dur", DURS[v[0]])))), 3) if "dur" in kw else DURS[v[0]]
            out.append(c)
    # the camera glides between stations: a very soft air movement (not in the turns: the pump; not the lift-off)
    turns = [(E(ctx.LINES[ch][1]), L(ctx.LINES[ch + 1][0])) for ch in range(1, 6)]
    whoosh = [c for c in type(film).all_cues(film) if c["type"] == "whoosh"] if film.auto_whoosh else []
    for c in whoosh:
        t = c["t"]
        if t_go - 0.3 < t < t_land + 0.5 or t < E(1) or any(a_ - 0.2 < t < b_ for a_, b_ in turns):
            continue
        out.append({"type": "air", "t": round(t, 3), "gain": 0.03, "dur": 0.9})
    # restrained: never two of a kind within its gap, never two hits within 0.12 s
    out.sort(key=lambda c: (c["t"], 0 if c["type"] in HITS else 1))
    kept, last, last_any = [], {}, -9.0
    for c in out:
        k = c["type"]
        gap = (0.6 if k in ("plate", "paper", "stamp", "bag", "paddle", "slide") else 2.0 if k in ("brush", "marker")
               else 0.5 if k in ("tick", "rake") else 0.25)                  # a brush of paint at most every 2 s: not on every hit
        if k in last and c["t"] - last[k] < gap:
            continue
        if k not in TEXTURES:
            if c["t"] - last_any < 0.12:
                continue
        last[k] = c["t"]
        if k not in TEXTURES:
            last_any = c["t"]
        kept.append(c)
    out = kept
    # the turns: the diesel brine pump's slow thump as the camera crosses the footbridge beside it (about 1.6 s of it)
    for k, (a_, b_) in enumerate(turns):
        tm = (a_ + 1.10 + b_ - 0.45) / 2
        out.append({"type": "pump", "t": round(tm - 0.8, 3), "gain": 0.05, "dur": 1.6})
    out.append({"type": "air", "t": round(t_go - 0.05, 3), "gain": 0.045, "dur": round(t_land - t_go + 0.3, 3)})
    out.append({"type": "kite", "t": round(t_go - 0.6, 3), "gain": 0.8})
    # the works at noon (12 s segments every 10 s) from the end of line 1 (the hook: the voice alone) to the end
    seg, pitch = 12.0, 10.0
    t0 = E(1) - 1.0
    while t0 < film.duration - 1.0:
        d = min(seg, film.duration - t0)
        out.append({"type": "works", "t": round(t0, 3), "gain": 0.022, "dur": round(d, 3)})
        t0 += pitch
    # no small hit on a line's first word (it can turn a consonant into another)
    starts = [L(i) for i in range(1, n_lines + 1)]
    out = [c for c in out if not (c["type"] in HITS and any(s0_ - 0.06 < c["t"] < s0_ + 0.42 for s0_ in starts))]
    # a pour / sift / lap never runs into a line's first word at full gain
    for c in out:
        if c["type"] in ("pour", "sift", "lap"):
            d = c.get("dur", 0.8) + 0.3
            for s0_ in starts:
                if c["t"] < s0_ + 0.42 and c["t"] + d > s0_ - 0.06:
                    c["gain"] = round(c["gain"] * 0.5, 4)
    out = [c for c in out if c["gain"] > 0]
    # (review) a wash of powder or brine (pour / sift / lap) never lies under a word with a "p" or a "b" in it: the final mix
    # heard "rupees" as "rubies" under two of them (lines 2 and 79); such a wash is left out
    wl = json.loads((pathlib.Path(__file__).resolve().parents[1] / "audio" / "words.json").read_text())["lines"]
    tim = {s_["id"]: s_ for s_ in json.loads((pathlib.Path(__file__).resolve().parents[1] / "audio" / "timing.json").read_text())
           ["segments"]}
    plos = [(a_, max(b_, a_ + 0.08)) for lid, ws in wl.items() for (a_, b_), w_ in zip(ws, tim[int(lid)]["vo"].split())
            if any(ch in w_.lower() for ch in "pb")]
    n_before = len(out)
    out = [c for c in out if not (c["type"] in ("pour", "sift", "lap") and
                                  any(a_ < c["t"] + c.get("dur", 0.8) + 0.3 and c["t"] < b_ for a_, b_ in plos))]
    ctx.washes_left_out = n_before - len(out)
    # the hit sounds are nudged into the nearest gap between words (at most 0.1 s earlier or 0.45 s later)
    spans = sorted((a_, max(b_, a_ + 0.08)) for ws in wl.values() for a_, b_ in ws)

    def free(t0_, d):
        return not any(a_ < t0_ + d and t0_ < b_ for a_, b_ in spans if a_ < t0_ + d + 1 and b_ > t0_ - 1)
    soft = {"brush": 0.3, "tick": 0.12, "marker": 0.25, "rake": 0.25}
    for c in out:
        d = {"plate": 0.3, "stamp": 0.25, "paper": 0.2, "bag": 0.3, "paddle": 0.35, "slide": 0.3}.get(c["type"], soft.get(c["type"]))
        if d is None or free(c["t"], d):
            continue
        for dt in [k * 0.02 for k in range(1, 23)] + [-k * 0.02 for k in range(1, 6)]:
            if free(c["t"] + dt, d):
                c["t"] = round(c["t"] + dt, 3)
                break
        else:                                       # a soft touch that finds no gap stays, very low
            if c["type"] in soft:
                c["gain"] = round(c["gain"] * 0.4, 4)
    out = [c for c in out if c["gain"] > 0]
    # soft touches never sit under a word at full gain (hits keep theirs; make_sfx.py guards the rest)
    for c in out:
        if c["type"] in ("air", "brush", "tick", "marker", "rake", "pour", "sift", "lap", "paper", "spray", "hiss") and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.6, 4)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
