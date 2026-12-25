"""Chapter 4  IV · THE LANDLORD UNDER THE ARCHES  (lines 52-69).  Row 4 (y = 8,100), travelled RIGHT -> LEFT: lots 4A..4F
at x = 27,000, 21,600 ... 0.

Lots (ctx.st(4, k), k = 0..5 in visiting order):
    A k=0  lines 52-54  THE SITE (1B's teal tag THE SITE · CHAPTER IV comes back on arrival): ONE restaurant's lot as a
                        site model seen from above (a cut-out of the town: the building, a drive-thru lane, parking, two
                        streets meeting at the corner, a plain pole sign); dark tags BUILDING / PARKING / CORNER on their
                        words; on "owns" the property line is drawn over in teal and the land takes a teal tint (THE
                        SITE: MCDONALD'S; OWNED, OR LEASED LONG-TERM on "lease"); on "rents" a teal RENT arrow runs
                        FRANCHISEE -> MCDONALD'S; P05 (a restaurant building, a photo) right
    B k=1  lines 55-57  SONNEBORN'S ONE IDEA, type only: HARRY SONNEBORN · FIRST PRESIDENT; HOLD THE LAND (a teal parcel)
                        on "own", LEASE IT TO THE OPERATOR (a model on a teal plate) on "rent"; a quote card lies face
                        down and turns over on "quote": F.HS_QUOTE with F.SRC_HS in full ON the card (two lines); a teal
                        highlighter on NO PRIMARY RECORD FOUND on "No"; WHAT THE FILINGS SHOW + a teal arrow pointing on
                        (left) on "filings"
    C k=2  lines 58-60  A LAND-PARCEL GRID (10 x 10, ONE SQUARE = 1% OF THE SITES): 56 parcels turn teal acrylic on
                        "fifty-six" (THE LAND 56% OWNED); 80 white roofs set on on "eighty" (THE BUILDINGS 80% OWNED); a
                        dashed teal lease line round the other 44 parcels on "leases"; ≈ 20 YEARS on "twenty"
    D k=3  lines 61-63  PROPERTY AT COST as a massing model on one scale (ONE BLOCK = $1 BILLION): LAND 8.2 teal blocks on
                        "eight"; BUILDINGS ON OWNED LAND 22.2 white blocks on "Twenty-two", their teal ground plate on
                        "owns"; ON LEASED LAND 15.5 on "Fifteen", a dashed teal lease plate on "leases"; EQUIPMENT & OTHER
                        3.4 grey; ALL PROPERTY AT COST $49.3B
    E k=4  lines 64-65  A TOWER OF ALL ITS ASSETS (59.5 blocks, 4 a floor): − DEPRECIATION $21.0B lights on
                        "depreciation"; the bottom 28.2 light (white, teal outlines) on "twenty-eight" ($28.2B NET); a
                        dashed teal HALF line on "half": the lit part stops just under it; 47% OF TOTAL ASSETS
    F k=5  lines 66-69  A ROAD OF YEARS: 20 grey-card segments on the site's teal band, a basswood car drives YEAR 0 ->
                        YEAR 20 on "franchise ... years" (20 YEARS on "twenty"), its studs lighting; TERM ENDS on "ends";
                        the teal band runs on past year 20 on "controls" (THE SITE STAYS WITH MCDONALD'S + the 10-K's
                        words); three branches fork on "same owner" / "different" / "close": SAME OWNER (the car drives
                        on), A NEW FRANCHISEE (a white car), CLOSED (a barrier), each on teal; a teal ? on "pay"; the teal
                        arrow out LEFT along the road, into the turn (U4)
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Nothing here is keyed after
E(69) + 0.4; scene.py adds the turn (U4, J5).
"""
import kit
from kit import Tag, Txt
from engine import Print

from items import (INK, MUTE, TEAL, TEAL_DEEP, WOOD_INK, Arrow, BlockWall, GroundPlate, LitTxt, LotPlan, Mount,
                   ParcelGrid, Parcel, Ping, QuoteCard, Rule, SitePlate, Tape, YearRoad)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    def photo(key, x, y, w, aspect, t_in, rot):
        h = w / aspect
        add(Mount(x, y, w, h, t_in, rot=rot, pad=40))
        add(Print(key, x, y, w, rot=rot, t_in=t_in, border=0.0, pin=False, sfx=False))
        add(Tape(x, y, w, h, t_in, rot=rot))
        return h

    # ================================================================ A  the site: lines 52-54
    ax, ay = ctx.st(4, 0)
    t_lay = L(52) - 0.6                                     # lot A is 5,400 px from J4: laid out before the turn ends
    t_bld, t_park, t_corn = W(52, "building"), W(52, "parking"), W(52, "corner")
    t_owns, t_lease = W(53, "owns"), W(53, "lease")
    t_rents, t_fr = W(54, "rents"), W(54, "franchisee")
    lot = add(LotPlan(ax - 1740, ay - 600, ax + 300, ay + 520, t_lay, land_t=t_owns - 0.05, street=190))
    Lr = lot.lot()
    tag = Tag("THE SITE  ·  CHAPTER IV", 0, 0, 84, t_lay, rgb=TEAL, text_rgb=(255, 255, 255))
    tag.x = Lr.left() + 40 + tag.width(res) / 2
    tag.y = Lr.top() - 62
    add(tag)
    bx_, by_ = lot.building()
    px_, py_ = lot.parking()
    cx_, cy_ = lot.corner()
    for (txt, x_, y_, t_, al) in (("BUILDING", bx_, by_ - 60, t_bld, "center"), ("PARKING", px_, py_ - 52, t_park, "center"),
                                  ("CORNER", cx_, cy_ - 52, t_corn, "center")):
        add(Tag(txt, x_, y_, 84, t_ - 0.05, rgb=INK, text_rgb=(255, 255, 255), align=al))
        add(Ping(x_, y_ + 52, t_ - 0.05, r=150, rings=1))
    pw = 1000
    ph = photo("P05", ax + 1160, ay - 300, pw, 1024 / 768, t_lay, 0.8)
    note("PHOTO: A MCDONALD'S (ILLUSTRATIVE)", ax + 660, ay - 300 + ph / 2 + 120, t_lay, align="left", max_w=1100)
    rx = ax + 480
    add(LitTxt("THE SITE: MCDONALD'S", rx, ay + 315, 120, t_lay, t_owns, rgb=TEAL_DEEP, align="left", track=0.05, max_w=1300))
    add(LitTxt("OWNED, OR LEASED LONG-TERM", rx, ay + 405, 92, t_lay, t_lease, rgb=INK, align="left", track=0.05, max_w=1300))
    add(LitTxt("FRANCHISEE", rx, ay + 600, 100, t_lay, t_fr - 0.1, rgb=WOOD_INK, align="left", track=0.05))
    xr_ = ax + 1780
    add(LitTxt("MCDONALD'S", xr_, ay + 600, 100, t_lay, t_rents, rgb=TEAL_DEEP, align="right", track=0.05))
    xa0, xa1 = rx + tw("FRANCHISEE", 100, 0.05) + 50, xr_ - tw("MCDONALD'S", 100, 0.05) - 60
    add(Arrow((xa0, ay + 565), (xa1, ay + 565), t_rents - 0.05, dur=0.5, width=18, head=70, rgb=TEAL, sfx=True))
    add(Txt("RENT", (xa0 + xa1) / 2, ay + 530, 92, t_rents + 0.1, rgb=TEAL_DEEP, track=0.08))
    note("A MODEL, NOT A REAL SITE  ·  CONVENTIONAL FRANCHISES", ax - 1740, ay + 645,
         t_lay, align="left", max_w=2200)
    note("SOURCE: " + F.SRC_K25, ax - 1740, ay + 750, t_lay, align="left", max_w=2200)
    frame(L(52) + 0.45, ax + 10, ay, SW, SH, rot=0.1, strength=0.28, light=(ax - 700, ay - 100), radius=2800)
    frame(t_park + 0.3, ax + 15, ay + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(ax - 500, ay), radius=2700)
    frame(L(53) + 0.3, ax + 20, ay + 5, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(ax - 400, ay + 50), radius=3000)
    frame(t_lease + 0.2, ax + 25, ay + 10, SW, SH, zoom=Z * 1.026, rot=-0.06, strength=0.28, light=(ax + 300, ay + 200), radius=2900)
    frame(E(54) - 0.1, ax + 30, ay + 10, SW, SH, zoom=Z * 1.034, rot=-0.12, strength=0.28, light=(ax + 900, ay + 350), radius=2800)

    # ================================================================ B  Sonneborn's one idea: lines 55-57
    bx, by = ctx.st(4, 1)
    t_lay = L(55) - 0.5
    t_own, t_rent = W(55, "own"), W(55, "rent")
    t_quote, t_no = W(56, "quote"), W(56, "No")
    t_fil = W(57, "filings")
    add(Txt("HARRY SONNEBORN", bx - 1740, by - 440, 150, t_lay, rgb=INK, align="left", track=0.04))
    add(Txt("FIRST PRESIDENT  ·  HIS IDEA", bx - 1740, by - 320, 100, t_lay, rgb=MUTE, align="left", track=0.07))
    add(Parcel(bx - 1720, by - 70, 280, 50, t_lay, mat="teal", grow_t=t_own - 0.05, dur=0.4))
    add(LitTxt("HOLD THE LAND", bx - 1340, by - 70, 130, t_lay, t_own, rgb=TEAL_DEEP, align="left", track=0.04))
    add(SitePlate(bx - 1735, by + 235, 300, t_lay, mat="teal", lit_t=t_rent - 0.05))
    add(LitTxt("LEASE IT TO THE OPERATOR", bx - 1340, by + 200, 120, t_lay, t_rent, rgb=INK, align="left", track=0.04,
               max_w=1220))
    words = [s_.split() for s_ in F.HS_QUOTE]
    qlines = []
    for w_ in words:
        qlines += [" ".join(w_[:4]), " ".join(w_[4:])]
    card = add(QuoteCard(bx + 885, by - 95, 1700, 1050, t_lay, t_quote - 0.05, qlines, F.SRC_HS.split(" · "), hl_t=t_no - 0.05,
                         hl_line=1, rot=0.6))
    add(card.back())
    add(Arrow((bx - 1200, by + 525), (bx - 1740, by + 525), t_fil - 0.05, dur=0.45, width=18, head=70, rgb=TEAL))
    add(LitTxt("WHAT THE FILINGS SHOW", bx - 1150, by + 560, 110, t_lay, t_fil, rgb=TEAL_DEEP, align="left", track=0.05))
    note("HIS IDEA: " + F.SRC_HS_IDEA, bx - 1740, by + 750, t_lay, align="left", max_w=3480)
    frame(L(55) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.28, light=(bx - 1000, by - 250), radius=2600)
    frame(t_own + 0.2, bx + 15, by + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(bx - 1000, by + 50), radius=2600)
    frame(t_quote + 0.3, bx + 20, by + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.28, light=(bx + 800, by - 100), radius=2700)
    frame(t_no + 0.4, bx + 25, by + 10, SW, SH, zoom=Z * 1.028, rot=-0.08, strength=0.28, light=(bx + 800, by + 200), radius=2800)
    frame(E(57) - 0.1, bx + 30, by + 10, SW, SH, zoom=Z * 1.034, rot=-0.12, strength=0.28, light=(bx - 700, by + 300), radius=2900)

    # ================================================================ C  who owns the ground: lines 58-60
    cx, cy = ctx.st(4, 2)
    t_lay = L(58) - 0.5
    t_56, t_land = W(58, "fifty-six"), W(58, "land")
    t_80 = W(59, "eighty")
    t_leases, t_20 = W(60, "leases"), W(60, "twenty")
    head("WHO OWNS THE SITES  ·  ITS 'CONSOLIDATED MARKETS'  ·  END OF 2025", cx - 1740, cy - 620, t_lay, align="left")
    gs = 94.0
    kx1, kx2 = cx - 372, cx + 690
    add(ParcelGrid(cx - 1700, cy - 500, 100, 10, gs, t_lay, gap=12,
                   land=[(t_56 - 0.05, 0, F.LAND_PARCELS, "teal")],
                   roofs=[(t_80 - 0.05, 0, F.BLDG_MODELS, "own")],
                   lease=[(t_leases - 0.05, F.LAND_PARCELS, 100)],
                   keys=[(kx1, cy - 500, "teal", t_lay), (kx2, cy - 500, "own", t_lay), (kx1, cy + 130, "lease", t_lay)]))
    add(LitTxt("THE LAND", kx1 + 72, cy - 465, 110, t_lay, t_56, rgb=TEAL_DEEP, align="left", track=0.06))
    add(Land(cx - 420, cy - 170, 280, F.LAND_OWNED, t_56 - 0.02, fmt=lambda v: F.LAND_S, align="left", rgb=TEAL_DEEP,
             spin_from=t_lay))
    add(LitTxt("OWNED", cx - 420 + tw(F.LAND_S, 280, 0.03) + 45, cy - 175, 120, t_lay, t_56 + 0.1, rgb=INK, align="left",
               track=0.05))
    add(LitTxt("THE BUILDINGS", kx2 + 72, cy - 465, 110, t_lay, t_80, rgb=INK, align="left", track=0.06))
    add(Land(cx + 640, cy - 170, 280, F.BLDG_OWNED, t_80 - 0.02, fmt=lambda v: F.BLDG_S, align="left", spin_from=t_lay))
    add(LitTxt("OWNED", cx + 640 + tw(F.BLDG_S, 280, 0.03) + 45, cy - 175, 120, t_lay, t_80 + 0.1, rgb=INK, align="left",
               track=0.05))
    add(LitTxt("WHERE IT LEASES", kx1 + 72, cy + 165, 110, t_lay, t_leases, rgb=INK, align="left", track=0.06))
    add(Land(cx - 420, cy + 450, 230, F.LEASE_YEARS, t_20 - 0.02, fmt=lambda v: F.LEASE_S, align="left", rgb=TEAL_DEEP,
             spin_from=t_lay))
    add(LitTxt("A TYPICAL LEASE", cx - 420 + tw(F.LEASE_S, 230, 0.03) + 50, cy + 445, 110, t_lay, t_20 + 0.1, rgb=INK,
               align="left", track=0.05))
    note("ONE SQUARE = 1% OF ITS RESTAURANT SITES THERE  ·  THE 10-K: 'APPROXIMATELY' 56% AND 80%", cx - 1740, cy + 645, t_lay,
         align="left", max_w=3480)
    note("SOURCE: " + F.SRC_K25 + "  ·  LAND AND BUILDINGS OWNED, LEASES", cx - 1740, cy + 750, t_lay, align="left", max_w=3480)
    frame(L(58) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.28, light=(cx - 1100, cy), radius=2800)
    frame(t_56 + 0.3, cx + 15, cy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(cx - 700, cy - 200), radius=2700)
    frame(L(59) + 0.3, cx + 20, cy + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.28, light=(cx + 200, cy - 200), radius=2800)
    frame(L(60) + 0.3, cx + 25, cy + 10, SW, SH, zoom=Z * 1.028, rot=-0.08, strength=0.28, light=(cx - 600, cy + 250), radius=2800)
    frame(E(60) - 0.1, cx + 30, cy + 10, SW, SH, zoom=Z * 1.034, rot=-0.12, strength=0.28, light=(cx - 400, cy + 300), radius=2900)

    # ================================================================ D  property at cost: lines 61-63
    dx, dy = ctx.st(4, 3)
    t_lay = L(61) - 0.5
    t_8, t_22, t_owns2 = W(61, "eight"), W(62, "Twenty-two"), W(62, "owns")
    t_15, t_leases2 = W(63, "Fifteen"), W(63, "leases")
    head("PROPERTY AT COST  ·  BALANCE SHEET, END OF 2025", dx - 1740, dy - 620, t_lay, align="left")
    s_, g_, cols = 88.0, 6.0, 5
    pitch = s_ + g_
    base = dy + 300
    piles = [(dx - 1700, F.PPE_LAND_BLK, "teal", t_8 - 0.05, F.PPE_LAND_S, "LAND", "", TEAL_DEEP),
             (dx - 950, F.PPE_BOWN_BLK, "white2", t_22 - 0.05, F.PPE_BOWN_S, "BUILDINGS", "ON OWNED LAND", INK),
             (dx - 200, F.PPE_BLEASE_BLK, "white2", t_15 - 0.05, F.PPE_BLEASE_S, "BUILDINGS", "ON LEASED LAND", INK),
             (dx + 550, F.PPE_EQOTH_BLK, "grey", t_lay - 1.0, F.PPE_EQOTH_S, "EQUIPMENT", "& OTHER", INK)]
    pw_ = cols * pitch - g_
    add(GroundPlate(dx - 990, base + 34, pw_ + 80, 170, t_lay, style="teal", lit_t=t_owns2 - 0.05))
    add(GroundPlate(dx - 240, base + 34, pw_ + 80, 170, t_lay, style="lease", lit_t=t_leases2 - 0.05))
    for (x_, n_, mat, t_, val, lab1, lab2, col) in piles:
        rows = -(-n_ // cols)
        add(BlockWall(x_, base, n_, cols, s_, t_lay, rise_t=t_, rise_dur=0.5 if n_ > 10 else 0.3, mat=mat, gap=g_,
                      sfx=t_ > t_lay))
        top = base - rows * pitch + (-0.30 * s_)
        if t_ > t_lay:
            add(Land(x_, top - 60, 150, n_, t_ + 0.03, fmt=(lambda v_: (lambda v: v_))(val), align="left", rgb=col,
                     spin_from=t_lay))
        else:
            add(Txt(val, x_, top - 60, 150, t_lay, rgb=col, align="left", track=0.03))
        add(Txt(lab1, x_, base + 175, 92, t_lay, rgb=INK, align="left", track=0.05))
        if lab2:
            add(Txt(lab2, x_, base + 265, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    add(Txt("ALL PROPERTY AT COST", dx + 1780, dy - 470, 92, t_lay, rgb=MUTE, align="right", track=0.06))
    add(Txt(F.PPE_COST_S, dx + 1780, dy - 290, 190, t_lay, rgb=INK, align="right", track=0.03))
    add(Txt(F.UNIT, dx - 1740, dy + 645, 88, t_lay, rgb=MUTE, align="left", track=0.06))
    note("SOURCE: " + F.SRC_K25 + "  ·  PROPERTY & EQUIPMENT AT COST, BEFORE DEPRECIATION", dx - 1740, dy + 750, t_lay,
         align="left", max_w=3480)
    frame(L(61) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.28, light=(dx + 200, dy - 100), radius=3000)
    frame(t_8 + 0.3, dx + 15, dy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(dx - 1300, dy + 100), radius=2700)
    frame(L(62) + 0.3, dx + 20, dy + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.28, light=(dx - 700, dy), radius=2700)
    frame(L(63) + 0.3, dx + 25, dy + 10, SW, SH, zoom=Z * 1.028, rot=-0.08, strength=0.28, light=(dx + 0, dy + 50), radius=2800)
    frame(E(63) - 0.1, dx + 30, dy + 10, SW, SH, zoom=Z * 1.034, rot=-0.12, strength=0.28, light=(dx + 300, dy), radius=3000)

    # ================================================================ E  net property, nearly half: lines 64-65
    ex, ey = ctx.st(4, 4)
    t_lay = L(64) - 0.5
    t_dep, t_28 = W(64, "depreciation"), W(64, "twenty-eight")
    t_half = W(65, "half")
    head("PROPERTY VS ALL ASSETS  ·  END OF 2025", ex - 1740, ey - 620, t_lay, align="left")
    ts_, tg_, tcols = 90.0, 5.0, 5
    tp_ = ts_ + tg_
    tx0, tbase = ex - 180, ey + 640
    add(BlockWall(tx0, tbase, F.ASSETS_BLK, tcols, ts_, t_lay, rise_t=t_lay - 2.0, mat="foam", gap=tg_, dim_a=0.55, sfx=False,
                  lits=[(t_28 - 0.05, 0.0, F.PPE_NET_BLK, "lit:white2"), (t_28 + 0.15, F.PPE_NET_BLK, 100.0, "grey")]))
    add(LitTxt("OTHER ASSETS", tx0 + tcols * tp_ + 60, ey - 130, 92, t_lay, t_28 + 0.25, rgb=MUTE, align="left", track=0.06))
    y_half = tbase - F.HALF_BLK / tcols * tp_
    y_net = tbase - F.PPE_NET_BLK / tcols * tp_
    add(Rule((tx0 - 70, y_half), (tx0 + tcols * tp_ + 120, y_half), t_half - 0.05, dur=0.35, width=12, rgb=TEAL, dash=(30, 18)))
    add(Txt("HALF", tx0 + tcols * tp_ + 150, y_half + 34, 100, t_half + 0.1, rgb=TEAL_DEEP, align="left", track=0.08))
    add(Rule((tx0 - 50, tbase), (tx0 - 50, y_net), t_28 + 0.1, dur=0.4, width=12, rgb=TEAL))
    add(Rule((tx0 - 80, y_net), (tx0 - 20, y_net), t_28 + 0.45, dur=0.1, width=12, rgb=TEAL))
    add(Rule((tx0 - 80, tbase), (tx0 - 20, tbase), t_28 + 0.1, dur=0.1, width=12, rgb=TEAL))
    add(Txt("PROPERTY & EQUIPMENT", ex - 1740, ey - 440, 110, t_lay, rgb=INK, align="left", track=0.05))
    add(Txt("LAND · BUILDINGS · EQUIPMENT", ex - 1740, ey - 335, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    add(Txt("AT COST  " + F.PPE_COST_S, ex - 1740, ey - 150, 110, t_lay, rgb=MUTE, align="left", track=0.05))
    add(LitTxt("− DEPRECIATION  " + F.DEPREC_S, ex - 1740, ey - 30, 100, t_lay, t_dep, rgb=INK, align="left", track=0.05))
    add(Land(ex - 1740, ey + 260, 260, F.PPE_NET, t_28 - 0.02, fmt=lambda v: F.PPE_NET_S, align="left", rgb=TEAL_DEEP,
             spin_from=t_lay))
    add(LitTxt("NET", ex - 1740 + tw(F.PPE_NET_S, 260, 0.03) + 50, ey + 255, 130, t_lay, t_28 + 0.1, rgb=INK, align="left",
               track=0.06))
    rx_ = ex + 780
    add(Txt("TOTAL ASSETS", rx_, ey - 440, 110, t_lay, rgb=INK, align="left", track=0.05))
    add(Txt(F.ASSETS_S, rx_, ey - 250, 200, t_lay, rgb=INK, align="left", track=0.03))
    add(Land(rx_, ey + 330, 260, 47, t_half - 0.02, fmt=lambda v: F.PPE_SHARE_S, align="left", rgb=TEAL_DEEP, spin_from=t_lay))
    add(LitTxt("OF TOTAL ASSETS", rx_, ey + 440, 100, t_lay, t_half + 0.1, rgb=INK, align="left", track=0.05))
    add(Txt(F.UNIT, ex - 1740, ey + 645, 88, t_lay, rgb=MUTE, align="left", track=0.06))
    note("SOURCE: " + F.SRC_K25 + "  ·  NET PROPERTY & EQUIPMENT ÷ TOTAL ASSETS", ex - 1740, ey + 750, t_lay, align="left",
         max_w=3480)
    frame(L(64) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.28, light=(ex - 1100, ey - 150), radius=2800)
    frame(t_28 + 0.2, ex + 15, ey + 5, SW, SH, zoom=Z * 1.014, rot=0.04, strength=0.28, light=(ex - 500, ey + 200), radius=2800)
    frame(L(65) + 0.1, ex + 20, ey + 5, SW, SH, zoom=Z * 1.024, rot=-0.04, strength=0.28, light=(ex + 600, ey + 100), radius=2800)
    frame(E(65) - 0.1, ex + 25, ey + 10, SW, SH, zoom=Z * 1.032, rot=-0.1, strength=0.28, light=(ex + 700, ey + 200), radius=2900)

    # ================================================================ F  the road of years and its fork: lines 66-69
    fx, fy = ctx.st(4, 5)
    t_lay = E(65) - 0.2                                    # line 65's 0.6 s pause: laid out before the glide starts
    t_fr2, t_20y, t_yrs = W(66, "franchise"), W(66, "twenty"), W(66, "years")
    t_ends, t_ctrl, t_land2 = W(67, "ends"), W(67, "controls"), W(67, "land")
    t_same, t_diff, t_close = W(68, "same"), W(68, "different"), W(68, "close")
    t_pay, t_after = W(69, "pay"), W(69, "after")
    head("A FRANCHISE ON MCDONALD'S SITE  ·  THE 10-K'S TERMS", fx - 1740, fy - 620, t_lay, align="left")
    x0, ry, ln = fx - 1650, fy - 150, 1700.0
    road = add(YearRoad(x0, ry, ln, F.TERM_YEARS, t_lay, (t_fr2 - 0.1, t_yrs + 0.4), t_ctrl - 0.05,
                        [(fx + 780, fy - 500, t_same - 0.05, "same"), (fx + 780, fy - 150, t_diff - 0.05, "new"),
                         (fx + 780, fy + 200, t_close - 0.05, "closed")]))
    for k in (0, 5, 10, 15, 20):
        lab = ("YEAR " + str(k)) if k in (0, F.TERM_YEARS) else str(k)
        add(Txt(lab, road.year_x(k), fy + 110, 92, t_lay, rgb=MUTE, track=0.06))
    add(LitTxt("THE FRANCHISE", fx - 1740, fy - 400, 120, t_lay, t_fr2, rgb=INK, align="left", track=0.05))
    add(Land(fx - 1740 + tw("THE FRANCHISE", 120, 0.05) + 50, fy - 400, 170, F.TERM_YEARS, t_20y - 0.02,
             fmt=lambda v: F.TERM_S, align="left", spin_from=t_lay))
    add(LitTxt("TERM ENDS", road.year_x(F.TERM_YEARS - 2.5), fy - 325, 92, t_lay, t_ends, rgb=INK, track=0.06))
    add(Ping(road.year_x(F.TERM_YEARS), ry, t_ends - 0.05, r=170, rings=2))
    for (lab, yy, t_) in (("SAME OWNER", fy - 500, t_same), ("A NEW FRANCHISEE", fy - 150, t_diff), ("CLOSED", fy + 200, t_close)):
        add(LitTxt(lab, fx + 930, yy + 38, 110, t_lay, t_, rgb=INK, align="left", track=0.05))
    add(LitTxt("THE SITE STAYS WITH MCDONALD'S", fx - 1740, fy + 310, 110, t_lay, t_land2 - 0.1, rgb=TEAL_DEEP, align="left",
               track=0.05, max_w=2400))
    add(LitTxt("THE 10-K: " + F.CONTROL_QUOTE, fx - 1740, fy + 420, 84, t_lay, t_land2 + 0.2, rgb=MUTE, align="left",
               track=0.05, max_w=2450))
    add(Txt("?", fx + 1580, fy + 500, 360, t_pay - 0.05, rgb=TEAL_DEEP))
    note("ONE SEGMENT = ONE YEAR  ·  FRANCHISE ARRANGEMENTS: GENERALLY " + F.TERM_S, fx + 1780, fy + 645, t_lay, align="right",
         max_w=2900)
    note("SOURCE: " + F.SRC_K25, fx + 1780, fy + 750, t_lay, align="right", max_w=2900)
    vx_, vy_ = ctx.along(4, 5)
    add(Arrow((fx - 1500, fy + 760), (fx - 1500 + vx_ * 560, fy + 760), t_after - 0.05, dur=0.45, width=20, head=85, rgb=TEAL,
              sfx=True))
    frame(L(66) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.28, light=(fx - 900, fy - 200), radius=2800)
    frame(t_yrs + 0.2, fx + 15, fy + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(fx - 200, fy - 150), radius=2900)
    frame(L(67) + 0.3, fx + 20, fy + 5, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(fx - 500, fy + 150), radius=2900)
    frame(L(68) + 0.3, fx + 25, fy + 10, SW, SH, zoom=Z * 1.024, rot=-0.05, strength=0.28, light=(fx + 900, fy - 150), radius=2700)
    frame(L(69) + 0.3, fx + 30, fy + 10, SW, SH, zoom=Z * 1.03, rot=-0.08, strength=0.28, light=(fx + 700, fy + 250), radius=2900)
    # last key 0.15 s BEFORE the line ends: the camera follows the road out into the turn
    frame(E(69) - 0.15, fx - 30, fy + 20, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.28, light=(fx - 900, fy + 300), radius=2900)
