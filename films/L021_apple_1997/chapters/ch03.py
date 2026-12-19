"""Chapter 3  THE RIVAL'S LIFELINE  (lines 28-36).  Entry 3 of the ledger (y = 6000); the camera reads it LEFT -> RIGHT.

Stations (ctx.st(3, k), k = 0..5, left to right):
    A k=0  line 28      Microsoft's campus sign (P03, a later photo); AUG 6, 1997 (black ink), MACWORLD · BOSTON on
                        "Macworld"; MICROSOFT -> APPLE (a black arrow on "invest"); $150M ("?" from the line start, lands
                        on "hundred"); note: Microsoft press release, Aug 6, 1997 · Apple 10-K
    B k=1  lines 29-30  a share certificate DRAWN FOR THIS FILM (SHARE CERTIFICATE · ILLUSTRATION: Preferred Stock,
                        CONVERTIBLE · $150M, HOLDER: MICROSOFT, VOTING RIGHTS: NONE); a red stamp NON-VOTING on "non", a red
                        pencil ring round VOTING RIGHTS: NONE on "say"; right: MICROSOFT'S PROMISE, OFFICE FOR MAC, five
                        dashed year squares that fill black on "five": 5 YEARS; the deal's other terms as small notes
                        (Internet Explorer as the Mac's default browser, a patent cross-license)
    C k=2  lines 31-32  APPLE'S CASH · SEPT 1997: one long black bar ($1.46B); on "small" Microsoft's $150M is split off
                        its left end and ringed in red pencil; on "tenth" the bar is ruled into tenths: ≈ 10% OF THE CASH;
                        line 32, THE MEMORABLE PICTURE: a balance in ink (an illustration): $150M drops on the left pan,
                        five year squares (OFFICE · 5 YEARS) on the right pan on "five-year", and the beam tips to the
                        promise on "more"
    D k=3  lines 33-34  THE REACTION: a typeset excerpt of Maclean's, Aug 18, 1997, "… initially drew boos and jeers …"
                        (lands as the camera arrives; red underline on "boos"); then the camera pushes in (zoom 1.3, the excerpt fades first so nothing
                        is half cut) on a typeset quote slip, Jobs at Macworld Boston: "We have to let go of the notion that
                        for Apple to win, Microsoft has to lose." with its last clause underlined in red as it is said
    E k=4  line 35      APPLE'S BOARD · AUG 6, 1997: six seat slots; the four new directors (index cards, surnames from the
                        10-K's source comment: Campbell, Ellison, Jobs, York) on "board", two grey cards STAYED on "two",
                        black NEW tags on "replaced"
    F k=5  line 36      THE MONEY ($150M) + THE PROMISE (five squares) = an hourglass whose sand starts to run on "time":
                        TIME; then a red dashed cut line across the entry, red scissors snip along it on "cut" (CUT), and a
                        red arrow runs on out to the money column on "hard" (the turn inks (161) JUL–SEPT 1997)
Every number comes from ctx.F (facts.py) and lands at once. Nothing here may be added after E(36) + 0.4.
"""
import kit
from kit import Tag, Txt
from engine import PenMark, Print, Stamp

from items import (INK, MUTE, PAPER, PAPER_MUTE, PENCIL, RED, Arrow, Balance, Block, Certificate, DayCells, Excerpt,
                   Hourglass, NameCard, QuoteSlip, Rule, Scissors)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    M = lambda v: f"${abs(v) / 1e6:,.0f}M"                                              # noqa: E731
    B = lambda v: f"${v / 1e9:.2f}B"                                                    # noqa: E731
    slot = lambda x, y, w, h, t, t_out=None: add(Block(x - w / 2, y - h / 2, x + w / 2, y + h / 2, t, rgb=PENCIL,  # noqa: E731
                                                       dash=(30, 24), width=7, radius=8, z=5, t_out=t_out))
    SRC_MS = "MICROSOFT PRESS RELEASE, AUG 6, 1997"                                     # [MS]
    assert len(F.NEW_DIRECTORS) == 4 and F.DIRECTORS_KEPT == 2 and F.MSFT_YEARS == 5

    # ================================================================ A  Macworld Boston, Aug 6, 1997: line 28
    ax, ay = ctx.st(3, 0)
    t_mw, t_ms, t_inv, t_150 = W(28, "Macworld"), W(28, "Microsoft"), W(28, "invest"), W(28, "hundred")
    # the photo drops in as the camera leaves the margin label (earlier it would sit cut at that frame's right edge)
    add(Print("P03", ax - 1000, ay, 1400, rot=-1.2, t_in=L(28) + 0.1, pin=False, border=0.025))
    note("MICROSOFT'S CAMPUS SIGN  ·  A LATER PHOTO", ax - 1000, ay + 615, L(28) + 0.25, max_w=1400)
    rx = ax + 980
    add(Txt("AUG 6, 1997", rx, ay - 470, 240, L(28) - 0.35))                                   # [MS] [MAC]
    add(Txt("MACWORLD  ·  BOSTON", rx, ay - 320, 120, t_mw - 0.1, rgb=MUTE, track=0.1))
    add(Txt("MICROSOFT", ax + 250, ay - 60, 140, t_ms - 0.1, align="left"))
    add(Arrow((ax + 930, ay - 110), (ax + 1290, ay - 110), t_inv - 0.1, dur=0.45, width=16, head=70, rgb=INK, sfx=True))
    add(Txt("APPLE", ax + 1710, ay - 60, 140, t_ms - 0.1, align="right"))
    add(Land(rx, ay + 330, 420, F.MSFT, t_150, fmt=M, spin_from=L(28) - 0.3, hit=0.35))
    note(f"{SRC_MS}  ·  {F.SRC_K97}", rx, ay + 500, t_150 + 0.3, max_w=1450)
    frame(L(28) + 0.5, ax - 20, ay, SW, SH, rot=-0.2, strength=0.2, light=(rx, ay - 420), radius=2600)
    frame(t_mw + 0.3, ax - 10, ay, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(rx, ay - 330), radius=2500)
    frame(t_ms + 0.3, ax, ay, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, light=(rx, ay - 100), radius=2400)
    frame(t_150 + 0.3, ax + 5, ay + 10, SW, SH, zoom=Z * 1.045, rot=0.1, strength=0.2, light=(rx, ay + 200), radius=2400)
    frame(E(28) - 0.2, ax + 5, ay + 20, SW, SH, zoom=Z * 1.055, rot=0.2, strength=0.2, light=(rx, ay + 200), radius=2400)

    # ================================================================ B  non-voting stock; Office for five years: lines 29-30
    bx, by = ctx.st(3, 1)
    t_non, t_say, t_off, t_five = W(29, "non"), W(29, "say"), W(30, "Office"), W(30, "five")
    cxx, cyy = bx - 800, by - 50
    cert = add(Certificate(cxx, cyy, 1900, 1300, L(29) - 0.35, rot=-1.0, note="", rows=[
        dict(text="SHARE CERTIFICATE  ·  ILLUSTRATION", y=-480, size=84, rgb=MUTE, track=0.16),
        dict(text="Preferred Stock", y=-300, size=215, font="serif"),
        dict(text=f"CONVERTIBLE  ·  {M(F.MSFT)}", y=-175, size=110, track=0.08),
        dict(text="HOLDER: MICROSOFT", y=-40, size=110, track=0.08),
        dict(text="VOTING RIGHTS: NONE", y=510, size=120, track=0.08)]))
    add(Stamp("NON-VOTING", cxx, cyy + 205, size=200, rot=-6, t_in=t_non - 0.04, rgb=RED))
    vx, vy = cert.row_xy(4)
    add(PenMark("ellipse", vx, vy, cert.row_w(res, 4) + 220, 230, t_in=t_say - 0.05, dur=0.5, width=14, seed=8, rot=-1.0, rgb=RED))
    note(f"{SRC_MS}  ·  {F.SRC_K97}", cxx, by + 730, L(29) + 0.3, max_w=1800)
    rx = bx + 450                                                   # the promise waits as dashed squares from line 29
    add(Txt("MICROSOFT'S PROMISE", rx, by - 560, 100, L(29) + 0.2, rgb=MUTE, align="left", track=0.08))
    add(Txt("OFFICE FOR MAC", rx, by - 390, 170, t_off - 0.1, align="left"))
    add(DayCells(rx, by - 280, F.MSFT_YEARS, F.MSFT_YEARS, 220, L(29) - 0.2, gap=35, appear=0.4, state="dash",
                 steps=[dict(t=t_five - 0.1, a=0, b=F.MSFT_YEARS, state="ink", dur=0.45)]))
    add(Txt(f"{F.MSFT_YEARS} YEARS", rx, by + 135, 220, t_five + 0.1, align="left"))
    t_al = t_off + 0.4
    add(Txt("ALSO IN THE DEAL:", rx, by + 330, 90, t_al, rgb=MUTE, align="left", track=0.08))
    for k, ln in enumerate(("INTERNET EXPLORER AS THE", "MAC'S DEFAULT BROWSER", "A PATENT CROSS-LICENSE")):
        add(Txt(ln, rx, by + 435 + 100 * k, 88, t_al + 0.1, rgb=MUTE, align="left", track=0.06))
    frame(L(29) + 0.45, bx - 250, by, SW, SH, zoom=Z * 1.04, rot=0.2, strength=0.2, light=(cxx, by - 100), radius=2400)
    frame(t_say + 0.25, bx - 220, by + 10, SW, SH, zoom=Z * 1.05, rot=0.1, strength=0.2, light=(cxx, by + 300), radius=2400)
    frame(L(30) + 0.35, bx + 20, by, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, light=(rx + 620, by - 250), radius=2400)
    frame(t_five + 0.3, bx + 25, by + 10, SW, SH, zoom=Z * 1.045, rot=-0.1, strength=0.2, light=(rx + 620, by - 100), radius=2400)
    frame(E(30) - 0.15, bx + 25, by + 10, SW, SH, zoom=Z * 1.05, rot=-0.15, strength=0.2, light=(rx + 620, by), radius=2500)

    # ================================================================ C  the cash was small; the promise mattered more: 31-32
    cx, cy = ctx.st(3, 2)
    t_sm, t_ten, t_fy, t_more = W(31, "small"), W(31, "tenth"), W(32, "five"), W(32, "more")
    head("APPLE'S CASH  ·  SEPT 1997", cx - 1750, cy - 650, L(31) - 0.4, align="left", size=110)
    note("CASH, CASH EQUIVALENTS AND SHORT-TERM INVESTMENTS  ·  " + F.SRC_K97, cx - 1750, cy - 540, L(31) - 0.2,
         align="left", max_w=2750)
    k = 3200 / F.CASH[1997]
    X0, X1 = cx - 1600, cx + 1600
    y0, y1 = cy - 440, cy - 220
    add(Block(X0, y0, X1, y1, L(31) - 0.4, dur=0.6, rgb=INK, radius=6, sfx=True))
    add(Land(X1, cy - 490, 150, F.CASH[1997], L(31) - 0.3, fmt=B, align="right"))
    ms = F.MSFT * k
    add(Rule((X0 + ms, y0), (X0 + ms, y1), t_sm - 0.15, dur=0.25, width=16, rgb=PAPER))
    add(PenMark("ellipse", X0 + ms / 2, (y0 + y1) / 2, ms + 230, 340, t_in=t_sm - 0.05, dur=0.5, width=14, seed=7, rgb=RED))
    add(Txt(f"MICROSOFT'S {M(F.MSFT)}", X0, cy - 55, 110, t_sm + 0.15, align="left", track=0.05))
    for i in range(1, 10):                                          # the bar ruled into tenths
        xi = X0 + i * (X1 - X0) / 10
        add(Rule((xi, y0 + 14), (xi, y1 - 14), t_ten - 0.3 + 0.03 * i, dur=0.2, width=7, rgb=PAPER, dash=(22, 16)))
    assert round(F.msft_share_of_cash * 100) == 10
    add(Txt(f"≈ {round(F.msft_share_of_cash * 100)}%", cx - 700, cy - 55, 170, t_ten, align="left"))
    add(Txt("OF THE CASH", cx - 250, cy - 55, 100, t_ten + 0.15, rgb=MUTE, align="left", track=0.08))
    add(Balance(cx + 250, cy + 230, L(32) - 0.45,
                left=dict(t=L(32) - 0.3, kind="block", text=M(F.MSFT), w=420, h=200),
                right=dict(t=t_fy - 0.05, kind="cells", n=F.MSFT_YEARS, cell=105, gap=20, label=f"OFFICE  ·  {F.MSFT_YEARS} YEARS"),
                tilt=8.0, t_tilt=t_more - 0.1, half=900, drop=330, pan_w=700, foot=cy + 740))
    note("THE BALANCE: AN ILLUSTRATION", cx - 1600, cy + 720, L(32) - 0.2, align="left")
    frame(L(31) + 0.45, cx - 60, cy, SW, SH, rot=-0.2, strength=0.2, light=(cx, cy - 330), radius=2600)
    frame(t_sm + 0.25, cx - 60, cy - 10, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(cx - 1300, cy - 300), radius=2400)
    frame(t_ten + 0.3, cx - 55, cy, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, light=(cx - 900, cy - 200), radius=2500)
    frame(L(32) + 0.3, cx - 50, cy + 20, SW, SH, zoom=Z * 1.03, rot=0.1, strength=0.2, light=(cx + 250, cy + 380), radius=2400)
    frame(t_more + 0.3, cx - 45, cy + 30, SW, SH, zoom=Z * 1.045, rot=0.2, strength=0.2, light=(cx + 250, cy + 420), radius=2400)
    frame(E(32) - 0.15, cx - 45, cy + 30, SW, SH, zoom=Z * 1.05, rot=0.2, strength=0.2, light=(cx + 250, cy + 420), radius=2400)

    # ================================================================ D  boos and jeers; the notion: lines 33-34
    dx, dy = ctx.st(3, 3)
    t_boo, t_for, t_mic = W(33, "boos"), W(34, "for"), W(34, "Microsoft")
    t_fade = L(34) - 0.05                                           # the excerpt sinks away before the push-in reaches it
    head("THE REACTION", dx - 1750, dy - 650, L(33) - 0.4, align="left", size=110, t_out=t_fade)
    exx, exy, exw, exh = dx - 1100, dy + 10, 1300, 1150
    t_exc = L(33) + 0.35                                            # the clipping lands as the camera arrives ("Not everyone...")
    slot(exx, exy, exw, exh, L(33) - 0.4, t_out=t_exc - 0.1)
    kw = dict(kicker=F.SRC_MAC + "\nTYPESET EXCERPT", text=f"… {F.Q_BOOS} …", size=115, rows_before=2, rows_after=1, rot=-0.8)
    exc = add(Excerpt(exx, exy, exw, exh, t_exc, t_out=t_fade, **kw))
    assert exc.margin(res) >= 0.07, exc.margin(res)
    back = E(34) + 0.6                                              # a copy returns once the camera has left (final pull-back)
    add(Excerpt(exx, exy, exw, exh, back, sfx=False, **kw))
    for (px, py), wd in exc.spans(res, "boos and jeers"):
        for t_, tout, d in ((t_boo + 0.05, t_fade, 0.5), (back, None, 0.01)):
            add(PenMark("underline", px, py + 75, wd + 30, 14, t_in=t_, dur=d, width=14, seed=2, rot=-0.8, rgb=RED, t_out=tout,
                        sfx=(d > 0.1)))
    QL = ["We have to let go", "of the notion that", "for Apple to win,", "Microsoft has to lose."]
    assert " ".join(QL) == F.Q_MACWORLD
    qx, qy = dx + 850, dy - 30
    slot(qx, qy, 1800, 1120, L(33) - 0.3, t_out=L(34) - 0.4)
    qs = add(QuoteSlip(qx, qy, 1800, 1120, L(34) - 0.3, lines=QL, size=140, rot=0.8,
                       source="STEVE JOBS  ·  MACWORLD BOSTON, AUG 6, 1997  ·  AS REPORTED BY MACLEAN'S"))
    sz = qs._size(res)
    for (i, t_) in ((2, t_for + 0.05), (3, t_mic + 0.05)):         # "for Apple to win, Microsoft has to lose."
        (px, py), wd = qs.spans(res)[i]
        add(PenMark("underline", px, py + sz * 0.5, wd + 30, 14, t_in=t_, dur=0.55, width=14, seed=11 + i, rot=0.8, rgb=RED))
    frame(L(33) + 0.45, dx - 10, dy, SW, SH, rot=0.2, strength=0.2, light=(exx, dy - 100), radius=2400)
    frame(t_boo + 0.3, dx - 5, dy + 10, SW, SH, zoom=Z * 1.03, rot=0.1, strength=0.2, light=(exx, dy + 150), radius=2400)
    frame(L(34) + 0.25, dx + 60, dy, SW, SH, zoom=Z * 1.04, rot=0.0, strength=0.2, light=(qx, dy - 100), radius=2400)
    # the close-up: zoom 1.25-1.28 is the most that keeps the whole slip between 5 % from the top and the caption line
    cam(W(34, "let") + 0.2, qx + 30, qy - 5, 1.25, 0.3, radius=2200, strength=0.2, light=(qx, qy))
    cam(t_mic + 0.3, qx + 30, qy - 8, 1.27, 0.35, radius=2200, strength=0.2, light=(qx, qy + 150))
    cam(E(34) - 0.2, qx + 35, qy - 10, 1.28, 0.4, radius=2200, strength=0.2, light=(qx, qy + 200))

    # ================================================================ E  a new board: line 35
    ex, ey = ctx.st(3, 4)
    t_brd, t_two, t_rep = W(35, "board"), W(35, "two"), W(35, "replaced")
    head("APPLE'S BOARD  ·  AUG 6, 1997", ex - 1750, ey - 650, L(35) - 0.45, align="left", size=110)
    xs = [ex - 1425 + i * 570 for i in range(6)]
    for i, x in enumerate(xs):
        slot(x, ey - 40, 520, 700, L(35) - 0.45 + 0.05 * i)
    rots = (-0.8, 0.6, -0.4, 0.7)
    for i, nm in enumerate(F.NEW_DIRECTORS):
        add(NameCard(xs[i], ey - 40, 520, 700, t_brd - 0.15 + 0.09 * i, kicker="DIRECTOR", name=nm, name_size=140, rot=rots[i],
                     bar=INK, sfx=(i == 0)))
        add(Tag("NEW", xs[i], ey + 120, 110, t_rep - 0.1 + 0.08 * i, rgb=INK, rot=rots[i], sfx=(i == 0)))
    for i in range(4, 4 + F.DIRECTORS_KEPT):
        add(Block(xs[i] - 260, ey - 390, xs[i] + 260, ey + 310, t_two - 0.05, rgb=PAPER_MUTE, alpha=0.22, radius=8, z=6))
        add(Txt("STAYED", xs[i], ey - 5, 105, t_two + 0.05, rgb=MUTE, track=0.12))
    note(f"THE NEW DIRECTORS, BY SURNAME  ·  {F.SRC_K97}", ex - 30, ey + 600, L(35) + 0.3, max_w=3300)
    frame(L(35) + 0.45, ex - 40, ey, SW, SH, rot=-0.2, strength=0.2, light=(ex - 300, ey - 100), radius=2600)
    frame(t_brd + 0.3, ex - 35, ey, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(ex - 570, ey - 50), radius=2600)
    frame(t_two + 0.3, ex - 30, ey + 10, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, light=(ex + 1140, ey - 50), radius=2500)
    frame(E(35) - 0.2, ex - 30, ey + 15, SW, SH, zoom=Z * 1.04, rot=0.1, strength=0.2, light=(ex - 570, ey + 100), radius=2600)

    # ================================================================ F  bought time; then cut, hard: line 36
    fx, fy = ctx.st(3, 5)
    t_mon, t_pro, t_bt, t_tim = W(36, "money"), W(36, "promise"), W(36, "bought"), W(36, "time")
    t_wht, t_cut, t_hrd = W(36, "What"), W(36, "cut"), W(36, "hard")
    slot(fx - 1550, fy - 335, 440, 230, L(36) - 0.4, t_out=t_mon - 0.2)
    slot(fx - 864, fy - 350, 640, 160, L(36) - 0.35, t_out=t_pro - 0.2)
    slot(fx + 80, fy - 200, 900, 700, L(36) - 0.3, t_out=t_bt - 0.3)
    add(Block(fx - 1750, fy - 440, fx - 1350, fy - 230, t_mon - 0.1, dur=0.3, rgb=INK, radius=6, sfx=True))
    add(Txt(M(F.MSFT), fx - 1550, fy - 295, 110, t_mon - 0.05, rgb=PAPER, z=72))
    add(Txt("THE MONEY", fx - 1550, fy - 120, 95, t_mon + 0.1, rgb=MUTE, track=0.1))
    add(Txt("+", fx - 1250, fy - 280, 160, t_pro - 0.15))
    add(DayCells(fx - 1150, fy - 400, F.MSFT_YEARS, F.MSFT_YEARS, 100, t_pro - 0.1, gap=18, appear=0.3, state="ink"))
    add(Txt("THE PROMISE", fx - 864, fy - 120, 95, t_pro + 0.1, rgb=MUTE, track=0.1))
    add(Txt("=", fx - 450, fy - 280, 160, t_bt - 0.1))
    add(Hourglass(fx + 80, fy - 200, 680, t_bt - 0.15, t0=t_tim, t1=E(36) + 1.8))
    add(Txt("TIME", fx + 80, fy + 390, 230, t_tim - 0.05, track=0.08))
    yc = fy + 565                                                   # the cut line
    add(Rule((fx - 1750, yc), (fx + 700, yc), t_wht - 0.1, dur=0.6, width=12, rgb=RED, dash=(40, 26)))
    add(Scissors(fx - 1560, fx + 620, yc, t_cut - 0.4, dur=0.9, size=300, snips=3, t_show=t_wht + 0.2))
    add(Txt("CUT", fx + 640, yc - 140, 200, t_cut - 0.05, rgb=RED, track=0.06))
    add(Arrow((fx + 700, yc), (fx + 2050, yc), t_hrd - 0.2, dur=0.5, width=16, head=80, rgb=RED, sfx=True))
    frame(L(36) + 0.45, fx - 460, fy, SW, SH, rot=-0.2, strength=0.2, light=(fx - 1200, fy - 300), radius=2400)
    frame(t_tim + 0.25, fx - 430, fy, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(fx + 80, fy - 100), radius=2500)
    frame(t_cut + 0.2, fx - 330, fy + 20, SW, SH, zoom=Z * 1.035, rot=0.1, strength=0.2, light=(fx + 200, fy + 450), radius=2500)
    frame(E(36) + 0.1, fx - 270, fy + 30, SW, SH, zoom=Z * 1.045, rot=0.3, strength=0.2, light=(fx + 700, fy + 450), radius=2500)
