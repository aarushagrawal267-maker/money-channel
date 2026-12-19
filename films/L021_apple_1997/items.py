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
                (ink / red / grey / dash / gone); numbers=True writes the day number in each square. cell_xy(i);
                taper=0.7 fades the later squares (a row that runs off into time: "years", no count)
    Entries     a small ledger table written in ink: rows (label, figure) that write on at their own times, red
                for a loss; a rule and a total with a double underline. row_y(i), fig_x
    Excerpt     a typeset page of a filing / release / article (white paper, kicker, grey rows, ONE real sentence in
                serif). A RECREATION: only words really written; list it in photos.json recreations. spans(res, phrase);
                margin(res) = paper left under the last row (assert >= 0.07: rows must not run off the slip);
                a kicker with "\n" is set on two lines (so it stays readable: "APPLE PRESS RELEASE\nSEPT 16, 1997 · ...")
    NameCard    a white index card: a kicker, a name in serif (keeps lowercase: NeXT, iMac), lines on their own cues
                (a line ("from NeXT", t, INK, "serif") is set in serif); spare(res) = card left under the last line
                (stage 3: assert >= 0.06)
    InkFig      a ledger figure written in ink: "(1,045)" red or "309" black, wipes on left -> right, optional
                double underline (a total); for the money column and the stations
Copied from films/L020_index_funds/items.py (recoloured for the paper look): Rule, Arrow, Block, Hatch (red
hatching = money lost), QuoteSlip (red quote mark), Shift, Arc.
Written for L021 stage 2 (chapters 2-3):
    Bracket     an accountant's bracket (a line with end ticks) drawn on left -> right: a part of a bar, red by default
    PriceTag    a paper price tag with a string to a world point; its price shows "?" until t_num, then lands at once
    Certificate a share certificate DRAWN FOR THIS FILM (ILLUSTRATION on it): double ink border, centred rows of type
    Balance     a two-pan balance in ink: a block ("$150M") or a row of squares on each pan, tilts (damped) on cue
    Scissors    red scissors that snip along a line (the cuts)
    Hourglass   an hourglass in ink whose sand runs between t0 and t1 (time bought)
Written for L021 stage 3 (chapters 4-5):
    Cartons     plain product cartons drawn in ink (no brand): pop in, FLY to a new place shrinking (a crowd that
                collapses into a few boxes), fade (gone=) or fall away (fall=); glyph "screen" (a computer) / "part"
    LabelCard   a white card with ONE name centred in serif (iMac, iBook) and an optional small line
    Grid2x2     a two-by-two grid inked on (box, then cross), headings over the columns and left of the rows on cue;
                a dashed pencil skeleton waits before it; cell(c, r)
    Heads       a unit chart of people (head-and-shoulders marks, one mark = N people), column by column; ranges
                go ink / red / fall (drop away, leaving dashed ghosts) on cue
    CalendarPage a month page of day squares with numbers (first weekday, a red pencil ring round one day)
    Cover       a plain sheet lying over a photo that slides away on cue (the reveal)
    CropPrint   a Print that shows only a crop (l, t, r, b fractions) of its photo
Written for L021 stage 4 (chapter 6 and the finale):
    LoopArrow   one leg of a loop diagram: an arc with an arrowhead that draws on (negative sweep = counter-clockwise)
    ListSlip    a white slip with a hand list (ILLUSTRATION: generic rows); rows write on, struck in red pencil on cue
    PlainCards  plain plastic cards (ILLUSTRATION: no brand) with a kind label; pop in, struck out in red on cue
    Grow        scales another item about an anchor (the money column re-set bigger in the finale; pulses read it in turn)
    Dot         a small ink dot that pops in (a node of a loop diagram)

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
                 t_out=None, z=None, sfx=True, taper=0.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cols, self.cell = x, y, n, cols, cell
        self.taper = taper                                   # 0..1: later squares fade (a row that runs off into time)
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
            a = a0 * clamp(ua) * (1 - self.taper * i / max(1, self.n - 1))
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
        nk = len(self.kicker.split("\n")) if self.kicker else 1       # a kicker with "\n" takes two lines
        return -self.h / 2 + self.h * 0.13 + self.size * 1.6 + (nk - 1) * self.size * 0.62 * 1.2   # first grey row

    def _ty(self, k):
        return self._y0() + (self.rb + k) * self.lead                    # baseline of text line k (local)

    def margin(self, res):
        """Paper left below the lowest row (or line of type), as a share of the page height. Keep it >= 0.07: the
        rows and the passage must sit ON the paper (ch1 F's first excerpt ran its last rows off the slip)."""
        n = len(self.lines(res))
        last = self._ty(n + self.ra - 1) - self.size * 0.3 + self.size * 0.15 if self.ra else self._ty(n - 1) + self.size * 0.3
        return (self.h / 2 - last) / self.h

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
            kl = self.kicker.split("\n")
            ks = min([self.size * 0.62] + [kit.fit(res, k_, W - 2 * self.pad, "cond", 0.08) for k_ in kl])
            yk = -H / 2 + H * 0.13
            for j, k_ in enumerate(kl):
                draw_text(c, res, k_, lx, yk + j * self.size * 0.62 * 1.2, ks, "cond", PAPER_MUTE, a, 0.08, "left")
            yr = yk + (len(kl) - 1) * self.size * 0.62 * 1.2 + ks * 0.45
            c.drawLine(lx, yr, W / 2 - self.pad, yr, paint(PAPER_MUTE, 0.5 * a, stroke=5))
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

    def spare(self, res):
        """Card left under the last line's baseline, as a share of the card height (stage 3: assert >= 0.06; a card
        whose lines run off its bottom edge reads as a mistake)."""
        y = -self.h / 2 + self.h * 0.11
        if self.kicker:
            y += min(self.ls * 0.82, kit.fit(res, self.kicker, self.w - 2 * self.pad, "cond", 0.08))
        y += self.ns * 1.02 + self.ls * 0.5 + self.ls * 1.36 * len(self.lines)
        return (self.h / 2 - y) / self.h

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
            fnt = ln[3] if len(ln) > 3 else "cond"            # "serif" for a line that must keep lowercase (from NeXT)
            y += self.ls * 1.36
            la = a * ramp(t, lt, 0.22)
            if la > 0:
                tr = 0.04 if fnt == "cond" else 0.0
                size = min(self.ls * (1.12 if fnt != "cond" else 1.0), kit.fit(res, txt, wd, fnt, tr))
                draw_text(c, res, txt, lx, y, size, fnt, rgb, la, tr, "left")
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


# ====================================================================== written for L021 stage 2 (chapters 2 and 3)

def _spring(t, k=4.2, w=9.0):
    """0 -> 1 with a damped swing (a balance beam settling); 0 before t = 0."""
    if t <= 0:
        return 0.0
    return 1 - math.exp(-k * t) * math.cos(w * t)


class Bracket(Item):
    """An accountant's bracket drawn on left -> right: a line from x0 to x1 at y with end ticks `tick` long (positive =
    ticks point down, negative = up). Bracket(x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=RED)"""
    z = 55

    def __init__(self, x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=RED, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.tick, self.dur, self.wd, self.rgb = x0, x1, y, tick, dur, width, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - abs(self.tick) - 200, self.x1 + 200, self.y + abs(self.tick) + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.45, {"dur": round(max(0.3, self.dur), 2)})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, 0.92 * a, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap)
        xe = self.x0 + (self.x1 - self.x0) * u
        c.drawLine(self.x0, self.y + self.tick, self.x0, self.y, p)
        c.drawLine(self.x0, self.y, xe, self.y, p)
        if u > 0.97:
            c.drawLine(self.x1, self.y, self.x1, self.y + self.tick, p)


class PriceTag(Item):
    """A paper price tag lying on the sheet (a drawn device, not a document): a white tag with a pointed left end, a hole
    and a string that runs to `string_to` (a world point). The price `text` shows "?" for every digit until t_num, then
    lands at once (no roll: no passing figure). sub = a small grey line under it.
    PriceTag(x, y, w, h, t_in, text="$400M", t_num=..., sub="HEADLINE · DEC 1996", rot=-4, string_to=(x, y))"""
    z = 16

    def __init__(self, x, y, w, h, t_in, text, t_num=None, sub="", rot=-4.0, string_to=None, size=None, rgb=INK,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.text, self.sub, self.rot = x, y, w, h, text, sub, rot
        self.t_num = t_in if t_num is None else t_num
        self.string_to, self.size, self.rgb = string_to, size, rgb

    def hole(self):
        """World point of the tag's hole (rotation applied)."""
        hx, th = -self.w / 2 + self.h * 0.27, math.radians(self.rot)
        return self.x + hx * math.cos(th), self.y + hx * math.sin(th)

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        bb = skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)
        if self.string_to:
            sx, sy = self.string_to
            bb = skia.Rect.MakeLTRB(min(bb.left(), sx - 100), min(bb.top(), sy - 100), max(bb.right(), sx + 100), max(bb.bottom(), sy + 300))
        return bb

    def cues(self):
        return [("pop", self.t_in, 0.55, {})] if self.sfx else []

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        if self.string_to:                                   # the string, under the tag
            hx, hy = self.hole(); sx, sy = self.string_to
            u = ease_out_cubic(ramp(t, self.t_in + 0.15, 0.45))
            if u > 0:
                ex, ey = hx + (sx - hx) * u, hy + (sy - hy) * u
                p = skia.Path(); p.moveTo(hx, hy)
                p.quadTo((hx + ex) / 2, max(hy, ey) + 0.12 * abs(ex - hx), ex, ey)
                c.drawPath(p, paint(PENCIL, 0.95 * a, stroke=9))
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        k = H * 0.42
        path = skia.Path()
        path.moveTo(-W / 2 + k, -H / 2); path.lineTo(W / 2, -H / 2); path.lineTo(W / 2, H / 2); path.lineTo(-W / 2 + k, H / 2)
        path.lineTo(-W / 2, 0); path.close()
        off = 16 + 60 * lift
        c.save(); c.translate(off * 0.4, off); c.drawPath(path, paint((60, 50, 40), 0.33 * a, blur=24 + 46 * lift)); c.restore()
        c.drawPath(path, paint(PAPER, a))
        c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.18 * a, 1.0)
        c.restore()
        c.drawPath(path, paint(PAPER_MUTE, 0.55 * a, stroke=5))
        hx = -W / 2 + H * 0.27
        c.drawCircle(hx, 0, H * 0.075, paint(SHEET, a)); c.drawCircle(hx, 0, H * 0.075, paint(PAPER_MUTE, 0.8 * a, stroke=6))
        tx0, tw = -W / 2 + H * 0.5, W - H * 0.5 - W * 0.06
        txt = self.text if t >= self.t_num else "".join("?" if ch.isdigit() else ch for ch in self.text)
        size = min(self.size or H * 0.5, kit.fit(res, self.text, tw, "cond", 0.03))
        pop = 1 + 0.12 * (1 - ease_out_cubic(ramp(t, self.t_num, 0.4))) if t >= self.t_num else 1.0
        cx, cy = tx0 + tw / 2, -H * 0.02 + (0 if self.sub else size * 0.36)
        c.save(); c.translate(cx, cy - size * 0.35); c.scale(pop, pop)
        draw_text(c, res, txt, 0, size * 0.35, size, "cond", self.rgb if t >= self.t_num else RED, a, 0.03, "center")
        c.restore()
        if self.sub:
            ss = min(H * 0.15, kit.fit(res, self.sub, tw, "cond", 0.08))
            draw_text(c, res, self.sub, cx, H / 2 - H * 0.16, ss, "cond", PAPER_MUTE, a, 0.08, "center")
        c.restore()


class Certificate(Item):
    """A share certificate DRAWN FOR THIS FILM (an ILLUSTRATION, not a facsimile: plain type, no logo, no seal): white
    paper, a double ink border with corner squares, centred rows of type. rows = [dict(text, y, size, font="cond",
    rgb=INK, track=0.06, t=None)] (y = local baseline from the centre; t = its own cue, default t_in). note (bottom
    edge, grey) = "ILLUSTRATION". row_xy(i) = world point of row i's centre (rotation applied); row_w(res, i)."""
    z = 12

    def __init__(self, x, y, w, h, t_in, rows=(), note="ILLUSTRATION", rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rows, self.note, self.rot = x, y, w, h, [dict(r) for r in rows], note, rot

    def row_xy(self, i):
        r = self.rows[i]; th = math.radians(self.rot); dy = r["y"] - r["size"] * 0.35
        return self.x - dy * math.sin(th), self.y + dy * math.cos(th)

    def row_w(self, res, i):
        r = self.rows[i]
        return text_width(res, r["text"], r["size"], r.get("font", "cond"), r.get("track", 0.06 if r.get("font", "cond") == "cond" else 0.0))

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
        m1, m2 = W * 0.03, W * 0.045
        c.drawRect(skia.Rect.MakeLTRB(-W / 2 + m1, -H / 2 + m1, W / 2 - m1, H / 2 - m1), paint(INK, 0.85 * a, stroke=14))
        c.drawRect(skia.Rect.MakeLTRB(-W / 2 + m2, -H / 2 + m2, W / 2 - m2, H / 2 - m2), paint(INK, 0.6 * a, stroke=5))
        q = W * 0.035
        for sx in (-1, 1):
            for sy in (-1, 1):
                cx, cy = sx * (W / 2 - m1), sy * (H / 2 - m1)
                c.drawRect(skia.Rect.MakeLTRB(cx - q / 2, cy - q / 2, cx + q / 2, cy + q / 2), paint(PAPER, a))
                c.drawRect(skia.Rect.MakeLTRB(cx - q / 2, cy - q / 2, cx + q / 2, cy + q / 2), paint(INK, 0.85 * a, stroke=8))
        for r in self.rows:
            ra = a * ramp(t, r.get("t", self.t_in) or self.t_in, 0.25)
            if ra <= 0:
                continue
            f = r.get("font", "cond"); tr = r.get("track", 0.06 if f == "cond" else 0.0)
            size = min(r["size"], kit.fit(res, r["text"], W - 2 * m2 - W * 0.08, f, tr))
            draw_text(c, res, r["text"], 0, r["y"], size, f, r.get("rgb", INK), ra, tr, "center")
        if self.note:
            ns = min(H * 0.045, 80)
            draw_text(c, res, self.note, 0, H / 2 - m2 - ns * 0.6, ns, "cond", PAPER_MUTE, a, 0.12, "center")
        c.restore()


class Balance(Item):
    """A two-pan balance drawn in ink: an ILLUSTRATION of a comparison (the tilt is a picture of the narration's point,
    not a measure). (x, y) = the pivot; beam half-length `half`; the pans hang `drop` below the beam's ends.
    Each side: dict(t=when its load drops in, kind="block", text="$150M", w=420, h=200, rgb=INK) or
    dict(t, kind="cells", n=5, cell=110, gap=22, label="OFFICE · 5 YEARS", rgb=INK) (a label sits above the beam's
    end, clear of the strings). tilt = degrees at t_tilt
    (positive = the RIGHT pan goes down), a damped swing. pan_xy(i, t)."""
    z = 22

    def __init__(self, x, y, t_in, left, right, tilt=9.0, t_tilt=None, half=950, drop=380, pan_w=720, foot=None,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.half, self.drop, self.pan_w = x, y, half, drop, pan_w
        self.sides = (dict(left), dict(right))
        self.tilt_deg, self.t_tilt = tilt, t_tilt
        self.foot = y + drop + 200 if foot is None else foot

    def tilt(self, t):
        return 0.0 if self.t_tilt is None else self.tilt_deg * _spring(t - self.t_tilt)

    def pan_xy(self, i, t):
        th = math.radians(self.tilt(t)); sgn = -1 if i == 0 else 1
        return self.x + sgn * self.half * math.cos(th), self.y + sgn * self.half * math.sin(th) + self.drop

    def bounds(self, res):
        r = self.half + self.pan_w / 2 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - 900, self.x + r, self.foot + 300)

    def cues(self):
        if not self.sfx:
            return []
        out = [("pop", s["t"] + 0.2, 0.45, {}) for s in self.sides]
        if self.t_tilt is not None:
            out.append(("whoosh", self.t_tilt, 0.3, {}))
        return out

    def _load(self, c, res, s, px, py, a):
        if s.get("kind", "block") == "block":
            w, h = s.get("w", 420), s.get("h", 200)
            r = skia.Rect.MakeLTRB(px - w / 2, py - h, px + w / 2, py)
            c.drawRRect(skia.RRect.MakeRectXY(r, 8, 8), paint(s.get("rgb", INK), a))
            if s.get("text"):
                size = min(h * 0.62, kit.fit(res, s["text"], w - 60, "cond", 0.03))
                draw_text(c, res, s["text"], px, py - h / 2 + size * 0.36, size, "cond", PAPER, a, 0.03, "center")
            return py - h
        n, cs, g = s.get("n", 5), s.get("cell", 110), s.get("gap", 22)
        tw = n * cs + (n - 1) * g
        for k in range(n):
            x0 = px - tw / 2 + k * (cs + g)
            c.drawRect(skia.Rect.MakeLTRB(x0, py - cs, x0 + cs, py), paint(s.get("rgb", INK), a))
        return py - cs

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        th = math.radians(self.tilt(t))
        post = paint(INK, a, stroke=26); post.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(self.x, self.y, self.x, self.foot, post)
        c.drawLine(self.x - 330, self.foot, self.x + 330, self.foot, post)
        ends = [(self.x - self.half * math.cos(th), self.y - self.half * math.sin(th)),
                (self.x + self.half * math.cos(th), self.y + self.half * math.sin(th))]
        beam = paint(INK, a, stroke=30); beam.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(*ends[0], *ends[1], beam)
        c.drawCircle(self.x, self.y, 46, paint(INK, a)); c.drawCircle(self.x, self.y, 18, paint(PAPER, a))
        thin = paint(INK, 0.85 * a, stroke=8)
        for i, (ex, ey) in enumerate(ends):
            py = ey + self.drop
            c.drawLine(ex, ey, ex - self.pan_w / 2, py, thin); c.drawLine(ex, ey, ex + self.pan_w / 2, py, thin)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(ex - self.pan_w / 2 - 30, py, ex + self.pan_w / 2 + 30, py + 30), 14, 14),
                        paint(INK, a))
            c.drawCircle(ex, ey, 22, paint(INK, a))
            s = self.sides[i]
            u = ramp(t, s["t"], 0.26)
            if u > 0:
                fall = (1 - u * u) * 360
                self._load(c, res, s, ex, py - fall, a * min(1.0, u * 2.5))
                if s.get("label"):                           # above the beam's end: clear of the pan's strings
                    size = s.get("label_size", 92)
                    draw_text(c, res, s["label"], ex, ey - 75, size, "cond", INK, a * min(1.0, u * 2.5), 0.06, "center")


class Scissors(Item):
    """Red scissors that snip along a line from (x0, y) to (x1, y) between t_in and t_in + dur, the blades opening and
    closing `snips` times; they stay at x1 afterwards. size = the blade length. t_show = when they appear (waiting at
    x0; default just before t_in). Scissors(x0, x1, y, t_in, dur=0.8, t_show=None)"""
    z = 62

    def __init__(self, x0, x1, y, t_in, dur=0.8, size=260, snips=3, rgb=RED, t_show=None, t_out=None, z=None, sfx=True):
        self.t_go = t_in
        super().__init__(t_in - 0.1 if t_show is None else min(t_show, t_in), t_out, z, sfx)
        self.x0, self.x1, self.y, self.dur, self.size, self.snips, self.rgb = x0, x1, y, dur, size, snips, rgb

    def bounds(self, res):
        r = self.size * 1.6
        return skia.Rect.MakeLTRB(min(self.x0, self.x1) - r, self.y - r, max(self.x0, self.x1) + r, self.y + r)

    def cues(self):
        if not self.sfx:
            return []
        return [("snip", self.t_go + self.dur * (k + 0.5) / self.snips, 0.6, {}) for k in range(self.snips)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.15)
        if a <= 0:
            return
        u = ramp(t, self.t_go, self.dur)
        x = self.x0 + (self.x1 - self.x0) * ease_in_out(u)
        op = math.radians(4 + 18 * abs(math.sin(u * math.pi * self.snips))) if 0 < u < 1 else math.radians(6)
        L = self.size
        c.save(); c.translate(x, self.y)
        ink = paint(self.rgb, a)
        for sgn in (-1, 1):
            c.save(); c.rotate(math.degrees(sgn * op))
            blade = skia.Path(); blade.moveTo(-L * 0.06, -L * 0.05); blade.lineTo(L, 0); blade.lineTo(-L * 0.06, L * 0.05)
            blade.close()
            c.drawPath(blade, ink)
            hx, hy = -L * 0.45, -sgn * L * 0.17                # the handle is on the other side of the pivot (they cross)
            c.drawLine(-L * 0.04, 0, hx + L * 0.13, hy * 0.75, paint(self.rgb, a, stroke=L * 0.07))
            c.drawOval(skia.Rect.MakeLTRB(hx - L * 0.16, hy - L * 0.11, hx + L * 0.16, hy + L * 0.11), paint(self.rgb, a, stroke=L * 0.055))
            c.restore()
        c.drawCircle(0, 0, L * 0.035, paint(PAPER, a))
        c.restore()


class Hourglass(Item):
    """An hourglass drawn in ink: two plates, a glass outline, sand that runs from the top bulb to the bottom between
    t0 and t1 (a thin stream while it runs). (x, y) = centre, h = height. Hourglass(x, y, h, t_in, t0, t1)"""
    z = 24

    def __init__(self, x, y, h, t_in, t0, t1, rgb=INK, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.h, self.t0, self.t1, self.rgb = x, y, h, t0, t1, rgb

    def bounds(self, res):
        r = self.h * 0.7 + 200
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.4, {})] if self.sfx else []

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        h = self.h; w = h * 0.56; g = h * 0.05                # bulb half-width, neck half-width
        c.save(); c.translate(self.x, self.y); c.scale(s, s)
        top, bot = -h / 2 + h * 0.06, h / 2 - h * 0.06
        u = ramp(t, self.t0, self.t1 - self.t0)
        sand = paint(self.rgb, 0.9 * a)
        ht = (bot - top) / 2 - g                              # height of one bulb's triangle
        lv = 0.85 * (1 - u)                                   # top sand: a triangle shrinking towards the neck
        if lv > 0.01:
            y0 = -g - ht * lv; hw = (w - g) * lv + g
            p = skia.Path(); p.moveTo(-hw, y0); p.lineTo(hw, y0); p.lineTo(g * 0.6, -g * 0.2); p.lineTo(-g * 0.6, -g * 0.2); p.close()
            c.drawPath(p, sand)
        lb = 0.85 * u                                         # bottom sand: a heap growing from the floor
        if lb > 0.01:
            y1 = bot - ht * lb * 0.8
            p = skia.Path(); p.moveTo(-(w - g) * 0.98, bot); p.lineTo((w - g) * 0.98, bot); p.lineTo(0, y1); p.close()
            c.drawPath(p, sand)
        if 0 < u < 1:
            c.drawLine(0, -g, 0, bot - ht * lb * 0.8, paint(self.rgb, 0.9 * a, stroke=max(6, g * 0.35)))
        glass = skia.Path()
        glass.moveTo(-w, top); glass.lineTo(w, top); glass.lineTo(g, 0); glass.lineTo(w, bot); glass.lineTo(-w, bot); glass.lineTo(-g, 0); glass.close()
        c.drawPath(glass, paint(self.rgb, a, stroke=max(10, h * 0.018)))
        pl = paint(self.rgb, a)
        for yy in (-h / 2, h / 2 - h * 0.06):
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w * 1.18, yy, w * 1.18, yy + h * 0.06), 10, 10), pl)
        c.restore()


# ====================================================================== written for L021 stage 3 (chapters 4 and 5)

def _carton(c, res, w, h, a, glyph=None, label=None, ink=INK):
    """A product carton drawn in ink (a picture of 'a product': no brand, no logo), centred on (0, 0)."""
    r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
    c.drawRect(r.makeOffset(w * 0.02 + 6, h * 0.05 + 8), paint((60, 50, 40), 0.26 * a, blur=max(10, w * 0.04)))
    c.drawRect(r, paint(PAPER, a))
    paper_fill(c, res, r, 0.16 * a, 1.0)
    lid = h * 0.2
    c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, -h / 2 + lid), paint(PAPER_MUTE, 0.15 * a))
    c.drawRect(skia.Rect.MakeLTRB(-w * 0.07, -h / 2, w * 0.07, -h / 2 + lid), paint(PAPER_MUTE, 0.34 * a))
    sw = max(5.0, min(w, h) * 0.035)
    c.drawLine(-w / 2, -h / 2 + lid, w / 2, -h / 2 + lid, paint(ink, 0.6 * a, stroke=sw * 0.7))
    c.drawRect(r, paint(ink, 0.9 * a, stroke=sw))
    fy = lid / 2 - (h * 0.07 if label else 0)                # centre of the face under the lid
    gp = paint(ink, 0.85 * a, stroke=sw * 0.8)
    if glyph == "screen":                                    # a computer: a small monitor on a stand
        gw, gh = w * 0.36, h * 0.3
        c.drawRoundRect(skia.Rect.MakeLTRB(-gw / 2, fy - gh / 2 - h * 0.04, gw / 2, fy + gh / 2 - h * 0.04), gw * 0.1, gw * 0.1, gp)
        yb = fy + gh / 2 - h * 0.04
        c.drawLine(0, yb, 0, yb + h * 0.06, gp); c.drawLine(-gw * 0.22, yb + h * 0.06, gw * 0.22, yb + h * 0.06, gp)
    elif glyph == "part":                                    # parts: a few small squares
        q = min(w, h) * 0.12
        for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            c.drawRect(skia.Rect.MakeXYWH(dx * q * 0.75 - q / 2, fy + dy * q * 0.75 - q / 2, q, q), gp)
    if label:
        size = min(h * 0.2, kit.fit(res, label, w * 0.82, "cond", 0.06))
        draw_text(c, res, label, 0, h / 2 - h * 0.13, size, "cond", ink, a, 0.06, "center")


class Cartons(Item):
    """Product cartons drawn in ink (a picture of products: plain boxes, no brand). Each pops in at its own time and
    may FLY to a new place, shrinking as it travels (a crowd collapsing into a few boxes), fade at `gone`, or FALL away.
    Cartons([dict(x, y, w, h, t, rot=0, glyph=None | "screen" | "part", label=None,
                  fly=dict(x, y, t, dur=0.8, scale=0.5, rot=0), gone=None, fall=None)])
    pos(i, t) = centre of carton i at t (fly applied)."""
    z = 18

    def __init__(self, boxes, t_out=None, z=None, sfx=True):
        boxes = [dict(b) for b in boxes]
        super().__init__(min(b["t"] for b in boxes) - 0.05, t_out, z, sfx)
        self.boxes = boxes

    def _fly(self, b, t):
        f = b.get("fly")
        if not f:
            return b["x"], b["y"], b.get("rot", 0.0), 1.0
        u = ease_in_out(ramp(t, f["t"], f.get("dur", 0.8)))
        return (b["x"] + (f["x"] - b["x"]) * u, b["y"] + (f["y"] - b["y"]) * u,
                b.get("rot", 0.0) + (f.get("rot", 0.0) - b.get("rot", 0.0)) * u, 1 + (f.get("scale", 0.5) - 1) * u)

    def pos(self, i, t):
        x, y, _, _ = self._fly(self.boxes[i], t)
        return x, y

    def bounds(self, res):
        xs, ys, m = [], [], 0
        for b in self.boxes:
            xs += [b["x"]] + ([b["fly"]["x"]] if b.get("fly") else [])
            ys += [b["y"]] + ([b["fly"]["y"]] if b.get("fly") else [])
            m = max(m, b["w"], b["h"])
        return skia.Rect.MakeLTRB(min(xs) - m, min(ys) - m, max(xs) + m, max(ys) + m + 600)

    def cues(self):
        if not self.sfx:
            return []
        ts = sorted(b["t"] for b in self.boxes)
        out = [("pop", ts[0], 0.45, {})]
        if len(ts) > 3:
            out.append(("ticks", ts[1], 0.3, {}))
        fl = [b["fly"]["t"] for b in self.boxes if b.get("fly")]
        if fl:
            out.append(("whoosh", min(fl), 0.35, {}))
        return out

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0:
            return
        for b in self.boxes:
            s, a, lift = drop_anim(t, b["t"], 0.35)
            a *= a0
            if b.get("gone") is not None:
                a *= 1 - ramp(t, b["gone"], 0.3)
            dy = 0.0
            if b.get("fall") is not None:
                v = ramp(t, b["fall"], 0.55)
                dy = 420 * v * v; a *= 1 - v
            if a <= 0:
                continue
            x, y, rot, k = self._fly(b, t)
            c.save(); c.translate(x, y + dy); c.rotate(rot + 2.0 * lift); c.scale(s * k, s * k)
            _carton(c, res, b["w"], b["h"], a, b.get("glyph"), b.get("label"))
            c.restore()


class LabelCard(Item):
    """A white card lying on the sheet with ONE name centred on it (serif keeps lowercase: iMac, iBook) and an optional
    small line under it. LabelCard(x, y, w, h, t_in, text, size=200, sub=None, t_sub=None, rot=0, font="serif",
    fill=PAPER, ink=INK)  (x, y) = centre."""
    z = 16

    def __init__(self, x, y, w, h, t_in, text, size=200, sub=None, t_sub=None, rot=0.0, font="serif", fill=PAPER, ink=INK,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.text, self.size, self.sub, self.rot, self.font = x, y, w, h, text, size, sub, rot, font
        self.t_sub = t_in + 0.15 if t_sub is None else t_sub
        self.fill, self.ink = fill, ink

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        return [("pop", self.t_in, 0.5, {})] if self.sfx else []

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        off = 16 + 60 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((60, 50, 40), 0.33 * a, blur=24 + 46 * lift))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint(self.fill, a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.16 * a, 1.0)
        tr = 0.0 if self.font == "serif" else 0.04
        size = min(self.size, kit.fit(res, self.text, W * 0.84, self.font, tr))
        yb = (size * 0.34) - (H * 0.1 if self.sub else 0)
        draw_text(c, res, self.text, 0, yb, size, self.font, self.ink, a, tr, "center")
        if self.sub:
            sa = a * ramp(t, self.t_sub, 0.2)
            ss = min(H * 0.13, kit.fit(res, self.sub, W * 0.84, "cond", 0.08))
            draw_text(c, res, self.sub, 0, H / 2 - H * 0.14, ss, "cond", PAPER_MUTE, sa, 0.08, "center")
        c.restore()


class Grid2x2(Item):
    """A two-by-two grid drawn in black ink (an outer box, then the cross) with headings above the columns and left
    of the rows, each on its own cue. From t_in until it is inked it waits as a faint dashed pencil skeleton.
    Grid2x2(x0, y0, cw, ch, t_in, t_draw, cols=[("CONSUMER", t), ("PRO", t)], rows=[("DESKTOP", t), ("PORTABLE", t)],
            size=110, dur=1.0, width=14)   (x0, y0) = top-left corner; cell(c, r) = centre of column c, row r."""
    z = 26

    def __init__(self, x0, y0, cw, ch, t_in, t_draw, cols=(), rows=(), size=110, dur=1.0, width=14, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.cw, self.ch, self.t_draw, self.dur, self.wd = x0, y0, cw, ch, t_draw, dur, width
        self.cols, self.rows, self.size = list(cols), list(rows), size
        x1, y1, xm, ym = x0 + 2 * cw, y0 + 2 * ch, x0 + cw, y0 + ch
        p = skia.Path()
        p.moveTo(x0, y0); p.lineTo(x1, y0); p.lineTo(x1, y1); p.lineTo(x0, y1); p.close()
        p.moveTo(xm, y0); p.lineTo(xm, y1)
        p.moveTo(x0, ym); p.lineTo(x1, ym)
        self.path = p

    def cell(self, c, r):
        return self.x0 + (c + 0.5) * self.cw, self.y0 + (r + 0.5) * self.ch

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.size * 6, self.y0 - self.size * 2.5, self.x0 + 2 * self.cw + 200, self.y0 + 2 * self.ch + 200)

    def cues(self):
        if not self.sfx:
            return []
        return [("pencil", self.t_draw, 0.55, {"dur": round(max(0.3, self.dur), 2)})] + [("pop", t, 0.3, {}) for _, t in self.cols + self.rows]

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.t_draw, self.dur))
        sk = a * ramp(t, self.t_in, 0.4) * (1 - u)
        if sk > 0:
            p = paint(PENCIL, 0.8 * sk, stroke=7); p.setPathEffect(skia.DashPathEffect.Make([30, 24], 0))
            c.drawPath(self.path, p)
        if u > 0:
            p = paint(INK, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(partial_path(self.path, u), p)
        for k, (txt, tt) in enumerate(self.cols):
            ha = a * ramp(t, tt, 0.2)
            if ha > 0:
                yy = self.y0 - self.size * 0.45 + (1 - ease_out_cubic(ramp(t, tt, 0.3))) * self.size * 0.25
                draw_text(c, res, txt, self.x0 + (k + 0.5) * self.cw, yy, self.size, "cond", INK, ha, 0.1, "center")
        for k, (txt, tt) in enumerate(self.rows):
            ha = a * ramp(t, tt, 0.2)
            if ha > 0:
                xx = self.x0 - self.size * 0.4 - (1 - ease_out_cubic(ramp(t, tt, 0.3))) * self.size * 0.25
                draw_text(c, res, txt, xx, self.y0 + (k + 0.5) * self.ch + self.size * 0.36, self.size, "cond", INK, ha, 0.1, "right")


class Heads(Item):
    """A unit chart of people: n marks (a head and shoulders in ink; one mark = a number of people) in `rows` rows,
    filled column by column (so a range of marks is a block of columns, kept on the left, lost on the right). They wait
    as dashed outlines (state "dash"), then ranges change state on cue as in DayCells: steps=[dict(t, a, b, state,
    dur=0.4, order="seq" | "rev")], states ink / red / fall (a red mark that drops away and fades, leaving a dashed ghost).
    Heads(x, y, n, rows, w, t_in, pitch=(px, py), steps=..., state="dash", appear=0.5)  (x, y) = top-left; mark_xy(i)."""
    z = 30

    def __init__(self, x, y, n, rows, w, t_in, pitch=None, steps=(), state="dash", appear=0.5, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.rows, self.w = x, y, n, rows, w
        self.h = w * 1.3
        self.px, self.py = pitch or (w * 1.4, self.h * 1.45)
        self.steps, self.state0, self.appear = list(steps), state, appear
        self.order = {}
        for k, s in enumerate(self.steps):
            idx = list(range(int(s["a"]), int(s["b"])))
            if s.get("order") == "rev":
                idx = idx[::-1]
            self.order[k] = {i: j for j, i in enumerate(idx)}

    def mark_xy(self, i):
        return self.x + (i // self.rows) * self.px + self.w / 2, self.y + (i % self.rows) * self.py + self.h / 2

    def size(self):
        cols = (self.n + self.rows - 1) // self.rows
        return (cols - 1) * self.px + self.w, (self.rows - 1) * self.py + self.h

    def bounds(self, res):
        w, h = self.size()
        return skia.Rect.MakeLTRB(self.x - 300, self.y - 300, self.x + w + 300, self.y + h + 800)

    def cues(self):
        if not self.sfx:
            return []
        out = [("ticks", self.t_in, 0.3, {})]
        for s in self.steps:
            out.append(("whoosh" if s["state"] == "fall" else "pencil", s["t"], 0.35, {"dur": round(max(0.3, s.get("dur", 0.4)), 2)}))
        return out

    def _state(self, i, t):
        st, ts = self.state0, None
        for k, s in enumerate(self.steps):
            if s["a"] <= i < s["b"]:
                m = max(1, len(self.order[k]))
                ti = s["t"] + s.get("dur", 0.4) * self.order[k][i] / m
                if t >= ti:
                    st, ts = s["state"], ti
        return st, ts

    def _glyph(self, w, h):
        r = w * 0.25
        head = skia.Path(); head.addCircle(0, -h / 2 + r, r)
        y0, k = -h / 2 + 2 * r + w * 0.08, w * 0.3
        body = skia.Path()
        body.moveTo(-w / 2, h / 2); body.lineTo(-w / 2, y0 + k); body.quadTo(-w / 2, y0, -w / 2 + k, y0)
        body.lineTo(w / 2 - k, y0); body.quadTo(w / 2, y0, w / 2, y0 + k); body.lineTo(w / 2, h / 2); body.close()
        return head, body

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0:
            return
        head, body = self._glyph(self.w, self.h)
        dash = paint(PENCIL, 0.9 * a0, stroke=max(4, self.w * 0.06)); dash.setPathEffect(skia.DashPathEffect.Make([self.w * 0.14, self.w * 0.1], 0))
        for i in range(self.n):
            ti = self.t_in + (self.appear * i / max(1, self.n - 1) if self.appear > 0 else 0)
            ua = ramp(t, ti, 0.2)
            if ua <= 0:
                continue
            cx, cy = self.mark_xy(i)
            st, ts = self._state(i, t)
            c.save(); c.translate(cx, cy)
            if st == "dash" or st == "fall":                 # waiting, or the ghost a fallen mark leaves
                c.drawPath(head, dash); c.drawPath(body, dash)
            if st in ("ink", "red"):
                u = ramp(t, ts, 0.18)
                if st == "red":                              # red ink over the black one
                    c.drawPath(head, paint(INK, a0 * ua * (1 - u))); c.drawPath(body, paint(INK, a0 * ua * (1 - u)))
                col = INK if st == "ink" else RED
                c.drawPath(head, paint(col, a0 * ua * (0.3 + 0.7 * u) if st == "ink" else a0 * ua * u))
                c.drawPath(body, paint(col, a0 * ua * (0.3 + 0.7 * u) if st == "ink" else a0 * ua * u))
            elif st == "fall":
                v = ramp(t, ts, 0.6)
                if v < 1:
                    c.save(); c.translate(0, 300 * v * v); c.rotate(25 * v * (1 if i % 2 else -1))
                    c.drawPath(head, paint(RED, a0 * ua * (1 - v))); c.drawPath(body, paint(RED, a0 * ua * (1 - v)))
                    c.restore()
            c.restore()


class CalendarPage(Item):
    """A month page on white paper: the title, weekday initials (S M T W T F S) and one square per day with its number
    (the film's unit of time: one square = one day). first = weekday of day 1 (0 = Sunday). ring=(day, t): a red pencil
    ring is drawn round that day at t. CalendarPage(x, y, w, h, t_in, title="AUGUST 1998", days=31, first=6,
    ring=(15, t), rot=0)  (x, y) = centre; day_xy(d) = world centre of day d."""
    z = 14

    def __init__(self, x, y, w, h, t_in, title="", days=31, first=0, ring=None, rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.title, self.days, self.first, self.ring, self.rot = x, y, w, h, title, days, first, ring, rot
        self.pad = w * 0.07
        self.weeks = (first + days + 6) // 7
        self.cs = (w - 2 * self.pad) / 7
        self.top = -h / 2 + h * 0.23                         # local y of the first week row's top
        self.rh = (h / 2 - self.pad * 0.8 - self.top) / self.weeks

    def _local(self, d):
        k = self.first + d - 1
        return -self.w / 2 + self.pad + (k % 7 + 0.5) * self.cs, self.top + (k // 7 + 0.5) * self.rh

    def day_xy(self, d):
        lx, ly = self._local(d); th = math.radians(self.rot)
        return self.x + lx * math.cos(th) - ly * math.sin(th), self.y + lx * math.sin(th) + ly * math.cos(th)

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        out = [("pop", self.t_in, 0.5, {})] if self.sfx else []
        if self.ring and self.sfx:
            out.append(("pencil", self.ring[1], 0.5, {"dur": 0.5}))
        return out

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        off = 16 + 60 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((60, 50, 40), 0.33 * a, blur=24 + 46 * lift))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint(PAPER, a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.16 * a, 1.0)
        lx = -W / 2 + self.pad
        ts = min(H * 0.09, kit.fit(res, self.title, W - 2 * self.pad, "cond", 0.08))
        draw_text(c, res, self.title, lx, -H / 2 + H * 0.04 + ts, ts, "cond", INK, a, 0.08, "left")
        ws = min(self.cs * 0.4, H * 0.05)
        for k, d in enumerate("SMTWTFS"):
            draw_text(c, res, d, lx + (k + 0.5) * self.cs, self.top - ws * 0.6, ws, "cond", PAPER_MUTE, a, 0.0, "center")
        c.drawLine(lx, self.top - ws * 0.25, W / 2 - self.pad, self.top - ws * 0.25, paint(PAPER_MUTE, 0.5 * a, stroke=5))
        qw, qh = self.cs * 0.88, self.rh * 0.84             # one box per day (wider than tall when six weeks must fit)
        q = min(qw, qh)
        sw = max(4, q * 0.045)
        for d in range(1, self.days + 1):
            cx, cy = self._local(d)
            c.drawRect(skia.Rect.MakeXYWH(cx - qw / 2, cy - qh / 2, qw, qh), paint(INK, 0.55 * a, stroke=sw))
            draw_text(c, res, str(d), cx, cy + q * 0.2, q * 0.56, "cond", INK, 0.9 * a, 0.0, "center")
        if self.ring:
            d, tr = self.ring
            u = ease_out_cubic(ramp(t, tr, 0.5))
            if u > 0:
                cx, cy = self._local(d)
                p = skia.Path(); rng = np.random.default_rng(d)
                a0 = rng.uniform(-2.4, -1.8); n = 70
                for i in range(n + 1):
                    th = a0 + 2 * math.pi * 1.12 * i / n
                    wob = 1 + 0.04 * math.sin(3 * th + 1.3) + 0.03 * (i / n)
                    (p.moveTo if i == 0 else p.lineTo)(cx + math.cos(th) * qw * 0.66 * wob, cy + math.sin(th) * qh * 0.72 * wob)
                rp = paint(RED, a, stroke=max(10, q * 0.09)); rp.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawPath(partial_path(p, u), rp)
        c.restore()


class Cover(Item):
    """A plain sheet of paper lying over something (a photo) until t_off, when it slides away along `vec` and fades:
    the reveal. Cover(x, y, w, h, t_in, t_off, vec=(-900, 700), dur=0.7, rot=0)  (x, y) = centre."""
    z = 11

    def __init__(self, x, y, w, h, t_in, t_off, vec=(-900, 700), dur=0.7, rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.t_off, self.vec, self.dur, self.rot = x, y, w, h, t_off, vec, dur, rot

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - r + min(0, self.vec[0]), self.y - r + min(0, self.vec[1]),
                                  self.x + r + max(0, self.vec[0]), self.y + r + max(0, self.vec[1]))

    def visible(self, t):
        return t >= self.t_in - 0.01 and t < self.t_off + self.dur + 0.05

    def cues(self):
        return [("slide", self.t_off, 0.6, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ramp(t, self.t_off, self.dur)
        v = u * u * (3 - 2 * u)
        a = self.fade(t) * ramp(t, self.t_in, 0.2) * (1 - ramp(t, self.t_off + self.dur * 0.45, self.dur * 0.55))
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x + self.vec[0] * v, self.y + self.vec[1] * v); c.rotate(self.rot - 6 * v)
        off = 18 + 50 * v
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((60, 50, 40), 0.33 * a, blur=26 + 40 * v))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint(PAPER, a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.18 * a, 1.0)
        c.drawLine(-W / 2, H * 0.12, W / 2, H * 0.02, paint(PAPER_MUTE, 0.18 * a, stroke=6))   # a soft fold
        c.restore()


from engine import Print, SAMPLING   # noqa: E402  (only CropPrint needs them)


class CropPrint(Print):
    """A photo lying on the sheet that shows only part of its image: crop = (l, t, r, b) as fractions of the prepared
    image (e.g. one person on a wide stage). Same arguments as Print (pin=False, paper=False) plus crop."""

    def __init__(self, key, x, y, w, crop=(0, 0, 1, 1), **k):
        k.setdefault("pin", False)
        super().__init__(key, x, y, w, **k)
        self.crop = crop

    def size_from(self, meta):
        m = meta[self.key]; l, t_, r, b = self.crop
        return self.w, self.w * (b - t_) * m["h"] / ((r - l) * m["w"])

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        w, h = self.size(res)
        bd = self.border * min(w, h)
        W, H = w + 2 * bd, h + 2 * bd
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 3.0 * lift); c.scale(s, s)
        off = 18 + 70 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((0, 0, 0), 0.5 * a, blur=22 + 50 * lift))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), a, 1.0)
        img = res.image(self.key)
        l, t_, r, b = self.crop
        src = skia.Rect.MakeLTRB(l * img.width(), t_ * img.height(), r * img.width(), b * img.height())
        ip = skia.Paint(AntiAlias=True); ip.setAlphaf(a)
        c.drawImageRect(img, src, skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), SAMPLING, ip)
        c.restore()


# ====================================================================== written for L021 stage 4 (chapter 6 and the finale)

class LoopArrow(Item):
    """An arc of a ring with an arrowhead at its end, drawn on (pen): one leg of a loop diagram.
    LoopArrow(x, y, r, a0, sweep, t_in, dur=0.5, width=16, head=70, rgb=INK)   a0 in degrees (0 = 3 o'clock, -90 = 12
    o'clock); a NEGATIVE sweep runs counter-clockwise on screen."""
    z = 24

    def __init__(self, x, y, r, a0, sweep, t_in, dur=0.5, width=16, head=70, rgb=INK, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.a0, self.sweep, self.dur, self.wd, self.head, self.rgb = x, y, r, a0, sweep, dur, width, head, rgb

    def bounds(self, res):
        R = self.r + self.head + 300
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def cues(self):
        return [("pencil", self.t_in, 0.4, {"dur": round(max(0.3, self.dur), 2)})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd)
        R = skia.Rect.MakeLTRB(self.x - self.r, self.y - self.r, self.x + self.r, self.y + self.r)
        c.drawArc(R, self.a0, self.sweep * u, False, p)
        if u < 0.12:
            return
        th = math.radians(self.a0 + self.sweep * u)
        ex, ey = self.x + self.r * math.cos(th), self.y + self.r * math.sin(th)
        d = -1.0 if self.sweep < 0 else 1.0                  # tangent direction of travel
        tx, ty = -math.sin(th) * d, math.cos(th) * d
        ang = math.atan2(ty, tx); h = self.head * clamp((u - 0.12) * 4)
        hp = skia.Path()
        hp.moveTo(ex + math.cos(ang) * h * 0.55, ey + math.sin(ang) * h * 0.55)
        hp.lineTo(ex + math.cos(ang + 2.5) * h, ey + math.sin(ang + 2.5) * h)
        hp.lineTo(ex + math.cos(ang - 2.5) * h, ey + math.sin(ang - 2.5) * h)
        hp.close()
        c.drawPath(hp, paint(self.rgb, a))


class ListSlip(Item):
    """A white slip with a hand list on it (an ILLUSTRATION: generic rows, no amounts, no brands): a title, then rows
    that write on one by one; a row can be struck through in red pencil on cue (it greys out).
    ListSlip(x, y, w, h, t_in, title="EACH MONTH", rows=[("RENT", t), ("GYM, NEVER USED", t, t_strike)], size=95, rot=0)
    (x, y) = centre. row_y(i) = baseline of row i in slip coordinates."""
    z = 14

    def __init__(self, x, y, w, h, t_in, title="", rows=(), size=95, rot=0.0, note="", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.title, self.rows, self.size, self.rot, self.note = x, y, w, h, title, list(rows), size, rot, note
        self.pad = w * 0.1
        self.lead = size * 1.55

    def row_y(self, i):
        return -self.h / 2 + self.h * 0.1 + self.size * 2.45 + i * self.lead

    def bottom(self):
        """Paper left under the last row's baseline, as a share of the slip height (keep >= 0.06)."""
        return (self.h / 2 - self.row_y(len(self.rows) - 1)) / self.h

    def bounds(self, res):
        r = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def cues(self):
        if not self.sfx:
            return []
        out = [("pop", self.t_in, 0.5, {})]
        ts = [r[1] for r in self.rows]
        if len(ts) > 1:
            out.append(("pencil", ts[0], 0.35, {"dur": round(max(0.3, ts[-1] - ts[0] + 0.3), 2)}))
        st = sorted(r[2] for r in self.rows if len(r) > 2 and r[2] is not None)
        if st:
            out.append(("pencil", st[0], 0.5, {"dur": round(max(0.3, st[-1] - st[0] + 0.3), 2)}))
        return out

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        off = 16 + 60 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((60, 50, 40), 0.33 * a, blur=24 + 46 * lift))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint(PAPER, a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.16 * a, 1.0)
        lx, wd = -W / 2 + self.pad, W - 2 * self.pad
        y0 = -H / 2 + H * 0.1 + self.size * 0.9
        if self.title:
            ts = min(self.size * 0.95, kit.fit(res, self.title, wd, "cond", 0.08))
            draw_text(c, res, self.title, lx, y0, ts, "cond", PAPER_MUTE, a, 0.08, "left")
            c.drawLine(lx, y0 + self.size * 0.35, W / 2 - self.pad, y0 + self.size * 0.35, paint(PAPER_MUTE, 0.6 * a, stroke=6))
        for i, r in enumerate(self.rows):
            txt, ti = r[0], r[1]
            tst = r[2] if len(r) > 2 else None
            u = ramp(t, ti, 0.3)
            if u <= 0:
                continue
            y = self.row_y(i)
            size = min(self.size, kit.fit(res, txt, wd, "cond", 0.04))
            grey = ramp(t, tst, 0.35) if tst is not None else 0.0
            rgb = tuple(int(INK[k] + (PAPER_MUTE[k] - INK[k]) * grey) for k in range(3))
            tw_ = text_width(res, txt, size, "cond", 0.04)
            c.save(); c.clipRect(skia.Rect.MakeLTRB(lx - 20, y - size * 1.3, lx + tw_ * ease_out_cubic(u) + 4, y + size * 0.5))
            draw_text(c, res, txt, lx, y, size, "cond", rgb, a, 0.04, "left")
            c.restore()
            if tst is not None:
                v = ease_out_cubic(ramp(t, tst, 0.3))
                if v > 0:
                    sp = paint(RED, 0.92 * a, stroke=max(10, size * 0.13))
                    ym = y - size * 0.33
                    c.drawLine(lx - 14, ym + 6, lx - 14 + (tw_ + 28) * v, ym - 6 * v, sp)
        if self.note:
            ns = min(self.size * 0.62, kit.fit(res, self.note, wd, "cond", 0.08))
            draw_text(c, res, self.note, lx, H / 2 - H * 0.05, ns, "cond", PAPER_MUTE, a, 0.08, "left")
        c.restore()


class PlainCards(Item):
    """Plain plastic cards drawn in ink (an ILLUSTRATION: no brand, no number), each with a small kind label (CARD,
    ACCOUNT, SUBSCRIPTION): they pop in on cue and can be struck out in red pencil on cue (the card greys out).
    PlainCards([dict(x, y, w=460, h=290, rot=0, t=..., label="CARD", strike=None)])"""
    z = 18

    def __init__(self, cards, t_out=None, z=None, sfx=True):
        cards = [dict(c_) for c_ in cards]
        super().__init__(min(c_["t"] for c_ in cards) - 0.05, t_out, z, sfx)
        self.cards = cards

    def bounds(self, res):
        xs = [c_["x"] for c_ in self.cards]; ys = [c_["y"] for c_ in self.cards]
        m = max(max(c_.get("w", 460), c_.get("h", 290)) for c_ in self.cards)
        return skia.Rect.MakeLTRB(min(xs) - m, min(ys) - m, max(xs) + m, max(ys) + m)

    def cues(self):
        if not self.sfx:
            return []
        ts = sorted(c_["t"] for c_ in self.cards)
        out = [("pop", ts[0], 0.45, {})]
        if len(ts) > 3:
            out.append(("ticks", ts[2], 0.3, {}))
        st = sorted(c_["strike"] for c_ in self.cards if c_.get("strike") is not None)
        if st:
            out.append(("snip", st[0], 0.55, {}))
        return out

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0:
            return
        for cd in self.cards:
            s, a, lift = drop_anim(t, cd["t"], 0.35)
            a *= a0
            if a <= 0:
                continue
            w, h = cd.get("w", 460), cd.get("h", 290)
            grey = ramp(t, cd["strike"] + 0.1, 0.35) if cd.get("strike") is not None else 0.0
            c.save(); c.translate(cd["x"], cd["y"]); c.rotate(cd.get("rot", 0.0) + 2.0 * lift); c.scale(s, s)
            r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
            rr = skia.RRect.MakeRectXY(r, h * 0.09, h * 0.09)
            c.drawRRect(skia.RRect.MakeRectXY(r.makeOffset(8, 12), h * 0.09, h * 0.09), paint((60, 50, 40), 0.25 * a, blur=14))
            ca = a * (1 - 0.55 * grey)
            c.drawRRect(rr, paint(PAPER, ca))
            sw = max(6.0, h * 0.03)
            c.drawRRect(rr, paint(INK, 0.85 * ca, stroke=sw))
            c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h * 0.30, w / 2, -h * 0.14), paint(INK, 0.7 * ca))      # a plain stripe
            c.drawRoundRect(skia.Rect.MakeLTRB(-w * 0.38, -h * 0.04, -w * 0.20, h * 0.14), 10, 10, paint(INK, 0.55 * ca, stroke=sw * 0.8))
            lab = cd.get("label", "")
            if lab:
                size = min(h * 0.2, kit.fit(res, lab, w * 0.84, "cond", 0.06))
                draw_text(c, res, lab, w * 0.42, h * 0.38, size, "cond", INK, ca, 0.06, "right")
            if cd.get("strike") is not None:
                v = ease_out_cubic(ramp(t, cd["strike"], 0.22))
                if v > 0:
                    sp = paint(RED, 0.95 * a, stroke=max(14, h * 0.07))
                    c.drawLine(-w * 0.55, h * 0.42, -w * 0.55 + w * 1.1 * v, h * 0.42 - h * 0.84 * v, sp)
            c.restore()


class Grow(Item):
    """Scales another item about an anchor (ax, ay): drawn at s0 until t0, grows to s1 over dur, then stays; optional
    pulses (t, amp, dur) add a brief swell (a figure 'read' in turn). Replace the child in film.items with the Grow.
    Grow(child, ax, ay, s0=1.0, s1=1.25, t0=.., dur=0.8, pulses=())"""

    def __init__(self, child, ax, ay, s0=1.0, s1=1.25, t0=0.0, dur=0.8, pulses=()):
        super().__init__(child.t_in, child.t_out, child.z, child.sfx)
        self.child, self.ax, self.ay, self.s0, self.s1, self.t0, self.dur, self.pulses = child, ax, ay, s0, s1, t0, dur, list(pulses)

    def scale(self, t):
        s = self.s0 + (self.s1 - self.s0) * ease_in_out(ramp(t, self.t0, self.dur))
        for tp, amp, d in self.pulses:
            if tp <= t < tp + d:
                s *= 1 + amp * math.sin(math.pi * (t - tp) / d)
        return s

    def visible(self, t):
        return self.child.visible(t)

    def bounds(self, res):
        bb = self.child.bounds(res)
        if bb is None:
            return None
        k = max(self.s0, self.s1) * 1.15
        return skia.Rect.MakeLTRB(self.ax + (bb.left() - self.ax) * k, self.ay + (bb.top() - self.ay) * k,
                                  self.ax + (bb.right() - self.ax) * k, self.ay + (bb.bottom() - self.ay) * k)

    def cues(self):
        return self.child.cues() if self.sfx else []

    def shakes(self):
        return self.child.shakes()

    def draw(self, c, res, t):
        s = self.scale(t)
        c.save(); c.translate(self.ax, self.ay); c.scale(s, s); c.translate(-self.ax, -self.ay)
        self.child.draw(c, res, t); c.restore()


class Dot(Item):
    """A small filled ink dot that pops in (a node of a loop diagram). Dot(x, y, r, t_in, rgb=INK)"""
    z = 25

    def __init__(self, x, y, r, t_in, rgb=INK, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.r, self.rgb = x, y, r, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.r - 60, self.y - self.r - 60, self.x + self.r + 60, self.y + self.r + 60)

    def draw(self, c, res, t):
        u = ease_out_back(ramp(t, self.t_in, 0.25), 1.6)
        a = self.fade(t) * ramp(t, self.t_in, 0.1)
        if u > 0 and a > 0:
            c.drawCircle(self.x, self.y, self.r * u, paint(self.rgb, a))
