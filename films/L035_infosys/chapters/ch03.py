"""Chapter 3  III · THE ISSUE  (lines 35-49: the 1991 reforms, "the lifeboat", the filings on liberalisation; February
1993 at ₹95 (₹10 + ₹85), about $3; two accounts of a sale that almost bombed (Business Today, 2011; Forbes India, 2015);
about $4.4 million; trading from June 1993; a hundred shares for ₹9,500; about five acres in Electronics City; "a way
of working").  Row 3 (y = 8,400), travelled LEFT -> RIGHT: stations 3A..3F at x = 0 ... 27,000; THE DOCK is each panel's
TOP-RIGHT corner (x + 800 .. x + 1800, y - 800 .. y - 430: kept free).

Stations (ctx.st(3, k), k = 0..5 in visiting order):
    A k=0  lines 35-37  1991 (coral, on "nineteen") · THE ECONOMIC REFORMS (on "economic"; no politics); a paper lifebuoy
                        dropped on "lifeboat" (a picture for his word) beside his words on a RECREATION page (WHARTON TALK ·
                        20 MAY 2001, EXCERPT), the phrase lit on "lifeboat"; the 2026 20-F's sentence (EXCERPT, no government
                        named) on a second page, "liberalization" lit on "liberalisation"; the chain re-tagged 1991
    B k=1  lines 38-40  a GENERIC share-application form (RECREATION · AN EXAMPLE): DATE filled by hand on "February" (the chain
                        re-tagged 1993), PRICE PER SHARE 95 on "ninety-five"; ₹95 A SHARE lands; two paper blocks on ONE scale
                        cut in ₹10 bands (ONE BAND = ₹10): ₹10 FACE VALUE drops in on "ten", the coral ₹85 PREMIUM (8.5 bands)
                        on "eighty-five"; ≈ $3.16 A SHARE on "three" (AT ₹30.04 PER $ · FEB 1993 AVERAGE · FRED · COMPUTED)
    C k=2  lines 41-44  TWO ACCOUNTS, KEPT APART by a dashed fold: left, a Business Today clipping (RECREATION, 9 JAN 2011)
                        with 'almost bombed' lit on "almost", 'too high for an obscure company' on "too", 'scraped through' on
                        "scraped", '13 per cent' on "thirteen"; a paper disc (the equity) with a 13% wedge lifted out on
                        "thirteen": MORGAN STANLEY · 13% · OF THE EQUITY; right, a card lying face down turns over on
                        "Forbes": FORBES INDIA · 2 FEB 2015 · NEMISH SHAH'S ACCOUNT, UNDERSUBSCRIBED on its word, INVESTORS
                        HAD TO BE CONVINCED on "convince", THE BANK: ENAM on "bank"
    D k=3  lines 45-47  RAISED IN THE ISSUE: $4.4 MILLION on "four" (INFOSYS PROSPECTUS · 11 MAR 1999), ≈ ₹13.2 CRORE on
                        "thirteen" (FRED, COMPUTED); a bundle of 100 generic share certificates stamped LISTED · JUN 1993 on
                        "June"; 100 SHARES = ₹9,500 on "nine"; a coral string tied round the bundle on "hundred"; 1D's flap B
                        (100 SHARES: ₹ ?) lit, still SHUT, ringed, and THIS BUNDLE RETURNS AT STOP VI on "Keep"
    E k=4  line 48      a plot printed on the card is CUT OUT on "land", lifts, pegs and a coral surveyor's string go round it;
                        the camera pushes in on the plot and pulls back to reveal ELECTRONICS CITY (on "Electronics"),
                        BENGALURU · ACQUIRED 1993 (on "Bengaluru") and ≈ 5 ACRES (on "five"); INFOSYS PROSPECTUS · 11 MAR 1999
    F k=5  line 49      a cut-paper building on the plot's card, its outline cut; NEXT: IV · THE MODEL on "built"; the coral
                        arrow out RIGHT along the card into the turn
Every number comes from ctx.F (facts.py; the stage-2 block). Facts land at once. Nothing here is keyed after E(49) + 0.4;
scene.py adds the turn (U3, J4).
"""
import math

import kit
from kit import Txt
import skia
from engine import Item, ramp

from items import (ACCENT, ACCENT_DEEP, DIMTXT, INK, MUTE, PAPER, AppForm, Arrow, BlockStack, Flap, FlipCard, InkStamp,
                   LandPlot, Lifebuoy, LitTxt, PaperDisc, PhrasePage, Ping, Ring, Rule, ShareBundle, Veil, draw_card,
                   paint, wrap_words)


class _Building(Item):
    """a cut-paper building (a generic block: a window grid and a door) whose outline is cut along dashes at cut_t and
    lifts a little; (x, y) = its ground centre"""
    z = 30

    def __init__(self, x, y, w, h, t_in, cut_t):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.cut_t = x, y, w, h, cut_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 1.5, self.w * 2, self.h * 2)

    def cues(self):
        return [("slide", self.cut_t, 0.3, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        u = ramp(t, self.cut_t, 0.5)
        lift = 16 * u
        R = skia.Rect.MakeLTRB(self.x - self.w / 2, self.y - self.h, self.x + self.w / 2, self.y).makeOffset(-lift * 0.5, -lift)
        c.drawRect(R.makeOffset(14 + 24 * u, 20 + 30 * u), paint((40, 28, 16), 0.28 * a * (0.4 + 0.6 * u), blur=14))
        draw_card(c, R, a, shadow=False)
        cols, rows = 6, 4
        gw, gh = R.width() / (cols + 1), (R.height() - 260) / (rows + 0.5)
        for i in range(cols):
            for j in range(rows):
                W_ = skia.Rect.MakeXYWH(R.left() + gw * (i + 0.6), R.top() + 90 + gh * j, gw * 0.62, gh * 0.58)
                c.drawRect(W_, paint((206, 196, 176), a)); c.drawRect(W_, paint((150, 136, 112), 0.7 * a, stroke=3))
        D = skia.Rect.MakeXYWH(R.centerX() - 70, R.bottom() - 190, 140, 190)
        c.drawRect(D, paint((190, 178, 156), a)); c.drawRect(D, paint((120, 104, 84), 0.8 * a, stroke=4))
        dp = paint((120, 106, 86), 0.9 * a, stroke=5)
        if u < 1:
            dp.setPathEffect(skia.DashPathEffect.Make([22, 14], 0))
        c.drawRect(R, dp)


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

    def hold(t_a, t_b, x, y, z0=0.885, z1=0.900, dx=10.0, light=None):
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

    # ================================================================ A  1991: the reforms; the lifeboat; liberalisation: 35-37
    ax, ay = ctx.st(3, 0)
    ta = L(35) - 0.6
    t_91, t_eco = W(35, "nineteen"), W(35, "economic")
    add(LitTxt(F.REFORM_YEAR_S, ax - 1760, ay - 470, 260, ta, t_91, rgb=ACCENT_DEEP, dim_rgb=PAPER, align="left",
               track=0.0, font="fig"))
    add(LitTxt(F.REFORM_S, ax - 1760, ay - 330, 92, ta, t_eco, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    t_life = W(36, "lifeboat")
    add(Lifebuoy(ax - 1240, ay + 300, 290, ta, t_life - 0.12))
    note("A PICTURE FOR HIS WORD", ax - 1240, ay + 705, ta, size=76)
    q = F.MURTHY_LIFEBOAT_EXCERPT + " \u2026"
    ql = wrap_words(res, "\u201c" + q + "\u201d", 76, 1380 * 0.82 - 10, "serif") + ["\u2014 N. R. Narayana Murthy"]
    page(ax + 70, ay - 780, 1380, ql, 76, "WHARTON TALK · 20 MAY 2001", F.LIFE_FOOT,
         spans(ql, "lifeboat that rescued Infosys", t_life - 0.05), t_in=ta)
    t_lib = W(37, "liberalisation")
    ll = wrap_words(res, "\u201c" + F.LIB_EXCERPT + "\u201d", 72, 2320 * 0.82 - 10, "serif")
    page(ax + 600, ay + 130, 2320, ll, 72, F.LIB_HEAD, F.LIB_FOOT, spans(ll, "liberalization", t_lib - 0.05), t_in=ta + 0.1)
    ctx.hop(3, 0, L(35) + 1.0)
    ctx.tags.append((t_eco, F.REFORM_YEAR_S))
    add(Ping(*ctx.dock(3, 0), t_eco + 0.05, r=200))
    hold(L(35) + 0.5, E(35) - 0.05, ax, ay, light=(ax - 1100, ay - 350))
    frame(L(36) + 0.2, ax + 15, ay + 6, zoom=0.895, strength=0.24, light=(ax - 500, ay - 250))
    frame(E(36) - 0.05, ax + 20, ay + 8, zoom=0.90, strength=0.24, light=(ax - 600, ay - 100))
    frame(L(37) + 0.3, ax + 30, ay + 10, zoom=0.90, strength=0.24, light=(ax + 800, ay + 400))
    frame(E(37) - 0.05, ax + 40, ay + 12, zoom=0.905, strength=0.24, light=(ax + 700, ay + 420))

    # ================================================================ B  Feb 1993: ₹95 = ₹10 + ₹85; ≈ $3.16: lines 38-40
    bx, by = ctx.st(3, 1)
    tb = L(38) - 0.7
    t_feb, t_95 = W(38, "February"), W(38, "ninety-five")
    t_10, t_85, t_3 = W(39, "ten"), W(39, "eighty-five"), W(40, "three")
    hx_ = bx - 1760                                              # the heading row (top left; the dock is top right)
    add(ctx.Land(hx_, by - 600, 230, F.IPO_PRICE_RS, t_95, fmt=lambda v: F.ISSUE_S, font="fig", align="left",
                 rgb=ACCENT_DEEP, spin_from=tb))
    add(LitTxt("A SHARE", hx_ + tw(F.ISSUE_S, 230, "fig", 0.0) + 50, by - 610, 96, tb, t_95, rgb=INK, dim_rgb=DIMTXT,
               align="left", track=0.05))
    note(F.ISSUE_SRC_A, bx - 660, by - 610, tb, size=76, align="left")
    add(AppForm(bx - 1050, by + 100, 1400, 1240, tb, F.FORM_HEAD, F.FORM_SUB, F.FORM_FIELDS,
                fills=[(0, F.FORM_DATE, t_feb - 0.05), (2, F.FORM_PRICE, t_95 - 0.05)], foot=F.FORM_FOOT))
    UNIT = 9.0
    st_ = add(BlockStack(bx + 200, by + 720, 440, UNIT, [(F.IPO_PAR_RS, t_10 - 0.05, "paper"),
                                                         (F.IPO_PREMIUM_RS, t_85 - 0.05, "accent")], tb, band=F.BAND_RS))
    r0, r1 = st_.block_rect(0), st_.block_rect(1)
    RX = bx + 540
    add(LitTxt(F.PREM_LABEL_S, RX, r1.centerY() + 35, 100, tb, t_85, rgb=ACCENT_DEEP, dim_rgb=PAPER, align="left",
               track=0.04))
    note(F.ISSUE_SRC_B, RX, r1.centerY() + 125, tb, size=76, align="left")
    tag(F.UNIT_BAND, RX, by + 440, tb + 0.2, size=80)
    add(LitTxt(F.PAR_LABEL_S, RX, r0.centerY() + 30, 92, tb, t_10, rgb=INK, dim_rgb=PAPER, align="left", track=0.04))
    add(ctx.Land(bx + 1760, by - 280, 140, F.ipo_price_usd_1993, t_3, fmt=lambda v: F.ISSUE_USD_S + " A SHARE", font="fig",
                 align="right", rgb=INK, spin_from=tb))
    note(F.FRED93_A, bx + 1760, by - 190, tb, size=76, align="right")
    note(F.FRED93_B, bx + 1760, by - 105, tb, size=76, align="right")
    ctx.tags.append((W(38, "ninety-three"), F.ISSUE_MONTH_S.split()[1]))
    ctx.hop(3, 1, L(38) + 0.35)
    hold(L(38) + 0.45, E(38) - 0.05, bx, by, light=(bx - 700, by - 100))
    frame(L(39) + 0.2, bx + 15, by + 6, zoom=0.895, strength=0.24, light=(bx + 500, by + 300))
    frame(E(39) - 0.05, bx + 20, by + 8, zoom=0.90, strength=0.24, light=(bx + 500, by + 200))
    frame(E(40) - 0.05, bx + 30, by + 10, zoom=0.905, strength=0.24, light=(bx + 1000, by + 0))

    # ================================================================ C  two accounts, kept apart: lines 41-44
    cx, cy = ctx.st(3, 2)
    tc = L(41) - 0.7
    PW = 1340
    bl = []
    for s_ in F.BT_WORDS:
        bl += wrap_words(res, s_, 68, PW * 0.82 - 10, "serif")
    bl[0] = "\u201c" + bl[0]
    bl[-1] = bl[-1] + "\u201d"
    hi = (spans(bl, "almost bombed", W(41, "almost") - 0.05) + spans(bl, "too high for an obscure company", W(42, "too") - 0.05)
          + spans(bl, "scraped through", W(43, "scraped") - 0.05) + spans(bl, "13 per cent", W(43, "thirteen") - 0.05))
    pg, ph = page(cx - 1760 + PW / 2, cy - 745, PW, bl, 68, F.BT_HEAD, F.BT_FOOT, hi, t_in=tc)
    t_13 = W(43, "thirteen")
    DX, DY = cx - 50, cy - 70
    add(PaperDisc(DX, DY, 220, tc + 0.1, F.MORGAN_STANLEY_PCT / 100, t_13 - 0.1, lift=120))
    add(LitTxt("MORGAN STANLEY", DX, cy + 270, 76, tc, W(43, "Morgan"), rgb=INK, dim_rgb=DIMTXT, track=0.04))
    add(ctx.Land(DX, cy + 500, 220, F.MORGAN_STANLEY_PCT, t_13, fmt=lambda v: F.MS_PCT_S, font="fig", align="center",
                 rgb=ACCENT_DEEP, spin_from=tc))
    add(LitTxt("OF THE EQUITY", DX, cy + 600, 76, tc, t_13, rgb=MUTE, dim_rgb=PAPER, track=0.05))
    add(Rule((cx + 360, cy - 720), (cx + 360, cy + 720), tc, dur=0.01, width=6, rgb=(150, 136, 112), dash=(26, 18)))
    t_fb = W(44, "Forbes")
    rows = [(F.FI15_HEAD, 76, "cond", INK, t_fb, 150), (F.FI15_SUB, 76, "cond", MUTE, t_fb, 250),
            (F.FI15_ROWS[0], 120, "fig", ACCENT_DEEP, W(44, "undersubscribed"), 480),
            ("INVESTORS HAD TO", 88, "cond", INK, W(44, "convince"), 660), ("BE CONVINCED", 88, "cond", INK, W(44, "convince"), 770),
            (F.FI15_ROWS[2], 80, "cond", MUTE, W(44, "bank"), 950)]
    assert " ".join(r[0] for r in rows[3:5]) == F.FI15_ROWS[1]
    add(FlipCard(cx + 1110, cy + 170, 1300, 1140, tc, t_fb - 0.1, rows, back=F.ACCOUNT_TAGS[1]))
    ctx.hop(3, 2, L(41) + 0.35)
    hold(L(41) + 0.45, E(41) - 0.05, cx, cy, light=(cx - 1000, cy - 300))
    frame(L(42) + 0.2, cx + 10, cy + 4, zoom=0.895, strength=0.24, light=(cx - 1000, cy - 100))
    frame(L(43) + 0.3, cx + 20, cy + 8, zoom=0.90, strength=0.24, light=(cx - 500, cy + 150))
    frame(E(43) - 0.05, cx + 25, cy + 10, zoom=0.90, strength=0.24, light=(cx - 200, cy + 250))
    frame(t_fb + 0.4, cx + 35, cy + 12, zoom=0.90, strength=0.24, light=(cx + 1100, cy + 200))
    frame(E(44) - 0.05, cx + 40, cy + 14, zoom=0.905, strength=0.24, light=(cx + 1100, cy + 300))

    # ================================================================ D  $4.4M ≈ ₹13.2 crore; listed; 100 shares = ₹9,500: 45-47
    dx_, dy_ = ctx.st(3, 3)
    td = L(45) - 0.7
    add(Txt(F.RAISED_HEAD_S, dx_ - 1760, dy_ - 620, 84, td, rgb=MUTE, align="left", track=0.07))
    add(ctx.Land(dx_ - 1760, dy_ - 420, 200, F.IPO_GROSS_USD, W(45, "four"), fmt=lambda v: F.IPO_USD_S, font="fig",
                 align="left", rgb=INK, spin_from=td))
    note(F.SRC_F1.split(" · ")[0], dx_ - 1760, dy_ - 320, td, size=76, align="left")
    note(F.SRC_F1.split(" · ")[1], dx_ - 1760, dy_ - 235, td, size=76, align="left")
    add(ctx.Land(dx_ - 1760, dy_ - 60, 170, F.IPO_GROSS_RS, W(45, "thirteen"), fmt=lambda v: F.IPO_RS_S, font="fig",
                 align="left", rgb=INK, spin_from=td))
    note(F.FRED93_A, dx_ - 1760, dy_ + 30, td, size=76, align="left")
    note(F.FRED93_B, dx_ - 1760, dy_ + 115, td, size=76, align="left")
    t_keep = W(47, "Keep")
    letter, title, front, foot = F.FLAP_B
    add(Flap(dx_ - 970, dy_ + 515, 1580, 360, td + 0.1, t_keep, letter, title, front, foot, size=74))
    add(Ring(dx_ - 970 - 790 + 360 * 0.40, dy_ + 515, 360 * 0.33, t_keep + 0.1, width=12, rgb=ACCENT, dur=0.35, z=40))
    BXc, BYc = dx_ + 520, dy_ + 230
    bun = add(ShareBundle(BXc, BYc, 1300, 700, td + 0.05, W(47, "hundred") - 0.1, F.CERT_S, F.CERT_SUB_S))
    add(InkStamp(F.LISTED_S, *bun.stamp_xy(), 80, W(46, "June") - 0.02, rot=-7))
    t_lot = W(47, "nine")
    add(LitTxt(F.LOT_HEAD_S, dx_ - 150, dy_ - 275, 100, td, W(47, "hundred"), rgb=INK, dim_rgb=DIMTXT, align="left",
               track=0.04))
    add(ctx.Land(dx_ - 150 + tw(F.LOT_HEAD_S, 100) + 90, dy_ - 275, 220, F.IPO_LOT_COST_RS, t_lot,
                 fmt=lambda v: F.LOT_COST_S, font="fig", align="left", rgb=ACCENT_DEEP, spin_from=td))
    add(LitTxt(F.BUNDLE_NOTE_S, dx_ + 1760, dy_ + 725, 80, td, t_keep, rgb=ACCENT_DEEP, dim_rgb=PAPER, align="right",
               track=0.05))
    ctx.hop(3, 3, L(45) + 0.35)
    hold(L(45) + 0.45, E(45) - 0.05, dx_, dy_, light=(dx_ - 1100, dy_ - 250))
    frame(L(46) + 0.2, dx_ + 15, dy_ + 6, zoom=0.895, strength=0.24, light=(dx_ + 400, dy_ + 200))
    frame(L(47) + 0.3, dx_ + 25, dy_ + 10, zoom=0.90, strength=0.24, light=(dx_ + 500, dy_ + 0))
    frame(E(47) - 0.05, dx_ + 35, dy_ + 12, zoom=0.905, strength=0.24, light=(dx_ - 300, dy_ + 300))

    # ================================================================ E  about five acres, Electronics City: line 48
    ex, ey = ctx.st(3, 4)
    te = L(48) - 0.7
    t_land, t_el, t_blr, t_five = W(48, "land"), W(48, "Electronics"), W(48, "Bengaluru"), W(48, "five")
    PX0, PY0 = ex - 470, ey + 60
    pts = [(PX0 - 1030, PY0 - 440), (PX0 + 850, PY0 - 520), (PX0 + 1020, PY0 + 400), (PX0 - 900, PY0 + 540)]
    add(LandPlot(pts, te, t_land - 0.35, t_land + 0.35, t_land + 0.6))
    add(LitTxt(F.LAND_PLACE_S, ex + 800, ey - 260, 92, te, t_el, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
    add(LitTxt(F.LAND_CITY_A, ex + 800, ey - 150, 84, te, t_blr, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    add(LitTxt(F.LAND_CITY_B, ex + 800, ey - 60, 76, te, t_blr, rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    add(ctx.Land(ex + 800, ey + 220, 180, F.LAND_ACRES, t_five, fmt=lambda v: F.LAND_S, font="fig", align="left",
                 rgb=ACCENT_DEEP, spin_from=te))
    note(F.SRC_F1, ex - 1500, ey + 720, te, size=76, align="left")
    ctx.hop(3, 4, L(48) + 0.35)
    frame(L(48) + 0.45, ex, ey, zoom=0.885, strength=0.24, light=(ex - 300, ey))
    frame(t_land - 0.45, ex + 5, ey + 2, zoom=0.89, strength=0.24, light=(ex - 400, ey))
    ctx.cam(t_land + 0.35, PX0 + 20, PY0 + 20, 1.6, 0.0, radius=1400, strength=0.16)          # in on the plot as it is cut
    ctx.cam(t_blr - 0.55, PX0 + 30, PY0 + 25, 1.64, 0.0, radius=1400, strength=0.16)
    frame(t_blr + 0.3, ex + 10, ey + 4, zoom=0.895, strength=0.24, light=(ex + 900, ey - 100))  # pull back: the labels
    frame(E(48) - 0.05, ex + 20, ey + 6, zoom=0.905, strength=0.24, light=(ex + 900, ey + 150))

    # ================================================================ F  a way of working; next: line 49
    fx, fy = ctx.st(3, 5)
    tf = L(49) - 0.8
    add(_Building(fx - 650, fy + 520, 1300, 1050, tf, W(49, "built") - 0.05))
    add(LitTxt(F.NEXT_3, fx + 250, fy + 40, 110, tf, W(49, "built"), rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left",
               track=0.05))                                      # (line 49 is 1.7 s: lit early enough to be read)
    ctx.hop(3, 5, L(49) + 0.35)
    frame(L(49) + 0.45, fx, fy, zoom=0.89, strength=0.24, light=(fx - 300, fy))
    frame(E(49) - 0.15, fx + 12, fy + 4, zoom=0.90, strength=0.24, light=(fx + 300, fy))
    add(Arrow((fx + 1850, fy - 560), (fx + 2650, fy - 560), E(49) - 0.05, dur=0.35, width=18, head=60, rgb=ACCENT))
    add(Veil(ctx.board, fx - 2700, fy - 1050, fx + 2700, fy + 1050, E(49) + 0.25, strength=0.30))
