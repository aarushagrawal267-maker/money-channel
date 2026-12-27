"""164: 4% OF STOCKS MADE ALL THE STOCK MARKET'S NET GAIN. WHY?  Vertical Short (1080x1920) on this film's own world,
THE SLUICE AT FIRST LIGHT: a prospector's riverbed seen from above at dawn. Wet slate-blue river gravel under a thin
film of moving water (caustic shimmer), weathered silver-pine planks laid on the stones with sign-painted cream
letters and gold-leaf figures (a figure is painted whole on its spoken word: a sign-writer's chalk guide lines before
it, never a rolling number), steel gold pans holding wet pebbles and the odd gold nugget, timber gauge boards, and one
long timber sluice box holding 25,332 pebbles: one per company, in the order of Bessembinder's data file (best first).
Its first 13 riffle rows (84 x 13 = 1,092 = 4%) turn to gold nuggets; the 14,663 that did worse than T-bills sink
dark; the other 96% settle to one flat grey.

  TRUE SCALE  the sluice: 25,332 pebbles at one size; the 4% is a thin gold band at the head of a long column.
              The hook pan holds 25 pebbles with one nugget (1 in 25 = 4%).
  FIGURES     every figure comes from facts.py and lands whole on its word.
  Layout (x right, y down, world px):
      A1 HOOK     plank 4% / question, the hook pan (x 0, y -3700..330)                          1-3, 13 (loop)
      A2 STUDY    name plank, lifeline plank 1926-2016 (x 0, y 2000..5050)                       4
      A3 SLUICE   the sluice (x -1640..-548), right-column planks in two slots (x 700)           5-8, 11
      B1 WHY      loser board (-100% floor), winner board (no ceiling) (x BX)                     9-10
      B2 PICK     PICK 5 AT RANDOM, a pan of five grey pebbles, 80% (x BX, y 2000..5500)          12
      B3 LESSON   OWN THE MANY ..., a pan of 25 with one nugget (x BX, y -3700..)                 13
Camera: A1 (frame 0) -> down A2, A3 -> right to B1 (riding the nugget up) -> back left to the sluice head (11) ->
up-right to B2 -> up to B3 -> left to the frame-0 key; the last 0.6 s hold it frame by frame (handheld wobble
cancelled), so the last frame is the first. The water shimmer has a whole number of cycles over the film.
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
from kit import Timing                                                           # noqa: E402
from engine import (SAMPLING, Film, Item, ease_in_out, ease_out_back, ease_out_cubic, paint, ramp)  # noqa: E402

# ------------------------------------------------------------------ the look
BG = (20, 24, 30)
DIM = (5, 9, 15)                  # the spotlight dims towards blue-black (dawn shade)
CREAM = (240, 232, 212)           # sign paint
CREAM_LO = (206, 198, 178)
GOLD_HI = (255, 238, 170)
GOLD = (240, 192, 74)
GOLD_LO = (176, 120, 30)
RUST = (214, 98, 64)              # losses
STEEL = (150, 160, 170)
STEEL_LO = (70, 78, 88)
SHADOW = (4, 8, 14)
TIMBER_TINT = (170, 160, 146)     # multiplies the silver-pine texture (wet: darker)

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.085, 0.635
LEFT_F, RIGHT_F = 0.068, 0.865
SX, SY = 50.0, 80.0               # dawn light from the upper left: shadows fall down-right

LOOP = None
DUR = 45.0

# ------------------------------------------------------------------ font metrics without a renderer
_TF = {}


def tf(font):
    if font not in _TF:
        _TF[font] = skia.Typeface.MakeFromFile(str(HERE / "fonts" / f"{font}.ttf"))
    return _TF[font]


def mw(text, size, font, track=0.0):
    f = skia.Font(tf(font), size)
    return sum(f.getWidths(f.textToGlyphs(text))) + track * size * max(0, len(text) - 1)


_CAP = {}


def mcap(font, size):
    if font not in _CAP:
        f = skia.Font(tf(font), 1000)
        _CAP[font] = -f.getPath(f.textToGlyphs("H")[0]).computeTightBounds().top() / 1000
    return _CAP[font] * size


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="left"):
    total = mw(text, size, font, track)
    x0 = x - total / 2 if align == "center" else x - total if align == "right" else x
    f = res.font(font, size)
    if track == 0.0:
        c.drawString(text, x0, y, f, p)
    else:
        widths = f.getWidths(f.textToGlyphs(text))
        cx_ = x0
        for i, ch in enumerate(text):
            c.drawString(ch, cx_, y, f, p)
            cx_ += widths[i] + track * size
    return total


def fit(text, width, font, track=0.0, cap=None):
    s = width / max(1e-6, mw(text, 1000, font, track)) * 1000
    return min(s, cap) if cap else s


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
    side = int(min(full, max(64, full * res.scale / 0.28)))
    return load_img(res, f"{name}_{side}", res.prep / f"{name}.png", side)


def tile_rect(c, img, rect, tw_, p=None, ox=0.0, oy=0.0, pad=0.5):
    """Cover rect with copies of img, each tw_ world px wide (drawImageRect tiles, never an image shader)."""
    th_ = tw_ * img.height() / img.width()
    if p is None:
        p = skia.Paint()
    p.setAntiAlias(False)
    x0 = math.floor((rect.left() - ox) / tw_) * tw_ + ox
    y0 = math.floor((rect.top() - oy) / th_) * th_ + oy
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw_ + pad, th_ + pad), SAMPLING, p)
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


def mult():
    p = skia.Paint(AntiAlias=True)
    p.setBlendMode(skia.BlendMode.kMultiply)
    return p


def shade(rgb, k):
    return tuple(max(0, min(255, int(v * k))) for v in rgb)


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def bump(t, t0, rise=0.06, decay=0.5):
    if t < t0:
        return 0.0
    if t < t0 + rise:
        return (t - t0) / rise
    return max(0.0, 1 - (t - t0 - rise) / decay)


def keyed(keys, t, ease=True):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t < t1:
            if t1 - t0 <= 1e-6:
                return v1
            u = (t - t0) / (t1 - t0)
            return v0 + (v1 - v0) * (ease_in_out(u) if ease else u)
    return keys[-1][1]


def soft_shadow(c, res, r, a, rgb=SHADOW, grow=0.12):
    """A soft rounded-rect shadow under rect r (rshadow sprite, tinted)."""
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kSrcIn))
    g = max(r.width(), r.height()) * grow
    c.drawImageRect(tex(res, "rshadow", 256), r.makeOutset(g * 0.6, g), SAMPLING, p)


def round_shadow(c, res, x, y, rx, ry, a, rgb=SHADOW):
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(max(0.0, min(1.0, a)))
    p.setColorFilter(skia.ColorFilters.Blend(col(rgb), skia.BlendMode.kSrcIn))
    c.drawImageRect(tex(res, "shadow", 128), skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), SAMPLING, p)


def gold_paint(y_top, y_bot, a=1.0):
    p = lin(0, y_top, 0, y_bot, [GOLD_HI, GOLD, GOLD_LO, (236, 186, 84)], [0.0, 0.42, 0.78, 1.0])
    p.setAlphaf(max(0.0, min(1.0, a)))
    return p


class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) fades it out from t_leave and back in from t_back."""
    away = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.3)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.3) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.3)
        return k

    def visible(self, t):
        return t >= self.t_in - 0.01 and (self.t_out is None or t < self.t_out + 0.35)

    def appear(self, t, dur=0.22):
        return 1.0 if self.t_in <= -1.0 else ramp(t, self.t_in, dur)


# ------------------------------------------------------------------ the riverbed
def bed_base(c, res, v, t):
    c.drawRect(v, paint(BG, 1.0))
    tile_rect(c, tex(res, "gravel", 1024), v, BOARD.GRAVEL_W, pad=2.5 / max(1e-6, res.screen_scale))


class Riverbed(Item):
    """The board: wet river gravel, edge to edge, with a faint caustic shimmer drifting over it (2 whole cycles of
    the tile over the film, so it loops)."""
    z = -100

    def __init__(self):
        super().__init__(-5.0, None, None, False)

    def draw(self, c, res, t):
        v = res.view
        bed_base(c, res, v, t)
        u = (t / DUR) % 1.0
        img = tex(res, "caustic", 512)
        p = skia.Paint()
        p.setBlendMode(skia.BlendMode.kPlus)
        p.setAlphaf(0.10)
        p.setColorFilter(skia.ColorFilters.Blend(col((150, 190, 210)), skia.BlendMode.kModulate))
        tile_rect(c, img, v, BOARD.CAUSTIC_W, p, ox=2 * BOARD.CAUSTIC_W * u, oy=1 * BOARD.CAUSTIC_W * u, pad=2.0)
        p2 = skia.Paint()
        p2.setBlendMode(skia.BlendMode.kPlus)
        p2.setAlphaf(0.06)
        p2.setColorFilter(skia.ColorFilters.Blend(col((150, 190, 210)), skia.BlendMode.kModulate))
        tile_rect(c, img, v, BOARD.CAUSTIC_W * 1.37, p2, ox=-3 * BOARD.CAUSTIC_W * 1.37 * u, oy=0.0, pad=2.0)


# ------------------------------------------------------------------ painted planks
def draw_timber(c, res, r, seed, k=1.0, vertical=False):
    p = skia.Paint()
    p.setColorFilter(skia.ColorFilters.Blend(col(shade(TIMBER_TINT, k)), skia.BlendMode.kModulate))
    c.save()
    c.clipRect(r)
    if vertical:
        cx, cy = r.centerX(), r.centerY()
        c.translate(cx, cy); c.rotate(90); c.translate(-cx, -cy)
        rr = skia.Rect.MakeXYWH(cx - r.height() / 2, cy - r.width() / 2, r.height(), r.width())
        tile_rect(c, tex(res, "timber", 1024), rr, BOARD.TIMBER_W, p, ox=seed * 317.0, oy=seed * 191.0, pad=2.0)
    else:
        tile_rect(c, tex(res, "timber", 1024), r, BOARD.TIMBER_W, p, ox=seed * 317.0, oy=seed * 191.0, pad=2.0)
    c.restore()


def draw_nail(c, x, y, r=20.0, a=1.0):
    c.drawCircle(x + 4, y + 6, r * 1.05, paint((0, 0, 0), 0.4 * a, blur=r * 0.4))
    c.drawCircle(x, y, r, rad(x - r * 0.35, y - r * 0.35, r * 1.4, [(170, 170, 166), (92, 88, 84), (40, 36, 34)]))


def paint_row(c, res, row, x, y, a, t, glints=()):
    """One painted line of type. kind: paint (cream), gold (leaf), rust, dim."""
    text, size, font = row["text"], row["size"], row.get("font", "lab")
    track = row.get("track", 0.02)
    align = row.get("align", "center")
    if row.get("max_w"):
        size = min(size, fit(text, row["max_w"], font, track))
    kind = row.get("kind", "paint")
    tl = row.get("t")
    w = mw(text, size, font, track)
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    capH = mcap(font, size)
    if tl is not None and t < tl:
        if row.get("ph"):                                   # sign-writer's chalk guide lines: where the figure goes
            gp = paint((236, 232, 222), 0.30 * a, stroke=max(3.0, size * 0.012))
            for yy in (y, y - capH):
                c.drawLine(x0 - size * 0.08, yy, x0 + w + size * 0.08, yy, gp)
            c.drawLine(x0 - size * 0.04, y + size * 0.06, x0 - size * 0.04, y - capH - size * 0.06, gp)
            c.drawLine(x0 + w + size * 0.04, y + size * 0.06, x0 + w + size * 0.04, y - capH - size * 0.06, gp)
        return
    u = 1.0 if tl is None else ease_out_cubic(ramp(t, tl, 0.14))
    if row.get("t_off") is not None:
        u *= 1 - ramp(t, row["t_off"], 0.3)
    aa = a * u
    if aa <= 0.01:
        return
    s = size * (1 + 0.06 * (1 - u))
    yy = y + (s - size) * 0.2
    sh = paint((0, 0, 0), 0.45 * aa, blur=max(2.0, s * 0.018))
    dtext(c, res, text, x + s * 0.018, yy + s * 0.03, s, font, sh, track, align)
    if kind == "gold":
        gpo = paint((60, 36, 8), 0.85 * aa, stroke=max(3.0, s * 0.028))
        dtext(c, res, text, x, yy, s, font, gpo, track, align)
        dtext(c, res, text, x, yy, s, font, gold_paint(yy - capH, yy, aa), track, align)
        for tg in list(glints) + ([tl + 0.02] if tl is not None else []):
            g = ramp(t, tg, 0.55)
            if 0.0 < g < 1.0:
                bx = x0 - 0.3 * w + g * 1.6 * w
                band = max(w * 0.12, s * 0.35)
                gp = lin(bx - band, yy - capH, bx + band, yy, [(255, 255, 240, 0), (255, 252, 230, 230), (255, 255, 240, 0)])
                gp.setAlphaf(aa)
                gp.setBlendMode(skia.BlendMode.kPlus)
                dtext(c, res, text, x, yy, s, font, gp, track, align)
    else:
        rgb = {"paint": CREAM, "rust": RUST, "dim": CREAM_LO}.get(kind, CREAM)
        dtext(c, res, text, x, yy, s, font, paint(rgb, 0.96 * aa), track, align)


class Plank(It):
    """A weathered sign board laid on the gravel: silver pine, joined boards, four nails, painted rows.
    (x, y) = top centre. rows: dict(text, dy (baseline from the top), size, font, kind, t (lands), ph, max_w, dx, align)."""
    z = 40

    def __init__(self, x, y, w, h, rows=(), t_in=-5.0, rot=0.0, seed=1, away=None, t_out=None, board=380.0,
                 vertical=False, sound=True, glints=(), k=1.0):
        super().__init__(t_in, t_out, None, sound)
        self.x, self.y, self.w, self.h, self.rows, self.rot = x, y, w, h, list(rows), rot
        self.seed, self.away, self.board, self.vertical, self.glints, self.k = seed, away, board, vertical, glints, k

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - 300, self.w + 600, self.h + 600)

    def cues(self):
        return [("pop", self.t_in, 0.25, {})] if self.t_in > 0 else []

    def row_y(self, i):
        return self.y + self.rows[i]["dy"]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        e = 1.0 if self.t_in <= -1.0 else ease_out_cubic(ramp(t, self.t_in, 0.3))
        dy = -70.0 * (1 - e)
        w, h = self.w, self.h
        c.save()
        c.translate(self.x, self.y + h / 2 + dy)
        c.rotate(self.rot)
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        soft_shadow(c, res, r.makeOffset(SX, SY), 0.85 * a)
        c.saveLayer(r.makeOutset(4, 4), alpha_layer(a))
        draw_timber(c, res, r, self.seed, self.k, self.vertical)
        # joined boards: seams every ~board px (along the long side)
        if not self.vertical:
            n = max(1, int(round(h / self.board)))
            for i in range(1, n):
                yy = -h / 2 + h * i / n
                c.drawLine(-w / 2, yy, w / 2, yy, paint((14, 12, 10), 0.75, stroke=9.0))
                c.drawLine(-w / 2, yy + 8, w / 2, yy + 8, paint((210, 200, 186), 0.12, stroke=4.0))
        else:
            n = max(1, int(round(w / self.board)))
            for i in range(1, n):
                xx = -w / 2 + w * i / n
                c.drawLine(xx, -h / 2, xx, h / 2, paint((14, 12, 10), 0.75, stroke=9.0))
        # wet edges and bevel
        ed = min(w, h) * 0.16
        for (x0, y0, x1, y1, rr) in ((-w / 2, 0, -w / 2 + ed, 0, None), (w / 2, 0, w / 2 - ed, 0, None),
                                     (0, -h / 2, 0, -h / 2 + ed, None), (0, h / 2, 0, h / 2 - ed, None)):
            c.drawRect(r, lin(x0, y0, x1, y1, [(10, 12, 16, 120), (10, 12, 16, 0)]))
        c.drawRect(r, paint((0, 0, 0), 0.65, stroke=10.0))
        c.drawLine(-w / 2 + 8, -h / 2 + 10, w / 2 - 8, -h / 2 + 10, paint((235, 228, 214), 0.16, stroke=6.0))
        nx, ny = w / 2 - 70, h / 2 - 70
        for sx_, sy_ in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            draw_nail(c, sx_ * nx, sy_ * ny)
        for row in self.rows:
            x = row.get("dx", 0.0)
            if row.get("align") == "left":
                x = -w / 2 + row.get("dx", 140.0)
            elif row.get("align") == "right":
                x = w / 2 - row.get("dx", 140.0)
            paint_row(c, res, row, x, -h / 2 + row["dy"], 1.0, t, self.glints if row.get("kind") == "gold" else ())
        c.restore()
        c.restore()


def moved(path, dx, dy):
    q = skia.Path(path)
    q.offset(dx, dy)
    return q


def alpha_layer(a):
    p = skia.Paint()
    p.setAlphaf(max(0.0, min(1.0, a)))
    return p


# ------------------------------------------------------------------ pebbles, nuggets, pans
def blob_path(x, y, r, seed, n=9, jag=0.16, ex=1.0):
    rng = np.random.default_rng(abs(int(seed)))
    pts = []
    rot = rng.uniform(0, 2 * math.pi)
    for i in range(n):
        a = rot + 2 * math.pi * i / n
        rr = r * (1 + rng.uniform(-jag, jag))
        pts.append((x + rr * math.cos(a) * ex, y + rr * math.sin(a) / ex))
    p = skia.Path()
    mx = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
    p.moveTo(*mx[-1])
    for i in range(n):
        p.quadTo(pts[i][0], pts[i][1], mx[i][0], mx[i][1])
    p.close()
    return p


ROCK_RGB = [(104, 114, 124), (84, 92, 102), (126, 132, 136), (138, 120, 98), (96, 104, 98), (150, 144, 134),
            (112, 100, 86), (90, 96, 108)]


def draw_pebble(c, res, x, y, r, kind, seed, a=1.0, glint=0.0, wet=True):
    seed = abs(int(seed))
    rng = np.random.default_rng(seed)
    if kind == "gold":
        path = blob_path(x, y, r, seed, n=8, jag=0.24, ex=rng.uniform(0.85, 1.15))
        c.drawPath(moved(path, r * 0.15, r * 0.22), paint(SHADOW, 0.6 * a, blur=r * 0.25))
        pg = rad(x - r * 0.35, y - r * 0.4, r * 1.5, [(255, 246, 196), GOLD, GOLD_LO, (110, 70, 14)], [0.0, 0.35, 0.75, 1.0])
        pg.setAlphaf(a)
        c.drawPath(path, pg)
        for j in range(3):
            hx, hy = x + rng.uniform(-0.45, 0.2) * r, y + rng.uniform(-0.5, 0.1) * r
            c.drawCircle(hx, hy, r * rng.uniform(0.07, 0.14), paint((255, 255, 236), 0.85 * a, blur=r * 0.04))
        if glint > 0.01:
            s = r * (1.2 + 1.6 * glint)
            gp = paint((255, 250, 220), glint * a, stroke=max(2.0, r * 0.06))
            c.drawLine(x - s, y - r * 0.25, x + s, y - r * 0.25, gp)
            c.drawLine(x, y - r * 0.25 - s, x, y - r * 0.25 + s, gp)
            c.drawCircle(x, y - r * 0.25, r * 0.5, paint((255, 240, 180), 0.6 * glint * a, blur=r * 0.5))
        return
    base = ROCK_RGB[int(rng.integers(0, len(ROCK_RGB)))]
    path = blob_path(x, y, r, seed, n=10, jag=0.08, ex=rng.uniform(0.8, 1.2))
    c.drawPath(moved(path, r * 0.14, r * 0.2), paint(SHADOW, 0.55 * a, blur=r * 0.22))
    pg = rad(x - r * 0.3, y - r * 0.35, r * 1.45, [shade(base, 1.35), base, shade(base, 0.55)], [0.0, 0.5, 1.0])
    pg.setAlphaf(a)
    c.drawPath(path, pg)
    if wet:
        c.drawOval(skia.Rect.MakeXYWH(x - r * 0.55, y - r * 0.62, r * 0.5, r * 0.26), paint((240, 248, 255), 0.5 * a, blur=r * 0.08))


def pan_layout(n, r_in, pr, seed, gold=()):
    """n pebble spots inside a pan (no overlap), as (dx, dy, r, kind)."""
    rng = np.random.default_rng(seed)
    out = []
    tries = 0
    while len(out) < n and tries < 20000:
        tries += 1
        rr = pr * rng.uniform(0.82, 1.12)
        a = rng.uniform(0, 2 * math.pi)
        d = math.sqrt(rng.uniform(0, 1)) * (r_in - rr * 1.1)
        x, y = d * math.cos(a), d * math.sin(a)
        if all(math.hypot(x - q[0], y - q[1]) > (rr + q[2]) * 1.05 for q in out):
            out.append((x, y, rr, "rock"))
    assert len(out) == n, ("pan too small", n, len(out))
    for i in gold:
        x, y, rr, _ = out[i]
        out[i] = (x, y, rr * 1.05, "gold")
    return out


class Pan(It):
    """A steel gold pan on the gravel: rim, sloped side with riffle rings, a thin film of water, pebbles.
    stones: list of (dx, dy, r, kind, t_in)."""
    z = 30

    def __init__(self, x, y, r, stones, t_in=-5.0, glints=(), seed=5, away=None, sound=True):
        super().__init__(t_in, None, None, sound)
        self.x, self.y, self.r, self.stones, self.glints, self.seed, self.away = x, y, r, stones, glints, seed, away

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r - 300, self.y - self.r - 300, 2 * self.r + 600, 2 * self.r + 600)

    def cues(self):
        out = [("pop", self.t_in, 0.2, {})] if self.t_in > 0 else []
        out += [("drop", s[4], 0.3, {}) for s in self.stones if s[4] > 0]
        out += [("shimmer", g, 0.35, {}) for g in self.glints if g > 0]
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        x, y, r = self.x, self.y, self.r
        round_shadow(c, res, x + SX * 1.4, y + SY * 1.4, r * 1.25, r * 1.2, 0.9 * a)
        c.drawCircle(x, y, r, rad(x - r * 0.3, y - r * 0.35, r * 1.35, [(196, 204, 210), STEEL, STEEL_LO, (34, 38, 44)],
                                  [0.0, 0.45, 0.85, 1.0]))
        c.drawCircle(x, y, r, paint((20, 22, 26), 0.8 * a, stroke=14.0))
        c.drawCircle(x, y, r * 0.965, paint((230, 236, 240), 0.35 * a, stroke=8.0))
        ri = r * 0.80
        c.drawCircle(x, y, ri, rad(x + r * 0.15, y + r * 0.2, ri * 1.2, [(64, 72, 80), (44, 50, 58), (88, 96, 104)],
                                   [0.0, 0.7, 1.0]))
        for k in range(4):                                   # riffle rings in the sloped side
            rr = ri + (r * 0.95 - ri) * (k + 0.5) / 4
            c.drawCircle(x, y, rr, paint((24, 26, 30), 0.35 * a, stroke=5.0))
            c.drawCircle(x - 3, y - 4, rr, paint((220, 226, 232), 0.10 * a, stroke=3.0))
        for (dx, dy, pr, kind, ti) in sorted(self.stones, key=lambda s: s[1]):
            u = 1.0 if ti <= -1.0 else ramp(t, ti, 0.22)
            if u <= 0.0:
                continue
            fall = (1 - ease_out_cubic(u))
            sc = 1 + 0.5 * fall
            g = max([bump(t, gt, 0.08, 0.8) for gt in self.glints] + [0.0]) if kind == "gold" else 0.0
            draw_pebble(c, res, x + dx, y + dy - 160 * fall, pr * sc, kind, abs(self.seed * 100 + int(dx * 7 + dy * 13)),
                        a * min(1.0, u * 2), glint=g)
            if 0 < ti and ti <= t < ti + 0.7:                  # a ring in the film of water
                v = (t - ti) / 0.7
                c.drawCircle(x + dx, y + dy, pr * (1.1 + 1.6 * v), paint((210, 230, 240), 0.35 * (1 - v) * a, stroke=6.0))
        c.drawOval(skia.Rect.MakeXYWH(x - ri * 0.75, y - ri * 0.8, ri * 0.9, ri * 0.45),
                   paint((235, 245, 255), 0.08 * a, blur=ri * 0.08))


# ------------------------------------------------------------------ the sluice
class Sluice(It):
    """The long timber sluice box: 25,332 pebbles (sl0..sl3 from make_board), riffle bars every 13 rows (one riffle
    section = 1,092 pebbles = 4.3%), timber walls with iron straps, a head box where the water comes in.
    (x0, y0) = the inner top-left corner; cell = world px per pebble."""
    z = 20

    def __init__(self, x0, y0, cell, fill, dark, gold, flat, flare, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.x0, self.y0, self.cell = x0, y0, cell
        self.W, self.H = BOARD.SCOLS * cell, BOARD.SROWS * cell
        self.fill, self.dark, self.gold, self.flat, self.flare = fill, dark, gold, flat, flare
        self.wall = 70.0

    def cell_xy(self, k):
        r_, c_ = divmod(k, BOARD.SCOLS)
        return self.x0 + (c_ + 0.5) * self.cell, self.y0 + (r_ + 0.5) * self.cell

    def row_y(self, r_):
        return self.y0 + r_ * self.cell

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y0 - 600, self.x0 + self.W + 400, self.y0 + self.H + 400)

    def cues(self):
        out = [("slide", self.fill[0], 0.35, {}), ("shimmer", self.gold[0], 0.5, {})]
        out += [("drop", self.fill[0] + 0.15 * i, 0.12, {}) for i in range(6)]
        return out

    def draw(self, c, res, t):
        x0, y0, W, H, wl = self.x0, self.y0, self.W, self.H, self.wall
        outer = skia.Rect.MakeLTRB(x0 - wl, y0 - 330, x0 + W + wl, y0 + H + wl)
        soft_shadow(c, res, outer.makeOffset(SX * 1.2, SY * 1.2), 0.95)
        inner = skia.Rect.MakeLTRB(x0, y0, x0 + W, y0 + H)
        # the floor: dark wet boards under running water (blue-grey, so it never reads as the sunk 58%)
        draw_timber(c, res, inner, 9, 0.42, vertical=True)
        c.drawRect(inner, paint((40, 62, 84), 0.55))
        # the fill
        side = 3624
        f0, f1 = self.fill
        if t >= f0:
            yf = y0 + H * ease_in_out(ramp(t, f0, f1 - f0))
            img0 = load_img(res, f"sl0_{int(min(side, max(64, side * res.scale / 0.28)))}", res.prep / "sl0.png",
                            int(min(side, max(64, side * res.scale / 0.28))))
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0, x0 + W, yf))
            c.drawImageRect(img0, inner, SAMPLING, None)
            c.restore()
            if yf < y0 + H:                                  # the pouring front
                c.drawRect(skia.Rect.MakeLTRB(x0, yf - 40, x0 + W, yf + 10), lin(0, yf - 40, 0, yf + 10,
                                                                                    [(200, 220, 235, 0), (220, 235, 245, 110)]))
        d0, d1 = self.dark
        if t >= d0:
            u = ease_in_out(ramp(t, d0, d1 - d0))
            yd = y0 + H * (1 - u)
            sd = int(min(side, max(64, side * res.scale / 0.28)))
            img = load_img(res, f"sl1_{sd}", res.prep / "sl1.png", sd)
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, yd, x0 + W, y0 + H))
            c.drawImageRect(img, inner, SAMPLING, None)
            c.restore()
        g0, g1 = self.gold
        if t >= g0:
            sd = int(min(side, max(64, side * res.scale / 0.28)))
            img = load_img(res, f"sl2_{sd}", res.prep / "sl2.png", sd)
            u = ease_in_out(ramp(t, g0, g1 - g0))
            top = skia.Rect.MakeLTRB(x0, y0, x0 + W * u, y0 + BOARD.TOP_ROWS * self.cell)
            c.save(); c.clipRect(top)
            c.drawImageRect(img, inner, SAMPLING, None)
            c.restore()
        fl0, fl1 = self.flat
        if t >= fl0:
            sd = int(min(side, max(64, side * res.scale / 0.28)))
            img = load_img(res, f"sl3_{sd}", res.prep / "sl3.png", sd)
            p = skia.Paint()
            p.setAlphaf(ease_in_out(ramp(t, fl0, fl1 - fl0)))
            c.drawImageRect(img, inner, SAMPLING, p)
        # gold glints in the top rows
        if t >= g0 + 0.2:
            rng = np.random.default_rng(int(t * 30) // 3)
            for j in range(10):
                k = int(rng.integers(0, F.TOP_N))
                gx, gy = self.cell_xy(k)
                g = 0.5 + 0.5 * math.sin(t * 9 + j)
                s = self.cell * (0.8 + 1.4 * g)
                gp = paint((255, 250, 225), 0.55 * g, stroke=2.2)
                c.drawLine(gx - s, gy, gx + s, gy, gp)
                c.drawLine(gx, gy - s, gx, gy + s, gp)
        # riffle bars: every 13 rows (1,092 pebbles a section)
        for rr in range(BOARD.TOP_ROWS, BOARD.SROWS, BOARD.TOP_ROWS):
            yy = y0 + rr * self.cell
            c.drawLine(x0, yy, x0 + W, yy, paint((12, 12, 14), 0.85, stroke=5.0))
            c.drawLine(x0, yy - 3, x0 + W, yy - 3, paint((176, 180, 184), 0.30, stroke=2.0))
        # water streaks flowing down
        for j in range(7):
            ph = ((t * 0.35 + j * 0.37) % 1.0)
            yy = y0 + H * ph
            xx = x0 + W * ((j * 0.61 + 0.13) % 1.0)
            c.drawLine(xx, yy - 260, xx + 6, yy, lin(xx, yy - 260, xx, yy, [(220, 235, 250, 0), (225, 240, 250, 50)]))
        # walls, head box, end board
        lw = skia.Rect.MakeLTRB(x0 - wl, y0 - 330, x0, y0 + H + wl)
        rw = skia.Rect.MakeLTRB(x0 + W, y0 - 330, x0 + W + wl, y0 + H + wl)
        for rr_, sd_ in ((lw, 31), (rw, 37)):
            draw_timber(c, res, rr_, sd_, 0.85, vertical=True)
            c.drawRect(rr_, paint((0, 0, 0), 0.7, stroke=6.0))
        head = skia.Rect.MakeLTRB(x0, y0 - 330, x0 + W, y0 - 20)
        draw_timber(c, res, head, 41, 0.7)
        c.drawRect(head, paint((0, 0, 0), 0.7, stroke=6.0))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0 - 40, x0 + W, y0), lin(0, y0 - 40, 0, y0, [(0, 0, 0, 180), (0, 0, 0, 0)]))
        end = skia.Rect.MakeLTRB(x0, y0 + H, x0 + W, y0 + H + wl)
        draw_timber(c, res, end, 43, 0.8)
        for yy in np.arange(y0 + 200, y0 + H, 900.0):           # iron straps with rivets
            for xa, xb in ((x0 - wl - 6, x0 + 4), (x0 + W - 4, x0 + W + wl + 6)):
                c.drawRect(skia.Rect.MakeLTRB(xa, yy, xb, yy + 36), paint((38, 36, 36), 0.75))
                c.drawCircle((xa + xb) / 2, yy + 18, 9, paint((150, 146, 140), 0.8))
        # the 90 that made more than half: row 0 (84) + 6 of row 1, outlined and glowing
        q0, q1 = self.flare
        if q0 <= t:
            a = ramp(t, q0, 0.2) * (1 - ramp(t, q1, 0.4))
            if a > 0.01:
                pul = 0.8 + 0.2 * math.sin((t - q0) * 9)
                cc = self.cell
                path = skia.Path()
                n1 = F.TOP90 - BOARD.SCOLS
                path.moveTo(x0, y0); path.lineTo(x0 + W, y0); path.lineTo(x0 + W, y0 + cc)
                path.lineTo(x0 + n1 * cc, y0 + cc); path.lineTo(x0 + n1 * cc, y0 + 2 * cc); path.lineTo(x0, y0 + 2 * cc)
                path.close()
                c.drawPath(path, paint((255, 250, 220), 0.75 * a * pul))
                c.drawPath(path, paint((255, 236, 150), 0.7 * a * pul, stroke=cc * 6.0, blur=cc * 4.0))
                c.drawPath(path, paint((255, 255, 240), 0.95 * a, stroke=cc * 0.35))
                for xc in (x0 + W * 0.25, x0 + W * 0.75):              # chevrons on the head box, pointing down
                    yc = y0 - 70.0 - 20.0 * math.sin((t - q0) * 7)
                    ch = skia.Path()
                    ch.moveTo(xc - 70, yc - 70); ch.lineTo(xc, yc); ch.lineTo(xc + 70, yc - 70)
                    c.drawPath(ch, paint((0, 0, 0), 0.5 * a, stroke=26.0, blur=6))
                    c.drawPath(ch, paint((255, 244, 200), 0.95 * a, stroke=22.0))


class Brace(It):
    """A painted bracket beside the sluice: a vertical line from y0 to y1 at x with end ticks towards the sluice,
    and a leader from its middle to the plank at x_to. Draws on."""
    z = 45

    def __init__(self, x, y0, y1, x_to, y_to, t_in, rgb=CREAM, away=None, t_out=None, width=16.0):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y0, self.y1, self.x_to, self.y_to, self.rgb, self.away, self.width = x, y0, y1, x_to, y_to, rgb, away, width

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.x, self.x_to) - 200, min(self.y0, self.y_to) - 200,
                                  max(self.x, self.x_to) + 200, max(self.y1, self.y_to) + 200)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.1)
        if a <= 0.01:
            return
        u = ease_in_out(ramp(t, self.t_in, 0.35))
        x, y0, y1 = self.x, self.y0, self.y1
        ym = (y0 + y1) / 2
        tick = 60.0
        p = skia.Path()
        p.moveTo(x - tick, y0); p.lineTo(x, y0); p.lineTo(x, y1); p.lineTo(x - tick, y1)
        q = skia.Path()
        yl = min(max(self.y_to, y0 + 40), y1 - 40)
        q.moveTo(x, yl); q.lineTo(self.x_to - 40, yl)
        for path, k in ((p, u), (q, ramp(t, self.t_in + 0.2, 0.25))):
            if k <= 0:
                continue
            meas = skia.PathMeasure(path, False)
            seg = skia.Path()
            meas.getSegment(0, meas.getLength() * k, seg, True)
            c.drawPath(moved(seg, 8, 12), paint((0, 0, 0), 0.5 * a, stroke=self.width, blur=4))
            c.drawPath(seg, paint(self.rgb, 0.95 * a, stroke=self.width))


class Climber(It):
    """The winner: a gold nugget climbing the gauge board from y_start to y_end (keys), leaving a gold trail."""
    z = 50

    def __init__(self, x, keys, r, t_in, seed=3):
        super().__init__(t_in, None, None, False)
        self.x, self.keys, self.r, self.seed = x, keys, r, seed

    def y(self, t):
        return keyed(self.keys, t)

    def bounds(self, res):
        ys = [k[1] for k in self.keys]
        return skia.Rect.MakeLTRB(self.x - 400, min(ys) - 400, self.x + 400, max(ys) + 400)

    def draw(self, c, res, t):
        a = self.appear(t, 0.2)
        if a <= 0.01:
            return
        y0, y = self.keys[0][1], self.y(t)
        if y < y0 - 5:
            c.drawLine(self.x, y0, self.x, y, paint(GOLD, 0.9 * a, stroke=22.0))
            c.drawLine(self.x, y0, self.x, y, paint((255, 236, 160), 0.5 * a, stroke=46.0, blur=24.0))
        mv = abs(self.y(t + 0.03) - y) > 4
        draw_pebble(c, res, self.x, y, self.r, "gold", self.seed, a, glint=0.6 if mv else 0.25)


class Faller(It):
    """The loser: a grey pebble that drops from y0 to the floor y1 at t_fall and stops dead (a small bounce)."""
    z = 50

    def __init__(self, x, y0, y1, r, t_in, t_fall, seed=4):
        super().__init__(t_in, None, None, False)
        self.x, self.y0, self.y1, self.r, self.t_fall, self.seed = x, y0, y1, r, t_fall, seed

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 400, self.y0 - 400, self.x + 400, self.y1 + 400)

    def cues(self):
        return [("impact", self.t_fall + 0.42, 0.45, {})]

    def draw(self, c, res, t):
        a = self.appear(t, 0.2)
        if a <= 0.01:
            return
        a *= self.fade(t)
        if a <= 0.01:
            return
        dt = t - self.t_fall
        if dt <= 0:
            y = self.y0
        elif dt < 0.42:
            u = dt / 0.42
            y = self.y0 + (self.y1 - self.y0) * u * u
        else:
            v = dt - 0.42
            y = self.y1 - 60 * max(0.0, math.sin(min(math.pi, v * 12))) * math.exp(-v * 8)
        if 0 < dt < 0.42:
            c.drawLine(self.x, self.y0, self.x, y - self.r, paint((200, 210, 220), 0.12 * a, stroke=self.r * 1.4, blur=20))
        if dt > 0.42 and dt < 1.0:
            v = (dt - 0.42) / 0.58
            c.drawOval(skia.Rect.MakeXYWH(self.x - self.r * (1.2 + 2 * v), self.y1 + self.r * 0.6, self.r * 2 * (1.2 + 2 * v),
                                          self.r * 0.5), paint((220, 200, 180), 0.35 * (1 - v) * a, stroke=6.0))
        draw_pebble(c, res, self.x, y, self.r, "rock", self.seed, a)


class Lifeline(It):
    """A gold line painted from x0 to x1 at y with decade ticks, drawing on from t_in to t_done."""
    z = 45

    def __init__(self, x0, x1, y, t_in, t_done, ticks=10, away=None):
        super().__init__(t_in, None, None, False)
        self.x0, self.x1, self.y, self.t_done, self.ticks, self.away = x0, x1, y, t_done, ticks, away

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 200, self.x1 + 200, self.y + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.25, {"dur": max(0.6, self.t_done - self.t_in)})]

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ease_in_out(ramp(t, self.t_in, self.t_done - self.t_in))
        x0, x1, y = self.x0, self.x1, self.y
        c.drawLine(x0, y, x1, y, paint(CREAM_LO, 0.30 * a, stroke=10.0))
        for i in range(self.ticks):
            xx = x0 + (x1 - x0) * i / (self.ticks - 1)
            lit = u >= i / (self.ticks - 1) - 1e-6 and u > 0
            c.drawLine(xx, y - 50, xx, y + 50, paint(GOLD if lit else CREAM_LO, (0.95 if lit else 0.35) * a, stroke=10.0))
        if u > 0:
            xe = x0 + (x1 - x0) * u
            c.drawLine(x0 + 8, y + 10, xe + 8, y + 10, paint((0, 0, 0), 0.45 * a, stroke=22.0, blur=4))
            c.drawLine(x0, y, xe, y, paint(GOLD, 0.95 * a, stroke=22.0))
            c.drawCircle(xe, y, 34, paint((255, 236, 160), 0.95 * a))


class Tick(It):
    """A painted gauge mark: a short line across the board at y (dim, then gold once t_lit has passed)."""
    z = 46

    def __init__(self, x0, x1, y, t_lit, away=None):
        super().__init__(-5.0, None, None, False)
        self.x0, self.x1, self.y, self.t_lit, self.away = x0, x1, y, t_lit, away

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - 100, self.x1 + 100, self.y + 100)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        k = ramp(t, self.t_lit, 0.15) if self.t_lit is not None else 0.0
        rgb = mix(CREAM_LO, GOLD, k)
        c.drawLine(self.x0 + 6, self.y + 9, self.x1 + 6, self.y + 9, paint((0, 0, 0), 0.4 * a, stroke=14.0, blur=3))
        c.drawLine(self.x0, self.y, self.x1, self.y, paint(rgb, (0.55 + 0.4 * k) * a, stroke=14.0))


# ------------------------------------------------------------------ the frame's own bands
class Band(Item):
    """Bottom: from y down, the riverbed in deep shade (opaque: nothing behind the captions). Top: a soft shade
    (the player's icons)."""
    z = 95

    def __init__(self, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.soft = y, top, soft

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        if self.top:
            y0, y1 = Hh * (self.y + self.soft / 2), Hh * (self.y - self.soft / 2)
            r = skia.Rect.MakeLTRB(0, 0, W, y0)
        else:
            y0, y1 = Hh * (self.y - self.soft / 2), Hh * (self.y + self.soft / 2)
            r = skia.Rect.MakeLTRB(0, y0, W, Hh)
        c.saveLayer(r, None)
        if not self.top:
            c.drawRect(r, paint(BG, 1.0))
            c.save(); c.clipRect(r); c.setMatrix(m)
            bed_base(c, res, res.view, t)
            c.restore()
            c.drawRect(r, lin(0, y0, 0, Hh, [(4, 8, 14, 175), (4, 8, 14, 205), (2, 4, 8, 230)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, lin(0, 0, 0, y0, [(2, 4, 8, 190), (4, 8, 14, 120)]))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
    z = 97

    def __init__(self, lines, frac_y=0.688, size_frac=0.0158, gap=0.024):
        super().__init__(-5.0, None, None, False)
        self.lines, self.fy, self.fs, self.gap = lines, frac_y, size_frac, gap

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, Hh = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min([Hh * self.fs] + [fit(s, 0.78 * W, "note", 0.0) for s in self.lines])
        for i, s in enumerate(self.lines):
            x, y = 0.465 * W, Hh * (self.fy + i * self.gap)
            dtext(c, res, s, x, y, fs, "note", paint((0, 0, 0), 0.6, blur=fs * 0.25), 0.0, "center")
            dtext(c, res, s, x, y, fs, "note", paint((236, 232, 222), 0.95), 0.0, "center")
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    global LOOP, DUR
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    DUR = dur
    LOOP = math.floor(dur * 30) / 30
    BOARD.make()
    look = dict(board="charcoal.png", bg=BG, grade=(0.985, 1.0, 1.03), grain=0.02, glow=0.10, vignette=0.42,
                curve=0.12, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = []
    add = film.add
    film._frames = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.5, zmax=1.15, radius=None):
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.75 * FH / z, strength)
        return z

    def sh(b, dx=0.0, dy=0.0):
        return (b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)

    # ------------------------------------------------------------ word times
    t1_four = W(1, "Four")
    t2_share, t2_comp, t2_entire, t2_nine = W(2, "share"), W(2, "companies"), W(2, "entire"), W(2, "nineteen")
    t3_why, t3_few = W(3, "Why"), W(3, "few")
    t4_fin, t4_hen, t4_track, t4_whole = W(4, "Finance"), W(4, "Hendrik"), W(4, "tracked"), W(4, "whole")
    t5_more, t5_twenty, t5_comp = W(5, "More"), W(5, "twenty-five"), W(5, "companies")
    t6_fifty, t6_worse, t6_lives, t6_treas = W(6, "Fifty-eight"), W(6, "worse"), W(6, "lifetimes"), W(6, "Treasury")
    t7_best, t7_four, t7_created, t7_gain = W(7, "best"), W(7, "four"), W(7, "created"), W(7, "gain")
    t8_other, t8_ninety, t8_tog, t8_matched = W(8, "other"), W(8, "ninety-six"), W(8, "together"), W(8, "matched")
    t9_why, t9_stock, t9_fall, t9_hundred = W(9, "Why"), W(9, "stock"), W(9, "fall"), W(9, "hundred")
    t10_winner, t10_rise, t10_many, t10_over = W(10, "winner"), W(10, "rise"), W(10, "many"), W(10, "over")
    t11_ninety, t11_half, t11_gain = W(11, "ninety"), W(11, "half"), W(11, "gain")
    t12_pick, t12_few, t12_stocks, t12_odds, t12_miss, t12_win = W(12, "Pick"), W(12, "few"), W(12, "stocks"), \
        W(12, "odds"), W(12, "miss"), W(12, "winner")
    t13_broad, t13_div, t13_sure, t13_own = W(13, "Broad"), W(13, "diversification"), W(13, "sure"), W(13, "own")
    t13_make = W(13, "make")

    # ============================================================ the world
    board = Riverbed()
    film.items[film.items.index(film.board)] = board
    film.board = board

    BX = 5400.0                                                  # column B
    CW = 1700.0
    clusters = {}

    # ============================================================ A1 HOOK (frame 0; lines 1-3; the loop)
    HT = -3700.0
    hook = add(Plank(0.0, HT, 3300.0, 2560.0, rows=[
        dict(text=F.HOOK_BIG, dy=1180.0, size=1250.0, font="fig", kind="gold", track=0.0),
        dict(text=F.HOOK_TXT[0], dy=1560.0, size=250.0, font="lab", max_w=3000.0, track=0.04),
        dict(text=F.HOOK_TXT[1], dy=1850.0, size=250.0, font="lab", max_w=3000.0, track=0.04),
        dict(text=F.HOOK_Q, dy=2250.0, size=330.0, font="fig", kind="gold", max_w=3000.0, track=0.02),
        dict(text=F.HOOK_SRC, dy=2470.0, size=150.0, font="note", kind="dim", max_w=3000.0, track=0.02),
    ], rot=-0.5, seed=1, glints=(t1_four - 0.05, t3_why - 0.05), board=430.0))
    PANR = 640.0
    PY = HT + 2560.0 + 200.0 + PANR
    hook_stones = [s + (-5.0,) for s in pan_layout(25, PANR * 0.8, 68.0, seed=11, gold=(7,))]
    add(Pan(0.0, PY, PANR, hook_stones, glints=(t1_four + 0.05, t2_nine + 0.1, t3_few + 0.05), seed=11, sound=False))
    bA = (-CW, HT - 90.0, CW, PY + PANR + 90.0)
    clusters["A1"] = bA

    # ============================================================ A2 STUDY (line 4)
    ST = PY + PANR + 1500.0
    add(Plank(0.0, ST, 3300.0, 1480.0, rows=[
        dict(text=F.STUDY_HEAD, dy=330.0, size=230.0, font="lab", track=0.12),
        dict(text=F.STUDY_NAME, dy=790.0, size=400.0, font="fig", max_w=3000.0, track=0.0, t=t4_hen - 0.05),
        dict(text=F.STUDY_SUB, dy=1160.0, size=240.0, font="lab", kind="gold", track=0.1, max_w=3000.0),
    ], t_in=L(4) - 0.45, rot=0.4, seed=2, board=370.0))
    LT_ = ST + 1480.0 + 220.0
    add(Plank(0.0, LT_, 3300.0, 1300.0, rows=[
        dict(text=F.STUDY_LINE, dy=330.0, size=250.0, font="lab", max_w=3000.0, track=0.04),
        dict(text=F.STUDY_Y0, dy=900.0, size=260.0, font="lab", align="left", dx=170.0, kind="gold"),
        dict(text=F.STUDY_Y1, dy=900.0, size=260.0, font="lab", align="right", dx=170.0, kind="gold", t=t4_whole - 0.05),
        dict(text=F.STUDY_SRC, dy=1190.0, size=150.0, font="note", kind="dim", max_w=3000.0),
    ], t_in=L(4) - 0.3, rot=-0.3, seed=3, board=430.0))
    add(Lifeline(-1500.0, 1500.0, LT_ + 600.0, t4_track - 0.05, E(4) - 0.1))
    bS = (-CW, ST - 120.0, CW, LT_ + 1300.0 + 120.0)
    clusters["A2"] = bS

    # ============================================================ A3 SLUICE (lines 5-8, 11)
    CELL = 13.0
    S0 = LT_ + 1300.0 + 2600.0
    SW_, SH_ = BOARD.SCOLS * CELL, BOARD.SROWS * CELL
    SX0 = -1640.0
    t_fill = (t5_twenty - 0.25, t5_twenty + 0.85)
    t_dark = (t6_fifty - 0.1, t6_fifty + 0.75)
    t_gold = (t7_four - 0.06, t7_four + 0.3)
    t_flat = (t8_tog - 0.25, t8_tog + 0.45)
    t_flare = (t11_ninety - 0.05, E(11) + 0.3)
    sl = add(Sluice(SX0, S0, CELL, t_fill, t_dark, t_gold, t_flat, t_flare))
    RXC = 700.0                                                  # the right column's centre
    RW = 1950.0
    SLOT1 = S0 - 280.0
    SLOT2 = S0 + 1900.0
    # slot 1 (top): FIELD (line 5-6), then TOP (7-10), then 90 (11-)
    t_top_in = t7_four - 0.12
    add(Plank(RXC, SLOT1, RW, 1560.0, rows=[
        dict(text=F.FIELD_BIG, dy=500.0, size=470.0, font="fig", kind="gold", track=0.0, t=t5_twenty - 0.03, ph=True),
        dict(text=F.FIELD_UNIT, dy=790.0, size=260.0, font="lab", track=0.12),
        dict(text=F.FIELD_KEY[0], dy=1040.0, size=215.0, font="lab", max_w=1700.0),
        dict(text=F.FIELD_KEY[1], dy=1260.0, size=215.0, font="lab", max_w=1700.0),
        dict(text=F.FIELD_SRC, dy=1450.0, size=140.0, font="note", kind="dim", max_w=1750.0),
    ], t_in=L(5) - 0.4, rot=0.5, seed=4, away=(L(7) - 0.15, None), board=390.0))
    add(Brace(SX0 + SW_ + 110.0, S0, S0 + SH_, RXC - RW / 2, SLOT1 + 780.0, t5_twenty + 0.2, CREAM,
              away=(L(7) - 0.15, None)))
    HX = SX0 + SW_ / 2                                           # above the sluice head (lines 7 and 11)
    HPW, HPH = 1500.0, 1480.0
    HPT = S0 - 400.0 - HPH
    add(Plank(HX, HPT, HPW, HPH, rows=[
        dict(text=F.TOP_A, dy=430.0, size=330.0, font="fig", kind="gold", track=0.0, max_w=1300.0, t=t7_four - 0.03, ph=True),
        dict(text=F.TOP_B, dy=690.0, size=210.0, font="lab", track=0.04, max_w=1300.0, t=t7_four - 0.03),
        dict(text=F.TOP_C, dy=950.0, size=200.0, font="lab", kind="gold", track=0.04, max_w=1300.0, t=t7_created - 0.1),
        dict(text=F.TOP_D, dy=1160.0, size=160.0, font="lab", max_w=1300.0, t=t7_gain - 0.15),
        dict(text=F.TOP_SRC, dy=1350.0, size=120.0, font="note", kind="dim", max_w=1320.0, t=t7_gain),
    ], t_in=t_top_in, rot=-0.3, seed=5, away=(L(8) - 0.05, None), board=370.0))
    add(Plank(HX, HPT, HPW, HPH, rows=[
        dict(text=F.T90_BIG, dy=470.0, size=400.0, font="fig", kind="gold", track=0.0, t=t11_ninety - 0.03, ph=True),
        dict(text=F.T90_TXT, dy=700.0, size=210.0, font="lab", track=0.12, t=t11_ninety - 0.03),
        dict(text=F.T90_SUB[0], dy=950.0, size=210.0, font="lab", kind="gold", max_w=1300.0, t=t11_half - 0.1),
        dict(text=F.T90_SUB[1], dy=1160.0, size=190.0, font="lab", max_w=1300.0, t=t11_half - 0.1),
        dict(text=F.T90_SRC, dy=1350.0, size=120.0, font="note", kind="dim", max_w=1320.0, t=t11_half),
    ], t_in=t11_ninety - 0.3, rot=0.3, seed=6, board=370.0))
    # slot 2 (middle): 58% (line 6-7), then 96% (8-)
    t_rest_in = t8_ninety - 0.15
    t_slot2_out = L(7) - 0.15
    add(Plank(RXC, SLOT2, RW, 1500.0, rows=[
        dict(text=F.BELOW_BIG, dy=480.0, size=460.0, font="fig", kind="rust", track=0.0, t=t6_fifty - 0.03, ph=True),
        dict(text=F.BELOW_TXT[0], dy=760.0, size=250.0, font="lab", max_w=1750.0, t=t6_worse - 0.08),
        dict(text=F.BELOW_TXT[1], dy=1010.0, size=250.0, font="lab", max_w=1750.0, t=t6_worse - 0.08),
        dict(text=F.BELOW_SUB, dy=1230.0, size=200.0, font="lab", kind="dim", max_w=1750.0, t=t6_lives - 0.1),
        dict(text=F.BELOW_SRC, dy=1410.0, size=140.0, font="note", kind="dim", max_w=1750.0, t=t6_lives),
    ], t_in=t6_fifty - 0.35, rot=-0.5, seed=7, away=(t_slot2_out, None), board=375.0))
    k_neg = F.N_POSITIVE
    y_neg = sl.row_y(k_neg // BOARD.SCOLS)
    add(Brace(SX0 + SW_ + 110.0, y_neg, S0 + SH_, RXC - RW / 2, SLOT2 + 700.0, t6_fifty + 0.15, RUST,
              away=(t_slot2_out, None)))
    add(Plank(RXC, SLOT2, RW, 1350.0, rows=[
        dict(text=F.REST_BIG, dy=500.0, size=460.0, font="fig", kind="paint", track=0.0, t=t8_ninety - 0.03, ph=True),
        dict(text=F.REST_TXT[0], dy=790.0, size=260.0, font="lab", max_w=1750.0, t=t8_tog - 0.1),
        dict(text=F.REST_TXT[1], dy=1060.0, size=280.0, font="lab", kind="gold", max_w=1750.0, t=t8_matched - 0.1),
        dict(text=F.REST_SRC, dy=1260.0, size=140.0, font="note", kind="dim", max_w=1750.0, t=t8_matched),
    ], t_in=t_rest_in, rot=0.4, seed=8, away=(L(9) + 0.6, None), board=340.0))
    add(Brace(SX0 + SW_ + 110.0, S0 + BOARD.TOP_ROWS * CELL + 10.0, S0 + SH_, RXC - RW / 2, SLOT2 + 650.0,
              t8_ninety + 0.05, CREAM, away=(L(9) + 0.6, None)))
    bF = (-CW - 30.0, S0 - 420.0, CW, S0 + SH_ + 140.0)
    clusters["A3"] = bF

    # ============================================================ B1 WHY (lines 9-10)
    Z0 = S0 + 2600.0
    LBX, RBX = BX - 900.0, BX + 900.0
    BWD = 1500.0
    FLOOR = Z0 + 1650.0
    add(Plank(LBX, Z0 - 700.0, BWD, FLOOR - (Z0 - 700.0) + 820.0, rows=[
        dict(text=F.FLOOR_HEAD, dy=330.0, size=280.0, font="lab", track=0.1),
        dict(text=F.ZERO_TXT, dy=700.0 - 40.0, size=230.0, font="lab", align="right", dx=110.0, kind="dim",
             t_off=L(10) + 0.2),
        dict(text=F.FLOOR_BIG, dy=FLOOR - (Z0 - 700.0) + 450.0, size=440.0, font="fig", kind="rust", track=0.0,
             max_w=1300.0, t=t9_hundred - 0.05, ph=True),
        dict(text=F.FLOOR_TXT, dy=FLOOR - (Z0 - 700.0) + 700.0, size=215.0, font="lab", max_w=1300.0, t=t9_hundred),
    ], t_in=L(9) - 0.45, rot=-0.3, seed=12, vertical=True, board=500.0, away=(L(10) + 0.45, None)))
    add(Tick(LBX - BWD / 2 + 60, LBX + BWD / 2 - 60, Z0, None, away=(L(10) + 0.45, None)))
    add(Tick(LBX - BWD / 2 + 60, LBX + BWD / 2 - 60, FLOOR, t9_hundred - 0.05, away=(L(10) + 0.45, None)))
    PEB = 120.0
    fl = add(Faller(LBX - 260.0, Z0 - PEB - 10.0, FLOOR - PEB + 10.0, PEB, L(9) - 0.2, t9_fall - 0.35, seed=8))
    fl.away = (L(10) + 0.45, None)
    RTOP = Z0 - 4300.0
    marks = [(Z0 - 1000.0, F.SKY_MARKS[0]), (Z0 - 2000.0, F.SKY_MARKS[1]), (Z0 - 3000.0, F.SKY_MARKS[2])]
    climb = [(t10_rise - 0.15, Z0 - PEB - 10.0), (E(10) + 0.25, RTOP - 600.0)]

    def t_at(y):
        (ta, ya), (tb, yb) = climb
        lo, hi = ta, tb
        for _ in range(40):
            mid = (lo + hi) / 2
            if keyed(climb, mid) > y:
                lo = mid
            else:
                hi = mid
        return hi
    t_note = (L(10) + 0.15 + E(10)) / 2 + 0.15                  # the notes print once the camera has them in frame
    rows_r = [dict(text=F.SKY_TXT, dy=360.0, size=250.0, font="lab", kind="gold", track=0.06, max_w=1000.0, dx=150.0,
                   t=t_at(RTOP + 200.0)),
              dict(text=F.SKY_NOTE[0], dy=560.0, size=135.0, font="note", kind="dim", max_w=1000.0, dx=150.0, t=t_note),
              dict(text=F.SKY_NOTE[1], dy=715.0, size=135.0, font="note", kind="dim", max_w=1000.0, dx=150.0, t=t_note),
              dict(text=F.SKY_NOTE[2], dy=870.0, size=135.0, font="note", kind="dim", max_w=1000.0, dx=150.0, t=t_note)]
    for (ym, txt) in marks:
        rows_r.append(dict(text=txt, dy=ym - RTOP - 40.0, size=250.0, font="lab", align="right", dx=110.0,
                           kind="gold", t=t_at(ym)))
    rows_r.append(dict(text=F.ZERO_TXT, dy=Z0 - RTOP - 40.0, size=230.0, font="lab", align="right", dx=110.0, kind="dim",
                       t_off=L(10) + 0.2))
    rows_r.append(dict(text=F.SKY_HEAD, dy=Z0 - RTOP + 420.0, size=280.0, font="lab", track=0.1))
    add(Plank(RBX, RTOP, BWD, Z0 - RTOP + 620.0, rows=rows_r, t_in=L(9) - 0.3, rot=0.3, seed=13, vertical=True,
              board=500.0))
    add(Tick(RBX - BWD / 2 + 60, RBX + BWD / 2 - 60, Z0, None))
    for (ym, txt) in marks:
        add(Tick(RBX - BWD / 2 + 60, RBX - 80.0, ym, t_at(ym)))
    add(Climber(RBX - 590.0, climb, PEB * 1.0, L(10) - 0.3, seed=9))
    b9 = (BX - CW, Z0 - 760.0, BX + CW, FLOOR + 900.0)
    b10a = (BX - CW, Z0 - 2300.0, BX + CW, Z0 + 700.0)
    b10b = (BX - CW, RTOP - 150.0, BX + CW, Z0 - 900.0)
    clusters["B1"] = (BX - CW, RTOP - 150.0, BX + CW, FLOOR + 900.0)

    # ============================================================ B2 PICK (line 12)
    PT = RTOP - 1500.0 - 3700.0
    add(Plank(BX, PT, 3000.0, 560.0, rows=[
        dict(text=F.PICK_HEAD, dy=400.0, size=300.0, font="lab", track=0.1, max_w=2700.0)],
        t_in=L(12) - 0.45, rot=-0.4, seed=14, board=560.0))
    PR2 = 560.0
    PPY = PT + 560.0 + 160.0 + PR2
    picks_t = [t12_pick + 0.02, t12_few - 0.1, t12_stocks - 0.05, t12_stocks + 0.25, t12_odds - 0.25]
    pick_stones = [s + (picks_t[i],) for i, s in enumerate(pan_layout(5, PR2 * 0.75, 100.0, seed=23))]
    add(Pan(BX - 650.0, PPY, PR2, pick_stones, t_in=L(12) - 0.4, seed=23))
    add(Plank(BX + 900.0, PPY - PR2 + 40.0, 1450.0, 1150.0, rows=[
        dict(text=F.PICK_BIG, dy=520.0, size=480.0, font="fig", kind="gold", track=0.0, t=t12_odds - 0.03, ph=True),
        dict(text=F.PICK_TXT[0], dy=800.0, size=200.0, font="lab", max_w=1250.0, t=t12_odds),
        dict(text=F.PICK_TXT[1], dy=1020.0, size=200.0, font="lab", kind="gold", max_w=1250.0, t=t12_miss - 0.1),
    ], t_in=L(12) - 0.25, rot=0.5, seed=15, board=380.0))
    add(Plank(BX, PPY + PR2 + 170.0, 3000.0, 520.0, rows=[
        dict(text=F.PICK_NOTE[0], dy=220.0, size=150.0, font="note", kind="dim", max_w=2750.0),
        dict(text=F.PICK_NOTE[1], dy=420.0, size=150.0, font="note", kind="dim", max_w=2750.0),
    ], t_in=L(12) - 0.1, rot=-0.2, seed=16, board=520.0))
    b12 = (BX - CW, PT - 120.0, BX + CW, PPY + PR2 + 170.0 + 520.0 + 120.0)
    clusters["B2"] = b12

    # ============================================================ B3 LESSON (line 13)
    LT3 = HT + 300.0
    add(Plank(BX, LT3, 3300.0, 1500.0, rows=[
        dict(text=F.LESSON_TXT[0], dy=450.0, size=360.0, font="fig", track=0.0, max_w=3000.0, t=t13_broad - 0.1),
        dict(text=F.LESSON_TXT[1], dy=830.0, size=280.0, font="lab", track=0.08, max_w=3000.0, t=t13_make - 0.1),
        dict(text=F.LESSON_TXT[2], dy=1230.0, size=360.0, font="fig", kind="gold", track=0.0, max_w=3000.0,
             t=t13_sure - 0.05),
    ], t_in=L(13) - 0.45, rot=0.4, seed=17, board=500.0))
    LPR = 560.0
    LPY = LT3 + 1500.0 + 180.0 + LPR
    lesson_stones = [s + (-5.0,) for s in pan_layout(25, LPR * 0.8, 60.0, seed=31, gold=(3,))]
    add(Pan(BX, LPY, LPR, lesson_stones, t_in=L(13) - 0.3, glints=(t13_sure + 0.05,), seed=31))
    b13 = (BX - CW, LT3 - 120.0, BX + CW, LPY + LPR + 120.0)
    clusters["B3"] = b13

    # ============================================================ camera
    z0 = frame(0.0, *bA, rot=-0.15, light=(0.0, HT + 1500.0))
    frame(t1_four + 0.25, *sh(bA, 0.0, 25.0), rot=-0.1, k=1.012, light=(0.0, HT + 1300.0))
    frame(t2_entire, *sh(bA, 0.0, 45.0), rot=-0.06, k=1.025, light=(0.0, HT + 1700.0))
    frame(E(2) + 0.05, *sh(bA, 0.0, 60.0), rot=-0.03, k=1.035, light=(0.0, HT + 2000.0))
    frame(t3_few + 0.1, *sh(bA, 0.0, 80.0), rot=0.0, k=1.045, light=(0.0, PY - 400.0))
    # A2 STUDY
    frame(L(4) + 0.3, *bS, rot=0.12, light=(0.0, ST + 900.0))
    frame(t4_track + 0.2, *sh(bS, 0.0, 30.0), rot=0.08, k=1.015, light=(0.0, LT_ + 300.0))
    frame(E(4) + 0.05, *sh(bS, 0.0, 60.0), rot=0.05, k=1.03, light=(0.0, LT_ + 600.0))
    # A3 SLUICE
    frame(L(5) + 0.3, *bF, rot=-0.08, light=(-300.0, S0 + 1200.0), strength=0.45)
    frame(t5_twenty + 0.8, *sh(bF, 0.0, 30.0), rot=-0.05, k=1.012, light=(-300.0, S0 + 1600.0), strength=0.45)
    frame(L(6) + 0.1, *sh(bF, 0.0, 45.0), rot=-0.03, k=1.02, light=(-200.0, S0 + 2400.0), strength=0.45)
    frame(t6_treas, *sh(bF, 0.0, 60.0), rot=-0.01, k=1.03, light=(-200.0, S0 + 2600.0), strength=0.45)
    frame(E(6) + 0.05, *sh(bF, 0.0, 70.0), rot=0.0, k=1.035, light=(-200.0, S0 + 2600.0), strength=0.45)
    bH = (SX0 - 110.0, HPT - 60.0, SX0 + SW_ + 110.0, S0 + 520.0)
    frame(L(7) + 0.35, *bH, rot=0.06, light=(HX, S0 - 300.0), zmax=1.7)
    frame(t7_four + 0.3, *sh(bH, 0.0, 15.0), rot=0.04, k=1.015, light=(HX, S0 - 200.0), zmax=1.7)
    frame(E(7) + 0.02, *sh(bH, 0.0, 30.0), rot=0.03, k=1.03, light=(HX, S0 - 200.0), zmax=1.7)
    frame(t8_ninety + 0.2, *bF, rot=-0.06, light=(-300.0, S0 + 1800.0), strength=0.42)
    frame(E(8) + 0.1, *sh(bF, 0.0, 40.0), rot=-0.04, k=1.02, light=(-300.0, S0 + 1900.0), strength=0.42)
    # B1 WHY
    frame(L(9) + 0.3, *b9, rot=0.08, light=(LBX, Z0 + 600.0))
    frame(t9_hundred + 0.25, *sh(b9, 0.0, 40.0), rot=0.05, k=1.02, light=(LBX, FLOOR))
    frame(E(9) + 0.05, *sh(b9, 0.0, 55.0), rot=0.04, k=1.03, light=(LBX, FLOOR))
    frame(L(10) + 0.15, *b10a, rot=0.0, light=(RBX - 200.0, Z0 - 600.0))
    frame(E(10) + 0.05, *b10b, rot=-0.06, light=(RBX - 200.0, RTOP + 1200.0))
    # back to the sluice head (11)
    frame(L(11) + 0.4, *bH, rot=0.05, light=(HX, S0 - 300.0), zmax=1.7)
    frame(t11_half, *sh(bH, 0.0, 15.0), rot=0.04, k=1.015, light=(HX, S0 - 200.0), zmax=1.7)
    frame(E(11) + 0.05, *sh(bH, 0.0, 30.0), rot=0.03, k=1.03, light=(HX, S0 - 200.0), zmax=1.7)
    # B2 PICK
    frame(L(12) + 0.35, *b12, rot=-0.06, light=(BX, PPY))
    frame(t12_odds + 0.2, *sh(b12, 0.0, 30.0), rot=-0.04, k=1.015, light=(BX + 300.0, PPY))
    frame(E(12) + 0.05, *sh(b12, 0.0, 50.0), rot=-0.02, k=1.03, light=(BX, PPY + 200.0))
    # B3 LESSON
    frame(L(13) + 0.3, *b13, rot=0.06, light=(BX, LT3 + 800.0))
    frame(t13_sure + 0.15, *sh(b13, 0.0, 30.0), rot=0.04, k=1.015, light=(BX, LT3 + 1200.0))
    frame(E(13) - 0.05, *sh(b13, 0.0, 45.0), rot=0.03, k=1.025, light=(BX, LT3 + 1200.0))
    t_A = E(13) + 0.45
    frame(t_A, *bA, rot=-0.15, light=(0.0, HT + 1500.0))

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.5) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert E(13) + 0.3 < t_A < hold[0] - 0.05, ("no room for the loop", E(13), t_A, hold[0])
    for th_ in hold:
        w1 = wob(th_)
        film.cam_keys.append((th_, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3],
                              k0[4] + w0[2] - w1[2]))
    f0 = [x for x in film.focus_keys if x[0] == 0.0][0]
    film.focus(t_A, *f0[1:])
    film.focus(dur - 0.5, *f0[1:])
    film.focus(dur, *f0[1:])
    film._cam = None
    for th_ in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th_)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th_, c0_, c1_)

    add(Band(0.655, False))
    add(Band(0.058, True, soft=0.016))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    # ============================================================ sound
    film.cue("impact", t1_four - 0.02, 0.1)
    film.cue("impact", t5_twenty - 0.02, 0.07)
    film.cue("impact", t6_fifty - 0.02, 0.07)
    film.cue("boom", t7_four - 0.03, 0.12)
    film.cue("impact", t8_ninety - 0.02, 0.06)
    film.cue("impact", t11_ninety - 0.02, 0.07)
    film.cue("impact", t12_odds - 0.02, 0.06)
    film.cue("riser", t10_rise - 0.1, 0.05, dur=max(0.6, E(10) - t10_rise))
    film._clinks = [s[4] for s in pick_stones]
    film._pour = t_fill
    film._sink = t_dark[0]
    film._gold = [t_gold[0], t_flare[0]]
    auto = [x for x in film.all_cues() if x["type"] == "whoosh" and x["gain"] >= 0.3]
    film.auto_whoosh = False
    starts = [L(i) for i in sorted(doc.seg)]
    ends = [E(i) for i in sorted(doc.seg)]
    for x in auto:
        t_w, g_w = max(0.0, x["t"] - 0.08), round(min(0.4, 0.55 * x["gain"]), 2)
        for s in starts:
            if t_w + 0.15 <= s <= t_w + 0.65:
                t_w, g_w = max(0.0, s - 0.68), min(g_w, 0.2)
            elif t_w - 0.4 <= s < t_w + 0.15:
                g_w = min(g_w, 0.14)
        for e in ends:
            if e - 0.4 <= t_w < e:
                t_w, g_w = e + 0.02, min(g_w, 0.25)
        if any(-0.2 <= s - t_w <= 0.9 for s in starts):
            g_w = min(g_w, 0.12)
        if any(s - 0.1 <= t_w <= e for s, e in zip(starts, ends)):
            g_w = min(g_w, 0.16)
        film.cue("whoosh", t_w, g_w)
    import json as _json
    spans = []
    wj = doc.dir / "audio" / "words.json"
    if wj.exists():
        for ln in _json.loads(wj.read_text()).get("lines", {}).values():
            spans += [tuple(w_) for w_ in ln if w_[0] is not None]
    cues = film.all_cues()
    film.auto_cues = False
    film.sfx = []
    for x in cues:
        g = x["gain"]
        if x["type"] in ("slide", "tick", "pencil", "ticks", "marker", "click", "stamp"):
            g = min(g, 0.12)
        if x["type"] not in ("whoosh", "boom", "riser") and any(-0.15 <= x["t"] - s0 <= 0.3 for s0 in starts if s0 > 0.5):
            g = min(g, 0.06)
        if x["type"] in ("slide", "tick", "pencil", "click", "shimmer", "ticks", "marker", "pop", "drop", "snip", "stamp") and \
                any(a_ - 0.05 <= x["t"] <= b_ for a_, b_ in spans):
            g = min(g, 0.05)
        film.sfx.append(dict(x, gain=round(g, 3)))
    film._z0 = z0
    film._clusters = clusters
    film._hits = dict(t0=0.0, l1=t1_four + 0.3, l2=E(2) - 0.1, l3=E(3) - 0.1, l4=E(4) - 0.1, l5=t5_twenty + 0.9,
                      l6=E(6) - 0.15, l7=E(7) - 0.1, l8=E(8) - 0.1, l9=E(9) - 0.05, l10=E(10) - 0.1, l11=E(11) - 0.1,
                      l12=E(12) - 0.1, l13=E(13) - 0.1, loop=t_A, end=dur - 0.03)
    film._timing_report = T.report()
    return film
