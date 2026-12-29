"""Chapter 4  IV · THE FALL  (lines 45-65: 2008 to 2012).  Reach 4 (y = 12,600), flowing RIGHT -> LEFT: stations 4A..4F at
x = 27,000, 21,600 ... 0 (ctx.st(4, k), k = 0..5 in visiting order), each a pale pine raft. The river stays calm; the
numbers carry the fall (no crash graphics, no mockery, no music swell).

Stations:
    A k=0  lines 45-46  2008 (lands on its year); 468 (violet, on "four hundred") MILLION PHONES SHIPPED · THE MOST IN ANY
                        YEAR; ≈ 15 EVERY SECOND (on "fifteen") · COMPUTED; a CONVEYOR BELT carrying GENERIC phones into a
                        crate at the TRUE 2008 rate (14.8 a second); right, 22 OCT 2008 (on "October") · 'THE FIRST PHONE
                        POWERED BY ANDROID' (T-Mobile's headline) · T-MOBILE G1 · IN US STORES; a strip of the 24 months
                        of 2007-2008: JAN 2007 (iPhone announced, 3F) marked grey, OCT 2008 lit violet on "October"
    B k=1  lines 47-49  THE MYTH: a plank 'NOKIA IGNORED / TOUCH SCREENS' struck through in violet and TOO SIMPLE sprayed on
                        "too simple"; a timeline 2004-2009 with three dots (7710 · IPHONE · 5800) and a bracket 26 MONTHS
                        EARLIER on "two years"; right, a GENERIC wide-screen device with a pen: NOKIA 7710 · ANNOUNCED 2 NOV
                        2004 (on "two years") · TOUCH SCREEN + PEN (RCR Wireless); a GENERIC touch slab: NOKIA 5800 · OCT
                        2008 (on "October") · 'FIRST TOUCH-PHONE' (the study) · ≈ 1½ YEARS LATE (on "year and a half") ·
                        THE RESEARCHERS' VIEW (INSEAD 2015). Drawn phones are generic, labelled so; model names in type only
    C k=2  line 50      SYMBIAN (software on Nokia's smartphones), SHARE OF ALL SMARTPHONES SOLD: three river GAUGE STAFFS
                        (0-100 %) filled violet to 52 % (2008, on "fifty-two"), 47 % (2009) and 38 % (2010, on "thirty-
                        eight"); a dashed level from 52 to the 2010 post; ≈ 15 POINTS LOWER · COMPUTED; Gartner
    D k=3  lines 51-53  P03 (STEPHEN ELOP · NOKIA CEO FROM 21 SEP 2010 · PHOTO: 2015, AS A MICROSOFT EXECUTIVE · credited;
                        nothing violet, no number near the face) beside THE MEMO: a printed page (RECREATION · MEMO TEXT AS
                        PUBLISHED BY ENGADGET · 8 FEB 2011) with ONLY the memo's words: "The battle of devices has now
                        become a war of ecosystems ..." (the sentence goes on: "...") highlighted on its words and "war of
                        ecosystems" looped violet; "We fell behind, we missed big trends, and we lost time." highlighted on
                        its words; FEB 2011 lands on "February"
    E k=4  lines 54-58  THE STUDY: a printed page (RECREATION · VUORI & HUY · 2016 · ADMINISTRATIVE SCIENCE QUARTERLY · 76
                        INTERVIEWS · ANONYMOUS) with its subtitle and the anonymous manager's keyboard-phones sentence
                        ("goddamn" cut with "...") highlighted on line 57 (the camera pushes into the page); right, THE
                        RESEARCHERS' FINDINGS as planks lit on their words: SHARED FEAR ("fear"), QUARTERLY TARGETS,
                        SHORT-TERM FOCUS ('temporal myopia'), BAD NEWS STAYED DOWN; line 58: 1B's ring A returns: OPEN
                        QUESTION A · ANSWERED · THE RESEARCHERS' ARGUMENT: NOT BLINDNESS · NOT COMPLACENCY · NOT INFERIOR
                        TECHNOLOGY (each lit on its word; never the voice's three words in a row)
    F k=5  lines 59-65  2011-2012 in six panels laid out on arrival and lit on their words: 11 FEB 2011 · WINDOWS PHONE
                        ('its principal smartphone strategy'); JOB CUTS ANNOUNCED as figures (ONE FIGURE = 1,000 JOBS):
                        ≈ 4,000 (APR 2011) and UP TO 10,000 (JUN 2012); the ten-phone row of 1A / 2C / 3C lit 3.9 (2008:
                        39 %) falling to 2.1 on "twenty-one": 21 % (2012, Strategy Analytics in Nokia's 20-F); SMARTPHONES
                        SHIPPED as two planks on one scale, 103.6 M (2010) and 35.1 M (2012), the missing two-thirds
                        dashed: −66 % (COMPUTED) on "two-thirds"; the PHONE UNIT's OPERATING PROFIT in 1A's logs (ONE LOG =
                        €100 MILLION): 2007 +75.84 logs, 2012 −11 logs left of the zero line, painted violet: −€1.1B on
                        "one point one"; SHARE PRICE · HELSINKI as two bars: −95 % on "ninety-five" (€28.60 Q4 2007 HIGH,
                        €1.33 Q3 2012 LOW) · PAST PRICES · NOT A FORECAST; sources and NOT ADJUSTED FOR INFLATION in a
                        footer; line 65: the camera eases back and the violet arrow goes out LEFT into the turn (U4 ->
                        the bend -> J5)
Every number comes from ctx.F (facts.py, stage-3 block). Facts land with Land (no roll; "?" before the word); logs, phones,
figures and gauge fills are pictures of a stated unit. Nothing here is added after E(65) + 0.4; scene.py adds the turn.
"""
import os

import kit
from kit import Txt
from engine import Print

from items import (ACCENT, ACCENT_DEEP, ACCENT_LT, DIMTXT, GHOST, INK, MUTE, Arrow, Bracket, Conveyor, Device, DocPage,
                   FallRow, Gauge, LitTxt, LogBoom, Loop, MonthStrip, People, Pins, Plank, Ring, Rule, Spray, Strike,
                   TimeAxis, Veil, VBars, wrap_words)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note = ctx.add, ctx.frame, ctx.head, ctx.note
    board = ctx.board
    SW, SH = ctx.SW, ctx.SH
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731
    SPIN = dict(spin_rgb=DIMTXT, accent=(160, 140, 108))
    warn = os.environ.get("L033_WARN")

    def fits(s_, size, maxw, font="cond", track=0.04):
        w_ = tw(s_, size, font, track)
        if warn and w_ > maxw:
            print(f"ch04 WIDTH {s_!r} {w_:.0f} > {maxw:.0f}")
        return w_

    def Land(*a, **k):
        return add(ctx.Land(*a, **k))

    def photo(key, x, y, w, aspect, t_in, rot=0.0):
        h = w / aspect
        add(Print(key, x, y, w, rot=rot, t_in=t_in, border=0.035, pin=False, sfx=False))
        add(Pins(x, y - h / 2 - w * 0.035, w, t_in, rot=rot))
        return h

    # ================================================================ A  2008: the most phones ever; Android: lines 45-46
    ax, ay = ctx.st(4, 0)
    t_lay = L(45) - 0.6
    t_08, t_ever, t_468, t_mil, t_15 = (W(45, "two thousand eight"), W(45, "ever"), W(45, "four hundred"),
                                        W(45, "million"), W(45, "fifteen"))
    t_oct, t_first, t_sale = W(46, "October"), W(46, "first"), W(46, "sale")
    lx = ax - 1760
    Land(lx, ay - 450, 330, 2008, t_08 - 0.05, fmt=lambda v: F.YEAR08_S, rgb=INK, font="sten", align="left",
         spin_from=t_lay, **SPIN)
    Land(lx, ay - 110, 330, F.UNITS08_N, t_468 - 0.05, fmt=lambda v: f"{F.UNITS08_N}", rgb=ACCENT_DEEP, font="fig",
         align="left", spin_from=t_lay, **SPIN)
    mx = lx + tw("468", 330, "fig", 0.03) + 50
    fits(F.UNITS08_LABEL_S, 104, ax + 250 - mx)
    add(LitTxt(F.UNITS08_LABEL_S, mx, ay - 205, 104, t_lay, t_mil, align="left", track=0.04))
    add(LitTxt(F.UNITS08_MOST_S, mx, ay - 100, 88, t_lay, t_ever, rgb=MUTE, align="left", track=0.05))
    Land(lx, ay + 85, 150, 15, t_15 - 0.05, fmt=lambda v: F.PER_SEC08_S, rgb=ACCENT_DEEP, font="cond", align="left",
         spin_from=t_lay, track=0.03, **SPIN)
    note(F.PER_SEC08_NOTE_S, lx, ay + 175, t_lay, size=80, align="left")
    note(F.UNITS08_SRC, lx, ay + 262, t_lay, size=80, align="left")
    add(Conveyor(lx + 560, lx + 1700, ay + 505, t_lay, F.CONVEYOR_RATE, pitch=190, belt_w=180, dir=-1))
    fits(F.CONVEYOR_S, 80, ax + 300 - (lx + 560))
    note(F.CONVEYOR_S, lx + 560, ay + 745, t_lay, size=80, align="left")
    rx = ax + 330
    Land(rx, ay - 450, 260, 2008, t_oct - 0.05, fmt=lambda v: F.G1_DATE_S, rgb=INK, font="sten", align="left",
         spin_from=t_lay, **SPIN)
    q1, q2 = F.G1_QUOTE_S.split(" POWERED")
    q2 = "POWERED" + q2
    add(LitTxt(q1, rx, ay - 305, 104, t_lay, t_first, align="left", track=0.04))
    add(LitTxt(q2, rx, ay - 195, 104, t_lay, t_first + 0.15, align="left", track=0.04))
    add(LitTxt(F.G1_WHAT_S, rx, ay - 85, 92, t_lay, t_sale, align="left", track=0.04))
    note(F.G1_SRC, rx, ay + 5, t_lay, size=80, align="left")
    ms = add(MonthStrip(rx, ay + 120, t_lay, years=(2007, 2008), cell=82, gap=12, size=84, label_w=215,
                        marks=[(2007, 1, t_lay + 0.25, False), (2008, 10, t_oct, True)]))
    fits(F.MONTHS_HEAD_S, 80, 1450)
    _, my2 = ms.cell_xy(2008, 1)
    add(Txt("JAN 2007 · " + F.IPHONE_MARK_S, rx, my2 + 175, 80, t_lay, rgb=MUTE, align="left", track=0.05))
    add(LitTxt("OCT 2008 · " + F.ANDROID_MARK_S, rx, my2 + 265, 80, t_lay, t_oct + 0.1, rgb=ACCENT_DEEP, dim_rgb=DIMTXT,
               align="left", track=0.05))
    frame(L(45) + 0.45, ax - 6, ay + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.24, radius=3200, light=(lx + 700, ay - 250))
    frame(t_468 + 0.3, ax - 3, ay + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.25, radius=3200, light=(lx + 700, ay - 150))
    frame(t_15 + 0.3, ax, ay, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3200, light=(lx + 900, ay + 350))
    frame(t_oct + 0.3, ax + 4, ay - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.26, radius=3200, light=(rx + 650, ay - 100))
    frame(E(46) - 0.15, ax + 6, ay - 3, SW, SH, zoom=0.91, rot=0.03, strength=0.26, radius=3200, light=(rx + 650, ay + 150))

    # ================================================================ B  the touch-screen myth: lines 47-49
    bx, by = ctx.st(4, 1)
    t_lay = L(47) - 0.6
    t_said, t_too, t_simple = W(47, "often said"), W(47, "too"), W(47, "simple")
    t_ann, t_pen, t_2y, t_ip = W(48, "announced"), W(48, "pen"), W(48, "two years"), W(48, "iPhone")
    t_first5, t_touch5, t_oct5, t_half, t_res = (W(49, "first"), W(49, "touch"), W(49, "October"), W(49, "year and a half"),
                                                 W(49, "researchers"))
    lx = bx - 1760
    head(F.MYTH_HEAD_S, lx, by - 650, t_lay, size=96, align="left")
    pw_, ph_ = 1600, 400
    pcx, pcy = lx + pw_ / 2, by - 345
    add(Plank(pcx, pcy, pw_, ph_, t_lay, "", lit_t=t_said, size=40, sfx=True))
    y1, y2 = pcy - 25, pcy + 125
    add(LitTxt(F.MYTH_L1_S, lx + 110, y1, 140, t_lay, t_said, align="left", track=0.04))
    add(LitTxt(F.MYTH_L2_S, lx + 110, y2, 140, t_lay, t_said + 0.1, align="left", track=0.04))
    for yy, s_ in ((y1, F.MYTH_L1_S), (y2, F.MYTH_L2_S)):
        add(Strike(lx + 80, lx + 110 + tw(s_, 140) + 40, yy - 48, t_too + 0.02, width=20, rgb=ACCENT, dur=0.25))
    add(Spray(F.TOO_SIMPLE_S, lx + 40, by + 60, 210, t_simple - 0.08, rot=-3, align="left", dur=0.35))
    tl = add(TimeAxis(lx + 90, lx + 1560, by + 545, 2004.0, 2009.0, t_lay, years=F.TL_YEARS, size=80,
                      dots=[(2004 + 10 / 12, t_2y, True), (2007 + 0.3 / 12, t_lay + 0.3, False),
                            (2008 + 9 / 12, t_oct5, True)]))
    x77, xip, x58 = tl.px(2004 + 10 / 12), tl.px(2007 + 0.3 / 12), tl.px(2008 + 9 / 12)
    add(LitTxt("7710", x77, by + 480, 84, t_lay, t_2y, rgb=ACCENT_DEEP, align="center", track=0.04))
    add(Txt(F.TL_IPHONE_S, xip, by + 480, 84, t_lay, rgb=MUTE, align="center", track=0.04))
    add(LitTxt("5800", x58, by + 480, 84, t_lay, t_oct5, rgb=ACCENT_DEEP, align="center", track=0.04))
    add(Bracket(x77, xip, by + 375, t_2y + 0.05, tick=36, width=10))
    Land((x77 + xip) / 2, by + 340, 84, 26, t_2y + 0.1, fmt=lambda v: F.MONTHS_7710_S, rgb=ACCENT_DEEP, font="cond",
         spin_from=t_lay, track=0.04, **SPIN)
    dvx = bx + 270
    rx = bx + 540
    add(Device(dvx, by - 480, 440, 230, t_lay, kind="penslab", lit_t=t_ann, ring=False))
    add(LitTxt(F.T7710_NAME_S, rx, by - 560, 130, t_lay, t_ann, align="left", track=0.03))
    fits(F.T7710_DATE_S, 92, bx + 1780 - rx)
    Land(rx, by - 440, 92, 2004, t_2y - 0.05, fmt=lambda v: F.T7710_DATE_S, rgb=INK, font="cond", align="left",
         spin_from=t_lay, track=0.04, **SPIN)
    add(LitTxt(F.T7710_WHAT_S, rx, by - 330, 92, t_lay, t_pen, align="left", track=0.04))
    note(F.T7710_SRC, rx, by - 235, t_lay, size=80, align="left")
    add(Device(dvx, by + 250, 210, 400, t_lay, kind="slab", lit_t=t_first5, ring=True))
    add(LitTxt(F.T5800_NAME_S, rx, by - 20, 130, t_lay, t_first5, align="left", track=0.03))
    Land(rx, by + 100, 120, 2008, t_oct5 - 0.05, fmt=lambda v: F.T5800_DATE_S, rgb=INK, font="cond", align="left",
         spin_from=t_lay, track=0.03, **SPIN)
    fits(F.T5800_STUDY_S, 80, bx + 1780 - rx, track=0.04)
    add(LitTxt(F.T5800_STUDY_S, rx, by + 195, 80, t_lay, t_touch5, rgb=MUTE, align="left", track=0.04))
    Land(rx, by + 360, 130, 1.5, t_half - 0.05, fmt=lambda v: F.T5800_LATE_S, rgb=ACCENT_DEEP, font="cond", align="left",
         spin_from=t_lay, track=0.03, **SPIN)
    fits(F.T5800_WHO_S, 80, bx + 1780 - rx)
    add(LitTxt(F.T5800_WHO_S, rx, by + 455, 80, t_lay, t_res, rgb=MUTE, align="left", track=0.05))
    fits(F.SHAPES4_S, 80, bx + 1780 - (bx + 100))
    note(F.SHAPES4_S, bx + 100, by + 735, t_lay, size=80, align="left")
    frame(L(47) + 0.45, bx - 6, by + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.24, radius=3200, light=(lx + 800, by - 300))
    frame(t_simple + 0.3, bx - 3, by + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.25, radius=3200, light=(lx + 800, by - 100))
    frame(t_2y + 0.3, bx, by, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3200, light=(bx + 400, by - 300))
    frame(t_oct5 + 0.3, bx + 4, by - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.26, radius=3200, light=(bx + 600, by + 250))
    frame(E(49) - 0.15, bx + 6, by - 3, SW, SH, zoom=0.91, rot=0.03, strength=0.26, radius=3200, light=(bx + 400, by + 250))

    # ================================================================ C  Symbian 52% -> 38% (Gartner): line 50
    cx, cy = ctx.st(4, 2)
    t_lay = L(50) - 0.6
    t_sym, t_soft, t_52, t_smart, t_and, t_38 = (W(50, "Symbian"), W(50, "software"), W(50, "fifty-two"),
                                                 W(50, "smartphones"), W(50, "and"), W(50, "thirty-eight"))
    gxs = (cx - 1440, cx - 960, cx - 480)
    gbase, gh = cy + 560, 1080
    steps = ((t_52 - 0.1, 52.4), (t_and, 46.9), (t_38 - 0.1, 37.6))
    gs = []
    for i, (gx, (ts, pct), (yr, _v)) in enumerate(zip(gxs, steps, F.SYM_PTS)):
        g = add(Gauge(gx, gbase, gh, t_lay, steps=[(ts, pct)], w=110, numbers=(i == 0), size=80))
        gs.append(g)
        add(Txt(str(yr), gx, gbase + 145, 96, t_lay, rgb=INK, align="center", track=0.04))
    for i, (g, (ts, pct), (yr, v)) in enumerate(zip(gs, steps, F.SYM_PTS)):
        big = i != 1
        sz_ = 170 if big else 120
        Land(g.x + 95, g.py(pct) + sz_ * 0.35, sz_, v, ts + 0.05, fmt=lambda vv, _s=F.SYM_VALS_S[yr]: _s,
             rgb=ACCENT_DEEP if big else INK, font="fig", align="left", spin_from=t_lay, **SPIN)
    add(Rule((gxs[0] + 110 + tw(F.SYM_VALS_S[2008], 170, "fig", 0.03), gs[0].py(52.4)), (gxs[2] + 70, gs[0].py(52.4)), t_38 + 0.15, dur=0.4, width=8, rgb=ACCENT,
             dash=(30, 22)))
    rx = cx + 60
    add(LitTxt(F.SYM_NAME_S, rx, cy - 430, 230, t_lay, t_sym, align="left", track=0.04))
    fits(F.SYM_SUB_S, 96, 1720)
    add(LitTxt(F.SYM_SUB_S, rx, cy - 300, 96, t_lay, t_soft, rgb=MUTE, align="left", track=0.05))
    add(LitTxt(F.SYM_HEAD_S, rx, cy - 110, 100, t_lay, t_smart, align="left", track=0.04))
    add(Txt(F.SYM_DROP_S, rx, cy + 90, 110, t_38 + 0.2, rgb=ACCENT_DEEP, align="left", track=0.04))
    note(F.SYM_GAUGE_S, rx, cy + 470, t_lay, size=80, align="left")
    s1, s2 = "GARTNER, VIA TECHCRUNCH (23 FEB 2010)", "AND COMPUTERWORLD (9 FEB 2011)"
    note(s1, rx, cy + 565, t_lay, size=80, align="left")
    note(s2, rx, cy + 655, t_lay, size=80, align="left")
    frame(L(50) + 0.45, cx - 5, cy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.24, radius=3200, light=(rx + 600, cy - 300))
    frame(t_52 + 0.25, cx - 1, cy + 1, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(gxs[0] + 200, cy))
    frame(t_38 + 0.3, cx + 3, cy - 1, SW, SH, zoom=0.90, rot=0.02, strength=0.25, radius=3200, light=(gxs[2], cy + 50))
    frame(E(50) - 0.15, cx + 6, cy - 3, SW, SH, zoom=0.905, rot=0.03, strength=0.26, radius=3200, light=(cx, cy))

    # ================================================================ D  the memo, Feb 2011 (P03 beside it): lines 51-53
    dx, dy = ctx.st(4, 3)
    t_lay = L(51) - 0.6
    t_feb, t_chief, t_st, t_wrote = W(51, "February"), W(51, "chief"), W(51, "Stephen"), W(51, "wrote")
    t_bat, t_war, t_eco = W(52, "battle"), W(52, "war"), W(52, "ecosystems")
    t_we, t_big, t_and2 = W(53, "We fell"), W(53, "big"), W(53, "and", nth=1)
    lx = dx - 1780
    pw3 = 1240
    ph3 = photo("P03", lx + pw3 / 2, dy - 265, pw3, 820 / 683, t_lay, rot=-0.6)
    ytop = dy - 265 + ph3 / 2 + 140
    add(LitTxt(F.ELOP_NAME_S, lx, ytop, 110, t_lay, t_st, align="left", track=0.04))
    add(LitTxt(F.ELOP_ROLE_S, lx, ytop + 100, 96, t_lay, t_chief, align="left", track=0.04))
    note(F.P03_LABEL_S[0], lx, ytop + 192, t_lay, size=80, align="left")
    note(F.P03_LABEL_S[1], lx, ytop + 274, t_lay, size=80, align="left")
    pw, phh, psz, hs = 1940, 1220, 70, 66
    pcx, pcy = dx + 770, dy + 110
    lines = [None, F.MEMO_ECO_LINES[0], F.MEMO_ECO_LINES[1], None, None, F.MEMO_FELL_LINES[0], F.MEMO_FELL_LINES[1]]
    hi = [(1, t_bat - 0.1), (2, t_war - 0.05), (5, t_we - 0.1), (6, t_and2 - 0.1)]
    pg = add(DocPage(pcx, pcy, pw, phh, t_lay, lines, size=psz, header=F.MEMO_HEAD_S, footer="", hi=hi, at=0, rows=8,
                     rot=0.0, hsize=hs, sfx=True, hi_dur=0.5))
    add(Pins(pcx, pcy - phh / 2, pw, t_lay))
    fl = pcx - pw / 2 + pw * 0.09
    fits(F.MEMO_SRC_S, hs, pw * 0.82)
    add(Txt(F.MEMO_FOOT_S, fl, pcy + phh / 2 - hs * 2.1, hs, t_lay, rgb=MUTE, align="left", track=0.05))
    add(Txt(F.MEMO_SRC_S, fl, pcy + phh / 2 - hs * 0.8, hs, t_lay, rgb=MUTE, align="left", track=0.05))
    ex0, ey0 = pg.line_xy(2)
    ww = tw("war of ecosystems", psz, "serif", 0.0)
    add(Loop(ex0 - 26, ey0 - psz * 0.98, ex0 + ww + 12, ey0 + psz * 0.36, t_eco + 0.1, radii=(36, 36, 36, 36), width=10,
             dur=0.4, z=40))
    Land(pcx - pw / 2, pcy - phh / 2 - 105, 200, 2011, t_feb - 0.05, fmt=lambda v: F.MEMO_DATE_S, rgb=INK, font="sten",
         align="left", spin_from=t_lay, **SPIN)
    frame(L(51) + 0.45, dx - 5, dy + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(dx - 900, dy - 150))
    frame(t_wrote + 0.2, dx - 2, dy + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(dx + 200, dy - 200))
    frame(t_war + 0.2, dx + 2, dy, SW, SH, zoom=0.90, rot=0.01, strength=0.27, radius=3000, light=(pcx, dy - 200))
    frame(t_we + 0.2, dx + 5, dy - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.28, radius=3000, light=(pcx, dy + 150))
    frame(E(53) - 0.15, dx + 7, dy - 3, SW, SH, zoom=0.91, rot=0.03, strength=0.28, radius=3000, light=(pcx, dy + 150))

    # ================================================================ E  the study; OPEN QUESTION A answered: lines 54-58
    ex, ey = ctx.st(4, 4)
    t_lay = L(54) - 0.6
    t_study, t_76, t_fear = W(54, "study"), W(54, "seventy-six"), W(54, "fear")
    t_afraid, t_qt, t_wrote2 = W(55, "afraid"), W(55, "quarterly"), W(55, "researchers")
    t_short, t_bad = W(56, "Short-term"), W(56, "bad news")
    t_kb, t_one, t_touch = W(57, "Keyboard"), W(57, "one manager"), W(57, "touch phones")
    t_so, t_argue, t_blind, t_comp, t_weak = (W(58, "So"), W(58, "argue"), W(58, "blindness"), W(58, "complacency"),
                                              W(58, "weaker"))
    pw, phh, psz, hs = 1600, 1520, 68, 66
    pcx, pcy = ex - 980, ey - 20
    qlines = wrap_words(res, "\u201c" + F.Q_KEYS_PAGE + "\u201d", psz, pw * 0.82, "serif")
    lines = ["", F.STUDY_TITLE_S, None] + qlines + ["", None, None]
    q0 = 3
    nq = len(qlines)
    hi = [(q0 + j, t_kb - 0.15 + (t_touch - t_kb) * j / max(1, nq - 1) * 0.92) for j in range(nq)]
    pg = add(DocPage(pcx, pcy, pw, phh, t_lay, lines, size=psz, header=F.STUDY_PAGE_HEAD_S, footer=F.STUDY_PAGE_FOOT_S,
                     hi=hi, at=0, rows=len(lines), rot=0.0, hsize=hs, sfx=True, hi_dur=0.45))
    add(Pins(pcx, pcy - phh / 2, pw, t_lay))
    l0x, l0y = pg.line_xy(0)
    add(Txt(F.STUDY_PAGE_HEAD2_S, l0x, l0y, 70, t_lay, rgb=MUTE, align="left", track=0.05))
    wx, wy = pg.line_xy(q0 + nq)
    add(LitTxt(F.Q_KEYS_WHO_S, wx, wy, 70, t_lay, t_one, rgb=MUTE, align="left", track=0.05))
    rx = ex - 100
    head(F.FIND_HEAD_S, rx, ey - 690, t_lay, size=92, align="left")
    plw, plh = 1600, 172
    ys = (ey - 535, ey - 345, ey - 155, ey + 35)
    lits = (t_fear, t_qt, t_short, t_bad)
    for k, ((txt, sub), yy, tl_) in enumerate(zip(F.FIND_S, ys, lits)):
        add(Plank(rx + plw / 2 + (80 if k % 2 else 0), yy, plw, plh, t_lay, txt, sub=sub, lit_t=tl_, size=100, sub_size=70))
    ay_ = ey + 255
    add(Ring(rx + 66, ay_ - 34, 66, t_so - 0.05, width=10, dur=0.35, rgb=ACCENT))
    Land(rx + 66, ay_ + 2, 96, 0, t_so - 0.1, fmt=lambda v: "A", rgb=ACCENT_DEEP, font="sten")
    fits(F.LOOP_A_ANS_S[0], 110, 1880 - 170)
    add(LitTxt(F.LOOP_A_ANS_S[0], rx + 170, ay_, 110, t_lay, t_so, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left",
               track=0.04))
    add(LitTxt(F.ARGUE_HEAD_S, rx, ay_ + 115, 96, t_lay, t_argue, align="left", track=0.04))
    add(LitTxt(F.ARGUE_S[0], rx, ay_ + 240, 110, t_lay, t_blind, rgb=ACCENT_DEEP, align="left", track=0.04))
    add(LitTxt(F.ARGUE_S[1], rx + tw(F.ARGUE_S[0], 110) + 90, ay_ + 240, 110, t_lay, t_comp, rgb=ACCENT_DEEP, align="left",
               track=0.04))
    add(LitTxt(F.ARGUE_S[2], rx, ay_ + 360, 110, t_lay, t_weak, rgb=ACCENT_DEEP, align="left", track=0.04))
    note(F.FIND_SRC_S, rx, ay_ + 450, t_lay, size=80, align="left", track=0.03)
    frame(L(54) + 0.45, ex - 5, ey + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(pcx, ey - 300))
    frame(t_fear + 0.25, ex - 2, ey + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(rx + 800, ey - 500))
    frame(t_qt + 0.3, ex + 1, ey, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3200, light=(rx + 800, ey - 300))
    frame(t_bad + 0.3, ex + 3, ey - 1, SW, SH, zoom=0.90, rot=0.01, strength=0.25, radius=3200, light=(rx + 800, ey))
    # line 57: a gentle push toward the page (zoom 0.95: every text stays wholly in frame)
    qx, qy = pg.line_xy(q0 + 2)
    frame(t_kb + 0.3, ex - 85, ey + 22, SW, SH, zoom=0.93, rot=-0.01, strength=0.30, radius=2000, light=(pcx, qy))
    frame(E(57) - 0.1, ex - 90, ey + 25, SW, SH, zoom=0.935, rot=0.0, strength=0.30, radius=2000, light=(pcx, qy))
    frame(t_so + 0.55, ex + 5, ey - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.27, radius=3000, light=(rx + 800, ay_ + 200))
    frame(E(58) - 0.15, ex + 7, ey - 3, SW, SH, zoom=0.91, rot=0.03, strength=0.27, radius=3000, light=(rx + 800, ay_ + 200))

    # ================================================================ F  2011-2012 in six panels: lines 59-65
    fx, fy = ctx.st(4, 5)
    t_lay = L(59) - 0.6
    t_feb2, t_win, t_sm = W(59, "February"), W(59, "Windows"), W(59, "smartphones")
    t_4k, t_10k, t_cuts = W(60, "four thousand"), W(60, "ten thousand"), W(60, "job cuts")
    t_all, t_21 = W(61, "all phones"), W(61, "twenty-one")
    t_ship, t_23 = W(62, "shipments"), W(62, "two-thirds")
    t_lost, t_11 = W(63, "lost"), W(63, "one point one")
    t_price, t_95 = W(64, "share price"), W(64, "ninety-five")
    t_q = W(65, "question")
    # top row: A Windows Phone · B job cuts · C all phones
    ax0, bx0, cx0 = fx - 1780, fx - 560, fx + 620
    Land(ax0, fy - 600, 200, 2011, t_feb2 - 0.05, fmt=lambda v: F.WP_DATE_S, rgb=INK, font="sten", align="left",
         spin_from=t_lay, **SPIN)
    add(LitTxt(F.WP_S, ax0, fy - 470, 120, t_lay, t_win, align="left", track=0.04))
    wq1, wq2 = "'ITS PRINCIPAL", "SMARTPHONE STRATEGY'"
    assert wq1 + " " + wq2 == F.WP_QUOTE_S
    add(LitTxt(wq1, ax0, fy - 375, 84, t_lay, t_sm, rgb=INK, align="left", track=0.04))
    add(LitTxt(wq2, ax0, fy - 285, 84, t_lay, t_sm + 0.1, rgb=INK, align="left", track=0.04))
    note(F.WP_SRC, ax0, fy - 195, t_lay, size=80, align="left")
    head(F.JOBS_HEAD_S, bx0, fy - 700, t_lay, size=88, align="left")
    ps = 120
    add(People(bx0, fy - 650, F.JOBS_A_N, 2, ps, 16, t_lay, steps=[(t_4k, F.JOBS_A_N)]))
    pbx = bx0 + 460
    add(People(pbx, fy - 650, F.JOBS_B_N, 5, ps, 16, t_lay, steps=[(t_10k, F.JOBS_B_N)]))
    Land(bx0, fy - 270, 110, 4000, t_4k - 0.05, fmt=lambda v: F.JOBS_A_S[0], rgb=ACCENT_DEEP, font="cond", align="left",
         spin_from=t_lay, track=0.03, **SPIN)
    add(Txt(F.JOBS_A_S[1], bx0, fy - 185, 80, t_lay, rgb=MUTE, align="left", track=0.05))
    upto, n10 = F.JOBS_B_S[0].split(" ", 2)[:2], F.JOBS_B_S[0].split(" ")[-1]          # "UP TO" + "10,000" (two strings)
    upto = " ".join(upto)
    add(Txt(upto, pbx, fy - 270, 84, t_lay, rgb=ACCENT_DEEP, align="left", track=0.04))
    Land(pbx + tw(upto, 84) + 30, fy - 270, 110, 10000, t_10k - 0.05, fmt=lambda v: n10, rgb=ACCENT_DEEP, font="cond",
         align="left", spin_from=t_lay, track=0.03, **SPIN)
    add(Txt(F.JOBS_B_S[1], pbx, fy - 185, 80, t_lay, rgb=MUTE, align="left", track=0.05))
    note(F.JOBS_UNIT_S, bx0, fy - 100, t_lay, size=80, align="left")
    fits(F.ALLPH_HEAD_S, 84, 1140)
    head(F.ALLPH_HEAD_S, cx0, fy - 700, t_lay, size=84, align="left")
    add(FallRow(cx0 + 290, fy - 440, 10, t_lay, [(t_lay + 0.2, F.LIT_2008), (t_21, F.LIT_2012)], w=92, h=190, gap=24, cols=5))
    gx_ = cx0 + 660
    add(Txt(F.ALLPH_2008_S, gx_, fy - 560, 88, t_lay, rgb=MUTE, align="left", track=0.04))
    Land(gx_, fy - 355, 220, 21, t_21 - 0.05, fmt=lambda v: F.ALLPH_2012_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    add(LitTxt(F.ALLPH_2012_YEAR_S, gx_, fy - 260, 88, t_lay, t_21 + 0.1, align="left", track=0.04))
    note(F.ALLPH_SRC_S[0].replace("NOKIA'S OWN ESTIMATE", "NOKIA'S ESTIMATE"), cx0, fy - 175, t_lay, size=80, align="left")
    note(F.ALLPH_SRC_S[1].replace(", IN NOKIA'S 20-F", ""), cx0, fy - 95, t_lay, size=80, align="left")
    # bottom row: A smartphones · B the phone unit's profit in logs · C the share price
    ax1, bx1, cx1 = fx - 1780, fx - 740, fx + 760
    head(F.SMART_HEAD_S, ax1, fy + 65, t_lay, size=88, align="left")
    k_s = 900 / F.SMART_DEVICES_M[2010]
    w10, w12 = F.SMART_DEVICES_M[2010] * k_s, F.SMART_DEVICES_M[2012] * k_s
    add(Plank(ax1 + w10 / 2, fy + 195, w10, 130, t_lay, F.SMART_2010_SH, lit_t=t_lay + 0.2, size=96, sfx=False))   # (stage 4)
    add(Plank(ax1 + w12 / 2, fy + 365, w12, 130, t_lay, "", lit_t=t_ship, size=60))
    add(Loop(ax1 + w12 + 10, fy + 300, ax1 + w10, fy + 430, t_23 - 0.05, radii=(10, 10, 10, 10), width=8, rgb=ACCENT,
             dash=(26, 18), dur=0.35))
    add(LitTxt(F.SMART_2012_SH, ax1 + w12 + 45, fy + 398, 92, t_lay, t_ship, align="left", track=0.04))   # (stage 4: inside its loop)
    Land(ax1, fy + 590, 180, 66, t_23 - 0.05, fmt=lambda v: F.SMART_FALL_PCT_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    add(Txt(F.SMART_NOTE_S, ax1 + tw("−66%", 180, "fig", 0.03) + 40, fy + 585, 80, t_23 + 0.1, rgb=MUTE, align="left",
            track=0.05))
    head(F.DSL_HEAD_S, bx1, fy + 65, t_lay, size=88, align="left")
    note(F.UNIT_LOG, bx1, fy + 150, t_lay, size=80, align="left")
    k_ = 0.46
    PITCH, D_, LEN, BG = 29.0 * k_, 25.0 * k_, 130.0, 22.0 * k_
    zx = bx1 + 375
    r07, r12 = fy + 265, fy + 440
    add(Txt("2007", bx1, r07 + 30, 84, t_lay, rgb=INK, align="left", track=0.04))
    add(Txt("2012", bx1, r12 + 30, 84, t_lay, rgb=INK, align="left", track=0.04))
    b07 = add(LogBoom(zx + 14, r07, F.DSL_LOGS[2007], t_lay, fill_t=t_lay, fill_dur=0.0, pitch=PITCH, d=D_, length=LEN,
                      bgap=BG, sfx=False))
    n12 = -F.DSL_LOGS[2012]
    w12l = (n12 - 1) * PITCH + D_ + int((n12 - 1) // 10) * BG
    b12 = add(LogBoom(zx - 14 - w12l, r12, n12, t_lay, fill_t=t_lost, fill_dur=0.0, pitch=PITCH, d=D_, length=LEN, bgap=BG,
                      faint=0.2, marks=[(0, 10, t_11 - 0.1)]))
    add(Rule((zx, fy + 185), (zx, fy + 520), t_lay, dur=0.01, width=8, rgb=INK))
    add(Txt(F.DSL_2007_S, b07.x_at(F.DSL_LOGS[2007] - 1) + D_ / 2, r07 - LEN / 2 - 22, 84, t_lay, rgb=MUTE, align="right",
            track=0.04))
    Land(zx + 60, r12 + 70, 200, -1.1, t_11 - 0.05, fmt=lambda v: F.DSL_2012_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    fits(F.PRICE_HEAD_S, 84, fx + 1780 - cx1)
    head(F.PRICE_HEAD_S, cx1, fy + 65, t_lay, size=84, align="left")
    kp = 340 / F.PRICE_HI
    add(VBars(fx + 1350, fx + 1760, fy + 515, [(fx + 1460, F.PRICE_HI * kp, t_lay + 0.2, INK),
                                               (fx + 1660, F.PRICE_LO * kp, t_price, ACCENT)], t_lay, w=120))
    add(Txt(F.PRICE_HI_S.split(" · ")[0], fx + 1460, fy + 515 - F.PRICE_HI * kp - 30, 88, t_lay, rgb=INK, align="center",
            track=0.03))
    add(LitTxt(F.PRICE_LO_S.split(" · ")[0], fx + 1655, fy + 515 - F.PRICE_LO * kp - 40, 88, t_lay, t_price,
               align="center", track=0.03))
    Land(cx1, fy + 330, 220, 95, t_95 - 0.05, fmt=lambda v: F.PRICE_FALL4_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    add(Txt(F.PRICE_HI_S.split(" · ")[1], cx1, fy + 430, 80, t_lay, rgb=INK, align="left", track=0.04))
    add(LitTxt(F.PRICE_LO_S.split(" · ")[1], cx1, fy + 515, 80, t_lay, t_price, align="left", track=0.04))
    add(Txt(F.PRICE_NOTE_S, fx + 1780 - tw(F.PRICE_NOTE_S, 80, "cond", 0.05), fy + 598, 80, t_lay, rgb=MUTE, align="left",
            track=0.05))
    foot1 = F.FOOT4F_S                                                   # (stage 4: the 2012 share's source is in its panel)
    foot2 = F.NOMINAL + " · PHONE UNIT = DEVICES & SERVICES"
    fits(foot1, 80, 3560)
    note(foot1, fx - 1780, fy + 680, t_lay, size=80, align="left")
    note(foot2, fx - 1780, fy + 756, t_lay, size=80, align="left")
    add(Arrow((fx - 1500, fy + 860), (fx - 2700, fy + 860), E(65) - 0.05, dur=0.5, width=22, head=90, rgb=ACCENT_LT))
    add(Veil(board, fx - 2000, fy - 960, fx + 2000, fy + 960, E(65) + 0.05, strength=0.30))
    frame(L(59) + 0.45, fx - 6, fy + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.22, radius=3300, light=(ax0 + 500, fy - 400))
    frame(t_win + 0.3, fx - 4, fy + 3, SW, SH, zoom=0.892, rot=-0.02, strength=0.23, radius=3300, light=(ax0 + 500, fy - 400))
    frame(t_4k + 0.2, fx - 2, fy + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.23, radius=3300, light=(bx0 + 500, fy - 400))
    frame(t_21 + 0.2, fx, fy + 1, SW, SH, zoom=0.897, rot=0.0, strength=0.23, radius=3300, light=(cx0 + 550, fy - 400))
    frame(t_23 + 0.2, fx + 2, fy, SW, SH, zoom=0.90, rot=0.01, strength=0.23, radius=3300, light=(ax1 + 500, fy + 350))
    frame(t_11 + 0.2, fx + 3, fy - 1, SW, SH, zoom=0.902, rot=0.015, strength=0.23, radius=3300, light=(bx1 + 700, fy + 350))
    frame(t_95 + 0.2, fx + 4, fy - 2, SW, SH, zoom=0.904, rot=0.02, strength=0.23, radius=3300, light=(cx1 + 500, fy + 350))
    frame(t_q, fx + 2, fy, SW, SH, zoom=0.895, rot=0.01, strength=0.18, radius=3800, light=(fx, fy))
    frame(E(65) - 0.15, fx, fy + 2, SW, SH, zoom=0.89, rot=0.0, strength=0.16, radius=3900, light=(fx - 600, fy + 200))
