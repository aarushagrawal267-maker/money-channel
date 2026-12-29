# ====================================================================== stage-2 items (chapters II-III: real objects on the trays)

def _keys_at(keys, t):
    """keys = [(t, x, y, rot)] sorted: eased position between keys; returns x, y, rot, moving (0..1 bump)"""
    if t <= keys[0][0]:
        return keys[0][1], keys[0][2], keys[0][3], 0.0
    for (t0, x0, y0, r0), (t1, x1, y1, r1) in zip(keys, keys[1:]):
        if t0 <= t <= t1:
            if abs(x1 - x0) + abs(y1 - y0) + abs(r1 - r0) < 0.5:
                return x0, y0, r0, 0.0
            u = ease_in_out((t - t0) / max(1e-6, t1 - t0))
            return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, r0 + (r1 - r0) * u, math.sin(math.pi * u)
    k = keys[-1]
    return k[1], k[2], k[3], 0.0


SLIP_W, SLIP_H = 760.0, 240.0


class Slip(Item):
    """A paper ORDER SLIP (a GENERIC EXAMPLE: no company, no ticker): side (BUY / SELL), price, and the stamp the
    exchange puts on it on receipt (a number and a time, mono, in a ruled box). keys = [(t, x, y, rot)]: it slides
    between keys (lifted a little while it moves); stamp_t: the stamp is pressed on (None = blank, 'pre' = stamped
    from the start); tag = (text, t) an orange corner tag (YOURS, LIMIT); lit = [(t_on, t_off)] an orange edge;
    mark = [(t, 'ring')] rings the stamp. Slip(keys, t_in, side, price, num, time, stamp_t=None, tag=None, lit=())"""
    z = 32

    def __init__(self, keys, t_in, side, price, num="", time="", stamp_t=None, tag=None, lit=(), ring=(), w=SLIP_W,
                 h=SLIP_H, t_out=None, z=None, sfx=True, fade_in=0.25, hide=()):
        super().__init__(t_in, t_out, z, sfx)
        self.hide = list(hide)                                    # [(t0, t1)]: covered (in a pile): not read, not checked
        self.keys = sorted(keys)
        self.side, self.price, self.num, self.time = side, price, num, time
        self.stamp_t, self.tag, self.lit, self.ring, self.w, self.h = stamp_t, tag, list(lit), list(ring), w, h
        self.fade_in = fade_in

    def pos(self, t):
        return _keys_at(self.keys, t)

    def bounds(self, res):
        xs = [k[1] for k in self.keys]; ys = [k[2] for k in self.keys]
        return skia.Rect.MakeLTRB(min(xs) - self.w, min(ys) - self.h * 1.5, max(xs) + self.w, max(ys) + self.h * 1.5)

    def cues(self):
        out = []
        if self.sfx:
            for (t0, x0, y0, _), (t1, x1, y1, _) in zip(self.keys, self.keys[1:]):
                if abs(x1 - x0) + abs(y1 - y0) > 1 and t0 >= self.t_in:
                    out.append(("slide", t0, 0.10, {}))
        return out

    def _stamped(self, t):
        if self.stamp_t == "pre":
            return 1.0
        if self.stamp_t is None:
            return 0.0
        return ramp(t, self.stamp_t, 0.06)

    def texts_for_check(self, res, t=None):
        if t is not None:
            if any(h0 <= t < h1 for (h0, h1) in self.hide) or self.pos(t)[3] > 0.02:
                return []                                         # covered by a later slip in a pile, or sliding
        x, y, rot, _ = self.pos(self.keys[-1][0] if t is None else t)
        L = x - self.w / 2
        ws = kit.text_width(res, self.side, 76, "cond", 0.06); wp = kit.text_width(res, self.price, 104, "fig", 0.0)
        out = [(self.side, 76, "cond", (L + 70 + ws / 2, y - self.h / 2 + 92)),
               (self.price, 104, "fig", (L + 70 + wp / 2, y + self.h / 2 - 46))]
        if t is None or self._stamped(t) > 0.5:
            sx = L + self.w - 160
            out += [(self.num, 66, "mono", (sx, y - 12)), (self.time, 66, "mono", (sx, y + 66))]
        if self.tag and (t is None or t >= self.tag[1]):
            xs = L + 70 + kit.text_width(res, self.side + " · ", 76, "cond", 0.06)
            wt = kit.text_width(res, self.tag[0], 76, "cond", 0.06)
            out.append((self.tag[0], 76, "cond", (xs + wt / 2, y - self.h / 2 + 92)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, self.fade_in)
        if a <= 0:
            return
        x, y, rot, mv = self.pos(t)
        w, h = self.w, self.h
        lift = mv
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(1 + 0.04 * lift, 1 + 0.04 * lift)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.drawRect(R.makeOffset(12 + 30 * lift, 18 + 44 * lift), paint((10, 14, 14), (0.30 + 0.08 * lift) * a, blur=12 + 18 * lift))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 700.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((150, 140, 120), 0.55 * a, stroke=4))
        # the side band: BUY solid ink, SELL an open band with ink edges
        band = skia.Rect.MakeXYWH(-w / 2, -h / 2, 34, h)
        if self.side == "BUY":
            c.drawRect(band, paint(INK, 0.88 * a))
        else:
            c.drawRect(band, paint((226, 222, 212), a))
            c.drawRect(band.makeInset(5, 5), paint(INK, 0.85 * a, stroke=8))
        L = -w / 2 + 70
        draw_text(c, res, self.side, L, -h / 2 + 92, 76, "cond", MUTE, a, 0.06, "left")
        if self.tag and t >= self.tag[1]:                         # the inline tag: "BUY · YOURS", "BUY · LIMIT"
            u = ramp(t, self.tag[1], 0.25)
            xs = L + kit.text_width(res, self.side + " · ", 76, "cond", 0.06)
            draw_text(c, res, "·", L + kit.text_width(res, self.side + " ", 76, "cond", 0.06), -h / 2 + 92, 76, "cond", MUTE, a * u, 0.0, "left")
            draw_text(c, res, self.tag[0], xs, -h / 2 + 92, 76, "cond", ACCENT_DEEP, a * u, 0.06, "left")
        draw_text(c, res, self.price, L, h / 2 - 46, 104, "fig", INK, a, 0.0, "left")
        # the receipt stamp: a ruled box, the number and the time (pressed on at stamp_t)
        s = self._stamped(t)
        if s > 0:
            k = 1.0 + 0.25 * (1 - ease_out_cubic(ramp(t, self.stamp_t, 0.12))) if self.stamp_t not in (None, "pre") else 1.0
            sx = w / 2 - 160
            c.save(); c.translate(sx, 10); c.rotate(-4); c.scale(k, k)
            ink = (52, 58, 78)
            B = skia.Rect.MakeXYWH(-120, -98, 240, 196)
            c.drawRoundRect(B, 14, 14, paint(ink, 0.80 * a * s, stroke=7))
            c.drawRoundRect(B.makeInset(14, 14), 8, 8, paint(ink, 0.45 * a * s, stroke=3))
            draw_text(c, res, self.num, 0, -22, 66, "mono", ink, 0.92 * a * s, 0.0, "center")
            draw_text(c, res, self.time, 0, 56, 66, "mono", ink, 0.92 * a * s, 0.0, "center")
            c.restore()
            for (tr, kind) in self.ring:
                u = ease_out_cubic(ramp(t, tr, 0.3))
                if u > 0:
                    R2 = skia.Rect.MakeXYWH(sx - 165, 10 - 140, 330, 280)
                    p = paint(ACCENT, a, stroke=12); _chalky(p, True)
                    ov = skia.Path(); ov.addOval(R2)
                    c.drawPath(partial_path(ov, u), p)
        # orange edge when lit
        lv = 0.0
        for (t_on, t_off) in self.lit:
            lv = max(lv, ramp(t, t_on, 0.25) * (1 - (ramp(t, t_off, 0.3) if t_off is not None else 0.0)))
        if lv > 0:
            c.drawRect(R.makeOutset(10, 10), paint(ACCENT, a * lv, stroke=14))
        c.restore()


class Stamper(Item):
    """A rubber stamp (a turned wooden knob on a rubber block, seen from above) resting on its ink pad (a steel tin).
    hits = [(t, x, y)]: it lifts off, travels, presses at t (the slip's stamp is pressed on at the same t) and, after
    the last hit, goes back to the pad. Stamper(pad_xy, hits, t_in, travel=0.22)"""
    z = 50

    def __init__(self, pad_xy, hits, t_in, t_out=None, travel=0.22, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.pad = pad_xy
        self.hits = sorted(hits)
        self.travel = travel
        px, py = pad_xy
        keys = [(t_in - 1.0, px, py, 0.0)]
        prev = (px, py)
        for i, (th, hx, hy) in enumerate(self.hits):
            t_dep = th - self.travel
            if t_dep > keys[-1][0] + 0.02:
                keys.append((t_dep, prev[0], prev[1], 0.0))
            keys.append((th, hx, hy, 0.0))
            keys.append((th + 0.07, hx, hy, 0.0))
            prev = (hx, hy)
            nxt = self.hits[i + 1][0] if i + 1 < len(self.hits) else None
            if nxt is None or nxt - th >= 2 * self.travel + 0.22:        # back to the pad (re-inked) between hits
                keys.append((th + 0.07 + self.travel, px, py, 0.0))
                prev = (px, py)
        self.keys = keys

    def bounds(self, res):
        xs = [k[1] for k in self.keys]; ys = [k[2] for k in self.keys]
        return skia.Rect.MakeLTRB(min(xs) - 500, min(ys) - 500, max(xs) + 500, max(ys) + 500)

    def cues(self):
        return [("stamp", th, 0.22, {}) for (th, _, _) in self.hits] if self.sfx else []

    def _lift(self, t):
        """0 resting / pressed, 1 lifted (between hits it rises and falls)"""
        best = 1.0
        for (th, _, _) in self.hits:
            best = min(best, clamp(abs(t - th) / 0.12))
        if not self.hits:
            return 0.0
        x, y, _r, _mv = _keys_at(self.keys, t)
        best = min(best, clamp(math.hypot(x - self.pad[0], y - self.pad[1]) / 180.0))   # it settles on the pad
        return ease_in_out(best)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        # the ink pad (a steel tin with a dark felt pad)
        px, py = self.pad
        P = skia.Rect.MakeXYWH(px - 210, py - 150, 420, 300)
        c.drawRoundRect(P.makeOffset(16, 24), 30, 30, paint((10, 14, 14), 0.35 * a, blur=14))
        c.drawRoundRect(P, 30, 30, _vgrad(0, P.top(), 0, P.bottom(), [STEEL_HI, (176, 180, 184), (120, 126, 130)], [0, 0.5, 1], a))
        c.drawRoundRect(P.makeInset(34, 34), 16, 16, paint((40, 44, 56), a))
        c.drawRoundRect(P.makeInset(34, 34), 16, 16, paint((80, 86, 100), 0.5 * a, stroke=4))
        x, y, _r, _mv = _keys_at(self.keys, t)
        lift = self._lift(t)
        s = 1.0 + 0.10 * lift
        c.save(); c.translate(x, y)
        # shadow grows and moves away as it lifts
        c.drawRoundRect(skia.Rect.MakeXYWH(-150 + 20 + 70 * lift, -95 + 30 + 100 * lift, 300, 190), 24, 24,
                        paint((10, 14, 14), (0.40 - 0.14 * lift) * a, blur=14 + 26 * lift))
        c.scale(s, s)
        B = skia.Rect.MakeXYWH(-150, -95, 300, 190)                    # the wooden mount on the rubber block
        c.drawRoundRect(B, 22, 22, _vgrad(B.left(), B.top(), B.right(), B.bottom(), [(196, 150, 98), (150, 104, 62), (104, 70, 40)], [0, 0.5, 1], a))
        c.drawRoundRect(B, 22, 22, paint((70, 46, 26), 0.8 * a, stroke=5))
        c.drawCircle(14, 20, 92, paint((10, 14, 14), 0.30 * a, blur=10))
        c.drawCircle(0, 0, 90, _vgrad(-90, -90, 90, 90, [(232, 196, 140), (176, 124, 74), (110, 72, 40)], None, a))
        c.drawCircle(-26, -28, 26, paint((255, 238, 200), 0.40 * a))
        c.restore()


class Twine(Item):
    """An orange cord (the relay's tying string) drawn on from a to b with a slight sag; knot=True ties a small knot at
    the middle as it finishes; t_out lets it fall away (fades). Twine(a, b, t_in, dur=0.45, sag=40, width=14)"""
    z = 52

    def __init__(self, a, b, t_in, dur=0.45, sag=40.0, width=14.0, rgb=ACCENT, knot=True, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.dur, self.sag, self.wd, self.rgb, self.knot = a, b, dur, sag, width, rgb, knot

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.a, self.b
        return skia.Rect.MakeLTRB(min(x0, x1) - 300, min(y0, y1) - 300, max(x0, x1) + 300, max(y0, y1) + 300 + self.sag)

    def cues(self):
        return [("pencil", self.t_in, 0.25, {})] if self.sfx else []

    def mid(self):
        (x0, y0), (x1, y1) = self.a, self.b
        return (x0 + x1) / 2, (y0 + y1) / 2 + self.sag / 2

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        (x0, y0), (x1, y1) = self.a, self.b
        p = skia.Path(); p.moveTo(x0, y0); p.quadTo((x0 + x1) / 2, (y0 + y1) / 2 + self.sag, x1, y1)
        part = partial_path(p, u)
        shp = skia.Path(part); shp.offset(10, 16)
        c.drawPath(shp, paint((10, 14, 14), 0.30 * a, stroke=self.wd, blur=6))
        c.drawPath(part, paint(_shade(self.rgb, 0.70), a, stroke=self.wd + 4))
        c.drawPath(part, paint(self.rgb, a, stroke=self.wd))
        tw = paint(_shade(self.rgb, 1.25), 0.75 * a, stroke=self.wd * 0.35)
        tw.setPathEffect(skia.DashPathEffect.Make([self.wd * 0.9, self.wd * 1.1], 0))
        c.drawPath(part, tw)
        if self.knot and u >= 0.999:
            k = ease_out_back(ramp(t, self.t_in + self.dur, 0.25))
            mx, my = self.mid()
            c.drawCircle(mx + 8, my + 12, 30 * k, paint((10, 14, 14), 0.3 * a, blur=6))
            c.drawCircle(mx, my, 30 * k, paint(_shade(self.rgb, 0.80), a))
            tail = paint(self.rgb, a, stroke=self.wd * 0.9)
            c.drawLine(mx, my, mx - 40 * k, my + 90 * k, tail)
            c.drawLine(mx, my, mx + 46 * k, my + 84 * k, tail)


class Paperweight(Item):
    """A brass paperweight (a domed disc seen from above) set down at t_in: it comes down from above (scale 1.35 -> 1,
    the shadow tightening) with a small bounce (sound 'drop'). Paperweight(x, y, r, t_in)"""
    z = 54

    def __init__(self, x, y, r, t_in, t_out=None, z=None, sfx=True):
        super().__init__(t_in - 0.35, t_out, z, sfx)
        self.x, self.y, self.r, self.t_land = x, y, r, t_in

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 2.5, self.y - self.r * 2.5, self.r * 5, self.r * 5)

    def cues(self):
        return [("drop", self.t_land, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.12)
        if a <= 0:
            return
        u = ramp(t, self.t_in, self.t_land - self.t_in)
        h = (1 - u * u)                                              # height above the slip
        if t > self.t_land:
            h = 0.06 * math.sin(math.pi * clamp((t - self.t_land) / 0.22)) * (1 - clamp((t - self.t_land) / 0.22))
        s = 1 + 0.35 * h
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + 26 + 120 * h, y + 36 + 160 * h, r * (1.0 + 0.1 * h), paint((10, 14, 14), (0.45 - 0.25 * h) * a, blur=16 + 40 * h))
        c.save(); c.translate(x, y); c.scale(s, s)
        c.drawCircle(0, 0, r, _vgrad(-r, -r, r, r, [(255, 236, 170), (214, 168, 76), (132, 92, 30)], [0, 0.45, 1], a))
        c.drawCircle(0, 0, r * 0.80, paint((120, 84, 26), 0.45 * a, stroke=6))
        c.drawCircle(-r * 0.32, -r * 0.34, r * 0.28, paint((255, 250, 220), 0.45 * a, blur=10))
        c.restore()


class FaceCard(Item):
    """A paper party card (BUYER / SELLER: never a named or drawn person) lying face up: its title and a NAME line left
    blank; at flip_t it turns over (scale x 1 -> 0 -> 1) to its plain back (a fine cross-hatch and a big '?').
    lit_t: an orange edge. FaceCard(x, y, w, h, t_in, title, flip_t=None, lit_t=None)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, title, flip_t=None, lit_t=None, t_out=None, z=None, sfx=True, back_label="HIDDEN"):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.title, self.flip_t, self.lit_t = x, y, w, h, title, flip_t, lit_t
        self.back_label = back_label

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("slide", self.flip_t, 0.18, {})] if (self.sfx and self.flip_t is not None) else []

    def _phase(self, t):
        if self.flip_t is None:
            return 0.0
        return ease_in_out(ramp(t, self.flip_t, 0.45))

    def texts_for_check(self, res, t=None):
        back = t is not None and self._phase(t) > 0.5
        if back:
            return [("?", 260, "sten", (self.x, self.y + 60)), (self.back_label, 76, "cond", (self.x, self.y + self.h / 2 - 70))]
        return [(self.title, 104, "cond", (self.x, self.y - self.h / 2 + 150)), ("NAME", 76, "cond", (self.x - self.w / 2 + 120, self.y + 70))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        ph = self._phase(t)
        sx = abs(math.cos(math.pi * ph))
        back = ph > 0.5
        lift = math.sin(math.pi * ph)
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y - 30 * lift); c.scale(max(0.02, sx), 1.0)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.drawRoundRect(R.makeOffset(14 + 40 * lift, 20 + 50 * lift), 30, 30, paint((10, 14, 14), 0.32 * a, blur=14 + 20 * lift))
        if not back:
            pp = skia.Paint(); pp.setAlphaf(a)
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, 30, 30), skia.ClipOp.kIntersect, True)
            _tile(c, paper_tex(), R, 700.0, pp, off=(R.left(), R.top()))
            c.restore()
            c.drawRoundRect(R, 30, 30, paint((150, 140, 120), 0.6 * a, stroke=5))
            draw_text(c, res, self.title, 0, -h / 2 + 150, 104, "cond", INK, a, 0.08, "center")
            c.drawLine(-w / 2 + 90, -h / 2 + 200, w / 2 - 90, -h / 2 + 200, paint(MUTE, 0.5 * a, stroke=4))
            draw_text(c, res, "NAME", -w / 2 + 70, 70, 76, "cond", MUTE, a, 0.06, "left")
            ln = paint(MUTE, 0.7 * a, stroke=5); ln.setPathEffect(skia.DashPathEffect.Make([18, 14], 0))
            c.drawLine(-w / 2 + 70, 140, w / 2 - 70, 140, ln)
            c.drawLine(-w / 2 + 70, 260, w / 2 - 70, 260, ln)
        else:
            c.drawRoundRect(R, 30, 30, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(92, 98, 108), (60, 64, 72), (44, 48, 54)], [0, 0.5, 1], a))
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(R.makeInset(30, 30), 18, 18), skia.ClipOp.kIntersect, True)
            hp = paint((150, 156, 166), 0.22 * a, stroke=4)
            for k in range(-30, 30):
                c.drawLine(-w / 2 + k * 46, -h / 2, -w / 2 + k * 46 + h, h / 2, hp)
                c.drawLine(-w / 2 + k * 46, h / 2, -w / 2 + k * 46 + h, -h / 2, hp)
            c.restore()
            c.drawRoundRect(R.makeInset(30, 30), 18, 18, paint((200, 204, 210), 0.5 * a, stroke=4))
            draw_text(c, res, "?", 0, 60, 260, "sten", (236, 238, 240), a, 0.0, "center")
            draw_text(c, res, self.back_label, 0, h / 2 - 70, 76, "cond", (220, 224, 228), a, 0.10, "center")
        if self.lit_t is not None and t >= self.lit_t:
            c.drawRoundRect(R.makeOutset(10, 10), 36, 36, paint(ACCENT, a * ramp(t, self.lit_t, 0.25), stroke=14))
        c.restore()


class DotGrid(Item):
    """A TRUE-SCALE tally: n dots in cols x rows (one dot = one stated unit), laid out as faint rings from t_in and
    filled one by one at `rate` per second from t_fill (dot k at t_fill + k / rate); the newest dots flash orange and
    settle to ink. DotGrid(x, y, cols, rows, t_in, t_fill, rate, pitch=26, r=8)  (x, y) = top-left."""
    z = 30

    def __init__(self, x, y, cols, rows, t_in, t_fill, rate, pitch=26.0, r=8.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.rows, self.t_fill, self.rate, self.pitch, self.r = x, y, cols, rows, t_fill, rate, pitch, r
        self.n = cols * rows

    def width(self):
        return (self.cols - 1) * self.pitch

    def height(self):
        return (self.rows - 1) * self.pitch

    def t_full(self):
        return self.t_fill + self.n / self.rate

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 200, self.width() + 400, self.height() + 400)

    def cues(self):
        return [("ticks", self.t_fill, 0.30, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        P = skia.Rect.MakeXYWH(self.x - 60, self.y - 60, self.width() + 120, self.height() + 120)
        c.drawRect(P.makeOffset(12, 18), paint((10, 14, 14), 0.25 * a, blur=12))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), P, 700.0, pp, off=(P.left(), P.top()))
        c.drawRect(P, paint((150, 140, 120), 0.5 * a, stroke=4))
        k_lit = int(clamp((t - self.t_fill) * self.rate, 0, self.n)) if t >= self.t_fill else 0
        ghost = paint((190, 184, 172), 0.9 * a, stroke=3)
        inkp = paint(INK, 0.92 * a)
        pts_g, pts_i = [], []
        for k in range(self.n):
            cx = self.x + (k % self.cols) * self.pitch
            cy = self.y + (k // self.cols) * self.pitch
            if k < k_lit:
                pts_i.append((k, cx, cy))
            else:
                pts_g.append((cx, cy))
        for (cx, cy) in pts_g:
            c.drawCircle(cx, cy, self.r, ghost)
        for (k, cx, cy) in pts_i:
            age = t - (self.t_fill + k / self.rate)
            if age < 0.18:
                c.drawCircle(cx, cy, self.r * 1.25, paint(ACCENT, a))
            else:
                c.drawCircle(cx, cy, self.r, inkp)


class Bar(Item):
    """One flat bar on a common scale (x = left end, y = centre): the scale's full length w laid out as a faint dashed
    outline from t_in, filled left -> right to w * frac from t_fill over dur. Bar(x, y, w, h, t_in, t_fill, rgb=INK, frac=1)"""
    z = 28

    def __init__(self, x, y, w, h, t_in, t_fill, rgb=INK, dur=0.35, frac=1.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_fill, self.rgb, self.dur, self.frac = x, y, w, h, t_fill, rgb, dur, frac

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 100, self.y - self.h, self.w + 200, self.h * 2)

    def cues(self):
        return [("tick", self.t_fill, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x, self.y - self.h / 2, self.w, self.h)
        g = paint((112, 118, 124), 0.8 * a, stroke=6); g.setPathEffect(skia.DashPathEffect.Make([26, 18], 0))
        c.drawRect(R, paint((255, 255, 255), 0.14 * a))
        c.drawRect(R, g)
        u = ease_out_cubic(ramp(t, self.t_fill, self.dur))
        if u > 0:
            F_ = skia.Rect.MakeXYWH(self.x, self.y - self.h / 2, self.w * self.frac * u, self.h)
            c.drawRect(F_.makeOffset(10, 14), paint((10, 14, 14), 0.25 * a, blur=10))
            c.drawRect(F_, _vgrad(0, F_.top(), 0, F_.bottom(), [_shade(self.rgb, 1.25), self.rgb, _shade(self.rgb, 0.75)], [0, 0.5, 1], a))


class BanyanLeaf(Item):
    """A dried banyan leaf lying on the tray (a prop: ovate, leathery, a blunt tip, a pale midrib and veins), set down
    at t_in (it drifts in a little and settles). BanyanLeaf(x, y, size, t_in, rot=-18)"""
    z = 26

    def __init__(self, x, y, size, t_in, rot=-18.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.size, self.rot = x, y, size, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.size, self.y - self.size, self.size * 2, self.size * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.4)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in, 0.6))
        s = self.size
        c.save(); c.translate(self.x - 60 * (1 - u), self.y - 40 * (1 - u)); c.rotate(self.rot - 8 * (1 - u))
        L, W2 = s * 0.95, s * 0.36                                   # half length, half width
        p = skia.Path()
        p.moveTo(-L, 0)
        p.cubicTo(-L * 0.80, -W2 * 1.15, L * 0.55, -W2 * 1.25, L * 0.92, -W2 * 0.20)
        p.quadTo(L * 1.02, 0, L * 0.92, W2 * 0.20)
        p.cubicTo(L * 0.55, W2 * 1.25, -L * 0.80, W2 * 1.15, -L, 0)
        p.close()
        c.save(); c.translate(26, 40); c.drawPath(p, paint((10, 14, 14), 0.35 * a, blur=16)); c.restore()
        c.drawPath(p, _vgrad(-L, -W2, L, W2, [(186, 160, 102), (150, 122, 70), (112, 86, 48)], [0, 0.55, 1], a))
        c.drawPath(p, paint((92, 70, 38), 0.75 * a, stroke=6))
        vein = paint((222, 204, 160), 0.80 * a, stroke=9)
        c.drawLine(-L - 70, 4, L * 0.88, 0, vein)                    # the midrib and a short stalk
        thin = paint((212, 192, 146), 0.55 * a, stroke=4)
        for k in range(1, 7):
            xk = -L + 2 * L * k / 7.4
            for sgn in (-1, 1):
                q = skia.Path(); q.moveTo(xk, 0)
                q.quadTo(xk + L * 0.10, sgn * W2 * 0.45, xk + L * 0.24, sgn * W2 * 0.78)
                c.drawPath(q, thin)
        c.restore()


class StrongBox(Item):
    """A steel strongbox lying on the tray, seen from above, shut with a brass padlock. unlock_t: the shackle lifts and
    the lock drops away; open_t: the lid (hinged at the box's top edge) swings up and over (its projection shrinks to the
    hinge, then shows its lining beyond it) and the dark felt inside shows (self.inner, a world rect, takes a slip drawn
    on top by the caller). StrongBox(x, y, w, h, t_in, unlock_t, open_t)"""
    z = 27

    def __init__(self, x, y, w, h, t_in, unlock_t, open_t, t_out=None, z=None, sfx=True, label=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.unlock_t, self.open_t, self.label = x, y, w, h, unlock_t, open_t, label
        self.inner = skia.Rect.MakeXYWH(x - w / 2 + 70, y - h / 2 + 70, w - 140, h - 140)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 1.6, self.w * 2, self.h * 3)

    def cues(self):
        return [("click", self.unlock_t, 0.35, {}), ("slide", self.open_t, 0.25, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        c.drawRoundRect(R.makeOffset(40, 56), 40, 40, paint((10, 14, 14), 0.45 * a, blur=30))
        c.drawRoundRect(R, 40, 40, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(150, 156, 162), (104, 110, 116), (70, 74, 80)], [0, 0.5, 1], a))
        c.drawRoundRect(R, 40, 40, paint((40, 44, 48), 0.8 * a, stroke=8))
        # the inside (dark felt), seen once the lid moves
        ang = 100.0 * ease_in_out(ramp(t, self.open_t, 0.6))
        if ang > 0:
            I = self.inner
            c.drawRoundRect(I, 20, 20, paint((36, 38, 44), a))
            c.drawRoundRect(I, 20, 20, paint((14, 16, 20), 0.7 * a, stroke=10, blur=6))
        # the lid: hinged at the top edge
        cosv = math.cos(math.radians(ang))
        top = R.top()
        ly = top + h * cosv
        if ang < 90:
            Lr = skia.Rect.MakeLTRB(R.left(), top, R.right(), ly)
            if Lr.height() > 2:
                c.drawRoundRect(Lr, 40, 40, _vgrad(Lr.left(), Lr.top(), Lr.right(), Lr.bottom(),
                                                   [(214, 218, 222), (168, 174, 178), (120, 126, 130)], [0, 0.5, 1], a))
                c.drawRoundRect(Lr, 40, 40, paint((60, 64, 68), 0.8 * a, stroke=8))
                for rx in (Lr.left() + 70, Lr.right() - 70):            # rivets
                    for ry in (Lr.top() + 60, Lr.bottom() - 60):
                        if Lr.height() > 160:
                            c.drawCircle(rx, ry, 14, paint((90, 94, 98), a))
                            c.drawCircle(rx - 4, ry - 4, 6, paint((240, 240, 240), 0.6 * a))
                if self.label and Lr.height() > h * 0.5:
                    draw_text(c, res, self.label, x, (Lr.top() + Lr.bottom()) / 2 + 30, 84, "cond", (40, 44, 48), a * clamp((cosv - 0.5) * 2),
                              0.08, "center")
        else:
            Lr = skia.Rect.MakeLTRB(R.left(), ly, R.right(), top)
            if Lr.height() > 2:
                c.drawRoundRect(Lr.makeOffset(20, -10), 40, 40, paint((10, 14, 14), 0.35 * a, blur=20))
                c.drawRoundRect(Lr, 40, 40, _vgrad(Lr.left(), Lr.top(), Lr.right(), Lr.bottom(),
                                                   [(96, 100, 106), (76, 80, 86)], [0, 1], a))
                c.drawRoundRect(Lr.makeInset(30, 18), 20, 20, paint((44, 46, 52), a))
        # the padlock on the front edge (bottom): the shackle lifts, then the lock drops away
        if ang < 60:
            v = ease_in_out(ramp(t, self.unlock_t, 0.25))
            gone = ease_in_out(ramp(t, self.unlock_t + 0.25, 0.35))
            la = a * (1 - gone)
            if la > 0:
                bx, by = x, R.bottom() + 40 + 120 * gone
                c.drawRoundRect(skia.Rect.MakeXYWH(bx - 90 + 16, by - 20 + 24, 180, 170), 30, 30, paint((10, 14, 14), 0.35 * la, blur=12))
                sh = paint((150, 154, 158), la, stroke=26); sh.setStrokeCap(skia.Paint.kButt_Cap)
                arc = skia.Path(); arc.addArc(skia.Rect.MakeXYWH(bx - 60, by - 120 - 70 * v, 120, 150), 180, 180)
                c.drawPath(arc, sh)
                c.drawLine(bx - 60, by - 45 - 70 * v, bx - 60, by + 10 - 70 * v, sh)
                if v < 0.5:
                    c.drawLine(bx + 60, by - 45, bx + 60, by + 10, sh)
                c.drawRoundRect(skia.Rect.MakeXYWH(bx - 90, by - 20, 180, 170), 30, 30,
                                _vgrad(bx - 90, by - 20, bx + 90, by + 150, [(252, 226, 150), (206, 160, 70), (130, 90, 30)], None, la))
                c.drawCircle(bx, by + 55, 18, paint((70, 46, 16), la))
                c.drawRect(skia.Rect.MakeXYWH(bx - 6, by + 60, 12, 40), paint((70, 46, 16), la))


class PriceSketch(Item):
    """A small price line on a paper card: an ILLUSTRATION of one share's price falling (no company, no ticker, no
    real data). pts = [(fx, fy)] in 0..1 of the plot (fy 0 = top); drawn on from t_draw over dur; fall_from = the index
    where the fall starts: from fall_t a dashed level and an orange bracket mark the drop. PriceSketch(x, y, w, h,
    t_in, t_draw, pts, fall_from, fall_t)"""
    z = 29

    def __init__(self, x, y, w, h, t_in, t_draw, pts, fall_from, fall_t, dur=0.9, fall_draw=None, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_draw, self.pts, self.fall_from, self.fall_t, self.dur = x, y, w, h, t_draw, pts, fall_from, fall_t, dur
        self.fall_draw = fall_draw                                   # None: one stroke; else the fall is drawn from fall_draw
        self.P = skia.Rect.MakeXYWH(x - w / 2 + 90, y - h / 2 + 90, w - 180, h - 200)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pencil", self.t_draw, 0.3, {})] if self.sfx else []

    def xy(self, i):
        fx, fy = self.pts[i]
        return self.P.left() + fx * self.P.width(), self.P.top() + fy * self.P.height()

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(16, 24), paint((10, 14, 14), 0.30 * a, blur=14))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 800.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((150, 140, 120), 0.5 * a, stroke=4))
        P = self.P
        gp = paint((200, 192, 178), 0.8 * a, stroke=3)
        for k in range(1, 5):
            yy = P.top() + P.height() * k / 5
            c.drawLine(P.left(), yy, P.right(), yy, gp)
        c.drawLine(P.left(), P.bottom(), P.right(), P.bottom(), paint(MUTE, 0.8 * a, stroke=5))
        c.drawLine(P.left(), P.top(), P.left(), P.bottom(), paint(MUTE, 0.8 * a, stroke=5))
        segs = [(0, len(self.pts) - 1, self.t_draw, self.dur)] if self.fall_draw is None else \
            [(0, self.fall_from, self.t_draw, self.dur), (self.fall_from, len(self.pts) - 1, self.fall_draw, 0.55)]
        for (i0, i1, t0, d0) in segs:
            u = ramp(t, t0, d0)
            if u > 0:
                path = skia.Path()
                path.moveTo(*self.xy(i0))
                for i in range(i0 + 1, i1 + 1):
                    path.lineTo(*self.xy(i))
                c.drawPath(partial_path(path, u), paint(INK, a, stroke=14))
        v = ease_out_cubic(ramp(t, self.fall_t, 0.4))
        if v > 0:
            xa, ya = self.xy(self.fall_from)
            xb, yb = self.xy(len(self.pts) - 1)
            dl = paint(ACCENT, 0.9 * a, stroke=6); dl.setPathEffect(skia.DashPathEffect.Make([22, 16], 0))
            c.drawLine(xa, ya, xa + (xb + 60 - xa) * v, ya, dl)
            bx = xb + 60
            br = paint(ACCENT, a, stroke=12)
            c.drawLine(bx, ya, bx, ya + (yb - ya) * v, br)
            c.drawLine(bx - 30, ya, bx + 30, ya, br)
            if v > 0.98:
                c.drawLine(bx - 30, yb, bx + 30, yb, br)


class InkStamp(Item):
    """A rubber stamp's mark slammed onto paper or steel at t_in: the text in a double-ruled box, rotated, in ink
    (orange by default), landing big and settling (scale 1.5 -> 1, a small shake, sound 'stamp').
    InkStamp(text, x, y, size, t_in, rot=-6, rgb=ACCENT_DEEP)"""
    z = 66

    def __init__(self, text, x, y, size, t_in, rot=-6.0, rgb=ACCENT_DEEP, t_out=None, z=None, sfx=True, shake=True):
        super().__init__(t_in, t_out, z, sfx)
        self.text, self.x, self.y, self.size, self.rot, self.rgb, self.shake = text, x, y, size, rot, rgb, shake

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 2000, self.y - 600, 4000, 1200)

    def cues(self):
        return [("stamp", self.t_in, 0.35, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.02, 3, 0.15)] if self.shake else []

    def texts_for_check(self, res, t=None):
        return [(self.text, self.size, "cond", (self.x, self.y + self.size * 0.34))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.05)
        if a <= 0:
            return
        k = 1 + 0.5 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.14)))
        tw = kit.text_width(res, self.text, self.size, "cond", 0.08)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(k, k)
        B = skia.Rect.MakeXYWH(-tw / 2 - self.size * 0.45, -self.size * 0.62, tw + self.size * 0.9, self.size * 1.24)
        c.drawRoundRect(B, 16, 16, paint(self.rgb, 0.90 * a, stroke=max(8, self.size * 0.07)))
        c.drawRoundRect(B.makeInset(self.size * 0.13, self.size * 0.13), 10, 10, paint(self.rgb, 0.60 * a, stroke=max(4, self.size * 0.03)))
        draw_text(c, res, self.text, 0, self.size * 0.34, self.size, "cond", self.rgb, 0.95 * a, 0.08, "center")
        c.restore()


class ClockKeys(Clock):
    """1D's steel clock (the same drawing), its hands sweeping through keys [(t, minutes)] (minutes from Monday 00:00;
    past 24 h is fine), with a small DAY WINDOW in the dial (days[int(minutes // 1440)]: MON / TUE).
    ClockKeys(x, y, r, t_in, keys, days=('MON', 'TUE'), lit_t=None)"""

    def __init__(self, x, y, r, t_in, keys, days=("MON", "TUE"), t_out=None, z=None, sfx=True, lit_t=None, cue=None):
        super().__init__(x, y, r, t_in, hm0=(0, keys[0][1]), t_out=t_out, z=z, sfx=sfx, lit_t=lit_t)
        self.mkeys, self.days, self.cue = sorted(keys), days, cue

    def cues(self):
        return [("clock", self.cue[0], 0.30, {"dur": self.cue[1]})] if (self.sfx and self.cue) else []

    def minutes(self, t):
        K = self.mkeys
        if t <= K[0][0]:
            return K[0][1]
        for (t0, m0), (t1, m1) in zip(K, K[1:]):
            if t0 <= t <= t1:
                return m0 + (m1 - m0) * ease_in_out((t - t0) / max(1e-6, t1 - t0))
        return K[-1][1]

    def texts_for_check(self, res, t=None):
        d = self.days[min(len(self.days) - 1, int(self.minutes(t if t is not None else self.mkeys[-1][0]) // 1440))]
        return [(d, self.r * 0.215, "sten", (self.x + self.r * 0.31, self.y + self.r * 0.508))]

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
        mins = self.minutes(t)
        day = self.days[min(len(self.days) - 1, int(mins // 1440))]
        Wn = skia.Rect.MakeXYWH(x + r * 0.05, y + r * 0.30, r * 0.52, r * 0.27)     # between 4 and 5 o'clock: clear of
        c.drawRect(Wn, paint((255, 255, 255), a))                                   # the hands at 9:00, 10:30 and 3:30
        c.drawRect(Wn, paint(INK, 0.8 * a, stroke=r * 0.012))
        draw_text(c, res, day, x + r * 0.31, y + r * 0.508, r * 0.215, "sten", INK, a, 0.0, "center")
        ah = (mins / 60.0) / 12 * 2 * math.pi
        am = (mins % 60) / 60 * 2 * math.pi
        hp = paint(INK, a, stroke=r * 0.07); hp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x, y, x + math.sin(ah) * r * 0.48, y - math.cos(ah) * r * 0.48, hp)
        mp = paint(ACCENT if (self.lit_t is not None and t >= self.lit_t) else INK, a, stroke=r * 0.045)
        mp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x, y, x + math.sin(am) * r * 0.74, y - math.cos(am) * r * 0.74, mp)
        c.drawCircle(x, y, r * 0.06, paint(ACCENT, a))


class NightVeil(Item):
    """Night over a world rect (soft edges): a dark blue-grey wash whose strength follows keys [(t, s)]; it sits UNDER
    the cards and type (z 24), so the steel and the stone darken while the labels stay bright. NightVeil(x0, y0, x1, y1,
    keys)"""
    z = 24

    def __init__(self, x0, y0, x1, y1, keys, z=None):
        keys = sorted(keys)
        super().__init__(keys[0][0], None, z, False)
        self.rect = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        self.keys = keys

    def visible(self, t):
        return self.keys[0][0] - 0.01 <= t <= self.keys[-1][0] + 0.01

    def bounds(self, res):
        return self.rect.makeOutset(600, 600)

    def s(self, t):
        K = self.keys
        for (t0, s0), (t1, s1) in zip(K, K[1:]):
            if t0 <= t <= t1:
                return s0 + (s1 - s0) * ease_in_out((t - t0) / max(1e-6, t1 - t0))
        return K[-1][1] if t > K[-1][0] else K[0][1]

    def draw(self, c, res, t):
        s = self.s(t)
        if s <= 0.003:
            return
        c.drawRoundRect(self.rect, 300, 300, paint((12, 18, 34), s, blur=220))


class ClearBlock(Item):
    """A heavy steel block (the clearing corporation) set down between the two parties at t_in: it comes down from
    above (scale 1.3 -> 1, shadow tightening, a small shake); a paper label on its face (title, sub); lit_t: orange
    edges. ClearBlock(x, y, w, h, t_in, title, sub='', lit=())"""
    z = 34

    def __init__(self, x, y, w, h, t_in, title, sub="", lit=(), t_out=None, z=None, sfx=True):
        super().__init__(t_in - 0.3, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_land, self.title, self.sub, self.lit = x, y, w, h, t_in, title, sub, list(lit)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w * 1.2, self.y - self.h * 1.2, self.w * 2.4, self.h * 2.4)

    def cues(self):
        return [("drop", self.t_land, 0.45, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_land + 0.02, 4, 0.18)]

    def texts_for_check(self, res, t=None):
        out = [(self.title, 116, "cond", (self.x, self.y + 10))]
        if self.sub:
            out.append((self.sub, 80, "cond", (self.x, self.y + 120)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.12)
        if a <= 0:
            return
        h_ = 1 - ease_in_out(ramp(t, self.t_in, self.t_land - self.t_in))
        s = 1 + 0.3 * h_
        x, y, w, h = self.x, self.y, self.w, self.h
        c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2 + 40 + 140 * h_, y - h / 2 + 56 + 180 * h_, w, h), 40, 40,
                        paint((10, 14, 14), (0.5 - 0.25 * h_) * a, blur=24 + 40 * h_))
        c.save(); c.translate(x, y); c.scale(s, s)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.drawRoundRect(R, 40, 40, _vgrad(R.left(), R.top(), R.right(), R.bottom(), [(236, 238, 240), (176, 182, 186), (112, 118, 124)], [0, 0.5, 1], a))
        c.drawRoundRect(R, 40, 40, paint((70, 74, 78), 0.9 * a, stroke=10))
        c.drawRoundRect(R.makeInset(34, 34), 24, 24, paint((255, 255, 255), 0.35 * a, stroke=6))
        Lb = skia.Rect.MakeXYWH(-w / 2 + 70, -110, w - 140, 290 if self.sub else 200)
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), Lb, 700.0, pp, off=(Lb.left(), Lb.top()))
        c.drawRect(Lb, paint((150, 140, 120), 0.6 * a, stroke=4))
        draw_text(c, res, self.title, 0, 10, 116, "cond", INK, a, 0.06, "center")
        if self.sub:
            draw_text(c, res, self.sub, 0, 120, 80, "cond", MUTE, a, 0.05, "center")
        lv = 0.0
        for (t_on, t_off) in self.lit:
            lv = max(lv, ramp(t, t_on, 0.25) * (1 - (ramp(t, t_off, 0.3) if t_off is not None else 0.0)))
        if lv > 0:
            c.drawRoundRect(R.makeOutset(12, 12), 48, 48, paint(ACCENT, a * lv, stroke=16))
        c.restore()


class MonthTape(Item):
    """A cloth measuring tape laid on the tray at TRUE SCALE in days (x0..x1 = day 0..days): unrolls from x0 at t_in
    over dur; a tick at every month start (ticks = [day offsets]), longer ticks with labels at `marks` = [(day, text)].
    MonthTape(x0, x1, y, days, t_in, ticks, marks=(), h=110)"""
    z = 27

    def __init__(self, x0, x1, y, days, t_in, ticks, marks=(), h=110.0, dur=0.6, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.days, self.ticks, self.marks, self.h, self.dur = x0, x1, y, days, list(ticks), list(marks), h, dur

    def px(self, d):
        return self.x0 + (self.x1 - self.x0) * d / self.days

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - 400, self.x1 + 300, self.y + 400)

    def texts_for_check(self, res, t=None):
        return [(txt, 76, "cond", (self.px(d), self.y + self.h / 2 + 100)) for (d, txt) in self.marks]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        xe = self.x0 + (self.x1 + 60 - self.x0) * u
        R = skia.Rect.MakeLTRB(self.x0 - 60, self.y - self.h / 2, xe, self.y + self.h / 2)
        c.drawRect(R.makeOffset(12, 18), paint((10, 14, 14), 0.28 * a, blur=10))
        c.drawRect(R, _vgrad(0, R.top(), 0, R.bottom(), [(250, 236, 196), (236, 214, 160), (214, 188, 132)], [0, 0.5, 1], a))
        c.drawRect(R, paint((150, 120, 70), 0.7 * a, stroke=4))
        c.save(); c.clipRect(R)
        for d in self.ticks:
            xx = self.px(d)
            c.drawLine(xx, self.y - self.h / 2, xx, self.y - self.h / 2 + self.h * 0.45, paint(INK, 0.85 * a, stroke=6))
        for d in range(0, int(self.days) + 1, 7):
            xx = self.px(d)
            c.drawLine(xx, self.y - self.h / 2, xx, self.y - self.h / 2 + self.h * 0.18, paint(INK, 0.5 * a, stroke=3))
        c.restore()
        for (d, txt) in self.marks:
            xx = self.px(d)
            if xx > xe:
                continue
            c.drawLine(xx, self.y - self.h / 2, xx, self.y + self.h / 2 + 20, paint(INK, a, stroke=8))
            draw_text(c, res, txt, xx, self.y + self.h / 2 + 100, 76, "cond", MUTE, a, 0.05, "center")


class TickBox(Item):
    """A ruled square on paper: empty and pale from t_in; at lit_t it lights orange with a mark: '?' (an open question)
    or 'tick' (done). TickBox(x, y, s, t_in, lit_t, mark='?')"""
    z = 31

    def __init__(self, x, y, s, t_in, lit_t, mark="?", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.lit_t, self.mark = x, y, s, lit_t, mark

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s, self.y - self.s, self.s * 2, self.s * 2)

    def cues(self):
        return [("pop", self.lit_t, 0.3, {})] if self.sfx else []

    def texts_for_check(self, res, t=None):
        return [("?", self.s * 0.70, "sten", (self.x, self.y + self.s * 0.24))] if self.mark == "?" else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.25)
        s = self.s
        R = skia.Rect.MakeXYWH(self.x - s / 2, self.y - s / 2, s, s)
        c.drawRoundRect(R.makeOffset(10, 14), 18, 18, paint((10, 14, 14), 0.25 * a, blur=10))
        c.drawRoundRect(R, 18, 18, paint(PAPER, a))
        c.drawRoundRect(R, 18, 18, paint(_mix((170, 166, 158), ACCENT, v), a, stroke=10 + 4 * v))
        if v > 0:
            if self.mark == "?":
                draw_text(c, res, "?", self.x, self.y + s * 0.24, s * 0.70, "sten", ACCENT_DEEP, a * v, 0.0, "center")
            else:
                p = skia.Path(); p.moveTo(self.x - s * 0.28, self.y + s * 0.02); p.lineTo(self.x - s * 0.06, self.y + s * 0.24)
                p.lineTo(self.x + s * 0.30, self.y - s * 0.26)
                q = paint(ACCENT, a, stroke=s * 0.12); q.setStrokeCap(skia.Paint.kRound_Cap); q.setStrokeJoin(skia.Paint.kRound_Join)
                c.drawPath(partial_path(p, ease_out_cubic(v)), q)


class StepLabel(Item):
    """A label that CHANGES on cue (no roll, no in-between): steps = [(t, text)] or [(t, text, rgb)] (e.g. a dim '????'
    placeholder between a cycle and its year); before the first step it shows
    `spin` (e.g. 'T+?') or nothing; each new text lands with a small pop. StepLabel(x, y, size, steps, t_in, font='fig',
    rgb=INK, align='left', spin=None, spin_rgb=DIMTXT)"""
    z = 70

    def __init__(self, x, y, size, steps, t_in, font="fig", rgb=INK, align="left", spin=None, spin_rgb=DIMTXT, track=0.0,
                 t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.size, self.steps, self.font, self.rgb, self.align = x, y, size, sorted(steps), font, rgb, align
        self.spin, self.spin_rgb, self.track = spin, spin_rgb, track

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 3000, self.y - self.size * 1.5, 6000, self.size * 2.5)

    def text_at(self, t):
        cur, t0 = None, None
        for st in self.steps:
            if t >= st[0]:
                cur, t0 = st[1], st[0]
        return cur, t0

    def rgb_at(self, t):
        rgb = self.rgb
        for st in self.steps:
            if t >= st[0]:
                rgb = st[2] if len(st) > 2 else self.rgb
        return rgb

    def texts_for_check(self, res, t=None):
        txt, _ = self.text_at(self.steps[-1][0] if t is None else t)
        txt = txt if txt is not None else self.spin
        if not txt:
            return []
        w = kit.text_width(res, txt, self.size, self.font, self.track)
        cx = self.x + (w / 2 if self.align == "left" else -w / 2 if self.align == "right" else 0)
        return [(txt, self.size, self.font, (cx, self.y))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        txt, t0 = self.text_at(t)
        rgb = self.rgb_at(t)
        k = 1.0
        if txt is None:
            if not self.spin:
                return
            txt, rgb = self.spin, self.spin_rgb
        else:
            k = 1 + 0.14 * (1 - ease_out_cubic(ramp(t, t0, 0.4)))
        w = kit.text_width(res, txt, self.size, self.font, self.track)
        cx = self.x + (w / 2 if self.align == "left" else -w / 2 if self.align == "right" else 0)
        cy = self.y - self.size * 0.35
        c.save(); c.translate(cx, cy); c.scale(k, k); c.translate(-cx, -cy)
        draw_text(c, res, txt, cx, self.y, self.size, self.font, rgb, a, self.track, "center")
        c.restore()


class TierSteps(Item):
    """THE UNIT, shrinking on cue: up to n_max tiffin tiers on 1A's scale (x = left edge, y = centre), laid out as pale
    dashed 'ghost' tiers from t_in; steps = [(t, n)]: from t the first n tiers are solid steel and the rest turn back to
    ghosts (so the old length stays as a trace); lit = (t, k0, k1): tiers k0..k1-1 painted orange from t.
    TierSteps(x, y, n_max, steps, t_in, w=170, h=270, gap=14, lit=None)"""
    z = 26

    def __init__(self, x, y, n_max, steps, t_in, w=170.0, h=270.0, gap=14.0, lit=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n_max, self.steps, self.w, self.h, self.gap, self.lit = x, y, n_max, sorted(steps), w, h, gap, lit

    def x_at(self, k):
        return self.x + k * (self.w + self.gap)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 100, self.y - self.h, self.n_max * (self.w + self.gap) + 200, self.h * 2)

    def cues(self):
        return [("tick", t, 0.3, {}) for (t, _) in self.steps] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        n_cur, n_prev, ts = 0, 0, None
        for (t_s, n) in self.steps:
            if t >= t_s:
                n_prev, n_cur, ts = n_cur, n, t_s
        for k in range(self.n_max):
            if ts is None:
                solid = 0.0
            elif k < n_cur:
                solid = 1.0 if k < n_prev else ramp(t, ts + 0.05 * k, 0.2)
            elif k < n_prev:
                solid = 1 - ramp(t, ts + 0.06 * (n_prev - 1 - k), 0.25)
            else:
                solid = 0.0
            cx = self.x_at(k) + self.w / 2
            if solid < 1:
                draw_tier(c, cx, self.y, self.w, self.h, a * (1 - solid), ghost=True)
            if solid > 0:
                lit = 0.0
                if self.lit and self.lit[1] <= k < self.lit[2]:
                    lit = ramp(t, self.lit[0], 0.25)
                draw_tier(c, cx, self.y + (1 - solid) * 40, self.w, self.h, a * solid, lit)
