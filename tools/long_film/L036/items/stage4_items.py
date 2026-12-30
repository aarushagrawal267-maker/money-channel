# (a copy of items.py's stage-4 section, from its "Added in stage 4" banner to the end)
# # ============ Added in stage 4 (chapter VI and the finale): valves, a terminal, slips, DvP, demat, caps, traces =======
# =====================================================================================================================
def type_fade(it, t_fade, dur=0.5):
    """(stage 4) the finale's lift-off: the type an item draws itself (through draw_text) fades from t_fade over dur;
    the drawing stays. Before t_fade the item draws exactly as before (the factor is 1.0)."""
    orig = it.draw

    def draw(c, res, t, _o=orig):
        f = 1.0 - ramp(t, t_fade, dur)
        if f >= 1.0:
            return _o(c, res, t)
        _TYPE_A[0] = f
        try:
            return _o(c, res, t)
        finally:
            _TYPE_A[0] = 1.0
    it.draw = draw
    it.type_out = t_fade


class TurnValve(Item):
    """A valve fitted on a pipe (a steel body across it and a handwheel on top), seen from above. It is fitted at t_in
    (drops in: settles from a little larger, a soft shadow lands). turns = [(t, degrees, dur)]: the wheel turns by that
    much (eased); shut_t: the gate inside closes (a dark bar across the bore, the body's mark goes grey), open_t: it
    opens again (the mark turns blue). TurnValve(x, y, r, t_in, turns=(), shut_t=None, open_t=None, vertical=False)"""
    z = 41

    def __init__(self, x, y, r, t_in, turns=(), shut_t=None, open_t=None, vertical=False, bore=70, t_out=None, z=None,
                 sfx=True, start_shut=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.turns, self.shut_t, self.open_t = x, y, r, list(turns), shut_t, open_t
        self.vertical, self.bore, self.start_shut = vertical, bore, start_shut

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r - 260, self.y - self.r - 260, 2 * self.r + 520, 2 * self.r + 520)

    def cues(self):
        if not self.sfx:
            return []
        out = [("valvefit", self.t_in, 0.3, {})] if self.t_in > 0.5 else []
        out += [("valve", t, 0.35, {"dur": d}) for (t, _deg, d) in self.turns]
        return out

    def is_shut(self, t):
        s = 1.0 if self.start_shut else 0.0
        if self.shut_t is not None:
            s = max(s, ramp(t, self.shut_t, 0.35))
        if self.open_t is not None:
            s = s * (1 - ramp(t, self.open_t, 0.35))
        return s

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        k = 1.0 + 0.25 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.35)))
        ang = sum(deg * ease_in_out(ramp(t, t0, d)) for (t0, deg, d) in self.turns)
        x, y, r = self.x, self.y, self.r * k
        c.save(); c.translate(x, y)
        if self.vertical:
            c.rotate(90)
        # the valve body across the pipe
        B = skia.Rect.MakeXYWH(-r * 0.62, -self.bore / 2 - 46, r * 1.24, self.bore + 92)
        drop(c, B, 0.45 * a, 22, 10, rr=18)
        c.drawRoundRect(B, 18, 18, _vgrad(B.left(), B.top(), B.right(), B.bottom(), [(176, 182, 182), (112, 118, 120)], None, a))
        c.drawRoundRect(B, 18, 18, paint((70, 74, 76), a, stroke=6))
        sv = self.is_shut(t)
        G = skia.Rect.MakeXYWH(-r * 0.62 - 24, -self.bore / 2 - 4, 48, self.bore + 8)
        c.drawRect(G, paint(_mix(ACCENT, (54, 56, 58), sv), a))                 # the gate mark: blue open, dark shut
        c.restore()
        # the handwheel (top view: a rim, five spokes, a hub), turning
        c.drawCircle(x + 30 * SH_DX, y + 30 * SH_DY, r, paint(SH, 0.45 * a, stroke=r * 0.16, blur=10))
        c.save(); c.translate(x, y); c.rotate(ang)
        c.drawCircle(0, 0, r, paint((178, 184, 186), a, stroke=r * 0.16))
        c.drawCircle(0, 0, r, paint((90, 96, 98), a, stroke=4))
        for j in range(5):
            th = j * 2 * math.pi / 5
            c.drawLine(0, 0, math.cos(th) * r * 0.95, math.sin(th) * r * 0.95, paint((150, 156, 158), a, stroke=r * 0.09))
        c.drawCircle(0, 0, r * 0.22, _vgrad(-r * 0.2, -r * 0.2, r * 0.2, r * 0.2, [(220, 224, 224), (120, 126, 128)], None, a))
        c.drawCircle(r * 0.7, 0, r * 0.07, paint(ACCENT_LT, a))
        c.restore()


class Terminal(Item):
    """A small steel terminal / meter seen from above: a grey case with a dark screen whose rows of short light dashes
    come on one by one from t_on (no words, no figures: a display, not data) and a cursor that blinks. label: a small
    stencil on the case. Terminal(x, y, w, h, t_in, t_on, rows=5, label='')"""
    z = 36

    def __init__(self, x, y, w, h, t_in, t_on, rows=5, label="", dur=1.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_on, self.rows, self.label, self.dur = x, y, w, h, t_on, rows, label, dur

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def cues(self):
        return [("relay", self.t_on, 0.3, {})] if self.sfx and self.t_on is not None else []

    def texts_for_check(self, res, t=None):
        if not self.label:
            return []
        return [(self.label, self.h * 0.10, "sten", (self.x, self.y + self.h / 2 - self.h * 0.06))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        drop(c, R, 0.5 * a, 40, 20, rr=26)
        c.drawRoundRect(R, 26, 26, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(170, 176, 176), (108, 114, 116)], None, a))
        c.drawRoundRect(R, 26, 26, paint((70, 74, 76), a, stroke=6))
        foot = self.h * 0.22 if self.label else self.h * 0.10
        S_ = skia.Rect.MakeLTRB(R.left() + self.w * 0.08, R.top() + self.h * 0.10, R.right() - self.w * 0.08, R.bottom() - foot)
        c.drawRoundRect(S_, 14, 14, paint((16, 26, 30), a))
        on = ramp(t, self.t_on, 0.25) if self.t_on is not None else 0.0
        if on > 0:
            c.drawRoundRect(S_, 14, 14, paint((24, 70, 86), 0.55 * a * on, blur=0))
            u = ramp(t, self.t_on, self.dur)
            pitch = S_.height() / (self.rows + 0.6)
            nrow = u * self.rows
            for i in range(self.rows):
                f = clamp(nrow - i)
                if f <= 0:
                    break
                yy = S_.top() + pitch * (i + 0.8)
                x0 = S_.left() + self.w * 0.06
                xx = x0
                j = 0
                while xx < S_.right() - self.w * 0.10 and j < 9:
                    wl = S_.width() * (0.06 + 0.10 * _hash(i * 7.3 + j * 1.9))
                    if (xx - x0) / max(1.0, S_.width()) > f:
                        break
                    c.drawLine(xx, yy, min(xx + wl, S_.right() - self.w * 0.06), yy, paint(ACCENT_LT, 0.85 * a * on,
                                                                                          stroke=pitch * 0.30))
                    xx += wl + S_.width() * 0.035
                    j += 1
            if u >= 1 and int(t * 2.2) % 2 == 0:
                yy = S_.top() + pitch * (self.rows - 0.2)
                c.drawRect(skia.Rect.MakeXYWH(S_.left() + self.w * 0.06, yy - pitch * 0.2, pitch * 0.5, pitch * 0.4),
                           paint(ACCENT_LT, 0.9 * a))
        if self.label:
            sz = min(self.h * 0.10, kit.fit(res, self.label, self.w * 0.8, "sten", 0.06))
            draw_text(c, res, self.label, self.x, R.bottom() - foot * 0.32, sz, "sten", (226, 230, 226), 0.9 * a, 0.06, "center")


class SlideSlip(Item):
    """A small generic paper slip (a header word and grey rows: an ILLUSTRATION, no bank, no number) that moves along
    keys [(t, x, y)] (eased), turned rot degrees. SlideSlip(keys, t_in, text, w=420, h=260, rot=-3)"""
    z = 46

    def __init__(self, keys, t_in, text, w=420, h=260, rot=-3.0, size=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.keys, self.text, self.w, self.h, self.rot = sorted(keys), text, w, h, rot
        self.size = size or h * 0.22

    def at(self, t):
        k = self.keys
        if t <= k[0][0]:
            return k[0][1:]
        for (t0, x0, y0), (t1, x1, y1) in zip(k, k[1:]):
            if t <= t1:
                u = ease_in_out((t - t0) / max(1e-6, t1 - t0))
                return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        return k[-1][1:]

    def bounds(self, res):
        xs = [k[1] for k in self.keys]; ys = [k[2] for k in self.keys]
        return skia.Rect.MakeLTRB(min(xs) - self.w, min(ys) - self.h, max(xs) + self.w, max(ys) + self.h)

    def cues(self):
        return [("paper", k[0], 0.3, {}) for k in self.keys[1:]] if self.sfx else []

    def texts_for_check(self, res, t=0.0):
        x, y = self.at(t or 0.0)
        return [(self.text, self.size, "cond", (x, y - self.h / 2 + self.size * 1.15))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        x, y = self.at(t)
        c.save(); c.translate(x, y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        drop(c, R, 0.45 * a, 26, 14)
        c.drawRect(R, paint(PAPER, a))
        c.drawRect(R, paint((150, 140, 120), 0.8 * a, stroke=4))
        draw_text(c, res, self.text, 0, -self.h / 2 + self.size * 1.15, self.size, "cond", INK, a, 0.05, "center")
        for i in range(3):
            yy = -self.h / 2 + self.size * 1.6 + (i + 0.7) * (self.h - self.size * 1.9) / 3.4
            c.drawLine(-self.w * 0.38, yy, self.w * (0.38 - 0.12 * (i == 2)), yy, paint((176, 170, 156), a, stroke=10))
        c.restore()


class CoupledValve(Item):
    """DvP as plumbing: two parallel open pipes, the upper carrying a small steel box of securities (right -> left), the
    lower carrying water = money (left -> right), each shut by a gate; ONE handwheel between them is coupled to both
    gates by a bar. At t_turn the wheel turns, both gates lift together, and the box and the water pass at the same
    moment (neither can go without the other). CoupledValve(x, y, w, t_in, t_turn, gap=300, box_label='')"""
    z = 36

    def __init__(self, x, y, w, t_in, t_turn, gap=300, pipe=96, box_label="", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.t_turn, self.gap, self.pipe, self.box_label = x, y, w, t_turn, gap, pipe, box_label

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - self.gap - 400, self.w + 600, 2 * self.gap + 800)

    def cues(self):
        return [("valve", self.t_turn, 0.4, {"dur": 0.6}), ("slide", self.t_turn + 0.45, 0.3, {})] if self.sfx else []

    def texts_for_check(self, res, t=None):
        return [(self.box_label, 60, "sten", (self.x, self.y))] if False else []

    def _pipe(self, c, x0, x1, y, a):
        hw = self.pipe / 2
        O = skia.Rect.MakeLTRB(x0, y - hw - 22, x1, y + hw + 22)
        drop(c, O, 0.4 * a, 30, 14)
        c.drawRect(O, _vgrad(0, O.top(), 0, O.bottom(), [(196, 200, 200), (150, 156, 158), (110, 114, 116)], None, a))
        I = skia.Rect.MakeLTRB(x0 + 18, y - hw, x1 - 18, y + hw)
        c.drawRect(I, paint((44, 46, 48), a))
        return I

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, g = self.x, self.y, self.w, self.gap
        yt, yb = y - g / 2, y + g / 2
        x0, x1 = x - w / 2, x + w / 2
        It = self._pipe(c, x0, x1, yt, a)
        Ib = self._pipe(c, x0, x1, yb, a)
        u = ease_in_out(ramp(t, self.t_turn, 0.6))                       # the wheel turns, the gates lift
        m = ease_in_out(ramp(t, self.t_turn + 0.45, 1.3))                # then both pass, together
        # the money: water waits up to the gate on the left half, then runs on to the right end
        gx = x
        wx1 = gx - 30 + (Ib.right() - (gx - 30)) * m
        draw_water(c, skia.Rect.MakeLTRB(Ib.left(), Ib.top(), wx1, Ib.bottom()), t, a, 300.0, (220.0 * (0.25 + m), 0.0))
        # the securities: a small steel box waits right of the gate, then slides on to the left end
        bw, bh = self.pipe * 2.0, self.pipe * 1.5
        bx = (gx + 40 + bw / 2) + ((It.left() + bw / 2 + 20) - (gx + 40 + bw / 2)) * m
        Rb = skia.Rect.MakeXYWH(bx - bw / 2, yt - bh / 2, bw, bh)
        drop(c, Rb, 0.5 * a, 22, 10)
        c.drawRect(Rb, _vgrad(Rb.left(), Rb.top(), Rb.right(), Rb.bottom(), [(160, 168, 166), (98, 106, 106)], None, a))
        c.drawRect(Rb.makeInset(16, 16), paint((70, 76, 76), 0.7 * a, stroke=5))
        c.drawRoundRect(skia.Rect.MakeXYWH(bx - 20, Rb.bottom() - 6, 40, 34), 8, 8, paint(BRASS, a))
        # the gates (plates across each bore), lifting together
        for I in (It, Ib):
            gh = I.height() + 30
            G = skia.Rect.MakeXYWH(gx - 22, I.top() - 15 - gh * 0.9 * u, 44, gh)
            c.drawRect(G, paint((92, 98, 100), a))
            c.drawRect(G, paint((60, 64, 66), a, stroke=5))
        # the coupling bar and the one wheel between the pipes
        lift = 26 * u
        c.drawLine(gx, yt + self.pipe / 2 + 20 - lift, gx, yb - self.pipe / 2 - 20 - lift, paint((120, 126, 128), a, stroke=26))
        c.drawLine(gx, yt + self.pipe / 2 + 20 - lift, gx, yb - self.pipe / 2 - 20 - lift, paint(_mix((150, 156, 158), ACCENT, u), a, stroke=10))
        r = g * 0.30
        c.drawCircle(gx + 24 * SH_DX, y + 24 * SH_DY, r, paint(SH, 0.45 * a, stroke=r * 0.16, blur=10))
        c.save(); c.translate(gx, y); c.rotate(220 * u)
        c.drawCircle(0, 0, r, paint((178, 184, 186), a, stroke=r * 0.16))
        c.drawCircle(0, 0, r, paint((90, 96, 98), a, stroke=4))
        for j in range(5):
            th = j * 2 * math.pi / 5
            c.drawLine(0, 0, math.cos(th) * r * 0.95, math.sin(th) * r * 0.95, paint((150, 156, 158), a, stroke=r * 0.09))
        c.drawCircle(0, 0, r * 0.24, _vgrad(-r * 0.2, -r * 0.2, r * 0.2, r * 0.2, [(220, 224, 224), (120, 126, 128)], None, a))
        c.drawCircle(r * 0.7, 0, r * 0.08, paint(ACCENT_LT, a))
        c.restore()


class DematTank(Item):
    """A depository as a closed square tank seen from above with a slot: n paper certificates (manila slips) drop in
    one after another from t_drop and dissolve into its water (paper becomes a book entry: demat). DematTank(x, y, s,
    t_in, t_drop, n=4)"""
    z = 34

    def __init__(self, x, y, s, t_in, t_drop, n=4, pitch=0.28, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.t_drop, self.n, self.pitch = x, y, s, t_drop, n, pitch

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s - 300, self.y - self.s - 600, 2 * self.s + 600, 2 * self.s + 900)

    def cues(self):
        return [("drip", self.t_drop + k * self.pitch + 0.3, 0.2, {}) for k in range(min(2, self.n))] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        s = self.s
        O = skia.Rect.MakeXYWH(self.x - s / 2, self.y - s / 2, s, s)
        drop(c, O, 0.5 * a, 30, 16)
        c.drawRect(O, paint((176, 170, 158), a))
        I = O.makeInset(s * 0.11, s * 0.11)
        draw_water(c, I, t, a, 220.0, (8.0, 5.0))
        for k in range(self.n):
            t0 = self.t_drop + k * self.pitch
            u = ramp(t, t0, 0.35)
            if u <= 0:
                continue
            v = ramp(t, t0 + 0.35, 0.45)                                # dissolving
            if v >= 1:
                rr = 1.0 - ramp(t, t0 + 0.8, 0.6)
                if rr > 0:
                    c.drawCircle(self.x + (k - (self.n - 1) / 2) * s * 0.16, self.y, s * 0.12 * (1.6 - rr),
                                 paint((230, 250, 255), 0.5 * a * rr, stroke=8))
                continue
            sx = self.x + (k - (self.n - 1) / 2) * s * 0.16
            sy = (self.y - s * 1.05) + (s * 1.05) * ease_in_out(u)
            sw, sh = s * 0.42, s * 0.28
            R = skia.Rect.MakeXYWH(sx - sw / 2, sy - sh / 2, sw, sh)
            c.save(); c.rotate(-6 + 4 * k, sx, sy)
            c.drawRect(R, paint(MANILA, a * (1 - v)))
            c.drawRect(R, paint(MANILA_SH, a * (1 - v), stroke=4))
            for j in range(2):
                yy = R.top() + sh * (0.38 + 0.3 * j)
                c.drawLine(R.left() + sw * 0.14, yy, R.right() - sw * 0.14, yy, paint((170, 150, 110), a * (1 - v), stroke=8))
            c.restore()
        c.drawRect(O, paint((255, 246, 226), 0.35 * a, stroke=6))


class EndCap(Item):
    """A pipe branch's open end (a flange and the bore, water inside) on which a cap is screwed ON at t_cap: it slides in
    from the right, turning, and seats (the reverse of Stub's unscrewing). EndCap(x, y, r, t_in, t_cap)"""
    z = 34

    def __init__(self, x, y, r, t_in, t_cap, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.t_cap = x, y, r, t_cap

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 4, self.y - self.r * 3, self.r * 8, self.r * 6)

    def cues(self):
        return [("capon", self.t_cap, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + 40 * SH_DX, y + 40 * SH_DY, r * 1.40, paint(SH, 0.4 * a, blur=20))
        c.drawCircle(x, y, r * 1.40, paint((120, 118, 112), a))
        for k in range(6):
            ang = k * math.pi / 3
            c.drawCircle(x + math.cos(ang) * r * 1.18, y + math.sin(ang) * r * 1.18, r * 0.07, paint((70, 68, 64), a))
        c.drawCircle(x, y, r * 1.04, _vgrad(x - r, y - r, x + r, y + r, [(220, 222, 220), (150, 154, 156)], None, a))
        u = 1.0 - ease_in_out(ramp(t, self.t_cap, 0.8))                 # 1 = cap away, 0 = seated
        if u > 0.02:
            pth = skia.Path(); pth.addCircle(x, y, r * 0.86)
            draw_water(c, pth, t, a, 300.0, (40.0, 30.0))
        if t >= self.t_cap - 0.05:
            cx_, cy_ = x + u * r * 2.6, y - u * r * 0.4
            ca = a * ramp(t, self.t_cap - 0.05, 0.15)
            c.save(); c.translate(cx_, cy_); c.rotate(u * 200)
            c.drawCircle(18, 26, r * 0.98, paint(SH, 0.35 * ca * (0.4 + u), blur=12))
            c.drawCircle(0, 0, r * 0.98, _vgrad(-r, -r, r, r, [(206, 210, 210), (126, 132, 134)], None, ca))
            hexp = skia.Path()
            for k in range(6):
                ang = k * math.pi / 3 + math.pi / 6
                (hexp.moveTo if k == 0 else hexp.lineTo)(math.cos(ang) * r * 0.80, math.sin(ang) * r * 0.80)
            hexp.close()
            c.drawPath(hexp, paint((170, 174, 174), ca))
            c.drawPath(hexp, paint((90, 94, 96), ca, stroke=6))
            c.restore()


class TracePath(Item):
    """A dashed blue trace that draws along a polyline (pts[0] -> pts[-1]) over dur from t_in, with an arrowhead at its
    front: 'follow it back to where it comes from'. TracePath(pts, t_in, dur=1.0, width=14)"""
    z = 62

    def __init__(self, pts, t_in, dur=1.0, width=14, head=70, rgb=ACCENT_LT, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.dur, self.wd, self.head, self.rgb = pts, dur, width, head, rgb
        p = skia.Path(); p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        self.path = p
        xs, ys = [q[0] for q in pts], [q[1] for q in pts]
        self.R = skia.Rect.MakeLTRB(min(xs) - 200, min(ys) - 200, max(xs) + 200, max(ys) + 200)

    def bounds(self, res):
        return self.R

    def cues(self):
        return [("pencil", self.t_in, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        pp = partial_path(self.path, u)
        p = paint(self.rgb, a, stroke=self.wd); p.setPathEffect(skia.DashPathEffect.Make([46, 30], 0))
        c.drawPath(pp, p)
        m = skia.PathMeasure(pp, False)
        last = None
        while True:
            L_ = m.getLength()
            if L_ > 1:
                last = m.getPosTan(L_)
            if not m.nextContour():
                break
        if last:
            (pos, tan) = last
            th = math.atan2(tan.y(), tan.x()); h = self.head
            ex, ey = pos.x(), pos.y()
            q = skia.Path()
            q.moveTo(ex + math.cos(th) * h * 0.5, ey + math.sin(th) * h * 0.5)
            q.lineTo(ex + math.cos(th + 2.5) * h, ey + math.sin(th + 2.5) * h)
            q.lineTo(ex + math.cos(th - 2.5) * h, ey + math.sin(th - 2.5) * h)
            q.close()
            c.drawPath(q, paint(self.rgb, a))


class LiftSlip(Item):
    """A receipt slip (generic, ILLUSTRATION: a header word and grey rows) lying over a spot; at t_lift it slides up and
    aside to show what was behind it: a small steel box (backed=True) or an empty dashed patch of roof (backed=False).
    LiftSlip(x, y, w, h, t_in, t_lift, backed=True, text='RECEIPT')"""
    z = 40

    def __init__(self, x, y, w, h, t_in, t_lift, backed=True, text="RECEIPT", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_lift, self.backed, self.text = x, y, w, h, t_lift, backed, text

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 2, 2 * self.w, 3.5 * self.h)

    def cues(self):
        return [("paper", self.t_lift, 0.3, {})] if self.sfx else []

    def texts_for_check(self, res, t=0.0):
        u = ease_in_out(ramp(t or 0.0, self.t_lift, 0.6))
        return [(self.text, 74, "cond", (self.x + self.w * 0.35 * u, self.y - self.h * 0.95 * u - self.h * 0.26))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        B = skia.Rect.MakeXYWH(x - w * 0.36, y - h * 0.34, w * 0.72, h * 0.68)
        if self.backed:
            drop(c, B, 0.5 * a, 22, 10)
            c.drawRect(B, _vgrad(B.left(), B.top(), B.right(), B.bottom(), [(160, 168, 166), (98, 106, 106)], None, a))
            c.drawRect(B.makeInset(16, 16), paint((70, 76, 76), 0.7 * a, stroke=5))
            c.drawRoundRect(skia.Rect.MakeXYWH(x - 24, B.bottom() - 8, 48, 40), 8, 8, paint(BRASS, a))
        else:
            p = paint(CREAM, 0.55 * a, stroke=7); p.setPathEffect(skia.DashPathEffect.Make([26, 18], 0))
            c.drawRect(B, p)
        u = ease_in_out(ramp(t, self.t_lift, 0.6))
        sx, sy = x + w * 0.35 * u, y - h * 0.95 * u
        c.save(); c.translate(sx, sy); c.rotate(-2.0 + 5.0 * u)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        drop(c, R, (0.45 + 0.2 * u) * a, 26 + 30 * u, 14 + 10 * u)
        c.drawRect(R, paint(PAPER, a))
        c.drawRect(R, paint((150, 140, 120), 0.8 * a, stroke=4))
        draw_text(c, res, self.text, 0, -h * 0.26, 74, "cond", INK, a, 0.05, "center")
        for i in range(3):
            yy = -h * 0.02 + i * h * 0.15
            c.drawLine(-w * 0.36, yy, w * (0.36 - 0.14 * (i == 2)), yy, paint((176, 170, 156), a, stroke=10))
        c.restore()


class NarrowFlow(Item):
    """An open steel channel from x0 to x1 at y whose WATER WIDTH follows keys [(t, width)] (eased): the flow narrows
    but need not stop (risk reduced, not removed). NarrowFlow(x0, x1, y, inner, t_in, keys)"""
    z = 28

    def __init__(self, x0, x1, y, inner, t_in, keys, rim=24, speed=240.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.inner, self.keys, self.rim, self.speed = x0, x1, y, inner, sorted(keys), rim, speed

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - self.inner - 200, self.x1 + 200, self.y + self.inner + 200)

    def cues(self):
        return [("slide", k[0], 0.3, {}) for k in self.keys[1:]] if self.sfx else []

    def width(self, t):
        k = self.keys
        if t <= k[0][0]:
            return k[0][1]
        for (t0, w0), (t1, w1) in zip(k, k[1:]):
            if t <= t1:
                return w0 + (w1 - w0) * ease_in_out((t - t0) / max(1e-6, t1 - t0))
        return k[-1][1]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        hw = self.inner / 2
        O = skia.Rect.MakeLTRB(self.x0, self.y - hw - self.rim, self.x1, self.y + hw + self.rim)
        drop(c, O, 0.45 * a, 36, 16)
        c.drawRect(O, _vgrad(0, O.top(), 0, O.bottom(), [(196, 200, 200), (150, 156, 158), (110, 114, 116)], None, a))
        I = skia.Rect.MakeLTRB(self.x0 + self.rim, self.y - hw, self.x1 - self.rim, self.y + hw)
        c.drawRect(I, paint((44, 46, 48), a))
        wd = self.width(t)
        W_ = skia.Rect.MakeLTRB(I.left(), self.y - wd / 2, I.right(), self.y + wd / 2)
        draw_water(c, W_, t, a, 300.0, (-self.speed, 0.0))
        c.drawLine(O.left(), O.top() + 3, O.right(), O.top() + 3, paint((255, 250, 236), 0.5 * a, stroke=5))


class Halo(Item):
    """A soft water-blue glow over a world rect (centre x, y; w x h), rising at t_in over dur and falling back by t_down
    to `rest` (0 = gone); for far views: width is the glow's blur in world px. Halo(x, y, w, h, t_in, t_down, rest=0)"""
    z = 92

    def __init__(self, x, y, w, h, t_in, t_down, rest=0.0, dur=0.4, width=300.0, strength=0.9, t_out=None, z=None,
                 sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_down, self.rest, self.dur = x, y, w, h, t_down, rest, dur
        self.width, self.strength = width, strength

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 3 * self.width, self.y - self.h / 2 - 3 * self.width,
                                  self.w + 6 * self.width, self.h + 6 * self.width)

    def level(self, t):
        up = ease_in_out(ramp(t, self.t_in, self.dur))
        down = ease_in_out(ramp(t, self.t_down, 0.8))
        return up * (1 - down * (1 - self.rest))

    def draw(self, c, res, t):
        a = self.fade(t) * self.level(t) * self.strength
        if a <= 0.005:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRoundRect(R, self.width, self.width, paint(ACCENT, 0.45 * a, blur=self.width * 0.8))
        c.drawRoundRect(R, self.width * 0.6, self.width * 0.6, paint((200, 244, 255), 0.55 * a, stroke=self.width * 0.35,
                                                                     blur=self.width * 0.3))


class TubeGlow(Item):
    """A water-blue glow along a SensexTube's line (far views): it runs from month m0 to keyed month indices
    keys [(t, m)] (eased) and fades by t_down to `rest`. TubeGlow(tube, keys, t_down, width=420)"""
    z = 93

    def __init__(self, tube, keys, t_down, width=420.0, rest=0.0, t_out=None, z=None, sfx=False):
        super().__init__(keys[0][0], t_out, z, sfx)
        self.tube, self.keys, self.t_down, self.width, self.rest = tube, sorted(keys), t_down, width, rest

    def bounds(self, res):
        x0, y0, x1, y1 = self.tube.r
        return skia.Rect.MakeLTRB(x0 - 3 * self.width, y0 - 3 * self.width, x1 + 3 * self.width, y1 + 3 * self.width)

    def m_at(self, t):
        k = self.keys
        if t <= k[0][0]:
            return k[0][1]
        for (t0, m0), (t1, m1) in zip(k, k[1:]):
            if t <= t1:
                return m0 + (m1 - m0) * ease_in_out((t - t0) / max(1e-6, t1 - t0))
        return k[-1][1]

    def draw(self, c, res, t):
        up = ramp(t, self.keys[0][0], 0.25)
        down = ease_in_out(ramp(t, self.t_down, 1.0))
        a = self.fade(t) * up * (1 - down * (1 - self.rest))
        if a <= 0.005:
            return
        m = self.m_at(t)
        p = self.tube._path(max(self.tube.m0 + 0.05, m))
        c.drawPath(p, paint(ACCENT, 0.55 * a, stroke=self.width, blur=self.width * 0.5))
        c.drawPath(p, paint((210, 246, 255), 0.85 * a, stroke=self.width * 0.32, blur=self.width * 0.08))


class PathGlint(Item):
    """The finale's stream: a bright pulse runs along THE STREAM's whole path (every gutter, every downpipe) from t0 to
    t1 while the water already there brightens; far views (width in world px). `src` is the Stream or an object whose
    .stream is it (the film's ctx: the stream is built after the finale). PathGlint(src, t0, t1, width=360)"""
    z = 93

    def __init__(self, src, t0, t1, width=360.0, t_out=None, z=None, sfx=False):
        super().__init__(t0, t_out, z, sfx)
        self.src, self.t0, self.t1, self.width = src, t0, t1, width

    @property
    def stream(self):
        return getattr(self.src, "stream", None) or self.src

    def bounds(self, res):
        return self.stream.R

    def draw(self, c, res, t):
        st = self.stream
        if t < self.t0:
            return
        u = ease_in_out(ramp(t, self.t0, self.t1 - self.t0))
        s_end = st.s_at(t)
        s_head = s_end * u
        glow = ramp(t, self.t0, 0.5) * (1 - ease_in_out(ramp(t, self.t1, 1.2)))
        if glow <= 0.005:
            return
        path = skia.Path(); path.moveTo(*st.pts[0])
        for i in range(1, len(st.pts)):
            if st.cum[i] <= s_head:
                path.lineTo(*st.pts[i])
            else:
                path.lineTo(*st.point(s_head))
                break
        c.drawPath(path, paint(ACCENT, 0.40 * glow, stroke=self.width, blur=self.width * 0.45))
        c.drawPath(path, paint((210, 246, 255), 0.55 * glow, stroke=self.width * 0.30, blur=self.width * 0.10))
        hx, hy = st.point(s_head)
        c.drawCircle(hx, hy, self.width * 1.3, paint((230, 250, 255), 0.85 * glow, blur=self.width * 0.6))
