

# ====================================================================== stage 4 (chapter VI and the finale)
class WashedPrints(Item):
    """(6C) 3F's lime prints of the pattern's stamp (copies), laid out from t_in; a copy listed in `fail` {index: t}
    washes out at its time (a hairline crack, then it fades to a faint dashed outline: a copy that did not take root).
    WashedPrints(pts=[(x, y, s)], t_in, fail={1: t, ...})"""
    z = 29

    def __init__(self, pts, t_in, fail=None, rgb=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.fail, self.rgb = list(pts), dict(fail or {}), rgb or FINK

    def bounds(self, res):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]; s = max(p[2] for p in self.pts)
        return skia.Rect.MakeLTRB(min(xs) - s, min(ys) - s, max(xs) + s, max(ys) + s)

    def cues(self):
        ts = sorted(self.fail.values())
        return [("slide", ts[0], 0.06, {})] if (self.sfx and ts) else []

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0:
            return
        for k, (x, y, s) in enumerate(self.pts):
            tf = self.fail.get(k)
            u = 0.0 if tf is None else ramp(t, tf, 0.7)
            StampPrints.pyramid(c, x, y, s, a0 * (0.85 - 0.68 * ease_in_out(u)), self.rgb)
            if tf is not None and t >= tf:
                cu = ramp(t, tf, 0.25)
                p = paint((60, 44, 32), 0.75 * a0 * (1 - 0.5 * u), stroke=max(6.0, s * 0.025))
                pts = [(x - s * 0.42, y - s * 0.30), (x - s * 0.12, y - s * 0.02), (x + s * 0.04, y - s * 0.18),
                       (x + s * 0.30, y + s * 0.22), (x + s * 0.46, y + s * 0.36)]
                n = 1 + int(cu * (len(pts) - 1) + 0.999)
                path = skia.Path(); path.moveTo(*pts[0])
                for q in pts[1:n]:
                    path.lineTo(*q)
                c.drawPath(path, p)
                if u > 0:                                          # the outline that is left of it
                    pe = paint(self.rgb, 0.40 * a0 * u, stroke=max(5.0, s * 0.02))
                    pe.setPathEffect(skia.DashPathEffect.Make([s * 0.06, s * 0.05], 0))
                    th = s * 0.20
                    c.drawRect(skia.Rect.MakeLTRB(x - s * 0.5, y - s * 0.5 + th * 0.2, x + s * 0.5, y + s * 0.5), pe)


class YardWall(Item):
    """(6B) a low lime-washed compound wall seen from above around a small yard (an ILLUSTRATION of a protected market):
    a thick lime band with its shadow to the lower right and a closed gate (a wooden bar across a gap). lit_t edges it
    neel for a moment. YardWall(x0, y0, x1, y1, t_in, lit_t=None, thick=56)"""
    z = 30

    def __init__(self, x0, y0, x1, y1, t_in, lit_t=None, thick=56.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.r, self.lit_t, self.th = (x0, y0, x1, y1), lit_t, thick

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 200, y0 - 200, x1 + 260, y1 + 260)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        x0, y0, x1, y1 = self.r
        th = self.th
        gx0, gx1 = x0 + (x1 - x0) * 0.42, x0 + (x1 - x0) * 0.58          # the gate on the bottom side
        segs = [(x0, y0, x1, y0 + th), (x1 - th, y0, x1, y1), (x0, y0, x0 + th, y1), (x0, y1 - th, gx0, y1), (gx1, y1 - th, x1, y1)]
        for (a0, b0, a1, b1) in segs:                                      # shadow first (low sun from the upper left)
            c.drawRect(skia.Rect.MakeLTRB(a0 + 34, b0 + 30, a1 + 34, b1 + 30), paint((30, 20, 12), 0.45 * a, blur=18))
        for (a0, b0, a1, b1) in segs:
            R = skia.Rect.MakeLTRB(a0, b0, a1, b1)
            c.drawRect(R, paint(LIME, 0.92 * a))
            c.drawRect(skia.Rect.MakeLTRB(a0, b0, a1, b0 + min(14.0, (b1 - b0) * 0.3)), paint((255, 252, 240), 0.35 * a))
            for k in range(int((a1 - a0 + b1 - b0) / 90)):                  # chipped lime
                hx = a0 + (a1 - a0) * _hash(k * 3.1 + a0 * 0.01)
                hy = b0 + (b1 - b0) * _hash(k * 5.7 + b0 * 0.01)
                c.drawCircle(hx, hy, 7 + 6 * _hash(k * 1.3), paint(LIME_DK, 0.6 * a))
        pb = paint((126, 88, 52), 0.95 * a)                                  # the closed gate: a wooden bar
        c.drawRect(skia.Rect.MakeLTRB(gx0 - 10, y1 - th * 0.75, gx1 + 10, y1 - th * 0.25), pb)
        if self.lit_t is not None and t >= self.lit_t:
            u = ramp(t, self.lit_t, 0.45)
            k = (1 - ramp(t, self.lit_t + 1.6, 0.8)) * ease_in_out(u)
            if k > 0:
                pe = paint(ACC, 0.85 * a * k, stroke=12)
                c.drawRect(skia.Rect.MakeLTRB(x0 - 30, y0 - 30, x1 + 30, y1 + 30), pe)


class GlowBox(Item):
    """(the finale) a soft neel glow laid over an area of the yard (1A's pools): it swells in over 0.6 s from t_in, breathes
    gently, and fades from t_out. GlowBox(x0, y0, x1, y1, t_in, t_out=None, blur=300)  (L039's, recoloured neel)"""
    z = 95

    def __init__(self, x0, y0, x1, y1, t_in, t_out=None, blur=300.0, strength=0.55, z=None, rgb=ACC_LT, core=(200, 228, 255)):
        super().__init__(t_in, t_out, z, False)
        self.r, self.blur, self.k, self.rgb, self.core = (x0, y0, x1, y1), blur, strength, rgb, core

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
        c.drawRect(R.makeOutset(self.blur * 0.3, self.blur * 0.3), paint(self.rgb, 0.55 * a, blur=self.blur))
        c.drawRect(R, paint(self.core, 0.30 * a, blur=self.blur * 0.25))


class Glint(Item):
    """(the finale) a brief sparkle at a world point: a soft glow and a four-point star that swell and fade over dur.
    r = the star's arm length in world px. Glint(x, y, t_in, r, dur=1.1)  (L039's, recoloured milk-white / neel)"""
    z = 96

    def __init__(self, x, y, t_in, r, dur=1.1, t_out=None, z=None, sfx=False, strength=1.0, rgb=(200, 228, 255)):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.dur, self.k, self.rgb = x, y, r, dur, strength, rgb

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
        c.drawCircle(self.x, self.y, r * 0.9, paint(self.rgb, 0.55 * e, blur=r * 0.45))
        c.drawCircle(self.x, self.y, r * 0.22, paint((250, 252, 255), 0.95 * e, blur=r * 0.10))
        p = paint((246, 250, 255), 0.9 * e, stroke=max(2.0, r * 0.07)); p.setStrokeCap(skia.Paint.kRound_Cap)
        for ang in (0, 90):
            ra = math.radians(ang + 20 * u)
            c.drawLine(self.x - math.cos(ra) * r, self.y - math.sin(ra) * r, self.x + math.cos(ra) * r, self.y + math.sin(ra) * r, p)


class CanIcon(Item):
    """(the finale) ONE generic can drawn at a fixed size beside a closing label (the unit: the 1948 day), or a small grid
    of pools (`pools` > 0: 1A's 12.4 pools as tiles, the last part-filled), popping in at t_in. CanIcon(x, y, r, t_in)"""
    z = 96

    def __init__(self, x, y, r, t_in, pools=0.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.pools = x, y, r, pools

    def bounds(self, res):
        R = self.r * 8
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def draw(self, c, res, t):
        a = self.fade(t) * ease_out_cubic(ramp(t, self.t_in, 0.35))
        if a <= 0:
            return
        if self.pools <= 0:
            draw_can(c, self.x, self.y, self.r, a=a, lid=False, milk=True)
            return
        n, cols = self.pools, 5
        w = self.r * 2.0
        h = w * 0.5
        gap = w * 0.12
        x0 = self.x - (cols * w + (cols - 1) * gap) / 2
        rows = int(math.ceil(n / cols))
        y0 = self.y - (rows * h + (rows - 1) * gap) / 2
        for k in range(int(math.ceil(n))):
            frac = min(1.0, n - k)
            cx, cy = x0 + (k % cols) * (w + gap), y0 + (k // cols) * (h + gap)
            c.drawRect(skia.Rect.MakeLTRB(cx, cy, cx + w, cy + h), paint((150, 146, 136), 0.9 * a))
            c.drawRect(skia.Rect.MakeLTRB(cx + w * 0.06, cy + h * 0.1, cx + w * (0.06 + 0.88 * frac), cy + h * 0.9),
                       paint(MILK, 0.95 * a))
