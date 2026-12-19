"""Chapter 2  THE $427M BET  (lines 17-27).  Entry 2 of the ledger (y = 3000); the camera reads it LEFT -> RIGHT.

Stations (ctx.st(2, k), k = 0..5, left to right):
    A k=0  lines 17-18  DEC 20, 1996 (black ink); Apple's campus (P02, a later photo) with a black name bar CEO: GIL AMELIO
                        on "Gil"; a black arrow DEAL on "agreed" to an index card NeXT (APPLE'S TARGET) on "buy"/"Next";
                        Steve Jobs (P07, A LATER PHOTO) on "Steve", FOUNDER: STEVE JOBS on "started"; a black ink stamp
                        CLOSED on the arrow on "closed", FEB 4, 1997 on "February"
    B k=1  lines 19-21  line 19 is a CLOSE-UP (zoom 1.2) on a paper price tag $400M (HEADLINE · DEC 1996; "?" until
                        "four") on a string to a dashed pencil line at $400M; line 20 pulls back to THE PRICE on one scale
                        (4.4 px per $1M): the headline as an empty dashed bar; on
                        "four hundred" the real bar grows to the line, on "twenty-seven" it runs past it: $427M FULL COST,
                        +$27M in red; CASH TO OWNERS · $319M (white in the black part) on "cash", the other parts in the
                        source note; line 21: a red bracket over $375M of it on "three", and on "written" a red hatched
                        block of $375M grows under the bar: WRITTEN OFF, IN-PROCESS R&D, CHARGED IN JAN–MAR 1997
    C k=2  line 22      THE MEMORABLE MOVE: the hatched $375M block rides along with the camera from B into C, where it
                        becomes the first part of the quarter's loss on the SAME scale; $155M (restructuring) lands on
                        "charge", the rest on "lost": −$708M (red, "?" until "seven"), NET LOSS · ONE QUARTER; three month
                        squares JAN FEB MAR fill red on "three months"
    D k=3  lines 23-24  WHAT THE $427M BOUGHT: two account tabs SOFTWARE (on "Software") and PEOPLE (on "people"); the
                        NEXTSTEP card (the plan of Dec 1996: parts of it go into Mac OS); index cards Avie Tevanian
                        (software chief, from NeXT; a black arrow to NEXTSTEP on "run") and Jon Rubinstein (hardware
                        chief, ex-NeXT, joined Feb 1997) on their names
    E k=4  line 25      AMELIO'S TEAM, BEFORE THE DEAL: the Gil Amelio card; arrows HIRED -> Fred Anderson (CFO, joined
                        April 1996) and CUTS -> a typeset excerpt of the fiscal 1998 10-K, "… began in 1996 …" (red pencil
                        underline on "costs")
    F k=5  lines 26-27  APPLE'S CHIEF EXECUTIVE as a register written on the sheet's own ruled lines: "Gil Amelio" struck
                        through in grey pencil on "resigned" (JUL 9, 1997 · RESIGNED); "Steve Jobs" written on the next line
                        (SEPT 16, 1997 · INTERIM CEO); a typeset excerpt of the Sept 16, 1997 release "… until a new CEO is
                        named …" underlined in red on "interim"; line 27: NEW SOFTWARE: a row of dashed year squares that
                        fades off (no count) = YEARS; SOONER in red and a red pencil arrow that overtakes the row and runs
                        off right toward the money column (the turn inks (708) JAN–MAR 1997)
Every number comes from ctx.F (facts.py) and lands at once (ctx.Land or a tag that shows "?" until its word). Nothing
here may be added after E(27) + 0.4; scene.py adds the turn.
"""
import kit
from kit import Tag, Txt
from engine import PenMark, Print, Stamp, ease_in_out

from items import (INK, MUTE, PAPER, PENCIL, RED, Arrow, Block, Bracket, DayCells, Excerpt, Hatch, NameCard, PriceTag,
                   Rule, Shift)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    M = lambda v: f"${abs(v) / 1e6:,.0f}M"                                              # noqa: E731
    slot = lambda x, y, w, h, t, t_out=None: add(Block(x - w / 2, y - h / 2, x + w / 2, y + h / 2, t, rgb=PENCIL,  # noqa: E731
                                                       dash=(30, 24), width=7, radius=8, z=5, t_out=t_out))
    assert F.NEXT_TOTAL - F.NEXT_ANNOUNCED == 27e6 and F.Q2_1997_LOSS == -F.BOTTOM_LINE[2][0]

    # ================================================================ A  the deal: lines 17-18
    ax, ay = ctx.st(2, 0)
    t_dec, t_gil, t_agr, t_buy, t_nxt = W(17, "December"), W(17, "Gil"), W(17, "agreed"), W(17, "buy"), W(17, "Next")
    t_stv, t_str, t_cls, t_feb = W(18, "Steve"), W(18, "started"), W(18, "closed"), W(18, "February")
    add(Txt("DEC 20, 1996", ax - 1750, ay - 545, 230, t_dec - 0.15, align="left"))                # [PR96]
    add(Print("P02", ax - 1180, ay - 60, 1100, rot=-1.4, t_in=L(17) - 0.5, pin=False, border=0.025))
    add(Tag("CEO: GIL AMELIO", ax - 1180, ay + 300, 115, t_gil - 0.1, rgb=INK))
    note("APPLE'S CAMPUS  ·  A LATER PHOTO", ax - 1180, ay + 585, L(17) - 0.3, max_w=1150)
    add(Txt("DEAL", ax - 270, ay - 125, 110, t_agr, rgb=MUTE, track=0.14))
    add(Arrow((ax - 520, ay - 40), (ax - 25, ay - 40), t_agr - 0.05, dur=0.55, width=16, head=75, rgb=INK, sfx=True))
    nx, ny = ax + 540, ay - 40
    slot(nx, ny, 900, 760, L(17) - 0.3, t_out=t_buy - 0.2)
    add(NameCard(nx, ny, 900, 760, t_buy - 0.1, kicker="APPLE'S TARGET", name="NeXT", t_name=t_nxt - 0.05, name_size=280,
                 lines=[("FOUNDER: STEVE JOBS", t_str - 0.05)], line_size=105, rot=0.8, bar=INK))
    slot(ax + 1400, ay - 60, 660, 730, L(17) - 0.2, t_out=t_stv - 0.3)
    add(Print("P07", ax + 1400, ay - 60, 620, rot=1.6, t_in=t_stv - 0.15, pin=False, border=0.03))
    add(Txt("STEVE JOBS", ax + 1400, ay + 430, 100, t_stv, track=0.08))
    note("A LATER PHOTO", ax + 1400, ay + 540, t_stv + 0.1)
    add(Stamp("CLOSED", ax - 270, ay + 175, size=150, rot=-8, t_in=t_cls - 0.04, rgb=INK))       # [K97] acquired Feb 4, 1997
    add(Txt("FEB 4, 1997", ax - 270, ay + 450, 110, t_feb - 0.05))
    note("APPLE PRESS RELEASE, DEC 20, 1996  ·  " + F.SRC_K97, ax + 560, ay + 750, L(17) + 0.4, max_w=2300)
    frame(L(17) + 0.5, ax - 40, ay, SW, SH, rot=-0.2, strength=0.2, light=(ax - 1000, ay - 300), radius=2600)
    frame(t_gil + 0.3, ax - 30, ay + 10, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(ax - 1150, ay + 250), radius=2500)
    frame(t_nxt + 0.3, ax - 15, ay, SW, SH, zoom=Z * 1.03, rot=0.05, strength=0.2, light=(ax + 300, ay - 50), radius=2500)
    frame(t_stv + 0.4, ax, ay, SW, SH, zoom=Z * 1.035, rot=0.15, strength=0.2, light=(ax + 900, ay - 50), radius=2500)
    frame(t_cls + 0.3, ax - 5, ay + 20, SW, SH, zoom=Z * 1.045, rot=0.2, strength=0.2, light=(ax - 200, ay + 150), radius=2500)
    frame(E(18) - 0.2, ax - 10, ay + 20, SW, SH, zoom=Z * 1.05, rot=0.25, strength=0.2, light=(ax - 200, ay + 200), radius=2500)

    # ================================================================ B  the price, on one scale: lines 19-21
    bx, by = ctx.st(2, 1)
    s = 4.4e-6                                                      # world px per dollar (one scale for B and C)
    X0 = bx - 1700
    b0, b1 = by - 100, by + 120                                     # the bar
    x400 = X0 + F.NEXT_ANNOUNCED * s
    t_400, t_27, t_cash = W(19, "four"), W(20, "twenty"), W(20, "cash")
    # line 19 is a close-up on the tag (the camera whips in from A at zoom 1.2); the header and the empty headline bar
    # appear as the camera pulls back for line 20, so nothing is cut by the close-up's frame edge
    head("THE PRICE", bx - 1750, by - 640, L(20) - 0.2, align="left", size=110)
    add(Block(X0, b0, x400, b1, L(20) - 0.3, rgb=PENCIL, dash=(34, 26), width=8, radius=6, z=5))   # the headline, empty
    add(Rule((x400, by - 330), (x400, by + 210), t_400 + 0.1, dur=0.4, width=8, rgb=PENCIL, dash=(28, 20)))
    tag = add(PriceTag(bx + 1150, by - 390, 1050, 470, L(19) - 0.35, M(F.NEXT_ANNOUNCED), t_num=t_400,
                       sub="HEADLINE  ·  DEC 1996", rot=-4, string_to=(x400, by - 330)))
    # the full cost, part by part (cash first): it reaches the dashed line on "four hundred", runs past on "twenty-seven"
    t_4b = W(20, "four")
    parts = list(F.NEXT_PARTS.items())
    assert parts[0][0] == "Cash to owners"
    ts = [t_4b - 0.25, t_4b + 0.25, t_4b + 0.33, t_27 - 0.12, t_27 + 0.08]
    durs = [0.5, 0.08, 0.08, 0.2, 0.08]
    x = X0
    for k, ((name, v), t, d) in enumerate(zip(parts, ts, durs)):
        x1 = x + v * s
        add(Block(x + (4 if k else 0), b0, x1 - 4, b1, t, dur=d, rgb=INK if k == 0 else MUTE, radius=4, sfx=(k in (0, 3))))
        x = x1
    x427 = x
    assert abs(x427 - (X0 + F.NEXT_TOTAL * s)) < 1
    add(Land(bx + 1150, by + 175, 320, F.NEXT_TOTAL, t_27, fmt=M, spin_from=L(20) - 0.2, hit=0.3))
    add(Txt("FULL COST", bx + 1150, by + 315, 110, t_27 + 0.15, track=0.12))
    add(Bracket(x400, x427, by - 125, t_27 + 0.15, tick=25, width=10))
    add(Txt(f"+{M(F.NEXT_TOTAL - F.NEXT_ANNOUNCED)}", x400 + 40, by - 160, 130, t_27 + 0.25, rgb=RED, align="left"))
    add(Txt(f"CASH TO OWNERS  ·  {M(F.NEXT_PARTS['Cash to owners'])}", X0 + 50, by + 47, 100, t_cash - 0.1, rgb=PAPER,
            align="left", track=0.05, z=72))
    rest = "  ·  ".join(f"{n.upper()} {M(v)}" for n, v in parts[1:])
    note(f"THE REST: {rest}  ·  {F.SRC_K97}", bx - 30, by + 760, W(20, "owners"), max_w=3450)
    # line 21: $375M of it, written off at once
    t_375, t_wo = W(21, "three"), W(21, "written")
    x375 = X0 + F.NEXT_IPRD * s
    add(Bracket(X0, x375, by - 160, t_375 - 0.3, tick=45, width=12))
    add(Land((X0 + x375) / 2, by - 225, 190, F.NEXT_IPRD, t_375, fmt=M, rgb=RED, hit=0.2))
    c0, c1 = by + 200, by + 420                                     # the written-off block, under the bar
    chunk = Hatch(X0, c0, x375, c1, t_wo - 0.1, dur=0.5, grow="right", spacing=36, width=8, sfx=True)
    xc, yc = ctx.st(2, 2)
    X0c, cb0 = xc - 1650, yc - 40                                   # its place in C's bar (same scale)
    t_go = E(21) - 0.3                                              # it leaves with the camera
    add(Shift(chunk, a=(0, 0), b=(X0c - X0, cb0 - c0), t0=t_go, dur=1.3, ease=ease_in_out))
    add(Block(X0, c0, x375, c1, t_go + 0.35, rgb=RED, dash=(30, 22), width=8, radius=4, alpha=0.75))   # the gap it leaves
    add(Tag("WRITTEN OFF", x375 + 60, c0 + 30, 110, t_wo + 0.25, rgb=RED, align="left"))
    add(Txt("IN-PROCESS R&D", x375 + 65, c0 + 330, 100, W(21, "research") - 0.1, rgb=MUTE, align="left", track=0.08))
    add(Txt("CHARGED IN JAN–MAR 1997", x375 + 65, c0 + 450, 90, W(21, "research") + 0.3, rgb=MUTE, align="left", track=0.08))
    cam(L(19) + 0.45, bx + 990, by - 330, 1.20, 0.3, radius=1700, strength=0.2, light=(bx + 1100, by - 380))
    cam(E(19) - 0.1, bx + 970, by - 320, 1.24, 0.2, radius=1700, strength=0.2, light=(bx + 1100, by - 380))
    frame(L(20) + 0.6, bx - 60, by, SW, SH, zoom=Z, rot=0.0, strength=0.2, light=(bx - 700, by), radius=2600)
    frame(t_27 + 0.35, bx - 55, by - 10, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(x400, by - 50), radius=2500)
    frame(t_cash + 0.3, bx - 55, by, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(bx - 1000, by), radius=2600)
    frame(L(21) + 0.35, bx - 50, by, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, light=(bx - 875, by - 200), radius=2500)
    frame(t_wo + 0.4, bx - 40, by + 30, SW, SH, zoom=Z * 1.04, rot=0.1, strength=0.2, light=(bx - 875, by + 300), radius=2500)
    frame(E(21) - 0.25, bx - 40, by + 30, SW, SH, zoom=Z * 1.05, rot=0.15, strength=0.2, light=(bx - 700, by + 300), radius=2500)

    # ================================================================ C  the quarter: line 22
    cx, cy = xc, yc
    x708 = X0c + F.Q2_1997_LOSS * s
    xr = X0c + (F.NEXT_IPRD + F.Q2_1997_RESTRUCT) * s
    head("ONE QUARTER  ·  JAN–MAR 1997", cx - 1750, cy - 650, L(22) - 0.5, align="left", size=110)
    add(Block(X0c, cb0, x708, cb0 + 220, L(22) - 0.6, rgb=PENCIL, dash=(34, 26), width=8, radius=6, z=5))
    t_chg, t_lost, t_708, t_3m = W(22, "charge"), W(22, "lost"), W(22, "seven"), W(22, "three")
    add(Block(X0c + F.NEXT_IPRD * s + 8, cb0, xr, cb0 + 220, t_chg - 0.15, dur=0.4, rgb=RED, radius=4, sfx=True))
    add(Block(xr + 8, cb0, x708, cb0 + 220, t_lost - 0.1, dur=0.45, rgb=RED, radius=4, alpha=0.72, sfx=True))
    add(Land(cx + 420, cy - 260, 400, -F.Q2_1997_LOSS, t_708, fmt=lambda v: f"−{M(v)}", rgb=RED, spin_from=L(22) - 0.4, hit=0.4))
    add(Txt("NET LOSS  ·  ONE QUARTER", cx + 420, cy - 120, 100, t_708 + 0.2, rgb=RED, track=0.08))
    for k, mo in enumerate(("JAN", "FEB", "MAR")):                  # three months, red on "three months"
        mx = cx - 1650 + k * 290
        add(Block(mx, cy - 560, mx + 250, cy - 310, L(22) - 0.5 + 0.08 * k, rgb=PENCIL, dash=(26, 20), width=7, radius=6, z=5))
        add(Block(mx, cy - 560, mx + 250, cy - 310, t_3m - 0.1 + 0.13 * k, dur=0.25, grow="up", rgb=RED, radius=6, sfx=(k == 0)))
        add(Txt(mo, mx + 125, cy - 215, 95, L(22) - 0.4, rgb=MUTE, track=0.1))
    add(Bracket(X0c, X0c + F.NEXT_IPRD * s, cb0 + 300, t_go + 1.1, tick=-40, width=10))
    add(Txt(f"{M(F.NEXT_IPRD)} WRITE-OFF", (X0c + X0c + F.NEXT_IPRD * s) / 2, cb0 + 430, 110, t_go + 1.2, rgb=RED, track=0.05))
    add(Txt(f"FROM THE {M(F.NEXT_TOTAL)} PRICE", (X0c + X0c + F.NEXT_IPRD * s) / 2, cb0 + 545, 90, t_go + 1.3, rgb=MUTE,
            track=0.08))
    add(Bracket(X0c + F.NEXT_IPRD * s, xr, cb0 + 300, t_chg + 0.1, tick=-40, width=10))
    add(Txt(f"{M(F.Q2_1997_RESTRUCT)} RESTRUCTURING", (X0c + F.NEXT_IPRD * s + xr) / 2 + 60, cb0 + 430, 110, t_chg + 0.2,
            rgb=RED, track=0.05))
    note(F.SRC_K97 + "  ·  APPLE'S FISCAL Q2 1997  ·  SAME SCALE AS THE PRICE BAR", cx - 30, cy + 660, L(22) + 0.3, max_w=3300)
    frame(L(22) + 0.45, cx - 30, cy, SW, SH, rot=-0.2, strength=0.2, light=(cx - 800, cy + 70), radius=2500)
    frame(t_lost + 0.1, cx - 25, cy, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(cx + 300, cy - 50), radius=2600)
    frame(t_708 + 0.45, cx - 25, cy - 10, SW, SH, zoom=Z * 1.09, rot=0.0, strength=0.2, light=(cx + 420, cy - 330), radius=2300)
    frame(t_3m + 0.2, cx - 25, cy - 10, SW, SH, zoom=Z * 1.10, rot=0.1, strength=0.2, light=(cx - 1250, cy - 400), radius=2300)
    frame(E(22) - 0.2, cx - 25, cy, SW, SH, zoom=Z * 1.105, rot=0.15, strength=0.2, light=(cx - 700, cy - 200), radius=2500)

    # ================================================================ D  what Apple really bought: lines 23-24
    dx, dy = ctx.st(2, 3)
    head(f"WHAT THE {M(F.NEXT_TOTAL)} BOUGHT", dx - 1750, dy - 650, L(23) - 0.4, align="left", size=110)
    t_sw, t_pp = W(23, "Software"), W(23, "people")
    t_av, t_run, t_jon = W(24, "Avie"), W(24, "run"), W(24, "Jon")
    sx_, px_, jx_ = dx - 1150, dx + 200, dx + 1270                  # NEXTSTEP, Avie, Jon
    cyy = dy + 150
    add(Tag("SOFTWARE", sx_, dy - 530, 120, t_sw - 0.05, rgb=INK))
    add(Rule((dx - 1750, dy - 330), (dx - 550, dy - 330), t_sw + 0.05, dur=0.4, width=8, rgb=INK))
    add(Tag("PEOPLE", (px_ + jx_) / 2, dy - 530, 120, t_pp - 0.05, rgb=INK))
    add(Rule((px_ - 430, dy - 330), (jx_ + 430, dy - 330), t_pp + 0.05, dur=0.4, width=8, rgb=INK))
    slot(sx_, cyy, 1200, 800, L(23) - 0.4, t_out=t_sw)
    slot(px_, cyy, 860, 700, L(23) - 0.35, t_out=t_av - 0.1)
    slot(jx_, cyy, 860, 700, L(23) - 0.3, t_out=t_jon - 0.1)
    add(NameCard(sx_, cyy, 1200, 800, t_sw + 0.15, kicker="ITS OPERATING SYSTEM", name="NEXTSTEP", name_size=190,
                 lines=[("THE PLAN, DEC 1996:", t_sw + 0.45, MUTE), ("PARTS OF IT GO INTO MAC OS", t_sw + 0.45)],
                 line_size=95, rot=-0.8, bar=INK))
    avie = add(NameCard(px_, cyy, 860, 700, t_av - 0.1, kicker="APPLE'S SOFTWARE CHIEF", name="Avie Tevanian", t_name=t_av,
                 name_size=150, lines=[("from NeXT", W(24, "Next") - 0.05, INK, "serif")], line_size=100, rot=0.8))
    add(Arrow((px_ - 450, cyy), (sx_ + 620, cyy), t_run - 0.05, dur=0.4, width=14, head=60, rgb=INK))
    jon = add(NameCard(jx_, cyy, 860, 700, t_jon - 0.1, kicker="APPLE'S HARDWARE CHIEF", name="Jon Rubinstein", t_name=t_jon,
                 name_size=150, lines=[("ex-NeXT", W(24, "former"), INK, "serif"), ("JOINED FEB 1997", W(24, "took") - 0.1)],
                 line_size=100, rot=-0.6))
    # stage 4: both people cards 700 tall (were 640: Rubinstein's last line sat 0.029 of the card from its bottom edge)
    assert min(avie.spare(doc.res()), jon.spare(doc.res())) >= 0.06, (avie.spare(doc.res()), jon.spare(doc.res()))
    note("APPLE PRESS RELEASE, DEC 20, 1996  ·  " + F.SRC_K98 + " (OFFICERS)", dx - 25, dy + 690, t_av + 0.3, max_w=3400)
    frame(L(23) + 0.45, dx - 40, dy, SW, SH, rot=0.2, strength=0.2, light=(sx_, dy - 250), radius=2500)
    frame(t_pp + 0.3, dx - 30, dy, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, light=(dx + 735, dy - 200), radius=2600)
    frame(t_av + 0.4, dx - 25, dy + 10, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, light=(px_ - 300, cyy), radius=2500)
    frame(t_jon + 0.4, dx - 20, dy + 10, SW, SH, zoom=Z * 1.04, rot=-0.1, strength=0.2, light=(jx_, cyy), radius=2500)
    frame(E(24) - 0.2, dx - 20, dy + 20, SW, SH, zoom=Z * 1.05, rot=-0.2, strength=0.2, light=(dx + 700, cyy), radius=2600)

    # ================================================================ E  to be fair: Amelio's team, before the deal: line 25
    ex, ey = ctx.st(2, 4)
    head("AMELIO'S TEAM, BEFORE THE DEAL", ex - 1750, ey - 650, L(25) - 0.4, align="left", size=110)
    t_hir, t_fred, t_beg, t_cst = W(25, "hired"), W(25, "Fred"), W(25, "begun"), W(25, "costs")
    gx = ex - 1050
    add(NameCard(gx, ey + 40, 1050, 460, L(25) - 0.35, kicker="APPLE'S CEO", name="Gil Amelio", name_size=170, rot=-0.6, bar=INK))
    note(F.SRC_K98 + " (OFFICERS)", gx, ey + 400, L(25) + 0.2, max_w=1050)
    add(Arrow((gx + 560, ey - 80), (ex + 0, ey - 300), t_hir - 0.05, dur=0.4, width=14, head=60, rgb=INK))
    add(Txt("HIRED", gx + 760, ey - 250, 95, t_hir + 0.1, rgb=MUTE, track=0.12, align="right"))
    fx_c = ex + 570
    slot(fx_c, ey - 320, 1100, 560, L(25) - 0.3, t_out=t_fred - 0.2)
    add(NameCard(fx_c, ey - 320, 1100, 560, t_fred - 0.15, kicker="APPLE'S CFO", name="Fred Anderson", t_name=t_fred,
                 name_size=165, lines=[("JOINED APRIL 1996", W(25, "Anderson") + 0.2)], line_size=105, rot=-0.8))
    add(Arrow((gx + 560, ey + 170), (ex + 0, ey + 360), t_beg - 0.1, dur=0.4, width=14, head=60, rgb=INK))
    add(Txt("CUTS", ex - 300, ey + 205, 95, t_beg, rgb=MUTE, track=0.12))
    ex_c, ex_y = ex + 770, ey + 400
    slot(ex_c, ex_y, 1500, 680, L(25) - 0.25, t_out=t_beg - 0.3)
    exc = add(Excerpt(ex_c, ex_y, 1500, 680, t_beg - 0.25, kicker=F.SRC_K98 + "\nTYPESET EXCERPT",
                      text=f"… {F.Q_RESTRUCT} …", size=120, rows_before=1, rows_after=0, rot=0.6))
    assert exc.margin(res) >= 0.07, exc.margin(res)
    for (px, py), wd in exc.spans(res, F.Q_RESTRUCT):
        add(PenMark("underline", px, py + 80, wd + 30, 14, t_in=t_cst, dur=0.5, width=14, seed=3, rot=0.6, rgb=RED))
    frame(L(25) + 0.45, ex - 120, ey, SW, SH, rot=0.2, strength=0.2, light=(gx, ey), radius=2500)
    frame(t_hir + 0.2, ex - 110, ey, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, light=(fx_c - 200, ey - 250), radius=2500)
    frame(t_fred + 0.3, ex - 105, ey, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, light=(fx_c, ey - 300), radius=2500)
    frame(E(25) - 0.2, ex - 100, ey + 10, SW, SH, zoom=Z * 1.04, rot=-0.1, strength=0.2, light=(ex_c, ey + 350), radius=2500)

    # ================================================================ F  the register; new software takes years: lines 26-27
    fx, fy = ctx.st(2, 5)
    head("APPLE'S CHIEF EXECUTIVE", fx - 1750, fy - 650, L(26) - 0.4, align="left", size=110)
    t_jul, t_res, t_sep, t_jobs, t_int = W(26, "July"), W(26, "resigned"), W(26, "September"), W(26, "Jobs"), W(26, "interim")
    r1, r2, r3 = fy - 375, fy, fy + 375                             # the sheet's own ruled lines (rule pitch 375)
    nsz, sx2 = 165, fx - 860                                        # names in serif; the status column
    add(Txt("Gil Amelio", fx - 1750, r1 - 18, nsz, L(26) - 0.35, font="serif", align="left", track=0.0))
    gw = kit.text_width(res, "Gil Amelio", nsz, "serif", 0.0)
    add(Txt("JUL 9, 1997", sx2, r1 - 150, 95, t_jul - 0.05, rgb=MUTE, align="left", track=0.08))      # [PR97]
    add(PenMark("strike", fx - 1750 + gw / 2, r1 - 18 - nsz * 0.3, gw + 60, 18, t_in=t_res - 0.05, dur=0.35, width=13, seed=4,
                rgb=MUTE))
    add(Txt("RESIGNED", sx2, r1 - 22, 120, t_res, align="left", track=0.06))
    add(Txt("SEPT 16, 1997", sx2, r2 - 150, 95, t_sep - 0.05, rgb=MUTE, align="left", track=0.08))  # [PR97]
    add(Txt("Steve Jobs", fx - 1750, r2 - 18, nsz, t_jobs - 0.1, font="serif", align="left", track=0.0, type_on=0.35))
    add(Txt("INTERIM CEO", sx2, r2 - 22, 120, t_int - 0.05, align="left", track=0.06))
    pr_x, pr_y = fx + 400, fy - 300
    slot(pr_x, pr_y, 1100, 800, L(26) - 0.3, t_out=t_sep - 0.2)
    pr = add(Excerpt(pr_x, pr_y, 1100, 800, t_sep - 0.15, kicker="APPLE PRESS RELEASE\nSEPT 16, 1997  ·  TYPESET EXCERPT",
                     text=f"… {F.Q_INTERIM} …", size=110, rows_before=1, rows_after=0, rot=0.8))
    assert pr.margin(res) >= 0.07, pr.margin(res)
    for (px, py), wd in pr.spans(res, F.Q_INTERIM):
        add(PenMark("underline", px, py + 70, wd + 24, 14, t_in=t_int + 0.15, dur=0.6, width=14, seed=6, rot=0.8, rgb=RED))
    # line 27: new software takes years; Apple needed help sooner
    t_sft, t_yrs, t_soon, t_came, t_riv = W(27, "software"), W(27, "years"), W(27, "sooner"), W(27, "came"), W(27, "rival")
    add(Txt("NEW SOFTWARE:", fx - 1750, r3 - 18, 120, t_sft - 0.1, align="left", track=0.05))
    add(DayCells(fx - 1000, r3 - 190, 7, 7, 170, t_yrs - 0.4, gap=35, appear=0.7, state="dash", taper=0.8))
    add(Txt("= YEARS", fx + 470, r3 - 18, 120, t_yrs + 0.05, align="left", track=0.05))
    add(Txt("SOONER", fx - 1750, fy + 640, 150, t_soon - 0.05, rgb=RED, align="left", track=0.05))
    add(Arrow((fx - 1180, fy + 590), (fx + 2050, fy + 590), t_came - 0.2, dur=0.9, width=16, head=80, rgb=RED, sfx=True))
    frame(L(26) + 0.45, fx - 420, fy, SW, SH, rot=-0.2, strength=0.2, light=(fx - 1250, fy - 400), radius=2400)
    frame(t_res + 0.3, fx - 410, fy, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(fx - 1150, fy - 400), radius=2400)
    frame(t_jobs + 0.3, fx - 390, fy, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, light=(fx - 400, fy - 150), radius=2500)
    frame(L(27) + 0.4, fx - 330, fy + 20, SW, SH, zoom=Z * 1.03, rot=0.1, strength=0.2, light=(fx - 600, fy + 330), radius=2500)
    frame(t_soon + 0.3, fx - 250, fy + 30, SW, SH, zoom=Z * 1.04, rot=0.2, strength=0.2, light=(fx - 700, fy + 550), radius=2500)
    frame(E(27) + 0.1, fx - 180, fy + 30, SW, SH, zoom=Z * 1.045, rot=0.3, strength=0.2, light=(fx + 400, fy + 550), radius=2500)
