

# ===================================================================== stage 4 (chapter VI and the finale): new items
# Courier.repaint (the courier's new paint: the last 800), wind_down (the line slows to a stop), CityTiles, FlapBoard,
# ProfitBars, RunCost, CautionPanel, Glint, GlowBox, LineGlow. Nothing above this line changed: the two patches below keep
# every frame before their times exactly as it was (Courier.repaint = () and no wind_down: the old behaviour).

Courier.repaint = ()                                        # [(t, rgb)]: chapter VI sets it (the courier turns firebrick)
_courier_draw0 = Courier.draw


def _courier_draw(self, c, res, t):
    rp = getattr(Courier, "repaint", ())
    if not rp or t < min(t0 for t0, _ in rp) - 0.01:
        return _courier_draw0(self, c, res, t)
    a = self.fade(t)
    if a <= 0:
        return
    x, y, rot = self.pos(t)
    v = res.view
    if not (v.left() - 600 < x < v.right() + 600 and v.top() - 600 < y < v.bottom() + 600):
        return
    body = self.body
    for (t0, rgb) in rp:
        body = _mix(body, rgb, ramp(t, t0, 0.7))
    draw_car(c, x, y, self.L, rot, body, a)
    for (t0, rgb) in rp:                                     # a sheen sweeps over the new paint
        u = ramp(t, t0, 0.7)
        if 0 < u < 1:
            W = self.L * 0.47
            c.save(); c.translate(x, y); c.rotate(rot)
            R = skia.Rect.MakeLTRB(-self.L / 2, -W / 2, self.L / 2, W / 2)
            c.clipRRect(skia.RRect.MakeRectXY(R, self.L * 0.16, self.L * 0.17), skia.ClipOp.kIntersect, True)
            sx = -self.L * 0.7 + self.L * 1.4 * u
            p = skia.Path(); p.moveTo(sx - 30, -W); p.lineTo(sx + 30, -W); p.lineTo(sx - 30, W); p.lineTo(sx - 90, W); p.close()
            c.drawPath(p, paint((255, 255, 255), 0.5 * a * math.sin(math.pi * u)))
            c.restore()


Courier.draw = _courier_draw


def wind_down(board, t0, dur=1.6):
    """(stage 4) the line slows to a stop: from t0 the slats decelerate evenly and stand still from t0 + dur (board.stop_t
    is set to t0 + dur). Before t0 the slats run exactly as before."""
    v = board.speed
    board.stop_t = t0 + dur

    def _offset(t, _t0=t0, _d=dur, _v=v):
        if t is None:
            return 0.0
        if t <= _t0:
            return t * _v
        u = min(t - _t0, _d)
        return _t0 * _v + _v * (u - u * u / (2 * _d))
    board._offset = _offset
    return board


class CityTiles(Item):
    """(6A) n city tiles, an ILLUSTRATION (not a map): small blocks of rooftops seen from above with a street through them,
    each with a little generic car parked in the street; from leave_t the cars drive out of their tiles in a wave (down and
    away, fading) and each tile is ringed in thin firebrick paint. (x0, y0) = the top-left tile's centre; cols a row at
    pitch p; tile side s."""
    z = 34

    def __init__(self, x0, y0, n, t_in, leave_t=None, cols=5, p=300.0, s=250.0, dur=0.9, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.n, self.leave_t, self.cols, self.p, self.s, self.dur = x0, y0, n, leave_t, cols, p, s, dur

    def tile_xy(self, i):
        return self.x0 + (i % self.cols) * self.p, self.y0 + (i // self.cols) * self.p

    def span(self):
        xs = [self.tile_xy(i)[0] for i in range(self.n)]
        ys = [self.tile_xy(i)[1] for i in range(self.n)]
        h = self.s / 2
        return min(xs) - h, min(ys) - h, max(xs) + h, max(ys) + h

    def bounds(self, res):
        l, t, r, b = self.span()
        return skia.Rect.MakeLTRB(l - 200, t - 200, r + 200, b + 400)

    def cues(self):
        return [("tick", self.leave_t, 0.25, {"dur": self.dur})] if (self.sfx and self.leave_t is not None) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        s = self.s
        for i in range(self.n):
            x, y = self.tile_xy(i)
            R = skia.Rect.MakeXYWH(x - s / 2, y - s / 2, s, s)
            drop(c, R, 0.22 * a, 18, 12, rr=s * 0.08)
            c.drawRRect(skia.RRect.MakeRectXY(R, s * 0.08, s * 0.08), paint((206, 202, 192), a))
            c.drawLine(R.left() + 8, y + s * 0.10, R.right() - 8, y + s * 0.10, paint((150, 146, 138), a, stroke=s * 0.13))
            c.drawLine(x - s * 0.12, R.top() + 8, x - s * 0.12, R.bottom() - 8, paint((150, 146, 138), a, stroke=s * 0.10))
            for q in range(6):                                  # rooftops in the four blocks
                h0, h1 = _hash(i * 7.3 + q * 1.9), _hash(i * 3.1 + q * 5.7)
                bx = (R.left() + 18) if q % 2 == 0 else (x - s * 0.12 + s * 0.08)
                bw = (x - s * 0.12 - s * 0.06 - bx) if q % 2 == 0 else (R.right() - 18 - bx)
                by = (R.top() + 18 + (q // 2) * s * 0.11) if q < 4 else (y + s * 0.22)
                bh = s * (0.09 + 0.05 * h0) if q < 4 else s * 0.20
                if by + bh > y + s * 0.03 and q < 4:
                    continue
                g = (152 + int(30 * h1), 150 + int(26 * h1), 144 + int(22 * h1))
                rr = skia.Rect.MakeXYWH(bx, by, max(10.0, bw * (0.8 + 0.2 * h0)), bh)
                c.drawRect(rr.makeOffset(5, 8), paint(SH, 0.18 * a))
                c.drawRect(rr, paint(g, a))
            c.drawRRect(skia.RRect.MakeRectXY(R, s * 0.08, s * 0.08), paint(STEEL_DK, 0.5 * a, stroke=4))
            k = i / max(1, self.n - 1)
            u = ease_in_out(ramp(t, self.leave_t + k * 0.35, self.dur)) if self.leave_t is not None else 0.0
            if u < 1:                                           # the little car in the street, driving out
                draw_car(c, x + s * 0.22 - u * s * 0.9, y + s * 0.10, s * 0.34, 180.0, TOKEN, a * (1 - u), detail=False)
            if self.leave_t is not None and u > 0:
                c.drawRRect(skia.RRect.MakeRectXY(R.makeOutset(10, 10), s * 0.1, s * 0.1), paint(FIRE, a * u, stroke=10))


class FlapBoard(Item):
    """(6E) a split-flap board in a steel frame: one cell per character of `text`. Each cell shows '?' (a figure not yet
    said; spaces stay blank) until lit_t, then flips ONCE to its character (a wave left to right): no other character ever
    shows. (x, y) = centre; cells cw x ch; size = the character size (stencil)."""
    z = 40

    def __init__(self, x, y, text, t_in, lit_t, cw=150.0, ch=240.0, size=180.0, gap=12.0, t_out=None, z=None, sfx=True,
                 rgb=(236, 104, 84)):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.text, self.lit_t, self.cw, self.ch, self.size, self.gap, self.rgb = x, y, text, lit_t, cw, ch, size, gap, rgb

    def width(self):
        return len(self.text) * (self.cw + self.gap) - self.gap

    def bounds(self, res):
        w = self.width()
        return skia.Rect.MakeXYWH(self.x - w / 2 - 200, self.y - self.ch / 2 - 200, w + 400, self.ch + 400)

    def cues(self):
        return [("flap", self.lit_t, 0.3, {"dur": 0.035 * len(self.text) + 0.2})] if (self.sfx and self.lit_t is not None) else []

    def texts_for_check(self, res, t=None):
        tt = t if t is not None else 0.0
        if tt < self.lit_t + 0.5:
            return []
        return [(self.text, self.size, "stencil", (self.x, self.y + self.size * 0.40))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        w, h = self.width(), self.ch
        F = skia.Rect.MakeXYWH(self.x - w / 2 - 50, self.y - h / 2 - 50, w + 100, h + 100)
        drop(c, F, 0.35 * a, 40, 24, rr=24)
        c.drawRRect(skia.RRect.MakeRectXY(F, 24, 24), _vgrad(0, F.top(), 0, F.bottom(), [(96, 100, 104), (62, 66, 70)], None, a))
        c.drawRRect(skia.RRect.MakeRectXY(F.makeInset(16, 16), 14, 14), paint((24, 25, 27), a))
        for k, ch_ in enumerate(self.text):
            cx = self.x - w / 2 + k * (self.cw + self.gap) + self.cw / 2
            R = skia.Rect.MakeXYWH(cx - self.cw / 2, self.y - h / 2, self.cw, h)
            c.drawRRect(skia.RRect.MakeRectXY(R, 10, 10), paint((44, 46, 50), a))
            tk = self.lit_t + 0.035 * k
            u = ramp(t, tk, 0.16)
            old = "?" if ch_ != " " else ""
            new = ch_ if ch_ != " " else ""
            yb = self.y + self.size * 0.40
            if u <= 0:
                if old:
                    draw_text(c, res, old, cx, yb, self.size, "stencil", (120, 120, 118), a, 0.0, "center")
            elif u >= 1:
                if new:
                    draw_text(c, res, new, cx, yb, self.size, "stencil", self.rgb, a, 0.0, "center")
            else:                                               # the flap falls: old top half / new bottom half, then new
                top = skia.Rect.MakeLTRB(R.left(), R.top(), R.right(), self.y)
                bot = skia.Rect.MakeLTRB(R.left(), self.y, R.right(), R.bottom())
                c.save(); c.clipRect(top)
                if u < 0.5 and old:
                    draw_text(c, res, old, cx, yb, self.size, "stencil", (120, 120, 118), a, 0.0, "center")
                if u >= 0.5 and new:
                    draw_text(c, res, new, cx, yb, self.size, "stencil", self.rgb, a, 0.0, "center")
                c.restore()
                c.save(); c.clipRect(bot)
                if old and u < 1:
                    draw_text(c, res, old if u < 0.5 else (new or ""), cx, yb, self.size, "stencil",
                              (120, 120, 118) if u < 0.5 else self.rgb, a, 0.0, "center")
                c.restore()
                fh = abs(math.cos(math.pi * u)) * h / 2                # the moving flap
                fr = skia.Rect.MakeLTRB(R.left(), self.y - fh if u < 0.5 else self.y, R.right(), self.y if u < 0.5 else self.y + fh)
                c.drawRect(fr, paint((58, 60, 64), a))
            c.drawLine(R.left(), self.y, R.right(), self.y, paint((10, 10, 12), a, stroke=6))   # the hinge
            c.drawRRect(skia.RRect.MakeRectXY(R, 10, 10), paint((0, 0, 0), 0.5 * a, stroke=3))


class ProfitBars(Item):
    """(6D) two steel bars on ONE scale: the reference bar (full length L) from t_in, and a dashed outline of the same
    length under it with a solid bar that fills to `ratio` at fill_t (one value: a picture, no number on it); from cut_t the
    missing part is hatched firebrick. (x0, y0) = the first bar's left end, centre line; pitch between the bars."""
    z = 36

    def __init__(self, x0, y0, L, t_in, ratio, fill_t, cut_t=None, pitch=150.0, bh=90.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.L, self.ratio, self.fill_t, self.cut_t, self.pitch, self.bh = x0, y0, L, ratio, fill_t, cut_t, pitch, bh

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x0 - 200, self.y0 - 300, self.L + 400, self.pitch + 600)

    def cues(self):
        out = [("slide", self.fill_t, 0.3, {})] if self.sfx else []
        if self.sfx and self.cut_t is not None:
            out.append(("pencil", self.cut_t, 0.3, {}))
        return out

    def _bar(self, c, R, a):
        drop(c, R, 0.30 * a, 20, 12, rr=10)
        c.drawRRect(skia.RRect.MakeRectXY(R, 10, 10), _vgrad(0, R.top(), 0, R.bottom(), [(196, 200, 202), (128, 134, 138), (170, 174, 176)], None, a))
        c.drawRRect(skia.RRect.MakeRectXY(R, 10, 10), paint(STEEL_DK, a, stroke=5))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        h = self.bh
        self._bar(c, skia.Rect.MakeXYWH(self.x0, self.y0 - h / 2, self.L, h), a)
        y1 = self.y0 + self.pitch
        R1 = skia.Rect.MakeXYWH(self.x0, y1 - h / 2, self.L, h)
        p = paint((120, 116, 108), 0.75 * a, stroke=6)
        p.setPathEffect(skia.DashPathEffect.Make([26.0, 18.0], 0))
        c.drawRRect(skia.RRect.MakeRectXY(R1, 10, 10), p)
        u = ease_out_cubic(ramp(t, self.fill_t, 0.5))
        if u > 0:
            self._bar(c, skia.Rect.MakeXYWH(self.x0, y1 - h / 2, max(20.0, self.L * self.ratio * u), h), a)
        if self.cut_t is not None:
            v = ramp(t, self.cut_t, 0.35)
            if v > 0:
                G = skia.Rect.MakeLTRB(self.x0 + self.L * self.ratio + 10, y1 - h / 2, self.x0 + self.L, y1 + h / 2)
                c.save(); c.clipRect(G)
                c.drawRect(G, paint(FIRE_LT, 0.18 * a * v))
                xx = G.left() - h
                while xx < G.right() + h:
                    c.drawLine(xx, G.bottom(), xx + h, G.top(), paint(FIRE, 0.75 * a * v, stroke=8))
                    xx += 34
                c.restore()
                c.drawLine(G.left(), y1 - h * 0.9, G.left(), y1 + h * 0.9, paint(FIRE, a * v, stroke=12))


class RunCost(Item):
    """(6F, lesson 4) a small steel tray seen from above holding the three costs of a car: a manila price tag (a ₹ sign),
    a fuel can and a spanner; pale until lit_t, then each brightens in turn (the price is one of three). (x, y) = centre."""
    z = 36

    def __init__(self, x, y, w, h, t_in, lit_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t = x, y, w, h, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        w, h = self.w, self.h
        T = skia.Rect.MakeXYWH(self.x - w / 2, self.y - h / 2, w, h)
        drop(c, T, 0.3 * a, 22, 14, rr=16)
        c.drawRRect(skia.RRect.MakeRectXY(T, 16, 16), paint((92, 98, 104), a))
        c.drawRRect(skia.RRect.MakeRectXY(T.makeInset(14, 14), 10, 10), paint((70, 76, 82), a))
        vs = [ramp(t, (self.lit_t or 0) + 0.25 * k, 0.3) if self.lit_t is not None else 1.0 for k in range(3)]
        pale = (196, 192, 184)
        # the price tag (left)
        cx = self.x - w * 0.32
        R = skia.Rect.MakeXYWH(cx - w * 0.12, self.y - h * 0.30, w * 0.24, h * 0.60)
        c.drawRect(R.makeOffset(6, 9), paint(SH, 0.25 * a))
        c.drawRect(R, paint(_mix(pale, CARD, vs[0]), a)); c.drawRect(R, paint(CARD_SH, a, stroke=4))
        c.drawCircle(cx, R.top() + h * 0.08, h * 0.035, paint((70, 76, 82), a))
        if res is not None:
            draw_text(c, res, "₹", cx, self.y + h * 0.16, h * 0.34, "stencil", _mix(GHOST, FIRE_DK, vs[0]), a, 0.0, "center")
        # the fuel can (middle)
        cx = self.x
        R = skia.Rect.MakeXYWH(cx - w * 0.11, self.y - h * 0.32, w * 0.22, h * 0.64)
        col = _mix(pale, (176, 64, 50), vs[1])
        c.drawRRect(skia.RRect.MakeRectXY(R.makeOffset(6, 9), 14, 14), paint(SH, 0.25 * a))
        c.drawRRect(skia.RRect.MakeRectXY(R, 14, 14), paint(col, a))
        c.drawLine(R.left() + 18, R.top() + 18, R.right() - 18, R.bottom() - 18, paint((0, 0, 0), 0.18 * a, stroke=10))
        c.drawLine(R.right() - 18, R.top() + 18, R.left() + 18, R.bottom() - 18, paint((0, 0, 0), 0.18 * a, stroke=10))
        c.drawRect(skia.Rect.MakeXYWH(R.left() + w * 0.03, R.top() - h * 0.06, w * 0.06, h * 0.08), paint(_mix(pale, (60, 62, 66), vs[1]), a))
        # the spanner (right)
        cx = self.x + w * 0.32
        sp = paint(_mix(pale, STEEL_LT, vs[2]), a, stroke=h * 0.10)
        c.drawLine(cx - w * 0.08, self.y + h * 0.26, cx + w * 0.06, self.y - h * 0.20, sp)
        c.drawCircle(cx + w * 0.075, self.y - h * 0.24, h * 0.11, paint(_mix(pale, STEEL_LT, vs[2]), a))
        c.drawCircle(cx + w * 0.09, self.y - h * 0.29, h * 0.05, paint((70, 76, 82), a))
        c.drawCircle(cx - w * 0.085, self.y + h * 0.29, h * 0.09, paint(_mix(pale, STEEL_LT, vs[2]), a))
        c.drawCircle(cx - w * 0.085, self.y + h * 0.29, h * 0.035, paint((70, 76, 82), a))


class CautionPanel(Item):
    """(6F, the limits) a floor-painted caution panel: an ochre and dark hatched border round a pale centre, one stencilled
    line (a ghost until lit_t) and optional small rows under it [(text, size, font, rgb)] (hidden until lit_t).
    (x, y) = LEFT-centre; w x h."""
    z = 38

    def __init__(self, x, y, w, h, t_in, lit_t, text, size=96, rows=(), t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.text, self.size, self.rows = x, y, w, h, lit_t, text, size, list(rows)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 100, self.y - self.h, self.w + 200, self.h * 2)

    def cues(self):
        return [("stamp", self.lit_t, 0.3, {})] if (self.sfx and self.lit_t is not None) else []

    def _ys(self):
        tot = self.size * 0.80 + sum(s * 1.25 for _s, s, _f, _r in self.rows)
        y = self.y - tot / 2 + self.size * 0.80
        out = [y]
        for _s, s, _f, _r in self.rows:
            y += s * 1.25
            out.append(y)
        return out

    def texts_for_check(self, res, t=None):
        tt = t if t is not None else 0.0
        if tt < self.lit_t:
            return []
        ys = self._ys()
        out = [(self.text, self.size, "stencil", (self.x + 70 + kit.text_width(res, self.text, self.size, "stencil", 0.05) / 2, ys[0]))]
        for (s, sz, f, _r), yb in zip(self.rows, ys[1:]):
            out.append((s, sz, f, (self.x + 70 + kit.text_width(res, s, sz, f, 0.04) / 2, yb)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.35)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x, self.y - self.h / 2, self.w, self.h)
        c.save(); c.clipRect(R)
        c.drawRect(R, paint(OCHRE, 0.80 * a))
        xx = R.left() - self.h
        while xx < R.right() + self.h:
            c.drawLine(xx, R.bottom(), xx + self.h, R.top(), paint((52, 50, 46), 0.70 * a, stroke=14))
            xx += 56
        c.restore()
        I = R.makeInset(18, 18)
        c.drawRect(I, paint((214, 210, 200), a))
        c.drawRect(I, _vgrad(0, I.top(), 0, I.bottom(), [(255, 255, 255, 0.10), (0, 0, 0, 0.05)]))
        v = ramp(t, self.lit_t, 0.25)
        ys = self._ys()
        draw_text(c, res, self.text, self.x + 70, ys[0], self.size, "stencil", _mix(GHOST, FINK, v), a, 0.05, "left")
        if v > 0:
            for (s, sz, f, rgb), yb in zip(self.rows, ys[1:]):
                draw_text(c, res, s, self.x + 70, yb, sz, f, rgb, a * v, 0.04, "left")
        tw_ = kit.text_width(res, self.text, self.size, "stencil", 0.05) if res is not None else 0.0
        if v > 0 and self.x + 70 + tw_ + 150 < R.right():      # a firebrick tick at the right end (when there is room)
            u = ease_out_cubic(v)
            cx, cy = R.right() - 90, self.y
            p = paint(FIRE, a * u, stroke=14)
            c.drawLine(cx - 34, cy, cx - 8, cy + 26, p); c.drawLine(cx - 8, cy + 26, cx + 34, cy - 30, p)


class Glint(Item):
    """(the finale) a brief sparkle at a world point: a soft warm glow and a four-point star that swell and fade over dur.
    r = the star's arm length in world px. Glint(x, y, t_in, r, dur=1.1)  (L037's, recoloured)"""
    z = 96

    def __init__(self, x, y, t_in, r, dur=1.1, t_out=None, z=None, sfx=False, strength=1.0, rgb=(255, 224, 196)):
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
        c.drawCircle(self.x, self.y, r * 0.22, paint((255, 248, 236), 0.95 * e, blur=r * 0.10))
        p = paint((255, 242, 226), 0.9 * e, stroke=max(2.0, r * 0.07)); p.setStrokeCap(skia.Paint.kRound_Cap)
        for ang in (0, 90):
            ra = math.radians(ang + 20 * u)
            c.drawLine(self.x - math.cos(ra) * r, self.y - math.sin(ra) * r, self.x + math.cos(ra) * r, self.y + math.sin(ra) * r, p)


class GlowBox(Item):
    """(the finale) a soft glow laid over an area of the hall (1A's tray, 1A's yard): it swells in over 0.6 s from t_in,
    breathes gently, and fades from t_out. GlowBox(x0, y0, x1, y1, t_in, t_out=None, blur=300, rgb=FIRE_LT)  (L037's)"""
    z = 95

    def __init__(self, x0, y0, x1, y1, t_in, t_out=None, blur=300.0, strength=0.55, z=None, rgb=FIRE_LT, core=(255, 196, 170)):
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


class LineGlow(Item):
    """(the finale, "many hands") the whole line glows softly: a warm blurred stroke along every row's belt and every bend,
    swelling in over 1.2 s from t_in and breathing gently (z 95: over the type-faded stations, under the closing rows)."""
    z = 95

    def __init__(self, t_in, width=700.0, blur=520.0, strength=0.5, rgb=(255, 214, 160), t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.w, self.blur, self.k, self.rgb = width, blur, strength, rgb
        p = skia.Path()
        for ch in range(1, NROW + 1):
            yb = belt_y(ch)
            xa, xb = (X_BEND_L, X_BEND_R) if ch % 2 == 1 else (X_BEND_R, X_BEND_L)
            if ch == 1:
                p.moveTo(xa, yb)
            else:
                p.lineTo(xa, yb)
            p.lineTo(xb, yb)
            if ch < NROW:
                for k in range(1, 25):
                    bx, by, _ = bend_point(ch, k / 24)
                    p.lineTo(bx, by)
        self.path = p

    def bounds(self, res):
        return skia.Rect.MakeLTRB(X_BEND_L - BEND_R - 2000, -2000, X_BEND_R + BEND_R + 2000, belt_y(NROW) + 2000)

    def draw(self, c, res, t):
        a = self.fade(t) * ease_in_out(ramp(t, self.t_in, 1.2))
        if a <= 0:
            return
        a *= self.k * (0.9 + 0.1 * math.sin(2 * math.pi * (t - self.t_in) / 3.0))
        p = paint(self.rgb, 0.55 * a, stroke=self.w, blur=self.blur)
        c.drawPath(self.path, p)
        c.drawPath(self.path, paint((255, 240, 214), 0.35 * a, stroke=self.w * 0.25, blur=self.blur * 0.3))
