"""Finale  (the turn onto U6 after line 81, the lift-off, lines 82-83, then the end-screen hold to the last frame at 7:26.3).

Chapter 6 ends on station 6F (not copyable) at E(81) - 0.15 with its rani-pink arrow pointing left along the pipe. From
there (LAYOUT's finale; the method of L025-L031):
    the turn      the camera follows the pipe left to U6, where the payoff is stamped at ctx.t_final = E(81) + 0.1
                  (VI · WHAT TO COPY / COPY: KNOW THE CHAIN, EARN TRUST / NOT: THE LICENCE ERA, DEBT, CONTROL), held
                  E + 0.55 .. E + 1.10 (zoom 0.62-0.63, leaning toward the counter's centre)
    the lift-off  from E + 1.10 to L(82) - 0.45 (inside line 81's 3.6 s gap): ONE zoom about a fixed point (log zoom,
                  smoothstep) out to the WHOLE COUNTER at ctx.Z_END, its centre at ctx.END_AT (30 % across, 37 % down: it
                  spans 6-54 % across); every station's small type fades as it begins (from far away it would be specks;
                  the U tickets' payoffs too; the J numerals stay): the whole chain reads as one picture, the 16,799-swatch
                  field top left, the yarn, suiting and shirting rows, the polyester-steel-pipe row, the pipe rows to the cap
    the end screen from L(82) - 0.4 (meta.json end_screen.start) NOTHING enters the right 40 % of the frame (the plain dark
                  shop floor): YouTube puts its end-screen elements there
    line 82       "It began with a table and a chair, at ₹150 a month.": on "table" 1A's desk card returns as a small
                  rani-pink plate over station 1A, where the film began (the table-and-chair pictogram and ₹150; a soft
                  halo round it)
    line 83       "Anyone can start there. Knowing the chain, and earning trust, is the part worth copying.": on "chain" a
                  soft pink halo at the pipe's end (the far end of the chain: crude), on "trust" round the shareholder
                  ladder on the counter below row 6 (the small backers' trust, 58,000 to 50,72,457)
    from L(82) + 0.1  the closing rows under the counter, about 28 px caps at 1080p, left of 54 %: F.DISCLAIMER on two rows
                  (FOR EDUCATION ONLY · NOT FINANCIAL ADVICE / NOT AFFILIATED WITH RELIANCE INDUSTRIES), not words of line 83
    the hold      to the end: a slow 1.2 % push-in about the counter's centre; fade-out 0.6 s (scene.py)
CARE: no eulogy, no tribute, no "in memory", no portrait cue, no sentimental swell or silence: the finale is about the idea
(a table and a chair -> knowing the chain and earning trust), not the man. The sound of the whole film lives at the end of
this file (_sound).
"""
import json
import math
import pathlib

import kit
from kit import Txt

import items as IT
from items import EndPlate, Halo

LIGHT = (240, 228, 204)
LIGHT2 = (200, 188, 168)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    e81 = E(ctx.LINES[6][1])
    t_land = L(ctx.FINALE[0]) - 0.45                                  # the whole counter is reached here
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
    t_h0 = e81 + 0.55
    film.cam(t_h0, c0[0] - 60 * dxc, c0[1] - 60 * dyc, 0.62, 0.0)
    film.focus(t_h0, ux, uy, 3600, 0.25)
    z0 = 0.63
    t_go = e81 + 1.10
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

    # every station's small type fades as the camera lifts off (from far away it would be 1-3 px specks): the counter keeps
    # the stations' drawings (pages' grey rows, tickets, swatches, figures, the rod, the ledger), the J numerals; the U
    # tickets' payoffs are type and go too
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
    assert nfade > 200, nfade

    # ---------------------------------------------------------------- lines 82-83 over the whole counter
    t_table, t_chain, t_trust = W(82, "table"), W(83, "chain"), W(83, "trust")
    assert t_table > t_end
    res = doc.res()
    cap_disp = lambda px: px / (0.56 * 0.5 * z2)                     # noqa: E731  world size for a cap height in px
    cap_cond = lambda px: px / (0.62 * 0.5 * z2)                     # noqa: E731
    ax, ay = ctx.st(1, 0)                                             # station 1A: where the film began
    psz = cap_disp(30.0)
    ph = psz * 1.25
    pw = ph * 1.25 + kit.text_width(res, F.END_PLATE_S, psz, "display", 0.01) + ph * 0.45
    film.add(Halo(ax, ay, pw, ph, t_table - 0.12, width=560, dur=0.6, t_down=t_table + 1.8, rest=0.45, strength=0.55))
    film.add(EndPlate(ax, ay, pw, ph, t_table - 0.1, F.END_PLATE_S, psz, dur=0.45))
    cap_x, cap_y = ctx.ulabel(6)[0] - 2400, ctx.row_y(6)              # the pipe's end cap (past U6)
    film.add(Halo(cap_x, cap_y, 1500, 2300, t_chain - 0.05, width=520, dur=0.7, t_down=t_chain + 2.0, rest=0.5,
                  strength=0.6))
    lx, ly = ctx.ladder_xy                                            # the shareholder ladder on the counter (6, line 69)
    film.add(Halo(lx, ly, 3700, 1500, t_trust - 0.05, width=520, dur=0.7, t_down=t_trust + 1.8, rest=0.5, strength=0.6))
    # from the landing: the closing rows under the counter (F.DISCLAIMER on two rows), about 28 px caps at 1080p
    t_close = L(ctx.FINALE[0]) + 0.1
    size_ = cap_cond(28.0)
    x_l = wx(0.075)
    y1, y2 = wy(0.655), wy(0.705)
    film.add(Txt(F.CLOSE_ROWS[0], x_l, y1, size_, t_close, rgb=LIGHT, align="left", track=0.06, z=96))
    film.add(Txt(F.CLOSE_ROWS[1], x_l, y2, size_, t_close + 0.2, rgb=LIGHT2, align="left", track=0.06, z=96))
    for s_ in F.CLOSE_ROWS:
        x_r = x_l + kit.text_width(res, s_, size_, "cond", 0.06)
        assert sx(x_r) < 0.54 and sx(x_r, z1) < 0.54, sx(x_r)
    # the right 40 % stays the plain shop floor: the counter, the plate, the halos and the closing rows are left of 56 %
    assert sx(r_) < 0.56 and sx(r_, z1) < 0.56 and sx(l_) > 0.04
    for (x_, w_) in ((ax, pw + 2 * 560 * 3), (cap_x, 1500 + 2 * 520 * 3), (lx, 3700 + 2 * 520 * 3)):
        assert sx(x_ + w_ / 2) < 0.56 and sx(x_ - w_ / 2) > 0.04, (x_, sx(x_ + w_ / 2))
    assert sy(b_, z1) < 0.64 and 0.705 < 0.74
    ctx.t_close = t_close
    ctx.finale_times = dict(t_go=t_go, t_land=t_land, t_table=t_table, t_chain=t_chain, t_trust=t_trust, t_close=t_close)
    _sound(film, ctx, t_go, t_land)


# ---------------------------------------------------------------- the sound of the counter
# item class -> {its cue kind: (our kind, gain)}; a kind not listed is dropped (None = silent on purpose)
VOICE = {
    "PaintMark": {"stamp": ("stamp", 0.30)}, "Flash": {"stamp": None},           # a U ticket's payoff: a rubber stamp
    "NumeralLit": {"pop": ("tap", 0.13)}, "Ticket": {"pop": ("tap", 0.11)}, "BoltTicket": {"pop": ("tap", 0.13)},
    "HangTicket": {"pop": ("tap", 0.13)}, "ChainStrip": {"pop": ("pop", 0.14)},
    "SpeechPage": {"pencil": ("pencil", 0.13)}, "Clipping": {"pencil": ("paper", 0.14)},
    "FoldSlip": {"slide": ("paper", 0.15)}, "MoneyPlate": {"pop": ("brass", 0.16)}, "SteelPlate": {"stamp": ("punch", 0.15)},
    "GaugeDial": {"tick": ("gauge", 0.18)}, "CrudeDrop": {"pop": ("drop", 0.34)}, "Ledger": {"pen": ("pen", 0.13)},
    "LogRod": {"chalk": ("chalk", 0.12)}, "Stencil": {"spray": ("spray", 0.10)}, "EndPlate": {"plate": ("brass", 0.12)},
    "Tag": {"slide": None}, "Num": {"ticks": None, "impact": None}, "Ping": {"pop": None},
}
TEXTURES = ("refinery", "patter", "air", "riser", "rustle", "pipe")


def _sound(film, ctx, t_go, t_land):
    """The whole film's effects, restrained and of the counter: the items' own cues re-voiced by the item that makes them
    (make_sfx.py synthesises the kinds; a speech page sounds a pencil at its FIRST highlight only; 4B's nameplate stamps
    thinned to two), plus, placed here: a chalk stroke for the drawn rings and the chalk map's routes; a soft patter while
    the 1B swatch field, the 3D crowd and the 6C issue field are laid; the soft riser into 4D's push-in ("So that was the
    answer") and the crude drop on "crude oil" with NOTHING in its 0.9 s pause; brass shears' one snip on 1F's "cut"; a
    refinery's far hum under row 4 from 4C to the 4->5 turn and under row 6; the lift-off's soft air. Camera glides are
    re-voiced by where the camera is: a short cloth rustle over the cloth rows (and the folds), a faint hollow pipe ring
    over the steel and pipe rows. LINE 58: NOTHING (no cue starts in [L(58) - 0.6, E(58) + 0.25], no texture runs into it,
    and the glides into and out of 5C are silent); the glides of 5D / 5E at half gain. Textures at half gain on words; the
    voice always wins (make_sfx.py's guard turns down anything still under a word). Builds the final cue list (film.sfx)
    and turns the automatic cues off, so render.py --cues writes it."""
    import items as IT_
    L, E, W = ctx.L, ctx.E, ctx.W
    n_lines = ctx.FINALE[1]
    speech = [(L(i) - 0.12, E(i)) for i in range(1, n_lines + 1)]

    def on_words(t):
        return any(a_ <= t <= b_ for a_, b_ in speech)

    out = []
    ctx.unvoiced = {}
    seen_pages = set()
    steel_n = 0
    for it in film.items:
        if not it.sfx:
            continue
        name = type(it).__name__
        table = VOICE.get(name, {})
        for kind, t, gain, kw in it.cues():
            if t is None or not (0 <= t <= film.duration):
                continue
            if kind not in table:
                ctx.unvoiced[(name, kind)] = ctx.unvoiced.get((name, kind), 0) + 1
                continue
            v = table[kind]
            if v is None:
                continue
            if name in ("SpeechPage", "Clipping"):                    # a page: one pencil / slide at its first highlight
                if id(it) in seen_pages:
                    continue
                seen_pages.add(id(it))
            if name == "SteelPlate":                                  # 4B's stamps thinned to two (the first and the last)
                steel_n += 1
                if steel_n not in (1, 4):
                    continue
            out.append({"type": v[0], "t": round(t, 3), "gain": v[1]})
    # chalk: the drawn rings and loops (dur >= 0.3) and the chalk map's routes
    for it in film.items:
        if isinstance(it, (IT_.Ring, IT_.Loop)) and getattr(it, "chalk", False) and it.dur >= 0.3 and it.t_in > 0.2:
            out.append({"type": "chalk", "t": round(it.t_in, 3), "gain": 0.10})
        if isinstance(it, IT_.ChalkMap):
            for r in getattr(it, "routes", []):
                out.append({"type": "chalk", "t": round(r[2], 3), "gain": 0.11})
    # a soft patter while a field is laid: 1B's 16,799 swatches, 3D's crowd, 6C's issue field
    t_sc, t_16 = W(5, "same scale"), W(5, "sixteen thousand")
    out.append({"type": "patter", "t": round(t_sc + 0.15, 3), "gain": 0.12, "dur": round(t_16 - t_sc - 0.2, 3)})
    for it in film.items:
        if isinstance(it, (IT_.PaperCrowd, IT_.IssueField)):
            out.append({"type": "patter", "t": round(it.t0, 3), "gain": 0.11, "dur": round(max(0.4, it.t1 - it.t0), 3)})
    # 4D: the soft riser into the push-in on "So that was the answer"; the drop is CrudeDrop's own cue (above)
    t_ans = W(49, "So that was")
    out.append({"type": "riser", "t": round(t_ans + 0.25, 3), "gain": 0.16, "dur": 0.8})
    drop_t = next(c["t"] for c in out if c["type"] == "drop")
    # brass shears' single snip on 1F's "cut" (placed just after the word)
    out.append({"type": "snip", "t": round(W(17, "cut") + 0.2, 3), "gain": 0.14})
    # the refinery's far hum: row 4 from 4C to the 4->5 turn, and row 6 (very quiet; NOT under row 5)
    a1, b1 = L(46) - 0.6, E(54) + 1.6
    out.append({"type": "refinery", "t": round(a1, 3), "gain": 0.09, "dur": round(b1 - a1, 3)})
    a2, b2 = L(64) - 0.4, ctx.t_final + 0.9
    out.append({"type": "refinery", "t": round(a2, 3), "gain": 0.09, "dur": round(b2 - a2, 3)})

    # camera glides: the engine's fast-move detector, re-voiced by the material under the camera
    film.sfx = []
    whoosh = [c for c in film.all_cues() if c["type"] == "whoosh"] if film.auto_whoosh else []
    a58, b58 = L(58) - 1.2, E(58) + 1.0
    for c in whoosh:
        t = c["t"]
        if t_go - 0.3 < t < t_land + 0.5:
            continue                                                  # the lift-off has its own sound
        if a58 < t < b58:
            continue                                                  # line 58: the glides into and out of 5C are silent
        if abs(t - (t_ans + 0.3)) < 0.6:
            continue                                                  # 4D's push-in: the riser, no whoosh
        x, y, z = film.camera(t + 0.2)[:3]
        row = int(round(y / 2900.0)) + 1
        on_row = abs(y - (row - 1) * 2900.0) < 900
        mat = IT_.material(row, x) if (on_row and 1 <= row <= 6) else "cloth"
        kind = "rustle" if mat in ("yarn", "suiting", "shirting", "poly", "cloth") else "pipe"
        quiet = not any(on_words(t + d) for d in (0.0, 0.15, 0.3, 0.45, 0.6))
        g = 0.13 if quiet else 0.08
        if E(58) + 1.0 < t < L(63):                                   # 5D / 5E: soft
            g *= 0.5
        out.append({"type": kind, "t": round(t, 3), "gain": g})

    # restrained: never two of a kind within 0.25 s (taps 0.6 s, glides 1.0 s), never two hits within 0.12 s
    hits_first = ("stamp", "drop", "brass", "snip", "punch", "gauge")
    out.sort(key=lambda c: (c["t"], 0 if c["type"] in hits_first else 1))
    kept, last, last_any = [], {}, -9.0
    for c in out:
        k = c["type"]
        gap = 0.6 if k in ("tap", "chalk") else 0.45 if k == "pop" else 1.0 if k in ("rustle", "pipe") else 0.25
        if k in last and c["t"] - last[k] < gap:
            continue
        if k not in TEXTURES and c["t"] - last_any < 0.12:
            continue
        last[k] = c["t"]
        if k not in TEXTURES:
            last_any = c["t"]
        kept.append(c)
    out = kept
    out.append({"type": "air", "t": round(t_go - 0.05, 3), "gain": 0.10, "dur": round(t_land - t_go + 0.2, 3)})
    # no small tick on a line's first word (it can turn a consonant into another)
    starts = [L(i) for i in range(1, n_lines + 1)]
    out = [c for c in out if not (c["type"] in ("tap", "pencil", "pen", "chalk", "pop")
                                  and any(s0_ - 0.06 < c["t"] < s0_ + 0.42 for s0_ in starts))]
    # line 49: nothing after the drop through its 0.9 s pause (the refinery's far hum runs on under it, unchanged)
    e49 = E(49) + 0.9
    out = [c for c in out if not (drop_t + 0.05 < c["t"] < e49 and c["type"] != "refinery")]
    # LINE 58 (the care rules): NOTHING - no cue starts in its span or the half second around it, no texture runs into it
    a58c, b58c = L(58) - 0.6, E(58) + 0.25
    out = [c for c in out if not (a58c < c["t"] < b58c)]
    for c in out:
        if c["t"] < a58c and c["t"] + c.get("dur", 0.0) + 0.7 > a58c:
            raise AssertionError(f"a texture runs into line 58: {c}")
    # the hero sounds are nudged into the nearest gap between words (at most 0.1 s earlier or 0.45 s later)
    wl = json.loads((pathlib.Path(__file__).resolve().parents[1] / "audio" / "words.json").read_text())["lines"]
    spans = sorted((a_, max(b_, a_ + 0.08)) for ws in wl.values() for a_, b_ in ws)

    def free(t0, d):
        return not any(a_ < t0 + d and t0 < b_ for a_, b_ in spans if a_ < t0 + d + 1 and b_ > t0 - 1)
    for c in out:
        d = {"stamp": 0.2, "brass": 0.18, "snip": 0.12, "punch": 0.15}.get(c["type"])
        if d is None or free(c["t"], d):
            continue
        for dt in [k * 0.02 for k in range(1, 23)] + [-k * 0.02 for k in range(1, 6)]:
            if free(c["t"] + dt, d) and not (a58c < c["t"] + dt < b58c):
                c["t"] = round(c["t"] + dt, 3)
                break
    # textures and soft touches never sit under a word at full gain (hits keep theirs; make_sfx.py guards the rest)
    for c in out:
        if c["type"] in ("rustle", "pipe", "patter", "pencil", "pen", "chalk", "paper", "spray", "pop") \
                and on_words(c["t"] + 0.1):
            c["gain"] = round(c["gain"] * 0.6, 3)
    out = [c for c in out if 0 <= c["t"] <= film.duration]
    film.sfx = sorted(out, key=lambda c: c["t"])
    film.auto_cues = film.auto_whoosh = False
    ctx.drop_t = drop_t
