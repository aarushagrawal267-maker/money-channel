"""Chapter 2  II · SELL THE PAST  (lines 22-31: the early 1990s to 2000).  Reach 2 (y = 4,200), flowing RIGHT -> LEFT:
stations 2A..2F at x = 27,000, 21,600 ... 0 (ctx.st(2, k), k = 0..5 in visiting order), each a pale pine raft.

Stations:
    A k=0  lines 22-23  EARLY 1990s (lands on "nineteen nineties"); the TELECOMS plank lit on "telecoms" with a generic
                        mast and phone whose violet link draws on; THE CORE BUSINESS (violet) and a violet loop round
                        the plank on "core business" ('A STRATEGIC DECISION' · 20-F 2014); right, a plain NAME PLANK
                        JORMA OLLILA (role and date only: no portrait) lit on "Jorma Ollila", PRESIDENT, NOKIA MOBILE
                        PHONES / 1990-1992 on "run", CEO FROM 1992 (violet) lands on "nineteen ninety-two" (20-F 2001)
    B k=1  lines 24-26  THE SELL-OFF: 1E's planks return as NINE (F.SOLD_S, three rows), each lit and SOLD sprayed in
                        violet on its word; the TELECOMS plank (kept) at the right; on "almost all of it was gone" seven
                        planks are pushed off the raft's downstream (left) end and drift away with the current; DIVESTED
                        1989-1996 lands on "nineteen ninety-six"; RUBBER and FOOTWEAR go last on "rubber boots"; KEPT is
                        sprayed on TELECOMS; the camera eases back so the drifting planks show on the water
    C k=2  lines 27-28  1997 (lands on its year), ten GENERIC phones of which 1.9 light on "nineteen percent", 19% (violet)
                        OF ALL MOBILE PHONES SOLD · NOKIA'S OWN ESTIMATE (20-F 2001); right, 1998 (lands on its year) and a
                        stencil plate through which NO. 1 is sprayed violet on "world leader": WORLD LEADER · MOBILE
                        PHONES · 'A POSITION NOKIA HAS HELD SINCE 1998' (20-F 2008)
    D k=3  line 29      2000 (lands on "two thousand"); the same ten phones lit to 1.9 (1997: 19%) light on to 3.2 on
                        "thirty-two": ≈ 32% (violet) · 2000 · NOKIA'S OWN ESTIMATE; NET SALES on ONE scale (ONE LOG = €1
                        BILLION, said on screen): 1997 8.8 logs €8.8B, 2000 a boom that grows from "yearly sales" to land
                        on "thirty point four" (€30.4B violet); MORE THAN 3× (COMPUTED) on "tripled"; nominal euros
    E k=4  line 30      FINLAND · NOKIA'S PART OF GDP: a tally board of 100 LOG ENDS (= the whole economy; one = 1%): one
                        end painted violet on "Nokia's" (1995: 1%), three more on "quadrupled"; ≈ 4% (violet) lands on
                        "four" (ETLA, 2010)
    F k=5  line 31      THE PAST (9 BUSINESSES · 1989-1996: nine small sold planks) -> a violet arrow PAID FOR -> THE
                        FUTURE (the TELECOMS plank, mast and phone), lit on "past", "pay", "future"; right, a TALLY STICK:
                        its first notch cut violet on "sold" (1ST SELL-OFF · 1989-1996), the second only pencilled on
                        "again" with a "?" (the plant for line 87 "Twice.": chapter VI cuts it); the violet arrow out LEFT
Every number comes from ctx.F (facts.py, stage-2 block). Facts land with Land (no roll; "?" before the word); the logs,
phones and log ends are pictures of a stated unit. Nothing here is added after E(31) + 0.4; scene.py adds the turn.
"""
import kit
from kit import Txt
from engine import ramp

from items import (ACCENT, ACCENT_DEEP, ACCENT_LT, DIMTXT, GHOST, INK, MUTE, Arrow, LitTxt, LogBoom, LogEnds, Loop,
                   MastPhone, NamePlank, Plank, ShareRow, SoldPlank, Spray, Tally, Veil)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note = ctx.add, ctx.frame, ctx.head, ctx.note
    board = ctx.board
    SW, SH = ctx.SW, ctx.SH
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731
    SPIN = dict(spin_rgb=DIMTXT, accent=(160, 140, 108))

    def Land(*a, **k):
        return add(ctx.Land(*a, **k))

    def tag(text, x, y, t, size=96, rgb=ACCENT):
        """a violet tag (TOP-LEFT at x, y), light type"""
        tg = kit.Tag(text, 0, 0, size, t, rgb=rgb, text_rgb=(250, 246, 255))
        tg.x = x + tg.width(res) / 2
        tg.y = y
        return add(tg)

    # ================================================================ A  telecoms as the core; the new CEO: lines 22-23
    ax, ay = ctx.st(2, 0)
    t_lay = L(22) - 0.6
    t_90s, t_tel, t_core = W(22, "nineteen nineties"), W(22, "telecoms"), W(22, "core business")
    t_jo, t_run, t_92 = W(23, "Jorma"), W(23, "run its"), W(23, "nineteen ninety-two")
    lx = ax - 1760
    Land(lx, ay - 430, 300, 1990, t_90s - 0.05, fmt=lambda v: F.EARLY_S, rgb=INK, font="sten", align="left",
         spin_from=t_lay, **SPIN)
    pw_, ph_ = 1560, 270
    pcx, pcy = lx + pw_ / 2, ay - 160
    add(Plank(pcx, pcy, pw_, ph_, t_lay, F.CORE_PLANK_S, lit_t=t_tel, size=170))
    add(Loop(pcx - pw_ / 2 - 44, pcy - ph_ / 2 - 40, pcx + pw_ / 2 + 44, pcy + ph_ / 2 + 40, t_core - 0.05,
             radii=(70, 70, 70, 70), width=14, dur=0.45))
    add(LitTxt(F.CORE_S, lx, ay + 135, 116, t_lay, t_core, rgb=ACCENT_DEEP, align="left", track=0.05))
    add(LitTxt(F.DECISION_SRC.split(" · ")[1] + " · NOKIA 20-F 2014", lx, ay + 240, 84, t_lay, t_core + 0.2, rgb=MUTE,
               align="left", track=0.05))
    add(MastPhone(lx + 1130, ay + 745, t_lay, t_tel + 0.1, s=1.15, gap=640))
    rx = ax + 200
    add(NamePlank(rx + 790, ay - 320, 1580, 330, t_lay, F.OLLILA_NAME_S, lit_t=t_jo, size=160))
    pres, yrs = F.OLLILA_BEFORE_S.split(" · ")
    add(LitTxt(pres, rx, ay - 20, 100, t_lay, t_run, align="left", track=0.04))
    add(LitTxt(yrs.replace("-92", "-1992"), rx, ay + 80, 88, t_lay, t_run + 0.15, rgb=MUTE, align="left", track=0.06))
    Land(rx, ay + 440, 220, 1992, t_92 - 0.05, fmt=lambda v: F.OLLILA_CEO_S, rgb=ACCENT_DEEP, font="cond", align="left",
         spin_from=t_lay, track=0.03, **SPIN)
    note(F.OLLILA_SRC, rx, ay + 560, t_lay, size=80, align="left")
    frame(L(22) + 0.50, ax - 6, ay + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.24, radius=3200, light=(lx + 700, ay - 200))
    frame(t_core + 0.3, ax - 2, ay + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.25, radius=3200, light=(lx + 800, ay))
    frame(t_jo + 0.3, ax + 2, ay, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3200, light=(rx + 800, ay - 200))
    frame(t_92 + 0.3, ax + 5, ay - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.26, radius=3200, light=(rx + 700, ay + 150))
    frame(E(23) - 0.15, ax + 7, ay - 3, SW, SH, zoom=0.91, rot=0.03, strength=0.26, radius=3200, light=(rx + 700, ay + 150))

    # ================================================================ B  the sell-off: lines 24-26
    bx, by = ctx.st(2, 1)
    t_lay = L(24) - 0.6
    words = {"PAPER": W(24, "paper"), "PERSONAL COMPUTERS": W(24, "computers"), "RUBBER": W(24, "rubber"),
             "FOOTWEAR": W(24, "footwear"), "CHEMICALS": W(25, "chemicals"), "POWER PLANT": W(25, "power"),
             "CABLE": W(25, "cables"), "ALUMINIUM": W(25, "aluminium"), "TELEVISION": W(25, "televisions")}
    assert set(words) == set(F.SOLD_S)
    t_96, t_almost, t_gone = W(26, "nineteen ninety-six"), W(26, "almost"), W(26, "gone")
    t_rub, t_boots = W(26, "rubber"), W(26, "boots")
    head(F.SOLD_HEAD_S, bx - 1780, by - 640, t_lay, size=100, align="left")
    Land(bx - 1780 + tw(F.SOLD_HEAD_S, 100, "cond", 0.07) + 70, by - 640, 100, 1996, t_96 - 0.05,
         fmt=lambda v: F.SOLD_YEARS_S2, rgb=INK, align="left", spin_from=t_lay, track=0.05, **SPIN)
    edge = bx - 1950                                             # the raft's downstream (left) end
    widths = {"PAPER": 560, "PERSONAL COMPUTERS": 1180, "RUBBER": 620, "CHEMICALS": 760, "POWER PLANT": 860,
              "FOOTWEAR": 760, "CABLE": 560, "ALUMINIUM": 800, "TELEVISION": 900}
    row_y = (by - 360, by + 40, by + 440)
    lanes = (-160, 0, 160)                                       # the rows spread a little as they drift and sink
    pushes = [W(26, "almost") + 0.05 + 0.21 * i for i in range(7)]
    order = ["PAPER", "PERSONAL COMPUTERS", "CHEMICALS", "POWER PLANT", "CABLE", "ALUMINIUM", "TELEVISION"]
    push_t = dict(zip(order, pushes))
    push_t["RUBBER"], push_t["FOOTWEAR"] = t_rub + 0.02, t_boots + 0.02
    for r, names in enumerate(F.SOLD_ROWS):
        x = bx - 1780
        for j, nm in enumerate(names):
            w = widths[nm]
            tw_ = words[nm]
            add(SoldPlank(x + w / 2, row_y[r], w, 300, t_lay, nm, lit_t=tw_ - 0.05, sold_t=tw_ + 0.08,
                          push_t=push_t[nm], edge_x=edge, dir=-1, size=118, lane=lanes[r] + 40 * j,
                          spin=(1 if (r + j) % 2 else -1)))
            x += w + 50
    tx_, tw2 = bx + 1300, 920
    add(Plank(tx_, by + 40, tw2, 820, t_lay, F.CORE_PLANK_S, lit_t=t_lay, size=150))
    add(Spray(F.KEPT_SPRAY_S, tx_, by + 330, 210, t_gone + 0.15, rot=-6, dur=0.35))
    note(F.SOLD_SRC, bx - 1780, by + 720, t_lay, size=80, align="left")
    frame(L(24) + 0.45, bx - 6, by + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.24, radius=3200, light=(bx - 600, by - 300))
    frame(W(24, "rubber") + 0.2, bx - 3, by + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.25, radius=3200,
          light=(bx - 500, by - 100))
    frame(W(25, "power") + 0.2, bx, by, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3200, light=(bx - 500, by + 100))
    frame(E(25) + 0.1, bx - 40, by, SW, SH, zoom=0.895, rot=0.01, strength=0.25, radius=3300, light=(bx - 500, by + 200))
    frame(t_almost + 0.6, bx - 260, by + 10, SW, SH, zoom=0.84, rot=0.02, strength=0.22, radius=3600,
          light=(bx - 1600, by))
    frame(E(26) - 0.15, bx - 330, by + 14, SW, SH, zoom=0.83, rot=0.03, strength=0.22, radius=3600, light=(bx - 900, by))

    # ================================================================ C  1997: 19%; 1998: No. 1: lines 27-28
    cx, cy = ctx.st(2, 2)
    t_lay = L(27) - 0.6
    t_97, t_19 = W(27, "nineteen ninety-seven"), W(27, "nineteen percent")
    t_98, t_lead = W(28, "nineteen ninety-eight"), W(28, "world leader")
    lx = cx - 1760
    Land(lx, cy - 400, 340, 1997, t_97 - 0.05, fmt=lambda v: F.SHARE97_YEAR_S, rgb=INK, font="sten", align="left",
         spin_from=t_lay, **SPIN)
    add(ShareRow(lx + 760, cy + 20, 10, t_lay, [(t_19, F.LIT_1997)], w=118, h=250, gap=36))
    Land(lx, cy + 470, 300, 19, t_19, fmt=lambda v: F.SHARE97_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    sx_ = lx + tw("19%", 300, "fig", 0.03) + 60
    add(LitTxt(F.SHARE_LABEL_S, sx_, cy + 330, 92, t_lay, t_19 + 0.1, align="left", track=0.04, max_w=1520 - sx_ + lx))
    add(LitTxt(F.NOKIA_EST, sx_, cy + 430, 84, t_lay, t_19 + 0.2, rgb=MUTE, align="left", track=0.05))
    note(F.SRC_20F01, lx, cy + 600, t_lay, size=80, align="left")
    rx = cx + 250
    Land(rx, cy - 400, 340, 1998, t_98 - 0.05, fmt=lambda v: F.NO1_YEAR_S, rgb=INK, font="sten", align="left",
         spin_from=t_lay, **SPIN)
    add(Spray(F.NO1_SPRAY_S, rx + 740, cy + 150, 470, t_lead - 0.05, rot=-4, dur=0.4, plate_from=t_lay))
    add(LitTxt(F.NO1_LABEL_S, rx, cy + 400, 104, t_lay, t_lead + 0.1, align="left", track=0.04))
    add(Txt(F.NO1_QUOTE_S, rx, cy + 500, 84, t_98, rgb=MUTE, align="left", track=0.04))
    note(F.NO1_SRC, rx, cy + 600, t_lay, size=80, align="left")
    frame(L(27) + 0.45, cx - 6, cy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.24, radius=3200, light=(lx + 800, cy - 100))
    frame(t_19 + 0.3, cx - 2, cy + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.25, radius=3200, light=(lx + 800, cy + 200))
    frame(t_98 + 0.3, cx + 2, cy, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3200, light=(rx + 800, cy - 100))
    frame(t_lead + 0.3, cx + 5, cy - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.26, radius=3200, light=(rx + 800, cy + 150))
    frame(E(28) - 0.15, cx + 7, cy - 3, SW, SH, zoom=0.91, rot=0.03, strength=0.26, radius=3200, light=(rx + 800, cy + 150))

    # ================================================================ D  2000: ≈ 32%; sales more than tripled: line 29
    dx, dy = ctx.st(2, 3)
    t_lay = L(29) - 0.6
    t_2000, t_32 = W(29, "two thousand"), W(29, "thirty-two")
    t_sales, t_tri, t_304 = W(29, "yearly sales"), W(29, "tripled"), W(29, "thirty point four")
    lx = dx - 1760
    head("SHARE OF ALL PHONES", lx, dy - 650, t_lay, size=96, align="left")
    add(ShareRow(lx + 690, dy - 390, 10, t_lay, [(t_lay + 0.2, F.LIT_1997), (t_32, F.LIT_2000)], w=104, h=220, gap=34))
    px_ = lx + 1450
    add(Txt(F.SHARE_RECAP_S, px_, dy - 540, 92, t_lay, rgb=MUTE, align="left", track=0.04))
    Land(px_, dy - 260, 270, 32, t_32, fmt=lambda v: F.SHARE00_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    add(LitTxt(F.SHARE00_YEAR_S + " · " + F.NOKIA_EST, px_, dy - 160, 80, t_lay, t_32 + 0.15, rgb=MUTE, align="left",
               track=0.05))
    Land(dx + 1760, dy - 330, 330, 2000, t_2000 - 0.05, fmt=lambda v: F.SHARE00_YEAR_S, rgb=INK, font="sten",
         align="right", spin_from=t_lay, **SPIN)
    head("NET SALES · " + F.UNIT_LOG_B, lx, dy - 10, t_lay, size=96, align="left")
    PITCH, D_, LEN, BG = 54.0, 46.0, 250.0, 36.0
    bx0 = lx + 330
    add(Txt(F.SHARE97_YEAR_S, lx, dy + 225, 110, t_lay, rgb=INK, align="left", track=0.04, font="cond"))
    b97 = add(LogBoom(bx0, dy + 190, F.LOGS_SALES_1997, t_lay, fill_t=t_lay, fill_dur=0.0, pitch=PITCH, d=D_, length=LEN,
                      bgap=BG, sfx=False))
    add(Txt(F.SALES_1997_SS, b97.x_at(8) + D_ / 2 + 70, dy + 235, 130, t_lay, rgb=INK, align="left", track=0.02))
    add(Txt(F.SHARE00_YEAR_S, lx, dy + 535, 110, t_lay, rgb=INK, align="left", track=0.04))
    b00 = add(LogBoom(bx0, dy + 500, F.LOGS_SALES_2000, t_lay, fill_t=t_sales, fill_dur=t_304 - t_sales - 0.05,
                      pitch=PITCH, d=D_, length=LEN, bgap=BG, faint=0.2))
    vx = b00.x_at(30) + D_ / 2 + 70
    Land(vx, dy + 585, 230, 30.4, t_304, fmt=lambda v: F.SALES_2000_SS, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    mx = dx + 900
    Land(mx, dy + 235, 120, 3, t_tri, fmt=lambda v: F.SALES_MULT_S, rgb=ACCENT_DEEP, font="cond", align="left",
         spin_from=None, track=0.04)
    add(Txt(F.COMPUTED + " · 30.4 ÷ 8.8", mx, dy + 330, 80, t_tri, rgb=MUTE, align="left", track=0.05))
    note(F.NOMINAL + " · " + F.SALES_SRC, lx, dy + 735, t_lay, size=80, align="left")
    frame(L(29) + 0.45, dx - 6, dy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.24, radius=3200, light=(dx - 400, dy - 350))
    frame(t_32 + 0.3, dx - 2, dy + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.25, radius=3200, light=(dx - 400, dy - 300))
    frame(t_tri + 0.2, dx + 2, dy, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3200, light=(dx - 200, dy + 350))
    frame(t_304 + 0.3, dx + 5, dy - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.26, radius=3200, light=(dx, dy + 400))
    frame(E(29) - 0.15, dx + 7, dy - 3, SW, SH, zoom=0.91, rot=0.03, strength=0.26, radius=3200, light=(dx, dy + 400))

    # ================================================================ E  Finland: 100 log ends: line 30
    ex, ey = ctx.st(2, 4)
    t_lay = L(30) - 0.6
    t_fin, t_nok, t_quad, t_4 = W(30, "Finland"), W(30, "Nokia's"), W(30, "quadrupled"), W(30, "four percent")
    lx = ex - 1760
    add(LitTxt(F.FIN_HEAD_S, lx, ey - 420, 220, t_lay, t_fin, align="left", track=0.04))
    add(LitTxt(F.FIN_LABEL_S, lx, ey - 280, 108, t_lay, t_nok, align="left", track=0.04))
    add(LitTxt(F.FIN_1995_S, lx, ey - 80, 130, t_lay, t_nok + 0.1, align="left", track=0.03))
    Land(lx, ey + 300, 340, 4, t_4 - 0.05, fmt=lambda v: F.FIN_2000_S, rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=t_lay, **SPIN)
    add(Txt(F.FIN_2000_YEAR_S + " · 4× THE 1995 SHARE", lx, ey + 420, 92, t_4 + 0.1, rgb=INK, align="left", track=0.04))
    note(F.FIN_UNIT_S, lx, ey + 630, t_lay, size=80, align="left", max_w=1900)
    note(F.SRC_ETLA10, lx, ey + 725, t_lay, size=80, align="left")
    add(LogEnds(ex + 960, ey - 30, F.FIN_ENDS, 10, 116, 130, t_lay,
                [(t_nok + 0.05, F.FIN_LIT_1995), (t_quad + 0.05, F.FIN_LIT_2000)]))
    frame(L(30) + 0.45, ex - 4, ey + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(lx + 600, ey - 250))
    frame(t_quad + 0.2, ex, ey + 1, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3200, light=(ex + 700, ey - 200))
    frame(t_4 + 0.25, ex + 4, ey - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.26, radius=3200, light=(ex - 300, ey + 150))
    frame(E(30) - 0.15, ex + 6, ey - 3, SW, SH, zoom=0.91, rot=0.03, strength=0.26, radius=3200, light=(ex - 300, ey + 150))

    # ================================================================ F  the past paid for the future; the plant: line 31
    fx, fy = ctx.st(2, 5)
    t_lay = L(31) - 0.6
    t_sold, t_past, t_pay, t_fut = W(31, "sold"), W(31, "past"), W(31, "pay"), W(31, "future")
    t_oneday, t_again = W(31, "One day"), W(31, "again")
    lx = fx - 1760
    add(LitTxt(F.PAST_S, lx, fy - 560, 130, t_lay, t_past, align="left", track=0.05))
    add(LitTxt(F.PAST_SUB_S, lx + tw(F.PAST_S, 130, "cond", 0.05) + 50, fy - 560, 88, t_lay, t_past + 0.15, rgb=MUTE,
               align="left", track=0.05))
    k = 0
    for r in range(3):                                           # nine small sold planks (no type: 2B named them)
        for j in range(3):
            px0 = lx + 190 + j * 400 + (r % 2) * 60
            add(Plank(px0, fy - 380 + r * 110, 360, 80, t_lay, "", lit_t=t_sold + 0.04 * k, size=40, sfx=False))
            k += 1
    add(Arrow((lx + 640, fy - 30), (lx + 640, fy + 170), t_pay - 0.05, dur=0.35, width=22, head=80, rgb=ACCENT))
    add(LitTxt("PAID FOR", lx + 760, fy + 110, 100, t_lay, t_pay, rgb=ACCENT_DEEP, align="left", track=0.06))
    add(LitTxt(F.FUTURE_S, lx, fy + 330, 130, t_lay, t_fut, align="left", track=0.05))
    add(Plank(lx + 400, fy + 520, 800, 170, t_lay, F.FUTURE_SUB_S, lit_t=t_fut + 0.1, size=100, sfx=False))
    add(MastPhone(lx + 1190, fy + 620, t_lay, t_fut + 0.15, s=0.8, gap=460))
    rx = fx + 420
    head("THE SELL-OFFS", rx, fy - 380, t_lay, size=104, align="left")
    ta = add(Tally(rx + 660, fy - 40, 1360, t_lay, cuts=(t_sold, None), ghosts=(None, t_again - 0.05)))
    n1x, n2x = ta.notch_x(0), ta.notch_x(1)
    add(LitTxt("1ST", n1x, fy + 300, 170, t_lay, t_sold + 0.1, rgb=ACCENT_DEEP, align="center", track=0.06))
    add(LitTxt(F.PAST_SUB_S.split(" · ")[1], n1x, fy + 420, 96, t_lay, t_sold + 0.2, rgb=MUTE, align="center", track=0.05))
    Land(n2x, fy + 300, 170, 0, t_again, fmt=lambda v: "?", rgb=ACCENT_DEEP, align="center", spin_from=None)
    add(Txt("ONE DAY", n2x, fy + 420, 96, t_oneday, rgb=MUTE, align="center", track=0.05))
    add(Arrow((fx - 1500, fy + 760), (fx - 2700, fy + 760), E(31) - 0.05, dur=0.5, width=22, head=90, rgb=ACCENT_LT))
    add(Veil(board, fx - 2000, fy - 960, fx + 2000, fy + 960, E(31) + 0.05, strength=0.30))
    frame(L(31) + 0.45, fx - 4, fy + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(lx + 600, fy - 300))
    frame(t_fut + 0.25, fx - 1, fy + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(lx + 600, fy + 300))
    frame(t_again + 0.1, fx + 3, fy, SW, SH, zoom=0.90, rot=0.02, strength=0.25, radius=3200, light=(rx + 600, fy - 150))
    frame(E(31) - 0.15, fx + 6, fy - 2, SW, SH, zoom=0.905, rot=0.03, strength=0.25, radius=3200, light=(rx + 200, fy))
