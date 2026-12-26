"""131 NEWS: THE US-CHINA TRADE TRUCE, EXTENDED TO JULY 10, 2027.  Vertical Short (1080x1920) on this film's own
world, THE NIGHT CONTAINER TERMINAL (make_board.py textures), seen from straight above: wet asphalt under sodium
floodlights, yellow road paint, container roofs, a moored ship and the black harbour water along the quay.

  THE IDEA    the extension is TIME, and the terminal shows it at true scale: a yard block of 181 containers laid
              out as a calendar, one box per added day (Mon Jan 11 ... Sat Jul 10, 2027, in week rows), loaded row by
              row by a gantry crane while the narrator says "one hundred eighty-one more days". The 2025 peak is shown
              at true scale too: on $100 of goods (a cardboard-brown container) a red tariff container 1.45 times as
              long. Then the rest of the terminal: an open-top box of rare-earth ore behind an export barrier that
              lifts, the clerk's clipboard (the joint statement, a recreation), a carton with a shop price tag whose
              tariff slice is sealed with a bolt seal and frosts over, and the gate where a box of advanced chips is
              held and the amber beacon starts to turn.
  THE TYPE    Overpass Black (figures painted on the quay), Saira Condensed ExtraBold / Bold / SemiBold (headings,
              labels, notes), Allerta Stencil (container markings). Yellow road paint and white = type; red = the
              tariff and the risk; amber = the warning. Every figure from facts.py; a placeholder until the word is
              spoken, then the figure lands whole.
  Layout (x: XL / XR columns, y: tops of the clusters, y down):
      XL  A hook (0)          | H gate (0)         10, 11
      XL  B end date (7000)   | G price tag (5400)  8, 9
      XL  C calendar (9300)   | F clipboard (11200) 7
      XL  D 145% (17000)      | E rare earths (17000) 6
Camera: A -> B -> C -> D -> E -> F -> G -> H -> wide over the terminal -> A = the frame-0 key; the last 0.6 s hold it
frame by frame (the handheld wobble cancelled). World units are 4K px at zoom 1; a vertical frame at zoom z shows
3840/z x 6827/z. Resting frames keep lettering between 8 % and 64 % of the height and 6 % and 86.5 % of the width;
Band redraws the asphalt below 65.5 % and a dark fade above 6.1 % (captions, the fixed lines, the player's icons).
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
BG = (8, 10, 13)
DIM = (3, 4, 6)
WHITE = (240, 240, 232)
PAINT_Y = (250, 200, 46)
PAINT_YL = (255, 232, 140)
RED = (238, 70, 56)
RED_L = (255, 140, 120)
AMBER = (255, 172, 44)
AMBER_L = (255, 222, 150)
MUTE = (178, 186, 198)
INK = (30, 32, 36)
INK_M = (110, 112, 118)
INK_RED = (176, 30, 26)
SODIUM = (255, 160, 70)
PAPER = (238, 234, 222)
KRAFT = (178, 134, 84)
KRAFT_D = (130, 92, 52)
STEEL = (150, 156, 162)
BOX = {"rust": (150, 60, 42), "blue": (38, 82, 138), "teal": (30, 108, 106), "orange": (204, 108, 40),
       "grey": (118, 124, 128), "maroon": (112, 36, 46), "green": (50, 102, 62), "gold": (214, 168, 40),
       "white": (206, 206, 200), "kraft": KRAFT, "red": (190, 44, 36)}
MONTH_RGB = {1: BOX["rust"], 2: BOX["blue"], 3: BOX["teal"], 4: BOX["orange"], 5: BOX["grey"], 6: BOX["maroon"],
             7: BOX["gold"]}

FW = kit.FW
FH = kit.FORMATS["short"]["fh"]
TOP_F, BOT_F = 0.08, 0.64        # a framed box sits between 8 % and 64 % of the height
LEFT_F, RIGHT_F = 0.06, 0.865    # ... and between 6 % and 86.5 % of the width

# ------------------------------------------------------------------ geography (world px, y down)
XL, XR = -2300.0, 2300.0
TA, TB, TC, TD = 0.0, 7000.0, 9500.0, 17000.0          # left column: hook, end date, calendar, 145 %
TH, TG, TF, TE = 0.0, 5400.0, 11200.0, 17000.0         # right column: gate, price tag, clipboard, rare earths
XQ = -4500.0                                           # the quay edge; harbour water to the left of it
CELL_W, CELL_H, GAP_X, GAP_Y = 380.0, 148.0, 18.0, 16.0
YARD_W = 7 * CELL_W + 6 * GAP_X
YARD_H = F.WEEK_ROWS * CELL_H + (F.WEEK_ROWS - 1) * GAP_Y
YARD_X0 = XL + 170.0 - YARD_W / 2
YARD_Y0 = TC + 1300.0


# ------------------------------------------------------------------ helpers (as in films 120-130)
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


def lin(x0, y0, x1, y1, cols, pos=None, mode=skia.TileMode.kClamp):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)],
                                               [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos, mode))
    return p


def rad(x, y, r, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), max(1.0, r),
                                               [col(c[:3], c[3] if len(c) == 4 else 255) for c in cols], pos))
    return p


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def shade(rgb, k):
    return tuple(int(max(0, min(255, v * k))) for v in rgb)


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def loop_sin(t, dur, cycles, ph=0.0):
    """A sine that runs a whole number of cycles over the film (so the last frame matches the first)."""
    return math.sin(2 * math.pi * cycles * t / dur + ph)


def add_glow(c, x, y, r, rgb, a):
    """Additive pool of light (the floodlights, the beacon)."""
    if a <= 0.005:
        return
    p = rad(x, y, r, [(rgb[0], rgb[1], rgb[2], int(255 * min(1.0, a))), (rgb[0], rgb[1], rgb[2], int(90 * min(1.0, a))),
                      (rgb[0], rgb[1], rgb[2], 0)], [0.0, 0.4, 1.0])
    p.setBlendMode(skia.BlendMode.kScreen)
    c.drawCircle(x, y, r, p)


def grey_rows(c, x0, x1, y0, n, pitch, a=1.0, rgb=(150, 150, 150), h=52, seed=1):
    """Body copy as grey rows (rule 3)."""
    rng = np.random.default_rng(seed)
    for i in range(n):
        y = y0 + i * pitch
        L = (x1 - x0) * float(rng.uniform(0.62, 0.98))
        c.drawRRect(rrect(x0, y - h / 2, x0 + L, y + h / 2, h / 2), paint(rgb, 0.55 * a))


def container(c, res, x0, y0, x1, y1, rgb, a=1.0, shadow=True, grime=True, rail=None, doors="r", ridges=None):
    """A shipping container seen from straight above: corrugated roof (ridges across the short side), darker side
    rails along the long sides, light corner castings, a little rust. doors: which end has the door bars."""
    if a <= 0.01:
        return
    w, h = x1 - x0, y1 - y0
    horiz = w >= h
    s = min(w, h)
    if shadow:
        c.drawRect(skia.Rect.MakeLTRB(x0 + 0.06 * s, y0 + 0.12 * s, x1 + 0.06 * s, y1 + 0.12 * s),
                   paint((0, 0, 0), 0.55 * a, blur=0.08 * s if shadow == "soft" else None))
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(rgb, a))
    per = ridges or max(14.0, s * 0.11)
    hi, lo = shade(rgb, 1.28), shade(rgb, 0.7)
    if horiz:
        p = lin(x0, 0, x0 + per, 0, [(*lo, int(255 * a)), (*hi, int(255 * a)), (*rgb, int(255 * a)), (*lo, int(255 * a))],
                [0.0, 0.3, 0.6, 1.0], skia.TileMode.kRepeat)
    else:
        p = lin(0, y0, 0, y0 + per, [(*lo, int(255 * a)), (*hi, int(255 * a)), (*rgb, int(255 * a)), (*lo, int(255 * a))],
                [0.0, 0.3, 0.6, 1.0], skia.TileMode.kRepeat)
    inset = 0.07 * s
    c.drawRect(skia.Rect.MakeLTRB(x0 + inset, y0 + inset, x1 - inset, y1 - inset), p)
    if grime:
        gp = skia.Paint(AntiAlias=True)
        gp.setAlphaf(0.45 * a)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
        tile_rect(c, tex(res, "grime", 512), skia.Rect.MakeLTRB(x0, y0, x1, y1), BOARD.GRIME_W, x0 * 0.37, y0 * 0.61, gp)
        c.restore()
    rr = rail or shade(rgb, 0.55)
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(rr, 0.95 * a, stroke=inset * 0.9))
    cs = inset * 1.5
    for cx_, cy_ in ((x0, y0), (x1 - cs, y0), (x0, y1 - cs), (x1 - cs, y1 - cs)):
        c.drawRect(skia.Rect.MakeXYWH(cx_, cy_, cs, cs), paint((196, 196, 190), 0.9 * a))
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), lin(x0, y0, x1, y1, [(255, 255, 255, int(28 * a)), (0, 0, 0, 0), (0, 0, 0, int(50 * a))]))


# ------------------------------------------------------------------ items
class It(Item):
    """Item with an AWAY window: away = (t_leave, t_back) fades it out from t_leave and brings it back from t_back."""
    away = None

    def fade(self, t):
        k = 1.0 if self.t_out is None else 1 - ramp(t, self.t_out, 0.3)
        if self.away:
            t0, t1 = self.away
            if t >= t0:
                k *= ramp(t, t1, 0.3) if (t1 is not None and t >= t1) else 1 - ramp(t, t0, 0.3)
        return k

    def appear(self, t, dur=0.3):
        return 1.0 if self.t_in <= 0 else min(1.0, max(0.0, (t - self.t_in) / dur))


class Label(It):
    """Type. Light styles on the asphalt ('white', 'yellow', 'red', 'amber', 'mute': a dark halo, a little glow) or ink
    on paper / card ('ink', 'inkred', 'inkmute'). paint=True: worn road paint (no halo, the asphalt shows through
    scuffs). Rises in at t_in. A figure may wait in a placeholder (a dashed box with three dots) from t_in until
    t_land, when it lands whole with a small pop and a flash; it never shows any other number."""
    z = 70
    RGB = {"white": WHITE, "yellow": PAINT_Y, "red": RED_L, "amber": AMBER, "mute": MUTE,
           "ink": INK, "inkred": INK_RED, "inkmute": INK_M}
    LIGHT = {"white": (255, 255, 250), "yellow": PAINT_YL, "red": (255, 205, 195), "amber": AMBER_L, "mute": (214, 220, 230)}

    def __init__(self, text, x, y, size, font="noteb", style="white", rgb=None, t_in=-5.0, align="center", track=0.02,
                 t_land=None, max_w=None, sound=None, t_out=None, rise=True, glow=None, paint_=False):
        super().__init__(t_in, t_out, None, True)
        self.text, self.x, self.y, self.size, self.font, self.style = text, x, y, size, font, style
        self.rgb = rgb or self.RGB[style]
        self.align, self.track, self.t_land, self.max_w, self.sound, self.rise = align, track, t_land, max_w, sound, rise
        self.glow, self.paint_ = glow, paint_
        self.shine = None                                   # a time: a bright glint sweeps across the type

    def sz(self, res):
        if self.max_w:
            return min(self.size, self.max_w / max(1e-6, tw(res, self.text, 1000, self.font, self.track)) * 1000)
        return self.size

    def width(self, res):
        return tw(res, self.text, self.sz(res), self.font, self.track)

    def box(self, res):
        s = self.sz(res)
        w = tw(res, self.text, s, self.font, self.track)
        x0 = self.x - (w / 2 if self.align == "center" else w if self.align == "right" else 0)
        desc = 0.22 if any(ch in self.text for ch in "gjpqy,()") else 0.04
        return x0, self.y - cap_h(res, self.font, s) * (1.1 if any(ch in self.text for ch in "$?\u201c\"'") else 1.0), x0 + w, self.y + s * desc

    def bounds(self, res):
        x0, y0, x1, y1 = self.box(res)
        return skia.Rect.MakeLTRB(x0 - 900, y0 - 900, x1 + 900, y1 + 1200)

    def cues(self):
        out = []
        if self.t_land is not None and self.t_land > 0:
            out.append((self.sound or "pop", self.t_land, 0.2, {}))
        elif self.sound and self.t_in > 0:
            out.append((self.sound, self.t_in, 0.1, {}))
        return out

    def light(self):
        return self.style in self.LIGHT

    def ink(self, c, res, x, y, s, a):
        st, f, tr, al = self.style, self.font, self.track, self.align
        if self.paint_:
            x0, y0, x1, y1 = self.box(res)
            r = skia.Rect.MakeLTRB(x0 - s * 0.2, y0 - s * 0.3, x1 + s * 0.2, y1 + s * 0.3)
            c.saveLayer(r, None)
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.92 * a), tr, al)
            mk = skia.Paint(AntiAlias=True)
            mk.setBlendMode(skia.BlendMode.kDstIn)
            tile_rect(c, tex(res, "paint", 512), r, BOARD.PAINT_W, 311.0, 173.0, mk)
            c.restore()
            return
        if self.light():
            dtext(c, res, self.text, x, y, s, f, paint((0, 0, 0), 0.85 * a, blur=s * 0.16), tr, al)
            g = self.glow if self.glow is not None else (0.35 if st in ("yellow", "red", "amber") else 0.0)
            if g > 0:
                dtext(c, res, self.text, x, y, s, f, paint(self.rgb, g * a, blur=s * 0.1), tr, al)
            ch = cap_h(res, f, s)
            p = lin(0, y - ch, 0, y, [self.LIGHT[st], self.rgb, self.rgb], [0.0, 0.55, 1.0])
            p.setAlphaf(a)
            dtext(c, res, self.text, x, y, s, f, p, tr, al)
        else:
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.16 * a, blur=s * 0.012), tr, al)
            dtext(c, res, self.text, x, y, s, f, paint(self.rgb, 0.96 * a), tr, al)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        s = self.sz(res)
        dy = 0.0
        if self.t_in > 0 and self.t_land is None:
            u = (t - self.t_in) / 0.3
            if u < 0:
                return
            if u < 1:
                a *= max(0.0, u)
                if self.rise:
                    dy = 0.08 * s * (1 - ease_out_cubic(max(0.0, u)))
        c.save()
        if self.t_land is not None and t < self.t_land:
            x0, y0, x1, y1 = self.box(res)
            if self.t_in > 0:
                a *= min(1.0, max(0.0, (t - self.t_in) / 0.3))
            if a > 0.01:
                ch = y1 - y0
                mrgb = (190, 196, 206) if self.light() or self.paint_ else (140, 140, 140)
                p = paint(mrgb, 0.7 * a, stroke=max(8.0, s * 0.025))
                p.setPathEffect(skia.DashPathEffect.Make([s * 0.12, s * 0.08], 0))
                c.drawRRect(rrect(x0, y0 - ch * 0.08, x1, y1 + ch * 0.04, s * 0.1), p)
                cy = (y0 + y1) / 2
                for k in (-1, 0, 1):
                    c.drawCircle((x0 + x1) / 2 + k * s * 0.22, cy, s * 0.045, paint(mrgb, 0.85 * a))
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
        if self.shine is not None and self.shine <= t < self.shine + 0.7:
            u = (t - self.shine) / 0.7
            x0, y0, x1, y1 = self.box(res)
            xs = x0 - 600 + (x1 - x0 + 1200) * ease_in_out(u)
            sp = lin(xs - 420, y0, xs + 420, y1, [(255, 250, 230, 0), (255, 252, 240, int(230 * a)), (255, 250, 230, 0)])
            dtext(c, res, self.text, self.x, y, s, self.font, sp, self.track, self.align)
        if flash > 0:
            fr = (255, 255, 255) if (self.light() or self.paint_) else self.rgb
            dtext(c, res, self.text, self.x, y, s, self.font, paint(fr, 0.4 * flash * a, blur=s * 0.08), self.track, self.align)
        c.restore()


# ------------------------------------------------------------------ the terminal
class Terminal(Board):
    """The ground: asphalt (tiled), the harbour water left of the quay, the concrete coping and its yellow edge line,
    bollards, the crane rails, the painted lane lines between the columns."""
    z = -100

    def __init__(self):
        super().__init__("asphalt.png", BOARD.ASPH_W)

    def draw(self, c, res, t):
        v = res.view
        c.drawRect(v, paint(BG, 1.0))
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(0.92)
        tile_rect(c, tex(res, "asphalt", 1024), v, BOARD.ASPH_W, 0, 0, p)
        if v.left() < XQ + 400:
            wr = skia.Rect.MakeLTRB(v.left(), v.top(), min(v.right(), XQ), v.bottom())
            if wr.width() > 0:
                c.drawRect(wr, paint((4, 8, 10), 1.0))
                tile_rect(c, tex(res, "water", 1024), wr, BOARD.WATER_W, 0, 0)
            c.drawRect(skia.Rect.MakeLTRB(XQ, v.top(), XQ + 260, v.bottom()), paint((132, 132, 126), 1.0))
            c.drawRect(skia.Rect.MakeLTRB(XQ, v.top(), XQ + 260, v.bottom()), lin(XQ, 0, XQ + 260, 0, [(0, 0, 0, 90), (255, 255, 255, 30), (0, 0, 0, 60)]))
            c.drawRect(skia.Rect.MakeLTRB(XQ + 300, v.top(), XQ + 380, v.bottom()), paint(PAINT_Y, 0.8))
            y0 = math.floor(v.top() / 2600) * 2600
            y = y0
            while y < v.bottom() + 2600:
                c.drawCircle(XQ + 130, y + 90, 110, paint((0, 0, 0), 0.6, blur=30))
                c.drawCircle(XQ + 130, y, 95, paint((40, 42, 46), 1.0))
                c.drawCircle(XQ + 115, y - 15, 55, paint((80, 84, 90), 1.0))
                c.drawRect(skia.Rect.MakeLTRB(XQ - 70, y + 700, XQ, y + 1250), paint((22, 22, 24), 1.0))
                y += 2600
        for x in (XQ + 700, XQ + 1000):                       # crane rails
            if v.left() - 100 < x < v.right() + 100:
                c.drawRect(skia.Rect.MakeLTRB(x - 26, v.top(), x + 26, v.bottom()), paint((96, 100, 106), 0.9))
                c.drawRect(skia.Rect.MakeLTRB(x - 8, v.top(), x + 8, v.bottom()), paint((170, 176, 182), 0.8))
        # lane: dashed yellow centre line between the columns, solid white edges
        if v.left() - 200 < 0 < v.right() + 200:
            dp = paint(PAINT_Y, 0.55)
            y = math.floor(v.top() / 900) * 900
            while y < v.bottom():
                c.drawRect(skia.Rect.MakeLTRB(-40, y, 40, y + 520), dp)
                y += 900
        for x in (-560.0, 560.0, XR + 2050):
            if v.left() - 200 < x < v.right() + 200:
                c.drawRect(skia.Rect.MakeLTRB(x - 22, v.top(), x + 22, v.bottom()), paint(WHITE, 0.22))


class Flood(It):
    """A floodlight mast seen from above: a warm pool of sodium light on the asphalt and the lamp head."""
    z = -60

    def __init__(self, x, y, pool=3200.0, k=1.0):
        super().__init__(-5.0, None, None, False)
        self.x, self.y, self.pool, self.k = x, y, pool, k

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.pool, self.y - self.pool, self.x + self.pool, self.y + self.pool)

    def draw(self, c, res, t):
        x, y = self.x, self.y
        add_glow(c, x, y, self.pool, SODIUM, 0.32 * self.k)
        c.drawCircle(x + 60, y + 90, 120, paint((0, 0, 0), 0.6, blur=30))
        c.drawCircle(x, y, 100, paint((60, 62, 66), 1.0))
        for dx in (-130, 130):
            c.drawRRect(rrect(x + dx - 70, y - 40, x + dx + 70, y + 40, 16), paint((40, 40, 44), 1.0))
            c.drawRRect(rrect(x + dx - 50, y - 26, x + dx + 50, y + 26, 10), paint((255, 236, 190), 1.0))
        add_glow(c, x, y, 420, (255, 200, 120), 0.8 * self.k)


class Ship(It):
    """A container ship moored at the quay (seen in the wide shots): dark hull, white superstructure, a deck of
    container rows in many colours."""
    z = -70

    def __init__(self, x0, x1, y0, y1):
        super().__init__(-5.0, None, None, False)
        self.r = (x0, y0, x1, y1)
        rng = np.random.default_rng(7)
        self.boxes = []
        keys = ["rust", "blue", "teal", "orange", "grey", "maroon", "green", "white", "blue", "grey"]
        bw, bh = (x1 - x0 - 500) / 13, 330.0
        y = y0 + 2600
        while y < y1 - 1900:
            if rng.random() < 0.08:
                y += bh + 60
                continue
            for i in range(13):
                if rng.random() < 0.9:
                    self.boxes.append((x0 + 250 + i * bw, y, bw - 14, bh, BOX[keys[int(rng.integers(0, len(keys)))]]))
            y += bh + 26

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 400, y0 - 400, x1 + 400, y1 + 400)

    def draw(self, c, res, t):
        x0, y0, x1, y1 = self.r
        w = x1 - x0
        hull = skia.Path()
        hull.moveTo(x0 + w / 2, y0)
        hull.cubicTo(x1, y0 + 900, x1, y0 + 1600, x1, y0 + 2600)
        hull.lineTo(x1, y1 - 500); hull.quadTo(x1, y1, x1 - 500, y1)
        hull.lineTo(x0 + 500, y1); hull.quadTo(x0, y1, x0, y1 - 500)
        hull.lineTo(x0, y0 + 2600); hull.cubicTo(x0, y0 + 1600, x0, y0 + 900, x0 + w / 2, y0)
        c.save(); c.translate(160, 220); c.drawPath(hull, paint((0, 0, 0), 0.7, blur=120)); c.restore()
        c.drawPath(hull, paint((26, 30, 38), 1.0))
        c.drawPath(hull, paint((120, 40, 34), 0.9, stroke=60))
        for bx, by, bw_, bh_, rgb in self.boxes:
            c.drawRect(skia.Rect.MakeXYWH(bx, by, bw_, bh_), paint(shade(rgb, 0.8), 1.0))
            c.drawRect(skia.Rect.MakeXYWH(bx + bw_ * 0.1, by, bw_ * 0.1, bh_), paint(shade(rgb, 1.1), 0.6))
        sy = y1 - 1700
        c.drawRect(skia.Rect.MakeLTRB(x0 + 300, sy, x1 - 300, sy + 900), paint((212, 210, 202), 1.0))
        c.drawRect(skia.Rect.MakeLTRB(x0 + 500, sy + 200, x1 - 500, sy + 320), paint((40, 60, 80), 1.0))


class Stacks(It):
    """Decor: container stacks in the yard beyond the right column (dim, no type)."""
    z = -70

    def __init__(self, x0, y0, cols, rows, seed=3):
        super().__init__(-5.0, None, None, False)
        rng = np.random.default_rng(seed)
        keys = ["rust", "blue", "teal", "orange", "grey", "maroon", "green", "white"]
        self.boxes = []
        for i in range(cols):
            for j in range(rows):
                if rng.random() < 0.88:
                    self.boxes.append((x0 + i * 1500, y0 + j * 640, BOX[keys[int(rng.integers(0, len(keys)))]]))
        self.r = (x0, y0, x0 + cols * 1500, y0 + rows * 640)

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 300, y0 - 300, x1 + 300, y1 + 300)

    def draw(self, c, res, t):
        for x, y, rgb in self.boxes:
            container(c, res, x, y, x + 1400, y + 560, shade(rgb, 0.42), 1.0, grime=False)


class Box(It):
    """One container on the quay (story item): drops in at t_in (lowered by a crane: a little larger, then down)."""
    z = 20

    def __init__(self, x0, y0, x1, y1, rgb, t_in=-5.0, t_out=None, ridges=None):
        super().__init__(t_in, t_out, None, True)
        self.r, self.rgb, self.ridges = (x0, y0, x1, y1), rgb, ridges

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 400, y0 - 400, x1 + 400, y1 + 500)

    def cues(self):
        return [("drop", self.t_in, 0.3, {})] if self.t_in > 0 else []

    def lift(self, t):
        return 0.0 if self.t_in <= 0 else 1 - ease_out_cubic(ramp(t, self.t_in, 0.4))

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.15)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.r
        lf = self.lift(t)
        c.save()
        if lf > 0:
            cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
            c.translate(cx_, cy_); c.scale(1 + 0.08 * lf, 1 + 0.08 * lf); c.translate(-cx_, -cy_)
        container(c, res, x0, y0, x1, y1, self.rgb, a, shadow="soft", ridges=self.ridges)
        c.restore()


class Stencil(It):
    """Stencilled letters on a container roof (white or yellow), fading in at t_in. land: placeholder before."""
    z = 30

    def __init__(self, text, x, y, size, t_in=-5.0, rgb=WHITE, align="center", t_out=None, font="sten", track=0.06, max_w=None):
        super().__init__(t_in, t_out, None, False)
        self.text, self.x, self.y, self.size, self.rgb, self.align, self.font, self.track = text, x, y, size, rgb, align, font, track
        self.max_w = max_w

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 3000, self.y - 1200, self.x + 3000, self.y + 600)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        s = self.size
        if self.max_w:
            s = min(s, self.max_w / max(1e-6, tw(res, self.text, 1000, self.font, self.track)) * 1000)
        dtext(c, res, self.text, self.x, self.y, s, self.font, paint(self.rgb, 0.9 * a), self.track, self.align)


class Strike(It):
    """A red paint strike through a figure (drawn on)."""
    z = 75

    def __init__(self, x0, y, x1, t_in, w=60):
        super().__init__(t_in, None, None, True)
        self.x0, self.y, self.x1, self.w = x0, y, x1, w

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 600, self.x1 + 300, self.y + 600)

    def cues(self):
        return [("marker", self.t_in, 0.35, {})]

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.25)) * self.fade(t)
        if u <= 0:
            return
        x = self.x0 + (self.x1 - self.x0) * u
        p = paint(RED, 0.95, stroke=self.w)
        c.drawLine(self.x0, self.y + 30, x, self.y - 30, p)


class StampBox(It):
    """A rubber-stamp block (frame + words) slammed on at t_in, rotated."""
    z = 80

    def __init__(self, lines, x, y, size, t_in, rgb=RED, rot=-6.0, t_out=None, font="head"):
        super().__init__(t_in, t_out, None, True)
        self.lines, self.x, self.y, self.size, self.rgb, self.rot, self.font = lines, x, y, size, rgb, rot, font

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 2600, self.y - 1500, self.x + 2600, self.y + 1500)

    def cues(self):
        return [("stamp", self.t_in, 0.5, {})]

    def shakes(self):
        return []

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ramp(t, self.t_in, 0.16)
        a = min(1.0, u * 1.5) * self.fade(t)
        sc = 1.35 - 0.35 * ease_out_cubic(u)
        s = self.size
        ws = [tw(res, ln, s, self.font, 0.04) for ln in self.lines]
        W = max(ws) + s * 0.8
        H = len(self.lines) * s * 1.12 + s * 0.45
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(sc, sc)
        c.drawRRect(rrect(-W / 2, -H / 2, W / 2, H / 2, s * 0.12), paint((0, 0, 0), 0.45 * a, blur=s * 0.2))
        c.drawRRect(rrect(-W / 2, -H / 2, W / 2, H / 2, s * 0.12), paint(self.rgb, 0.95 * a, stroke=s * 0.09))
        for i, ln in enumerate(self.lines):
            yb = -H / 2 + s * 0.3 + (i + 1) * s * 1.12 - s * 0.2
            dtext(c, res, ln, 0, yb, s, self.font, paint(self.rgb, 0.95 * a), 0.04, "center")
        c.restore()


class Yard(It):
    """THE CALENDAR YARD: 181 containers in week rows (Mon..Sun), one per day added, Jan 11 ... Jul 10, 2027, coloured
    by month. Empty slots are painted outlines on the asphalt until loaded; a gantry crane runs down the block and
    lowers each row between t0 and t1. The last box (Jul 10) is gold and glows from t_last."""
    z = 15

    def __init__(self, t0, t1, t_last):
        super().__init__(-5.0, None, None, True)
        self.t0, self.t1, self.t_last = t0, t1, t_last
        self.cells = []
        for k, d in enumerate(F.DAYS):
            row, colw = k // 7, d.weekday()
            x = YARD_X0 + colw * (CELL_W + GAP_X)
            y = YARD_Y0 + row * (CELL_H + GAP_Y)
            self.cells.append((x, y, MONTH_RGB[d.month], row))
        assert self.cells[0][3] == 0 and self.cells[-1][3] == F.WEEK_ROWS - 1 and len(self.cells) == F.DAYS_ADDED

    def t_row(self, row):
        return self.t0 + (self.t1 - self.t0) * row / (F.WEEK_ROWS - 1)

    def crane_y(self, t):
        u = ease_in_out(ramp(t, self.t0 - 0.1, self.t1 - self.t0 + 0.25))
        y_top = YARD_Y0 - 160
        y_bot = YARD_Y0 + YARD_H - CELL_H / 2
        return y_top + (y_bot - y_top) * u, 1 - ramp(t, self.t1 + 0.4, 0.5)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(YARD_X0 - 1400, YARD_Y0 - 1400, YARD_X0 + YARD_W + 1400, YARD_Y0 + YARD_H + 1400)

    def cues(self):
        return [("ticks", self.t0 - 0.05, 0.35, {}), ("drop", self.t1 + 0.12, 0.35, {})]

    def draw(self, c, res, t):
        # painted slot outlines (all 26 x 7, the last Sunday too) on the asphalt
        op = paint(WHITE, 0.3, stroke=12)
        for row in range(F.WEEK_ROWS):
            for cw in range(7):
                x = YARD_X0 + cw * (CELL_W + GAP_X)
                y = YARD_Y0 + row * (CELL_H + GAP_Y)
                c.drawRect(skia.Rect.MakeXYWH(x, y, CELL_W, CELL_H), op)
        for x, y, rgb, row in self.cells:
            tr = self.t_row(row)
            if t < tr - 0.01:
                continue
            u = ramp(t, tr, 0.22)
            lf = 1 - ease_out_cubic(u)
            a = min(1.0, u * 2.5)
            if lf > 0:
                cx_, cy_ = x + CELL_W / 2, y + CELL_H / 2
                c.save(); c.translate(cx_, cy_); c.scale(1 + 0.25 * lf, 1 + 0.25 * lf); c.translate(-cx_, -cy_)
            container(c, res, x, y, x + CELL_W, y + CELL_H, rgb, a, shadow=True, grime=False, ridges=26.0)
            if lf > 0:
                c.restore()
        x, y, rgb, row = self.cells[-1]
        g = ramp(t, self.t_last, 0.3)
        if g > 0:
            c.drawRect(skia.Rect.MakeXYWH(x - 14, y - 14, CELL_W + 28, CELL_H + 28), paint(PAINT_YL, 0.9 * g, stroke=16))
            add_glow(c, x + CELL_W / 2, y + CELL_H / 2, 520, (255, 220, 120), 0.55 * g)
        # the gantry: two beams across the block, legs outside it, the trolley over the row being lowered
        cy_, ca = self.crane_y(t)
        if t > self.t0 - 0.3 and ca > 0.01:
            xl, xr = YARD_X0 - 260, YARD_X0 + YARD_W + 260
            for dy in (-150, 150):
                c.drawRect(skia.Rect.MakeLTRB(xl + 40, cy_ + dy - 40 + 80, xr + 40, cy_ + dy + 40 + 80), paint((0, 0, 0), 0.45 * ca, blur=30))
                c.drawRect(skia.Rect.MakeLTRB(xl, cy_ + dy - 40, xr, cy_ + dy + 40), paint((236, 186, 40), ca))
                c.drawRect(skia.Rect.MakeLTRB(xl, cy_ + dy - 40, xr, cy_ + dy - 12), paint((255, 226, 120), 0.8 * ca))
            for lx in (xl - 60, xr + 60):
                c.drawRect(skia.Rect.MakeLTRB(lx - 80, cy_ - 260, lx + 80, cy_ + 260), paint((60, 60, 62), ca))
                c.drawRect(skia.Rect.MakeLTRB(lx - 60, cy_ - 240, lx + 60, cy_ + 240), paint((236, 186, 40), ca))
            row = min(F.WEEK_ROWS - 1, max(0, int((t - self.t0) / max(1e-6, self.t1 - self.t0) * (F.WEEK_ROWS - 1))))
            tx = YARD_X0 + YARD_W * (0.5 + 0.35 * math.sin(row * 1.7))
            c.drawRect(skia.Rect.MakeLTRB(tx - 210, cy_ - 190, tx + 210, cy_ + 190), paint((70, 72, 76), ca))
            c.drawRect(skia.Rect.MakeLTRB(tx - 170, cy_ - 150, tx + 170, cy_ + 150), paint((210, 214, 218), ca))
            add_glow(c, tx, cy_ + 120, 700, (255, 236, 200), 0.35 * ca)


class TariffBar(It):
    """The 2025 peak at true scale: a container whose LENGTH is the money (the goods box is $100 long). It runs out
    from the left between t_in and t_full; from t_ghost it fades to a dashed outline (no type on it)."""
    z = 22

    def __init__(self, x0, y0, length, h, rgb, t_in, t_full, t_ghost=None):
        super().__init__(t_in, None, None, True)
        self.x0, self.y0, self.length, self.h, self.rgb = x0, y0, length, h, rgb
        self.t_full, self.t_ghost = t_full, t_ghost

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 400, self.y0 - 400, self.x0 + self.length + 400, self.y0 + self.h + 400)

    def cues(self):
        return [("slide", self.t_in, 0.3, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ease_out_cubic(ramp(t, self.t_in, max(0.05, self.t_full - self.t_in)))
        L = self.length * u
        g = 0.0 if self.t_ghost is None else ease_in_out(ramp(t, self.t_ghost, 0.5))
        a = 1 - g
        if a > 0.01:
            container(c, res, self.x0, self.y0, self.x0 + max(L, 60), self.y0 + self.h, self.rgb, a, shadow="soft")
        if g > 0:
            p = paint(self.rgb, 0.75 * g, stroke=22)
            p.setPathEffect(skia.DashPathEffect.Make([70.0, 50.0], 0))
            c.drawRect(skia.Rect.MakeXYWH(self.x0, self.y0, self.length, self.h), p)


class OpenTop(It):
    """An open-top container seen from above, its tarpaulin rolled back on sacks of grey-brown rare-earth ore."""
    z = 20

    def __init__(self, x0, y0, x1, y1, t_in, t_open):
        super().__init__(t_in, None, None, True)
        self.r, self.t_open = (x0, y0, x1, y1), t_open
        rng = np.random.default_rng(11)
        self.sacks = []
        w, h = x1 - x0, y1 - y0
        nx, ny = 6, 2
        for i in range(nx):
            for j in range(ny):
                self.sacks.append((x0 + 150 + (i + 0.5) * (w - 300) / nx + rng.uniform(-30, 30),
                                   y0 + 150 + (j + 0.5) * (h - 300) / ny + rng.uniform(-25, 25), rng.uniform(-12, 12)))

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 400, y0 - 400, x1 + 400, y1 + 500)

    def cues(self):
        return [("slide", self.t_open, 0.35, {})]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.r
        rgb = BOX["teal"]
        c.drawRect(skia.Rect.MakeLTRB(x0 + 60, y0 + 120, x1 + 60, y1 + 120), paint((0, 0, 0), 0.55 * a, blur=40))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(shade(rgb, 0.6), a))
        c.drawRect(skia.Rect.MakeLTRB(x0 + 90, y0 + 90, x1 - 90, y1 - 90), paint((30, 28, 26), a))
        for sx, sy, rot in self.sacks:
            c.save(); c.translate(sx, sy); c.rotate(rot)
            c.drawRRect(rrect(-200, -170, 200, 170, 80), paint((0, 0, 0), 0.5 * a, blur=20))
            c.drawRRect(rrect(-190, -160, 190, 160, 70), rad(-40, -50, 260, [(196, 186, 160), (150, 138, 112), (96, 88, 72)]))
            c.drawCircle(0, -120, 36, paint((120, 108, 84), a))
            c.restore()
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(shade(rgb, 0.45), a, stroke=70))
        u = ease_in_out(ramp(t, self.t_open, 0.6))                 # the tarp rolls back to the right end
        tx0 = x0 + 90 + (x1 - x0 - 180) * u * 0.86
        if tx0 < x1 - 90:
            c.drawRect(skia.Rect.MakeLTRB(tx0, y0 + 90, x1 - 90, y1 - 90), lin(tx0, 0, tx0 + 120, 0, [(40, 60, 90), (70, 96, 130), (40, 60, 90)], None, skia.TileMode.kRepeat))
        c.drawRRect(rrect(tx0 - 70, y0 + 60, tx0 + 70, y1 - 60, 60), lin(tx0 - 70, 0, tx0 + 70, 0, [(30, 44, 70), (110, 140, 180), (30, 44, 70)]))


class Barrier(It):
    """A boom barrier seen from above: post with an amber lamp and a red-and-white striped arm that swings from
    angle a0 to a1 (degrees) at t_turn."""
    z = 40

    def __init__(self, x, y, length, a0, a1, t_turn, t_in=-5.0, w=110):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.length, self.a0, self.a1, self.t_turn, self.w = x, y, length, a0, a1, t_turn, w

    def bounds(self, res):
        r = self.length + 500
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("click", self.t_turn, 0.4, {})] if self.t_turn is not None and self.t_turn > 0 else []

    def ang(self, t):
        if self.t_turn is None:
            return self.a0
        return self.a0 + (self.a1 - self.a0) * ease_in_out(ramp(t, self.t_turn, 0.7))

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        x, y, L, w = self.x, self.y, self.length, self.w
        c.save(); c.translate(x, y); c.rotate(self.ang(t))
        c.drawRect(skia.Rect.MakeLTRB(40, -w / 2 + 70, L + 40, w / 2 + 70), paint((0, 0, 0), 0.5 * a, blur=26))
        c.drawRRect(rrect(0, -w / 2, L, w / 2, w / 2), paint(WHITE, a))
        n = int(L / 260)
        for i in range(n):
            if i % 2 == 0:
                c.drawRect(skia.Rect.MakeLTRB(i * L / n, -w / 2, (i + 1) * L / n, w / 2), paint(RED, a))
        c.restore()
        c.drawRect(skia.Rect.MakeLTRB(x - 150, y - 150, x + 170, y + 170), paint((0, 0, 0), 0.6 * a, blur=30))
        c.drawRRect(rrect(x - 140, y - 140, x + 140, y + 140, 30), paint((228, 228, 220), a))
        c.drawRRect(rrect(x - 140, y - 140, x + 140, y + 140, 30), paint((90, 90, 90), a, stroke=14))


class EV(It):
    """An electric car seen from above (a plain body, glass, wheels peeking out, a charge flap with a bolt)."""
    z = 20

    def __init__(self, x, y, L, t_in):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.L = x, y, L

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.L, self.y - self.L, self.x + self.L, self.y + self.L)

    def cues(self):
        return [("pop", self.t_in, 0.3, {})] if self.t_in > 0 else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.3)
        if a <= 0.01:
            return
        L = self.L
        W = L * 0.44
        x, y = self.x, self.y
        dx = (1 - ease_out_cubic(ramp(t, self.t_in, 0.5))) * -600 if self.t_in > 0 else 0
        c.save(); c.translate(x + dx, y)
        for wx in (-0.32, 0.32):
            for wy in (-1, 1):
                c.drawRRect(rrect(wx * L - L * 0.09, wy * W / 2 - W * 0.12, wx * L + L * 0.09, wy * W / 2 + W * 0.12, 30), paint((16, 16, 18), a))
        c.drawRRect(rrect(-L / 2 + 40, -W / 2 + 90, L / 2 + 40, W / 2 + 90, W * 0.4), paint((0, 0, 0), 0.55 * a, blur=40))
        c.drawRRect(rrect(-L / 2, -W / 2, L / 2, W / 2, W * 0.42), lin(0, -W / 2, 0, W / 2, [(220, 226, 232), (250, 252, 255), (170, 178, 188)]))
        c.drawRRect(rrect(-L * 0.18, -W * 0.36, L * 0.22, W * 0.36, W * 0.2), paint((30, 40, 54), a))
        c.drawRRect(rrect(-L * 0.12, -W * 0.30, L * 0.16, W * 0.30, W * 0.16), lin(-L * 0.1, 0, L * 0.2, 0, [(50, 66, 88), (24, 32, 44)]))
        c.drawRRect(rrect(-L * 0.44, -W * 0.34, -L * 0.36, W * 0.34, 20), paint((255, 236, 200), 0.9 * a))
        bx, by = L * 0.36, -W * 0.18
        c.drawCircle(bx, by, W * 0.16, paint((46, 204, 113), a))
        pth = skia.Path()
        s = W * 0.11
        pth.moveTo(bx + 0.2 * s, by - 1.0 * s); pth.lineTo(bx - 0.5 * s, by + 0.15 * s); pth.lineTo(bx + 0.05 * s, by + 0.15 * s)
        pth.lineTo(bx - 0.2 * s, by + 1.0 * s); pth.lineTo(bx + 0.5 * s, by - 0.15 * s); pth.lineTo(bx - 0.05 * s, by - 0.15 * s); pth.close()
        c.drawPath(pth, paint((255, 255, 255), a))
        c.restore()


class Clipboard(It):
    """The tally clerk's clipboard on the asphalt: hardboard, a steel clip, a sheet with the joint statement (a
    recreation: header, grey rows, and the statement's own words, highlighted on cue)."""
    z = 25

    def __init__(self, x, y, w, h, t_in, t_hi, quote_lines, rot=-2.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.t_hi, self.q, self.rot = x, y, w, h, t_hi, quote_lines, rot

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h, self.x + self.w, self.y + self.h)

    def cues(self):
        return [("slide", self.t_in, 0.35, {}), ("marker", self.t_hi, 0.4, {})] if self.t_in > 0 else [("marker", self.t_hi, 0.4, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        w, h = self.w, self.h
        dy = (1 - ease_out_cubic(ramp(t, self.t_in, 0.45))) * 500 if self.t_in > 0 else 0
        c.save(); c.translate(self.x, self.y + dy); c.rotate(self.rot)
        c.drawRRect(rrect(-w / 2 + 50, -h / 2 + 110, w / 2 + 50, h / 2 + 110, 60), paint((0, 0, 0), 0.6 * a, blur=60))
        c.drawRRect(rrect(-w / 2, -h / 2, w / 2, h / 2, 60), lin(0, -h / 2, 0, h / 2, [(122, 86, 54), (98, 66, 40)]))
        px0, py0, px1, py1 = -w / 2 + 110, -h / 2 + 260, w / 2 - 110, h / 2 - 110
        c.drawRect(skia.Rect.MakeLTRB(px0, py0, px1, py1), paint(PAPER, a))
        c.drawRect(skia.Rect.MakeLTRB(px0, py0, px1, py1), lin(px0, py0, px1, py1, [(255, 255, 255, 30), (0, 0, 0, 0), (60, 50, 30, 30)]))
        c.drawRRect(rrect(-w * 0.2, -h / 2 + 60, w * 0.2, -h / 2 + 330, 40), lin(0, -h / 2 + 60, 0, -h / 2 + 330, [(220, 224, 228), (140, 146, 152)]))
        c.drawRRect(rrect(-w * 0.2, -h / 2 + 60, w * 0.2, -h / 2 + 330, 40), paint((80, 84, 90), a, stroke=12))
        ix = px0 + 130
        dtext(c, res, "JOINT STATEMENT", ix, py0 + 300, 200, "head", paint(INK, 0.95 * a), 0.03)
        dtext(c, res, F.ANN_TXT, px1 - 130, py0 + 300, 150, "noteb", paint(INK_M, 0.95 * a), 0.04, "right")
        grey_rows(c, ix, px1 - 130, py0 + 500, 2, 110, a, (120, 118, 112), 44, seed=3)
        qy = py0 + 920
        qs = 222
        hi = ease_out_cubic(ramp(t, self.t_hi, 0.6))
        for k, ln in enumerate(self.q):
            yy = qy + k * qs * 1.22
            if hi > 0:
                lw = tw(res, ln, qs, "noteb", 0.0)
                c.drawRect(skia.Rect.MakeLTRB(ix - 26, yy - qs * 0.86, ix - 26 + (lw + 52) * min(1.0, hi * len(self.q) - k), yy + qs * 0.2),
                           paint((255, 214, 64), 0.82 * a))
            dtext(c, res, ln, ix, yy, qs, "noteb", paint(INK, 0.97 * a), 0.0)
        grey_rows(c, ix, px1 - 130, qy + len(self.q) * qs * 1.22 - 40, 1, 110, a, (120, 118, 112), 44, seed=5)
        c.restore()


class Carton(It):
    """A cardboard carton (goods) seen from above, packing tape across, with a shop price tag tied to it. The tag's
    price bar has a red TARIFF slice that lights at t_red; from t_seal a yellow bolt seal locks it and frost creeps
    over the slice (frozen)."""
    z = 25

    def __init__(self, x, y, w, h, t_in, t_red, t_seal):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.w, self.h, self.t_red, self.t_seal = x, y, w, h, t_red, t_seal
        tgx, tgy = x + w * 0.05, y + h * 0.1
        self.tag = (tgx - 1150, tgy - 520, tgx + 1150, tgy + 520)     # the tag's rectangle (world)
        tx0, ty0, tx1, ty1 = self.tag
        self.bar = (tx0 + 380, ty0 + 520, tx1 - 170, ty0 + 800)        # the price bar on the tag
        self.split = self.bar[0] + (self.bar[2] - self.bar[0]) * 0.62  # where the tariff slice starts (illustration)

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h, self.x + self.w, self.y + self.h)

    def cues(self):
        return [("pop", self.t_red, 0.3, {}), ("click", self.t_seal, 0.5, {})]

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.25)
        if a <= 0.01:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        x0, y0, x1, y1 = x - w / 2, y - h / 2, x + w / 2, y + h / 2
        c.drawRect(skia.Rect.MakeLTRB(x0 + 60, y0 + 120, x1 + 60, y1 + 120), paint((0, 0, 0), 0.6 * a, blur=50))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), lin(x0, y0, x1, y1, [(196, 150, 96), KRAFT, (150, 108, 62)]))
        c.drawLine(x0, y, x1, y, paint(KRAFT_D, 0.7 * a, stroke=10))
        c.drawRect(skia.Rect.MakeLTRB(x0, y - 110, x1, y + 110), paint((214, 182, 130), 0.55 * a))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(KRAFT_D, 0.9 * a, stroke=26))
        tx0, ty0, tx1, ty1 = self.tag
        hole = (tx0 + 170, (ty0 + ty1) / 2)
        c.drawLine(hole[0], hole[1], x0 + 200, y0 + 80, paint((230, 226, 214), 0.9 * a, stroke=14))
        c.save(); c.rotate(-3.0)
        tp = skia.Path()
        tp.moveTo(tx0 + 300, ty0); tp.lineTo(tx1, ty0); tp.lineTo(tx1, ty1); tp.lineTo(tx0 + 300, ty1); tp.lineTo(tx0, (ty0 + ty1) / 2); tp.close()
        c.save(); c.translate(40, 90); c.drawPath(tp, paint((0, 0, 0), 0.55 * a, blur=40)); c.restore()
        c.drawPath(tp, paint((250, 248, 240), a))
        c.drawPath(tp, paint((200, 196, 186), a, stroke=12))
        c.drawCircle(*hole, 60, paint((40, 36, 30), a))
        c.drawCircle(*hole, 60, paint((200, 196, 186), a, stroke=12))
        dtext(c, res, "PRICE", tx0 + 380, ty0 + 330, 230, "head", paint(INK, 0.95 * a), 0.06)
        bx0, by0, bx1, by1 = self.bar
        c.drawRect(skia.Rect.MakeLTRB(bx0, by0, self.split, by1), paint((70, 74, 80), a))
        r = ramp(t, self.t_red, 0.3)
        c.drawRect(skia.Rect.MakeLTRB(self.split, by0, bx1, by1), paint(mix((170, 170, 170), RED, r), a))
        if r > 0:
            dtext(c, res, "TARIFF", (self.split + bx1) / 2, by1 + 190, 160, "noteb", paint(INK_RED, r * a), 0.06, "center")
        dtext(c, res, "GOODS", (bx0 + self.split) / 2, by1 + 190, 160, "noteb", paint(INK_M, a), 0.06, "center")
        fz = ease_in_out(ramp(t, self.t_seal + 0.15, 0.8))
        if fz > 0:                                                   # frost over the tariff slice
            rng = np.random.default_rng(5)
            c.drawRect(skia.Rect.MakeLTRB(self.split, by0, bx1, by1), paint((214, 236, 255), 0.42 * fz * a))
            for _ in range(26):
                fx = float(rng.uniform(self.split + 20, bx1 - 20)); fy = float(rng.uniform(by0 + 20, by1 - 20))
                rr = float(rng.uniform(18, 46)) * fz
                for k in range(3):
                    an = k * math.pi / 3 + float(rng.uniform(0, 1))
                    c.drawLine(fx - rr * math.cos(an), fy - rr * math.sin(an), fx + rr * math.cos(an), fy + rr * math.sin(an),
                               paint((240, 250, 255), 0.85 * fz * a, stroke=6))
        c.restore()
        if t >= self.t_seal:                                        # the bolt seal snaps shut over the slice
            u = ramp(t, self.t_seal, 0.18)
            sx, sy = (self.split + bx1) / 2 + 30, by0 - 40
            dyy = (1 - ease_out_back(u, 1.6)) * -360
            c.save(); c.translate(sx, sy + dyy); c.rotate(-12); c.scale(1.6, 1.6)
            c.drawRect(skia.Rect.MakeLTRB(-30, -30, 50, 470), paint((0, 0, 0), 0.5, blur=20))
            c.drawRRect(rrect(-24, 0, 24, 420, 20), lin(-24, 0, 24, 0, [(120, 126, 132), (226, 230, 234), (110, 114, 120)]))
            c.drawRRect(rrect(-120, -150, 120, 40, 40), paint((0, 0, 0), 0.5, blur=24))
            c.drawRRect(rrect(-115, -160, 115, 30, 40), lin(0, -160, 0, 30, [(255, 222, 70), (236, 176, 20)]))
            dtext(c, res, "SEALED", 0, -38, 74, "noteb", paint(INK, 0.9), 0.04, "center")
            c.restore()


class ChipBox(It):
    """A container of advanced chips held at the gate: a dark grey box with a chip glyph and HOLD stencilled."""
    z = 20

    def __init__(self, x0, y0, x1, y1, t_in, t_hold):
        super().__init__(t_in, None, None, True)
        self.r, self.t_hold = (x0, y0, x1, y1), t_hold

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 400, y0 - 400, x1 + 400, y1 + 500)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t, 0.2)
        if a <= 0.01:
            return
        x0, y0, x1, y1 = self.r
        container(c, res, x0, y0, x1, y1, (58, 64, 72), a, shadow="soft")
        cx_, cy_ = x0 + (x1 - x0) * 0.24, (y0 + y1) / 2
        s = (y1 - y0) * 0.5
        c.drawRRect(rrect(cx_ - s / 2, cy_ - s / 2, cx_ + s / 2, cy_ + s / 2, s * 0.08), paint((26, 28, 30), a))
        c.drawRRect(rrect(cx_ - s * 0.3, cy_ - s * 0.3, cx_ + s * 0.3, cy_ + s * 0.3, s * 0.05), paint((120, 210, 160), a, stroke=s * 0.04))
        for k in range(5):
            o = -s * 0.36 + k * s * 0.18
            for (ax, ay, bx, by) in ((cx_ + o, cy_ - s / 2, cx_ + o, cy_ - s * 0.62), (cx_ + o, cy_ + s / 2, cx_ + o, cy_ + s * 0.62),
                                     (cx_ - s / 2, cy_ + o, cx_ - s * 0.62, cy_ + o), (cx_ + s / 2, cy_ + o, cx_ + s * 0.62, cy_ + o)):
                c.drawLine(ax, ay, bx, by, paint((196, 196, 190), a, stroke=s * 0.04))


class Beacon(It):
    """An amber rotating beacon on the gate post: off until t_on, then a beam sweeps round (and pulses)."""
    z = 60

    def __init__(self, x, y, t_on, dur):
        super().__init__(-5.0, None, None, True)
        self.x, self.y, self.t_on, self.dur = x, y, t_on, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 2600, self.y - 2600, self.x + 2600, self.y + 2600)

    def cues(self):
        return [("riser", self.t_on - 0.1, 0.25, {"dur": 0.8})]

    def draw(self, c, res, t):
        x, y = self.x, self.y
        on = ramp(t, self.t_on, 0.25)
        c.drawCircle(x + 40, y + 60, 150, paint((0, 0, 0), 0.6, blur=30))
        c.drawCircle(x, y, 140, paint((50, 50, 54), 1.0))
        c.drawCircle(x, y, 100, rad(x - 30, y - 30, 140, [mix((120, 80, 30), AMBER_L, on), mix((90, 60, 20), AMBER, on)]))
        if on > 0:
            ang = (t - self.t_on) * 2 * math.pi * 1.4
            beam = skia.Path()
            beam.moveTo(x, y)
            r = 2300
            beam.lineTo(x + r * math.cos(ang - 0.28), y + r * math.sin(ang - 0.28))
            beam.lineTo(x + r * math.cos(ang + 0.28), y + r * math.sin(ang + 0.28))
            beam.close()
            p = rad(x, y, r, [(255, 190, 80, int(150 * on)), (255, 170, 50, int(50 * on)), (255, 160, 40, 0)])
            p.setBlendMode(skia.BlendMode.kScreen)
            c.drawPath(beam, p)
            add_glow(c, x, y, 900, AMBER, (0.55 + 0.25 * math.sin(ang * 2)) * on)


class Arrow(It):
    """A yellow road arrow painted on the asphalt between two clusters (drawn on along its path)."""
    z = -40

    def __init__(self, pts, t_in, dur=0.5, w=90):
        super().__init__(t_in, None, None, False)
        self.pts, self.dur, self.w = pts, dur, w
        p = skia.Path()
        p.moveTo(*pts[0])
        if len(pts) == 3:
            p.quadTo(*pts[1], *pts[2])
        else:
            for q in pts[1:]:
                p.lineTo(*q)
        self.path = p
        self.len = skia.PathMeasure(p, False).getLength()

    def bounds(self, res):
        r = self.path.computeTightBounds()
        return skia.Rect.MakeLTRB(r.left() - 400, r.top() - 400, r.right() + 400, r.bottom() + 400)

    def draw(self, c, res, t):
        u = 1.0 if self.t_in <= 0 else ease_in_out(ramp(t, self.t_in, self.dur))
        if u <= 0:
            return
        pm = skia.PathMeasure(self.path, False)
        seg = skia.Path()
        pm.getSegment(0, self.len * u, seg, True)
        p = paint(PAINT_Y, 0.55, stroke=self.w)
        p.setStrokeCap(skia.Paint.kButt_Cap)
        p.setPathEffect(skia.DashPathEffect.Make([320.0, 200.0], 0))
        c.drawPath(seg, p)
        if u >= 0.98:
            pos, tan = pm.getPosTan(self.len)
            ax, ay = pos.x(), pos.y()
            dx, dy = tan.x(), tan.y()
            hw, hl = self.w * 2.4, self.w * 3.6
            hp = skia.Path()
            hp.moveTo(ax + dx * hl * 0.4, ay + dy * hl * 0.4)
            hp.lineTo(ax - dx * hl * 0.6 - dy * hw, ay - dy * hl * 0.6 + dx * hw)
            hp.lineTo(ax - dx * hl * 0.6 + dy * hw, ay - dy * hl * 0.6 - dx * hw)
            hp.close()
            c.drawPath(hp, paint(PAINT_Y, 0.6))


class PhotoPrint(It):
    """A real photo as a print taped to the asphalt (white border, shadow, two strips of tape)."""
    z = 18

    def __init__(self, key, x, y, w, rot=-1.5, t_in=-5.0, src=None, aspect=1.5):
        super().__init__(t_in, None, None, False)
        self.key, self.x, self.y, self.w, self.rot, self.src, self.aspect = key, x, y, w, rot, src, aspect

    def bounds(self, res):
        r = self.w
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def draw(self, c, res, t):
        a = self.fade(t) * self.appear(t)
        if a <= 0.01:
            return
        img = load_img(res, f"photo_{self.key}", self.src, int(min(2400, max(600, 2400 * res.scale / 0.28))))
        w = self.w
        h = w * img.height() / img.width()
        b = 0.03 * w
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        c.drawRect(skia.Rect.MakeLTRB(-w / 2 - b + 40, -h / 2 - b + 90, w / 2 + b + 40, h / 2 + b + 90), paint((0, 0, 0), 0.6 * a, blur=50))
        c.drawRect(skia.Rect.MakeLTRB(-w / 2 - b, -h / 2 - b, w / 2 + b, h / 2 + b), paint((240, 238, 230), a))
        ip = skia.Paint(AntiAlias=True)
        ip.setAlphaf(a)
        c.drawImageRect(img, skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), SAMPLING, ip)
        for sx in (-0.42, 0.42):
            c.save(); c.translate(sx * w, -h / 2 - b * 0.4); c.rotate(-8 if sx < 0 else 7)
            c.drawRect(skia.Rect.MakeLTRB(-170, -55, 170, 55), paint((236, 230, 200), 0.75 * a))
            c.restore()
        c.restore()


class Badge(It):
    """The MONEY NEWS badge: a red bar with white condensed caps, world-anchored at the top of the hook."""
    z = 72

    def __init__(self, text, x0, y0, size, t_in=-5.0, rgb=RED):
        super().__init__(t_in, None, None, False)
        self.text, self.x0, self.y0, self.size, self.rgb = text, x0, y0, size, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 800, self.y0 - 800, self.x0 + 4000, self.y0 + 1200)

    def draw(self, c, res, t):
        s = self.size
        w = tw(res, self.text, s, "head", 0.08) + s * 0.8
        h = s * 1.3
        x0, y0 = self.x0, self.y0
        c.drawRect(skia.Rect.MakeLTRB(x0 + 20, y0 + 40, x0 + w + 20, y0 + h + 40), paint((0, 0, 0), 0.55, blur=s * 0.15))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + w, y0 + h), paint(self.rgb, 1.0))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + w, y0 + h * 0.12), paint((255, 255, 255), 0.18))
        dtext(c, res, self.text, x0 + s * 0.4, y0 + h / 2 + cap_h(res, "head", s) / 2, s, "head", paint((255, 255, 255), 1.0), 0.08)


# ------------------------------------------------------------------ frame furniture
class Band(Item):
    """Bottom (top=False): from y down, the asphalt again (world-anchored), darkened, so the captions and the fixed
    lines sit on the ground and nothing of the story shows through. Top (top=True): a dark fade (the player's icons)."""
    z = 95

    def __init__(self, y, top, soft=0.022):
        super().__init__(-5.0, None, None, False)
        self.y, self.top, self.soft = y, top, soft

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
        pp = skia.Paint(AntiAlias=True)
        pp.setAlphaf(0.62)
        tile_rect(c, tex(res, "asphalt", 1024), res.view, BOARD.ASPH_W, 0, 0, pp)
        c.restore()
        if not self.top:
            c.drawRect(r, lin(0, y0, 0, H, [(0, 0, 0, 60), (0, 0, 0, 40), (0, 0, 0, 160)], [0.0, 0.3, 1.0]))
        else:
            c.drawRect(r, paint((0, 0, 0), 0.4))
        mk = lin(0, y0, 0, y1, [(0, 0, 0, 0), (0, 0, 0, 255)])
        mk.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(0, min(y0, y1), W, max(y0, y1)), mk)
        c.restore()
        c.restore()


class Disclaimer(Item):
    """The fixed lines just under the scene, all film long."""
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
            dtext(c, res, s, x, y, fs, "note", paint((214, 220, 228), 0.92), 0.03, "center")
        c.restore()


# ------------------------------------------------------------------ build
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    res0 = doc.res()
    look = dict(board="asphalt.png", bg=BG, grade=(1.02, 1.0, 0.99), grain=0.02, glow=0.3, vignette=0.6, curve=0.22, dim=DIM)
    film = Film(dur, fps=30, look=look)
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                       # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add = film.add
    film._frames = []
    film._labels = []

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.24, zmax=1.6, radius=None):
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

    world = Terminal()
    film.items[film.items.index(film.board)] = world
    film.board = world
    hold0 = math.ceil((dur - 0.6) * 30) / 30                     # the last 0.6 s hold the frame-0 key

    # ------------------------------------------------------------ word times
    t1_six, t1_truce = W(1, "six"), W(1, "truce")
    t2_end, t2_jan = W(2, "end"), W(2, "January")
    t3_now, t3_july, t3_one, t3_days = W(3, "Now"), W(3, "July"), W(3, "one"), W(3, "days")
    t4_twenty, t4_tariffs, t4_reached, t4_one = W(4, "twenty"), W(4, "tariffs"), W(4, "reached"), W(4, "one")
    t5_keeps, t5_low = W(5, "keeps"), W(5, "low")
    t6_eases, t6_rare, t6_elec = W(6, "eases"), W(6, "rare"), W(6, "electric")
    t7_wash, t7_avoids, t7_disr = W(7, "Washington"), W(7, "avoids"), W(7, "disruption")
    t8_tariffs, t8_import, t8_often, t8_prices = W(8, "tariffs"), W(8, "import"), W(8, "often"), W(8, "prices")
    t9_frozen, t9_jump, t9_july = W(9, "Frozen"), W(9, "jump"), W(9, "July")
    t10_risk, t10_cong, t10_passed, t10_chip = W(10, "risk"), W(10, "Congress"), W(10, "passed"), W(10, "chip")
    t11_beij, t11_warned, t11_counter = W(11, "Beijing"), W(11, "warned"), W(11, "countermeasures")
    t12_truce, t12_holds = W(12, "truce"), W(12, "holds")

    # ============================================================ the ground: floodlights, ship, stacks, lane arrows
    for x, y, k in [(0, -1500, 1.0), (0, 6100, 1.0), (0, 16000, 1.0), (0, 22600, 0.9), (XQ + 450, 3300, 0.9), (XQ + 450, 12800, 0.9),
                    (XQ + 450, 20500, 0.9), (XR + 2300, 4600, 0.8), (XR + 2300, 15400, 0.8), (XR + 2300, 23000, 0.8)]:
        add(Flood(x, y, k=k))
    add(Ship(-9800.0, -5000.0, -3800.0, 25500.0))
    add(Stacks(XR + 2700, -3200, 3, 44, seed=4))
    add(Stacks(XL - 1800, -4200, 2, 5, seed=8))
    add(Stacks(XL - 1800, 23400, 2, 4, seed=9))
    add(Stacks(XR - 1500, 22800, 3, 4, seed=10))

    # ============================================================ A: the hook (frame 0, lines 1 and 12)
    xa = XL
    add(Badge("MONEY NEWS", xa - 1650, TA - 470, 220))
    lab(F.ANN_TXT, xa + 1650, TA - 230, 190, "noteb", "mute", align="right", track=0.06)
    lab("US\u2013CHINA TARIFF TRUCE", xa, TA + 330, 330, "head", "white", track=0.04, max_w=3300)
    for i, rgb in enumerate(("blue", "rust", "teal")):
        add(Box(xa - 1600, TA + 620 + i * 560, xa + 1600, TA + 1120 + i * 560, BOX[rgb]))
    y_big = TA + 3250
    big = lab(F.MONTHS_TXT.split()[0], xa - 520, y_big, 1500, "fig", "yellow", align="center", track=0.0, paint_=True)
    big_w = big.width(res0)
    big.shine = t1_six - 0.1
    xm = xa - 520 + big_w / 2 + 120
    mo = lab("MONTHS", xm, y_big - 760, 560, "fig", "yellow", align="left", track=0.01, paint_=True, max_w=(xa + 1700) - xm)
    mo.shine = t1_six + 0.15
    tj = lab("TO " + F.NEW_END_TXT, xm, y_big - 220, 300, "head", "white", align="left", track=0.03, max_w=(xa + 1700) - xm)
    tj.shine = t1_truce
    lab("ADDED TO THE TRUCE", xm, y_big + 60, 200, "noteb", "mute", align="left", track=0.03, max_w=(xa + 1700) - xm)
    lab("WHAT IT MEANS FOR PRICES?", xa, y_big + 640, 320, "head", "white", track=0.03, max_w=3300)
    lab("ANNOUNCED " + F.ANN_TXT + "  \u00b7  CHINA CONFIRMED " + F.CONF_TXT, xa, y_big + 960, 160, "note", "mute",
        track=0.04, max_w=3300)
    a_bot = y_big + 1000

    # ============================================================ B: the old end date (line 2) and the new one (line 3)
    xb = XL
    add(Arrow([(XL + 1900, a_bot + 450), (XL + 2050, (a_bot + TB) / 2), (XL + 1900, TB - 350)], E(1) - 0.2, 0.5))
    lab("SET IN BUSAN, SOUTH KOREA, LATE " + str(F.BUSAN_YEAR) + "  \u00b7  EXTENDED ONCE BEFORE", xb, TB + 160, 170, "note", "mute",
        t_in=L(2) - 0.1, track=0.03, max_w=3300)
    add(Box(xb - 1650, TB + 380, xb + 1650, TB + 1620, BOX["white"], t_in=L(2) - 0.25))
    add(Stencil("TRUCE WAS DUE TO END", xb, TB + 700, 190, t_in=L(2) - 0.1, rgb=(40, 44, 50), max_w=3000))
    old = lab(F.OLD_END_TXT, xb, TB + 1390, 560, "fig", "ink", t_in=L(2) - 0.1, t_land=t2_jan, track=0.01, max_w=3000)
    ob = old.box(res0)
    add(Strike(ob[0] - 60, (ob[1] + ob[3]) / 2, ob[2] + 60, t3_now - 0.05))
    lab("NOW", xb - 1650, TB + 2350, 300, "head", "white", align="left", t_in=t3_now, track=0.04)
    lab(F.NEW_END_TXT, xb + 1650, TB + 2350, 560, "fig", "yellow", align="right", t_in=t3_now, t_land=t3_july, track=0.01,
        paint_=True, max_w=2500)

    # ============================================================ C: the calendar yard (line 3)
    yard = add(Yard(t3_july + 0.02, t3_days - 0.05, t3_days + 0.1))
    hy = TC + 600
    n181 = lab(F.DAYS_TXT, XL - 1650, hy + 200, 900, "fig", "yellow", align="left", t_in=t3_july - 0.1, t_land=t3_one,
               track=0.0, paint_=True)
    n_w = n181.width(res0)
    lab("MORE DAYS", XL - 1650 + n_w + 120, hy - 160, 380, "head", "white", align="left", t_in=t3_one, track=0.03,
        max_w=3300 - n_w - 120)
    lab("1 BOX = 1 DAY  \u00b7  " + F.RANGE_TXT, XL - 1650 + n_w + 120, hy + 160, 175, "noteb", "mute", align="left",
        t_in=t3_july - 0.1, track=0.03, max_w=3300 - n_w - 120)
    for k, dn in enumerate("MTWTFSS"):
        add(Stencil(dn, YARD_X0 + k * (CELL_W + GAP_X) + CELL_W / 2, YARD_Y0 - 90, 150, t_in=t3_july - 0.1, rgb=(200, 204, 210),
                    track=0.0))
    first_row = {}
    for k, d in enumerate(F.DAYS):
        first_row.setdefault(d.month, k // 7)
    names = {1: "JAN", 2: "FEB", 3: "MAR", 4: "APR", 5: "MAY", 6: "JUN", 7: "JUL"}
    for m_, row in first_row.items():
        yy = YARD_Y0 + row * (CELL_H + GAP_Y) + CELL_H * 0.85
        lab(names[m_], YARD_X0 - 70, yy, 185, "noteb", "mute", align="right", rgb=shade(MONTH_RGB[m_], 1.5),
            t_in=yard.t_row(row) - 0.05, track=0.04, rise=False)
    yard_bot = YARD_Y0 + YARD_H

    # ============================================================ D: the 2025 peak at true scale (lines 4, 5)
    xd = XL
    add(Arrow([(XL + 1900, yard_bot + 300), (XL + 2050, (yard_bot + TD) / 2), (XL + 1900, TD - 300)], E(3) - 0.2, 0.45))
    lab(str(F.PEAK_YEAR) + " PEAK", xd - 1650, TD + 330, 330, "head", "red", align="left", t_in=L(4) - 0.1, track=0.04)
    lab("US TARIFFS ON CHINESE IMPORTS", xd - 1650, TD + 620, 205, "noteb", "white", align="left", t_in=L(4) - 0.1, track=0.03,
        max_w=3300)
    pk = lab(F.PEAK_TXT, xd + 1650, TD + 1560, 860, "fig", "red", align="right", t_in=L(4) - 0.1, t_land=t4_one, track=0.0)
    lab("AS HIGH AS", xd + 1650 - pk.width(res0) - 90, TD + 1560 - 80, 190, "noteb", "mute", align="right", t_in=t4_one,
        track=0.04)
    unit = 1500.0                                       # $100 of goods = 1,500 world px
    gx0 = xd - 1650
    add(TariffBar(gx0, TD + 1900, unit, 380, BOX["kraft"], L(4) - 0.1, L(4) + 0.15))
    lab("ON " + F.GOODS_TXT + " OF GOODS", gx0 + unit + 110, TD + 2170, 210, "noteb", "white", align="left", t_in=L(4) + 0.05,
        track=0.03, max_w=3300 - unit - 110)
    tb = add(TariffBar(gx0, TD + 2420, unit * F.TARIFF_EXAMPLE / F.GOODS_EXAMPLE, 380, BOX["red"], t4_reached - 0.05, t4_one,
                       t_ghost=t5_keeps - 0.1))
    assert abs(tb.length / unit - 1.45) < 1e-9
    lab("UP TO " + F.TARIFF_TXT + " TARIFF", gx0, TD + 3120, 230, "noteb", "red", align="left", t_in=t4_one, t_land=t4_one,
        track=0.03, t_out=t5_keeps - 0.1)
    lab("ILLUSTRATION ON " + F.GOODS_TXT + "  \u00b7  SOURCE: AP, " + F.dtxt(F.AP_DATE), xd, TD + 3480, 160, "note", "mute",
        t_in=L(4) + 0.3, track=0.04, max_w=3300)
    add(StampBox(["UNDER THE TRUCE:", "TARIFFS KEPT LOW"], xd + 250, TD + 2700, 240, t5_low - 0.25, rgb=PAINT_Y, rot=-5.0))
    d_bot = TD + 3550

    # ============================================================ E: rare earths (line 6)
    xe = XR
    add(Arrow([(XL + 1750, TD + 1700), (0, TD + 1500), (XR - 1750, TD + 1700)], E(5) - 0.15, 0.4))
    lab("RARE EARTHS", xe - 1650, TE + 380, 400, "head", "white", align="left", t_in=L(6) - 0.15, track=0.04)
    add(OpenTop(xe - 1650, TE + 650, xe + 1650, TE + 1850, L(6) - 0.2, t6_eases))
    lab("CHINA'S EXPORT LIMITS", xe - 1650, TE + 2350, 230, "noteb", "white", align="left", t_in=t6_eases, track=0.03)
    lab("EASED", xe - 1650, TE + 2850, 460, "fig", "yellow", align="left", t_in=t6_eases + 0.1, track=0.02, paint_=True)
    add(EV(xe + 900, TE + 3250, 1500, t6_elec - 0.25))
    lab("USED IN", xe - 1650, TE + 3250, 200, "noteb", "mute", align="left", t_in=t6_elec - 0.1, track=0.04)
    lab("ELECTRIC VEHICLES", xe - 1650, TE + 3520, 230, "noteb", "white", align="left", t_in=t6_elec, track=0.03, max_w=1700)

    # ============================================================ F: the joint statement (line 7)
    xf = XR
    add(PhotoPrint("P01", xf - 330, TF + 900, 2550, rot=-1.8, t_in=L(7) - 0.3, src=HERE / "assets" / "prep" / "photos" / "P01.jpg"))
    lab("US TREASURY, WASHINGTON", xf - 330, TF + 1960, 165, "noteb", "mute", t_in=L(7) - 0.1, track=0.05)
    add(Clipboard(xf + 120, TF + 3330, 2900, 2350, t7_wash - 0.1, t7_disr - 0.25,
                  ["\u201c\u2026avoids unnecessary", "disruption to the", "economy\u2026\u201d"], rot=1.2))
    lab("SCOTT BESSENT, US TREASURY SECRETARY  \u00b7  JAMIESON GREER, US TRADE REP.", xf, TF + 4790, 165, "noteb", "white",
        t_in=t7_wash, track=0.02, max_w=3300)
    lab("RECREATION  \u00b7  WORDS FROM THEIR STATEMENT, " + F.ANN_TXT, xf, TF + 5050, 150, "note", "mute", t_in=t7_wash,
        track=0.04, max_w=3300)

    # ============================================================ G: the price tag (lines 8, 9)
    xg = XR
    lab("TARIFF = A TAX ON IMPORTS", xg, TG + 330, 330, "head", "white", t_in=t8_tariffs - 0.1, track=0.03, max_w=3300,
        t_out=E(8) - 0.15)
    lab("PAID BY THE IMPORTER  \u00b7  OFTEN PASSED ON IN PRICES", xg, TG + 620, 190, "noteb", "mute", t_in=t8_often - 0.1,
        track=0.03, max_w=3300, t_out=E(8) - 0.15)
    add(Carton(xg, TG + 1900, 3000, 1900, L(8) - 0.2, t8_prices - 0.1, t9_frozen))
    lab("SOURCE: COUNCIL ON FOREIGN RELATIONS, " + F.CFR_TXT, xg, TG + 3160, 150, "note", "mute", t_in=t8_often, track=0.04,
        max_w=3300, t_out=t9_frozen - 0.1)
    lab("NO NEW TARIFF JUMP", xg, TG + 3400, 330, "head", "white", t_in=t9_jump - 0.15, track=0.03, max_w=3300)
    lab("UNTIL " + F.NEW_END_TXT, xg, TG + 3950, 420, "fig", "yellow", t_in=t9_jump - 0.15, t_land=t9_july, track=0.01,
        paint_=True, max_w=3300)

    # ============================================================ H: the gate (lines 10, 11)
    xh = XR
    lab("THE RISK", xh - 1650, TH + 360, 360, "head", "red", align="left", t_in=L(10) - 0.1, track=0.05)
    add(ChipBox(xh - 1650, TH + 700, xh + 750, TH + 1650, L(10) - 0.2, t10_chip))
    lab("A BOX OF ADVANCED AI CHIPS", xh - 1650, TH + 1900, 170, "note", "mute", align="left", t_in=L(10) - 0.1, track=0.04)
    add(Barrier(xh + 1320, TH + 560, 1150, 90, 90, None, t_in=L(10) - 0.2))
    beacon = add(Beacon(xh + 1320, TH + 560, t11_warned - 0.1, dur))
    add(StampBox(["HOLD"], xh + 50, TH + 1180, 300, t10_chip, rgb=RED, rot=-8.0))
    lab("CONGRESS PASSED LIMITS ON ADVANCED", xh - 1650, TH + 2330, 205, "noteb", "white", align="left", t_in=t10_cong,
        track=0.03, max_w=3300)
    lab("AI CHIP SALES TO CHINA", xh - 1650, TH + 2590, 205, "noteb", "white", align="left", t_in=t10_cong, track=0.03,
        max_w=3300)
    vt = lab(F.VOTE_TXT, xh - 1650, TH + 3150, 480, "fig", "white", align="left", t_in=t10_passed - 0.1, t_land=t10_passed,
             track=0.01)
    lab("HOUSE VOTE  \u00b7  " + F.HOUSE_TXT, xh - 1650 + vt.width(res0) + 110, TH + 3150 - 40, 200, "noteb", "mute", align="left",
        t_in=t10_passed, track=0.03, max_w=3300 - vt.width(res0) - 110)
    lab("BEIJING:", xh - 1650, TH + 3620, 300, "head", "amber", align="left", t_in=t11_beij - 0.05, track=0.04)
    lab("POSSIBLE COUNTERMEASURES", xh - 1650, TH + 3960, 300, "head", "amber", align="left", t_in=t11_counter - 0.1,
        track=0.03, max_w=3300)
    lab("AP, " + F.dtxt(F.AP_DATE), xh - 1650, TH + 4220, 150, "note", "mute", align="left", t_in=t11_counter - 0.1, track=0.04)

    # ============================================================ camera
    boxA = (XL - 1700, TA - 540, XL + 1700, a_bot + 60)
    boxB = (XL - 1700, TB - 60, XL + 1700, TB + 4250)
    boxC = (XL - 1700, TB + 1880, XL + 1700, yard_bot + 60)
    boxCt = (XL - 1700, TB + 1650, XL + 1700, TC + 3400)
    boxD = (XL - 1700, TD - 60, XL + 1700, d_bot + 60)
    boxE = (XR - 1700, TE - 60, XR + 1700, TE + 3650)
    boxF = (XR - 1700, TF - 60, XR + 1700, TF + 5120)
    boxG = (XR - 1700, TG - 60, XR + 1700, TG + 4050)
    boxG9 = (XR - 1700, TG + 900, XR + 1700, TG + 4050)
    boxH = (XR - 1700, TH - 60, XR + 1700, TH + 4300)
    boxWide = (XL - 2300, TA - 400, XR + 2300, TE + 3800)
    z0 = frame(0.0, *boxA, rot=-0.1, strength=0.2, light=(XL, TA + 2400))
    frame(t1_six + 0.1, *boxA, rot=-0.06, k=1.015, strength=0.2, light=(XL, TA + 2400))
    frame(E(1) + 0.02, *boxA, rot=-0.02, k=1.03, strength=0.2, light=(XL, TA + 3000))
    frame(L(2) + 0.3, *boxB, rot=0.08, strength=0.22)
    frame(E(2) + 0.05, *boxB, rot=0.05, k=1.02, strength=0.22)
    frame(t3_july + 0.05, *boxB, rot=0.03, k=1.03, strength=0.22)
    frame(t3_one + 0.05, *boxC, rot=-0.06, strength=0.18)
    frame(E(3) + 0.05, *boxC, rot=-0.08, k=1.02, strength=0.18)
    frame(L(4) + 0.3, *boxD, rot=0.08, strength=0.22)
    frame(t4_one + 0.2, *boxD, rot=0.05, k=1.015, strength=0.22)
    frame(L(5) + 0.15, *boxD, rot=0.03, k=1.02, strength=0.22, light=(XL, TD + 2600))
    frame(E(5) + 0.02, *boxD, rot=0.01, k=1.03, strength=0.22, light=(XL, TD + 2600))
    frame(L(6) + 0.3, *boxE, rot=-0.08, strength=0.22)
    frame(E(6) + 0.05, *boxE, rot=-0.05, k=1.025, strength=0.22)
    frame(L(7) + 0.3, *boxF, rot=0.08, strength=0.22)
    frame(t7_disr + 0.1, *boxF, rot=0.05, k=1.02, strength=0.22, light=(XR, TF + 3300))
    frame(E(7) + 0.05, *boxF, rot=0.04, k=1.03, strength=0.22, light=(XR, TF + 3300))
    frame(L(8) + 0.3, *boxG, rot=-0.08, strength=0.22)
    frame(E(8) + 0.05, *boxG, rot=-0.05, k=1.02, strength=0.22)
    frame(L(9) + 0.3, *boxG9, rot=-0.03, strength=0.22, light=(XR, TG + 2500))
    frame(E(9) + 0.05, *boxG9, rot=0.0, k=1.02, strength=0.22, light=(XR, TG + 2700))
    frame(L(10) + 0.3, *boxH, rot=0.08, strength=0.22)
    frame(E(10) + 0.05, *boxH, rot=0.05, k=1.02, strength=0.22)
    frame(L(11) + 0.25, *boxH, rot=0.02, k=1.035, strength=0.22, light=(XR, TH + 2600))
    frame(E(11) + 0.05, *boxH, rot=0.0, k=1.04, strength=0.22, light=(XR, TH + 2600))
    frame(L(12) + 0.65, *boxWide, rot=-0.06, strength=0.3, radius=0.62 * FH / 0.2, light=(0, TD / 2 + 1500))
    frame(L(12) + 1.1, *boxWide, rot=-0.08, k=1.03, strength=0.3, radius=0.62 * FH / 0.2, light=(0, TD / 2 + 1500))
    t_A = hold0 - 0.06
    frame(t_A, *boxA, rot=-0.1, strength=0.2, light=(XL, TA + 2400))

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert L(12) + 1.25 < t_A < hold[0] - 0.05, ("no room for the loop", L(12), t_A, hold[0])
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

    add(Band(0.655, False))
    add(Band(0.061, True, soft=0.014))
    add(Disclaimer([F.SOURCES_TXT, F.DISCLAIMER_TXT]))

    film.cue("boom", t3_one + 0.02, 0.12)
    film.cue("impact", t4_one + 0.02, 0.15)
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
    film._hits = dict(t0=0.0, l1=E(1) - 0.2, l2=t2_jan + 0.5, l3a=t3_one + 0.1, l3=E(3) - 0.05, l4=t4_one + 0.5,
                      l5=t5_low + 0.4, l6=t6_elec + 0.6, l7=t7_disr + 0.7, l8=t8_prices + 0.4, l9=t9_july + 0.5,
                      l10=t10_chip + 0.6, l11=t11_counter + 0.6, l12=L(12) + 1.0, end=dur - 0.2)
    film._timing_report = T.report()
    film._boxes = dict(A=boxA, B=boxB, C=boxC, Ct=boxCt, D=boxD, E=boxE, F=boxF, G=boxG, G9=boxG9, H=boxH, WIDE=boxWide)
    return film
