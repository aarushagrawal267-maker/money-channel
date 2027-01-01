"""Finale  (the turn onto U6 after line 93, the lift-off, lines 94-96, then the end-screen hold to the last frame, 7:53.6).

Chapter 6 ends on station 6F at E(93) - 0.15 with its vermilion arrow pointing left along the row. From there (LAYOUT's finale;
L033-L042's method):
    the turn       the camera follows row 6 left to U6 (x -5,400, the end of the row). U6's payoff (the STAGE-4 override: CLOSED
                   · VI · STAYING POWER / STOP ≠ SALE · THE UNITS STAY / HABITS, NOT ORDERS · WHICH DATES?) is chalked early
                   (from E(93) - 1.0, off frame), so the whole board is written as the camera lands (E + 0.50) and reads for
                   about a second (held to E + 1.35, zoom 0.62-0.63; line 93's gap is 3.0 s)
    the lift-off   from E + 1.35 to L(94) - 0.45 (1.2 s): ONE zoom about a fixed point (log zoom, smoothstep) out to the WHOLE
                   GODOWN at ctx.Z_END, its centre at ctx.END_AT (30 % across, 38 % down: it spans 6-54 % across); every
                   station's small type fades as it begins (far away it would be specks; the U payoffs too; U6's stays to
                   t_go + 0.7); the stations' veils lift, so the six aisles read evenly as one story, top to bottom; the
                   board's legend card (over U6) is left out
    the end screen from L(94) - 0.4 (meta.json end_screen.start, 457.59 s) NOTHING enters the right 40 % of the frame (the
                   plain dark dusk floor beyond the godown): YouTube puts its end-screen elements there. The frame-fixed honesty
                   line (ctx.disclaimer) is off from the finale's start; the closing rows carry the honesty lines
    line 94        "The same ₹10,000 a month, the same index: ₹40.8 lakh, or ₹15.2 lakh.": a tally slate above the godown; 1A's
                   two bins come back BIG on it, one at each end: the jute (money put in) rises in both to ₹12 lakh (the red
                   chalk line) on "the same", the wheat to ₹40.8 LAKH on "forty" (OCT 2000 – SEP 2010, right) and ₹15.2 LAKH on
                   "fifteen" (APR 2010 – MAR 2020, left); PAST · INDEX, NOT A FUND under both; 1B's three slates ticked in the
                   world (the three open questions, all answered)
    line 95        "Behind them stand 211 ten-year runs, each with its own dates.": 4A's 211 grains drop into their 1-point bins
                   BEHIND the two bins, in start order, from "two" to "eleven" (S4A_TOKENS: the tokens ARE the histogram; the
                   worst window is the one grain at the left end, under the ₹15.2 lakh bin, the best the one at the right end,
                   under the ₹40.8 lakh bin); 211 / WINDOWS lands on "eleven"
    line 96        "One decade never described all of them.": no new figure
    from E(94) + 0.2  the closing rows under the godown, left of 54 %, at 62-71 % of the height: F.S7_END (FOR EDUCATION ONLY ·
                   NOT FINANCIAL ADVICE / EVERY FIGURE DATED AND SOURCED / PAST RESULTS, NOT A PROMISE; not words of 94-96)
    the hold       to the end: a slow 1.2 % push-in about the godown's centre; fade-out 0.6 s (scene.py)
CARE: no swell, no "the end" card, no person, no logo, nothing anthemic; every figure PAST and dated.
The sound of the whole film lives at the end of this file (_sound).
"""
import json
import math
import pathlib

import kit
from kit import Group, Txt

import items as IT
from items import ACC, FINK, FMUTE, GRAIN, ChalkLine, GrainBin, GrainTokens, Scaled, Slate, TickMark

LIGHT = (243, 239, 227)
LIGHT2 = (214, 210, 198)
Q_RGB = (150, 150, 146)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e93 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole godown is reached here
    t_end = L(ctx.FINALE[0]) - 0.4                                    # the end screen starts (meta.json end_screen.start)
    meta = json.loads((pathlib.Path(__file__).resolve().parents[1] / "meta.json").read_text())
    assert abs(meta["end_screen"]["start"] - t_end) < 0.01, (meta["end_screen"]["start"], t_end)
    assert abs(meta["end_screen"]["end"] - film.duration) < 0.01
    assert ctx.disclaimer.t_out == ctx.t_final and ctx.t_final + 0.6 < t_end   # the frame-fixed line is gone before the end screen

    ctx.board.legend = ()          # the legend card sits over U6 (and far away it is a pale blur): out
    # ---------------------------------------------------------------- U1-U5: chalked from E - 0.70 (the slate is still off frame),
    # so each payoff is whole as the camera lands on it (E + 0.55) and reads through the hold (stage 4's continuity pass: from
    # E - 0.20 the third line was still being written until E + 0.95)
    for ch in range(1, 6):
        ctx.marks[ch].t_in = E(ctx.LINES[ch][1]) - 0.70
        assert ctx.marks[ch].t_in + 0.35 * 2 + 0.45 <= E(ctx.LINES[ch][1]) + 0.50
    # ---------------------------------------------------------------- U6: chalked early (off frame), so it reads as the camera lands
    ctx.marks[6].t_in = e93 - 1.0
    ctx.marks[6].tack.t_in = e93 + 0.42
    # ---------------------------------------------------------------- the turn onto U6 (as in every turn)
    ux, uy = ctx.ulabel(6)
    lift = 0.10 * 2160 / 0.62
    c0 = (ux, uy - 80 + lift)
    t_h0 = e93 + 0.50
    film.cam(t_h0, c0[0] + 60, c0[1], 0.62, 0.0)
    film.focus(t_h0, ux, uy - 80, 3600, 0.25)
    z0 = 0.63
    t_go = e93 + 1.35
    film.cam(t_go, c0[0], c0[1], z0, 0.0)
    film.focus(t_go, ux, uy - 80, 3600, 0.24)
    assert ctx.marks[6].t_in + 0.35 * 2 + 0.45 + 0.4 <= t_h0 + 0.1 and t_land - t_go > 1.1, (t_go, t_land)

    # ---------------------------------------------------------------- the end framing (stage 4 review): the tally slate is the
    # hero (1A's bins big over 4A's grains, top), the whole godown under it (smaller than ctx.Z_END's: 604 x 265 px at 1080p,
    # centred under the slate), the closing rows under the godown; everything left of 58 % (the right 40 % stays the plain dark)
    B_L, B_T, B_R, B_B = ctx.BOARD
    GX, GY = 610.0 / 1920.0, 542.5 / 1080.0                           # the godown's centre on screen at the end
    z1 = 265.0 / (0.5 * (B_B - B_T))                                    # the godown 265 px tall at 1080p (y 410 .. 675)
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
        film.focus(t, ux + (ctx.B_CX - ux) * e, uy + (ctx.B_CY - uy) * e, 3600 + (80000 - 3600) * e, 0.24 - 0.22 * e)
    assert abs(cx_ - c1[0]) < 1 and abs(cy_ - c1[1]) < 1
    z2 = z1 * 1.012
    ex_, ey_ = GX, GY
    film.cam(film.duration, ctx.B_CX + (0.5 - ex_) * kit.FW / z2, ctx.B_CY + (0.5 - ey_) * 2160.0 / z2, z2, 0.0)
    film.focus(film.duration, ctx.B_CX, ctx.B_CY, 80000, 0.02)

    def sx(x, z=z2):                                                  # world -> screen fraction in the end framing
        return ex_ + (x - ctx.B_CX) * z / kit.FW

    def sy(y, z=z2):
        return ey_ + (y - ctx.B_CY) * z / 2160.0

    def wx(px_):                                                      # 1080p px (x) -> world, in the end framing
        return ctx.B_CX + (px_ / 1920.0 - ex_) * kit.FW / z2

    def wy(px_):
        return ctx.B_CY + (px_ / 1080.0 - ey_) * 2160.0 / z2

    lw = 1.0 / (0.5 * z2)                                             # world px for 1 px at 1080p

    # every station's small type fades as the camera lifts off (far away it would be 1-3 px specks): the stations keep their
    # objects (bins, sacks, bars, slates, the grains), the J numerals; the U payoffs are type too. The veils lift.
    t_fade = t_go + 0.25
    nfade = nwrap = nveil = 0
    for it in list(film.items):
        if (it is ctx.board or it is ctx.band or it is ctx.disclaimer or it.t_in > t_go
                or isinstance(it, (IT.NumeralLit, IT.Flash, IT.DuskLight))):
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
    capw = lambda px_, ratio: px_ / (ratio * 0.5 * z2)                # noqa: E731  world size for a cap height in px at 1080p
    tw = lambda s, size, font="condb", tr=0.03: kit.text_width(res, s, size, font, tr)   # noqa: E731
    t94s, t94f, t94q = W(94, "same", nth=1), W(94, "forty"), W(94, "fifteen")
    t95t, t95e = W(95, "two"), W(95, "eleven")
    t96n = W(96, "never")
    t_lay = t_land + 0.10

    # ---------------------------------------------------------------- the tally slate above the godown (1080p px layout)
    X_END = 0.585                                                     # nothing right of 58.5 % (the right 40 % is plain)
    SL_X0, SL_X1, SL_Y0, SL_Y1 = 100.0, 1120.0, 60.0, 405.0
    wl = 9000.0                                                       # local slate width
    s_sl = (SL_X1 - SL_X0) / wl * lw
    hl = (SL_Y1 - SL_Y0) / (SL_X1 - SL_X0) * wl
    slate = Slate(0.0, 0.0, wl, hl, t_land, [], frame=True, sfx=False)
    film.add(Scaled(slate, 0.0, 0.0, wx((SL_X0 + SL_X1) / 2), wy((SL_Y0 + SL_Y1) / 2), s_sl, z=90))
    # 4A's 211 grains: 20 one-point columns (4% .. 23%) from x 130 to 1090 px, 6 grains a row, base at 344 px
    BASE = 344.0
    C0, C1 = 130.0, 1090.0
    colw = (C1 - C0) / 20.0
    PL, PER = 185.0, 6
    DL = PL / PER / 1.02                                              # local grain size (about 7.8 px)
    s_g = colw / PL * lw
    toks = F.S7_TOKENS
    n = len(toks)
    td0, td1 = t95t - 0.10, t95e + 0.20
    gt = GrainTokens(0.0, 0.0, PL, PER, DL, [(b, td0 + (td1 - td0) * i / (n - 1), lit) for i, (b, lit) in enumerate(toks)],
                     t_lay, lit_t=None, drop=260.0, sfx=True)
    film.add(Scaled(gt, 4 * PL, 0.0, wx(C0), wy(BASE), s_g, z=91))
    max_rows = max(math.ceil(v / PER) for v in F.HIST10.values())
    hist_top = BASE - max_rows * DL * s_g / lw
    # the two bins (1A's, BIG: 60 px wide, the tall one 252 px), one at each end of the grains: the worst window (4.6%) at
    # column 4, the best (23.2%) at column 23
    BW, PPU, TOPU = 300.0, 252.0 / 60.0 * 300.0 / 40.8, 42.0          # local: 252 px for ₹40.8 lakh at 60 px wide
    s_b = 60.0 / BW * lw
    put = F.A_PUT_L
    vals = dict(best=F.A_VAL_L[0], worst=F.A_VAL_L[1])
    xs_px = dict(worst=C0 + 0.5 * colw, best=C0 + 19.5 * colw)
    tv = dict(best=t94f, worst=t94q)
    tops = {}
    for key in ("worst", "best"):
        b_ = GrainBin(0.0, 0.0, BW, PPU, TOPU, t_lay, bands=1.2,
                      put=[(t_lay, 0.0), (L(94) + 0.15, 0.0), (t94s, put)],
                      total=[(t_lay, 0.0), (L(94) + 0.15, 0.0), (t94s, put), (tv[key] - 0.55, put), (tv[key] - 0.05, vals[key])])
        cl = ChalkLine((-BW / 2 - 60, -put * PPU), (BW / 2 + 60, -put * PPU), t94s + 0.05, dur=0.3, width=14,
                       sfx=(key == "best"))
        film.add(Scaled(Group([b_, cl]), 0.0, 0.0, wx(xs_px[key]), wy(BASE), s_b, z=92))
        tops[key] = BASE - vals[key] * PPU * s_b / lw                 # the fill's top (px)
    frame_top = BASE - (TOPU * PPU + 34) * s_b / lw
    assert frame_top > SL_Y0 + 10 and hist_top > 280, (frame_top, hist_top)
    # the labels (world type, sized in px at 1080p): figures 56 px caps, dates 24 px caps. Each figure sits at its bin's top:
    # the best (right) high, its dates under it; the worst (left) low, its dates above it
    s_fig = capw(56.0, 0.705)
    s_lab = capw(24.0, 0.625)
    s_cnt = capw(36.0, 0.705)
    px = lambda s, size, font, tr=0.03: tw(s, size, font, tr) / lw    # noqa: E731
    XL0 = xs_px["worst"] + 30.0 + 8.0 + 14.0                          # right of the left bin
    XR1 = xs_px["best"] - 30.0 - 8.0 - 14.0                           # left of the right bin (right-aligned)
    yR_fig, yR_dat, yL_dat, yL_fig, y_bot = 140.0, 178.0, 212.0, 277.0, 393.0
    film.add(ctx.Land(wx(XR1), wy(yR_fig), s_fig, 1.0, t94f, fmt=lambda v, s=F.S7_VAL[0]: s, align="right", rgb=FINK, font="fig",
                      spin_from=t_lay, spin_rgb=Q_RGB, z=96))
    film.add(Txt(F.S7_WIN[0], wx(XR1), wy(yR_dat), s_lab, t_lay, rgb=LIGHT2, font="condb", align="right", track=0.03, z=96))
    film.add(Txt(F.S7_WIN[1], wx(XL0), wy(yL_dat), s_lab, t_lay, rgb=LIGHT2, font="condb", align="left", track=0.03, z=96))
    film.add(ctx.Land(wx(XL0), wy(yL_fig), s_fig, 1.0, t94q, fmt=lambda v, s=F.S7_VAL[1]: s, align="left", rgb=FINK, font="fig",
                      spin_from=t_lay, spin_rgb=Q_RGB, z=96))
    # the bottom row, under the grains: 211 WINDOWS (211 on "eleven") · PAST · INDEX, NOT A FUND (for both bins)
    w211, wwin, wpast = px(F.S7_COUNT, s_cnt, "fig"), px(F.S7_COUNT_W, s_lab, "condb"), px(F.S7_PAST, s_lab, "condb")
    wsep = 60.0
    x_b0 = (SL_X0 + SL_X1) / 2 - (w211 + 12 + wwin + wsep + wpast) / 2
    film.add(ctx.Land(wx(x_b0), wy(y_bot), s_cnt, 1.0, t95e, fmt=lambda v, s=F.S7_COUNT: s, align="left", rgb=ACC, font="fig",
                      spin_from=t_lay, spin_rgb=Q_RGB, z=96))
    film.add(IT.Inlay(F.S7_COUNT_W, wx(x_b0 + w211 + 12), wy(y_bot), s_lab, t_lay, lit_t=t95e + 0.1, rgb=LIGHT, font="condb",
                      worn=False, align="left", track=0.03, z=96))
    film.add(Txt(F.S7_PAST, wx(x_b0 + w211 + 12 + wwin + wsep), wy(y_bot), s_lab, t_lay, rgb=ACC, font="condb", align="left",
                 track=0.03, z=96))
    # the widths and gaps (px at 1080p): nothing crosses, 24 px apart at least
    wR_fig, wR_dat = px(F.S7_VAL[0], s_fig, "fig"), px(F.S7_WIN[0], s_lab, "condb")
    wL_fig, wL_dat = px(F.S7_VAL[1], s_fig, "fig"), px(F.S7_WIN[1], s_lab, "condb")
    cap_f, cap_l = 56.0, 24.0
    boxes = dict(Rfig=(XR1 - wR_fig, yR_fig - cap_f, XR1, yR_fig), Rdat=(XR1 - wR_dat, yR_dat - cap_l, XR1, yR_dat),
                 Ldat=(XL0, yL_dat - cap_l, XL0 + wL_dat, yL_dat), Lfig=(XL0, yL_fig - cap_f, XL0 + wL_fig, yL_fig))

    def _gap(a, b):
        return math.hypot(max(0.0, max(a[0], b[0]) - min(a[2], b[2])), max(0.0, max(a[1], b[1]) - min(a[3], b[3])))
    ks = list(boxes)
    for i in range(len(ks)):
        for j in range(i + 1, len(ks)):
            if {ks[i][0], ks[j][0]} == {"R"} or {ks[i][0], ks[j][0]} == {"L"}:
                continue
            assert _gap(boxes[ks[i]], boxes[ks[j]]) >= 24, (ks[i], ks[j], _gap(boxes[ks[i]], boxes[ks[j]]))
    assert yL_fig + 12 <= hist_top and y_bot - 36 > BASE + 8 and y_bot + 8 < SL_Y1, (hist_top, y_bot)
    assert x_b0 > SL_X0 + 30 and x_b0 + w211 + 12 + wwin + wsep + wpast < SL_X1 - 30
    assert boxes["Rfig"][1] > 0.077 * 1080 and XL0 + max(wL_fig, wL_dat) < SL_X1 - 30
    # 1B's three slates ticked in the world (the three open questions, all answered), silent
    for k, sl_ in enumerate(ctx.loops):
        tk = TickMark(sl_.x + sl_.w / 2 - 260, sl_.y + sl_.h / 2 - 160, 720, t_lay + 0.35 + 0.15 * k, width=3.2 * lw, sfx=False)
        tk.z = 95
        film.add(tk)
    # ---------------------------------------------------------------- the closing rows under the godown (from E(94) + 0.2)
    t_close = E(ctx.FINALE[0]) + 0.2
    s_c0, s_c = capw(25.0, 0.625), capw(24.0, 0.625)
    x_c = wx(GX * 1920)
    ys = (0.663, 0.696, 0.729)
    for k, (row, y_) in enumerate(zip(F.S7_END, ys)):
        film.add(Txt(row, x_c, wy(y_ * 1080), s_c0 if k == 0 else s_c, t_close + 0.12 * k, rgb=LIGHT if k == 0 else LIGHT2,
                     font="condb", align="center", track=0.04 if k == 0 else 0.03, z=96))
        w2 = kit.text_width(res, row, s_c0 if k == 0 else s_c, "condb", 0.04 if k == 0 else 0.03)
        assert sx(x_c + w2 / 2) < X_END and sx(x_c + w2 / 2, z1) < X_END and sx(x_c - w2 / 2) > 0.05, (row, sx(x_c + w2 / 2))
    # the right 40 % stays the plain dark: the godown, the slate and the closing rows are left of 58.5 %
    assert sx(B_R) < X_END and sx(B_R, z1) < X_END and sx(B_L) > 0.05
    assert SL_X1 / 1920 < X_END and SL_Y0 / 1080 > 0.05 and ys[-1] < 0.74
    assert sy(wy(SL_Y1), z1) < sy(B_T, z1) - 0.002 and sy(B_B) + 0.012 < ys[0] - 25 / 1080, (sy(wy(SL_Y1), z1), sy(B_T, z1), sy(B_B))
    caps = dict(fig=s_fig * 0.705 * 0.5 * z2, lab=s_lab * 0.625 * 0.5 * z2, count=s_cnt * 0.705 * 0.5 * z2,
                close=(s_c0 * 0.625 * 0.5 * z2, s_c * 0.625 * 0.5 * z2), zoom=(z1, ctx.Z_END))
    assert caps["fig"] > 55 and caps["lab"] > 23 and min(caps["close"]) > 23, caps
    ctx.t_close = t_close
    ctx.finale_times = dict(t_go=t_go, t_land=t_land, t_close=t_close, caps=caps, hist_top=hist_top, tops=tops)
    snd = globals().get("_sound")
    if snd:                                   # deferred: built only when the cue list is asked for (render.py --cues)
        _all = type(film).all_cues

        def all_cues(_f=film):
            if not getattr(_f, "_l043_sound", False):
                snd(_f, ctx, t_go, t_land)
                _f._l043_sound = True
            return _all(_f)
        film.all_cues = all_cues


# ---------------------------------------------------------------- the sound of the godown at dusk
# item class -> {its cue kind: (our kind, gain)}; a kind not listed is dropped (None = silent on purpose). make_sfx.py
# synthesises the kinds: a grain godown at dusk, restrained (no cash register, no coins, no siren, no voices with words, no
# crowd chatter).
VOICE = {
    "SackRow": {"thud": ("sack", 0.07), "tick": ("sack", 0.045)}, "SizedSacks": {"thud": ("sack", 0.06), "tick": ("sack", 0.04)},
    "PriceColumn": {"thud": ("sack", 0.05), "pour": ("scoop", 0.05), "chalk": ("chalk", 0.05)}, "CarryOut": {"thud": ("sack", 0.06)},
    "GrainBin": {"pour": ("pour", 0.05)}, "Turned": {"pour": ("pour", 0.045)}, "MonthBins": {"pour": ("pour", 0.04)},
    "GrainTokens": {"pour": ("pour", 0.05)}, "Leak": {"pour": ("pour", 0.03)}, "GrainHeap": {"pour": ("scoop", 0.05)},
    "Slate": {"chalk": ("chalk", 0.06)}, "PayoffSlate": {"chalk": ("chalk", 0.05)}, "TickMark": {"chalk": ("chalk", 0.06)},
    "Bracket": {"chalk": ("chalk", 0.05)}, "Rule": {"chalk": ("chalk", 0.045)}, "ChalkPath": {"chalk": ("chalk", 0.05)},
    "PairBars": {"chalk": ("chalk", 0.045), "tick": ("tick", 0.04)}, "NumeralLit": {"chalk": ("chalk", 0.045)},
    "Stencil": {"spray": ("chalk", 0.05)}, "ChalkLine": {"snap": ("snap", 0.06)}, "CutSteps": {"snap": ("snap", 0.06)},
    "CapSteps": {"thud": ("knock", 0.05), "tick": ("knock", 0.045)}, "Copies": {"tick": ("tick", 0.045)},
    "StripBars": {"tick": ("tick", 0.04)}, "TallyGrid": {"tick": ("tick", 0.04)}, "ClockDial": {"tick": ("tick", 0.05)},
    "TrustPlan": {"lock": ("lock", 0.08), "paper": ("paper", 0.05), "thud": ("sack", 0.05), "tick": ("tick", 0.04)},
    "RecCard": {"pencil": ("paper", 0.045)}, "Slip": {"pop": ("paper", 0.05)}, "Flash": {"stamp": None},
    "Scaled": {"pour": None, "snap": None},
}
TEXTURES = ("godown", "air", "scale", "creak", "bird")
DURS = {"pour": 0.8}
HITS = ("sack", "scoop", "chalk", "snap", "knock", "tick", "paper", "lock")


def _sound(film, ctx, t_go, t_land):
    """The whole film's effects, restrained and of the godown: the items' own cues re-voiced by the item that makes them
    (make_sfx.py synthesises the kinds), plus, placed here: the godown at dusk under everything (a low room tone, a faint
    draught, now and then a lantern's creak, only in the pauses between words; 12 s segments, so the word guard can turn one
    down), a very soft air movement under the camera glides, the platform scale's beam settling and poise sliding at each turn
    (the camera crosses the scale), a lantern's faint creak twice in long pauses, the air of the lift-off and, once, a far
    evening bird (in line 93's 3 s gap, as the camera lifts off over the whole godown); the first line is the voice alone (the
    bed fades in as it ends); no hits in the end screen. Restraint (L036-L042's rules): one of a kind per gap, hits nudged into
    the gaps between words, no small tick on a line's first word; the voice always wins (make_sfx.py's guard turns down anything
    still under a word). Builds the final cue list (film.sfx) and turns the automatic cues off, so render.py --cues writes it."""
    L, E, W = ctx.L, ctx.E, ctx.W
    n_lines = ctx.FINALE[1]
    speech = [(L(i) - 0.12, E(i)) for i in range(1, n_lines + 1)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    out = []
    ctx.unvoiced = {}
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
            c = {"type": v[0], "t": round(t, 3), "gain": round(v[1], 4)}
            if v[0] in DURS:
                c["dur"] = round(min(1.5, max(0.3, float(kw.get("dur", DURS[v[0]])))), 3) if "dur" in kw else DURS[v[0]]
            out.append(c)
    # the camera glides between stations: a very soft air movement (not in the turns: the scale; not the lift-off)
    turns = [(E(ctx.LINES[ch][1]), L(ctx.LINES[ch + 1][0])) for ch in range(1, 6)]
    whoosh = [c for c in type(film).all_cues(film) if c["type"] == "whoosh"] if film.auto_whoosh else []
    for c in whoosh:
        t = c["t"]
        if t_go - 0.3 < t < t_land + 0.5 or t < E(1) or any(a_ - 0.2 < t < b_ for a_, b_ in turns):
            continue
        out.append({"type": "air", "t": round(t, 3), "gain": 0.035, "dur": 0.9})
    # restrained: never two of a kind within its gap, never two hits within 0.12 s
    out.sort(key=lambda c: (c["t"], 0 if c["type"] in HITS else 1))
    kept, last, last_any = [], {}, -9.0
    for c in out:
        k = c["type"]
        gap = 0.6 if k in ("sack", "paper", "snap", "lock", "scoop") else 0.5 if k in ("chalk", "knock", "tick") else 0.25
        if k in last and c["t"] - last[k] < gap:
            continue
        if k == "lock" and "lock" in last:                            # the padlock clicks once
            continue
        if k not in TEXTURES:
            if c["t"] - last_any < 0.12:
                continue
        last[k] = c["t"]
        if k not in TEXTURES:
            last_any = c["t"]
        kept.append(c)
    out = kept
    # the turns: the platform scale's beam settling and poise sliding (the camera crosses the scale); two lantern creaks
    for k, (a_, b_) in enumerate(turns):
        tm = (a_ + 1.10 + b_ - 0.45) / 2
        out.append({"type": "scale", "t": round(tm - 0.45, 3), "gain": 0.05, "dur": 1.0})
        if k in (1, 3):
            out.append({"type": "creak", "t": round(a_ + 0.35, 3), "gain": 0.5})
    out.append({"type": "air", "t": round(t_go - 0.05, 3), "gain": 0.05, "dur": round(t_land - t_go + 0.3, 3)})
    out.append({"type": "bird", "t": round(t_go - 0.55, 3), "gain": 0.9})
    # the godown at dusk (12 s segments every 10 s) from the end of line 1 (the hook: the voice alone) to the end
    seg, pitch = 12.0, 10.0
    t0 = E(1) - 1.0
    while t0 < film.duration - 1.0:
        d = min(seg, film.duration - t0)
        out.append({"type": "godown", "t": round(t0, 3), "gain": 0.022, "dur": round(d, 3)})
        t0 += pitch
    # no small tick on a line's first word (it can turn a consonant into another)
    starts = [L(i) for i in range(1, n_lines + 1)]
    for c in out:                                                     # the padlock clicks in the pause just before its line
        if c["type"] == "lock":
            for s0_ in starts:
                if s0_ - 0.06 < c["t"] < s0_ + 0.42:
                    c["t"] = round(s0_ - 0.22, 3)
    out = [c for c in out if not (c["type"] in HITS and any(s0_ - 0.06 < c["t"] < s0_ + 0.42 for s0_ in starts))]
    # a pour never runs into a line's first word: moved to end before it, or turned down
    for c in out:
        if c["type"] == "pour":
            d = c.get("dur", 0.8) + 0.3
            for s0_ in starts:
                if c["t"] < s0_ + 0.42 and c["t"] + d > s0_ - 0.06:
                    c["gain"] = round(c["gain"] * 0.5, 4)
    out = [c for c in out if c["gain"] > 0]
    # the hit sounds are nudged into the nearest gap between words (at most 0.1 s earlier or 0.45 s later)
    wl = json.loads((pathlib.Path(__file__).resolve().parents[1] / "audio" / "words.json").read_text())["lines"]
    spans = sorted((a_, max(b_, a_ + 0.08)) for ws in wl.values() for a_, b_ in ws)

    def free(t0_, d):
        return not any(a_ < t0_ + d and t0_ < b_ for a_, b_ in spans if a_ < t0_ + d + 1 and b_ > t0_ - 1)
    soft = {"chalk": 0.3, "tick": 0.12, "knock": 0.12}
    for c in out:
        d = {"sack": 0.3, "scoop": 0.35, "snap": 0.2, "paper": 0.2, "lock": 0.2}.get(c["type"], soft.get(c["type"]))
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
        if c["type"] in ("air", "chalk", "tick", "knock", "pour", "paper") and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.6, 4)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
