"""Chapter 4  FOUR BOXES  (lines 37-45).  Entry 4 of the ledger (y = 9000); the camera reads it LEFT -> RIGHT.

Stations (ctx.st(4, k), k = 0..5, left to right):
    A k=0  lines 37-38  a CLOSE-UP on a typeset excerpt of the fiscal 1998 10-K405: "… simplified its product line, moving
                        from approximately 15 separate individual products to three main product families …" (red pencil
                        underline on "simplified", a ring round "three" on "three"); line 38 pulls back: a ring round "15"
                        and ~15 plain product cartons crowd onto the sheet on "fifteen": ≈ 15 PRODUCTS (an illustration)
    B k=1  line 39      the Newton MessagePads and the eMate (P04, the real objects) with a red stamp DISCONTINUED on
                        "Newton"; cartons PRINTERS and MONITORS struck through in red pencil on their words; a typeset
                        excerpt of the same 10-K, "… significantly reduced …", underlined
    C k=2  line 40      MAC CLONES: three clone cartons struck through on "clone", ENDED; the Power Computing card (what Apple
                        bought: its Mac OS license, its customer database) and a price tag ≈ $110M ("?" until "one hundred"),
                        $100M OF IT IN STOCK
    D k=3  lines 41-42  THE CHAPTER'S MEMORABLE IMAGE: the same crowd of ~15 cartons waits on the left; the two-by-two grid
                        is inked on "drawing a simple grid" (as Walter Isaacson tells it), CONSUMER / PRO / DESKTOP / PORTABLE
                        on their words; on "filling those boxes" the crowd COLLAPSES into the four boxes (the cartons fly in
                        and shrink to a pile in each), and each pile becomes a card on its word: iMac, iBook, Power Mac,
                        PowerBook (the four lines of the fiscal 1999 10-K); the camera pushes in on the grid
    E k=4  lines 43-44  REGULAR EMPLOYEES, ONE MARK = 100: 109 head-and-shoulder marks ink in on "people"; a ledger table
                        writes SEPT 1996 10,896 / SEPT 1997 8,437 / SEPT 1998 6,658 on its words while the lost marks turn
                        red (25 on "became", 17 more on "six"); line 44: −39% (double rule) on "four", the 42 red marks fall
                        away on "gone", leaving dashed ghosts
    F k=5  line 45      the grid again, smaller: EVERY BET COUNTS; on "first" the iMac card lifts out of its box (the others
                        sink back): THE FIRST BET, ALL-IN-ONE; a red pencil arrow runs from it out to the money column on
                        "computer" (the turn inks 47 OCT–DEC 1997, the first profit)
Every number comes from ctx.F (facts.py) and lands at once (Land, InkFig-style wipes, or a tag that shows "?" until its
word). The cartons are a drawing (no brand, no names: ILLUSTRATION on screen). Nothing here is added after E(45) + 0.4.
"""
import numpy as np

import kit
from kit import Tag, Txt
from engine import PenMark, Print, Stamp, ease_in_out

from items import (INK, MUTE, PENCIL, RED, Arrow, Block, Cartons, Entries, Excerpt, Grid2x2, Heads, LabelCard, NameCard,
                   PriceTag, Shift, Veil)


def _crowd(cx, cy, wreg, hreg, n, k=1.0, seed=21, cols=5):
    """The ~15 products as a crowded heap of cartons (the same layout wherever it is shown): [(x, y, w, h, rot)]."""
    rng = np.random.default_rng(seed)
    rows = (n + cols - 1) // cols
    out = []
    for i in range(n):
        c_, r_ = i % cols, i // cols
        x = cx - wreg / 2 + (c_ + 0.5) * wreg / cols + rng.uniform(-0.2, 0.2) * wreg / cols
        y = cy - hreg / 2 + (r_ + 0.5) * hreg / rows + rng.uniform(-0.16, 0.16) * hreg / rows
        s = rng.uniform(0.86, 1.1)
        out.append((x, y, 300 * k * s, 225 * k * s, rng.uniform(-9, 9)))
    order = rng.permutation(n)                                     # the order they pop in
    return out, order


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    M = lambda v: f"${abs(v) / 1e6:,.0f}M"                                              # noqa: E731
    slot = lambda x, y, w, h, t, t_out=None: add(Block(x - w / 2, y - h / 2, x + w / 2, y + h / 2, t, rgb=PENCIL,  # noqa: E731
                                                       dash=(30, 24), width=7, radius=8, z=5, t_out=t_out))
    assert F.PRODUCTS_BEFORE == 15 and F.FAMILIES_AFTER == 3 and F.LINES_1999 == 4

    # ================================================================ A  ~15 products to three families: lines 37-38
    ax, ay = ctx.st(4, 0)
    t_smp, t_thr, t_15 = W(37, "simplified"), W(37, "three"), W(38, "fifteen")
    exx, exy = ax - 860, ay + 20
    # the slip lands as the camera leaves the margin label (its dashed slot appears only after the label's hold: at the
    # hold's right edge it would sit cut by the frame)
    slot(exx, exy, 1640, 1270, L(37) - 0.05, t_out=L(37) + 0.1)
    exc = add(Excerpt(exx, exy, 1640, 1270, L(37) + 0.15, kicker=F.SRC_K98 + "\nTYPESET EXCERPT", text=f"… {F.Q_PRODUCTS} …",
                      size=105, rows_before=1, rows_after=1, rot=-0.6))
    assert exc.margin(res) >= 0.07, exc.margin(res)
    for k, ((px, py), wd) in enumerate(exc.spans(res, "simplified its product line")):
        add(PenMark("underline", px, py + 66, wd + 24, 14, t_in=t_smp + 0.05 + 0.25 * k, dur=0.45, width=13, seed=21 + k,
                    rot=-0.6, rgb=RED))
    for phrase, t_, seed in (("three", t_thr + 0.05, 23), ("15", t_15 - 0.05, 24)):
        (px, py), wd = exc.spans(res, phrase)[0]
        add(PenMark("ellipse", px, py, wd + (120 if phrase == "three" else 80), 150, t_in=t_, dur=0.45, width=13, seed=seed,
                    rot=-0.6, rgb=RED))
    # line 38: the ~15 products crowd onto the sheet on "fifteen"
    boxes, order = _crowd(ax + 930, ay - 40, 1500, 830, F.PRODUCTS_BEFORE, k=1.0)
    add(Cartons([dict(x=x, y=y, w=w, h=h, rot=rot, t=t_15 - 0.3 + 0.05 * int(np.where(order == i)[0][0]))
                 for i, (x, y, w, h, rot) in enumerate(boxes)]))
    add(Txt(f"≈ {F.PRODUCTS_BEFORE} PRODUCTS", ax + 930, ay + 600, 170, t_15 + 0.1))
    note("BEFORE THE CUTS  ·  THE BOXES: AN ILLUSTRATION", ax + 930, ay + 720, t_15 + 0.35, max_w=1500)
    # close-up on the excerpt for line 37 (the right half is still bare), then the pull-back reveals the crowd
    cam(L(37) + 0.5, exx + 100, exy + 10, 1.08, -0.3, radius=2000, strength=0.2, light=(exx, exy))
    cam(W(37, "three") + 0.2, exx + 105, exy + 15, 1.095, -0.2, radius=2000, strength=0.2, light=(exx + 100, exy + 100))
    cam(E(37) - 0.1, exx + 110, exy + 15, 1.10, -0.15, radius=2000, strength=0.2, light=(exx + 100, exy + 100))
    frame(L(38) + 0.35, ax - 20, ay, SW, SH, zoom=Z, rot=0.0, strength=0.2, light=(ax + 300, ay), radius=2700)
    frame(t_15 + 0.45, ax - 10, ay, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, light=(ax + 900, ay), radius=2500)
    frame(E(38) - 0.2, ax - 5, ay + 10, SW, SH, zoom=Z * 1.03, rot=0.15, strength=0.2, light=(ax + 900, ay + 50), radius=2500)

    # ================================================================ B  out went the Newton, the eMate, printers, monitors: 39
    bx, by = ctx.st(4, 1)
    t_nwt, t_many, t_prn, t_mon, t_too = W(39, "Newton"), W(39, "Many"), W(39, "printers"), W(39, "monitors"), W(39, "went too")
    add(Print("P04", bx - 900, by - 60, 1500, rot=-1.2, t_in=L(39) - 0.6, pin=False, border=0.025))
    note("NEWTON MESSAGEPADS AND AN EMATE", bx - 900, by + 610, L(39) - 0.4, max_w=1450)
    add(Stamp("DISCONTINUED", bx - 1010, by - 150, size=165, rot=-7, t_in=t_nwt - 0.04, rgb=RED))
    pcx = [bx + 640, bx + 1330]
    add(Cartons([dict(x=pcx[0], y=by - 340, w=600, h=430, rot=-2.0, t=L(39) - 0.5, label="PRINTERS"),
                 dict(x=pcx[1], y=by - 330, w=600, h=430, rot=1.5, t=L(39) - 0.45, label="MONITORS", glyph="screen")],
                sfx=False))
    for x, t_, seed in ((pcx[0], t_prn, 31), (pcx[1], t_mon, 32)):
        add(PenMark("strike", x, by - 330, 700, 90, t_in=t_ + 0.02, dur=0.3, width=18, seed=seed, rot=-14, rgb=RED))
    rx_, ry_ = bx + 980, by + 330
    slot(rx_, ry_, 1500, 600, L(39) - 0.4, t_out=t_many - 0.2)
    red = add(Excerpt(rx_, ry_, 1500, 600, t_many - 0.15, kicker=F.SRC_K98 + "\nTYPESET EXCERPT", text=f"… {F.Q_REDUCED} …",
                      size=104, rows_before=1, rows_after=0, rot=0.8))
    assert red.margin(res) >= 0.07, red.margin(res)
    for (px, py), wd in red.spans(res, F.Q_REDUCED):
        add(PenMark("underline", px, py + 70, wd + 24, 14, t_in=t_too + 0.05, dur=0.45, width=14, seed=33, rot=0.8, rgb=RED))
    frame(L(39) + 0.45, bx - 50, by, SW, SH, zoom=Z, rot=0.2, strength=0.2, light=(bx - 900, by - 50), radius=2500)
    frame(t_prn + 0.1, bx - 30, by, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, light=(bx + 900, by - 200), radius=2500)
    frame(E(39) - 0.2, bx - 20, by + 10, SW, SH, zoom=Z * 1.035, rot=0.0, strength=0.2, light=(bx + 950, by + 150), radius=2500)

    # ================================================================ C  the Mac clones end; Power Computing: line 40
    cx, cy = ctx.st(4, 2)
    t_cln, t_bus, t_buy, t_pow = W(40, "clone"), W(40, "business"), W(40, "buying"), W(40, "Power")
    t_lic, t_cus, t_110 = W(40, "licence"), W(40, "customers"), W(40, "one hundred")
    head("MAC CLONES", cx - 1750, cy - 650, L(40) - 0.4, align="left", size=110)
    cxs = [cx - 1420, cx - 930, cx - 440]
    add(Cartons([dict(x=x, y=cy - 120 + (35 if k == 1 else 0), w=470, h=370, rot=r_, t=L(40) - 0.5 + 0.08 * k, label="MAC CLONE",
                      glyph="screen") for k, (x, r_) in enumerate(zip(cxs, (-4, 2, -3)))]))
    add(PenMark("strike", cx - 930, cy - 100, 1650, 100, t_in=t_cln + 0.02, dur=0.4, width=22, seed=35, rot=-5, rgb=RED))
    add(Tag("ENDED", cx - 930, cy + 210, 130, t_bus - 0.05, rgb=RED))
    note("THE BOXES: AN ILLUSTRATION", cx - 930, cy + 500, L(40) + 0.3, max_w=1300)
    pcx_, pcy_ = cx + 600, cy + 215
    slot(pcx_, pcy_, 1150, 860, L(40) - 0.3, t_out=t_buy - 0.2)
    pcc = add(NameCard(pcx_, pcy_, 1150, 860, t_buy - 0.1, kicker="A MAC CLONE MAKER", name="Power Computing", t_name=t_pow - 0.05,
                 name_size=160, lines=[("APPLE BOUGHT:", t_pow + 0.3, MUTE), ("ITS MAC OS LICENSE", t_lic - 0.05),
                                       ("ITS CUSTOMER DATABASE", t_cus - 0.05)], line_size=100, rot=0.7, bar=INK))
    assert pcc.spare(res) >= 0.06, pcc.spare(res)
    assert F.PCC_STOCK < F.PCC_PRICE
    add(PriceTag(cx + 1200, cy - 470, 900, 400, t_cus - 0.35, f"≈ {M(F.PCC_PRICE)}", t_num=t_110,
                 sub=f"{M(F.PCC_STOCK)} OF IT IN STOCK", rot=-4, string_to=(pcx_ + 420, pcy_ - 420)))
    note(F.SRC_K97, pcx_, cy + 740, t_buy + 0.3, max_w=1150)
    frame(L(40) + 0.45, cx - 60, cy, SW, SH, zoom=Z, rot=-0.2, strength=0.2, light=(cx - 950, cy - 100), radius=2500)
    frame(t_pow + 0.3, cx - 30, cy, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(pcx_, cy + 100), radius=2500)
    frame(t_110 + 0.35, cx + 10, cy, SW, SH, zoom=Z * 1.045, rot=0.05, strength=0.2, light=(cx + 1100, cy - 250), radius=2400)
    frame(E(40) - 0.2, cx + 15, cy, SW, SH, zoom=Z * 1.055, rot=0.1, strength=0.2, light=(cx + 900, cy - 100), radius=2400)

    # ================================================================ D  the grid, and the crowd collapsing into it: 41-42
    dx, dy = ctx.st(4, 3)
    t_wal, t_drw = W(41, "Walter"), W(41, "drawing")
    t_con, t_pro, t_dsk, t_prt = W(41, "consumer"), W(41, "pro,"), W(41, "desktop"), W(41, "portable")
    t_fil = W(42, "filling")
    t_nm = {"iMac": W(42, "iMac"), "iBook": W(42, "iBook"), "Power Mac": W(42, "Power Mac"), "PowerBook": W(42, "PowerBook")}
    gx0, gy0, gcw, gch = dx - 60, dy - 345, 860, 455
    cols = ("CONSUMER", "PRO"); rows = ("DESKTOP", "PORTABLE")
    grid = add(Grid2x2(gx0, gy0, gcw, gch, L(41) - 0.4, t_drw, dur=1.1, size=110,
                       cols=[(cols[0], t_con - 0.05), (cols[1], t_pro - 0.05)], rows=[(rows[0], t_dsk - 0.05), (rows[1], t_prt - 0.05)]))
    head("THE GRID", gx0, dy - 650, L(41) - 0.3, align="left", size=110)
    note(f"AS TOLD BY {F.SRC_ISA}", gx0, dy - 555, t_wal - 0.1, align="left", max_w=1720)
    note(f"THE FOUR LINES: {F.SRC_K99}", gx0 + gcw, dy + 680, t_nm["iMac"] + 0.2, max_w=1720)
    cell_of = {nm: grid.cell(cols.index(c_), rows.index(r_)) for nm, (c_, r_) in F.GRID_1999.items()}
    # the crowd (the same heap as in A, a little smaller), then it collapses into the four boxes on "filling those boxes"
    cbox, corder = _crowd(dx - 1215, dy + 20, 1000, 780, F.PRODUCTS_BEFORE, k=0.86)
    names = list(F.LINES_1999_NAMES)
    rng = np.random.default_rng(41)
    by_y = sorted(range(len(cbox)), key=lambda i: (cbox[i][1], cbox[i][0]))   # top of the heap -> desktop boxes
    assign = {}
    for j, i in enumerate(by_y):
        top = j < 8
        left = (sorted(by_y[:8] if top else by_y[8:], key=lambda q: cbox[q][0]).index(i) < (4 if top else 4))
        assign[i] = ("iMac" if left else "Power Mac") if top else ("iBook" if left else "PowerBook")
    crowd = []
    for i, (x, y, w, h, rot) in enumerate(cbox):
        nm = assign[i]
        tx, ty = cell_of[nm]
        k = sum(1 for q in range(i) if assign[q] == nm)
        crowd.append(dict(x=x, y=y, w=w, h=h, rot=rot, t=L(41) - 0.5 + 0.025 * int(np.where(corder == i)[0][0]),
                          fly=dict(x=tx + (k - 1.5) * 95 + rng.uniform(-30, 30), y=ty + rng.uniform(-50, 50), t=t_fil - 0.15 + 0.035 * j,
                                   dur=0.75, scale=0.55, rot=rng.uniform(-12, 12)),
                          gone=t_nm[nm] + 0.1))
    add(Cartons(crowd, sfx=True))
    add(Txt(f"≈ {F.PRODUCTS_BEFORE} PRODUCTS", dx - 1215, dy + 600, 140, L(41) - 0.3, rgb=MUTE, t_out=t_fil - 0.45))
    note("BEFORE THE CUTS  ·  AN ILLUSTRATION", dx - 1215, dy + 710, L(41) - 0.2, t_out=t_fil - 0.45, max_w=1100)
    for nm in names:
        x, y = cell_of[nm]
        add(LabelCard(x, y, 720, 360, t_nm[nm] - 0.1, nm, size=210, rot=(-0.8, 0.6, 0.7, -0.5)[names.index(nm)]))
    frame(L(41) + 0.45, dx - 30, dy, SW, SH, zoom=Z, rot=0.2, strength=0.2, light=(dx - 1100, dy), radius=2700)
    frame(t_drw + 0.4, dx - 15, dy, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, light=(dx + 800, dy + 100), radius=2600)
    frame(t_prt + 0.3, dx - 5, dy + 10, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, light=(dx + 800, dy + 100), radius=2600)
    frame(L(42) + 0.3, dx + 0, dy + 10, SW, SH, zoom=Z * 1.035, rot=-0.1, strength=0.2, light=(dx + 200, dy + 100), radius=2800)
    frame(t_fil + 0.0, dx + 5, dy + 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, light=(dx - 300, dy + 100), radius=2800)
    # the push-in on the grid as the crowd lands in it (the crowd's place on the left is empty by then)
    cam(t_fil + 0.7, dx + 430, dy - 5, 1.0, -0.2, radius=2300, strength=0.2, light=(dx + 800, dy + 120))
    cam(t_nm["Power Mac"] + 0.1, dx + 440, dy - 5, 1.012, -0.1, radius=2300, strength=0.2, light=(dx + 1200, dy + 120))
    cam(E(42) - 0.2, dx + 445, dy - 8, 1.02, 0.0, radius=2300, strength=0.2, light=(dx + 1230, dy + 380))

    # ================================================================ E  the people: lines 43-44
    ex, ey = ctx.st(4, 4)
    t_ppl, t_ten, t_bec, t_six = W(43, "people"), W(43, "ten"), W(43, "became"), W(43, "six")
    t_four, t_gone = W(44, "four"), W(44, "gone")
    head("REGULAR EMPLOYEES  ·  ONE MARK = 100", ex - 1750, ey - 650, L(43) - 0.4, align="left", size=110)
    m96, m97, m98 = F.EMP_MARKS[1996], F.EMP_MARKS[1997], F.EMP_MARKS[1998]
    add(Heads(ex - 1750, ey - 360, m96, 5, 84, L(43) - 0.5, pitch=(118, 165), appear=0.5, steps=[
        dict(t=t_ppl - 0.1, a=0, b=m96, state="ink", dur=0.6),
        dict(t=t_bec - 0.05, a=m97, b=m96, state="red", dur=0.3, order="rev"),
        dict(t=t_six - 0.05, a=m98, b=m97, state="red", dur=0.25, order="rev"),
        dict(t=t_gone - 0.05, a=m98, b=m96, state="fall", dur=0.35, order="rev")]))
    E_ = F.EMPLOYEES
    add(Entries(ex + 950, ey - 330, 800, [dict(label="SEPT 1996", fig=f"{E_[1996]:,}", t=t_ten),
                                         dict(label="SEPT 1997", fig=f"{E_[1997]:,}", t=t_bec + 0.05),
                                         dict(label="SEPT 1998", fig=f"{E_[1998]:,}", t=t_six)],
                total=dict(label="1996–1998", fig=f"−{round(F.emp_cut * 100)}%", t=t_four, red=True), size=150, label_size=92))
    note("AT EACH FISCAL YEAR-END  ·  APPLE 10-K FILINGS, FISCAL 1996–1998  ·  MARKS ROUNDED TO THE NEAREST 100", ex - 30,
         ey + 700, L(43) + 0.3, max_w=3300)
    frame(L(43) + 0.45, ex - 40, ey, SW, SH, zoom=Z, rot=-0.2, strength=0.2, light=(ex - 500, ey), radius=2700)
    frame(t_ten + 0.3, ex - 25, ey, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(ex + 1200, ey - 250), radius=2500)
    frame(t_six + 0.3, ex - 15, ey + 10, SW, SH, zoom=Z * 1.035, rot=0.0, strength=0.2, light=(ex + 400, ey), radius=2700)
    frame(L(44) + 0.3, ex - 5, ey + 20, SW, SH, zoom=Z * 1.06, rot=0.1, strength=0.2, light=(ex + 1300, ey + 350), radius=2500)
    frame(E(44) - 0.2, ex + 0, ey + 25, SW, SH, zoom=Z * 1.075, rot=0.2, strength=0.2, light=(ex + 100, ey + 250), radius=2600)

    # ================================================================ F  every bet counts; the first one: line 45
    fx, fy = ctx.st(4, 5)
    t_evr, t_fst, t_aio, t_cmp = W(45, "every"), W(45, "first"), W(45, "all-in-one"), W(45, "computer")
    hx0, hy0, hcw, hch = fx - 1330, fy - 300, 740, 410
    g2 = add(Grid2x2(hx0, hy0, hcw, hch, L(45) - 0.6, L(45) - 0.55, dur=0.5, size=92, sfx=False,
                     cols=[(c_, L(45) - 0.4) for c_ in cols], rows=[(r_, L(45) - 0.4) for r_ in rows]))
    cards = {}
    for k, nm in enumerate(names):
        c_, r_ = F.GRID_1999[nm]
        x, y = g2.cell(cols.index(c_), rows.index(r_))
        cards[nm] = LabelCard(x, y, 640, 330, L(45) - 0.45 + 0.05 * k, nm, size=180, rot=(-0.8, 0.6, 0.7, -0.5)[k], sfx=(k == 0),
                              z=(92 if nm == "iMac" else None))           # the iMac card rides above the Veil
    add(Txt("EVERY BET COUNTS", fx - 1750, fy - 545, 160, t_evr + 0.05, align="left"))
    # on "first" the iMac card lifts out of its box; the other three sink back into the sheet
    ix, iy = g2.cell(0, 0)
    lx_, ly_ = fx + 600, fy - 40
    for nm in names[1:]:
        add(cards[nm])
    add(Shift(cards["iMac"], a=(0, 0), b=(lx_ - ix, ly_ - iy), t0=t_fst - 0.05, dur=0.7, ease=ease_in_out))
    add(Block(ix - 320, iy - 165, ix + 320, iy + 165, t_fst + 0.35, rgb=PENCIL, dash=(26, 20), width=7, radius=6, z=5))
    add(Veil(film, ctx.ledger, hx0 - 520, hy0 - 160, hx0 + 2 * hcw + 60, hy0 + 2 * hch + 60, t_fst + 0.1, strength=0.55, dur=0.6))
    add(Tag("THE FIRST BET", lx_, ly_ - 360, 115, t_fst + 0.45, rgb=INK))
    add(Txt("ALL-IN-ONE", lx_, ly_ + 320, 115, t_aio, rgb=MUTE, track=0.1))
    add(Arrow((lx_ + 340, ly_), (fx + 2050, ly_), t_cmp - 0.15, dur=0.6, width=16, head=80, rgb=RED, sfx=True))
    frame(L(45) + 0.45, fx - 420, fy, SW, SH, zoom=Z, rot=0.2, strength=0.2, light=(fx - 600, fy), radius=2500)
    frame(t_fst + 0.3, fx - 300, fy + 10, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, light=(fx + 300, fy - 50), radius=2500)
    frame(E(45) + 0.1, fx - 180, fy + 20, SW, SH, zoom=Z * 1.04, rot=0.25, strength=0.2, light=(fx + 700, fy - 40), radius=2500)
