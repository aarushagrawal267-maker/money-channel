"""Chapter 1  REEL 1 · THE $50M NO  (lines 1-16).  Run 1, the top strip of film; visited RIGHT -> LEFT.

Stations (frames; ctx.st(1, k), k = 0..5 in visiting order: x = 23000, 18400, 13800, 9200, 4600, 0):
    A k=0  lines 1-2    FRAME 0, the hook: WHY DID BLOCKBUSTER / REALLY FAIL? (left), $50M in cerise + half a disc
                        (ONE DISC = $100M), THE ASKING PRICE · PER NETFLIX'S FOUNDERS · 2000, a grey tag BY THEIR ACCOUNT ·
                        ACCOUNTS DIFFER, all on screen at t = 0; "no": a cerise NO stamp
    B k=1  lines 3-4    P03 (a store closing) + SEPT 23, 2010 and a cerise CHAPTER 11 stamp on "bankrupt"; P01 (the Bend
                        store, a 2021 photo) drops in on line 4, its sign ringed on "one": 1 LEFT · BEND, OREGON
    C k=2  lines 5-7    ONE YEAR'S REVENUE as tokens (ONE TOKEN = $100M): NETFLIX · 2025, 452 discs pour in, $45.2B on
                        "forty-five"; BLOCKBUSTER · 2004 · ITS BEST YEAR, 60.5 cases, $6.05B; 7.5× (cerise) on "seven";
                        line 7: ◀◀ 2000: both piles rewind to the year 2000 (Netflix a 0.36 sliver of a disc: $35.9M, LOST
                        $57.4M; Blockbuster 49.6 cases: $4.96B), a cerise ? on "giant"
    D k=3  lines 8-11   the $50M NO again (ringed on "that one"); two clapper slates THE 2000 MEETING: TAKE 1 · PER
                        NETFLIX'S FOUNDERS / TAKE 2 · PER BLOCKBUSTER'S CEO (claps on "differently"); a cerise strike
                        through the NO + NOT THE MISTAKE; an arrow to a rental case whose cerise LATE sticker slaps on
                        "fee": LATE FEES on "hated"
    E k=4  lines 12-14  ◀◀ 1997 on "Rewind"; P04 Reed Hastings and P09 Marc Randolph (later photos) on their names,
                        CO-FOUNDERS · NETFLIX INCORPORATED AUG 1997 (a close-up on the left half); right (pull-back): THE
                        LEGEND: a drawn case APOLLO 13 with a cerise LATE sticker and a $40 tag; a quote slip "a convenient
                        fiction" (MARC RANDOLPH, AS REPORTED BY CNBC, 2017) + a cerise DISPUTED stamp across the case
    F k=5  lines 15-16  THE IDEA, 1997: SELL SOMETHING ONLINE · BUT WHAT? (a card); P05 (a disc on its mailer) drops in on
                        line 16: APRIL 1998 (cerise) · THE WEBSITE OPENS · DVD RENTALS BY MAIL; a cerise arrow out LEFT to
                        the reel's tail (the turn: tape note THE $50M NO · NOT THE MISTAKE, the loop, REEL 2's slate claps)
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static at frame 0. Nothing here may
be added after E(16) + 0.4; scene.py adds the turn.
"""
import kit
from kit import Tag, Txt
from engine import PenMark, Print, Stamp

from items import (ACCENT, FILM_EDGE, INK, MUTE, Arrow, Case, NameCard, QuoteSlip, Rewind, Shift, Slate, Strike, Tokens,
                   draw_token)
from engine import Item, ramp, ease_out_back


class HalfDisc(Item):
    """A single big token (frac of a disc) that sits still: the $50M price drawn as half a Netflix disc."""
    z = 24

    def __init__(self, x, y, d, t_in, frac=0.5, style="ink", t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.d, self.frac, self.style = x, y, d, frac, style

    def bounds(self, res):
        import skia
        return skia.Rect.MakeLTRB(self.x - self.d, self.y - self.d, self.x + self.d, self.y + self.d)

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.35)
        a = self.fade(t) * min(1.0, u * 3)
        if a > 0:
            draw_token(c, "disc", self.x, self.y, self.d, self.style, a, self.frac, 0.7 + 0.3 * ease_out_back(u, 1.4))


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    # ================================================================ A  the hook (frame 0): lines 1-2
    ax, ay = ctx.st(1, 0)
    qx = ax - 1740                                                  # the question, left-aligned
    qs = min(250, kit.fit(res, "WHY DID BLOCKBUSTER", 1820, "cond", 0.04))
    add(Txt("WHY DID BLOCKBUSTER", qx, ay - 330, qs, -1.0, align="left"))
    add(Txt("REALLY FAIL?", qx, ay - 330 + qs * 1.05, qs, -1.0, align="left"))
    add(Txt("THE ASKING PRICE  ·  PER NETFLIX'S FOUNDERS", qx, ay + 210, 104, -1.0, rgb=MUTE, align="left", track=0.06, max_w=1820))
    add(Tag("2000  ·  BY THEIR ACCOUNT  ·  ACCOUNTS DIFFER", qx, ay + 300, 92, -1.0, rgb=FILM_EDGE, text_rgb=INK,
            align="left"))
    # (stage 2: was one line shrunk to 17.7 px caps at 1080p, and it repeated line 9's "tells it differently")
    note("SOURCES: THE FOUNDERS' BOOKS (2019, 2020)", qx, ay + 640, -1.0, align="left", max_w=1820)
    note("BLOCKBUSTER'S THEN-CEO DISAGREES (2022)", qx, ay + 745, -1.0, align="left", max_w=1820)
    # the price: $50M, and what that is in the film's unit: half a disc (ONE DISC = $100M OF REVENUE)
    px_ = ax + 980
    add(Txt(F.OFFER_S, px_, ay - 40, 600, -1.0, rgb=ACCENT, track=0.02))
    d0 = 330
    hd_x, hd_y = ax + 420, ay + 380
    add(HalfDisc(hd_x, hd_y, d0, -1.0, frac=F.OFFER_TOK))
    add(Txt("= HALF A DISC", hd_x + 240, hd_y - 20, 120, -1.0, align="left", track=0.06))
    add(Txt(F.UNIT.replace("TOKEN", "DISC"), hd_x + 240, hd_y + 110, 92, -1.0, rgb=MUTE, align="left", track=0.06))
    t_no = W(2, "no")
    add(Stamp("NO", ax + 1540, hd_y + 20, size=210, rot=-9, t_in=t_no - 0.04, rgb=ACCENT))
    # camera: nearly still at frame 0 (the hook reads at once); the light walks the question -> the price -> NO
    z0 = frame(0.0, ax - 10, ay + 10, SW, SH, rot=-0.2, strength=0.14, radius=3300)     # (h 1700 showed the top perfs, cut)
    frame(W(1, "fifty") - 0.3, ax + 5, ay + 10, SW, SH, zoom=z0 * 1.012, rot=-0.1, strength=0.16, radius=3100,
          light=(px_, ay))
    frame(t_no + 0.2, ax + 20, ay + 5, SW, SH, zoom=z0 * 1.03, rot=0.05, strength=0.18, radius=2600, light=(ax + 1100, ay + 150))
    frame(E(2) + 0.1, ax + 25, ay + 5, SW, SH, zoom=z0 * 1.035, rot=0.1, strength=0.18, radius=2600, light=(ax + 1100, ay + 150))

    # ================================================================ B  2010; the last store: lines 3-4
    bx, by = ctx.st(1, 1)
    pw_ = 1600
    # line 3: P03 alone, CENTRED in the frame (the camera closer); on "Today" it slides left (the editor makes room) and
    # P01 drops in on the right (stage 2: replaced a dashed empty slot that read as a missing image)
    t_slide = L(4) - 0.12
    slide = lambda it: add(Shift(it, a=(880, 0), b=(0, 0), t0=t_slide, dur=0.6))   # noqa: E731
    slide(Print("P03", bx - 880, by - 70, pw_, rot=-1.0, t_in=L(3) - 0.5, border=0.0, pin=False))
    t_bk = W(3, "bankrupt")
    slide(Txt(F.BANKRUPT_DATE, bx - 880 - pw_ / 2, by + 640, 150, L(3) - 0.2, align="left", track=0.04))
    slide(Stamp("CHAPTER 11", bx - 880, by + 70, size=170, rot=-7, t_in=t_bk - 0.02, rgb=ACCENT))
    slide(Txt("BANKRUPTCY FILING  ·  AFP, SEPT 23, 2010", bx - 880 - pw_ / 2, by + 750, 84, t_bk + 0.2, rgb=MUTE, align="left",
              track=0.06))
    p1 = add(Print("P01", bx + 880, by - 70, pw_, rot=1.0, t_in=t_slide + 0.3, border=0.0, pin=False))
    sx_, sy_ = doc.on(p1, 0.66, 0.40)                               # the store's sign in the photo
    t_one = W(4, "one")
    add(PenMark("ellipse", sx_, sy_, 560, 260, t_in=t_one + 0.05, dur=0.45, width=16, seed=5, rgb=ACCENT))
    add(Land(bx + 880 - pw_ / 2, by + 660, 170, 1, t_one + 0.05, fmt=lambda v: "1 LEFT", rgb=ACCENT, align="left"))
    add(Txt("BEND, OREGON  ·  PHOTO, 2021", bx + 880 - pw_ / 2 + tw("1 LEFT", 170) + 60, by + 640, 110, W(4, "Bend") - 0.1,
            align="left", track=0.06))
    add(Txt("FORTUNE, MAR 7, 2019: THE LAST BLOCKBUSTER ON EARTH", bx + 880 - pw_ / 2, by + 750, 84, W(4, "Bend") + 0.1, rgb=MUTE,
            align="left", track=0.06, max_w=1700))
    zb = frame(L(3) + 0.45, bx - 10, by + 65, 1760, 1440, zoom=0.95, rot=0.2, strength=0.18, light=(bx, by), radius=2000)  # P03 alone
    frame(t_bk + 0.3, bx - 5, by + 70, 1760, 1440, zoom=zb * 1.01, rot=0.1, strength=0.2, light=(bx, by + 50), radius=1900)
    frame(L(4) + 0.55, bx + 0, by + 10, SW, SH, zoom=Z * 1.03, rot=-0.05, strength=0.22, light=(bx + 880, by - 50), radius=2400)
    frame(t_one + 0.45, bx + 20, by + 10, SW, SH, zoom=Z * 1.045, rot=-0.15, strength=0.22, light=(bx + 880, by - 50), radius=2300)
    frame(E(4) + 0.05, bx + 25, by + 15, SW, SH, zoom=Z * 1.05, rot=-0.2, strength=0.22, light=(bx + 880, by + 100), radius=2400)

    # ================================================================ C  revenue as tokens; rewind to 2000: lines 5-7
    cx, cy = ctx.st(1, 2)
    t_45, t_bb, t_7 = W(5, "forty-five"), L(6) - 0.25, W(6, "seven")      # (Blockbuster's pile fills before "seven")
    t_rw = L(7) - 0.25                                              # the rewind (in the pause before line 7)
    note(f"ONE YEAR'S REVENUE  ·  {F.UNIT}  ·  DISC: NETFLIX  ·  CASE: BLOCKBUSTER  ·  COMPANY FILINGS", cx, cy + 760, L(5) - 0.4,
         max_w=3300, t_out=t_rw - 0.2)
    cell, gap = 40, 7
    base = cy + 560
    nx0 = cx - 1740                                                 # Netflix's pile (28 a row): x nx0 .. nx0 + 1309
    nf = add(Tokens(nx0, base, "disc", 28, cell, L(5) - 0.5, gap=gap, ghost=(F.NF25_TOK, L(5) - 0.5, t_45 + 0.3),
                    counts=[(W(5, "Netflix"), F.NF25_TOK, t_45 - W(5, "Netflix") + 0.15), (t_rw, F.NF00_TOK, 0.9)]))
    bx0 = cx - 150                                                  # Blockbuster's pile (11 a row): x bx0 .. bx0 + 510
    bb = add(Tokens(bx0, base, "case", 11, cell, L(5) - 0.5, gap=gap, ghost=(F.BB04_TOK, L(5) - 0.5, t_bb + 0.5),
                    counts=[(t_bb - 0.1, F.BB04_TOK, 0.5), (t_rw + 0.1, F.BB00_TOK, 0.6)]))
    add(Txt("NETFLIX  ·  2025", nx0, cy - 560, 110, L(5) - 0.3, align="left", track=0.08, t_out=t_rw - 0.3))
    add(Land(nx0, cy - 330, 220, F.NF_REV_2025, t_45, fmt=lambda v: F.NF25_S, rgb=INK, align="left", spin_from=L(5) - 0.3,
             t_out=t_rw - 0.3))
    assert nf.top_y(F.NF25_TOK) > cy - 300, nf.top_y(F.NF25_TOK)
    add(Txt("BLOCKBUSTER  ·  2004", bx0, cy - 330, 110, L(5) - 0.3, align="left", track=0.08, t_out=t_rw - 0.3))
    add(Txt("ITS BEST YEAR", bx0, cy - 220, 92, t_bb, rgb=MUTE, align="left", track=0.08, t_out=t_rw - 0.3))
    add(Land(bx0, cy + 140, 190, F.BB_REV[2004], t_bb + 0.15, fmt=lambda v: F.BB04_S, align="left", t_out=t_rw - 0.3,
             spin_from=L(5) - 0.3))
    assert bb.top_y(F.BB04_TOK) > cy + 200, bb.top_y(F.BB04_TOK)
    xr_ = cx + 1330
    add(Land(xr_, cy + 60, 400, F.nf_vs_bb_peak, t_7 - 0.02, fmt=lambda v: F.X_PEAK, rgb=ACCENT, hit=0.3, t_out=t_rw - 0.3,
             spin_from=L(5) - 0.3))
    add(Txt("NETFLIX 2025 ÷", xr_, cy + 200, 86, t_7 + 0.2, rgb=MUTE, track=0.06, t_out=t_rw - 0.3))
    add(Txt("BLOCKBUSTER'S BEST", xr_, cy + 300, 86, t_7 + 0.2, rgb=MUTE, track=0.06, t_out=t_rw - 0.3))
    # line 7: rewind to the year 2000 (the piles run back token by token; the labels move to the 2000 figures)
    add(Rewind(nx0 + 150, cy - 500, 190, t_rw - 0.05, rgb=ACCENT))
    add(Txt("THE YEAR 2000", nx0 + 330, cy - 430, 210, t_rw + 0.05, align="left", track=0.04))
    add(Txt("NETFLIX", nx0 + 110, base - 300, 110, t_rw + 0.6, align="left", track=0.08))
    add(Txt(F.NF00_S + " REVENUE", nx0 + 110, base - 130, 150, t_rw + 0.8, align="left", track=0.04))
    add(Txt("AND LOST " + F.NF00_LOSS_S.replace("−", ""), nx0 + 110, base + 5, 110, W(7, "money") - 0.05, rgb=ACCENT, align="left",
            track=0.06))
    b0top = bb.top_y(F.BB00_TOK)
    add(Txt("BLOCKBUSTER", bx0, b0top - 300, 110, t_rw + 0.7, align="left", track=0.08))
    add(Txt(F.BB00_S + " REVENUE", bx0, b0top - 90, 150, t_rw + 0.8, align="left", track=0.04))
    add(Txt("?", xr_, cy + 260, 560, W(7, "giant") - 0.05, rgb=ACCENT))
    sx0, sy0 = nf.cell_xy(0)
    add(PenMark("ellipse", sx0, sy0, 170, 150, t_in=W(7, "small") + 0.05, dur=0.4, width=12, seed=9, rgb=ACCENT))
    note("THE YEAR 2000  ·  NETFLIX FORM S-1 (2002)  ·  BLOCKBUSTER 10-K405 FOR 2000  ·  " + F.UNIT, cx, cy + 760, t_rw + 0.9, max_w=3300)
    nmid = nx0 + nf.width() / 2
    frame(L(5) + 0.45, cx + 10, cy, SW, SH, rot=0.15, strength=0.2, light=(nmid, cy + 100), radius=2400)
    frame(t_45 + 0.4, cx + 15, cy + 5, SW, SH, zoom=Z * 1.02, rot=0.05, strength=0.2, light=(nmid, cy), radius=2500)
    frame(t_bb + 0.4, cx + 25, cy + 5, SW, SH, zoom=Z * 1.03, rot=-0.05, strength=0.2, light=(cx + 300, cy), radius=2600)
    frame(t_7 + 0.4, cx + 35, cy + 5, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, light=(cx + 900, cy - 50), radius=2600)
    frame(L(7) + 0.5, cx + 20, cy + 10, SW, SH, zoom=Z * 1.035, rot=-0.05, strength=0.2, light=(cx - 600, cy + 200), radius=2800)
    frame(E(7) - 0.1, cx + 10, cy + 10, SW, SH, zoom=Z * 1.045, rot=0.1, strength=0.2, light=(cx, cy + 200), radius=2800)

    # ================================================================ D  the no, two versions, not the mistake, a fee: 8-11
    dx, dy = ctx.st(1, 3)
    ox_, oy_ = dx - 1180, dy - 200                                  # the $50M NO (left half); the right half waits empty
    add(Txt("THE OFFER, 2000", dx - 1740, dy - 520, 110, L(8) - 0.4, rgb=MUTE, align="left", track=0.08))
    add(Txt(F.OFFER_S, ox_, oy_ + 130, 440, L(8) - 0.4, rgb=ACCENT, track=0.02))
    add(Stamp("NO", ox_ + 830, oy_ - 40, size=190, rot=-9, t_in=L(8) - 0.25, rgb=ACCENT, sfx=False, shake=False))
    t_one8 = W(8, "that one")
    add(PenMark("ellipse", ox_ + 830, oy_ - 40, 560, 380, t_in=t_one8 + 0.1, dur=0.45, width=14, seed=7, rgb=INK))
    # the two versions of the 2000 meeting (ch3 tells both)
    t_diff = W(9, "differently")
    add(Slate(dx - 1300, dy + 390, 820, 450, L(9) - 0.2, kicker="THE 2000 MEETING", title="TAKE 1", sub="PER NETFLIX'S FOUNDERS",
              t_clap=W(9, "boss") - 0.05, rot=-1.5, sub_rgb=INK, sizes=(0.15, 0.36, 0.16)))
    add(Slate(dx - 380, dy + 390, 820, 450, W(9, "boss") + 0.2, kicker="THE 2000 MEETING", title="TAKE 2",
              sub="PER BLOCKBUSTER'S CEO", t_clap=t_diff, rot=1.5, sub_rgb=INK, sizes=(0.15, 0.36, 0.16)))
    # line 10: not the mistake (the camera pulls back; the right half fills)
    t_nm = W(10, "mistake")
    add(Strike(ox_ - 520, oy_ - 60, ox_ + 1050, oy_ + 40, W(10, "not") - 0.05, dur=0.3, width=32))
    add(Txt("NOT THE MISTAKE", dx + 300, dy - 420, 180, t_nm - 0.05, rgb=ACCENT, align="left", track=0.04))
    # line 11: it came later, and it starts with a fee
    t_later, t_fee, t_hated = W(11, "later"), W(11, "fee"), W(11, "hated")
    add(Arrow((dx + 760, dy - 340), (dx + 1060, dy - 70), t_later - 0.2, dur=0.45, width=16, head=70, rgb=ACCENT, sfx=True))
    add(Case(dx + 1330, dy + 150, 470, t_later - 0.05, title="A MOVIE", sticker="LATE", t_sticker=t_fee - 0.03))
    add(Txt("LATE FEES", dx + 1330, dy + 670, 150, t_hated - 0.05, rgb=ACCENT, track=0.05))
    # line 8: CLOSE on the offer group, centred (stage 2: at zoom 1.10 it sat in the top-left corner over an empty two
    # thirds); line 9 eases back to the left half as the TAKE slates drop in below it
    cam(L(8) + 0.45, dx - 905, dy - 365, 1.52, 0.2, radius=1500, strength=0.16, light=(ox_ + 300, oy_))
    cam(t_one8 + 0.3, dx - 895, dy - 360, 1.55, 0.1, radius=1500, strength=0.16, light=(ox_ + 600, oy_))
    cam(L(9) + 0.3, dx - 520, dy + 0, 1.125, 0.0, radius=1800, strength=0.18, light=(dx - 850, dy + 400))
    cam(t_diff + 0.25, dx - 515, dy + 5, 1.135, -0.05, radius=1800, strength=0.18, light=(dx - 500, dy + 400))
    frame(L(10) + 0.4, dx + 0, dy - 20, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(dx - 300, dy - 250), radius=2600)
    frame(L(11) + 0.4, dx + 15, dy - 15, SW, SH, zoom=Z * 1.035, rot=-0.15, strength=0.2, light=(dx + 1000, dy + 100), radius=2500)
    frame(E(11) - 0.1, dx + 20, dy - 10, SW, SH, zoom=Z * 1.045, rot=-0.2, strength=0.2, light=(dx + 1200, dy + 250), radius=2400)

    # ================================================================ E  rewind to 1997: the founders, the legend: 12-14
    ex, ey = ctx.st(1, 4)
    t_rew, t_97 = W(12, "Rewind"), W(12, "nineteen")
    add(Rewind(ex - 1610, ey - 500, 170, t_rew - 0.3, rgb=ACCENT))
    add(Txt("1997", ex - 1430, ey - 430, 260, t_97 - 0.05, align="left", track=0.04))
    t_reed, t_marc = W(12, "Reed"), W(12, "Marc")
    # the two prints drop in on "nineteen ninety-seven" still DARK (unlit prints on the table) and light up on their names
    # (stage 2: replaced two dashed empty slots that read as missing images)
    from engine import ramp as _ramp
    p4 = add(Print("P04", ex - 1340, ey + 60, 820, rot=-1.2, t_in=t_97 - 0.15, border=0.0, pin=False))
    p9 = add(Print("P09", ex - 470, ey + 60, 470, rot=1.2, t_in=t_97 + 0.0, border=0.0, pin=False))
    p4.dim = lambda t, t_=t_reed: 0.74 * (1 - _ramp(t, t_ - 0.08, 0.3))
    p9.dim = lambda t, t_=t_marc: 0.74 * (1 - _ramp(t, t_ - 0.08, 0.3))
    add(Txt("REED HASTINGS", ex - 1750, ey + 470, 110, t_reed + 0.1, align="left", track=0.06))
    add(Txt("MARC RANDOLPH", ex - 705, ey + 470, 110, t_marc + 0.1, align="left", track=0.06))
    add(Txt("CO-FOUNDERS  ·  LATER PHOTOS  ·  NETFLIX INCORPORATED " + F.FOUNDED, ex - 1750, ey + 570, 84, W(12, "Netflix") + 0.1,
            rgb=MUTE, align="left", track=0.06, max_w=1700))
    # the legend and the dispute (right half: empty until the pull-back)
    t_leg, t_40 = W(13, "legend"), W(13, "forty")
    add(Txt("THE LEGEND", ex + 120, ey - 620, 110, t_leg - 0.1, rgb=MUTE, align="left", track=0.08))
    add(Case(ex + 450, ey - 130, 460, t_leg + 0.05, title="APOLLO 13", sticker="LATE", t_sticker=W(13, "late") - 0.03,
             tag=f"${F.LEGEND_FEE}", t_tag=t_40 - 0.1, tag_size=130))
    t_conv = W(14, "convenient")
    qs_ = add(QuoteSlip(ex + 1220, ey + 430, 1000, 500, t_conv - 0.15, lines=[F.Q_FICTION], source=F.SRC_FICTION.replace(" BY CNBC", "\nBY CNBC"),
                        size=120, rot=1.2, src_size=70))       # (stage 2: the source was one line at 13.6 px caps)
    assert qs_.spare(res) > 0.3 * 120, qs_.spare(res)
    add(Stamp("DISPUTED", ex + 460, ey + 115, size=140, rot=-8, t_in=W(14, "fiction") + 0.05, rgb=ACCENT))   # below the LATE sticker
    cam(L(12) + 0.45, ex - 900, ey - 50, 1.18, 0.2, radius=1600, strength=0.18, light=(ex - 1300, ey - 200))     # close: the left half
    cam(t_97 + 0.4, ex - 890, ey - 45, 1.20, 0.1, radius=1600, strength=0.18, light=(ex - 1300, ey + 50))
    cam(t_marc + 0.3, ex - 880, ey - 40, 1.22, 0.0, radius=1700, strength=0.18, light=(ex - 700, ey + 50))
    frame(L(13) + 0.35, ex + 0, ey - 30, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(ex + 500, ey - 100), radius=2300)
    frame(t_40 + 0.3, ex + 10, ey - 25, SW, SH, zoom=Z * 1.03, rot=-0.15, strength=0.2, light=(ex + 800, ey - 100), radius=2300)
    frame(L(14) + 0.4, ex + 20, ey - 20, SW, SH, zoom=Z * 1.04, rot=-0.2, strength=0.2, light=(ex + 1000, ey + 200), radius=2400)
    frame(E(14) - 0.1, ex + 25, ey - 15, SW, SH, zoom=Z * 1.05, rot=-0.25, strength=0.2, light=(ex + 900, ey + 200), radius=2400)

    # ================================================================ F  the real start; April 1998: lines 15-16
    fx, fy = ctx.st(1, 5)
    t_ent, t_sell = W(15, "entrepreneurs"), W(15, "sell")
    add(NameCard(fx - 950, fy - 120, 1400, 800, L(15) - 0.3, kicker="THE IDEA, 1997", name="Sell something online.", name_size=130,
                 line_size=92, lines=[("TWO FOUNDERS, NO PRODUCT YET", t_ent), ("BUT WHAT?", t_sell + 0.25, ACCENT)], rot=-1.0))
    t_98, t_mail = W(16, "April"), W(16, "mail")
    p5 = add(Print("P05", fx + 850, fy - 120, 1600, rot=1.2, t_in=L(16) - 0.1, border=0.0, pin=False))
    add(Land(fx + 50, fy + 600, 190, 1998, t_98 + 0.05, fmt=lambda v: F.SITE_LAUNCH, rgb=ACCENT, align="left"))
    note("NETFLIX FORM S-1 (MAR 2002)", fx + 50 + tw(F.SITE_LAUNCH, 190, 0.03) + 70, fy + 600, L(16) + 0.3, align="left")
    add(Txt("THE WEBSITE OPENS  ·  DVD RENTALS BY MAIL", fx + 50, fy + 730, 100, W(16, "website") + 0.1, align="left", track=0.05,
            max_w=1700))
    add(Arrow((fx - 700, fy + 560), (fx - 2150, fy + 560), t_mail - 0.1, dur=0.55, width=22, head=95, rgb=ACCENT, sfx=True))
    cam(L(15) + 0.45, fx - 900, fy - 40, 1.25, 0.15, radius=1600, strength=0.18, light=(fx - 1000, fy - 150))  # close: the card
    cam(t_sell + 0.35, fx - 890, fy - 30, 1.28, 0.05, radius=1600, strength=0.18, light=(fx - 1000, fy))
    frame(L(16) + 0.4, fx + 0, fy + 5, SW, SH, zoom=Z * 1.03, rot=-0.05, strength=0.2, light=(fx + 700, fy), radius=2500)
    # last key 0.15 s BEFORE the line ends (stage 2): the camera follows the arrow out, so the move into the turn is a
    # 0.65 s glide instead of a 0.4 s whip
    frame(E(16) - 0.15, fx - 20, fy + 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, light=(fx - 600, fy + 300), radius=2700)
