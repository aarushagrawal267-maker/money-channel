"""Chapter 1  I · THE DESK  (lines 1-18: the hook, then the late 1950s to 1966).  Row 1 (the top row, y = 0: the bolt is
loose cotton YARN here), travelled LEFT -> RIGHT: stations 1A..1F at x = 0, 5400 ... 27,000; 1B is the SWATCH FIELD on
the bare counter above the bolt (the board draws it; this chapter lays it out with board.sw_lit).

Stations (ctx.st(1, k), k = 0..5 in visiting order):
    A k=0  lines 1-3    FRAME 0, the hook: the nail-art portrait (P01, an ARTWORK: NAIL ART: WAJID KHAN · CC0) pinned
                        to the yarn; his Civic Address page (RECREATION, 16 Dec 2000: "I started my business career in
                        Mumbai with a table and a chair. At Rs.150/- per month. My address was care of a telephone
                        number.") highlighted as the voice reads it; right, THE DESK · ₹150 A MONTH (rani pink) against
                        THE COMPANY, IN ONE YEAR · ₹11,75,919 CRORE (FY2025-26, Reliance 24 Apr 2026, ≈ $124.0 BILLION,
                        Reliance's conversion), all on screen at t = 0; the revenue is chalk-ringed on "twelve lakh"
    B k=1  lines 4-5    THE SWATCH FIELD above the bolt (true scale, nominal): the camera drops close to one swatch on the
                        counter: 1977 · ≈ ₹70 CRORE · ONE SWATCH = ₹70 CRORE OF SALES (ALL OF 1977), the rani-pink swatch
                        lands on "swatch"; on "same scale" the camera pulls back while the field is laid row by row to
                        16,799 swatches: FY2025-26 · 16,799 SWATCHES lands on "sixteen thousand", = ₹11,75,919 CRORE ÷
                        ₹70 CRORE (COMPUTED), NOT ADJUSTED FOR INFLATION · RUPEES OF EACH YEAR; the 1977 swatch ringed
    C k=2  lines 6-9    IN THIS FILM: six small thaan tickets (I THE DESK ... VI WHAT TO COPY) laid out pale, lit as the
                        voice names them; right, HOW? (from ₹150 a month to ₹11,75,919 crore a year) and the OPEN LOOP:
                        a dashed swatch slot with "?" for THE ONE RAW MATERIAL · ANSWERED IN CHAPTER IV (IV pays it off:
                        crude oil, his own words of 24 Jun 1999)
    D k=3  lines 10-12  a SCHEMATIC MAP chalked on the yarn (the Arabian Sea): CHORWAD (BORN 28 DEC 1932), the route to
                        ADEN (AT 17 · A. BESSE & CO., DISTRIBUTOR OF SHELL PRODUCTS), back to MUMBAI (1957 OR 1958 ·
                        ACCOUNTS DIFFER · BHULESHWAR, JAIHIND ESTATE), each on its word
    E k=4  lines 13-16  his trading house in plain type (RELIANCE / COMMERCIAL CORPORATION) on a paper slip; TRADED:
                        YARN (a hank) · SPICES; the Civic Address page again (RECREATION) with the Bhat Bazar and Tamba
                        Kantha sentences highlighted as read; BHAT BAZAR (COMMODITIES) / TAMBA KANTHA (YARN) lit
    F k=5  lines 17-18  the turn: three chits MAKER -> TRADER -> BUYER with the goods' arrows; A CUT (a thin pink sliver)
                        on "cut"; on "become the maker" the TRADER chit slides onto MAKER and is ringed; NEXT: 1966; the
                        rani-pink arrow out right along the bolt, into the turn (U1 -> the fold -> J2)
Every number comes from ctx.F (facts.py). Facts land with Land (no roll) or are static; the swatches are pictures of
the unit. Nothing here may be added after E(18) + 0.4; scene.py adds the turn (U1, J2).
"""
import kit
from kit import Txt
from engine import Print

from items import (ACCENT, ACCENT_DEEP, ACCENT_LT, CREAM, DIMTXT, INK, MUTE, SW_P, SW_S, SW_X0, SW_YB, Arrow, Chit,
                   ChalkMap, LitTxt, Loop, Ping, Pins, Ring, Rule, SpeechPage, Swatch, Ticket, Veil, draw_hank,
                   wrap_words)
from engine import Item, clamp, ease_in_out, paint, ramp
import skia


class _Hank(Item):
    """a hank of yarn drawn on the slip (1E), lit at lit_t"""
    z = 24

    def __init__(self, x, y, s, t_in, lit_t):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.s, self.lit_t = x, y, s, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 700 * self.s, self.y - 300 * self.s, 1400 * self.s, 600 * self.s)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3)
        c.saveLayerAlpha(None, int(255 * a * (0.45 + 0.55 * v)))
        draw_hank(c, self.x, self.y, self.s, rot=-3)
        c.restore()


class _Sack(Item):
    """a small jute sack of spices (plain shapes, no lettering), lit at lit_t"""
    z = 24

    def __init__(self, x, y, s, t_in, lit_t):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.s, self.lit_t = x, y, s, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 400 * self.s, self.y - 400 * self.s, 800 * self.s, 800 * self.s)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3)
        c.saveLayerAlpha(None, int(255 * a * (0.45 + 0.55 * v)))
        c.save(); c.translate(self.x, self.y); c.scale(self.s, self.s)
        p = skia.Path(); p.moveTo(-230, -120); p.cubicTo(-300, 120, -260, 260, 0, 270); p.cubicTo(260, 260, 300, 120, 230, -120)
        p.close()
        q = skia.Path(p); q.offset(20, 26); c.drawPath(q, paint((0, 0, 0), 0.4, blur=16))
        c.drawPath(p, paint((176, 142, 92), 1.0))
        for k in range(-5, 6):
            c.drawLine(k * 40, -100, k * 46, 250, paint((140, 108, 64), 0.5, stroke=6))
        c.drawOval(skia.Rect.MakeXYWH(-230, -190, 460, 150), paint((150, 116, 70), 1.0))
        c.drawOval(skia.Rect.MakeXYWH(-190, -175, 380, 110), paint((196, 92, 40), 1.0))       # the spice at the mouth
        for k in range(26):
            px, py = -150 + 300 * ((k * 0.381) % 1.0), -150 + 70 * ((k * 0.617) % 1.0)
            c.drawCircle(px, py, 12, paint((226, 150, 40) if k % 3 else (150, 40, 30), 0.9))
        c.restore()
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

    def photo(key, x, y, w, aspect, t_in, rot=0.0):
        h = w / aspect
        add(Print(key, x, y, w, rot=rot, t_in=t_in, border=0.035, pin=False, sfx=False))
        add(Pins(x, y - h / 2 - w * 0.035, w, t_in, rot=rot))
        return h

    def tag(text, x, y, t, size=96, rgb=ACCENT):
        """a rani-pink tag (TOP-LEFT at x, y), light type"""
        tg = kit.Tag(text, 0, 0, size, t, rgb=rgb, text_rgb=(252, 246, 248))
        tg.x = x + tg.width(res) / 2
        tg.y = y
        return add(tg)

    def underline(page, lines_, word, t, size):
        """a pink chalk stroke under `word` on the page (found in its set lines), drawn on at t"""
        import math as _m
        for i_, s_ in enumerate(lines_):
            k_ = s_.find(word)
            if k_ < 0:
                continue
            sx_, sy_ = page.line_xy(i_)
            a_ = _m.radians(page.rot)
            x_a = kit.text_width(res, s_[:k_], size, "book", 0.0)
            x_b = x_a + kit.text_width(res, word, size, "book", 0.0)
            yo = size * 0.30
            p0 = (sx_ + x_a * _m.cos(a_) - yo * _m.sin(a_), sy_ + x_a * _m.sin(a_) + yo * _m.cos(a_))
            p1 = (sx_ + x_b * _m.cos(a_) - yo * _m.sin(a_), sy_ + x_b * _m.sin(a_) + yo * _m.cos(a_))
            return add(Rule(p0, p1, t, dur=0.35, width=14, rgb=ACCENT, chalk=True, z=40))
        raise ValueError(word)

    def page_lines(sentences, size, width):
        """wrap each sentence on its own lines: returns (lines, first line index of each sentence)"""
        lines, starts = [], []
        for s_ in sentences:
            starts.append(len(lines))
            lines += wrap_words(res, s_, size, width, "book")
        return lines, starts

    # ================================================================ A  the hook (frame 0): lines 1-3
    ax, ay = ctx.st(1, 0)
    t_table, t_150, t_care = W(1, "table"), W(1, "hundred and fifty"), W(2, "care of")
    t_rev, t_usd = W(3, "twelve lakh"), W(3, "hundred and twenty-four")
    # left: the nail-art portrait (an ARTWORK), pinned to the yarn
    ph = photo("P01", ax - 1330, ay - 70, 900, 593 / 789, -1.0, rot=-1.2)
    note("NAIL ART: WAJID KHAN · CC0", ax - 1330, ay + 640, -1.0, size=84, align="center", rgb=MUTE)
    # middle: his Civic Address page (RECREATION), the desk sentences highlighted as he is quoted
    pw, phh = 1060, 1420
    psize = 70
    lines, starts = page_lines(F.Q_DESK_LINES, psize, pw * 0.82)
    hi = [(starts[0] + j, t_table - 0.35 + 0.30 * j) for j in range(starts[1] - starts[0])]
    hi += [(starts[1] + j, t_150 - 0.2) for j in range(starts[2] - starts[1])]
    hi += [(starts[2] + j, t_care - 0.35 + 0.35 * j) for j in range(len(lines) - starts[2])]
    add(SpeechPage(ax - 240, ay - 10, pw, phh, -1.0, lines, size=psize, header="CIVIC ADDRESS · 16 DEC 2000",
                   footer=F.RECREATION_S, hi=hi, at=3, rows=14, rot=0.8, hsize=72, sfx=False))
    add(Pins(ax - 240, ay - 10 - phh / 2, pw, -1.0, rot=0.8, rgb=(236, 232, 224)))
    # right: the desk against the company
    rx = ax + 480
    head("THE DESK · MUMBAI, LATE 1950s", rx, ay - 640, -1.0, size=104, align="left")
    add(Txt(F.DESK_S, rx - 10, ay - 200, 440, -1.0, rgb=ACCENT_DEEP, align="left", track=0.0, font="display"))
    w150 = tw(F.DESK_S, 440, "display", 0.0)
    add(Txt("A MONTH", rx + w150 + 50, ay - 205, 140, -1.0, rgb=INK, align="left", track=0.05))
    add(Ring(rx + w150 / 2 - 10, ay - 320, w150 / 2 + 100, t_150 - 0.05, width=16, dur=0.4, ry=220))
    add(Rule((rx, ay - 30), (ax + 1780, ay - 30), -1.0, dur=0.01, width=6, rgb=(170, 158, 138)))
    head("THE COMPANY · ONE YEAR (FY2025-26)", rx, ay + 110, -1.0, size=96, align="left", max_w=1280)
    add(Txt("₹" + F.REV_S, rx - 6, ay + 420, 280, -1.0, rgb=INK, align="left", track=0.0, font="display", max_w=1320))
    wrev = min(tw("₹" + F.REV_S, 280, "display", 0.0), 1320)
    add(Txt("CRORE", rx, ay + 560, 130, -1.0, rgb=INK, align="left", track=0.08))
    add(LitTxt("≈ $124.0 BILLION", rx + tw("CRORE", 130, "cond", 0.08) + 60, ay + 558, 112, -1.0, t_usd, align="left",
               rgb=MUTE, dim_rgb=DIMTXT, track=0.04))
    note("GROSS REVENUE · RELIANCE, 24 APR 2026", rx, ay + 670, -1.0, size=94, align="left", max_w=1280)
    add(Ring(rx + wrev / 2, ay + 330, wrev / 2 + 120, t_rev - 0.05, width=16, dur=0.45, ry=210))
    # camera: frame 0 a little wide (the bolt, the counter above and below, the telephone), easing in; the light walks
    frame(0.0, ax + 20, ay + 40, SW, SH, zoom=0.83, rot=-0.10, strength=0.12, radius=4400)
    frame(1.6, ax + 14, ay + 30, SW, SH, zoom=0.85, rot=-0.07, strength=0.16, radius=3900, light=(ax - 500, ay))
    frame(t_table + 0.3, ax + 8, ay + 12, SW, SH, zoom=0.86, rot=-0.03, strength=0.20, radius=3500, light=(ax - 100, ay - 200))
    frame(t_150 + 0.3, ax + 4, ay + 6, SW, SH, zoom=0.88, rot=0.0, strength=0.22, radius=3400, light=(ax + 700, ay - 300))
    frame(t_care + 0.2, ax + 2, ay + 4, SW, SH, zoom=0.89, rot=0.02, strength=0.22, radius=3400, light=(ax - 200, ay + 300))
    frame(t_rev + 0.25, ax, ay + 2, SW, SH, zoom=0.895, rot=0.04, strength=0.24, radius=3300, light=(ax + 900, ay + 350))
    frame(E(3) - 0.1, ax - 4, ay, SW, SH, zoom=0.90, rot=0.05, strength=0.24, radius=3300, light=(ax + 900, ay + 350))

    # ================================================================ B  the swatch field (true scale): lines 4-5
    x0, y0 = SW_X0, SW_YB                                    # the field's first swatch (bottom-left): 1977
    t_70, t_sw = W(4, "seventy crore"), W(4, "swatch")
    t_scale, t_16 = W(5, "same scale"), W(5, "sixteen thousand")
    n_all = F.SW_FY26_N

    def sw_lit(t, _a=t_sw, _b=t_scale + 0.15, _c=t_16 - 0.05, _n=n_all):
        if t < _a:
            return 0
        if t < _b:
            return 1
        u = ease_in_out(clamp((t - _b) / max(0.1, _c - _b)))
        return 1 + (_n - 1) * u
    board.sw_lit = sw_lit
    # close up: the one swatch and its labels on the counter strip under the field (cream on teak)
    lx = x0 + 120
    t_close = t_scale + 0.7                                  # the close-up labels leave as the camera pulls back
    add(LitTxt("1977 · ALL YEAR", lx, y0 + 170, 66, L(4) - 0.6, L(4) + 0.2, rgb=CREAM, dim_rgb=(150, 116, 88),
               align="left", track=0.06, t_out=t_close))
    add(Loop(x0 - 34, y0 - 34, x0 + 34, y0 + 34, L(4) - 0.6, radii=(6, 6, 6, 6), width=4, rgb=(214, 190, 160), dur=0.01,
             dash=(10, 7), chalk=False, t_out=t_sw + 0.25))
    Land(lx + tw("1977 · ALL YEAR", 66, "cond", 0.06) + 40, y0 + 172, 74, 70, t_70 - 0.05, fmt=lambda v: F.SALES_1977_S,
         align="left", rgb=ACCENT_LT, spin_from=t_70 - 1.2, track=0.02, spin_rgb=(170, 130, 100), t_out=t_close)
    add(LitTxt(F.UNIT_SALES, lx, y0 + 262, 52, t_70 - 1.2, t_sw, rgb=CREAM, dim_rgb=(150, 116, 88), align="left",
               track=0.05, t_out=t_close))
    add(Txt(F.SALES_1977_NOTE, lx, y0 + 330, 40, t_70 - 1.2, rgb=(196, 172, 140), align="left", track=0.05,
            t_out=t_close))
    add(Ring(x0, y0, 70, t_sw + 0.15, width=6, dur=0.35, rgb=ACCENT_LT, t_out=t_scale + 0.6))
    add(Ping(x0, y0, t_sw, r=60, sfx=False))
    # wide: what the latest year looks like on the same scale (labels right of the field, cream on teak)
    fx = x0 + 130 * SW_P + 420                              # right of the field
    fy_top = y0 - 129 * SW_P                                # the field's top row centre
    add(LitTxt("FY2025-26", fx, fy_top + 900, 520, t_scale - 0.2, t_scale + 0.6, rgb=CREAM, dim_rgb=(110, 80, 58),
               align="left", track=0.04))
    Land(fx, fy_top + 1850, 640, n_all, t_16 - 0.05, fmt=lambda v: F.ind(n_all), align="left", rgb=ACCENT_LT,
         spin_from=t_scale - 0.2, font="display", max_w=5200, spin_rgb=(170, 130, 100))
    add(LitTxt("SWATCHES", fx, fy_top + 2380, 400, t_scale - 0.2, t_16, rgb=CREAM, dim_rgb=(110, 80, 58), align="left",
               track=0.08))
    add(LitTxt("= " + F.REV_CR_S + " ÷ ₹70 CRORE · " + F.COMPUTED, fx, fy_top + 2920, 300, t_scale - 0.2, t_16 + 0.3,
               rgb=(222, 204, 176), dim_rgb=(110, 80, 58), align="left", track=0.04, max_w=5600))
    add(LitTxt("NOT ADJUSTED FOR INFLATION", fx, fy_top + 3420, 330, t_scale - 0.2, t_16 + 0.5, rgb=ACCENT_LT,
               dim_rgb=(110, 80, 58), align="left", track=0.05))
    add(LitTxt("RUPEES OF EACH YEAR", fx, fy_top + 3840, 330, t_scale - 0.2, t_16 + 0.5, rgb=ACCENT_LT,
               dim_rgb=(110, 80, 58), align="left", track=0.05))
    add(Txt("1977", x0 - 440, y0 - 1150, 820, t_scale + 0.3, rgb=ACCENT_LT, align="right", track=0.02, font="display"))
    add(Txt("ONE SWATCH", x0 - 440, y0 - 640, 340, t_scale + 0.3, rgb=CREAM, align="right", track=0.06))
    add(Txt("= ₹70 CRORE", x0 - 440, y0 - 250, 340, t_scale + 0.3, rgb=CREAM, align="right", track=0.06))
    add(Rule((x0 - 400, y0 - 380), (x0 - 70, y0 - 30), t_scale + 0.4, dur=0.3, width=30, rgb=ACCENT_LT))
    add(Ring(x0, y0, 330, t_16 + 0.15, width=40, dur=0.4, rgb=ACCENT_LT))
    # camera: down to the one swatch (close), then the long pull-back as the field is laid
    cz = 2.45
    frame(L(4) + 0.55, x0 + 520, y0 + 60, SW, SH, zoom=cz * 0.94, rot=0.0, strength=0.10, radius=1800, light=(x0 + 300, y0 + 150))
    frame(t_sw + 0.35, x0 + 540, y0 + 40, SW, SH, zoom=cz, rot=0.03, strength=0.12, radius=1700, light=(x0 + 200, y0 + 120))
    frame(E(4) + 0.25, x0 + 545, y0 + 36, SW, SH, zoom=cz * 1.01, rot=0.03, strength=0.12, radius=1700, light=(x0 + 200, y0 + 120))
    zf = 0.236
    bx_c, by_c = x0 + 130 * SW_P / 2 + 1750, y0 - 129 * SW_P / 2 - 350
    frame(t_scale + 0.45, x0 + 1800, y0 - 500, SW, SH, zoom=0.95, rot=0.0, strength=0.06, radius=9000, light=(x0 + 2000, y0 - 1500))
    frame(t_16 + 0.3, bx_c, by_c, SW, SH, zoom=zf, rot=0.0, strength=0.04, radius=30000, light=(bx_c, by_c))
    frame(E(5) + 0.45, bx_c + 30, by_c + 20, SW, SH, zoom=zf * 1.015, rot=0.0, strength=0.04, radius=30000, light=(bx_c, by_c))

    # ================================================================ C  the question, the promise and the open loop: 6-9
    cx, cy = ctx.st(1, 2)
    t_lay = L(6) - 0.8
    names = {1: W(6, "trader"), 2: W(7, "one idea"), 4: W(7, "one idea") + 0.25, 3: W(7, "small shareholders"),
             6: W(7, "honestly copy"), 5: W(8, "can't")}
    head("IN THIS FILM", cx - 1780, cy - 640, t_lay, size=104, align="left")
    for ch in range(1, 7):
        num, title, sub = F.CHAPTERS[ch]
        add(Ticket(cx - 940, cy - 450 + (ch - 1) * 232, 1700, 196, t_lay, names[ch], title, size=112, num=num,
                   sfx=ch > 1))
    ox = cx + 140
    head("FROM A DESK AT ₹150 A MONTH", ox, cy - 640, t_lay, size=96, align="left", max_w=1640)
    head("TO " + F.REV_CR_S + " IN A YEAR", ox, cy - 520, t_lay, size=96, align="left", max_w=1640)
    add(LitTxt("HOW?", ox - 10, cy - 130, 380, t_lay, W(6, "build") - 0.1, rgb=ACCENT_DEEP, align="left", font="display",
               track=0.0, dim_rgb=DIMTXT))
    # the open loop: a dashed swatch slot with a question mark
    t_rm, t_which = W(9, "raw material"), W(9, "Which one")
    sx, sy = ox + 230, cy + 360
    add(Loop(sx - 190, sy - 190, sx + 190, sy + 190, t_lay, radii=(30, 30, 30, 30), width=10, rgb=(150, 138, 120),
             dur=0.01, dash=(34, 22), chalk=False))
    Land(sx, sy + 120, 330, 0, t_which - 0.05, fmt=lambda v: "?", rgb=ACCENT_DEEP, font="display")
    add(Ping(sx, sy, t_rm + 0.05, r=220, sfx=False))
    add(LitTxt("OPEN QUESTION", ox + 520, sy - 130, 100, t_lay, t_rm - 0.1, rgb=ACCENT_DEEP, align="left", track=0.08))
    add(LitTxt("THE ONE RAW MATERIAL", ox + 520, sy + 10, 120, t_lay, t_rm, align="left", track=0.04, max_w=1160))
    add(LitTxt("ANSWERED IN CHAPTER IV", ox + 520, sy + 130, 92, t_lay, t_which + 0.1, rgb=MUTE, align="left",
               track=0.06))
    frame(L(6) + 0.45, cx - 6, cy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.24, radius=3200, light=(cx + 700, cy - 300))
    frame(W(7, "one idea") + 0.2, cx - 2, cy + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.25, radius=3200, light=(cx - 900, cy))
    frame(E(8) + 0.1, cx + 2, cy, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3200, light=(cx - 900, cy + 100))
    frame(t_rm + 0.2, cx + 5, cy - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.26, radius=3200, light=(cx + 800, cy + 350))
    frame(E(9) + 0.3, cx + 8, cy - 4, SW, SH, zoom=0.91, rot=0.04, strength=0.26, radius=3200, light=(cx + 800, cy + 350))

    # ================================================================ D  the start: Chorwad, Aden, Mumbai: lines 10-12
    dx, dy = ctx.st(1, 3)
    t_lay = L(10) - 0.6
    t_chor, t_teach = W(10, "Chorwad"), W(10, "school teacher")
    t_aden, t_dist = W(11, "Aden"), W(11, "distributor")
    t_mum, t_bhul = W(12, "Mumbai"), W(12, "Bhuleshwar")
    CHOR, ADEN, MUM = (21.03, 70.23), (12.78, 45.03), (18.95, 72.84)
    mp = add(ChalkMap(dx - 700, dy + 40, 2260, 1360, t_lay, lat=(9.0, 26.0), lon=(41.0, 77.5),
                      routes=[(CHOR, ADEN, t_aden - 0.1, 260), (ADEN, MUM, t_mum - 0.1, 300)],
                      dots=[(CHOR[0], CHOR[1], t_chor - 0.05, 40), (ADEN[0], ADEN[1], t_aden + 0.85, 40),
                            (MUM[0], MUM[1], t_mum + 0.85, 40)]))
    note("SCHEMATIC MAP", dx - 1780, dy - 640, t_lay, size=88, align="left", rgb=MUTE)
    sea_x, sea_y = mp.p(16.5, 61.0)
    add(Txt("ARABIAN SEA", sea_x, sea_y, 120, t_lay, rgb=(140, 128, 110), font="hand", align="center", track=0.06))
    pcx, pcy = mp.p(*CHOR)
    add(LitTxt("CHORWAD", pcx - 60, pcy - 80, 110, t_lay, t_chor, align="right", track=0.06))
    pax, pay = mp.p(*ADEN)
    add(LitTxt("ADEN", pax + 70, pay + 40, 110, t_lay, t_aden + 0.85, align="left", track=0.06))
    pmx, pmy = mp.p(*MUM)
    add(LitTxt("MUMBAI", pmx + 70, pmy + 40, 110, t_lay, t_mum + 0.85, align="left", track=0.06))
    rx = dx + 660
    add(LitTxt(F.BORN_S, rx, dy - 560, 120, t_lay, t_chor, align="left", track=0.04))
    add(LitTxt(F.CHORWAD_S, rx, dy - 440, 96, t_lay, t_chor + 0.1, align="left", track=0.05, rgb=MUTE))
    add(LitTxt(F.TEACHER_S, rx, dy - 330, 90, t_lay, t_teach, align="left", track=0.05, rgb=MUTE))
    add(LitTxt(F.ADEN_S, rx, dy - 110, 120, t_lay, t_aden + 0.2, align="left", track=0.04))
    add(LitTxt(F.ADEN_JOB_S[0], rx, dy + 10, 96, t_lay, t_dist, align="left", track=0.05, rgb=MUTE))
    add(LitTxt(F.ADEN_JOB_S[1], rx, dy + 115, 90, t_lay, t_dist + 0.1, align="left", track=0.05,
               rgb=MUTE))
    add(LitTxt("BACK TO MUMBAI", rx, dy + 330, 120, t_lay, t_mum + 0.2, align="left", track=0.04))
    add(LitTxt(F.RETURN_S, rx, dy + 450, 96, t_lay, t_mum + 0.3, align="left", track=0.05, rgb=ACCENT_DEEP, max_w=1110))
    add(LitTxt(F.BHULESHWAR_S, rx, dy + 560, 90, t_lay, t_bhul, align="left", track=0.05, rgb=MUTE, max_w=1110))
    frame(L(10) + 0.45, dx - 4, dy + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(dx - 300, dy - 200))
    frame(t_aden + 0.4, dx, dy + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(dx - 1000, dy + 300))
    frame(t_mum + 0.4, dx + 4, dy, SW, SH, zoom=0.90, rot=0.01, strength=0.25, radius=3200, light=(dx + 300, dy + 200))
    frame(E(12) - 0.15, dx + 7, dy - 2, SW, SH, zoom=0.905, rot=0.03, strength=0.25, radius=3200, light=(dx + 900, dy + 300))

    # ================================================================ E  the trading house and the markets: lines 13-16
    ex, ey = ctx.st(1, 4)
    t_lay = L(13) - 0.6
    t_rcc = W(13, "Reliance Commercial")
    t_yarn, t_spice = W(14, "yarn"), W(14, "spices")
    t_bhat, t_tamba, t_learnt = W(15, "Bhat Bazar"), W(16, "Tamba"), W(16, "there I learnt")
    # left: the name on a paper slip (plain type), what it traded
    sl_x, sl_y = ex - 900, ey - 330
    add(Chit(sl_x, sl_y, 1640, 640, t_lay, "", rot=-0.6))
    head("HIS FIRST COMPANY", sl_x - 700, sl_y - 190, t_lay, size=88, align="left")
    add(LitTxt("RELIANCE", sl_x - 700, sl_y + 20, 150, t_lay, t_rcc - 0.05, font="serif", align="left", track=0.02))
    add(LitTxt("COMMERCIAL CORPORATION", sl_x - 700, sl_y + 180, 118, t_lay, t_rcc + 0.15, font="serif", align="left",
               track=0.01, max_w=1420))
    head("TRADED", ex - 1780, ey + 220, t_lay, size=88, align="left")
    add(_Hank(ex - 1240, ey + 420, 0.62, t_lay, t_yarn))
    add(LitTxt("YARN", ex - 1240, ey + 700, 120, t_lay, t_yarn, align="center", track=0.08))
    add(_Sack(ex - 420, ey + 410, 0.62, t_lay, t_spice))
    add(LitTxt("SPICES", ex - 420, ey + 700, 120, t_lay, t_spice, align="center", track=0.08))
    # right: the Civic Address page again, the markets' sentences highlighted as read
    pw, phh = 1460, 1300
    psize = 64
    lines, starts = page_lines(F.Q_MARKETS_LINES, psize, pw * 0.82)
    n2 = starts[2]
    hi = [(starts[0] + j, t_bhat - 0.6 + 0.3 * j) for j in range(starts[1] - starts[0])]
    hi += [(starts[1] + j, t_bhat + 0.4) for j in range(starts[2] - starts[1])]
    hi += [(starts[2] + j, t_tamba - 0.35 + 0.3 * j) for j in range(starts[3] - starts[2])]
    hi += [(starts[3] + j, t_learnt - 0.1 + 0.3 * j) for j in range(len(lines) - starts[3])]
    pg = add(SpeechPage(ex + 910, ey - 90, pw, phh, t_lay, lines, size=psize, header="CIVIC ADDRESS · 16 DEC 2000",
                   footer=F.RECREATION_S, hi=hi, at=3, rows=14, rot=-0.6, hsize=72, sfx=True))
    add(Pins(ex + 910, ey - 90 - phh / 2, pw, t_lay, rot=-0.6, rgb=(236, 232, 224)))
    # pink chalk under the two market names on the page, on their words
    underline(pg, lines, "Bhat Bazar", t_bhat + 0.05, psize)
    underline(pg, lines, "Tamba Kantha", t_tamba + 0.05, psize)
    frame(L(13) + 0.45, ex - 4, ey + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(ex - 900, ey - 300))
    frame(t_yarn + 0.25, ex - 2, ey + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(ex - 900, ey + 400))
    frame(t_bhat + 0.3, ex + 2, ey, SW, SH, zoom=0.90, rot=0.01, strength=0.25, radius=3200, light=(ex + 900, ey - 200))
    frame(t_learnt + 0.2, ex + 5, ey - 2, SW, SH, zoom=0.905, rot=0.03, strength=0.26, radius=3200, light=(ex + 900, ey + 250))
    frame(E(16) - 0.15, ex + 7, ey - 3, SW, SH, zoom=0.91, rot=0.04, strength=0.26, radius=3200, light=(ex + 900, ey + 250))

    # ================================================================ F  the turn: trader -> maker: lines 17-18
    fx_, fy_ = ctx.st(1, 5)
    t_lay = L(17) - 0.6
    t_trader, t_maker, t_cut = W(17, "trader"), W(17, "maker"), W(17, "cut")
    t_become, t_maker2 = W(18, "decided"), W(18, "become")      # the slide on "decided", the ring on "become the maker"
    head("HOW A TRADER EARNS", fx_ - 1780, fy_ - 640, t_lay, size=104, align="left")
    cw, chh = 900, 480
    xm, xt, xb = fx_ - 1250, fx_, fx_ + 1250
    yc = fy_ - 120
    add(Chit(xm, yc, cw, chh, t_lay, "MAKER", sub="MAKES THE GOODS", size=150, lit_t=t_maker2 + 0.15, rot=-0.8))
    trader = add(Chit(xt, yc, cw, chh, t_lay, "TRADER", sub="HIM, IN THE 1950s", size=150, lit_t=t_trader, rot=0.6,
                      move=(t_become + 0.05, 0.8, xm - xt + 60, 70)))
    add(Chit(xb, yc, cw, chh, t_lay, "BUYER", sub="BUYS THE GOODS", size=150, rot=-0.4))
    t_ar = W(17, "buys from")
    add(Arrow((xm + cw / 2 + 40, yc), (xt - cw / 2 - 50, yc), t_ar - 0.1, dur=0.35, width=16, head=70, rgb=INK,
              t_out=t_become))
    add(Arrow((xt + cw / 2 + 40, yc), (xb - cw / 2 - 50, yc), t_ar + 0.25, dur=0.35, width=16, head=70, rgb=INK,
              t_out=t_become))
    note("GOODS", (xm + xt) / 2, yc - 60, t_lay, size=84, align="center", t_out=t_become)
    note("GOODS", (xt + xb) / 2, yc - 60, t_lay, size=84, align="center", t_out=t_become)
    # the trader's cut: a thin pink sliver of the price (an illustration: no figure)
    bar_y = yc + 470
    add(Rule((xm - cw / 2, bar_y), (xb + cw / 2, bar_y), t_lay, dur=0.01, width=60, rgb=(150, 138, 122)))
    note("THE PRICE THE BUYER PAYS (ILLUSTRATION)", xm - cw / 2, bar_y + 150, t_lay, size=84, align="left")
    add(Rule((xt - 110, bar_y), (xt + 110, bar_y), t_cut - 0.05, dur=0.3, width=60, rgb=ACCENT))
    add(LitTxt("A CUT", xt + 160, bar_y - 60, 110, t_lay, t_cut, rgb=ACCENT_DEEP, align="left", track=0.06,
               t_out=t_become))
    add(Ring(xm + 20, yc + 30, 620, t_maker2 + 0.2, width=16, dur=0.45, ry=380))
    tag("NOW THE MAKER · NEXT: 1966", xm - 420, yc - 430, t_maker2 + 0.15, size=96)
    # the arrow out right along the bolt (into the turn); the station sinks back
    add(Arrow((fx_ + 1450, fy_ + 700), (fx_ + 2500, fy_ + 700), E(18) - 0.05, dur=0.5, width=20, head=80, rgb=ACCENT))
    add(Veil(board, fx_ - 1900, fy_ - 900, fx_ + 1900, fy_ + 900, E(18) + 0.05, strength=0.30))
    frame(L(17) + 0.45, fx_ - 4, fy_ + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(fx_, fy_ - 100))
    frame(t_cut + 0.25, fx_, fy_ + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(fx_, fy_ + 300))
    frame(t_maker2 + 0.35, fx_ + 4, fy_, SW, SH, zoom=0.90, rot=0.02, strength=0.25, radius=3200, light=(xm, fy_))
    frame(E(18) - 0.15, fx_ + 8, fy_ - 2, SW, SH, zoom=0.905, rot=0.04, strength=0.25, radius=3200, light=(xm + 300, fy_))
