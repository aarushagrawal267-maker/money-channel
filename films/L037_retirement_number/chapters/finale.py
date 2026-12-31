"""Finale  (the turn onto U6 after line 107, the lift-off, lines 108-110, then the end-screen hold to the last frame, 7:31.6).

Chapter 6 ends on station 6F at E(107) - 0.15 with its gold arrow pointing left along the shelf. From there (LAYOUT's finale;
L033-L036's method):
    the turn       the camera follows shelf 6 left to U6 (x -5,400, the end of row 6), where the payoff is sign-written at
                   ctx.t_final = E(107) + 0.1 (stage 1's PAYOFF[6]: STOP VI · THE LEVERS / FLEXIBILITY · OTHER INCOME ·
                   GUARANTEED INCOME / KNOW YOUR SPENDING), held E + 0.55 .. E + 1.10 (zoom 0.62-0.63)
    the lift-off   from E + 1.10 to L(108) - 0.45 (inside line 107's 3.6 s gap): ONE zoom about a fixed point (log zoom,
                   smoothstep) out to the WHOLE WALL at ctx.Z_END, its centre at ctx.END_AT (30 % across, 38 % down: it spans
                   6-54 % across); every station's small type fades as it begins (far away it would be specks; the U
                   payoffs too; the J numerals stay; U6's payoff stays to t_go + 0.7 so it reads whole); the stations' veils
                   lift, so the six shelves read evenly as one story, top to bottom
    the end screen from L(108) - 0.4 (meta.json end_screen.start) NOTHING enters the right 40 % of the frame (the plain dark
                   room beyond the shelving): YouTube puts its end-screen elements there. The fixed honesty line (top
                   right, ctx.disclaimer) has faded by then (L(108) - 1.2 + 0.6); the closing rows carry it instead.
    line 108       "Twenty-five years of spending, or thirty-three.": 1A's two rows, where the film began, glow gold again:
                   row A (25 glasses) on "Twenty-five", row B (33⅓) on "thirty-three"
    line 109       "The difference is inflation, time and flexibility.": three small glints: 5A's thermometers on
                   "inflation", 5D's 100 tokens on "time", 6A's lever on "flexibility"
    line 110       "And it all starts from one figure: what you spend in a year.": a single glass glints on "spend" (6D's
                   one big glass: ONE YEAR'S SPENDING)
    from L(108) + 0.1  the closing rows under the wall, left of 54 %, at 65.5 % / 69.5 % of the height: FOR EDUCATION ONLY ·
                   NOT FINANCIAL ADVICE (28 px caps) and PAST RESULTS DON'T GUARANTEE FUTURE RETURNS (26 px): not words of
                   line 110
    the hold       to the end: a slow 1.2 % push-in about the wall's centre; fade-out 0.6 s (scene.py)
CARE: no swell, no "the end" card, no person: the finale restates the two numbers and what moves them.
The sound of the whole film lives at the end of this file (_sound).
"""
import json
import math
import pathlib

import kit
from kit import Txt

import items as IT
from items import CREAM, GlowBox, Glint

LIGHT = (240, 236, 224)
LIGHT2 = (214, 208, 192)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e107 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole wall is reached here
    t_end = L(ctx.FINALE[0]) - 0.4                                    # the end screen starts (meta.json end_screen.start)
    meta = json.loads((pathlib.Path(__file__).resolve().parents[1] / "meta.json").read_text())
    assert abs(meta["end_screen"]["start"] - t_end) < 0.01, (meta["end_screen"]["start"], t_end)
    assert ctx.marks[6].t_in == ctx.t_final
    assert ctx.disclaimer.t_out + 0.6 < t_end, ctx.disclaimer.t_out      # the top-right honesty line is gone by then

    # the board's legend card (under the bottom shelf, left: seen only from 6F on) is left out: the closing rows carry the
    # honesty line in the end screen, and the card would be a pale blur under the U6 plate and under the far wall
    ctx.board.legend = ()
    # ---------------------------------------------------------------- the turn onto U6 (as in every turn)
    ux, uy = ctx.ulabel(6)
    lift = 0.10 * 2160 / 0.62
    dxc, dyc = ctx.B_CX - ux, ctx.B_CY - uy
    n_ = math.hypot(dxc, dyc); dxc, dyc = dxc / n_, dyc / n_
    c0 = (ux + 160 * dxc, uy - 80 + 160 * dyc + lift)
    t_h0 = e107 + 0.55
    film.cam(t_h0, c0[0] - 60 * dxc, c0[1] - 60 * dyc, 0.62, 0.0)
    film.focus(t_h0, ux, uy - 80, 3600, 0.25)
    z0 = 0.63
    t_go = e107 + 1.10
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

    # every station's small type fades as the camera lifts off (far away it would be 1-3 px specks): the wall keeps the
    # stations' drawings (glasses, tubes, levers, tags, cards, pages' grey rows), the J numerals; the U payoffs are type
    # too. The stations' veils lift, so all six shelves read evenly far away. The honesty line (frame-fixed) keeps its
    # own out time.
    t_fade = t_go + 0.25
    nfade = nwrap = nveil = 0
    for it in list(film.items):
        if (it is ctx.board or it is ctx.band or it is ctx.disclaimer or it.t_in > t_go
                or isinstance(it, (IT.NumeralLit, IT.Flash, IT.WindowLight))):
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
    assert nfade >= 250 and nwrap >= 250 and nveil >= 6, (nfade, nwrap, nveil)

    def find(cls, ch, k, pick=None):
        out = []
        sx_, sy_ = ctx.st(ch, k)
        for it in film.items:
            if type(it).__name__ != cls:
                continue
            x = getattr(it, "x", getattr(it, "x0", None))
            y = getattr(it, "yb", getattr(it, "y", getattr(it, "y0", None)))
            if x is None or y is None or abs(y - sy_) > 1100 or abs(x - sx_) > 2700:
                continue
            if pick is None or pick(it):
                out.append(it)
        assert len(out) >= 1, (cls, ch, k)
        return out

    # ---------------------------------------------------------------- line 108: 1A's two rows glow gold again
    t25, t33 = W(108, "Twenty") - 0.05, W(108, "thirty") - 0.05
    rows = sorted(find("GlassRow", 1, 0, pick=lambda g: g.n >= 24.9), key=lambda g: g.n)
    assert [round(g.n, 2) for g in rows] == [25.0, 33.33], [g.n for g in rows]
    t_rest = E(ctx.FINALE[1]) + 1.2
    for g, tg in zip(rows, (t25, t33)):
        x0, y0, x1, y1 = g.span()
        film.add(GlowBox(x0 - 60, y0 - 40, x1 + 60, y1 + 30, tg, t_out=t_rest, blur=420.0, strength=1.5))
        film.add(Glint(x1 + 30, (y0 + y1) / 2, tg + 0.05, 900.0, dur=1.0, strength=0.8))
    # ---------------------------------------------------------------- line 109: inflation, time, flexibility: three glints
    rg = 1150.0                                                       # about 22 px at the far zoom
    th = find("Thermometer", 5, 0)
    thx = sum(t_.x for t_ in th) / len(th) + 105
    tk = find("TokenGrid", 5, 3)[0]
    lev = find("Lever", 6, 0)[0]
    kx, ky = lev.knob(film.duration)
    g109 = [(thx, ctx.row_y(5) + 200, W(109, "inflation") - 0.05),
            (tk.x0 + 4.5 * tk.p, tk.y0 + 4.5 * tk.p, W(109, "time") - 0.05),
            (kx, ky, W(109, "flexibility") - 0.05)]
    for gx, gy, tg in g109:
        film.add(Glint(gx, gy, tg, rg, dur=1.2))
    # ---------------------------------------------------------------- line 110: one glass: what you spend in a year
    one = ctx.s6["one_glass"]
    t_one = W(110, "spend") - 0.05
    film.add(Glint(one[0], one[1] - 200, t_one, rg * 1.15, dur=1.6))
    film.add(GlowBox(one[0] - 110, one[1] - 420, one[0] + 110, one[1] + 10, t_one, t_out=film.duration - 0.6, blur=380.0,
                     strength=1.4))

    # ---------------------------------------------------------------- from the landing: the closing rows under the wall
    res = doc.res()
    cap_cond = lambda px: px / (0.63 * 0.5 * z2)                     # noqa: E731  world size for a cap height in px
    t_close = L(ctx.FINALE[0]) + 0.1
    x_l = wx(0.062)
    wmax = (0.525 - 0.062) * kit.FW / z1                             # each row ends left of 53.5 % (both framings)
    s1 = min(cap_cond(28.0), kit.fit(res, F.END_ROWS[0], wmax, "cond", 0.04))
    s2 = min(s1, kit.fit(res, F.END_ROWS[1], wmax, "cond", 0.04))
    assert s2 * 0.63 * 0.5 * z2 > 22.0, s2 * 0.63 * 0.5 * z2            # still big: at least 22 px caps
    y1, y2 = wy(0.655), wy(0.695)
    film.add(Txt(F.END_ROWS[0], x_l, y1, s1, t_close, rgb=LIGHT, align="left", track=0.04, z=96))
    film.add(Txt(F.END_ROWS[1], x_l, y2, s2, t_close + 0.2, rgb=LIGHT2, align="left", track=0.04, z=96))
    for s_, sz_ in zip(F.END_ROWS, (s1, s2)):
        x_r2 = x_l + kit.text_width(res, s_, sz_, "cond", 0.04)
        assert sx(x_r2) < 0.54 and sx(x_r2, z1) < 0.54, (s_, sx(x_r2))
    # the right 40 % stays the plain dark: the wall, the glows and the rows are left of 56 %
    assert sx(r_) < 0.56 and sx(r_, z1) < 0.56 and sx(l_) > 0.04
    assert sy(b_, z1) < 0.62 and 0.695 < 0.74
    ctx.t_close = t_close
    ctx.finale_times = dict(t_go=t_go, t_land=t_land, t25=t25, t33=t33, t_close=t_close, t_one=t_one,
                            g109=[g[2] for g in g109])
    snd = globals().get("_sound")
    if snd:                                   # deferred: built only when the cue list is asked for (render.py --cues)
        _all = type(film).all_cues

        def all_cues(_f=film):
            if not getattr(_f, "_l037_sound", False):
                snd(_f, ctx, t_go, t_land)
                _f._l037_sound = True
            return _all(_f)
        film.all_cues = all_cues


# ---------------------------------------------------------------- the sound of the shelves
# item class -> {its cue kind: (our kind, gain)}; a kind not listed is dropped (None = silent on purpose). make_sfx.py
# synthesises the kinds: the shelf world, restrained.
VOICE = {
    "PayoffPlate": {"stamp": ("brush", 0.12)}, "Flash": {"stamp": None},           # a U plate's payoff: sign-written
    "NumeralLit": {"pop": ("brush", 0.08)}, "Card": {"pop": ("card", 0.07)}, "Ping": {"pop": None},
    "FlipCard": {"pop": None, "slide": ("card", 0.09)},
    "LyingGlass": {"pop": None, "slide": ("glass", 0.13), "sand": ("sand", 0.07)},
    "GlassRow": {"tick": ("glass", 0.05), "sand": ("sand", 0.08)}, "TrimRow": {"sand": ("sand", 0.08)},
    "HTube": {"sand": ("sand", 0.07)}, "SandTube": {"sand": ("sand", 0.07)}, "Pour": {"sand": ("sand", 0.07)},
    "PotRack": {"sand": ("sand", 0.06)}, "TrialGrid": {"sand": ("sand", 0.06), "tick": ("tick", 0.05)},
    "ShareTubes": {"sand": ("sand", 0.08)}, "Siphon": {"slide": ("brass", 0.05), "sand": ("sand", 0.07)},
    "TubeRow": {"tick": ("tick", 0.05)}, "PctGrid": {"tick": ("tick", 0.05)}, "NotchRuler": {"tick": ("tick", 0.05)},
    "Thermometer": {"tick": ("tick", 0.04)}, "ReturnStrip": {"slide": ("card", 0.09), "tick": ("tick", 0.04)},
    "BrassWeight": {"slide": ("brass", 0.10)}, "Seesaw": {"slide": ("creak", 0.06), "drop": ("brass", 0.09)},
    "BrassTag": {"pop": ("tag", 0.06), "pencil": ("pencil", 0.07)}, "TokenGrid": {"tick": ("tick", 0.04), "pop": None},
    "CoinFlip": {"slide": None, "drop": ("coin", 0.07)}, "DashSlots": {"pencil": ("pencil", 0.06)},
    "DashTubes": {"pencil": ("pencil", 0.05)}, "Bracket": {"pencil": ("pencil", 0.06)},
    "RecPage": {"pencil": ("pencil", 0.07)}, "Lever": {"lever": ("lever", 0.11)},
}
TEXTURES = ("room", "air", "clock", "birds", "creak")
DURS = {"sand": 1.0, "tick": 0.8}
HITS = ("glass", "brass", "lever", "coin", "tag", "card")


def _sound(film, ctx, t_go, t_land):
    """The whole film's effects, restrained and of the shelf world: the items' own cues re-voiced by the item that makes
    them (make_sfx.py synthesises the kinds; a page is laid down with a soft paper sound and sounds a pencil at its FIRST
    highlight only), plus, placed here: a quiet room tone under everything (a far wash through an open window, 12 s
    segments, so the word guard can turn one down), far birds in the turns, a ladder creaking softly as the camera slides
    down beside it at each turn, a soft clock far off under chapter III (the order of returns), a soft air movement under
    the camera glides and under the lift-off; the first line is the voice alone (the room fades in as it ends). CARE:
    nothing dramatic, no sting; under 5D-5E (lines 82-85: the tail, EPS-95) only soft tokens and the coin (gains x 0.6,
    at most one hit every 1.5 s); the voice always wins (make_sfx.py's guard turns down anything still under a word).
    Builds the final cue list (film.sfx) and turns the automatic cues off, so render.py --cues writes it."""
    L, E, W = ctx.L, ctx.E, ctx.W
    n_lines = ctx.FINALE[1]
    speech = [(L(i) - 0.12, E(i)) for i in range(1, n_lines + 1)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    calm = [(L(82) - 0.3, E(85) + 0.4)]

    def zone_gain(t):
        return 0.6 if any(a_ <= t <= b_ for a_, b_ in calm) else 1.0

    out = []
    ctx.unvoiced = {}
    seen_pages = set()
    for it in film.items:
        if not it.sfx:
            continue
        name = type(it).__name__
        table = VOICE.get(name, {})
        cues = [c for c in it.cues() if c[1] is not None and 0 <= c[1] <= film.duration and c[1] >= it.t_in - 0.05]
        if name == "RecPage" and it.t_in > 0.5:
            out.append({"type": "page", "t": round(it.t_in, 3), "gain": round(0.08 * zone_gain(it.t_in), 4)})
        for kind, t, gain, kw in cues:
            if kind not in table:
                ctx.unvoiced[(name, kind)] = ctx.unvoiced.get((name, kind), 0) + 1
                continue
            v = table[kind]
            if v is None:
                continue
            if name == "RecPage":                                     # a page: one pencil stroke at its first highlight
                if id(it) in seen_pages:
                    continue
                seen_pages.add(id(it))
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
    # the turns: the ladder creaks as the camera slides down beside it; far birds in three of them
    for ch in range(1, 6):
        a_, b_ = E(ctx.LINES[ch][1]), L(ctx.LINES[ch + 1][0])
        out.append({"type": "creak", "t": round(a_ + 1.25, 3), "gain": 0.05, "dur": 0.9})
    for ch, g in ((1, 0.022), (3, 0.018), (5, 0.016)):
        out.append({"type": "birds", "t": round(E(ctx.LINES[ch][1]) + 0.5, 3), "gain": g})
    # restrained: never two of a kind within its gap, never two hits within 0.12 s; the calm span sparser still
    out.sort(key=lambda c: (c["t"], 0 if c["type"] in HITS else 1))
    kept, last, last_any = [], {}, -9.0
    for c in out:
        k = c["type"]
        gap = 0.6 if k in ("tag", "glass", "brush", "card", "brass") else 0.5 if k in ("pencil", "page", "sand", "tick") else 0.25
        if k in last and c["t"] - last[k] < gap:
            continue
        if k not in TEXTURES and k != "coin":                      # (5D's coin is kept: the calm span's one hit)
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
        out.append({"type": "room", "t": round(t0, 3), "gain": 0.02, "dur": round(d, 3)})
        t0 += pitch
    # a soft clock far off under chapter III (the order of returns): 10 s segments from line 41 to line 58
    t0, t1 = L(41) - 0.5, E(58)
    while t0 < t1 - 1.0:
        d = min(10.0, t1 - t0)
        out.append({"type": "clock", "t": round(t0, 3), "gain": 0.03, "dur": round(d, 3)})
        t0 += 10.0
    # no small tick on a line's first word (it can turn a consonant into another)
    starts = [L(i) for i in range(1, n_lines + 1)]
    out = [c for c in out if not (c["type"] in ("tag", "pencil", "brush", "tick", "card")
                                  and any(s0_ - 0.06 < c["t"] < s0_ + 0.42 for s0_ in starts))]
    # the hit sounds are nudged into the nearest gap between words (at most 0.1 s earlier or 0.45 s later)
    wl = json.loads((pathlib.Path(__file__).resolve().parents[1] / "audio" / "words.json").read_text())["lines"]
    spans = sorted((a_, max(b_, a_ + 0.08)) for ws in wl.values() for a_, b_ in ws)

    def free(t0_, d):
        return not any(a_ < t0_ + d and t0_ < b_ for a_, b_ in spans if a_ < t0_ + d + 1 and b_ > t0_ - 1)
    for c in out:
        d = {"glass": 0.15, "brass": 0.2, "lever": 0.3, "coin": 0.25, "tag": 0.1, "card": 0.15}.get(c["type"])
        if d is None or free(c["t"], d):
            continue
        for dt in [k * 0.02 for k in range(1, 23)] + [-k * 0.02 for k in range(1, 6)]:
            if free(c["t"] + dt, d):
                c["t"] = round(c["t"] + dt, 3)
                break
    # soft touches never sit under a word at full gain (hits keep theirs; make_sfx.py guards the rest)
    for c in out:
        if c["type"] in ("air", "pencil", "page", "tag", "brush", "tick", "sand", "creak") and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.6, 4)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
