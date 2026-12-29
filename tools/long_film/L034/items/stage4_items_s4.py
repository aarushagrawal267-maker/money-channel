

# ======================================================================== stage-4 items (chapter VI and the finale)
class CalendarLeaf(Item):
    """A desk-calendar leaf lying on the tray (6B): a paper card with a dark binding strip and two steel rings at its top,
    the month and year printed in the strip, the day as a big printed figure; laid out pale ("?" day) from t_in, the day
    printed and an orange edge lit at lit_t. (x, y) = centre. CalendarLeaf(x, y, w, h, t_in, lit_t, day, month)"""
    z = 29

    def __init__(self, x, y, w, h, t_in, lit_t, day, month, rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.day, self.month, self.rot = x, y, w, h, lit_t, day, month, rot
        self.band = h * 0.20

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - m, self.y - m, 2 * m, 2 * m)

    def cues(self):
        return [("leaf", self.lit_t, 0.3, {})] if self.sfx else []

    def _sizes(self, res):
        ms = min(self.band * 0.50, kit.fit(res, self.month, self.w * 0.80, "cond", 0.08))
        ds = min(self.h * 0.50, kit.fit(res, self.day, self.w * 0.78, "fig", 0.0))
        return ms, ds

    def texts_for_check(self, res, t=None):
        ms, ds = self._sizes(res)
        top = self.y - self.h / 2
        out = [(self.month, ms, "cond", (self.x, top + self.band * 0.5 + ms * 0.34 + 10))]
        if t is None or t >= self.lit_t:
            out.append((self.day, ds, "fig", (self.x, top + self.band + (self.h - self.band) * 0.5 + ds * 0.33)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3)
        ms, ds = self._sizes(res)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(18, 26), paint((10, 14, 14), 0.32 * a, blur=16))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 800.0, pp, off=(R.left(), R.top()))
        for k in range(1, 4):                                         # the leaves under it (a pad), a few px offset
            c.drawLine(R.left() + 8, R.bottom() + 6 * k, R.right() + 4 * k, R.bottom() + 6 * k, paint((214, 206, 190), 0.7 * a, stroke=4))
        B = skia.Rect.MakeXYWH(R.left(), R.top(), self.w, self.band)
        c.drawRect(B, paint(_mix((64, 70, 78), (120, 58, 18), v), a))
        for fx in (0.28, 0.72):                                       # two steel rings through the strip
            cx_ = R.left() + self.w * fx
            c.drawCircle(cx_, R.top() + 4, 30, paint((24, 26, 28), 0.6 * a))
            c.drawRoundRect(skia.Rect.MakeXYWH(cx_ - 18, R.top() - 46, 36, 84), 18, 18, paint(STEEL_LO, a, stroke=12))
        draw_text(c, res, self.month, 0, R.top() + self.band * 0.5 + ms * 0.34 + 10, ms, "cond", (246, 242, 232), a, 0.08, "center")
        yb = R.top() + self.band + (self.h - self.band) * 0.5 + ds * 0.33
        if v > 0:
            draw_text(c, res, self.day, 0, yb, ds, "fig", INK, a * v, 0.0, "center")
        if v < 1:
            draw_text(c, res, "?" * len(self.day), 0, yb, ds, "fig", (206, 200, 188), a * (1 - v), 0.0, "center")
        c.drawRect(R, paint(_mix((150, 140, 120), ACCENT, v), a, stroke=4 + 8 * v))
        c.restore()


class GuardRail(Item):
    """A steel guard rail lying along the tray (6C): a polished tube from x0 to x1 at y on round bolted posts (seen from
    above), its shadow on the steel; at lit_t an orange painted stripe runs along it (left -> right over dur) and its posts
    light. GuardRail(x0, x1, y, t_in, lit_t, posts=3, w=36)"""
    z = 27

    def __init__(self, x0, x1, y, t_in, lit_t, posts=3, w=36.0, dur=0.6, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.lit_t, self.posts, self.w, self.dur = x0, x1, y, lit_t, posts, w, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 200, self.x1 + 200, self.y + 200)

    def cues(self):
        return [("rail", self.lit_t, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ease_out_cubic(ramp(t, self.lit_t, self.dur))
        w, y = self.w, self.y
        R = skia.Rect.MakeLTRB(self.x0, y - w / 2, self.x1, y + w / 2)
        c.drawRoundRect(R.makeOffset(26, 34), w / 2, w / 2, paint((10, 14, 14), 0.30 * a, blur=12))
        xs = [self.x0 + (self.x1 - self.x0) * k / (self.posts - 1) for k in range(self.posts)]
        for px in xs:                                                 # the posts: round flanges with four bolts
            c.drawCircle(px + 18, y + 24, w * 1.5, paint((10, 14, 14), 0.25 * a, blur=10))
            c.drawCircle(px, y, w * 1.45, _vgrad(0, y - w * 1.45, 0, y + w * 1.45, [STEEL_HI, STEEL, STEEL_LO], [0, 0.45, 1], a))
            c.drawCircle(px, y, w * 1.45, paint(_mix(STEEL_LO, ACCENT, v), a, stroke=5 + 3 * v))
            for k in range(4):
                ang = math.pi / 4 + k * math.pi / 2
                c.drawCircle(px + math.cos(ang) * w * 1.0, y + math.sin(ang) * w * 1.0, 6, paint((80, 84, 88), a))
        c.drawRoundRect(R, w / 2, w / 2, _vgrad(0, R.top(), 0, R.bottom(), [STEEL_LO, STEEL_HI, STEEL, STEEL_LO],
                                                 [0, 0.3, 0.6, 1], a))
        c.drawRoundRect(R, w / 2, w / 2, paint((90, 96, 100), 0.6 * a, stroke=3))
        if v > 0:
            Rp = skia.Rect.MakeLTRB(self.x0, y - w * 0.30, self.x0 + (self.x1 - self.x0) * v, y + w * 0.30)
            c.drawRoundRect(Rp.makeOutset(10, 10), w / 2, w / 2, paint(ACCENT, 0.25 * a, blur=14))
            c.drawRoundRect(Rp, w * 0.3, w * 0.3, paint(ACCENT, 0.95 * a))


class SafetyNet(Item):
    """A cord safety net hung between four steel posts, seen from straight above (6D): the mesh sags toward its centre
    (drawn pinched, its middle darker); `drop` = (t, title, sub): a paper slip falls into the middle at t (from above:
    big with a far shadow, then landing; the net dips under it). (x, y) = centre. SafetyNet(x, y, w, h, t_in, drop=None)"""
    z = 28

    def __init__(self, x, y, w, h, t_in, drop=None, cell=110.0, sag=0.16, slip=(980.0, 300.0), t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.drop, self.cell, self.sag, self.slip = x, y, w, h, drop, cell, sag, slip

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("net", self.drop[0] + 0.40, 0.3, {})] if (self.sfx and self.drop) else []

    def _sizes(self, res):
        sw, sh = self.slip
        ts = min(sh * 0.34, kit.fit(res, self.drop[1], sw * 0.80, "cond", 0.05))
        ss = min(sh * 0.24, kit.fit(res, self.drop[2], sw * 0.86, "cond", 0.05))
        return ts, ss

    def texts_for_check(self, res, t=None):
        if not self.drop or (t is not None and t < self.drop[0] + 0.45):
            return []
        ts, ss = self._sizes(res)
        sh = self.slip[1]
        return [(self.drop[1], ts, "cond", (self.x, self.y - sh * 0.08)), (self.drop[2], ss, "cond", (self.x, self.y + sh * 0.30))]

    def _pt(self, u, v, dip):
        """mesh point (u, v in -1..1) -> world, pinched toward the centre by the sag (deeper = smaller from above)"""
        r2 = min(1.0, (u * u + v * v) / 2.0)
        k = 1.0 - (self.sag + dip) * (1.0 - r2) * (1.0 - 0.35 * max(abs(u), abs(v)))
        return self.x + u * self.w / 2 * k, self.y + v * self.h / 2 * k

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        dip = 0.0
        if self.drop:
            td = self.drop[0]
            u = ramp(t, td + 0.40, 0.7)
            dip = 0.10 * math.sin(math.pi * min(1.0, u * 1.0)) * (1 - u) * 2.2 if u > 0 else 0.0
        W2, H2 = self.w / 2, self.h / 2
        c.drawOval(skia.Rect.MakeXYWH(self.x - W2 * 0.75, self.y - H2 * 0.7, W2 * 1.5, H2 * 1.4), paint((10, 14, 14), 0.20 * a, blur=60))
        nu, nv = max(4, int(self.w / self.cell)), max(4, int(self.h / self.cell))
        cord = paint((226, 214, 186), 0.95 * a, stroke=7)
        cord_sh = paint((10, 14, 14), 0.22 * a, stroke=7, blur=4)
        for pass_ in (0, 1):
            for i in range(nu + 1):
                p = skia.Path()
                for j in range(0, 41):
                    uu, vv = -1 + 2 * i / nu, -1 + 2 * j / 40
                    px, py = self._pt(uu, vv, dip)
                    if pass_ == 0:
                        px, py = px + 18, py + 26
                    (p.moveTo if j == 0 else p.lineTo)(px, py)
                c.drawPath(p, cord_sh if pass_ == 0 else cord)
            for j in range(nv + 1):
                p = skia.Path()
                for i in range(0, 41):
                    uu, vv = -1 + 2 * i / 40, -1 + 2 * j / nv
                    px, py = self._pt(uu, vv, dip)
                    if pass_ == 0:
                        px, py = px + 18, py + 26
                    (p.moveTo if i == 0 else p.lineTo)(px, py)
                c.drawPath(p, cord_sh if pass_ == 0 else cord)
        rope = paint((196, 176, 132), a, stroke=16)                   # the border rope and the four posts
        p = skia.Path()
        for k, (uu, vv) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))):
            (p.moveTo if k == 0 else p.lineTo)(*self._pt(uu, vv, dip))
        c.drawPath(p, rope)
        for (uu, vv) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            px, py = self._pt(uu, vv, dip)
            c.drawCircle(px + 20, py + 26, 48, paint((10, 14, 14), 0.3 * a, blur=10))
            c.drawCircle(px, py, 46, _vgrad(0, py - 46, 0, py + 46, [STEEL_HI, STEEL, STEEL_LO], [0, 0.45, 1], a))
            c.drawCircle(px, py, 46, paint(STEEL_LO, a, stroke=5))
        if not self.drop:
            return
        td, title, sub = self.drop
        u = ramp(t, td, 0.45)
        if u <= 0:
            return
        e = u * u                                                     # falling: accelerating, from above (bigger)
        k = 1.35 - 0.35 * e - 0.04 * (dip / 0.1 if dip > 0 else 0)
        sw, sh = self.slip
        sx_, sy_ = self.x, self.y - 160 * (1 - e)
        c.save(); c.translate(sx_, sy_); c.rotate(-4 + 3 * e); c.scale(k, k)
        R = skia.Rect.MakeXYWH(-sw / 2, -sh / 2, sw, sh)
        off = 30 + 150 * (1 - e)
        c.drawRect(R.makeOffset(off * 0.7, off), paint((10, 14, 14), (0.18 + 0.14 * e) * a, blur=12 + 30 * (1 - e)))
        c.drawRect(R, paint(PAPER, a * min(1.0, u * 3)))
        c.drawRect(skia.Rect.MakeXYWH(-sw / 2, -sh / 2, 30, sh), paint(ACCENT, a * min(1.0, u * 3)))
        c.drawRect(R.makeInset(14, 14), paint((150, 130, 110), 0.6 * a, stroke=4))
        ts, ss = self._sizes(res)
        draw_text(c, res, title, 0, -sh * 0.08, ts, "cond", INK, a * min(1.0, u * 3), 0.05, "center")
        draw_text(c, res, sub, 0, sh * 0.30, ss, "cond", MUTE, a * min(1.0, u * 3), 0.05, "center")
        c.restore()


class PathsCard(Item):
    """A small price card (6F's lesson 5, an ILLUSTRATION: no company, no data): the past drawn as one solid line up to a
    dashed TODAY mark (from t_past), then `n` pale dashed paths fanning out into the future (from t_fut), each ending in a
    small '?'. (x, y) = centre. PathsCard(x, y, w, h, t_in, t_past, t_fut, now='TODAY')"""
    z = 29

    def __init__(self, x, y, w, h, t_in, t_past, t_fut, now="TODAY", dur=0.7, t_out=None, z=None, sfx=True, size=72):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_past, self.t_fut, self.now, self.dur, self.size = x, y, w, h, t_past, t_fut, now, dur, size
        self.P = skia.Rect.MakeXYWH(x - w / 2 + 80, y - h / 2 + 110, w - 160, h - 210)
        past = [(0.0, 0.62), (0.06, 0.55), (0.12, 0.60), (0.18, 0.44), (0.24, 0.50), (0.30, 0.36), (0.36, 0.42),
                (0.42, 0.30), (0.48, 0.34), (0.54, 0.24)]
        self.past = past
        self.split = 0.54
        self.futs = [[(0.54, 0.24), (0.66, 0.14), (0.80, 0.10), (0.96, 0.04)],
                     [(0.54, 0.24), (0.68, 0.30), (0.82, 0.26), (0.96, 0.34)],
                     [(0.54, 0.24), (0.66, 0.44), (0.80, 0.58), (0.96, 0.72)]]

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pencil", self.t_past, 0.3, {})] if self.sfx else []

    def xy(self, p):
        return self.P.left() + p[0] * self.P.width(), self.P.top() + p[1] * self.P.height()

    def texts_for_check(self, res, t=None):
        w_ = kit.text_width(res, self.now, self.size, "cond", 0.06)
        x_, _ = self.xy((self.split, 0))
        return [(self.now, self.size, "cond", (x_, self.P.bottom() + self.size * 1.05))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(16, 24), paint((10, 14, 14), 0.30 * a, blur=14))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 800.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((150, 140, 120), 0.5 * a, stroke=4))
        P = self.P
        gp = paint((200, 192, 178), 0.8 * a, stroke=3)
        for k in range(1, 5):
            yy = P.top() + P.height() * k / 5
            c.drawLine(P.left(), yy, P.right(), yy, gp)
        c.drawLine(P.left(), P.bottom(), P.right(), P.bottom(), paint(MUTE, 0.8 * a, stroke=5))
        c.drawLine(P.left(), P.top(), P.left(), P.bottom(), paint(MUTE, 0.8 * a, stroke=5))
        xn, _ = self.xy((self.split, 0))
        dl = paint(ACCENT, 0.9 * a, stroke=6); dl.setPathEffect(skia.DashPathEffect.Make([22, 16], 0))
        c.drawLine(xn, P.top() - 30, xn, P.bottom(), dl)
        draw_text(c, res, self.now, xn, P.bottom() + self.size * 1.05, self.size, "cond", ACCENT_DEEP, a, 0.06, "center")
        u = ramp(t, self.t_past, self.dur)
        if u > 0:
            path = skia.Path(); path.moveTo(*self.xy(self.past[0]))
            for p in self.past[1:]:
                path.lineTo(*self.xy(p))
            c.drawPath(partial_path(path, u), paint(INK, a, stroke=14))
        for k, f in enumerate(self.futs):
            v = ramp(t, self.t_fut + 0.12 * k, 0.6)
            if v <= 0:
                continue
            path = skia.Path(); path.moveTo(*self.xy(f[0]))
            for p in f[1:]:
                path.lineTo(*self.xy(p))
            q = paint((150, 156, 162), a, stroke=10); q.setPathEffect(skia.DashPathEffect.Make([26, 20], 0))
            c.drawPath(partial_path(path, v), q)
            if v > 0.95:
                ex, ey = self.xy(f[-1])
                draw_text(c, res, "?", ex + 34, ey + 26, 76, "sten", ACCENT_DEEP, a * ramp(t, self.t_fut + 0.12 * k + 0.55, 0.2), 0.0, "left")


class Halo(Item):
    """Finale: a soft orange glow round a world rect (seen from far away: a few screen px of light), rising over dur from
    t_in, held, settling to `rest` from t_down. (x, y) = centre, w x h, width = the glow's reach (world px). (From L033.)
    Halo(x, y, w, h, t_in, width=500, dur=0.6, t_down=None, rest=0.45, strength=0.6)"""
    z = 70

    def __init__(self, x, y, w, h, t_in, width=500.0, dur=0.6, t_down=None, rest=0.45, strength=0.6, t_out=None, z=None,
                 sfx=False, rgb=ACCENT_LT):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.width, self.dur = x, y, w, h, width, dur
        self.t_down, self.rest, self.strength, self.rgb = t_down, rest, strength, rgb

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
        c.drawRoundRect(R, self.width * 0.5, self.width * 0.5,
                        paint(self.rgb, 0.55 * self.strength * u, stroke=self.width * 0.9, blur=self.width * 0.6))
        c.drawRoundRect(R, self.width * 0.3, self.width * 0.3, paint(self.rgb, 0.9 * self.strength * u, stroke=self.width * 0.22))


def runner_path_pts(start, end, step=400.0):
    """The courier's route along the runner, as world points: from `start` (x, y) on row 1 along every row and round every
    fold to `end` (x, y) on a later row (odd rows run right, even rows left; the folds at FOLD x). For the finale's glint."""
    (xs, ys), (xe, ye) = start, end
    r0, r1 = int(round(ys / RY)), int(round(ye / RY))
    corners = [(xs, ys)]
    for r in range(r0, r1):
        y = r * RY
        fx = X_RIGHT + FOLD_DX if r % 2 == 0 else X_LEFT - FOLD_DX       # row index r = chapter r + 1
        corners += [(fx, y), (fx, y + RY)]
    corners.append((xe, ye))
    pts = []
    for (x0, y0), (x1, y1) in zip(corners, corners[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
        pts += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(n)]
    pts.append(corners[-1])
    return pts


class Glint(Item):
    """Finale: a soft orange GLINT running the courier's route along the runner (pts, e.g. runner_path_pts) from t_in to
    t_end: a bright head and a fading tail of `tail` world px (screen-blended), leaving a faint sheen that fades after
    t_end + hold. Glint(pts, t_in, t_end, width=900, tail=40000, hold=3.0). (L033's river glint, for a runner.)"""
    z = 72

    def __init__(self, pts, t_in, t_end, width=900.0, tail=40000.0, hold=3.0, t_out=None, z=None, sfx=False, rgb=ACCENT_LT):
        super().__init__(t_in, t_out, z, sfx)
        self.t_end, self.width, self.tail, self.rgb, self.hold = t_end, width, tail, rgb, hold
        self.pts = list(pts)
        self.cum = [0.0]
        for (x0, y0), (x1, y1) in zip(self.pts, self.pts[1:]):
            self.cum.append(self.cum[-1] + math.hypot(x1 - x0, y1 - y0))
        self.total = self.cum[-1]

    def bounds(self, res):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 2000, min(ys) - 2000, max(xs) + 2000, max(ys) + 2000)

    def _sub(self, s0, s1):
        p = skia.Path()
        first = True
        for (x, y), cs in zip(self.pts, self.cum):
            if cs < s0 or cs > s1:
                continue
            (p.moveTo if first else p.lineTo)(x, y)
            first = False
        return p

    def _at(self, s):
        for i in range(1, len(self.cum)):
            if self.cum[i] >= s:
                u = (s - self.cum[i - 1]) / max(1e-6, self.cum[i] - self.cum[i - 1])
                (x0, y0), (x1, y1) = self.pts[i - 1], self.pts[i]
                return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        return self.pts[-1]

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ease_in_out(ramp(t, self.t_in, self.t_end - self.t_in))
        head = u * self.total
        fade_all = 1.0 - ramp(t, self.t_end + self.hold, 1.5)
        if fade_all <= 0:
            return
        c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kScreen))
        nseg = 10
        for k in range(nseg):                                        # the tail, brighter toward the head
            s1 = head - self.tail * k / nseg
            s0 = head - self.tail * (k + 1) / nseg
            if s1 <= 0:
                continue
            al = (1.0 - k / nseg) ** 1.6 * (1.0 - 0.7 * ramp(t, self.t_end, 0.8))
            pth = self._sub(max(0.0, s0), min(self.total, s1))
            c.drawPath(pth, paint(self.rgb, 0.55 * al * fade_all, stroke=self.width * (0.6 + 0.4 * al), blur=self.width * 0.5))
        hx, hy = self._at(min(head, self.total))
        hl = fade_all * (1.0 - 0.5 * ramp(t, self.t_end + 0.6, 1.2))
        c.drawCircle(hx, hy, self.width * 1.6, paint(self.rgb, 0.85 * hl, blur=self.width * 0.9))
        c.drawCircle(hx, hy, self.width * 0.6, paint((255, 246, 232), 0.9 * hl, blur=self.width * 0.3))
        sheen = ramp(t, self.t_in, 0.6) * fade_all                   # a faint sheen on the runner it passed
        if sheen > 0:
            pth = self._sub(0.0, min(self.total, head))
            c.drawPath(pth, paint(self.rgb, 0.12 * sheen, stroke=self.width * 1.4, blur=self.width * 0.8))
        c.restore()
