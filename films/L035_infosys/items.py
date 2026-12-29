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
