"""Chapter 4  IV · THE MODEL  (lines 50-62: the Global Delivery Model, Infosys's term: split each project into parts, some
at the client's own site, most in India, at the same time; about two thirds of billed work done in India (FY2004), 82% of
revenue from North America (FY1999); revenue $9.5M (FY1994) -> $68M (FY1998) -> $121M (FY1999); about 480 -> about 2,200
IT professionals; Y2K timing: nearly a quarter of revenue (FY1998), then about 6% (FY2000): it helped, then faded; "the
boldest idea ... was about who owned the company").  Row 4 (y = 12,600), travelled RIGHT -> LEFT: stations 4A..4F at
x = 27,000 ... 0, each one panel of the concertina; THE DOCK is each panel's TOP-LEFT corner (x - 1800 .. x - 800,
y - 800 .. y - 430: kept free).

Stations (ctx.st(4, k), k = 0..5 in visiting order):
    A k=0  lines 50-52  Infosys's 2004 sentence on a RECREATION page (INFOSYS 20-F · FILED 7 MAY 2004), 'Global Delivery
                        Model' highlighted and INFOSYS'S TERM tagged on "Global"; a PROJECT card (ILLUSTRATION) cut by a coral
                        scissors line on "Split", its eight parts come apart on "parts"; on "client's" all eight slide AT
                        THE SAME TIME, two to a CLIENT SITE card, six to an INDIA card (each card lit on its word); on
                        "same" both cards ping together and 'simultaneously' is highlighted on the page
    B k=1  lines 53-54  two paper discs (EACH DISC = 100%): IN INDIA · FY2004, the coral wedge lifts and ≈ 68% lands on "two"
                        (OF BILLED PERSON-MONTHS; 68.1% · INFOSYS 20-F · 7 MAY 2004); NORTH AMERICA · FY1999, 82% on
                        "eighty-two" (OF REVENUE; INFOSYS 20-F · 17 MAY 1999)
    C k=2  lines 55-58  REVENUE · US$ · ONE SCALE: paper bars FY1994 $9.5M (UNAUDITED, RESTATED) on "nine", FY1998 $68M on
                        "sixty-eight", FY1999 $121M on "hundred"; the camera first pushes in on the small FY1994 bar and pulls
                        back as FY1998's bar rises (the chapter's revealing move); IT PROFESSIONALS (NOT ALL STAFF), ONE DOT =
                        ONE PERSON: ≈ 480 (FY1994) printed on "four hundred", ≈ 2,200 (FY1998) on "two thousand"; the chain
                        re-tagged 1994 on "ninety-four"
    D k=3  line 59      PART OF IT: TIMING on "timing"; Y2K (coral) on "Y two K"; FIXING OLD SYSTEMS / BEFORE 2000 on
                        "fixing" ('YEAR 2000 CONVERSION PROJECTS' as the filings name it); a GENERIC punched card punched hole
                        by hole; a tear-off calendar flips 1999 -> 2000 on "new century"
    E k=4  lines 60-61  Y2K WORK · SHARE OF EACH YEAR'S REVENUE (EACH BAR = THAT YEAR'S REVENUE): two paper strips; the
                        FY1998 coral slip set down and 23.3% lands on "quarter" (a pencilled 'a quarter' tick at 25%), the
                        FY2000 slip and 6.3% on "six", a coral pencil line from one slip's end to the other; 'helped, then
                        faded' pencilled on "helped"
    F k=5  line 62      a paper disc THE COMPANY cut into twelve slices (a picture); the slices move apart on "owned"; WHO
                        OWNED IT? on "who"; NEXT: V · THE SHARE (lit on "clients", so it is read before the turn); the coral
                        arrow out LEFT along the card into the turn
Every number comes from ctx.F (facts.py; the stage-3 block). Facts land at once. Nothing here is keyed after E(62) + 0.4;
scene.py adds the turn (U4, J5).
"""
import kit
from kit import Txt
import skia

from items import (ACCENT, ACCENT_DEEP, DIMTXT, INK, MUTE, PAPER, Arrow, DotField, LitTxt, PaperBars, PaperDisc,
                   PhrasePage, Ping, ProjectCard, PunchCard, Rule, ShareStrip, SliceDisc, SlotCard, TearCalendar, Veil,
                   wrap_words)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, note = ctx.add, ctx.frame, ctx.note
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731

    def tag(text, x, y, t, size=90, rgb=ACCENT, align="left"):
        tg = kit.Tag(text, 0, 0, size, t, rgb=rgb, text_rgb=(255, 248, 240))
        tg.x = x + (tg.width(res) / 2 if align == "left" else -tg.width(res) / 2)
        tg.y = y
        return add(tg)

    def hold(t_a, t_b, x, y, z0=0.885, z1=0.900, dx=-10.0, light=None):
        """arrive on a station at t_a (framed), drift gently (leftwards: the row's direction) until t_b"""
        frame(t_a, x, y, zoom=z0, strength=0.24, light=light)
        frame(t_b, x + dx, y + 4, zoom=z1, strength=0.24, light=light)

    def page(x, y_top, w, lines, size, header, footer, hi, hs=66, t_in=0.0):
        """a PhrasePage whose height fits its lines; (x, y_top) = its top centre"""
        h = hs * 3.6 + len(lines) * 1.62 * size + hs * 2.2 + 30
        return add(PhrasePage(x, y_top + h / 2, w, h, t_in, lines, size=size, header=header, footer=footer, hi=hi, at=0,
                              rows=len(lines) + 2, hsize=hs)), h

    def spans(lines, phrase, t):
        """highlight entries for a phrase that may wrap over several of `lines` (consecutive pieces)"""
        full = " ".join(lines)
        i0 = full.index(phrase)
        i1 = i0 + len(phrase)
        out, pos = [], 0
        for k, s_ in enumerate(lines):
            a_, b_ = max(i0, pos), min(i1, pos + len(s_))
            if a_ < b_:
                out.append((k, s_[a_ - pos:b_ - pos], t + 0.12 * len(out)))
            pos += len(s_) + 1
        return out

    # ================================================================ A  the Global Delivery Model: lines 50-52
    ax, ay = ctx.st(4, 0)
    ta = L(50) - 0.6
    t_gdm, t_split, t_parts = W(50, "Global"), W(51, "Split"), W(51, "parts")
    t_cli, t_ind, t_same = W(52, "client's"), W(52, "India"), W(52, "same")
    PW = 2560.0
    PX = ax + 1790 - PW / 2
    gl = wrap_words(res, "\u201c" + F.GDM_IN_ITS_WORDS + "\u201d", 70, PW * 0.82 - 10, "serif")
    hi = (spans(gl, "Global Delivery Model", t_gdm - 0.05) + spans(gl, "divide projects into components", t_split - 0.05)
          + spans(gl, "at the client site", t_cli - 0.05) + spans(gl, "in India", t_ind - 0.05)
          + spans(gl, "simultaneously", t_same - 0.05))
    pg, ph = page(PX, ay - 820, PW, gl, 70, F.SRC_20F04.replace("FY2004 · ", ""), F.GDM_FOOT, hi, t_in=ta)
    tag(F.GDM_TERM_S, PX + PW / 2 - PW * 0.09, ay - 820 + 52, t_gdm, size=76, align="right")
    # the project card (centre bottom) and the two destination cards: CLIENT SITE (left), INDIA (right)
    PCW, PCH, BAND = 960.0, 610.0, 170.0
    pcx, pcy = ax - 280, ay + 30 + PCH / 2
    cols, rows = 4, 2
    pw_, ph_ = (PCW - 80) / cols, (PCH - BAND - 40) / rows           # one part (at rest)
    ins = 14.0
    sw, sh = pw_ - 2 * ins, ph_ - 2 * ins                            # a part once it has come apart
    # CLIENT SITE: two slots stacked
    CSW, CSX0, CSY0 = 820.0, ax - 1780, ay - 330
    cs_slots = [skia.Rect.MakeXYWH(CSX0 + CSW / 2 - sw / 2, ay - 120 + k * (sh + 40), sw, sh) for k in range(2)]
    CSH = cs_slots[-1].bottom() + 60 - CSY0
    add(SlotCard(CSX0 + CSW / 2, CSY0 + CSH / 2, CSW, CSH, ta + 0.1, t_cli, slots=cs_slots))
    add(LitTxt(F.SITE_S, CSX0 + 70, CSY0 + 120, 92, ta, t_cli, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    # INDIA: six slots, 3 x 2
    IW, IX0, IY0 = 1330.0, ax + 460, ay + 30
    gx = (IW - 3 * sw) / 4
    in_slots = [skia.Rect.MakeXYWH(IX0 + gx + (k % 3) * (sw + gx), IY0 + BAND + 10 + (k // 3) * (sh + 34), sw, sh)
                for k in range(6)]
    IH = in_slots[-1].bottom() + 50 - IY0
    add(SlotCard(IX0 + IW / 2, IY0 + IH / 2, IW, IH, ta + 0.15, t_ind, slots=in_slots))
    add(LitTxt(F.INDIA_S, IX0 + 70, IY0 + 125, 120, ta, t_ind, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.02, font="fig"))
    # the parts: the left column to the client site, the rest to India, ALL AT ONCE from "client's"
    t_go = t_cli - 0.1
    site_parts = [0, 4]
    india_parts = [1, 2, 3, 5, 6, 7]
    moves = [(i, t_go, (cs_slots[k].centerX(), cs_slots[k].centerY()), 1.25) for k, i in enumerate(site_parts)]
    moves += [(i, t_go, (in_slots[k].centerX(), in_slots[k].centerY()), 1.25) for k, i in enumerate(india_parts)]
    add(ProjectCard(pcx, pcy, PCW, PCH, ta + 0.05, t_split - 0.05, t_parts - 0.1, cols, rows, moves=moves,
                    title=F.PROJ_S, band=BAND))
    note(F.PROJ_SUB_S, CSX0, ay + 720, ta, size=76, align="left")
    for (x_, y_) in ((CSX0 + CSW / 2, cs_slots[0].bottom() + 20), (IX0 + IW / 2, in_slots[0].bottom() + 17)):
        add(Ping(x_, y_, t_same, r=260, sfx=(x_ < ax)))
    ctx.hop(4, 0, L(50) + 1.0)
    hold(L(50) + 0.45, E(50) - 0.05, ax, ay, light=(PX, ay - 450))
    frame(t_split + 0.15, ax - 15, ay + 6, zoom=0.895, strength=0.24, light=(pcx, pcy))
    frame(t_cli + 0.3, ax - 25, ay + 10, zoom=0.90, strength=0.24, light=(ax, ay + 250))
    frame(E(52) - 0.05, ax - 35, ay + 12, zoom=0.905, strength=0.24, light=(ax + 300, ay + 100))

    # ================================================================ B  two discs: ≈ 68% in India (FY2004), 82% NA (FY1999): 53-54
    bx, by = ctx.st(4, 1)
    tb = L(53) - 0.7
    t_two, t_chg = W(53, "two"), W(53, "charged")
    t_82, t_rev, t_na = W(54, "eighty-two"), W(54, "revenue"), W(54, "North")
    c1, c2, DY, R_ = bx - 1000, bx + 920, by + 50, 285.0
    short = lambda s_: s_.replace("FY2004 · FILED ", "").replace("FY1999 · FILED ", "")                 # noqa: E731
    cols_ = [(c1, F.OFFSHORE_SHARE_FY2004, t_two, "IN INDIA · FY2004", t_two, F.OFF_FIG_S, F.OFF_L1_S, t_chg,
              short(F.OFF_SRC_S), 520),
             (c2, F.NORTH_AMERICA_SHARE["FY1999"], t_82, "NORTH AMERICA · FY1999", t_na, F.NA_FIG_S, "OF REVENUE", t_rev,
              short(F.NA_SRC_S), 540)]
    for k, (cx_, frac, tl, head_, th, fig, l1, tl1, src, fy_) in enumerate(cols_):
        add(LitTxt(head_, cx_, by - 320, 92, tb, th, rgb=INK, dim_rgb=DIMTXT, align="center", track=0.05))
        add(PaperDisc(cx_, DY, R_, tb + 0.1 * k, frac, tl - 0.12, lift=70))
        add(ctx.Land(cx_, by + fy_, 180, frac * 100, tl, fmt=lambda v, s_=fig: s_, font="fig", align="center",
                     rgb=ACCENT_DEEP, spin_from=tb))
        add(LitTxt(l1, cx_, by + fy_ + 92, 84, tb, tl1, rgb=INK, dim_rgb=DIMTXT, align="center", track=0.05))
        note(src, cx_, by + fy_ + 178, tb, size=76, align="center")
    tag(F.UNIT_DISC4, bx + 1780, by - 720, tb + 0.2, size=80, align="right")
    ctx.hop(4, 1, L(53) + 0.35)
    hold(L(53) + 0.45, E(53) - 0.05, bx, by, light=(c1, by + 150))
    frame(L(54) + 0.25, bx - 15, by + 6, zoom=0.90, strength=0.24, light=(c2, by + 150))
    frame(E(54) - 0.05, bx - 25, by + 10, zoom=0.905, strength=0.24, light=(c2 - 300, by + 200))

    # ================================================================ C  revenue on one scale; IT professionals as dots: 55-58
    cx, cy = ctx.st(4, 2)
    tc = L(55) - 0.7
    t_94, t_95, t_68 = W(55, "ninety-four"), W(55, "nine and"), W(56, "sixty-eight")
    t_480, t_2200, t_121 = W(57, "four hundred"), W(57, "two thousand"), W(58, "hundred")
    BASE, UNIT, BW = cy + 470, 6.5, 290.0
    bxs = [cx + 350, cx + 950, cx + 1500]
    bt = [t_95 - 0.1, t_68 - 0.1, t_121 - 0.1]
    bars = add(PaperBars(BASE, [(bxs[i], F.REV_BARS[i][1], bt[i], "accent" if i == 2 else "paper") for i in range(3)], BW,
                         UNIT, tc, base=(cx + 120, cx + 1720)))
    add(Txt(F.REV_HEAD_S, cx + 120, cy - 700, 84, tc, rgb=MUTE, align="left", track=0.07))
    for i, (fy, val, s_) in enumerate(F.REV_BARS):
        ttl = [t_95, t_68, t_121][i]
        add(ctx.Land(bxs[i], bars.top(i) - 40, 130 if i else 120, val, ttl, fmt=lambda v, s2=s_: s2, font="fig",
                     align="center", rgb=ACCENT_DEEP if i == 2 else INK, spin_from=tc))
        add(Txt(fy, bxs[i], BASE + 92, 80, tc, rgb=INK, align="center", track=0.04))
    add(Txt(F.REV94_NOTE_S, bxs[0], bars.top(0) - 40 - 126, 76, tc, rgb=MUTE, align="center", track=0.04))
    note(F.REV_SRC_A.replace("INFOSYS PROSPECTUS (NASDAQ)", "PROSPECTUS"), cx + 120, cy - 615, tc, size=76, align="left")
    note(F.REV_SRC_B.replace("INFOSYS ", "").replace("FY1999 · FILED ", ""), cx + 120, cy - 530, tc, size=76, align="left")
    # IT professionals: two dot blocks at one pitch (one dot = one person), bottom-aligned on the base
    P = F.PPL_PITCH
    (c4, r4), (c8, r8) = F.PPL_GRID[F.PPL_94], F.PPL_GRID[F.PPL_98]
    x8 = cx - 140 - c8 * P
    x4 = cx - 1650
    add(DotField(x4, BASE - r4 * P, c4, r4, F.PPL_94, P, tc, print_t=t_480 - 0.05, reveal=0.35))
    add(DotField(x8, BASE - r8 * P, c8, r8, F.PPL_98, P, tc, print_t=t_2200 - 0.05, reveal=0.6))
    add(ctx.Land(x4 + c4 * P / 2, BASE - r4 * P - 50, 150, F.PPL_94, t_480, fmt=lambda v: F.PPL_94_S, font="fig",
                 align="center", rgb=INK, spin_from=tc))
    add(ctx.Land(x8 + c8 * P / 2, BASE - r8 * P - 50, 150, F.PPL_98, t_2200, fmt=lambda v: F.PPL_98_S, font="fig",
                 align="center", rgb=ACCENT_DEEP, spin_from=tc))
    for (xc_, fy) in ((x4 + c4 * P / 2, F.PPL_FY[0]), (x8 + c8 * P / 2, F.PPL_FY[1])):
        add(Txt(fy, xc_, BASE + 92, 80, tc, rgb=INK, align="center", track=0.04))
    add(LitTxt(F.PPL_HEAD_S, cx - 1780, cy - 330, 96, tc, W(57, "professionals"), rgb=INK, dim_rgb=DIMTXT, align="left",
               track=0.06))
    note(F.PPL_NOTE_S, cx - 1780, cy - 240, tc, size=76, align="left")
    tag(F.UNIT_DOT, cx - 1780, cy - 125, tc + 0.2, size=70)
    note(F.SRC_F1.replace(" (NASDAQ)", ""), cx - 1780, cy + 650, tc, size=76, align="left")
    ctx.tags.append((t_94, F.TAG_1994))
    add(Ping(*ctx.dock(4, 2), t_94 + 0.05, r=200))
    ctx.hop(4, 2, L(55) + 0.35)
    frame(L(55) + 0.45, cx, cy, zoom=0.885, strength=0.24, light=(cx + 600, cy))
    # push in on the small FY1994 bar (its figure lands big), then pull back as FY1998's bar rises: the scale revealed
    hx, hy = cx + 575, cy + 350
    ctx.cam(t_95 - 0.55, hx, hy, 2.6, 0.0, radius=900, strength=0.16)
    ctx.cam(E(55) + 0.1, hx - 6, hy + 3, 2.66, 0.0, radius=900, strength=0.16)
    frame(t_68 + 0.25, cx - 10, cy + 4, zoom=0.895, strength=0.24, light=(cx + 900, cy + 100))
    frame(L(57) + 0.4, cx - 15, cy + 6, zoom=0.90, strength=0.24, light=(cx - 900, cy + 200))
    frame(E(57) - 0.05, cx - 25, cy + 10, zoom=0.90, strength=0.24, light=(cx - 800, cy + 250))
    frame(t_121 + 0.3, cx - 30, cy + 12, zoom=0.905, strength=0.24, light=(cx + 1100, cy - 100))
    frame(E(58) - 0.05, cx - 35, cy + 14, zoom=0.905, strength=0.24, light=(cx + 400, cy))

    # ================================================================ D  Y2K: fixing old systems before 2000: line 59
    dx_, dy_ = ctx.st(4, 3)
    td = L(59) - 0.7
    t_tim, t_y2k, t_fix, t_new = W(59, "timing"), W(59, "Y"), W(59, "fixing"), W(59, "new")
    add(LitTxt(F.Y2K_TIMING_S, dx_ - 1780, dy_ - 330, 92, td, t_tim, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    add(LitTxt(F.Y2K_S, dx_ - 1780, dy_ - 40, 300, td, t_y2k, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left", track=0.0,
               font="fig"))
    fx1, fx2 = F.Y2K_FIX_S.split(" BEFORE ")
    add(LitTxt(fx1, dx_ - 1780, dy_ + 100, 88, td, t_fix, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    add(LitTxt("BEFORE " + fx2, dx_ - 1780, dy_ + 200, 88, td, t_fix, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    note(F.Y2K_TERM_S, dx_ - 1780, dy_ + 320, td, size=80, align="left")
    note(F.Y2K_TERM_SRC_S, dx_ - 1780, dy_ + 405, td, size=76, align="left")
    PCX, PCY, PCW_, PCH_ = dx_ + 560, dy_ - 470, 1320.0, 580.0
    add(PunchCard(PCX, PCY, PCW_, PCH_, td + 0.05, t_fix - 0.05, n=34, step=0.033, rot=-2.0))
    note(F.PUNCH_NOTE_S, PCX - PCW_ / 2, PCY + PCH_ / 2 + 110, td, size=76, align="left")
    add(TearCalendar(dx_ + 1000, dy_ + 350, 900, 760, td + 0.1, t_new - 0.08, str(F.Y2K_CAL[0]), str(F.Y2K_CAL[1])))
    ctx.hop(4, 3, L(59) + 0.35)
    hold(L(59) + 0.45, t_fix - 0.1, dx_, dy_, light=(dx_ - 1100, dy_ - 100))
    frame(t_fix + 0.4, dx_ - 15, dy_ + 6, zoom=0.895, strength=0.24, light=(PCX, PCY))
    frame(t_new - 0.1, dx_ - 18, dy_ + 7, zoom=0.90, strength=0.24, light=(dx_ + 1000, dy_ + 300))
    frame(E(59) - 0.2, dx_ - 20, dy_ + 8, zoom=0.90, strength=0.24, light=(dx_ + 1000, dy_ + 350))

    # ================================================================ E  Y2K's share: 23.3% (FY1998) -> 6.3% (FY2000): lines 60-61
    ex, ey = ctx.st(4, 4)
    te = L(60) - 0.7
    t_q, t_six, t_help = W(60, "quarter"), W(61, "six"), W(61, "helped")
    add(Txt(F.Y2K_BAR_HEAD_S, ex - 700, ey - 640, 88, te, rgb=MUTE, align="left", track=0.06))
    tag(F.UNIT_Y2K, ex - 700, ey - 560, te + 0.2, size=76)
    SX, SWD, SH_ = ex - 1300, 2560.0, 170.0
    rows_y = [ey - 160, ey + 330]
    slips = []
    for k, ((fy, frac, fig, src), yk, tt) in enumerate(zip(F.Y2K_ROWS, rows_y, (t_q, t_six))):
        s_ = add(ShareStrip(SX, yk, SWD, SH_, te + 0.1 * k, frac, tt - 0.12))
        slips.append(s_)
        add(Txt(fy, ex - 1780, yk + 30, 88, te, rgb=INK, align="left", track=0.04))
        add(ctx.Land(ex + 1780, yk - SH_ / 2 - 40, 170, frac * 100, tt, fmt=lambda v, s2=fig: s2, font="fig", align="right",
                     rgb=ACCENT_DEEP, spin_from=te))
        note(src, SX + SWD, yk + SH_ / 2 + 95, te, size=76, align="right")
    qx = SX + SWD * F.QUARTER_MARK
    add(Rule((qx, rows_y[0] - SH_ / 2 - 70), (qx, rows_y[0] + SH_ / 2 + 10), t_q, dur=0.25, width=8, rgb=ACCENT, sfx=True))
    add(LitTxt("a quarter", qx + 30, rows_y[0] - SH_ / 2 - 40, 90, te, t_q, rgb=ACCENT_DEEP, dim_rgb=PAPER, align="left",
               track=0.0, font="hand"))
    add(Arrow((slips[0].slip_right(), rows_y[0] + SH_ / 2 + 8), (slips[1].slip_right() + 6, rows_y[1] - SH_ / 2 - 12),
              t_six - 0.05, dur=0.4, width=8, head=40, rgb=ACCENT, dash=(20, 14)))
    add(LitTxt(F.FADE_S, ex + 1780, ey + 690, 130, te, t_help, rgb=ACCENT_DEEP, dim_rgb=PAPER, align="right", track=0.0,
               font="hand"))
    ctx.hop(4, 4, L(60) + 0.4, dur=1.0)
    hold(L(60) + 0.47, E(60) - 0.05, ex, ey, light=(ex - 500, ey - 150))
    frame(L(61) + 0.2, ex - 15, ey + 6, zoom=0.90, strength=0.24, light=(ex - 700, ey + 300))
    frame(E(61) - 0.05, ex - 25, ey + 10, zoom=0.905, strength=0.24, light=(ex + 600, ey + 400))

    # ================================================================ F  who owned it? next: line 62
    fx, fy = ctx.st(4, 5)
    tf = L(62) - 0.8
    t_idea, t_cl, t_who, t_own = W(62, "idea"), W(62, "clients"), W(62, "who"), W(62, "owned")
    DX, DYc, DR = fx - 560, fy + 250, 400.0
    add(SliceDisc(DX, DYc, DR, tf, 12, t_own - 0.05, spread=50))
    add(LitTxt(F.OWN_DISC_S, DX, fy - 345, 92, tf, t_idea, rgb=INK, dim_rgb=DIMTXT, align="center", track=0.06))
    note(F.OWN_DISC_SUB_S, DX, fy - 262, tf, size=76, align="center")
    add(LitTxt(F.OWN_Q_S, fx + 1780, fy - 40, 190, tf, t_who, rgb=INK, dim_rgb=DIMTXT, align="right", track=0.0, font="fig"))
    add(LitTxt(F.NEXT_4, fx + 1780, fy + 200, 104, tf, t_cl, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="right", track=0.05))
    ctx.hop(4, 5, L(62) + 0.35)
    frame(L(62) + 0.45, fx, fy, zoom=0.89, strength=0.24, light=(DX, DYc))
    frame(t_who - 0.1, fx - 8, fy + 3, zoom=0.895, strength=0.24, light=(fx + 700, fy))
    frame(E(62) - 0.15, fx - 12, fy + 4, zoom=0.90, strength=0.24, light=(fx + 300, fy))
    add(Arrow((fx - 1850, fy - 560), (fx - 2650, fy - 560), E(62) - 0.05, dur=0.35, width=18, head=60, rgb=ACCENT))
    add(Veil(ctx.board, fx - 2700, fy - 1050, fx + 2700, fy + 1050, E(62) + 0.25, strength=0.30))
