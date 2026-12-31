

# ===================================================================== stage-4 items (chapter VI and the finale, 30 Dec 2026)

class Lever(Item):
    """A brass LEVER on an oak quadrant block standing on a shelf (a signal-box lever: one per lever of chapter VI).
    Until throw_t it leans right, dull; at throw_t it is pulled over to the left (shelf 6 travels left) with a small
    overshoot, its brass polishes and the knob glows once; a brass disc on the block carries its number.
    (x, yb) = the block's centre and base (the shelf); h = the whole height to the top of the handle.
    Lever(x, yb, t_in, throw_t, number, h=900)"""
    z = 36

    def __init__(self, x, yb, t_in, throw_t, number, h=900.0, t_out=None, z=None, sfx=True, lean=26.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.yb, self.throw_t, self.number, self.h, self.lean = x, yb, throw_t, str(number), h, lean
        self.bw, self.bh = 0.40 * h, 0.17 * h

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.h * 0.75, self.yb - self.h * 1.1, self.x + self.h * 0.75, self.yb + 120)

    def cues(self):
        return [("lever", self.throw_t, 0.45, {})] if (self.sfx and self.throw_t is not None) else []

    def pivot(self):
        return self.x, self.yb - self.bh * 0.80

    def knob(self, t):
        px, py = self.pivot()
        ang = math.radians(self._ang(t))
        ln = self.h - self.bh * 0.80
        return px + math.sin(ang) * ln, py - math.cos(ang) * ln

    def _ang(self, t):
        if self.throw_t is None:
            return self.lean
        u = ramp(t, self.throw_t, 0.50)
        return self.lean - 2 * self.lean * ease_out_back(u) if u > 0 else self.lean

    def texts_for_check(self, res, t=None):
        return [(self.number, self.bh * 0.62, "fig", (self.x, self.yb - self.bh * 0.28))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, yb, bw, bh = self.x, self.yb, self.bw, self.bh
        lit = ramp(t, self.throw_t, 0.4) if self.throw_t is not None else 0.0
        px, py = self.pivot()
        ln = self.h - bh * 0.80
        # the brass quadrant (an arc with notches) behind the rod
        R_ = ln * 0.42
        qp = skia.Path(); qp.addArc(skia.Rect.MakeLTRB(px - R_, py - R_, px + R_, py + R_), -90 - self.lean - 8, 2 * self.lean + 16)
        c.drawPath(qp, paint(_mix((120, 104, 76), BRASS, lit), 0.95 * a, stroke=26))
        c.drawPath(qp, paint((255, 236, 180), 0.25 * a * (0.4 + 0.6 * lit), stroke=6))
        for k in range(-3, 4):
            ang = math.radians(k * self.lean / 3)
            c.drawLine(px + math.sin(ang) * (R_ - 22), py - math.cos(ang) * (R_ - 22),
                       px + math.sin(ang) * (R_ + 22), py - math.cos(ang) * (R_ + 22), paint(BRASS_DK, 0.9 * a, stroke=6))
        # the rod and the handle
        ang = math.radians(self._ang(t))
        kx, ky = px + math.sin(ang) * ln, py - math.cos(ang) * ln
        c.drawLine(px - 30, py + 10, kx - 30, ky + 10, paint(SH, 0.30 * a, stroke=bw * 0.10, blur=14))
        rod = paint(_mix((132, 116, 86), BRASS, lit), a, stroke=bw * 0.11); rod.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(px, py, kx, ky, rod)
        hl = paint(_mix((170, 156, 122), (255, 236, 176), lit), 0.75 * a, stroke=bw * 0.03); hl.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(px - math.cos(ang) * bw * 0.025, py - math.sin(ang) * bw * 0.025,
                   kx - math.cos(ang) * bw * 0.025, ky - math.sin(ang) * bw * 0.025, hl)
        g = ramp(t, self.throw_t, 0.25) * (1 - ramp(t, self.throw_t + 0.5, 0.8)) if self.throw_t is not None else 0.0
        if g > 0:
            c.drawCircle(kx, ky, bw * 0.55, paint(SAND, 0.35 * g * a, blur=bw * 0.30))
        c.save(); c.translate(kx, ky); c.rotate(math.degrees(ang))
        G = skia.Rect.MakeLTRB(-bw * 0.13, -bw * 0.42, bw * 0.13, bw * 0.10)
        c.drawRRect(skia.RRect.MakeRectXY(G, bw * 0.13, bw * 0.13), _vgrad(G.left(), 0, G.right(), 0, [OAK_LT, OAK, OAK_DK], [0, 0.4, 1], a))
        c.drawRRect(skia.RRect.MakeRectXY(G, bw * 0.13, bw * 0.13), paint(OAK_DK, 0.8 * a, stroke=4))
        c.restore()
        # the oak block, the pivot boss and the number disc
        B = skia.Rect.MakeLTRB(x - bw / 2, yb - bh, x + bw / 2, yb)
        drop(c, B, a=0.40 * a, d=30, blur=20)
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(B, 18, 18), skia.ClipOp.kIntersect, True)
        draw_oak(c, B, a=a, tile=1200.0)
        c.restore()
        c.drawRRect(skia.RRect.MakeRectXY(B, 18, 18), paint(OAK_DK, 0.8 * a, stroke=5))
        bp = skia.Path(); bp.addCircle(px, py, bw * 0.10)
        _brass_path(c, bp, a, lit=0.3 + 0.7 * lit, stroke=4)
        dr = bh * 0.40
        dp = skia.Path(); dp.addCircle(x, yb - bh * 0.48 + dr * 0.15, dr)
        _brass_path(c, dp, a, lit=0.35 + 0.65 * lit, stroke=4)
        _engraved(c, res, self.number, x, yb - bh * 0.28, bh * 0.62, a)


class TrimRow(Item):
    """A row of hourglasses (ONE GLASS = ONE YEAR OF SPENDING) that gets SHORTER: from cut_t the part beyond `keep`
    (fractional) is no longer needed: the glass that is only partly needed loses that share of its top sand, the glasses
    past it lift a little and fade to dashed outlines (a pot you no longer need). Laid out as ghosts until lit_t, then
    filled left to right (stagger). TrimRow(x0, yb, n, t_in, cut_t, keep, w=90, h=190, pitch=104, lit_t=None)"""
    z = 31

    def __init__(self, x0, yb, n, t_in, cut_t, keep, w=90.0, h=190.0, pitch=104.0, lit_t=None, stagger=0.02, t_out=None,
                 z=None, sfx=True, dur=0.6):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.yb, self.n, self.cut_t, self.keep = x0, yb, int(n), cut_t, float(keep)
        self.w, self.h, self.pitch, self.lit_t, self.stagger, self.dur = w, h, pitch, (t_in if lit_t is None else lit_t), stagger, dur

    def pos(self, i):
        return self.x0 + i * self.pitch

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.w - 100, self.yb - self.h - 200, self.pos(self.n - 1) + self.w + 100, self.yb + 100)

    def cues(self):
        return [("sand", self.cut_t, 0.25, {"dur": self.dur})] if (self.sfx and self.cut_t is not None) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.cut_t, self.dur)) if self.cut_t is not None else 0.0
        k_part = int(math.floor(self.keep))
        frac = self.keep - k_part
        for i in range(self.n):
            x = self.pos(i)
            fill = ease_out_cubic(ramp(t, self.lit_t + self.stagger * i, 0.35))
            ghost = 1 - fill
            if i < k_part:
                draw_glass(c, x, self.yb, self.w, self.h, 1.0, 0.0, a, ghost=ghost)
            elif i == k_part and frac > 0.01:
                draw_glass(c, x, self.yb, self.w, self.h, 1.0 - (1.0 - frac) * u, 0.0, a, ghost=ghost)
            else:
                lift = 50 * u
                draw_glass(c, x, self.yb - lift, self.w, self.h, 1.0, 0.0, a * (1 - u), ghost=ghost)
                if u > 0:
                    p = paint(SAND_LT, 0.85 * a * u, stroke=5); p.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
                    c.drawRect(skia.Rect.MakeLTRB(x - self.w * 0.55, self.yb - self.h - 10, x + self.w * 0.55, self.yb + 6), p)


class ShareTubes(Item):
    """A row of tubes, one per year: each tube is THAT year's spending, so the tubes grow taller with prices (h0 x g^k).
    The lower, gold part is the share paid by a guaranteed income (poured in at fill_t from a brass rail above: the pours
    are separate Pour items); the rest, a pale wash, is what the pot pays. Before raise_t the gold parts all stay at the
    first year's height (a payment that does not rise); from raise_t they rise in step with the tubes (a yearly raise
    that keeps pace with prices: the share stays the same). ShareTubes(x0, yb, n, t_in, fill_t, w, pitch, h0, g, share,
    raise_t=None)"""
    z = 30

    def __init__(self, x0, yb, n, t_in, fill_t, w=70.0, pitch=110.0, h0=360.0, g=1.03, share=0.45, raise_t=None,
                 stagger=0.05, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.yb, self.n, self.fill_t, self.w, self.pitch = x0, yb, int(n), fill_t, w, pitch
        self.h0, self.g, self.share, self.raise_t, self.stagger = h0, g, share, raise_t, stagger

    def x(self, i):
        return self.x0 + i * self.pitch

    def top(self, i):
        return self.yb - 24 - self.h0 * self.g ** i

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.top(self.n - 1) - 300, self.x(self.n - 1) + 200, self.yb + 100)

    def cues(self):
        out = []
        if self.sfx:
            out.append(("sand", self.fill_t, 0.2, {"dur": 0.4 + self.stagger * self.n}))
            if self.raise_t is not None:
                out.append(("sand", self.raise_t, 0.15, {"dur": 0.8}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        foot = 24.0
        R = skia.Rect.MakeLTRB(self.x0 - self.w, self.yb - foot, self.x(self.n - 1) + self.w, self.yb)
        drop(c, R, a=0.35 * a, d=20, blur=14)
        draw_oak(c, R, a=a, tile=1200.0)
        ur = ease_in_out(ramp(t, self.raise_t, 0.8)) if self.raise_t is not None else 0.0
        for i in range(self.n):
            x = self.x(i)
            T = skia.Rect.MakeLTRB(x - self.w / 2, self.top(i), x + self.w / 2, self.yb - foot)
            c.drawRect(T, paint(SAND_SPENT, 0.30 * a))                       # the year's need (what the pot would pay)
            uf = ease_out_cubic(ramp(t, self.fill_t + self.stagger * i, 0.45))
            if uf > 0:
                hk = self.h0 * self.share * (1 + (self.g ** i - 1) * ur) * uf
                S = skia.Rect.MakeLTRB(T.left() + 3, T.bottom() - hk, T.right() - 3, T.bottom())
                c.drawRect(S, _vgrad(S.left(), 0, S.right(), 0, [_mix(SAND, (90, 60, 20), 0.25), _mix(SAND, (255, 240, 200), 0.15), SAND], None, a))
                c.drawLine(S.left(), S.top(), S.right(), S.top(), paint(_mix(SAND, (255, 240, 200), 0.45), a, stroke=3))
            c.drawRect(T, paint(GLASS, 0.5 * a, stroke=3))
            c.drawLine(T.left() + 0.2 * self.w, T.top() + 10, T.left() + 0.2 * self.w, T.bottom() - 10,
                       paint((255, 255, 255), 0.22 * a, stroke=max(2, 0.06 * self.w)))


class DashTubes(Item):
    """Dashed outlines of EMPTY tubes (years not yet seen: the future), each with a gold '?' above it from lit_t.
    DashTubes(x0, yb, n, t_in, lit_t, w=60, pitch=90, h=420)"""
    z = 31

    def __init__(self, x0, yb, n, t_in, lit_t, w=60.0, pitch=90.0, h=420.0, size=110.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.yb, self.n, self.lit_t, self.w, self.pitch, self.h, self.size = x0, yb, int(n), lit_t, w, pitch, h, size

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.yb - self.h - self.size - 200, self.x0 + self.n * self.pitch + 200, self.yb + 100)

    def cues(self):
        return [("pencil", self.lit_t, 0.25, {})] if self.sfx else []

    def texts_for_check(self, res, t=None):
        if t is not None and t < self.lit_t + 0.1:
            return []
        return [("?", self.size, "fig", (self.x0 + i * self.pitch, self.yb - self.h - 40)) for i in range(self.n)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for i in range(self.n):
            x = self.x0 + i * self.pitch
            p = paint(CMUTE, 0.55 * a, stroke=4); p.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
            c.drawRect(skia.Rect.MakeLTRB(x - self.w / 2, self.yb - self.h, x + self.w / 2, self.yb - 20), p)
            u = ramp(t, self.lit_t + 0.06 * i, 0.3)
            if u > 0:
                draw_text(c, res, "?", x, self.yb - self.h - 40, self.size, "fig", SAND_LT, a * u, 0.0, "center")


class Glint(Item):
    """A brief sparkle at a world point (the finale: something small glints once on its word): a soft gold glow and a
    four-point star that swell and fade over dur. r = the star's arm length in world px. Glint(x, y, t_in, r, dur=1.1)"""
    z = 96

    def __init__(self, x, y, t_in, r, dur=1.1, t_out=None, z=None, sfx=False, strength=1.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.dur, self.k = x, y, r, dur, strength

    def visible(self, t):
        return self.t_in - 0.01 <= t < self.t_in + self.dur + 0.05

    def bounds(self, res):
        R = self.r * 2.5
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, self.dur)
        if u <= 0 or u >= 1:
            return
        e = math.sin(math.pi * u) ** 1.2 * self.k
        r = self.r * (0.6 + 0.4 * math.sin(math.pi * min(1.0, u * 1.4)))
        c.drawCircle(self.x, self.y, r * 0.9, paint(SAND, 0.55 * e, blur=r * 0.45))
        c.drawCircle(self.x, self.y, r * 0.22, paint((255, 244, 214), 0.95 * e, blur=r * 0.10))
        p = paint((255, 236, 186), 0.9 * e, stroke=max(2.0, r * 0.07)); p.setStrokeCap(skia.Paint.kRound_Cap)
        for ang in (0, 90):
            ra = math.radians(ang + 20 * u)
            c.drawLine(self.x - math.cos(ra) * r, self.y - math.sin(ra) * r, self.x + math.cos(ra) * r, self.y + math.sin(ra) * r, p)


class GlowBox(Item):
    """(the finale) a soft gold glow laid over an area of the wall (1A's two rows of glasses lit again): it swells in over
    0.6 s from t_in, breathes gently, and fades from t_out. GlowBox(x0, y0, x1, y1, t_in, t_out=None, blur=300)"""
    z = 95

    def __init__(self, x0, y0, x1, y1, t_in, t_out=None, blur=300.0, strength=0.55, z=None):
        super().__init__(t_in, t_out, z, False)
        self.r, self.blur, self.k = (x0, y0, x1, y1), blur, strength

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 3 * self.blur, y0 - 3 * self.blur, x1 + 3 * self.blur, y1 + 3 * self.blur)

    def draw(self, c, res, t):
        a = self.fade(t) * ease_in_out(ramp(t, self.t_in, 0.6))
        if a <= 0:
            return
        a *= self.k * (0.88 + 0.12 * math.sin(2 * math.pi * (t - self.t_in) / 2.4))
        x0, y0, x1, y1 = self.r
        R = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        c.drawRect(R.makeOutset(self.blur * 0.3, self.blur * 0.3), paint(SAND, 0.55 * a, blur=self.blur))
        c.drawRect(R, paint((255, 232, 160), 0.30 * a, blur=self.blur * 0.25))
