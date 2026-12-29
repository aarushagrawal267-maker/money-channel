

# ====================================================================== stage-4 items (chapter VI, the finale)

class RankFlags(Item):
    """A string of n paper PENNANTS (triangular flags) hanging from a line drawn from x to x + w at y (a picture of an
    order: the flags carry only their numbers), laid out pale; the LAST flag turns coral at lit_t with a small swing.
    RankFlags(x, y, w, n, t_in, lit_t, labels, size=90)"""
    z = 30

    def __init__(self, x, y, w, n, t_in, lit_t, labels, size=90.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.n, self.lit_t, self.labels, self.size = x, y, w, n, lit_t, list(labels), size

    def _geo(self, i):
        pitch = self.w / self.n
        fw = pitch * 0.72
        cx = self.x + pitch * (i + 0.5)
        return cx, fw, fw * 1.15

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 300, self.w + 400, self.w / self.n * 1.6 + 600)

    def cues(self):
        return [("pop", self.lit_t, 0.35, {})] if self.sfx else []

    def texts_for_check(self, res, t=None):
        out = []
        for i, s_ in enumerate(self.labels):
            cx, fw, fh = self._geo(i)
            out.append((s_, self.size, "fig", (cx, self.y + fh * 0.42)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        sag = 26.0
        p = skia.Path(); p.moveTo(self.x - 60, self.y - 10); p.quadTo(self.x + self.w / 2, self.y + sag, self.x + self.w + 60, self.y - 10)
        c.drawPath(p, paint((120, 108, 90), 0.85 * a, stroke=6))
        for i, s_ in enumerate(self.labels):
            cx, fw, fh = self._geo(i)
            last = i == self.n - 1
            v = ramp(t, self.lit_t, 0.3) if last else 0.0
            sw = math.sin(max(0.0, t - self.lit_t) * 9.0) * math.exp(-max(0.0, t - self.lit_t) * 3.0) * 7.0 if last and t > self.lit_t else 0.0
            c.save(); c.translate(cx, self.y + sag * (1 - ((cx - self.x - self.w / 2) / (self.w / 2)) ** 2) * 0.8); c.rotate(sw)
            fp = skia.Path(); fp.moveTo(-fw / 2, 0); fp.lineTo(fw / 2, 0); fp.lineTo(0, fh); fp.close()
            c.drawPath(fp.makeOffset(12, 16) if hasattr(fp, "makeOffset") else fp, paint((40, 28, 16), 0.24 * a, blur=10))
            c.drawPath(fp, paint(_mix(PAPER, ACCENT, v), a))
            c.drawPath(fp, paint(_mix((176, 164, 142), ACCENT_DEEP, v), 0.8 * a, stroke=4))
            draw_text(c, res, s_, 0, fh * 0.42, self.size, "fig", _mix((176, 166, 148), (255, 248, 240), v), a, 0.0, "center")
            c.restore()


class GrowthSlider(Item):
    """A printed card with a SCALE (axis values, e.g. 0..4 %) and a slot along it (paper engineering): a printed marker
    for an earlier value (`mark`, pale until mark_t, then ink) and a paper SLIDER whose pull-tab sticks out at the card's
    right end; at slide_t it slides left along the slot until it covers lo..hi (turning coral as it lands).
    (x, y) = centre. .x_of(v) = the scale's x for value v. GrowthSlider(x, y, w, h, t_in, axis, mark, mark_t, lo, hi,
    slide_t, size=76)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, axis, mark, mark_t, lo, hi, slide_t, size=76.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.axis = x, y, w, h, list(axis)
        self.mark, self.mark_t, self.lo, self.hi, self.slide_t, self.size = mark, mark_t, lo, hi, slide_t, size

    def x_of(self, v):
        x0, x1 = self.x - self.w / 2 + 120, self.x + self.w / 2 - 160
        return x0 + (x1 - x0) * (v - self.axis[0]) / (self.axis[-1] - self.axis[0])

    def slot_y(self):
        return self.y + self.h * 0.06

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2.2, self.h * 2)

    def cues(self):
        return [("slide", self.slide_t, 0.4, {})] if self.sfx else []

    def texts_for_check(self, res, t=None):
        return [(f"{v}%", self.size, "cond", (self.x_of(v), self.slot_y() + 150 + self.size * 0.35)) for v in self.axis]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        draw_card(c, R, a)
        sy = self.slot_y()
        x0, x1 = self.x_of(self.axis[0]), self.x_of(self.axis[-1])
        S = skia.Rect.MakeLTRB(x0 - 40, sy - 32, R.right() + 1, sy + 32)                   # the slot, cut through the card
        c.drawRect(S, paint((96, 84, 66), 0.55 * a))
        c.drawRect(S.makeOffset(0, 6), paint((40, 28, 16), 0.25 * a, blur=6))
        for v in self.axis:                                                               # the printed scale under it
            xx = self.x_of(v)
            c.drawLine(xx, sy + 50, xx, sy + 96, paint(INK, 0.8 * a, stroke=5))
            draw_text(c, res, f"{v}%", xx, sy + 150 + self.size * 0.35, self.size, "cond", INK, a, 0.02, "center")
        for k in range(len(self.axis) - 1):
            for j in range(1, 4):
                xx = self.x_of(self.axis[k] + j / 4 * (self.axis[k + 1] - self.axis[k]))
                c.drawLine(xx, sy + 50, xx, sy + 72, paint(INK, 0.45 * a, stroke=3))
        c.drawLine(x0, sy + 50, x1, sy + 50, paint(INK, 0.7 * a, stroke=4))
        vm = ramp(t, self.mark_t, 0.3)                                                    # the earlier value: a printed mark
        xm = self.x_of(self.mark)
        mp = skia.Path(); mp.moveTo(xm, sy - 50); mp.lineTo(xm - 34, sy - 110); mp.lineTo(xm + 34, sy - 110); mp.close()
        c.drawPath(mp, paint(_mix(GHOST, INK, vm), a))
        dp = paint(_mix(GHOST, INK, vm), 0.8 * a, stroke=5); dp.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
        c.drawLine(xm, sy - 50, xm, sy + 100, dp)
        u = ease_in_out(ramp(t, self.slide_t, 0.8))                                        # the slider
        wl = self.x_of(self.hi) - self.x_of(self.lo)
        rest_l = R.right() - wl * 0.55
        left = rest_l + (self.x_of(self.lo) - rest_l) * u
        v = ramp(t, self.slide_t + 0.6, 0.3)
        T = skia.Rect.MakeXYWH(left, sy - 46, wl, 92)
        tab = skia.Rect.MakeXYWH(left + wl - 10, sy - 30, 150, 60)                          # its pull-tab
        c.drawRect(T.makeOffset(10, 14), paint((40, 28, 16), 0.28 * a, blur=10))
        c.drawRect(tab, paint(_mix(PAPER_SH, ACCENT, v), a)); c.drawRect(tab, paint((150, 136, 112), 0.7 * a, stroke=3))
        c.drawRect(T, paint(_mix(PAPER, ACCENT, v), a))
        c.drawRect(T, paint(_mix((150, 136, 112), ACCENT_DEEP, v), 0.85 * a, stroke=4))


class AreaSquares(Item):
    """Two paper SQUARES on ONE scale (area = value): the big one (side `side`, its bottom-left corner at (x, y_base))
    laid out as a pale dashed outline and printed in (cream card) at big_t; the small one (side side * k) a coral square
    dropped onto the big one's bottom-left corner at small_t (a dashed outline before). AreaSquares(x, y_base, side, k,
    t_in, big_t, small_t); .big() / .small() = their rects."""
    z = 30

    def __init__(self, x, y_base, side, k, t_in, big_t, small_t, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.yb, self.side, self.k, self.big_t, self.small_t = x, y_base, side, k, big_t, small_t

    def big(self):
        return skia.Rect.MakeLTRB(self.x, self.yb - self.side, self.x + self.side, self.yb)

    def small(self):
        s = self.side * self.k
        return skia.Rect.MakeLTRB(self.x, self.yb - s, self.x + s, self.yb)

    def bounds(self, res):
        return self.big().makeOutset(400, 400)

    def cues(self):
        return [("pop", self.big_t, 0.3, {}), ("drop", self.small_t, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for R, tt, fill in ((self.big(), self.big_t, False), (self.small(), self.small_t, True)):
            u = ramp(t, tt, 0.35)
            if u <= 0:
                dp = paint((190, 176, 150) if not fill else (214, 140, 120), 0.9 * a, stroke=5)
                dp.setPathEffect(skia.DashPathEffect.Make([18, 12], 0))
                c.drawRect(R.makeInset(3, 3), dp)
                continue
            dy = -90 * (1 - ease_out_back(u, 1.5)) if (fill and u < 1) else 0.0
            R2 = R.makeOffset(0, dy)
            if fill:
                c.drawRect(R2.makeOffset(12, 16 + 18 * (1 - u)), paint((60, 24, 12), 0.30 * a, blur=10))
                c.drawRect(R2, paint(ACCENT, a * u))
                c.drawRect(R2, paint(ACCENT_DEEP, 0.85 * a * u, stroke=5))
            else:
                draw_card(c, R2, a * u)


class Stairs(Item):
    """A paper STAIRCASE in elevation (cut card standing on a base line, like 5F's bars): one step per event, each step
    `unit` x log2(factor) higher than the last (a step = the count doubling; x4 = two units), built at times[i] (it rises
    from the base over 0.3 s; a dashed outline before). Labels (years) printed under each step on the base line; the top
    step turns coral at top_t. (x, y_base) = the base line's left end. .top_xy() = the top step's top right corner.
    Stairs(x, y_base, step_w, unit, steps=[(label, factor)], times, t_in, top_t, size=66)"""
    z = 30

    def __init__(self, x, y_base, step_w, unit, steps, times, t_in, top_t, size=66.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.yb, self.sw, self.unit, self.steps, self.times = x, y_base, step_w, unit, list(steps), list(times)
        self.top_t, self.size = top_t, size
        self.h = []
        cum = 0.0
        for (_l, f) in self.steps:
            cum += math.log2(f)
            self.h.append(cum * unit)

    def rect(self, i):
        return skia.Rect.MakeLTRB(self.x + i * self.sw, self.yb - self.h[i], self.x + (i + 1) * self.sw, self.yb)

    def top_xy(self):
        R = self.rect(len(self.steps) - 1)
        return R.right(), R.top()

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 300, self.yb - self.h[-1] - 400, self.x + self.sw * len(self.steps) + 300, self.yb + 300)

    def cues(self):
        return [("tick", tt, 0.25, {}) for tt in self.times] if self.sfx else []

    def texts_for_check(self, res, t=None):
        return [(l_, self.size, "mono", (self.x + (i + 0.5) * self.sw, self.yb + 70 + self.size * 0.35))
                for i, (l_, f) in enumerate(self.steps)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        n = len(self.steps)
        c.drawLine(self.x - 260, self.yb, self.x + n * self.sw + 40, self.yb, paint(INK, 0.7 * a, stroke=5))
        vt = ramp(t, self.top_t, 0.3)
        for i, (l_, f) in enumerate(self.steps):
            R = self.rect(i)
            u = ease_out_cubic(ramp(t, self.times[i], 0.3))
            if u <= 0:
                dp = paint((190, 176, 150), 0.85 * a, stroke=4); dp.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
                c.drawRect(R.makeInset(4, 2), dp)
            else:
                R2 = skia.Rect.MakeLTRB(R.left(), R.bottom() - R.height() * u, R.right(), R.bottom())
                top = i == n - 1
                c.drawRect(R2.makeOffset(12, 10), paint((40, 28, 16), 0.24 * a, blur=10))
                if top and vt > 0:
                    c.drawRect(R2, paint(_mix(PAPER, ACCENT, vt), a))
                else:
                    pp = skia.Paint(); pp.setAlphaf(a)
                    _tile(c, paper_tex(), R2, 900.0, pp, off=(R2.left(), R2.top()))
                c.drawRect(R2, paint(_mix((150, 136, 112), ACCENT_DEEP, vt if top else 0.0), 0.85 * a, stroke=4))
                c.drawLine(R2.left() + 6, R2.top() + 8, R2.right() - 6, R2.top() + 8, paint((255, 252, 244), 0.6 * a, stroke=4))
            lit = ramp(t, self.times[i], 0.3)
            draw_text(c, res, l_, R.centerX(), self.yb + 70 + self.size * 0.35, self.size, "mono",
                      _mix((190, 182, 166), INK, lit), a, 0.0, "center")


class LessonCard(Item):
    """A lesson card PULLED OUT from under a flap: hidden at (fx, fy) until slide_t, it slides out to its place (x, y)
    over 0.55 s (a dashed outline marks the place from t_in), lies pale, and lights at lit_t (a coral edge, its numbered
    roundel coral, the title ink). title = one or two lines (`size`), subs = notes (`sub_size`) at the card's bottom.
    (x, y) = centre. LessonCard(x, y, w, h, t_in, fx, fy, slide_t, lit_t, num, title, subs=(), size=96, sub_size=76)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, fx, fy, slide_t, lit_t, num, title, subs=(), size=96.0, sub_size=76.0,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.fx, self.fy = x, y, w, h, fx, fy
        self.slide_t, self.lit_t, self.num = slide_t, lit_t, num
        self.title = [s_ for s_ in title if s_]
        self.subs, self.size, self.ss = list(subs), size, sub_size

    def landed(self):
        return self.slide_t + 0.55

    def bounds(self, res):
        x0, x1 = min(self.x, self.fx) - self.w, max(self.x, self.fx) + self.w
        y0, y1 = min(self.y, self.fy) - self.h, max(self.y, self.fy) + self.h
        return skia.Rect.MakeLTRB(x0, y0, x1, y1)

    def cues(self):
        return [("slide", self.slide_t, 0.3, {}), ("pop", self.lit_t, 0.3, {})] if self.sfx else []

    def _rows(self):
        """the title from (-w/2 + 220, -h/2 + 130), one line every 1.1 x size; the subs from 100 below its last line,
        every 1.05 x sub_size; the roundel sits at (-w/2 + 110, -h/2 + 110)"""
        L = -self.w / 2 + 220
        out = []
        yb = -self.h / 2 + 130
        for k, s_ in enumerate(self.title):
            out.append((s_, self.size, "cond", L, yb + k * self.size * 1.1))
        y2 = yb + (len(self.title) - 1) * self.size * 1.1 + 100
        for k, s_ in enumerate(self.subs):
            out.append((s_, self.ss, "cond", L, y2 + k * self.ss * 1.05))
        return out

    def texts_for_check(self, res, t=None):
        if t is not None and t < self.landed():
            return []
        return [(s_, sz, f, (self.x + L + kit.text_width(res, s_, sz, f, 0.04) / 2, self.y + yb))
                for (s_, sz, f, L, yb) in self._rows()] + [(self.num, 110, "sten", (self.x - self.w / 2 + 110, self.y - self.h / 2 + 148))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R0 = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        u = ease_in_out(ramp(t, self.slide_t, 0.55))
        if u < 1:                                                     # where the card will lie: a printed dashed outline
            dp = paint((168, 152, 126), a, stroke=7); dp.setPathEffect(skia.DashPathEffect.Make([24, 14], 0))
            c.drawRect(R0.makeInset(4, 4), dp)
        if u <= 0:
            return
        cx = self.fx + (self.x - self.fx) * u
        cy = self.fy + (self.y - self.fy) * u
        sc = 0.55 + 0.45 * u
        v = ramp(t, self.lit_t, 0.3)
        c.save(); c.translate(cx, cy); c.scale(sc, sc)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(16, 22 + 30 * (1 - u)), paint((40, 28, 16), 0.28 * a, blur=16))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((150, 136, 112), 0.6 * a, stroke=4))
        if v > 0:
            c.drawRect(skia.Rect.MakeXYWH(R.left(), R.top(), 30, R.height()), paint(ACCENT, a * v))
        if u > 0.9:
            k = (u - 0.9) / 0.1
            rx, ry = -self.w / 2 + 110, -self.h / 2 + 110
            c.drawCircle(rx, ry, 70, paint(_mix((214, 206, 190), ACCENT, v), a * k))
            draw_text(c, res, self.num, rx, ry + 38, 110, "sten", _mix((160, 150, 134), (255, 248, 240), v), a * k, 0.0, "center")
            for (s_, sz, f, L, yb) in self._rows():
                is_title = sz == self.size
                col = _mix(DIMTXT, INK, v) if is_title else _mix(DIMTXT, MUTE, v)
                draw_text(c, res, s_, L, yb, sz, f, col, a * k, 0.04, "left")
        c.restore()


class CardField(Item):
    """SURVIVORSHIP as a picture (an illustration, not a count): cols x rows small blank cards laid out cream; from dark_t
    they turn face down (a dark back) one by one in a scattered order over dur, all but card `keep`, which stays cream and
    lights at lit_t (a coral edge and a coral roundel). (x, y) = top-left. CardField(x, y, cols, rows, cw, ch, gap, t_in,
    dark_t, keep, lit_t, dur=1.4)"""
    z = 30

    def __init__(self, x, y, cols, rows, cw, ch, gap, t_in, dark_t, keep, lit_t, dur=1.4, seed=35, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.rows, self.cw, self.ch, self.gap = x, y, cols, rows, cw, ch, gap
        self.dark_t, self.keep, self.lit_t, self.dur = dark_t, keep, lit_t, dur
        n = cols * rows
        order = list(range(n))
        import random as _r
        _r.Random(seed).shuffle(order)
        order.remove(keep)
        self.when = {i: dark_t + dur * k / max(1, len(order) - 1) for k, i in enumerate(order)}

    def cell(self, i):
        c_, r_ = i % self.cols, i // self.cols
        return skia.Rect.MakeXYWH(self.x + c_ * (self.cw + self.gap), self.y + r_ * (self.ch + self.gap), self.cw, self.ch)

    def rect(self):
        return skia.Rect.MakeXYWH(self.x, self.y, self.cols * (self.cw + self.gap) - self.gap, self.rows * (self.ch + self.gap) - self.gap)

    def bounds(self, res):
        return self.rect().makeOutset(300, 300)

    def cues(self):
        return [("ticks", self.dark_t, 0.25, {"dur": self.dur}), ("pop", self.lit_t, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        vk = ramp(t, self.lit_t, 0.3)
        for i in range(self.cols * self.rows):
            R = self.cell(i)
            d = ramp(t, self.when[i], 0.25) if i in self.when else 0.0
            k = abs(math.cos(d * math.pi))                              # it turns over: narrows, then widens dark
            R2 = skia.Rect.MakeXYWH(R.centerX() - R.width() / 2 * max(0.05, k), R.top(), R.width() * max(0.05, k), R.height())
            c.drawRect(R2.makeOffset(8, 11), paint((40, 28, 16), 0.24 * a, blur=8))
            if d < 0.5:
                pp = skia.Paint(); pp.setAlphaf(a)
                _tile(c, paper_tex(), R2, 900.0, pp, off=(R2.left(), R2.top()))
                c.drawRect(R2, paint(_mix((176, 164, 142), ACCENT_DEEP, vk if i == self.keep else 0.0), 0.8 * a, stroke=4))
                for j in range(3):                                      # a few printed grey rows: a little business card
                    yy = R2.top() + R2.height() * (0.38 + 0.18 * j)
                    c.drawLine(R2.left() + R2.width() * 0.2, yy, R2.left() + R2.width() * (0.8 - 0.15 * j), yy,
                               paint((196, 186, 166), 0.8 * a, stroke=max(2.0, R2.height() * 0.05)))
                if i == self.keep and vk > 0:
                    c.drawRect(skia.Rect.MakeXYWH(R2.left(), R2.top(), R2.width() * 0.12, R2.height()), paint(ACCENT, a * vk))
            else:
                c.drawRect(R2, paint((92, 96, 102), a))
                c.drawRect(R2, paint((60, 62, 68), 0.8 * a, stroke=4))


class PaperGlobe(Item):
    """A cut-paper GLOBE (an illustration: a disc with printed meridians and parallels, no map), laid out pale and lit
    at lit_t (ink lines, a coral rim). PaperGlobe(x, y, r, t_in, lit_t)"""
    z = 30

    def __init__(self, x, y, r, t_in, lit_t, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.lit_t = x, y, r, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 2, self.y - self.r * 2, self.r * 4, self.r * 4)

    def cues(self):
        return [("pop", self.lit_t, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.35)
        r = self.r
        c.drawCircle(self.x + 14, self.y + 20, r, paint((40, 28, 16), 0.26 * a, blur=14))
        c.save()
        clip = skia.Path(); clip.addCircle(self.x, self.y, r)
        c.clipPath(clip, doAntiAlias=True)
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), skia.Rect.MakeXYWH(self.x - r, self.y - r, 2 * r, 2 * r), 900.0, pp, off=(self.x - r, self.y - r))
        ln = paint(_mix(GHOST, (120, 108, 90), v), 0.9 * a, stroke=4)
        for k in (-0.66, -0.33, 0.0, 0.33, 0.66):                            # parallels
            yy = self.y + r * k
            hw = r * math.sqrt(1 - k * k)
            c.drawLine(self.x - hw, yy, self.x + hw, yy, ln)
        for k in (0.25, 0.6, 0.9):                                            # meridians
            c.drawOval(skia.Rect.MakeXYWH(self.x - r * k, self.y - r, 2 * r * k, 2 * r), ln)
        c.drawLine(self.x, self.y - r, self.x, self.y + r, ln)
        c.restore()
        c.drawCircle(self.x, self.y, r, paint(_mix((176, 164, 142), ACCENT, v), a, stroke=6 + 6 * v))


class PastCard(Item):
    """A small card printed with a thumbnail of the fold-out (six rows of tiny grey stations, the last one coral): what
    has already been printed. A header line above the rows. (x, y) = centre. PastCard(x, y, w, h, t_in, head, size=76)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, head, size=76.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.head, self.size = x, y, w, h, head, size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def texts_for_check(self, res, t=None):
        L = self.x - self.w / 2 + 70
        return [(self.head, self.size, "cond", (L + kit.text_width(res, self.head, self.size, "cond", 0.05) / 2,
                                                self.y - self.h / 2 + 120))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        draw_card(c, R, a)
        L = R.left() + 70
        draw_text(c, res, self.head, L, R.top() + 120, self.size, "cond", INK, a, 0.05, "left")
        top, bot = R.top() + 190, R.bottom() - 70
        rh = (bot - top) / 6
        cw = (R.width() - 140) / 6
        for r in range(6):
            for k in range(6):
                X = L + k * cw
                B = skia.Rect.MakeXYWH(X + 6, top + r * rh + rh * 0.18, cw - 12, rh * 0.64)
                last = r == 5 and k == 5
                c.drawRect(B, paint(ACCENT if last else (200, 190, 170), 0.9 * a))


class Halo(Item):
    """Finale: a soft coral glow round a world rect (seen from far away: a few screen px of light), rising over dur from
    t_in, held, settling to `rest` from t_down; fill = a soft wash over the rect. (x, y) = centre, w x h, width = the
    glow's reach (world px). (L033 / L034's.) Halo(x, y, w, h, t_in, width=500, dur=0.6, t_down=None, rest=0.45,
    strength=0.6, fill=0)"""
    z = 70

    def __init__(self, x, y, w, h, t_in, width=500.0, dur=0.6, t_down=None, rest=0.45, strength=0.6, t_out=None, z=None,
                 sfx=False, rgb=ACCENT_LT, fill=0.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.width, self.dur = x, y, w, h, width, dur
        self.t_down, self.rest, self.strength, self.rgb, self.fill = t_down, rest, strength, rgb, fill

    def bounds(self, res):
        m = self.width * 3
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - m, self.y - self.h / 2 - m, self.w + 2 * m, self.h + 2 * m)

    def level(self, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        if self.t_down is not None:
            u = u * (1 - (1 - self.rest) * ease_in_out(ramp(t, self.t_down, 1.2)))
        return u * self.fade(t)

    def draw(self, c, res, t):
        u = self.level(t)
        if u <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        if self.fill > 0:
            c.drawRoundRect(R, self.width * 0.3, self.width * 0.3, paint(self.rgb, self.fill * self.strength * u, blur=self.width * 0.4))
        c.drawRoundRect(R, self.width * 0.5, self.width * 0.5,
                        paint(self.rgb, 0.55 * self.strength * u, stroke=self.width * 0.9, blur=self.width * 0.6))
        c.drawRoundRect(R, self.width * 0.3, self.width * 0.3, paint(self.rgb, 0.9 * self.strength * u, stroke=self.width * 0.22))
