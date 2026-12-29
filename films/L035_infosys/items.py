"""L035_infosys: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE FOLD-OUT. The story of how Infosys was built is printed and paper-engineered on ONE long CONCERTINA of
heavy cream cotton card, lying unfolded on a graphite-blue wool FELT under a warm lamp, seen from straight above. The
strip runs in six long ROWS (one per chapter; rows go DOWN; odd rows run left -> right, even rows right -> left) and turns
down at the row ends with diagonal folds. Along each row the card is creased into PANELS (a mountain / valley crease
every 5400 px, so each panel catches the lamp a little differently); each STATION is one panel (content box 3600 x
1600, a hairline printed frame, its code printed small at the top left). At the row ends: the J panel (a printed title
page: the chapter's numeral, title and sub; the numeral re-inked CORAL as the chapter starts: NumeralLit) and the U
panel (a blank printed frame on which the chapter's payoff is printed as the chapter ends: PaintMark). The stations are
built from PAPER OBJECTS THAT MOVE AND CHANGE (a paper stopwatch dial with a split-pin hand, a true-scale dot field, a
cut-paper telephone, lift-the-flaps, paper-doll figures, a perforated strip that tears): cards only for labels and
sources. THE CHAIN (the courier): seven paper-doll figures cut from one strip, holding hands (the founding team: seven
identical figures, never portraits), that travels from panel to panel along the strip and round the folds; the leading
figure carries a small coral tag (the year). Paper offcuts, pencils and a bone folder lie on the felt between the rows
(decoration only). ONE accent: CORAL (a gulmohar flame red): ACCENT fills / rings / marks, ACCENT_DEEP as type on the
card, ACCENT_LT on the felt. Ink-dark type on the card; cream on the felt. The unit: ONE DOT = ONE PERSON (DotField):
people compared side by side share one dot size and pitch; the unit is said on every station that counts with dots.

Fonts (fonts/<role>.ttf, all OFL, see fonts/LICENSES.txt; all have ₹): cond = IBM Plex Sans Condensed SemiBold (labels,
notes), fig = Eczar Bold (hero figures, titles), sten = Eczar ExtraBold (numerals, printed payoffs), serif / serifb =
Gelasio Regular / SemiBold (printed pages), mono = IBM Plex Mono Medium (recreations, codes), hand = Caveat SemiBold
(pencil notes). cond, serif and mono have an arrow glyph (→); fig / sten / hand do not: use Arrow for drawn arrows.

Written for L035 (stage 1):
    felt_tex / paper_tex / dot_tile   tileable textures (numpy, deterministic, built once a process; tiled with
                  drawImageRect, no shaders)
    FoldBoard     the whole world: the felt, the lamp, the concertina strip with its creases, panel shading, folds, the
                  J / U panels, station codes, the props, the legend card. Far away one cached image. base(c, res, rect, t)
                  redraws the plain board.
    draw_figure / figure_path   one paper-doll figure (cream card, ink edge, shadow) at any (x, y, scale)
    Chain         THE CHAIN travelling: n paper-doll figures holding hands, moving between keys (t, x, y[, s]); tags =
                  [(t, text)] put a coral tag in the leader's hand (the year)
    Dolls         a row of n large paper-doll figures standing on a panel (lit one by one: lit=[t, ...])
    NameTag       a small paper tag on a thread (a name), laid out pale and lit on its word
    Volvelle      a paper stopwatch dial (one second round the face, ticks, labels), a coral wedge, a split-pin hand that
                  turns once a second
    WatchCounter  a printed counter that steps in whole units (a function of t: never an in-between value)
    DotField      THE UNIT at TRUE SCALE: cols x rows dots (one dot = one person), the last row cut short, the first k dots
                  coral; printed in by rows (tiled from one dot tile: fast at any zoom); .dot_xy(i)
    Callout       a magnifier callout: a small ring on the field, a big paper disc showing those dots enlarged
    Flap          a lift-the-flap card: a hinged flap over a window; front text; under text revealed at open_t
    PerfStrip     a perforated strip of n squares (one square = a stated sum); squares k0..k1-1 torn off as one piece at
                  tear_t and moved by (dx, dy)
    RotaryPhone   a cut-paper rotary telephone seen from above (silent): base, handset, dial with finger holes, coiled cord
    MonthPull     a pull-out paper strip of 12 month tabs slid out from under an object at t (a year)
    QuoteMark     a big printed coral quotation mark (the quote is spoken, not typed)
Copied from L034 / L033 (recoloured): draw_text, type_out, BoardBand, Veil, Flash, PaintMark (printed payoff), NumeralLit,
    SpeechPage / DocPage (RECREATION pages), Pins, LitTxt, Rule, Arrow, Bracket, Ring, Loop, Ping, Check, Strike,
    wrap_words, Plate (a printed card laid out pale and lit: a coral edge).
Added in stage 2 (chapters II-III, at the end of this file):
    Chain(counts=, away=)  the chain can split: away = [(t_go, t_back, [i ...], [(x, y, s) ...], dur)] (figures walk off
                  to their own points and back; 2B), counts = [(t, n)] (it shows n figures from t: for growing later)
    FoldMap       a strip map folded in panels that unfolds, then a coral route drawn from place to place (2A)
    IdTag         a paper staff tag with an eyelet and string; a numeral PUNCHED through it as holes; a name lit (2A)
    Scooter       a GENERIC cut-paper scooter (side view) that rolls a short way, wheels turning, with a hire tag (2A)
    TabStrip      a pull-out strip of n month tabs (fractional n allowed) on a common scale; lit_seq lights tabs (2C, 2D)
    Crate         a cut-paper import crate with stencils (a computer) (2C)
    Banknote      a generic paper currency note (no real design) (2C)
    PhrasePage    SpeechPage that highlights a PHRASE inside a line: hi = [(line, phrase, t)] (2D, 3A, 3C)
    InkStamp      a rubber-stamp mark slammed down (from L034, coral) (2E, 3D)
    SlideFlap     1D's Flap that moves along keys [(t, dx, dy)]; skeys [(t, sx)] fold it in x (2E: folded in the envelope)
    OfferEnvelope a sealed envelope (back / front parts; a coral wax seal that splits; the flap opens) (2E)
    TearCalendar  a tear-off desk calendar whose top page flips away (1990 -> 1991) (2F)
    Lifebuoy      a paper lifebuoy dropped onto the panel (a picture for his word) (3A)
    AppForm       a GENERIC application form (a recreation: an example) with hand-filled boxes (3B)
    BlockStack    paper blocks stacked on one scale, cut into dashed bands of a unit (₹10) (3B)
    PaperDisc     a paper disc with a wedge lifted out (3C: 13%)
    ShareBundle   a bundle of 100 generic share certificates; a coral string tied round it (3D)
    LandPlot      a plot cut out of the card: dashed cut, a lift, pegs, a coral surveyor's string (3E)
    ReceiptPad    a receipt pad whose top slip (ADVANCE) tears off and slides away (2B)
    FlipCard      a printed card lying face down that turns over to show its rows, each lit on its word (3C)
Added in stage 3 (chapters IV-V, at the end of this file):
    SlotCard      a destination card with pale dashed slots where pieces will land; a coral edge lit (4A)
    ProjectCard   a project card cut into parts by a coral scissors line; the parts come apart and slide to their targets (4A)
    PunchCard     a GENERIC punched card; holes punched one by one (4D: an old computer system)
    PaperBars     paper bars on ONE scale growing from a base line at their times; an optional printed dashed rule (4C, 5F)
    ShareStrip    a paper strip = 100%, a coral slip of `frac` set down on it (4E: Y2K's share of each year's revenue)
    SliceDisc     a paper disc cut into slices along dashed lines that move apart (4F: who owned it?)
    OptionCert    a GENERIC option certificate with a price box and vesting tabs that tear away one by one (5A)
    Ledger        an account ledger that opens on its spine; index tabs (Q1-Q4) slide out (5B)
    Ticket        a paper ticket with a stub punched through; rows lit (5C)
    RangeScale    a vertical price ruler, a coral dashed mark (the offer price) and a range slip set down beside it (5C)
    TileGrid      cols x rows paper squares; the first `lit` turn coral in a sweep (5E: 99 of 100)
    PrintPage     PhrasePage whose lines wait as grey rows and print in at their times (5D: the letter)
    DotField(coral_idx=)  explicit coral dots scattered among the field (5D: ≈ 270 among ≈ 5,390)
Added in stage 4 (chapter VI and the finale, at the end of this file):
    RankFlags     a string of paper pennants carrying only their numbers; the last one turns coral (6A: the 4th company)
    GrowthSlider  a printed scale with a slot: an earlier value's printed mark and a paper slider pulled along the slot to
                  a range (6B: FY2025-26 3.1% vs the FY2026-27 forecast 1%-2%)
    AreaSquares   two paper squares on one scale (area = value): the small coral one dropped on the big one's corner (6B)
    Stairs        a paper staircase in elevation, one step per event (x2 = one unit up), built step by step (6C)
    LessonCard    a lesson card pulled out from under a flap to its place, then lit (numbered roundel) (6D)
    CardField     survivorship as a picture: small cards turning face down, all but one (6E)
    PaperGlobe    a cut-paper globe (meridians, no map): an illustration (6E: the internet boom)
    PastCard      a card printed with a thumbnail of the fold-out (6F: what is already printed)
    Halo          the finale's soft coral glow round a world rect (L033 / L034's)
All in world px, all with t_in / t_out and bounds(). Later stages: add new reusable items HERE (with a line in this
docstring), not in a chapter module.
"""
import math
import pathlib

import numpy as np
import skia
from engine import (SAMPLING, Item, clamp, color, ease_in_out, ease_out_back, ease_out_cubic, paint,
                    partial_path, ramp)
from engine import draw_text as _engine_draw_text

import kit

_TEXT_K = [1.0]


def draw_text(c, res, text, x, y, size, font="cond", rgb=(40, 36, 40), a=1.0, *args, **kw):
    """engine.draw_text, times the current type factor (1.0 unless an item's type is fading: type_out)"""
    k = _TEXT_K[0]
    if k <= 0.001 or res is None:
        return
    return _engine_draw_text(c, res, text, x, y, size, font, rgb, a * k, *args, **kw)


def type_out(item, t0, dur=0.4):
    """Fade an item's OWN TYPE from t0 over dur while its drawing stays. Sets item.type_out = t0 + dur."""
    orig = item.draw

    def draw(c, res, t, _o=orig):
        _TEXT_K[0] = 1.0 - ramp(t, t0, dur)
        try:
            _o(c, res, t)
        finally:
            _TEXT_K[0] = 1.0
    item.draw = draw
    item.type_out = t0 + dur
    return item


HERE = pathlib.Path(__file__).resolve().parent

# ====================================================================== palette (cream card on graphite felt, a warm lamp)
FELT = (54, 60, 70)               # the table: graphite-blue wool felt
FELT_DK = (30, 34, 40)
BG = (18, 20, 24)                 # beyond the felt
PAPER = (243, 236, 221)           # the concertina card, cards, tags (warm cream cotton card)
PAPER_SH = (220, 210, 190)        # the card in its own shade
INK = (34, 36, 44)                # type on the card (ink)
MUTE = (106, 100, 92)             # notes, sources on the card
DIMTXT = (198, 190, 174)          # LitTxt's unlit colour on the card (faint, laid out)
GHOST = (212, 204, 188)           # unlit things on the card (pale dots, skeleton lines)
ACCENT = (226, 86, 58)            # THE accent: CORAL (a gulmohar flame red)
ACCENT_DEEP = (172, 46, 26)       # coral as TYPE on the card
ACCENT_LT = (255, 158, 132)       # coral on the felt
HILITE = (255, 214, 196)          # a pale coral marker band on paper (dark type on top)
CREAM = (238, 232, 218)           # type on the felt
WARM = (255, 226, 180)            # the lamp

# ====================================================================== geometry (world px; a 16:9 frame at zoom z = 3840/z x 2160/z)
NROW, NCOL = 6, 6                  # six rows (chapters), six stations (panels) per row
RY = 4200.0                        # row pitch (rows go DOWN)
CX = 5400.0                        # station pitch along a row = one concertina panel
STRIP_H = 2100.0                   # the concertina card's height (a row: y - 1050 .. y + 1050)
SW_W, SW_H = 3600.0, 1600.0        # a station's content box (centred on its panel)
TICKET_W, TICKET_H = 3600.0, 1500.0   # the J / U panels' printed frames
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the J / U panel columns: -5400 (left) and 32,400 (right)
X_END_L, X_END_R = X_LEFT - CX / 2, X_RIGHT + CX / 2      # the strip's row ends: -8100 and 35,100
FOLD_DX = CX / 2 + STRIP_H / 2     # the folds' centre lines lie this far beyond the board columns (2700 + 1050)
EXTENT = (-12500.0, -3300.0, 39300.0, (NROW - 1) * RY + 3300.0)   # the world (felt) rect
_TEX = {}


def row_y(ch):
    return (ch - 1) * RY


def fold_xy(ch):
    """centre x of the fold between row ch and row ch + 1"""
    return (X_RIGHT + FOLD_DX) if ch % 2 == 1 else (X_LEFT - FOLD_DX)

# ====================================================================== helpers (from L034)

def _rgba_img(arr):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()


def _periodic_noise(n, sigma, seed, m=None):
    m = m or n
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((m, n)))
    kx, ky = np.meshgrid(np.fft.fftfreq(n), np.fft.fftfreq(m))
    f *= np.exp(-(kx ** 2 + ky ** 2) * (2 * math.pi * sigma) ** 2 / 2)
    out = np.real(np.fft.ifft2(f))
    return (out - out.mean()) / (out.std() + 1e-9)


def _aniso_noise(n, sx, sy, seed, m=None):
    m = m or n
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((m, n)))
    kx, ky = np.meshgrid(np.fft.fftfreq(n), np.fft.fftfreq(m))
    f *= np.exp(-((kx * 2 * math.pi * sx) ** 2 + (ky * 2 * math.pi * sy) ** 2) / 2)
    out = np.real(np.fft.ifft2(f))
    return (out - out.mean()) / (out.std() + 1e-9)


def _tile(c, img, rect, tile, p, off=(0.0, 0.0), tile_h=None):
    """Tile an image over a world rect with drawImageRect (no shader: fast at every zoom; mipmapped; clipped)."""
    nw, nh = img.width(), img.height()
    th = tile_h or tile * nh / nw
    src = skia.Rect.MakeLTRB(0, 0, nw, nh)
    ox, oy = off
    x0 = math.floor((rect.left() - ox) / tile) * tile + ox
    y0 = math.floor((rect.top() - oy) / th) * th + oy
    c.save(); c.clipRect(rect, skia.ClipOp.kIntersect, True)
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, src, skia.Rect.MakeXYWH(x, y, tile + 0.6, th + 0.6), SAMPLING, p,
                            skia.Canvas.kStrict_SrcRectConstraint)
            x += tile
        y += th
    c.restore()


def _hash(i):
    return (math.sin(i * 12.9898 + 78.233) * 43758.5453) % 1.0


def _mix(a, b, u):
    return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))


def _shade(rgb, k):
    return tuple(int(clamp(v * k, 0, 255)) for v in rgb)


def _rect_hit(a, b):
    return a.left() < b.right() and b.left() < a.right() and a.top() < b.bottom() and b.top() < a.bottom()


def color_t(rgb, a):
    return (rgb[0], rgb[1], rgb[2], a)


def _vgrad(x0, y0, x1, y1, stops, pos=None, a=1.0):
    cols = []
    for s in stops:
        cols.append(color(s[:3], s[3] * a) if len(s) == 4 else color(s, a))
    g = skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], cols, pos)
    p = skia.Paint(AntiAlias=True); p.setShader(g)
    return p


def _img(arr):
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    h, w = arr.shape[:2]
    return _rgba_img(np.dstack([arr, np.full((h, w), 255, np.uint8)]))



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

# ===================================================================== generic items (from L034 / L033, recoloured)

class BoardBand(Item):
    """The caption mask: the plain board over everything below `top` (a fraction of the frame height), soft edge.
    BoardBand(film, board, top=0.80, soft=0.03)"""
    z = 95

    def __init__(self, film, board, top=0.80, soft=0.03, t_in=-1.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.board, self.top, self.soft = board, top, soft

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
        inv = skia.Matrix()
        if m.invert(inv):
            pts = [inv.mapXY(x_, y_) for x_, y_ in ((0, y0), (W, y0), (0, H), (W, H))]
            xs_, ys_ = [p_.x() for p_ in pts], [p_.y() for p_ in pts]
            r_ = skia.Rect.MakeLTRB(min(xs_) - 40, min(ys_) - 40, max(xs_) + 40, max(ys_) + 40)
        else:
            r_ = res.view
        self.board.base(c, res, r_, t)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 255)])
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class Veil(Item):
    """Lets an old cluster sink back into the floor: the plain board drawn over a world rect at `strength`; t_out lifts
    it again.  Veil(board, x0, y0, x1, y1, t_in, t_out=None, strength=0.8, dur=0.5)"""
    z = 90

    def __init__(self, board, x0, y0, x1, y1, t_in, t_out=None, strength=0.8, dur=0.5, z=None):
        super().__init__(t_in, t_out, z, False)
        self.board, self.strength, self.dur = board, strength, dur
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
        c.clipRect(r)
        self.board.base(c, res, r, None, shadow=False)
        c.restore()


# ====================================================================== the turn's tickets

class Flash(Item):
    """A ticket is struck: a soft flash over it, a accent ring that grows and fades, a small shake (sound "stamp").
    Flash(x, y, w, h, t_in, flash=0.30)"""
    z = 74

    def __init__(self, x, y, w, h, t_in, t_out=None, sfx=True, shake=True, flash=0.30):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.w, self.h, self.shake, self.flash = x, y, w, h, shake, flash

    def visible(self, t):
        return self.t_in - 0.01 <= t < self.t_in + 0.8

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("stamp", self.t_in, 0.55, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.03, 4, 0.2)] if self.shake else []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.6)
        if u <= 0 or u >= 1:
            return
        fl = (1 - u) ** 2
        r = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        p = paint((255, 246, 236), self.flash * fl); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawRect(r, p)
        s = 1 + 0.12 * ease_out_cubic(u)
        rr = skia.Rect.MakeXYWH(self.x - self.w * s / 2, self.y - self.h * s / 2, self.w * s, self.h * s)
        c.drawRect(rr, paint(ACCENT, 0.7 * fl, stroke=22))


class PaintMark(Item):
    """The chapter's payoff PRINTED onto its U panel at t_in (the ink goes on left -> right, line by line): a small
    kicker, the line, and the accent line in the accent. PaintMark(x, y, t_in, kicker, line, accent)"""
    z = 64

    def __init__(self, x, y, t_in, kicker="", line="", accent="", t_out=None, sfx=True, dur=0.55):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.kicker, self.line, self.accent, self.dur = x, y, kicker, line, accent, dur
        self.w = TICKET_W - 640

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - TICKET_W, self.y - TICKET_H, TICKET_W * 2, TICKET_H * 2)

    def cues(self):
        return [("stamp", self.t_in, 0.5, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.02, 3, 0.18)]

    def _sizes(self, res):
        return (130, min(180, kit.fit(res, self.line, self.w, "cond", 0.02)),
                min(200, kit.fit(res, self.accent, self.w, "sten", 0.03)))

    def _cx(self):
        return self.x + 120

    def texts_for_check(self, res):
        s0, s1, s2 = self._sizes(res)
        return [(self.kicker, s0, "cond", (self._cx(), self.y - 330)), (self.line, s1, "cond", (self._cx(), self.y + 40)),
                (self.accent, s2, "sten", (self._cx(), self.y + 380))]

    def draw(self, c, res, t):
        f = self.fade(t)
        if f <= 0 or t < self.t_in:
            return
        s0, s1, s2 = self._sizes(res)
        cx = self._cx()
        rows = [(self.kicker, s0, "cond", MUTE, self.y - 330, 0.12, 0.0),
                (self.line, s1, "cond", INK, self.y + 40, 0.02, 0.12),
                (self.accent, s2, "sten", ACCENT_DEEP, self.y + 380, 0.03, 0.30)]
        for (txt, sz, font, rgb, yb, tr, dly) in rows:
            u = ease_in_out(ramp(t, self.t_in + dly, self.dur))
            if u <= 0 or not txt:
                continue
            w = kit.text_width(res, txt, sz, font, tr)
            x0 = cx - w / 2
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - 40, yb - sz * 1.2, x0 - 40 + (w + 80) * u, yb + sz * 0.4))
            draw_text(c, res, txt, cx, yb, sz, font, rgb, f, tr, "center")
            c.restore()


class NumeralLit(Item):
    """A J panel's numeral is re-inked CORAL as the next chapter starts (a small flash, a ring).
    NumeralLit(x, y, t_in, numeral) (x, y = the ticket's centre)."""
    z = 64

    def __init__(self, x, y, t_in, numeral, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.numeral = x, y, numeral

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - TICKET_W, self.y - TICKET_H, TICKET_W * 2, TICKET_H * 2)

    def cues(self):
        return [("pop", self.t_in, 0.45, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.15)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - TICKET_W / 2, self.y - TICKET_H / 2, TICKET_W, TICKET_H)
        draw_text(c, res, self.numeral, R.left() + 300, self.y + 230, 600, "sten", ACCENT_DEEP, a, 0.0, "left")
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            c.drawRect(R.makeOutset(60 + 160 * (1 - fl), 60 + 160 * (1 - fl)), paint(ACCENT_LT, 0.55 * fl, stroke=22))


# ====================================================================== documents

class SpeechPage(Item):
    """A printed speech page (a RECREATION quoting only published words): off-white paper, a small header (the
    occasion and date), grey rows standing in for the rest of the page (never filler words), the real sentences set in
    `lines` (wrapped by the caller) starting at row `at`, each line highlighted in pale pink at its own time
    (hi = [(line_index, t), ...], swept left -> right). (x, y) = centre; w x h; rot (degrees). footer = RECREATION + source.
    SpeechPage(x, y, w, h, t_in, lines, size=80, header='', footer='', hi=(), at=2, rows=9, rot=0)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, lines, size=80, header="", footer="", hi=(), at=2, rows=9, rot=0.0,
                 lead=1.62, hsize=66, t_out=None, z=None, sfx=True, hi_dur=0.4, font="serif"):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.size = x, y, w, h, list(lines), size
        self.header, self.footer, self.hi, self.at, self.rows, self.rot = header, footer, list(hi), at, rows, rot
        self.lead, self.hs, self.hi_dur, self.font = lead, hsize, hi_dur, font

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - m, self.y - m, 2 * m, 2 * m)

    def cues(self):
        return [("pencil", t, 0.3, {}) for (_, t) in self.hi] if self.sfx else []

    def _L(self):
        return -self.w / 2 + self.w * 0.09

    def row_y(self, i):
        top = -self.h / 2 + (self.hs * 3.6 if self.header else self.size * 1.6)
        return top + i * self.lead * self.size

    def line_xy(self, i):
        """world point of the start (baseline) of set line i (for marks)"""
        lx, ly = self._L(), self.row_y(self.at + i)
        r = math.radians(self.rot)
        return (self.x + lx * math.cos(r) - ly * math.sin(r), self.y + lx * math.sin(r) + ly * math.cos(r))

    def texts_for_check(self, res):
        out = []
        L = self._L()
        if self.header:
            w = kit.text_width(res, self.header, self.hs, "cond", 0.06)
            out.append((self.header, self.hs, "cond", (self.x + L + w / 2, self.y - self.h / 2 + self.hs * 1.9)))
        for i, s in enumerate(self.lines):
            if s is None:                                   # (stage 3) a grey row inside the set block
                continue
            w = kit.text_width(res, s, self.size, self.font, 0.0)
            out.append((s, self.size, self.font, (self.x + L + w / 2, self.y + self.row_y(self.at + i))))
        if self.footer:
            w = kit.text_width(res, self.footer, self.hs, "cond", 0.05)
            out.append((self.footer, self.hs, "cond", (self.x + L + w / 2, self.y + self.h / 2 - self.hs * 0.9)))
        return out

    def _paper(self, c, R, a):
        """the sheet itself (a subclass may draw another paper: Clipping)"""
        c.drawRect(R.makeOffset(22, 34), paint((0, 0, 0), 0.35 * a, blur=26))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((150, 140, 120), 0.5 * a, stroke=4))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        self._paper(c, R, a)
        L = self._L()
        Rr = self.w / 2 - self.w * 0.09
        if self.header:
            draw_text(c, res, self.header, L, -self.h / 2 + self.hs * 1.9, self.hs, "cond", MUTE, a, 0.06, "left")
            c.drawLine(L, -self.h / 2 + self.hs * 2.5, Rr, -self.h / 2 + self.hs * 2.5, paint(MUTE, 0.4 * a, stroke=4))
        his = {}
        for (i, th) in self.hi:
            his.setdefault(i, th)
        typed = set(range(self.at, self.at + len(self.lines)))
        for r in range(self.rows):
            yb = self.row_y(r)
            if yb > self.h / 2 - self.hs * 2.2:
                break
            if r in typed and self.lines[r - self.at] is not None:
                i = r - self.at
                s = self.lines[i]
                if i in his:
                    u = ease_in_out(ramp(t, his[i], self.hi_dur))
                    if u > 0:
                        wl = kit.text_width(res, s.rstrip(), self.size, self.font, 0.0)
                        c.drawRect(skia.Rect.MakeLTRB(L - 12, yb - self.size * 0.86, L - 12 + (wl + 24) * u, yb + self.size * 0.26),
                                   paint(HILITE, 0.95 * a))
                draw_text(c, res, s, L, yb, self.size, self.font, INK, a, 0.0, "left")
            else:
                ln = (Rr - L) * (0.55 + 0.4 * _hash(r * 7.3 + self.w))
                c.drawRoundRect(skia.Rect.MakeLTRB(L, yb - self.size * 0.46, L + ln, yb - self.size * 0.14), 8, 8,
                                paint((192, 184, 170), 0.85 * a))
        if self.footer:
            draw_text(c, res, self.footer, L, self.h / 2 - self.hs * 0.9, self.hs, "cond", MUTE, a, 0.05, "left")
        c.restore()


class Pins(Item):
    """Two brass tacks holding a print or a page to the deck, at its top edge x ± w * 0.40. Pins(x, y_top, w, t_in)"""
    z = 34

    def __init__(self, x, y_top, w, t_in, t_out=None, z=None, rot=0.0, rgb=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.rot = x, y_top, w, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - 300, self.w * 2, 600)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        for dx in (-self.w * 0.40, self.w * 0.40):
            c.drawCircle(dx + 10, 40, 34, paint((0, 0, 0), 0.4 * a, blur=10))
            c.drawCircle(dx, 30, 30, _vgrad(dx - 30, 0, dx + 30, 60, [(250, 226, 150), (198, 156, 70), (120, 86, 30)], None, a))
            c.drawCircle(dx - 9, 21, 9, paint((255, 250, 220), 0.6 * a))
        c.restore()


class LitTxt(kit.Txt):
    """kit Txt drawn in `dim_rgb` from t_in (an unlit label: a position laid out on arrival, never half-empty) until
    lit_t, then lit to rgb over 0.3 s. LitTxt(text, x, y, size, t_in, lit_t, rgb=INK, dim_rgb=DIMTXT, **Txt_kwargs)"""

    def __init__(self, text, x, y, size, t_in, lit_t, rgb=INK, dim_rgb=DIMTXT, **k):
        super().__init__(text, x, y, size, t_in, rgb=rgb, **k)
        self.lit_t, self.lit_rgb, self.dim_rgb = lit_t, rgb, dim_rgb

    def draw(self, c, res, t):
        v = ramp(t, self.lit_t, 0.3)
        self.rgb = tuple(int(self.dim_rgb[i] + (self.lit_rgb[i] - self.dim_rgb[i]) * v) for i in range(3))
        super().draw(c, res, t)


def _chalky(p, chalk):
    if chalk:
        p.setPathEffect(skia.DiscretePathEffect.Make(16, 2.6, 11))
    return p


class Rule(Item):
    """A straight line that draws on from a to b. Rule((x0, y0), (x1, y1), t_in, dur=0.5, width=12, rgb=INK, dash=None)"""
    z = 60

    def __init__(self, a, b, t_in, dur=0.5, width=12, rgb=None, dash=None, t_out=None, z=None, sfx=False, chalk=False):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.dur, self.wd, self.dash, self.chalk = a, b, dur, width, dash, chalk
        self.rgb = rgb if rgb is not None else INK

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
        else:
            _chalky(p, self.chalk)
        c.drawLine(x0, y0, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, p)


class Arrow(Rule):
    """A Rule with an arrowhead at b (Teko has no arrow glyph).  Arrow((x0, y0), (x1, y1), t_in, dur=0.5, width=14, head=70)"""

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


class Bracket(Item):
    """A bracket drawn on: a line from x0 to x1 at y with end ticks `tick` long (positive = down)."""
    z = 55

    def __init__(self, x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=ACCENT, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.tick, self.dur, self.wd, self.rgb = x0, x1, y, tick, dur, width, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.x0, self.x1) - 200, self.y - abs(self.tick) - 200, max(self.x0, self.x1) + 200,
                                  self.y + abs(self.tick) + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap)
        xe = self.x0 + (self.x1 - self.x0) * u
        c.drawLine(self.x0, self.y + self.tick, self.x0, self.y, p)
        c.drawLine(self.x0, self.y, xe, self.y, p)
        if u > 0.98:
            c.drawLine(self.x1, self.y, self.x1, self.y + self.tick, p)


class Ring(Item):
    """A chalk ring (stroke) drawn on clockwise from 12 o'clock over dur. Ring(x, y, r, t_in, width=10, rgb=ACCENT)"""
    z = 20

    def __init__(self, x, y, r, t_in, width=10, rgb=ACCENT, dur=0.01, dash=None, ry=None, t_out=None, z=None, sfx=False,
                 chalk=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.wd, self.rgb, self.dur, self.dash, self.chalk = x, y, r, width, rgb, dur, dash, chalk
        self.ry = ry or r

    def bounds(self, res):
        R = max(self.r, self.ry) + self.wd + 100
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t) * min(1.0, ramp(t, self.t_in, 0.15) * 1.5)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        else:
            _chalky(p, self.chalk)
        R = skia.Rect.MakeLTRB(self.x - self.r, self.y - self.ry, self.x + self.r, self.y + self.ry)
        path = skia.Path(); path.addArc(R, -90, 359.9 * u)
        c.drawPath(path, p)


class Loop(Item):
    """A rounded rectangle drawn on clockwise from the top-left over dur. Loop(x0, y0, x1, y1, t_in, radii, width, rgb, dur)"""
    z = 20

    def __init__(self, x0, y0, x1, y1, t_in, radii=(60, 60, 60, 60), width=14, rgb=ACCENT, dur=0.5, dash=None,
                 t_out=None, z=None, sfx=False, chalk=True):
        super().__init__(t_in, t_out, z, sfx)
        self.r = (x0, y0, x1, y1)
        self.radii, self.wd, self.rgb, self.dur, self.dash, self.chalk = radii, width, rgb, dur, dash, chalk

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(x0 - 100, y0 - 100, x1 + 100, y1 + 100)

    def path(self):
        x0, y0, x1, y1 = self.r
        tl, tr, br, bl = self.radii
        p = skia.Path()
        p.moveTo(x0 + tl, y0)
        p.lineTo(x1 - tr, y0); p.arcTo(skia.Rect.MakeLTRB(x1 - 2 * tr, y0, x1, y0 + 2 * tr), -90, 90, False)
        p.lineTo(x1, y1 - br); p.arcTo(skia.Rect.MakeLTRB(x1 - 2 * br, y1 - 2 * br, x1, y1), 0, 90, False)
        p.lineTo(x0 + bl, y1); p.arcTo(skia.Rect.MakeLTRB(x0, y1 - 2 * bl, x0 + 2 * bl, y1), 90, 90, False)
        p.lineTo(x0, y0 + tl); p.arcTo(skia.Rect.MakeLTRB(x0, y0, x0 + 2 * tl, y0 + 2 * tl), 180, 90, False)
        return p

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t) * min(1.0, ramp(t, self.t_in, 0.15) * 1.5)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        else:
            _chalky(p, self.chalk)
        c.drawPath(partial_path(self.path(), u), p)


class Ping(Item):
    """A pink pulse from a point (something lands): two expanding rings. Ping(x, y, t_in, r=260, rings=2)"""
    z = 48

    def __init__(self, x, y, t_in, r=260, rings=2, t_out=None, z=None, sfx=True, rgb=ACCENT):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.rings, self.rgb = x, y, r, rings, rgb

    def visible(self, t):
        return self.t_in - 0.01 <= t < self.t_in + 1.4

    def bounds(self, res):
        R = self.r * 3
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("pop", self.t_in, 0.45, {})] if (self.sfx and self.t_in > 0.05) else []

    def draw(self, c, res, t):
        for k in range(self.rings):
            u = ramp(t, self.t_in + 0.16 * k, 0.9)
            if 0 < u < 1:
                rr = self.r * (0.4 + 2.0 * ease_out_cubic(u))
                c.drawCircle(self.x, self.y, rr, paint(self.rgb, 0.8 * (1 - u), stroke=max(6.0, self.r * 0.07)))


class Check(Item):
    """A drawn tick mark. Check(x, y, size, t_in, rgb=ACCENT, width=None, dur=0.25)"""
    z = 50

    def __init__(self, x, y, size, t_in, rgb=ACCENT, width=None, dur=0.25, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.size, self.rgb, self.wd, self.dur = x, y, size, rgb, width or size * 0.14, dur

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.size, self.y - self.size, self.size * 2, self.size * 2)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        s = self.size
        p = skia.Path(); p.moveTo(self.x - s * 0.42, self.y + s * 0.02); p.lineTo(self.x - s * 0.12, self.y + s * 0.32)
        p.lineTo(self.x + s * 0.45, self.y - s * 0.34)
        q = paint(self.rgb, a, stroke=self.wd); q.setStrokeCap(skia.Paint.kRound_Cap); q.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(partial_path(p, u), q)


class Strike(Item):
    """A pen strike through a word, drawn on left -> right. Strike(x0, x1, y, t_in, width=14, rgb=INK)"""
    z = 62

    def __init__(self, x0, x1, y, t_in, width=14, rgb=INK, dur=0.3, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.wd, self.rgb, self.dur = x0, x1, y, width, rgb, dur

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 100, self.y - 100, self.x1 + 100, self.y + 100)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd)
        c.drawLine(self.x0, self.y + 6, self.x0 + (self.x1 - self.x0) * u, self.y - 6 * u, p)


def wrap_words(res, text, size, width, font="serif", track=0.0):
    """Split text into lines no wider than width (greedy, at spaces). ' '.join(lines) == text."""
    words, lines, cur = text.split(" "), [], ""
    for w_ in words:
        nxt = (cur + " " + w_) if cur else w_
        if cur and kit.text_width(res, nxt, size, font, track) > width:
            lines.append(cur); cur = w_
        else:
            cur = nxt
    if cur:
        lines.append(cur)
    assert " ".join(lines) == text
    return lines


# ====================================================================== stage-1 items of THE RIVER



# ====================================================================== stage-1 items of THE RELAY

class DocPage(SpeechPage):
    """SpeechPage with its own paper weight: a printed page (a review, an order, a statement) as a RECREATION."""
    z = 30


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

    def __init__(self, keys, tags=(), n=7, H=230.0, t_in=None, t_out=None, z=None, sfx=True, counts=(), away=()):
        keys = sorted([tuple(k) if len(k) == 4 else (k[0], k[1], k[2], 1.0) for k in keys])
        super().__init__(keys[0][0] if t_in is None else t_in, t_out, z, sfx)
        self.keys, self.tags, self.n, self.H = keys, sorted(tags), n, H
        # (stage 2) counts = [(t, n)]: from t the chain shows n figures (it can shrink or grow; centred on the chain).
        # away = [(t_go, t_back, [i, ...], [(x, y, s), ...], dur)]: figures i walk off the line to their own world
        # points (scale s) from t_go, wait there, and walk back into their places from t_back (each walk `dur` s).
        self.counts, self.away = sorted(counts), list(away)

    def n_at(self, t):
        n = self.n
        for (tt, k) in self.counts:
            if t >= tt:
                n = k
        return n

    def _away(self, i, t):
        """(u 0..1 how far figure i is towards its away point, (x, y, s), walking?)"""
        for (tg, tb, idx, pts, dur) in self.away:
            if i in idx and tg - 0.01 <= t < tb + dur + 0.01:
                ug, ub = ramp(t, tg, dur), ramp(t, tb, dur)
                return ease_in_out(ug) - ease_in_out(ub), pts[idx.index(i)], (0 < ug < 1) or (0 < ub < 1)
        return 0.0, None, False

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
        for (_, _, _, pts, _) in self.away:
            xs += [p_[0] for p_ in pts]; ys += [p_[1] for p_ in pts]; ss = max([ss] + [p_[2] for p_ in pts])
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
        n = self.n_at(t)
        x0 = x - (n - 1) * pitch / 2
        for i in range(n):
            fx_, fy_, Hi, mvi = x0 + i * pitch, y, H, mv
            u, pt, walking = self._away(i, t)
            if u > 0:
                fx_, fy_, Hi = fx_ + (pt[0] - fx_) * u, fy_ + (pt[1] - fy_) * u, H + (self.H * pt[2] - H) * u
                mvi = 1.0 if walking else 0.0
            bob = -abs(math.sin(t * 9.0 + i * 1.3)) * Hi * 0.06 * mvi
            draw_figure(c, fx_, fy_ + bob, Hi, a)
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
                 coral=0, coral_t=None, reveal=0.9, r_frac=0.37, t_out=None, z=None, sfx=True, coral_idx=None):
        super().__init__(t_in, t_out, z, sfx)
        self.coral_idx = coral_idx      # (stage 3) explicit coral dot indices (scattered among the field), else range(coral)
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
            for i in (self.coral_idx if self.coral_idx is not None else range(self.coral)):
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
                 sfx=True, size=None, open_to=math.pi):
        super().__init__(t_in, t_out, z, sfx)
        self.open_to = open_to          # (stage 2) how far the flap turns: pi = flat over the title; less = it stands up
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
        ang = u * self.open_to                                    # 0 closed .. pi turned over above the hinge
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



# ====================================================================== stage-2 items (chapters II-III, 29 Dec 2026)

def _ppath(pts, close=True):
    p = skia.Path()
    for i, (x_, y_) in enumerate(pts):
        (p.moveTo if i == 0 else p.lineTo)(x_, y_)
    if close:
        p.close()
    return p


def _piece(c, path, a, fill=PAPER, lift=1.0, edge=(96, 84, 70), ew=4.0):
    """a cut-card piece: soft shadow, fill, a fine ink edge"""
    c.drawPath(_xf(path, skia.Matrix.Translate(14 * lift, 20 * lift)), paint((40, 28, 16), 0.28 * a, blur=12 * lift))
    c.drawPath(path, paint(fill, a))
    if ew:
        c.drawPath(path, paint(edge, 0.85 * a, stroke=ew))


class FoldMap(Item):
    """A small paper STRIP MAP folded concertina-wise in `panels` panels that unfolds left -> right (panel i opens from
    unfold_t + (i - 1) * 0.28 s, foreshortened, each fold shaded), then a coral route is drawn on from the first place to
    the last (route_t). places = [(fx, label, sub)] with fx = 0..1 along the strip (labels printed on the map above the
    dot, sub below). (x, y) = LEFT end, vertical centre; w x h unfolded. FoldMap(x, y, w, h, t_in, unfold_t, route_t)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, unfold_t, route_t, places=(), panels=3, size=80, t_out=None, z=None, sfx=True,
                 route_dur=0.8):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.unfold_t, self.route_t = x, y, w, h, unfold_t, route_t
        self.places, self.n, self.size, self.route_dur = list(places), panels, size, route_dur

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - self.h, self.w + 400, self.h * 2)

    def cues(self):
        return ([("slide", self.unfold_t, 0.35, {})] + [("pencil", self.route_t, 0.3, {})]) if self.sfx else []

    def _u(self, i, t):
        return 1.0 if i == 0 else ease_in_out(ramp(t, self.unfold_t + (i - 1) * 0.28, 0.5))

    def texts_for_check(self, res, t=None):
        if t is None or self._u(self.n - 1, t) < 0.98:
            return []
        out = []
        for (fx, lab, sub) in self.places:
            px = self.x + fx * self.w
            out.append((lab, self.size, "cond", (px, self.y - self.h * 0.16)))
            if sub:
                out.append((sub, self.size * 0.86, "cond", (px, self.y + self.h * 0.36)))
        return out

    def _content(self, c, res, a, t):
        """the map in strip coordinates (0..w, -h/2..h/2)"""
        w, h = self.w, self.h
        gp = paint((150, 136, 112), 0.35 * a, stroke=3); gp.setPathEffect(skia.DashPathEffect.Make([10, 18], 0))
        for k in range(1, 9):                                      # a faint printed graticule
            c.drawLine(w * k / 9, -h / 2 + 20, w * k / 9, h / 2 - 20, gp)
        for k in (-1, 1):
            c.drawLine(20, k * h * 0.30, w - 20, k * h * 0.30, gp)
        xs = [fx * w for (fx, _, _) in self.places]
        if len(xs) >= 2:
            road = skia.Path(); road.moveTo(xs[0], 0)
            road.cubicTo(xs[0] + (xs[-1] - xs[0]) * 0.33, -h * 0.20, xs[0] + (xs[-1] - xs[0]) * 0.66, h * 0.20, xs[-1], 0)
            c.drawPath(road, paint((170, 158, 136), 0.8 * a, stroke=10))
            u = ease_in_out(ramp(t, self.route_t, self.route_dur))
            if u > 0:
                rp = paint(ACCENT, a, stroke=16); rp.setPathEffect(skia.DashPathEffect.Make([46, 22], 0))
                c.drawPath(partial_path(road, u), rp)
        for i, (fx, lab, sub) in enumerate(self.places):
            px = fx * w
            last = i == len(self.places) - 1
            lit = ramp(t, self.route_t + self.route_dur - 0.05, 0.25) if last else 1.0
            c.drawCircle(px, 0, 30, paint(PAPER, a))
            c.drawCircle(px, 0, 30, paint(_mix(INK, ACCENT_DEEP, lit if last else 0.0), a, stroke=9))
            c.drawCircle(px, 0, 12, paint(ACCENT if (last and lit > 0) else INK, a))
            draw_text(c, res, lab, px, -h * 0.16, self.size, "cond", _mix((170, 162, 146), INK, lit), a, 0.04, "center")
            if sub:
                draw_text(c, res, sub, px, h * 0.36, self.size * 0.86, "cond", _mix((180, 172, 156), MUTE, lit), a, 0.04, "center")

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        pw = self.w / self.n
        xs, x_ = [], self.x
        for i in range(self.n):
            u = self._u(i, t)
            xs.append((x_, u)); x_ += pw * u
        R = skia.Rect.MakeLTRB(self.x, self.y - self.h / 2, x_, self.y + self.h / 2)
        c.drawRect(R.makeOffset(16, 22), paint((40, 30, 20), 0.26 * a, blur=16))
        for i, (px0, u) in enumerate(xs):
            if u <= 0.01:
                # folded flat under the previous panel: a thin edge shows
                continue
            P = skia.Rect.MakeXYWH(px0, self.y - self.h / 2, pw * u, self.h)
            c.save(); c.clipRect(P)
            pp = skia.Paint(); pp.setAlphaf(a)
            _tile(c, paper_tex(), P, 900.0, pp, off=(self.x + i * pw, P.top()))
            c.translate(px0, self.y); c.scale(u, 1.0); c.translate(-i * pw, 0)
            self._content(c, res, a, t)
            c.restore()
            sh = (1 - u) * 0.30 + (0.07 if i % 2 else 0.0)            # the fold shading (valley / mountain)
            if sh > 0:
                g = _vgrad(P.left(), 0, P.right(), 0, [(60, 44, 30, 0.0), (60, 44, 30, sh)] if i % 2 else
                           [(60, 44, 30, sh), (60, 44, 30, 0.0)], None, a)
                c.drawRect(P, g)
            if i:
                c.drawLine(px0, P.top(), px0, P.bottom(), paint((150, 136, 112), 0.6 * a, stroke=3))
        c.drawRect(R, paint((176, 164, 142), 0.55 * a, stroke=4))
        if xs[-1][1] < 0.99:                                         # the still-folded stack at the right end
            k = sum(1 for (_, u) in xs if u < 0.99)
            for j in range(k):
                c.drawLine(x_ + 6 + j * 7, R.top() + 6, x_ + 6 + j * 7, R.bottom() - 6, paint((150, 136, 112), 0.7 * a, stroke=4))


class IdTag(Item):
    """A paper STAFF TAG (an illustration): a card with an eyelet and a string loop at the top, a small head line, a
    two-line label on the left (EMPLOYEE / NO.), a numeral PUNCHED through the right half as a dot pattern of holes (one
    hole every 0.045 s from punch_t; a coral edge lights) and a name line along the bottom, lit at name_t.
    (x, y) = centre. IdTag(x, y, w, h, t_in, punch_t, name_t, head, label, name, digit='1')"""
    z = 31
    DIGITS = {"1": ["..#..", ".##..", "#.#..", "..#..", "..#..", "..#..", "#####"]}

    def __init__(self, x, y, w, h, t_in, punch_t, name_t, head, label, name, digit="1", size=84, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.punch_t, self.name_t = x, y, w, h, punch_t, name_t
        self.head, self.label, self.name, self.digit, self.size = head, label, name, digit, size
        self.holes = [(c_, r_) for r_, row in enumerate(self.DIGITS[digit]) for c_, ch in enumerate(row) if ch == "#"]

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        if not self.sfx:
            return []
        return [("tick", self.punch_t + 0.045 * k, 0.18, {}) for k in range(len(self.holes))] + [("pop", self.name_t, 0.3, {})]

    def _geo(self):
        top = self.y - self.h / 2
        pitch = (self.h - 400) / 6.0
        gx = self.x + self.w * 0.15
        gy = top + 190
        return pitch, gx, gy

    def _texts(self, res):
        top = self.y - self.h / 2
        L = self.x - self.w / 2 + 70
        out = [(self.head, 66, "mono", L, top + 190, MUTE, 0.04)]
        for k, part in enumerate(self.label.split(" ", 1)):
            out.append((part, self.size, "cond", L, top + 330 + k * self.size * 1.25, INK, 0.06))
        return out

    def texts_for_check(self, res, t=None):
        out = [(s, sz, f, (x0 + kit.text_width(res, s, sz, f, tr) / 2, yb)) for (s, sz, f, x0, yb, _, tr) in self._texts(res)]
        if t is None or t >= self.name_t:
            out.append((self.name, self.size, "cond", (self.x, self.y + self.h / 2 - 70)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        top = y - h / 2
        lh = h * 0.16                                                    # the string loop above the eyelet
        sp = skia.Path(); sp.moveTo(x - 60, top + 70); sp.cubicTo(x - 150, top + 70 - lh * 1.3, x + 150, top + 70 - lh * 1.3, x + 60, top + 70)
        c.drawPath(_xf(sp, skia.Matrix.Translate(8, 12)), paint((40, 28, 16), 0.25 * a, stroke=10, blur=5))
        c.drawPath(sp, paint((120, 104, 84), 0.9 * a, stroke=8))
        R = skia.Rect.MakeXYWH(x - w / 2, top, w, h)
        path = skia.Path(); path.addRRect(skia.RRect.MakeRectXY(R, 40, 40))
        hole = skia.Path(); hole.addCircle(x, top + 70, 26)
        path = skia.Op(path, hole, skia.PathOp.kDifference_PathOp)
        pitch, gx, gy = self._geo()
        k_now = int(max(0.0, (t - self.punch_t)) / 0.045) + 1 if t >= self.punch_t else 0
        for (ci, ri) in self.holes[:k_now]:
            hp = skia.Path(); hp.addCircle(gx + ci * pitch, gy + ri * pitch, pitch * 0.34)
            path = skia.Op(path, hp, skia.PathOp.kDifference_PathOp)
        c.drawPath(_xf(path, skia.Matrix.Translate(16, 22)), paint((40, 30, 20), 0.26 * a, blur=16))
        c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        c.restore()
        c.drawPath(path, paint((150, 136, 112), 0.7 * a, stroke=4))
        c.drawCircle(x, top + 70, 40, paint((190, 176, 150), 0.8 * a, stroke=10))          # the eyelet
        v = ramp(t, self.punch_t, 0.3)
        if v > 0:
            c.drawRect(skia.Rect.MakeXYWH(R.left(), top + 130, 26, h - 260), paint(ACCENT, a * v))
        for (ci, ri) in self.holes[:k_now]:                                     # the hole: the card below, in shadow
            hx_, hy_, hr = gx + ci * pitch, gy + ri * pitch, pitch * 0.34
            c.drawCircle(hx_, hy_, hr, paint((178, 164, 140), 0.9 * a))
            sh_ = skia.Path(); sh_.addArc(skia.Rect.MakeXYWH(hx_ - hr, hy_ - hr, 2 * hr, 2 * hr), 180, 180)
            c.drawPath(sh_, paint((90, 70, 50), 0.45 * a, stroke=hr * 0.45))
            c.drawCircle(hx_, hy_, hr, paint((120, 104, 84), 0.6 * a, stroke=3))
        if k_now == 0:                                                          # pale guide dots before the punch
            for (ci, ri) in self.holes:
                c.drawCircle(gx + ci * pitch, gy + ri * pitch, pitch * 0.10, paint((206, 198, 182), a))
        for (s_, sz, f, x0, yb, rgb, tr) in self._texts(res):
            draw_text(c, res, s_, x0, yb, sz, f, rgb, a, tr, "left")
        nv = ramp(t, self.name_t, 0.3)
        c.drawLine(R.left() + 70, R.bottom() - 150, R.right() - 70, R.bottom() - 150, paint((176, 164, 142), 0.7 * a, stroke=3))
        if nv > 0:
            draw_text(c, res, self.name, x, R.bottom() - 70, self.size, "cond", INK, a * nv, 0.04, "center")


class Scooter(Item):
    """A GENERIC cut-paper scooter in side view (no maker's design, no badge): a rounded rear cowl, a floorboard, a leg
    shield up to the handlebar, a seat, two small wheels. It rolls dx world px between roll_t and roll_t + dur (the
    wheels turn with the distance), and a small paper hire tag hangs from the handlebar (tag text in pencil, lit at
    tag_t). (x, y) = the ground point under its middle; w = length. Scooter(x, y, w, t_in, roll_t, dur, dx, tag, tag_t)"""
    z = 31

    def __init__(self, x, y, w, t_in, roll_t=None, dur=1.2, dx=0.0, tag="", tag_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.roll_t, self.dur, self.dx, self.tag, self.tag_t = x, y, w, roll_t, dur, dx, tag, tag_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w - abs(self.dx), self.y - self.w * 1.2, self.w * 2 + 2 * abs(self.dx), self.w * 1.5)

    def cues(self):
        return [("slide", self.roll_t, 0.3, {})] if (self.sfx and self.roll_t is not None) else []

    def off(self, t):
        if self.roll_t is None:
            return 0.0, 0.0
        u = ramp(t, self.roll_t, self.dur)
        return self.dx * ease_in_out(u), math.sin(math.pi * u)

    def tag_xy(self, t):
        ox, _ = self.off(t)
        return self.x + ox + 0.19 * self.w, self.y - 0.585 * self.w

    def texts_for_check(self, res, t=None):
        if not self.tag or (t is not None and self.tag_t is not None and t < self.tag_t):
            return []
        tx, ty = self.tag_xy(t or 0.0)
        return [(self.tag, 96, "hand", (tx + 10, ty + 130))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        ox, mv = self.off(t)
        w = self.w
        X, Y = self.x + ox, self.y
        m = skia.Matrix.Scale(w, w); m.postTranslate(X, Y)
        U = lambda p_: _xf(p_, m)                                                           # noqa: E731  unit -> world
        r = 0.105
        ang = -(ox / max(1.0, r * w))                                                       # wheels turn with distance
        c.drawOval(skia.Rect.MakeLTRB(X - 0.52 * w, Y - 0.03 * w, X + 0.52 * w, Y + 0.05 * w), paint((40, 28, 16), 0.22 * a, blur=18))
        for wx in (-0.33, 0.36):                                                            # wheels
            cx_, cy_ = X + wx * w, Y - r * w
            c.drawCircle(cx_ + 10, cy_ + 14, r * w, paint((40, 28, 16), 0.28 * a, blur=10))
            c.drawCircle(cx_, cy_, r * w, paint((70, 66, 64), a))
            c.drawCircle(cx_, cy_, r * w * 0.58, paint((226, 218, 200), a))
            for k in range(3):
                aa = ang + k * 2 * math.pi / 3
                c.drawLine(cx_, cy_, cx_ + math.cos(aa) * r * w * 0.55, cy_ + math.sin(aa) * r * w * 0.55, paint((96, 84, 70), a, stroke=6))
            c.drawCircle(cx_, cy_, r * w * 0.14, paint((96, 84, 70), a))
        fend = skia.Path()                                                                  # the front mudguard
        fend.addArc(skia.Rect.MakeXYWH(0.36 - 0.14, -r - 0.14, 0.28, 0.28), 195, 150)
        fend.arcTo(skia.Rect.MakeXYWH(0.36 - 0.118, -r - 0.118, 0.236, 0.236), 345, -150, False)
        fend.close()
        _piece(c, U(fend), a, PAPER_SH, 0.7, ew=3)
        body = skia.Path()                                                                  # the rear cowl, wheel arch cut
        body.moveTo(-0.07, -0.15); body.lineTo(-0.07, -0.31)
        body.cubicTo(-0.09, -0.41, -0.19, -0.45, -0.30, -0.44)
        body.cubicTo(-0.43, -0.43, -0.51, -0.35, -0.51, -0.25)
        body.cubicTo(-0.51, -0.19, -0.48, -0.16, -0.45, -0.15)
        body.close()
        arch = skia.Path(); arch.addCircle(-0.33, -r, 0.135)
        body = skia.Op(body, arch, skia.PathOp.kDifference_PathOp)
        _piece(c, U(body), a, PAPER_SH, 1.0)
        for k in range(3):                                                                  # a vent pressed in the cowl
            yv = -0.33 + k * 0.035
            c.drawLine(X - 0.40 * w, Y + yv * w, X - 0.25 * w, Y + yv * w, paint((150, 136, 112), 0.8 * a, stroke=4))
        floor = skia.Path(); floor.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-0.10, -0.165, 0.27, -0.12), 0.012, 0.012))
        _piece(c, U(floor), a, PAPER, 0.6, ew=3)
        shield = skia.Path()                                                                # the leg shield
        shield.moveTo(0.19, -0.12); shield.cubicTo(0.23, -0.30, 0.255, -0.50, 0.265, -0.66)
        shield.lineTo(0.335, -0.66); shield.cubicTo(0.345, -0.50, 0.37, -0.36, 0.42, -0.25)
        shield.cubicTo(0.39, -0.19, 0.35, -0.145, 0.30, -0.12); shield.close()
        _piece(c, U(shield), a, PAPER, 0.9)
        col = skia.Path(); col.addRect(skia.Rect.MakeLTRB(0.285, -0.74, 0.315, -0.65))
        _piece(c, U(col), a, PAPER_SH, 0.5, ew=3)
        hb = skia.Path(); hb.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(0.17, -0.775, 0.43, -0.735), 0.02, 0.02))
        _piece(c, U(hb), a, PAPER, 0.8, ew=3)
        lamp = skia.Path(); lamp.addCircle(0.30, -0.755, 0.045)
        _piece(c, U(lamp), a, (246, 240, 226), 0.6, ew=3)
        seat = skia.Path()
        seat.moveTo(-0.41, -0.44); seat.cubicTo(-0.36, -0.505, -0.16, -0.505, -0.06, -0.475)
        seat.lineTo(-0.07, -0.435); seat.cubicTo(-0.18, -0.455, -0.32, -0.45, -0.41, -0.42); seat.close()
        _piece(c, U(seat), a, (96, 88, 80), 0.8, ew=3)
        c.drawRect(skia.Rect.MakeLTRB(X - 0.525 * w, Y - 0.30 * w, X - 0.50 * w, Y - 0.26 * w), paint((150, 136, 112), a))   # tail lamp
        if self.tag:
            tv = ramp(t, self.tag_t, 0.3) if self.tag_t is not None else 1.0
            sw = math.sin(t * 7.0) * 6 * mv
            hx, hy = X + 0.19 * w, Y - 0.735 * w
            tx, ty = hx + sw * 4, hy + 150
            c.drawLine(hx, hy, tx, ty - 10, paint((120, 104, 84), 0.9 * a, stroke=4))
            c.save(); c.translate(tx, ty); c.rotate(sw)
            tw_ = max(260.0, kit.text_width(res, self.tag, 96, "hand", 0.0) + 90)
            T = skia.Rect.MakeXYWH(-tw_ / 2 + 10, 0, tw_, 170)
            draw_card(c, T, a)
            c.drawCircle(10, 30, 12, paint((150, 136, 112), a, stroke=4))
            if tv > 0:
                draw_text(c, res, self.tag, 10, 130, 96, "hand", ACCENT_DEEP, a * tv, 0.0, "center")
            c.restore()


class TabStrip(Item):
    """A pull-out paper strip of n MONTH TABS (n may be fractional: 0.49 = about 15 days) on a common scale (tab_w world
    px = one month), slid out to the right from under an object between pull_t and pull_t + dur (its left end hidden at
    x). Tab letters cycle J F M ... D; a stronger tick every 12 tabs (a year); lit_t paints the top edge coral.
    (x, y) = where it comes out, vertical centre. TabStrip(x, y, n, tab_w, h, t_in, pull_t, dur=0.9, lit_t=None)"""
    z = 28
    MONTHS = tuple("JFMAMJJASOND")

    def __init__(self, x, y, n, tab_w, h, t_in, pull_t, dur=0.9, lit_t=None, labels=None, lit_seq=None, t_out=None,
                 z=None, sfx=True, size=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.tw, self.h, self.pull_t, self.dur, self.lit_t = x, y, n, tab_w, h, pull_t, dur, lit_t
        self.labels = list(labels) if labels else None
        self.lit_seq, self.size = lit_seq, size or h * 0.42

    def width(self):
        return self.n * self.tw

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - self.h * 2, self.width() + 600, self.h * 4)

    def cues(self):
        return [("slide", self.pull_t, 0.35, {})] if self.sfx else []

    def _lab(self, i):
        return self.labels[i] if self.labels else self.MONTHS[i % 12]

    def texts_for_check(self, res, t=None):
        if t is not None and t < self.pull_t + self.dur:
            return []
        out = []
        for i in range(int(self.n)):
            out.append((self._lab(i), self.size, "cond", (self.x + (i + 0.5) * self.tw, self.y + self.size * 0.36)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        W_ = self.width()
        u = ease_in_out(ramp(t, self.pull_t, self.dur))
        off = (1 - u) * W_
        c.save(); c.clipRect(skia.Rect.MakeLTRB(self.x, self.y - self.h, self.x + W_ + 400, self.y + self.h * 1.2))
        c.translate(-off, 0)
        R = skia.Rect.MakeXYWH(self.x, self.y - self.h / 2, W_, self.h)
        draw_card(c, R, a)
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 0.0
        for i in range(int(math.ceil(self.n))):
            x0 = self.x + i * self.tw
            if i:
                yr = (i % 12 == 0) and not self.labels
                c.drawLine(x0, R.top() + (0 if yr else 10), x0, R.bottom() - (0 if yr else 10),
                           paint((96, 84, 70) if yr else (150, 136, 112), (0.9 if yr else 0.6) * a, stroke=8 if yr else 3))
            if i < int(self.n):
                sv = 0.0
                if self.lit_seq is not None:
                    sv = ramp(t, self.lit_seq[0] + i * self.lit_seq[1], 0.2)
                if sv > 0:
                    c.drawRect(skia.Rect.MakeXYWH(x0 + 6, R.top() + 6, self.tw - 12, self.h - 12), paint(ACCENT, 0.85 * a * sv))
                draw_text(c, res, self._lab(i), x0 + self.tw / 2, self.y + self.size * 0.36, self.size, "cond",
                          _mix(INK, (255, 248, 240), sv), a, 0.0, "center")
        if v > 0:
            c.drawRect(skia.Rect.MakeXYWH(R.left(), R.top(), W_, 22), paint(ACCENT, a * v))
        c.restore()


class Crate(Item):
    """A cut-paper shipping CRATE (kraft card planks, a diagonal brace, corner blocks) with a stencilled word and a
    stencilled computer (a screen and a keyboard): an import. (x, y) = centre. Crate(x, y, w, h, t_in, word='IMPORT')"""
    z = 30

    def __init__(self, x, y, w, h, t_in, word="IMPORT", t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h, self.word = x, y, w, h, word

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def texts_for_check(self, res, t=None):
        return [(self.word, self.h * 0.20, "mono", (self.x, self.y + self.h * 0.40))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        KR, KD = (214, 186, 142), (150, 120, 80)
        R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        c.drawRect(R.makeOffset(16, 22), paint((40, 28, 16), 0.30 * a, blur=16))
        c.drawRect(R, paint(KR, a))
        for k in range(1, 4):
            yy = R.top() + h * k / 4
            c.drawLine(R.left(), yy, R.right(), yy, paint(KD, 0.8 * a, stroke=5))
        br = skia.Path(); br.moveTo(R.left() + 40, R.bottom() - 40); br.lineTo(R.right() - 40, R.top() + 40)
        c.drawPath(br, paint(_shade(KR, 0.92), a, stroke=w * 0.07))
        c.drawPath(br, paint(KD, 0.7 * a, stroke=4))
        for (cx_, cy_) in ((R.left(), R.top()), (R.right(), R.top()), (R.left(), R.bottom()), (R.right(), R.bottom())):
            c.drawRect(skia.Rect.MakeXYWH(cx_ - (0 if cx_ == R.left() else w * 0.12), cy_ - (0 if cy_ == R.top() else h * 0.14),
                                          w * 0.12, h * 0.14), paint(_shade(KR, 0.86), a))
        c.drawRect(R, paint(KD, 0.9 * a, stroke=6))
        # stencils (ink, a little worn)
        S = (70, 56, 40)
        sx, sy, sw = x, y - h * 0.08, w * 0.34
        c.drawRect(skia.Rect.MakeXYWH(sx - sw / 2, sy - sw * 0.40, sw, sw * 0.62), paint(S, 0.75 * a, stroke=10))
        c.drawRect(skia.Rect.MakeXYWH(sx - sw * 0.10, sy + sw * 0.22, sw * 0.20, sw * 0.10), paint(S, 0.75 * a))
        c.drawRect(skia.Rect.MakeXYWH(sx - sw * 0.55, sy + sw * 0.36, sw * 1.10, sw * 0.14), paint(S, 0.75 * a, stroke=8))
        draw_text(c, res, self.word, x, y + h * 0.40, h * 0.20, "mono", S, 0.8 * a, 0.10, "center")


class Banknote(Item):
    """A GENERIC paper currency note (no real design): a border, an oval with a symbol, wavy printed lines. (x, y) =
    centre. Banknote(x, y, w, h, t_in, sym='$', rot=0)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, sym="$", rot=0.0, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h, self.sym, self.rot = x, y, w, h, sym, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        w, h = self.w, self.h
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        draw_card(c, R, a)
        c.drawRect(R.makeInset(18, 18), paint((120, 110, 96), 0.6 * a, stroke=5))
        wp = paint((150, 140, 124), 0.45 * a, stroke=3)
        for k in range(5):
            p = skia.Path()
            for j in range(41):
                xx = -w / 2 + 40 + (w - 80) * j / 40
                yy = -h * 0.30 + k * h * 0.15 + math.sin(j * 0.6 + k) * 10
                (p.moveTo if j == 0 else p.lineTo)(xx, yy)
            c.drawPath(p, wp)
        O = skia.Rect.MakeXYWH(-h * 0.36, -h * 0.36, h * 0.72, h * 0.72)
        c.drawOval(O, paint(PAPER, a)); c.drawOval(O, paint((120, 110, 96), 0.8 * a, stroke=6))
        draw_text(c, res, self.sym, 0, h * 0.13, h * 0.42, "fig", (110, 100, 86), a, 0.0, "center")
        c.restore()


class PhrasePage(SpeechPage):
    """SpeechPage whose highlights sweep only a PHRASE inside a set line: hi = [(line_index, phrase, t)] (the phrase's
    first occurrence in that line). Everything else as SpeechPage (a RECREATION quoting only published words)."""

    def __init__(self, x, y, w, h, t_in, lines, hi=(), **k):
        super().__init__(x, y, w, h, t_in, lines, hi=[(i, t) for (i, _, t) in hi], **k)
        self.phr = list(hi)

    def draw(self, c, res, t):
        self._draw_page(c, res, t, self.fade(t) * ramp(t, self.t_in, 0.3))

    def _draw_page(self, c, res, t, a):
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        self._paper(c, R, a)
        L = self._L()
        Rr = self.w / 2 - self.w * 0.09
        if self.header:
            draw_text(c, res, self.header, L, -self.h / 2 + self.hs * 1.9, self.hs, "cond", MUTE, a, 0.06, "left")
            c.drawLine(L, -self.h / 2 + self.hs * 2.5, Rr, -self.h / 2 + self.hs * 2.5, paint(MUTE, 0.4 * a, stroke=4))
        typed = set(range(self.at, self.at + len(self.lines)))
        for (i, ph, th) in self.phr:                     # the phrase bands, under the type
            s = self.lines[i]
            if s is None or ph not in s:
                continue
            u = ease_in_out(ramp(t, th, self.hi_dur))
            if u <= 0:
                continue
            j = s.index(ph)
            x0 = L + (kit.text_width(res, s[:j], self.size, self.font, 0.0) if j else 0.0)
            wl = kit.text_width(res, ph.rstrip(" "), self.size, self.font, 0.0)
            yb = self.row_y(self.at + i)
            c.drawRect(skia.Rect.MakeLTRB(x0 - 12, yb - self.size * 0.86, x0 - 12 + (wl + 24) * u, yb + self.size * 0.26),
                       paint(HILITE, 0.95 * a))
        for r in range(self.rows):
            yb = self.row_y(r)
            if yb > self.h / 2 - self.hs * 2.2:
                break
            if r in typed and self.lines[r - self.at] is not None:
                draw_text(c, res, self.lines[r - self.at], L, yb, self.size, self.font, INK, a, 0.0, "left")
            else:
                ln = (Rr - L) * (0.55 + 0.4 * _hash(r * 7.3 + self.w))
                c.drawRoundRect(skia.Rect.MakeLTRB(L, yb - self.size * 0.46, L + ln, yb - self.size * 0.14), 8, 8,
                                paint((192, 184, 170), 0.85 * a))
        if self.footer:
            draw_text(c, res, self.footer, L, self.h / 2 - self.hs * 0.9, self.hs, "cond", MUTE, a, 0.05, "left")
        c.restore()


class InkStamp(Item):
    """A rubber stamp's mark slammed onto paper at t_in: the text in a double-ruled box, rotated, in coral ink, landing
    big and settling (scale 1.5 -> 1, a small shake, sound 'stamp'). (From L034, recoloured.)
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


class SlideFlap(Flap):
    """1D's lift-the-flap card that MOVES: keys = [(t, dx, dy)] (offsets from (x, y), eased between keys)."""

    def __init__(self, *args, keys=(), skeys=(), **k):
        super().__init__(*args, **k)
        self.mkeys = sorted(keys)
        self.skeys = sorted(skeys)          # [(t, sx)]: folded (sx < 1) while inside its envelope, unfolding to 1

    def sx(self, t):
        K = self.skeys
        if not K:
            return 1.0
        if t <= K[0][0]:
            return K[0][1]
        for (t0, a0), (t1, a1) in zip(K, K[1:]):
            if t0 <= t <= t1:
                return a0 + (a1 - a0) * ease_in_out((t - t0) / max(1e-6, t1 - t0))
        return K[-1][1]

    def off(self, t):
        K = self.mkeys
        if not K or t <= K[0][0]:
            return (K[0][1], K[0][2]) if K else (0.0, 0.0)
        for (t0, x0, y0), (t1, x1, y1) in zip(K, K[1:]):
            if t0 <= t <= t1:
                u = ease_in_out((t - t0) / max(1e-6, t1 - t0))
                return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        return K[-1][1], K[-1][2]

    def bounds(self, res):
        xs = [k[1] for k in self.mkeys] or [0.0]; ys = [k[2] for k in self.mkeys] or [0.0]
        return skia.Rect.MakeLTRB(self.x + min(xs) - self.w, self.y + min(ys) - self.h * 1.5, self.x + max(xs) + self.w,
                                  self.y + max(ys) + self.h * 1.5)

    def texts_for_check(self, res, t=None):
        dx, dy = self.off(t or 0.0)
        if t is not None and self.mkeys and t < self.mkeys[-1][0]:
            return []                                                     # moving / inside its envelope
        return [(s, sz, f, (x_ + dx, y_ + dy)) for (s, sz, f, (x_, y_)) in super().texts_for_check(res, t)]

    def draw(self, c, res, t):
        dx, dy = self.off(t)
        x0, y0 = self.x, self.y
        self.x, self.y = x0 + dx, y0 + dy
        k = self.sx(t)
        c.save()
        c.translate(self.x, self.y); c.scale(k, 1.0); c.translate(-self.x, -self.y)
        try:
            super().draw(c, res, t)
            if k < 0.999:                                              # the fold down its middle while it opens
                a = self.fade(t) * ramp(t, self.t_in, 0.3)
                g = _vgrad(self.x - self.w * 0.25, 0, self.x + self.w * 0.25, 0,
                           [(60, 44, 30, 0.0), (60, 44, 30, 0.35 * (1 - k)), (60, 44, 30, 0.0)], [0.0, 0.5, 1.0], a)
                c.drawRect(skia.Rect.MakeXYWH(self.x - self.w * 0.25, self.y - self.h / 2, self.w * 0.5, self.h), g)
        finally:
            c.restore()
            self.x, self.y = x0, y0


class OfferEnvelope(Item):
    """A sealed paper ENVELOPE (an offer) lying on the panel. part='back' draws its back and, once open, the flap turned
    up behind a card; part='front' draws the front pocket, the closed flap (with a coral wax seal that breaks at open_t)
    and its printed lines (lit at lit_t). Put a moving card (SlideFlap, z 30) between the two parts.
    (x, y) = centre. OfferEnvelope(x, y, w, h, t_in, open_t, part, lines=[(text, size, font, rgb)], lit_t)"""

    def __init__(self, x, y, w, h, t_in, open_t, part="front", lines=(), lit_t=None, t_out=None, z=None, sfx=True,
                 flap=0.40, text_y=0.20):
        super().__init__(t_in, t_out, z if z is not None else (29 if part == "back" else 33), sfx)
        self.x, self.y, self.w, self.h, self.open_t, self.part, self.lines, self.lit_t = x, y, w, h, open_t, part, list(lines), lit_t
        self.flap, self.text_y = flap, text_y

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 1.6, self.w * 2, self.h * 3)

    def cues(self):
        return [("slide", self.open_t, 0.35, {})] if (self.sfx and self.part == "front") else []

    def _ang(self, t):
        return math.pi * ease_in_out(ramp(t, self.open_t, 0.55))

    def texts_for_check(self, res, t=None):
        if self.part != "front":
            return []
        out, yy = [], self.y + self.h * self.text_y
        for (s, sz, font, rgb) in self.lines:
            out.append((s, sz, font, (self.x, yy)))
            yy += sz * 1.35
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        fh = self.h * self.flap
        ang = self._ang(t)
        k = math.cos(ang)
        BK, ED = (226, 214, 190), (150, 132, 100)
        if self.part == "back":
            c.drawRect(R.makeOffset(20, 30), paint((0, 0, 0), 0.30 * a, blur=22))
            c.drawRect(R, paint(_shade(BK, 0.94), a))
            if k < 0:                                                    # the open flap, turned up behind the card
                fl = _ppath([(R.left(), R.top()), (R.right(), R.top()), (R.centerX(), R.top() + fh * k)])
                c.drawPath(_xf(fl, skia.Matrix.Translate(12, 18)), paint((0, 0, 0), 0.18 * a, blur=14))
                c.drawPath(fl, paint(_shade(BK, 0.98), a))
                c.drawPath(fl, paint(ED, 0.7 * a, stroke=4))
            return
        # the front pocket (the lower part with the side seams); the card shows above it once the flap is open
        pocket = skia.Rect.MakeLTRB(R.left(), R.top() + self.h * 0.30, R.right(), R.bottom())
        pp = skia.Paint(); pp.setAlphaf(a)
        pp = skia.Paint(); pp.setAlphaf(a)
        c.save(); c.clipRect(pocket)
        _tile(c, paper_tex(), pocket, 900.0, pp, off=(R.left(), R.top()))
        c.drawRect(pocket, paint((214, 196, 160), 0.30 * a))
        c.restore()
        side = paint((190, 172, 138), 0.65 * a, stroke=4)
        c.drawLine(R.left(), pocket.top(), R.left() + self.w * 0.22, R.bottom() - self.h * 0.30, side)
        c.drawLine(R.right(), pocket.top(), R.right() - self.w * 0.22, R.bottom() - self.h * 0.30, side)
        c.drawRect(R, paint(ED, 0.75 * a, stroke=5))
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        yy = self.y + self.h * self.text_y
        for (s, sz, font, rgb) in self.lines:
            draw_text(c, res, s, self.x, yy, sz, font, _mix((196, 186, 168), rgb, v), a, 0.05, "center")
            yy += sz * 1.35
        if k > 0:                                                        # the closed flap over the front
            fl = _ppath([(R.left(), R.top()), (R.right(), R.top()), (R.centerX(), R.top() + fh * k)])
            c.drawPath(_xf(fl, skia.Matrix.Translate(10, 16)), paint((0, 0, 0), 0.20 * a, blur=12))
            c.save(); c.clipPath(fl, skia.ClipOp.kIntersect, True)
            _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
            c.drawRect(R, paint((214, 196, 160), 0.22 * a))
            c.restore()
            c.drawPath(fl, paint(ED, 0.75 * a, stroke=4))
            sx, sy = R.centerX(), R.top() + fh * k - 40 * k
            br = ramp(t, self.open_t, 0.15)
            for sgn in (-1, 1):                                          # the wax seal, split in two as it opens
                d = sgn * 22 * br
                c.save(); c.translate(sx + d, sy); c.scale(1.0, max(0.05, k))
                c.clipRect(skia.Rect.MakeLTRB(-120 if sgn < 0 else 0, -120, 0 if sgn < 0 else 120, 120))
                c.drawCircle(4, 8, 70, paint((40, 20, 10), 0.3 * a, blur=8))
                c.drawCircle(0, 0, 70, paint(ACCENT, a))
                c.drawCircle(0, 0, 48, paint(ACCENT_DEEP, 0.55 * a, stroke=6))
                c.restore()


class TearCalendar(Item):
    """A desk tear-off CALENDAR block: a binding strip with two rings, a page stack, the front page showing a year
    (Eczar) over a small label; at flip_t the front page lifts over the binding (foreshortened, its shadow growing) and
    is gone, revealing the next year. (x, y) = centre. TearCalendar(x, y, w, h, t_in, flip_t, before, after, label='')"""
    z = 30

    def __init__(self, x, y, w, h, t_in, flip_t, before, after, label="", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.flip_t, self.before, self.after, self.label = x, y, w, h, flip_t, before, after, label

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 1.5, self.w * 2, self.h * 3)

    def cues(self):
        return [("slide", self.flip_t, 0.35, {})] if self.sfx else []

    def _fs(self):
        return self.h * 0.36

    def texts_for_check(self, res, t=None):
        s = self.after if (t is None or t >= self.flip_t + 0.25) else self.before
        out = [(s, self._fs(), "fig", (self.x, self.y + self.h * 0.20))]
        if self.label:
            out.append((self.label, 76, "cond", (self.x, self.y + self.h * 0.40)))
        return out

    def _page(self, c, res, R, a, text, lift=0.0):
        draw_card(c, R, a, shadow=False)
        draw_text(c, res, text, R.centerX(), R.top() + R.height() * 0.62, self._fs(), "fig", INK, a, 0.0, "center")
        if self.label:
            draw_text(c, res, self.label, R.centerX(), R.top() + R.height() * 0.84, 76, "cond", MUTE, a, 0.06, "center")

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        top = y - h / 2 + h * 0.12
        R = skia.Rect.MakeLTRB(x - w / 2, top, x + w / 2, y + h / 2)
        c.drawRect(R.makeOffset(18, 26), paint((40, 28, 16), 0.30 * a, blur=18))
        for j in range(6, 0, -1):                                        # the page stack's edges
            c.drawRect(R.makeOffset(0, j * 7), paint(_shade(PAPER, 0.93 - j * 0.01), a))
            c.drawLine(R.left(), R.bottom() + j * 7, R.right(), R.bottom() + j * 7, paint((170, 158, 136), 0.5 * a, stroke=2))
        self._page(c, res, R, a, self.after)
        u = ease_in_out(ramp(t, self.flip_t, 0.5))
        if u < 1:
            k = math.cos(u * math.pi)
            if k > 0:
                P = skia.Rect.MakeLTRB(R.left(), top, R.right(), top + R.height() * k)
                c.drawRect(P.makeOffset(10, 18 + 50 * math.sin(u * math.pi)), paint((40, 28, 16), 0.25 * a * (1 + math.sin(u * math.pi)), blur=16))
                c.save(); c.clipRect(P); c.translate(0, top); c.scale(1.0, max(0.02, k)); c.translate(0, -top)
                self._page(c, res, R, a, self.before)
                c.restore()
            else:
                P = skia.Rect.MakeLTRB(R.left(), top + R.height() * k, R.right(), top)
                c.drawRect(P, paint(_shade(PAPER, 0.90), a * (1 - u) * 2))
        B = skia.Rect.MakeLTRB(x - w / 2 - 20, y - h / 2, x + w / 2 + 20, top + 20)          # the binding
        c.drawRect(B.makeOffset(8, 12), paint((40, 28, 16), 0.3 * a, blur=8))
        c.drawRect(B, paint((70, 66, 64), a))
        for sx in (-0.28, 0.28):
            c.drawCircle(x + sx * w, top + 10, 30, paint((200, 190, 170), a, stroke=10))


class Lifebuoy(Item):
    """A paper LIFEBUOY (a picture for his word, not a claim): a ring of card in four coral and four cream segments, a
    rope looped round it, dropped onto the panel at drop_t (scale 1.4 -> 1, the shadow tightening, a small turn).
    (x, y) = centre, r = outer radius. Lifebuoy(x, y, r, t_in, drop_t)"""
    z = 32

    def __init__(self, x, y, r, t_in, drop_t, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.drop_t = x, y, r, drop_t

    def bounds(self, res):
        R = self.r * 2.0
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("drop", self.drop_t, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.drop_t, 0.45))
        a = self.fade(t) * ramp(t, self.drop_t, 0.12)
        a0 = self.fade(t) * ramp(t, self.t_in, 0.3) * (1 - ramp(t, self.drop_t, 0.3))
        if a0 > 0:                                                     # where it will land: a pale printed ring
            dp = paint((190, 180, 162), 0.9 * a0, stroke=8); dp.setPathEffect(skia.DashPathEffect.Make([26, 18], 0))
            c.drawCircle(self.x, self.y, self.r, dp); c.drawCircle(self.x, self.y, self.r * 0.58, dp)
        if a <= 0:
            return
        s = 1.4 - 0.4 * u
        c.save(); c.translate(self.x, self.y); c.rotate(-25 * (1 - u)); c.scale(s, s)
        r, ri = self.r, self.r * 0.58
        sh = 30 + 60 * (1 - u)
        ring = skia.Path(); ring.addCircle(0, 0, r); inner = skia.Path(); inner.addCircle(0, 0, ri)
        ring = skia.Op(ring, inner, skia.PathOp.kDifference_PathOp)
        c.drawPath(_xf(ring, skia.Matrix.Translate(sh * 0.6, sh)), paint((40, 28, 16), 0.30 * a, blur=14 + 20 * (1 - u)))
        for k in range(8):
            seg = skia.Path(); seg.moveTo(0, 0)
            seg.arcTo(skia.Rect.MakeXYWH(-r, -r, 2 * r, 2 * r), -90 + k * 45, 45, False); seg.close()
            seg = skia.Op(seg, ring, skia.PathOp.kIntersect_PathOp)
            c.drawPath(seg, paint(ACCENT if k % 2 == 0 else PAPER, a))
        c.drawPath(ring, paint((96, 84, 70), 0.85 * a, stroke=5))
        rp = paint((200, 186, 160), a, stroke=r * 0.06)                  # the rope, looped at four points
        for k in range(4):
            a0 = math.radians(k * 90 + 22.5)
            a1 = math.radians(k * 90 + 67.5)
            p = skia.Path(); p.moveTo(math.cos(a0) * r * 0.98, math.sin(a0) * r * 0.98)
            am = (a0 + a1) / 2
            p.quadTo(math.cos(am) * r * 1.28, math.sin(am) * r * 1.28, math.cos(a1) * r * 0.98, math.sin(a1) * r * 0.98)
            c.drawPath(p, rp)
            c.drawPath(p, paint((120, 104, 84), 0.6 * a, stroke=3))
        c.restore()


class AppForm(Item):
    """A GENERIC paper application FORM (a recreation: an example, no real form copied): a header bar, a sub line, rows
    of labelled boxes, a footer; fills = [(row, text, t)] are written by hand (Caveat, coral) into a row's box at t.
    (x, y) = centre. AppForm(x, y, w, h, t_in, head, sub, fields, fills=(), foot='')"""
    z = 30

    def __init__(self, x, y, w, h, t_in, head, sub, fields, fills=(), foot="", size=72, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.head, self.sub, self.fields = x, y, w, h, head, sub, list(fields)
        self.fills, self.foot, self.size = list(fills), foot, size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pencil", t, 0.3, {}) for (_, _, t) in self.fills] if self.sfx else []

    def _rows(self):
        top = self.y - self.h / 2 + 300
        pitch = (self.h - 300 - 150) / max(1, len(self.fields))
        return top, pitch

    def box(self, i):
        """the world rect of row i's box"""
        top, pitch = self._rows()
        L = self.x - self.w / 2 + 70
        yb = top + i * pitch + pitch * 0.30
        return skia.Rect.MakeLTRB(L, yb + 20, self.x + self.w / 2 - 70, yb + pitch * 0.62)

    def texts_for_check(self, res, t=None):
        L = self.x - self.w / 2 + 70
        out = [(self.head, 80, "cond", (L + kit.text_width(res, self.head, 80, "cond", 0.06) / 2, self.y - self.h / 2 + 115)),
               (self.sub, 66, "mono", (L + kit.text_width(res, self.sub, 66, "mono", 0.04) / 2, self.y - self.h / 2 + 220))]
        top, pitch = self._rows()
        for i, f in enumerate(self.fields):
            out.append((f, 66, "mono", (L + kit.text_width(res, f, 66, "mono", 0.02) / 2, top + i * pitch + pitch * 0.30)))
        if self.foot:
            out.append((self.foot, 66, "mono", (L + kit.text_width(res, self.foot, 66, "mono", 0.02) / 2, self.y + self.h / 2 - 60)))
        for (i, s, tt) in self.fills:
            if t is None or t >= tt:
                B = self.box(i)
                out.append((s, 130, "hand", (B.left() + 60 + kit.text_width(res, s, 130, "hand", 0.0) / 2, B.bottom() - 18)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(20, 30), paint((40, 28, 16), 0.30 * a, blur=20))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((255, 252, 244), 0.25 * a))
        c.drawRect(R, paint((150, 140, 120), 0.6 * a, stroke=4))
        L = R.left() + 70
        c.drawRect(skia.Rect.MakeLTRB(R.left() + 30, R.top() + 30, R.right() - 30, R.top() + 160), paint((214, 206, 190), a))
        draw_text(c, res, self.head, L, R.top() + 115, 80, "cond", INK, a, 0.06, "left")
        draw_text(c, res, self.sub, L, R.top() + 220, 66, "mono", MUTE, a, 0.04, "left")
        top, pitch = self._rows()
        for i, f in enumerate(self.fields):
            draw_text(c, res, f, L, top + i * pitch + pitch * 0.30, 66, "mono", MUTE, a, 0.02, "left")
            B = self.box(i)
            c.drawRect(B, paint((255, 253, 248), 0.6 * a))
            c.drawRect(B, paint((150, 140, 120), 0.7 * a, stroke=3))
        for (i, s, tt) in self.fills:
            u = ramp(t, tt, 0.35)
            if u <= 0:
                continue
            B = self.box(i)
            x0 = B.left() + 60
            wl = kit.text_width(res, s, 130, "hand", 0.0)
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - 20, B.top() - 120, x0 + (wl + 40) * u, B.bottom() + 40))
            draw_text(c, res, s, x0, B.bottom() - 18, 130, "hand", ACCENT_DEEP, a, 0.0, "left")
            c.restore()
        if self.foot:
            draw_text(c, res, self.foot, L, R.bottom() - 60, 66, "mono", MUTE, a, 0.02, "left")


class BlockStack(Item):
    """Paper BLOCKS stacked on ONE scale from a base line up: blocks = [(value, t, fill)] bottom first; each drops in at
    its t (from 160 px above, a small bounce) and is cut into dashed BANDS of `band` units. unit = world px per unit.
    .block_rect(i) for labels. (x, base_y) = the stack's centre bottom. BlockStack(x, base_y, w, unit, blocks, t_in,
    band=10)"""
    z = 30

    def __init__(self, x, base_y, w, unit, blocks, t_in, band=10.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.base, self.w, self.unit, self.blocks, self.band = x, base_y, w, unit, list(blocks), band

    def block_rect(self, i):
        y1 = self.base - sum(v for (v, _, _) in self.blocks[:i]) * self.unit
        y0 = y1 - self.blocks[i][0] * self.unit
        return skia.Rect.MakeLTRB(self.x - self.w / 2, y0, self.x + self.w / 2, y1)

    def bounds(self, res):
        tot = sum(v for (v, _, _) in self.blocks) * self.unit
        return skia.Rect.MakeLTRB(self.x - self.w, self.base - tot - 600, self.x + self.w, self.base + 200)

    def cues(self):
        return [("drop", t, 0.3, {}) for (_, t, _) in self.blocks] if self.sfx else []

    def draw(self, c, res, t):
        a0 = self.fade(t)
        if a0 <= 0:
            return
        c.drawLine(self.x - self.w * 0.8, self.base, self.x + self.w * 0.8, self.base, paint((120, 110, 96), 0.7 * a0, stroke=6))
        for i, (v, tt, fill) in enumerate(self.blocks):
            u = ramp(t, tt, 0.35)
            if u <= 0:
                # laid out: a pale dashed outline where the block will sit
                R = self.block_rect(i)
                dp = paint((190, 180, 162), 0.8 * a0 * ramp(t, self.t_in, 0.3), stroke=4)
                dp.setPathEffect(skia.DashPathEffect.Make([18, 14], 0))
                c.drawRect(R, dp)
                continue
            dy = -160 * (1 - ease_out_back(u, 2.0)) if u < 1 else 0.0
            R = self.block_rect(i).makeOffset(0, dy)
            c.drawRect(R.makeOffset(16, 22), paint((40, 28, 16), 0.28 * a0, blur=14))
            pp = skia.Paint(); pp.setAlphaf(a0)
            if fill == "accent":
                c.drawRect(R, paint(ACCENT, a0))
                lc = (255, 236, 226)
            else:
                _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
                lc = (150, 136, 112)
            nb = v / self.band
            dp = paint(lc, 0.9 * a0, stroke=4); dp.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
            k = 1
            while k < nb - 1e-6:                                       # band lines every `band` units, from the bottom
                yy = R.bottom() - k * self.band * self.unit
                c.drawLine(R.left() + 8, yy, R.right() - 8, yy, dp)
                k += 1
            c.drawRect(R, paint((96, 84, 70) if fill != "accent" else ACCENT_DEEP, 0.8 * a0, stroke=4))


class PaperDisc(Item):
    """A paper DISC (a whole) with a WEDGE of `frac` cut along dashed lines; at lift_t the wedge is lifted out along its
    bisector by `lift` world px (its shadow growing) and turns coral. (x, y) = centre. PaperDisc(x, y, r, t_in, frac,
    lift_t, lift=150, start=-90)"""
    z = 30

    def __init__(self, x, y, r, t_in, frac, lift_t, lift=150.0, start=-90.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.frac, self.lift_t, self.lift, self.start = x, y, r, frac, lift_t, lift, start

    def bounds(self, res):
        R = self.r + self.lift + 200
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("slide", self.lift_t, 0.3, {})] if self.sfx else []

    def wedge_xy(self, t=None):
        """the lifted wedge's centroid (world), at full lift"""
        am = math.radians(self.start + 180 * self.frac)
        d = self.lift + self.r * 0.6
        return self.x + math.cos(am) * d, self.y + math.sin(am) * d

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        sweep = 360 * self.frac
        rest = skia.Path(); rest.moveTo(x, y)
        rest.arcTo(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), self.start + sweep, 360 - sweep, False); rest.close()
        c.drawPath(_xf(rest, skia.Matrix.Translate(16, 22)), paint((40, 28, 16), 0.28 * a, blur=14))
        c.save(); c.clipPath(rest, skia.ClipOp.kIntersect, True)
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), 900.0, pp, off=(x - r, y - r))
        c.restore()
        c.drawPath(rest, paint((96, 84, 70), 0.8 * a, stroke=4))
        u = ease_in_out(ramp(t, self.lift_t, 0.5))
        am = math.radians(self.start + sweep / 2)
        dx, dy = math.cos(am) * self.lift * u, math.sin(am) * self.lift * u
        wd = skia.Path(); wd.moveTo(x, y)
        wd.arcTo(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), self.start, sweep, False); wd.close()
        wd = _xf(wd, skia.Matrix.Translate(dx, dy))
        sh = 22 + 50 * u
        c.drawPath(_xf(wd, skia.Matrix.Translate(sh * 0.7, sh)), paint((40, 28, 16), (0.28 + 0.1 * u) * a, blur=14 + 16 * u))
        c.drawPath(wd, paint(_mix(PAPER, ACCENT, ramp(t, self.lift_t, 0.3)), a))
        c.drawPath(wd, paint(_mix((96, 84, 70), ACCENT_DEEP, u), 0.85 * a, stroke=4))
        if u < 0.05:                                                   # the dashed cut lines before it lifts
            dp = paint((150, 136, 112), 0.9 * a, stroke=4); dp.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
            c.drawPath(wd, dp)


class ShareBundle(Item):
    """A BUNDLE of n paper share certificates (an example: generic, no company's design) seen from above: the stack's
    edges at the bottom and right (one line per few sheets), the top certificate with a double printed border, a head
    and a sub line; a coral string is tied round it at tie_t (across, then down, a knot and two loose ends).
    (x, y) = centre. ShareBundle(x, y, w, h, t_in, tie_t, head, sub, n=100)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, tie_t, head, sub, n=100, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.tie_t, self.head, self.sub, self.n = x, y, w, h, tie_t, head, sub, n

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("pencil", self.tie_t, 0.3, {})] if self.sfx else []

    def _R(self):
        D = 70.0
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - D / 2, self.y - self.h / 2 - D / 2, self.w, self.h), D

    def stamp_xy(self):
        """a free spot for a stamp: the lower-left quadrant, above the sub line"""
        R, _ = self._R()
        return R.left() + self.w * 0.40, R.top() + self.h * 0.67

    def texts_for_check(self, res, t=None):
        R, _ = self._R()
        L = R.left() + 90
        return [(self.head, 76, "cond", (L + kit.text_width(res, self.head, 76, "cond", 0.06) / 2, R.top() + self.h * 0.28)),
                (self.sub, 66, "mono", (L + kit.text_width(res, self.sub, 66, "mono", 0.04) / 2, R.top() + self.h * 0.88))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        R, D = self._R()                                               # D: the stack's thickness as seen
        c.drawRect(R.makeOffset(D + 20, D + 28), paint((40, 28, 16), 0.32 * a, blur=20))
        side = _ppath([(R.right(), R.top()), (R.right() + D, R.top() + D), (R.right() + D, R.bottom() + D), (R.left() + D, R.bottom() + D),
                       (R.left(), R.bottom()), (R.right(), R.bottom())])
        c.drawPath(side, paint(_shade(PAPER, 0.90), a))
        for k in range(1, 25):                                         # sheet edges
            f = k / 25
            c.drawLine(R.left() + D * f, R.bottom() + D * f, R.right() + D * f, R.bottom() + D * f, paint((170, 158, 136), 0.55 * a, stroke=2))
            c.drawLine(R.right() + D * f, R.top() + D * f, R.right() + D * f, R.bottom() + D * f, paint((170, 158, 136), 0.55 * a, stroke=2))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((150, 136, 112), 0.7 * a, stroke=4))
        c.drawRect(R.makeInset(34, 34), paint((140, 126, 104), 0.7 * a, stroke=8))
        c.drawRect(R.makeInset(56, 56), paint((140, 126, 104), 0.5 * a, stroke=3))
        for k in range(12):                                            # a printed rosette in the corners (generic)
            for (cx_, cy_) in ((R.left() + 110, R.top() + 110), (R.right() - 110, R.top() + 110)):
                aa = k * math.pi / 6
                c.drawLine(cx_, cy_, cx_ + math.cos(aa) * 34, cy_ + math.sin(aa) * 34, paint((150, 136, 112), 0.6 * a, stroke=3))
        L = R.left() + 90
        draw_text(c, res, self.head, L, R.top() + h * 0.28, 76, "cond", INK, a, 0.06, "left")
        for k in range(2):
            c.drawRoundRect(skia.Rect.MakeLTRB(L, R.top() + h * (0.34 + k * 0.06), L + w * (0.52 - 0.12 * k), R.top() + h * (0.34 + k * 0.06) + 20),
                            8, 8, paint((192, 184, 170), 0.85 * a))
        draw_text(c, res, self.sub, L, R.top() + h * 0.88, 66, "mono", MUTE, a, 0.04, "left")
        u = ease_in_out(ramp(t, self.tie_t, 0.7))                      # the coral string
        if u > 0:
            sp = paint(ACCENT, a, stroke=16); sd = paint((40, 20, 10), 0.25 * a, stroke=16, blur=5)
            ky = R.top() + h * 0.45
            kx = R.left() + w * 0.80
            u1, u2 = clamp(u * 2), clamp(u * 2 - 1)
            if u1 > 0:
                c.drawLine(R.left() - 10 + 8, ky + 12, R.left() - 10 + (w + D + 20) * u1 + 8, ky + 12, sd)
                c.drawLine(R.left() - 10, ky, R.left() - 10 + (w + D + 20) * u1, ky, sp)
            if u2 > 0:
                c.drawLine(kx + 8, R.top() - 10 + 12, kx + 8, R.top() - 10 + (h + D + 20) * u2 + 12, sd)
                c.drawLine(kx, R.top() - 10, kx, R.top() - 10 + (h + D + 20) * u2, sp)
            if u >= 0.999:
                kk = ease_out_back(ramp(t, self.tie_t + 0.7, 0.25))
                c.drawCircle(kx, ky, 30 * kk, paint(ACCENT_DEEP, a))
                for (ex, ey) in ((-80, 110), (70, 120)):
                    c.drawLine(kx, ky, kx + ex * kk, ky + ey * kk, paint(ACCENT, a, stroke=14))
                for sgn in (-1, 1):
                    lp = skia.Path(); lp.addOval(skia.Rect.MakeXYWH(kx + sgn * 30 - (60 if sgn < 0 else 0), ky - 40, 60 * kk, 70 * kk))
                    c.drawPath(lp, paint(ACCENT, a, stroke=12))


class LandPlot(Item):
    """A PLOT cut out of the card (a picture, not a survey): dashed cut lines drawn round the polygon at cut_t, then the
    plot lifts a little (lift_t: its shadow grows, it rises 18 px), four pegs at its corners and a coral surveyor's
    string drawn round the pegs (string_t). pts = the polygon (world). LandPlot(pts, t_in, cut_t, lift_t, string_t)"""
    z = 29

    def __init__(self, pts, t_in, cut_t, lift_t, string_t, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.cut_t, self.lift_t, self.string_t = list(pts), cut_t, lift_t, string_t

    def bounds(self, res):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def cues(self):
        return ([("pencil", self.cut_t, 0.3, {}), ("slide", self.lift_t, 0.25, {}), ("pencil", self.string_t, 0.3, {})]
                if self.sfx else [])

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        P = _ppath(self.pts)
        uc = ease_in_out(ramp(t, self.cut_t, 0.7))
        ul = ease_out_cubic(ramp(t, self.lift_t, 0.5))
        if uc < 1:                                                     # the plot printed faintly before the cut
            gp = paint((176, 164, 142), 0.8 * a * (1 - uc), stroke=4); gp.setPathEffect(skia.DashPathEffect.Make([4, 16], 0))
            c.drawPath(P, gp)
        lift = 18 * ul
        if ul > 0:
            c.drawPath(_xf(P, skia.Matrix.Translate(14 + 26 * ul, 20 + 36 * ul)), paint((40, 28, 16), 0.30 * a * ul, blur=12 + 14 * ul))
            Q = _xf(P, skia.Matrix.Translate(-lift * 0.5, -lift))
            c.save(); c.clipPath(Q, skia.ClipOp.kIntersect, True)
            b = Q.getBounds()
            pp = skia.Paint(); pp.setAlphaf(a)
            _tile(c, paper_tex(), b, 900.0, pp, off=(b.left(), b.top()))
            gp = paint((170, 158, 136), 0.45 * a, stroke=3)             # a faint printed grid on the plot
            gx = b.left()
            while gx < b.right():
                c.drawLine(gx, b.top(), gx, b.bottom(), gp); gx += 120
            gy = b.top()
            while gy < b.bottom():
                c.drawLine(b.left(), gy, b.right(), gy, gp); gy += 120
            c.restore()
            c.drawPath(Q, paint((96, 84, 70), 0.85 * a, stroke=5))
        else:
            Q = P
        if uc > 0 and ul < 1:
            dp = paint((120, 106, 86), 0.9 * a * (1 - ul), stroke=5); dp.setPathEffect(skia.DashPathEffect.Make([22, 14], 0))
            c.drawPath(partial_path(P, uc), dp)
        us = ease_in_out(ramp(t, self.string_t, 0.9))
        pts = [(x_ - lift * 0.5, y_ - lift) for (x_, y_) in self.pts]
        if ul > 0:
            for (px, py) in pts:                                        # the pegs
                c.drawCircle(px + 6, py + 9, 26, paint((40, 28, 16), 0.3 * a * ul, blur=5))
                c.drawCircle(px, py, 24, paint((170, 128, 74), a * ul))
                c.drawCircle(px - 6, py - 6, 8, paint((230, 200, 150), 0.8 * a * ul))
        if us > 0:
            S = _ppath(pts)
            c.drawPath(_xf(partial_path(S, us), skia.Matrix.Translate(6, 10)), paint((40, 20, 10), 0.25 * a, stroke=10, blur=4))
            c.drawPath(partial_path(S, us), paint(ACCENT, a, stroke=10))


class ReceiptPad(Item):
    """A small RECEIPT PAD (an illustration): a glued binding strip, the stack's edges, a perforation under the binding,
    the top slip printed with a head (mono), a big word (Eczar; coral from lit_t) and a sub line; at tear_t the top slip
    tears off along the perforation and slides by (dx, dy) (lifted, its shadow growing), leaving a ruled blank slip and
    a torn stub. (x, y) = centre. ReceiptPad(x, y, w, h, t_in, tear_t, head, big, sub, foot, lit_t, dx, dy)"""
    z = 31

    def __init__(self, x, y, w, h, t_in, tear_t, head, big, sub, foot="", lit_t=None, dx=0.0, dy=0.0, big_size=150,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.tear_t, self.head, self.big, self.sub, self.foot = x, y, w, h, tear_t, head, big, sub, foot
        self.lit_t, self.dx, self.dy, self.bs = lit_t, dx, dy, big_size

    def bounds(self, res):
        m = abs(self.dx) + abs(self.dy) + 200
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - m, self.y - self.h / 2 - m, self.w + 2 * m, self.h + 2 * m)

    def cues(self):
        return [("tear", self.tear_t, 0.4, {})] if self.sfx else []

    def _off(self, t):
        u = ease_in_out(ramp(t, self.tear_t, 0.7))
        return self.dx * u, self.dy * u, math.sin(math.pi * u), u

    def _slip_texts(self, res, R):
        L = R.left() + 60
        yb = R.top() + 110 + self.bs * 0.95
        return [(self.head, 66, "mono", L, R.top() + 100, MUTE, 0.06), (self.big, self.bs, "fig", L, yb, ACCENT_DEEP, 0.02),
                (self.sub, 76, "cond", L, yb + 105, INK, 0.04)] + \
            ([(self.foot, 66, "mono", L, R.bottom() - 50, MUTE, 0.04)] if self.foot else [])

    def _slip_rect(self, t):
        ox, oy, _, _ = self._off(t)
        top = self.y - self.h / 2 + 90
        return skia.Rect.MakeLTRB(self.x - self.w / 2, top, self.x + self.w / 2, self.y + self.h / 2).makeOffset(ox, oy)

    def texts_for_check(self, res, t=None):
        if t is not None and 0 < self._off(t)[3] < 1:
            return []
        R = self._slip_rect(t if t is not None else 0.0)
        return [(s, sz, f, (x0 + kit.text_width(res, s, sz, f, tr) / 2, yb)) for (s, sz, f, x0, yb, _, tr) in self._slip_texts(res, R)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, w, h = self.x, self.y, self.w, self.h
        R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        c.drawRect(R.makeOffset(16, 24), paint((40, 28, 16), 0.30 * a, blur=16))
        for j in range(5, 0, -1):
            c.drawRect(R.makeOffset(0, j * 6), paint(_shade(PAPER, 0.92 - j * 0.01), a))
        pp = skia.Paint(); pp.setAlphaf(a)
        under = skia.Rect.MakeLTRB(R.left(), R.top() + 90, R.right(), R.bottom())
        _tile(c, paper_tex(), under, 900.0, pp, off=(R.left(), R.top()))
        for k in range(4):                                               # the next slip: ruled, blank
            yy = under.top() + 170 + k * 100
            if yy < under.bottom() - 40:
                c.drawLine(under.left() + 60, yy, under.right() - 60, yy, paint((190, 180, 162), 0.7 * a, stroke=3))
        c.drawRect(under, paint((150, 136, 112), 0.55 * a, stroke=4))
        ox, oy, lift, u = self._off(t)
        S = self._slip_rect(t)
        if u > 0:
            sh = 18 + 50 * lift
            c.drawRect(S.makeOffset(sh * 0.7, sh), paint((40, 28, 16), (0.22 + 0.12 * lift) * a, blur=12 + 14 * lift))
        _tile(c, paper_tex(), S, 900.0, pp, off=(S.left(), S.top()))
        c.drawRect(S, paint((150, 136, 112), 0.6 * a, stroke=4))
        zz = skia.Path(); zz.moveTo(S.left(), S.top())                   # the torn top edge
        for k in range(1, 25):
            zz.lineTo(S.left() + w * k / 24, S.top() + (6 if k % 2 else 0))
        c.drawPath(zz, paint((150, 136, 112), 0.7 * a, stroke=3))
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        for (s_, sz, f, x0, yb, rgb, tr) in self._slip_texts(res, S):
            col = _mix((200, 190, 172), rgb, v) if f == "fig" else rgb
            draw_text(c, res, s_, x0, yb, sz, f, col, a, tr, "left")
        B = skia.Rect.MakeLTRB(R.left() - 10, R.top(), R.right() + 10, R.top() + 90)          # the glued binding
        c.drawRect(B.makeOffset(6, 10), paint((40, 28, 16), 0.3 * a, blur=6))
        c.drawRect(B, paint((110, 98, 86), a))
        dp = paint((150, 136, 112), 0.8 * a, stroke=3); dp.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
        c.drawLine(R.left(), R.top() + 96, R.right(), R.top() + 96, dp)


class FlipCard(Item):
    """A printed card lying FACE DOWN (its back: a fine printed pattern and a small back label) that turns over at
    flip_t (it narrows to an edge, then widens showing its front). The front's rows = [(text, size, font, rgb, lit_t, y)]
    (left-aligned from 90 px in; y = baseline from the card's top), each pale until its lit_t; a coral edge lights at
    flip_t. (x, y) = centre. FlipCard(x, y, w, h, t_in, flip_t, rows, back='')"""
    z = 30

    def __init__(self, x, y, w, h, t_in, flip_t, rows, back="", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.flip_t, self.rows, self.back = x, y, w, h, flip_t, list(rows), back

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("slide", self.flip_t, 0.35, {})] + [("pop", r[4], 0.25, {}) for r in self.rows if r[4] is not None] \
            if self.sfx else []

    def texts_for_check(self, res, t=None):
        if t is not None and t < self.flip_t + 0.45:
            return [(self.back, 76, "mono", (self.x, self.y + 30))] if self.back else []
        L = self.x - self.w / 2 + 90
        return [(s, sz, f, (L + kit.text_width(res, s, sz, f, 0.04) / 2, self.y - self.h / 2 + yb)) for (s, sz, f, rgb, lt, yb)
                in self._rows()]

    def _rows(self):
        return [(s, sz, f, rgb, lt, yb) for (s, sz, f, rgb, lt, yb) in self.rows]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.flip_t, 0.45))
        k = abs(math.cos(u * math.pi))
        front = u >= 0.5
        c.save(); c.translate(self.x, self.y); c.scale(max(0.02, k), 1.0 + 0.04 * math.sin(u * math.pi))
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(16 + 30 * math.sin(u * math.pi), 22 + 40 * math.sin(u * math.pi)), paint((40, 28, 16), 0.28 * a, blur=16))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((150, 136, 112), 0.6 * a, stroke=4))
        if not front:
            c.drawRect(R.makeInset(40, 40), paint((176, 164, 142), 0.6 * a, stroke=5))
            hp = paint((196, 186, 166), 0.55 * a, stroke=3)
            step = 70.0
            xx = R.left() + 40 - R.height()
            while xx < R.right() - 40:                                       # a fine printed back pattern
                c.save(); c.clipRect(R.makeInset(44, 44))
                c.drawLine(xx, R.bottom() - 40, xx + R.height(), R.top() + 40, hp)
                c.restore()
                xx += step
            if self.back:
                bw = kit.text_width(res, self.back, 76, "mono", 0.08) + 80
                B = skia.Rect.MakeXYWH(-bw / 2, -40, bw, 110)
                c.drawRect(B, paint(PAPER, a)); c.drawRect(B, paint((150, 136, 112), 0.7 * a, stroke=3))
                draw_text(c, res, self.back, 0, 30, 76, "mono", MUTE, a, 0.08, "center")
        else:
            c.drawRect(skia.Rect.MakeXYWH(R.left(), R.top(), 30, R.height()), paint(ACCENT, a))
            L = R.left() + 90
            for (s_, sz, f, rgb, lt, yb) in self._rows():
                v = ramp(t, lt, 0.3) if lt is not None else 1.0
                draw_text(c, res, s_, L, R.top() + yb, sz, f, _mix((200, 192, 176), rgb, v), a, 0.04, "left")
        c.restore()


# ====================================================================== stage-3 items (chapters IV-V)

class SlotCard(Item):
    """A destination card lying on the panel: cream card, pale dashed SLOT outlines where pieces will land (laid out on
    arrival, so nothing arrives half-empty), a coral edge lit at lit_t. slots = [skia.Rect] (world).
    SlotCard(x, y, w, h, t_in, lit_t=None, slots=())"""
    z = 24

    def __init__(self, x, y, w, h, t_in, lit_t=None, slots=(), t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        self.lit_t, self.slots = lit_t, list(slots)

    def bounds(self, res):
        return self.R.makeOutset(200, 200)

    def cues(self):
        return [("pop", self.lit_t, 0.3, {})] if (self.sfx and self.lit_t is not None) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        draw_card(c, self.R, a)
        v = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 0.0
        if v > 0:
            c.drawRect(skia.Rect.MakeXYWH(self.R.left(), self.R.top(), 30, self.R.height()), paint(ACCENT, a * v))
        dp = paint((186, 174, 152), 0.8 * a, stroke=4)
        dp.setPathEffect(skia.DashPathEffect.Make([18, 12], 0))
        for S in self.slots:
            c.drawRect(S, dp)


class ProjectCard(Item):
    """A PROJECT card cut into parts (an illustration): a cream card with a title band and a cols x rows grid of parts
    (each printed with grey rows: work), pale dashed cut lines between them. At cut_t a coral scissors line runs along
    every cut (0.6 s); at part_t the parts come apart a little (gaps open, a lift); then each part slides to its own
    target centre at its own time: moves = [(i, t_go, (x, y), dur)]. The card stays behind with empty dashed slots.
    (x, y) = the card's centre; .part_rect(i) = part i at rest. ProjectCard(x, y, w, h, t_in, cut_t, part_t, cols, rows,
    moves, title='', sub='', band=170)"""
    z = 32

    def __init__(self, x, y, w, h, t_in, cut_t, part_t, cols, rows, moves=(), title="", sub="", band=170.0, size=84,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.cut_t, self.part_t = x, y, w, h, cut_t, part_t
        self.cols, self.rows, self.title, self.sub, self.band, self.size = cols, rows, title, sub, band, size
        self.moves = {i: (tg, xy, d) for (i, tg, xy, d) in moves}
        self.R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
        self.A = skia.Rect.MakeLTRB(self.R.left() + 40, self.R.top() + band, self.R.right() - 40, self.R.bottom() - 40)

    def part_rect(self, i):
        pw, ph = self.A.width() / self.cols, self.A.height() / self.rows
        c_, r_ = i % self.cols, i // self.cols
        return skia.Rect.MakeXYWH(self.A.left() + c_ * pw, self.A.top() + r_ * ph, pw, ph)

    def bounds(self, res):
        xs = [self.R.left(), self.R.right()] + [xy[0] for (_, xy, _) in self.moves.values()]
        ys = [self.R.top(), self.R.bottom()] + [xy[1] for (_, xy, _) in self.moves.values()]
        return skia.Rect.MakeLTRB(min(xs) - 500, min(ys) - 500, max(xs) + 500, max(ys) + 500)

    def cues(self):
        if not self.sfx:
            return []
        out = [("pencil", self.cut_t, 0.5, {}), ("tear", self.part_t, 0.35, {})]
        for tg in sorted({round(tg, 2) for (tg, _, _) in self.moves.values()}):
            out.append(("slide", tg, 0.4, {}))
        return out

    def _texts(self):
        L = self.R.left() + 70
        out = []
        if self.title:
            out.append((self.title, self.size, "cond", L, self.R.top() + self.band * 0.62, INK, 0.05))
        if self.sub:
            out.append((self.sub, 76, "cond", self.R.right() - 70, self.R.top() + self.band * 0.62, MUTE, 0.04))
        return out

    def texts_for_check(self, res, t=None):
        out = []
        for (s, sz, f, x0, yb, _, tr) in self._texts():
            w = kit.text_width(res, s, sz, f, tr)
            cx_ = x0 + w / 2 if x0 < self.x else x0 - w / 2
            out.append((s, sz, f, (cx_, yb)))
        return out

    def _part(self, c, P, a, lift, k):
        c.drawRect(P.makeOffset(10 + 16 * lift, 14 + 22 * lift), paint((40, 28, 16), (0.22 + 0.12 * lift) * a, blur=10 + 10 * lift))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), P, 900.0, pp, off=(P.left(), P.top()))
        c.drawRect(P, paint((120, 106, 86), 0.85 * a, stroke=4))
        for j in range(3):                                            # grey rows: the work printed on the part
            yy = P.top() + P.height() * (0.30 + 0.22 * j)
            ln = P.width() * (0.50 + 0.30 * _hash(k * 3.1 + j))
            c.drawRoundRect(skia.Rect.MakeXYWH(P.left() + P.width() * 0.14, yy - 9, ln * 0.8, 18), 6, 6,
                            paint((196, 188, 172), 0.9 * a))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        draw_card(c, self.R, a)
        for (s_, sz, f, x0, yb, rgb, tr) in self._texts():
            draw_text(c, res, s_, x0, yb, sz, f, rgb, a, tr, "left" if x0 < self.x else "right")
        c.drawLine(self.R.left() + 40, self.R.top() + self.band - 30, self.R.right() - 40, self.R.top() + self.band - 30,
                   paint((176, 164, 142), 0.6 * a, stroke=3))
        n = self.cols * self.rows
        sep = ease_out_cubic(ramp(t, self.part_t, 0.35))
        dp = paint((186, 174, 152), 0.8 * a, stroke=4); dp.setPathEffect(skia.DashPathEffect.Make([18, 12], 0))
        for i in range(n):                                            # the slots (seen once a part has left)
            c.drawRect(self.part_rect(i).makeInset(14, 14), dp)
        for i in range(n):
            P = self.part_rect(i)
            mv = self.moves.get(i)
            u = ease_in_out(ramp(t, mv[0], mv[2])) if mv else 0.0
            ins = 14 * sep
            P = P.makeInset(ins, ins)
            if u > 0:
                dx, dy = mv[1][0] - P.centerX(), mv[1][1] - P.centerY()
                P = P.makeOffset(dx * u, dy * u)
            lift = sep * (1 - u) + math.sin(math.pi * u) * 1.5
            self._part(c, P, a, lift, i)
        # the scissors line: coral dashes run along every cut, then fade as the parts separate
        cu = ramp(t, self.cut_t, 0.6)
        if cu > 0 and sep < 1:
            cuts = []
            for c_ in range(1, self.cols):
                xx = self.A.left() + c_ * self.A.width() / self.cols
                cuts.append(((xx, self.A.top() - 20), (xx, self.A.bottom() + 20)))
            for r_ in range(1, self.rows):
                yy = self.A.top() + r_ * self.A.height() / self.rows
                cuts.append(((self.A.left() - 20, yy), (self.A.right() + 20, yy)))
            m = len(cuts)
            sp = paint(ACCENT, a * (1 - sep), stroke=8); sp.setPathEffect(skia.DashPathEffect.Make([26, 16], 0))
            for k, ((x0, y0), (x1, y1)) in enumerate(cuts):
                v = clamp(cu * m - k)
                if v > 0:
                    c.drawLine(x0, y0, x0 + (x1 - x0) * v, y0 + (y1 - y0) * v, sp)


class PunchCard(Item):
    """A GENERIC punched card (an illustration of an old computer system): a cream card with a cut corner, faint printed
    column marks (no characters), rectangular holes punched one by one from punch_t (n holes, `step` s apart, sound
    'tick'), a coral edge lit as the last hole is punched. (x, y) = centre. PunchCard(x, y, w, h, t_in, punch_t, n=24,
    step=0.05, seed=3)"""
    z = 30
    COLS, ROWS = 40, 12

    def __init__(self, x, y, w, h, t_in, punch_t, n=24, step=0.05, seed=3, rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.punch_t, self.step, self.rot = x, y, w, h, punch_t, step, rot
        rng = np.random.default_rng(seed)
        cols = sorted(rng.choice(self.COLS, size=n, replace=False))
        self.holes = [(int(c_), int(rng.integers(0, self.ROWS))) for c_ in cols]

    def bounds(self, res):
        m = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - m, self.y - m, 2 * m, 2 * m)

    def cues(self):
        return [("tick", self.punch_t + k * self.step, 0.12, {}) for k in range(len(self.holes))] if self.sfx else []

    def _cell(self, c_, r_):
        mx, my = self.w * 0.06, self.h * 0.12
        cw, ch = (self.w - 2 * mx) / self.COLS, (self.h - 2 * my) / self.ROWS
        return -self.w / 2 + mx + (c_ + 0.5) * cw, -self.h / 2 + my + (r_ + 0.5) * ch, cw, ch

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        w, h = self.w, self.h
        k = self.h * 0.16
        body = _ppath([(-w / 2 + k, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2), (-w / 2, -h / 2 + k)])
        n_now = int((t - self.punch_t) / self.step) + 1 if t >= self.punch_t else 0
        n_now = min(n_now, len(self.holes))
        for (c_, r_) in self.holes[:n_now]:
            cx_, cy_, cw, ch = self._cell(c_, r_)
            hp = skia.Path(); hp.addRect(skia.Rect.MakeXYWH(cx_ - cw * 0.34, cy_ - ch * 0.42, cw * 0.68, ch * 0.84))
            body = skia.Op(body, hp, skia.PathOp.kDifference_PathOp)
        c.drawPath(_xf(body, skia.Matrix.Translate(16, 22)), paint((40, 28, 16), 0.26 * a, blur=14))
        c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), paint((240, 230, 206), a))
        for r_ in range(self.ROWS):                                   # faint printed column marks (no characters)
            for c_ in range(0, self.COLS):
                cx_, cy_, cw, ch = self._cell(c_, r_)
                c.drawRect(skia.Rect.MakeXYWH(cx_ - cw * 0.16, cy_ - ch * 0.10, cw * 0.32, ch * 0.20), paint((206, 196, 176), 0.8 * a))
        c.restore()
        c.drawPath(body, paint((150, 136, 112), 0.8 * a, stroke=4))
        for (c_, r_) in self.holes[:n_now]:                              # the felt / card below shows through, in shadow
            cx_, cy_, cw, ch = self._cell(c_, r_)
            H_ = skia.Rect.MakeXYWH(cx_ - cw * 0.34, cy_ - ch * 0.42, cw * 0.68, ch * 0.84)
            c.drawRect(H_, paint((150, 136, 112), 0.85 * a))
            c.drawLine(H_.left(), H_.top() + 3, H_.right(), H_.top() + 3, paint((70, 54, 40), 0.5 * a, stroke=6))
        if n_now >= len(self.holes) and self.holes:
            v = ramp(t, self.punch_t + self.step * len(self.holes), 0.3)
            c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2 + k, 26, h - k), paint(ACCENT, a * v))
        c.restore()


class PaperBars(Item):
    """Paper BARS on ONE scale standing on a base line (a picture: the figures land separately, at once): bars =
    [(x, value, t, fill)] with fill 'paper' or 'accent', each `w` wide, unit = world px per unit of value; each bar is laid
    out as a pale dashed outline from t_in and grows up from the base at its t (0.55 s, sound 'slide'). base = (x0, x1)
    of the base line. line = (value, x0, x1): a printed dashed rule at that value (from t_in), lit coral at line_t.
    .top(i) = bar i's top y. PaperBars(base_y, bars, w, unit, t_in, base=(x0, x1), line=None, line_t=None)"""
    z = 28

    def __init__(self, base_y, bars, w, unit, t_in, base=None, line=None, line_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.by, self.bars, self.w, self.unit, self.line, self.line_t = base_y, list(bars), w, unit, line, line_t
        xs = [b[0] for b in self.bars]
        self.base = base or (min(xs) - w, max(xs) + w)

    def top(self, i):
        return self.by - self.bars[i][1] * self.unit

    def bounds(self, res):
        hmax = max([b[1] for b in self.bars] + [self.line[0] if self.line else 0]) * self.unit
        x0 = min(self.base[0], self.line[1] if self.line else self.base[0])
        x1 = max(self.base[1], self.line[2] if self.line else self.base[1])
        return skia.Rect.MakeLTRB(x0 - 300, self.by - hmax - 400, x1 + 300, self.by + 300)

    def cues(self):
        return [("slide", b[2], 0.35, {}) for b in self.bars] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        if self.line:
            v_, lx0, lx1 = self.line
            ly = self.by - v_ * self.unit
            lv = ramp(t, self.line_t, 0.3) if self.line_t is not None else 0.0
            lp = paint(_mix((150, 136, 112), ACCENT, lv), (0.85 + 0.15 * lv) * a, stroke=6 + 4 * lv)
            lp.setPathEffect(skia.DashPathEffect.Make([30, 18], 0))
            c.drawLine(lx0, ly, lx1, ly, lp)
        c.drawLine(self.base[0], self.by, self.base[1], self.by, paint((120, 110, 96), 0.8 * a, stroke=6))
        for (x, v, tt, fill) in self.bars:
            u = ease_out_cubic(ramp(t, tt, 0.55))
            full = skia.Rect.MakeLTRB(x - self.w / 2, self.by - v * self.unit, x + self.w / 2, self.by)
            if u < 1:
                dp = paint((190, 180, 162), 0.8 * a, stroke=4); dp.setPathEffect(skia.DashPathEffect.Make([18, 14], 0))
                c.drawRect(full, dp)
            if u <= 0:
                continue
            R = skia.Rect.MakeLTRB(full.left(), self.by - v * self.unit * u, full.right(), self.by)
            c.drawRect(R.makeOffset(16, 20), paint((40, 28, 16), 0.26 * a, blur=14))
            if fill == "accent":
                c.drawRect(R, paint(ACCENT, a))
                c.drawRect(R, paint(ACCENT_DEEP, 0.8 * a, stroke=4))
            else:
                pp = skia.Paint(); pp.setAlphaf(a)
                _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
                c.drawRect(R, paint((96, 84, 70), 0.8 * a, stroke=4))


class ShareStrip(Item):
    """A paper STRIP standing for a whole (100%), w x h, lying flat; a coral SLIP covering `frac` of it from the left
    is set down at slip_t (it drops from above, a small lift; sound 'drop'); before it, a pale dashed outline shows where
    it lands. (x, y) = the strip's LEFT end, vertical centre. ShareStrip(x, y, w, h, t_in, frac, slip_t)"""
    z = 28

    def __init__(self, x, y, w, h, t_in, frac, slip_t, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.frac, self.slip_t = x, y, w, h, frac, slip_t

    def slip_right(self):
        return self.x + self.w * self.frac

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - self.h - 400, self.w + 600, self.h * 2 + 800)

    def cues(self):
        return [("drop", self.slip_t, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x, self.y - self.h / 2, self.w, self.h)
        draw_card(c, R, a)
        for k in range(1, 10):                                        # faint tenths printed along it
            xx = self.x + self.w * k / 10
            c.drawLine(xx, R.top() + 10, xx, R.top() + 34, paint((176, 164, 142), 0.7 * a, stroke=3))
        S = skia.Rect.MakeXYWH(self.x, self.y - self.h / 2, self.w * self.frac, self.h)
        u = ramp(t, self.slip_t, 0.35)
        if u <= 0:
            dp = paint((214, 140, 120), 0.9 * a, stroke=5); dp.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
            c.drawRect(S.makeInset(4, 4), dp)
            return
        dy = -120 * (1 - ease_out_back(u, 1.6)) if u < 1 else 0.0
        S2 = S.makeOffset(0, dy)
        c.drawRect(S2.makeOffset(12, 16 + 20 * (1 - u)), paint((60, 24, 12), 0.30 * a, blur=10))
        c.drawRect(S2, paint(ACCENT, a))
        c.drawRect(S2, paint(ACCENT_DEEP, 0.8 * a, stroke=4))


class SliceDisc(Item):
    """A paper DISC cut into n slices along dashed lines (a picture: a whole cut into shares, no figure); at spread_t
    the slices move apart radially by `spread` world px (eased, sound 'slide') and stay so. (x, y) = centre.
    SliceDisc(x, y, r, t_in, n, spread_t, spread=60)"""
    z = 30

    def __init__(self, x, y, r, t_in, n, spread_t, spread=60.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.n, self.spread_t, self.spread = x, y, r, n, spread_t, spread

    def bounds(self, res):
        R = self.r + self.spread + 200
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("slide", self.spread_t, 0.4, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.spread_t, 0.6))
        sw = 360.0 / self.n
        for k in range(self.n):
            a0 = -90 + k * sw
            am = math.radians(a0 + sw / 2)
            d = self.spread * u * (0.85 + 0.3 * _hash(k * 5.7))
            dx, dy = math.cos(am) * d, math.sin(am) * d
            p = skia.Path(); p.moveTo(self.x, self.y)
            p.arcTo(skia.Rect.MakeXYWH(self.x - self.r, self.y - self.r, 2 * self.r, 2 * self.r), a0, sw, False); p.close()
            p = _xf(p, skia.Matrix.Translate(dx, dy))
            c.drawPath(_xf(p, skia.Matrix.Translate(12 + 14 * u, 18 + 18 * u)), paint((40, 28, 16), 0.26 * a, blur=12 + 8 * u))
            c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
            pp = skia.Paint(); pp.setAlphaf(a)
            _tile(c, paper_tex(), skia.Rect.MakeXYWH(self.x - self.r - 200, self.y - self.r - 200, 2 * self.r + 400,
                                                     2 * self.r + 400), 900.0, pp, off=(self.x, self.y))
            c.restore()
            ep = paint((120, 106, 86), 0.85 * a, stroke=4)
            if u < 0.05:
                ep.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
            c.drawPath(p, ep)


class OptionCert(Item):
    """A GENERIC option certificate (a recreation: an example, no real design): a double printed border, a title and a
    sub line (top left), a small footer (top right), a row label over a ruled price box (the price lands in it: the
    chapter draws it and anything right of the box), an empty seal ring, and a strip of perforated vesting tabs hanging
    below the card; tab k tears away at tear_t + k * step (it drops a little, tilts and turns coral: that year's part
    vests). (x, y) = the card's centre (without the tabs); laid out for h about 700. .box() = the price box (world rect).
    OptionCert(x, y, w, h, t_in, tear_t, title, sub, label, tabs, foot, step=0.16, tab_h=130, drop=40)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, tear_t, title, sub, label, tabs, foot, step=0.16, tab_h=130.0, drop=40.0,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.tear_t, self.step, self.tab_h = x, y, w, h, tear_t, step, tab_h
        self.title, self.sub, self.label, self.tabs, self.foot, self.drop = title, sub, label, list(tabs), foot, drop
        self.R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)

    def box(self):
        return skia.Rect.MakeLTRB(self.R.left() + 110, self.R.top() + 365, self.R.left() + 710, self.R.bottom() - 115)

    def tab_rect(self, k):
        n = len(self.tabs)
        tw = (self.w - 120) / n
        return skia.Rect.MakeXYWH(self.R.left() + 60 + k * tw, self.R.bottom(), tw, self.tab_h)

    def bounds(self, res):
        return self.R.makeOutset(400, 500)

    def cues(self):
        return [("tear", self.tear_t + k * self.step, 0.2, {}) for k in range(len(self.tabs))] if self.sfx else []

    def _texts(self, res):
        L = self.R.left() + 110
        B = self.box()
        fw = kit.text_width(res, self.foot, 66, "mono", 0.04)
        return [(self.title, 100, "cond", L, self.R.top() + 150, INK, 0.06),
                (self.sub, 80, "cond", L, self.R.top() + 245, MUTE, 0.05),
                (self.label, 76, "cond", L, B.top() - 30, MUTE, 0.05),
                (self.foot, 66, "mono", self.R.right() - 110 - fw, self.R.top() + 140, MUTE, 0.04)]

    def texts_for_check(self, res, t=None):
        out = [(s, sz, f, (x0 + kit.text_width(res, s, sz, f, tr) / 2, yb)) for (s, sz, f, x0, yb, _, tr) in self._texts(res)]
        for k, s in enumerate(self.tabs):
            R = self._tab_at(k, t if t is not None else 0.0)
            out.append((s, 70, "cond", (R.centerX(), R.centerY() + 24)))
        return out

    def _tab_at(self, k, t):
        R = self.tab_rect(k)
        u = ease_out_cubic(ramp(t, self.tear_t + k * self.step, 0.35))
        return R.makeOffset(0, self.drop * u)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = self.R
        for k, s in enumerate(self.tabs):                             # the tabs (under the card's edge)
            u = ease_out_cubic(ramp(t, self.tear_t + k * self.step, 0.35))
            T = self._tab_at(k, t)
            c.save(); c.translate(T.centerX(), T.top()); c.rotate((-4 + 8 * _hash(k * 3.3)) * u); c.translate(-T.centerX(), -T.top())
            c.drawRect(T.makeOffset(10, 14 + 10 * u), paint((40, 28, 16), (0.2 + 0.1 * u) * a, blur=10))
            v = ramp(t, self.tear_t + k * self.step, 0.25)
            if v < 1:
                pp = skia.Paint(); pp.setAlphaf(a)
                _tile(c, paper_tex(), T, 900.0, pp, off=(T.left(), T.top()))
            if v > 0:
                c.drawRect(T, paint(ACCENT, a * v))
            c.drawRect(T, paint((120, 106, 86), 0.8 * a, stroke=3))
            draw_text(c, res, s, T.centerX(), T.centerY() + 24, 70, "cond", _mix(INK, (255, 248, 240), u), a, 0.04, "center")
            c.restore()
        draw_card(c, R, a)
        c.drawRect(R.makeInset(34, 34), paint((150, 128, 96), 0.85 * a, stroke=6))
        c.drawRect(R.makeInset(52, 52), paint((176, 156, 122), 0.7 * a, stroke=3))
        for (cx_, cy_) in ((R.left() + 52, R.top() + 52), (R.right() - 52, R.top() + 52), (R.left() + 52, R.bottom() - 52),
                           (R.right() - 52, R.bottom() - 52)):
            c.drawCircle(cx_, cy_, 16, paint((176, 156, 122), 0.8 * a))
        B = self.box()
        c.drawRect(B, paint((232, 222, 200), a))
        c.drawRect(B, paint((150, 136, 112), 0.7 * a, stroke=4))
        sx_, sy_ = R.right() - 250, R.top() + 330                     # an empty seal ring (no design)
        c.drawCircle(sx_, sy_, 120, paint((176, 156, 122), 0.7 * a, stroke=6))
        c.drawCircle(sx_, sy_, 94, paint((196, 180, 150), 0.6 * a, stroke=3))
        pdash = paint((150, 136, 112), 0.8 * a, stroke=4); pdash.setPathEffect(skia.DashPathEffect.Make([10, 10], 0))
        c.drawLine(R.left() + 50, R.bottom() - 2, R.right() - 50, R.bottom() - 2, pdash)
        for (s_, sz, f, x0, yb, rgb, tr) in self._texts(res):
            draw_text(c, res, s_, x0, yb, sz, f, rgb, a, tr, "left")


class Ledger(Item):
    """An account LEDGER seen from above (an illustration: grey figure rows, no real numbers): closed (a cloth cover
    with a printed label) until open_t, when the cover turns over on the spine to show two ruled pages; index TABS along
    the right page's edge slide out one by one (tabs = [(text, t)]). (x, y) = the spine's centre; each page pw x ph.
    Ledger(x, y, pw, ph, t_in, open_t, tabs=(), cover='LEDGER')"""
    z = 26

    def __init__(self, x, y, pw, ph, t_in, open_t, tabs=(), cover="LEDGER", t_out=None, z=None, sfx=True, cover_scale=1.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.pw, self.ph, self.open_t, self.tabs, self.cover = x, y, pw, ph, open_t, list(tabs), cover
        self.cs = cover_scale             # (stage 4) the cover's paper label and type scaled (6D's small copy); 1 = 5B

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.pw - 300, self.y - self.ph / 2 - 300, 2 * self.pw + 700, self.ph + 600)

    def cues(self):
        if not self.sfx:
            return []
        return [("slide", self.open_t, 0.4, {})] + [("pop", tt, 0.2, {}) for (_, tt) in self.tabs]

    def tab_rect(self, k, t=None):
        n = max(1, len(self.tabs))
        th = min(150.0, (self.ph - 200) / n - 30)
        y0 = self.y - self.ph / 2 + 100 + k * (th + 30)
        u = ease_out_cubic(ramp(t, self.tabs[k][1], 0.3)) if t is not None else 1.0
        return skia.Rect.MakeXYWH(self.x + self.pw - 40 + 150 * u - 150 + 40, y0, 150, th)

    def texts_for_check(self, res, t=None):
        out = []
        if t is not None and t < self.open_t + 0.6:
            return [(self.cover, 96 * self.cs, "cond", (self.x + self.pw / 2, self.y + 34 * self.cs))] if self.cover else []
        for k, (s, tt) in enumerate(self.tabs):
            if t is not None and t < tt + 0.3:
                continue
            R = self.tab_rect(k, t)
            out.append((s, 76, "cond", (R.centerX() + 20, R.centerY() + 27)))
        return out

    def _page(self, c, R, a, right):
        c.drawRect(R, paint((246, 240, 226), a))
        pp = skia.Paint(); pp.setAlphaf(a * 0.6)
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        g = _vgrad(R.left() if right else R.right(), 0, (R.left() + 90) if right else (R.right() - 90), 0,
                   [(60, 44, 30, 0.22), (60, 44, 30, 0.0)], None, a)
        c.drawRect(R, g)
        rows = 14
        for j in range(rows):                                       # ruled rows; grey figure bars in the money column
            yy = R.top() + 120 + j * (R.height() - 180) / rows
            c.drawLine(R.left() + 50, yy, R.right() - 50, yy, paint((196, 186, 170), 0.8 * a, stroke=2))
            ln = R.width() * (0.18 + 0.22 * _hash(j * 2.7 + (9 if right else 0)))
            c.drawRoundRect(skia.Rect.MakeXYWH(R.left() + 80, yy - 34, ln, 16), 6, 6, paint((200, 192, 176), 0.9 * a))
            c.drawRoundRect(skia.Rect.MakeXYWH(R.right() - 80 - 170 * (0.6 + 0.4 * _hash(j * 1.9 + right)), yy - 34,
                                               170 * (0.6 + 0.4 * _hash(j * 1.9 + right)), 16), 6, 6, paint((186, 178, 162), 0.9 * a))
        c.drawLine(R.right() - 300, R.top() + 60, R.right() - 300, R.bottom() - 40, paint((214, 160, 140), 0.7 * a, stroke=3))
        c.drawRect(R, paint((150, 136, 112), 0.6 * a, stroke=3))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, pw, ph = self.x, self.y, self.pw, self.ph
        u = ease_in_out(ramp(t, self.open_t, 0.7))
        RL = skia.Rect.MakeXYWH(x - pw, y - ph / 2, pw, ph)
        RR = skia.Rect.MakeXYWH(x, y - ph / 2, pw, ph)
        shadow_R = skia.Rect.MakeLTRB(x - pw * u, y - ph / 2, x + pw, y + ph / 2)
        c.drawRect(shadow_R.makeOffset(18, 26), paint((40, 28, 16), 0.30 * a, blur=18))
        for k, (s, tt) in enumerate(self.tabs):                        # the index tabs, under the right page's edge
            if u < 0.5 or t < tt:
                continue
            T = self.tab_rect(k, t)
            c.drawRect(T.makeOffset(8, 12), paint((40, 28, 16), 0.22 * a, blur=8))
            c.drawRect(T, paint(_mix(PAPER, ACCENT, ramp(t, tt + 0.1, 0.25)), a))
            c.drawRect(T, paint((120, 106, 86), 0.8 * a, stroke=3))
            draw_text(c, res, s, T.centerX() + 20, T.centerY() + 27, 76, "cond", (255, 248, 240), a * ramp(t, tt + 0.1, 0.25),
                      0.04, "center")
        self._page(c, RR, a, True)
        k_ = math.cos(u * math.pi)                                    # the cover's projected width (1 closed .. -1 open)
        if k_ > 0:                                                    # the cover still lies over the right page
            C = skia.Rect.MakeLTRB(x, y - ph / 2 - 10, x + (pw + 10) * k_, y + ph / 2 + 10)
            c.drawRect(C.makeOffset(10, 14), paint((20, 16, 12), 0.3 * a, blur=10))
            c.drawRect(C, paint((92, 74, 60), a))
            c.drawRect(C.makeInset(30 * k_, 30), paint((150, 122, 90), 0.7 * a, stroke=4))
            if k_ > 0.6:
                c.save(); c.translate(x, 0); c.scale(k_, 1.0); c.translate(-x, 0)
                cs = self.cs
                L_ = skia.Rect.MakeXYWH(x + pw / 2 - 330 * cs, y - 90 * cs, 660 * cs, 180 * cs)
                c.drawRect(L_, paint((236, 226, 204), a))
                draw_text(c, res, self.cover, x + pw / 2, y + 34 * cs, 96 * cs, "cond", INK, a, 0.08, "center")
                c.restore()
        else:                                                         # the left page (the cover's inside) opens out
            Lp = skia.Rect.MakeLTRB(x - pw * (-k_), y - ph / 2, x, y + ph / 2)
            c.save(); c.translate(x, 0); c.scale(-k_, 1.0); c.translate(-x, 0)
            self._page(c, RL, a, False)
            c.restore()
            c.drawRect(Lp, paint((60, 44, 30), 0.25 * a * (1 + k_)))
        c.drawLine(x, y - ph / 2, x, y + ph / 2, paint((120, 100, 80), 0.8 * a, stroke=6))


class Ticket(Item):
    """A paper TICKET with a perforated stub (an illustration): rows of text on its body (pale until lit) and, at
    punch_t, a round hole punched through the stub (a coral ring flashes round it; sound 'tick'). rows = [(text, size,
    font, rgb, lit_t, y)] with y = the baseline from the top, left-aligned 90 px in. (x, y) = centre.
    Ticket(x, y, w, h, t_in, punch_t, rows, stub=260)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, punch_t, rows, stub=260.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.punch_t, self.rows, self.stub = x, y, w, h, punch_t, list(rows), stub
        self.R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)

    def bounds(self, res):
        return self.R.makeOutset(300, 300)

    def cues(self):
        return [("tick", self.punch_t, 0.2, {})] + [("pop", r[4], 0.2, {}) for r in self.rows if r[4] is not None] \
            if self.sfx else []

    def hole_xy(self):
        return self.R.right() - self.stub / 2, self.y

    def texts_for_check(self, res, t=None):
        L = self.R.left() + 90
        return [(s, sz, f, (L + kit.text_width(res, s, sz, f, 0.04) / 2, self.R.top() + yb)) for (s, sz, f, rgb, lt, yb)
                in self.rows if (t is None or lt is None or t >= lt)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = self.R
        r_ = 40.0
        P = skia.Path(); P.addRect(R)
        for cy_ in (R.top(), R.bottom()):                             # notches at the perforation
            q = skia.Path(); q.addCircle(R.right() - self.stub, cy_, r_)
            P = skia.Op(P, q, skia.PathOp.kDifference_PathOp)
        hx, hy = self.hole_xy()
        pu = t >= self.punch_t
        if pu:
            q = skia.Path(); q.addCircle(hx, hy, 70)
            P = skia.Op(P, q, skia.PathOp.kDifference_PathOp)
        c.drawPath(_xf(P, skia.Matrix.Translate(16, 22)), paint((40, 28, 16), 0.26 * a, blur=14))
        c.save(); c.clipPath(P, skia.ClipOp.kIntersect, True)
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        c.restore()
        c.drawPath(P, paint((150, 136, 112), 0.8 * a, stroke=4))
        dp = paint((150, 136, 112), 0.8 * a, stroke=4); dp.setPathEffect(skia.DashPathEffect.Make([12, 12], 0))
        c.drawLine(R.right() - self.stub, R.top() + r_, R.right() - self.stub, R.bottom() - r_, dp)
        c.drawRect(skia.Rect.MakeXYWH(R.left(), R.top(), 30, R.height()), paint(ACCENT, a * ramp(t, self.punch_t, 0.3)))
        if pu:
            c.drawCircle(hx, hy, 70, paint((120, 104, 84), 0.7 * a, stroke=4))
            u = ramp(t, self.punch_t, 0.6)
            if u < 1:
                c.drawCircle(hx, hy, 70 + 90 * ease_out_cubic(u), paint(ACCENT, 0.8 * (1 - u) * a, stroke=10))
        else:
            c.drawCircle(hx, hy, 70, paint((196, 186, 168), 0.8 * a, stroke=4))
        L = R.left() + 90
        for (s_, sz, f, rgb, lt, yb) in self.rows:
            v = ramp(t, lt, 0.3) if lt is not None else 1.0
            if v > 0:
                draw_text(c, res, s_, L, R.top() + yb, sz, f, rgb, a * v, 0.04, "left")


class RangeScale(Item):
    """A vertical paper RULER of prices: values axis[0]..axis[1] upward from y_bot (unit world px per unit), a tick
    every unit and a label every 5 (cond 76, left of the ruler: '$30' ...), a coral dashed line at `mark` drawn across at
    mark_t, and a paper range SLIP from lo to hi set down beside the ruler at slip_t (it drops in; sound 'drop').
    (x, y_bot) = the ruler's left edge at axis[0]. .y_of(v). RangeScale(x, y_bot, unit, t_in, axis=(30, 52), mark=34,
    mark_t=None, lo=0, hi=0, slip_t=None, mark_w=700)"""
    z = 28

    def __init__(self, x, y_bot, unit, t_in, axis=(30, 52), mark=34.0, mark_t=None, lo=0.0, hi=0.0, slip_t=None,
                 mark_w=700.0, t_out=None, z=None, sfx=True, slip_cx=None, slip_w=170.0):
        super().__init__(t_in, t_out, z, sfx)
        self.slip_cx, self.slip_w = slip_cx, slip_w      # the slip's centre x (default: just right of the ruler) and width
        self.x, self.yb, self.unit, self.axis, self.mark, self.mark_t = x, y_bot, unit, axis, mark, mark_t
        self.lo, self.hi, self.slip_t, self.mark_w = lo, hi, slip_t, mark_w

    def y_of(self, v):
        return self.yb - (v - self.axis[0]) * self.unit

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 400, self.y_of(self.axis[1]) - 300, self.x + self.mark_w + 400, self.yb + 300)

    def cues(self):
        return [("drop", self.slip_t, 0.3, {})] if (self.sfx and self.slip_t is not None) else []

    def texts_for_check(self, res, t=None):
        out = []
        for v in range(self.axis[0], self.axis[1] + 1):
            if v % 5 == 0:
                s = f"${v}"
                out.append((s, 76, "cond", (self.x - 40 - kit.text_width(res, s, 76, "cond", 0.02) / 2, self.y_of(v) + 26)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        top = self.y_of(self.axis[1])
        RW = 120.0
        R = skia.Rect.MakeLTRB(self.x, top - 30, self.x + RW, self.yb + 30)
        draw_card(c, R, a)
        for v in range(self.axis[0], self.axis[1] + 1):
            yy = self.y_of(v)
            ln = 70 if v % 5 == 0 else 34
            c.drawLine(self.x, yy, self.x + ln, yy, paint((96, 84, 70), 0.9 * a, stroke=5 if v % 5 == 0 else 3))
            if v % 5 == 0:
                draw_text(c, res, f"${v}", self.x - 40, yy + 26, 76, "cond", MUTE, a, 0.02, "right")
        mv = ease_out_cubic(ramp(t, self.mark_t, 0.4)) if self.mark_t is not None else 1.0
        if mv > 0:
            my = self.y_of(self.mark)
            mp = paint(ACCENT, a, stroke=8); mp.setPathEffect(skia.DashPathEffect.Make([28, 16], 0))
            c.drawLine(self.x, my, self.x + self.mark_w * mv, my, mp)
        if self.slip_t is not None:
            u = ramp(t, self.slip_t, 0.35)
            scx = self.slip_cx if self.slip_cx is not None else self.x + RW + 60 + self.slip_w / 2
            S = skia.Rect.MakeLTRB(scx - self.slip_w / 2, self.y_of(self.hi), scx + self.slip_w / 2, self.y_of(self.lo))
            if u <= 0:
                dp = paint((190, 180, 162), 0.8 * a, stroke=4); dp.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
                c.drawRect(S, dp)
            else:
                dy = -110 * (1 - ease_out_back(u, 1.6)) if u < 1 else 0.0
                S2 = S.makeOffset(0, dy)
                c.drawRect(S2.makeOffset(12, 18), paint((40, 28, 16), 0.28 * a, blur=12))
                pp = skia.Paint(); pp.setAlphaf(a)
                _tile(c, paper_tex(), S2, 900.0, pp, off=(S2.left(), S2.top()))
                c.drawRect(S2, paint((96, 84, 70), 0.85 * a, stroke=4))
                for yy in (S2.top(), S2.bottom()):
                    c.drawLine(S2.left() - 30, yy, S2.right() + 30, yy, paint(INK, 0.9 * a, stroke=6))


class TileGrid(Item):
    """cols x rows paper SQUARES (one square = a stated share), laid out cream; at sweep_t squares 0..lit-1 turn coral
    in reading order over dur (sound 'ticks'); the rest stay cream. (x, y) = top-left. .rect() = the whole grid.
    TileGrid(x, y, cols, rows, sq, gap, t_in, lit, sweep_t, dur=0.6)"""
    z = 28

    def __init__(self, x, y, cols, rows, sq, gap, t_in, lit, sweep_t, dur=0.6, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.rows, self.sq, self.gap = x, y, cols, rows, sq, gap
        self.lit, self.sweep_t, self.dur = lit, sweep_t, dur

    def rect(self):
        return skia.Rect.MakeXYWH(self.x, self.y, self.cols * (self.sq + self.gap) - self.gap,
                                  self.rows * (self.sq + self.gap) - self.gap)

    def cell(self, i):
        c_, r_ = i % self.cols, i // self.cols
        return skia.Rect.MakeXYWH(self.x + c_ * (self.sq + self.gap), self.y + r_ * (self.sq + self.gap), self.sq, self.sq)

    def bounds(self, res):
        return self.rect().makeOutset(300, 300)

    def cues(self):
        return [("ticks", self.sweep_t, 0.3, {"dur": self.dur})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        n = self.cols * self.rows
        for i in range(n):
            R = self.cell(i)
            v = ramp(t, self.sweep_t + self.dur * i / max(1, self.lit), 0.12) if i < self.lit else 0.0
            c.drawRect(R.makeOffset(8, 11), paint((40, 28, 16), 0.22 * a, blur=7))
            if v < 1:
                pp = skia.Paint(); pp.setAlphaf(a)
                _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
            if v > 0:
                c.drawRect(R, paint(ACCENT, a * v))
            c.drawRect(R, paint(_mix((150, 136, 112), ACCENT_DEEP, v), 0.8 * a, stroke=3))


class PrintPage(PhrasePage):
    """PhrasePage whose lines can wait as grey rows until their time: show = {line_index: t} (that line prints in,
    left to right, over 0.35 s; before it, a grey row holds its place). Everything else as PhrasePage (a RECREATION
    quoting only published words)."""

    def __init__(self, x, y, w, h, t_in, lines, show=None, **k):
        super().__init__(x, y, w, h, t_in, lines, **k)
        self.show = dict(show or {})

    def texts_for_check(self, res, t=None):
        out = super().texts_for_check(res)
        if t is None:
            return out
        hidden = {self.lines[i] for (i, ts) in self.show.items() if t < ts + 0.35}
        return [o for o in out if o[0] not in hidden]

    def cues(self):
        base = super().cues()
        return base + ([("pencil", ts, 0.3, {}) for ts in self.show.values()] if self.sfx else [])

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        keep = self.lines
        shown = list(keep)
        partial = {}
        for (i, ts) in self.show.items():
            u = ramp(t, ts, 0.35)
            if u <= 0:
                shown[i] = None
            elif u < 1:
                partial[i] = u
        self.lines = shown
        try:
            self._draw_page(c, res, t, a)
        finally:
            self.lines = keep
        if partial:                                                   # the wipe: a cream band over the line's unprinted end
            c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
            L = self._L()
            for i, u in partial.items():
                yb = self.row_y(self.at + i)
                wl = kit.text_width(res, keep[i], self.size, self.font, 0.0)
                c.drawRect(skia.Rect.MakeLTRB(L + wl * u - 6, yb - self.size * 0.95, L + wl + 30, yb + self.size * 0.3),
                           paint((243, 236, 221), a))
            c.restore()


# ====================================================================== stage-4 items (chapter VI, the finale)

class RankFlags(Item):
    """A string of n paper PENNANTS (triangular flags) hanging from a line drawn from x to x + w at y (a picture of an
    order: the flags carry only their numbers), laid out pale; the LAST flag turns coral at lit_t with a small swing.
    RankFlags(x, y, w, n, t_in, lit_t, labels, size=90)"""
    z = 30

    def __init__(self, x, y, w, n, t_in, lit_t, labels, size=90.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.n, self.lit_t, self.labels, self.size = x, y, w, n, lit_t, list(labels), size

    def _geo(self, i):
        pitch = self.w / self.n
        fw = pitch * 0.72
        cx = self.x + pitch * (i + 0.5)
        return cx, fw, fw * 1.15

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 300, self.w + 400, self.w / self.n * 1.6 + 600)

    def cues(self):
        return [("pop", self.lit_t, 0.35, {})] if self.sfx else []

    def texts_for_check(self, res, t=None):
        out = []
        for i, s_ in enumerate(self.labels):
            cx, fw, fh = self._geo(i)
            out.append((s_, self.size, "fig", (cx, self.y + fh * 0.42)))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        sag = 26.0
        p = skia.Path(); p.moveTo(self.x - 60, self.y - 10); p.quadTo(self.x + self.w / 2, self.y + sag, self.x + self.w + 60, self.y - 10)
        c.drawPath(p, paint((120, 108, 90), 0.85 * a, stroke=6))
        for i, s_ in enumerate(self.labels):
            cx, fw, fh = self._geo(i)
            last = i == self.n - 1
            v = ramp(t, self.lit_t, 0.3) if last else 0.0
            sw = math.sin(max(0.0, t - self.lit_t) * 9.0) * math.exp(-max(0.0, t - self.lit_t) * 3.0) * 7.0 if last and t > self.lit_t else 0.0
            c.save(); c.translate(cx, self.y + sag * (1 - ((cx - self.x - self.w / 2) / (self.w / 2)) ** 2) * 0.8); c.rotate(sw)
            fp = skia.Path(); fp.moveTo(-fw / 2, 0); fp.lineTo(fw / 2, 0); fp.lineTo(0, fh); fp.close()
            c.drawPath(fp.makeOffset(12, 16) if hasattr(fp, "makeOffset") else fp, paint((40, 28, 16), 0.24 * a, blur=10))
            c.drawPath(fp, paint(_mix(PAPER, ACCENT, v), a))
            c.drawPath(fp, paint(_mix((176, 164, 142), ACCENT_DEEP, v), 0.8 * a, stroke=4))
            draw_text(c, res, s_, 0, fh * 0.42, self.size, "fig", _mix((176, 166, 148), (255, 248, 240), v), a, 0.0, "center")
            c.restore()


class GrowthSlider(Item):
    """A printed card with a SCALE (axis values, e.g. 0..4 %) and a slot along it (paper engineering): a printed marker
    for an earlier value (`mark`, pale until mark_t, then ink) and a paper SLIDER whose pull-tab sticks out at the card's
    right end; at slide_t it slides left along the slot until it covers lo..hi (turning coral as it lands).
    (x, y) = centre. .x_of(v) = the scale's x for value v. GrowthSlider(x, y, w, h, t_in, axis, mark, mark_t, lo, hi,
    slide_t, size=76)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, axis, mark, mark_t, lo, hi, slide_t, size=76.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.axis = x, y, w, h, list(axis)
        self.mark, self.mark_t, self.lo, self.hi, self.slide_t, self.size = mark, mark_t, lo, hi, slide_t, size

    def x_of(self, v):
        x0, x1 = self.x - self.w / 2 + 120, self.x + self.w / 2 - 160
        return x0 + (x1 - x0) * (v - self.axis[0]) / (self.axis[-1] - self.axis[0])

    def slot_y(self):
        return self.y + self.h * 0.06

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2.2, self.h * 2)

    def cues(self):
        return [("slide", self.slide_t, 0.4, {})] if self.sfx else []

    def texts_for_check(self, res, t=None):
        return [(f"{v}%", self.size, "cond", (self.x_of(v), self.slot_y() + 150 + self.size * 0.35)) for v in self.axis]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        draw_card(c, R, a)
        sy = self.slot_y()
        x0, x1 = self.x_of(self.axis[0]), self.x_of(self.axis[-1])
        S = skia.Rect.MakeLTRB(x0 - 40, sy - 32, R.right() + 1, sy + 32)                   # the slot, cut through the card
        c.drawRect(S, paint((96, 84, 66), 0.55 * a))
        c.drawRect(S.makeOffset(0, 6), paint((40, 28, 16), 0.25 * a, blur=6))
        for v in self.axis:                                                               # the printed scale under it
            xx = self.x_of(v)
            c.drawLine(xx, sy + 50, xx, sy + 96, paint(INK, 0.8 * a, stroke=5))
            draw_text(c, res, f"{v}%", xx, sy + 150 + self.size * 0.35, self.size, "cond", INK, a, 0.02, "center")
        for k in range(len(self.axis) - 1):
            for j in range(1, 4):
                xx = self.x_of(self.axis[k] + j / 4 * (self.axis[k + 1] - self.axis[k]))
                c.drawLine(xx, sy + 50, xx, sy + 72, paint(INK, 0.45 * a, stroke=3))
        c.drawLine(x0, sy + 50, x1, sy + 50, paint(INK, 0.7 * a, stroke=4))
        vm = ramp(t, self.mark_t, 0.3)                                                    # the earlier value: a printed mark
        xm = self.x_of(self.mark)
        mp = skia.Path(); mp.moveTo(xm, sy - 50); mp.lineTo(xm - 34, sy - 110); mp.lineTo(xm + 34, sy - 110); mp.close()
        c.drawPath(mp, paint(_mix(GHOST, INK, vm), a))
        dp = paint(_mix(GHOST, INK, vm), 0.8 * a, stroke=5); dp.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
        c.drawLine(xm, sy - 50, xm, sy + 100, dp)
        u = ease_in_out(ramp(t, self.slide_t, 0.8))                                        # the slider
        wl = self.x_of(self.hi) - self.x_of(self.lo)
        rest_l = R.right() - wl * 0.55
        left = rest_l + (self.x_of(self.lo) - rest_l) * u
        v = ramp(t, self.slide_t + 0.6, 0.3)
        T = skia.Rect.MakeXYWH(left, sy - 46, wl, 92)
        tab = skia.Rect.MakeXYWH(left + wl - 10, sy - 30, 150, 60)                          # its pull-tab
        c.drawRect(T.makeOffset(10, 14), paint((40, 28, 16), 0.28 * a, blur=10))
        c.drawRect(tab, paint(_mix(PAPER_SH, ACCENT, v), a)); c.drawRect(tab, paint((150, 136, 112), 0.7 * a, stroke=3))
        c.drawRect(T, paint(_mix(PAPER, ACCENT, v), a))
        c.drawRect(T, paint(_mix((150, 136, 112), ACCENT_DEEP, v), 0.85 * a, stroke=4))


class AreaSquares(Item):
    """Two paper SQUARES on ONE scale (area = value): the big one (side `side`, its bottom-left corner at (x, y_base))
    laid out as a pale dashed outline and printed in (cream card) at big_t; the small one (side side * k) a coral square
    dropped onto the big one's bottom-left corner at small_t (a dashed outline before). AreaSquares(x, y_base, side, k,
    t_in, big_t, small_t); .big() / .small() = their rects."""
    z = 30

    def __init__(self, x, y_base, side, k, t_in, big_t, small_t, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.yb, self.side, self.k, self.big_t, self.small_t = x, y_base, side, k, big_t, small_t

    def big(self):
        return skia.Rect.MakeLTRB(self.x, self.yb - self.side, self.x + self.side, self.yb)

    def small(self):
        s = self.side * self.k
        return skia.Rect.MakeLTRB(self.x, self.yb - s, self.x + s, self.yb)

    def bounds(self, res):
        return self.big().makeOutset(400, 400)

    def cues(self):
        return [("pop", self.big_t, 0.3, {}), ("drop", self.small_t, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        for R, tt, fill in ((self.big(), self.big_t, False), (self.small(), self.small_t, True)):
            u = ramp(t, tt, 0.35)
            if u <= 0:
                dp = paint((190, 176, 150) if not fill else (214, 140, 120), 0.9 * a, stroke=5)
                dp.setPathEffect(skia.DashPathEffect.Make([18, 12], 0))
                c.drawRect(R.makeInset(3, 3), dp)
                continue
            dy = -90 * (1 - ease_out_back(u, 1.5)) if (fill and u < 1) else 0.0
            R2 = R.makeOffset(0, dy)
            if fill:
                c.drawRect(R2.makeOffset(12, 16 + 18 * (1 - u)), paint((60, 24, 12), 0.30 * a, blur=10))
                c.drawRect(R2, paint(ACCENT, a * u))
                c.drawRect(R2, paint(ACCENT_DEEP, 0.85 * a * u, stroke=5))
            else:
                draw_card(c, R2, a * u)


class Stairs(Item):
    """A paper STAIRCASE in elevation (cut card standing on a base line, like 5F's bars): one step per event, each step
    `unit` x log2(factor) higher than the last (a step = the count doubling; x4 = two units), built at times[i] (it rises
    from the base over 0.3 s; a dashed outline before). Labels (years) printed under each step on the base line; the top
    step turns coral at top_t. (x, y_base) = the base line's left end. .top_xy() = the top step's top right corner.
    Stairs(x, y_base, step_w, unit, steps=[(label, factor)], times, t_in, top_t, size=66)"""
    z = 30

    def __init__(self, x, y_base, step_w, unit, steps, times, t_in, top_t, size=66.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.yb, self.sw, self.unit, self.steps, self.times = x, y_base, step_w, unit, list(steps), list(times)
        self.top_t, self.size = top_t, size
        self.h = []
        cum = 0.0
        for (_l, f) in self.steps:
            cum += math.log2(f)
            self.h.append(cum * unit)

    def rect(self, i):
        return skia.Rect.MakeLTRB(self.x + i * self.sw, self.yb - self.h[i], self.x + (i + 1) * self.sw, self.yb)

    def top_xy(self):
        R = self.rect(len(self.steps) - 1)
        return R.right(), R.top()

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - 300, self.yb - self.h[-1] - 400, self.x + self.sw * len(self.steps) + 300, self.yb + 300)

    def cues(self):
        return [("tick", tt, 0.25, {}) for tt in self.times] if self.sfx else []

    def texts_for_check(self, res, t=None):
        return [(l_, self.size, "mono", (self.x + (i + 0.5) * self.sw, self.yb + 70 + self.size * 0.35))
                for i, (l_, f) in enumerate(self.steps)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        n = len(self.steps)
        c.drawLine(self.x - 260, self.yb, self.x + n * self.sw + 40, self.yb, paint(INK, 0.7 * a, stroke=5))
        vt = ramp(t, self.top_t, 0.3)
        for i, (l_, f) in enumerate(self.steps):
            R = self.rect(i)
            u = ease_out_cubic(ramp(t, self.times[i], 0.3))
            if u <= 0:
                dp = paint((190, 176, 150), 0.85 * a, stroke=4); dp.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
                c.drawRect(R.makeInset(4, 2), dp)
            else:
                R2 = skia.Rect.MakeLTRB(R.left(), R.bottom() - R.height() * u, R.right(), R.bottom())
                top = i == n - 1
                c.drawRect(R2.makeOffset(12, 10), paint((40, 28, 16), 0.24 * a, blur=10))
                if top and vt > 0:
                    c.drawRect(R2, paint(_mix(PAPER, ACCENT, vt), a))
                else:
                    pp = skia.Paint(); pp.setAlphaf(a)
                    _tile(c, paper_tex(), R2, 900.0, pp, off=(R2.left(), R2.top()))
                c.drawRect(R2, paint(_mix((150, 136, 112), ACCENT_DEEP, vt if top else 0.0), 0.85 * a, stroke=4))
                c.drawLine(R2.left() + 6, R2.top() + 8, R2.right() - 6, R2.top() + 8, paint((255, 252, 244), 0.6 * a, stroke=4))
            lit = ramp(t, self.times[i], 0.3)
            draw_text(c, res, l_, R.centerX(), self.yb + 70 + self.size * 0.35, self.size, "mono",
                      _mix((190, 182, 166), INK, lit), a, 0.0, "center")


class LessonCard(Item):
    """A lesson card PULLED OUT from under a flap: hidden at (fx, fy) until slide_t, it slides out to its place (x, y)
    over 0.55 s (a dashed outline marks the place from t_in), lies pale, and lights at lit_t (a coral edge, its numbered
    roundel coral, the title ink). title = one or two lines (`size`), subs = notes (`sub_size`) at the card's bottom.
    (x, y) = centre. LessonCard(x, y, w, h, t_in, fx, fy, slide_t, lit_t, num, title, subs=(), size=96, sub_size=76)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, fx, fy, slide_t, lit_t, num, title, subs=(), size=96.0, sub_size=76.0,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.fx, self.fy = x, y, w, h, fx, fy
        self.slide_t, self.lit_t, self.num = slide_t, lit_t, num
        self.title = [s_ for s_ in title if s_]
        self.subs, self.size, self.ss = list(subs), size, sub_size

    def landed(self):
        return self.slide_t + 0.55

    def bounds(self, res):
        x0, x1 = min(self.x, self.fx) - self.w, max(self.x, self.fx) + self.w
        y0, y1 = min(self.y, self.fy) - self.h, max(self.y, self.fy) + self.h
        return skia.Rect.MakeLTRB(x0, y0, x1, y1)

    def cues(self):
        return [("slide", self.slide_t, 0.3, {}), ("pop", self.lit_t, 0.3, {})] if self.sfx else []

    def _rows(self):
        """the title from (-w/2 + 220, -h/2 + 130), one line every 1.1 x size; the subs from 100 below its last line,
        every 1.05 x sub_size; the roundel sits at (-w/2 + 110, -h/2 + 110)"""
        L = -self.w / 2 + 220
        out = []
        yb = -self.h / 2 + 130
        for k, s_ in enumerate(self.title):
            out.append((s_, self.size, "cond", L, yb + k * self.size * 1.1))
        y2 = yb + (len(self.title) - 1) * self.size * 1.1 + 100
        for k, s_ in enumerate(self.subs):
            out.append((s_, self.ss, "cond", L, y2 + k * self.ss * 1.05))
        return out

    def texts_for_check(self, res, t=None):
        if t is not None and t < self.landed():
            return []
        return [(s_, sz, f, (self.x + L + kit.text_width(res, s_, sz, f, 0.04) / 2, self.y + yb))
                for (s_, sz, f, L, yb) in self._rows()] + [(self.num, 110, "sten", (self.x - self.w / 2 + 110, self.y - self.h / 2 + 148))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R0 = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        u = ease_in_out(ramp(t, self.slide_t, 0.55))
        if u < 1:                                                     # where the card will lie: a printed dashed outline
            dp = paint((168, 152, 126), a, stroke=7); dp.setPathEffect(skia.DashPathEffect.Make([24, 14], 0))
            c.drawRect(R0.makeInset(4, 4), dp)
        if u <= 0:
            return
        cx = self.fx + (self.x - self.fx) * u
        cy = self.fy + (self.y - self.fy) * u
        sc = 0.55 + 0.45 * u
        v = ramp(t, self.lit_t, 0.3)
        c.save(); c.translate(cx, cy); c.scale(sc, sc)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(16, 22 + 30 * (1 - u)), paint((40, 28, 16), 0.28 * a, blur=16))
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), R, 900.0, pp, off=(R.left(), R.top()))
        c.drawRect(R, paint((150, 136, 112), 0.6 * a, stroke=4))
        if v > 0:
            c.drawRect(skia.Rect.MakeXYWH(R.left(), R.top(), 30, R.height()), paint(ACCENT, a * v))
        if u > 0.9:
            k = (u - 0.9) / 0.1
            rx, ry = -self.w / 2 + 110, -self.h / 2 + 110
            c.drawCircle(rx, ry, 70, paint(_mix((214, 206, 190), ACCENT, v), a * k))
            draw_text(c, res, self.num, rx, ry + 38, 110, "sten", _mix((160, 150, 134), (255, 248, 240), v), a * k, 0.0, "center")
            for (s_, sz, f, L, yb) in self._rows():
                is_title = sz == self.size
                col = _mix(DIMTXT, INK, v) if is_title else _mix(DIMTXT, MUTE, v)
                draw_text(c, res, s_, L, yb, sz, f, col, a * k, 0.04, "left")
        c.restore()


class CardField(Item):
    """SURVIVORSHIP as a picture (an illustration, not a count): cols x rows small blank cards laid out cream; from dark_t
    they turn face down (a dark back) one by one in a scattered order over dur, all but card `keep`, which stays cream and
    lights at lit_t (a coral edge and a coral roundel). (x, y) = top-left. CardField(x, y, cols, rows, cw, ch, gap, t_in,
    dark_t, keep, lit_t, dur=1.4)"""
    z = 30

    def __init__(self, x, y, cols, rows, cw, ch, gap, t_in, dark_t, keep, lit_t, dur=1.4, seed=35, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.rows, self.cw, self.ch, self.gap = x, y, cols, rows, cw, ch, gap
        self.dark_t, self.keep, self.lit_t, self.dur = dark_t, keep, lit_t, dur
        n = cols * rows
        order = list(range(n))
        import random as _r
        _r.Random(seed).shuffle(order)
        order.remove(keep)
        self.when = {i: dark_t + dur * k / max(1, len(order) - 1) for k, i in enumerate(order)}

    def cell(self, i):
        c_, r_ = i % self.cols, i // self.cols
        return skia.Rect.MakeXYWH(self.x + c_ * (self.cw + self.gap), self.y + r_ * (self.ch + self.gap), self.cw, self.ch)

    def rect(self):
        return skia.Rect.MakeXYWH(self.x, self.y, self.cols * (self.cw + self.gap) - self.gap, self.rows * (self.ch + self.gap) - self.gap)

    def bounds(self, res):
        return self.rect().makeOutset(300, 300)

    def cues(self):
        return [("ticks", self.dark_t, 0.25, {"dur": self.dur}), ("pop", self.lit_t, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        vk = ramp(t, self.lit_t, 0.3)
        for i in range(self.cols * self.rows):
            R = self.cell(i)
            d = ramp(t, self.when[i], 0.25) if i in self.when else 0.0
            k = abs(math.cos(d * math.pi))                              # it turns over: narrows, then widens dark
            R2 = skia.Rect.MakeXYWH(R.centerX() - R.width() / 2 * max(0.05, k), R.top(), R.width() * max(0.05, k), R.height())
            c.drawRect(R2.makeOffset(8, 11), paint((40, 28, 16), 0.24 * a, blur=8))
            if d < 0.5:
                pp = skia.Paint(); pp.setAlphaf(a)
                _tile(c, paper_tex(), R2, 900.0, pp, off=(R2.left(), R2.top()))
                c.drawRect(R2, paint(_mix((176, 164, 142), ACCENT_DEEP, vk if i == self.keep else 0.0), 0.8 * a, stroke=4))
                for j in range(3):                                      # a few printed grey rows: a little business card
                    yy = R2.top() + R2.height() * (0.38 + 0.18 * j)
                    c.drawLine(R2.left() + R2.width() * 0.2, yy, R2.left() + R2.width() * (0.8 - 0.15 * j), yy,
                               paint((196, 186, 166), 0.8 * a, stroke=max(2.0, R2.height() * 0.05)))
                if i == self.keep and vk > 0:
                    c.drawRect(skia.Rect.MakeXYWH(R2.left(), R2.top(), R2.width() * 0.12, R2.height()), paint(ACCENT, a * vk))
            else:
                c.drawRect(R2, paint((92, 96, 102), a))
                c.drawRect(R2, paint((60, 62, 68), 0.8 * a, stroke=4))


class PaperGlobe(Item):
    """A cut-paper GLOBE (an illustration: a disc with printed meridians and parallels, no map), laid out pale and lit
    at lit_t (ink lines, a coral rim). PaperGlobe(x, y, r, t_in, lit_t)"""
    z = 30

    def __init__(self, x, y, r, t_in, lit_t, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.lit_t = x, y, r, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 2, self.y - self.r * 2, self.r * 4, self.r * 4)

    def cues(self):
        return [("pop", self.lit_t, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.35)
        r = self.r
        c.drawCircle(self.x + 14, self.y + 20, r, paint((40, 28, 16), 0.26 * a, blur=14))
        c.save()
        clip = skia.Path(); clip.addCircle(self.x, self.y, r)
        c.clipPath(clip, doAntiAlias=True)
        pp = skia.Paint(); pp.setAlphaf(a)
        _tile(c, paper_tex(), skia.Rect.MakeXYWH(self.x - r, self.y - r, 2 * r, 2 * r), 900.0, pp, off=(self.x - r, self.y - r))
        ln = paint(_mix(GHOST, (120, 108, 90), v), 0.9 * a, stroke=4)
        for k in (-0.66, -0.33, 0.0, 0.33, 0.66):                            # parallels
            yy = self.y + r * k
            hw = r * math.sqrt(1 - k * k)
            c.drawLine(self.x - hw, yy, self.x + hw, yy, ln)
        for k in (0.25, 0.6, 0.9):                                            # meridians
            c.drawOval(skia.Rect.MakeXYWH(self.x - r * k, self.y - r, 2 * r * k, 2 * r), ln)
        c.drawLine(self.x, self.y - r, self.x, self.y + r, ln)
        c.restore()
        c.drawCircle(self.x, self.y, r, paint(_mix((176, 164, 142), ACCENT, v), a, stroke=6 + 6 * v))


class PastCard(Item):
    """A small card printed with a thumbnail of the fold-out (six rows of tiny grey stations, the last one coral): what
    has already been printed. A header line above the rows. (x, y) = centre. PastCard(x, y, w, h, t_in, head, size=76)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, head, size=76.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.head, self.size = x, y, w, h, head, size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def texts_for_check(self, res, t=None):
        L = self.x - self.w / 2 + 70
        return [(self.head, self.size, "cond", (L + kit.text_width(res, self.head, self.size, "cond", 0.05) / 2,
                                                self.y - self.h / 2 + 120))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        draw_card(c, R, a)
        L = R.left() + 70
        draw_text(c, res, self.head, L, R.top() + 120, self.size, "cond", INK, a, 0.05, "left")
        top, bot = R.top() + 190, R.bottom() - 70
        rh = (bot - top) / 6
        cw = (R.width() - 140) / 6
        for r in range(6):
            for k in range(6):
                X = L + k * cw
                B = skia.Rect.MakeXYWH(X + 6, top + r * rh + rh * 0.18, cw - 12, rh * 0.64)
                last = r == 5 and k == 5
                c.drawRect(B, paint(ACCENT if last else (200, 190, 170), 0.9 * a))


class Halo(Item):
    """Finale: a soft coral glow round a world rect (seen from far away: a few screen px of light), rising over dur from
    t_in, held, settling to `rest` from t_down; fill = a soft wash over the rect. (x, y) = centre, w x h, width = the
    glow's reach (world px). (L033 / L034's.) Halo(x, y, w, h, t_in, width=500, dur=0.6, t_down=None, rest=0.45,
    strength=0.6, fill=0)"""
    z = 70

    def __init__(self, x, y, w, h, t_in, width=500.0, dur=0.6, t_down=None, rest=0.45, strength=0.6, t_out=None, z=None,
                 sfx=False, rgb=ACCENT_LT, fill=0.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.width, self.dur = x, y, w, h, width, dur
        self.t_down, self.rest, self.strength, self.rgb, self.fill = t_down, rest, strength, rgb, fill

    def bounds(self, res):
        m = self.width * 3
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - m, self.y - self.h / 2 - m, self.w + 2 * m, self.h + 2 * m)

    def level(self, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        if self.t_down is not None:
            u = u * (1 - (1 - self.rest) * ease_in_out(ramp(t, self.t_down, 1.2)))
        return u * self.fade(t)

    def draw(self, c, res, t):
        u = self.level(t)
        if u <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        if self.fill > 0:
            c.drawRoundRect(R, self.width * 0.3, self.width * 0.3, paint(self.rgb, self.fill * self.strength * u, blur=self.width * 0.4))
        c.drawRoundRect(R, self.width * 0.5, self.width * 0.5,
                        paint(self.rgb, 0.55 * self.strength * u, stroke=self.width * 0.9, blur=self.width * 0.6))
        c.drawRoundRect(R, self.width * 0.3, self.width * 0.3, paint(self.rgb, 0.9 * self.strength * u, stroke=self.width * 0.22))
