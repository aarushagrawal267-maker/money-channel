"""081 HOW BUY NOW, PAY LATER MAKES MONEY (IT'S NOT INTEREST).  Vertical Short (1080x1920), studio look, green accent.
Remake of 021_bnpl: every number comes from pipeline/specs/021_bnpl.py (see script.json fact_notes).

One light board, one camera. The centrepiece is the money-flow diagram in the left column: YOU pay the
LENDER four notes of $50 at 0 % interest; THE STORE pays the lender about 3 % of the sale (the green
stream = the profit); later a red dashed loop adds the second stream, late fees. The camera goes down the
left column (hook, diagram, the $6.16 slice of a $200 sale), crosses to the right column at the store
(why a store pays: the 68 % ring), whips back up to the red loop, pans into the late-payment bars, climbs
to the stacking cluster and the rule, and pulls back over the whole board.

      HOOK  question, photo, 0% vs 3%          THE RULE  could you pay today?  planner photo
                                               STACKING  6 out of 10, the pile of plans
      YOU  ->  4 x $50, 0% interest   ..red..  THE CATCH / LATE FEES   bars 34 / 41 / 47 %
      THE LENDER                      ..loop.
      about 3% of every sale (green)
      THE STORE   WHY?                         WHY  shopper photo, MORE SALES, the 68 % ring
      one $200 sale: $6.16 | $193.84

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every
hero in the top 70 % / left 88 % of the frame; kit.CaptionBand keeps the caption band clean.
"""
import math
import pathlib
import sys

import skia

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit"))    # films/_kit
import kit                                                                       # noqa: E402
from kit import GOLD, Bars, Cam, CaptionBand, Donut, Flow, Node, Num, SplitBar, Tag, Timing, Txt, end_card, hook  # noqa: E402
from engine import (Film, Item, PenMark, Print, Stamp, clamp, draw_text, ease_in_out, ease_out_back,   # noqa: E402
                    ease_out_cubic, paint, ramp, tile_image)

# ------------------------------------------------------------------ facts: copied from pipeline/specs/021_bnpl.py
MERCHANT_FEE_2021 = 0.0308                        # CFPB (Sept 2022), sec. 4.2.1: fee charged to partner merchants, 2021
OVERSPEND_2026 = 68                               # LendingTree BNPL survey, March 2026 (self-reported)
LATE = {"2024": 34, "2025": 41, "2026": 47}       # LendingTree late-payment surveys (self-reported)
STACKED_2022 = 0.628                              # CFPB (Jan 2025): borrowers with several loans at once, 2022
PRICE, N = 200, 4
INST = PRICE / N
FEE = PRICE * MERCHANT_FEE_2021
STORE_GETS = PRICE - FEE
assert INST == 50                                                                 # "four payments of fifty"
assert 2.5 < MERCHANT_FEE_2021 * 100 < 3.5 and round(MERCHANT_FEE_2021 * 100) == 3  # "about three percent"
assert 5.5 < FEE < 6.5 and round(FEE, 2) == 6.16 and round(STORE_GETS, 2) == 193.84  # "about six dollars on two hundred"
assert LATE["2026"] - LATE["2024"] == 13                                          # up 13 points in two years
assert 0.6 <= STACKED_2022 < 0.65 and round(STACKED_2022 * 10) == 6               # "about six in ten"

# ------------------------------------------------------------------ the look
LOOK = "studio"
INK = (16, 28, 50)                                # brand navy as the ink of a light board
ACC = (14, 124, 68)                               # the one accent: money green, dark enough to be type
ACCF = (30, 168, 96)                              # the same green as a fill (streams, the slice, tags)
BAD = (198, 44, 36)                               # the catch (late fees): type and fills
SOFT = (74, 86, 108)                              # the big, quiet part of a bar
PALE = (228, 243, 232)                            # banknote paper

# ------------------------------------------------------------------ the board
XL, XR = -2350, 2350                              # column centres
COLW = 3400
TOP = -3000                                       # top of the hook
RTOP = -3300                                      # top of the right column (the rule)
GX = 0                                            # the red loop runs down the gutter between the columns
XB = XR + 250                                     # centre of the late-payment bars
NH = 950                                          # height of a diagram box


def top_at(y_top, zoom, at=0.36):
    """Hero y for kit.Cam so that the top edge of the frame sits at world y_top."""
    return y_top + at * kit.FORMATS["short"]["fh"] / zoom


def lerp(a, b, u):
    return tuple(int(x + (y - x) * u) for x, y in zip(a, b))


# ------------------------------------------------------------------ custom items (reusable: see the report)
class Veil(Item):
    """Lets an old cluster sink back into the board: the board's own texture is drawn over a world
    rectangle (no dark patch, which a dim-coloured Shade leaves on a light board). t_out lifts it for the
    final pull-back. (Same item as in 080.)"""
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


class Notes(Item):
    """A row of banknotes that pop in one at a time, each with its own label ("$50"). (x, y) = centre of
    the row. note_x(i) gives each note's centre."""
    z = 22

    def __init__(self, x, y, labels, times, w=600, h=330, pitch=680, rgb=ACC, paper=PALE, tilt=2.2, t_out=None, sfx=True):
        super().__init__(min(times), t_out, None, sfx)
        self.x, self.y, self.labels, self.times, self.w, self.h, self.pitch = x, y, list(labels), list(times), w, h, pitch
        self.rgb, self.paper, self.tilt = rgb, paper, tilt

    def note_x(self, i):
        return self.x + (i - (len(self.labels) - 1) / 2) * self.pitch

    def bounds(self, res):
        half = self.pitch * (len(self.labels) - 1) / 2 + self.w
        return skia.Rect.MakeLTRB(self.x - half, self.y - self.h * 1.5, self.x + half, self.y + self.h * 1.5)

    def cues(self):
        return [("pop", ti, 0.6, {}) for ti in self.times]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        for i, (lab, ti) in enumerate(zip(self.labels, self.times)):
            ua = ramp(t, ti, 0.12) * a
            if ua <= 0:
                continue
            u = ease_out_back(ramp(t, ti, 0.34), 1.7)
            c.save(); c.translate(self.note_x(i), self.y - (1 - u) * H * 0.5); c.rotate((-1 if i % 2 else 1) * self.tilt * u)
            c.scale(0.7 + 0.3 * u, 0.7 + 0.3 * u)
            rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 34, 34)
            c.save(); c.translate(8, 18); c.drawRRect(rr, paint((0, 0, 0), 0.22 * ua, blur=22)); c.restore()
            c.drawRRect(rr, paint(self.paper, ua))
            c.drawRRect(rr, paint(self.rgb, ua, stroke=14))
            inner = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2 + 34, -H / 2 + 34, W - 68, H - 68), 18, 18)
            c.drawRRect(inner, paint(self.rgb, 0.45 * ua, stroke=6))
            for sx in (-1, 1):
                c.drawCircle(sx * (W / 2 - 92), 0, 26, paint(self.rgb, 0.55 * ua))
            draw_text(c, res, lab, 0, H * 0.235, H * 0.66, "cond", self.rgb, ua, 0.02, "center")
            c.restore()


class People(Item):
    """Rows of person pictograms. They appear together (a short stagger); the first `k` then turn to
    rgb_on, one after another from t_on (six of every ten, three of every four ...)."""
    z = 22

    def __init__(self, x, y, n=10, k=6, t_in=0.0, t_on=None, per_row=5, r=170, pitch=380, row_gap=None, rgb=SOFT, rgb_on=BAD,
                 stagger=0.035, on_stagger=0.07, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.n, self.k, self.per_row, self.r, self.pitch = x, y, n, k, per_row, r, pitch
        self.row_gap = row_gap or r * 3.0
        self.t_on = t_in + 0.5 if t_on is None else t_on
        self.rgb, self.rgb_on, self.stagger, self.on_stagger = rgb, rgb_on, stagger, on_stagger
        self.rows = math.ceil(n / per_row)

    def pos(self, i):
        row, col = divmod(i, self.per_row)
        return (self.x + (col - (self.per_row - 1) / 2) * self.pitch, self.y + (row - (self.rows - 1) / 2) * self.row_gap)

    def bounds(self, res):
        hw = self.pitch * self.per_row / 2 + self.r; hh = self.row_gap * self.rows / 2 + self.r
        return skia.Rect.MakeLTRB(self.x - hw, self.y - hh, self.x + hw, self.y + hh)

    def cues(self):
        return [("shimmer", self.t_in, 0.35, {})] + [("tick", self.t_on + self.on_stagger * i, 0.7, {}) for i in range(self.k)]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        r = self.r
        for i in range(self.n):
            ti = self.t_in + self.stagger * i
            ua = ramp(t, ti, 0.15) * a
            if ua <= 0:
                continue
            u = ease_out_back(ramp(t, ti, 0.3), 1.5)
            on = ramp(t, self.t_on + self.on_stagger * i, 0.18) if i < self.k else 0.0
            pop = 1 + 0.16 * math.sin(math.pi * clamp(on)) if 0 < on < 1 else 1.0
            rgb = lerp(self.rgb, self.rgb_on, on)
            x, y = self.pos(i)
            c.save(); c.translate(x, y); c.scale(u * pop, u * pop)
            c.drawCircle(0, -r * 0.78, r * 0.40, paint(rgb, ua))
            body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-r * 0.70, -r * 0.24, r * 0.70, r * 1.16), r * 0.46, r * 0.46)
            c.drawRRect(body, paint(rgb, ua))
            c.restore()


class Pile(Item):
    """Cards that drop onto a pile one by one, each a step lower and tilted a little: several plans (bills,
    loans, subscriptions) running at the same time. Each card has a label and a row of `dots` (payments
    still to come). (x, y) = centre of the first card."""
    z = 24

    def __init__(self, x, y, labels, times, w=1300, h=400, step=(60, 330), dots=4, rgb=INK, dot_rgb=BAD, panel=(252, 252, 250),
                 t_out=None, sfx=True):
        super().__init__(min(times), t_out, None, sfx)
        self.x, self.y, self.labels, self.times, self.w, self.h, self.step = x, y, list(labels), list(times), w, h, step
        self.dots, self.rgb, self.dot_rgb, self.panel = dots, rgb, dot_rgb, panel

    def bounds(self, res):
        n = len(self.labels)
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h * 2, self.x + self.w + abs(self.step[0]) * n, self.y + self.h + self.step[1] * n)

    def cues(self):
        return [("pop", ti, 0.7, {}) for ti in self.times]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        for i, (lab, ti) in enumerate(zip(self.labels, self.times)):
            ua = ramp(t, ti, 0.1) * a
            if ua <= 0:
                continue
            u = ease_out_cubic(ramp(t, ti, 0.28))
            tilt = (-2.6, 2.0, -1.2, 2.8)[i % 4]
            c.save(); c.translate(self.x + self.step[0] * i, self.y + self.step[1] * i - (1 - u) * 420); c.rotate(tilt * (0.3 + 0.7 * u))
            rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 44, 44)
            c.save(); c.translate(10, 24); c.drawRRect(rr, paint((0, 0, 0), 0.26 * ua, blur=28)); c.restore()
            c.drawRRect(rr, paint(self.panel, ua))
            c.drawRRect(rr, paint(self.rgb, ua, stroke=14))
            draw_text(c, res, lab, -W / 2 + W * 0.07, H * 0.17, H * 0.5, "cond", self.rgb, ua, 0.04, "left")
            dr = H * 0.105
            for k in range(self.dots):
                cx = W / 2 - W * 0.07 - dr - k * dr * 2.7
                c.drawCircle(cx, 0, dr, paint(self.dot_rgb, ua, stroke=12))
            c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    S = kit.use_look(LOOK)
    kit._cur.update(ink=INK, accent=ACC, good=ACC, bad=BAD)        # this film's ink and accent for every kit item made below
    S.ink, S.accent, S.good, S.bad = INK, ACC, ACC, BAD
    film.look["dim"] = (122, 118, 112)             # a softer falloff than the stock studio look: the light board stays light
    film.look["vignette"] = 0.26
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    add(CaptionBand(film))

    # ============================================================ 1-2  HOOK (frame 0: question, photo, 0% vs 3%)
    add(Tag("BUY NOW, PAY LATER", XL, TOP, 330, -2.0, rgb=INK, sfx=False))
    hk = hook(film, doc, "HOW DOES IT|MAKE MONEY?", x=XL, y=TOP + 560, w=3300, photo="P01", photo_max_h=1320,
              payoff=dict(left=dict(value=0, suffix="%", label="INTEREST YOU PAY", rgb=INK),
                          right=dict(value=round(MERCHANT_FEE_2021 * 100), suffix="%", rgb=ACC, sub="ABOUT, PER SALE")),
              source="CFPB STUDY, SEPT 2022  ·  2021 DATA", accent=ACC)
    v = hk.payoff
    HB = hk.bottom
    ly, ls = v.y - v.size * 0.95, v.size * 0.24
    t_store = W(2, "store") - 0.08
    add(Txt("WHO PAYS THIS?", v.right.x, ly, ls, -1.0, rgb=BAD, track=0.07, t_out=t_store - 0.55))
    add(Tag("THE STORE PAYS", v.right.x, ly - ls * 1.05, ls * 1.12, t_store, rgb=ACCF, text_rgb=(255, 255, 255)))
    add(PenMark("underline", v.left.x, v.y + 95, 900, 40, t_in=W(1, "Zero") + 0.05, dur=0.4, width=26, seed=4, rgb=INK))
    add(PenMark("ellipse", v.right.x + 10, v.y - v.size * 0.36, 1380, 980, t_in=t_store + 0.18, dur=0.45, width=26, seed=7, rot=-2, rgb=ACC))
    cue("impact", 0.04, 0.45)
    cue("impact", t_store, 0.5)
    film.shake(t_store, 8, 0.3)
    hh, hcy = HB - TOP, (TOP + HB) / 2
    # the whole hook stays in the safe box for both lines: a slow push, then a jolt when the answer lands
    cam.block(0.0, XL, hcy, 3300, hh, rot=-0.5, strength=0.22, margin=0.875)
    cam.block(1.7, XL, hcy + 5, 3300, hh, rot=-0.3, strength=0.22, margin=0.89)
    cam.block(W(1, "make") + 0.3, XL, hcy + 10, 3300, hh, rot=0.0, strength=0.25, margin=0.905)
    for tk, dy, mg, rot in ((t_store + 0.3, -30, 0.95, 0.3), (E(2) + 0.12, -35, 0.958, 0.35)):   # the light leans to the 3%
        cam(tk, XL, hcy + dy, cam.fit(3300, hh, mg), rot, radius=3500, strength=0.32, light=(XL + 500, v.y - 400), at=0.35, ax=0.44)

    # ============================================================ 3-5  THE MONEY-FLOW DIAGRAM (left column, going down)
    Y1 = HB + 1300                                 # YOU
    Y2 = Y1 + 2500                                 # THE LENDER
    Y3 = Y2 + 2950                                 # THE STORE
    g1, g2 = Y1 + NH / 2, Y2 + NH / 2              # tops of the two gaps
    XF = XL - 1350                                 # both streams run down / up the left side
    t_back = W(13, "next") - 0.1                   # every veil lifts here, for the final pull-back
    add(Flow([(XL, HB + 170), (XL, Y1 - NH / 2 - 50)], L(3) - 0.3, dur=0.45, width=30, rgb=INK, tokens=False, gain=0.25))
    you = add(Node(XL, Y1, COLW, NH, L(3) - 0.12, rgb=INK))
    add(Txt("YOU", XL - 1450, Y1 + 110, 470, L(3) - 0.05, align="left"))
    add(Txt("THE SHOPPER", XL - 1440, Y1 + 330, 170, L(3) + 0.05, rgb=S.mute, align="left", track=0.08))
    add(Num(XL + 1470, Y1 + 190, 600, PRICE, W(3, "two") - 0.05, dur=0.01, prefix="$", align="right", hit=0.35))
    add(Flow([(XF, g1 + 40), (XF, Y2 - NH / 2 - 40)], W(3, "into") - 0.05, dur=0.6, width=90, rgb=INK, coin_rgb=GOLD))
    t4 = W(3, "four") - 0.05
    notes = add(Notes(XL + 330, g1 + 620, [f"${INST:.0f}"] * N, [t4 + 0.13 * i for i in range(N)], w=680, h=380, pitch=735))
    add(Txt("0% INTEREST", XL + 330, g1 + 1300, 330, W(3, "fifty") + 0.12, rgb=ACC, track=0.06))
    lender = add(Node(XL, Y2, COLW, NH, L(3) + 0.3, title="THE LENDER", sub="PAY-LATER COMPANY", rgb=ACCF, kind="tint",
                      text_rgb=ACC, title_size=360, sub_size=190))
    cam(L(3) + 0.4, XL, Y1 + 560, 0.9, -0.3)
    cam(W(3, "four") + 0.5, XL, Y1 + 900, 0.9, -0.1)
    cam(E(3) + 0.12, XL, Y1 + 1150, 0.91, 0.1)
    add(Veil(film, XL - 1950, TOP - 150, XL + 1950, HB + 110, L(3) + 0.2, t_back, strength=0.97))

    # ---- 4  the store pays the lender about 3 % of the sale
    store = add(Node(XL, Y3, COLW, NH, L(4) + 0.15, title="THE STORE", sub="PARTNER MERCHANT", rgb=INK, title_size=360, sub_size=190))
    add(Tag("CFPB STUDY, SEPT 2022", XL + 300, g2 + 150, 220, W(4, "CFPB") - 0.05, rgb=INK))
    add(Flow([(XF, Y3 - NH / 2 - 40), (XF, g2 + 40)], W(4, "charged") - 0.05, dur=0.9, width=90, rgb=ACCF, coin_rgb=(255, 255, 255), gain=0.45))
    t3 = W(4, "three") - 0.05
    add(Num(XL - 930, g2 + 1560, 1180, round(MERCHANT_FEE_2021 * 100), t3, dur=0.01, suffix="%", rgb=ACC, align="left", hit=0.5))
    add(Txt("ABOUT", XL + 380, g2 + 880, 240, W(4, "about") - 0.05, rgb=S.mute, align="left", track=0.1))
    add(Txt("OF EVERY SALE", XL + 380, g2 + 1250, 330, W(4, "sale") - 0.25, align="left", max_w=1350))
    add(Txt("THE STORE PAYS IT", XL + 380, g2 + 1560, 250, W(4, "sale") + 0.1, rgb=ACC, align="left", max_w=1350))
    add(Txt(f"EXACTLY {MERCHANT_FEE_2021 * 100:.2f}% IN 2021  ·  5 LENDERS SURVEYED", XL + 300, g2 + 1850, 170, t3 + 0.5, rgb=S.mute,
            track=0.06, max_w=2700))
    film.shake(t3, 8, 0.3)
    ntop = Y1 + 1330                               # frame top just under the $50 notes: they leave the frame whole,
    cam(L(4) + 0.5, XL, top_at(ntop, 0.88), 0.88, 0.3)                      # and the store box clears the caption band as it pops
    cam(W(4, "charged") + 0.5, XL, top_at(ntop + 30, 0.885), 0.885, 0.1)
    add(PenMark("underline", XL, Y3 + 290, 1500, 26, t_in=W(4, "stores") - 0.05, dur=0.35, width=20, seed=5, rgb=INK))
    cam(W(4, "stores") + 0.35, XL, top_at(ntop + 60, 0.9), 0.9, 0.0)
    cam(t3 + 0.4, XL + 60, Y2 + 1500, 0.95, -0.2)
    cam(E(4) + 0.1, XL + 60, Y2 + 1560, 0.96, -0.3)

    # ---- 5  about $6 on $200: the slice
    by = Y3 + 1380
    add(Txt(f"ONE ${PRICE} SALE", XL, Y3 + 960, 260, L(5) - 0.2, rgb=S.mute, track=0.08))
    t6 = W(5, "six") - 0.06
    t200 = W(5, "two") + 0.05
    sb = add(SplitBar(XL, by, COLW, 380, MERCHANT_FEE_2021, L(5) - 0.2, t6, t200, part_rgb=ACCF, rest_rgb=SOFT, lift=100))
    add(Num(XL - 1700, by + 840, 540, FEE, t6, dur=0.01, decimals=2, prefix="$", rgb=ACC, align="left", hit=0.4))
    add(Txt("THE LENDER'S FEE", XL - 1700, by + 1130, 210, t6 + 0.15, rgb=ACC, align="left", track=0.06))
    add(Num(XL + 1700, by + 840, 540, STORE_GETS, t200 + 0.1, dur=0.01, decimals=2, prefix="$", align="right", sfx=False))
    add(Txt("THE STORE KEEPS", XL + 1700, by + 1130, 210, t200 + 0.25, rgb=S.mute, align="right", track=0.06))
    add(PenMark("ellipse", sb.part_x(), by - 50, 430, 760, t_in=t6 + 0.2, dur=0.4, width=22, seed=9, rot=3, rgb=INK))
    LB = by + 1250                                 # bottom of the left column
    stop = Y3 - NH / 2 - 135                       # frame top just above the store box: the 3% above leaves the frame whole
    cam(L(5) + 0.42, XL - 40, top_at(stop, 0.91), 0.91, -0.2, light=(XL, by + 300))
    cam(E(5) + 0.1, XL - 30, top_at(stop + 30, 0.925), 0.925, 0.0, light=(XL, by + 300))

    # ============================================================ 6-7  WHY A STORE PAYS (right column, beside the store)
    add(Stamp("WHY?", XL + 1120, Y3 + 420, size=430, rot=-7, t_in=W(6, "Why") + 0.04, rgb=BAD))
    dh = LB - (Y1 - NH / 2) + 150
    cam.block(L(6) + 0.42, XL + 150, (Y1 - NH / 2 + LB) / 2, COLW + 300, dh, rot=0.2, strength=0.2)        # the whole diagram
    PY = 8850
    t_ph = W(6, "It") - 0.1
    add(Flow([(XL + COLW / 2 + 60, Y3 - 120), (XR - 1500, PY - 250)], W(6, "pay") + 0.1, dur=0.5, width=24, rgb=ACCF, bend=-0.14,
             tokens=False, gain=0.3))
    add(Print("P02", XR, PY, 2800, rot=1.2, t_in=t_ph, pin=False, border=0.02))
    add(Tag("MORE SALES", XR, PY + 700, 330, W(6, "sell") - 0.1, rot=1.2, rgb=ACCF, text_rgb=(255, 255, 255)))
    cam(W(6, "helps") + 0.45, XR, PY + 150, 0.94, 0.3)
    cam(E(6) + 0.2, XR, PY + 260, 0.97, 0.4)
    DY, DX, DR = 10780, XR - 960, 650
    t68 = W(7, "sixty") - 0.05
    add(Donut(DX, DY, DR, OVERSPEND_2026 / 100, L(7) - 0.05, t68, dur=0.9, rgb=BAD, width=190))
    add(Num(DX + 14, DY + 150, 470, OVERSPEND_2026, t68, dur=0.01, suffix="%", rgb=BAD, hit=0.45))
    add(Txt("OF USERS SAY", XR - 120, DY - 60, 320, W(7, "users") - 0.05, align="left", max_w=1800))
    add(Txt("THEY OVERSPEND", XR - 120, DY + 330, 320, W(7, "overspend") - 0.12, rgb=BAD, align="left", max_w=1800))
    add(PenMark("underline", XR + 760, DY + 400, 1750, 30, t_in=W(7, "overspend") + 0.1, dur=0.35, width=22, seed=6, rgb=BAD))
    add(Txt("LENDINGTREE SURVEY, MARCH 2026  ·  SELF-REPORTED", XR, DY + 1010, 175, W(7, "survey") - 0.2, rgb=S.mute, track=0.06, max_w=3350))
    wtop = PY - 1050                               # the photo stays whole above the ring
    cam(L(7) + 0.5, XR, top_at(wtop, 0.88), 0.88, 0.0, light=(XR - 300, DY))
    cam(t68 + 0.45, XR - 40, top_at(wtop + 60, 0.91), 0.91, -0.2, light=(DX, DY))
    cam(W(7, "overspend") + 0.35, XR, top_at(wtop + 90, 0.92), 0.92, -0.3, light=(XR + 300, DY + 100))
    cam(E(7) + 0.1, XR, top_at(wtop + 100, 0.925), 0.925, -0.3, light=(XR + 300, DY + 100))
    WB = DY + 1120                                 # bottom of the right column
    add(Veil(film, -640, PY - 1000, XR + 1980, WB + 60, L(8) + 0.1, t_back, strength=0.97))
    add(Veil(film, XL - 1950, g2 + 30, XL + 1950, LB + 120, L(7), t_back, strength=0.97))      # the lower diagram waits for the pull-back

    # ============================================================ 8  THE CATCH: the second stream, late fees (the red loop)
    cue("riser", L(8) - 0.9, 0.4, dur=0.9)
    add(Tag("THE CATCH", GX + 330, Y1 + 890, 270, W(8, "catch") - 0.1, rot=-3, rgb=INK))
    add(Flow([(XL + COLW / 2 + 40, Y1), (GX, Y1), (GX, Y2), (XL + COLW / 2 + 40, Y2)], W(8, "some") - 0.05, dur=1.0, width=44, rgb=BAD,
             coin_rgb=(255, 214, 208), dash=(120, 70), corner=240, gain=0.4))
    t_late = W(8, "late") - 0.06
    add(Tag("SOME LENDERS", GX + 230, Y1 + 1330, 190, W(8, "some") + 0.25, rgb=(250, 238, 234), text_rgb=BAD))
    add(Tag("LATE FEES", GX + 230, Y1 + 1330 + 238 + 50, 275, t_late, rgb=BAD, text_rgb=(255, 255, 255)))
    cue("impact", t_late, 0.45)
    film.shake(t_late, 8, 0.3)
    cam(L(8) + 0.42, -1545, Y1 + 1000, 0.655, 0.3, radius=3900, strength=0.3, light=(-700, Y1 + 1200))
    cam(t_late + 0.35, -1535, Y1 + 1150, 0.67, 0.1, radius=3700, strength=0.32, light=(-300, Y1 + 1250))
    cam(E(8) + 0.1, -1530, Y1 + 1180, 0.675, 0.0, radius=3700, strength=0.32, light=(-300, Y1 + 1250))

    # ============================================================ 9-10  47 % PAID LATE, UP FROM 34 %
    BY = Y1 + 3150                                 # the bars' baseline
    BH = 1900
    add(Txt("% OF USERS WHO PAID LATE", XB, Y1 + 380, 300, L(9) - 0.1, max_w=2650))
    t47 = W(9, "Forty") - 0.05
    t34 = W(10, "thirty") - 0.05
    bars = add(Bars(XB, BY, [
        dict(label="2024", value=LATE["2024"], t=t34, dur=0.5, rgb=SOFT, fmt=lambda _: f"{LATE['2024']}%"),
        dict(label="2025", value=LATE["2025"], t=t34 + 0.32, dur=0.45, rgb=SOFT, fmt=lambda _: f"{LATE['2025']}%"),
        dict(label="2026", value=LATE["2026"], t=t47, dur=0.9, rgb=BAD, fmt=lambda _: f"{LATE['2026']}%", vsize=470),
    ], height=BH, bar_w=640, pitch=950, t_in=L(9) - 0.15, label_size=290, value_size=400))
    add(PenMark("underline", bars.bar_x(0), BY + 470, 620, 26, t_in=W(10, "twenty") - 0.02, dur=0.3, width=20, seed=13, rgb=INK))
    add(Tag(f"+{LATE['2026'] - LATE['2024']} POINTS IN 2 YEARS", XB - 520, Y1 + 640, 230, W(10, "twenty") + 0.45, rot=-3, rgb=BAD,
            text_rgb=(255, 255, 255)))
    add(Txt("LENDINGTREE SURVEYS, MARCH 2026  ·  SELF-REPORTED", XB, BY + 830, 190, L(9) + 0.3, rgb=S.mute, track=0.06, max_w=2600))
    film.shake(t47 + 0.85, 8, 0.3)
    cue("impact", t47 + 0.85, 0.35)
    # frame: from just right of the loop's arrowhead (x = -480) to the last bar inside the safe box
    def bcam(t, zoom, dy, rot, **k):
        return cam(t, -480 + cam.ax * kit.FW / zoom, Y1 + 2700 + dy, zoom, rot, **k)
    bcam(L(9) + 0.45, 0.75, 0, -0.2, radius=3500, strength=0.3, light=(XB, BY - 900))
    bcam(t47 + 1.0, 0.765, -120, -0.3, radius=3300, strength=0.34, light=(bars.bar_x(2), BY - 1300))
    bcam(L(10) + 0.45, 0.755, -40, -0.1, radius=3400, strength=0.3, light=(XB - 300, BY - 900))
    bcam(E(10) + 0.15, 0.765, -80, 0.0, radius=3400, strength=0.3, light=(XB - 300, BY - 1100))

    # ============================================================ 11  STACKING: 6 out of 10
    SY = 350
    add(Tag("STACKING", XR - 1700, SY, 290, L(11) + 0.1, rgb=INK, align="left"))
    add(Txt("CFPB, JAN 2025  ·  2022 DATA", XR + 1700, SY + 280, 180, W(11, "CFPB") - 0.1, rgb=S.mute, align="right", track=0.06))
    t_six = W(11, "six") - 0.05
    ppl = add(People(XR - 760, SY + 1130, n=10, k=round(STACKED_2022 * 10), t_in=L(11) + 0.15, t_on=t_six))
    t_sev = W(11, "several") - 0.08
    add(Pile(XR + 1010, SY + 800, ["PLAN 1", "PLAN 2", "PLAN 3"], [L(11) + 0.4, t_sev, t_sev + 0.27]))
    add(Txt(f"{round(STACKED_2022 * 10)} OUT OF 10", XR, SY + 2500, 560, t_six + 0.05, rgb=BAD))
    add(Txt("HAD MORE THAN ONE LOAN OPEN", XR, SY + 2840, 250, W(11, "borrowers") - 0.05, max_w=3300))
    cue("impact", t_six + 0.05, 0.4)
    cam(L(11) + 0.5, XR, SY + 1250, 0.88, 0.3)
    cam(t_six + 0.55, XR, SY + 1500, 0.9, 0.1)
    cam(t_sev + 0.5, XR + 60, SY + 1450, 0.91, -0.2)
    cam(E(11) + 0.12, XR + 60, SY + 1480, 0.92, -0.3)
    add(Veil(film, GX - 900, Y1 + 60, XR + 1980, BY + 1000, L(11) - 0.15, t_back, strength=0.97, dur=0.4))

    # ============================================================ 12-13  THE RULE
    add(Tag("THE RULE", XR, RTOP, 330, W(12, "rule") - 0.12, rgb=ACCF, text_rgb=(255, 255, 255)))
    add(Txt("COULD YOU PAY", XR, RTOP + 1150, 600, W(12, "only") - 0.05, type_on=0.3, max_w=3350))
    add(Txt("FOR IT TODAY?", XR, RTOP + 1790, 600, W(12, "pay") - 0.05, rgb=ACC, type_on=0.3, max_w=3350))
    t_no = W(12, "today") + 0.12
    add(Txt("NO?  DON'T SPLIT IT.", XR, RTOP + 2300, 360, t_no, rgb=BAD, max_w=3350))
    add(PenMark("underline", XR, RTOP + 2380, 2500, 30, t_in=t_no + 0.2, dur=0.35, width=22, seed=11, rgb=BAD))
    cue("impact", W(12, "rule") - 0.12, 0.35)
    t_tr = W(13, "track") - 0.08
    add(Print("P03", XR - 760, RTOP + 3060, 1750, rot=-2.2, t_in=t_tr, pin=False, border=0.025))
    add(Txt("EVERY PLAN,", XR + 330, RTOP + 2960, 300, t_tr + 0.12, align="left", max_w=1400))
    add(Txt("ON ONE LIST", XR + 330, RTOP + 3320, 300, W(13, "plan") - 0.1, rgb=ACC, align="left", max_w=1400))
    cam(L(12) + 0.45, XR, RTOP + 1250, 0.9, -0.2)
    cam(t_no + 0.3, XR, RTOP + 1650, 0.92, 0.0)
    cam(t_tr + 0.4, XR, RTOP + 2300, 0.905, 0.2)
    cam(W(13, "plan") + 0.4, XR, RTOP + 2350, 0.9, 0.3)
    add(Veil(film, XR - 1950, SY - 100, XR + 1980, SY + 3050, L(12) - 0.2, t_back, strength=0.97, dur=0.4))

    # ============================================================ 13  the whole board; the question returns (loop)
    end_card(film, doc, "HOW DOES PAY LATER MAKE MONEY?", (XL - 1800, RTOP - 50, XR + 1850, max(LB, WB) + 50), t_move=W(13, "next") + 0.62,
             t_in=W(13, "next") + 0.05, sub="THE STORE PAYS  ·  ABOUT 3%", rgb=INK, text_rgb=(255, 255, 255), light=(XL + 600, Y2 + 600))
    film.fade_in, film.fade_out = 0.0, 0.0     # light board: a fade to black would flash on every loop
    return film
