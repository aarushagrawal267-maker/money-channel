"""L023_netflix_blockbuster: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE CUTTING ROOM. An editor's light table seen from straight above, and on it ONE continuous 35mm film
strip laid in a switchback: six runs (bands), one per chapter = one REEL, joined by loops of film at alternate ends.
Every run has six FRAMES (the stations: 3800 x 1760 windows) between black film edges with perforations (the light
table glows through them). The film is a black-and-white print: dark frames, projector-white type, photos graded bw,
and ONE colour, CERISE (the editor's grease pencil): the key figure of a line, the marks, the fee customers hated.
At the head of every run a CLAPPER SLATE (the reel's number, title and years); at its tail the editor's note on
white TAPE (the reel's payoff). Second motif, the film's unit: ONE TOKEN = $100M (Blockbuster's tokens are rental
CASES, Netflix's are DISCS: shapes, not brand colours, tell the companies apart).

Written for L023 (stage 1):
    CuttingRoom the board: the light table + the film strip (body, frames, perforations, loops). base(c, res, rect, a)
                redraws the plain board (no content) inside rect: used by FilmBand and Veil. window_rect(x, y).
    FilmBand    the caption mask: the plain board over the bottom of the frame
    Veil        lets an old cluster sink back into its frame (the plain board drawn over a world rect at `strength`)
    Slate       a clapper slate: black slate with chalk rows (kicker, title, sub) and striped sticks that clap shut
                at t_clap (a click and a thud). The reels' start signs, and small TAKE 1 / TAKE 2 slates
    TapeNote    the editor's note: a strip of white tape stuck on the film, grease-pencil rows (kicker, line, accent
                line). The reels' payoff signs at their tails
    Tokens      the unit chart: ONE TOKEN = $100M; kind "case" (Blockbuster) or "disc" (Netflix); counts=[(t, n,
                dur)] fill / rewind the pile in order (n may be fractional: the last token is cut); paint=[(a, b, t,
                style)] restyles ranges (ink / accent / ghost / dim); ghost=N dashed slots wait. top_y(), cell_xy(i)
    Case        one drawn rental case (generic, no brand): an insert with a title, optional cerise sticker (LATE),
                optional paper tag on a string ($40 LATE FEE)
    Rewind      the ◀◀ glyph (drawn), pops in
    Strike      a grease-pencil strike through a rect (two passes) that draws on
Copied from films/L022_compounding/items.py (recoloured): Rule, Arrow, Block, Hatch, Shift, Bracket, Words, Grow.
Copied from films/L021_apple_1997/items.py (paper slips: dark ink on white paper, cerise quote mark): Excerpt,
NameCard, QuoteSlip; LoopArrow (one leg of a loop diagram: the subscription, Total Access).

Added in stage 2 (chapters 2-3):
    BigToken    ONE token drawn big: a dashed outline of the whole token (the unit) and the part that is there, swept in;
                style ink / accent / loss (money lost: faint hatched cerise, dashed cerise edge)
    Sticker     a round sticker slapped on (LATE / FEE); flip_t flips it to its back (NO LATE FEES)
    DayStrip    a short strip of film whose frames are DAYS (RENT, NIGHT 1-3, LATE), running on frame by frame; a
                dashed DUE BACK line
    Mailer      a generic DVD mailer (white envelope, round window, grey rows; no brand)
    Marker      a cerise highlighter (multiply) over a phrase on paper
    draw_token  takes style 'loss' and outline=False; Tokens.paint ranges may END on a fraction (1.8 cases)
    QuoteSlip   takes src_size= and a two-line source ("\n"); spare(res)
    CuttingRoom edge_print = False (the REEL n · FRAME nX edge print sat in the caption band, unreadable)

Added in stage 3 (chapters 4-5):
    DateRail    a timeline that runs along the strip: a black band with the year names in it (a film's edge code), dated
                cerise pins with labels on leaders, a cerise line along the band's foot to the newest lit event; events
                with t <= t_in are lit from the start (ch4 B big; ch4 C-E as each frame's header, running on)
    Icon        generic line icons (draw_icon: 'screen' (+ play button, + on-screen text), 'home', 'store', 'eye',
                'eye_closed', 'loop', 'uturn'), cross_t = a cerise X, t_hi = turns cerise
    CurveArrow  a curved pen arrow (quadratic bend), mid() for its label
    Series      one line of a chart drawn on through its points, a token marker (case / disc) at each point; dash=
                draws it as a dashed ghost (the line to come)
    Shutter     a blink: two black lids close over a frame window and open (ch5 A: the giant blinks)
    Zigzag      a grease-pencil zigzag (a clash)
    draw_token  kinds 'frame' (a film frame: ONE FRAME = 1,000 TITLES) and 'light' (a lit shop window: ONE LIGHT = 100
                STORES; 'ghost' = gone dark); Tokens works with both
    Tokens      a second paint fades from the first paint's style (accent -> loss), not from ink
    Block       ease= (e.g. a linear growth over several seconds: ch4 D's race)
    DayStrip    icons may be any draw_icon kind (icon_w=); full=True lays the whole strip down at t_in with black
                (unexposed) frames that expose on their cues
Added in stage 4 (chapter 6, finale):
    TapeNote    accent_t= (the accent row pencils on later, wiped left -> right: the finale's figure on its word),
                accent_rgb=; drawn in parts (paper, rows) so ReTape can reuse them
    ReTape      the finale: an editor's note re-set bigger (anchored at one end), its rows cross-fading to two big rows
    Bill        a generic bill (ILLUSTRATION): white paper, label rows with grey bars for amounts (no made-up figures)
    Tokens      a paint back to 'ink' fades from the previous style too (ch6 B: the spent discs come back as revenue)
All in world px, all with t_in / t_out and bounds(). Later stages: add new reusable items HERE (with a line in this
docstring), not in a chapter module.
"""
import math

import numpy as np
import skia
from engine import (SAMPLING, Item, clamp, draw_text, drop_anim, ease_in_out, ease_out_back, ease_out_cubic, paint,
                    paper_fill, partial_path, ramp, text_width)

import kit

# ---------------------------------------------------------------- colours (the cutting room)
TABLE = (205, 210, 214)            # the light table (frosted glass, lit from below)
TABLE_HI = (236, 239, 241)         # light through the perforations, the lamp's pool
TABLE_INK = (30, 30, 34)           # type lying on the table (wide shots only)
FILM = (20, 18, 19)                # the film base (black)
FILM_EDGE = (44, 41, 42)           # a frame window's rim, the slate's edge
WINDOW = (34, 32, 31)              # inside a frame: a dark black-and-white print
WINDOW_HI = (60, 56, 53)           # the frame's lit centre
INK = (241, 236, 226)              # projector white: type, plain figures, plain tokens
MUTE = (152, 145, 138)             # warm grey: small labels, notes, sources
ACCENT = (236, 58, 118)            # THE accent: cerise, the editor's grease pencil
ACCENT_FILL = (214, 42, 100)       # cerise fills (tokens, bars, stickers)
ACCENT_DEEP = (176, 26, 80)        # cerise as TYPE on white paper / tape
GHOST = (100, 94, 92)              # dashed skeletons, empty slots, waiting tokens
PAPER = (246, 243, 236)            # white slips, cards, tape
PAPER_INK = (30, 28, 30)           # ink on paper
PAPER_MUTE = (128, 122, 116)       # grey rows / small type on paper
SLATE = (24, 25, 28)               # the clapper slate
CHALK = (234, 232, 226)            # chalk on the slate
RED = ACCENT                       # (names used in the copied docstrings)

# ---------------------------------------------------------------- the film strip's geometry (world px)
WIN_W, WIN_H = 3800, 1760          # a frame window (a station's box 3600 x 1600 sits inside it)
EDGE = 380                         # black film edge above and below the windows (perforations in it)
STRIP_W = WIN_H + 2 * EDGE         # 2520: the film's width
PERF_P, PERF_L, PERF_A = 330, 150, 210    # perforation pitch along the film, size along, size across
PERF_OFF = WIN_H / 2 + EDGE / 2    # perforation row centre, from the film's centre line
_TEX = {}


def _periodic_noise(n, sigma, seed):
    """Smooth tileable noise (n x n), unit variance (from L022)."""
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((n, n)))
    k = np.fft.fftfreq(n)
    kx, ky = np.meshgrid(k, k)
    f *= np.exp(-(kx ** 2 + ky ** 2) * (2 * math.pi * sigma) ** 2 / 2)
    out = np.real(np.fft.ifft2(f))
    return (out - out.mean()) / (out.std() + 1e-9)


def frost_tex():
    """512 x 512 tileable frosted-glass grain for the light table (one per process)."""
    if "frost" not in _TEX:
        n = 512
        rng = np.random.default_rng(23)
        v = _periodic_noise(n, 10, 3) * 1.6 + _periodic_noise(n, 2.5, 4) * 0.8 + rng.standard_normal((n, n)) * 1.1
        img = np.array(TABLE, np.float32)[None, None, :] + v[..., None] * np.array([1.0, 1.0, 1.05], np.float32)[None, None, :]
        dust = rng.random((n, n))
        img[dust > 0.9992] -= 26                                             # dust specks
        arr = np.dstack([np.clip(img, 0, 255).astype(np.uint8), np.full((n, n), 255, np.uint8)])
        _TEX["frost"] = skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()
    return _TEX["frost"]


def _tile(c, img, rect, tile, p):
    n = img.width()
    src = skia.Rect.MakeLTRB(1, 1, n - 1, n - 1)
    x0 = math.floor(rect.left() / tile) * tile; y0 = math.floor(rect.top() / tile) * tile
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, src, skia.Rect.MakeXYWH(x, y, tile + 0.5, tile + 0.5), SAMPLING, p, skia.Canvas.kStrict_SrcRectConstraint)
            x += tile
        y += tile


# ====================================================================== the board

class CuttingRoom(Item):
    """The board: the light table and ONE film strip. segs = the strip's centre line from head to tail, a list of
    ("line", x0, x1, y) and ("loop", xc, y_top, side) (a half circle of radius r from (xc, y_top) round the side
    (+1 right, -1 left) down to (xc, y_top + 2r)); windows = [(x, y)] frame centres; rect = the table area that
    carries the lamp's pool. Drawn live, culled to the view."""
    z = -95
    edge_print = False      # the "REEL n · FRAME nX" edge print sat in the caption band at an unreadable size (stage 2)

    def __init__(self, segs, windows, r, rect, t_in=-5.0):
        super().__init__(t_in, None, None, False)
        self.segs, self.r = segs, r
        self.windows = [w[:2] for w in windows]
        self.labels = [w[2] if len(w) > 2 else None for w in windows]      # edge print under each frame (e.g. "3C")
        self.rect = skia.Rect.MakeLTRB(*rect)
        # perforation centres along the whole strip (arc length from the head), both edges: (x, y, angle_deg)
        self.perfs = []
        s0 = 0.0
        for sg in segs:
            if sg[0] == "line":
                _, x0, x1, y = sg
                L = abs(x1 - x0); d = 1 if x1 > x0 else -1
                k0 = math.ceil(s0 / PERF_P)
                while k0 * PERF_P <= s0 + L:
                    u = k0 * PERF_P - s0
                    x = x0 + d * u
                    for e in (-1, 1):
                        self.perfs.append((x, y + e * PERF_OFF, 0.0))
                    k0 += 1
                s0 += L
            else:
                _, xc, yt, side = sg
                L = math.pi * r
                for e in (-1, 1):                                  # each edge keeps the pitch along its own radius
                    rr = r + e * PERF_OFF
                    n = max(1, int(round(math.pi * rr / PERF_P)))
                    for j in range(n):
                        th = (j + 0.5) / n * math.pi
                        x, y = xc + side * rr * math.sin(th), yt + r - rr * math.cos(th)
                        self.perfs.append((x, y, side * math.degrees(th)))
                s0 = math.ceil((s0 + L) / PERF_P) * PERF_P            # the next straight run starts on the pitch
        self.length = s0
        self.parr = np.array([(p[0], p[1]) for p in self.perfs])

    def window_rect(self, x, y):
        return skia.Rect.MakeLTRB(x - WIN_W / 2, y - WIN_H / 2, x + WIN_W / 2, y + WIN_H / 2)

    # ---------------------------------------------------------------- drawing
    def _table(self, c, res, rect, a):
        c.drawRect(rect, paint(TABLE, a))
        k = max(res.screen_scale, 1e-4)
        tile = 1400.0
        while tile * k < 200:
            tile *= 2
        p = skia.Paint(AntiAlias=False); p.setAlphaf(clamp(a) * 0.9)
        _tile(c, frost_tex(), rect, tile, p)
        # the lamp under the glass: a broad pool of light over the middle of the table
        R = self.rect
        cx, cy, rad = R.centerX(), R.centerY(), max(R.width(), R.height()) * 0.62
        g = skia.GradientShader.MakeRadial(skia.Point(cx, cy), rad, [skia.Color(*TABLE_HI, int(150 * a)), skia.Color(*TABLE_HI, 0)])
        gp = skia.Paint(); gp.setShader(g)
        c.drawRect(rect, gp)

    def _strip(self, c, res, rect, a, shadow=True):
        hw = STRIP_W / 2
        pad = STRIP_W
        vis = skia.Rect.MakeLTRB(rect.left() - pad, rect.top() - pad, rect.right() + pad, rect.bottom() + pad)
        body = paint(FILM, a)
        if shadow:
            sp = paint((0, 0, 0), 0.32 * a, blur=60)
        for sg in self.segs:
            if sg[0] == "line":
                _, x0, x1, y = sg
                r_ = skia.Rect.MakeLTRB(min(x0, x1), y - hw, max(x0, x1), y + hw)
                if not skia.Rect.Intersects(r_, vis):
                    continue
                if shadow:
                    c.drawRect(r_.makeOffset(40, 70), sp)
                c.drawRect(r_, body)
            else:
                _, xc, yt, side = sg
                yc = yt + self.r
                box = skia.Rect.MakeLTRB(xc - self.r - hw, yc - self.r - hw, xc + self.r + hw, yc + self.r + hw)
                if not skia.Rect.Intersects(box, vis):
                    continue
                ov = skia.Rect.MakeLTRB(xc - self.r, yc - self.r, xc + self.r, yc + self.r)
                st, sw_ = -90, 180 * side                      # from the top round the loop's side to the bottom
                bp = paint(FILM, a, stroke=STRIP_W); bp.setStrokeCap(skia.Paint.kButt_Cap)
                if shadow:
                    sp2 = paint((0, 0, 0), 0.32 * a, stroke=STRIP_W, blur=60); sp2.setStrokeCap(skia.Paint.kButt_Cap)
                    c.drawArc(ov.makeOffset(40, 70), st, sw_, False, sp2)
                c.drawArc(ov, st, sw_, False, bp)
        # frame windows: a dark black-and-white print with a lit centre and a thin rim; the edge print under each
        k = max(res.screen_scale, 1e-4)
        for (x, y), lab in zip(self.windows, self.labels):
            wr = self.window_rect(x, y)
            if not skia.Rect.Intersects(wr, vis):
                continue
            rr = skia.RRect.MakeRectXY(wr, 110, 110)
            c.drawRRect(rr, paint(WINDOW, a))
            g = skia.GradientShader.MakeRadial(skia.Point(x, y - 120), WIN_W * 0.62,
                                               [skia.Color(*WINDOW_HI, int(255 * a)), skia.Color(*WINDOW, 0)])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g)
            c.drawRRect(rr, gp)
            c.drawRRect(rr, paint(FILM_EDGE, 0.9 * a, stroke=14))
            if self.edge_print and lab and k * 64 > 5:            # edge print (latent keycode): off since stage 2
                ye = y + WIN_H / 2 + EDGE - 26
                draw_text(c, res, f"REEL {lab[0]}  ·  FRAME {lab}", x - WIN_W / 2 + 80, ye, 64, "cond", (196, 170, 120), 0.55 * a, 0.12, "left")
                draw_text(c, res, lab, x + WIN_W / 2 - 80, ye, 64, "cond", (196, 170, 120), 0.4 * a, 0.12, "right")
        # perforations: the table's light through the film
        if len(self.parr):
            m = ((self.parr[:, 0] > rect.left() - 300) & (self.parr[:, 0] < rect.right() + 300) &
                 (self.parr[:, 1] > rect.top() - 300) & (self.parr[:, 1] < rect.bottom() + 300))
            idx = np.nonzero(m)[0]
            k = max(res.screen_scale, 1e-4)
            hp = paint(TABLE_HI, a)
            rim = paint((120, 124, 128), 0.55 * a, stroke=max(6, 1.2 / k))
            for i in idx:
                x, y, ang = self.perfs[i]
                c.save(); c.translate(x, y); c.rotate(ang)
                pr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-PERF_L / 2, -PERF_A / 2, PERF_L, PERF_A), 30, 30)
                c.drawRRect(pr, hp)
                if k * PERF_L > 6:
                    c.drawRRect(pr, rim)
                c.restore()

    def base(self, c, res, rect, a=1.0, shadow=True):
        """The plain board (table + strip, no content) inside rect (world px)."""
        if a <= 0 or rect.width() <= 0 or rect.height() <= 0:
            return
        c.save(); c.clipRect(rect, skia.ClipOp.kIntersect, True)
        self._table(c, res, rect, a)
        self._strip(c, res, rect, a, shadow)
        c.restore()

    def draw(self, c, res, t):
        self.base(c, res, res.view)


class FilmBand(Item):
    """The caption mask: the plain board over everything below `top` (a fraction of the frame height), soft edge,
    so no old cluster shows behind the burned captions. FilmBand(film, board, top=0.80, soft=0.03)"""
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
        self.board.base(c, res, res.view)
        c.resetMatrix()
        g = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 255)])
        mp = skia.Paint(); mp.setShader(g); mp.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(band, mp)
        c.restore(); c.restore()


class Veil(Item):
    """Lets an old cluster sink back into its frame: the plain board drawn over a world rect at `strength`
    (0.6-0.9); t_out lifts it again.  Veil(board, x0, y0, x1, y1, t_in, t_out=None, strength=0.8, dur=0.5)"""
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
        self.board.base(c, res, r, shadow=False)
        c.restore()


# ====================================================================== signs: the slate and the tape

class Slate(Item):
    """A clapper slate lying on the film: a black slate w x h centred at (x, y) with chalk rows (kicker: small grey;
    title: big chalk; sub: cerise) and, above it, striped clapper sticks (height 0.22 h) whose top stick is open
    until t_clap and claps shut (a click and a thud). drop=True drops it in at t_in (False: fades in).
    Slate(x, y, w, h, t_in, kicker="REEL 2", title="THE LATE FEE", sub="1998–1999", t_clap=None, rot=0.0)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, kicker="", title="", sub="", t_clap=None, rot=0.0, sub_rgb=ACCENT, drop=True,
                 t_out=None, z=None, sfx=True, sizes=(0.15, 0.32, 0.2), title_rgb=CHALK):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot
        self.kicker, self.title, self.sub, self.sub_rgb, self.title_rgb = kicker, title, sub, sub_rgb, title_rgb
        self.t_clap = t_clap if t_clap is not None else t_in + 0.35
        self.drop, self.sizes = drop, sizes
        self.open_deg = min(22.0, 9.0 * 1100.0 / max(w, 1))       # a long stick opens less (it must stay on its own film)

    def bounds(self, res):
        R = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - R, self.y - R - self.h * 0.3, self.x + R, self.y + R)

    def cues(self):
        out = []
        if self.sfx and self.t_in > 0 and self.drop:
            out.append(("pop", self.t_in + 0.03, 0.4, {}))
        if self.sfx and self.t_clap > 0:
            out += [("click", self.t_clap, 0.9, {}), ("stamp", self.t_clap + 0.01, 0.35, {})]
        return out

    def stick(self, c, x0, y0, L, H, a):
        """one striped clapper stick: a bar L x H from (x0, y0) (top-left), diagonal black and white stripes"""
        r = skia.Rect.MakeXYWH(x0, y0, L, H)
        c.drawRect(r, paint(SLATE, a))
        c.save(); c.clipRect(r)
        p = paint(CHALK, a)
        sw = H * 1.1
        x = x0 - H
        while x < x0 + L + H:
            path = skia.Path()
            path.moveTo(x, y0 + H); path.lineTo(x + sw * 0.5, y0 + H); path.lineTo(x + sw * 0.5 + H * 0.7, y0); path.lineTo(x + H * 0.7, y0)
            path.close()
            c.drawPath(path, p)
            x += sw
        c.restore()
        c.drawRect(r, paint(FILM_EDGE, a, stroke=max(4, H * 0.05)))

    def draw(self, c, res, t):
        if self.drop:
            s, a, lift = drop_anim(t, self.t_in, 0.45)
        else:
            s, a, lift = 1.0, ease_in_out(ramp(t, self.t_in, 0.45)), 0.0
        a *= self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        hs = H * 0.22
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        off = 30 + 90 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.5, -H / 2 - hs + off, W, H + hs), paint((0, 0, 0), 0.5 * a, blur=40 + 80 * lift))
        body = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), H * 0.03, H * 0.03)
        c.drawRRect(body, paint(SLATE, a))
        c.drawRRect(body, paint(FILM_EDGE, a, stroke=H * 0.02))
        # the sticks: the bottom one fixed on the slate's top edge, the top one hinged at the left
        self.stick(c, -W / 2, -H / 2 - hs * 0.98, W, hs * 0.48, a)
        op = ease_in_out(ramp(t, self.t_clap - 0.75, 0.35))       # opens ...
        u = ease_out_cubic(ramp(t, self.t_clap - 0.12, 0.12))      # ... and claps shut
        ang = -self.open_deg * op * (1 - u)
        c.save(); c.translate(-W / 2, -H / 2 - hs * 0.5); c.rotate(ang)
        self.stick(c, 0, -hs * 0.5, W, hs * 0.48, a)
        c.restore()
        c.drawCircle(-W / 2 + hs * 0.25, -H / 2 - hs * 0.5, hs * 0.14, paint(MUTE, a))     # the hinge
        # chalk rows
        pad = W * 0.06
        kk, kt, ks = self.sizes
        x0 = -W / 2 + pad
        avail = W - 2 * pad
        rows = [(self.kicker, kk, MUTE, 0.12), (self.title, kt, self.title_rgb, 0.04), (self.sub, ks, self.sub_rgb, 0.08)]
        rows = [r_ for r_ in rows if r_[0]]
        sizes = [min(H * k_, kit.fit(res, txt, avail, "cond", tr)) for txt, k_, _, tr in rows]
        lead = [sz * 1.22 for sz in sizes]
        tot = sum(lead) - lead[-1] * 0.22 if rows else 0
        y = -tot / 2
        lp = paint(CHALK, 0.35 * a, stroke=max(4, H * 0.008))
        for j, ((txt, _, rgb, tr), sz, ld) in enumerate(zip(rows, sizes, lead)):
            y += ld
            draw_text(c, res, txt, x0, y - ld * 0.22, sz, "cond", rgb, a, tr, "left")
            if j == 0 and len(rows) > 1:
                c.drawLine(-W / 2 + pad * 0.5, y - ld * 0.22 + sz * 0.28, W / 2 - pad * 0.5, y - ld * 0.22 + sz * 0.28, lp)
        c.restore()


class TapeNote(Item):
    """The editor's note: a strip of white tape stuck across the film at (x, y), w x h, rot degrees, with grease-pencil
    rows: kicker (small grey), line (big ink), accent (big cerise). Slides on with a press at t_in.
    TapeNote(x, y, w, h, t_in, kicker="END OF REEL 1", line="THE $50M NO", accent="NOT THE MISTAKE", rot=-2.0)"""
    z = 30

    def __init__(self, x, y, w, h, t_in, kicker="", line="", accent="", rot=-2.0, t_out=None, z=None, sfx=True,
                 sizes=(0.14, 0.27, 0.27), accent_t=None, accent_rgb=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rot = x, y, w, h, rot
        self.kicker, self.line, self.accent, self.sizes = kicker, line, accent, sizes
        self.accent_t, self.accent_rgb = accent_t, accent_rgb or ACCENT_DEEP     # stage 4: the accent row may come later
        rng = np.random.default_rng(int(abs(x) + abs(y)) % 9973)
        self.jag = [rng.uniform(-1, 1) for _ in range(24)]

    def bounds(self, res):
        R = max(self.w, self.h) * 0.75 + 300
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def cues(self):
        out = [("slide", self.t_in, 0.5, {}), ("pencil", self.t_in + 0.25, 0.3, {})] if (self.sfx and self.t_in > 0) else []
        if self.sfx and self.accent_t is not None:
            out.append(("pencil", self.accent_t, 0.45, {}))
        return out

    def _shape(self, W=None, H=None):
        W, H = W or self.w, H or self.h
        p = skia.Path()
        n = 12
        p.moveTo(-W / 2, -H / 2)
        p.lineTo(W / 2, -H / 2)
        for i in range(1, n):                                     # torn right end
            p.lineTo(W / 2 + self.jag[i] * H * 0.025, -H / 2 + H * i / n)
        p.lineTo(W / 2, H / 2)
        p.lineTo(-W / 2, H / 2)
        for i in range(1, n):                                     # torn left end
            p.lineTo(-W / 2 + self.jag[12 + i] * H * 0.025, H / 2 - H * i / n)
        p.close()
        return p

    def paper(self, c, res, W, H, a, sx=1.0):
        """the tape itself, W x H centred on the origin (already translated and rotated); sx < 1: still unrolling"""
        c.save(); c.translate(-W / 2, 0); c.scale(sx, 1.0); c.translate(W / 2, 0)
        shp = self._shape(W, H)
        k = H / self.h
        c.drawPath(shp.makeOffset(18 * k, 30 * k) if hasattr(shp, "makeOffset") else shp, paint((0, 0, 0), 0.4 * a, blur=30 * k))
        c.drawPath(shp, paint(PAPER, 0.97 * a))
        paper_fill(c, res, skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), 0.12 * a, 1.0)
        c.restore()

    def rows(self, c, res, W, H, rows, alphas):
        """grease-pencil rows [(text, size share of H, rgb, track)] laid out on a W x H tape; alphas per row (a row
        with alpha (a, wipe) wipes on left -> right)"""
        pad = W * 0.06
        x0, avail = -W / 2 + pad, W - 2 * pad
        sizes = [min(H * k_, kit.fit(res, txt, avail, "cond", tr)) for txt, k_, _, tr in rows]
        lead = [sz * 1.18 for sz in sizes]
        tot = sum(lead) - lead[-1] * 0.18 if rows else 0
        y = -tot / 2
        for (txt, _, rgb, tr), sz, ld, al in zip(rows, sizes, lead, alphas):
            y += ld
            a_, wipe = al if isinstance(al, tuple) else (al, 1.0)
            if a_ <= 0 or wipe <= 0:
                continue
            if wipe < 1:
                c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - 50, y - ld * 1.3, x0 + (avail + 100) * wipe, y + ld * 0.5))
            draw_text(c, res, txt, x0, y - ld * 0.18, sz, "cond", rgb, a_, tr, "left")
            if wipe < 1:
                c.restore()

    def row_list(self):
        kk, kl, ka = self.sizes
        return [r_ for r_ in ((self.kicker, kk, PAPER_MUTE, 0.12), (self.line, kl, PAPER_INK, 0.04),
                              (self.accent, ka, self.accent_rgb, 0.04)) if r_[0]]

    def row_alphas(self, t, ta):
        out = []
        for r_ in self.row_list():
            if r_[0] == self.accent and self.accent_t is not None:
                out.append((ta * ramp(t, self.accent_t, 0.12), ease_out_cubic(ramp(t, self.accent_t, 0.45))))
            else:
                out.append(ta)
        return out

    def draw(self, c, res, t):
        u = ease_out_back(ramp(t, self.t_in, 0.35), 1.2)
        a = ramp(t, self.t_in, 0.1) * self.fade(t)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        sx = 0.55 + 0.45 * clamp(u, 0, 1.2)                     # pressed on from the left: it unrolls
        self.paper(c, res, W, H, a, sx)
        ta = a * ramp(t, self.t_in + 0.2, 0.3)
        if ta > 0:
            self.rows(c, res, W, H, self.row_list(), self.row_alphas(t, ta))
        c.restore()


class ReTape(Item):
    """The finale: re-sets an editor's TapeNote bigger so it reads from far away. Until t0 it draws `src` as it is; from
    t0 over dur the tape grows to w x h, anchored at `anchor` ("left": its left end stays put, "right": its right end),
    and over the second half its rows cross-fade to two big rows (line: ink, accent: cerise). pulses = [(t, amp, dur)]
    swell it about its centre. Replace src in film.items with the ReTape.
    ReTape(src, w, h, t0, line=, accent=, anchor="left", dur=1.3, ks=(0.30, 0.40), pulses=())"""

    def __init__(self, src, w, h, t0, line="", accent="", anchor="left", dur=1.3, ks=(0.30, 0.40), pulses=(), z=None,
                 dy=0.0):
        super().__init__(src.t_in, src.t_out, z if z is not None else src.z, src.sfx)
        self.src, self.w, self.h, self.t0, self.dur, self.anchor, self.dy = src, w, h, t0, dur, anchor, dy
        self.big = [(line, ks[0], PAPER_INK, 0.04), (accent, ks[1], ACCENT_DEEP, 0.04)]
        self.pulses = list(pulses)

    def visible(self, t):
        return self.src.visible(t)

    def target(self):
        """centre of the re-set tape (its anchored end stays where the small one's was)"""
        s = self.src
        if self.anchor == "left":
            x = s.x - s.w / 2 + self.w / 2
        else:
            x = s.x + s.w / 2 - self.w / 2
        return x, s.y + self.dy

    def bounds(self, res):
        x, y = self.target()
        R = max(self.w, self.h) * 0.75 + 600
        return skia.Rect.MakeLTRB(min(x, self.src.x) - R, min(y, self.src.y) - R, max(x, self.src.x) + R, max(y, self.src.y) + R)

    def cues(self):
        return self.src.cues() if self.sfx else []

    def draw(self, c, res, t):
        if t < self.t0:
            self.src.draw(c, res, t)
            return
        s = self.src
        a = s.fade(t)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.t0, self.dur))
        x1, y1 = self.target()
        x, y = s.x + (x1 - s.x) * u, s.y + (y1 - s.y) * u
        W, H = s.w + (self.w - s.w) * u, s.h + (self.h - s.h) * u
        k = 1.0
        for tp, amp, d in self.pulses:
            if tp <= t < tp + d:
                k *= 1 + amp * math.sin(math.pi * (t - tp) / d)
        m = ease_in_out(ramp(t, self.t0 + self.dur * 0.45, self.dur * 0.55))
        c.save(); c.translate(x, y); c.rotate(s.rot); c.scale(k, k)
        s.paper(c, res, W, H, a)
        if m < 1:
            s.rows(c, res, W, H, s.row_list(), [al * (1 - m) if not isinstance(al, tuple) else (al[0] * (1 - m), al[1])
                                                for al in s.row_alphas(t, a)])
        if m > 0:
            s.rows(c, res, W, H, self.big, [a * m, a * m])
        c.restore()


class Bill(Item):
    """A generic bill (an ILLUSTRATION, no brand): white paper w x h centred at (x, y), a title row and line items
    [(label, bar share 0..1)]: the label in dark caps and the amount as a grey bar (never a made-up figure). Rises in at
    t_in. row_y(i), label_span(i) -> (x0, x1) for rings and strikes.  Bill(x, y, w, h, t_in, title=, rows=[...])"""
    z = 18

    def __init__(self, x, y, w, h, t_in, title="", sub="", rows=(), size=120, rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.title, self.sub, self.rows_, self.size, self.rot = x, y, w, h, title, sub, list(rows), size, rot
        self.texts = [{"text": title}, {"text": sub}] + [{"text": r[0]} for r in self.rows_]

    def bounds(self, res):
        R = max(self.w, self.h) * 0.75 + 200
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def check_rect(self, res):
        return (self.x - self.w / 2, self.y - self.h / 2, self.x + self.w / 2, self.y + self.h / 2), "Bill"

    def texts_for_check(self, res):
        return [("BILL " + self.title, self.size * 0.8, "cond", (self.x, self.y))] + \
               [("BILL " + r[0], self.size, "cond", (self.x, self.y)) for r in self.rows_]

    def cues(self):
        return [("pop", self.t_in, 0.4, {})] if (self.sfx and self.t_in > 0) else []

    def pad(self):
        return self.w * 0.07

    def row_y(self, i):
        """baseline of row i (world)"""
        top = self.y - self.h / 2
        return top + self.h * 0.36 + i * self.size * 1.75

    def label_span(self, res, i):
        x0 = self.x - self.w / 2 + self.pad()
        return x0, x0 + text_width(res, self.rows_[i][0], self.size, "cond", 0.05)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.4))
        a = self.fade(t) * clamp(u * 2)
        if a <= 0:
            return
        W, H = self.w, self.h
        c.save(); c.translate(self.x, self.y + (1 - u) * 80); c.rotate(self.rot); c.translate(-self.x, -self.y)
        r = skia.Rect.MakeXYWH(self.x - W / 2, self.y - H / 2, W, H)
        c.drawRect(r.makeOffset(20, 34), paint((0, 0, 0), 0.4 * a, blur=40))
        c.drawRect(r, paint(PAPER, a))
        paper_fill(c, res, r, 0.12 * a, 1.0)
        pad = self.pad()
        x0, x1 = self.x - W / 2 + pad, self.x + W / 2 - pad
        top = self.y - H / 2
        draw_text(c, res, self.title, x0, top + H * 0.11, self.size * 0.82, "cond", PAPER_INK, a, 0.1, "left")
        if self.sub:
            draw_text(c, res, self.sub, x0, top + H * 0.11 + self.size * 0.8, self.size * 0.6, "cond", PAPER_MUTE, a, 0.1, "left")
        c.drawLine(x0, top + H * 0.21, x1, top + H * 0.21, paint(PAPER_MUTE, 0.6 * a, stroke=6))
        for i, (lab, share) in enumerate(self.rows_):
            y = self.row_y(i)
            draw_text(c, res, lab, x0, y, self.size, "cond", PAPER_INK, a, 0.05, "left")
            bw = (x1 - x0) * 0.26 * share
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x1 - bw, y - self.size * 0.62, x1, y - self.size * 0.1), 14, 14),
                        paint(PAPER_MUTE, 0.55 * a))
            c.drawLine(x0, y + self.size * 0.42, x1, y + self.size * 0.42, paint(PAPER_MUTE, 0.25 * a, stroke=4))
        c.restore()


# ====================================================================== the unit chart: ONE TOKEN = $100M

def draw_token(c, kind, x, y, cell, style, a, frac=1.0, s=1.0, outline=True):
    """One token centred in its cell at (x, y): kind 'disc' (Netflix) or 'case' (Blockbuster). style: 'ink',
    'accent', 'ghost', 'dim', 'loss' (money lost: a faint cerise fill with a dashed cerise edge). frac < 1 draws a cut
    token (a disc as a pie sector from 12 o'clock, a case as a stub from the bottom) with the rest of it as a dashed
    outline (outline=False: no outline, for a part painted over a whole token)."""
    if a <= 0 or frac <= 0:
        return
    fill = ACCENT_FILL if style == "accent" else INK
    if style == "dim":
        a *= 0.28
    c.save(); c.translate(x, y); c.scale(s, s)
    if kind in ("frame", "light"):          # stage 3: a film frame (= 1,000 titles) / a lit shop window (= 100 stores)
        w, h = cell, cell * (0.78 if kind == "frame" else 0.66)
        rect = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        if style == "ghost":
            p = paint(GHOST, a, stroke=max(3, cell * 0.05)); p.setPathEffect(skia.DashPathEffect.Make([cell * 0.14, cell * 0.1], 0))
            c.drawRRect(skia.RRect.MakeRectXY(rect, cell * 0.06, cell * 0.06), p)
        elif kind == "frame":
            c.drawRRect(skia.RRect.MakeRectXY(rect, cell * 0.06, cell * 0.06), paint(fill, a))
            c.drawRect(skia.Rect.MakeLTRB(-w * 0.4, -h * 0.26, w * 0.4, h * 0.26), paint(WINDOW, a))
            for k in range(4):                                       # perforations
                px_ = -w * 0.36 + k * w * 0.24
                for e in (-1, 1):
                    c.drawRect(skia.Rect.MakeXYWH(px_ - w * 0.045, e * h * 0.38 - h * 0.05, w * 0.09, h * 0.1), paint(WINDOW, a))
        else:
            c.drawRect(rect.makeOutset(cell * 0.06, cell * 0.06), paint(fill, 0.22 * a, blur=cell * 0.2))
            c.drawRect(rect, paint(fill, a))
            c.drawLine(0, -h / 2, 0, h / 2, paint(WINDOW, 0.55 * a, stroke=max(2, cell * 0.05)))
            c.drawLine(-w / 2, -h * 0.12, w / 2, -h * 0.12, paint(WINDOW, 0.35 * a, stroke=max(2, cell * 0.035)))
        c.restore()
        return
    if style == "loss":
        if kind == "disc":
            r = cell * 0.5
            path = skia.Path()
            if frac >= 0.999:
                path.addCircle(0, 0, r)
            else:
                path.moveTo(0, 0); path.arcTo(skia.Rect.MakeLTRB(-r, -r, r, r), -90, 360 * frac, False); path.close()
        else:
            w, h = cell * 0.74, cell
            hh = h * min(frac, 1.0)
            path = skia.Path(); path.addRect(skia.Rect.MakeXYWH(-w / 2, h / 2 - hh, w, hh))
        c.drawPath(path, paint(ACCENT_FILL, 0.26 * a))
        c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
        _hatch(c, path.getBounds(), ACCENT, 0.55 * a, spacing=max(6, cell * 0.07), width=max(2, cell * 0.012), frame=False)
        c.restore()
        lp = paint(ACCENT, a, stroke=max(3, cell * 0.022)); lp.setPathEffect(skia.DashPathEffect.Make([cell * 0.06, cell * 0.04], 0))
        c.drawPath(path, lp)
        c.restore()
        return
    if kind == "disc":
        r = cell * 0.5
        if style == "ghost":
            p = paint(GHOST, a, stroke=max(3, cell * 0.06)); p.setPathEffect(skia.DashPathEffect.Make([cell * 0.18, cell * 0.12], 0))
            c.drawCircle(0, 0, r * 0.94, p)
        elif frac >= 0.999:
            c.drawCircle(0, 0, r, paint(fill, a))
            c.drawCircle(0, 0, r * 0.62, paint(WINDOW, 0.16 * a, stroke=max(2, cell * 0.03)))
            c.drawCircle(0, 0, r * 0.17, paint(WINDOW, a))
        else:
            ov = skia.Rect.MakeLTRB(-r, -r, r, r)
            path = skia.Path(); path.moveTo(0, 0); path.arcTo(ov, -90, 360 * frac, False); path.close()
            c.drawPath(path, paint(fill, a))
            c.drawCircle(0, 0, r * 0.17, paint(WINDOW, a))
            if outline:
                gp = paint(GHOST, 0.8 * a, stroke=max(3, cell * 0.05)); gp.setPathEffect(skia.DashPathEffect.Make([cell * 0.14, cell * 0.1], 0))
                c.drawCircle(0, 0, r * 0.94, gp)
    else:
        w, h = cell * 0.74, cell
        rect = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        if style == "ghost":
            p = paint(GHOST, a, stroke=max(3, cell * 0.06)); p.setPathEffect(skia.DashPathEffect.Make([cell * 0.18, cell * 0.12], 0))
            c.drawRRect(skia.RRect.MakeRectXY(rect, cell * 0.06, cell * 0.06), p)
        else:
            hh = h * min(frac, 1.0)
            r2 = skia.Rect.MakeXYWH(-w / 2, h / 2 - hh, w, hh)
            c.drawRRect(skia.RRect.MakeRectXY(r2, cell * 0.06, cell * 0.06), paint(fill, a))
            if frac >= 0.999:
                c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w * 0.16, h), paint(WINDOW, 0.22 * a))          # the spine
                c.drawRect(skia.Rect.MakeXYWH(-w * 0.18, -h * 0.30, w * 0.56, h * 0.22), paint(WINDOW, 0.3 * a))   # the label
            elif outline:
                gp = paint(GHOST, 0.8 * a, stroke=max(3, cell * 0.05)); gp.setPathEffect(skia.DashPathEffect.Make([cell * 0.14, cell * 0.1], 0))
                c.drawRRect(skia.RRect.MakeRectXY(rect, cell * 0.06, cell * 0.06), gp)
    c.restore()


class Tokens(Item):
    """A unit chart, ONE TOKEN = $100M: a pile of `kind` tokens ('disc' = Netflix, 'case' = Blockbuster), `cols` a
    row, filled left -> right and bottom -> top from (x, y) = the pile's BOTTOM-LEFT corner; cell = a token's size,
    gap between cells. counts = [(t, n, dur)]: from t the pile moves to n tokens over dur, token by token in order
    (a fill when n grows, a rewind when it shrinks; n may be fractional: the token at floor(n) is drawn cut). Before
    the first count: none (or `ghost` dashed slots). paint = [(a, b, t, style)]: tokens a..b-1 take `style`
    ('ink' | 'accent' | 'ghost' | 'dim') from t (0.25 s fade). ghost=(n, t0, t1): dashed slots for n tokens show from
    t0 to t1. Tokens(x, y, "disc", 26, 52, t_in, counts=[(t, 452, 1.2)])"""
    z = 24

    def __init__(self, x, y, kind, cols, cell, t_in, counts=(), paint=(), gap=None, ghost=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.kind, self.cols, self.cell = x, y, kind, cols, cell
        self.gap = cell * 0.18 if gap is None else gap
        self.counts = sorted(counts)
        self.paints = sorted(paint, key=lambda p: p[2])
        self.ghost = ghost
        self.nmax = max([n for _, n, _ in self.counts] + ([ghost[0]] if ghost else [0]))

    @property
    def pitch(self):
        return self.cell + self.gap

    def cell_xy(self, i):
        """centre of token i"""
        r, k = divmod(i, self.cols)
        return self.x + k * self.pitch + self.cell / 2, self.y - r * self.pitch - self.cell / 2

    def rows(self, n=None):
        n = self.nmax if n is None else n
        return max(1, math.ceil(n / self.cols))

    def top_y(self, n=None):
        """y of the top edge of the pile at n tokens (default: the largest count)"""
        return self.y - self.rows(n) * self.pitch + self.gap

    def width(self):
        return self.cols * self.pitch - self.gap

    def bounds(self, res):
        h = self.rows() * self.pitch
        return skia.Rect.MakeLTRB(self.x - 300, self.y - h - 300, self.x + self.width() + 300, self.y + 300)

    def cues(self):
        if not self.sfx:
            return []
        out = []
        prev = 0.0
        for t, n, d in self.counts:
            if t > 0:
                out.append(("ticks" if n > prev else "whoosh", t, 0.35 if n > prev else 0.25, {}))
            prev = n
        return out

    def state(self, t):
        """(c, target, prev): the continuous count shown at t, the count being moved to and the one moved from"""
        prev, c_, target = 0.0, 0.0, 0.0
        for (t0, n, d) in self.counts:
            if t < t0:
                break
            u = ease_in_out(ramp(t, t0, max(d, 1e-3)))
            c_ = prev + (n - prev) * u
            target = n
            prev = n
        return c_, target

    def style(self, i, t):
        """(style, fade-in alpha, coverage): a range may end on a fraction (paint (0, 1.8, ...)): token 1 is then
        covered 0.8 (a case from the bottom up, a disc as a sector), the rest of it stays ink."""
        st, a, cov, self._prev = "ink", 1.0, 1.0, "ink"
        for (lo, hi, tp, sty) in self.paints:
            if lo <= i < hi and t >= tp:
                self._prev = st                        # stage 3: a second paint fades from the first, not from ink
                st = sty
                a = ramp(t, tp, 0.25)
                cov = min(1.0, hi - i)
        return st, a, cov

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.2) * self.fade(t)
        if a <= 0:
            return
        if self.ghost:
            gn, g0, g1 = self.ghost
            ga = a * ramp(t, g0, 0.3) * (1 - ramp(t, g1, 0.3) if g1 is not None else 1)
            if ga > 0:
                for i in range(int(math.ceil(gn))):
                    x, y = self.cell_xy(i)
                    draw_token(c, self.kind, x, y, self.cell, "ghost", ga * 0.8)
        cur, target = self.state(t)
        if cur <= 0:
            return
        whole, frac = int(math.floor(target + 1e-9)), target - math.floor(target + 1e-9)
        n_draw = int(math.ceil(cur - 1e-9))
        for i in range(n_draw):
            x, y = self.cell_xy(i)
            f = 1.0 if i < whole else (frac if (i == whole and frac > 1e-6) else 1.0)
            pop = clamp((cur - i) * 1.5)
            s = 0.55 + 0.45 * ease_out_back(pop, 1.6) if pop < 1 else 1.0
            st, sa, cov = self.style(i, t)
            if st != "ink" and cov < 0.999:
                draw_token(c, self.kind, x, y, self.cell, "ink", a, f, s)
                draw_token(c, self.kind, x, y, self.cell, st, a * sa, min(f, cov), s, outline=False)
            elif sa < 1 and (st != "ink" or self._prev != "ink"):          # (stage 4: a paint back to ink fades too)
                draw_token(c, self.kind, x, y, self.cell, self._prev, a * (1 - sa), f, s)
                draw_token(c, self.kind, x, y, self.cell, st, a * sa, f, s)
            else:
                draw_token(c, self.kind, x, y, self.cell, st, a, f, s)


# ====================================================================== small drawings

class Case(Item):
    """One drawn rental case (generic, no brand) standing upright at (x, y) (centre), width w (height 1.42 w): a dark
    plastic shell, a pale insert with `title` (cond), optional cerise round `sticker` (e.g. LATE) from t_sticker, and
    an optional paper `tag` on a string hanging from its right edge from t_tag. Case(x, y, w, t_in, title="APOLLO 13")"""
    z = 16

    def __init__(self, x, y, w, t_in, title="", sticker=None, t_sticker=None, tag=None, t_tag=None, rot=0.0, t_out=None,
                 z=None, sfx=True, tag_size=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.rot = x, y, w, rot
        self.title, self.sticker, self.tag = title, sticker, tag
        self.t_sticker = t_sticker if t_sticker is not None else t_in + 0.3
        self.t_tag = t_tag if t_tag is not None else t_in + 0.3
        self.tag_size = tag_size

    def bounds(self, res):
        R = self.w * 2.2 + 400
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R + self.w, self.y + R)

    def cues(self):
        out = [("pop", self.t_in, 0.45, {})] if (self.sfx and self.t_in > 0) else []
        if self.sfx and self.sticker:
            out.append(("stamp", self.t_sticker, 0.45, {}))
        return out

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        w = self.w; h = w * 1.42
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.0 * lift); c.scale(s, s)
        c.drawRect(skia.Rect.MakeXYWH(-w / 2 + 20, -h / 2 + 34, w, h), paint((0, 0, 0), 0.45 * a, blur=30))
        shell = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), w * 0.04, w * 0.04)
        c.drawRRect(shell, paint((58, 55, 56), a))
        ins = skia.Rect.MakeXYWH(-w / 2 + w * 0.07, -h / 2 + w * 0.07, w * 0.86, h - w * 0.14)
        c.drawRect(ins, paint((214, 210, 202), a))
        c.drawRect(skia.Rect.MakeXYWH(ins.left(), ins.top() + ins.height() * 0.62, ins.width(), ins.height() * 0.38), paint((96, 92, 90), 0.55 * a))
        if self.title:
            sz = min(w * 0.2, kit.fit(res, self.title, ins.width() * 0.86, "cond", 0.05))
            draw_text(c, res, self.title, 0, ins.top() + ins.height() * 0.3, sz, "cond", PAPER_INK, a, 0.05, "center")
        if self.sticker:
            sa = a * ramp(t, self.t_sticker, 0.12)
            if sa > 0:
                ss = 1.5 - 0.5 * ease_out_cubic(ramp(t, self.t_sticker, 0.18))
                c.save(); c.translate(w * 0.24, -h * 0.02); c.rotate(-12); c.scale(ss, ss)
                c.drawCircle(0, 0, w * 0.26, paint(ACCENT_FILL, sa))
                tsz = min(w * 0.16, kit.fit(res, self.sticker, w * 0.4, "cond", 0.04))
                draw_text(c, res, self.sticker, 0, tsz * 0.36, tsz, "cond", (255, 255, 255), sa, 0.04, "center")
                c.restore()
        c.restore()
        if self.tag:
            ta = self.fade(t) * ramp(t, self.t_tag, 0.2)
            if ta > 0:
                sw = ease_out_back(ramp(t, self.t_tag, 0.5), 1.3)
                ax, ay = self.x + w / 2 - w * 0.06, self.y - h * 0.36
                tsz = self.tag_size or w * 0.2
                tw_ = text_width(res, self.tag, tsz, "cond", 0.04) + tsz * 0.9
                tx, ty = ax + w * 0.5, ay + h * 0.22
                c.save(); c.translate(ax, ay); c.rotate(-18 * (1 - sw))
                sp = paint(PAPER_MUTE, ta, stroke=max(4, w * 0.012))
                c.drawLine(0, 0, tx - ax, ty - ay - tsz * 0.7, sp)
                rr = skia.Rect.MakeXYWH(tx - ax, ty - ay - tsz * 1.2, tw_, tsz * 1.5)
                c.drawRect(rr.makeOffset(10, 16), paint((0, 0, 0), 0.4 * ta, blur=16))
                c.drawRect(rr, paint(PAPER, ta))
                c.drawCircle(rr.left() + tsz * 0.25, rr.centerY(), tsz * 0.1, paint(PAPER_MUTE, ta))
                draw_text(c, res, self.tag, rr.left() + tsz * 0.5, rr.bottom() - tsz * 0.42, tsz, "cond", ACCENT_DEEP, ta, 0.04, "left")
                c.restore()


class Rewind(Item):
    """The rewind glyph ◀◀ (two triangles) of height h centred at (x, y), pops in at t_in. rgb defaults to INK."""
    z = 60

    def __init__(self, x, y, h, t_in, rgb=INK, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.h, self.rgb = x, y, h, rgb

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.h * 1.5, self.y - self.h, self.x + self.h * 1.5, self.y + self.h)

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.3)
        a = self.fade(t) * clamp(u * 3)
        if a <= 0:
            return
        s = 0.7 + 0.3 * ease_out_back(u, 1.8)
        h = self.h * s
        p = paint(self.rgb, a)
        for k in (0, 1):
            x0 = self.x + (k - 0.5) * h * 0.95 * 0.8 + h * 0.4
            path = skia.Path()
            path.moveTo(x0, self.y - h / 2); path.lineTo(x0 - h * 0.85, self.y); path.lineTo(x0, self.y + h / 2); path.close()
            c.drawPath(path, p)


class Strike(Item):
    """A grease-pencil strike through a rect: two slightly crooked strokes that draw on (cerise). Strike(x0, y0, x1,
    y1, t_in, dur=0.35, width=26)"""
    z = 66

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.35, width=26, rgb=ACCENT, t_out=None, z=None, sfx=True, passes=2):
        super().__init__(t_in, t_out, z, sfx)
        self.r = (x0, y0, x1, y1); self.dur, self.wd, self.rgb, self.passes = dur, width, rgb, passes

    def bounds(self, res):
        x0, y0, x1, y1 = self.r
        return skia.Rect.MakeLTRB(min(x0, x1) - 200, min(y0, y1) - 200, max(x0, x1) + 200, max(y0, y1) + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.5, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        x0, y0, x1, y1 = self.r
        for k in range(self.passes):
            u = ease_out_cubic(ramp(t, self.t_in + k * self.dur * 0.7, self.dur))
            if u <= 0 or a <= 0:
                continue
            dy = (k - 0.5) * (y1 - y0) * 0.18
            p = paint(self.rgb, a * (0.95 - 0.15 * k), stroke=self.wd * (1 - 0.2 * k)); p.setStrokeCap(skia.Paint.kRound_Cap)
            path = skia.Path(); path.moveTo(x0, (y0 + y1) / 2 + dy + (y1 - y0) * 0.1)
            path.quadTo((x0 + x1) / 2, (y0 + y1) / 2 + dy - (y1 - y0) * 0.12, x1, (y0 + y1) / 2 + dy - (y1 - y0) * 0.06)
            c.drawPath(partial_path(path, u), p)


# ====================================================================== copied (recoloured)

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
    dash=(on, off): only a dashed outline that fades in (a 'ghost' / an empty slot); width = its stroke."""
    z = 20

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.6, rgb=None, grow="right", radius=10, dash=None, width=12,
                 alpha=1.0, t_out=None, z=None, sfx=False, ease=ease_out_cubic, **style):
        super().__init__(t_in, t_out, z, sfx)
        self.ease = ease                                   # stage 3: e.g. a gentle linear growth over several seconds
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
        u = self.ease(ramp(t, self.t_in, self.dur)); a = self.fade(t) * self.alpha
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
    """A rectangle filled with diagonal hatching that grows on (orange by default: a gap that is growth; ICE: melted).
    Hatch(x0, y0, x1, y1, t_in, dur=0.5, rgb=ACCENT, grow="right" | "left" | "up" | "down", spacing=40, width=7)"""
    z = 22

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.5, rgb=ACCENT, grow="right", spacing=40, width=7, frame=True, alpha=1.0, t_out=None,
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


class Bracket(Item):
    """A bracket drawn on left -> right: a line from x0 to x1 at y with end ticks `tick` long (positive = ticks point
    down, negative = up). Bracket(x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=ACCENT)"""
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


class Words(Item):
    """One line of type in several colours: runs = [(text, rgb), ...] drawn side by side (cond caps), rises in like
    kit Txt. (x, y) = baseline anchor (align left / center / right of the whole line). width(res)."""
    z = 70

    def __init__(self, runs, x, y, size, t_in=0.0, align="left", track=0.04, font="cond", t_out=None, z=None, max_w=None):
        super().__init__(t_in, t_out, z, False)
        self.runs, self.x, self.y, self.size, self.align, self.track, self.font, self.max_w = list(runs), x, y, size, align, track, font, max_w

    def _size(self, res):
        if not self.max_w:
            return self.size
        return min(self.size, kit.fit(res, "".join(t for t, _ in self.runs), self.max_w, self.font, self.track))

    def width(self, res):
        sz = self._size(res)
        return sum(text_width(res, t, sz, self.font, self.track) for t, _ in self.runs)

    def bounds(self, res):
        w = self.width(res)
        x0 = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        return skia.Rect.MakeLTRB(x0 - 150, self.y - self.size * 1.3, x0 + w + 150, self.y + self.size * 0.6)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.22) * self.fade(t)
        if a <= 0:
            return
        sz = self._size(res)
        w = self.width(res)
        x = self.x - w / 2 if self.align == "center" else self.x - w if self.align == "right" else self.x
        y = self.y + (1 - ease_out_cubic(ramp(t, self.t_in, 0.35))) * sz * 0.22
        for txt, rgb in self.runs:
            draw_text(c, res, txt, x, y, sz, self.font, rgb, a, self.track, "left")
            x += text_width(res, txt, sz, self.font, self.track)


class Grow(Item):
    """Scales another item about an anchor (ax, ay): drawn at s0 until t0, grows to s1 over dur, then stays; optional
    pulses (t, amp, dur) add a brief swell. Replace the child in film.items with the Grow (copied from L021).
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
            draw_text(c, res, ln, lx, self._ty(k), self.size, "serif", PAPER_INK, a, 0.0, "left")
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
            draw_text(c, res, self.name, lx, y, size, self.nf, PAPER_INK, na, 0.0, "left")
        c.drawLine(lx, y + self.ls * 0.5, W / 2 - self.pad, y + self.ls * 0.5, paint(PAPER_MUTE, 0.6 * a, stroke=6))
        y += self.ls * 0.5
        for ln in self.lines:
            txt, lt = ln[0], ln[1]
            rgb = ln[2] if len(ln) > 2 else PAPER_INK
            fnt = ln[3] if len(ln) > 3 else "cond"            # "serif" for a line that must keep lowercase (from NeXT)
            y += self.ls * 1.36
            la = a * ramp(t, lt, 0.22)
            if la > 0:
                tr = 0.04 if fnt == "cond" else 0.0
                size = min(self.ls * (1.12 if fnt != "cond" else 1.0), kit.fit(res, txt, wd, fnt, tr))
                draw_text(c, res, txt, lx, y, size, fnt, rgb, la, tr, "left")
        c.restore()


class QuoteSlip(Item):
    """White paper carrying ONE quoted passage in serif (the lines you give it), a red opening quote mark and a small
    source line under a rule. A typeset quote, NOT a facsimile: only words really said or written; list it in
    photos.json recreations.  QuoteSlip(x, y, w, h, t_in, lines=[...], source="...", size=150, rot=0.0)
    spans(res) -> [((cx, cy), width), ...]: the middle of each line of type in world px (rotation applied)."""
    z = 12

    def __init__(self, x, y, w, h, t_in, lines=(), source="", size=150, rot=0.0, mark=ACCENT, t_out=None, z=None, sfx=True,
                 src_size=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.source, self.size, self.rot, self.mark = x, y, w, h, list(lines), source, size, rot, mark
        self.src_size = src_size          # stage 2: a source that must read at 1080p (>= 18 px caps): pass e.g. 66 and
        self.pad = w * 0.085              # split it over two lines with "\n"
        self.lead = size * 1.26
        self.y0 = -h / 2 + h * 0.2 + size * 0.75

    def _size(self, res):
        return min([self.size] + [kit.fit(res, ln, self.w - 2 * self.pad, "serif", 0.0) for ln in self.lines])

    def src_lines(self, res):
        """[(text, size)] of the source line(s) (split on '\\n')."""
        if not self.source:
            return []
        sz = self._size(res)
        cap = self.src_size or sz * 0.42
        lns = self.source.split("\n")
        ss = min([cap] + [kit.fit(res, ln, self.w - 2 * self.pad, "cond", 0.07) for ln in lns])
        return [(ln, ss) for ln in lns]

    def spare(self, res):
        """gap (world px) between the last quoted line's baseline and the source's rule: keep it >= 0.3 x the type"""
        sz = self._size(res)
        sl = self.src_lines(res)
        if not sl:
            return 999
        ss = sl[0][1]
        yb = self.h / 2 - self.h * 0.085
        rule = yb - (len(sl) - 1) * ss * 1.22 - max(sz * 0.55, ss * 1.3)
        return rule - (self.y0 + (len(self.lines) - 1) * self.lead)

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
            draw_text(c, res, ln, lx, self.y0 + k * self.lead, sz, "serif", PAPER_INK, a, 0.0, "left")
        sl = self.src_lines(res)
        if sl:
            yb = H / 2 - H * 0.085
            ss = sl[0][1]
            ry = yb - (len(sl) - 1) * ss * 1.22 - max(sz * 0.55, ss * 1.3)
            c.drawLine(lx, ry, W / 2 - self.pad, ry, paint(PAPER_MUTE, 0.6 * a, stroke=6))
            for j, (ln, s_) in enumerate(sl):
                draw_text(c, res, ln, lx, yb - (len(sl) - 1 - j) * ss * 1.22, s_, "cond", PAPER_MUTE, a, 0.07, "left")
        c.restore()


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


# ====================================================================== stage 2 (chapters 2-3)

class BigToken(Item):
    """ONE big token (the film's unit drawn large, ONE TOKEN = $100M): a dashed outline of the whole token (ghost=True)
    and the part `frac` that is there, swept in from 12 o'clock over `sweep` s (a picture, not a number: fine to sweep).
    kind 'disc' (Netflix) or 'case' (Blockbuster); style 'ink' | 'accent' | 'loss' (a faint hatched cerise part with a
    dashed cerise edge: money lost). (x, y) = centre, d = the token's size (a disc's diameter, a case's height).
    BigToken(x, y, 640, t_in, frac=0.36, style="ink", ghost=True, t_ghost=None)"""
    z = 24

    def __init__(self, x, y, d, t_in, kind="disc", frac=1.0, style="ink", ghost=True, t_ghost=None, sweep=0.5, t_out=None,
                 z=None, sfx=True):
        super().__init__(t_in if t_ghost is None else min(t_in, t_ghost), t_out, z, sfx)
        self.x, self.y, self.d, self.kind, self.frac, self.style, self.ghost = x, y, d, kind, frac, style, ghost
        self.t_fill, self.t_ghost, self.sweep = t_in, (t_in if t_ghost is None else t_ghost), sweep

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.d, self.y - self.d, self.x + self.d, self.y + self.d)

    def cues(self):
        return [("pop", self.t_fill, 0.4, {})] if (self.sfx and self.t_fill > 0) else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        d = self.d
        if self.ghost:
            ga = a * ramp(t, self.t_ghost, 0.3)
            if ga > 0:
                p = paint(GHOST, ga, stroke=max(6, d * 0.012)); p.setPathEffect(skia.DashPathEffect.Make([d * 0.04, d * 0.028], 0))
                if self.kind == "disc":
                    c.drawCircle(self.x, self.y, d * 0.5, p)
                    c.drawCircle(self.x, self.y, d * 0.085, p)
                else:
                    w = d * 0.74
                    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(self.x - w / 2, self.y - d / 2, w, d), d * 0.05, d * 0.05), p)
        u = ease_in_out(ramp(t, self.t_fill, self.sweep))
        fa = a * ramp(t, self.t_fill, 0.12)
        if u > 0 and fa > 0:
            draw_token(c, self.kind, self.x, self.y, d, self.style, fa, max(0.004, self.frac * u), 1.0, outline=False)


class Sticker(Item):
    """A round sticker slapped on (scale 1.5 -> 1, a stamp sound): cerise with white type by default ('LATE'). `text`
    may hold '\\n'. flip_t: the sticker flips over (0.5 s) and shows its back: `back` text on back_rgb (white paper
    with cerise type by default): the fee customers hated turned into the selling point.
    Sticker(x, y, r, t_in, text="LATE", rot=-12, flip_t=None, back="NO LATE\\nFEES")"""
    z = 62

    def __init__(self, x, y, r, t_in, text="LATE", rgb=ACCENT_FILL, text_rgb=(255, 255, 255), rot=-12.0, flip_t=None, back="",
                 back_rgb=PAPER, back_text_rgb=ACCENT_DEEP, t_out=None, z=None, sfx=True, shake=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.text, self.rgb, self.text_rgb, self.rot = x, y, r, text, rgb, text_rgb, rot
        self.flip_t, self.back, self.back_rgb, self.back_text_rgb, self.shake = flip_t, back, back_rgb, back_text_rgb, shake

    def bounds(self, res):
        R = self.r * 1.8 + 200
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def cues(self):
        out = [("stamp", self.t_in, 0.7, {})] if self.sfx else []
        if self.sfx and self.flip_t is not None:
            out.append(("whoosh", self.flip_t, 0.35, {}))
        return out

    def shakes(self):
        return [(self.t_in + 0.08, 6, 0.25)] if self.shake else []

    def _face(self, c, res, text, rgb, trgb, a):
        r = self.r
        c.drawCircle(0, 0, r, paint(rgb, a))
        c.drawCircle(0, 0, r * 0.9, paint(trgb, 0.35 * a, stroke=max(4, r * 0.02)))
        lns = text.split("\n")
        n = len(lns)
        sz = min([r * (0.62 if n == 1 else 0.44)] + [kit.fit(res, ln, r * (1.5 if n == 1 else 1.42), "cond", 0.04) for ln in lns])
        lead = sz * 1.02
        y0 = -(n - 1) * lead / 2 + sz * 0.36
        for j, ln in enumerate(lns):
            draw_text(c, res, ln, 0, y0 + j * lead, sz, "cond", trgb, a, 0.04, "center")

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.12)
        if a <= 0:
            return
        ss = 1.5 - 0.5 * ease_out_cubic(ramp(t, self.t_in, 0.18))
        sx, back, lift = 1.0, False, 0.0
        if self.flip_t is not None and t >= self.flip_t:
            u = ease_in_out(ramp(t, self.flip_t, 0.5))
            sx = abs(math.cos(math.pi * u))
            back = u >= 0.5
            lift = math.sin(math.pi * u)
        c.save(); c.translate(self.x, self.y - 60 * lift); c.rotate(self.rot + (8 * lift)); c.scale(ss * (1 + 0.12 * lift), ss * (1 + 0.12 * lift))
        c.drawCircle(14 + 40 * lift, 22 + 60 * lift, self.r * max(sx, 0.05), paint((0, 0, 0), 0.4 * a, blur=24 + 40 * lift))
        c.scale(max(sx, 0.02), 1.0)
        if back:
            self._face(c, res, self.back, self.back_rgb, self.back_text_rgb, a)
        else:
            self._face(c, res, self.text, self.rgb, self.text_rgb, a)
        c.restore()


def _moon(c, x, y, r, rgb, bg, a):
    """a crescent moon (a night): a disc with a disc of the background bitten out of its upper right"""
    c.drawCircle(x, y, r, paint(rgb, a))
    c.drawCircle(x + r * 0.42, y - r * 0.26, r * 0.86, paint(bg, a))


class DayStrip(Item):
    """A short strip of film whose frames are DAYS: the strip runs on frame by frame as the days pass (no empty slots:
    a frame appears on its own cue). cells = [dict(t=, icon='moon' | 'case' | None, text='NIGHT 1', style='ink' |
    'accent')]; due = dict(after=k, t=, label='DUE BACK'): a dashed line in the gap after cell k with its label above.
    (x, y) = the strip's LEFT end, its centre line. DayStrip(x, y, cells, t_in, cw=300, ch=380, gap=40, due=None)"""
    z = 22

    def __init__(self, x, y, cells, t_in, cw=300, ch=380, gap=40, due=None, t_out=None, z=None, sfx=True, full=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cells, self.cw, self.ch, self.gap, self.due = x, y, list(cells), cw, ch, gap, due
        self.edge = ch * 0.3
        self.full = full            # stage 3: the whole strip lies there from t_in, frames not yet exposed are black

    def cell_x(self, i):
        """centre x of cell i"""
        return self.x + self.gap + i * (self.cw + self.gap) + self.cw / 2

    def right(self, n=None):
        n = len(self.cells) if n is None else n
        return self.x + self.gap + n * (self.cw + self.gap)

    def bounds(self, res):
        h = self.ch / 2 + self.edge + 400
        return skia.Rect.MakeLTRB(self.x - 300, self.y - h, self.right() + 300, self.y + h)

    def cues(self):
        if not self.sfx:
            return []
        out = [("pop", d["t"], 0.35, {}) for d in self.cells if d["t"] > 0]
        if self.due and self.due["t"] > 0:
            out.append(("pencil", self.due["t"], 0.35, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        shown = 0.0                                                 # how far the strip has run (in cells, animated)
        for i, d in enumerate(self.cells):
            if t >= d["t"]:
                shown = i + ease_out_cubic(ramp(t, d["t"], 0.3))
        if self.full:
            shown = float(len(self.cells)) if t >= self.t_in else 0.0
        if shown <= 0:
            return
        ba = a * ramp(t, self.t_in if self.full else self.cells[0]["t"], 0.2)
        cw, ch, gap, edge = self.cw, self.ch, self.gap, self.edge
        x1 = self.x + gap + shown * (cw + gap)
        band = skia.Rect.MakeLTRB(self.x, self.y - ch / 2 - edge, x1, self.y + ch / 2 + edge)
        c.drawRect(band.makeOffset(16, 28), paint((0, 0, 0), 0.35 * ba, blur=30))
        c.drawRect(band, paint(FILM, ba))
        # perforations on both edges, then the frames
        pp = cw * 0.34
        k = 0
        while self.x + pp * (k + 0.5) < x1 - pp * 0.3:
            px_ = self.x + pp * (k + 0.5)
            for e in (-1, 1):
                r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(px_ - pp * 0.22, self.y + e * (ch / 2 + edge / 2) - edge * 0.26, pp * 0.44,
                                                             edge * 0.52), 8, 8)
                c.drawRRect(r, paint(TABLE_HI, 0.85 * ba))
            k += 1
        for i, d in enumerate(self.cells):
            ca = a * ramp(t, d["t"], 0.25)
            if self.full and ca < 1:                                # an unexposed (black) frame waits
                ua = ba * (1 - ca / max(a, 1e-6))
                ux = self.cell_x(i)
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(ux - self.cw / 2, self.y - self.ch / 2, self.cw, self.ch), 22, 22),
                            paint((12, 11, 11), ua))
            if ca <= 0:
                continue
            cx = self.cell_x(i)
            acc = d.get("style") == "accent"
            wr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx - cw / 2, self.y - ch / 2, cw, ch), 22, 22)
            c.drawRRect(wr, paint(WINDOW_HI if not acc else (58, 36, 44), ca))
            c.drawRRect(wr, paint(ACCENT if acc else FILM_EDGE, ca, stroke=12 if acc else 8))
            ink = ACCENT if acc else INK
            s = 0.7 + 0.3 * ease_out_back(ramp(t, d["t"], 0.3), 1.6)
            iy = self.y - ch * 0.12
            c.save(); c.translate(cx, iy); c.scale(s, s); c.translate(-cx, -iy)
            if d.get("icon") == "moon":
                _moon(c, cx, iy, cw * 0.22, ink, WINDOW_HI if not acc else (58, 36, 44), ca)
            elif d.get("icon") == "case":
                w = cw * 0.36; h = w * 1.42
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx - w / 2, iy - h / 2, w, h), w * 0.06, w * 0.06), paint((86, 82, 82), ca))
                c.drawRect(skia.Rect.MakeXYWH(cx - w / 2 + w * 0.1, iy - h / 2 + w * 0.1, w * 0.8, h - w * 0.2), paint((214, 210, 202), ca))
                c.drawRect(skia.Rect.MakeXYWH(cx - w / 2 + w * 0.1, iy + h * 0.12, w * 0.8, h * 0.3), paint((96, 92, 90), 0.6 * ca))
            elif d.get("icon"):                                      # stage 3: any draw_icon kind ('eye', 'loop', 'uturn' ...)
                draw_icon(c, res, d["icon"], cx, iy, cw * d.get("icon_w", 0.56), ink, ca, bg=WINDOW_HI if not acc else (58, 36, 44))
            c.restore()
            if d.get("text"):
                ts = min(ch * 0.2, kit.fit(res, d["text"], cw * 0.9, "cond", 0.04))
                draw_text(c, res, d["text"], cx, self.y + ch * 0.38, ts, "cond", ink, ca, 0.04, "center")
        if self.due:
            da = a * ramp(t, self.due["t"], 0.3)
            if da > 0:
                k = self.due["after"]
                gx = self.right(k + 1) - gap / 2
                top, bot = self.y - ch / 2 - edge - 150, self.y + ch / 2 + edge + 60
                yy = top + (bot - top) * ease_out_cubic(ramp(t, self.due["t"], 0.35))
                p = paint(INK, da, stroke=12); p.setPathEffect(skia.DashPathEffect.Make([40, 26], 0))
                c.drawLine(gx, top, gx, yy, p)
                if self.due.get("label"):
                    ls = self.due.get("size", 92)
                    draw_text(c, res, self.due["label"], gx, top - 40, ls, "cond", INK, da, 0.08, "center")

    def texts_for_check(self, res):
        out = []
        for d in self.cells:
            if d.get("text"):
                out.append(("DAY " + d["text"], min(self.ch * 0.2, kit.fit(res, d["text"], self.cw * 0.9, "cond", 0.04)), "cond",
                            (self.cell_x(self.cells.index(d)), self.y)))
        if self.due and self.due.get("label"):
            out.append(("DUE " + self.due["label"], self.due.get("size", 92), "cond", (self.x, self.y)))
        return out


class Mailer(Item):
    """A generic DVD mailer (an illustration: white envelope, a flap, a round window with a disc behind it; no brand),
    dropped in at t_in. (x, y) = centre, w = width (height 0.62 w)."""
    z = 18

    def __init__(self, x, y, w, t_in, rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.rot = x, y, w, rot

    def bounds(self, res):
        R = self.w * 0.8 + 200
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def cues(self):
        return [("pop", self.t_in, 0.4, {})] if (self.sfx and self.t_in > 0) else []

    def draw(self, c, res, t):
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        W = self.w; H = W * 0.62
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 2.5 * lift); c.scale(s, s)
        off = 14 + 50 * lift
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + off * 0.4, -H / 2 + off, W, H), paint((0, 0, 0), 0.4 * a, blur=22 + 40 * lift))
        r = skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H)
        c.drawRect(r, paint(PAPER, a))
        paper_fill(c, res, r, 0.12 * a, 1.0)
        fp = paint(PAPER_MUTE, 0.55 * a, stroke=max(4, W * 0.008))
        c.drawLine(-W / 2, -H / 2, -W * 0.05, H * 0.02, fp); c.drawLine(-W * 0.05, H * 0.02, W / 2, -H / 2, fp)   # the flap
        wx, wy, wr = W * 0.24, H * 0.12, H * 0.26                     # the window and the disc behind it
        c.drawCircle(wx, wy, wr, paint((176, 172, 168), a))
        c.drawCircle(wx, wy, wr * 0.32, paint(PAPER, a))
        c.drawCircle(wx, wy, wr, paint(PAPER_MUTE, 0.8 * a, stroke=max(4, W * 0.008)))
        for k in range(3):                                            # an address block: grey rows, no words
            yy = -H * 0.02 + k * H * 0.13
            c.drawLine(-W * 0.4, yy, -W * 0.4 + W * (0.36 - 0.06 * k), yy, paint((196, 190, 182), 0.9 * a, stroke=H * 0.05))
        c.restore()


class Marker(Item):
    """A grease-pencil highlight over a phrase on paper (cerise, multiply blend so the type stays dark): a bar w x h
    centred at (x, y), swept left -> right from t_in over dur. Use Excerpt.spans() for the positions; rot = the
    paper's rotation. Marker(x, y, w, h, t_in, dur=0.5, rot=0.0)"""
    z = 13

    def __init__(self, x, y, w, h, t_in, dur=0.5, rot=0.0, rgb=ACCENT, alpha=0.55, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.dur, self.rot, self.rgb, self.alpha = x, y, w, h, dur, rot, rgb, alpha

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w / 2 - 200, self.y - self.h - 200, self.x + self.w / 2 + 200, self.y + self.h + 200)

    def cues(self):
        return [("marker", self.t_in, 0.7, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        p = paint(self.rgb, self.alpha * a); p.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-self.w / 2 - 12, -self.h / 2, (self.w + 24) * u, self.h), 10, 10), p)
        c.restore()


# ====================================================================== stage 3 (chapters 4-5)

def _arrowhead(c, x, y, ang, h, rgb, a):
    hp = skia.Path()
    hp.moveTo(x + math.cos(ang) * h * 0.55, y + math.sin(ang) * h * 0.55)
    hp.lineTo(x + math.cos(ang + 2.5) * h, y + math.sin(ang + 2.5) * h)
    hp.lineTo(x + math.cos(ang - 2.5) * h, y + math.sin(ang - 2.5) * h)
    hp.close()
    c.drawPath(hp, paint(rgb, a))


def draw_icon(c, res, kind, x, y, w, rgb, a, lw=None, bg=WINDOW):
    """A line icon centred at (x, y), width w, drawn in `rgb` (generic drawings, no brand):
    'screen' a computer monitor on a stand; 'home' a house; 'store' a shop front with a striped awning;
    'eye' an eye; 'loop' three arrows round a ring; 'uturn' an arrow that turns back (left)."""
    if a <= 0:
        return
    lw = lw or max(4, w * 0.035)
    p = paint(rgb, a, stroke=lw); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if kind == "screen":
        W, H = w, w * 0.62
        body = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - W / 2, y - H / 2 - w * 0.06, W, H), w * 0.03, w * 0.03)
        c.drawRRect(body, paint((14, 13, 13), a))
        c.drawRRect(body, p)
        g = skia.Rect.MakeXYWH(x - W / 2 + w * 0.05, y - H / 2 - w * 0.01, W - w * 0.1, H - w * 0.1)
        c.drawRect(g, paint(rgb, 0.18 * a, stroke=max(3, lw * 0.4)))
        yb = y + H / 2 - w * 0.06
        c.drawLine(x, yb, x, yb + w * 0.09, p)
        c.drawLine(x - w * 0.16, yb + w * 0.1, x + w * 0.16, yb + w * 0.1, p)
    elif kind == "home":
        s = w
        path = skia.Path()
        path.moveTo(x - s * 0.36, y - s * 0.02); path.lineTo(x - s * 0.36, y + s * 0.38); path.lineTo(x + s * 0.36, y + s * 0.38)
        path.lineTo(x + s * 0.36, y - s * 0.02)
        c.drawPath(path, p)
        roof = skia.Path(); roof.moveTo(x - s * 0.5, y + s * 0.06); roof.lineTo(x, y - s * 0.38); roof.lineTo(x + s * 0.5, y + s * 0.06)
        c.drawPath(roof, p)
        c.drawRect(skia.Rect.MakeLTRB(x - s * 0.09, y + s * 0.12, x + s * 0.09, y + s * 0.38), p)
    elif kind == "store":
        s = w
        top, aw = y - s * 0.34, s * 0.16
        n = 6
        for k in range(n):
            r = skia.Rect.MakeXYWH(x - s * 0.5 + k * s / n, top, s / n, aw)
            c.drawRect(r, paint(rgb if k % 2 == 0 else bg, a))
        c.drawRect(skia.Rect.MakeXYWH(x - s * 0.5, top, s, aw), p)
        c.drawRect(skia.Rect.MakeLTRB(x - s * 0.44, top + aw, x + s * 0.44, y + s * 0.36), p)
        c.drawRect(skia.Rect.MakeLTRB(x + s * 0.08, y - s * 0.04, x + s * 0.3, y + s * 0.36), p)       # the door
        c.drawRect(skia.Rect.MakeLTRB(x - s * 0.34, y - s * 0.06, x - s * 0.04, y + s * 0.16), p)     # the window
    elif kind == "eye":
        s = w
        path = skia.Path()
        path.moveTo(x - s * 0.5, y); path.quadTo(x, y - s * 0.48, x + s * 0.5, y); path.quadTo(x, y + s * 0.48, x - s * 0.5, y)
        c.drawPath(path, p)
        c.drawCircle(x, y, s * 0.16, p)
        c.drawCircle(x, y, s * 0.07, paint(rgb, a))
    elif kind == "eye_closed":                                       # an eye shut tight: an arc with lashes
        s = w
        path = skia.Path(); path.moveTo(x - s * 0.5, y - s * 0.05); path.quadTo(x, y + s * 0.4, x + s * 0.5, y - s * 0.05)
        c.drawPath(path, p)
        for k in range(5):
            f = (k + 1) / 6
            px_ = x - s * 0.5 + s * f
            py_ = y - s * 0.05 + 2 * f * (1 - f) * s * 0.45 * 2 * 0.5
            dx_ = (f - 0.5) * s * 0.16
            c.drawLine(px_, py_, px_ + dx_, py_ + s * 0.14, p)
    elif kind == "loop":
        r = w * 0.36
        R = skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r)
        for k in range(3):
            a0 = -80 + k * 120
            c.drawArc(R, a0, 88, False, p)
            th = math.radians(a0 + 88)
            ex, ey = x + r * math.cos(th), y + r * math.sin(th)
            _arrowhead(c, ex, ey, th + math.pi / 2, lw * 3.2, rgb, a)
    elif kind == "uturn":
        s = w
        path = skia.Path()
        path.moveTo(x - s * 0.42, y + s * 0.2); path.lineTo(x + s * 0.12, y + s * 0.2)
        path.arcTo(skia.Rect.MakeLTRB(x - s * 0.08, y - s * 0.3, x + s * 0.42, y + s * 0.2), 90, -180, False)
        path.lineTo(x - s * 0.22, y - s * 0.3)
        c.drawPath(path, p)
        _arrowhead(c, x - s * 0.3, y - s * 0.3, math.pi, lw * 3.4, rgb, a)


class Icon(Item):
    """A line icon (draw_icon: 'screen', 'home', 'store', 'eye', 'loop', 'uturn'), a generic drawing, popped in at
    t_in. (x, y) = centre, w = width. t_hi: turns cerise. play_t: a play triangle pops on the screen ('screen' only);
    text / text_t: type on the screen's lower part (a drawn UI, an illustration); cross_t: a cerise X over it.
    Icon("screen", x, y, 1300, t_in, play_t=.., text="WATCH NOW", text_t=..)"""
    z = 20

    def __init__(self, kind, x, y, w, t_in, rgb=INK, t_hi=None, play_t=None, text=None, text_t=None, text_size=None,
                 cross_t=None, t_out=None, z=None, sfx=True, lw=None):
        super().__init__(t_in, t_out, z, sfx)
        self.kind, self.x, self.y, self.w, self.rgb, self.t_hi, self.play_t = kind, x, y, w, rgb, t_hi, play_t
        self.text, self.text_t, self.ts, self.cross_t, self.lw = text, text_t, text_size or w * 0.075, cross_t, lw
        self.texts = [{"text": text}] if text else []

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.w, self.y - self.w, self.x + self.w, self.y + self.w)

    def check_rect(self, res):
        w = self.w
        top, bot = {"screen": (-w * 0.37, w * 0.41), "home": (-w * 0.38, w * 0.38), "store": (-w * 0.34, w * 0.36),
                    "eye": (-w * 0.24, w * 0.24)}.get(self.kind, (-w * 0.4, w * 0.4))
        return (self.x - w / 2, self.y + top, self.x + w / 2, self.y + bot), "Icon " + self.kind

    def texts_for_check(self, res):
        return [("ICON " + self.text, self.ts, "cond", (self.x, self.y))] if self.text else []

    def cues(self):
        out = [("pop", self.t_in, 0.4, {})] if (self.sfx and self.t_in > 0) else []
        if self.sfx and self.play_t:
            out.append(("pop", self.play_t, 0.5, {}))
        if self.sfx and self.cross_t:
            out.append(("pencil", self.cross_t, 0.45, {}))
        return out

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.3)
        a = self.fade(t) * clamp(u * 2.5)
        if a <= 0:
            return
        s = 0.8 + 0.2 * ease_out_back(u, 1.6)
        hi = ramp(t, self.t_hi, 0.25) if self.t_hi is not None else 0.0
        rgb = tuple(int(i + (k - i) * hi) for i, k in zip(self.rgb, ACCENT))
        c.save(); c.translate(self.x, self.y); c.scale(s, s); c.translate(-self.x, -self.y)
        draw_icon(c, res, self.kind, self.x, self.y, self.w, rgb, a, self.lw)
        if self.kind == "screen":
            gy = self.y - self.w * 0.06 - self.w * 0.05             # the screen's middle, a bit high
            if self.play_t is not None:
                pu = ramp(t, self.play_t, 0.3)
                if pu > 0:
                    ps = self.w * 0.11 * (0.6 + 0.4 * ease_out_back(pu, 2.0))
                    tri = skia.Path()
                    tri.moveTo(self.x - ps * 0.45, gy - ps * 0.6); tri.lineTo(self.x + ps * 0.6, gy); tri.lineTo(self.x - ps * 0.45, gy + ps * 0.6)
                    tri.close()
                    c.drawCircle(self.x + ps * 0.05, gy, ps * 1.05, paint(ACCENT_FILL, a * clamp(pu * 3)))
                    c.drawPath(tri, paint((255, 255, 255), a * clamp(pu * 3)))
            if self.text and self.text_t is not None:
                ta = a * ramp(t, self.text_t, 0.25)
                if ta > 0:
                    draw_text(c, res, self.text, self.x, self.y + self.w * 0.17, self.ts, "cond", INK, ta, 0.08, "center")
        c.restore()
        if self.cross_t is not None:
            k = ease_out_cubic(ramp(t, self.cross_t, 0.3))
            if k > 0:
                pp = paint(ACCENT, a, stroke=self.w * 0.05); pp.setStrokeCap(skia.Paint.kRound_Cap)
                r = self.w * 0.42
                c.drawLine(self.x - r, self.y - r * 0.8, self.x - r + 2 * r * k, self.y - r * 0.8 + 1.6 * r * k, pp)
                k2 = ease_out_cubic(ramp(t, self.cross_t + 0.15, 0.3))
                if k2 > 0:
                    c.drawLine(self.x + r, self.y - r * 0.8, self.x + r - 2 * r * k2, self.y - r * 0.8 + 1.6 * r * k2, pp)


class CurveArrow(Item):
    """A curved pen arrow drawn on from a to b (a quadratic bend: bend = the sideways bow as a share of the length,
    + bows to the left of the direction of travel). dash=(on, off). CurveArrow((x0, y0), (x1, y1), t_in, bend=0.25)"""
    z = 58

    def __init__(self, a, b, t_in, bend=0.25, dur=0.5, width=16, head=64, rgb=INK, dash=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.dur, self.wd, self.head, self.rgb, self.dash = a, b, dur, width, head, rgb, dash
        (x0, y0), (x1, y1) = a, b
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy) or 1.0
        self.ctrl = ((x0 + x1) / 2 + dy / L * bend * L, (y0 + y1) / 2 - dx / L * bend * L)
        self.path = skia.Path(); self.path.moveTo(x0, y0); self.path.quadTo(*self.ctrl, x1, y1)

    def bounds(self, res):
        r = self.path.getBounds()
        return skia.Rect.MakeLTRB(r.left() - 200, r.top() - 200, r.right() + 200, r.bottom() + 200)

    def mid(self):
        """the curve's middle point (for a label)"""
        (x0, y0), (x1, y1), (cx, cy) = self.a, self.b, self.ctrl
        return 0.25 * x0 + 0.5 * cx + 0.25 * x1, 0.25 * y0 + 0.5 * cy + 0.25 * y1

    def cues(self):
        return [("pencil", self.t_in, 0.4, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        pm = skia.PathMeasure(self.path, False)
        L = pm.getLength()
        c.drawPath(partial_path(self.path, max(0.0, u - self.head * 0.4 / max(L, 1))), p)
        if u > 0.1:
            pos, tan = pm.getPosTan(L * u)
            _arrowhead(c, pos.x(), pos.y(), math.atan2(tan.y(), tan.x()), self.head * clamp((u - 0.1) * 4), self.rgb, a)


class DateRail(Item):
    """A timeline that runs along the strip: a black band with the year names in it (like a film's edge code), dates
    mapped linearly from span=(d0, d1) (decimal years) onto x0..x1, centred on y, h tall. events = [dict(d=, t=,
    label="", sub="", size=110, rgb=INK, side=1 (below) | -1 (above), align="center" | "left" | "right", lead=)]:
    a cerise pin pops on the band's edge at t, a cerise line runs along the band's foot to the newest lit event, the
    label hangs from the pin on a short cerise leader. An event with t <= t_in is lit from the start. xd(d) -> x.
    DateRail(x0, x1, y, t_in, span=(2004.33, 2007.42), events=[...], h=120, year_size=92, wipe=0.6)"""
    z = 22

    def __init__(self, x0, x1, y, t_in, span, events=(), h=120, year_size=92, wipe=0.6, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.span, self.h, self.ys, self.wipe = x0, x1, y, span, h, year_size, wipe
        self.events = [dict(e) for e in events]
        for e in self.events:
            e.setdefault("size", 110); e.setdefault("side", 1); e.setdefault("align", "center"); e.setdefault("rgb", INK)
            e.setdefault("label", ""); e.setdefault("sub", ""); e.setdefault("lead", h * 0.55)
        self.texts = [{"text": e[k]} for e in self.events for k in ("label", "sub") if e[k]]

    def xd(self, d):
        d0, d1 = self.span
        return self.x0 + (self.x1 - self.x0) * (d - d0) / (d1 - d0)

    def bounds(self, res):
        m = max([e["size"] * 3.0 + e["lead"] for e in self.events] + [200])
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y - self.h / 2 - m, self.x1 + 300, self.y + self.h / 2 + m)

    def check_rect(self, res):
        return (self.x0, self.y - self.h / 2, self.x1, self.y + self.h / 2), "Rail"

    def texts_for_check(self, res):
        out = [("RAIL-YEARS", self.ys, "cond", ((self.x0 + self.x1) / 2, self.y))]
        for e in self.events:
            for k, sz in (("label", e["size"]), ("sub", e["size"] * 0.72)):
                if e[k]:
                    out.append((f"RAIL {e[k]}", sz, "cond", (self.xd(e["d"]), self.y)))
        return out

    def cues(self):
        if not self.sfx:
            return []
        out = [("slide", self.t_in, 0.35, {})] if (self.t_in > 0 and self.wipe > 0) else []
        return out + [("tick", e["t"], 0.7, {}) for e in self.events if e["t"] > self.t_in + 0.05]

    def _label_y(self, e):
        """baseline of an event's label"""
        py = self.y + e["side"] * self.h / 2
        ly1 = py + e["side"] * e["lead"]
        return ly1 + e["size"] * 0.9 if e["side"] > 0 else ly1 - e["size"] * 0.22 - (e["size"] * 0.9 if e["sub"] else 0)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.2)
        if a <= 0:
            return
        h, y = self.h, self.y
        u = ease_out_cubic(ramp(t, self.t_in, self.wipe)) if self.wipe > 0 else 1.0
        xe = self.x0 + (self.x1 - self.x0) * u
        band = skia.Rect.MakeLTRB(self.x0, y - h / 2, xe, y + h / 2)
        c.drawRect(band.makeOffset(10, 16), paint((0, 0, 0), 0.35 * a, blur=20))
        c.drawRect(band, paint(FILM, a))
        c.save(); c.clipRect(band)
        d0, d1 = self.span
        yr = math.floor(d0)
        while yr <= d1:
            xa, xb = self.xd(max(yr, d0)), self.xd(min(yr + 1, d1))
            if yr > d0:
                c.drawLine(self.xd(yr), y - h / 2, self.xd(yr), y + h / 2, paint(GHOST, a, stroke=6))
            lab = str(yr)
            if xb - xa > text_width(res, lab, self.ys, "cond", 0.08) + 60:
                draw_text(c, res, lab, (xa + xb) / 2, y + self.ys * 0.36, self.ys, "cond", MUTE, a, 0.08, "center")
            yr += 1
        c.restore()
        c.drawRect(band, paint(FILM_EDGE, a, stroke=6))
        # progress: a cerise line along the band's foot to the newest lit event
        prog = None
        for e in sorted(self.events, key=lambda e: e["t"]):
            xp = self.xd(e["d"])
            if e["t"] <= self.t_in + 0.01:
                prog = xp if prog is None else max(prog, xp)
                continue
            k = ease_in_out(ramp(t, e["t"] - 0.3, 0.45))
            if k > 0:
                p0 = self.x0 if prog is None else prog
                prog = p0 + (xp - p0) * k
        if prog is not None:
            pe = min(prog, xe)
            if pe > self.x0:
                c.drawRect(skia.Rect.MakeLTRB(self.x0, y + h / 2 - h * 0.16, pe, y + h / 2), paint(ACCENT_FILL, a))
        for e in self.events:
            xp = self.xd(e["d"])
            if xp > xe + 1:
                continue
            pre = e["t"] <= self.t_in + 0.01
            k = 1.0 if pre else ramp(t, e["t"], 0.3)
            if k <= 0:
                continue
            side = e["side"]
            py = y + side * h / 2
            if e["label"]:
                la = a * (1.0 if pre else ramp(t, e["t"] + 0.04, 0.25))
                ly0, ly1 = py, py + side * e["lead"]
                lp = paint(ACCENT, la, stroke=8); lp.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawLine(xp, ly0, xp, ly0 + (ly1 - ly0) * min(1.0, k * 1.6), lp)
                sz, al = e["size"], e["align"]
                by = self._label_y(e) + (0 if pre else (1 - ease_out_cubic(ramp(t, e["t"], 0.35))) * sz * 0.2)
                lx = xp - sz * 0.12 if al == "left" else xp + sz * 0.12 if al == "right" else xp
                draw_text(c, res, e["label"], lx, by, sz, "cond", e["rgb"], la, 0.05, al)
                if e["sub"]:
                    draw_text(c, res, e["sub"], lx, by + sz * 0.9, sz * 0.72, "cond", MUTE, la, 0.07, al)
            s = 1.0 if pre else ease_out_back(k, 2.2)
            r = h * 0.2
            c.drawCircle(xp, py, r * s, paint(ACCENT, a))
            c.drawCircle(xp, py, r * 0.4 * s, paint(FILM, a))


class Series(Item):
    """One line of a chart drawn on through its points (world px) from t_in over dur; a token marker (marker =
    'case' | 'disc', cell) pops at each point as the line reaches it. Series(pts, t_in, dur=1.0, width=14, rgb=INK,
    marker='case', cell=110)"""
    z = 26

    def __init__(self, pts, t_in, dur=1.0, width=14, rgb=INK, marker=None, cell=110, style="ink", t_out=None, z=None, sfx=True,
                 dash=None):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.dur, self.wd, self.rgb, self.marker, self.cell, self.style = list(pts), dur, width, rgb, marker, cell, style
        self.dash = dash                                   # (on, off): a dashed GHOST line = the line that will be drawn
        self.path = skia.Path(); self.path.moveTo(*self.pts[0])
        for p_ in self.pts[1:]:
            self.path.lineTo(*p_)
        seg = [math.hypot(b[0] - a_[0], b[1] - a_[1]) for a_, b in zip(self.pts, self.pts[1:])]
        tot = sum(seg) or 1.0
        acc, self.at = 0.0, [0.0]
        for s_ in seg:
            acc += s_; self.at.append(acc / tot)

    def bounds(self, res):
        r = self.path.getBounds()
        return skia.Rect.MakeLTRB(r.left() - 300, r.top() - 300, r.right() + 300, r.bottom() + 300)

    def cues(self):
        return [("pencil", self.t_in, 0.4, {"dur": round(max(0.3, self.dur), 2)})] if (self.sfx and not self.dash) else []

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawPath(partial_path(self.path, u), p)
        if self.marker:
            for (x, y), f in zip(self.pts, self.at):
                if u + 1e-6 >= f:
                    k = clamp((u - f) * 8 + 0.35)
                    c.drawCircle(x, y, self.cell * 0.62, paint(WINDOW, a))
                    draw_token(c, self.marker, x, y, self.cell, self.style, a, 1.0, 0.6 + 0.4 * ease_out_back(k, 1.8))


class Shutter(Item):
    """A blink: two black lids close over a frame window (x0, y0, x1, y1) from the top and the bottom (curved like
    eyelids) and open again: the giant blinks. Shutter(x0, y0, x1, y1, t, close=0.13, hold=0.07, open_=0.26)"""
    z = 93

    def __init__(self, x0, y0, x1, y1, t, close=0.13, hold=0.07, open_=0.26, sfx=True):
        super().__init__(t, None, None, sfx)
        self.r, self.t0, self.cl, self.hd, self.op = (x0, y0, x1, y1), t, close, hold, open_

    def visible(self, t):
        return self.t0 - 0.01 <= t <= self.t0 + self.cl + self.hd + self.op + 0.02

    def bounds(self, res):
        return skia.Rect.MakeLTRB(*self.r)

    def cues(self):
        return [("whoosh", self.t0, 0.35, {}), ("click", self.t0 + self.cl, 0.6, {})] if self.sfx else []

    def draw(self, c, res, t):
        if t < self.t0:
            return
        if t < self.t0 + self.cl:
            k = ease_in_out((t - self.t0) / self.cl)
        elif t < self.t0 + self.cl + self.hd:
            k = 1.0
        else:
            k = 1 - ease_in_out(ramp(t, self.t0 + self.cl + self.hd, self.op))
        if k <= 0:
            return
        x0, y0, x1, y1 = self.r
        H = y1 - y0
        cy = (y0 + y1) / 2
        lid = H * 0.5 * k * 1.06
        bow = H * 0.12 * (1 - k)
        top = skia.Path(); top.moveTo(x0, y0); top.lineTo(x1, y0); top.lineTo(x1, y0 + lid)
        top.quadTo((x0 + x1) / 2, y0 + lid + bow, x0, y0 + lid); top.close()
        bot = skia.Path(); bot.moveTo(x0, y1); bot.lineTo(x1, y1); bot.lineTo(x1, y1 - lid)
        bot.quadTo((x0 + x1) / 2, y1 - lid - bow, x0, y1 - lid); bot.close()
        for pth in (top, bot):
            c.drawPath(pth, paint(FILM, 1.0))
        del cy


class Zigzag(Item):
    """A grease-pencil zigzag (a clash, a spark) drawn on from a to b: n teeth of amplitude amp. Zigzag(a, b, t_in)"""
    z = 64

    def __init__(self, a, b, t_in, n=5, amp=90, dur=0.35, width=18, rgb=ACCENT, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        (x0, y0), (x1, y1) = a, b
        L = math.hypot(x1 - x0, y1 - y0) or 1.0
        nx, ny = -(y1 - y0) / L, (x1 - x0) / L
        self.path = skia.Path(); self.path.moveTo(x0, y0)
        for k in range(1, 2 * n):
            f = k / (2 * n)
            s = amp if k % 2 else -amp
            self.path.lineTo(x0 + (x1 - x0) * f + nx * s, y0 + (y1 - y0) * f + ny * s)
        self.path.lineTo(x1, y1)
        self.dur, self.wd, self.rgb = dur, width, rgb

    def bounds(self, res):
        r = self.path.getBounds()
        return skia.Rect.MakeLTRB(r.left() - 200, r.top() - 200, r.right() + 200, r.bottom() + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.5, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(partial_path(self.path, u), p)
