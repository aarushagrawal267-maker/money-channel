"""Chapter 5  V · THE SALE  (lines 66-76: 2013 to 2015).  Reach 5 (y = 16,800), flowing LEFT -> RIGHT: stations 5A..5F at
x = 0, 5400 ... 27,000 (ctx.st(5, k), k = 0..5 in visiting order), each a pale pine raft. Facts only, calm: Microsoft
bought the PHONE BUSINESS plus a patent licence, not Nokia; Chennai plainly; Microsoft's figures are Microsoft's (US$).

Stations:
    A k=0  line 66      AUG 2013 (on "August"); NOKIA SIEMENS NETWORKS as two half planks, NOKIA · 50% and SIEMENS · 50%,
                        the Siemens half lit on "Siemens'" and BOUGHT sprayed on it; €1.7 BILLION (violet, on "one point
                        seven") FOR SIEMENS' 50% · CLOSED 7 AUG 2013 (Nokia 20-F 2014); right, a generic mast and phone:
                        NETWORKS · 100% NOKIA, and KEPT stencil-sprayed in violet (· SEE CHAPTER VI: it pays off there)
    B k=1  lines 67-69  3 SEP 2013 (on "September") · MICROSOFT AGREES TO BUY · THE PHONE BUSINESS + A PATENT LICENCE;
                        1A's price booms return, the same logs at the same scale (ONE LOG = €100 MILLION, said on screen):
                        37.9 logs fill on "three point seven nine" (€3.79B · BUSINESS), 16.5 more on "one point six five"
                        (€1.65B · PATENT LICENCE · 10 YEARS), = €5.44 BILLION; right, 32 small generic figures (ONE FIGURE
                        = 1,000 PEOPLE) light on "thirty-two" and walk a step right on "move": ≈ 32,000 PEOPLE · EXPECTED TO
                        TRANSFER (Microsoft release, 3 Sep 2013)
    C k=2  line 70      P04 (A NOKIA LUMIA ON A MICROSOFT DESK · PHOTO: MATTY RING · CC BY 2.0) pinned left; KEPT: NETWORKS
                        and PATENTS planks lit on their words; SOLD: THE PHONES, a plank lit on "phones", SOLD sprayed on it
                        and pushed off the raft's downstream end, drifting away (2B's sold planks, again) · TO MICROSOFT ·
                        NOT THE COMPANY
    D k=3  lines 71-73  CHENNAI PLANT · SRIPERUMBUDUR, plain and quiet: 25 APR 2014 (on "April") · MICROSOFT DEAL · CLOSED ·
                        CHENNAI · NOT IN THE DEAL (on "Chennai"; Nokia release 25 Apr 2014); FROM 1 NOV 2014 (on "first of
                        November") · PHONE PRODUCTION SUSPENDED · MICROSOFT'S ORDERS HAD ENDED (AFP, The Register, PCWorld,
                        7 Oct 2014); a timeline 2006-2015 from 3B's 2 JAN 2006 (production starts) to the two 2014 dates;
                        TAX DISPUTE · ASSETS FROZEN and THOUSANDS OF JOBS lit on their words. No amounts, no headcount, no
                        blame, no official named, no broken or red graphics
    E k=4  lines 74-75  MICROSOFT'S FIGURES · US$, AS IT REPORTED THEM: 17 JUL 2014 · ≈ 12,500 JOBS (on "twelve thousand") ·
                        TIED TO NOKIA DEVICES & SERVICES · OF UP TO 18,000 CUTS, 12.5 figures; 8 JUL 2015 · $7.6 BILLION
                        (on "seven point six") · IMPAIRMENT ('WRITE-DOWN') · UP TO 7,800 MORE JOBS (on "seven thousand"),
                        7.8 figures; ONE FIGURE = 1,000 JOBS; Microsoft releases (8-K); never converted to euros
    F k=5  line 76      LEFT AFTER THE SALE: a dashed empty place where THE PHONES lay (SOLD) lit on "sold"; three pale
                        planks NOKIA NETWORKS · HERE · NOKIA TECHNOLOGIES (the 20-F 2014's three businesses) laid out faint,
                        waiting for chapter VI; a violet "?" on "left"; the violet arrow out RIGHT into the turn (U5 -> the
                        bend -> J6)
Every number comes from ctx.F (facts.py, stage-3 block). Nothing here is added after E(76) + 0.4; scene.py adds the turn.
"""
import os

import kit
from kit import Txt
from engine import Print

from items import (ACCENT, ACCENT_DEEP, ACCENT_LT, DIMTXT, GHOST, INK, MUTE, Arrow, LitTxt, LogBoom, Loop, MastPhone,
                   NamePlank, People, Pins, Plank, Rule, SoldPlank, Spray, TimeAxis, Veil)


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
            print(f"ch05 WIDTH {s_!r} {w_:.0f} > {maxw:.0f}")
        return w_

    def Land(*a, **k):
        return add(ctx.Land(*a, **k))

    def photo(key, x, y, w, aspect, t_in, rot=0.0):
        h = w / aspect
        add(Print(key, x, y, w, rot=rot, t_in=t_in, border=0.035, pin=False, sfx=False))
        add(Pins(x, y - h / 2 - w * 0.035, w, t_in, rot=rot))
        return h

    # ================================================================ A  Siemens' half of the networks business: line 66
    ax, ay = ctx.st(5, 0)
    t_lay = L(66) - 0.6
    t_aug, t_bought, t_sie, t_half, t_net, t_17 = (W(66, "August"), W(66, "bought"), W(66, "Siemens"), W(66, "half"),
                                                   W(66, "networks"), W(66, "one point seven"))
    lx = ax - 1760
    Land(lx, ay - 430, 300, 2013, t_aug - 0.05, fmt=lambda v: F.NSN_DATE_S, rgb=INK, font="sten", align="left",
         spin_from=t_lay, **SPIN)
    head(F.NSN_HEAD_S, lx, ay - 255, t_lay, size=96, align="left")
    hw, hh = 820, 300
    add(SoldPlank(lx + hw / 2, ay - 40, hw, hh, t_lay, F.NSN_HALF_S[0], lit_t=t_lay + 0.2, sold_t=t_lay, spray=None,
                  size=110, sfx=False))
    sx_ = lx + hw + 24 + hw / 2
    add(SoldPlank(sx_, ay - 40, hw, hh, t_lay, F.NSN_HALF_S[1], lit_t=t_sie, sold_t=t_half, spray=F.NSN_BOUGHT_S,
                  size=110))
    Land(lx, ay + 330, 260, 1.7, t_17 - 0.05, fmt=lambda v: F.NSN_PRICE_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    fits(F.NSN_FOR_S, 88, 1800)
    add(LitTxt(F.NSN_FOR_S, lx, ay + 445, 88, t_lay, t_17 + 0.15, rgb=INK, align="left", track=0.05))
    note(F.NSN_SRC.replace("NOKIA ANNUAL REPORT (20-F) 2014", "NOKIA 20-F 2014"), lx, ay + 540, t_lay, size=80, align="left")
    rx = ax + 260
    add(MastPhone(rx + 900, ay - 260, t_lay, t_net, s=1.25, gap=700))
    add(LitTxt(F.NSN_NOW_S, rx + 220, ay + 60, 110, t_lay, t_net + 0.1, align="left", track=0.04))
    add(Spray(F.NSN_KEPT_S, rx + 220, ay + 420, 300, t_net + 0.45, rot=-4, align="left", dur=0.35))
    add(Txt(F.NSN_KEPT_SUB_S, rx + 230 + tw(F.NSN_KEPT_S, 300, "sten", 0.04) + 70, ay + 400, 88, t_net + 0.65, rgb=MUTE,
            align="left", track=0.05))
    frame(L(66) + 0.45, ax - 5, ay + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(lx + 700, ay - 250))
    frame(t_half + 0.2, ax - 2, ay + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(lx + 900, ay - 50))
    frame(t_17 + 0.2, ax + 2, ay, SW, SH, zoom=0.90, rot=0.01, strength=0.25, radius=3200, light=(lx + 800, ay + 300))
    frame(E(66) - 0.15, ax + 5, ay - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.25, radius=3200, light=(rx + 700, ay + 200))

    # ================================================================ B  Microsoft: the price in 1A's logs; 32,000 people: 67-69
    bx, by = ctx.st(5, 1)
    t_lay = L(67) - 0.6
    t_sep, t_agr, t_pb = W(67, "September"), W(67, "agreed"), W(67, "phone business")
    t_379, t_bus, t_165, t_lic = W(68, "three point seven nine"), W(68, "business"), W(68, "one point six five"), W(68, "licence")
    t_32, t_move = W(69, "thirty-two"), W(69, "move")
    lx = bx - 1760
    Land(lx, by - 470, 280, 2013, t_sep - 0.05, fmt=lambda v: F.DEAL_DATE_S, rgb=INK, font="sten", align="left",
         spin_from=t_lay, **SPIN)
    add(LitTxt(F.DEAL_WHAT_S, lx, by - 320, 120, t_lay, t_agr, align="left", track=0.04))
    add(LitTxt(F.DEAL_SUB_S, lx, by - 210, 92, t_lay, t_pb, rgb=MUTE, align="left", track=0.05))
    note(F.DEAL_SRC, lx, by - 120, t_lay, size=80, align="left")
    PITCH, D_, LEN, BG = 29.0, 25.0, 300.0, 22.0                      # 1A's logs, the same size and pitch
    yb = by + 300
    b1 = add(LogBoom(lx, yb, F.LOGS_BUSINESS, t_lay, fill_t=t_379 - 0.05, fill_dur=0.35, pitch=PITCH, d=D_, length=LEN,
                     bgap=BG, faint=0.2))
    xl0 = b1.x_at(37) + D_ / 2 + BG
    b2 = add(LogBoom(xl0, yb, F.LOGS_LICENCE, t_lay, fill_t=t_165 - 0.05, fill_dur=0.25, pitch=PITCH, d=D_, length=LEN,
                     bgap=BG, faint=0.2, sfx=False))
    Land(lx, yb + 250, 84, 3.79, t_379 - 0.05, fmt=lambda v: F.DEAL_BUS_S, rgb=INK, font="cond", align="left",
         spin_from=t_lay, track=0.04, **SPIN)
    Land(xl0, yb + 250, 84, 1.65, t_165 - 0.05, fmt=lambda v: F.DEAL_LIC_S + " · " + F.DEAL_LIC_YRS_S, rgb=INK,
         font="cond", align="left", spin_from=t_lay, track=0.04, **SPIN)
    xe = b2.x + b2.width() + 90
    Land(xe, yb + 80, 200, 5.44, t_lic - 0.05, fmt=lambda v: F.DEAL_TOTAL_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    note(F.DEAL_UNIT_S, lx, yb + 380, t_lay, size=80, align="left")
    px0 = bx + 160
    add(People(px0, by - 710, F.STAFF_N, 8, 120, 16, t_lay, steps=[(t_32 - 0.05, F.STAFF_N)], move=(t_move, 0.8, 70, 0),
               each=0.012))
    gx_ = bx + 920
    fig_s, lab_s = F.STAFF_FIG_S.split(" PEOPLE")[0], "PEOPLE"
    Land(gx_, by - 480, 220, 32000, t_32 - 0.05, fmt=lambda v: fig_s, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    add(LitTxt(lab_s, gx_, by - 365, 110, t_lay, t_32 + 0.1, align="left", track=0.04))
    add(LitTxt(F.STAFF_SUB_S, gx_, by - 265, 88, t_lay, t_move - 0.3, rgb=MUTE, align="left", track=0.05))
    note(F.STAFF_UNIT_S, px0, by - 95, t_lay, size=80, align="left")
    frame(L(67) + 0.45, bx - 5, by + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(lx + 700, by - 300))
    frame(t_379 + 0.25, bx - 2, by + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(lx + 700, yb))
    frame(t_lic + 0.3, bx + 1, by, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3200, light=(bx, yb))
    frame(t_32 + 0.25, bx + 4, by - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.26, radius=3200, light=(bx + 700, by - 400))
    frame(E(69) - 0.15, bx + 6, by - 3, SW, SH, zoom=0.91, rot=0.03, strength=0.26, radius=3200, light=(bx + 700, by - 400))

    # ================================================================ C  sold: the phones; kept: networks, patents: line 70
    cx, cy = ctx.st(5, 2)
    t_lay = L(70) - 0.6
    t_bo, t_ph, t_notn, t_kept, t_nw, t_pt = (W(70, "bought"), W(70, "phones"), W(70, "not Nokia"), W(70, "kept"),
                                              W(70, "networks"), W(70, "patents"))
    lx = cx - 1760
    pw4 = 1300
    ph4 = photo("P04", lx + pw4 / 2, cy - 200, pw4, 1024 / 678, t_lay, rot=0.6)
    ly = cy - 200 + ph4 / 2 + 140
    note(F.P04_LABEL_S[0], lx, ly, t_lay, size=84, align="left")
    note(F.P04_LABEL_S[1], lx, ly + 90, t_lay, size=80, align="left")
    kx = cx - 300                                                      # KEPT column (mid-raft), SOLD column downstream
    sx = cx + 770
    add(LitTxt(F.KEPT5_HEAD_S, kx, cy - 560, 150, t_lay, t_kept, rgb=ACCENT_DEEP, align="left", track=0.06))
    for j, (nm, tt) in enumerate(zip(F.KEPT5_PLANKS_S, (t_nw, t_pt))):
        add(Plank(kx + 470, cy - 280 + j * 350, 940, 290, t_lay, nm, lit_t=tt, size=130))
    add(LitTxt(F.SOLD5_HEAD_S, sx, cy - 560, 150, t_lay, t_bo, rgb=ACCENT_DEEP, align="left", track=0.06))
    add(SoldPlank(sx + 470, cy - 280, 940, 300, t_lay, F.SOLD5_PLANK_S, lit_t=t_ph - 0.05, sold_t=t_ph + 0.15,
                  push_t=t_kept - 0.1, edge_x=cx + 1950, dir=1, size=120, lane=120, spin=1))
    s1, s2 = F.SOLD5_SUB_S.split(" · ")
    add(LitTxt(s1, sx, cy + 30, 100, t_lay, t_bo + 0.1, align="left", track=0.04))
    add(LitTxt(s2, sx, cy + 140, 100, t_lay, t_notn, rgb=ACCENT_DEEP, align="left", track=0.04))
    note(F.SPLIT_SRC.replace("NOKIA ANNUAL REPORT (20-F) 2014", "NOKIA 20-F 2014"), kx, cy + 560, t_lay, size=80,
         align="left")
    frame(L(70) + 0.45, cx - 4, cy + 3, SW, SH, zoom=0.89, rot=-0.02, strength=0.24, radius=3200, light=(sx + 300, cy - 300))
    frame(t_notn + 0.2, cx, cy + 1, SW, SH, zoom=0.895, rot=0.0, strength=0.25, radius=3200, light=(sx + 300, cy - 200))
    frame(t_pt + 0.15, cx + 3, cy - 1, SW, SH, zoom=0.90, rot=0.02, strength=0.25, radius=3200, light=(kx + 500, cy - 150))
    frame(E(70) - 0.15, cx + 4, cy - 2, SW, SH, zoom=0.902, rot=0.025, strength=0.25, radius=3200, light=(kx + 500, cy - 150))

    # ================================================================ D  Chennai, plainly: lines 71-73
    dx, dy = ctx.st(5, 3)
    t_lay = L(71) - 0.6
    t_apr, t_chn = W(71, "April"), W(71, "Chennai")
    t_nov, t_susp, t_ord = W(72, "first"), W(72, "suspended"), W(72, "orders")
    t_froz, t_tax, t_thou = W(73, "frozen"), W(73, "tax dispute"), W(73, "Thousands")
    lx = dx - 1760
    rx = dx + 80
    head(F.CHN_HEAD_S, lx, dy - 660, t_lay, size=96, align="left")
    Land(lx, dy - 410, 260, 2014, t_apr - 0.05, fmt=lambda v: F.CHN_CLOSED_S.replace("CLOSED ", ""), rgb=INK, font="sten",
         align="left", spin_from=t_lay, **SPIN)
    add(LitTxt(F.CHN_CLOSED_WHAT_S + " · CLOSED", lx, dy - 275, 110, t_lay, t_apr + 0.1, align="left", track=0.04))
    add(LitTxt(F.CHN_OUT_S, lx, dy - 150, 120, t_lay, t_chn, align="left", track=0.04))
    note(F.CHN_SRC_A, lx, dy - 60, t_lay, size=80, align="left")
    Land(rx, dy - 410, 240, 2014, t_nov - 0.05, fmt=lambda v: F.CHN_STOP_DATE_S, rgb=ACCENT_DEEP, font="sten",
         align="left", spin_from=t_lay, **SPIN)
    add(LitTxt(F.CHN_STOP_S, rx, dy - 275, 110, t_lay, t_susp, align="left", track=0.04))
    add(LitTxt(F.CHN_ORDERS_S, rx, dy - 160, 92, t_lay, t_ord, rgb=MUTE, align="left", track=0.05))
    note(F.CHN_SRC_B, rx, dy - 60, t_lay, size=80, align="left")
    tl = add(TimeAxis(lx + 60, dx + 1700, dy + 230, 2005.75, 2015.25, t_lay, years=tuple(range(2006, 2016)), size=80,
                      dots=[(2006.0, t_lay + 0.3, False), (2014 + 3.8 / 12, t_apr, False), (2014 + 10 / 12, t_nov, True)]))
    add(Txt(F.CHN_START_S, tl.px(2006.0) - 30, dy + 160, 80, t_lay, rgb=MUTE, align="left", track=0.05))
    add(LitTxt("APR", tl.px(2014 + 3.8 / 12) - 20, dy + 160, 80, t_lay, t_apr, rgb=INK, align="right", track=0.04))
    add(LitTxt("NOV", tl.px(2014 + 10 / 12) + 20, dy + 160, 80, t_lay, t_nov, rgb=ACCENT_DEEP, align="left", track=0.04))
    add(Rule((tl.px(2006.0), dy + 230), (tl.px(2014 + 10 / 12), dy + 230), t_nov + 0.1, dur=0.6, width=14, rgb=GHOST))
    add(LitTxt(F.CHN_TAX_S, lx, dy + 540, 120, t_lay, t_tax, align="left", track=0.04))
    add(LitTxt(F.CHN_FROZEN_S, lx, dy + 650, 92, t_lay, t_froz, rgb=MUTE, align="left", track=0.05))
    add(LitTxt(F.CHN_JOBS_S, rx, dy + 540, 120, t_lay, t_thou, align="left", track=0.04))
    frame(L(71) + 0.45, dx - 5, dy + 4, SW, SH, zoom=0.89, rot=-0.02, strength=0.22, radius=3300, light=(lx + 700, dy - 300))
    frame(t_chn + 0.2, dx - 2, dy + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.23, radius=3300, light=(lx + 700, dy - 200))
    frame(t_nov + 0.3, dx + 1, dy, SW, SH, zoom=0.90, rot=0.0, strength=0.23, radius=3300, light=(rx + 700, dy - 250))
    frame(t_tax + 0.2, dx + 3, dy - 1, SW, SH, zoom=0.903, rot=0.01, strength=0.23, radius=3300, light=(dx, dy + 450))
    frame(E(73) - 0.15, dx + 5, dy - 2, SW, SH, zoom=0.906, rot=0.015, strength=0.23, radius=3300, light=(dx, dy + 450))

    # ================================================================ E  Microsoft's own figures (US$): lines 74-75
    ex, ey = ctx.st(5, 4)
    t_lay = L(74) - 0.6
    t_14, t_125, t_former = W(74, "twenty fourteen"), W(74, "twelve thousand"), W(74, "former")
    t_15, t_76, t_wd, t_78 = W(75, "twenty fifteen"), W(75, "seven point six"), W(75, "write-down"), W(75, "seven thousand")
    lx = ex - 1760
    rx = ex + 120
    head(F.MSF_HEAD_S, lx, ey - 660, t_lay, size=96, align="left")
    add(Rule((ex + 30, ey - 520), (ex + 30, ey + 700), t_lay, dur=0.01, width=6, rgb=GHOST))
    Land(lx, ey - 400, 220, 2014, t_14 - 0.05, fmt=lambda v: F.MSF_2014_DATE_S, rgb=INK, font="sten", align="left",
         spin_from=t_lay, **SPIN)
    Land(lx, ey - 170, 230, 12500, t_125 - 0.05, fmt=lambda v: F.MSF_2014_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    add(LitTxt(F.MSF_2014_SUB_S[0], lx, ey - 55, 92, t_lay, t_former, align="left", track=0.04))
    add(LitTxt(F.MSF_2014_SUB_S[1], lx, ey + 45, 84, t_lay, t_former + 0.15, rgb=MUTE, align="left", track=0.05))
    add(People(lx, ey + 120, F.MSF_N[0], 7, 140, 18, t_lay, steps=[(t_125 - 0.05, F.MSF_N[0])], each=0.02))
    note(F.MSF_SRC_S[0], lx, ey + 650, t_lay, size=80, align="left")
    Land(rx, ey - 400, 220, 2015, t_15 - 0.05, fmt=lambda v: F.MSF_2015_DATE_S, rgb=INK, font="sten", align="left",
         spin_from=t_lay, **SPIN)
    Land(rx, ey - 170, 230, 7.6, t_76 - 0.05, fmt=lambda v: F.MSF_2015_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    add(LitTxt(F.MSF_2015_WHAT_S, rx, ey - 55, 92, t_lay, t_wd, align="left", track=0.04))
    up2, rest2 = F.MSF_2015_JOBS_S[:5], F.MSF_2015_JOBS_S[6:]                        # "UP TO" + "7,800 MORE JOBS"
    assert up2 == "UP TO" and rest2 == "7,800 MORE JOBS"
    add(Txt(up2, rx, ey + 75, 84, t_lay, rgb=INK, align="left", track=0.04))
    Land(rx + tw(up2, 84) + 30, ey + 75, 110, 7800, t_78 - 0.05, fmt=lambda v: rest2, rgb=INK, font="cond", align="left",
         spin_from=t_lay, track=0.03, **SPIN)
    add(People(rx, ey + 120, F.MSF_N[1], 8, 140, 18, t_lay, steps=[(t_78 - 0.05, F.MSF_N[1])], each=0.02))
    add(LitTxt(F.MSF_2015_JOBS_SUB_S, rx, ey + 400, 80, t_lay, t_78 + 0.2, rgb=MUTE, align="left", track=0.05))
    note(F.MSF_UNIT_S, rx, ey + 560, t_lay, size=80, align="left")
    note(F.MSF_SRC_S[1], rx, ey + 650, t_lay, size=80, align="left")
    frame(L(74) + 0.45, ex - 5, ey + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(lx + 800, ey - 250))
    frame(t_125 + 0.3, ex - 2, ey + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(lx + 800, ey))
    frame(t_76 + 0.3, ex + 2, ey, SW, SH, zoom=0.90, rot=0.01, strength=0.25, radius=3200, light=(rx + 800, ey - 150))
    frame(t_78 + 0.3, ex + 5, ey - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.26, radius=3200, light=(rx + 800, ey + 200))
    frame(E(75) - 0.15, ex + 7, ey - 3, SW, SH, zoom=0.91, rot=0.03, strength=0.26, radius=3200, light=(rx + 800, ey + 200))

    # ================================================================ F  left after the sale: line 76
    fx, fy = ctx.st(5, 5)
    t_lay = L(76) - 0.6
    t_sold, t_fam, t_left = W(76, "sold"), W(76, "famous"), W(76, "left")
    lx = fx - 1760
    add(LitTxt(F.LEFT_HEAD_S, lx, fy - 520, 130, t_lay, t_lay + 0.2, align="left", track=0.04))
    add(Txt("2014", lx + tw(F.LEFT_HEAD_S, 130) + 60, fy - 520, 130, t_lay, rgb=MUTE, align="left", track=0.04))
    gx0, gy0, gw, gh = lx, fy - 110, 1240, 380
    add(Loop(gx0, gy0, gx0 + gw, gy0 + gh, t_lay, radii=(14, 14, 14, 14), width=10, rgb=(150, 128, 96), dash=(34, 24),
             dur=0.01))
    add(LitTxt(F.LEFT_GONE_S, gx0 + 90, gy0 + gh / 2 + 36, 104, t_lay, t_sold, rgb=MUTE, align="left", track=0.04))
    py0 = fy - 300
    for j, nm in enumerate(F.LEFT_PLANKS_S):
        add(Plank(fx + 470, py0 + j * 290, 1340, 230, t_lay, nm, lit_t=1e9, size=110, sfx=False))
    Land(fx + 1560, fy + 330, 560, 0, t_left - 0.05, fmt=lambda v: "?", rgb=ACCENT_DEEP, font="sten", align="center",
         spin_from=None)
    note(F.LEFT_SRC.replace("NOKIA ANNUAL REPORT (20-F) 2014", "NOKIA 20-F 2014"), lx, fy + 640, t_lay, size=80,
         align="left")
    add(Arrow((fx + 1500, fy + 760), (fx + 2700, fy + 760), E(76) - 0.05, dur=0.5, width=22, head=90, rgb=ACCENT_LT))
    add(Veil(board, fx - 2000, fy - 960, fx + 2000, fy + 960, E(76) + 0.05, strength=0.30))
    frame(L(76) + 0.45, fx - 4, fy + 3, SW, SH, zoom=0.89, rot=-0.02, strength=0.22, radius=3400, light=(fx - 300, fy - 200))
    frame(t_fam + 0.1, fx, fy + 1, SW, SH, zoom=0.895, rot=0.0, strength=0.22, radius=3400, light=(fx, fy - 100))
    frame(E(76) - 0.15, fx + 4, fy - 2, SW, SH, zoom=0.90, rot=0.02, strength=0.22, radius=3400, light=(fx + 600, fy))
