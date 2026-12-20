"""Finale  (lines 109-110, 7:26.2-7:36.6, then the hold to the last frame at 7:42.0).  The whole film on the table.

Chapter 6 ends ON reel 6's tape note (THE $50M ASKING PRICE, planted at E(108) + 0.1 = ctx.t_final by scene.py) with the
end screen's fixed point ctx.P_END (right of every drawn thing) at 60 % across (`ctx.end_at`), zoom 0.30. From there:
    line 109    the camera holds (a slight push about P_END): half a disc on the leader beside the note on "fifty" ($50M,
                ch1 A's unit: ONE DISC = $100M); a second strip of tape on the table below on "revenue": AT 2025 REVENUE /
                $45.2B ÷ 8,760 HOURS / ≈ $5.2M AN HOUR; on "ten hours" the note's accent row pencils on: ≈ EVERY 9.7 HOURS
    pull-back   from E(109): ONE zoom about P_END (P_END stays at 60 % across in every key; 14 keys, smoothstep in log zoom)
                to the whole board from 5.6 % to 60 % across: nothing ever enters the right 40 % (the end screen)
    the notes   the six editor's notes are re-set bigger during the pull-back (`ReTape`, anchored at their outer end, two
                rows that read from far away), zig-zag top to bottom: THE $50M NO / THE MISTAKE CAME LATER · LATE FEES /
                16.1% OF REVENUE · TWO VERSIONS / ONE ANSWER: NO · THE FIGHT BACK / $400M–$450M GIVEN UP · THE MISTAKE /
                IT BLINKED · THE $50M ASKING PRICE / ≈ EVERY 9.7 HOURS
    line 110    "The no is the famous part": reel 1's note swells; "Pulling back was the costly one": a cerise ring round
                reel 5's note (THE MISTAKE / IT BLINKED) and it swells
    hold        to the end: a 1.2 % push about P_END; film.fade_out = 0.6 (scene.py)
Sound for the whole film lives at the end of this file (the one boom, the turns' reel ticks, the softened whooshes and
stamps, the cues for items that are silent on purpose, the riser under the last pull-back).
"""
import math

import kit
from engine import PenMark, Stamp

from items import INK, PAPER_INK, BigToken, ReTape, TapeNote
from kit import Txt


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    at, PX = ctx.end_at, ctx.end_px
    px, py = ctx.P_END
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    # ---------------------------------------------------------------- line 109: the price against one hour of 2025 revenue
    t_fin, z1, fy1 = ctx.end_cam
    t_fifty, t_rev, t_ten = W(109, "fifty"), W(109, "revenue"), W(109, "ten")
    n6 = ctx.notes[6]
    n6.accent_t = t_ten - 0.05                                      # the figure pencils on on "ten hours" (not before)
    n6.sizes = (0.155, 0.27, 0.27)                                  # its kicker >= 20 px in the end frame
    hx = n6.x + n6.w / 2 + 650                                      # the leader right of the note (the tail ends at 30500)
    add = ctx.add
    add(BigToken(hx, py - 100, 950, t_fifty - 0.02, kind="disc", frac=F.OFFER_TOK, t_ghost=t_fifty - 0.3, sweep=0.35))
    add(Txt(F.OFFER_S, hx, py + 800, 300, t_fifty + 0.05, rgb=INK, track=0.03))
    assert hx + 475 < 30500 - 40 and hx - 475 > n6.x + n6.w / 2 + 20
    mx, my, mw, mh = n6.x - 100, py + 2450, 3600, 1300                # the table below the tail
    add(TapeNote(mx, my, mw, mh, t_rev - 0.1, kicker="AT 2025 REVENUE", line=F.FINALE_MATH, accent=F.PER_HOUR_S,
                 accent_rgb=PAPER_INK, rot=-1.2, sizes=(0.17, 0.30, 0.30)))
    film.cue("impact", t_ten - 0.03, 0.3)
    fw1, fh1 = kit.FW / z1, 2160 / z1
    left1, top1 = px - PX * fw1, py - fy1 * fh1
    assert (my + mh / 2 + 60 - top1) / fh1 < 0.72 and (mx - mw / 2 - left1) / fw1 > 0.05, ((my + mh / 2 - top1) / fh1, (mx - mw / 2 - left1) / fw1)
    # the hold: a slight push about P_END
    t_go = E(109) + 0.08                                            # 452.81
    z_hold = z1 * 1.02
    film.cam(L(109) + 0.4, *at(z1 * 1.011, fy1), z1 * 1.011, 0.0)
    film.focus(L(109) + 0.4, ctx.XZR + 900, py + 1000, 5200, 0.08)
    film.cam(t_go, *at(z_hold, fy1), z_hold, 0.0)
    film.focus(t_go, ctx.XZR + 900, py + 1000, 5200, 0.08)

    # ---------------------------------------------------------------- the final frame
    bl = ctx.BOARD[0] + 500                                         # the table's title starts here (the left-most type)
    title_top = ctx.head_items[0].y - 0.72 * 1150                    # the table's title: its baseline minus its cap height
    left_pct, top_pct = 0.056, 0.17
    zf = (PX - left_pct) * kit.FW / (px - bl)                       # the board from 5.6 % to 60 % across
    fyf = top_pct + (py - title_top) * zf / 2160
    fw, fh = kit.FW / zf, 2160 / zf
    left_f, top_f = px - PX * fw, py - fyf * fh
    bottom = my + mh / 2 + 200                                      # the math tape is the lowest thing
    assert (bottom - top_f) / fh < 0.70, (bottom - top_f) / fh       # the board stays above the caption band
    ctx.final_frame = (left_f, top_f, fw, fh, zf)

    # ---------------------------------------------------------------- camera: ONE zoom about P_END
    t_arr = t_go + 1.75
    steps = 14
    z0 = z_hold
    for k in range(1, steps + 1):
        u = k / steps
        e = u * u * (3 - 2 * u)
        z = math.exp(math.log(z0) + (math.log(zf) - math.log(z0)) * e)
        fy_ = fy1 + (fyf - fy1) * e
        t = t_go + (t_arr - t_go) * u
        film.cam(t, *at(z, fy_), z, 0.0)
        cxf, cyf = (ctx.BOARD[0] + px) / 2, (title_top + bottom) / 2
        film.focus(t, (ctx.XZR + 900) * (1 - e) + cxf * e, (py + 1000) * (1 - e) + cyf * e, 5200 + (px - ctx.BOARD[0]) * 0.9 * e,
                   0.08 - 0.05 * e)
    z_end = zf * 1.012
    film.cam(film.duration, *at(z_end, fyf), z_end, 0.0)
    film.focus(film.duration, (ctx.BOARD[0] + px) / 2, (title_top + bottom) / 2, (px - ctx.BOARD[0]) * 0.9, 0.03)

    # ---------------------------------------------------------------- the six notes re-set bigger (they read from far away)
    t_fam, t_cost = W(110, "famous"), W(110, "costly")
    H1 = 3400.0
    ks = (0.35, 0.40)                                               # rows about 21 / 24 px cap height in the last frame
    ctx.big_notes = {}
    order = (6, 5, 4, 3, 2, 1)                                      # the nearest first (the camera starts at reel 6)
    for j, ch in enumerate(order):
        src = ctx.notes[ch]
        line, acc = F.PAYOFF_BIG[ch]
        wmax = max(tw(line, ks[0] * H1, 0.04), tw(acc, ks[1] * H1, 0.04))
        W1 = wmax / 0.88 + 300
        anchor = "left" if src.x < 0 else "right"
        pulses = []
        if ch == 1:
            pulses = [(max(t_fam, t_arr - 0.1), 0.07, 0.6)]
        if ch == 5:
            pulses = [(t_cost - 0.05, 0.08, 0.6)]
        rt = ReTape(src, W1, H1, t_go + 0.15 + 0.09 * j, line=line, accent=acc, anchor=anchor, dur=1.3, ks=ks, pulses=pulses, z=96)
        film.items[film.items.index(src)] = rt
        ctx.big_notes[ch] = rt
        x1, y1 = rt.target()
        assert x1 + W1 / 2 < px - 0.01 * fw, (ch, x1 + W1 / 2, px)  # left of P_END (the end screen)
    # the costly one: a cerise ring round reel 5's note (sized for the final frame)
    r5 = ctx.big_notes[5]
    x5, y5 = r5.target()
    film.add(PenMark("ellipse", x5, y5, r5.w * 1.12, H1 * 1.45, t_in=t_cost + 0.02, dur=0.5, width=0.0055 * fh, seed=91,
                     rgb=ctx.ACCENT, z=97))
    film.cue("impact", t_cost + 0.02, 0.3)

    # ---------------------------------------------------------------- sound for the whole film
    _sound(film, ctx, t_go)


def _sound(film, ctx, t_go):
    """Hand-placed cues: the ONE boom, the reels running round their loops in the turns, items that are silent on
    purpose, the riser under the last pull-back; the camera's whooshes on the narrator's words and the rubber stamps
    softened. Restrained: the items' own cues already mark most hits."""
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    # ONE boom: chapter 5 F's ring on "real" ("That was the real mistake"), the film's turn; an impact under it
    film.cue("boom", W(86, "real") + 0.02, 0.5)
    film.cue("impact", W(86, "real") + 0.02, 0.3)
    # the turns: the reel runs round its loop (soft projector ticks under the swoop)
    for ch in range(1, 6):
        a_ = E(ctx.LINES[ch][1])
        film.cue("ticks", a_ + 0.85, 0.16)
    # silent on purpose until now: ch4 B's sticker flips (ZERO LATE FEES), ch5 D's shop windows go dark (soft ticks)
    film.cue("whoosh", W(53, "dropped") - 0.08, 0.22)
    t_went, t_652 = W(75, "went"), W(76, "six")
    span = t_652 - 0.25 - t_went
    for k in range(0, 26, 3):
        film.cue("tick", t_went + span * k / 25, 0.16)
    # ch6 B: the costs use the quarter's discs up, a tick on each row's word
    for w_ in ("shows", "marketing", "technology", "admin"):
        film.cue("tick", W(92, w_), 0.22)
    # the camera's own whooshes: on the narrator's words re-placed at the same time, softer (<= 0.36); in the pauses
    # (the turns, the gaps between lines) at most 0.55 (an automatic whoosh within 0.15 s of a placed one is dropped)
    speech = [(L(i) - 0.15, E(i)) for i in range(1, 111)]
    placed = {(c["type"], round(c["t"], 2)) for c in film.sfx}
    for c in film.all_cues():
        if c["type"] == "whoosh" and ("whoosh", round(c["t"], 2)) not in placed:
            on_words = any(a_ <= c["t"] + 0.2 <= b_ for a_, b_ in speech)
            film.cue("whoosh", c["t"], min(c["gain"], 0.36 if on_words else 0.55))
    # rubber stamps cue themselves at full gain: softer, under the voice (also the ones wrapped in a Shift / Grow)
    for it in film.items:
        it = getattr(it, "child", it)
        if isinstance(it, Stamp) and it.sfx and 0 < it.t_in < film.duration:
            film.cue("stamp", it.t_in, 0.6)
    # the last pull-back over the whole film
    film.cue("riser", t_go - 0.2, 0.2, dur=1.6)
    # the voice always wins: the texture sounds (pencil, slide, reel ticks, whoosh, marker) at half gain while the narrator
    # speaks (stamps, claps, pops and impacts keep their gain: they are the hits on the words)
    for c in film.all_cues():
        if c["type"] in ("pencil", "slide", "ticks", "whoosh", "marker") and any(a_ <= c["t"] + 0.1 <= b_ for a_, b_ in speech):
            own = [h for h in film.sfx if h["type"] == c["type"] and abs(h["t"] - c["t"]) < 1e-3]
            if own:
                for h in own:
                    h["gain"] = round(h["gain"] * 0.5, 3)
            else:
                film.cue(c["type"], c["t"], round(c["gain"] * 0.5, 3), **{k: v for k, v in c.items() if k not in ("type", "t", "gain")})
