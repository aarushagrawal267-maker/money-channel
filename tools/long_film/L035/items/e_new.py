

# ====================================================================== stage-1 items of THE FOLD-OUT

_FIG = {}


def figure_path():
    """one paper-doll figure, unit height 1, centred at x = 0, feet at y = +0.5; hands at x = +-0.27 (pitch 0.54 joins
    the hands of neighbours). Cached."""
    if "fig" not in _FIG:
        P = skia.Path()
        P.addCircle(0, -0.37, 0.105)
        body = skia.Path()
        body.moveTo(-0.15, -0.245); body.lineTo(0.15, -0.245); body.lineTo(0.115, 0.08); body.lineTo(-0.115, 0.08); body.close()
        legs = skia.Path()
        for (a, b, c_, d_) in ((-0.115, -0.135, -0.03, -0.01), (0.115, 0.135, 0.03, 0.01)):
            legs.moveTo(a, 0.06); legs.lineTo(b, 0.5); legs.lineTo(c_, 0.5); legs.lineTo(d_, 0.16); legs.close()
        arms = skia.Path()
        arms.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-0.285, -0.235, 0.285, -0.17), 0.03, 0.03))
        for x_ in (-0.27, 0.27):
            arms.addCircle(x_, -0.20, 0.042)
        for q in (body, legs, arms):
            P = skia.Op(P, q, skia.PathOp.kUnion_PathOp)
        _FIG["fig"] = P
    return _FIG["fig"]


def draw_figure(c, x, y, H, a=1.0, lit=0.0, pale=0.0, shadow=True, edge=True):
    """a paper-doll figure of height H with its feet at y + H / 2: cream card, an ink edge, a soft shadow; pale = laid out
    (lighter); lit = a coral dot on the chest"""
    P = _xf(figure_path(), skia.Matrix.Scale(H, H).postTranslate(x, y))
    if shadow:
        c.drawPath(_xf(P, skia.Matrix.Translate(H * 0.06, H * 0.085)), paint((40, 28, 16), 0.30 * a, blur=H * 0.04))
    c.drawPath(P, paint(_mix(PAPER, (250, 246, 236), pale), a))
    if edge:
        c.drawPath(P, paint(_mix((96, 84, 70), (190, 180, 162), pale), 0.9 * a, stroke=max(2.5, H * 0.012)))
    if lit > 0:
        c.drawCircle(x, y - H * 0.10, H * 0.055, paint(ACCENT, a * lit))


class Chain(Item):
    """THE CHAIN (the courier): n paper-doll figures cut from one strip, holding hands (the founding team), travelling
    between keys [(t, x, y) or (t, x, y, s)] sorted: between two keys at the same place it waits; between two places it
    slides (eased), the figures bobbing as if walking. tags = [(t, text)]: a small coral tag over the chain shows the
    year from t. H = a figure's height at s = 1 (pitch 0.54 H). Chain(keys, tags=(), n=7, H=230, t_in=None)"""
    z = 48

    def __init__(self, keys, tags=(), n=7, H=230.0, t_in=None, t_out=None, z=None, sfx=True):
        keys = sorted([tuple(k) if len(k) == 4 else (k[0], k[1], k[2], 1.0) for k in keys])
        super().__init__(keys[0][0] if t_in is None else t_in, t_out, z, sfx)
        self.keys, self.tags, self.n, self.H = keys, sorted(tags), n, H

    def pos(self, t):
        K = self.keys
        if t <= K[0][0]:
            return K[0][1], K[0][2], K[0][3], 0.0
        for (t0, x0, y0, s0), (t1, x1, y1, s1) in zip(K, K[1:]):
            if t0 <= t <= t1:
                if abs(x1 - x0) + abs(y1 - y0) < 1 and abs(s1 - s0) < 1e-3:
                    return x0, y0, s0, 0.0
                u = ease_in_out((t - t0) / max(1e-6, t1 - t0))
                return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, s0 + (s1 - s0) * u, math.sin(math.pi * u)
        return K[-1][1], K[-1][2], K[-1][3], 0.0

    def width(self, s=1.0):
        return (self.n - 1) * 0.54 * self.H * s + 0.6 * self.H * s

    def bounds(self, res):
        xs = [k[1] for k in self.keys]; ys = [k[2] for k in self.keys]; ss = max(k[3] for k in self.keys)
        m = self.width(ss)
        return skia.Rect.MakeLTRB(min(xs) - m, min(ys) - self.H * ss * 2, max(xs) + m, max(ys) + self.H * ss * 2)

    def cues(self):
        out = []
        if self.sfx:
            for (t0, x0, y0, s0), (t1, x1, y1, s1) in zip(self.keys, self.keys[1:]):
                if abs(x1 - x0) + abs(y1 - y0) > 1 and t1 - t0 > 0.3:
                    out.append(("slide", t0, 0.22, {}))
        return out

    def tag_at(self, t):
        txt = ""
        for (tt, s_) in self.tags:
            if t >= tt:
                txt = s_
        return txt

    def texts_for_check(self, res, t=None):
        if t is None:
            return []
        x, y, s, mv = self.pos(t)
        txt = self.tag_at(t)
        if not txt or mv > 0.05:
            return []
        return [(txt, 104 * s, "cond", (x, y - self.H * s * 0.62))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, s, mv = self.pos(t)
        H = self.H * s
        pitch = 0.54 * H
        x0 = x - (self.n - 1) * pitch / 2
        for i in range(self.n):
            bob = -abs(math.sin(t * 9.0 + i * 1.3)) * H * 0.06 * mv
            draw_figure(c, x0 + i * pitch, y + bob, H, a)
        txt = self.tag_at(t)
        if txt:
            sz = 104 * s
            w = kit.text_width(res, txt, sz, "cond", 0.06) + 70 * s
            ty = y - H * 0.62
            R = skia.Rect.MakeXYWH(x - w / 2, ty - sz * 0.95, w, sz * 1.25)
            c.drawLine(x, ty + sz * 0.3, x, y - H * 0.45, paint((96, 84, 70), 0.8 * a, stroke=3 * s))
            c.drawRect(R.makeOffset(8 * s, 12 * s), paint((40, 28, 16), 0.3 * a, blur=8 * s))
            c.drawRect(R, paint(ACCENT, a))
            draw_text(c, res, txt, x, ty, sz, "cond", (255, 248, 240), a, 0.06, "center")


class Dolls(Item):
    """n large paper-doll figures standing in a row (the hands of neighbours joined), laid out pale at t_in, each lit at
    lit[i] (full card, a coral dot). (x, y) = the row's centre (figure centres); H = height.  .fx(i) = figure i's x.
    Dolls(x, y, n, H, t_in, lit=(), pitch=None)"""
    z = 30

    def __init__(self, x, y, n, H, t_in, lit=(), pitch=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.H, self.lit = x, y, n, H, list(lit)
        self.pitch = pitch or 0.54 * H

    def fx(self, i):
        return self.x + (i - (self.n - 1) / 2) * self.pitch

    def bounds(self, res):
        w = self.n * self.pitch + self.H
        return skia.Rect.MakeXYWH(self.x - w / 2, self.y - self.H, w, self.H * 2)

    def cues(self):
        return [("pop", tl, 0.25, {}) for tl in self.lit] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        if self.pitch > 0.56 * self.H:                           # wider spacing: a paper strip joins the hands
            y_h = self.y - self.H * 0.20
            c.drawLine(self.fx(0), y_h, self.fx(self.n - 1), y_h, paint(PAPER, a, stroke=self.H * 0.06))
            c.drawLine(self.fx(0), y_h + self.H * 0.03, self.fx(self.n - 1), y_h + self.H * 0.03,
                       paint((96, 84, 70), 0.5 * a, stroke=2.5))
        for i in range(self.n):
            v = ramp(t, self.lit[i], 0.3) if i < len(self.lit) else 0.0
            u = ease_out_cubic(ramp(t, self.t_in + 0.05 * i, 0.35))
            draw_figure(c, self.fx(i), self.y + (1 - u) * 60, self.H, a * u, lit=v, pale=1.0 - v)


class Volvelle(Item):
    """A paper stopwatch dial (a volvelle): ONE SECOND round the face (100 small ticks, tenths labelled), a coral wedge
    from 0 to `wedge` seconds (lit at wedge_t), a printed card hand fixed with a brass split pin that turns once a second.
    (x, y) = centre, r = radius. Volvelle(x, y, r, t_in, wedge=0.18, wedge_t=None, label='', spin=True)"""
    z = 30

    def __init__(self, x, y, r, t_in, wedge=0.18, wedge_t=None, label="", spin=True, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.wedge, self.wedge_t, self.label, self.spin = x, y, r, wedge, wedge_t, label, spin

    def bounds(self, res):
        R = self.r * 1.3
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def texts_for_check(self, res):
        out = [("ONE SECOND", self.r * 0.12, "cond", (self.x, self.y - self.r * 0.34))]
        for k in range(1, 10):
            ang = math.radians(k * 36 - 90)
            out.append((f".{k}", self.r * 0.13, "cond", (self.x + math.cos(ang) * self.r * 0.69,
                                                         self.y + math.sin(ang) * self.r * 0.69 + self.r * 0.045)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + r * 0.04, y + r * 0.06, r, paint((40, 28, 16), 0.32 * a, blur=r * 0.05))
        c.drawCircle(x, y, r, paint(PAPER, a))
        c.drawCircle(x, y, r * 0.985, paint((176, 164, 142), 0.7 * a, stroke=r * 0.012))
        c.drawCircle(x, y, r * 0.86, paint(INK, 0.5 * a, stroke=r * 0.008))
        wv = ramp(t, self.wedge_t, 0.3) if self.wedge_t is not None else 1.0
        if wv > 0:
            p_ = skia.Path(); p_.moveTo(x, y)
            p_.arcTo(skia.Rect.MakeXYWH(x - r * 0.86, y - r * 0.86, r * 1.72, r * 1.72), -90, 360 * self.wedge * wv, False)
            p_.close()
            c.drawPath(p_, paint(ACCENT, 0.88 * a))
        for k in range(100):
            ang = math.radians(k * 3.6 - 90)
            l0 = 0.86 if k % 10 else 0.80
            ca, sa = math.cos(ang), math.sin(ang)
            c.drawLine(x + ca * r * l0, y + sa * r * l0, x + ca * r * 0.93, y + sa * r * 0.93,
                       paint(INK, 0.85 * a, stroke=r * (0.010 if k % 10 else 0.018)))
        for k in range(10):
            ang = math.radians(k * 36 - 90)
            lab = "0" if k == 0 else f".{k}"
            draw_text(c, res, lab, x + math.cos(ang) * r * 0.69, y + math.sin(ang) * r * 0.69 + r * 0.045, r * 0.13, "cond",
                      INK, a, 0.0, "center")
        draw_text(c, res, "ONE SECOND", x, y - r * 0.34, r * 0.12, "cond", MUTE, a, 0.08, "center")
        if self.label:
            draw_text(c, res, self.label, x, y + r * 0.44, r * 0.115, "cond", MUTE, a, 0.04, "center")
        ang = math.radians(((t % 1.0) if self.spin else 0.0) * 360 - 90)
        ca, sa = math.cos(ang), math.sin(ang)
        hp = skia.Path()
        L_ = r * 0.80
        hp.moveTo(x + ca * L_, y + sa * L_)
        hp.lineTo(x - sa * r * 0.035 - ca * r * 0.16, y + ca * r * 0.035 - sa * r * 0.16)
        hp.lineTo(x + sa * r * 0.035 - ca * r * 0.16, y - ca * r * 0.035 - sa * r * 0.16)
        hp.close()
        c.drawPath(_xf(hp, skia.Matrix.Translate(r * 0.02, r * 0.03)), paint((40, 28, 16), 0.35 * a, blur=r * 0.012))
        c.drawPath(hp, paint(INK, a))
        c.drawCircle(x, y, r * 0.055, _vgrad(x - r * 0.05, y - r * 0.05, x + r * 0.05, y + r * 0.05,
                                             [(250, 226, 150), (190, 150, 70), (120, 86, 30)], None, a))


class WatchCounter(Item):
    """A printed counter whose value is a function of t (fn(t)), formatted by fmt; it steps (never rolls through values
    the function does not give). (x, y) = baseline anchor. WatchCounter(x, y, size, fn, t_in, fmt=str, font='fig',
    rgb=INK, align='left', sample='...') (sample = the widest text, for the checks)"""
    z = 70

    def __init__(self, x, y, size, fn, t_in, fmt=str, font="fig", rgb=None, align="left", sample="", t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.size, self.fn, self.fmt, self.font = x, y, size, fn, fmt, font
        self.rgb, self.align, self.sample = rgb or INK, align, sample

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 3000, self.y - self.size * 1.5, 6000, self.size * 2)

    def texts_for_check(self, res, t=None):
        s = self.sample or self.fmt(self.fn(t or 0.0))
        w = kit.text_width(res, s, self.size, self.font, 0.0)
        cx = self.x + w / 2 if self.align == "left" else self.x - w / 2 if self.align == "right" else self.x
        return [(s, self.size, self.font, (cx, self.y))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        draw_text(c, res, self.fmt(self.fn(t)), self.x, self.y, self.size, self.font, self.rgb, a, 0.0, self.align)


def _tile_periodic(c, img, rect, tile, off=(0.0, 0.0)):
    """tile a PERIODIC image (no seams: the sampler may read across the tile edge, which wraps by design)"""
    nw, nh = img.width(), img.height()
    src = skia.Rect.MakeLTRB(0, 0, nw, nh)
    ox, oy = off
    x0 = math.floor((rect.left() - ox) / tile) * tile + ox
    y0 = math.floor((rect.top() - oy) / tile) * tile + oy
    c.save(); c.clipRect(rect, skia.ClipOp.kIntersect, True)
    p = skia.Paint()
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, src, skia.Rect.MakeXYWH(x, y, tile, tile), SAMPLING, p, skia.Canvas.kFast_SrcRectConstraint)
            x += tile
        y += tile
    c.restore()


class DotField(Item):
    """THE UNIT at TRUE SCALE: one dot = one person. `groups` blocks side by side, each cols x rows dots at `pitch` world
    px holding n dots (its last row cut short), `gutter` world px between blocks; heads=True puts ONE coral dot (the same
    size: one person) centred above each block, `head_gap` above it (lit at coral_t; ringed by the chapter). Laid out pale
    (GHOST) from t_in, printed in ink row by row from print_t over `reveal` s. A flat printed tone when the dots are finer
    than 1.6 screen px (no moire), the dots themselves when the camera comes close. (x, y) = TOP-LEFT of block 0's dots.
    .dot_xy(i, g=0), .head_xy(g), .rect(), .width(). DotField(x, y, cols, rows, n, pitch, t_in, groups=1, gutter=0,
    heads=False, print_t=None, coral=0, coral_t=None, reveal=0.9)"""
    z = 26
    TN = 64

    def __init__(self, x, y, cols, rows, n, pitch, t_in, groups=1, gutter=0.0, heads=False, head_gap=60.0, print_t=None,
                 coral=0, coral_t=None, reveal=0.9, r_frac=0.37, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.rows, self.n, self.p = x, y, cols, rows, n, pitch
        self.groups, self.gutter, self.heads, self.head_gap = groups, gutter, heads, head_gap
        self.print_t, self.coral, self.coral_t, self.reveal, self.r_frac = print_t, coral, coral_t, reveal, r_frac
        assert cols * (rows - 1) < n <= cols * rows

    def gx(self, g):
        return self.x + g * (self.cols * self.p + self.gutter)

    def width(self):
        return self.groups * self.cols * self.p + (self.groups - 1) * self.gutter

    def rect(self):
        return skia.Rect.MakeXYWH(self.x, self.y, self.width(), self.rows * self.p)

    def dot_xy(self, i, g=0):
        return self.gx(g) + (i % self.cols + 0.5) * self.p, self.y + (i // self.cols + 0.5) * self.p

    def head_xy(self, g):
        return self.gx(g) + self.cols * self.p / 2, self.y - self.head_gap

    def bounds(self, res):
        return self.rect().makeOutset(300, 300)

    def cues(self):
        return [("ticks", self.print_t, 0.3, {"dur": self.reveal})] if (self.sfx and self.print_t is not None) else []

    def _field(self, c, rgb, a, y_cut=None):
        m = c.getTotalMatrix()
        sp = self.p * (abs(m.getScaleX()) + abs(m.getSkewX()))          # screen px per dot
        w = clamp((sp - 1.6) / 1.0)                                       # 0: a flat printed tone, 1: dots
        tone = _mix(PAPER, rgb, math.pi * self.r_frac ** 2)
        tile = dot_tile(self.TN, 512, self.r_frac, rgb)
        last_n = self.n - self.cols * (self.rows - 1)
        view = c.getLocalClipBounds()
        for g in range(self.groups):
            x0 = self.gx(g)
            full = skia.Rect.MakeLTRB(x0, self.y, x0 + self.cols * self.p, self.y + (self.rows - 1) * self.p)
            part = skia.Rect.MakeLTRB(x0, full.bottom(), x0 + last_n * self.p, full.bottom() + self.p)
            for S in (full, part):
                if y_cut is not None:
                    S = skia.Rect.MakeLTRB(S.left(), S.top(), S.right(), min(S.bottom(), y_cut))
                if S.width() <= 0 or S.height() <= 0 or not _rect_hit(S, view):
                    continue
                if w < 1:
                    c.drawRect(S, paint(tone, a * (1 - w)))
                if w > 0:
                    c.saveLayerAlpha(S, int(255 * clamp(a * w)))                  # one layer: no darker seams
                    _tile_periodic(c, tile, S, self.TN * self.p, off=(x0, self.y))
                    c.restore()

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = self.rect()
        c.save(); c.clipRect(res.view.makeOutset(50, 50))
        u = ramp(t, self.print_t, self.reveal) if self.print_t is not None else 1.0
        if u < 1:
            self._field(c, GHOST, a)
        if u > 0:
            self._field(c, INK, a, y_cut=R.top() + R.height() * ease_in_out(u) if u < 1 else None)
        v = ramp(t, self.coral_t, 0.3) if self.coral_t is not None else 1.0
        rr = self.p * self.r_frac
        if v > 0:
            if self.heads:
                for g in range(self.groups):
                    hx, hy = self.head_xy(g)
                    c.drawCircle(hx, hy, rr, paint(ACCENT, a * v))
            for i in range(self.coral):
                dx, dy = self.dot_xy(i)
                c.drawCircle(dx, dy, rr * 1.06, paint(PAPER, a))
                c.drawCircle(dx, dy, rr, paint(ACCENT, a * v))
        c.restore()


class Callout(Item):
    """A magnifier callout for a DotField: a small coral ring round (x0, y0) radius r0 on the field, and a big paper disc
    at (x1, y1) radius r1 showing the dots inside that ring enlarged (the first `coral` dots coral), joined by two
    tangent lines. Callout(field, x0, y0, r0, x1, y1, r1, t_in, coral=0)"""
    z = 52

    def __init__(self, field, x0, y0, r0, x1, y1, r1, t_in, coral=0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.f, self.x0, self.y0, self.r0, self.x1, self.y1, self.r1, self.coral = field, x0, y0, r0, x1, y1, r1, coral

    def bounds(self, res):
        l = min(self.x0 - self.r0, self.x1 - self.r1); r = max(self.x0 + self.r0, self.x1 + self.r1)
        t = min(self.y0 - self.r0, self.y1 - self.r1); b = max(self.y0 + self.r0, self.y1 + self.r1)
        return skia.Rect.MakeLTRB(l - 200, t - 200, r + 200, b + 200)

    def cues(self):
        return [("pop", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.45)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        m = self.r1 / self.r0
        dx, dy = self.x1 - self.x0, self.y1 - self.y0
        d = math.hypot(dx, dy)
        if d > self.r0 + self.r1:
            base = math.atan2(dy, dx)
            off = math.asin(clamp((self.r1 - self.r0) / d, -1, 1))
            for sgn in (1, -1):
                ang = base + sgn * (math.pi / 2 + off)
                p0 = (self.x0 + math.cos(ang) * self.r0, self.y0 + math.sin(ang) * self.r0)
                p1 = (self.x1 + math.cos(ang) * self.r1, self.y1 + math.sin(ang) * self.r1)
                c.drawLine(p0[0], p0[1], p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u,
                           paint(ACCENT, 0.8 * a, stroke=6))
        c.drawCircle(self.x0, self.y0, self.r0, paint(ACCENT, a, stroke=max(5.0, self.r0 * 0.14)))
        R1 = self.r1 * u
        if R1 < 5:
            return
        c.drawCircle(self.x1 + 18, self.y1 + 26, R1, paint((40, 28, 16), 0.3 * a, blur=20))
        c.drawCircle(self.x1, self.y1, R1, paint(PAPER, a))
        c.save()
        clip = skia.Path(); clip.addCircle(self.x1, self.y1, R1 * 0.97); c.clipPath(clip, skia.ClipOp.kIntersect, True)
        f = self.f
        rr = f.p * f.r_frac * m * u
        for g in range(f.groups):
            gx0 = f.gx(g)
            if gx0 > self.x0 + self.r0 or gx0 + f.cols * f.p < self.x0 - self.r0:
                continue
            i0 = int((self.x0 - self.r0 - gx0) / f.p) - 1; i1 = int((self.x0 + self.r0 - gx0) / f.p) + 1
            j0 = int((self.y0 - self.r0 - f.y) / f.p) - 1; j1 = int((self.y0 + self.r0 - f.y) / f.p) + 1
            for j in range(max(0, j0), min(f.rows, j1 + 1)):
                for i in range(max(0, i0), min(f.cols, i1 + 1)):
                    k = j * f.cols + i
                    if k >= f.n:
                        continue
                    px_, py_ = f.dot_xy(k, g)
                    X = self.x1 + (px_ - self.x0) * m * u; Y = self.y1 + (py_ - self.y0) * m * u
                    c.drawCircle(X, Y, rr, paint(ACCENT if (g == 0 and k < self.coral) else INK, a))
            if f.heads:
                hx, hy = f.head_xy(g)
                c.drawCircle(self.x1 + (hx - self.x0) * m * u, self.y1 + (hy - self.y0) * m * u, rr, paint(ACCENT, a))
        c.restore()
        c.drawCircle(self.x1, self.y1, R1, paint(ACCENT, a, stroke=10))


class Flap(Item):
    """A lift-the-flap card: a printed card (lit at lit_t: a coral edge, the letter roundel coral) with a title line, a
    hinged FLAP (dashed cut lines, a thumb notch) over a window, the flap's front text, and a footer. At open_t the flap
    lifts about its top hinge (foreshortened, its shadow growing) and turns over, revealing `under` (a list of
    (text, size, font, rgb)). (x, y) = centre. Flap(x, y, w, h, t_in, lit_t, letter, title, front, footer, under=(),
    open_t=None)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, lit_t, letter, title, front, footer, under=(), open_t=None, t_out=None, z=None,
                 sfx=True, size=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t = x, y, w, h, lit_t
        self.letter, self.title, self.front, self.footer, self.under, self.open_t = letter, title, front, footer, list(under), open_t
        self.size = size or h * 0.17

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 1.5, self.w * 2, self.h * 3)

    def cues(self):
        out = []
        if self.sfx and self.lit_t is not None:
            out.append(("pop", self.lit_t, 0.35, {}))
        if self.sfx and self.open_t is not None:
            out.append(("slide", self.open_t, 0.4, {}))
        return out

    def _fs(self):
        return max(66.0, self.size * 0.78)

    def _geo(self):
        tx = -self.w / 2 + self.h * 0.78
        win = skia.Rect.MakeLTRB(tx, -self.h * 0.10, self.w / 2 - 70, self.h * 0.20)
        return tx, win

    def texts_for_check(self, res, t=None):
        tx, win = self._geo()
        s0 = self.size
        out = [(self.title, s0, "cond", (self.x + tx + kit.text_width(res, self.title, s0, "cond", 0.05) / 2, self.y - self.h * 0.22)),
               (self.footer, self._fs(), "mono", (self.x + tx + kit.text_width(res, self.footer, self._fs(), "mono", 0.04) / 2,
                                                  self.y + self.h * 0.42)),
               (self.letter, self.h * 0.30, "sten", (self.x - self.w / 2 + self.h * 0.40, self.y + self.h * 0.10))]
        opened = self.open_t is not None and t is not None and t >= self.open_t + 0.5
        if not opened and (self.lit_t is None or t is None or t >= self.lit_t):
            out.append((self.front, s0 * 1.05, "fig", (self.x + win.centerX(), self.y + win.centerY() + s0 * 0.36)))
        else:
            for (s_, sz, font, rgb) in self.under[:1]:
                out.append((s_, sz, font, (self.x + win.centerX(), self.y + win.centerY() + sz * 0.36)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        c.save(); c.translate(self.x, self.y)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        draw_card(c, R, a)
        if v > 0:
            c.drawRect(skia.Rect.MakeXYWH(R.left(), R.top(), 30, R.height()), paint(ACCENT, a * v))
        cx_ = -self.w / 2 + self.h * 0.40
        c.drawCircle(cx_, 0, self.h * 0.26, paint(_mix((214, 206, 190), ACCENT, v), a))
        draw_text(c, res, self.letter, cx_, self.h * 0.10, self.h * 0.30, "sten", _mix((160, 150, 134), (255, 248, 240), v), a, 0.0, "center")
        tx, win = self._geo()
        s0 = self.size
        draw_text(c, res, self.title, tx, -self.h * 0.22, s0, "cond", _mix((166, 158, 142), INK, v), a, 0.05, "left")
        draw_text(c, res, self.footer, tx, self.h * 0.42, self._fs(), "mono", _mix((176, 168, 152), MUTE, v), a, 0.04, "left")
        # the window (what lies under the flap)
        c.drawRect(win, paint((228, 220, 202), a))
        for (i, (s_, sz, font, rgb)) in enumerate(self.under):
            draw_text(c, res, s_, win.centerX(), win.centerY() + sz * 0.36 + i * sz * 1.25, sz, font, rgb, a, 0.02, "center")
        u = ease_in_out(ramp(t, self.open_t, 0.6)) if self.open_t is not None else 0.0
        ang = u * math.pi                                         # 0 closed .. pi turned over above the hinge
        hgt = win.height() * math.cos(ang)
        if hgt > 0:
            F_ = skia.Rect.MakeLTRB(win.left(), win.top(), win.right(), win.top() + hgt)
            c.drawRect(F_.makeOffset(10, 14 + 60 * math.sin(ang)), paint((40, 28, 16), (0.25 + 0.25 * math.sin(ang)) * a, blur=12 + 30 * math.sin(ang)))
            c.drawRect(F_, paint(_mix(PAPER, (252, 248, 238), math.sin(ang)), a))
            dp = paint((150, 136, 112), 0.8 * a, stroke=4); dp.setPathEffect(skia.DashPathEffect.Make([22, 14], 0))
            c.drawRect(F_, dp)
            if u < 0.2:
                c.drawCircle(win.centerX(), win.top() + hgt, 20, paint((200, 190, 170), a))
                if v > 0:                                         # the front's words stay hidden until lit
                    draw_text(c, res, self.front, win.centerX(), win.centerY() + s0 * 0.36, s0 * 1.05, "fig",
                              ACCENT_DEEP, a * v * (1 - u * 5), 0.02, "center")
        else:
            F_ = skia.Rect.MakeLTRB(win.left(), win.top() + hgt, win.right(), win.top())
            c.drawRect(F_.makeOffset(10, 20), paint((40, 28, 16), 0.3 * a, blur=16))
            c.drawRect(F_, paint((236, 228, 212), a))
            c.drawRect(F_, paint((150, 136, 112), 0.6 * a, stroke=4))
        c.restore()


class PerfStrip(Item):
    """A perforated sheet of n squares of card (one square = a stated sum) in rows of `cols` (the last row cut short),
    perforations dashed between them. Laid out from t_in (the squares drop in one by one); lit = [(k0, k1, t)]: squares
    k0..k1-1 tinted coral from t; tear = (k0, k1, t, dx, dy): those squares come away as ONE piece at t (a lift, a
    shadow) and move by (dx, dy). (x, y) = TOP-LEFT of square 0. .sq_xy(k) = square k's centre (unmoved).
    PerfStrip(x, y, n, t_in, cols=None, sq=84, gap=8, lit=(), tear=None)"""
    z = 30

    def __init__(self, x, y, n, t_in, cols=None, sq=84.0, gap=8.0, lit=(), tear=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.sq, self.gap, self.lit, self.tear = x, y, n, sq, gap, list(lit), tear
        self.cols = cols or n

    def sq_xy(self, k):
        pc = self.sq + self.gap
        return self.x + (k % self.cols) * pc + self.sq / 2, self.y + (k // self.cols) * pc + self.sq / 2

    def width(self):
        return min(self.n, self.cols) * (self.sq + self.gap) - self.gap

    def height(self):
        return ((self.n - 1) // self.cols + 1) * (self.sq + self.gap) - self.gap

    def offset(self, t):
        if not self.tear:
            return 0.0, 0.0, 0.0
        k0, k1, tt, dx, dy = self.tear
        u = ease_in_out(ramp(t, tt, 0.8))
        return dx * u, dy * u, math.sin(math.pi * u)

    def _moving(self, k):
        return bool(self.tear and self.tear[0] <= k < self.tear[1])

    def bounds(self, res):
        m = abs(self.tear[3]) + abs(self.tear[4]) if self.tear else 0
        return skia.Rect.MakeXYWH(self.x - 200 - m, self.y - 200 - m, self.width() + 400 + 2 * m, self.height() + 400 + 2 * m)

    def cues(self):
        out = [("tick", t, 0.3, {}) for (_, _, t) in self.lit] if self.sfx else []
        if self.sfx and self.tear:
            out.append(("tear", self.tear[2], 0.5, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t_in - 0.01:
            return
        ox, oy, lift = self.offset(t)
        pos = {}
        for k in range(self.n):
            u = ease_out_cubic(ramp(t, self.t_in + k * 0.012, 0.25))
            if u <= 0:
                continue
            mv = self._moving(k)
            x, y = self.sq_xy(k)
            x += ox if mv else 0.0
            y += (oy if mv else 0.0) - (1 - u) * 50
            pos[k] = (x, y, u)
            v = 0.0
            for (k0, k1, tl) in self.lit:
                if k0 <= k < k1:
                    v = max(v, ramp(t, tl + (k - k0) * 0.01, 0.25))
            R = skia.Rect.MakeXYWH(x - self.sq / 2, y - self.sq / 2, self.sq, self.sq)
            lf = lift if mv else 0.0
            sh = 16 + 60 * lf
            c.drawRect(R.makeOffset(sh * 0.7, sh), paint((40, 28, 16), (0.22 + 0.15 * lf) * a * u, blur=10 + 14 * lf))
            c.drawRect(R, paint(_mix(PAPER, ACCENT, 0.85 * v), a * u))
            c.drawRect(R, paint(_mix((176, 164, 142), ACCENT_DEEP, v), 0.7 * a * u, stroke=3))
        dp = paint((150, 136, 112), 0.6 * a, stroke=3); dp.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
        h = self.sq / 2
        for k, (x, y, u) in pos.items():
            for nb, (ddx, ddy) in (((k + 1) if (k + 1) % self.cols else None, (1, 0)), (k + self.cols, (0, 1))):
                if nb is None or nb not in pos or self._moving(nb) != self._moving(k):
                    continue
                if ddx:
                    xr = x + h + self.gap / 2
                    c.drawLine(xr, y - h, xr, y + h, dp)
                else:
                    yb = y + h + self.gap / 2
                    c.drawLine(x - h, yb, x + h, yb, dp)


class RotaryPhone(Item):
    """A cut-paper rotary telephone seen from above (silent): a rounded base, the handset across its top, the dial with ten
    finger holes and a blank centre card, a coiled cord to the left. Layered card pieces with soft shadows. (x, y) =
    centre of the base; w = base width. RotaryPhone(x, y, w, t_in)"""
    z = 30

    def __init__(self, x, y, w, t_in, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w = x, y, w

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w * 1.2, self.y - self.w, self.w * 2.4, self.w * 2)

    def _piece(self, c, path, a, fill=PAPER, lift=1.0):
        c.drawPath(_xf(path, skia.Matrix.Translate(14 * lift, 20 * lift)), paint((40, 28, 16), 0.30 * a, blur=12 * lift))
        c.drawPath(path, paint(fill, a))
        c.drawPath(path, paint((96, 84, 70), 0.85 * a, stroke=4))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w = self.x, self.y, self.w
        h = w * 0.86
        # the cord: a coil from the base's left to the handset's end
        cp = skia.Path()
        for i in range(60):
            u = i / 59
            px_ = x - w * 0.50 - w * 0.22 * math.sin(u * math.pi) + 26 * math.cos(u * 40)
            py_ = y + h * 0.10 - u * h * 0.55 + 26 * math.sin(u * 40)
            (cp.moveTo if i == 0 else cp.lineTo)(px_, py_)
        c.drawPath(_xf(cp, skia.Matrix.Translate(10, 14)), paint((40, 28, 16), 0.25 * a, stroke=14, blur=6))
        c.drawPath(cp, paint((96, 84, 70), 0.9 * a, stroke=10))
        base = skia.Path()
        base.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), w * 0.16, w * 0.16))
        self._piece(c, base, a, PAPER)
        dial = skia.Path(); dial.addCircle(x, y + h * 0.10, w * 0.30)
        self._piece(c, dial, a, (234, 226, 208), 0.6)
        for k in range(10):
            ang = math.radians(-60 + k * 27)
            c.drawCircle(x + math.cos(ang) * w * 0.21, y + h * 0.10 + math.sin(ang) * w * 0.21, w * 0.047,
                         paint((120, 106, 86), 0.85 * a))
        c.drawCircle(x, y + h * 0.10, w * 0.11, paint(PAPER, a))
        c.drawCircle(x, y + h * 0.10, w * 0.11, paint((96, 84, 70), 0.8 * a, stroke=4))
        hs = skia.Path()
        hw, hh = w * 0.62, w * 0.11
        hs.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - hw, y - h * 0.52, hw * 2, hh * 1.3), hh * 0.6, hh * 0.6))
        for sx in (-1, 1):
            hs.addOval(skia.Rect.MakeXYWH(x + sx * hw - w * 0.17, y - h * 0.52 - w * 0.07, w * 0.34, w * 0.30))
        hs2 = skia.Path()
        for q in (hs,):
            hs2 = q
        self._piece(c, hs2, a, (232, 224, 206), 1.2)


class MonthPull(Item):
    """A pull-out paper strip of 12 month tabs (J F M ... D) that slides out to the right from under an object between
    pull_t and pull_t + dur; its left end stays hidden under the object (x = the object's right edge). (x, y) = where the
    strip comes out, its vertical centre. lit_t paints the 12 tabs' top edge coral. MonthPull(x, y, w, h, t_in, pull_t)"""
    z = 28
    MONTHS = tuple("JFMAMJJASOND")

    def __init__(self, x, y, w, h, t_in, pull_t, dur=1.0, lit_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.pull_t, self.dur, self.lit_t = x, y, w, h, pull_t, dur, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 2, self.w * 2.2, self.h * 4)

    def cues(self):
        return [("slide", self.pull_t, 0.4, {})] if self.sfx else []

    def texts_for_check(self, res, t=None):
        if t is not None and t < self.pull_t + self.dur:
            return []
        cw = self.w / 12
        return [(m, self.h * 0.42, "cond", (self.x + (i + 0.5) * cw, self.y + self.h * 0.15)) for i, m in enumerate(self.MONTHS)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.pull_t, self.dur))
        off = (1 - u) * self.w
        c.save(); c.clipRect(skia.Rect.MakeLTRB(self.x, self.y - self.h, self.x + self.w + 400, self.y + self.h))
        c.translate(-off, 0)
        R = skia.Rect.MakeXYWH(self.x, self.y - self.h / 2, self.w, self.h)
        draw_card(c, R, a)
        cw = self.w / 12
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 0.0
        for i, m in enumerate(self.MONTHS):
            x0 = self.x + i * cw
            if i:
                c.drawLine(x0, R.top() + 10, x0, R.bottom() - 10, paint((150, 136, 112), 0.6 * a, stroke=3))
            draw_text(c, res, m, x0 + cw / 2, self.y + self.h * 0.15, self.h * 0.42, "cond", INK, a, 0.0, "center")
        if v > 0:
            c.drawRect(skia.Rect.MakeXYWH(R.left(), R.top(), R.width(), 22), paint(ACCENT, a * v))
        c.restore()


class QuoteMark(Item):
    """A big printed coral opening quotation mark (the quote itself is spoken, not typed). (x, y) = its baseline left.
    QuoteMark(x, y, size, t_in)"""
    z = 40

    def __init__(self, x, y, size, t_in, rgb=None, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.size, self.rgb = x, y, size, rgb or ACCENT

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 100, self.y - self.size * 1.2, self.size * 1.4, self.size * 1.4)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a > 0:
            draw_text(c, res, "\u201c", self.x, self.y + self.size * 0.55, self.size, "fig", self.rgb, a, 0.0, "left")
