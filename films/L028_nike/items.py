"""L028_nike: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE PATTERN BENCH. A shoemaker's pattern-cutting bench seen from straight above, under one warm lamp: a
dark walnut bench top, and on it ONE big vegetable-tanned HIDE (its natural, irregular edge) with the tools of the
trade lying between the work: beech shoe lasts, an awl, a round knife, a spool of blue waxed thread, a pricking iron,
brass tacks, leather offcuts, a rubber sole sheet with square studs, a hammer, a rotary punch. The story is told on
PATTERN CARDS: stiff manila pattern board (3800 x 1760) laid on the hide, each with a cut edge, pattern notches, a
brass eyelet and a pencil grain line (PATTERN 1A ... 6F). One ROW of six cards per chapter (odd chapters left ->
right, even ones right -> left). ONE SEAM runs under every row and turns at the ends: the route through the whole
film, pricked into the hide; behind the camera it is STITCHED in BLUE waxed thread (a saddle stitch; nothing to key
by hand: BenchBoard.lit_s samples the camera path) and a steel harness needle leads it while the camera glides. At
the end of a row a dark LEATHER TAG carries the chapter's payoff, STAMPED at the chapter's end (LabelMark: a brass die
strikes, cream foil, the key line in blue foil); at the start of the next row a tag carries the next chapter's
numeral, title and dates (LabelLit: the numeral is foil-stamped blue as the chapter starts). Dark brown ink on the
manila; ONE accent: BLUE (Blue Ribbon blue: cash, the key figure of a line, rings, marks, arrows, the stitched seam).
The unit: ONE STUD (a square stud of a waffle-tread rubber sole sheet: Bowerman's idea, drawn generic) = $1,000 /
$1 MILLION / $1 BILLION, always stated on screen; BLACK RUBBER = sales, BLUE = cash and the key figure, GUM RUBBER =
money owed / tied up / borrowed, a PUNCHED HOLE = cash that is not there, PENCIL = laid out.

Written for L028 (stage 1):
    hide_tex / manila_tex / walnut_tex   tileable textures (deterministic, built once a process; tiled with
                  drawImageRect, no shaders)
    draw_last, draw_awl, draw_knife, draw_spool, draw_offcut, draw_tacks, draw_sole, draw_hammer, draw_punch,
    draw_iron, draw_needle, draw_eyelet (the bench's tools, top view, generic)
    draw_stud     one stud cell of a rubber sole sheet: style 'black' / 'gum' / 'blue' / 'ghost' / 'hole' / 'dim'
    draw_shoe     a generic low running shoe in profile (no stripes, no trade dress); draw_camera (generic)
    BenchBoard    the board: the walnut bench, the hide, the tools between the cards, the SEAM (pricked holes,
                  stitched blue behind the camera, the needle leading), the CARDS, the TAGS (J: numeral / title /
                  sub; U: blank until LabelMark), the legend card. Far away it is drawn from a cached image, close up
                  live. base(c, res, rect, t) redraws the plain board inside a world rect (caption mask, veils).
                  lit_s(t), point(s)
    BoardBand     the caption mask: the plain board over the bottom of the frame
    Veil          lets an old cluster sink back into its card (the plain board drawn over a world rect at `strength`)
    Flash         a brass die strikes a tag: a warm flash, a ring and a small shake (sound "stamp")
    LabelMark     the chapter's payoff stamped into its U tag (kicker, line, accent line in blue foil) at t_in
    LabelLit      a J tag's numeral is foil-stamped blue (the next chapter starts)
    StudSheet     a rubber sheet of square studs, n may end on a fraction: fills=[(t, lo, hi, style, dur)] sweep a
                  range of studs into a style; cell(i) centre, width(), height()
    StakeJoin     two half studs (labels above) slide together into one whole stud at join_t
    Mount, Tacks  a white photo border with a shadow under a Print (z below it); four brass tacks at its corners
    Invoice       a small paper slip (a RECREATION): a header word, grey rows, an amount written in by hand at amt_t
    TermPaper     a typed page (a RECREATION): grey rows, the one real passage typed in mono, highlighted blue in turn
    Rosette       a blue prize ribbon (rosette and two tails), optional text in its centre
    Threads       blue waxed threads drawn from many points to one, pulled taut (a pulse) at taut_t
    Analogy       two rows (cameras, shoes): GERMANY | JAPAN, an arrow per row, the second row dashed with a '?'
    PairRow       a row of shoe-pair icons (two soles, top view): ONE ICON = n PAIRS, set down in a sweep
    Chip          a small tag of pale leather with a label, lit at lit_t
Written for L028 (stage 2: chapters II-III; nothing above changed except two optional arguments, defaults as before:
Threads(rgb=, cut_t=, cut_u=) (a colour; a knife's cut: both ends fall slack and fade) and Chip(off_t=) (it goes pale)):
    BlockSheet    a square sheet of studs whose first k studs are a block: lit blue, a cut line round it, lifted off
                  (pencil outlines where it lay) and set back (2A: the 51 of 100)
    RoundKnife    a round knife sweeps along a line and cuts (2A: the threads to the one supplier)
    LeatherTag    a hang tag of gum leather (borrowed money's colour) with an eyelet and type, lit at lit_t (2B: NISSHO IWAI)
    InkStamp      a rubber stamp's impression in blue ink (a double-ruled box, uneven ink) landing with a small shake
    BrandTag      a dark leather brand tag: blank with a pencil layout (a gap left on purpose), an empty brass die face
                  up beside it, or a die strike that leaves plain serif type in cream foil (2B, 2D, 2F)
    BootPattern   a generic football boot drawn as a pattern: pencil, inked at ink_t, black studs pressed at stud_t (2E)
    ShoeOutline   draw_shoe as an item (pencil -> ink), waffle=True adds a row of black square studs under the sole
    SwingTag      a small paper tag pinned by a brass tack that swings in; lines of type and a word written by hand
    SoleSlot      an empty dashed sole outline; a pencil grid of square studs draws in at grid_t (2F: the tease)
    SoleSketches  sole outlines inked one by one with different treads (3A: tinkering)
    Prop          one of the bench's tools laid on a card (last, awl, knife, hammer, punch, iron, spool)
    WaffleIron    a family waffle iron from above: urethane poured, the lid swings shut (glued), or cured and peeled
    PeelSheet     the studded sheet lifts off the iron, travels and lands bigger; studs pop; one turns blue (3C: the unit)
    PatentSheet   a RECREATION of a patent drawing sheet: the patent's own words, a studded sole top and side views
    Gavel         a judge's gavel held up, then struck on its sound block (a ring, a shake) (3E)
    StudSole      a generic sole seen from below covered in square studs: pencil, then black rubber (3C: the Moon Shoe)
Written for L028 (stage 3: chapters IV-V; one optional argument on an old item, default as before: BlockSheet(block_style=)
(the lifted block keeps this style instead of turning blue; 4F's piece of the company) and BlockSheet.poly draws only the
block's own cells when k is shorter than a row):
    MonthRule     a pattern-maker's rule (beech, brass caps) marked in months, no numerals; .mx(m) (4A: THE CASH GAP)
    StudMove      studs that travel src -> dst along a low arc, staggered; show_src / vanish (paid away into a chip)
    Punch         a steel hole punch comes down on each point in turn (a click each); the disc jumps aside
    CropPrint     a photo cropped to a part of itself (P05 without the poster at its top), on a Mount with Tacks
    FallSheet     a strip of studs whose last k break off and fall while the rest tips down (5D: profit down)
    GoldRing      a plain gold ring, generic, no emblem (5C: the 1983 gift)
    SwapPlates    two name plates in plain type; the lower slides up past the upper (5C: Nike passes Adidas)
    CurveArrow    a curved arrow (bow either side), dashed if wanted, a blue cross struck through at strike_s
Written for L028 (stage 4: chapter VI and the finale; old items keep their defaults: an optional .type_out on Chip / LeatherTag /
SwingTag / ShareBar fades only their TYPE (the finale's lift-off), and Veil(feather=) softens a veil's edge (0 = as before)):
    FilingPage    a RECREATION of a printed 10-K page: a running head (FORM 10-K), grey rows, a blue index tab, ONE real passage
                  in serif type highlighted line by line, a pencil bracket in the margin (6B)
    ShareBar      one class of shares as a leather strip (= 100%); a blue thread is sewn along its first frac, a needle leading (6D)
    Seats         a picture of a board: n seats from above, the first k lit blue one by one (6D: 3/4)
    StitchRow     a leather strip pricked with holes; a blue saddle stitch sewn through them one by one (6F: a stitch per promise)
    SeamRun       (finale) a glow of blue light running the whole seam end to end, leaving it stitched brighter
    CardGlow      (finale) blue outlines glowing round cards or tags seen from far away, with an optional pulse
Copied from films/L027_mcdonalds/items.py (via L026 / L025 / L024), recoloured through the constants below:
    Rule, Arrow, Bracket, Marker, LitTxt, Ring, Loop, Ping, Check; the texture, tiling and polyline helpers.
All in world px, all with t_in / t_out and bounds(). Later stages: add new reusable items HERE (with a line in this
docstring), not in a chapter module.
"""
import math
import pathlib

import numpy as np
import skia
from engine import (SAMPLING, Item, clamp, color, draw_text, ease_in_out, ease_out_back, ease_out_cubic, paint,
                    partial_path, ramp, text_width)

import kit

HERE = pathlib.Path(__file__).resolve().parent

# ---------------------------------------------------------------- colours (the pattern bench under a warm lamp)
WALNUT = (38, 28, 22)              # the bench round the hide (the end screen's right side)
HIDE = (172, 120, 76)              # vegetable-tanned leather
HIDE_DK = (120, 78, 46)
HIDE_EDGE = (98, 60, 34)
MANILA = (236, 222, 188)           # a pattern card
MANILA_DK = (206, 189, 152)
CHESTNUT = (84, 46, 28)            # a chapter tag (dark leather)
CHESTNUT_HI = (122, 72, 44)
FOIL = (242, 230, 204)             # cream foil stamped into a tag
FOIL_MUTE = (190, 160, 124)
BLUE = (36, 96, 212)               # THE accent: blue waxed thread / blue rubber (cash, the key figure, marks, the seam)
BLUE_DEEP = (22, 64, 162)          # blue as TYPE on manila
BLUE_HI = (140, 186, 255)
BLUE_DK = (18, 50, 124)
RUBBER = (44, 42, 42)              # black rubber studs (sales)
RUBBER_HI = (92, 90, 88)
RUBBER_DK = (24, 23, 23)
GUM = (200, 142, 64)               # gum rubber (owed / tied up / borrowed)
GUM_HI = (234, 188, 112)
GUM_DK = (146, 96, 36)
GUM_INK = (140, 86, 26)            # gum as TYPE on manila
INK = (46, 34, 26)                 # dark brown ink on manila
MUTE = (116, 98, 78)               # notes, sources, small labels
GHOST = (196, 180, 146)            # pencil skeletons, unlit things (on manila)
DIMTXT = (202, 188, 156)           # LitTxt's unlit colour on manila
PAPER = (250, 248, 241)
PAPER_INK = (34, 32, 30)
BRASS = (198, 160, 80)
BRASS_HI = (246, 222, 150)
BRASS_DK = (124, 92, 36)
STEEL = (188, 192, 196)
STEEL_DK = (96, 100, 106)
BEECH = (214, 174, 122)
BEECH_DK = (168, 128, 80)

# ---------------------------------------------------------------- geometry (shared with scene.py)
ZONE_W, ZONE_H = 3800.0, 1760.0    # a pattern card (content box 3600 x 1600)
CX, RY = 5400.0, 2700.0            # card pitch along a row, row pitch (chapter to chapter)
NCOL, NROW = 6, 6                  # six cards a row, six rows (chapters)
LABEL_W, LABEL_H = 3400, 1500      # a chapter tag (U payoff / J title)
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the two tag columns (J1 / U2 / J3 / U4 / J5 / U6 left; U1 / J2 / ... right)
SEAM_DY = 1230.0                   # the seam's centre below a row's centre (under the captions at the card zoom)
CORNER_DX = 2300.0                 # the turning seam's x beyond the tag columns
CORNER_R = 520.0
HOLE = 84.0                        # stitch pitch along the seam
_TEX = {}


def _rgba_img(arr):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()


def _periodic_noise(n, sigma, seed):
    """Smooth tileable noise (n x n), unit variance (from L022 / L024 / L025 / L026 / L027)."""
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((n, n)))
    k = np.fft.fftfreq(n)
    kx, ky = np.meshgrid(k, k)
    f *= np.exp(-(kx ** 2 + ky ** 2) * (2 * math.pi * sigma) ** 2 / 2)
    out = np.real(np.fft.ifft2(f))
    return (out - out.mean()) / (out.std() + 1e-9)


def _aniso_noise(n, sx, sy, seed):
    """Tileable noise smooth over sx px along x and sy px along y (unit variance): wood grain when sx >> sy."""
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((n, n)))
    k = np.fft.fftfreq(n)
    kx, ky = np.meshgrid(k, k)
    f *= np.exp(-((kx * 2 * math.pi * sx) ** 2 + (ky * 2 * math.pi * sy) ** 2) / 2)
    out = np.real(np.fft.ifft2(f))
    return (out - out.mean()) / (out.std() + 1e-9)


def _tile(c, img, rect, tile, p, off=(0.0, 0.0)):
    """Tile an image over a world rect with drawImageRect (no shader: fast at every zoom; mipmapped; clipped)."""
    n = img.width()
    src = skia.Rect.MakeLTRB(0, 0, n, n)
    ox, oy = off
    x0 = math.floor((rect.left() - ox) / tile) * tile + ox
    y0 = math.floor((rect.top() - oy) / tile) * tile + oy
    c.save(); c.clipRect(rect, skia.ClipOp.kIntersect, True)
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, src, skia.Rect.MakeXYWH(x, y, tile + 0.6, tile + 0.6), SAMPLING, p,
                            skia.Canvas.kStrict_SrcRectConstraint)
            x += tile
        y += tile
    c.restore()


def _hash(i):
    return (math.sin(i * 12.9898 + 78.233) * 43758.5453) % 1.0


def _mix(a, b, u):
    return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))


def _shade(rgb, k):
    return tuple(int(clamp(v * k, 0, 255)) for v in rgb)


def _type_a(item, t):
    """(stage 4) the alpha of an item's own TYPE: an item may carry .type_out (the finale fades every card's small type
    during the lift-off while the item itself stays); None (the default) = always 1"""
    to = getattr(item, "type_out", None)
    return 1.0 if to is None else 1.0 - ramp(t, to, 0.5)


def _arr_img(base, v, n):
    arr = np.clip(np.array(base, np.float32)[None, None, :] * v[..., None], 0, 255).astype(np.uint8)
    return _rgba_img(np.dstack([arr, np.full((n, n), 255, np.uint8)]))


# ---------------------------------------------------------------- textures

def hide_tex():
    """1024 px tile of vegetable-tanned leather seen close: an even tan with a gentle tannage mottle, the fine grain
    (a dense speckle of pores), a network of faint creases (the grain pattern of a hide) and a soft sheen."""
    if "hide" not in _TEX:
        n = 1024
        rng = np.random.default_rng(101)
        mott = _periodic_noise(n, 70.0, 102)
        mid = _periodic_noise(n, 14.0, 103)
        fine = _periodic_noise(n, 1.0, 104)
        # creases: thin valleys where a smooth noise crosses zero (two scales)
        cr1 = np.abs(_periodic_noise(n, 22.0, 105))
        cr2 = np.abs(_periodic_noise(n, 8.0, 106))
        creases = np.exp(-(cr1 / 0.06) ** 2) * 0.7 + np.exp(-(cr2 / 0.045) ** 2) * 0.45
        pores = (rng.random((n, n)) < 0.03).astype(np.float32)
        v = 1.0 + 0.022 * mott + 0.014 * mid + 0.020 * fine - 0.045 * creases - 0.06 * pores
        arr = np.array(HIDE, np.float32)[None, None, :] * v[..., None]
        arr[..., 0] *= 1.0 + 0.012 * mott                  # a little warmer where darker
        arr = np.clip(arr, 0, 255).astype(np.uint8)
        _TEX["hide"] = _rgba_img(np.dstack([arr, np.full((n, n), 255, np.uint8)]))
    return _TEX["hide"]


def manila_tex():
    """512 px tile of manila pattern board: a faint fibre mottle, a few longer fibres."""
    if "manila" not in _TEX:
        n = 512
        rng = np.random.default_rng(111)
        v = 1.0 + 0.012 * _periodic_noise(n, 4.0, 112) + 0.010 * _periodic_noise(n, 0.8, 113) + \
            0.010 * _aniso_noise(n, 18.0, 0.7, 114) + 0.006 * (rng.random((n, n)) - 0.5)
        _TEX["manila"] = _arr_img(MANILA, v, n)
    return _TEX["manila"]


def walnut_tex():
    """1024 px tile of the dark walnut bench: an oiled, worn top with a long grain along x and a few scratches."""
    if "walnut" not in _TEX:
        n = 1024
        rng = np.random.default_rng(121)
        fine = _aniso_noise(n, 80.0, 1.2, 122)
        mid = _aniso_noise(n, 220.0, 6.0, 123)
        warp = _aniso_noise(n, 120.0, 40.0, 124)
        yy = np.mgrid[0:n, 0:n][0].astype(np.float32)
        lines = np.sin((yy + 22.0 * warp) / n * 2 * math.pi * 11)
        v = 1.0 + 0.07 * fine + 0.09 * mid + 0.10 * np.clip(lines - 0.85, 0, 1) * 6
        img = np.clip(np.array(WALNUT, np.float32)[None, None, :] * v[..., None], 0, 255)
        for _ in range(30):
            x0, y0 = rng.random() * n, rng.random() * n
            ang, L_ = rng.random() * math.pi, 40 + rng.random() * 200
            for s in np.linspace(0, 1, int(L_)):
                xi, yi = int(x0 + math.cos(ang) * L_ * s) % n, int(y0 + math.sin(ang) * L_ * s) % n
                img[yi, xi] = np.minimum(img[yi, xi] + 7, 255)
        _TEX["walnut"] = _rgba_img(np.dstack([img.astype(np.uint8), np.full((n, n), 255, np.uint8)]))
    return _TEX["walnut"]


# ====================================================================== path helpers (from L026 / L027)

def _poly_len(pts):
    cum = [0.0]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        cum.append(cum[-1] + math.hypot(x1 - x0, y1 - y0))
    return cum


def _seg_index(cum, s):
    lo, hi = 0, len(cum) - 2
    while lo < hi:
        mid = (lo + hi) // 2
        if cum[mid + 1] < s:
            lo = mid + 1
        else:
            hi = mid
    return lo


def _poly_point(pts, cum, s):
    s = clamp(s, 0.0, cum[-1])
    i = _seg_index(cum, s)
    seg = cum[i + 1] - cum[i] or 1.0
    u = (s - cum[i]) / seg
    return pts[i][0] + (pts[i + 1][0] - pts[i][0]) * u, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * u


def _poly_dir(pts, cum, s):
    s = clamp(s, 0.0, cum[-1])
    i = _seg_index(cum, s)
    dx, dy = pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]
    L_ = math.hypot(dx, dy) or 1.0
    return dx / L_, dy / L_


def _poly_path(pts, s0=0.0, s1=None, cum=None):
    """skia path of the polyline between arc lengths s0 and s1."""
    cum = cum or _poly_len(pts)
    s1 = cum[-1] if s1 is None else s1
    p = skia.Path()
    if s1 <= s0:
        return p
    p.moveTo(*_poly_point(pts, cum, s0))
    for i in range(1, len(pts)):
        if s0 < cum[i] < s1:
            p.lineTo(*pts[i])
    p.lineTo(*_poly_point(pts, cum, s1))
    return p


def rounded_polyline(corners, r=CORNER_R, n=12):
    """A polyline through `corners` with each inner corner replaced by a quarter-ish arc of radius r."""
    out = [corners[0]]
    for i in range(1, len(corners) - 1):
        (x0, y0), (x1, y1), (x2, y2) = corners[i - 1], corners[i], corners[i + 1]
        d1 = math.hypot(x1 - x0, y1 - y0) or 1.0
        d2 = math.hypot(x2 - x1, y2 - y1) or 1.0
        rr = min(r, d1 / 2, d2 / 2)
        ax, ay = x1 - (x1 - x0) / d1 * rr, y1 - (y1 - y0) / d1 * rr
        bx, by = x1 + (x2 - x1) / d2 * rr, y1 + (y2 - y1) / d2 * rr
        for k in range(n + 1):                      # quadratic Bezier corner (close to an arc)
            u = k / n
            qx = (1 - u) ** 2 * ax + 2 * (1 - u) * u * x1 + u * u * bx
            qy = (1 - u) ** 2 * ay + 2 * (1 - u) * u * y1 + u * u * by
            out.append((qx, qy))
    out.append(corners[-1])
    return out


def _smooth_closed(pts, n=6):
    """Catmull-Rom through a closed list of points -> a skia path."""
    p = skia.Path()
    m = len(pts)
    first = True
    for i in range(m):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % m], pts[(i + 2) % m]
        for k in range(n):
            u = k / n
            u2, u3 = u * u, u * u * u
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * u + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * u2 +
                       (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * u3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * u + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * u2 +
                       (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * u3)
            if first:
                p.moveTo(x, y); first = False
            else:
                p.lineTo(x, y)
    p.close()
    return p


# ====================================================================== small drawings (the bench's tools, top view)

def _shadow(c, path, dx=30, dy=46, a=0.42, blur=30):
    c.save(); c.translate(dx, dy)
    c.drawPath(path, paint((0, 0, 0), a, blur=blur))
    c.restore()


def draw_eyelet(c, x, y, r, a=1.0):
    """A brass eyelet: a ring with a dark hole."""
    c.drawCircle(x + r * 0.15, y + r * 0.22, r, paint((0, 0, 0), 0.35 * a))
    c.drawCircle(x, y, r, paint(BRASS, a))
    c.drawCircle(x, y, r * 0.58, paint((30, 22, 16), a))
    c.drawCircle(x, y, r * 0.82, paint(BRASS_DK, 0.8 * a, stroke=r * 0.12))
    c.drawArc(skia.Rect.MakeXYWH(x - r * 0.86, y - r * 0.86, r * 1.72, r * 1.72), 200, 80, False, paint(BRASS_HI, 0.9 * a, stroke=r * 0.14))


def draw_last(c, x, y, L, rot, a=1.0, detail=True):
    """A beech shoe last seen from above: a foot shape, a metal heel plate, a thimble hole."""
    c.save(); c.translate(x, y); c.rotate(rot)
    w = L * 0.36
    p = skia.Path()
    p.moveTo(-L * 0.5, 0)
    p.cubicTo(-L * 0.5, -w * 0.50, -L * 0.30, -w * 0.46, -L * 0.05, -w * 0.48)
    p.cubicTo(L * 0.22, -w * 0.52, L * 0.42, -w * 0.48, L * 0.50, -w * 0.10)
    p.cubicTo(L * 0.53, w * 0.20, L * 0.36, w * 0.50, L * 0.12, w * 0.46)
    p.cubicTo(-L * 0.10, w * 0.42, -L * 0.32, w * 0.40, -L * 0.45, w * 0.30)
    p.cubicTo(-L * 0.52, w * 0.20, -L * 0.52, w * 0.10, -L * 0.5, 0)
    p.close()
    _shadow(c, p, 34, 52, 0.45 * a, 34)
    c.drawPath(p, paint(BEECH, a))
    if detail:
        g = skia.GradientShader.MakeLinear([skia.Point(0, -w * 0.5), skia.Point(0, w * 0.5)],
                                           [color((255, 255, 255), 0.18 * a), color((0, 0, 0), 0.0), color((0, 0, 0), 0.22 * a)], [0.0, 0.45, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g); c.drawPath(p, gp)
        for k in range(5):                              # grain
            yy = -w * 0.3 + k * w * 0.15
            c.drawLine(-L * 0.42, yy, L * 0.40, yy + w * 0.02, paint(BEECH_DK, 0.35 * a, stroke=6))
        c.drawRoundRect(skia.Rect.MakeXYWH(-L * 0.48, -w * 0.22, L * 0.12, w * 0.44), 30, 30, paint(STEEL, 0.9 * a))
        c.drawCircle(-L * 0.18, 0, w * 0.07, paint((60, 40, 24), a))
    c.drawPath(p, paint(BEECH_DK, 0.7 * a, stroke=8))
    c.restore()


def draw_awl(c, x, y, L, rot, a=1.0):
    """An awl: a round beech handle, a brass ferrule, a steel point."""
    c.save(); c.translate(x, y); c.rotate(rot)
    hw = L * 0.11
    h = skia.Path(); h.addRoundRect(skia.Rect.MakeXYWH(-L * 0.5, -hw / 2, L * 0.42, hw), hw / 2, hw / 2)
    _shadow(c, h, 22, 34, 0.4 * a, 20)
    c.drawLine(-L * 0.08, 18, L * 0.5, 22, paint((0, 0, 0), 0.3 * a, stroke=hw * 0.22, blur=8))
    c.drawPath(h, paint(BEECH, a))
    c.drawRect(skia.Rect.MakeXYWH(-L * 0.5 + 10, -hw * 0.28, L * 0.40, hw * 0.16), paint((255, 255, 255), 0.18 * a))
    c.drawRect(skia.Rect.MakeXYWH(-L * 0.09, -hw * 0.42, L * 0.06, hw * 0.84), paint(BRASS, a))
    sp = skia.Path(); sp.moveTo(-L * 0.03, -hw * 0.12); sp.lineTo(L * 0.5, 0); sp.lineTo(-L * 0.03, hw * 0.12); sp.close()
    c.drawPath(sp, paint(STEEL, a))
    c.drawLine(-L * 0.03, -hw * 0.04, L * 0.45, -2, paint((255, 255, 255), 0.5 * a, stroke=5))
    c.restore()


def draw_knife(c, x, y, s, rot, a=1.0):
    """A round (half-moon) knife: a steel crescent blade with a beech handle."""
    c.save(); c.translate(x, y); c.rotate(rot)
    b = skia.Path()
    b.addArc(skia.Rect.MakeXYWH(-s, -s * 0.2, 2 * s, 1.6 * s), 180, 180)
    b.lineTo(-s * 0.55, s * 0.55); b.lineTo(s * 0.55, s * 0.55); b.close()
    blade = skia.Path(); blade.moveTo(-s, s * 0.6)
    blade.arcTo(skia.Rect.MakeXYWH(-s, -s * 0.2, 2 * s, 1.6 * s), 180, 180, False)
    blade.lineTo(s * 0.3, s * 0.6); blade.lineTo(s * 0.18, s * 0.25); blade.lineTo(-s * 0.18, s * 0.25)
    blade.lineTo(-s * 0.3, s * 0.6); blade.close()
    _shadow(c, blade, 24, 36, 0.4 * a, 22)
    c.drawPath(blade, paint(STEEL, a))
    c.drawPath(blade, paint(STEEL_DK, 0.8 * a, stroke=6))
    c.drawArc(skia.Rect.MakeXYWH(-s * 0.92, -s * 0.12, 1.84 * s, 1.46 * s), 195, 150, False, paint((255, 255, 255), 0.55 * a, stroke=8))
    hd = skia.Path(); hd.addRoundRect(skia.Rect.MakeXYWH(-s * 0.13, s * 0.25, s * 0.26, s * 0.9), 30, 30)
    _shadow(c, hd, 20, 30, 0.4 * a, 16)
    c.drawPath(hd, paint(BEECH, a))
    c.restore()


def draw_spool(c, x, y, r, a=1.0, thread=BLUE):
    """A spool of waxed thread seen from above: the flange, the wound thread, the hole; a loose end."""
    c.drawCircle(x + r * 0.16, y + r * 0.24, r, paint((0, 0, 0), 0.4 * a, blur=r * 0.15))
    c.drawCircle(x, y, r, paint(BEECH, a))
    c.drawCircle(x, y, r * 0.86, paint(_shade(thread, 0.85), a))
    for k in range(9):
        c.drawCircle(x, y, r * (0.40 + 0.05 * k), paint(_shade(thread, 1.15 if k % 2 else 0.9), 0.5 * a, stroke=r * 0.02))
    c.drawCircle(x, y, r * 0.34, paint(BEECH_DK, a))
    c.drawCircle(x, y, r * 0.14, paint((30, 22, 16), a))
    lp = paint(thread, a, stroke=r * 0.05)
    p = skia.Path(); p.moveTo(x + r * 0.8, y + r * 0.3)
    p.cubicTo(x + r * 1.5, y + r * 0.6, x + r * 1.2, y + r * 1.4, x + r * 2.1, y + r * 1.5)
    c.drawPath(p, lp)


def draw_offcut(c, x, y, w, h, rot, seed, a=1.0, rgb=None):
    """A leather offcut: an irregular piece of darker (or paler) leather with a cut edge."""
    rgb = rgb or (_shade(HIDE, 0.72) if _hash(seed) < 0.5 else _mix(HIDE, (196, 150, 104), 0.7))
    pts = []
    m = 9
    for k in range(m):
        ang = 2 * math.pi * k / m
        rr = 0.75 + 0.5 * _hash(seed * 3.1 + k)
        pts.append((math.cos(ang) * w / 2 * rr, math.sin(ang) * h / 2 * rr))
    c.save(); c.translate(x, y); c.rotate(rot)
    p = _smooth_closed(pts, 4)
    _shadow(c, p, 16, 26, 0.35 * a, 14)
    c.drawPath(p, paint(rgb, a))
    c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    p2 = skia.Paint(); p2.setAlphaf(0.5 * a); p2.setBlendMode(skia.BlendMode.kMultiply)
    _tile(c, hide_tex(), skia.Rect.MakeXYWH(-w, -h, 2 * w, 2 * h), 1300.0, p2)
    c.drawPath(p, paint(_mix(rgb, (240, 214, 176), 0.55), 0.9 * a, stroke=26))      # the cut edge (paler core)
    c.restore()
    c.drawPath(p, paint(_shade(rgb, 0.6), 0.8 * a, stroke=6))
    # a row of pricked stitch holes along one side, and a pencil mark
    n = 7
    for k in range(n):
        u = (k + 0.5) / n
        hx, hy = -w * 0.32 + w * 0.64 * u, -h * 0.18
        c.drawLine(hx - 7, hy - 7, hx + 7, hy + 7, paint((50, 30, 16), 0.85 * a, stroke=7))
    c.drawLine(-w * 0.30, h * 0.12, w * 0.18, h * 0.16, paint((236, 226, 206), 0.55 * a, stroke=6))
    c.restore()


def draw_tacks(c, x, y, n, seed, a=1.0, spread=260):
    """A few brass tacks scattered (round heads, short shadows)."""
    for k in range(n):
        tx = x + (_hash(seed + k * 1.7) - 0.5) * spread * 2
        ty = y + (_hash(seed + k * 2.9) - 0.5) * spread * 2
        r = 22 + 8 * _hash(seed + k * 4.3)
        c.drawCircle(tx + 6, ty + 10, r, paint((0, 0, 0), 0.4 * a))
        c.drawCircle(tx, ty, r, paint(BRASS, a))
        c.drawCircle(tx - r * 0.3, ty - r * 0.3, r * 0.35, paint(BRASS_HI, 0.9 * a))


def draw_sole(c, x, y, cols, rows, s, rot, a=1.0, rgb=RUBBER):
    """An offcut of a rubber sole sheet with square studs (the waffle tread, generic)."""
    c.save(); c.translate(x, y); c.rotate(rot)
    W, H = cols * s, rows * s
    R = skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H)
    p = skia.Path(); p.addRoundRect(R, s * 0.4, s * 0.4)
    _shadow(c, p, 22, 34, 0.45 * a, 20)
    c.drawPath(p, paint(_shade(rgb, 0.7), a))
    for i in range(cols):
        for j in range(rows):
            cx_, cy_ = -W / 2 + (i + 0.5) * s, -H / 2 + (j + 0.5) * s
            q = s * 0.36
            c.drawRect(skia.Rect.MakeLTRB(cx_ - q, cy_ - q, cx_ + q, cy_ + q), paint(rgb, a))
            c.drawLine(cx_ - q, cy_ - q, cx_ + q, cy_ - q, paint(_mix(rgb, (255, 255, 255), 0.25), a, stroke=s * 0.05))
    c.restore()


def draw_hammer(c, x, y, L, rot, a=1.0):
    """A cobbler's hammer: a round steel face on a beech handle."""
    c.save(); c.translate(x, y); c.rotate(rot)
    hd = skia.Path(); hd.addRoundRect(skia.Rect.MakeXYWH(-L * 0.06, -L * 0.5, L * 0.12, L * 1.0), 40, 40)
    head = skia.Path(); head.addRoundRect(skia.Rect.MakeXYWH(-L * 0.22, -L * 0.62, L * 0.44, L * 0.16), 30, 30)
    _shadow(c, hd, 24, 34, 0.4 * a, 18); _shadow(c, head, 26, 38, 0.45 * a, 18)
    c.drawPath(hd, paint(BEECH, a))
    c.drawPath(head, paint(STEEL_DK, a))
    c.drawCircle(-L * 0.22, -L * 0.54, L * 0.09, paint(STEEL, a))
    c.drawRect(skia.Rect.MakeXYWH(-L * 0.2, -L * 0.6, L * 0.4, L * 0.03), paint((255, 255, 255), 0.25 * a))
    c.restore()


def draw_punch(c, x, y, L, rot, a=1.0):
    """A rotary hole punch: two steel arms, a turret of six tubes."""
    c.save(); c.translate(x, y); c.rotate(rot)
    arm = skia.Path(); arm.moveTo(-L * 0.5, -L * 0.05); arm.lineTo(L * 0.2, -L * 0.09); arm.lineTo(L * 0.2, L * 0.09)
    arm.lineTo(-L * 0.5, L * 0.05); arm.close()
    _shadow(c, arm, 22, 34, 0.4 * a, 18)
    c.drawPath(arm, paint(STEEL_DK, a))
    c.drawRect(skia.Rect.MakeXYWH(-L * 0.48, -L * 0.03, L * 0.36, L * 0.06), paint((150, 40, 30), 0.85 * a))
    c.drawCircle(L * 0.28, 0, L * 0.16, paint(STEEL, a))
    for k in range(6):
        ang = k * math.pi / 3
        c.drawCircle(L * 0.28 + math.cos(ang) * L * 0.1, math.sin(ang) * L * 0.1, L * (0.018 + 0.006 * k), paint((40, 40, 44), a))
    c.restore()


def draw_iron(c, x, y, L, rot, a=1.0):
    """A pricking iron: a steel bar with a row of diamond teeth, a beech grip."""
    c.save(); c.translate(x, y); c.rotate(rot)
    bar = skia.Path(); bar.addRoundRect(skia.Rect.MakeXYWH(-L * 0.5, -L * 0.07, L * 0.6, L * 0.14), 16, 16)
    grip = skia.Path(); grip.addRoundRect(skia.Rect.MakeXYWH(L * 0.1, -L * 0.06, L * 0.4, L * 0.12), 30, 30)
    _shadow(c, bar, 20, 30, 0.4 * a, 14); _shadow(c, grip, 20, 30, 0.4 * a, 14)
    c.drawPath(bar, paint(STEEL, a))
    for k in range(8):
        tx = -L * 0.47 + k * L * 0.07
        d = skia.Path(); d.moveTo(tx, L * 0.07); d.lineTo(tx + L * 0.02, L * 0.1); d.lineTo(tx + L * 0.04, L * 0.07); d.close()
        c.drawPath(d, paint(STEEL_DK, a))
    c.drawPath(grip, paint(BEECH, a))
    c.restore()


def draw_needle(c, x, y, dx, dy, L, a=1.0, thread_to=None):
    """A steel harness needle pointing along (dx, dy) with its blunt point at (x, y); the blue thread runs from its
    eye back to thread_to."""
    ex, ey = x - dx * L, y - dy * L
    nx, ny = -dy, dx
    if thread_to is not None:
        tp = paint(BLUE, a, stroke=13)
        p = skia.Path(); p.moveTo(ex + dx * L * 0.06, ey + dy * L * 0.06)
        mx, my = (ex + thread_to[0]) / 2 + nx * 60, (ey + thread_to[1]) / 2 + ny * 60
        p.quadTo(mx, my, thread_to[0], thread_to[1])
        c.drawPath(p, paint((0, 0, 0), 0.3 * a, stroke=13, blur=6))
        c.drawPath(p, tp)
    c.drawLine(ex + 14, ey + 22, x + 14, y + 22, paint((0, 0, 0), 0.4 * a, stroke=20, blur=8))
    sp = paint(STEEL, a, stroke=16); sp.setStrokeCap(skia.Paint.kRound_Cap)
    c.drawLine(ex, ey, x, y, sp)
    c.drawLine(ex + nx * 3, ey + ny * 3, x + nx * 3, y + ny * 3, paint((255, 255, 255), 0.6 * a, stroke=5))
    c.drawOval(skia.Rect.MakeXYWH(ex + dx * L * 0.04 - 9, ey + dy * L * 0.04 - 9, 18, 18), paint((40, 40, 44), a))


def draw_shoe(c, x, y, L, a=1.0, rgb=INK, fill=None, stroke=10, flip=False):
    """A generic low running shoe in profile (toe to the right; flip=True to the left): one outline, a sole line,
    lace marks. No stripes, no logo, no real model's trade dress."""
    c.save(); c.translate(x, y)
    if flip:
        c.scale(-1, 1)
    h = L * 0.34
    p = skia.Path()
    p.moveTo(-L * 0.5, 0)
    p.lineTo(L * 0.42, 0)
    p.cubicTo(L * 0.52, 0, L * 0.53, -h * 0.30, L * 0.44, -h * 0.40)
    p.cubicTo(L * 0.30, -h * 0.52, L * 0.12, -h * 0.62, -L * 0.02, -h * 0.92)
    p.lineTo(-L * 0.22, -h * 1.0)
    p.cubicTo(-L * 0.30, -h * 0.80, -L * 0.40, -h * 0.80, -L * 0.46, -h * 0.98)
    p.cubicTo(-L * 0.52, -h * 0.70, -L * 0.53, -h * 0.30, -L * 0.5, 0)
    p.close()
    if fill is not None:
        c.drawPath(p, paint(fill, a))
    c.drawPath(p, paint(rgb, a, stroke=stroke))
    c.drawLine(-L * 0.49, -h * 0.16, L * 0.47, -h * 0.16, paint(rgb, a, stroke=stroke * 0.8))
    for k in range(4):
        lx = -L * 0.04 + k * L * 0.07
        c.drawLine(lx, -h * (0.80 - k * 0.07), lx + L * 0.05, -h * (0.70 - k * 0.07), paint(rgb, a, stroke=stroke * 0.7))
    c.restore()


def draw_camera(c, x, y, w, a=1.0, rgb=INK, stroke=10):
    """A generic 1960s camera outline: body, prism hump, lens, shutter button."""
    h = w * 0.55
    c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), w * 0.06, w * 0.06, paint(rgb, a, stroke=stroke))
    hp = skia.Path(); hp.moveTo(x - w * 0.16, y - h / 2); hp.lineTo(x - w * 0.10, y - h * 0.82)
    hp.lineTo(x + w * 0.10, y - h * 0.82); hp.lineTo(x + w * 0.16, y - h / 2)
    c.drawPath(hp, paint(rgb, a, stroke=stroke))
    c.drawCircle(x, y + h * 0.04, h * 0.30, paint(rgb, a, stroke=stroke))
    c.drawCircle(x, y + h * 0.04, h * 0.16, paint(rgb, a, stroke=stroke * 0.7))
    c.drawRect(skia.Rect.MakeXYWH(x + w * 0.26, y - h * 0.62, w * 0.12, h * 0.12), paint(rgb, a, stroke=stroke * 0.8))


# ---------------------------------------------------------------- the unit: one stud of a rubber sole sheet
MATS = {   # face, highlight, base (the sheet round the stud), shadow edge
    "black": (RUBBER, RUBBER_HI, (58, 55, 54), RUBBER_DK),
    "gum": (GUM, GUM_HI, (178, 122, 52), GUM_DK),
    "blue": (BLUE, BLUE_HI, (30, 78, 176), BLUE_DK),
    "dim": ((176, 164, 140), (196, 186, 166), (186, 174, 150), (150, 138, 114)),
}


def draw_stud(c, x, y, pitch, style, a=1.0, frac=1.0, k=1.0, detail=True):
    """One cell of a rubber sole sheet centred at (x, y): the sheet square (pitch) and its raised square stud.
    style: 'black' (sales), 'gum' (owed / tied up), 'blue' (cash, the key figure), 'dim', 'ghost' (a pencil outline:
    laid out), 'hole' (punched through: the card shows through, a dark inner shadow). frac < 1 cuts the cell from
    the right (a fraction of a unit); k scales the stud (a pop-in)."""
    if a <= 0 or frac <= 0:
        return
    h = pitch / 2
    x0 = x - h
    wcell = pitch * frac
    if style == "ghost":
        p = paint(_shade(GHOST, 0.88), 0.95 * a, stroke=max(3.0, pitch * 0.05))
        q = pitch * 0.34
        c.drawRect(skia.Rect.MakeLTRB(x - q, y - q, min(x + q, x0 + wcell - pitch * 0.16), y + q), p)
        return
    if style == "hole":
        q = pitch * 0.36
        R = skia.Rect.MakeLTRB(x - q, y - q, min(x + q, x0 + wcell - pitch * 0.14), y + q)
        c.drawRect(R, paint((60, 44, 30), 0.9 * a))
        c.drawRect(R.makeInset(pitch * 0.05, pitch * 0.05).makeOffset(pitch * 0.03, pitch * 0.04), paint(MANILA_DK, a))
        c.drawRect(R, paint(BLUE_DEEP, 0.9 * a, stroke=max(3.0, pitch * 0.04)))
        return
    face, hi, base, edge = MATS[style]
    c.drawRect(skia.Rect.MakeXYWH(x0, y - h, wcell + 0.5, pitch + 0.5), paint(base, a))
    q = pitch * 0.33 * k
    R = skia.Rect.MakeLTRB(x - q, y - q, min(x + q, x0 + wcell - pitch * 0.17), y + q)
    if R.width() <= 0:
        return
    if detail:
        c.drawRect(R.makeOffset(pitch * 0.05, pitch * 0.07), paint(edge, 0.9 * a))
    c.drawRect(R, paint(face, a))
    if detail:
        c.drawLine(R.left(), R.top(), R.right(), R.top(), paint(hi, 0.9 * a, stroke=pitch * 0.05))
        c.drawLine(R.left(), R.top(), R.left(), R.bottom(), paint(hi, 0.6 * a, stroke=pitch * 0.04))


# ====================================================================== the board

FILLER_KINDS = ("last", "awl", "spool", "offcut", "sole", "knife", "tacks", "last", "iron", "punch", "hammer", "offcut")


class BenchBoard(Item):
    """THE PATTERN BENCH, the whole world: the walnut bench, the hide, the tools between the cards, the SEAM (the
    route through every row: pricked holes in a creased groove, STITCHED in blue waxed thread behind the camera, a
    harness needle leading it while the camera glides), the CARDS (manila pattern board), the TAGS (dark leather: J
    numeral / title / sub in cream foil; U blank until LabelMark) and the legend card.
    BenchBoard(zones=[(x, y, label)], ulabels=[(x, y, label)], jlabels=[(x, y, numeral, title, sub, label)],
               path=[(x, y)] (the seam's centre line), extent=(l, t, r, b), legend="...")
    Set .film = film (scene.py does) for the stitched seam. base(c, res, rect, t) draws the plain board inside rect."""
    z = -90

    def __init__(self, zones, ulabels, jlabels, path, extent, legend=""):
        super().__init__(-1.0, None, None, False)
        self.zones, self.ulabels, self.jlabels, self.path, self.extent, self.legend = zones, ulabels, jlabels, path, extent, legend
        self.cum = _poly_len(path)
        self.film = None
        self._ts = self._s = None
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.route_bb = skia.Rect.MakeLTRB(min(p[0] for p in path) - 700, min(p[1] for p in path) - 700,
                                           max(p[0] for p in path) + 700, max(p[1] for p in path) + 700)
        self._seam_path = _poly_path(path, 0.0, None, self.cum)
        self.holes = []                              # (s, x, y, dx, dy)
        s = HOLE * 0.5
        while s < self.cum[-1]:
            x_, y_ = _poly_point(path, self.cum, s)
            dx, dy = _poly_dir(path, self.cum, s)
            self.holes.append((s, x_, y_, dx, dy))
            s += HOLE
        self.hide_path = self._make_hide()
        rows = sorted({zy for (_, zy, _) in zones})
        self.legend_rect = skia.Rect.MakeXYWH(X_LEFT - LABEL_W / 2 + 200, rows[-1] + SEAM_DY + 520, 6600, 1100)
        self.fillers = [f for f in self._make_fillers()
                        if not (self.legend and skia.Rect.Intersects(f[1], self.legend_rect.makeOutset(300, 300)))]

    # ---------------------------------------------------------------- the hide's natural outline (deterministic)
    def _make_hide(self):
        l, t, r, b = self.extent
        ins = 1500.0
        L_, T_, R_, B_ = l + ins, t + ins, r - ins, b - ins
        W_, H_ = R_ - L_, B_ - T_
        pts = []
        n_side = (14, 7)
        # walk the rectangle clockwise; push points in/out with a smooth wobble; four leg lobes at the corners,
        # a neck at the left middle and a tail at the right middle (a hide's silhouette)
        def push(x, y, nx, ny, i):
            w = 380 * math.sin(i * 0.9) + 260 * math.sin(i * 2.3 + 1.0) + 160 * (_hash(i * 7.7) - 0.5)
            return x + nx * w, y + ny * w
        i = 0
        for k in range(n_side[0]):                  # top edge, left -> right
            u = k / n_side[0]
            pts.append(push(L_ + W_ * u, T_, 0, -1, i)); i += 1
        for k in range(n_side[1]):                  # right edge, top -> bottom
            u = k / n_side[1]
            ex = 700 if 0.35 < u < 0.65 else 0
            pts.append(push(R_ + ex, T_ + H_ * u, 1, 0, i)); i += 1
        for k in range(n_side[0]):                  # bottom edge, right -> left
            u = k / n_side[0]
            pts.append(push(R_ - W_ * u, B_, 0, 1, i)); i += 1
        for k in range(n_side[1]):                  # left edge, bottom -> top
            u = k / n_side[1]
            ex = 600 if 0.35 < u < 0.65 else 0
            pts.append(push(L_ - ex, B_ - H_ * u, -1, 0, i)); i += 1
        # leg lobes: pull the four corners outwards diagonally
        out = []
        for (x, y) in pts:
            for (cx_, cy_, sx, sy) in ((L_, T_, -1, -1), (R_, T_, 1, -1), (R_, B_, 1, 1), (L_, B_, -1, 1)):
                d = math.hypot(x - cx_, y - cy_)
                if d < 3200:
                    k_ = (1 - d / 3200) ** 2 * 1500
                    x, y = x + sx * k_, y + sy * k_
            out.append((clamp(x, l + 160, r - 160), clamp(y, t + 160, b - 160)))
        return _smooth_closed(out, 6)

    # ---------------------------------------------------------------- the tools between and round the cards
    def _make_fillers(self):
        out = []
        rows = sorted({zy for (_, zy, _) in self.zones})
        cols = sorted({zx for (zx, _, _) in self.zones})
        seed = 0
        for zy in rows:                              # the gaps between cards along each row (and to the tags)
            xs = [X_LEFT + LABEL_W / 2 + 80] + [v for zx in cols for v in (zx - ZONE_W / 2 - 40, zx + ZONE_W / 2 + 40)] + \
                 [X_RIGHT - LABEL_W / 2 - 80]
            for i in range(0, len(xs), 2):
                x0, x1 = xs[i], xs[i + 1]
                if x1 - x0 < 500:
                    continue
                seed += 1
                out.append((FILLER_KINDS[(seed * 7) % len(FILLER_KINDS)], skia.Rect.MakeLTRB(x0, zy - ZONE_H / 2, x1, zy + ZONE_H / 2), seed))
        # above row 1 and below the last row: a strip of tools along the hide
        l, t, r, b = self.extent
        for (y0, y1) in ((rows[0] - ZONE_H / 2 - 1700, rows[0] - ZONE_H / 2 - 200),
                         (rows[-1] + SEAM_DY + 450, rows[-1] + SEAM_DY + 1900)):
            x = X_LEFT - LABEL_W / 2 - 1200
            while x < X_RIGHT + LABEL_W / 2 + 900:
                w = 1500 + 900 * _hash(seed * 3.1)
                seed += 1
                out.append((FILLER_KINDS[(seed * 5) % len(FILLER_KINDS)], skia.Rect.MakeLTRB(x, y0, x + w, y1), seed))
                x += w + 500
        return out

    # ---------------------------------------------------------------- the route as a path
    def point(self, s):
        return _poly_point(self.path, self.cum, s)

    def direction(self, s):
        return _poly_dir(self.path, self.cum, s)

    def project(self, x, y):
        """arc length of the seam point nearest to (x, y)"""
        best, bs = 1e30, 0.0
        for i in range(len(self.path) - 1):
            (x0, y0), (x1, y1) = self.path[i], self.path[i + 1]
            dx, dy = x1 - x0, y1 - y0
            L2 = dx * dx + dy * dy or 1.0
            u = clamp(((x - x0) * dx + (y - y0) * dy) / L2)
            px, py = x0 + dx * u, y0 + dy * u
            d = (px - x) ** 2 + (py - y) ** 2
            if d < best:
                best, bs = d, self.cum[i] + u * math.sqrt(L2)
        return bs

    def lit_s(self, t):
        """How far the seam is stitched at t: the camera's progress (its nearest seam point, never going back), the
        stitching front running at most 16,000 px a second (round a corner it runs on ahead of the camera).
        Sampled once per process from the camera path, every 0.05 s."""
        if self.film is None:
            return 0.0
        if self._ts is None:
            f = self.film
            ts = np.arange(-0.5, f.duration + 0.55, 0.05)
            s = np.maximum.accumulate(np.array([self.project(*f.camera(max(0.0, float(tt)))[:2]) for tt in ts]))
            out = s.copy()
            for i in range(1, len(s)):
                out[i] = min(s[i], out[i - 1] + 16000 * 0.05)
            self._ts, self._s = ts, out
        return float(np.interp(t, self._ts, self._s))

    # ---------------------------------------------------------------- drawing
    def bounds(self, res):
        return None

    def _cache_scale(self, res):
        R = self.rect
        return min(res.scale, 8192 / max(R.width(), R.height()))

    def draw(self, c, res, t):
        self.base(c, res, res.view, t)

    def base(self, c, res, rect, t=None, shadow=True):
        k = res.screen_scale
        cs = self._cache_scale(res)
        c.drawRect(rect, paint(WALNUT, 1.0))
        _tile(c, walnut_tex(), rect, 3200.0, skia.Paint())
        if not skia.Rect.Intersects(rect, self.rect):
            return
        r2 = skia.Rect.MakeLTRB(max(rect.left(), self.rect.left()), max(rect.top(), self.rect.top()),
                                min(rect.right(), self.rect.right()), min(rect.bottom(), self.rect.bottom()))
        if k > cs * 1.02:                            # close: live vectors, culled to the view (the cache would blur)
            c.save(); c.clipRect(r2, skia.ClipOp.kIntersect, True)
            self._static(c, res, r2, k, shadow)
            c.restore()
        else:                                        # far: one cached image of the static board (built once a process)
            key = ("bench", id(self))
            if key not in res.cache:
                R = self.rect
                w, h = int(R.width() * cs) + 2, int(R.height() * cs) + 2
                surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.ColorType.kRGBA_8888_ColorType,
                                                                   skia.AlphaType.kPremul_AlphaType))
                with surf as cc:
                    cc.clear(skia.Color(0, 0, 0, 0)); cc.scale(cs, cs); cc.translate(-R.left(), -R.top())
                    self._static(cc, res, R, cs, True)
                res.cache[key] = surf.makeImageSnapshot().withDefaultMipmaps()
            img = res.cache[key]
            R = self.rect
            src = skia.Rect.MakeLTRB((r2.left() - R.left()) * cs, (r2.top() - R.top()) * cs,
                                     (r2.right() - R.left()) * cs, (r2.bottom() - R.top()) * cs)
            c.drawImageRect(img, src, r2, SAMPLING, skia.Paint(AntiAlias=True), skia.Canvas.kStrict_SrcRectConstraint)
        if t is not None:
            self._seam(c, res, r2, t, k, far=(k <= cs * 1.02))

    # ---------------------------------------------------------------- the static board
    def _static(self, c, res, rect, k, shadow=True):
        detail = k > 0.06
        mw = max(1.0, 0.9 / max(k, 1e-6))            # a hairline at this scale
        hp = self.hide_path
        inner = self.rect.makeInset(3400, 3400).contains(rect)     # deep inside the hide: no edge, no clip (faster)
        if shadow and not inner:
            c.save(); c.translate(90, 140); c.drawPath(hp, paint((0, 0, 0), 0.6, blur=160)); c.restore()
        c.save()
        if not inner:
            c.clipPath(hp, skia.ClipOp.kIntersect, True)
        _tile(c, hide_tex(), rect, 2600.0, skia.Paint(), off=(self.rect.left(), self.rect.top()))
        R = self.rect
        cy_ = R.centerY() - R.height() * 0.08
        g = skia.GradientShader.MakeLinear([skia.Point(0, R.top()), skia.Point(0, R.bottom())],
                                           [color((0, 0, 0), 0.10), color((255, 236, 200), 0.05), color((0, 0, 0), 0.0),
                                            color((0, 0, 0), 0.12)], [0.0, (cy_ - R.top()) / R.height(), 0.62, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRect(rect, gp)
        c.restore()
        # the hide's natural edge: thinner, darker, a little translucent
        if not inner:
            c.save(); c.clipPath(hp, skia.ClipOp.kIntersect, True)
            c.drawPath(hp, paint(HIDE_EDGE, 0.55, stroke=520, blur=160))
            c.drawPath(hp, paint(HIDE_EDGE, 0.5, stroke=90, blur=20))
            c.restore()
            c.drawPath(hp, paint((70, 42, 24), 0.9, stroke=max(10.0, mw)))
        # the tools
        for (kind, R_, seed) in self.fillers:
            if skia.Rect.Intersects(rect, R_.makeOutset(400, 400)):
                self._filler(c, kind, R_, seed, detail)
        # the seam's creased groove (pricked holes are drawn live with the thread)
        if skia.Rect.Intersects(rect, self.route_bb):
            c.drawPath(self._seam_path, paint(_shade(HIDE, 0.82), 0.9, stroke=max(46.0, mw)))
            c.drawPath(self._seam_path, paint(_shade(HIDE, 1.12), 0.5, stroke=max(10.0, mw)))
            if not detail:
                pass
        # the cards
        for (zx, zy, lab) in self.zones:
            if skia.Rect.Intersects(rect, skia.Rect.MakeXYWH(zx - ZONE_W / 2 - 300, zy - ZONE_H / 2 - 300, ZONE_W + 600, ZONE_H + 600)):
                self._card(c, res, zx, zy, lab, k, detail)
        # the tags
        for (ux, uy, lab) in self.ulabels:
            if skia.Rect.Intersects(rect, skia.Rect.MakeXYWH(ux - LABEL_W / 2 - 400, uy - LABEL_H / 2 - 400, LABEL_W + 800, LABEL_H + 800)):
                self._tag(c, res, ux, uy, k, detail)
        for jl in self.jlabels:
            jx, jy = jl[0], jl[1]
            if skia.Rect.Intersects(rect, skia.Rect.MakeXYWH(jx - LABEL_W / 2 - 400, jy - LABEL_H / 2 - 400, LABEL_W + 800, LABEL_H + 800)):
                self._tag(c, res, jx, jy, k, detail)
                self._jtitle(c, res, *jl)
        self._legend(c, res, rect)

    def _filler(self, c, kind, R, seed, detail):
        w, h = R.width(), R.height()
        cx_, cy_ = R.centerX(), R.centerY()
        jx = (_hash(seed * 1.9) - 0.5) * w * 0.2
        jy = (_hash(seed * 2.7) - 0.5) * h * 0.25
        rot = (_hash(seed * 3.3) - 0.5) * 40
        big = min(w, h)
        if kind == "last":
            draw_last(c, cx_ + jx, cy_ + jy, min(w * 0.9, 1500), rot + (90 if h > w * 1.2 else 0), 1.0, detail)
            if detail:
                draw_tacks(c, cx_ - jx * 2, cy_ + h * 0.33, 4, seed, 1.0, 180)
        elif kind == "awl":
            draw_awl(c, cx_ + jx, cy_ - h * 0.18, min(w * 0.85, 1100), 60 + rot, 1.0)
            draw_offcut(c, cx_ - jx, cy_ + h * 0.25, big * 0.5, big * 0.32, rot * 2, seed)
        elif kind == "spool":
            draw_spool(c, cx_ - w * 0.15 + jx, cy_ - h * 0.1 + jy, min(big * 0.26, 300), 1.0)
            if detail:
                draw_tacks(c, cx_ + w * 0.2, cy_ + h * 0.3, 5, seed, 1.0, 200)
        elif kind == "offcut":
            draw_offcut(c, cx_ + jx, cy_ - h * 0.15, w * 0.7, h * 0.36, rot, seed)
            draw_offcut(c, cx_ - jx, cy_ + h * 0.25, w * 0.5, h * 0.26, -rot, seed + 5)
        elif kind == "sole":
            s = min(big / 9.0, 120.0)
            draw_sole(c, cx_ + jx, cy_ + jy, int(clamp(w * 0.75 / s, 3, 9)), int(clamp(h * 0.55 / s, 3, 9)), s, rot * 0.5, 1.0,
                      RUBBER if _hash(seed) < 0.6 else GUM)
        elif kind == "knife":
            draw_knife(c, cx_ + jx, cy_ + jy, min(big * 0.3, 380), rot * 2, 1.0)
        elif kind == "tacks":
            draw_offcut(c, cx_, cy_, w * 0.6, h * 0.5, rot, seed, rgb=_shade(HIDE, 0.6))
            if detail:
                draw_tacks(c, cx_, cy_, 9, seed, 1.0, min(w, h) * 0.3)
        elif kind == "iron":
            draw_iron(c, cx_ + jx, cy_ + jy, min(w * 0.85, 900), 90 + rot, 1.0)
        elif kind == "punch":
            draw_punch(c, cx_ + jx, cy_ + jy, min(w * 0.85, 1100), 75 + rot, 1.0)
        elif kind == "hammer":
            draw_hammer(c, cx_ + jx, cy_ + jy, min(h * 0.6, 1000), rot, 1.0)

    def _card(self, c, res, zx, zy, lab, k, detail):
        R = skia.Rect.MakeXYWH(zx - ZONE_W / 2, zy - ZONE_H / 2, ZONE_W, ZONE_H)
        rr = skia.RRect.MakeRectXY(R, 24, 24)
        c.drawRoundRect(R.makeOffset(30, 46), 24, 24, paint((0, 0, 0), 0.45, blur=36 if detail else None))
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        _tile(c, manila_tex(), R, 1400.0, skia.Paint(), off=(R.left(), R.top()))
        g = skia.GradientShader.MakeRadial(skia.Point(zx - 500, zy - 350), ZONE_W * 0.75,
                                           [color((255, 255, 255), 0.07), color((0, 0, 0), 0.0), color((60, 40, 20), 0.08)], [0.0, 0.6, 1.0])
        gp = skia.Paint(); gp.setShader(g); c.drawRect(R, gp)
        c.restore()
        mw = max(1.0, 0.9 / max(k, 1e-6))
        c.drawRRect(rr, paint(_shade(MANILA, 0.72), 0.9, stroke=max(5.0, mw)))
        if not detail:
            return
        # pattern notches (small V cuts in the edges)
        for (nx_, ny_, ang) in ((R.left() + ZONE_W * 0.3, R.top(), 0), (R.left() + ZONE_W * 0.72, R.top(), 0),
                                (R.left() + ZONE_W * 0.4, R.bottom(), 180), (R.left() + ZONE_W * 0.8, R.bottom(), 180),
                                (R.left(), zy + 220, -90), (R.right(), zy - 260, 90)):
            c.save(); c.translate(nx_, ny_); c.rotate(ang)
            v = skia.Path(); v.moveTo(-26, -2); v.lineTo(0, 40); v.lineTo(26, -2); v.close()
            c.drawPath(v, paint((96, 62, 36), 1.0))
            c.restore()
        draw_eyelet(c, R.left() + 120, R.top() + 120, 34)
        # a pencil grain line along the bottom edge and the pattern's name
        gp_ = paint(GHOST, 0.9, stroke=max(4.0, mw))
        y_g = R.bottom() - 52
        x_a, x_b = R.left() + 560, R.left() + 1460
        c.drawLine(x_a, y_g, x_b, y_g, gp_)
        for (xx, sgn) in ((x_a, 1), (x_b, -1)):
            c.drawLine(xx, y_g, xx + sgn * 40, y_g - 22, gp_); c.drawLine(xx, y_g, xx + sgn * 40, y_g + 22, gp_)
        draw_text(c, res, "PATTERN " + lab, R.left() + 120, R.bottom() - 34, 52, "cond", MUTE, 0.55, 0.12, "left")

    def _tag(self, c, res, x, y, k, detail):
        R = skia.Rect.MakeXYWH(x - LABEL_W / 2, y - LABEL_H / 2, LABEL_W, LABEL_H)
        c.drawRoundRect(R.makeOffset(34, 54), 70, 70, paint((0, 0, 0), 0.55, blur=46))
        g = skia.GradientShader.MakeLinear([skia.Point(x, R.top()), skia.Point(x, R.bottom())],
                                           [color(CHESTNUT_HI, 1.0), color(CHESTNUT, 1.0), color(_shade(CHESTNUT, 0.8), 1.0)], [0.0, 0.45, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRoundRect(R, 70, 70, gp)
        if detail:
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, 70, 70), skia.ClipOp.kIntersect, True)
            p2 = skia.Paint(); p2.setAlphaf(0.35); p2.setBlendMode(skia.BlendMode.kMultiply)
            _tile(c, hide_tex(), R, 1300.0, p2)
            c.restore()
            sp = paint(FOIL_MUTE, 0.75, stroke=9); sp.setPathEffect(skia.DashPathEffect.Make([40.0, 26.0], 0))
            c.drawRoundRect(R.makeInset(80, 80), 40, 40, sp)
            c.drawRoundRect(R.makeInset(6, 6), 64, 64, paint((40, 20, 10), 0.6, stroke=12))
            draw_eyelet(c, R.right() - 150, y, 56)

    def _jtitle(self, c, res, x, y, numeral, title, sub, lab):
        R = skia.Rect.MakeXYWH(x - LABEL_W / 2, y - LABEL_H / 2, LABEL_W, LABEL_H)
        draw_text(c, res, numeral, R.left() + 250 + 5, y + 216, 600, "cond", (20, 10, 4), 0.6, 0.02, "left")
        draw_text(c, res, numeral, R.left() + 250, y + 210, 600, "cond", FOIL, 0.92, 0.02, "left")
        nx = R.left() + 250 + text_width(res, numeral, 600, "cond", 0.02) + 160
        tsz = min(240, kit.fit(res, title, R.right() - 330 - nx, "cond", 0.04))
        draw_text(c, res, title, nx, y + 30, tsz, "cond", FOIL, 0.95, 0.04, "left")
        ssz = min(110, kit.fit(res, sub, R.right() - 330 - nx, "cond", 0.08))
        draw_text(c, res, sub, nx, y + 210, ssz, "cond", FOIL_MUTE, 0.95, 0.08, "left")

    def _legend(self, c, res, rect):
        if not self.legend:
            return
        LR = self.legend_rect
        lw, lh = LR.width(), LR.height()
        if not skia.Rect.Intersects(rect, LR.makeOutset(200, 200)):
            return
        c.drawRect(LR.makeOffset(26, 40), paint((0, 0, 0), 0.45, blur=26))
        c.drawRect(LR, paint(MANILA, 1.0))
        c.drawRect(LR.makeInset(40, 40), paint(INK, 0.8, stroke=10))
        c.drawLine(LR.left() + 40, LR.top() + 450, LR.right() - 40, LR.top() + 450, paint(INK, 0.8, stroke=8))
        lines = self.legend.split("\n")
        for i, s in enumerate(lines):
            sz = 220 if i == 0 else 110
            sz = min(sz, kit.fit(res, s, lw - 300, "cond", 0.06))
            draw_text(c, res, s, LR.left() + 150, LR.top() + (330 if i == 0 else 640 + (i - 1) * 180), sz, "cond", INK, 0.9, 0.06, "left")

    # ---------------------------------------------------------------- the seam: pricked holes, stitched behind the camera
    def _seam(self, c, res, r2, t, k, far=False):
        grow = r2.makeOutset(600, 600)
        if not skia.Rect.Intersects(grow, self.route_bb):
            return
        lit = self.lit_s(t) if self.film is not None else 0.0
        if far:
            if lit > 1:
                w = max(60.0, 2.6 / max(k, 1e-6))
                lp = paint(BLUE, 0.95, stroke=w); lp.setStrokeJoin(skia.Paint.kRound_Join)
                lp.setPathEffect(skia.DashPathEffect.Make([w * 2.4, w * 1.2], 0))
                c.drawPath(_poly_path(self.path, 0.0, lit, self.cum), lp)
            return
        x0, y0, x1, y1 = grow.left(), grow.top(), grow.right(), grow.bottom()
        hp = paint((52, 32, 18), 0.9)
        sp = paint(BLUE, 1.0, stroke=22); sp.setStrokeCap(skia.Paint.kRound_Cap)
        sh = paint(BLUE_HI, 0.7, stroke=6); sh.setStrokeCap(skia.Paint.kRound_Cap)
        ss = paint((0, 0, 0), 0.35, stroke=22); ss.setStrokeCap(skia.Paint.kRound_Cap)
        prev = None
        for (s, x, y, dx, dy) in self.holes:
            if not (x0 < x < x1 and y0 < y < y1):
                prev = (s, x, y, dx, dy)
                continue
            nx, ny = -dy, dx
            # the pricked slit (slanted, as a diamond pricking iron leaves it)
            ax, ay = x + (dx * 0.5 + nx * 0.5) * 16, y + (dy * 0.5 + ny * 0.5) * 16
            bx, by = x - (dx * 0.5 + nx * 0.5) * 16, y - (dy * 0.5 + ny * 0.5) * 16
            c.drawLine(ax, ay, bx, by, paint((52, 32, 18), 0.9, stroke=9))
            if prev is not None and s <= lit:
                ps, px, py, _, _ = prev
                # a saddle stitch from the previous hole to this one, slanted
                c.drawLine(px + 8, py + 12, x + 8 - dx * 12, y + 12 - dy * 12, ss)
                c.drawLine(px + dx * 10, py + dy * 10, x - dx * 12, y - dy * 12, sp)
                c.drawLine(px + dx * 14 - nx * 5, py + dy * 14 - ny * 5, x - dx * 18 - nx * 5, y - dy * 18 - ny * 5, sh)
            prev = (s, x, y, dx, dy)
        del hp
        # the lead needle: ahead of the stitching front while it moves
        v = lit - self.lit_s(t - 0.3)
        if v > 60:
            a = clamp((v - 60) / 500.0)
            dx, dy = self.direction(lit)
            hx, hy = self.point(min(self.cum[-1], lit + 420))
            tx, ty = self.point(lit)
            draw_needle(c, hx, hy, dx, dy, 420, a, thread_to=(tx, ty))


class BoardBand(Item):
    """The caption mask: the plain board over everything below `top` (a fraction of the frame height), soft edge, so no
    old cluster shows behind the burned captions. BoardBand(film, board, top=0.80, soft=0.03)"""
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
    """Lets an old cluster sink back into its card: the plain board drawn over a world rect at `strength` (0.6-0.9);
    t_out lifts it again.  Veil(board, x0, y0, x1, y1, t_in, t_out=None, strength=0.8, dur=0.5, feather=0)
    (stage 4: feather > 0 softens its edge over about that many world px, so no seam shows; 0 = as before)"""
    z = 90

    def __init__(self, board, x0, y0, x1, y1, t_in, t_out=None, strength=0.8, dur=0.5, z=None, feather=0.0):
        super().__init__(t_in, t_out, z, False)
        self.board, self.strength, self.dur, self.feather = board, strength, dur, feather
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
        if self.feather <= 0:
            c.saveLayerAlpha(r, int(255 * clamp(a)))
            c.clipRect(r)
            self.board.base(c, res, r, None, shadow=False)
            c.restore()
            return
        # (stage 4) a feathered edge: a blurred rect is the mask, the plain board is drawn into it (SrcIn): no hard seam
        R = self.rect
        lr = r.makeOutset(2, 2)
        c.save(); c.clipRect(r)
        c.saveLayer(lr, None)
        mp = skia.Paint(AntiAlias=True)
        mp.setColor(skia.Color4f(0, 0, 0, clamp(a)))
        mp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, self.feather / 2.5))
        c.drawRect(R.makeInset(self.feather, self.feather), mp)
        sp = skia.Paint(); sp.setBlendMode(skia.BlendMode.kSrcIn)
        c.saveLayer(lr, sp)
        self.board.base(c, res, r, None, shadow=False)
        c.restore()
        c.restore()
        c.restore()


# ====================================================================== the turn's tags

class Flash(Item):
    """A brass die strikes a tag: a warm flash over it, a ring that grows and fades, a small shake (sound "stamp").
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
        p = paint((255, 236, 200), self.flash * fl); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawRoundRect(r, 60, 60, p)
        s = 1 + 0.16 * ease_out_cubic(u)
        rr = skia.Rect.MakeXYWH(self.x - self.w * s / 2, self.y - self.h * s / 2, self.w * s, self.h * s)
        c.drawRoundRect(rr, 80, 80, paint(BLUE, 0.65 * fl, stroke=22))


class LabelMark(Item):
    """The chapter's payoff stamped into its U tag at t_in: a brass die comes down (its shadow shrinks onto the tag),
    strikes, lifts away, and the words are left in cream foil: a small kicker, the line, and the accent line in blue
    foil. LabelMark(x, y, t_in, kicker, line, accent)"""
    z = 64

    def __init__(self, x, y, t_in, kicker="", line="", accent="", accent_t=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.kicker, self.line, self.accent, self.accent_t = x, y, kicker, line, accent, accent_t
        self.w, self.h = LABEL_W - 460, LABEL_H - 300

    def visible(self, t):
        return t >= self.t_in - 0.3 and (self.t_out is None or t < self.t_out + 0.6)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("stamp", self.t_in, 0.6, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.02, 5, 0.22)]

    def texts_for_check(self, res):
        return [(self.kicker, 100, "cond", (self.x - 90, self.y - self.h / 2 + 200)),
                (self.line, min(210, kit.fit(res, self.line, self.w * 0.86, "cond", 0.04)), "cond", (self.x - 90, self.y + 90)),
                (self.accent, min(170, kit.fit(res, self.accent, self.w * 0.86, "cond", 0.04)), "cond", (self.x - 90, self.y + 350))]

    def _texts(self, c, res, a, aa):
        x = self.x - 90                                          # the eyelet sits at the tag's right end
        draw_text(c, res, self.kicker, x, self.y - self.h / 2 + 200, 100, "cond", FOIL_MUTE, a, 0.16, "center")
        c.drawLine(x - self.w * 0.3, self.y - self.h / 2 + 262, x + self.w * 0.3, self.y - self.h / 2 + 262,
                   paint(FOIL_MUTE, 0.5 * a, stroke=7))
        sz = min(210, kit.fit(res, self.line, self.w * 0.86, "cond", 0.04))
        draw_text(c, res, self.line, x + 4, self.y + 94, sz, "cond", (20, 10, 4), 0.5 * a, 0.04, "center")
        draw_text(c, res, self.line, x, self.y + 90, sz, "cond", FOIL, a, 0.04, "center")
        if aa > 0:
            sz2 = min(170, kit.fit(res, self.accent, self.w * 0.86, "cond", 0.04))
            draw_text(c, res, self.accent, x + 4, self.y + 354, sz2, "cond", (10, 10, 30), 0.5 * aa, 0.04, "center")
            draw_text(c, res, self.accent, x, self.y + 350, sz2, "cond", BLUE_HI, aa, 0.04, "center")

    def draw(self, c, res, t):
        f = self.fade(t)
        if f <= 0:
            return
        # the die: a brass block whose shadow closes onto the tag in the 0.25 s before t_in, lifting after
        d = t - self.t_in
        if -0.25 < d < 0.35:
            lift = (-d / 0.25) if d < 0 else (d / 0.35)
            lift = clamp(lift)
            aa_ = (1 - lift) * 0.9 * f if d < 0 else (1 - lift) * 0.8 * f
            W_, H_ = self.w * (1.0 + 0.10 * lift), self.h * (1.0 + 0.10 * lift)
            off = 60 + 260 * lift
            c.drawRoundRect(skia.Rect.MakeXYWH(self.x - 90 - W_ / 2 + off, self.y - H_ / 2 + off * 1.4, W_, H_), 40, 40,
                            paint((0, 0, 0), 0.45 * aa_, blur=40 + 80 * lift))
            if d < 0.12:
                c.drawRoundRect(skia.Rect.MakeXYWH(self.x - 90 - W_ / 2, self.y - H_ / 2 - 140 * lift, W_, H_), 40, 40,
                                paint(BRASS, 0.85 * aa_))
                c.drawRoundRect(skia.Rect.MakeXYWH(self.x - 90 - W_ / 2, self.y - H_ / 2 - 140 * lift, W_, H_).makeInset(30, 30), 30, 30,
                                paint(BRASS_HI, 0.5 * aa_, stroke=14))
        if d < 0.06:
            return
        a = f * ramp(t, self.t_in + 0.06, 0.12)
        aa = a if self.accent_t is None else a * ramp(t, self.accent_t, 0.3)
        self._texts(c, res, a, aa)


class LabelLit(Item):
    """A J tag's numeral is foil-stamped BLUE as the next chapter starts (a small flash, a ring).
    LabelLit(x, y, t_in, numeral) (x, y = the tag's centre)."""
    z = 64

    def __init__(self, x, y, t_in, numeral, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.numeral = x, y, numeral

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - LABEL_W, self.y - LABEL_H, LABEL_W * 2, LABEL_H * 2)

    def cues(self):
        return [("pop", self.t_in, 0.45, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.12)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - LABEL_W / 2, self.y - LABEL_H / 2, LABEL_W, LABEL_H)
        draw_text(c, res, self.numeral, R.left() + 250, self.y + 210, 600, "cond", BLUE, a, 0.02, "left")
        draw_text(c, res, self.numeral, R.left() + 250, self.y + 210, 600, "cond", BLUE_HI, 0.55 * a, 0.02, "left")
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            c.drawRoundRect(R.makeOutset(30 + 180 * (1 - fl), 30 + 180 * (1 - fl)), 90, 90, paint(BLUE, 0.5 * fl, stroke=22))


# ====================================================================== the unit on a card

class StudSheet(Item):
    """A rubber sole sheet of square studs (ONE STUD = the unit stated beside it), laid out from (x, y) = the TOP-LEFT
    corner in rows of `cols`; n may end on a fraction (the last stud cut). fills=[(t, lo, hi, style, dur)]: from t the
    studs lo..hi take `style` in a sweep over dur ('ghost', 'black', 'gum', 'blue', 'hole', 'dim'; a fractional hi
    splits that stud). Studs pop in slightly (k 1.25 -> 1) as they change. StudSheet(x, y, n, cols, pitch, t_in,
    fills=[...], rows_up=False)  rows_up=True stacks rows UP from (x, y) = the BOTTOM-left corner. cell(i) -> centre."""
    z = 30

    def __init__(self, x, y, n, cols, pitch, t_in, fills=(), rows_up=False, t_out=None, z=None, sfx=True, detail_min=6.0):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cols, self.pitch = x, y, n, cols, pitch
        self.fills = sorted(fills, key=lambda f: f[0])
        self.rows_up = rows_up
        self.nfull = int(math.ceil(n - 1e-9))
        self.rows = int(math.ceil(self.nfull / cols))
        self.detail_min = detail_min

    def cell(self, i):
        col, row = i % self.cols, i // self.cols
        cx_ = self.x + (col + 0.5) * self.pitch
        cy_ = (self.y - (row + 0.5) * self.pitch) if self.rows_up else (self.y + (row + 0.5) * self.pitch)
        return cx_, cy_

    def width(self):
        return min(self.cols, self.nfull) * self.pitch

    def height(self):
        return self.rows * self.pitch

    def top(self):
        return self.y - self.height() if self.rows_up else self.y

    def bounds(self, res):
        t0 = self.top()
        return skia.Rect.MakeLTRB(self.x - 200, t0 - 200, self.x + self.width() + 300, t0 + self.height() + 300)

    def cues(self):
        if not self.sfx:
            return []
        return [("clacks", f[0], 0.35, {"dur": f[4]}) for f in self.fills if f[3] not in ("ghost", "dim") and f[0] > 0.05]

    def style_at(self, i, t):
        """(style, frac_of_this_style_cut_from_left, change time) for stud i at time t; a fractional boundary inside
        stud i (lo or hi not whole) splits it: returns a list of (style, f0, f1, t_change)."""
        parts = [(None, 0.0, 1.0, -9.0)]
        for (tf, lo, hi, style, dur) in self.fills:
            if hi <= i or lo >= i + 1:
                continue
            span = max(1e-6, hi - lo)
            tc = tf + dur * clamp((i - lo) / span)
            if t < tc:
                continue
            f0, f1 = max(0.0, lo - i), min(1.0, hi - i)
            new = []
            for (st, a0, a1, tt) in parts:
                if a1 <= f0 or a0 >= f1:
                    new.append((st, a0, a1, tt)); continue
                if a0 < f0:
                    new.append((st, a0, f0, tt))
                new.append((style, max(a0, f0), min(a1, f1), tc))
                if a1 > f1:
                    new.append((st, f1, a1, tt))
            parts = new
        return parts

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        k_px = self.pitch * res.screen_scale
        detail = k_px > self.detail_min
        p = self.pitch
        # one soft shadow under each row's filled run
        for i in range(self.nfull):
            frac = min(1.0, self.n - i)
            cx_, cy_ = self.cell(i)
            for (st, f0, f1, tc) in self.style_at(i, t):
                if st is None:
                    continue
                f1 = min(f1, frac)
                if f1 <= f0:
                    continue
                pop = ramp(t, tc, 0.14)
                k = 1.0 + 0.25 * (1 - ease_out_cubic(pop))
                aa = a * min(1.0, pop * 2.5)
                if f0 <= 0.0 and f1 >= frac:
                    draw_stud(c, cx_, cy_, p, st, aa, frac, k, detail)
                else:
                    c.save()
                    c.clipRect(skia.Rect.MakeLTRB(cx_ - p / 2 + p * f0, cy_ - p, cx_ - p / 2 + p * f1, cy_ + p))
                    draw_stud(c, cx_, cy_, p, st, aa, frac, k, detail)
                    c.restore()


class StakeJoin(Item):
    """Two half studs slide together into ONE stud: (x, y) = where the whole stud lands (centre), pitch = its size;
    the halves wait apart (gap) from t_in with their labels above, slide together at join_t and lock (a small pop).
    StakeJoin(x, y, pitch, t_in, join_t, left='$500', right='$500', sub_l='KNIGHT', sub_r='BOWERMAN', style='blue')"""
    z = 32

    def __init__(self, x, y, pitch, t_in, join_t, left="", right="", sub_l="", sub_r="", style="blue", gap=None,
                 size=None, sub_size=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.pitch, self.join_t = x, y, pitch, join_t
        self.left, self.right, self.sub_l, self.sub_r, self.style = left, right, sub_l, sub_r, style
        self.gap = gap if gap is not None else pitch * 1.3
        self.size = size or pitch * 0.42
        self.sub_size = sub_size or self.size * 0.62

    def bounds(self, res):
        R = self.pitch * 2 + self.gap
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("clack", self.join_t + 0.3, 0.5, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.join_t, 0.35))
        p = self.pitch
        off = (1 - u) * self.gap / 2
        for side, lab, sub in ((-1, self.left, self.sub_l), (1, self.right, self.sub_r)):
            cx_ = self.x + side * off
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(cx_ - p if side < 0 else cx_, self.y - p, cx_ if side < 0 else cx_ + p, self.y + p))
            draw_stud(c, cx_, self.y, p, self.style, a, 1.0, 1.0, True)
            c.restore()
            la = a * (1 - u * 0.0)
            draw_text(c, res, lab, self.x + side * (self.gap / 2 + p * 0.25) * (1 - u * 0.0), self.y - p * 0.85, self.size, "cond",
                      BLUE_DEEP, la, 0.03, "center")
            draw_text(c, res, sub, self.x + side * (self.gap / 2 + p * 0.25), self.y - p * 0.85 - self.size * 1.05,
                      self.sub_size, "cond", MUTE, la, 0.08, "center")
        if u >= 1:
            fl = 1 - ramp(t, self.join_t + 0.35, 0.5)
            if fl > 0:
                c.drawRect(skia.Rect.MakeXYWH(self.x - p * 0.6, self.y - p * 0.6, p * 1.2, p * 1.2), paint(BLUE, 0.6 * fl * a, stroke=10))


class Mount(Item):
    """A white photo border with a soft shadow, drawn under a Print (z 4). Mount(x, y, w, h, t_in, rot=0, pad=46)
    (x, y = centre; w, h = the photo's size; the border adds pad)"""
    z = 4

    def __init__(self, x, y, w, h, t_in, rot=0.0, pad=46, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h, self.rot, self.pad = x, y, w, h, rot, pad

    def bounds(self, res):
        R = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2 - self.pad, -self.h / 2 - self.pad, self.w + 2 * self.pad, self.h + 2 * self.pad)
        c.drawRect(R.makeOffset(22, 36), paint((0, 0, 0), 0.40 * a, blur=28))
        c.drawRect(R, paint((251, 249, 243), a))
        c.restore()


class Tacks(Item):
    """Four brass tacks pinning a mounted photo's corners (z above the Print). Tacks(x, y, w, h, t_in, rot=0, inset=14)"""
    z = 14

    def __init__(self, x, y, w, h, t_in, rot=0.0, inset=14, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h, self.rot, self.inset = x, y, w, h, rot, inset

    def bounds(self, res):
        R = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        e = self.inset
        for (tx, ty) in ((-self.w / 2 - e, -self.h / 2 - e), (self.w / 2 + e, -self.h / 2 - e),
                         (-self.w / 2 - e, self.h / 2 + e), (self.w / 2 + e, self.h / 2 + e)):
            c.drawCircle(tx + 8, ty + 13, 30, paint((0, 0, 0), 0.45 * a, blur=6))
            c.drawCircle(tx, ty, 30, paint(BRASS, a))
            c.drawCircle(tx - 9, ty - 9, 11, paint(BRASS_HI, 0.9 * a))
            c.drawCircle(tx, ty, 30, paint(BRASS_DK, 0.7 * a, stroke=5))
        c.restore()


class Invoice(Item):
    """A small paper slip, a RECREATION (no real document's layout or words): a header word, grey rows, a rule, and
    an amount written in by hand at amt_t (a blue ink circle round it at ring_t). (x, y) = centre.
    Invoice(x, y, w, h, t_in, amt_t, amount='$35', header='INVOICE', note='RECREATION', rot=-3)"""
    z = 16

    def __init__(self, x, y, w, h, t_in, amt_t, amount="", header="INVOICE", note="RECREATION", rot=-3.0, ring_t=None,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.amt_t, self.amount = x, y, w, h, amt_t, amount
        self.header, self.note, self.rot, self.ring_t = header, note, rot, ring_t

    def bounds(self, res):
        R = max(self.w, self.h)
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("pencil", self.amt_t, 0.4, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.3)
        a = self.fade(t) * min(1.0, u * 2.5)
        if a <= 0:
            return
        k = ease_out_back(u, 1.4)
        c.save(); c.translate(self.x, self.y - (1 - k) * 60); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(18, 28), paint((0, 0, 0), 0.35 * a, blur=20))
        c.drawRect(R, paint(PAPER, a))
        L_ = R.left() + self.w * 0.09
        draw_text(c, res, self.header, L_, R.top() + self.h * 0.20, self.h * 0.12, "cond", PAPER_INK, a, 0.14, "left")
        gp = paint((206, 204, 198), a)
        for j in range(4):
            yy = R.top() + self.h * (0.34 + 0.10 * j)
            c.drawRoundRect(skia.Rect.MakeXYWH(L_, yy, self.w * (0.62 if j % 2 else 0.78), self.h * 0.035), 6, 6, gp)
        y_t = R.top() + self.h * 0.80
        c.drawLine(L_, y_t - self.h * 0.10, R.right() - self.w * 0.09, y_t - self.h * 0.10, paint(PAPER_INK, 0.8 * a, stroke=5))
        draw_text(c, res, "TOTAL", L_, y_t, self.h * 0.085, "cond", PAPER_INK, a, 0.12, "left")
        v = ramp(t, self.amt_t, 0.4)
        if v > 0:
            draw_text(c, res, self.amount, R.right() - self.w * 0.10, y_t + self.h * 0.02, self.h * 0.20, "hand", BLUE_DEEP, a,
                      0.0, "right", reveal=len(self.amount) * v + 0.999)
        if self.ring_t is not None:
            w_ = ramp(t, self.ring_t, 0.4)
            if w_ > 0:
                rr = skia.Rect.MakeXYWH(R.right() - self.w * 0.52, y_t - self.h * 0.25, self.w * 0.48, self.h * 0.36)
                c.drawArc(rr, -100, 360 * ease_out_cubic(w_), False, paint(BLUE, 0.9 * a, stroke=8))
        if self.note:
            draw_text(c, res, self.note, L_, R.bottom() - self.h * 0.05, self.h * 0.07, "cond", (120, 118, 112), a, 0.14, "left")
        c.restore()


class TermPaper(Item):
    """A typed page, a RECREATION: a header of grey bars, grey rows of body copy, and ONE real passage typed in mono
    (the lines given), highlighted blue line by line at hl=[t per line] (multiply). (x, y) = centre top.
    TermPaper(x, y, w, h, t_in, lines, hl=(), size=64, rot=-1.5, note=None, top_rows=4, bottom_rows=3)"""
    z = 12

    def __init__(self, x, y, w, h, t_in, lines, hl=(), size=64, rot=-1.5, note=None, top_rows=4, bottom_rows=3, t_out=None,
                 z=None, sfx=True, note_size=56):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.hl = x, y, w, h, lines, list(hl)
        self.size, self.rot, self.note, self.top_rows, self.bottom_rows = size, rot, note, top_rows, bottom_rows
        self.note_size = note_size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 300, self.y - 300, self.w + 600, self.h + 600)

    def cues(self):
        return [("marker", t_, 0.4, {}) for t_ in self.hl if t_ > 0.05] if self.sfx else []

    def line_y(self, i):
        return self.y + 140 + self.top_rows * 70 + 120 + i * self.size * 1.55

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y, self.w, self.h)
        c.drawRect(R.makeOffset(22, 36), paint((0, 0, 0), 0.32 * a, blur=26))
        c.drawRect(R, paint(PAPER, a))
        L_, Rr = R.left() + 130, R.right() - 130
        gp = paint((210, 208, 202), a)
        c.drawRoundRect(skia.Rect.MakeXYWH(self.x - self.w * 0.22, self.y + 90, self.w * 0.44, 34), 8, 8, paint((190, 188, 182), a))
        for j in range(self.top_rows):
            ww = (Rr - L_) * (0.96 if j < self.top_rows - 1 else 0.55)
            c.drawRoundRect(skia.Rect.MakeXYWH(L_, self.y + 190 + j * 70, ww, 26), 6, 6, gp)
        for i, s in enumerate(self.lines):
            yb = self.line_y(i)
            if i < len(self.hl) and t >= self.hl[i]:
                u = ease_out_cubic(ramp(t, self.hl[i], 0.4))
                wl = text_width(res, s, self.size, "mono", 0.0)
                hp = paint(BLUE, 0.28 * a); hp.setBlendMode(skia.BlendMode.kMultiply)
                c.drawRect(skia.Rect.MakeLTRB(L_ - 16, yb - self.size * 0.85, L_ - 16 + (wl + 32) * u, yb + self.size * 0.30), hp)
            draw_text(c, res, s, L_, yb, self.size, "mono", PAPER_INK, a, 0.0, "left")
        y_b = self.line_y(len(self.lines) - 1) + 110
        for j in range(self.bottom_rows):
            ww = (Rr - L_) * (0.96 if j < self.bottom_rows - 1 else 0.4)
            c.drawRoundRect(skia.Rect.MakeXYWH(L_, y_b + j * 70, ww, 26), 6, 6, gp)
        if self.note:
            sz = min(self.note_size, kit.fit(res, self.note, self.w - 260, "cond", 0.10))
            draw_text(c, res, self.note, L_, R.bottom() - 60, sz, "cond", (120, 118, 112), a, 0.10, "left")
        c.restore()


class Rosette(Item):
    """A blue prize ribbon: a pleated rosette with two V-cut tails, a pale centre disc with optional text, dropping
    in at t_in. Rosette(x, y, r, t_in, text='', size=None, rot=-6)"""
    z = 34

    def __init__(self, x, y, r, t_in, text="", size=None, rot=-6.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.text, self.rot = x, y, r, text, rot
        self.size = size or r * 0.34

    def bounds(self, res):
        R = self.r * 3
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R + self.r * 2)

    def cues(self):
        return [("pop", self.t_in, 0.5, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.35)
        a = self.fade(t) * min(1.0, u * 3)
        if a <= 0:
            return
        k = ease_out_back(u, 1.6)
        r = self.r
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(0.6 + 0.4 * k, 0.6 + 0.4 * k)
        for side in (-1, 1):                         # the tails
            p = skia.Path()
            p.moveTo(side * r * 0.15, r * 0.2); p.lineTo(side * r * 0.75, r * 2.05); p.lineTo(side * r * 0.52, r * 1.80)
            p.lineTo(side * r * 0.34, r * 2.12); p.lineTo(side * r * -0.15, r * 0.35); p.close()
            _shadow(c, p, 16, 26, 0.35 * a, 14)
            c.drawPath(p, paint(BLUE_DK if side < 0 else BLUE, a))
        n = 20
        pet = skia.Path()
        for j in range(n * 2):
            ang = j * math.pi / n
            rr = r * (1.0 if j % 2 == 0 else 0.84)
            x_, y_ = math.cos(ang) * rr, math.sin(ang) * rr
            (pet.moveTo if j == 0 else pet.lineTo)(x_, y_)
        pet.close()
        _shadow(c, pet, 18, 28, 0.4 * a, 18)
        c.drawPath(pet, paint(BLUE, a))
        for j in range(n):
            ang = j * 2 * math.pi / n
            c.drawLine(math.cos(ang) * r * 0.58, math.sin(ang) * r * 0.58, math.cos(ang) * r * 0.95, math.sin(ang) * r * 0.95,
                       paint(BLUE_DK, 0.6 * a, stroke=r * 0.03))
        c.drawCircle(0, 0, r * 0.56, paint(BLUE_DK, a))
        c.drawCircle(0, 0, r * 0.50, paint((238, 236, 228), a))
        c.drawCircle(0, 0, r * 0.44, paint(BLUE, 0.8 * a, stroke=r * 0.025))
        if self.text:
            sz = min(self.size, kit.fit(res, self.text, r * 0.78, "cond", 0.06))
            draw_text(c, res, self.text, 0, sz * 0.36, sz, "cond", BLUE_DEEP, a, 0.06, "center")
        c.restore()


class Threads(Item):
    """Blue waxed threads drawn from many points to ONE point, staggered over spread, each a slack curve that pulls
    taut (straightens, a pulse) at taut_t. Threads(points=[(x, y)], to=(x, y), t_in, spread=0.6, taut_t=None, width=9)"""
    z = 26

    def __init__(self, points, to, t_in, spread=0.6, taut_t=None, width=9, sag=120, t_out=None, z=None, sfx=True,
                 rgb=BLUE, cut_t=None, cut_u=0.55):
        super().__init__(t_in, t_out, z, sfx)
        self.points, self.to, self.spread, self.taut_t, self.wd, self.sag = points, to, spread, taut_t, width, sag
        self.rgb, self.cut_t, self.cut_u = rgb, cut_t, cut_u
        xs = [p[0] for p in points] + [to[0]]
        ys = [p[1] for p in points] + [to[1]]
        self.bb = skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def bounds(self, res):
        return self.bb

    def cues(self):
        out = [("pencil", self.t_in, 0.35, {})] if self.sfx else []
        if self.sfx and self.taut_t is not None:
            out.append(("pop", self.taut_t, 0.4, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.t_in:
            return
        n = len(self.points)
        tight = 0.0 if self.taut_t is None else ease_out_cubic(ramp(t, self.taut_t, 0.25))
        pulse = 0.0 if self.taut_t is None else (1 - ramp(t, self.taut_t, 0.6)) * (t >= self.taut_t)
        tx, ty = self.to
        rgb_hi = BLUE_HI if self.rgb == BLUE else _mix(self.rgb, (255, 255, 255), 0.45)
        if self.cut_t is not None and t >= self.cut_t:
            self._draw_cut(c, t, a, tight)
            return
        for i, (x, y) in enumerate(self.points):
            t0 = self.t_in + self.spread * (i / max(1, n - 1))
            u = ease_out_cubic(ramp(t, t0, 0.45))
            if u <= 0:
                continue
            mx, my = (x + tx) / 2, (y + ty) / 2 + self.sag * (1 - tight)
            p = skia.Path(); p.moveTo(x, y); p.quadTo(mx, my, tx, ty)
            pp = partial_path(p, u)
            c.drawPath(pp, paint((0, 0, 0), 0.25 * a, stroke=self.wd, blur=4))
            c.drawPath(pp, paint(self.rgb, a, stroke=self.wd))
            if pulse > 0:
                c.drawPath(pp, paint(rgb_hi, 0.8 * pulse * a, stroke=self.wd * 0.6))
        c.drawCircle(tx, ty, self.wd * 2.4, paint(BLUE_DK if self.rgb == BLUE else _shade(self.rgb, 0.7),
                                                  a * ramp(t, self.t_in + self.spread, 0.3)))

    def _draw_cut(self, c, t, a, tight):
        """after cut_t: every thread is cut at cut_u (of its length): both ends fall slack and fade within 0.8 s"""
        v = ease_out_cubic(ramp(t, self.cut_t, 0.8))
        fa = a * (1 - v)
        if fa <= 0.01:
            return
        tx, ty = self.to
        cu = self.cut_u
        for (x, y) in self.points:
            mx, my = (x + tx) / 2, (y + ty) / 2 + self.sag * (1 - tight)
            for (s0, s1, end) in ((0.0, cu, 1), (cu, 1.0, 0)):
                p = skia.Path()
                for j in range(13):
                    s_ = s0 + (s1 - s0) * j / 12
                    bx = (1 - s_) ** 2 * x + 2 * (1 - s_) * s_ * mx + s_ * s_ * tx
                    by = (1 - s_) ** 2 * y + 2 * (1 - s_) * s_ * my + s_ * s_ * ty
                    f = ((s_ - s0) / max(1e-6, s1 - s0)) if end == 1 else ((s1 - s_) / max(1e-6, s1 - s0))
                    by += f * f * (150 if end == 1 else 210) * v
                    (p.moveTo if j == 0 else p.lineTo)(bx, by)
                c.drawPath(p, paint((0, 0, 0), 0.2 * fa, stroke=self.wd, blur=4))
                c.drawPath(p, paint(self.rgb, fa, stroke=self.wd))
        c.drawCircle(tx, ty, self.wd * 2.4, paint(BLUE_DK if self.rgb == BLUE else _shade(self.rgb, 0.7), fa))


class Analogy(Item):
    """Knight's question as a picture: two rows (CAMERAS on row_t[0], SPORTS SHOES on row_t[1]); in each a German icon
    (left, dim) and a Japanese one (right, ink), an arrow from JAPAN to GERMANY; the second row's arrow dashed with a
    blue '?'. Column heads GERMANY | JAPAN from t_in. (x, y) = top-left; w = the block's width.
    Analogy(x, y, w, t_in, row_t=(t1, t2), heads=('GERMANY', 'JAPAN'), labels=('CAMERAS', 'SHOES?'),
            kinds=('camera', 'shoe'), open_row=1)  (open_row: the row with the dashed arrow and the '?')"""
    z = 30

    def __init__(self, x, y, w, t_in, row_t, heads=("GERMANY", "JAPAN"), labels=("CAMERAS", "SPORTS SHOES"), size=96,
                 row_h=520, kinds=("camera", "shoe"), open_row=1, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.row_t, self.heads, self.labels = x, y, w, row_t, heads, labels
        self.size, self.row_h, self.kinds, self.open_row = size, row_h, kinds, open_row

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 300, self.w + 400, self.row_h * 2 + 600)

    def cues(self):
        return [("pencil", t_, 0.35, {}) for t_ in self.row_t] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        lx = self.x
        gx, jx = self.x + self.w * 0.50, self.x + self.w * 0.86
        draw_text(c, res, self.heads[0], gx, self.y, self.size * 0.9, "cond", MUTE, a, 0.10, "center")
        draw_text(c, res, self.heads[1], jx, self.y, self.size * 0.9, "cond", INK, a, 0.10, "center")
        for r in range(2):
            u = ramp(t, self.row_t[r], 0.4)
            yc = self.y + 120 + self.row_h * (r + 0.5)
            col = INK if u > 0 else DIMTXT
            draw_text(c, res, self.labels[r], lx, yc + self.size * 0.35, self.size, "cond", col, a, 0.06, "left")
            ia = a * (0.35 + 0.65 * clamp(u * 2))
            if self.kinds[r] == "camera":
                draw_camera(c, gx, yc, 330, ia * 0.7, MUTE, 12)
                draw_camera(c, jx, yc, 330, ia, INK, 14)
            else:
                draw_shoe(c, gx, yc + 60, 440, ia * 0.7, MUTE, None, 12)
                draw_shoe(c, jx, yc + 60, 440, ia, INK, None, 14)
            if u > 0:
                v = ease_out_cubic(u)
                x0, x1 = jx - 250, gx + 250
                ap = paint(BLUE, a, stroke=16)
                if r == self.open_row:
                    ap.setPathEffect(skia.DashPathEffect.Make([36.0, 24.0], 0))
                xe = x0 + (x1 - x0) * v
                c.drawLine(x0, yc - 10, xe, yc - 10, ap)
                if v > 0.9:
                    hp = skia.Path(); hp.moveTo(x1 - 10, yc - 10); hp.lineTo(x1 + 50, yc - 46); hp.lineTo(x1 + 50, yc + 26); hp.close()
                    c.drawPath(hp, paint(BLUE, a))
                if r == self.open_row and v > 0.5:
                    draw_text(c, res, "?", (x0 + x1) / 2, yc - 60, self.size * 1.7, "cond", BLUE_DEEP, a * clamp((v - 0.5) * 3), 0.0, "center")


def _sole_path(L):
    """a shoe sole seen from below / above (toe up), length L, centred"""
    w = L * 0.38
    p = skia.Path()
    p.moveTo(0, -L * 0.5)
    p.cubicTo(w * 0.55, -L * 0.5, w * 0.58, -L * 0.22, w * 0.52, -L * 0.08)
    p.cubicTo(w * 0.46, L * 0.08, w * 0.34, L * 0.20, w * 0.36, L * 0.32)
    p.cubicTo(w * 0.38, L * 0.46, w * 0.18, L * 0.5, 0, L * 0.5)
    p.cubicTo(-w * 0.18, L * 0.5, -w * 0.38, L * 0.46, -w * 0.36, L * 0.32)
    p.cubicTo(-w * 0.34, L * 0.20, -w * 0.46, L * 0.08, -w * 0.52, -L * 0.08)
    p.cubicTo(-w * 0.58, -L * 0.22, -w * 0.55, -L * 0.5, 0, -L * 0.5)
    p.close()
    return p


class PairRow(Item):
    """A row of shoe-pair icons (two soles side by side, seen from above): n icons, set down in a sweep from set_t over
    dur, pencil outlines before. (x, y) = the first icon's centre; pitch apart. PairRow(x, y, n, L, t_in, set_t,
    pitch=None, dur=0.6, rgb=INK)"""
    z = 30

    def __init__(self, x, y, n, L, t_in, set_t, pitch=None, dur=0.6, rgb=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.L, self.set_t, self.dur = x, y, n, L, set_t, dur
        self.pitch = pitch or L * 0.95
        self.rgb = rgb or INK

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.L, self.y - self.L, self.pitch * self.n + self.L * 2, self.L * 2)

    def cues(self):
        return [("clacks", self.set_t, 0.3, {"dur": self.dur})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        sp = _sole_path(self.L)
        for i in range(self.n):
            cx_ = self.x + i * self.pitch
            tc = self.set_t + self.dur * i / max(1, self.n - 1)
            u = ramp(t, tc, 0.15)
            for side in (-1, 1):
                c.save(); c.translate(cx_ + side * self.L * 0.21, self.y); c.rotate(side * 4)
                if side < 0:
                    c.scale(-1, 1)
                if u > 0:
                    k = 1.0 + 0.2 * (1 - ease_out_cubic(u))
                    c.scale(k, k)
                    c.drawPath(sp, paint(self.rgb, a * min(1.0, u * 2)))
                    c.drawPath(sp, paint(_mix(self.rgb, (255, 255, 255), 0.25), 0.6 * a * u, stroke=6))
                else:
                    c.drawPath(sp, paint(GHOST, 0.95 * a, stroke=6))
                c.restore()


class Chip(Item):
    """A small tag of pale leather (a label on its face) that is laid out pale from t_in and lit at lit_t (its face
    darkens to tan, the text to ink, a blue left edge). (x, y) = centre. Chip(x, y, w, h, t_in, lit_t, text, size=None)"""
    z = 28

    def __init__(self, x, y, w, h, t_in, lit_t, text, size=None, rot=0.0, t_out=None, z=None, sfx=True, off_t=None):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.text, self.rot = x, y, w, h, lit_t, text, rot
        self.size = size or h * 0.46
        self.off_t = off_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 2, self.w * 2, self.h * 4)

    def cues(self):
        return [("pop", self.lit_t, 0.4, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.3)
        if self.off_t is not None:
            v *= 1 - 0.85 * ramp(t, self.off_t, 0.5)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, self.w, self.h)
        c.drawRoundRect(R.makeOffset(12, 18), 22, 22, paint((0, 0, 0), 0.25 * a * (0.4 + 0.6 * v), blur=12))
        face = _mix((226, 210, 176), (196, 150, 104), v)
        c.drawRoundRect(R, 22, 22, paint(face, a))
        c.drawRoundRect(R, 22, 22, paint(_shade(face, 0.75), 0.8 * a, stroke=5))
        if v > 0:
            c.drawRoundRect(skia.Rect.MakeXYWH(-self.w / 2, -self.h / 2, 26, self.h), 12, 12, paint(BLUE, a * v))
        sz = min(self.size, kit.fit(res, self.text, self.w - 110, "cond", 0.06))
        draw_text(c, res, self.text, -self.w / 2 + 60, sz * 0.36, sz, "cond", _mix(DIMTXT, (40, 26, 16), v), a * _type_a(self, t),
                  0.06, "left")
        c.restore()


# ====================================================================== copied from L027 (via L026 / L025 / L024 / L023), recoloured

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


class Bracket(Item):
    """A bracket drawn on left -> right: a line from x0 to x1 at y with end ticks `tick` long (positive = ticks point
    down, negative = up). Bracket(x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=BLUE)"""
    z = 55

    def __init__(self, x0, x1, y, t_in, tick=60, dur=0.45, width=12, rgb=BLUE, t_out=None, z=None, sfx=True):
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


class Marker(Item):
    """A highlight over a phrase on paper (blue, multiply blend so the type stays dark): a bar w x h centred at
    (x, y), swept left -> right from t_in over dur. Marker(x, y, w, h, t_in, dur=0.5, rot=0.0)"""
    z = 13

    def __init__(self, x, y, w, h, t_in, dur=0.5, rot=0.0, rgb=BLUE, alpha=0.30, t_out=None, z=None, sfx=True):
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


class LitTxt(kit.Txt):
    """kit Txt drawn in `dim_rgb` from t_in (an unlit label: a card laid out on arrival, never half-empty) until
    lit_t, then lit to rgb over 0.3 s. LitTxt(text, x, y, size, t_in, lit_t, rgb=INK, dim_rgb=DIMTXT, **Txt_kwargs)"""

    def __init__(self, text, x, y, size, t_in, lit_t, rgb=INK, dim_rgb=DIMTXT, **k):
        super().__init__(text, x, y, size, t_in, rgb=rgb, **k)
        self.lit_t, self.lit_rgb, self.dim_rgb = lit_t, rgb, dim_rgb

    def draw(self, c, res, t):
        v = ramp(t, self.lit_t, 0.3)
        self.rgb = tuple(int(self.dim_rgb[i] + (self.lit_rgb[i] - self.dim_rgb[i]) * v) for i in range(3))
        super().draw(c, res, t)


class Ring(Item):
    """A plain circle (stroke) drawn on clockwise from 12 o'clock over dur: a mark round a figure.
    Ring(x, y, r, t_in, width=10, rgb=BLUE, dur=0.01, dash=None, ry=None)"""
    z = 20

    def __init__(self, x, y, r, t_in, width=10, rgb=BLUE, dur=0.01, dash=None, ry=None, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.wd, self.rgb, self.dur, self.dash = x, y, r, width, rgb, dur, dash
        self.ry = ry or r

    def bounds(self, res):
        R = max(self.r, self.ry) + self.wd + 100
        return skia.Rect.MakeLTRB(self.x - R, self.y - R, self.x + R, self.y + R)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t) * min(1.0, ramp(t, self.t_in, 0.15) * 1.5)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        R = skia.Rect.MakeLTRB(self.x - self.r, self.y - self.ry, self.x + self.r, self.y + self.ry)
        if u >= 0.999:
            c.drawOval(R, p)
        else:
            c.drawArc(R, -90, 360 * u, False, p)


class Loop(Item):
    """A loop round a group of things that is a ROUNDED RECTANGLE with its own corner radii (where an ellipse would
    cross nearby text): drawn on clockwise from the top-left over dur. dash=(on, off) makes it a stitched line.
    Loop(x0, y0, x1, y1, t_in, radii=(tl, tr, br, bl), width=16, rgb=BLUE, dur=0.5, dash=None)"""
    z = 20

    def __init__(self, x0, y0, x1, y1, t_in, radii=(100, 100, 100, 100), width=16, rgb=BLUE, dur=0.5, dash=None,
                 t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.r = (x0, y0, x1, y1)
        self.radii, self.wd, self.rgb, self.dur, self.dash = radii, width, rgb, dur, dash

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
        c.drawPath(partial_path(self.path(), u), p)


class Ping(Item):
    """A blue pulse from a point (something lights, a hit lands): two expanding rings. Ping(x, y, t_in, r=260, rings=2)"""
    z = 48

    def __init__(self, x, y, t_in, r=260, rings=2, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.rings = x, y, r, rings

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
                c.drawCircle(self.x, self.y, rr, paint(BLUE, 0.8 * (1 - u), stroke=max(6.0, self.r * 0.07)))


class Check(Item):
    """A drawn tick mark (Bebas Neue has no check glyph). Check(x, y, size, t_in, rgb=BLUE_DEEP, width=None, dur=0.25)"""
    z = 50

    def __init__(self, x, y, size, t_in, rgb=BLUE_DEEP, width=None, dur=0.25, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.size, self.rgb, self.wd, self.dur = x, y, size, rgb, width or size * 0.14, dur

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.size, self.y - self.size, self.size * 2, self.size * 2)

    def cues(self):
        return [("pencil", self.t_in, 0.3, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        s = self.size
        p = skia.Path(); p.moveTo(self.x - s * 0.42, self.y + s * 0.02); p.lineTo(self.x - s * 0.12, self.y + s * 0.32)
        p.lineTo(self.x + s * 0.45, self.y - s * 0.34)
        q = paint(self.rgb, a, stroke=self.wd); q.setStrokeCap(skia.Paint.kRound_Cap); q.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(partial_path(p, u), q)


# ====================================================================== stage 2 (chapters II-III)

def _leather(c, R, radius, base, hi, a=1.0, tex=0.35):
    """a piece of leather: a vertical light fall (hi -> base -> darker) with the hide's grain multiplied in"""
    g = skia.GradientShader.MakeLinear([skia.Point(0, R.top()), skia.Point(0, R.bottom())],
                                       [color(hi, a), color(base, a), color(_shade(base, 0.8), a)], [0.0, 0.45, 1.0])
    gp = skia.Paint(AntiAlias=True); gp.setShader(g)
    c.drawRoundRect(R, radius, radius, gp)
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, radius, radius), skia.ClipOp.kIntersect, True)
    p2 = skia.Paint(); p2.setAlphaf(tex * a); p2.setBlendMode(skia.BlendMode.kMultiply)
    _tile(c, hide_tex(), R, 1300.0, p2)
    c.restore()


def _die_face(c, R, a, empty=True):
    """a brass stamping die lying face up: a bevelled block, its type bed sunk in the middle (EMPTY: no letters set)"""
    c.drawRoundRect(R.makeOffset(22, 34), 26, 26, paint((0, 0, 0), 0.45 * a, blur=22))
    c.drawRoundRect(R, 26, 26, paint(BRASS, a))
    c.drawRoundRect(R.makeInset(18, 18), 18, 18, paint(BRASS_HI, 0.6 * a, stroke=10))
    bed = R.makeInset(R.height() * 0.2, R.height() * 0.2)
    c.drawRoundRect(bed, 10, 10, paint(BRASS_DK, a))
    c.drawRoundRect(bed.makeOffset(6, 8).makeInset(4, 4), 8, 8, paint(_shade(BRASS_DK, 0.7), 0.7 * a))
    if empty:
        dp = paint(BRASS_HI, 0.55 * a, stroke=6); dp.setPathEffect(skia.DashPathEffect.Make([22.0, 16.0], 0))
        c.drawRoundRect(bed.makeInset(18, 18), 6, 6, dp)
    for (sx, sy) in ((R.left() + 30, R.top() + 30), (R.right() - 30, R.top() + 30), (R.left() + 30, R.bottom() - 30),
                     (R.right() - 30, R.bottom() - 30)):
        c.drawCircle(sx, sy, 10, paint(BRASS_DK, 0.9 * a))


class BlockSheet(Item):
    """A square sheet of studs (cols x rows, laid out from (x, y) = its TOP-LEFT; one stud = the unit stated beside it)
    of which the first k studs (row by row from the top-left) are a BLOCK: lit blue at blue_t (a quick sweep), a cut
    line drawn round them at cut_t, the block LIFTED off the sheet at lift_t (it rises toward the lamp: a wider shadow,
    a small shift along lift_vec; pencil outlines show where it lay) and set back at drop_t.
    BlockSheet(x, y, cols, rows, pitch, t_in, k, blue_t, cut_t=None, lift_t=None, drop_t=None, lift_vec=(70, -70),
               base='dim').  cell(i) -> the centre of stud i on the sheet."""
    z = 30

    def __init__(self, x, y, cols, rows, pitch, t_in, k, blue_t, cut_t=None, lift_t=None, drop_t=None, lift_vec=(70, -70),
                 base="dim", t_out=None, z=None, sfx=True, block_style="blue"):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.rows, self.pitch, self.k = x, y, cols, rows, pitch, k
        self.block_style = block_style
        self.blue_t, self.cut_t, self.lift_t, self.drop_t, self.lift_vec, self.base = blue_t, cut_t, lift_t, drop_t, lift_vec, base
        self.n = cols * rows

    def cell(self, i):
        col, row = i % self.cols, i // self.cols
        return self.x + (col + 0.5) * self.pitch, self.y + (row + 0.5) * self.pitch

    def width(self):
        return self.cols * self.pitch

    def height(self):
        return self.rows * self.pitch

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - 300, self.width() + 600, self.height() + 600)

    def cues(self):
        if not self.sfx:
            return []
        out = [("clacks", self.blue_t, 0.35, {"dur": 0.35})]
        if self.lift_t is not None:
            out.append(("slide", self.lift_t, 0.3, {}))
        if self.drop_t is not None:
            out.append(("click", self.drop_t + 0.3, 0.4, {}))
        return out

    def lift(self, t):
        if self.lift_t is None:
            return 0.0
        u = ease_in_out(ramp(t, self.lift_t, 0.45))
        if self.drop_t is not None:
            u *= 1 - ease_in_out(ramp(t, self.drop_t, 0.35))
        return u

    def poly(self, dx=0.0, dy=0.0):
        p, C = self.pitch, self.cols
        x0, y0 = self.x + dx, self.y + dy
        rf, rem = divmod(self.k, C)
        path = skia.Path()
        if rf == 0:                                      # a block shorter than one row: just its own cells
            path.addRect(skia.Rect.MakeXYWH(x0, y0, rem * p, p))
            return path
        path.moveTo(x0, y0); path.lineTo(x0 + C * p, y0); path.lineTo(x0 + C * p, y0 + rf * p)
        if rem:
            path.lineTo(x0 + rem * p, y0 + rf * p); path.lineTo(x0 + rem * p, y0 + (rf + 1) * p); path.lineTo(x0, y0 + (rf + 1) * p)
        else:
            path.lineTo(x0, y0 + rf * p)
        path.close()
        return path

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        p = self.pitch
        detail = p * res.screen_scale > 6
        u = self.lift(t)
        dx, dy = self.lift_vec[0] * u, self.lift_vec[1] * u
        for i in range(self.k, self.n):
            draw_stud(c, *self.cell(i), p, self.base, a, 1.0, 1.0, detail)
        if u > 0.01:
            for i in range(self.k):
                draw_stud(c, *self.cell(i), p, "ghost", a * min(1.0, u * 3), 1.0, 1.0, detail)
            c.save(); c.translate(26 + 70 * u, 40 + 100 * u)
            c.drawPath(self.poly(dx, dy), paint((0, 0, 0), 0.42 * a * min(1.0, u * 2), blur=18 + 46 * u))
            c.restore()
        for i in range(self.k):
            tc = self.blue_t + 0.35 * i / max(1, self.k - 1)
            cx_, cy_ = self.cell(i)
            if t >= tc:
                kk = 1.0 + 0.25 * (1 - ease_out_cubic(ramp(t, tc, 0.14)))
                draw_stud(c, cx_ + dx, cy_ + dy, p, self.block_style, a, 1.0, kk, detail)
            else:
                draw_stud(c, cx_ + dx, cy_ + dy, p, self.base, a, 1.0, 1.0, detail)
        if self.cut_t is not None and t >= self.cut_t:
            v = ease_out_cubic(ramp(t, self.cut_t, 0.45))
            c.drawPath(partial_path(self.poly(dx, dy), v), paint(BLUE_DK, a, stroke=max(8.0, p * 0.10)))
            c.drawPath(partial_path(self.poly(dx, dy), v), paint(BLUE_HI, 0.7 * a, stroke=max(3.0, p * 0.03)))


class RoundKnife(Item):
    """A round (half-moon) knife cuts along a line: it comes down beside a at t_in - 0.3, sweeps from a to b over dur
    (blade first; a bright cut glint follows it) and lifts away within 0.6 s.  RoundKnife(a, b, t_in, dur=0.35, s=170)"""
    z = 82

    def __init__(self, a, b, t_in, dur=0.35, s=170, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.dur, self.s = a, b, dur, s

    def visible(self, t):
        return self.t_in - 0.35 <= t < self.t_in + self.dur + 0.9

    def bounds(self, res):
        (x0, y0), (x1, y1) = self.a, self.b
        R = self.s * 2.5
        return skia.Rect.MakeLTRB(min(x0, x1) - R, min(y0, y1) - R, max(x0, x1) + R, max(y0, y1) + R)

    def cues(self):
        return [("snip", self.t_in + self.dur * 0.4, 0.6, {})] if self.sfx else []

    def draw(self, c, res, t):
        (x0, y0), (x1, y1) = self.a, self.b
        L_ = math.hypot(x1 - x0, y1 - y0) or 1.0
        ux, uy = (x1 - x0) / L_, (y1 - y0) / L_
        come = ease_out_cubic(ramp(t, self.t_in - 0.3, 0.3))
        go = ramp(t, self.t_in + self.dur + 0.1, 0.5)
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        px, py = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        if t >= self.t_in:
            ga = 0.85 * (1 - ramp(t, self.t_in + self.dur, 0.6))
            if ga > 0:
                c.drawLine(x0, y0, px, py, paint((255, 248, 228), ga, stroke=8))
        al = come * (1 - go) * self.fade(t)
        if al <= 0:
            return
        lift = (1 - come) + go
        rot = math.degrees(math.atan2(uy, ux)) + 90
        kx, ky = px - ux * self.s * 0.2 - 60 * lift, py - uy * self.s * 0.2 - 90 * lift
        draw_knife(c, kx, ky, self.s * (1 + 0.12 * lift), rot, al)


class LeatherTag(Item):
    """A hang tag of leather (GUM by default: the colour of borrowed money) with a saddle stitch, a brass eyelet at its
    left end and lines of dark type; laid out pale from t_in and lit at lit_t (full colour, a blue flash round it).
    (x, y) = centre. LeatherTag(x, y, w, h, t_in, lit_t, lines=[(text, size)], base=GUM, hi=GUM_HI, ink=INK)"""
    z = 34

    def __init__(self, x, y, w, h, t_in, lit_t, lines=(), base=GUM, hi=GUM_HI, ink=INK, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lit_t, self.lines = x, y, w, h, lit_t, lines
        self.base, self.hi, self.ink = base, hi, ink

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 1.5, self.w * 2, self.h * 3)

    def cues(self):
        return [("pop", self.lit_t, 0.45, {})] if self.sfx else []


    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = ramp(t, self.lit_t, 0.35)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        r = min(self.w, self.h) * 0.16
        c.drawRoundRect(R.makeOffset(22, 34), r, r, paint((0, 0, 0), (0.2 + 0.25 * v) * a, blur=24))
        pale = _mix(MANILA, self.base, 0.35)
        _leather(c, R, r, _mix(pale, self.base, v), _mix(pale, self.hi, v), a, tex=0.15 + 0.25 * v)
        sp = paint(_mix(MANILA_DK, (250, 236, 210), v), 0.8 * a, stroke=7); sp.setPathEffect(skia.DashPathEffect.Make([30.0, 20.0], 0))
        c.drawRoundRect(R.makeInset(self.h * 0.09, self.h * 0.09), r * 0.6, r * 0.6, sp)
        c.drawRoundRect(R, r, r, paint(_shade(self.base, 0.6), 0.7 * a, stroke=6))
        draw_eyelet(c, R.left() + self.h * 0.24, self.y, self.h * 0.085, a)
        tot = sum(sz * 1.18 for (_, sz) in self.lines)
        y = self.y - tot / 2
        x0 = R.left() + self.h * 0.48
        for j, (s_, sz) in enumerate(self.lines):
            y += sz * (1.0 if j == 0 else 1.18)
            sz2 = min(sz, kit.fit(res, s_, R.right() - x0 - self.h * 0.2, "cond", 0.05))
            draw_text(c, res, s_, x0, y - sz * 0.08, sz2, "cond", _mix(DIMTXT, self.ink, v) if j == 0 else _mix(DIMTXT, _shade(self.ink, 1.6), v),
                      a * _type_a(self, t), 0.05, "left")
        fl = (1 - ramp(t, self.lit_t, 0.6)) * (t >= self.lit_t)
        if fl > 0:
            c.drawRoundRect(R.makeOutset(20 + 90 * (1 - fl), 20 + 90 * (1 - fl)), r, r, paint(BLUE, 0.55 * fl * a, stroke=14))


class InkStamp(Item):
    """A rubber stamp's impression in blue ink: a double-ruled box round a word (and a small second line), landing at
    t_in (it shrinks onto the card from 1.35x, a small shake), slightly rotated, the ink a little uneven.
    (x, y) = centre. InkStamp(x, y, text, size, t_in, rot=-6, sub='', sub_size=None, rgb=BLUE_DEEP)"""
    z = 62

    def __init__(self, x, y, text, size, t_in, rot=-6.0, sub="", sub_size=None, rgb=BLUE_DEEP, alpha=0.9, shake=True, seed=1,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.text, self.size, self.rot, self.sub = x, y, text, size, rot, sub
        self.sub_size = sub_size or size * 0.42
        self.rgb, self.alpha, self.shake, self.seed = rgb, alpha, shake, seed

    def visible(self, t):
        return t >= self.t_in - 0.01 and (self.t_out is None or t < self.t_out + 0.6)

    def bounds(self, res):
        R = self.size * (len(self.text) * 0.5 + 2)
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("stamp", self.t_in, 0.45, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.02, 3, 0.18)] if self.shake else []

    def texts_for_check(self, res):
        return []

    def draw(self, c, res, t):
        if t < self.t_in:
            return
        u = ramp(t, self.t_in, 0.14)
        al = self.alpha * self.fade(t) * min(1.0, u * 2.5)
        if al <= 0:
            return
        k = 1 + 0.35 * (1 - ease_out_cubic(u))
        sz, ss = self.size, self.sub_size
        tw = text_width(res, self.text, sz, "cond", 0.08)
        sw = text_width(res, self.sub, ss, "cond", 0.12) if self.sub else 0
        w = max(tw, sw) + sz * 0.8
        h = sz * 1.12 + (ss * 1.3 if self.sub else 0)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(k, k)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.saveLayerAlpha(R.makeOutset(40, 40), int(255 * al))
        c.drawRoundRect(R, sz * 0.10, sz * 0.10, paint(self.rgb, 1.0, stroke=sz * 0.075))
        c.drawRoundRect(R.makeInset(sz * 0.12, sz * 0.12), sz * 0.05, sz * 0.05, paint(self.rgb, 1.0, stroke=sz * 0.025))
        yb = -h / 2 + sz * 0.92 if self.sub else sz * 0.36
        draw_text(c, res, self.text, 0, yb, sz, "cond", self.rgb, 1.0, 0.08, "center")
        if self.sub:
            draw_text(c, res, self.sub, 0, h / 2 - ss * 0.55, ss, "cond", self.rgb, 1.0, 0.12, "center")
        hp = paint((0, 0, 0), 0.55); hp.setBlendMode(skia.BlendMode.kDstOut)
        for j in range(70):
            hx = -w / 2 + w * _hash(self.seed * 17.1 + j * 3.3)
            hy = -h / 2 + h * _hash(self.seed * 9.7 + j * 5.9)
            c.drawCircle(hx, hy, sz * (0.015 + 0.05 * _hash(self.seed + j * 1.31)), hp)
        c.restore(); c.restore()


class BrandTag(Item):
    """A brand tag of dark leather (a hang tag: a cream saddle stitch inset, a brass eyelet at its left end with a loop
    of blue thread). Blank, it carries a PENCIL LAYOUT on its face (a dashed box, corner ticks and the pencil word
    `pencil`): a gap left on purpose, waiting. die='bed': a brass die lies face up beside it at die_off (x, y offset of
    its centre), its type bed EMPTY. stamp_t: a brass die comes down onto the box (its shadow closes, a strike: a warm
    flash, a blue ring, a small shake), lifts away and leaves `text` in cream foil in plain SERIF type (never a logo's
    lettering). stamped=True: the foil is there from t_in. (x, y) = centre.
    BrandTag(x, y, w, h, t_in, stamp_t=None, text='', size=None, die=None, die_off=(0, 0), pencil='NAME', stamped=False)"""
    z = 34

    def __init__(self, x, y, w, h, t_in, stamp_t=None, text="", size=None, die=None, die_off=(0.0, 0.0), pencil="NAME",
                 stamped=False, track=0.30, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.stamp_t, self.text = x, y, w, h, stamp_t, text
        self.size = size or h * 0.34
        self.die, self.die_off, self.pencil, self.stamped, self.track = die, die_off, pencil, stamped, track

    def box(self):
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        return skia.Rect.MakeLTRB(R.left() + self.h * 0.50, self.y - self.h * 0.27, R.right() - self.h * 0.22, self.y + self.h * 0.27)

    def bounds(self, res):
        dx, dy = self.die_off
        return skia.Rect.MakeXYWH(self.x - self.w - abs(dx), self.y - self.h * 1.6 - abs(dy), 2 * self.w + 2 * abs(dx),
                                  3.2 * self.h + 2 * abs(dy))

    def cues(self):
        return [("stamp", self.stamp_t, 0.55, {})] if (self.sfx and self.stamp_t is not None) else []

    def shakes(self):
        return [(self.stamp_t + 0.02, 4, 0.2)] if self.stamp_t is not None else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        r = self.h * 0.16
        B = self.box()
        # the loop of blue thread through the eyelet (under the tag)
        ex, ey = R.left() + self.h * 0.22, self.y
        lp = skia.Path(); lp.moveTo(ex, ey - 12)
        lp.cubicTo(ex - self.h * 0.32, ey - self.h * 0.42, ex - self.h * 0.62, ey - self.h * 0.1, ex - self.h * 0.50, ey + self.h * 0.22)
        lp.cubicTo(ex - self.h * 0.40, ey + self.h * 0.42, ex - self.h * 0.14, ey + self.h * 0.28, ex, ey + 12)
        c.drawPath(lp, paint((0, 0, 0), 0.3 * a, stroke=14, blur=6))
        c.drawPath(lp, paint(BLUE, a, stroke=12))
        c.drawRoundRect(R.makeOffset(28, 44), r, r, paint((0, 0, 0), 0.5 * a, blur=30))
        _leather(c, R, r, CHESTNUT, CHESTNUT_HI, a)
        sp = paint(FOIL_MUTE, 0.75 * a, stroke=8); sp.setPathEffect(skia.DashPathEffect.Make([34.0, 22.0], 0))
        c.drawRoundRect(R.makeInset(self.h * 0.09, self.h * 0.09), r * 0.6, r * 0.6, sp)
        c.drawRoundRect(R.makeInset(4, 4), r, r, paint((40, 20, 10), 0.6 * a, stroke=10))
        draw_eyelet(c, ex, ey, self.h * 0.07, a)
        st = 1.0 if self.stamped else (0.0 if self.stamp_t is None else ramp(t, self.stamp_t + 0.06, 0.12))
        pa = a * (1 - st)
        if pa > 0:                                   # the pencil layout: a gap left on purpose
            chalk = (226, 206, 172)
            dp = paint(chalk, 0.9 * pa, stroke=8); dp.setPathEffect(skia.DashPathEffect.Make([30.0, 20.0], 0))
            c.drawRect(B, dp)
            q = self.h * 0.07
            tp = paint(chalk, 0.95 * pa, stroke=8)
            for (cx_, cy_, sx, sy) in ((B.left(), B.top(), -1, -1), (B.right(), B.top(), 1, -1), (B.left(), B.bottom(), -1, 1),
                                       (B.right(), B.bottom(), 1, 1)):
                c.drawLine(cx_ + sx * 10, cy_, cx_ + sx * (10 + q), cy_, tp)
                c.drawLine(cx_, cy_ + sy * 10, cx_, cy_ + sy * (10 + q), tp)
            if self.pencil:
                draw_text(c, res, self.pencil, B.left() + 30, B.top() + self.h * 0.17, self.h * 0.135, "cond", chalk, 0.95 * pa, 0.25, "left")
        if self.die == "bed" and (self.stamp_t is None or t < self.stamp_t - 0.3):
            dx, dy = self.die_off
            DW, DH = B.width() * 0.86, B.height() * 1.02
            _die_face(c, skia.Rect.MakeXYWH(self.x + dx - DW / 2, self.y + dy - DH / 2, DW, DH), a)
        if st > 0:
            fx, fy = B.centerX(), B.centerY() + self.size * 0.36
            sz = min(self.size, kit.fit(res, self.text, B.width() * 0.9, "serif", self.track))
            draw_text(c, res, self.text, fx + 6, fy + 7, sz, "serif", (20, 10, 4), 0.55 * a * st, self.track, "center")
            draw_text(c, res, self.text, fx, fy, sz, "serif", FOIL, a * st, self.track, "center")
        if self.stamp_t is not None and not self.stamped:
            d = t - self.stamp_t
            if -0.3 < d < 0.4:                       # the die (seen from above: its back) closes onto the box and lifts away
                lift = clamp(-d / 0.3) if d < 0 else clamp(d / 0.4)
                aa = a * (1 - lift) * (0.95 if d < 0 else 0.85)
                W_, H_ = B.width() * (1.02 + 0.12 * lift), B.height() * (1.1 + 0.12 * lift)
                off = 40 + 260 * lift
                c.drawRoundRect(skia.Rect.MakeXYWH(B.centerX() - W_ / 2 + off, B.centerY() - H_ / 2 + off * 1.4, W_, H_), 30, 30,
                                paint((0, 0, 0), 0.5 * aa, blur=30 + 80 * lift))
                if d < 0.12:
                    DR = skia.Rect.MakeXYWH(B.centerX() - W_ / 2, B.centerY() - H_ / 2 - 140 * lift, W_, H_)
                    c.drawRoundRect(DR, 30, 30, paint(BRASS, aa))
                    c.drawRoundRect(DR.makeInset(26, 26), 20, 20, paint(BRASS_HI, 0.5 * aa, stroke=12))
                    c.drawCircle(DR.centerX(), DR.centerY(), DR.height() * 0.18, paint(BRASS_DK, 0.8 * aa))
            fl = (1 - ramp(t, self.stamp_t, 0.55)) ** 2 if d >= 0 else 0.0
            if fl > 0:
                p_ = paint((255, 236, 200), 0.35 * fl * a); p_.setBlendMode(skia.BlendMode.kScreen)
                c.drawRoundRect(R, r, r, p_)
                s_ = 1 + 0.25 * (1 - fl)
                c.drawRoundRect(skia.Rect.MakeXYWH(self.x - self.w * s_ / 2, self.y - self.h * s_ / 2, self.w * s_, self.h * s_), r, r,
                                paint(BLUE, 0.65 * fl * a, stroke=18))


def _boot_paths(L):
    """a generic low football boot in profile, toe to the right, sole on y = 0: (upper outline, pattern seams,
    stitch lines, eyelet points, sole plate rect, stud x positions)"""
    up = skia.Path()
    up.moveTo(-0.47 * L, 0)
    up.cubicTo(-0.52 * L, -0.12 * L, -0.53 * L, -0.30 * L, -0.45 * L, -0.37 * L)
    up.lineTo(-0.37 * L, -0.39 * L)
    up.cubicTo(-0.29 * L, -0.33 * L, -0.19 * L, -0.32 * L, -0.11 * L, -0.35 * L)
    up.cubicTo(0.02 * L, -0.31 * L, 0.20 * L, -0.20 * L, 0.35 * L, -0.14 * L)
    up.cubicTo(0.46 * L, -0.10 * L, 0.51 * L, -0.05 * L, 0.48 * L, 0)
    up.close()
    seams = skia.Path()
    seams.moveTo(-0.11 * L, -0.35 * L); seams.cubicTo(-0.06 * L, -0.22 * L, -0.02 * L, -0.10 * L, 0.04 * L, 0)  # vamp | quarter
    seams.moveTo(-0.40 * L, -0.38 * L); seams.cubicTo(-0.34 * L, -0.25 * L, -0.33 * L, -0.12 * L, -0.30 * L, 0)  # heel counter
    seams.moveTo(0.30 * L, -0.15 * L); seams.cubicTo(0.33 * L, -0.08 * L, 0.36 * L, -0.03 * L, 0.38 * L, 0)    # toe cap
    stitch = skia.Path()
    stitch.moveTo(-0.08 * L, -0.33 * L); stitch.cubicTo(-0.03 * L, -0.21 * L, 0.01 * L, -0.10 * L, 0.07 * L, -0.01 * L)
    stitch.moveTo(-0.36 * L, -0.35 * L); stitch.cubicTo(-0.29 * L, -0.30 * L, -0.19 * L, -0.29 * L, -0.12 * L, -0.31 * L)
    stitch.moveTo(-0.45 * L, -0.04 * L); stitch.lineTo(0.44 * L, -0.04 * L)
    eyes = [(-0.04 * L + k * 0.055 * L, -0.315 * L + k * 0.032 * L) for k in range(5)]
    plate = skia.Rect.MakeLTRB(-0.48 * L, 0, 0.48 * L, 0.055 * L)
    studs = [-0.40, -0.27, -0.08, 0.10, 0.25, 0.39]
    return up, seams, stitch, eyes, plate, studs


class BootPattern(Item):
    """A football (soccer) boot drawn as a PATTERN: generic (a low boot in profile, toe to the right, its upper cut as
    pattern pieces with V notches, a stitch line, five eyelets, a sole plate with six round studs; no stripes, no logo,
    no real boot's look). Laid out in pencil from t_in, traced in ink at ink_t (the outline draws on), the studs
    pressed in black rubber at stud_t (not drawn before, unless stud_ghost=True: pencil outlines). (x, y) = the middle
    of the sole line; L = its length. BootPattern(x, y, L, t_in, ink_t, stud_t=None, stud_ghost=False)"""
    z = 30

    def __init__(self, x, y, L, t_in, ink_t, stud_t=None, stud_ghost=False, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.L, self.ink_t, self.stud_t, self.stud_ghost = x, y, L, ink_t, stud_t, stud_ghost
        self.paths = _boot_paths(L)

    def bounds(self, res):
        L = self.L
        return skia.Rect.MakeLTRB(self.x - 0.6 * L, self.y - 0.5 * L, self.x + 0.6 * L, self.y + 0.2 * L)

    def cues(self):
        out = [("pencil", self.ink_t, 0.4, {})] if self.sfx else []
        if self.sfx and self.stud_t is not None:
            out.append(("clacks", self.stud_t, 0.3, {"dur": 0.3}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        L = self.L
        up, seams, stitch, eyes, plate, studs = self.paths
        w = max(6.0, L * 0.007)
        u = ease_in_out(ramp(t, self.ink_t, 0.8))
        c.save(); c.translate(self.x, self.y)
        pen = paint(_shade(GHOST, 0.86), 0.95 * a, stroke=w)
        if u > 0:
            c.drawPath(up, paint((250, 244, 228), 0.55 * a * u))
        for pth in (up, seams):
            c.drawPath(pth, pen)
        sp = paint(_shade(GHOST, 0.86), 0.9 * a, stroke=w * 0.7); sp.setPathEffect(skia.DashPathEffect.Make([w * 3, w * 2.2], 0))
        c.drawPath(stitch, sp)
        c.drawRect(plate, pen)
        if u > 0:
            ip = paint(INK, a, stroke=w * 1.25)
            c.drawPath(partial_path(up, u), ip)
            c.drawPath(partial_path(seams, u), paint(INK, a, stroke=w))
            isp = paint(INK, 0.85 * a * u, stroke=w * 0.75); isp.setPathEffect(skia.DashPathEffect.Make([w * 3, w * 2.2], 0))
            c.drawPath(stitch, isp)
            for (ex, ey) in eyes:
                c.drawCircle(ex, ey, L * 0.009, paint(INK, a * u, stroke=w * 0.7))
            # V notches on the pattern edges
            for (nx_, ny_, ang) in ((-0.30 * L, -0.33 * L, 0), (0.18 * L, -0.21 * L, 20), (-0.50 * L, -0.20 * L, -90)):
                c.save(); c.translate(nx_, ny_); c.rotate(ang)
                v = skia.Path(); v.moveTo(-L * 0.012, -2); v.lineTo(0, L * 0.022); v.lineTo(L * 0.012, -2); v.close()
                c.drawPath(v, paint(INK, a * u)); c.restore()
        sv = 0.0 if self.stud_t is None else ramp(t, self.stud_t, 0.4)
        c.drawRect(plate, paint(RUBBER, a * sv))
        for j, sx in enumerate(studs):
            tc = (self.stud_t or 0) + 0.3 * j / (len(studs) - 1)
            r_ = skia.Rect.MakeLTRB((sx - 0.026) * L, 0.055 * L, (sx + 0.026) * L, 0.095 * L)
            if self.stud_t is not None and t >= tc:
                kk = 1 + 0.3 * (1 - ease_out_cubic(ramp(t, tc, 0.14)))
                c.save(); c.translate(r_.centerX(), r_.top()); c.scale(kk, kk); c.translate(-r_.centerX(), -r_.top())
                c.drawRoundRect(r_, L * 0.008, L * 0.008, paint(RUBBER, a))
                c.drawLine(r_.left(), r_.top() + 4, r_.right(), r_.top() + 4, paint(RUBBER_HI, 0.8 * a, stroke=5))
                c.restore()
            elif self.stud_ghost:
                c.drawRoundRect(r_, L * 0.008, L * 0.008, paint(_shade(GHOST, 0.86), 0.9 * a, stroke=w * 0.7))
        c.restore()


class ShoeOutline(Item):
    """A generic shoe in profile (draw_shoe: one outline, a sole line, lace marks; no stripes, no logo): pencil from
    t_in, inked at lit_t; waffle=True adds a row of small square studs under the sole in black rubber (the waffle
    tread, generic). (x, y) = the middle of its sole. ShoeOutline(x, y, L, t_in, lit_t=None, waffle=False, flip=False)"""
    z = 30

    def __init__(self, x, y, L, t_in, lit_t=None, waffle=False, flip=False, fill=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.L, self.lit_t, self.waffle, self.flip, self.fill = x, y, L, lit_t, waffle, flip, fill

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.L * 0.6, self.y - self.L * 0.45, self.L * 1.2, self.L * 0.6)

    def cues(self):
        return [("pencil", self.lit_t, 0.35, {})] if (self.sfx and self.lit_t is not None) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        v = 0.0 if self.lit_t is None else ramp(t, self.lit_t, 0.35)
        w = max(8.0, self.L * 0.012)
        draw_shoe(c, self.x, self.y, self.L, a, _mix(_shade(GHOST, 0.86), INK, v), self.fill, w, self.flip)
        if self.waffle:
            L = self.L
            s = L * 0.042
            n = 15
            for k in range(n):
                sx = self.x - 0.46 * L + (0.90 * L) * (k + 0.5) / n
                r_ = skia.Rect.MakeXYWH(sx - s / 2, self.y + 4, s, s * 0.8)
                if v > 0:
                    c.drawRect(r_, paint(RUBBER, a * v))
                    c.drawLine(r_.left(), r_.top() + 3, r_.right(), r_.top() + 3, paint(RUBBER_HI, 0.8 * a * v, stroke=4))
                else:
                    c.drawRect(r_, paint(_shade(GHOST, 0.86), 0.9 * a, stroke=5))


class SwingTag(Item):
    """A small swing tag (a card with clipped top corners, a punched, reinforced hole) pinned by a brass tack at (ax, ay):
    it swings in at t_in (a damped swing about the tack; again at jolt_t) with lines of type on it; an amount or a word
    written by hand in blue lands whole at hand_t (no letter-by-letter reveal: a figure never shows half-written).
    SwingTag(ax, ay, w, h, t_in, lines=[(text, size, rgb)], hand='', hand_t=None, hand_size=None, drop=60, rot0=6,
    amp=14, paper=PAPER, jolt_t=None, hand_font='hand' ('cond' for a printed figure))"""
    z = 40

    def __init__(self, ax, ay, w, h, t_in, lines=(), hand="", hand_t=None, hand_size=None, drop=60, rot0=6.0, amp=14.0,
                 paper=PAPER, hand_rgb=BLUE_DEEP, hand_y=None, jolt_t=None, hand_font="hand", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.ax, self.ay, self.w, self.h, self.lines, self.hand, self.hand_t = ax, ay, w, h, lines, hand, hand_t
        self.jolt_t, self.hand_font = jolt_t, hand_font
        self.hand_size = hand_size or h * 0.22
        self.drop, self.rot0, self.amp, self.paper, self.hand_rgb = drop, rot0, amp, paper, hand_rgb
        self.hand_y = hand_y

    def bounds(self, res):
        R = self.drop + self.h + 200
        return skia.Rect.MakeXYWH(self.ax - R, self.ay - 200, 2 * R, R + 200)

    def cues(self):
        out = [("pop", self.t_in, 0.4, {})] if self.sfx else []
        if self.sfx and self.hand_t is not None:
            out.append(("pencil", self.hand_t, 0.4, {}))
        return out

    def angle(self, t):
        t0 = self.jolt_t if (self.jolt_t is not None and t >= self.jolt_t) else self.t_in
        tau = max(0.0, t - t0)
        return self.rot0 + self.amp * math.exp(-2.4 * tau) * math.cos(6.5 * tau)

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.3)
        a = self.fade(t) * min(1.0, u * 3)
        if a <= 0:
            return
        w, h, cl = self.w, self.h, self.w * 0.18
        c.save(); c.translate(self.ax, self.ay); c.rotate(self.angle(t))
        top = self.drop - cl * 0.6
        p = skia.Path()
        p.moveTo(-w / 2 + cl, top); p.lineTo(w / 2 - cl, top); p.lineTo(w / 2, top + cl); p.lineTo(w / 2, top + h)
        p.lineTo(-w / 2, top + h); p.lineTo(-w / 2, top + cl); p.close()
        _shadow(c, p, 18, 30, 0.4 * a, 16)
        c.drawPath(p, paint(self.paper, a))
        c.drawPath(p, paint(_shade(self.paper, 0.75), 0.8 * a, stroke=5))
        hy = top + cl * 0.75
        c.drawCircle(0, hy, w * 0.07, paint(_shade(self.paper, 0.86), a))
        c.drawCircle(0, hy, w * 0.035, paint((70, 50, 34), a))
        c.drawLine(0, 0, 0, hy, paint((120, 92, 64), a, stroke=7))
        y = hy + w * 0.12
        for (s_, sz, rgb) in self.lines:
            y += sz * 1.12
            sz2 = min(sz, kit.fit(res, s_, w * 0.84, "cond", 0.06))
            draw_text(c, res, s_, 0, y, sz2, "cond", rgb, a * _type_a(self, t), 0.06, "center")
        if self.hand and self.hand_t is not None:
            v = ramp(t, self.hand_t, 0.12)
            if v > 0:
                hy2 = self.hand_y if self.hand_y is not None else top + h * 0.80
                sz = min(self.hand_size, kit.fit(res, self.hand, w * 0.86, self.hand_font, 0.03))
                k = 1 + 0.15 * (1 - ease_out_cubic(ramp(t, self.hand_t, 0.35)))
                c.save(); c.translate(0, hy2 - sz * 0.3); c.scale(k, k); c.translate(0, -(hy2 - sz * 0.3))
                draw_text(c, res, self.hand, 0, hy2, sz, self.hand_font, self.hand_rgb, a * v * _type_a(self, t), 0.03, "center")
                c.restore()
        c.restore()
        c.drawCircle(self.ax + 6, self.ay + 10, 26, paint((0, 0, 0), 0.45 * a, blur=6))
        c.drawCircle(self.ax, self.ay, 26, paint(BRASS, a))
        c.drawCircle(self.ax - 8, self.ay - 8, 9, paint(BRASS_HI, 0.9 * a))


class SoleSlot(Item):
    """An empty place for a shoe: a sole (top view, toe up) outlined in dashed pencil from t_in; at grid_t a faint
    pencil grid of square studs draws in inside it, heel to toe (a tease of what comes next). (x, y) = centre.
    SoleSlot(x, y, L, t_in, grid_t=None, cell=None)"""
    z = 28

    def __init__(self, x, y, L, t_in, grid_t=None, cell=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.L, self.grid_t = x, y, L, grid_t
        self.cell = cell or L * 0.075

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.L * 0.4, self.y - self.L * 0.6, self.L * 0.8, self.L * 1.2)

    def cues(self):
        return [("pencil", self.grid_t, 0.35, {})] if (self.sfx and self.grid_t is not None) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        sp = _sole_path(self.L)
        c.save(); c.translate(self.x, self.y)
        if self.grid_t is not None and t >= self.grid_t:
            v = ramp(t, self.grid_t, 0.7)
            c.save(); c.clipPath(sp, skia.ClipOp.kIntersect, True)
            s = self.cell
            n = int(self.L / s) + 2
            gp = paint(_shade(GHOST, 0.84), 0.95 * a, stroke=max(3.0, s * 0.06))
            for j in range(n):
                yy = self.L * 0.5 - (j + 0.5) * s
                if (self.L * 0.5 - yy) / self.L > v:
                    continue
                for i in range(-n // 2, n // 2 + 1):
                    xx = i * s
                    q = s * 0.32
                    c.drawRect(skia.Rect.MakeLTRB(xx - q, yy - q, xx + q, yy + q), gp)
            c.restore()
        dp = paint(_shade(GHOST, 0.80), 0.95 * a, stroke=max(6.0, self.L * 0.012))
        dp.setPathEffect(skia.DashPathEffect.Make([self.L * 0.04, self.L * 0.028], 0))
        c.drawPath(sp, dp)
        c.restore()


class SoleSketches(Item):
    """Sole outlines sketched one after another (top view, toe up), each inked at its time with a different tread:
    plain ribs, chevrons, a grid of square studs. A picture of a coach trying new soles, not a record of real ones.
    (x, y) = the first sole's centre. SoleSketches(x, y, L, pitch, t_in, times)"""
    z = 30

    def __init__(self, x, y, L, pitch, t_in, times, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.L, self.pitch, self.times = x, y, L, pitch, list(times)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.L, self.y - self.L, self.pitch * len(self.times) + 2 * self.L, 2 * self.L)

    def cues(self):
        return [("pencil", t_, 0.3, {}) for t_ in self.times] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        L = self.L
        sp = _sole_path(L)
        w = max(6.0, L * 0.018)
        for k, tk in enumerate(self.times):
            v = ramp(t, tk, 0.5)
            c.save(); c.translate(self.x + k * self.pitch, self.y); c.rotate(-6 + 6 * k)
            c.drawPath(sp, paint(_shade(GHOST, 0.86), 0.95 * a, stroke=w))
            if v > 0:
                c.drawPath(sp, paint((250, 244, 228), 0.6 * a * v))
                c.drawPath(partial_path(sp, ease_out_cubic(v)), paint(INK, a, stroke=w * 1.2))
                c.save(); c.clipPath(sp, skia.ClipOp.kIntersect, True)
                ip = paint(INK, 0.85 * a * v, stroke=w * 0.8)
                if k == 0:
                    for j in range(9):
                        yy = -L * 0.42 + j * L * 0.105
                        c.drawLine(-L * 0.3, yy, L * 0.3, yy, ip)
                elif k == 1:
                    for j in range(8):
                        yy = -L * 0.40 + j * L * 0.11
                        pth = skia.Path(); pth.moveTo(-L * 0.3, yy + L * 0.05); pth.lineTo(0, yy); pth.lineTo(L * 0.3, yy + L * 0.05)
                        c.drawPath(pth, ip)
                else:
                    s = L * 0.085
                    for j in range(-6, 7):
                        for i in range(-3, 4):
                            q = s * 0.33
                            c.drawRect(skia.Rect.MakeXYWH(i * s - q, j * s - q, 2 * q, 2 * q), paint(RUBBER, a * v))
                c.restore()
            c.restore()


class Prop(Item):
    """One of the bench's tools laid on a card (top view, generic): kind 'last' | 'awl' | 'knife' | 'hammer' | 'punch' |
    'iron' | 'spool'. Prop(kind, x, y, size, rot, t_in)"""
    z = 22

    def __init__(self, kind, x, y, size, rot, t_in, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.kind, self.x, self.y, self.size, self.rot = kind, x, y, size, rot

    def bounds(self, res):
        R = self.size * 1.2
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        k, x, y, s, r = self.kind, self.x, self.y, self.size, self.rot
        if k == "last":
            draw_last(c, x, y, s, r, a)
        elif k == "awl":
            draw_awl(c, x, y, s, r, a)
        elif k == "knife":
            draw_knife(c, x, y, s, r, a)
        elif k == "hammer":
            draw_hammer(c, x, y, s, r, a)
        elif k == "punch":
            draw_punch(c, x, y, s, r, a)
        elif k == "iron":
            draw_iron(c, x, y, s, r, a)
        elif k == "spool":
            draw_spool(c, x, y, s, a)


class WaffleIron(Item):
    """A family waffle iron seen from straight above (generic: two square chrome plates on a hinge, each with a grid of
    square pockets, a wooden handle on each outer side, a cord). Open from t_in. pour_t: liquid urethane (dark, glossy)
    is poured into the left plate and spreads over its pockets. shut_t: the right plate swings over onto the left (it
    folds toward the hinge, its back comes down over the left plate; a thud, a shake); glued shut: urethane squeezes out
    at the seam. cured=True: the left plate holds the cured studded sheet from t_in; peel_t: from then on it is gone
    (PeelSheet takes it). (x, y) = the hinge's middle; s = one plate's side.
    WaffleIron(x, y, s, t_in, pour_t=None, shut_t=None, cured=False, peel_t=None, n=6).  grid() -> (x0, y0, pitch, n)"""
    z = 26

    def __init__(self, x, y, s, t_in, pour_t=None, shut_t=None, cured=False, peel_t=None, n=6, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.pour_t, self.shut_t, self.cured, self.peel_t, self.n = x, y, s, pour_t, shut_t, cured, peel_t, n
        self.g = s * 0.04

    def plate(self, side):
        s, g = self.s, self.g
        x0 = self.x - g - s if side < 0 else self.x + g
        return skia.Rect.MakeXYWH(x0, self.y - s / 2, s, s)

    def grid(self, side=-1):
        P = self.plate(side)
        ins = self.s * 0.08
        pitch = (self.s - 2 * ins) / self.n
        return P.left() + ins, P.top() + ins, pitch, self.n

    def bounds(self, res):
        s = self.s
        return skia.Rect.MakeXYWH(self.x - s * 1.6, self.y - s, s * 3.2, s * 2.2)

    def cues(self):
        out = []
        if self.sfx and self.pour_t is not None:
            out.append(("slide", self.pour_t, 0.35, {}))
        if self.sfx and self.shut_t is not None:
            out.append(("impact", self.shut_t + 0.32, 0.6, {}))
        return out

    def shakes(self):
        return [(self.shut_t + 0.34, 5, 0.22)] if self.shut_t is not None else []

    def _body(self, c, P, a, back=False):
        r = self.s * 0.1
        c.drawRoundRect(P.makeOffset(24, 38), r, r, paint((0, 0, 0), 0.5 * a, blur=26))
        g = skia.GradientShader.MakeLinear([skia.Point(P.left(), P.top()), skia.Point(P.right(), P.bottom())],
                                           [color((226, 230, 234), a), color(STEEL, a), color((132, 136, 142), a)], [0.0, 0.5, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRoundRect(P, r, r, gp)
        c.drawRoundRect(P, r, r, paint(STEEL_DK, 0.9 * a, stroke=8))
        if back:                                     # the lid's back: a domed cover, a dial
            c.drawRoundRect(P.makeInset(self.s * 0.1, self.s * 0.1), r * 0.7, r * 0.7, paint((255, 255, 255), 0.18 * a, stroke=10))
            c.drawCircle(P.centerX(), P.centerY(), self.s * 0.11, paint((40, 36, 34), a))
            c.drawCircle(P.centerX(), P.centerY(), self.s * 0.11, paint(STEEL_DK, a, stroke=6))
            c.drawLine(P.centerX(), P.centerY(), P.centerX() + self.s * 0.06, P.centerY() - self.s * 0.07, paint((230, 230, 230), a, stroke=8))

    def _pockets(self, c, side, a):
        x0, y0, p, n = self.grid(side)
        c.drawRect(skia.Rect.MakeXYWH(x0, y0, p * n, p * n), paint((150, 154, 160), a))
        for i in range(n):
            for j in range(n):
                R = skia.Rect.MakeXYWH(x0 + i * p + p * 0.12, y0 + j * p + p * 0.12, p * 0.76, p * 0.76)
                c.drawRect(R, paint((96, 100, 106), a))
                c.drawLine(R.left(), R.bottom(), R.right(), R.bottom(), paint((210, 214, 218), 0.7 * a, stroke=p * 0.05))
                c.drawLine(R.right(), R.top(), R.right(), R.bottom(), paint((200, 204, 208), 0.5 * a, stroke=p * 0.04))

    def _sheet(self, c, a, frac=1.0, cx=None, cy=None):
        """the urethane in the left plate: a dark glossy spread (frac of the way out from the pour point); fully spread
        it shows the studs forming in the pockets"""
        x0, y0, p, n = self.grid(-1)
        R = skia.Rect.MakeXYWH(x0, y0, p * n, p * n)
        c.save(); c.clipRect(R)
        cx = R.centerX() if cx is None else cx
        cy = R.centerY() if cy is None else cy
        rad = frac * p * n * 0.75
        c.drawCircle(cx, cy, rad, paint((40, 38, 38), a))
        c.drawCircle(cx - rad * 0.25, cy - rad * 0.3, rad * 0.35, paint((255, 255, 255), 0.10 * a, blur=p * 0.6))
        if frac >= 0.999:
            for i in range(n):
                for j in range(n):
                    q = p * 0.33
                    sx, sy = x0 + (i + 0.5) * p, y0 + (j + 0.5) * p
                    c.drawRect(skia.Rect.MakeLTRB(sx - q, sy - q, sx + q, sy + q), paint(RUBBER, a))
                    c.drawLine(sx - q, sy - q, sx + q, sy - q, paint(RUBBER_HI, 0.8 * a, stroke=p * 0.05))
        c.restore()

    def _handle(self, c, side, a, P=None):
        P = P or self.plate(side)
        s = self.s
        hl, hw = s * 0.30, s * 0.15
        x0 = P.left() - hl if side < 0 else P.right()
        H = skia.Rect.MakeXYWH(x0, P.centerY() - hw / 2, hl, hw)
        c.drawRoundRect(H.makeOffset(18, 28), hw / 2, hw / 2, paint((0, 0, 0), 0.4 * a, blur=16))
        c.drawRoundRect(H, hw / 2, hw / 2, paint(BEECH, a))
        c.drawRoundRect(H, hw / 2, hw / 2, paint(BEECH_DK, 0.8 * a, stroke=6))
        c.drawLine(H.left() + 20, H.top() + hw * 0.3, H.right() - 20, H.top() + hw * 0.3, paint((255, 255, 255), 0.25 * a, stroke=6))

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        s, g = self.s, self.g
        L, Rr = self.plate(-1), self.plate(1)
        # the cord from the hinge's bottom
        cp = skia.Path(); cp.moveTo(self.x, self.y + s / 2)
        cp.cubicTo(self.x + s * 0.08, self.y + s * 0.62, self.x - s * 0.30, self.y + s * 0.60, self.x - s * 0.22, self.y + s * 0.76)
        c.drawPath(cp, paint((0, 0, 0), 0.3 * a, stroke=26, blur=8))
        c.drawPath(cp, paint((30, 28, 28), a, stroke=22))
        self._handle(c, -1, a)
        self._body(c, L, a)
        self._pockets(c, -1, a)
        # what is in the left plate
        if self.cured and (self.peel_t is None or t < self.peel_t):
            self._sheet(c, a, 1.0)
        elif self.pour_t is not None and t >= self.pour_t:
            v = ease_out_cubic(ramp(t, self.pour_t, 1.3))
            self._sheet(c, a, v)
            if t < self.pour_t + 1.0:                # the stream from above: a glossy blob growing at the pour point
                k = 1 - ramp(t, self.pour_t + 0.6, 0.4)
                c.drawCircle(L.centerX(), L.centerY(), s * 0.06 * k, paint((70, 68, 68), a * k))
        # the hinge
        for hy in (self.y - s * 0.32, self.y + s * 0.32):
            c.drawRoundRect(skia.Rect.MakeXYWH(self.x - g * 1.6, hy - s * 0.07, g * 3.2, s * 0.14), 10, 10, paint(STEEL_DK, a))
        u = 0.0 if self.shut_t is None else ramp(t, self.shut_t, 0.34)
        if u <= 0:
            self._handle(c, 1, a)
            self._body(c, Rr, a)
            self._pockets(c, 1, a)
            return
        if u < 0.5:                                  # the right plate folds up toward the hinge (seen from above: it narrows)
            k = 1 - ease_in_out(u / 0.5)
            c.save(); c.translate(self.x, 0); c.scale(max(0.02, k), 1); c.translate(-self.x, 0)
            self._handle(c, 1, a)
            self._body(c, Rr, a)
            self._pockets(c, 1, a * k)
            c.restore()
            return
        k = ease_out_cubic((u - 0.5) / 0.5)          # its back comes down over the left plate
        c.save(); c.translate(self.x, 0); c.scale(-max(0.02, k), 1); c.translate(-self.x, 0)
        self._handle(c, 1, a)
        self._body(c, Rr, a, back=True)
        c.restore()
        if u >= 1:                                   # glued shut: urethane squeezed out at the seam
            v = ease_out_cubic(ramp(t, self.shut_t + 0.34, 0.6))
            for j, (side, f, ln) in enumerate(((0, 0.30, 0.22), (0, 0.72, 0.14), (1, 0.45, 0.26), (2, 0.35, 0.18),
                                                (2, 0.78, 0.12), (1, 0.84, 0.10))):
                if side == 0:                        # top edge
                    bx, by, ang = L.left() + s * f, L.top() + 4, 0
                elif side == 1:                      # bottom edge
                    bx, by, ang = L.left() + s * f, L.bottom() - 4, 0
                else:                                # left edge
                    bx, by, ang = L.left() + 4, L.top() + s * f, 90
                c.save(); c.translate(bx, by); c.rotate(ang)
                lw_, th_ = s * ln * v, s * 0.045 * (0.6 + 0.4 * v)
                blob = skia.Rect.MakeXYWH(-lw_ / 2, -th_ / 2, lw_, th_)
                c.drawRoundRect(blob.makeOffset(6, 10), th_ / 2, th_ / 2, paint((0, 0, 0), 0.35 * a, blur=6))
                c.drawRoundRect(blob, th_ / 2, th_ / 2, paint((40, 38, 38), a))
                c.drawRoundRect(skia.Rect.MakeXYWH(-lw_ * 0.35, -th_ * 0.3, lw_ * 0.5, th_ * 0.22), th_ * 0.1, th_ * 0.1,
                                paint((255, 255, 255), 0.28 * a))
                c.restore()


class PeelSheet(Item):
    """The studded sheet comes off the iron: a cols x rows sheet of black studs lying with its top-left at (x0, y0)
    (pitch p0) peels away at peel_t: it lifts (a curl of light runs across it, its shadow widens, it turns a little),
    travels to (x1, y1) and lands at pitch p1 (0.9 s). pop_t: every stud pops (they are what the idea made);
    unit_t: stud hi_i turns BLUE (the film's unit). cell(i) -> its centre where it lands.
    PeelSheet(x0, y0, x1, y1, cols, rows, p0, p1, t_in, peel_t, pop_t=None, unit_t=None, hi_i=0)"""
    z = 36

    def __init__(self, x0, y0, x1, y1, cols, rows, p0, p1, t_in, peel_t, pop_t=None, unit_t=None, hi_i=0, dur=0.9,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.x1, self.y1, self.cols, self.rows, self.p0, self.p1 = x0, y0, x1, y1, cols, rows, p0, p1
        self.peel_t, self.pop_t, self.unit_t, self.hi_i, self.dur = peel_t, pop_t, unit_t, hi_i, dur

    def visible(self, t):
        return t >= self.peel_t - 0.01 and (self.t_out is None or t < self.t_out + 0.6)

    def cell(self, i):
        col, row = i % self.cols, i // self.cols
        return self.x1 + (col + 0.5) * self.p1, self.y1 + (row + 0.5) * self.p1

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.x0, self.x1) - 400, min(self.y0, self.y1) - 400,
                                  max(self.x0 + self.cols * self.p0, self.x1 + self.cols * self.p1) + 400,
                                  max(self.y0 + self.rows * self.p0, self.y1 + self.rows * self.p1) + 400)

    def cues(self):
        out = [("slide", self.peel_t, 0.4, {})] if self.sfx else []
        if self.sfx and self.pop_t is not None:
            out.append(("clacks", self.pop_t, 0.35, {"dur": 0.3}))
        if self.sfx and self.unit_t is not None:
            out.append(("pop", self.unit_t, 0.5, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0 or t < self.peel_t:
            return
        u = ease_in_out(ramp(t, self.peel_t, self.dur))
        h = math.sin(math.pi * u)
        p = self.p0 + (self.p1 - self.p0) * u
        x = self.x0 + (self.x1 - self.x0) * u
        y = self.y0 + (self.y1 - self.y0) * u
        W, H = self.cols * p, self.rows * p
        k = 1 + 0.06 * h
        c.save(); c.translate(x + W / 2, y + H / 2); c.rotate(-4 * h); c.scale(k, k); c.translate(-W / 2, -H / 2)
        R = skia.Rect.MakeXYWH(0, 0, W, H)
        c.drawRoundRect(R.makeOffset(24 + 110 * h, 36 + 150 * h), p * 0.2, p * 0.2, paint((0, 0, 0), 0.45 * a, blur=18 + 50 * h))
        c.drawRoundRect(R, p * 0.2, p * 0.2, paint((58, 55, 54), a))
        detail = p * res.screen_scale > 6
        for i in range(self.cols * self.rows):
            col, row = i % self.cols, i // self.cols
            cx_, cy_ = (col + 0.5) * p, (row + 0.5) * p
            kk = 1.0
            if self.pop_t is not None and t >= self.pop_t:
                tc = self.pop_t + 0.3 * i / max(1, self.cols * self.rows - 1)
                if t >= tc:
                    kk = 1 + 0.22 * (1 - ease_out_cubic(ramp(t, tc, 0.16)))
            st = "blue" if (self.unit_t is not None and i == self.hi_i and t >= self.unit_t) else "black"
            if st == "blue":
                kk = max(kk, 1 + 0.3 * (1 - ease_out_cubic(ramp(t, self.unit_t, 0.2))))
            draw_stud(c, cx_, cy_, p, st, a, 1.0, kk, detail)
        if u < 1:                                    # the curl of light running across as it peels
            bx = W * (1.2 - 1.6 * ramp(t, self.peel_t, self.dur * 0.6))
            g = skia.GradientShader.MakeLinear([skia.Point(bx - p * 1.5, 0), skia.Point(bx + p * 1.5, 0)],
                                               [color((255, 255, 255), 0.0), color((255, 250, 235), 0.35 * a * h + 0.1 * a),
                                                color((255, 255, 255), 0.0)], [0.0, 0.5, 1.0])
            gp = skia.Paint(AntiAlias=True); gp.setShader(g); gp.setBlendMode(skia.BlendMode.kScreen)
            c.drawRoundRect(R, p * 0.2, p * 0.2, gp)
        c.restore()


class PatentSheet(Item):
    """A RECREATION of a patent's drawing sheet: a white sheet, a ruled border, a header typed in the patent's own words
    (header lines given), a line drawing of a sole covered in square studs (top view, toe up) and the same sole from the
    side (studs below): generic, no shoe's look; laid out faint from t_in, inked at draw_t (the outline draws on, the
    studs fill in rows). A note at its foot. (x, y) = centre. PatentSheet(x, y, w, h, t_in, draw_t, header=[(text, size)],
    note='RECREATION', rot=-1.2)"""
    z = 14

    def __init__(self, x, y, w, h, t_in, draw_t, header=(), note="RECREATION", rot=-1.2, note_size=72, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.draw_t, self.header, self.note, self.rot = x, y, w, h, draw_t, header, note, rot
        self.note_size = note_size

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, 2 * self.w, 2 * self.h)

    def cues(self):
        return [("pencil", self.draw_t, 0.45, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        w, h = self.w, self.h
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.drawRect(R.makeOffset(22, 36), paint((0, 0, 0), 0.35 * a, blur=26))
        c.drawRect(R, paint(PAPER, a))
        B = R.makeInset(w * 0.06, w * 0.06)
        c.drawRect(B, paint(PAPER_INK, 0.55 * a, stroke=5))
        y = B.top() + 40
        for (s_, sz) in self.header:
            y += sz * 1.1
            sz2 = min(sz, kit.fit(res, s_, B.width() - 80, "cond", 0.06))
            draw_text(c, res, s_, 0, y, sz2, "cond", PAPER_INK, a, 0.06, "center")
        y += 40
        c.drawLine(B.left() + 40, y, B.right() - 40, y, paint(PAPER_INK, 0.5 * a, stroke=4))
        # FIG: the sole, top view (toe up), and from the side
        v = ease_in_out(ramp(t, self.draw_t, 0.9))
        Ls = min(B.height() - (y - B.top()) - 360, B.width() * 1.6)
        sx, sy = -B.width() * 0.12, y + 40 + Ls / 2
        sp = _sole_path(Ls)
        lw = max(4.0, Ls * 0.007)
        c.save(); c.translate(sx, sy); c.rotate(8)
        c.drawPath(sp, paint((196, 194, 188), a, stroke=lw))
        if v > 0:
            c.drawPath(partial_path(sp, v), paint(PAPER_INK, a, stroke=lw * 1.3))
            c.save(); c.clipPath(sp, skia.ClipOp.kIntersect, True)
            s = Ls * 0.075
            for j in range(-8, 9):
                yy = j * s
                if (Ls * 0.5 - yy) / Ls > v * 1.05:
                    continue
                for i in range(-4, 5):
                    q = s * 0.32
                    c.drawRect(skia.Rect.MakeXYWH(i * s - q, yy - q, 2 * q, 2 * q), paint(PAPER_INK, 0.9 * a, stroke=lw * 0.8))
            c.restore()
        c.restore()
        # the side view: a sole strip with studs below it, to the right of the top view
        ox, oy, sl = B.width() * 0.30, sy - Ls * 0.42, Ls * 0.84
        c.save(); c.translate(ox, oy)
        side = skia.Path(); side.addRoundRect(skia.Rect.MakeXYWH(-Ls * 0.05, 0, Ls * 0.10, sl), Ls * 0.04, Ls * 0.04)
        c.drawPath(side, paint((196, 194, 188), a, stroke=lw))
        if v > 0:
            c.drawPath(partial_path(side, v), paint(PAPER_INK, a, stroke=lw * 1.2))
            nst = 11
            for j in range(nst):
                if j / nst > v:
                    break
                yy = sl * (j + 0.5) / nst
                c.drawRect(skia.Rect.MakeXYWH(Ls * 0.05, yy - Ls * 0.018, Ls * 0.04, Ls * 0.036), paint(PAPER_INK, 0.9 * a, stroke=lw * 0.8))
        c.restore()
        # leader lines from the drawing to the margin (no reference numerals)
        if v > 0.6:
            la = a * ramp(t, self.draw_t + 0.6, 0.3)
            c.drawLine(sx + Ls * 0.1, sy - Ls * 0.15, ox - Ls * 0.10, sy - Ls * 0.25, paint(PAPER_INK, 0.6 * la, stroke=3))
        if self.note:
            sz = min(self.note_size, kit.fit(res, self.note, B.width() - 60, "cond", 0.12))
            draw_text(c, res, self.note, 0, R.bottom() - w * 0.025, sz, "cond", (110, 108, 102), a, 0.12, "center")
        c.restore()


class Gavel(Item):
    """A judge's gavel (generic, top view: a turned wooden head with two bands on a handle) over its round sound block:
    held up from t_in (a wide soft shadow, the gavel a little bigger, nearer the lamp), it comes down at strike_t (the
    shadow closes, a ring pulses from the block, a small shake) and stays. (x, y) = the block's centre.
    Gavel(x, y, s, t_in, strike_t, rot=-28)"""
    z = 40

    def __init__(self, x, y, s, t_in, strike_t, rot=-28.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.strike_t, self.rot = x, y, s, strike_t, rot

    def bounds(self, res):
        R = self.s * 2.4
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("impact", self.strike_t, 0.6, {})] if self.sfx else []

    def shakes(self):
        return [(self.strike_t + 0.02, 5, 0.22)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        s = self.s
        WOOD, WOOD_DK, WOOD_HI = (112, 70, 40), (70, 42, 24), (160, 112, 70)
        # the sound block
        c.drawCircle(self.x + 18, self.y + 30, s * 0.62, paint((0, 0, 0), 0.45 * a, blur=22))
        c.drawCircle(self.x, self.y, s * 0.62, paint(WOOD_DK, a))
        c.drawCircle(self.x, self.y, s * 0.56, paint(WOOD, a))
        for k in range(4):
            c.drawCircle(self.x, self.y, s * (0.12 + 0.11 * k), paint(WOOD_DK, 0.35 * a, stroke=4))
        if t < self.strike_t:
            lift = 1.0 - ease_in_out(ramp(t, self.strike_t - 0.16, 0.16)) + 0.04 * math.sin(t * 4.0) * (t < self.strike_t - 0.16)
        else:
            lift = 0.10 * math.exp(-8 * (t - self.strike_t)) * abs(math.sin(14 * (t - self.strike_t)))
        k = 1 + 0.14 * lift
        hx, hy = self.x + s * 0.05 - 70 * lift, self.y - s * 0.05 - 110 * lift
        c.save(); c.translate(hx, hy); c.rotate(self.rot); c.scale(k, k)
        head = skia.Rect.MakeXYWH(-s * 0.55, -s * 0.21, s * 1.10, s * 0.42)
        handle = skia.Rect.MakeXYWH(-s * 0.06, s * 0.15, s * 0.12, s * 1.25)
        for (Rr, rr) in ((handle, s * 0.06), (head, s * 0.2)):
            c.save(); c.translate(30 + 170 * lift, 46 + 230 * lift)
            c.drawRoundRect(Rr, rr, rr, paint((0, 0, 0), (0.45 - 0.15 * lift) * a, blur=14 + 40 * lift))
            c.restore()
        c.drawRoundRect(handle, s * 0.06, s * 0.06, paint(WOOD, a))
        c.drawLine(handle.left() + s * 0.03, handle.top(), handle.left() + s * 0.03, handle.bottom() - 20, paint(WOOD_HI, 0.6 * a, stroke=6))
        g = skia.GradientShader.MakeLinear([skia.Point(0, head.top()), skia.Point(0, head.bottom())],
                                           [color(WOOD_HI, a), color(WOOD, a), color(WOOD_DK, a)], [0.0, 0.45, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRoundRect(head, s * 0.2, s * 0.2, gp)
        for bx in (-s * 0.30, s * 0.30):
            c.drawRect(skia.Rect.MakeXYWH(bx - s * 0.03, head.top(), s * 0.06, head.height()), paint(WOOD_DK, 0.8 * a))
        c.restore()
        if t >= self.strike_t:
            for j in range(2):
                v = ramp(t, self.strike_t + 0.12 * j, 0.8)
                if 0 < v < 1:
                    c.drawCircle(self.x, self.y, s * (0.7 + 1.2 * ease_out_cubic(v)), paint(BLUE, 0.7 * (1 - v) * a, stroke=14))


class StudSole(Item):
    """A shoe's sole seen from below (generic: toe up before `rot`), black rubber covered in square studs; laid out in
    pencil from t_in, set in rubber at lit_t (the studs pop heel to toe). (x, y) = centre.
    StudSole(x, y, L, t_in, lit_t, rot=90, cell=None)"""
    z = 30

    def __init__(self, x, y, L, t_in, lit_t, rot=90.0, cell=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.L, self.lit_t, self.rot = x, y, L, lit_t, rot
        self.cell = cell or L * 0.08

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.L * 0.7, self.y - self.L * 0.7, self.L * 1.4, self.L * 1.4)

    def cues(self):
        return [("clacks", self.lit_t, 0.3, {"dur": 0.4})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        L = self.L
        sp = _sole_path(L)
        v = ramp(t, self.lit_t, 0.5)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        if v > 0:
            c.save(); c.translate(20, 30); c.drawPath(sp, paint((0, 0, 0), 0.4 * a * v, blur=18)); c.restore()
            c.drawPath(sp, paint((58, 55, 54), a * v))
        c.save(); c.clipPath(sp, skia.ClipOp.kIntersect, True)
        s = self.cell
        n = int(L / s) + 2
        for j in range(n):
            yy = L * 0.5 - (j + 0.5) * s
            f = (L * 0.5 - yy) / L
            for i in range(-n // 2, n // 2 + 1):
                xx = i * s
                q = s * 0.34
                if v > 0 and f <= v * 1.05:
                    draw_stud(c, xx, yy, s, "black", a, 1.0, 1.0, s * res.screen_scale > 6)
                else:
                    c.drawRect(skia.Rect.MakeLTRB(xx - q, yy - q, xx + q, yy + q), paint(_shade(GHOST, 0.86), 0.9 * a, stroke=max(3.0, s * 0.05)))
        c.restore()
        c.drawPath(sp, paint(INK if v > 0 else _shade(GHOST, 0.86), a, stroke=max(6.0, L * 0.01)))
        c.restore()


# ====================================================================== stage 3 (chapters IV-V)

class MonthRule(Item):
    """A pattern-maker's rule (beech, brass end caps) lying across a card, marked in MONTHS: a long tick at every month
    from x0 (month 0) every `step` px, a short one at each half month, along its top edge. No numerals: the picture
    claims no particular number of months. (x0, y) = month 0 at the rule's centre line.
    MonthRule(x0, y, step, months, t_in, h=110, pad=100)  .mx(m) -> the x of month m"""
    z = 24

    def __init__(self, x0, y, step, months, t_in, h=110, pad=100, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x0, self.y, self.step, self.months, self.h, self.pad = x0, y, step, months, h, pad

    def mx(self, m):
        return self.x0 + m * self.step

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - self.pad - 200, self.y - self.h - 200, self.mx(self.months) + self.pad + 200,
                                  self.y + self.h + 200)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        h = self.h
        R = skia.Rect.MakeLTRB(self.x0 - self.pad, self.y - h / 2, self.mx(self.months) + self.pad, self.y + h / 2)
        c.drawRect(R.makeOffset(16, 26), paint((0, 0, 0), 0.38 * a, blur=16))
        g = skia.GradientShader.MakeLinear([skia.Point(0, R.top()), skia.Point(0, R.bottom())],
                                           [color(_shade(BEECH, 1.08), a), color(BEECH, a), color(BEECH_DK, a)], [0.0, 0.5, 1.0])
        gp = skia.Paint(AntiAlias=True); gp.setShader(g)
        c.drawRect(R, gp)
        for j in range(5):                                   # a faint straight grain
            yy = R.top() + h * (0.18 + 0.17 * j)
            c.drawLine(R.left() + 20, yy, R.right() - 20, yy + 3, paint(BEECH_DK, 0.18 * a, stroke=3))
        c.drawRect(R, paint(_shade(BEECH_DK, 0.8), 0.8 * a, stroke=5))
        for xe in (R.left(), R.right() - 46):                # brass end caps
            cap = skia.Rect.MakeXYWH(xe, R.top() - 4, 46, h + 8)
            c.drawRect(cap, paint(BRASS, a)); c.drawRect(cap, paint(BRASS_DK, 0.8 * a, stroke=4))
            c.drawLine(cap.left() + 10, cap.top() + 6, cap.left() + 10, cap.bottom() - 6, paint(BRASS_HI, 0.7 * a, stroke=4))
        tp = paint(INK, 0.9 * a, stroke=6)
        for k in range(2 * self.months + 1):
            x = self.x0 + k * self.step / 2
            L_ = h * (0.46 if k % 2 == 0 else 0.24)
            c.drawLine(x, R.top() + 2, x, R.top() + L_, tp)


class StudMove(Item):
    """Studs that TRAVEL: stud k leaves src[k] at t_go + stagger * k / (n - 1) and lands on dst[k] after dur, along a low
    arc (it lifts toward the lamp: bigger, a wider shadow). Before it leaves it lies at src (show_src) from t_in; after
    it lands it lies at dst (a small pop), unless vanish=True (it shrinks into dst and is gone: paid away).
    StudMove(src=[(x, y)], dst=[(x, y)], pitch, t_in, t_go, style='blue', stagger=0.5, dur=0.5, arc=0.18,
             show_src=True, vanish=False, pitch_to=None)"""
    z = 46

    def __init__(self, src, dst, pitch, t_in, t_go, style="blue", stagger=0.5, dur=0.5, arc=0.18, show_src=True,
                 vanish=False, pitch_to=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.src, self.dst, self.pitch, self.t_go, self.style = list(src), list(dst), pitch, t_go, style
        self.stagger, self.dur, self.arc, self.show_src, self.vanish = stagger, dur, arc, show_src, vanish
        self.pitch_to = pitch_to or pitch
        xs = [p[0] for p in self.src + self.dst]
        ys = [p[1] for p in self.src + self.dst]
        m = max(self.pitch, self.pitch_to) * 2
        span = max(max(xs) - min(xs), max(ys) - min(ys))
        self.bb = skia.Rect.MakeLTRB(min(xs) - m, min(ys) - m - span * arc, max(xs) + m, max(ys) + m)

    def bounds(self, res):
        return self.bb

    def t_land(self):
        return self.t_go + self.stagger + self.dur

    def cues(self):
        return [("clacks", self.t_go, 0.35, {"dur": self.stagger + self.dur})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        n = len(self.src)
        detail = self.pitch * res.screen_scale > 6
        for k in range(n):
            tk = self.t_go + self.stagger * (k / max(1, n - 1))
            u = ramp(t, tk, self.dur)
            (x0, y0), (x1, y1) = self.src[k], self.dst[k]
            if u <= 0:
                if self.show_src:
                    draw_stud(c, x0, y0, self.pitch, self.style, a, 1.0, 1.0, detail)
                continue
            if u >= 1:
                if not self.vanish:
                    kk = 1.0 + 0.22 * (1 - ease_out_cubic(ramp(t, tk + self.dur, 0.16)))
                    draw_stud(c, x1, y1, self.pitch_to, self.style, a, 1.0, kk, detail)
                continue
            e = ease_in_out(u)
            d = math.hypot(x1 - x0, y1 - y0)
            lift = math.sin(math.pi * e)
            x = x0 + (x1 - x0) * e
            y = y0 + (y1 - y0) * e - self.arc * d * lift
            p = self.pitch + (self.pitch_to - self.pitch) * e
            s = 1.0 + 0.2 * lift
            aa = a
            if self.vanish:
                s *= 1.0 - 0.75 * ramp(e, 0.6, 0.4)
                aa = a * (1.0 - ramp(e, 0.75, 0.25))
            q = p * s
            c.drawRect(skia.Rect.MakeXYWH(x - q / 2 + 14 + 50 * lift, y - q / 2 + 20 + 80 * lift, q, q),
                       paint((0, 0, 0), 0.32 * aa, blur=8 + 26 * lift))
            draw_stud(c, x, y, q, self.style, aa, 1.0, 1.0, detail)


class Punch(Item):
    """A steel hole punch comes down on each point in turn (seen from above: its round die and shadow close in, a
    strike, it lifts away) and the punched-out disc of rubber jumps aside and fades. The hole itself is a StudSheet
    'hole' fill at the same times. Punch(points=[(x, y)], times=[t], pitch, chad=BLUE)"""
    z = 72

    def __init__(self, points, times, pitch, chad=BLUE, t_out=None, z=None, sfx=True):
        super().__init__(min(times) - 0.3, t_out, z, sfx)
        self.points, self.times, self.pitch, self.chad = list(points), list(times), pitch, chad
        xs = [p[0] for p in points]; ys = [p[1] for p in points]
        self.bb = skia.Rect.MakeLTRB(min(xs) - 3 * pitch, min(ys) - 3 * pitch, max(xs) + 3 * pitch, max(ys) + 3 * pitch)

    def visible(self, t):
        return min(self.times) - 0.3 <= t < max(self.times) + 0.8

    def bounds(self, res):
        return self.bb

    def cues(self):
        return [("click", ti, 0.45, {}) for ti in self.times] if self.sfx else []

    def shakes(self):
        return [(self.times[0] + 0.01, 2, 0.12)]

    def draw(self, c, res, t):
        p = self.pitch
        for (x, y), ti in zip(self.points, self.times):
            d = t - ti
            if 0 <= d < 0.55:                                # the punched-out disc jumps aside and fades
                v = d / 0.55
                cx_, cy_ = x + 90 * v + 30 * math.sin(7 * v), y + 160 * v * v - 70 * math.sin(math.pi * v)
                s = p * 0.5
                c.save(); c.translate(cx_, cy_); c.rotate(140 * v)
                c.drawRect(skia.Rect.MakeXYWH(-s / 2, -s / 2, s, s), paint(self.chad, 1 - v))
                c.restore()
            if 0 <= d < 0.3:                                 # a blue ring at the strike
                u = d / 0.3
                c.drawCircle(x, y, p * (0.45 + 0.5 * u), paint(BLUE, 0.7 * (1 - u), stroke=8))
            if -0.2 < d < 0.18:                              # the die: comes down, strikes, lifts away
                lift = clamp(-d / 0.2) if d < 0 else clamp(d / 0.18)
                aa = 1 - lift
                r = p * 0.48 * (1 + 0.18 * lift)
                yy = y - 50 * lift
                c.drawCircle(x + 14 + 60 * lift, yy + 22 + 90 * lift, r, paint((0, 0, 0), 0.4 * aa, blur=10 + 24 * lift))
                c.drawCircle(x, yy, r, paint(STEEL, aa))
                c.drawCircle(x, yy, r * 0.72, paint(STEEL_DK, 0.55 * aa))
                c.drawCircle(x, yy, r * 0.5, paint(_shade(STEEL, 1.08), aa))
                c.drawCircle(x - r * 0.28, yy - r * 0.28, r * 0.16, paint((255, 255, 255), 0.6 * aa))
                c.drawCircle(x, yy, r, paint(STEEL_DK, 0.8 * aa, stroke=5))


class CropPrint(Item):
    """A photo cropped to a part of itself (crop = (l, t, r, b) as fractions of the prepped image), drawn like a Print with
    border=0 and no pin (put it on a Mount with Tacks), dropping in at t_in. CropPrint(key, x, y, w, crop, t_in, rot=0)
    .h(res) -> its height"""
    z = 10

    def __init__(self, key, x, y, w, crop, t_in, rot=0.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.key, self.x, self.y, self.w, self.crop, self.rot = key, x, y, w, crop, rot

    def size(self, res):
        m = res.meta[self.key]
        l, tp, r, b = self.crop
        return self.w, self.w * (m["h"] * (b - tp)) / (m["w"] * (r - l))

    def bounds(self, res):
        w, h = self.size(res)
        R = max(w, h) * 0.8 + 400
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def draw(self, c, res, t):
        from engine import drop_anim
        s, a, lift = drop_anim(t, self.t_in)
        a *= self.fade(t)
        if a <= 0:
            return
        w, h = self.size(res)
        img = res.image(self.key)
        iw, ih = img.width(), img.height()
        l, tp, r, b = self.crop
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot + 3.0 * lift); c.scale(s, s)
        off = 18 + 70 * lift
        c.drawRect(skia.Rect.MakeXYWH(-w / 2 + off * 0.4, -h / 2 + off, w, h), paint((0, 0, 0), 0.55 * a, blur=22 + 50 * lift))
        ip = skia.Paint(AntiAlias=True); ip.setAlphaf(a)
        c.drawImageRect(img, skia.Rect.MakeLTRB(l * iw, tp * ih, r * iw, b * ih), skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h),
                        SAMPLING, ip)
        c.restore()


class FallSheet(Item):
    """A strip of n studs (cols a row, from (x, y) = its TOP-LEFT); at fall_t the LAST k studs break off one after the
    other and fall down the card (turning, a growing shadow, fading), leaving pencil outlines; the rest of the strip
    tips down to the right by `tilt` degrees about its left end (a downturn). FallSheet(x, y, n, cols, pitch, t_in, k,
    fall_t, style='blue', tilt=6.0, drop=520, drift=60) (drift: how far right they fall)"""
    z = 32

    def __init__(self, x, y, n, cols, pitch, t_in, k, fall_t, style="blue", tilt=6.0, drop=520, drift=60, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cols, self.pitch, self.k, self.fall_t = x, y, n, cols, pitch, k, fall_t
        self.style, self.tilt, self.drop, self.drift = style, tilt, drop, drift

    def cell(self, i):
        return self.x + (i % self.cols + 0.5) * self.pitch, self.y + (i // self.cols + 0.5) * self.pitch

    def bounds(self, res):
        rows = -(-self.n // self.cols)
        return skia.Rect.MakeLTRB(self.x - 300, self.y - 400, self.x + self.cols * self.pitch + 400,
                                  self.y + rows * self.pitch + self.drop + 400)

    def cues(self):
        return [("slide", self.fall_t, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        p = self.pitch
        keep = self.n - self.k
        tip = self.tilt * ease_out_cubic(ramp(t, self.fall_t + 0.15, 0.6))
        for i in range(keep, self.n):                        # pencil outlines where the fallen studs were (they stay put)
            if t >= self.fall_t:
                draw_stud(c, *self.cell(i), p, "ghost", a * min(1.0, ramp(t, self.fall_t, 0.3) * 2))
        c.save(); c.translate(self.x, self.y + p / 2); c.rotate(tip); c.translate(-self.x, -(self.y + p / 2))
        for i in range(keep):
            draw_stud(c, *self.cell(i), p, self.style, a)
        c.restore()
        for j, i in enumerate(range(keep, self.n)):
            tj = self.fall_t + 0.12 * j
            u = ramp(t, tj, 0.9)
            x0, y0 = self.cell(i)
            if u <= 0:
                draw_stud(c, x0, y0, p, self.style, a)
                continue
            if u >= 1:
                continue
            x = x0 + (self.drift + 60 * j) * u
            y = y0 + self.drop * u * u
            aa = a * (1 - ramp(u, 0.55, 0.45))
            c.save(); c.translate(x, y); c.rotate((25 + 15 * j) * u)
            c.drawRect(skia.Rect.MakeXYWH(-p / 2 + 16 + 40 * u, -p / 2 + 24 + 60 * u, p, p), paint((0, 0, 0), 0.3 * aa, blur=10 + 20 * u))
            draw_stud(c, 0, 0, p, self.style, aa)
            c.restore()


class GoldRing(Item):
    """A plain gold ring lying on the card, seen from above at a slight tilt: a generic band (no emblem, no logo).
    (x, y) = centre, r = outer radius. GoldRing(x, y, r, t_in)"""
    z = 36

    def __init__(self, x, y, r, t_in, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r = x, y, r

    def bounds(self, res):
        R = self.r * 2
        return skia.Rect.MakeXYWH(self.x - R, self.y - R, 2 * R, 2 * R)

    def cues(self):
        return [("pop", self.t_in, 0.4, {})] if self.sfx else []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.35)
        a = self.fade(t) * min(1.0, u * 2.5)
        if a <= 0:
            return
        k = ease_out_back(u, 1.6)
        r, ry = self.r * k, self.r * 0.78 * k
        w = self.r * 0.26
        x, y = self.x, self.y - (1 - u) * 60
        R = skia.Rect.MakeLTRB(x - r + w / 2, y - ry + w / 2, x + r - w / 2, y + ry - w / 2)
        c.drawOval(R.makeOffset(18, 30), paint((0, 0, 0), 0.4 * a, stroke=w, blur=12))
        c.drawOval(R, paint(BRASS_DK, a, stroke=w + 8))
        c.drawOval(R, paint((214, 172, 70), a, stroke=w))
        c.drawOval(R.makeInset(w * 0.28, w * 0.28), paint((186, 142, 48), 0.9 * a, stroke=w * 0.3))
        c.drawArc(R, 195, 80, False, paint(BRASS_HI, 0.95 * a, stroke=w * 0.32))
        c.drawArc(R, 20, 50, False, paint((255, 244, 200), 0.6 * a, stroke=w * 0.18))


class SwapPlates(Item):
    """Two name plates (pale leather strips with a name in plain type) stacked one above the other, `gap` apart: at
    swap_t the LOWER one slides up past the upper one (they bow apart sideways as they pass) and the upper one drops to
    its place; the climber is then lit (tan face, a blue left edge). (x, y) = centre of the TOP place.
    SwapPlates(x, y, w, h, gap, t_in, swap_t, top='', bottom='', size=None)"""
    z = 34

    def __init__(self, x, y, w, h, gap, t_in, swap_t, top="", bottom="", size=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.gap, self.swap_t, self.top, self.bottom = x, y, w, h, gap, swap_t, top, bottom
        self.size = size or h * 0.5

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 2, self.w * 2, self.gap + self.h * 4)

    def cues(self):
        return [("slide", self.swap_t, 0.4, {})] if self.sfx else []

    def _plate(self, c, res, x, y, text, v, a, lift):
        R = skia.Rect.MakeXYWH(x - self.w / 2, y - self.h / 2, self.w, self.h)
        c.drawRoundRect(R.makeOffset(14 + 30 * lift, 22 + 50 * lift), 22, 22, paint((0, 0, 0), (0.28 + 0.15 * lift) * a,
                                                                                    blur=12 + 20 * lift))
        face = _mix((226, 210, 176), (196, 150, 104), v)
        c.drawRoundRect(R, 22, 22, paint(face, a))
        c.drawRoundRect(R, 22, 22, paint(_shade(face, 0.75), 0.8 * a, stroke=5))
        if v > 0:
            c.drawRoundRect(skia.Rect.MakeXYWH(R.left(), R.top(), 30, self.h), 12, 12, paint(BLUE, a * v))
        sz = min(self.size, kit.fit(res, text, self.w - 160, "cond", 0.06))
        draw_text(c, res, text, R.left() + 80, y + sz * 0.36, sz, "cond", INK, a, 0.06, "left")

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.swap_t, 0.7))
        bow = math.sin(math.pi * u)
        v = ramp(t, self.swap_t + 0.5, 0.3)
        self._plate(c, res, self.x + 0.12 * self.w * bow, self.y + self.gap * u, self.top, 0.0, a, 0.0)
        self._plate(c, res, self.x - 0.12 * self.w * bow, self.y + self.gap * (1 - u), self.bottom, v, a, bow)


class CurveArrow(Item):
    """A curved arrow: a quadratic arc from a to b bowing by bend x its length (positive = to the left of a -> b), drawn
    on over dur with a head at b; dash=(on, off) for a pencil line. strike_t: a blue cross is struck through it at
    strike_s (0..1 along it). CurveArrow(a, b, t_in, bend=0.3, dur=0.5, width=14, head=60, rgb=BLUE, dash=None, strike_t=None,
    strike_s=0.5)"""
    z = 58

    def __init__(self, a, b, t_in, bend=0.3, dur=0.5, width=14, head=60, rgb=BLUE, dash=None, strike_t=None, strike_s=0.5,
                 t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.a, self.b, self.bend, self.dur, self.wd, self.head, self.rgb, self.dash = a, b, bend, dur, width, head, rgb, dash
        self.strike_t, self.strike_s = strike_t, strike_s
        (x0, y0), (x1, y1) = a, b
        L_ = math.hypot(x1 - x0, y1 - y0) or 1.0
        nx, ny = (y0 - y1) / L_, (x1 - x0) / L_
        self.ctrl = ((x0 + x1) / 2 + nx * bend * L_, (y0 + y1) / 2 + ny * bend * L_)
        xs = [x0, x1, self.ctrl[0]]; ys = [y0, y1, self.ctrl[1]]
        self.bb = skia.Rect.MakeLTRB(min(xs) - 200, min(ys) - 200, max(xs) + 200, max(ys) + 200)

    def bounds(self, res):
        return self.bb

    def cues(self):
        out = [("pencil", self.t_in, 0.35, {})] if self.sfx else []
        if self.sfx and self.strike_t is not None:
            out.append(("pencil", self.strike_t, 0.4, {}))
        return out

    def pt(self, s):
        (x0, y0), (x1, y1), (cx_, cy_) = self.a, self.b, self.ctrl
        return ((1 - s) ** 2 * x0 + 2 * (1 - s) * s * cx_ + s * s * x1, (1 - s) ** 2 * y0 + 2 * (1 - s) * s * cy_ + s * s * y1)

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = skia.Path(); p.moveTo(*self.a); p.quadTo(*self.ctrl, *self.b)
        q = paint(self.rgb, a, stroke=self.wd); q.setStrokeCap(skia.Paint.kRound_Cap)
        if self.dash:
            q.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        c.drawPath(partial_path(p, u), q)
        if u > 0.1:
            ex, ey = self.pt(u); bx, by = self.pt(max(0.0, u - 0.04))
            th = math.atan2(ey - by, ex - bx); h = self.head * clamp(u * 3)
            hp = skia.Path()
            hp.moveTo(ex + math.cos(th) * h * 0.5, ey + math.sin(th) * h * 0.5)
            hp.lineTo(ex + math.cos(th + 2.5) * h, ey + math.sin(th + 2.5) * h)
            hp.lineTo(ex + math.cos(th - 2.5) * h, ey + math.sin(th - 2.5) * h)
            hp.close()
            c.drawPath(hp, paint(self.rgb, a))
        if self.strike_t is not None:
            v = ramp(t, self.strike_t, 0.25)
            if v > 0:
                mx, my = self.pt(self.strike_s)
                s = self.head * 1.6
                sp = paint(BLUE, a, stroke=self.wd * 1.6); sp.setStrokeCap(skia.Paint.kRound_Cap)
                v1, v2 = clamp(v * 2), clamp(v * 2 - 1)
                c.drawLine(mx - s, my - s, mx - s + 2 * s * v1, my - s + 2 * s * v1, sp)
                if v2 > 0:
                    c.drawLine(mx + s, my - s, mx + s - 2 * s * v2, my - s + 2 * s * v2, sp)


# ====================================================================== stage 4 (chapter VI and the finale)

class FilingPage(Item):
    """(stage 4) A RECREATION of a page of an annual report (Form 10-K): white paper, a running head (`head`: the only
    typeset words besides the quote, e.g. 'FORM 10-K'), a thin rule, a grey section bar, grey rows of body copy, and ONE
    real passage set in serif type (the lines given), swept with a blue highlighter line by line at hl=[t per line]; a
    pencil bracket in the left margin at bracket_t; a blue index tab sticking out of the right edge (`tab`). Unlike the
    typed term paper (1C) it is a printed page: serif type, two columns of rows, a page tab. (x, y) = centre top.
    FilingPage(x, y, w, h, t_in, lines, hl=(), size=82, rot=1.0, head='', tab='', note=None, note_size=72, bracket_t=None)"""
    z = 12

    def __init__(self, x, y, w, h, t_in, lines, hl=(), size=82, rot=1.0, head="", tab="", note=None, note_size=72,
                 bracket_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.lines, self.hl = x, y, w, h, list(lines), list(hl)
        self.size, self.rot, self.head, self.tab, self.note, self.note_size = size, rot, head, tab, note, note_size
        self.bracket_t = bracket_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 400, self.y - 300, self.w + 800, self.h + 600)

    def cues(self):
        out = [("marker", t_, 0.35, {}) for t_ in self.hl if t_ > 0.05] if self.sfx else []
        if self.sfx and self.bracket_t is not None:
            out.append(("pencil", self.bracket_t, 0.3, {}))
        return out

    def line_y(self, i):
        return self.y + 560 + i * self.size * 1.42

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.translate(-self.x, -self.y)
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y, self.w, self.h)
        # the index tab behind the page's right edge
        if self.tab:
            T = skia.Rect.MakeXYWH(R.right() - 40, self.y + 170, 170, 520)
            c.drawRoundRect(T.makeOffset(16, 26), 26, 26, paint((0, 0, 0), 0.3 * a, blur=16))
            c.drawRoundRect(T, 26, 26, paint(BLUE, a))
            c.save(); c.translate(T.right() - 52, T.centerY()); c.rotate(90)
            sz = min(78, kit.fit(res, self.tab, T.height() - 70, "cond", 0.08))
            draw_text(c, res, self.tab, 0, sz * 0.36, sz, "cond", (255, 255, 255), a, 0.08, "center")
            c.restore()
        c.drawRect(R.makeOffset(22, 36), paint((0, 0, 0), 0.32 * a, blur=26))
        c.drawRect(R, paint(PAPER, a))
        L_, Rr = R.left() + 120, R.right() - 120
        if self.head:
            draw_text(c, res, self.head, L_, self.y + 120, 64, "serif", (96, 94, 90), a, 0.02, "left")
        c.drawRoundRect(skia.Rect.MakeXYWH(Rr - 380, self.y + 82, 380, 30), 8, 8, paint((214, 212, 206), a))
        c.drawLine(L_, self.y + 160, Rr, self.y + 160, paint((120, 118, 112), 0.8 * a, stroke=4))
        gp = paint((214, 212, 206), a)
        c.drawRoundRect(skia.Rect.MakeXYWH(L_, self.y + 220, (Rr - L_) * 0.52, 40), 8, 8, paint((176, 174, 168), a))
        for j in range(3):
            ww = (Rr - L_) * (0.97 if j < 2 else 0.62)
            c.drawRoundRect(skia.Rect.MakeXYWH(L_, self.y + 310 + j * 58, ww, 22), 6, 6, gp)
        for i, s_ in enumerate(self.lines):
            yb = self.line_y(i)
            if i < len(self.hl) and t >= self.hl[i]:
                u = ease_out_cubic(ramp(t, self.hl[i], 0.35))
                wl = text_width(res, s_, self.size, "serif", 0.0)
                hp = paint(BLUE, 0.30 * a); hp.setBlendMode(skia.BlendMode.kMultiply)
                c.drawRect(skia.Rect.MakeLTRB(L_ - 14, yb - self.size * 0.80, L_ - 14 + (wl + 28) * u, yb + self.size * 0.26), hp)
            draw_text(c, res, s_, L_, yb, self.size, "serif", PAPER_INK, a, 0.0, "left")
        y0, y1 = self.line_y(0) - self.size * 0.85, self.line_y(len(self.lines) - 1) + self.size * 0.3
        if self.bracket_t is not None:
            v = ease_out_cubic(ramp(t, self.bracket_t, 0.4))
            if v > 0:
                bp = paint((120, 116, 108), 0.9 * a, stroke=8); bp.setStrokeCap(skia.Paint.kRound_Cap)
                xb = L_ - 60
                p = skia.Path(); p.moveTo(xb + 26, y0); p.lineTo(xb, y0); p.lineTo(xb, y1); p.lineTo(xb + 26, y1)
                c.drawPath(partial_path(p, v), bp)
        yb = y1 + 90
        k = 0
        while yb + 30 < R.bottom() - (130 if self.note else 60):
            ww = (Rr - L_) * (0.97 if k % 4 != 3 else 0.48)
            c.drawRoundRect(skia.Rect.MakeXYWH(L_, yb, ww, 22), 6, 6, gp)
            yb += 58; k += 1
        if self.note:
            sz = min(self.note_size, kit.fit(res, self.note, self.w - 240, "cond", 0.10))
            draw_text(c, res, self.note, L_, R.bottom() - 50, sz, "cond", (120, 118, 112), a, 0.10, "left")
        c.restore()


class ShareBar(Item):
    """(stage 4) One class of shares as a strip of leather (= 100%: a cream saddle stitch round it, a label in foil); at
    stitch_t a BLUE waxed thread is sewn along its first `frac` (stitches appear left to right over dur, a needle
    leading; a stitched cross-seam marks where the part ends) and the part darkens blue. (x, y) = left centre.
    ShareBar(x, y, w, h, t_in, frac, stitch_t, dur=0.8, base=CHESTNUT, hi=CHESTNUT_HI, label='', label_size=None)"""
    z = 34

    def __init__(self, x, y, w, h, t_in, frac, stitch_t, dur=0.8, base=CHESTNUT, hi=CHESTNUT_HI, label="", label_size=None,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.frac, self.stitch_t, self.dur = x, y, w, h, frac, stitch_t, dur
        self.base, self.hi, self.label = base, hi, label
        self.label_size = label_size or h * 0.42

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - self.h, self.w + 400, self.h * 2)

    def cues(self):
        return [("zip", self.stitch_t, 0.4, {"dur": self.dur})] if self.sfx else []

    def end_x(self):
        return self.x + self.w * self.frac

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x, self.y - self.h / 2, self.w, self.h)
        r = self.h * 0.16
        c.drawRoundRect(R.makeOffset(20, 32), r, r, paint((0, 0, 0), 0.35 * a, blur=22))
        _leather(c, R, r, self.base, self.hi, a, tex=0.35)
        sp = paint(FOIL_MUTE, 0.7 * a, stroke=7); sp.setPathEffect(skia.DashPathEffect.Make([30.0, 20.0], 0))
        c.drawRoundRect(R.makeInset(self.h * 0.1, self.h * 0.1), r * 0.6, r * 0.6, sp)
        u = ease_in_out(ramp(t, self.stitch_t, self.dur))
        if u > 0:
            xe = self.x + self.w * self.frac * u
            P = skia.Rect.MakeLTRB(self.x, R.top(), xe, R.bottom())
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, r, r), skia.ClipOp.kIntersect, True)
            c.drawRect(P, paint(BLUE, 0.42 * a))
            c.restore()
            st = paint(BLUE_HI, a, stroke=9); st.setStrokeCap(skia.Paint.kRound_Cap)
            sd = paint((0, 0, 0), 0.4 * a, stroke=9); sd.setStrokeCap(skia.Paint.kRound_Cap)
            pitch = 56.0
            for yy in (R.top() + self.h * 0.2, R.bottom() - self.h * 0.2):
                x_ = self.x + 40
                while x_ + 30 < xe:
                    c.drawLine(x_ + 4, yy + 6, x_ + 34, yy - 2, sd)
                    c.drawLine(x_, yy + 4, x_ + 30, yy - 4, st)
                    x_ += pitch
            if u >= 1:
                y_ = R.top() + 30
                while y_ + 30 < R.bottom() - 20:
                    c.drawLine(xe - 4, y_, xe + 4, y_ + 30, st)
                    y_ += pitch
            elif u > 0.02:
                draw_needle(c, xe + 180, R.top() + self.h * 0.2, 1.0, 0.0, 300, a, thread_to=(xe, R.top() + self.h * 0.2))
        if self.label:
            sz = min(self.label_size, kit.fit(res, self.label, self.w * 0.8, "cond", 0.05))
            draw_text(c, res, self.label, self.x + self.h * 0.35, self.y + sz * 0.36, sz, "cond", FOIL, a * _type_a(self, t), 0.05,
                      "left")


class Seats(Item):
    """(stage 4) A picture of a board: n seats seen from above (a rounded leather cushion and a back rest each) in a row;
    the first k are lit BLUE one by one from lit_t (stagger), the rest stay pale tan. (x, y) = left centre, s = a seat's
    size, gap between seats. Seats(x, y, n, k, s, t_in, lit_t, gap=None, stagger=0.15)"""
    z = 32

    def __init__(self, x, y, n, k, s, t_in, lit_t, gap=None, stagger=0.15, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.k, self.s, self.lit_t, self.stagger = x, y, n, k, s, lit_t, stagger
        self.gap = gap if gap is not None else s * 0.35

    def width(self):
        return self.n * self.s + (self.n - 1) * self.gap

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - self.s * 1.5, self.width() + 400, self.s * 3)

    def cues(self):
        return [("tap", self.lit_t, 0.35, {})] if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        s = self.s
        for i in range(self.n):
            x0 = self.x + i * (s + self.gap)
            v = ramp(t, self.lit_t + self.stagger * i, 0.25) if i < self.k else 0.0
            pop = 1.0 + 0.12 * (1 - ease_out_cubic(v)) * (v > 0)
            cx_, cy_ = x0 + s / 2, self.y + s * 0.08
            c.save(); c.translate(cx_, cy_); c.scale(pop, pop)
            back = skia.Rect.MakeXYWH(-s * 0.46, -s * 0.62, s * 0.92, s * 0.2)
            seat = skia.Rect.MakeXYWH(-s * 0.42, -s * 0.36, s * 0.84, s * 0.78)
            pale, pale_hi = (214, 190, 150), (232, 214, 182)
            col, hi = _mix(pale, BLUE, v), _mix(pale_hi, BLUE_HI, v)
            for Rr in (back, seat):
                c.drawRoundRect(Rr.makeOffset(12, 20), s * 0.12, s * 0.12, paint((0, 0, 0), 0.3 * a, blur=12))
            c.drawRoundRect(back, s * 0.08, s * 0.08, paint(_mix((150, 120, 84), BLUE_DK, v), a))
            c.drawRoundRect(seat, s * 0.14, s * 0.14, paint(col, a))
            c.drawRoundRect(seat.makeInset(s * 0.08, s * 0.08), s * 0.1, s * 0.1, paint(hi, 0.45 * a))
            c.drawRoundRect(seat, s * 0.14, s * 0.14, paint(_shade(col, 0.7), 0.8 * a, stroke=5))
            c.restore()


class StitchRow(Item):
    """(stage 4) A strip of tan leather pricked with n holes along its middle; a BLUE saddle stitch is sewn through them
    one by one at times[i] (each stitch drawn in 0.12 s, the needle and its thread leading the newest while sewing).
    (x, y) = left centre. StitchRow(x, y, w, h, n, t_in, times)"""
    z = 30

    def __init__(self, x, y, w, h, n, t_in, times, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.n, self.times = x, y, w, h, n, list(times)

    def hole(self, i):
        return self.x + self.h * 0.5 + (self.w - self.h) * i / max(1, self.n - 1), self.y

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - self.h * 2, self.w + 600, self.h * 4)

    def cues(self):
        if not self.sfx or not self.times:
            return []
        return [("zip", self.times[0], 0.35, {"dur": max(0.3, self.times[-1] - self.times[0])})]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x, self.y - self.h / 2, self.w, self.h)
        r = self.h * 0.22
        c.drawRoundRect(R.makeOffset(16, 26), r, r, paint((0, 0, 0), 0.32 * a, blur=18))
        _leather(c, R, r, HIDE, _shade(HIDE, 1.15), a, tex=0.4)
        c.drawRoundRect(R, r, r, paint(HIDE_EDGE, 0.7 * a, stroke=6))
        st = paint(BLUE, a, stroke=16); st.setStrokeCap(skia.Paint.kRound_Cap)
        sh = paint(BLUE_HI, 0.75 * a, stroke=5); sh.setStrokeCap(skia.Paint.kRound_Cap)
        sd = paint((0, 0, 0), 0.35 * a, stroke=16); sd.setStrokeCap(skia.Paint.kRound_Cap)
        newest = None
        for i in range(self.n):
            hx, hy = self.hole(i)
            c.drawLine(hx - 8, hy + 10, hx + 8, hy - 10, paint((52, 32, 18), 0.9 * a, stroke=9))
            if i == 0:
                continue
            ti = self.times[i - 1] if i - 1 < len(self.times) else None
            if ti is None or t < ti:
                continue
            u = ease_out_cubic(ramp(t, ti, 0.12))
            px, py = self.hole(i - 1)
            ex = px + 14 + (hx - 14 - px - 14) * u
            c.drawLine(px + 20, py + 8, ex + 6, py + 8, sd)
            c.drawLine(px + 14, py + 4, ex, py - 4, st)
            c.drawLine(px + 22, py - 2, ex - 6, py - 8, sh)
            if t < ti + 0.5:
                newest = (ex, py)
        if newest is not None:
            draw_needle(c, newest[0] + 200, newest[1] - 60, 0.95, -0.3, 300, a, thread_to=newest)


class SeamRun(Item):
    """(stage 4, the finale) A glow of blue light running the whole seam from arc length s0 to s1 over dur, seen from far
    away: every card passed once more; behind it the seam stays stitched brighter (a blue line size * 0.22 wide).
    SeamRun(board, s0, s1, t_in, dur, size=900)"""
    z = 97

    def __init__(self, board, s0, s1, t_in, dur, size=900, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.board, self.s0, self.s1, self.dur, self.size = board, s0, s1, dur, size

    def bounds(self, res):
        return None

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, self.dur)
        if u <= 0:
            return
        b = self.board
        head = self.s0 + (self.s1 - self.s0) * ease_in_out(u)
        lp = paint(BLUE_HI, 0.8 * self.fade(t), stroke=self.size * 0.2); lp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(_poly_path(b.path, self.s0, head, b.cum), lp)
        fade = 1.0 - ramp(t, self.t_in + self.dur, 0.8)
        if fade <= 0:
            return
        tail = max(self.s0, head - (self.s1 - self.s0) * 0.12)
        path = _poly_path(b.path, tail, head, b.cum)
        gp = paint(BLUE, 0.45 * fade, stroke=self.size * 0.9, blur=self.size * 0.5); gp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(path, gp)
        hp = paint(BLUE_HI, 0.95 * fade, stroke=self.size * 0.24); hp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(path, hp)
        hx, hy = b.point(head)
        c.drawCircle(hx, hy, self.size * 0.9, paint(BLUE_HI, 0.55 * fade, blur=self.size * 0.45))
        c.drawCircle(hx, hy, self.size * 0.28, paint((255, 255, 255), 0.9 * fade))


class CardGlow(Item):
    """(stage 4, the finale) Blue outlines glowing round some cards or tags, seen from far away (what a line is about),
    with an optional pulse at pulse_t. rects=[(x, y, w, h)] (centres). CardGlow(rects, t_in, t_out=None, width=150)"""
    z = 96

    def __init__(self, rects, t_in, t_out=None, width=150, dur=0.5, pulse_t=None, radius=120, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.rects, self.wd, self.dur, self.pulse_t, self.radius = list(rects), width, dur, pulse_t, radius

    def bounds(self, res):
        xs = [r[0] for r in self.rects]; ys = [r[1] for r in self.rects]
        return skia.Rect.MakeLTRB(min(xs) - 4000, min(ys) - 3000, max(xs) + 4000, max(ys) + 3000)

    def draw(self, c, res, t):
        a = self.fade(t) * ease_out_cubic(ramp(t, self.t_in, self.dur))
        if a <= 0:
            return
        p = 0.0
        if self.pulse_t is not None and t >= self.pulse_t:
            v = ramp(t, self.pulse_t, 1.0)
            p = math.sin(math.pi * v) if v < 1 else 0.0
        rr = self.radius
        for (x, y, w, h) in self.rects:
            R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
            c.drawRoundRect(R, rr, rr, paint(BLUE_HI, (0.12 + 0.16 * p) * a))
            c.drawRoundRect(R, rr, rr, paint(BLUE, (0.55 + 0.3 * p) * a, stroke=self.wd * (2.2 + 1.5 * p), blur=self.wd * 1.2))
            c.drawRoundRect(R, rr, rr, paint(BLUE_HI, a, stroke=self.wd))
