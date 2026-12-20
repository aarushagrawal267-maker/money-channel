"""Chapter 4  REEL 4 · THE FIGHT BACK  (lines 48-65).  Run 4 of the film (y = 9000); visited LEFT -> RIGHT.

Stations (frames; ctx.st(4, k), k = 0..5 in visiting order: x = 0, 4600, 9200, 13800, 18400, 23000):
    A k=0  lines 48-50  BLOCKBUSTER, 2000 -> 2004 as two columns of cases (ONE CASE = $100M): both stand at 2000's 49.6
                        from the arrival; on "grew" the right one grows to 60.5; 2004 (big) on "two thousand four" and
                        2004 under the column; a cerise THE PEAK stamp on "peak"; 9,094 STORES on "nine", US, ITS
                        TERRITORIES + 24 MORE COUNTRIES on "twenty-four", 84,300 EMPLOYEES on "eighty-four"; $6.05B
                        (cerise) over the grown column on "six"
    B k=1  lines 51-55  the TIMELINE that runs along this reel (items.DateRail, MAY 2004 .. JUN 2007, years in a black
                        band like a film's edge code) wipes on at "fight back"; AUG 2004 · BLOCKBUSTER ONLINE (above) on
                        "August"; JAN 1, 2005 (below) on "January"; ch2 F's LATE FEE sticker (on the frame from the
                        arrival) flips to ZERO LATE FEES on "dropped" (Blockbuster copies Netflix's selling point);
                        4,500+ COMPANY-OPERATED US STORES on "company"; right: LATE FEES, 2005 · ITS OWN ESTIMATE: 4.5 dashed
                        cases, $400M–$450M (cerise) and four cerise cases on "four hundred", the half case on "fifty";
                        on "gave" the cases turn to hatched losses and a cerise GIVEN UP stamp slams
    C k=2  lines 56-57  the timeline again as the frame's header (the cerise line runs on to NOV 1, 2006 on "six");
                        TOTAL ACCESS on "Total"; three drawn icons (a computer, a home, a store): RENT ONLINE (arrow
                        computer -> home) on "Rent", RETURN TO A STORE (home -> store) on "return", FREE RENTAL IN STORE
                        (cerise, store -> home) on "free"
    D k=3  lines 58-61  the timeline header runs on to YEAR-END 2006 on "end"; ONLINE SUBSCRIBERS, a race on one scale
                        (7M): Blockbuster's lane grows from "working" and 2.2M lands on "two point two"; Netflix's lane
                        shoots past on "Netflix", 6.3M (cerise) on "six"; right: TAKE 2 (PER JOHN ANTIOCO) claps on
                        "says" (HIS ACCOUNT · 2007), a case + a disc from the arrival, MERGER TALKS on "merger"; his source
                        on the note line
    E k=4  lines 62-63  the timeline header runs on to JAN 16, 2007 on "seven"; a drawn computer screen (NETFLIX), WATCH
                        NOW on "Watch", a play button on "streaming", a cerise +$0 EXTRA sticker on "no extra"; right:
                        titles as film frames (ONE FRAME = 1,000 TITLES): STREAMING ~1,000 (one frame) on "thousand",
                        DVD LIBRARY 70,000+ (70 frames) on "seventy"
    F k=5  lines 64-65  close on the small screen: ~1,000 TITLES ringed on "titles", the screen turns cerise on "computer",
                        the half sinks back (Veil) on "dismiss"; pull back: HOW DISRUPTION STARTS, three cerise tags SMALL /
                        WORSE / CHEAP on their words (~1,000 VS 70,000+ · ON A PC · +$0 EXTRA); a cerise arrow out RIGHT on
                        "try" (the turn: tape note THE FIGHT BACK · $400M–$450M GIVEN UP, the loop, REEL 5's slate claps)
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static text on their word. The
merger talks are TAKE 2 (Antioco's account), never on the timeline (which carries only the filings' dates). Camera keys:
first L(48) + 0.55, last E(65) - 0.15.
"""
import kit
from kit import Tag, Txt
from engine import PenMark, Stamp, ease_out_cubic

from items import (ACCENT, ACCENT_FILL, FILM, FILM_EDGE, INK, MUTE, Arrow, BigToken, Block, CurveArrow, DateRail, Icon, Slate,
                   Sticker, Tokens, Veil)


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    RA = F.RAIL_AT

    def rail_header(x, y, t_in, new):
        """the timeline as a frame's header (y - 680): earlier events lit from the start, `new` lights on its word"""
        pre = [dict(d=RA[k], t=t_in - 1.0) for k in ("online", "nofee", "total", "yearend06") if RA[k] < new["d"]]
        return add(DateRail(x - 1740, x + 1740, y - 680, t_in, F.RAIL_SPAN, events=pre + [new], h=110, year_size=84, wipe=0.0))

    # ================================================================ A  2004: the peak: lines 48-50
    ax, ay = ctx.st(4, 0)
    t_grew, t_04, t_peak = W(48, "grew"), W(48, "two"), W(48, "peak")
    t_9, t_24, t_84, t_6 = W(49, "nine"), W(49, "twenty-four"), W(49, "eighty-four"), W(50, "six")
    t0a = L(48) - 0.6
    head("BLOCKBUSTER  ·  " + F.UNIT.replace("TOKEN", "CASE"), ax - 1740, ay - 600, t0a, align="left")
    add(Txt("2004", ax - 1740, ay - 330, 300, t_04 - 0.03, align="left", track=0.03))
    add(Stamp("THE PEAK", ax - 1740 + tw("2004", 300, 0.03) + 360, ay - 440, size=130, rot=-8, t_in=t_peak - 0.03, rgb=ACCENT))
    add(Land(ax - 1740, ay + 20, 240, F.BB_STORES[2004], t_9 - 0.02, fmt=lambda v: F.STORES04, align="left", spin_from=t0a))
    add(Txt("STORES", ax - 1740 + tw(F.STORES04, 240, 0.03) + 60, ay + 20, 110, t_9 + 0.15, rgb=MUTE, align="left", track=0.08))
    add(Txt(F.COUNTRIES_S, ax - 1740, ay + 135, 92, t_24 - 0.05, rgb=MUTE, align="left", track=0.06, max_w=1800))
    add(Land(ax - 1740, ay + 430, 240, F.BB_EMPLOYEES_2004, t_84 - 0.02, fmt=lambda v: F.EMP04, align="left", spin_from=t0a))
    add(Txt("EMPLOYEES", ax - 1740 + tw(F.EMP04, 240, 0.03) + 60, ay + 430, 110, t_84 + 0.15, rgb=MUTE, align="left", track=0.08))
    nt_a = "BLOCKBUSTER 10-K405 FOR 2000  ·  10-K FOR 2004"
    note(nt_a, ax - 1740, ay + 750, t0a, align="left", max_w=1850)
    assert tw(nt_a, 84, 0.06) < 1850, tw(nt_a, 84, 0.06)
    # the two columns: 2000 (from ch3) and the same pile growing to 2004 on "grew"
    cell, gap, cols = 86, 16, F.COL_ROW
    cw = cols * (cell + gap) - gap
    base = ay + 600
    c0x, c1x = ax + 170, ax + 170 + cw + 230                       # left edges: x .. x + 630 each
    col0 = add(Tokens(c0x, base, "case", cols, cell, t0a, gap=gap, counts=[(-1.0, F.BB00_TOK, 0.01)], sfx=False))
    col1 = add(Tokens(c1x, base, "case", cols, cell, t0a, gap=gap, counts=[(-1.0, F.BB00_TOK, 0.01), (t_grew - 0.05, F.BB04_TOK, 0.9)]))
    assert c1x + cw < ax + 1700 and col1.top_y(F.BB04_TOK) > ay - 580, (c1x + cw, col1.top_y(F.BB04_TOK))
    add(Txt(F.BB00_S, c0x + cw / 2, col0.top_y(F.BB00_TOK) - 70, 130, t0a, rgb=MUTE, track=0.04))
    add(Land(c1x + cw / 2, col1.top_y(F.BB04_TOK) - 50, 150, F.BB_REV[2004], t_6 - 0.02, fmt=lambda v: F.BB04_S, rgb=ACCENT, hit=0.3,
             spin_from=t_grew + 0.6))
    add(Txt("2000", c0x + cw / 2, base + 130, 110, t0a, rgb=MUTE, track=0.06))
    add(Txt("2004", c1x + cw / 2, base + 130, 110, t_04 + 0.05, track=0.06))
    frame(L(48) + 0.55, ax + 0, ay + 0, SW, SH, rot=0.15, strength=0.2, light=(ax + 900, ay - 100), radius=2600)
    frame(t_peak + 0.3, ax + 10, ay + 5, SW, SH, zoom=Z * 1.02, rot=0.05, strength=0.2, light=(ax - 600, ay - 300), radius=2600)
    frame(t_24 + 0.2, ax + 20, ay + 10, SW, SH, zoom=Z * 1.035, rot=-0.05, strength=0.2, light=(ax - 900, ay + 150), radius=2300)
    frame(L(50) + 0.2, ax + 30, ay + 10, SW, SH, zoom=Z * 1.045, rot=-0.15, strength=0.2, light=(c1x + cw / 2, ay - 250), radius=2300)
    frame(E(50) - 0.1, ax + 35, ay + 5, SW, SH, zoom=Z * 1.05, rot=-0.2, strength=0.2, light=(c1x, ay), radius=2500)

    # ================================================================ B  the fight back: online, no late fees: 51-55
    bx, by = ctx.st(4, 1)
    t0b = L(51) - 0.6
    t_fight, t_hard, t_aug = W(51, "fight"), W(51, "Hard"), W(52, "August")
    t_jan, t_drop, t_co = W(53, "January"), W(53, "dropped"), W(53, "company")
    t_400, t_450, t_gave = W(54, "four"), W(54, "fifty"), W(55, "gave")
    ry = by - 280
    rail = add(DateRail(bx - 1740, bx + 1740, ry, t_fight - 0.05, F.RAIL_SPAN, h=150, year_size=110, wipe=0.7, events=[
        dict(d=RA["online"], t=t_aug - 0.02, label=F.DATES_04["online"], sub="BLOCKBUSTER ONLINE", side=-1, align="left", size=130),
        dict(d=RA["nofee"], t=t_jan - 0.02, label=F.DATES_04["nofee"], side=1, align="left", size=150)]))
    head("THE FIGHT BACK  ·  2004–2007", bx + 1740, by - 600, t_hard - 0.05, align="right")
    # the late fee (ch2's sticker) is dropped: Blockbuster copies Netflix's selling point (ch2 F's flip)
    add(Sticker(bx - 1400, by + 330, 215, t0b, text="LATE\nFEE", rot=-10, flip_t=t_drop - 0.08, back="ZERO\nLATE FEES", sfx=False,
                shake=False))
    add(Land(bx - 1110, by + 330, 220, 4500, t_co - 0.03, fmt=lambda v: F.STORES_NOFEE, align="left", spin_from=t0b))
    add(Txt("COMPANY-OPERATED US STORES", bx - 1110, by + 450, 100, t_co + 0.1, align="left", track=0.06, max_w=1000))
    # the fees it gave up: 4 to 4.5 cases (its own estimate), then hatched as a loss
    fx0, fbase = bx + 150, by + 620
    add(Land(fx0, by + 90, 220, F.BB_LATE_FEES_2005_EST[0], t_400 - 0.02, fmt=lambda v: F.FEES05_S, rgb=ACCENT, align="left",
             spin_from=t0b, hit=0.25))
    add(Txt(F.FEES05_NOTE, fx0, by + 200, 92, t0b, rgb=MUTE, align="left", track=0.07))
    fees = add(Tokens(fx0, fbase, "case", 5, 250, t0b, gap=50, ghost=(F.FEES05_TOK[1], t0b, t_400 + 0.5),
                      counts=[(t_400 - 0.05, F.FEES05_TOK[0], 0.5), (t_450 - 0.05, F.FEES05_TOK[1], 0.2)],
                      paint=[(0, 5, t_400 - 0.05, "accent"), (0, 5, t_gave, "loss")]))
    assert fx0 + fees.width() < bx + 1700 and fees.top_y() > by + 250
    add(Stamp("GIVEN UP", fx0 + fees.width() / 2, fbase - 150, size=170, rot=-7, t_in=t_gave - 0.03, rgb=ACCENT))
    note(F.SRC_B04 + "  ·  " + F.UNIT.replace("TOKEN", "CASE"), bx, by + 750, t0b)
    frame(L(51) + 0.45, bx + 0, by + 0, SW, SH, rot=0.1, strength=0.2, light=(bx, ry), radius=2800)
    frame(t_aug + 0.3, bx - 15, by + 0, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(bx - 1100, by - 500), radius=2300)
    frame(t_jan + 0.3, bx - 30, by + 10, SW, SH, zoom=Z * 1.035, rot=-0.05, strength=0.2, light=(bx - 1000, by + 100), radius=2300)
    frame(t_co + 0.3, bx - 35, by + 15, SW, SH, zoom=Z * 1.045, rot=-0.1, strength=0.2, light=(bx - 1100, by + 300), radius=2200)
    frame(L(54) + 0.3, bx + 10, by + 15, SW, SH, zoom=Z * 1.045, rot=-0.05, strength=0.2, light=(bx + 800, by + 300), radius=2300)
    frame(t_450 + 0.3, bx + 40, by + 15, SW, SH, zoom=Z * 1.055, rot=0.05, strength=0.2, light=(bx + 900, by + 400), radius=2200)
    frame(E(55) - 0.1, bx + 45, by + 20, SW, SH, zoom=Z * 1.065, rot=0.15, strength=0.2, light=(bx + 900, by + 400), radius=2300)

    # ================================================================ C  Total Access: lines 56-57
    cx, cy = ctx.st(4, 2)
    t0c = L(56) - 0.6
    t_nov, t_tot = W(56, "six"), W(56, "Total")
    t_rent, t_ret, t_free = W(57, "Rent"), W(57, "return"), W(57, "free")
    rail_header(cx, cy, L(56) - 0.8, dict(d=RA["total"], t=t_nov - 0.02, label=F.DATES_04["total"], size=120))
    add(Txt("TOTAL ACCESS", cx - 1740, cy - 380, 260, t_tot - 0.05, align="left", track=0.04))
    add(Txt("BLOCKBUSTER'S NEW PLAN", cx - 1740, cy - 260, 100, t_tot + 0.2, rgb=MUTE, align="left", track=0.07))
    iy = cy + 130
    add(Icon("screen", cx - 1180, iy, 560, t0c))
    add(Icon("home", cx, iy, 400, t0c + 0.1))
    add(Icon("store", cx + 1180, iy, 520, t0c + 0.2))
    a1 = add(CurveArrow((cx - 890, cy + 40), (cx - 250, cy + 40), t_rent - 0.08, bend=0.32, dur=0.45, width=16, head=64))
    a2 = add(CurveArrow((cx + 250, cy + 40), (cx + 890, cy + 40), t_ret - 0.08, bend=0.32, dur=0.45, width=16, head=64))
    a3 = add(CurveArrow((cx + 920, cy + 380), (cx + 250, cy + 380), t_free - 0.1, bend=0.3, dur=0.5, width=18, head=70, rgb=ACCENT))
    for arr, txt, t_, dy_, rgb_, sz in ((a1, "RENT ONLINE", t_rent, -95, INK, 110), (a2, "RETURN TO A STORE", t_ret, -95, INK, 110),
                                       (a3, "FREE RENTAL IN STORE", t_free, 160, ACCENT, 120)):
        mx, my = arr.mid()
        add(Txt(txt, mx, my + dy_, sz, t_ - 0.03, rgb=rgb_, track=0.06))
    note(F.SRC_B06 + "  ·  DRAWN FOR THIS VIDEO", cx, cy + 750, t0c)
    frame(L(56) + 0.45, cx + 0, cy + 0, SW, SH, rot=-0.1, strength=0.2, light=(cx - 300, cy - 400), radius=2600)
    frame(t_tot + 0.35, cx + 10, cy + 5, SW, SH, zoom=Z * 1.02, rot=-0.05, strength=0.2, light=(cx - 900, cy - 300), radius=2400)
    frame(t_rent + 0.3, cx + 15, cy + 10, SW, SH, zoom=Z * 1.03, rot=0.05, strength=0.2, light=(cx - 600, cy + 50), radius=2400)
    frame(t_ret + 0.3, cx + 25, cy + 15, SW, SH, zoom=Z * 1.04, rot=0.1, strength=0.2, light=(cx + 500, cy + 50), radius=2400)
    frame(E(57) - 0.1, cx + 30, cy + 20, SW, SH, zoom=Z * 1.05, rot=0.15, strength=0.2, light=(cx + 500, cy + 350), radius=2400)

    # ================================================================ D  it was working; the race; TAKE 2: 58-61
    dx, dy = ctx.st(4, 3)
    t0d = L(58) - 0.6
    t_work, t_end, t_22 = W(58, "working"), W(59, "end"), W(59, "two", nth=1)
    t_nf, t_63 = W(60, "Netflix"), W(60, "six")
    t_says, t_merge = W(61, "says"), W(61, "merger")
    rail_header(dx, dy, L(58) - 0.8, dict(d=RA["yearend06"], t=t_end - 0.02, label=F.YEAREND06, size=120, align="right"))
    xs, LS = dx - 1740, 2000.0                                      # the race track: 7M = 2000 px
    head("ONLINE SUBSCRIBERS", xs, dy - 420, t0d, align="left")
    lanes = ((dy - 220, "BLOCKBUSTER ONLINE", "case", F.BB_ONLINE_SUBS_2006, t_work, t_22 - t_work - 0.05, F.ONLINE06, t_22, INK, 200),
             (dy + 200, "NETFLIX", "disc", F.NF_SUBS[2006], t_nf - 0.05, t_63 - t_nf + 0.02, F.NFSUBS06, t_63, ACCENT, 230))
    for k, (ly, lab, kind, v, tb, db, vs, tv, vrgb, vsz) in enumerate(lanes):
        add(BigToken(xs + 50, ly - 90, 100, t0d + 0.1 * k, kind=kind, ghost=False, sweep=0.01, sfx=False))
        add(Txt(lab, xs + 130, ly - 50, 110, t0d + 0.1 * k, align="left", track=0.06))
        add(Block(xs, ly, xs + LS, ly + 200, t0d + 0.1 * k, dur=0.4, rgb=FILM, radius=24))           # the lane
        bl = LS * v / F.SUBS_SCALE
        add(Block(xs, ly, xs + bl, ly + 200, tb, dur=db, rgb=INK, radius=24, ease=(lambda u: u) if k == 0 else ease_out_cubic))
        add(Land(xs + bl + 50, ly + 175, vsz, v, tv - 0.02, fmt=lambda v_, s_=vs: s_, rgb=vrgb, align="left", spin_from=t0d, hit=0.3 if k else None))
    assert xs + LS * F.NF_SUBS[2006] / F.SUBS_SCALE + 50 + tw(F.NFSUBS06, 230, 0.03) < dx + 600
    note("SUBSCRIBERS: " + F.SRC_B06 + "  ·  " + F.SRC_N09, xs, dy + 665, t0d, align="left")
    note("TAKE 2: " + F.SRC_ANTIOCO, xs, dy + 765, L(61) - 0.3, align="left")
    # TAKE 2: his account of merger talks (a slate, never the timeline)
    rx_ = dx + 1170
    add(Slate(rx_, dy + 40, 1060, 480, t0d + 0.2, kicker="HIS ACCOUNT  ·  2007", title="TAKE 2", sub="PER JOHN ANTIOCO", t_clap=t_says - 0.03,
              rot=1.5, sub_rgb=INK, sizes=(0.15, 0.36, 0.16)))
    add(BigToken(rx_ - 230, dy + 430, 170, t0d + 0.3, kind="case", ghost=False, sweep=0.01, sfx=False))
    add(BigToken(rx_ + 230, dy + 430, 170, t0d + 0.35, kind="disc", ghost=False, sweep=0.01, sfx=False))
    add(Txt("+", rx_, dy + 480, 170, t_merge - 0.1, rgb=ACCENT))
    add(Txt("MERGER TALKS", rx_, dy + 660, 120, t_merge + 0.05, track=0.06))
    frame(L(58) + 0.45, dx + 0, dy + 0, SW, SH, rot=0.1, strength=0.2, light=(dx - 700, dy - 100), radius=2600)
    frame(t_end + 0.3, dx + 10, dy + 5, SW, SH, zoom=Z * 1.02, rot=0.05, strength=0.2, light=(dx - 400, dy - 300), radius=2600)
    frame(t_22 + 0.3, dx + 15, dy + 10, SW, SH, zoom=Z * 1.035, rot=0.0, strength=0.2, light=(dx - 900, dy - 150), radius=2300)
    frame(t_63 + 0.3, dx + 20, dy + 15, SW, SH, zoom=Z * 1.045, rot=-0.1, strength=0.2, light=(dx - 500, dy + 250), radius=2400)
    frame(t_says + 0.3, dx + 40, dy + 15, SW, SH, zoom=Z * 1.05, rot=-0.15, strength=0.2, light=(rx_, dy + 100), radius=2200)
    frame(E(61) - 0.1, dx + 50, dy + 20, SW, SH, zoom=Z * 1.06, rot=-0.2, strength=0.2, light=(rx_, dy + 300), radius=2200)

    # ================================================================ E  Watch Now: ~1,000 titles vs 70,000+: 62-63
    ex, ey = ctx.st(4, 4)
    t0e = L(62) - 0.6
    t_jan7, t_watch, t_str, t_free0 = W(62, "seven"), W(62, "Watch"), W(62, "streaming"), W(62, "no extra")
    t_1k, t_70 = W(63, "thousand"), W(63, "seventy")
    rail_header(ex, ey, L(62) - 0.8, dict(d=RA["watch"], t=t_jan7 - 0.02, label=F.DATES_04["watch"], size=120, align="right"))
    sx_ = ex - 880
    head("NETFLIX", sx_, ey + 610, t0e)
    add(Icon("screen", sx_, ey + 30, 1300, t0e, play_t=t_str - 0.05, text="WATCH NOW", text_t=t_watch - 0.05, text_size=110))
    add(Sticker(sx_ + 560, ey - 330, 175, t_free0 - 0.04, text=F.FREE_EXTRA.replace(" ", "\n"), rot=-10))
    # the titles as film frames (ONE FRAME = 1,000 TITLES), one scale
    tx0, tx1 = ex + 120, ex + 1690
    fcell, fgap = 95, 18
    add(Txt("STREAMING", tx0, ey - 330, 110, t0e, align="left", track=0.06))
    add(Land(tx1, ey - 330, 170, F.STREAM_TITLES, t_1k - 0.02, fmt=lambda v: F.STREAM_S, rgb=ACCENT, align="right", spin_from=t0e))
    add(Tokens(tx0, ey - 150, "frame", 14, fcell, t0e, gap=fgap, ghost=(F.STREAM_FRAMES, t0e, t_1k + 0.3),
               counts=[(t_1k - 0.05, F.STREAM_FRAMES, 0.2)]))
    add(Txt("DVD LIBRARY", tx0, ey - 20, 110, t0e, align="left", track=0.06))
    add(Land(tx1, ey - 20, 170, F.DVD_TITLES, t_70 - 0.02, fmt=lambda v: F.DVD_S, align="right", spin_from=t0e))
    lib = add(Tokens(tx0, ey + 600, "frame", 14, fcell, t0e, gap=fgap, ghost=(F.DVD_FRAMES, t0e, t_70 + 0.8),
                     counts=[(t_70 - 0.05, F.DVD_FRAMES, 0.8)]))
    assert tx0 + lib.width() < tx1 + 5 and lib.top_y() > ey + 20, (tx0 + lib.width(), lib.top_y())
    note(F.SRC_N07 + "  ·  " + F.TITLE_UNIT_S + "  ·  SCREEN DRAWN FOR THIS VIDEO", ex - 1740, ey + 750, t0e, align="left", max_w=3400)
    frame(L(62) + 0.45, ex + 0, ey + 0, SW, SH, rot=-0.1, strength=0.2, light=(ex + 400, ey - 500), radius=2800)
    frame(t_jan7 + 0.4, ex - 10, ey + 0, SW, SH, zoom=Z * 1.01, rot=-0.05, strength=0.2, light=(sx_, ey - 100), radius=2300)
    frame(t_watch + 0.3, ex - 20, ey + 5, SW, SH, zoom=Z * 1.025, rot=0.0, strength=0.18, light=(sx_, ey), radius=1900)
    frame(t_free0 + 0.3, ex - 25, ey + 5, SW, SH, zoom=Z * 1.035, rot=0.05, strength=0.18, light=(sx_ + 200, ey - 100), radius=1900)
    frame(L(63) + 0.35, ex + 10, ey + 5, SW, SH, rot=-0.1, strength=0.2, light=(ex + 900, ey - 200), radius=2300)
    frame(t_70 + 0.4, ex + 20, ey + 10, SW, SH, zoom=Z * 1.025, rot=-0.15, strength=0.2, light=(ex + 900, ey + 250), radius=2300)
    frame(E(63) - 0.1, ex + 25, ey + 15, SW, SH, zoom=Z * 1.035, rot=-0.2, strength=0.2, light=(ex + 900, ey + 200), radius=2400)

    # ================================================================ F  easy to dismiss; how disruption starts: 64-65
    fx, fy = ctx.st(4, 5)
    t0f = L(64) - 0.6
    t_tit, t_comp, t_dis = W(64, "titles"), W(64, "computer"), W(64, "dismiss")
    t_how, t_sm, t_wo, t_ch, t_try = W(65, "disruption"), W(65, "small"), W(65, "worse"), W(65, "cheap"), W(65, "try")
    lx_ = fx - 900
    add(Icon("screen", lx_, fy - 150, 1100, t0f, play_t=t0f, t_hi=t_comp - 0.05))
    add(Txt(F.STREAM_S + " TITLES", lx_, fy + 440, 200, t0f, track=0.04))
    add(PenMark("ellipse", lx_, fy + 375, 1050, 290, t_in=t_tit + 0.05, dur=0.45, width=14, seed=31, rgb=ACCENT))
    add(Veil(ctx.board, fx - 1800, fy - 760, fx - 60, fy + 760, t_dis - 0.05, strength=0.55, dur=0.6))
    head("HOW DISRUPTION STARTS", fx + 150, fy - 560, t_how - 0.1, align="left")
    tag_kw = dict(rgb=ACCENT_FILL, text_rgb=(255, 255, 255), align="left")
    for (txt, t_, ty_, sub) in (("SMALL", t_sm, fy - 380, F.STREAM_S + " VS " + F.DVD_S), ("WORSE", t_wo, fy - 40, "ON A PC SCREEN"),
                                ("CHEAP", t_ch, fy + 300, F.FREE_EXTRA)):
        add(Tag(txt, fx + 180, ty_, 190, t_ - 0.04, **tag_kw))
        add(Txt(sub, fx + 820, ty_ + 160, 104, t_ + 0.1, rgb=MUTE, align="left", track=0.06))
    add(Arrow((fx + 800, fy + 640), (fx + 2150, fy + 640), t_try - 0.1, dur=0.55, width=22, head=95, rgb=ACCENT, sfx=True))
    frame(L(64) + 0.45, lx_ + 20, fy - 20, 1300, 1250, zoom=1.2, rot=0.15, strength=0.16, light=(lx_, fy + 100), radius=1600)
    frame(t_dis - 0.1, lx_ + 30, fy - 15, 1300, 1250, zoom=1.23, rot=0.05, strength=0.16, light=(lx_, fy + 300), radius=1600)
    frame(L(65) + 0.35, fx + 0, fy + 5, SW, SH, rot=-0.05, strength=0.2, light=(fx + 700, fy - 300), radius=2400)
    frame(t_wo + 0.25, fx + 15, fy + 10, SW, SH, zoom=Z * 1.02, rot=-0.15, strength=0.2, light=(fx + 800, fy), radius=2300)
    frame(E(65) - 0.15, fx + 30, fy + 15, SW, SH, zoom=Z * 1.03, rot=-0.2, strength=0.2, light=(fx + 900, fy + 300), radius=2500)
