"""Finale  (the turn onto U6 after line 91, the lift-off, lines 92-93, then the end-screen hold to the last frame at 8:01.7).

Chapter 6 ends on card 6F (the whole card: hindsight, the team, A TEAM) at E(91) + 0.2 with its arrow pointing left along the
seam. From there:
    the turn      as in every turn: the camera follows the seam left to U6, whose payoff is stamped by the brass die at
                  E(91) + 0.70 (VI · THE LESSONS / GROWTH EATS CASH · A BRAND IS EARNED / NEVER ONE SOURCE), held
                  E + 0.95 .. E + 1.45 (zoom 0.62-0.63, leaning toward the hide's centre)
    the lift-off  from E + 1.45 to L(92) − 0.45: ONE zoom about a fixed point (log zoom, smoothstep) up to the WHOLE HIDE at
                  ctx.Z_END, its centre at ctx.END_AT (30.5 % across, 37 % down; it spans about 6.5-54.5 % across); every
                  card's small type fades as it begins (from far away it would be specks): the bench keeps its studs, photos,
                  threads, tools, tags and the stitched seam
    the end screen from L(92) − 0.4 (meta.json end_screen.start) NOTHING enters the right 40 % of the frame (plain walnut)
    line 92       "So how does a company grow that fast, and still nearly go broke?": on "fast" card 1A (the hook: $46.4 BILLION
                  beside its 46.4-stud sheet) glows
    line 93       "It pays for tomorrow's shoes before today's are paid for. Plan for that gap, and growth stops being a trap.":
                  on "pays" a glow of blue light runs the whole seam, end to end, and leaves it stitched brighter; on "gap"
                  card 4A (THE CASH GAP) glows; on "trap" 1B's tag THE GROWTH TRAP · CHAPTER IV glows (1A pulses)
    after it      (E(93) + 0.25) a closing line under the hide, about 28 px caps at 1080p, left of 56 %, at 64.5 % and 70 %
                  of the height: FOR EDUCATION ONLY · NOT INVESTMENT ADVICE / NOT AFFILIATED WITH NIKE (not words of line 93)
    the hold      to the end: a slow push-in about the hide's centre (its right edge stays left of 56 %); fade-out 0.6 s
Sound for the whole film lives at the end of this file (_sound): the items' own cues re-voiced for the pattern bench
(make_sfx.py synthesises them: leather snaps, a mallet's tap on leather, rubber flicks, an awl punch's click, a needle
drawing thread, a brass die's thunk, a round knife's snip, pencil on manila, a ring's ting, the gavel's knock, the waffle
iron's clunk).
"""
import json
import math
import pathlib

import kit
from kit import Txt

import items as IT
from items import LABEL_H, LABEL_W, ZONE_H, ZONE_W, CardGlow, SeamRun

LIGHT = (232, 222, 204)
LIGHT2 = (176, 160, 140)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e91 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole hide is reached here
    t_end = L(ctx.FINALE[0]) - 0.4                                    # the end screen starts (meta.json end_screen.start)
    meta = json.loads((pathlib.Path(__file__).resolve().parents[1] / "meta.json").read_text())
    assert abs(meta["end_screen"]["start"] - t_end) < 0.01, (meta["end_screen"]["start"], t_end)
    t_last = getattr(ctx, "ch6_last_key", e91 - 0.15)                 # chapter 6's last key (A TEAM lands on its last word)

    # ---------------------------------------------------------------- the turn onto U6 (stamped as in every turn)
    mk = ctx.marks[6]
    old = mk.t_in
    t_st = t_last + 0.50                                              # the die strikes as the camera arrives (scene's turns:
    mk.t_in = mk.tack.t_in = t_st                                     # stamp at E + 0.30, hold from E + 0.55)
    film.shakes = [s for s in film.shakes if abs(s[0] - (old + 0.02)) > 1e-6 and abs(s[0] - (old + 0.03)) > 1e-6
                   and abs(s[0] - (old + 0.04)) > 1e-6 and abs(s[0] - old) > 1e-6]
    for it in (mk, mk.tack):
        for sh in it.shakes():
            film.shake(*sh)
    ux, uy = ctx.ulabel(6)
    lift = 0.08 * 2160 / 0.62                                         # the tag about 42 % down (as scene.py's turns)
    dxc, dyc = ctx.B_CX - ux, ctx.B_CY - uy                           # lean a little toward the hide's centre (where we go)
    n_ = math.hypot(dxc, dyc); dxc, dyc = dxc / n_, dyc / n_
    c0 = (ux + 180 * dxc, uy + 180 * dyc + lift)
    t_h0 = t_st + 0.25
    film.cam(t_h0, c0[0] - 60 * dxc, c0[1] - 60 * dyc, 0.62, 0.0)
    film.focus(t_h0, ux, uy, 3600, 0.28)
    z0 = 0.63
    t_go = t_h0 + 0.50
    film.cam(t_go, c0[0], c0[1], z0, 0.0)
    film.focus(t_go, ux, uy, 3600, 0.26)
    assert t_land - t_go > 1.5, (t_go, t_land)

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
        film.focus(t, ux + (ctx.B_CX - ux) * e, uy + (ctx.B_CY - uy) * e, 3600 + (60000 - 3600) * e, 0.26 - 0.24 * e)
    assert abs(cx_ - c1[0]) < 1 and abs(cy_ - c1[1]) < 1
    # the hold: a slow push-in about the hide's centre (END_AT stays put; the hide's right edge stays left of 56 %)
    z2 = z1 * 1.012
    ex_, ey_ = ctx.END_AT
    l_, t_, r_, b_ = ctx.BOARD
    assert ex_ + (r_ - ctx.B_CX) * z2 / kit.FW < 0.56
    film.cam(film.duration, ctx.B_CX + (0.5 - ex_) * kit.FW / z2, ctx.B_CY + (0.5 - ey_) * 2160.0 / z2, z2, 0.0)
    film.focus(film.duration, ctx.B_CX, ctx.B_CY, 60000, 0.02)

    # every card's small type fades as the camera lifts off (from far away it would be 1-3 px specks, never meant to be read):
    # the bench keeps its studs, photos, threads, rings, tools, the leather chips and tags (their type fades), the stitched
    # seam and the J numerals; 1B's blue tag THE GROWTH TRAP stays (a blue mark that glows on "trap")
    t_fade = t_go + 0.25
    st = ctx.st
    trap_tag = None
    for it in film.items:
        if isinstance(it, kit.Tag) and "GROWTH TRAP" in it.text and abs(it.y - st(1, 1)[1]) < 1000:
            trap_tag = it
    assert trap_tag is not None
    for it in film.items:
        if it is ctx.board or it.t_in > t_go or it is trap_tag:
            continue
        if isinstance(it, (kit.Txt, kit.Num, kit.Tag, IT.LabelMark, IT.InkStamp, IT.SwapPlates)):
            if it.t_out is None or it.t_out > t_fade:
                it.t_out = t_fade
        elif isinstance(it, (IT.Chip, IT.LeatherTag, IT.SwingTag, IT.ShareBar)):
            it.type_out = t_fade

    # ---------------------------------------------------------------- lines 92-93 over the whole hide
    t_fast = W(92, "fast")
    t_pays, t_gap, t_trap = W(93, "pays"), W(93, "gap"), W(93, "trap")
    assert t_fast > t_end
    board = ctx.board
    film.add(SeamRun(board, 0.0, board.cum[-1], t_pays - 0.05, 2.6, size=950))
    pad_ = 300
    zw, zh = ZONE_W + 2 * pad_, ZONE_H + 2 * pad_
    hook = [(*st(1, 0), zw, zh)]                                      # 1A: $46.4 BILLION beside its 46.4-stud sheet
    film.add(CardGlow(hook, t_fast - 0.03, width=170, pulse_t=t_trap - 0.03))
    gap = [(*st(4, 0), zw, zh)]                                       # 4A: THE CASH GAP
    film.add(CardGlow(gap, t_gap - 0.03, width=170))
    tw_ = trap_tag.width(doc.res())
    trap = [(trap_tag.x, trap_tag.y + trap_tag.size * 0.62, tw_ + 1400, trap_tag.size * 1.25 + 1100)]
    film.add(CardGlow(trap, t_trap - 0.05, width=150, radius=300))
    for (x_, y_, w_, h_) in hook + gap + trap:                        # the right 40 % stays the plain walnut bench
        assert ex_ + (x_ + w_ / 2 + 500 - ctx.B_CX) * z2 / kit.FW < 0.57, x_
    for (px_, py_) in board.path:
        assert ex_ + (px_ + 1500 - ctx.B_CX) * z2 / kit.FW < 0.57

    # after the last word: a closing line under the hide, readable on a phone (about 28 px caps at 1080p)
    t_close = E(ctx.FINALE[1]) + 0.25
    res = doc.res()
    size_ = 28.0 / (0.7 * 0.5 * z2)                                   # world px for a 28 px cap height at 1080p
    x_l = l_ + 700
    y1 = ctx.B_CY + (0.645 - ey_) * 2160.0 / z2                       # baselines at 64.5 % and 70 % of the height
    y2 = ctx.B_CY + (0.700 - ey_) * 2160.0 / z2
    film.add(Txt(F.CLOSE_1, x_l, y1, size_, t_close, rgb=LIGHT, align="left", track=0.06, z=96))
    film.add(Txt(F.CLOSE_2, x_l, y2, size_, t_close + 0.2, rgb=LIGHT2, align="left", track=0.06, z=96))
    for s_ in (F.CLOSE_1, F.CLOSE_2):
        x_r = x_l + kit.text_width(res, s_, size_, "cond", 0.06)
        assert ex_ + (x_r - ctx.B_CX) * z2 / kit.FW < 0.56, (x_r - ctx.B_CX) * z2 / kit.FW + ex_
    assert ey_ + (b_ - ctx.B_CY) * z2 / 2160 < 0.60 < ey_ + (y1 - size_ * 0.72 - ctx.B_CY) * z2 / 2160
    ctx.t_close = t_close
    ctx.finale_times = dict(t_st=t_st, t_go=t_go, t_land=t_land, t_fast=t_fast, t_pays=t_pays, t_gap=t_gap, t_trap=t_trap,
                            t_close=t_close)

    _sound(film, ctx, t_go, t_land, t_fast, t_pays, t_gap, t_trap, t_close)


# ---------------------------------------------------------------- the sound of the pattern bench
# item class -> {its cue kind: (our kind, gain)}; anything not listed keeps a soft tap or is dropped (None)
VOICE = {
    "LabelMark": {"stamp": ("die", 0.42)}, "Flash": {"stamp": None},                  # one strike: the brass die
    "BrandTag": {"stamp": ("die", 0.34)}, "InkStamp": {"stamp": ("stamp", 0.30)},
    "LabelLit": {"pop": ("tap", 0.22)},
    "StudSheet": {"clacks": ("studs", 0.28)}, "StudSole": {"clacks": ("studs", 0.24)}, "PairRow": {"clacks": ("studs", 0.22)},
    "BootPattern": {"clacks": ("studs", 0.22), "pencil": ("pencil", 0.2)},
    "StudMove": {"clacks": ("flick", 0.28)}, "StakeJoin": {"clack": ("flick", 0.3)},
    "BlockSheet": {"clacks": ("studs", 0.24), "slide": ("slide", 0.22), "click": ("flick", 0.24)},
    "PeelSheet": {"slide": ("peel", 0.26), "clacks": ("studs", 0.2), "pop": ("tap", 0.2)},
    "FallSheet": {"slide": ("tumble", 0.28)},
    "Punch": {"click": ("punch", 0.34)},
    "RoundKnife": {"snip": ("snip", 0.34)},
    "Threads": {"pencil": ("zip", 0.24), "pop": ("tap", 0.2)},
    "ShareBar": {"zip": ("zip", 0.28)}, "StitchRow": {"zip": ("stitches", 0.26)},
    "GoldRing": {"pop": ("ting", 0.24)},
    "Gavel": {"impact": ("knock", 0.40)},
    "WaffleIron": {"impact": ("clunk", 0.40), "slide": ("pour", 0.22)},
    "SwapPlates": {"slide": ("slide", 0.22)},
    "LeatherTag": {"pop": ("snap", 0.28)}, "Tag": {"slide": ("snap", 0.20)},
    "SwingTag": {"pop": ("snap", 0.24), "pencil": ("pencil", 0.2)},
    "Chip": {"pop": ("tap", 0.22)}, "Ping": {"pop": ("tap", 0.2)}, "Rosette": {"pop": ("tap", 0.22)},
    "Seats": {"tap": ("tap", 0.24)},
    "Invoice": {"pencil": ("pencil", 0.24)}, "TermPaper": {"marker": ("marker", 0.2)}, "FilingPage": {"marker": ("marker", 0.2),
                                                                                                    "pencil": ("pencil", 0.2)},
    "Marker": {"marker": ("marker", 0.2)},
    "PatentSheet": {"pencil": ("pencil", 0.22)}, "ShoeOutline": {"pencil": ("pencil", 0.22)},
    "SoleSlot": {"pencil": ("pencil", 0.2)}, "SoleSketches": {"pencil": ("pencil", 0.22)}, "Analogy": {"pencil": ("pencil", 0.2)},
    "Rule": {"pencil": ("pencil", 0.2)}, "Arrow": {"pencil": ("pencil", 0.2)}, "Bracket": {"pencil": ("pencil", 0.2)},
    "Check": {"pencil": ("pencil", 0.2)}, "CurveArrow": {"pencil": ("pencil", 0.2)},
    "Num": {"ticks": None, "impact": None},
}


def _sound(film, ctx, t_go, t_land, t_fast, t_pays, t_gap, t_trap, t_close):
    """The whole film's effects, restrained and of the pattern bench: the items' own cues re-voiced by the item that makes
    them (make_sfx.py synthesises the kinds); camera glides along the seam are the needle drawing its waxed thread through
    leather (a short soft zip); texture sounds at half gain while the narrator speaks. The voice always wins (make_sfx.py's
    guard turns down anything still under a word). Builds the final cue list itself (film.sfx) and turns the automatic cues
    off, so render.py --cues writes it."""
    L, E = ctx.L, ctx.E
    speech = [(L(i) - 0.12, E(i)) for i in range(1, 94)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    out = []
    ctx.unvoiced = {}
    for it in film.items:
        if not it.sfx:
            continue
        name = type(it).__name__
        table = VOICE.get(name, {})
        for kind, t, gain, kw in it.cues():
            if not (0 <= t <= film.duration):
                continue
            if name == "StudSheet" and all(abs(f[0] - it.t_in) < 0.05 for f in it.fills if f[0] <= t + 1e-6) and \
                    abs(t - it.t_in) < 0.05:
                continue                                              # laid out already set: silent
            if kind not in table:
                ctx.unvoiced[(name, kind)] = ctx.unvoiced.get((name, kind), 0) + 1
                if kind in ("pop", "tick"):
                    out.append({"type": "tap", "t": round(t, 3), "gain": 0.18})
                continue
            v = table[kind]
            if v is None:
                continue
            c = {"type": v[0], "t": round(t, 3), "gain": v[1]}
            if "dur" in kw and v[0] in ("studs", "flick", "stitches", "zip"):
                c["dur"] = round(float(kw["dur"]), 3)
            out.append(c)
    # camera glides: the engine's fast-move detector, re-voiced as the needle drawing thread along the seam
    film.sfx = []
    whoosh = [c for c in film.all_cues() if c["type"] == "whoosh"] if film.auto_whoosh else []
    for c in whoosh:
        t = c["t"]
        if t_go - 0.3 < t < t_land + 0.5:
            continue                                                  # the lift-off has its own riser
        quiet = not any(on_words(t + d) for d in (0.0, 0.15, 0.3, 0.45, 0.6))
        out.append({"type": "glide", "t": round(t, 3), "gain": 0.18 if quiet else 0.11})
    # restrained: never two of a kind within 0.25 s (taps / snaps 0.6 s, markers 0.5 s, glides 1.0 s), and never two hits of
    # any kind within 0.12 s (the first one stays)
    out.sort(key=lambda c: c["t"])
    kept, last, last_any = [], {}, -9.0
    for c in out:
        k = c["type"]
        gap = 0.6 if k in ("tap", "snap") else 0.5 if k == "marker" else 1.0 if k == "glide" else 0.25
        if k in last and c["t"] - last[k] < gap:
            continue
        if k != "glide" and c["t"] - last_any < 0.12:
            continue
        last[k] = c["t"]
        if k != "glide":
            last_any = c["t"]
        kept.append(c)
    out = kept
    # the finale: a soft riser under the lift-off, a thread drawn the length of the seam as the light runs it, taps as the
    # cards glow, a last soft mallet tap as the closing line appears
    out.append({"type": "riser", "t": round(t_go - 0.05, 3), "gain": 0.13, "dur": round(t_land - t_go + 0.05, 3)})
    out.append({"type": "seamrun", "t": round(t_pays - 0.05, 3), "gain": 0.10, "dur": 2.6})
    for t in (t_fast, t_gap, t_trap):
        out.append({"type": "tap", "t": round(t - 0.03, 3), "gain": 0.18})
    out.append({"type": "mallet", "t": round(t_close, 3), "gain": 0.16})
    # the voice always wins: textures never sit under a word at full gain (hits keep theirs)
    for c in out:
        if c["type"] in ("glide", "zip", "stitches", "pencil", "marker", "slide", "peel", "pour", "studs", "tumble",
                         "seamrun") and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.5, 3)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
