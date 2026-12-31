"""Finale  (the turn onto U6 after line 95, the lift-off, lines 96-97, then the end-screen hold to the last frame, 7:41.7).

Chapter 6 ends on station 6F at E(95) - 0.15 with its peacock arrow pointing left along the row. From there (LAYOUT's
finale; L033-L038's method):
    the turn       the camera follows row 6 left to U6 (x -5,400, the end of the row), where the payoff is engraved at
                   ctx.t_final = E(95) + 0.1 (CLOSED VI · WHAT YOU CAN TAKE / BUDGET IN ₹ · KEEP A BUFFER · WATCH THE CAUSES /
                   HABITS, NOT FORECASTS: PAYOFF_OVERRIDE), held E + 0.50 .. E + 1.00 (zoom 0.62-0.63; line 95's gap is 3.0 s)
    the lift-off   from E + 1.00 to L(96) - 0.45 (1.55 s): ONE zoom about a fixed point (log zoom, smoothstep) out to the WHOLE
                   ROOM at ctx.Z_END, its centre at ctx.END_AT (30 % across, 38 % down: it spans 6-54 % across); every station's
                   small type fades as it begins (far away it would be specks; the U payoffs too; U6's stays to t_go + 0.7);
                   the stations' veils lift, so the six rows read evenly as one story, top to bottom (1C's three ledgers lie
                   open: chapter 6 untied them); the board's legend card (under row 6) is left out
    the end screen from L(96) - 0.4 (meta.json end_screen.start) NOTHING enters the right 40 % of the frame (the plain dark room
                   beyond the floor): YouTube puts its end-screen elements there. The frame-fixed honesty line (ctx.disclaimer)
                   stays hidden for the whole film; the closing rows carry the honesty line
    line 96        "Seventy-nine years, twenty-eight times as many rupees for a dollar.": 1A's two coin rows (where the film
                   began) glow again: the 1947-48 row and 79 YEARS on "Seventy-nine", the 23 Dec 2026 row and ×28 on
                   "twenty-eight", above the room (the dark surround) with the two dated rates and a thin leader down to 1A
    line 97        "Since the market took over, the climb has roughly tracked the gap in prices.": the market years drawn as two
                   rods from ₹0 on one scale (the part to 1993's ₹31 pale): the actual rate (New York calendar averages, as 3B)
                   draws on to ≈ ₹87 (2025) on "climb", the price-gap path from 1993 to ≈ ₹105 (2025) on "gap": close, the
                   rupee fell a little less (COMPUTED). Never past 2025; no forecast.
    from L(96) + 0.1  the closing rows under the room, left of 54 %, at 64.5 % / 68.5 % of the height: FOR EDUCATION ONLY ·
                   NOT FINANCIAL ADVICE and NOT A FORECAST · ALL ₹ FIGURES NOMINAL (not words of lines 96-97)
    the hold       to the end: a slow 1.2 % push-in about the room's centre; fade-out 0.6 s (scene.py)
CARE: no swell, no "the end" card, no person, nothing anthemic; no forecast.
The sound of the whole film lives at the end of this file (_sound).
"""
import json
import math
import pathlib

import kit
from kit import Txt

import items as IT
from items import ACC_LT, GlowBox, Glint, Ring, Rod, Rule

LIGHT = (240, 234, 220)
LIGHT2 = (212, 204, 188)
PEA = (96, 200, 204)                 # peacock, light enough to read on the dark room


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e95 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole room is reached here
    t_end = L(ctx.FINALE[0]) - 0.4                                    # the end screen starts (meta.json end_screen.start)
    meta = json.loads((pathlib.Path(__file__).resolve().parents[1] / "meta.json").read_text())
    assert abs(meta["end_screen"]["start"] - t_end) < 0.01, (meta["end_screen"]["start"], t_end)
    assert ctx.marks[6].t_in == ctx.t_final
    assert ctx.disclaimer.t_in > film.duration                        # the frame-fixed line is never shown

    ctx.board.legend = ()          # the legend card under row 6 (seen only from chapter 6 on): a pale blur far away; left out
    # ---------------------------------------------------------------- the turn onto U6 (as in every turn)
    ux, uy = ctx.ulabel(6)
    lift = 0.10 * 2160 / 0.62
    dxc, dyc = ctx.B_CX - ux, ctx.B_CY - uy
    n_ = math.hypot(dxc, dyc); dxc, dyc = dxc / n_, dyc / n_
    c0 = (ux + 160 * dxc, uy - 80 + 160 * dyc + lift)
    t_h0 = e95 + 0.50
    film.cam(t_h0, c0[0] - 60 * dxc, c0[1] - 60 * dyc, 0.62, 0.0)
    film.focus(t_h0, ux, uy - 80, 3600, 0.25)
    z0 = 0.63
    t_go = e95 + 1.00                                                 # the payoff is fully engraved by E + 0.95
    film.cam(t_go, c0[0], c0[1], z0, 0.0)
    film.focus(t_go, ux, uy - 80, 3600, 0.24)
    assert ctx.t_final < t_h0 and t_land - t_go > 1.5, (t_go, t_land)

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

    # every station's small type fades as the camera lifts off (far away it would be 1-3 px specks): the room keeps the
    # stations' drawings (coin rows, tokens, ledgers, crates, slips, dials), the J numerals; the U payoffs are type too.
    # The stations' veils lift, so all six rows read evenly far away.
    t_fade = t_go + 0.25
    nfade = nwrap = nveil = 0
    for it in list(film.items):
        if (it is ctx.board or it is ctx.band or it is ctx.disclaimer or it.t_in > t_go
                or isinstance(it, (IT.NumeralLit, IT.Flash, IT.JaaliLight))):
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
    cap = lambda px, ratio: px / (ratio * 0.5 * z2)                  # noqa: E731  world size for a cap height in px
    tw = lambda s, size, font="condb", tr=0.03: kit.text_width(res, s, size, font, tr)   # noqa: E731
    t_rest = film.duration - 0.6
    lw = 1.0 / (0.5 * z2)                                             # world px for 1 px at 1080p
    # ---------------------------------------------------------------- line 96: 1A's two rows glow (79 years, ×28)
    rA, rB = ctx.rates["hook"]
    t79, t28 = W(96, "Seventy-nine") - 0.05, W(96, "twenty-eight") - 0.05
    ax0, ax1, ay = rA.x0, rA.x_of(F.A_R1["coins"]), rA.y
    bx0, bx1, by = rB.x0, rB.x_of(F.A_R2["coins"]), rB.y
    glow = dict(rgb=(40, 166, 172), core=(150, 226, 222))           # peacock: a warm glow does not read on the light cotton
    film.add(GlowBox(ax0 - 80, ay - 80, ax1 + 80, ay + 80, t79, t_out=t_rest, blur=520.0, strength=1.6, **glow))
    film.add(Glint(ax1, ay, t79 + 0.05, 900.0, dur=1.1, strength=0.9))
    film.add(Ring((ax0 + ax1) / 2, ay, 560.0, t79 + 0.05, width=3.0 * lw, rgb=PEA, z=96))
    film.add(GlowBox(bx0 - 80, by - 80, bx1 + 80, by + 80, t28, t_out=t_rest, blur=520.0, strength=1.4, **glow))
    film.add(Glint(bx1, by, t28 + 0.05, 1000.0, dur=1.1, strength=0.9))
    film.add(Ring((bx0 + bx1) / 2, by, (bx1 - bx0) / 2 + 420.0, t28 + 0.05, width=3.0 * lw, rgb=PEA, ry=420.0, z=96))
    # the band above the room (the dark surround): line 96's two figures on its first line, line 97's two rods below
    x_a = wx(0.060)
    s_big = cap(34.0, 0.65)                                           # Eczar caps 0.65: about 34 px at 1080p
    y_big = wy(0.110)
    film.add(Txt(F.SF_79, x_a, y_big, s_big, t79, rgb=LIGHT, font="fig", align="left", track=0.02, z=96))
    w79 = tw(F.SF_79, s_big, "fig", 0.02)
    film.add(Txt("· " + F.SF_X, x_a + w79 + s_big * 0.3, y_big, s_big, t28, rgb=PEA, font="fig", align="left", track=0.02,
                 z=96))
    w_left = w79 + s_big * 0.3 + tw("· " + F.SF_X, s_big, "fig", 0.02)
    assert sy(y_big - s_big * 0.65) > 0.075
    # ---------------------------------------------------------------- line 97: the market years (two rods, one scale)
    t_since, t_climb, t_gap = W(97, "Since"), W(97, "climb"), W(97, "gap")
    s_t = cap(20.5, 0.68)
    head = F.SF_HEAD.replace("SINCE 1993", "1993 = ₹31")
    x_hr = wx(0.535)
    film.add(Txt(head, x_hr, y_big, s_t, t_since, rgb=LIGHT2, font="condb", align="right", track=0.03, z=96))
    assert sx(x_hr - tw(head, s_t)) > sx(x_a + w_left) + 0.02, (sx(x_hr - tw(head, s_t)), sx(x_a + w_left))
    X0r = wx(0.248)                                                   # ₹0 for both rods
    k_r = (wx(0.462) - X0r) / F.SF_PATH                               # world px per ₹1 (the path end at 46.2 %)
    h_rod = 9.0 * lw
    y_p, y_a = wy(0.140), wy(0.178)                                   # the rods' centres
    film.add(Txt(F.SF_PATH_T[0], x_a, y_p + s_t * 0.34, s_t, t_since, rgb=PEA, font="condb", align="left", track=0.03, z=96))
    film.add(Txt(F.SF_ACT_T[0], x_a, y_a + s_t * 0.34, s_t, t_since, rgb=LIGHT, font="condb", align="left", track=0.03, z=96))
    assert sx(x_a + max(tw(F.SF_PATH_T[0], s_t), tw(F.SF_ACT_T[0], s_t))) < sx(X0r) - 0.008
    film.add(Rod(X0r, y_p, h_rod, F.SF_R93 * k_r, F.SF_PATH * k_r, t_since, t_gap - 0.05, dur=0.9, rgb=PEA))
    film.add(Rod(X0r, y_a, h_rod, F.SF_R93 * k_r, F.SF_ACT * k_r, t_since, t_climb - 0.05, dur=0.9, rgb=(226, 190, 112)))
    s_e = cap(22.0, 0.68)
    xe_p, xe_a = X0r + F.SF_PATH * k_r + 14 * lw, X0r + F.SF_ACT * k_r + 14 * lw
    film.add(Txt(F.SF_PATH_T[1], xe_p, y_p + s_e * 0.34, s_e, t_gap + 0.85, rgb=PEA, font="condb", align="left", track=0.03,
                 z=96))
    film.add(Txt(F.SF_ACT_T[1], xe_a, y_a + s_e * 0.34, s_e, t_climb + 0.85, rgb=LIGHT, font="condb", align="left", track=0.03,
                 z=96))
    assert sx(xe_p + tw(F.SF_PATH_T[1], s_e)) < 0.540, sx(xe_p + tw(F.SF_PATH_T[1], s_e))
    assert sy(y_a + h_rod) < sy(IT.RUN_Y0) - 0.01, (sy(y_a + h_rod), sy(IT.RUN_Y0))   # the band stays above the cotton
    assert sy(y_p - s_e * 0.68) > sy(y_big) + 0.004
    # ---------------------------------------------------------------- from the landing: the closing rows under the room
    t_close = L(ctx.FINALE[0]) + 0.1
    x_l = wx(0.060)
    wmax = (0.535 - 0.060) * kit.FW / z2                             # each row ends left of 53.5 % (both framings)
    c_cond = lambda px: px / (0.68 * 0.5 * z2)                       # noqa: E731  Martel Sans caps 0.68
    s1 = min(c_cond(28.0), kit.fit(res, F.END_ROWS[0], wmax, "condb", 0.04))
    s2 = min(s1, kit.fit(res, F.END_ROWS[1], wmax, "condb", 0.04))
    assert s2 * 0.68 * 0.5 * z2 > 22.0, s2 * 0.68 * 0.5 * z2          # still big: at least 22 px caps
    y1, y2 = wy(0.645), wy(0.685)
    film.add(Txt(F.END_ROWS[0], x_l, y1, s1, t_close, rgb=LIGHT, font="condb", align="left", track=0.04, z=96))
    film.add(Txt(F.END_ROWS[1], x_l, y2, s2, t_close + 0.2, rgb=LIGHT2, font="condb", align="left", track=0.04, z=96))
    for s_, sz_ in zip(F.END_ROWS, (s1, s2)):
        x_r2 = x_l + kit.text_width(res, s_, sz_, "condb", 0.04)
        assert sx(x_r2) < 0.54 and sx(x_r2, z1) < 0.54, (s_, sx(x_r2))
    # the right 40 % stays the plain dark: the room, the glows, the labels and the rows are left of 56 %
    assert sx(r_) < 0.56 and sx(r_, z1) < 0.56 and sx(l_) > 0.04
    assert sy(b_, z1) < 0.62 and 0.685 < 0.74
    ctx.t_close = t_close
    ctx.finale_times = dict(t_go=t_go, t_land=t_land, t79=t79, t28=t28, t_since=t_since, t_climb=t_climb, t_gap=t_gap,
                            t_close=t_close, caps=(s1 * 0.68 * 0.5 * z2, s2 * 0.68 * 0.5 * z2, s_t * 0.68 * 0.5 * z2))
    snd = globals().get("_sound")
    if snd:                                   # deferred: built only when the cue list is asked for (render.py --cues)
        _all = type(film).all_cues

        def all_cues(_f=film):
            if not getattr(_f, "_l039_sound", False):
                snd(_f, ctx, t_go, t_land)
                _f._l039_sound = True
            return _all(_f)
        film.all_cues = all_cues


# ---------------------------------------------------------------- the sound of the exchange house
# item class -> {its cue kind: (our kind, gain)}; a kind not listed is dropped (None = silent on purpose). make_sfx.py
# synthesises the kinds: a quiet room in the afternoon, restrained (no cash register, no siren, no sting).
VOICE = {
    "PayoffPlate": {"stamp": ("engrave", 0.10)}, "Flash": {"stamp": None}, "NumeralLit": {"pop": ("enamel", 0.06)},
    "Slip": {"pop": ("slip", 0.07)}, "Tag": {"pop": ("slip", 0.07)}, "HabitRail": {"pop": ("slip", 0.08)}, "Ping": {"pop": None},
    "CoinRow": {"ticks": ("coin", 0.07)}, "DropCoin": {"ticks": ("coin", 0.07)},
    "TokenPile": {"ticks": ("token", 0.06), "slide": ("bar", 0.05)}, "TokenFlight": {"ticks": ("token", 0.05), "whoosh": ("air", 0.04)},
    "BasketRow": {"ticks": ("tick", 0.04)}, "WeekSlips": {"tick": ("tick", 0.04)}, "Dial": {"tick": ("tick", 0.05)},
    "QuoteSheet": {"pencil": ("pencil", 0.05)}, "Bracket": {"pencil": ("pencil", 0.05)}, "ReserveChart": {"pencil": ("pencil", 0.05)},
    "ThreadLine": {"pencil": ("pencil", 0.05)},
    "Ledger": {"pop": None, "snip": ("string", 0.09), "slide": ("page", 0.08)},
    "AnswerLedger": {"pop": None, "snip": ("string", 0.09), "slide": ("page", 0.08)},
    "GoldCrate": {"shimmer": None, "slide": ("crate", 0.09)}, "CrateBack": {"shimmer": None, "slide": ("crate", 0.09)},
    "Thread": {"snip": ("snap", 0.10)}, "BrassBar": {"slide": ("bar", 0.07)}, "MoveWeight": {"slide": ("weight", 0.09)},
    "Cushion": {"slide": ("cushion", 0.10)}, "StrongLid": {"snip": ("lid", 0.10), "slide": None},
    "Recorder": {"slide": ("scratch", 0.08)}, "Dockets": {"slide": ("paper", 0.07)}, "InkStamp": {"stamp": ("stamp", 0.12)},
}
TEXTURES = ("room", "air")
DURS = {"coin": 0.7, "token": 0.8, "tick": 0.6}
HITS = ("stamp", "lid", "crate", "slip", "weight", "cushion", "bar", "page", "string", "snap", "paper", "engrave")


def _sound(film, ctx, t_go, t_land):
    """The whole film's effects, restrained and of the exchange house: the items' own cues re-voiced by the item that makes
    them (make_sfx.py synthesises the kinds), plus, placed here: a quiet room in the afternoon under everything (a ceiling fan
    turning far off and a faint street murmur through the jaali, 12 s segments, so the word guard can turn one down), a soft
    air movement under the camera glides and under the lift-off; the first line is the voice alone (the room fades in as it
    ends). Restraint (L036-L038's rules): one of a kind per gap, hits nudged into the gaps between words, no small tick on a
    line's first word, the dated figures of 6D (lines 89-90) sparser and softer; 1C's ledgers opening far away in chapter VI are
    silent (only 6F's are heard); the voice always wins (make_sfx.py's guard turns down anything still under a word). Builds
    the final cue list (film.sfx) and turns the automatic cues off, so render.py --cues writes it."""
    L, E, W = ctx.L, ctx.E, ctx.W
    n_lines = ctx.FINALE[1]
    speech = [(L(i) - 0.12, E(i)) for i in range(1, n_lines + 1)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    calm = [(L(89) - 0.3, E(90) + 0.4)]

    def zone_gain(t):
        return 0.6 if any(a_ <= t <= b_ for a_, b_ in calm) else 1.0

    far = {id(lg) for lg in ctx.loops}
    out = []
    ctx.unvoiced = {}
    for it in film.items:
        if not it.sfx:
            continue
        name = type(it).__name__
        table = VOICE.get(name, {})
        cues = [c for c in it.cues() if c[1] is not None and 0 <= c[1] <= film.duration and c[1] >= it.t_in - 0.05]
        for kind, t, gain, kw in cues:
            if id(it) in far and t > E(80):                            # 1C's ledgers open while the camera is at 6F
                continue
            if kind not in table:
                ctx.unvoiced[(name, kind)] = ctx.unvoiced.get((name, kind), 0) + 1
                continue
            v = table[kind]
            if v is None:
                continue
            c = {"type": v[0], "t": round(t, 3), "gain": round(v[1] * zone_gain(t), 4)}
            if "dur" in kw and v[0] in DURS:
                c["dur"] = round(min(2.0, max(0.3, float(kw["dur"]))), 3)
            elif v[0] in DURS:
                c["dur"] = DURS[v[0]]
            out.append(c)
    # the camera glides: a very soft air movement (never in the lift-off: it has its own)
    whoosh = [c for c in type(film).all_cues(film) if c["type"] == "whoosh"] if film.auto_whoosh else []
    for c in whoosh:
        t = c["t"]
        if t_go - 0.3 < t < t_land + 0.5:
            continue
        out.append({"type": "air", "t": round(t, 3), "gain": round(0.04 * zone_gain(t), 4), "dur": 0.9})
    # restrained: never two of a kind within its gap, never two hits within 0.12 s; the calm span sparser still
    out.sort(key=lambda c: (c["t"], 0 if c["type"] in HITS else 1))
    kept, last, last_any = [], {}, -9.0
    for c in out:
        k = c["type"]
        gap = 0.6 if k in ("slip", "engrave", "bar", "crate", "stamp", "weight", "page", "string") else 0.5 if k in ("pencil", "coin", "token", "tick") else 0.25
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
    # the finale: the lift-off's air
    out.append({"type": "air", "t": round(t_go - 0.05, 3), "gain": 0.06, "dur": round(t_land - t_go + 0.2, 3)})
    # the room bed (12 s segments every 10 s) from the end of line 1 (the hook: the voice alone)
    seg, pitch = 12.0, 10.0
    t0 = E(1) - 1.0
    while t0 < film.duration - 1.0:
        d = min(seg, film.duration - t0)
        out.append({"type": "room", "t": round(t0, 3), "gain": 0.022, "dur": round(d, 3)})
        t0 += pitch
    # no small tick on a line's first word (it can turn a consonant into another)
    starts = [L(i) for i in range(1, n_lines + 1)]
    out = [c for c in out if not (c["type"] in ("slip", "pencil", "tick", "coin", "token", "enamel", "engrave")
                                  and any(s0_ - 0.06 < c["t"] < s0_ + 0.42 for s0_ in starts))]
    # the hit sounds are nudged into the nearest gap between words (at most 0.1 s earlier or 0.45 s later)
    wl = json.loads((pathlib.Path(__file__).resolve().parents[1] / "audio" / "words.json").read_text())["lines"]
    spans = sorted((a_, max(b_, a_ + 0.08)) for ws in wl.values() for a_, b_ in ws)

    def free(t0_, d):
        return not any(a_ < t0_ + d and t0_ < b_ for a_, b_ in spans if a_ < t0_ + d + 1 and b_ > t0_ - 1)
    for c in out:
        d = {"stamp": 0.2, "lid": 0.3, "crate": 0.25, "slip": 0.1, "weight": 0.25, "cushion": 0.3, "bar": 0.3, "page": 0.35,
             "string": 0.25, "snap": 0.15, "paper": 0.3, "engrave": 0.3}.get(c["type"])
        if d is None or free(c["t"], d):
            continue
        for dt in [k * 0.02 for k in range(1, 23)] + [-k * 0.02 for k in range(1, 6)]:
            if free(c["t"] + dt, d):
                c["t"] = round(c["t"] + dt, 3)
                break
    # soft touches never sit under a word at full gain (hits keep theirs; make_sfx.py guards the rest)
    for c in out:
        if c["type"] in ("air", "pencil", "tick", "coin", "token", "slip", "enamel", "scratch") and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.6, 4)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
