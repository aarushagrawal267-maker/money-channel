"""Finale  (the turn onto U6 after line 92, the lift-off, lines 93-94, then the end-screen hold to the last frame, 7:38.0).

Chapter 6 ends on station 6F at E(92) - 0.15 with its green arrow pointing left along the row. From there (LAYOUT's finale;
L033-L040's method):
    the turn       the camera follows row 6 left to U6 (x -5,400, the end of the row). U6's payoff (stage 1's: CLOSED · VI · ONE
                   RISE, TWO PRICES / KEEP THE EMI OR RAISE IT / ASK WHICH ONE MOVED) is chalked early (from E(92) - 0.20, fast,
                   as U1-U5), so the whole board is written as the camera lands (E + 0.45) and reads for about a second
                   (held to E + 1.30, zoom 0.62-0.63; line 92's gap is 3.0 s)
    the lift-off   from E + 1.30 to L(93) - 0.45 (1.25 s): ONE zoom about a fixed point (log zoom, smoothstep) out to the WHOLE
                   STAIRWELL at ctx.Z_END, its centre at ctx.END_AT (30 % across, 38 % down: it spans 6-54 % across); every
                   station's small type fades as it begins (far away it would be specks; the U payoffs too; U6's stays to
                   t_go + 0.7), 1A's hook question with it (it would type line 93); the stations' veils lift, so the six
                   landings read evenly as one story, top to bottom; the board's legend card (over U6) is left out
    the end screen from L(93) - 0.4 (meta.json end_screen.start) NOTHING enters the right 40 % of the frame (the plain dark
                   beyond the building): YouTube puts its end-screen elements there. The frame-fixed honesty line
                   (ctx.disclaimer) is off from the finale's start; the closing rows carry the honesty lines
    line 93        "₹50 lakh borrowed. ₹1.04 crore paid back.": 1A's two bars (where the film began) return above the stairwell,
                   on one scale, as two inlaid bars: the white ₹50 lakh bar grows from "Fifty", ₹50 LAKH / BORROWED land on
                   "borrowed"; the ₹1.04 crore bar (the same ₹50 lakh of white + the red-oxide interest) grows from "One",
                   ₹1.04 CRORE / REPAID land on "paid"; 1A itself is ringed in the world
    line 94        "Between the two: the rate, the tenure, and every rupee paid early.": between the two bars the three levers,
                   laid out dim from the landing, light on their words: RATE (a rate that steps) on "rate", TENURE (a flight with
                   one more tread) on "tenure", PAYING EARLY (treads lifted out) on "paid"; 1B's three tied files (the open
                   questions, all answered) open in the world
    from E(93) + 0.2  the closing rows under the stairwell, left of 54 %, at 63-73 % of the height: F.END_ROWS (FOR EDUCATION
                   ONLY · NOT FINANCIAL ADVICE / NO LENDER IS RECOMMENDED / THE LOAN IS AN ILLUSTRATION / RATES AND TAX RULES
                   CHANGE, the third row on two lines so it reads at 24 px caps; not words of lines 93-94)
    the hold       to the end: a slow 1.2 % push-in about the stairwell's centre; fade-out 0.6 s (scene.py)
CARE: no swell, no "the end" card, no person, no logo, nothing anthemic; no forecast; every loan figure an ILLUSTRATION.
The sound of the whole film lives at the end of this file (_sound).
"""
import json
import math
import pathlib

import kit
from kit import Txt

import items as IT
from items import ACC, FINK, HInlayBar, LeverIcon, Ring

LIGHT = (243, 239, 227)
LIGHT2 = (214, 206, 190)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e92 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole stairwell is reached here
    t_end = L(ctx.FINALE[0]) - 0.4                                    # the end screen starts (meta.json end_screen.start)
    meta = json.loads((pathlib.Path(__file__).resolve().parents[1] / "meta.json").read_text())
    assert abs(meta["end_screen"]["start"] - t_end) < 0.01, (meta["end_screen"]["start"], t_end)
    assert ctx.disclaimer.t_out == ctx.t_final and ctx.t_final + 0.6 < t_end   # the frame-fixed line is gone before the end screen

    ctx.board.legend = ()          # the legend card sits over U6 (and far away it is a pale blur): out
    # ---------------------------------------------------------------- U6: chalked early and fast (as U1-U5), so it reads
    ctx.marks[6].t_in, ctx.marks[6].dur = e92 - 0.20, 0.40
    ctx.marks[6].tack.t_in = e92 + 0.42
    # ---------------------------------------------------------------- the turn onto U6 (as in every turn)
    ux, uy = ctx.ulabel(6)
    lift = 0.10 * 2160 / 0.62
    dxc, dyc = ctx.B_CX - ux, ctx.B_CY - uy
    n_ = math.hypot(dxc, dyc); dxc, dyc = dxc / n_, dyc / n_
    c0 = (ux + 160 * dxc, uy - 80 + 160 * dyc + lift)
    t_h0 = e92 + 0.45
    film.cam(t_h0, c0[0] - 60 * dxc, c0[1] - 60 * dyc, 0.62, 0.0)
    film.focus(t_h0, ux, uy - 80, 3600, 0.25)
    z0 = 0.63
    t_go = e92 + 1.30                                                 # the payoff is fully chalked by E + 0.50
    film.cam(t_go, c0[0], c0[1], z0, 0.0)
    film.focus(t_go, ux, uy - 80, 3600, 0.24)
    assert ctx.marks[6].t_in + 0.30 + 0.40 <= t_h0 + 0.06 and t_land - t_go > 1.2, (t_go, t_land)

    # ---------------------------------------------------------------- the lift-off: one zoom about a fixed point
    z1 = ctx.Z_END
    c1 = ctx.CAM_END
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
    ex_, ey_ = ctx.END_AT
    l_, t_, r_, b_ = ctx.BOARD
    film.cam(film.duration, ctx.B_CX + (0.5 - ex_) * kit.FW / z2, ctx.B_CY + (0.5 - ey_) * 2160.0 / z2, z2, 0.0)
    film.focus(film.duration, ctx.B_CX, ctx.B_CY, 80000, 0.02)

    def sx(x, z=z2):                                                  # world -> screen fraction in the end framing
        return ex_ + (x - ctx.B_CX) * z / kit.FW

    def sy(y, z=z2):
        return ey_ + (y - ctx.B_CY) * z / 2160.0

    def wx(f, z=z2):                                                  # screen fraction -> world
        return ctx.B_CX + (f - ex_) * kit.FW / z

    def wy(f, z=z2):
        return ctx.B_CY + (f - ey_) * 2160.0 / z

    # every station's small type fades as the camera lifts off (far away it would be 1-3 px specks): the stairwell keeps the
    # stations' objects (treads, stairs, bars, slips, files, cards), the J numerals; the U payoffs are type too. 1A's hook
    # question fades with them (it would type line 93). The stations' veils lift, so all six landings read evenly far away.
    t_fade = t_go + 0.25
    nfade = nwrap = nveil = 0
    for it in list(film.items):
        if (it is ctx.board or it is ctx.band or it is ctx.disclaimer or it.t_in > t_go
                or isinstance(it, (IT.NumeralLit, IT.Flash, IT.NightLight))):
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
    lw = 1.0 / (0.5 * z2)                                             # world px for 1 px at 1080p
    capw = lambda px, ratio: px / (ratio * 0.5 * z2)                  # noqa: E731  world size for a cap height in px
    tw = lambda s, size, font="condb", tr=0.03: kit.text_width(res, s, size, font, tr)   # noqa: E731
    t93f, t93b, t93o, t93p = W(93, "Fifty"), W(93, "borrowed"), W(93, "One"), W(93, "paid")
    t94b, t94r, t94t, t94p = W(94, "Between"), W(94, "rate"), W(94, "tenure"), W(94, "paid")
    # ---------------------------------------------------------------- line 93: 1A's two bars, on one scale, above the stairwell
    s_fig = capw(28.0, 0.705)                                         # Poppins Bold: 28 px caps at 1080p
    s_lab = capw(22.0, 0.709)                                         # Sarala Bold: 22 px caps
    XF = wx(0.066)                                                    # the figures' column
    XB0 = wx(0.226)                                                   # the bars start
    X_END = 0.534
    w_rep = tw(F.S7_REPAID[0], s_lab, "condb", 0.04)
    gap = 14 * lw
    Lmax = wx(X_END) - XB0 - gap - w_rep                              # the ₹1.04 crore bar fills up to its label
    k_ = Lmax / (F.TOTAL_PAID / F.LAKH)                               # world px a lakh (one scale for both bars)
    L1, L2 = F.P / F.LAKH * k_, F.TOTAL_INTEREST / F.LAKH * k_
    BH = 30 * lw
    yA, yB, yC = wy(0.098), wy(0.143), wy(0.188)                      # bar 1, the levers, bar 2 (centre lines)
    for bar in (HInlayBar(XB0, yA, BH, [(L1, "prin")], t93f - 0.2, grow=(t93f - 0.1, 0.55)),
                HInlayBar(XB0, yC, BH, [(L1, "prin"), (L2, "int")], t93o - 0.2, grow=(t93o - 0.1, 0.9))):
        bar.z = 96
        film.add(bar)
    yfA, yfC = yA + BH / 2, yC + BH / 2                               # figures sit on the bars' bottom line
    film.add(ctx.Land(XF, yfA, s_fig, 1.0, t93b, fmt=lambda v: F.S7_BORROWED[1], align="left", rgb=LIGHT, font="fig", z=96))
    film.add(ctx.Land(XF, yfC, s_fig, 1.0, t93p, fmt=lambda v: F.S7_REPAID[1], align="left", rgb=ACC, font="fig", z=96))
    film.add(Txt(F.S7_BORROWED[0], XB0 + L1 + gap, yfA, s_lab, t93b, rgb=LIGHT2, font="condb", align="left", track=0.04, z=96))
    film.add(Txt(F.S7_REPAID[0], XB0 + L1 + L2 + gap, yfC, s_lab, t93p, rgb=LIGHT2, font="condb", align="left", track=0.04,
                 z=96))
    assert XF + tw(F.S7_REPAID[1], s_fig, "fig", 0.0) < XB0 - 10 * lw, "the ₹1.04 CRORE figure runs into its bar"
    # 1A itself (where the film began) ringed in the world on "Fifty"
    ax, ay = ctx.st(1, 0)
    film.add(Ring(ax + 280, ay + 200, 1500, t93f, width=3.5 * lw, rgb=ACC, ry=900, dur=0.5, z=96))
    # ---------------------------------------------------------------- line 94: the three levers between the two bars
    t_lev = [t94r, t94t, t94p]
    s_lev = capw(22.0, 0.709)
    ic = 32 * lw
    widths = [tw(s, s_lev, "condb", 0.04) for s in F.S7_LEVERS]
    XL0 = XB0 - 40 * lw                                             # the levers' row starts a little before the bars
    span = wx(X_END) - XL0
    slack = (span - sum(widths) - 3 * (ic + 12 * lw)) / 2
    assert slack > 20 * lw, ("the levers do not fit", slack / lw)
    xx = XL0
    for kind, s, wd, tl in zip(("rate", "tenure", "early"), F.S7_LEVERS, widths, t_lev):
        film.add(LeverIcon(kind, xx + ic / 2, yB, ic, t_land + 0.3, tl))
        film.add(IT.LitTxt(s, xx + ic + 12 * lw, yB + s_lev * 0.709 / 2, s_lev, t_land + 0.3, tl, rgb=ACC, dim_rgb=(96, 92, 86),
                           font="condb", align="left", track=0.04, z=96))
        xx += ic + 12 * lw + wd + slack
    assert sx(xx - slack) < X_END + 0.002, sx(xx - slack)
    # 1B's three tied files (the open questions, all answered) open in the world
    for k, f_ in enumerate(ctx.loops):
        f_.open_t = t94b + 0.2 * k                                   # (silent: _sound leaves out cues after the landing)
    # ---------------------------------------------------------------- from E(93) + 0.2: the closing rows under the stairwell
    t_close = E(ctx.FINALE[0]) + 0.2
    x_l = wx(0.066)
    rows = [F.END_ROWS[0], F.END_ROWS[1]] + F.END_ROWS[2].split(" · ")     # the third row on two lines (it reads at 24 px)
    wmax = (X_END - 0.066) * kit.FW / z2
    s_c0 = min(capw(26.0, 0.709), kit.fit(res, rows[0], wmax, "condb", 0.04))
    s_c = min(capw(24.0, 0.709), min(kit.fit(res, r, wmax, "condb", 0.03) for r in rows[1:]))
    ys = (0.632, 0.665, 0.697, 0.729)
    for k, (row, y_) in enumerate(zip(rows, ys)):
        film.add(Txt(row, x_l, wy(y_), s_c0 if k == 0 else s_c, t_close + 0.15 * k, rgb=LIGHT if k == 0 else LIGHT2,
                     font="condb", align="left", track=0.04 if k == 0 else 0.03, z=96))
    caps_c = (s_c0 * 0.709 * 0.5 * z2, s_c * 0.709 * 0.5 * z2)
    assert min(caps_c) > 20.0, caps_c
    for s_, sz_, tr_ in [(rows[0], s_c0, 0.04)] + [(r, s_c, 0.03) for r in rows[1:]]:
        x_r2 = x_l + kit.text_width(res, s_, sz_, "condb", tr_)
        assert sx(x_r2) < 0.54 and sx(x_r2, z1) < 0.54, (s_, sx(x_r2))
    # the right 40 % stays the plain dark: the stairwell, the bars, the levers and the rows are left of 54 %
    assert sx(r_) < 0.56 and sx(r_, z1) < 0.56 and sx(l_) > 0.04
    assert sx(XB0 + L1 + L2 + gap + w_rep) < 0.54 and sx(XB0 + L1 + L2 + gap + w_rep, z1) < 0.54
    assert sy(yA - BH / 2) > 0.07 and sy(yA - BH / 2, z1) > 0.07 and ys[-1] < 0.74
    ctx.t_close = t_close
    ctx.finale_times = dict(t_go=t_go, t_land=t_land, t93b=t93b, t93p=t93p, t_lev=t_lev, t_close=t_close,
                            caps=(s_fig * 0.705 * 0.5 * z2, s_lab * 0.709 * 0.5 * z2, s_lev * 0.709 * 0.5 * z2) + caps_c)
    snd = globals().get("_sound")
    if snd:                                   # deferred: built only when the cue list is asked for (render.py --cues)
        _all = type(film).all_cues

        def all_cues(_f=film):
            if not getattr(_f, "_l041_sound", False):
                snd(_f, ctx, t_go, t_land)
                _f._l041_sound = True
            return _all(_f)
        film.all_cues = all_cues


# ---------------------------------------------------------------- the sound of the stairwell at night
# item class -> {its cue kind: (our kind, gain)}; a kind not listed is dropped (None = silent on purpose). make_sfx.py
# synthesises the kinds: a housing society's stairwell at night, restrained (no cash-register ding, no siren or alarm on the
# rate rises, no lift bell, no sting).
VOICE = {
    "PayoffBoard": {"pencil": ("chalk", 0.09)}, "Flash": {"stamp": None}, "NumeralLit": {"pop": ("key", 0.06)},
    "Stair": {"tick": ("treads", 0.06)}, "Flight": {"tick": ("treads", 0.06)}, "FlightRow": {"tick": ("treads", 0.05),
    "slide": ("chips", 0.05)}, "StairRow": {"tick": ("treads", 0.05), "slide": ("chips", 0.05)},
    "GrowStair": {"tick": ("treads", 0.06), "slide": ("chips", 0.05)}, "Tread": {"slide": ("chips", 0.06)},
    "WobbleTread": {"slide": ("chips", 0.05)}, "KeyTread": {"slide": ("chips", 0.05)}, "TreadPiece": {"slide": ("brass", 0.06)},
    "ChipBlock": {"slide": ("chips", 0.06)}, "HInlayBar": {"slide": ("chips", 0.05)}, "OverTread": {"slide": ("chips", 0.05),
    "tick": ("brass", 0.07)}, "StepLine": {"tick": ("brass", 0.045)}, "TileGrid": {"tick": ("tile", 0.06)},
    "CellSquare": {"tick": ("tile", 0.06)}, "CapNiche": {"tick": ("brass", 0.06), "pencil": None},
    "LeverIcon": {"tick": ("brass", 0.05)}, "Slip": {"pop": ("paper", 0.06)}, "SlipPale": {"pop": ("paper", 0.06)},
    "FormCard": {"pencil": ("pen", 0.05)}, "KfsForm": {"pencil": ("pen", 0.05)}, "RecCard": {"pencil": ("pen", 0.045)},
    "BalanceChart": {"pencil": ("pen", 0.04)}, "Bracket": {"pencil": None}, "Ping": {"pop": None},
    "TiedFile": {"pop": ("paper", 0.05), "snip": ("untie", 0.08), "slide": ("cover", 0.07)},
    "AnswerFile": {"pop": None, "snip": ("untie", 0.08), "slide": ("cover", 0.07)},
    "Doorway": {"pop": ("latch", 0.06)}, "Dabba": {"pop": ("tin", 0.06)}, "MonthRing": {"pop": ("brass", 0.05)},
    "MonthRingN": {"pop": ("brass", 0.05)},
}
TEXTURES = ("night", "air", "steps")
DURS = {"treads": 0.6, "chips": 0.5, "tile": 0.5}
HITS = ("chalk", "key", "brass", "paper", "untie", "cover", "latch", "tin", "tile", "treads")


def _sound(film, ctx, t_go, t_land):
    """The whole film's effects, restrained and of the stairwell: the items' own cues re-voiced by the item that makes them
    (make_sfx.py synthesises the kinds), plus, placed here: the stairwell at night under everything (a ceiling fan turning
    far away, the low hum of a tube light, now and then a door latch far off or a train far away, only in the pauses between
    words; 12 s segments, so the word guard can turn one down), a very soft air movement under the camera glides, soft
    chappal steps down the flight at each turn, and the air of the lift-off; the first line is the voice alone (the stairwell
    fades in as it ends). Restraint (L036-L040's rules): one of a kind per gap, hits nudged into the gaps between words, no
    small tick on a line's first word, the 50-year stair of lines 55-58 sparser and softer (never alarming); the voice always
    wins (make_sfx.py's guard turns down anything still under a word). Builds the final cue list (film.sfx) and turns the
    automatic cues off, so render.py --cues writes it."""
    L, E, W = ctx.L, ctx.E, ctx.W
    n_lines = ctx.FINALE[1]
    speech = [(L(i) - 0.12, E(i)) for i in range(1, n_lines + 1)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    calm = [(L(55) - 0.3, E(58) + 0.4)]

    def zone_gain(t):
        return 0.6 if any(a_ <= t <= b_ for a_, b_ in calm) else 1.0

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
            c = {"type": v[0], "t": round(t, 3), "gain": round(v[1] * zone_gain(t), 4)}
            if v[0] in DURS:
                c["dur"] = round(min(1.5, max(0.3, float(kw.get("dur", DURS[v[0]])))), 3) if "dur" in kw else DURS[v[0]]
            out.append(c)
    # the camera glides between stations: a very soft air movement (not in the turns: they have their steps; not the lift-off)
    turns = [(E(ctx.LINES[ch][1]), L(ctx.LINES[ch + 1][0])) for ch in range(1, 6)]
    whoosh = [c for c in type(film).all_cues(film) if c["type"] == "whoosh"] if film.auto_whoosh else []
    for c in whoosh:
        t = c["t"]
        if t_go - 0.3 < t < t_land + 0.5 or t < E(1) or any(a_ - 0.2 < t < b_ for a_, b_ in turns):
            continue
        out.append({"type": "air", "t": round(t, 3), "gain": round(0.035 * zone_gain(t), 4), "dur": 0.9})
    # restrained: never two of a kind within its gap, never two hits within 0.12 s; the calm span sparser still
    out.sort(key=lambda c: (c["t"], 0 if c["type"] in HITS else 1))
    kept, last, last_any = [], {}, -9.0
    for c in out:
        k = c["type"]
        gap = 0.6 if k in ("chalk", "key", "paper", "untie", "cover", "latch", "tin", "pen") else \
            0.5 if k in ("treads", "chips", "tile", "brass") else 0.25
        if k in last and c["t"] - last[k] < gap:
            continue
        if k not in TEXTURES:
            min_any = 1.5 if zone_gain(c["t"]) < 1 else 0.12
            if c["t"] - last_any < min_any:
                continue
        last[k] = c["t"]
        if k not in TEXTURES:
            last_any = c["t"]
        kept.append(c)
    out = kept
    # the turns: soft chappal steps down the flight (the camera glides down it); the lift-off: air
    for a_, b_ in turns:
        out.append({"type": "steps", "t": round(a_ + 1.15, 3), "gain": 0.05, "dur": round(b_ - 0.5 - (a_ + 1.15), 3)})
    out.append({"type": "steps", "t": round(E(ctx.LINES[6][1]) - 0.05, 3), "gain": 0.04, "dur": 0.5})   # 6F -> U6
    out.append({"type": "air", "t": round(t_go - 0.05, 3), "gain": 0.055, "dur": round(t_land - t_go + 0.3, 3)})
    # the stairwell at night (12 s segments every 10 s) from the end of line 1 (the hook: the voice alone) to the end
    seg, pitch = 12.0, 10.0
    t0 = E(1) - 1.0
    while t0 < film.duration - 1.0:
        d = min(seg, film.duration - t0)
        out.append({"type": "night", "t": round(t0, 3), "gain": 0.022, "dur": round(d, 3)})
        t0 += pitch
    # no small tick on a line's first word (it can turn a consonant into another)
    starts = [L(i) for i in range(1, n_lines + 1)]
    out = [c for c in out if not (c["type"] in ("paper", "pen", "brass", "tile", "chalk", "key", "treads", "tin")
                                  and any(s0_ - 0.06 < c["t"] < s0_ + 0.42 for s0_ in starts))]
    # a run of treads / chips / tiles never runs into a line's first word: moved to end before it, or left out
    for c in out:
        if c["type"] in ("treads", "chips", "tile"):
            d = c.get("dur", 0.5) + 0.25
            for s0_ in starts:
                if c["t"] < s0_ + 0.42 and c["t"] + d > s0_ - 0.06:
                    c["t"] = round(s0_ - 0.06 - d, 3) if s0_ - 0.06 - d > c["t"] - 0.6 else c["t"]
                    if c["t"] + d > s0_ - 0.06:
                        c["gain"] = 0.0
    out = [c for c in out if c["gain"] > 0]
    # the hit sounds are nudged into the nearest gap between words (at most 0.1 s earlier or 0.45 s later)
    wl = json.loads((pathlib.Path(__file__).resolve().parents[1] / "audio" / "words.json").read_text())["lines"]
    spans = sorted((a_, max(b_, a_ + 0.08)) for ws in wl.values() for a_, b_ in ws)

    def free(t0_, d):
        return not any(a_ < t0_ + d and t0_ < b_ for a_, b_ in spans if a_ < t0_ + d + 1 and b_ > t0_ - 1)
    soft = {"pen": 0.3, "chips": 0.3, "treads": 0.25, "tile": 0.2, "brass": 0.12}
    for c in out:
        d = {"chalk": 0.3, "key": 0.2, "paper": 0.15, "untie": 0.25, "cover": 0.3, "latch": 0.2, "tin": 0.15}.get(c["type"],
                                                                                                          soft.get(c["type"]))
        if d is None or free(c["t"], d):
            continue
        for dt in [k * 0.02 for k in range(1, 23)] + [-k * 0.02 for k in range(1, 6)]:
            if free(c["t"] + dt, d):
                c["t"] = round(c["t"] + dt, 3)
                break
        else:                                       # a soft touch that finds no gap: a pen stroke is left out; chips,
            if c["type"] in ("pen",):                # treads and brass taps stay, very low
                c["gain"] = 0.0
            elif c["type"] in soft:
                c["gain"] = round(c["gain"] * 0.4, 4)
    out = [c for c in out if c["gain"] > 0]
    # soft touches never sit under a word at full gain (hits keep theirs; make_sfx.py guards the rest)
    for c in out:
        if c["type"] in ("air", "pen", "brass", "tile", "chips", "treads", "paper", "tin") and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.6, 4)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
