"""Finale  (the turn onto U6 after line 98, the lift-off, lines 99-100, then the end-screen hold to the last frame, 8:07.0).

Chapter 6 ends on station 6F at E(98) - 0.15 with its violet arrow pointing left along the river. From there (LAYOUT's
finale; the method of L025-L032):
    the turn       the camera follows the river left to U6 (x -5,400, the end of reach 6), where the payoff is stencilled at
                   ctx.t_final = E(98) + 0.1 (stage 1's PAYOFF[6]: VI · WHAT WAS LEFT / NETWORKS · BELL LABS · 26,000+
                   PATENT FAMILIES / A COMPANY IS NOT ITS MOST FAMOUS PRODUCT), held E + 0.55 .. E + 1.10 (zoom 0.62-0.63)
    the lift-off   from E + 1.10 to L(99) - 0.45 (inside line 98's 3.6 s gap): ONE zoom about a fixed point (log zoom,
                   smoothstep) out to the WHOLE RIVER at ctx.Z_END, its centre at ctx.END_AT (30 % across, 39 % down: it
                   spans 6-54 % across); every station's small type fades as it begins (from far away it would be specks;
                   the U boards' payoffs too; the J numerals stay): the six reaches read as one journey, from the rapids
                   and the mill at the top left to the networks, Bell Labs and the lessons at the bottom
    the end screen from L(99) - 0.4 (meta.json end_screen.start) NOTHING enters the right 40 % of the frame (the plain dark
                   forest edge): YouTube puts its end-screen elements there
    line 99        "One year of phone profit had been worth more than the whole price.": 1A's two booms light again, where
                   the film began (a soft violet glow round each), and two small rows above the world name them with their
                   years (the voice has none: 2007 would step back in the lint): 2007 PROFIT · €7.58B (violet) on "phone
                   profit", 2013 PRICE · €5.44B on "whole price"; a thin violet leader drops to station 1A
    line 100       "But Nokia was never just its phones. That is why it is still here.": a violet GLINT runs down the whole
                   river, from the rapids (the 1865 mill) through the five bends and out at the bottom left, from "But" to
                   "here"; 3A's 'THE PENNY' glows and is sprayed again, small, on the bank above station 3A, at the edge
                   of the world's left column
    from L(99) + 0.1  the closing rows under the river, about 28 px caps at 1080p, left of 54 %: F.DISCLAIMER on two rows
                   (FOR EDUCATION ONLY · NOT FINANCIAL ADVICE / NOT AFFILIATED WITH NOKIA, HMD, MICROSOFT OR APPLE), not
                   words of line 100
    the hold       to the end: a slow 1.2 % push-in about the river's centre; fade-out 0.6 s (scene.py)
CARE: no swell, no tribute, no "the end" card: the finale restates the film's two numbers with their years and lets the
river carry the answer. The sound of the whole film lives at the end of this file (_sound).
"""
import json
import math
import pathlib

import kit
from kit import Txt

import items as IT
from items import ACCENT_LT, Glint, Halo, Rule, Spray

LIGHT = (240, 232, 214)
LIGHT2 = (200, 192, 176)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e98 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole river is reached here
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
    t_h0 = e98 + 0.55
    film.cam(t_h0, c0[0] - 60 * dxc, c0[1] - 60 * dyc, 0.62, 0.0)
    film.focus(t_h0, ux, uy, 3600, 0.25)
    z0 = 0.63
    t_go = e98 + 1.10
    film.cam(t_go, c0[0], c0[1], z0, 0.0)
    film.focus(t_go, ux, uy, 3600, 0.24)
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

    # every station's small type fades as the camera lifts off (from far away it would be 1-3 px specks): the river keeps
    # the stations' drawings (logs, planks, pages' grey rows, photos, figures), the J numerals; the U payoffs are type too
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

    # ---------------------------------------------------------------- line 99: 1A's two booms light again, with their years
    res = doc.res()
    cap_cond = lambda px: px / (0.692 * 0.5 * z2)                    # noqa: E731  world size for a cap height in px
    cap_sten = lambda px: px / (0.80 * 0.5 * z2)                     # noqa: E731
    t_prof, t_price = W(99, "phone profit"), W(99, "whole price")
    ax, ay = ctx.st(1, 0)
    PITCH, D, BG = 29.0, 25.0, 22.0                                   # 1A's logs (ch01): the profit boom and the price boom
    x0 = ax - 1760
    w_prof = (F.LOGS_PROFIT - 1) * PITCH + D + 7 * BG
    w_price = (F.LOGS_PRICE - 1) * PITCH + D + 5 * BG
    film.add(Halo(x0 + w_prof / 2, ay - 405, w_prof + 200, 420, t_prof - 0.1, width=700, dur=0.6, t_down=t_prof + 2.4,
                  rest=0.5, strength=1.0))
    film.add(Halo(x0 + w_price / 2, ay + 390, w_price + 200, 420, t_price - 0.1, width=700, dur=0.6, t_down=t_price + 2.0,
                  rest=0.5, strength=0.8, rgb=(236, 228, 214)))
    size_ = cap_cond(26.0)
    y_r1, y_r2 = wy(0.105), wy(0.150)
    x_r = wx(0.115)
    film.add(Txt(F.END_PROFIT_S, x_r, y_r1, size_, t_prof - 0.05, rgb=ACCENT_LT, align="left", track=0.06, z=96))
    film.add(Txt(F.END_PRICE_S, x_r, y_r2, size_, t_price - 0.05, rgb=LIGHT, align="left", track=0.06, z=96))
    lead_x = x0 + w_prof * 0.5
    film.add(Rule((lead_x, wy(0.162)), (lead_x, ay - 760), t_prof + 0.1, dur=0.35, width=cap_cond(1.6), rgb=ACCENT_LT, z=95))
    for s_, yy in ((F.END_PROFIT_S, y_r1), (F.END_PRICE_S, y_r2)):
        xr_ = x_r + kit.text_width(res, s_, size_, "cond", 0.06)
        assert sx(xr_) < 0.54 and sx(x_r) > 0.05 and sy(yy) > 0.075, (s_, sx(xr_), sy(yy))

    # ---------------------------------------------------------------- line 100: the glint down the whole river; 'THE PENNY'
    t_but, t_here = W(100, "But"), W(100, "here")
    film.add(Glint(t_but + 0.05, t_here + 0.15, x_start=13400.0, width=cap_cond(8.0), tail=70000.0))
    pnx, pny = 720.0, 8400 + 470                                      # 3A's 'THE PENNY' (ch03: Spray at 0 + 720, 8,400 + 470)
    t_penny = W(100, "still")
    film.add(Halo(pnx + 600, pny - 80, 1500, 420, t_penny - 0.2, width=420, dur=0.5, t_down=t_penny + 2.0, rest=0.55,
                  strength=0.7))
    psz = cap_sten(21.5)
    y_bank = ctx.row_y(3) - 1300 - 260                               # on the bank above reach 3, over station 3A
    film.add(Spray(F.PENNY_S, ax - 1500, y_bank, psz, t_penny, rot=0.0, rgb=ACCENT_LT, align="left", dur=0.5, z=96))
    pw_ = kit.text_width(res, F.PENNY_S, psz, "sten", 0.04)
    assert sx(ax - 1500 + pw_) < 0.54 and sy(y_bank) < sy(ctx.row_y(3) - 1300 + 120)

    # ---------------------------------------------------------------- from the landing: the closing rows under the river
    t_close = L(ctx.FINALE[0]) + 0.1
    sizes_c = (cap_cond(28.0), cap_cond(24.0))                       # the second row is longer: 24 px caps so it fits
    x_l = wx(0.062)
    y1, y2 = wy(0.655), wy(0.700)
    film.add(Txt(F.CLOSE_ROWS[0], x_l, y1, sizes_c[0], t_close, rgb=LIGHT, align="left", track=0.05, z=96))
    film.add(Txt(F.CLOSE_ROWS[1], x_l, y2, sizes_c[1], t_close + 0.2, rgb=LIGHT2, align="left", track=0.05, z=96))
    for s_, sz_ in zip(F.CLOSE_ROWS, sizes_c):
        x_r2 = x_l + kit.text_width(res, s_, sz_, "cond", 0.05)
        assert sx(x_r2) < 0.54 and sx(x_r2, z1) < 0.54, sx(x_r2)
    # the right 40 % stays the plain forest edge: the river, the halos, the rows and the glint are left of 56 %
    assert sx(r_) < 0.56 and sx(r_, z1) < 0.56 and sx(l_) > 0.04
    assert sy(b_, z1) < 0.64 and 0.705 < 0.74
    ctx.t_close = t_close
    ctx.finale_times = dict(t_go=t_go, t_land=t_land, t_prof=t_prof, t_price=t_price, t_but=t_but, t_here=t_here,
                            t_penny=t_penny, t_close=t_close)
    snd = globals().get("_sound")
    if snd:
        snd(film, ctx, t_go, t_land)


# ---------------------------------------------------------------- the sound of the river
# item class -> {its cue kind: (our kind, gain)}; a kind not listed is dropped (None = silent on purpose)
VOICE = {
    "PaintMark": {"stamp": ("spray", 0.20)}, "Flash": {"stamp": None},          # a U board's payoff: stencil-sprayed
    "NumeralLit": {"pop": ("dab", 0.12)}, "Ticket": {"pop": ("knock", 0.10)},
    "DocPage": {"pencil": ("pencil", 0.12)}, "SpeechPage": {"pencil": ("pencil", 0.12)},
    "Plank": {"plank": ("knock", 0.13), "slide": ("paper", 0.10)}, "NamePlank": {"plank": ("knock", 0.13)},
    "SoldPlank": {"plank": ("knock", 0.12), "spray": ("spray", 0.13), "slide": None, "splash": ("splash", 0.15)},
    "PhoneRow": {"tick": ("tap", 0.10)}, "ShareRow": {"tick": ("tap", 0.09)}, "FallRow": {"tick": ("tap", 0.09)},
    "NetSketch": {"blip": ("blip", 0.10)}, "MastPhone": {"blip": ("blip", 0.10)}, "MastRow": {"blip": ("blip", 0.10)},
    "LogBoom": {"logs": ("logs", 0.16)}, "RiverMini": {"tick": ("tap", 0.07)}, "Spray": {"spray": ("spray", 0.14)},
    "LogEnds": {"spray": ("dab", 0.08)}, "Tally": {"knock": ("knock", 0.15)}, "TorchPhone": {"click": ("click", 0.10)},
    "ShareLine": {"pencil": ("pencil", 0.10), "pop": ("tap", 0.08)}, "TwoShapes": {"pop": ("tap", 0.08)},
    "Conveyor": {"tick": None}, "MonthStrip": {"tick": ("tick", 0.07)}, "Gauge": {"tick": ("gauge", 0.12)},
    "People": {"tick": ("tap", 0.09)}, "VBars": {"tick": ("tap", 0.08)}, "TimeAxis": {"pop": ("tick", 0.07)},
    "Device": {"pop": ("tap", 0.08)}, "Tiles": {"tick": ("tap", 0.06)}, "Bracket": {"pencil": ("pencil", 0.09)},
    "Tag": {"slide": ("paper", 0.09)}, "Transistor": {"pencil": ("pencil", 0.11)}, "TagPhone": {"slide": ("paper", 0.11)},
    "ShareCerts": {"stamp": ("stamp", 0.12)}, "MarkedLogs": {"knock": None}, "TagField": {"patter": ("patter", 0.10)},
    "LessonPlank": {"knock": ("nail", 0.13)}, "RaftField": {"splash": ("splash", 0.11)},
    "Num": {"ticks": None, "impact": None}, "Ping": {"pop": None},
}
TEXTURES = ("water", "rapids", "belt", "patter", "hammer", "wind", "air", "glide")


def _sound(film, ctx, t_go, t_land):
    """The whole film's effects, restrained and of the river: the items' own cues re-voiced by the item that makes them
    (make_sfx.py synthesises the kinds; a page sounds a pencil at its FIRST highlight only; a network sketch blips at its
    first and last link), plus, placed here: the running-water bed under everything (12 s segments, so the word guard can
    turn down one segment), louder white water round 1D (the rapids), a soft belt rattle under 4A only, a timber-marking
    hammer while 6C's 26 log ends are marked, a far wind at three chapter turns (I->II, II->III, V->VI), the lift-off's
    soft air. Camera glides are re-voiced as a soft water swish. CARE: chapter IV (the fall) is thinned (gains x 0.6, at
    most one hit every 1.5 s, glides at half gain); 5D (Chennai) and 5E (Microsoft's cuts) are sparser still (x 0.5, one
    hit every 3 s): nothing comic, no swell, no crash. The voice always wins (make_sfx.py's guard turns down anything still
    under a word). Builds the final cue list (film.sfx) and turns the automatic cues off, so render.py --cues writes it."""
    L, E, W = ctx.L, ctx.E, ctx.W
    n_lines = ctx.FINALE[1]
    speech = [(L(i) - 0.12, E(i)) for i in range(1, n_lines + 1)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    iv = (L(45) - 0.3, E(65) + 0.4)
    cd = (L(71) - 0.3, E(75) + 0.4)                                    # 5D Chennai, 5E Microsoft's cuts

    def zone_gain(t):
        if cd[0] <= t <= cd[1]:
            return 0.5
        if iv[0] <= t <= iv[1]:
            return 0.6
        return 1.0

    out = []
    ctx.unvoiced = {}
    seen_pages, seen_net = set(), {}
    for it in film.items:
        if not it.sfx:
            continue
        name = type(it).__name__
        table = VOICE.get(name, {})
        cues = [c for c in it.cues() if c[1] is not None and 0 <= c[1] <= film.duration]
        if name in ("NetSketch", "MastPhone") and len(cues) > 2:
            cues = [cues[0], cues[-1]]                               # a sketch: its first and last link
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
            if v[0] == "spray" and name == "PaintMark":
                c["dur"] = 0.7
            out.append(c)
    # 6C: the timber-marking hammer while the 26 log ends are marked
    import items as IT_
    for it in film.items:
        if isinstance(it, IT_.MarkedLogs):
            out.append({"type": "hammer", "t": round(it.t0, 3), "gain": 0.11, "dur": round(max(0.3, it.t1 - it.t0), 3)})
    # the camera glides: the engine's fast-move detector, re-voiced as a soft water swish
    whoosh = [c for c in film.all_cues() if c["type"] == "whoosh"] if film.auto_whoosh else []
    for c in whoosh:
        t = c["t"]
        if t_go - 0.3 < t < t_land + 0.5:
            continue                                                  # the lift-off has its own sound
        quiet = not any(on_words(t + d) for d in (0.0, 0.15, 0.3, 0.45, 0.6))
        g = (0.10 if quiet else 0.06) * (0.5 if zone_gain(t) < 1 else 1.0)
        out.append({"type": "glide", "t": round(t, 3), "gain": round(g, 4)})
    # restrained: never two of a kind within its gap, never two hits within 0.12 s; IV / 5D-5E thinned further
    hits_first = ("spray", "splash", "stamp", "logs", "nail", "knock")
    out.sort(key=lambda c: (c["t"], 0 if c["type"] in hits_first else 1))
    kept, last, last_any = [], {}, -9.0
    for c in out:
        k = c["type"]
        gap = 0.6 if k in ("tap", "tick", "dab") else 0.45 if k in ("knock", "blip", "pencil") else 1.0 if k == "glide" else 0.25
        if k in last and c["t"] - last[k] < gap:
            continue
        if k not in TEXTURES:
            zg = zone_gain(c["t"])
            min_any = 3.0 if zg == 0.5 else 1.5 if zg == 0.6 else 0.12
            if c["t"] - last_any < min_any:
                continue
        last[k] = c["t"]
        if k not in TEXTURES:
            last_any = c["t"]
        kept.append(c)
    out = kept
    # beds and far textures placed by hand
    seg, pitch = 12.0, 10.0
    t0 = 0.0
    while t0 < film.duration - 1.0:
        d = min(seg, film.duration - t0)
        out.append({"type": "water", "t": round(t0, 3), "gain": 0.025, "dur": round(d, 3)})
        t0 += pitch
    a_r, b_r = L(11) - 1.4, E(14) + 1.2                               # 1D sits at the foot of the rapids
    out.append({"type": "rapids", "t": round(a_r, 3), "gain": 0.04, "dur": round(b_r - a_r, 3)})
    a_b, b_b = L(45) + 0.2, E(46) + 0.5                               # 4A's conveyor (it runs from the raft's arrival)
    out.append({"type": "belt", "t": round(a_b, 3), "gain": 0.06, "dur": round(b_b - a_b, 3)})
    for ch in (1, 2, 5):                                              # a far wind at three chapter turns
        a_w = E(ctx.LINES[ch][1]) + 0.35
        out.append({"type": "wind", "t": round(a_w, 3), "gain": 0.07, "dur": 2.4})
    out.append({"type": "air", "t": round(t_go - 0.05, 3), "gain": 0.10, "dur": round(t_land - t_go + 0.2, 3)})
    # no small tick on a line's first word (it can turn a consonant into another)
    starts = [L(i) for i in range(1, n_lines + 1)]
    out = [c for c in out if not (c["type"] in ("tap", "tick", "pencil", "dab", "blip", "knock")
                                  and any(s0_ - 0.06 < c["t"] < s0_ + 0.42 for s0_ in starts))]
    # the hero sounds are nudged into the nearest gap between words (at most 0.1 s earlier or 0.45 s later)
    wl = json.loads((pathlib.Path(film.ctx_dir if hasattr(film, "ctx_dir") else pathlib.Path(__file__).resolve().parents[1])
                     / "audio" / "words.json").read_text())["lines"]
    spans = sorted((a_, max(b_, a_ + 0.08)) for ws in wl.values() for a_, b_ in ws)

    def free(t0_, d):
        return not any(a_ < t0_ + d and t0_ < b_ for a_, b_ in spans if a_ < t0_ + d + 1 and b_ > t0_ - 1)
    for c in out:
        d = {"spray": 0.25, "splash": 0.25, "stamp": 0.2, "logs": 0.3, "nail": 0.2}.get(c["type"])
        if d is None or free(c["t"], d):
            continue
        for dt in [k * 0.02 for k in range(1, 23)] + [-k * 0.02 for k in range(1, 6)]:
            if free(c["t"] + dt, d):
                c["t"] = round(c["t"] + dt, 3)
                break
    # soft touches never sit under a word at full gain (hits keep theirs; make_sfx.py guards the rest)
    for c in out:
        if c["type"] in ("glide", "patter", "hammer", "pencil", "paper", "spray", "blip", "tap", "tick") \
                and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.6, 4)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
