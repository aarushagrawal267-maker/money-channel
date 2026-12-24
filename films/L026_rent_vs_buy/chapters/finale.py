"""Finale  (the turn onto U6 after line 106, the lift-off, lines 107-108, then the end-screen hold to the last frame at 7:34.5).

Chapter 6 ends on station 6F at E(106) − 0.15 with its arrow pointing left along the thread. From there:
    the turn      as in every turn: the camera follows the thread left to U6, whose payoff is embroidered at E(106) + 0.30
                  (VI · IT DEPENDS / PRICE ÷ RENT · HOW LONG YOU STAY / AND INVESTING THE GAP), and holds it E + 0.55 .. 1.10
    the lift-off  from E + 1.10 to L(107) − 0.45: ONE zoom about a fixed point (log zoom, smoothstep) up to the WHOLE QUILT
                  at ctx.Z_END, its centre at ctx.END_AT (30.5 % across, 37 % down; it spans about 6.5-54.5 % across):
                  every row sewn, the thread travelled from J1 to U6
    the end screen from L(107) − 0.4 (meta.json end_screen.start) NOTHING enters the right 40 % of the frame
    line 107      "Rent versus buy isn't a moral question. It's a math question, and a life question.": on "math" a glow of
                  marigold light runs the whole thread, J1 -> U6 (the math, chapter by chapter); on "life" block 1B (the
                  two households on one street, their houses lit) glows
    line 108      "Run your own numbers before you sign anything.": on "numbers" 1B's glow goes out and 6A (the ratio) and
                  6E (the five questions) glow instead
    after it      (E(108) + 0.25) a closing line under the quilt, about 28 px caps at 1080p, left of 57 %:
                  AN EXAMPLE, NOT ADVICE / YOUR CITY, YOUR STAY, YOUR NUMBERS
    the hold      to the end: a slow push-in about the quilt's centre (its right edge stays left of 56 %); fade-out 0.6 s
Sound for the whole film lives at the end of this file (_sound): the items' own cues re-voiced for the quilt (make_sfx.py:
soft thread pulls, button clicks, a scissor snip for money cut out, a thimble tap on the labels, a pin tap, a dial's clicks).
"""
import json
import math
import pathlib

import kit
from kit import Txt

import items as IT
from items import LABEL_H, LABEL_W, ZONE_H, ZONE_W, BlockGlow, ThreadRun

CREAM = (238, 228, 206)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e106 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole quilt is reached here
    t_end = L(ctx.FINALE[0]) - 0.4                                    # the end screen starts (meta.json end_screen.start)
    meta = json.loads((pathlib.Path(__file__).resolve().parents[1] / "meta.json").read_text())
    assert abs(meta["end_screen"]["start"] - t_end) < 0.01, (meta["end_screen"]["start"], t_end)

    # ---------------------------------------------------------------- the turn onto U6 (embroidered as in every turn)
    mk = ctx.marks[6]
    old = mk.t_in
    mk.t_in = mk.tack.t_in = e106 + 0.30                              # scene.py planted it at t_final; the shakes move too
    film.shakes = [s for s in film.shakes if abs(s[0] - (old + 0.03)) > 1e-6 and abs(s[0] - (old + 0.04)) > 1e-6]
    for it in (mk, mk.tack):
        for sh in it.shakes():
            film.shake(*sh)
    ux, uy = ctx.ulabel(6)
    lift = 0.08 * 2160 / 0.62                                         # the label about 42 % down (as scene.py's turns)
    dxc, dyc = ctx.B_CX - ux, ctx.B_CY - uy                           # lean a little toward the quilt's centre (where we go)
    n_ = math.hypot(dxc, dyc); dxc, dyc = dxc / n_, dyc / n_
    c0 = (ux + 180 * dxc, uy + 180 * dyc + lift)
    film.cam(e106 + 0.55, c0[0] - 60 * dxc, c0[1] - 60 * dyc, 0.62, 0.0)
    film.focus(e106 + 0.55, ux, uy, 3600, 0.28)
    z0 = 0.63
    t_go = e106 + 1.10
    film.cam(t_go, c0[0], c0[1], z0, 0.0)
    film.focus(t_go, ux, uy, 3600, 0.26)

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
    # the hold: a slow push-in about the quilt's centre (END_AT stays put; the quilt's right edge stays left of 56 %)
    z2 = z1 * 1.012
    ex_, ey_ = ctx.END_AT
    l_, t_, r_, b_ = ctx.BOARD
    assert ex_ + (r_ - ctx.B_CX) * z2 / kit.FW < 0.56
    film.cam(film.duration, ctx.B_CX + (0.5 - ex_) * kit.FW / z2, ctx.B_CY + (0.5 - ey_) * 2160.0 / z2, z2, 0.0)
    film.focus(film.duration, ctx.B_CX, ctx.B_CY, 60000, 0.02)

    # ---------------------------------------------------------------- lines 107-108 over the whole quilt
    t_math, t_life = W(107, "math"), W(107, "life")
    t_num = W(108, "numbers")
    assert t_math > t_end
    board = ctx.board
    film.add(ThreadRun(board, 0.0, board.cum[-1], t_math - 0.05, 2.4, size=950))
    pad_ = 300
    zw, zh = ZONE_W + 2 * pad_, ZONE_H + 2 * pad_
    st = ctx.st
    homes = [(*st(1, 1), zw, zh)]                                     # 1B: the two households on one street
    film.add(BlockGlow(homes, t_life - 0.03, t_out=t_num, width=160))
    checks = [(*st(6, 0), zw, zh), (*st(6, 4), zw, zh)]               # 6A the ratio, 6E the five questions
    film.add(BlockGlow(checks, t_num - 0.03, width=160))
    for (x_, y_, w_, h_) in homes + checks:                           # the right 40 % stays plain floorboards
        assert ex_ + (x_ + w_ / 2 + 500 - ctx.B_CX) * z2 / kit.FW < 0.57, x_
    for (px_, py_) in board.path:
        assert ex_ + (px_ + 1500 - ctx.B_CX) * z2 / kit.FW < 0.57

    # after the last word: a closing line under the quilt, readable on a phone (about 28 px caps at 1080p)
    t_close = E(ctx.FINALE[1]) + 0.25
    res = doc.res()
    size_ = 28.0 / (0.7 * 0.5 * z2)                                   # world px for a 28 px cap height at 1080p
    x_l = l_ + 700
    y1 = ctx.B_CY + (0.655 - ey_) * 2160.0 / z2                       # baselines at 65.5 % and 71 % of the height
    y2 = ctx.B_CY + (0.712 - ey_) * 2160.0 / z2
    s1, s2 = "AN EXAMPLE, NOT ADVICE", "YOUR CITY, YOUR STAY, YOUR NUMBERS"
    film.add(Txt(s1, x_l, y1, size_, t_close, rgb=CREAM, align="left", track=0.06, z=96))
    film.add(Txt(s2, x_l, y2, size_, t_close + 0.2, rgb=IT.ACCENT, align="left", track=0.06, z=96))
    for s_ in (s1, s2):
        x_r = x_l + kit.text_width(res, s_, size_, "cond", 0.06)
        assert ex_ + (x_r - ctx.B_CX) * z2 / kit.FW < 0.57, (x_r - ctx.B_CX) * z2 / kit.FW + ex_
    assert ey_ + (b_ - ctx.B_CY) * z2 / 2160 < 0.60 < ey_ + (y1 - size_ * 0.72 - ctx.B_CY) * z2 / 2160
    ctx.t_close = t_close

    _sound(film, ctx, t_go, t_land, t_math, t_life, t_num, t_close)


def _sound(film, ctx, t_go, t_land, t_math, t_life, t_num, t_close):
    """The whole film's effects, restrained and of the quilt: the items' own cues re-voiced (make_sfx.py) as a soft thread
    pull (stitches sewn, a thread drawn), button clicks (buttons sewn on; one click for one), a scissor snip (money cut
    out: buttons going missing, patches cut), a thimble tap (the payoffs embroidered), a pin tap (a pin stuck in), the
    click of a dial, a soft felt pop (a label or a house lit); camera whooshes are soft cloth swishes; texture sounds at
    half gain while the narrator speaks. The voice always wins (make_sfx.py's guard turns down anything still under a
    word). Builds the final cue list itself (film.sfx) and turns the automatic cues off, so render.py --cues writes it."""
    L, E, W = ctx.L, ctx.E, ctx.W
    speech = [(L(i) - 0.12, E(i)) for i in range(1, 109)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    cues = [dict(c) for c in film.all_cues()]                         # the items' own cues + whooshes, as the engine sees them
    # which item made each cue (to re-voice by kind of thing)
    pins = {round(it.t_in, 3) for it in film.items if isinstance(it, IT.Pin)}
    dials = {round(it.turn_t, 3) for it in film.items if isinstance(it, IT.Dial)}
    # button fills: missing / gone styles are money cut out (a snip); a fill that only lays out chalk rings is silent
    snips, clicks = set(), set()
    for it in film.items:
        if isinstance(it, IT.ButtonGrid):
            for (tf, lo, hi, style, dur) in it.fills:
                if tf <= 0.05:
                    continue
                (snips if style in ("missing", "gone", "lost") else clicks if style != "ghost" else set()).add(round(tf, 3))
        if isinstance(it, IT.ButtonDrop):
            clicks.add(round(it.t_in, 3))
        if isinstance(it, IT.PatchDoor):
            for (tc, lo, hi, style, dur) in it.cuts:
                if style == "hole":
                    snips.add(round(tc, 3))
    out = []
    for c in cues:
        k, t = c["type"], round(c["t"], 3)
        if k in ("tick", "ticks"):
            if t in dials:
                c["type"], c["gain"] = "dial", 0.3
            elif t in snips or any(abs(t - s) < 0.12 for s in snips):
                c["type"], c["gain"] = "snip", 0.32
            elif t in clicks or any(abs(t - s) < 0.12 for s in clicks):
                c["type"], c["gain"] = ("buttons" if k == "ticks" else "button"), 0.3
            else:
                continue                                              # chalk rings laid out: silent
        elif k == "pop":
            if t in pins:
                c["type"], c["gain"] = "pin", 0.3
            else:
                c["type"], c["gain"] = "felt", min(c["gain"], 0.34)
        elif k == "pencil":
            if t in snips:                                            # a patch cut out of a door (4A): scissors
                c["type"], c["gain"] = "snip", 0.32
            else:
                c["type"], c["gain"] = "thread", min(c["gain"], 0.3)
        elif k == "slide":
            c["type"], c["gain"] = "cloth", min(c["gain"], 0.26)
        elif k == "stamp":
            c["type"], c["gain"] = "thimble", min(c["gain"], 0.42)
        elif k == "whoosh":                                           # a camera glide: a soft cloth swish
            c["type"] = "swish"
            c["gain"] = min(c["gain"], 0.16 if any(on_words(t + d) for d in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5)) else 0.3)
        elif k in ("snip", "marker"):
            c["type"], c["gain"] = ("snip" if k == "snip" else "thread"), min(c["gain"], 0.3)
        else:
            c["gain"] = min(c["gain"], 0.3)
        out.append(c)
    # restrained: never two hits within 0.18 s (the later one goes), at most one felt pop per 0.35 s
    out.sort(key=lambda c: c["t"])
    kept, last = [], {}
    for c in out:
        k = c["type"]
        gap = 0.35 if k == "felt" else 0.18
        if k in last and c["t"] - last[k] < gap:
            continue
        last[k] = c["t"]
        kept.append(c)
    out = kept
    # the finale: a thread drawn through as the camera lifts off, a soft riser into the whole quilt, a shimmer as the light
    # runs the thread, felt pops as the blocks glow, a last thimble tap as the closing line appears
    out.append({"type": "thread", "t": round(t_go, 3), "gain": 0.3})
    out.append({"type": "riser", "t": round(t_go - 0.05, 3), "gain": 0.16, "dur": round(t_land - t_go + 0.05, 3)})
    out.append({"type": "shimmer", "t": round(t_math, 3), "gain": 0.12})
    for t in (t_life, t_num):
        out.append({"type": "felt", "t": round(t - 0.03, 3), "gain": 0.22})
    out.append({"type": "thimble", "t": round(t_close, 3), "gain": 0.2})
    # the voice always wins: no cloth slide under a word (a low texture in the voice's own band); other texture sounds at
    # half gain while the narrator speaks (hits keep theirs)
    out = [c for c in out if not (c["type"] == "cloth" and any(on_words(c["t"] + d) for d in (0.0, 0.15, 0.3, 0.45)))]
    for c in out:
        if c["type"] in ("thread", "cloth", "buttons", "swish", "snip") and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.5, 3)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
