"""Chapter 6  THE HONEST CATCH  (lines 75-89).  Lane 6, the bottom lane; the camera runs RIGHT -> LEFT along it (in from
the FINISH side). The last chapter: the four catches of an index fund (stations A-D, each under a white warning sign
numbered 1-4), then the four principles (E-F, on one white card that travels with the camera from E to F).

Stations (ctx.st(6, k), k in visiting order = right to left):
    A k=0  lines 75-76  CATCH 1  BUYS EVERYTHING: the list again (THE S&P 500); every row is ticked green on "everything";
                        three white price tags ($$$) hang off rows on "including", one swells on "overpriced" (TOO
                        EXPENSIVE?); BARGAIN? is struck on "bargain" (NOT ASKED); a green tick lands on that tag on
                        "buys" (BOUGHT ANYWAY); the photo P06 (the NYSE facade)
    B k=1  lines 77-79  CATCH 2  TOP-HEAVY: one bar = the whole S&P 500 cut into 60 slices by size (illustration); the
                        first ten are exactly 40.7 % of the bar (to scale) and lift white on "top-heavy"; 40.7% lands
                        on "forty-one" (TOP 10 COMPANIES, YEAR-END 2025, A RECORD); under it a ruler on the same scale:
                        a dashed band at 18-23 % (1990-2015) against the 40.7 % mark
    C k=2  lines 80-81  CATCH 3  THE FULL CRASH: a green bar (an S&P 500 index fund) with the green pacer on top; on
                        "minus" its top 37 % (to scale) breaks away into a dashed outline and the pacer falls with it;
                        2008 / YEAR 1 OF THE BET, -37% on "thirty-seven"; an empty dashed ring: NO ONE STEPS IN
    D k=3  lines 82-84  CATCH 4  NEVER AHEAD: a photo-finish strip: the pacer stops a hair short of the line (THE MARKET),
                        the gap is hatched: MARKET RETURN - 0.05% FEE; a grid of funds x years (illustration): some
                        cells light white (ahead that year), two rows stay white every year and are ringed (WINNERS
                        EXIST); a curtain slides over the grid on "spotting": IN ADVANCE?
    E k=4  lines 85-87  WHICH FUND? is struck on "Not"; the PRINCIPLES card (four numbered empty rows) gets its title on
                        "Principles"; row 1 COSTS lights with the fee bars on one scale (0.64% hatched, 0.05% green) and a
                        $1 coin whose COMPOUNDING arrow is struck on "stops"; row 2 DIVERSIFY with the slice bar again
                        (~500 companies, TOP 10: 40.7%, ringed)
    F k=5  lines 88-89  the card slides along with the camera; row 3 LONG TERM: TRAILED THE S&P 500, 79% (2025) and 92.6%
                        (20 years) as bars on one scale; row 4 BORING IS SMART: the green pacer runs at AN EVEN PACE, then
                        LOW COSTS + TIME and ch3's green illustration line ($100,000 to $750,626 over 30 years, 0.05% fee)
Every number comes from ctx.F (facts.py). Keys stay in [L(75) - 0.3, E(89) + 0.1]; the finale pulls back from there.
"""
import math

import numpy as np

import kit
from kit import Coins, Num, Tag, Txt
from engine import PenMark, Print, ease_in_out

from items import (GREEN_INK, PAPER_INK, Arc, Arrow, Block, Caution, DropBar, Hatch, ListSheet, PhotoFinish, PlanCard, PriceTag, Rule,
                   Runner, Shift, SliceBar, Trail, YearGrid)


def _rot(cx, cy, dx, dy, deg):
    th = math.radians(deg)
    return cx + dx * math.cos(th) - dy * math.sin(th), cy + dx * math.sin(th) + dy * math.cos(th)


def _weights(top10_share, n_rest=50):
    """Slice weights for the S&P 500 bar: ten big slices that sum to exactly the top-10 share, then n_rest smaller ones
    (made-up sizes, decreasing) for the rest. Only the top-10 TOTAL is a fact."""
    top = [7.5, 6.6, 5.8, 4.8, 4.0, 3.4, 2.9, 2.2, 1.9, 1.6]
    assert abs(sum(top) - top10_share * 100) < 1e-9
    rest = [1.55 * 0.975 ** i for i in range(n_rest)]
    k = (100 - top10_share * 100) / sum(rest)
    w = top + [v * k for v in rest]
    assert abs(sum(w[:10]) / sum(w) - top10_share) < 1e-9
    return w


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note
    GREEN, WHITE = ctx.GREEN, ctx.WHITE
    SW, SH = ctx.SW, ctx.SH
    GREY = S.mute
    res = doc.res()
    Z = ctx.fit(SW, SH)
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    def Land(x, y, size, value, t, **k):
        """A figure that lands at once on its word: no roll (start = value), so no frame ever shows a passing number."""
        return Num(x, y, size, value, t, dur=0.01, start=value, **k)

    def catch(x, y, n, title, t_sign, t_title):
        """The station's warning sign (numbered) and its title, top left."""
        add(Caution(x - 1630, y - 630, 220, n, t_sign, sfx=False))           # it lands during the move (the whoosh is enough)
        add(Txt(title, x - 1480, y - 572, 150, t_title, align="left", track=0.05))

    weights = _weights(F.TOP10_2025)

    # ================================================================ A  catch 1: it buys everything: lines 75-76
    ax, ay = ctx.st(6, 0)
    t_ev, t_incl, t_over = W(75, "everything"), W(75, "including"), W(75, "overpriced")
    t_asks, t_barg, t_buys = W(76, "asks"), W(76, "bargain"), W(76, "buys")
    catch(ax, ay, 1, "BUYS EVERYTHING", L(75) - 0.6, W(75, "buys") - 0.1)
    lsx, lsy, lsw, lsh, lrot = ax - 1000, ay + 150, 1050, 1200, -1.0
    sheet = add(ListSheet(lsx, lsy, lsw, lsh, L(75) - 0.7, header="THE S&P 500", rows=36, cols=2, t_rows=L(75) - 0.45, rows_dur=0.6,
                          tick_t=t_ev - 0.05, tick_dur=0.8, rot=lrot))
    tags = []
    for j, (k, rot_, sw_) in enumerate(((20, -5.0, None), (26, 3.0, (t_over - 0.1, 1.6)), (32, -2.0, None))):
        ry = sheet.row_y(k) - lsy
        anchor = _rot(lsx, lsy, lsw / 2 - 22, ry, lrot)
        hx, hy = anchor[0] + 170, anchor[1] + 40
        tags.append(add(PriceTag(anchor, hx, hy, 300, 150, t_incl - 0.1 + 0.14 * j, text="$$$", rot=rot_, swell=sw_, sfx=(j == 1))))
    big = tags[1]
    phx, phy, phw = ax + 1180, ay - 300, 1000
    ph = add(Print("P06", phx, phy, phw, rot=1.2, t_in=L(75) - 0.65, pin=False, border=0.02))
    phh = ph.size_from(doc.meta)[1]
    note("NYSE, NEW YORK (PHOTO)", phx, phy + phh / 2 + 110, L(75) - 0.3)
    bgx = ax + 760
    add(Txt("BARGAIN?", bgx, ay + 330, 190, t_asks - 0.05, track=0.05))
    add(PenMark("strike", bgx, ay + 262, tw("BARGAIN?", 190, 0.05) + 60, 40, t_in=t_barg + 0.05, dur=0.3, width=16, seed=7, rgb=WHITE))
    add(Txt("NOT ASKED", bgx, ay + 450, 105, t_barg + 0.25, rgb=GREY, track=0.08))
    # it just buys it: a green tick on the swollen tag (green ink on paper), BOUGHT ANYWAY
    kx, ky = big.x + 300, big.y + 10
    for k, (p0, p1) in enumerate((((kx - 95, ky - 5), (kx - 25, ky + 70)), ((kx - 25, ky + 70), (kx + 120, ky - 110)))):
        add(Rule(p0, p1, t_buys - 0.05 + 0.12 * k, dur=0.14, width=30, rgb=GREEN_INK, z=45, sfx=(k == 0)))
    add(Txt("BOUGHT ANYWAY", bgx, ay + 640, 130, t_buys + 0.1, rgb=GREEN, track=0.06))
    note("THE LIST AND ITS PRICE TAGS: ILLUSTRATION", ax + 1750, ay + 755, L(75) - 0.3, align="right")
    frame(L(75) + 0.5, ax + 120, ay, SW, SH, rot=0.3, light=(lsx + 200, ay), radius=2500)
    frame(t_ev + 0.6, ax + 60, ay + 10, SW, SH, zoom=Z * 1.02, rot=0.2, light=(lsx + 100, ay + 100), radius=2400)
    frame(t_over + 0.25, ax + 20, ay + 20, SW, SH, zoom=Z * 1.04, rot=0.1, light=(big.x + 200, big.y), radius=2300)
    frame(L(76) + 0.35, ax + 80, ay + 30, SW, SH, zoom=Z * 1.04, rot=0.0, light=(bgx, ay + 300), radius=2300)
    frame(t_buys + 0.25, ax + 40, ay + 30, SW, SH, zoom=Z * 1.06, rot=-0.1, light=(big.x + 400, ay + 400), radius=2300)
    frame(E(76) - 0.2, ax + 20, ay + 40, SW, SH, zoom=Z * 1.065, rot=-0.2, light=(ax, ay + 300), radius=2500)

    # ================================================================ B  catch 2: top-heavy (40.7 % vs 18-23 %): lines 77-79
    bx, by = ctx.st(6, 1)
    t_sl, t_th = W(77, "slices"), W(77, "top-heavy")
    t_ten, t_41, t_pct, t_end = W(78, "ten"), W(78, "forty"), W(78, "percent"), W(78, "end")
    t_90s, t_10s, t_18, t_23 = W(79, "nineties"), W(79, "tens"), W(79, "eighteen"), W(79, "twenty-three")
    catch(bx, by, 2, "TOP-HEAVY", L(77) - 0.6, t_th - 0.05)
    x0, bw_, yb, bh = bx - 1650, 3300, by - 60, 240
    add(Block(x0, yb - bh / 2, x0 + bw_, yb + bh / 2, L(77) - 0.6, dur=0.4, dash=(34, 24), width=8, rgb=GREY, radius=10,
              t_out=t_sl + 0.6))                                            # the whole index waits as a dashed outline
    add(SliceBar(x0, yb, bw_, bh, weights, t_sl - 0.1, dur=0.9, t_hi=t_th - 0.05, k_hi=10, gap=8, slots=True,
                 rgb=(98, 132, 190), accent=WHITE))
    add(Txt("ONE BAR = THE WHOLE S&P 500", x0 + bw_, yb - bh / 2 - 60, 95, L(77) - 0.5, rgb=GREY, align="right", track=0.06))
    add(Txt("BIGGER COMPANY, BIGGER SLICE", x0 + bw_, yb + bh / 2 + 95, 90, W(77, "bigger", nth=1), rgb=GREY, align="right", track=0.06,
            t_out=t_ten - 0.2))
    xt = x0 + bw_ * F.TOP10_2025                                          # the top-10 edge, to scale
    ytop = yb - bh / 2 - bh * 0.28                                         # the lifted slices' top
    for (pa, pb) in (((x0, ytop - 40), (xt - 8, ytop - 40)), ((x0, ytop - 40), (x0, ytop - 5)), ((xt - 8, ytop - 40), (xt - 8, ytop - 5))):
        add(Rule(pa, pb, t_ten - 0.1, dur=0.3, width=10, rgb=WHITE))
    xc = (x0 + xt) / 2
    add(Land(xc, ytop - 90, 270, F.TOP10_2025 * 100, t_41, decimals=1, suffix="%", hit=0.3, spin_from=t_ten - 0.2))
    nx = xt + 60
    add(Txt("TOP 10 COMPANIES", nx, ytop - 230, 105, t_ten + 0.15, align="left", track=0.05))
    add(Txt(F.TOP10_LABEL, nx, ytop - 135, 90, t_end, rgb=GREY, align="left", track=0.08))
    add(Tag("A RECORD", nx + tw(F.TOP10_LABEL, 90, 0.08) + 50, ytop - 205, 85, t_pct + 0.1, rgb=WHITE, align="left"))
    add(Txt("THE REST", x0 + bw_, yb + bh / 2 + 95, 90, t_ten + 0.5, rgb=GREY, align="right", track=0.08))
    # line 79: a ruler on the same scale; 1990-2015 sat in an 18-23 % band, 2025 at 40.7 %
    yr_ = by + 330
    add(Rule((x0, yr_), (x0 + bw_, yr_), L(79) - 0.5, dur=0.6, width=8, rgb=GREY))
    for p, lab in ((0, "0%"), (0.5, "50%"), (1.0, "100%")):
        add(Rule((x0 + bw_ * p, yr_ - 30), (x0 + bw_ * p, yr_ + 30), L(79) - 0.4, dur=0.2, width=8, rgb=GREY))
        add(Txt(lab, x0 + bw_ * p, yr_ + 125, 84, L(79) - 0.35, rgb=GREY, track=0.04))
    add(Rule((xt - 4, yb + bh / 2 + 10), (xt - 4, yr_), L(79) - 0.2, dur=0.45, width=8, rgb=WHITE, dash=(24, 18)))
    add(Txt(str(F.TOP10_YEARS[1] + 10), xt + 30, yr_ - 50, 90, L(79) - 0.1, align="left", track=0.06))    # 2025
    assert F.TOP10_YEARS[1] + 10 == 2025
    b0, b1 = x0 + bw_ * F.TOP10_RANGE[0], x0 + bw_ * F.TOP10_RANGE[1]
    add(Block(b0, yr_ - 95, b1, yr_ + 95, t_18 - 0.1, dur=0.35, rgb=(98, 132, 190), glow=False, radius=6, alpha=0.75))
    add(Block(b0, yr_ - 95, b1, yr_ + 95, t_18 - 0.1, dur=0.35, dash=(22, 16), width=8, rgb=WHITE, radius=6))
    add(Txt(f"{F.TOP10_YEARS[0]}–{F.TOP10_YEARS[1]}", (b0 + b1) / 2, yr_ - 125, 100, t_10s - 0.1, track=0.06))
    add(Land((b0 + b1) / 2, yr_ + 300, 190, 0, t_23, fmt=lambda v: F.TOP10_RANGE_LABEL, rgb=WHITE, hit=0.25, max_w=700,
             spin_from=t_18 - 0.1))
    note(f"{F.SRC_RBC}  ·  TOP-10 SHARE TO SCALE, SLICE SIZES ILLUSTRATIVE", bx, by + 760, L(77) - 0.4, max_w=3500)
    frame(L(77) + 0.45, bx - 80, by, SW, SH, rot=0.2, light=(bx - 300, yb), radius=2600)
    frame(t_th + 0.3, bx - 150, by - 10, SW, SH, zoom=Z * 1.03, rot=0.1, light=(xc, yb), radius=2300)
    frame(t_41 + 0.3, bx - 120, by - 20, SW, SH, zoom=Z * 1.05, rot=0.0, light=(xc + 200, ytop - 100), radius=2200)
    frame(L(79) + 0.4, bx - 60, by + 40, SW, SH, zoom=Z * 1.04, rot=-0.1, light=(xt, yr_), radius=2400)
    frame(t_23 + 0.3, bx - 120, by + 50, SW, SH, zoom=Z * 1.05, rot=-0.2, light=((b0 + xt) / 2, yr_), radius=2300)
    frame(E(79) - 0.2, bx - 140, by + 50, SW, SH, zoom=Z * 1.055, rot=-0.3, light=((b0 + xt) / 2, yr_ - 100), radius=2500)

    # ================================================================ C  catch 3: the full crash (-37 % in 2008): lines 80-81
    cx, cy = ctx.st(6, 2)
    t_cr, t_bets, t_first, t_minus, t37 = W(80, "crashes"), W(80, "bet's"), W(80, "first"), W(80, "minus"), W(80, "thirty")
    t_mgr, t_steps, t_prot = W(81, "manager"), W(81, "steps"), W(81, "protect")
    catch(cx, cy, 3, "THE FULL CRASH", L(80) - 0.6, t_cr - 0.05)
    dbx, base, dbw, dbh = cx - 380, cy + 560, 500, 1100
    assert F.BET_INDEX_2008 == -37.0
    bar = add(DropBar(dbx, base, dbw, dbh, L(80) - 0.7, frac=-F.BET_INDEX_2008 / 100, t_drop=t_minus - 0.05, dur=t37 - t_minus, rider=80))
    add(Rule((dbx - 520, base), (dbx + 520, base), L(80) - 0.75, dur=0.4, width=10, rgb=GREY))
    add(Txt("AN S&P 500", dbx - dbw / 2 - 60, cy + 320, 100, L(80) - 0.5, rgb=GREEN, align="right", track=0.05))
    add(Txt("INDEX FUND", dbx - dbw / 2 - 60, cy + 430, 100, L(80) - 0.45, rgb=GREEN, align="right", track=0.05))
    rx = dbx + dbw / 2 + 90
    add(Txt(str(F.BET_START), rx, cy - 560, 150, t_first - 0.05, align="left", track=0.05))
    add(Tag("YEAR 1 OF THE BET", rx, cy - 480, 90, t_bets - 0.05, rgb=WHITE, align="left"))
    add(Land(rx, cy - 110, 330, F.BET_INDEX_2008, t37, fmt=lambda v: f"−{abs(v):.0f}%", align="left", hit=0.35, spin_from=t_first))
    add(Txt("THE WHOLE DROP", rx, cy + 10, 100, t37 + 0.3, rgb=GREY, align="left", track=0.08))
    film.shake(t37 + 0.02, 12, 0.35)
    # line 81: nobody steps in: an empty, dashed place where a manager would be
    mx, my = cx + 1150, cy - 330
    add(Arc(mx, my, 150, -90, 360, t_mgr - 0.15, dur=0.45, width=12, rgb=WHITE, dash=(26, 20)))
    film.cue("pencil", t_mgr - 0.15, 0.35, dur=0.45)
    add(Txt("?", mx, my + 75, 210, t_mgr + 0.05, rgb=GREY, track=0.0))
    add(Txt("NO ONE STEPS IN", mx, cy + 0, 150, t_steps - 0.1, track=0.05, max_w=1250))
    add(Txt("THE FUND HOLDS ITS LIST, UP OR DOWN", mx, cy + 115, 88, t_prot - 0.05, rgb=GREY, track=0.06, max_w=1250))
    note(f"S&P 500 INDEX FUND, {F.BET_START}  ·  {F.SRC_BET}  ·  DROP TO SCALE", cx + 1750, cy + 660, L(80) - 0.4, align="right")
    note(F.DISCLAIMER, cx, cy + 760, L(80) - 0.4, max_w=3500)
    frame(L(80) + 0.45, cx - 120, cy, SW, SH, rot=0.3, light=(dbx, cy - 200), radius=2400)
    frame(t_first + 0.1, cx - 170, cy + 10, SW, SH, zoom=Z * 1.03, rot=0.2, light=(dbx + 300, cy - 400), radius=2200)
    frame(t37 + 0.3, cx - 200, cy + 20, SW, SH, zoom=Z * 1.06, rot=0.1, light=(rx + 200, cy - 250), radius=2100)
    frame(L(81) + 0.3, cx - 20, cy + 10, SW, SH, zoom=Z * 1.04, rot=0.0, light=(mx - 200, cy - 200), radius=2500)
    frame(E(81) - 0.15, cx + 20, cy + 20, SW, SH, zoom=Z * 1.05, rot=-0.1, light=(mx, cy - 150), radius=2400)

    # ================================================================ D  catch 4: never ahead; winners exist, in advance?: 82-84
    dx, dy = ctx.st(6, 3)
    t_ix, t_never, t_mkt, t_ret, t_min, t_fee = (W(82, "index"), W(82, "never"), W(82, "market"), W(82, "return"), W(82, "minus"),
                                                 W(82, "fee"))
    t_beat, t_few, t_yrs = W(83, "beat"), W(83, "few"), W(83, "years")
    t_spot, t_bef, t_aft = W(84, "spotting"), W(84, "before"), W(84, "after")
    catch(dx, dy, 4, "NEVER AHEAD", L(82) - 0.6, t_never - 0.05)
    pfx, pfy, pfw, pfh = dx - 850, dy + 70, 1700, 800
    pf = add(PhotoFinish(pfx, pfy, pfw, pfh, L(82) - 0.6, t_ix - 0.1, t_mkt, line=0.74, r=85, gap=95, t_gap=t_fee - 0.15))
    lx_ = pf.line_x()
    add(Tag("THE MARKET", lx_, pfy - pfh / 2 - 135, 90, t_mkt - 0.1, rgb=WHITE))
    add(Txt("THE INDEX FUND", pfx - pfw / 2 + 40, pfy - pfh / 2 - 40, 88, L(82) - 0.4, rgb=GREEN, align="left", track=0.06))
    lab_y = pfy + pfh / 2 + 120
    add(Txt("MARKET RETURN", pfx - pfw / 2, lab_y, 115, t_ret - 0.05, align="left", track=0.05))
    mx_ = pfx - pfw / 2 + tw("MARKET RETURN", 115, 0.05) + 40
    assert round(F.FEE_INDEX * 100, 2) == 0.05
    add(Txt(f"− {F.FEE_INDEX * 100:.2f}% FEE", mx_, lab_y, 115, t_min, rgb=GREEN, align="left", track=0.05))
    note("0.05%: ICI, 2025 AVERAGE  ·  GAP NOT TO SCALE", pfx - pfw / 2, lab_y + 95, t_fee - 0.1, align="left", max_w=1750)
    # lines 83-84: funds x years (an illustration): some ahead some years, two ahead every year; then the curtain
    gx, gy, rows, cols, cell, gap = dx + 950, dy + 60, 6, 5, 118, 28
    rng = np.random.default_rng(23)
    streak = (1, 4)
    wins = []
    pool = [(r, c) for r in range(rows) for c in range(cols) if r not in streak]
    for j, i in enumerate(rng.permutation(len(pool))[:8]):
        wins.append(pool[i] + (t_beat - 0.15 + 0.07 * j,))
    for r in streak:
        for c in range(cols):
            wins.append((r, c, t_few - 0.1 + 0.06 * c + 0.03 * r))
    grid = add(YearGrid(gx, gy, rows, cols, cell, gap, L(83) - 0.5, wins=wins, streaks=[(r, t_yrs - 0.05 + 0.1 * j) for j, r in enumerate(streak)],
                        curtain=(t_spot - 0.1, 0.6)))
    for c in range(cols):
        add(Txt(str(c + 1), grid.cell_xy(0, c)[0], gy - grid.H / 2 - 60, 84, L(83) - 0.45, rgb=GREY, track=0.0))
    add(Txt("YEAR", gx - grid.W / 2 - 50, gy - grid.H / 2 - 60, 84, L(83) - 0.45, rgb=GREY, align="right", track=0.08))
    add(Txt("WINNERS EXIST", gx, gy - grid.H / 2 - 185, 140, t_yrs + 0.05, track=0.05))
    add(Tag("IN ADVANCE?", gx + 70, gy - 110, 115, t_bef - 0.05, rgb=WHITE))
    add(Txt("EASY IN", gx + 70, gy + 150, 105, t_aft, rgb=WHITE, track=0.06, z=75))
    add(Txt("HINDSIGHT", gx + 70, gy + 260, 105, t_aft + 0.08, rgb=WHITE, track=0.06, z=75))
    note("ONE ROW = ONE FUND  ·  ILLUSTRATION", gx, gy + grid.H / 2 + 100, L(83) - 0.4, max_w=1500)
    note("WHITE = AHEAD OF THE INDEX THAT YEAR", gx, gy + grid.H / 2 + 195, L(83) - 0.3, max_w=1500)
    frame(L(82) + 0.45, dx - 120, dy, SW, SH, rot=0.2, light=(pfx, pfy), radius=2400)
    frame(t_mkt + 0.25, dx - 170, dy + 10, SW, SH, zoom=Z * 1.04, rot=0.1, light=(lx_ - 200, pfy), radius=2100)
    frame(t_fee + 0.2, dx - 150, dy + 30, SW, SH, zoom=Z * 1.05, rot=0.0, light=(pfx, lab_y - 100), radius=2200)
    frame(L(83) + 0.4, dx + 100, dy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(gx, gy), radius=2300)
    frame(t_yrs + 0.3, dx + 150, dy, SW, SH, zoom=Z * 1.05, rot=-0.2, light=(gx, gy - 100), radius=2200)
    frame(t_bef + 0.3, dx + 130, dy + 10, SW, SH, zoom=Z * 1.06, rot=-0.3, light=(gx, gy), radius=2200)
    frame(E(84) - 0.2, dx + 100, dy + 20, SW, SH, zoom=Z * 1.065, rot=-0.3, light=(gx - 300, gy), radius=2500)

    # ================================================================ E  principles 1-2 (the card arrives empty): lines 85-87
    ex, ey = ctx.st(6, 4)
    fx, fy = ctx.st(6, 5)
    t_ev2, t_not, t_buy, t_pr = W(85, "evidence"), W(85, "Not"), W(85, "buy"), W(85, "Principles")
    t_costs, t_dollar, t_fees, t_stops = W(86, "costs"), W(86, "dollar"), W(86, "fees"), W(86, "stops")
    t_div, t_th2, t_less = W(87, "diversify"), W(87, "top-heavy"), W(87, "less")
    t_long, t_four, t_nine = W(88, "long"), W(88, "four"), W(88, "nine")
    t_bor, t_low, t_time, t_heavy = W(89, "boring"), W(89, "Low"), W(89, "time"), W(89, "heavy")
    # the card lies at F; until the move it is drawn shifted to E and slides along with the camera (E -> F)
    cw_, ch_ = 1250, 1400
    card_dx = -1125
    t_mv0, t_mv1 = E(87) - 0.2, L(88) + 0.45                              # = E's last key and F's first key
    card = PlanCard(fx + card_dx, fy - 30, cw_, ch_, L(85) - 0.6, title="PRINCIPLES", t_title=t_pr - 0.05, rot=-0.6, rows=[
        dict(num="1", text="COSTS", t=t_costs - 0.05), dict(num="2", text="DIVERSIFY", t=t_div - 0.05),
        dict(num="3", text="LONG TERM", t=t_long - 0.05), dict(num="4", text="BORING IS SMART", t=t_bor - 0.05)])
    add(Shift(card, a=(ex - fx, 0), b=(0, 0), t0=t_mv0, dur=t_mv1 - t_mv0, ease=ease_in_out))
    # line 85: which fund? no: principles
    wx, wy = ex + 750, ey - 330
    add(Block(wx - 760, wy - 250, wx + 760, wy + 200, L(85) - 0.3, dur=0.35, dash=(30, 22), width=10, rgb=GREY, radius=26, t_out=L(86) - 0.35))
    add(Txt("WHICH FUND?", wx, wy + 40, 190, t_ev2 - 0.1, rgb=GREY, track=0.05, t_out=L(86) - 0.35))
    add(PenMark("strike", wx, wy - 25, tw("WHICH FUND?", 190, 0.05) + 80, 50, t_in=t_not + 0.02, dur=0.3, width=16, seed=3, rgb=WHITE,
                t_out=L(86) - 0.35))
    add(Txt("NO TIPS  ·  NO FUND NAMES", wx, wy + 360, 100, t_buy - 0.1, rgb=GREY, track=0.08, t_out=L(86) - 0.35))
    # line 86: 1 COSTS: the two average fees on one scale, and a dollar that stops compounding
    t86o = L(87) - 0.2
    ev0 = ex - 300                                                        # left edge of the evidence
    add(Txt("FEES A YEAR", ev0, ey - 620, 115, L(86) - 0.1, rgb=GREY, align="left", track=0.07, t_out=t86o))
    add(Txt(F.FEE_LABEL, ev0, ey - 530, 84, L(86) + 0.0, rgb=GREY, align="left", track=0.06, max_w=2050, t_out=t86o))
    kf = 1450 / (F.FEE_ACTIVE * 100)                                      # world px per percentage point
    add(Txt("ACTIVE FUNDS", ev0, ey - 395, 95, t_costs - 0.15, align="left", track=0.06, t_out=t86o))
    add(Hatch(ev0, ey - 365, ev0 + F.FEE_ACTIVE * 100 * kf, ey - 275, t_costs - 0.1, dur=0.45, spacing=30, width=7, t_out=t86o))
    add(Land(ev0 + F.FEE_ACTIVE * 100 * kf + 40, ey - 265, 170, F.FEE_ACTIVE * 100, t_costs + 0.35, decimals=2, suffix="%", align="left",
             hit=0.2, t_out=t86o))
    add(Txt("INDEX FUNDS", ev0, ey - 165, 95, t_costs + 0.1, rgb=GREEN, align="left", track=0.06, t_out=t86o))
    add(Block(ev0, ey - 135, ev0 + F.FEE_INDEX * 100 * kf, ey - 45, t_costs + 0.15, dur=0.3, rgb=GREEN, radius=6, t_out=t86o))
    add(Land(ev0 + F.FEE_INDEX * 100 * kf + 40, ey - 35, 170, F.FEE_INDEX * 100, t_costs + 0.5, decimals=2, suffix="%", align="left",
             rgb=GREEN, hit=0.2, t_out=t86o))
    cnx, cny = ev0 + 110, ey + 420
    add(Coins(cnx, cny, 1, t_dollar - 0.15, r=95, symbol="$", rgb=WHITE, ink=PAPER_INK, t_out=t86o))
    add(Txt("$1 IN FEES", cnx, cny + 200, 95, t_fees - 0.1, rgb=GREY, track=0.06, t_out=t86o))
    add(Arrow((cnx + 140, cny - 30), (cnx + 860, cny - 250), t_dollar + 0.1, dur=0.5, width=12, head=50, rgb=GREEN, dash=(28, 20),
              t_out=t86o))
    cpx, cpy = cnx + 920 + tw("COMPOUNDING", 110, 0.06) / 2, cny - 225
    add(Txt("COMPOUNDING", cpx, cpy, 110, t_dollar + 0.3, rgb=GREEN, track=0.06, t_out=t86o))
    add(PenMark("strike", cpx, cpy - 38, tw("COMPOUNDING", 110, 0.06) + 60, 36, t_in=t_stops + 0.03, dur=0.28, width=14, seed=9, rgb=WHITE,
                t_out=t86o))
    note(F.SRC_ICI_FEES, ex, ey + 765, L(86) - 0.2, max_w=3500, t_out=t86o)
    # line 87: 2 DIVERSIFY: ~500 companies, but the top 10 are 40.7 % (the slice bar again)
    add(Txt("THE S&P 500", ev0, ey - 620, 115, L(87) - 0.05, rgb=GREY, align="left", track=0.07))
    add(Txt("~500 COMPANIES  ·  WEIGHTED BY SIZE", ev0, ey - 530, 84, L(87) + 0.05, rgb=GREY, align="left", track=0.06))
    sx0, sbw, syb, sbh = ev0, 2000, ey - 230, 210
    add(SliceBar(sx0, syb, sbw, sbh, weights, L(87) + 0.0, dur=0.7, t_hi=t_th2 - 0.05, k_hi=10, gap=5, slots=True, rgb=(98, 132, 190),
                 accent=WHITE))
    sxt = sx0 + sbw * F.TOP10_2025
    add(Rule((sx0, syb + sbh / 2 + 50), (sxt - 5, syb + sbh / 2 + 50), t_th2 + 0.1, dur=0.3, width=10, rgb=WHITE))
    add(Txt(f"TOP 10: {F.TOP10_2025 * 100:.1f}%", (sx0 + sxt) / 2, syb + sbh / 2 + 200, 150, t_th2 + 0.15, track=0.04))
    add(Txt(F.TOP10_LABEL, (sx0 + sxt) / 2, syb + sbh / 2 + 295, 84, t_th2 + 0.3, rgb=GREY, track=0.08))
    add(PenMark("ellipse", (sx0 + sxt) / 2, syb - 40, sxt - sx0 + 200, sbh + 150, t_in=t_less - 0.05, dur=0.45, width=12, seed=6,
                rgb=WHITE))
    add(Txt("10 OF ~500 COMPANIES", sxt + 130, syb + sbh / 2 + 200, 110, t_less + 0.2, rgb=WHITE, align="left", track=0.05))
    note(f"{F.SRC_RBC}  ·  SLICE SIZES ILLUSTRATIVE, TOP-10 SHARE TO SCALE", ex, ey + 765, L(87) - 0.1, max_w=3500)
    frame(L(85) + 0.45, ex - 60, ey, SW, SH, rot=0.2, light=(ex + 200, ey - 200), radius=2600)
    frame(t_not + 0.3, ex + 20, ey - 10, SW, SH, zoom=Z * 1.02, rot=0.1, light=(wx, wy), radius=2300)
    frame(t_pr + 0.2, ex - 80, ey, SW, SH, zoom=Z * 1.03, rot=0.0, light=(ex + card_dx, ey - 400), radius=2300)
    frame(L(86) + 0.4, ex - 20, ey, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(ev0 + 700, ey - 250), radius=2500)
    frame(t_dollar + 0.3, ex + 20, ey + 20, SW, SH, zoom=Z * 1.04, rot=-0.2, light=(cnx + 500, cny - 150), radius=2400)
    frame(L(87) + 0.4, ex - 10, ey, SW, SH, zoom=Z * 1.04, rot=-0.1, light=(ev0 + 900, ey - 250), radius=2500)
    frame(t_th2 + 0.3, ex + 30, ey + 10, SW, SH, zoom=Z * 1.05, rot=0.0, light=((sx0 + sxt) / 2, syb), radius=2300)
    frame(t_mv0, ex + 40, ey + 10, SW, SH, zoom=Z * 1.05, rot=0.1, light=(ex, ey), radius=2700)

    # ================================================================ F  principles 3-4: lines 88-89 (the card has slid here)
    ev1 = fx - 300
    t88o = L(89) - 0.15
    add(Txt("TRAILED THE S&P 500", ev1, fy - 620, 115, L(88) - 0.2, rgb=GREY, align="left", track=0.07, t_out=t88o))
    add(Txt("LARGE-CAP US STOCK FUNDS", ev1, fy - 530, 84, L(88) - 0.1, rgb=GREY, align="left", track=0.06, t_out=t88o))
    kb = 1950 / 100.0
    for lab, v, t, yy, dec in (("IN 2025 ALONE", F.LC_UNDER_2025 * 100, t_four, fy - 300, 0), ("OVER 20 YEARS", F.LC_UNDER["20 yrs"], t_nine,
                                                                                                 fy - 20, 1)):
        add(Txt(lab, ev1, yy - 70, 95, L(88) + 0.1 if dec == 0 else t_four + 0.6, rgb=GREY, align="left", track=0.06, t_out=t88o))
        add(Block(ev1, yy - 40, ev1 + 100 * kb, yy + 40, L(88) - 0.1, dur=0.4, dash=(26, 18), width=7, rgb=GREY, radius=8, t_out=t88o))
        add(Block(ev1, yy - 40, ev1 + v * kb, yy + 40, t - 0.3, dur=0.35, rgb=WHITE, radius=8, t_out=t88o))
        add(Land(ev1 + v * kb, yy - 70, 200, v, t, decimals=dec, suffix="%", align="right", hit=0.25, spin_from=L(88) + 0.4 if dec == 0
                 else t_four + 0.6, t_out=t88o))
    add(Txt("100%", ev1 + 100 * kb, fy + 120, 84, L(88) + 0.0, rgb=GREY, align="right", track=0.04, t_out=t88o))
    note(f"S&P DJI SPIVA U.S. SCORECARDS: YEAR-END 2025 (2025) AND MID-YEAR 2026 ({F.L20Y})", fx, fy + 765, L(88) - 0.2, max_w=3500,
         t_out=t88o)
    # line 89: 4 BORING IS SMART: low costs + time (ch3's illustration: $100,000, 7 % a year before fees, the index fee)
    t_smart = W(89, "smart")
    add(Rule((ev1, fy - 300), (fx + 1650, fy - 300), L(89) - 0.1, dur=0.5, width=6, rgb=GREY, dash=(22, 16), t_out=t_low - 0.35))
    add(Runner((ev1 + 80, fy - 300), (fx + 1250, fy - 300), L(89) + 0.1, t_smart + 0.6, r=62, t_in=L(89) - 0.1, t_out=t_low - 0.35))
    add(Txt("AN EVEN PACE", fx + 1650, fy - 160, 95, t_smart - 0.1, rgb=GREY, align="right", track=0.08, t_out=t_low - 0.35))
    add(Txt("LOW COSTS", ev1, fy - 560, 190, t_low - 0.05, rgb=GREEN, align="left", track=0.04))
    add(Txt("+ TIME", ev1 + tw("LOW COSTS", 190) + 60, fy - 560, 190, t_time - 0.05, align="left", track=0.04))
    cx0, cx1, cyb, cyt, vmax = ev1 + 80, fx + 1650, fy + 470, fy - 260, F.END_INDEX
    pts = [(cx0 + (cx1 - cx0) * yr / F.YEARS, cyb - (cyb - cyt) * F.grow(F.FEE_INDEX, yr) / vmax) for yr in range(F.YEARS + 1)]
    add(Rule((cx0 - 40, cyb), (cx1 + 40, cyb), L(89) + 0.2, dur=0.5, width=8, rgb=GREY))
    add(Trail(pts, t_time + 0.05, dur=t_heavy + 0.3 - (t_time + 0.05), width=26, rgb=GREEN, corner=40, sfx=False))
    film.cue("riser", t_time + 0.05, 0.22, dur=round(t_heavy + 0.3 - (t_time + 0.05), 2))
    add(Txt(f"${F.P0:,.0f}", cx0 - 20, pts[0][1] - 60, 95, t_time, rgb=GREY, align="left", track=0.04))
    add(Land(cx1, cyt - 70, 170, F.END_INDEX, t_heavy + 0.3, prefix="$", rgb=GREEN, align="right", hit=0.25))
    add(Txt(f"{F.YEARS} YEARS", cx1, cyb + 100, 90, t_time + 0.2, rgb=GREY, align="right", track=0.06))
    add(Txt(f"7% A YEAR ASSUMED  ·  {F.FEE_INDEX * 100:.2f}% FEE", cx0, cyb + 100, 84, t_time + 0.3, rgb=GREY, align="left", track=0.05,
            max_w=1350))
    add(Txt("ILLUSTRATION", cx0, cyb + 195, 84, t_time + 0.35, rgb=GREY, align="left", track=0.08))
    assert F.GROSS == 0.07
    note(F.DISCLAIMER, fx, fy + 765, L(89) - 0.1, max_w=3500)
    frame(t_mv1, fx - 60, fy, SW, SH, rot=0.1, light=(fx + card_dx, fy + 200), radius=2600)
    frame(t_four + 0.25, fx + 20, fy - 10, SW, SH, zoom=Z * 1.02, rot=0.0, light=(ev1 + 800, fy - 300), radius=2400)
    frame(t_nine + 0.3, fx + 40, fy, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(ev1 + 900, fy - 20), radius=2400)
    frame(L(89) + 0.4, fx - 20, fy, SW, SH, zoom=Z * 1.03, rot=-0.2, light=(fx + card_dx, fy + 400), radius=2400)
    frame(t_time + 0.2, fx + 40, fy + 10, SW, SH, zoom=Z * 1.04, rot=-0.2, light=(ev1 + 800, fy - 200), radius=2400)
    frame(E(89) + 0.1, fx + 60, fy + 20, SW, SH, zoom=Z * 1.05, rot=-0.3, light=(ev1 + 900, fy), radius=2500)
