"""Chapter 5  V · THE OTHER SIDE  (lines 55-63: April 2002 to June 2005).  Row 5 (y = 11,600: the crude-oil PIPELINE, a pale
grey painted pipe seen from above, a flange with bolts at every station gap), travelled LEFT -> RIGHT: stations 5A..5F at
x = 0, 5,400 ... 27,000. Laid-out (unlit) type on the pipe uses the darker DIM (150, 156, 152).

THE CARE RULES (STATE.md) govern lines 58-62: his death in plain type only; the criticism as ONE attributed sentence and his
reply, nothing else; the 2005 settlement as one dated fact in two plain columns. Past tense for him; no rival, official,
politician or journalist is named anywhere in this chapter.

Stations (ctx.st(5, k), k = 0..5 in visiting order):
    A k=0  lines 55-56  APRIL 2002 · HIS LAST STATEMENT: his statement to shareholders of 8 Apr 2002 (RECREATION, the same
                        page header as 3A): "Sales have grown by over 400 times from Rs. 67 crores to Rs. 28,008 crores"
                        highlighted as he is paraphrased, "over 400 times" chalk-underlined; OVER 400× (Rozha, pink) lands
                        on "four hundred" with ₹67 CRORE TO ₹28,008 CRORE (HIS WORDS · 8 APR 2002) and NOT ADJUSTED FOR
                        INFLATION · RUPEES OF EACH YEAR; below, THE SHAREHOLDER LADDER on 4F's scale (ONE FIGURE = 58,000
                        SHAREHOLDERS; the same figure size and pitch): 1977 = 1, JUN 2000 = 37.9, and APR 2002 = 60.3
                        figures filled from "merged" to land with OVER 35 LAKH on "thirty-five lakh" (AFTER THE MERGER WITH
                        RELIANCE PETROLEUM · ≈ 60.3 FIGURES = 35,00,000 ÷ 58,000 · COMPUTED)
    B k=1  line 57      1D's schematic chalk map returns small (SCHEMATIC MAP · AS IN CHAPTER I): ADEN · AT 17 lit and its
                        pink dot pinged on "Aden", the route back to India drawn on "coming back"; the same statement's page
                        (RECREATION) with "I had a dream of coming back to my country, and creating India's own global
                        energy giant." highlighted as he is quoted (the sentence's first half set, not highlighted)
    C k=2  line 58      HIS DEATH (CARE): one plain printed card on a calm stretch of pipe, laid out before the camera
                        arrives, its source line printed small (RELIANCE · REUTERS · VOA, JULY 2002); its rows printed by a
                        plain fade on their words: 6 JULY 2002 (on "sixth of July"), DIED (on "died"), AGED 69 (on
                        "aged"). Ink and grey only: no pink, no
                        portrait, no candle, no black band, no dimming or veil, no movement on the station, no sound cue (all
                        items sfx=False); the camera arrives as the line starts, rests (identical keys) and glides on after
                        the line ends (E + 0.3)
    D k=3  lines 59-60  THE CRITICISM (CARE): left, a plain torn clipping, REUTERS · 8 JUL 2002 (RECREATION · REUTERS' WORDS
                        ONLY) with exactly F.Q_REUTERS_2002; right, HIS REPLY (lit on "dismissed") over a second plain
                        clipping, REUTERS / VOA · JUL 2002 (RECREATION · HIS WORDS, AS QUOTED) with exactly F.Q_CONTROVERSY.
                        Both laid out on arrival, the same size of type, no highlighter, no underline, no stamp, no pink;
                        only the light moves from one to the other. Nothing else: no names, no list, no headline, no masthead
    E k=4  lines 61-62  THE SETTLEMENT (CARE): JUNE 2005 lands on "June" (grey "????" before, no pop), THE SETTLEMENT,
                        ANNOUNCED BY THEIR MOTHER / KOKILABEN AMBANI (two strings: rule 4) on their words, REUTERS · UPI ·
                        18 JUN 2005; two plain cards side by side, the same size and style (no arrows between them, no
                        pink, no portraits): MUKESH · RELIANCE INDUSTRIES · IPCL (INDIAN PETROCHEMICALS CORP) and ANIL ·
                        RELIANCE INFOCOMM (TELECOM) · RELIANCE ENERGY (POWER) · RELIANCE CAPITAL (FINANCE), each row lit
                        from faint on its word. Nothing after 2005
    F k=5  line 63      1A's desk returns small on a plain card: THE DESK · MUMBAI, LATE 1950s, a pictogram of a table and a
                        chair (ringed in pink chalk on "table and chair"), ₹150 A MONTH; a pink arrow to a plain card whose
                        "?" is inked pink on "turn into" (AFTER 2005: chapter VI's ticket); the rani-pink arrow out RIGHT;
                        then scene.py's turn (U5 stamped with stage 3's neutral PAYOFF[5], the fold down to J6)
Every number comes from ctx.F (facts.py: the stage-3 block). Facts land with Land (no roll) except on the CARE card (a plain
fade of type on its word); figures are pictures. Nothing here is added after E(63) + 0.4; scene.py adds the turn.
"""
import kit
from kit import Txt

from items import (ACCENT, ACCENT_DEEP, INK, MUTE, Arrow, ChalkMap, Clipping, FigureRung, LitTxt, Pictogram, Pins, Ping,
                   PlainCard, Ring, Rule, SpeechPage, Veil, wrap_words)

DIM_S = (150, 156, 152)            # laid-out (unlit) type on the pipe
GREY_Q = (150, 156, 152)           # the "????" of a date that is not said yet (5E: no pink in the care lines)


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

    def page_h(n, at, size, hs=72, lead=1.62, after=1):
        """the height a SpeechPage needs so that all n set lines (from row `at`) and `after` grey rows fit"""
        return hs * 5.8 + (at + n - 1 + after) * lead * size + 12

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

    def spread(n, t_a, t_b):
        return [t_a + (t_b - t_a) * j / max(1, n - 1) for j in range(n)]

    # ================================================================ A  April 2002: over 400×; the ladder to 35 lakh: 55-56
    ax, ay = ctx.st(5, 0)
    t_lay = L(55) - 0.6
    t_sales, t_400 = W(55, "sales"), W(55, "four hundred")
    t_merged, t_35 = W(56, "merged"), W(56, "thirty-five")
    pw = 1500
    psize = 72
    plines = wrap_words(res, F.Q_SALES_2002, psize, pw * 0.82, "book")
    ph_ = page_h(len(plines), 0, psize)
    pcy = ay - 745 + ph_ / 2
    assert pcy + ph_ / 2 < ay + 90, ph_
    phi = [(j, t) for j, t in zip(range(len(plines)), spread(len(plines), t_sales - 0.3, t_400 - 0.1))]
    pg = add(SpeechPage(ax - 1780 + pw / 2, pcy, pw, ph_, t_lay, plines, size=psize, header=F.EGM_HEAD_S,
                        footer=F.RECREATION_S, hi=phi, at=0, rows=len(plines) + 1, rot=-0.6, hsize=72, sfx=True))
    add(Pins(ax - 1780 + pw / 2, pcy - ph_ / 2, pw, t_lay, rot=-0.6, rgb=(236, 232, 224)))
    underline(pg, plines, "over 400 times", t_400 + 0.05, psize)
    rx = ax - 1780 + pw + 120
    head(F.LAST_HEAD_S, rx, ay - 660, t_lay, size=96, align="left")
    Land(rx - 10, ay - 420, 290, 400, t_400 - 0.05, fmt=lambda v: F.SALES_MULT_S, align="left", font="display", track=0.0,
         rgb=ACCENT_DEEP, spin_from=t_lay, spin_rgb=DIM_S)
    Land(rx - 4, ay - 285, 104, 0, t_400 + 0.05, fmt=lambda v: F.SALES_RANGE_S, align="left", track=0.04,
         spin_from=t_lay, spin_rgb=DIM_S)
    add(LitTxt(F.SALES_SRC_S, rx, ay - 190, 84, t_lay, t_400 + 0.15, rgb=MUTE, align="left", track=0.05, dim_rgb=DIM_S))
    add(LitTxt(F.NOMINAL, rx, ay - 100, 84, t_lay, t_400 + 0.3, rgb=ACCENT_DEEP, align="left", track=0.05, dim_rgb=DIM_S,
               max_w=ax + 1780 - rx))
    # the ladder, on 4F's scale
    G = F.RUNG_GEOM
    s_, px_, py_, rows_ = G["s"], G["px"], G["py"], G["rows"]
    x0 = ax - 1180
    r77, r00, r02 = ay + 165, ay + 295, ay + 505
    add(FigureRung(x0, r77, F.FIG_1977, rows_, s_, px_, py_, t_lay, t_lay + 0.05, t_lay + 0.1, seed=1))
    add(FigureRung(x0, r00, F.FIG_2000, rows_, s_, px_, py_, t_lay, t_lay + 0.05, t_lay + 0.1, seed=7))
    add(FigureRung(x0, r02, F.FIG_2002, rows_, s_, px_, py_, t_lay, t_merged - 0.1, t_35 - 0.05, seed=19))
    for ry_ in (r00 - 78, r02 - 78):                         # faint rules between the rungs (a ladder, as 4F)
        add(Rule((ax - 1780, ry_), (ax + 1100, ry_), t_lay, dur=0.01, width=4, rgb=DIM_S))
    add(LitTxt(F.RUNG_1977[0], ax - 1780, r77 + 30, 92, t_lay, t_lay, align="left", track=0.05, dim_rgb=DIM_S))
    add(LitTxt(F.RUNG_1977[1], ax - 1780 + tw(F.RUNG_1977[0], 92, "cond", 0.05) + 40, r77 + 30, 84, t_lay, t_lay, rgb=MUTE,
               align="left", track=0.05, dim_rgb=DIM_S))
    add(LitTxt(F.UNIT_HOLDERS, x0 + 120, r77 + 30, 92, t_lay, t_lay, rgb=ACCENT_DEEP, align="left", track=0.05))
    add(LitTxt(F.RUNG_2000[0], ax - 1780, r00 + 30, 92, t_lay, t_lay, align="left", track=0.05, dim_rgb=DIM_S))
    add(LitTxt(F.RUNG_2000[1], ax - 1780, r00 + 110, 100, t_lay, t_lay, rgb=INK, align="left", track=0.04, dim_rgb=DIM_S))
    add(LitTxt(F.RUNG_2002[0], ax - 1780, r02 + 30, 92, t_lay, t_merged - 0.05, align="left", track=0.05, dim_rgb=DIM_S))
    Land(ax - 1784, r02 + 110, 100, 35, t_35 - 0.05, fmt=lambda v: F.RUNG_2002[1], align="left", rgb=ACCENT_DEEP,
         spin_from=t_lay, spin_rgb=DIM_S, track=0.04)
    fn = F.FIG_2002_S.split(" · ")
    add(LitTxt(fn[0] + " · " + fn[2], x0, ay + 712, 84, t_lay, t_35 + 0.1, rgb=MUTE, align="left", track=0.05,
               dim_rgb=DIM_S))
    add(LitTxt(F.MERGER_NOTE_S, ax + 1780, ay + 712, 84, t_lay, t_merged, rgb=MUTE, align="right", track=0.05,
               dim_rgb=DIM_S))
    frame(L(55) + 0.5, ax - 5, ay + 4, SW, SH, zoom=0.89, rot=0.03, strength=0.24, radius=3300, light=(ax - 1000, ay - 350))
    frame(t_400 + 0.3, ax - 2, ay + 2, SW, SH, zoom=0.895, rot=0.01, strength=0.25, radius=3300, light=(ax + 700, ay - 400))
    frame(L(56) + 0.3, ax, ay + 1, SW, SH, zoom=0.90, rot=-0.01, strength=0.25, radius=3300, light=(ax - 300, ay + 450))
    frame(E(56) - 0.15, ax + 4, ay, SW, SH, zoom=0.905, rot=-0.02, strength=0.25, radius=3300, light=(ax - 300, ay + 480))

    # ================================================================ B  Aden: the dream, his words: line 57
    bx, by = ctx.st(5, 1)
    t_lay = L(57) - 0.6
    t_aden, t_dream, t_coming, t_giant = W(57, "Aden"), W(57, "dream"), W(57, "coming back"), W(57, "giant")
    CHOR, ADEN, MUM = (21.03, 70.23), (12.78, 45.03), (18.95, 72.84)
    mp = add(ChalkMap(bx - 870, by - 20, 1800, 1084, t_lay, lat=(9.0, 26.0), lon=(41.0, 77.5),
                      routes=[(ADEN, MUM, t_coming - 0.1, 300)],
                      dots=[(ADEN[0], ADEN[1], t_lay, 34), (MUM[0], MUM[1], t_coming + 0.85, 34)]))
    note(F.MAP_NOTE_S, bx - 1780, by - 650, t_lay, size=84, align="left")
    sea_x, sea_y = mp.p(16.5, 61.0)
    add(Txt("ARABIAN SEA", sea_x, sea_y, 110, t_lay, rgb=(140, 128, 110), font="hand", align="center", track=0.06))
    pax, pay = mp.p(*ADEN)
    add(LitTxt(F.ADEN_S, pax - 40, pay + 150, 100, t_lay, t_aden - 0.05, align="left", track=0.05, dim_rgb=DIM_S))
    add(Ping(pax, pay, t_aden, r=120, sfx=False))
    pmx, pmy = mp.p(*MUM)
    add(LitTxt(F.MUMBAI_S, pmx + 60, pmy + 40, 100, t_lay, t_coming + 0.85, align="left", track=0.05, dim_rgb=DIM_S))
    pw = 1650
    psize = 76
    plines, pst = page_lines(F.Q_DREAM_LINES, psize, pw * 0.82)
    ph_ = page_h(len(plines), 2, psize)
    pcy = by - 740 + ph_ / 2
    assert pcy + ph_ / 2 < by + 600, ph_
    n2 = pst[1]
    phi = [(j, t) for j, t in zip(range(n2, len(plines)), spread(len(plines) - n2, t_dream - 0.4, t_giant - 0.2))]
    add(SpeechPage(bx + 1780 - pw / 2, pcy, pw, ph_, t_lay, plines, size=psize, header=F.EGM_HEAD_S,
                   footer=F.RECREATION_S, hi=phi, at=2, rows=len(plines) + 3, rot=0.6, hsize=72, sfx=True))
    add(Pins(bx + 1780 - pw / 2, pcy - ph_ / 2, pw, t_lay, rot=0.6, rgb=(236, 232, 224)))
    frame(L(57) + 0.5, bx - 4, by + 4, SW, SH, zoom=0.89, rot=-0.02, strength=0.24, radius=3300, light=(bx - 900, by + 100))
    frame(t_dream + 0.2, bx, by + 2, SW, SH, zoom=0.895, rot=0.0, strength=0.25, radius=3300, light=(bx + 900, by - 150))
    frame(E(57) - 0.15, bx + 4, by, SW, SH, zoom=0.90, rot=0.01, strength=0.25, radius=3300, light=(bx + 900, by - 100))

    # ================================================================ C  line 58, his death (CARE: plain type, calm, no movement)
    cx, cy = ctx.st(5, 2)
    t_six, t_died, t_aged = W(58, "sixth"), W(58, "died"), W(58, "aged")
    D = F.DIED_CARD_S
    add(PlainCard(cx, cy - 70, 2300, 1160, L(58) - 1.6, [
        (D[0], 100, "cond", MUTE, 0, -330, t_died - 0.05, "center", "fade"),
        (D[1], 230, "serif", INK, 0, -50, t_six - 0.15, "center", "fade"),
        (D[2], 160, "cond", INK, 0, 200, t_aged - 0.05, "center", "fade"),
        (D[3], 84, "cond", MUTE, 0, 390, None, "center", None)], rot=0.0, sfx=False))       # the source: there on arrival
    # the camera arrives as the line starts and RESTS (identical keys), the light constant; it glides on after the line
    for t_ in (L(58) + 0.1, E(58) + 0.3):
        frame(t_, cx, cy, SW, SH, zoom=0.90, rot=0.0, strength=0.24, radius=3400, light=(cx, cy - 60))

    # ================================================================ D  the criticism and his reply (CARE): 59-60
    dx, dy = ctx.st(5, 3)
    t_lay = L(59) - 0.6
    t_dis = W(60, "dismissed")
    cw1 = 1960
    csize = 76
    l1 = wrap_words(res, F.Q_REUTERS_2002, csize, cw1 * 0.82, "book")
    ch1 = page_h(len(l1), 1, csize)
    add(Clipping(dx - 1780 + cw1 / 2, dy - 70, cw1, ch1, t_lay, l1, size=csize, header=F.REU_HEAD_S, footer=F.REU_FOOT_S,
                 hi=(), at=1, rows=len(l1) + 2, rot=-0.4, hsize=72, sfx=False))
    cw2 = 1320
    l2 = wrap_words(res, F.Q_CONTROVERSY, csize, cw2 * 0.82, "book")
    ch2 = page_h(len(l2), 1, csize)
    c2x, c2y = dx + 1780 - cw2 / 2, dy - 70 + ch1 / 2 - ch2 / 2
    add(LitTxt(F.REPLY_HEAD_S, c2x - cw2 / 2 + 20, c2y - ch2 / 2 - 70, 110, t_lay, t_dis - 0.05, align="left", track=0.06,
               dim_rgb=DIM_S))
    add(Clipping(c2x, c2y, cw2, ch2, t_lay, l2, size=csize, header=F.REPLY_DATE_S, footer=F.REPLY_FOOT_S, hi=(), at=1,
                 rows=len(l2) + 2, rot=0.5, hsize=72, sfx=False))
    frame(L(59) + 0.55, dx - 4, dy + 4, SW, SH, zoom=0.89, rot=0.0, strength=0.24, radius=3300, light=(dx - 800, dy - 150))
    frame(E(59) - 0.2, dx - 1, dy + 2, SW, SH, zoom=0.895, rot=0.0, strength=0.24, radius=3300, light=(dx - 700, dy - 150))
    frame(L(60) + 0.4, dx + 2, dy + 1, SW, SH, zoom=0.90, rot=0.0, strength=0.24, radius=3300, light=(dx + 1100, dy - 50))
    frame(E(60) - 0.15, dx + 4, dy, SW, SH, zoom=0.903, rot=0.0, strength=0.24, radius=3300, light=(dx + 1100, dy))

    # ================================================================ E  June 2005: the settlement in two plain columns: 61-62
    ex, ey = ctx.st(5, 4)
    t_lay = L(61) - 0.6
    t_june, t_mother, t_kok, t_settle = W(61, "June"), W(61, "mother"), W(61, "Kokilaben"), W(61, "settlement")
    t_muk, t_ril, t_anil = W(62, "Mukesh"), W(62, "Reliance Industries"), W(62, "Anil")
    t_tel, t_pow, t_fin = W(62, "telecom"), W(62, "power"), W(62, "finance")
    add(LitTxt(F.SPLIT_HEAD_S, ex - 1780, ey - 650, 100, t_lay, t_settle - 0.05, rgb=MUTE, align="left", track=0.07,
               dim_rgb=DIM_S))
    Land(ex - 1790, ey - 400, 240, 2005, t_june - 0.05, fmt=lambda v: F.SPLIT_YEAR_S, align="left", font="display",
         track=0.0, rgb=INK, spin_from=t_lay, spin_rgb=GREY_Q, accent=GREY_Q, pop=False)
    note(F.SPLIT_SRC_S, ex - 1780, ey - 270, t_lay, size=84, align="left")
    bx2 = ex - 1780 + tw(F.SPLIT_YEAR_S, 240, "display", 0.0) + 200
    add(LitTxt(F.SPLIT_BY_S[0], bx2, ey - 560, 110, t_lay, t_mother - 0.05, align="left", track=0.05, dim_rgb=DIM_S))
    add(LitTxt(F.SPLIT_BY_S[1], bx2, ey - 390, 140, t_lay, t_kok - 0.05, font="serif", align="left", track=0.01,
               dim_rgb=DIM_S))
    cwid, chei, ccy = 1650, 720, ey + 330
    tl = {F.SPLIT_COLS[0][0]: t_muk, F.SPLIT_COLS[1][0]: t_anil, "RELIANCE INDUSTRIES": t_ril, "IPCL": t_ril + 0.3,
          "RELIANCE INFOCOMM": t_tel, "RELIANCE ENERGY": t_pow, "RELIANCE CAPITAL": t_fin}
    for k, (name, cos) in enumerate(F.SPLIT_COLS):
        ccx = ex - 900 if k == 0 else ex + 900
        rows = [(name, 150, "serif", INK, -680, -150, tl[name] - 0.05, "left", "dim")]
        for j, co in enumerate(cos):
            yy = 20 + j * 135
            rows.append((co, 104, "cond", INK, -680, yy, tl[co] - 0.05, "left", "dim"))
            if co in F.SPLIT_NOTES:
                rows.append((F.SPLIT_NOTES[co], 84, "cond", MUTE, 680, yy, tl[co], "right", "dim"))
        add(PlainCard(ccx, ccy, cwid, chei, t_lay, rows, rot=(-0.4 if k == 0 else 0.4), sfx=False))
    frame(L(61) + 0.5, ex - 4, ey + 4, SW, SH, zoom=0.89, rot=0.0, strength=0.24, radius=3300, light=(ex - 500, ey - 400))
    frame(t_kok + 0.3, ex - 1, ey + 2, SW, SH, zoom=0.895, rot=0.0, strength=0.24, radius=3300, light=(ex - 200, ey - 350))
    frame(L(62) + 0.3, ex + 2, ey + 1, SW, SH, zoom=0.90, rot=0.0, strength=0.24, radius=3300, light=(ex, ey + 300))
    frame(E(62) - 0.15, ex + 4, ey, SW, SH, zoom=0.903, rot=0.0, strength=0.24, radius=3300, light=(ex, ey + 320))

    # ================================================================ F  the desk returns: what did it turn into? line 63
    fx, fy = ctx.st(5, 5)
    t_lay = L(63) - 0.6
    t_table, t_turn = W(63, "table"), W(63, "turn into")
    dcx, dcy = fx - 820, fy - 160
    wa = tw(F.DESK_S, 230, "display", 0.0)
    add(PlainCard(dcx, dcy, 1700, 1040, t_lay, [
        (F.DESK_HEAD_S, 88, "cond", MUTE, -720, -380, None, "left", None),
        (F.DESK_S, 230, "display", ACCENT_DEEP, -720, 380, None, "left", None),
        ("A MONTH", 110, "cond", INK, -720 + wa + 40, 375, None, "left", None)], rot=-0.6, rule=True))
    add(Pictogram(dcx + 60, dcy + 140, 1.15, t_lay, rgb=INK))
    add(Ring(dcx + 60, dcy - 40, 450, t_table - 0.05, width=14, dur=0.45, ry=265, z=40))
    qcx = fx + 1090
    add(PlainCard(qcx, dcy, 1180, 1040, t_lay, [
        ("?", 620, "display", ACCENT_DEEP, 0, 200, t_turn - 0.05, "center", "dim"),
        (F.NEXT_TICKET_S, 110, "cond", INK, 0, 400, t_turn, "center", "dim")], rot=0.6, rule=True))
    add(Arrow((dcx + 880, dcy), (qcx - 640, dcy), t_turn - 0.25, dur=0.35, width=18, head=70, rgb=ACCENT))
    add(Ping(qcx, dcy, t_turn, r=200, sfx=False))
    add(Arrow((fx + 1450, fy + 700), (fx + 2500, fy + 700), E(63) - 0.05, dur=0.5, width=20, head=80, rgb=ACCENT))
    add(Veil(board, fx - 1900, fy - 900, fx + 1900, fy + 900, E(63) + 0.05, strength=0.30))
    frame(L(63) + 0.45, fx - 4, fy + 4, SW, SH, zoom=0.895, rot=0.02, strength=0.24, radius=3300, light=(fx - 600, fy - 150))
    frame(t_turn + 0.2, fx, fy + 2, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3300, light=(fx + 500, fy - 150))
    frame(E(63) - 0.15, fx + 4, fy, SW, SH, zoom=0.905, rot=-0.01, strength=0.25, radius=3300, light=(fx + 700, fy - 100))
