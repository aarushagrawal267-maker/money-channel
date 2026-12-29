

# ====================================================================== stage-1 items of THE RELAY

class DocPage(SpeechPage):
    """SpeechPage with its own paper weight: a printed page (a review, an order, a statement) as a RECREATION."""
    z = 30


class TierRow(Item):
    """THE UNIT: n steel tiffin tiers lying side by side on ONE scale (one tier = one stated unit, said on the station).
    (x, y) = LEFT edge, vertical centre. n may be fractional (the last tier cut to its fraction); ghost = how many more
    tiers to draw as pale dashed outlines after them ('up to'). lit = [(k0, k1, t)]: tiers k0..k1-1 painted with the
    accent band from t (0.06 s apart). TierRow(x, y, n, t_in, ghost=0, w=160, h=260, gap=14, lit=())"""
    z = 26

    def __init__(self, x, y, n, t_in, ghost=0, w=160.0, h=260.0, gap=14.0, lit=(), t_out=None, z=None, sfx=True, rise=0.04):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.ghost, self.w, self.h, self.gap = x, y, n, ghost, w, h, gap
        self.lit, self.rise = list(lit), rise

    def x_at(self, k):
        """left edge x of tier k (k may be fractional)"""
        return self.x + k * (self.w + self.gap)

    def width(self, n=None):
        n = self.n + self.ghost if n is None else n
        return n * (self.w + self.gap) - self.gap

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 100, self.y - self.h, self.width() + 200, self.h * 2)

    def cues(self):
        return [("tick", t, 0.3, {}) for (_, _, t) in self.lit] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t_in - 0.01:
            return
        full = int(math.floor(self.n + 1e-9))
        frac = self.n - full
        tot = full + (1 if frac > 1e-6 else 0)
        for k in range(tot):
            u = ease_out_cubic(ramp(t, self.t_in + k * self.rise, 0.25))
            if u <= 0:
                continue
            lit = 0.0
            for (k0, k1, tl) in self.lit:
                if k0 <= k < k1:
                    lit = max(lit, ramp(t, tl + (k - k0) * 0.06, 0.2))
            cut = frac if (k == full and frac > 1e-6) else 1.0
            draw_tier(c, self.x_at(k) + self.w / 2, self.y + (1 - u) * 60, self.w, self.h, a * u, lit, cut=cut)
        for g in range(self.ghost):
            k = tot + g
            u = ramp(t, self.t_in + k * self.rise, 0.25)
            if u > 0:
                draw_tier(c, self.x_at(k) + self.w / 2, self.y, self.w, self.h, a * u, ghost=True)


class Courier(Item):
    """THE ORDER on its way: one steel tiffin carrier (draw_tiffin) travelling the relay. keys = [(t, x, y), ...] sorted:
    between two keys at the same place it waits; between two different places it slides (eased) along the straight
    line, a soft dust trail behind it. tags = [(t, text)]: the code painted on its middle tier changes at t (the relay
    re-codes it at every hand-off). Courier(keys, tags=(), s=0.8, t_in=None)"""
    z = 48

    def __init__(self, keys, tags=(), s=0.8, t_in=None, t_out=None, z=None, sfx=True):
        keys = sorted(keys)
        super().__init__(keys[0][0] if t_in is None else t_in, t_out, z, sfx)
        self.keys, self.tags, self.s = keys, sorted(tags), s

    def pos(self, t):
        K = self.keys
        if t <= K[0][0]:
            return K[0][1], K[0][2], 0.0
        for (t0, x0, y0), (t1, x1, y1) in zip(K, K[1:]):
            if t0 <= t <= t1:
                if abs(x1 - x0) + abs(y1 - y0) < 1:
                    return x0, y0, 0.0
                u = ease_in_out((t - t0) / max(1e-6, t1 - t0))
                return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, math.sin(math.pi * u)
        return K[-1][1], K[-1][2], 0.0

    def bounds(self, res):
        xs = [k[1] for k in self.keys]; ys = [k[2] for k in self.keys]
        return skia.Rect.MakeLTRB(min(xs) - 900, min(ys) - 600, max(xs) + 900, max(ys) + 600)

    def cues(self):
        out = []
        if self.sfx:
            for (t0, x0, y0), (t1, x1, y1) in zip(self.keys, self.keys[1:]):
                if abs(x1 - x0) + abs(y1 - y0) > 1 and t1 - t0 > 0.3:
                    out.append(("slide", t0, 0.25, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, mv = self.pos(t)
        if mv > 0.05:
            # direction of travel: a short dust trail
            x2, y2, _ = self.pos(t - 0.12)
            dx, dy = x - x2, y - y2
            d = math.hypot(dx, dy) or 1.0
            for i in range(4):
                c.drawCircle(x - dx / d * (500 + i * 160), y - dy / d * (500 + i * 160) + 120, 110 - i * 18,
                             paint((236, 220, 190), 0.10 * mv * a, blur=40))
        code = ""
        for (tt, txt) in self.tags:
            if t >= tt:
                code = txt
        draw_tiffin(c, x, y - 40 * mv, self.s, a, code=code, res=res)


def _card(c, R, a, lit, edge=True):
    c.drawRect(R.makeOffset(14, 20), paint((10, 14, 14), 0.30 * a, blur=14))
    c.drawRect(R, paint(_mix((226, 224, 216), PAPER, lit), a))
    c.drawRect(R.makeInset(14, 14), paint(_mix((190, 190, 184), (120, 110, 96), lit), 0.6 * a, stroke=4))
    if edge and lit > 0:
        c.drawRect(skia.Rect.MakeXYWH(R.left(), R.top(), 30, R.height()), paint(ACCENT, a * lit))


class Plate(Item):
    """A printed card laid out pale on the tray from t_in and lit at lit_t (an orange edge, dark type): a title and up to
    two sub lines (subs stay hidden until lit, so nothing is read early). num = a small numeral roundel at the left.
    (x, y) = centre. Plate(x, y, w, h, t_in, lit_t, title, subs=(), size=None, sub_size=None, num=None, align='left')"""
    z = 28

    def __init__(self, x, y, w, h, t_in, lit_t, title, subs=(), size=None, sub_size=None, num=None, align="left",
                 t_out=None, z=None, sfx=True, edge=True, title_font="cond", subs_early=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.title = x, y, w, h, lit_t, title
        self.subs, self.num, self.align, self.edge = list(subs), num, align, edge
        self.size = size or h * 0.36
        self.sub_size = sub_size or max(80, self.size * 0.62)
        self.title_font, self.subs_early = title_font, subs_early

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 2, self.w * 2, self.h * 4)

    def cues(self):
        return [("pop", self.lit_t, 0.35, {})] if (self.sfx and self.lit_t is not None) else []

    def _tx(self):
        return -self.w / 2 + (self.h * 0.95 if self.num else 90)

    def _layout(self, res):
        wmax = self.w / 2 - self._tx() - 60
        s0 = min(self.size, kit.fit(res, self.title, wmax, self.title_font, 0.04))
        ss = [min(self.sub_size, kit.fit(res, s, wmax, "cond", 0.05)) for s in self.subs]
        n = len(self.subs)
        tot = s0 + sum(s * 1.35 for s in ss)
        y0 = -tot / 2 + s0 * 0.86
        ys = [y0]
        yy = y0
        for s in ss:
            yy += s * 1.38
            ys.append(yy)
        return s0, ss, ys

    def texts_for_check(self, res):
        s0, ss, ys = self._layout(res)
        out = []
        w = kit.text_width(res, self.title, s0, self.title_font, 0.04)
        out.append((self.title, s0, self.title_font, (self.x + self._tx() + w / 2, self.y + ys[0])))
        for s, sz, yb in zip(self.subs, ss, ys[1:]):
            w = kit.text_width(res, s, sz, "cond", 0.05)
            out.append((s, sz, "cond", (self.x + self._tx() + w / 2, self.y + yb)))
        if self.num:
            out.append((self.num, self.h * 0.5, "sten", (self.x - self.w / 2 + self.h * 0.5, self.y + self.h * 0.17)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        c.save(); c.translate(self.x, self.y)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        _card(c, R, a, v, self.edge)
        s0, ss, ys = self._layout(res)
        tx = self._tx()
        if self.num:
            cx_ = -self.w / 2 + self.h * 0.5
            c.drawCircle(cx_, 0, self.h * 0.34, paint(_mix((206, 204, 198), ACCENT, v), a))
            draw_text(c, res, self.num, cx_, self.h * 0.17, self.h * 0.46, "sten", _mix((150, 148, 140), (255, 250, 244), v), a, 0.0, "center")
        draw_text(c, res, self.title, tx, ys[0], s0, self.title_font, _mix((168, 168, 162), INK, v), a, 0.04, "left")
        for s, sz, yb in zip(self.subs, ss, ys[1:]):
            sv = 1.0 if self.subs_early else v
            if sv > 0:
                draw_text(c, res, s, tx, yb, sz, "cond", MUTE, a * sv, 0.05, "left")
        c.restore()


class Phone(Item):
    """A GENERIC phone lying on the tray with an order ticket on its screen (no real app, no brand): a plain header bar,
    the side (BUY), the amount, a LIMIT | MARKET switch, an orange BUY button. tap_t: a finger tap ripples on the button;
    sent_t: the button turns to SENT. (x, y) = centre. Phone(x, y, w, h, t_in, amount='₹10,000', tap_t=None, sent_t=None,
    mode_t=())  mode_t = [(t, 'LIMIT' | 'MARKET')] lights one side of the switch from t."""
    z = 30

    def __init__(self, x, y, w, h, t_in, amount="₹10,000", tap_t=None, sent_t=None, mode_t=(), t_out=None, z=None, sfx=True,
                 sent_text="SENT"):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.amount = x, y, w, h, amount
        self.tap_t, self.sent_t, self.mode_t, self.sent_text = tap_t, sent_t, sorted(mode_t), sent_text

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        out = []
        if self.sfx and self.tap_t is not None:
            out.append(("click", self.tap_t, 0.4, {}))
        return out

    def button_xy(self):
        return self.x, self.y + self.h * 0.30

    def texts_for_check(self, res):
        S = self._S()
        return [("BUY", self.w * 0.16, "cond", (self.x, S.top() + self.h * 0.20)),
                (self.amount, self.w * 0.19, "fig", (self.x, S.top() + self.h * 0.36)),
                ("LIMIT", self.w * 0.10, "cond", (self.x - self.w * 0.20, S.top() + self.h * 0.50)),
                ("MARKET", self.w * 0.10, "cond", (self.x + self.w * 0.20, S.top() + self.h * 0.50))]

    def _S(self):
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        return R.makeInset(self.w * 0.06, self.w * 0.06)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        S = draw_phone(c, self.x, self.y, self.w, self.h, a)
        w, h = self.w, self.h
        c.drawRect(skia.Rect.MakeLTRB(S.left(), S.top() + h * 0.02, S.right(), S.top() + h * 0.09), paint((214, 216, 214), a))
        for i in range(3):
            c.drawRoundRect(skia.Rect.MakeXYWH(S.left() + w * 0.08 + i * w * 0.10, S.top() + h * 0.045, w * 0.07, h * 0.02), 8, 8,
                            paint((170, 172, 170), a))
        draw_text(c, res, "BUY", self.x, S.top() + h * 0.20, w * 0.16, "cond", INK, a, 0.08, "center")
        draw_text(c, res, self.amount, self.x, S.top() + h * 0.36, w * 0.19, "fig", INK, a, 0.0, "center")
        c.drawLine(S.left() + w * 0.12, S.top() + h * 0.385, S.right() - w * 0.12, S.top() + h * 0.385, paint(GHOST, a, stroke=6))
        mode = None
        for (tm, m) in self.mode_t:
            if t >= tm:
                mode = (m, tm)
        sw = skia.Rect.MakeLTRB(S.left() + w * 0.08, S.top() + h * 0.445, S.right() - w * 0.08, S.top() + h * 0.525)
        c.drawRoundRect(sw, 30, 30, paint((222, 222, 218), a))
        for side, lab in ((-1, "LIMIT"), (1, "MARKET")):
            half = skia.Rect.MakeLTRB(sw.left() if side < 0 else sw.centerX(), sw.top(), sw.centerX() if side < 0 else sw.right(), sw.bottom())
            on = mode is not None and mode[0] == lab
            if on:
                u = ramp(t, mode[1], 0.25)
                c.drawRoundRect(half.makeInset(8, 8), 26, 26, paint(INK, a * u))
            col = (250, 250, 248) if on else (110, 112, 112)
            draw_text(c, res, lab, half.centerX(), S.top() + h * 0.50, w * 0.10, "cond", col, a, 0.06, "center")
        bx, by = self.button_xy()
        B = skia.Rect.MakeXYWH(S.left() + w * 0.10, by - h * 0.06, S.width() - w * 0.20, h * 0.12)
        sent = self.sent_t is not None and t >= self.sent_t
        c.drawRoundRect(B, 40, 40, paint(_shade(ACCENT, 0.75) if sent else ACCENT, a))
        draw_text(c, res, self.sent_text if sent else "BUY", bx, by + w * 0.045, w * 0.13, "cond", (255, 250, 244), a, 0.08, "center")
        if self.tap_t is not None:
            u = ramp(t, self.tap_t, 0.7)
            if 0 < u < 1:
                c.drawCircle(bx + w * 0.12, by, w * (0.08 + 0.3 * u), paint((40, 40, 40), 0.35 * (1 - u) * a, stroke=10))
                c.drawCircle(bx + w * 0.12, by, w * 0.06, paint((40, 40, 40), 0.25 * (1 - u) * a))


class Clock(Item):
    """A round steel wall clock lying on the tray (from above): a cream dial, twelve ticks, two hands. The hands show
    hm0 (hours, minutes) and, if hm1 is given, turn to it between t0 and t1. (x, y) = centre, r = radius.
    Clock(x, y, r, t_in, hm0=(8, 55), hm1=None, t0=None, t1=None, label=None)"""
    z = 28

    def __init__(self, x, y, r, t_in, hm0=(8, 55), hm1=None, t0=None, t1=None, t_out=None, z=None, sfx=True, lit_t=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.hm0, self.hm1, self.t0, self.t1, self.lit_t = x, y, r, hm0, hm1, t0, t1, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 1.5, self.y - self.r * 1.5, self.r * 3, self.r * 3)

    def cues(self):
        return [("tick", self.t0, 0.3, {})] if (self.sfx and self.t0 is not None) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + 26, y + 38, r * 1.06, paint((10, 14, 14), 0.40 * a, blur=26))
        c.drawCircle(x, y, r * 1.06, _vgrad(x - r, y - r, x + r, y + r, [STEEL_HI, (180, 184, 188), (110, 116, 120)], None, a))
        c.drawCircle(x, y, r * 0.95, paint((250, 246, 236), a))
        for i in range(12):
            ang = i / 12 * 2 * math.pi
            r0 = r * (0.78 if i % 3 == 0 else 0.84)
            c.drawLine(x + math.sin(ang) * r0, y - math.cos(ang) * r0, x + math.sin(ang) * r * 0.90, y - math.cos(ang) * r * 0.90,
                       paint(INK, a, stroke=r * (0.05 if i % 3 == 0 else 0.025)))
        hm = self.hm0
        mins = hm[0] * 60 + hm[1]
        if self.hm1 is not None and self.t0 is not None:
            m1 = self.hm1[0] * 60 + self.hm1[1]
            mins = mins + (m1 - mins) * ease_in_out(ramp(t, self.t0, max(0.05, self.t1 - self.t0)))
        ah = (mins / 60.0) / 12 * 2 * math.pi
        am = (mins % 60) / 60 * 2 * math.pi
        hp = paint(INK, a, stroke=r * 0.07); hp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x, y, x + math.sin(ah) * r * 0.48, y - math.cos(ah) * r * 0.48, hp)
        mp = paint(ACCENT if (self.lit_t is not None and t >= self.lit_t) else INK, a, stroke=r * 0.045); mp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x, y, x + math.sin(am) * r * 0.74, y - math.cos(am) * r * 0.74, mp)
        c.drawCircle(x, y, r * 0.06, paint(ACCENT, a))


class DayStrip(Item):
    """The trading day on ONE scale: a strip from 9:00 to 15:30 (true scale), the pre-open (9:00-9:15) a sliver at the
    left, magnified in a callout above it (orders in 9:00-9:10, match 9:10-9:12, buffer 9:12-9:15), the normal market
    filling the rest. (x, y) = left end, centre; w = full width. Lit parts: pre_t (the sliver + callout), norm_t (the
    rest). DayStrip(x, y, w, t_in, pre_t, norm_t, h=150)"""
    z = 26

    def __init__(self, x, y, w, t_in, pre_t, norm_t, h=150.0, callout_w=1500.0, labels=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.pre_t, self.norm_t, self.cw = x, y, w, h, pre_t, norm_t, callout_w
        self.labels = labels or ("ORDERS IN", "MATCH", "BUFFER")

    def px(self, hh, mm):
        return self.x + self.w * ((hh * 60 + mm) - 540) / 390.0

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - 1200, self.w + 600, 1600)

    def cues(self):
        return [("tick", self.pre_t, 0.3, {}), ("tick", self.norm_t, 0.3, {})] if self.sfx else []

    def callout(self):
        """(x0, y0, x1, y1) of the magnified pre-open strip"""
        return self.x, self.y - 640, self.x + self.cw, self.y - 640 + self.h

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        R = skia.Rect.MakeXYWH(x, y - h / 2, w, h)
        c.drawRect(R.makeOffset(10, 16), paint((10, 14, 14), 0.25 * a, blur=10))
        c.drawRect(R, paint((226, 226, 222), a))
        x15 = self.px(9, 15)
        u = ramp(t, self.norm_t, 0.6)
        if u > 0:
            c.drawRect(skia.Rect.MakeLTRB(x15, y - h / 2, x15 + (x + w - x15) * u, y + h / 2), paint(INK, 0.85 * a))
        v = ramp(t, self.pre_t, 0.3)
        c.drawRect(skia.Rect.MakeLTRB(x, y - h / 2, x15, y + h / 2), paint(_mix(GHOST, ACCENT, v), a))
        c.drawRect(R, paint((110, 114, 118), 0.8 * a, stroke=5))
        # the hour ticks along the bottom edge
        for hh in range(9, 16):
            xx = self.px(hh, 0)
            c.drawLine(xx, y + h / 2, xx, y + h / 2 + 50, paint(MUTE, a, stroke=6))
        # the callout: the 15 minutes, magnified
        if v > 0:
            X0, Y0, X1, Y1 = self.callout()
            cw = X1 - X0
            p = skia.Path(); p.moveTo(x, y - h / 2); p.lineTo(X0, Y1); p.moveTo(x15, y - h / 2); p.lineTo(X1, Y1)
            c.drawPath(p, paint(ACCENT, 0.7 * a * v, stroke=6))
            parts = ((0, 10, 1.0), (10, 12, 0.72), (12, 15, 0.45))
            for i, (m0, m1, al) in enumerate(parts):
                rr = skia.Rect.MakeLTRB(X0 + cw * m0 / 15, Y0, X0 + cw * m1 / 15 - 8, Y1)
                c.drawRect(rr, paint(ACCENT, al * a * v))
