"""Finale  (the turn onto U6 after line 104, the lift-off, lines 105-106, then the end-screen hold to the last frame, 7:31.3).

Chapter 6 ends on station 6F at E(104) - 0.15 with its orange arrow pointing left along the runner. From there (LAYOUT's
finale; L033's method):
    the turn       the camera follows the runner left to U6 (x -5,400, the end of row 6), where the payoff is hand-painted
                   at ctx.t_final = E(104) + 0.1 (stage 1's PAYOFF[6]: VI · THE GUARD RAILS / SAFER PLUMBING, STEP BY STEP
                   / NO GUARD RAIL FOR THE PRICE), held E + 0.55 .. E + 1.10 (zoom 0.62-0.63); the courier slides off
                   6F's dock past the board to the runner's end, as in every turn
    the lift-off   from E + 1.10 to L(105) - 0.45 (inside line 104's 3.6 s gap): ONE zoom about a fixed point (log zoom,
                   smoothstep) out to the WHOLE FLOOR at ctx.Z_END, its centre at ctx.END_AT (30 % across, 39 % down: it
                   spans 6-54 % across); every station's small type fades as it begins (from far away it would be specks;
                   the U boards' payoffs too; the J numerals stay): the six rows read as one journey, from the tap at the
                   top left to the guard rails and the lessons at the bottom
    the end screen from L(105) - 0.4 (meta.json end_screen.start) NOTHING enters the right 40 % of the frame (the plain dark
                   beyond the floor): YouTube puts its end-screen elements there
    line 105       "7 to 14 days then. One business day now.": 1A's two tier rows light again, where the film began (a soft
                   orange glow round each), and two small rows above the floor name them (the voice has no year): 2000 ·
                   ABOUT 7–14 DAYS on "Seven", TODAY · T+1 on "One business"; a thin orange leader drops to station 1A
    line 106       "One tap, four institutions, and a share held in your name.": an orange GLINT runs the courier's route
                   along the runner, from 1B's tap through rows I-IV (broker, exchange, clearing corporation, depository)
                   into 4C's locker compartment, from "tap" to "in your name"; the compartment and its name card glow,
                   and BENEFICIAL OWNER: YOU (stage 1's OWNER_S, 4C's words) is written under the floor
    from L(105) + 0.1  the closing rows under the floor, about 28 / 24 px caps at 1080p, left of 54 %: F.DISCLAIMER on two
                   rows (FOR EDUCATION ONLY · NOT FINANCIAL ADVICE / NOT AFFILIATED WITH NSE, BSE, SEBI OR ANY BROKER), not
                   words of line 106
    the hold       to the end: a slow 1.2 % push-in about the floor's centre; fade-out 0.6 s (scene.py)
CARE: no swell, no tribute, no "the end" card: the finale restates the film's two settlement times and lets the route carry
the answer to the title's question. The sound of the whole film lives at the end of this file (_sound).
"""
import json
import math
import pathlib

import kit
from kit import Txt

import items as IT
from items import ACCENT_LT, Glint, Halo, Rule, runner_path_pts

LIGHT = (240, 236, 224)
LIGHT2 = (200, 196, 184)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e104 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole floor is reached here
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
    t_h0 = e104 + 0.55
    film.cam(t_h0, c0[0] - 60 * dxc, c0[1] - 60 * dyc, 0.62, 0.0)
    film.focus(t_h0, ux, uy, 3600, 0.25)
    z0 = 0.63
    t_go = e104 + 1.10
    film.cam(t_go, c0[0], c0[1], z0, 0.0)
    film.focus(t_go, ux, uy, 3600, 0.24)
    assert ctx.t_final < t_h0 and t_land - t_go > 1.5, (t_go, t_land)
    # the courier: off 6F's dock, past the U6 board to the runner's end (as in the turns between chapters)
    d6x, d6y = ctx.dock(6, 5)
    ctx.extra_keys += [(e104 + 0.15, d6x, d6y), (e104 + 0.95, ux - 1650, uy), (film.duration, ux - 1650, uy)]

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

    # every station's small type fades as the camera lifts off (from far away it would be 1-3 px specks): the floor keeps
    # the stations' drawings (tiers, pages' grey rows, lockers, rails, the net, photos, figures), the J numerals; the U
    # payoffs are type too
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
    assert nfade > 300, nfade

    # ---------------------------------------------------------------- line 105: 1A's two tier rows light again
    res = doc.res()
    cap_cond = lambda px: px / (0.688 * 0.5 * z2)                    # noqa: E731  world size for a cap height in px
    t_then, t_now = W(105, "Seven"), W(105, "One")
    ax, ay = ctx.st(1, 0)
    TW, TH, TG = 170.0, 270.0, 14.0                                   # 1A's tiers (ch01): 7 + 7 pale, then one
    x0 = ax - 1750
    w_then = 14 * TW + 13 * TG
    film.add(Halo(x0 + w_then / 2, ay - 225, w_then + 260, TH + 260, t_then - 0.1, width=900, dur=0.6, t_down=t_then + 2.6,
                  rest=0.5, strength=1.0, fill=0.75))
    w_now = 1000.0                                                    # today's one tier + its T+1
    film.add(Halo(x0 + w_now / 2 - 60, ay + 330, w_now + 120, 520, t_now - 0.1, width=900, dur=0.6, t_down=t_now + 2.2,
                  rest=0.5, strength=1.0, fill=0.85))
    size_ = cap_cond(26.0)
    y_r1, y_r2 = wy(0.100), wy(0.145)
    x_r = wx(0.115)
    film.add(Txt(F.END_THEN_S, x_r, y_r1, size_, t_then - 0.05, rgb=LIGHT, align="left", track=0.06, z=96))
    film.add(Txt(F.END_NOW_S, x_r, y_r2, size_, t_now - 0.05, rgb=ACCENT_LT, align="left", track=0.06, z=96))
    lead_x = x0 + w_then * 0.25
    film.add(Rule((lead_x, wy(0.156)), (lead_x, ay - 560), t_then + 0.1, dur=0.35, width=cap_cond(1.6), rgb=ACCENT_LT, z=95))
    for s_, yy in ((F.END_THEN_S, y_r1), (F.END_NOW_S, y_r2)):
        xr_ = x_r + kit.text_width(res, s_, size_, "cond", 0.06)
        assert sx(xr_) < 0.54 and sx(x_r) > 0.05 and sy(yy) > 0.075, (s_, sx(xr_), sy(yy))

    # ---------------------------------------------------------------- line 106: the route glints from the tap to the locker
    t_tap, t_name = W(106, "tap"), W(106, "in your name")
    bx1, by1 = ctx.st(1, 1)
    lkx, lky = 16200 - 1050, 12600 - 30                               # 4C's compartment (ch04: the locker's inner(0))
    pts = runner_path_pts((bx1 - 1330, by1), (ctx.st(4, 2)[0], ctx.row_y(4))) + [(lkx, lky)]
    film.add(Glint(pts, t_tap - 0.05, t_name + 0.15, width=cap_cond(12.0) * 0.688, tail=60000.0, hold=4.0))
    film.add(Halo(lkx, lky + 140, 1500, 900, t_name + 0.05, width=760, dur=0.5, t_down=t_name + 3.5, rest=0.6, strength=1.0,
                  fill=0.6))
    t_close = L(ctx.FINALE[0]) + 0.1
    x_l = wx(0.062)
    y_own = wy(0.650)
    size_o = cap_cond(27.0)
    film.add(Txt(F.END_OWNER_S, x_l, y_own, size_o, t_name + 0.10, rgb=ACCENT_LT, align="left", track=0.06, z=96))

    # ---------------------------------------------------------------- from the landing: the closing rows under the floor
    sizes_c = (cap_cond(24.0), cap_cond(21.5))
    y1, y2 = wy(0.692), wy(0.728)
    film.add(Txt(F.CLOSE_ROWS[0], x_l, y1, sizes_c[0], t_close, rgb=LIGHT, align="left", track=0.05, z=96))
    film.add(Txt(F.CLOSE_ROWS[1], x_l, y2, sizes_c[1], t_close + 0.2, rgb=LIGHT2, align="left", track=0.05, z=96))
    for s_, sz_ in zip(F.CLOSE_ROWS + (F.END_OWNER_S,), sizes_c + (size_o,)):
        x_r2 = x_l + kit.text_width(res, s_, sz_, "cond", 0.05)
        assert sx(x_r2) < 0.54 and sx(x_r2, z1) < 0.54, sx(x_r2)
    # the right 40 % stays the plain dark: the floor, the halos, the rows and the glint are left of 56 %
    assert sx(r_) < 0.56 and sx(r_, z1) < 0.56 and sx(l_) > 0.04
    assert sy(b_, z1) < 0.64 and 0.728 < 0.74
    ctx.t_close = t_close
    ctx.finale_times = dict(t_go=t_go, t_land=t_land, t_then=t_then, t_now=t_now, t_tap=t_tap, t_name=t_name,
                            t_close=t_close)
    snd = globals().get("_sound")
    if snd:                                   # deferred: the courier (scene.py builds it after this file) must exist
        _all = type(film).all_cues

        def all_cues(_f=film):
            if not getattr(_f, "_l034_sound", False):
                snd(_f, ctx, t_go, t_land)
                _f._l034_sound = True
            return _all(_f)
        film.all_cues = all_cues


# ---------------------------------------------------------------- the sound of the relay
# item class -> {its cue kind: (our kind, gain)}; a kind not listed is dropped (None = silent on purpose)
VOICE = {
    "PaintMark": {"stamp": ("brush", 0.20)}, "Flash": {"stamp": None},           # a U board's payoff: hand-painted
    "NumeralLit": {"pop": ("dab", 0.12)}, "Plate": {"pop": ("card", 0.08)}, "Ticket": {"pop": ("card", 0.08)},
    "Tag": {"slide": None},
    "DocPage": {"pencil": ("pencil", 0.11)}, "SpeechPage": {"pencil": ("pencil", 0.11)}, "SlidePage": {"pencil": ("paper", 0.10)},
    "Slip": {"slide": ("paper", 0.10)}, "FaceCard": {"slide": ("paper", 0.10)}, "Certificate": {"slide": ("tear", 0.12)},
    "Stamper": {"stamp": ("stamp", 0.16)}, "InkStamp": {"stamp": ("stamp", 0.16)}, "Twine": {"pencil": ("pencil", 0.09)},
    "Paperweight": {"drop": ("brass", 0.16)}, "ClearBlock": {"drop": ("heavy", 0.18)}, "Magnifier": {"drop": ("brass", 0.12)},
    "StrongBox": {"click": ("padlock", 0.15), "slide": ("hinge", 0.10)}, "Locker": {"click": ("latch", 0.15), "slide": ("hinge", 0.12)},
    "DotGrid": {"ticks": ("patter", 0.08)}, "ClockKeys": {"clock": ("clock", 0.10)}, "Till": {"ticks": ("printer", 0.10)},
    "NoteSheet": {"slide": ("printer", 0.10), "stamp": ("tick", 0.06)}, "CalendarSlips": {"ticks": ("drops", 0.09)},
    "Phone": {"click": ("tap", 0.12)}, "WindowPhone": {"pop": ("tap", 0.08)},
    "TierRow": {"tick": ("tier", 0.10)}, "TierSteps": {"tick": ("tier", 0.08)}, "PaleTierRow": {"tick": ("tier", 0.08)},
    "Bar": {"tick": ("tick", 0.07)}, "SplitBar": {"tick": ("tick", 0.07)}, "PctGrid": {"tick": ("tick", 0.07)},
    "DayStrip": {"tick": ("tick", 0.07)}, "TickBox": {"pop": ("tick", 0.08)}, "Bracket": {"pencil": ("pencil", 0.08)},
    "PriceSketch": {"pencil": ("pencil", 0.10)}, "PathsCard": {"pencil": ("pencil", 0.10)},
    "CalendarLeaf": {"leaf": ("paper", 0.09)}, "GuardRail": {"rail": ("rail", 0.10)}, "SafetyNet": {"net": ("net", 0.12)},
    "Courier": {"slide": ("jute", 0.09)},
    "Num": {"ticks": None, "impact": None}, "Ping": {"pop": None},
}
TEXTURES = ("room", "bird", "jute", "air", "clock", "printer", "drops", "patter")
DURS = {"printer": 1.4, "jute": 1.0, "patter": 1.0}


def _sound(film, ctx, t_go, t_land):
    """The whole film's effects, restrained and of the relay's world: the items' own cues re-voiced by the item that makes
    them (make_sfx.py synthesises the kinds; a page sounds a pencil at its FIRST highlight only), plus, placed here: a quiet
    morning room tone under everything (12 s segments, so the word guard can turn down one segment), a far bird in a few
    long pauses (the chapter turns and the end), a soft steel clink when the carrier is set down on a tray (only where no
    word is spoken), the jute shuffle under every slide of the carrier, a soft air movement under the camera glides that
    have no slide under them and under the lift-off. CARE: chapter VI's Karvy lines (6A-6B, lines 86-91) are sparse and
    neutral (gains x 0.6, at most one hit every 2 s, nothing struck); no cash-register sound anywhere; the voice always wins
    (make_sfx.py's guard turns down anything still under a word). Builds the final cue list (film.sfx) and turns the
    automatic cues off, so render.py --cues writes it."""
    L, E, W = ctx.L, ctx.E, ctx.W
    n_lines = ctx.FINALE[1]
    speech = [(L(i) - 0.12, E(i)) for i in range(1, n_lines + 1)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    karvy = (L(86) - 0.3, E(91) + 0.4)

    def zone_gain(t):
        return 0.6 if karvy[0] <= t <= karvy[1] else 1.0

    out = []
    ctx.unvoiced = {}
    seen_pages = set()
    slides = []
    for it in film.items:
        if not it.sfx:
            continue
        name = type(it).__name__
        table = VOICE.get(name, {})
        cues = [c for c in it.cues() if c[1] is not None and 0 <= c[1] <= film.duration]
        if name == "Courier":                                         # each slide with its own length (the jute shuffle)
            cues = [("slide", t0_, 0.25, {"dur": min(2.0, t1_ - t0_)}) for (t0_, x0_, y0_), (t1_, x1_, y1_)
                    in zip(it.keys, it.keys[1:]) if abs(x1_ - x0_) + abs(y1_ - y0_) > 1 and t1_ - t0_ > 0.3]
        for kind, t, gain, kw in cues:
            if kind not in table:
                ctx.unvoiced[(name, kind)] = ctx.unvoiced.get((name, kind), 0) + 1
                continue
            v = table[kind]
            if v is None:
                continue
            if name in ("DocPage", "SpeechPage"):                     # a page: one pencil at its first highlight
                if id(it) in seen_pages:
                    continue
                seen_pages.add(id(it))
            c = {"type": v[0], "t": round(t, 3), "gain": round(v[1] * zone_gain(t), 4)}
            if "dur" in kw:
                c["dur"] = round(max(0.3, float(kw["dur"])), 3)
            elif v[0] in DURS:
                c["dur"] = DURS[v[0]]
            if v[0] == "brush" and name == "PaintMark":
                c["dur"] = 0.7
            if name == "Courier":
                slides.append(t)
            out.append(c)
    # the carrier set down on a tray: a soft steel clink at each arrival (ctx.hops), in the nearest gap between words up to
    # 0.9 s after it (most arrivals fall on a line's first words: those stay silent)
    wl0 = json.loads((pathlib.Path(__file__).resolve().parents[1] / "audio" / "words.json").read_text())["lines"]
    spans0 = sorted((a_, max(b_, a_ + 0.08)) for ws in wl0.values() for a_, b_ in ws)
    for (ch, k), (ta, dur) in sorted(ctx.hops.items(), key=lambda kv: kv[1][0]):
        for dt in [j * 0.03 for j in range(0, 31)]:
            tc = ta + dt
            if not any(a_ - 0.04 < tc + 0.18 and tc < b_ for a_, b_ in spans0 if a_ < tc + 1 and b_ > tc - 1):
                out.append({"type": "clink", "t": round(tc, 3), "gain": round(0.09 * zone_gain(tc), 4)})
                break
        else:                                  # no gap: a softer, duller set-down right on the landing (the guard checks it)
            out.append({"type": "clinklo", "t": round(ta, 3), "gain": round(0.06 * zone_gain(ta), 4)})
    # the camera glides with no carrier slide under them: a very soft air movement (never in the lift-off)
    whoosh = [c for c in type(film).all_cues(film) if c["type"] == "whoosh"] if film.auto_whoosh else []
    for c in whoosh:
        t = c["t"]
        if t_go - 0.3 < t < t_land + 0.5 or any(abs(t - s_) < 0.8 for s_ in slides):
            continue
        out.append({"type": "air", "t": round(t, 3), "gain": round(0.06 * zone_gain(t), 4), "dur": 0.9})
    # restrained: never two of a kind within its gap, never two hits within 0.12 s; the Karvy lines sparser still
    hits_first = ("stamp", "brush", "heavy", "latch", "padlock", "brass", "rail", "net", "clink", "clinklo")
    out.sort(key=lambda c: (c["t"], 0 if c["type"] in hits_first else 1))
    kept, last, last_any = [], {}, -9.0
    for c in out:
        k = c["type"]
        gap = 0.6 if k in ("tick", "tap", "card", "tier") else 0.45 if k in ("pencil", "paper", "dab") else 0.25
        if k in last and c["t"] - last[k] < gap:
            continue
        if k not in TEXTURES:
            min_any = 2.0 if zone_gain(c["t"]) < 1 else 0.12
            if c["t"] - last_any < min_any:
                continue
        last[k] = c["t"]
        if k not in TEXTURES:
            last_any = c["t"]
        kept.append(c)
    out = kept
    # the beds and far textures placed by hand
    seg, pitch = 12.0, 10.0
    t0 = 0.0
    while t0 < film.duration - 1.0:
        d = min(seg, film.duration - t0)
        out.append({"type": "room", "t": round(t0, 3), "gain": 0.022, "dur": round(d, 3)})
        t0 += pitch
    birds = [E(ctx.LINES[ch][1]) + 0.9 for ch in (1, 2, 4)] + [E(n_lines) + 1.2, E(n_lines) + 4.6]
    for tb_ in birds:
        out.append({"type": "bird", "t": round(tb_, 3), "gain": 0.05})
    out.append({"type": "air", "t": round(t_go - 0.05, 3), "gain": 0.09, "dur": round(t_land - t_go + 0.2, 3)})
    # no small tick on a line's first word (it can turn a consonant into another)
    starts = [L(i) for i in range(1, n_lines + 1)]
    out = [c for c in out if not (c["type"] in ("tick", "tap", "card", "pencil", "dab", "tier")
                                  and any(s0_ - 0.06 < c["t"] < s0_ + 0.42 for s0_ in starts))]
    # the hero sounds are nudged into the nearest gap between words (at most 0.1 s earlier or 0.45 s later)
    wl = json.loads((pathlib.Path(__file__).resolve().parents[1] / "audio" / "words.json").read_text())["lines"]
    spans = sorted((a_, max(b_, a_ + 0.08)) for ws in wl.values() for a_, b_ in ws)

    def free(t0_, d):
        return not any(a_ < t0_ + d and t0_ < b_ for a_, b_ in spans if a_ < t0_ + d + 1 and b_ > t0_ - 1)
    for c in out:
        d = {"stamp": 0.2, "brush": 0.25, "heavy": 0.3, "latch": 0.2, "padlock": 0.2, "brass": 0.2, "rail": 0.25,
             "net": 0.3, "tear": 0.25}.get(c["type"])
        if d is None or free(c["t"], d):
            continue
        for dt in [k * 0.02 for k in range(1, 23)] + [-k * 0.02 for k in range(1, 6)]:
            if free(c["t"] + dt, d):
                c["t"] = round(c["t"] + dt, 3)
                break
    # soft touches never sit under a word at full gain (hits keep theirs; make_sfx.py guards the rest)
    for c in out:
        if c["type"] in ("jute", "air", "pencil", "paper", "brush", "tick", "tap", "card", "drops", "printer", "patter") \
                and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.6, 4)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
