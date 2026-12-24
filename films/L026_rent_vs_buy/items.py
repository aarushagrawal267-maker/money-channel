"""L026_rent_vs_buy: items this film adds to the kit (films/_kit/kit.py is not edited by film stages).

The world: THE QUILT UNDER THE LAMP. One heirloom patchwork quilt seen from straight above, lying on dark oak
floorboards in a dark room, lit by one warm lamp (the spotlight): indigo, chambray, oatmeal, terracotta and dusty
ochre cotton patches (solids, calico prints, ticking stripes, gingham, polka dots, half-square triangles), seams, the
batting's soft puff and hand-quilting stitches. The story is told on STATIONS: plain cream MUSLIN BLOCKS (3800 x 1760)
pieced into the quilt, each with a faint quilted crosshatch, an inset stitch line and four cornerstones. One ROW of six
blocks per chapter (odd chapters are visited left -> right, even ones right -> left, like a sewing line). At the end of
a row a LABEL block (linen, a double stitched border) carries the chapter's payoff, EMBROIDERED at the chapter's end
(LabelMark: a needle runs across in 0.3 s and the words appear behind it); at the start of the next row a LABEL block carries the next
chapter's numeral, title and dates (LabelLit: its numeral turns marigold as the chapter starts). The PATH through the
whole film is ONE MARIGOLD THREAD: ahead of the camera it is a faint chalk line (a quilter's marking), behind the camera
it is sewn in marigold running stitches, and a silver needle leads it while the camera glides (Quilt.lit_s samples the
camera path; nothing to key by hand). Dark ink type on the muslin; ONE accent: MARIGOLD (the thread: the key figure of
a line, rings, marks, arrows, what a line reveals). The two households have their own fabrics: THE RENTER = INDIGO,
THE BUYER = TERRACOTTA.
Second motif, the film's unit: ONE BUTTON = $1,000 (a sewing button: indigo = the renter's money, terracotta = the
buyer's, horn = neutral cash; a MISSING button, an empty ring with four thread holes, = money gone for good).

Written for L026 (stage 1):
    quilt_tex()   the quilt's patchwork texture (4096 px image for 8192 world px, wraps; deterministic, built once a
                  process): 16 x 16 patches of 512 world px in ten fabrics, half-square triangles, seams, puff, quilting
    muslin_tex()  the stations' cream muslin (1024 px tile: weave, slubs)
    floor_tex()   the oak floorboards around the quilt (1024 px tile)
    Quilt         the board: the floor, the quilt (texture, binding, the sewn-in legend label), the THREAD (chalk ahead,
                  marigold stitches behind the camera, the needle at its head), the station blocks, the LABEL blocks
                  (J: numeral / title / sub; U: empty linen until LabelMark). base(c, res, rect, t) redraws the plain
                  board inside a world rect (caption mask, veils). lit_s(t), point(s), project(x, y)
    BoardBand     the caption mask: the plain board over the bottom of the frame
    Veil          lets an old cluster sink back into its block (the plain board drawn over a world rect at `strength`)
    Tack          a needle strike on a label block: a marigold flash ring and a small shake (sound "stamp")
    LabelMark     the chapter's payoff embroidered into its U label (kicker, line, accent line) at t_in: a needle runs
                  left -> right and the words appear behind it
    LabelLit      a J label's numeral turns marigold and a knot of thread is tied (the next chapter starts)
    draw_button / ButtonGrid   the unit: ONE BUTTON = $1,000. fills=[(t, lo, hi, style, dur)] restyle button ranges in
                  order ('renter' indigo, 'buyer' terracotta, 'horn' neutral, 'lit' marigold, 'missing' an empty ring
                  with thread holes = gone, 'ghost' a chalk outline waiting, 'dim'); hi may be fractional (97.04: the
                  98th button is cut to 0.04 of its width). cell_xy(i), width(), height()
    House         a patchwork HOUSE BLOCK (the classic quilt block): roof, chimney, wall in the household's fabric,
                  windows that glow marigold when lit (lit_t), a door; key=True adds a brass key (the buyer)
    Strip         a strip of fabric for an amount on one honest scale (a stitched bar that sews on from one side),
                  parts=[(frac0, frac1, rgb, t)] restyle pieces of it; label / value
    StitchRun     a run of n stitches (each one = a unit: a year, a payment) chalked in from t_in, sewn in marigold
                  from sew_t over dur (left -> right); stitch_xy(i)
    Patch         a framed patch for a photo: a muslin border with a stitch line under a Print (z below the print)
    Check, Ping   a drawn tick mark (Bebas Neue has no check glyph); a marigold pulse from a point
Written for L026 (stage 2, chapters II-III):
    draw_fabric / draw_ghost   one piece of fabric in a rect (Strip's look: shadow, print, seam, inset stitch) / a chalk
                  outline waiting for one
    Piece         a fabric piece for one amount on one scale: sews on from the left, or FLIES in from src=(l, t, r, b)
                  (a month-patch lifted onto the bill); ghost_t (its chalk slot), outline_t (marigold frame), src_from
                  (lies loose at src, then slides into place)
    MonthGrid     n patches (cols a row): a year cut into 12 month-patches, or 12 payments; lift_t / lift (patches that
                  fly out leave their chalk outline); splits=[f_i] + split_a / split_b (interest grey | principal)
    StitchGrid    cols x rows stitches (one = a payment): chalked, sewn in marigold column by column with a needle
    SplitColumns  a row of tall year-patches, each split grey (top) / terracotta (bottom) by shares[i]; fills year by
                  year; mark=(i, t) frames one in marigold; col_x(i), split_y(i)
    Glint         a band of lamp light sweeping a rect (screen blend)
    Sampler       a linen sampler tag with a cross-stitch border (its words are LitTxt items)
    ValueSquare   the home as 10 x 10 patches (one patch = 1%); lit_frac of the last patch turns marigold at lit_t
    MendPatch     a marigold repair patch sewn onto something (a running stitch round it, the needle leading)
    Door          a quilt door block (linen frame, fabric door, panels, knob); from lit_t it opens a lit crack
    Loop          a thread loop that is a rounded rectangle with its own corner radii (where an ellipse would cross text)
    draw_button   new styles 'gone' ('missing' drawn stronger) and 'lost' (gone, its ring marigold: never earned)
Written for L026 (stage 3, chapters IV-V):
    draw_thread   a thick embroidery thread along a polyline (cream halo so it reads on patchwork, floss, highlight)
    PatchDoor     a quilt door whose leaf is the home as cols x rows patches (one patch = 1% of the price), a lintel and a
                  doorstep; cuts=[(t, lo, hi, style, dur)] 'mark' (marigold dashed) / 'lit' / 'hole' (cut out = gone)
    RaceThreads   THE RACE sewn across a whole row: the renter's thread kept LEVEL, the buyer's at y_r - k * lead[year]
                  (the true gap, one scale), one stitch a year, sewn up to keys=[(t, year)] with a needle at each head;
                  a chalk level line and yearly ticks wait ahead. xy(year), level_xy(year), head(t), yb(year)
    XStitch       a marigold cross-stitch X (two strokes of floss and a knot) where two threads cross
    SewnCurve     a polyline sewn as a thread (or running stitches with dash=) from sew_t over dur, needle at the head
    Wedge         the area between two polylines, revealed left -> right (equity between value and loan)
    YearBars      a row of thin fabric bars, one a year, growing in turn (chalk outlines first)
    Pocket        a fabric pocket / envelope sewn onto a block (part 'front' / 'back'; kind 'envelope'; sewn_t = sewn shut)
    ButtonDrop    buttons dropping one by one into slots (a pocket); out_t lifts them out again (spent: missing rings)
    VBracket      a vertical bracket between two points (the gap between two threads measured)
    HeadGap       a dashed marigold bracket between two RaceThreads that rides behind the sewing head (the gap closing)
Written for L026 (stage 4, chapter VI and the finale):
    Pin           a dressmaker's pin (steel shaft, marigold glass head) dropped into a tape at a value (6C's years tape)
    Dial          a sewing-machine dial: knurled rim, ticks, a chalk marker at this film's setting, a pointer that turns
                  to the new setting and a centre value that swaps (never rolls) (6D's other dials)
    ThreadRun     the finale: a glow of marigold light running the whole sewn thread, a needle at its head; the thread
                  stays lit behind it (seen from far away)
    BlockGlow     the finale: marigold outlines glowing round some of the quilt's blocks (seen from far away)
Copied from films/L025_credit_cards_business/items.py (via L024 / L023), recoloured through the constants below:
    Strike, Rule, Arrow, Block, Bracket, Marker, LitTxt, Ring.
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

# ---------------------------------------------------------------- colours (the quilt under the lamp)
FLOOR = (44, 33, 25)               # dark oak floorboards around the quilt (the end screen's right side)
FLOOR_HI = (46, 35, 27)
MUSLIN = (238, 229, 209)           # a station block: plain cream muslin
MUSLIN_DK = (214, 202, 178)
LINEN = (222, 208, 180)            # a label block: oatmeal linen
LINEN_DK = (190, 174, 144)
INDIGO = (44, 70, 132)             # THE RENTER's fabric (and buttons)
INDIGO_DK = (28, 44, 86)
INDIGO_HI = (96, 124, 182)
TERRA = (176, 80, 50)              # THE BUYER's fabric (and buttons)
TERRA_DK = (118, 50, 32)
TERRA_HI = (214, 128, 92)
HORN = (128, 92, 60)               # neutral cash: horn buttons
HORN_HI = (176, 136, 96)
HORN_DK = (78, 54, 34)
BRASS = (196, 156, 82)             # the buyer's key, the needle's eye
STEEL = (206, 210, 214)            # the needle
INK = (34, 36, 50)                 # type on muslin (dark navy-charcoal)
MUTE = (112, 100, 86)              # notes, sources, small labels (warm grey-brown)
GHOST = (176, 164, 142)            # chalk skeletons, empty slots, unlit things (on muslin)
CHALK = (236, 232, 222)            # the quilter's chalk line ahead of the camera
ACCENT = (232, 156, 24)            # THE accent: MARIGOLD thread (fills, rings, stitches, glows)
ACCENT_DEEP = (180, 104, 0)        # marigold as TYPE on muslin
ACCENT_HI = (255, 214, 120)
GONE = (150, 144, 136)             # money gone for good (grey cotton)
THREAD_CREAM = (232, 222, 200)     # the hand-quilting thread on the patchwork
PAPER = (244, 240, 230)
PAPER_INK = (30, 32, 36)
RENTER_RGB, BUYER_RGB = INDIGO, TERRA

# ---------------------------------------------------------------- geometry (world px; 4K px at zoom 1)
ZONE_W, ZONE_H = 3800, 1760        # a station block (its content box 3600 x 1600 sits inside it)
CX, RY = 5400.0, 2700.0            # station pitch along a row, row pitch (chapter to chapter)
NCOL, NROW = 6, 6                  # six stations a row, six rows (chapters)
LABEL_W, LABEL_H = 3400, 1500      # a label block (U payoff / J title)
X_LEFT, X_RIGHT = -CX, NCOL * CX   # the two label columns (J1 / U2 / J3 / U4 / J5 / U6 left; U1 / J2 / ... right)
QUILT_R = 160.0                    # the quilt's corner radius
BIND = 150.0                       # the binding strip round the quilt's edge
TEX_N, TEX_W = 4096, 8192.0        # quilt texture image px, world px it covers
PATCH = 512.0                      # one patch, world px
THREAD_W = 22.0                    # the path's thread width (world px)
_TEX = {}


def _rgba_img(arr):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()


def _periodic_noise(n, sigma, seed):
    """Smooth tileable noise (n x n), unit variance (from L022 / L024 / L025)."""
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((n, n)))
    k = np.fft.fftfreq(n)
    kx, ky = np.meshgrid(k, k)
    f *= np.exp(-(kx ** 2 + ky ** 2) * (2 * math.pi * sigma) ** 2 / 2)
    out = np.real(np.fft.ifft2(f))
    return (out - out.mean()) / (out.std() + 1e-9)


def _tile(c, img, rect, tile, p, off=(0.0, 0.0)):
    """Tile an image over a world rect with drawImageRect (no shader: fast at every zoom; mipmapped)."""
    n = img.width()
    src = skia.Rect.MakeLTRB(0, 0, n, n)
    ox, oy = off
    x0 = math.floor((rect.left() - ox) / tile) * tile + ox
    y0 = math.floor((rect.top() - oy) / tile) * tile + oy
    y = y0
    while y < rect.bottom():
        x = x0
        while x < rect.right():
            c.drawImageRect(img, src, skia.Rect.MakeXYWH(x, y, tile + 0.6, tile + 0.6), SAMPLING, p,
                            skia.Canvas.kStrict_SrcRectConstraint)
            x += tile
        y += tile


def _hash(i):
    return (math.sin(i * 12.9898 + 78.233) * 43758.5453) % 1.0


def _mix(a, b, u):
    return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))


def _shade(rgb, k):
    return tuple(int(clamp(v * k, 0, 255)) for v in rgb)


# ---------------------------------------------------------------- textures

FABRICS = [   # (kind, base, ink, weight) muted cotton prints, lamp-lit
    ("solid", (40, 52, 90), None, 1.0),
    ("calico", (50, 68, 112), (196, 186, 158), 1.4),
    ("chambray", (86, 106, 140), (120, 140, 172), 1.2),
    ("ticking", (206, 194, 168), (60, 76, 118), 1.0),
    ("solid", (148, 74, 52), None, 0.6),
    ("calico", (166, 88, 62), (226, 198, 160), 0.8),
    ("gingham", (176, 146, 96), (226, 214, 188), 0.5),
    ("dots", (116, 58, 42), (222, 204, 176), 0.6),
    ("calico", (204, 190, 162), (62, 78, 122), 1.3),
    ("solid", (72, 58, 48), None, 0.5),
    ("dots", (40, 54, 92), (206, 196, 170), 0.8),
    ("ticking", (192, 176, 146), (140, 70, 50), 0.5),
]


def _fabric(c, rng, kind, base, ink, rect_path, bbox):
    """Fill one patch shape with a fabric (skia, in texture px)."""
    x0, y0, x1, y1 = bbox
    c.save(); c.clipPath(rect_path, skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(base, 1.0))
    if kind == "calico":
        n = int((x1 - x0) * (y1 - y0) / 520)
        for _ in range(n):
            fx, fy = x0 + rng.random() * (x1 - x0), y0 + rng.random() * (y1 - y0)
            r = 2.2 + rng.random() * 2.6
            rot = rng.random() * 6.28
            for k in range(5):
                a = rot + k * 1.2566
                c.drawCircle(fx + math.cos(a) * r * 1.25, fy + math.sin(a) * r * 1.25, r * 0.78, paint(ink, 0.78))
            c.drawCircle(fx, fy, r * 0.55, paint(_shade(base, 0.7), 0.9))
            if rng.random() < 0.4:
                c.drawCircle(fx + r * 3.2, fy - r * 1.4, r * 0.5, paint(ink, 0.6))
    elif kind == "chambray":
        for _ in range(int((x1 - x0) * (y1 - y0) / 90)):
            fx, fy = x0 + rng.random() * (x1 - x0), y0 + rng.random() * (y1 - y0)
            c.drawLine(fx, fy, fx + 2 + rng.random() * 5, fy, paint(ink, 0.35 * rng.random(), stroke=1.2))
    elif kind == "ticking":
        x = x0 - 40
        while x < x1 + 40:
            c.drawRect(skia.Rect.MakeLTRB(x, y0, x + 5, y1), paint(ink, 0.85))
            c.drawRect(skia.Rect.MakeLTRB(x + 9, y0, x + 11, y1), paint(ink, 0.6))
            x += 30
    elif kind == "gingham":
        s = 22
        x = x0 - 50
        while x < x1 + 50:
            c.drawRect(skia.Rect.MakeLTRB(x, y0, x + s / 2, y1), paint(ink, 0.42))
            x += s
        y = y0 - 50
        while y < y1 + 50:
            c.drawRect(skia.Rect.MakeLTRB(x0, y, x1, y + s / 2), paint(ink, 0.42))
            y += s
    elif kind == "dots":
        s = 26
        j = 0
        y = y0 + 6
        while y < y1 + s:
            x = x0 + (s / 2 if j % 2 else 0) + 4
            while x < x1 + s:
                c.drawCircle(x, y, 3.6, paint(ink, 0.85))
                x += s
            y += s * 0.86; j += 1
    c.restore()


def quilt_tex():
    """The quilt's patchwork: one 4096 px image covering 8192 world px (16 x 16 patches of 256 px) that WRAPS, so tiling
    shows no seams. Ten muted cotton fabrics (solids, calico, chambray, ticking, gingham, polka dots), a third of the
    patches half-square triangles, a few four-patches; seams, the batting's puff (each patch lighter in the middle),
    and hand-quilting: an echo line of cream stitches inside every patch. Deterministic."""
    if "quilt" in _TEX:
        return _TEX["quilt"]
    n = TEX_N
    P = n // 16
    rng = np.random.default_rng(2026)
    surf = skia.Surface(n, n)
    c = surf.getCanvas()
    c.clear(skia.Color(60, 60, 60, 255))
    w = np.array([f[3] for f in FABRICS]); w = w / w.sum()

    def pick(prev=None):
        while True:
            k = int(rng.choice(len(FABRICS), p=w))
            if k != prev:
                return k
    grid = {}
    for j in range(16):
        for i in range(16):
            x0, y0 = i * P, j * P
            x1, y1 = x0 + P, y0 + P
            r = rng.random()
            if r < 0.34:                                     # half-square triangle
                a, b = pick(), None
                b = pick(a)
                d = rng.random() < 0.5
                t1, t2 = skia.Path(), skia.Path()
                if d:
                    t1.moveTo(x0, y0); t1.lineTo(x1, y0); t1.lineTo(x0, y1); t1.close()
                    t2.moveTo(x1, y0); t2.lineTo(x1, y1); t2.lineTo(x0, y1); t2.close()
                else:
                    t1.moveTo(x0, y0); t1.lineTo(x1, y1); t1.lineTo(x0, y1); t1.close()
                    t2.moveTo(x0, y0); t2.lineTo(x1, y0); t2.lineTo(x1, y1); t2.close()
                for kk, path in ((a, t1), (b, t2)):
                    f = FABRICS[kk]; _fabric(c, rng, f[0], f[1], f[2], path, (x0, y0, x1, y1))
                grid[(i, j)] = ("hst", d)
            elif r < 0.44:                                   # four-patch
                h = P / 2
                ks = [pick(), None]
                ks[1] = pick(ks[0])
                for q, (qx, qy) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
                    kk = ks[(qx + qy) % 2]
                    path = skia.Path(); path.addRect(skia.Rect.MakeXYWH(x0 + qx * h, y0 + qy * h, h, h))
                    f = FABRICS[kk]; _fabric(c, rng, f[0], f[1], f[2], path, (x0 + qx * h, y0 + qy * h, x0 + qx * h + h, y0 + qy * h + h))
                grid[(i, j)] = ("four", None)
            else:
                kk = pick()
                path = skia.Path(); path.addRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
                f = FABRICS[kk]; _fabric(c, rng, f[0], f[1], f[2], path, (x0, y0, x1, y1))
                grid[(i, j)] = ("solid", None)
    # the batting's puff: each patch lighter in the middle, darker at the seams
    for j in range(16):
        for i in range(16):
            x0, y0 = i * P, j * P
            g = skia.GradientShader.MakeRadial(skia.Point(x0 + P / 2, y0 + P / 2), P * 0.74,
                                               [color((255, 248, 230), 0.10), color((0, 0, 0), 0.0), color((0, 0, 0), 0.30)],
                                               [0.0, 0.55, 1.0])
            gp = skia.Paint(); gp.setShader(g)
            c.drawRect(skia.Rect.MakeXYWH(x0, y0, P, P), gp)
    # seams (a dark line with a lit edge) and the hand quilting (an echo line of cream stitches inside each patch)
    sp = paint((14, 10, 8), 0.55, stroke=3.2)
    hp = paint((255, 246, 226), 0.10, stroke=1.6)
    for k in range(17):
        c.drawLine(k * P, 0, k * P, n, sp); c.drawLine(0, k * P, n, k * P, sp)
        c.drawLine(k * P + 2.5, 0, k * P + 2.5, n, hp); c.drawLine(0, k * P + 2.5, n, k * P + 2.5, hp)
    qp = paint(THREAD_CREAM, 0.62, stroke=2.4); qp.setPathEffect(skia.DashPathEffect.Make([9.0, 7.0], 0))
    qs = paint((0, 0, 0), 0.25, stroke=2.4); qs.setPathEffect(skia.DashPathEffect.Make([9.0, 7.0], 0))
    for (i, j), (kind, d) in grid.items():
        x0, y0 = i * P, j * P
        if kind == "hst":
            p = skia.Path()
            if d:
                p.moveTo(x0 + P, y0); p.lineTo(x0, y0 + P)
            else:
                p.moveTo(x0, y0); p.lineTo(x0 + P, y0 + P)
            c.drawPath(p, paint((14, 10, 8), 0.45, stroke=2.6))
        if kind == "four":
            c.drawLine(x0 + P / 2, y0, x0 + P / 2, y0 + P, paint((14, 10, 8), 0.45, stroke=2.6))
            c.drawLine(x0, y0 + P / 2, x0 + P, y0 + P / 2, paint((14, 10, 8), 0.45, stroke=2.6))
        ins = 26
        r_ = skia.Rect.MakeXYWH(x0 + ins, y0 + ins, P - 2 * ins, P - 2 * ins)
        c.save(); c.translate(1.2, 1.6); c.drawRect(r_, qs); c.restore()
        c.drawRect(r_, qp)
    arr = surf.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)
    # a fine cotton weave + tileable mottling over everything
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    weave = (np.sin(xx * (2 * math.pi / 3.0)) * np.sin(yy * (2 * math.pi / 3.0))) * 0.5
    del yy, xx
    nz = np.kron(_periodic_noise(n // 4, 7, 21), np.ones((4, 4), np.float32))
    shade = (1.0 + 0.028 * weave + 0.045 * nz)[..., None]
    out = np.clip(arr[..., :3].astype(np.float32) * shade, 0, 255).astype(np.uint8)
    out = np.dstack([out, np.full((n, n), 255, np.uint8)])
    img = _rgba_img(out)
    _TEX["quilt"] = img
    return img


def muslin_tex():
    """1024 px tile of cream muslin (weave, slubs, soft mottling), tiled over the station blocks."""
    if "muslin" not in _TEX:
        n = 1024
        rng = np.random.default_rng(7)
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        weave = np.sin(xx * (2 * math.pi / 4.0)) * np.sin(yy * (2 * math.pi / 4.0)) * 0.5
        slub = _periodic_noise(n, 1.2, 3)
        slub_h = np.clip(np.abs(np.repeat(_periodic_noise(n, 3.0, 4)[:, :1], n, 1)) - 1.6, 0, 2) * 0.6
        mott = _periodic_noise(n, 40, 5)
        v = 1.0 + 0.018 * weave + 0.014 * slub - 0.035 * slub_h + 0.022 * mott + rng.standard_normal((n, n)) * 0.006
        base = np.array(MUSLIN, np.float32)
        arr = np.clip(base[None, None, :] * v[..., None], 0, 255).astype(np.uint8)
        _TEX["muslin"] = _rgba_img(np.dstack([arr, np.full((n, n), 255, np.uint8)]))
    return _TEX["muslin"]


def linen_tex():
    """1024 px tile of oatmeal linen (coarser weave), for the label blocks."""
    if "linen" not in _TEX:
        n = 1024
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        weave = np.sin(xx * (2 * math.pi / 6.0)) * np.sin(yy * (2 * math.pi / 6.0)) * 0.5
        sl = _periodic_noise(n, 1.0, 13)
        lines = np.repeat(_periodic_noise(n, 2.0, 14)[:, :1], n, 1) * 0.5 + np.repeat(_periodic_noise(n, 2.0, 15)[:1, :], n, 0) * 0.5
        mott = _periodic_noise(n, 50, 16)
        v = 1.0 + 0.04 * weave + 0.02 * sl + 0.03 * lines + 0.025 * mott
        base = np.array(LINEN, np.float32)
        arr = np.clip(base[None, None, :] * v[..., None], 0, 255).astype(np.uint8)
        _TEX["linen"] = _rgba_img(np.dstack([arr, np.full((n, n), 255, np.uint8)]))
    return _TEX["linen"]


def floor_tex():
    """1024 px tile of dark oak floorboards (4 boards, grain streaks, joints), for the floor around the quilt."""
    if "floor" not in _TEX:
        n = 1024
        rng = np.random.default_rng(9)
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        board = (yy // (n / 4)).astype(int)
        grain = np.zeros((n, n), np.float32)
        for b in range(4):
            g = _periodic_noise(n, 1.5, 40 + b)
            m = board == b
            stretched = np.repeat(_periodic_noise(n, 2.5, 50 + b)[::8, :], 8, axis=0)
            grain[m] = (0.6 * stretched + 0.25 * g)[m] + (rng.random() - 0.5) * 0.8
        joint = (np.abs((yy % (n / 4)) - 0) < 3).astype(np.float32)
        v = 1.0 + 0.10 * grain - 0.55 * joint
        base = np.array(FLOOR, np.float32)
        arr = np.clip(base[None, None, :] * v[..., None], 0, 255).astype(np.uint8)
        _TEX["floor"] = _rgba_img(np.dstack([arr, np.full((n, n), 255, np.uint8)]))
    return _TEX["floor"]


# ====================================================================== path helpers

def _poly_len(pts):
    cum = [0.0]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        cum.append(cum[-1] + math.hypot(x1 - x0, y1 - y0))
    return cum


def _poly_point(pts, cum, s):
    s = clamp(s, 0.0, cum[-1])
    for i in range(len(pts) - 1):
        if s <= cum[i + 1] or i == len(pts) - 2:
            seg = cum[i + 1] - cum[i] or 1.0
            u = (s - cum[i]) / seg
            return pts[i][0] + (pts[i + 1][0] - pts[i][0]) * u, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * u
    return pts[-1]


def _poly_dir(pts, cum, s):
    s = clamp(s, 0.0, cum[-1])
    for i in range(len(pts) - 1):
        if s <= cum[i + 1] or i == len(pts) - 2:
            dx, dy = pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]
            L_ = math.hypot(dx, dy) or 1.0
            return dx / L_, dy / L_
    return 1.0, 0.0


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


def draw_stitches(c, path, a, width=THREAD_W, rgb=ACCENT, on=74.0, off=40.0, phase=0.0, shadow=True):
    """A run of hand stitches along a path: dashes of thread with a soft shadow and a bright core."""
    if a <= 0:
        return
    if shadow:
        sh = paint((0, 0, 0), 0.35 * a, stroke=width * 1.15); sh.setStrokeCap(skia.Paint.kRound_Cap)
        sh.setPathEffect(skia.DashPathEffect.Make([on, off], phase))
        c.save(); c.translate(width * 0.35, width * 0.5); c.drawPath(path, sh); c.restore()
    p = paint(rgb, a, stroke=width); p.setStrokeCap(skia.Paint.kRound_Cap)
    p.setPathEffect(skia.DashPathEffect.Make([on, off], phase))
    c.drawPath(path, p)
    hi = paint(ACCENT_HI if rgb == ACCENT else _shade(rgb, 1.35), 0.55 * a, stroke=width * 0.32)
    hi.setStrokeCap(skia.Paint.kRound_Cap); hi.setPathEffect(skia.DashPathEffect.Make([on, off], phase))
    c.save(); c.translate(-width * 0.12, -width * 0.16); c.drawPath(path, hi); c.restore()


def draw_needle(c, x, y, dx, dy, a, L=520.0):
    """A silver sewing needle pointing along (dx, dy), its tip at (x, y), its eye trailing."""
    if a <= 0:
        return
    ang = math.degrees(math.atan2(dy, dx))
    c.save(); c.translate(x, y); c.rotate(ang)
    c.drawRoundRect(skia.Rect.MakeXYWH(-L + 30, -9 + 20, L, 18), 9, 9, paint((0, 0, 0), 0.35 * a, blur=10))
    p = skia.Path(); p.moveTo(0, 0); p.lineTo(-L * 0.18, -10); p.lineTo(-L, -12); p.lineTo(-L, 12); p.lineTo(-L * 0.18, 10); p.close()
    g = skia.GradientShader.MakeLinear([skia.Point(0, -12), skia.Point(0, 12)],
                                       [color((250, 252, 255), a), color(STEEL, a), color((120, 126, 134), a)], [0.0, 0.45, 1.0])
    np_ = skia.Paint(AntiAlias=True); np_.setShader(g)
    c.drawPath(p, np_)
    c.drawRoundRect(skia.Rect.MakeXYWH(-L + 30, -4, 90, 8), 4, 4, paint((40, 40, 46), a))
    c.restore()


# ====================================================================== the board

class Quilt(Item):
    """THE QUILT UNDER THE LAMP, the whole world: the floorboards, the quilt (patchwork texture, binding, the sewn-in
    legend label), the THREAD (the path through every station: a chalk line ahead of the camera, marigold running
    stitches behind it, a needle at its head while the camera glides), the station blocks (muslin), the U label blocks
    (empty linen until LabelMark embroiders them) and the J label blocks (numeral, title, dates; LabelLit lights them).
    Quilt(zones=[(x, y, label)], ulabels=[(x, y, label)], jlabels=[(x, y, numeral, title, sub, label)], path=[(x, y)],
          extent=(l, t, r, b), legend="...")
    Set .film = film (scene.py does) for the sewn thread. base(c, res, rect, t) draws the plain board inside rect."""
    z = -90

    def __init__(self, zones, ulabels, jlabels, path, extent, legend=""):
        super().__init__(-1.0, None, None, False)
        self.zones, self.ulabels, self.jlabels, self.path, self.extent, self.legend = zones, ulabels, jlabels, path, extent, legend
        self.cum = _poly_len(path)
        self.film = None
        self._ts = self._s = None
        l, t, r, b = extent
        self.rect = skia.Rect.MakeLTRB(l, t, r, b)
        self.rrect = skia.RRect.MakeRectXY(self.rect, QUILT_R, QUILT_R)
        pb = skia.Rect.MakeLTRB(min(p[0] for p in path) - 600, min(p[1] for p in path) - 600,
                                max(p[0] for p in path) + 600, max(p[1] for p in path) + 600)
        self.path_bb = pb

    # ---------------------------------------------------------------- the thread as a path
    def point(self, s):
        return _poly_point(self.path, self.cum, s)

    def direction(self, s):
        return _poly_dir(self.path, self.cum, s)

    def project(self, x, y):
        """arc length of the path point nearest to (x, y)"""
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
        """How far the thread has been sewn at t: the camera's progress (its nearest path point, never going back).
        Sampled once per process from the camera path, every 0.05 s."""
        if self.film is None:
            return 0.0
        if self._ts is None:
            f = self.film
            ts = np.arange(-0.5, f.duration + 0.55, 0.05)
            s = np.array([self.project(*f.camera(max(0.0, float(tt)))[:2]) for tt in ts])
            self._ts, self._s = ts, np.maximum.accumulate(s)
        return float(np.interp(t, self._ts, self._s))

    # ---------------------------------------------------------------- drawing
    def bounds(self, res):
        return None

    def draw(self, c, res, t):
        self.base(c, res, res.view, t)

    def base(self, c, res, rect, t=None, shadow=True):
        k = res.screen_scale
        if not self.rect.contains(rect):
            c.drawRect(rect, paint(FLOOR, 1.0))
            _tile(c, floor_tex(), rect, 2600.0, skia.Paint())
            if shadow:
                c.drawRRect(skia.RRect.MakeRectXY(self.rect.makeOffset(70, 120), QUILT_R, QUILT_R),
                            paint((0, 0, 0), 0.6, blur=220))
        if not skia.Rect.Intersects(rect, self.rect):
            return
        c.save()
        c.clipRRect(self.rrect, skia.ClipOp.kIntersect, True)
        r2 = skia.Rect.MakeLTRB(max(rect.left(), self.rect.left()), max(rect.top(), self.rect.top()),
                                min(rect.right(), self.rect.right()), min(rect.bottom(), self.rect.bottom()))
        _tile(c, quilt_tex(), r2, TEX_W, skia.Paint(), off=(self.rect.left(), self.rect.top()))
        self._thread(c, res, r2, t, k)
        for (zx, zy, lab) in self.zones:
            if skia.Rect.Intersects(r2, skia.Rect.MakeXYWH(zx - ZONE_W / 2 - 500, zy - ZONE_H / 2 - 500, ZONE_W + 1000, ZONE_H + 1000)):
                self._block(c, res, zx, zy, k)
        for (ux, uy, lab) in self.ulabels:
            if skia.Rect.Intersects(r2, skia.Rect.MakeXYWH(ux - LABEL_W / 2 - 400, uy - LABEL_H / 2 - 400, LABEL_W + 800, LABEL_H + 800)):
                self._label(c, res, ux, uy, k)
        for jl in self.jlabels:
            jx, jy = jl[0], jl[1]
            if skia.Rect.Intersects(r2, skia.Rect.MakeXYWH(jx - LABEL_W / 2 - 400, jy - LABEL_H / 2 - 400, LABEL_W + 800, LABEL_H + 800)):
                self._label(c, res, jx, jy, k)
                self._jtitle(c, res, *jl)
        self._edge(c, res, r2, k)
        c.restore()

    def _thread(self, c, res, r2, t, k):
        grow = r2.makeOutset(800, 800)
        if not skia.Rect.Intersects(grow, self.path_bb):
            return
        w = max(THREAD_W, 1.4 / max(k, 1e-6))
        lit = self.lit_s(t) if (t is not None and self.film is not None) else 0.0
        # ahead: the quilter's chalk line (thin, dashed, pale)
        cp = paint(CHALK, 0.42, stroke=max(8.0, w * 0.42)); cp.setPathEffect(skia.DashPathEffect.Make([36.0, 30.0], 0))
        c.drawPath(_poly_path(self.path, lit, None, self.cum), cp)
        if lit <= 1:
            return
        # behind: marigold running stitches
        draw_stitches(c, _poly_path(self.path, 0.0, lit, self.cum), 1.0, w, ACCENT, on=max(74.0, w * 3.3), off=max(40.0, w * 1.8))
        # the needle leads the thread while the camera glides
        v = lit - self.lit_s(t - 0.3)
        if v > 60:
            a = clamp((v - 60) / 400.0)
            hx, hy = self.point(lit)
            dx, dy = self.direction(lit)
            draw_needle(c, hx + dx * 420, hy + dy * 420, dx, dy, a, L=max(520.0, w * 24))
            c.drawLine(hx, hy, hx + dx * 120, hy + dy * 120, paint(ACCENT, a, stroke=w * 0.6))

    def _block(self, c, res, zx, zy, k):
        R = skia.Rect.MakeXYWH(zx - ZONE_W / 2, zy - ZONE_H / 2, ZONE_W, ZONE_H)
        # sashing cornerstones (small terracotta / indigo squares at the corners)
        cs = 230
        for (cx_, cy_, rgb) in ((R.left(), R.top(), TERRA_DK), (R.right(), R.top(), INDIGO_DK),
                                (R.left(), R.bottom(), INDIGO_DK), (R.right(), R.bottom(), TERRA_DK)):
            c.drawRect(skia.Rect.MakeXYWH(cx_ - cs / 2, cy_ - cs / 2, cs, cs), paint(rgb, 1.0))
        c.drawRect(R.makeOffset(24, 40), paint((0, 0, 0), 0.45, blur=40))
        c.save(); c.clipRect(R, skia.ClipOp.kIntersect, True)
        _tile(c, muslin_tex(), R, 1500.0, skia.Paint(), off=(R.left(), R.top()))
        # the faint quilted crosshatch (stitches) and the batting's puff between them
        qp = paint(MUSLIN_DK, 0.55, stroke=max(5.0, 0.7 / max(k, 1e-6))); qp.setPathEffect(skia.DashPathEffect.Make([26.0, 20.0], 0))
        sp_ = 440.0
        d0 = -ZONE_H
        while d0 < ZONE_W + ZONE_H:
            c.drawLine(R.left() + d0, R.top(), R.left() + d0 + ZONE_H, R.bottom(), qp)
            c.drawLine(R.left() + d0, R.bottom(), R.left() + d0 + ZONE_H, R.top(), qp)
            d0 += sp_
        g = skia.GradientShader.MakeRadial(skia.Point(zx, zy), ZONE_W * 0.62,
                                           [color((255, 252, 240), 0.10), color((0, 0, 0), 0.0), color((40, 26, 10), 0.16)],
                                           [0.0, 0.6, 1.0])
        gp = skia.Paint(); gp.setShader(g); c.drawRect(R, gp)
        c.restore()
        # seam round the block and an inset hand-quilting line
        c.drawRect(R, paint((20, 14, 10), 0.6, stroke=max(6.0, 0.8 / max(k, 1e-6))))
        ip = paint(MUSLIN_DK, 0.95, stroke=max(7.0, 0.8 / max(k, 1e-6))); ip.setPathEffect(skia.DashPathEffect.Make([30.0, 22.0], 0))
        c.drawRect(R.makeInset(70, 70), ip)

    def _label(self, c, res, x, y, k):
        R = skia.Rect.MakeXYWH(x - LABEL_W / 2, y - LABEL_H / 2, LABEL_W, LABEL_H)
        c.drawRoundRect(R.makeOffset(26, 44), 30, 30, paint((0, 0, 0), 0.5, blur=46))
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(R, 30, 30), skia.ClipOp.kIntersect, True)
        _tile(c, linen_tex(), R, 1300.0, skia.Paint(), off=(R.left(), R.top()))
        g = skia.GradientShader.MakeRadial(skia.Point(x, y), LABEL_W * 0.6,
                                           [color((255, 250, 236), 0.10), color((0, 0, 0), 0.0), color((40, 26, 10), 0.22)], [0.0, 0.6, 1.0])
        gp = skia.Paint(); gp.setShader(g); c.drawRect(R, gp)
        c.restore()
        sw = max(9.0, 1.0 / max(k, 1e-6))
        op = paint(ACCENT_DEEP, 0.9, stroke=sw * 1.3); op.setPathEffect(skia.DashPathEffect.Make([34.0, 22.0], 0))
        c.drawRoundRect(R.makeInset(55, 55), 22, 22, op)
        ip = paint(INDIGO, 0.75, stroke=sw); ip.setPathEffect(skia.DashPathEffect.Make([24.0, 18.0], 0))
        c.drawRoundRect(R.makeInset(110, 110), 16, 16, ip)

    def _jtitle(self, c, res, x, y, numeral, title, sub, lab):
        R = skia.Rect.MakeXYWH(x - LABEL_W / 2, y - LABEL_H / 2, LABEL_W, LABEL_H)
        draw_text(c, res, numeral, R.left() + 260, y + 210, 600, "cond", INK, 0.92, 0.02, "left")
        nx = R.left() + 260 + text_width(res, numeral, 600, "cond", 0.02) + 170
        tsz = min(250, kit.fit(res, title, R.right() - 230 - nx, "cond", 0.04))
        draw_text(c, res, title, nx, y + 20, tsz, "cond", INK, 0.95, 0.04, "left")
        ssz = min(110, kit.fit(res, sub, R.right() - 230 - nx, "cond", 0.08))
        draw_text(c, res, sub, nx, y + 200, ssz, "cond", MUTE, 0.95, 0.08, "left")

    def _edge(self, c, res, r2, k):
        l, t, r, b = self.extent
        # the binding: an indigo strip round the edge with its stitch line
        bw = BIND
        p = paint(INDIGO_DK, 1.0, stroke=bw * 2)
        c.drawRRect(self.rrect, p)
        g = paint((255, 255, 255), 0.06, stroke=bw * 0.5)
        c.drawRRect(skia.RRect.MakeRectXY(self.rect.makeInset(bw * 0.55, bw * 0.55), QUILT_R, QUILT_R), g)
        sp = paint(THREAD_CREAM, 0.6, stroke=max(6.0, 0.8 / max(k, 1e-6))); sp.setPathEffect(skia.DashPathEffect.Make([30.0, 24.0], 0))
        c.drawRRect(skia.RRect.MakeRectXY(self.rect.makeInset(bw * 1.05, bw * 1.05), QUILT_R * 0.6, QUILT_R * 0.6), sp)
        # the sewn-in maker's label (bottom left): the legend
        if self.legend:
            lw, lh = 5200, 900
            lx, ly = l + 900, b - 900 - lh
            LR = skia.Rect.MakeXYWH(lx, ly, lw, lh)
            if skia.Rect.Intersects(r2, LR.makeOutset(200, 200)):
                c.drawRect(LR.makeOffset(16, 26), paint((0, 0, 0), 0.4, blur=24))
                c.drawRect(LR, paint(PAPER, 0.96))
                ep = paint(INK, 0.5, stroke=10); ep.setPathEffect(skia.DashPathEffect.Make([22.0, 16.0], 0))
                c.drawRect(LR.makeInset(50, 50), ep)
                lines = self.legend.split("\n")
                for i, s in enumerate(lines):
                    sz = 170 if i == 0 else 110
                    sz = min(sz, kit.fit(res, s, lw - 260, "cond", 0.06))
                    draw_text(c, res, s, lx + lw / 2, ly + 300 + i * 220, sz, "cond", INK, 0.85, 0.06, "center")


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
    """Lets an old cluster sink back into its block: the plain board drawn over a world rect at `strength` (0.6-0.9);
    t_out lifts it again.  Veil(board, x0, y0, x1, y1, t_in, t_out=None, strength=0.8, dur=0.5)"""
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
        self.board.base(c, res, r, t, shadow=False)
        c.restore()


# ====================================================================== the turn's labels

class Tack(Item):
    """A needle strike on a label block: a marigold flash ring and a small shake (sound "stamp").
    Tack(x, y, w, h, t_in, flash=0.35)"""
    z = 74

    def __init__(self, x, y, w, h, t_in, t_out=None, sfx=True, shake=True, flash=0.35):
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
        p = paint((255, 236, 190), self.flash * fl); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawRoundRect(r, 40, 40, p)
        s = 1 + 0.18 * ease_out_cubic(u)
        rr = skia.Rect.MakeXYWH(self.x - self.w * s / 2, self.y - self.h * s / 2, self.w * s, self.h * s)
        c.drawRoundRect(rr, 70, 70, paint(ACCENT, 0.6 * fl, stroke=24))


class LabelMark(Item):
    """The chapter's payoff embroidered into its U label at t_in: a small kicker, the line (ink) and the accent line
    (marigold); a needle runs left -> right over 0.5 s and the words appear behind it.
    LabelMark(x, y, t_in, kicker, line, accent)"""
    z = 64

    def __init__(self, x, y, t_in, kicker="", line="", accent="", accent_t=None, t_out=None, sfx=True):
        super().__init__(t_in, t_out, None, sfx)
        self.x, self.y, self.kicker, self.line, self.accent, self.accent_t = x, y, kicker, line, accent, accent_t
        self.w, self.h = LABEL_W - 300, LABEL_H - 260

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def cues(self):
        return [("stamp", self.t_in, 0.6, {})] if self.sfx else []

    def shakes(self):
        return [(self.t_in + 0.04, 5, 0.22)]

    def texts_for_check(self, res):
        return [(self.kicker, 100, "cond", (self.x, self.y - self.h / 2 + 220)),
                (self.line, min(220, kit.fit(res, self.line, self.w * 0.86, "cond", 0.04)), "cond", (self.x, self.y + 80)),
                (self.accent, min(180, kit.fit(res, self.accent, self.w * 0.86, "cond", 0.04)), "cond", (self.x, self.y + 350))]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.05)
        if a <= 0:
            return
        u = ease_in_out(ramp(t, self.t_in, 0.3))
        w = self.w
        x_rev = self.x - w / 2 + (w + 200) * u
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(self.x - w, self.y - self.h, x_rev, self.y + self.h))
        draw_text(c, res, self.kicker, self.x, self.y - self.h / 2 + 220, 100, "cond", MUTE, a, 0.16, "center")
        c.drawLine(self.x - w * 0.3, self.y - self.h / 2 + 285, self.x + w * 0.3, self.y - self.h / 2 + 285,
                   paint(MUTE, 0.5 * a, stroke=7))
        sz = min(220, kit.fit(res, self.line, w * 0.86, "cond", 0.04))
        draw_text(c, res, self.line, self.x, self.y + 80, sz, "cond", INK, a, 0.04, "center")
        aa = a if self.accent_t is None else a * ramp(t, self.accent_t, 0.3)
        if aa > 0:
            sz2 = min(180, kit.fit(res, self.accent, w * 0.86, "cond", 0.04))
            draw_text(c, res, self.accent, self.x, self.y + 350, sz2, "cond", ACCENT_DEEP, aa, 0.04, "center")
        c.restore()
        if 0 < u < 1:                                               # the needle running over the label
            draw_needle(c, x_rev + 40, self.y + 120, 1.0, -0.08, a * (1 - ramp(t, self.t_in + 0.24, 0.06)), L=640)


class LabelLit(Item):
    """A J label lights up as the next chapter starts: its numeral is re-stitched in marigold and a knot of thread is
    tied by it. LabelLit(x, y, t_in, numeral) (x, y = the label's centre)."""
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
        draw_text(c, res, self.numeral, R.left() + 260, self.y + 210, 600, "cond", ACCENT_DEEP, a, 0.02, "left")
        kx, ky = R.right() - 250, R.top() + 250
        c.drawCircle(kx + 8, ky + 12, 46, paint((0, 0, 0), 0.3 * a, blur=10))
        c.drawCircle(kx, ky, 46, paint(ACCENT, a))
        c.drawCircle(kx - 12, ky - 12, 16, paint(ACCENT_HI, 0.8 * a))
        tail = skia.Path(); tail.moveTo(kx, ky); tail.quadTo(kx + 90, ky + 140, kx + 40, ky + 260)
        c.drawPath(tail, paint(ACCENT, a, stroke=16))
        fl = (1 - ramp(t, self.t_in, 0.5)) ** 2
        if fl > 0:
            c.drawRoundRect(R.makeOutset(30 + 180 * (1 - fl), 30 + 180 * (1 - fl)), 60, 60, paint(ACCENT, 0.5 * fl, stroke=22))


# ====================================================================== the unit: ONE BUTTON = $1,000

BTN_STYLES = {   # body, rim (lighter), dark (holes / shadow)
    "renter": (INDIGO, INDIGO_HI, INDIGO_DK),
    "buyer": (TERRA, TERRA_HI, TERRA_DK),
    "horn": (HORN, HORN_HI, HORN_DK),
    "lit": (ACCENT, ACCENT_HI, (150, 90, 0)),
    "dim": ((176, 166, 148), (198, 190, 174), (140, 130, 114)),
}


def draw_button(c, x, y, d, style, a, f0=0.0, f1=1.0, thread=True):
    """One button (top-left x, y; diameter d), the part from f0 to f1 of its width in `style`:
    'renter' / 'buyer' / 'horn' / 'lit' / 'dim' (a sewn button: body, raised rim, four holes, a cross of thread),
    'missing' (money gone: a faint pressed ring with four thread holes and a cut thread end),
    'gone' (stage 2: the same, drawn stronger), 'lost' (gone, its ring marigold: money never earned),
    'ghost' (a chalk ring waiting)."""
    if a <= 0 or f1 <= f0:
        return
    r = d / 2
    cx_, cy_ = x + r, y + r
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x + d * f0 - 0.5, y - d * 0.3, x + d * f1 + 0.5, y + d * 1.3))
    if style in BTN_STYLES:
        body, rim, dk = BTN_STYLES[style]
        c.drawCircle(cx_ + d * 0.05, cy_ + d * 0.08, r, paint((0, 0, 0), 0.35 * a, blur=d * 0.06))
        c.drawCircle(cx_, cy_, r, paint(dk, a))
        c.drawCircle(cx_, cy_, r * 0.93, paint(rim, a))
        c.drawCircle(cx_, cy_, r * 0.74, paint(body, a))
        c.drawCircle(cx_ - r * 0.2, cy_ - r * 0.28, r * 0.30, paint((255, 255, 255), 0.13 * a))
        hs = r * 0.24
        for (hx, hy) in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            c.drawCircle(cx_ + hx * hs, cy_ + hy * hs, r * 0.11, paint(dk, a))
        if thread:
            tp = paint(THREAD_CREAM if style != "lit" else (255, 246, 220), 0.92 * a, stroke=r * 0.1)
            c.drawLine(cx_ - hs, cy_ - hs, cx_ + hs, cy_ + hs, tp)
            c.drawLine(cx_ + hs, cy_ - hs, cx_ - hs, cy_ + hs, tp)
    elif style == "missing":
        p = paint(GONE, 0.7 * a, stroke=max(2.5, d * 0.05)); p.setPathEffect(skia.DashPathEffect.Make([d * 0.12, d * 0.08], 0))
        c.drawCircle(cx_, cy_, r * 0.9, p)
        hs = r * 0.24
        for (hx, hy) in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            c.drawCircle(cx_ + hx * hs, cy_ + hy * hs, r * 0.09, paint(GONE, 0.85 * a))
        c.drawLine(cx_ + hs, cy_ + hs, cx_ + hs + r * 0.32, cy_ + hs + r * 0.18, paint(THREAD_CREAM, 0.8 * a, stroke=r * 0.08))
    elif style == "ghost":
        p = paint(GHOST, 0.8 * a, stroke=max(2.5, d * 0.045)); p.setPathEffect(skia.DashPathEffect.Make([d * 0.1, d * 0.09], 0))
        c.drawCircle(cx_, cy_, r * 0.9, p)
    elif style in ("gone", "lost"):          # (stage 2) 'missing', drawn stronger: the pressed imprint, a darker ring;
        c.drawCircle(cx_, cy_, r * 0.86, paint((60, 44, 30), 0.10 * a))      # 'lost': its ring in marigold (never sewn)
        p = paint((112, 106, 98) if style == "gone" else ACCENT, 0.9 * a, stroke=max(3.0, d * 0.075))
        p.setPathEffect(skia.DashPathEffect.Make([d * 0.13, d * 0.07], 0))
        c.drawCircle(cx_, cy_, r * 0.86, p)
        hs = r * 0.24
        for (hx, hy) in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            c.drawCircle(cx_ + hx * hs, cy_ + hy * hs, r * 0.1, paint((96, 90, 84), 0.9 * a))
        c.drawLine(cx_ + hs, cy_ + hs, cx_ + hs + r * 0.36, cy_ + hs + r * 0.2, paint(THREAD_CREAM, 0.9 * a, stroke=r * 0.09))
    c.restore()


class ButtonGrid(Item):
    """The film's unit chart: a grid of buttons, ONE BUTTON = $1,000. Buttons are not drawn until a fill reaches them.
    ButtonGrid(x, y, cols, d, t_in, total, gap=None, fills=[(t, lo, hi, style, dur)], origin="top")
      x, y  = the grid's top-left (origin "top": rows fill downward; "bottom": y is the BOTTOM-left, rows pile upward)
      fills = restyle the buttons from lo to hi (floats: 84.38 .. 97.04 -> the 98th button is 0.04 styled) at t, the
              range sweeping over `dur`; later fills paint over earlier ones. style: 'renter', 'buyer', 'horn', 'lit',
              'dim', 'missing', 'ghost', or 'none' (removes them).
    cell_xy(i) = centre of button i (0-based); width(), height(). A fill after t = 0 makes a tick sound (sfx)."""
    z = 30

    def __init__(self, x, y, cols, d, t_in, total, gap=None, fills=(), origin="top", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.d, self.total, self.origin = x, y, cols, d, int(math.ceil(total)), origin
        self.gap = d * 0.22 if gap is None else gap
        self.fills = sorted(fills, key=lambda f: f[0])
        ev = [[] for _ in range(self.total)]
        for (tf, lo, hi, style, dur) in self.fills:
            if hi <= lo:
                continue
            for i in range(int(math.floor(lo)), int(math.ceil(hi))):
                if 0 <= i < self.total:
                    f0, f1 = max(lo, i) - i, min(hi, i + 1) - i
                    ts = tf + dur * ((i - lo) / max(1e-6, hi - lo))
                    ev[i].append((ts, f0, f1, style))
        self.ev = [sorted(e, key=lambda q: q[0]) for e in ev]

    def rows(self):
        return int(math.ceil(self.total / self.cols))

    def width(self):
        return self.cols * self.d + (self.cols - 1) * self.gap

    def height(self):
        return self.rows() * self.d + (self.rows() - 1) * self.gap

    def cell_tl(self, i):
        col, row = i % self.cols, i // self.cols
        px = self.x + col * (self.d + self.gap)
        py = self.y + row * (self.d + self.gap) if self.origin == "top" else self.y - self.d - row * (self.d + self.gap)
        return px, py

    def cell_xy(self, i):
        px, py = self.cell_tl(i)
        return px + self.d / 2, py + self.d / 2

    def check_rect(self, res):
        y0 = self.y if self.origin == "top" else self.y - self.height()
        return (self.x, y0, self.x + self.width(), y0 + self.height()), "Buttons"

    def bounds(self, res):
        y0 = self.y if self.origin == "top" else self.y - self.height()
        return skia.Rect.MakeXYWH(self.x - 200, y0 - 200, self.width() + 400, self.height() + 400)

    def cues(self):
        out = []
        for (tf, lo, hi, style, dur) in self.fills:
            if tf > 0.05 and style not in ("none", "ghost"):
                out.append(("ticks" if hi - lo > 3 else "tick", tf, 0.45, {}))
        return out if self.sfx else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        for i in range(self.total):
            segs = [(0.0, 1.0, None)]
            last = None
            for (ts, f0, f1, style) in self.ev[i]:
                if ts > t:
                    break
                new = []
                for (a0, a1, s0) in segs:
                    if a1 <= f0 or a0 >= f1:
                        new.append((a0, a1, s0)); continue
                    if a0 < f0:
                        new.append((a0, f0, s0))
                    new.append((max(a0, f0), min(a1, f1), style))
                    if a1 > f1:
                        new.append((f1, a1, s0))
                segs = new
                last = ts
            if last is None:
                continue
            px, py = self.cell_tl(i)
            pop = 1.0 + 0.18 * (1 - ease_out_cubic(ramp(t, last, 0.2)))
            c.save()
            if pop > 1.001:
                cx_, cy_ = px + self.d / 2, py + self.d / 2
                c.translate(cx_, cy_); c.scale(pop, pop); c.translate(-cx_, -cy_)
            for (a0, a1, st) in segs:
                if st and st != "none":
                    draw_button(c, px, py, self.d, st, a, a0, a1)
            c.restore()


# ====================================================================== houses, strips, stitches

class House(Item):
    """A patchwork HOUSE BLOCK (the classic quilt block) standing on (x, y) = the middle of its base line, w wide:
    a roof, a chimney, the wall in the household's fabric (rgb: INDIGO for the renter, TERRA for the buyer) with a
    small print, two windows that glow marigold from lit_t, a door. dim_t / undim: the house laid out pale until
    lit_t (a station that never arrives half-empty). key=True: a brass key hangs by the door (the buyer's).
    House(x, y, w, t_in, rgb=INDIGO, lit_t=None, key=False, key_t=None)"""
    z = 26

    def __init__(self, x, y, w, t_in, rgb=INDIGO, lit_t=None, key=False, key_t=None, pale=False, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.rgb, self.lit_t, self.key, self.key_t, self.pale = x, y, w, rgb, lit_t, key, key_t, pale
        self.h = w * 0.98

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 1.6, self.w * 2, self.h * 2.0)

    def cues(self):
        out = []
        if self.sfx and self.lit_t is not None and self.lit_t > 0.05:
            out.append(("pop", self.lit_t, 0.4, {}))
        return out

    def top(self):
        return self.y - self.h

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        w, h = self.w, self.h
        x0, yb = self.x - w / 2, self.y
        wall_h = h * 0.56
        lit = ramp(t, self.lit_t, 0.35) if self.lit_t is not None else (0.0 if self.pale else 1.0)
        k = 0.55 + 0.45 * lit if self.pale or self.lit_t is not None else 1.0
        body = _mix(GHOST, self.rgb, k) if (self.pale or self.lit_t is not None) else self.rgb
        roof = _shade(body, 0.62)
        # a soft shadow in the house's own shape (wall + roof + chimney), offset down-right
        sh = skia.Path()
        sh.addRect(skia.Rect.MakeXYWH(x0, yb - wall_h, w, wall_h))
        sh.moveTo(x0 - w * 0.04, yb - wall_h); sh.lineTo(x0 + w * 0.5, yb - h * 0.98); sh.lineTo(x0 + w * 1.04, yb - wall_h); sh.close()
        sh.addRect(skia.Rect.MakeXYWH(x0 + w * 0.66, yb - h, w * 0.12, h * 0.3))
        c.save(); c.translate(w * 0.035, w * 0.05); c.drawPath(sh, paint((0, 0, 0), 0.28 * a, blur=w * 0.025)); c.restore()
        # chimney, roof, wall (each a patch with a seam)
        seam = paint((20, 14, 10), 0.55 * a, stroke=max(3.0, w * 0.008))
        ch = skia.Rect.MakeXYWH(x0 + w * 0.66, yb - h, w * 0.12, h * 0.26)
        c.drawRect(ch, paint(_shade(body, 0.5), a)); c.drawRect(ch, seam)
        rp = skia.Path(); rp.moveTo(x0 - w * 0.04, yb - wall_h); rp.lineTo(x0 + w * 0.5, yb - h * 0.98); rp.lineTo(x0 + w * 1.04, yb - wall_h); rp.close()
        c.drawPath(rp, paint(roof, a)); c.drawPath(rp, seam)
        # roof shingles: a print of short dashes
        sp = paint(_shade(roof, 1.25), 0.5 * a, stroke=max(3.0, w * 0.01)); sp.setPathEffect(skia.DashPathEffect.Make([w * 0.05, w * 0.03], 0))
        for j in range(1, 4):
            yy = yb - wall_h - (h * 0.98 - wall_h) * j / 4
            half = w * 0.54 * (1 - j / 4)
            c.drawLine(x0 + w * 0.5 - half, yy, x0 + w * 0.5 + half, yy, sp)
        wr = skia.Rect.MakeXYWH(x0, yb - wall_h, w, wall_h)
        c.drawRect(wr, paint(body, a))
        dp = paint(_shade(body, 1.3), 0.35 * a)
        n = 9
        for j in range(n):
            for i in range(n + 3):
                c.drawCircle(x0 + (i + 0.5 * (j % 2)) * w / (n + 2), yb - wall_h + (j + 0.5) * wall_h / n, w * 0.009, dp)
        c.drawRect(wr, seam)
        # windows (cream, glowing marigold when lit) and the door
        win = _mix(MUSLIN, ACCENT_HI, lit)
        for fx in (0.10, 0.62):
            r_ = skia.Rect.MakeXYWH(x0 + w * fx, yb - wall_h + wall_h * 0.18, w * 0.26, wall_h * 0.34)
            if lit > 0:
                g = skia.GradientShader.MakeRadial(skia.Point(r_.centerX(), r_.centerY()), w * 0.3,
                                                   [color(ACCENT_HI, 0.5 * lit * a), color(ACCENT, 0.0)], [0.0, 1.0])
                gp = skia.Paint(); gp.setShader(g); gp.setBlendMode(skia.BlendMode.kScreen)
                c.drawCircle(r_.centerX(), r_.centerY(), w * 0.3, gp)
            c.drawRect(r_, paint(win, a)); c.drawRect(r_, seam)
            c.drawLine(r_.centerX(), r_.top(), r_.centerX(), r_.bottom(), seam)
            c.drawLine(r_.left(), r_.centerY(), r_.right(), r_.centerY(), seam)
        door = skia.Rect.MakeXYWH(x0 + w * 0.41, yb - wall_h * 0.62, w * 0.18, wall_h * 0.62)
        c.drawRect(door, paint(_shade(body, 0.45), a)); c.drawRect(door, seam)
        c.drawCircle(door.right() - w * 0.035, door.centerY(), w * 0.012, paint(BRASS, a))
        if self.key:
            ka = a * (ramp(t, self.key_t, 0.3) if self.key_t is not None else 1.0)
            if ka > 0:
                kx, ky = door.right() + w * 0.07, door.top() + wall_h * 0.08
                c.drawLine(kx, ky - w * 0.05, kx, ky + w * 0.02, paint(BRASS, ka, stroke=w * 0.012))
                c.drawCircle(kx, ky + w * 0.06, w * 0.04, paint(BRASS, ka, stroke=w * 0.018))
                c.drawRect(skia.Rect.MakeXYWH(kx - w * 0.008, ky + w * 0.1, w * 0.016, w * 0.13), paint(BRASS, ka))
                c.drawRect(skia.Rect.MakeXYWH(kx, ky + w * 0.17, w * 0.04, w * 0.016), paint(BRASS, ka))
                c.drawRect(skia.Rect.MakeXYWH(kx, ky + w * 0.205, w * 0.03, w * 0.016), paint(BRASS, ka))


class Strip(Item):
    """A strip of fabric for an amount on one honest scale: a stitched bar that sews on from one side over dur.
    Strip(x0, y0, x1, y1, t_in, rgb=TERRA, dur=0.6, grow="right", print_=True, parts=[(f0, f1, rgb, t)], ghost=False)
      parts restyle the strip between fractions f0..f1 (of its length, from the growing side) at t (a piece of it
      turns another fabric, e.g. the down payment in terracotta inside the price). ghost=True draws only a chalk
      outline until t_in + dur ... use LitStrip-like layouts by adding a ghost Strip under a growing one."""
    z = 22

    def __init__(self, x0, y0, x1, y1, t_in, rgb=TERRA, dur=0.6, grow="right", print_=True, parts=(), ghost=False,
                 alpha=1.0, t_out=None, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.r = (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        self.rgb, self.dur, self.grow, self.print_, self.parts, self.ghost, self.alpha = rgb, dur, grow, print_, list(parts), ghost, alpha

    def bounds(self, res):
        l, t, r, b = self.r
        return skia.Rect.MakeLTRB(l - 250, t - 250, r + 250, b + 250)

    def cues(self):
        out = [("slide", self.t_in, 0.35, {})] if (self.sfx and self.t_in > 0.05 and not self.ghost) else []
        for (f0, f1, rgb, tp) in self.parts:
            if self.sfx and tp > 0.05:
                out.append(("pop", tp, 0.4, {}))
        return out

    def frac_x(self, f):
        l, t, r, b = self.r
        return l + (r - l) * f if self.grow != "left" else r - (r - l) * f

    def _fill(self, c, rect, rgb, a):
        c.drawRect(rect, paint(rgb, a))
        if self.print_:
            c.save(); c.clipRect(rect)
            hp = paint(_shade(rgb, 1.22), 0.28 * a, stroke=max(3.0, rect.height() * 0.05))
            step = max(30.0, rect.height() * 0.32)
            x = rect.left() - rect.height()
            while x < rect.right():
                c.drawLine(x, rect.bottom(), x + rect.height(), rect.top(), hp)
                x += step
            c.restore()

    def draw(self, c, res, t):
        a = self.fade(t) * self.alpha
        if a <= 0 or t < self.t_in - 0.01:
            return
        l, tp, r, b = self.r
        h = b - tp
        if self.ghost:
            p = paint(GHOST, 0.85 * a * ramp(t, self.t_in, 0.3), stroke=max(6.0, h * 0.04))
            p.setPathEffect(skia.DashPathEffect.Make([h * 0.16, h * 0.11], 0))
            c.drawRect(skia.Rect.MakeLTRB(l, tp, r, b), p)
            return
        u = ease_out_cubic(ramp(t, self.t_in, self.dur))
        if u <= 0:
            return
        if self.grow == "right":
            rect = skia.Rect.MakeLTRB(l, tp, l + (r - l) * u, b)
        elif self.grow == "left":
            rect = skia.Rect.MakeLTRB(r - (r - l) * u, tp, r, b)
        elif self.grow == "up":
            rect = skia.Rect.MakeLTRB(l, b - h * u, r, b)
        else:
            rect = skia.Rect.MakeLTRB(l, tp, r, tp + h * u)
        c.drawRect(rect.makeOffset(h * 0.05, h * 0.09), paint((0, 0, 0), 0.3 * a, blur=h * 0.06))
        self._fill(c, rect, self.rgb, a)
        for (f0, f1, rgb, tq) in self.parts:
            v = ease_out_cubic(ramp(t, tq, 0.35))
            if v <= 0:
                continue
            if self.grow in ("right", "left"):
                xa, xb = sorted((self.frac_x(f0), self.frac_x(f0 + (f1 - f0) * v)))
                pr = skia.Rect.MakeLTRB(max(xa, rect.left()), tp, min(xb, rect.right()), b)
            else:
                ya = b - h * f0 if self.grow == "up" else tp + h * f0
                yb_ = b - h * (f0 + (f1 - f0) * v) if self.grow == "up" else tp + h * (f0 + (f1 - f0) * v)
                y1_, y2_ = sorted((ya, yb_))
                pr = skia.Rect.MakeLTRB(l, max(y1_, rect.top()), r, min(y2_, rect.bottom()))
            if pr.width() > 0 and pr.height() > 0:
                self._fill(c, pr, rgb, a)
                c.drawRect(pr, paint((20, 14, 10), 0.5 * a, stroke=max(4.0, h * 0.025)))
        c.drawRect(rect, paint((20, 14, 10), 0.55 * a, stroke=max(4.0, h * 0.03)))
        ins = min(h * 0.16, 40)
        sp = paint(THREAD_CREAM, 0.7 * a, stroke=max(4.0, h * 0.03)); sp.setPathEffect(skia.DashPathEffect.Make([h * 0.13, h * 0.09], 0))
        if rect.width() > 2 * ins:
            c.drawRect(rect.makeInset(ins, ins), sp)


class StitchRun(Item):
    """A run of n stitches between (x0, y) and (x1, y): each stitch one unit (a year, a payment). Chalked in (pale dashes)
    from t_in; sewn in marigold from sew_t over dur, left -> right (count=k sews only the first k). stitch_xy(i).
    StitchRun(x0, x1, y, n, t_in, sew_t=None, dur=0.6, width=30, rgb=ACCENT, count=None, ticks=False)"""
    z = 28

    def __init__(self, x0, x1, y, n, t_in, sew_t=None, dur=0.6, width=30, rgb=ACCENT, count=None, chalk=True,
                 needle=True, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.x1, self.y, self.n, self.sew_t, self.dur, self.wd, self.rgb = x0, x1, y, n, sew_t, dur, width, rgb
        self.count, self.chalk, self.needle = (n if count is None else count), chalk, needle

    def pitch(self):
        return (self.x1 - self.x0) / self.n

    def stitch_xy(self, i):
        p = self.pitch()
        return self.x0 + (i + 0.5) * p, self.y

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.y - 200, self.x1 + 200, self.y + 200)

    def cues(self):
        return [("pencil", self.sew_t, 0.35, {})] if (self.sfx and self.sew_t is not None and self.sew_t > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        p = self.pitch()
        sl = p * 0.62
        if self.chalk:
            cp = paint(GHOST, 0.9 * a, stroke=self.wd * 0.4); cp.setStrokeCap(skia.Paint.kRound_Cap)
            for i in range(self.n):
                sx = self.x0 + i * p + (p - sl) / 2
                c.drawLine(sx, self.y, sx + sl, self.y, cp)
        if self.sew_t is None:
            return
        u = ramp(t, self.sew_t, self.dur)
        k = self.count * u
        for i in range(self.count):
            f = clamp(k - i)
            if f <= 0:
                break
            sx = self.x0 + i * p + (p - sl) / 2
            sh = paint((0, 0, 0), 0.3 * a, stroke=self.wd); sh.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawLine(sx + self.wd * 0.3, self.y + self.wd * 0.4, sx + sl * f + self.wd * 0.3, self.y + self.wd * 0.4, sh)
            q = paint(self.rgb, a, stroke=self.wd); q.setStrokeCap(skia.Paint.kRound_Cap)
            c.drawLine(sx, self.y, sx + sl * f, self.y, q)
            hq = paint(ACCENT_HI if self.rgb == ACCENT else _shade(self.rgb, 1.3), 0.55 * a, stroke=self.wd * 0.3)
            c.drawLine(sx + self.wd * 0.1, self.y - self.wd * 0.18, sx + sl * f, self.y - self.wd * 0.18, hq)
        if self.needle and 0 < u < 1:                       # the needle at the sewing head
            hx = self.x0 + p * min(k, self.count)
            na = a * min(1.0, (1 - u) * 6)
            draw_needle(c, hx + self.wd * 3.0, self.y - self.wd * 0.9, 1.0, -0.12, na, L=self.wd * 13)


class Patch(Item):
    """A framed patch for a photo: a muslin border with a stitch line and a soft shadow, drawn under a Print (z 4).
    Patch(x, y, w, h, t_in, rot=0, pad=60)  (x, y = centre; w, h = the photo's size; the border adds pad)"""
    z = 4

    def __init__(self, x, y, w, h, t_in, rot=0.0, pad=60, t_out=None, z=None):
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
        c.drawRect(R.makeOffset(18, 30), paint((0, 0, 0), 0.4 * a, blur=30))
        c.drawRect(R, paint(PAPER, a))
        sp = paint(MUTE, 0.6 * a, stroke=7); sp.setPathEffect(skia.DashPathEffect.Make([22.0, 16.0], 0))
        c.drawRect(R.makeInset(self.pad * 0.4, self.pad * 0.4), sp)
        c.restore()


class Check(Item):
    """A drawn tick mark (Bebas Neue has no check glyph). Check(x, y, size, t_in, rgb=ACCENT_DEEP, width=None, dur=0.25)"""
    z = 50

    def __init__(self, x, y, size, t_in, rgb=ACCENT_DEEP, width=None, dur=0.25, t_out=None, z=None, sfx=False):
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


class Ping(Item):
    """A marigold pulse from a point (something lights, a hit lands): a glow and two expanding rings.
    Ping(x, y, t_in, r=260, rings=2)"""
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
                c.drawCircle(self.x, self.y, rr, paint(ACCENT, 0.8 * (1 - u), stroke=max(6.0, self.r * 0.07)))


# ====================================================================== copied from L025 (via L024 / L023)

class Strike(Item):
    """A strike through a rect: two slightly crooked strokes that draw on (marigold). Strike(x0, y0, x1, y1, t_in,
    dur=0.35, width=26)"""
    z = 66

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.35, width=26, rgb=ACCENT_DEEP, t_out=None, z=None, sfx=True, passes=2):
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
        self.ease = ease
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


class Marker(Item):
    """A highlight over a phrase on paper (marigold, multiply blend so the type stays dark): a bar w x h centred at
    (x, y), swept left -> right from t_in over dur. Marker(x, y, w, h, t_in, dur=0.5, rot=0.0)"""
    z = 13

    def __init__(self, x, y, w, h, t_in, dur=0.5, rot=0.0, rgb=ACCENT, alpha=0.45, t_out=None, z=None, sfx=True):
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
    """kit Txt drawn in `dim_rgb` from t_in (an unlit label: a station laid out on arrival, never half-empty) until
    lit_t, then lit to rgb over 0.3 s. LitTxt(text, x, y, size, t_in, lit_t, rgb=INK, dim_rgb=GHOST, **Txt_kwargs)"""

    def __init__(self, text, x, y, size, t_in, lit_t, rgb=INK, dim_rgb=GHOST, **k):
        super().__init__(text, x, y, size, t_in, rgb=rgb, **k)
        self.lit_t, self.lit_rgb, self.dim_rgb = lit_t, rgb, dim_rgb

    def draw(self, c, res, t):
        v = ramp(t, self.lit_t, 0.3)
        self.rgb = tuple(int(self.dim_rgb[i] + (self.lit_rgb[i] - self.dim_rgb[i]) * v) for i in range(3))
        super().draw(c, res, t)


class Ring(Item):
    """A plain circle (stroke) drawn on clockwise from 12 o'clock over dur: a mark round a figure (a thread loop).
    Ring(x, y, r, t_in, width=10, rgb=ACCENT, dur=0.01, dash=None, ry=None)"""
    z = 20

    def __init__(self, x, y, r, t_in, width=10, rgb=ACCENT, dur=0.01, dash=None, ry=None, t_out=None, z=None, sfx=False):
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


# ====================================================================== stage 2 (chapters II and III)

def draw_fabric(c, rect, rgb, a, print_=True, shadow=True, seam=True, stitch=True, shadow_k=1.0):
    """One piece of fabric in a rect, drawn like Strip: soft shadow, the colour, a faint diagonal print, a dark seam
    and an inset running stitch (cream). Returns nothing."""
    if a <= 0 or rect.width() <= 0.5 or rect.height() <= 0.5:
        return
    h = min(rect.height(), 400.0)
    if shadow:
        c.drawRect(rect.makeOffset(h * 0.05 * shadow_k, h * 0.09 * shadow_k), paint((0, 0, 0), 0.3 * a, blur=h * 0.06 * shadow_k))
    c.drawRect(rect, paint(rgb, a))
    if print_:
        c.save(); c.clipRect(rect)
        hp = paint(_shade(rgb, 1.22), 0.28 * a, stroke=max(3.0, h * 0.05))
        step = max(30.0, h * 0.32)
        x = rect.left() - rect.height()
        while x < rect.right():
            c.drawLine(x, rect.bottom(), x + rect.height(), rect.top(), hp)
            x += step
        c.restore()
    if seam:
        c.drawRect(rect, paint((20, 14, 10), 0.55 * a, stroke=max(4.0, h * 0.03)))
    ins = min(h * 0.16, 34)
    if stitch and rect.width() > 2 * ins + 20 and rect.height() > 2 * ins + 20:
        sp = paint(THREAD_CREAM, 0.7 * a, stroke=max(4.0, h * 0.03))
        sp.setPathEffect(skia.DashPathEffect.Make([max(14.0, h * 0.13), max(10.0, h * 0.09)], 0))
        c.drawRect(rect.makeInset(ins, ins), sp)


def draw_ghost(c, rect, a, width=None):
    """A chalk outline waiting for a piece of fabric (dashed, GHOST)."""
    if a <= 0:
        return
    h = min(rect.height(), 300.0)
    p = paint(GHOST, 0.85 * a, stroke=width or max(6.0, h * 0.045))
    p.setPathEffect(skia.DashPathEffect.Make([max(18.0, h * 0.16), max(12.0, h * 0.11)], 0))
    c.drawRect(rect, p)


def _lerp_rect(r0, r1, u):
    return skia.Rect.MakeLTRB(*(r0[i] + (r1[i] - r0[i]) * u for i in range(4)))


class Piece(Item):
    """A piece of fabric for one amount on one scale (a strip of a strip-pieced bar).
    Piece(x0, y0, x1, y1, t_in, rgb=TERRA, dur=0.4, src=None, ghost_t=None, outline_t=None)
      Sews on from the left over dur at t_in; with src=(l, t, r, b) it FLIES in from that rect instead (a month-patch
      lifted out of a MonthGrid and sewn onto the bill: it rises, travels, lands with a small bounce).
      ghost_t: a chalk outline of the piece from then on (the slot waiting). outline_t: a marigold outline from then on
      (the piece picked out). src_from: with src, the piece already lies at src from then on (laid out loose, then
      slides into place at t_in). alpha / t_out as usual."""
    z = 24

    def __init__(self, x0, y0, x1, y1, t_in, rgb=TERRA, dur=0.4, src=None, ghost_t=None, outline_t=None, print_=True,
                 stitch=True, lift=90.0, alpha=1.0, src_from=None, t_out=None, z=None, sfx=True):
        t0_ = t_in if ghost_t is None else min(t_in, ghost_t)
        super().__init__(t0_ if src_from is None else min(t0_, src_from), t_out, z, sfx)
        self.t_sew, self.src_from = t_in, src_from
        self.r = (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        self.rgb, self.dur, self.src, self.ghost_t, self.outline_t = rgb, dur, src, ghost_t, outline_t
        self.print_, self.stitch, self.lift, self.alpha = print_, stitch, lift, alpha

    def rect(self):
        return skia.Rect.MakeLTRB(*self.r)

    def bounds(self, res):
        l, t, r, b = self.r
        if self.src:
            l, t, r, b = min(l, self.src[0]), min(t, self.src[1]), max(r, self.src[2]), max(b, self.src[3])
        return skia.Rect.MakeLTRB(l - 300, t - 300 - self.lift, r + 300, b + 300)

    def cues(self):
        return [("slide", self.t_sew, 0.35, {})] if (self.sfx and self.t_sew > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * self.alpha
        if a <= 0:
            return
        R = self.rect()
        if self.ghost_t is not None and t >= self.ghost_t:
            draw_ghost(c, R, a * ramp(t, self.ghost_t, 0.3))
        if t < self.t_sew:
            if self.src and self.src_from is not None and t >= self.src_from:
                draw_fabric(c, skia.Rect.MakeLTRB(*self.src), self.rgb, a * ramp(t, self.src_from, 0.3), self.print_, True,
                            True, self.stitch)
            return
        if self.src:
            u = ease_in_out(ramp(t, self.t_sew, self.dur))
            rr = _lerp_rect(self.src, self.r, u)
            up = self.lift * math.sin(math.pi * u)
            rr = rr.makeOffset(0, -up)
            land = ramp(t, self.t_sew + self.dur, 0.25)
            s = 1.0 + (0.06 * math.sin(math.pi * land) if 0 < land < 1 else 0.0)
            if s != 1.0:
                c.save(); c.translate(rr.centerX(), rr.centerY()); c.scale(s, s); c.translate(-rr.centerX(), -rr.centerY())
            draw_fabric(c, rr, self.rgb, a, self.print_, True, True, self.stitch, shadow_k=1.0 + 1.5 * math.sin(math.pi * u))
            if s != 1.0:
                c.restore()
        else:
            u = ease_out_cubic(ramp(t, self.t_sew, self.dur))
            if u <= 0:
                return
            rr = skia.Rect.MakeLTRB(R.left(), R.top(), R.left() + R.width() * u, R.bottom())
            draw_fabric(c, rr, self.rgb, a, self.print_, True, True, self.stitch)
        if self.outline_t is not None and t >= self.outline_t:
            v = ease_out_cubic(ramp(t, self.outline_t, 0.3))
            c.drawRect(R.makeOutset(14 + 30 * (1 - v), 14 + 30 * (1 - v)), paint(ACCENT, a * v, stroke=14))


class MonthGrid(Item):
    """n patches (cols a row), each pw x ph: a year cut into 12 month-patches (or 12 payments). Chalk outlines from
    t_in; patch i sews on at fill_t + fill_dur * i / (n - 1). lift_t: the patches in `lift` leave (only their chalk
    outline stays: a Piece flies them out). splits=[f_i] split each patch at f_i (of its width): the left part turns
    split_a = (rgb, t, stagger) and the right part split_b = (rgb, t, stagger) (e.g. interest grey | principal);
    outline_b=True rings the right parts in marigold when they turn.  patch_rect(i) -> (l, t, r, b)."""
    z = 24

    def __init__(self, x, y, n, cols, pw, ph, gap, t_in, rgb, fill_t, fill_dur=0.5, lift_t=None, lift=(0,), splits=None,
                 split_a=None, split_b=None, outline_b=False, print_=True, stitch=True, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cols, self.pw, self.ph, self.gap = x, y, n, cols, pw, ph, gap
        self.rgb, self.fill_t, self.fill_dur, self.lift_t, self.lift = rgb, fill_t, fill_dur, lift_t, set(lift)
        self.splits, self.split_a, self.split_b, self.outline_b = splits, split_a, split_b, outline_b
        self.print_, self.stitch = print_, stitch

    def patch_rect(self, i):
        col, row = i % self.cols, i // self.cols
        l = self.x + col * (self.pw + self.gap)
        t = self.y + row * (self.ph + self.gap)
        return (l, t, l + self.pw, t + self.ph)

    def rows(self):
        return int(math.ceil(self.n / self.cols))

    def width(self):
        return self.cols * self.pw + (self.cols - 1) * self.gap

    def height(self):
        return self.rows() * self.ph + (self.rows() - 1) * self.gap

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 300, self.y - 300, self.width() + 600, self.height() + 600)

    def cues(self):
        out = []
        if self.sfx and self.fill_t > 0.05:
            out.append(("ticks", self.fill_t, 0.4, {}))
        for sp in (self.split_a, self.split_b):
            if self.sfx and sp and sp[1] > 0.05:
                out.append(("pop", sp[1], 0.35, {}))
        return out

    def _ti(self, i):
        return self.fill_t + self.fill_dur * i / max(1, self.n - 1)

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        ga = a * ramp(t, self.t_in, 0.3)
        for i in range(self.n):
            R = skia.Rect.MakeLTRB(*self.patch_rect(i))
            ti = self._ti(i)
            lifted = self.lift_t is not None and i in self.lift and t >= self.lift_t
            u = ease_out_cubic(ramp(t, ti, 0.2))
            if u < 1 or lifted:
                draw_ghost(c, R, ga)
            if u <= 0 or lifted:
                continue
            rr = skia.Rect.MakeLTRB(R.left(), R.top(), R.left() + R.width() * u, R.bottom())
            draw_fabric(c, rr, self.rgb, a, self.print_, True, True, self.stitch)
            if self.splits and u >= 1:
                f = self.splits[i]
                xs = R.left() + R.width() * f
                for (part, side) in ((self.split_a, 0), (self.split_b, 1)):
                    if not part:
                        continue
                    rgb, tp, stag = part
                    v = ease_out_cubic(ramp(t, tp + stag * i, 0.25))
                    if v <= 0:
                        continue
                    pr = (skia.Rect.MakeLTRB(R.left(), R.top(), R.left() + (xs - R.left()) * v, R.bottom()) if side == 0 else
                          skia.Rect.MakeLTRB(xs, R.top(), xs + (R.right() - xs) * v, R.bottom()))
                    draw_fabric(c, pr, rgb, a, self.print_, False, True, False)
                    if side == 1 and self.outline_b:
                        c.drawRect(pr.makeOutset(6, 6), paint(ACCENT, a * v, stroke=8))
                c.drawLine(xs, R.top() - 6, xs, R.bottom() + 6, paint((20, 14, 10), 0.7 * a, stroke=6))


class StitchGrid(Item):
    """cols x rows stitches (one = one payment), chalked from t_in, sewn in marigold column by column from sew_t over
    dur (a needle at the sewing head). StitchGrid(x0, y0, cols, rows, px, py, t_in, sew_t, dur=1.2, width=12)
    (x0, y0) = the first stitch's left end; px, py = pitch."""
    z = 28

    def __init__(self, x0, y0, cols, rows, px, py, t_in, sew_t=None, dur=1.2, width=12, rgb=ACCENT, frac=0.62,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.cols, self.rows, self.px, self.py = x0, y0, cols, rows, px, py
        self.sew_t, self.dur, self.wd, self.rgb, self.frac = sew_t, dur, width, rgb, frac

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300, self.x0 + self.cols * self.px + 300, self.y0 + self.rows * self.py + 300)

    def cues(self):
        return [("pencil", self.sew_t, 0.35, {})] if (self.sfx and self.sew_t and self.sew_t > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        sl = self.px * self.frac
        cp = paint(GHOST, 0.9 * a, stroke=self.wd * 0.45)
        n = self.cols * self.rows
        k = n * ramp(t, self.sew_t, self.dur) if self.sew_t is not None else 0.0
        sh = paint((0, 0, 0), 0.28 * a, stroke=self.wd)
        q = paint(self.rgb, a, stroke=self.wd)
        hq = paint(ACCENT_HI, 0.5 * a, stroke=self.wd * 0.3)
        for col in range(self.cols):
            for row in range(self.rows):
                j = col * self.rows + row
                sx, sy = self.x0 + col * self.px, self.y0 + row * self.py
                f = clamp(k - j)
                if f < 1:
                    c.drawLine(sx, sy, sx + sl, sy, cp)
                if f > 0:
                    c.drawLine(sx + self.wd * 0.3, sy + self.wd * 0.4, sx + sl * f + self.wd * 0.3, sy + self.wd * 0.4, sh)
                    c.drawLine(sx, sy, sx + sl * f, sy, q)
                    c.drawLine(sx + self.wd * 0.1, sy - self.wd * 0.18, sx + sl * f, sy - self.wd * 0.18, hq)
        if 0 < k < n:
            j = int(k)
            col, row = j // self.rows, j % self.rows
            hx, hy = self.x0 + col * self.px + sl * (k - j), self.y0 + row * self.py
            draw_needle(c, hx + self.wd * 3, hy - self.wd, 1.0, -0.12, a * min(1.0, (n - k) / n * 8), L=self.wd * 22)


class SplitColumns(Item):
    """A row of tall patches, one per year, each split top / bottom: the top part (rgb_top: interest, grey) and the bottom
    part (rgb_bot: principal, terracotta) by share[i] (the bottom's share). Chalk outlines from t_in; patch i fills at
    fill_t + dur * i / (n - 1) (the split moving year by year). mark=(i, t): a marigold frame round patch i from t.
    SplitColumns(x0, y0, y1, shares, pitch, w, t_in, fill_t, dur)  col_x(i) = the patch's centre x."""
    z = 24

    def __init__(self, x0, y0, y1, shares, pitch, w, t_in, fill_t, dur=1.6, rgb_top=GONE, rgb_bot=TERRA, mark=None,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.y0, self.y1, self.shares, self.pitch, self.w = x0, y0, y1, list(shares), pitch, w
        self.fill_t, self.dur, self.rgb_top, self.rgb_bot, self.mark = fill_t, dur, rgb_top, rgb_bot, mark

    def col_x(self, i):
        return self.x0 + i * self.pitch + self.w / 2

    def split_y(self, i):
        return self.y1 - (self.y1 - self.y0) * self.shares[i]

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 300, self.y0 - 300, self.x0 + len(self.shares) * self.pitch + 300, self.y1 + 300)

    def cues(self):
        out = [("ticks", self.fill_t, 0.4, {})] if (self.sfx and self.fill_t > 0.05) else []
        if self.sfx and self.mark:
            out.append(("pop", self.mark[1], 0.45, {}))
        return out

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        ga = a * ramp(t, self.t_in, 0.3)
        n = len(self.shares)
        for i in range(n):
            l = self.x0 + i * self.pitch
            R = skia.Rect.MakeLTRB(l, self.y0, l + self.w, self.y1)
            u = ease_out_cubic(ramp(t, self.fill_t + self.dur * i / max(1, n - 1), 0.3))
            if u < 1:
                draw_ghost(c, R, ga, width=8)
            if u <= 0:
                continue
            ys = self.split_y(i)
            top = skia.Rect.MakeLTRB(l, self.y0, l + self.w, self.y0 + (ys - self.y0) * u)
            bot = skia.Rect.MakeLTRB(l, self.y1 - (self.y1 - ys) * u, l + self.w, self.y1)
            c.drawRect(R.makeOffset(10, 18), paint((0, 0, 0), 0.22 * a * u, blur=14))
            draw_fabric(c, top, self.rgb_top, a, True, False, True, False)
            draw_fabric(c, bot, self.rgb_bot, a, True, False, True, False)
        if self.mark and t >= self.mark[1]:
            i = self.mark[0]
            v = ease_out_cubic(ramp(t, self.mark[1], 0.35))
            l = self.x0 + i * self.pitch
            R = skia.Rect.MakeLTRB(l, self.y0, l + self.w, self.y1).makeOutset(16 + 40 * (1 - v), 16 + 40 * (1 - v))
            c.drawRoundRect(R, 18, 18, paint(ACCENT, a * v, stroke=14))


class Glint(Item):
    """A band of lamp light sweeping across a rect (screen blend, clipped to it): something picked out (the principal
    part of a payment). Glint(x0, y0, x1, y1, t_in, dur=0.7, n=1, every=0.9, alpha=0.75)"""
    z = 45

    def __init__(self, x0, y0, x1, y1, t_in, dur=0.7, n=1, every=0.9, alpha=0.75, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.r = (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        self.dur, self.n, self.every, self.alpha = dur, n, every, alpha

    def visible(self, t):
        return self.t_in - 0.01 <= t <= self.t_in + (self.n - 1) * self.every + self.dur + 0.05

    def bounds(self, res):
        l, t, r, b = self.r
        return skia.Rect.MakeLTRB(l - 50, t - 50, r + 50, b + 50)

    def draw(self, c, res, t):
        l, tp, r, b = self.r
        h = b - tp
        band = max(80.0, min(h * 0.9, (r - l) * 0.6))
        for k in range(self.n):
            u = ramp(t, self.t_in + k * self.every, self.dur)
            if not 0 < u < 1:
                continue
            x = l - band - h * 0.4 + (r - l + 2 * band + h * 0.8) * ease_in_out(u)
            c.save(); c.clipRect(skia.Rect.MakeLTRB(l, tp, r, b))
            path = skia.Path()
            path.moveTo(x, b); path.lineTo(x + h * 0.4, tp); path.lineTo(x + h * 0.4 + band, tp); path.lineTo(x + band, b); path.close()
            g = skia.GradientShader.MakeLinear([skia.Point(x, 0), skia.Point(x + band + h * 0.4, 0)],
                                               [color(ACCENT_HI, 0.0), color((255, 246, 220), self.alpha), color(ACCENT_HI, 0.0)])
            p = skia.Paint(AntiAlias=True); p.setShader(g); p.setBlendMode(skia.BlendMode.kScreen)
            c.drawPath(path, p)
            c.restore()


class Sampler(Item):
    """A small linen sampler tag sewn onto the block: oatmeal linen, a cross-stitch border (terracotta / indigo x's in
    turn), a soft shadow. Its words are separate LitTxt items. Sampler(x, y, w, h, t_in) (x, y = centre)"""
    z = 8

    def __init__(self, x, y, w, h, t_in, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.x, self.y, self.w, self.h = x, y, w, h

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 120, self.y - self.h / 2 - 120, self.w + 240, self.h + 240)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        c.drawRect(R.makeOffset(14, 24), paint((0, 0, 0), 0.32 * a, blur=22))
        c.drawRect(R, paint(LINEN, a))
        wp = paint(_shade(LINEN, 0.93), 0.5 * a, stroke=2.0)
        y = R.top() + 6
        while y < R.bottom():
            c.drawLine(R.left(), y, R.right(), y, wp); y += 12
        c.drawRect(R, paint(LINEN_DK, a, stroke=6))
        s = 26.0
        inner = R.makeInset(34, 34)
        k = 0
        for (x0, y0, x1, y1) in ((inner.left(), inner.top(), inner.right(), inner.top()),
                                 (inner.right(), inner.top(), inner.right(), inner.bottom()),
                                 (inner.right(), inner.bottom(), inner.left(), inner.bottom()),
                                 (inner.left(), inner.bottom(), inner.left(), inner.top())):
            L_ = math.hypot(x1 - x0, y1 - y0)
            m = max(1, int(L_ / (s * 1.6)))
            for j in range(m):
                u = (j + 0.5) / m
                cx_, cy_ = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
                p = paint(TERRA if k % 2 == 0 else INDIGO, 0.9 * a, stroke=6)
                c.drawLine(cx_ - s / 2, cy_ - s / 2, cx_ + s / 2, cy_ + s / 2, p)
                c.drawLine(cx_ + s / 2, cy_ - s / 2, cx_ - s / 2, cy_ + s / 2, p)
                k += 1


class ValueSquare(Item):
    """The home's value as a little quilt of n x n patches (100 patches: one patch = 1%), in two muted cottons with
    seams; at lit_t the first `lit_frac` of the LAST patch turns marigold (0.9 of a patch = 0.9%).
    ValueSquare(x, y, n, cell, gap, t_in, lit_frac, lit_t) (x, y = top-left)  last_rect() -> the lit patch."""
    z = 22

    def __init__(self, x, y, n, cell, gap, t_in, lit_frac=1.0, lit_t=None, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.n, self.cell, self.gap, self.lit_frac, self.lit_t = x, y, n, cell, gap, lit_frac, lit_t

    def size(self):
        return self.n * self.cell + (self.n - 1) * self.gap

    def last_rect(self):
        p = self.cell + self.gap
        l, t = self.x + (self.n - 1) * p, self.y + (self.n - 1) * p
        return (l, t, l + self.cell, t + self.cell)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 200, self.y - 200, self.size() + 400, self.size() + 400)

    def cues(self):
        return [("pop", self.lit_t, 0.45, {})] if (self.sfx and self.lit_t and self.lit_t > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        S = self.size()
        c.drawRect(skia.Rect.MakeXYWH(self.x + 14, self.y + 24, S, S), paint((0, 0, 0), 0.3 * a, blur=24))
        p = self.cell + self.gap
        tones = ((206, 192, 164), (186, 170, 140), (196, 176, 150), (214, 202, 178))
        for j in range(self.n):
            for i in range(self.n):
                R = skia.Rect.MakeXYWH(self.x + i * p, self.y + j * p, self.cell, self.cell)
                c.drawRect(R, paint(tones[(i * 7 + j * 3 + (i * j) % 3) % 4], a))
                c.drawRect(R, paint((60, 46, 34), 0.45 * a, stroke=3))
        if self.lit_t is not None and t >= self.lit_t:
            v = ease_out_cubic(ramp(t, self.lit_t, 0.4))
            l, tp, r, b = self.last_rect()
            lr = skia.Rect.MakeLTRB(l, tp, l + (r - l) * self.lit_frac * v, b)
            c.drawRect(lr, paint(ACCENT, a))
            c.drawRect(lr, paint((120, 70, 0), 0.6 * a, stroke=4))


class MendPatch(Item):
    """A square repair patch (marigold calico) sewn onto something: it appears at t_in and a running stitch goes round
    its border over dur with the needle leading. MendPatch(x, y, s, t_in, dur=0.6, rot=0) (x, y = centre)"""
    z = 32

    def __init__(self, x, y, s, t_in, dur=0.6, rot=0.0, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.dur, self.rot = x, y, s, dur, rot

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s * 2, self.y - self.s * 2, self.s * 4, self.s * 4)

    def cues(self):
        return [("pencil", self.t_in, 0.35, {})] if (self.sfx and self.t_in > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.15)
        if a <= 0:
            return
        s = self.s
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot)
        R = skia.Rect.MakeXYWH(-s / 2, -s / 2, s, s)
        pop = 1.0 + 0.15 * (1 - ease_out_cubic(ramp(t, self.t_in, 0.25)))
        c.scale(pop, pop)
        c.drawRect(R.makeOffset(s * 0.04, s * 0.07), paint((0, 0, 0), 0.35 * a, blur=s * 0.05))
        c.drawRect(R, paint(ACCENT, a))
        dp = paint(ACCENT_HI, 0.7 * a)
        for j in range(5):
            for i in range(5):
                c.drawCircle(-s / 2 + (i + 0.5 + 0.5 * (j % 2)) * s / 5.5, -s / 2 + (j + 0.5) * s / 5, s * 0.035, dp)
        c.drawRect(R, paint((120, 70, 0), 0.7 * a, stroke=max(3.0, s * 0.02)))
        u = ramp(t, self.t_in + 0.1, self.dur)
        ins = R.makeInset(s * 0.1, s * 0.1)
        path = skia.Path(); path.addRect(ins)
        sp = paint(INK, 0.85 * a, stroke=max(4.0, s * 0.035)); sp.setPathEffect(skia.DashPathEffect.Make([s * 0.08, s * 0.06], 0))
        c.drawPath(partial_path(path, u), sp)
        if 0 < u < 1:
            pm = skia.PathMeasure(path, False)
            pos, tan = pm.getPosTan(pm.getLength() * u)
            draw_needle(c, pos.x(), pos.y(), tan.x(), tan.y(), a, L=s * 0.9)
        c.restore()


class Door(Item):
    """A quilt DOOR block standing on (x, y) (the middle of its sill), w x h: a linen frame with a stitched edge, a
    door in rgb with two inset panels and a brass knob; from lit_t its frame is outlined in marigold and the door
    opens a crack (a lit gap). Door(x, y, w, h, t_in, rgb=TERRA, lit_t=None, hinge="left")"""
    z = 26

    def __init__(self, x, y, w, h, t_in, rgb=TERRA, lit_t=None, hinge="left", t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.w, self.h, self.rgb, self.lit_t, self.hinge = x, y, w, h, rgb, lit_t, hinge

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h * 1.3, self.w * 2, self.h * 1.6)

    def cues(self):
        return [("pop", self.lit_t, 0.45, {})] if (self.sfx and self.lit_t and self.lit_t > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        w, h = self.w, self.h
        lit = ramp(t, self.lit_t, 0.35) if self.lit_t is not None else 0.0
        F_ = skia.Rect.MakeLTRB(self.x - w / 2, self.y - h, self.x + w / 2, self.y)
        c.drawRect(F_.makeOffset(w * 0.04, w * 0.06), paint((0, 0, 0), 0.32 * a, blur=w * 0.04))
        c.drawRect(F_, paint(LINEN, a))
        c.drawRect(F_, paint((20, 14, 10), 0.5 * a, stroke=6))
        D_ = F_.makeInset(w * 0.11, w * 0.11)
        D_ = skia.Rect.MakeLTRB(D_.left(), D_.top(), D_.right(), self.y)
        gap = D_.width() * 0.16 * ease_out_cubic(lit)
        if gap > 0:                                          # the lit crack behind the door
            gx = D_.right() - gap if self.hinge == "left" else D_.left()
            g = skia.Rect.MakeXYWH(gx, D_.top(), gap, D_.height())
            c.drawRect(g, paint(ACCENT_HI, a))
        body = _mix(GHOST, self.rgb, 0.45 + 0.55 * lit) if self.lit_t is not None else self.rgb
        DD = (skia.Rect.MakeLTRB(D_.left(), D_.top(), D_.right() - gap, D_.bottom()) if self.hinge == "left" else
              skia.Rect.MakeLTRB(D_.left() + gap, D_.top(), D_.right(), D_.bottom()))
        draw_fabric(c, DD, body, a, True, False, True, False)
        for (fy0, fy1) in ((0.08, 0.44), (0.54, 0.92)):
            P_ = skia.Rect.MakeLTRB(DD.left() + DD.width() * 0.16, DD.top() + DD.height() * fy0,
                                    DD.right() - DD.width() * 0.16, DD.top() + DD.height() * fy1)
            c.drawRect(P_, paint(_shade(body, 0.8), a))
            c.drawRect(P_, paint((20, 14, 10), 0.45 * a, stroke=5))
        kx = DD.right() - DD.width() * 0.12 if self.hinge == "left" else DD.left() + DD.width() * 0.12
        c.drawCircle(kx, DD.top() + DD.height() * 0.52, w * 0.035, paint(BRASS, a))
        if lit > 0:
            c.drawRect(F_.makeOutset(18, 18), paint(ACCENT, a * lit, stroke=14))


class Loop(Item):
    """A thread loop round a group of things that is a ROUNDED RECTANGLE with its own corner radii (where an ellipse
    would cross nearby text): drawn on clockwise from the top-left over dur. Loop(x0, y0, x1, y1, t_in,
    radii=(tl, tr, br, bl), width=16, rgb=ACCENT, dur=0.5, dash=None)"""
    z = 20

    def __init__(self, x0, y0, x1, y1, t_in, radii=(100, 100, 100, 100), width=16, rgb=ACCENT, dur=0.5, dash=None,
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


# ====================================================================== stage 3 (chapters IV and V)

PATCH_TONES = ((206, 192, 164), (186, 170, 140), (196, 176, 150), (214, 202, 178))   # ValueSquare's muted cottons


def draw_thread(c, pts, a, rgb, width, halo=True):
    """A thick embroidery thread along a polyline (a cream halo so it reads on patchwork, the floss, a highlight)."""
    if a <= 0 or len(pts) < 2:
        return
    path = skia.Path(); path.moveTo(*pts[0])
    for p in pts[1:]:
        path.lineTo(*p)
    if halo:
        hp = paint(MUSLIN, 0.85 * a, stroke=width + 16); hp.setStrokeCap(skia.Paint.kRound_Cap); hp.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawPath(path, hp)
    sp = paint((0, 0, 0), 0.28 * a, stroke=width); sp.setStrokeCap(skia.Paint.kRound_Cap); sp.setStrokeJoin(skia.Paint.kRound_Join)
    c.save(); c.translate(width * 0.25, width * 0.4); c.drawPath(path, sp); c.restore()
    q = paint(rgb, a, stroke=width); q.setStrokeCap(skia.Paint.kRound_Cap); q.setStrokeJoin(skia.Paint.kRound_Join)
    c.drawPath(path, q)
    hq = paint(_shade(rgb, 1.45) if rgb != ACCENT else ACCENT_HI, 0.5 * a, stroke=width * 0.28)
    hq.setStrokeCap(skia.Paint.kRound_Cap); hq.setStrokeJoin(skia.Paint.kRound_Join)
    c.save(); c.translate(-width * 0.08, -width * 0.18); c.drawPath(path, hq); c.restore()


class PatchDoor(Item):
    """(stage 3) A quilt DOOR whose leaf is the home as cols x rows patches (100 patches: one patch = 1% of the price),
    standing on (x, y) = the middle of its sill, in a linen frame with a brass knob. cuts=[(t, lo, hi, style, dur)] restyle
    the patches lo..hi (fractional, counted from the threshold: the bottom row left -> right, then up) from t, sweeping
    over dur: 'mark' (a marigold dashed outline: chalked to be cut), 'lit' (marigold), 'hole' (cut out: the dark
    backing shows, frayed threads round it = money gone). PatchDoor(x, y, cols, rows, cell, gap, t_in, cuts=[...])
    leaf_rect() -> (l, t, r, b); patch_rect(i)."""
    z = 26

    def __init__(self, x, y, cols, rows, cell, gap, t_in, cuts=(), pad=56, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.cols, self.rows, self.cell, self.gap, self.pad = x, y, cols, rows, cell, gap, pad
        self.cuts = sorted(cuts, key=lambda q: q[0])

    def leaf_rect(self):
        W = self.cols * self.cell + (self.cols - 1) * self.gap
        H = self.rows * self.cell + (self.rows - 1) * self.gap
        return (self.x - W / 2, self.y - self.pad * 0.4 - H, self.x + W / 2, self.y - self.pad * 0.4)

    def patch_rect(self, i):
        l, t, r, b = self.leaf_rect()
        col, row = i % self.cols, i // self.cols
        x0 = l + col * (self.cell + self.gap)
        y1 = b - row * (self.cell + self.gap)
        return (x0, y1 - self.cell, x0 + self.cell, y1)

    def bounds(self, res):
        l, t, r, b = self.leaf_rect()
        return skia.Rect.MakeLTRB(l - self.pad - 200, t - self.pad - 200, r + self.pad + 200, self.y + 200)

    def cues(self):
        return [("pop" if st != "hole" else "pencil", tq, 0.4, {}) for (tq, lo, hi, st, dur) in self.cuts
                if self.sfx and tq > 0.05]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        l, tp, r, b = self.leaf_rect()
        F_ = skia.Rect.MakeLTRB(l - self.pad, tp - self.pad, r + self.pad, self.y)
        c.drawRect(F_.makeOffset(22, 34), paint((0, 0, 0), 0.34 * a, blur=26))
        c.drawRect(F_, paint(LINEN, a))
        wp = paint(_shade(LINEN, 0.93), 0.5 * a, stroke=2.0)
        yy = F_.top() + 6
        while yy < F_.bottom():
            c.drawLine(F_.left(), yy, F_.right(), yy, wp); yy += 12
        lint = skia.Rect.MakeLTRB(F_.left() - 30, F_.top() - 40, F_.right() + 30, F_.top() + self.pad * 0.55)
        draw_fabric(c, lint, _shade(LINEN, 0.78), a, True, True, True, False)            # the lintel
        step = skia.Rect.MakeLTRB(F_.left() - 50, self.y, F_.right() + 50, self.y + 34)
        draw_fabric(c, step, _shade(LINEN, 0.7), a, False, True, True, False)            # the doorstep
        c.drawRect(F_, paint((20, 14, 10), 0.5 * a, stroke=6))
        sp = paint(MUSLIN_DK, 0.95 * a, stroke=6); sp.setPathEffect(skia.DashPathEffect.Make([22.0, 16.0], 0))
        c.drawRect(F_.makeInset(self.pad * 0.35, self.pad * 0.35), sp)
        n = self.cols * self.rows
        for i in range(n):
            R = skia.Rect.MakeLTRB(*self.patch_rect(i))
            row, col = i // self.cols, i % self.cols
            c.drawRect(R, paint(PATCH_TONES[(col * 7 + row * 3 + (col * row) % 3) % 4], a))
            c.drawRect(R, paint((60, 46, 34), 0.45 * a, stroke=3))
        # the cuts, in time order (later ones paint over earlier ones)
        for (tq, lo, hi, st, dur) in self.cuts:
            if t < tq:
                continue
            for i in range(int(math.floor(lo)), int(math.ceil(hi))):
                if not 0 <= i < n:
                    continue
                ti = tq + dur * ((i - lo) / max(1e-6, hi - lo))
                u = ease_out_cubic(ramp(t, ti, 0.25))
                if u <= 0:
                    continue
                f0, f1 = max(lo, i) - i, min(hi, i + 1) - i
                pl, pt_, pr, pb = self.patch_rect(i)
                R = skia.Rect.MakeLTRB(pl + (pr - pl) * f0, pt_, pl + (pr - pl) * (f0 + (f1 - f0) * u), pb)
                if st == "lit":
                    c.drawRect(R, paint(ACCENT, a))
                    c.drawRect(R, paint((120, 70, 0), 0.6 * a, stroke=4))
                elif st == "mark":
                    c.drawRect(R, paint(ACCENT_HI, 0.35 * a))
                    mp = paint(ACCENT, a, stroke=8); mp.setPathEffect(skia.DashPathEffect.Make([18.0, 12.0], 0))
                    c.drawRect(R.makeInset(4, 4), mp)
                elif st == "hole":
                    c.drawRect(R.makeOutset(3, 3), paint((28, 20, 14), a))
                    g_ = skia.GradientShader.MakeLinear([skia.Point(0, R.top()), skia.Point(0, R.bottom())],
                                                        [color((20, 14, 10), a), color((70, 52, 38), a)])
                    hp_ = skia.Paint(AntiAlias=True); hp_.setShader(g_)
                    c.drawRect(R.makeInset(min(5.0, R.width() * 0.2), 5), hp_)
                    fp = paint(THREAD_CREAM, 0.75 * a, stroke=3.5)
                    k_ = int(R.width() / 14) + 1
                    for j in range(k_):                      # frayed threads along the cut edges
                        xx = R.left() + (j + 0.5) * R.width() / k_
                        c.drawLine(xx, R.top(), xx + 5, R.top() + 9 + 5 * (j % 3), fp)
                        c.drawLine(xx, R.bottom(), xx - 4, R.bottom() - 9 - 5 * ((j + 1) % 3), fp)
        # the knob (brass), right side, half way up
        c.drawCircle(r + self.pad * 0.5, (tp + b) / 2, self.pad * 0.28, paint(BRASS, a))
        c.drawCircle(r + self.pad * 0.5 - 4, (tp + b) / 2 - 4, self.pad * 0.1, paint((240, 214, 150), 0.8 * a))


class RaceThreads(Item):
    """(stage 3, chapter V) THE RACE sewn across a whole row: two embroidery threads, one stitch a year.
    The RENTER's thread (indigo) is kept LEVEL at y_r; the BUYER's (terracotta) sits above it by the buyer's lead
    (below it while the renter is ahead): y = y_r - k * lead[year] (lead in $, k world px per $), so the distance
    between the two threads is the gap in net worth, true to one scale everywhere. Years run along x: year j at
    x0 + j * px. keys=[(t, year)]: the sewing head's year (piecewise linear, never going back); both threads are sewn
    up to it with a needle at each head while it moves. From t_in a chalk level line and a chalk tick a year wait
    ahead (the axis). RaceThreads(x0, px, y_r, k, lead, t_in, keys, width=26)  xy(year) -> the buyer's point,
    head(t) -> the year sewn at t, level_xy(year)."""
    z = 34

    def __init__(self, x0, px, y_r, k, lead, t_in, keys, width=26, gap_frac=0.2, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.px, self.y_r, self.k, self.lead, self.keys = x0, px, y_r, k, list(lead), sorted(keys)
        self.wd, self.gf = width, gap_frac
        self.n = len(self.lead) - 1

    def yb(self, yr):
        j = int(clamp(math.floor(yr), 0, self.n - 1))
        u = yr - j
        return self.y_r - self.k * (self.lead[j] + (self.lead[j + 1] - self.lead[j]) * u)

    def xy(self, yr):
        return self.x0 + yr * self.px, self.yb(yr)

    def level_xy(self, yr):
        return self.x0 + yr * self.px, self.y_r

    def head(self, t):
        ks = self.keys
        if t <= ks[0][0]:
            return ks[0][1]
        for (ta, ya), (tb, yb_) in zip(ks, ks[1:]):
            if t <= tb:
                return ya + (yb_ - ya) * clamp((t - ta) / max(1e-6, tb - ta))
        return ks[-1][1]

    def bounds(self, res):
        ys = [self.yb(j) for j in range(self.n + 1)] + [self.y_r]
        return skia.Rect.MakeLTRB(self.x0 - 300, min(ys) - 400, self.x0 + self.n * self.px + 300, max(ys) + 400)

    def cues(self):
        out = []
        if self.sfx:
            for (ta, ya), (tb, yb_) in zip(self.keys, self.keys[1:]):
                if yb_ - ya >= 1.5 and ta > 0.05:
                    out.append(("pencil", ta, 0.25, {}))
        return out

    def _seg(self, j, f, level):
        """stitch j (year j -> j + 1), the first f (0..1) of it: list of 2 points"""
        g = self.gf / 2
        a0, a1 = j + g, j + 1 - g
        e = a0 + (a1 - a0) * clamp(f)
        if level:
            return [self.level_xy(a0), self.level_xy(e)]
        return [self.xy(a0), self.xy(e)]

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        h = self.head(t)
        # the axis waiting ahead: a chalk level line and a chalk tick each year
        x_h = self.x0 + h * self.px
        x_end = self.x0 + self.n * self.px
        if x_h < x_end:
            cp = paint(GHOST, 0.75 * a, stroke=8); cp.setPathEffect(skia.DashPathEffect.Make([30.0, 22.0], 0))
            c.drawLine(x_h, self.y_r, x_end, self.y_r, cp)
        tp = paint(GHOST, 0.8 * a, stroke=7)
        for j in range(self.n + 1):
            xx = self.x0 + j * self.px
            c.drawLine(xx, self.y_r - 34, xx, self.y_r + 34, tp)
        if h <= 0:
            for (rgb, y_) in ((INDIGO, self.y_r), (TERRA, self.yb(0))):
                c.drawCircle(self.x0, y_, self.wd * 0.9, paint(rgb, a))
            return
        for level, rgb in ((True, INDIGO), (False, TERRA)):
            for j in range(int(math.ceil(h))):
                f = clamp((h - j - self.gf / 2) / (1 - self.gf))
                if f <= 0:
                    continue
                draw_thread(c, self._seg(j, f, level), a, rgb, self.wd)
            y0_ = self.y_r if level else self.yb(0)                 # the knot where each thread starts
            c.drawCircle(self.x0, y0_, self.wd * 0.9, paint(_shade(rgb, 0.8), a))
        # the needles while the head moves
        v = h - self.head(t - 0.15)
        if 0 < h < self.n and v > 0.02:
            na = a * clamp(v * 6)
            for level in (True, False):
                hx, hy = self.level_xy(h) if level else self.xy(h)
                hx2, hy2 = self.level_xy(min(self.n, h + 0.05)) if level else self.xy(min(self.n, h + 0.05))
                dx, dy = hx2 - hx, hy2 - hy
                L_ = math.hypot(dx, dy) or 1.0
                draw_needle(c, hx + dx / L_ * 300, hy + dy / L_ * 300 - 20, dx / L_, dy / L_, na, L=360)


class XStitch(Item):
    """(stage 3) A marigold cross-stitch X where two threads cross: two strokes of floss (\\ then /), a knot.
    XStitch(x, y, s, t_in, dur=0.45, width=34)"""
    z = 46

    def __init__(self, x, y, s, t_in, dur=0.45, width=34, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.s, self.dur, self.wd = x, y, s, dur, width

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.s * 1.5, self.y - self.s * 1.5, self.s * 3, self.s * 3)

    def cues(self):
        return [("pencil", self.t_in, 0.45, {})] if (self.sfx and self.t_in > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        s = self.s / 2
        for k_, (p0, p1) in enumerate((((-s, -s), (s, s)), ((s, -s), (-s, s)))):
            u = ease_out_cubic(ramp(t, self.t_in + k_ * self.dur * 0.5, self.dur * 0.5))
            if u <= 0:
                continue
            q0 = (self.x + p0[0], self.y + p0[1])
            q1 = (self.x + p0[0] + (p1[0] - p0[0]) * u, self.y + p0[1] + (p1[1] - p0[1]) * u)
            draw_thread(c, [q0, q1], a, ACCENT, self.wd)
        v = ramp(t, self.t_in + self.dur, 0.2)
        if v > 0:
            c.drawCircle(self.x, self.y, self.wd * 0.55, paint(ACCENT_DEEP, a * v))
        fl = ramp(t, self.t_in + self.dur * 0.6, 0.8)
        if 0 < fl < 1:
            c.drawCircle(self.x, self.y, self.s * (0.6 + 0.9 * ease_out_cubic(fl)), paint(ACCENT, 0.7 * (1 - fl), stroke=12))


class SewnCurve(Item):
    """(stage 3) A curve sewn as a thread along a polyline (points in world px) from sew_t over dur, left -> right, a
    needle at the head; chalk=True shows a dashed chalk preview from t_in (only for an axis or a limit line, never for
    data before its word). dash=(on, off) sews it as running stitches. SewnCurve(pts, t_in, sew_t, dur, rgb, width)
    point_at(f) -> the point at fraction f of its length."""
    z = 32

    def __init__(self, pts, t_in, sew_t=None, dur=1.0, rgb=TERRA, width=22, chalk=False, dash=None, halo=True,
                 needle=True, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.pts, self.sew_t, self.dur, self.rgb, self.wd, self.chalk, self.dash = list(pts), sew_t, dur, rgb, width, chalk, dash
        self.halo, self.needle = halo, needle
        self.cum = _poly_len(self.pts)

    def point_at(self, f):
        return _poly_point(self.pts, self.cum, self.cum[-1] * clamp(f))

    def bounds(self, res):
        xs, ys = [p[0] for p in self.pts], [p[1] for p in self.pts]
        return skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 300, max(xs) + 300, max(ys) + 300)

    def cues(self):
        return [("pencil", self.sew_t, 0.35, {})] if (self.sfx and self.sew_t is not None and self.sew_t > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.25)
        if a <= 0:
            return
        if self.chalk:
            cp = paint(GHOST, 0.85 * a, stroke=self.wd * 0.4); cp.setPathEffect(skia.DashPathEffect.Make([30.0, 22.0], 0))
            c.drawPath(_poly_path(self.pts, 0.0, None, self.cum), cp)
        if self.sew_t is None:
            return
        u = ramp(t, self.sew_t, self.dur)
        if u <= 0:
            return
        s1 = self.cum[-1] * u
        path = _poly_path(self.pts, 0.0, s1, self.cum)
        if self.dash:
            draw_stitches(c, path, a, self.wd, self.rgb, on=self.dash[0], off=self.dash[1])
        else:
            pts_ = [self.pts[0]] + [self.pts[i] for i in range(1, len(self.pts)) if self.cum[i] < s1]
            pts_.append(_poly_point(self.pts, self.cum, s1))
            draw_thread(c, pts_, a, self.rgb, self.wd, self.halo)
        if self.needle and 0 < u < 1:
            hx, hy = _poly_point(self.pts, self.cum, s1)
            dx, dy = _poly_dir(self.pts, self.cum, s1)
            draw_needle(c, hx + dx * 260, hy + dy * 260 - 16, dx, dy, a * min(1.0, (1 - u) * 6), L=330)


class Wedge(Item):
    """(stage 3) The area between two polylines over the same xs (top, bottom), filled with a fabric tint and revealed
    left -> right from t_in over dur (in step with a SewnCurve). Wedge(xs, top, bot, t_in, dur, rgb, alpha=0.55)"""
    z = 22

    def __init__(self, xs, top, bot, t_in, dur=1.0, rgb=TERRA_HI, alpha=0.55, t_out=None, z=None):
        super().__init__(t_in, t_out, z, False)
        self.xs, self.top, self.bot, self.dur, self.rgb, self.alpha = list(xs), list(top), list(bot), dur, rgb, alpha

    def bounds(self, res):
        return skia.Rect.MakeLTRB(min(self.xs) - 200, min(self.top) - 200, max(self.xs) + 200, max(self.bot) + 200)

    def draw(self, c, res, t):
        a = self.fade(t) * self.alpha
        u = ramp(t, self.t_in, self.dur)
        if a <= 0 or u <= 0:
            return
        p = skia.Path(); p.moveTo(self.xs[0], self.top[0])
        for x, y in zip(self.xs[1:], self.top[1:]):
            p.lineTo(x, y)
        for x, y in zip(reversed(self.xs), reversed(self.bot)):
            p.lineTo(x, y)
        p.close()
        x_cut = self.xs[0] + (self.xs[-1] - self.xs[0]) * u
        c.save(); c.clipRect(skia.Rect.MakeLTRB(self.xs[0] - 5, min(self.top) - 50, x_cut, max(self.bot) + 50))
        c.drawPath(p, paint(self.rgb, a))
        hp = paint(_shade(self.rgb, 1.15), 0.5 * a, stroke=6)
        c.clipPath(p, skia.ClipOp.kIntersect, True)
        x = self.xs[0] - 2000
        while x < self.xs[-1]:
            c.drawLine(x, max(self.bot) + 50, x + 1200, min(self.top) - 50, hp); x += 60
        c.restore()


class YearBars(Item):
    """(stage 3) A row of thin fabric bars, one a year, standing on base_y: bar i is heights[i] tall (one scale) and
    grows at fill_t + dur * i / (n - 1). Chalk outlines from t_in. YearBars(x0, base_y, pitch, w, heights, t_in, fill_t,
    dur, rgb)  bar_x(i) -> centre x."""
    z = 24

    def __init__(self, x0, base_y, pitch, w, heights, t_in, fill_t, dur=1.2, rgb=INDIGO, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x0, self.base, self.pitch, self.w, self.h = x0, base_y, pitch, w, list(heights)
        self.fill_t, self.dur, self.rgb = fill_t, dur, rgb

    def bar_x(self, i):
        return self.x0 + i * self.pitch + self.w / 2

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x0 - 200, self.base - max(self.h) - 200, self.x0 + len(self.h) * self.pitch + 200, self.base + 200)

    def cues(self):
        return [("ticks", self.fill_t, 0.4, {})] if (self.sfx and self.fill_t > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        ga = a * ramp(t, self.t_in, 0.3)
        n = len(self.h)
        for i in range(n):
            l = self.x0 + i * self.pitch
            R = skia.Rect.MakeLTRB(l, self.base - self.h[i], l + self.w, self.base)
            u = ease_out_cubic(ramp(t, self.fill_t + self.dur * i / max(1, n - 1), 0.25))
            if u < 1:
                draw_ghost(c, R, ga, width=6)
            if u > 0:
                rr = skia.Rect.MakeLTRB(l, self.base - self.h[i] * u, l + self.w, self.base)
                draw_fabric(c, rr, self.rgb, a, True, True, True, False)


class Pocket(Item):
    """(stage 3) A fabric pocket sewn onto the block (things drop INTO it): part='back' (z 20: the dark inside) and
    part='front' (z 40: the pocket's face, a stitched hem and a trim in rgb). Add both; items with z between them sit
    inside. kind='envelope': the face carries a closed triangular flap (a tax envelope). sewn_t: a marigold running stitch
    is sewn across the opening from then on (the pocket sewn shut: savings locked in). Pocket(x, y, w, h, t_in, part,
    rgb=INDIGO, kind='pocket', sewn_t=None)  (x, y = the centre of the face; the opening is its top edge)"""

    def __init__(self, x, y, w, h, t_in, part="front", rgb=INDIGO, kind="pocket", sewn_t=None, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z if z is not None else (20 if part == "back" else 40), sfx)
        self.x, self.y, self.w, self.h, self.part, self.rgb, self.kind, self.sewn_t = x, y, w, h, part, rgb, kind, sewn_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 200, self.y - self.h / 2 - 500, self.w + 400, self.h + 700)

    def cues(self):
        return [("pencil", self.sewn_t, 0.4, {})] if (self.sfx and self.part == "front" and self.sewn_t and self.sewn_t > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        R = skia.Rect.MakeXYWH(self.x - self.w / 2, self.y - self.h / 2, self.w, self.h)
        if self.part == "back":
            back = skia.Rect.MakeLTRB(R.left() + 20, R.top() - 60, R.right() - 20, R.bottom())
            c.drawRect(back, paint(_shade(LINEN, 0.62), a))
            c.drawRect(back, paint((20, 14, 10), 0.4 * a, stroke=5))
            return
        c.drawRect(R.makeOffset(16, 28), paint((0, 0, 0), 0.34 * a, blur=22))
        c.drawRect(R, paint(LINEN, a))
        wp = paint(_shade(LINEN, 0.93), 0.5 * a, stroke=2.0)
        yy = R.top() + 6
        while yy < R.bottom():
            c.drawLine(R.left(), yy, R.right(), yy, wp); yy += 12
        trim = skia.Rect.MakeLTRB(R.left(), R.top(), R.right(), R.top() + 54)
        draw_fabric(c, trim, self.rgb, a, True, False, True, False)
        c.drawRect(R, paint((20, 14, 10), 0.5 * a, stroke=6))
        sp = paint(MUSLIN_DK, 0.95 * a, stroke=6); sp.setPathEffect(skia.DashPathEffect.Make([22.0, 16.0], 0))
        c.drawRect(skia.Rect.MakeLTRB(R.left() + 26, R.top() + 74, R.right() - 26, R.bottom() - 26), sp)
        if self.kind == "envelope":
            fp = skia.Path(); fp.moveTo(R.left(), R.top() + 54); fp.lineTo(self.x, R.top() + 54 + self.h * 0.42)
            fp.lineTo(R.right(), R.top() + 54)
            c.drawPath(fp, paint((20, 14, 10), 0.45 * a, stroke=6))
        if self.sewn_t is not None and t >= self.sewn_t:
            u = ramp(t, self.sewn_t, 0.5)
            path = skia.Path(); path.moveTo(R.left() + 20, R.top() + 27); path.lineTo(R.left() + 20 + (R.width() - 40) * u, R.top() + 27)
            draw_stitches(c, path, a, 16, ACCENT, on=44.0, off=24.0)
            if 0 < u < 1:
                draw_needle(c, R.left() + 20 + (R.width() - 40) * u + 120, R.top() + 10, 1.0, -0.1, a, L=300)


class ButtonDrop(Item):
    """(stage 3) Buttons dropping one by one from (sx, sy) into slots (a pocket): button i leaves at t0 + i * every and
    lands in slots[i] (its top-left) 0.35 s later. out_t: from then on they lift out of the pocket in turn (every
    out_every) and fade as they rise (spent). ButtonDrop(slots, d, sx, sy, t0, every, style, out_t=None)"""
    z = 30

    def __init__(self, slots, d, sx, sy, t0, every, style="renter", out_t=None, out_every=0.05, stop_t=None, t_out=None,
                 z=None, sfx=True):
        super().__init__(t0, t_out, z, sfx)
        self.slots, self.d, self.sx, self.sy, self.every, self.style = list(slots), d, sx, sy, every, style
        self.out_t, self.out_every, self.stop_t = out_t, out_every, stop_t

    def bounds(self, res):
        xs = [s[0] for s in self.slots] + [self.sx]
        ys = [s[1] for s in self.slots] + [self.sy]
        return skia.Rect.MakeLTRB(min(xs) - 300, min(ys) - 900, max(xs) + self.d + 300, max(ys) + self.d + 300)

    def cues(self):
        return [("ticks", self.t_in, 0.35, {})] if (self.sfx and self.t_in > 0.05) else []

    def draw(self, c, res, t):
        a = self.fade(t)
        if a <= 0:
            return
        for i, (x, y) in enumerate(self.slots):
            ti = self.t_in + i * self.every
            if t < ti or (self.stop_t is not None and ti > self.stop_t):
                continue
            u = ramp(t, ti, 0.35)
            e = u * u
            px = self.sx + (x - self.sx) * u
            py = self.sy + (y - self.sy) * e
            aa = a
            if self.out_t is not None:
                to = self.out_t + (len(self.slots) - 1 - i) * self.out_every
                v = ramp(t, to, 0.45)
                if v >= 1:
                    draw_button(c, x, y, self.d, "missing", a)
                    continue
                if v > 0:
                    py -= 420 * ease_out_cubic(v)
                    px += 90 * math.sin(i * 1.7) * v
                    aa = a * (1 - v)
                    draw_button(c, x, y, self.d, "missing", a * v)
            draw_button(c, px, py, self.d, self.style, aa)


class VBracket(Item):
    """(stage 3) A vertical bracket from (x, y0) to (x, y1), drawn on from y0, with end ticks `tick` long pointing to
    side=+1 (right) or -1 (left): the gap between two threads measured. VBracket(x, y0, y1, t_in, tick=50, dur=0.4,
    width=14, rgb=ACCENT, side=1, dash=None)"""
    z = 55

    def __init__(self, x, y0, y1, t_in, tick=50, dur=0.4, width=14, rgb=ACCENT, side=1, dash=None, t_out=None, z=None,
                 sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y0, self.y1, self.tick, self.dur, self.wd, self.rgb, self.side, self.dash = x, y0, y1, tick, dur, width, rgb, side, dash

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - abs(self.tick) - 200, min(self.y0, self.y1) - 200, self.x + abs(self.tick) + 200,
                                  max(self.y0, self.y1) + 200)

    def cues(self):
        return [("pencil", self.t_in, 0.35, {})] if (self.sfx and self.t_in > 0.05) else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, self.dur)); a = self.fade(t)
        if u <= 0 or a <= 0:
            return
        p = paint(self.rgb, a, stroke=self.wd); p.setStrokeCap(skia.Paint.kRound_Cap)
        if self.dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(self.dash), 0))
        tk = self.tick * self.side
        ye = self.y0 + (self.y1 - self.y0) * u
        c.drawLine(self.x + tk, self.y0, self.x, self.y0, p)
        c.drawLine(self.x, self.y0, self.x, ye, p)
        if u > 0.98:
            c.drawLine(self.x, self.y1, self.x + tk, self.y1, p)


class HeadGap(Item):
    """(stage 3, chapter V) A dashed marigold bracket between the two RaceThreads that follows the sewing head (lag
    years behind it) between years yr0 and yr1, with a small label: the gap closing as the race is sewn.
    HeadGap(race, t_in, t_out, yr0, yr1, lag=0.4, label="GAP")"""
    z = 54

    def __init__(self, race, t_in, t_out, yr0, yr1, lag=0.4, label="GAP", size=84):
        super().__init__(t_in, t_out, None, False)
        self.race, self.yr0, self.yr1, self.lag, self.label, self.size = race, yr0, yr1, lag, label, size

    def bounds(self, res):
        r = self.race
        return skia.Rect.MakeLTRB(r.x0 + self.yr0 * r.px - 600, r.y_r - 1200, r.x0 + self.yr1 * r.px + 600, r.y_r + 1200)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        r = self.race
        yr = clamp(r.head(t) - self.lag, self.yr0, self.yr1)
        x, yb = r.xy(yr)
        if abs(yb - r.y_r) < 40:
            return
        y0, y1 = sorted((r.y_r, yb))
        p = paint(ACCENT, a, stroke=12); p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setPathEffect(skia.DashPathEffect.Make([22.0, 14.0], 0))
        c.drawLine(x, y0 + 22, x, y1 - 22, p)
        q = paint(ACCENT, a, stroke=12); q.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x - 34, y0 + 22, x + 34, y0 + 22, q)
        c.drawLine(x - 34, y1 - 22, x + 34, y1 - 22, q)
        draw_text(c, res, self.label, x - 50, (y0 + y1) / 2 + self.size * 0.35, self.size, "cond", ACCENT_DEEP, a, 0.08, "right")


# ====================================================================== stage 4 (chapter VI and the finale)

class Pin(Item):
    """(stage 4, chapter VI) A dressmaker's PIN stuck into a tape at (x, y) (the point where the shaft meets the tape):
    a steel shaft and a marigold glass head, `up` = the head above the point (else below). It drops in at t_in (falls
    a little and settles with a bounce). Pin(x, y, t_in, up=True, length=200, r=38)"""
    z = 46

    def __init__(self, x, y, t_in, up=True, length=200, r=38, rgb=ACCENT, t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.up, self.len, self.r, self.rgb = x, y, up, length, r, rgb

    def head(self):
        return self.x, self.y + (-self.len if self.up else self.len)

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - 400, self.y - self.len - 500, 800, 2 * self.len + 1000)

    def cues(self):
        return [("pop", self.t_in, 0.35, {})] if (self.sfx and self.t_in > 0.05) else []

    def draw(self, c, res, t):
        u = ramp(t, self.t_in, 0.24)
        if u <= 0:
            return
        a = self.fade(t) * min(1.0, u * 3)
        s = -1.0 if self.up else 1.0
        drop = (1.0 - ease_out_back(u)) * 120 * s                 # falls in from beyond its head
        hx, hy = self.x, self.y + s * self.len + drop
        tx, ty = self.x, self.y + drop * 0.3 - s * 30             # the tip, just through the tape
        c.drawLine(hx + 14, hy + 22, tx + 14, ty + 22, paint((0, 0, 0), 0.30 * a, stroke=10, blur=6))
        g = skia.GradientShader.MakeLinear([skia.Point(hx - 6, 0), skia.Point(hx + 6, 0)],
                                           [color((250, 252, 255), a), color(STEEL, a), color((110, 116, 124), a)], [0.0, 0.5, 1.0])
        sp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=11); sp.setShader(g)
        sp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(hx, hy, tx, ty, sp)
        c.drawCircle(hx + 10, hy + 16, self.r, paint((0, 0, 0), 0.35 * a, blur=10))
        c.drawCircle(hx, hy, self.r, paint(_shade(self.rgb, 0.72), a))
        c.drawCircle(hx - self.r * 0.06, hy - self.r * 0.06, self.r * 0.86, paint(self.rgb, a))
        c.drawCircle(hx - self.r * 0.32, hy - self.r * 0.34, self.r * 0.28, paint((255, 248, 226), 0.75 * a))


class Dial(Item):
    """(stage 4, chapter VI) A sewing-machine DIAL: a knurled horn rim, a cream face with a 270-degree arc of ticks
    (n_ticks), a chalk marker at the base setting (base_f, 0..1 along the arc) and a pointer that turns to the new
    setting (new_f) at turn_t (0.35 s); the face's centre reads base_txt (ink) and, from the middle of the turn,
    new_txt (marigold): a swap, never a roll. Dial(x, y, r, t_in, base_f, new_f, turn_t, base_txt, new_txt, size)"""
    z = 26

    def __init__(self, x, y, r, t_in, base_f, new_f, turn_t, base_txt, new_txt, size=120, n_ticks=9, lit_t=None,
                 t_out=None, z=None, sfx=True):
        super().__init__(t_in, t_out, z, sfx)
        self.x, self.y, self.r, self.base_f, self.new_f, self.turn_t = x, y, r, base_f, new_f, turn_t
        self.base_txt, self.new_txt, self.size, self.n_ticks, self.lit_t = base_txt, new_txt, size, n_ticks, lit_t

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.r * 1.6, self.y - self.r * 1.6, self.r * 3.2, self.r * 3.2)

    def cues(self):
        return [("ticks", self.turn_t, 0.3, {})] if (self.sfx and self.turn_t > 0.05) else []

    def _ang(self, f):
        return math.radians(135.0 + 270.0 * f)                    # 0 = lower left, 1 = lower right (clockwise)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        x, y, r = self.x, self.y, self.r
        c.drawCircle(x + r * 0.06, y + r * 0.1, r * 1.12, paint((0, 0, 0), 0.38 * a, blur=r * 0.08))
        c.drawCircle(x, y, r * 1.12, paint(HORN_DK, a))
        for k in range(48):                                       # the knurled rim
            an = 2 * math.pi * k / 48
            c.drawLine(x + math.cos(an) * r * 1.0, y + math.sin(an) * r * 1.0, x + math.cos(an) * r * 1.11,
                       y + math.sin(an) * r * 1.11, paint(HORN, 0.9 * a, stroke=r * 0.035))
        c.drawCircle(x, y, r * 0.98, paint(PAPER, a))
        c.drawCircle(x, y, r * 0.98, paint(LINEN_DK, a, stroke=r * 0.03))
        lit = ramp(t, self.lit_t, 0.3) if self.lit_t is not None else 1.0
        for k in range(self.n_ticks):
            an = self._ang(k / (self.n_ticks - 1))
            major = k % 2 == 0
            r0 = r * (0.74 if major else 0.8)
            c.drawLine(x + math.cos(an) * r0, y + math.sin(an) * r0, x + math.cos(an) * r * 0.9, y + math.sin(an) * r * 0.9,
                       paint(INK if major else MUTE, 0.85 * a, stroke=r * (0.035 if major else 0.022)))
        ab = self._ang(self.base_f)                               # the chalk marker at the setting this film uses
        mp = skia.Path()
        mp.moveTo(x + math.cos(ab) * r * 1.02, y + math.sin(ab) * r * 1.02)
        mp.lineTo(x + math.cos(ab + 0.09) * r * 1.2, y + math.sin(ab + 0.09) * r * 1.2)
        mp.lineTo(x + math.cos(ab - 0.09) * r * 1.2, y + math.sin(ab - 0.09) * r * 1.2); mp.close()
        c.drawPath(mp, paint(CHALK, 0.95 * a))
        u = ease_in_out(ramp(t, self.turn_t, 0.35))
        an = self._ang(self.base_f + (self.new_f - self.base_f) * u)
        prgb = _mix(INK, ACCENT, u)
        c.drawLine(x + math.cos(an) * r * 0.12 + 8, y + math.sin(an) * r * 0.12 + 14, x + math.cos(an) * r * 0.9 + 8,
                   y + math.sin(an) * r * 0.9 + 14, paint((0, 0, 0), 0.3 * a, stroke=r * 0.07, blur=6))
        pp = paint(prgb, a, stroke=r * 0.07); pp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x + math.cos(an) * r * 0.58, y + math.sin(an) * r * 0.58, x + math.cos(an) * r * 0.9,
                   y + math.sin(an) * r * 0.9, pp)
        txt, rgb = (self.new_txt, ACCENT_DEEP) if t >= self.turn_t + 0.17 else (self.base_txt, _mix(GHOST, INK, lit))
        draw_text(c, res, txt, x, y + self.size * 0.36, self.size, "cond", rgb, a, 0.02, "center")


class ThreadRun(Item):
    """(stage 4, the finale) A glow of marigold light running the whole sewn thread (the path) from arc length s0 to
    s1 over dur, a needle at its head, seen from far away: the thirty years travelled once more. Behind the light the
    thread stays lit (a marigold line size * 0.2 wide) to the end.
    ThreadRun(board, s0, s1, t_in, dur, size=900)"""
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
        fade = 1.0 - ramp(t, self.t_in + self.dur, 0.8)
        b = self.board
        head = self.s0 + (self.s1 - self.s0) * ease_in_out(u)
        # behind the light the thread stays lit: the whole path sewn, visible from far away
        sewn = _poly_path(b.path, self.s0, head, b.cum)
        c.drawPath(sewn, paint(ACCENT, 0.85 * self.fade(t), stroke=self.size * 0.2))
        if fade <= 0:
            return
        tail = max(self.s0, head - (self.s1 - self.s0) * 0.16)
        path = _poly_path(b.path, tail, head, b.cum)
        c.drawPath(path, paint(ACCENT, 0.45 * fade, stroke=self.size * 0.9, blur=self.size * 0.5))
        c.drawPath(path, paint(ACCENT_HI, 0.9 * fade, stroke=self.size * 0.22))
        hx, hy = b.point(head)
        c.drawCircle(hx, hy, self.size * 0.9, paint(ACCENT_HI, 0.55 * fade, blur=self.size * 0.45))
        if u < 1:
            dx, dy = b.direction(head)
            draw_needle(c, hx + dx * self.size * 1.6, hy + dy * self.size * 1.6, dx, dy, fade, L=self.size * 4.5)


class BlockGlow(Item):
    """(stage 4, the finale) Marigold outlines glowing round some of the quilt's blocks, seen from far away (the
    stations a line is about). rects=[(x, y, w, h)] (centres). BlockGlow(rects, t_in, t_out=None, width=150)"""
    z = 96

    def __init__(self, rects, t_in, t_out=None, width=150, dur=0.5, z=None, sfx=False):
        super().__init__(t_in, t_out, z, sfx)
        self.rects, self.wd, self.dur = list(rects), width, dur

    def bounds(self, res):
        xs = [r[0] for r in self.rects]; ys = [r[1] for r in self.rects]
        return skia.Rect.MakeLTRB(min(xs) - 4000, min(ys) - 3000, max(xs) + 4000, max(ys) + 3000)

    def draw(self, c, res, t):
        a = self.fade(t) * ease_out_cubic(ramp(t, self.t_in, self.dur))
        if a <= 0:
            return
        for (x, y, w, h) in self.rects:
            R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
            c.drawRoundRect(R, 120, 120, paint(ACCENT_HI, 0.16 * a))
            c.drawRoundRect(R, 120, 120, paint(ACCENT, 0.55 * a, stroke=self.wd * 2.2, blur=self.wd * 1.2))
            c.drawRoundRect(R, 120, 120, paint(ACCENT_HI, a, stroke=self.wd))
