"""Chapter 4  IV · THE VAULT  (lines 57-72: the two depositories and the word "demat", paper certificates and bad delivery,
NSE's words on the paper era, transfers only in demat today, WHO HOLDS IT (the depository, in your demat account, in your
name; you the beneficial owner; the app a window: OPEN QUESTION A answered), the owner's benefits, the CAS, demat accounts
vs people, "Now, the bill.").  Row 4 (y = 12,600), travelled RIGHT -> LEFT: stations 4A..4F at x = 27,000, 21,600 ... 0
(the dock is each tray's TOP-LEFT corner: kept free).

Stations (ctx.st(4, k), k = 0..5 in visiting order). Real objects on the trays; cards only for labels and sources:
    A k=0  lines 57-58  1B's card 4 again (4 · DEPOSITORY · NSDL / CDSL, lit on "depository"); two GENERIC steel locker
                        cabinets, one per depository: NSDL (OPERATING SINCE NOV 1996) and CDSL (SET UP 1999), each plate and
                        cabinet lit on its spoken letters; right: AS TOLD BY NSDL, the painted word DEMAT and COINED BY NSDL
                        lit on "coined" (SHARES IN ELECTRONIC FORM: SEBI's FAQ), the sources
    B k=1  lines 59-62  a GENERIC paper share certificate (ILLUSTRATION · NO REAL COMPANY OR DESIGN); a paper transfer drawn
                        as an orange arrow running on past the statutes' limit (2 MONTHS lands on "two months"); BAD DELIVERY
                        stamped on the certificate on "bad"; NSE's sentence on a RECREATION page (NSE MARKET REVIEW · 2000)
                        highlighted as the voice reads it; the certificate's corner tears off on "mutilation"; TRANSFERS:
                        DEMAT ONLY · SINCE 1 APR 2019 · SEBI on "only"
    C k=2  lines 63-66  WHO HOLDS IT? (lit on "holds"); a GENERIC locker cabinet labelled THE DEPOSITORY · NSDL / CDSL: on "in
                        your name" its name card (YOUR NAME) lights, the big door swings open and the carrier slides inside,
                        re-coded YOURS; BENEFICIAL OWNER: YOU on "beneficial", REGISTERED OWNER: THE DEPOSITORY / IN THE
                        COMPANY'S BOOKS / 'IN A FIDUCIARY CAPACITY' (SEBI FAQ); the generic phone's screen is a window onto
                        the compartment: on "window" its frame lights, two dashed sight lines run to the locker and 1C's
                        OPEN QUESTION A (DOES THE APP HOLD IT?, ring A) is stamped ANSWERED; DIVIDENDS · WHEN DECLARED and
                        A VOTE · AGM / EGM · E-VOTING ticked on their words (SEBI investor charter)
    D k=3  lines 67-68  a paper window envelope; on "statement" a GENERIC CAS page (RECREATION / EXAMPLE: YOUR NAME, PAN and
                        account as XXXX, an example holding) slides out and lands on "CAS"; the camera pushes in on the page;
                        SENT BY NSDL / CDSL is stamped on it on "directly"; pull back: NSDL's 'REFLECTS TRUE STATUS OF YOUR
                        INVESTMENTS' lights, the holding row is highlighted on "really hold"
    E k=4  lines 69-71  DEMAT ACCOUNTS · NSDL + CDSL on ONE TIER = 1 CRORE ACCOUNTS (a dark tag and a smaller tier than the
                        ONE TIER = ONE DAY of 1A / 3E): 4.09 CRORE (MAR 2020) on "four", 24.65 CRORE (30 NOV 2026) on
                        "twenty-four" (the last tier cut to .65), six brackets of the first row under the second and ≈ 6×
                        (COMPUTED · 24.65 ÷ 4.09) on "six times"; ACCOUNTS ≠ PEOPLE on "not"; 14 pale tiers (PALE TIER = 1
                        CRORE PEOPLE): 14 CRORE · UNIQUE NSE INVESTORS · 17 DEC 2026 on "fourteen"
    F k=5  line 72      a GENERIC receipt printer prints a CONTRACT NOTE strip; NEXT STOP: THE BILL on "Now" (the line is
                        0.93 s long: lit on its first word), 1C's card B on "bill"; the orange arrow out LEFT; the tray
                        sinks back
Every number comes from ctx.F (facts.py, the STAGE-3 BLOCK); facts land with Land ("?" until spoken) or as Plate subs
hidden until lit; tiers and brackets are pictures. Nothing is keyed after E(72) + 0.4; scene.py adds the turn (U4, J5)
and builds the courier from ctx.hop() / ctx.extra_keys.
"""
import kit
from kit import Txt

from items import (ACCENT, ACCENT_DEEP, DIMTXT, GHOST, INK, MUTE, Arrow, Bracket, Certificate, Check, DocPage, Envelope,
                   InkStamp, LitTxt, Locker, PaleTierRow, Ping, Plate, Ring, Rule, SlidePage, TickBox, TierRow, Till, Veil,
                   WindowPhone, wrap_words)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, note = ctx.add, ctx.frame, ctx.note
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731

    def hold(t_a, t_b, x, y, z0=0.885, z1=0.900, dx=-10.0, light=None, mid=None):
        """arrive on a station at t_a (framed), drift gently until t_b (mid = [(t, light)] extra light keys)"""
        frame(t_a, x, y, zoom=z0, strength=0.24, light=light)
        for (tm, lm) in (mid or []):
            u = (tm - t_a) / (t_b - t_a)
            frame(tm, x + dx * u, y + 4 * u, zoom=z0 + (z1 - z0) * u, strength=0.24, light=lm)
        frame(t_b, x + dx, y + 4, zoom=z1, strength=0.24, light=light if not mid else mid[-1][1])

    def tag(text, x, y, t, size=96, rgb=ACCENT, align="left", text_rgb=(255, 250, 244)):
        tg = kit.Tag(text, 0, 0, size, t, rgb=rgb, text_rgb=text_rgb)
        tg.x = x + (tg.width(res) / 2 if align == "left" else -tg.width(res) / 2)
        tg.y = y
        return add(tg)

    def land(x, y, size, text, t, spin_from, font="fig", rgb=INK, align="left", **k):
        return add(ctx.Land(x, y, size, 0, t, fmt=lambda v, s_=text: s_, spin_from=spin_from, font=font, rgb=rgb,
                            align=align, track=0.0, **k))

    def grid_doors(w, h, cols, rows, top=40.0, margin=40.0, gap=20.0):
        dw = (w - 2 * margin - (cols - 1) * gap) / cols
        dh = (h - top - margin - (rows - 1) * gap) / rows
        out = []
        for r in range(rows):
            for c_ in range(cols):
                out.append((-w / 2 + margin + dw / 2 + c_ * (dw + gap), -h / 2 + top + dh / 2 + r * (dh + gap), dw, dh))
        return out

    # ================================================================ A  two depositories; NSDL coined "demat": lines 57-58
    ax, ay = ctx.st(4, 0)
    ta = L(57) - 0.6
    t_dep, t_nsdl, t_cdsl = W(57, "depository"), W(57, "N S D L"), W(57, "C D S L")
    t_coined, t_demat = W(58, "coined"), W(58, "demat")
    add(Plate(ax + 1060, ay - 615, 1300, 240, ta, t_dep, F.DEP_CARD_S, subs=[F.DEP_CARD_SUB], size=112, sub_size=84, num="4"))
    CW, CH = 880.0, 800.0
    for i, (cx_, name, sub, tl) in enumerate(((ax - 1240, F.NSDL_NAME, F.NSDL_OPS_S, t_nsdl),
                                              (ax - 240, F.CDSL_NAME, F.CDSL_SET_S, t_cdsl))):
        add(Locker(cx_, ay + 270, CW, CH, ta + 0.05 * i, grid_doors(CW, CH, 3, 3), lit=[tl], sfx=False))
        add(Plate(cx_, ay - 255, 820, 230, ta + 0.05 * i, tl, name, subs=[sub], size=116, sub_size=84))
    tag(F.COINED_TAG_S, ax + 520, ay - 330, ta, size=84)
    add(LitTxt(F.DEMAT_WORD_S, ax + 520, ay - 20, 230, ta, t_coined, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, font="sten", align="left",
               track=0.02))
    add(LitTxt(F.COINED_S, ax + 520, ay + 125, 110, ta, t_coined, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
    add(LitTxt(F.DEMATZ_S, ax + 520, ay + 225, 84, ta, t_demat, rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    note(F.DEP_SRC_NSDL_S, ax + 520, ay + 440, ta, size=80, align="left")
    note(F.DEP_SRC_CDSL_S, ax + 520, ay + 530, ta, size=80, align="left")
    ctx.hop(4, 0, L(57) + 0.35)
    hold(L(57) + 0.45, E(58) - 0.05, ax, ay, light=(ax - 700, ay),
         mid=[(t_cdsl - 0.3, (ax - 300, ay + 100)), (t_coined - 0.3, (ax + 900, ay))])

    # ================================================================ B  paper, bad delivery, NSE's words, demat only: lines 59-62
    bx, by = ctx.st(4, 1)
    tb = L(59) - 0.6
    t_paper, t_much, t_two = W(59, "paper"), W(60, "much"), W(60, "two months")
    t_bad, t_theft, t_other, t_mut = W(60, "bad"), W(61, "theft"), W(61, "other"), W(61, "mutilation")
    t_only = W(62, "only")
    add(Certificate(bx - 1000, by - 10, 1400, 780, tb, F.CERT_TITLE_S, tear_t=t_mut))
    note(F.CERT_NOTE_S, bx - 1000, by + 470, tb, size=80)
    add(InkStamp(F.BAD_DELIVERY_S, bx - 930, by + 80, 120, t_bad, rot=-8))
    # the paper transfer: an orange arrow that runs on past the statutes' two months (no end date: none is published)
    X0, MPX = bx - 100, 600.0                                     # the transfer's start; 2 months = 600 px
    TY = by - 505
    add(Txt(F.TRANSFER_LBL_S, X0, by - 690, 84, tb, rgb=MUTE, align="left", track=0.06))
    add(Rule((X0, TY), (bx + 1720, TY), tb, dur=0.01, width=5, rgb=GHOST, dash=(26, 18)))
    add(Rule((X0, TY - 40), (X0, TY + 40), tb, dur=0.01, width=8, rgb=INK))
    add(Bracket(X0, X0 + MPX, TY - 70, t_two - 0.05, tick=40, dur=0.3, rgb=INK, width=8))
    land(X0 + MPX / 2, TY - 100, 96, F.STATUTE_S, t_two, tb, font="fig", rgb=INK, align="center")
    add(LitTxt(F.STATUTE_LBL_S, X0 + MPX + 60, TY - 100, 84, tb, t_two, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    add(Rule((X0, TY), (X0 + MPX, TY), t_much, dur=0.85, width=16, rgb=ACCENT))
    add(Arrow((X0 + MPX, TY), (bx + 1480, TY), t_two, dur=0.8, width=16, head=46, rgb=ACCENT))
    add(Rule((bx + 1520, TY), (bx + 1720, TY), t_two + 0.75, dur=0.3, width=10, rgb=ACCENT, dash=(20, 16)))
    lines = wrap_words(res, F.PAGE4_QUOTE, 66, 1860 * 0.80, "serif")
    assert len(lines) == 2 and lines[1].startswith("other"), lines        # highlighted as the voice reads each line
    hi = [(0, t_theft - 0.1), (1, t_other - 0.1)]
    add(DocPage(bx + 820, by + 100, 1860, 740, tb + 0.1, lines, size=66, header=F.PAGE4_HEAD_S, footer=F.RECREATION, hi=hi,
                at=1, rows=6, hsize=66, lead=1.62))
    add(Plate(bx + 820, by + 600, 1860, 230, tb + 0.15, t_only, F.DEMAT_ONLY_T_S, subs=[F.DEMAT_ONLY_D_S], size=104, sub_size=84))
    ctx.hop(4, 1, L(59) + 0.35)
    hold(L(59) + 0.45, E(62) - 0.05, bx, by, light=(bx - 900, by),
         mid=[(t_much - 0.3, (bx + 700, by - 500)), (t_bad - 0.3, (bx - 800, by + 100)), (t_theft - 0.4, (bx + 800, by + 100)),
              (t_only - 0.3, (bx + 700, by + 500))])

    # ================================================================ C  who holds it: the depository, in your name: lines 63-66
    cx, cy = ctx.st(4, 2)
    tc = L(63) - 0.6
    t_holds = W(63, "holds")
    t_name, t_benef, t_owner, t_window = W(64, "in your name"), W(65, "beneficial"), W(65, "owner"), W(65, "window")
    t_div, t_vote = W(66, "dividends"), W(66, "vote")
    add(LitTxt(F.WHO_S, cx - 880, cy - 575, 130, tc, t_holds, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left", track=0.04))
    # 1C's open question A, answered here (ring A as 1C drew it)
    RAX, RAY = cx + 400, cy - 625
    add(Ring(RAX, RAY, 62, tc, width=10, rgb=ACCENT, dur=0.01))
    add(LitTxt("A", RAX, RAY + 32, 92, tc, tc, rgb=ACCENT_DEEP, dim_rgb=ACCENT_DEEP, font="sten", track=0.0))
    add(Txt(F.LOOP_A_HEAD_S, RAX + 110, RAY - 22, 80, tc, rgb=MUTE, align="left", track=0.06))
    add(Txt(F.LOOP_A_Q_S, RAX + 110, RAY + 75, 96, tc, rgb=INK, align="left", track=0.04))
    add(InkStamp(F.ANSWERED_S, RAX + 500, RAY + 159, 80, t_window + 0.05, rot=-4))
    # the locker: the depository's cabinet; our compartment opens IN YOUR NAME and the carrier goes in
    LX, LY, LW, LH = cx - 1050, cy + 120, 1360.0, 1000.0
    doors = [(0.0, -150.0, 1240.0, 400.0), (-415.0, 360.0, 390.0, 250.0), (0.0, 360.0, 390.0, 250.0), (415.0, 360.0, 390.0, 250.0)]
    lk = add(Locker(LX, LY, LW, LH, tc, doors, band=(120, F.DEP_CAB_S), open_k=0, open_t=t_name + 0.15,
                    card=(LX, LY + 135, 580, 130, F.NAME_CARD_S, t_name)))
    I0 = lk.inner(0)
    CXIN, CYIN = I0.centerX() - 40, I0.centerY()
    dkx, dky = ctx.dock(4, 2)
    ctx.extra_keys += [(t_name + 0.15, dkx, dky), (t_name + 0.75, CXIN, CYIN), (267.85, CXIN, CYIN)]
    ctx.tags.append((t_name + 0.70, F.YOURS_S))
    add(Ping(CXIN, CYIN, t_name + 0.75, r=320, sfx=False))
    # the app: a window onto that account
    PX, PY, PW, PH = cx - 25, cy + 120, 520.0, 860.0
    ph = add(WindowPhone(PX, PY, PW, PH, tc, t_window, title=F.APP_SCREEN_S))
    wr = ph.win_rect()
    for (p0, p1) in (((wr.left(), wr.top()), (I0.right(), I0.top())), ((wr.left(), wr.bottom()), (I0.right(), I0.bottom()))):
        add(Rule(p0, p1, t_window, dur=0.4, width=8, rgb=ACCENT, dash=(24, 16)))
    note(F.GENERIC_APP, PX, cy + 700, tc, size=80)
    # the owner: beneficial vs registered (SEBI FAQ), then the owner's benefits (SEBI investor charter)
    RX = cx + 470
    add(LitTxt(F.OWNER_S, RX, cy - 300, 120, tc, t_benef, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left", track=0.04))
    add(LitTxt(F.REG_OWNER_S, RX, cy - 185, 88, tc, t_owner, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
    add(LitTxt(F.REG_SUB1_S, RX, cy - 100, 80, tc, t_owner, rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    add(LitTxt(F.REG_SUB2_S, RX, cy - 18, 80, tc, t_owner, rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    note(F.SRC_SEBI_FAQ, RX, cy + 68, tc, size=80, align="left")
    for j, (ttl, sub, tl) in enumerate(((F.DIV_S, F.DIV_SUB_S, t_div), (F.VOTE_S, F.VOTE_SUB_S, t_vote))):
        yy = cy + 300 + j * 175
        add(TickBox(RX + 55, yy - 35, 110, tc, tl, mark="tick"))
        add(LitTxt(ttl, RX + 150, yy, 104, tc, tl, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
        add(LitTxt(sub, RX + 150 + tw(ttl, 104) + 50, yy, 84, tc, tl, rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    note(F.SRC_RTA, cx + 1750, cy + 600, tc, size=80, align="right")
    ctx.hop(4, 2, L(63) + 0.35)
    hold(L(63) + 0.45, E(66) - 0.05, cx, cy, light=(cx - 300, cy - 400),
         mid=[(t_name - 0.6, (cx - 1000, cy)), (t_benef - 0.3, (cx + 900, cy - 200)), (t_window - 0.3, (cx - 300, cy)),
              (t_div - 0.3, (cx + 1000, cy + 350))])

    # ================================================================ D  the CAS: lines 67-68
    dx, dy = ctx.st(4, 3)
    td = L(67) - 0.6
    t_stmt, t_cas, t_direct, t_shows, t_really = W(67, "statement"), W(67, "C A S"), W(68, "directly"), W(68, "shows"), W(68, "really")
    EX, EY, EW, EH = dx - 1020, dy + 290, 1500.0, 760.0
    add(Envelope(EX, EY, EW, EH, td, part="back"))
    add(Envelope(EX, EY, EW, EH, td, part="front"))
    PGX, PGY, PGW, PGH = dx + 520, dy + 70, 1500.0, 1100.0
    add(SlidePage([(t_stmt, EX, EY + 60, 0.0), (t_cas - 0.05, PGX, PGY, -1.2)], PGW, PGH, t_stmt, F.CAS_ROWS, shown_t=t_cas,
                  size=64, header=F.CAS_PAGE_HEAD_S, footer=F.CAS_FOOT_S, hi=[(F.CAS_HOLD_ROW, t_really)], at=0, rows=9,
                  hsize=66, lead=1.5))
    add(InkStamp(F.CAS_SENT_S, PGX + 330, PGY - 10, 84, t_direct, rot=-5))
    add(LitTxt(F.CAS_S, EX - 630, EY - 120, 200, td, t_cas, rgb=ACCENT_DEEP, dim_rgb=(176, 166, 146), font="sten", align="left",
               track=0.04))                                     # the envelope's big CAS (wholly out of the push-in frame)
    add(LitTxt(F.CAS_QUOTE_S, dx - 880, dy - 670, 96, td, t_shows, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.03))
    note(F.CAS_SRC_S, dx - 880, dy - 580, td, size=80, align="left")
    ctx.hop(4, 3, 269.0, dur=0.9)                        # out of 4C's locker (267.85), then along the runner
    frame(L(67) + 0.45, dx, dy, zoom=0.885, strength=0.24, light=(dx - 1000, dy + 200))
    frame(t_stmt + 0.3, dx - 4, dy + 1, zoom=0.888, strength=0.24, light=(dx - 300, dy + 100))
    ctx.cam(t_cas + 0.55, PGX, PGY + 40, 1.30, radius=1500, strength=0.22, light=(PGX, PGY))
    ctx.cam(t_direct + 0.45, PGX - 4, PGY + 38, 1.32, radius=1500, strength=0.22, light=(PGX + 300, PGY))
    frame(t_shows + 0.15, dx - 6, dy + 2, zoom=0.890, strength=0.24, light=(dx - 200, dy - 300))
    frame(E(68) - 0.05, dx - 10, dy + 4, zoom=0.90, strength=0.24, light=(dx + 500, dy + 300))

    # ================================================================ E  accounts vs people: lines 69-71
    ex, ey = ctx.st(4, 4)
    te = L(69) - 0.6
    t4, t24, t6, t_not, t14 = W(69, "four"), W(70, "twenty-four"), W(70, "six times"), W(71, "not"), W(71, "fourteen")
    add(Txt(F.DEMAT_HEAD_S, ex - 880, ey - 680, 104, te, rgb=INK, align="left", track=0.05))
    note(F.DEMAT_SRC_S, ex - 880, ey - 590, te, size=80, align="left")
    tag(F.UNIT_CRORE, ex + 1750, ey - 790, te, size=88, rgb=INK, align="right")
    TW, TH, TG = 124.0, 196.0, 18.0                      # a smaller tier than 1A's day tier: a different unit
    X0 = ex - 1740
    R1Y, R2Y, R3Y = ey - 300, ey + 95, ey + 555
    for yy in (R1Y, R2Y, R3Y):
        add(Rule((X0, yy + TH / 2 + 14), (X0 + 24.65 * (TW + TG), yy + TH / 2 + 14), te, dur=0.01, width=4, rgb=GHOST, dash=(20, 16)))
    r1 = add(TierRow(X0, R1Y, F.TIERS_DEMAT[0], t4, w=TW, h=TH, gap=TG, rise=0.05))
    xr1 = r1.x_at(F.TIERS_DEMAT[0]) + 70
    land(xr1, R1Y + 55, 150, F.DEMAT_2020_S, t4, te, rgb=INK)
    add(LitTxt(F.ACCOUNTS_LBL_S + " · " + F.DEMAT_2020_SUB, xr1 + tw(F.DEMAT_2020_S, 150, "fig", 0.0) + 40, R1Y + 55, 84, te, t4,
               rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    r2 = add(TierRow(X0, R2Y, F.TIERS_DEMAT[1], t24, w=TW, h=TH, gap=TG, rise=0.035))
    land(X0, R2Y - 155, 150, F.DEMAT_2026_S, t24, te, rgb=ACCENT_DEEP)
    add(LitTxt(F.ACCOUNTS_LBL_S + " · " + F.DEMAT_2026_SUB, X0 + tw(F.DEMAT_2026_S, 150, "fig", 0.0) + 40, R2Y - 155, 84, te, t24,
               rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    seg = F.TIERS_DEMAT[0] * (TW + TG)
    for i in range(6):
        add(Bracket(X0 + i * seg + 8, X0 + (i + 1) * seg - 8, R2Y + TH / 2 + 50, t6 + 0.06 * i, tick=-30, dur=0.2, width=8,
                    sfx=(i == 0)))
    land(ex + 1740, R2Y - 155, 150, F.MULT_S, t6, te, rgb=ACCENT_DEEP, align="right")
    add(LitTxt(F.MULT_NOTE_S, ex + 1740 - tw(F.MULT_S, 150, "fig", 0.0) - 50, R2Y - 155, 80, t6, t6, rgb=MUTE, dim_rgb=MUTE,
               align="right", track=0.05))
    add(LitTxt(F.NEQ_S, X0, ey + 390, 120, te, t_not, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left", track=0.04))
    note(F.PEOPLE_SRC_S, ex + 1740, ey + 390, te, size=80, align="right")
    add(PaleTierRow(X0, R3Y, F.TIERS_PEOPLE, t14, w=TW, h=TH, gap=TG, rise=0.04))
    XP = X0 + F.TIERS_PEOPLE * (TW + TG) + 60
    land(XP, R3Y + 5, 140, F.INVESTORS_S, t14, te, rgb=ACCENT_DEEP)
    add(LitTxt(F.INVESTORS_SUB, XP, R3Y + 95, 80, te, t14, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    add(LitTxt(F.UNIT_PEOPLE_S, XP, R3Y + 180, 80, te, t14, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left", track=0.05))
    ctx.hop(4, 4, L(69) + 0.35)
    hold(L(69) + 0.45, 288.05, ex, ey, light=(ex - 900, ey - 300),
         mid=[(t24 - 0.3, (ex, ey + 50)), (t_not - 0.3, (ex - 600, ey + 450))])

    # ================================================================ F  the bill is next: line 72
    fx, fy = ctx.st(4, 5)
    tf = L(72) - 1.6                                      # laid out before the glide in (4F holds for under a second)
    t_now, t_bill = W(72, "Now"), W(72, "bill")
    add(Till(fx - 250, fy - 330, 900, tf, 288.6, 760, title=F.NOTE_HEAD_S, dur=1.6))
    add(LitTxt(F.NEXT_BILL_S, fx + 380, fy - 160, 130, tf, t_now, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="left", track=0.05))
    add(Plate(fx + 1060, fy + 260, 1380, 380, tf, t_bill, F.LOOP_B_CARD[1], subs=list(F.LOOP_B_CARD[2:]), size=96, sub_size=84,
              num=F.LOOP_B_CARD[0], subs_early=True))                           # 1C's open question B: answered at the next stop
    ctx.hop(4, 5, 289.15, dur=1.1)
    frame(289.20, fx, fy, zoom=0.890, strength=0.24, light=(fx - 200, fy))
    frame(E(72) - 0.15, fx - 8, fy + 3, zoom=0.90, strength=0.24, light=(fx + 500, fy))
    add(Arrow((fx - 1820, fy - 600), (fx - 2650, fy - 600), E(72) - 0.05, dur=0.35, width=18, head=60, rgb=ACCENT))
    add(Veil(ctx.board, fx - 1950, fy - 900, fx + 1950, fy + 900, E(72) + 0.25, strength=0.30))
