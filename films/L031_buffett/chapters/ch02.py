"""Chapter 2  II · THE ENGINE  (lines 21-33: the textile years, his verdicts, National Indemnity, float, 1965-1970).
Storey 2 (y = -2,700), travelled RIGHT -> LEFT: looms 2A..2F at x = 27,000, 21,600 ... 0 (2A sits 5,400 px left of J2).

Looms (ctx.st(2, k), k = 0..5 in visiting order):
    A k=0  line 21      THE TEXTILE YEARS: 18 YEARS lands on "eighteen" (?? before), YEARS / OF STRUGGLE light; right,
                        1D's 14 mill icons return (9 dark: 1955-1962: 9 OF 14 SHUT) over a TALLY scratched on the cloth,
                        18 strokes (ONE STROKE = ONE YEAR) drawn one by one through the line
    B k=1  lines 22-24  HIS VERDICTS: the 2024 letter page (RECREATION, his last annual letter: Q_MISTAKE_2024 typed, each
                        line highlighted as it is read, the "mistake" line on "mistake"); right, $200 BILLION lands on
                        "two hundred" (HIS 2010 WHAT-IF tag, NOT AN ACCOUNTING LOSS, CNBC · 18 OCT 2010); two bars:
                        BERKSHIRE, OCT 2010 (solid) and ×2 · HIS WHAT-IF (the same solid half + a dashed, hatched half that
                        grows on "twice"), the dashed half bracketed THE $200 BILLION. Never an accounting loss; the NICO
                        "$100 billion" mistake is not used.
    C k=2  lines 25-26  1967 · INSURANCE: NATIONAL / INDEMNITY light on "National", WITH NATIONAL FIRE & MARINE, $8.6
                        MILLION on "eight"; a stopwatch whose cobalt quarter sweeps to 15 on "fifteen" (15 MINUTES lands);
                        the contract: a full page and a half page of grey rows only (RECREATION, no words), 1½ PAGES on
                        "page"; NO LAWYERS stamped in ink on "lawyer"
    D k=3  lines 27-30  FLOAT (an ILLUSTRATION): the camera arrives wide (the windows' sky takes its first grey on
                        "float": scene.py's key) as FLOAT lands; a big spool: PREMIUMS IN · NOW (the top thread runs in on
                        "up front", the winding rises), CLAIMS OUT · LATER (the bottom thread runs out on "later"), HELD IN
                        BETWEEN, and on "invests" the winding turns COBALT and INVESTED lights; then the camera pushes in
                        on the 2021 letter page (RECREATION: Q_FLOAT_2021 highlighted line by line)
    E k=4  lines 31-32  ONE BOBBIN = $1 BILLION (the unit of II-VI, introduced): one big bobbin; a brass loupe over its
                        foot shows ONE WRAP of cobalt thread on "nineteen" ($19 MILLION · 1967 = 0.019 OF A BOBBIN) and a
                        second wrap on "thirty-nine" ($39 MILLION · 1970 = 0.039); ×2.05 · COMPUTED on "doubled"
    F k=5  line 33      right to left (the storey's direction): THE MILL (a lit mill icon, TEXTILES, 1970), THE
                        FLOAT (the bobbin, $39 MILLION · 1970) whose cobalt thread runs left on "money" into a brass plate
                        NEXT BUY / ? that is polished and pinged on "buy"; the cobalt arrow out LEFT, the loom sinks back
                        (Veil); then scene.py's turn (U2, the climb to J3).
Every number comes from ctx.F (facts.py: stage 1's FILM BLOCK + the stage-2 block). Facts land with Land (no roll);
tally strokes, windings and bars are pictures. Nothing here is added after E(33) + 0.4; scene.py adds the turn.
Rule 4: no typed string repeats 3+ spoken words (the quotes are on their typed pages only).
"""
import math

import kit
from kit import Donut, Txt  # noqa: F401

from items import (COBALT, COBALT_DEEP, DIMTXT, INK, MUTE, Arrow, Bar, Bobbins, BrassPlate, Bracket, Clips, Dial,
                   FloatSpool, InkStamp, LetterPage, LitTxt, Loupe, MillIcons, Ping, Tally, Veil, wrap_words)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note = ctx.add, ctx.frame, ctx.head, ctx.note

    def Land(*a, **k):
        return add(ctx.Land(*a, **k))
    SW, SH = ctx.SW, ctx.SH
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731

    def tag(text, x, y, t, size=84, rgb=COBALT):
        """a cobalt tag (TOP-LEFT at x, y), light type"""
        tg = kit.Tag(text, 0, 0, size, t, rgb=rgb, text_rgb=(248, 246, 238))
        tg.x = x + tg.width(res) / 2
        tg.y = y
        return add(tg)

    def spread(lines, t_a, t_b):
        """highlight times for typed lines, spread over t_a .. t_b by their character offsets"""
        n = sum(len(s_) + 1 for s_ in lines)
        out, k = [], 0
        for i, s_ in enumerate(lines):
            out.append((i, t_a + (t_b - t_a) * k / n))
            k += len(s_) + 1
        return out

    # ================================================================ A  the textile years: line 21
    ax, ay = ctx.st(2, 0)
    t_lay = L(21) - 0.6
    t_18, t_66, t_str, t_tex = W(21, "eighteen"), W(21, "sixty-six"), W(21, "struggled"), W(21, "textile")
    head("THE TEXTILE YEARS", ax - 1760, ay - 650, t_lay, align="left")
    lx = ax - 1760
    Land(lx - 20, ay + 420, 820, F.STRUGGLE_YEARS, t_18 - 0.05, fmt=lambda v: str(F.STRUGGLE_YEARS), align="left",
         rgb=COBALT_DEEP, font="slab", spin_from=t_lay, track=0.0)
    yx = lx + tw("18", 820, "slab", 0.0) + 60
    add(LitTxt("YEARS", yx, ay + 120, 220, t_lay, t_18, align="left", track=0.04))
    add(LitTxt("OF STRUGGLE", yx, ay + 300, 130, t_lay, t_str - 0.05, align="left", track=0.06))
    note("AFTER 1966  ·  BERKSHIRE HATHAWAY 2014 LETTER", lx, ay + 600, t_lay, align="left", size=74)
    rx = ax + 60
    dark = [None] * 5 + [t_lay - 1.0] * 9
    add(MillIcons(rx + 70, ay - 400, 14, 119, 100, t_lay, dark=dark))
    note(F.SHUT_1962_S, rx, ay - 280, t_lay, align="left", size=74)
    n = F.STRUGGLE_YEARS
    t_a, t_b = t_18 + 0.45, t_tex + 0.25
    times = [t_a + (t_b - t_a) * i / (n - 1) for i in range(n)]
    tal = add(Tally(rx + 90, ay - 130, times, h=430, pitch=84, gap=130, width=20, t_in=t_lay))
    y0_, y1_ = F.STRUGGLE_ENDS
    add(LitTxt(str(y0_), rx + 90, ay + 420, 92, t_lay, times[0], track=0.04))
    add(LitTxt(str(y1_), tal.right(), ay + 420, 92, t_lay, times[-1], track=0.04))
    note(F.UNIT_YEAR, rx, ay + 600, t_lay, align="left", size=78, rgb=COBALT_DEEP)
    frame(L(21) + 0.45, ax - 6, ay + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(ax - 1000, ay))
    frame(t_str, ax - 2, ay + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.27, radius=3200, light=(ax + 800, ay - 50))
    frame(E(21) - 0.15, ax + 3, ay, SW, SH, zoom=0.90, rot=0.02, strength=0.27, radius=3100, light=(ax + 800, ay))

    # ================================================================ B  his verdicts: lines 22-24
    bx, by = ctx.st(2, 1)
    t_lay = L(22) - 0.6
    t_mis = W(22, "mistake")
    t_200, t_ins, t_brk, t_twice = W(23, "two hundred"), W(24, "insurance"), W(24, "Berkshire"), W(24, "twice")
    pw, ph_ = 1340, 1500
    plines = wrap_words(res, F.Q_MISTAKE_2024, 76, pw * 0.82)
    hi = spread(plines, W(22, "Sixty") + 0.05, W(22, "decades") + 0.1)
    hi = [(i, t_mis - 0.1 if "mistake" in s_ else th) for (i, th), s_ in zip(hi, plines)]
    hi = [(i, max(th, hi[i - 1][1] + 0.12) if i else th) for i, th in hi]
    px, py = bx - 1060, by + 30
    add(LetterPage(px, py, pw, ph_, t_lay, plines, size=76, header="BERKSHIRE · 2024 LETTER · 22 FEB 2025",
                   footer="RECREATION · HIS LAST ANNUAL LETTER", hi=hi, at=3, rows=12, rot=-0.8, hsize=70))
    add(Clips(px, py - ph_ / 2, pw, t_lay, rot=-0.8))
    x0 = bx - 120
    head("HIS 2010 ESTIMATE", x0, by - 650, t_lay, align="left")
    Land(x0, by - 360, 220, F.MISTAKE_2010 / 1e9, t_200 - 0.05, fmt=lambda v: F.MISTAKE_2010_S, align="left",
         rgb=COBALT_DEEP, font="slab", spin_from=t_lay, track=0.01)
    tag(F.WHATIF_S, x0, by - 280, t_200 + 0.3, size=80)
    add(LitTxt(F.WHATIF_NOTE, x0 + tw(F.WHATIF_S, 80, "cond", 0.06) + 120, by - 197, 84, t_lay, t_200 + 0.3, align="left",
               track=0.06))
    note(F.SRC_CNBC10, x0, by - 90, t_lay, align="left", size=74)
    bl = 800
    add(LitTxt("BERKSHIRE, OCT 2010", x0, by + 120, 92, t_lay, t_brk, align="left", track=0.06))
    add(Bar(x0, by + 205, bl, 110, t_lay, t_brk, rgb=(92, 86, 84), dur=0.5))
    Land(x0, by + 400, 92, F.WHATIF_MULT, t_twice - 0.05, fmt=lambda v: F.WHATIF_X2_S, align="left", rgb=COBALT_DEEP,
         spin_from=t_lay, track=0.06)
    add(Bar(x0, by + 485, 2 * bl, 110, t_lay, t_twice, rgb=(92, 86, 84), dashed=True, frac0=0.5, t_solid=t_brk, dur=0.6))
    add(Bracket(x0 + bl + 10, x0 + 2 * bl - 10, by + 575, t_twice + 0.3, tick=-36, width=10, sfx=False))
    Land(x0 + 1.5 * bl, by + 690, 88, F.MISTAKE_2010 / 1e9, t_twice + 0.3, fmt=lambda v: F.WHATIF_GAP_S, rgb=COBALT_DEEP,
         spin_from=t_lay, track=0.05)
    frame(L(22) + 0.45, bx - 6, by + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.27, radius=3200, light=(bx - 1060, by - 200))
    frame(t_mis + 0.3, bx - 3, by + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.28, radius=3100, light=(bx - 1060, by + 150))
    frame(L(23) + 0.35, bx, by, SW, SH, zoom=0.897, rot=0.0, strength=0.27, radius=3200, light=(bx + 600, by - 300))
    frame(t_200 + 0.3, bx + 2, by, SW, SH, zoom=0.90, rot=0.01, strength=0.28, radius=3100, light=(bx + 700, by - 280))
    frame(t_ins, bx + 3, by - 1, SW, SH, zoom=0.90, rot=0.02, strength=0.28, radius=3100, light=(bx + 700, by + 100))
    frame(t_twice + 0.3, bx + 5, by - 2, SW, SH, zoom=0.905, rot=0.03, strength=0.28, radius=3100, light=(bx + 800, by + 400))
    frame(E(24) - 0.15, bx + 7, by - 2, SW, SH, zoom=0.906, rot=0.04, strength=0.28, radius=3100, light=(bx + 800, by + 400))

    # ================================================================ C  National Indemnity, 1967: lines 25-26
    cx, cy = ctx.st(2, 2)
    t_lay = L(25) - 0.6
    t_nat, t_86 = W(25, "National"), W(25, "eight")
    t_15, t_page, t_law = W(26, "fifteen"), W(26, "page"), W(26, "lawyer")
    c1 = cx - 1760
    head("1967  ·  INSURANCE", c1, cy - 650, t_lay, align="left")
    add(LitTxt("NATIONAL", c1, cy - 400, 190, t_lay, t_nat - 0.05, align="left", track=0.02, font="slab"))
    add(LitTxt("INDEMNITY", c1, cy - 200, 190, t_lay, t_nat + 0.1, align="left", track=0.02, font="slab"))
    note(F.NICO_ALSO_S, c1, cy - 85, t_lay, align="left", size=76)
    Land(c1, cy + 230, 200, F.NICO_PRICE / 1e6, t_86 - 0.05, fmt=lambda v: F.NICO_S, align="left", rgb=COBALT_DEEP,
         font="slab", spin_from=t_lay, max_w=1180, track=0.01)
    add(LitTxt("THE PRICE", c1, cy + 360, 100, t_lay, t_86, align="left", track=0.08))
    note("BERKSHIRE HATHAWAY 2014", c1, cy + 470, t_lay, align="left", size=74)
    note("AND 2021 LETTERS", c1, cy + 560, t_lay, align="left", size=74)
    dxl, dyl = cx + 60, cy - 160
    add(Dial(dxl, dyl, 330, t_lay, t_15 - 0.25, minutes=F.NICO_DEAL_MINUTES, dur=0.55))
    Land(dxl, cy + 390, 170, F.NICO_DEAL_MINUTES, t_15 - 0.05, fmt=lambda v: F.NICO_MIN_S, rgb=INK, spin_from=t_lay)
    add(LitTxt("TO AGREE", dxl, cy + 500, 92, t_lay, t_15 + 0.1, track=0.08))
    p1x, p1y = cx + 1190, cy - 250
    add(LetterPage(p1x, p1y, 780, 960, t_lay, [], size=66, rows=14, rot=-2.2, hsize=60))
    add(LetterPage(p1x + 150, cy + 250, 780, 470, t_lay, [], size=66, rows=6, rot=2.6, hsize=60, footer="RECREATION"))
    Land(p1x + 60, cy + 690, 120, F.CONTRACT_PAGES, t_page - 0.05, fmt=lambda v: F.CONTRACT_S, rgb=INK, spin_from=t_lay,
         track=0.05)
    add(Ping(p1x + 60, cy + 640, t_page + 0.05, r=200, sfx=False))
    add(InkStamp(F.NO_LAWYER_S, p1x + 140, cy + 230, 104, t_law - 0.05, rot=-8))
    frame(L(25) + 0.45, cx - 6, cy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(cx - 1150, cy - 250))
    frame(t_86 + 0.25, cx - 3, cy + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.27, radius=3200, light=(cx - 1150, cy + 150))
    frame(t_15 + 0.2, cx, cy, SW, SH, zoom=0.90, rot=0.0, strength=0.28, radius=3100, light=(cx + 60, cy - 100))
    frame(t_page + 0.15, cx + 3, cy, SW, SH, zoom=0.90, rot=0.02, strength=0.28, radius=3100, light=(cx + 1150, cy - 50))
    frame(E(26) - 0.15, cx + 6, cy - 2, SW, SH, zoom=0.905, rot=0.04, strength=0.28, radius=3100, light=(cx + 1150, cy + 200))

    # ================================================================ D  float (an ILLUSTRATION): lines 27-30
    dx, dy = ctx.st(2, 3)
    t_lay = L(27) - 0.6
    t_float = W(27, "float")
    t_up, t_later = W(28, "up front"), W(28, "later")
    t_betw, t_inv = W(29, "between"), W(29, "invests")
    c1 = dx - 1760
    add(LitTxt("FLOAT", c1, dy - 440, 300, t_lay, t_float - 0.05, align="left", track=0.02, font="slab", rgb=COBALT_DEEP))
    add(Ping(c1 + tw("FLOAT", 300, "slab", 0.02) / 2, dy - 540, t_float, r=320, sfx=False))
    note(F.ILLUSTRATION, c1, dy - 335, t_lay, align="left", size=74)
    add(LitTxt("PREMIUMS IN  ·  NOW", c1, dy - 205, 116, t_lay, t_up - 0.1, align="left", track=0.04))
    add(LitTxt("HELD IN BETWEEN", c1, dy + 90, 110, t_lay, t_betw, align="left", track=0.05))
    add(LitTxt("INVESTED", c1, dy + 250, 130, t_lay, t_inv - 0.05, align="left", track=0.05, rgb=COBALT_DEEP))
    add(LitTxt("CLAIMS OUT  ·  LATER", c1, dy + 565, 116, t_lay, t_later - 0.1, align="left", track=0.04))

    def level(t, a_=t_up, b_=t_later):
        if t < a_:
            return 0.06
        u = kit.clamp((t - a_) / 1.3)
        lv = 0.06 + 0.60 * (u * u * (3 - 2 * u))
        if t > b_:
            v = kit.clamp((t - b_) / 2.0)
            lv += 0.06 * v
        return lv + 0.008 * math.sin(t * 2.3) * kit.clamp((t - a_) / 2.0)
    sp_x = dx - 380
    add(FloatSpool(sp_x, dy + 60, 560, 1280, t_lay, level, t_up - 0.15, t_later - 0.15, t_inv - 0.1,
                   in_y=dy - 130, out_y=dy + 420, x_end=c1))
    pw, ph_ = 1400, 1300
    flines = wrap_words(res, F.Q_FLOAT_2021, 80, pw * 0.82)
    fpx, fpy = dx + 1040, dy + 20
    fhi = [(0, W(30, "money") - 0.05), (1, W(30, "invest") - 0.05), (2, W(30, "belong") - 0.05)][:len(flines)]
    add(LetterPage(fpx, fpy, pw, ph_, t_lay, flines, size=80, header="BERKSHIRE · 2021 LETTER · 26 FEB 2022",
                   footer="RECREATION · ONLY THE PUBLISHED WORDS", hi=fhi, at=3, rows=11, rot=0.8, hsize=70))
    add(Clips(fpx, fpy - ph_ / 2, pw, t_lay, rot=0.8))
    frame(L(27) + 0.45, dx, dy + 10, SW, SH, zoom=0.74, rot=-0.06, strength=0.15, radius=4300, light=(dx - 900, dy - 300))
    frame(t_float + 0.4, dx - 2, dy + 8, SW, SH, zoom=0.775, rot=-0.04, strength=0.18, radius=4000, light=(dx - 1100, dy - 400))
    frame(L(28) + 0.35, dx - 4, dy + 4, SW, SH, zoom=0.89, rot=-0.02, strength=0.26, radius=3200, light=(dx - 900, dy - 150))
    frame(t_later + 0.2, dx - 2, dy + 2, SW, SH, zoom=0.895, rot=0.0, strength=0.27, radius=3200, light=(dx - 900, dy + 350))
    frame(t_inv + 0.2, dx, dy, SW, SH, zoom=0.90, rot=0.02, strength=0.28, radius=3100, light=(dx - 600, dy + 150))
    ctx.cam(W(30, "money") - 0.45, fpx - 20, fpy + 10, 1.18, 0.3, radius=1800, strength=0.3)
    ctx.cam(E(30) - 0.15, fpx - 12, fpy + 10, 1.19, 0.4, radius=1800, strength=0.3)

    # ================================================================ E  ONE BOBBIN = $1 BILLION: lines 31-32
    ex, ey = ctx.st(2, 4)
    t_lay = L(31) - 0.6
    t_19, t_1970, t_dbl, t_39 = W(31, "nineteen"), W(32, "nineteen"), W(32, "doubled"), W(32, "thirty-nine")
    head(F.UNIT_BILLION, ex - 1760, ey - 640, t_lay, align="left", rgb=COBALT_DEEP, size=124)
    bbx, bby, bbw, bbh = ex - 1180, ey + 70, 470, 1060
    add(Bobbins(bbx, bby, 1, 1, 0, 0, bbw, bbh, t_lay,
                lit=lambda t, a_=t_19, b_=t_39: (F.FLOAT_BOB[1967] * kit.clamp((t - a_ + 0.1) / 0.3) +
                                                 (F.FLOAT_BOB[1970] - F.FLOAT_BOB[1967]) * kit.clamp((t - b_ + 0.1) / 0.3))))
    note("ONE BOBBIN", bbx, bby + bbh / 2 + 110, t_lay, size=76, rgb=MUTE)
    foot = bby + bbh / 2 - bbh * 0.13 - 14
    add(Loupe(ex - 370, ey + 230, 300, t_lay, lambda t, a_=t_19, b_=t_39: kit.clamp((t - a_ + 0.1) / 0.3) +
              kit.clamp((t - b_ + 0.1) / 0.3), (bbx + 40, foot), band=50))
    r0 = ex + 260
    add(LitTxt("1967", r0, ey - 360, 130, t_lay, L(31) + 0.2, align="left", track=0.04))
    Land(r0 + 380, ey - 360, 170, F.FLOAT[1967] / 1e6, t_19 - 0.05, fmt=lambda v: F.FLOAT_1967_S, align="left",
         rgb=COBALT_DEEP, spin_from=t_lay)
    Land(r0, ey - 250, 84, F.FLOAT_BOB[1967], t_19 + 0.2, fmt=lambda v: F.FLOAT_BOB_S[1967], align="left", rgb=INK,
         spin_from=t_lay, track=0.05)
    add(LitTxt("1970", r0, ey + 40, 130, t_lay, t_1970, align="left", track=0.04))
    Land(r0 + 380, ey + 40, 170, F.FLOAT[1970] / 1e6, t_39 - 0.05, fmt=lambda v: F.FLOAT_1970_S, align="left",
         rgb=COBALT_DEEP, spin_from=t_lay)
    Land(r0, ey + 150, 84, F.FLOAT_BOB[1970], t_39 + 0.2, fmt=lambda v: F.FLOAT_BOB_S[1970], align="left", rgb=INK,
         spin_from=t_lay, track=0.05)
    Land(r0, ey + 330, 120, 2.05, t_dbl - 0.05, fmt=lambda v: F.DOUBLED_S, align="left", rgb=INK, spin_from=t_lay)
    note("THE FLOAT  ·  " + F.SRC_FLOAT_6770, r0, ey + 450, t_lay, align="left", size=74, max_w=1480)
    frame(L(31) + 0.45, ex - 6, ey + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(ex - 900, ey + 100))
    frame(t_19 + 0.25, ex - 3, ey + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.27, radius=3200, light=(ex - 200, ey - 100))
    frame(t_39 + 0.2, ex, ey, SW, SH, zoom=0.90, rot=0.01, strength=0.28, radius=3100, light=(ex + 300, ey + 150))
    frame(E(32) - 0.15, ex + 4, ey - 2, SW, SH, zoom=0.905, rot=0.03, strength=0.28, radius=3100, light=(ex + 400, ey + 200))

    # ================================================================ F  what would he buy?: line 33 (right -> left)
    fx, fy = ctx.st(2, 5)
    t_lay = L(33) - 0.6
    t_mill, t_money, t_buy = W(33, "mill"), W(33, "money"), W(33, "buy")
    mx = fx + 1300
    add(MillIcons(mx, fy + 300, 1, 0, 760, t_lay))
    add(LitTxt("THE MILL", mx, fy + 510, 120, t_lay, t_mill, track=0.06))
    note("TEXTILES, 1970", mx, fy + 620, t_lay, size=78)
    bx2 = fx + 340
    add(Bobbins(bx2, fy - 10, 1, 1, 0, 0, 330, 820, t_lay, lit=F.FLOAT_BOB[1970]))
    add(LitTxt("THE FLOAT", bx2, fy + 510, 120, t_lay, t_money - 0.05, track=0.06, rgb=COBALT_DEEP))
    note("$39 MILLION  ·  1970", bx2, fy + 620, t_lay, size=78)
    qx, qy = fx - 1080, fy + 10
    add(BrassPlate(qx, qy, 1140, 1240, t_lay, t_buy - 0.05, [("NEXT BUY", 110, "cond", -330), ("?", 640, "slab", 330)],
                   rule=False))
    add(Ping(qx, qy + 110, t_buy, r=330))
    add(Arrow((bx2 - 230, fy + 40), (qx + 650, fy + 40), t_money - 0.1, dur=0.7, width=18, head=80, rgb=COBALT))
    add(Arrow((fx - 1250, fy + 760), (fx - 1900, fy + 760), t_buy + 0.05, dur=0.45, width=20, head=80, rgb=COBALT))
    add(Veil(ctx.board, fx - 1900, fy - 880, fx + 1900, fy + 560, t_buy + 0.3, strength=0.35, dur=0.5))
    frame(L(33) + 0.45, fx + 6, fy + 4, SW, SH, zoom=0.89, rot=0.04, strength=0.26, radius=3200, light=(fx + 1200, fy + 100))
    frame(t_money, fx + 2, fy + 2, SW, SH, zoom=0.895, rot=0.01, strength=0.27, radius=3200, light=(fx + 200, fy))
    frame(t_buy - 0.05, fx - 2, fy, SW, SH, zoom=0.90, rot=-0.02, strength=0.28, radius=3100, light=(fx - 1000, fy))
    frame(E(33) - 0.15, fx - 60, fy + 6, SW, SH, zoom=0.90, rot=-0.05, strength=0.26, radius=3400, light=(fx - 800, fy + 300))
