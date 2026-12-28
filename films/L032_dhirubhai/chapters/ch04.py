"""Chapter 4  IV · THE CHAIN  (lines 41-54: 1982 to 2001).  Row 4 (y = 8,700), travelled RIGHT -> LEFT: stations 4A..4F at
x = 27,000, 21,600 ... 0 (4A sits 5,400 px left of J4). The bolt changes material along this row: glossy POLYESTER filament
at 4A (x > 24,300), brushed STEEL at 4B (18,900-24,300), the crude-oil PIPELINE from 4C on (a crimped ferrule polyester ->
steel at x = 24,300 and a flange steel -> pipe at x = 18,900 show in the glides). On steel and pipe the laid-out (unlit)
type uses the darker DIM (150, 156, 152).

Stations (ctx.st(4, k), k = 0..5 in visiting order):
    A k=0  lines 41-42  LINK 3 · YARN: MADE, NOT BOUGHT: 1982 lands on "nineteen eighty-two" (???? before), PATALGANGA /
                        MAHARASHTRA on "Patalganga" (RELIANCE: SET UP 1980-82); a spool of shiny polyester filament
                        lying on the filament bolt, its strand drawing off on "polyester", POLYESTER / FILAMENT YARN (two
                        strings: rule 4) lit on their words; THE CHAIN strip (3560 x 480) along the bottom: link 3 (1982 ·
                        POLYESTER YARN · PATALGANGA) revealed on "1982" and lit on "polyester"; line 42 as a picture:
                        POLYESTER <- (MADE FROM) <- PETROCHEMICALS lit word by word, then link 4's "?" inked pink on "next
                        link" with NEXT: MAKE THEM TOO and a short pink arrow into it
    B k=1  lines 43-45  a riveted steel NAMEPLATE whose rows are stamped on their words: LINK 4 · 1991 ("????" before) ·
                        HAZIRA · GUJARAT · PETROCHEMICALS (RELIANCE: COMMISSIONED 1991); his statement of 15 Jun 2001
                        (RECREATION, his words only): "the delicensing of industry, leading to the entry of new players"
                        highlighted on "scrapping industrial licences" (THE ONLY POLITICS: the 1991 fact), ALSO 1991 on
                        "same year"; then RELIANCE'S CLAIM (pink tag) on "Reliance says": 1996-97 lands on "nineteen
                        ninety-seven", WORLD'S LARGEST / PRODUCER OF / POLYESTER (three strings: rule 4) lit on their
                        words; $2.5 BILLION HAZIRA COMPLEX · RELIANCE, DUBAI EXPO PAGE
    C k=2  lines 46-47  the pipe begins. THE CHAIN at the top: links 1-4 lit, link 5 an empty DASHED slot (1C's style); on
                        "come from crude oil" a chalk arrow MADE FROM runs from the slot back to link 4; on "one link" the
                        slot's "?" is inked pink and breathes, ONE LINK LEFT (pink tag); below, a pressure gauge on the
                        pipe (ILLUSTRATION: unnumbered ticks): JAMNAGAR / GUJARAT on "Jamnagar", the needle swings and 27
                        lands on "twenty-seven" with MILLION TONNES A YEAR; A REFINERY · RELIANCE PETROLEUM (plain type)
    D k=3  lines 48-49  THE PAYOFF of 1C's open question. Left, his statement of 24 Jun 1999 (RECREATION): the chain
                        sentence and "The Reliance group's sole major feedstock will be crude oil." highlighted as he is
                        quoted, "crude oil" underlined in pink chalk; right, 1C's dashed 380 x 380 slot returns (same size,
                        dash and labels: OPEN QUESTION / THE ONE RAW MATERIAL / ANSWERED IN CHAPTER IV) with its pink "?";
                        on "So that was the answer" the camera pushes in on it (zoom 1.3, the page wholly out); on "crude
                        oil" (line 49) a drop of crude falls in and spreads into a glossy dark square, a pink chalk loop
                        round the slot, ANSWERED (pink tag) replaces OPEN QUESTION and CRUDE OIL lands; the camera rests
                        in the 0.9 s pause after the line
    E k=4  lines 50-52  his statement of 13 Jun 2000 (RECREATION): Q_JAMNAGAR highlighted as read ("Rs. 25,000 crore" and
                        "less than 36 months" chalk-underlined); JAMNAGAR · 2000: ₹25,000 CRORE lands on "twenty-five
                        thousand", LESS THAN 36 MONTHS (HIS WORDS) on "under three years", OVER 25% on "quarter" with OF
                        THE COUNTRY'S TOTAL / REFINING CAPACITY (his exact words) and HIS CLAIM · 13 JUN 2000 (pink tag);
                        line 52: THE CHAIN complete along the bottom, every link revealed, each lit on its word ("Yarn,
                        cloth, polyester, petrochemicals, crude"), then the pink arrow along it on "used to buy"
    F k=5  lines 53-54  THE SHAREHOLDER LADDER, ONE FIGURE = 58,000 SHAREHOLDERS (one size and pitch: facts.RUNG_GEOM):
                        1977 · 58,000 = 1 figure; JUN 2000 = 37.9 figures filled from "credited" to land with 22 LAKH on
                        "twenty-two lakh" (≈ 37.9 FIGURES = 22,00,000 ÷ 58,000 · COMPUTED); his 13 Jun 2000 page with his
                        phrase "22 lakh strong family of Reliance shareholders" highlighted and underlined; on line 54 his
                        15 Jun 2001 page is laid over it (the first page's type leaves) with Q_ONE_IN_FOUR highlighted,
                        HIS CLAIM · 15 JUN 2001 (pink tag); four large paper figures, the fourth inked pink and 1 IN 4
                        landing on "one in every four" (ILLUSTRATION OF HIS CLAIM); the rani-pink arrow out LEFT; then
                        scene.py's turn (U4's payoff stamped, the fold down to J5)
Every number comes from ctx.F (facts.py: the stage-3 block). Facts land with Land (no roll); swatches, figures, the gauge's
needle and the crude drop are pictures. Nothing here is added after E(54) + 0.4; scene.py adds the turn.
Rule 4: no typed string repeats 3+ spoken words (quotes live only on their pages; the splits are noted in facts.py).
"""
import kit
from kit import Txt

from items import (ACCENT, ACCENT_DEEP, DIMTXT, INK, MUTE, Arrow, ChainStrip, CrudeDrop, FigureRung, FilamentSpool,
                   GaugeDial, LitTxt, Loop, Pins, Ping, Rule, SpeechPage, SteelPlate, Veil, type_out, wrap_words)

DIM_S = (150, 156, 152)            # laid-out (unlit) type on the steel and the pipe (DIMTXT is too faint there)
SLOT_RGB = (150, 138, 120)         # 1C's dashed slot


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

    def page_h(n, at, size, hs=72, lead=1.62, after=1):
        """the height a SpeechPage needs so that all n set lines (from row `at`) and `after` grey rows fit"""
        return hs * 5.8 + (at + n - 1 + after) * lead * size + 12

    def spread(n, t_a, t_b):
        return [t_a + (t_b - t_a) * j / max(1, n - 1) for j in range(n)]

    def chain(x, y, t_lay, **k):
        return add(ChainStrip(x, y, F.CHAIN_W, t_lay, F.CHAIN_S2, h=F.CHAIN_H, gap=F.CHAIN_GAP, **k))

    # ================================================================ A  Patalganga, 1982: the yarn made (link 3): 41-42
    ax, ay = ctx.st(4, 0)
    t_lay = L(41) - 0.6
    t_82, t_poly, t_fil, t_pat = W(41, "nineteen"), W(41, "polyester"), W(41, "filament"), W(41, "Patalganga")
    t_p2, t_mf, t_pc, t_next = W(42, "Polyester"), W(42, "made from"), W(42, "petrochemicals"), W(42, "next link")
    head(F.PAT_HEAD_S, ax - 1780, ay - 650, t_lay, size=92, align="left")
    Land(ax - 1790, ay - 330, 330, 1982, t_82 - 0.05, fmt=lambda v: F.PAT_YEAR_S, align="left", font="display", track=0.0,
         rgb=ACCENT_DEEP, spin_from=t_lay)
    add(LitTxt(F.PAT_NAME_S, ax - 1780, ay - 160, 110, t_lay, t_pat - 0.05, font="serif", align="left", track=0.02))
    add(LitTxt(F.PAT_STATE_S, ax - 1780, ay - 60, 88, t_lay, t_pat + 0.1, rgb=MUTE, align="left", track=0.05))
    note(F.PAT_SRC_S, ax - 1780, ay + 40, t_lay, size=84, align="left")
    # the spool of filament (on the filament bolt), its strand drawing off on "polyester"
    spx, spy = ax - 90, ay - 350
    add(FilamentSpool(spx, spy, 0.8, t_lay, strand_t=t_poly - 0.1, strand_to=(ax + 520, ay - 170)))
    add(LitTxt(F.POLY_LABELS[0], ax - 560, ay - 10, 120, t_lay, t_poly - 0.05, align="left", track=0.04))
    add(LitTxt(F.POLY_LABELS[1], ax - 560 + tw(F.POLY_LABELS[0], 120) + 50, ay - 10, 100, t_lay, t_fil - 0.05, rgb=MUTE,
               align="left", track=0.05))
    # line 42 as a picture: POLYESTER <- MADE FROM <- PETROCHEMICALS
    xd = ax + 1180
    add(LitTxt(F.POLY_LABELS[0], xd, ay - 560, 110, t_lay, t_p2 - 0.05, font="serif", align="center", track=0.01))
    add(Arrow((xd, ay - 300), (xd, ay - 480), t_mf - 0.1, dur=0.4, width=14, head=60, rgb=INK))
    add(LitTxt(F.MADE_FROM_S, xd + 60, ay - 370, 88, t_lay, t_mf - 0.05, rgb=MUTE, align="left", track=0.06))
    add(LitTxt(F.PETCHEM_S, xd, ay - 190, 96, t_lay, t_pc - 0.05, font="serif", align="center", track=0.01))
    add(LitTxt(F.PAT_NEXT_S, ax + 700, ay - 50, 92, t_lay, t_next - 0.05, rgb=ACCENT_DEEP, align="left", track=0.05))
    add(Arrow((ax + 620, ay - 110), (ax + 690, ay + 95), t_next, dur=0.35, width=14, head=56, rgb=ACCENT))
    # THE CHAIN: link 3 revealed on "1982", lit on "polyester"; link 4's "?" inked on "next link"
    chain(ax, ay + 350, t_lay, reveal=[t_lay, t_lay, t_82 - 0.05, None, None], lit=[t_lay, t_lay, t_poly - 0.05, None, None],
          q_lit=[None, None, None, t_next - 0.05, None])
    frame(L(41) + 0.5, ax - 5, ay + 4, SW, SH, zoom=0.89, rot=0.03, strength=0.24, radius=3300, light=(ax - 1100, ay - 300))
    frame(t_poly + 0.3, ax - 2, ay + 2, SW, SH, zoom=0.895, rot=0.01, strength=0.25, radius=3300, light=(ax - 300, ay - 100))
    frame(L(42) + 0.3, ax, ay + 1, SW, SH, zoom=0.90, rot=-0.01, strength=0.25, radius=3300, light=(ax + 1000, ay - 350))
    frame(t_next + 0.3, ax + 3, ay, SW, SH, zoom=0.905, rot=-0.02, strength=0.25, radius=3300, light=(ax + 700, ay + 150))
    frame(E(42) - 0.15, ax + 6, ay - 2, SW, SH, zoom=0.91, rot=-0.03, strength=0.25, radius=3300, light=(ax + 500, ay + 200))

    # ================================================================ B  Hazira 1991 (link 4); delicensing; 1996-97: 43-45
    bx, by = ctx.st(4, 1)
    t_lay = L(43) - 0.6
    t_91, t_haz, t_guj, t_up = W(43, "nineteen"), W(43, "Hazira"), W(43, "Gujarat"), W(43, "started up")
    t_same, t_scrap, t_lic, t_gov = W(44, "same year"), W(44, "scrapping"), W(44, "licences"), W(44, "government")
    t_97, t_says, t_lrg, t_prod, t_pol = (W(45, "nineteen"), W(45, "Reliance says"), W(45, "largest"), W(45, "producer"),
                                          W(45, "polyester"))
    # left: the stamped steel plate (rows stamped on their words)
    plx, ply = bx - 1220, by - 240
    add(SteelPlate(plx, ply, 1080, 980, t_lay, [
        (F.HAZ_LINK_S, 92, "cond", -420, -340, None, "left", None),
        (F.HAZ_YEAR_S, 300, "display", -420, -50, t_91 - 0.05, "left", "????"),
        (F.HAZ_NAME_S, 150, "serif", -420, 160, t_haz - 0.05, "left", F.HAZ_NAME_S),
        (F.HAZ_STATE_S, 96, "cond", -420, 270, t_guj - 0.05, "left", F.HAZ_STATE_S),
        (F.HAZ_PROD_S, 120, "cond", -420, 410, t_up - 0.05, "left", F.HAZ_PROD_S)]))
    note(F.HAZ_SRC_S, bx - 1760, by + 380, t_lay, size=84, align="left")
    # right: his 2001 page: the delicensing (the only politics)
    pw = 1600
    psize = 72
    plines = wrap_words(res, F.Q_DELICENSING, psize, pw * 0.82, "book")
    ph_ = page_h(len(plines), 1, psize)
    pcy = by - 740 + ph_ / 2
    phi = [(j, t) for j, t in zip(range(len(plines)), spread(len(plines), t_scrap - 0.2, t_lic + 0.1))]
    pg = add(SpeechPage(bx + 950, pcy, pw, ph_, t_lay, plines, size=psize, header=F.AGM01_HEAD_S,
                        footer=F.RECREATION_S, hi=phi, at=1, rows=len(plines) + 2, rot=0.6, hsize=72, sfx=True))
    add(Pins(bx + 950, pcy - ph_ / 2, pw, t_lay, rot=0.6, rgb=(236, 232, 224)))
    underline(pg, plines, "delicensing of industry", t_lic + 0.05, psize)
    add(LitTxt(F.DELIC_TAG_S, bx + 90, pcy - 40, 96, t_lay, t_same - 0.05, rgb=ACCENT_DEEP, align="right", track=0.06,
               dim_rgb=DIM_S))
    # bottom right: 1996-97, Reliance's claim (three strings)
    cx0 = bx - 420
    tag(F.CLAIM_TAG_S, cx0, by + 250, t_says - 0.05, size=90)
    Land(cx0 - 8, by + 590, 220, 1997, t_97 - 0.05, fmt=lambda v: F.POLY97_YEAR_S, align="left", font="display", track=0.0,
         spin_from=t_lay, spin_rgb=DIM_S)
    qx = bx + 470
    add(LitTxt(F.POLY97_CLAIM[0], qx, by + 350, 104, t_lay, t_lrg - 0.1, align="left", track=0.04, dim_rgb=DIM_S))
    add(LitTxt(F.POLY97_CLAIM[1], qx, by + 465, 104, t_lay, t_prod - 0.05, align="left", track=0.04, dim_rgb=DIM_S))
    add(LitTxt(F.POLY97_CLAIM[2], qx, by + 605, 140, t_lay, t_pol - 0.05, font="serif", align="left", track=0.01,
               dim_rgb=DIM_S))
    note(F.POLY97_NOTE_S, cx0, by + 712, t_lay, size=84, align="left")
    frame(L(43) + 0.5, bx - 5, by + 4, SW, SH, zoom=0.89, rot=0.03, strength=0.24, radius=3300, light=(bx - 1100, by - 250))
    frame(t_haz + 0.3, bx - 2, by + 2, SW, SH, zoom=0.895, rot=0.01, strength=0.25, radius=3300, light=(bx - 1100, by - 100))
    frame(L(44) + 0.3, bx, by + 1, SW, SH, zoom=0.90, rot=-0.01, strength=0.25, radius=3300, light=(bx + 950, by - 350))
    frame(t_gov + 0.2, bx + 2, by, SW, SH, zoom=0.90, rot=-0.02, strength=0.25, radius=3300, light=(bx + 900, by - 250))
    frame(L(45) + 0.3, bx + 4, by - 1, SW, SH, zoom=0.905, rot=-0.03, strength=0.25, radius=3300, light=(bx + 500, by + 420))
    frame(E(45) - 0.15, bx + 6, by - 2, SW, SH, zoom=0.91, rot=-0.04, strength=0.25, radius=3300, light=(bx + 500, by + 450))

    # ================================================================ C  one link left; Jamnagar, 27 MTPA (the pipe): 46-47
    cx, cy = ctx.st(4, 2)
    t_lay = L(46) - 0.6
    t_come, t_one = W(46, "come from"), W(46, "One link")
    t_jam, t_ref, t_27, t_mil = W(47, "Jamnagar"), W(47, "refinery"), W(47, "twenty-seven"), W(47, "million")
    head(F.CHAIN_HEAD_S, cx - 1780, cy - 650, t_lay, size=96, align="left")
    ch = chain(cx, cy - 330, t_lay, reveal=[t_lay] * 4 + [None], lit=[t_lay] * 4 + [None],
               q_lit=[None] * 4 + [t_one - 0.05], dashed=[False] * 4 + [True])
    tag(F.ONE_LEFT_S, ch.cx(4) - tw(F.ONE_LEFT_S, 90, "cond", 0.04) / 2 - 60, cy - 740, t_one - 0.05, size=90)
    ya = cy - 30
    add(Arrow((ch.cx(4) - 180, ya), (ch.cx(3) + 180, ya), t_come - 0.05, dur=0.45, width=14, head=60, rgb=INK, chalk=False))
    add(LitTxt(F.MADE_FROM_S, (ch.cx(3) + ch.cx(4)) / 2, ya + 100, 88, t_lay, t_come, rgb=MUTE, align="center", track=0.06,
               dim_rgb=DIM_S))
    # the gauge and Jamnagar
    gx, gy, gr = cx - 1180, cy + 380, 320
    add(GaugeDial(gx, gy, gr, t_lay, t_27 - 0.45, frac=0.80))
    tx0 = cx - 700
    add(LitTxt(F.JAM_NAME_S, tx0, cy + 250, 150, t_lay, t_jam - 0.05, font="serif", align="left", track=0.02, dim_rgb=DIM_S))
    add(LitTxt(F.JAM_STATE_S, tx0 + tw(F.JAM_NAME_S, 150, "serif", 0.02) + 60, cy + 250, 92, t_lay, t_jam + 0.1, rgb=MUTE,
               align="left", track=0.05, dim_rgb=DIM_S))
    Land(tx0 - 8, cy + 520, 300, 27, t_27 - 0.05, fmt=lambda v: F.JAM_27_S, align="left", font="display", track=0.0,
         rgb=ACCENT_DEEP, spin_from=t_lay, spin_rgb=DIM_S)
    add(LitTxt(F.JAM_UNIT_S, tx0 + tw(F.JAM_27_S, 300, "display", 0.0) + 50, cy + 515, 130, t_lay, t_mil - 0.05,
               align="left", track=0.04, dim_rgb=DIM_S))
    add(LitTxt(F.JAM_WHAT_S[0], tx0, cy + 650, 100, t_lay, t_ref - 0.05, align="left", track=0.05, dim_rgb=DIM_S))
    add(LitTxt(F.JAM_WHAT_S[1], tx0 + tw(F.JAM_WHAT_S[0], 100, "cond", 0.05) + 50, cy + 650, 100, t_lay, t_ref + 0.1,
               rgb=MUTE, align="left", track=0.05, dim_rgb=DIM_S))
    note(F.GAUGE_NOTE_S, cx + 1780, cy + 250, t_lay, size=84, align="right")
    note(F.JAM_SRC_S, cx + 1780, cy + 345, t_lay, size=84, align="right")
    frame(L(46) + 0.5, cx - 5, cy + 4, SW, SH, zoom=0.89, rot=0.03, strength=0.24, radius=3300, light=(cx + 500, cy - 300))
    frame(t_one + 0.3, cx - 2, cy + 2, SW, SH, zoom=0.895, rot=0.01, strength=0.25, radius=3300, light=(cx + 1100, cy - 300))
    frame(L(47) + 0.3, cx, cy + 1, SW, SH, zoom=0.90, rot=-0.01, strength=0.25, radius=3300, light=(cx - 500, cy + 350))
    frame(t_27 + 0.3, cx + 3, cy, SW, SH, zoom=0.905, rot=-0.02, strength=0.25, radius=3300, light=(cx - 700, cy + 400))
    frame(E(47) - 0.15, cx + 6, cy - 2, SW, SH, zoom=0.91, rot=-0.03, strength=0.25, radius=3300, light=(cx - 500, cy + 400))

    # ================================================================ D  his 1999 words; THE ANSWER: crude oil: 48-49
    dx, dy = ctx.st(4, 3)
    t_lay = L(48) - 0.6
    t_told, t_grp, t_crude = W(48, "told shareholders"), W(48, "Reliance group's"), W(48, "crude oil")
    t_ans, t_c49 = W(49, "answer"), W(49, "crude oil")
    pw = 1220
    psize = 80                                              # only the sentence he is quoted on (grey rows for the rest)
    plines = wrap_words(res, F.Q_FEEDSTOCK, psize, pw * 0.82, "book")
    ph_ = page_h(len(plines), 3, psize, after=2)
    pcy = dy - 745 + ph_ / 2
    assert pcy + ph_ / 2 < dy + 730, ph_
    phi = [(j, t) for j, t in zip(range(len(plines)), spread(len(plines), t_grp - 0.2, t_crude - 0.25))]
    pg = add(SpeechPage(dx - 1170, pcy, pw, ph_, t_lay, plines, size=psize, header=F.AGM99_HEAD_S,
                        footer=F.RECREATION_S, hi=phi, at=3, rows=len(plines) + 5, rot=-0.5, hsize=72, sfx=True))
    add(Pins(dx - 1170, pcy - ph_ / 2, pw, t_lay, rot=-0.5, rgb=(236, 232, 224)))
    underline(pg, plines, "crude oil", t_crude + 0.05, psize)
    # the open question of 1C: the same slot (380 x 380, dashed), the same labels
    sx, sy = dx + 330, dy - 220
    head("THE QUESTION FROM THE START", dx + 140, dy - 650, t_lay, size=96, align="left", t_out=L(49) - 0.1)
    add(Loop(sx - 190, sy - 190, sx + 190, sy + 190, t_lay, radii=(30, 30, 30, 30), width=10, rgb=SLOT_RGB, dur=0.01,
             dash=(34, 22), chalk=False))
    add(Txt("?", sx, sy + 120, 330, t_lay, rgb=ACCENT_DEEP, font="display", track=0.0, z=40, t_out=t_c49 - 0.35))
    lx = sx + 290
    add(LitTxt(F.LOOP_LABELS_S[0], lx, sy - 130, 100, t_lay, t_lay, rgb=ACCENT_DEEP, align="left", track=0.08,
               t_out=t_c49 - 0.62))
    tag(F.ANSWER_TAG_S, lx, sy - 130 - 100 * 0.95, t_c49 + 0.05, size=96)
    add(LitTxt(F.LOOP_LABELS_S[1], lx, sy + 10, 120, t_lay, t_lay, align="left", track=0.04, max_w=1160))
    add(LitTxt(F.LOOP_LABELS_S[2], lx, sy + 130, 92, t_lay, t_lay, rgb=MUTE, align="left", track=0.06,
               t_out=t_c49 - 0.62))
    add(CrudeDrop(sx, sy, 330, t_c49 - 0.05))
    add(Loop(sx - 235, sy - 235, sx + 235, sy + 235, t_c49 + 0.25, radii=(50, 50, 50, 50), width=16, rgb=ACCENT, dur=0.45))
    add(Ping(sx, sy, t_c49 + 0.2, r=150, sfx=False))
    wans = kit.text_width(res, F.ANSWER_S, 240, "display", 0.0)
    add(Rule((sx - 190, dy + 285), (sx - 190 + wans, dy + 285), t_lay, dur=0.01, width=10, rgb=SLOT_RGB, dash=(34, 22),
             t_out=t_c49 - 0.2))                            # the blank the answer will fill (1C's dash)
    add(Txt(F.ANSWER_S, sx - 190, dy + 250, 240, t_c49 + 0.05, rgb=INK, font="display", track=0.0, align="left"))
    add(Txt(F.ANSWER_SRC_S, sx - 190, dy + 370, 84, t_c49 + 0.35, rgb=MUTE, track=0.05, align="left"))
    frame(L(48) + 0.5, dx - 5, dy + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3300, light=(dx - 1100, dy - 150))
    frame(t_told + 0.2, dx - 2, dy + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3300, light=(dx - 1150, dy))
    frame(t_crude + 0.2, dx, dy + 1, SW, SH, zoom=0.90, rot=0.0, strength=0.25, radius=3300, light=(dx - 1100, dy + 200))
    frame(L(49) + 0.05, dx + 2, dy, SW, SH, zoom=0.902, rot=0.0, strength=0.25, radius=3300, light=(dx + 300, dy - 150))
    bw_, bh_ = 1610, 880                                     # the push-in: the slot, its labels and the answer (page wholly out)
    bcx, bcy = dx + 915, dy + 0
    frame(t_ans + 0.35, bcx, bcy, bw_, bh_, zoom=1.30, rot=0.0, strength=0.26, radius=2200, light=(sx, sy))
    frame(t_c49 - 0.1, bcx + 3, bcy - 2, bw_, bh_, zoom=1.31, rot=0.01, strength=0.26, radius=2200, light=(sx, sy))
    frame(E(49) + 0.3, bcx + 6, bcy - 4, bw_, bh_, zoom=1.325, rot=0.02, strength=0.26, radius=2200, light=(sx, sy + 150))

    # ================================================================ E  Jamnagar complete; the chain complete: 50-52
    ex, ey = ctx.st(4, 4)
    t_lay = L(50) - 0.6
    t_rep, t_25, t_under, t_three = W(50, "reported"), W(50, "twenty-five thousand"), W(50, "under"), W(50, "three years")
    t_quarter = W(51, "quarter")
    t_links = [W(52, "Yarn"), W(52, "cloth"), W(52, "polyester"), W(52, "petrochemicals"), W(52, "crude")]
    t_used = W(52, "used to buy")
    pw = 1500
    psize = 64
    plines = wrap_words(res, F.Q_JAMNAGAR, psize, pw * 0.82, "book")
    ph_ = page_h(len(plines), 0, psize, after=0)
    pcy = ey - 745 + ph_ / 2
    assert pcy + ph_ / 2 < ey + 120, ph_
    phi = [(j, t) for j, t in zip(range(len(plines)), spread(len(plines), t_rep - 0.2, t_three - 0.1))]
    pg = add(SpeechPage(ex - 1780 + pw / 2, pcy, pw, ph_, t_lay, plines, size=psize, header=F.AGM00_HEAD_S,
                        footer=F.RECREATION_S, hi=phi, at=0, rows=len(plines), rot=-0.6, hsize=72, sfx=True))
    add(Pins(ex - 1780 + pw / 2, pcy - ph_ / 2, pw, t_lay, rot=-0.6, rgb=(236, 232, 224)))
    underline(pg, plines, "Rs. 25,000 crore", t_25 + 0.05, psize)
    underline(pg, plines, "less than 36 months", t_three - 0.15, psize)
    rx = ex - 1780 + pw + 110
    head(F.JAM_DONE_HEAD_S, rx, ey - 660, t_lay, size=96, align="left")
    Land(rx - 10, ey - 440, 260, 25000, t_25 - 0.05, fmt=lambda v: F.JAM_COST_NUM_S, align="left", font="display",
         track=0.0, rgb=ACCENT_DEEP, spin_from=t_lay, spin_rgb=DIM_S)
    add(LitTxt(F.JAM_COST_UNIT_S, rx + tw(F.JAM_COST_NUM_S, 260, "display", 0.0) + 40, ey - 445, 120, t_lay, t_25,
               align="left", track=0.06, dim_rgb=DIM_S))
    Land(rx - 4, ey - 300, 110, 36, t_under - 0.05, fmt=lambda v: F.MONTHS_S, align="left", track=0.04,
         spin_from=t_lay, spin_rgb=DIM_S)
    add(LitTxt(F.MONTHS_NOTE_S, rx + tw(F.MONTHS_S, 110) + 50, ey - 302, 84, t_lay, t_under + 0.1, rgb=MUTE, align="left",
               track=0.05, dim_rgb=DIM_S))
    Land(rx - 8, ey - 90, 200, 25, t_quarter - 0.05, fmt=lambda v: F.SHARE_BIG_S, align="left", font="display", track=0.0,
         rgb=ACCENT_DEEP, spin_from=t_lay, spin_rgb=DIM_S)
    sx2 = rx + tw(F.SHARE_BIG_S, 200, "display", 0.0) + 70
    tag(F.SHARE_TAG_S, sx2, ey - 235, t_quarter - 0.05, size=86)
    add(LitTxt(F.SHARE_REST_S.rsplit(" ", 2)[0], sx2, ey - 40, 84, t_lay, t_quarter + 0.05, align="left", track=0.05,
               dim_rgb=DIM_S))
    add(LitTxt(" ".join(F.SHARE_REST_S.rsplit(" ", 2)[1:]), sx2, ey + 50, 84, t_lay, t_quarter + 0.15, align="left",
               track=0.05, dim_rgb=DIM_S))
    ch = chain(ex, ey + 370, t_lay, reveal=[t_lay] * 5, lit=[t - 0.03 for t in t_links])
    ya = ey + 370 + F.CHAIN_H / 2 + 70
    add(Arrow((ch.cx(0) - 150, ya), (ch.cx(4) + 150, ya), t_used - 0.15, dur=0.7, width=20, head=80, rgb=ACCENT))
    frame(L(50) + 0.7, ex - 5, ey + 4, SW, SH, zoom=0.89, rot=0.03, strength=0.24, radius=3300, light=(ex - 1100, ey - 350))
    frame(t_25 + 0.3, ex - 2, ey + 2, SW, SH, zoom=0.895, rot=0.01, strength=0.25, radius=3300, light=(ex + 200, ey - 450))
    frame(L(51) + 0.3, ex, ey + 1, SW, SH, zoom=0.90, rot=-0.01, strength=0.25, radius=3300, light=(ex + 300, ey - 100))
    frame(L(52) + 0.2, ex + 2, ey, SW, SH, zoom=0.90, rot=-0.02, strength=0.25, radius=3300, light=(ex, ey + 350))
    frame(t_links[4] + 0.3, ex + 4, ey - 1, SW, SH, zoom=0.905, rot=-0.03, strength=0.25, radius=3300, light=(ex, ey + 380))
    frame(E(52) - 0.15, ex + 6, ey - 2, SW, SH, zoom=0.91, rot=-0.04, strength=0.25, radius=3300, light=(ex, ey + 400))

    # ================================================================ F  the shareholder ladder; one in four: 53-54
    fx, fy = ctx.st(4, 5)
    t_lay = L(53) - 0.6
    t_cred, t_called, t_22, t_sh = W(53, "credited"), W(53, "called"), W(53, "twenty-two"), W(53, "shareholders")
    t_claimed, t_one, t_rsh = W(54, "claimed"), W(54, "one in every four"), W(54, "Reliance shareholder")
    G = F.RUNG_GEOM
    s_, px_, py_, rows_ = G["s"], G["px"], G["py"], G["rows"]
    add(LitTxt(F.UNIT_HOLDERS, fx - 1780, fy - 660, 96, t_lay, t_lay, rgb=ACCENT_DEEP, align="left", track=0.05))
    x0 = fx - 1180
    r77, r00 = fy - 470, fy - 230
    add(FigureRung(x0, r77, F.FIG_1977, rows_, s_, px_, py_, t_lay, t_lay + 0.1, t_lay + 0.3, seed=1))
    add(LitTxt(F.RUNG_1977[0], fx - 1780, r77 + 30, 100, t_lay, t_lay, align="left", track=0.05, dim_rgb=DIM_S))
    add(LitTxt(F.RUNG_1977[1], fx - 1780 + tw(F.RUNG_1977[0], 100, "cond", 0.05) + 40, r77 + 30, 84, t_lay, t_lay,
               rgb=MUTE, align="left", track=0.05, dim_rgb=DIM_S))
    add(Rule((fx - 1780, r00 - 95), (fx + 100, r00 - 95), t_lay, dur=0.01, width=4, rgb=DIM_S))
    add(FigureRung(x0, r00, F.FIG_2000, rows_, s_, px_, py_, t_lay, t_cred - 0.1, t_22 - 0.05, seed=7))
    add(LitTxt(F.RUNG_2000[0], fx - 1780, r00 + 30, 100, t_lay, t_cred, align="left", track=0.05, dim_rgb=DIM_S))
    Land(fx - 1784, r00 + 125, 110, 22, t_22 - 0.05, fmt=lambda v: F.RUNG_2000[1], align="left", rgb=ACCENT_DEEP,
         spin_from=t_lay, spin_rgb=DIM_S, track=0.04)
    fn = F.FIG_2000_S.split(" · ", 1)
    add(LitTxt(fn[0], x0, r00 + py_ + 140, 84, t_lay, t_22 + 0.1, rgb=MUTE, align="left", track=0.05, dim_rgb=DIM_S))
    add(LitTxt("= " + fn[1], x0, r00 + py_ + 230, 84, t_lay, t_22 + 0.2, rgb=MUTE, align="left", track=0.05, dim_rgb=DIM_S))
    # his pages: 13 Jun 2000 (his phrase, line 53), then 15 Jun 2001 laid over it (his claim, line 54)
    pw = 1540
    psize = 74
    t_swap = L(54) - 0.15
    alines = wrap_words(res, F.Q_22LAKH, psize, pw * 0.82, "book")
    blines = wrap_words(res, F.Q_ONE_IN_FOUR, psize, pw * 0.82, "book")
    ph_ = page_h(max(len(alines), len(blines)), 1, psize)
    pcy = fy - 735 + ph_ / 2
    ahi = [(j, t) for j, t in zip(range(len(alines)), spread(len(alines), t_called - 0.3, t_sh - 0.1))]
    pa = add(type_out(SpeechPage(fx + 990, pcy, pw, ph_, t_lay, alines, size=psize, header=F.AGM00_HEAD_S,
                                 footer=F.RECREATION_S, hi=ahi, at=1, rows=len(alines) + 2, rot=-0.6, hsize=72,
                                 sfx=True), t_swap, 0.3))
    add(Pins(fx + 990, pcy - ph_ / 2, pw, t_lay, rot=-0.6, rgb=(236, 232, 224), t_out=t_swap))
    for u_ in underline(pa, alines, "22 lakh strong family", t_22 + 0.05, psize):
        u_.t_out = t_swap - 0.3
    bhi = [(j, t) for j, t in zip(range(len(blines)), spread(len(blines), t_one - 0.3, t_rsh))]
    pb = add(SpeechPage(fx + 1010, pcy + 30, pw, ph_, t_swap - 0.05, blines, size=psize, header=F.AGM01_HEAD_S,
                        footer=F.RECREATION_S, hi=bhi, at=1, rows=len(blines) + 2, rot=0.9, hsize=72, sfx=True, z=32))
    add(Pins(fx + 1010, pcy + 30 - ph_ / 2, pw, t_swap - 0.05, rot=0.9, rgb=(236, 232, 224), z=36))
    tag(F.ONE_IN_FOUR_TAG_S, fx + 260, fy + 400, t_claimed - 0.05, size=86)
    # one in four, as a picture of his claim
    for k in range(4):
        add(FigureRung(fx - 1650 + k * 230, fy + 430, 1, 1, 190, 230, 200, t_lay, t_one - 0.5 + 0.1 * k,
                       t_one - 0.4 + 0.1 * k, seed=11 + k))
    add(FigureRung(fx - 1650 + 3 * 230, fy + 430, 1, 1, 190, 230, 200, t_one - 0.05, t_one - 0.05, t_one + 0.1,
                   rgb=ACCENT, z=25))
    Land(fx - 760, fy + 520, 240, 1, t_one - 0.05, fmt=lambda v: F.ONE_IN_FOUR_S, align="left", font="display", track=0.0,
         rgb=ACCENT_DEEP, spin_from=t_lay, spin_rgb=DIM_S)
    note(F.ONE_IN_FOUR_NOTE_S, fx - 1780, fy + 610, t_lay, size=84, align="left")
    add(Arrow((fx - 1450, fy + 700), (fx - 2500, fy + 700), E(54) - 0.05, dur=0.5, width=20, head=80, rgb=ACCENT))
    add(Veil(board, fx - 1900, fy - 900, fx + 1900, fy + 900, E(54) + 0.05, strength=0.30))
    frame(L(53) + 0.5, fx - 5, fy + 4, SW, SH, zoom=0.89, rot=0.03, strength=0.24, radius=3300, light=(fx - 800, fy - 300))
    frame(t_22 + 0.3, fx - 2, fy + 2, SW, SH, zoom=0.895, rot=0.01, strength=0.25, radius=3300, light=(fx - 600, fy - 200))
    frame(L(54) + 0.3, fx, fy + 1, SW, SH, zoom=0.90, rot=-0.01, strength=0.25, radius=3300, light=(fx + 900, fy - 150))
    frame(t_one + 0.3, fx + 3, fy, SW, SH, zoom=0.905, rot=-0.02, strength=0.25, radius=3300, light=(fx - 500, fy + 300))
    frame(E(54) - 0.15, fx + 6, fy - 2, SW, SH, zoom=0.91, rot=-0.03, strength=0.25, radius=3300, light=(fx - 300, fy + 300))
