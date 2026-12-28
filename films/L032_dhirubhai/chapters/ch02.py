"""Chapter 2  II · TRADER BECOMES MAKER  (lines 19-29: 1966-1977).  Row 2 (y = 2,900: the bolt is the mill's woven
SUITING here, a sand herringbone), travelled RIGHT -> LEFT: stations 2A..2F at x = 27,000, 21,600 ... 0 (2A sits 5,400 px
left of J2).

Stations (ctx.st(2, k), k = 0..5 in visiting order):
    A k=0  lines 19-21  HIS FIRST MILL: 1966 lands on "nineteen sixty-six" (?? before), NARODA / NEAR AHMEDABAD, GUJARAT
                        light on their words; THE CHAIN strip appears for the first time along the bottom (five linked
                        tickets, F.CHAIN_S2): link 1 (1957 OR 1958 · YARN TRADING · MUMBAI · ACCOUNTS DIFFER) lit on
                        arrival, link 2 (1966 · CLOTH · NARODA) revealed on "1966" and lit on "textile mill", links 3-5
                        laid out pale as "?"; Reliance's biographical note (RECREATION, RELIANCE'S WORDS ONLY) with
                        F.Q_FIRST_STEP highlighted from "first step" to "backward integration", "backward integration"
                        chalk-underlined; line 21 as a picture: BACKWARD INTEGRATION, two chits BOUGHT -> MADE (1F's chit
                        style), MADE lit on "make"; a pink arrow runs along the strip into the "?" links on "raw material"
    B k=1  lines 22-23  a printed BOLT TICKET (ILLUSTRATION, plain type, no logo): VIMAL printed on "Vimal", ONLY VIMAL on
                        "Only Vimal"; right, RELIANCE'S CLAIM (pink tag) and FIRST MAJOR / RETAIL CHAIN / IN THE COUNTRY
                        (three strings: rule 4) lit on their words, chalk-underlined; RELIANCE, TEXTILES PAGE · RIL.COM
    C k=2  line 24      BY RELIANCE'S ACCOUNT (pink tag) on "Reliance's account"; 1975 lands on "nineteen seventy-five",
                        WORLD BANK TECHNICAL TEAM on "World Bank", CERTIFIED THE RIL TEXTILE PLANT; a tailor's tape measure
                        unrolls along the cloth (a prop: the standard); the note's sentence on a slip (RECREATION):
                        "excellent by developed country standards." highlighted on "excellent", a pink chalk tick; the
                        camera pushes in on the slip
    D k=3  lines 25-26  THE MONEY QUESTION: an engraved brass plate "₹ ?" whose "?" is inked pink on "a lot of it" (no
                        figure), HOW MUCH? / FROM WHOM?; right, Voice of America's clipping (RECREATION, VOA's spelling
                        kept: "insitutions", SIC) with its lenders sentence highlighted as read, "tiny clique" underlined
                        in pink chalk on "tiny clique"
    E k=4  lines 27-28  P02 THE BSE TOWER TODAY (a modern photo, brass clip, PHOTO: NIYANTHA · CC BY 2.0) beside the
                        Civic Address page (RECREATION, the same speech as 1A / 1E): "When I needed money ... Bombay Stock
                        Exchange." highlighted on line 27 ("Bombay Stock Exchange" underlined), "Here I learnt ... creating
                        assets." on line 28 (the camera pushes in on the page)
    F k=5  line 29      the brass "₹ ?" plate again, small, its pink arrow to a plain card (no certificate, no prospectus):
                        1977 lands on "nineteen seventy-seven", TO THE PUBLIC on "public", A PUBLIC ISSUE OF SHARES on
                        "shares"; the rani-pink arrow out LEFT along the bolt, the station sinks back (Veil); then
                        scene.py's turn (U2's payoff stamped, the fold down to J3).
Every number comes from ctx.F (facts.py: stage 1's FILM BLOCK + the stage-2 block). Facts land with Land (no roll);
swatches and plates are pictures. Nothing here is added after E(29) + 0.4; scene.py adds the turn.
Rule 4: no typed string repeats 3+ spoken words (quotes live only on their pages; the Vimal claim is three strings).
"""
import kit
from kit import Txt
from engine import Print

from items import (ACCENT, ACCENT_DEEP, DIMTXT, INK, MUTE, Arrow, BoltTicket, BrassClip, ChainStrip, Check, Chit,
                   Clipping, LitTxt, MoneyPlate, Pins, Ring, Rule, SpeechPage, TapeMeasure, Veil, wrap_words)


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

    # ================================================================ A  the mill, the chain, backward integration: 19-21
    ax, ay = ctx.st(2, 0)
    t_lay = L(19) - 0.6
    t_66, t_mill = W(19, "nineteen"), W(19, "textile mill")
    t_nar, t_ahm = W(19, "Naroda"), W(19, "Ahmedabad")
    t_first, t_back = W(20, "first step"), W(20, "backward")
    t_bw, t_raw, t_make = W(21, "Backward"), W(21, "raw material"), W(21, "make")
    # left: the year and the place
    head(F.MILL_HEAD_S, ax - 1780, ay - 650, t_lay, size=100, align="left")
    Land(ax - 1790, ay - 330, 340, 1966, t_66 - 0.05, fmt=lambda v: F.NARODA_YEAR_S, align="left", font="display",
         track=0.0, spin_from=t_lay)
    add(LitTxt(F.NARODA_NAME_S, ax - 1780, ay - 150, 130, t_lay, t_nar - 0.05, font="serif", align="left", track=0.02))
    add(LitTxt(F.NARODA_NEAR_S, ax - 1780, ay - 40, 84, t_lay, t_ahm - 0.05, rgb=MUTE, align="left", track=0.05))
    # middle: line 21 as a picture: BOUGHT -> MADE (1F's chit style)
    mx = ax - 250
    head(F.BACKWARD_HEAD_S, ax - 700, ay - 650, t_lay, size=92, align="left")
    add(Chit(mx, ay - 420, 800, 270, t_lay, F.TWO_STEP_S[0], size=120, lit_t=None, rot=-0.5))
    add(Chit(mx, ay - 60, 800, 270, t_lay, F.TWO_STEP_S[1], size=120, lit_t=t_make - 0.05, rot=0.4))
    add(Arrow((mx + 300, ay - 270), (mx + 300, ay - 210), t_make - 0.30, dur=0.3, width=16, head=56, rgb=ACCENT))
    # right: Reliance's biographical note (RECREATION): "as a first step ... backward integration"
    pw, ph_ = 1440, 860
    psize = 66
    lines = wrap_words(res, F.Q_FIRST_STEP, psize, pw * 0.82, "book")
    i_back = next(i for i, s_ in enumerate(lines) if "backward" in s_)
    hi = [(j, t_first - 0.3 + 0.35 * j) for j in range(i_back)] + [(j, t_back - 0.25 + 0.3 * (j - i_back))
                                                                   for j in range(i_back, len(lines))]
    bio = add(SpeechPage(ax + 1060, ay - 310, pw, ph_, t_lay, lines, size=psize, header=F.BIO_HEAD_S,
                         footer=F.BIO_FOOT_S, hi=hi, at=1, rows=6, rot=0.6, hsize=72, sfx=True))
    add(Pins(ax + 1060, ay - 310 - ph_ / 2, pw, t_lay, rot=0.6, rgb=(236, 232, 224)))
    underline(bio, lines, "backward integration", t_back + 0.2, psize)
    # bottom: THE CHAIN (first appearance): link 1 from chapter I, link 2 on "1966", 3-5 still "?"
    sy = ay + 450
    head(F.CHAIN_HEAD_S, ax - 1780, ay + 165, t_lay, size=88, align="left")
    chain = add(ChainStrip(ax, sy, F.CHAIN_W, t_lay, F.CHAIN_S2, reveal=[t_lay, t_66 - 0.05, None, None, None],
                           lit=[L(19) + 0.5, t_mill - 0.05, None, None, None], h=F.CHAIN_H, gap=F.CHAIN_GAP))
    # line 21: backward = along the chain towards the raw material: a pink arrow into the "?" links
    ya = sy + F.CHAIN_H / 2 + 75                                        # just under the strip (an arrow, no type)
    add(Arrow((chain.cx(1) + 60, ya), (chain.cx(4) + 200, ya), t_raw - 0.15, dur=0.6, width=18, head=70, rgb=ACCENT))
    add(LitTxt("BACKWARD", chain.cx(1) + 20, ya + 30, 88, t_bw - 0.05, t_bw, rgb=ACCENT_DEEP, align="right", track=0.08))
    frame(L(19) + 0.5, ax - 6, ay + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3300, light=(ax - 900, ay))
    frame(t_mill + 0.3, ax - 3, ay + 3, SW, SH, zoom=0.895, rot=-0.01, strength=0.24, radius=3300, light=(ax - 600, ay + 300))
    frame(t_first + 0.2, ax, ay + 1, SW, SH, zoom=0.90, rot=0.01, strength=0.25, radius=3200, light=(ax + 1000, ay - 300))
    frame(t_bw + 0.1, ax + 3, ay, SW, SH, zoom=0.905, rot=0.02, strength=0.25, radius=3200, light=(ax - 200, ay + 100))
    frame(E(21) - 0.15, ax + 6, ay - 2, SW, SH, zoom=0.91, rot=0.04, strength=0.25, radius=3300, light=(ax + 300, ay + 250))

    # ================================================================ B  the brand and Reliance's claim: lines 22-23
    bx, by = ctx.st(2, 1)
    t_lay = L(22) - 0.6
    t_vimal, t_only = W(22, "Vimal"), W(22, "Only Vimal")
    t_rel, t_ctry, t_first, t_chain = W(23, "Reliance says"), W(23, "country's"), W(23, "first major"), W(23, "retail chain")
    tkx, tky = bx - 860, by - 60
    add(BoltTicket(tkx, tky, 1500, 1180, t_lay, [
        (F.VIMAL_S, 330, "serif", INK, 70, t_vimal - 0.05),
        (F.ONLY_VIMAL_S, 160, "cond", INK, 300, t_only - 0.05),
        (F.NARODA_NAME_S + " · AHMEDABAD", 88, "cond", MUTE, 450, t_vimal + 0.3)], rot=-1.5))
    note(F.BOLT_TICKET_NOTE, bx - 1760, by + 690, t_lay, size=84, align="left", max_w=1700)
    rx = bx + 140
    tag(F.CLAIM_TAG_S, rx, by - 690, t_rel - 0.05, size=104)
    ys = (by - 280, by - 30, by + 220)
    lit = (t_first - 0.05, t_chain - 0.05, t_ctry - 0.05)
    for (s_, y_, t_) in zip(F.VIMAL_CLAIM_LINES, ys, lit):
        add(LitTxt(s_, rx, y_, 220, t_lay, t_, align="left", track=0.03, max_w=1620))
    add(Rule((rx, by + 300), (rx + tw(F.VIMAL_CLAIM_LINES[2], 220, "cond", 0.03), by + 300), t_chain + 0.25, dur=0.4,
             width=16, rgb=ACCENT, chalk=True))
    note(F.SRC_TEXT, rx, by + 440, t_lay, size=88, align="left", max_w=1620)
    frame(L(22) + 0.5, bx - 6, by + 4, SW, SH, zoom=0.89, rot=0.03, strength=0.24, radius=3200, light=(tkx, by))
    frame(t_vimal + 0.3, bx - 3, by + 3, SW, SH, zoom=0.895, rot=0.01, strength=0.25, radius=3200, light=(tkx, by - 100))
    frame(t_rel + 0.3, bx, by + 1, SW, SH, zoom=0.90, rot=-0.01, strength=0.25, radius=3200, light=(rx + 700, by - 100))
    frame(E(23) - 0.15, bx + 4, by - 1, SW, SH, zoom=0.905, rot=-0.03, strength=0.25, radius=3200, light=(rx + 700, by))

    # ================================================================ C  the World Bank team, by Reliance's account: 24
    cx, cy = ctx.st(2, 2)
    t_lay = L(24) - 0.6
    t_75, t_acc, t_wb = W(24, "nineteen"), W(24, "Reliance's account"), W(24, "World Bank")
    t_exc, t_std = W(24, "excellent"), W(24, "standards")
    tag(F.ACCOUNT_TAG_S, cx - 1780, cy - 690, t_acc - 0.05, size=100)
    Land(cx - 1795, cy - 170, 450, 1975, t_75 - 0.05, fmt=lambda v: F.WB_YEAR_S, align="left", font="display", track=0.0,
         spin_from=t_lay)
    add(LitTxt(F.WB_TEAM_S, cx - 1780, cy + 30, 128, t_lay, t_wb - 0.05, align="left", track=0.04, max_w=1640))
    add(LitTxt(F.WB_CERT_S, cx - 1780, cy + 165, 100, t_lay, t_wb + 0.4, rgb=MUTE, align="left", track=0.05, max_w=1640))
    add(TapeMeasure([(cx - 1750, cy + 520), (cx - 300, cy + 390), (cx + 600, cy + 500), (cx + 1300, cy + 600),
                     (cx + 1760, cy + 520)], t_lay, width=100, dur=0.9))
    sw_, sh_ = 1560, 900
    ssize = 104
    slines = wrap_words(res, F.Q_WORLD_BANK, ssize, sw_ * 0.82, "book")
    shi = [(j, t_exc - 0.15 + 0.45 * j) for j in range(len(slines))]
    slip = add(SpeechPage(cx + 990, cy - 260, sw_, sh_, t_lay, slines, size=ssize, header=F.BIO_HEAD_S,
                          footer=F.BIO_FOOT_S, hi=shi, at=1, rows=4, rot=-0.8, hsize=72, sfx=True))
    add(Pins(cx + 990, cy - 260 - sh_ / 2, sw_, t_lay, rot=-0.8, rgb=(236, 232, 224)))
    lx_, ly_ = slip.line_xy(len(slines) - 1)
    add(Check(lx_ + tw(slines[-1], ssize, "book", 0.0) + 120, ly_ - 40, 150, t_std + 0.1, rgb=ACCENT, width=20))
    frame(L(24) + 0.5, cx - 5, cy + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(cx - 900, cy - 200))
    frame(t_wb + 0.2, cx - 2, cy + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(cx - 700, cy))
    ctx.cam(t_exc + 0.45, cx + 1150, cy - 240, 1.38, 0.2, radius=1900, strength=0.22)
    ctx.cam(E(24) - 0.15, cx + 1154, cy - 243, 1.40, 0.3, radius=1900, strength=0.22)

    # ================================================================ D  the money question; VOA on lenders: 25-26
    dx, dy = ctx.st(2, 3)
    t_lay = L(25) - 0.6
    t_money, t_lot = W(25, "money"), W(25, "lot of it")
    t_until, t_lend, t_tiny, t_elite = W(26, "until"), W(26, "lenders"), W(26, "tiny clique"), W(26, "elite")
    head(F.MONEY_HEAD_S, dx - 1780, dy - 650, t_lay, size=100, align="left")
    px_ = dx - 1000
    add(MoneyPlate(px_, dy - 110, 1460, 820, t_lay, t_lot - 0.05, sign="₹", size=520))
    add(LitTxt(F.MONEY_Q_S[0], dx - 1730, dy + 470, 120, t_lay, t_lot, rgb=ACCENT_DEEP, align="left", track=0.05))
    add(LitTxt(F.MONEY_Q_S[1], dx - 1000, dy + 470, 120, t_lay, t_lend - 0.05, rgb=ACCENT_DEEP, align="left", track=0.05))
    vw, vh = 1620, 1180
    vsize = 66
    vlines = wrap_words(res, F.Q_VOA_FUNDING, vsize, vw * 0.82, "book")
    i_tiny = next(i for i, s_ in enumerate(vlines) if "tiny" in s_)
    ts_ = [t_until - 0.2 + (t_tiny - 0.15 - (t_until - 0.2)) * j / max(1, i_tiny) for j in range(i_tiny + 1)]
    vhi = [(j, ts_[j]) for j in range(i_tiny + 1)] + [(j, t_elite - 0.1 + 0.3 * (j - i_tiny - 1))
                                                      for j in range(i_tiny + 1, len(vlines))]
    voa = add(Clipping(dx + 960, dy - 170, vw, vh, t_lay, vlines, size=vsize, header=F.VOA_LINES_HEAD,
                       footer=F.VOA_FOOT_S, hi=vhi, at=1, rows=8, rot=0.7, hsize=72, sfx=True))
    add(Pins(dx + 960, dy - 170 - vh / 2 + 20, vw, t_lay, rot=0.7, rgb=(236, 232, 224)))
    underline(voa, vlines, "tiny clique", t_tiny + 0.1, vsize)
    frame(L(25) + 0.5, dx - 5, dy + 4, SW, SH, zoom=0.89, rot=0.03, strength=0.24, radius=3200, light=(px_, dy))
    frame(t_lot + 0.3, dx - 2, dy + 2, SW, SH, zoom=0.895, rot=0.01, strength=0.25, radius=3200, light=(px_, dy + 100))
    frame(t_until + 0.2, dx + 1, dy, SW, SH, zoom=0.90, rot=-0.01, strength=0.25, radius=3200, light=(dx + 900, dy - 200))
    frame(t_tiny + 0.3, dx + 3, dy - 1, SW, SH, zoom=0.905, rot=-0.02, strength=0.26, radius=3200, light=(dx + 900, dy))
    frame(E(26) - 0.15, dx + 6, dy - 2, SW, SH, zoom=0.91, rot=-0.03, strength=0.26, radius=3200, light=(dx + 900, dy))

    # ================================================================ E  the stock exchange: P02 + his words: 27-28
    ex, ey = ctx.st(2, 4)
    t_lay = L(27) - 0.6
    t_when, t_bse = W(27, "When I needed"), W(27, "Bombay Stock Exchange")
    t_there, t_gen, t_assets = W(28, "There"), W(28, "generating"), W(28, "assets")
    phw = 1480
    php = photo("P02", ex - 930, ey - 170, phw, 1024 / 768, t_lay, rot=-1.0)
    t_push = t_there - 0.05                                             # the labels leave as the camera pushes in on the page
    add(LitTxt(F.BSE_PHOTO_S, ex - 1640, ey + 545, 120, t_lay, t_bse - 0.05, align="left", track=0.05, t_out=t_push))
    note(F.P02_CREDIT_S, ex - 1640, ey + 650, t_lay, size=84, align="left", t_out=t_push)
    # (stage 4) the credit comes back as the push-in ends (out of frame during the push), so the photo never passes
    # without it in the glide to 2F
    note(F.P02_CREDIT_S, ex - 1640, ey + 650, E(28) - 0.35, size=84, align="left")
    pw, ph_ = 1500, 1260
    psize = 66
    plines, pst = page_lines(F.Q_BSE_LINES, psize, pw * 0.82)
    n1 = pst[1]
    phi = [(j, t_when - 0.2 + (t_bse - t_when) * j / max(1, n1 - 1)) for j in range(n1)]
    phi += [(j, t_gen - 0.6 + (t_assets - t_gen + 0.4) * (j - n1) / max(1, len(plines) - n1 - 1)) for j in range(n1, len(plines))]
    cpage = add(SpeechPage(ex + 950, ey - 150, pw, ph_, t_lay, plines, size=psize, header=F.CIVIC_HEAD_S,
                           footer=F.RECREATION_S, hi=phi, at=2, rows=10, rot=0.7, hsize=72, sfx=True))
    add(Pins(ex + 950, ey - 150 - ph_ / 2, pw, t_lay, rot=0.7, rgb=(236, 232, 224)))
    underline(cpage, plines, "Bombay Stock Exchange", t_bse + 0.1, psize)
    frame(L(27) + 0.5, ex - 5, ey + 4, SW, SH, zoom=0.89, rot=-0.03, strength=0.24, radius=3200, light=(ex - 900, ey - 100))
    frame(t_when + 0.2, ex - 2, ey + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.25, radius=3200, light=(ex + 900, ey - 300))
    frame(t_bse + 0.4, ex + 1, ey, SW, SH, zoom=0.90, rot=0.01, strength=0.25, radius=3200, light=(ex + 500, ey - 100))
    frame(t_push, ex + 3, ey - 1, SW, SH, zoom=0.905, rot=0.02, strength=0.25, radius=3200, light=(ex + 800, ey - 100))
    ctx.cam(t_gen - 0.1, ex + 1060, ey - 150, 1.18, 0.4, radius=2000, strength=0.22)
    ctx.cam(E(28) - 0.15, ex + 1064, ey - 152, 1.20, 0.5, radius=2000, strength=0.22)

    # ================================================================ F  1977: to the public: line 29
    fx, fy = ctx.st(2, 5)
    t_lay = L(29) - 0.6
    t_77, t_pub, t_shares = W(29, "nineteen"), W(29, "public"), W(29, "shares")
    add(MoneyPlate(fx - 1380, fy - 200, 700, 420, t_lay, t_lay, sign="₹", size=260, sfx=False))
    add(Arrow((fx - 980, fy - 200), (fx - 640, fy - 200), t_pub - 0.1, dur=0.35, width=18, head=70, rgb=ACCENT))
    add(BoltTicket(fx + 520, fy - 90, 2160, 1240, t_lay, [
        (F.PUBLIC_S, 170, "serif", INK, 300, t_pub - 0.05),
        (F.PUBLIC_SUB_S, 100, "cond", MUTE, 460, t_shares - 0.05)], rot=0.6))
    Land(fx + 520, fy - 30, 400, 1977, t_77 - 0.05, fmt=lambda v: F.PUBLIC_YEAR_S, font="display", track=0.0,
         spin_from=t_lay)                                               # the year on the card: "????" until it is spoken
    note(F.PUBLIC_NOTE_S, fx - 1750, fy + 680, t_lay, size=84, align="left", max_w=3500)
    add(Arrow((fx - 1450, fy + 700), (fx - 2500, fy + 700), E(29) - 0.05, dur=0.5, width=20, head=80, rgb=ACCENT))
    add(Veil(board, fx - 1900, fy - 900, fx + 1900, fy + 900, E(29) + 0.05, strength=0.30))
    frame(L(29) + 0.5, fx - 4, fy + 4, SW, SH, zoom=0.89, rot=0.03, strength=0.24, radius=3200, light=(fx + 500, fy - 100))
    frame(t_pub + 0.3, fx, fy + 2, SW, SH, zoom=0.90, rot=0.01, strength=0.25, radius=3200, light=(fx + 300, fy))
    frame(E(29) - 0.15, fx - 6, fy - 2, SW, SH, zoom=0.905, rot=-0.02, strength=0.25, radius=3200, light=(fx - 300, fy))
