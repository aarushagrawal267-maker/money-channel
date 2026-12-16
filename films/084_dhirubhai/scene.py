"""084 DHIRUBHAI AMBANI: FROM A JOB IN YEMEN TO RELIANCE.  Vertical Short (1080x1920), wall look, sepia prints.
Remake of 038_dhirubhai: every number, date and quote comes from pipeline/specs/038_dhirubhai.py (re-checked below).

One board, one camera. A period map of the Arabian Sea is the spine; the story is pinned around it:

      A  HOOK (lines 1-2)                        G  THE LESSON (lines 12-13)
         question, portrait, Rs 11.76 lakh crore     THINK BIG. / BRING PEOPLE WITH YOU. / HOW YOU WIN MATTERS TOO.
         |  (red string)
      +--v-----------------------------  THE MAP  (lines 3, 5) ---------------------------------+
      |  YEMEN                                                   AGE 17            INDIA        |
      |     o ADEN  <------------- route out (line 3) ---------------o                          |
      |      \\_______________________ route back (line 5) _____________________> o MUMBAI       |
      |                                                         YARN   SPICES                   |
      +----|-------------------------------------------------------------------------|----------+
      C  ADEN (line 4)                           D  AGE 44 (line 6)
         1950s harbour slide, PETROL STATION,       AGE 44, NOV 1977, the BSE print
         then CLERK
      F  THE OTHER SIDE (lines 9-11)             E  THE 1977 ISSUE (lines 7-8)
         the Reuters sentence, highlighted;         the Business Standard sentence, highlighted;
         his own line                               Rs 2.8 crore; seven blocks of demand

The camera: hook -> down the string to Yemen -> wide over the sea as the route runs from India to Aden -> the Aden
cluster -> back up and along the return route to Mumbai -> down to AGE 44 -> the issue -> a whip left to the other
side -> a long rise over the whole map to the lesson -> the pull-back: hook, lesson and map (the Short loops).

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps heroes in the top
70 % / left 88 %; kit.CaptionBand keeps the caption band clean. Times come from the voice (kit.Timing).

Items written here (not in the kit; all reusable): MapLabel (letter-spaced map lettering), Slip (a pinned paper
card with a small heading and one big word), Blocks (a row of squares that pop one by one, the first in another
colour), Ping (a ring that spreads from a map point), and the helpers typeset() (a PaperDoc sized to its sentence)
and swipe() (highlighter strokes that follow the voice through a phrase).
Veil is copied from 080 (an old cluster sinks back into the cork; strength 1.0 leaves no patch on the wall look).
"""
import pathlib
import sys

import skia

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit"))    # films/_kit
import kit                                                                       # noqa: E402
from kit import GOLD, GREEN, Cam, CaptionBand, Num, Tag, Timing, Txt, end_card, fit  # noqa: E402
from engine import (INK, MUSTARD, RUST, Film, GeoMap, Item, PaperDoc, PenMark, Print, RegionFill, Route,  # noqa: E402
                    StringLine, XMarker, clamp, draw_pin, draw_text, drop_anim, ease_in_out, ease_out_back, ease_out_cubic,
                    paint, paper_fill, ramp, text_width, tile_image)

# ------------------------------------------------------------------ facts: pipeline/specs/038_dhirubhai.py
BORN_YEAR, DIED_YEAR, DIED_AGE = 1932, 2002, 69          # born 28 Dec 1932 (Britannica); died 6 July 2002, aged 69
ADEN_AGE = 17                                            # obituaries: left India at 17 for Aden
IPO_YEAR, IPO_SHARES, IPO_PRICE, OVERSUB = 1977, 2.8e6, 10, 7      # Business Standard (7 June 2012); RIL "Our history"
CRORE = 1e7
RIL_REV_FY26 = 1_175_919 * CRORE                         # RIL Q4 / FY2025-26 media release, 24 Apr 2026
RIL_REV_FY26_USD = 124.0e9

IPO_RAISED = IPO_SHARES * IPO_PRICE
assert IPO_RAISED == 2.8 * CRORE == 28e6                 # "two point eight crore rupees" = Rs 28 million
BIDS = IPO_RAISED * OVERSUB
assert abs(BIDS - 19.6 * CRORE) < 1                      # demand, about 7x the shares on offer
IPO_AGE = IPO_YEAR - BORN_YEAR - 1                       # Nov 1977, before his 28 Dec birthday
assert IPO_AGE == 44                                     # "at forty-four"
LAKH_CRORE = RIL_REV_FY26 / (1e5 * CRORE)
assert 11 < LAKH_CRORE < 12 and f"{LAKH_CRORE:.2f}" == "11.76"     # "over eleven lakh crore rupees"
assert round(RIL_REV_FY26_USD / 1e9) == 124              # about $124 billion
assert DIED_YEAR - BORN_YEAR - 1 == DIED_AGE             # 6 July 2002 is before his 70th birthday

Q_ISSUE = ("...issued 2.8 million equity shares of Rs 10 each in its first equity sale to the public investors "
           "in November 1977...")                        # Business Standard, 7 June 2012 (as quoted in the old spec)
Q_REUTERS = ("...prompted accusations that his success owed as much to manipulating government policy as to shrewd "
             "business decisions.")                      # Reuters obituary via Dawn, 8 July 2002
Q_AMBANI = "“Controversy is the price to be paid for success.”"      # Ambani, quoted in the same obituary

# ------------------------------------------------------------------ the board
LOOK = "wall"
K = 11000                                                # map scale: Aden and Mumbai about 5,100 px apart
XL, XR = -1980, 1980                                     # the two columns
CW = 3300                                                # cluster width
R3, R4 = 2900, 6550                                      # tops of the rows under the map
F_TOP = 7200
PAPER_INK = (40, 30, 22)
RED_INK = (150, 24, 20)                                  # route and pen on the parchment map
PARCHMENT = dict(sheet=(232, 224, 204), water=(178, 196, 190), land=(226, 212, 180), border=(128, 96, 64), relief=0.2,
                 neighbor=(214, 204, 182), neighbor_line=(150, 124, 92), dark=(176, 160, 132), dark_line=(120, 96, 70),
                 frame=(110, 86, 60))


# ------------------------------------------------------------------ items written for this film
class MapLabel(Item):
    """Lettering on a map sheet: letter-spaced type with no shadow, fading in. (x, y) = centre, baseline."""
    z = 26

    def __init__(self, text, x, y, size, t_in, rgb=PAPER_INK, font="serif", track=0.22, alpha=0.9, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.text, self.x, self.y, self.size, self.rgb, self.font, self.track, self.alpha = text, x, y, size, rgb, font, track, alpha

    def bounds(self, res):
        w = text_width(res, self.text, self.size, self.font, self.track) / 2 + 200
        return skia.Rect.MakeLTRB(self.x - w, self.y - self.size * 1.4, self.x + w, self.y + self.size * 0.6)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.45) * self.fade(t) * self.alpha
        if a > 0:
            draw_text(c, res, self.text, self.x, self.y, self.size, self.font, self.rgb, a, self.track, "center")


class Slip(Item):
    """A paper card pinned to the board: a small heading and one big word or two, in dark ink. It drops on like a
    print; the big word lands at t_text (default: with the card). (x, y) = centre."""
    z = 34

    def __init__(self, x, y, w, h, t_in, text, head=None, size=250, head_size=120, t_text=None, rot=0.0, bar=None,
                 pin=True, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot
        self.text, self.head, self.size, self.hs, self.bar, self.pin = text, head, size, head_size, bar, pin
        self.t_text = t_in + 0.12 if t_text is None else t_text

    def bounds(self, res):
        r = max(self.w, self.h) * 0.8 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.7, {})]

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in, 0.4)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 3 * lift); c.scale(s, s)
        off = 16 + 60 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((0, 0, 0), 0.55 * a, blur=20 + 46 * lift))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), a, 1.0)
        if self.bar is not None:
            c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H * 0.085), paint(self.bar, a))
        pad = W * 0.08
        if self.head:
            draw_text(c, res, self.head, -W / 2 + pad, -H / 2 + H * 0.14 + self.hs, self.hs, "cond", (112, 96, 78), a, 0.08, "left")
        ta = a * ramp(t, self.t_text, 0.18)
        if ta > 0:
            size = min(self.size, fit(res, self.text, W - 2 * pad, "cond", 0.04))
            draw_text(c, res, self.text, 0, H / 2 - H * 0.16, size, "cond", PAPER_INK, ta, 0.04, "center")
        if self.pin:
            draw_pin(c, 0, -H / 2 + H * 0.06, r=max(24, 0.022 * W), a=a)
        c.restore()


class Blocks(Item):
    """A row of n squares that pop one by one at `times`; the first takes `first` as its colour (the part), the
    others `rgb` (the multiples). (x, y) = centre of the row. block_x(i) -> centre of square i."""
    z = 30

    def __init__(self, x, y, n, times, size=400, gap=66, first=GOLD, rgb=GREEN, t_out=None, sfx=True):
        super().__init__(min(times), t_out, None, sfx)
        self.x, self.y, self.n, self.times, self.size, self.gap, self.first, self.rgb = x, y, n, list(times), size, gap, first, rgb

    def width(self):
        return self.n * self.size + (self.n - 1) * self.gap

    def block_x(self, i):
        return self.x - self.width() / 2 + self.size / 2 + i * (self.size + self.gap)

    def bounds(self, res):
        w = self.width() / 2 + 300
        return skia.Rect.MakeLTRB(self.x - w, self.y - self.size, self.x + w, self.y + self.size)

    def cues(self):
        return [("pop", tt, min(0.75, 0.4 + 0.05 * i), {}) for i, tt in enumerate(self.times)]

    def draw(self, c, res, t):
        fa = self.fade(t)
        if fa <= 0:
            return
        for i, tt in enumerate(self.times):
            a = fa * ramp(t, tt, 0.08)
            if a <= 0:
                continue
            k = ease_out_back(ramp(t, tt, 0.28), 2.0)
            s = self.size * k
            rgb = self.first if i == 0 else self.rgb
            r = skia.Rect.MakeXYWH(self.block_x(i) - s / 2, self.y - s / 2, s, s)
            c.drawRect(r.makeOffset(10, 20), paint((0, 0, 0), 0.5 * a, blur=18))
            c.drawRRect(skia.RRect.MakeRectXY(r, 34, 34), paint(rgb, a))
            c.drawRRect(skia.RRect.MakeRectXY(r.makeInset(26, 26), 20, 20), paint((255, 255, 255), 0.14 * a, stroke=10))


class Ping(Item):
    """A ring that spreads out from a point (a place on the map being named again)."""
    z = 33

    def __init__(self, x, y, t_in, r=70, rgb=GOLD, n=2, every=0.45, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.r, self.rgb, self.n, self.every = x, y, r, rgb, n, every

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r * 9, self.y - self.r * 9, self.x + self.r * 9, self.y + self.r * 9)

    def cues(self):
        return [("pop", self.t_in, 0.5, {})]

    def draw(self, c, res, t):
        fa = self.fade(t)
        for i in range(self.n):
            w = ramp(t, self.t_in + i * self.every, 0.9)
            if 0 < w < 1 and fa > 0:
                c.drawCircle(self.x, self.y, self.r * (1 + 6 * ease_out_cubic(w)), paint(self.rgb, 0.9 * fa * (1 - w), stroke=self.r * 0.5))


class Veil(Item):
    """Lets an old cluster sink back into the board: the board's own texture drawn over a world rectangle
    (no dark patch, which a dim-coloured Shade leaves on a textured board). t_out lifts it. From 080."""
    z = 90

    def __init__(self, film, x0, y0, x1, y1, t_in, t_out=None, strength=0.9, dur=0.5):
        super().__init__(t_in, t_out, None, False)
        self.board, self.strength, self.dur = film.board, strength, dur
        self.rect = skia.Rect.MakeLTRB(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        a = ease_in_out(ramp(t, self.t_in, self.dur)) * self.fade(t) * self.strength
        r = skia.Rect.MakeLTRB(max(self.rect.left(), res.view.left()), max(self.rect.top(), res.view.top()),
                               min(self.rect.right(), res.view.right()), min(self.rect.bottom(), res.view.bottom()))
        if a <= 0 or r.width() <= 0 or r.height() <= 0:
            return
        c.saveLayerAlpha(r, int(255 * clamp(a)))
        tile_image(c, res.image(self.board.texture, 1024), r, self.board.tile)
        c.restore()


def typeset(res, x, y_top, w, header, sentence, size, t_in, rot=0.0, lead=1.5, extra_rows=1, seed=21):
    """A PaperDoc sized to its sentence: header lines, one grey row, the real sentence, `extra_rows` grey rows.
    (x, y_top) = top centre. Returns the PaperDoc (its .h is the page height)."""
    probe = PaperDoc(0, 0, w, 1000, sentence=sentence, sentence_size=size)
    n = len(probe.wrap(res))
    rg = size * lead
    hh = sum(s * 1.45 for _, s, _ in header)
    rows = n + 1 + extra_rows
    h = (hh + (rows + 1.0) * rg) / 0.89
    row_start = (0.09 * h + hh + 0.75 * rg) / h
    return PaperDoc(x, y_top + h / 2, w, h, rot=rot, t_in=t_in, rows=rows, sentence=sentence, sentence_row=1, sentence_size=size,
                    row_gap=rg, row_start=row_start, header=header, seed=seed)


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc); L, E, W = T.L, T.E, T.W
    dur = doc.duration
    film = Film(dur, fps=30, look=LOOK)
    S = kit.use_look(LOOK)
    film.look["vignette"] = 0.55                                                # heroes sit in the upper half of a tall frame
    film.fade_in, film.fade_out = 0.0, 0.25
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    add(CaptionBand(film))
    res = doc.res()

    def view(t, left, top, zoom, rot=0.0, light=None, radius=None, strength=0.45):
        """Camera key by the frame's LEFT and TOP edge (world px): for shots composed against the frame."""
        fw, fh = kit.frame(zoom, "short")
        film.cam(t, left + fw / 2, top + fh / 2, zoom, rot)
        lx, ly = light or (left + 0.44 * fw, top + 0.36 * fh)
        film.focus(t, lx, ly, radius or 2300 / zoom, strength)

    def swipe(page, phrase, t0, t1, seed, width):
        """Highlighter strokes over `phrase` on a PaperDoc, spread from t0 to t1 (one stroke per wrapped line)."""
        spans = page.phrase_spans(res, phrase)
        tot, t = sum(w for _, w in spans), t0
        for k, ((hx, hy), hw) in enumerate(spans):
            d = (t1 - t0) * hw / tot
            add(PenMark("highlight", hx, hy - width * 0.06, hw + width * 0.25, 0, t_in=t, dur=max(0.25, d * 0.9), width=width,
                        rot=page.rot, seed=seed + k))
            t += d
        return spans

    def mid(spans):
        return sum(p[0][0] for p in spans) / len(spans), sum(p[0][1] for p in spans) / len(spans)

    # ============================================================ THE MAP (always on the board)
    sea = add(GeoMap(doc.map("sea"), K, look=PARCHMENT))
    ADEN, MUMBAI, COAST = sea.place("Aden"), sea.place("Mumbai"), sea.place("IndiaCoast")
    sheet = sea.sheet()
    MAP_L, MAP_T, MAP_R, MAP_B = sheet.left(), sheet.top(), sheet.right(), sheet.bottom()
    add(MapLabel("ARABIAN SEA", 1950, 1850, 230, -1.0, rgb=(78, 104, 104), track=0.3, alpha=0.7))

    # ============================================================ A  1  the hook: everything on screen at frame 0
    QX, QW = XL, 3350
    AL = QX - QW / 2                                                            # the block's left edge
    q_lines = ["WHERE DID", "RELIANCE'S", "FOUNDER START?"]
    qs = min(fit(res, ln, QW, cap=700) for ln in q_lines)
    PW = 1250; m = doc.meta["P01"]; PH = PW * m["h"] / m["w"]; pb = 0.035 * PW
    NW = QW - (PW + 2 * pb) - 130                                               # the number column, right of the portrait
    NX = AL + QW - NW / 2
    s1 = fit(res, "₹11.76", NW, cap=900)
    s2 = min(fit(res, "LAKH CRORE", NW, cap=360), 360)
    col_h = s1 * 0.8 + s2 * 1.12 * 2 + 420 + 330                               # number, two words, the dollar line, the source
    A_H = qs * 2.8 + qs * 0.32 + 120 + max(PH + 2 * pb + 30 + 250 + 230, col_h)
    A_TOP = MAP_T - 800 - A_H
    y = A_TOP + qs * 0.8
    for i, ln in enumerate(q_lines):
        add(Txt(ln, QX, y, qs, -2.0, rgb=GOLD if i == 2 else S.ink, grunge=True))
        y += qs if i < 2 else 0
    q_bot = y
    add(PenMark("underline", QX, q_bot + qs * 0.15, kit.text_width(res, q_lines[2], qs, "cond", 0.04) * 1.02, qs * 0.05, t_in=0.08, dur=0.55,
                width=28, seed=2, rgb=GOLD))
    row = q_bot + qs * 0.32 + 120                                               # top of the portrait / number row
    px, py = AL + PW / 2 + pb, row + PH / 2 + pb
    add(Print("P01", px, py, PW, rot=-1.5, t_in=-1.0, sfx=False))
    p_bot = row + PH + 2 * pb
    add(Tag("DHIRUBHAI AMBANI", AL + 10, p_bot + 30, 172, -1.0, rot=-1.5, align="left", sfx=False))
    add(Txt(f"{BORN_YEAR}–{DIED_YEAR}  ·  NAIL ART: WAJID KHAN", AL + 20, p_bot + 30 + 250 + 190, 150, -1.0, rgb=S.mute, align="left",
            track=0.06, max_w=PW + 2 * pb))
    ny = row + s1 * 0.8                                                         # baseline of the number
    add(Num(NX, ny, s1, LAKH_CRORE, -1.0, decimals=2, prefix="₹", rgb=GOLD, sfx=False, max_w=NW, grunge=True))
    add(Txt("LAKH CRORE", NX, ny + s2 * 1.12, s2, -1.0, rgb=GOLD))
    add(Txt("A YEAR", NX, ny + s2 * 2.24, s2, -1.0))
    y_usd = ny + s2 * 2.24 + 330
    t_usd = W(1, "year") - 0.1
    add(Txt(f"≈ ${RIL_REV_FY26_USD / 1e9:.0f} BILLION", NX, y_usd, 270, t_usd, max_w=NW))
    add(Txt("RELIANCE REVENUE, FY2025-26", NX, y_usd + 250, 165, -1.0, rgb=S.mute, track=0.06, max_w=NW))
    add(Txt("RIL RESULTS, 24 APR 2026", NX, y_usd + 250 + 205, 165, -1.0, rgb=S.mute, track=0.06, max_w=NW))
    A_BOT = max(p_bot + 30 + 250 + 230, y_usd + 250 + 205 + 40)
    a_cy, a_h = (A_TOP + A_BOT) / 2, A_BOT - A_TOP
    cue("boom", 0.02, 0.45)
    t11 = W(1, "eleven")
    add(PenMark("ellipse", NX - 20, ny - s1 * 0.36, NW * 1.03, s1 * 1.1, t_in=t11 + 0.05, dur=0.6, width=30, seed=8, rot=-1.5, rgb=GOLD))
    add(PenMark("underline", NX, y_usd + 75, NW * 0.8, 30, t_in=W(1, "Reliance") + 0.05, dur=0.4, width=24, seed=5, rgb=GOLD))

    z0 = cam.block(0.0, QX, a_cy, QW, a_h, rot=-0.5, strength=0.3, margin=0.93)
    film.focus_keys[-1] = (0.0, QX, a_cy, 5600, 0.26)                           # frame 0: the whole block lit
    for t, k, rot, lgt in ((t11 + 0.6, 1.02, 0.2, (NX - 250, ny - 250)), (t_usd + 0.45, 1.035, 0.4, (NX - 250, ny + 300)),
                           (E(1) + 0.15, 1.04, 0.4, (NX - 250, ny + 300))):
        cam.block(t, QX, a_cy, QW, a_h, rot=rot, zoom=z0 * k)                   # a slow push; nothing leaves the frame
        film.focus_keys[-1] = (t, lgt[0], lgt[1], 4300, 0.32)

    # ============================================================ 2  down the string to Yemen
    tag_bot = p_bot + 30 + 250
    t_yem = W(2, "Yemen")
    add(StringLine((AL + 330, tag_bot - 30), ADEN, t_in=L(2) + 0.05, dur=t_yem - L(2) - 0.1, sag=0.02, width=30, t_out=W(3, "left")))
    add(RegionFill(sea, ["Yemen"], RUST, t_yem - 0.15, to_rgb=MUSTARD, t_change=L(5)))
    YEM = (ADEN[0] + 760, ADEN[1] - 420)
    add(MapLabel("YEMEN", YEM[0], YEM[1], 380, t_yem, rgb=(250, 242, 226), font="label", track=0.16, alpha=1.0))
    add(Veil(film, AL - 250, A_TOP - 300, AL + QW + 250, A_BOT + 150, W(2, "started") + 0.1, L(12) - 0.45, 1.0))    # the hook sinks back into the cork

    cam.block(L(2) + 0.1, QX, a_cy + 150, QW, a_h, rot=0.3, zoom=z0 * 1.04)
    film.focus_keys[-1] = (L(2) + 0.1, px, py + 600, 4300, 0.32)
    cam(W(2, "job") + 0.05, AL + 900, (tag_bot + ADEN[1]) / 2 - 300, 0.8, -0.3, radius=3600, strength=0.4)    # half-way down the string
    cam(t_yem + 0.3, YEM[0] - 100, YEM[1] + 150, 0.82, 0.2, radius=2700, light=YEM)
    cam(E(2) + 0.2, YEM[0] - 80, YEM[1] + 160, 0.84, 0.3, radius=2700, light=YEM)

    # ============================================================ 3  the wide map: India -> Aden
    t17, t_left, t_aden = W(3, "seventeen"), W(3, "left"), W(3, "Aden")
    add(Tag(f"AGE {ADEN_AGE}", COAST[0] - 180, COAST[1] - 760, 430, t17, rot=-1.0, rgb=GOLD, align="right"))
    add(RegionFill(sea, ["India"], MUSTARD, W(3, "India") - 0.2, alpha=0.9))
    add(MapLabel("INDIA", MAP_R - 1010, -1330, 340, W(3, "India") - 0.1, font="label", track=0.14, alpha=0.95))
    add(XMarker(*COAST, None, t_in=t17 + 0.1, size=3.0, sfx=False))
    add(Route(COAST, ADEN, t_left - 0.1, dur=t_aden - t_left + 0.15, bend=-0.1, width=46, rgb=RED_INK))
    add(XMarker(*ADEN, None, t_in=t_aden, size=3.6))
    add(Tag("ADEN", ADEN[0] + 130, ADEN[1] + 110, 400, t_aden + 0.05, rot=-0.8, align="left"))
    add(PenMark("ellipse", YEM[0], YEM[1] - 130, 1750, 720, t_in=W(3, "today") + 0.05, dur=0.5, width=26, seed=6, rot=-2, rgb=(250, 242, 226)))

    # the wide frame is the map strip on top and, under it, his name and the crossing in huge type (gone before Aden's cards arrive)
    WIDE_L, WIDE_T = -3380, MAP_T - 900
    UX = WIDE_L + 0.44 * 7680
    t_name = t17 + 0.3
    add(Txt("DHIRUBHAI AMBANI", UX, MAP_B + 1150, 760, t_name, grunge=True, t_out=t_aden - 0.35, max_w=6000))
    add(Txt("LEAVES INDIA FOR ADEN", UX, MAP_B + 1950, 520, t_left - 0.05, rgb=GOLD, t_out=t_aden - 0.35, max_w=6000))
    add(Txt("OBITUARIES: REUTERS, VOA (JULY 2002)", UX, MAP_B + 2500, 300, t_left + 0.3, rgb=S.mute, track=0.06, t_out=t_aden - 0.35, max_w=6000))
    view(t17 + 0.4, WIDE_L, WIDE_T, 0.5, 0.0, light=(COAST[0] - 600, COAST[1] + 400), radius=5200, strength=0.26)
    view(t_left + 0.4, WIDE_L - 60, WIDE_T + 120, 0.515, -0.2, light=(600, 500), radius=5200, strength=0.26)
    cam(t_aden + 0.45, ADEN[0] + 680, ADEN[1] - 100, 0.92, 0.2, radius=2500, light=(ADEN[0] + 300, ADEN[1]), at=0.42)
    cam(E(3) + 0.15, ADEN[0] + 700, ADEN[1] - 80, 0.95, 0.4, radius=2500, light=(ADEN[0] + 500, ADEN[1] - 200), at=0.42)

    # ============================================================ C  4  Aden: the harbour slide, two jobs
    m3 = doc.meta["P03"]; AW = 3200; AH = AW * m3["h"] / m3["w"]; ab = 0.035 * AH
    a_py = R3 + ab + AH / 2
    add(StringLine(ADEN, (XL, R3 + 60), t_in=L(4) - 0.2, dur=0.55, sag=0.02, width=26, t_out=L(5) + 0.3))
    add(Print("P03", XL, a_py, AW, rot=-1.0, t_in=L(4) - 0.05))
    a_bot = R3 + AH + 2 * ab
    add(Tag("ADEN HARBOUR, THE 1950s", XL, a_bot + 30, 230, L(4) + 0.3, rot=-1.0))
    cy = a_bot + 30 + 288 + 190 + 380                                           # centre of the two cards
    t_pet, t_clk = W(4, "petrol") - 0.1, W(4, "clerk") - 0.1
    add(Slip(XL - 850, cy, 1600, 760, t_pet, "PETROL STATION", head="FIRST JOBS", size=255, rot=-1.4))
    add(Slip(XL + 850, cy + 20, 1600, 760, t_clk, "CLERK", head="THEN", size=330, rot=1.1))
    add(PenMark("arrow", XL, cy - 60, 520, 150, t_in=W(4, "then") - 0.05, dur=0.35, width=26, seed=3, rgb=kit.PEN))
    add(Txt("OBITUARIES: REUTERS AND VOA, JULY 2002", XL, cy + 380 + 300, 190, W(4, "say") - 0.1, track=0.06, max_w=CW))
    add(Txt("ACCOUNTS OF THESE EARLY DETAILS VARY", XL, cy + 380 + 300 + 240, 170, W(4, "then") + 0.1, rgb=S.mute, track=0.06, max_w=CW))
    C_BOT = cy + 380 + 300 + 240 + 60

    cam(L(4) + 0.45, XL, a_py + 500, 0.93, -0.4, radius=2600, light=(XL, a_py))
    cam(t_pet + 0.45, XL, a_py + 900, 0.96, -0.1, radius=2700, light=(XL - 600, cy - 100))
    cam(t_clk + 0.3, XL, a_py + 940, 0.97, 0.2, radius=2700, light=(XL + 600, cy - 100))
    cam(E(4) - 0.05, XL, a_py + 950, 0.975, 0.3, radius=2700, light=(XL + 600, cy - 100))

    # ============================================================ 5  the route back: Mumbai, yarn and spices
    t_mum = W(5, "Mumbai")
    t_r2 = E(4) - 0.2
    add(Route(ADEN, MUMBAI, t_r2, dur=t_mum - t_r2 + 0.2, bend=0.2, width=46, rgb=RED_INK))
    add(XMarker(*MUMBAI, None, t_in=t_mum + 0.15, size=3.6))
    add(Tag("MUMBAI", MUMBAI[0] + 90, MUMBAI[1] - 540, 350, t_mum + 0.2, rot=0.8, align="left"))
    add(Veil(film, XL - CW / 2 - 250, R3 - 150, XL + CW / 2 + 250, C_BOT + 200, E(4) + 0.1, L(12) - 0.45, 1.0))   # Aden's cards sink back
    t_yarn, t_spice = W(5, "yarn") - 0.08, W(5, "spices") - 0.08
    add(Slip(950, 1010, 1040, 640, t_yarn, "YARN", head="HE TRADED", size=330, rot=-1.5))
    add(Slip(2110, 1060, 1040, 640, t_spice, "SPICES", head="AND", size=330, rot=1.3))

    view(L(5) + 0.2, -2300, MAP_T - 1500, 0.62, 0.0, light=(300, 700), radius=3800, strength=0.32)            # rising over the sea
    cam(t_mum + 0.5, 2080, 150, 0.84, 0.2, radius=2900, light=(MUMBAI[0] - 300, MUMBAI[1] + 200))
    cam(t_spice + 0.35, 2090, 380, 0.87, 0.4, radius=2700, light=(1550, 900))
    cam(E(5) + 0.1, 2095, 400, 0.875, 0.4, radius=2700, light=(1550, 900))

    # ============================================================ D  6  age 44: Reliance goes public
    m2 = doc.meta["P02"]; BW = 1500; BH = BW * m2["h"] / m2["w"]; bb = 0.035 * BW
    b_px, b_py = XR + CW / 2 - BW / 2 - bb - 40, R3 + bb + BH / 2
    add(StringLine(MUMBAI, (b_px, R3 + 60), t_in=L(6) - 0.25, dur=0.55, sag=0.02, width=26, t_out=L(7) + 0.5))
    add(Print("P02", b_px, b_py, BW, rot=1.2, t_in=L(6) - 0.05))
    b_bot = R3 + BH + 2 * bb
    add(Tag("BOMBAY STOCK EXCHANGE", b_px, b_bot + 30, 165, W(6, "took") + 0.1, rot=1.2))
    add(Txt("MODERN PHOTO", b_px, b_bot + 30 + 206 + 190, 150, W(6, "took") + 0.3, rgb=S.mute, track=0.06))
    DL = XR - CW / 2                                                            # left edge of the type column
    DW = CW - BW - 2 * bb - 200
    t44 = W(6, "forty")
    add(Num(DL, R3 + 760, 700, IPO_AGE, t44, dur=0.01, align="left", fmt=lambda v: f"AGE {v:.0f}", spin_from=L(6) - 0.1, hit=0.4,
            max_w=DW, grunge=True))
    add(Tag(f"NOV {IPO_YEAR}", DL, R3 + 930, 330, W(6, "took") - 0.05, rot=-0.8, rgb=GOLD, align="left"))
    add(Txt("TAKES RELIANCE", DL, R3 + 1830, 300, W(6, "Reliance") - 0.1, align="left", max_w=DW))
    add(Txt("PUBLIC", DL, R3 + 2180, 300, W(6, "public") - 0.1, align="left", rgb=GOLD, max_w=DW))

    cam(L(6) + 0.4, XR, R3 + 1050, 0.97, -0.3, radius=2600, light=(XR - 500, R3 + 800), at=0.4)
    cam(W(6, "public") + 0.3, XR, R3 + 1100, 1.0, -0.1, radius=2600, light=(XR + 300, R3 + 1000), at=0.4)
    cam(E(6) + 0.1, XR, R3 + 1120, 1.005, 0.0, radius=2600, light=(XR + 300, R3 + 1000), at=0.4)

    # ============================================================ E  7-8  the 1977 issue
    page = add(typeset(res, XR, R4, CW, (("BUSINESS STANDARD", 200, "serif"), ("7 JUNE 2012, ON THE 1977 ISSUE", 105, "mono")),
                       Q_ISSUE, 178, L(7) - 0.2, rot=0.8, seed=7))
    add(Txt("PAGE TYPESET FOR THIS FILM  ·  WORDS AS PUBLISHED", XR, R4 + page.h + 230, 150, L(7) + 0.5, rgb=S.mute, track=0.06, max_w=CW))
    sp1 = swipe(page, "in November 1977", W(7, "nineteen") - 0.05, W(7, "I-P-O") - 0.1, 3, 215)
    sp2 = swipe(page, "first equity sale to the public", W(7, "I-P-O") - 0.05, W(7, "raised") + 0.1, 6, 215)
    sp3 = swipe(page, "2.8 million equity shares of Rs 10 each", W(7, "raised") + 0.12, W(7, "crore") - 0.05, 9, 215)
    n_y = R4 + page.h + 230 + 1230                                              # baseline of the big number
    t28 = W(7, "two")
    add(Txt("2.8 MILLION SHARES × ₹10 EACH", XR, n_y - 880, 250, W(7, "raised") - 0.05, track=0.05, max_w=CW))
    add(Num(XR, n_y, 900, IPO_RAISED / CRORE, t28, dur=0.01, decimals=1, prefix="₹", suffix=" CRORE", rgb=GOLD, hit=0.5,
            spin_from=W(7, "raised") + 0.05, max_w=CW, grunge=True))
    add(Txt(f"= ₹{IPO_RAISED / 1e6:.0f} MILLION, RAISED IN NOV {IPO_YEAR}", XR, n_y + 300, 215, W(7, "rupees") + 0.1, track=0.05, max_w=CW))
    t_over, t_sev = W(8, "oversubscribed"), W(8, "seven")
    bl_y = n_y + 300 + 450
    step = 0.085
    blocks = add(Blocks(XR, bl_y, OVERSUB, [t_over - 0.05] + [t_sev - 0.12 + step * i for i in range(OVERSUB - 1)], size=400, gap=66))
    assert blocks.width() <= CW
    add(Txt("ON OFFER", blocks.block_x(0) - 200, bl_y + 200 + 230, 185, t_over + 0.1, rgb=GOLD, align="left", track=0.05))
    add(Txt(f"DEMAND: {OVERSUB}× THE OFFER", blocks.block_x(OVERSUB - 1) + 200, bl_y + 200 + 230, 185, t_sev + 0.35, rgb=GREEN, align="right",
            track=0.05))
    add(Txt(f"≈ ₹{BIDS / CRORE:.1f} CRORE OF BIDS", XR, bl_y + 200 + 640, 300, t_sev + 0.5, max_w=CW))
    add(Txt("RIL, “OUR HISTORY”: OVERSUBSCRIBED SEVEN TIMES", XR, bl_y + 200 + 900, 150, W(8, "times") + 0.1, rgb=S.mute, track=0.06,
            max_w=CW))
    E_BOT = bl_y + 200 + 960

    sx, sy = mid(sp1 + sp2 + sp3)
    cam(L(7) + 0.35, XR, sy - 250, 0.98, 0.5, radius=2100, light=(XR, sy - 300), ax=0.475)
    cam(W(7, "I-P-O") + 0.2, XR, sy - 60, 1.02, 0.7, radius=1900, light=mid(sp2), ax=0.475)
    cam(W(7, "raised") + 0.45, XR, sy + 60, 1.03, 0.8, radius=1900, light=mid(sp3), ax=0.475)
    cam(t28 + 0.35, XR, n_y - 420, 0.9, 0.2, radius=2500, light=(XR, n_y - 300))
    cam(E(7) + 0.1, XR, n_y - 400, 0.91, 0.1, radius=2500, light=(XR, n_y - 300))
    cam(t_sev + 0.3, XR, bl_y - 500, 0.9, -0.2, radius=2600, light=(XR, bl_y))
    cam(E(8) + 0.15, XR, bl_y - 470, 0.91, -0.3, radius=2600, light=(XR, bl_y + 300))

    # ============================================================ F  9-11  the other side
    cue("riser", L(9) - 0.75, 0.4, dur=0.9)
    t_oth = W(9, "another") - 0.05
    add(Tag("THE OTHER SIDE", XL, F_TOP, 420, t_oth, rot=-0.8))
    rpage = add(typeset(res, XL, F_TOP + 720, CW, (("REUTERS OBITUARY", 200, "serif"), ("VIA DAWN, 8 JULY 2002", 105, "mono")),
                        Q_REUTERS, 178, L(10) - 0.3, rot=-0.8, seed=11))
    r1 = swipe(rpage, "prompted accusations", W(10, "accusations") - 0.1, W(10, "that") - 0.05, 21, 215)
    r2 = swipe(rpage, "that his success owed as much", W(10, "that"), W(10, "manipulating") - 0.25, 24, 215)
    r3 = swipe(rpage, "to manipulating government policy", W(10, "manipulating") - 0.2, W(10, "as to") - 0.05, 27, 215)
    r4 = swipe(rpage, "as to shrewd business decisions.", W(10, "as to"), E(10) - 0.1, 31, 215)
    q_top = F_TOP + 720 + rpage.h + 260
    qpage = add(typeset(res, XL + 60, q_top, CW - 240, (("DHIRUBHAI AMBANI, AS QUOTED BY REUTERS", 100, "mono"),), Q_AMBANI, 205, L(11) - 0.15,
                        rot=1.0, extra_rows=0, seed=5))
    q1 = swipe(qpage, "Controversy is the price", W(11, "controversy") - 0.05, W(11, "to be") - 0.05, 41, 245)
    q2 = swipe(qpage, "to be paid for success.", W(11, "to be"), E(11) - 0.1, 44, 245)
    add(Txt("PAGES TYPESET FOR THIS FILM  ·  WORDS AS PUBLISHED", XL, q_top + qpage.h + 250, 150, L(11) + 0.6, rgb=S.mute, track=0.06, max_w=CW))
    F_BOT = q_top + qpage.h + 320

    rx, ry = mid(r1 + r2 + r3 + r4)
    cam(t_oth + 0.4, XL, F_TOP + 1300, 0.9, -0.4, radius=2500, light=(XL, F_TOP + 300), ax=0.475)
    cam(L(10) + 0.45, XL, ry - 320, 0.98, -0.6, radius=2000, light=(XL, ry - 400), ax=0.475)
    cam(W(10, "success") + 0.3, XL, ry - 120, 1.01, -0.7, radius=1900, light=mid(r2), ax=0.475)
    cam(W(10, "government") + 0.2, XL, ry + 20, 1.025, -0.8, radius=1900, light=mid(r3), ax=0.475)
    cam(E(10) - 0.1, XL, ry + 120, 1.035, -0.9, radius=1900, light=mid(r4), ax=0.475)
    qx, qy = mid(q1 + q2)
    cam(W(11, "line") + 0.3, XL, qy - 250, 0.98, 0.6, radius=2100, light=(XL, qy), ax=0.475)
    cam(W(11, "paid") + 0.2, XL, qy - 200, 1.02, 0.9, radius=2000, light=(XL, qy), ax=0.475)
    cam(E(11) - 0.15, XL, qy - 190, 1.03, 1.0, radius=2000, light=(XL, qy), ax=0.475)

    # ============================================================ G  12-13  the lesson (top right, beside the hook)
    t_big, t_bring, t_with = W(12, "think") - 0.05, W(12, "bring") - 0.05, W(12, "investors") - 0.05
    t_how, t_mat = W(13, "how") - 0.05, W(13, "matters") - 0.05
    sg1 = fit(res, "THINK BIG.", CW, cap=900)
    sg2 = min(fit(res, "BRING PEOPLE", CW, cap=640), fit(res, "WITH YOU.", CW, cap=640))
    sg3 = min(fit(res, "HOW YOU WIN", CW, cap=600), fit(res, "MATTERS TOO.", CW, cap=600))
    g_h = 420 + 280 + sg1 * 0.8 + sg2 * 2.12 + 260 + sg3 * 2.1 + 120
    g_top = (A_TOP + A_BOT) / 2 - g_h / 2
    add(Tag("THE LESSON", XR, g_top, 330, L(12) + 0.1, rot=-0.8, rgb=GOLD))
    gy1 = g_top + 420 + 280 + sg1 * 0.8
    add(Txt("THINK BIG.", XR, gy1, sg1, t_big, rgb=GOLD, grunge=True))
    cue("impact", t_big, 0.35)
    add(Txt("BRING PEOPLE", XR, gy1 + sg2 * 1.12, sg2, t_bring))
    add(Txt("WITH YOU.", XR, gy1 + sg2 * 2.12, sg2, t_with))
    gy3 = gy1 + sg2 * 2.12 + 260 + sg3
    add(Txt("HOW YOU WIN", XR, gy3, sg3, t_how))
    add(Txt("MATTERS TOO.", XR, gy3 + sg3 * 1.05, sg3, t_mat))
    add(PenMark("underline", XR, gy3 + sg3 * 1.05 + sg3 * 0.2, kit.text_width(res, "MATTERS TOO.", sg3, "cond", 0.04), 40, t_in=t_mat + 0.2,
                dur=0.4, width=34, seed=9, rgb=kit.PEN))
    g_cy = g_top + g_h / 2

    film.cam(L(12) + 0.1, 150, 1500, 0.34, 0.0); film.focus(L(12) + 0.1, 0, 0, 9000, 0.25)                      # the rise over the map
    zg = cam.block(t_big + 0.3, XR, g_cy, CW, g_h, rot=0.3, margin=0.9, strength=0.4)
    film.focus_keys[-1] = (t_big + 0.3, XR, gy1 - 300, 2800, 0.45)
    cam.block(t_with + 0.4, XR, g_cy + 60, CW, g_h, rot=0.1, zoom=zg * 1.025)
    film.focus_keys[-1] = (t_with + 0.4, XR, gy1 + sg2 * 1.4, 2800, 0.45)
    cam.block(t_mat + 0.3, XR, g_cy + 100, CW, g_h, rot=-0.1, zoom=zg * 1.04)
    film.focus_keys[-1] = (t_mat + 0.3, XR, gy3 + sg3 * 0.4, 2800, 0.45)
    cam.block(E(13) + 0.25, XR, g_cy + 110, CW, g_h, rot=-0.1, zoom=zg * 1.045)
    film.focus_keys[-1] = (E(13) + 0.25, XR, gy3 + sg3 * 0.4, 2800, 0.45)

    # ============================================================ 14  the pull-back: hook, lesson, map (loops into line 1)
    t_fin = L(14) + 0.1
    add(Ping(*ADEN, W(14, "teenager") + 0.4, r=90))
    add(PenMark("ellipse", NX - 20, ny - s1 * 0.36 + 20, NW * 1.12, s1 * 1.22, t_in=W(14, "to") - 0.1, dur=0.5, width=44, seed=13, rot=1.5, rgb=GOLD))
    e = end_card(film, doc, "FROM A JOB IN YEMEN TO RELIANCE", (MAP_L, A_TOP, MAP_R, MAP_B + 200), t_move=t_fin + 0.9, t_in=t_fin + 0.5,
                 sub="SOURCES: RIL \u00b7 REUTERS \u00b7 VOA \u00b7 BUSINESS STANDARD (SEE DESCRIPTION)", keys=False, frac=0.045, margin=0.93)
    (ex, ey), ez = e.cam, e.zoom
    film.cam(t_fin + 0.9, ex, ey - 300, ez, 0.0); film.focus(t_fin + 0.9, ADEN[0] + 800, ADEN[1] - 300, 7000, 0.24)
    film.cam(W(14, "to") + 0.45, ex, ey - 300, ez * 0.992, 0.0); film.focus(W(14, "to") + 0.45, NX - 600, ny, 7500, 0.24)    # the light returns to the number
    film.cam(dur, ex, ey - 300, ez * 0.975, 0.0); film.focus(dur, NX - 600, ny, 7500, 0.24)
    return film
