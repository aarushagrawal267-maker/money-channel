"""Chapter 5  REEL 5 · THE BLINK  (lines 66-86).  Run 5 of the film (y = 12000); visited RIGHT -> LEFT.

Stations (frames; ctx.st(5, k), k = 0..5 in visiting order: x = 23000, 18400, 13800, 9200, 4600, 0):
    A k=0  lines 66-69  the boardroom, 2007, in four corners: John Antioco's card (BLOCKBUSTER'S CEO) from the arrival;
                        the whole frame BLINKS (items.Shutter: two black lids close and open) on "blinked"; a cerise
                        zigzag (the clash) on "clashed" and Carl Icahn's card (BOARD MEMBER · ACTIVIST INVESTOR) on
                        "board", a grey HIS ACCOUNT tag (his HBR piece, 2011); Jim Keyes' card (NEW CHAIRMAN AND CEO ·
                        JUL 2, 2007) on "July", Antioco's name struck in cerise on "replaced"; Total Access in 2007: FREE
                        SWAPS (a store) stamped LIMITED on "limited", PRICES (a screen) with a cerise arrow up on
                        "raised" (FROM DEC 27, 2007)
    B k=1  lines 70-71  REVENUE, 2005–2009 on one scale: Blockbuster's line (case markers) draws on "revenue had slid",
                        $4.06B (cerise) on "four", $5.55B on "five"; Netflix's line (disc markers) on "grew", $682M on
                        "seven", $1.67B (cerise) on "one point seven"
    C k=2  lines 72-74  2009 · ONE TOKEN = $100M: BLOCKBUSTER, NET LOSS: 5.6 hatched cerise cases on "lost", −$558.2M on
                        "five"; NETFLIX, NET INCOME: 1.2 discs on "profit", +$115.9M on "hundred"; right: a typeset excerpt
                        of the 2009 10-K (a recreation) "substantial doubt about our ability to continue as a going
                        concern" from the arrival, ringed on "substantial doubt", underlined on "keep going"
    D k=3  lines 75-76  BLOCKBUSTER STORES · ONE LIGHT = 100 STORES: 91 lit shop windows (2004 · THE PEAK 9,094, on from
                        the arrival); on "went" 26 of them go dark, one by one; YEAR-END 2009 6,520 (cerise) on "six",
                        the peak's 9,094 ringed on "nine"
    E k=4  lines 77-79  three blocks, figures "?" until spoken: P03 (a store closing) + a cerise CHAPTER 11 stamp on
                        "bankruptcy", SEPT 23, 2010 on "twenty-third", ~$1B OF DEBT (cerise) on "billion"; ~3,000 US
                        STORES LEFT on "three", NETFLIX 15M+ MEMBERS, BY ITS OWN COUNT on "fifteen"; APRIL 2011 · DISH,
                        $320M (cerise) + 3.2 cases on "three", THE WINNING BID, a cerise SOLD stamp on "bid"
    F k=5  lines 80-86  THE LAST STORES (lines 80-82): a store crossed out (2014 · COMPANY STORES: ALL SHUT) -> a store
                        stamped CLOSED (MARCH 2019 · PERTH, AUSTRALIA) -> P01 (Bend, ch1 B's photo) ringed, 1 LEFT; they
                        fade at line 83 and a strip of film runs on, frame by frame: IGNORE IT (struck on "ignore") ->
                        SAW IT -> BUILT IT -> PULLED BACK (cerise, a U-turn) on their words (ONLINE · 2004, TOTAL ACCESS ·
                        2006, PRICES UP · 2007); a cerise ring round PULLED BACK on "real"; a cerise arrow out LEFT on
                        "mistake" (the turn: tape note THE REAL MISTAKE · IT PULLED BACK, the loop, REEL 6's slate claps)
Every number comes from ctx.F (facts.py); facts land with ctx.Land (no roll) or as static text on their word. Antioco's
clash with his board is HIS ACCOUNT (his HBR piece). Camera keys: first L(66) + 0.55, last E(86) - 0.15.
"""
import random

import kit
from kit import Tag, Txt
from engine import PenMark, Print, Stamp

from items import (ACCENT, ACCENT_DEEP, FILM_EDGE, GHOST, INK, MUTE, WIN_H, WIN_W, Arrow, DayStrip, Excerpt, Icon, NameCard, Rule,
                   Series, Shutter, Strike, Tokens, Zigzag)


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    # ================================================================ A  the blink; the board; a new CEO; pulled back: 66-69
    ax, ay = ctx.st(5, 0)
    t0a = L(66) - 0.6
    t_blink, t_clash, t_board, t_carl = W(66, "blinked"), W(67, "clashed"), W(67, "board"), W(67, "Carl")
    t_july, t_jim, t_7, t_repl = W(68, "July"), W(68, "Jim"), W(68, "seven"), W(68, "replaced")
    t_lim, t_raise = W(69, "limited"), W(69, "raised")
    card_kw = dict(name_size=170, line_size=100)
    cw_, ch_ = 1560, 440
    lx_, ty_, by_ = ax - 900, ay - 360, ay + 300                   # left column: Antioco over Icahn (the clash)
    add(NameCard(lx_, ty_, cw_, ch_, t0a, kicker="BLOCKBUSTER'S CEO", name="John Antioco", rot=-1.0, **card_kw))
    add(Shutter(ax - WIN_W / 2, ay - WIN_H / 2, ax + WIN_W / 2, ay + WIN_H / 2, t_blink - 0.02))
    add(Zigzag((lx_ - 60, ty_ + ch_ / 2 + 25), (lx_ - 60, by_ - ch_ / 2 - 25), t_clash - 0.05, n=2, amp=110, dur=0.35, width=20))
    add(Tag("HIS ACCOUNT", lx_ + 160, ay - 40, 92, t_clash + 0.2, rgb=FILM_EDGE, text_rgb=INK, align="left"))
    add(NameCard(lx_, by_, cw_, ch_, L(67) - 0.15, kicker="BOARD MEMBER  ·  ACTIVIST INVESTOR", name="Carl Icahn", rot=1.0, **card_kw))
    note(F.SRC_HBR, lx_ - cw_ / 2 + 10, ay + 600, t_clash + 0.3, align="left", max_w=1660)
    # the strike through Antioco's name (NameCard layout: the name's baseline and width)
    pad_ = cw_ * 0.08
    ks_ = min(100 * 0.82, kit.fit(res, "BLOCKBUSTER'S CEO", cw_ - 2 * pad_, "cond", 0.08))
    ny_ = ty_ - ch_ / 2 + ch_ * 0.11 + ks_ + 170 * 1.02
    nx0 = lx_ - cw_ / 2 + pad_
    add(Strike(nx0 - 20, ny_ - 125, nx0 + kit.text_width(res, "John Antioco", 170, "serif", 0.0) + 20, ny_ + 10, t_repl - 0.02, dur=0.3,
               width=26))
    rx0 = ax + 160                                                  # right column: the new CEO; Total Access in 2007
    kc = add(NameCard(ax + 920, ty_ + 25, cw_, ch_ + 110, t_july - 0.15, kicker="NEW CHAIRMAN AND CEO", name="Jim Keyes", t_name=t_july + 0.05,
                      lines=[(F.KEYES_DATE + "  ·  " + F.SRC_KEY.replace(", " + F.KEYES_DATE, "").replace("BLOCKBUSTER ", ""), t_7 - 0.05)],
                      rot=1.0, **card_kw))
    assert kc.spare(res) >= 0.06, kc.spare(res)
    add(Arrow((lx_ + cw_ / 2 + 40, ty_ + 20), (ax + 920 - cw_ / 2 - 40, ty_ + 20), t_repl - 0.05, dur=0.3, width=18, head=70, rgb=ACCENT,
              sfx=True))
    head("TOTAL ACCESS  ·  " + F.SRC_B07.replace("BLOCKBUSTER ", ""), rx0, ay + 70, L(69) - 0.4, size=96, align="left")
    add(Icon("store", rx0 + 200, ay + 265, 340, L(69) - 0.3))
    add(Txt("FREE SWAPS", rx0 + 450, ay + 320, 130, L(69) - 0.2, align="left", track=0.05))
    sx0_ = rx0 + 450 + tw("FREE SWAPS", 130, 0.05)
    add(Stamp("LIMITED", sx0_ + 290, ay + 285, size=120, rot=-8, t_in=t_lim - 0.03, rgb=ACCENT))
    assert sx0_ + 290 + (tw("LIMITED", 120, 0.05) + 100) / 2 < ax + 1740, sx0_
    add(Icon("screen", rx0 + 200, ay + 545, 340, L(69) - 0.1))
    add(Txt("PRICES", rx0 + 450, ay + 600, 130, t_raise - 0.15, align="left", track=0.05))
    up_x = rx0 + 450 + tw("PRICES", 130, 0.05) + 100
    add(Arrow((up_x, ay + 620), (up_x, ay + 430), t_raise - 0.05, dur=0.35, width=22, head=85, rgb=ACCENT, sfx=True))
    add(Txt("FROM " + F.PRICE_UP_DATE, rx0 + 450, ay + 705, 92, t_raise + 0.2, rgb=MUTE, align="left", track=0.06))
    assert up_x + 90 < ax + 1740
    frame(L(66) + 0.55, lx_ + 0, ay - 15, 1700, 1300, zoom=1.17, rot=0.15, strength=0.16, light=(lx_, ty_), radius=1500)
    frame(t_board + 0.2, lx_ + 5, ay - 12, 1700, 1300, zoom=1.175, rot=0.05, strength=0.16, light=(lx_, ay), radius=1700)
    frame(t_carl + 0.4, lx_ + 10, ay - 10, 1700, 1300, zoom=1.18, rot=0.0, strength=0.16, light=(lx_, by_), radius=1600)
    frame(L(68) + 0.35, ax + 0, ay + 0, SW, SH, rot=-0.05, strength=0.2, light=(ax + 400, ty_), radius=2200)
    frame(t_repl + 0.3, ax + 15, ay + 5, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(ax + 300, ty_), radius=2200)
    frame(L(69) + 0.3, ax + 30, ay + 15, SW, SH, zoom=Z * 1.035, rot=-0.15, strength=0.2, light=(rx0 + 700, ay + 420), radius=1800)
    frame(E(69) - 0.1, ax + 40, ay + 20, SW, SH, zoom=Z * 1.045, rot=-0.2, strength=0.2, light=(rx0 + 600, ay + 450), radius=1900)

    # ================================================================ B  revenue 2005-2009, one scale: 70-71
    bx, by = ctx.st(5, 1)
    t0b = L(70) - 0.6
    t_rev, t_4, t_55 = W(70, "revenue"), W(70, "four"), W(70, "five")
    t_grew, t_682, t_167 = W(71, "grew"), W(71, "seven"), W(71, "one")
    base, hgt = by + 560, 1100.0                                    # $0 .. $6B (F.REV_SCALE) = 1100 px
    yrs = list(range(2005, 2010))
    xof = lambda yr: bx - 1300 + (yr - 2005) * 630                # noqa: E731
    yof = lambda v: base - hgt * v / F.REV_SCALE                   # noqa: E731
    head("REVENUE, " + f"{yrs[0]}–{yrs[-1]}" + "  ·  ONE SCALE", bx + 1740, by - 620, t0b, align="right")
    add(Rule((bx - 1500, base), (bx + 1500, base), t0b, dur=0.01, width=8, rgb=FILM_EDGE))
    for yr in yrs:
        add(Txt(str(yr), xof(yr), base + 110, 96, t0b, rgb=MUTE, track=0.06))
    bb = [(xof(y_), yof(F.BB_REV_0509[y_])) for y_ in yrs]
    nf = [(xof(y_), yof(F.NF_REV_0509[y_])) for y_ in yrs]
    for pts_ in (bb, nf):                                           # the lines to come, as dashed ghosts (no figures)
        add(Series(pts_, t0b, dur=0.3, width=8, rgb=GHOST, dash=(34, 24), z=25))
    add(Series(bb, t_rev - 0.05, dur=t_4 - t_rev + 0.02, width=14, marker="case", cell=96))
    add(Series(nf, t_grew - 0.05, dur=t_167 - t_grew + 0.02, width=14, marker="disc", cell=96))
    add(Txt("BLOCKBUSTER", xof(2007), yof(F.BB_REV_0509[2007]) - 120, 110, t0b, track=0.06))
    add(Txt("NETFLIX", xof(2007), yof(F.NF_REV_0509[2007]) + 190, 110, t0b, track=0.06))
    add(Land(bb[0][0], bb[0][1] - 90, 150, F.BB_REV_0509[2005], t_55 - 0.02, fmt=lambda v: F.BB05_S, spin_from=t_rev))
    add(Land(bb[-1][0] - 70, bb[-1][1] - 90, 180, F.BB_REV_0509[2009], t_4 - 0.02, fmt=lambda v: F.BB09_S, rgb=ACCENT, hit=0.3,
             spin_from=t_rev, align="left"))
    add(Land(nf[0][0], nf[0][1] - 90, 150, F.NF_REV_0509[2005], t_682 - 0.02, fmt=lambda v: F.NF05_S, spin_from=t_grew))
    add(Land(nf[-1][0], nf[-1][1] - 100, 180, F.NF_REV_0509[2009], t_167 - 0.02, fmt=lambda v: F.NF09_S, rgb=ACCENT, hit=0.3,
             spin_from=t_grew))
    assert bb[-1][0] - 70 + tw(F.BB09_S, 180, 0.03) < bx + 1740
    note(F.SRC_B09.split(" (")[0] + "  ·  " + F.SRC_N09, bx, by + 765, t0b)
    frame(L(70) + 0.45, bx + 0, by + 0, SW, SH, rot=-0.1, strength=0.2, light=(bx, by - 300), radius=2800)
    frame(t_4 + 0.3, bx + 15, by + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(bx + 600, by - 250), radius=2400)
    frame(L(71) + 0.3, bx + 20, by + 15, SW, SH, zoom=Z * 1.035, rot=0.05, strength=0.2, light=(bx - 200, by + 300), radius=2600)
    frame(E(71) - 0.1, bx + 30, by + 20, SW, SH, zoom=Z * 1.05, rot=0.15, strength=0.2, light=(bx + 600, by + 250), radius=2400)

    # ================================================================ C  2009: a loss, a profit, a going-concern doubt: 72-74
    cx, cy = ctx.st(5, 2)
    t0c = L(72) - 0.6
    t_09, t_lost, t_558 = W(72, "two"), W(72, "lost"), W(72, "five")
    t_prof, t_116 = W(73, "profit"), W(73, "hundred")
    t_own, t_sub, t_keep = W(74, "own"), W(74, "substantial"), W(74, "keep")
    lx = cx - 1740
    head("2009  ·  " + F.UNIT, lx, cy - 600, t_09 - 0.05, align="left")
    add(Txt("BLOCKBUSTER  ·  NET LOSS", lx, cy - 450, 100, t0c, rgb=MUTE, align="left", track=0.07))
    add(Land(lx, cy - 270, 210, F.BB_NET_LOSS_2009, t_558 - 0.02, fmt=lambda v: F.LOSS09_S, rgb=ACCENT, align="left", hit=0.3,
             spin_from=t0c))
    cell, gap = 170, 34
    loss = add(Tokens(lx, cy - 20, "case", 6, cell, t0c, gap=gap, ghost=(F.LOSS09_TOK, t0c, t_lost + 0.5),
                      counts=[(t_lost - 0.05, F.LOSS09_TOK, 0.6)], paint=[(0, 6, t_lost - 0.05, "loss")]))
    add(Txt("NETFLIX  ·  NET INCOME", lx, cy + 120, 100, t0c, rgb=MUTE, align="left", track=0.07))
    add(Land(lx, cy + 300, 210, F.NF_NET_INC_2009, t_116 - 0.02, fmt=lambda v: F.PROFIT09_S, align="left", spin_from=t0c))
    add(Tokens(lx, cy + 560, "disc", 6, cell, t0c, gap=gap, ghost=(F.PROFIT09_TOK, t0c, t_prof + 0.5),
               counts=[(t_prof - 0.05, F.PROFIT09_TOK, 0.4)]))
    assert lx + loss.width() < cx - 150 and loss.top_y() > cy - 260, (loss.width(), loss.top_y())
    ex_ = add(Excerpt(cx + 880, cy - 30, 1640, 1300, t0c, kicker=F.SRC_B09 + "\nTYPESET EXCERPT · A RECREATION",
                      text="… " + F.Q_GOING_CONCERN + " …", size=116, rows_before=1, rows_after=1, rot=1.0, lead=116 * 1.3))
    assert ex_.margin(res) >= 0.07, ex_.margin(res)
    for k, (ph, t_, kind) in enumerate((("substantial doubt", t_sub, "ellipse"), ("continue as a going concern", t_keep, "underline"))):
        for (qx, qy), w_ in ex_.spans(res, ph):
            if kind == "ellipse":
                add(PenMark("ellipse", qx, qy, w_ + 90, 190, t_in=t_ + 0.05, dur=0.45, width=12, seed=41, rot=1.0, rgb=ACCENT))
            else:
                add(PenMark("underline", qx, qy + 116 * 0.5, w_ + 30, 30, t_in=t_ + 0.02, dur=0.35, width=14, seed=43 + k, rot=1.0,
                            rgb=ACCENT))
    note("NET RESULTS: " + F.SRC_B09.split(" (")[0] + "  ·  " + F.SRC_N09, lx, cy + 750, t0c, align="left")
    frame(L(72) + 0.45, cx + 0, cy + 0, SW, SH, rot=0.1, strength=0.2, light=(cx - 1000, cy - 200), radius=2200)
    frame(t_558 + 0.3, cx - 15, cy + 5, SW, SH, zoom=Z * 1.02, rot=0.05, strength=0.2, light=(cx - 1100, cy - 250), radius=2000)
    frame(L(73) + 0.3, cx - 25, cy + 15, SW, SH, zoom=Z * 1.035, rot=0.0, strength=0.2, light=(cx - 1100, cy + 350), radius=2000)
    frame(t_own + 0.2, cx + 40, cy + 10, SW, SH, zoom=Z * 1.045, rot=-0.1, strength=0.2, light=(cx + 880, cy), radius=2000)
    frame(E(74) - 0.1, cx + 60, cy + 5, SW, SH, zoom=Z * 1.06, rot=-0.2, strength=0.2, light=(cx + 880, cy + 50), radius=1900)

    # ================================================================ D  the stores went too: the lights go out: 75-76
    dx, dy = ctx.st(5, 3)
    t0d = L(75) - 0.6
    t_went, t_652, t_9k = W(75, "went"), W(76, "six"), W(76, "nine")
    head("BLOCKBUSTER STORES  ·  " + F.LIGHT_UNIT, dx - 1740, dy - 600, t0d, align="left")
    lcell, lgap, ncol = 150, 20, 13
    gx0, gbase = dx - 1740, dy + 680
    n04, n09 = F.LIGHTS[2004], F.LIGHTS[2009]
    rng = random.Random(75)
    out_ = rng.sample(range(n04), n04 - n09)                          # which windows go dark (in this order)
    span = t_652 - 0.25 - t_went                                      # all out before 6,520 lands
    paints = [(i, i + 1, t_went + span * k / (len(out_) - 1), "ghost") for k, i in enumerate(out_)]
    grid = add(Tokens(gx0, gbase, "light", ncol, lcell, t0d, gap=lgap, counts=[(-1.0, n04, 0.01)], paint=paints, sfx=False))
    assert gx0 + grid.width() < dx + 500 and grid.top_y() > dy - 520, (grid.width(), grid.top_y())
    rx = dx + 700
    add(Txt("2004  ·  THE PEAK", rx, dy - 330, 100, t0d, rgb=MUTE, align="left", track=0.07))
    p_ = add(Txt(F.STORES04, rx, dy - 120, 220, t0d, align="left", track=0.03))
    add(Txt(F.YEAREND09, rx, dy + 180, 100, t_652 - 0.6, rgb=MUTE, align="left", track=0.07))
    add(Land(rx, dy + 420, 270, F.BB_STORES[2009], t_652 - 0.02, fmt=lambda v: F.STORES09, rgb=ACCENT, align="left", hit=0.3,
             spin_from=t0d))
    sw_ = tw(F.STORES04, 220, 0.03)
    add(PenMark("ellipse", rx + sw_ / 2, dy - 195, sw_ + 160, 270, t_in=t_9k + 0.05, dur=0.45, width=12, seed=51, rgb=ACCENT))
    note(F.SRC_B04 + "  ·  " + F.SRC_B09.split(" (")[0] + "  ·  STORES AT YEAR END", dx, dy + 765, t0d)
    del p_
    frame(L(75) + 0.45, dx + 0, dy + 0, SW, SH, rot=0.1, strength=0.2, light=(dx - 600, dy), radius=2800)
    frame(t_went + 0.8, dx - 10, dy + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(dx - 600, dy + 50), radius=2600)
    frame(t_652 + 0.3, dx + 20, dy + 10, SW, SH, zoom=Z * 1.04, rot=-0.1, strength=0.2, light=(rx + 400, dy + 250), radius=2200)
    frame(E(76) - 0.1, dx + 30, dy + 10, SW, SH, zoom=Z * 1.05, rot=-0.2, strength=0.2, light=(rx + 300, dy), radius=2400)

    # ================================================================ E  bankruptcy; what was left; the auction: 77-79
    ex, ey = ctx.st(5, 4)
    t0e = L(77) - 0.6
    t_23, t_bk, t_bn = W(77, "twenty"), W(77, "bankruptcy"), W(77, "billion")
    t_3k, t_sto, t_nfx, t_15 = W(78, "three"), W(78, "stores"), W(78, "Netflix"), W(78, "fifteen")
    t_apr, t_dish, t_320, t_bid = W(79, "April"), W(79, "Dish"), W(79, "three"), W(79, "bid")
    p3x, p3y, p3w = ex - 1150, ey - 260, 1150
    add(Print("P03", p3x, p3y, p3w, rot=-1.0, t_in=t0e - 0.2, border=0.0, pin=False))
    add(Stamp("CHAPTER 11", p3x + 170, p3y + 330, size=140, rot=-7, t_in=t_bk - 0.03, rgb=ACCENT))
    add(Txt(F.BANKRUPT_DATE, ex - 1725, ey + 330, 160, t_23 - 0.03, align="left", track=0.04))
    add(Land(ex - 1725, ey + 560, 210, F.BB_DEBT_2010, t_bn - 0.02, fmt=lambda v: F.DEBT10_S, rgb=ACCENT, align="left", spin_from=t0e))
    add(Txt("OF DEBT", ex - 1725 + tw(F.DEBT10_S, 210, 0.03) + 60, ey + 560, 110, t_bn + 0.15, rgb=MUTE, align="left", track=0.08))
    mx = ex - 340                                                   # the middle block
    add(Land(mx, ey - 300, 220, F.BB_US_STORES_2010, t_3k - 0.02, fmt=lambda v: F.STORES10_S, align="left", spin_from=t0e))
    add(Txt("US STORES LEFT", mx, ey - 180, 100, t_sto - 0.05, rgb=MUTE, align="left", track=0.07))
    add(Txt("NETFLIX", mx, ey + 40, 100, t_nfx - 0.05, rgb=MUTE, align="left", track=0.07))
    add(Land(mx, ey + 260, 220, 15e6, t_15 - 0.02, fmt=lambda v: F.NFMEM10_S, align="left", spin_from=t0e))
    add(Txt(F.NFMEM10_NOTE, mx, ey + 370, 92, t_15 + 0.2, rgb=MUTE, align="left", track=0.06))
    rx_ = ex + 760                                                  # the right block: the auction
    add(Txt("APRIL 2011", rx_, ey - 520, 140, t_apr - 0.03, align="left", track=0.05))
    add(Txt("DISH", rx_, ey - 290, 230, t_dish - 0.03, align="left", track=0.04))
    add(Land(rx_, ey - 20, 220, F.DISH_BID, t_320 - 0.02, fmt=lambda v: F.DISH_S, rgb=ACCENT, align="left", hit=0.3, spin_from=t0e))
    add(Txt("THE WINNING BID", rx_, ey + 95, 100, t_bid - 0.1, rgb=MUTE, align="left", track=0.07))
    bid = add(Tokens(rx_, ey + 500, "case", 4, 190, t0e, gap=40, ghost=(F.DISH_TOK, t0e, t_320 + 0.5),
                     counts=[(t_320 - 0.05, F.DISH_TOK, 0.5)]))
    assert rx_ + bid.width() < ex + 1720 and mx + tw(F.NFMEM10_NOTE, 92, 0.06) < rx_ - 60
    add(Stamp("SOLD", rx_ + bid.width() / 2, ey + 400, size=190, rot=-8, t_in=t_bid - 0.03, rgb=ACCENT))
    note(F.SRC_CH + "  ·  " + F.SRC_D + "  ·  " + F.UNIT.replace("TOKEN", "CASE"), ex, ey + 765, t0e)
    frame(L(77) + 0.45, ex - 20, ey + 0, SW, SH, rot=0.15, strength=0.2, light=(p3x, ey), radius=2000)
    frame(t_bk + 0.3, ex - 35, ey + 5, SW, SH, zoom=Z * 1.025, rot=0.05, strength=0.2, light=(p3x, ey + 100), radius=1900)
    frame(L(78) + 0.3, ex - 10, ey + 10, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, light=(mx + 400, ey - 50), radius=2000)
    frame(t_15 + 0.3, ex + 0, ey + 15, SW, SH, zoom=Z * 1.035, rot=-0.05, strength=0.2, light=(mx + 400, ey + 150), radius=2000)
    frame(L(79) + 0.3, ex + 30, ey + 10, SW, SH, zoom=Z * 1.04, rot=-0.1, strength=0.2, light=(rx_ + 450, ey - 200), radius=2000)
    frame(t_bid + 0.2, ex + 45, ey + 15, SW, SH, zoom=Z * 1.05, rot=-0.15, strength=0.2, light=(rx_ + 450, ey + 200), radius=2000)
    frame(E(79) - 0.1, ex + 50, ey + 15, SW, SH, zoom=Z * 1.055, rot=-0.2, strength=0.2, light=(rx_ + 300, ey + 150), radius=2100)

    # ================================================================ F  the last stores; the real mistake: 80-86
    fx, fy = ctx.st(5, 5)
    t0f = L(80) - 0.6
    t_cmp, t_cl14, t_14 = W(80, "company"), W(80, "closed"), W(80, "fourteen")
    t_mar, t_per, t_cl19 = W(81, "March"), W(81, "Perth"), W(81, "closed")
    t_one, t_bend = W(82, "one"), W(82, "Bend")
    t_notice, t_ign = W(83, "Notice"), W(83, "ignore")
    t_saw, t_built, t_pull = W(84, "saw"), W(84, "built"), W(85, "pulled")
    t_real, t_mist = W(86, "real"), W(86, "mistake")
    t_gone = L(83) - 0.45                                           # the last stores fade; the strip runs on
    head("THE LAST STORES", fx - 1740, fy - 600, t0f, align="left", t_out=t_gone)
    cols = (fx - 1190, fx, fx + 1190)
    add(Icon("store", cols[0], fy - 200, 500, t0f, cross_t=t_cl14 - 0.05, t_out=t_gone))
    add(Txt(str(F.CLOSED_ALL), cols[0], fy + 330, 220, t_14 - 0.03, track=0.03, t_out=t_gone))
    add(Txt("COMPANY STORES: ALL SHUT", cols[0], fy + 440, 92, t_cmp - 0.05, rgb=MUTE, track=0.07, t_out=t_gone))
    add(Arrow((cols[0] + 300, fy - 200), (cols[1] - 300, fy - 200), L(81) - 0.25, dur=0.4, width=14, head=60, rgb=INK, t_out=t_gone))
    add(Icon("store", cols[1], fy - 200, 500, t0f + 0.1, t_out=t_gone))
    add(Stamp("CLOSED", cols[1], fy - 170, size=150, rot=-8, t_in=t_cl19 - 0.03, rgb=ACCENT, t_out=t_gone))
    add(Txt("MARCH " + str(F.LAST_STORE), cols[1], fy + 330, 220, t_mar - 0.03, track=0.03, t_out=t_gone))
    add(Txt("PERTH, AUSTRALIA", cols[1], fy + 440, 100, t_per - 0.05, rgb=MUTE, track=0.07, t_out=t_gone))
    add(Arrow((cols[1] + 300, fy - 200), (cols[2] - 430, fy - 200), L(82) - 0.25, dur=0.4, width=14, head=60, rgb=INK, t_out=t_gone))
    p1 = add(Print("P01", cols[2], fy - 160, 760, rot=1.0, t_in=t0f + 0.2, border=0.0, pin=False, t_out=t_gone))
    sx_, sy_ = doc.on(p1, 0.66, 0.40)                               # the store's sign (ch1 B)
    add(PenMark("ellipse", sx_, sy_, 290, 140, t_in=t_one + 0.05, dur=0.45, width=12, seed=57, rgb=ACCENT, t_out=t_gone))
    add(Land(cols[2], fy + 330, 220, 1, t_one + 0.05, fmt=lambda v: "1 LEFT", rgb=ACCENT, t_out=t_gone, spin_from=t0f))
    add(Txt("BEND, OREGON", cols[2], fy + 440, 100, t_bend - 0.1, rgb=MUTE, track=0.07, t_out=t_gone))
    note(F.SRC_BE + "  ·  BEND PHOTO, 2021", fx, fy + 750, t0f, t_out=t_gone)
    # what did not happen, and what did: a strip of film, frame by frame
    stp = add(DayStrip(fx - 1500, fy - 80, [
        dict(t=t_notice + 0.1, icon="eye_closed", text="IGNORE IT"),
        dict(t=t_saw - 0.03, icon="eye", text="SAW IT"),
        dict(t=t_built - 0.03, icon="loop", text="BUILT IT"),
        dict(t=t_pull - 0.03, icon="uturn", text="PULLED BACK", style="accent")], t_gone + 0.35, cw=700, ch=600, gap=40, full=True))
    c0 = stp.cell_x(0)
    add(Strike(c0 - 300, fy - 330, c0 + 300, fy + 170, t_ign - 0.05, dur=0.35, width=30))
    for k, (txt, t_) in enumerate((("ONLINE  ·  2004", t_saw), ("TOTAL ACCESS  ·  2006", t_built), ("PRICES UP  ·  2007", t_pull)), start=1):
        add(Txt(txt, stp.cell_x(k), fy + 530, 92, t_ + 0.25, rgb=MUTE, track=0.07, max_w=720))
    assert stp.right() < fx + 1600, stp.right()
    c3 = stp.cell_x(3)
    add(PenMark("ellipse", c3, fy - 70, 880, 820, t_in=t_real + 0.05, dur=0.5, width=18, seed=61, rgb=ACCENT))
    add(Arrow((fx - 300, fy + 660), (fx - 2150, fy + 660), t_mist - 0.1, dur=0.55, width=22, head=95, rgb=ACCENT, sfx=True))
    frame(L(80) + 0.45, fx + 0, fy + 0, SW, SH, rot=-0.1, strength=0.2, light=(cols[0], fy), radius=2000)
    frame(L(81) + 0.3, fx + 10, fy + 5, SW, SH, zoom=Z * 1.02, rot=-0.05, strength=0.2, light=(cols[1], fy), radius=2000)
    frame(L(82) + 0.3, fx + 30, fy + 10, SW, SH, zoom=Z * 1.035, rot=0.05, strength=0.2, light=(cols[2], fy), radius=2000)
    frame(E(82) - 0.1, fx + 40, fy + 15, SW, SH, zoom=Z * 1.045, rot=0.1, strength=0.2, light=(cols[2], fy - 100), radius=2100)
    frame(L(83) + 0.3, fx - 20, fy + 0, SW, SH, zoom=Z * 1.0, rot=0.05, strength=0.18, light=(c0, fy - 80), radius=1800)
    frame(E(83) - 0.15, fx - 15, fy + 5, SW, SH, zoom=Z * 1.01, rot=0.0, strength=0.18, light=(c0, fy - 80), radius=1800)
    frame(t_saw + 0.3, fx - 10, fy + 10, SW, SH, zoom=Z * 1.015, rot=0.0, strength=0.2, light=(stp.cell_x(1), fy), radius=2400)
    frame(t_pull + 0.3, fx + 15, fy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(c3, fy), radius=2200)
    frame(t_real + 0.1, fx + 25, fy + 15, SW, SH, zoom=Z * 1.045, rot=-0.15, strength=0.2, light=(c3, fy), radius=2000)
    frame(E(86) - 0.15, fx + 0, fy + 20, SW, SH, zoom=Z * 1.04, rot=-0.2, strength=0.2, light=(fx - 600, fy + 300), radius=2600)
