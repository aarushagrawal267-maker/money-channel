"""080 CREDIT SCORE: WHAT ACTUALLY MOVES YOUR FICO.  Vertical Short (1080x1920), blueprint look, gold accent.
Remake of 037_credit_score: every number comes from pipeline/specs/037_credit_score.py (see script.json fact_notes).

One board, one camera. The centrepiece is the SCORE TOWER in the right column: one stacked bar, 100 % tall,
cut into the five parts of a FICO Score, each segment as tall as its weight. The camera starts on the hook
(top left), swings out to the whole empty tower, rides it down as the segments fill on their spoken words
(the detail of each part sits beside its segment), whips left along the bottom to the twist, climbs to the
sum (35 % + 30 % = 65 %), and pulls back over the whole board.

      HOOK  question, photo, 35%        |1| PAYMENT HISTORY 35%   planner photo
                                        | |
      THE SUM  35% + 30% = 65%          |2| AMOUNTS OWED 30%      $300 of $1,000
                                        | |
      THE TWIST  check report photo,    |3| LENGTH OF CREDIT HISTORY 15%
      stamp, the card fan               |4| NEW CREDIT 10%   |5| CREDIT MIX 10%

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every
hero in the top 70 % / left 88 % of the frame; kit.CaptionBand keeps the caption band clean.
"""
import math
import pathlib
import sys

import skia

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "_kit"))    # films/_kit
import kit                                                                       # noqa: E402
from kit import GOLD, GREEN, NAVY, RED, Cam, CaptionBand, Num, SplitBar, Tag, Timing, Txt, end_card, hook  # noqa: E402
from engine import (BigText, Film, Item, PenMark, Print, Stamp, clamp, draw_text, ease_in_out, ease_out_back,  # noqa: E402
                    ease_out_cubic, paint, ramp, tile_image)

# ------------------------------------------------------------------ facts: copied from pipeline/specs/037_credit_score.py
FACTORS = {"Payment history": 35, "Amounts owed": 30, "Length of history": 15, "New credit": 10, "Credit mix": 10}
USED, LIMIT = 300, 1_000
UTIL = USED / LIMIT
TOP_TWO = FACTORS["Payment history"] + FACTORS["Amounts owed"]
assert sum(FACTORS.values()) == 100
assert FACTORS["New credit"] == FACTORS["Credit mix"] == 10                       # "ten percent each"
assert FACTORS["Payment history"] == 35 == max(FACTORS.values())                  # the biggest part
assert TOP_TWO == 65 and abs(TOP_TWO - 200 / 3) < 2                                # "almost two-thirds"
assert abs(UTIL - 0.30) < 1e-9                                                    # $300 of $1,000 = 30 %
PCT = list(FACTORS.values())
CHECKED = "MYFICO, CHECKED NOV 22, 2026"

# ------------------------------------------------------------------ the board
LOOK = "blueprint"
XL, XR = -2350, 2350                              # column centres
COLW = 3400
TOP = -6000                                       # top of the hook and of the tower
K = 130.0                                         # tower: world px per percentage point (100 % = 13,000 px)
TW_X, TW_W = 1025, 750                            # tower centre x and width (left edge of the right column)
CL, CR = 1640, 3900                               # the detail column beside the tower
CX, CW = (CL + CR) / 2, CR - CL
GOLD2 = (255, 219, 120)                           # the second gold (segment 2): same accent, a step lighter
BLUES = [(120, 170, 236), (98, 144, 214), (80, 122, 192)]


def lerp(a, b, u):
    return tuple(int(x + (y - x) * u) for x, y in zip(a, b))


# ------------------------------------------------------------------ custom items (reusable: see the report)
class ScoreTower(Item):
    """A stacked bar, top to bottom, whose segments are as tall as their share. Each segment first pops on
    as a dashed drafting outline with its number (t_show), then fills from the top on its spoken word
    (t_fill) and can flash again later (pulses). A dimension line with a tick at every joint runs down
    the left side. parts: dict(pct, rgb, t_show, t_fill, dur=0.6, pulses=[t, ...])."""
    z = 20

    def __init__(self, x, top, w, k, parts, t_in=0.0, gap=46, st=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.top, self.w, self.k, self.parts, self.gap, self.st = x, top, w, k, parts, gap, st
        self.total = sum(p["pct"] for p in parts)

    def seg(self, i):
        y0 = self.top + self.k * sum(p["pct"] for p in self.parts[:i])
        return y0 + self.gap / 2, y0 + self.k * self.parts[i]["pct"] - self.gap / 2

    def seg_cy(self, i):
        y0, y1 = self.seg(i)
        return (y0 + y1) / 2

    @property
    def bottom(self):
        return self.top + self.k * self.total

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 500, self.top - 300, self.x + self.w / 2 + 300, self.bottom + 300)

    def cues(self):
        out = []
        for p in self.parts:
            out.append(("tick", p["t_show"], 0.7, {}))
            out.append(("slide", p["t_fill"], 0.55, {}))
            out += [("shimmer", tp, 0.45, {}) for tp in p.get("pulses", ())]
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        st = self.st
        x0, x1 = self.x - self.w / 2, self.x + self.w / 2
        # dimension line with a tick at every joint (drafting detail)
        du = ease_out_cubic(ramp(t, self.t_in, 0.9))
        if du > 0:
            dx = x0 - 120
            dp = paint(st.mute, 0.75 * a, stroke=14)
            c.drawLine(dx, self.top, dx, self.top + (self.bottom - self.top) * du, dp)
            acc = 0
            for p in [dict(pct=0)] + self.parts:
                acc += p["pct"]
                yy = self.top + self.k * acc
                if yy <= self.top + (self.bottom - self.top) * du + 1:
                    c.drawLine(dx - 55, yy, dx + 55, yy, dp)
        for i, p in enumerate(self.parts):
            ua = ramp(t, p["t_show"], 0.2) * a
            if ua <= 0:
                continue
            y0, y1 = self.seg(i)
            rgb = p["rgb"]
            rect = skia.Rect.MakeLTRB(x0, y0, x1, y1)
            rr = skia.RRect.MakeRectXY(rect, 70, 70)
            pop = ease_out_back(ramp(t, p["t_show"], 0.38), 1.6)
            cy = (y0 + y1) / 2
            c.save(); c.translate(self.x, cy); c.scale(0.86 + 0.14 * pop, 0.94 + 0.06 * pop); c.translate(-self.x, -cy)
            c.drawRRect(rr, paint(st.panel, 0.9 * ua))
            u = ease_in_out(ramp(t, p["t_fill"], p.get("dur", 0.6)))
            if u < 1:
                op = paint(st.mute, 0.95 * ua, stroke=24)
                op.setPathEffect(skia.DashPathEffect.Make([90, 60], 0))
                c.drawRRect(rr, op)
            flash = 0.0
            for tp in p.get("pulses", ()):
                if t >= tp:
                    flash = max(flash, 1 - ramp(t, tp, 0.9))
            if u > 0:
                yf = y0 + (y1 - y0) * u
                lit = skia.Rect.MakeLTRB(x0, y0, x1, yf)
                c.drawRect(lit.makeOutset(60 + 90 * flash, 60 + 90 * flash), paint(rgb, (0.2 + 0.4 * flash) * a, blur=80 + 60 * flash))
                c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
                g = skia.GradientShader.MakeLinear([skia.Point(x0, 0), skia.Point(x1, 0)],
                                                   [skia.Color(*rgb, int(255 * a)), skia.Color(*lerp(rgb, (0, 0, 0), 0.26), int(255 * a))])
                bp = skia.Paint(AntiAlias=True); bp.setShader(g)
                c.drawRect(lit, bp)
                if u < 1:                                                    # the bright front of the fill
                    c.drawRect(skia.Rect.MakeLTRB(x0, yf - 46, x1, yf), paint((255, 255, 255), 0.85 * a))
                if flash > 0:
                    c.drawRect(lit, paint((255, 255, 255), 0.5 * flash * a))
                c.restore()
            ns = min(self.w * 0.5, (y1 - y0) * 0.42)                        # the segment's number
            un = ramp(t, p["t_fill"] + 0.05, 0.25)
            draw_text(c, res, str(i + 1), self.x, y0 + ns * 0.98 + 50, ns, "cond", lerp(st.mute, NAVY, un), ua, 0.0, "center")
            c.restore()


class Veil(Item):
    """Lets an old cluster sink back into the board: the board's own texture is drawn over a world
    rectangle (same world-anchored tiles, so the grid carries on unbroken and no dark patch shows, which
    a dim-coloured Shade leaves on a light or blue board). t_out lifts it for the final pull-back."""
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


class CardFan(Item):
    """A row of blank payment cards (drawn, generic) that fans out one by one. The first `keep` cards stay
    bright with an accent edge; the others step back at t_dim (when the pen strikes them out)."""
    z = 22

    def __init__(self, x, y, times, card_w=720, pitch=590, spread=7.0, keep=1, t_dim=None, st=None, t_out=None, sfx=True):
        super().__init__(min(times), t_out, None, sfx)
        self.x, self.y, self.times, self.cw, self.pitch, self.spread = x, y, list(times), card_w, pitch, spread
        self.keep, self.t_dim, self.st = keep, t_dim, st
        self.ch = card_w / 1.586

    def card_x(self, i):
        return self.x + (i - (len(self.times) - 1) / 2) * self.pitch

    def bounds(self, res):
        half = self.pitch * (len(self.times) - 1) / 2 + self.cw
        return skia.Rect.MakeLTRB(self.x - half, self.y - self.ch * 1.2, self.x + half, self.y + self.ch * 1.2)

    def cues(self):
        return [("pop", ti, 0.55, {}) for ti in self.times]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        st, n = self.st, len(self.times)
        mid = (n - 1) / 2
        for i, ti in enumerate(self.times):
            u = ease_out_back(ramp(t, ti, 0.34), 1.5)
            ua = ramp(t, ti, 0.12) * a
            if ua <= 0:
                continue
            kept = i < self.keep
            d = 0.0 if (kept or self.t_dim is None) else ramp(t, self.t_dim, 0.4)
            cx = self.card_x(i) - (1 - u) * self.pitch * 0.8
            cy = self.y + ((i - mid) / max(mid, 1)) ** 2 * 60
            W, H = self.cw, self.ch
            c.save(); c.translate(cx, cy); c.rotate((i - mid) / max(mid, 1) * self.spread * u); c.scale(0.8 + 0.2 * u, 0.8 + 0.2 * u)
            rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 56, 56)
            c.save(); c.translate(14, 26); c.drawRRect(rr, paint((0, 0, 0), 0.4 * ua, blur=30)); c.restore()
            c.drawRRect(rr, paint(lerp((34, 62, 112), (16, 34, 66), d), ua))
            edge = st.accent if kept else lerp(st.ink, st.mute, d)
            c.drawRRect(rr, paint(edge, (1 - 0.45 * d) * ua, stroke=18))
            chip = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W * 0.36, -H * 0.2, W * 0.2, H * 0.26), 18, 18)
            c.drawRRect(chip, paint(st.accent if kept else lerp(st.mute, (70, 90, 124), d), ua))
            lp = paint(lerp(st.mute, (70, 90, 124), d), 0.9 * ua, stroke=26)
            c.drawLine(-W * 0.36, H * 0.24, W * 0.12, H * 0.24, lp)
            c.drawLine(W * 0.22, H * 0.24, W * 0.36, H * 0.24, lp)
            c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    film = Film(doc.duration, fps=30, look=LOOK)
    S = kit.use_look(LOOK)
    film.look["grain"] = 0.016
    add, cue = film.add, film.cue
    cam = Cam(film, "short")

    def tcam(t, y, zoom, rot=0.0, **k):
        """Camera on the tower column: the tower's dimension line sits just inside the left edge of the frame."""
        left = TW_X - TW_W / 2 - 280
        return cam(t, left + cam.ax * kit.FW / zoom, y, zoom, rot, **k)
    add(CaptionBand(film))
    t_back = E(12) + 0.1                           # the veils over the hook and the two gold parts lift here (pull-back, step 1)
    t_all = W(13, "and") - 0.3                     # ... and the rest of the board comes back here (step 2)

    # ============================================================ 1  HOOK (frame 0: question, photo, 35%)
    hk = hook(film, doc, "WHAT MOVES YOUR|CREDIT SCORE?", x=XL, y=TOP, w=3150, photo="P01", photo_max_h=1500,
              kicker="JUST ONE HABIT:", payoff=dict(value=PCT[0], suffix="%"),
              source="OF A FICO SCORE  ·  " + CHECKED)
    py = hk.payoff_y - 445                         # optical centre of the 35%
    add(PenMark("ellipse", XL + 20, py, 2050, 960, t_in=W(1, "Guess") - 0.05, dur=0.5, width=26, seed=4, rot=-2, rgb=S.ink))
    cue("impact", 0.04, 0.45)
    # the whole hook (question, photo, number) stays in the safe box for all of line 1: a slow push, a jolt on the number
    cam.block(0.0, XL, hk.cy, hk.w, hk.h, rot=-0.5, strength=0.35, margin=0.865)
    cam.block(1.4, XL, hk.cy + 15, hk.w, hk.h, rot=-0.4, strength=0.35, margin=0.88)
    cam.block(W(1, "thirty") + 0.4, XL, hk.cy + 30, hk.w, hk.h, rot=-0.1, strength=0.42, margin=0.915)
    cam.block(W(1, "Guess") + 0.45, XL, hk.cy + 40, hk.w, hk.h, rot=0.2, strength=0.45, margin=0.93)
    cam.block(L(2) + 0.42, XL, hk.cy + 45, hk.w, hk.h, rot=0.3, strength=0.45, margin=0.935)      # hold, then whip out to the tower
    film.shake(W(1, "thirty"), 9, 0.3)
    cue("impact", W(1, "thirty"), 0.5)
    add(Veil(film, XL - 1900, TOP - 150, XL + 1900, hk.bottom + 150, L(3) + 0.3, t_back, strength=0.9))

    # ============================================================ 2  THE TOWER: five parts, not equal
    t5 = W(2, "five") - 0.05
    tower = add(ScoreTower(TW_X, TOP, TW_W, K, [
        dict(pct=PCT[0], rgb=GOLD, t_show=t5, t_fill=W(3, "answer") - 0.05, dur=0.7, pulses=[W(13, "time") + 0.3]),
        dict(pct=PCT[1], rgb=GOLD2, t_show=t5 + 0.11, t_fill=L(5) + 0.02, dur=0.65, pulses=[W(13, "low")]),
        dict(pct=PCT[2], rgb=BLUES[0], t_show=t5 + 0.22, t_fill=W(7, "length") - 0.05, dur=0.5),
        dict(pct=PCT[3], rgb=BLUES[1], t_show=t5 + 0.33, t_fill=W(8, "New") + 0.0, dur=0.4),
        dict(pct=PCT[4], rgb=BLUES[2], t_show=t5 + 0.44, t_fill=W(8, "credit", 1) - 0.05, dur=0.4),
    ], t_in=L(2) + 0.2, st=S))
    BOT = tower.bottom
    add(Txt("5 PARTS", CL + 60, tower.seg_cy(1) + 250, 1050, t5 + 0.05, rgb=S.ink, align="left", t_out=L(3) - 0.3))
    add(Txt("A FICO SCORE", CL + 70, tower.seg_cy(1) - 850, 470, W(2, "score") - 0.2, rgb=S.mute, align="left", track=0.08, t_out=L(3) - 0.3))
    BW, BH = CR - (XL - 1700), BOT - TOP + 300
    z = cam.block(t5 + 0.05, (XL - 1700 + CR) / 2, (TOP + BOT) / 2 + 150, BW, BH, rot=0.2, strength=0.3)
    cam.block(W(2, "not") + 0.3, (XL - 1700 + CR) / 2 + 120, (TOP + BOT) / 2 - 200, BW, BH, rot=0.0, strength=0.3, zoom=z * 1.07)

    # ============================================================ 3-4  PART 1: payment history, 35%
    y0, y1 = tower.seg(0)
    add(Txt("PAYMENT HISTORY", CL, y0 + 560, 350, W(3, "payment") - 0.05, align="left", type_on=0.35, max_w=CW))
    add(Num(CL - 20, y0 + 1730, 1200, PCT[0], W(3, "Thirty") - 0.05, dur=0.0, suffix="%", rgb=S.accent, align="left", hit=0.45))
    ph = add(Print("P02", CX, y0 + 2830, 2200, rot=1.3, t_in=L(4) + 0.02, pin=False, border=0.02))
    add(Tag("EVERY BILL, ON TIME", CX, y0 + 3420, 250, W(4, "on") - 0.05, rot=1.3, rgb=GOLD))
    add(Txt("AUTOPAY HELPS", CX, y0 + 4150, 300, W(4, "Autopay") - 0.03, rgb=S.good, max_w=CW))
    add(PenMark("underline", CX, y0 + 4215, 1500, 30, t_in=W(4, "helps"), dur=0.35, width=22, seed=6, rgb=S.good))
    tcam(L(3) + 0.5, y0 + 1350, 0.90, -0.3)
    tcam(W(3, "Thirty") + 0.5, y0 + 1450, 0.94, -0.1)
    tcam(L(4) + 0.5, y0 + 2700, 0.92, 0.3)
    tcam(E(4) + 0.2, y0 + 2760, 0.95, 0.2)
    add(Veil(film, CL - 120, y0 - 100, CR + 250, y1 + 40, L(5) + 0.1, t_back, strength=0.9))

    # ============================================================ 5-6  PART 2: amounts owed, 30%; the $300 of $1,000 example
    y0, y1 = tower.seg(1)
    add(Num(CL - 20, y0 + 1420, 1050, PCT[1], W(5, "thirty") - 0.05, dur=0.0, suffix="%", rgb=S.accent, align="left", hit=0.4))
    add(Txt("AMOUNTS OWED", CL, y0 + 480, 350, W(5, "amounts") - 0.05, align="left", type_on=0.3, max_w=CW))
    add(Txt("HOW MUCH OF YOUR LIMITS YOU USE", CL, y0 + 1720, 200, W(5, "How") - 0.05, rgb=S.mute, align="left", track=0.05, max_w=CW))
    by = y0 + 2700                                 # centre of the limit bar
    add(Txt("EXAMPLE", CL, y0 + 2030, 210, L(6) - 0.2, rgb=S.accent, align="left", track=0.12))
    sb = add(SplitBar(CX, by, CW, 360, UTIL, L(6) - 0.2, W(6, "Three") + 0.05, None, part_rgb=GOLD, part_dur=0.8, lift=0, outline=True))
    add(Num(CL, by - 350, 250, USED, W(6, "Three") + 0.05, dur=0.5, prefix="$", suffix=" USED", align="left", sfx=False))
    add(Num(CR, by - 350, 250, LIMIT, W(6, "one") - 0.05, dur=0.0, prefix="$", suffix=" LIMIT", rgb=S.mute, align="right", sfx=False))
    add(Num(CL, by + 540, 300, UTIL * 100, W(6, "thirty") - 0.05, dur=0.0, suffix="% OF THE LIMIT USED", align="left", max_w=CW, sfx=False))
    add(PenMark("ellipse", sb.part_x(), by, CW * UTIL + 190, 510, t_in=W(6, "thirty") + 0.2, dur=0.4, width=22, seed=9, rot=-2, rgb=S.ink))
    ly = by + 950
    add(Txt("LOWER = BETTER", CL + 560, ly, 300, W(6, "Lower") - 0.05, rgb=S.good, align="left"))
    add(PenMark("arrow", CL + 240, ly - 105, -400, 85, t_in=W(6, "Lower") + 0.05, dur=0.4, width=26, seed=3, rgb=S.good))
    tcam(L(5) + 0.45, y0 + 1150, 0.90, 0.2)
    tcam(W(5, "How") + 0.4, y0 + 1400, 0.93, 0.0)
    tcam(L(6) + 0.4, by - 350, 0.92, -0.3)
    tcam(W(6, "thirty") + 0.35, by - 150, 0.94, -0.1)
    tcam(E(6) + 0.15, by - 50, 0.95, 0.1)
    add(Veil(film, CL - 120, y0 - 40, CR + 250, y1 + 40, L(7) + 0.05, t_back, strength=0.9))

    # ============================================================ 7-8  PARTS 3, 4, 5: 15%, 10%, 10%
    y0, y1 = tower.seg(2)
    add(Txt("LENGTH OF CREDIT HISTORY", CL, y0 + 620, 350, W(7, "length") - 0.05, align="left", type_on=0.3, max_w=CW))
    add(Num(CL - 15, y0 + 1660, 1000, PCT[2], W(7, "fifteen") - 0.05, dur=0.0, suffix="%", align="left", hit=0.35))
    y0, _ = tower.seg(3)
    add(Txt("NEW CREDIT", CL, y0 + 430, 330, W(8, "New") + 0.0, align="left", type_on=0.25))
    add(Num(CL - 10, y0 + 1090, 640, PCT[3], W(8, "ten") - 0.05, dur=0.0, suffix="%", align="left"))
    y0, _ = tower.seg(4)
    add(Txt("CREDIT MIX", CL, y0 + 430, 330, W(8, "credit", 1) - 0.05, align="left", type_on=0.25))
    add(Num(CL - 10, y0 + 1090, 640, PCT[4], W(8, "ten") + 0.14, dur=0.0, suffix="%", align="left", hit=0.3))
    add(Txt("GENERAL WEIGHTS  ·  CAN VARY BY PERSON", XR, BOT + 280, 190, W(8, "each") - 0.1, rgb=S.mute, track=0.06, max_w=COLW))
    add(Txt("SOURCE: " + CHECKED, XR, BOT + 520, 170, W(8, "each") + 0.05, rgb=S.mute, track=0.06, max_w=COLW))
    tcam(L(7) + 0.45, tower.seg_cy(2) + 150, 0.92, 0.3)
    tcam(E(7) + 0.1, tower.seg_cy(2) + 420, 0.92, 0.2)
    tcam(W(8, "New") + 0.5, tower.seg(3)[0] + 520, 0.92, -0.2)
    tcam(E(8) + 0.12, tower.seg(3)[0] + 850, 0.93, -0.3)

    add(Veil(film, CL - 120, tower.seg(2)[0] - 20, CR + 250, BOT + 700, L(9) + 0.7, t_all, strength=0.94))   # parts 3-5 wait for step 2

    # ============================================================ 9-11  THE TWIST (left column, bottom)
    LY = hk.bottom + 1350                          # the sum cluster (line 12) sits between the hook and the twist
    TY = LY + 3250
    cue("riser", L(9) - 0.95, 0.4, dur=0.9)
    add(BigText("THE TWIST", XL, TY + 640, 640, W(9, "twist") - 0.08, rgb=NAVY, grunge=False, shadow=False, bar=GOLD, bar_h=0.92, hit=0.5))
    risky = add(Tag("RISKY?", XL - 820, TY + 860, 360, W(9, "risky") - 0.05, rot=-4, rgb=RED, text_rgb=(255, 250, 244), z=73))
    add(PenMark("strike", XL - 820, TY + 1085, 1500, 120, t_in=W(9, "not") + 0.05, dur=0.28, width=30, seed=7, rot=-4, rgb=S.ink, z=74))
    pr = add(Print("P03", XL + 150, TY + 1900, 2600, rot=1.0, t_in=L(10) + 0.02, pin=False, border=0.02))
    add(Stamp("NO EFFECT", XL + 480, TY + 2890, size=430, rot=-6, t_in=W(10, "not") + 0.12, rgb=S.ink))
    fy = TY + 3680
    t_cards = [L(11) + 0.1] + [W(11, "many") - 0.05 + 0.11 * i for i in range(4)]
    fan = add(CardFan(XL, fy, t_cards, t_dim=W(11, "once") - 0.02, st=S))
    add(PenMark("strike", (fan.card_x(1) + fan.card_x(4)) / 2, fy, 2700, 170, t_in=W(11, "once") - 0.05, dur=0.3, width=34, seed=12, rot=-3, rgb=RED))
    add(Tag("APPLY ONLY AS NEEDED", XL, fy + 400, 270, W(11, "at") - 0.08, rgb=GOLD))
    TB = fy + 400 + 340                            # bottom of the twist cluster
    cam(L(9) + 0.45, XL, TY + 520, 0.90, 0.4)
    cam(W(9, "risky") + 0.35, XL, TY + 700, 0.95, 0.2)
    cam(E(9) + 0.1, XL, TY + 800, 0.96, 0.1)
    cam(L(10) + 0.45, XL, TY + 1850, 0.92, -0.3)
    cam(E(10) + 0.15, XL, TY + 2150, 0.95, -0.2)
    cam(L(11) + 0.45, XL, fy - 500, 0.93, 0.2)
    cam(E(11) + 0.25, XL, fy - 380, 0.96, 0.3)
    add(Veil(film, XL - 1950, TY - 100, XL + 1950, TB + 150, L(12) + 0.05, t_all, strength=0.94))

    # ============================================================ 12  THE SUM: 35% + 30% = 65%
    add(Txt("PAYMENT HISTORY + AMOUNTS OWED", XL, LY + 250, 215, L(12) + 0.05, rgb=S.mute, track=0.06, type_on=0.4, max_w=3150))
    add(Num(XL - 900, LY + 920, 680, PCT[0], W(12, "top") - 0.3, dur=0.0, suffix="%", rgb=GOLD, sfx=False))
    add(Txt("+", XL, LY + 880, 540, W(12, "top") - 0.12, rgb=S.ink))
    add(Num(XL + 900, LY + 920, 680, PCT[1], W(12, "two") - 0.1, dur=0.0, suffix="%", rgb=GOLD2, sfx=False))
    add(PenMark("underline", XL, LY + 1100, 3000, 30, t_in=W(12, "together") - 0.05, dur=0.4, width=22, seed=5, rgb=S.ink))
    t65 = W(12, "two-thirds") - 0.3             # the roll is over as the word is said
    add(Num(XL, LY + 2180, 1350, TOP_TWO, t65, dur=0.32, suffix="%", rgb=S.accent, start=PCT[0], hit=0.55))
    add(Txt("OF A FICO SCORE", XL, LY + 2530, 250, W(12, "score") - 0.05, rgb=S.ink, track=0.08))
    cam(L(12) + 0.5, XL, LY + 850, 0.95, -0.3)
    cam(W(12, "together") + 0.3, XL, LY + 1150, 0.97, -0.1)
    cam(W(12, "two-thirds") + 0.35, XL, LY + 1450, 1.0, 0.2, at=0.40)
    cam(E(12) + 0.05, XL, LY + 1480, 1.01, 0.3, at=0.40)

    # ============================================================ 13  pull back in two steps; the question returns (loop)
    # step 1 ("Pay on time, keep balances low"): the hook, the sum and the two gold segments, which flash on their words
    top2 = tower.seg(1)[1]
    cam.block(W(13, "time") + 0.25, (XL - 1700 + CR) / 2, (TOP + top2) / 2 + 100, CR - XL + 1800, top2 - TOP + 500, rot=-0.2, strength=0.25)
    film.focus(W(13, "time") + 0.25, TW_X + 400, tower.seg(0)[1], 6500, 0.25)
    cam.block(W(13, "low") + 0.25, (XL - 1700 + CR) / 2 + 60, (TOP + top2) / 2 + 250, CR - XL + 1800, top2 - TOP + 500, rot=0.0, strength=0.25,
              zoom=cam.fit(CR - XL + 1800, top2 - TOP + 500) * 0.97)
    # step 2 ("and remember:"): the whole board under the question
    bottom = max(BOT + 620, TB + 60)
    end_card(film, doc, "WHAT MOVES YOUR CREDIT SCORE?", (XL - 1750, TOP - 50, CR + 60, bottom), t_move=W(13, "remember") + 0.5,
             t_in=W(13, "and") + 0.1, sub="ON TIME  ·  LOW BALANCES", light=(TW_X + 300, tower.seg(1)[0]))
    return film
