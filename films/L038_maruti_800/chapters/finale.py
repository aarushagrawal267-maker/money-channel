"""Finale  (the turn onto U6 after line 94, the lift-off, lines 95-96, then the end-screen hold to the last frame, 7:21.8).

Chapter 6 ends on station 6F at E(94) - 0.15 with its firebrick arrow pointing left along the row. From there (LAYOUT's
finale; L033-L037's method):
    the turn       the camera follows row 6 left to U6 (x -5,400, the end of the row), where stage 1's payoff is stencilled
                   at ctx.t_final = E(94) + 0.1 (STOP VI · THE LESSON / THE NEED · A PARTNER · LOCAL SUPPLIERS / AND HONEST
                   LIMITS), held E + 0.50 .. E + 1.00 (zoom 0.62-0.63; line 94's gap is 3.0 s, so the hold is short; the payoff
                   is whole by E + 0.95 and stays readable into the first part of the lift-off)
    the lift-off   from E + 1.00 to L(95) - 0.45 (1.55 s): ONE zoom about a fixed point (log zoom, smoothstep) out to the WHOLE HALL at
                   ctx.Z_END, its centre at ctx.END_AT (30 % across, 38 % down: it spans 6-54 % across); every station's small
                   type fades as it begins (far away it would be specks; the U payoffs too; the J numerals stay; U6's payoff
                   stays to t_go + 0.7 so it reads whole); the stations' veils lift, so the six rows read evenly as one
                   story, top to bottom; the board's legend card (under row 6, seen only from 6F on) is left out
    the end screen from L(95) - 0.4 (meta.json end_screen.start) NOTHING enters the right 40 % of the frame (the plain dark
                   surround beyond the hall): YouTube puts its end-screen elements there. The frame-fixed honesty line
                   (top right, ctx.disclaimer) was shown in 6D-6E only; the closing rows carry it now. The courier (the last
                   800, firebrick) is parked on row 6's belt at the hall's bottom left.
    line 95        "Forty thousand cars a year was once the whole country.": 1A's one tray, where the film began, glows
                   firebrick on "Forty", with 1983 · ALL OF INDIA above the hall and a thin leader down to it
    line 96        "Now it's about six days, built on one small car and many hands.": 1A's 60.6-tray yard glows on "six" (≈ 6
                   DAYS above it); on "many" the whole line glows softly and the supplier lanes of IV glint ("many hands")
    from L(95) + 0.1  the closing rows under the hall, left of 54 %, at 65.5 % / 69.5 % of the height: FOR EDUCATION ONLY ·
                   NOT INVESTMENT ADVICE and PAST RESULTS DON'T GUARANTEE FUTURE RETURNS (not words of line 96)
    the hold       to the end: a slow 1.2 % push-in about the hall's centre; fade-out 0.6 s (scene.py)
CARE: no swell, no "the end" card, no person, nothing anthemic: the finale restates the two numbers and the many hands.
The sound of the whole film lives at the end of this file (_sound).
"""
import json
import math
import pathlib

import kit
from kit import Txt

import items as IT
from items import FIRE, FIRE_LT, GlowBox, Glint, LineGlow, Rule

LIGHT = (240, 236, 224)
LIGHT2 = (214, 208, 192)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e94 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole hall is reached here
    t_end = L(ctx.FINALE[0]) - 0.4                                    # the end screen starts (meta.json end_screen.start)
    meta = json.loads((pathlib.Path(__file__).resolve().parents[1] / "meta.json").read_text())
    assert abs(meta["end_screen"]["start"] - t_end) < 0.01, (meta["end_screen"]["start"], t_end)
    assert ctx.marks[6].t_in == ctx.t_final
    assert ctx.disclaimer.t_out is not None and ctx.disclaimer.t_out + 0.6 < t_end, ctx.disclaimer.t_out

    ctx.board.legend = ()          # the legend card under row 6 (seen only from 6F on): a pale blur far away; left out
    # ---------------------------------------------------------------- the turn onto U6 (as in every turn)
    ux, uy = ctx.ulabel(6)
    lift = 0.10 * 2160 / 0.62
    dxc, dyc = ctx.B_CX - ux, ctx.B_CY - uy
    n_ = math.hypot(dxc, dyc); dxc, dyc = dxc / n_, dyc / n_
    c0 = (ux + 160 * dxc, uy - 80 + 160 * dyc + lift)
    t_h0 = e94 + 0.50
    film.cam(t_h0, c0[0] - 60 * dxc, c0[1] - 60 * dyc, 0.62, 0.0)
    film.focus(t_h0, ux, uy - 80, 3600, 0.25)
    z0 = 0.63
    t_go = e94 + 1.00                                                # the payoff is fully stencilled by E + 0.95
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

    # every station's small type fades as the camera lifts off (far away it would be 1-3 px specks): the hall keeps the
    # stations' drawings (trays, cars, crates, cards, tags, the rack), the J numerals; the U payoffs are type too. The
    # stations' veils lift, so all six rows read evenly far away.
    t_fade = t_go + 0.25
    nfade = nwrap = nveil = 0
    for it in list(film.items):
        if (it is ctx.board or it is ctx.band or it is ctx.disclaimer or it.t_in > t_go
                or isinstance(it, (IT.NumeralLit, IT.Flash, IT.Courier, IT.SunBands))):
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

    def find(cls, ch, k, pick=None):
        out = []
        sx_, sy_ = ctx.st(ch, k)
        for it in film.items:
            if type(it).__name__ != cls:
                continue
            x = getattr(it, "x", getattr(it, "x0", None))
            y = getattr(it, "y", getattr(it, "y0", None))
            if x is None or y is None or abs(y - sy_) > 1100 or abs(x - sx_) > 2700:
                continue
            if pick is None or pick(it):
                out.append(it)
        assert len(out) >= 1, (cls, ch, k)
        return out

    res = doc.res()
    cap = lambda px, ratio: px / (ratio * 0.5 * z2)                  # noqa: E731  world size for a cap height in px
    t_rest = film.duration - 0.6
    # ---------------------------------------------------------------- line 95: 1A's one tray glows (1983: all of India)
    trays = find("TrayYard", 1, 0)
    one = [g for g in trays if abs(g.n - 1) < 1e-9 and g.cols == 1]
    yard = [g for g in trays if abs(g.n - F.TRAYS_FY26) < 1e-9]
    assert len(one) == 1 and len(yard) == 1, (len(one), len(yard))
    one, yard = one[0], yard[0]
    t40, t6 = W(95, "Forty") - 0.05, W(96, "six") - 0.05
    ox0, oy0, ox1, oy1 = one.span()
    film.add(GlowBox(ox0 - 40, oy0 - 40, ox1 + 40, oy1 + 40, t40, t_out=t_rest, blur=480.0, strength=1.5))
    film.add(Glint((ox0 + ox1) / 2, (oy0 + oy1) / 2, t40 + 0.05, 900.0, dur=1.1, strength=0.8))
    yx0, yy0, yx1, yy1 = yard.span()
    film.add(GlowBox(yx0 - 40, yy0 - 40, yx1 + 40, yy1 + 40, t6, t_out=t_rest, blur=520.0, strength=1.2))
    film.add(Glint(yx1 + 60, (yy0 + yy1) / 2, t6 + 0.05, 1000.0, dur=1.1, strength=0.8))
    # the two labels above the hall (the dark surround), thin leaders down to the tray and the yard
    s_lab = cap(27.0, 0.80)                                           # stencil caps 0.80: about 27 px at 1080p
    y_lab = wy(0.150)
    x_a = wx(0.060)
    film.add(Txt(F.FIN_1983, x_a, y_lab, s_lab, t40, rgb=LIGHT, font="stencil", align="left", track=0.05, z=96))
    wa = kit.text_width(res, F.FIN_1983, s_lab, "stencil", 0.05)
    x_b = x_a + wa + s_lab * 0.9
    film.add(Txt(F.FIN_DAYS, x_b, y_lab, s_lab, t6, rgb=LIGHT, font="stencil", align="left", track=0.05, z=96))
    wb = kit.text_width(res, F.FIN_DAYS, s_lab, "stencil", 0.05)
    lw = 0.9 / (0.5 * z2)                                             # a 1 px line
    film.add(Rule(((ox0 + ox1) / 2, y_lab + s_lab * 0.25), ((ox0 + ox1) / 2, oy0 - 120), t40 + 0.1, dur=0.45, width=2.2 * lw,
                  rgb=FIRE_LT, z=96))
    film.add(Rule((x_b + wb * 0.5, y_lab + s_lab * 0.25), ((yx0 + yx1) / 2, yy0 - 120), t6 + 0.1, dur=0.45, width=2.2 * lw,
                  rgb=FIRE_LT, z=96))
    assert sx(x_b + wb) < 0.54 and sx(x_b + wb, z1) < 0.54 and sy(y_lab) > 0.10 and sy(oy0 - 120) > sy(y_lab)
    # ---------------------------------------------------------------- line 96: "many hands": the whole line glows softly,
    # the supplier lanes of IV glint
    t_many = W(96, "many") - 0.05
    film.add(LineGlow(t_many, width=760.0, blur=480.0, strength=1.35))
    lanes = [it for it in film.items if type(it).__name__ == "FeederLanes"]
    assert len(lanes) == 1 and abs(lanes[0].lanes[0][1] - ctx.row_y(4)) < 1500, len(lanes)
    lanes = lanes[0]
    rg = 1500.0                                                       # about 28 px at the far zoom
    for j, (lx, ly0, ly1, _t) in enumerate(lanes.lanes):
        film.add(Glint(lx, (ly0 + ly1) / 2, t_many + 0.12 * j, rg, dur=1.3))

    # ---------------------------------------------------------------- from the landing: the closing rows under the hall
    t_close = L(ctx.FINALE[0]) + 0.1
    x_l = wx(0.060)
    wmax = (0.535 - 0.060) * kit.FW / z2                             # each row ends left of 53.5 % (both framings)
    c_cond = lambda px: px / (0.643 * 0.5 * z2)                      # noqa: E731  Rajdhani caps 0.643
    s1 = min(c_cond(28.0), kit.fit(res, F.END_ROWS[0], wmax, "cond", 0.04))
    s2 = min(s1, kit.fit(res, F.END_ROWS[1], wmax, "cond", 0.04))
    assert s2 * 0.643 * 0.5 * z2 > 22.0, s2 * 0.643 * 0.5 * z2          # still big: at least 22 px caps
    y1, y2 = wy(0.655), wy(0.695)
    film.add(Txt(F.END_ROWS[0], x_l, y1, s1, t_close, rgb=LIGHT, align="left", track=0.04, z=96))
    film.add(Txt(F.END_ROWS[1], x_l, y2, s2, t_close + 0.2, rgb=LIGHT2, align="left", track=0.04, z=96))
    for s_, sz_ in zip(F.END_ROWS, (s1, s2)):
        x_r2 = x_l + kit.text_width(res, s_, sz_, "cond", 0.04)
        assert sx(x_r2) < 0.54 and sx(x_r2, z1) < 0.54, (s_, sx(x_r2))
    # the right 40 % stays the plain dark: the hall, the glows, the labels and the rows are left of 56 %
    assert sx(r_) < 0.56 and sx(r_, z1) < 0.56 and sx(l_) > 0.04
    assert sy(b_, z1) < 0.62 and 0.695 < 0.74
    ctx.t_close = t_close
    ctx.finale_times = dict(t_go=t_go, t_land=t_land, t40=t40, t6=t6, t_many=t_many, t_close=t_close,
                            caps=(s1 * 0.643 * 0.5 * z2, s2 * 0.643 * 0.5 * z2, s_lab * 0.80 * 0.5 * z2))
    snd = globals().get("_sound")
    if snd:                                   # deferred: built only when the cue list is asked for (render.py --cues)
        _all = type(film).all_cues

        def all_cues(_f=film):
            if not getattr(_f, "_l038_sound", False):
                snd(_f, ctx, t_go, t_land)
                _f._l038_sound = True
            return _all(_f)
        film.all_cues = all_cues


# ---------------------------------------------------------------- the sound of the hall
# item class -> {its cue kind: (our kind, gain)}; a kind not listed is dropped (None = silent on purpose). make_sfx.py
# synthesises the kinds: the factory hall, restrained (no cash register, no siren, no sting).
VOICE = {
    "PayoffPlate": {"stamp": ("spray", 0.10)}, "Flash": {"stamp": None}, "NumeralLit": {"pop": ("spray", 0.07)},
    "JobCard": {"pop": ("clip", 0.07)}, "QuoteCard": {"pop": ("clip", 0.07), "pencil": ("pencil", 0.06)},
    "Tag": {"pop": ("tag", 0.08)}, "Ping": {"pop": None},
    "TrayYard": {"tick": ("tray", 0.06)}, "ClipYard": {"tick": ("tray", 0.06)}, "PourYard": {"tick": ("tray", 0.06)},
    "CalendarRow": {"tick": ("tick", 0.05)}, "DateStrip": {"tick": ("tick", 0.05)}, "PegBoard": {"tick": ("tick", 0.05)},
    "PinField": {"tick": ("tick", 0.04)}, "Stanchions": {"tick": ("tick", 0.04)}, "CityTiles": {"tick": ("tick", 0.05)},
    "EngineCrate": {"tick": ("tick", 0.05)}, "CoinTray": {"tick": ("coin", 0.05)}, "FeederLanes": {"tick": ("roller", 0.06)},
    "CoveredCar": {"pop": ("tag", 0.06), "slide": ("cloth", 0.10)},
    "RubberStamp": {"stamp": ("stamp", 0.12)}, "_Stamp": {"stamp": ("stamp", 0.12)}, "Barrier": {"stamp": ("clunk", 0.10)},
    "CautionPanel": {"stamp": ("spray", 0.06)},
    "KitCrate": {"pop": None, "slide": ("crate", 0.10)}, "Crate": {"pop": None, "slide": ("crate", 0.10)},
    "Container": {"slide": ("crate", 0.08)},
    "StepRack": {"slide": ("slider", 0.08), "pencil": ("pencil", 0.05)}, "ShareRack": {"slide": ("slider", 0.08)},
    "Bundles": {"slide": ("slide", 0.07)}, "NamePlate": {"slide": ("slide", 0.07)}, "DashCar": {"slide": ("pencil", 0.05)},
    "Envelope": {"pop": ("clip", 0.05)}, "Certificate": {"pop": ("clip", 0.05)}, "Chassis": {"pop": ("pencil", 0.05)},
    "SeatCar": {"pop": ("tick", 0.04), "slide": ("roll", 0.08)}, "ShareGauge": {"pop": ("tick", 0.05)},
    "Bracket": {"pencil": ("pencil", 0.06)}, "ProfitBars": {"slide": ("slide", 0.06), "pencil": ("pencil", 0.06)},
    "FlapBoard": {"flap": ("flap", 0.10)},
}
TEXTURES = ("hall", "belt", "air", "hiss", "winddown")
DURS = {"tray": 0.8, "tick": 0.8, "coin": 0.8, "roller": 1.2, "flap": 0.8}
HITS = ("stamp", "clunk", "crate", "door", "clip", "tag", "slider", "slide", "cloth", "roll", "coin")


def _sound(film, ctx, t_go, t_land):
    """The whole film's effects, restrained and of the factory hall: the items' own cues re-voiced by the item that makes them
    (make_sfx.py synthesises the kinds), plus, placed here: a quiet hall tone under everything (a far low hum and a far
    machinery wash, 12 s segments, so the word guard can turn one down), the conveyor's soft slat clicks under it while the
    line runs (it winds down and stops at 6B, on "Firebrick": the 800's line stops), a pneumatic hiss far away in the turns,
    a car door shut softly after line 77 (the last 800 leaves), a soft air movement under the camera glides and under the
    lift-off; the first line is the voice alone (the hall fades in as it ends). Restraint (L036-L037's rules): one of a
    kind per gap, hits nudged into the gaps between words, no small tick on a line's first word, 6D-6E (lines 82-86, the
    money figures and the market value) sparser and softer; the voice always wins (make_sfx.py's guard turns down anything
    still under a word). Builds the final cue list (film.sfx) and turns the automatic cues off, so render.py --cues writes it."""
    L, E, W = ctx.L, ctx.E, ctx.W
    n_lines = ctx.FINALE[1]
    speech = [(L(i) - 0.12, E(i)) for i in range(1, n_lines + 1)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    calm = [(L(82) - 0.3, E(86) + 0.4)]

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
            if kind not in table:
                ctx.unvoiced[(name, kind)] = ctx.unvoiced.get((name, kind), 0) + 1
                continue
            v = table[kind]
            if v is None:
                continue
            c = {"type": v[0], "t": round(t, 3), "gain": round(v[1] * zone_gain(t), 4)}
            if "dur" in kw:
                c["dur"] = round(min(2.5, max(0.3, float(kw["dur"]))), 3)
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
    # the turns: a pneumatic hiss far away as the camera follows the bend down
    for ch in range(1, 6):
        a_ = E(ctx.LINES[ch][1])
        out.append({"type": "hiss", "t": round(a_ + 1.35, 3), "gain": 0.035})
    # the last 800: a car door shut softly in the gap after line 77 (it leaves for Shillong)
    out.append({"type": "door", "t": round(E(77) + 0.06, 3), "gain": 0.12})
    # restrained: never two of a kind within its gap, never two hits within 0.12 s; the calm span sparser still
    out.sort(key=lambda c: (c["t"], 0 if c["type"] in HITS else 1))
    kept, last, last_any = [], {}, -9.0
    for c in out:
        k = c["type"]
        gap = 0.6 if k in ("tag", "clip", "spray", "slide", "slider", "crate", "stamp") else 0.5 if k in ("pencil", "tray", "tick", "coin", "cloth") else 0.25
        if k in last and c["t"] - last[k] < gap:
            continue
        if k not in TEXTURES and k != "door":
            min_any = 1.5 if zone_gain(c["t"]) < 1 else 0.12
            if c["t"] - last_any < min_any:
                continue
        last[k] = c["t"]
        if k not in TEXTURES:
            last_any = c["t"]
        kept.append(c)
    out = kept
    # the conveyor: soft slat clicks while the line runs (10 s segments from the end of line 1), then the wind-down on
    # "Firebrick" (chapter VI: the courier turns firebrick and the line slows to a stop); after it the hall is still
    t_fire = ctx.s6["t_fire"]
    t0, t1 = E(1) - 1.0, t_fire - 0.03
    while t0 < t1 - 0.5:
        d = min(10.0, t1 - t0 + 0.6)
        out.append({"type": "belt", "t": round(t0, 3), "gain": 0.022, "dur": round(d, 3)})
        t0 += 10.0
    out.append({"type": "winddown", "t": round(t_fire - 0.03, 3), "gain": 0.05})
    # the finale: the lift-off's air
    out.append({"type": "air", "t": round(t_go - 0.05, 3), "gain": 0.06, "dur": round(t_land - t_go + 0.2, 3)})
    # the hall bed (12 s segments every 10 s) from the end of line 1 (the hook: the voice alone); a little quieter once
    # the line has stopped
    seg, pitch = 12.0, 10.0
    t0 = E(1) - 1.0
    while t0 < film.duration - 1.0:
        d = min(seg, film.duration - t0)
        g = 0.022 if t0 < t_fire else 0.017
        out.append({"type": "hall", "t": round(t0, 3), "gain": g, "dur": round(d, 3)})
        t0 += pitch
    # no small tick on a line's first word (it can turn a consonant into another)
    starts = [L(i) for i in range(1, n_lines + 1)]
    out = [c for c in out if not (c["type"] in ("tag", "pencil", "spray", "tick", "clip", "tray", "coin")
                                  and any(s0_ - 0.06 < c["t"] < s0_ + 0.42 for s0_ in starts))]
    # the hit sounds are nudged into the nearest gap between words (at most 0.1 s earlier or 0.45 s later)
    wl = json.loads((pathlib.Path(__file__).resolve().parents[1] / "audio" / "words.json").read_text())["lines"]
    spans = sorted((a_, max(b_, a_ + 0.08)) for ws in wl.values() for a_, b_ in ws)

    def free(t0_, d):
        return not any(a_ < t0_ + d and t0_ < b_ for a_, b_ in spans if a_ < t0_ + d + 1 and b_ > t0_ - 1)
    for c in out:
        d = {"stamp": 0.2, "clunk": 0.25, "crate": 0.2, "clip": 0.08, "tag": 0.12, "slider": 0.3, "slide": 0.3,
             "cloth": 0.4, "roll": 0.4, "door": 0.35}.get(c["type"])
        if d is None or free(c["t"], d):
            continue
        for dt in [k * 0.02 for k in range(1, 23)] + [-k * 0.02 for k in range(1, 6)]:
            if free(c["t"] + dt, d):
                c["t"] = round(c["t"] + dt, 3)
                break
    # soft touches never sit under a word at full gain (hits keep theirs; make_sfx.py guards the rest)
    for c in out:
        if c["type"] in ("air", "pencil", "spray", "tag", "tick", "tray", "coin", "roller", "hiss", "clip") and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.6, 4)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
