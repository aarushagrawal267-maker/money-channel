

def _xf(path, m):
    """a transformed copy of a path (skia-python has no makeTransform)"""
    q = skia.Path(path)
    q.transform(m)
    return q

# ====================================================================== textures (tiles; numpy, deterministic, built once a process)

def paper_tex():
    """512 px tile of warm cream cotton card: a soft cloud, fine tooth, a few long fibres (tiled at 900 world px)."""
    if "paper" not in _TEX:
        n = 512
        v = 1 + _periodic_noise(n, 1.6, 141) * 0.010 + _periodic_noise(n, 40.0, 142) * 0.018
        fib = np.clip(_aniso_noise(n, 30.0, 1.2, 143) - 2.2, 0, 2) * 0.05 + np.clip(_aniso_noise(n, 1.2, 30.0, 144) - 2.3, 0, 2) * 0.035
        v = v - fib
        base = np.array(PAPER, np.float32)
        _TEX["paper"] = _img(base[None, None, :] * v[..., None])
    return _TEX["paper"]


def felt_tex():
    """512 px tile of graphite-blue wool felt: fuzzy fibre noise at two scales, a faint mottle (tiled at 760 world px)."""
    if "felt" not in _TEX:
        n = 512
        v = 1 + _periodic_noise(n, 0.8, 241) * 0.07 + _periodic_noise(n, 3.0, 242) * 0.05 + _periodic_noise(n, 60.0, 243) * 0.04
        base = np.array(FELT, np.float32)
        _TEX["felt"] = _img(base[None, None, :] * v[..., None])
    return _TEX["felt"]


def dot_tile(n=32, px=256, r_frac=0.37, rgb=INK):
    """a tile of n x n dots (one per cell, centred) on transparent, px pixels square (tiled at n * pitch world px)"""
    key = ("dots", n, px, r_frac, rgb)
    if key not in _TEX:
        surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(px, px, skia.ColorType.kRGBA_8888_ColorType,
                                                           skia.AlphaType.kPremul_AlphaType))
        cell = px / n
        with surf as cc:
            cc.clear(skia.Color(0, 0, 0, 0))
            p = paint(rgb, 1.0)
            for i in range(n):
                for j in range(n):
                    cc.drawCircle((i + 0.5) * cell, (j + 0.5) * cell, cell * r_frac, p)
        _TEX[key] = surf.makeImageSnapshot().withDefaultMipmaps()
    return _TEX[key]


def _shadow(c, rect_or_rrect, a=0.42, dx=40, dy=56, blur=34):
    p = paint((6, 8, 12), a, blur=blur)
    if isinstance(rect_or_rrect, skia.RRect):
        c.drawRRect(skia.RRect(rect_or_rrect).makeOffset(dx, dy) if hasattr(rect_or_rrect, "makeOffset") else rect_or_rrect, p)
    else:
        c.drawRect(rect_or_rrect.makeOffset(dx, dy), p)


def draw_card(c, R, a=1.0, shade=0.0, edge=True, shadow=True, tex=True):
    """a piece of cream card (rect R) lying on the strip: soft shadow, paper tile, a fine cut edge"""
    if shadow:
        c.drawRect(R.makeOffset(16, 22), paint((40, 30, 20), 0.26 * a, blur=16))
    if tex:
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
    else:
        c.drawRect(R, paint(PAPER, a))
    if shade:
        c.drawRect(R, paint((60, 44, 30), shade * a))
    if edge:
        c.drawRect(R, paint((176, 164, 142), 0.55 * a, stroke=4))


# ====================================================================== the world

class FoldBoard(Item):
    """THE FOLD-OUT, the whole world (see the module docstring).
    FoldBoard(stations=[(x, y, label)], ulabels=[(x, y, label)], jlabels=[(x, y, numeral, title, sub, label)],
              extent=EXTENT, legend=(...))
    base(c, res, rect, t) draws the plain board inside rect (t ignored: the board does not move)."""
    z = -90

    def __init__(self, stations, ulabels, jlabels, extent=EXTENT, legend=()):
        super().__init__(-1.0, None, None, False)
        self.stations, self.ulabels, self.jlabels, self.legend = stations, ulabels, jlabels, legend
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.legend_rect = skia.Rect.MakeXYWH(l + 900, b - 1350, 8200, 1000)
        hh = STRIP_H / 2
        # the strip: one horizontal run per row, a vertical run at each fold, a square at each fold corner
        self.rows = [skia.Rect.MakeLTRB(X_END_L, row_y(ch) - hh, X_END_R, row_y(ch) + hh) for ch in range(1, NROW + 1)]
        self.verts, self.corners = [], []
        for ch in range(1, NROW):
            fx = fold_xy(ch)
            self.verts.append(skia.Rect.MakeLTRB(fx - hh, row_y(ch) + hh, fx + hh, row_y(ch + 1) - hh))
            d = 1 if ch % 2 == 1 else -1                         # the fold lies right (1) or left (-1) of the rows
            self.corners.append((fx, row_y(ch), d, 1))           # (centre x, centre y, side, 1 = turning down)
            self.corners.append((fx, row_y(ch + 1), d, -1))      # (-1 = coming down into the next row)
        # the panels (concertina creases every CX); panel p centred at x = p * CX, p = -1 .. NCOL
        self.panels = list(range(-1, NCOL + 1))
        self.codes = [(x - SW_W / 2 - 20, y - SW_H / 2 - 70, lab) for (x, y, lab) in stations]
        self.frames = [(x, y) for (x, y, _l) in stations]
        self.boards = [(x, y) for (x, y, _l) in ulabels] + [(j[0], j[1]) for j in jlabels]
        # decoration on the felt between the rows (never inside a station frame): pencils, offcuts, a bone folder
        self.props = []
        for i in range(22):
            ch = 1 + i % (NROW - 1)
            yy = row_y(ch) + RY / 2 + 380 * (_hash(i * 3.3) - 0.5)
            xx = X_END_L + 600 + (X_END_R - X_END_L - 1200) * _hash(i * 7.1 + 0.3)
            self.props.append((xx, yy, _hash(i * 5.7), _hash(i * 9.9)))

    def bounds(self, res):
        return self.rect

    def base(self, c, res, rect, t, shadow=True):
        """the plain board inside a world rect (the caption mask, Veil): the dark beyond, the felt, the strip"""
        c.drawRect(rect, paint(BG, 1.0))
        self._paint(c, res, rect, None)

    def draw(self, c, res, t):
        self._paint(c, res, res.view.makeOutset(400, 400), t)

    def _paint(self, c, res, rect0, t):
        rect = skia.Rect.MakeLTRB(max(rect0.left(), self.rect.left()), max(rect0.top(), self.rect.top()),
                                  min(rect0.right(), self.rect.right()), min(rect0.bottom(), self.rect.bottom()))
        if rect.width() <= 0 or rect.height() <= 0:
            return
        sc = abs(c.getTotalMatrix().getScaleX()) + abs(c.getTotalMatrix().getSkewX())
        if sc > 0.11:
            self._static(c, res, rect, sc)
        else:
            cs = 0.10
            key = ("foldboard", id(self), cs)
            if key not in res.cache:
                R = self.rect
                w, h = int(R.width() * cs) + 2, int(R.height() * cs) + 2
                surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.ColorType.kRGBA_8888_ColorType,
                                                                   skia.AlphaType.kPremul_AlphaType))
                with surf as cc:
                    cc.clear(skia.Color(0, 0, 0, 0)); cc.scale(cs, cs); cc.translate(-R.left(), -R.top())
                    self._static(cc, res, R, cs)
                res.cache[key] = surf.makeImageSnapshot().withDefaultMipmaps()
            img = res.cache[key]
            R = self.rect
            src = skia.Rect.MakeLTRB((rect.left() - R.left()) * cs, (rect.top() - R.top()) * cs,
                                     (rect.right() - R.left()) * cs, (rect.bottom() - R.top()) * cs)
            c.drawImageRect(img, src, rect, SAMPLING, skia.Paint(AntiAlias=True), skia.Canvas.kStrict_SrcRectConstraint)
        self._edge_fade(c, rect)

    def _edge_fade(self, c, rect):
        R = self.rect
        m = 2200.0
        for (x0, y0, x1, y1, ex) in ((R.left(), R.top(), R.left() + m, R.bottom(), (R.left(), 0, R.left() + m, 0)),
                                     (R.right() - m, R.top(), R.right(), R.bottom(), (R.right(), 0, R.right() - m, 0)),
                                     (R.left(), R.top(), R.right(), R.top() + m, (0, R.top(), 0, R.top() + m)),
                                     (R.left(), R.bottom() - m, R.right(), R.bottom(), (0, R.bottom(), 0, R.bottom() - m))):
            E_ = skia.Rect.MakeLTRB(x0, y0, x1, y1)
            if _rect_hit(rect, E_):
                c.drawRect(E_, _vgrad(ex[0], ex[1], ex[2], ex[3], [(*BG, 0.92), (*BG, 0.0)]))

    def _static(self, c, res, rect, k):
        R = self.rect
        _tile(c, felt_tex(), rect, 760.0, skia.Paint(), off=(R.left(), R.top()))
        # the lamp: a warm pool over the upper left, the far corners cooler
        g = skia.GradientShader.MakeRadial(skia.Point(R.left() + R.width() * 0.30, R.top() + R.height() * 0.22),
                                           max(R.width(), R.height()) * 0.95,
                                           [skia.Color(255, 226, 180, 34), skia.Color(0, 0, 0, 0), skia.Color(0, 6, 20, 70)],
                                           [0.0, 0.55, 1.0])
        gp = skia.Paint(); gp.setShader(g); c.drawRect(rect, gp)
        for (xx, yy, h1, h2) in self.props:
            if _rect_hit(rect, skia.Rect.MakeXYWH(xx - 1300, yy - 700, 2600, 1400)):
                self._prop(c, res, xx, yy, h1, h2)
        hh = STRIP_H / 2
        # the strip's shadow on the felt
        for S in self.rows + self.verts:
            if _rect_hit(rect, S.makeOutset(160, 160)):
                c.drawRect(S.makeOffset(34, 48), paint((4, 6, 10), 0.42, blur=30))
        for (fx, fy, d, v) in self.corners:
            Rc = skia.Rect.MakeLTRB(fx - hh, fy - hh, fx + hh, fy + hh)
            if _rect_hit(rect, Rc.makeOutset(160, 160)):
                c.drawRect(Rc.makeOffset(34, 48), paint((4, 6, 10), 0.42, blur=30))
        # the card itself, panel by panel (each panel tilts a little: a soft gradient one way or the other)
        for ri, S in enumerate(self.rows):
            if not _rect_hit(rect, S.makeOutset(40, 40)):
                continue
            ch = ri + 1
            for p in self.panels:
                P = skia.Rect.MakeLTRB(p * CX - CX / 2, S.top(), p * CX + CX / 2, S.bottom())
                if not _rect_hit(rect, P):
                    continue
                _tile(c, paper_tex(), P, 900.0, skia.Paint(), off=(0.0, S.top()))
                up = (p + ch) % 2 == 0
                x0, x1 = (P.left(), P.right()) if up else (P.right(), P.left())
                c.drawRect(P, _vgrad(x0, 0, x1, 0, [(255, 250, 240, 0.10), (255, 250, 240, 0.0), (70, 50, 30, 0.07)], [0.0, 0.45, 1.0]))
            # creases between panels: a fine shadow line and a highlight beside it
            for p in self.panels[:-1]:
                xc = p * CX + CX / 2
                if rect.left() - 60 < xc < rect.right() + 60:
                    valley = (p + ch) % 2 == 0
                    c.drawLine(xc, S.top(), xc, S.bottom(), paint((120, 100, 76), 0.55 if valley else 0.35, stroke=5))
                    c.drawLine(xc + (7 if valley else -7), S.top(), xc + (7 if valley else -7), S.bottom(),
                               paint((255, 252, 244), 0.55, stroke=6))
            # the cut edges (top and bottom of the card), and the start / end of the strip
            c.drawLine(S.left(), S.top() + 2, S.right(), S.top() + 2, paint((255, 252, 246), 0.6, stroke=5))
            c.drawLine(S.left(), S.bottom() - 2, S.right(), S.bottom() - 2, paint((150, 136, 112), 0.5, stroke=5))
        for S in self.verts:
            if _rect_hit(rect, S.makeOutset(40, 40)):
                _tile(c, paper_tex(), S, 900.0, skia.Paint(), off=(S.left(), 0.0))
                c.drawRect(S, _vgrad(S.left(), 0, S.right(), 0, [(255, 250, 240, 0.06), (70, 50, 30, 0.06)]))
        for (fx, fy, d, v) in self.corners:
            Rc = skia.Rect.MakeLTRB(fx - hh, fy - hh, fx + hh, fy + hh)
            if not _rect_hit(rect, Rc.makeOutset(60, 60)):
                continue
            _tile(c, paper_tex(), Rc, 900.0, skia.Paint(), off=(Rc.left(), Rc.top()))
            # the diagonal fold: from the inner corner (toward the rows, toward the run) to the outer corner
            ix, ox = fx - d * hh, fx + d * hh
            if v == 1:                                         # turning down: the crease from inner-bottom to outer-top
                a_, b_, c_ = (ix, fy + hh), (ox, fy - hh), (ox, fy + hh)
            else:                                              # coming down: the crease from inner-top to outer-bottom
                a_, b_, c_ = (ix, fy - hh), (ox, fy + hh), (ox, fy - hh)
            p_ = skia.Path(); p_.moveTo(*a_); p_.lineTo(*b_); p_.lineTo(*c_); p_.close()
            c.drawPath(p_, paint((70, 50, 30), 0.10))
            c.drawLine(a_[0], a_[1], b_[0], b_[1], paint((120, 100, 76), 0.65, stroke=6))
            c.drawLine(a_[0] - 9 * d, a_[1], b_[0] - 9 * d, b_[1], paint((255, 252, 244), 0.5, stroke=6))
        # each station panel: a hairline printed frame, the code printed small at its top left
        for (x, y) in self.frames:
            Rf = skia.Rect.MakeXYWH(x - SW_W / 2 - 60, y - SW_H / 2 - 60, SW_W + 120, SW_H + 120)
            if _rect_hit(rect, Rf.makeOutset(100, 100)):
                c.drawRect(Rf, paint((150, 138, 118), 0.30, stroke=4))
        if k > 0.05:
            for (xx, yy, lab) in self.codes:
                if _rect_hit(rect, skia.Rect.MakeXYWH(xx - 100, yy - 200, 600, 300)):
                    draw_text(c, res, lab, xx, yy, 84, "mono", MUTE, 0.55, 0.04, "left")
        # the J / U panels: a printed double-rule frame (title pages)
        for (x, y) in self.boards:
            Rb = skia.Rect.MakeXYWH(x - TICKET_W / 2, y - TICKET_H / 2, TICKET_W, TICKET_H)
            if _rect_hit(rect, Rb.makeOutset(200, 200)):
                c.drawRect(Rb, paint(INK, 0.55, stroke=10))
                c.drawRect(Rb.makeInset(34, 34), paint(INK, 0.35, stroke=4))
        for (x, y, num, title, sub, _l) in self.jlabels:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - TICKET_W / 2, y - TICKET_H / 2, TICKET_W, TICKET_H)):
                self._jboard(c, res, x, y, num, title, sub)
        if self.legend and _rect_hit(rect, self.legend_rect.makeOutset(200, 200)):
            L = self.legend_rect
            draw_card(c, L)
            c.drawRect(L.makeInset(30, 30), paint(INK, 0.35, stroke=4))
            for i, s in enumerate(self.legend):
                sz = 170 if i == 0 else 118
                sz = min(sz, kit.fit(res, s, L.width() - 500, "cond", 0.05))
                draw_text(c, res, s, L.centerX(), L.top() + 270 + i * 205, sz, "cond", INK if i == 0 else MUTE, 0.95, 0.05, "center")

    def _prop(self, c, res, x, y, h1, h2):
        """decoration on the felt: a pencil, a paper offcut or a bone folder"""
        c.save(); c.translate(x, y); c.rotate(-25 + 50 * h2)
        if h1 < 0.40:                                            # a pencil (hexagonal, painted, a sharpened tip)
            L_ = 1500.0
            c.drawRect(skia.Rect.MakeXYWH(-L_ / 2 + 24, -30 + 30, L_, 64), paint((4, 6, 10), 0.4, blur=14))
            c.drawRect(skia.Rect.MakeXYWH(-L_ / 2, -32, L_ - 220, 64), paint((196, 160, 92) if h2 < 0.5 else (78, 92, 70), 1.0))
            c.drawRect(skia.Rect.MakeXYWH(-L_ / 2, -32, L_ - 220, 18), paint((255, 255, 255), 0.18))
            p_ = skia.Path(); p_.moveTo(L_ / 2 - 220, -32); p_.lineTo(L_ / 2, 0); p_.lineTo(L_ / 2 - 220, 32); p_.close()
            c.drawPath(p_, paint((226, 196, 150), 1.0))
            p2 = skia.Path(); p2.moveTo(L_ / 2 - 70, -10); p2.lineTo(L_ / 2, 0); p2.lineTo(L_ / 2 - 70, 10); p2.close()
            c.drawPath(p2, paint((50, 50, 56), 1.0))
        elif h1 < 0.80:                                          # an offcut of the same card
            w_, h_ = 700 + 500 * h2, 260 + 220 * _hash(h1 * 9.1)
            p_ = skia.Path(); p_.moveTo(-w_ / 2, -h_ / 2); p_.lineTo(w_ / 2, -h_ / 2 + 40); p_.lineTo(w_ / 2 - 60, h_ / 2)
            p_.lineTo(-w_ / 2 + 30, h_ / 2 - 20); p_.close()
            c.drawPath(_xf(p_, skia.Matrix.Translate(26, 36)), paint((4, 6, 10), 0.35, blur=14))
            c.drawPath(p_, paint(PAPER, 0.96))
            c.drawPath(p_, paint((176, 164, 142), 0.6, stroke=4))
        else:                                                    # a bone folder (the creasing tool)
            R_ = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-600, -55, 1200, 110), 55, 55)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-576, -25, 1200, 110), 55, 55), paint((4, 6, 10), 0.35, blur=14))
            c.drawRRect(R_, paint((236, 228, 206), 1.0))
            c.drawRRect(R_, paint((180, 168, 140), 0.7, stroke=4))
        c.restore()

    def _jboard(self, c, res, x, y, num, title, sub):
        R = skia.Rect.MakeXYWH(x - TICKET_W / 2, y - TICKET_H / 2, TICKET_W, TICKET_H)
        draw_text(c, res, num, R.left() + 300, y + 230, 600, "sten", INK, 0.92, 0.0, "left")
        tx = R.left() + 300 + kit.text_width(res, num, 600, "sten", 0.0) + 150
        wmax = R.right() - 220 - tx
        s1 = min(250, kit.fit(res, title, wmax, "fig", 0.02))
        draw_text(c, res, title, tx, y + 20, s1, "fig", INK, 0.96, 0.02, "left")
        s2 = min(118, kit.fit(res, sub, wmax, "cond", 0.06))
        draw_text(c, res, sub, tx, y + 230, s2, "cond", MUTE, 0.95, 0.06, "left")
