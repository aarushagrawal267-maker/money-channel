"""Chapter 1  I · THE MILL ON THE RAPIDS  (lines 1-21: the hook, then 1865 to the early 1990s).  Reach 1 (the top reach,
y = 0), flowing LEFT -> RIGHT: stations 1A..1F at x = 0, 5400 ... 27,000, each a pale pine raft moored mid-river; 1D sits
at the foot of the rapids (the board draws the white water round it).

Stations (ctx.st(1, k), k = 0..5 in visiting order):
    A k=0  lines 1-4    FRAME 0, the hook, TRUE SCALE (ONE LOG = €100 MILLION, bundles of ten): top, 2007 · ONE YEAR ·
                        NOKIA'S PHONE BUSINESS · OPERATING PROFIT, a boom of 75.84 logs and €7.58 BILLION (violet);
                        between the rows ten GENERIC candybar phones, four lit on "four" (4 IN 10 PHONES SOLD · Q4 2007 ·
                        NOKIA'S OWN ESTIMATE); bottom, 2013 · THE WHOLE PRICE · PAID BY MICROSOFT, a boom of 37.9 logs
                        (€3.79B · BUSINESS) + 16.5 logs (€1.65B · PATENT LICENCE) and €5.44 BILLION; on line 4 the
                        profit logs beyond the price's length get violet marking paint, a dashed line drops from the
                        price's end and ≈ 1.4× lands; everything but the 4-in-10 lights and the marks is on screen at t = 0
    B k=1  lines 5-8    THE QUESTION: P01 old Nokia phones (credited photo) pinned left; the study's page (RECREATION:
                        Vuori & Huy, ASQ 2016, its subtitle and one anonymous manager's words "We knew [the iPhone] was
                        coming out about a year in advance.", highlighted as the voice paraphrases); right, OPEN QUESTION
                        A (answered in chapter IV) lit on "stop it", OPEN QUESTION B (answered in chapter VI) on "pay Nokia"
    C k=2  lines 9-10   IN THIS FILM: six painted plank tags (I ... VI, the J boards' titles) laid out pale, lit as named;
                        right, a sketch of THE RIVER itself (six reaches, downstream = forward in time), each reach lit
                        with its tag
    D k=3  lines 11-14  1865 (lands on "eighteen sixty-five") · TAMMERKOSKI RAPIDS · FINLAND; WOOD -> PULP (a log, an
                        arrow, a stack of pulp sheets) on "pulp mill"; FREDRIK IDESTAM · MINING ENGINEER; 1871 ·
                        NOKIANVIRTA · MILL NO. 2; NOKIA (violet) on "Nokia"; the source line (20-F 2014)
    E k=4  lines 15-17  1967: three planks NOKIA AB / RUBBER WORKS / CABLE WORKS (FINNISH · FOUNDED ... subs appear as
                        lit) lit on their names; a violet bracket gathers them: 1967 · ONE COMPANY · 5 BUSINESSES; five
                        planks RUBBER · CABLE · FORESTRY · ELECTRONICS · POWER GENERATION lit one by one on their words
                        (ELECTRONICS DEPT · CABLE WORKS · 1960 under it)
    F k=5  lines 18-21  1982 · CAR PHONE · NMT; 1 JULY 1991 · FIRST GSM CALL: a GENERIC network sketch (phone, three
                        masts, phone) whose links draw on on "call"; REMEMBER THIS NETWORK · CHAPTER VI (violet tag) on
                        "Remember"; NEXT: THE GREAT SELL-OFF on "boldest"; the violet arrow out RIGHT over the water into
                        the turn (U1 -> the bend -> J2)
Every number comes from ctx.F (facts.py). Facts land with Land (no roll) or are static at frame 0; the logs are pictures
of the unit. Nothing here may be added after E(21) + 0.4; scene.py adds the turn (U1, J2).
"""
import kit
from kit import Txt
from engine import Item, Print, clamp, ease_in_out, paint, ramp
import skia

from items import (ACCENT, ACCENT_DEEP, ACCENT_LT, CREAM, DIMTXT, GHOST, INK, MUTE, PAPER, Arrow, Bracket, DocPage,
                   LitTxt, LogBoom, Loop, PhoneRow, Pins, Plank, Ping, RiverMini, Ring, Rule, NetSketch, Ticket, Veil,
                   draw_log, wrap_words, _shade)


class _Pulp(Item):
    """1D: WOOD -> PULP, a small process picture on the deck: a log, an arrow, a stack of grey pulp sheets; lit at lit_t"""
    z = 24

    def __init__(self, x, y, s, t_in, lit_t):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.s, self.lit_t = x, y, s, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 300 * self.s, 1700 * self.s, 600 * self.s)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3)
        c.saveLayerAlpha(None, int(255 * a * (0.42 + 0.58 * v)))
        s = self.s
        c.save(); c.translate(self.x + 230 * s, self.y); c.rotate(90)
        draw_log(c, 0, 0, 460 * s, 120 * s)
        c.restore()
        p = paint(INK, 1.0, stroke=14 * s); p.setStrokeCap(skia.Paint.kRound_Cap)
        x0, x1 = self.x + 560 * s, self.x + 860 * s
        c.drawLine(x0, self.y, x1, self.y, p)
        c.drawLine(x1, self.y, x1 - 50 * s, self.y - 40 * s, p); c.drawLine(x1, self.y, x1 - 50 * s, self.y + 40 * s, p)
        for k in range(5):                                       # a stack of pulp sheets (seen from above, offset)
            R = skia.Rect.MakeXYWH(self.x + (960 + 14 * k) * s, self.y - (140 - 12 * k) * s, 420 * s, 260 * s)
            c.drawRect(R.makeOffset(8 * s, 12 * s), paint((0, 0, 0), 0.18, blur=8 * s))
            c.drawRect(R, paint(_shade((214, 210, 198), 1.0 - 0.03 * k), 1.0))
            c.drawRect(R, paint((150, 146, 136), 0.8, stroke=4 * s))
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
        """a violet tag (TOP-LEFT at x, y), light type"""
        tg = kit.Tag(text, 0, 0, size, t, rgb=rgb, text_rgb=(250, 246, 255))
        tg.x = x + tg.width(res) / 2
        tg.y = y
        return add(tg)

    def page_lines(sentences, size, width):
        lines, starts = [], []
        for s_ in sentences:
            starts.append(len(lines))
            lines += wrap_words(res, s_, size, width, "serif")
        return lines, starts

    # ================================================================ A  the hook (frame 0), true scale: lines 1-4
    ax, ay = ctx.st(1, 0)
    t_four, t_price, t_more = W(2, "four"), W(3, "five point four four"), W(4, "more than")
    PITCH, D, LEN, BG = 29.0, 25.0, 300.0, 22.0
    x0 = ax - 1760
    # row 1: 2007, one year's phone profit
    add(Txt(F.PROFIT_YEAR_S, x0, ay - 680, 112, -1.0, rgb=INK, align="left", track=0.05))
    add(Txt(F.PROFIT_WHAT_S, x0, ay - 590, 84, -1.0, rgb=MUTE, align="left", track=0.05))
    b1 = add(LogBoom(x0, ay - 405, F.LOGS_PROFIT, -1.0, fill_t=-1.0, fill_dur=0.0, pitch=PITCH, d=D, length=LEN, bgap=BG,
                     sfx=False))
    rx = ax + 720
    add(Txt(F.PROFIT_S.replace(" BILLION", ""), rx, ay - 330, 330, -1.0, rgb=ACCENT_DEEP, align="left", track=0.0, font="fig"))
    add(Txt("BILLION", rx + 8, ay - 205, 112, -1.0, rgb=INK, align="left", track=0.10))
    note("DEVICES & SERVICES", rx + 6, ay - 122, -1.0, size=84, align="left")
    note("NOKIA 20-F 2008", rx + 6, ay - 40, -1.0, size=84, align="left")
    # between the rows: four in every ten phones (Q4 2007)
    add(PhoneRow(x0 + 400, ay - 130, 10, 4, -1.0, t_four - 0.05, w=62, h=124, gap=20, sfx=True))
    add(LitTxt(F.FOUR_S + " PHONES SOLD", x0 + 880, ay - 128, 104, -1.0, t_four, align="left", track=0.04,
               rgb=ACCENT_DEEP, dim_rgb=DIMTXT))
    note("Q4 2007 · " + F.NOKIA_EST, x0 + 884, ay - 46, -1.0, size=80, align="left")
    # row 2: 2013, the whole price (business + licence), the same logs
    add(Txt(F.PRICE_YEAR_S, x0, ay + 110, 112, -1.0, rgb=INK, align="left", track=0.05))
    add(Txt(F.PRICE_WHAT_S + " · PHONE BUSINESS + PATENT LICENCE", x0, ay + 200, 84, -1.0, rgb=MUTE, align="left",
            track=0.05, max_w=2300))
    b2a = add(LogBoom(x0, ay + 390, F.LOGS_BUSINESS, -1.0, fill_t=-1.0, fill_dur=0.0, pitch=PITCH, d=D, length=LEN, bgap=BG,
                      sfx=False))
    xl0 = b2a.x_at(37) + D / 2 + BG                                     # the licence logs start a new bundle
    b2b = add(LogBoom(xl0, ay + 390, F.LOGS_LICENCE, -1.0, fill_t=-1.0, fill_dur=0.0, pitch=PITCH, d=D, length=LEN,
                      bgap=BG, sfx=False))
    add(Txt(F.PRICE_PARTS_S[0].replace(" PHONE BUSINESS", " · BUSINESS"), x0, ay + 625, 84, -1.0, rgb=MUTE, align="left",
            track=0.05))
    add(Txt(F.PRICE_PARTS_S[1].replace("+ ", "").replace(" PATENT LICENCE", " · LICENCE"), xl0, ay + 625, 84, -1.0,
            rgb=MUTE, align="left", track=0.05))
    add(Txt(F.PRICE_S.replace(" BILLION", ""), rx, ay + 470, 330, -1.0, rgb=INK, align="left", track=0.0, font="fig"))
    add(Txt("BILLION", rx + 8, ay + 595, 112, -1.0, rgb=INK, align="left", track=0.10))
    note(F.SRC_MS13, rx + 6, ay + 678, -1.0, size=80, align="left", max_w=1060)   # (stage 4: F.PRICE_SRC was re-bound by
    #  stage 3's 4F block to "NOKIA 20-F 2008, 2012" (the share price), so 1A showed the wrong source under €5.44B)
    note(F.UNIT_LOG + " · " + F.NOMINAL, x0, ay + 752, -1.0, size=80, align="left")
    # line 4: the profit's logs beyond the whole price, marked; the price's end dropped onto the profit row
    k_from = 55                                                          # profit logs from here on lie beyond it
    b1.marks = [(k_from, 75, t_more + 0.15)]
    add(Bracket(b1.x_at(k_from) - D / 2 - 6, b1.x_at(75) + D / 2 + 6, ay - 590, t_more + 0.2, tick=40, width=10, rgb=ACCENT,
                sfx=False))
    Land(b1.x_at(75) + 70, ay - 600, 150, F.ds_profit_vs_deal, t_more + 0.35, fmt=lambda v: F.HOOK_MULT_S, rgb=ACCENT_DEEP,
         font="fig", align="left", spin_from=None)
    # camera: frame 0 a little wide (the raft, the river round it), easing in; the light walks with each line's hero
    frame(0.0, ax + 30, ay + 60, SW, SH, zoom=0.84, rot=-0.10, strength=0.10, radius=4600)
    frame(1.4, ax + 22, ay + 46, SW, SH, zoom=0.855, rot=-0.07, strength=0.14, radius=4000, light=(ax - 400, ay - 300))
    frame(W(1, "operating profit") + 0.3, ax + 14, ay + 30, SW, SH, zoom=0.87, rot=-0.04, strength=0.18, radius=3600,
          light=(ax + 300, ay - 350))
    frame(t_four + 0.3, ax + 8, ay + 18, SW, SH, zoom=0.88, rot=-0.01, strength=0.20, radius=3500, light=(ax - 900, ay - 100))
    frame(t_price + 0.3, ax + 4, ay + 8, SW, SH, zoom=0.89, rot=0.02, strength=0.22, radius=3400, light=(ax, ay + 400))
    frame(t_more + 0.3, ax, ay + 2, SW, SH, zoom=0.90, rot=0.04, strength=0.22, radius=3400, light=(ax - 200, ay - 100))
    frame(E(4) + 0.3, ax - 4, ay, SW, SH, zoom=0.905, rot=0.05, strength=0.22, radius=3400, light=(ax - 200, ay - 100))

    # ================================================================ B  the question and the two open loops: lines 5-8
    bx, by = ctx.st(1, 1)
    t_lay = L(5) - 0.7
    t_knew, t_stop, t_pay = W(6, "knew"), W(7, "stop it"), W(8, "pay Nokia")
    head("THE QUESTION", bx - 1780, by - 650, t_lay, size=100, align="left")
    ph = photo("P01", bx - 1340, by - 30, 860, 1.0, t_lay, rot=-1.0)
    note("OLD NOKIA PHONES", bx - 1770, by + 515, t_lay, size=84, align="left")
    note("PHOTO: ABDULLA AL MUHAIRI", bx - 1770, by + 605, t_lay, size=74, align="left", track=0.02)
    note("CC BY 2.0", bx - 1770, by + 690, t_lay, size=80, align="left")
    pw, phh, psize = 1080, 1360, 74
    sents = [F.STUDY_HEAD_S.title().replace("Nokia", "Nokia"), F.Q_VH_KNEW_PAGE]
    lines, starts = page_lines(["\u2026 How Nokia Lost the Smartphone Battle", F.Q_VH_KNEW_PAGE], psize, pw * 0.80)
    hi = [(starts[1] + j, t_knew - 0.3 + 0.35 * j) for j in range(len(lines) - starts[1])]
    add(DocPage(bx - 170, by - 60, pw, phh, t_lay, lines, size=psize, header="THE STUDY (ASQ, 2016)",
                footer="RECREATION · ANONYMOUS", hi=hi, at=2, rows=12, rot=0.7, hsize=66, sfx=True))
    add(Pins(bx - 170, by - 60 - phh / 2, pw, t_lay, rot=0.7))
    note("VUORI & HUY · 76 INTERVIEWS", bx - 170 - pw / 2 + 40, by + 735, t_lay, size=80, align="left")
    qx = bx + 470
    for (k_, (lab, l1, l2, ans), t_q, y0_) in ((0, (F.LOOP_A_S[0], "IF THEY SAW IT COMING,", "WHY COULDN'T THEY STOP IT?",
                                                     F.LOOP_A_S[2]), t_stop, by - 580),
                                                (1, (F.LOOP_B_S[0], "WHY DOES APPLE", "PAY NOKIA TODAY?", F.LOOP_B_S[2]),
                                                 t_pay, by + 90)):
        add(Ring(qx + 62, y0_ - 30, 66, t_q - 0.05, width=10, dur=0.35, rgb=ACCENT))
        Land(qx + 62, y0_ + 4, 96, 0, t_q - 0.1, fmt=lambda v, _s="AB"[k_]: _s, rgb=ACCENT_DEEP, font="sten")
        add(LitTxt(lab, qx + 160, y0_, 90, t_lay, t_q - 0.1, rgb=ACCENT_DEEP, align="left", track=0.08))
        add(LitTxt(l1, qx, y0_ + 135, 104, t_lay, t_q, align="left", track=0.02, max_w=1290))
        add(LitTxt(l2, qx, y0_ + 255, 104, t_lay, t_q + 0.1, align="left", track=0.02, max_w=1290))
        add(LitTxt(ans, qx, y0_ + 350, 84, t_lay, t_q + 0.25, rgb=MUTE, align="left", track=0.06))
    frame(L(5) + 0.45, bx - 6, by + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.24, radius=3300, light=(bx - 1100, by))
    frame(t_knew + 0.3, bx - 2, by + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.25, radius=3200, light=(bx - 100, by + 100))
    frame(t_stop + 0.3, bx + 2, by, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3200, light=(qx + 500, by - 400))
    frame(t_pay + 0.3, bx + 5, by - 2, SW, SH, zoom=0.905, rot=0.02, strength=0.26, radius=3200, light=(qx + 500, by + 300))
    frame(E(8) + 0.3, bx + 8, by - 4, SW, SH, zoom=0.91, rot=0.04, strength=0.26, radius=3200, light=(qx + 500, by + 300))

    # ================================================================ C  in this film: lines 9-10
    cx, cy = ctx.st(1, 2)
    t_lay = L(9) - 0.8
    names = {1: W(9, "pulp mill"), 2: W(9, "phone giant"), 3: W(9, "phone giant") + 0.25, 4: W(10, "fell"),
             5: W(10, "survived"), 6: W(10, "honestly")}
    head("IN THIS FILM", cx - 1780, cy - 650, t_lay, size=100, align="left")
    for ch in range(1, 7):
        num, title, sub = F.CHAPTERS[ch]
        add(Ticket(cx - 900, cy - 440 + (ch - 1) * 232, 1760, 196, t_lay, names[ch], title, size=112, num=num, sfx=ch > 1))
    head("ONE RIVER · SIX REACHES", cx + 300, cy - 650, t_lay, size=100, align="left")
    add(RiverMini(cx + 1040, cy + 40, 1400, 1180, t_lay, lit=names, size=100))
    note("DOWNSTREAM = FORWARD IN TIME", cx + 300, cy + 740, t_lay, size=80, align="left")
    frame(L(9) + 0.45, cx - 6, cy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.24, radius=3200, light=(cx - 900, cy - 300))
    frame(W(9, "phone giant") + 0.3, cx - 2, cy + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.25, radius=3200,
          light=(cx - 300, cy - 100))
    frame(W(10, "survived") + 0.2, cx + 2, cy, SW, SH, zoom=0.90, rot=0.01, strength=0.25, radius=3200, light=(cx + 200, cy + 300))
    frame(E(10) + 0.4, cx + 6, cy - 2, SW, SH, zoom=0.905, rot=0.03, strength=0.25, radius=3200, light=(cx + 200, cy + 300))

    # ================================================================ D  1865: the rapids, the mill, the name: lines 11-14
    dx, dy = ctx.st(1, 3)
    t_lay = L(11) - 0.6
    t_1865, t_tam = W(11, "eighteen sixty-five"), W(11, "Tammerkoski")
    t_ide, t_pulp = W(12, "Idestam"), W(12, "pulp mill")
    t_nok_r, t_1871, t_name = W(13, "Nokianvirta"), W(14, "eighteen seventy-one"), W(14, "Nokia", nth=0)
    lx = dx - 1760
    Land(lx, dy - 420, 380, F.FOUNDED, t_1865 - 0.05, fmt=lambda v: F.MILL_YEAR_S, rgb=INK, font="sten", align="left",
         spin_from=t_lay, spin_rgb=DIMTXT, accent=(160, 140, 108))
    add(LitTxt(F.MILL_PLACE_S, lx, dy - 270, 100, t_lay, t_tam, align="left", track=0.05))
    add(_Pulp(lx, dy - 20, 1.0, t_lay, t_pulp))
    add(LitTxt("WOOD", lx + 230, dy + 210, 88, t_lay, t_pulp, align="center", track=0.08, rgb=MUTE))
    add(LitTxt("PULP", lx + 1170, dy + 210, 88, t_lay, t_pulp + 0.15, align="center", track=0.08, rgb=MUTE))
    add(LitTxt(F.FOUNDER_S[0], lx, dy + 380, 124, t_lay, t_ide, align="left", track=0.03))
    add(LitTxt(F.FOUNDER_S[1], lx, dy + 480, 88, t_lay, t_ide + 0.15, align="left", track=0.06, rgb=MUTE))
    rx = dx + 200
    Land(rx, dy - 420, 380, F.NAMED_NOKIA_AB, t_1871 - 0.05, fmt=lambda v: F.NAME_YEAR_S, rgb=INK, font="sten",
         align="left", spin_from=t_lay, spin_rgb=DIMTXT, accent=(160, 140, 108))
    add(LitTxt("NOKIANVIRTA · MILL NO. 2", rx, dy - 270, 100, t_lay, t_nok_r, align="left", track=0.05))
    add(Rule((rx, dy - 200), (rx + 1500, dy - 200), t_lay, dur=0.01, width=5, rgb=GHOST))
    Land(rx - 10, dy + 130, 330, 0, t_name - 0.05, fmt=lambda v: "NOKIA", rgb=ACCENT_DEEP, font="fig", align="left",
         spin_from=None)
    add(LitTxt("AB", rx + tw("NOKIA", 330, "fig", 0.04) + 40, dy + 130, 150, t_lay, t_name + 0.1, align="left", track=0.04))
    add(LitTxt("THE COMPANY'S NAME FROM 1871", rx, dy + 260, 88, t_lay, t_name + 0.2, align="left", track=0.05, rgb=MUTE))
    add(Ring(rx + tw("NOKIA", 330, "fig", 0.04) / 2, dy + 20, 520, t_name + 0.15, width=14, dur=0.45, ry=230))
    note(F.HIST_SRC, dx - 1760, dy + 690, t_lay, size=80, align="left", max_w=3500)
    frame(L(11) + 0.45, dx - 4, dy + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(lx + 600, dy - 300))
    frame(t_pulp + 0.25, dx - 2, dy + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(lx + 600, dy + 200))
    frame(t_nok_r + 0.3, dx + 2, dy, SW, SH, zoom=0.90, rot=0.01, strength=0.25, radius=3200, light=(rx + 700, dy - 250))
    frame(t_name + 0.3, dx + 5, dy - 2, SW, SH, zoom=0.905, rot=0.03, strength=0.26, radius=3200, light=(rx + 700, dy + 50))
    frame(E(14) - 0.15, dx + 7, dy - 3, SW, SH, zoom=0.91, rot=0.04, strength=0.26, radius=3200, light=(rx + 700, dy + 50))

    # ================================================================ E  1967: three into one, five businesses: lines 15-17
    ex, ey = ctx.st(1, 4)
    t_lay = L(15) - 0.6
    t_1967, t_rub, t_cab = W(15, "nineteen sixty-seven"), W(15, "Rubber Works"), W(16, "Cable Works")
    t_five = W(17, "five businesses")
    Land(ex - 1760, ey - 450, 300, F.MERGER, t_1967 - 0.05, fmt=lambda v: F.MERGER_S, rgb=INK, font="sten", align="left",
         spin_from=t_lay, spin_rgb=DIMTXT, accent=(160, 140, 108))
    head("THREE COMPANIES", ex - 1760 + tw("1967", 300, "sten", 0.04) + 70, ey - 470, t_lay, size=96, align="left")
    pw3, ph3 = 1130, 380
    pl = [(ex - 1180, "NOKIA AB", "FOUNDED 1865 · PULP", t_1967 + 0.3),
          (ex, "RUBBER WORKS", "FINNISH · FOUNDED 1898", t_rub),
          (ex + 1180, "CABLE WORKS", "FINNISH · FOUNDED 1912", t_cab)]
    assert str(F.RUBBER_WORKS_FOUNDED) in pl[1][2]
    assert str(F.CABLE_WORKS_FOUNDED) in pl[2][2] and str(F.FOUNDED) in pl[0][2]
    for (px_, txt, sub, t_l) in pl:
        add(Plank(px_, ey - 180, pw3, ph3, t_lay, txt, sub=sub, lit_t=t_l, size=128, sub_size=92))
    add(Bracket(ex - 1745, ex + 1745, ey + 60, t_five - 0.45, tick=-40, width=12, rgb=ACCENT))
    add(LitTxt("1967 · ONE COMPANY · 5 BUSINESSES", ex, ey + 165, 104, t_lay, t_five - 0.2, align="center", track=0.05,
               rgb=ACCENT_DEEP))
    biz = [("RUBBER", W(17, "rubber")), ("CABLE", W(17, "cable")), ("FORESTRY", W(17, "forestry")),
           ("ELECTRONICS", W(17, "electronics")), ("POWER GENERATION", W(17, "power"))]
    widths, gap5 = (560, 520, 660, 760, 900), 25
    xcur = ex - 1745
    xs5 = []
    for (txt, t_b), bw5 in zip(biz, widths):
        xs5.append(xcur + bw5 / 2)
        add(Plank(xcur + bw5 / 2, ey + 360, bw5, 230, t_lay, txt, lit_t=t_b, size=100))
        xcur += bw5 + gap5
    xe = xs5[3]
    add(LitTxt(F.ELEC_S.replace("ELECTRONICS DEPARTMENT", "ELECTRONICS DEPT"), xe, ey + 560, 80, t_lay,
               W(17, "electronics") + 0.2, align="center", track=0.04, rgb=MUTE, max_w=1300))
    note(F.SRC_20F14, ex - 1760, ey + 700, t_lay, size=80, align="left")
    frame(L(15) + 0.45, ex - 4, ey + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(ex - 600, ey - 200))
    frame(t_rub + 0.25, ex - 2, ey + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(ex, ey - 200))
    frame(t_cab + 0.25, ex + 2, ey, SW, SH, zoom=0.90, rot=0.01, strength=0.25, radius=3200, light=(ex + 800, ey - 200))
    frame(t_five + 0.3, ex + 5, ey - 2, SW, SH, zoom=0.905, rot=0.03, strength=0.26, radius=3200, light=(ex, ey + 300))
    frame(E(17) - 0.15, ex + 7, ey - 3, SW, SH, zoom=0.91, rot=0.04, strength=0.26, radius=3200, light=(ex, ey + 300))

    # ================================================================ F  1982, 1991, the turn: lines 18-21
    fx_, fy_ = ctx.st(1, 5)
    t_lay = L(18) - 0.6
    t_1982, t_car = W(18, "nineteen eighty-two"), W(18, "car phone")
    t_1991, t_call, t_net = W(19, "nineteen ninety-one"), W(19, "call"), W(20, "network")
    t_rem, t_bold = W(20, "Remember"), W(21, "boldest")
    lx = fx_ - 1760
    Land(lx, fy_ - 430, 320, F.NMT_CAR_PHONE, t_1982 - 0.05, fmt=lambda v: F.NMT_S[0], rgb=INK, font="sten", align="left",
         spin_from=t_lay, spin_rgb=DIMTXT, accent=(160, 140, 108))
    add(LitTxt(F.NMT_S[1], lx, fy_ - 290, 120, t_lay, t_car, align="left", track=0.05))
    add(LitTxt("NMT · NORDIC ANALOG", lx, fy_ - 195, 88, t_lay, t_car + 0.15, align="left", track=0.05, rgb=MUTE))
    add(LitTxt("STANDARD · A WORLD FIRST", lx, fy_ - 110, 88, t_lay, t_car + 0.25, align="left", track=0.05, rgb=MUTE))
    rx = fx_ - 380
    Land(rx, fy_ - 430, 300, 1991, t_1991 - 0.05, fmt=lambda v: F.GSM_DATE_S, rgb=INK, font="sten", align="left",
         spin_from=t_lay, spin_rgb=DIMTXT, accent=(160, 140, 108))
    add(LitTxt(F.GSM_S[0], rx, fy_ - 285, 124, t_lay, t_call, align="left", track=0.04, rgb=ACCENT_DEEP))
    add(LitTxt(F.GSM_S[1] + " · " + F.GSM_S[2], rx, fy_ - 190, 88, t_lay, t_net, align="left", track=0.05, rgb=MUTE))
    add(LitTxt(F.GSM_S[3] + " · " + F.SRC_20F14, rx, fy_ - 105, 80, t_lay, t_net + 0.2, align="left", track=0.05, rgb=MUTE,
               max_w=2100))
    add(NetSketch(fx_ + 640, fy_ + 600, 2150, t_lay, t_call - 0.1, masts=3, s=1.35))
    tag(F.GSM_TAG_S, rx - 20, fy_ + 640, t_rem, size=88)
    tag(F.NEXT1_S, lx, fy_ + 120, t_bold, size=96)
    add(Arrow((fx_ + 1500, fy_ + 760), (fx_ + 2700, fy_ + 760), E(21) - 0.05, dur=0.5, width=22, head=90, rgb=ACCENT_LT))
    add(Veil(board, fx_ - 2000, fy_ - 960, fx_ + 2000, fy_ + 960, E(21) + 0.05, strength=0.30))
    frame(L(18) + 0.45, fx_ - 4, fy_ + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(lx + 500, fy_ - 200))
    frame(t_call + 0.3, fx_ - 1, fy_ + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(fx_ + 500, fy_))
    frame(t_rem + 0.3, fx_ + 3, fy_, SW, SH, zoom=0.90, rot=0.02, strength=0.25, radius=3200, light=(fx_ + 200, fy_ + 350))
    frame(E(21) - 0.15, fx_ + 8, fy_ - 2, SW, SH, zoom=0.905, rot=0.04, strength=0.25, radius=3200, light=(fx_, fy_ + 300))
