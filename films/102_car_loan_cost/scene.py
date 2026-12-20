"""102 CAR LOAN MATH: 72 vs 48 MONTHS ON A $35,000 CAR. Vertical Short (1080x1920) on this film's own board, THE
DASHBOARD AT NIGHT (make_board.py): the camera hangs over a car's dashboard, black soft-touch vinyl with a pebbled
grain, panels joined by seams with orange contrast stitching and a thin ice-blue ambient-light strip. Everything on it
belongs to a car: recessed instrument pods with satin-chrome rims, a mechanical odometer whose drums hold the total,
a payment gauge with needles, a trip-computer screen, an interest display, console buttons with lamps, warning lamps
and the car's own screens (one shows the showroom photo). One colour per meaning, kept the whole film: ORANGE the
72-month loan (the needle colour), ICE BLUE the 48-month loan, RED interest, GREEN the 20/4/10 guideline, AMBER a
warning; white instrument type for everything else.

Remake of 031_car_loan_cost: every figure comes from facts.py (the old spec's constants, payment formula and asserts,
re-run, plus a check of every string shown); script.json fact_notes maps them line by line. Nothing was researched
again. Figures appear whole: the odometer drums spin as an unreadable blur and lock onto the real digits, every
other figure lands at once; no frame shows a passing number.

    column L (x = XL)                         seam            column R (x = XR)
    A  HOOK (frame 0): WHAT DOES A $35,000     (stitched,      F  INCOME NEEDED: OVER $80,000 (line 13)
       CAR REALLY COST? odometer $42,963,       ambient
       the showroom on the car's screen         light)
       (lines 1, 14)
    B  THE MONTHLY PAYMENT: gauge, $0-$1,000             C  TOTAL INTEREST: one column per payment, red =
       a month, needles 72 / 48 / 20-4-10,                   interest; 72 vs 48; OVER $2,700 MORE (lines 7-9)
       trip display $597 / $838 / $670
       (lines 2-6, 12)                                    D  THE 20/4/10 GUIDELINE: three console buttons
                                                             (lines 10-11)

Camera: A, tilt down to B (lines 2-6), whip right to C (7-9), down to D (10-11), whip back up-left to B (12), up-right
to F (13), and a level whip left onto the frame-0 key of A (14): the Short loops on one picture.

World units are 4K px at zoom 1; a vertical frame at zoom z shows 3840/z x 6827/z. kit.Cam keeps every hero in the top
70 % / left 88 %; kit.CaptionBand keeps the caption band clean. Every time comes from the voice (kit.Timing).

Items written here: Lit (backlit instrument type, figures land whole), Seam (stitched panel seam + ambient strip),
Pod (recessed instrument pod), Odometer (drum digits that lock), Dial + Needle (the payment gauge), Selector, Glass
(screen glass), Screen (a photo on the car's screen), Interest (the amortisation columns), Bracket, Button, Lamp
(warning lamp), KeyFob (prop); Glow, Flash and Veil come from 101.
"""
import math
import pathlib
import sys

import skia

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))                                    # films/_kit
sys.path.insert(0, str(HERE))                                                    # facts.py, make_board.py
import kit                                                                       # noqa: E402
import facts as F                                                                # noqa: E402
import make_board as BOARD                                                       # noqa: E402
from kit import Cam, CaptionBand, Timing, fit                                    # noqa: E402
from engine import (LOOKS, SAMPLING, Film, Item, clamp, ease_in_out, ease_out_back, ease_out_cubic,  # noqa: E402
                    paint, partial_path, ramp, text_width, tile_image)

# ------------------------------------------------------------------ the look
ICE = (232, 240, 250)            # instrument type
ICEG = (120, 190, 255)           # backlight glow
MUTE = (132, 142, 156)           # small print
DARKP = (52, 56, 64)             # unlit printing
ORANGE = (255, 116, 34)          # the 72-month loan (needle colour)
BLUE = (96, 182, 255)            # the 48-month loan
RED = (255, 66, 58)              # interest
GREEN = (70, 226, 132)           # the 20/4/10 guideline
AMBER = (255, 180, 36)           # a warning
STITCH = (206, 100, 38)          # orange contrast thread
NAVY = (10, 22, 40)
BG = (9, 9, 10)
DIM = (3, 3, 4)
BTILE = 2458                     # the engine's board tile (world px)

XL, XR = -2700, 2700             # column centres
CW = 3400                        # cluster width
PW = 3700                        # pod width
FH = kit.FORMATS["short"]["fh"]


# ------------------------------------------------------------------ helpers
def rrect(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)


def dtext(c, res, text, x, y, size, font, p, track=0.0, align="center"):
    """draw_text with any paint (blur, blend), letter tracking as the engine does it."""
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


def cap_h(res, font, size):
    return res.font(font, size).getMetrics().fCapHeight


def lerp(a, b, u):
    return tuple(int(x + (y - x) * u) for x, y in zip(a, b))


# ------------------------------------------------------------------ atmosphere (from 101)
class Glow(Item):
    """A soft pool of light (screen blend): instrument backlight spilling onto the vinyl."""
    z = -90

    def __init__(self, x, y, r, a=0.07, rgb=ICEG, t_in=-3.0, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.r, self.a, self.rgb = x, y, r, a, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r)

    def draw(self, c, res, t):
        k = (ramp(t, self.t_in, 0.5) if self.t_in > 0 else 1.0) * self.fade(t)
        if k <= 0:
            return
        A = self.a * k
        g = skia.GradientShader.MakeRadial(skia.Point(self.x, self.y), self.r,
                                           [skia.Color(*self.rgb, int(255 * A)), skia.Color(*self.rgb, int(255 * A * 0.35)),
                                            skia.Color(*self.rgb, 0)], [0.0, 0.45, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawCircle(self.x, self.y, self.r, p)


class Flash(Glow):
    """A glow that swells and fades once (a pulse on a word)."""
    z = 75

    def __init__(self, x, y, r, t, a=0.3, rgb=ORANGE, dur=0.7):
        super().__init__(x, y, r, a, rgb, t)
        self.dur = dur

    def visible(self, t):
        return self.t_in - 0.01 <= t <= self.t_in + self.dur + 0.05

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or u >= 1:
            return
        A = self.a * math.sin(math.pi * u) ** 1.5
        g = skia.GradientShader.MakeRadial(skia.Point(self.x, self.y), self.r,
                                           [skia.Color(*self.rgb, int(255 * A)), skia.Color(*self.rgb, 0)], [0.0, 1.0])
        p = skia.Paint(AntiAlias=True); p.setShader(g); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawCircle(self.x, self.y, self.r, p)


class Veil(Item):
    """(from 080/097/100/101) An old cluster sinks back into the dash: the board's own texture drawn over a world
    rectangle (same world-anchored tiles, so no patch shows). t_out lifts it."""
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


# ------------------------------------------------------------------ type
class Lit(Item):
    """Backlit instrument type (Barlow Condensed): crisp letters with a soft glow of their own colour. It powers on
    with a short flicker (or types on); y is the baseline. land=True is for FIGURES: the text appears whole at t_in
    with a little pop (never a partial or passing number). q_from=t shows the figure's digits as breathing question
    marks from t until t_in. Present at frame 0 when t_in <= 0."""
    z = 70

    def __init__(self, text, x, y, size, t_in=-3.0, rgb=ICE, font="gauge", align="center", track=0.03, glow=0.35,
                 type_on=0.0, max_w=None, t_out=None, land=False, hit=None, q_from=None, alpha=1.0, z=None, sound=None,
                 pulses=()):
        super().__init__(t_in if q_from is None else q_from, t_out, z, sound is not None or bool(hit))
        self.text, self.x, self.y, self.size, self.rgb, self.font, self.align = text, x, y, size, rgb, font, align
        self.track, self.glow, self.type_on, self.max_w, self.land, self.hit = track, glow, type_on, max_w, land, hit
        self.t_land, self.q_from, self.alpha, self.sound, self.pulses = t_in, q_from, alpha, sound, tuple(pulses)

    def cues(self):
        out = []
        if self.hit and self.t_land > 0:
            out.append(("impact", self.t_land, self.hit, {}))
        if self.sound and self.t_land > 0:
            out.append((self.sound, self.t_land, 0.35, {}))
        return out

    def _size(self, res):
        return fit(res, self.text, self.max_w, self.font, self.track, cap=self.size) if self.max_w else self.size

    def width(self, res):
        return text_width(res, self.text, self._size(res), self.font, self.track)

    def left(self, res):
        w = self.width(res)
        return self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x

    def bounds(self, res):
        x0, s = self.left(res), self._size(res)
        return skia.Rect.MakeLTRB(x0 - 300, self.y - s * 1.3, x0 + self.width(res) + 300, self.y + s * 0.5)

    def draw(self, c, res, t):
        a = self.alpha * self.fade(t)
        if a <= 0:
            return
        size = self._size(res)
        x0 = self.left(res)
        text, rgb, k = self.text, self.rgb, 1.0
        if self.q_from is not None and t < self.t_land:
            text = "".join("?" if ch.isdigit() else ch for ch in self.text)
            b = 0.5 + 0.5 * math.sin(t * 5.0)
            rgb = lerp(MUTE, self.rgb, 0.35 + 0.4 * b)
            a *= ramp(t, self.q_from, 0.25)
            w2 = text_width(res, text, size, self.font, self.track)
            x0 = self.x - w2 / 2 if self.align == "center" else self.x - w2 if self.align == "right" else self.x
        elif self.land and self.t_land > 0:
            if t < self.t_land:
                return
            a *= ramp(t, self.t_land, 0.05)
            k = 1 + 0.10 * (1 - ease_out_cubic(ramp(t, self.t_land, 0.3)))
        elif self.t_land > 0:
            u = ramp(t, self.t_land, 0.3)
            flick = 1.0 if u >= 1 else (0.35 + 0.65 * u) * (0.6 + 0.4 * (math.sin(t * 90) > -0.2))
            a *= flick if self.type_on <= 0 else ramp(t, self.t_land, 0.1)
        if a <= 0:
            return
        reveal = None
        if self.type_on > 0 and self.t_land > 0:
            reveal = len(text) * ramp(t, self.t_land, self.type_on) + 0.999
        w = text_width(res, text, size, self.font, self.track)
        g = self.glow
        for tp in self.pulses:
            if tp <= t < tp + 0.9:
                g += 0.9 * math.sin(math.pi * (t - tp) / 0.9)
        c.save()
        if k != 1.0:
            cx_, cy_ = x0 + w / 2, self.y - size * 0.36
            c.translate(cx_, cy_); c.scale(k, k); c.translate(-cx_, -cy_)
        if reveal is not None:
            n = int(reveal)
            text = text[:n]
        if g > 0:
            dtext(c, res, text, x0, self.y, size, self.font, paint(rgb, min(1.0, g) * 0.8 * a, blur=size * 0.09), self.track, "left")
        dtext(c, res, text, x0, self.y, size, self.font, paint(rgb, a), self.track, "left")
        c.restore()


# ------------------------------------------------------------------ the dashboard itself
class Seam(Item):
    """A panel seam across the dash: a soft crease, a thin ice-blue ambient-light strip in it, and a row of orange
    contrast stitches on each side. pts = the seam's centre line (world points)."""
    z = -60

    def __init__(self, pts, light=0.55, gap=95, t_in=-3.0):
        super().__init__(t_in, None, None, False)
        self.pts, self.light, self.gap = pts, light, gap
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        self.rect = skia.Rect.MakeLTRB(min(xs) - 600, min(ys) - 600, max(xs) + 600, max(ys) + 600)

    def bounds(self, res):
        return self.rect

    def _path(self, off):
        p = skia.Path()
        n = len(self.pts)
        for i, (x, y) in enumerate(self.pts):
            x0, y0 = self.pts[max(0, i - 1)]
            x1, y1 = self.pts[min(n - 1, i + 1)]
            dx, dy = x1 - x0, y1 - y0
            L = math.hypot(dx, dy) or 1
            nx, ny = -dy / L, dx / L
            q = (x + nx * off, y + ny * off)
            (p.moveTo if i == 0 else p.lineTo)(*q)
        return p

    def draw(self, c, res, t):
        mid = self._path(0)
        c.drawPath(self._path(14), paint((0, 0, 0), 0.75, stroke=46, blur=10))          # the crease
        c.drawPath(self._path(-26), paint((70, 72, 78), 0.35, stroke=10, blur=4))       # its lit lip
        c.drawPath(mid, paint(ICEG, 0.22 * self.light, stroke=120, blur=60))            # ambient light spill
        c.drawPath(mid, paint((170, 215, 255), 0.75 * self.light, stroke=12, blur=3))   # the light strip
        for off in (-self.gap, self.gap):
            sp = self._path(off)
            st = paint(STITCH, 0.92, stroke=15)
            st.setStrokeCap(skia.Paint.kRound_Cap)
            st.setPathEffect(skia.DashPathEffect.Make([46, 40], 0))
            sh = paint((0, 0, 0), 0.6, stroke=17, blur=3)
            sh.setPathEffect(skia.DashPathEffect.Make([46, 40], 0))
            c.save(); c.translate(4, 7); c.drawPath(sp, sh); c.restore()
            c.drawPath(sp, st)


class Pod(Item):
    """A recessed instrument pod: a darker rounded well with a hood shadow at the top, a satin-chrome rim and a row of
    contrast stitching around it in the vinyl."""
    z = -40

    def __init__(self, x0, y0, x1, y1, r=320, stitch=True, t_in=-3.0, fill=(11, 11, 13)):
        super().__init__(t_in, None, None, False)
        self.r0 = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        self.r, self.stitch, self.fill = r, stitch, fill

    def bounds(self, res):
        return self.r0.makeOutset(300, 300)

    def draw(self, c, res, t):
        r0, R = self.r0, self.r
        out = skia.RRect.MakeRectXY(r0.makeOutset(70, 70), R + 70, R + 70)
        c.drawRRect(out, paint((0, 0, 0), 0.55, blur=60))                                # sunk into the dash
        inner = skia.RRect.MakeRectXY(r0, R, R)
        c.drawRRect(inner, paint(self.fill, 1.0))
        # hood shadow along the top inside edge
        c.save(); c.clipRRect(inner, skia.ClipOp.kIntersect, True)
        g = skia.GradientShader.MakeLinear([skia.Point(0, r0.top()), skia.Point(0, r0.top() + 900)],
                                           [skia.Color(0, 0, 0, 170), skia.Color(0, 0, 0, 0)])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRect(r0, gp)
        c.restore()
        # satin chrome rim: light along the top, dark along the bottom
        g = skia.GradientShader.MakeLinear([skia.Point(r0.left(), r0.top()), skia.Point(r0.right(), r0.bottom())],
                                           [skia.Color(214, 218, 226), skia.Color(96, 100, 108), skia.Color(170, 174, 182),
                                            skia.Color(62, 64, 70)], [0.0, 0.35, 0.6, 1.0])
        rp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=26); rp.setShader(g)
        c.drawRRect(skia.RRect.MakeRectXY(r0.makeOutset(13, 13), R + 13, R + 13), rp)
        c.drawRRect(skia.RRect.MakeRectXY(r0.makeOutset(30, 30), R + 30, R + 30), paint((0, 0, 0), 0.7, stroke=8))
        if self.stitch:
            sr = skia.RRect.MakeRectXY(r0.makeOutset(150, 150), R + 150, R + 150)
            sp = skia.Path(); sp.addRRect(sr)
            st = paint(STITCH, 0.85, stroke=14)
            st.setStrokeCap(skia.Paint.kRound_Cap)
            st.setPathEffect(skia.DashPathEffect.Make([46, 40], 0))
            c.drawPath(sp, st)


class Glass(Item):
    """A dark screen in the dash (trip computer, centre display): black glass with a faint blue-grey ground, a thin
    bezel and a diagonal reflection. Powers on at t_on (ground and reflection come up)."""
    z = -20

    def __init__(self, x0, y0, x1, y1, t_on=-3.0, r=90, ground=(10, 15, 24)):
        super().__init__(-3.0, None, None, t_on > 0)
        self.rect, self.t_on, self.r, self.ground = skia.Rect.MakeLTRB(x0, y0, x1, y1), t_on, r, ground

    def cues(self):
        return [("shimmer", self.t_on, 0.18, {})] if self.t_on > 0 else []

    def bounds(self, res):
        return self.rect.makeOutset(120, 120)

    def draw(self, c, res, t):
        r = self.rect
        rr = skia.RRect.MakeRectXY(r, self.r, self.r)
        c.drawRRect(skia.RRect.MakeRectXY(r.makeOutset(36, 36), self.r + 36, self.r + 36), paint((4, 4, 5), 1.0))
        c.drawRRect(skia.RRect.MakeRectXY(r.makeOutset(36, 36), self.r + 36, self.r + 36), paint((60, 64, 72), 0.8, stroke=6))
        on = ramp(t, self.t_on, 0.35) if self.t_on > 0 else 1.0
        c.drawRRect(rr, paint(lerp((5, 6, 8), self.ground, on), 1.0))
        if on > 0:
            c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
            g = skia.GradientShader.MakeRadial(skia.Point(r.centerX(), r.top() + r.height() * 0.3), max(r.width(), r.height()) * 0.8,
                                               [skia.Color(40, 70, 110, int(60 * on)), skia.Color(0, 0, 0, 0)])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g)
            c.drawRect(r, gp)
            c.restore()
        # reflection: a soft diagonal band across the glass
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        p = skia.Path()
        x0, y0, w, h = r.left(), r.top(), r.width(), r.height()
        p.moveTo(x0 + w * 0.10, y0); p.lineTo(x0 + w * 0.42, y0); p.lineTo(x0 + w * 0.10, y0 + h); p.lineTo(x0 - w * 0.22, y0 + h)
        p.close()
        c.drawPath(p, paint((255, 255, 255), 0.035, blur=40))
        c.restore()


class Screen(Glass):
    """The car's centre screen showing a photo (cropped to fit): glass, bezel, the photo slightly dimmed at the edges."""
    z = -18

    def __init__(self, x0, y0, x1, y1, key, crop=(0, 0, 1, 1), t_on=-3.0, r=80):
        super().__init__(x0, y0, x1, y1, t_on, r)
        self.key, self.crop = key, crop

    def draw(self, c, res, t):
        super().draw(c, res, t)
        r = self.rect
        on = ramp(t, self.t_on, 0.35) if self.t_on > 0 else 1.0
        if on <= 0:
            return
        img = res.image(self.key)
        iw, ih = img.width(), img.height()
        fx0, fy0, fx1, fy1 = self.crop
        src = skia.Rect.MakeLTRB(fx0 * iw, fy0 * ih, fx1 * iw, fy1 * ih)
        rr = skia.RRect.MakeRectXY(r, self.r, self.r)
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        ip = skia.Paint(AntiAlias=True); ip.setAlphaf(on)
        c.drawImageRect(img, src, r, SAMPLING, ip)
        g = skia.GradientShader.MakeRadial(skia.Point(r.centerX(), r.centerY()), r.width() * 0.62,
                                           [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 150)], [0, 0.6, 1])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRect(r, gp)
        p = skia.Path()
        x0, y0, w, h = r.left(), r.top(), r.width(), r.height()
        p.moveTo(x0 + w * 0.55, y0); p.lineTo(x0 + w * 0.80, y0); p.lineTo(x0 + w * 0.62, y0 + h); p.lineTo(x0 + w * 0.37, y0 + h)
        p.close()
        c.drawPath(p, paint((255, 255, 255), 0.05, blur=30))
        c.restore()


class Odometer(Item):
    """A mechanical odometer: black drums with white figures behind a chrome-framed window, '$' and ',' on fixed
    plates. Before t_lock the drums spin as a vertical blur (no readable figure); at t_lock they lock left to right
    onto the real digits with a small settle. Locked at frame 0 when t_lock <= 0. pulses = times the figures glow.
    (x, y) = centre of the window; size = figure height."""
    z = 40

    def __init__(self, text, x, y, size, t_lock=-3.0, pulses=(), glow_rgb=(255, 236, 214)):
        super().__init__(-3.0, None, None, t_lock > 0)
        self.text, self.x, self.y, self.size, self.t_lock = text, x, y, size, t_lock
        self.pulses, self.glow_rgb = tuple(pulses), glow_rgb
        s = size
        self.cells = []
        for ch in text:
            w = s * (0.64 if ch.isdigit() else 0.48 if ch == "$" else 0.26)
            self.cells.append((ch, w))
        self.gap = s * 0.06
        self.W = sum(w for _, w in self.cells) + self.gap * (len(self.cells) - 1)
        self.H = s * 1.22
        self.pad = s * 0.16

    def cues(self):
        return [("ticks", self.t_lock - 0.35, 0.35, {}), ("click", self.t_lock + 0.2, 0.45, {})] if self.t_lock > 0 else []

    def bounds(self, res):
        p = self.pad + 300
        return skia.Rect.MakeLTRB(self.x - self.W / 2 - p, self.y - self.H / 2 - p, self.x + self.W / 2 + p, self.y + self.H / 2 + p)

    def draw(self, c, res, t):
        s, W, H, pad = self.size, self.W, self.H, self.pad
        x0, y0 = self.x - W / 2, self.y - H / 2
        frame = skia.Rect.MakeLTRB(x0 - pad, y0 - pad, x0 + W + pad, y0 + H + pad)
        # housing: chrome frame + black well
        c.drawRRect(skia.RRect.MakeRectXY(frame.makeOutset(40, 40), 110, 110), paint((0, 0, 0), 0.7, blur=50))
        g = skia.GradientShader.MakeLinear([skia.Point(0, frame.top()), skia.Point(0, frame.bottom())],
                                           [skia.Color(226, 230, 236), skia.Color(110, 114, 122), skia.Color(60, 62, 68),
                                            skia.Color(150, 154, 160)], [0.0, 0.45, 0.55, 1.0])
        fp = skia.Paint(AntiAlias=True); fp.setShader(g)
        c.drawRRect(skia.RRect.MakeRectXY(frame.makeOutset(34, 34), 100, 100), fp)
        c.drawRRect(skia.RRect.MakeRectXY(frame, 70, 70), paint((5, 5, 6), 1.0))
        glow = 0.0
        for tp in self.pulses:
            if tp <= t < tp + 1.0:
                glow = max(glow, math.sin(math.pi * (t - tp) / 1.0))
        fnt = res.font("gaugeb", s)
        x = x0
        for i, (ch, w) in enumerate(self.cells):
            cell = skia.Rect.MakeLTRB(x, y0, x + w, y0 + H)
            if ch.isdigit():
                # the drum: dark at top and bottom, a little lighter in the middle
                dg = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y0 + H)],
                                                    [skia.Color(4, 4, 5), skia.Color(30, 30, 33), skia.Color(36, 36, 39),
                                                     skia.Color(30, 30, 33), skia.Color(4, 4, 5)], [0, 0.28, 0.5, 0.72, 1])
                dp = skia.Paint(AntiAlias=True); dp.setShader(dg)
                c.drawRect(cell, dp)
                tl = self.t_lock + 0.07 * i if self.t_lock > 0 else -9
                c.save(); c.clipRect(cell, skia.ClipOp.kIntersect, True)
                base = y0 + H / 2 + s * 0.36
                if t < tl:                                          # spinning: an unreadable vertical streak
                    sp = paint((236, 238, 240), 0.55, blur=None)
                    sp.setImageFilter(skia.ImageFilters.Blur(s * 0.02, s * 0.32))
                    ph = (t * 23.0 + i * 0.37) % 1.0
                    for k in range(-2, 3):
                        yy = base + (k + ph) * s * 1.15
                        dtext(c, res, "8", x + w / 2, yy, s, "gaugeb", sp, 0, "center")
                else:
                    u = ramp(t, tl, 0.22)
                    off = (1 - ease_out_back(u, 2.2)) * s * 0.35 if tl > 0 else 0.0
                    off += ((i * 37) % 7 - 3) * s * 0.006                    # drums never sit perfectly level
                    if glow > 0:
                        dtext(c, res, ch, x + w / 2, base + off, s, "gaugeb", paint(self.glow_rgb, 0.7 * glow, blur=s * 0.12), 0, "center")
                    dtext(c, res, ch, x + w / 2, base + off, s, "gaugeb", paint((238, 240, 242), 1.0), 0, "center")
                # cylinder shading over the figure
                sg = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y0 + H)],
                                                    [skia.Color(0, 0, 0, 230), skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 0),
                                                     skia.Color(0, 0, 0, 230)], [0, 0.3, 0.7, 1])
                spp = skia.Paint(AntiAlias=True); spp.setShader(sg)
                c.drawRect(cell, spp)
                c.restore()
                c.drawRect(skia.Rect.MakeLTRB(x - 4, y0, x + 4, y0 + H), paint((0, 0, 0), 0.9))
                c.drawRect(skia.Rect.MakeLTRB(x + w - 4, y0, x + w + 4, y0 + H), paint((0, 0, 0), 0.9))
            else:
                c.drawRect(cell, paint((8, 8, 9), 1.0))
                yb = y0 + H / 2 + s * (0.36 if ch == "$" else 0.40)
                sz = s * (0.86 if ch == "$" else 0.9)
                if glow > 0:
                    dtext(c, res, ch, x + w / 2, yb, sz, "gaugeb", paint(self.glow_rgb, 0.6 * glow, blur=s * 0.12), 0, "center")
                dtext(c, res, ch, x + w / 2, yb, sz, "gaugeb", paint((214, 218, 224), 0.95), 0, "center")
            x += w + self.gap
        _ = fnt
        # glass over the window: a faint top highlight
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(frame.left() + 30, frame.top() + 20, frame.right() - 30,
                                                             frame.top() + H * 0.28), 50, 50), paint((255, 255, 255), 0.05, blur=12))


class Dial(Item):
    """The payment gauge: a black face behind a chrome bezel, ticks every $20 and $100, figures every $200, an
    ice-blue backlight ring. Dark (unlit printing) until t_on, then it powers up. Values map to angles from 135 deg
    (bottom left, $0) clockwise through the top to 405 deg (bottom right, vmax)."""
    z = 20

    def __init__(self, cx, cy, R, t_on, vmax=1000):
        super().__init__(-3.0, None, None, True)
        self.cx, self.cy, self.R, self.t_on, self.vmax = cx, cy, R, t_on, vmax

    def ang(self, v):
        return math.radians(135 + 270 * clamp(v / self.vmax, -0.02, 1.02))

    def pt(self, v, r):
        a = self.ang(v)
        return self.cx + r * math.cos(a), self.cy + r * math.sin(a)

    def cues(self):
        return [("shimmer", self.t_on, 0.25, {})]

    def bounds(self, res):
        R = self.R * 1.3
        return skia.Rect.MakeLTRB(self.cx - R, self.cy - R, self.cx + R, self.cy + R)

    def draw(self, c, res, t):
        cx, cy, R = self.cx, self.cy, self.R
        on = ramp(t, self.t_on, 0.45)
        if 0 < on < 1:
            on *= 0.7 + 0.3 * (math.sin(t * 70) > 0)
        c.drawCircle(cx, cy + 40, R * 1.1, paint((0, 0, 0), 0.75, blur=70))
        g = skia.GradientShader.MakeSweep(cx, cy, [skia.Color(230, 234, 240), skia.Color(90, 94, 102), skia.Color(200, 204, 210),
                                                   skia.Color(70, 72, 78), skia.Color(230, 234, 240)])
        bp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=R * 0.07); bp.setShader(g)
        c.drawCircle(cx, cy, R * 1.035, bp)
        fg = skia.GradientShader.MakeRadial(skia.Point(cx, cy - R * 0.2), R * 1.1,
                                            [skia.Color(22, 24, 30), skia.Color(9, 10, 13), skia.Color(3, 3, 4)], [0, 0.7, 1])
        fp = skia.Paint(AntiAlias=True); fp.setShader(fg)
        c.drawCircle(cx, cy, R, fp)
        if on > 0:                                                    # the backlight ring
            c.drawCircle(cx, cy, R * 0.93, paint(ICEG, 0.20 * on, stroke=R * 0.10, blur=R * 0.06))
            c.drawCircle(cx, cy, R * 0.955, paint((200, 230, 255), 0.55 * on, stroke=R * 0.008))
        ink = lerp(DARKP, ICE, on)
        for v in range(0, self.vmax + 1, 20):
            major = v % 100 == 0
            r1, r2 = R * 0.90, R * (0.77 if major else 0.84)
            (x1, y1), (x2, y2) = self.pt(v, r1), self.pt(v, r2)
            sp = paint(ink, 1.0, stroke=R * (0.016 if major else 0.007))
            if on > 0 and major:
                c.drawLine(x1, y1, x2, y2, paint(ICEG, 0.5 * on, stroke=R * 0.03, blur=R * 0.015))
            c.drawLine(x1, y1, x2, y2, sp)
        fs = R * 0.14
        for v in range(200, self.vmax, 200):                          # $0 and the top end stay unlabelled: the bottom
            x, y = self.pt(v, R * 0.645)                                # corners are kept for the info line
            txt = f"{v:,}"
            if on > 0:
                dtext(c, res, txt, x, y + fs * 0.36, fs, "gauge", paint(ICEG, 0.45 * on, blur=fs * 0.1), 0.02)
            dtext(c, res, txt, x, y + fs * 0.36, fs, "gauge", paint(ink, 1.0), 0.02)


class Needle(Item):
    """A gauge needle: tapered, glowing (the Hub item caps it). moves = [(t, dur, value)], swung with a slight overshoot;
    dims = [(t, alpha)] fades it (a ghost of an earlier reading). Starts at 0 (at rest)."""
    z = 30

    def __init__(self, dial, rgb, moves, dims=(), t_in=-3.0, width=1.0):
        super().__init__(t_in, None, None, True)
        self.d, self.rgb, self.moves, self.dims, self.wk = dial, rgb, sorted(moves), sorted(dims), width

    def cues(self):
        return [("slide", t0, 0.2, {}) for (t0, du, v) in self.moves if t0 > 0 and du >= 0.3]

    def bounds(self, res):
        return self.d.bounds(res)

    def value(self, t):
        v = 0.0
        for (t0, du, tgt) in self.moves:
            if t < t0:
                break
            u = clamp((t - t0) / du) if du > 0 else 1.0
            v = v + (tgt - v) * ease_out_back(u, 1.25)
        return v

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.3) if self.t_in > 0 else 1.0
        lvl = 1.0
        for (td, ad) in self.dims:
            if t < td:
                break
            lvl = lvl + (ad - lvl) * ramp(t, td, 0.5)
        a *= lvl
        if a <= 0:
            return
        d = self.d
        v = self.value(t)
        ang = d.ang(v)
        ca, sa = math.cos(ang), math.sin(ang)
        L, tail, w = d.R * 0.86, d.R * 0.13, d.R * 0.026 * self.wk
        nx, ny = -sa, ca
        p = skia.Path()                                               # widest at the hub, a short counterweight tail
        p.moveTo(d.cx - ca * tail + nx * w * 0.8, d.cy - sa * tail + ny * w * 0.8)
        p.lineTo(d.cx + nx * w * 1.2, d.cy + ny * w * 1.2)
        p.lineTo(d.cx + ca * L + nx * w * 0.22, d.cy + sa * L + ny * w * 0.22)
        p.lineTo(d.cx + ca * L - nx * w * 0.22, d.cy + sa * L - ny * w * 0.22)
        p.lineTo(d.cx - nx * w * 1.2, d.cy - ny * w * 1.2)
        p.lineTo(d.cx - ca * tail - nx * w * 0.8, d.cy - sa * tail - ny * w * 0.8)
        p.close()
        c.save(); c.translate(d.R * 0.012, d.R * 0.03)
        c.drawPath(p, paint((0, 0, 0), 0.6 * a, blur=d.R * 0.015))
        c.restore()
        c.drawPath(p, paint(self.rgb, 0.55 * a, blur=d.R * 0.035))
        c.drawPath(p, paint(self.rgb, a))
        c.drawPath(p, paint((255, 255, 255), 0.35 * a, stroke=d.R * 0.004))


class Hub(Item):
    """The gauge's chrome hub cap, over every needle."""
    z = 34

    def __init__(self, dial):
        super().__init__(-3.0, None, None, False)
        self.d = dial

    def bounds(self, res):
        d = self.d
        return skia.Rect.MakeLTRB(d.cx - d.R * 0.2, d.cy - d.R * 0.2, d.cx + d.R * 0.2, d.cy + d.R * 0.2)

    def draw(self, c, res, t):
        d = self.d
        c.drawCircle(d.cx, d.cy + d.R * 0.02, d.R * 0.09, paint((0, 0, 0), 0.7, blur=d.R * 0.02))
        hg = skia.GradientShader.MakeLinear([skia.Point(d.cx, d.cy - d.R * 0.085), skia.Point(d.cx, d.cy + d.R * 0.085)],
                                            [skia.Color(210, 214, 222), skia.Color(40, 42, 48)])
        hp = skia.Paint(AntiAlias=True); hp.setShader(hg)
        c.drawCircle(d.cx, d.cy, d.R * 0.085, hp)
        c.drawCircle(d.cx, d.cy, d.R * 0.055, paint((14, 15, 18), 1.0))


class Selector(Item):
    """The term window inside the gauge, like a gear indicator: '48  72' with the active term lit in its colour and the
    other dark. states = [(t, '72' | '48' | None)]."""
    z = 35

    def __init__(self, x, y, size, states, labels=(("48", BLUE), ("72", ORANGE)), t_in=-3.0):
        super().__init__(t_in, None, None, True)
        self.x, self.y, self.size, self.states, self.labels = x, y, size, sorted(states, key=lambda s: s[0]), labels

    def cues(self):
        return [("click", t, 0.4, {}) for t, s in self.states if t > 0 and s]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.size * 2.5, self.y - self.size * 1.4, self.x + self.size * 2.5, self.y + self.size * 0.9)

    def draw(self, c, res, t):
        s = self.size
        cur, t_cur = None, -9
        for (ts, st) in self.states:
            if t >= ts:
                cur, t_cur = st, ts
        box = skia.Rect.MakeLTRB(self.x - s * 1.85, self.y - s * 1.1, self.x + s * 1.85, self.y + s * 0.35)
        c.drawRRect(skia.RRect.MakeRectXY(box, s * 0.18, s * 0.18), paint((3, 3, 4), 0.95))
        c.drawRRect(skia.RRect.MakeRectXY(box, s * 0.18, s * 0.18), paint((70, 74, 82), 0.9, stroke=s * 0.04))
        for i, (lab, rgb) in enumerate(self.labels):
            x = self.x + (i - 0.5) * s * 1.7
            lit = ramp(t, t_cur, 0.12) if cur == lab else 0.0
            col = lerp(DARKP, rgb, lit)
            if lit > 0:
                dtext(c, res, lab, x, self.y, s, "gaugeb", paint(rgb, 0.8 * lit, blur=s * 0.12), 0.02)
            dtext(c, res, lab, x, self.y, s, "gaugeb", paint(col, 1.0), 0.02)
        c.drawLine(self.x, self.y - s * 0.85, self.x, self.y + s * 0.1, paint((70, 74, 82), 0.9, stroke=s * 0.03))


class Interest(Item):
    """The interest display: one column per monthly payment, left to right, on one $ scale shared by both loans. The
    lower part of each column (dim steel) is the part that pays the car off, the red top is that month's interest
    (facts.schedule: balance x 7% / 12). Columns run on from t0 over dur. base = the columns' baseline."""
    z = 30

    def __init__(self, x0, base, pitch, rows, k, t0, dur, colw=0.74, name_rgb=ORANGE):
        super().__init__(t0 - 0.05, None, None, True)
        self.x0, self.base, self.pitch, self.rows, self.k, self.t0, self.dur, self.colw = x0, base, pitch, rows, k, t0, dur, colw
        self.name_rgb = name_rgb
        self.top = base - max(i + p for i, p in rows) * k

    def cues(self):
        return [("ticks", self.t0, 0.3, {})]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.top - 300, self.x0 + self.pitch * len(self.rows) + 100, self.base + 120)

    def draw(self, c, res, t):
        n = len(self.rows)
        shown = clamp((t - self.t0) / self.dur) * n
        if shown <= 0:
            return
        w = self.pitch * self.colw
        c.drawLine(self.x0 - 20, self.base + 22, self.x0 + self.pitch * n, self.base + 22, paint((90, 96, 108), 0.8, stroke=8))
        red = skia.Path()
        for j, (i_, p_) in enumerate(self.rows):
            u = clamp(shown - j)
            if u <= 0:
                break
            h = (i_ + p_) * self.k * ease_out_cubic(u)
            hi = i_ * self.k * ease_out_cubic(u)
            x = self.x0 + j * self.pitch
            c.drawRect(skia.Rect.MakeLTRB(x, self.base - h + hi, x + w, self.base), paint((58, 72, 92), 1.0))
            c.drawRect(skia.Rect.MakeLTRB(x, self.base - h + hi, x + w, self.base - h + hi + 6), paint((120, 140, 168), 0.8))
            red.addRect(skia.Rect.MakeLTRB(x, self.base - h, x + w, self.base - h + hi))
        c.drawPath(red, paint(RED, 0.45, blur=26))
        c.drawPath(red, paint(RED, 1.0))


class Bracket(Item):
    """A thin bracket that draws on between two x positions, ends ticked down toward what it marks."""
    z = 60

    def __init__(self, x0, x1, y, t_in, rgb=ICE, tick=110, width=16):
        super().__init__(t_in, None, None, True)
        self.x0, self.x1, self.y, self.rgb, self.tick, self.wd = x0, x1, y, rgb, tick, width

    def cues(self):
        return [("pencil", self.t_in, 0.25, {"dur": 0.4})]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 50, self.y - 50, self.x1 + 50, self.y + self.tick + 50)

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, 0.4)) * self.fade(t)
        if u <= 0:
            return
        p = skia.Path()
        p.moveTo(self.x0, self.y + self.tick); p.lineTo(self.x0, self.y); p.lineTo(self.x1, self.y); p.lineTo(self.x1, self.y + self.tick)
        seg = partial_path(p, u)
        c.drawPath(seg, paint(self.rgb, 0.5, stroke=self.wd * 2.5, blur=12))
        c.drawPath(seg, paint(self.rgb, 1.0, stroke=self.wd))


class Button(Item):
    """A backlit console button: satin black cap with a soft top highlight, a lamp strip on the left, the label
    printed in dim grey until pressed at t_on, when it clicks down, the label lights white and the lamp lights."""
    z = 30

    def __init__(self, x, y, w, h, t_on, big, small, lamp=GREEN, big_size=560, small_size=300):
        super().__init__(-3.0, None, None, True)
        self.x, self.y, self.w, self.h, self.t_on, self.big, self.small = x, y, w, h, t_on, big, small
        self.lamp, self.bs, self.ss = lamp, big_size, small_size

    def cues(self):
        return [("click", self.t_on, 0.7, {})]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 150, self.y - self.h / 2 - 150, self.x + self.w / 2 + 150, self.y + self.h / 2 + 150)

    def draw(self, c, res, t):
        x0, y0, x1, y1 = self.x - self.w / 2, self.y - self.h / 2, self.x + self.w / 2, self.y + self.h / 2
        press = ramp(t, self.t_on, 0.06) * (1 - ramp(t, self.t_on + 0.1, 0.18))
        on = ramp(t, self.t_on, 0.15)
        dy = 18 * press
        well = rrect(x0 - 26, y0 - 26, x1 + 26, y1 + 26, 120)
        c.drawRRect(well, paint((2, 2, 3), 1.0))
        c.drawRRect(rrect(x0 + 10, y0 + 30 - dy * 0.5, x1 + 10, y1 + 40 - dy, 100), paint((0, 0, 0), 0.8, blur=30 - 20 * press))
        cap = skia.Rect.MakeLTRB(x0, y0 + dy, x1, y1 + dy)
        g = skia.GradientShader.MakeLinear([skia.Point(0, cap.top()), skia.Point(0, cap.bottom())],
                                           [skia.Color(54, 56, 62), skia.Color(26, 27, 30), skia.Color(16, 16, 18)], [0, 0.35, 1])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRRect(skia.RRect.MakeRectXY(cap, 100, 100), gp)
        c.drawRRect(skia.RRect.MakeRectXY(cap.makeInset(6, 6), 94, 94), paint((120, 124, 132), 0.35, stroke=5))
        # the lamp strip
        lx = x0 + 150
        lr = skia.Rect.MakeLTRB(lx - 34, cap.top() + 170, lx + 34, cap.bottom() - 170)
        c.drawRRect(skia.RRect.MakeRectXY(lr, 34, 34), paint((20, 22, 20), 1.0))
        if on > 0:
            c.drawRRect(skia.RRect.MakeRectXY(lr.makeOutset(40, 40), 70, 70), paint(self.lamp, 0.45 * on, blur=60))
            c.drawRRect(skia.RRect.MakeRectXY(lr, 34, 34), paint(self.lamp, on))
            c.drawRRect(skia.RRect.MakeRectXY(lr.makeInset(16, 40), 18, 18), paint((255, 255, 255), 0.5 * on))
        # the label: big part on the first line, small part under it
        tx = lx + 170
        col = lerp(DARKP, ICE, on)
        bs, ss = self.bs, self.ss
        maxw = x1 - 120 - tx
        bs = min(bs, fit(res, self.big, maxw, "gaugeb", 0.02))
        ss = min(ss, fit(res, self.small, maxw, "gauge", 0.04)) if self.small else ss
        tot = cap_h(res, "gaugeb", bs) + (ss * 0.95 if self.small else 0)
        yb = cap.centerY() - tot / 2 + cap_h(res, "gaugeb", bs)
        if on > 0:
            dtext(c, res, self.big, tx, yb, bs, "gaugeb", paint(ICE, 0.5 * on, blur=bs * 0.08), 0.02, "left")
        dtext(c, res, self.big, tx, yb, bs, "gaugeb", paint(col, 1.0), 0.02, "left")
        if self.small:
            scol = lerp(DARKP, self.lamp, on)
            dtext(c, res, self.small, tx, yb + ss * 1.05, ss, "gauge", paint(scol, 1.0), 0.04, "left")


class Lamp(Item):
    """A warning lamp: the triangle-with-'!' symbol, dark until t_on, then lit with a glow (blinks twice)."""
    z = 60

    def __init__(self, x, y, s, t_on, rgb=AMBER, t_out=None, blink=True):
        super().__init__(-3.0, t_out, None, True)
        self.x, self.y, self.s, self.t_on, self.rgb, self.blink = x, y, s, t_on, rgb, blink

    def cues(self):
        return [("tick", self.t_on, 0.5, {})] if self.t_on > 0 else []

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.s * 1.5, self.y - self.s * 1.5, self.x + self.s * 1.5, self.y + self.s * 1.5)

    def draw(self, c, res, t):
        s = self.s
        on = ramp(t, self.t_on, 0.06) if self.t_on > 0 else 1.0
        if self.blink and self.t_on > 0 and t < self.t_on + 0.6:
            on *= 0.25 + 0.75 * (((t - self.t_on) // 0.15) % 2 == 0)
        on *= self.fade(t)
        col = lerp(DARKP, self.rgb, on)
        p = skia.Path()
        p.moveTo(self.x, self.y - s * 0.95); p.lineTo(self.x + s * 1.05, self.y + s * 0.8); p.lineTo(self.x - s * 1.05, self.y + s * 0.8)
        p.close()
        if on > 0:
            c.drawPath(p, paint(self.rgb, 0.6 * on, stroke=s * 0.2, blur=s * 0.3))
        sp = paint(col, 1.0, stroke=s * 0.16)
        sp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(p, sp)
        c.drawRoundRect(skia.Rect.MakeLTRB(self.x - s * 0.08, self.y - s * 0.4, self.x + s * 0.08, self.y + s * 0.25), s * 0.06, s * 0.06,
                        paint(col, 1.0))
        c.drawCircle(self.x, self.y + s * 0.5, s * 0.09, paint(col, 1.0))


class KeyFob(Item):
    """A prop lying on the dash: a car key fob (black, three rubber buttons, a metal key blade) on a steel ring with
    a dealer's paper hang tag. tag = the text written on the tag (the film's example price)."""
    z = -10

    def __init__(self, x, y, s=1.0, rot=0.0, tag=None):
        super().__init__(-3.0, None, None, False)
        self.x, self.y, self.s, self.rot, self.tag = x, y, s, rot, tag

    def bounds(self, res):
        R = 1700 * self.s
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def draw(self, c, res, t):
        s = self.s
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        # blade
        blade = skia.Path()
        blade.moveTo(-60, 300); blade.lineTo(60, 300); blade.lineTo(60, 900); blade.lineTo(0, 990); blade.lineTo(-60, 940); blade.close()
        c.drawPath(blade, paint((0, 0, 0), 0.6, blur=20))
        bg = skia.GradientShader.MakeLinear([skia.Point(-60, 0), skia.Point(60, 0)],
                                            [skia.Color(120, 124, 130), skia.Color(210, 214, 220), skia.Color(90, 94, 100)])
        bp = skia.Paint(AntiAlias=True); bp.setShader(bg)
        c.drawPath(blade, bp)
        c.drawLine(-10, 380, -10, 880, paint((70, 72, 78), 0.8, stroke=10))
        # fob body
        body = rrect(-230, -380, 230, 360, 200)
        c.drawRRect(rrect(-210, -340, 250, 400, 200), paint((0, 0, 0), 0.7, blur=40))
        fg = skia.GradientShader.MakeLinear([skia.Point(-230, -380), skia.Point(230, 360)],
                                            [skia.Color(58, 60, 66), skia.Color(18, 18, 20), skia.Color(10, 10, 12)])
        fp = skia.Paint(AntiAlias=True); fp.setShader(fg)
        c.drawRRect(body, fp)
        c.drawRRect(body, paint((140, 144, 152), 0.4, stroke=8))
        for by in (-170, 0, 170):
            c.drawRRect(rrect(-120, by - 60, 120, by + 60, 60), paint((34, 35, 39), 1.0))
            c.drawRRect(rrect(-120, by - 60, 120, by + 60, 60), paint((90, 94, 100), 0.5, stroke=6))
        # ring
        c.drawCircle(0, -560, 170, paint((0, 0, 0), 0.5, stroke=36, blur=10))
        c.drawCircle(0, -560, 170, paint((176, 180, 188), 1.0, stroke=28))
        if self.tag:
            # string to a paper tag
            sp = skia.Path(); sp.moveTo(0, -730); sp.cubicTo(-120, -900, -260, -980, -420, -1060)
            c.drawPath(sp, paint((226, 220, 204), 0.9, stroke=12))
            c.save(); c.translate(-760, -1180); c.rotate(-18)
            tg = skia.Path()
            tg.moveTo(-420, -230); tg.lineTo(300, -230); tg.lineTo(420, 0); tg.lineTo(300, 230); tg.lineTo(-420, 230); tg.close()
            c.drawPath(tg, paint((0, 0, 0), 0.55, blur=30))
            c.drawPath(tg, paint((232, 224, 200), 1.0))
            c.drawCircle(300, 0, 44, paint((20, 20, 22), 1.0))
            c.drawCircle(300, 0, 44, paint((180, 160, 120), 1.0, stroke=10))
            dtext(c, res, self.tag, -70, 95, 250, "gaugeb", paint((28, 30, 36), 0.95), 0.02)
            c.restore()
        c.restore()


# ------------------------------------------------------------------ the film
def build_film(doc):
    T = Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    BOARD.make()                                                   # assets/prep/vinyl.png (once)
    look = dict(LOOKS["charcoal"], board="vinyl.png", bg=BG, grade=(1.0, 1.0, 1.03), dim=DIM, glow=0.30, vignette=0.6,
                grain=0.02, curve=0.22)
    film = Film(dur, fps=30, look=look)
    kit.use_look("charcoal")
    kit._cur.update(ink=ICE, mute=MUTE, accent=ORANGE, good=GREEN, bad=RED, on_accent=NAVY, dim=DIM)
    film.fade_in, film.fade_out = 0.0, 0.0                         # the last frame IS the first frame: no dip to black
    film.room_tone = [[0, dur]]
    add, cue = film.add, film.cue
    cam = Cam(film, "short")
    res = doc.res()
    add(CaptionBand(film))
    SAFE_W, SAFE_H = cam.F["safe_w"], cam.F["safe_h"]

    def tw(text, size, font="gauge", track=0.03):
        return text_width(res, text, size, font, track)

    def blk(t, x, y0, y1, k=1.0, rot=0.0, strength=0.3, light=None, w=PW + 300, zmax=0.95, radius=None, ax=None):
        """Frame the block y0..y1 (width w, centred on x) in the safe box (zoom capped at zmax, times k)."""
        z = min(zmax, cam.fit(w, y1 - y0, 0.95)) * k
        cy = (y0 + y1) / 2
        cam(t, x, cy, z, rot, radius=radius or 0.45 * FH / z, strength=strength, light=light or (x, cy),
            at=SAFE_H / 2, ax=SAFE_W / 2 if ax is None else ax)
        return z

    def hold(t):
        """Repeat the latest camera and spotlight key at t: a dead hold, so the spline cannot drift toward the next
        cluster before the move."""
        ck = max(film.cam_keys, key=lambda k: k[0]); film.cam(t, *ck[1:])
        fk = max(film.focus_keys, key=lambda k: k[0]); film.focus(t, *fk[1:])

    def lit(text, x, y, size, t=-3.0, rgb=ICE, **k):
        return add(Lit(text, x, y, size, t, rgb=rgb, **k))

    def note(text, x, y, t=-3.0, size=200, rgb=MUTE, **k):
        return add(Lit(text, x, y, size, t, rgb=rgb, font=k.pop("font", "gaugem"), track=k.pop("track", 0.06),
                       max_w=k.pop("max_w", CW), glow=k.pop("glow", 0.15), **k))

    # ============================================================ A  HOOK (frame 0): line 1 (and 14)
    A0 = -2600
    ya = A0 + 330
    ya += cap_h(res, "gaugem", 190)
    note("AN EXAMPLE  ·  " + F.PRICE_TXT + " BORROWED  ·  72 MONTHS  ·  " + F.APR_TXT, XL, ya, -3.0, size=190, max_w=CW)
    Q1 = "WHAT DOES A " + F.PRICE_TXT + " CAR"
    s_q1 = min(640, fit(res, Q1, CW, "gaugeb", 0.02))
    yq1 = ya + 230 + cap_h(res, "gaugeb", s_q1)
    lit(Q1, XL, yq1, s_q1, -3.0, font="gaugeb", track=0.02, glow=0.25)
    s_q2 = min(860, fit(res, "REALLY COST?", CW, "gaugeb", 0.02))
    yq2 = yq1 + 0.22 * s_q2 + cap_h(res, "gaugeb", s_q2)
    lit("REALLY COST?", XL, yq2, s_q2, -3.0, rgb=ORANGE, font="gaugeb", track=0.02, glow=0.4)
    # the odometer
    od_s = 640
    od = Odometer(F.TOT72_TXT, XL, 0, od_s)
    od_s = od_s * min(1.0, (CW - 2 * od.pad - 80) / od.W)
    od = Odometer(F.TOT72_TXT, XL, 0, od_s)
    yo = yq2 + 260 + od.pad + 34 + od.H / 2
    t_tot = W(14, "total") - 0.1
    od = add(Odometer(F.TOT72_TXT, XL, yo, od_s, t_lock=-3.0, pulses=(W(1, "forty-three") - 0.1, t_tot)))
    od_bot = yo + od.H / 2 + od.pad + 34
    yl = od_bot + 140 + cap_h(res, "gaugeb", 300)
    s_tl = min(300, fit(res, "TOTAL YOU PAY  ON A 72-MONTH LOAN", CW - 150, "gaugeb", 0.04))
    w1, w2 = tw("TOTAL YOU PAY", s_tl, "gaugeb", 0.04), tw("ON A 72-MONTH LOAN", s_tl, "gaugeb", 0.04)
    gap_tl = s_tl * 0.35
    x_tl = XL - (w1 + gap_tl + w2) / 2
    lit("TOTAL YOU PAY", x_tl, yl, s_tl, -3.0, font="gaugeb", align="left", track=0.04, glow=0.25)
    lit("ON A 72-MONTH LOAN", x_tl + w1 + gap_tl, yl, s_tl, -3.0, rgb=ORANGE, font="gaugeb", align="left", track=0.04, glow=0.3)
    # the showroom on the car's own screen (cropped to the cars)
    sw = CW - 100
    sh = 1020
    s_top = yl + 230
    add(Screen(XL - sw / 2, s_top, XL + sw / 2, s_top + sh, "P01", crop=(0.0, 0.47, 1.0, 0.47 + (sh / sw) * 1024 / 683 * 1.0)))
    A1 = s_top + sh + 220
    add(Pod(XL - PW / 2, A0, XL + PW / 2, A1))
    add(Glow(XL, (A0 + A1) / 2, 3600, a=0.06))
    # the camera keys of the opening frame (also the loop's last frame)

    def a_key(t, k=1.0, rot=-0.3):
        return blk(t, XL, A0 - 60, A1 + 40, k=k, rot=rot, zmax=0.95, light=(XL, yo - 400))

    zA = a_key(0.0)
    a_key(W(1, "forty-three"), k=1.02, rot=-0.15)
    a_key(E(1) - 0.05, k=1.035, rot=0.0)
    hold(E(1) + 0.05)
    cue("impact", W(1, "forty-three") - 0.05, 0.35)

    # ============================================================ B  THE MONTHLY PAYMENT: lines 2-6 (and 12)
    B0 = A1 + 700
    yb = B0 + 300 + cap_h(res, "gaugeb", 330)
    t2 = W(2, "monthly") - 0.15
    lit("THE MONTHLY PAYMENT", XL, yb, 330, t2, font="gaugeb", track=0.06, glow=0.3)
    R = 1400
    dcx, dcy = XL, yb + 220 + R * 1.06
    t_on = W(2, "payment") - 0.1
    dial = add(Dial(dcx, dcy, R, t_on, F.DIAL_MAX))
    lit("$ PER MONTH", dcx, dcy - R * 0.30, 200, t_on + 0.2, rgb=MUTE, font="gaugem", track=0.08, glow=0.2, z=25)
    t72 = W(3, "seventy-two") - 0.05
    t7 = W(3, "seven percent") - 0.05
    t597 = W(4, "five hundred") - 0.06
    t48 = W(5, "forty-eight") - 0.05
    t838 = W(5, "eight hundred") - 0.06
    t12 = L(12)
    t670 = W(12, "six hundred") - 0.06
    ys = dcy + R * 0.35                                             # the term window, under the hub
    add(Selector(dcx, ys, 270, [(t72, "72"), (t48, "48"), (t12 + 0.1, None)]))
    lit("MONTHS", dcx, ys + 270 * 0.35 + 40 + cap_h(res, "gaugem", 170), 170, t_on + 0.2, rgb=MUTE, font="gaugem", track=0.1,
        glow=0.15, z=25)
    y_info = dcy + R * 0.73                                         # the info line between the bottom corners
    apr = lit(F.APR_TXT + "  ·  EXAMPLE RATE", dcx, y_info, 250, t7, rgb=ICE, font="gaugeb", track=0.05, glow=0.3,
              max_w=1450)
    t_check = W(6, "check") - 0.08
    apr.t_out = t_check - 0.35
    s_ck = min(250, fit(res, "CHECK INTEREST", 1450 - 330, "gaugeb", 0.05))
    w_ck = tw("CHECK INTEREST", s_ck, "gaugeb", 0.05)
    ck_x0 = dcx - (w_ck + 330) / 2
    add(Lamp(ck_x0 + 130, y_info - cap_h(res, "gaugeb", s_ck) * 0.45, 135, t_check, AMBER, t_out=t12 - 0.2))
    lit("CHECK INTEREST", ck_x0 + 330, y_info, s_ck, t_check, rgb=AMBER, font="gaugeb", align="left", track=0.05, glow=0.45,
        t_out=t12 - 0.2)
    # needles: the ignition self-test on line 2, then 72 (orange), 48 (blue), the 20/4/10 car (green)
    t_test = t_on + 0.25
    add(Needle(dial, ORANGE, [(t_test, 0.55, F.DIAL_MAX), (t_test + 0.6, 0.5, 0.0), (W(4, "friendly") - 0.15, 0.6, F.p72)],
               dims=[(t48, 0.55), (W(6, "Longer") - 0.1, 1.0), (t_check, 0.6), (t12 + 0.05, 0.25)]))
    add(Needle(dial, BLUE, [(t838 - 0.55, 0.6, F.p48)], dims=[(t_check, 0.6), (t12 + 0.05, 0.25)], t_in=t48))
    add(Needle(dial, GREEN, [(t670 - 0.5, 0.6, F.p_rule)], t_in=t12 + 0.2, width=1.1))
    add(Hub(dial))
    # the trip display under the gauge
    gx0, gx1 = XL - 1700, XL + 1700
    g_top = dcy + R * 1.06 + 260
    rowh = 700
    g_bot = g_top + 150 + 3 * rowh + 60
    add(Glass(gx0, g_top, gx1, g_bot, t_on=t_on + 0.1))
    rows_c = [g_top + 150 + rowh * (i + 0.5) for i in range(3)]    # row centres
    VX = gx1 - 400                                                 # right edge of the figures
    vs = 580
    vb = [y + cap_h(res, "gaugeb", vs) / 2 for y in rows_c]         # figure baselines (centred in the row)
    lb = [y - 25 for y in rows_c]                                  # label baselines; sub-labels 230 under them
    rows_y = vb
    lit("72 MONTHS", gx0 + 170, lb[0], 300, t72 + 0.1, rgb=ORANGE, font="gaugeb", align="left", track=0.05)
    lit(F.P72_TXT, VX, vb[0], vs, t597, rgb=ORANGE, font="gaugeb", align="right", land=True, hit=0.3,
        q_from=W(2, "hides") - 0.2, glow=0.4)
    lit("/MO", VX + 40, vb[0], 220, t597 + 0.1, rgb=MUTE, font="gaugem", align="left", track=0.04)
    lit("48 MONTHS", gx0 + 170, lb[1], 300, t48 + 0.1, rgb=BLUE, font="gaugeb", align="left", track=0.05)
    lit(F.P48_TXT, VX, vb[1], vs, t838, rgb=BLUE, font="gaugeb", align="right", land=True, hit=0.3, glow=0.4)
    lit("/MO", VX + 40, vb[1], 220, t838 + 0.1, rgb=MUTE, font="gaugem", align="left", track=0.04)
    t_cheap = W(6, "cheaper") - 0.2
    lit("LOOKS CHEAPER", gx0 + 170, lb[0] + 240, 210, t_cheap, rgb=ORANGE, font="gaugem", align="left", track=0.07,
        glow=0.25, max_w=1600)
    # row 3 (line 12): the 20/4/10 car
    lit(F.RULE_TXT + " CAR", gx0 + 170, lb[2], 300, t12 + 0.15, rgb=GREEN, font="gaugeb", align="left", track=0.05)
    lit(F.LOAN_RULE_TXT + " OVER 48 MO", gx0 + 170, lb[2] + 240, 210, W(12, "car") - 0.05, rgb=MUTE, font="gaugem",
        align="left", track=0.06, max_w=1600, type_on=0.4)
    lit(F.PRULE_TXT, VX, vb[2], vs, t670, rgb=GREEN, font="gaugeb", align="right", land=True, hit=0.35, glow=0.45)
    lit("/MO", VX + 40, vb[2], 220, t670 + 0.1, rgb=MUTE, font="gaugem", align="left", track=0.04)
    for i in (1, 2):
        add(_Line(gx0 + 120, gx1 - 120, g_top + 150 + rowh * i - 40, (50, 60, 78)))
    B1 = g_bot + 200
    add(Pod(XL - PW / 2, B0, XL + PW / 2, B1))
    add(Glow(dcx, dcy, 3200, a=0.05, t_in=t_on))
    # camera: tilt down from A onto the gauge; self-test; 72 / 7%; $597; 48 / $838; pull back; the lamp; whip right
    dial_top, dial_bot = dcy - R * 1.1, dcy + R * 1.1
    blk(L(2) + 0.35, XL, B0 - 60, dial_bot + 100, rot=0.3, zmax=0.95, light=(dcx, dcy))
    blk(E(2) - 0.05, XL, B0 - 60, dial_bot + 100, k=1.025, rot=0.2, light=(dcx, dcy))
    blk(t72 + 0.25, XL, dial_top - 120, dial_bot + 80, k=1.03, rot=0.1, light=(dcx, dcy - R * 0.36), zmax=1.0)
    blk(E(3) - 0.05, XL, dial_top - 120, dial_bot + 80, k=1.05, rot=0.0, light=(dcx, dcy + R * 0.3), zmax=1.0)
    blk(t597 + 0.2, XL, dial_top - 60, rows_y[0] + 200, rot=-0.2, light=(dcx, dcy + R * 0.6), zmax=0.95)
    blk(E(4) - 0.05, XL, dial_top - 60, rows_y[0] + 200, k=1.02, rot=-0.3, light=(dcx, dcy + R * 0.6), zmax=0.95)
    blk(t838 + 0.2, XL, dial_top - 60, rows_y[1] + 200, rot=-0.1, light=(dcx, dcy + R * 0.8), zmax=0.95)
    zB = blk(L(6) + 0.3, XL, dial_top - 80, rows_y[1] + 260, k=0.97, rot=0.15, light=(dcx, dcy + R * 0.7), strength=0.22)
    cam(t_check + 0.2, dcx, y_info - 120, 1.3, 0.4, radius=1300, strength=0.45, light=(dcx, y_info - 100))
    cam(W(6, "interest") + 0.05, dcx, y_info - 110, 1.34, 0.5, radius=1300, strength=0.45, light=(dcx, y_info - 100))
    hold(W(6, "interest") + 0.15)
    cue("riser", t_check - 0.2, 0.25, dur=0.6)

    # ============================================================ C  TOTAL INTEREST: lines 7-9
    C0 = B0 - 100
    yc = C0 + 300 + cap_h(res, "gaugeb", 400)
    t7l = L(7)
    lit("TOTAL INTEREST", XR, yc, 400, t7l - 0.1, font="gaugeb", track=0.06, glow=0.3)
    note("EACH COLUMN = 1 MONTHLY PAYMENT  ·  RED = ITS INTEREST", XR, yc + 300, t7l + 0.1, size=200, max_w=CW - 100)
    note(F.PRICE_TXT + " AT " + F.APR_TXT + ", AN EXAMPLE RATE, ON BOTH", XR, yc + 560, t7l + 0.25, size=200, max_w=CW - 100)
    pitch = 3240 / 72
    sx0 = XR - 1620
    kpx = 1100 / F.p48                                              # world px per $ (one scale for both loans)
    r72 = [(i, p) for i, p in F.SCHED72]
    r48 = [(i, p) for i, p in F.SCHED48]
    yl72 = yc + 560 + 470
    lit("72 MONTHS", sx0, yl72, 320, t7l + 0.05, rgb=ORANGE, font="gaugeb", align="left", track=0.05)
    base72 = yl72 + 180 + F.p72 * kpx
    t8k = W(7, "eight thousand") - 0.06
    add(Interest(sx0, base72, pitch, r72, kpx, t7l + 0.1, t8k - t7l - 0.15))
    yv72 = base72 + 140 + cap_h(res, "gaugeb", 600)
    lit(F.INT72_TXT, sx0 + 72 * pitch, yv72, 600, t8k, rgb=RED, font="gaugeb", align="right", land=True, hit=0.35, glow=0.45)
    lit("INTEREST", sx0, yv72, 260, t8k + 0.15, rgb=MUTE, font="gaugem", align="left", track=0.08)
    yl48 = yv72 + 420
    t48c = W(8, "Forty-eight") - 0.05
    lit("48 MONTHS", sx0, yl48, 320, t48c, rgb=BLUE, font="gaugeb", align="left", track=0.05)
    base48 = yl48 + 180 + F.p48 * kpx
    t52 = W(8, "fifty-two") - 0.06
    add(Interest(sx0, base48, pitch, r48, kpx, t48c + 0.1, t52 - t48c - 0.15, name_rgb=BLUE))
    yv48 = base48 + 140 + cap_h(res, "gaugeb", 600)
    lit(F.INT48_TXT, sx0 + 48 * pitch, yv48, 600, t52, rgb=RED, font="gaugeb", align="right", land=True, hit=0.3, glow=0.45)
    lit("INTEREST", sx0 + 48 * pitch + 60, yv48, 260, t52 + 0.15, rgb=MUTE, font="gaugem", align="left", track=0.08)
    # the 48-month loan ends here: a dashed marker through both strips; the 24 extra payments bracketed
    t_two = W(9, "two") - 0.1
    xm = sx0 + 48 * pitch - pitch * 0.13
    add(_Dash(xm, yl72 + 60, base72 + 30, t_two - 0.3))             # through the 72 strip: where the 48 ends
    add(Bracket(xm + 20, sx0 + 72 * pitch - pitch * 0.26, yl72 - 330 + 330, t_two, ICE, tick=110, width=16))
    lit("+24 PAYMENTS", sx0 + 72 * pitch, yl72 - 40, 250, W(9, "extra") - 0.05, font="gaugeb", align="right", track=0.05,
        glow=0.35)
    t27 = W(9, "twenty-seven") - 0.06
    yd = yv48 + 330 + cap_h(res, "gaugeb", 700)
    lit("OVER " + F.EXTRA_TXT + " MORE", XR, yd, 700, t27, rgb=RED, font="gaugeb", land=True, hit=0.45, glow=0.5,
        max_w=CW - 100)
    note("IN INTEREST, FOR THE SAME CAR AT THE SAME RATE", XR, yd + 330, t27 + 0.2, size=240, rgb=ICE, max_w=CW - 100)
    C1 = yd + 520
    add(Pod(XR - PW / 2, C0, XR + PW / 2, C1))
    add(Glow(XR, (C0 + C1) / 2, 3600, a=0.05, t_in=t7l))
    cue("boom", t27, 0.3)
    # camera: whip right across the seam; the 72 strip runs; tilt to 48; pull back over both
    blk(L(7) + 0.3, XR, C0 - 60, yv72 + 200, rot=-0.3, zmax=0.95, light=(XR, (yl72 + base72) / 2))
    blk(t8k + 0.15, XR, C0 - 60, yv72 + 200, k=1.03, rot=-0.15, light=(XR + 600, base72))
    blk(t48c + 0.3, XR, C0 - 60, yv48 + 200, rot=0.1, zmax=0.95, light=(XR - 300, (yl48 + base48) / 2))
    blk(t52 + 0.15, XR, C0 - 60, yv48 + 200, k=1.03, rot=0.2, light=(XR - 300, base48))
    zC = blk(t_two + 0.1, XR, C0 - 60, C1 + 60, rot=0.1, strength=0.18)
    blk(E(9) - 0.05, XR, C0 - 60, C1 + 60, k=1.025, rot=0.0, strength=0.18, light=(XR, yd - 300))
    hold(E(9) + 0.05)

    # ============================================================ D  THE 20/4/10 GUIDELINE: lines 10-11
    D0 = C1 + 750
    yd0 = D0 + 300 + cap_h(res, "gaugeb", 440)
    t10 = L(10)
    lit("THE " + F.RULE_TXT + " GUIDELINE", XR, yd0, 440, t10 - 0.05, rgb=GREEN, font="gaugeb", track=0.05, glow=0.4,
        max_w=CW - 100)
    note("A COMMON RULE OF THUMB, NOT A LAW", XR, yd0 + 300, t10 + 0.2, size=210)
    bw, bh, bg_ = 3300, 960, 230
    by = [yd0 + 520 + bh / 2 + i * (bh + bg_) for i in range(3)]
    add(Button(XR, by[0], bw, bh, W(10, "twenty") - 0.08, "20% DOWN", "ON THIS CAR: " + F.DOWN_TXT))
    add(Button(XR, by[1], bw, bh, W(10, "four") - 0.08, "4 YEARS MAX", "48 MONTHS OR LESS"))
    add(Button(XR, by[2], bw, bh, W(11, "ten") - 0.08, "UNDER 10%", "CAR COSTS, OF PRE-TAX INCOME", big_size=560, small_size=270))
    D1 = by[2] + bh / 2 + 240
    add(Pod(XR - PW / 2, D0, XR + PW / 2, D1))
    add(Glow(XR, (D0 + D1) / 2, 3400, a=0.05, t_in=t10))
    blk(L(10) + 0.3, XR, D0 - 60, by[1] + bh / 2 + 120, rot=0.25, zmax=0.95, light=(XR, by[0]))
    blk(W(10, "four") + 0.1, XR, D0 - 60, by[1] + bh / 2 + 120, k=1.03, rot=0.1, light=(XR, by[1]))
    blk(L(11) + 0.15, XR, yd0 - 200, D1 + 60, rot=-0.1, zmax=0.95, light=(XR, by[2]))
    blk(E(11) - 0.05, XR, yd0 - 200, D1 + 60, k=1.03, rot=-0.25, light=(XR, by[2]))
    hold(E(11) + 0.1)

    # ============================================================ B again: the 20/4/10 car: line 12
    blk(L(12) + 0.4, XL, dial_top - 80, g_bot + 120, rot=0.2, zmax=0.9, light=(dcx, dcy + R * 0.5), strength=0.22)
    blk(t670 + 0.15, XL, dial_top - 80, g_bot + 120, k=1.03, rot=0.1, light=(dcx, rows_c[2] - 600), strength=0.25)
    blk(E(12) - 0.05, XL, dial_top - 80, g_bot + 120, k=1.05, rot=0.0, light=(dcx, rows_c[2] - 500), strength=0.25)
    add(RowDim(gx0 + 40, g_top + 60, gx1 - 40, g_top + 150 + 2 * rowh - 50, L(12) + 0.3, L(13) + 0.3))
    hold(E(12) + 0.05)

    # ============================================================ F  INCOME NEEDED (column R, level with the odometer): line 13
    t13 = L(13)
    f_on = t13 - 0.15
    t80 = W(13, "eighty") - 0.06
    t_ins = W(13, "insurance") - 0.12
    s_h = min(330, fit(res, "INCOME NEEDED, BY " + F.RULE_TXT, CW - 300, "gaugeb", 0.06))
    s80 = min(1000, fit(res, "OVER " + F.INCOME_TXT, CW - 300, "gaugeb", 0.02))
    LAMP_TXT = "LOAN PAYMENT ONLY  ·  INSURANCE NOT COUNTED"
    s_l = min(250, fit(res, LAMP_TXT, CW - 300 - 330, "gaugeb", 0.05))
    rel = []                                                       # baselines relative to the content top
    y = cap_h(res, "gaugeb", s_h); rel.append(y)
    y += 300 + cap_h(res, "gaugeb", s80); rel.append(y)
    y += 190 + cap_h(res, "gaugeb", 380); rel.append(y)
    y += 260 + cap_h(res, "gaugem", 280); rel.append(y)
    y += 330 + cap_h(res, "gaugeb", s_l); rel.append(y)
    content_h = y
    F0 = yo - (content_h + 2 * 280 + 2 * 180) / 2                  # the pod is centred on the odometer: a level whip home
    c0 = F0 + 180 + 280
    F1 = c0 + content_h + 280 + 180
    yf, y80, yy, yso, yl_ = (c0 + r for r in rel)
    add(Glass(XR - 1650, F0 + 180, XR + 1650, F1 - 180, t_on=f_on, r=110))
    lit("INCOME NEEDED, BY " + F.RULE_TXT, XR, yf, s_h, f_on + 0.1, font="gaugeb", track=0.06, glow=0.3)
    lit("OVER " + F.INCOME_TXT, XR, y80, s80, t80, rgb=GREEN, font="gaugeb", track=0.02, land=True, hit=0.45, glow=0.5)
    lit("A YEAR, BEFORE TAX", XR, yy, 380, t80 + 0.15, font="gaugeb", track=0.06, glow=0.3)
    note("SO " + F.PRULE_TXT + " A MONTH STAYS UNDER 10%", XR, yso, W(13, "year") - 0.1, size=280, rgb=ICE, max_w=CW - 300)
    w_l = tw(LAMP_TXT, s_l, "gaugeb", 0.05)
    lx0 = XR - (w_l + 330) / 2
    add(Lamp(lx0 + 130, yl_ - cap_h(res, "gaugeb", s_l) * 0.45, 135, t_ins, AMBER))
    lit(LAMP_TXT, lx0 + 330, yl_, s_l, t_ins, rgb=AMBER, font="gaugeb", align="left", track=0.05, glow=0.35)
    add(Pod(XR - PW / 2, F0, XR + PW / 2, F1, stitch=True))
    add(Glow(XR, (F0 + F1) / 2, 3400, a=0.05, t_in=f_on))
    blk(t13 + 0.4, XR, F0 - 60, F1 + 60, rot=-0.2, zmax=0.95, light=(XR, y80 - 300))
    blk(t80 + 0.2, XR, F0 - 60, F1 + 60, k=1.03, rot=-0.1, light=(XR, y80 - 300))
    blk(E(13) - 0.1, XR, F0 - 60, F1 + 60, k=1.05, rot=0.0, light=(XR, y80 + 300))
    hold(E(13))

    # ============================================================ the close: a level whip left onto the opening frame
    t_home = W(14, "Check") - 0.1
    a_key(t_home, k=1.0, rot=-0.3)
    a_key(dur, k=1.0, rot=-0.3)
    zA_ = zA
    _ = (zB, zC, zA_)

    # ============================================================ the dashboard around the pods
    seam = []
    for k in range(0, 61):
        y = -9000 + k * 500
        seam.append((60 * math.sin(y / 4200.0), y))
    add(Seam(seam))
    hy = (A1 + B0) / 2
    add(Seam([(-6500 + k * 400, hy + 50 * math.sin(k / 3.0)) for k in range(0, 33)], light=0.35))
    add(KeyFob(380, yo + 350, 0.7, rot=33, tag=F.PRICE_TXT))       # in the gutter: glimpsed on the whip home
    add(KeyFob(XL - 500, B1 + 1500, 0.9, rot=-30))

    # ============================================================ veils: old clusters sink back while the camera is away
    lift = t_home - 0.25
    pad = 260
    add(Veil(film, XL - PW / 2 - pad, A0 - pad, XL + PW / 2 + pad, A1 + pad, L(2) + 0.2, lift))                 # A above B
    add(Veil(film, XL - PW / 2 - pad, B0 - pad, XL + PW / 2 + pad, B1 + pad, L(7) + 0.1, L(12) - 0.25, strength=0.9))
    add(Veil(film, XR - PW / 2 - pad, C0 - pad, XR + PW / 2 + pad, C1 + pad, L(10) + 0.25, lift, strength=0.92))   # C above D
    add(Veil(film, XL - PW / 2 - pad, B0 - pad, XL + PW / 2 + pad, B1 + pad, L(13) + 0.2, lift, strength=0.9))   # B again
    return film


class RowDim(Item):
    """Dims part of a display (the glass ground at alpha) so the row that matters leads."""
    z = 74

    def __init__(self, x0, y0, x1, y1, t_in, t_out=None, a=0.62, rgb=(10, 15, 24)):
        super().__init__(t_in, t_out, None, False)
        self.rect, self.a, self.rgb = skia.Rect.MakeLTRB(x0, y0, x1, y1), a, rgb

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        a = self.a * ease_in_out(ramp(t, self.t_in, 0.4)) * self.fade(t)
        if a > 0:
            c.drawRect(self.rect, paint(self.rgb, a))


class _Line(Item):
    """A thin divider between rows of a display."""
    z = 25

    def __init__(self, x0, x1, y, rgb):
        super().__init__(-3.0, None, None, False)
        self.x0, self.x1, self.y, self.rgb = x0, x1, y, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0, self.y - 20, self.x1, self.y + 20)

    def draw(self, c, res, t):
        c.drawLine(self.x0, self.y, self.x1, self.y, paint(self.rgb, 0.8, stroke=6))


class _Dash(Item):
    """A dashed vertical marker that draws down (where the 48-month loan ends)."""
    z = 55

    def __init__(self, x, y0, y1, t_in):
        super().__init__(t_in, None, None, False)
        self.x, self.y0, self.y1 = x, y0, y1

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 40, self.y0, self.x + 40, self.y1)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.4))
        if u <= 0:
            return
        p = paint(ICE, 0.85, stroke=10)
        p.setPathEffect(skia.DashPathEffect.Make([40, 30], 0))
        c.drawLine(self.x, self.y0, self.x, self.y0 + (self.y1 - self.y0) * u, p)
