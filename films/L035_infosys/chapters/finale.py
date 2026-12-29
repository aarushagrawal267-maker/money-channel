"""Finale  (the turn onto U6 after line 97, the lift-off, lines 98-99, then the end-screen hold to the last frame, 7:04.4).

Chapter 6 ends on panel 6F at E(97) - 0.15 with its coral arrow pointing left along the card. From there (LAYOUT's finale;
L033 / L034's method):
    the turn       the camera follows the card left to U6 (x -5,400, the end of row 6), where stage 1's payoff is printed
                   at ctx.t_final = E(97) + 0.1 (STOP VI · TODAY / SHARE IT · BE PATIENT · OPEN THE BOOKS / THE TIMING
                   CAN'T BE COPIED), held E + 0.55 .. E + 1.10 (zoom 0.62-0.63); THE CHAIN walks off 6F's dock along the
                   card's top margin past U6 towards the strip's cut end, as in every turn
    the lift-off   from E + 1.10 to L(98) - 0.45 (inside line 97's 3.6 s gap): ONE zoom about a fixed point (log zoom,
                   smoothstep) out to the WHOLE FOLD-OUT at ctx.Z_END, its centre at ctx.END_AT (30 % across, 39 % down: it
                   spans 6-54 % across); every station's small type fades as it begins (far away it would be specks; the U
                   payoffs too; the J numerals stay): the six rows read as one story, from 1981 at the top left (the
                   stopwatch, the seven founders, Pune) down to 2026 at the bottom (today, the lessons, the limits)
    the end screen from L(98) - 0.4 (meta.json end_screen.start) NOTHING enters the right 40 % of the frame (the plain dark
                   beyond the felt): YouTube puts its end-screen elements there
    line 98        "Ten thousand rupees from her savings, at the start.": 1A's stopwatch and its ₹10,000 glow coral again,
                   where the film began, on "Ten"; 1F's forty coral squares (the ₹10,000 of her ₹10,250) on "savings"; above
                   the fold-out two small rows: 1981 · ₹10,000 (coral) and HER SAVINGS · HER ACCOUNT, 2024 (not the line's
                   words), with a thin coral leader to 1A
    line 99        "And a company that shared itself with the people who built it.": 5D's staff dots (≈ 270 coral among ≈
                   5,390) and 5E's grid (99 of 100 offered options) glow on "shared"; 1B's 3,28,594 dots (the seven coral
                   founder dots inside them) on "people", where THE CHAIN, at the end of the strip, is joined by seven more
                   identical figures (14: the founding team and the people who built it) and glows; under the fold-out
                   ≈ 270 STAFF DOLLAR MILLIONAIRES · APR 2000 (coral) on "built"
    from L(98) + 0.1  the closing rows under the fold-out, 26 px caps at 1080p, left of 54 %, at 69 % / 72.5 % of the
                   height: F.DISCLAIMER on two rows (FOR EDUCATION ONLY · NOT FINANCIAL ADVICE / NOT AFFILIATED WITH
                   INFOSYS), not words of line 99
    the hold       to the end: a slow 1.2 % push-in about the world's centre; fade-out 0.6 s (scene.py)
CARE: no swell, no tribute, no "the end" card, no portrait: the finale restates where the money came from (her savings,
her own account) and lets the founders' chain be joined by the people the shares were shared with. The sound of the whole
film lives at the end of this file (_sound).
"""
import json
import math
import pathlib

import kit
from kit import Txt

import items as IT
from items import ACCENT_LT, CREAM, Halo, Rule

LIGHT = (240, 236, 224)
LIGHT2 = (206, 200, 188)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e97 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole fold-out is reached here
    t_end = L(ctx.FINALE[0]) - 0.4                                    # the end screen starts (meta.json end_screen.start)
    meta = json.loads((pathlib.Path(__file__).resolve().parents[1] / "meta.json").read_text())
    assert abs(meta["end_screen"]["start"] - t_end) < 0.01, (meta["end_screen"]["start"], t_end)
    assert ctx.marks[6].t_in == ctx.t_final

    # ---------------------------------------------------------------- the turn onto U6 (as in every turn)
    ux, uy = ctx.ulabel(6)
    lift = 0.10 * 2160 / 0.62
    dxc, dyc = ctx.B_CX - ux, ctx.B_CY - uy
    n_ = math.hypot(dxc, dyc); dxc, dyc = dxc / n_, dyc / n_
    c0 = (ux + 160 * dxc, uy + 160 * dyc + lift)
    t_h0 = e97 + 0.55
    film.cam(t_h0, c0[0] - 60 * dxc, c0[1] - 60 * dyc, 0.62, 0.0)
    film.focus(t_h0, ux, uy, 3600, 0.25)
    z0 = 0.63
    t_go = e97 + 1.10
    film.cam(t_go, c0[0], c0[1], z0, 0.0)
    film.focus(t_go, ux, uy, 3600, 0.24)
    assert ctx.t_final < t_h0 and t_land - t_go > 1.5, (t_go, t_land)
    # the chain: off 6F's dock, along the card's top margin past U6 (as in the turns between chapters); on "people" seven
    # more identical figures join it and it steps right so the fourteen stay on the card
    d6x, d6y = ctx.dock(6, 5)
    bx_, by_ = ux - 2000, uy - 760
    t_people = W(99, "people")
    ctx.extra_keys += [(e97 + 0.15, d6x, d6y), (e97 + 0.95, bx_, by_), (t_people - 0.05, bx_, by_),
                       (t_people + 0.55, bx_ + 250, by_), (film.duration, bx_ + 250, by_)]
    ctx.chain_counts.append((t_people, 14))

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

    # every station's small type fades as the camera lifts off (far away it would be 1-3 px specks): the fold-out keeps
    # the stations' drawings (the stopwatch, the dots, figures, flaps, pages' grey rows, bars, photos), the J numerals; the
    # U payoffs are type too
    t_fade = t_go + 0.25
    nfade = 0
    for it in film.items:
        if it is ctx.board or it is ctx.band or it.t_in > t_go or isinstance(it, (IT.NumeralLit, IT.Flash)):
            continue
        if isinstance(it, (kit.Txt, kit.Num, kit.Tag, IT.PaintMark)):
            if it.t_out is None or it.t_out > t_fade:
                it.t_out = t_fade
                nfade += 1
        elif getattr(it, "type_out", None) is None and (it.t_out is None or it.t_out > t_fade):
            IT.type_out(it, t_fade)
    assert nfade >= 250, nfade
    ctx.tags.append((t_fade, ""))                                     # the chain's year tag goes with the type
    ctx.marks[6].t_out = t_go + 0.7                                   # U6's payoff stays a little longer (read whole)

    # find the callbacks on the fold-out
    def find(cls, ch, k=None):
        out = []
        for it in film.items:
            if type(it).__name__ != cls:
                continue
            y = getattr(it, "y", None)
            x = getattr(it, "x", None)
            if y is None or abs(y - ctx.row_y(ch)) > 1100:
                continue
            if k is not None and abs(x - ctx.st(ch, k)[0]) > 2700:
                continue
            out.append(it)
        assert len(out) == 1, (cls, ch, k, len(out))
        return out[0]

    res = doc.res()
    cap_cond = lambda px: px / (0.698 * 0.5 * z2)                    # noqa: E731  world size for a cap height in px (Plex)
    cap_fig = lambda px: px / (0.662 * 0.5 * z2)                     # noqa: E731  (Eczar)

    # ---------------------------------------------------------------- line 98: 1A's stopwatch and ₹10,000, 1F's squares
    t_ten, t_sav = W(98, "Ten"), W(98, "savings")
    vol = find("Volvelle", 1, 0)
    ax, ay = ctx.st(1, 0)
    film.add(Halo((ax - 1790 + vol.x + vol.r) / 2, ay - 160, vol.x + vol.r - (ax - 1790) + 260, 1500, t_ten - 0.1, width=900,
                  dur=0.6, t_down=t_ten + 2.8, rest=0.5, strength=1.0, fill=0.7))
    ps = find("PerfStrip", 1, 5)
    k0, k1, _tt, dxp, dyp = ps.tear
    px0, py0 = ps.sq_xy(k0)
    px1, py1 = ps.sq_xy(k1 - 1)
    film.add(Halo((px0 + px1) / 2 + dxp, (py0 + py1) / 2 + dyp, px1 - px0 + ps.sq + 200, py1 - py0 + ps.sq + 200, t_sav - 0.1,
                  width=760, dur=0.6, t_down=t_sav + 2.4, rest=0.5, strength=1.0, fill=0.7))
    y_r1, y_r2 = wy(0.106), wy(0.149)
    x_r = wx(0.115)
    s1_, s2_ = F.END_SEED_S.split(" · HER ", 1)
    s2_ = "HER " + s2_
    size1, size2 = cap_fig(30.0), cap_cond(24.0)
    film.add(Txt(s1_, x_r, y_r1, size1, t_ten - 0.05, rgb=ACCENT_LT, align="left", track=0.0, font="fig", z=96))
    film.add(Txt(s2_, x_r, y_r2, size2, t_sav - 0.05, rgb=LIGHT, align="left", track=0.06, z=96))
    lead_x = ax - 1000
    film.add(Rule((lead_x, wy(0.160)), (lead_x, ay - 760), t_ten + 0.1, dur=0.35, width=cap_cond(1.6), rgb=ACCENT_LT, z=95))
    for s_, yy, sz, fnt, tr in ((s1_, y_r1, size1, "fig", 0.0), (s2_, y_r2, size2, "cond", 0.06)):
        xr_ = x_r + kit.text_width(res, s_, sz, fnt, tr)
        assert sx(xr_) < 0.54 and sx(x_r) > 0.05 and sy(yy) > 0.10, (s_, sx(xr_), sy(yy))

    # ---------------------------------------------------------------- line 99: the staff's dots, the grid, 1B, the chain
    t_shared, t_built = W(99, "shared"), W(99, "built")
    d5 = find("DotField", 5, 3)
    R5 = d5.rect()
    film.add(Halo(R5.centerX(), R5.centerY(), R5.width() + 160, R5.height() + 160, t_shared - 0.1, width=800, dur=0.6,
                  t_down=t_shared + 3.0, rest=0.55, strength=1.0, fill=0.65))
    g5 = find("TileGrid", 5, 4)
    G5 = g5.rect()
    film.add(Halo(G5.centerX(), G5.centerY(), G5.width() + 160, G5.height() + 160, t_shared + 0.15, width=760, dur=0.6,
                  t_down=t_shared + 3.0, rest=0.55, strength=1.0, fill=0.65))
    d1 = find("DotField", 1, 1)
    R1 = d1.rect()
    film.add(Halo(R1.centerX(), R1.centerY(), R1.width() + 160, R1.height() + 160, t_people - 0.1, width=800, dur=0.6,
                  t_down=t_people + 2.6, rest=0.55, strength=1.0, fill=0.55))
    film.add(Halo(bx_ + 250, by_, 14 * 124.0 + 260, 420, t_people + 0.1, width=700, dur=0.6, t_down=t_people + 2.6,
                  rest=0.55, strength=1.0, fill=0.6))
    t_close = L(ctx.FINALE[0]) + 0.1
    x_l = wx(0.062)
    size_o = cap_cond(26.0)
    film.add(Txt(F.END_STAFF_S, x_l, wy(0.648), size_o, t_built - 0.05, rgb=ACCENT_LT, align="left", track=0.06, z=96))

    # ---------------------------------------------------------------- from the landing: the closing rows under the fold-out
    sizes_c = (cap_cond(26.0), cap_cond(26.0))
    y1, y2 = wy(0.690), wy(0.725)
    film.add(Txt(F.CLOSE_ROWS[0], x_l, y1, sizes_c[0], t_close, rgb=LIGHT, align="left", track=0.05, z=96))
    film.add(Txt(F.CLOSE_ROWS[1], x_l, y2, sizes_c[1], t_close + 0.2, rgb=LIGHT2, align="left", track=0.05, z=96))
    for s_, sz_, tr in zip(F.CLOSE_ROWS + (F.END_STAFF_S,), sizes_c + (size_o,), (0.05, 0.05, 0.06)):
        x_r2 = x_l + kit.text_width(res, s_, sz_, "cond", tr)
        assert sx(x_r2) < 0.54 and sx(x_r2, z1) < 0.54, (s_, sx(x_r2))
    # the right 40 % stays the plain dark: the fold-out, the halos and the rows are left of 56 %
    assert sx(r_) < 0.56 and sx(r_, z1) < 0.56 and sx(l_) > 0.04
    assert sy(b_, z1) < 0.64 and 0.725 < 0.74
    ctx.t_close = t_close
    ctx.finale_times = dict(t_go=t_go, t_land=t_land, t_ten=t_ten, t_sav=t_sav, t_shared=t_shared, t_people=t_people,
                            t_built=t_built, t_close=t_close)
    snd = globals().get("_sound")
    if snd:                                   # deferred: the chain (scene.py builds it after this file) must exist
        _all = type(film).all_cues

        def all_cues(_f=film):
            if not getattr(_f, "_l035_sound", False):
                snd(_f, ctx, t_go, t_land)
                _f._l035_sound = True
            return _all(_f)
        film.all_cues = all_cues


# ---------------------------------------------------------------- the sound of the fold-out
# item class -> {its cue kind: (our kind, gain)}; a kind not listed is dropped (None = silent on purpose)
VOICE = {
    "PaintMark": {"stamp": ("press", 0.16)}, "Flash": {"stamp": None},             # a U panel's payoff: printed
    "NumeralLit": {"pop": ("dab", 0.10)}, "Plate": {"pop": ("card", 0.07)},
    "Flap": {"pop": ("card", 0.07), "slide": ("fold", 0.10)}, "SlideFlap": {"pop": ("card", 0.07), "slide": ("paper", 0.09)},
    "Tag": {"slide": None}, "Ping": {"pop": None}, "Num": {"ticks": None, "impact": None},
    "Dolls": {"pop": ("card", 0.05)}, "Callout": {"pop": ("card", 0.06)},
    "DotField": {"ticks": ("patter", 0.06)}, "TileGrid": {"ticks": ("patter", 0.06)}, "CardField": {"ticks": ("flips", 0.07),
                                                                                                    "pop": None},
    "PhrasePage": {"pencil": ("pencil", 0.09)}, "PrintPage": {"pencil": ("pencil", 0.08)},
    "SpeechPage": {"pencil": ("pencil", 0.09)}, "DocPage": {"pencil": ("pencil", 0.09)},
    "Bracket": {"pencil": ("pencil", 0.08)}, "Rule": {"pencil": ("pencil", 0.07)}, "AppForm": {"pencil": ("pencil", 0.08)},
    "MonthPull": {"slide": ("paper", 0.09)}, "TabStrip": {"slide": ("paper", 0.08)},
    "PerfStrip": {"tick": None, "tear": ("tear", 0.13)}, "ReceiptPad": {"tear": ("tear", 0.12)},
    "OptionCert": {"tear": ("tear", 0.08)},
    "ProjectCard": {"pencil": ("scissors", 0.14), "tear": None, "slide": ("paper", 0.10)},     # 4A: scissors for the cut
    "IdTag": {"tick": ("punch", 0.09), "pop": ("card", 0.06)}, "Ticket": {"tick": ("punch", 0.12), "pop": ("card", 0.06)},
    "PunchCard": {"tick": ("punch", 0.05)},
    "InkStamp": {"stamp": ("stamp", 0.15)},
    "BlockStack": {"drop": ("block", 0.14)}, "PaperBars": {"slide": ("block", 0.10)}, "Stairs": {"tick": ("block", 0.07)},
    "ShareStrip": {"drop": ("card", 0.08)}, "RangeScale": {"drop": ("card", 0.08)},
    "AreaSquares": {"pop": ("card", 0.07), "drop": ("card", 0.08)},
    "Lifebuoy": {"drop": ("thud", 0.12)},
    "ShareBundle": {"pencil": ("string", 0.12)}, "LandPlot": {"pencil": ("string", 0.11), "slide": ("paper", 0.09)},
    "FoldMap": {"slide": ("fold", 0.11), "pencil": ("pencil", 0.08)}, "OfferEnvelope": {"slide": ("seal", 0.12)},
    "TearCalendar": {"slide": ("leaf", 0.10)}, "PaperDisc": {"slide": ("paper", 0.08)}, "SliceDisc": {"slide": ("paper", 0.09)},
    "Ledger": {"slide": ("fold", 0.10), "pop": ("card", 0.05)}, "FlipCard": {"slide": ("paper", 0.09), "pop": ("card", 0.05)},
    "SlotCard": {"pop": ("card", 0.06)}, "Scooter": {"slide": ("roll", 0.08)}, "_Building": {"slide": ("paper", 0.08)},
    "LessonCard": {"slide": ("paper", 0.08), "pop": ("card", 0.06)}, "GrowthSlider": {"slide": ("slider", 0.10)},
    "RankFlags": {"pop": ("card", 0.07)}, "PaperGlobe": {"pop": ("card", 0.06)},
    "Chain": {"slide": ("shuffle", 0.06)},
}
TEXTURES = ("room", "shuffle", "air", "patter", "flips", "clocktick")
DURS = {"shuffle": 1.0, "patter": 1.0, "flips": 1.2}
HITS = ("stamp", "press", "block", "thud", "seal", "string", "scissors", "tear", "punch", "dial")


def _sound(film, ctx, t_go, t_land):
    """The whole film's effects, restrained and of the paper world: the items' own cues re-voiced by the item that makes
    them (make_sfx.py synthesises the kinds; a page sounds a pencil at its FIRST highlight only; a punched card's holes are
    thinned), plus, placed here: a quiet office room tone under everything (a far ceiling fan, a hum and a little far-off
    typing; 12 s segments, so the word guard can turn down one), a soft clock tick under 1A's stopwatch (one a second, as
    its hand turns), a rotary-phone dial's whir once, as the camera reaches 1C's telephone, a paper shuffle under every walk
    of THE CHAIN, a soft air movement under the camera glides that have no walk under them and under the lift-off. CARE:
    nothing gloats over wealth (no cash register, no coins: not on the millionaires, not on the ₹11.2 crore); chapter VI's
    dated figures and the 100-share answer (lines 82-89) and the caveats (95-97) are sparse and soft (gains x 0.6, at most
    one hit every 1.5 s); the voice always wins (make_sfx.py's guard turns down anything still under a word). Builds the
    final cue list (film.sfx) and turns the automatic cues off, so render.py --cues writes it."""
    L, E, W = ctx.L, ctx.E, ctx.W
    n_lines = ctx.FINALE[1]
    speech = [(L(i) - 0.12, E(i)) for i in range(1, n_lines + 1)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    calm = [(L(82) - 0.3, E(89) + 0.4), (L(95) - 0.3, E(97) + 0.4)]

    def zone_gain(t):
        return 0.6 if any(a_ <= t <= b_ for a_, b_ in calm) else 1.0

    out = []
    ctx.unvoiced = {}
    seen_pages = set()
    walks = []
    for it in film.items:
        if not it.sfx:
            continue
        name = type(it).__name__
        table = VOICE.get(name, {})
        cues = [c for c in it.cues() if c[1] is not None and 0 <= c[1] <= film.duration and c[1] >= it.t_in - 0.05]
        if name == "Chain":                                           # each walk with its own length (the paper shuffle)
            cues = [("slide", t0_, 0.25, {"dur": min(2.0, t1_ - t0_)}) for (t0_, x0_, y0_, s0_), (t1_, x1_, y1_, s1_)
                    in zip(it.keys, it.keys[1:]) if abs(x1_ - x0_) + abs(y1_ - y0_) > 1 and t1_ - t0_ > 0.3]
        for kind, t, gain, kw in cues:
            if kind not in table:
                ctx.unvoiced[(name, kind)] = ctx.unvoiced.get((name, kind), 0) + 1
                continue
            v = table[kind]
            if v is None:
                continue
            if name in ("PhrasePage", "PrintPage", "SpeechPage", "DocPage"):   # a page: one pencil at its first highlight
                if id(it) in seen_pages:
                    continue
                seen_pages.add(id(it))
            c = {"type": v[0], "t": round(t, 3), "gain": round(v[1] * zone_gain(t), 4)}
            if "dur" in kw:
                c["dur"] = round(max(0.3, float(kw["dur"])), 3)
            elif v[0] in DURS:
                c["dur"] = DURS[v[0]]
            if name == "Chain":
                walks.append(t)
            out.append(c)
    # 1A: a soft clock tick under the stopwatch, one a second while it is on screen (its hand turns once a second)
    for k in range(1, int(E(2)) + 1):
        out.append({"type": "clocktick", "t": float(k), "gain": 0.05})
    # 1C: the rotary telephone's dial whirs once, as the camera reaches it (in the pause after line 3)
    out.append({"type": "dial", "t": round(E(3) + 0.08, 3), "gain": 0.10})
    # the camera glides with no walk under them: a very soft air movement (never in the lift-off)
    whoosh = [c for c in type(film).all_cues(film) if c["type"] == "whoosh"] if film.auto_whoosh else []
    for c in whoosh:
        t = c["t"]
        if t_go - 0.3 < t < t_land + 0.5 or any(abs(t - s_) < 0.8 for s_ in walks):
            continue
        out.append({"type": "air", "t": round(t, 3), "gain": round(0.05 * zone_gain(t), 4), "dur": 0.9})
    # restrained: never two of a kind within its gap, never two hits within 0.12 s; chapter VI's figures sparser still
    out.sort(key=lambda c: (c["t"], 0 if c["type"] in HITS else 1))
    kept, last, last_any = [], {}, -9.0
    for c in out:
        k = c["type"]
        gap = 0.55 if k in ("card", "dab", "block") else 0.45 if k in ("pencil", "paper", "fold") else \
            0.30 if k == "punch" else 0.25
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
    # the room bed: a quiet office (12 s segments every 10 s)
    seg, pitch = 12.0, 10.0
    t0 = 0.0
    while t0 < film.duration - 1.0:
        d = min(seg, film.duration - t0)
        out.append({"type": "room", "t": round(t0, 3), "gain": 0.022, "dur": round(d, 3)})
        t0 += pitch
    out.append({"type": "air", "t": round(t_go - 0.05, 3), "gain": 0.08, "dur": round(t_land - t_go + 0.2, 3)})
    # no small tick on a line's first word (it can turn a consonant into another)
    starts = [L(i) for i in range(1, n_lines + 1)]
    out = [c for c in out if not (c["type"] in ("card", "pencil", "dab", "punch", "block", "clocktick")
                                  and any(s0_ - 0.06 < c["t"] < s0_ + 0.42 for s0_ in starts))]
    # the hit sounds are nudged into the nearest gap between words (at most 0.1 s earlier or 0.45 s later)
    wl = json.loads((pathlib.Path(__file__).resolve().parents[1] / "audio" / "words.json").read_text())["lines"]
    spans = sorted((a_, max(b_, a_ + 0.08)) for ws in wl.values() for a_, b_ in ws)

    def free(t0_, d):
        return not any(a_ < t0_ + d and t0_ < b_ for a_, b_ in spans if a_ < t0_ + d + 1 and b_ > t0_ - 1)
    for c in out:
        d = {"stamp": 0.2, "press": 0.25, "block": 0.15, "thud": 0.25, "seal": 0.25, "string": 0.3, "scissors": 0.3,
             "tear": 0.25, "punch": 0.12, "dial": 0.5}.get(c["type"])
        if d is None or free(c["t"], d):
            continue
        for dt in [k * 0.02 for k in range(1, 23)] + [-k * 0.02 for k in range(1, 6)]:
            if free(c["t"] + dt, d):
                c["t"] = round(c["t"] + dt, 3)
                break
    # soft touches never sit under a word at full gain (hits keep theirs; make_sfx.py guards the rest)
    for c in out:
        if c["type"] in ("shuffle", "air", "pencil", "paper", "fold", "card", "dab", "patter", "flips", "slider", "leaf",
                         "roll", "clocktick") and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.6, 4)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
