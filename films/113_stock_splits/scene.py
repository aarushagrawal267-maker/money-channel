"""113 DOES A STOCK SPLIT MAKE YOU RICHER? NVIDIA'S 10-FOR-1.  Vertical Short (1080x1920) on this film's own board,
THE BROKER'S WINDOW AT NIGHT (make_board.py): a tall old leaded window seen from inside after dark, diamond quarries of
thick dark antique glass in grey lead cames, a street lamp glowing through somewhere behind. On it:

  GOLD LEAF        the sign-writer's lettering on the dark glass (Playfair Display SC, outlined and shaded)
  LIT PANES        cathedral glass lit from behind: AMBER = shares, GREEN = value / the same, OPAL = labels and the
                   table, SMOKE = what is not the measure; figures and words in dark grisaille paint (Big Shoulders)
  THE LEADING      a split is new lead cames run across a lit pane and soldered: the same glass, more pieces
  THE WINDOW       clear glass looking out on the NVIDIA sign (photo, CC BY 2.0): six panes, each later cut into ten

Remake of 071_stock_splits: every figure comes from facts.py (the old spec's constants and asserts, plus checks of
every string shown); script.json fact_notes maps them line by line. Nothing was researched again. Figures appear whole
on their word, or as question marks until spoken; a price that changes is SWAPPED (never rolled through other values).

    left column (x = XL, going down)            right column (x = XR, going down)
                                                C  ONE SHARE (lines 3-6): the amber pane cut 2 x 5, $1,208.88 on
                                                   the opal banner, $120.89 on each piece, the MONDAY OPEN strip
    A  HOOK (frame 0; line 1, end of 13):       B  NVIDIA (line 2): 10-FOR-1 banner, the window on the sign photo
       STOCK SPLIT / RICHER?, two amber panes      (lines 7-8): six panes cut into sixty, YOUR SLICE, SAME COMPANY
       of the same size: 1 share / 10 shares       THE TABLE (lines 9-10): BEFORE | AFTER, shares, price, value
    I  THE LESSON (line 13): JUDGE THE BUSINESS G  DIVIDEND PER SHARE (line 11): the green roundel cut in ten
    H  WHY SPLIT? (line 12): EMPLOYEES,
       INVESTORS

Camera: A -> B -> up to C (three stops) -> down to B's window -> B's table -> G -> left to H -> up to I -> up onto the
frame-0 key of A: the last 0.6 s hold the frame-0 key frame by frame, so the Short loops on the same picture.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. Every cluster is framed between
8.5 % and 64.5 % of the height (clear of the player's top icons, the fixed source line at 68.7 % and the caption band)
and between 6 % and 86 % of the width; CapBand redraws the window below 65.5 %, TopBand above 6.6 %.

Items written here: QuarryBoard, Band, Disclaimer, Letter (gold leaf / paint / cream type: land, fade, write, swap,
question marks, glints), Pane (lit glass with lead cames that are run across it), PhotoWindow, Roundel, GoldFrame.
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
from engine import (SAMPLING, Board, Film, Item, clamp, ease_in_out, ease_out_cubic,  # noqa: E402
                    paint, partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
CREAM = (232, 220, 194)          # small print on the dark glass
CREAM_M = (178, 166, 142)
PAINT = (40, 22, 10)             # grisaille on amber / opal
PAINT_G = (10, 34, 18)           # on green
PAINT_S = (26, 24, 30)           # on smoke
LEAD = (32, 32, 35)
LEAD_HI = (122, 118, 108)
SOLDER = (150, 146, 134)
GLASS_RGB = {"amber": (236, 150, 46), "opal": (228, 214, 186), "green": (64, 168, 98), "smoke": (150, 146, 150)}
GOLD_STOPS = [(255, 244, 200), (240, 198, 92), (196, 138, 36), (252, 222, 138), (168, 112, 30)]
BG = (14, 11, 9)
DIM = (4, 3, 2)

XL, XR = -2300.0, 2300.0         # column centres
BW = 3400.0                      # cluster width
PAD = 150.0
CW = BW - 2 * PAD                # content width (3100)
GAP = 1150.0                     # between clusters in a column
FH = kit.FORMATS["short"]["fh"]
FW = kit.FW
TOP_F, BOT_F = 0.085, 0.645      # a framed cluster sits between 8.5 % and 64.5 % of the height
LEFT_F, RIGHT_F = 0.06, 0.86     # ... and between 6 % and 86 % of the width


# ------------------------------------------------------------------ helpers
def col(rgb, a=1.0):
    return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(255 * clamp(a)))


def lerp(a, b, u):
    return tuple(int(x + (y - x) * u) for x, y in zip(a, b))


_CAP = {}


def cap_h(res, font, size):
    if font not in _CAP:
        f = res.font(font, 1000)
        _CAP[font] = -f.getPath(f.textToGlyphs("H")[0]).computeTightBounds().top() / 1000
    return _CAP[font] * size


def tw(res, text, size, font="gilt", track=0.0):
    return text_width(res, text, size, font, track)


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="left"):
    f = res.font(font, size)
    widths = f.getWidths(f.textToGlyphs(text))
    gap = track * size
    total = sum(widths) + gap * (len(text) - 1)
    x0 = x - total / 2 if align == "center" else x - total if align == "right" else x
    cx = x0
    for i, ch in enumerate(text):
        c.drawString(ch, cx, y, f, p)
        cx += widths[i] + gap
    return total


def pulse_k(pulses, t, dur=0.7, amp=0.07):
    k = 1.0
    for tp in pulses:
        if tp <= t < tp + dur:
            k *= 1 + amp * math.sin(math.pi * (t - tp) / dur)
    return k


def load_img(res, key, path, side):
    if key not in res.imgs:
        im = Image.open(path).convert("RGBA")
        if max(im.size) > side:
            im.thumbnail((side, side), Image.LANCZOS)
        arr = np.ascontiguousarray(np.asarray(im))
        res.imgs[key] = skia.Image.fromarray(arr, colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()
    return res.imgs[key]


def glass_img(res, name):
    return load_img(res, "g_" + name, res.prep / f"{name}.png", int(min(1024, max(384, 1024 * res.scale / 0.28))))


def quarry_img(res):
    return load_img(res, "quarry.png", res.prep / "quarry.png", int(min(2048, max(512, 2048 * res.scale / 0.28))))


def bright_paint(k, a=1.0):
    p = skia.Paint(AntiAlias=True)
    p.setColorFilter(skia.ColorFilters.Matrix([k, 0, 0, 0, 0, 0, k, 0, 0, 0, 0, 0, k, 0, 0, 0, 0, 0, a, 0]))
    return p


def came(c, path, w, a=1.0, hi=True):
    """A lead came along a path: dark rounded lead, a soft highlight along its upper-left side."""
    p = paint(LEAD, a, stroke=w)
    p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    sh = paint((0, 0, 0), 0.45 * a, stroke=w * 1.25, blur=w * 0.35)
    sh.setStrokeCap(skia.Paint.kRound_Cap)
    c.save(); c.translate(w * 0.18, w * 0.26); c.drawPath(path, sh); c.restore()
    c.drawPath(path, p)
    if hi:
        h = paint(LEAD_HI, 0.55 * a, stroke=w * 0.22, blur=w * 0.06)
        h.setStrokeCap(skia.Paint.kRound_Cap)
        c.save(); c.translate(-w * 0.16, -w * 0.18); c.drawPath(path, h); c.restore()


def solder(c, x, y, r, a=1.0, flash=0.0):
    c.drawCircle(x, y, r, paint(lerp(SOLDER, (255, 250, 230), clamp(flash)), a))
    c.drawCircle(x - r * 0.3, y - r * 0.3, r * 0.35, paint((230, 226, 214), 0.6 * a))
    if flash > 0:
        c.drawCircle(x, y, r * 3.2, paint((255, 236, 190), 0.55 * a * flash, blur=r * 1.6))


def line_path(pts):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    return p


# ------------------------------------------------------------------ the board and the frame furniture
class QuarryBoard(Board):
    """The dark leaded window: make_board.py's 2048 px tile drawn 4096 world px wide (sharp at 1080 x 1920)."""

    def __init__(self):
        super().__init__("quarry.png", tile=4096)

    def draw(self, c, res, t):
        tile_image(c, quarry_img(res), res.view, self.tile, clip=False)


class Band(Item):
    """Keeps a band of the frame clean: the plain window redrawn over the top (top=True: 0..y) or the bottom (y..1)
    of the frame, with a soft edge `soft` (fractions of the height)."""
    z = 95

    def __init__(self, film, y, soft, top):
        super().__init__(-5.0, None, None, False)
        self.board, self.y, self.soft, self.top = film.board, y, soft, top

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        if self.top:
            y1, y2 = H * self.y, H * (self.y + self.soft)
            band, g0, g1 = skia.Rect.MakeLTRB(0, 0, W, y2), (0, y1), (0, y2)
            cols = [skia.Color(0, 0, 0, 255), skia.Color(0, 0, 0, 0)]
        else:
            y1, y2 = H * (self.y - self.soft), H * self.y
            band, g0, g1 = skia.Rect.MakeLTRB(0, y1, W, H), (0, y1), (0, y2)
            cols = [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 255)]
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        c.saveLayer(band, None)
        c.setMatrix(m)
        tile_image(c, quarry_img(res), res.view, self.board.tile, clip=False)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(*g0), skia.Point(*g1)], cols)
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class Disclaimer(Item):
    """The source and not-advice line, fixed to the frame just above the caption band, all film long."""
    z = 97

    def __init__(self, text, frac_y=0.687, size_frac=0.0165):
        super().__init__(-5.0, None, None, False)
        self.text, self.fy, self.fs = text, frac_y, size_frac

    def draw(self, c, res, t):
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        c.save(); c.resetMatrix()
        fs = min(H * self.fs, fit(res, self.text, 0.78 * W, "printb", 0.05))
        x, y = 0.46 * W, H * self.fy
        dtext(c, res, self.text, x + fs * 0.05, y + fs * 0.07, fs, "printb", paint((0, 0, 0), 0.8, blur=fs * 0.08), 0.05,
              "center")
        dtext(c, res, self.text, x, y, fs, "printb", paint(CREAM_M, 0.95), 0.05, "center")
        c.restore()


# ------------------------------------------------------------------ lettering
class Letter(Item):
    """Lettering. style "gilt": the sign-writer's gold leaf on the dark glass (drop shade, outline, burnished gold);
    "paint": grisaille on a lit pane (rgb = the paint); "cream": small print on the dark glass.
    mode "land": whole at t_in with a small pop (never a partial or passing number); "fade": rises in; "write": gilded
    left to right over dur. t_in <= 0: there from the start. q_from: question marks for the digits from q_from until
    t_in. swap=[(t, text), ...]: the text is exchanged at t (a blink and a pop, no rolling). glints: a bright sheen
    sweeps across the gold at each time. y is the baseline."""
    z = 60

    def __init__(self, text, x, y, size, t_in=-5.0, style="gilt", rgb=None, font=None, align="left", track=0.02,
                 max_w=None, mode="land", dur=0.45, t_out=None, q_from=None, swap=(), pulses=(), glints=(), hit=None,
                 sound=None, alpha=1.0, z=None, light=None):
        super().__init__(t_in if q_from is None else q_from, t_out, z, True)
        self.text, self.x, self.y, self.size, self.style, self.align = text, x, y, size, style, align
        self.font = font or {"gilt": "gilt", "paint": "paint", "cream": "print"}[style]
        self.rgb = rgb or {"gilt": None, "paint": PAINT, "cream": CREAM}[style]
        self.track, self.max_w, self.mode, self.dur = track, max_w, mode, dur
        self.q_from, self.swap, self.pulses, self.glints = q_from, sorted(swap), tuple(pulses), tuple(glints)
        self.hit, self.sound, self.alpha, self.t_land = hit, sound, alpha, t_in
        self.light = light                     # a Pane: paint is only seen once its pane is lit

    def cues(self):
        out = []
        if self.t_land > 0:
            if self.hit:
                out.append(("impact", self.t_land, self.hit, {}))
            if self.sound:
                out.append((self.sound, self.t_land, 0.3, {}))
            elif self.mode == "write":
                out.append(("shimmer", self.t_land, 0.18, {}))
        for ts, _ in self.swap:
            out.append(("tick", ts, 0.3, {}))
        for tg in self.glints:
            if tg > 0:
                out.append(("shimmer", tg, 0.14, {}))
        return out

    def text_at(self, t):
        s = self.text
        for ts, txt in self.swap:
            if t >= ts:
                s = txt
        return s

    def _size(self, res, text=None):
        text = text or self.text
        if self.max_w:
            return min(self.size, self.max_w / max(1e-6, tw(res, text, 1000, self.font, self.track)) * 1000)
        return self.size

    def width(self, res, text=None):
        text = text or self.text
        return tw(res, text, self._size(res, text), self.font, self.track)

    def left(self, res, text=None):
        w = self.width(res, text)
        return self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x

    def box(self, res):
        s = self._size(res)
        x0 = self.left(res)
        return x0, self.y - cap_h(res, self.font, s), x0 + self.width(res), self.y

    def bounds(self, res):
        x0, s = self.left(res), self._size(res)
        pad = 300
        w = max(self.width(res, txt) for txt in [self.text] + [x[1] for x in self.swap])
        return skia.Rect.MakeLTRB(min(x0, self.x - w) - pad, self.y - s * 1.4 - pad, max(x0 + w, self.x + w) + pad,
                                  self.y + s * 0.5 + pad)

    def _gold(self, y_top, y_bot, a):
        stops = [0.0, 0.34, 0.52, 0.66, 1.0]
        g = skia.GradientShader.MakeLinear([skia.Point(0, y_top), skia.Point(0, y_bot)], [col(s, a) for s in GOLD_STOPS],
                                           stops)
        p = skia.Paint(AntiAlias=True); p.setShader(g)
        return p

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if self.light is not None:
            a *= clamp(self.light.lit(t) * 1.4 - 0.2)
        if a <= 0:
            return
        text = self.text_at(t)
        size = self._size(res, text)
        rgb, k, dy, clipu = self.rgb, 1.0, 0.0, None
        if self.q_from is not None and t < self.t_land:
            text = "".join("?" if ch.isdigit() else ch for ch in self.text)
            if self.rgb is not None:
                rgb = self.rgb
            a *= ramp(t, self.q_from, 0.25) * 0.55 if self.q_from > 0 else 0.55
        elif self.t_land > 0:
            if self.mode == "land":
                if t < self.t_land:
                    return
                a *= ramp(t, self.t_land, 0.05)
                k = 1 + 0.10 * (1 - ease_out_cubic(ramp(t, self.t_land, 0.3)))
            elif self.mode == "write":
                u = ramp(t, self.t_land, self.dur)
                if u <= 0:
                    return
                clipu = ease_in_out(u)
            else:
                u = ramp(t, self.t_land, 0.35)
                if u <= 0:
                    return
                a *= u
                dy = (1 - ease_out_cubic(u)) * size * 0.12
        for ts, _ in self.swap:                            # a swap: blink out, pop in
            if ts - 0.06 <= t < ts:
                a *= 0.25
            elif ts <= t < ts + 0.3:
                k *= 1 + 0.10 * (1 - ease_out_cubic(ramp(t, ts, 0.3)))
        k *= pulse_k(self.pulses, t)
        w = tw(res, text, size, self.font, self.track)
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        ch = cap_h(res, self.font, size)
        y = self.y + dy
        c.save()
        if k != 1.0:
            cx_, cy_ = x0 + w / 2, y - ch * 0.5
            c.translate(cx_, cy_); c.scale(k, k); c.translate(-cx_, -cy_)
        if clipu is not None:
            c.clipRect(skia.Rect.MakeLTRB(x0 - size * 0.3, y - size * 1.6, x0 - size * 0.1 + (w + size * 0.5) * clipu,
                                          y + size * 0.7))
        f, tr = self.font, self.track
        if self.style == "gilt":
            sh = size * 0.04
            dtext(c, res, text, x0 + sh, y + sh * 1.3, size, f, paint((26, 10, 4), 0.85 * a, blur=size * 0.012), tr)
            op = paint((48, 26, 6), a, stroke=size * 0.03)
            op.setStrokeJoin(skia.Paint.kRound_Join)
            dtext(c, res, text, x0, y, size, f, op, tr)
            gp = self._gold(y - ch * 1.02, y + size * 0.02, a)
            dtext(c, res, text, x0, y, size, f, gp, tr)
            for tg in self.glints:                     # the sheen of burnished gold sweeping across
                u = (t - tg) / 0.75
                if 0 <= u <= 1:
                    xs = x0 - 0.3 * w + 1.6 * w * u
                    g = skia.GradientShader.MakeLinear([skia.Point(xs - size * 0.9, y), skia.Point(xs + size * 0.9, y - ch)],
                                                       [col((255, 250, 225), 0), col((255, 252, 236), 0.95 * a),
                                                        col((255, 250, 225), 0)], [0.0, 0.5, 1.0])
                    sp = skia.Paint(AntiAlias=True); sp.setShader(g)
                    dtext(c, res, text, x0, y, size, f, sp, tr)
        elif self.style == "paint":
            dtext(c, res, text, x0, y, size, f, paint(rgb, 0.35 * a, blur=size * 0.02), tr)
            dtext(c, res, text, x0, y, size, f, paint(rgb, 0.93 * a), tr)
        else:
            dtext(c, res, text, x0 + size * 0.04, y + size * 0.06, size, f, paint((0, 0, 0), 0.8 * a, blur=size * 0.05), tr)
            dtext(c, res, text, x0, y, size, f, paint(rgb, a), tr)
        c.restore()


# ------------------------------------------------------------------ glass
class Pane(Item):
    """A pane of cathedral glass in its lead came, lit from behind at t_light (dark before). cuts: lead cames run
    across it on cue, [dict(pts=[(x, y), ...], t=..., dur=0.3)], soldered at both ends (a flash when they land).
    shade=True darkens the pane towards its edges (a lamp behind its middle)."""
    z = 20

    def __init__(self, x0, y0, x1, y1, glass="amber", t_light=-5.0, light_dur=0.45, came_w=46, cuts=(), cut_w=30,
                 t_out=None, dim=0.2, spill=0.30, z=None, sound="click", flash=()):
        super().__init__(-5.0, t_out, z, sound is not None)
        self.r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        self.glass, self.t_light, self.light_dur, self.came_w = glass, t_light, light_dur, came_w
        self.cuts = [dict(c_) for c_ in cuts]
        for c_ in self.cuts:
            c_.setdefault("dur", 0.3)
            c_["path"] = line_path(c_["pts"])
        self.cut_w, self.dim, self.spill, self.sound, self.flash = cut_w, dim, spill, sound, tuple(flash)

    def lit(self, t):
        if self.t_light <= 0:
            return 1.0
        return ease_in_out(ramp(t, self.t_light, self.light_dur))

    def cues(self):
        out = []
        if self.t_light > 0 and self.sound:
            out.append((self.sound, self.t_light, 0.22, {}))
        for i, c_ in enumerate(self.cuts):
            if c_["t"] > 0 and i % 2 == 0:
                out.append(("snip", c_["t"] + c_["dur"] * 0.9, 0.22, {}))
        return out

    def bounds(self, res):
        return self.r.makeOutset(400, 400)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        L = self.lit(t)
        r = self.r
        rgb = GLASS_RGB[self.glass]
        for tf in self.flash:                          # a lamp flare behind the pane
            if tf <= t < tf + 0.8:
                L = L * (1 + 0.25 * math.sin(math.pi * (t - tf) / 0.8))
        if L > 0 and self.spill > 0:                   # light spilling onto the lead and the dark glass around
            sp = paint(rgb, self.spill * min(1.0, L) * a, blur=180)
            c.drawRect(r.makeOutset(60, 60), sp)
        k = self.dim + (1 - self.dim) * L
        c.save(); c.clipRect(r, skia.ClipOp.kIntersect, True)
        tile_image(c, glass_img(res, self.glass), r, 2048, bright_paint(k, a), clip=False)
        cx, cy = r.centerX(), r.centerY()
        rad = 0.62 * math.hypot(r.width(), r.height())
        g = skia.GradientShader.MakeRadial(skia.Point(cx, cy), rad, [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 0),
                                           skia.Color(20, 8, 0, int(255 * 0.42 * a))], [0.0, 0.45, 1.0])
        gp = skia.Paint(); gp.setShader(g)
        c.drawRect(r, gp)
        inner = paint((10, 6, 2), 0.55 * a, stroke=90, blur=50)          # thick glass at the came, darker
        c.drawRect(r, inner)
        c.restore()
        for c_ in self.cuts:
            u = ramp(t, c_["t"], c_["dur"]) if c_["t"] > 0 else 1.0
            if u <= 0:
                continue
            path = partial_path(c_["path"], ease_in_out(u)) if u < 1 else c_["path"]
            came(c, path, self.cut_w, a)
            if u >= 1:
                fl = 1 - ramp(t, c_["t"] + c_["dur"], 0.35) if c_["t"] > 0 else 0.0
                for (x, y) in (c_["pts"][0], c_["pts"][-1]):
                    solder(c, x, y, self.cut_w * 0.75, a, fl)
        came(c, line_path([(r.left(), r.top()), (r.right(), r.top()), (r.right(), r.bottom()), (r.left(), r.bottom()),
                           (r.left(), r.top())]), self.came_w, a)


class PhotoWindow(Item):
    """Clear glass looking out on a photo: the view, a sheen of ripples and seeds, a grid of lead cames (cols x rows
    panes) and, per pane, sub-cuts (sub_cols x sub_rows pieces) run at t_sub[i]."""
    z = 18

    def __init__(self, key, x0, y0, x1, y1, cols, rows, sub_cols, sub_rows, t_sub=None, came_w=64, grid_w=40,
                 sub_w=24, t_out=None):
        super().__init__(-5.0, t_out, None, True)
        self.key, self.r = key, skia.Rect.MakeLTRB(x0, y0, x1, y1)
        self.cols, self.rows, self.sc, self.sr = cols, rows, sub_cols, sub_rows
        self.t_sub = list(t_sub) if t_sub else [None] * (cols * rows)
        self.came_w, self.grid_w, self.sub_w = came_w, grid_w, sub_w
        self.sub_paths = []
        for j in range(rows):
            for i in range(cols):
                px0, py0, px1, py1 = self.pane(i, j)
                lines = [[(px0 + (px1 - px0) * k / sub_cols, py0), (px0 + (px1 - px0) * k / sub_cols, py1)] for k in range(1, sub_cols)]
                lines += [[(px0, py0 + (py1 - py0) * k / sub_rows), (px1, py0 + (py1 - py0) * k / sub_rows)] for k in range(1, sub_rows)]
                self.sub_paths.append(lines)

    def pane(self, i, j):
        r = self.r
        w, h = r.width() / self.cols, r.height() / self.rows
        return r.left() + i * w, r.top() + j * h, r.left() + (i + 1) * w, r.top() + (j + 1) * h

    def cues(self):
        out = []
        for k, ts in enumerate(self.t_sub):
            if ts and ts > 0:
                out.append(("snip", ts + 0.25, 0.16, {}))
        return out

    def bounds(self, res):
        return self.r.makeOutset(300, 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        r = self.r
        img = load_img(res, "win_" + self.key, res.prep / "photos" / f"{self.key}.jpg", int(2600 * max(res.scale, 0.35)))
        iw, ih = img.width(), img.height()
        s = max(r.width() / iw, r.height() / ih)
        sw, sh = r.width() / s, r.height() / s
        src = skia.Rect.MakeXYWH((iw - sw) / 2, (ih - sh) / 2, sw, sh)
        c.save(); c.clipRect(r, skia.ClipOp.kIntersect, True)
        p = skia.Paint(AntiAlias=True); p.setAlphaf(a)
        c.drawImageRect(img, src, r, SAMPLING, p)
        sheen = load_img(res, "sheen", res.prep / "sheen.png", int(min(1024, max(384, 1024 * res.scale / 0.28))))
        sp = skia.Paint(AntiAlias=True); sp.setAlphaf(a)
        tile_image(c, sheen, r, 1800, sp, clip=False)
        g = skia.GradientShader.MakeRadial(skia.Point(r.centerX(), r.centerY()), 0.7 * math.hypot(r.width(), r.height()),
                                           [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 0), skia.Color(8, 4, 0, int(255 * 0.45 * a))],
                                           [0.0, 0.5, 1.0])
        gp = skia.Paint(); gp.setShader(g)
        c.drawRect(r, gp)
        c.drawRect(r, paint((6, 4, 2), 0.5 * a, stroke=110, blur=60))
        c.restore()
        for k, lines in enumerate(self.sub_paths):
            ts = self.t_sub[k]
            if ts is None:
                continue
            for n, pts in enumerate(lines):
                u = ramp(t, ts + 0.04 * n, 0.28) if ts > 0 else 1.0
                if u <= 0:
                    continue
                path = line_path(pts)
                came(c, partial_path(path, ease_in_out(u)) if u < 1 else path, self.sub_w, a)
                if u >= 1:
                    fl = 1 - ramp(t, ts + 0.04 * n + 0.28, 0.3) if ts > 0 else 0.0
                    for (x, y) in (pts[0], pts[-1]):
                        solder(c, x, y, self.sub_w * 0.75, a, fl)
        grid = []
        for i in range(1, self.cols):
            x = r.left() + r.width() * i / self.cols
            grid.append(line_path([(x, r.top()), (x, r.bottom())]))
        for j in range(1, self.rows):
            y = r.top() + r.height() * j / self.rows
            grid.append(line_path([(r.left(), y), (r.right(), y)]))
        for gpth in grid:
            came(c, gpth, self.grid_w, a)
        for i in range(1, self.cols):
            for j in range(1, self.rows):
                solder(c, r.left() + r.width() * i / self.cols, r.top() + r.height() * j / self.rows, self.grid_w * 0.8, a)
        came(c, line_path([(r.left(), r.top()), (r.right(), r.top()), (r.right(), r.bottom()), (r.left(), r.bottom()),
                           (r.left(), r.top())]), self.came_w, a)


class Roundel(Item):
    """A round pane (a roundel) of lit glass: a lead rim, an inner disc, and `n` spokes from the disc to the rim run
    on cue (t_spokes[k]), cutting it into n wedges."""
    z = 20

    def __init__(self, cx, cy, R, r_in, n, glass="green", t_light=-5.0, t_spokes=None, came_w=60, spoke_w=30, t_out=None):
        super().__init__(-5.0, t_out, None, True)
        self.cx, self.cy, self.R, self.r_in, self.n = cx, cy, R, r_in, n
        self.glass, self.t_light, self.t_spokes = glass, t_light, list(t_spokes or [None] * n)
        self.came_w, self.spoke_w = came_w, spoke_w

    def lit(self, t):
        return 1.0 if self.t_light <= 0 else ease_in_out(ramp(t, self.t_light, 0.45))

    def spoke(self, k):
        ang = -math.pi / 2 + 2 * math.pi * k / self.n
        return ((self.cx + self.r_in * math.cos(ang), self.cy + self.r_in * math.sin(ang)),
                (self.cx + self.R * math.cos(ang), self.cy + self.R * math.sin(ang)))

    def wedge_centre(self, k, f=0.71):
        ang = -math.pi / 2 + 2 * math.pi * (k + 0.5) / self.n
        rr = f * self.R
        return self.cx + rr * math.cos(ang), self.cy + rr * math.sin(ang)

    def cues(self):
        out = []
        if self.t_light > 0:
            out.append(("click", self.t_light, 0.22, {}))
        ts = [x for x in self.t_spokes if x and x > 0]
        if ts:
            out.append(("snip", min(ts) + 0.25, 0.22, {}))
            out.append(("snip", max(ts) + 0.25, 0.22, {}))
        return out

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.cx - self.R - 400, self.cy - self.R - 400, self.cx + self.R + 400, self.cy + self.R + 400)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        L = self.lit(t)
        rgb = GLASS_RGB[self.glass]
        if L > 0:
            c.drawCircle(self.cx, self.cy, self.R + 60, paint(rgb, 0.30 * L * a, blur=180))
        circ = skia.Path(); circ.addCircle(self.cx, self.cy, self.R)
        c.save(); c.clipPath(circ, skia.ClipOp.kIntersect, True)
        rect = skia.Rect.MakeLTRB(self.cx - self.R, self.cy - self.R, self.cx + self.R, self.cy + self.R)
        tile_image(c, glass_img(res, self.glass), rect, 2048, bright_paint(0.12 + 0.88 * L, a), clip=False)
        g = skia.GradientShader.MakeRadial(skia.Point(self.cx, self.cy), self.R, [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 0),
                                           skia.Color(0, 10, 4, int(255 * 0.45 * a))], [0.0, 0.5, 1.0])
        gp = skia.Paint(); gp.setShader(g)
        c.drawRect(rect, gp)
        c.drawCircle(self.cx, self.cy, self.R, paint((2, 8, 4), 0.5 * a, stroke=110, blur=55))
        c.restore()
        for k in range(self.n):
            ts = self.t_spokes[k]
            if ts is None:
                continue
            u = ramp(t, ts, 0.25) if ts > 0 else 1.0
            if u <= 0:
                continue
            p0, p1 = self.spoke(k)
            path = line_path([p0, p1])
            came(c, partial_path(path, ease_in_out(u)) if u < 1 else path, self.spoke_w, a)
            if u >= 1:
                fl = 1 - ramp(t, ts + 0.25, 0.3) if ts > 0 else 0.0
                solder(c, p1[0], p1[1], self.spoke_w * 0.8, a, fl)
        inner = skia.Path(); inner.addCircle(self.cx, self.cy, self.r_in)
        came(c, inner, self.spoke_w * 1.1, a)
        came(c, circ, self.came_w, a)


class GoldFrame(Item):
    """A gold-leaf frame drawn round a pane on cue (it traces itself), then holds."""
    z = 40

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.6, w=46, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        self.path = line_path([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)])
        self.dur, self.w = dur, w

    def cues(self):
        return [("shimmer", self.t_in, 0.2, {})]

    def bounds(self, res):
        return self.r.makeOutset(300, 300)

    def draw(self, c, res, t):
        a = self.fade(t)
        u = ramp(t, self.t_in, self.dur)
        if a <= 0 or u <= 0:
            return
        path = partial_path(self.path, ease_in_out(u)) if u < 1 else self.path
        c.drawPath(path, paint((255, 214, 120), 0.45 * a, stroke=self.w * 2.4, blur=self.w * 0.9))
        c.drawPath(path, paint((48, 26, 6), a, stroke=self.w * 1.3))
        g = skia.GradientShader.MakeLinear([skia.Point(self.r.left(), self.r.top()), skia.Point(self.r.right(), self.r.bottom())],
                                           [col(s, a) for s in GOLD_STOPS], [0.0, 0.3, 0.5, 0.7, 1.0])
        gp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=self.w); gp.setShader(g)
        c.drawPath(path, gp)


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()
    look = dict(board="quarry.png", bg=BG, grade=(1.02, 1.0, 0.97), grain=0.018, glow=0.26, vignette=0.55, curve=0.2,
                dim=DIM)
    film = Film(dur, fps=30, look=look)
    qb = QuarryBoard()
    film.items[film.items.index(film.board)] = qb
    film.board = qb
    kit.use_look("night")
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    res = doc.res()
    film._frames = []
    geo = {}

    def frame(t, x0, y0, x1, y1, rot=0.0, k=1.0, light=None, strength=0.3, zmax=1.2, radius=None):
        """Camera key that frames the world box x0..x1, y0..y1 between LEFT_F..RIGHT_F and TOP_F..BOT_F of the frame
        (zoom capped at zmax, times k: k > 1 pushes in on the box's centre)."""
        zw, zh = (RIGHT_F - LEFT_F) * FW / (x1 - x0), (BOT_F - TOP_F) * FH / (y1 - y0)
        z = min(zmax, zw, zh) * k
        film._frames.append((round(t, 2), round(zw, 3), round(zh, 3)))
        cx = (x0 + x1) / 2 + (0.5 - (LEFT_F + RIGHT_F) / 2) * FW / z
        cy = (y0 + y1) / 2 + (0.5 - (TOP_F + BOT_F) / 2) * FH / z
        film.cam(t, cx, cy, z, rot)
        lx, ly = light or ((x0 + x1) / 2, (y0 + y1) / 2)
        film.focus(t, lx, ly, radius or 0.5 * FH / z, strength)
        return z

    def gilt(text, x, y, size, t=-5.0, **k):
        t = k.pop("t_in", t)
        return add(Letter(text, x, y, size, t, style="gilt", **k))

    def pnt(text, x, y, size, t=-5.0, **k):
        t = k.pop("t_in", t)
        return add(Letter(text, x, y, size, t, style="paint", **k))

    def cream(text, x, y, size, t=-5.0, **k):
        t = k.pop("t_in", t)
        return add(Letter(text, x, y, size, t, style="cream", **k))

    def grid_cuts(x0, y0, x1, y1, cols, rows, t0, step=0.06, dur=0.3):
        cuts, n = [], 0
        for i in range(1, cols):
            x = x0 + (x1 - x0) * i / cols
            cuts.append(dict(pts=[(x, y0), (x, y1)], t=t0 + step * n, dur=dur)); n += 1
        for j in range(1, rows):
            y = y0 + (y1 - y0) * j / rows
            cuts.append(dict(pts=[(x0, y), (x1, y)], t=t0 + step * n, dur=dur)); n += 1
        return cuts

    def piece_centres(x0, y0, x1, y1, cols, rows):
        out = []
        for j in range(rows):
            for i in range(cols):
                out.append((x0 + (x1 - x0) * (i + 0.5) / cols, y0 + (y1 - y0) * (j + 0.5) / rows,
                            (x1 - x0) / cols, (y1 - y0) / rows))
        return out

    ax0, ax1 = XL - CW / 2, XL + CW / 2                             # left content
    bx0, bx1 = XR - CW / 2, XR + CW / 2                             # right content

    # ============================================================ A  HOOK (frame 0): line 1 (and 13's landing)
    A0 = 0.0
    t_split1, t_rich = W(1, "split") - 0.05, W(1, "richer") - 0.05
    y = A0 + PAD
    s_a1 = fit(res, "STOCK SPLIT", CW * 0.80, "gilt", 0.02, cap=420)
    y_a1 = y + cap_h(res, "gilt", s_a1)
    gilt("STOCK SPLIT", XL, y_a1, s_a1, align="center", glints=(t_split1,))
    s_a2 = fit(res, "RICHER?", CW, "gilt", 0.02, cap=700)
    y_a2 = y_a1 + 170 + cap_h(res, "gilt", s_a2)
    gilt("RICHER?", XL, y_a2, s_a2, align="center", pulses=(t_rich,), glints=(t_rich,))
    pw, ph, pgap = 1460.0, 2150.0, 180.0
    py0 = y_a2 + 300
    lp = (XL - pgap / 2 - pw, py0, XL - pgap / 2, py0 + ph)
    rp = (XL + pgap / 2, py0, XL + pgap / 2 + pw, py0 + ph)
    add(Pane(*lp, glass="amber", came_w=46, sound=None))
    add(Pane(*rp, glass="amber", came_w=46, cuts=grid_cuts(*rp, F.PANE_COLS, F.PANE_ROWS, -5.0), cut_w=26, sound=None,
             flash=(t_split1,)))
    s_big = fit(res, F.PRE_TXT, pw - 220, "paint", 0.0, cap=420)
    pnt(F.PRE_TXT, (lp[0] + lp[2]) / 2, (lp[1] + lp[3]) / 2 + cap_h(res, "paint", s_big) / 2, s_big, align="center",
        track=0.0)
    s_small = fit(res, F.POST_TXT, pw / 2 - 120, "paint", 0.0, cap=260)
    for (cx_, cy_, _, _) in piece_centres(*rp, F.PANE_COLS, F.PANE_ROWS):
        pnt(F.POST_TXT, cx_, cy_ + cap_h(res, "paint", s_small) / 2, s_small, align="center", track=0.0)
    s_lab = 250
    y_lab = py0 + ph + 150 + cap_h(res, "gilt", s_lab)
    gilt("1 SHARE", (lp[0] + lp[2]) / 2, y_lab, s_lab, align="center")
    gilt("10 SHARES", (rp[0] + rp[2]) / 2, y_lab, s_lab, align="center")
    y_src = y_lab + 170 + cap_h(res, "print", 150)
    cream("NVIDIA · " + F.CLOSE_TAG + " · AND ÷ 10", XL, y_src, 150, align="center", track=0.05, max_w=CW)
    A1 = y_src + PAD
    boxA = (XL - BW / 2 - 40, A0 - 60, XL + BW / 2 + 40, A1 + 60)
    geo["A"] = (A0, A1)

    def a_key(t, k=1.0, rot=-0.3, strength=0.24):
        return frame(t, *boxA, rot=rot, k=k, strength=strength, light=(XL, (A0 + A1) / 2 + 200))

    zA = a_key(0.0)
    a_key(t_rich + 0.1, k=1.012, rot=-0.2)
    a_key(E(1) + 0.15, k=1.02, rot=-0.12, strength=0.26)

    # ============================================================ B  NVIDIA, the window and the table (right column)
    B0 = 0.0
    t2 = L(2)
    t_june, t_ten2 = W(2, "June") - 0.05, W(2, "ten") - 0.05
    y = B0 + PAD
    s_nv = fit(res, "NVIDIA", CW * 0.62, "gilt", 0.04, cap=560)
    y_nv = y + cap_h(res, "gilt", s_nv)
    gilt("NVIDIA", XR, y_nv, s_nv, align="center", track=0.04, glints=(t2 + 0.1,))
    ban = (bx0, y_nv + 190, bx1, y_nv + 190 + 560)
    ban_p = add(Pane(*ban, glass="amber", t_light=t_ten2, came_w=40))
    s_ban = fit(res, F.SPLIT_TXT + " STOCK SPLIT", CW - 360, "paint", 0.02, cap=380)
    pnt(F.SPLIT_TXT + " STOCK SPLIT", XR, (ban[1] + ban[3]) / 2 + cap_h(res, "paint", s_ban) / 2, s_ban, t_ten2 + 0.05,
        align="center", track=0.02, light=ban_p, hit=0.25)
    s_jn = 250
    y_jn = ban[3] + 150 + cap_h(res, "gilt", s_jn)
    gilt("JUNE 2024", XR, y_jn, s_jn, t_june, align="center", mode="write", dur=0.4, track=0.06)
    # the window: six panes of clear glass on the NVIDIA sign; on line 7 every pane is cut into 2 x 5
    win_w = CW
    win_h = win_w * doc.meta["P01"]["h"] / doc.meta["P01"]["w"]
    wx0, wy0 = bx0, y_jn + 230
    wx1, wy1 = wx0 + win_w, wy0 + win_h
    t7 = L(7)
    t_same7, t_panes = W(7, "same") - 0.05, W(7, "panes") - 0.05
    order = [1, 0, 2, 4, 3, 5]                                       # the cuts spread from the top middle pane
    t_sub = [None] * 6
    for n, k in enumerate(order):
        t_sub[k] = max(W(7, "just") - 0.1, t7 + 0.45) + 0.12 * n
    win = add(PhotoWindow("P01", wx0, wy0, wx1, wy1, F.WIN_COLS, F.WIN_ROWS, F.SUB_COLS, F.SUB_ROWS, t_sub=t_sub))
    s_sw = fit(res, "SAME WINDOW", CW * 0.47, "gilt", 0.03, cap=270)
    y_sw = wy1 + 170 + cap_h(res, "gilt", s_sw)
    gilt("SAME WINDOW", bx0, y_sw, s_sw, t_same7, mode="write", dur=0.4, track=0.03)
    gilt("MORE PANES", bx1, y_sw, s_sw, t_panes, align="right", mode="write", dur=0.4, track=0.03)
    # line 8: your slice (the bottom-left pane, now ten pieces) and the same company
    t_share8, t_comp = W(8, "share") - 0.05, W(8, "company") - 0.05
    yp = win.pane(0, 1)
    add(GoldFrame(yp[0] + 10, yp[1] + 10, yp[2] - 10, yp[3] - 10, t_share8, dur=0.55, w=40))
    np_w, np_h = (yp[2] - yp[0]) - 160, 330
    npx0, npy0 = yp[0] + 80, yp[3] - 80 - np_h
    nameplate1 = add(Pane(npx0, npy0, npx0 + np_w, npy0 + np_h, glass="opal", t_light=t_share8 + 0.25, came_w=24,
                          spill=0.12, z=42, sound=None))
    s_np = fit(res, "YOUR SLICE", np_w - 120, "paint", 0.03, cap=230)
    pnt("YOUR SLICE", npx0 + np_w / 2, npy0 + np_h / 2 + cap_h(res, "paint", s_np) / 2, s_np, t_share8 + 0.3,
        align="center", track=0.03, light=nameplate1, z=62)
    cp = win.pane(1, 1)
    np2_w = (cp[2] - cp[0]) - 160
    np2x0 = cp[0] + 80
    nameplate2 = add(Pane(np2x0, npy0, np2x0 + np2_w, npy0 + np_h, glass="green", t_light=t_comp, came_w=24, spill=0.15,
                          z=42, sound=None))
    s_np2 = fit(res, "SAME COMPANY", np2_w - 120, "paint", 0.03, cap=230)
    pnt("SAME COMPANY", np2x0 + np2_w / 2, npy0 + np_h / 2 + cap_h(res, "paint", s_np2) / 2, s_np2, t_comp + 0.05,
        align="center", rgb=PAINT_G, track=0.03, light=nameplate2, z=62)
    # the table (lines 9-10): BEFORE | AFTER x SHARES, PRICE, VALUE; opal cells lit on line 9
    t9, t10 = L(9), L(10)
    t_two, t_tw = W(9, "two") - 0.05, W(9, "twenty") - 0.05
    t_three, t_after = W(10, "three") - 0.05, W(10, "after") - 0.05
    lab_w = 900.0
    c0x = bx0 + lab_w + 40
    cw_ = (bx1 - c0x - 60) / 2
    c1x = c0x + cw_ + 60
    s_hd = 230
    tb_y0 = y_sw + 950                                              # far enough below the strip that it never
                                                                    # shows cut at the top of the table's frame
    y_hd = tb_y0 + cap_h(res, "gilt", s_hd)
    gilt("BEFORE", c0x + cw_ / 2, y_hd, s_hd, t9 - 0.1, align="center", mode="fade", track=0.05)
    gilt("AFTER", c1x + cw_ / 2, y_hd, s_hd, t9 - 0.1, align="center", mode="fade", track=0.05)
    row_h, row_gap = 600.0, 70.0
    r0 = y_hd + 110
    rows = {}
    for n, name in enumerate(["SHARES", "PRICE", "VALUE"]):
        ry0 = r0 + n * (row_h + row_gap)
        rows[name] = (ry0, ry0 + row_h)
    s_rl = fit(res, "SHARES", lab_w - 60, "gilt", 0.03, cap=260)
    cells = {}
    for name, (ry0, ry1) in rows.items():
        gilt(name, bx0, (ry0 + ry1) / 2 + cap_h(res, "gilt", s_rl) / 2, s_rl, t9 - 0.1, mode="fade", track=0.03)
        tl = {"SHARES": t9 + 0.05, "PRICE": t9 + 0.15, "VALUE": t10 + 0.05}[name]
        glass = "green" if name == "VALUE" else "opal"
        for side, cx0 in (("pre", c0x), ("post", c1x)):
            cells[(name, side)] = add(Pane(cx0, ry0, cx0 + cw_, ry1, glass=glass, t_light=tl, came_w=30, spill=0.18,
                                           sound=("click" if side == "pre" else None)))
    s_num = 400
    s_unit = 170

    def cell_num(name, side, num, unit, t_land, q_from, rgb=PAINT):
        ry0, ry1 = rows[name]
        cx0 = c0x if side == "pre" else c1x
        p = cells[(name, side)]
        sn = min(s_num, fit(res, num, cw_ - 160, "paint", 0.0))
        if unit:
            yb = (ry0 + ry1) / 2 + (cap_h(res, "paint", sn) - cap_h(res, "paintm", s_unit) - 70) / 2
            pnt(num, cx0 + cw_ / 2, yb, sn, t_land, align="center", track=0.0, q_from=q_from, light=p, rgb=rgb)
            pnt(unit, cx0 + cw_ / 2, yb + 70 + cap_h(res, "paintm", s_unit), s_unit, q_from if q_from else t_land,
                font="paintm", align="center", track=0.08, light=p, rgb=rgb, mode="fade")
        else:
            yb = (ry0 + ry1) / 2 + cap_h(res, "paint", sn) / 2
            pnt(num, cx0 + cw_ / 2, yb, sn, t_land, align="center", track=0.0, q_from=q_from, light=p, rgb=rgb)

    cell_num("SHARES", "pre", F.SH_PRE_NUM, "BILLION", t_two, t9 + 0.1)
    cell_num("SHARES", "post", F.SH_POST_NUM, "BILLION", t_tw, t9 + 0.1)
    price_s = min(fit(res, F.PRE_TXT, cw_ - 160, "paint", 0.0), 330)
    for side, txt in (("pre", F.PRE_TXT), ("post", F.POST_TXT)):
        ry0, ry1 = rows["PRICE"]
        cx0 = c0x if side == "pre" else c1x
        pnt(txt, cx0 + cw_ / 2, (ry0 + ry1) / 2 + cap_h(res, "paint", price_s) / 2, price_s, t9 + 0.2, align="center",
            track=0.0, light=cells[("PRICE", side)], mode="fade")
    cell_num("VALUE", "pre", F.CAP_NUM, "TRILLION", t_three, t10 + 0.1, rgb=PAINT_G)
    cell_num("VALUE", "post", F.CAP_NUM_POST, "TRILLION", t_after, t10 + 0.1, rgb=PAINT_G)
    tb_y1 = rows["VALUE"][1]
    y_s1 = tb_y1 + 150 + cap_h(res, "print", 150)
    cream(F.SHARES_ASOF_TAG, XR, y_s1, 150, t9 + 0.2, align="center", track=0.05, max_w=CW, mode="fade")
    y_s2 = y_s1 + 90 + cap_h(res, "print", 150)
    cream("VALUE = SHARES × PRICE · " + F.CAP_NOTE, XR, y_s2, 150, t10 + 0.2, align="center", track=0.05, max_w=CW,
          mode="fade")
    B1 = y_s2 + PAD
    geo["B"] = (B0, B1)

    # ============================================================ C  ONE SHARE (right column, above B): lines 3-6
    t3, t4, t5, t6 = L(3), L(4), L(5), L(6)
    t_ten3 = W(3, "ten") - 0.08
    t_tw4 = W(4, "twelve") - 0.05
    t_ten5, t_hun5 = W(5, "ten") - 0.05, W(5, "hundred") - 0.08
    t_tw6 = W(6, "twenty") - 0.05
    s_os = fit(res, "ONE SHARE", CW * 0.78, "gilt", 0.03, cap=440)
    s_bn_small, s_bn_big = 165, 430
    ban_h = 150 + cap_h(res, "paintm", s_bn_small) + 130 + cap_h(res, "paint", s_bn_big) + 170
    pane_h = 2300.0
    s_nine = 230
    s_rec = 150
    tick_h = 560.0
    C_h = (PAD + cap_h(res, "gilt", s_os) + 200 + ban_h + 150 + pane_h + 150 + cap_h(res, "gilt", s_nine) + 100
           + cap_h(res, "print", s_rec) + 180 + tick_h + PAD)
    C0 = B0 - GAP - C_h
    y = C0 + PAD
    y_os = y + cap_h(res, "gilt", s_os)
    gilt("ONE SHARE", XR, y_os, s_os, align="center", track=0.03, glints=(t3 + 0.05,))
    bn = (bx0, y_os + 200, bx1, y_os + 200 + ban_h)
    bn_p = add(Pane(*bn, glass="opal", t_light=t4 - 0.05, came_w=40))
    y_bs = bn[1] + 150 + cap_h(res, "paintm", s_bn_small)
    pnt("1 OLD SHARE · " + F.CLOSE_TAG, bx0 + 170, y_bs, s_bn_small, t4 + 0.05, font="paintm", track=0.08, light=bn_p,
        mode="fade", max_w=CW - 340)
    y_bb = y_bs + 130 + cap_h(res, "paint", s_bn_big)
    big = pnt(F.PRE_TXT, bx0 + 170, y_bb, s_bn_big, t_tw4, track=0.0, q_from=t4 + 0.05, light=bn_p, hit=0.3)
    pnt("÷ " + str(F.SPLIT), bx0 + 170 + tw(res, F.PRE_TXT, s_bn_big, "paint", 0.0) + 110, y_bb, s_bn_big, t_ten5,
        track=0.0, light=bn_p, rgb=(30, 90, 50))
    pn = (bx0, bn[3] + 150, bx1, bn[3] + 150 + pane_h)
    share = add(Pane(*pn, glass="amber", t_light=t3 + 0.05, came_w=50,
                     cuts=grid_cuts(*pn, F.PANE_COLS, F.PANE_ROWS, t_ten3, step=0.05, dur=0.28), cut_w=30))
    s_one = fit(res, "1 SHARE", CW * 0.6, "paint", 0.03, cap=560)
    add(Letter("1 SHARE", XR, (pn[1] + pn[3]) / 2 + cap_h(res, "paint", s_one) / 2, s_one, t3 + 0.1, style="paint",
               align="center", track=0.03, light=share, mode="fade", t_out=t_ten3 - 0.35))
    s_pc = min(fit(res, F.POST_TXT, CW / 2 - 300, "paint", 0.0), 360)
    centres = piece_centres(*pn, F.PANE_COLS, F.PANE_ROWS)
    for n, (cx_, cy_, _, _) in enumerate(centres):
        pnt(str(n + 1), cx_, cy_ + cap_h(res, "paint", s_pc) / 2, s_pc, t_ten3 + 0.35 + 0.05 * n, align="center",
            track=0.0, light=share, swap=[(t_hun5 + 0.04 * n, F.POST_TXT)], sound=("tick" if n % 3 == 0 else None))
    y_nine = pn[3] + 150 + cap_h(res, "gilt", s_nine)
    gilt(F.NINE_TXT + " NEW SHARES FOR EACH ONE", XR, y_nine, s_nine, t_ten3 + 0.6, align="center", mode="write",
         dur=0.45, track=0.03, max_w=CW)
    y_rec = y_nine + 100 + cap_h(res, "print", s_rec)
    cream(F.RECORD_TAG, XR, y_rec, s_rec, t_ten3 + 0.7, align="center", track=0.05, max_w=CW, mode="fade")
    tk = (bx0, y_rec + 180, bx1, y_rec + 180 + tick_h)
    tk_p = add(Pane(*tk, glass="opal", t_light=t6 - 0.05, came_w=40))
    s_op = fit(res, F.OPEN_TXT, 1150, "paint", 0.0, cap=400)
    w_op = tw(res, F.OPEN_TXT, s_op, "paint", 0.0)
    tag1, tag2 = F.OPEN_TAG.split(" · ")                          # "MON JUNE 10, 2024" / "OPEN"
    avail = CW - 340 - w_op - 160
    s_tk = min(fit(res, tag1, avail, "paintm", 0.08), 190)
    ym = (tk[1] + tk[3]) / 2
    pnt(tag1, bx0 + 170, ym - 45, s_tk, t6 + 0.05, font="paintm", track=0.08, light=tk_p, mode="fade")
    pnt(tag2, bx0 + 170, ym + 45 + cap_h(res, "paintm", s_tk), s_tk, t6 + 0.05, font="paintm", track=0.08,
        light=tk_p, mode="fade")
    pnt(F.OPEN_TXT, bx1 - 170, ym + cap_h(res, "paint", s_op) / 2, s_op, t_tw6, align="right",
        track=0.0, q_from=t6 + 0.05, light=tk_p)
    C1 = tk[3] + PAD
    geo["C"] = (C0, C1)
    assert abs(C1 - (B0 - GAP)) < 2, (C1, B0 - GAP)

    # ============================================================ G  DIVIDEND PER SHARE (right column, below B): line 11
    t11 = L(11)
    t_div, t_spl11, t_ten11, t_one11 = W(11, "dividend") - 0.05, W(11, "split") - 0.08, W(11, "ten") - 0.05, \
        W(11, "one") - 0.05
    G0 = B1 + GAP
    y = G0 + PAD
    s_dv = fit(res, "DIVIDEND PER SHARE", CW, "gilt", 0.02, cap=300)
    y_dv = y + cap_h(res, "gilt", s_dv)
    gilt("DIVIDEND PER SHARE", XR, y_dv, s_dv, align="center", glints=(t11 + 0.05,))
    R = 1180.0
    r_in = 0.43 * R
    rcx, rcy = XR, y_dv + 220 + R
    rd = add(Roundel(rcx, rcy, R, r_in, F.WEDGES, glass="green", t_light=t_div,
                     t_spokes=[t_spl11 + 0.045 * k for k in range(F.WEDGES)]))
    s_dc = fit(res, F.DIV_PRE_TXT, 2 * r_in * 0.80, "paint", 0.0, cap=420)
    pnt(F.DIV_PRE_TXT, rcx, rcy + cap_h(res, "paint", s_dc) / 2, s_dc, t_ten11, align="center", track=0.0,
        q_from=t_div + 0.1, light=rd, rgb=PAINT_G, swap=[(t_one11, F.DIV_POST_TXT)], hit=0.2)
    s_w = 230
    for k in range(F.WEDGES):
        wx, wy = rd.wedge_centre(k, 0.72)
        pnt(F.DIV_CENT_TXT, wx, wy + cap_h(res, "paint", s_w) / 2, s_w, t_one11 + 0.12 + 0.03 * k, align="center",
            track=0.0, light=rd, rgb=PAINT_G)
    s_eq = fit(res, F.DIV_EQ_TXT, CW * 0.8, "gilt", 0.02, cap=300)
    y_eq = rcy + R + 200 + cap_h(res, "gilt", s_eq)
    gilt(F.DIV_EQ_TXT, XR, y_eq, s_eq, t_one11 + 0.5, align="center", mode="write", dur=0.45)
    y_gs = y_eq + 120 + cap_h(res, "print", 150)
    cream("PER SHARE, BEFORE AND AFTER · " + F.QUOTE_SRC, XR, y_gs, 150, t_one11 + 0.5, align="center", track=0.05,
          max_w=CW, mode="fade")
    G1 = y_gs + PAD
    geo["G"] = (G0, G1)

    # ============================================================ left column below A: I (the lesson), H (why split?)
    t12, t13 = L(12), L(13)
    t_acc, t_emp, t_inv = W(12, "accessible") - 0.05, W(12, "employees") - 0.05, W(12, "investors") - 0.05
    t_bus, t_pri = W(13, "business") - 0.05, W(13, "price") - 0.05
    # I: THE LESSON
    I0 = A1 + GAP
    y = I0 + PAD
    s_ls = 280
    y_ls = y + cap_h(res, "gilt", s_ls)
    gilt("THE LESSON", XL, y_ls, s_ls, align="center", track=0.1, glints=(t13 + 0.1,))
    jb = (ax0, y_ls + 220, ax1, y_ls + 220 + 900)
    jb_p = add(Pane(*jb, glass="green", t_light=W(13, "value") - 0.15, came_w=46))
    s_jb = fit(res, "JUDGE THE BUSINESS", CW - 320, "paint", 0.03, cap=420)
    pnt("JUDGE THE BUSINESS", XL, (jb[1] + jb[3]) / 2 + cap_h(res, "paint", s_jb) / 2, s_jb, t_bus, align="center",
        track=0.03, light=jb_p, rgb=PAINT_G, hit=0.25)
    np_ = (ax0 + 150, jb[3] + 150, ax1 - 150, jb[3] + 150 + 700)
    np_p = add(Pane(*np_, glass="smoke", t_light=t_pri - 0.15, came_w=40, sound=None))
    s_np_ = fit(res, "NOT THE PRICE PER SHARE", (np_[2] - np_[0]) - 260, "paint", 0.03, cap=330)
    pnt("NOT THE PRICE PER SHARE", XL, (np_[1] + np_[3]) / 2 + cap_h(res, "paint", s_np_) / 2, s_np_, t_pri,
        align="center", track=0.03, light=np_p, rgb=PAINT_S)
    I1 = np_[3] + PAD
    geo["I"] = (I0, I1)
    # H: WHY SPLIT?
    H0 = I1 + GAP
    y = H0 + PAD
    s_wy = fit(res, "WHY SPLIT?", CW * 0.86, "gilt", 0.02, cap=520)
    y_wy = y + cap_h(res, "gilt", s_wy)
    gilt("WHY SPLIT?", XL, y_wy, s_wy, align="center", glints=(t12 + 0.05,))
    t_said = W(12, "said") - 0.05
    s_nr = 190
    y_nr = y_wy + 170 + cap_h(res, "printb", s_nr)
    cream("NVIDIA'S REASON:", XL, y_nr, s_nr, t_said, font="printb", align="center", track=0.12, mode="fade")
    s_ma = fit(res, "MORE ACCESSIBLE", CW * 0.8, "gilt", 0.03, cap=300)
    y_ma = y_nr + 150 + cap_h(res, "gilt", s_ma)
    gilt("MORE ACCESSIBLE", XL, y_ma, s_ma, t_acc, align="center", mode="write", dur=0.45, track=0.03)
    hp_w = (CW - 160) / 2
    hp_y0 = y_ma + 220
    hp_y1 = hp_y0 + 720
    hps = []
    s_hp = min(fit(res, "EMPLOYEES", hp_w - 200, "paint", 0.02), fit(res, "INVESTORS", hp_w - 200, "paint", 0.02), 340)
    for n, (word, tt, sub) in enumerate((("EMPLOYEES", t_emp, "EASIER TO GRANT"), ("INVESTORS", t_inv, "EASIER TO BUY"))):
        hx0 = ax0 + n * (hp_w + 160)
        p = add(Pane(hx0, hp_y0, hx0 + hp_w, hp_y1, glass="amber", t_light=tt - 0.1, came_w=40))
        pnt(word, hx0 + hp_w / 2, (hp_y0 + hp_y1) / 2 + cap_h(res, "paint", s_hp) / 2, s_hp, tt, align="center",
            track=0.02, light=p)
        cream(sub, hx0 + hp_w / 2, hp_y1 + 130 + cap_h(res, "printb", 180), 180, tt + 0.2, font="printb",
              align="center", track=0.06, mode="fade")
        hps.append(p)
    y_hs = hp_y1 + 130 + cap_h(res, "printb", 180) + 130 + cap_h(res, "print", 150)
    cream(F.QUOTE_SRC, XL, y_hs, 150, t12 + 0.3, align="center", track=0.05, max_w=CW,
          mode="fade")
    H1 = y_hs + PAD
    geo["H"] = (H0, H1)

    # ============================================================ camera
    # line 2: across to B's header and window
    boxB2 = (XR - BW / 2 - 40, B0 - 60, XR + BW / 2 + 40, wy1 + 120)
    frame(t2 + 0.4, *boxB2, rot=0.2, strength=0.28, light=(XR, (B0 + wy1) / 2 - 600))
    frame(t_ten2 + 0.3, *boxB2, rot=0.1, k=1.012, strength=0.3, light=(XR, ban[3]))
    frame(E(2) + 0.1, *boxB2, rot=0.0, k=1.02, strength=0.3, light=(XR, ban[3] + 400))
    # lines 3-6: up to C
    boxC3 = (XR - BW / 2 - 40, C0 - 60, XR + BW / 2 + 40, y_rec + 120)
    frame(t3 + 0.35, *boxC3, rot=-0.25, strength=0.3, light=(XR, (pn[1] + pn[3]) / 2))
    frame(t_ten3 + 0.4, *boxC3, rot=-0.15, k=1.012, strength=0.32, light=(XR, (pn[1] + pn[3]) / 2))
    boxC4 = boxC3                                                   # the +9 line stays whole in the frame
    frame(t4 + 0.3, *boxC4, rot=-0.05, strength=0.32, light=(XR, bn[3]))
    frame(t_tw4 + 0.3, *boxC4, rot=0.05, k=1.012, strength=0.32, light=(XR, bn[3]))
    frame(t5 + 0.25, *boxC4, rot=0.12, k=1.02, strength=0.32, light=(XR, (pn[1] + pn[3]) / 2))
    frame(t_hun5 + 0.4, *boxC4, rot=0.15, k=1.03, strength=0.32, light=(XR, (pn[1] + pn[3]) / 2))
    boxC6 = (XR - BW / 2 - 40, C0 - 60, XR + BW / 2 + 40, C1 + 60)
    frame(t6 + 0.3, *boxC6, rot=0.1, strength=0.32, light=(XR, (pn[3] + tk[3]) / 2))
    frame(E(6) + 0.1, *boxC6, rot=0.05, k=1.012, strength=0.32, light=(XR, tk[1]))
    # lines 7-8: down to the window
    boxW = (XR - BW / 2 - 40, B0 - 60, XR + BW / 2 + 40, y_sw + 140)
    frame(t7 + 0.4, *boxW, rot=-0.2, strength=0.28, light=(XR, (wy0 + wy1) / 2))
    frame(t_panes + 0.3, *boxW, rot=-0.1, k=1.012, strength=0.3, light=(XR, (wy0 + wy1) / 2))
    frame(L(8) + 0.2, *boxW, rot=0.0, k=1.02, strength=0.3, light=(XR, (wy0 + wy1) / 2 + 300))
    frame(t_comp + 0.3, *boxW, rot=0.1, k=1.025, strength=0.3, light=(XR, wy1 - 400))
    frame(max(E(8) + 0.12, t_comp + 0.5), *boxW, rot=0.12, k=1.03, strength=0.3, light=(XR, wy1 - 400))   # hold
    # lines 9-10: down to the table
    boxT = (XR - BW / 2 - 40, tb_y0 - 160, XR + BW / 2 + 40, B1 + 60)
    frame(t9 + 0.35, *boxT, rot=0.2, strength=0.3, light=(XR, rows["SHARES"][1]))
    frame(t_tw + 0.3, *boxT, rot=0.1, k=1.012, strength=0.32, light=(XR, rows["SHARES"][1]))
    frame(t10 + 0.3, *boxT, rot=0.0, k=1.02, strength=0.32, light=(XR, rows["PRICE"][1]))
    frame(t_after + 0.25, *boxT, rot=-0.1, k=1.025, strength=0.32, light=(XR, rows["VALUE"][0]))
    frame(max(E(10) + 0.1, t_after + 0.45), *boxT, rot=-0.12, k=1.03, strength=0.32, light=(XR, rows["VALUE"][0]))
    # line 11: down to G
    boxG = (XR - BW / 2 - 40, G0 - 60, XR + BW / 2 + 40, G1 + 60)
    frame(t11 + 0.35, *boxG, rot=-0.2, strength=0.3, light=(XR, rcy))
    frame(t_ten11 + 0.2, *boxG, rot=-0.1, k=1.015, strength=0.32, light=(XR, rcy))
    frame(E(11) + 0.1, *boxG, rot=0.0, k=1.03, strength=0.32, light=(XR, rcy + 300))
    # line 12: left to H
    boxH = (XL - BW / 2 - 40, H0 - 60, XL + BW / 2 + 40, H1 + 60)
    frame(t12 + 0.4, *boxH, rot=0.2, strength=0.3, light=(XL, (H0 + H1) / 2))
    frame(t_emp + 0.2, *boxH, rot=0.1, k=1.012, strength=0.32, light=(XL, (hp_y0 + hp_y1) / 2))
    frame(E(12) + 0.1, *boxH, rot=0.0, k=1.025, strength=0.32, light=(XL, (hp_y0 + hp_y1) / 2))
    # line 13: up to I
    boxI = (XL - BW / 2 - 40, I0 - 60, XL + BW / 2 + 40, I1 + 60)
    frame(t13 + 0.4, *boxI, rot=-0.15, strength=0.3, light=(XL, (I0 + I1) / 2))
    frame(t_pri + 0.25, *boxI, rot=-0.05, k=1.012, strength=0.32, light=(XL, (jb[3] + np_[1]) / 2))

    # ============================================================ the loop: up onto the frame-0 key of A
    hold0 = math.ceil((dur - 0.6) * 30) / 30
    t_A = hold0 - 0.06
    t_back = t_A - 0.6
    frame(t_back, *boxI, rot=0.0, k=1.018, strength=0.32, light=(XL, (jb[3] + np_[1]) / 2))
    a_key(t_A, k=1.0, rot=-0.3)

    def wob(t):
        hx = 7 * math.sin(t * 0.83 + 1.3) + 4 * math.sin(t * 1.71 + 0.2) + 2.5 * math.sin(t * 3.3)
        hy = 6 * math.sin(t * 0.67 + 2.1) + 3.5 * math.sin(t * 1.93 + 1.1) + 2 * math.sin(t * 2.9 + 0.5)
        hr = 0.12 * math.sin(t * 0.51 + 0.4) + 0.05 * math.sin(t * 1.37)
        return hx, hy, hr
    k0 = [k for k in film.cam_keys if k[0] == 0.0][0]
    w0 = wob(0.0)
    n0 = int(math.ceil((dur - 0.6) * 30))
    hold = [n / 30 for n in range(n0, int(math.floor(dur * 30)) + 1)] + [dur]
    assert t_A < hold[0] - 0.05 and t_back > t_pri + 0.5, ("no room for the loop hold", t_back, t_A, hold[0])
    for th in hold:
        w1 = wob(th)
        film.cam_keys.append((th, k0[1] + (w0[0] - w1[0]) / k0[3], k0[2] + (w0[1] - w1[1]) / k0[3], k0[3], k0[4] + w0[2] - w1[2]))
    f0 = [f for f in film.focus_keys if f[0] == 0.0][0]
    film.focus(dur - 0.6, *f0[1:])
    film.focus(dur, *f0[1:])
    film._cam = None
    for th in hold:
        c0_, c1_ = film.camera(0.0), film.camera(th)
        assert max(abs(a - b) for a, b in zip(c0_, c1_)) < 1e-3, (th, c0_, c1_)
    add(Band(film, 0.655, 0.012, top=False))                       # clean from 65.5 % down: the source line and
    add(Band(film, 0.066, 0.016, top=True))                        # the captions sit on the plain window
    add(Disclaimer(F.DISCLAIMER_TXT))
    cue("whoosh", t_back + 0.2, 0.3)
    cue("riser", t7 - 0.7, 0.14, dur=0.7)
    film._zA = zA
    film._layout = geo
    film._timing_report = T.report()
    return film
