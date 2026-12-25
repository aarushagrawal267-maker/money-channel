"""Finale  (the turn onto U6 after line 114, the lift-off, lines 115-116, then the end-screen hold to the last frame at 8:01.2).

Chapter 6 ends on lot 6F (the whole lot, both lessons) at E(114) − 0.15 with its arrow pointing left along the road. From there:
    the turn      as in every turn: the camera follows the road left to U6, whose payoff is laser-engraved at E(114) + 0.30
                  (VI · STEADY, NOT SAFE / RENT −9% WHEN SALES FELL 14% / ONLY AS STRONG AS ITS TENANTS), held E + 0.55 .. 1.10
    the lift-off  from E + 1.10 to L(115) − 0.45: ONE zoom about a fixed point (log zoom, smoothstep) up to the WHOLE MODEL
                  at ctx.Z_END, its centre at ctx.END_AT (30.5 % across, 37 % down; it spans about 6.5-54.5 % across): every
                  row visited, the road lit teal from the highway to U6
    the end screen from L(115) − 0.4 (meta.json end_screen.start) NOTHING enters the right 40 % of the frame
    line 115      "So, burger company or landlord? Honestly, both.": on "burger" lot 1A (the hook: the rent tower beside the
                  royalties, the question) glows; on "both" a glow of teal light runs the whole route, J1 -> U6, and leaves it
                  lit brighter
    line 116      "The burgers make the sales. And the sales pay the rent.": on "sales" lot 5E (one restaurant's $1,534 a day)
                  glows; on "rent" 1A's glow pulses
    after it      (E(116) + 0.25) a closing line under the model, about 28 px caps at 1080p, left of 57 %:
                  FOR EDUCATION ONLY · NOT INVESTMENT ADVICE / NOT AFFILIATED WITH MCDONALD'S (F.NOT_ADVICE, two lines)
    the hold      to the end: a slow push-in about the model's centre (its right edge stays left of 56 %); fade-out 0.6 s
Sound for the whole film lives at the end of this file (_sound): the items' own cues re-voiced for the site model
(make_sfx.py: wooden clacks, card and foam slides, pencil scratches, a laser engraver's hiss, a model crane's winch, a till's
dot-matrix chatter, a line-marking roll, a ticket punch, a toy car's roll, soft pops).
"""
import json
import math
import pathlib

import kit
from kit import Txt

import items as IT
from items import ZONE_H, ZONE_W, LotGlow, RouteRun

LIGHT = (226, 228, 226)
LIGHT2 = (160, 166, 170)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e114 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole model is reached here
    t_end = L(ctx.FINALE[0]) - 0.4                                    # the end screen starts (meta.json end_screen.start)
    meta = json.loads((pathlib.Path(__file__).resolve().parents[1] / "meta.json").read_text())
    assert abs(meta["end_screen"]["start"] - t_end) < 0.01, (meta["end_screen"]["start"], t_end)

    # ---------------------------------------------------------------- the turn onto U6 (laser-engraved as in every turn)
    mk = ctx.marks[6]
    old = mk.t_in
    mk.t_in = mk.tack.t_in = e114 + 0.30                              # scene.py planted it at t_final; the shakes move too
    film.shakes = [s for s in film.shakes if abs(s[0] - (old + 0.03)) > 1e-6 and abs(s[0] - (old + 0.04)) > 1e-6
                   and abs(s[0] - old) > 1e-6]
    for it in (mk, mk.tack):
        for sh in it.shakes():
            film.shake(*sh)
    ux, uy = ctx.ulabel(6)
    lift = 0.08 * 2160 / 0.62                                         # the plate about 42 % down (as scene.py's turns)
    dxc, dyc = ctx.B_CX - ux, ctx.B_CY - uy                           # lean a little toward the model's centre (where we go)
    n_ = math.hypot(dxc, dyc); dxc, dyc = dxc / n_, dyc / n_
    c0 = (ux + 180 * dxc, uy + 180 * dyc + lift)
    film.cam(e114 + 0.55, c0[0] - 60 * dxc, c0[1] - 60 * dyc, 0.62, 0.0)
    film.focus(e114 + 0.55, ux, uy, 3600, 0.28)
    z0 = 0.63
    t_go = e114 + 1.10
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
    # the hold: a slow push-in about the model's centre (END_AT stays put; the model's right edge stays left of 56 %)
    z2 = z1 * 1.012
    ex_, ey_ = ctx.END_AT
    l_, t_, r_, b_ = ctx.BOARD
    assert ex_ + (r_ - ctx.B_CX) * z2 / kit.FW < 0.56
    film.cam(film.duration, ctx.B_CX + (0.5 - ex_) * kit.FW / z2, ctx.B_CY + (0.5 - ey_) * 2160.0 / z2, z2, 0.0)
    film.focus(film.duration, ctx.B_CX, ctx.B_CY, 60000, 0.02)

    # every lot's type fades while the camera lifts off (from far away it would be 1-3 px specks, never meant to be read):
    # the model keeps its blocks, photos, car parks and towers, the lit route and the plates
    t_fade = t_go + 0.25
    for it in film.items:
        if it is ctx.board or it.t_in > t_go:
            continue
        if isinstance(it, (kit.Txt, kit.Num, kit.Tag)) or hasattr(it, "texts_for_check"):
            if it.t_out is None or it.t_out > t_fade:
                it.t_out = t_fade

    # ---------------------------------------------------------------- lines 115-116 over the whole model
    t_burger, t_both = W(115, "burger"), W(115, "both")
    t_sales, t_rent = W(116, "sales"), W(116, "rent")
    assert t_burger > t_end
    board = ctx.board
    s_end = board.project(ux, uy + IT.ROAD_DY)                        # the route as far as U6's road
    film.add(RouteRun(board, 0.0, s_end, t_both - 0.05, 2.4, size=950))
    pad_ = 300
    zw, zh = ZONE_W + 2 * pad_, ZONE_H + 2 * pad_
    st = ctx.st
    hook = [(*st(1, 0), zw, zh)]                                      # 1A: the rent tower beside the royalties, the question
    film.add(LotGlow(hook, t_burger - 0.03, width=170, pulse_t=t_rent - 0.03))
    day = [(*st(5, 4), zw, zh)]                                       # 5E: one restaurant's $1,534 a day
    film.add(LotGlow(day, t_sales - 0.03, width=170))
    for (x_, y_, w_, h_) in hook + day:                               # the right 40 % stays the plain worktable
        assert ex_ + (x_ + w_ / 2 + 500 - ctx.B_CX) * z2 / kit.FW < 0.57, x_
    for (px_, py_) in board.path:
        assert ex_ + (px_ + 1500 - ctx.B_CX) * z2 / kit.FW < 0.57

    # after the last word: a closing line under the model, readable on a phone (about 28 px caps at 1080p)
    t_close = E(ctx.FINALE[1]) + 0.25
    res = doc.res()
    size_ = 28.0 / (0.7 * 0.5 * z2)                                   # world px for a 28 px cap height at 1080p
    x_l = l_ + 700
    y1 = ctx.B_CY + (0.645 - ey_) * 2160.0 / z2                       # baselines at 64.5 % and 70 % of the height
    y2 = ctx.B_CY + (0.700 - ey_) * 2160.0 / z2
    parts = F.NOT_ADVICE.split(" · ")
    s1, s2 = " · ".join(parts[:2]), parts[2]
    film.add(Txt(s1, x_l, y1, size_, t_close, rgb=LIGHT, align="left", track=0.06, z=96))
    film.add(Txt(s2, x_l, y2, size_, t_close + 0.2, rgb=LIGHT2, align="left", track=0.06, z=96))
    for s_ in (s1, s2):
        x_r = x_l + kit.text_width(res, s_, size_, "cond", 0.06)
        assert ex_ + (x_r - ctx.B_CX) * z2 / kit.FW < 0.57, (x_r - ctx.B_CX) * z2 / kit.FW + ex_
    assert ey_ + (b_ - ctx.B_CY) * z2 / 2160 < 0.60 < ey_ + (y1 - size_ * 0.72 - ctx.B_CY) * z2 / 2160
    ctx.t_close = t_close

    _sound(film, ctx, t_go, t_land, t_burger, t_both, t_sales, t_rent, t_close)


# ---------------------------------------------------------------- the sound of the site model
# item class -> {its cue kind: (our kind, gain)}; anything not listed keeps a soft pop or is dropped (None)
VOICE = {
    "LabelMark": {"stamp": ("laser", 0.40)}, "Flash": {"stamp": None},              # one engraving: the plate's laser
    "LabelLit": {"pop": ("pop", 0.22)},
    "BlockTower": {"ticks": ("clacks", 0.30)}, "BlockWall": {"ticks": ("clacks", 0.30)},
    "BlockField": {"ticks": ("clacks", 0.30)}, "SortBlocks": {"ticks": ("clacks", 0.28)},
    "ShopGrid": {"ticks": ("clacks", 0.24)}, "FigureRow": {"ticks": ("clacks", 0.22)},
    "DropBar": {"slide": ("lift", 0.30)}, "Squeeze": {"ticks": ("thud", 0.30)},
    "CostStack": {"slide": ("winch", 0.30)},
    "Receipt": {"ticks": ("till", 0.28)},
    "CarPark": {"slide": ("liner", 0.28), "ticks": ("liner", 0.20)},
    "PunchTicket": {"pop": ("punch", 0.36)},
    "YearRoad": {"slide": ("toycar", 0.30), "pop": ("pop", 0.22)},
    "Ticket": {"pop": ("card", 0.26)},
    "Parcel": {"slide": ("card", 0.22)}, "ScaleRule": {"slide": ("card", 0.22)}, "StackBar": {"slide": ("card", 0.22)},
    "Column": {"slide": ("card", 0.22), "pop": ("pop", 0.22)}, "SaleColumn": {"slide": ("card", 0.24), "pop": ("pop", 0.22)},
    "Disc": {"slide": ("card", 0.24)}, "CostSlabs": {"slide": ("card", 0.22)}, "GroundPlate": {"slide": ("card", 0.22)},
    "Tag": {"slide": ("card", 0.18)}, "MonthBars": {"ticks": ("clacks", 0.20)},
    "YearPlanner": {"slide": ("card", 0.2), "ticks": ("clacks", 0.2), "pop": ("pop", 0.22)},
    "CutBar": {"pencil": ("laser", 0.22), "slide": ("card", 0.22)},
    "PaperTable": {"marker": ("marker", 0.20)}, "Marker": {"marker": ("marker", 0.20)},
    "FilingPage": {"marker": ("marker", 0.22)}, "QuoteCard": {"marker": ("marker", 0.20), "pop": ("card", 0.26)},
    "ParcelGrid": {"ticks": ("clacks", 0.24), "pencil": ("pencil", 0.22)},
    "Rule": {"pencil": ("pencil", 0.22)}, "Arrow": {"pencil": ("pencil", 0.20)}, "Bracket": {"pencil": ("pencil", 0.22)},
    "Check": {"pencil": ("pencil", 0.2)}, "StruckIcon": {"pencil": ("pencil", 0.22)}, "LotPlan": {"pencil": ("pencil", 0.22)},
    "Ping": {"pop": ("pop", 0.22)}, "Chip": {"pop": ("pop", 0.24)}, "LessonTab": {"pop": ("pop", 0.24)},
    "Balance": {"pop": ("clack", 0.30)}, "Magnifier": {"pop": ("pop", 0.22)}, "CostTray": {"pop": ("clack", 0.24)},
    "Num": {"ticks": ("clacks", 0.24), "impact": None},
}


def _sound(film, ctx, t_go, t_land, t_burger, t_both, t_sales, t_rent, t_close):
    """The whole film's effects, restrained and of the site model: the items' own cues re-voiced by the item that makes them
    (make_sfx.py synthesises the kinds); camera glides are a soft rubber-tyre roll (the van); texture sounds at half gain
    while the narrator speaks. The voice always wins (make_sfx.py's guard turns down anything still under a word). Builds
    the final cue list itself (film.sfx) and turns the automatic cues off, so render.py --cues writes it."""
    L, E = ctx.L, ctx.E
    speech = [(L(i) - 0.12, E(i)) for i in range(1, 117)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    out = []
    for it in film.items:
        if not it.sfx:
            continue
        name = type(it).__name__
        table = VOICE.get(name, {})
        for kind, t, gain, kw in it.cues():
            if not (0 <= t <= film.duration):
                continue
            if name == "BlockTower" and abs(getattr(it, "fill_t", -9) - it.t_in) < 0.05:
                continue                                              # laid out already standing: silent
            if kind not in table:
                if kind in ("pop", "tick"):
                    out.append({"type": "pop", "t": round(t, 3), "gain": 0.2})
                continue
            v = table[kind]
            if v is None:
                continue
            out.append({"type": v[0], "t": round(t, 3), "gain": v[1]})
    # camera glides: the engine's fast-move detector, re-voiced as the van's soft roll
    film.sfx = []
    whoosh = [c for c in film.all_cues() if c["type"] == "whoosh"] if film.auto_whoosh else []
    for c in whoosh:
        t = c["t"]
        quiet = not any(on_words(t + d) for d in (0.0, 0.15, 0.3, 0.45, 0.6))
        out.append({"type": "roll", "t": round(t, 3), "gain": 0.20 if quiet else 0.12})
    # restrained: never two of a kind within 0.25 s (pops 0.6 s, highlighter strokes 0.5 s, rolls 1.0 s), and never two
    # hits of any kind within 0.12 s (the first one stays)
    out.sort(key=lambda c: c["t"])
    kept, last, last_any = [], {}, -9.0
    for c in out:
        k = c["type"]
        gap = 0.6 if k == "pop" else 0.5 if k == "marker" else 1.0 if k == "roll" else 0.25
        if k in last and c["t"] - last[k] < gap:
            continue
        if k != "roll" and c["t"] - last_any < 0.12:
            continue
        last[k] = c["t"]
        if k != "roll":
            last_any = c["t"]
        kept.append(c)
    out = kept
    # the finale: a riser under the lift-off, a soft glint run as the light runs the route, pops as the lots glow, a last
    # soft tap as the closing line appears
    out.append({"type": "riser", "t": round(t_go - 0.05, 3), "gain": 0.14, "dur": round(t_land - t_go + 0.05, 3)})
    out.append({"type": "glint", "t": round(t_both, 3), "gain": 0.12})
    for t in (t_burger, t_sales):
        out.append({"type": "pop", "t": round(t - 0.03, 3), "gain": 0.20})
    out.append({"type": "clack", "t": round(t_close, 3), "gain": 0.16})
    # the voice always wins: card slides and rolls never sit under a word at full gain; texture sounds at half gain while
    # the narrator speaks (hits keep theirs)
    for c in out:
        if c["type"] in ("card", "roll", "liner", "till", "winch", "toycar", "marker", "pencil", "clacks") and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.5, 3)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
