"""L021_apple_1997: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: ONE accountant's LEDGER sheet lying on a paper desk (`paper` look). Six entries (bands), one per chapter,
each read left -> right; a margin column on the left (the entry's number, title, dates) and the MONEY COLUMN on the
right (the chapter's bottom line, inked in red with parentheses for a loss, in black for a profit). Black ink for
everything plain, ONE red accent (red ink = a loss, a cut, a warning; the red pencil marks). Paper slips and photos
lie on the sheet.

Written for L021 (stage 1):
    Ledger      the board: the cream ledger sheet (paper texture, pale blue rules, the double red column rules, the
                heavier band rules between entries), its shadow on the desk. base(c, res, rect) redraws the plain sheet
                (used by LedgerBand and Veil). Drawn live, culled to the view.
    LedgerBand  the caption mask for this board: desk + plain ledger sheet over the bottom of the frame (kit
                CaptionBand redraws only the desk texture, which would show as a patch on the sheet)
    Veil        lets an old cluster sink back into the sheet (the plain sheet drawn over a world rect, alpha strength)
    DayCells    a block of calendar day squares (one square = one day): pop in, then ranges change state on cue
                (ink / red / grey / dash / gone); numbers=True writes the day number in each square. cell_xy(i)
    Entries     a small ledger table written in ink: rows (label, figure) that write on at their own times, red
                for a loss; a rule and a total with a double underline. row_y(i), fig_x
    Excerpt     a typeset page of a filing / release / article (white paper, kicker, grey rows, ONE real sentence in
                serif). A RECREATION: only words really written; list it in photos.json recreations. spans(res, phrase)
    NameCard    a white index card: a kicker, a name in serif (keeps lowercase: NeXT, iMac), lines on their own cues
    InkFig      a ledger figure written in ink: "(1,045)" red or "309" black, wipes on left -> right, optional
                double underline (a total); for the money column and the stations
Copied from films/L020_index_funds/items.py (recoloured for the paper look): Rule, Arrow, Block, Hatch (red
hatching = money lost), QuoteSlip (red quote mark), Shift, Arc.

All in world px, all with t_in / t_out and bounds(). Later stages: add new reusable items HERE (with a line in this
docstring), not in a chapter module. Worth copying when a chapter needs them: L020 `Ticket`, `PieCut`, `Balance`,
`PlanCard`, `FlipCoin`; L019 `Cards`, `Loop`, `Wheel`; L018 `StackBar`, `Units`.
"""
import math

import numpy as np
import skia
from engine import (Item, clamp, draw_text, drop_anim, ease_in_out, ease_out_back, ease_out_cubic, paint, paper_fill,
                    partial_path, ramp, text_width, tile_image)

import kit

# ---------------------------------------------------------------- colours (paper look)
SHEET = (251, 248, 239)            # the ledger sheet (cream)
RULE = (158, 190, 212)             # its ruled lines (pale blue)
RULE_RED = (214, 112, 100)         # the double column rules (pale red, as on a real ledger)
INK = (34, 30, 26)                 # black ink: plain figures, profits, labels (= the kit's paper ink)
MUTE = (106, 98, 90)               # grey: small labels, notes, sources
RED = (190, 34, 28)                # THE accent: red ink (a loss, a cut, a warning, the red pencil)
PAPER = (255, 254, 250)            # white slips and cards lying on the sheet
PAPER_MUTE = (138, 130, 122)       # grey rows / small type on white paper
PENCIL = (150, 142, 132)           # grey pencil (dashed guides, empty outlines)


# ====================================================================== the board

class Ledger(Item):
    """The ledger sheet. rect = (l, t, r, b) of the sheet; rule = spacing of the pale ruled lines; bands = list of
    band (entry) boundary y's (heavier double rules); cols = x's of the double red column rules; head = (y0, y1) of
    the column-head strip (a tinted band under the sheet's title)."""
    z = -90

    def __init__(self, rect, rule=375, bands=(), cols=(), head=None, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.rect = skia.Rect.MakeLTRB(*rect)
        self.rule, self.bands, self.cols, self.head = rule, list(bands), list(cols), head

    def bounds(self, res):
        return self.rect.makeOutset(900, 900)

    def base(self, c, res, rect, a=1.0):
        """The plain sheet inside rect (no shadow): cream fill over the desk, faint paper texture, the rules."""
        r = skia.Rect.MakeLTRB(max(rect.left(), self.rect.left()), max(rect.top(), self.rect.top()),
                               min(rect.right(), self.rect.right()), min(rect.bottom(), self.rect.bottom()))
        if r.width() <= 0 or r.height() <= 0 or a <= 0:
            return
        c.save(); c.clipRect(r, skia.ClipOp.kIntersect, True)
        c.drawRect(r, paint(SHEET, 0.9 * a))
        paper_fill(c, res, r, 0.16 * a, 1.6)
        if self.head:
            y0, y1 = self.head
            c.drawRect(skia.Rect.MakeLTRB(r.left(), y0, r.right(), y1), paint(RULE, 0.13 * a))
        sw = res.view.width() / 3840.0                       # world px per 4K screen px
        lw = max(5.0, 2.2 * sw)
        y = math.floor(r.top() / self.rule) * self.rule
        rp = paint(RULE, 0.42 * a, stroke=lw)
        while y <= r.bottom():
            c.drawLine(r.left(), y, r.right(), y, rp)
            y += self.rule
        bp = paint(RULE, 0.85 * a, stroke=max(10.0, 3.2 * sw))
        for yb in self.bands:
            if r.top() - 200 < yb < r.bottom() + 200:
                c.drawLine(r.left(), yb - 30, r.right(), yb - 30, bp)
                c.drawLine(r.left(), yb + 30, r.right(), yb + 30, bp)
        cp = paint(RULE_RED, 0.75 * a, stroke=max(9.0, 2.8 * sw))
        for xc in self.cols:
            if r.left() - 200 < xc < r.right() + 200:
                c.drawLine(xc - 34, r.top(), xc - 34, r.bottom(), cp)
                c.drawLine(xc + 34, r.top(), xc + 34, r.bottom(), cp)
        c.restore()

    def draw(self, c, res, t):
        v = res.view
        if not v.intersects(self.rect):
            return
        R = self.rect
        if not R.contains(v):                                # the sheet's edge is in view: its shadow on the desk
            c.save(); c.translate(40, 70)
            c.drawRect(R, paint((60, 50, 40), 0.32, blur=260))
            c.restore()
            c.drawRect(R.makeOutset(6, 6), paint((150, 140, 126), 0.5))
        self.base(c, res, v)


class LedgerBand(Item):
    """This film's caption mask: the desk and the plain ledger sheet again over everything below `top` (a fraction of
    the frame height), with a soft edge, so no old cluster shows behind the burned captions and the sheet's rules run
    on unbroken. LedgerBand(film, ledger, top=0.80, soft=0.03)"""
    z = 95

    def __init__(self, film, ledger, top=0.80, soft=0.03, t_in=-1.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.board, self.ledger, self.top, self.soft = film.board, ledger, top, soft

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        size = c.getBaseLayerSize()
        W, H = size.width(), size.height()
        y0, y1 = H * (self.top - self.soft), H * self.top
        m = c.getTotalMatrix()
        c.save(); c.resetMatrix()
        band = skia.Rect.MakeLTRB(0, y0, W, H)
        lp = skia.Paint(); lp.setAlphaf(a)
        c.saveLayer(band, lp)
        c.setMatrix(m)
        tile_image(c, res.image(self.board.texture, 1024), res.view, self.board.tile, clip=False)
        self.ledger.base(c, res, res.view)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 255)])
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class Veil(Item):
    """Lets an old cluster sink back into the sheet: the plain ledger (desk + sheet) is drawn over a world rect at
    `strength` (0.75-0.9). Unlike a dark Shade it leaves no patch on a light board. t_out lifts it again.
    Veil(film, ledger, x0, y0, x1, y1, t_in, t_out=None, strength=0.85, dur=0.5)"""
    z = 90

    def __init__(self, film, ledger, x0, y0, x1, y1, t_in, t_out=None, strength=0.85, dur=0.5):
        super().__init__(t_in, t_out, None, False)
        self.board, self.ledger, self.strength, self.dur = film.board, ledger, strength, dur
        self.rect = skia.Rect.MakeLTRB(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))

    def bounds(self, res):
        return self.rect

    def draw(self, c, res, t):
        a = ease_in_out(ramp(t, self.t_in, self.dur)) * self.fade(t) * self.strength
        v = res.view
        r = skia.Rect.MakeLTRB(max(self.rect.left(), v.left()), max(self.rect.top(), v.top()),
                               min(self.rect.right(), v.right()), min(self.rect.bottom(), v.bottom()))
        if a <= 0 or r.width() <= 0 or r.height() <= 0:
            return
        c.saveLayerAlpha(r, int(255 * clamp(a)))
        tile_image(c, res.image(self.board.texture, 1024), r, self.board.tile)
        self.ledger.base(c, res, r)
        c.restore()


# ====================================================================== on the sheet

class InkFig(Item):
    """A figure written in ink on the ledger: wipes on left -> right (a pen writing it), red for a loss.
    InkFig(text, x, y, size, t_in, rgb=INK, align="right", dur=0.45, total=False, t_total=None, font="cond")
    total=True draws the accountant's double underline under it at t_total (default: just after it is written).
    (x, y) = the baseline anchor. width(res)."""
    z = 70

    def __init__(self, text, x, y, size, t_in, rgb=INK, align="right", dur=0.45, total=False, t_total=None, font="cond",
                 track=0.03, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.text, self.x, self.y, self.size, self.rgb, self.align, self.dur = text, x, y, size, rgb, align, dur
        self.total, self.t_total, self.font, self.track = total, (t_in + dur + 0.1 if t_total is None else t_total), font, track

    def width(self, res):
        return text_width(res, self.text, self.size, self.font, self.track)

    def _x0(self, res):
        w = self.width(res)
        return self.x - w if self.align == "right" else self.x - w / 2 if self.align == "center" else self.x

    def bounds(self, res):
        x0, w = self._x0(res), self.width(res)
        return skia.Rect.MakeLTRB(x0 - 200, self.y - self.size * 1.2, x0 + w + 200, self.y + self.size * 0.6)

    def cues(self):
        out = [("pencil", self.t_in, 0.5, {"dur": round(max(0.3, self.dur), 2)})] if self.sfx else []
        if self.total and self.sfx:
            out.append(("pencil", self.t_total, 0.35, {"dur": 0.3}))
        return out

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        x0, w = self._x0(res), self.width(res)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - self.size, self.y - self.size * 1.3, x0 + w * u + 4, self.y + self.size * 0.5))
        draw_text(c, res, self.text, x0, self.y, self.size, self.font, self.rgb, a, self.track, "left")
        c.restore()
        if self.total:
            v = ease_out_cubic(ramp(t, self.t_total, 0.35))
            if v > 0:
                p = paint(self.rgb, 0.95 * a, stroke=max(6, self.size * 0.045))
                for k in (0, 1):
                    yy = self.y + self.size * (0.16 + 0.11 * k)
                    c.drawLine(x0, yy, x0 + w * v, yy, p)


class Entries(Item):
    """A small ledger table written in ink on the sheet: rows of (label, figure), then a rule and a total with a double
    underline. Each row writes on at its own time (the figure wipes on like a pen); red = a loss.
    Entries(x, y, w, rows=[dict(label="FISCAL 1996", fig="(816)", t=..., red=True)], total=dict(label="TWO YEARS",
            fig="(1,861)", t=..., red=True), size=150, label_size=None, lead=1.55, t_rule=None)
    (x, y) = left end of the first row's baseline; w = the table width (labels left, figures right-aligned).
    row_y(i), fig_x."""
    z = 70

    def __init__(self, x, y, w, rows, total=None, size=150, label_size=None, lead=1.55, t_rule=None, t_out=None, z=None, sfx=True):
        super().__init__(min(r["t"] for r in rows) - 0.05, t_out, z, sfx)
        self.x, self.y, self.w, self.rows, self.total, self.size, self.lead = x, y, w, list(rows), total, size, lead
        self.ls = label_size or size * 0.62
        self.t_rule = t_rule if t_rule is not None else (total["t"] - 0.35 if total else None)
        self.fig_x = x + w

    def row_y(self, i):
        return self.y + i * self.size * self.lead

    def total_y(self):
        return self.row_y(len(self.rows)) + self.size * 0.35

    def bounds(self, res):
        n = len(self.rows) + 2
        return skia.Rect.MakeLTRB(self.x - 300, self.y - self.size * 1.5, self.x + self.w + 300, self.y + n * self.size * self.lead + 300)

    def cues(self):
        if not self.sfx:
            return []
        out = [("pencil", r["t"], 0.45, {"dur": 0.35}) for r in self.rows]
        if self.total:
            out.append(("pencil", self.total["t"], 0.55, {"dur": 0.45}))
        return out

    def _row(self, c, res, t, lab, fig, ti, red, y, size):
        u = ease_out_cubic(ramp(t, ti, 0.4)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        la = a * ramp(t, ti - 0.15, 0.25)
        draw_text(c, res, lab, self.x, y, self.ls if size == self.size else self.ls * 1.08, "cond", MUTE, la, 0.06, "left")
        fw = text_width(res, fig, size, "cond", 0.03)
        x0 = self.fig_x - fw
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - size, y - size * 1.3, x0 + fw * u + 4, y + size * 0.5))
        draw_text(c, res, fig, x0, y, size, "cond", RED if red else INK, a, 0.03, "left")
        c.restore()

    def draw(self, c, res, t):
        for i, r in enumerate(self.rows):
            self._row(c, res, t, r.get("label", ""), r["fig"], r["t"], r.get("red", False), self.row_y(i), self.size)
        if self.total:
            a = self.fade(t)
            ru = ease_out_cubic(ramp(t, self.t_rule, 0.35))
            yr = self.row_y(len(self.rows)) - self.size * 0.95
            if ru > 0:
                c.drawLine(self.x, yr, self.x + self.w * ru, yr, paint(INK, 0.85 * a, stroke=max(6, self.size * 0.04)))
            ty = self.total_y()
            tz = self.size * 1.15
            red = self.total.get("red", False)
            self._row(c, res, t, self.total.get("label", ""), self.total["fig"], self.total["t"], red, ty, tz)
            v = ease_out_cubic(ramp(t, self.total["t"] + 0.45, 0.3))
            if v > 0:
                fw = text_width(res, self.total["fig"], tz, "cond", 0.03)
                p = paint(RED if red else INK, 0.95 * a, stroke=max(6, tz * 0.045))
                for k in (0, 1):
                    yy = ty + tz * (0.16 + 0.11 * k)
                    c.drawLine(self.fig_x - fw, yy, self.fig_x - fw + fw * v, yy, p)


class DayCells(Item):
    """A block of calendar day squares (one square = one day), the film's unit of time: pop in one by one (`appear`
    seconds for the whole block, 0 = at once), then ranges change state on cue.
    DayCells(x, y, n, cols, cell, t_in, gap=None, appear=0.6, steps=[dict(t, a, b, state, dur=0.3, order="seq")],
             numbers=False, state="on")
    (x, y) = the block's TOP-LEFT corner. States: on (ink outline), ink (filled black), red (filled red), grey (pale
    fill, faded outline), dash (dashed outline only), gone (fades away). order="seq" sweeps a..b in order over dur,
    "rev" from b back to a, "random" in a shuffled order. cell_xy(i) = centre of square i; size() = (w, h)."""
    z = 30

    def __init__(self, x, y, n, cols, cell, t_in, gap=None, appear=0.6, steps=(), numbers=False, state="on", seed=4,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cols, self.cell = x, y, n, cols, cell
        self.gap = cell * 0.22 if gap is None else gap
        self.appear, self.steps, self.numbers, self.state0 = appear, list(steps), numbers, state
        rng = np.random.default_rng(seed)
        self.order = {}
        for k, s in enumerate(self.steps):
            idx = list(range(int(s["a"]), int(s["b"])))
            if s.get("order") == "random":
                rng.shuffle(idx)
            elif s.get("order") == "rev":
                idx = idx[::-1]
            self.order[k] = {i: j for j, i in enumerate(idx)}

    def cell_xy(self, i):
        p = self.cell + self.gap
        return self.x + (i % self.cols) * p + self.cell / 2, self.y + (i // self.cols) * p + self.cell / 2

    def size(self):
        p = self.cell + self.gap
        rows = (self.n + self.cols - 1) // self.cols
        return min(self.n, self.cols) * p - self.gap, rows * p - self.gap

    def bounds(self, res):
        w, h = self.size()
        return skia.Rect.MakeLTRB(self.x - 300, self.y - 300, self.x + w + 300, self.y + h + 300)

    def cues(self):
        if not self.sfx:
            return []
        out = [("ticks", self.t_in, 0.35, {})] if self.appear > 0.2 else [("pop", self.t_in, 0.4, {})]
        for s in self.steps:
            out.append(("pencil", s["t"], 0.4, {"dur": round(max(0.3, s.get("dur", 0.3)), 2)}))
        return out

    def _state(self, i, t):
        st, u = self.state0, 1.0
        for k, s in enumerate(self.steps):
            if s["a"] <= i < s["b"]:
                m = max(1, len(self.order[k]))
                ti = s["t"] + s.get("dur", 0.3) * self.order[k][i] / m
                if t >= ti:
                    st, u = s["state"], ramp(t, ti, 0.18)
        return st, u

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0:
            return
        cs = self.cell
        for i in range(self.n):
            ti = self.t_in + (self.appear * i / max(1, self.n - 1) if self.appear > 0 else 0)
            ua = ease_out_back(ramp(t, ti, 0.22), 1.6)
            if ua <= 0:
                continue
            st, u = self._state(i, t)
            cx, cy = self.cell_xy(i)
            h = cs / 2 * min(1.0, ua)
            rect = skia.Rect.MakeLTRB(cx - h, cy - h, cx + h, cy + h)
            a = a0 * clamp(ua)
            if st == "gone":
                a *= 1 - u
                st = "on"
            sw = max(5, cs * 0.07)
            if st in ("ink", "red"):
                col = INK if st == "ink" else RED
                c.drawRect(rect, paint(col, a * (0.25 + 0.75 * u)))
            elif st == "grey":
                c.drawRect(rect, paint(PENCIL, a * 0.22 * u))
                c.drawRect(rect, paint(PENCIL, a * (1 - 0.5 * u), stroke=sw))
                continue
            elif st == "dash":
                p = paint(PENCIL, a, stroke=sw); p.setPathEffect(skia.DashPathEffect.Make([cs * 0.16, cs * 0.12], 0))
                c.drawRect(rect, p)
                continue
            c.drawRect(rect, paint(INK if st != "red" else RED, a, stroke=sw))
            if self.numbers and st not in ("ink", "red"):
                draw_text(c, res, str(i + 1), cx, cy + cs * 0.17, cs * 0.46, "cond", MUTE, a, 0.0, "center")


class Excerpt(Item):
    """A typeset page of a real document lying on the sheet: white paper, a kicker (what it is, its date), grey rows
    (never filler words) and ONE real passage in serif, with '…' where it is cut. A RECREATION: set only words that
    were really written, say so on screen (TYPESET EXCERPT) and list it in photos.json recreations.
    Excerpt(x, y, w, h, t_in, kicker="APPLE 10-K · FISCAL 1997", text="significant voluntary employee turnover",
            size=120, rows_before=3, rows_after=3, rot=0.0, lead=None)
    spans(res, phrase) -> [((cx, cy), width)] of the phrase on each wrapped line (rotation applied): for a red
    PenMark('underline', cx, cy + size*0.2, width, ...)."""
    z = 12

    def __init__(self, x, y, w, h, t_in, kicker="", text="", size=120, rows_before=3, rows_after=3, rot=0.0, lead=None,
                 seed=7, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.kicker, self.text, self.size, self.rot = x, y, w, h, kicker, text, size, rot
        self.rb, self.ra = rows_before, rows_after
        self.lead = lead or size * 1.42
        self.pad = w * 0.09
        rng = np.random.default_rng(seed)
        self.lens = [rng.uniform(0.6, 0.98) for _ in range(rows_before + rows_after)]
        self._lines = None

    def lines(self, res):
        if self._lines is None:
            out, line, maxw = [], "", self.w - 2 * self.pad
            for wd in self.text.split():
                trial = (line + " " + wd).strip()
                if text_width(res, trial, self.size, "serif") > maxw and line:
                    out.append(line); line = wd
                else:
                    line = trial
            out.append(line)
            self._lines = out
        return self._lines

    def _y0(self):
        return -self.h / 2 + self.h * 0.13 + self.size * 1.6          # first grey row

    def _ty(self, k):
        return self._y0() + (self.rb + k) * self.lead                    # baseline of text line k (local)

    def spans(self, res, phrase):
        lines = self.lines(res)
        full = " ".join(lines)
        i = full.find(phrase)
        if i < 0:
            raise ValueError(f"{phrase!r} not in {full!r}")
        out, pos, th = [], 0, math.radians(self.rot)
        for k, ln in enumerate(lines):
            a, b = max(i, pos), min(i + len(phrase), pos + len(ln))
            if a < b:
                x0 = -self.w / 2 + self.pad + text_width(res, ln[:a - pos], self.size, "serif")
                pw = text_width(res, ln[a - pos:b - pos].strip(), self.size, "serif")
                dx, dy = x0 + pw / 2, self._ty(k) - self.size * 0.3
                out.append(((self.x + dx * math.cos(th) - dy * math.sin(th), self.y + dx * math.sin(th) + dy * math.cos(th)), pw))
            pos += len(ln) + 1
        return out

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.6, {})] if self.sfx else []

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        off = 16 + 60 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((60, 50, 40), 0.35 * a, blur=26 + 46 * lift))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint(PAPER, a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.18 * a, 1.0)
        lx = -W / 2 + self.pad
        if self.kicker:
            ks = min(self.size * 0.62, kit.fit(res, self.kicker, W - 2 * self.pad, "cond", 0.08))
            draw_text(c, res, self.kicker, lx, -H / 2 + H * 0.13, ks, "cond", PAPER_MUTE, a, 0.08, "left")
            c.drawLine(lx, -H / 2 + H * 0.13 + ks * 0.45, W / 2 - self.pad, -H / 2 + H * 0.13 + ks * 0.45, paint(PAPER_MUTE, 0.5 * a, stroke=5))
        rp = paint((196, 190, 182), 0.9 * a, stroke=self.size * 0.3); rp.setStrokeCap(skia.Paint.kRound_Cap)
        lines = self.lines(res)
        for k in range(self.rb):
            yy = self._y0() + k * self.lead - self.size * 0.3
            c.drawLine(lx, yy, lx + (W - 2 * self.pad) * self.lens[k], yy, rp)
        for k, ln in enumerate(lines):
            draw_text(c, res, ln, lx, self._ty(k), self.size, "serif", INK, a, 0.0, "left")
        for k in range(self.ra):
            yy = self._ty(len(lines) + k) - self.size * 0.3
            c.drawLine(lx, yy, lx + (W - 2 * self.pad) * self.lens[self.rb + k], yy, rp)
        c.restore()


class NameCard(Item):
    """A white index card lying on the sheet: a small kicker (cond, grey), a NAME in serif (keeps lowercase: NeXT,
    iMac, Gil Amelio) and a few short lines in cond, each on its own cue. bar = a strip along the top (RED / INK).
    NameCard(x, y, w, h, t_in, kicker="", name="", t_name=None, name_size=170, lines=[("TEXT", t), ("TEXT", t, rgb)],
             line_size=100, rot=0.0, bar=None, name_font="serif")   (x, y) = centre."""
    z = 14

    def __init__(self, x, y, w, h, t_in, kicker="", name="", t_name=None, name_size=170, lines=(), line_size=100, rot=0.0,
                 bar=None, name_font="serif", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot
        self.kicker, self.name, self.ns, self.lines, self.ls, self.bar, self.nf = kicker, name, name_size, list(lines), line_size, bar, name_font
        self.t_name = t_in + 0.1 if t_name is None else t_name
        self.pad = w * 0.08

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.55, {})] if self.sfx else []

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        off = 16 + 60 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((60, 50, 40), 0.35 * a, blur=24 + 46 * lift))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint(PAPER, a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.18 * a, 1.0)
        if self.bar is not None:
            c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, max(24, H * 0.05)), paint(self.bar, a))
        lx, wd = -W / 2 + self.pad, W - 2 * self.pad
        y = -H / 2 + H * 0.11
        if self.kicker:
            ks = min(self.ls * 0.82, kit.fit(res, self.kicker, wd, "cond", 0.08))
            y += ks
            draw_text(c, res, self.kicker, lx, y, ks, "cond", PAPER_MUTE, a, 0.08, "left")
        y += self.ns * 1.02
        na = a * ramp(t, self.t_name, 0.2)
        if self.name and na > 0:
            size = min(self.ns, kit.fit(res, self.name, wd, self.nf, 0.0))
            draw_text(c, res, self.name, lx, y, size, self.nf, INK, na, 0.0, "left")
        c.drawLine(lx, y + self.ls * 0.5, W / 2 - self.pad, y + self.ls * 0.5, paint(PAPER_MUTE, 0.6 * a, stroke=6))
        y += self.ls * 0.5
        for ln in self.lines:
            txt, lt = ln[0], ln[1]
            rgb = ln[2] if len(ln) > 2 else INK
            y += self.ls * 1.36
            la = a * ramp(t, lt, 0.22)
            if la > 0:
                size = min(self.ls, kit.fit(res, txt, wd, "cond", 0.04))
                draw_text(c, res, txt, lx, y, size, "cond", rgb, la, 0.04, "left")
        c.restore()


# ====================================================================== copied from L020 (recoloured)

class Rule(Item):
    """A straight line that draws on from a to b. dash=(on, off) makes it dashed.
    Rule((x0, y0), (x1, y1), t_in, dur=0.5, width=12, rgb=INK, dash=None)"""
    z = 60

    def __init__(self, a, b, t_in, dur=0.5, width=12, rgb=None, dash=None, t_out=None, z=None, sfx=False, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.a, self.b, self.dur, self.wd, self.dash = a, b, dur, width, dash
        self.rgb = rgb if rgb is not None else self.st.ink

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.a, self.b
        return skia.Rect.MakeLTRB(min(x0, x1) - 200, min(y0, y1) - 200, max(x0, x1) + 200, max(y0, y1) + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        (x0, y0), (x1, y1) = self.a, self.b
        p = paint(self.rgb, a, stroke=self.wd)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawLine(x0, y0, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, p)


class Arrow(Rule):
    """A Rule with an arrowhead at b.  Arrow((x0, y0), (x1, y1), t_in, dur=0.5, width=14, head=70)"""

    def __init__(self, a, b, t_in, dur=0.5, width=14, head=70, **k):
        super().__init__(a, b, t_in, dur, width, **k)
        self.head = head

    def draw(self, c, res, t):
        super().draw(c, res, t)
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0.05 or a <= 0:
            return
        (x0, y0), (x1, y1) = self.a, self.b
        ex, ey = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        th = math.atan2(y1 - y0, x1 - x0); h = self.head * clamp(u * 3)
        p = skia.Path()
        p.moveTo(ex + math.cos(th) * h * 0.5, ey + math.sin(th) * h * 0.5)
        p.lineTo(ex + math.cos(th + 2.5) * h, ey + math.sin(th + 2.5) * h)
        p.lineTo(ex + math.cos(th - 2.5) * h, ey + math.sin(th - 2.5) * h)
        p.close()
        c.drawPath(p, paint(self.rgb, a))


class Block(Item):
    """A plain rectangle that grows on from one side: a bar on one honest scale, an underline, an area.
    Block(x0, y0, x1, y1, t_in, dur=0.6, rgb=INK, grow="right" | "left" | "up" | "down", radius=10)
    dash=(on, off): only a dashed outline that fades in (a 'ghost': the part that is missing); width = its stroke."""
    z = 20

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.6, rgb=None, grow="right", radius=10, dash=None, width=12,
                 alpha=1.0, t_out=None, z=None, sfx=False, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.st = kit._style(style)
        self.r = (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        self.dur, self.grow, self.radius, self.dash, self.wd, self.alpha = dur, grow, radius, dash, width, alpha
        self.rgb = rgb if rgb is not None else self.st.ink

    def bounds(self, res):
        l, t, r, b = self.r
        return skia.Rect.MakeLTRB(l - 250, t - 250, r + 250, b + 250)

    def cues(self):
        return [("pop", self.t_in, 0.5, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t) * self.alpha
        if u <= 0 or a <= 0:
            return
        l, tp, r, b = self.r
        if self.dash:
            p = paint(self.rgb, a * u, stroke=self.wd)
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(l, tp, r, b), self.radius, self.radius), p)
            return
        if self.grow == "right":
            rect = skia.Rect.MakeLTRB(l, tp, l + (r - l) * u, b)
        elif self.grow == "left":
            rect = skia.Rect.MakeLTRB(r - (r - l) * u, tp, r, b)
        elif self.grow == "down":
            rect = skia.Rect.MakeLTRB(l, tp, r, tp + (b - tp) * u)
        else:
            rect = skia.Rect.MakeLTRB(l, b - (b - tp) * u, r, b)
        rad = min(self.radius, rect.width() / 2, rect.height() / 2)
        c.drawRRect(skia.RRect.MakeRectXY(rect, rad, rad), paint(self.rgb, a))


def _hatch(c, rect, rgb, a, spacing=40, width=7, frame=True, ang=45):
    """Diagonal hatching inside rect (and a thin frame): money that is lost."""
    if a <= 0 or rect.width() <= 0 or rect.height() <= 0:
        return
    c.save(); c.clipRect(rect)
    p = paint(rgb, 0.8 * a, stroke=width)
    h = rect.height()
    x = rect.left() - h
    while x < rect.right():
        c.drawLine(x, rect.bottom(), x + h, rect.top(), p)
        x += spacing
    c.restore()
    if frame:
        c.drawRect(rect, paint(rgb, 0.9 * a, stroke=width * 1.2))


class Hatch(Item):
    """A rectangle filled with diagonal hatching that grows on: money lost (red by default).
    Hatch(x0, y0, x1, y1, t_in, dur=0.5, rgb=RED, grow="right" | "left" | "up" | "down", spacing=40, width=7)"""
    z = 22

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.5, rgb=RED, grow="right", spacing=40, width=7, frame=True, alpha=1.0, t_out=None,
                 z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.r = (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        self.dur, self.grow, self.spacing, self.wd, self.frame, self.alpha, self.rgb = dur, grow, spacing, width, frame, alpha, rgb

    def bounds(self, res):
        l, t, r, b = self.r
        return skia.Rect.MakeLTRB(l - 200, t - 200, r + 200, b + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t) * self.alpha
        if u <= 0 or a <= 0:
            return
        l, tp, r, b = self.r
        if self.grow == "right":
            rect = skia.Rect.MakeLTRB(l, tp, l + (r - l) * u, b)
        elif self.grow == "left":
            rect = skia.Rect.MakeLTRB(r - (r - l) * u, tp, r, b)
        elif self.grow == "down":
            rect = skia.Rect.MakeLTRB(l, tp, r, tp + (b - tp) * u)
        else:
            rect = skia.Rect.MakeLTRB(l, b - (b - tp) * u, r, b)
        _hatch(c, rect, self.rgb, a, self.spacing, self.wd, self.frame)


class QuoteSlip(Item):
    """White paper carrying ONE quoted passage in serif (the lines you give it), a red opening quote mark and a small
    source line under a rule. A typeset quote, NOT a facsimile: only words really said or written; list it in
    photos.json recreations.  QuoteSlip(x, y, w, h, t_in, lines=[...], source="...", size=150, rot=0.0)
    spans(res) -> [((cx, cy), width), ...]: the middle of each line of type in world px (rotation applied)."""
    z = 12

    def __init__(self, x, y, w, h, t_in, lines=(), source="", size=150, rot=0.0, mark=RED, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.source, self.size, self.rot, self.mark = x, y, w, h, list(lines), source, size, rot, mark
        self.pad = w * 0.085
        self.lead = size * 1.26
        self.y0 = -h / 2 + h * 0.2 + size * 0.75

    def _size(self, res):
        return min([self.size] + [kit.fit(res, ln, self.w - 2 * self.pad, "serif", 0.0) for ln in self.lines])

    def spans(self, res):
        sz = self._size(res); th = math.radians(self.rot); out = []
        for k, ln in enumerate(self.lines):
            wd = text_width(res, ln, sz, "serif", 0.0)
            dx, dy = -self.w / 2 + self.pad + wd / 2, self.y0 + k * self.lead - sz * 0.3
            out.append(((self.x + dx * math.cos(th) - dy * math.sin(th), self.y + dx * math.sin(th) + dy * math.cos(th)), wd))
        return out

    def bounds(self, res):
        r = max(self.w, self.h) * 0.7 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.7, {})] if self.sfx else []

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H, sz = self.w, self.h, self._size(res)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        off = 18 + 60 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((60, 50, 40), 0.35 * a, blur=24 + 46 * lift))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint(PAPER, a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.18 * a, 1.0)
        lx = -W / 2 + self.pad
        draw_text(c, res, "“", lx - sz * 0.08, -H / 2 + H * 0.2 + sz * 0.38, sz * 1.9, "serif", self.mark, a, 0.0, "left")
        for k, ln in enumerate(self.lines):
            draw_text(c, res, ln, lx, self.y0 + k * self.lead, sz, "serif", INK, a, 0.0, "left")
        if self.source:
            yb = H / 2 - H * 0.085
            c.drawLine(lx, yb - sz * 0.55, W / 2 - self.pad, yb - sz * 0.55, paint(PAPER_MUTE, 0.6 * a, stroke=6))
            ss = min(sz * 0.42, kit.fit(res, self.source, W - 2 * self.pad, "cond", 0.07))
            draw_text(c, res, self.source, lx, yb, ss, "cond", PAPER_MUTE, a, 0.07, "left")
        c.restore()


class Shift(Item):
    """Slides another item: drawn moved by `a` = (dx, dy) until t0, then travels to `b` over `dur` and stays there.
    add(Shift(card, a=(-1400, 0), b=(0, 0), t0=.., dur=0.8))   (add the Shift, not the child)."""

    def __init__(self, child, a=(0, 0), b=(0, 0), t0=0.0, dur=0.8, ease=ease_out_cubic):
        super().__init__(child.t_in, child.t_out, child.z, child.sfx)
        self.child, self.a, self.b, self.t0, self.dur, self.ease = child, a, b, t0, dur, ease

    def offset(self, t):
        u = self.ease(ramp(t, self.t0, self.dur))
        return self.a[0] + (self.b[0] - self.a[0]) * u, self.a[1] + (self.b[1] - self.a[1]) * u

    def visible(self, t):
        return self.child.visible(t)

    def bounds(self, res):
        bb = self.child.bounds(res)
        if bb is None:
            return None
        xs = (self.a[0], self.b[0]); ys = (self.a[1], self.b[1])
        return skia.Rect.MakeLTRB(bb.left() + min(xs), bb.top() + min(ys), bb.right() + max(xs), bb.bottom() + max(ys))

    def cues(self):
        return self.child.cues() if self.sfx else []

    def shakes(self):
        return self.child.shakes()

    def draw(self, c, res, t):
        dx, dy = self.offset(t)
        c.save(); c.translate(dx, dy); self.child.draw(c, res, t); c.restore()


class Arc(Item):
    """An arc of a ring that draws on clockwise: Arc(x, y, r, a0, sweep, t_in, dur=0.6, width=60, rgb=INK, dash=None)
    a0 in degrees (-90 = 12 o'clock), sweep in degrees."""
    z = 21

    def __init__(self, x, y, r, a0, sweep, t_in, dur=0.6, width=60, rgb=INK, dash=None, alpha=1.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.a0, self.sweep, self.dur, self.wd, self.dash, self.alpha, self.rgb = x, y, r, a0, sweep, dur, width, dash, alpha, rgb

    def bounds(self, res):
        R = self.r + self.wd + 200
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def cues(self):
        return [("whoosh", self.t_in, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = self.fade(t) * self.alpha
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kButt_Cap)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawArc(skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r), self.a0, self.sweep * u, False, p)
