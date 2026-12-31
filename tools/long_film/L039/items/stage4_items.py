

# ====================================================================== stage 4 (chapter VI and the finale)
class Cushion(Item):
    """(6B) a small white tufted gaddi cushion seen from above (a BUFFER): cotton, four tufts, a peacock piping; it slides in
    from `off` over `slide` s at in_t (hidden before). (x, y) = centre. Cushion(x, y, w, h, t_in, in_t, off=(500, 0))"""
    z = 33

    def __init__(self, x, y, w, h, t_in, in_t, off=(500.0, 0.0), slide=0.6, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.in_t, self.off, self.slide = x, y, w, h, in_t, off, slide

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w - abs(self.off[0]), self.y - self.h - abs(self.off[1]),
                                  2 * self.w + 2 * abs(self.off[0]), 2 * self.h + 2 * abs(self.off[1]))

    def cues(self):
        return [("slide", self.in_t, 0.3, {})] if self.sfx and self.in_t > 0.1 else []

    def draw(self, c, res, t):
        if t < self.in_t:
            return
        u = ease_out_cubic(ramp(t, self.in_t, self.slide))
        a = self.fade(t) * clamp(u * 2.0)
        if a <= 0:
            return
        x = self.x + self.off[0] * (1 - u)
        y = self.y + self.off[1] * (1 - u)
        w, h = self.w, self.h
        R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        drop(c, R, 0.32 * a, 36, 26, rr=h * 0.22)
        c.drawRRect(skia.RRect.MakeRectXY(R, h * 0.22, h * 0.22), paint(COTTON_LT, a))
        c.drawRRect(skia.RRect.MakeRectXY(R, h * 0.22, h * 0.22),
                    _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 255, 250, 0.35), (0, 0, 0, 0.0), (90, 70, 40, 0.16)], None, a))
        c.drawRRect(skia.RRect.MakeRectXY(R.makeInset(16, 16), h * 0.18, h * 0.18), paint(ACC_LT, 0.85 * a, stroke=10))
        for fx in (0.33, 0.67):                                            # tufts with soft puffs between them
            for fy in (0.35, 0.65):
                px, py = R.left() + w * fx, R.top() + h * fy
                c.drawCircle(px + 4, py + 6, 26, paint(COTTON_DK, 0.55 * a, blur=10))
                c.drawCircle(px, py, 12, paint((214, 206, 190), a))
                for ang in (0, 90, 180, 270):
                    r_ = math.radians(ang + 45)
                    c.drawLine(px, py, px + math.cos(r_) * 60, py + math.sin(r_) * 60, paint(COTTON_DK, 0.45 * a, stroke=4))


class Rod(Item):
    """(the finale) a straight rod (a thin bar from x0 along +x, thickness h, colour rgb): the part up to `base` is pale from
    t_in, the rest draws on from base to `length` over dur from draw_t (a line drawn over the market years). Sizes in world
    px (the finale draws it big enough to read in the whole-room view). Rod(x0, y, h, base, length, t_in, draw_t)"""
    z = 96

    def __init__(self, x0, y, h, base, length, t_in, draw_t, dur=1.2, rgb=BRASS, pale=None, dash=None, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x0, self.y, self.h, self.base, self.len, self.draw_t, self.dur = x0, y, h, base, length, draw_t, dur
        self.rgb, self.pale, self.dash = rgb, pale or _mix(rgb, BG, 0.55), dash

    def end_x(self):
        return self.x0 + self.len

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.h * 2, self.y - self.h * 2, self.x0 + self.len + self.h * 2, self.y + self.h * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.4)
        if a <= 0:
            return
        y, h = self.y, self.h
        c.drawRect(skia.Rect.MakeLTRB(self.x0, y - h / 2, self.x0 + self.base, y + h / 2), paint(self.pale, a))
        u = ease_in_out(ramp(t, self.draw_t, self.dur))
        if u > 0:
            xe = self.x0 + self.base + (self.len - self.base) * u
            p = paint(self.rgb, a)
            if self.dash:
                p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
                p.setStrokeWidth(h); p.setStyle(skia.Paint.kStroke_Style)
                c.drawLine(self.x0 + self.base, y, xe, y, p)
            else:
                c.drawRect(skia.Rect.MakeLTRB(self.x0 + self.base, y - h / 2, xe, y + h / 2), p)
        c.drawLine(self.x0 + self.base, y - h * 1.3, self.x0 + self.base, y + h * 1.3, paint(_mix(self.rgb, (255, 255, 255), 0.3), a, stroke=h * 0.35))


class Glint(Item):
    """(the finale) a brief sparkle at a world point: a soft warm glow and a four-point star that swell and fade over dur.
    r = the star's arm length in world px. Glint(x, y, t_in, r, dur=1.1)  (L038's, recoloured brass-warm)"""
    z = 96

    def __init__(self, x, y, t_in, r, dur=1.1, t_out=None, z=None, sfx=False, strength=1.0, rgb=(255, 230, 180)):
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
        c.drawCircle(self.x, self.y, r * 0.22, paint((255, 250, 236), 0.95 * e, blur=r * 0.10))
        p = paint((255, 246, 226), 0.9 * e, stroke=max(2.0, r * 0.07)); p.setStrokeCap(skia.Paint.kRound_Cap)
        for ang in (0, 90):
            ra = math.radians(ang + 20 * u)
            c.drawLine(self.x - math.cos(ra) * r, self.y - math.sin(ra) * r, self.x + math.cos(ra) * r, self.y + math.sin(ra) * r, p)


class GlowBox(Item):
    """(the finale) a soft glow laid over an area of the room (1A's rows): it swells in over 0.6 s from t_in, breathes
    gently, and fades from t_out. GlowBox(x0, y0, x1, y1, t_in, t_out=None, blur=300)  (L038's, recoloured)"""
    z = 95

    def __init__(self, x0, y0, x1, y1, t_in, t_out=None, blur=300.0, strength=0.55, z=None, rgb=(255, 214, 140),
                 core=(255, 236, 190)):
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


class HabitRail(Item):
    """(6B-6E) THE FOUR HABITS as a rail of four numbered cream slips side by side (a brass disc with the numeral, two
    rows of text): laid out from t_in with the numerals pale; a slip's text appears at its lit time (lit[k]; None = not
    yet) and its numeral fills with peacock enamel; the current habit `cur` reads in ink, earlier ones in muted ink.
    (x0, y) = the rail's left end, vertical centre. HabitRail(x0, y, w, h, t_in, rows, lit, cur)"""
    z = 41

    def __init__(self, x0, y, w, h, t_in, rows, lit, cur, gap=50.0, size=72, sub_size=66, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y, self.w, self.h, self.rows, self.lit, self.cur, self.gap = x0, y, w, h, list(rows), list(lit), cur, gap
        self.size, self.sub_size = size, sub_size

    def slot(self, k):
        sw = (self.w - 3 * self.gap) / 4
        return self.x0 + k * (sw + self.gap), sw

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 100, self.y - self.h, self.w + 200, self.h * 2)

    def cues(self):
        lt = self.lit[self.cur]
        return [("pop", lt, 0.3, {})] if self.sfx and lt is not None and lt > self.t_in + 0.05 else []

    def _layout(self, res, k):
        sx, sw = self.slot(k)
        r = self.h * 0.237
        tx = sx + 36 + 2 * r + 22
        wmax = sx + sw - 24 - tx
        s1 = min(self.size, kit.fit(res, self.rows[k][0], wmax, "condb", 0.03))
        s2 = min(self.sub_size, kit.fit(res, self.rows[k][1], wmax, "condb", 0.03))
        return sx, sw, r, tx, s1, s2

    def texts_for_check(self, res, t=None):
        out = []
        for k in range(4):
            sx, sw, r, tx, s1, s2 = self._layout(res, k)
            out.append((str(k + 1), r * 1.55, "fig", (sx + 36 + r, self.y + r * 0.52)))
            lt = self.lit[k]
            if lt is not None and (t is None or t >= lt):
                for s, sz, yb in ((self.rows[k][0], s1, self.y - 8), (self.rows[k][1], s2, self.y + s2 * 1.12)):
                    w = kit.text_width(res, s, sz, "condb", 0.03)
                    out.append((s, sz, "condb", (tx + w / 2, yb)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for k in range(4):
            sx, sw, r, tx, s1, s2 = self._layout(res, k)
            lt = self.lit[k]
            v = ramp(t, lt, 0.3) if lt is not None else 0.0
            R = skia.Rect.MakeXYWH(sx, self.y - self.h / 2, sw, self.h)
            draw_slip(c, R, a, 0.65 + 0.35 * v, pin=False)
            if k == self.cur and v > 0:
                c.drawRect(R.makeInset(10, 10), paint(ACC_LT, 0.9 * a * v, stroke=8))
            cx, cy = sx + 36 + r, self.y
            c.drawCircle(cx + 6, cy + 10, r * 1.04, paint(SH, 0.28 * a, blur=8))
            c.drawCircle(cx, cy, r, paint(_mix(GHOST, BRASS, 0.35 + 0.65 * v), a))
            c.drawCircle(cx, cy, r * 0.86, paint(_mix((226, 220, 206), ACC, v), a))
            c.drawCircle(cx, cy, r, paint(_mix(GHOST, BRASS_DK, v), a, stroke=6))
            draw_text(c, res, str(k + 1), cx, cy + r * 0.52, r * 1.55, "fig", _mix((180, 172, 156), (246, 240, 224), v), a, 0.0, "center")
            if v > 0:
                ink = INK if k == self.cur else MUTE
                draw_text(c, res, self.rows[k][0], tx, self.y - 8, s1, "condb", ink, a * v, 0.03, "left")
                draw_text(c, res, self.rows[k][1], tx, self.y + s2 * 1.12, s2, "condb", ACC_DK if k == self.cur else MUTE, a * v,
                          0.03, "left")


class CutNum(kit.Num):
    """(6C) a fact (kit Num) that lands at once and is shown until t_cut exactly (no fade): a dated figure REPLACED at t_cut
    by another (the row steps back from the 2026 low to 23 Dec; never a wrong date beside a figure). Same arguments as
    kit.Num plus t_cut."""

    def __init__(self, *a, t_cut=None, **k):
        super().__init__(*a, **k)
        self.t_cut = t_cut

    def visible(self, t):
        return super().visible(t) and (self.t_cut is None or t < self.t_cut)
