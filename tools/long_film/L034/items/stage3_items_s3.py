# COPY of items.py's stage-3 items section (items.py is the source)
# ====================================================================== stage-3 items (chapters IV-V: the vault, the bill)

class Locker(Item):
    """A GENERIC steel locker cabinet lying on its back on the tray (doors face the camera; no brand, no real vault).
    (x, y) = centre, w x h. band = (height, text): a top band with a printed label. doors = [(dx, dy, dw, dh)] door
    rects (centre offsets from the cabinet's centre); each door has a blank brass number plate, a handle and vent slits.
    open_k / open_t: that door swings open about its LEFT hinge (to ~100 deg: the leaf ends as a thin strip at the hinge)
    and the dark felt inside shows (self.inner(k): the world rect of a compartment). card = (cx, cy, w, h, text, lit_t): a
    brass card holder on the frame with a cream name card (hand font), lit orange at lit_t. lit = [t]: an orange outline.
    Locker(x, y, w, h, t_in, doors, band=None, open_k=None, open_t=None, card=None, lit=())"""
    z = 27

    def __init__(self, x, y, w, h, t_in, doors, band=None, open_k=None, open_t=None, card=None, lit=(), t_out=None, z=None,
                 sfx=True, band_size=84):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.doors, self.band = x, y, w, h, list(doors), band
        self.open_k, self.open_t, self.card, self.lit, self.band_size = open_k, open_t, card, list(lit), band_size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        out = []
        if self.sfx and self.open_t is not None:
            out.append(("click", self.open_t - 0.05, 0.3, {}))
            out.append(("slide", self.open_t + 0.05, 0.25, {}))
        return out

    def inner(self, k):
        dx, dy, dw, dh = self.doors[k]
        return skia.Rect.MakeXYWH(self.x + dx - dw / 2 + 18, self.y + dy - dh / 2 + 18, dw - 36, dh - 36)

    def _band_y(self):
        return self.y - self.h / 2 + self.band[0] / 2 + 10 if self.band else None

    def texts_for_check(self, res, t=None):
        out = []
        if self.band and self.band[1]:
            out.append((self.band[1], self.band_size, "cond", (self.x, self._band_y() + self.band_size * 0.34)))
        if self.card:
            cx, cy, cw, ch, txt, _lt = self.card
            out.append((txt, ch * 0.52, "hand", (cx, cy + ch * 0.20)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        c.drawRoundRect(R.makeOffset(40, 56), 34, 34, paint((10, 14, 14), 0.42 * a, blur=28))
        c.drawRoundRect(R, 34, 34, _vgrad(R.left(), R.top(), R.right(), R.bottom(),
                                          [(196, 202, 206), (150, 156, 162), (104, 110, 116)], [0, 0.5, 1], a))
        c.drawRoundRect(R, 34, 34, paint((52, 56, 60), 0.85 * a, stroke=8))
        c.drawRoundRect(R.makeInset(16, 16), 24, 24, paint((255, 255, 255), 0.25 * a, stroke=5))
        if self.band:
            bh, txt = self.band
            B = skia.Rect.MakeXYWH(R.left() + 40, R.top() + 18, w - 80, bh - 16)
            pp = skia.Paint(); pp.setAlphaf(a)
            _tile(c, paper_tex(), B, 700.0, pp, off=(B.left(), B.top()))
            c.drawRect(B, paint((150, 140, 120), 0.6 * a, stroke=4))
            if txt:
                draw_text(c, res, txt, x, self._band_y() + self.band_size * 0.34, self.band_size, "cond", INK, a, 0.06, "center")
        for k, (dx, dy, dw, dh) in enumerate(self.doors):
            D = skia.Rect.MakeXYWH(x + dx - dw / 2, y + dy - dh / 2, dw, dh)
            ang = 0.0
            if k == self.open_k and self.open_t is not None:
                ang = 96.0 * ease_in_out(ramp(t, self.open_t, 0.55))
            if ang > 0:                                              # the compartment: dark felt, a lit rim
                I = D.makeInset(14, 14)
                c.drawRect(I, paint((30, 32, 38), a))
                c.drawRect(I, paint((10, 12, 16), 0.8 * a, stroke=16, blur=8))
                c.drawRect(I, paint(ACCENT, 0.9 * a * ramp(t, self.open_t + 0.3, 0.3), stroke=8))
            cosv = math.cos(math.radians(ang))
            if ang < 90:
                L = skia.Rect.MakeLTRB(D.left(), D.top(), D.left() + dw * cosv, D.bottom())
                if L.width() > 3:
                    c.drawRect(L.makeOffset(10, 14), paint((10, 14, 14), 0.25 * a, blur=8))
                    c.drawRect(L, _vgrad(L.left(), L.top(), L.right(), L.bottom(),
                                         [(226, 230, 232), (182, 188, 192), (138, 144, 150)], [0, 0.5, 1], a))
                    c.drawRect(L, paint((70, 74, 78), 0.8 * a, stroke=5))
                    if ang < 30:
                        u = 1.0
                        for i in range(4):                           # vent slits near the top
                            yy = D.top() + 34 + i * 20
                            c.drawLine(D.left() + dw * 0.18, yy, D.left() + dw * 0.18 + dw * 0.3 * u, yy,
                                       paint((90, 96, 100), 0.7 * a, stroke=6))
                        P = skia.Rect.MakeXYWH(D.centerX() - dw * 0.09, D.bottom() - dh * 0.32, dw * 0.18, dh * 0.14)
                        c.drawRoundRect(P, 8, 8, _vgrad(P.left(), P.top(), P.right(), P.bottom(),
                                                        [(250, 226, 150), (198, 156, 70), (130, 92, 34)], None, a))
                        c.drawRoundRect(skia.Rect.MakeXYWH(D.right() - dw * 0.10, D.centerY() - dh * 0.14, dw * 0.035, dh * 0.28), 10, 10,
                                        paint((50, 54, 58), 0.9 * a))
            else:
                Lr = skia.Rect.MakeLTRB(D.left() + dw * cosv, D.top(), D.left(), D.bottom())
                if Lr.width() > 3:
                    c.drawRect(Lr.makeOffset(-8, 12), paint((10, 14, 14), 0.3 * a, blur=10))
                    c.drawRect(Lr, _vgrad(Lr.left(), Lr.top(), Lr.right(), Lr.bottom(), [(150, 156, 162), (196, 200, 204)], [0, 1], a))
                    c.drawRect(Lr, paint((70, 74, 78), 0.8 * a, stroke=4))
        if self.card:
            cx, cy, cw, ch, txt, lt = self.card
            v = ramp(t, lt, 0.3) if lt is not None else 1.0
            H = skia.Rect.MakeXYWH(cx - cw / 2 - 20, cy - ch / 2 - 16, cw + 40, ch + 32)
            c.drawRoundRect(H, 12, 12, _vgrad(H.left(), H.top(), H.right(), H.bottom(),
                                              [(250, 226, 150), (198, 156, 70), (130, 92, 34)], None, a))
            K = skia.Rect.MakeXYWH(cx - cw / 2, cy - ch / 2, cw, ch)
            c.drawRect(K, paint(_mix((232, 226, 210), PAPER, v), a))
            if v > 0:
                c.drawRect(K.makeOutset(10, 10), paint(ACCENT, a * v, stroke=10))
            draw_text(c, res, txt, cx, cy + ch * 0.20, ch * 0.52, "hand", _mix((150, 146, 138), INK, v), a, 0.0, "center")
        lv = 0.0
        for tl in self.lit:
            lv = max(lv, ramp(t, tl, 0.3))
        if lv > 0:
            c.drawRoundRect(R.makeOutset(12, 12), 44, 44, paint(ACCENT, a * lv, stroke=14))


class Certificate(Item):
    """A GENERIC paper share certificate (an ILLUSTRATION: no company, no real design): an engraved double border with a
    looped pattern, a title, blank ruled lines, an empty seal and two signature scribbles. tear_t: its bottom-right corner
    tears off along a jagged line and drifts a little (mutilation). (x, y) = centre. Certificate(x, y, w, h, t_in, title,
    tear_t=None, rot=0)"""
    z = 29

    def __init__(self, x, y, w, h, t_in, title, tear_t=None, rot=0.0, t_out=None, z=None, sfx=True, title_size=96):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.title, self.tear_t, self.rot = x, y, w, h, title, tear_t, rot
        self.ts = title_size

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - m, self.y - m, 2 * m, 2 * m)

    def cues(self):
        return [("slide", self.tear_t, 0.3, {})] if (self.sfx and self.tear_t is not None) else []

    def texts_for_check(self, res, t=None):
        return [(self.title, self.ts, "serifb", (self.x, self.y - self.h / 2 + self.h * 0.24))]

    def _tear(self):
        """the corner polygon (local coords): from a point on the bottom edge up to a point on the right edge, jagged"""
        w, h = self.w, self.h
        x0, y0 = w / 2 - w * 0.30, h / 2                 # on the bottom edge
        x1, y1 = w / 2, h / 2 - h * 0.34                 # on the right edge
        pts = [(x0, y0)]
        n = 9
        for i in range(1, n):
            u = i / n
            jx = (_hash(i * 3.1) - 0.5) * 34
            jy = (_hash(i * 5.7) - 0.5) * 34
            pts.append((x0 + (x1 - x0) * u + jx, y0 + (y1 - y0) * u + jy))
        pts.append((x1, y1))
        return pts

    def _body(self, c, res, a, R):
        w, h = self.w, self.h
        c.drawRect(R.makeOffset(18, 28), paint((0, 0, 0), 0.32 * a, blur=22))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((236, 226, 196), 0.35 * a))
        ink = (104, 88, 62)
        B1 = R.makeInset(34, 34); B2 = R.makeInset(70, 70)
        c.drawRect(B1, paint(ink, 0.8 * a, stroke=6))
        c.drawRect(B2, paint(ink, 0.7 * a, stroke=4))
        loop = paint(ink, 0.45 * a, stroke=3)                          # the looped band between the two rules
        step = 36.0
        xx = B1.left() + 18
        while xx < B1.right() - 18:
            for yy in (B1.top() + 18, B1.bottom() - 18):
                c.drawCircle(xx, yy, 16, loop)
            xx += step
        yy = B1.top() + 18 + step
        while yy < B1.bottom() - 18 - step / 2:
            for xx2 in (B1.left() + 18, B1.right() - 18):
                c.drawCircle(xx2, yy, 16, loop)
            yy += step
        draw_text(c, res, self.title, 0, -h / 2 + h * 0.24, self.ts, "serifb", (70, 56, 36), a, 0.08, "center")
        c.drawLine(-w * 0.30, -h / 2 + h * 0.29, w * 0.30, -h / 2 + h * 0.29, paint(ink, 0.6 * a, stroke=4))
        for i, (l0, l1) in enumerate(((-0.36, 0.36), (-0.36, 0.20), (-0.36, 0.30))):   # blank ruled lines (no words)
            yy = -h / 2 + h * (0.42 + i * 0.12)
            dl = paint(ink, 0.55 * a, stroke=4); dl.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
            c.drawLine(w * l0, yy, w * l1, yy, dl)
            c.drawRoundRect(skia.Rect.MakeLTRB(w * l0, yy - h * 0.06, w * l0 + w * 0.16, yy - h * 0.025), 6, 6,
                            paint((200, 188, 160), 0.9 * a))
        sx, sy = -w * 0.30, h / 2 - h * 0.20                            # the empty seal
        c.drawCircle(sx, sy, h * 0.11, paint(ink, 0.55 * a, stroke=5))
        c.drawCircle(sx, sy, h * 0.085, paint(ink, 0.35 * a, stroke=3))
        for k in range(24):
            an = k / 24 * 2 * math.pi
            c.drawLine(sx + math.cos(an) * h * 0.09, sy + math.sin(an) * h * 0.09, sx + math.cos(an) * h * 0.105,
                       sy + math.sin(an) * h * 0.105, paint(ink, 0.4 * a, stroke=3))
        for j in range(2):                                              # two signature scribbles over a rule
            base_x = w * 0.04
            base_y = h / 2 - h * (0.30 if j == 0 else 0.16)
            p = skia.Path()
            p.moveTo(base_x, base_y)
            for i in range(10):
                p.quadTo(base_x + w * 0.012 * (2 * i + 1), base_y - h * 0.05 * (1 if i % 2 == 0 else -0.6),
                         base_x + w * 0.012 * (2 * i + 2), base_y)
            c.drawPath(p, paint((46, 52, 80), 0.65 * a, stroke=4))
            c.drawLine(base_x, base_y + h * 0.03, base_x + w * 0.26, base_y + h * 0.03, paint(ink, 0.5 * a, stroke=3))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        pts = self._tear()
        torn = self.tear_t is not None and t >= self.tear_t
        if not torn:
            self._body(c, res, a, R)
        else:
            u = ease_out_cubic(ramp(t, self.tear_t, 0.5))
            main = skia.Path(); main.moveTo(-w / 2, -h / 2); main.lineTo(w / 2, -h / 2); main.lineTo(*pts[-1])
            for p_ in reversed(pts[1:-1]):
                main.lineTo(*p_)
            main.lineTo(*pts[0]); main.lineTo(-w / 2, h / 2); main.close()
            c.save(); c.clipPath(main, skia.ClipOp.kIntersect, True); self._body(c, res, a, R); c.restore()
            corner = skia.Path(); corner.moveTo(*pts[0])
            for p_ in pts[1:]:
                corner.lineTo(*p_)
            corner.lineTo(w / 2, h / 2); corner.close()
            gx = (sum(p_[0] for p_ in pts) + w / 2) / (len(pts) + 1)     # turn the piece about its own centre
            gy = (sum(p_[1] for p_ in pts) + h / 2) / (len(pts) + 1)
            c.save(); c.translate(gx + 40 * u, gy + 6 * u); c.rotate(8 * u); c.translate(-gx, -gy)
            c.save(); c.clipPath(corner, skia.ClipOp.kIntersect, True); self._body(c, res, a, R); c.restore()
            c.drawPath(corner, paint((250, 246, 232), 0.9 * a, stroke=5))
            c.restore()
            edge = skia.Path(); edge.moveTo(*pts[0])
            for p_ in pts[1:]:
                edge.lineTo(*p_)
            c.drawPath(edge, paint((250, 246, 232), 0.9 * a, stroke=6))
        c.restore()


class WindowPhone(Item):
    """A GENERIC phone (no real app, no brand) whose screen is a WINDOW: a plain header (title), then a window frame
    (four panes) through which a small drawing of the locker compartment shows, the order's carrier inside. win_t: the
    window frame lights orange (the app is a window onto the account). (x, y) = centre.
    WindowPhone(x, y, w, h, t_in, win_t, title='HOLDINGS')"""
    z = 30

    def __init__(self, x, y, w, h, t_in, win_t, title="HOLDINGS", t_out=None, z=None, sfx=True, title_size=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.win_t, self.title = x, y, w, h, win_t, title
        self.ts = title_size or w * 0.15

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pop", self.win_t, 0.35, {})] if self.sfx else []

    def _S(self):
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        return R.makeInset(self.w * 0.06, self.w * 0.06)

    def win_rect(self):
        S = self._S()
        return skia.Rect.MakeLTRB(S.left() + self.w * 0.07, S.top() + self.h * 0.17, S.right() - self.w * 0.07, S.bottom() - self.h * 0.12)

    def texts_for_check(self, res, t=None):
        S = self._S()
        return [(self.title, self.ts, "cond", (self.x, S.top() + self.h * 0.115))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        S = draw_phone(c, self.x, self.y, self.w, self.h, a)
        w, h = self.w, self.h
        c.drawRect(skia.Rect.MakeLTRB(S.left(), S.top() + h * 0.02, S.right(), S.top() + h * 0.045), paint((214, 216, 214), a))
        draw_text(c, res, self.title, self.x, S.top() + h * 0.115, self.ts, "cond", INK, a, 0.08, "center")
        Wn = self.win_rect()
        # the view: the compartment (dark felt, an orange rim) with the carrier inside, seen through the window
        c.drawRect(Wn, paint((204, 208, 210), a))
        I = Wn.makeInset(w * 0.06, h * 0.08)
        c.drawRect(I, paint((30, 32, 38), a))
        c.drawRect(I, paint(ACCENT, 0.9 * a, stroke=6))
        s = min(I.width() * 0.8 / 900.0, I.height() * 0.6 / 380.0)
        draw_tiffin(c, I.centerX() - 20 * s, I.centerY(), s, a)
        v = ramp(t, self.win_t, 0.3)
        fr = _mix((96, 70, 44), ACCENT, v)                             # the window frame and its cross bars
        c.drawRect(Wn, paint(fr, a, stroke=w * 0.045))
        c.drawLine(Wn.centerX(), Wn.top(), Wn.centerX(), Wn.bottom(), paint(fr, a, stroke=w * 0.03))
        c.drawLine(Wn.left(), Wn.centerY(), Wn.right(), Wn.centerY(), paint(fr, a, stroke=w * 0.03))
        c.drawRect(Wn, paint((255, 255, 255), 0.10 * a))                # glass
        gl = skia.Path(); gl.moveTo(Wn.left() + w * 0.05, Wn.top()); gl.lineTo(Wn.left() + w * 0.22, Wn.top())
        gl.lineTo(Wn.left(), Wn.top() + h * 0.18); gl.lineTo(Wn.left(), Wn.top() + h * 0.08); gl.close()
        c.drawPath(gl, paint((255, 255, 255), 0.22 * a))
        if 0 < v < 1:
            c.drawRect(Wn.makeOutset(30 * v, 30 * v), paint(ACCENT_LT, 0.6 * (1 - v) * a, stroke=10))


class Envelope(Item):
    """A paper window envelope lying on the tray, open at the top (its flap folded up). part='back' draws the back and
    the open flap (under a page), part='front' the front pocket with the address window (over the page): put a moving
    page between them. (x, y) = centre of the pocket. Envelope(x, y, w, h, t_in, part, to_text='', sender='')"""
    z = 29

    def __init__(self, x, y, w, h, t_in, part="front", to_text="", sender="", t_out=None, z=None, sfx=False, size=84):
        super().__init__(t_in, t_out, z if z is not None else (29 if part == "back" else 33), sfx)
        self.x, self.y, self.w, self.h, self.part, self.to_text, self.sender, self.size = x, y, w, h, part, to_text, sender, size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 1.5, self.w * 2, self.h * 3)

    def texts_for_check(self, res, t=None):
        if self.part != "front":
            return []
        out = []
        if self.sender:
            ws = kit.text_width(res, self.sender, self.size * 0.86, "cond", 0.05)
            out.append((self.sender, self.size * 0.86, "cond", (self.x - self.w / 2 + 80 + ws / 2, self.y - self.h / 2 + 130)))
        if self.to_text:
            wt = kit.text_width(res, self.to_text, self.size, "cond", 0.05)
            out.append((self.to_text, self.size, "cond", (self.x - self.w * 0.05 + wt / 2, self.y + self.h * 0.12)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        pp = skia.Paint(); pp.setAlphaf(a)
        if self.part == "back":
            c.drawRect(R.makeOffset(20, 30), paint((0, 0, 0), 0.32 * a, blur=22))
            c.drawRect(R, paint((222, 210, 182), a))
            fl = skia.Path(); fl.moveTo(R.left(), R.top()); fl.lineTo(R.right(), R.top())
            fl.lineTo(R.centerX() + self.w * 0.10, R.top() - self.h * 0.42); fl.lineTo(R.centerX() - self.w * 0.10, R.top() - self.h * 0.42); fl.close()
            fs = skia.Path(fl); fs.offset(14, 20)
            c.drawPath(fs, paint((0, 0, 0), 0.18 * a, blur=14))
            c.drawPath(fl, paint((214, 200, 170), a))
            c.drawPath(fl, paint((150, 132, 100), 0.6 * a, stroke=4))
            return
        c.save(); c.clipRect(R)
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((228, 214, 184), 0.45 * a))
        c.restore()
        c.drawRect(R, paint((150, 132, 100), 0.7 * a, stroke=4))
        side = paint((190, 172, 138), 0.55 * a, stroke=4)                # the folded seams
        c.drawLine(R.left(), R.bottom(), R.centerX(), R.centerY() + self.h * 0.05, side)
        c.drawLine(R.right(), R.bottom(), R.centerX(), R.centerY() + self.h * 0.05, side)
        Wn = skia.Rect.MakeLTRB(self.x - self.w * 0.10, self.y - self.h * 0.10, self.x + self.w * 0.44, self.y + self.h * 0.26)
        c.drawRect(Wn, paint((246, 244, 236), a))
        c.drawRect(Wn, paint((160, 150, 130), 0.7 * a, stroke=4))
        if self.to_text:
            draw_text(c, res, self.to_text, self.x - self.w * 0.05, self.y + self.h * 0.12, self.size, "cond", INK, a, 0.05, "left")
        if self.sender:
            draw_text(c, res, self.sender, R.left() + 80, R.top() + 130, self.size * 0.86, "cond", MUTE, a, 0.05, "left")
        for i in range(3):                                               # a franking mark (lines, no text)
            c.drawLine(R.right() - 420, R.top() + 70 + i * 26, R.right() - 120, R.top() + 70 + i * 26, paint((120, 110, 100), 0.4 * a, stroke=6))


class SlidePage(DocPage):
    """DocPage that slides between keys [(t, x, y, rot)] (e.g. out of an Envelope); reports no text while it moves or
    before `shown_t` (still inside the envelope). SlidePage(keys, w, h, t_in, lines, shown_t=None, **DocPage kwargs)"""
    z = 30

    def __init__(self, keys, w, h, t_in, lines, shown_t=None, **k):
        k0 = sorted(keys)[0]
        super().__init__(k0[1], k0[2], w, h, t_in, lines, rot=k0[3], **k)
        self.keys, self.shown_t = sorted(keys), shown_t

    def bounds(self, res):
        xs = [k[1] for k in self.keys]; ys = [k[2] for k in self.keys]
        m = max(self.w, self.h)
        return skia.Rect.MakeLTRB(min(xs) - m, min(ys) - m, max(xs) + m, max(ys) + m)

    def texts_for_check(self, res, t=None):
        if t is not None:
            x, y, rot, mv = _keys_at(self.keys, t)
            if mv > 0.02 or (self.shown_t is not None and t < self.shown_t):
                return []
            self.x, self.y, self.rot = x, y, rot
        else:
            self.x, self.y, self.rot = self.keys[-1][1], self.keys[-1][2], self.keys[-1][3]
        return super().texts_for_check(res)

    def draw(self, c, res, t):
        self.x, self.y, self.rot, _mv = _keys_at(self.keys, t)
        super().draw(c, res, t)


class NoteSheet(Item):
    """THE CONTRACT NOTE as a printed sheet (an EXAMPLE): it unrolls down from a paper roll at its top edge (from t_unroll
    over dur), then each row is printed / lit on its word. rows = [(label, rate, amount, lit_t)]: before lit_t the label
    is pale, the amount shows '?' per digit and the rate is hidden; at lit_t the row inks in (an orange mark at its left,
    the amount lands at once, the rate line appears). cols = (x of labels, x of rates, x of amounts' RIGHT edge) as
    offsets from the sheet's left edge. (x, y) = centre. NoteSheet(x, y, w, h, t_in, rows, t_unroll, cols, row0, pitch)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, rows, t_unroll, cols, row0, pitch, dur=0.9, label_size=92, rate_size=80,
                 amt_size=100, t_out=None, z=None, sfx=True, done=None, foot=None, foot_size=80):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rows, self.t_unroll, self.cols = x, y, w, h, list(rows), t_unroll, cols
        self.foot, self.fs = foot, foot_size                             # a source line at the sheet's bottom
        self.row0, self.pitch, self.dur = row0, pitch, dur
        self.ls, self.rs, self.amts = label_size, rate_size, amt_size
        self.done = done                                                 # (t, rows): an orange bracket over rows when done

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        out = [("slide", self.t_unroll, 0.3, {})] if self.sfx else []
        if self.sfx:
            out += [("stamp", r[3], 0.18, {}) for r in self.rows if r[3] is not None and r[3] > self.t_unroll + 0.5]
        return out

    def row_y(self, i):
        """baseline of row i (world)"""
        return self.y - self.h / 2 + self.row0 + i * self.pitch

    def _shown(self, t):
        return self.h * ease_out_cubic(ramp(t, self.t_unroll, self.dur))

    def texts_for_check(self, res, t=None):
        out = []
        L = self.x - self.w / 2
        bottom = self.y - self.h / 2 + (self._shown(t) if t is not None else self.h)
        for i, (lab, rate, amt, lt) in enumerate(self.rows):
            yb = self.row_y(i)
            if yb > bottom - 10:
                continue
            lit = t is None or lt is None or t >= lt
            wl = kit.text_width(res, lab, self.ls, "cond", 0.04)
            out.append((lab, self.ls, "cond", (L + self.cols[0] + wl / 2, yb)))
            s_amt = amt if lit else "".join("?" if ch.isdigit() else ch for ch in amt)
            wa = kit.text_width(res, s_amt, self.amts, "fig", 0.0)
            out.append((s_amt, self.amts, "fig", (L + self.cols[2] - wa / 2, yb)))
            if lit and rate:
                wr = kit.text_width(res, rate, self.rs, "cond", 0.04)
                out.append((rate, self.rs, "cond", (L + self.cols[1] + wr / 2, yb)))
        if self.foot and self.y + self.h / 2 - 50 < bottom:
            wf = kit.text_width(res, self.foot, self.fs, "cond", 0.04)
            out.append((self.foot, self.fs, "cond", (L + self.cols[0] + wf / 2, self.y + self.h / 2 - 50)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        L, T = self.x - self.w / 2, self.y - self.h / 2
        sh = self._shown(t)
        if sh > 2:
            R = skia.Rect.MakeXYWH(L, T, self.w, sh)
            c.drawRect(R.makeOffset(16, 24), paint((0, 0, 0), 0.30 * a, blur=18))
            pp = skia.Paint(); pp.setAlphaf(a)
            _tile(c, paper_tex(), R, 900.0, pp, off=(L, T))
            c.drawRect(R, paint((150, 140, 120), 0.5 * a, stroke=4))
            c.save(); c.clipRect(R)
            for i, (lab, rate, amt, lt) in enumerate(self.rows):
                yb = self.row_y(i)
                v = 1.0 if lt is None else ramp(t, lt, 0.25)
                if i > 0:
                    rl = paint((200, 192, 176), 0.8 * a, stroke=3); rl.setPathEffect(skia.DashPathEffect.Make([14, 12], 0))
                    c.drawLine(L + 50, yb - self.pitch * 0.66, L + self.w - 50, yb - self.pitch * 0.66, rl)
                if v > 0:
                    c.drawRect(skia.Rect.MakeXYWH(L + 14, yb - self.ls * 0.78, 22, self.ls * 0.86), paint(ACCENT, a * v))
                draw_text(c, res, lab, L + self.cols[0], yb, self.ls, "cond", _mix((178, 172, 160), INK, v), a, 0.04, "left")
                if lt is not None and t < lt:
                    s_amt = "".join("?" if ch.isdigit() else ch for ch in amt)
                    draw_text(c, res, s_amt, L + self.cols[2], yb, self.amts, "fig", (178, 172, 160), a, 0.0, "right")
                else:
                    k = 1 + 0.14 * (1 - ease_out_cubic(ramp(t, lt, 0.4))) if lt is not None else 1.0
                    wa = kit.text_width(res, amt, self.amts, "fig", 0.0)
                    cx, cy = L + self.cols[2] - wa / 2, yb - self.amts * 0.35
                    c.save(); c.translate(cx, cy); c.scale(k, k); c.translate(-cx, -cy)
                    draw_text(c, res, amt, L + self.cols[2], yb, self.amts, "fig", INK, a, 0.0, "right")
                    c.restore()
                    if rate:
                        draw_text(c, res, rate, L + self.cols[1], yb, self.rs, "cond", MUTE, a * v, 0.04, "left")
            if self.foot:
                draw_text(c, res, self.foot, L + self.cols[0], self.y + self.h / 2 - 50, self.fs, "cond", MUTE, a, 0.04, "left")
            c.restore()
        # the paper roll at the top edge (a cylinder seen from above) and the unrolling edge
        Rr = skia.Rect.MakeXYWH(L - 40, T - 70, self.w + 80, 110)
        c.drawRoundRect(Rr.makeOffset(12, 20), 50, 50, paint((0, 0, 0), 0.28 * a, blur=14))
        c.drawRoundRect(Rr, 50, 50, _vgrad(0, Rr.top(), 0, Rr.bottom(), [(252, 250, 244), (226, 220, 204), (170, 162, 144)], [0, 0.45, 1], a))
        c.drawRoundRect(Rr, 50, 50, paint((140, 130, 110), 0.6 * a, stroke=4))
        if 2 < sh < self.h - 2:
            c.drawLine(L, T + sh, L + self.w, T + sh, paint((120, 110, 90), 0.5 * a, stroke=6, blur=3))


class Till(Item):
    """A small GENERIC steel receipt printer (no brand) seen from above: a paper strip comes out of its slot from t_print
    over dur (grey printed rows, a title row). (x, y) = the printer's centre; the strip runs DOWN from its slot.
    Till(x, y, w, t_in, t_print, length, title='')"""
    z = 30

    def __init__(self, x, y, w, t_in, t_print, length, title="", dur=1.6, t_out=None, z=None, sfx=True, size=80):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.t_print, self.length, self.title, self.dur, self.size = x, y, w, t_print, length, title, dur, size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.w, self.w * 2, self.length + self.w * 2)

    def cues(self):
        return [("ticks", self.t_print, 0.25, {})] if self.sfx else []

    def _strip(self):
        sw = self.w * 0.72
        return sw, self.y + self.w * 0.30

    def texts_for_check(self, res, t=None):
        sw, y0 = self._strip()
        L = self.length * ramp(t if t is not None else 1e9, self.t_print, self.dur)
        if self.title and L > 200:
            return [(self.title, self.size, "cond", (self.x, y0 + 150))]
        return []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        sw, y0 = self._strip()
        L = self.length * ease_in_out(ramp(t, self.t_print, self.dur))
        if L > 2:
            R = skia.Rect.MakeXYWH(self.x - sw / 2, y0, sw, L)
            c.drawRect(R.makeOffset(12, 18), paint((0, 0, 0), 0.25 * a, blur=12))
            pp = skia.Paint(); pp.setAlphaf(a)
            _tile(c, paper_tex(), R, 700.0, pp, off=(R.left(), R.top()))
            c.drawRect(R, paint((150, 140, 120), 0.5 * a, stroke=3))
            c.save(); c.clipRect(R)
            if self.title:
                draw_text(c, res, self.title, self.x, y0 + 150, self.size, "cond", INK, a, 0.06, "center")
            yy = y0 + 240
            k = 0
            while yy < y0 + L - 40:
                ln = sw * (0.45 + 0.35 * _hash(k * 3.3))
                c.drawRoundRect(skia.Rect.MakeXYWH(self.x - sw / 2 + 60, yy - 16, ln, 22), 6, 6, paint((194, 186, 172), 0.9 * a))
                c.drawRoundRect(skia.Rect.MakeXYWH(self.x + sw / 2 - 60 - 140, yy - 16, 140, 22), 6, 6, paint((176, 168, 152), 0.9 * a))
                yy += 70; k += 1
            c.restore()
        B = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.w * 0.36, self.w, self.w * 0.72)
        c.drawRoundRect(B.makeOffset(24, 34), 40, 40, paint((10, 14, 14), 0.4 * a, blur=22))
        c.drawRoundRect(B, 40, 40, _vgrad(B.left(), B.top(), B.right(), B.bottom(), [(226, 230, 232), (168, 174, 178), (112, 118, 124)], [0, 0.5, 1], a))
        c.drawRoundRect(B, 40, 40, paint((60, 64, 68), 0.85 * a, stroke=7))
        c.drawRoundRect(skia.Rect.MakeXYWH(self.x - sw / 2 - 20, y0 - 30, sw + 40, 34), 12, 12, paint((30, 32, 36), a))
        c.drawCircle(B.right() - 90, B.top() + 90, 26, paint(ACCENT, a))
        for i in range(3):
            c.drawLine(B.left() + 70, B.top() + 70 + i * 26, B.left() + 300, B.top() + 70 + i * 26, paint((90, 96, 100), 0.6 * a, stroke=8))


class SplitBar(Item):
    """A flat bar made of blocks on ONE scale (x = left end, y = centre): blocks = [dict(v, rgb, label, lit_t, txt_rgb)]
    each v * scale wide; laid out as a faint dashed outline of the whole from t_in, filled left -> right from t_fill
    over dur; a block's label is drawn inside it when it fits (else not at all: label it outside); lit_t: the block
    turns ACCENT. SplitBar(x, y, h, blocks, scale, t_in, t_fill, dur=0.6, label_size=80)"""
    z = 31

    def __init__(self, x, y, h, blocks, scale, t_in, t_fill, dur=0.6, label_size=80, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.h, self.blocks, self.scale, self.t_fill, self.dur, self.ls = x, y, h, list(blocks), scale, t_fill, dur, label_size

    def width(self):
        return sum(b["v"] for b in self.blocks) * self.scale

    def xs(self, i):
        """left and right x of block i"""
        x0 = self.x + sum(b["v"] for b in self.blocks[:i]) * self.scale
        return x0, x0 + self.blocks[i]["v"] * self.scale

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 100, self.y - self.h, self.width() + 200, self.h * 2)

    def cues(self):
        return [("tick", self.t_fill, 0.3, {})] if self.sfx else []

    def _fits(self, res, i):
        lab = self.blocks[i].get("label")
        if not lab:
            return False
        x0, x1 = self.xs(i)
        return kit.text_width(res, lab, self.ls, "cond", 0.04) < (x1 - x0) - 40

    def texts_for_check(self, res, t=None):
        if t is not None and t < self.t_fill + self.dur:
            return []
        out = []
        for i, b in enumerate(self.blocks):
            if self._fits(res, i):
                x0, x1 = self.xs(i)
                out.append((b["label"], self.ls, "cond", ((x0 + x1) / 2, self.y + self.ls * 0.34)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        W_ = self.width()
        R = skia.Rect.MakeXYWH(self.x, self.y - self.h / 2, W_, self.h)
        g = paint((112, 118, 124), 0.8 * a, stroke=6); g.setPathEffect(skia.DashPathEffect.Make([26, 18], 0))
        c.drawRect(R, paint((255, 255, 255), 0.14 * a))
        c.drawRect(R, g)
        u = ease_out_cubic(ramp(t, self.t_fill, self.dur))
        if u <= 0:
            return
        xe = self.x + W_ * u
        c.drawRect(skia.Rect.MakeLTRB(self.x, R.top(), xe, R.bottom()).makeOffset(10, 14), paint((10, 14, 14), 0.25 * a, blur=10))
        for i, b in enumerate(self.blocks):
            x0, x1 = self.xs(i)
            if x0 >= xe:
                break
            v = ramp(t, b["lit_t"], 0.3) if b.get("lit_t") is not None else 0.0
            rgb = _mix(b["rgb"], ACCENT, v)
            B = skia.Rect.MakeLTRB(x0, R.top(), min(x1, xe), R.bottom())
            c.drawRect(B, _vgrad(0, B.top(), 0, B.bottom(), [_shade(rgb, 1.18), rgb, _shade(rgb, 0.78)], [0, 0.5, 1], a))
            c.drawLine(x0, R.top(), x0, R.bottom(), paint((250, 248, 240), 0.8 * a, stroke=4))
            if x1 <= xe and self._fits(res, i):
                lum = 0.3 * rgb[0] + 0.59 * rgb[1] + 0.11 * rgb[2]
                tr = b.get("txt_rgb") or ((255, 250, 244) if lum < 150 else INK)
                draw_text(c, res, b["label"], (x0 + x1) / 2, self.y + self.ls * 0.34, self.ls, "cond", tr, a, 0.04, "center")
        c.drawRect(skia.Rect.MakeLTRB(self.x, R.top(), xe, R.bottom()), paint((60, 64, 68), 0.7 * a, stroke=4))


class Magnifier(Item):
    """A brass-rimmed magnifying glass laid on the tray over a point (x, y) (the lens centred there, its handle down to
    the right), set down at t_in (scale 1.3 -> 1). call = (x0, y0, x1, y1, t): two thin lines from the lens to a box
    (the magnified view drawn by the caller). Magnifier(x, y, r, t_in, call=None)"""
    z = 64

    def __init__(self, x, y, r, t_in, call=None, t_out=None, z=None, sfx=True, handle=(0.7, 0.7)):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.call, self.handle = x, y, r, call, handle

    def bounds(self, res):
        R = self.r * 4
        xs, ys = [self.x - R, self.x + R], [self.y - R, self.y + R]
        if self.call:
            x0, y0, x1, y1, _ = self.call
            xs += [x0, x1]; ys += [y0, y1]
        return skia.Rect.MakeLTRB(min(xs) - 50, min(ys) - 50, max(xs) + 50, max(ys) + 50)

    def cues(self):
        return [("drop", self.t_in, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        if self.call:
            x0, y0, x1, y1, tc = self.call
            v = ease_out_cubic(ramp(t, tc, 0.4))
            if v > 0:
                lp = paint(ACCENT, 0.85 * a * v, stroke=6); lp.setPathEffect(skia.DashPathEffect.Make([20, 14], 0))
                for (bx, by) in ((x0, y1), (x1, y1)):
                    c.drawLine(self.x, self.y - self.r * 0.9, self.x + (bx - self.x) * v, self.y - self.r * 0.9 + (by - self.y + self.r * 0.9) * v, lp)
        k = 1 + 0.3 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.35)))
        x, y, r = self.x, self.y, self.r
        hx, hy = self.handle
        c.save(); c.translate(x, y); c.scale(k, k)
        c.drawLine(r * 0.95 * hx + 20, r * 0.95 * hy + 30, r * 2.3 * hx + 20, r * 2.3 * hy + 30, paint((10, 14, 14), 0.35 * a, stroke=r * 0.34, blur=12))
        hp = paint((96, 62, 34), a, stroke=r * 0.30); hp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(r * 0.95 * hx, r * 0.95 * hy, r * 2.3 * hx, r * 2.3 * hy, hp)
        c.drawCircle(18, 26, r * 1.05, paint((10, 14, 14), 0.3 * a, blur=14))
        c.drawCircle(0, 0, r, paint((230, 240, 244), 0.18 * a))
        c.drawCircle(0, 0, r, paint((198, 156, 70), a, stroke=r * 0.13))
        c.drawCircle(0, 0, r * 1.04, paint((120, 86, 30), 0.8 * a, stroke=r * 0.03))
        gl = skia.Path(); gl.addArc(skia.Rect.MakeXYWH(-r * 0.72, -r * 0.72, r * 1.44, r * 1.44), 200, 60)
        c.drawPath(gl, paint((255, 255, 255), 0.55 * a, stroke=r * 0.07))
        c.restore()


class PctGrid(Item):
    """cols x rows squares on paper, ONE square = 1 % of something (said on screen); fills = [(cells, t)]: from t the
    first `cells` squares (fractional) fill orange, the last one partly (left -> right). (x, y) = top-left.
    PctGrid(x, y, cell, t_in, fills, cols=10, rows=10, gap=10)"""
    z = 30

    def __init__(self, x, y, cell, t_in, fills, cols=10, rows=10, gap=10.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cell, self.fills, self.cols, self.rows, self.gap = x, y, cell, sorted(fills, key=lambda f: f[1]), cols, rows, gap

    def size(self):
        return self.cols * (self.cell + self.gap) - self.gap, self.rows * (self.cell + self.gap) - self.gap

    def bounds(self, res):
        w, h = self.size()
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 200, w + 400, h + 400)

    def cues(self):
        return [("tick", t, 0.3, {}) for (_, t) in self.fills] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        w, h = self.size()
        P = skia.Rect.MakeXYWH(self.x - 50, self.y - 50, w + 100, h + 100)
        c.drawRect(P.makeOffset(12, 18), paint((10, 14, 14), 0.25 * a, blur=12))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), P, 700.0, pp, off=(P.left(), P.top()))
        c.drawRect(P, paint((150, 140, 120), 0.5 * a, stroke=4))
        n = 0.0
        tf = None
        for (cells, tt) in self.fills:
            if t >= tt:
                n, tf = cells, tt
        grow = ease_out_cubic(ramp(t, tf, 0.35)) if tf is not None else 0.0
        for k in range(self.cols * self.rows):
            cx = self.x + (k % self.cols) * (self.cell + self.gap)
            cy = self.y + (k // self.cols) * (self.cell + self.gap)
            Rk = skia.Rect.MakeXYWH(cx, cy, self.cell, self.cell)
            c.drawRect(Rk, paint((196, 190, 178), 0.9 * a, stroke=3))
            f = clamp(n * grow - k)
            if f > 0:
                c.drawRect(skia.Rect.MakeXYWH(cx, cy, self.cell * f, self.cell), paint(ACCENT, a))


class CalendarSlips(Item):
    """A paper year planner (12 month cells, 4 x 3) on the tray; slips (small paper receipts) fly into the cells one by
    one from t0 to t1, `per` to a month (the newest flash orange). (x, y) = centre. CalendarSlips(x, y, w, h, t_in,
    months, per, t0, t1)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, months, per, t0, t1, t_out=None, z=None, sfx=True, size=80):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.months, self.per, self.t0, self.t1, self.size = x, y, w, h, list(months), per, t0, t1, size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("ticks", self.t0, 0.3, {"dur": self.t1 - self.t0})] if self.sfx else []

    def _cell(self, m):
        cw, ch = (self.w - 60) / 4, (self.h - 60) / 3
        return self.x - self.w / 2 + 30 + (m % 4) * cw, self.y - self.h / 2 + 30 + (m // 4) * ch, cw, ch

    def n_at(self, t):
        n = len(self.months) * self.per
        return int(clamp((t - self.t0) / max(1e-6, self.t1 - self.t0)) * n + 1e-6) if t >= self.t0 else 0

    def texts_for_check(self, res, t=None):
        out = []
        for m, name in enumerate(self.months):
            x0, y0, cw, ch = self._cell(m)
            w_ = kit.text_width(res, name, self.size, "cond", 0.06)
            out.append((name, self.size, "cond", (x0 + 40 + w_ / 2, y0 + 30 + self.size * 0.72)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(16, 24), paint((0, 0, 0), 0.28 * a, blur=18))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((150, 140, 120), 0.5 * a, stroke=4))
        n = len(self.months) * self.per
        dt = (self.t1 - self.t0) / n
        for m, name in enumerate(self.months):
            x0, y0, cw, ch = self._cell(m)
            c.drawRect(skia.Rect.MakeXYWH(x0, y0, cw, ch), paint((190, 182, 166), 0.8 * a, stroke=3))
            draw_text(c, res, name, x0 + 40, y0 + 30 + self.size * 0.72, self.size, "cond", MUTE, a, 0.06, "left")
            sw, sh_ = (cw - 80) / self.per - 16, ch * 0.46
            for j in range(self.per):
                k = m * self.per + j
                tk = self.t0 + k * dt
                u = ease_out_cubic(ramp(t, tk, 0.25))
                if u <= 0:
                    rr = skia.Rect.MakeXYWH(x0 + 40 + j * (sw + 16), y0 + ch * 0.42, sw, sh_)
                    gp = paint((196, 190, 178), 0.8 * a, stroke=3); gp.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
                    c.drawRect(rr, gp)
                    continue
                sx = x0 + 40 + j * (sw + 16)
                sy = y0 + ch * 0.42
                ox, oy = (1 - u) * 380, -(1 - u) * 260
                Rs = skia.Rect.MakeXYWH(sx + ox, sy + oy, sw, sh_)
                c.drawRect(Rs.makeOffset(6, 10), paint((0, 0, 0), 0.25 * a, blur=6))
                c.drawRect(Rs, paint(PAPER, a))
                fl = 1 - ramp(t, tk + 0.25, 0.35)
                c.drawRect(Rs, paint(_mix((150, 140, 120), ACCENT, fl), a, stroke=4 + 4 * fl))
                for q in range(3):
                    c.drawLine(Rs.left() + 12, Rs.top() + 22 + q * 22, Rs.right() - 12 - (q % 2) * 20, Rs.top() + 22 + q * 22,
                               paint((176, 168, 152), 0.9 * a, stroke=6))


class PaleTierRow(TierRow):
    """TierRow drawn PALE (a lighter, half-transparent tier with a dark outline): a second kind of unit beside the solid
    one (4E: accounts solid, people pale). Same arguments as TierRow."""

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
            cut = frac if (k == full and frac > 1e-6) else 1.0
            x0 = self.x_at(k)
            R = skia.Rect.MakeXYWH(x0, self.y - self.h / 2 + (1 - u) * 60, self.w * cut, self.h)
            c.drawRoundRect(R, self.w * 0.18, self.w * 0.18, paint((250, 236, 214), 0.85 * a * u))
            c.drawRoundRect(R, self.w * 0.18, self.w * 0.18, paint(ACCENT_DEEP, 0.9 * a * u, stroke=6))
            c.drawLine(R.left() + self.w * 0.14, R.top() + 8, R.left() + self.w * 0.14, R.bottom() - 8, paint(ACCENT_DEEP, 0.4 * a * u, stroke=4))


class PaperClip(Item):
    """A brass paper clip (seen from above) holding two papers at (x, y), long axis vertical. PaperClip(x, y, t_in, size=200)"""
    z = 60

    def __init__(self, x, y, t_in, size=200.0, rot=0.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.size, self.rot = x, y, size, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.size, self.y - self.size, self.size * 2, self.size * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        s = self.size
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        p = skia.Path()
        w1, w2 = s * 0.22, s * 0.14
        p.moveTo(-w2, s * 0.30); p.lineTo(-w2, -s * 0.38)
        p.arcTo(skia.Rect.MakeLTRB(-w2, -s * 0.38 - w2, w2, -s * 0.38 + w2), 180, 180, False)
        p.lineTo(w2, s * 0.40)
        p.arcTo(skia.Rect.MakeLTRB(-w1, s * 0.40 - w1, w1, s * 0.40 + w1), 0, 180, False)
        p.lineTo(-w1, -s * 0.46)
        q = skia.Path(p); q.offset(8, 12)
        c.drawPath(q, paint((10, 14, 14), 0.35 * a, stroke=14, blur=5))
        c.drawPath(p, paint((176, 136, 60), a, stroke=14))
        c.drawPath(p, paint((250, 226, 160), 0.6 * a, stroke=4))
        c.restore()


class MonthRuler(Item):
    """A steel ruler at TRUE SCALE in months (x0 .. x1 = 0 .. months): a tick each month, longer ticks with labels at
    `labels` (month numbers), a mark at `mark` (an orange line from mark_t). MonthRuler(x0, x1, y, months, t_in,
    labels=(0, 6, 12, 18, 24), mark=12, mark_t=None, h=110)"""
    z = 27

    def __init__(self, x0, x1, y, months, t_in, labels=(0, 6, 12, 18, 24), mark=None, mark_t=None, h=110.0, unit="MONTHS",
                 t_out=None, z=None, sfx=False, size=80):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.months, self.labels, self.mark, self.mark_t, self.h, self.unit = x0, x1, y, months, labels, mark, mark_t, h, unit
        self.size = size

    def px(self, m):
        return self.x0 + (self.x1 - self.x0) * m / self.months

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 400, self.x1 + 600, self.y + 400)

    def _lab(self, m):
        return f"{m} {self.unit}" if m == self.labels[-1] else str(m)

    def texts_for_check(self, res, t=None):
        out = []
        for m in self.labels:
            s = self._lab(m)
            w_ = kit.text_width(res, s, self.size, "cond", 0.05)
            cx = self.px(m) + (w_ / 2 - kit.text_width(res, str(m), self.size, "cond", 0.05) / 2 if m == self.labels[-1] else 0)
            out.append((s, self.size, "cond", (cx, self.y + self.h / 2 + 100)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeLTRB(self.x0 - 50, self.y - self.h / 2, self.x1 + 50, self.y + self.h / 2)
        c.drawRect(R.makeOffset(12, 18), paint((10, 14, 14), 0.28 * a, blur=10))
        c.drawRect(R, _vgrad(0, R.top(), 0, R.bottom(), [STEEL_HI, (200, 204, 208), (150, 156, 160)], [0, 0.5, 1], a))
        c.drawRect(R, paint((80, 86, 90), 0.8 * a, stroke=4))
        for m in range(self.months + 1):
            xx = self.px(m)
            ln = self.h * (0.62 if m in self.labels else 0.32)
            c.drawLine(xx, self.y - self.h / 2, xx, self.y - self.h / 2 + ln, paint(INK, 0.85 * a, stroke=6 if m in self.labels else 4))
        for m in self.labels:
            s = self._lab(m)
            if m == self.labels[-1]:
                draw_text(c, res, s, self.px(m) - kit.text_width(res, str(m), self.size, "cond", 0.05) / 2, self.y + self.h / 2 + 100,
                          self.size, "cond", MUTE, a, 0.05, "left")
            else:
                draw_text(c, res, s, self.px(m), self.y + self.h / 2 + 100, self.size, "cond", MUTE, a, 0.05, "center")
        if self.mark is not None and self.mark_t is not None:
            v = ease_out_cubic(ramp(t, self.mark_t, 0.4))
            if v > 0:
                xx = self.px(self.mark)
                c.drawLine(xx, self.y + self.h / 2, xx, self.y + self.h / 2 - (self.h + 120) * v, paint(ACCENT, a, stroke=14))
