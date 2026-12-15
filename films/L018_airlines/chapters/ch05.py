"""Chapter 5  BUFFETT'S WARNING  (lines 57-66, 4:52-5:40).  Region 5, bottom middle of the board.
The documentary beat of the film: paper on the dark board (typeset letter pages, pinned index cards, a red thread).

Stations (ctx.st(5, col, row)), in the order the camera visits them (in from the right, exit bottom-left):
    A (2,0)  lines 57-59  the Buffett print (P08) and a page of the 2007 letter (recreation R2); push in, the highlighter
                          follows the voice through the real sentence, "Think airlines." is ringed in red
    B (1,0)  lines 60-61  a second page (recreation R3) beside a chalk sketch of an early biplane (KITTY HAWK); the
                          highlighter runs through the sentence and a red stroke crosses the sketch on "shooting"
    C (1,1)  lines 62-64  US Air on four index cards along a red thread: 1989, SOON AFTER, 1998, NEXT DECADE (BANKRUPT x 2)
    D (0,1)  lines 65-66  routes fan out between dots (airlines connect the world); HUGE & POPULAR / ≠ A GOOD BUSINESS;
                          the route line runs on from the leftmost dot
The pages show only the words in facts.py (W_WORST, W_ORVILLE); both stations say they are typeset for this film.
Nothing here may be added after E(66) + 0.4.
"""
import kit
from kit import Coins, Tag, Txt
from engine import PaperDoc, PenMark, Print, Route, Stamp, StringLine

from items import Sketch, Slip, flyer, spiral

HEADER = (("BERKSHIRE HATHAWAY INC.", 70, "serif"), ("2007 SHAREHOLDER LETTER", 46, "mono"))
PEN = (176, 26, 22)                                   # red pen on paper (darker than the board's RED)


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note
    GOLD, RED = ctx.GOLD, ctx.RED
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()

    def swipe(page, phrase, t0, t1, seed):
        """Highlighter strokes over `phrase` on a PaperDoc, spread from t0 to t1 (one stroke per wrapped line)."""
        spans = page.phrase_spans(res, phrase)
        tot, t = sum(w for _, w in spans), t0
        for k, ((hx, hy), hw) in enumerate(spans):
            d = (t1 - t0) * hw / tot
            add(PenMark("highlight", hx, hy - 8, hw + 30, 0, t_in=t, dur=max(0.3, d * 0.9), width=70, rot=page.rot, seed=seed + k))
            t += d
        return spans

    def mid(spans):
        return sum(p[0][0] for p in spans) / len(spans), sum(p[0][1] for p in spans) / len(spans)

    # ================================================================ A  the letter: lines 57-59
    ax, ay = ctx.st(5, 2, 0)
    px = ax - 1180
    photo = add(Print("P08", px, ay - 170, 1050, rot=-1.0, t_in=L(57) - 0.75, pin=False, border=0.02))
    ph = photo.size_from(doc.meta)[1]
    head("BERKSHIRE HATHAWAY  ·  2007 LETTER", px, ay - 650, L(57) - 0.6, max_w=1150)
    add(Tag("WARREN BUFFETT", px, ay - 170 + ph / 2 + 50, 135, W(57, "Warren") + 0.2, rot=-1.0, rgb=GOLD))
    note("PHOTO: 2010", px - 520, ay + 545, L(57) + 0.4, size=88, align="left")
    note("LETTER PAGE TYPESET FOR THIS FILM", px - 520, ay + 640, W(57, "letter"), size=88, align="left")
    note("THE SENTENCE IS VERBATIM", px - 520, ay + 735, W(57, "letter") + 0.15, size=88, align="left")
    page = add(PaperDoc(ax + 560, ay, 1460, 1520, rot=1.0, t_in=L(57) + 0.35, rows=12, sentence_row=3, sentence_size=66, pin=False,
                        header=HEADER, sentence=F.W_WORST, seed=7))
    frame(L(57) + 0.45, ax + 30, ay, SW, SH, rot=-0.3, light=(px, ay - 150), radius=2300)
    frame(W(57, "letter") + 0.1, ax + 10, ay, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(ax + 300, ay - 150), radius=2500)
    frame(E(57) - 0.05, ax, ay, SW, SH, zoom=Z * 1.04, rot=0.0, light=(page.x, ay - 150), radius=2200, strength=0.45)
    # lines 58-59: push in; the highlighter follows the voice; the last two words are ringed
    s1 = swipe(page, "the worst sort of business", W(58, "worst") - 0.1, W(58, "he"), 3)
    s2 = swipe(page, "is one that grows rapidly", W(58, "one") - 0.1, E(58), 6)
    s3 = swipe(page, "requires significant capital to engender the growth", W(59, "requires"), W(59, "growth") + 0.5, 9)
    s4 = swipe(page, "and then earns little or no money", W(59, "then") - 0.05, W(59, "money") + 0.4, 13)
    (qx, qy), qw = page.phrase_spans(res, "Think airlines.")[-1]
    t_th = W(59, "Think")
    add(PenMark("ellipse", qx, qy - 6, qw + 110, 150, t_in=t_th + 0.05, dur=0.5, width=9, seed=4, rot=page.rot - 2, rgb=PEN))
    film.cue("impact", t_th + 0.1, 0.3)
    sx, sy = mid(s1 + s2 + s3 + s4)
    cam(L(58) + 0.75, page.x + 15, sy - 30, 1.66, 0.6, radius=1000, strength=0.5, light=mid(s1), at=0.36)        # photo and page header stay out of frame
    cam(W(58, "grows") + 0.5, page.x + 20, sy - 20, 1.7, 0.7, radius=950, strength=0.5, light=mid(s2), at=0.36)
    cam(W(59, "capital") + 0.4, page.x + 25, sy, 1.74, 0.8, radius=950, strength=0.5, light=mid(s3), at=0.37)
    cam(W(59, "earns") + 0.5, page.x + 30, sy + 20, 1.78, 0.9, radius=950, strength=0.5, light=mid(s4), at=0.38)
    cam(t_th + 0.5, qx + 60, qy - 30, 2.0, 0.8, radius=800, strength=0.55, light=(qx, qy), at=0.42)
    cam(E(59) + 0.1, qx + 60, qy - 30, 2.05, 0.8, radius=800, strength=0.55, light=(qx, qy), at=0.42)

    # ================================================================ B  Kitty Hawk: lines 60-61
    bx, by = ctx.st(5, 1, 0)
    page2 = add(PaperDoc(bx - 560, by - 60, 1460, 1400, rot=-0.9, t_in=L(60) - 0.65, rows=12, sentence_row=3, sentence_size=66, pin=False,
                         header=HEADER, sentence=F.W_ORVILLE, seed=19))
    fxc, fyc, fw = bx + 880, by - 10, 1150                                    # the sketch
    head("THE SAME LETTER", fxc, by - 470, L(60) - 0.5)
    add(Sketch(flyer(fxc, fyc, fw), W(60, "Wright") - 0.35, dur=1.7, width=9, rgb=S.ink))
    add(Tag("KITTY HAWK", fxc, by + 265, 150, W(60, "Kitty") - 0.05, rgb=GOLD))
    note("LETTER PAGE TYPESET FOR THIS FILM  ·  THE SENTENCE IS VERBATIM  ·  THE SKETCH IS A DRAWING, NOT A PLAN", bx + 80, by + 750, L(60) + 0.3,
         size=88, max_w=3350)
    frame(L(60) + 0.5, bx + 20, by, SW, SH, rot=0.3, light=(page2.x, by - 100), radius=2400)
    frame(W(60, "Wright") + 0.6, bx + 50, by - 10, SW, SH, zoom=Z * 1.04, rot=0.1, light=(fxc, fyc), radius=1900, strength=0.45)
    frame(E(60) - 0.05, bx + 55, by - 10, SW, SH, zoom=Z * 1.05, rot=0.0, light=(fxc, fyc), radius=1900, strength=0.45)
    # line 61: the sentence, and the stroke across the sketch
    k1 = swipe(page2, "a farsighted capitalist", W(61, "farsighted") - 0.1, W(61, "he"), 21)
    k2 = swipe(page2, "he would have done his successors", W(61, "would") - 0.1, W(61, "huge") - 0.2, 24)
    k3 = swipe(page2, "a huge favor by shooting Orville down", W(61, "huge") - 0.1, W(61, "down") + 0.25, 27)
    (ox, oy), ow = page2.phrase_spans(res, "shooting Orville down")[-1]
    t_sh = W(61, "shooting")
    add(PenMark("underline", ox, oy + 32, ow + 30, 14, t_in=W(61, "Orville") + 0.2, dur=0.4, width=9, seed=6, rot=page2.rot, rgb=PEN))
    add(PenMark("strike", fxc, fyc - 20, fw + 90, 90, t_in=t_sh + 0.05, dur=0.35, width=20, seed=2, rot=-13, rgb=RED))
    film.cue("impact", t_sh + 0.1, 0.3)
    kx, ky = mid(k1 + k2 + k3)
    kc = dict(radius=1300, strength=0.5, at=0.45)                             # page (whole header) and sketch in one frame; the note is under the band
    cam(W(61, "farsighted") + 0.55, bx + 200, by, 1.25, 0.2, light=mid(k1), **kc)
    cam(W(61, "would") + 0.5, bx + 210, by, 1.26, 0.1, light=mid(k2), **kc)
    cam(W(61, "huge") + 0.5, bx + 215, by, 1.27, 0.0, light=mid(k3), **kc)
    cam(t_sh + 0.45, bx + 220, by, 1.27, -0.2, radius=1600, strength=0.45, light=((kx + fxc) / 2 + 150, by), at=0.45)
    cam(E(61) - 0.05, bx + 220, by, 1.28, -0.3, radius=1600, strength=0.45, light=((kx + fxc) / 2 + 150, by), at=0.45)

    # ================================================================ C  US Air on four cards: lines 62-64
    cx, cy = ctx.st(5, 1, 1)
    us = dict(F.USAIR)
    assert list(us) == ["1989", "SOON AFTER", "1998", "NEXT DECADE"]
    xs = [cx - 1320, cx - 440, cx + 440, cx + 1320]
    cw, chh, yc = 780, 900, cy + 125
    head("BUFFETT AND US AIR", cx - 1730, cy - 410, L(62) - 0.65, align="left", max_w=740)
    note("BERKSHIRE HATHAWAY, 2007 LETTER", cx + 1650, cy - 410, L(62) - 0.4, size=92, align="right")
    add(StringLine((cx - 1760, cy - 335), (cx + 1760, cy - 335), L(62) - 0.6, dur=0.8, sag=0.02, width=9, persist=True))
    t_b, t_s, t_98, t_nd = W(62, "Berkshire"), L(63), W(64, "sold"), W(64, "In")
    card = dict(title_size=235, line_size=122)
    add(Slip(xs[0], yc - 10, cw, chh, L(62) + 0.25, title="1989", t_title=L(62) + 0.4, rot=-1.2, **card,
             lines=[("BERKSHIRE BUYS", W(62, "bought") - 0.1), ("PREFERRED STOCK", W(62, "preferred") - 0.1)]))
    add(Slip(xs[1], yc + 10, cw, chh, t_s - 0.05, title="SOON AFTER", t_title=t_s + 0.05, rot=0.8, bar=PEN, **card,
             lines=[("", 0), ("DIVIDEND STOPS", W(63, "stopped") - 0.05, PEN)]))
    add(Sketch(spiral(xs[1] - 200, yc - 45, 78, turns=2.3, drop=105), W(63, "tailspin") - 0.15, dur=0.8, width=10, rgb=PEN, z=40, sfx=False))
    add(Slip(xs[2], yc + 10, cw, chh, L(64) + 0.1, title="1998", t_title=t_98 - 0.15, rot=-0.6, bar=kit.GOLD_DEEP, **card,
             lines=[("SOLD AT A GAIN", W(64, "hefty") - 0.1)]))
    add(Slip(xs[3], yc - 10, cw, chh, t_nd - 0.15, title="NEXT DECADE", t_title=t_nd, rot=1.1, bar=PEN, **card))
    t_bk, t_tw = W(64, "bankrupt"), W(64, "Twice")
    add(Stamp("BANKRUPT", xs[3] - 20, yc + 40, size=160, rot=-7, t_in=t_bk, rgb=PEN))
    add(Stamp("BANKRUPT", xs[3] + 20, yc + 250, size=160, rot=5, t_in=t_tw, rgb=PEN))
    frame(L(62) + 0.5, cx - 60, cy + 40, SW, SH, rot=-0.3, light=(xs[0] + 200, cy + 100), radius=2400)
    two, three = (xs[0] + xs[1]) / 2, (xs[1] + xs[3]) / 2                  # frames that hold cards 1-2, then cards 2-4, whole
    kc = dict(radius=1200, strength=0.5)
    cam(W(62, "bought") + 0.3, two, cy + 45, 1.38, -0.2, light=(xs[0], cy + 100), **kc)
    cam(E(62) - 0.05, two + 5, cy + 45, 1.4, -0.1, light=(xs[0], cy + 100), **kc)
    cam(W(63, "tailspin") + 0.3, two + 15, cy + 45, 1.4, 0.1, light=(xs[1], cy + 100), **kc)
    cam(E(63) - 0.1, two + 20, cy + 45, 1.41, 0.2, light=(xs[1], cy + 100), **kc)
    cam(t_98 + 0.25, three, cy + 55, 1.45, 0.1, light=(xs[2], cy + 100), **kc)
    cam(W(64, "gain") + 0.5, three, cy + 55, 1.45, 0.0, light=(xs[2], cy + 100), **kc)
    cam(t_bk + 0.35, three, cy + 55, 1.45, -0.2, light=(xs[3], cy + 150), **kc)
    cam(E(64) - 0.2, three, cy + 57, 1.455, -0.3, light=(xs[3], cy + 150), **kc)

    # ================================================================ D  the lesson: lines 65-66
    dx, dy = ctx.st(5, 0, 1)
    pts = [(dx - 1560, dy - 190), (dx - 930, dy - 110), (dx - 280, dy - 230), (dx + 370, dy - 120), (dx + 980, dy - 210), (dx + 1560, dy - 130)]
    for k, (x, y) in enumerate(pts):
        add(Coins(x, y, 1, L(65) - 0.85 + 0.04 * k, r=40, symbol="", sfx=False))
    arcs = [(0, 2, -0.36), (1, 3, -0.34), (2, 4, -0.36), (3, 5, -0.34), (0, 5, -0.33), (1, 2, -0.3), (4, 5, -0.3), (0, 1, -0.3), (2, 3, -0.3),
            (0, 3, -0.34), (2, 5, -0.34), (1, 4, -0.3)]
    for k, (i, j, bend) in enumerate(arcs):
        add(Route(pts[i], pts[j], L(65) - 0.6 + 0.12 * k, dur=0.8, bend=bend, width=10, sfx=(k == 0)))
    t_h, t_p, t_n, t_g = W(65, "huge") - 0.05, W(65, "popular") - 0.05, W(65, "still") - 0.1, W(65, "poor") - 0.1
    size, sp = 360, 90
    w1, w2 = kit.text_width(res, "HUGE", size, "cond", 0.04), kit.text_width(res, "& POPULAR", size, "cond", 0.04)
    x1 = dx - (w1 + sp + w2) / 2
    add(Txt("HUGE", x1, dy + 310, size, t_h, align="left"))
    add(Txt("& POPULAR", x1 + w1 + sp, dy + 310, size, t_p, align="left"))
    w3, w4 = kit.text_width(res, "≠", 470, "cond", 0.04), kit.text_width(res, "A GOOD BUSINESS", size, "cond", 0.04)
    x2 = dx - (w3 + sp + w4) / 2
    add(Txt("≠", x2, dy + 725, 470, t_n, rgb=RED, align="left"))
    add(Txt("A GOOD BUSINESS", x2 + w3 + sp, dy + 705, size, t_g, rgb=GOLD, align="left"))
    film.cue("impact", t_g + 0.1, 0.35)
    cam(L(65) + 0.5, dx + 30, dy - 330, 1.08, 0.3, radius=2400, strength=0.4, light=(dx, dy - 400))                     # the routes first
    cam(W(65, "world") + 0.3, dx + 20, dy - 320, 1.1, 0.2, radius=2400, strength=0.4, light=(dx, dy - 400))
    frame(t_p + 0.45, dx - 20, dy + 10, SW, SH, zoom=Z * 1.03, rot=0.0, light=(dx, dy + 150), radius=2100, strength=0.45)
    frame(t_g + 0.5, dx, dy + 30, SW, SH, zoom=Z * 1.06, rot=-0.1, light=(dx, dy + 560), radius=2100, strength=0.45)
    frame(E(65) + 0.2, dx, dy + 30, SW, SH, zoom=Z * 1.07, rot=-0.2, light=(dx, dy + 560), radius=2100, strength=0.45)
    # line 66: the route runs on to the last gate
    ctx.route_out(5, pts[0], W(66, "part") - 0.1)
    frame(W(66, "machine") + 0.3, dx - 110, dy + 10, SW, SH, zoom=Z * 1.03, rot=0.1, light=(dx - 1300, dy - 100), radius=2600)
    frame(E(66) + 0.3, dx - 260, dy - 40, SW, SH, zoom=Z * 1.0, rot=-0.3, light=(dx - 1700, dy - 350), radius=2800)
