# ====================================================================== textures (tiles; numpy, deterministic, built once a process)

def paper_tex():
    if "paper" not in _TEX:
        n = 512
        v = 1 + _periodic_noise(n, 2.0, 141) * 0.012 + _periodic_noise(n, 60.0, 142) * 0.02
        base = np.array(PAPER, np.float32)
        _TEX["paper"] = _img(base[None, None, :] * v[..., None])
    return _TEX["paper"]


def kota_tex():
    """1024 px tile = 2 x 2 Kota slabs (tiled at 2 * SLAB world px): a fine limestone mottle, faint fossil streaks, soft
    clouds, a thin dark grout line round every slab and a worn polish."""
    if "kota" not in _TEX:
        n = 1024
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        mot = _periodic_noise(n, 3.0, 401) * 0.035 + _periodic_noise(n, 18.0, 402) * 0.05 + _periodic_noise(n, 90.0, 403) * 0.05
        streak = np.clip(_aniso_noise(n, 60.0, 4.0, 404) - 1.9, 0, 3) * 0.10
        slab = ((yy // 512) * 2 + (xx // 512)).astype(int)
        tone = np.array([1.0, 0.955, 0.975, 1.025])[slab]
        gx, gy = xx % 512, yy % 512
        g = np.minimum(np.minimum(gx, 511 - gx), np.minimum(gy, 511 - gy))
        grout = np.exp(-(g ** 2) / 4.0)
        edge = 0.035 * np.exp(-((g - 5.0) ** 2) / 10.0)              # the slab's polished edge catches light
        v = tone * (0.98 + mot - streak) - 0.42 * grout + edge
        base = np.array(KOTA, np.float32)
        tint = np.dstack([1.0 + 0.04 * _periodic_noise(n, 120.0, 405), np.ones((n, n)), 1.0 - 0.03 * _periodic_noise(n, 120.0, 405)])
        _TEX["kota"] = _img(base[None, None, :] * v[..., None] * tint)
    return _TEX["kota"]


def jute_tex():
    """256 px tile (tiled at 520 world px) of woven jute: warp and weft ridges, slubs, a little fibre fuzz."""
    if "jute" not in _TEX:
        n = 256
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        per = 8.0
        warp = 0.5 + 0.5 * np.sin(xx * 2 * math.pi / per)
        weft = 0.5 + 0.5 * np.sin(yy * 2 * math.pi / per)
        chk = ((xx // per + yy // per) % 2).astype(np.float32)
        wv = chk * warp + (1 - chk) * weft
        slub = _aniso_noise(n, 1.0, 14.0, 411) * 0.05 + _aniso_noise(n, 14.0, 1.0, 412) * 0.05
        v = 0.86 + 0.20 * wv + slub + _periodic_noise(n, 1.0, 413) * 0.03
        base = np.array(JUTE, np.float32)
        _TEX["jute"] = _img(base[None, None, :] * v[..., None])
    return _TEX["jute"]


def steel_tex():
    """512 px tile (tiled at 1600 world px) of brushed stainless steel: long fine streaks along x, a faint cloud."""
    if "steel" not in _TEX:
        n = 512
        br = _aniso_noise(n, 90.0, 0.6, 421) * 0.035 + _aniso_noise(n, 30.0, 0.3, 422) * 0.025
        cl = _periodic_noise(n, 70.0, 423) * 0.025
        v = 1.0 + br + cl
        base = np.array(STEEL, np.float32)
        _TEX["steel"] = _img(base[None, None, :] * v[..., None])
    return _TEX["steel"]


def ply_tex():
    """512 px tile (tiled at 1500 world px) of sanded plywood: broad soft grain bands along x, a few darker streaks."""
    if "ply" not in _TEX:
        n = 512
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        wav = 6.0 * _aniso_noise(n, 140.0, 40.0, 431)
        bands = 0.5 + 0.5 * np.sin((yy + wav) * 2 * math.pi / 37.0 + 1.5 * _aniso_noise(n, 80.0, 2.0, 432))
        v = 0.96 + 0.05 * bands + 0.03 * _aniso_noise(n, 60.0, 1.0, 433)
        base = np.array(PLY, np.float32)
        _TEX["ply"] = _img(base[None, None, :] * v[..., None])
    return _TEX["ply"]


def _shadow(c, rect_or_rrect, a=0.42, dx=46, dy=64, blur=36):
    """the morning sun stands at the top left: shadows fall right and down"""
    if isinstance(rect_or_rrect, skia.RRect):
        r = skia.RRect(rect_or_rrect); r.offset(dx, dy)
        c.drawRRect(r, paint((10, 14, 14), a, blur=blur))
    else:
        c.drawRect(rect_or_rrect.makeOffset(dx, dy), paint((10, 14, 14), a, blur=blur))


def draw_tray(c, x, y, w, h, a=1.0):
    """a brushed-steel station tray seen from above: a rounded rim (rolled edge), the flat floor a little darker"""
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    rr = skia.RRect.MakeRectXY(R, 110, 110)
    _shadow(c, rr, 0.45 * a)
    c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
    pp = skia.Paint(); pp.setAlphaf(a)
    _tile(c, steel_tex(), R, 1600.0, pp, off=(R.left(), R.top()))
    c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 246, 226, 0.20), (255, 255, 255, 0.0), (20, 30, 40, 0.14)],
                         [0.0, 0.45, 1.0], a))
    sheen = skia.Path()                                  # the window's soft reflection, a broad diagonal band
    sx = R.left() + w * 0.18
    sheen.moveTo(sx, R.top()); sheen.lineTo(sx + w * 0.16, R.top()); sheen.lineTo(sx + w * 0.16 - h * 0.9, R.bottom())
    sheen.lineTo(sx - h * 0.9, R.bottom()); sheen.close()
    c.drawPath(sheen, paint((255, 252, 240), 0.10 * a, blur=120))
    c.restore()
    # the rolled rim: a bright inner line (top-left lit), a dark outer line, a soft groove where the floor meets it
    c.drawRRect(rr, paint(STEEL_LO, 0.85 * a, stroke=10))
    r2 = skia.RRect.MakeRectXY(R.makeInset(26, 26), 88, 88)
    c.drawRRect(r2, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [STEEL_HI, (214, 218, 220), (150, 156, 160)], [0.0, 0.5, 1.0], 0.95 * a)
                if False else paint(STEEL_HI, 0.55 * a, stroke=16))
    r3 = skia.RRect.MakeRectXY(R.makeInset(58, 58), 64, 64)
    c.drawRRect(r3, paint((120, 126, 130), 0.40 * a, stroke=8, blur=4))


def draw_ply(c, x, y, w, h, a=1.0):
    """a plywood board lying on the runner: sanded face, the laminations showing on its lit and shaded edges"""
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    _shadow(c, R, 0.48 * a, 40, 56, 30)
    pp = skia.Paint(); pp.setAlphaf(a)
    _tile(c, ply_tex(), R, 1500.0, pp, off=(R.left(), R.top()))
    c.drawRect(R, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(255, 240, 210, 0.14), (0, 0, 0, 0.0), (40, 20, 0, 0.16)], [0, 0.5, 1], a))
    for k, (col, al) in enumerate(((PLY_EDGE, 0.9), ((236, 214, 170), 0.8), (PLY_EDGE, 0.7))):
        c.drawRect(R.makeInset(4 + k * 9, 4 + k * 9), paint(col, al * a, stroke=8))


def draw_tier(c, x, y, w, h, a=1.0, lit=0.0, ghost=False, cut=1.0):
    """ONE TIER of a steel tiffin carrier lying on its side, seen from above: a short steel cylinder (w along the
    carrier's axis, h its diameter) with a rolled lip at its open end; lit (0..1) paints its band in the accent; ghost: a
    pale dashed outline (an 'up to' tier); cut < 1 draws only that fraction of it (from the left)."""
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w * cut, h)
    if ghost:
        c.drawRoundRect(R, w * 0.18, w * 0.18, paint((255, 255, 255), 0.16 * a))
        p = paint((112, 118, 124), 0.95 * a, stroke=10)
        p.setPathEffect(skia.DashPathEffect.Make([34, 22], 0))
        c.drawRoundRect(R, w * 0.18, w * 0.18, p)
        return
    c.drawRoundRect(R.makeOffset(16, 24), w * 0.2, w * 0.2, paint((10, 14, 14), 0.32 * a, blur=14))
    body = _vgrad(0, R.top(), 0, R.bottom(), [(252, 253, 254), (214, 218, 222), (150, 156, 162), (198, 202, 206), (120, 126, 132)],
                  [0.0, 0.22, 0.55, 0.78, 1.0], a)
    c.drawRoundRect(R, w * 0.18, w * 0.18, body)
    if lit > 0:
        band = skia.Rect.MakeLTRB(R.left() + w * 0.18, R.top() + 6, R.left() + w * 0.18 + max(0.0, R.width() - w * 0.36), R.bottom() - 6)
        c.drawRect(band, paint(ACCENT, 0.88 * a * lit))
        c.drawRect(skia.Rect.MakeLTRB(band.left(), band.top(), band.right(), band.top() + h * 0.18), paint((255, 230, 190), 0.35 * a * lit))
    if cut >= 0.999:
        c.drawLine(R.right() - w * 0.12, R.top() + 4, R.right() - w * 0.12, R.bottom() - 4, paint((96, 102, 108), 0.7 * a, stroke=6))
        c.drawLine(R.left() + w * 0.10, R.top() + 4, R.left() + w * 0.10, R.bottom() - 4, paint((255, 255, 255), 0.6 * a, stroke=5))
    c.drawRoundRect(R, w * 0.18, w * 0.18, paint((92, 98, 104), 0.8 * a, stroke=4))


def draw_tiffin(c, x, y, s=1.0, a=1.0, code="", code_rgb=None, res=None, rot=0.0):
    """THE ORDER: a three-tier steel tiffin carrier lying on its side, seen from above (axis along x, lid to the right),
    the clip handle across the tiers, the lid painted with the relay's code in the accent. (x, y) = centre; s = scale
    (s 1.0: 900 x 380 world px)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    W_, H_ = 900.0, 380.0
    c.drawRoundRect(skia.Rect.MakeXYWH(-W_ / 2 + 30, -H_ / 2 + 50, W_, H_), 60, 60, paint((10, 14, 14), 0.40 * a, blur=26))
    tw = 250.0
    for k in range(3):
        draw_tier(c, -W_ / 2 + 40 + tw / 2 + k * (tw + 8), 0, tw, H_ - 40, a)
    for k in range(4):                                   # the rolled rims where the tiers fit into each other
        xr = -W_ / 2 + 36 + k * (tw + 8)
        c.drawRoundRect(skia.Rect.MakeXYWH(xr - 14, -H_ / 2 + 10, 28, H_ - 20), 12, 12,
                        _vgrad(0, -H_ / 2, 0, H_ / 2, [(250, 250, 250), (170, 176, 182), (110, 116, 122)], [0, 0.5, 1], a))
    # the lid (a domed cap at the right end), painted in the accent
    L = skia.Rect.MakeXYWH(W_ / 2 - 120, -H_ / 2 + 4, 116, H_ - 8)
    c.drawRoundRect(L, 50, 50, _vgrad(0, L.top(), 0, L.bottom(), [_shade(ACCENT, 1.25), ACCENT, _shade(ACCENT, 0.62)], [0, 0.4, 1], a))
    # the clip handle: two side rods along the carrier and a loop over the lid
    rod = paint((70, 74, 78), 0.95 * a, stroke=16); rod.setStrokeCap(skia.Paint.kRound_Cap)
    for yy in (-H_ / 2 + 30, H_ / 2 - 30):
        c.drawLine(-W_ / 2 + 20, yy, W_ / 2 - 40, yy, rod)
    hp = skia.Path(); hp.moveTo(W_ / 2 - 40, -H_ / 2 + 30); hp.cubicTo(W_ / 2 + 120, -H_ / 2 + 30, W_ / 2 + 120, H_ / 2 - 30, W_ / 2 - 40, H_ / 2 - 30)
    c.drawPath(hp, rod)
    c.drawLine(-W_ / 2 + 20, -H_ / 2 + 30, -W_ / 2 + 20, H_ / 2 - 30, rod)
    if code and res is not None:
        # the code painted on the middle tier's side (as the relay paints its carriers)
        draw_text(c, res, code, -W_ / 2 + 40 + tw * 1.5 + 8, 46, 120, "sten", code_rgb or ACCENT_DEEP, a, 0.0, "center")
    c.restore()


def draw_phone(c, x, y, w, h, a=1.0):
    """a GENERIC smartphone seen from above (no real model, no brand): a dark rounded slab, a pale screen. Returns the
    screen rect (world)."""
    R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    c.drawRoundRect(R.makeOffset(26, 40), w * 0.14, w * 0.14, paint((10, 14, 14), 0.45 * a, blur=26))
    c.drawRoundRect(R, w * 0.14, w * 0.14, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(70, 74, 80), (34, 36, 40), (22, 24, 26)], [0, 0.4, 1], a))
    S = R.makeInset(w * 0.06, w * 0.06)
    c.drawRoundRect(S, w * 0.09, w * 0.09, paint((246, 244, 238), a))
    c.drawRoundRect(R, w * 0.14, w * 0.14, paint((120, 124, 130), 0.7 * a, stroke=6))
    return S


# ====================================================================== the world

class RelayBoard(Item):
    """THE RELAY, the whole world (see the module docstring).
    RelayBoard(stations=[(x, y, label)], ulabels=[(x, y, label)], jlabels=[(x, y, numeral, title, sub, label)],
               extent=EXTENT, legend=(...))
    base(c, res, rect, t) draws the plain board inside rect (t=None: no moving shade)."""
    z = -90

    def __init__(self, stations, ulabels, jlabels, extent=EXTENT, legend=()):
        super().__init__(-1.0, None, None, False)
        self.stations, self.ulabels, self.jlabels, self.legend = stations, ulabels, jlabels, legend
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.legend_rect = skia.Rect.MakeXYWH(l + 900, b - 1300, 7600, 900)
        # the runner: one jute strip along every row, folded down at the row ends (mitred folds)
        self.segs = []                                               # rects of the runner
        self.folds = []                                              # (x, y, dir_x, dir_y): the fold corners
        hw = RUN_W / 2
        for ch in range(1, NROW + 1):
            y = row_y(ch)
            xl = (X_LEFT - FOLD_DX) if ch > 1 else l - 200
            xr = (X_RIGHT + FOLD_DX)
            if ch == NROW:
                xl = l - 200
            if ch % 2 == 0 and ch == 1:
                pass
            self.segs.append(skia.Rect.MakeLTRB(xl - (hw if ch > 1 and ch != NROW else 0), y - hw, xr + hw, y + hw))
        for ch in range(1, NROW):
            fx = fold_xy(ch)
            self.segs.append(skia.Rect.MakeLTRB(fx - hw, row_y(ch) - hw, fx + hw, row_y(ch + 1) + hw))
            self.folds.append((fx, row_y(ch), 1 if ch % 2 == 1 else -1, 1))
            self.folds.append((fx, row_y(ch + 1), 1 if ch % 2 == 1 else -1, -1))
        # trays and boards
        self.trays = [(x, y) for (x, y, _l) in stations]
        self.boards = [(x, y) for (x, y, _l) in ulabels] + [(j[0], j[1]) for j in jlabels]
        self.codes = [(x - TRAY_W / 2 + 60, y - TRAY_H / 2 - 120, lab) for (x, y, lab) in stations]
        # decoration: empty carriers and crates stacked at the floor's edges (never near a station's frame)
        self.props = []
        for i in range(26):
            ch = 1 + i % (NROW - 1)
            yy = row_y(ch) + RY / 2 + (520 * (_hash(i * 3.3) - 0.5))
            xx = X_LEFT + (X_RIGHT - X_LEFT) * _hash(i * 7.1 + 0.3)
            self.props.append((xx, yy, _hash(i * 5.7), _hash(i * 9.9)))

    def bounds(self, res):
        return self.rect

    def base(self, c, res, rect, t, shadow=True):
        """the plain board inside a world rect (the caption mask, Veil): the dark beyond the floor, the floor itself
        (cached far away), the edge fade"""
        c.drawRect(rect, paint((14, 18, 18), 1.0))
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
            self._live(c, res, rect, t)
        else:
            cs = 0.10
            key = ("relayboard", id(self), cs)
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
                c.drawRect(E_, _vgrad(ex[0], ex[1], ex[2], ex[3], [(14, 18, 18, 0.9), (14, 18, 18, 0.0)]))

    def _static(self, c, res, rect, k):
        R = self.rect
        _tile(c, kota_tex(), rect, 2 * SLAB, skia.Paint(), off=(R.left(), R.top()))
        # per-slab tone (so the 2 x 2 tile never reads as a repeat)
        i0, i1 = int((rect.left() - R.left()) // SLAB), int((rect.right() - R.left()) // SLAB) + 1
        j0, j1 = int((rect.top() - R.top()) // SLAB), int((rect.bottom() - R.top()) // SLAB) + 1
        for i in range(i0, i1):
            for j in range(j0, j1):
                hsh = _hash(i * 17.3 + j * 31.7 + 0.5)
                if 0.32 < hsh < 0.68:
                    continue
                col = (255, 250, 236) if hsh > 0.5 else (20, 34, 34)
                al = 0.06 * abs(hsh - 0.5) * 2 + 0.01
                c.drawRect(skia.Rect.MakeXYWH(R.left() + i * SLAB + 4, R.top() + j * SLAB + 4, SLAB - 8, SLAB - 8), paint(col, al))
        # the morning sun: a warm pool from the top left, cooler toward the bottom right
        g = skia.GradientShader.MakeRadial(skia.Point(R.left() + R.width() * 0.22, R.top() + R.height() * 0.10),
                                           max(R.width(), R.height()) * 0.85,
                                           [skia.Color(255, 222, 170, 46), skia.Color(0, 0, 0, 0), skia.Color(0, 10, 30, 70)],
                                           [0.0, 0.55, 1.0])
        gp = skia.Paint(); gp.setShader(g); c.drawRect(rect, gp)
        for (xx, yy, h1, h2) in self.props:
            if _rect_hit(rect, skia.Rect.MakeXYWH(xx - 900, yy - 600, 1800, 1200)):
                self._prop(c, res, xx, yy, h1, h2)
        # the runner
        for S in self.segs:
            if _rect_hit(rect, S.makeOutset(120, 120)):
                c.drawRect(S.makeOffset(30, 42), paint((10, 14, 14), 0.30, blur=24))
        for S in self.segs:
            if not _rect_hit(rect, S.makeOutset(40, 40)):
                continue
            _tile(c, jute_tex(), S, 520.0, skia.Paint(), off=(0.0, 0.0))
            ein = 46.0
            if S.width() > S.height():
                for yy in (S.top() + ein / 2, S.bottom() - ein / 2):
                    c.drawLine(S.left(), yy, S.right(), yy, paint(JUTE_DK, 0.85, stroke=ein))
                c.drawRect(skia.Rect.MakeLTRB(S.left(), S.top(), S.right(), S.top() + 60), paint((255, 236, 200), 0.12))
            else:
                for xx in (S.left() + ein / 2, S.right() - ein / 2):
                    c.drawLine(xx, S.top(), xx, S.bottom(), paint(JUTE_DK, 0.85, stroke=ein))
        for (fx, fy, dx, dy) in self.folds:
            hw = RUN_W / 2
            Rf = skia.Rect.MakeLTRB(fx - hw, fy - hw, fx + hw, fy + hw)
            if not _rect_hit(rect, Rf.makeOutset(100, 100)):
                continue
            _tile(c, jute_tex(), Rf, 520.0, skia.Paint(), off=(0.0, 0.0))
            # the mitre: the fold's diagonal seam, a shaded half (the strip lies over itself here)
            p = skia.Path()
            a_ = (fx - hw * dx, fy - hw * dy)
            b_ = (fx + hw * dx, fy + hw * dy)
            p.moveTo(*a_); p.lineTo(*b_); p.lineTo(fx + hw * dx, fy - hw * dy); p.close()
            c.drawPath(p, paint((60, 40, 20), 0.16))
            c.drawLine(a_[0], a_[1], b_[0], b_[1], paint(JUTE_DK, 0.9, stroke=18))
            c.drawLine(a_[0] + 10, a_[1] + 10, b_[0] + 10, b_[1] + 10, paint((255, 236, 200), 0.25, stroke=8))
            ein = 46.0
            for (x0, y0, x1, y1) in ((fx - hw, fy - hw + ein / 2, fx + hw, fy - hw + ein / 2), (fx - hw, fy + hw - ein / 2, fx + hw, fy + hw - ein / 2)):
                pass
            c.drawRect(Rf, paint(JUTE_DK, 0.55, stroke=ein))
        # station codes chalked on the stone (as the relay marks its stops)
        if k > 0.05:
            for (xx, yy, lab) in self.codes:
                if _rect_hit(rect, skia.Rect.MakeXYWH(xx - 100, yy - 300, 900, 400)):
                    draw_text(c, res, lab, xx, yy, 190, "hand", CREAM, 0.42, 0.0, "left")
        for (x, y) in self.trays:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - TRAY_W / 2 - 200, y - TRAY_H / 2 - 200, TRAY_W + 500, TRAY_H + 500)):
                draw_tray(c, x, y, TRAY_W, TRAY_H)
        for (x, y) in self.boards:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - TICKET_W / 2 - 200, y - TICKET_H / 2 - 200, TICKET_W + 500, TICKET_H + 500)):
                draw_ply(c, x, y, TICKET_W, TICKET_H)
        for (x, y, num, title, sub, _l) in self.jlabels:
            if _rect_hit(rect, skia.Rect.MakeXYWH(x - TICKET_W / 2, y - TICKET_H / 2, TICKET_W, TICKET_H)):
                self._jboard(c, res, x, y, num, title, sub)
        if self.legend and _rect_hit(rect, self.legend_rect.makeOutset(200, 200)):
            L = self.legend_rect
            draw_tray(c, L.centerX(), L.centerY(), L.width(), L.height())
            for i, s in enumerate(self.legend):
                sz = 170 if i == 0 else 120
                sz = min(sz, kit.fit(res, s, L.width() - 500, "cond", 0.05))
                draw_text(c, res, s, L.centerX(), L.top() + 300 + i * 220, sz, "cond", INK if i == 0 else MUTE, 0.95, 0.05, "center")

    def _prop(self, c, res, x, y, h1, h2):
        """an empty steel carrier or a small wooden crate on the stone (decoration)"""
        if h1 < 0.55:
            draw_tiffin(c, x, y, 0.85, 0.9, rot=-20 + 40 * h2, res=None)
        else:
            R = skia.Rect.MakeXYWH(x - 520, y - 300, 1040, 600)
            c.save(); c.rotate(0)
            _shadow(c, R, 0.4)
            pp = skia.Paint()
            _tile(c, ply_tex(), R, 1500.0, pp, off=(R.left(), R.top()))
            for i in range(1, 4):
                c.drawLine(R.left() + i * 260, R.top(), R.left() + i * 260, R.bottom(), paint(PLY_EDGE, 0.7, stroke=12))
            c.drawRect(R, paint(PLY_EDGE, 0.9, stroke=16))
            c.restore()

    def _live(self, c, res, rect, t):
        """soft leaf shade drifting slowly over the floor (a tree outside the window; life in the long holds)"""
        if t is None:
            return
        for i in range(10):
            cx_ = rect.left() + rect.width() * ((_hash(i * 3.7) + 0.012 * t * (0.5 + _hash(i * 1.3))) % 1.0)
            cy_ = rect.top() + rect.height() * (0.15 + 0.7 * _hash(i * 5.9)) + 120 * math.sin(t * 0.25 + i)
            r_ = rect.width() * (0.05 + 0.06 * _hash(i * 8.1))
            c.drawOval(skia.Rect.MakeXYWH(cx_ - r_, cy_ - r_ * 0.6, 2 * r_, 1.2 * r_), paint((10, 20, 20), 0.045, blur=r_ * 0.5))

    def _jboard(self, c, res, x, y, num, title, sub):
        R = skia.Rect.MakeXYWH(x - TICKET_W / 2, y - TICKET_H / 2, TICKET_W, TICKET_H)
        draw_text(c, res, num, R.left() + 260, y + 230, 560, "sten", (40, 34, 30), 0.92, 0.0, "left")
        tx = R.left() + 260 + kit.text_width(res, num, 560, "sten", 0.0) + 130
        wmax = R.right() - 200 - tx
        s1 = min(230, kit.fit(res, title, wmax, "sten", 0.02))
        draw_text(c, res, title, tx, y + 10, s1, "sten", INK, 0.95, 0.02, "left")
        s2 = min(120, kit.fit(res, sub, wmax, "cond", 0.06))
        draw_text(c, res, sub, tx, y + 230, s2, "cond", (96, 80, 60), 0.95, 0.06, "left")
