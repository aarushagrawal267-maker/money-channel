"""Chapter 3  III · THE EQUITY CULT  (lines 30-40: 1977 to the 1980s).  Row 3 (y = 5,800: the bolt is SHIRTING here, an
off-white poplin with a grey-blue stripe), travelled LEFT -> RIGHT: stations 3A..3F at x = 0, 5,400 ... 27,000.

Stations (ctx.st(3, k), k = 0..5 in visiting order):
    A k=0  lines 30-31  his statement to shareholders of 8 Apr 2002 (RECREATION, his words only): F.Q_IPO highlighted as
                        read; right, THE FIRST ISSUE · 1977: ₹2.82 (rani pink) CRORE lands on "two point eight two",
                        58,000 INVESTORS on "fifty-eight thousand"; the sum chalked on the cloth (₹2,82,00,000 ÷ 58,000)
                        and ≈ ₹486 EACH lands on "five hundred" (AN AVERAGE · COMPUTED: the voice says "under ₹500")
    B k=1  lines 32-34  OVERSUBSCRIBED 7× (?× before "seven"): ONE SWATCH = ALL THE SHARES ON OFFER: one pink swatch
                        OFFERED, seven swatches ASKED FOR laid on "seven" (ILLUSTRATION OF THE MULTIPLE · NO BIDS FIGURE,
                        RELIANCE, 'OUR HISTORY'); AGED 44 lands on "forty-four"; COMPANY VALUE · 1977 ₹10 CRORE on "ten
                        crore" (HIS WORDS · 8 APR 2002); right, Reliance's history page (RECREATION, RELIANCE'S WORDS
                        ONLY): "ushering the equity cult in India" highlighted on "equity cult", chalk-underlined, the tag
                        RELIANCE'S HISTORY
    C k=2  lines 35-37  CONVERTIBLE DEBENTURE lights on "convertible", = A LOAN THAT LATER TURNS INTO SHARES on "loans"; a
                        plain folded slip (ILLUSTRATION) shows A LOAN, then unfolds on "turn into shares" to SHARES; ONE
                        SWATCH = 10 LAKH SHARES (said on screen): MAY 1977 · 59,51,100 SHARES = ≈ 6 swatches, then the
                        CONVERSIONS, 1980-88 pile is laid (≈ 94 swatches, same size and pitch) to land on "nine crore"
                        with 9,44,08,145 NEW SHARES and ≈ 94 SWATCHES; ≈ 16× lands on "sixteen" with A SHARE COUNT, NOT
                        RUPEES · COMPUTED and RELIANCE, BUILD-UP OF EQUITY SHARE CAPITAL; the May 1977 pile ringed on "May"
    D k=3  line 38      THE 1980s · MEETINGS ON OPEN GROUND: a chalked oval ground, a few cut-paper figures scattered on
                        arrival, fills from "open grounds" to "thousands" (ILLUSTRATION · NOT A HEADCOUNT); under it, small: the accounts differ,
                        both attributed (F.AGM_S2: no journalist named); no number in the voice
    E k=4  line 39      the Civic Address page again (RECREATION, the same speech as 1A / 1E / 2E): "Here, I developed
                        the basic philosophy of my life." on "philosophy", "To win people's trust and to share wealth." on
                        "win" / "trust" ("trust" underlined in pink chalk); P03 DALAL STREET TODAY (brass clip, PHOTO:
                        NIYANTHA · CC BY 2.0)
    F k=5  line 40      THE CHAIN strip again (same size as 2A): links 1-2 lit, HE MAKES THIS over link 2 on "cloth maker";
                        link 3's "?" is inked pink and breathes on "whoever sells it yarn", BOUGHT FROM OTHERS and a hank of
                        yarn over it; the pink arrow under the strip runs on into the "?" links on "kept going"; on
                        "backwards" the rani-pink arrow out RIGHT along the bolt, the station sinks back (Veil); then
                        scene.py's turn (U3's payoff stamped, the fold down to J4 and row 4's polyester).
Every number comes from ctx.F (facts.py: stage 1's FILM BLOCK + the stage-2 block). Facts land with Land (no roll);
swatches and paper figures are pictures. Nothing here is added after E(40) + 0.4; scene.py adds the turn.
"""
import kit
from kit import Txt
from engine import Item, Print, paint, ramp
import skia

from items import (ACCENT, ACCENT_DEEP, DIMTXT, INK, MUTE, Arrow, BrassClip, ChainStrip, FoldSlip, LitTxt, PaperCrowd,
                   Pins, Ring, Rule, SpeechPage, Swatch, SwatchPile, Veil, draw_hank, wrap_words)

CHALK_INK = (74, 66, 76)          # dark tailor's chalk on the light shirting


class _Hank(Item):
    """a hank of yarn lying on the shirting (3F), drops in at t_in"""
    z = 24

    def __init__(self, x, y, s, t_in):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.s = x, y, s

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 700 * self.s, self.y - 300 * self.s, 1400 * self.s, 600 * self.s)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.saveLayerAlpha(None, int(255 * a))
        draw_hank(c, self.x, self.y, self.s, rot=4)
        c.restore()


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note = ctx.add, ctx.frame, ctx.head, ctx.note
    board = ctx.board

    def Land(*a, **k):
        return add(ctx.Land(*a, **k))
    SW, SH = ctx.SW, ctx.SH
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731

    def tag(text, x, y, t, size=96, rgb=ACCENT):
        """a rani-pink tag (TOP-LEFT at x, y), light type"""
        tg = kit.Tag(text, 0, 0, size, t, rgb=rgb, text_rgb=(252, 246, 248))
        tg.x = x + tg.width(res) / 2
        tg.y = y
        return add(tg)

    def page_lines(sentences, size, width):
        lines, starts = [], []
        for s_ in sentences:
            starts.append(len(lines))
            lines += wrap_words(res, s_, size, width, "book")
        return lines, starts

    def underline(page, lines_, word, t, size):
        """a pink chalk stroke under `word` (a word or a phrase, which may wrap over lines) on the page, drawn on at t"""
        import math as _m
        full = " ".join(lines_)
        k0 = full.find(word)
        if k0 < 0:
            raise ValueError(word)
        k1, pos, out = k0 + len(word), 0, []
        for i_, s_ in enumerate(lines_):
            a0, a1 = max(k0, pos), min(k1, pos + len(s_))
            if a0 < a1:
                sx_, sy_ = page.line_xy(i_)
                a_ = _m.radians(page.rot)
                x_a = kit.text_width(res, s_[:a0 - pos], size, "book", 0.0)
                x_b = kit.text_width(res, s_[:a1 - pos], size, "book", 0.0)
                yo = size * 0.30
                p0 = (sx_ + x_a * _m.cos(a_) - yo * _m.sin(a_), sy_ + x_a * _m.sin(a_) + yo * _m.cos(a_))
                p1 = (sx_ + x_b * _m.cos(a_) - yo * _m.sin(a_), sy_ + x_b * _m.sin(a_) + yo * _m.cos(a_))
                out.append(add(Rule(p0, p1, t + 0.2 * len(out), dur=0.3, width=14, rgb=ACCENT, chalk=True, z=40)))
            pos += len(s_) + 1
        return out

    def photo(key, x, y, w, aspect, t_in, rot=0.0):
        h = w / aspect
        add(Print(key, x, y, w, rot=rot, t_in=t_in, border=0.035, pin=False, sfx=False))
        add(BrassClip(x, y - h / 2 - w * 0.035, t_in, s=1.0, rot=rot))
        return h

    def spread(n, t_a, t_b):
        return [t_a + (t_b - t_a) * j / max(1, n - 1) for j in range(n)]

    # ================================================================ A  the first issue, in his words: lines 30-31
    ax, ay = ctx.st(3, 0)
    t_lay = L(30) - 0.6
    t_offer, t_282 = W(30, "first public offering"), W(30, "two point eight two")
    t_58, t_inv = W(30, "fifty-eight thousand"), W(30, "investors")
    t_under, t_500, t_avg = W(31, "under"), W(31, "five hundred"), W(31, "average")
    pw, ph_ = 1560, 1240
    psize = 70
    lines = wrap_words(res, F.Q_IPO, psize, pw * 0.82, "book")
    i282 = next(i for i, s_ in enumerate(lines) if "2.82" in s_)
    i58 = next(i for i, s_ in enumerate(lines) if "58,000" in s_)
    hi = [(j, t) for j, t in zip(range(i282), spread(i282, t_offer - 0.3, t_282 - 0.6))]
    hi += [(j, t_282 - 0.15) for j in range(i282, i58)] + [(j, t_58 - 0.15) for j in range(i58, len(lines))]
    pg = add(SpeechPage(ax - 930, ay - 120, pw, ph_, t_lay, lines, size=psize, header=F.EGM_HEAD_S,
                        footer=F.RECREATION_S, hi=hi, at=2, rows=9, rot=-0.6, hsize=72, sfx=True))
    add(Pins(ax - 930, ay - 120 - ph_ / 2, pw, t_lay, rot=-0.6, rgb=(236, 232, 224)))
    rx = ax + 60
    head("THE FIRST ISSUE · 1977", rx, ay - 650, t_lay, size=100, align="left")
    Land(rx - 8, ay - 330, 360, 2.82, t_282 - 0.05, fmt=lambda v: F.IPO_RAISED_S.split(" ")[0], align="left",
         font="display", track=0.0, rgb=ACCENT_DEEP, spin_from=t_lay)
    w282 = tw(F.IPO_RAISED_S.split(" ")[0], 360, "display", 0.0)
    add(LitTxt("CRORE", rx + w282 + 50, ay - 335, 140, t_lay, t_282, align="left", track=0.06))
    Land(rx - 6, ay + 20, 300, 58000, t_58 - 0.05, fmt=lambda v: F.IPO_INVESTORS_S, align="left", font="display",
         track=0.0, spin_from=t_lay)
    w58 = tw(F.IPO_INVESTORS_S, 300, "display", 0.0)
    add(LitTxt(F.INVESTORS_S, rx + w58 + 50, ay + 15, 140, t_lay, t_inv - 0.05, align="left", track=0.06))
    # the sum, chalked on the shirting, then the average
    add(Txt(F.CHALK_SUM_S[0], rx, ay + 270, 120, t_under - 0.4, rgb=CHALK_INK, align="left", track=0.0, font="hand",
            type_on=0.5))                                               # chalked once both figures have been said
    add(Rule((rx, ay + 310), (rx + tw(F.CHALK_SUM_S[0], 120, "hand", 0.0), ay + 310), t_under - 0.1, dur=0.35, width=10,
             rgb=CHALK_INK, chalk=True))
    Land(rx - 4, ay + 500, 190, 486, t_500 - 0.05, fmt=lambda v: F.AVG_EACH_S, align="left", rgb=ACCENT_DEEP,
         spin_from=t_lay, track=0.03)
    add(LitTxt(F.AVG_NOTE_S, rx, ay + 615, 90, t_lay, t_avg - 0.05, rgb=MUTE, align="left", track=0.05))
    frame(L(30) + 0.5, ax - 5, ay + 4, SW, SH, zoom=0.89, rot=0.03, strength=0.24, radius=3200, light=(ax - 900, ay - 200))
    frame(t_282 + 0.25, ax - 2, ay + 2, SW, SH, zoom=0.895, rot=0.01, strength=0.25, radius=3200, light=(ax + 600, ay - 300))
    frame(t_58 + 0.3, ax + 1, ay, SW, SH, zoom=0.90, rot=-0.01, strength=0.25, radius=3200, light=(ax + 700, ay))
    frame(t_500 + 0.3, ax + 4, ay - 1, SW, SH, zoom=0.905, rot=-0.02, strength=0.26, radius=3200, light=(ax + 700, ay + 350))
    frame(E(31) - 0.15, ax + 6, ay - 2, SW, SH, zoom=0.91, rot=-0.03, strength=0.26, radius=3200, light=(ax + 700, ay + 350))

    # ================================================================ B  7×, aged 44, ₹10 crore; the equity cult: 32-34
    bx, by = ctx.st(3, 1)
    t_lay = L(32) - 0.6
    t_over, t_seven, t_44 = W(32, "oversubscribed"), W(32, "seven"), W(32, "forty-four")
    t_val, t_10 = W(33, "valued"), W(33, "ten crore")
    t_hist, t_cult = W(34, "history"), W(34, "equity cult")
    lx = bx - 1780
    Land(lx, by - 600, 150, 7, t_seven - 0.05, fmt=lambda v: F.OVERSUB_S, align="left", spin_from=t_lay, track=0.04)
    add(LitTxt(F.OVERSUB_UNIT_S, lx, by - 480, 92, t_lay, t_over, rgb=ACCENT_DEEP, align="left", track=0.05))
    s_, p_ = 186, 212
    add(Swatch(lx + 105, by - 270, s_, t_lay, rgb=ACCENT, rot=-3))
    add(SwatchPile(lx + 440, by - 270, F.OVERSUB_N, F.OVERSUB_N, s_, p_, t_lay, t_seven - 0.1, t_seven + 0.55, seed=5))
    add(LitTxt(F.OVERSUB_LABELS[0], lx + 105, by - 85, 88, t_lay, t_over, align="center", track=0.06))
    Land(lx + 347, by - 85, 96, 7, t_seven + 0.1, fmt=lambda v: F.OVERSUB_LABELS[1], align="left", spin_from=t_lay,
         track=0.05)
    note(F.OVERSUB_NOTE_S, lx, by + 30, t_lay, size=84, align="left")
    note(F.OVERSUB_SRC_S, lx, by + 125, t_lay, size=84, align="left")
    add(LitTxt(F.AGE_LABEL_S, lx, by + 300, 96, t_lay, t_44 - 0.05, align="left", track=0.06))
    Land(lx - 8, by + 620, 330, 44, t_44 - 0.05, fmt=lambda v: F.AGE_IPO_S2[1], align="left", font="display", track=0.0,
         spin_from=t_lay)
    vx = bx - 880
    add(LitTxt(F.MCAP_1977_LABEL, vx, by + 300, 100, t_lay, t_val - 0.05, align="left", track=0.06))
    Land(vx - 6, by + 575, 230, 10, t_10 - 0.05, fmt=lambda v: F.MCAP_1977_S, align="left", font="display", track=0.0,
         spin_from=t_lay)
    note(F.MCAP_1977_SRC, vx, by + 690, t_lay, size=84, align="left")
    hw_, hh_ = 1340, 1040
    hsz = 96
    hlines = wrap_words(res, F.Q_EQUITY_CULT_RIL, hsz, hw_ * 0.82, "book")
    hhi = [(j, t) for j, t in zip(range(len(hlines)), spread(len(hlines), t_cult - 0.35, t_cult + 0.25))]
    hpg = add(SpeechPage(bx + 1060, by - 200, hw_, hh_, t_lay, hlines, size=hsz, header=F.HIST_HEAD_S,
                         footer=F.HIST_FOOT_S, hi=hhi, at=1, rows=5, rot=0.8, hsize=72, sfx=True))
    add(Pins(bx + 1060, by - 200 - hh_ / 2, hw_, t_lay, rot=0.8, rgb=(236, 232, 224)))
    underline(hpg, hlines, "equity cult", t_cult + 0.15, hsz)
    tag(F.HIST_TAG_S, bx + 400, by + 420, t_hist - 0.05, size=100)
    frame(L(32) + 0.5, bx - 5, by + 4, SW, SH, zoom=0.89, rot=0.03, strength=0.24, radius=3200, light=(bx - 1000, by - 300))
    frame(t_seven + 0.3, bx - 2, by + 2, SW, SH, zoom=0.895, rot=0.01, strength=0.25, radius=3200, light=(bx - 900, by - 250))
    frame(t_44 + 0.25, bx, by + 1, SW, SH, zoom=0.90, rot=-0.01, strength=0.25, radius=3200, light=(bx - 1200, by + 400))
    frame(t_10 + 0.25, bx + 2, by, SW, SH, zoom=0.90, rot=-0.02, strength=0.25, radius=3200, light=(bx - 700, by + 450))
    frame(t_cult + 0.1, bx + 4, by - 1, SW, SH, zoom=0.905, rot=-0.03, strength=0.25, radius=3200, light=(bx + 1000, by - 100))
    frame(E(34) - 0.15, bx + 6, by - 2, SW, SH, zoom=0.91, rot=-0.04, strength=0.25, radius=3200, light=(bx + 1000, by))

    # ================================================================ C  debentures; the conversions on one scale: 35-37
    cx, cy = ctx.st(3, 2)
    t_lay = L(35) - 0.6
    t_conv, t_deb, t_loans, t_turn = W(35, "convertible"), W(35, "debentures"), W(35, "loans"), W(35, "turn into")
    t_recs, t_conv2, t_nine, t_80s = W(36, "share records"), W(36, "conversions"), W(36, "nine crore"), W(36, "eighties")
    t_16, t_may = W(37, "sixteen"), W(37, "May")
    add(LitTxt(F.DEB_HEAD_S, cx - 1780, cy - 650, 130, t_lay, t_conv - 0.05, align="left", track=0.04))
    add(LitTxt(F.DEB_DEF_S, cx - 1780, cy - 535, 100, t_lay, t_loans - 0.05, align="left", track=0.04))
    add(FoldSlip(cx - 1080, cy - 300, 1300, 340, t_lay, F.DEB_SLIP_S[0], F.DEB_SLIP_S[1], t_turn - 0.05,
                 lit_a=t_loans - 0.05, size=104, swatches=3))
    note(F.DEB_SLIP_NOTE, cx - 1780, cy - 30, t_lay, size=84, align="left")
    # the result (top right), right-aligned
    add(LitTxt(F.UNIT_SHARES, cx + 1780, cy - 650, 110, t_lay, L(36) + 0.1, rgb=ACCENT_DEEP, align="right", track=0.05))
    Land(cx + 1790, cy - 250, 420, 16, t_16 - 0.05, fmt=lambda v: F.DEB_MULT_BIG, align="right", font="display",
         track=0.0, rgb=ACCENT_DEEP, spin_from=t_lay)
    add(LitTxt(F.DEB_MULT_NOTE, cx + 1780, cy - 115, 92, t_lay, t_16 + 0.15, align="right", track=0.05))
    note(F.DEB_SRC_S, cx + 1780, cy - 15, t_lay, size=84, align="right")
    # the piles, one swatch size and pitch for both
    s_, p_ = 80, 96
    x0 = cx - 650
    add(LitTxt(F.SH_1977_LABEL + " · " + F.SH_1977_S, cx - 1780, cy + 190, 92, t_lay, L(36) + 0.2, align="left",
               track=0.04))
    add(SwatchPile(x0, cy + 160, F.SW_SH_1977, 6, s_, p_, t_lay, L(36) + 0.1, L(36) + 0.6, seed=11))
    add(LitTxt(F.SH_1977_SW, x0 + 6 * p_ + 10, cy + 190, 92, t_lay, L(36) + 0.6, rgb=MUTE, align="left", track=0.04))
    add(LitTxt(F.SH_DEB_LABEL, cx - 1780, cy + 360, 92, t_lay, t_conv2 - 0.05, align="left", track=0.04))
    Land(cx - 1786, cy + 480, 104, 94408145, t_nine - 0.05, fmt=lambda v: F.SH_DEB_S, align="left", spin_from=t_lay,
         track=0.04)
    Land(cx - 1784, cy + 590, 92, 94, t_nine + 0.05, fmt=lambda v: F.SH_DEB_SW, align="left", spin_from=t_lay,
         track=0.04, rgb=MUTE)
    add(SwatchPile(x0, cy + 330, F.SW_SH_DEB, 24, s_, p_, t_lay, t_conv2, t_nine - 0.05, seed=23))
    add(Ring(x0 + 2.5 * p_, cy + 160, 320, t_may - 0.05, width=14, dur=0.4, ry=95))
    frame(L(35) + 0.5, cx - 5, cy + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(cx - 900, cy - 300))
    frame(t_turn + 0.3, cx - 2, cy + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(cx - 900, cy - 250))
    frame(t_conv2 + 0.2, cx, cy + 1, SW, SH, zoom=0.90, rot=0.01, strength=0.25, radius=3300, light=(cx + 200, cy + 350))
    frame(t_nine + 0.3, cx + 2, cy, SW, SH, zoom=0.90, rot=0.02, strength=0.25, radius=3300, light=(cx + 200, cy + 300))
    frame(t_16 + 0.3, cx + 4, cy - 1, SW, SH, zoom=0.905, rot=0.03, strength=0.25, radius=3300, light=(cx + 900, cy - 100))
    frame(E(37) - 0.15, cx + 6, cy - 2, SW, SH, zoom=0.91, rot=0.04, strength=0.25, radius=3300, light=(cx + 500, cy))

    # ================================================================ D  the open-ground meetings (numberless): line 38
    dx, dy = ctx.st(3, 3)
    t_lay = L(38) - 0.6
    t_big, t_open, t_thou = W(38, "so big"), W(38, "open grounds"), W(38, "thousands")
    head(F.AGM_HEAD_S, dx - 1780, dy - 650, t_lay, size=110, align="left")
    note(F.AGM_PIC_NOTE, dx + 1780, dy - 650, t_lay, size=84, align="right")
    add(PaperCrowd(dx, dy - 120, 1680, 440, t_lay, t_open - 0.15, t_thou + 0.5, s=104, seed=7, power=0.9, pre=0.14))
    add(LitTxt(F.AGM_DIFFER_S, dx - 1780, dy + 440, 96, t_lay, t_thou, align="left", track=0.05))
    note(F.AGM_S2[0], dx - 1780, dy + 550, t_lay, size=84, align="left")
    note(F.AGM_S2[1], dx - 1780, dy + 650, t_lay, size=84, align="left")
    frame(L(38) + 0.5, dx - 5, dy + 4, SW, SH, zoom=0.89, rot=0.03, strength=0.22, radius=3400, light=(dx, dy - 100))
    frame(t_open + 0.3, dx - 2, dy + 2, SW, SH, zoom=0.895, rot=0.01, strength=0.22, radius=3400, light=(dx, dy - 100))
    frame(E(38) - 0.15, dx + 3, dy, SW, SH, zoom=0.905, rot=-0.01, strength=0.22, radius=3400, light=(dx, dy + 100))

    # ================================================================ E  trust and wealth: the Civic page + P03: line 39
    ex, ey = ctx.st(3, 4)
    t_lay = L(39) - 0.6
    t_stock, t_phil, t_win, t_trust, t_wealth = (W(39, "stock exchange"), W(39, "philosophy"), W(39, "win"),
                                                 W(39, "trust"), W(39, "share wealth"))
    pw, ph_ = 1560, 1180
    psize = 74
    plines, pst = page_lines(F.Q_TRUST_LINES, psize, pw * 0.82)
    n1 = pst[1]
    phi = [(j, t) for j, t in zip(range(n1), spread(n1, t_phil - 0.45, t_phil + 0.2))]
    phi += [(j, t) for j, t in zip(range(n1, len(plines)), spread(len(plines) - n1, t_win - 0.15, t_wealth - 0.2))]
    cpage = add(SpeechPage(ex - 920, ey - 140, pw, ph_, t_lay, plines, size=psize, header=F.CIVIC_HEAD_S,
                           footer=F.RECREATION_S, hi=phi, at=2, rows=9, rot=-0.7, hsize=72, sfx=True))
    add(Pins(ex - 920, ey - 140 - ph_ / 2, pw, t_lay, rot=-0.7, rgb=(236, 232, 224)))
    underline(cpage, plines, "trust", t_trust + 0.05, psize)
    phw = 1420
    photo("P03", ex + 1000, ey - 200, phw, 1024 / 768, t_lay, rot=1.0)
    add(LitTxt(F.DALAL_PHOTO_S, ex + 290, ey + 520, 120, t_lay, t_stock - 0.05, align="left", track=0.05))
    note(F.P03_CREDIT_S, ex + 290, ey + 630, t_lay, size=84, align="left")
    frame(L(39) + 0.5, ex - 5, ey + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(ex + 900, ey - 100))
    frame(t_phil + 0.2, ex - 2, ey + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(ex - 900, ey - 200))
    frame(E(39) - 0.15, ex + 3, ey, SW, SH, zoom=0.905, rot=0.02, strength=0.25, radius=3200, light=(ex - 900, ey))

    # ================================================================ F  the chain again: link 3 still bought in: 40
    fx, fy = ctx.st(3, 5)
    t_lay = L(40) - 0.6
    t_cloth, t_who, t_yarn = W(40, "cloth maker"), W(40, "whoever"), W(40, "yarn")
    t_kept, t_back = W(40, "kept going"), W(40, "backwards")
    head(F.CHAIN_HEAD_S, fx - 1780, fy - 650, t_lay, size=100, align="left")
    sy = fy + 120
    chain = add(ChainStrip(fx, sy, F.CHAIN_W, t_lay, F.CHAIN_S2, reveal=[t_lay, t_lay, None, None, None],
                           lit=[t_lay, t_lay, None, None, None], q_lit=[None, None, t_who - 0.05, None, None],
                           h=F.CHAIN_H, gap=F.CHAIN_GAP))
    tag(F.CHAIN_HIM_S, chain.cx(1) - 310, fy - 285, t_cloth - 0.05, size=86)
    add(LitTxt(F.CHAIN_BOUGHT_S, chain.cx(2) + 130, fy - 190, 96, t_lay, t_who - 0.05, rgb=ACCENT_DEEP, align="center",
               track=0.05))
    add(_Hank(chain.cx(2) + 130, fy - 420, 0.55, t_yarn - 0.05))
    ya = sy + F.CHAIN_H / 2 + 75
    add(Arrow((chain.cx(2) - 200, ya), (chain.cx(4) + 200, ya), t_kept - 0.1, dur=0.6, width=18, head=70, rgb=ACCENT))
    add(LitTxt(F.CHAIN_NEXT_S, chain.cx(2) - 200, ya + 120, 100, t_lay, t_kept, rgb=ACCENT_DEEP, align="left", track=0.06))
    add(Arrow((fx + 1450, fy + 700), (fx + 2500, fy + 700), t_back - 0.05, dur=0.5, width=20, head=80, rgb=ACCENT))
    add(Veil(board, fx - 1900, fy - 900, fx + 1900, fy + 900, E(40) + 0.05, strength=0.30))
    frame(L(40) + 0.5, fx - 4, fy + 4, SW, SH, zoom=0.89, rot=0.03, strength=0.24, radius=3300, light=(fx - 700, fy))
    frame(t_who + 0.3, fx, fy + 2, SW, SH, zoom=0.90, rot=0.01, strength=0.25, radius=3300, light=(fx, fy - 100))
    frame(E(40) - 0.15, fx + 6, fy - 2, SW, SH, zoom=0.905, rot=-0.02, strength=0.25, radius=3300, light=(fx + 700, fy))
