"""095 KODAK INVENTED THE DIGITAL CAMERA. THEN IT LOST TO IT.  Vertical Short (1080x1920), this film's own DARKROOM
board (matte black wall under a red safelight, make_board.py), KODAK YELLOW accent, safelight red for the losses.
Remake of 042_kodak: every number comes from facts.py (the old spec's constants, source comments and asserts, plus
checks of every string shown); script.json fact_notes maps them line by line. Nothing was researched again.

One wall, one camera, one SPINE. A strip of film hangs down the middle of the darkroom wall: the timeline. The story's
prints and pages hang off it, right and left in turn, each at its year. At the twist the film strip turns into a
column of pixels (digital); at the bankruptcy the pixels below the break fall away. The camera zig-zags down the
spine and, on the last words, rewinds back up the whole strip to the opening frame (the Short loops):

                          A  HOOK (frame 0): HOW DID KODAK LOSE TO ITS OWN INVENTION?
                             Kodak Tower print | 1975 INVENTED IT -> 2012 CHAPTER 11
                                        |  (clip)
                                        |=|   B  1975 (right): STEVEN SASSON; a toaster drawn in line art (the size);
                                        |=|      3.6 KG; a 100 x 100 pixel picture writes on while SAVING TO TAPE
       C  FILM (left): the shop print   |=|      fills; 23 SECONDS; stamp PROTOTYPE ONLY
          FILM: THE CASH MACHINE;       |=|
          1996 statement (typeset);     |=|
          $15.97B                       |=|
                    THE TWIST  ------>  ::::  (the film strip turns into pixels)
                                        ::::  D  2005 (right): EasyShare print; NO. 1; 24.9% of US sales
       E  THE CATCH (left): gross       ::::
          margin bars 48% -> 15%        ::::
                                        ::::  F  2012 (right): the Kodak Tower at dusk, CHAPTER 11 stamp;
                                         ' '     sales $15.97B -> $6.02B; FEB 9, 2012: the 10-K sentence,
       G  THE LESSON (left)              . .     highlighted (the pixels below the break fall away)

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero in the
top 70 % / left 88 % of the frame; kit.CaptionBand keeps the caption band clean. Every time comes from the voice
(kit.Timing: heard word times). Figures land with Land() or as fixed Txt: never a rolling in-between number.

Items written here (reusable): FilmStrip (a hanging strip of film that unspools down to a keyed point, with frames,
sprocket holes lit by the safelight and year stops), PixelColumn (the strip's digital continuation: cells that load
downward and fall away below a break), HangPrint (a print hanging from a drying line on pegs, swinging in), Wire (the
drying line), Glow (a soft safelight pool on the wall), Toaster (line art that draws itself on), PixelPic (a tiny
picture written on row by row, drawn with hard pixels), SaveBar (a progress bar), Statement (a typeset statement page
with named rows and grey rows), VBar / HBar (bars to scale). Veil is from 080, typeset()/swipe() from 084.
"""
import math
import pathlib
import sys

import numpy as np
import skia

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))                                    # films/_kit
sys.path.insert(0, str(HERE))                                                    # facts.py, make_board.py
import kit                                                                       # noqa: E402
import facts as F                                                                # noqa: E402
import make_board as BOARD                                                       # noqa: E402
from kit import Cam, CaptionBand, Num, Tag, Timing, Txt, fit  # noqa: E402
from engine import (LOOKS, SAMPLING, Film, Item, PaperDoc, PenMark, Print, Stamp, clamp, draw_text,  # noqa: E402
                    ease_in_out, ease_out_back, ease_out_cubic, paint, paper_fill, partial_path, ramp, text_width,
                    tile_image)

# ------------------------------------------------------------------ the look
INK = (247, 240, 230)            # warm white type
MUTE = (206, 172, 160)           # small print under the safelight
YEL = (255, 186, 26)             # Kodak yellow: the one accent (film, the years, the big figures)
RED = (242, 64, 48)              # safelight red, brightened: the losses (stamps, the 2011 bar)
DARK = (26, 12, 10)              # type on a yellow block
SAFE = (190, 30, 20)             # the safelight's glow on the wall
BG = (14, 8, 8)
FILMBASE = (13, 9, 9)
RAILC = (30, 20, 19)
EDGE = (226, 120, 48)            # edge printing on the film (orange)
PAPER_INK = (34, 30, 26)

# ------------------------------------------------------------------ the board
CW = 3300                        # cluster width
XR, XL = 2550, -2650             # right / left cluster centres (the spine is x = 0; left ones sit further out
                                 # so the spine stays in the right 12 % of their frames)
SW = 1000                        # spine (film strip) width
FH = kit.FORMATS["short"]["fh"]
ZMAX = 0.9


def lerp(a, b, u):
    return tuple(int(x + (y - x) * u) for x, y in zip(a, b))


def Land(x, y, size, value, t, **k):
    """A figure that lands at once on its word: no roll (start = value), so no frame ever shows a passing number."""
    return Num(x, y, size, value, t, dur=0.01, start=value, **k)


def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


# ------------------------------------------------------------------ items
class Glow(Item):
    """A soft pool of safelight on the wall (screen blend), so the dark board is never flat."""
    z = -90

    def __init__(self, x, y, r, a=0.28, rgb=SAFE, t_in=-2.0):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.r, self.a, self.rgb = x, y, r, a, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r)

    def draw(self, c, res, t):
        g = skia.GradientShader.MakeRadial(skia.Point(self.x, self.y), self.r,
                                           [skia.Color(*self.rgb, int(255 * self.a)), skia.Color(*self.rgb, int(255 * self.a * 0.35)),
                                            skia.Color(*self.rgb, 0)], [0.0, 0.45, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawCircle(self.x, self.y, self.r, p)


class Veil(Item):
    """(from 080) Lets an old cluster sink back into the board: the board's own texture drawn over a world rectangle
    (same world-anchored tiles, so no patch shows). t_out lifts it."""
    z = 90

    def __init__(self, film, x0, y0, x1, y1, t_in, t_out=None, strength=0.92, dur=0.5):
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


class FilmStrip(Item):
    """A strip of film hanging down the wall: dark base, sprocket holes lit red from behind, frames, orange edge
    numbers. It unspools from y0 down to the keyed end point keys=[(t, y_end), ...]. stops = [dict(i=frame index,
    t=when it lights, label="1975", img=photo key or None)]: the frame gets a yellow bracket and its year in the rail.
    t_cut: the strip ends at y_cut from then on (the end turns into pixels)."""
    z = 6

    def __init__(self, x, y0, y1, w, keys, stops=(), seed=3):
        super().__init__(min(k[0] for k in keys) - 0.01, None, None, False)
        self.x, self.y0, self.y1, self.w = x, y0, y1, w
        self.keys = sorted(keys)
        self.stops = {s["i"]: s for s in stops}
        self.rail = 0.17 * w
        self.fw = w - 2 * self.rail - 0.02 * w
        self.gap = 0.07 * w
        self.fh = self.fw * 1.45
        self.pitch = self.fh + self.gap
        self.pp = self.pitch / 6                                    # sprocket pitch
        self.pw, self.ph = 0.085 * w, 0.06 * w                      # sprocket hole (across, along)
        rng = np.random.default_rng(seed)
        self.tone = [rng.uniform(0.0, 1.0) for _ in range(400)]

    def frame_y(self, i):
        """Top of frame i (world y)."""
        return self.y0 + self.gap / 2 + i * self.pitch

    def frame_mid(self, i):
        return self.x, self.frame_y(i) + self.fh / 2

    def y_end(self, t):
        ks = self.keys
        if t <= ks[0][0]:
            return ks[0][1]
        for (ta, ya), (tb, yb) in zip(ks, ks[1:]):
            if t < tb:
                return ya + (yb - ya) * ease_in_out((t - ta) / max(1e-6, tb - ta))
        return ks[-1][1]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y0 - 400, self.x + self.w, self.y1 + 400)

    def draw(self, c, res, t):
        ye = min(self.y1, self.y_end(t))
        v = res.view
        top, bot = max(self.y0, v.top() - 300), min(ye, v.bottom() + 300)
        if bot <= top:
            return
        x0, x1 = self.x - self.w / 2, self.x + self.w / 2
        c.drawRect(skia.Rect.MakeLTRB(x0 + 40, top + 50, x1 + 40, bot + 50), paint((0, 0, 0), 0.6, blur=50))
        c.drawRect(skia.Rect.MakeLTRB(x0, top, x1, bot), paint(FILMBASE))
        for xa, xb in ((x0, x0 + self.rail), (x1 - self.rail, x1)):
            c.drawRect(skia.Rect.MakeLTRB(xa, top, xb, bot), paint(RAILC))
        # a soft sheen down the strip (celluloid catching the safelight)
        g = skia.GradientShader.MakeLinear([skia.Point(x0, 0), skia.Point(x1, 0)],
                                           [skia.Color(120, 40, 30, 0), skia.Color(150, 50, 36, 34), skia.Color(120, 40, 30, 0)],
                                           [0.15, 0.32, 0.6])
        sp = skia.Paint(AntiAlias=True); sp.setShader(g)
        c.drawRect(skia.Rect.MakeLTRB(x0, top, x1, bot), sp)
        # sprocket holes, lit from behind by the safelight
        j0 = max(0, int((top - self.y0) / self.pp) - 1)
        j1 = int((bot - self.y0) / self.pp) + 1
        for j in range(j0, j1 + 1):
            py = self.y0 + (j + 0.5) * self.pp - self.ph / 2
            if py + self.ph > bot or py < self.y0:
                continue
            for cx in (x0 + self.rail / 2, x1 - self.rail / 2):
                c.drawRRect(rrect(cx - self.pw / 2, py, cx + self.pw / 2, py + self.ph, self.ph * 0.25), paint((176, 52, 36), 0.85))
                c.drawRRect(rrect(cx - self.pw / 2, py, cx + self.pw / 2, py + self.ph * 0.35, self.ph * 0.2), paint((236, 120, 80), 0.25))
        # frames
        i0 = max(0, int((top - self.y0) / self.pitch) - 1)
        i1 = int((bot - self.y0) / self.pitch) + 1
        for i in range(i0, i1 + 1):
            fy = self.frame_y(i)
            if fy >= bot:
                break
            fb = min(fy + self.fh, bot)
            r = skia.Rect.MakeLTRB(self.x - self.fw / 2, fy, self.x + self.fw / 2, fb)
            k = self.tone[i % len(self.tone)]
            base = lerp((34, 24, 22), (58, 40, 36), k)
            c.drawRect(r, paint(base))
            st = self.stops.get(i)
            lit = st is not None and t >= st["t"]
            if st and st.get("img"):
                a = 0.5 + 0.4 * ramp(t, st["t"], 0.4) if lit else 0.5
                img = res.image(st["img"])
                iw, ih = img.width(), img.height()
                s = max(self.fw / iw, self.fh / ih)                 # cover the window
                sw, sh = self.fw / s, self.fh / s
                src = skia.Rect.MakeXYWH((iw - sw) / 2, (ih - sh) / 2, sw, sh)
                c.save(); c.clipRect(r)
                ip = skia.Paint(AntiAlias=True); ip.setAlphaf(a)
                c.drawImageRect(img, src, skia.Rect.MakeLTRB(r.left(), fy, r.right(), fy + self.fh), SAMPLING, ip)
                c.restore()
            c.drawRect(r, paint((0, 0, 0), 0.5, stroke=10))
            # edge numbers in the right rail (frame numbers), years at the stops (left rail, yellow)
            ny = fy + self.fh * 0.5
            if ny < bot:
                c.save(); c.translate(x1 - self.rail * 0.5, ny); c.rotate(90)
                draw_text(c, res, f"{i + 1}", 0, self.rail * 0.18, self.rail * 0.5, "cond", EDGE, 0.55, 0.08, "center")
                c.restore()
            if lit and fb > fy + self.fh * 0.6:
                u = ease_out_cubic(ramp(t, st["t"], 0.35))
                pad = 26
                c.drawRect(r.makeOutset(pad, pad), paint(YEL, 0.95 * u, stroke=20))
                c.save(); c.translate(x0 + self.rail * 0.5, ny); c.rotate(-90)
                draw_text(c, res, st["label"], 0, self.rail * 0.22, self.rail * 0.62, "cond", YEL, u, 0.08, "center")
                c.restore()
        # the leading end: a clean cut with a little highlight
        if ye < self.y1 and ye <= v.bottom() + 300:
            c.drawLine(x0, ye, x1, ye, paint((90, 50, 40), 0.7, stroke=6))


class Clip(Item):
    """The steel clip the film strip hangs from (top of the spine), with its wire."""
    z = 16

    def __init__(self, x, y, w, t_in=-2.0):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.w = x, y, w

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w * 3, self.y - self.w, self.x + self.w * 3, self.y + self.w)

    def draw(self, c, res, t):
        w = self.w; x, y = self.x, self.y
        c.drawLine(x - w * 2.6, y - w * 0.55, x + w * 2.6, y - w * 0.55, paint((150, 118, 108), 0.8, stroke=10))
        c.drawRRect(rrect(x - w / 2 + 20, y - w * 0.32 + 30, x + w / 2 + 20, y + w * 0.32 + 30, 30), paint((0, 0, 0), 0.5, blur=30))
        c.drawRRect(rrect(x - w / 2, y - w * 0.32, x + w / 2, y + w * 0.32, 30), paint((150, 150, 156)))
        c.drawRRect(rrect(x - w / 2, y - w * 0.32, x + w / 2, y - w * 0.1, 30), paint((205, 205, 212), 0.6))
        c.drawCircle(x, y - w * 0.55, w * 0.12, paint((120, 120, 126)))
        c.drawLine(x, y - w * 0.55, x, y - w * 0.3, paint((120, 120, 126), 1, stroke=14))


class PixelColumn(Item):
    """The spine after the twist: square cells that load downward from t0 to t1 (a column of pixels where the film
    strip was). With t_break, the cells below y_break drop away (gravity, a spin, a fade) one after another."""
    z = 6

    def __init__(self, x, y0, y1, w, t0, t1, cols=5, y_break=None, t_break=None, seed=7):
        super().__init__(t0 - 0.01, None, None, False)
        self.x, self.y0, self.w, self.t0, self.t1, self.cols = x, y0, w, t0, t1, cols
        self.cell = w / cols
        self.rows = int((y1 - y0) / self.cell)
        self.y1 = y0 + self.rows * self.cell
        self.y_break, self.t_break = y_break, t_break
        rng = np.random.default_rng(seed)
        n = self.rows * cols
        self.lv = rng.uniform(0.12, 0.62, n)
        self.jit = rng.uniform(-0.06, 0.06, n)
        self.fall = [(rng.uniform(0.0, 0.9), rng.uniform(-260, 260), rng.uniform(-200, 200)) for _ in range(n)]

    def appear(self, r, k):
        return self.t0 + (self.t1 - self.t0) * (r / max(1, self.rows - 1)) + self.jit[r * self.cols + k]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w * 2, self.y0 - 200, self.x + self.w * 2, self.y1 + 9000)

    def draw(self, c, res, t):
        v = res.view
        x0 = self.x - self.w / 2
        g = self.cell * 0.12
        r0 = max(0, int((v.top() - 3000 - self.y0) / self.cell))
        r1 = min(self.rows - 1, int((v.bottom() + 300 - self.y0) / self.cell))
        for r in range(r0, r1 + 1):
            cy0 = self.y0 + r * self.cell
            for k in range(self.cols):
                ta = self.appear(r, k)
                if t < ta:
                    continue
                i = r * self.cols + k
                a = ramp(t, ta, 0.12)
                lv = self.lv[i]
                flash = 1 - ramp(t, ta, 0.35)
                rgb = lerp(lerp((40, 34, 32), INK, lv), YEL, 0.85 * flash)
                dx = dy = rot = 0.0
                if self.t_break is not None and cy0 >= self.y_break and t >= self.t_break:
                    d, vx, vr = self.fall[i]
                    tt = t - (self.t_break + d * 0.6 + (cy0 - self.y_break) / self.cell * 0.03)
                    if tt > 0:
                        dy = 0.5 * 9000 * tt * tt
                        dx = vx * tt
                        rot = vr * tt
                        a *= 1 - ramp(tt, 0.35, 0.6)
                if a <= 0:
                    continue
                cx = x0 + k * self.cell + self.cell / 2 + dx
                cy = cy0 + self.cell / 2 + dy
                c.save(); c.translate(cx, cy); c.rotate(rot)
                s = self.cell / 2 - g / 2
                c.drawRect(skia.Rect.MakeLTRB(-s, -s, s, s), paint(rgb, a))
                c.restore()


class Wire(Item):
    """A drying line across the wall: a thin cable with a slight sag that draws on from its left end."""
    z = 7

    def __init__(self, x0, x1, y, t_in, sag=40, dur=0.45):
        super().__init__(t_in, None, None, False)
        self.x0, self.x1, self.y, self.sag, self.dur = x0, x1, y, sag, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 50, self.y - 100, self.x1 + 50, self.y + self.sag + 100)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        if u <= 0:
            return
        p = skia.Path(); p.moveTo(self.x0, self.y)
        p.quadTo((self.x0 + self.x1) / 2, self.y + 2 * self.sag, self.x1, self.y)
        seg = partial_path(p, u)
        c.drawPath(seg, paint((0, 0, 0), 0.5, stroke=12, blur=8))
        c.drawPath(seg, paint((160, 128, 118), 0.9, stroke=9))
        for xx in (self.x0, self.x1):
            if xx == self.x0 or u >= 1:
                c.drawCircle(xx, self.y, 22, paint((120, 100, 94), 0.9))


def draw_peg(c, x, y, h, a=1.0):
    """A wooden clothes peg holding the print's top edge at (x, y): two jaws and a steel spring."""
    w = h * 0.3
    c.drawRRect(rrect(x - w / 2 + 12, y - h * 0.55 + 18, x + w / 2 + 12, y + h * 0.45 + 18, w * 0.3), paint((0, 0, 0), 0.5 * a, blur=16))
    c.drawRRect(rrect(x - w / 2, y - h * 0.55, x + w / 2, y + h * 0.45, w * 0.3), paint((196, 160, 116), a))
    c.drawLine(x, y - h * 0.5, x, y + h * 0.42, paint((120, 92, 62), a, stroke=w * 0.07))
    c.drawRect(skia.Rect.MakeLTRB(x - w * 0.62, y - h * 0.12, x + w * 0.62, y - h * 0.02), paint((176, 176, 182), a))


class HangPrint(Print):
    """A print hanging from the drying line on pegs: it drops onto the line and swings to rest about its top edge.
    (x, y_top) = the top centre (on the wire). pegs = fractions of the width where the pegs bite."""
    z = 10

    def __init__(self, key, x, y_top, w, t_in, pegs=(0.5,), rot=0.0, swing=4.0, t_out=None, sfx=True):
        super().__init__(key, x, y_top, w, rot=rot, t_in=t_in, t_out=t_out, pin=False, border=0.03, sfx=sfx)
        self.y_top, self.pegs, self.swing = y_top, pegs, swing

    def outer_h(self, meta):
        w, h = self.size_from(meta)
        b = self.border * min(w, h)
        return h + 2 * b

    def bounds(self, res):
        W, H = self.outer(res)
        return skia.Rect.MakeLTRB(self.x - W, self.y_top - 400, self.x + W, self.y_top + H + 400)

    def cues(self):
        return [("pop", self.t_in, 0.7, {})]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.1) * self.fade(t)
        if a <= 0:
            return
        w, h = self.size(res)
        b = self.border * min(w, h)
        W, H = w + 2 * b, h + 2 * b
        dt = max(0.0, t - self.t_in)
        drop = (1 - ease_out_back(ramp(t, self.t_in, 0.38), 1.3)) * -380
        ang = self.swing * math.exp(-dt * 2.6) * math.sin(dt * 7.5 + 0.9) if dt > 0 else 0.0
        c.save()
        c.translate(self.x, self.y_top + drop); c.rotate(self.rot + ang)
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + 30, 40, W, H), paint((0, 0, 0), 0.6 * a, blur=40))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, 0, W, H), a, 1.0)
        ip = skia.Paint(AntiAlias=True); ip.setAlphaf(a)
        c.drawImageRect(res.image(self.key), skia.Rect.MakeXYWH(-w / 2, b, w, h), SAMPLING, ip)
        if self.dim:
            d = self.dim(t)
            if d > 0:
                c.drawRect(skia.Rect.MakeXYWH(-W / 2, 0, W, H), paint((0, 0, 0), d * a))
        for f in self.pegs:
            draw_peg(c, -W / 2 + f * W, 10, max(150, 0.075 * W), a)
        c.restore()


class Toaster(Item):
    """A toaster in line art (a size comparison, not the camera) that draws itself on, stroke by stroke.
    (x, y) = centre of the body, w = body width."""
    z = 20

    def __init__(self, x, y, w, t_in, dur=1.1, rgb=INK, width=26, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y, self.w, self.dur, self.rgb, self.wd = x, y, w, dur, rgb, width
        h = w * 0.6
        self.h = h
        paths = []
        body = skia.Path(); body.addRRect(rrect(-w / 2, -h / 2, w / 2, h / 2, w * 0.16)); paths.append(body)
        line = skia.Path(); line.moveTo(-w * 0.4, h * 0.2); line.lineTo(w * 0.4, h * 0.2); paths.append(line)
        for sx in (-0.2, 0.2):                                      # two slices peeking out of the slots
            p = skia.Path()
            x0, x1 = w * (sx - 0.15), w * (sx + 0.15)
            p.moveTo(x0, -h / 2 + 4); p.lineTo(x0, -h * 0.72)
            p.cubicTo(x0 - w * 0.03, -h * 0.98, x1 + w * 0.03, -h * 0.98, x1, -h * 0.72)
            p.lineTo(x1, -h / 2 + 4)
            paths.append(p)
        lever = skia.Path(); lever.moveTo(w / 2, -h * 0.1); lever.lineTo(w * 0.62, -h * 0.1); lever.lineTo(w * 0.62, h * 0.02)
        lever.lineTo(w / 2, h * 0.02); paths.append(lever)
        knob = skia.Path(); knob.addCircle(w * 0.3, h * 0.33, h * 0.07); paths.append(knob)
        for fx in (-0.33, 0.33):
            f = skia.Path(); f.moveTo(w * fx - w * 0.06, h / 2); f.lineTo(w * fx - w * 0.06, h * 0.58)
            f.lineTo(w * fx + w * 0.06, h * 0.58); f.lineTo(w * fx + w * 0.06, h / 2); paths.append(f)
        self.paths = paths

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.h * 1.3, self.x + self.w, self.y + self.h)

    def cues(self):
        return [("pencil", self.t_in, 0.5, {"dur": round(self.dur, 2)})]

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, self.dur)
        a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        n = len(self.paths)
        c.save(); c.translate(self.x, self.y)
        for k, p in enumerate(self.paths):
            uk = clamp(u * n * 0.55 - k * 0.45)
            if uk <= 0:
                continue
            seg = partial_path(p, ease_out_cubic(uk))
            sp = paint(self.rgb, 0.92 * a, stroke=self.wd)
            sp.setStrokeCap(skia.Paint.kRound_Cap); sp.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(seg, sp)
        c.restore()


class PixelPic(Item):
    """A tiny picture (assets/prep/pixels100.png, 100 x 100) drawn with hard square pixels and written on row by row
    from t0 to t1, a bright scan line at the writing edge. (x, y) = top-left, size = side in world px."""
    z = 20

    def __init__(self, x, y, size, t0, t1, key="pixels100.png"):
        super().__init__(t0 - 0.3, None, None, False)
        self.x, self.y, self.size, self.t0, self.t1, self.key = x, y, size, t0, t1, key

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 200, self.y - 200, self.x + self.size + 200, self.y + self.size + 200)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.25) * self.fade(t)
        if a <= 0:
            return
        S = self.size
        r = skia.Rect.MakeXYWH(self.x, self.y, S, S)
        c.drawRect(r.makeOffset(30, 40), paint((0, 0, 0), 0.6 * a, blur=40))
        c.drawRect(r.makeOutset(40, 40), paint((20, 14, 13), a))
        c.drawRect(r.makeOutset(40, 40), paint((120, 96, 88), 0.8 * a, stroke=8))
        u = ramp(t, self.t0, self.t1 - self.t0)
        rows = int(100 * u + 1e-6)
        if rows > 0:
            img = res.image(self.key)
            c.save(); c.clipRect(skia.Rect.MakeXYWH(self.x, self.y, S, S * rows / 100))
            ip = skia.Paint(); ip.setAlphaf(a)
            c.drawImageRect(img, skia.Rect.MakeXYWH(0, 0, 100, 100), r,
                            skia.SamplingOptions(skia.FilterMode.kNearest, skia.MipmapMode.kNone), ip)
            c.restore()
        if 0 < u < 1:
            yy = self.y + S * rows / 100
            c.drawRect(skia.Rect.MakeLTRB(self.x, yy - 6, self.x + S, yy + S / 100 + 6), paint(YEL, 0.9 * a))
            c.drawRect(skia.Rect.MakeLTRB(self.x, yy - 40, self.x + S, yy + 40), paint(YEL, 0.25 * a, blur=30))


class SaveBar(Item):
    """A progress bar that fills from t0 to t1 (linear: a clock, not a figure). (x, y) = left end, top."""
    z = 20

    def __init__(self, x, y, w, h, t0, t1, t_in=None, rgb=YEL):
        super().__init__(t0 - 0.25 if t_in is None else t_in, None, None, False)
        self.x, self.y, self.w, self.h, self.t0, self.t1, self.rgb = x, y, w, h, t0, t1, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 100, self.y - 100, self.x + self.w + 100, self.y + self.h + 100)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.2) * self.fade(t)
        if a <= 0:
            return
        r = rrect(self.x, self.y, self.x + self.w, self.y + self.h, self.h / 2)
        c.drawRRect(r, paint((44, 30, 28), a))
        c.drawRRect(r, paint(MUTE, 0.6 * a, stroke=8))
        u = ramp(t, self.t0, self.t1 - self.t0)
        if u > 0:
            fw = max(self.h, self.w * u)
            c.drawRRect(rrect(self.x, self.y, self.x + fw, self.y + self.h, self.h / 2), paint(self.rgb, a))


class Statement(Item):
    """A statement page typeset for the film (a recreation): header lines, then rows. Each row is (label, value) with
    real words and figures, or None for a grey bar (never filler words). (x, y_top) = top centre."""
    z = 12

    def __init__(self, x, y_top, w, header, rows, t_in, size=120, lead=1.75, rot=0.0, seed=5, t_out=None):
        super().__init__(t_in, t_out, None, True)
        self.x, self.y_top, self.w, self.header, self.rows, self.size, self.lead, self.rot = x, y_top, w, header, rows, size, lead, rot
        hh = sum(s * 1.5 for _, s, _ in header)
        self.row0 = 0.08 * w + hh + size * 0.9
        self.h = self.row0 + len(rows) * size * lead + size * 0.9
        rng = np.random.default_rng(seed)
        self.lens = [rng.uniform(0.35, 0.6) for _ in rows]

    def row_y(self, i):
        """World y of row i's baseline."""
        return self.y_top + self.row0 + i * self.size * self.lead + self.size * 0.35

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y_top - 400, self.x + self.w, self.y_top + self.h + 400)

    def cues(self):
        return [("pop", self.t_in, 0.7, {})]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.12) * self.fade(t)
        if a <= 0:
            return
        lift = 1 - ease_out_cubic(ramp(t, self.t_in, 0.45))
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y_top + H / 2 - lift * 120); c.rotate(self.rot + 2.5 * lift)
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + 30, -H / 2 + 40, W, H), paint((0, 0, 0), 0.6 * a, blur=40))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), a, 1.0)
        y = -H / 2 + 0.08 * W
        for txt, s, font in self.header:
            draw_text(c, res, txt, 0, y + s, s, font, PAPER_INK, a, 0.06 if font == "cond" else 0.02, "center")
            y += s * 1.5
        c.drawLine(-W * 0.42, y + self.size * 0.2, W * 0.42, y + self.size * 0.2, paint(PAPER_INK, 0.7 * a, stroke=6))
        for i, row in enumerate(self.rows):
            yy = self.row_y(i) - (self.y_top + H / 2)
            if row is None:
                c.drawLine(-W * 0.42, yy - self.size * 0.3, -W * 0.42 + W * 0.84 * self.lens[i], yy - self.size * 0.3,
                           paint((150, 140, 124), 0.55 * a, stroke=self.size * 0.34))
                c.drawLine(W * 0.42 - W * 0.12, yy - self.size * 0.3, W * 0.42, yy - self.size * 0.3,
                           paint((150, 140, 124), 0.45 * a, stroke=self.size * 0.34))
                continue
            label, val = row
            draw_text(c, res, label, -W * 0.42, yy, self.size, "serif", PAPER_INK, a, 0.0, "left")
            draw_text(c, res, val, W * 0.42, yy, self.size, "serif", PAPER_INK, a, 0.0, "right")
        c.restore()


class VBar(Item):
    """A vertical bar that grows up from base_y to height h (to scale) from t_in over dur."""
    z = 20

    def __init__(self, x, base_y, w, h, t_in, dur=0.45, rgb=YEL):
        super().__init__(t_in, None, None, False)
        self.x, self.base, self.w, self.hh, self.dur, self.rgb = x, base_y, w, h, dur, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.base - self.hh - 300, self.x + self.w, self.base + 100)

    def top(self):
        return self.base - self.hh

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        r = skia.Rect.MakeLTRB(self.x - self.w / 2, self.base - self.hh * u, self.x + self.w / 2, self.base)
        c.drawRect(r.makeOutset(40, 40), paint(self.rgb, 0.16 * a, blur=60))
        kit._grad_bar(c, r, self.rgb, a, True, 22)


class HBar(Item):
    """A horizontal bar: a dim full-length track (optional) and a fill of `frac` that grows from the left."""
    z = 20

    def __init__(self, x, y, w, h, frac, t_in, dur=0.5, rgb=YEL, track=True, t_track=None):
        super().__init__(min(t_in, t_track if t_track is not None else t_in), None, None, False)
        self.x, self.y, self.w, self.h, self.frac, self.t_fill, self.dur, self.rgb, self.track = x, y, w, h, frac, t_in, dur, rgb, track
        self.t_track = t_in if t_track is None else t_track

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 100, self.y - 100, self.x + self.w + 100, self.y + self.h + 100)

    def draw(self, c, res, t):
        a = self.fade(t)
        if self.track:
            ta = ramp(t, self.t_track, 0.25) * a
            if ta > 0:
                c.drawRRect(rrect(self.x, self.y, self.x + self.w, self.y + self.h, 18), paint((58, 38, 34), ta))
        u = ease_out_cubic(ramp(t, self.t_fill, self.dur))
        if u > 0 and a > 0:
            kit._grad_bar(c, skia.Rect.MakeLTRB(self.x, self.y, self.x + self.w * self.frac * u, self.y + self.h), self.rgb, a, False, 18)


def typeset(res, x, y_top, w, header, sentence, size, t_in, rot=0.0, lead=1.5, extra_rows=1, seed=21):
    """(from 084) A PaperDoc sized to its sentence: header lines, one grey row, the real sentence, grey rows.
    (x, y_top) = top centre. Returns the PaperDoc (its .h is the page height)."""
    probe = PaperDoc(0, 0, w, 1000, sentence=sentence, sentence_size=size)
    n = len(probe.wrap(res))
    rg = size * lead
    hh = sum(s * 1.45 for _, s, _ in header)
    rows = n + 1 + extra_rows
    h = (hh + (rows + 1.0) * rg) / 0.89
    row_start = (0.09 * h + hh + 0.75 * rg) / h
    return PaperDoc(x, y_top + h / 2, w, h, rot=rot, t_in=t_in, rows=rows, sentence=sentence, sentence_row=1, sentence_size=size,
                    row_gap=rg, row_start=row_start, header=header, seed=seed, pin=False)


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()                                                   # assets/prep/darkroom.png + pixels100.png (once)
    look = dict(LOOKS["wall"], board="darkroom.png", bg=BG, grade=(1.02, 0.99, 0.97), dim=(6, 2, 2), glow=0.26,
                vignette=0.62, grain=0.026, curve=0.26)
    film = Film(dur, fps=30, look=look)
    S = kit.use_look("wall")
    kit._cur.update(ink=INK, mute=MUTE, accent=YEL, good=YEL, bad=RED, on_accent=DARK, dim=(6, 2, 2), panel=(30, 18, 16),
                    rail=(70, 44, 40))
    S.ink, S.mute, S.accent, S.good, S.bad = INK, MUTE, YEL, YEL, RED
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame: no dip to black
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    add(CaptionBand(film))
    meta = doc.meta

    def tw(text, size, track=0.04, font="cond"):
        return text_width(res, text, size, font, track)

    def blk(t, x, y0, y1, k=1.0, rot=0.0, strength=0.32, light=None, dy=0.0, w=CW + 300, zmax=ZMAX, radius=None):
        """Frame the block y0..y1 (width w) of column x in the safe box (zoom capped at zmax, times k); the light on
        `light` (default the block centre). Returns the zoom."""
        z = min(zmax, cam.fit(w, y1 - y0, 0.93)) * k
        cy = (y0 + y1) / 2 + dy
        F_ = cam.F
        cam(t, x, cy, z, rot, radius=radius or 0.42 * FH / z, strength=strength, light=light or (x, cy),
            at=F_["safe_h"] / 2, ax=F_["safe_w"] / 2)
        return z

    def ctop(t, x, ytop, zoom, rot=0.0, strength=0.28, light=None):
        """Camera key with the frame's TOP edge at world y = ytop and column x in the middle of the safe width."""
        cam(t, x, ytop, zoom, rot, at=0.0, ax=cam.F["safe_w"] / 2, light=light or (x, ytop + 0.35 * FH / zoom),
            radius=0.45 * FH / zoom, strength=strength)
        return zoom

    def hang_h(key, w):
        m = meta[key]
        h = w * m["h"] / m["w"]
        return h + 2 * 0.03 * min(w, h)

    # ============================================================ A  HOOK (frame 0): line 1
    HW = 3600
    HT = 0
    q_lines = ["HOW DID KODAK", "LOSE TO ITS OWN", "INVENTION?"]
    qs = min(fit(res, ln, HW, "cond", 0.04, cap=760) for ln in q_lines)
    y = HT + qs * 0.82
    q_items = []
    for i, ln in enumerate(q_lines):
        q_items.append(add(Txt(ln, 0, y, qs, -2.0, rgb=YEL if i == len(q_lines) - 1 else INK, track=0.04)))
        if i < len(q_lines) - 1:
            y += qs * 0.98
    add(PenMark("underline", 0, y + qs * 0.13, tw(q_lines[-1], qs) * 1.04, qs * 0.05, t_in=-1.0, dur=0.3,
                width=max(24, qs * 0.035), seed=2, rgb=YEL, sfx=False))
    row_top = y + qs * 0.32 + 260
    PW = 1750                                                      # the tower print, left
    px = -HW / 2 + PW / 2
    wire_y = row_top
    add(Wire(-HW / 2 - 300, HW / 2 + 200, wire_y - 10, -2.0, sag=25))
    tower = add(HangPrint("P01", px, wire_y, PW, -2.0, pegs=(0.5,), rot=-0.6, sfx=False))
    ph = hang_h("P01", PW)
    # the payoff column, right of the print: 1975 INVENTED IT -> 2012 CHAPTER 11
    cx = -HW / 2 + PW + 160 + (HW - PW - 160) / 2
    colw = HW - PW - 160
    YS = min(820, fit(res, "1975", colw * 0.98, "cond", 0.03))
    LS = min(250, fit(res, "INVENTED IT", colw, "cond", 0.06))
    yy = wire_y + 140 + YS * 0.86
    t_75 = W(1, "nineteen") - 0.05
    add(Txt("1975", cx, yy, YS, -2.0, rgb=YEL, track=0.03))
    add(Txt("INVENTED IT", cx, yy + LS * 1.3, LS, -2.0, rgb=INK, track=0.06))
    ay0 = yy + LS * 1.3 + 140
    ay1 = ay0 + 330
    add(kit._Rule(cx, ay0, cx, ay1, -2.0, MUTE, width=14))
    add(PenMark("arrow", cx, ay1 - 10, 120, 0, t_in=-2.0, dur=0.01, width=14, rot=90, rgb=MUTE, sfx=False))
    yy2 = ay1 + 120 + YS * 0.86
    add(Txt("2012", cx, yy2, YS, -2.0, rgb=RED, track=0.03))
    add(Txt("CHAPTER 11", cx, yy2 + LS * 1.3, LS, -2.0, rgb=INK, track=0.06))
    HB = max(wire_y + ph, yy2 + LS * 1.3 + 60)
    add(Txt("PHOTO: KODAK TOWER, ROCHESTER", px, wire_y + ph + 210, 150, -2.0, rgb=MUTE, track=0.08, max_w=PW))
    HB = max(HB, wire_y + ph + 260)
    add(Glow(-300, (HT + HB) / 2, 4200, a=0.30))
    # frame 0 and the end: the same key (the Short loops on a still frame)
    z0 = min(ZMAX, cam.fit(HW + 300, HB - HT + 200, 0.93))
    hook_cy = (HT - 100 + HB + 100) / 2
    F_ = cam.F
    hook_key = dict(x=0, y=hook_cy, zoom=z0, rot=-0.3, radius=0.75 * FH / z0, strength=0.12, light=(0, hook_cy),
                    at=F_["safe_h"] / 2, ax=F_["safe_w"] / 2)
    cam(0.0, **hook_key)
    cam(t_75 + 0.2, **{**hook_key, "zoom": z0 * 1.015, "rot": -0.15})
    cam(W(1, "Why") - 0.1, **{**hook_key, "zoom": z0 * 1.03, "rot": 0.0, "light": (0, hook_cy - 300)})
    cam(E(1) + 0.05, **{**hook_key, "zoom": z0 * 1.04, "rot": 0.1, "light": (0, hook_cy - 300)})
    add(PenMark("ellipse", cx, yy2 - YS * 0.37, tw("2012", YS, 0.03) * 1.22, YS * 0.98, t_in=W(1, "lose") - 0.15, dur=0.45,
                width=22, seed=5, rgb=RED, t_out=L(2) + 0.6))   # gone again by the loop: the last frame = frame 0
    cue("boom", 0.32, 0.22)

    # ============================================================ THE SPINE: a film strip hanging down the middle
    clip_y = HB + 700
    SP_Y0 = clip_y + 90
    # cluster tops (computed below as each is laid out)
    BT = HB + 1250

    # ============================================================ B  1975 (right): lines 2-4
    XR0 = XR - CW / 2
    t2 = L(2)
    add(Glow(XR, BT + 2600, 4300, a=0.26))
    tagB = add(Tag("1975", XR0, BT, 330, t2 + 0.05, rgb=YEL, text_rgb=DARK, align="left"))
    add(Txt("KODAK  ·  ROCHESTER", XR0 + tagB.width(res) + 90, BT + 330 * 0.98, 200, t2 + 0.2, rgb=MUTE, align="left", track=0.07))
    ny = BT + 330 * 1.25 + 120 + 250 * 0.78
    add(Txt("STEVEN SASSON · KODAK ENGINEER", XR0, ny, 250, W(2, "Steve") - 0.05, rgb=INK, align="left", track=0.05, max_w=CW))
    # the toaster (size comparison) and the weight
    TWD = 1700
    toast_cx = XR0 + TWD / 2 + 60
    toast_cy = ny + 600 + TWD * 0.6 * 0.98 + 40
    t_toast = W(2, "prototype") - 0.05
    add(Toaster(toast_cx, toast_cy, TWD, t_toast, dur=1.4))
    t_kg = W(2, "toaster") + 0.05
    wx = XR0 + TWD + 330
    add(Land(wx, toast_cy - 120, 520, F.PROTO_KG, t_kg, decimals=1, suffix=" KG", rgb=YEL, align="left", hit=0.3,
             max_w=XR0 + CW - wx))
    add(Txt("≈ 8 LB", wx, toast_cy + 230, 300, t_kg + 0.15, rgb=INK, align="left", track=0.05))
    assert F.PROTO_KG_TXT == "3.6 KG  ·  ≈ 8 LB"
    toast_bot = toast_cy + TWD * 0.6 * 0.58
    add(Txt("THE PROTOTYPE'S SIZE  ·  ILLUSTRATION", toast_cx, toast_bot + 200, 150, t_toast + 0.4, rgb=MUTE, track=0.08,
            max_w=TWD + 200))
    b_top_bottom = toast_bot + 260
    # the 100 x 100 picture and the saving bar
    PIXS = 1900
    pic_x, pic_y = XR0 + 40, b_top_bottom + 950
    t3 = L(3)
    t23 = W(3, "twenty") - 0.05
    t_save0, t_save1 = t3 + 0.1, W(3, "photo") + 0.1
    add(PixelPic(pic_x, pic_y, PIXS, t_save0, t_save1))
    rx = pic_x + PIXS + 220
    rw = XR0 + CW - rx
    add(Txt("100 × 100", rx, pic_y + 330, 330, t3 - 0.05, rgb=INK, align="left", track=0.03, max_w=rw))
    add(Txt("PIXELS", rx, pic_y + 330 + 300, 260, t3 + 0.05, rgb=INK, align="left", track=0.08, max_w=rw))
    add(Txt("BLACK AND", rx, pic_y + 1060, 200, W(3, "black") - 0.05, rgb=MUTE, align="left", track=0.08, max_w=rw))
    add(Txt("WHITE", rx, pic_y + 1060 + 230, 200, W(3, "black"), rgb=MUTE, align="left", track=0.08, max_w=rw))
    assert F.PIXELS_TXT == "100 × 100 PIXELS"
    add(Txt("ILLUSTRATION", rx, pic_y + PIXS - 40, 140, t3, rgb=MUTE, align="left", track=0.1, max_w=rw))
    bar_y = pic_y + PIXS + 520
    add(Txt("SAVING TO TAPE", XR0, bar_y, 200, t3 + 0.05, rgb=MUTE, align="left", track=0.08))
    add(SaveBar(XR0, bar_y + 80, CW, 130, t_save0, t_save1, t_in=t3 - 0.1))
    cue("clock", t_save0, 0.3, dur=round(t_save1 - t_save0, 2))     # the slow save, ticking
    sec_y = bar_y + 80 + 130 + 140 + 600 * 0.76
    add(Land(XR0, sec_y, 600, F.SAVE_SECONDS, t23, suffix=" SECONDS", rgb=YEL, align="left", hit=0.35, max_w=CW * 0.8))
    assert F.SECONDS_TXT == "23 SECONDS"
    add(PenMark("underline", XR0 + tw(F.SECONDS_TXT, 600, 0.03) / 2, sec_y + 70, tw(F.SECONDS_TXT, 600, 0.03) * 1.02, 30,
                t_in=t23 + 0.3, dur=0.4, width=26, seed=8, rgb=YEL))
    src_y = sec_y + 280
    add(Txt(F.PROTO_SRC, XR0, src_y, 160, t23 + 0.2, rgb=MUTE, align="left", track=0.08))
    BB = src_y + 60
    # the stamp: across the toaster and the picture
    t_never = W(4, "never") - 0.05
    add(Stamp("PROTOTYPE ONLY", toast_cx - 30, toast_cy + 90, size=260, rot=-8, t_in=t_never, rgb=RED))
    # camera: down-right onto 1975; the light walks from the name to the toaster; down to the picture; back for the stamp
    blk(t2 + 0.35, XR, BT - 80, b_top_bottom + 60, rot=0.4, light=(XR, BT + 900))
    blk(t_toast + 0.2, XR, BT - 80, b_top_bottom + 60, k=1.015, rot=0.25, light=(XR, toast_cy))
    blk(E(2) + 0.05, XR, BT - 80, b_top_bottom + 60, k=1.03, rot=0.15, light=(XR, toast_cy))
    yb3 = pic_y - 420
    assert toast_bot + 200 + 40 < yb3 - 150 and BB < yb3 + 0.68 * FH / 0.873
    ctop(t3 + 0.3, XR, yb3, 0.873, -0.3, light=(XR, pic_y + PIXS / 2))
    ctop(t23 + 0.45, XR, yb3 + 20, 0.873 * 1.01, -0.15, light=(XR, sec_y - 300))
    # push in on the picture while it writes: the 100 x 100 pixels show as blocks
    pcx, pcy = pic_x + PIXS / 2, pic_y + PIXS * 0.4
    ctop(W(3, "save") - 0.05, XR, yb3 + 40, 0.873 * 1.02, -0.1, light=(XR, sec_y - 300))
    cam(W(3, "black") + 0.1, pcx, pcy, 1.7, -0.5, light=(pcx, pcy), radius=1500, strength=0.3, ax=0.5, at=0.4)
    cam(E(3) + 0.05, pcx, pcy + 60, 1.8, -0.3, light=(pcx, pcy), radius=1500, strength=0.3, ax=0.5, at=0.4)
    assert pcx + 0.5 * kit.FW / 1.7 < rx - 40, "the push-in must leave the labels out of frame, not half in" 
    # back out to the prototype (toaster) and the picture for the stamp
    y4 = toast_cy - 1250                                           # frame top: under the name, over the toast
    z4 = 0.92                                                      # the saving bar's label falls under the caption band
    zB = ctop(L(4) + 0.15, XR, y4, z4, 0.2, light=(toast_cx + 300, toast_cy + 300))
    ctop(E(4) + 0.05, XR, y4 + 20, z4 * 1.01, 0.3, light=(toast_cx + 300, toast_cy + 300))
    assert ny + 40 < y4 - 250 and toast_cy - 950 > y4 + 250 and pic_y + PIXS < y4 + 0.675 * FH / z4
    assert bar_y - 160 > y4 + 0.70 * FH / z4, "SAVING TO TAPE must sit under the band in this shot, not just above it"
    assert XR0 + CW < XR + (cam.F["safe_w"] - cam.F["safe_w"] / 2) * kit.FW / z4

    # ============================================================ C  FILM (left): lines 5-6
    XL0 = XL - CW / 2
    CT = BT + 4300
    t5 = L(5)
    t_film = W(5, "Film") - 0.05
    add(Glow(XL, CT + 2800, 4300, a=0.26))
    add(Tag("FILM: THE CASH MACHINE", XL0, CT, 300, t_film, rgb=YEL, text_rgb=DARK, align="left"))
    c_wire = CT + 300 * 1.25 + 330
    add(Wire(XL0 - 600, XL0 + CW + 250, c_wire - 10, t_film - 0.2, sag=30))
    shop = add(HangPrint("P02", XL, c_wire, CW, t_film + 0.1, pegs=(0.2, 0.8), rot=0.5))
    shop_h = hang_h("P02", CW)
    add(Txt("PHOTO: A SHOP SIGN, 'KODAK FILM SOLD HERE'", XL, c_wire + shop_h + 200, 150, t_film + 0.5, rgb=MUTE, track=0.08,
            max_w=CW))
    c_top_bottom = c_wire + shop_h + 260
    # 1996: the statement page and the figure
    t6 = L(6)
    t96 = W(6, "nineteen") - 0.05
    st_top = c_top_bottom + 950
    tag96 = add(Tag("1996", XL0, st_top, 300, t96, rgb=YEL, text_rgb=DARK, align="left"))
    page_top = st_top + 300 * 1.25 + 120
    hdr = (("EASTMAN KODAK COMPANY", 125, "cond"), ("Consolidated Statement of Earnings, 1996", 100, "serif"),
           ("($ millions)", 80, "serif"))
    rows = [None, (F.STATEMENT_ROWS[0][0], f"{F.STATEMENT_ROWS[0][1]:,}"), None,
            (F.STATEMENT_ROWS[1][0], f"{F.STATEMENT_ROWS[1][1]:,}"), None, None,
            (F.STATEMENT_ROWS[2][0], f"{F.STATEMENT_ROWS[2][1]:,}")]
    stmt = add(Statement(XL, page_top, CW, hdr, rows, t96 + 0.1, size=118, rot=-0.4))
    t_sales = W(6, "sales") - 0.05
    add(PenMark("highlight", XL, stmt.row_y(1) - 40, CW * 0.88, 0, t_in=t_sales, dur=0.45, width=150, seed=11))
    page_bot = page_top + stmt.h
    add(Txt("PAGE TYPESET FOR THIS FILM  ·  FIGURES FROM KODAK'S 1996 FORM 10-K", XL, page_bot + 190, 135, t96 + 0.4,
            rgb=MUTE, track=0.07, max_w=CW))
    t16 = W(6, "sixteen") - 0.05
    big_y = page_bot + 330 + 1050 * 0.76
    add(Land(XL, big_y, 1050, F.SALES_1996, t16, fmt=lambda v: F.SALES96_TXT, rgb=YEL, hit=0.45, max_w=CW))
    add(Txt("SALES IN 1996  ·  ALL OF KODAK", XL, big_y + 300, 230, t16 + 0.2, rgb=INK, track=0.06, max_w=CW))
    CB = big_y + 360
    # camera: across the strip, down-left to the shop print; then down to the page and the figure
    blk(t5 + 0.3, XL, CT - 80, c_top_bottom + 60, rot=-0.4, light=(XL, c_wire + shop_h / 2))
    blk(E(5) + 0.05, XL, CT - 80, c_top_bottom + 60, k=1.025, rot=-0.2, light=(XL, c_wire + shop_h / 2))
    blk(t6 + 0.35, XL, st_top - 80, CB + 60, rot=0.3, light=(XL, stmt.row_y(1)))
    blk(t16 + 0.3, XL, st_top - 80, CB + 60, k=1.015, rot=0.15, light=(XL, big_y - 300))
    blk(E(6) + 0.05, XL, st_top - 80, CB + 60, k=1.03, rot=0.05, light=(XL, big_y - 300))

    # ============================================================ THE TWIST: the strip turns into pixels (line 7)
    t7 = L(7)
    t_twist = W(7, "twist") - 0.05
    t_dig = W(7, "digital") - 0.05
    TW_Y = CB + 1500                                               # where film ends and pixels begin
    strip = FilmStrip(0, SP_Y0, TW_Y, SW, keys=[(-2.0, SP_Y0 + 1700), (t2 - 0.1, SP_Y0 + 1700), (t2 + 0.9, BT + 4400),
                                                 (t5 - 0.1, BT + 4400), (t5 + 0.9, CT + 4000), (t6 - 0.1, CT + 4000),
                                                 (t6 + 1.2, TW_Y)], stops=())
    # stops: the frame nearest each cluster's year
    def frame_at(yw):
        return int(round((yw - SP_Y0 - strip.gap / 2 - strip.fh / 2) / strip.pitch))
    strip.stops = {frame_at(BT + 1400): dict(i=frame_at(BT + 1400), t=t2 + 0.25, label="1975", img=None),
                   frame_at(st_top + 900): dict(i=frame_at(st_top + 900), t=t96 + 0.1, label="1996", img="P02")}
    add(strip)
    add(Clip(0, clip_y, 380))
    # the twist: the last film frames go to pixels, then the pixel column runs down to 2012
    DT = TW_Y + 1700
    FT_guess = DT + 3900 + 3900
    Y_BREAK = FT_guess + 900
    px_col = add(PixelColumn(0, TW_Y - strip.pitch * 0.9, Y_BREAK + 4200, SW * 0.86, t_dig - 0.25, t_dig + 3.2,
                             cols=5, y_break=Y_BREAK, t_break=None))
    tw_tag = add(Tag("THE TWIST", -SW / 2 - 220, TW_Y - 1250, 320, t_twist, rgb=YEL, text_rgb=DARK, align="right"))
    add(Txt("FILM", -SW / 2 - 220, TW_Y - 250, 500, t_twist + 0.1, rgb=YEL, align="right", track=0.06))
    dg = add(Txt("DIGITAL", SW / 2 + 180, TW_Y + 820, 480, t_dig, rgb=INK, align="left", track=0.06))
    add(Glow(0, TW_Y, 3200, a=0.22))
    cue("riser", t_twist - 1.0, 0.3, dur=0.9)
    cue("ticks", t_dig - 0.2, 0.35)                                # the pixels loading
    # camera: back to the spine, ride it down while the film turns to pixels
    for tk, yk, zk, rk in ((t7 + 0.35, TW_Y - 500, 0.7, -0.5), (t_dig + 0.1, TW_Y - 150, 0.71, 0.0), (E(7) + 0.05, TW_Y - 50, 0.72, 0.2)):
        cam(tk, 0, yk, zk, rk, light=(0, yk + 100), strength=0.3, ax=0.5, at=0.36)
        l_, t_, r_, b_ = cam.safe(0, yk, zk, ax=0.5, at=0.36)
        assert l_ + 150 < -SW / 2 - 220 - tw_tag.width(res) and SW / 2 + 180 + dg.width(res) < r_ - 60, (l_, r_)
        assert t_ < TW_Y - 1250 - 200 and TW_Y + 900 < b_

    # ============================================================ D  2005 (right): line 8
    XR0 = XR - CW / 2
    t8 = L(8)
    t05 = W(8, "two") - 0.05
    add(Glow(XR, DT + 2400, 4300, a=0.26))
    add(Tag("2005", XR0, DT, 330, t05, rgb=YEL, text_rgb=DARK, align="left"))
    d_wire = DT + 330 * 1.25 + 330
    add(Wire(XR0 - 250, XR0 + CW + 600, d_wire - 10, t05 - 0.15, sag=30))
    EW = 2900
    add(HangPrint("P03", XR0 + EW / 2 + 40, d_wire, EW, t05 + 0.1, pegs=(0.25, 0.75), rot=-0.5))
    e_h = hang_h("P03", EW)
    add(Txt("PHOTO: A KODAK EASYSHARE DIGITAL CAMERA", XR0 + EW / 2 + 40, d_wire + e_h + 190, 140, t05 + 0.5, rgb=MUTE,
            track=0.08, max_w=EW))
    t_one = W(8, "one") - 0.05
    n1_y = d_wire + e_h + 480 + 1250 * 0.76
    n1 = add(Txt("NO. 1", XR0, n1_y, 1250, t_one, rgb=YEL, align="left", track=0.02))
    n1w = tw("NO. 1", 1250, 0.02)
    lx = XR0 + n1w * 1.1 + 120
    lw = XR0 + CW - lx
    add(Txt("US DIGITAL", lx, n1_y - 600, 270, t_one + 0.1, rgb=INK, align="left", track=0.05, max_w=lw))
    add(Txt("CAMERAS", lx, n1_y - 300, 270, t_one + 0.15, rgb=INK, align="left", track=0.05, max_w=lw))
    add(Txt("2005", lx, n1_y, 270, t_one + 0.2, rgb=YEL, align="left", track=0.05, max_w=lw))
    add(PenMark("ellipse", XR0 + n1w / 2 - 10, n1_y - 1250 * 0.37, n1w * 1.14, 1250 * 0.9, t_in=t_one + 0.3, dur=0.5,
                width=24, seed=9, rgb=YEL))
    sh_y = n1_y + 360
    t_seller = W(8, "seller") - 0.1
    add(HBar(XR0, sh_y, CW, 150, F.US_SHARE_2005 / 100, t_seller, dur=0.45, rgb=YEL, t_track=t_one + 0.2))
    add(Txt(f"{F.SHARE_TXT} OF THE US MARKET", XR0, sh_y + 150 + 260, 230, t_seller + 0.1, rgb=INK, align="left",
            track=0.05, max_w=CW))
    add(Txt(F.SHARE_SRC, XR0, sh_y + 150 + 520, 150, t_seller + 0.25, rgb=MUTE, align="left", track=0.08))
    DB = sh_y + 150 + 580
    blk(t8 + 0.3, XR, DT - 80, DB + 60, k=0.97, rot=0.4, light=(XR, d_wire + e_h / 2))
    blk(t_one + 0.3, XR, DT - 80, DB + 60, k=1.0, rot=0.15, light=(XR, n1_y - 400))
    blk(E(8) + 0.05, XR, DT - 80, DB + 60, k=1.02, rot=0.0, light=(XR, n1_y - 200))

    # ============================================================ E  THE CATCH (left): line 9
    ET = DT + 3900
    t9 = L(9)
    add(Glow(XL, ET + 2400, 4300, a=0.26))
    add(Tag("THE CATCH", XL0, ET, 330, W(9, "catch") - 0.05, rgb=YEL, text_rgb=DARK, align="left"))
    gm_y = ET + 330 * 1.25 + 120 + 330 * 0.78
    add(Txt("GROSS MARGIN", XL0, gm_y, 330, W(9, "catch") + 0.25, rgb=INK, align="left", track=0.05))
    add(Txt("ALL OF KODAK", XL0 + CW, gm_y, 200, W(9, "catch") + 0.4, rgb=MUTE, align="right", track=0.08))
    HMAX = 2500
    base_y = gm_y + 300 + 560 + HMAX
    t48 = W(9, "forty") - 0.05
    t15 = W(9, "fifteen") - 0.05
    bx1, bx2 = XL - 820, XL + 820
    BWD = 1050
    h48 = HMAX
    h15 = HMAX * F.GROSS_MARGIN_2011 / F.GM96
    b1 = add(VBar(bx1, base_y, BWD, h48, t48 - 0.38, dur=0.36, rgb=YEL))      # grown by the time its figure lands
    b2 = add(VBar(bx2, base_y, BWD, h15, t15 - 0.3, dur=0.28, rgb=RED))
    add(Land(bx1, b1.top() - 120, 520, F.GM96, t48, suffix="%", rgb=YEL, hit=0.3))
    add(Land(bx2, b2.top() - 120, 520, F.GROSS_MARGIN_2011, t15, suffix="%", rgb=RED, hit=0.4))
    add(kit._Rule(XL0, base_y, XL0 + CW, base_y, t9 - 0.1, MUTE, width=10))
    add(Txt("1996", bx1, base_y + 330, 300, W(9, "margin") - 0.1, rgb=INK, track=0.05))
    add(Txt("2011", bx2, base_y + 330, 300, W(9, "margin") + 0.1, rgb=INK, track=0.05))
    add(Txt(F.MARGIN_SRC, XL, base_y + 600, 140, t15 + 0.3, rgb=MUTE, track=0.07, max_w=CW))
    EB = base_y + 650
    blk(t9 + 0.3, XL, ET - 80, EB + 60, k=0.98, rot=-0.4, light=(XL, gm_y + 900))
    blk(t48 + 0.3, XL, ET - 80, EB + 60, k=1.0, rot=-0.2, light=(bx1, base_y - 1400))
    blk(t15 + 0.25, XL, ET - 80, EB + 60, k=1.015, rot=0.0, light=(XL, base_y - 900))
    blk(E(9) + 0.05, XL, ET - 80, EB + 60, k=1.025, rot=0.1, light=(XL, base_y - 900))

    # ============================================================ F  2012 (right): lines 10-11
    FT = ET + 3900
    assert abs(FT - FT_guess) < 1, (FT, FT_guess)
    t10 = L(10)
    t12 = W(10, "January") - 0.05
    t_bk = W(10, "bankruptcy") - 0.05
    add(Glow(XR, FT + 2600, 4300, a=0.30))
    add(Tag("2012", XR0, FT, 330, t12, rgb=RED, text_rgb=INK, align="left"))
    f_wire = FT + 330 * 1.25 + 330
    add(Wire(XR0 - 250, XR0 + CW + 600, f_wire - 10, t12 - 0.15, sag=30))
    TWW = 2500
    tower2 = add(HangPrint("P04", XR0 + TWW / 2 + 40, f_wire, TWW, t12 + 0.1, pegs=(0.5,), rot=0.6))
    t_h = hang_h("P04", TWW)
    sx = XR0 + TWW + 120
    add(Txt("JAN 19,", sx, f_wire + 420, 230, t12 + 0.3, rgb=INK, align="left", track=0.05, max_w=XR0 + CW - sx))
    add(Txt("2012", sx, f_wire + 420 + 260, 230, t12 + 0.3, rgb=INK, align="left", track=0.05, max_w=XR0 + CW - sx))
    assert F.CH11_LABEL == "JAN 19, 2012"
    add(Stamp("CHAPTER 11", XR0 + TWW / 2 + 40, f_wire + t_h * 0.55, size=430, rot=-8, t_in=t_bk, rgb=RED))
    tower2.dim = lambda t: 0.35 * ease_in_out(ramp(t, t_bk, 0.6))
    add(Txt("PHOTO: KODAK TOWER, ROCHESTER", XR0 + TWW / 2 + 40, f_wire + t_h + 190, 140, t12 + 0.5, rgb=MUTE, track=0.08,
            max_w=TWW))
    # sales, to scale: 1996 vs 2011
    sb_y = f_wire + t_h + 380
    t_sb = t_bk + 0.45
    add(Txt("SALES", XR0, sb_y + 180, 200, t_sb, rgb=MUTE, align="left", track=0.1))
    LBW = 520
    for k, (lab, val, txt, rgb) in enumerate((("1996", F.SALES_1996, F.SALES96_TXT, YEL), ("2011", F.SALES_2011, F.SALES11_TXT, RED))):
        yb = sb_y + 300 + k * 330
        add(Txt(lab, XR0, yb + 150, 200, t_sb + 0.1 + 0.25 * k, rgb=INK, align="left", track=0.05))
        frac = val / F.SALES_1996
        barw = (CW - LBW - 760)
        add(HBar(XR0 + LBW, yb, barw, 170, frac, t_sb + 0.1 + 0.25 * k, dur=0.4, rgb=rgb, track=False))
        add(Txt(txt, XR0 + LBW + barw * frac + 60, yb + 150, 210, t_sb + 0.3 + 0.25 * k, rgb=rgb, align="left", track=0.04))
    f_top_bottom = sb_y + 300 + 330 + 200 + 60
    # line 11: three weeks later, the 10-K sentence
    t11 = L(11)
    t_3w = W(11, "Three") - 0.05
    q_top = f_top_bottom + 950
    add(Tag(F.PHASE_OUT_LABEL, XR0, q_top, 300, t_3w, rgb=YEL, text_rgb=DARK, align="left"))
    add(Txt(f"{F.days_to_phase_out} DAYS LATER", XR0 + CW, q_top + 300 * 0.98, 190, t_3w + 0.1, rgb=MUTE, align="right",
            track=0.07))
    page = typeset(res, XR, q_top + 300 * 1.25 + 120, CW,
                   (("EASTMAN KODAK COMPANY  ·  FORM 10-K FOR 2011", 110, "cond"),), F.PHASE_OUT_QUOTE, 128, t_3w + 0.05,
                   rot=0.4, lead=1.45, extra_rows=1, seed=23)
    add(page)
    t_dc = W(11, "digital") - 0.12
    spans = page.phrase_spans(res, F.PHASE_OUT_HILITE)
    tot = sum(w for _, w in spans)
    ts = t_dc - 0.35
    for k, ((hx, hy), hw) in enumerate(spans):
        d = 0.55 * hw / tot
        add(PenMark("highlight", hx, hy - 128 * 0.06, hw + 40, 0, t_in=ts, dur=max(0.2, d), width=150, rot=page.rot, seed=30 + k))
        ts += d
    p_bot = page.y + page.h / 2
    add(Txt("PAGE TYPESET FOR THIS FILM  ·  KODAK'S WORDS", XR, p_bot + 190, 140, t_3w + 0.4, rgb=MUTE, track=0.07, max_w=CW))
    FB = p_bot + 240
    # the pixels below the 2012 break fall away on 'bankruptcy'
    # the pixel column is cut at 2012 on 'bankruptcy' (a red slash on the spine); what hangs below it falls away when the
    # last shot pulls back over the digital years (line 13), so the collapse is seen
    add(PenMark("strike", 0, Y_BREAK, SW * 1.35, 60, t_in=t_bk + 0.1, dur=0.25, width=46, seed=12, rgb=RED, sfx=False))
    px_col.y_break, px_col.t_break = Y_BREAK, L(13) + 0.75
    cue("drop", L(13) + 0.8, 0.3)
    # camera: onto 2012; settle for the stamp; down to the page
    blk(t10 + 0.3, XR, FT - 80, f_top_bottom + 40, k=0.98, rot=0.4, light=(XR, f_wire + t_h / 2))
    blk(t_bk + 0.2, XR, FT - 80, f_top_bottom + 40, k=1.0, rot=0.15, light=(XR, f_wire + t_h * 0.6))
    blk(E(10) + 0.05, XR, FT - 80, f_top_bottom + 40, k=1.015, rot=0.05, light=(XR, f_wire + t_h * 0.8))
    yf = q_top - 420
    assert f_top_bottom < yf - 150 and FB < yf + 0.68 * FH / 0.873
    ctop(t11 + 0.3, XR, yf, 0.873, -0.3, light=(XR, page.y))
    ctop(t_dc + 0.25, XR, yf + 20, 0.873 * 1.015, -0.15, light=(spans[0][0][0], spans[0][0][1]))
    ctop(E(11) + 0.05, XR, yf + 40, 0.873 * 1.025, -0.05, light=(spans[0][0][0], spans[0][0][1]))

    # ============================================================ G  THE LESSON (left): line 12
    GT = FT + 4300
    t12l = L(12)
    add(Glow(XL, GT + 1600, 4000, a=0.28))
    add(Tag("THE LESSON", XL0, GT, 330, W(12, "lesson") - 0.1, rgb=YEL, text_rgb=DARK, align="left"))
    g_lines = [("BUILD THE NEW", INK, W(12, "lesson") + 0.3), ("WHILE THE OLD", YEL, W(12, "today's") - 0.05),
               ("STILL PAYS", YEL, W(12, "profits") - 0.05)]
    gs = min(fit(res, s, CW, "cond", 0.04, cap=700) for s, _, _ in g_lines)
    gy = GT + 330 * 1.25 + 200 + gs * 0.8
    for k, (s, rgb, tt) in enumerate(g_lines):
        add(Txt(s, XL, gy, gs, tt, rgb=rgb, track=0.04))
        if k < len(g_lines) - 1:
            gy += gs * 1.02
    add(PenMark("underline", XL, gy + gs * 0.14, tw("STILL PAYS", gs) * 1.05, gs * 0.05, t_in=E(12) - 0.3, dur=0.4,
                width=max(24, gs * 0.035), seed=4, rgb=YEL))
    GB = gy + gs * 0.3
    blk(t12l + 0.3, XL, GT - 80, GB + 80, k=0.95, rot=-0.3, light=(XL, (GT + GB) / 2))
    blk(E(12) + 0.05, XL, GT - 80, GB + 80, k=0.985, rot=-0.1, light=(XL, (GT + GB) / 2))

    # ============================================================ THE END: a look down the strip, then rewind to frame 0
    t13 = L(13)
    t_ask = W(13, "Ask") - 0.05
    # pull back over the lower board: the broken spine, 2012, the lesson
    lb_top = DT - 120
    zl = blk(t13 + 0.7, 0, lb_top, GB + 150, w=8900, rot=0.3, strength=0.18, light=(0, (FT + GB) / 2))
    blk(t_ask - 0.3, 0, lb_top, GB + 150, w=8900, k=0.97, rot=0.1, strength=0.18, light=(0, (FT + GB) / 2),
        radius=0.6 * FH / zl)
    # the rewind: the whole strip runs back up to the opening frame, which then holds (= frame 0)
    t_home = min(dur - 0.55, W(13, "Kodak") + 0.45)
    cam(t_home, **hook_key)
    cam(dur, **hook_key)
    cue("riser", t_ask - 0.6, 0.35, dur=0.6)
    # the veils: old clusters sink back while the camera works lower down, and all lift before the rewind
    t_back = t_ask - 0.2
    add(Veil(film, XR0 - 300, BT - 400, XR0 + CW + 400, BB + 400, L(6) + 0.5, t_back))
    add(Veil(film, XL0 - 400, CT - 400, XL0 + CW + 300, CB + 150, L(7) - 0.1, t_back, strength=1.0))
    add(Veil(film, -HW / 2 - 500, HT - 400, HW / 2 + 500, HB + 400, L(2) + 0.9, t_back - 0.3))
    return film
