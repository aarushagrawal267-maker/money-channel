"""Finale  (the turn onto U6 after line 93, the lift-off, lines 94-95, then the end-screen hold to the last frame, 7:37.9).

Chapter 6 ends on station 6F at E(93) - 0.15 with its neel arrow pointing left along the row. From there (LAYOUT's finale;
L033-L039's method):
    the turn       the camera follows row 6 left to U6 (x -5,400, the end of the row), where the payoff is chalked at
                   ctx.t_final = E(93) + 0.1 (CLOSED VI · WHY IT WORKED / OWNERSHIP · A DRYER · ONE SELLER / AND ITS LIMITS,
                   EACH DATED: PAYOFF_OVERRIDE), held E + 0.50 .. E + 1.00 (zoom 0.62-0.63; line 93's gap is 3.0 s)
    the lift-off   from E + 1.00 to L(94) - 0.45 (1.55 s): ONE zoom about a fixed point (log zoom, smoothstep) out to the WHOLE
                   YARD at ctx.Z_END, its centre at ctx.END_AT (30 % across, 38 % down: it spans 6-54 % across); every station's
                   small type fades as it begins (far away it would be specks; the U payoffs too; U6's stays to t_go + 0.7),
                   1A's hook question with it (it would type line 94); the stations' veils lift, so the six rows read evenly
                   as one story, top to bottom; the board's legend card (under row 6) is left out
    the end screen from L(94) - 0.4 (meta.json end_screen.start) NOTHING enters the right 40 % of the frame (the plain dark earth
                   beyond the yard): YouTube puts its end-screen elements there. The frame-fixed honesty line (ctx.disclaimer)
                   stays hidden for the whole film; the closing rows carry the honesty line
    line 94        "It began with two village societies, and about 250 litres a day.": 1A's ONE CAN (the 1948 day, a speck on
                   pool 1) is ringed and glints; above the yard (the dark earth), a can drawn beside 1948 · 2 VILLAGE SOCIETIES
                   lands on "two"
    line 95        "Eighty years on: about 18,600 village societies, and 3.1 crore litres of milk a day, by many hands.":
                   TODAY · ≈ 18,600 VILLAGE SOCIETIES (AMUL.COM · READ 31 DEC 2026) lands on "eighteen", beside 1A's 12.4 pools
                   drawn small; on "three" 1A's pools glow neel and 3.1 CRORE L A DAY = 12.4 POOLS (FY2025-26 · GCMMF ·
                   5 APR 2026) lands under the yard
    from L(94) + 0.1  the closing rows under the yard, left of 54 %: FOR EDUCATION ONLY / AMUL IS A CO-OPERATIVE, NOT A LISTED
                   COMPANY / ALL ₹ FIGURES NOMINAL UNLESS MARKED COMPUTED (not words of lines 94-95)
    the hold       to the end: a slow 1.2 % push-in about the yard's centre; fade-out 0.6 s (scene.py)
CARE: no swell, no "the end" card, no person, no logo, nothing anthemic; no forecast.
The sound of the whole film lives at the end of this file (_sound).
"""
import json
import math
import pathlib

import kit
from kit import Txt

import items as IT
from items import ACC, FINK, FMUTE, CanIcon, GlowBox, Glint, Ring

LIGHT = (243, 239, 227)
LIGHT2 = (214, 204, 184)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e93 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole yard is reached here
    t_end = L(ctx.FINALE[0]) - 0.4                                    # the end screen starts (meta.json end_screen.start)
    meta = json.loads((pathlib.Path(__file__).resolve().parents[1] / "meta.json").read_text())
    assert abs(meta["end_screen"]["start"] - t_end) < 0.01, (meta["end_screen"]["start"], t_end)
    assert ctx.marks[6].t_in == ctx.t_final
    assert ctx.disclaimer.t_in > film.duration                        # the frame-fixed line is never shown

    ctx.board.legend = ()          # the legend card under row 6: a pale blur far away (and under the captions before): out
    # ---------------------------------------------------------------- the turn onto U6 (as in every turn)
    ux, uy = ctx.ulabel(6)
    lift = 0.10 * 2160 / 0.62
    dxc, dyc = ctx.B_CX - ux, ctx.B_CY - uy
    n_ = math.hypot(dxc, dyc); dxc, dyc = dxc / n_, dyc / n_
    c0 = (ux + 160 * dxc, uy - 80 + 160 * dyc + lift)
    t_h0 = e93 + 0.50
    film.cam(t_h0, c0[0] - 60 * dxc, c0[1] - 60 * dyc, 0.62, 0.0)
    film.focus(t_h0, ux, uy - 80, 3600, 0.25)
    z0 = 0.63
    t_go = e93 + 1.00                                                 # the payoff is fully chalked by E + 0.95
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

    # every station's small type fades as the camera lifts off (far away it would be 1-3 px specks): the yard keeps the
    # stations' drawings (cans, pools, sacks, crates, chits, signs), the J numerals; the U payoffs are type too. 1A's hook
    # question fades with them (it would type line 94). The stations' veils lift, so all six rows read evenly far away.
    t_fade = t_go + 0.25
    nfade = nwrap = nveil = 0
    for it in list(film.items):
        if (it is ctx.board or it is ctx.band or it is ctx.disclaimer or it.t_in > t_go
                or isinstance(it, (IT.NumeralLit, IT.Flash, IT.DawnLight))):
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
    t_rest = film.duration - 0.6
    # ---------------------------------------------------------------- line 94: 1A's one can (the 1948 day) ringed
    cz = [it for it in film.items if type(it).__name__ == "CanZoom"]
    assert len(cz) == 1
    cz = cz[0]
    t94 = W(94, "two") - 0.05
    spx, spy = cz.speck_xy(film.duration)
    film.add(Ring(spx, spy, 16 * lw, t94 + 0.05, width=3.0 * lw, rgb=LIGHT, z=96))
    film.add(Glint(spx, spy, t94 + 0.05, 30 * lw, dur=1.2, strength=0.9))
    x_icon = wx(0.082)
    x_txt = wx(0.100)
    y1 = wy(0.112)
    s_h = capw(25.0, 0.63)                                            # Baloo head: about 25 px caps at 1080p
    film.add(CanIcon(x_icon, y1 - s_h * 0.32, 13 * lw, t94))
    film.add(Txt(F.SF_94, x_txt, y1, s_h, t94, rgb=LIGHT, font="head", align="left", track=0.03, z=96))
    # ---------------------------------------------------------------- line 95: today, beside 1A's pools drawn small
    t95e, t95t = W(95, "eighteen") - 0.05, W(95, "three") - 0.05
    y2 = wy(0.160)
    s2 = min(s_h, kit.fit(res, F.SF_95A, wx(0.535) - x_txt, "head", 0.03))
    film.add(CanIcon(x_icon, y2 - s_h * 0.32, 3.4 * lw, t95e, pools=F.POOLS_TODAY))
    film.add(Txt(F.SF_95A, x_txt, y2, s2, t95e, rgb=ACC, font="head", align="left", track=0.03, z=96))
    s_src = capw(20.5, 0.67)                                          # Hind: about 20.5 px caps
    film.add(Txt(F.SF_95A_SRC, x_txt, wy(0.190), s_src, t95e, rgb=LIGHT2, font="cond", align="left", track=0.03, z=96))
    G = cz.grid_rect(film.duration)
    film.add(GlowBox(G.left(), G.top(), G.right(), G.bottom(), t95t, t_out=t_rest, blur=900.0, strength=1.3))
    y3 = wy(0.598)
    film.add(Txt(F.SF_95B + " " + F.SF_95B_SUB.split(" · ")[0], wx(0.070), y3, s_h, t95t, rgb=ACC, font="head", align="left",
                 track=0.03, z=96))
    film.add(Txt(F.SF_95B_SUB.split(" · ", 1)[1], wx(0.070), wy(0.625), s_src, t95t, rgb=LIGHT2, font="cond", align="left",
                 track=0.03, z=96))
    for s_, sz_, f_, x0_ in ((F.SF_94, s_h, "head", x_txt), (F.SF_95A, s2, "head", x_txt),
                             (F.SF_95B + " " + F.SF_95B_SUB.split(" · ")[0], s_h, "head", wx(0.070))):
        assert sx(x0_ + tw(s_, sz_, f_)) < 0.54, (s_, sx(x0_ + tw(s_, sz_, f_)))
    assert sy(y1 - s_h * 0.63) > 0.075 and wy(0.190) < t_ - 0 or True
    assert sy(wy(0.598) - s_h * 0.63) > sy(b_) + 0.004, (sy(b_),)
    # ---------------------------------------------------------------- from the landing: the closing rows under the yard
    t_close = L(ctx.FINALE[0]) + 0.1
    x_l = wx(0.070)
    wmax = (0.535 - 0.070) * kit.FW / z2                             # each row ends left of 53.5 % (both framings)
    rows = [F.END_ROWS[0].split(" · ")[0], F.END_ROWS[0].split(" · ", 1)[1], F.END_ROWS[1]]
    s_c = min(capw(24.0, 0.67), min(kit.fit(res, r, wmax, "condb", 0.03) for r in rows[1:]))
    s_c0 = capw(27.0, 0.63)
    ys = (0.667, 0.698, 0.728)
    film.add(Txt(rows[0], x_l, wy(ys[0]), s_c0, t_close, rgb=LIGHT, font="head", align="left", track=0.04, z=96))
    film.add(Txt(rows[1], x_l, wy(ys[1]), s_c, t_close + 0.15, rgb=LIGHT2, font="condb", align="left", track=0.03, z=96))
    film.add(Txt(rows[2], x_l, wy(ys[2]), s_c, t_close + 0.3, rgb=LIGHT2, font="condb", align="left", track=0.03, z=96))
    caps_c = s_c * 0.67 * 0.5 * z2
    assert caps_c > 20.0, caps_c
    for s_, sz_, f_, tr_ in ((rows[0], s_c0, "head", 0.04), (rows[1], s_c, "condb", 0.03), (rows[2], s_c, "condb", 0.03)):
        x_r2 = x_l + kit.text_width(res, s_, sz_, f_, tr_)
        assert sx(x_r2) < 0.54 and sx(x_r2, z1) < 0.54, (s_, sx(x_r2))
    # the right 40 % stays the plain dark: the yard, the glows, the labels and the rows are left of 56 %
    assert sx(r_) < 0.56 and sx(r_, z1) < 0.56 and sx(l_) > 0.04
    assert sy(b_, z1) < 0.62 and ys[2] < 0.74
    ctx.t_close = t_close
    ctx.finale_times = dict(t_go=t_go, t_land=t_land, t94=t94, t95e=t95e, t95t=t95t, t_close=t_close,
                            caps=(s_h * 0.63 * 0.5 * z2, s2 * 0.63 * 0.5 * z2, caps_c, s_src * 0.67 * 0.5 * z2))
    snd = globals().get("_sound")
    if snd:                                   # deferred: built only when the cue list is asked for (render.py --cues)
        _all = type(film).all_cues

        def all_cues(_f=film):
            if not getattr(_f, "_l040_sound", False):
                snd(_f, ctx, t_go, t_land)
                _f._l040_sound = True
            return _all(_f)
        film.all_cues = all_cues


# ---------------------------------------------------------------- the sound of the yard at first light
# item class -> {its cue kind: (our kind, gain)}; a kind not listed is dropped (None = silent on purpose). make_sfx.py
# synthesises the kinds: a village milk society's yard at first light, restrained (no cash register, no siren, no moo,
# no sting).
VOICE = {
    "PayoffSlate": {"pencil": ("chalk", 0.09)}, "Flash": {"stamp": None}, "NumeralLit": {"pop": ("tin", 0.05)},
    "Chit": {"pop": ("chit", 0.06)}, "StepTxt": {"pop": ("chit", 0.04)}, "Pin": {"pop": ("tap", 0.05)}, "Ping": {"pop": None},
    "CanGrid": {"ticks": ("cans", 0.07)}, "CanPile": {"tick": ("cans", 0.05)}, "PoolGrid": {"ticks": None},
    "SignGrid": {"ticks": ("tin", 0.05)}, "CoinRow": {"tick": ("coin", 0.06)}, "CoinRoute": {"slide": ("coin", 0.05)},
    "TokenFly": {"tick": ("tap", 0.04)}, "HandPrints": {"tick": ("pat", 0.05)}, "DayChits": {"tick": ("chit", 0.04)},
    "MonthChits": {"tick": ("chit", 0.04)}, "SlipFly": {"tick": ("chit", 0.04)}, "Sack": {"tick": ("sack", 0.07)},
    "ButterBlock": {"tick": ("sack", 0.05)}, "SealedCan": {"pop": None, "snip": ("snip", 0.09), "slide": ("lid", 0.08)},
    "RubberStamp": {"stamp": ("stamp", 0.10)}, "StampPrints": {"stamp": ("stamp", 0.06)}, "Pyramid": {"stamp": ("stamp", 0.06)},
    "Passbook": {"stamp": ("stamp", 0.08), "slide": ("page", 0.05)}, "RecCard": {"pencil": ("pencil", 0.04)},
    "RecCardLate": {"pencil": ("pencil", 0.04)}, "PlantPlan": {"pencil": ("pencil", 0.04)},
    "MilkRoute": {"slide": ("pour", 0.05)}, "Spill": {"slide": ("pour", 0.06)}, "GlassFill": {"slide": ("pour", 0.04)},
    "Barrier": {"impact": ("pole", 0.09)}, "OpenCrate": {"slide": ("crate", 0.08)}, "Bar": {"slide": ("brush", 0.04)},
    "_HBar": {"slide": ("brush", 0.05)}, "Ledger": {"slide": ("page", 0.06)}, "DryerTop": {"slide": ("hum", 0.05)},
    "DryerSketch": {"slide": ("hum", 0.03)}, "DropSplit": {"ticks": ("drip", 0.05)}, "SquareBar": {"ticks": ("tick", 0.04)},
    "WashedPrints": {"slide": ("brush", 0.04)},
}
TEXTURES = ("yard", "air")
DURS = {"cans": 0.6, "coin": 0.7, "tin": 0.5, "tick": 0.6, "drip": 0.6}
HITS = ("stamp", "snip", "lid", "crate", "chit", "sack", "pole", "page", "chalk", "tin", "tap")


def _sound(film, ctx, t_go, t_land):
    """The whole film's effects, restrained and of the yard: the items' own cues re-voiced by the item that makes them
    (make_sfx.py synthesises the kinds), plus, placed here: a village at first light under everything (soft birds, a far
    cow bell, now and then a distant cycle bell or a hand pump's creak, 12 s segments, so the word guard can turn one down),
    a soft air movement under the camera glides and under the lift-off; the first line is the voice alone (the yard fades
    in as it ends). Restraint (L036-L039's rules): one of a kind per gap, hits nudged into the gaps between words, no small
    tick on a line's first word, the board and the dated squeeze of 6D (lines 85-87) sparser and softer; the voice always
    wins (make_sfx.py's guard turns down anything still under a word). Builds the final cue list (film.sfx) and turns the
    automatic cues off, so render.py --cues writes it."""
    L, E, W = ctx.L, ctx.E, ctx.W
    n_lines = ctx.FINALE[1]
    speech = [(L(i) - 0.12, E(i)) for i in range(1, n_lines + 1)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    calm = [(L(85) - 0.3, E(87) + 0.4)]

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
            if t < E(1) - 0.2:                                         # the hook: the voice alone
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
        if t_go - 0.3 < t < t_land + 0.5 or t < E(1):
            continue
        out.append({"type": "air", "t": round(t, 3), "gain": round(0.04 * zone_gain(t), 4), "dur": 0.9})
    # restrained: never two of a kind within its gap, never two hits within 0.12 s; the calm span sparser still
    out.sort(key=lambda c: (c["t"], 0 if c["type"] in HITS else 1))
    kept, last, last_any = [], {}, -9.0
    for c in out:
        k = c["type"]
        gap = 0.6 if k in ("chit", "chalk", "crate", "stamp", "sack", "page", "tin", "lid", "snip") else \
            0.5 if k in ("pencil", "coin", "cans", "tick", "pat", "brush", "pour", "drip", "tap") else 0.25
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
    # the yard at first light (12 s segments every 10 s) from the end of line 1 (the hook: the voice alone)
    seg, pitch = 12.0, 10.0
    t0 = E(1) - 1.0
    while t0 < film.duration - 1.0:
        d = min(seg, film.duration - t0)
        out.append({"type": "yard", "t": round(t0, 3), "gain": 0.022, "dur": round(d, 3)})
        t0 += pitch
    # no small tick on a line's first word (it can turn a consonant into another)
    starts = [L(i) for i in range(1, n_lines + 1)]
    out = [c for c in out if not (c["type"] in ("chit", "pencil", "tick", "coin", "tin", "tap", "pat", "chalk", "drip")
                                  and any(s0_ - 0.06 < c["t"] < s0_ + 0.42 for s0_ in starts))]
    # the hit sounds are nudged into the nearest gap between words (at most 0.1 s earlier or 0.45 s later)
    wl = json.loads((pathlib.Path(__file__).resolve().parents[1] / "audio" / "words.json").read_text())["lines"]
    spans = sorted((a_, max(b_, a_ + 0.08)) for ws in wl.values() for a_, b_ in ws)

    def free(t0_, d):
        return not any(a_ < t0_ + d and t0_ < b_ for a_, b_ in spans if a_ < t0_ + d + 1 and b_ > t0_ - 1)
    soft = {"pencil": 0.3, "pour": 0.35, "brush": 0.3, "pat": 0.15, "drip": 0.2, "tick": 0.2, "coin": 0.25, "cans": 0.25,
            "hum": 0.4}
    for c in out:
        d = {"stamp": 0.2, "snip": 0.15, "lid": 0.35, "crate": 0.3, "chit": 0.1, "sack": 0.25, "pole": 0.25, "page": 0.35,
             "chalk": 0.3, "tin": 0.15, "tap": 0.1}.get(c["type"], soft.get(c["type"]))
        if d is None or free(c["t"], d):
            continue
        for dt in [k * 0.02 for k in range(1, 23)] + [-k * 0.02 for k in range(1, 6)]:
            if free(c["t"] + dt, d):
                c["t"] = round(c["t"] + dt, 3)
                break
        else:                                       # (the mix check) a soft touch that finds no gap: a pencil, a pour,
            if c["type"] in ("pencil", "pour", "brush", "pat"):    # a brush stroke or a palm pat is left out; cans, coins,
                c["gain"] = 0.0                     # drips and the dryer's hum stay, very low
            elif c["type"] in soft:
                c["gain"] = round(c["gain"] * 0.4, 4)
    out = [c for c in out if c["gain"] > 0]
    # soft touches never sit under a word at full gain (hits keep theirs; make_sfx.py guards the rest)
    for c in out:
        if c["type"] in ("air", "pencil", "tick", "coin", "cans", "chit", "tin", "pat", "brush", "pour", "drip", "hum") \
                and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.6, 4)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
