"""127 DID RAY KROC FOUND McDONALD'S? THE $2.7M BUYOUT.  Vertical Short (1080x1920) on this film's own world,
THE SODA FOUNTAIN AFTER CLOSING (make_board.py textures): the back bar of a 1950s soda fountain at night, seen
straight on. Smoked mirror panels, engine-turned stainless pilasters, chrome rails with a pink neon tube under each,
glass shelves; warm lamp reflections float in the mirror.

  THE TYPE    gold leaf painted on the mirror (Abril Fatface, sign-painter drop shade) for figures and headings;
              white plastic letters pressed into black felt letter boards (Barlow Condensed) for the question, the
              menu, the name and the lesson; Barlow Condensed for notes. Every figure from facts.py; a placeholder
              until the word is spoken, then the figure lands whole.
  The back bar is three bays wide and three tiers tall (x = C0, C1, C2; y = R0, R1, R2):
  A  (C0 R0)  frame 0 and the loop: the letter board DID RAY KROC / FOUND / McDONALD'S?, a chrome mixer
              (HIS JOB: SELLING MILKSHAKE MIXERS), $2.7M in gold leaf (THE BUYOUT, 1961) (line 1); the board's
              letters change to the lesson (line 11) and back.
  B  (C0 R1)  1954, the photo of Kroc demonstrating the Multimixer, eight mixers that light one by one: 8 (line 2).
  C  (C0 R2)  the menu board: RICHARD & MAURICE McDONALD, SAN BERNARDINO; nine slots: 9 ITEMS, 1948 (line 3).
  D  (C1 R2)  MIXER SALESMAN struck through -> FRANCHISE AGENT, the Des Plaines replica photo (line 4).
  E  (C1 R1)  a diner guest check: THE BUYOUT, 1961, TOTAL $2.7M (line 5).
  F  (C1 R0)  three soda glasses to scale, 1 GLASS = $1M: RICHARD $1M, MAURICE $1M, TAXES $0.7M (line 6).
  G  (C2 R0)  the name board: the letters McDONALD'S fly off (line 7); THE BIG M goes up, CLOSED swings in (line 8).
  H  (C2 R1)  the ticket rail: BUILT IT / SCALED IT / SOLD IT, Lisa Napoli's note (line 9).
  I  (C2 R2)  45,000+, 100+ countries, Tokyo photo, 100 dots on felt of which 95 turn gold: 95% (line 10).
Line 10 ends in a pull-back over the whole back bar; line 11 pushes into A (the lesson), line 12 drops to the eight
mixers and climbs back to the frame-0 key; the last 0.6 s hold it frame by frame, so the Short loops on the same
picture. Everything that moves all film long (neon hum, lamp reflections) runs a whole number of cycles.
World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Resting frames keep lettering
between 8 % and 64 % of the height and 6 % and 86.5 % of the width; Band redraws the dark mirror below 65.5 % and
above 6.1 % (captions, the fixed line and the player's icons sit on it).
"""
import math
import pathlib
import sys

import numpy as np
import skia
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))                                    # films/_kit
sys.path.insert(0, str(HERE))                                                    # facts.py, make_board.py
import kit                                                                       # noqa: E402
import facts as F                                                                # noqa: E402
import make_board as BOARD                                                       # noqa: E402
from kit import Timing, fit                                                      # noqa: E402
from engine import (SAMPLING, Board, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, ramp,  # noqa: E402
                    text_width)

# ------------------------------------------------------------------ the look
BG = (10, 8, 10)
DIM = (4, 3, 5)
INK = (246, 238, 222)
MUTE = (184, 176, 170)
PINK = (255, 118, 170)
PINK_L = (255, 206, 226)
PINK_D = (150, 28, 78)            # pink ink on paper
GOLD = (238, 192, 92)
GOLD_L = (255, 238, 176)
GOLD_S = (180, 126, 40)
GOLD_D = (104, 64, 10)
LETTER = (242, 240, 234)          # white plastic letters
CHECK_INK = (34, 92, 60)          # guest-check print
PENCIL = (40, 36, 40)             # written figures on paper
TICKET = (244, 236, 214)
WARM = (255, 196, 130)            # lamp reflections

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
C0, C1, C2 = 0.0, 4800.0, 9600.0          # bay centres
R0, R1, R2 = 0.0, 5600.0, 11200.0         # tier centres
PIL_W = 520.0                              # engine-turned pilaster width
CORN = [R - 2900.0 for R in (R0, R1, R2)] + [R2 + 3300.0]   # chrome rail heights (the tops of the tiers)
WALL = (C0 - 2400 - PIL_W / 2, CORN[0] - 600, C2 + 2400 + PIL_W / 2, CORN[3] + 500)


# ------------------------------------------------------------------ helpers (as in films 120-126)
_CAP = {}


def cap_h(res, font, size):
    if font not in _CAP:
        f = res.font(font, 1000)
        _CAP[font] = -f.getPath(f.textToGlyphs("H")[0]).computeTightBounds().top() / 1000
    return _CAP[font] * size


def tw(res, text, size, font, track=0.0):
    return text_width(res, text, size, font, track)


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="left"):
    f = res.font(font, size)
    widths = f.getWidths(f.textToGlyphs(text))
    gap = track * size
    total = sum(widths) + gap * (len(text) - 1)
    x0 = x - total / 2 if align == "center" else x - total if align == "right" else x
    if track == 0.0:
        c.drawString(text, x0, y, f, p)
        return total
    cx_ = x0
    for i, ch in enumerate(text):
        c.drawString(ch, cx_, y, f, p)
        cx_ += widths[i] + gap
    return total


def load_img(res, key, path, side):
    if key not in res.imgs:
        im = Image.open(path).convert("RGBA")
        if max(im.size) > side:
            im.thumbnail((side, side), Image.LANCZOS)
        arr = np.ascontiguousarray(np.asarray(im))
        res.imgs[key] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType,
                                             alphaType=skia.AlphaType.kUnpremul_AlphaType).withDefaultMipmaps()
    return res.imgs[key]


def tex(res, name, full):
    """A prep image at the size this render can show (full size at 1080 x 1920)."""
    side = int(min(full, max(256, full * res.scale / 0.28)))
    return load_img(res, f"{name}_{side}", res.prep / f"{name}.png", side)


def tile_rect(c, img, rect, tw_, ox=0.0, oy=0.0, p=None, th_=None):
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles, never an image shader)."""
    th_ = th_ or tw_ * img.height() / img.width()
    x0 = math.floor((rect.left() - ox) / tw_) * tw_ + ox
    y0 = math.floor((rect.top() - oy) / th_) * th_ + oy
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw_ + 0.5, th_ + 0.5), SAMPLING, p)
            x += tw_
        y += th_


def col(c, a=255):
    return skia.Color(int(c[0]), int(c[1]), int(c[2]), int(max(0, min(255, a))))


def lin(x0, y0, x1, y1, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                               [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos))
    return p


def rad(x, y, r, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), max(1.0, r),
                                               [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos))
    return p


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def tinted(rgb_mul, add=(0, 0, 0), a=1.0):
    p = skia.Paint()
    r, g, b = (v / 255.0 for v in rgb_mul)
    p.setColorFilter(skia.ColorFilters.Matrix([r, 0, 0, 0, add[0] / 255, 0, g, 0, 0, add[1] / 255,
                                               0, 0, b, 0, add[2] / 255, 0, 0, 0, a, 0]))
    return p


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def loop_sin(t, dur, cycles, ph=0.0):
    """A sine that runs a whole number of cycles over the film (so the last frame matches the first)."""
    return math.sin(2 * math.pi * cycles * t / dur + ph)


CHROME = [(52, 54, 62), (150, 154, 164), (246, 248, 252), (196, 200, 208), (92, 96, 106), (40, 42, 48)]
CHROME_POS = [0.0, 0.18, 0.34, 0.5, 0.78, 1.0]


def chrome_h(x0, y0, x1, y1, a=255):
    """Chrome shading across a horizontal bar (light from above)."""
    return lin(0, y0, 0, y1, [c + (a,) for c in CHROME], CHROME_POS)


def chrome_v(x0, y0, x1, y1, a=255):
    """Chrome shading across a vertical cylinder (highlight left of centre)."""
    return lin(x0, 0, x1, 0, [c + (a,) for c in CHROME], CHROME_POS)


def gold_text(c, res, text, x, y, size, a=1.0, track=0.0, align="left", font="fig", shade=True):
    """Sign-painter's gold leaf: a solid dark drop shade, a dark keyline, a gold fill lit from above."""
    if a <= 0.01:
        return
    if shade:
        dtext(c, res, text, x + 0.04 * size, y + 0.05 * size, size, font, paint((14, 8, 4), 0.95 * a), track, align)
    dtext(c, res, text, x, y, size, font, paint((66, 38, 8), a, stroke=0.03 * size), track, align)
    ch = cap_h(res, font, size)
    p = lin(0, y - ch, 0, y, [GOLD_L, GOLD, GOLD_S], [0.0, 0.45, 1.0])
    p.setAlphaf(a)
    dtext(c, res, text, x, y, size, font, p, track, align)


class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) fades it out from t_leave and brings it back from t_back."""
    away = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.4)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.4) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.4)
        return k

    def appear(self, t, dur=0.3):
        return 1.0 if self.t_in <= 0 else min(1.0, max(0.0, (t - self.t_in) / dur))


# ------------------------------------------------------------------ the back bar (static furniture)
class Mirror(Board):
    """Smoked mirror everywhere, tinted warm."""

    def __init__(self):
        super().__init__("mirror.png", tile=BOARD.MIRROR_W)

    def draw(self, c, res, t):
        tile_rect(c, tex(res, "mirror", 1024), res.view, BOARD.MIRROR_W, 0, 0, tinted((236, 224, 228)))


class Reflections(It):
    """Warm lamp reflections floating in the mirror, breathing very slowly (whole cycles over the film)."""
    z = -90

    def __init__(self, dur, spots):
        super().__init__(-5.0, None, None, False)
        self.dur, self.spots = dur, spots

    def draw(self, c, res, t):
        v = res.view
        for i, (x, y, r, rgb, a, cyc) in enumerate(self.spots):
            if x + r < v.left() or x - r > v.right() or y + r < v.top() or y - r > v.bottom():
                continue
            k = a * (0.85 + 0.15 * loop_sin(t, self.dur, cyc, i * 1.7))
            c.drawCircle(x, y, r, rad(x, y, r, [rgb + (int(255 * k),), rgb + (int(90 * k),), rgb + (0,)], [0.0, 0.35, 1.0]))


class Pilaster(It):
    """An engine-turned stainless pilaster with chrome beads on both edges."""
    z = -60

    def __init__(self, x, y0, y1, w=PIL_W):
        super().__init__(-5.0, None, None, False)
        self.x, self.y0, self.y1, self.w = x, y0, y1, w

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y0 - 200, self.x + self.w, self.y1 + 200)

    def draw(self, c, res, t):
        x0, x1 = self.x - self.w / 2, self.x + self.w / 2
        y0, y1 = max(self.y0, res.view.top() - 100), min(self.y1, res.view.bottom() + 100)
        if y1 <= y0:
            return
        c.drawRect(skia.Rect.MakeLTRB(x0 - 60, y0, x1 + 90, y1), paint((0, 0, 0), 0.55, blur=60))
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.save(); c.clipRect(r)
        tile_rect(c, tex(res, "steel", 512), r, BOARD.STEEL_W, x0, 0, tinted((196, 184, 178)))
        c.drawRect(r, lin(x0, 0, x1, 0, [(0, 0, 0, 120), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 150)], [0.0, 0.25, 0.7, 1.0]))
        c.restore()
        for bx in (x0, x1):
            bead = skia.Rect.MakeLTRB(bx - 34, y0, bx + 34, y1)
            c.drawRect(bead, chrome_v(bx - 34, y0, bx + 34, y1))


class Cornice(It):
    """A chrome rail across a tier, with a pink neon tube under it (a slow hum: whole cycles over the film)."""
    z = -50

    def __init__(self, x0, x1, y, dur, ph=0.0):
        super().__init__(-5.0, None, None, False)
        self.x0, self.x1, self.y, self.dur, self.ph = x0, x1, y, dur, ph

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 500, self.x1 + 300, self.y + 700)

    def draw(self, c, res, t):
        x0, x1, y = self.x0, self.x1, self.y
        c.drawRect(skia.Rect.MakeLTRB(x0, y + 60, x1, y + 260), paint((0, 0, 0), 0.6, blur=50))
        c.drawRect(skia.Rect.MakeLTRB(x0, y - 90, x1, y + 90), chrome_h(x0, y - 90, x1, y + 90))
        c.drawRect(skia.Rect.MakeLTRB(x0, y - 90, x1, y - 70), paint((255, 255, 255), 0.35))
        ny = y + 250
        k = 0.9 + 0.1 * loop_sin(t, self.dur, 11, self.ph)
        c.drawLine(x0 + 260, ny, x1 - 260, ny, paint(PINK, 0.30 * k, stroke=260, blur=110))
        c.drawLine(x0 + 260, ny, x1 - 260, ny, paint(PINK, 0.65 * k, stroke=70, blur=26))
        c.drawLine(x0 + 260, ny, x1 - 260, ny, paint(PINK_L, 0.95, stroke=26))
        for ex in (x0 + 200, x1 - 260):
            c.drawRect(skia.Rect.MakeLTRB(ex, ny - 30, ex + 60, ny + 30), paint((60, 58, 62), 1.0))
            c.drawLine(ex + 30, ny - 30, ex + 30, y + 90, paint((90, 90, 96), 1.0, stroke=10))


class Shelf(It):
    """A glass shelf on chrome brackets: a bright edge, a translucent front, a shadow under it."""
    z = 5

    def __init__(self, x0, x1, y):
        super().__init__(-5.0, None, None, False)
        self.x0, self.x1, self.y = x0, x1, y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - 100, self.x1 + 100, self.y + 400)

    def draw(self, c, res, t):
        x0, x1, y = self.x0, self.x1, self.y
        c.drawRect(skia.Rect.MakeLTRB(x0 + 40, y + 50, x1 - 40, y + 230), paint((0, 0, 0), 0.5, blur=60))
        c.drawRect(skia.Rect.MakeLTRB(x0, y, x1, y + 56), lin(0, y, 0, y + 56, [(220, 240, 236, 200), (120, 150, 146, 120), (60, 80, 78, 160)]))
        c.drawLine(x0, y + 2, x1, y + 2, paint((240, 255, 250), 0.85, stroke=8))
        for bx in (x0 + 180, x1 - 180):
            br = skia.Path()
            br.moveTo(bx - 70, y + 56); br.lineTo(bx + 70, y + 56); br.lineTo(bx, y + 230); br.close()
            c.drawPath(br, chrome_v(bx - 70, y, bx + 70, y + 230))


# ------------------------------------------------------------------ the letter boards
class LetterBoard(It):
    """Black felt in a chrome frame, hung on two chains, with white plastic letters pressed into the grooves.
    Each row: dict(text, x (centre), y (baseline), size, rgb, on=[(t_on, t_off), ...], dur (press-in time across
    the row), mode ('pop' | 'fly'), fly=(dx, dy)). Letters press in one by one from t_on; from t_off they pop out
    (or fly off one by one when mode = 'fly')."""
    z = 30

    def __init__(self, x0, y0, x1, y1, hang_y, rows, t_in=-5.0, chains=True, frame=90.0):
        super().__init__(t_in, None, None, True)
        self.r = (x0, y0, x1, y1)
        self.hang_y, self.rows, self.chains, self.fw = hang_y, rows, chains, frame
        self._lay = {}

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 2500, min(self.hang_y, y0) - 2500, x1 + 4500, y1 + 400)

    def layout(self, res, row):
        k = id(row)
        if k not in self._lay:
            s = row["size"]
            f = res.font("board", s)
            ws = f.getWidths(f.textToGlyphs(row["text"]))
            gap = row.get("track", 0.05) * s
            tot = sum(ws) + gap * (len(ws) - 1)
            if row.get("max_w") and tot > row["max_w"]:
                k_ = row["max_w"] / tot
                s = row["size"] = s * k_
                ws = [w * k_ for w in ws]
                gap *= k_
                tot *= k_
            x = row["x"] - tot / 2
            pos = []
            for ch, w in zip(row["text"], ws):
                pos.append((ch, x, w))
                x += w + gap
            self._lay[k] = pos
        return self._lay[k]

    def cues(self):
        out = []
        for row in self.rows:
            for (t_on, t_off) in row["on"]:
                if t_on > 0:
                    out.append(("ticks", t_on, 0.10, {}))
                if t_off is not None and t_off > 0:
                    out.append(("whoosh" if row.get("mode") == "fly" else "tick", t_off, 0.14 if row.get("mode") == "fly" else 0.08, {}))
        return out

    def letter(self, c, res, ch, x, y, s, rgb, a):
        f = res.font("board", s)
        c.drawString(ch, x + 0.035 * s, y + 0.05 * s, f, paint((0, 0, 0), 0.75 * a, blur=0.025 * s))
        p = lin(0, y - 0.7 * s, 0, y, [mix(rgb, (255, 255, 255), 0.35), rgb, mix(rgb, (120, 116, 110), 0.25)])
        p.setAlphaf(a)
        c.drawString(ch, x, y, f, p)

    def draw(self, c, res, t):
        a0 = self.fade(t) * self.appear(t)
        if a0 <= 0.01:
            return
        x0, y0, x1, y1 = self.r
        fw = self.fw
        if self.chains:
            for cx_ in (x0 + 0.18 * (x1 - x0), x1 - 0.18 * (x1 - x0)):
                yy = self.hang_y
                while yy < y0 - fw * 0.3:
                    c.drawOval(skia.Rect.MakeLTRB(cx_ - 26, yy, cx_ + 26, yy + 90), paint((150, 150, 158), a0, stroke=14))
                    yy += 70
        bd = rrect(x0, y0, x1, y1, 50)
        sh = skia.RRect(bd); sh.offset(50, 80)
        c.drawRRect(sh, paint((0, 0, 0), 0.7 * a0, blur=90))
        c.drawRRect(bd, lin(x0, y0, x1, y1, [(230, 232, 238), (120, 124, 134), (210, 214, 222), (70, 72, 80)], [0.0, 0.3, 0.6, 1.0]))
        inner = skia.Rect.MakeLTRB(x0 + fw, y0 + fw, x1 - fw, y1 - fw)
        c.save(); c.clipRect(inner)
        tile_rect(c, tex(res, "felt", 512), inner, BOARD.FELT_W, inner.left(), inner.top(), tinted((255, 255, 255)))
        c.drawRect(inner, lin(0, inner.top(), 0, inner.bottom(), [(0, 0, 0, 140), (0, 0, 0, 0), (0, 0, 0, 90)], [0.0, 0.12, 1.0]))
        c.restore()
        c.drawRect(inner, paint((20, 20, 24), 0.9 * a0, stroke=10))
        for row in self.rows:
            pos = self.layout(res, row)
            n = max(1, sum(1 for ch, _, _ in pos if ch != " "))
            s, rgb = row["size"], row.get("rgb", LETTER)
            dur = row.get("dur", 0.5)
            for (t_on, t_off) in row["on"]:
                if t < t_on - 0.01 or (t_off is not None and t > t_off + 1.6):
                    continue
                k = 0
                for ch, x, w in pos:
                    if ch == " ":
                        continue
                    ti = t_on + dur * k / n if t_on > 0 else t_on
                    k += 1
                    if t < ti:
                        continue
                    a, sc, dx, dy, rot = a0, 1.0, 0.0, 0.0, 0.0
                    if t_on > 0:
                        u = min(1.0, (t - ti) / 0.14)
                        a *= u
                        sc = 1.25 - 0.25 * ease_out_cubic(u)
                    if t_off is not None:
                        to = t_off + row.get("out_dur", 0.35) * (k - 1) / n
                        if t >= to:
                            u = (t - to)
                            if row.get("mode") == "fly":
                                fdx, fdy = row.get("fly", (2400.0, -2600.0))
                                e = (u / 0.9) ** 1.6
                                dx, dy, rot = fdx * e, fdy * e, 35 * e * (1 if k % 2 else -1)
                                a *= max(0.0, 1 - max(0.0, u - 0.55) / 0.35)
                                sc = 1 + 0.25 * min(1.0, u / 0.25)
                            else:
                                a *= max(0.0, 1 - u / 0.22)
                                dy = -0.25 * s * min(1.0, u / 0.22)
                    if a <= 0.01:
                        continue
                    cx_, cy_ = x + w / 2, row["y"] - 0.35 * s
                    c.save()
                    c.translate(cx_ + dx, cy_ + dy)
                    if rot:
                        c.rotate(rot)
                    if sc != 1.0:
                        c.scale(sc, sc)
                    self.letter(c, res, ch, -w / 2, 0.35 * s, s, rgb, a)
                    c.restore()


class Dots(It):
    """A 10 x 10 grid of white plastic dots on a felt board; `lit` of them turn gold, row by row, ending at t_land."""
    z = 35

    def __init__(self, x0, y0, size, lit, t_land, t_in=-5.0, n=10):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.size, self.lit, self.t_land, self.n = x0, y0, size, lit, t_land, n

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y0 - 200, self.x0 + self.size + 200, self.y0 + self.size + 200)

    def cues(self):
        return [("shimmer", self.t_land - 0.35, 0.16, {})]

    def draw(self, c, res, t):
        a0 = self.fade(t) * self.appear(t, 0.35)
        if a0 <= 0.01:
            return
        n, s = self.n, self.size
        p = s / n
        r = p * 0.33
        for i in range(n * n):
            row, cl = divmod(i, n)
            x, y = self.x0 + (cl + 0.5) * p, self.y0 + (row + 0.5) * p
            on = 0.0
            if i < self.lit:
                ti = self.t_land - 0.38 + 0.38 * i / self.lit
                on = min(1.0, max(0.0, (t - ti) / 0.08))
            c.drawCircle(x + r * 0.12, y + r * 0.16, r, paint((0, 0, 0), 0.7 * a0, blur=r * 0.15))
            if on > 0:
                c.drawCircle(x, y, r * 1.9, paint(GOLD, 0.22 * on * a0, blur=r * 0.8))
            rgb = mix((92, 90, 96), GOLD, on)
            hi = mix((150, 148, 156), GOLD_L, on)
            c.drawCircle(x, y, r, rad(x - r * 0.3, y - r * 0.35, r * 1.4, [hi, rgb, mix(rgb, (0, 0, 0), 0.35)]))
            if a0 < 1:
                c.drawCircle(x, y, r * 1.05, paint(BG, 1 - a0))


# ------------------------------------------------------------------ the chrome mixer
class Mixer(It):
    """A chrome soda-fountain drink mixer in profile: a curved column, the motor head over a steel cup (a drawn,
    generic machine, no maker's marks).
    Dim chrome until it lights at t_lit (a warm glow behind, a glint down the head); t_lit < 0 = lit from the start.
    pulse = extra times it glows again."""
    z = 25

    def __init__(self, x, base_y, h, t_lit=-5.0, t_in=-5.0, pulse=(), sound=True):
        super().__init__(t_in, None, None, True)
        self.x, self.base_y, self.h, self.t_lit, self.pulse, self.sound = x, base_y, h, t_lit, pulse, sound

    def bounds(self, res):
        h = self.h
        return skia.Rect.MakeLTRB(self.x - 0.8 * h, self.base_y - 1.3 * h, self.x + 0.8 * h, self.base_y + 0.3 * h)

    def cues(self):
        out = []
        if self.sound and self.t_lit > 0:
            out.append(("click", self.t_lit, 0.10, {}))
        return out

    def lit(self, t):
        k = 1.0 if self.t_lit <= 0 else min(1.0, max(0.0, (t - self.t_lit) / 0.12))
        g = 0.0
        if self.t_lit > 0 and self.t_lit <= t < self.t_lit + 0.5:
            g = 1 - (t - self.t_lit) / 0.5
        for tp in self.pulse:
            if tp <= t < tp + 0.6:
                g = max(g, math.sin(math.pi * (t - tp) / 0.6))
        return k, g

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        k, g = self.lit(t)
        x, by, h = self.x, self.base_y, self.h
        bright = 0.45 + 0.55 * k
        c.saveLayerAlpha(None, int(255 * a))
        if k > 0:
            c.drawCircle(x, by - 0.5 * h, 0.8 * h, rad(x, by - 0.5 * h, 0.8 * h, [WARM + (int(60 * k + 90 * g),), WARM + (0,)]))
        lay = skia.Paint()
        lay.setColorFilter(skia.ColorFilters.Matrix([bright, 0, 0, 0, 0, 0, bright, 0, 0, 0, 0, 0, bright * 0.98, 0, 0, 0, 0, 0, 1, 0]))
        c.saveLayer(None, lay)
        # a soda-fountain drink mixer in profile: column at the back, the motor head over a steel cup
        c.drawOval(skia.Rect.MakeLTRB(x - 0.34 * h, by - 0.035 * h, x + 0.38 * h, by + 0.045 * h), paint((0, 0, 0), 0.7, blur=0.03 * h))
        b = rrect(x - 0.31 * h, by - 0.085 * h, x + 0.31 * h, by, 0.035 * h)
        c.drawRRect(b, chrome_h(x - 0.31 * h, by - 0.085 * h, x + 0.31 * h, by))
        c.drawRect(skia.Rect.MakeLTRB(x - 0.27 * h, by - 0.03 * h, x + 0.27 * h, by - 0.018 * h), paint((30, 30, 36), 0.6))
        col_ = skia.Path()
        col_.moveTo(x - 0.25 * h, by - 0.08 * h)
        col_.cubicTo(x - 0.26 * h, by - 0.45 * h, x - 0.22 * h, by - 0.72 * h, x - 0.15 * h, by - 0.86 * h)
        col_.lineTo(x - 0.03 * h, by - 0.86 * h)
        col_.cubicTo(x - 0.10 * h, by - 0.70 * h, x - 0.12 * h, by - 0.45 * h, x - 0.10 * h, by - 0.08 * h)
        col_.close()
        c.drawPath(col_, chrome_v(x - 0.27 * h, 0, x - 0.08 * h, 0))
        # the cup holder arm and the cup
        c.drawRect(skia.Rect.MakeLTRB(x - 0.12 * h, by - 0.47 * h, x + 0.06 * h, by - 0.44 * h), chrome_h(0, by - 0.47 * h, 0, by - 0.44 * h))
        cx_ = x + 0.13 * h
        top, bot = by - 0.62 * h, by - 0.13 * h
        wt, wb = 0.125 * h, 0.088 * h
        cup = skia.Path()
        cup.moveTo(cx_ - wt, top); cup.lineTo(cx_ + wt, top); cup.lineTo(cx_ + wb, bot)
        cup.quadTo(cx_, bot + 0.025 * h, cx_ - wb, bot); cup.close()
        c.drawPath(cup, chrome_v(cx_ - wt, 0, cx_ + wt, 0))
        c.drawPath(cup, lin(0, top, 0, bot, [(255, 255, 255, 30), (0, 0, 0, 0), (0, 0, 0, 90)]))
        c.drawRRect(rrect(cx_ - wt - 0.012 * h, top - 0.018 * h, cx_ + wt + 0.012 * h, top + 0.012 * h, 0.01 * h), chrome_h(0, top - 0.018 * h, 0, top + 0.012 * h))
        c.drawLine(cx_, by - 0.82 * h, cx_, top + 0.05 * h, paint((214, 218, 226), 1.0, stroke=0.016 * h))
        # the motor head
        hd = skia.Path()
        hd.addRRect(rrect(x - 0.24 * h, by - h, x + 0.30 * h, by - 0.80 * h, 0.1 * h))
        c.drawPath(hd, chrome_h(x - 0.24 * h, by - h, x + 0.30 * h, by - 0.80 * h))
        c.drawPath(hd, lin(x - 0.24 * h, 0, x + 0.30 * h, 0, [(0, 0, 0, 100), (0, 0, 0, 0), (255, 255, 255, 50), (0, 0, 0, 0), (0, 0, 0, 120)], [0.0, 0.18, 0.4, 0.65, 1.0]))
        c.drawLine(x - 0.16 * h, by - 0.90 * h, x + 0.2 * h, by - 0.90 * h, paint((36, 36, 42), 0.75, stroke=0.012 * h))
        c.drawCircle(x - 0.13 * h, by - 0.86 * h, 0.022 * h, paint(PINK, 0.95))
        c.restore()
        if g > 0:
            gy = by - h + (0.95 * h) * min(1.0, (1 - g) * 1.4)
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x - 0.35 * h, by - 1.05 * h, x + 0.35 * h, by))
            c.drawLine(x - 0.35 * h, gy, x + 0.35 * h, gy, paint((255, 250, 240), 0.5 * g, stroke=0.03 * h, blur=0.02 * h))
            c.restore()
        c.restore()


# ------------------------------------------------------------------ photos, paper
class Snap(It):
    """A photo print with a white border, tucked into the mirror with two strips of tape; slides up into place."""
    z = 20

    def __init__(self, key, cx, cy, w, rot, t_in, border=0.04):
        super().__init__(t_in, None, None, True)
        self.key, self.cx, self.cy, self.w, self.rot, self.border = key, cx, cy, w, rot, border
        self._h = None

    def height(self, res):
        if self._h is None:
            im = res.image(self.key)
            self._h = self.w * im.height() / im.width()
        return self._h

    def bounds(self, res):
        h = self.height(res)
        return skia.Rect.MakeLTRB(self.cx - self.w, self.cy - h, self.cx + self.w, self.cy + h)

    def cues(self):
        return [("slide", self.t_in, 0.16, {})] if self.t_in > 0 else []

    def box(self, res):
        h = self.height(res)
        b = self.w * self.border
        return self.cx - self.w / 2 - b, self.cy - h / 2 - b, self.cx + self.w / 2 + b, self.cy + h / 2 + b * 2.2

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        u = 1.0 if self.t_in <= 0 else ease_out_cubic(min(1.0, (t - self.t_in) / 0.45))
        im = res.image(self.key)
        h = self.height(res)
        x0, y0, x1, y1 = self.box(res)
        c.save()
        c.translate(0, 260 * (1 - u))
        c.rotate(self.rot * (0.4 + 0.6 * u), self.cx, self.cy)
        c.saveLayerAlpha(None, int(255 * a))
        sh = skia.Rect.MakeLTRB(x0 + 40, y0 + 60, x1 + 40, y1 + 60)
        c.drawRect(sh, paint((0, 0, 0), 0.7, blur=70))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), lin(0, y0, 0, y1, [(250, 246, 236), (232, 226, 212)]))
        c.drawImageRect(im, skia.Rect.MakeLTRB(self.cx - self.w / 2, self.cy - h / 2, self.cx + self.w / 2, self.cy + h / 2), SAMPLING, skia.Paint(AntiAlias=True))
        c.drawRect(skia.Rect.MakeLTRB(self.cx - self.w / 2, self.cy - h / 2, self.cx + self.w / 2, self.cy + h / 2), paint((0, 0, 0), 0.25, stroke=6))
        tw_, th_ = self.w * 0.2, self.w * 0.065
        for tx, ang in ((x0 + self.w * 0.08, -32), (x1 - self.w * 0.08, 32)):
            c.save(); c.translate(tx, y0 + th_ * 0.2); c.rotate(ang)
            c.drawRect(skia.Rect.MakeXYWH(-tw_ / 2, -th_ / 2, tw_, th_), paint((236, 226, 190), 0.72))
            c.restore()
        c.restore()
        c.restore()


class GuestCheck(It):
    """A pale green diner guest check: a printed band at the top, ruled rows, a TOTAL row. Slides in from below."""
    z = 22

    def __init__(self, cx, cy, w, h, rot, t_in, head, rows=7):
        super().__init__(t_in, None, None, True)
        self.cx, self.cy, self.w, self.h, self.rot, self.head, self.rows = cx, cy, w, h, rot, head, rows

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w, self.cy - self.h, self.cx + self.w, self.cy + self.h)

    def cues(self):
        return [("slide", self.t_in, 0.2, {})] if self.t_in > 0 else []

    def offset(self, t):
        return 0.0 if self.t_in <= 0 else 700 * (1 - ease_out_cubic(min(1.0, (t - self.t_in) / 0.45)))

    RULES = (0.30, 0.40, 0.50, 0.60, 0.70)
    TOTAL = 0.765
    STUB = 0.93

    def y_at(self, f):
        return self.cy - self.h / 2 + self.h * f

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.cx - self.w / 2, self.cy - self.h / 2, self.cx + self.w / 2, self.cy + self.h / 2
        c.save()
        c.translate(0, self.offset(t))
        c.rotate(self.rot, self.cx, self.cy)
        c.saveLayerAlpha(None, int(255 * a))
        c.drawRect(skia.Rect.MakeLTRB(x0 + 50, y0 + 70, x1 + 50, y1 + 70), paint((0, 0, 0), 0.7, blur=80))
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.save(); c.clipRect(r)
        tile_rect(c, tex(res, "check", 512), r, BOARD.CHECK_W, x0, y0)
        c.drawRect(r, lin(x0, y0, x1, y1, [(255, 255, 255, 40), (0, 0, 0, 0), (0, 0, 0, 40)]))
        c.restore()
        bh = self.h * 0.14
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + bh), paint(CHECK_INK, 0.92))
        s = min(bh * 0.55, fit(res, self.head, self.w * 0.8, "noteb", 0.1))
        dtext(c, res, self.head, self.cx, y0 + bh / 2 + cap_h(res, "noteb", s) / 2, s, "noteb", paint((236, 244, 228), 1.0), 0.1, "center")
        for f in self.RULES:
            y = self.y_at(f)
            c.drawLine(x0 + 40, y, x1 - 40, y, paint(CHECK_INK, 0.5, stroke=6))
        ty = self.y_at(self.TOTAL)
        c.drawLine(x0 + 40, ty, x1 - 40, ty, paint(CHECK_INK, 0.85, stroke=16))
        sy = self.y_at(self.STUB)
        k = x0 + 30
        while k < x1 - 30:
            c.drawCircle(k, sy, 9, paint((120, 130, 110), 0.6))
            k += 46
        c.restore()
        c.restore()


class Glass(It):
    """A straight-sided soda glass (so the fill height is to scale), a striped straw; the shake rises from t0 to t1
    up to `fill` of the glass."""
    z = 26

    def __init__(self, x, base_y, w, h, fill, t0, t1, t_in=-5.0):
        super().__init__(t_in, None, None, True)
        self.x, self.base_y, self.w, self.h, self.fill, self.t0, self.t1 = x, base_y, w, h, fill, t0, t1

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.base_y - self.h - 700, self.x + self.w, self.base_y + 200)

    def cues(self):
        return [("shimmer", self.t1 - 0.05, 0.10, {})]

    def inner(self):
        x, by, w, h = self.x, self.base_y, self.w, self.h
        return x - w / 2 + 26, by - h + 20, x + w / 2 - 26, by - 0.09 * h     # the capacity: full glass = 1

    def level(self, t):
        u = ease_in_out(min(1.0, max(0.0, (t - self.t0) / max(0.05, self.t1 - self.t0))))
        return self.fill * u

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        x, by, w, h = self.x, self.base_y, self.w, self.h
        ix0, iy0, ix1, iy1 = self.inner()
        c.saveLayerAlpha(None, int(255 * a))
        c.drawOval(skia.Rect.MakeLTRB(x - w * 0.6, by - 40, x + w * 0.66, by + 50), paint((0, 0, 0), 0.6, blur=40))
        # the straw (behind the front wall)
        st = skia.Path()
        sx0, sy0, sx1, sy1 = x - w * 0.05, iy1 - 60, x + w * 0.46, by - h - 230
        ang = math.atan2(sy1 - sy0, sx1 - sx0)
        L = math.hypot(sx1 - sx0, sy1 - sy0)
        c.save(); c.translate(sx0, sy0); c.rotate(math.degrees(ang))
        sw = w * 0.085
        c.drawRect(skia.Rect.MakeLTRB(0, -sw, L, sw), paint((250, 246, 240), 0.95))
        k = 0.0
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0, -sw, L, sw))
        while k < L + 400:
            q = skia.Path(); q.moveTo(k, -sw); q.lineTo(k + 90, -sw); q.lineTo(k + 30, sw); q.lineTo(k - 60, sw); q.close()
            c.drawPath(q, paint(PINK, 0.95))
            k += 260
        c.restore()
        c.drawRect(skia.Rect.MakeLTRB(0, -sw, L, sw), lin(0, -sw, 0, sw, [(255, 255, 255, 90), (0, 0, 0, 0), (0, 0, 0, 110)]))
        c.restore()
        # the shake
        lv = self.level(t)
        if lv > 0.002:
            top = iy1 - (iy1 - iy0) * lv
            body = skia.Path()
            body.moveTo(ix0, iy1); body.lineTo(ix0, top)
            nw = 6
            for i in range(nw + 1):
                xx = ix0 + (ix1 - ix0) * i / nw
                body.lineTo(xx, top + 14 * math.sin(i * 1.9 + t * 3.1) * min(1.0, lv * 8))
            body.lineTo(ix1, iy1); body.close()
            c.drawPath(body, lin(0, top, 0, iy1, [(255, 226, 236), (250, 168, 200), (226, 120, 160)], [0.0, 0.35, 1.0]))
            c.drawPath(body, lin(ix0, 0, ix1, 0, [(255, 255, 255, 70), (255, 255, 255, 0), (0, 0, 0, 60)], [0.0, 0.4, 1.0]))
        # the glass walls
        g = rrect(x - w / 2, by - h, x + w / 2, by, 34)
        c.drawRRect(g, paint((200, 230, 236), 0.10))
        c.drawRRect(g, paint((226, 246, 248), 0.55, stroke=14))
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2 + 6, by - 0.09 * h, x + w / 2 - 6, by - 6), lin(0, by - 0.09 * h, 0, by, [(220, 244, 246, 120), (150, 190, 196, 170)]))
        c.drawLine(x - w / 2 + 60, by - h + 60, x - w / 2 + 60, by - 0.12 * h, paint((255, 255, 255), 0.4, stroke=26, blur=6))
        c.drawLine(x + w / 2 - 50, by - h + 90, x + w / 2 - 50, by - 0.14 * h, paint((255, 255, 255), 0.18, stroke=12))
        c.drawOval(skia.Rect.MakeLTRB(x - w / 2, by - h - 30, x + w / 2, by - h + 30), paint((236, 250, 250), 0.6, stroke=10))
        c.restore()


class ClosedCard(It):
    """A CLOSED card on a string from a nail: drops in at t_in and swings to rest (damped)."""
    z = 60

    def __init__(self, nx, ny, w, h, drop, text, t_in):
        super().__init__(t_in, None, None, True)
        self.nx, self.ny, self.w, self.h, self.drop, self.text = nx, ny, w, h, drop, text

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.nx - self.w * 1.5, self.ny - 300, self.nx + self.w * 1.5, self.ny + self.drop + self.h + 600)

    def cues(self):
        return [("drop", self.t_in + 0.12, 0.22, {})] if self.t_in > 0 else []

    def text_box(self):
        cy = self.ny + self.drop + self.h / 2
        return self.nx - self.w / 2 + 80, cy - self.h * 0.32, self.nx + self.w / 2 - 80, cy + self.h * 0.32

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        a = self.fade(t) * min(1.0, (t - self.t_in) / 0.1)
        u = t - self.t_in
        fall = 1 - ease_out_cubic(min(1.0, u / 0.22))
        ang = 9.0 * math.exp(-u * 3.2) * math.cos(u * 9.0) * min(1.0, u / 0.2)
        c.save()
        c.translate(0, -700 * fall)
        c.rotate(ang, self.nx, self.ny)
        c.saveLayerAlpha(None, int(255 * a))
        x0, y0 = self.nx - self.w / 2, self.ny + self.drop
        x1, y1 = x0 + self.w, y0 + self.h
        for ex in (x0 + self.w * 0.18, x1 - self.w * 0.18):
            c.drawLine(self.nx, self.ny, ex, y0 + 40, paint((40, 34, 30), 0.95, stroke=10))
        c.drawCircle(self.nx, self.ny, 34, paint((160, 160, 170), 1.0))
        c.drawRect(skia.Rect.MakeLTRB(x0 + 40, y0 + 60, x1 + 40, y1 + 60), paint((0, 0, 0), 0.65, blur=50))
        card = rrect(x0, y0, x1, y1, 40)
        c.drawRRect(card, lin(0, y0, 0, y1, [(252, 248, 238), (232, 224, 206)]))
        c.drawRRect(rrect(x0 + 40, y0 + 40, x1 - 40, y1 - 40, 24), paint(PINK_D, 0.9, stroke=12))
        s = min(self.h * 0.5, fit(res, self.text, self.w * 0.8, "noteb"))
        dtext(c, res, self.text, self.nx, y0 + self.h / 2 + cap_h(res, "noteb", s) / 2, s, "noteb", paint(PINK_D, 1.0), 0.1, "center")
        c.restore()
        c.restore()


class TicketRail(It):
    """The order-ticket rail: a chrome bar with a row of steel balls that hold the tickets."""
    z = 40

    def __init__(self, x0, x1, y):
        super().__init__(-5.0, None, None, False)
        self.x0, self.x1, self.y = x0, x1, y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 300, self.x1 + 200, self.y + 300)

    def draw(self, c, res, t):
        x0, x1, y = self.x0, self.x1, self.y
        c.drawRect(skia.Rect.MakeLTRB(x0, y + 40, x1, y + 180), paint((0, 0, 0), 0.6, blur=40))
        c.drawRRect(rrect(x0, y - 70, x1, y + 70, 70), chrome_h(x0, y - 70, x1, y + 70))
        for ex in (x0 - 30, x1 + 30):
            c.drawCircle(ex, y, 90, rad(ex - 30, y - 30, 130, [(250, 250, 255), (150, 154, 164), (50, 52, 60)]))


class Ticket(It):
    """An order ticket that slides down under the rail and swings to rest: a small header, two big words."""
    z = 45

    def __init__(self, cx, top, w, h, rot, head, word1, word2, t_in, rgb=PENCIL, head_rgb=CHECK_INK):
        super().__init__(t_in, None, None, True)
        self.cx, self.top, self.w, self.h, self.rot = cx, top, w, h, rot
        self.head, self.word1, self.word2, self.rgb, self.head_rgb = head, word1, word2, rgb, head_rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.w, self.top - 900, self.cx + self.w, self.top + self.h + 300)

    def cues(self):
        return [("snip", self.t_in + 0.1, 0.2, {})] if self.t_in > 0 else []

    def boxes(self, res):
        x0, x1 = self.cx - self.w / 2, self.cx + self.w / 2
        return [(x0 + 60, self.top + 150, x1 - 60, self.top + self.h * 0.85)]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = t - self.t_in
        a = self.fade(t) * min(1.0, u / 0.1)
        slide = 1 - ease_out_cubic(min(1.0, u / 0.25))
        ang = self.rot + 6.0 * math.exp(-u * 3.5) * math.sin(u * 10.0) * min(1.0, u / 0.15)
        x0, x1 = self.cx - self.w / 2, self.cx + self.w / 2
        y0, y1 = self.top, self.top + self.h
        c.save()
        c.translate(0, -800 * slide)
        c.rotate(ang, self.cx, y0)
        c.saveLayerAlpha(None, int(255 * a))
        c.drawRect(skia.Rect.MakeLTRB(x0 + 40, y0 + 60, x1 + 40, y1 + 60), paint((0, 0, 0), 0.6, blur=50))
        tk = skia.Path()
        tk.moveTo(x0, y0); tk.lineTo(x1, y0); tk.lineTo(x1, y1)
        n = 9
        for i in range(n + 1):
            tk.lineTo(x1 - (x1 - x0) * i / n, y1 - (24 if i % 2 else 0))
        tk.close()
        c.drawPath(tk, lin(0, y0, 0, y1, [mix(TICKET, (255, 255, 255), 0.3), TICKET, mix(TICKET, (150, 130, 100), 0.18)]))
        c.drawLine(x0 + 50, y0 + self.h * 0.22, x1 - 50, y0 + self.h * 0.22, paint(self.head_rgb, 0.7, stroke=8))
        hs = min(self.h * 0.08, fit(res, self.head, self.w * 0.84, "noteb", 0.06))
        dtext(c, res, self.head, self.cx, y0 + self.h * 0.16, hs, "noteb", paint(self.head_rgb, 1.0), 0.06, "center")
        s = min(self.h * 0.2, min(fit(res, self.word1, self.w * 0.84, "fig"), fit(res, self.word2, self.w * 0.84, "fig")))
        dtext(c, res, self.word1, self.cx, y0 + self.h * 0.48, s, "fig", paint(self.rgb, 1.0), 0.0, "center")
        dtext(c, res, self.word2, self.cx, y0 + self.h * 0.48 + s * 1.05, s, "fig", paint(self.rgb, 1.0), 0.0, "center")
        c.restore()
        c.restore()


# ------------------------------------------------------------------ type
class Label(It):
    """Type on the mirror (or on paper). style: 'gold' (gold leaf), 'ink' (cream with a dark halo), 'pink' (pink with
    a soft glow), 'paper' (dark ink, no halo). Rises in at t_in. A figure may wait in a placeholder slot (a dashed box
    with three dots) from t_in until t_land, when it lands whole with a small pop and a flash; it never shows any
    other number. rot / pivot rotate it with the paper it sits on; dy_fn(t) moves it with that paper."""
    z = 70

    def __init__(self, text, x, y, size, font="note", style="ink", rgb=None, t_in=-5.0, align="left", track=0.02,
                 t_land=None, max_w=None, sound=None, rot=0.0, pivot=None, dy_fn=None):
        super().__init__(t_in, None, None, True)
        self.text, self.x, self.y, self.size, self.font, self.style = text, x, y, size, font, style
        self.rgb = rgb or {"gold": GOLD, "ink": INK, "pink": PINK, "paper": PENCIL}[style]
        self.align, self.track, self.t_land, self.max_w, self.sound = align, track, t_land, max_w, sound
        self.rot, self.pivot, self.dy_fn = rot, pivot or (x, y), dy_fn

    def sz(self, res):
        if self.max_w:
            return min(self.size, self.max_w / max(1e-6, tw(res, self.text, 1000, self.font, self.track)) * 1000)
        return self.size

    def box(self, res):
        s = self.sz(res)
        w = tw(res, self.text, s, self.font, self.track)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        desc = 0.22 if any(ch in self.text for ch in "gjpqy,") else 0.04
        return x0, self.y - cap_h(res, self.font, s) * (1.1 if any(ch in self.text for ch in "$?\u201c\"'") else 1.0), x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 1200)

    def cues(self):
        out = []
        if self.t_land is not None and self.t_land > 0:
            out.append((self.sound or "pop", self.t_land, 0.18, {}))
        elif self.sound and self.t_in > 0:
            out.append((self.sound, self.t_in, 0.08, {}))
        return out

    def ink(self, c, res, x, y, s, a):
        st, f, tr, al = self.style, self.font, self.track, self.align
        if st == "gold":
            gold_text(c, res, self.text, x, y, s, a, tr, al, f)
        elif st == "paper":
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, a), tr, al)
        else:
            dtext(c, res, self.text, x, y, s, f, paint((0, 0, 0), 0.85 * a, blur=s * 0.2), tr, al)
            if st == "pink":
                dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.5 * a, blur=s * 0.1), tr, al)
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, a), tr, al)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        s = self.sz(res)
        dy = 0.0
        if self.t_in > 0 and self.t_land is None:
            u = (t - self.t_in) / 0.3
            if u < 1:
                a *= max(0.0, u)
                dy = 0.08 * s * (1 - ease_out_cubic(max(0.0, u)))
        c.save()
        if self.dy_fn:
            c.translate(0, self.dy_fn(t))
        if self.rot:
            c.rotate(self.rot, *self.pivot)
        if self.t_land is not None and t < self.t_land:
            x0, y0, x1, y1 = self.box(res)
            if self.t_in > 0:
                a *= min(1.0, max(0.0, (t - self.t_in) / 0.3))
            if a > 0.01:
                ch = y1 - y0
                mrgb = (110, 104, 96) if self.style == "paper" else MUTE
                p = paint(mrgb, 0.45 * a, stroke=max(8.0, s * 0.025))
                p.setPathEffect(skia.DashPathEffect.Make([s * 0.12, s * 0.08], 0))
                c.drawRRect(rrect(x0, y0 - ch * 0.08, x1, y1 + ch * 0.04, s * 0.1), p)
                cy = (y0 + y1) / 2
                for k in (-1, 0, 1):
                    c.drawCircle((x0 + x1) / 2 + k * s * 0.22, cy, s * 0.045, paint(mrgb, 0.7 * a))
            c.restore()
            return
        sc, flash = 1.0, 0.0
        if self.t_land is not None and t < self.t_land + 0.25:
            u = (t - self.t_land) / 0.25
            sc = 1.12 - 0.12 * ease_out_cubic(u)
            flash = 1 - u
        if sc != 1.0:
            x0, y0, x1, y1 = self.box(res)
            cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
            c.translate(cx_, cy_); c.scale(sc, sc); c.translate(-cx_, -cy_)
        y = self.y + dy
        self.ink(c, res, self.x, y, s, a)
        if flash > 0:
            dtext(c, res, self.text, self.x, y, s, self.font, paint((255, 255, 255), 0.55 * flash * a, blur=s * 0.08), self.track, self.align)
        c.restore()


class Stroke(It):
    """A pink line that draws on (a strike-through) or an arrow (head=True)."""
    z = 75

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.3, width=40.0, rgb=PINK, head=False):
        super().__init__(t_in, None, None, True)
        self.p, self.dur, self.width, self.rgb, self.head = (x0, y0, x1, y1), dur, width, rgb, head

    def bounds(self, res):
        x0, y0, x1, y1 = self.p
        return skia.Rect.MakeLTRB(min(x0, x1) - 500, min(y0, y1) - 500, max(x0, x1) + 500, max(y0, y1) + 500)

    def cues(self):
        return [("snip" if not self.head else "slide", self.t_in, 0.14, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01 or t < self.t_in:
            return
        u = ease_out_cubic(min(1.0, (t - self.t_in) / self.dur))
        x0, y0, x1, y1 = self.p
        xe, ye = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        c.drawLine(x0, y0, xe, ye, paint((0, 0, 0), 0.6 * a, stroke=self.width * 1.8, blur=self.width * 0.5))
        c.drawLine(x0, y0, xe, ye, paint(self.rgb, 0.5 * a, stroke=self.width * 2.2, blur=self.width * 0.8))
        c.drawLine(x0, y0, xe, ye, paint(self.rgb, a, stroke=self.width))
        if self.head and u > 0.6:
            ang = math.atan2(y1 - y0, x1 - x0)
            k = (u - 0.6) / 0.4
            hl = self.width * 4.5 * k
            for s_ in (-1, 1):
                hx = xe - hl * math.cos(ang + s_ * 0.6)
                hy = ye - hl * math.sin(ang + s_ * 0.6)
                c.drawLine(xe, ye, hx, hy, paint(self.rgb, a, stroke=self.width))


# ------------------------------------------------------------------ frame furniture
class Band(Item):
    """Bottom (top=False): from y down, the mirror in deep shadow (world-anchored), so the captions and the fixed line
    sit on the same world and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
    z = 95

    def __init__(self, y, top, soft=0.022, tint=46):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.soft, self.tint = y, top, soft, tint

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        if self.top:
            y0, y1 = H * (self.y + self.soft / 2), H * (self.y - self.soft / 2)
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
        else:
            y0, y1 = H * (self.y - self.soft / 2), H * (self.y + self.soft / 2)
            r = skia.Rect.MakeLTRB(0, y0, W, H)
        c.saveLayer(r, None)
        c.drawRect(r, paint(BG, 1.0))
        c.save(); c.clipRect(r); c.setMatrix(m)
        tile_rect(c, tex(res, "mirror", 1024), res.view, BOARD.MIRROR_W, 0, 0, tinted((self.tint * 2.2, self.tint * 2.0, self.tint * 2.1)))
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 40), (0, 0, 0, 0), (0, 0, 0, 150)], [0.0, 0.3, 1.0]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed line just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.684, size_frac=0.0135, gap=0.022):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([H * self.fs] + [fit(res, s, 0.78 * W, "note", 0.03) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, H * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "note", paint((0, 0, 0), 0.85, blur=fs * 0.25), 0.03, "center")
            dtext(c, res, s, x, y, fs, "note", paint((214, 204, 200), 0.92), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ build
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="mirror.png", bg=BG, grade=(1.02, 1.0, 0.985), grain=0.022, glow=0.30, vignette=0.62, curve=0.22, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.26, zmax=1.6, radius=None):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.66 * FH / z, strength)
        return z

    def lab(*a, **kw):
        it = add(Label(*a, **kw))
        film._labels.append(it)
        return it

    def away(items, t0, t1=None):
        for it in items:
            it.away = (t0, t1)

    mirror = Mirror()
    film.items[film.items.index(film.board)] = mirror
    film.board = mirror
    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ============================================================ the back bar
    rng = np.random.default_rng(127)
    spots = []
    for _ in range(46):
        spots.append((float(rng.uniform(WALL[0], WALL[2])), float(rng.uniform(WALL[1], WALL[3])), float(rng.uniform(260, 900)),
                      WARM if rng.random() < 0.75 else PINK_L, float(rng.uniform(0.05, 0.14)), int(rng.integers(1, 4))))
    add(Reflections(dur, spots))
    for px in (C0 - 2400, C1 - 2400, C2 - 2400, C2 + 2400):
        add(Pilaster(px, WALL[1], WALL[3]))
    for i, cy_ in enumerate(CORN):
        for j, cx_ in enumerate((C0, C1, C2)):
            add(Cornice(cx_ - 2400 + PIL_W / 2, cx_ + 2400 - PIL_W / 2, cy_, dur, ph=1.3 * i + 2.1 * j))

    # ============================================================ A: frame 0, the question (line 1), the lesson (11)
    t1_sales, t1_two, t1_how = W(1, "salesman"), W(1, "two"), W(1, "How")
    t11_lesson, t11_sell, t11_exactly, t11_keep = W(11, "lesson"), W(11, "sell"), W(11, "exactly"), W(11, "keep")
    t12_eight = W(12, "eight")
    AB = (C0 - 1650, R0 - 2250, C0 + 1650, R0 - 250)
    t_q_off = t11_lesson - 0.25                                  # the question's letters pop out
    t_l_off = E(11) + 0.35                                       # the lesson's letters pop out (camera gone)
    t_q_back = t12_eight + 0.15                                  # the question presses back in (before the loop)
    qrows = [dict(text=F.Q1_TXT, x=C0, y=R0 - 1700, size=500, on=[(-5.0, t_q_off), (t_q_back, None)], dur=0.35),
             dict(text=F.Q2_TXT, x=C0, y=R0 - 1100, size=500, on=[(-5.0, t_q_off + 0.08), (t_q_back + 0.12, None)], dur=0.25),
             dict(text=F.Q3_TXT, x=C0, y=R0 - 500, size=500, rgb=PINK_L, on=[(-5.0, t_q_off + 0.16), (t_q_back + 0.24, None)], dur=0.35)]
    lrows = [dict(text=F.LESSON_TXT[0], x=C0, y=R0 - 1700, size=500, max_w=2950, on=[(t11_lesson + 0.05, t_l_off)], dur=0.3),
             dict(text=F.LESSON_TXT[1], x=C0, y=R0 - 1100, size=500, max_w=2950, rgb=PINK_L, on=[(t11_sell - 0.05, t_l_off + 0.08)], dur=0.45),
             dict(text=F.LESSON_TXT[2], x=C0, y=R0 - 500, size=500, max_w=2950, rgb=PINK_L, on=[(t11_exactly + 0.05, t_l_off + 0.16)], dur=0.45)]
    boardA = add(LetterBoard(*AB, CORN[0], qrows + lrows))
    shelfA = add(Shelf(C0 - 1800, C0 + 1800, R0 + 1350))
    mixA = add(Mixer(C0 - 1000, R0 + 1350, 1380, t_lit=-5.0, pulse=(t1_sales - 0.1, t12_eight - 0.05)))
    a_buy = [lab(F.BUYOUT_TXT, C0 + 620, R0 + 760, 880, "fig", "gold", align="center", max_w=2050, track=0.0),
             lab(F.BUY_SUB_TXT, C0 + 620, R0 + 1110, 210, "noteb", "ink", align="center", track=0.08, max_w=2000)]
    a_job = [lab(F.MIXER_TAG1_TXT, C0 - 1650, R0 + 1720, 200, "noteb", "pink", track=0.08),
             lab(F.MIXER_TAG2_TXT, C0 - 1650, R0 + 1960, 230, "noteb", "ink", track=0.05, max_w=3300)]
    boxA = (C0 - 1700, R0 - 2350, C0 + 1700, R0 + 2050)
    boxA11 = (C0 - 1700, R0 - 2400, C0 + 1700, R0 - 100)

    # ============================================================ B: 1954, the photo, eight mixers (line 2)
    t2_fifty, t2_ray, t2_burger, t2_eight, t2_multi = W(2, "fifty"), W(2, "Ray"), W(2, "burger"), W(2, "eight"), W(2, "Multimixers")
    b = []
    b.append(lab(F.VISIT_TXT, C0 - 1650, R1 - 1780, 760, "fig", "gold", t_in=L(2) - 0.1, t_land=t2_fifty, track=0.0))
    b.append(lab(F.STAND1_TXT, C0 + 250, R1 - 2090, 250, "noteb", "ink", t_in=t2_burger - 0.05, track=0.05, max_w=1400))
    b.append(lab(F.STAND2_TXT, C0 + 250, R1 - 1810, 250, "noteb", "pink", t_in=t2_burger + 0.05, track=0.05, max_w=1400))
    snap1 = add(Snap("P01", C0 - 640, R1 - 590, 2000, -1.6, t2_ray - 0.15))
    b.append(snap1)
    for j, line in enumerate(F.P01_TXT):
        b.append(lab(line, C0 + 560, R1 - 1060 + j * 270, 215, "noteb", "ink", t_in=t2_ray + 0.05 + 0.08 * j, track=0.04, max_w=1100))
    b.append(lab(F.P01_CREDIT_TXT.split(" \u00b7 ")[0], C0 + 560, R1 - 140, 130, "note", "ink", rgb=MUTE, t_in=t2_ray + 0.2, track=0.05, max_w=1100))
    b.append(lab(F.P01_CREDIT_TXT.split(" \u00b7 ")[1], C0 + 560, R1 + 30, 130, "note", "ink", rgb=MUTE, t_in=t2_ray + 0.2, track=0.05, max_w=1100))
    shelfB = add(Shelf(C0 - 1800, C0 + 1800, R1 + 1450))
    mixers = []
    t_m0, t_m1 = t2_burger + 0.1, t2_eight
    for i in range(F.MIXERS):
        mixers.append(add(Mixer(C0 - 1470 + i * 420, R1 + 1450, 700, t_lit=t_m0 + (t_m1 - t_m0) * i / (F.MIXERS - 1),
                                t_in=L(2) + 0.1, pulse=(t12_eight + 0.03 * i,), sound=(i % 2 == 1))))
    b.append(lab(F.MIXERS_TXT, C0 - 1650, R1 + 2300, 640, "fig", "gold", t_in=t2_burger, t_land=t2_eight, track=0.0))
    b.append(lab(F.MIXERS_SUB1_TXT, C0 - 1080, R1 + 1990, 300, "noteb", "ink", t_in=t2_eight + 0.1, track=0.05, max_w=2700))
    b.append(lab(F.MIXERS_SUB2_TXT, C0 - 1080, R1 + 2290, 250, "noteb", "pink", t_in=t2_eight + 0.25, track=0.06, max_w=2700))
    boxB = (C0 - 1700, R1 - 2400, C0 + 1700, R1 + 2380)
    boxB2 = (C0 - 1700, R1 + 500, C0 + 1700, R1 + 2400)

    # ============================================================ C: the brothers' menu board (line 3)
    t3_mcd, t3_built, t3_nine, t3_fast = W(3, "McDonald"), W(3, "built"), W(3, "nine"), W(3, "fast")
    CB = (C0 - 1650, R2 - 2450, C0 + 1650, R2 + 750)
    crow = [dict(text=F.BROS_TXT, x=C0, y=R2 - 1900, size=260, max_w=2900, on=[(t3_mcd - 0.1, None)], dur=0.45, track=0.03),
            dict(text=F.CITY_TXT, x=C0, y=R2 - 1560, size=200, max_w=2700, rgb=PINK_L, on=[(t3_built - 0.05, None)], dur=0.4, track=0.06)]
    boardC = add(LetterBoard(*CB, CORN[2], crow, t_in=L(3) - 0.35))
    # nine menu slots (grey strips: the items themselves are not in the old research)
    slots = []
    for i in range(F.MENU_ITEMS):
        slots.append((C0 - 1350, R2 - 1250 + i * 210))
    slot_t0, slot_t1 = t3_built + 0.1, t3_nine

    class Slots(It):
        z = 36

        def draw(self, c, res, t):
            a = self.fade(t)
            for i, (sx, sy) in enumerate(slots):
                ti = slot_t0 + (slot_t1 - slot_t0) * i / (len(slots) - 1)
                u = min(1.0, max(0.0, (t - ti) / 0.12))
                if u <= 0:
                    continue
                w1 = 1600 + 380 * ((i * 7) % 3) / 2
                c.drawRRect(rrect(sx, sy - 70, sx + w1 * ease_out_cubic(u), sy + 40, 20), paint((150, 146, 150), 0.75 * u * a))
                c.drawRRect(rrect(C0 + 900, sy - 70, C0 + 900 + 420 * ease_out_cubic(u), sy + 40, 20), paint((150, 146, 150), 0.55 * u * a))

        def bounds(self, res):
            return skia.Rect.MakeLTRB(C0 - 1700, R2 - 1500, C0 + 1700, R2 + 800)
    slotsC = add(Slots(-5.0, None, None, False))
    cc = []
    cc.append(lab(F.ITEMS_TXT, C0 - 1650, R2 + 1900, 900, "fig", "gold", t_in=t3_built, t_land=t3_nine, track=0.0))
    cc.append(lab(F.ITEMS_SUB_TXT, C0 - 900, R2 + 1420, 300, "noteb", "ink", t_in=t3_nine + 0.05, track=0.04, max_w=2550))
    cc.append(lab(F.SPEEDEE_TXT, C0 - 900, R2 + 1780, 230, "noteb", "pink", t_in=t3_fast - 0.1, track=0.03, max_w=2550))
    boxC = (C0 - 1700, R2 - 2550, C0 + 1700, R2 + 1950)

    # ============================================================ D: mixer salesman -> franchise agent (line 4)
    t4_kroc, t4_fifties, t4_became, t4_franchise, t4_agent = W(4, "Kroc"), W(4, "fifties"), W(4, "became"), W(4, "franchise"), W(4, "agent")
    d = []
    d.append(lab(F.BORN_TXT, C1 - 1650, R2 - 2150, 240, "noteb", "pink", t_in=t4_fifties - 0.1, track=0.06, max_w=3200))
    was = lab(F.WAS_TXT, C1 - 1650, R2 - 1680, 340, "noteb", "ink", t_in=L(4) - 0.1, track=0.04, max_w=3200)
    d.append(was)
    d.append(add(Stroke(C1 - 1690, R2 - 1800, C1 - 1650 + 1960, R2 - 1800, t4_became - 0.15, dur=0.28, width=34)))
    d.append(lab(F.NOW1_TXT, C1 - 1650, R2 - 950, 640, "fig", "gold", t_in=t4_became + 0.05, track=0.0, max_w=3300))
    d.append(lab(F.NOW2_TXT, C1 - 1650, R2 - 300, 640, "fig", "gold", t_in=t4_became + 0.2, track=0.0, max_w=3300))
    d.append(lab(F.FOR_TXT, C1 - 1650, R2 + 60, 220, "noteb", "ink", t_in=t4_agent, track=0.05, max_w=3300))
    snap2 = add(Snap("P02", C1 + 30, R2 + 1260, 2800, 1.0, L(4) + 0.1))
    d.append(snap2)
    d.append(lab(F.P02_TXT, C1 - 1650, R2 + 2640, 200, "noteb", "ink", t_in=L(4) + 0.4, track=0.04, max_w=3300))
    d.append(lab(F.P02_CREDIT_TXT, C1 - 1650, R2 + 2850, 130, "note", "ink", rgb=MUTE, t_in=L(4) + 0.4, track=0.05))
    boxD = (C1 - 1700, R2 - 2500, C1 + 1700, R2 + 2900)

    # ============================================================ E: the guest check (line 5)
    t5_sixty, t5_bought, t5_them, t5_two = W(5, "sixty"), W(5, "bought"), W(5, "them"), W(5, "two")
    ck_cx, ck_cy, ck_w, ck_h, ck_rot = C1 - 40, R1 - 120, 2900, 4100, -2.0
    check = add(GuestCheck(ck_cx, ck_cy, ck_w, ck_h, ck_rot, L(5) - 0.3, F.CHECK_HEAD_TXT))
    ckx0 = ck_cx - ck_w / 2 + 170

    def ckdy(t, ck=check):
        return ck.offset(t)
    piv = (ck_cx, ck_cy)
    kw = dict(rot=ck_rot, pivot=piv, dy_fn=ckdy)
    e = [check]
    e.append(lab(F.CHECK_DATE_TXT, ckx0, check.y_at(0.27), 170, "noteb", "paper", rgb=CHECK_INK, t_in=L(5) - 0.3, track=0.12, **kw))
    e.append(lab(F.CHECK_YEAR_TXT, ckx0 + 620, check.y_at(0.285), 520, "fig", "paper", t_in=L(5) - 0.3, t_land=t5_sixty, **kw))
    e.append(lab(F.CHECK_BY_TXT, ckx0, check.y_at(0.375), 250, "noteb", "paper", t_in=t5_bought - 0.05, track=0.03, max_w=ck_w - 340, **kw))
    e.append(lab(F.CHECK_TO_TXT, ckx0, check.y_at(0.475), 250, "noteb", "paper", t_in=t5_them - 0.05, track=0.03, max_w=ck_w - 340, **kw))
    e.append(lab(F.SONNEBORN_TXT, ckx0, check.y_at(0.575), 200, "note", "paper", rgb=(92, 86, 84), t_in=t5_them + 0.15, track=0.04, max_w=ck_w - 340, **kw))
    e.append(lab(F.CHECK_TOTAL_TXT, ckx0, check.y_at(0.745), 300, "noteb", "paper", rgb=CHECK_INK, t_in=L(5) - 0.3, track=0.12, **kw))
    e.append(lab(F.BUYOUT_TXT, ck_cx + ck_w / 2 - 170, check.y_at(0.895), 720, "fig", "paper", rgb=PINK_D, align="right",
                 t_in=L(5) - 0.3, t_land=t5_two, max_w=ck_w - 400, sound="impact", **kw))
    boxE = (C1 - 1700, R1 - 2350, C1 + 1700, R1 + 2100)

    # ============================================================ F: three glasses to scale (line 6)
    t6_million, t6_each, t6_tax, t6_seven, t6_taxes = W(6, "million"), W(6, "each"), W(6, "tax"), W(6, "seven"), W(6, "taxes")
    f = []
    f.append(lab(F.SPLIT_HEAD_TXT, C1 - 1650, R0 - 1800, 560, "fig", "gold", t_in=L(6) - 0.2, track=0.0))
    f.append(lab(F.GLASS_UNIT_TXT, C1 - 1650, R0 - 1450, 240, "noteb", "pink", t_in=L(6) - 0.1, track=0.06))
    shelfF = add(Shelf(C1 - 1800, C1 + 1800, R0 + 1250))
    GX = (C1 - 1150, C1, C1 + 1150)
    GH, GW = 1820, 760
    gt = [(L(6) - 0.15, t6_each + 0.05), (t6_million, t6_each + 0.25), (t6_tax + 0.05, t6_seven + 0.1)]
    land = [t6_each, t6_each + 0.18, t6_seven]
    for i in range(3):
        f.append(add(Glass(GX[i], R0 + 1250, GW, GH, F.GLASS_VALUES[i], gt[i][0], gt[i][1], t_in=L(6) - 0.3)))
        txt = F.EACH_TXT if i < 2 else F.TAX_TXT
        f.append(lab(txt, GX[i], R0 + 1250 - GH - 380, 400, "fig", "gold", align="center", t_in=L(6) - 0.2, t_land=land[i], track=0.0, max_w=1050))
        f.append(lab(F.GLASS_NAMES[i], GX[i], R0 + 1620, 230, "noteb", "ink" if i < 2 else "pink", align="center", t_in=L(6) - 0.2 + 0.1 * i, track=0.06))
    f.append(lab(F.SPLIT_SUM_TXT, C1 - 1650, R0 + 1970, 240, "noteb", "ink", t_in=t6_taxes, track=0.04, max_w=3300))
    f.append(lab(F.SPLIT_SRC_TXT, C1 - 1650, R0 + 2200, 150, "note", "ink", rgb=MUTE, t_in=t6_taxes + 0.1, track=0.06, max_w=3300))
    boxF = (C1 - 1700, R0 - 2350, C1 + 1700, R0 + 2250)

    # ============================================================ G: the name board (lines 7-8)
    t7_twist, t7_name, t7_sale, t7_orig, t7_didnt = W(7, "twist"), W(7, "name"), W(7, "sale"), W(7, "original"), W(7, "didn't")
    t8_big, t8_closed, t8_opened = W(8, "Big"), W(8, "closed"), W(8, "opened")
    GB = (C2 - 1650, R0 - 2350, C2 + 1650, R0 - 700)
    BMX = C2 - 480
    grows = [dict(text=F.NAME_TXT, x=C2, y=R0 - 1220, size=640, max_w=2950, on=[(-5.0, t7_name - 0.05)], dur=0.4, mode="fly",
                  fly=(2600.0, -3400.0), out_dur=0.7, track=0.04),
             dict(text=F.BIGM1_TXT, x=BMX, y=R0 - 1720, size=300, on=[(t8_big - 0.45, None)], dur=0.2, track=0.1),
             dict(text=F.BIGM2_TXT, x=BMX, y=R0 - 980, size=640, on=[(t8_big - 0.3, None)], dur=0.35, track=0.12)]
    boardG = add(LetterBoard(*GB, CORN[0], grows))
    g = []
    g.append(lab(F.NAME_SOLD_TXT, C2 - 1650, R0 - 60, 520, "fig", "gold", t_in=t7_sale - 0.15, track=0.0, max_w=3300))
    g.append(lab(F.REST1_TXT, C2 - 1650, R0 + 480, 240, "noteb", "ink", t_in=t7_orig - 0.1, track=0.04, max_w=3300))
    g.append(lab(F.REST2_TXT, C2 - 1650, R0 + 920, 430, "noteb", "pink", t_in=t7_didnt - 0.05, track=0.05, max_w=3300))
    card = add(ClosedCard(C2 + 1150, R0 - 2600, 1000, 500, 1560, F.CLOSED_TXT, t8_closed - 0.05))
    g.append(lab(F.NEARBY_TXT, C2 - 1650, R0 + 1460, 240, "noteb", "ink", t_in=t8_opened - 0.1, track=0.04, max_w=3300))
    g.append(lab(F.MEMOIR_TXT, C2 - 1650, R0 + 1670, 150, "note", "ink", rgb=MUTE, t_in=t8_opened, track=0.06, max_w=3300))
    boxG = (C2 - 1700, R0 - 2450, C2 + 1700, R0 + 1750)

    # ============================================================ H: the ticket rail (line 9)
    t9_built, t9_scaled, t9_chose, t9_sell = W(9, "built"), W(9, "scaled"), W(9, "chose"), W(9, "sell")
    add(TicketRail(C2 - 1750, C2 + 1750, R1 - 2200))
    h = []
    TX = (C2 - 1150, C2, C2 + 1150)
    tks = []
    for i, ((head, word), tt) in enumerate(zip(F.TICKETS, (t9_built - 0.15, t9_scaled - 0.15, t9_chose - 0.1))):
        w1, w2 = word.split()
        tks.append(add(Ticket(TX[i], R1 - 2200 + 20, 1020, 2550, (-2.0, 1.2, -0.8)[i], head, w1, w2, tt,
                              rgb=PINK_D if i == 2 else PENCIL)))
    h += tks
    h.append(lab(F.NAPOLI1_TXT, C2 - 1650, R1 + 890, 240, "noteb", "ink", t_in=t9_chose - 0.05, track=0.04, max_w=3300))
    h.append(lab(F.NAPOLI2_TXT, C2 - 1650, R1 + 1190, 240, "noteb", "pink", t_in=t9_chose + 0.05, track=0.04, max_w=3300))
    h.append(lab(F.NAPOLI_SRC_TXT, C2 - 1650, R1 + 1410, 150, "note", "ink", rgb=MUTE, t_in=t9_chose + 0.05, track=0.06))
    boxH = (C2 - 1700, R1 - 2400, C2 + 1700, R1 + 1500)

    # ============================================================ I: today (line 10)
    t10_today, t10_forty, t10_mcd, t10_ninety, t10_owned = W(10, "Today"), W(10, "forty"), W(10, "McDonald"), W(10, "ninety"), W(10, "owned")
    ii = []
    ii.append(lab(F.LOC_TXT, C2 - 1650, R2 - 1500, 980, "fig", "gold", t_in=L(10) - 0.15, t_land=t10_forty, track=0.0, max_w=3300, sound="impact"))
    ii.append(lab(F.LOC_SUB_TXT + " \u00b7 " + F.COUNTRIES_TXT, C2 - 1650, R2 - 1120, 240, "noteb", "ink", t_in=t10_mcd - 0.05, track=0.05, max_w=3300))
    snap3 = add(Snap("P03", C2 - 880, R2 + 230, 1520, -1.8, t10_today - 0.1))
    ii.append(snap3)
    ii.append(lab(F.P03_TXT, C2 - 1650, R2 + 1130, 170, "noteb", "ink", t_in=t10_today, track=0.05, max_w=1550))
    ii.append(lab(F.P03_CREDIT_TXT, C2 - 1650, R2 + 1300, 105, "note", "ink", rgb=MUTE, t_in=t10_today, track=0.04, max_w=1550))
    DB = (C2 + 50, R2 - 800, C2 + 1650, R2 + 800)
    boardI = add(LetterBoard(*DB, R2 - 800, [], t_in=L(10) - 0.2, chains=False, frame=70))
    dots = add(Dots(DB[0] + 110, DB[1] + 110, (DB[2] - DB[0]) - 220, F.DOTS_LIT, t10_ninety + 0.05, t_in=L(10) - 0.2))
    ii.append(lab(F.DOT_TXT, C2 + 50, R2 + 1000, 155, "note", "ink", rgb=MUTE, t_in=t10_ninety - 0.15, track=0.04, max_w=1600))
    ii.append(lab(F.SHARE_TXT, C2 - 1650, R2 + 2050, 760, "fig", "gold", t_in=L(10), t_land=t10_ninety, track=0.0))
    ii.append(lab(F.SHARE1_TXT, C2 - 120, R2 + 1700, 250, "noteb", "ink", t_in=t10_ninety + 0.02, track=0.04, max_w=1770))
    ii.append(lab(F.SHARE2_TXT, C2 - 120, R2 + 1990, 250, "noteb", "pink", t_in=t10_ninety + 0.1, track=0.04, max_w=1770))
    ii.append(lab(F.RESULTS_TXT, C2 - 1650, R2 + 2290, 150, "note", "ink", rgb=MUTE, t_in=t10_ninety + 0.2, track=0.06, max_w=3300))
    boxI = (C2 - 1700, R2 - 2450, C2 + 1700, R2 + 2350)
    boxWall = (WALL[0] + 100, CORN[0] - 300, WALL[2] - 100, R2 + 2500)

    # ============================================================ during the lesson the hook's figure steps back

    # ============================================================ camera
    z0 = frame(0.0, *boxA, rot=-0.12, strength=0.22)
    frame(t1_sales + 0.1, *boxA, rot=-0.08, k=1.015, strength=0.24, light=(C0 - 600, R0 + 300))
    frame(t1_two + 0.15, *boxA, rot=-0.04, k=1.03, strength=0.24, light=(C0 + 400, R0 + 400))
    frame(E(1) + 0.05, *boxA, rot=-0.02, k=1.035, strength=0.24)
    frame(L(2) + 0.35, *boxB, rot=0.1, strength=0.24)
    frame(t2_eight + 0.2, *boxB, rot=0.06, k=1.02, strength=0.24, light=(C0, R1 + 1600))
    frame(E(2) + 0.05, *boxB, rot=0.04, k=1.03, strength=0.24, light=(C0, R1 + 1600))
    frame(L(3) + 0.35, *boxC, rot=-0.1, strength=0.24)
    frame(E(3) + 0.05, *boxC, rot=-0.06, k=1.015, strength=0.24)
    frame(L(4) + 0.3, *boxD, rot=0.1, strength=0.24)
    frame(E(4) + 0.05, *boxD, rot=0.06, k=1.015, strength=0.24)
    frame(L(5) + 0.35, *boxE, rot=-0.08, strength=0.24)
    frame(E(5) + 0.05, *boxE, rot=-0.05, k=1.02, strength=0.24)
    frame(L(6) + 0.35, *boxF, rot=0.08, strength=0.24)
    frame(E(6) + 0.05, *boxF, rot=0.05, k=1.015, strength=0.24)
    frame(L(7) + 0.35, *boxG, rot=-0.08, strength=0.24)
    frame(E(7) + 0.1, *boxG, rot=-0.04, k=1.015, strength=0.24)
    frame(t8_closed + 0.1, *boxG, rot=0.0, k=1.02, strength=0.24)
    frame(E(8) + 0.05, *boxG, rot=0.02, k=1.025, strength=0.24)
    frame(L(9) + 0.35, *boxH, rot=0.08, strength=0.24)
    frame(E(9) + 0.25, *boxH, rot=0.05, k=1.015, strength=0.24)
    frame(L(10) + 0.5, *boxI, rot=-0.08, strength=0.24)
    frame(t10_ninety + 0.25, *boxI, rot=-0.05, k=1.015, strength=0.24)
    frame(max(t10_ninety + 0.9, E(10) - 0.25), *boxI, rot=-0.03, k=1.025, strength=0.24)
    frame(L(11) + 0.15, *boxWall, rot=0.0, strength=0.08, radius=1.2 * FH / 0.2)
    frame(L(11) + 0.45, *boxWall, rot=0.0, k=1.03, strength=0.08, radius=1.2 * FH / 0.2)
    frame(t11_sell + 0.3, *boxA, rot=0.06, k=1.02, strength=0.24, light=(C0, R0 - 1000))
    frame(E(11) + 0.05, *boxA, rot=0.04, k=1.04, strength=0.24, light=(C0, R0 - 1000))
    frame(t12_eight + 0.15, *boxB, rot=0.0, strength=0.24, light=(C0, R1 + 1300))
    frame(max(t12_eight + 0.9, hold0 - 0.95), *boxB, rot=0.02, k=1.02, strength=0.24, light=(C0, R1 + 1300))
    t_A = hold0 - 0.06
    frame(t_A, *boxA, rot=-0.12, strength=0.22)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_A < hold[0] - 0.05 and t12_eight + 0.6 < t_A, ("no room for the loop", t12_eight, t_A, hold[0])
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3], k0[4] + w0[2] - w1[2]))
    f0 = [x for x in film.focus_keys if x[0] == 0.0][0]
    film.focus(dur - 0.6, *f0[1:])
    film.focus(dur, *f0[1:])
    film._cam = None
    for th_ in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th_)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th_, c0_, c1_)
    assert t_q_back + 0.24 + 0.35 + 0.2 < hold0, ("the question is not back before the loop", t_q_back, hold0)

    add(Band(0.655, False))
    add(Band(0.061, True, soft=0.014))
    add(Disclaimer([F.DISCLAIMER_TXT]))

    film.cue("boom", t1_two + 0.02, 0.10)
    film.cue("shimmer", t7_name - 0.05, 0.12)
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.4, 0.55 * x["gain"]), 2)
        for s in starts:                                  # keep the whoosh off the first word of a line
            if t_w + 0.15 <= s <= t_w + 0.55:
                t_w, g_w = max(0.0, s - 0.5), min(g_w, 0.3)
            elif t_w - 0.4 <= s < t_w + 0.15:
                g_w = min(g_w, 0.18)
        film.cue("whoosh", t_w, g_w)
    film._z0 = z0
    film._hits = dict(t0=0.0, l1=E(1) - 0.2, l2=t2_eight + 0.5, l3=t3_fast + 0.4, l4=E(4) - 0.1, l5=t5_two + 0.5,
                      l6=t6_taxes + 0.4, l7=t7_didnt + 0.4, l8=t8_opened + 0.5, l9=E(9) - 0.1, l10=t10_ninety + 0.5,
                      l11=E(11) - 0.1, l12=t12_eight + 0.5, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(A=boxA, B=boxB, C=boxC, D=boxD, E=boxE, F=boxF, G=boxG, H=boxH, I=boxI, WALL=boxWall)
    return film
